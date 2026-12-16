/**
 * VOL.22 §7 亚马逊雨林已收录生境生物参数名录（MonstersView 工坊、HomeView 门户摘要与 docsConfig 共用）。
 * 件数以 vol22AmazonCreatures.length 为准；勿把「四大雨林生境」或官方编号 AMZ-01~10 误当成另一张清单。
 */

export interface Vol22AmazonCreature {
  code: string
  name: string
  mapping: string
  habitat: string
  passive: string
  skill: string
  factCheck: string
}

export const vol22AmazonCreatures: Vol22AmazonCreature[] = [
  {
    code: 'AMZ-01',
    name: '电鳗 (Electric Eel)',
    mapping: '映射 VOL.17 B0102',
    habitat: '深水河流与泛滥湖泊',
    passive: '【弱电声呐】破除 6 格内隐匿',
    skill: '【高压放电】受近战物理攻击 45% 概率触发雷属性 120 倍率反伤并附加 1 回合麻痹；弱绝缘/远程/土木法术。',
    factCheck: '电影误以为能令整条大河持续带电；现实中为近距离脉冲自卫与捕食。'
  },
  {
    code: 'AMZ-02',
    name: '红腹食人鱼 (Piranha)',
    mapping: '群聚巡游怪 (3~6只)',
    habitat: '深水河流与泛滥湖泊',
    passive: '【血腥嗅觉】流血/低血目标在场 SPD+35%',
    skill: '【交错撕咬】单体物理连击，对流血态目标暴击率额外 +40%；仅在枯水期洼地或巢穴警戒圈内主动追击；使用群体雷/冰法术可快速驱散鱼群。',
    factCheck: '电影误以为几秒将活人啃成白骨；现实中多为枯水期洼地受惊自卫或食腐。'
  },
  {
    code: 'AMZ-03',
    name: '巨骨舌鱼 (Arapaima)',
    mapping: '水体巨型重甲怪',
    habitat: '深水河流与泛滥湖泊',
    passive: '【致密硬鳞】常态物理减伤 +50%',
    skill: '【负压吞吸】拉拽全体前排；每 3 回合强制执行【浮水换气】，换气当回合物理减伤归零 (AMZ-AC-02)。',
    factCheck: '非主动吃人的史前水怪，而是依赖空气呼吸、需定期浮水换气的淡水巨鱼。'
  },
  {
    code: 'AMZ-04',
    name: '绿森蚺 (Green Anaconda)',
    mapping: '映射 VOL.17 B0100',
    habitat: '水陆浅滩与沼泽湿地',
    passive: '【泥沼潜伏】开场隐匿，首击命中+50%',
    skill: '【无毒死亡缠绕】单体窒息压制（每回合损失 18% 最大 HP，不含毒素）；单次受 >8% HP 重击可强制打断。',
    factCheck: '绿森蚺完全无毒，依靠肌肉绞杀窒息，现实中极少主动追击吞食成年人类。'
  },
  {
    code: 'AMZ-05',
    name: '黑凯门鳄 (Black Caiman)',
    mapping: '参考 VOL.17 B0096/0097',
    habitat: '水陆浅滩与沼泽湿地',
    passive: '【暗鳞半潜】夜间/浅水闪避+25%；靠近巢穴 4 格内必定先制攻击',
    skill: '【死亡翻滚】无视 25% 护甲高倍率咬合 + 3 回合重度撕裂流血；火/光照明可破除半潜加成。',
    factCheck: '体长超 5 米的顶级捕食者，靠近巢穴与近岸浅水区确有真实伤人风险，须保持安全距离。'
  },
  {
    code: 'AMZ-06',
    name: '美洲豹 (Jaguar)',
    mapping: '映射 VOL.17 B0085',
    habitat: '地面落叶层与密林树冠',
    passive: '【水陆树三栖】无视水域/沼泽/林冠惩罚',
    skill: '【颅骨粉碎之咬】从树冠隐身跃下造成 220% 穿甲物理伤害（无视护盾/龟甲增益）。',
    factCheck: '咬合力冠绝大型猫科（可咬穿龟甲与鳄鱼头骨），但对人类保持高度戒心而非无脑扑杀。'
  },
  {
    code: 'AMZ-07',
    name: '巨人食鸟蛛 (Goliath Spider)',
    mapping: '地穴陷阱伏击怪',
    habitat: '地面落叶层与密林树冠',
    passive: '【泥洞伏击】夜间攻速+20%，日间防翻倍',
    skill: '【刺激刚毛踢射】扇形附加 2 回合致盲（命中-40%）与过敏减速；佩戴护目镜饰品可 100% 免疫。',
    factCheck: '“食鸟”仅属偶发，毒液对人多为局部肿痛，真正的防御武器是踢出腹部倒钩刺激刚毛。'
  },
  {
    code: 'AMZ-08',
    name: '箭毒蛙 (Poison Dart Frog)',
    mapping: '微型警戒生物碱毒物',
    habitat: '地面落叶层与密林树冠',
    passive: '【警戒色生物碱】物理闪避+40%',
    skill: '【生物碱反噬】任何近战/徒手接触攻击者必定叠加 1 层神经剧毒（-8% HP/回合）；远程/魔法无伤清除 (AMZ-AC-03)。',
    factCheck: '野外毒性源于摄食特定有毒蚁螨的食物链积累，严禁徒手触碰野生箭毒蛙。'
  },
  {
    code: 'AMZ-09',
    name: '马平瓜里 (Mapinguari)',
    mapping: '原型映射 VOL.17 B0077 大地懒',
    habitat: '密林禁区与远古迷域',
    passive: '【厚皮长毛】正面钝击/穿刺减免 65%',
    skill: '【腐臭恶风】全场命中/攻击-25%；【腹口吞噬】张开腹部巨口造成真实伤害，此时集中攻击独眼/腹口可破防瘫痪。',
    factCheck: '亚马逊民间传说巨兽，民俗学者推测源于远古人类对晚更新世巨型地懒的集体记忆，但切勿将其当成现存科学发现。'
  },
  {
    code: 'AMZ-10',
    name: '库鲁皮拉 (Curupira)',
    mapping: '森林守护灵 / 戒律机制 Boss',
    habitat: '密林禁区与远古迷域',
    passive: '【自然戒律】Eco_Damage < 100 时中立观察',
    skill: '【反向脚印迷踪】反转十字键方向 15 秒并混淆小地图；【林间兽潮】召唤百兽惩戒贪婪采伐者 (AMZ-AC-04)。',
    factCheck: '脚掌朝后的红发森林守护神，专门惩戒滥砍林木与猎杀幼兽者，体现对自然法则的敬畏。'
  }
]
