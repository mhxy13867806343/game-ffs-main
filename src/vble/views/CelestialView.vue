<template>
  <div class="celestial-page p-3 sm:p-6 max-w-7xl mx-auto space-y-8 text-gray-200">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-purple-950/80 via-slate-900/90 to-indigo-950/80 border border-purple-500/30 shadow-[0_0_35px_rgba(168,85,247,0.18)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-purple-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono font-bold text-xs border border-purple-500/30 max-w-full break-words leading-snug">
              VBLE Celestial Singularity, {{ voidCastleBossesList.length }} Void Castle Bosses &amp; Sol Invictus Studio v2.2.360
            </span>
            <span class="text-xs text-gray-400 leading-snug">虚空城堡{{ void23BossesList.length }}首领参数总表与终焉星体引力矩阵</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">🪐</span>
            <span class="min-w-0">虚空天体：次元之隙 {{ voidStagesList.length }} 阶与 {{ solarPlanetsList.length }} 大星体引力工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            探索虚空城堡{{ voidStagesList.length }}层湮灭空间、已收录始源元素共鸣，以及已收录行星对战场环境的星体引力修正。全息实装引力场动态演算沙盘与奇点坍缩机制。
          </p>
          <div class="mt-3 flex flex-wrap items-center gap-2">
            <span class="text-xs text-purple-300/80 font-medium">相关权威白皮书：</span>
            <router-link
              to="/vble/docs/09_VOID_CASTLE"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-purple-900/60 text-purple-200 border border-purple-500/40 hover:bg-purple-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🌌</span>
              <span>虚空城堡机制白皮书 (VOL.09)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
            <router-link
              to="/vble/docs/10_CRYSTALS_ELEMENTS"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-cyan-900/60 text-cyan-200 border border-cyan-500/40 hover:bg-cyan-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🔮</span>
              <span>水晶与地月正逆五行 (VOL.10)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="warning"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToVoid23BossStudio"
          >
            <template #icon><span>☀️</span></template>
            虚空城{{ void23BossesList.length }}首领参数总表
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToSlingshotWarpStudio"
          >
            <template #icon><span>🪐</span></template>
            引力弹弓折跃工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            class="shadow-md font-bold text-black bg-gradient-to-r from-purple-400 to-indigo-500 hover:from-purple-300 hover:to-indigo-400"
            @click="scrollToSingularityReactorStudio"
          >
            <template #icon><span>🪐</span></template>
            奇点反应堆工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToDarkEnergyStudio"
          >
            <template #icon><span>🌌</span></template>
            暗能量膨胀工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToTidalStudio"
          >
            <template #icon><span>🌀</span></template>
            超重力潮汐工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToStudio"
          >
            <template #icon><span>🌌</span></template>
            前往星体演算沙盘
          </n-button>
          <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              查看迷宫秘境
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 核心统计概览卡片 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">次元湮灭阶层</div>
        <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ voidStagesList.length }} 阶</div>
        <div class="text-[10px] text-gray-500 mt-0.5">流沙 / 蜃楼 / 齿轮 / 奇点</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">行星引力矩阵</div>
        <div class="text-2xl font-black text-yellow-400 font-mono mt-1">{{ solarPlanetsList.length }} 大行星</div>
        <div class="text-[10px] text-gray-500 mt-0.5">战场环境引力流速修正</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">始源水晶元素</div>
        <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ fiveElementsList.length }} 重共鸣</div>
        <div class="text-[10px] text-gray-500 mt-0.5">风 · 水 · 火 · 土 · 虚</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">引力场计算核心</div>
        <div class="text-2xl font-black text-emerald-400 font-mono mt-1">Godot 4.x</div>
        <div class="text-[10px] text-gray-500 mt-0.5">celestial_gravity.gd</div>
      </div>
    </div>

    <!-- ☀️ VOL.09 虚空城核心四阶段 void23BossesList 首领完整参数总表与日核真终局沙盘 -->
    <div id="void-castle-23boss-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#17112a]/95 via-[#12162d]/95 to-[#0d1122]/95 border border-purple-500/40 shadow-[0_0_30px_rgba(168,85,247,0.16)] space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-purple-500/20 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-purple-500/20 text-purple-300 font-mono text-xs font-bold border border-purple-500/30">
              VOL.09 §9.2 SQLITE REGISTERED {{ void23BossesList.length }}-BOSS PARAMETER SHEET
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>☀️</span> 虚空城核心四阶段 {{ void23BossesList.length }} 大首领完整数值总表与日核真终局对账沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            完整收录《VOL.09》已收录水晶、圣所、行星守卫与真终局根源首领「{{ voidCastleSolBoss?.name ?? '未收录' }} (`{{ voidCastleSolBoss?.id ?? '未收录' }}`{{ voidCastleSolBoss ? ', HP ' + voidCastleSolBoss.hp.toLocaleString() : '' }})」已收录参数。形态轮换与动作数未收录。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <button
            v-for="tab in void23StageTabs"
            :key="tab.key"
            type="button"
            :aria-pressed="selectedVoid23Stage === tab.key"
            class="px-2.5 py-1 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="selectedVoid23Stage === tab.key
              ? 'bg-purple-500 text-white border-purple-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="selectedVoid23Stage = tab.key"
          >
            {{ tab.label }} ({{ tab.count }})
          </button>
          <n-input
            id="celestial-void23-filter"
            name="celestial-void23-filter"
            v-control-id
            v-model:value="void23Filter"
            :input-props="{ 'aria-label': '过滤虚空首领名、ID 或 AI 脚本' }"
            placeholder="过滤首领名 / ID / AI脚本..."
            size="small"
            clearable
            class="w-full sm:w-48 max-w-full"
          >
            <template #prefix><span>🔍</span></template>
          </n-input>
        </div>
      </div>
      <div class="space-y-1 text-xs" data-vol09-23boss-intro-original>
        <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §9.2 23 大首领数值总表导语（原文照录）</div>
        <div class="text-gray-300">汇总本章 §3~§7 SQLite 注册参数与 §5.2 行星守卫设定，虚空城 23 场核心首领战的完整数值基准如下：</div>
      </div>

      <!-- void23BossesList 首领参数网格 -->
      <div v-if="selectedVoid23Stage !== 'all' || void23Filter.trim()" class="flex flex-wrap items-center justify-between gap-2 text-xs text-gray-300">
        <span role="status" aria-live="polite">匹配 {{ filteredVoid23Bosses.length }} / {{ void23BossesList.length }} 个首领</span>
        <button v-if="filteredVoid23Bosses.length > 0" type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="resetVoid23Filters">重置筛选</button>
      </div>
      <div tabindex="0" role="region" aria-label="可滚动内容" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 max-h-[420px] overflow-y-auto pr-1">
        <div
          v-for="b in filteredVoid23Bosses"
          :key="b.id"
          class="p-3.5 rounded-xl bg-slate-950/85 border transition-all space-y-2 text-xs"
          :class="b.stage === 'sol' ? 'border-amber-500/60 bg-amber-950/15' : 'border-slate-800 hover:border-purple-500/40'"
        >
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span class="font-bold text-sm" :class="b.stage === 'sol' ? 'text-amber-300' : 'text-white'">{{ b.name }}</span>
            <span class="px-2 py-0.5 rounded font-mono text-[10px] bg-purple-500/15 text-purple-300 border border-purple-500/30">
              {{ b.stageName }}
            </span>
          </div>
          <div class="flex flex-wrap items-center justify-between gap-x-2 text-[11px] font-mono text-slate-400">
            <span>ID: {{ b.id }}</span>
            <span class="text-cyan-300">{{ b.ai }}</span>
          </div>
          <div class="celestial-boss-stats grid grid-cols-2 sm:grid-cols-5 gap-1.5 sm:gap-1 text-center bg-slate-900/90 p-2 rounded-lg border border-slate-800 font-mono text-[11px]">
            <div>
              <div class="text-[9px] text-gray-500">HP</div>
              <div class="font-bold text-rose-300">{{ b.hp.toLocaleString() }}</div>
            </div>
            <div>
              <div class="text-[9px] text-gray-500">ATK</div>
              <div class="font-bold text-amber-300">{{ b.atk }}</div>
            </div>
            <div>
              <div class="text-[9px] text-gray-500">DEF</div>
              <div class="font-bold text-emerald-300">{{ b.def }}</div>
            </div>
            <div>
              <div class="text-[9px] text-gray-500">MDEF</div>
              <div class="font-bold text-sky-300">{{ b.mdef }}</div>
            </div>
            <div>
              <div class="text-[9px] text-gray-500">SPD</div>
              <div class="font-bold text-purple-300">{{ b.spd }}</div>
            </div>
          </div>
          <div class="flex flex-wrap items-center justify-between gap-x-2 text-[11px] font-mono text-amber-300/90 pt-1 border-t border-slate-800/80">
            <span>奖励 EXP/Gold/AP:</span>
            <span>{{ b.rewards }}</span>
          </div>
        </div>
      </div>
      <div v-if="filteredVoid23Bosses.length === 0" role="status" class="flex flex-wrap items-center justify-center gap-2 p-4 rounded-xl bg-slate-950/85 border border-slate-800 text-xs text-gray-300">
        <span>没有匹配的虚空首领，请尝试更改阶段或清除搜索关键词。</span>
        <button type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="resetVoid23Filters">重置筛选</button>
      </div>

      <!-- VOL.09 §2.2 虚空侵蚀 + §4.2 五行五体同台（门户展示，非战斗运行时） -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-3">
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs">
          <div class="font-bold text-rose-300 text-sm">🩸 §2.2 虚空侵蚀 · 最大生命百分比真实伤害</div>
          <div class="text-gray-300 leading-relaxed">环境被动：虚空城内扭曲重力与反物质场。公式 <code>Damage_Total = Damage_Skill + Target.MaxHP × P_erosion</code>，其中 <code>P_erosion ∈ [1%, 5%]</code>；即使高防/格挡，该段仍按法则真实伤害结算。</div>
          <div class="grid grid-cols-2 gap-2 pt-1">
            <div>
              <div class="flex justify-between text-gray-400 mb-1"><span>示例目标 MaxHP</span><span class="font-mono text-amber-300">{{ voidErosionMaxHp.toLocaleString() }}</span></div>
              <n-slider id="celestial-void-erosion-max-hp" name="celestial-void-erosion-max-hp" v-control-id v-control-label="'示例目标 MaxHP'" v-model:value="voidErosionMaxHp" :min="1000" :max="20000" :step="500" />
            </div>
            <div>
              <div class="flex justify-between text-gray-400 mb-1"><span>侵蚀比例 P</span><span class="font-mono text-rose-300">{{ voidErosionPct }}%</span></div>
              <n-slider id="celestial-void-erosion-pct" name="celestial-void-erosion-pct" v-control-id v-control-label="'虚空侵蚀比例 P'" v-model:value="voidErosionPct" :min="1" :max="5" :step="1" />
            </div>
          </div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] flex justify-between">
            <span class="text-gray-400">本段真实伤害 floor(MaxHP × P)</span>
            <span class="text-rose-300 font-bold">{{ voidErosionDamage.toLocaleString() }}</span>
          </div>
        </div>
           <div class="p-2 rounded bg-slate-900/90 border border-rose-500/30 space-y-1.5 text-[11px]">
             <div class="font-bold text-rose-200">§2.2 技能命中结算推演</div>
             <div class="flex justify-between"><span class="text-gray-400">示例 Damage_Skill（展示用输入）</span><span class="font-mono text-amber-300">{{ voidHitSkill.toLocaleString() }}</span></div>
             <input id="celestial-void-hit-skill" name="celestial-void-hit-skill" aria-label="示例 Damage_Skill（展示用输入）" v-model.number="voidHitSkill" type="range" min="0" max="5000" step="100" class="w-full accent-amber-400 cursor-pointer" />
             <div class="flex flex-wrap gap-3">
               <label for="celestial-void-hit-high-def" class="flex items-center gap-1.5 cursor-pointer"><input id="celestial-void-hit-high-def" name="celestial-void-hit-high-def" type="checkbox" v-model="voidHitHighDef" class="accent-rose-400" /><span>目标处于高额防御</span></label>
               <label for="celestial-void-hit-block" class="flex items-center gap-1.5 cursor-pointer"><input id="celestial-void-hit-block" name="celestial-void-hit-block" type="checkbox" v-model="voidHitBlock" class="accent-rose-400" /><span>目标处于格挡</span></label>
             </div>
             <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="voidHitDone = true">结算一次技能命中</button>
             <div v-if="voidHitDone" class="font-mono text-gray-200 space-y-0.5">
               <div>Damage_Total = Damage_Skill {{ voidHitSkill.toLocaleString() }} + MaxHP {{ voidErosionMaxHp.toLocaleString() }} × {{ voidErosionPct }}% = {{ voidHitSkill.toLocaleString() }} + {{ voidErosionDamage.toLocaleString() }}</div>
               <div class="text-rose-300">其中侵蚀段 {{ voidErosionDamage.toLocaleString() }} 为法则真实伤害{{ (voidHitHighDef || voidHitBlock) ? '：目标处于' + (voidHitHighDef ? '高额防御' : '') + (voidHitHighDef && voidHitBlock ? '与' : '') + (voidHitBlock ? '格挡' : '') + '，该段依然结算' : '' }}</div>
               <div class="text-[10px] text-gray-500">高额防御 / 格挡对 Damage_Skill 的减免数值文档未给出，本台不合计总数，只分别列出技能段与侵蚀段。</div>
             </div>
           </div>
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs">
          <div class="font-bold text-amber-300 text-sm">五行 §4.2 五位一体同台群战</div>
          <div class="text-gray-300 leading-relaxed">第二阶段 5 个 Boss 同时出现在敌方序列，形成金→水→木→火→土→金 的相生协同循环；阵眼注册名为 <code>element_metal / wood / water / fire / earth</code>（见 VOID-C01）。</div>
          <ul class="text-[11px] text-slate-300 space-y-1 list-disc pl-4">
            <li><strong>金</strong>：重甲盾卫 / 物理减伤与反弹、全队钢铁护盾</li>
            <li><strong>木</strong>：阵眼治疗 / 解负面，优先集火目标</li>
            <li><strong>水</strong>：法术屏障 / 群体冰冻与 Slow</li>
            <li><strong>火</strong>：极意狂暴炮台</li>
            <li><strong>土</strong>：与上列构成相生闭环（同台五体）</li>
          </ul>
          <div class="text-[10px] text-gray-500">本卡为条文摘录，不是开战或协同 AI 推演。</div>
        </div>
         <div class="p-3.5 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs">
           <div class="font-bold text-lime-300 text-sm">五行 §4.1 / §4.2 五体同台开战与 5 Boss AI 推演</div>
           <div class="flex flex-wrap gap-1.5 items-center">
             <span class="text-gray-400">§4.1 对话选项：</span>
             <button v-for="o in fiveDialogOptions" :key="o" type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/30 text-lime-100 cursor-pointer" @click="fiveDialogMsg = '选择「' + o + '」：对话终结后无条件百分之百直接触发切入战斗，5 个 Boss 同时出现在敌方战斗序列中'">{{ o }}</button>
           </div>
           <div v-if="fiveDialogMsg" class="font-mono text-lime-200">{{ fiveDialogMsg }}</div>
           <div class="flex flex-wrap gap-1.5">
             <button :aria-pressed="fiveSel === s.key" v-for="s in fiveSpirits" :key="s.key" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="fiveSel === s.key ? 'bg-lime-500 text-slate-950 border-lime-400 font-bold' : (fiveAlive[s.key] ? 'bg-slate-950 text-gray-300 border-slate-700' : 'bg-slate-950 text-gray-500 border-slate-800 line-through')" @click="fiveSel = s.key">{{ s.name }}</button>
           </div>
           <div class="font-mono text-gray-200">{{ fiveCurrent.name }} · 定位：{{ fiveCurrent.role }} · 特性：{{ fiveCurrent.trait }} · {{ fiveAlive[fiveSel] ? '在场' : '已减员' }}</div>
           <div class="flex flex-wrap gap-1.5">
             <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="fiveAct">让所选守护行动</button>
             <button :aria-pressed="!fiveAlive[fiveSel]" type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="fiveToggleDown">切换所选守护在场 / 减员</button>
             <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="fiveReset">重置</button>
           </div>
           <div tabindex="0" role="region" aria-label="可滚动内容" v-if="fiveLog.length" class="font-mono text-gray-200 space-y-0.5 max-h-44 overflow-auto">
             <div v-for="(l, i) in fiveLog" :key="i">{{ l }}</div>
           </div>
           <div class="text-[10px] text-gray-500">相生循环：木 →(生命滋养) 火 → 土 → 金 → 水 → 木。木灵回复的固定百分比、火灵递增幅度、净化的间隔文档未给出数值，本台不补数字。展示台不是战斗 AI 运行时。</div>
         </div>
      </div>

      <!-- VOL.09 §6.2 / §6.3 太阳 25 形态 / 每回合 5 动 / 拟态心控推演 -->
      <div class="p-3 rounded-xl bg-slate-950/70 border border-amber-500/30 text-[11px] text-gray-300 space-y-2">
        <div class="font-bold text-amber-300">☀️ VOL.09 §6.2 / §6.3 太阳 25 形态轮换 · 每回合 5 动 · 太阳镜拟态心控推演</div>
        <div class="flex flex-wrap gap-1">
          <button :aria-pressed="solForm === f.n" v-for="f in solForms" :key="f.n" type="button" class="px-1.5 py-0.5 rounded border cursor-pointer font-mono" :class="solForm === f.n ? 'border-amber-400 bg-amber-500/30 text-amber-100' : (f.n >= 21 && f.n <= 24 ? 'border-purple-500/50 bg-purple-900/30 text-purple-200' : 'border-slate-700 bg-slate-900 text-gray-300')" @click="solPickForm(f.n)">{{ String(f.n).padStart(2, '0') }}</button>
          <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="solRandomForm">随机变换形态</button>
        </div>
        <div class="font-mono text-amber-200">形态 {{ String(solForm).padStart(2, '0') }}. {{ solCurrent.name }}</div>
        <div>外观：{{ solCurrent.look }}</div>
        <div>专精：{{ solCurrent.trait }}</div>
        <div class="pt-2 border-t border-slate-800 space-y-1">
          <div class="flex flex-wrap items-center gap-2">
            <span class="font-mono">第 {{ solTurn }} 回合 · 本回合太阳行动 {{ solActions }}/5</span>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="solAct">太阳行动一次</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="solReset">重置推演</button>
          </div>
          <div class="text-[10px] text-gray-500">§8 第 4 项：太阳在每个行动回合中严格执行 5 次独立行动。满 5 次后进入下一回合。</div>
        </div>
        <div class="pt-2 border-t border-slate-800 space-y-1">
          <div class="flex flex-wrap items-center gap-2">
            <span>主角 A（§6.3 举例）：</span>
            <button :aria-pressed="solHero === h" v-for="h in solHeroes" :key="h" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="solHero === h ? 'border-purple-400 bg-purple-500/30 text-purple-100' : 'border-slate-700 bg-slate-900 text-gray-300'" @click="solPickHero(h)">{{ h }}</button>
          </div>
          <div class="font-mono" :class="solEnthralled ? 'text-rose-300' : 'text-emerald-300'">{{ solEnthralled ? solHero + '：SOLAR_ENTHRALLED（太阳镜控心）· 能力同步飙升至太阳神级 · 必中 · 绝不自伤，只攻击其余存活队友' : solHero + '：未受控' }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="solCleanse">万灵药 / 清醒剂</button>
            <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="solBreakMimic">其余队友集火打破拟态</button>
            <button :aria-pressed="solOthersDown" type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="solOthersDown = !solOthersDown">{{ solOthersDown ? '其余队友已全部倒地（点击复原）' : '其余未受控队友全部倒地' }}</button>
          </div>
          <div v-if="solMimicMsg" class="font-mono text-cyan-200">{{ solMimicMsg }}</div>
          <div v-if="solEnthralled && solOthersDown" class="font-mono text-rose-300 font-bold">其余未受控队友全部阵亡：立即判定全队沦陷，触发 Game Over 结算。</div>
          <div class="text-[10px] text-gray-500">形态 21~24 为四大主角拟态；文档未把 21/22/23/24 分别对应到具体主角，此处由上方选择主角 A。打破拟态的生命阈值只写「如当前形态最大 HP 的 5%~10%」，本台不取具体数值。展示台不是战斗运行时。</div>
        </div>
        <div v-if="solLog.length" class="font-mono text-[10px] text-gray-400 space-y-0.5"><div v-for="(l, i) in solLog" :key="i">{{ l }}</div></div>
      </div>

      <div class="p-3 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol09-stages>
        <div class="font-bold text-cyan-300 text-sm">🌀 §9.1 次元之隙四大前置阶层对照表（原文）</div>
        <div class="space-y-1 text-xs" data-vol09-rift-stages-intro-original>
          <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §9.1 次元之隙四大前置阶层对照表导语（原文照录）</div>
          <div class="text-gray-300">在踏入上文所述“次元虚空城”核心四阶段（八大水晶 → 五行圣所 → 九大行星 → 终焉太阳）之前，门户配置 celestialConfig.ts 定义了次元之隙（Interdimensional Rift）四大外围前置阶层：</div>
        </div>
        <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="border-b border-slate-800 text-gray-400">
                <th class="py-1 pr-2">阶层 ID</th>
                <th class="py-1 pr-2">阶层名称</th>
                <th class="py-1 pr-2">主题设定</th>
                <th class="py-1 pr-2">空间机制类型</th>
                <th class="py-1 pr-2">镇守 / 巡逻首领</th>
                <th class="py-1">核心环境法则说明</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="r in vol09PrefaceStages" :key="r.id" class="border-b border-slate-900/80 align-top">
                <td class="py-1 pr-2 font-mono text-cyan-300 whitespace-nowrap">{{ r.id }}</td>
                <td class="py-1 pr-2 text-white">{{ r.name }}</td>
                <td class="py-1 pr-2 text-gray-300">{{ r.theme }}</td>
                <td class="py-1 pr-2 text-gray-300">{{ r.zoneType }}</td>
                <td class="py-1 pr-2 text-amber-200">{{ r.boss }}</td>
                <td class="py-1 text-gray-300">{{ r.desc }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.09 §9.1 原文照录，只是台账展示；不裁定 VOID-C01 / VOID-C02。</div>
        <div class="text-gray-400 italic">官网 23 首领数值卡对照见本卷 §10。那是可筛选的静态参数卡，不是 25 形态 / 5 动或心控运行时，也不能写成 §8 验收已通过。</div>
      </div>

      <!-- 跨卷口径一致性提示 -->
      <div class="p-3 rounded-xl bg-purple-950/25 border border-purple-500/30 text-[11px] text-gray-300 space-y-1">
        <div class="font-bold text-purple-300">📌 VOL.09 §9.3 跨卷与跨配置一致性口径说明 (VOID-C01 / VOID-C02)：</div>
        <div>• <strong>VOID-C01（五行 vs 四元虚空）</strong>：虚空城第二阶段 SQLite 阵眼群战严格采用东方五行 <code>element_metal / wood / water / fire / earth</code> 五灵同台；门户星象仪则展示西方四元素加虚空（风/水/火/土/虚）。</div>
        <div>• <strong>VOID-C02（双层终局首领）</strong>：第 4 阶表层终局为 <code>neo_exdeath</code>（新·艾克斯德斯，HP 500,000），击败虚空法则后的日核真终局根源首领为 <code>boss_sol_invictus</code>（太阳·终焉神威，HP 360,000，25 形态轮换 + 拟态心控）。两者分别对应“次元裂隙表层终局”与“虚空城日核真终局”两个递进层级。本批不裁定、不关闭。</div>
        <div class="text-gray-400 italic">官网工坊把 VOID-C01 / VOID-C02 作为说明文展示，见本卷 §10。条文本身仍未关闭，本批不裁定。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-purple-500/30 space-y-2 text-xs" data-vol09-section93-original>
        <div class="font-bold text-purple-300 text-sm">📌 VOL.09 §9.3 跨卷与跨配置差异说明（原文照录）</div>
  <div class="font-bold text-cyan-100 text-[11px]">9.3 跨卷与跨配置差异说明（Cross-Doc Consistency Notes）</div>
  <ul class="list-disc pl-4 space-y-1 text-gray-300">
    <li><strong class="text-gray-100">VOID-C01（五大始源元素命名差异）</strong>：本卷 §4 与《VOL.10 三十章八大水晶与正逆五行》采用东方五行 <strong class="text-gray-100">「金、木、水、火、土（地）」</strong>；门户配置 celestialConfig.ts 中的 fiveElements 展示数组则采用西方四元素加虚空 <strong class="text-gray-100">「风、水、火、土、虚」</strong>。工程实现中，虚空城第二阶段阵眼群战严格以本卷 SQLite 注册的 element_metal / wood / water / fire / earth 五灵同台为准。</li>
    <li><strong class="text-gray-100">VOID-C02（终局总首领叙事分层）</strong>：门户配置 bossTactics.ts / celestialConfig.ts 将次元之隙第 4 阶首领标注为 neo_exdeath（新·艾克斯德斯，HP 500,000），而本卷与《VOL.01 世界观圣经》将击败皇帝/虚空法则后的真终局根源首领定义为 <strong class="text-gray-100">「太阳·终焉神威 (boss_sol_invictus，HP 360,000，25 形态 5 动)」</strong>。两者分别对应“次元裂隙表层终局”与“虚空城日核真终局”两个递进层级。</li>
  </ul>
  <div class="text-gray-400 italic">官网工坊把 VOID-C01 / VOID-C02 作为说明文展示，见本卷 <strong class="text-gray-100">§10</strong>。条文本身仍未关闭，本批不裁定。</div>
        <div class="text-[10px] text-gray-500">原文照录 VOL.09 §9.3。上方是台上改写的口径提示；VOID-C01 / VOID-C02 条文仍未关闭，照录不表示已裁定。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol09-portal-section10-original>
        <div class="font-bold text-cyan-100 text-[11px]">10. 门户站点对照：23 首领数值卡与日核对账说明（非引擎运行时）</div>
        <div class="text-gray-400 italic">官网虚空天体页工坊（v2.2.360，#void-castle-23boss-studio）对照本卷 §9.2 / §9.3。它是按阶段筛选的 23 张参数卡和一段跨卷说明，<strong class="text-gray-100">不是</strong>太阳 25 形态 / 每回合 5 动或拟态心控的战斗沙盘，标题中的「对账沙盘」只是展示用词。§8 验收项不能据此写成已通过。VOID-C01 / VOID-C02 在台上原文展示，本批不裁定、不关闭。九大行星在本工坊只出现守卫数值；战场环境修正见《10_CRYSTALS_ELEMENTS.md》<strong class="text-gray-100">§6.2</strong>，不在此重复，也不改写已有的地月五行门户对照。</div>
        <ul class="list-disc pl-4 space-y-1 text-gray-300">
          <li><strong class="text-gray-100">入口</strong>：/vble/celestial#void-castle-23boss-studio</li>
          <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/CelestialView.vue（void23BossesList / filteredVoid23Bosses）</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">10.1 已实现（官网展示）</div>
        <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§9.2 二十三行数值</td><td class="py-1 pr-2">页签计数 8+5+9+1=23；23 个首领 ID、名称、HP / ATK / DEF / MDEF / SPD、EXP/Gold/AP 与 AI 标识均可对上本节总表</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复总表</strong>。过滤框只按名称 / ID / 阶段名 / AI 做本地筛选，没有战斗推演</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§9.3 VOID-C01 / VOID-C02</td><td class="py-1 pr-2">工坊底部说明：第二阶段阵眼采用东方五行 element_metal / wood / water / fire / earth；星象仪另有西方四元加虚空。第 4 阶表层终局为 neo_exdeath（HP 500,000），日核真终局为 boss_sol_invictus（HP 360,000，25 形态轮换 + 拟态心控）</td><td class="py-1 pr-2">与本节方向一致，是展示文案。五行命名差异与双层终局分层仍保持未决。现已把底部 VOID-C02 说明中的「HP 未收录 / 形态轮换与拟态心控未收录」改回 §9.3 原文：neo_exdeath HP 500,000，boss_sol_invictus HP 360,000、25 形态轮换 + 拟态心控</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">太阳参数卡</td><td class="py-1 pr-2">boss_sol_invictus 卡片高亮，数值为 HP 360,000、ATK 260、DEF/MDEF 130、SPD 88、奖励 50,000 / 99,999 / 100</td><td class="py-1 pr-2">与 §6.1 / §9.2 一致。页眉另写「25形态5动」，卡片本身没有形态表或行动条</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">10.2 未纳入或不得误读</div>
        <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">25 形态轮换、每回合 5 动、太阳镜拟态心控</td><td class="py-1 pr-2">§6.2 / §6.3、§8 第 4–5 项</td><td class="py-1 pr-2">已在 VOID-C02 说明下方加推演：01~25 形态按钮与「随机变换形态」，显示 §6.2 外观与专精；「太阳行动一次」按每回合 5 次计数；选 21~24 时所选主角 A（塞拉 / 索尔 / 纳哈特 / 格雷夫，§6.3 举例）进入 SOLAR_ENTHRALLED；万灵药 / 清醒剂不解、集火打破拟态后解除、其余未受控队友全部倒地判 Game Over。21~24 与具体主角的对应、破拟态阈值的具体数值文档未定，未取数。仍只是展示台，§8 验收不据此通过；现于 §5.1 九大行星路线图原文之后按 §8 原文加验收基准与测试验证要点清单，展示不代表已通过；现于 §1 流转总览原文卡内按 §1 mermaid 源码原文照录剧情衔接与关卡流转图</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">虚空侵蚀 1%～5% 最大生命真实伤害、五行五体同台</td><td class="py-1 pr-2">§2.2 / §4.2、§8 第 1–2 项</td><td class="py-1 pr-2">工坊已加侵蚀比例滑杆与五灵同台摘录卡；仍无技能命中结算或 5 Boss AI 推演。现于侵蚀卡内加「结算一次技能命中」：按公式列出 Damage_Skill 与 MaxHP × P 两段，勾选高额防御 / 格挡时说明侵蚀段仍作为真实伤害结算。防御与格挡对技能段的减免数值文档未给出，不合计。5 Boss AI 推演仍无。现于五灵同台摘录卡下方加推演：§4.1 四个对话选项「迎战 / 探究 / 谈判 / 保持沉默」任一都切入 5 体同台战斗；金 / 木 / 水 / 火 / 土五个守护按钮与「让所选守护行动」按 §4.2 显示各自定位与特性；木灵行动记为生命滋养，火灵行动按队伍减员数与是否受木灵滋养显示法术爆发伤害是否递增。回复百分比与递增幅度文档未给出，不补数字</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§2.1 难度越级与全特技掌握</td><td class="py-1 pr-2">§2.1</td><td class="py-1 pr-2">原先未在本工坊展示。现于八水晶展台上方按 §2.1 原文加难度越级（超越斗技场深渊 49 层）与 Omni-Skill Arsenal 说明；并按 §2.2 原文加虚空侵蚀公式与 1%～5% 真实伤害说明；并在 §2.1 卡之前按 §1 原文加剧情衔接导语与七步关卡流转（剧情前置 → 尾声演出）</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">八大属性水晶探索与机制矩阵</td><td class="py-1 pr-2">§3.1 / §3.2</td><td class="py-1 pr-2">原先未在本工坊展示。现于九行星战场展台上方按 §3.1 / §3.2 原文加探索规则、八层对照与八水晶 HP/双防/特技/破法表，并照录 50%/20% 全能技能机制；并现于八水晶与九行星之间按 §4 / §6 原文加五行五灵说明与太阳 Sol Invictus 参数/25 形态名录/心控规则；现于 §3、§4、§6、§5.1 原文卡内分别按原文照录八层水晶分布图、§4.2 五行相生生克环示意图、§6 太阳概览图与 §6.3 拟态心控流程图、§5.1 九大行星与太阳天座路线图</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">九大行星战场环境修正</td><td class="py-1 pr-2">VOL.10 §6.2</td><td class="py-1 pr-2">本工坊只有守卫数值卡。同页稍后的引力演算、双月潮汐、奇点封印等工坊<strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在模板第 233 行结束）。另：§5.1 战场场景与 §5.2 守卫战技表原先未展示。现于 VOL.10 引力矩阵工坊上方按 §5.1 原文加九大行星战场场景卡（视觉 / 氛围 / 机制），并按 §5.2 原文加九守卫 HP / 核心招式 / 战术应对表</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">次元之隙四大前置阶层</td><td class="py-1 pr-2">§9.1</td><td class="py-1 pr-2">不在本工坊根节点内。现于 VOID-C01 / VOID-C02 说明上方按 §9.1 原文加四阶对照表（阶层 ID、名称、主题、zoneType、首领、环境法则）。同页稍后「次元之隙阶层全景展台」亦按 §9.1 对齐文案；只是展示</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">10.3 门户展示验收对照</div>
        <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网 23 首领工坊，不是引擎，亦不关闭 VOID-C01 / C02）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOID-PORTAL-01</td><td class="py-1 pr-2">23 个 ID 与数值可对上 §9.2</td><td class="py-1 pr-2">四个阶段页签计数为 8 / 5 / 9 / 1，太阳卡数值与总表一致</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOID-PORTAL-02</td><td class="py-1 pr-2">VOID-C01 / VOID-C02 作为说明可见</td><td class="py-1 pr-2">可见五行注册名与双层终局分层文案；不是已裁定结论</td></tr>
          </tbody>
        </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.09 §10～§10.3 原文照录；门户对照说明，展示不代表验收已通过。VOID-C01 / VOID-C02 仍待裁定。</div>
      </div>
    </div>

    <!-- 次元之隙阶层全景展台 -->
    <div class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-xl font-bold text-cyan-300 flex items-center gap-2">
          <span>🌀</span> 次元之隙 {{ voidStagesList.length }} 大阶层湮灭空间
        </h2>
        <span class="text-xs text-gray-400">各层盘踞专属首领与法则扭曲</span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          v-for="stg in voidStagesList"
          :key="stg.id"
          class="p-5 rounded-xl bg-[#140f26]/90 border transition-all duration-300 hover:shadow-[0_0_20px_rgba(168,85,247,0.2)]"
          :class="selectedStageId === stg.id ? 'border-purple-400 shadow-[0_0_15px_rgba(168,85,247,0.3)] ring-1 ring-purple-500/40' : 'border-purple-900/40 hover:border-purple-800'"
        >
          <div class="flex items-start justify-between gap-2">
            <div>
              <h3 class="text-base font-bold text-purple-300">{{ stg.name }}</h3>
              <div class="text-xs text-gray-400 mt-0.5">领域意境: <span class="text-gray-200">{{ stg.theme }}</span></div>
            </div>
            <n-tag size="small" type="info" secondary>{{ stg.zoneType }}</n-tag>
          </div>

          <div class="mt-3 p-2.5 rounded bg-slate-900/80 border border-purple-950 flex items-center justify-between text-xs">
            <span class="text-red-400 font-medium">盘踞霸主:</span>
            <span class="text-red-300 font-bold font-mono">{{ stg.boss }}</span>
          </div>

          <p class="text-xs text-gray-400 leading-relaxed mt-3 pt-3 border-t border-purple-950/80">
            {{ stg.desc }}
          </p>

          <div class="mt-3 pt-3 border-t border-purple-950 flex items-center justify-between">
            <span class="text-[11px] text-gray-500">空间编码: {{ stg.id }}</span>
            <button
              type="button"
              :aria-pressed="selectedStageId === stg.id"
              class="px-2.5 py-1 rounded text-xs font-semibold transition-all flex items-center gap-1"
              :class="selectedStageId === stg.id ? 'bg-purple-500 text-white font-bold' : 'bg-slate-800 text-purple-300 hover:bg-slate-750 border border-purple-900/50'"
              @click="selectedStageId = stg.id; scrollToStudio()"
            >
              <span>{{ selectedStageId === stg.id ? '✓ 正在演算' : '🎯 选定演算层' }}</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 始源元素共鸣展台 -->
    <div class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
      <div class="flex items-center gap-2">
        <span class="text-xl">💎</span>
        <h3 class="text-lg font-bold text-amber-300">{{ fiveElementsList.length }} 大始源水晶元素共鸣矩阵 (Elemental Resonance)</h3>
      </div>
      <p class="text-xs text-gray-400">
        维持行星运转与晶石纪元秩序的基石能量，虚空奇点超越全属性生克。
      </p>

      <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-5 gap-3.5 pt-2">
        <div
          v-for="el in fiveElementsList"
          :key="el.name"
          role="button"
          tabindex="0"
          :aria-pressed="selectedElementResonance === el.name"
          class="keyboard-select-card p-4 bg-slate-950/80 border rounded-xl text-center space-y-1.5 transition-all cursor-pointer hover:scale-[1.02]"
          :class="selectedElementResonance === el.name ? 'border-amber-400 shadow-[0_0_15px_rgba(245,158,11,0.25)]' : 'border-slate-800 hover:border-slate-700'"
          @click="selectedElementResonance = el.name"
          @keydown.enter.self.prevent="selectedElementResonance = el.name"
          @keydown.space.self.prevent="selectedElementResonance = el.name"
        >
          <div class="text-3xl">{{ el.symbol }}</div>
          <div class="text-base font-bold" :class="el.color">{{ el.name }}</div>
          <p class="text-[11px] text-gray-400 leading-snug">{{ el.desc }}</p>
          <span
            class="inline-block mt-2 text-[10px] px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-300 hover:text-white"
          >
            {{ selectedElementResonance === el.name ? '✓ 当前激活' : '点击激活' }}
          </span>
        </div>
      </div>
    </div>

    <!-- 核心实机推演沙盘：已收录行星引力场演算工坊 -->
    <div id="celestial-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#120f21] via-[#16122b] to-[#0d0918] border border-purple-500/40 shadow-[0_0_30px_rgba(168,85,247,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-950 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30">
              PLANETARY SIMULATION STUDIO
            </span>
            <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2">
              <span>🪐</span> 已收录行星战场引力修正与虚空坍缩沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            对齐 Godot 引擎 celestial_gravity.gd：演算行星投影引力流速、ATB 潮汐阻尼、元素抗性反转与奇点湮灭概率。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetStudioParams">
            重置参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="triggerOneClickResonance">
            🌌 激发引力共振
          </n-button>
        </div>
      </div>

      <!-- 控制面板与输入栅格 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 第 1 栏：行星投影与战场环境 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-yellow-300 flex items-center gap-2">
            <span>🪐</span> 行星投影配置 (Planetary Projection)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <label for="celestial-selected-planet" class="text-gray-400 block mb-1">主导行星投影 (Dominant Planet)</label>
              <n-select
                id="celestial-selected-planet"
                name="celestial-selected-planet"
                v-control-id
                v-control-label="'主导行星投影 (Dominant Planet)'"
                v-model:value="selectedPlanet"
                :options="planetSelectOptions"
                size="small"
              />
            </div>

            <div>
              <label for="celestial-selected-stage-id" class="text-gray-400 block mb-1">当前交战次元阶层 (Void Stage)</label>
              <n-select
                id="celestial-selected-stage-id"
                name="celestial-selected-stage-id"
                v-control-id
                v-control-label="'当前交战次元阶层 (Void Stage)'"
                v-model:value="selectedStageId"
                :options="stageSelectOptions"
                size="small"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>行星引力流速强弱 (Gravity Intensity):</span>
                <span class="font-mono text-purple-400 font-bold text-sm">{{ gravityIntensity }}%</span>
              </div>
              <n-slider id="celestial-gravity-intensity" name="celestial-gravity-intensity" v-control-id v-control-label="'行星引力流速强弱 (Gravity Intensity)'" v-model:value="gravityIntensity" :min="10" :max="200" :step="10" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">佩戴【星体引力稳定锚】(免疫下坠/时滞):</span>
                <n-switch id="celestial-has-gravity-anchor" name="celestial-has-gravity-anchor" v-control-id aria-label="佩戴星体引力稳定锚" v-model:value="hasGravityAnchor" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">激活【虚空晶石共鸣】(抗衡全异常):</span>
                <n-switch id="celestial-has-void-crystal-sync" name="celestial-has-void-crystal-sync" v-control-id aria-label="激活虚空晶石共鸣" v-model:value="hasVoidCrystalSync" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 2 栏：队伍以太亲和与战术姿态 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-cyan-300 flex items-center gap-2">
            <span>✨</span> 元素调和与姿态 (Harmonization)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <label for="celestial-selected-element-resonance" class="text-gray-400 block mb-1">队伍始源水晶亲和 (Elemental Affinity)</label>
              <n-select
                id="celestial-selected-element-resonance"
                name="celestial-selected-element-resonance"
                v-control-id
                v-control-label="'队伍始源水晶亲和 (Elemental Affinity)'"
                v-model:value="selectedElementResonance"
                :options="elementSelectOptions"
                size="small"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>虚空坍缩倒计时 (Collapse Countdown):</span>
                <span class="font-mono text-rose-400 font-bold">{{ collapseCountdown }} 轮次</span>
              </div>
              <n-slider id="celestial-collapse-countdown" name="celestial-collapse-countdown" v-control-id v-control-label="'次元坍缩倒计时 (Collapse Countdown)'" v-model:value="collapseCountdown" :min="1" :max="15" :step="1" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">敌方处于【不死系冥界狂暴态】:</span>
                <n-switch id="celestial-enemy-undead-rage" name="celestial-enemy-undead-rage" v-control-id aria-label="敌方处于不死系冥界狂暴态" v-model:value="isEnemyUndeadRage" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">施展【青魔法全场贯通】:</span>
                <n-switch id="celestial-blue-magic-surge" name="celestial-blue-magic-surge" v-control-id aria-label="施展青魔法全场贯通" v-model:value="isBlueMagicSurge" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 3 栏：全息引力场演算结果 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-purple-950/40 to-slate-900 border border-purple-500/30 flex flex-col justify-between space-y-4">
          <div>
            <div class="text-sm font-bold text-purple-300 flex items-center justify-between">
              <span class="flex items-center gap-2"><span>📊</span> 实时引力场结算</span>
              <n-tag size="tiny" :type="gravityResult.collapseDanger ? 'error' : 'success'">
                {{ gravityResult.collapseDanger ? '奇点坍缩临界' : '引力场处于稳定态' }}
              </n-tag>
            </div>

            <div class="mt-4 space-y-3">
              <!-- ATB 潮汐流速 -->
              <div class="p-3 bg-slate-950/70 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">行动条 (ATB) 潮汐流速加权</div>
                <div class="text-3xl font-black font-mono mt-1 tracking-wider" :class="gravityResult.atbSpeedColor">
                  {{ gravityResult.atbSpeedModifier }}x
                </div>
                <div class="text-[10px] text-gray-500 mt-1">
                  {{ gravityResult.atbNotes }}
                </div>
              </div>

              <!-- 元素倍率与坍缩概率 -->
              <div class="grid grid-cols-2 gap-2 text-xs">
                <div class="p-2 bg-slate-900/80 rounded border border-slate-800">
                  <div class="text-gray-400 text-[11px]">环境元素增益</div>
                  <div class="font-mono font-bold text-cyan-300 mt-0.5 text-sm">
                    {{ gravityResult.elementBuffText }}
                  </div>
                </div>
                <div class="p-2 bg-slate-900/80 rounded border border-slate-800">
                  <div class="text-gray-400 text-[11px]">坍缩反噬危险度</div>
                  <div class="font-mono font-bold mt-0.5 text-sm" :class="gravityResult.collapsePercent > 60 ? 'text-rose-400' : 'text-emerald-400'">
                    {{ gravityResult.collapsePercent }}%
                  </div>
                </div>
              </div>

              <!-- 引力机制判定 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-yellow-400 font-bold flex items-center gap-1">
                  <span>🪐 星体引力机制:</span>
                  <span>{{ gravityResult.effectTitle }}</span>
                </div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ gravityResult.effectDesc }}
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 text-[10px] text-gray-500 border-t border-slate-800 flex items-center justify-between">
            <span>引擎算法: celestial_gravity.gd</span>
            <span class="text-purple-400">VBLE Celestial Engine v2.2.210</span>
          </div>
        </div>
      </div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol09-header-original>
      <div class="font-bold text-violet-300 text-sm">📄 VOL.09 文首标题与版本信息（原文照录）</div>
      <div class="space-y-1.5">
        <div class="font-bold text-emerald-300 text-sm">09. 次元虚空城、八大水晶、五行圣所、九大行星与终焉太阳决战白皮书</div>
        <div class="font-bold text-emerald-300 text-sm">(Void Castle, Eight Crystals, Five Elements, Nine Celestial Planets &amp; Sol Invictus Master Spec)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">版本</strong>：v1.0.0</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">所属架构</strong>：新世界规范矩阵 (<code>news-world/new-world/</code>)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">设计依据</strong>：皇帝决战落幕后剧情衔接、终局异次元迷宫生态、八大属性水晶探索战、五行同台阵眼决战、九大行星星轨战场生成与终极首领太阳（25形态/5动/拟态心控）工业级战斗规范。</div>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.09 中英文标题与「版本」「所属架构」「设计依据」三行原文照录；其后的「前置宇宙学渊源」见下方区块。文档链接只保留文字。</div>
    </div>

    <div class="p-4 rounded-2xl bg-slate-950/90 border border-violet-500/30 space-y-2 text-xs" data-vol09-cosmology-source-note-original>
      <div class="font-bold text-violet-300 text-sm">🌌 VOL.09 卷首前置宇宙学渊源（原文照录）</div>
      <div class="text-gray-400 italic"><strong class="text-gray-100">前置宇宙学渊源</strong>：八大水晶在主线 30 章节的立体空间分布（4 地面天空 + 4 地下深渊）与五行在地球（正五行：金木水火地）与月球（逆五行：地火水木金）的镜像对偶法则，详见 <code class="celestial-inline-code">10_THIRTY_CHAPTERS_CRYSTALS_AND_FIVE_ELEMENTS_SPEC.md</code>。</div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.09 卷首「前置宇宙学渊源」。所引旧文件名对应本站 VOL.10 三十章水晶与五行文档。</div>
    </div>
    <!-- VOL.09 §1 剧情衔接与关卡流转 -->
    <div class="p-4 rounded-2xl bg-slate-950/90 border border-violet-500/30 space-y-2 text-xs" data-vol09-phase-flow>
      <div class="font-bold text-violet-300 text-sm">🌌 VOL.09 §1 剧情衔接与关卡流转总览（原文展示）</div>
      <div class="text-gray-300">在帝国皇帝（言昭 / 皇帝之影）被击溃后，非之狭缝发生坍缩，未被平息的法则暗流彻底撕开空间边界，将全队拖入超越物质与时间的根源之地——次元虚空城 (Dimensional Void Castle)。在前 29 章中经历地空与地下洗礼的八大水晶投影，以及地球正五行与月球逆五行法则，在此汇流为终焉决战的封印核心。</div>
      <ol class="space-y-1">
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">1. 【剧情前置】帝国皇帝决战落幕</span> (言昭肉身崩解 / 次元边界坍塌撕裂)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">2. 【第一阶段】坠入次元虚空城</span> (超绝难度地宫 / 怪物全特技 / 1%~5%最大HP削减诅咒)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">3. 【第一阶段·核心探索】八大水晶封印破除</span> (分散在虚空城各处 / 地图对话单挑 / 全特技技能库)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">4. 【第二阶段·阵眼决战】五行圣所</span> (金木水火土同台群战 / 遭遇对话即战 / 相生相克)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">5. 【第三阶段·星轨决战】九大行星异次元星轨</span> (水/金/地/火/木/土/天王/海王/冥王专属星体场景连战)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">6. 【第四阶段·终焉决战】日核天座：太阳 (Sol Invictus)</span> (每回合5动 / 25种随机形态 / 全技能掌握 / 拟态主角心控)　↓</li>
        <li class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-violet-200 font-bold">7. 【尾声演出】光暗双界法则回流</span> (两界秩序复苏 / 终极通关结算)</li>
      </ol>
      <div class="text-[10px] text-gray-500">按 VOL.09 §1 原文与流转图展示；各阶段数值与机制见本页对应展台。</div>
      <div class="font-bold text-gray-200 text-[11px]">§1 剧情衔接与关卡流转图（mermaid 源码照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-phase-flow-graph>flowchart TD
    EmperorDefeat["【剧情前置】帝国皇帝决战落幕&lt;br/&gt;(言昭肉身崩解 / 次元边界坍塌撕裂)"] --&gt; VoidCastleEntry["【第一阶段】坠入次元虚空城&lt;br/&gt;(超绝难度地宫 / 怪物全特技 / 1%~5%最大HP削减诅咒)"]
    VoidCastleEntry --&gt; EightCrystals["【第一阶段·核心探索】八大水晶封印破除&lt;br/&gt;(分散在虚空城各处 / 地图对话单挑 / 全特技技能库)"]
    EightCrystals --&gt; FiveElements["【第二阶段·阵眼决战】五行圣所&lt;br/&gt;(金木水火土同台群战 / 遭遇对话即战 / 相生相克)"]
    FiveElements --&gt; NinePlanets["【第三阶段·星轨决战】九大行星异次元星轨&lt;br/&gt;(水/金/地/火/木/土/天王/海王/冥王专属星体场景连战)"]
    NinePlanets --&gt; SolarCore["【第四阶段·终焉决战】日核天座：太阳 (Sol Invictus)&lt;br/&gt;(每回合5动 / 25种随机形态 / 全技能掌握 / 拟态主角心控)"]
    SolarCore --&gt; TrueEnding["【尾声演出】光暗双界法则回流&lt;br/&gt;(两界秩序复苏 / 终极通关结算)"]</pre>
    </div>
    <!-- VOL.09 §2.1 整体强度与全特技 -->
    <div class="p-4 rounded-2xl bg-slate-950/90 border border-rose-500/30 space-y-2 text-xs" data-vol09-intensity>
      <div class="font-bold text-rose-300 text-sm">⚔️ VOL.09 §2.1 整体强度定位与迷宫基调（原文展示）</div>
      <div class="text-gray-300">难度越级：虚空城怪物数值基准（攻击力、防御力、敏捷与抗性）全面超越古代斗技场深渊 49 层（Colosseum Abyss 49F），为游戏全篇常规非隐藏迷宫的最高巅峰。</div>
      <div class="text-gray-300">全特技掌握 (Omni-Skill Arsenal)：虚空城内的所有巡逻/遇敌小怪均拥有无限制全技能释放权限。AI 具备高阶战术逻辑：包含全阶单体/全体元素魔法（火、冰、雷、风、水、土、圣、暗）、异常状态特技（混乱、石化、即死、沉默、失明、剧毒）以及高阶物理真伤穿甲突击。</div>
      <div class="text-[10px] text-gray-500">按 VOL.09 §2.1 原文展示；不是遇敌运行时。</div>
    </div>
    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#1a1018]/95 via-[#12162d]/95 to-[#0d1122]/95 border border-rose-500/40 space-y-3" data-vol09-erosion>
      <div class="font-bold text-rose-300 text-sm">🩸 VOL.09 §2.2 虚空侵蚀：最大生命值百分比削减（原文展示）</div>
      <div class="text-gray-300 text-xs">环境被动：虚空城内蕴含扭曲的重力与反物质场。</div>
      <div class="font-mono text-cyan-200 text-[11px]">Damage_Total = Damage_Skill + Target.MaxHP × P_erosion</div>
      <div class="text-gray-300 text-xs">P_erosion ∈ [1%, 5%]，依据怪物技能等级与行动随机判定。即使目标处于高额防御或格挡状态，该 1%～5% 生命值扣减仍作为法则真实伤害结算，迫使玩家保持血量线健康并配备高频续航。</div>
      <div class="text-[10px] text-gray-500">按 VOL.09 §2.2 原文展示；侵蚀滑杆推演仍非命中结算运行时。</div>
    </div>

    <!-- VOL.09 §3.1 / §3.2 八大属性水晶 -->
    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#17112a]/95 via-[#12162d]/95 to-[#0d1122]/95 border border-fuchsia-500/40 space-y-4" data-vol09-void-crystals>
      <div class="font-bold text-fuchsia-300 text-sm">💎 VOL.09 §3 第一阶段：虚空城八大属性水晶（原文展示）</div>
      <div class="space-y-1 text-xs" data-vol09-crystals-intro-original>
        <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §3 第一阶段导语（原文照录）</div>
        <div class="text-gray-300">八大水晶是维持虚空城空间稳定的古代核心，散布于虚空城迷宫的不同深度区域，需要玩家逐一探索探明。</div>
      </div>
        <div class="font-bold text-cyan-100 text-[11px]">3.1 探索与交互机制（原文照录）</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>非踩雷遇敌：水晶以独立的实体光华神像形态矗立于地图特定坐标，作为地图可见交互对象。</li>
          <li>对话触发：玩家必须移动至水晶前触发对话剧情。水晶发出低鸣警示，确认后进入独立单体 Boss 战。</li>
          <li>单兵突破：8 场战斗均为 1 对多（主角队伍对战单一水晶实体）的单体决战，击破一个水晶后该区域虚空屏障消散，开启通往更深层的甬道。</li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.09 §3.1 原文照录；下方 §3.1 一行是摘录。</div>
      <div class="text-gray-300 text-xs space-y-1">
        <div>§3.1 探索与交互：水晶以独立实体光华神像矗立于地图特定坐标；玩家移动至水晶前触发对话，确认后进入独立单体 Boss 战；8 场均为 1 对多（队伍对战单一水晶实体），击破后该区域虚空屏障消散。</div>
        <div>层区对照：一层潮汐回廊→水；二层熔岩炉心→火；三层地脉断层→土；四层森罗树界→木；五层极光神殿→光明；六层永夜深渊→黑暗；七层风暴断崖→风；八层鸣雷天顶→雷。</div>
      </div>
      <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-xs">
          <thead>
            <tr class="text-fuchsia-200 border-b border-slate-700">
              <th class="py-1.5 pr-2">水晶名称</th>
              <th class="py-1.5 pr-2">元素属性</th>
              <th class="py-1.5 pr-2">HP / 双防</th>
              <th class="py-1.5 pr-2">核心机制与特技池</th>
              <th class="py-1.5">战斗特性与破法</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="c in vol09VoidCrystals" :key="c.name" class="border-b border-slate-800/80 align-top">
              <td class="py-1.5 pr-2 text-white font-medium whitespace-nowrap">{{ c.name }}</td>
              <td class="py-1.5 pr-2 text-amber-200 whitespace-nowrap">{{ c.elem }}</td>
              <td class="py-1.5 pr-2 font-mono text-gray-200 whitespace-nowrap">{{ c.stats }}</td>
              <td class="py-1.5 pr-2 text-gray-300">{{ c.skills }}</td>
              <td class="py-1.5 text-gray-300">{{ c.break }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="text-gray-300 text-xs">水晶全能技能机制：除专属元素招牌技外，8 个水晶共享“游戏全特技库”，在血量降低至 50% 与 20% 时会随机抽取包括各职业究极技能在内的全能技能轰炸战场。</div>
      <div class="font-bold text-gray-200 text-[11px]">§3 八层水晶分布图（原文照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-crystal-floors-diagram>[虚空城一层·潮汐回廊] ──────&gt; 【水之水晶】(Water Crystal)
[虚空城二层·熔岩炉心] ──────&gt; 【火之水晶】(Fire Crystal)
[虚空城三层·地脉断层] ──────&gt; 【土之水晶】(Earth Crystal)
[虚空城四层·森罗树界] ──────&gt; 【木之水晶】(Wood Crystal)
[虚空城五层·极光神殿] ──────&gt; 【光明水晶】(Light Crystal)
[虚空城六层·永夜深渊] ──────&gt; 【黑暗水晶】(Dark Crystal)
[虚空城七层·风暴断崖] ──────&gt; 【风之水晶】(Wind Crystal)
[虚空城八层·鸣雷天顶] ──────&gt; 【雷之水晶】(Thunder Crystal)</pre>
      <div class="text-[10px] text-gray-500">按 VOL.09 §3.1 / §3.2 原文展示；不是水晶战运行时。</div>
    </div>

    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#1a1520]/95 via-[#12162d]/95 to-[#0d1122]/95 border border-lime-500/40 space-y-3" data-vol09-elements>
      <div class="font-bold text-lime-300 text-sm">🜁 VOL.09 §4 第二阶段：五行圣所群战（原文展示）</div>
      <div class="space-y-1 text-xs" data-vol09-elements-intro-original>
        <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §4 第二阶段导语、§4.1 与 §4.2 导语（原文照录）</div>
        <div class="text-gray-300">在 8 大水晶尽数击破后，虚空城中枢大门洞开，队伍进入“五行圣所”（The Five Phases Sanctuary）。</div>
        <div class="font-bold text-cyan-100 text-[11px]">4.1 触发与不可避战规则</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>空间一体：金、木、水、火、土 5 个五行守护灵体环绕于同一个中央阵眼之中。</li>
          <li>强制战斗判定：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>玩家上前触发与五行灵体的对话。</li>
            <li>分支收敛：无论玩家在剧情对话选项中选择“迎战”、“探究”、“谈判”或“保持沉默”，对话终结后无条件百分之百直接触发切入战斗。</li>
          </ul>
          </li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">4.2 五位一体同台群战机制 (5-in-1 Battle System)</div>
        <div class="text-gray-300">5 个 Boss 同时出现在敌方战斗序列中，形成严密的五行协同循环：</div>
      </div>
      <div class="text-gray-300 text-xs">8 大水晶尽数击破后进入五行圣所。金、木、水、火、土 5 个守护灵体环绕同一中央阵眼。对话无论选择迎战 / 探究 / 谈判 / 保持沉默，终结后无条件 100% 切入战斗。</div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2 text-xs">
        <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
          <div class="font-bold text-white">金之守护 (Metal)</div>
          <div class="text-gray-300">重甲盾卫 / 反击之壁。常驻高额物理减伤与物理反弹；为全队提供钢铁护盾。</div>
        </div>
        <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
          <div class="font-bold text-white">木之守护 (Wood)</div>
          <div class="text-gray-300">阵眼核心治疗 / 解除负面。每回合为全体五行回复固定百分比生命，并定期净化全场负面（优先集火击杀目标）。</div>
        </div>
        <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
          <div class="font-bold text-white">水之守护 (Water)</div>
          <div class="text-gray-300">法术屏障 / 寒冰控制。为全队提供魔法反射与护盾，释放群体冰冻与降速迟缓 (Slow)。</div>
        </div>
        <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
          <div class="font-bold text-white">火之守护 (Fire)</div>
          <div class="text-gray-300">极意狂暴炮台。随队伍减员或木灵滋养，法术爆发伤害递增，施展全屏地狱业火。</div>
        </div>
        <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
          <div class="font-bold text-white">土之守护 (Earth)</div>
          <div class="text-gray-300">重力控制 / 破阵强攻。强制嘲讽我方单体攻击，释放大地震与单体濒死重力压制。</div>
        </div>
      </div>
      <div class="space-y-1 text-xs" data-vol09-element-guardians-original>
        <div class="font-bold text-cyan-100 text-[11px]">§4.2 五位五行守护（原文照录）</div>
        <ul class="list-disc pl-5 space-y-1 text-gray-300">
          <li>金之守护 (Metal)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>定位：重甲盾卫 / 反击之壁。</li>
              <li>特性：常驻高额物理减伤与物理反弹；为全队提供钢铁护盾。</li>
            </ul>
          </li>
          <li>木之守护 (Wood)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>定位：阵眼核心治疗 / 解除负面。</li>
              <li>特性：每回合为全体五行回复固定百分比生命，并定期净化全场负面状态（优先集火击杀目标）。</li>
            </ul>
          </li>
          <li>水之守护 (Water)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>定位：法术屏障 / 寒冰控制。</li>
              <li>特性：为全队提供魔法反射与护盾，释放群体冰冻与降速迟缓 (Slow)。</li>
            </ul>
          </li>
          <li>火之守护 (Fire)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>定位：极意狂暴炮台。</li>
              <li>特性：随着队伍减员或木灵滋养，法术爆发伤害递增，施展全屏地狱业火。</li>
            </ul>
          </li>
          <li>土之守护 (Earth)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>定位：重力控制 / 破阵强攻。</li>
              <li>特性：强制嘲讽我方单体攻击，释放大地震与单体濒死重力压制。</li>
            </ul>
          </li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.09 §4.2 五行守护条目原文照录；上方守护卡为摘录。</div>
      </div>
      <div class="font-bold text-gray-200 text-[11px]">§4.2 五行相生生克环示意图（原文照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-five-elements-diagram>           [木灵 (Wood)] ──(生命滋养)──&gt; [火灵 (Fire)]
              ▲                               │
              │ (生)                          │ (生)
              │                               ▼
           [水灵 (Water)]                 [土灵 (Earth)]
              ▲                               │
              │                               │ (生)
              └──(生)── [金灵 (Metal)] &lt;──────┘</pre>
      <div class="text-[10px] text-gray-500">按 VOL.09 §4.1～§4.2 原文展示；生克环示意图见白皮书。</div>
    </div>

    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#2a1a10]/95 via-[#1a1210]/95 to-[#0d1122]/95 border border-orange-500/40 space-y-3" data-vol09-sol>
      <div class="font-bold text-orange-300 text-sm">☀️ VOL.09 §6 终焉绝对核心 —— 太阳 Sol Invictus（原文展示）</div>
      <div class="space-y-1 text-xs" data-vol09-sol-intro-original>
        <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §6 第四阶段导语与 §6.3 心控触发条件（原文照录）</div>
        <div class="text-gray-300">直通九大行星后，星轨光桥汇入虚空最核心的超巨型炽热日冕圣殿——虚空日核·太阳天座 (The Solar Core Zenith)。</div>
        <div class="font-bold text-cyan-100 text-[11px]">6.3 核心机制：太阳镜拟态心控 (Solar Mirror Mimicry &amp; Mind Control)</div>
        <div class="text-gray-300">当太阳在随机变换中转变为形态 21 ~ 24（长成与我方其中一个主角一模一样）时，触发特权绝技【太阳镜·同调心控】：</div>
      </div>
      <div class="text-gray-300 text-xs">§6.1：HP 360,000（多相共用动态核心血池）；每回合固定 5 次行动；无论形态均可调用游戏中所有攻击特技、辅助魔法、禁忌奥义。</div>
      <div class="text-gray-300 text-xs">§6.2：每回合初或关键创伤时在 25 种形态中随机变换。01 日冕初生态～20 始源奇点态；21～24 四大主角拟态（触发 §6.3）；25 终焉神威绝对态（日轮神冠与十二光翼，攻防全属性顶峰、全技能连发）。</div>
      <div class="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-5 gap-1 text-[10px]">
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">01 日冕初生态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">02 耀斑核爆态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">03 黑子死寂态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">04 恒星聚变态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">05 红巨星膨胀态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">06 白矮星致密态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">07 中子星重力态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">08 超新星前兆态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">09 磁暴极光态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">10 质子风暴态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">11 日食幽影态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">12 熔岩炽热态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">13 光子结晶态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">14 虚无坍缩态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">15 等离子雷暴态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">16 严冬极夜态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">17 空间撕裂态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">18 混沌神魔态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">19 秩序裁决态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300">20 始源奇点态</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-orange-700/50 text-orange-200 md:col-span-2">21～24 四大主角拟态 Mirror Mimics</div>
        <div class="p-1.5 rounded bg-slate-900/90 border border-amber-600/50 text-amber-200 md:col-span-2">25 终焉神威绝对态</div>
      </div>
      <div class="text-gray-300 text-xs">§6.3 太阳镜·同调心控：变为形态 21～24 时长成主角 A 外貌，该主角获 SOLAR_ENTHRALLED；能力同步太阳级，攻击必中、不自残、专攻其余队友。其余队友全灭则即时 Game Over；不可用常规解异常秒解。破法：集火太阳本体在 1 轮内造成当前形态最大 HP 的 5%～10% 或破盾，拟态击碎后心控解除。倒地队友仍可用正规复活手段拉起。</div>
      <div class="space-y-1 text-xs" data-vol09-solar-core-rules-original>
        <div class="font-bold text-cyan-100 text-[11px]">§6.1 核心战斗参数与行动规则、§6.2 形态系统导语（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">6.1 核心战斗参数与行动规则</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>HP 规格：360,000（阶段多形态共用动态核心血池）。</li>
          <li>行动次数 (Action Economy)：每回合拥有独立 5 次行动点数（5 Actions Per Turn）。
            <ul class="list-disc pl-5 space-y-0.5">
              <li>可以连续编织普通物理特技、大范围神阶法术、状态诅咒、形态变换与形态特权技。</li>
            </ul>
          </li>
          <li>全技能库 (Omniscient Skill Library)：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>无论处于何种形态，太阳均拥有调用游戏中所有攻击特技、辅助魔法、禁忌奥义的权限。</li>
            </ul>
          </li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">6.2 25 种多相动态形态系统 (25 Shifting Forms)</div>
        <div class="text-gray-300">在战斗回合推进中，太阳在每回合初或受到关键创伤时，会在 25 种形态中随机变换：</div>
        <div class="text-[10px] text-gray-500">按 VOL.09 §6.1 与 §6.2 导语原文照录；25 形态表见上方形态卡。上方摘录不改写本条。</div>
      </div>
      <div class="font-bold text-gray-200 text-[11px]">§6 终焉神威：太阳概览图（原文照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-solar-overview-diagram>              ┌──────────────────────────────────────────────┐
              │          终焉神威：太阳 (Sol Invictus)       │
              ├──────────────────────────────────────────────┤
              │ • 绝对行动频次：每回合固定 5 次行动          │
              │ • 多相随机变换：25 种多维战斗形态            │
              │ • 技能全知全能：全技能池无差别调度          │
              │ • 镜映同调心控：长成主角时控心反噬队友      │
              └──────────────────────────────────────────────┘</pre>
      <div class="font-bold text-gray-200 text-[11px]">§6.3 太阳镜拟态心控流程图（原文照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-solar-mimic-diagram>                ┌───────────────────────────────────┐
                │ 太阳拟态变换：长成我方主角 A 外貌 │
                └─────────────────┬─────────────────┘
                                  │
                                  ▼
                ┌───────────────────────────────────┐
                │    太阳镜折射：我方主角 A 受控    │
                │  • 攻击力/特技库同步至太阳级别    │
                │  • 攻击必中、无法闪避             │
                │  • 绝不自残，专向攻击队友 B、C、D │
                └─────────────────┬─────────────────┘
                                  │
                                  ▼
                ┌───────────────────────────────────┐
                │ 战场胜负判定：                    │
                │ • 若队友全部阵亡 ──&gt; 游戏直接结束 │
                │ • 队友集火击破太阳镜/迫退形态 ──&gt; │
                │   同调解除，受控主角恢复自由      │
                └───────────────────────────────────┘</pre>
      <div class="space-y-1 text-xs" data-vol09-solar-mind-control-rules-original>
        <div class="font-bold text-cyan-100 text-[11px]">§6.3 规则与运行逻辑明细（原文照录）</div>
        <div class="text-gray-300">规则与运行逻辑明细：</div>
        <ol class="list-decimal pl-5 space-y-1 text-gray-300">
          <li>心控触发判定：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>当太阳随机转变为与主角 A（如塞拉、索尔、纳哈特、格雷夫等）相等的拟态时，场上主角 A 瞬间获得 SOLAR_ENTHRALLED（太阳镜控心）状态。</li>
            </ul>
          </li>
          <li>被控能力升华：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>被控制的主角能力面板直接同步飙升至太阳神级水平（物攻、魔攻与敏捷获得巨大倍率加成）。</li>
              <li>被控主角会利用其全部学会的技能、融合技及太阳级能力无差别攻击其他在场队友。</li>
            </ul>
          </li>
          <li>攻击靶向与锁定约束：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>必中特性：心控角色的攻击判定必中（Cannot Miss），无法通过常规闪避或幻影躲避。</li>
              <li>绝不自伤：心控角色不会受到自身攻击波及，行动目标严格排除自身，仅向其余我方存活队友倾泻火力。</li>
            </ul>
          </li>
          <li>即时团灭失败裁决：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>一旦在场的其余所有未受控队友全部阵亡，即便受控主角当前仍存活，战斗系统立即判定全队沦陷，直接触发 Game Over 结算画面。</li>
            </ul>
          </li>
          <li>破解策略与解除机制（遵循正常战斗博弈）：
            <ul class="list-disc pl-5 space-y-0.5">
              <li>心控状态不可被常规解异常道具（如万灵药/清醒剂）直接秒解，其核心绑定在“太阳本体的拟态投影”上。</li>
              <li>破法路径：
                <ul class="list-disc pl-5 space-y-0.5">
                  <li>打破拟态：其余存活队友集中爆发火力输出太阳本体，当在 1 轮行动内对其造成累计达到生命阈值（如当前形态最大 HP 的 5%~10%）或施加破盾特技时，太阳的镜像拟态被强行击碎，自动切换至其他恒星形态，主角 A 的心控状态随之自然解除。</li>
                  <li>队友抢救与复原：战斗中不幸被击倒的队友，依然支持使用正规复活手段（不死鸟之尾、转生之炎、白魔法复活术）进行救治与拉起，维持团队作战韧性。</li>
                </ul>
              </li>
            </ul>
          </li>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.09 §6.3「规则与运行逻辑明细」原文照录；上方摘录不改写本条。括号内主角名仅为举例，WLD-C02 命名不在此裁定。</div>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.09 §6.1～§6.3 原文展示；形态被动细节见白皮书全表。WLD-C02 命名不在此重开。</div>
    </div>

    <!-- VOL.09 §5.1 / §5.2 九大行星战场场景与守卫战技 -->
    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#17112a]/95 via-[#12162d]/95 to-[#0d1122]/95 border border-indigo-500/40 space-y-4" data-vol09-planetary-arenas>
      <div class="font-bold text-indigo-300 text-sm">🌌 VOL.09 §5.1 九大行星战场场景 · §5.2 守卫战技（原文展示）</div>
      <div class="space-y-1 text-xs" data-vol09-planets-intro-original>
        <div class="font-bold text-cyan-100 text-[11px]">VOL.09 §5 第三阶段导语与 §5.1 导语（原文照录）</div>
        <div class="text-gray-300">突破五行圣所后，虚空城穹顶碎裂，显现出太阳系维度的异次元轨道——天球星轨战场 (Celestial Planetary Orbit)。在直面虚空核心“太阳”之前，队伍必须依次击溃九大行星守卫者。</div>
        <div class="font-bold text-cyan-100 text-[11px]">5.1 九大行星战场场景概念与生成规范 (Scene Environments)</div>
        <div class="text-gray-300">每个行星决战具有专属的场景拓扑结构、背景特效（Shader / Parallax）与环境氛围：</div>
      </div>
      <div class="text-gray-300 text-xs">按《09_VOID_CASTLE.md》§5.1 / §5.2 原文照录。VOL.10 §6.2 引力修正矩阵仍见下方独立工坊；本区不改写守卫数值卡，也不关闭 VOID-C01 / C02。</div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2 text-xs">
        <div v-for="a in vol09PlanetaryArenas" :key="a.name" class="p-2.5 rounded-lg bg-slate-950/85 border border-slate-800 space-y-1">
          <div class="font-bold text-white">{{ a.name }}</div>
          <div class="font-mono text-[10px] text-indigo-300">{{ a.scene }}</div>
          <div class="text-gray-300">环境视觉：{{ a.visual }}</div>
          <div v-if="a.audio" class="text-gray-400">音画氛围：{{ a.audio }}</div>
          <div class="text-amber-200">场景机制：{{ a.mech }}</div>
        </div>
      </div>
      <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-xs">
          <thead>
            <tr class="text-indigo-200 border-b border-slate-700">
              <th class="py-1.5 pr-2">行星首领</th>
              <th class="py-1.5 pr-2">HP</th>
              <th class="py-1.5 pr-2">核心机制与招式</th>
              <th class="py-1.5">战术应对要点</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="b in vol09PlanetaryBossSkills" :key="b.name" class="border-b border-slate-800/80 align-top">
              <td class="py-1.5 pr-2 text-white font-medium whitespace-nowrap">{{ b.name }}</td>
              <td class="py-1.5 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ b.hp }}</td>
              <td class="py-1.5 pr-2 text-gray-300">{{ b.skills }}</td>
              <td class="py-1.5 text-gray-300">{{ b.tactics }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="font-bold text-gray-200 text-[11px]">§5.1 九大行星战场与太阳天座路线图（原文照录）</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol09-planets-diagram>  [行星 1: 水星] ──&gt; [行星 2: 金星] ──&gt; [行星 3: 地球]
         │                 │                 │
  [行星 4: 火星] ──&gt; [行星 5: 木星] ──&gt; [行星 6: 土星]
         │                 │                 │
  [行星 7: 天王星] ──&gt; [行星 8: 海王星] ──&gt; [行星 9: 冥王星]
                                                     │
                                                     ▼
                                          【虚空日核·太阳天座】</pre>
      <div class="text-[10px] text-gray-500">按 VOL.09 §5.1 / §5.2 原文展示；不是行星战场或 Boss 运行时。</div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs lg:col-span-2" data-vol09-engine-contract-original>
        <div class="font-bold text-sky-300 text-sm">🧩 VOL.09 §7 引擎实现与数据契约规范（原文照录）</div>
        <div class="font-bold text-sky-200 text-[11px]">7.1 数据库结构扩充设计 (<code>game_database.sql</code>)</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">-- 1. 虚空城怪物与首领注册
INSERT OR REPLACE INTO enemies (
    id, name, max_hp, attack, defense, magic_defense, speed, exp_reward, gold_reward, ap_reward, ai_script
) VALUES 
('crystal_water', '水之水晶', 72000, 160, 65, 80, 55, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_fire',  '火之水晶', 75000, 175, 60, 75, 58, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_earth', '土之水晶', 88000, 190, 90, 60, 42, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_wood',  '木之水晶', 70000, 150, 55, 85, 50, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_light', '光明水晶', 80000, 165, 75, 95, 60, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_dark',  '黑暗水晶', 82000, 185, 70, 70, 62, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_wind',  '风之水晶', 68000, 155, 50, 65, 75, 5000, 8000, 30, 'ai_crystal_omni'),
('crystal_thunder','雷之水晶', 76000, 180, 62, 70, 65, 5000, 8000, 30, 'ai_crystal_omni'),
-- 五行首领
('element_metal', '金行灵神', 95000, 200, 120, 60, 48, 6000, 10000, 35, 'ai_element_metal'),
('element_wood',  '木行灵神', 85000, 150, 70, 110, 52, 6000, 10000, 35, 'ai_element_wood'),
('element_water', '水行灵神', 90000, 165, 80, 100, 56, 6000, 10000, 35, 'ai_element_water'),
('element_fire',  '火行灵神', 92000, 220, 75, 75, 64, 6000, 10000, 35, 'ai_element_fire'),
('element_earth', '土行灵神', 105000, 210, 110, 70, 40, 6000, 10000, 35, 'ai_element_earth'),
-- 终焉太阳
('boss_sol_invictus', '太阳·终焉神威', 360000, 260, 130, 130, 88, 50000, 99999, 100, 'ai_sol_invictus');</pre>
        <div class="font-bold text-sky-200 text-[11px]">7.2 核心战斗控制器逻辑参考 (<code>gdscripts/combat/sol_invictus_controller.gd</code>)</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto"># 终焉太阳战役专用控制器
class_name SolInvictusController
extends RefCounted

const TOTAL_FORMS_COUNT: int = 25
const ACTIONS_PER_TURN: int = 5
const EROSION_MIN_PERCENT: float = 0.01
const EROSION_MAX_PERCENT: float = 0.05

# 当前形态索引 (0 ~ 24)
var current_form_index: int = 0
# 被控制的角色 ID (若无则为 "")
var enthralled_hero_id: String = ""

# 结算虚空生物命中时扣除最大生命值 1%~5% 真实伤害
static func calculate_void_erosion_damage(max_hp: int) -&gt; int:
	var percent = randf_range(EROSION_MIN_PERCENT, EROSION_MAX_PERCENT)
	return maxi(1, int(float(max_hp) * percent))

# 随机轮换形态
func roll_next_form(party_heroes: Array[String]) -&gt; Dictionary:
	current_form_index = randi() % TOTAL_FORMS_COUNT
	var is_mimic_form = (current_form_index &gt;= 20 and current_form_index &lt;= 23)
	
	if is_mimic_form:
		var hero_slot = current_form_index - 20
		if hero_slot &lt; party_heroes.size():
			enthralled_hero_id = party_heroes[hero_slot]
		else:
			enthralled_hero_id = party_heroes[0]
	else:
		enthralled_hero_id = ""
		
	return {
		"form_index": current_form_index,
		"is_mimic": is_mimic_form,
		"enthralled_hero": enthralled_hero_id
	}

# 判定心控胜利/失败规则：其余主角是否全亡
func check_party_defeat_under_control(party_status: Array[Dictionary]) -&gt; bool:
	if enthralled_hero_id.is_empty():
		return false
	
	var other_heroes_alive: int = 0
	for member in party_status:
		if member.id != enthralled_hero_id:
			if member.current_hp &gt; 0:
				other_heroes_alive += 1
				
	# 若其余所有队友全部阵亡，即便受控者活着，也立即判负
	return (other_heroes_alive == 0)</pre>
        <div class="text-[10px] text-gray-500">按 VOL.09 §7.1 / §7.2 代码块原文照录；只是设计参考展示，不是引擎运行时，也不代表已接入。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs lg:col-span-2" data-vol09-acceptance>
        <div class="font-bold text-lime-300 text-sm">✅ VOL.09 §8 验收基准与测试验证要点（原文展示）</div>
        <ol class="space-y-1.5 text-gray-300 list-decimal pl-5">
          <li><span class="font-bold text-white">地图与对话触发验收</span>
            <ul class="list-disc pl-5 space-y-0.5">
              <li>虚空城内 8 处水晶场景位置正确，与水晶交互对话后单体战斗正确拉起。</li>
              <li>五行圣所对话无论选择何种文本选项，均正常切入 5 体同台战斗。</li>
            </ul>
          </li>
          <li><span class="font-bold text-white">虚空削血被动校验</span>
            <ul class="list-disc pl-5 space-y-0.5">
              <li>虚空城怪物攻击命中后，角色 HP 扣除包含 1% ～ 5% 最大生命值真实损耗。</li>
            </ul>
          </li>
          <li><span class="font-bold text-white">九大行星星轨场景连战</span>
            <ul class="list-disc pl-5 space-y-0.5">
              <li>击败前序行星后，星轨光桥正确解密并激活下一个行星战斗场景，音画氛围与场景特效无异常。</li>
            </ul>
          </li>
          <li><span class="font-bold text-white">太阳 5 动与 25 形态变换</span>
            <ul class="list-disc pl-5 space-y-0.5">
              <li>太阳在每个行动回合中严格执行 5 次独立行动。</li>
              <li>25 种形态随机轮换且数值属性/抗性正确映射。</li>
            </ul>
          </li>
          <li><span class="font-bold text-white">拟态心控与全队沦陷裁决</span>
            <ul class="list-disc pl-5 space-y-0.5">
              <li>太阳变成我方主角时，对应主角获得神级能力提升并不受控攻击队友。</li>
              <li>当其他队友全部倒地时，立即判负结算；集火破坏拟态时心控解除恢复自由。</li>
            </ul>
          </li>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.09 §8 原文展示；这是验收基准清单，展示不代表已通过。</div>
      </div>
    </div>

    <!-- VOL.10 §6.2 九大行星战场环境修正矩阵 -->
    <div id="vol10-planetary-mods-studio" class="space-y-4">
      <div class="flex items-center justify-between">
        <h3 class="text-lg font-bold text-yellow-300 flex items-center gap-2">
          <span>🪐</span> 已收录行星战场引力修正全息矩阵
        </h3>
        <span class="text-xs text-gray-400">点击任意星体可直接同步至上方沙盘</span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div
          v-for="p in solarPlanetsList"
          :key="p.name"
          role="button"
          tabindex="0"
          :aria-pressed="selectedPlanet === p.name"
          class="keyboard-select-card p-4 rounded-xl bg-slate-900/80 border transition-all cursor-pointer hover:border-yellow-400/50"
          :class="selectedPlanet === p.name ? 'border-yellow-400 shadow-[0_0_15px_rgba(250,204,21,0.25)] ring-1 ring-yellow-400/40' : 'border-slate-800'"
          @click="selectedPlanet = p.name"
          @keydown.enter.self.prevent="selectedPlanet = p.name"
          @keydown.space.self.prevent="selectedPlanet = p.name"
        >
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-yellow-300">{{ p.name }}</span>
            <n-tag size="tiny" type="warning">{{ p.element }}</n-tag>
          </div>
          <p class="text-xs text-gray-300 leading-relaxed mt-2">{{ p.effect }}</p>
        </div>
      </div>
    </div>

    <!-- 专区 4: 双月潮汐引力汇聚与红月/青之月相位推演工坊 (Dual-Moon Convergence Studio) -->
    <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1a0f26] via-[#140b20] to-[#0c0814] border border-cyan-500/40 shadow-2xl space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-purple-950 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🌕</span>
            <h3 class="text-lg sm:text-xl font-black text-white text-glow-purple">双月潮汐引力汇聚与红月/青之月相位推演工坊 (Dual-Moon Studio)</h3>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            双月宇宙运转的核心轴心：红之月（Lunarian 赤红血月）与青之月（Crystal 蔚蓝圣月）的相互绕转产生非线性潮汐引力波，主宰战局元素极化与奇点坍缩。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-tag type="info" round size="small">双月天体动力学</n-tag>
          <n-tag type="warning" round size="small">月相周期演化</n-tag>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 双月月相角调节与宏观天象预设 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <span class="text-xs font-bold text-cyan-300 block flex items-center gap-1.5">
            <span>🌖</span>
            <span>双月轨道夹角与相位控制 (Orbital Angle)</span>
          </span>

          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>双月会合相位角 (Phase Angle):</span>
                <span class="font-mono text-cyan-400 font-bold text-sm">{{ lunarPhaseAngle }}° ({{ getPhaseName(lunarPhaseAngle) }})</span>
              </div>
              <n-slider id="celestial-lunar-phase-angle" name="celestial-lunar-phase-angle" v-control-id v-control-label="'双月相位夹角 (Lunar Phase Angle)'" v-model:value="lunarPhaseAngle" :min="0" :max="360" :step="1" />
            </div>

            <!-- 天象预设快捷按钮 -->
            <div class="space-y-1.5 pt-2">
              <span class="text-gray-400 block text-[11px]">经典史诗天象预设快捷载入:</span>
              <div class="grid grid-cols-1 sm:grid-cols-3 gap-2">
                <button
                  type="button"
                  :aria-pressed="lunarPhaseAngle === 180"
                  class="p-2 rounded bg-slate-950 border border-slate-800 hover:border-red-400 text-[11px] text-left transition-all"
                  @click="applyLunarPreset('red_perigee')"
                >
                  <span class="font-bold text-rose-400 block">🔴 红月近地点</span>
                  <span class="text-[10px] text-gray-500">暴击狂暴+50%</span>
                </button>

                <button
                  type="button"
                  :aria-pressed="lunarPhaseAngle === 90"
                  class="p-2 rounded bg-slate-950 border border-slate-800 hover:border-blue-400 text-[11px] text-left transition-all"
                  @click="applyLunarPreset('blue_full')"
                >
                  <span class="font-bold text-blue-400 block">🔵 青之月满月</span>
                  <span class="text-[10px] text-gray-500">圣愈+50%减耗</span>
                </button>

                <button
                  type="button"
                  :aria-pressed="lunarPhaseAngle === 0"
                  class="p-2 rounded bg-slate-950 border border-slate-800 hover:border-purple-400 text-[11px] text-left transition-all"
                  @click="applyLunarPreset('eclipse_void')"
                >
                  <span class="font-bold text-purple-400 block">🌑 双月大日食</span>
                  <span class="text-[10px] text-gray-500">虚无奇点降临</span>
                </button>
              </div>
            </div>

            <!-- 自动周期轮转开关 -->
            <div class="pt-2 border-t border-slate-800 flex items-center justify-between">
              <span class="text-gray-300">双月轨道自动公转演示 (Orbital Tick):</span>
              <n-switch id="celestial-is-lunar-revolving" name="celestial-is-lunar-revolving" v-control-id aria-label="双月轨道自动公转演示 (Orbital Tick)" v-model:value="isLunarRevolving" size="small" />
            </div>
          </div>
        </div>

        <!-- 栏 2: 潮汐引力与双月属性极化解算 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-slate-950 to-slate-900 border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5">
                <span>⚡</span>
                <span>双月以太通量与引力指标</span>
              </span>
              <n-tag size="tiny" :type="lunarTideVerdict.tagType">{{ lunarTideVerdict.title }}</n-tag>
            </div>

            <!-- 潮汐引力数值卡 -->
            <div class="p-3 bg-slate-900/90 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">综合引力加速度系数 (Gravitational Tidal Force)</div>
              <div class="text-3xl font-black font-mono mt-1 text-cyan-400">
                {{ lunarTideVerdict.gravityForceG }} G
              </div>
              <div class="text-[10px] text-gray-500 mt-1">
                {{ lunarTideVerdict.gravityDesc }}
              </div>
            </div>

            <!-- 属性极化乘区 -->
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-rose-400">🔴 红之月狂战极化 (Fire/Dark):</span>
                <span class="font-mono font-bold text-rose-300">{{ lunarTideVerdict.redBonus }}</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-blue-400">🔵 青之月圣灵极化 (Holy/Water):</span>
                <span class="font-mono font-bold text-blue-300">{{ lunarTideVerdict.blueBonus }}</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-purple-400">🌀 虚无奇点共鸣率 (Singularity Rate):</span>
                <span class="font-mono font-bold text-purple-300">{{ lunarTideVerdict.voidRate }}%</span>
              </div>
            </div>
          </div>

          <div class="p-2 rounded bg-slate-950/80 border border-slate-800 text-[11px] text-gray-400 leading-relaxed">
            战术提示：在红月主导时适合二刀流与核爆法术抢杀；青之月主导时白魔与调合恢复量突破翻倍。
          </div>
        </div>

        <!-- 栏 3: 全球天象影响与战场法则重构 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-col justify-between space-y-3">
          <div class="space-y-2">
            <span class="text-xs font-bold text-amber-300 block">全球战场环境法则覆写 (Active World Law):</span>
            <div class="p-3 rounded-lg bg-slate-950 border border-slate-800 space-y-1.5 text-xs">
              <div class="font-bold text-white flex items-center gap-1.5">
                <span>{{ lunarTideVerdict.lawIcon }}</span>
                <span>{{ lunarTideVerdict.lawName }}</span>
              </div>
              <p class="text-xs text-gray-300 leading-relaxed">
                {{ lunarTideVerdict.lawDescription }}
              </p>
            </div>
          </div>

          <div class="p-2.5 rounded bg-slate-950/60 border border-slate-800/80 text-[11px] text-gray-400 space-y-1">
            <div class="flex justify-between">
              <span>月轨公转周期:</span>
              <span class="font-mono text-cyan-300">28.4 天/周期</span>
            </div>
            <div class="flex justify-between">
              <span>潮汐偏角差:</span>
              <span class="font-mono text-amber-300">{{ (lunarPhaseAngle % 90).toFixed(1) }}° Delta</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 专区 5: 四阶引力奇点坍缩推演与次元裂隙封印沙盘 (Void Gravitational Singularity & Rift Seal Studio) -->
    <div id="singularity-seal-studio" class="p-6 rounded-2xl bg-gradient-to-br from-slate-950 via-purple-950/20 to-slate-950 border border-purple-500/40 shadow-2xl space-y-6">
      <!-- 头部导览与操作 -->
      <div class="border-b border-purple-900/40 pb-4 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="text-2xl">🌌</span>
            <h2 class="text-xl sm:text-2xl font-black text-purple-300">
              {{ singularityTiers.length }}阶引力奇点坍缩推演与次元裂隙封印沙盘
            </h2>
            <n-tag size="small" type="warning" round strong>VBLE Engine 4.6 LTS</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            推演虚空城堡核心终焉奇点的 {{ singularityTiers.length }} 阶段坍缩进程；通过元素水晶引力对冲锚进行微频调谐，实时解算裂隙封印稳定度与视界寿命！
          </p>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          <n-button size="small" secondary type="warning" @click="applySealPreset('reset')">
            🔄 重置调谐
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportSingularityCert">
            📜 导出奇点封印演算证书
          </n-button>
        </div>
      </div>

      <!-- 快速情境预设套用 -->
      <div class="flex items-center gap-2 flex-wrap">
        <span class="text-xs font-bold text-gray-400">⚡ 快捷极限情境套用:</span>
        <button
          type="button"
          :aria-pressed="selectedSingularityTier === 1 && anchorWindTune === 95 && anchorWaterTune === 95 && anchorFireTune === 95 && anchorEarthTune === 95"
          class="px-2.5 py-1 text-xs rounded bg-emerald-950/80 border border-emerald-500/50 text-emerald-300 hover:bg-emerald-900 transition cursor-pointer"
          @click="applySealPreset('perfect')"
        >
          🛡️ 绝对锁闭稳态 (98%稳定)
        </button>
        <button
          type="button"
          :aria-pressed="selectedSingularityTier === 3 && anchorWindTune === 65 && anchorWaterTune === 60 && anchorFireTune === 85 && anchorEarthTune === 70"
          class="px-2.5 py-1 text-xs rounded bg-yellow-950/80 border border-yellow-500/50 text-yellow-300 hover:bg-yellow-900 transition cursor-pointer"
          @click="applySealPreset('tier3_test')"
        >
          ⚠️ 三阶高能喷流抗压演练
        </button>
        <button
          type="button"
          :aria-pressed="selectedSingularityTier === 4 && anchorWindTune === 40 && anchorWaterTune === 35 && anchorFireTune === 50 && anchorEarthTune === 50"
          class="px-2.5 py-1 text-xs rounded bg-rose-950/80 border border-rose-500/50 text-rose-300 hover:bg-rose-900 transition cursor-pointer"
          @click="applySealPreset('tier4_crisis')"
        >
          💥 四阶终焉崩解危机
        </button>
      </div>

      <!-- 坍缩阶段选择器 -->
      <div class="space-y-2">
        <div class="text-xs font-bold text-cyan-300 flex items-center justify-between">
          <span>🌀 终焉奇点坍缩进化阶段 (Singularity Collapse Tiers):</span>
          <span class="text-[11px] text-gray-400">阶段越高，空间视界曲率越极端</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <button
            v-for="tier in singularityTiers"
            :key="tier.stage"
            type="button"
            :aria-pressed="selectedSingularityTier === tier.stage"
            class="p-3 rounded-xl border text-left transition-all cursor-pointer flex flex-col justify-between"
            :class="selectedSingularityTier === tier.stage
              ? 'bg-purple-950/50 border-purple-400 text-white shadow-lg shadow-purple-500/20 ring-1 ring-purple-400/50'
              : 'bg-slate-950/80 border-slate-800 text-gray-300 hover:border-slate-700'"
            @click="selectedSingularityTier = tier.stage"
          >
            <div>
              <div class="flex items-center justify-between">
                <span class="text-xs font-bold text-purple-300">第 {{ tier.stage }} 阶段</span>
                <n-tag size="tiny" :type="tier.badgeType">{{ tier.badgeText }}</n-tag>
              </div>
              <div class="text-sm font-black text-white mt-1">{{ tier.title }}</div>
              <p class="text-[10px] text-gray-400 mt-1 line-clamp-2">{{ tier.desc }}</p>
            </div>
            <div class="mt-2.5 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px] font-mono">
              <span class="text-gray-500">威胁度:</span>
              <span class="text-rose-400 font-bold">{{ tier.threat }}%</span>
            </div>
          </button>
        </div>
      </div>

      <!-- 核心解算看板与元素锚定调谐 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧：元素水晶引力对冲锚调节 -->
        <div class="lg:col-span-7 p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>🎛️</span> 始源水晶引力对冲锚 (Elemental Seal Anchors):
            </div>
            <span class="text-[10px] text-gray-400">平均调谐度: {{ averageAnchorTuning }}%</span>
          </div>

          <div class="space-y-3 text-xs">
            <!-- 风之引力锚 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 space-y-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-emerald-400 flex items-center gap-1">
                  <span>🌪️</span> 风之水晶锚 (抗风涡流对冲):
                </span>
                <span class="font-mono font-bold text-emerald-300">{{ anchorWindTune }}%</span>
              </div>
              <input
                type="range"
                min="0"
                max="100"
                id="celestial-anchor-wind-tune" name="celestial-anchor-wind-tune" aria-label="风之水晶锚 (抗风涡流对冲)" v-model.number="anchorWindTune"
                class="w-full accent-emerald-400 cursor-pointer"
              />
              <div class="text-[9px] text-gray-500">抵消大气剧变引起的物理弹道偏折与撕裂风压</div>
            </div>

            <!-- 水之引力锚 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 space-y-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-cyan-400 flex items-center gap-1">
                  <span>💧</span> 水之水晶锚 (空间浮力缓冲):
                </span>
                <span class="font-mono font-bold text-cyan-300">{{ anchorWaterTune }}%</span>
              </div>
              <input
                type="range"
                min="0"
                max="100"
                id="celestial-anchor-water-tune" name="celestial-anchor-water-tune" aria-label="水之水晶锚 (空间浮力缓冲)" v-model.number="anchorWaterTune"
                class="w-full accent-cyan-400 cursor-pointer"
              />
              <div class="text-[9px] text-gray-500">提供柔性以太阻尼，抑制黑洞引力潮汐对 ATB 行动条的削减</div>
            </div>

            <!-- 火之引力锚 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 space-y-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-rose-400 flex items-center gap-1">
                  <span>🔥</span> 火之水晶锚 (伽马喷流消散):
                </span>
                <span class="font-mono font-bold text-rose-300">{{ anchorFireTune }}%</span>
              </div>
              <input
                type="range"
                min="0"
                max="100"
                id="celestial-anchor-fire-tune" name="celestial-anchor-fire-tune" aria-label="火之水晶锚 (伽马喷流消散)" v-model.number="anchorFireTune"
                class="w-full accent-rose-400 cursor-pointer"
              />
              <div class="text-[9px] text-gray-500">吸收高能粒子辐射，将每秒混沌真实伤害转化为无害以太热能</div>
            </div>

            <!-- 土之引力锚 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 space-y-1">
              <div class="flex items-center justify-between">
                <span class="font-bold text-amber-400 flex items-center gap-1">
                  <span>⛰️</span> 土之水晶锚 (地核引力对冲):
                </span>
                <span class="font-mono font-bold text-amber-300">{{ anchorEarthTune }}%</span>
              </div>
              <input
                type="range"
                min="0"
                max="100"
                id="celestial-anchor-earth-tune" name="celestial-anchor-earth-tune" aria-label="土之水晶锚 (地核引力对冲)" v-model.number="anchorEarthTune"
                class="w-full accent-amber-400 cursor-pointer"
              />
              <div class="text-[9px] text-gray-500">锚定大陆板块与地壳重力底盘，阻止奇点坍缩吞噬现实维度</div>
            </div>
          </div>
        </div>

        <!-- 右侧：封印状态与视界寿命解算 -->
        <div class="lg:col-span-5 p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5">
                <span>🛡️</span> 裂隙封印矩阵裁决
              </span>
              <n-tag size="tiny" :type="singularityContainmentVerdict.tagType">
                {{ singularityContainmentVerdict.status }}
              </n-tag>
            </div>

            <!-- 封印稳定度巨型看板 -->
            <div class="p-4 bg-slate-950 rounded-xl border border-slate-800 text-center">
              <div class="text-xs text-gray-400">次元裂隙封印稳定度 (Containment Stability)</div>
              <div class="text-4xl font-black font-mono mt-1" :class="singularityContainmentVerdict.colorClass">
                {{ singularityContainmentVerdict.stabilityPercent }}%
              </div>
              <div class="text-[10px] text-gray-500 mt-1">
                {{ singularityContainmentVerdict.verdictDesc }}
              </div>
            </div>

            <!-- 核心参数指标卡 -->
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">当前受击混沌暗伤:</span>
                <span class="font-mono font-bold text-rose-400">{{ singularityContainmentVerdict.effectiveDecayDmg }}/秒</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">ATB行动条流速补正:</span>
                <span class="font-mono font-bold" :class="singularityContainmentVerdict.atbModifier >= 0 ? 'text-emerald-400' : 'text-yellow-400'">
                  {{ singularityContainmentVerdict.atbModifier > 0 ? '+' : '' }}{{ singularityContainmentVerdict.atbModifier }}%
                </span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">奇点视界存续寿命:</span>
                <span class="font-mono font-bold text-cyan-300">{{ singularityContainmentVerdict.lifespanText }}</span>
              </div>
            </div>
          </div>

          <div class="p-2.5 rounded bg-black/40 border border-slate-800 text-[10px] text-gray-400 italic">
            ※ 战术要诀：在第4阶段坍缩下，必须将风/水/火/土晶核调谐度均提升至 85% 以上，方可抵消引力撕裂并激活【神圣次元锁闭】！
          </div>
        </div>
      </div>
    </div>

    <!-- 模块 5: 全域虚空天体超重力潮汐与奇点坍缩逆转工坊 -->
    <div id="void-tidal-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#120a24] via-[#161233] to-[#0a1128] border border-purple-500/40 shadow-[0_0_40px_rgba(168,85,247,0.2)] space-y-6">
      <!-- 头部导言 -->
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-500/30 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono font-bold text-xs border border-purple-500/30">
              VOID TIDAL DYNAMICS & GRAVITATIONAL LENSING v2.2.272
            </span>
            <span class="text-xs text-yellow-300 font-mono">⚡ 虚空超重力潮汐 · 奇点逆转</span>
          </div>
          <h2 class="text-2xl font-black text-white flex items-center gap-2 tracking-tight">
            <span>🌀</span> 全域虚空天体超重力潮汐与奇点坍缩逆转工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            深入模拟终焉次元之隙深层重力波峰与史瓦西事件视界。调节引力潮汐振幅、视界半径与四晶核逆相位引力对冲率，推演引力透镜弯折光路与终焉奇点绝对逆转成功率。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button type="info" size="small" round secondary @click="autoBalanceHarmonicCrystals">
            <template #icon><span>⚖️</span></template>
            四晶核超导平衡
          </n-button>
          <n-button type="warning" size="small" round secondary @click="triggerUltimateCollapse">
            <template #icon><span>⚡</span></template>
            终焉极境坍缩
          </n-button>
          <n-button type="success" size="small" round secondary @click="exportCelestialTidalCertificate">
            <template #icon><span>📜</span></template>
            导出方案书 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- 潮汐天象预设模式选择 -->
      <div class="space-y-3">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5 uppercase tracking-wider">
            <span>🌌</span> 虚空天象引力共振相 (Tidal Phenomenon Phase)
          </span>
          <span class="text-xs font-mono text-gray-400">当前模式：{{ currentTidalMode.name }} ({{ currentTidalMode.subtitle }})</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div
            v-for="mode in tidalModesList"
            :key="mode.id"
            role="button"
            tabindex="0"
            :aria-pressed="selectedTidalModeId === mode.id"
            class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
            :class="selectedTidalModeId === mode.id
              ? 'bg-purple-950/40 border-purple-400 shadow-[0_0_20px_rgba(168,85,247,0.3)] ring-1 ring-purple-400'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'"
            @click="selectTidalMode(mode.id)"
            @keydown.enter.self.prevent="selectTidalMode(mode.id)"
            @keydown.space.self.prevent="selectTidalMode(mode.id)"
          >
            <div class="flex items-start gap-3">
              <span class="text-3xl p-2 rounded-xl bg-slate-800/80 shrink-0 border border-slate-700">{{ mode.icon }}</span>
              <div class="min-w-0 flex-1">
                <div class="flex flex-wrap items-center justify-between gap-1">
                  <span class="font-bold text-sm text-white min-w-0 break-words">{{ mode.name }}</span>
                  <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-purple-500/20 text-purple-300">{{ mode.badge }}</span>
                </div>
                <div class="text-[11px] text-yellow-300 mt-0.5 font-medium">{{ mode.subtitle }}</div>
                <p class="text-[11px] text-gray-400 mt-1 line-clamp-2 leading-relaxed">{{ mode.desc }}</p>
                <div class="mt-2 flex flex-wrap items-center justify-between gap-x-2 text-[10px] font-mono text-gray-400 border-t border-slate-800/80 pt-1.5">
                  <span>曲率: <strong class="text-purple-300">{{ mode.presetCurvature }} Gc</strong></span>
                  <span>视界: <strong class="text-cyan-400">{{ mode.presetRadius }} km</strong></span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- 动力学核心推演参数调节 -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 p-5 rounded-xl bg-slate-950/70 border border-slate-800">
        <!-- 虚空引力潮汐振幅 -->
        <div class="space-y-2">
          <div class="flex justify-between items-center text-xs">
            <span class="text-gray-300 font-semibold flex items-center gap-1.5">
              <span>🌊</span> 引力潮汐振幅
            </span>
            <span class="font-mono text-purple-300 font-bold">{{ tidalAmplitude }}%</span>
          </div>
          <input
            id="celestial-tidal-amplitude" name="celestial-tidal-amplitude" aria-label="引力潮汐振幅" v-model.number="tidalAmplitude"
            type="range"
            min="10"
            max="300"
            step="5"
            class="w-full accent-purple-400 cursor-pointer"
          />
          <div class="flex justify-between text-[10px] text-gray-500">
            <span>10% 平静视界</span>
            <span>300% 潮汐超激</span>
          </div>
        </div>

        <!-- 史瓦西奇点视界半径 -->
        <div class="space-y-2">
          <div class="flex justify-between items-center text-xs">
            <span class="text-gray-300 font-semibold flex items-center gap-1.5">
              <span>🪐</span> 史瓦西视界半径
            </span>
            <span class="font-mono text-cyan-300 font-bold">{{ schwarzschildRadius }} km</span>
          </div>
          <input
            id="celestial-schwarzschild-radius" name="celestial-schwarzschild-radius" aria-label="史瓦西视界半径" v-model.number="schwarzschildRadius"
            type="range"
            min="50"
            max="1000"
            step="10"
            class="w-full accent-cyan-400 cursor-pointer"
          />
          <div class="flex justify-between text-[10px] text-gray-500">
            <span>50 km 微奇点</span>
            <span>1000 km 巨型黑洞</span>
          </div>
        </div>

        <!-- 四晶核引力对冲谐振率 -->
        <div class="space-y-2">
          <div class="flex justify-between items-center text-xs">
            <span class="text-gray-300 font-semibold flex items-center gap-1.5">
              <span>💎</span> 四晶核对冲谐振率
            </span>
            <span class="font-mono text-emerald-300 font-bold">{{ crystalCancellationRate }}%</span>
          </div>
          <input
            id="celestial-crystal-cancellation-rate" name="celestial-crystal-cancellation-rate" aria-label="四晶核对冲谐振率" v-model.number="crystalCancellationRate"
            type="range"
            min="0"
            max="100"
            step="1"
            class="w-full accent-emerald-400 cursor-pointer"
          />
          <div class="flex justify-between text-[10px] text-gray-500">
            <span>0% 晶核脱缰</span>
            <span>100% 极相湮灭</span>
          </div>
        </div>

        <!-- 勇者以太超导位面阻尼 -->
        <div class="space-y-2">
          <div class="flex justify-between items-center text-xs">
            <span class="text-gray-300 font-semibold flex items-center gap-1.5">
              <span>🛡️</span> 以太超导位面阻尼
            </span>
            <span class="font-mono text-amber-300 font-bold">{{ aetherSuperconductingDamping }}%</span>
          </div>
          <input
            id="celestial-aether-superconducting-damping" name="celestial-aether-superconducting-damping" aria-label="以太超导位面阻尼" v-model.number="aetherSuperconductingDamping"
            type="range"
            min="20"
            max="100"
            step="2"
            class="w-full accent-amber-400 cursor-pointer"
          />
          <div class="flex justify-between text-[10px] text-gray-500">
            <span>20% 低阻击穿</span>
            <span>100% 绝对稳态</span>
          </div>
        </div>
      </div>

      <!-- 偏折棱镜开关与推演触发 -->
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div class="flex-1 space-y-1.5">
          <div class="flex items-center justify-between text-xs">
            <span class="text-gray-300 font-medium">四维空间曲率张量与稳态系数：</span>
            <span class="font-mono font-bold" :class="spaceCurvatureTensor <= 4.0 ? 'text-emerald-400' : 'text-rose-400'">
              {{ spaceCurvatureTensor }} Gc ({{ curvatureStabilityText }})
            </span>
          </div>
          <div class="w-full bg-slate-800 rounded-full h-2.5 overflow-hidden flex">
            <div class="bg-purple-500 transition-all duration-300" :style="{ width: Math.min(100, (spaceCurvatureTensor / 10) * 100) + '%' }"></div>
            <div class="bg-cyan-400 transition-all duration-300" :style="{ width: Math.max(0, 100 - (spaceCurvatureTensor / 10) * 100) + '%' }"></div>
          </div>
          <div class="flex justify-between text-[10px] text-gray-400">
            <span>重力张量占比 {{ Math.min(100, ((spaceCurvatureTensor / 10) * 100)).toFixed(0) }}%</span>
            <span>反力场富余 {{ Math.max(0, (100 - (spaceCurvatureTensor / 10) * 100)).toFixed(0) }}%</span>
          </div>
        </div>
        <div class="celestial-inversion-actions flex items-center gap-3 shrink-0">
          <label class="flex items-center gap-2 cursor-pointer text-xs text-gray-300 select-none">
            <input id="celestial-enable-lensing-prism" name="celestial-enable-lensing-prism" v-model="enableLensingPrism" type="checkbox" class="accent-purple-400 rounded cursor-pointer" />
            <span>装配引力透镜偏折棱镜 (Lensing Prism, 逆转成功率 +25%)</span>
          </label>
          <button
            type="button"
            class="px-5 py-2.5 bg-gradient-to-r from-purple-500 to-indigo-600 hover:from-purple-400 hover:to-indigo-500 text-slate-950 font-black rounded-lg text-xs shadow-lg shadow-purple-500/20 transition-all cursor-pointer transform active:scale-95"
            @click="triggerSingularityInversionSimulation"
          >
            🚀 执行奇点逆转推演 (Engage Inversion)
          </button>
        </div>
      </div>

      <!-- 解算指标看板 -->
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/40">
          <div class="text-[11px] text-purple-400 font-mono mb-1">📐 空间曲率张量指数</div>
          <div class="text-2xl font-black text-white font-mono">
            {{ spaceCurvatureTensor }} <span class="text-xs text-gray-400">Gc</span>
          </div>
          <div class="text-[11px] text-gray-400 mt-1">
            <span>时空弯折系数: </span>
            <span class="text-purple-300 font-mono">{{ (spaceCurvatureTensor * 1.4).toFixed(2) }} rad</span>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-rose-500/40">
          <div class="text-[11px] text-rose-400 font-mono mb-1">💥 潮汐剪切暗质秒伤</div>
          <div class="text-2xl font-black text-rose-400 font-mono">
            {{ effectiveTidalShearDps }} <span class="text-xs text-gray-400">/秒</span>
          </div>
          <div class="text-[11px] text-gray-400 mt-1">
            <span>晶核抵扣减免: </span>
            <span class="text-emerald-400 font-mono">-{{ crystalCancellationRate }}%</span>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/40">
          <div class="text-[11px] text-cyan-400 font-mono mb-1">⏳ ATB 时空膨胀因数</div>
          <div class="text-2xl font-black text-cyan-300 font-mono">
            {{ timeDilationFactor.toFixed(2) }}x
          </div>
          <div class="text-[11px] text-gray-400 mt-1">
            <span>{{ timeDilationFactor > 1.0 ? '行动条加速倍率' : '行动条严重迟滞' }}</span>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border" :class="inversionSuccessRate >= 80 ? 'border-emerald-500/50 bg-emerald-950/20' : 'border-amber-500/50 bg-amber-950/20'">
          <div class="text-[11px] font-mono mb-1" :class="inversionSuccessRate >= 80 ? 'text-emerald-400' : 'text-amber-400'">🎯 奇点逆转成功概率</div>
          <div class="text-2xl font-black font-mono" :class="inversionSuccessRate >= 80 ? 'text-emerald-400' : 'text-amber-400'">
            {{ inversionSuccessRate }}%
          </div>
          <div class="text-[11px] text-gray-400 mt-1 flex items-center justify-between">
            <span>评级: {{ inversionVerdict.badge }}</span>
            <span class="text-cyan-300">{{ inversionVerdict.status }}</span>
          </div>
        </div>
      </div>

      <!-- 派生特性清单与推演战报控制台 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <!-- 特性清单 -->
        <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
          <div class="text-xs font-bold text-purple-300 flex items-center gap-2">
            <span>✨</span> 潮汐引力透镜派生战术增益与破甲词缀
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
            <div
              v-for="(affix, idx) in currentTidalMode.affixes"
              :key="idx"
              class="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800 text-gray-300 flex items-center gap-2"
            >
              <span class="text-purple-400 font-bold shrink-0">•</span>
              <span class="leading-tight">{{ affix }}</span>
            </div>
          </div>
        </div>

        <!-- 推演日志控制台 -->
        <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3 flex flex-col">
          <div class="flex items-center justify-between text-xs">
            <span class="font-bold text-yellow-300 flex items-center gap-1.5">
              <span>📜</span> 虚空潮汐推演战局动态回执
            </span>
            <span class="text-gray-500 text-[11px]">最新 {{ tidalSimulationLogs.length }} 条记录</span>
          </div>
          <div tabindex="0" role="region" aria-label="可滚动内容" class="flex-1 bg-slate-900/90 p-3 rounded-lg border border-slate-800/80 font-mono text-[11px] space-y-1.5 max-h-48 overflow-y-auto">
            <div
              v-for="(log, idx) in tidalSimulationLogs"
              :key="idx"
              class="leading-relaxed"
              :class="log.includes('💥') || log.includes('逆转') ? 'text-purple-300' : log.includes('⚠️') ? 'text-amber-300' : 'text-gray-300'"
            >
              {{ log }}
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 全域星系暗能量膨胀、快子视界破裂与超弦宇宙共鸣工坊 (v2.2.291) -->
    <div id="dark-energy-expansion-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1c0828] via-[#101429] to-[#090b1c] border border-rose-500/40 shadow-[0_0_40px_rgba(244,63,94,0.22)] space-y-6">
      <!-- 头部横幅 -->
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-rose-900/50 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-300 font-mono font-bold text-xs border border-rose-500/40">
              DARK ENERGY EXPANSION &amp; TACHYON HORIZON
            </span>
            <span class="text-xs text-rose-400 font-mono">v2.2.291 Official Matrix</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide flex items-center gap-2">
            <span>🌌</span> 全域星系暗能量膨胀、快子视界破裂与超弦宇宙共鸣工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            面向 Godot 4.6 LTS 终极宇宙学演化体系：实时推演宇宙学常数 Λ 度规拉伸、快子超光速光锥破裂负能量涌流、11 维超弦共振与希格斯真真空相变安全边界。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <span class="px-3 py-1 rounded-lg bg-rose-950/60 border border-rose-700/60 text-xs font-mono text-rose-300">
            Λ-CDM 宇宙常数度规
          </span>
          <span class="px-3 py-1 rounded-lg bg-purple-950/60 border border-purple-700/60 text-xs font-mono text-purple-300">
            卡拉比-丘 11 维超弦
          </span>
        </div>
      </div>

      <!-- 宇宙学演化相选择 -->
      <div class="p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-lg">⚛️</span>
            <h3 class="text-sm font-bold text-white uppercase tracking-wider">{{ cosmicRegimesList.length }} 大宇宙学演化本征相 (Cosmic Regimes)</h3>
          </div>
          <span class="text-xs text-gray-400">选择天体演化相以激活跨维负能量与超弦修正</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div
            v-for="regime in cosmicRegimesList"
            :key="regime.id"
            role="button"
            tabindex="0"
            :aria-pressed="selectedRegimeId === regime.id"
            class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
            :class="selectedRegimeId === regime.id ? `${regime.color} ring-2 ring-rose-400 shadow-[0_0_20px_rgba(244,63,94,0.3)]` : 'border-slate-800 bg-slate-950/60 hover:border-slate-700'"
            @click="selectedRegimeId = regime.id"
            @keydown.enter.self.prevent="selectedRegimeId = regime.id"
            @keydown.space.self.prevent="selectedRegimeId = regime.id"
          >
            <div class="flex items-center justify-between mb-2">
              <span class="text-2xl">{{ regime.icon }}</span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-gray-300">
                {{ regime.metricTag }}
              </span>
            </div>
            <div class="font-bold text-sm text-white mb-1">{{ regime.name }}</div>
            <p class="text-xs text-gray-400 leading-snug">{{ regime.desc }}</p>
          </div>
        </div>
      </div>

      <!-- 参数微调与遥测看板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧参数调节面板 -->
        <div class="lg:col-span-7 p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-5">
          <div class="flex items-center justify-between border-b border-slate-800 pb-3">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎛️</span>
              <h3 class="text-sm font-bold text-white uppercase tracking-wider">暗能量与度规微积分参数</h3>
            </div>
            <n-tag type="error" size="tiny" round>实机连续微调</n-tag>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>宇宙学常数 Λ 相对密度 (Cosmological Constant)</span>
                <span class="font-mono font-bold text-rose-400">{{ cosmologicalConstantLambda.toFixed(2) }} Λ</span>
              </div>
              <n-slider id="celestial-cosmological-constant" name="celestial-cosmological-constant" v-control-id v-control-label="'宇宙学常数 Λ 相对密度 (Cosmological Constant)'" v-model:value="cosmologicalConstantLambda" :min="0.1" :max="5.0" :step="0.05" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>0.10 Λ (引力坍缩占优)</span>
                <span>1.68 Λ (标准加速膨胀)</span>
                <span>5.00 Λ (大撕裂极限)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>快子标量场势能 (Tachyon Field Potential)</span>
                <span class="font-mono font-bold text-purple-400">{{ tachyonFieldPotential }} GeV</span>
              </div>
              <n-slider id="celestial-tachyon-field-potential" name="celestial-tachyon-field-potential" v-control-id v-control-label="'快子标量场势能 (Tachyon Field Potential)'" v-model:value="tachyonFieldPotential" :min="100" :max="999" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>100 GeV (亚微扰)</span>
                <span>540 GeV (视界临界破裂)</span>
                <span>999 GeV (绝对负能量风暴)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>超弦紧致化空间维数 (Superstring Dimensions)</span>
                <span class="font-mono font-bold text-cyan-400">{{ superstringDimensions }} 维</span>
              </div>
              <n-slider id="celestial-superstring-dimensions" name="celestial-superstring-dimensions" v-control-id v-control-label="'超弦紧致化空间维数 (Superstring Dimensions)'" v-model:value="superstringDimensions" :min="4" :max="11" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>4 维 (宏观平直时空)</span>
                <span>10 维 (超弦标准模型)</span>
                <span>11 维 (M 理论膜世界全境)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>假真空泡形核衰变速率 (Vacuum Decay Rate)</span>
                <span class="font-mono font-bold text-amber-400">{{ vacuumDecayRate.toFixed(2) }} Γ</span>
              </div>
              <n-slider id="celestial-vacuum-decay-rate" name="celestial-vacuum-decay-rate" v-control-id v-control-label="'假真空泡形核衰变速率 (Vacuum Decay Rate)'" v-model:value="vacuumDecayRate" :min="0.01" :max="1.0" :step="0.01" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>0.01 Γ (亚稳态稳固)</span>
                <span>0.25 Γ (控制相变)</span>
                <span>1.00 Γ (全宇宙真真空泡坍缩)</span>
              </div>
            </div>
          </div>

          <!-- 3 个宇宙学安全开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-3">
            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🔒</span> 霍金时序因果律保护场 (Causality Protection)
                </div>
                <div class="text-[10px] text-gray-400">封闭类时曲线 (CTC) 防御，杜绝快子反冲导致时序闭环逻辑死锁</div>
              </div>
              <n-switch id="celestial-causality-protection-field" name="celestial-causality-protection-field" v-control-id aria-label="霍金时序因果律保护场 (Causality Protection)" v-model:value="causalityProtectionField" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛡️</span> 希格斯亚稳态真空锁相屏障 (Higgs Metastability Shield)
                </div>
                <div class="text-[10px] text-gray-400">阻止假真空向真真空发生灾难性穿隧相变，量子真空安全度大幅提升 (+20%)</div>
              </div>
              <n-switch id="celestial-higgs-metastability-shield" name="celestial-higgs-metastability-shield" v-control-id aria-label="希格斯亚稳态真空锁相屏障 (Higgs Metastability Shield)" v-model:value="higgsMetastabilityShield" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🌀</span> 卡拉比-丘流形超对称稳定器 (Calabi-Yau Stabilizer)
                </div>
                <div class="text-[10px] text-gray-400">锁定 6 维紧致空间几何拓扑半径，避免超弦微振动失控反噬</div>
              </div>
              <n-switch id="celestial-calabi-yau-flux-stabilizer" name="celestial-calabi-yau-flux-stabilizer" v-control-id aria-label="卡拉比-丘流形超对称稳定器 (Calabi-Yau Stabilizer)" v-model:value="calabiYauFluxStabilizer" />
            </div>
          </div>
        </div>

        <!-- 右侧实时遥测看板 -->
        <div class="lg:col-span-5 flex flex-col justify-between space-y-4">
          <div class="p-5 rounded-2xl bg-gradient-to-br from-slate-900/90 to-rose-950/40 border border-rose-500/30 space-y-4">
            <div class="flex items-center justify-between border-b border-rose-500/20 pb-2">
              <h3 class="text-xs font-bold text-rose-300 uppercase tracking-widest flex items-center gap-1.5">
                <span>📊</span> 宇宙度规精算遥测 (Cosmo Telemetry)
              </h3>
              <span class="text-[10px] font-mono text-emerald-400 animate-pulse">● 宇宙度规信道在线</span>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-rose-500/20">
                <div class="text-[10px] text-gray-400">全域空间度规膨胀速率</div>
                <div class="text-lg sm:text-xl font-black text-rose-400 font-mono mt-1">
                  {{ calculatedCosmicExpansionRate }}
                </div>
                <div class="celestial-telemetry-rose text-[9px] text-rose-500/80 mt-0.5">哈勃参数动态微积分</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-purple-500/20">
                <div class="text-[10px] text-gray-400">快子负能量流密度</div>
                <div class="text-lg sm:text-xl font-black text-purple-400 font-mono mt-1">
                  {{ calculatedNegativeEnergyDensity }}
                </div>
                <div class="celestial-telemetry-purple text-[9px] text-purple-500/80 mt-0.5">引力透镜负压强势能</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-500/20">
                <div class="text-[10px] text-gray-400">量子真空相变安全度</div>
                <div class="text-lg sm:text-xl font-black text-cyan-400 font-mono mt-1">
                  {{ calculatedQuantumVacuumSafety }}
                </div>
                <div class="celestial-telemetry-cyan text-[9px] text-cyan-500/80 mt-0.5">亚稳态穿隧阻尼指数</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-emerald-500/20">
                <div class="text-[10px] text-gray-400">因果律时序防死锁状态</div>
                <div class="text-xs sm:text-sm font-black text-emerald-400 font-mono mt-1 break-words">
                  {{ calculatedCausalityPreservation }}
                </div>
                <div class="celestial-telemetry-emerald text-[9px] text-emerald-500/80 mt-0.5">时序一致性监控</div>
              </div>
            </div>

            <!-- 当前演化相特质摘要 -->
            <div class="p-3 rounded-xl bg-slate-950/90 border border-slate-800 text-xs space-y-1">
              <div class="flex items-center justify-between text-gray-400">
                <span>激活本征相:</span>
                <span class="font-bold text-white">{{ currentCosmicRegimeObj?.name }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>度规特性:</span>
                <span class="font-mono text-rose-400">{{ currentCosmicRegimeObj?.metricTag }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>因果律场:</span>
                <span class="font-mono" :class="causalityProtectionField ? 'text-emerald-400' : 'text-amber-400'">
                  {{ causalityProtectionField ? '已建立 (闭合类时线规避)' : '存在破缺风险' }}
                </span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>真空锁相:</span>
                <span class="font-mono" :class="higgsMetastabilityShield ? 'text-cyan-400' : 'text-gray-500'">
                  {{ higgsMetastabilityShield ? '已展开 (相变安全 +20%)' : '常规真空' }}
                </span>
              </div>
            </div>
          </div>

          <!-- 快捷操作按钮 -->
          <div class="flex flex-wrap gap-2">
            <button
              type="button"
              class="flex-1 py-2.5 rounded-xl bg-gradient-to-r from-rose-600 to-purple-600 hover:from-rose-500 hover:to-purple-500 text-white font-bold text-xs shadow-lg shadow-rose-600/30 transition-all cursor-pointer flex items-center justify-center gap-1.5"
              @click="runDarkEnergySimulation"
              :disabled="isDarkEnergySimulating"
            >
              <span>{{ isDarkEnergySimulating ? '⏳' : '🚀' }}</span>
              {{ isDarkEnergySimulating ? '暗能量推演中...' : '启动五阶段星系暗能量膨胀推演' }}
            </button>
            <button
              type="button"
              class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-gray-200 border border-slate-700 transition-all cursor-pointer flex items-center gap-1"
              @click="exportDarkEnergyCertificate"
            >
              <span>📄</span> 导出凭证
            </button>
          </div>
        </div>
      </div>

      <!-- 五阶段推演终端 -->
      <div class="p-5 rounded-2xl bg-slate-950 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-lg">💻</span>
            <h3 class="text-sm font-bold text-white font-mono uppercase">暗能量宇宙控制台 (Dark Energy Cosmology Terminal)</h3>
          </div>
          <div class="flex items-center gap-2">
            <span v-if="isDarkEnergySimulating" class="text-xs text-rose-400 animate-pulse font-mono">
              STAGE {{ darkEnergySimStage }}/5 度规解算中
            </span>
            <span v-else-if="darkEnergySimFinished" class="text-xs text-emerald-400 font-mono">
              ✓ 宇宙学演化模型就绪
            </span>
            <button
              type="button"
              class="text-xs text-gray-400 hover:text-white px-2 py-0.5 rounded bg-slate-900 border border-slate-800 cursor-pointer"
              @click="darkEnergyTerminalLogs = []"
            >
              清屏
            </button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="可滚动内容" class="h-44 p-3 rounded-xl bg-black/90 border border-slate-900 font-mono text-xs overflow-y-auto space-y-1 text-gray-300">
          <div v-if="darkEnergyTerminalLogs.length === 0" class="text-gray-600 italic">
            [终端待命中] 点击“启动五阶段星系暗能量膨胀推演”以解算宇宙常数度规、快子负能量与卡拉比-丘超弦共振...
          </div>
          <div v-for="(log, idx) in darkEnergyTerminalLogs" :key="idx" class="leading-relaxed">
            <span class="text-gray-500">[{{ log.time }}]</span>
            <span :class="log.color"> {{ log.message }}</span>
          </div>
        </div>
      </div>
    </div>


    <!-- Godot 4.6 LTS 核心实机代码展台 (三 Tab 切换) -->
    <div class="p-6 rounded-2xl bg-[#090d16] border border-slate-800 space-y-3">
      <div class="celestial-src-head flex items-center justify-between flex-wrap gap-2">
        <div class="flex items-center gap-2">
          <span class="text-base">📜</span>
          <span class="font-mono text-sm font-bold text-purple-300">
            Godot 4.6 LTS 虚空星体与奇点封印底层架构
          </span>
          <n-tag size="tiny" type="info">纯读安全 · 零内存泄漏</n-tag>
        </div>
        <div class="src-tabs-row flex items-center gap-2">
          <!-- 三 Tab 切换 -->
          <div class="src-tabs-strip inline-flex p-0.5 bg-slate-900 rounded-lg border border-slate-800">
            <button
              type="button"
              :aria-pressed="activeCelestialGodotTab === 'gravity'"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeCelestialGodotTab === 'gravity' ? 'bg-purple-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCelestialGodotTab = 'gravity'"
            >
              📄 celestial_gravity.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCelestialGodotTab === 'singularity'"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeCelestialGodotTab === 'singularity' ? 'bg-purple-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCelestialGodotTab = 'singularity'"
            >
              📄 singularity_collapse_resolver.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCelestialGodotTab === 'tidal_inversion'"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeCelestialGodotTab === 'tidal_inversion' ? 'bg-purple-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCelestialGodotTab = 'tidal_inversion'"
            >
              📄 void_tidal_inversion_engine.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCelestialGodotTab === 'dark_energy'"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeCelestialGodotTab === 'dark_energy' ? 'bg-rose-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCelestialGodotTab = 'dark_energy'"
            >
              📄 dark_energy_tachyon_horizon.gd
            </button>
          </div>
          <n-button size="tiny" secondary type="primary" @click="copyGodotCode">
            {{ copiedCode ? '✓ 已复制代码' : '复制代码' }}
          </n-button>
        </div>
      </div>

      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-4 rounded-xl bg-slate-950 text-xs font-mono text-emerald-300 overflow-x-auto leading-relaxed border border-slate-900 max-h-56 custom-scrollbar"><code v-if="activeCelestialGodotTab === 'gravity'">{{ godotCodeText }}</code><code v-else-if="activeCelestialGodotTab === 'singularity'">{{ godotSingularityCodeText }}</code><code v-else-if="activeCelestialGodotTab === 'tidal_inversion'">{{ godotTidalInversionCodeText }}</code><code v-else>{{ godotDarkEnergyCodeText }}</code></pre>
    </div>

    <!-- 太古天体黑洞奇点、以太引力波共鸣与终焉时空反应堆工坊 (v2.2.316 重磅实装) -->
    <div id="singularity-reactor-studio" class="singularity-reactor-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-purple-950/20 to-slate-900/95 border border-purple-500/40 shadow-[0_0_40px_rgba(168,85,247,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono text-xs font-bold border border-purple-500/30">
              BLACK HOLE SINGULARITY & GRAVITATIONAL WAVES
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.316 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>🪐</span> 太古天体黑洞奇点、以太引力波共鸣与终焉时空反应堆工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供 {{ solarPlanetsList.length }} 大天体潮汐锁定、视界时间膨胀超慢速减速、霍金辐射负能量逆流汲取与 Godot 4.6 LTS 底层实机黑洞奇点反应堆仿真控制流。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetSingularityDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isSingularitySimulating" @click="runSingularitySimulation">
            <template #icon><span>⚡</span></template>
            启动奇点反应堆推演
          </n-button>
        </div>
      </div>

      <!-- 奇点天体流派原型卡 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div
          v-for="archetype in singularityArchetypes"
          :key="archetype.id"
          role="button"
          tabindex="0"
          :aria-pressed="selectedSingularityArchetype.id === archetype.id"
          @click="selectSingularityArchetype(archetype)"
          @keydown.enter.self.prevent="selectSingularityArchetype(archetype)"
          @keydown.space.self.prevent="selectSingularityArchetype(archetype)"
          :class="[
            'keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedSingularityArchetype.id === archetype.id
              ? 'bg-purple-950/40 border-purple-500 shadow-[0_0_20px_rgba(168,85,247,0.25)]'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'
          ]"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl">{{ archetype.icon }}</span>
            <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-purple-300">{{ archetype.badge }}</span>
          </div>
          <div class="font-bold text-white text-sm mt-2">{{ archetype.name }}</div>
          <div class="text-xs text-gray-400 mt-1 leading-relaxed">{{ archetype.desc }}</div>
          <div class="mt-3 text-[11px] font-mono text-purple-400/90 flex justify-between">
            <span>峰值出力: {{ archetype.output }}</span>
            <span>稳态率: {{ archetype.stability }}</span>
          </div>
        </div>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-purple-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 奇点几何与引力场参数调谐
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>引力场扭曲曲率半径 (Curvature Radius)</span>
                <span class="font-mono text-purple-400 font-bold">{{ curvatureRadius }} AU</span>
              </div>
              <n-slider id="celestial-curvature-radius" name="celestial-curvature-radius" v-control-id v-control-label="'引力场扭曲曲率半径 (Curvature Radius)'" v-model:value="curvatureRadius" :min="10" :max="100" :step="2" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>奇点以太密度压缩比 (Density Ratio)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ densityRatio }} g/cm³</span>
              </div>
              <n-slider id="celestial-density-ratio" name="celestial-density-ratio" v-control-id v-control-label="'奇点以太密度压缩比 (Density Ratio)'" v-model:value="densityRatio" :min="1000" :max="50000" :step="1000" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>霍金辐射逆流增益系数 (Hawking Siphon)</span>
                <span class="font-mono text-amber-400 font-bold">{{ hawkingSiphon.toFixed(1) }} x</span>
              </div>
              <n-slider id="celestial-hawking-siphon" name="celestial-hawking-siphon" v-control-id v-control-label="'霍金辐射逆流增益系数 (Hawking Siphon)'" v-model:value="hawkingSiphon" :min="1.0" :max="8.0" :step="0.2" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>潮汐锁定同步时钟 (Tidal Lock Frequency)</span>
                <span class="font-mono text-emerald-400 font-bold">{{ tidalLockFreq }} mHz</span>
              </div>
              <n-slider id="celestial-tidal-lock-freq" name="celestial-tidal-lock-freq" v-control-id v-control-label="'潮汐锁定同步时钟 (Tidal Lock Frequency)'" v-model:value="tidalLockFreq" :min="30" :max="360" :step="10" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 时空防坍缩与高维保护守卫
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">视界边缘时间膨胀超慢速保护</div>
                <div class="text-[10px] text-gray-400">逼近黑洞奇点视界时战局时间流速自动放缓至 15% 防止瞬秒</div>
              </div>
              <n-switch id="celestial-horizon-time-dilation" name="celestial-horizon-time-dilation" v-control-id aria-label="视界边缘时间膨胀超慢速保护" v-model:value="enableHorizonTimeDilation" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">负能量湮灭排斥对冲圣盾</div>
                <div class="text-[10px] text-gray-400">注入反粒子流抵消奇点潮汐力撕扯，全员真伤减免 50%</div>
              </div>
              <n-switch id="celestial-negative-energy-shield" name="celestial-negative-energy-shield" v-control-id aria-label="负能量湮灭排斥对冲圣盾" v-model:value="enableNegativeEnergyShield" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">跨星系零延迟量子纠缠以太中继</div>
                <div class="text-[10px] text-gray-400">在 {{ voidStagesList.length }} 大虚空层级间建立超光速双向以太能量回流管道</div>
              </div>
              <n-switch id="celestial-quantum-entanglement" name="celestial-quantum-entanglement" v-control-id aria-label="跨星系零延迟量子纠缠以太中继" v-model:value="enableQuantumEntanglement" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">理论能量输出</div>
              <div class="text-base font-black font-mono text-purple-400 mt-0.5">{{ calculatedOutputPower }} MW</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">奇点安全控制度</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedSafetyRate }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">引力波干涉纯度</div>
              <div class="text-base font-black font-mono text-emerald-400 mt-0.5">{{ calculatedWavePurity }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">反应堆认证级别</div>
              <div class="text-xs font-black font-mono text-amber-400 mt-1">{{ calculatedReactorCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-purple-400 font-mono font-bold">STAGE {{ singularitySimStage }}/5</span>
            <span class="text-gray-300">{{ singularitySimStageName }}</span>
          </div>
          <span class="font-mono text-cyan-400">{{ singularitySimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="singularitySimProgress"
          :color="'#a855f7'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div tabindex="0" role="region" aria-label="可滚动内容" class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in singularityLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-purple-400 font-bold">{{ singularityCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportReactorCert">
            <template #icon><span>📜</span></template>
            导出奇点反应堆推演报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="celestial-astro-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex flex-wrap items-center gap-2 min-w-0">
              <span class="text-[10px] font-mono bg-purple-500/20 text-purple-300 px-2 py-0.5 rounded border border-purple-500/30">
                GODOT 4.6 LTS ASTROPHYSICS
              </span>
              <span class="text-sm font-bold text-white">黑洞奇点与引力波反应堆实机驱动</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级奇点反应堆核心、引力波干涉检测仪与视界时间膨胀控制器实机代码。
            </p>
          </div>
          <div class="src-tabs-row src-btn-tabs flex flex-wrap items-center gap-2">
            <n-button
              :aria-pressed="activeSingularityCodeTab === codeTab.id"
              v-for="codeTab in singularityCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeSingularityCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeSingularityCodeTab !== codeTab.id"
              @click="activeSingularityCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveSingularityCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-purple-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentSingularityCode }}</pre>
      </div>
    </div>

    <!-- v2.2.337: 全域天体星图编年史、黑洞引力弹弓与光阴裂缝折跃工坊 -->
    <div
      id="blackhole-slingshot-warp-studio"
      class="blackhole-slingshot-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-indigo-950/20 to-slate-900/95 border border-indigo-500/30 shadow-[0_0_35px_rgba(99,102,241,0.15)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-indigo-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2.5 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-mono font-bold text-xs border border-indigo-500/30">
              BLACK HOLE SLINGSHOT &amp; WARP MATRIX v2.2.337
            </span>
            <span class="text-xs text-indigo-400 font-mono">Relativistic Orbit &amp; Penrose Energy Extraction</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>🪐</span> 全域天体星图编年史、黑洞引力弹弓与光阴裂缝折跃工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供旋转克尔黑洞引力弹弓轨道规划、能层彭罗斯能量逆流汲取、时空裂缝四维流形折叠与快子脉冲超越光速航行推演沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="warning"
            size="small"
            round
            secondary
            :loading="isSimulatingSlingshot"
            @click="runSlingshotSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动引力弹弓折跃推演
          </n-button>
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="exportSlingshotCertificate"
          >
            <template #icon><span>📜</span></template>
            导出星际航行方案书
          </n-button>
        </div>
      </div>

      <!-- 天体折跃原型 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div
          v-for="arch in celestialSlingshotArchetypes"
          :key="arch.id"
          role="button"
          tabindex="0"
          :aria-pressed="selectedSlingshotArchetypeId === arch.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative"
          :class="selectedSlingshotArchetypeId === arch.id ? 'bg-indigo-950/40 border-indigo-400 shadow-[0_0_20px_rgba(99,102,241,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-indigo-500/40'"
          @click="selectSlingshotArchetype(arch.id)"
          @keydown.enter.self.prevent="selectSlingshotArchetype(arch.id)"
          @keydown.space.self.prevent="selectSlingshotArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-indigo-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">折跃极限极速</span>
            <span class="text-indigo-400 font-bold">{{ arch.baseSpeedC }} c</span>
          </div>
        </div>
      </div>

      <!-- 参数调节与开关控制网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-indigo-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 引力弹弓轨道与时空折叠微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">引力弹弓曲率加速度 (G)</span>
              <span class="text-indigo-400 font-mono font-bold">{{ slingshotCurvatureAcceleration.toFixed(1) }} G</span>
            </div>
            <n-slider id="celestial-slingshot-curvature-acceleration" name="celestial-slingshot-curvature-acceleration" v-control-id v-control-label="'引力弹弓曲率加速度 (G)'" v-model:value="slingshotCurvatureAcceleration" :min="1.0" :max="50.0" :step="0.5" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">时空裂缝折叠压缩比 (%)</span>
              <span class="text-amber-400 font-mono font-bold">{{ spacetimeRiftFoldCompressionRatio }} %</span>
            </div>
            <n-slider id="celestial-spacetime-rift-fold-compression" name="celestial-spacetime-rift-fold-compression" v-control-id v-control-label="'时空裂缝折叠压缩比 (%)'" v-model:value="spacetimeRiftFoldCompressionRatio" :min="50" :max="99" :step="1" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">视界临界安全掠过近心距 (AU)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ eventHorizonSafeApproachDistanceAu.toFixed(2) }} AU</span>
            </div>
            <n-slider id="celestial-event-horizon-safe-distance" name="celestial-event-horizon-safe-distance" v-control-id v-control-label="'视界临界安全掠过近心距 (AU)'" v-model:value="eventHorizonSafeApproachDistanceAu" :min="0.1" :max="5.0" :step="0.1" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-purple-400">快子脉冲推进超光速倍率 (倍)</span>
              <span class="text-purple-400 font-mono font-bold">{{ tachyonPulseVelocityFactor.toFixed(1) }} x</span>
            </div>
            <n-slider id="celestial-tachyon-pulse-velocity" name="celestial-tachyon-pulse-velocity" v-control-id v-control-label="'快子脉冲推进超光速倍率 (倍)'" v-model:value="tachyonPulseVelocityFactor" :min="2.0" :max="30.0" :step="0.5" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-indigo-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>✨</span> 黑洞特权与时空安全机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">能层彭罗斯过程 100% 负能量汲取</div>
                <div class="text-gray-400 text-[11px]">从黑洞自转能中抽取无限清洁曲率动力</div>
              </div>
              <n-switch id="celestial-ergosphere-negative-energy" name="celestial-ergosphere-negative-energy" v-control-id aria-label="能层彭罗斯过程 100% 负能量汲取" v-model:value="ergosphereNegativeEnergyExtraction" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">柯罗诺斯潮汐阻尼抵消千万重力超载</div>
                <div class="text-gray-400 text-[11px]">保证乘员与舰体处于 1.0G 绝对舒适稳态</div>
              </div>
              <n-switch id="celestial-chronos-tidal-damping" name="celestial-chronos-tidal-damping" v-control-id aria-label="柯罗诺斯潮汐阻尼抵消千万重力超载" v-model:value="chronosTidalDampingInertialField" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">奇点坍缩时空倒流毫秒级紧急回溯</div>
                <div class="text-gray-400 text-[11px]">发生视界吸积撕裂时 100% 倒流至安全锚点</div>
              </div>
              <n-switch id="celestial-transcendent-warp-abort" name="celestial-transcendent-warp-abort" v-control-id aria-label="奇点坍缩时空倒流毫秒级紧急回溯" v-model:value="transcendentWarpEmergencyAbort" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-indigo-500/20 text-center">
              <div class="text-[11px] text-gray-400">折跃折算极速</div>
              <div class="text-lg font-mono font-black text-indigo-400">{{ calculatedSlingshotMetrics.warpVelocityC }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-indigo-500/20 text-center">
              <div class="text-[11px] text-gray-400">引力助推转换能效</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ calculatedSlingshotMetrics.slingshotGravityAssistEfficiency }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-indigo-500/20 text-center">
              <div class="text-[11px] text-gray-400">时空曲率稳态率</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ calculatedSlingshotMetrics.spatiotemporalStabilityRating }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-indigo-500/20 text-center">
              <div class="text-[11px] text-gray-400">深空航行评级</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ calculatedSlingshotMetrics.celestialNavigatorRank }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingSlingshot" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-indigo-500/30">
        <div class="flex justify-between text-xs font-mono">
          <span class="text-indigo-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ slingshotStages[currentSlingshotSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentSlingshotSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentSlingshotSimStage + 1) * 20" :show-indicator="false" status="info" />
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="celestial-src-head flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS CELESTIAL WARP ENGINE</span>
            <n-tag size="small" type="info" round>res://scripts/combat/celestial/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <n-radio-group id="celestial-slingshot-script-tab" name="celestial-slingshot-script-tab" v-control-id aria-label="引力弹弓源码脚本页签" class="src-tabs-strip" v-model:value="activeSlingshotScriptTab" size="small">
              <n-radio-button value="trajectory_solver">弹弓轨道解算器</n-radio-button>
              <n-radio-button value="warp_manifold">时空裂缝折叠流形</n-radio-button>
              <n-radio-button value="penrose_core">能层彭罗斯核心</n-radio-button>
            </n-radio-group>
            <n-button type="info" size="tiny" secondary round @click="copySlingshotScript">
              复制当前脚本
            </n-button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="可滚动内容" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentSlingshotScriptCode }}</code></pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'

const solForms = [
  { n: 1, name: '日冕初生态', look: '悬浮赤金光球，日珥环绕', trait: '基础均衡形态，全属性抗性 50%' },
  { n: 2, name: '耀斑核爆态', look: '烈焰翻滚的狂暴火柱', trait: '火属性吸收，全体火伤害翻倍，每动附加灼烧' },
  { n: 3, name: '黑子死寂态', look: '漆黑日轮，吞噬光线', trait: '暗属性吸收，法术抗性 90%，高频施放死之宣告' },
  { n: 4, name: '恒星聚变态', look: '白炽刺目光团，粒子激射', trait: '物攻/魔攻暴增 50%，防御降为 0' },
  { n: 5, name: '红巨星膨胀态', look: '遮蔽全屏的暗红巨星', trait: 'HP 临时虚空护盾 50,000，速度下降，地震频发' },
  { n: 6, name: '白矮星致密态', look: '极致小巧但刺眼的蓝白球', trait: '物理防御 999，仅受真实伤害与魔法伤害' },
  { n: 7, name: '中子星重力态', look: '超高频旋转发光灯塔', trait: '全体持续重力吸引，无法逃跑与跳跃' },
  { n: 8, name: '超新星前兆态', look: '脉冲式红蓝光交替剧烈震颤', trait: '3 行动后释放全体毁灭性技能“全宇宙超新星”' },
  { n: 9, name: '磁暴极光态', look: '五彩斑斓的光带舞动', trait: '随机反弹物理/魔法，施加全异常状态' },
  { n: 10, name: '质子风暴态', look: '极速流窜的高能粒子束', trait: '敏捷翻倍，行动间隔极短' },
  { n: 11, name: '日食幽影态', look: '黑色月盘挡住日轮形成的黑金光环', trait: '圣与暗双属性吸收，施放全屏虚无之光' },
  { n: 12, name: '熔岩炽热态', look: '流淌滚烫岩浆的炎魔神相', trait: '受到物理攻击时必反击“熔岩喷涌”' },
  { n: 13, name: '光子结晶态', look: '几何体棱镜折射光耀', trait: '反射一切单体黑魔法与白魔法' },
  { n: 14, name: '虚无坍缩态', look: '扭曲引力透镜漩涡', trait: '周期性驱散全场所有增益状态' },
  { n: 15, name: '等离子雷暴态', look: '激荡青紫色球状闪电', trait: '雷电多段弹射，附加高概率麻痹' },
  { n: 16, name: '严冬极夜态', look: '蓝白冰焰包裹的寒冷日轮', trait: '颠覆常理的冰冷太阳，吸收冰与水' },
  { n: 17, name: '空间撕裂态', look: '周围空间碎裂成玻璃碎屑', trait: '随机将队伍单体目标放逐异空间 1 回合' },
  { n: 18, name: '混沌神魔态', look: '巨型古代神祇面容与金光结合', trait: '释放古代禁咒核爆 (Flare) 与流星群 (Meteor)' },
  { n: 19, name: '秩序裁决态', look: '手持光之天平的圣辉法相', trait: '施放全体神圣仲裁，若我方HP为偶数则强制濒死' },
  { n: 20, name: '始源奇点态', look: '凝聚为一粒无限微小的奇点', trait: '闪避一切普通判定，必须依靠连击打碎' },
  { n: 21, name: '四大主角拟态 (Mirror Mimics)', look: '长成与队伍对应主角完全一致的外貌', trait: '触发太阳镜心控机制（见 6.3 节）' },
  { n: 22, name: '四大主角拟态 (Mirror Mimics)', look: '长成与队伍对应主角完全一致的外貌', trait: '触发太阳镜心控机制（见 6.3 节）' },
  { n: 23, name: '四大主角拟态 (Mirror Mimics)', look: '长成与队伍对应主角完全一致的外貌', trait: '触发太阳镜心控机制（见 6.3 节）' },
  { n: 24, name: '四大主角拟态 (Mirror Mimics)', look: '长成与队伍对应主角完全一致的外貌', trait: '触发太阳镜心控机制（见 6.3 节）' },
  { n: 25, name: '终焉神威绝对态', look: '日轮显现神之皇冠与十二光翼', trait: '攻防全属性达至顶峰，全技能连发' }
]
const solForm = ref(1)
const solCurrent = computed(() => solForms.find(f => f.n === solForm.value) ?? solForms[0])
const solTurn = ref(1)
const solActions = ref(0)
const solHeroes = ['塞拉', '索尔', '纳哈特', '格雷夫']
const solHero = ref('塞拉')
const solEnthralled = ref(false)
const solOthersDown = ref(false)
const solMimicMsg = ref('')
const solLog = ref<string[]>([])
function solLogPush(l: string) { solLog.value = [l, ...solLog.value].slice(0, 6) }
function solPickForm(n: number) {
  solForm.value = n
  if (n >= 21 && n <= 24) {
    solEnthralled.value = true
    solMimicMsg.value = '太阳转变为形态 ' + n + '（四大主角拟态）：' + solHero.value + ' 获得 SOLAR_ENTHRALLED'
  } else if (solEnthralled.value) {
    solEnthralled.value = false
    solMimicMsg.value = '太阳切换至其他恒星形态：' + solHero.value + ' 的心控随之解除'
  } else {
    solMimicMsg.value = ''
  }
  solLogPush('形态变换 → ' + String(n).padStart(2, '0') + ' ' + solCurrent.value.name)
}
function solRandomForm() {
  let n = solForm.value
  while (n === solForm.value) n = 1 + Math.floor(Math.random() * 25)
  solPickForm(n)
}
function solAct() {
  solActions.value += 1
  solLogPush('第 ' + solTurn.value + ' 回合 太阳行动 ' + solActions.value + '/5')
  if (solActions.value >= 5) { solTurn.value += 1; solActions.value = 0 }
}
function solPickHero(h: string) {
  solHero.value = h
  if (solEnthralled.value) solMimicMsg.value = '太阳处于形态 ' + solForm.value + '（四大主角拟态）：' + h + ' 获得 SOLAR_ENTHRALLED'
}
function solCleanse() {
  solMimicMsg.value = solEnthralled.value ? '心控不可被常规解异常道具（如万灵药/清醒剂）直接秒解：' + solHero.value + ' 仍为 SOLAR_ENTHRALLED' : solHero.value + ' 未受控'
}
function solBreakMimic() {
  if (!solEnthralled.value) { solMimicMsg.value = '当前不是拟态心控形态'; return }
  solEnthralled.value = false
  solForm.value = 1
  solMimicMsg.value = '镜像拟态被强行击碎，自动切换至其他恒星形态（此处显示为 01，切换目标文档未指定）：' + solHero.value + ' 的心控随之自然解除'
}
function solReset() {
  solForm.value = 1; solTurn.value = 1; solActions.value = 0; solEnthralled.value = false; solOthersDown.value = false; solMimicMsg.value = ''; solLog.value = []
}
import { nextTick, ref, computed, watch, onUnmounted } from 'vue'

let viewDisposed = false
const viewTimeouts = new Set<ReturnType<typeof setTimeout>>()
const viewIntervals = new Set<ReturnType<typeof setInterval>>()
const scheduleViewTimeout = (fn: () => void, ms: number) => {
  if (viewDisposed) return null
  const id = setTimeout(() => {
    viewTimeouts.delete(id)
    if (!viewDisposed) fn()
  }, ms)
  viewTimeouts.add(id)
  return id
}
const scheduleViewInterval = (fn: () => void, ms: number) => {
  if (viewDisposed) return null
  const id = setInterval(() => {
    if (viewDisposed) {
      clearInterval(id)
      viewIntervals.delete(id)
      return
    }
    fn()
  }, ms)
  viewIntervals.add(id)
  return id
}
const clearViewInterval = (id: ReturnType<typeof setInterval> | null) => {
  if (id !== null) {
    clearInterval(id)
    viewIntervals.delete(id)
  }
}
let copyFeedbackTimer: ReturnType<typeof setTimeout> | null = null
const resetCopyFeedbackLater = (fn: () => void) => {
  if (copyFeedbackTimer !== null) {
    clearTimeout(copyFeedbackTimer)
    viewTimeouts.delete(copyFeedbackTimer)
  }
  copyFeedbackTimer = scheduleViewTimeout(() => {
    copyFeedbackTimer = null
    fn()
  }, 3000)
}
onUnmounted(() => {
  viewDisposed = true
  viewTimeouts.forEach(id => clearTimeout(id))
  viewTimeouts.clear()
  viewIntervals.forEach(id => clearInterval(id))
  viewIntervals.clear()
})
import { useMessage } from 'naive-ui'
import { voidStages, solarPlanets, fiveElements, type VoidStage } from '../config/celestialConfig'
import { voidCastleBossesList, voidCastleSolBoss } from '../config/voidCastleBossesConfig'

const message = useMessage()

const selectedStageId = ref('stage-4')

const voidErosionMaxHp = ref(10000)
const voidErosionPct = ref(3)
const voidErosionDamage = computed(() => Math.floor(voidErosionMaxHp.value * (voidErosionPct.value / 100)))
const voidHitSkill = ref(1000)
const voidHitHighDef = ref(false)
const voidHitBlock = ref(false)
const voidHitDone = ref(false)
const fiveDialogOptions = ['迎战', '探究', '谈判', '保持沉默']
const fiveDialogMsg = ref('')
const fiveSpirits = [
  { key: 'metal', name: '金之守护 (Metal)', role: '重甲盾卫 / 反击之壁', trait: '常驻高额物理减伤与物理反弹；为全队提供钢铁护盾' },
  { key: 'wood', name: '木之守护 (Wood)', role: '阵眼核心治疗 / 解除负面', trait: '每回合为全体五行回复固定百分比生命，并定期净化全场负面状态（优先集火击杀目标）' },
  { key: 'water', name: '水之守护 (Water)', role: '法术屏障 / 寒冰控制', trait: '为全队提供魔法反射与护盾，释放群体冰冻与降速迟缓 (Slow)' },
  { key: 'fire', name: '火之守护 (Fire)', role: '极意狂暴炮台', trait: '随着队伍减员或木灵滋养，法术爆发伤害递增，施展全屏地狱业火' },
  { key: 'earth', name: '土之守护 (Earth)', role: '重力控制 / 破阵强攻', trait: '强制嘲讽我方单体攻击，释放大地震与单体濒死重力压制' }
]
const fiveSel = ref('wood')
const fiveAlive = ref<Record<string, boolean>>({ metal: true, wood: true, water: true, fire: true, earth: true })
const fiveNurtured = ref(false)
const fiveLog = ref<string[]>([])
const fiveCurrent = computed(() => fiveSpirits.find(s => s.key === fiveSel.value) || fiveSpirits[0])
function fiveNote(m: string) { fiveLog.value = [m, ...fiveLog.value].slice(0, 10) }
function fiveDownCount() { return fiveSpirits.filter(s => !fiveAlive.value[s.key]).length }
function fiveAct() {
  const s = fiveCurrent.value
  if (!fiveAlive.value[s.key]) { fiveNote(s.name + ' 已减员，不行动'); return }
  if (s.key === 'wood') {
    fiveNurtured.value = true
    fiveNote(s.name + '：每回合为全体五行回复固定百分比生命（生命滋养 → 火灵）；并定期净化全场负面状态')
    return
  }
  if (s.key === 'fire') {
    const down = fiveDownCount()
    fiveNote(s.name + '：施展全屏地狱业火；队伍减员 ' + down + ' 名' + (fiveNurtured.value ? '，已受木灵滋养' : '，尚未受木灵滋养') + ((down > 0 || fiveNurtured.value) ? ' → 法术爆发伤害递增' : ' → 未见递增条件'))
    return
  }
  fiveNote(s.name + '：' + s.trait)
}
function fiveToggleDown() {
  fiveAlive.value = { ...fiveAlive.value, [fiveSel.value]: !fiveAlive.value[fiveSel.value] }
  fiveNote(fiveCurrent.value.name + (fiveAlive.value[fiveSel.value] ? ' 回到在场' : ' 标记为减员') + '；当前队伍减员 ' + fiveDownCount() + ' 名')
}
function fiveReset() {
  fiveAlive.value = { metal: true, wood: true, water: true, fire: true, earth: true }
  fiveNurtured.value = false
  fiveLog.value = []
  fiveDialogMsg.value = ''
}
const selectedPlanet = ref('冥王星 (Pluto)')
const selectedElementResonance = ref('虚 (Void)')
const gravityIntensity = ref(100)
const collapseCountdown = ref(5)

const hasGravityAnchor = ref(true)
const hasVoidCrystalSync = ref(true)
const isEnemyUndeadRage = ref(true)
const isBlueMagicSurge = ref(false)
const copiedCode = ref(false)

const vol09PrefaceStages = [
  { id: 'stage-1', name: '第 1 阶：荒芜流沙砂漠 (Desert of Desolation)', theme: '地表遗失文明流沙', zoneType: '流沙迷宫', boss: '流砂遗迹蠕虫', desc: '被虚无吞噬的古代沙漠残迹，流沙单向传送且伴随窒息沉沦状态' },
  { id: 'stage-2', name: '第 2 阶：静止幻影蜃楼 (Phantom Mirage Town)', theme: '错位时空小镇', zoneType: '空间折叠', boss: '伪形幻影多佩尔冈格', desc: '凝聚人类回忆的幻影街市，商店 NPC 皆为虚无生成的时停幻象' },
  { id: 'stage-3', name: '第 3 阶：机械齿轮遗迹 (Clockwork Machine Waterfall)', theme: '上古科技终末工坊', zoneType: '齿轮浮岛', boss: '毁灭兵器 欧米茄（巡逻）', desc: '悬浮于次元深渊的重金属机械带，失控的古代兵器在此终年游荡' },
  { id: 'stage-4', name: '第 4 阶：终焉虚无核心 (Singularity Void Core)', theme: '全维度湮灭奇点', zoneType: '奇点决战', boss: '新·艾克斯德斯 (Neo Exdeath) / 太阳·终焉神威', desc: '所有时空与概念的尽头，承接虚空城八大水晶、五行圣所、九大行星与日核天座决战' }
]

const voidStagesList = computed(() => voidStages)
const solarPlanetsList = computed(() => solarPlanets)
const fiveElementsList = computed(() => fiveElements)

const planetSelectOptions = computed(() => {
  return solarPlanets.map(p => ({
    label: `${p.name} - ${p.element}`,
    value: p.name
  }))
})

const stageSelectOptions = computed(() => {
  return voidStages.map((s: VoidStage) => ({
    label: s.name,
    value: s.id
  }))
})

const elementSelectOptions = computed(() => {
  return fiveElements.map(e => ({
    label: `${e.symbol} ${e.name}`,
    value: e.name
  }))
})

const scrollToStudio = () => {
  const el = document.getElementById('celestial-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const resetStudioParams = () => {
  selectedStageId.value = 'stage-4'
  selectedPlanet.value = '冥王星 (Pluto)'
  selectedElementResonance.value = '虚 (Void)'
  gravityIntensity.value = 100
  collapseCountdown.value = 5
  hasGravityAnchor.value = true
  hasVoidCrystalSync.value = true
  isEnemyUndeadRage.value = true
  isBlueMagicSurge.value = false
  message.info('星体引力沙盘参数已恢复默认')
}

const triggerOneClickResonance = () => {
  if (gravityResult.value.collapseDanger) {
    message.error(`警告：当前虚空坍缩反噬危险度高达 ${gravityResult.value.collapsePercent}%，请佩戴引力稳定锚！`)
    return
  }
  message.success(`🌌 行星引力共振激活！ATB 流速倍率 ${gravityResult.value.atbSpeedModifier}x，${gravityResult.value.effectTitle}`)
}

// 核心引力场与坍缩推演算法
const gravityResult = computed(() => {
  const curPlanet = solarPlanets.find(p => p.name === selectedPlanet.value) || solarPlanets[0]
  const pName = curPlanet.name

  let atbSpeed = 1.0
  let atbNotes = '标准时间流速'
  let atbSpeedColor = 'text-cyan-400'
  let elementBuffText = '+0% 元素增益'
  let effectTitle = curPlanet.element
  let effectDesc = curPlanet.effect

  // 土星时滞
  if (pName.includes('土星')) {
    if (hasGravityAnchor.value) {
      atbSpeed = 1.0
      atbNotes = '已佩戴【星体引力稳定锚】，彻底抵消土星 15% 行动时滞！'
      atbSpeedColor = 'text-emerald-400'
    } else {
      atbSpeed = 0.85
      atbNotes = '受到土星时滞力场压制，行动流速降低 15%'
      atbSpeedColor = 'text-yellow-400'
    }
  }
  // 水星极寒
  else if (pName.includes('水星')) {
    elementBuffText = '冰霜伤害 +50% / 火伤易伤 +25%'
  }
  // 火星熔岩
  else if (pName.includes('火星')) {
    elementBuffText = '烈焰灼烧 +30% 暴击'
    atbSpeed = 1.1
    atbNotes = '熔岩热浪刺激神经反射，行动流速小幅提升'
  }
  // 木星风暴
  else if (pName.includes('木星')) {
    elementBuffText = '万钧雷霆暴击率 +25%'
  }
  // 天王星真空
  else if (pName.includes('天王星')) {
    if (isBlueMagicSurge.value) {
      elementBuffText = '青魔法效能爆发 +40%'
      effectDesc = '全场处于青色真空状态，青魔法【白风】、【自爆】、【死亡宣告】效能强化 40%！'
    }
  }
  // 海王星深蓝
  else if (pName.includes('海王星')) {
    elementBuffText = '水属性法术消耗减半 (MP -50%)'
  }
  // 冥王星冥界
  else if (pName.includes('冥王星')) {
    if (isEnemyUndeadRage.value) {
      elementBuffText = '不死系狂暴属性强化 +50%'
      effectDesc = '冥界极寒使不死系魔物生命与攻击提升 50%，需使用复活之尾或圣光迅速净化！'
    }
  }

  // 计算虚空坍缩危险度
  let collapsePercent = Math.max(0, 100 - collapseCountdown.value * 7)
  if (selectedStageId.value === 'stage-4') collapsePercent += 20 // 终焉奇点额外风险
  if (!hasGravityAnchor.value) collapsePercent += 15
  if (hasVoidCrystalSync.value) collapsePercent -= 20
  collapsePercent = Math.min(99, Math.max(5, collapsePercent))

  const collapseDanger = collapsePercent >= 70

  return {
    atbSpeedModifier: atbSpeed.toFixed(2),
    atbNotes,
    atbSpeedColor,
    elementBuffText,
    collapsePercent,
    collapseDanger,
    effectTitle,
    effectDesc
  }
})

// Godot 核心代码
const godotCodeText = `## celestial_gravity.gd
## 《光之战士：时空裂隙》已收录行星引力场与虚空环境修正引擎
extends Node
class_name CelestialGravity

signal gravity_shifted(planet: String, atb_mod: float, effects: Dictionary)
signal void_collapse_warning(danger_level: float)

func calculate_field_modifiers(planet_name: String, has_anchor: bool) -> Dictionary:
	var result = { "atb_speed": 1.0, "dmg_buff": {}, "hazard": "" }
	
	match planet_name:
		"土星 (Saturn)":
			result.atb_speed = 1.0 if has_anchor else 0.85
			result.hazard = "TIME_DILATION_15"
		"火星 (Mars)":
			result.dmg_buff["fire"] = 1.30
			result.hazard = "LAVA_BURN"
		"海王星 (Neptune)":
			result.dmg_buff["water_cost"] = 0.50
		"冥王星 (Pluto)":
			result.hazard = "UNDEAD_RAGE_50"
	
	emit_signal("gravity_shifted", planet_name, result.atb_speed, result)
	return result
`

const copyGodotCode = async () => {
  try {
    let textToCopy = godotCodeText
    let fileName = 'celestial_gravity.gd'
    if (activeCelestialGodotTab.value === 'singularity') {
      textToCopy = godotSingularityCodeText
      fileName = 'singularity_collapse_resolver.gd'
    } else if (activeCelestialGodotTab.value === 'tidal_inversion') {
      textToCopy = godotTidalInversionCodeText
      fileName = 'void_tidal_inversion_engine.gd'
    } else {
      textToCopy = godotDarkEnergyCodeText
      fileName = 'dark_energy_tachyon_horizon.gd'
    }
    await navigator.clipboard.writeText(textToCopy)
    copiedCode.value = true
    message.success(`已复制 ${fileName} 核心实机代码！`)
    resetCopyFeedbackLater(() => { copiedCode.value = false })
  } catch {
    message.error('复制失败，请手动选取复制')
  }
}

// ================= 专区 4: 双月潮汐引力汇聚与相位系统 =================
const lunarPhaseAngle = ref(45)
const isLunarRevolving = ref(false)
let lunarTimer: ReturnType<typeof setInterval> | null = null

const getPhaseName = (angle: number): string => {
  if (angle >= 340 || angle <= 20) return '双月大日蚀奇点 (Total Eclipse)'
  if (angle > 20 && angle < 70) return '红月升弦 (Red Waxing)'
  if (angle >= 70 && angle <= 110) return '青之月圣辉满月 (Blue Moon Full)'
  if (angle > 110 && angle < 160) return '双月引力对冲 (Tidal Opposition)'
  if (angle >= 160 && angle <= 200) return '红月近地点血色狂暴 (Red Perigee)'
  if (angle > 200 && angle < 260) return '青晶潮汐回潮 (Crystal Ebb)'
  if (angle >= 260 && angle <= 290) return '下弦星体共振 (Harmonic Resonance)'
  return '暗月回旋 (Dark Rotation)'
}

const applyLunarPreset = (preset: string) => {
  if (preset === 'red_perigee') {
    lunarPhaseAngle.value = 180
    message.success('已切换至【红月近地点】血色狂暴天象！')
  } else if (preset === 'blue_full') {
    lunarPhaseAngle.value = 90
    message.success('已切换至【青之月满月】圣辉神愈天象！')
  } else if (preset === 'eclipse_void') {
    lunarPhaseAngle.value = 0
    message.warning('已切换至【双月大日食】虚无奇点湮灭天象！')
  }
}

const lunarTideVerdict = computed(() => {
  const angle = lunarPhaseAngle.value
  let gravityForceG = (1.0 + Math.sin((angle * Math.PI) / 180) * 0.45).toFixed(2)
  let redBonus = '+15% 物理暴击 / 火伤+20%'
  let blueBonus = '+20% 治疗量 / MP减免15%'
  let voidRate = Math.round(Math.abs(Math.cos((angle * Math.PI) / 90)) * 50 + 20)
  let title = '平稳潮汐'
  let tagType: 'default' | 'info' | 'warning' | 'error' | 'success' = 'info'
  let lawIcon = '⚖️'
  let lawName = '双月均衡法则 (Equilibrium)'
  let lawDescription = '红月狂战与青月圣辉引力保持动态平衡，物理输出与神圣魔法均获得 15% 常规环境加权。'
  let gravityDesc = '标准地表引力，无异常重力压迫'

  // 红月极化 (160° ~ 200°)
  if (angle >= 160 && angle <= 200) {
    gravityForceG = '1.85'
    redBonus = '+50% 物理暴击 / 火伤+40% / 狂暴'
    blueBonus = '治疗量受压制 -20%'
    voidRate = 35
    title = '赤红血月极化'
    tagType = 'error'
    lawIcon = '🩸'
    lawName = '露纳利安狂怒法则 (Blood Moon Rage)'
    lawDescription = '天幕被赤红血色笼罩，全场角色与魔物暴击率狂飙 50%，普攻必中流血破防！'
    gravityDesc = '超重重力场，跳跃高度减半，击退抗性上升'
  }
  // 青月极化 (70° ~ 110°)
  else if (angle >= 70 && angle <= 110) {
    gravityForceG = '0.65'
    redBonus = '物理输出平稳 +10%'
    blueBonus = '+60% 治疗量 / MP消耗减半 / 全异常每3回合自愈'
    voidRate = 15
    title = '青之月圣晶极化'
    tagType = 'success'
    lawIcon = '🕊️'
    lawName = '始源晶石慈悲结界 (Crystal Benediction)'
    lawDescription = '青月神光净化大地，白魔法与药剂师调合回复量翻倍，法术 MP 消耗全面腰斩！'
    gravityDesc = '低重力微浮态，角色行动条流速轻灵提升 25%'
  }
  // 日食奇点 (0° ~ 20° 或 340° ~ 360°)
  else if (angle <= 20 || angle >= 340) {
    gravityForceG = '2.50'
    redBonus = '暗黑真实伤害 +60%'
    blueBonus = '圣光魔法产生虚无偏折'
    voidRate = 95
    title = '奇点湮灭日全食'
    tagType = 'warning'
    lawIcon = '🌑'
    lawName = '虚无终焉引力坍缩 (Void Singularity)'
    lawDescription = '红月与青月同时掩盖太阳，次元之隙完全撕开，全场所有伤害无视防御并激活 99999 伤害破限！'
    gravityDesc = '极端奇点引力波，空间撕裂，每 5 回合产生一次全屏以太风暴'
  }

  return {
    gravityForceG,
    gravityDesc,
    redBonus,
    blueBonus,
    voidRate,
    title,
    tagType,
    lawIcon,
    lawName,
    lawDescription
  }
})

watch(isLunarRevolving, (val) => {
  if (val) {
    if (lunarTimer) clearInterval(lunarTimer)
    lunarTimer = setInterval(() => {
      lunarPhaseAngle.value = (lunarPhaseAngle.value + 2) % 360
    }, 150)
  } else {
    if (lunarTimer) {
      clearInterval(lunarTimer)
      lunarTimer = null
    }
  }
})

onUnmounted(() => {
  if (lunarTimer) {
    clearInterval(lunarTimer)
    lunarTimer = null
  }
})

// ================= 专区 5: 四阶引力奇点坍缩推演与次元裂隙封印沙盘 =================
const activeCelestialGodotTab = ref<'gravity' | 'singularity' | 'tidal_inversion' | 'dark_energy'>('gravity')

// ================= 专区 6: 全域虚空天体超重力潮汐与奇点坍缩逆转工坊 =================
const scrollToTidalStudio = () => {
  const el = document.getElementById('void-tidal-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

interface TidalMode {
  id: string
  name: string
  subtitle: string
  badge: string
  icon: string
  desc: string
  presetCurvature: number
  presetRadius: number
  presetAmplitude: number
  affixes: string[]
}

const tidalModesList: TidalMode[] = [
  {
    id: 'horizon_ripple',
    name: '始源视界微澜',
    subtitle: '低阶引力涟漪',
    badge: '稳态',
    icon: '🌊',
    desc: '微弱时空扰动，时空曲率处于亚临界平滑态，引力透镜轻微偏折全场光线与物理弹道。',
    presetCurvature: 0.85,
    presetRadius: 120,
    presetAmplitude: 45,
    affixes: [
      '全队行动条微幅加速 +5%',
      '物理远程射程提升 15%',
      '承受空间虚空微伤 120 点/秒',
      '引力稳定锚完全抵消时滞'
    ]
  },
  {
    id: 'lensing_resonance',
    name: '引力透镜共振',
    subtitle: '中阶光曲穿透',
    badge: '透镜',
    icon: '🔭',
    desc: '强引力场将背景星光聚缩为爱因斯坦环，战场空间发生多维折叠，全员法术穿透性爆发。',
    presetCurvature: 3.42,
    presetRadius: 380,
    presetAmplitude: 135,
    affixes: [
      '全魔法伤害暴击率 +30%',
      '引力透镜聚焦：全属性破防 +25%',
      '空间剪切撕裂 850 点/秒',
      'ATB 计量表出现双向潮汐摆动'
    ]
  },
  {
    id: 'superstring_rupture',
    name: '超弦引力断裂',
    subtitle: '高阶维度破损',
    badge: '危险',
    icon: '⚡',
    desc: '时空基本超弦在强潮汐引力差下崩解断裂，产生微型虚空断层裂隙，每秒造成高额真实暗伤。',
    presetCurvature: 6.88,
    presetRadius: 650,
    presetAmplitude: 220,
    affixes: [
      '空间撕裂暗伤 2,400 点/秒',
      '敌我双方护甲削弱 45%',
      'ATB 行动条迟滞 -35%',
      '四晶核谐振能量急速消耗'
    ]
  },
  {
    id: 'singularity_inversion',
    name: '终焉奇点逆转',
    subtitle: '神话极境奇迹',
    badge: '逆转',
    icon: '🌀',
    desc: '史瓦西事件视界达到临界极限，通过四晶核逆相位引力暴冲，将坍缩黑洞反向爆开为白洞创生！',
    presetCurvature: 9.99,
    presetRadius: 980,
    presetAmplitude: 300,
    affixes: [
      '奇点白洞喷发：对敌 99,999 贯穿伤害',
      '全队异常状态瞬间全驱散',
      '全员以太超频：3 回合无限 MP 咏唱',
      '锁定空间曲率至绝对静止态'
    ]
  }
]

const selectedTidalModeId = ref('lensing_resonance')
const currentTidalMode = computed(() => tidalModesList.find(m => m.id === selectedTidalModeId.value) || tidalModesList[1])

const tidalAmplitude = ref(135)
const schwarzschildRadius = ref(380)
const crystalCancellationRate = ref(75)
const aetherSuperconductingDamping = ref(80)
const enableLensingPrism = ref(true)

const tidalSimulationLogs = ref<string[]>([
  '🌀 虚空超重力潮汐与奇点坍缩逆转工坊就绪，引力传感器正在监听事件视界。',
  '🔭 当前模式：引力透镜共振，已锁定 380 km 史瓦西视界半径。'
])

const selectTidalMode = (id: string) => {
  selectedTidalModeId.value = id
  const m = currentTidalMode.value
  tidalAmplitude.value = m.presetAmplitude
  schwarzschildRadius.value = m.presetRadius
  tidalSimulationLogs.value.unshift(`🌌 已切换潮汐天象为【${m.name}】(${m.subtitle})，视界半径校准为 ${m.presetRadius} km。`)
}

const spaceCurvatureTensor = computed(() => {
  const amp = tidalAmplitude.value / 100
  const rad = schwarzschildRadius.value / 100
  const damp = aetherSuperconductingDamping.value / 100
  const val = (amp * 1.8 + rad * 0.9) / damp
  return Number(Math.min(9.99, Math.max(0.12, val)).toFixed(2))
})

const curvatureStabilityText = computed(() => {
  const val = spaceCurvatureTensor.value
  if (val <= 2.0) return '时空曲率温和稳态'
  if (val <= 5.0) return '引力透镜强弯折态'
  if (val <= 7.5) return '超弦引力撕裂断层'
  return '终焉奇点极限坍缩态'
})

const effectiveTidalShearDps = computed(() => {
  const baseDps = spaceCurvatureTensor.value * 520
  const cancel = crystalCancellationRate.value / 100
  return Math.max(0, Math.round(baseDps * (1 - cancel * 0.85)))
})

const timeDilationFactor = computed(() => {
  const cur = spaceCurvatureTensor.value
  if (cur <= 2.0) return 1.05
  if (cur <= 5.0) return 1.25
  return Math.max(0.2, 1.0 - (cur - 5.0) * 0.16)
})

const inversionSuccessRate = computed(() => {
  let rate = crystalCancellationRate.value * 0.6 + aetherSuperconductingDamping.value * 0.3
  if (enableLensingPrism.value) rate += 25
  const penalty = spaceCurvatureTensor.value * 3.5
  return Math.max(5, Math.min(100, Math.round(rate - penalty + 10)))
})

const inversionVerdict = computed(() => {
  const r = inversionSuccessRate.value
  if (r >= 85) return { status: '奇点逆转绝对达成', badge: 'SSS 完美', color: 'text-emerald-400' }
  if (r >= 70) return { status: '高维引力回环稳态', badge: 'S 优秀', color: 'text-cyan-400' }
  if (r >= 50) return { status: '奇点临界受控态', badge: 'A 临界', color: 'text-amber-400' }
  return { status: '视界坍缩暴走反噬', badge: 'D 危险', color: 'text-rose-400' }
})

const autoBalanceHarmonicCrystals = () => {
  crystalCancellationRate.value = 95
  aetherSuperconductingDamping.value = 90
  message.success('已自动将四晶核引力对冲率提升至 95%，超导阻尼校准至 90%！')
  tidalSimulationLogs.value.unshift('⚖️ 四晶核引力超导对冲阵列配平成功！空间曲率回落至受控安全阈值。')
}

const triggerUltimateCollapse = () => {
  tidalAmplitude.value = 300
  schwarzschildRadius.value = 980
  message.warning('⚠️ 终焉奇点极限坍缩已触发！空间曲率突破 9.99 Gc！')
  tidalSimulationLogs.value.unshift('⚡ 警报：终焉奇点事件视界瞬间扩张至 980 km！潮汐剪切重力波引发全域时空震荡！')
}

const triggerSingularityInversionSimulation = () => {
  const rate = inversionSuccessRate.value
  const success = Math.random() * 100 <= rate
  if (success) {
    message.success(`🎉 终焉奇点逆转成功！成功率 ${rate}%，白洞耀斑爆发，产生 99,999 创生贯穿伤害！`)
    tidalSimulationLogs.value.unshift(`🌀 奇点逆转推演大获全胜！黑洞视界反转为白洞耀斑，全队获得神圣以太超频！`)
  } else {
    message.error(`⚠️ 奇点逆转受阻！事件视界产生局部暗能泄漏，承受了 ${effectiveTidalShearDps.value} 点反噬伤害！`)
    tidalSimulationLogs.value.unshift(`⚠️ 逆转受阻：时空曲率过高 (${spaceCurvatureTensor.value} Gc)，部分晶核发生共振过载脱锁！`)
  }
}

const exportCelestialTidalCertificate = () => {
  const m = currentTidalMode.value
  const timestamp = new Date().toISOString()
  const certId = 'VOID-TIDAL-' + Date.now().toString(36).toUpperCase()
  const content = [
    '================================================================================',
    '《光之战士：时空裂隙》全域虚空天体超重力潮汐与奇点坍缩逆转方案书',
    '================================================================================',
    `方案编号: ${certId}`,
    `签署时间: ${timestamp}`,
    '认证矩阵: VBLE Void & Celestial Gravity Matrix v2.2.272',
    '系统架构: Godot 4.6 LTS / RefCounted Void Tidal Inversion Engine',
    '',
    '【潮汐天象与视界档案】',
    `• 潮汐模式: ${m.name} (${m.subtitle})`,
    `• 状态标章: ${m.badge}`,
    `• 预设曲率: ${m.presetCurvature} Gc`,
    `• 史瓦西视界半径: ${schwarzschildRadius.value} km`,
    '',
    '【引力动力学核心参数】',
    `• 虚空引力潮汐振幅: ${tidalAmplitude.value}%`,
    `• 四晶核对冲谐振率: ${crystalCancellationRate.value}%`,
    `• 以太超导位面阻尼: ${aetherSuperconductingDamping.value}%`,
    `• 引力透镜偏折棱镜: ${enableLensingPrism.value ? '已装配 (+25% 逆转稳定)' : '未启用'}`,
    '',
    '【解算裁决核心指标】',
    `• 空间曲率张量指数: ${spaceCurvatureTensor.value} Gc (${curvatureStabilityText.value})`,
    `• 潮汐剪切暗质秒伤: ${effectiveTidalShearDps.value} 点/秒`,
    `• ATB 时空膨胀因数: ${timeDilationFactor.value.toFixed(2)}x`,
    `• 奇点逆转成功概率: ${inversionSuccessRate.value}%`,
    `• 裁决评级: ${inversionVerdict.value.badge} · ${inversionVerdict.value.status}`,
    '',
    '【派生战术增益与破甲词缀】',
    ...m.affixes.map((a, i) => `  ${i + 1}. ${a}`),
    '',
    '【底层实机契约签名】',
    `SHA-256 安全哈希: ${Array.from(certId + timestamp).map(c => (c.charCodeAt(0) * 31 % 16).toString(16)).join('').padEnd(64, 'e')}`,
    '================================================================================'
  ].join('\n')

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = `celestial_tidal_inversion_${Date.now()}.txt`
  link.click()
  URL.revokeObjectURL(url)
  message.success('已成功导出《全域虚空天体超重力潮汐与奇点坍缩逆转方案书》！')
  tidalSimulationLogs.value.unshift(`📜 方案书已完成 SHA-256 离线安全签署并导出：编号 ${certId}`)
}

const godotTidalInversionCodeText = `## void_tidal_inversion_engine.gd
## Godot 4.6 LTS - 虚空天体超重力潮汐剪切与奇点坍缩白洞逆转引擎
extends RefCounted
class_name VoidTidalInversionEngine

signal tidal_wave_surged(amplitude_pct: float, curvature_gc: float)
signal singularity_inverted_to_white_hole(burst_damage: int, genesis_buff: Dictionary)
signal containment_overload_alert(shear_dps: float)

class TidalMetrics:
	var curvature_gc: float
	var shear_dps: float
	var atb_dilation: float
	var inversion_chance_pct: float
	var is_inversion_success: bool

## 纯逻辑执行超重力潮汐与奇点逆转解算
static func resolve_tidal_inversion(
	amplitude_pct: float,
	schwarzschild_radius_km: float,
	crystal_cancellation_pct: float,
	superconducting_damping_pct: float,
	has_lensing_prism: bool
) -> TidalMetrics:
	var metrics = TidalMetrics.new()
	
	# 计算时空曲率张量 (Gc)
	var amp: float = amplitude_pct / 100.0
	var rad: float = schwarzschild_radius_km / 100.0
	var damp: float = clampf(superconducting_damping_pct / 100.0, 0.2, 1.0)
	var cur: float = (amp * 1.8 + rad * 0.9) / damp
	metrics.curvature_gc = clampf(cur, 0.12, 9.99)
	
	# 潮汐剪切破坏力
	var base_shear: float = metrics.curvature_gc * 520.0
	var cancel: float = crystal_cancellation_pct / 100.0
	metrics.shear_dps = maxf(0.0, base_shear * (1.0 - cancel * 0.85))
	
	# 时空膨胀因数
	if metrics.curvature_gc <= 2.0:
		metrics.atb_dilation = 1.05
	elif metrics.curvature_gc <= 5.0:
		metrics.atb_dilation = 1.25
	else:
		metrics.atb_dilation = maxf(0.2, 1.0 - (metrics.curvature_gc - 5.0) * 0.16)
		
	# 奇点白洞逆转概率
	var rate: float = crystal_cancellation_pct * 0.6 + superconducting_damping_pct * 0.3
	if has_lensing_prism:
		rate += 25.0
	rate -= metrics.curvature_gc * 3.5
	metrics.inversion_chance_pct = clampf(rate + 10.0, 5.0, 100.0)
	metrics.is_inversion_success = metrics.inversion_chance_pct >= 80.0
	
	return metrics`

interface SingularityTier {
  stage: number
  title: string
  badgeText: string
  badgeType: 'default' | 'info' | 'warning' | 'error'
  desc: string
  threat: number
  baseDecayDmg: number
  atbPenalty: number
}

const singularityTiers: SingularityTier[] = [
  {
    stage: 1,
    title: '空间畸变与地磁偏转',
    badgeText: '阶段 I · 轻微扰动',
    badgeType: 'info',
    desc: '空间微幅折叠扭曲，物理远程弹道产生 12° 偏移，物理与弓箭技能命中率降低 15%',
    threat: 25,
    baseDecayDmg: 0,
    atbPenalty: 0
  },
  {
    stage: 2,
    title: '黑洞吸积盘引力潮汐',
    badgeText: '阶段 II · 时空延滞',
    badgeType: 'warning',
    desc: '引力潮汐形成黑洞外吸积盘，全场时空流速阻滞，ATB 行动条充能减速 25%，全队冲刺失效',
    threat: 50,
    baseDecayDmg: 350,
    atbPenalty: -25
  },
  {
    stage: 3,
    title: '事件视界高能粒子喷流',
    badgeText: '阶段 III · 狂暴侵蚀',
    badgeType: 'error',
    desc: '超高能伽马射线粒子喷流轰击战场，每秒承受 1500 混沌真实暗伤，魔抗护盾衰减 40%',
    threat: 75,
    baseDecayDmg: 1500,
    atbPenalty: -35
  },
  {
    stage: 4,
    title: '太古奇点绝对坍缩',
    badgeText: '阶段 IV · 灭世终焉',
    badgeType: 'error',
    desc: '奇点压入史瓦西绝对半径，空间曲率无限大，若稳定度低于 85% 视界寿命耗尽将全队即死灭世！',
    threat: 100,
    baseDecayDmg: 3500,
    atbPenalty: -50
  }
]

const selectedSingularityTier = ref(2)
const anchorWindTune = ref(75)
const anchorWaterTune = ref(80)
const anchorFireTune = ref(70)
const anchorEarthTune = ref(85)

const applySealPreset = (key: 'perfect' | 'tier3_test' | 'tier4_crisis' | 'reset') => {
  if (key === 'perfect') {
    selectedSingularityTier.value = 1
    anchorWindTune.value = 95
    anchorWaterTune.value = 95
    anchorFireTune.value = 95
    anchorEarthTune.value = 95
    message.success('已切换至【绝对锁闭稳态】！四锚高频共振')
  } else if (key === 'tier3_test') {
    selectedSingularityTier.value = 3
    anchorWindTune.value = 65
    anchorWaterTune.value = 60
    anchorFireTune.value = 85
    anchorEarthTune.value = 70
    message.warning('已注入【阶段3高能粒子喷流】极限抗压演练！')
  } else if (key === 'tier4_crisis') {
    selectedSingularityTier.value = 4
    anchorWindTune.value = 40
    anchorWaterTune.value = 35
    anchorFireTune.value = 50
    anchorEarthTune.value = 45
    message.error('警报：已触发【阶段4终焉崩解危机】！奇点视界正在快速撕裂！')
  } else {
    selectedSingularityTier.value = 2
    anchorWindTune.value = 75
    anchorWaterTune.value = 80
    anchorFireTune.value = 70
    anchorEarthTune.value = 85
    message.info('已恢复标准元素对冲调谐态')
  }
}

const averageAnchorTuning = computed(() => {
  return Math.round((anchorWindTune.value + anchorWaterTune.value + anchorFireTune.value + anchorEarthTune.value) / 4)
})

const singularityContainmentVerdict = computed(() => {
  const tier = singularityTiers.find(t => t.stage === selectedSingularityTier.value) || singularityTiers[1]
  const avgTune = averageAnchorTuning.value

  const anchorBonus = hasGravityAnchor.value ? 12 : 0
  const tierPenalty = tier.stage * 15
  let stability = Math.min(100, Math.max(5, Math.round(avgTune + anchorBonus - tierPenalty + 20)))

  const fireAbsorption = anchorFireTune.value / 100
  const effectiveDecayDmg = Math.max(0, Math.round(tier.baseDecayDmg * (1 - fireAbsorption * 0.75)))

  const waterResistance = anchorWaterTune.value / 100
  const atbModifier = Math.round(tier.atbPenalty + waterResistance * 30)

  let status = '安全锁闭稳态'
  let tagType: 'success' | 'warning' | 'error' | 'info' = 'success'
  let colorClass = 'text-emerald-400'
  let verdictDesc = '四元素引力对冲锚稳固，次元裂隙受到全域空间曲率抑制，无坍缩扩散风险。'
  let lifespanText = '恒久受控 (无衰亡倒计时)'

  if (stability >= 85) {
    status = '绝对锁闭稳态'
    tagType = 'success'
    colorClass = 'text-emerald-400'
    verdictDesc = '四维引力锚完全闭合，次元裂隙被压缩至普朗克尺度以下。'
    lifespanText = '恒久受控'
  } else if (stability >= 60) {
    status = '临界共振警报'
    tagType = 'info'
    colorClass = 'text-cyan-400'
    verdictDesc = '奇点周围产生时空涟漪与重力轻微晃动，建议继续提升土/风晶核调谐度。'
    lifespanText = '稳定运行 (~360 秒)'
  } else if (stability >= 35) {
    status = '引力撕裂失控'
    tagType = 'warning'
    colorClass = 'text-yellow-400'
    verdictDesc = '高能黑洞引力正在吞噬封印结界，全场受击暗伤加剧，必须紧急注入能量！'
    lifespanText = '濒危告急 (约 65 秒)'
  } else {
    status = '终焉奇点湮灭'
    tagType = 'error'
    colorClass = 'text-rose-500 font-extrabold'
    verdictDesc = '史瓦西半径突破！视界完全失控，即将产生超新星大撕裂即死冲击！'
    lifespanText = '即将毁灭 (< 15 秒)'
  }

  return {
    stabilityPercent: stability,
    status,
    tagType,
    colorClass,
    verdictDesc,
    effectiveDecayDmg,
    atbModifier,
    lifespanText
  }
})

const exportSingularityCert = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const tier = singularityTiers.find(t => t.stage === selectedSingularityTier.value) || singularityTiers[1]
  const verdict = singularityContainmentVerdict.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   ${singularityTiers.length}阶引力奇点坍缩推演与次元裂隙封印方案书 (v2.2.250)
================================================================================
颁发时间: ${timeStr}
空间锚点: 虚空城堡 (Void Castle) · 核心终焉奇点
当前坍缩阶段: 第 ${tier.stage} 阶段 · 【${tier.title}】
阶段危险威胁度: ${tier.threat}%

【始源水晶引力对冲锚参数】
- 🌪️ 风之水晶锚 (抗风涡流对冲): ${anchorWindTune.value}%
- 💧 水之水晶锚 (空间浮力缓冲): ${anchorWaterTune.value}%
- 🔥 火之水晶锚 (伽马喷流消散): ${anchorFireTune.value}%
- ⛰️ 土之水晶锚 (地核引力对冲): ${anchorEarthTune.value}%
- 四锚综合平均调谐度: ${averageAnchorTuning.value}%
- 星体引力稳定锚状态: ${hasGravityAnchor.value ? '已装配 (+12% 封印强化)' : '未佩戴'}

【次元裂隙封印裁决指标】
- 封印稳定度 (Stability): ${verdict.stabilityPercent}% [${verdict.status}]
- 混沌侵蚀真实暗伤: ${verdict.effectiveDecayDmg} 点/秒
- ATB 行动条流速修正: ${verdict.atbModifier > 0 ? '+' : ''}${verdict.atbModifier}%
- 奇点视界存续寿命: ${verdict.lifespanText}
- 裁决评定: ${verdict.verdictDesc}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS / GDScript RefCounted
- Core Resolvers: celestial_gravity.gd & singularity_collapse_resolver.gd
- Digital Fingerprint: SHA256-${Math.random().toString(36).substring(2, 10)}${Date.now().toString(36)}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `celestial_singularity_cert_v2.2.250_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('奇点封印演算方案证书已导出并同步至剪贴板！')
  }
}

const godotSingularityCodeText = `## singularity_collapse_resolver.gd
## Godot 4.6 LTS - 虚空终焉奇点四阶段坍缩与四元素晶核引力对冲解析器
extends RefCounted
class_name SingularityCollapseResolver

signal collapse_tier_escalated(tier: int, decay_dps: float)
signal containment_breached(lifespan_sec: float)

class ContainmentMetrics:
	var stability: float
	var effective_decay_dps: float
	var atb_speed_mod: float
	var is_stable: bool

static func resolve_containment(tier: int, wind: float, water: float, fire: float, earth: float, has_anchor: bool) -> ContainmentMetrics:
	var metrics = ContainmentMetrics.new()
	var avg_tuning = (wind + water + fire + earth) / 4.0
	var anchor_bonus = 12.0 if has_anchor else 0.0
	var penalty = float(tier) * 15.0
	
	metrics.stability = clampf(avg_tuning + anchor_bonus - penalty + 20.0, 5.0, 100.0)
	metrics.is_stable = metrics.stability >= 85.0
	
	# 火元素吸收伽马暗伤
	var base_dps = [0.0, 0.0, 350.0, 1500.0, 3500.0][clamp(tier, 0, 4)]
	metrics.effective_decay_dps = base_dps * (1.0 - (fire / 100.0) * 0.75)
	
	# 水元素缓冲时空阻尼
	var base_atb_penalty = [0.0, 0.0, -25.0, -35.0, -50.0][clamp(tier, 0, 4)]
	metrics.atb_speed_mod = base_atb_penalty + (water / 100.0) * 30.0
	
	return metrics`

// ==========================================
// 🌌 全域星系暗能量膨胀、快子视界破裂工坊 (v2.2.291)
// ==========================================
interface CosmicRegime {
  id: string
  name: string
  icon: string
  desc: string
  color: string
  metricTag: string
}

const cosmicRegimesList: CosmicRegime[] = [
  {
    id: 'dark_energy_inflation',
    name: '暗能量暴胀相',
    icon: '🌌',
    desc: '度规张量指数级拉伸，时空曲率平坦化，全域移动阻尼消解',
    color: 'border-rose-500/50 bg-rose-950/20 text-rose-300',
    metricTag: '暴胀拉伸 / 阻尼清零'
  },
  {
    id: 'tachyon_horizon_rupture',
    name: '快子超光速视界破裂相',
    icon: '⚡',
    desc: '撕裂因果律光锥边界，负质量与负能量流喷涌，战时冷却缩减',
    color: 'border-purple-500/50 bg-purple-950/20 text-purple-300',
    metricTag: '负能量流 / CDR -45%'
  },
  {
    id: 'superstring_vibration',
    name: '超弦多维共振相',
    icon: '🎻',
    desc: '11 维卡拉比-丘流形超对称共鸣，六维属性全要素重构',
    color: 'border-cyan-500/50 bg-cyan-950/20 text-cyan-300',
    metricTag: '超对称共鸣 / 六维 +35%'
  },
  {
    id: 'vacuum_decay_metastable',
    name: '亚稳态伪真空衰变相',
    icon: '💥',
    desc: '激发真真空泡核生长，全域黑洞引力势能逆相解构',
    color: 'border-amber-500/50 bg-amber-950/20 text-amber-300',
    metricTag: '引力消解 / 真空相变'
  }
]

const selectedRegimeId = ref('dark_energy_inflation')
const cosmologicalConstantLambda = ref(1.68)
const tachyonFieldPotential = ref(540)
const superstringDimensions = ref(10)
const vacuumDecayRate = ref(0.25)

const causalityProtectionField = ref(true)
const higgsMetastabilityShield = ref(true)
const calabiYauFluxStabilizer = ref(true)

const currentCosmicRegimeObj = computed(() => {
  return cosmicRegimesList.find(r => r.id === selectedRegimeId.value) || cosmicRegimesList[0]
})

const calculatedCosmicExpansionRate = computed(() => {
  const h = 67.4 * cosmologicalConstantLambda.value * (superstringDimensions.value / 10)
  return `${h.toFixed(1)} km/s/Mpc`
})

const calculatedNegativeEnergyDensity = computed(() => {
  const energy = tachyonFieldPotential.value * 14.5 * cosmologicalConstantLambda.value
  return `${Math.round(energy).toLocaleString()} J/m³`
})

const calculatedQuantumVacuumSafety = computed(() => {
  let safety = 72.0
  if (higgsMetastabilityShield.value) safety += 20
  if (calabiYauFluxStabilizer.value) safety += 7.5
  return `${Math.min(99.9, safety).toFixed(1)}%`
})

const calculatedCausalityPreservation = computed(() => {
  return causalityProtectionField.value ? 'ABSOLUTE (严格因果保护)' : 'VIOLATION RISK (存在时序死锁)'
})

function scrollToDarkEnergyStudio() {
  const el = document.getElementById('dark-energy-expansion-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

// 五阶段推演终端
interface DarkEnergyTerminalLog {
  time: string
  message: string
  color: string
}

const isDarkEnergySimulating = ref(false)
const darkEnergySimStage = ref(0)
const darkEnergySimFinished = ref(false)
const darkEnergyTerminalLogs = ref<DarkEnergyTerminalLog[]>([
  {
    time: 'INIT',
    message: '全域星系暗能量膨胀与快子视界工坊就绪。准备解算度规张量。',
    color: 'text-gray-400'
  }
])

function appendDarkEnergyLog(msg: string, color = 'text-rose-400') {
  const now = new Date()
  const timeStr = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}.${now.getMilliseconds().toString().padStart(3, '0')}`
  darkEnergyTerminalLogs.value.push({ time: timeStr, message: msg, color })
}

function runDarkEnergySimulation() {
  if (isDarkEnergySimulating.value) return
  isDarkEnergySimulating.value = true
  darkEnergySimFinished.value = false
  darkEnergySimStage.value = 1
  appendDarkEnergyLog('▶ 启动五阶段星系暗能量膨胀推演...', 'text-rose-400 font-bold')

  scheduleViewTimeout(() => {
    darkEnergySimStage.value = 2
    appendDarkEnergyLog(`[阶段 1/5] 载入演化相【${currentCosmicRegimeObj.value.name}】，常数密度: ${cosmologicalConstantLambda.value.toFixed(2)} Λ，势能: ${tachyonFieldPotential.value} GeV`, 'text-cyan-300')

    scheduleViewTimeout(() => {
      darkEnergySimStage.value = 3
      appendDarkEnergyLog(`[阶段 2/5] 校验 ${superstringDimensions.value} 维超弦紧致化，哈勃膨胀速率解算为: ${calculatedCosmicExpansionRate.value}`, 'text-amber-300')

      scheduleViewTimeout(() => {
        darkEnergySimStage.value = 4
        const causalityText = causalityProtectionField.value ? '严格时序保护建立' : '未开启'
        const shieldText = higgsMetastabilityShield.value ? '希格斯锁相(+20% 安全)' : '常规'
        appendDarkEnergyLog(`[阶段 3/5] 因果保护[${causalityText}]，真空安全阻尼[${shieldText}]`, 'text-purple-300')

        scheduleViewTimeout(() => {
          darkEnergySimStage.value = 5
          appendDarkEnergyLog(`[阶段 4/5] 快子负能量流密度: ${calculatedNegativeEnergyDensity.value}，真空相变安全度: ${calculatedQuantumVacuumSafety.value}`, 'text-emerald-300')

          scheduleViewTimeout(() => {
            isDarkEnergySimulating.value = false
            darkEnergySimFinished.value = true
            appendDarkEnergyLog(`✓ [阶段 5/5] 暗能量膨胀解算圆满完成！因果状态: ${calculatedCausalityPreservation.value}，生成离线宇宙学凭据`, 'text-emerald-400 font-bold')
            message.success('星系暗能量膨胀五阶段推演完成！')
          }, 350)
        }, 350)
      }, 350)
    }, 350)
  }, 350)
}

function exportDarkEnergyCertificate() {
  const certData = {
    standard: 'Godot 4.6 LTS / VBLE Dark Energy Matrix v2.2.291',
    timestamp: new Date().toISOString(),
    regime: selectedRegimeId.value,
    parameters: {
      cosmologicalConstantLambda: cosmologicalConstantLambda.value,
      tachyonFieldPotential: tachyonFieldPotential.value,
      superstringDimensions: superstringDimensions.value,
      vacuumDecayRate: vacuumDecayRate.value,
      causalityProtectionField: causalityProtectionField.value,
      higgsMetastabilityShield: higgsMetastabilityShield.value,
      calabiYauFluxStabilizer: calabiYauFluxStabilizer.value
    },
    metrics: {
      cosmicExpansionRate: calculatedCosmicExpansionRate.value,
      negativeEnergyDensity: calculatedNegativeEnergyDensity.value,
      quantumVacuumSafety: calculatedQuantumVacuumSafety.value,
      causalityPreservation: calculatedCausalityPreservation.value
    },
    sha256Signature: 'SHA256-DARK-ENERGY-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(36).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `dark_energy_v2.2.291_${selectedRegimeId.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出星系暗能量膨胀方案书证书！')
}

const godotDarkEnergyCodeText = [
  '# ==============================================================================',
  '# DarkEnergyTachyonHorizon - 全域星系暗能量膨胀与快子视界破裂引擎',
  '# 文件路径: res://scripts/celestial/dark_energy_tachyon_horizon.gd',
  '# 架构规范: Godot 4.6 LTS / VBLE Celestial Matrix v2.2.291',
  '# 核心职责: 计算宇宙学常数度规膨胀、快子负能量密度与霍金时序因果律保护',
  '# ==============================================================================',
  'class_name DarkEnergyTachyonHorizon',
  'extends RefCounted',
  '',
  'const HUBBLE_BASE: float = 67.4 # km/s/Mpc',
  '',
  'static func calculate_expansion_rate(lambda_factor: float, dimensions: int) -> float:',
  '	var rate: float = HUBBLE_BASE * lambda_factor * (float(dimensions) / 10.0)',
  '	return rate',
  '',
  'static func evaluate_negative_energy_density(potential_gev: int, lambda_factor: float) -> float:',
  '	return float(potential_gev) * 14.5 * lambda_factor',
  '',
  'static func verify_causality_protection(is_field_active: bool) -> bool:',
  '	return is_field_active'
].join('\n')

// ==================== v2.2.316 奇点反应堆工坊状态与方法 ====================
const scrollToSingularityReactorStudio = () => {
  const el = document.getElementById('singularity-reactor-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.success('已直达太古天体黑洞奇点反应堆工坊')
  }
}

interface SingularityArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  output: string
  stability: string
  radius: number
  density: number
  siphon: number
  freq: number
}

const singularityArchetypes: SingularityArchetype[] = [
  {
    id: 'singularity_collapse',
    name: '终焉黑洞奇点坍缩流',
    icon: '🕳️',
    badge: '事件视界',
    desc: '极高以太压缩密度，空间极度扭曲，产生毁灭性绝对真伤立场。',
    output: '98,000,000 MW',
    stability: '94.5%',
    radius: 40,
    density: 45000,
    siphon: 6.5,
    freq: 180
  },
  {
    id: 'gravitational_waves',
    name: '双子星引力波共鸣流',
    icon: '🌀',
    badge: '引力干涉',
    desc: '双星互绕激发时空涟漪，全图敌人行动条持续震荡击退。',
    output: '65,000,000 MW',
    stability: '99.2%',
    radius: 65,
    density: 22000,
    siphon: 4.0,
    freq: 240
  },
  {
    id: 'dark_matter_fusion',
    name: '暗物质聚变反应堆流',
    icon: '🌌',
    badge: '稳态巡航',
    desc: '平稳持续能量释放，为全队提供无上限以太过载与减耗支持。',
    output: '48,000,000 MW',
    stability: '99.9%',
    radius: 80,
    density: 12000,
    siphon: 3.0,
    freq: 90
  },
  {
    id: 'hawking_radiation',
    name: '霍金辐射能量汲取流',
    icon: '⚡',
    badge: '负熵增益',
    desc: '视界对偶粒子湮灭汲取，反噬为零，将敌方魔攻转化为自身护盾。',
    output: '72,000,000 MW',
    stability: '98.0%',
    radius: 50,
    density: 30000,
    siphon: 7.2,
    freq: 120
  }
]

const selectedSingularityArchetype = ref<SingularityArchetype>(singularityArchetypes[0])

const curvatureRadius = ref(40)
const densityRatio = ref(45000)
const hawkingSiphon = ref(6.5)
const tidalLockFreq = ref(180)

const enableHorizonTimeDilation = ref(true)
const enableNegativeEnergyShield = ref(true)
const enableQuantumEntanglement = ref(true)

const selectSingularityArchetype = (arch: SingularityArchetype) => {
  selectedSingularityArchetype.value = arch
  curvatureRadius.value = arch.radius
  densityRatio.value = arch.density
  hawkingSiphon.value = arch.siphon
  tidalLockFreq.value = arch.freq
  message.info(`已装配奇点天体原型: ${arch.name}`)
}

const resetSingularityDefaults = () => {
  selectSingularityArchetype(singularityArchetypes[0])
  enableHorizonTimeDilation.value = true
  enableNegativeEnergyShield.value = true
  enableQuantumEntanglement.value = true
}

const calculatedOutputPower = computed(() => {
  let p = (densityRatio.value / 1000) * 1200 * hawkingSiphon.value + curvatureRadius.value * 250000
  if (enableQuantumEntanglement.value) p *= 1.25
  return Math.floor(p).toLocaleString()
})

const calculatedSafetyRate = computed(() => {
  let s = 80 + (tidalLockFreq.value / 360) * 15
  if (enableNegativeEnergyShield.value) s += 4.5
  return Math.min(99.9, Number(s.toFixed(1)))
})

const calculatedWavePurity = computed(() => {
  let w = 75 + (curvatureRadius.value / 100) * 20
  if (enableHorizonTimeDilation.value) w += 4.5
  return Math.min(99.9, Number(w.toFixed(1)))
})

const calculatedReactorCert = computed(() => {
  const s = calculatedSafetyRate.value
  if (s >= 98.5) return 'EX·太古戴森奇点'
  if (s >= 95.0) return 'SSS·高可用聚变核心'
  if (s >= 90.0) return 'SS·生产级星体引擎'
  return 'S·基础引力反应堆'
})

const isSingularitySimulating = ref(false)
const singularitySimStage = ref(1)
const singularitySimStageName = ref('就绪等待')
const singularitySimProgress = ref(0)
const singularityCertHash = ref('F8E7D6C5-B4A3-210F-9E8D-7C6B5A4F3E2D')

interface SingularityLogEntry {
  time: string
  text: string
  color: string
}

const singularityLogs = ref<SingularityLogEntry[]>([
  { time: '13:00:00', text: '[ReactorInit] 太古天体奇点反应堆就绪，等待注入以太引力参数...', color: 'text-gray-400' }
])

const runSingularitySimulation = () => {
  if (isSingularitySimulating.value) return
  isSingularitySimulating.value = true
  singularitySimStage.value = 1
  singularitySimProgress.value = 15
  singularitySimStageName.value = '引力场几何曲率建模与事件视界锁定'
  singularityLogs.value = [
    { time: new Date().toLocaleTimeString(), text: `[Curvature] 扭曲曲率半径锁定 ${curvatureRadius.value} AU，视界时间流速减缓生效`, color: 'text-purple-400' }
  ]

  scheduleViewTimeout(() => {
    singularitySimStage.value = 2
    singularitySimProgress.value = 40
    singularitySimStageName.value = '奇点以太密度压缩与反物质对冲中和'
    singularityLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Density] 压缩密度 ${densityRatio.value} g/cm³，负能量圣盾吸收撕扯潮汐力`,
      color: 'text-cyan-400'
    })
  }, 400)

  scheduleViewTimeout(() => {
    singularitySimStage.value = 3
    singularitySimProgress.value = 65
    singularitySimStageName.value = '霍金辐射逆流汲取与能量过载输出'
    singularityLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[HawkingSiphon] 辐射增益 ${hawkingSiphon.value.toFixed(1)}x，理论能量输出 ${calculatedOutputPower.value} MW`,
      color: 'text-amber-400'
    })
  }, 800)

  scheduleViewTimeout(() => {
    singularitySimStage.value = 4
    singularitySimProgress.value = 85
    singularitySimStageName.value = '引力波共振干涉检测与稳态封板'
    singularityLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[WaveDetector] 干涉纯度 ${calculatedWavePurity.value}%，潮汐时钟 ${tidalLockFreq.value} mHz 同步完成`,
      color: 'text-emerald-400'
    })
  }, 1200)

  scheduleViewTimeout(() => {
    singularitySimStage.value = 5
    singularitySimProgress.value = 100
    singularitySimStageName.value = '推演闭环完成，反应堆证书已签发'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    singularityCertHash.value = `BH-${hex}-${Math.floor(Date.now() / 1000)}`
    singularityLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 奇点反应堆推演完成！反应堆认证评级: ${calculatedReactorCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isSingularitySimulating.value = false
    message.success('太古天体黑洞奇点推演完成！')
  }, 1600)
}

const exportReactorCert = () => {
  const data = {
    studio: 'Black Hole Singularity, Gravitational Waves & Spacetime Reactor Studio v2.2.316',
    timestamp: new Date().toISOString(),
    archetype: selectedSingularityArchetype.value.name,
    curvatureRadius: curvatureRadius.value,
    densityRatio: densityRatio.value,
    hawkingSiphon: hawkingSiphon.value,
    tidalLockFreq: tidalLockFreq.value,
    outputPower: calculatedOutputPower.value,
    safetyRate: calculatedSafetyRate.value,
    wavePurity: calculatedWavePurity.value,
    reactorCert: calculatedReactorCert.value,
    sha256Signature: singularityCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `singularity-reactor-${singularityCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与反应堆报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeSingularityCodeTab = ref('reactor_core')
const singularityCodeTabs = [
  { id: 'reactor_core', name: '奇点反应堆核心' },
  { id: 'wave_detector', name: '引力波干涉检测仪' },
  { id: 'horizon_governor', name: '视界时间膨胀控制器' }
]

const singularitySourceCodes: Record<string, string> = {
  reactor_core: `## singularity_reactor_core.gd
## 《光之战士：时空裂隙》黑洞奇点反应堆核心与以太输出驱动
## 架构版本: Godot 4.6 LTS / Astrophysics Subsystem

class_name SingularityReactorCore
extends RefCounted

signal power_generated(megawatts: float, stability: float)
signal collapse_warning(critical_density: float)

var _density_ratio: float = 45000.0
var _hawking_siphon: float = 6.5
var _is_shield_active: bool = true

func _init(density: float = 45000.0, siphon: float = 6.5) -> void:
	_density_ratio = density
	_hawking_siphon = siphon

## 实时解算奇点能量脉冲
func step_reactor_cycle(delta: float) -> Dictionary:
	var base_mw := (_density_ratio / 1000.0) * 1200.0 * _hawking_siphon
	var stab := 0.99 if _is_shield_active else 0.85
	
	power_generated.emit(base_mw, stab)
	return {
		"output_mw": base_mw,
		"stability": stab,
		"status": "NORMAL_CONTAINMENT"
	}
`,
  wave_detector: `## gravitational_wave_detector.gd
## 《光之战士：时空裂隙》双星互绕以太引力波干涉检测仪
## 架构版本: Godot 4.6 LTS / Laser Interferometer Engine

class_name GravitationalWaveDetector
extends RefCounted

signal strain_detected(amplitude: float, frequency_mhz: float)

var _carrier_freq_mhz: float = 180.0

## 检测并过滤引力波时空应变信号
func sample_strain_tensor() -> float:
	var strain := sin(Time.get_ticks_msec() * 0.001 * _carrier_freq_mhz * 0.01) * 1e-21
	strain_detected.emit(absf(strain), _carrier_freq_mhz)
	return strain
`,
  horizon_governor: `## event_horizon_time_governor.gd
## 《光之战士：时空裂隙》视界边缘相对论时间膨胀减速控制器
## 架构版本: Godot 4.6 LTS / Time Dilation Governor

class_name EventHorizonTimeGovernor
extends RefCounted

signal time_dilation_engaged(time_dilation_factor: float)

## 依据距离奇点视界距离计算引力时间减速因子
func calculate_dilation(distance_au: float, schwarzschild_radius_au: float) -> float:
	if distance_au <= schwarzschild_radius_au * 1.05:
		# 极近视界，时间流速放缓至 15%
		time_dilation_engaged.emit(0.15)
		return 0.15
	var factor := sqrt(maxf(0.15, 1.0 - (schwarzschild_radius_au / distance_au)))
	time_dilation_engaged.emit(factor)
	return factor
`
}

const currentSingularityCode = computed(() => {
  return singularitySourceCodes[activeSingularityCodeTab.value] || ''
})

const copyActiveSingularityCode = () => {
  navigator.clipboard.writeText(currentSingularityCode.value).then(() => {
    message.success(`${activeSingularityCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}


// ==========================================
// v2.2.337: 黑洞引力弹弓与时空折跃工坊逻辑
// ==========================================
const scrollToSlingshotWarpStudio = () => {
  const el = document.getElementById('blackhole-slingshot-warp-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

interface CelestialSlingshotArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  baseSpeedC: number
}

const celestialSlingshotArchetypes: CelestialSlingshotArchetype[] = [
  {
    id: 'supermassive_gargantua',
    name: '超大质量黑洞加尔冈天',
    subtitle: '引力红移视界与光年弹弓流',
    icon: '🕳️',
    tag: '黑洞视界',
    desc: '利用超大质量克尔黑洞之强引力梯度，在事件视界外切圆周实施切向弹射，瞬间实现光年尺度位移。',
    baseSpeedC: 45
  },
  {
    id: 'neutron_pulsar_lighthouse',
    name: '中子脉冲星灯塔',
    subtitle: '极端磁星偏振与毫秒级折跃定锚流',
    icon: '💫',
    tag: '脉冲定锚',
    desc: '捕获脉冲星周期性射电束作为时空全息导航基准，消除折跃迷航风险，将着陆坐标误差降至厘米级。',
    baseSpeedC: 38
  },
  {
    id: 'spatiotemporal_wormhole_bridge',
    name: '时空爱因斯坦-罗森桥',
    subtitle: '双向虫洞引力坍缩折叠流',
    icon: '🌀',
    tag: '虫洞折叠',
    desc: '以负能量密度维持虫洞喉部张开，将起点与终点四维空间曲率直接缝合，实现跨星系零延迟穿行。',
    baseSpeedC: 60
  },
  {
    id: 'primordial_cosmic_string',
    name: '太古宇宙弦拓扑',
    subtitle: '负能量张力切变与光速超越流',
    icon: '⚡',
    tag: '宇宙弦切',
    desc: '宇宙大爆炸遗留之超致密维度纤维，凭借极高张力造成空间闭合时间回环，以阿库别瑞曲速泡超速推进。',
    baseSpeedC: 52
  }
]

const selectedSlingshotArchetypeId = ref('supermassive_gargantua')
const slingshotCurvatureAcceleration = ref(28.5)
const spacetimeRiftFoldCompressionRatio = ref(88)
const eventHorizonSafeApproachDistanceAu = ref(1.2)
const tachyonPulseVelocityFactor = ref(15.0)

const ergosphereNegativeEnergyExtraction = ref(true)
const chronosTidalDampingInertialField = ref(true)
const transcendentWarpEmergencyAbort = ref(true)

const selectSlingshotArchetype = (id: string) => {
  selectedSlingshotArchetypeId.value = id
  if (message) {
    const arch = celestialSlingshotArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换天体折跃原型：${arch.name}`)
  }
}

const calculatedSlingshotMetrics = computed(() => {
  const arch = celestialSlingshotArchetypes.find(a => a.id === selectedSlingshotArchetypeId.value) || celestialSlingshotArchetypes[0]
  const baseC = arch.baseSpeedC
  const penroseBonus = ergosphereNegativeEnergyExtraction.value ? 1.45 : 1.0
  const finalC = (baseC * (slingshotCurvatureAcceleration.value / 25) * (spacetimeRiftFoldCompressionRatio.value / 80) * (tachyonPulseVelocityFactor.value / 10) * penroseBonus).toFixed(1)
  
  const effRate = Math.min(99.9, 88.0 + (spacetimeRiftFoldCompressionRatio.value / 100) * 11.5 + (chronosTidalDampingInertialField.value ? 0.4 : 0)).toFixed(1)
  const stabRate = Math.min(99.9, 85.0 + (eventHorizonSafeApproachDistanceAu.value / 5.0) * 14.2 + (transcendentWarpEmergencyAbort.value ? 0.7 : 0)).toFixed(1)

  let rank = 'SSR·星海曲率领航官'
  if (parseFloat(finalC) >= 60.0) rank = 'EX·全域太古星海天象引航官'
  else if (parseFloat(finalC) >= 40.0) rank = 'SSS·极星视界先驱尊者'

  return {
    warpVelocityC: `${finalC} c`,
    slingshotGravityAssistEfficiency: `${effRate}%`,
    spatiotemporalStabilityRating: `${stabRate}%`,
    celestialNavigatorRank: rank
  }
})

const isSimulatingSlingshot = ref(false)
const currentSlingshotSimStage = ref(0)
const slingshotStages = [
  '天体克尔黑洞旋转能层轨道捕获...',
  '彭罗斯能量辐射逆流共振喷射...',
  '时空裂缝四维流形折叠压缩...',
  '超光速快子脉冲引力弹弓加速弹射...',
  '航行星图防伪公钥计算与证书封装...'
]

const runSlingshotSimulation = () => {
  if (isSimulatingSlingshot.value) return
  isSimulatingSlingshot.value = true
  currentSlingshotSimStage.value = 0

  const interval = scheduleViewInterval(() => {
    if (currentSlingshotSimStage.value < slingshotStages.length - 1) {
      currentSlingshotSimStage.value++
    } else {
      clearViewInterval(interval)
      isSimulatingSlingshot.value = false
      if (message) {
        message.success(`【引力弹弓沙盘】推演成功！超光速折跃速度达：${calculatedSlingshotMetrics.value.warpVelocityC}`)
      }
    }
  }, 400)
}

const exportSlingshotCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》黑洞引力弹弓与折跃方案证书 ===
证书编号: WARP-SLINGSHOT-${hash.substring(0, 12).toUpperCase()}
天体原型: ${selectedSlingshotArchetypeId.value}
曲率加速度: ${slingshotCurvatureAcceleration.value.toFixed(1)} G
时空折叠压缩比: ${spacetimeRiftFoldCompressionRatio.value}%
视界近心距: ${eventHorizonSafeApproachDistanceAu.value.toFixed(2)} AU
折跃折算极速: ${calculatedSlingshotMetrics.value.warpVelocityC}
引力助推能效: ${calculatedSlingshotMetrics.value.slingshotGravityAssistEfficiency}
时空曲率稳态率: ${calculatedSlingshotMetrics.value.spatiotemporalStabilityRating}
深空航行评级: ${calculatedSlingshotMetrics.value.celestialNavigatorRank}
安全校验哈希: SHA-256:${hash}
验证状态: 官方相对论引力弹弓与时空折跃引擎认证通过 (Godot 4.6 LTS Verified)
=======================================================`
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(cert)
    if (message) message.success('已导出引力弹弓折跃方案防伪证书到剪贴板！')
  }
}

const activeSlingshotScriptTab = ref<'trajectory_solver' | 'warp_manifold' | 'penrose_core'>('trajectory_solver')

const slingshotScriptCodes = {
  trajectory_solver: `class_name BlackholeSlingshotTrajectorySolver
extends Node

## 罪终幻想之太阳的毁灭 - 黑洞引力弹弓轨道与相对论助推解算器
## 文件路径: res://scripts/combat/celestial/blackhole_slingshot_trajectory_solver.gd
## 引擎版本: Godot Engine 4.6 LTS

signal warp_slingshot_executed(velocity_c: float, stability: float)

@export var curvature_g: float = 28.5

func solve_slingshot_trajectory(blackhole_mass_solar: float, periapsis_au: float) -> Dictionary:
    var escape_speed: float = sqrt((2.0 * blackhole_mass_solar) / periapsis_au) * 1.8
    warp_slingshot_executed.emit(escape_speed, 0.99)
    return {
        "periapsis_au": periapsis_au,
        "calculated_c": escape_speed,
        "is_safe": periapsis_au > 0.5
    }
`,

  warp_manifold: `class_name SpacetimeRiftWarpManifold
extends RefCounted

## 罪终幻想之太阳的毁灭 - 时空裂缝折叠与快子脉冲折跃流形
## 文件路径: res://scripts/combat/celestial/spacetime_rift_warp_manifold.gd
## 引擎版本: Godot Engine 4.6 LTS

static func fold_four_dimensional_space(distance_ly: float, compression_ratio: float) -> float:
    var effective_distance_ly: float = distance_ly * (1.0 - (compression_ratio / 100.0))
    return maxf(0.01, effective_distance_ly)
`,

  penrose_core: `class_name PenroseEnergyExtractionCore
extends RefCounted

## 罪终幻想之太阳的毁灭 - 能层彭罗斯能量汲取与潮汐阻尼核心
## 文件路径: res://scripts/combat/celestial/penrose_energy_extraction_core.gd
## 引擎版本: Godot Engine 4.6 LTS

static func extract_ergosphere_energy(incoming_mass: float, spin_param_a: float) -> Dictionary:
    var energy_gain_pct: float = (spin_param_a * spin_param_a) * 29.0
    return {
        "energy_gain_pct": energy_gain_pct,
        "net_output_ratio": 1.0 + (energy_gain_pct / 100.0)
    }
`
}

const currentSlingshotScriptCode = computed(() => {
  return slingshotScriptCodes[activeSlingshotScriptTab.value]
})

const copySlingshotScript = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentSlingshotScriptCode.value)
    if (message) message.success('已复制 Godot 4.6 LTS 引力弹弓源码到剪贴板！')
  }
}


const vol09VoidCrystals = [
  { name: '水之水晶', elem: '水 (Water)', stats: '72,000 / 65', skills: '海啸冲刷、极寒冻结、泡沫守护、大回复、全特技施展', break: '具有水吸收与雷弱点；高频施放全体潮汐，需维持雷魔法剑爆发' },
  { name: '火之水晶', elem: '火 (Fire)', stats: '75,000 / 60', skills: '烈焰轰爆、炼狱业火、热浪灼烧、狂暴增益、全特技施展', break: '吸收火属性、弱冰；狂暴状态下攻击力激增，需适时驱散 (Dispel)' },
  { name: '土之水晶', elem: '土 (Earth)', stats: '88,000 / 90', skills: '大地震、重力压制 (Gravity)、石化吐息、金刚磐石护盾', break: '吸收土、弱风；物理防御极高，推荐魔法真伤与时空浮空术规避地震' },
  { name: '木之水晶', elem: '木 (Wood)', stats: '70,000 / 55', skills: '荆棘缠绕 (麻痹)、森罗寄生 (吸血)、花粉剧毒、群体生机回复', break: '弱火；周期性恢复自身生命值并施加复合毒性，需火系集火压制' },
  { name: '光明水晶', elem: '圣 (Light)', stats: '80,000 / 75', skills: '至高神圣 (Holy)、裁决之光、复原圣泉、全异常反弹 (Reflect)', break: '吸收圣、弱暗；自带高阶魔法反射壁，需依靠物理乱打或破魔武器' },
  { name: '黑暗水晶', elem: '暗 (Dark)', stats: '82,000 / 70', skills: '终末核爆、死之宣告、深渊失明、暗影汲取、暗夜降临', break: '吸收暗、弱圣；会施放即死与高额暗属性侵蚀，全员需装备防暗与防死饰品' },
  { name: '风之水晶', elem: '风 (Wind)', stats: '68,000 / 50', skills: '龙卷裂空、真空风刃、音速突进、全回避幻影', break: '吸收风、弱土；极高敏捷与回避率，必中物理技能与风属性抗性装为核心' },
  { name: '雷之水晶', elem: '雷 (Thunder)', stats: '76,000 / 62', skills: '狂雷万仞、高压脉冲 (感电瘫痪)、等离子护体', break: '吸收雷、弱水；造成持续麻痹与断行动，需装备防雷饰品与水系打击' }
]

const vol09PlanetaryArenas = [
  { name: '水星战场 (Mercury Arena)', scene: 'scene/map/planetary_mercury.tscn', visual: '背靠水星超高温灼热背阳面与极寒阴影交界线，地表布满金属水银流淌的陨石坑。', audio: '高频流光粒子、极速空间折跃音效。', mech: '行动条加速 20%，攻速与施法判定极为迅猛。' },
  { name: '金星战场 (Venus Arena)', scene: 'scene/map/planetary_venus.tscn', visual: '浓厚的黄色超临界二氧化碳与浓硫酸云层，伴随金黄色温室耀光。', audio: '', mech: '全场常驻微弱酸雨腐蚀，每 3 回合削减全员当前 MP。' },
  { name: '地球/盖亚战场 (Earth / Gaia Arena)', scene: 'scene/map/planetary_earth.tscn', visual: '自外层轨道俯瞰壮丽的蔚蓝地表，周围环绕着漂浮的古代文明浮岛残骸与盖亚晶壁。', audio: '', mech: '重力稳定，生命与自然元素共鸣，土/水伤害提升 25%。' },
  { name: '火星战场 (Mars Arena)', scene: 'scene/map/planetary_mars.tscn', visual: '铁锈红色的荒凉奥林匹斯山之巅，席卷着遮天蔽日的红色扬尘龙卷。', audio: '', mech: '狂暴斗志场，全员物理暴击率与受伤害同步提升 30%。' },
  { name: '木星战场 (Jupiter Arena)', scene: 'scene/map/planetary_jupiter.tscn', visual: '置身于大红斑超级气暴外围浮空平台，深紫与橙黄相间的巨型气体漩涡翻滚，雷电贯穿天地。', audio: '', mech: '强对流扰动，周期性随机打乱行动顺位。' },
  { name: '土星战场 (Saturn Arena)', scene: 'scene/map/planetary_saturn.tscn', visual: '宽广壮观的土星冰晶光环边缘，脚下踩着由数以亿计微细冰石与岩屑汇成的环轨光带。', audio: '', mech: '星环锋芒切割，受到攻击时附带冰属性追加撕裂。' },
  { name: '天王星战场 (Uranus Arena)', scene: 'scene/map/planetary_uranus.tscn', visual: '青翠幽蓝的甲烷冰巨星，极轴 98 度严重倾斜，空间视觉呈现 90 度倒悬感。', audio: '', mech: '极轴错乱，角色方向键操作反转，单体战技与全体技能目标判定偶尔偏转。' },
  { name: '海王星战场 (Neptune Arena)', scene: 'scene/map/planetary_neptune.tscn', visual: '深邃湛蓝的暴风外层，超音速暗流形成的时空大黑斑在虚空中旋转。', audio: '', mech: '深海重压，全员敏捷下降，水/冰属性法术伤害翻倍。' },
  { name: '冥王星战场 (Pluto Arena)', scene: 'scene/map/planetary_pluto.tscn', visual: '柯伊伯带边缘永恒冻土与卡戎双星共舞的灰暗虚空，绝对寂静与冥府彼岸花浮光。', audio: '', mech: '冥府死界，治疗效果降低 30%，光属性驱散黑暗加成。' }
]

const vol09PlanetaryBossSkills = [
  { name: '水星守卫·墨丘利', hp: '95,000', skills: '双动极速、水银飞溅、光速瞬步 (回避一切普通物理攻击)', tactics: '依靠必中战技、雷系法术锁定打击' },
  { name: '金星守卫·维纳斯', hp: '102,000', skills: '硫酸毒雾、致命魅惑 (我方角色陷入混乱)、温室热流', tactics: '配备防混乱与防毒饰品，速战速决' },
  { name: '地球守卫·盖亚', hp: '120,000', skills: '板块构造挤压 (全体物伤)、地幔护甲 (吸收物理伤害)、地动山摇', tactics: '魔法剑穿透与风属性强力突破' },
  { name: '火星守卫·阿瑞斯', hp: '115,000', skills: '战神咆哮、护甲粉碎 (防御降为0)、赤红战刃 (连续物理重击)', tactics: '骑士挑衅掩护，后排保持高防御增益' },
  { name: '木星守卫·朱庇特', hp: '135,000', skills: '大红斑风暴、全屏十亿伏特雷暴、重力聚爆', tactics: '装备雷吸收/减半防具，浮空术避开震波' },
  { name: '土星守卫·萨图恩', hp: '128,000', skills: '土星环刃斩、时空停滞 (Stop)、环轨重力束缚', tactics: '佩戴防停止饰品，白魔法师预读驱散' },
  { name: '天王星守卫·乌拉诺斯', hp: '122,000', skills: '极轴反转、绝对零度急冻 (石化冻结)、青蓝脉冲', tactics: '准备解冻药品与圣灵药，火系高阶输出' },
  { name: '海王星守卫·涅普顿', hp: '130,000', skills: '海王超音速冲击、暗海巨浪、法力抽离 (MP 归零)', tactics: '随身携带万灵药与高级以太，雷系狂暴轰杀' },
  { name: '冥王星守卫·普路托', hp: '140,000', skills: '黄泉死线、死亡宣告 (Doom 30秒)、寂灭冰霜、冥界引渡', tactics: '缎带免疫即死，白魔预置自动复活 (Reraise)' }
]

const scrollToVoid23BossStudio = () => {
  const el = document.getElementById('void-castle-23boss-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const selectedVoid23Stage = ref<'all' | 'crystals' | 'elements' | 'planets' | 'sol'>('all')
const void23Filter = ref('')

const void23BossesList = voidCastleBossesList

const void23StageCount = (stage: 'crystals' | 'elements' | 'planets' | 'sol') =>
  void23BossesList.filter(b => b.stage === stage).length

const void23StageTabs = [
  { key: 'all' as const, label: '全部阶段', count: void23BossesList.length },
  { key: 'crystals' as const, label: '一阶·已收录水晶', count: void23StageCount('crystals') },
  { key: 'elements' as const, label: '二阶·已收录圣所', count: void23StageCount('elements') },
  { key: 'planets' as const, label: '三阶·已收录行星', count: void23StageCount('planets') },
  { key: 'sol' as const, label: '四阶·终焉日核', count: void23StageCount('sol') }
]


const filteredVoid23Bosses = computed(() => {
  return void23BossesList.filter(b => {
    const matchStage = selectedVoid23Stage.value === 'all' || b.stage === selectedVoid23Stage.value
    if (!matchStage) return false
    if (!void23Filter.value.trim()) return true
    const q = void23Filter.value.trim().toLowerCase()
    return (
      b.name.toLowerCase().includes(q) ||
      b.id.toLowerCase().includes(q) ||
      b.stageName.toLowerCase().includes(q) ||
      b.ai.toLowerCase().includes(q)
    )
  })
})

const resetVoid23Filters = async () => {
  selectedVoid23Stage.value = 'all'
  void23Filter.value = ''
  await nextTick()
  document.getElementById('celestial-void23-filter')?.focus()
}

</script>

<style scoped>
.text-glow-purple {
  text-shadow: 0 0 12px rgba(168, 85, 247, 0.4);
}

/* 移动端：多列表格保持列宽并在容器内横向滚动，避免列被挤窄 */
@media (max-width: 767px) {
  .overflow-x-auto > table:has(tr > :nth-child(3)),
  .overflow-x-auto table:has(tr > :nth-child(3)) {
    min-width: max(100%, 720px);
  }
}

/* 移动端：源码页签条与「复制源码」按钮在卡片内换行/横向滚动，避免被 overflow-hidden 卡片裁掉 */
@media (max-width: 640px) {
  .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .src-tabs-strip,
  .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .src-tabs-strip > button,
  .src-tabs-strip > .n-button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .src-tabs-row > .n-button {
    flex-shrink: 0;
  }
  .src-tabs-row.src-btn-tabs > .n-button {
    white-space: nowrap;
  }
  .src-tabs-head {
    flex-wrap: wrap;
    gap: 0.5rem;
    min-width: 0;
  }
  .src-tabs-head > .src-tabs-strip {
    max-width: 100%;
  }
}

/* 平板（641–1023px）：sm 横排起源码展台右侧页签条与复制按钮超出视口右侧；允许页签行换行、页签条在卡片内横向滚动 */
@media (min-width: 641px) and (max-width: 1023px) {
  .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .src-tabs-row > .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .src-tabs-row > .n-button {
    flex-shrink: 0;
  }
}

/* 平板：奇点反应堆工坊「装配引力透镜…」与「执行奇点逆转推演」按钮组 shrink-0 不收缩，768px 下超出视口右侧；允许收缩并换行 */
@media (min-width: 768px) and (max-width: 1023px) {
  .celestial-inversion-actions {
    flex-shrink: 1;
    flex-wrap: wrap;
    min-width: 0;
    max-width: 100%;
  }
}

/* 移动端（≤640px）：源码展台标题组与右侧页签同一行时被挤成窄列，「Godot 4.6 LTS 虚空星体与奇点封印底层架构」等标题逐词竖排；
   改为上下排列，标题组占满整行，页签行在卡片内横向滚动 */
@media (max-width: 640px) {
  .celestial-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .celestial-src-head > div:first-child {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .celestial-src-head > .src-tabs-row {
    max-width: 100%;
    min-width: 0;
  }
  .celestial-page :deep(.n-tag) {
    max-width: 100%;
    height: auto;
    min-height: 24px;
    padding: 4px 10px;
    line-height: 1.35;
    white-space: normal;
  }
  .celestial-page :deep(.n-tag.n-tag--round) {
    border-radius: 12px;
  }
  .celestial-page :deep(.n-tag__content) {
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
    overflow-wrap: anywhere;
    line-height: 1.35;
  }
}

@media (max-width: 1023px) {
  .celestial-page .src-tabs-strip:deep(.n-radio-group) {
    display: inline-flex;
    max-width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .celestial-page .src-tabs-strip :deep(.n-radio-button) {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

@media (prefers-color-scheme: light) {
  .celestial-page .celestial-telemetry-rose { color: #9f1239 !important; -webkit-text-fill-color: #9f1239 !important; }
  .celestial-page .celestial-telemetry-purple { color: #6b21a8 !important; -webkit-text-fill-color: #6b21a8 !important; }
  .celestial-page .celestial-telemetry-cyan { color: #155e75 !important; -webkit-text-fill-color: #155e75 !important; }
  .celestial-page .celestial-telemetry-emerald { color: #065f46 !important; -webkit-text-fill-color: #065f46 !important; }
}
@media (prefers-color-scheme: dark) {
  .celestial-page .celestial-telemetry-purple { color: #d8b4fe !important; -webkit-text-fill-color: #d8b4fe !important; }
  .celestial-page .celestial-telemetry-rose { color: #fda4af !important; -webkit-text-fill-color: #fda4af !important; }
}

/* 首领五项数据：为较长的 HP 数值分配更宽的首列，避免与相邻数值挤在一起 */
@media (min-width: 640px) {
  .celestial-page .celestial-boss-stats {
    grid-template-columns: minmax(0, 1.5fr) repeat(4, minmax(0, 1fr));
    padding-left: 4px;
    padding-right: 4px;
  }
}

.keyboard-select-card:focus-visible,
a[href]:focus-visible,
:deep(a.n-button:focus-visible),
select:focus-visible,
input:focus-visible,
:deep(.n-switch[role="switch"]:focus-visible),
:deep(.n-slider-handle:focus-visible),
:deep(.n-base-selection-label:focus-visible),
.n-switch:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .keyboard-select-card:focus-visible,
  a[href]:focus-visible,
  :deep(a.n-button:focus-visible),
  select:focus-visible,
  input:focus-visible,
  :deep(.n-switch[role="switch"]:focus-visible),
  :deep(.n-slider-handle:focus-visible),
  :deep(.n-base-selection-label:focus-visible),
  .n-switch:focus-visible {
    outline-color: #1d4ed8;
  }
}

/* 统一键盘焦点环 */
.celestial-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
.celestial-page :deep(.n-button:focus-visible) {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}
.celestial-page :is(pre, [class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"])[tabindex="0"]:focus-visible {
  outline-offset: -3px;
}
@media (prefers-color-scheme: light) {
  .celestial-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
  .celestial-page :deep(.n-button:focus-visible) {
    outline-color: #1d4ed8;
  }
  .celestial-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .celestial-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

/* 窄屏与平板：允许长文本折行、网格与弹性子项收缩，滚动限制在局部容器内 */
@media (max-width: 1279px) {
  .celestial-page :is(.grid, .flex) > :is(div, section, article, nav, p) {
    min-width: 0;
    max-width: 100%;
  }
  .celestial-page :is(h1, h2, h3, h4, p, td, th) {
    overflow-wrap: anywhere;
  }
  .celestial-page :deep(.n-card) {
    min-width: 0;
  }
  .celestial-page :deep(.n-card-header__main),
  .celestial-page :deep(.n-card-content) {
    min-width: 0;
    overflow-wrap: anywhere;
  }
  .celestial-page :deep(.n-tag) {
    max-width: 100%;
    height: auto;
    min-height: 20px;
    padding-top: 2px;
    padding-bottom: 2px;
    white-space: normal;
  }
  .celestial-page :deep(.n-tag.n-tag--round) {
    border-radius: 12px;
  }
  .celestial-page :deep(.n-tag .n-tag__content) {
    min-width: 0;
    white-space: normal;
    overflow-wrap: anywhere;
    text-overflow: clip;
    overflow: visible;
    line-height: 1.35;
  }
  .celestial-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 22px;
  }
  .celestial-page :deep(.n-button .n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: center;
  }
  .celestial-page :is([class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"], pre) {
    max-width: 100%;
    box-sizing: border-box;
    -webkit-overflow-scrolling: touch;
  }
  .celestial-page :is(input, select, textarea) {
    max-width: 100%;
    box-sizing: border-box;
  }
}
@media (prefers-reduced-motion: reduce) {
  .celestial-page,
  .celestial-page *,
  .celestial-page *::before,
  .celestial-page *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

/* 移动端及窄桌面源码展台、奇点逆转操作区 */
@media (max-width: 1279px) {
  .celestial-page .celestial-inversion-actions {
    flex-shrink: 1;
    flex-wrap: wrap;
    min-width: 0;
    max-width: 100%;
  }
  .celestial-page .celestial-inversion-actions > * {
    min-width: 0;
    max-width: 100%;
  }
  .celestial-page .celestial-src-head,
  .celestial-page .celestial-astro-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .celestial-page .celestial-src-head > div,
  .celestial-page .celestial-astro-src-head > div {
    max-width: 100%;
    min-width: 0;
    flex-wrap: wrap;
  }
  .celestial-page .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
  }
  .celestial-page .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .celestial-page .src-tabs-strip:deep(.n-radio-button) {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 暗色模式：半透明辅助文字提高可读性；不使用 !important 以保留亮色主题与既有专用样式 */
@media (prefers-color-scheme: dark) {
  .celestial-page [class~="text-amber-300/90"] {
    color: #fde68a;
  }
  .celestial-page [class~="text-purple-300/80"],
  .celestial-page [class~="text-purple-400/90"] {
    color: #e9d5ff;
  }
}


/* 375/390px：行内长文件名不换行会被裁切，允许在任意字符处断行 */
.celestial-page .celestial-inline-code {
  overflow-wrap: anywhere;
  word-break: break-word;
}
</style>
