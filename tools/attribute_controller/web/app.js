'use strict';
const $ = id => document.getElementById(id);
const token = location.hash.slice(1);
const headers = {'X-Controller': token};
const names = {hero:'角色', monster:'怪物', item:'道具', gear:'装备', magic:'魔法', wallet:'金币', job:'职业', roster:'立绘名册'};
const hints = {
  hero:'物攻等为最终面板值。HP / MP 超过原上限时临时提高上限。经验在下一次获得经验时参与升级结算。',
  monster:'下一次创建该 ID 的敌人时生效。同种怪物共享设置，出场 HP / MP 同步上限。无奖励战斗仍无奖励。',
  item:'只改道具已有的回复、复活、伤害或战斗增益，圣水仍限不死系。数量只改背包，剧情凭证不会自动补任务记录。',
  gear:'数量只改背包，不会自动穿戴。部分装备可分别调力量和物攻。全选时价格跳过开局专属套装。角色面板设置优先。',
  magic:'费用与基础威力按法术 ID 映射，不改变学习资格。',
  wallet:'设置队伍当前余额，可能触发财富成就。切换后仍可正常消费和获得金币。余额发生变化时，停用不会撤销这些收支。'
};
let book, catalog, index=0, revision='', pending=0, queue=Promise.resolve(), report={}, closed=false;
const tab=()=>book.tabs[book.selected];
const rule=()=>tab().rules[index];
const rows=kind=>catalog.groups[kind] || catalog.reference[kind];
let referenceKind="",focusID="";
const available={},byId={};
const editable=kind=>available[kind];
function categoryLabel(kind){
  const total=rows(kind).length, count=editable(kind).length;
  if(kind==='gear' && total>count)return names[kind]+' '+count+' 可调 · '+(total-count)+' 待绑定';
  return names[kind]+' '+total;
}
const draft=kind=>({kind,all:false,multi:false,ids:[editable(kind)[0].id],values:{}});
const selected=r=>r.all?editable(r.kind):r.ids.map(id=>byId[r.kind].get(id));
// 兼容旧标签。休息道具不读取普通药效，旧值保留供核对，不计入已映射数量。
function inactive(r){
  if(r.kind!=='item'||!selected(r).some(t=>t.rest))return [];
  return Object.keys(r.values).filter(k=>k==='heal_all'||k==='revive');
}
function fields(r){
  const targets=selected(r);
  return catalog.schema.fields[r.kind].filter(k=>{
    if(r.all && r.kind==='gear' && ['price','sell_price'].includes(k))return targets.some(t=>t.fields.includes(k));
    return targets.every(t=>t.fields.includes(k));
  });
}
const bounds=(kind,k)=>(kind==='monster' && catalog.schema.monster_limits[k]) || catalog.schema.limits[k];
function warn(message=''){
  $('warning').textContent=message;
  $('warning').hidden=!message;
}
function element(tag,text){
  const node=document.createElement(tag);
  node.textContent=text;
  return node;
}
function button(text,fn,on=false){
  const node=element('button',text);
  node.onclick=fn;
  node.classList.toggle('on',on);
  node.setAttribute('aria-pressed',String(on));
  return node;
}
async function request(path,data){
  const res=await fetch('/'+path,{headers,method:data?'POST':'GET',body:data?JSON.stringify(data):undefined});
  if(!res.ok)throw Error(await res.text());
  return res.json();
}
function connection(){
  const fresh=Math.abs(Date.now()/1000-report.time)<7;
  const same=report.revision===revision && pending===0;
  const msg=pending?'配置写入中…':!fresh?'等待游戏连接 · 请进入探索地图':same?report.message:'等待游戏接收当前标签…';
  $('device').textContent=msg;
  $('device').className=fresh && same && report.ok?'ok':'';
  $('backup').textContent=report.backup?'最近备份清单 · '+report.backup:'首次生效前，游戏会在用户目录下的 attribute_controller/backups 中备份。';
}
function summary(){
  const objects=new Set(), keys=new Set();
  const common=new Set();
  for(const r of tab().rules){
    if(r.kind==='monster' && r.all)Object.keys(r.values).forEach(k=>common.add(k));
  }
  for(const r of tab().rules){
    if(r.kind==='monster' && r.all)continue;
    for(const t of selected(r)){
      for(const k of Object.keys(r.values)){
        if(r.kind==='monster' && common.has(k))continue;
        if(!t.fields.includes(k))continue;
        if(r.kind!=='monster' || !common.size)objects.add(r.kind+'/'+t.id);
        keys.add(r.kind+'/'+t.id+'/'+k);
      }
    }
  }
  $('active').textContent='当前 · '+tab().name;
  const count=common.size?editable('monster').length:0,total=keys.size+count*common.size;
  $('mapping').textContent=total?(objects.size+count)+' 个对象 · '+total+' 项映射':'未设数值 · 不覆盖游戏';
}
function save(){
  warn();
  const next=structuredClone(book);
  delete next.mapping;
  pending++;
  $('saved').textContent='正在自动保存';
  connection();
  // 串行写入，连续切换永远以最后一个标签为准。冲突时重新读盘，避免覆盖另一窗口。
  queue=queue.then(async()=>{
    next.revision=revision;
    const result=await request('book',next);
    revision=result.revision;
    if(pending===1)$('saved').textContent='配置已保存 · 切换即生效';
  }).catch(async e=>{
    warn(e.message);
    $('saved').textContent='写入失败 · 保留上次配置';
    if(pending===1){
      try{
        book=await request('book');
        revision=book.revision;
        index=0;
        render();
      }catch{offline()}
    }
  }).finally(()=>{pending--;connection()});
}
function update(){save();render()}
function pickTab(n){
  referenceKind="";
  book.selected=n;
  index=0;
  update();
}
function render(){
  if(!tab().rules.length)tab().rules.push(draft('hero'));
  $('tabs').replaceChildren(...book.tabs.map((t,n)=>button(t.name,()=>pickTab(n),n===book.selected)));
  $('tabs').querySelector('.on').scrollIntoView({block:'nearest',inline:'nearest'});
  $('newTab').disabled=$('clone').disabled=book.tabs.length>=9;
  $('newTab').textContent='＋ 新标签  '+book.tabs.length+' / 9';
  $('drop').disabled=book.tabs.length===1;
  $('add').disabled=tab().rules.length>=128;
  const r=rule(),kind=referenceKind||r.kind;
  $('groupName').textContent=referenceKind?names[kind]+' · 资料查阅':'第 '+(index+1)+' 组 · '+names[kind];
  $('remove').hidden=!!referenceKind;
  $('types').replaceChildren(...Object.keys(names).map(k=>button(categoryLabel(k),()=>{
    if(catalog.reference[k]){
      referenceKind=k;
    }else{
      referenceKind='';
      const found=tab().rules.findIndex(x=>x.kind===k);
      if(found>=0)index=found;
      else if(!Object.keys(rule().values).length)tab().rules[index]=draft(k);
      else if(tab().rules.length<128)index=tab().rules.push(draft(k))-1;
      else return warn('设置组已满');
    }
    render();
  },kind===k)));
  $('scope').hidden=kind==='wallet';
  $('one').parentElement.hidden=!!referenceKind;
  $('one').classList.toggle('on',!r.all && !r.multi);
  $('some').classList.toggle('on',!r.all && r.multi);
  $('all').classList.toggle('on',r.all);
  $('all').textContent='全部可调 ('+editable(kind).length+')';
  $('hint').textContent=hints[r.kind]+'  修改后按回车或移开焦点，清空恢复默认。';
  $('filters').hidden=kind==='wallet';
  $('search').value='';
  $('category').replaceChildren(new Option('全部分类',''),...[...new Set(rows(kind).map(t=>t.section).filter(Boolean))].map(k=>new Option(k,k)));
  $('picker').setAttribute('aria-label','选择'+names[kind]);
  focusID=referenceKind?rows(kind)[0].id:selected(r)[0].id;
  renderRules();
  renderTargets();
}
function renderRules(){
  summary();
  $('rules').replaceChildren(...tab().rules.map((r,n)=>{
    const list=selected(r);
    const desc=r.all?'全部可调':list.length===1?list[0].name:'已选 '+list.length+' 个';
    const btn=button((n+1)+' · '+names[r.kind]+' / '+desc,()=>{referenceKind='';index=n;render()},!referenceKind && index===n);
    const entries=Object.entries(r.values);
    const skipped=inactive(r);
    btn.append(element('small',entries.map(([k,v])=>bounds(r.kind,k)[0]+' '+v+(skipped.includes(k)?'（休息不生效）':'')).join('  ·  ')||'尚未设置属性'));
    return btn;
  }));
}
function scope(all,ids,multi=false){
  const r=rule(), test={...r,all,ids,multi};
  if(!all && !ids.length)return warn('请至少保留一个目标，或移除此组。');
  if(inactive(r).length){
    // 过滤结果可能隐藏了原目标。退回原选择，确保用户能看到旧值及清除按钮。
    $('search').value='';
    $('category').value='';
    focusID=selected(r)[0].id;
    renderTargets();
    return warn('旧标签含休息时不生效的药效。请先清除对应旧值或添加一组，避免套用到新目标。');
  }
  if((r.values.count??0)>1 && selected(test).some(t=>t.unique)){
    focusID=selected(r)[0].id;
    renderTargets();
    return warn('该范围含限量物品。请先把本组数量改为 0、1 或留空。');
  }
  const supported=fields(test);
  const missing=Object.keys(r.values).filter(k=>!supported.includes(k));
  if(missing.length){
    // 重新显示仍在生效的选择，避免下拉框与实际配置错位。
    focusID=selected(r)[0].id;
    renderTargets();
    return warn('目标不支持'+missing.map(k=>bounds(r.kind,k)[0]).join('、')+'。请先清除对应字段或添加一组。');
  }
  Object.assign(r,test);
  const query=$('search').value, section=$('category').value;
  const current=focusID;
  update();
  $('search').value=query;
  $('category').value=section;
  // 从子分类切换到全体时保留可见目标，避免跳到筛选范围外而隐藏编辑区。
  focusID=selected(r).some(t=>t.id===current)?current:selected(r)[0].id;
  renderTargets();
}
function describe(t,kind){
  const values=Object.entries(t.base).map(([k,v])=>{
    const name=k==='level'?'等级':bounds(kind,k)?.[0]||k;
    return element('span',name+' '+v);
  });
  $('info').replaceChildren(element('b',t.name+'  ·  '+t.id+'   '),element('small',t.info || t.source));
  $('facts').replaceChildren(...(values.length?[element('small',kind==='hero'?'初始裸值':'原表')]:[]),...values);
  showNote(t,kind);
}
function showNote(t,kind){
  const fresh=!pending && report.revision===revision && Math.abs(Date.now()/1000-report.time)<7 && report.ok;
  const learned=kind==='magic' && fresh ? report.textbooks?.[t.id] : undefined;
  const progress=typeof learned==='boolean' ? (learned?'本档已取得教材。':'本档尚未取得教材。') : '';
  $('note').textContent=progress+(t.note||'');
}
// 浏览页只影响下拉框，类别内的全选和已选集合始终使用完整目录。
const pageSize=300;
function renderTargets(requestedPage){
  const r=rule(),kind=referenceKind||r.kind;
  const query=$('search').value.trim().toLowerCase(),section=$('category').value;
  const list=rows(kind).filter(t=>(!section||t.section===section)&&(!query||(t.name+' '+t.id+' '+t.section+' '+t.info).toLowerCase().includes(query)));
  const targets=selected(r);
  const picker=$('picker');
  const focused=byId[kind].get(focusID);
  const size=kind==='monster'?pageSize:Math.max(list.length,1);
  const pages=Math.ceil(list.length/size);
  const page=Number.isInteger(requestedPage)?requestedPage:Math.floor(Math.max(0,list.indexOf(focused))/size);
  const start=page*size,visible=list.slice(start,start+size);
  $('pager').hidden=pages<=1;
  $('pageInfo').textContent=(start+1)+'–'+(start+visible.length)+' / '+list.length;
  $('prevPage').disabled=page<=0;
  $('nextPage').disabled=page>=pages-1;
  $('prevPage').onclick=()=>renderTargets(page-1);
  $('nextPage').onclick=()=>renderTargets(page+1);
  const options=visible.map(t=>new Option(t.name+'  ·  '+t.id+(t.fields.length?'':'  ·  只读'),t.id));
  picker.replaceChildren(new Option(list.length?'选择'+names[kind]+' · '+list.length+' 项':'无匹配条目',''),...options);
  if(focused && visible.includes(focused))picker.value=focusID;
  picker.disabled=!list.length;
  $('targets').replaceChildren();
  if(!referenceKind && r.multi){
    $('targets').replaceChildren(...targets.map(t=>button(t.name+' ×',()=>scope(false,r.ids.filter(id=>id!==t.id),true),true)));
  }else if(!referenceKind && r.all){
    $('targets').append(element('small','本组已选该类全部可调对象。下拉框和搜索仅供查看，切换到单个或指定多个可缩小范围。'));
  }
  if(!visible.includes(focused)){
    $('editor').hidden=true;
    $('info').textContent=list.length?'请在下拉框中选择对象。筛选时保留左侧已生效的设置。':'没有匹配项，请修改搜索条件。';
    $('facts').replaceChildren();
    $('note').textContent='';
    return;
  }
  describe(focused,kind);
  const locked=referenceKind || !focused.fields.length;
  $('editor').hidden=!!locked;
  if(!locked)renderFields();
}
$('picker').onchange=()=>{
  const kind=referenceKind||rule().kind;
  const target=byId[kind].get($('picker').value);
  if(!target)return renderTargets();
  if(referenceKind || !target.fields.length || rule().all){
    focusID=target.id;
    return renderTargets();
  }
  const r=rule();
  const ids=r.multi?[...new Set([...r.ids,target.id])]:[target.id];
  focusID=target.id;
  scope(false,ids,r.multi);
};
$('category').onchange=renderTargets;
function reference(r,k){
  const target=selected(r);
  if(target.length!==1)return '';
  const t=target[0];
  const fresh=report.revision===revision && Math.abs(Date.now()/1000-report.time)<7 && report.ok;
  if(fresh){
    if(r.kind==='hero' && report.hero?.[t.id]?.[k]!=null)return '游戏 '+report.hero[t.id][k];
    if(r.kind==='wallet' && report.gold!=null)return '游戏 '+report.gold;
    if(k==='count' && report.inventory)return '背包 '+(report.inventory[t.id]||0);
  }
  return t.base[k]!=null?'原表 '+t.base[k]:'';
}
function refreshValues(){
  if($('editor').hidden){
    const kind=referenceKind||rule().kind;
    const target=byId[kind].get($('picker').value);
    if(target)showNote(target,kind);
    return;
  }
  for(const input of $('fields').querySelectorAll('input')){
    input.placeholder=reference(rule(),input.name)||'不修改';
  }
}
function renderFields(){
  const r=rule();
  $('fields').replaceChildren(...fields(r).map(k=>{
    const [name,min,limit]=bounds(r.kind,k);
    const max=k==='count' && selected(r).some(t=>t.unique)?1:limit;
    const label=element('label',name);
    const input=document.createElement('input');
    input.type='number';
    input.min=min;
    input.max=max;
    input.name=k;
    input.step=1;
    input.value=r.values[k]??'';
    input.classList.toggle('filled',input.value!=='');
    input.onkeydown=e=>{if(e.key==='Enter')input.blur()};
    input.onchange=()=>{
      const value=input.value;
      const next={...r.values};
      if(value==='')delete next[k];else next[k]=Number(value);
      const over=['hp','mp'].some(s=>next[s]>next['max_'+s]);
      if(!input.validity.valid || over){
        input.value=r.values[k]??'';
        return warn(over?'当前量不能大于所设上限，已保留原值。':'请输入 '+min+' 至 '+max+' 的整数，已保留原值。');
      }
      r.values=next;
      input.classList.toggle('filled',value!=='');
      renderRules();
      save();
    };
    label.append(input,element('small',min.toLocaleString()+' – '+max.toLocaleString()));
    return label;
  }));
  for(const k of inactive(r)){
    $('fields').append(button('清除本组旧值 · '+bounds(r.kind,k)[0]+' '+r.values[k],()=>{
      if(selected(r).some(t=>t.fields.includes(k))&&!confirm('本组普通药品也会清除这项设置，确定继续吗？'))return;
      delete r.values[k];
      update();
    }));
  }
  refreshValues();
}
$('newTab').onclick=()=>pickTab(book.tabs.push({name:'标签 '+(book.tabs.length+1),rules:[]})-1);
$('clone').onclick=()=>{
  const copy=structuredClone(tab());
  copy.name=copy.name.slice(0,35)+' 副本';
  pickTab(book.tabs.push(copy)-1);
};
$('rename').onclick=()=>{
  const name=prompt('标签名称（最多 40 字）',tab().name)?.trim();
  if(!name)return;
  if([...name].length>40)return warn('标签名称过长。');
  tab().name=name;
  update();
};
$('drop').onclick=()=>{
  if(!confirm('删除当前标签并切换到相邻标签？'))return;
  book.tabs.splice(book.selected,1);
  pickTab(Math.min(book.selected,book.tabs.length-1));
};
$('add').onclick=()=>{referenceKind='';index=tab().rules.push(draft(rule().kind))-1;render()};
$('remove').onclick=()=>{
  tab().rules.splice(index,1);
  index=Math.max(0,index-1);
  update();
};
$('clear').onclick=()=>{rule().values={};update()};
$('search').oninput=renderTargets;
function narrow(multi){
  const r=rule(), target=byId[r.kind].get($('picker').value);
  // 先拦住正在查阅的只读行，不能把原目标悄悄改成多选并重发整个标签。
  if(target && !target.fields.length)return warn('请先在下拉框中选择可调对象。');
  if(multi && !r.all)return scope(false,r.ids,true);
  if(!target)return warn('请先在下拉框中选择可调对象。');
  scope(false,[target.id],multi);
}
$('one').onclick=()=>narrow(false);
$('some').onclick=()=>narrow(true);
$('all').onclick=()=>scope(true,[]);
function offline(){
  closed=true;
  $('device').className='';
  $('device').textContent='控制器已停止 · 请重新打开程序';
  document.querySelector('main').inert=true;
}
$('quit').onclick=async()=>{await queue;await request('quit',{});offline()};
window.onbeforeunload=e=>{if(pending){e.preventDefault();e.returnValue=''}};
async function init(){
  const connectionStream=await fetch('/connect',{headers});
  if(!connectionStream.ok)throw Error('连接失败');
  connectionStream.text().then(offline,offline);
  [book,catalog]=await Promise.all([request('book'),request('catalog')]);
  for(const kind of Object.keys(names)){
    available[kind]=rows(kind).filter(t=>t.fields.length);
    byId[kind]=new Map(rows(kind).map(t=>[t.id,t]));
  }
  revision=book.revision;
  document.querySelector('main').hidden=false;
  $('saved').textContent='配置已载入 · 切换即生效';
  render();
  async function poll(){
    if(closed)return;
    try{report=await request('status');connection();refreshValues()}catch{offline()}
    if(!closed)setTimeout(poll,900);
  }
  poll();
}
init().catch(e=>{offline();$('saved').textContent=e.message});
