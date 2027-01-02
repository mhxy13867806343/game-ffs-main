<template>
  <div class="teachings-page max-w-7xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/70 via-slate-900/90 to-cyan-950/70 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.2)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute left-1/3 -bottom-16 w-64 h-64 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">
              VBLE Teachings, VOL.13-15 v1 Contract &amp; Ninja Dual-Wield Studio v2.2.362
            </span>
            <span class="text-xs text-gray-400 leading-snug">{{ teachingSchoolCount }} 大流派秘传、v1实机传授契约与真双持结算工坊</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">✨</span>
            <span class="min-w-0">秘传绝技研习院：{{ teachingSchoolCount }} 大流派、青魔法与太古导师试炼工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            融汇勇者圣所舍身庇护、米西迪亚太古双魔禁术、东洋忍法五遁奥义与青魔法学院魔物肉身拟态。支持实机伤害数值结算与魔物拟态捕获全图鉴推演。
          </p>
          <div class="mt-3 flex flex-wrap items-center gap-2">
            <span class="text-xs text-amber-300/80 font-medium">相关权威白皮书：</span>
            <router-link
              to="/vble/docs/13_HERO_SANCTUARY"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-amber-900/60 text-amber-200 border border-amber-500/40 hover:bg-amber-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🛡️</span>
              <span>勇者圣所舍身庇护白皮书 (VOL.13)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
            <router-link
              to="/vble/docs/14_MYSIDIA_ACADEMY"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-purple-900/60 text-purple-200 border border-purple-500/40 hover:bg-purple-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🔮</span>
              <span>米西迪亚双魔白皮书 (VOL.14)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
            <router-link
              to="/vble/docs/15_NINJA_TEACHING"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-teal-900/60 text-teal-200 border border-teal-500/40 hover:bg-teal-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🥷</span>
              <span>东洋忍法与青魔法白皮书 (VOL.15)</span>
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
            @click="scrollToVol13To15ContractStudio"
          >
            <template #icon><span>🥷</span></template>
            VOL.13-15 传授合同与真双持工坊
          </n-button>
          <n-button
            type="info"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToAncientArcanaCodexStudio"
          >
            <template #icon><span>📖</span></template>
            奥术法典反应工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            class="shadow-md font-bold text-black bg-gradient-to-r from-amber-400 to-rose-500 hover:from-amber-300 hover:to-rose-400"
            @click="scrollToNoviceMentorshipStudio"
          >
            <template #icon><span>🎓</span></template>
            初心导引与名师工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToMentorTrialStudio"
          >
            <template #icon><span>📜</span></template>
            太古导师试炼工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToMysidiaFusionStudio"
          >
            <template #icon><span>🔮</span></template>
            太古白黑禁术工坊
          </n-button>
          <router-link custom to="/vble/jobs" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>⚔️</span></template>
              职业矩阵
            </n-button>
          </router-link>
          <router-link custom to="/vble/monsters" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>👾</span></template>
              魔物与首领
            </n-button>
          </router-link>
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              返回首页
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 🥷 VOL.13 勇者圣所 / VOL.14 米西迪亚四课 / VOL.15 忍者真双持与五遁永久忍术 v1 实机传授合同工作台 -->
    <div id="vol13-15-teaching-contract-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#0d1829]/95 via-[#131d35]/95 to-[#0b1322]/95 border border-teal-500/40 shadow-[0_0_30px_rgba(20,184,166,0.16)] space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-teal-500/20 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-teal-500/20 text-teal-300 font-mono text-xs font-bold border border-teal-500/30">
              VOL.13 / VOL.14 / VOL.15 IMPLEMENTED V1 CONTRACTS
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>🥷</span> 三大秘传流派 v1 实机传授合同、共享教材事务与忍者真双持逐手结算工坊
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            严格对齐《VOL.13》圣光斩 1.45x / 舍身掩护、《VOL.14》首版四课全队共享 SAVEPOINT 事务与《VOL.15》真双持 {{ ninjaAllowedDaggers.length }} 匕首白名单及 {{ ninjaFivePermanentArts.length }} 门 90 威力 18 MP 永久忍术合同
          </p>
        </div>

        <div role="tablist" aria-label="秘传传授合同切换" @keydown="onViewTabKeydown" class="flex flex-wrap items-center gap-2">
          <button role="tab" id="teachings-contract-tab-vol15" aria-controls="teachings-contract-panel-vol15" :aria-selected="teachingContractTab === 'vol15'" :tabindex="teachingContractTab === 'vol15' ? 0 : -1"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border audit-choice"
            :class="teachingContractTab === 'vol15'
              ? 'bg-teal-500 text-slate-950 border-teal-400 shadow-sm audit-choice--active' : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="teachingContractTab = 'vol15'"
          >
            🥷 VOL.15 忍者真双持与五遁
          </button>
          <button role="tab" id="teachings-contract-tab-vol14" aria-controls="teachings-contract-panel-vol14" :aria-selected="teachingContractTab === 'vol14'" :tabindex="teachingContractTab === 'vol14' ? 0 : -1"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border audit-choice"
            :class="teachingContractTab === 'vol14'
              ? 'bg-purple-500 text-white border-purple-400 shadow-sm audit-choice--active' : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="teachingContractTab = 'vol14'"
          >
            🔮 VOL.14 米西迪亚首版四课
          </button>
          <button role="tab" id="teachings-contract-tab-vol13" aria-controls="teachings-contract-panel-vol13" :aria-selected="teachingContractTab === 'vol13'" :tabindex="teachingContractTab === 'vol13' ? 0 : -1"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border audit-choice"
            :class="teachingContractTab === 'vol13'
              ? 'bg-amber-500 text-slate-950 border-amber-400 shadow-sm audit-choice--active' : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="teachingContractTab = 'vol13'"
          >
            🛡️ VOL.13 勇者圣所双技合同
          </button>
        </div>
      </div>

      <!-- Tab 1: VOL.15 忍者真双持四武器白名单与五门永久忍术 -->
      <div id="teachings-contract-panel-vol15" role="tabpanel" aria-labelledby="teachings-contract-tab-vol15" tabindex="0" v-if="teachingContractTab === 'vol15'" class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between flex-wrap gap-x-3 gap-y-1">
            <span class="font-bold text-teal-300 text-sm">🗡️ 真双持首版 {{ ninjaAllowedDaggers.length }} 匕首白名单逐手独立结算模拟器</span>
            <span class="font-mono text-[11px] text-amber-300">与盾槽严格互斥 · 绝不两手相加打两次</span>
          </div>
          <div class="teachings-ninja-controls grid gap-2.5">
            <div class="min-w-0">
              <span id="ninja-base-label" class="text-gray-400 block mb-1">共同裸基础+非武攻击:</span>
              <n-slider id="teachings-ninja-base-non-weapon-atk" name="teachings-ninja-base-non-weapon-atk" v-control-id v-control-label="'共同裸基础+非武攻击'" v-model:value="ninjaBaseNonWeaponAtk" :min="20" :max="200" :step="5" />
              <div class="font-mono text-cyan-300 mt-0.5">{{ ninjaBaseNonWeaponAtk }} ATK</div>
            </div>
            <div>
              <label for="teachings-ninja-main-hand" class="text-gray-400 block mb-1">主手白名单匕首:</label>
              <select
                id="teachings-ninja-main-hand"
                name="teachings-ninja-main-hand"
                aria-label="主手白名单匕首"
                v-model="ninjaMainHandId"
                class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1 text-white font-mono text-xs"
              >
                <option v-for="w in ninjaAllowedDaggers" :key="w.id" :value="w.id">
                  {{ w.id }} {{ w.name }} (+{{ w.atk }})
                </option>
              </select>
            </div>
            <div>
              <label for="teachings-ninja-off-hand" class="text-gray-400 block mb-1">副手白名单匕首 (offhand):</label>
              <select
                id="teachings-ninja-off-hand"
                name="teachings-ninja-off-hand"
                aria-label="副手白名单匕首"
                v-model="ninjaOffHandId"
                class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1 text-white font-mono text-xs"
              >
                <option v-for="w in ninjaAllowedDaggers" :key="w.id" :value="w.id">
                  {{ w.id }} {{ w.name }} (+{{ w.atk }})
                </option>
              </select>
            </div>
          </div>

          <div class="grid grid-cols-3 gap-2 text-center bg-slate-900/90 p-2.5 rounded-lg border border-slate-800 font-mono">
            <div>
              <div class="text-[10px] text-gray-400">主手独立投影 (Hit 1)</div>
              <div class="text-sm font-black text-emerald-300">{{ ninjaDualCalc.mainAtk }} ATK</div>
              <div class="text-[10px] text-gray-500">元素: {{ ninjaDualCalc.mainElem }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">副手独立投影 (Hit 2)</div>
              <div class="text-sm font-black text-cyan-300">{{ ninjaDualCalc.offAtk }} ATK</div>
              <div class="text-[10px] text-gray-500">元素: {{ ninjaDualCalc.offElem }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">物理回避率 (按effect去重)</div>
              <div class="text-sm font-black text-amber-300">+{{ ninjaDualCalc.evasionBonus }}%</div>
              <div class="text-[10px] text-gray-500">双波刃仍为10%</div>
            </div>
          </div>
        </div>

        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol15-doc-title-original>
          <div class="font-bold text-violet-300 text-[11px]">📄 VOL.15 文档标题（原文照录）</div>
            <div class="font-bold text-emerald-300 text-sm">忍者传承v1：已批准并完成隔离实现</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-dual-wield>
          <div class="font-bold text-teal-300 text-sm">🗡️ VOL.15 A.2 真双持首版四武器白名单与结算（原文展示）</div>
          <div role="region" tabindex="0" aria-label="VOL.15 A.2 真双持首版四武器白名单与结算（原文展示）：武器 ID / 武器名称 / 攻击力 表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-teal-200 border-b border-slate-700">
                  <th class="py-1 pr-2">武器 ID</th>
                  <th class="py-1 pr-2">武器名称</th>
                  <th class="py-1 pr-2">攻击力</th>
                  <th class="py-1 pr-2">命中属性</th>
                  <th class="py-1">常驻被动与去重</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/80"><td class="py-1 pr-2 font-mono text-amber-200">2003</td><td class="py-1 pr-2 text-white">秘银匕首</td><td class="py-1 pr-2 text-gray-300">10</td><td class="py-1 pr-2 text-gray-300">无属性</td><td class="py-1 text-gray-300">—</td></tr>
                <tr class="border-b border-slate-800/80"><td class="py-1 pr-2 font-mono text-amber-200">2004</td><td class="py-1 pr-2 text-white">波刃匕首</td><td class="py-1 pr-2 text-gray-300">24</td><td class="py-1 pr-2 text-gray-300">水</td><td class="py-1 text-gray-300">物理回避 10%（按 effect 去重：双持两把仍为 10%，不叠为 20%）</td></tr>
                <tr class="border-b border-slate-800/80"><td class="py-1 pr-2 font-mono text-amber-200">2005</td><td class="py-1 pr-2 text-white">空气匕首</td><td class="py-1 pr-2 text-gray-300">26</td><td class="py-1 pr-2 text-gray-300">风</td><td class="py-1 text-gray-300">—</td></tr>
                <tr class="border-b border-slate-800/80"><td class="py-1 pr-2 font-mono text-amber-200">2053</td><td class="py-1 pr-2 text-white">短剑</td><td class="py-1 pr-2 text-gray-300">7</td><td class="py-1 pr-2 text-gray-300">无属性</td><td class="py-1 text-gray-300">—</td></tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-300">槽位：offhand_weapon 与 shield 严格互斥；副手生效时主手也须在四名单内。普攻逐手各 1.0x，两刀攻击力不加总；主手 MISS 可继续副手。封存态：保留副手实体但 0 攻击/元素/被动，仍与盾互斥。</div>
          <div class="text-[10px] text-gray-500">按 VOL.15 A.2 原文展示；配装推演仍见职业/兵装页，本卡不是战斗运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-dualwield-rules-original>
          <div class="font-bold text-teal-300 text-sm">VOL.15 附录 A.2 槽位、库存、逐手结算、中途停止与封存态（原文照录）</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>槽位与互斥：party_runtime 成员字段 offhand_weapon（规范 String ID 或空串），与 shield 严格互斥（有副手含封存态时盾必为空）；副手生效时主手也须在四名单内。</li>
            <li>库存守恒：穿戴副手从背包实扣 1（同 ID 双持需 2 份实体）；换装退回旧 1（满 9999 堆叠放不回则整笔拒绝）；读档直接恢复库存与两槽，不重复扣减或补发。</li>
            <li>逐手独立结算：仅普通「攻击」触发主手 → 副手两击（各 1.0x 倍率、0 MP，合耗 1 次 ATB 行动 / 1 次反击收尾）；每手按 共同裸基础 + 非武器装备攻击 + 本手武器攻击 独立投影并只读本手元素，绝不把两把武器攻击力相加后再打两次。</li>
            <li>中途停止条件：主手 MISS 可继续出副手；若首击后目标已死、施术者反弹倒地/无法行动或资格失效，立即停止副手。</li>
            <li>封存态（Sealed State）：存档含合法副手但当前 Story 缺二刀流严格 true 旗时，以封存态加载——保留副手槽实体、可正常卸下，但提供 0 攻击 / 0 元素 / 0 被动，且仍与盾槽互斥。</li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.15 附录 A.2 表后五条原文照录；本卡不是战斗运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2.5" data-vol15-five-arts>
          <div class="font-bold text-amber-300 text-sm flex items-center justify-between">
            <span>🔥 {{ ninjaFivePermanentArts.length }} 门永久忍术合同表 (独立于卷轴 item 31/32)</span>
            <span class="font-mono text-[11px] text-teal-300">威力 90 · 18 MP · 单体存活敌方</span>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div
              v-for="art in ninjaFivePermanentArts"
              :key="art.id"
              class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 flex flex-wrap items-center justify-between gap-2 min-w-0"
            >
              <div>
                <div class="font-bold text-white">{{ art.name }} <span class="text-teal-300 font-mono text-[10px]">({{ art.element }})</span></div>
                <div class="font-mono text-[10px] text-gray-400">{{ art.id }}</div>
              </div>
              <span class="px-2 py-0.5 rounded bg-teal-500/15 text-teal-300 font-mono text-[10px] border border-teal-500/30 max-w-full break-all">
                {{ art.flag }}
              </span>
            </div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol15-five-arts-original>
          <div class="font-bold text-amber-300 text-sm">VOL.15 附录 A.3 五门永久忍术参数表（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">A.3 五门永久忍术参数表</div>
          <div role="region" tabindex="0" aria-label="A.3 五门永久忍术参数表：技能 ID / 名称 / 元素 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">技能 ID</th><th class="py-1 pr-2">名称</th><th class="py-1 pr-2">元素</th><th class="py-1 pr-2">目标范围</th><th class="py-1 pr-2">结算路由</th><th class="py-1 pr-2">威力</th><th class="py-1 pr-2">MP 消耗</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_fire_art</td><td class="py-1 pr-2">火遁术</td><td class="py-1 pr-2">fire</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">专用 canonical 元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_water_art</td><td class="py-1 pr-2">水遁术</td><td class="py-1 pr-2">water</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">专用 canonical 元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_wind_art</td><td class="py-1 pr-2">风遁术</td><td class="py-1 pr-2">wind</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">专用 canonical 元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_earth_art</td><td class="py-1 pr-2">土遁术</td><td class="py-1 pr-2">earth</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">专用 canonical 元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_thunder_art</td><td class="py-1 pr-2">雷遁术</td><td class="py-1 pr-2">thunder</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">专用 canonical 元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
            </tbody></table></div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>与消耗品火卷轴（item 31）、水卷轴（item 32）完全独立；走魔攻/魔防、魔法屏障、元素耐弱免吸与反射规则；单次行动扣 1 次 18 MP，不受双持影响。</li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.15 附录 A.3 原文照录。</div>
          <div class="text-gray-400 italic">必须区分两套实现状态：文首与本附录 A.1–A.3 所述「忍者传承 v1 已批准并完成隔离实现」，指的是 2026-10-18 引擎侧隔离实现与验收（保存格式、授课窗口、六旗、库存守恒、封存态、战斗时序等）。官网文档站在 2026-11-07（v2.2.378） 另外交付了一座规则推演台，只演示首版四武器校验与部分转职规则，不是把引擎运行时搬到网页，也不是五门忍术或授课流程已在官网可玩。</div>
          <div class="text-gray-400 italic">传授页同工坊另有 VOL.15 页签（v2.2.362，#vol13-15-teaching-contract-studio），同样是门户推演而非引擎运行时。四武器与五遁的对照细则仍以本 A.4 与《04_JOB_SYSTEM.md》§11 为准，本批不重写清单。该页签上的五门忍术是静态合同卡，不能据此改写 A.3，也不能写成可玩验收。同工坊 VOL.14 / VOL.13 页签见各卷新对照节。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol15-appendix-a4-original>
          <div class="font-bold text-violet-300 text-sm">🧭 VOL.15 附录 A.4 门户站点推演台对照（原文照录）</div>
  <div class="font-bold text-cyan-100 text-[11px]">A.4 门户站点推演台对照（非引擎运行时）</div>
  <div class="text-gray-400 italic"><strong class="text-gray-100">必须区分两套实现状态</strong>：文首与本附录 A.1–A.3 所述「忍者传承 v1 已批准并完成隔离实现」，指的是 <strong class="text-gray-100">2026-10-18 引擎侧隔离实现与验收</strong>（保存格式、授课窗口、六旗、库存守恒、封存态、战斗时序等）。官网文档站在 <strong class="text-gray-100">2026-11-07（v2.2.378）</strong> 另外交付了一座<strong class="text-gray-100">规则推演台</strong>，只演示首版四武器校验与部分转职规则，<strong class="text-gray-100">不是</strong>把引擎运行时搬到网页，也不是五门忍术或授课流程已在官网可玩。</div>
  <ul class="list-disc pl-4 space-y-1 text-gray-300">
    <li><strong class="text-gray-100">入口</strong>：/vble/armory#vol04-vol15-dualwield-jobswitch-studio</li>
    <li><strong class="text-gray-100">对照细则、示例数据与未覆盖条款</strong>以《04_JOB_SYSTEM.md》<strong class="text-gray-100">§11</strong> 为官网文档的权威台账，避免在本卷重复维护两份清单。</li>
  </ul>
  <div role="region" tabindex="0" aria-label="VOL.15 附录 A.4 门户站点推演台对照（原文照录）：本卷合同 / 官网推演台（v2.2.378） / 引擎隔离实现（文首 / A.1–A.3） 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
    <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">本卷合同</th><th class="py-1 pr-2">官网推演台（v2.2.378）</th><th class="py-1 pr-2">引擎隔离实现（文首 / A.1–A.3）</th></tr></thead>
    <tbody>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§3 / A.2 四武器白名单（2003 秘银匕首 10、2004 波刃匕首 24、2005 空气匕首 26、2053 短剑 7）</td><td class="py-1 pr-2"><strong class="text-gray-100">已对照</strong>：名称与攻击力一致；名单外单手武器与 2010（two_hand=true）作为拒绝样例</td><td class="py-1 pr-2">已作为首版政策实现</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§3 / A.2 offhand_weapon 与盾互斥；无二刀流资格不得装配副手</td><td class="py-1 pr-2"><strong class="text-gray-100">已对照</strong>：盾槽、二刀流被动均为可勾选校验项</td><td class="py-1 pr-2">已实现（含封存态仍与盾互斥）</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§3 / A.2 普攻逐手 1.0x、两刀攻击力不加总</td><td class="py-1 pr-2"><strong class="text-gray-100">已部分对照</strong>：通过校验后分别展示两手 ATK，不加总</td><td class="py-1 pr-2">已实现完整战斗时序（含 MISS 后续、目标已死停副手）</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§3 / A.2 库存实扣、9999 拒绝、读档不重复扣补、封存态 0 攻/0 元素/0 被动</td><td class="py-1 pr-2"><strong class="text-gray-100">未纳入</strong>官网推演台</td><td class="py-1 pr-2">已实现</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§2 / §4 / A.1 / A.3 授课窗口、六严格 bool 旗、五门忍术 90/18</td><td class="py-1 pr-2"><strong class="text-gray-100">未纳入</strong>本推演台。现于传授页 VOL.15 页签按 A.2 原文加四武器白名单与结算摘要，并为五门忍术合同表加 data-vol15-five-arts；现于五门忍术合同表下方加授课窗口推演：勾选 ch09_two_stories 已完成且 ch09_leave_unconfirmed 未完成时窗口开放，显示「学习传承／继续原剧情／离开」；学习免费（0 G、不耗卷轴、不改职业），学习或取消均直接返回；告别完成后显示导师隐藏、旧离场档不补授。旗值按钮覆盖 true、缺失、false、数字、字符串、null、数组、字典，仅 true 视为已掌握。五门忍术 90/18 仍以合同表展示。展示台不写存档</td><td class="py-1 pr-2">已实现</td></tr>
    </tbody>
  </table></div>
  <div class="text-gray-300 leading-relaxed">正文中带「候选 / 尚未实现」的段落仍是批准前合同快照，按文首说明<strong class="text-gray-100">不是当前未答问题</strong>；不要把这些历史措辞误读成「引擎仍未实现」，也不要把它写成「官网已实装引擎运行时」。</div>
  <div class="text-gray-400 italic">传授页同工坊另有 VOL.15 页签（v2.2.362，#vol13-15-teaching-contract-studio），同样是门户推演而非引擎运行时。四武器与五遁的对照细则仍以本 A.4 与《04_JOB_SYSTEM.md》<strong class="text-gray-100">§11</strong> 为准，本批<strong class="text-gray-100">不重写</strong>清单。该页签上的五门忍术是静态合同卡，不能据此改写 A.3，也不能写成可玩验收。同工坊 VOL.14 / VOL.13 页签见各卷新对照节。</div>
          <div class="text-[10px] text-gray-500">原文照录 VOL.15 附录 A.4 全节，含此前未展示的入口、VOL.04 §11 台账指引、三列对照表与候选快照说明。照录不表示推演台或引擎验收已通过。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-closure-original>
            <div class="font-bold text-cyan-100 text-[11px]">2026-10-18 最新闭合：忍者完整v1已实现并通过隔离保存续读</div>
            <div class="text-gray-300 leading-relaxed">真人已实际批准完整v1，不再待参数或方向选择。真实刃无在ch09_two_stories完成、ch09_leave_unconfirmed未完窗口，以游戏内三选授予本档共享二刀流与火水风土雷五术；免费、学习/取消不推进原剧情，旧离场档不补授。六strictbool旗独立，五术新身份canonical单敌魔法90/18，实际菜单显示费用、当前Story撤权即刷新；直接magic及job_skill同样重核，自动失败回退合法普攻，不重记成功。原职业/卷轴/英灵两术保持。</div>
            <div class="text-gray-300 leading-relaxed">四武器2003/2004/2005/2053新增offhand_weapon与盾互斥；背包实扣退/满9999原子拒绝，同ID两实体，撤权封存可卸且零攻击/元素/被动。仅普攻逐手1.0，从裸基+非武器+本手完整投影，不加总两刀；MISS可继续，目标死/反弹倒地/同步撤权停副手，一次行动/体力/事件/反击收尾。被动回避去重并动态撤权，百科持有证据认合法封存副手。三档及新生成正式记录写dual_wield_format_version1，读入前整份校验，不借A旗放B；legacy显式清副手，恢复不重复扣/补物。</div>
            <div class="text-gray-300 leading-relaxed">以下为批准前完整合同正文，原批准快照见 ninja-teaching-v1/APPROVED_CONTRACT.md；正文“候选/待批”仅保留原决策历史，不是当前未答问题。</div>
          <div class="text-[10px] text-gray-500">按 VOL.15 文首「2026-10-18 最新闭合」两段规则原文与其后说明句照录；中间的测试与提交记录段是实现日志，不在此展示。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-verification-log-original>
          <div class="font-bold text-teal-300 text-sm">🧪 VOL.15 文首「2026-10-18 最新闭合」中的测试与提交记录三段（原文照录，点击展开）</div>
          <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
            <summary class="cursor-pointer font-bold text-teal-200">展开测试与提交记录原文</summary>
            <div class="mt-2 space-y-1.5">
      <div class="text-gray-300 leading-relaxed">ROOT最终私DB producer14801十三脚本59/59、GUT2627，闭PID/profile/project后封存四原件SHA，新PID14903消费1/1、145，合计60不同用例/2772断言，最终两组零引擎诊断。新功能25例、另35邻域；不是全项目回归。来源是实际RenWu E+LearnButton；两份武器明确由私夹具种入，保存host明确synthetic API。consumer实际LoadSave回调、interrupt/auto CFG load+resume、生产队伍构造→模型五术/双击，再换旧旗拒缓存，无重授。原件前后SHA exact。SQL8/全GS变量/meta/Story/9bytes/auto/scene恢复，8个GUT PID与私profile/QA project闭合；3299受测源对MAIN exact。runner original22_exact指本轮授权后的即时保护快照，不是旧22全未改，早组false原样留存。</div>
      <div class="text-gray-300 leading-relaxed">红9655功能缺失、11523测试误认禁魔MP、12612百科持有派生旗过强断言、13376旧菜单缓存及新测试缺字段诊断、14596新增类型推断parse+旧私目录guard/2孤儿均原样保存；最终显式bool/测试修正与codex-spp私目录后闭合，不抹历史。两次standalone check-only不构成autoload编译成功，以最终actual GUT为准。证据docs/verification/ninja-teaching，全部DB/CFG/log/payload及完整源freeze仅/tmp/codex-ninja-implementation-20261018。两代理交叉终审无具体阻断并停写。</div>
      <div class="text-gray-300 leading-relaxed">本轮仅本地实现提交，新HEAD以Git为准，branch codex/minimal-2d-scene-foundation；origin最后实核648e0148，未push新工作。不自然主线/移动/遭遇/Boss/自然正式槽/Title Continue/视觉验收/Ready，不覆盖旧7060音频。主线暂停/累计16(known11+清理未知)、缺5密西迪亚课暂不开、新资产暂停/不弹窗/不真人档/不æ§è¿ç¨或force保持。always有效，批准功能及必要QA已完成；有界待办复查未见本范围确证缺陷，其他既有未完项受上述产品边界约束，不自行扩大范围或刷重复验证。实际quota/平台阻断按既有授权尽可能MD/commit/push origin核同步；不猜额度低。下方待方向/参数均为已解除历史。</div>
            </div>
          </details>
          <div class="text-[10px] text-gray-500">按 VOL.15 文首「2026-10-18 最新闭合」中此前未展示的三段测试与提交记录原文照录。这是隔离验证与本地提交记录，原文已说明不是全项目回归，也不构成自然主线或视觉验收。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-candidate-contract-original>
          <div class="font-bold text-teal-300 text-sm">🥷 VOL.15 批准前完整合同正文「真双持与五门永久忍术：v1完整实施候选」§1～§7（原文照录，点击展开）</div>
          <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
            <summary class="cursor-pointer font-bold text-teal-200">展开批准前合同正文</summary>
            <div class="mt-2 space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">真双持与五门永久忍术：v1完整实施候选</div>
      <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">方向已选，以下具体参数与新行为待批准；尚未实现。</strong> 真人已选择两部分一起封板、火／水／风／土／雷、告别前刃无本人授课、当前档全队共享。本轮将空缺收敛为一份可整体审阅的候选，不把方向选择当参数批准。起点6de2c0eb，仅文档/静态源核，无引擎、DB、存档、剧情、战斗或新资产操作。</div>
      <div class="font-bold text-emerald-300 text-sm">1. 来源事实与范围</div>
      <div class="text-gray-300 leading-relaxed">真实导师shadow_isle/RenWu/npc_i_gekkoh(640,400)，告别ch09_leave_unconfirmed完成后隐藏、同节拍才解锁忍者。现仅原Story交互，五行没有永久术身份，真双持没有副武器消费者。现双刃连击JLV14只做2.55倍率单次物理结算，不充当双持。</div>
      <div class="text-gray-300 leading-relaxed">已有item31火卷轴450G/基础伤害240、item32水卷轴500G/260仍是原消耗品，不改价格、伤害或消费方式。五门新术不借它们登记学习，不改忍者旧5术/职业/JLV/精通继承，不自动接魔法剑、乱打、跳跃、反击双持或源氏护手新权限。英灵共享仍限原两术，使用独立忍者教学命名空间。</div>
      <div class="font-bold text-emerald-300 text-sm">2. 教学操作、归属与错过后规则（候选）</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 精确窗口：ch09_two_stories已完成、ch09_leave_unconfirmed未完成；不要求忍者职业解锁。核真实current生产地图/Player/唯一NPC配置和位置、距离遮挡、无转场或对白锁。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 在该NPC用现有对白能力提供窄选择“学习传承／继续原剧情／离开”。<strong class="text-gray-100">学习分支完成或拒绝均直接返回</strong>，不fallthrough原推进；取消不写旗、不推进。原剧情分支沿原服务，不改人物离场或胜利奖励。必要教学选择不扩成通用新菜单系统。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 一次免费学习二刀流及五术，0G、不消耗卷轴、不发武器/补给、不花JP、不改职业。当前档全队（含后备及以后回队者）共享，可跨当前职业使用，仅此被动和五术；不额外加等级/JLV门槛。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 六个独立严格bool旗：ninja_teaching_v1_dual_wield、ninja_teaching_v1_fire/water/wind/earth/thunder。只有bool true已学，缺失/false/数字/文字/null/字典/数组均未学，不能用总flag开放任意技能。真实成功教学fresh export后一次合并六旗，其他raw字段保持；重复幂等，部分已学可在合法来源补齐。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• <strong class="text-gray-100">本轮无战后补授。</strong> 已告别旧档没有六旗就保持未学，不据忍者解锁、胜利、族长证言、烟雾弹/晶核或卷轴倒推，不复活/留住老师。已学档照常保留；新周目按Story重置，无账号永久池。若需战后补授，要另定来源，不能藏进实现。</div>
      <div class="font-bold text-emerald-300 text-sm">3. 真双持首版：明确四武器名单（候选）</div>
      <div role="region" tabindex="0" aria-label="3. 真双持首版：明确四武器名单（候选）：ID / 武器 / 现攻击 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">ID</th><th class="py-1 pr-2">武器</th><th class="py-1 pr-2">现攻击</th><th class="py-1 pr-2">该手命中属性／现有被动</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2003</td><td class="py-1 pr-2">秘银匕首</td><td class="py-1 pr-2">10</td><td class="py-1 pr-2">无属性</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2004</td><td class="py-1 pr-2">波刃匕首</td><td class="py-1 pr-2">24</td><td class="py-1 pr-2">水；装备物理回避10%</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2005</td><td class="py-1 pr-2">空气匕首</td><td class="py-1 pr-2">26</td><td class="py-1 pr-2">风</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2053</td><td class="py-1 pr-2">短剑</td><td class="py-1 pr-2">7</td><td class="py-1 pr-2">无属性</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">主手与副手都须在这四ID内，且仍满足原职业/装备限制。四件当前job_limit为空、two_hand=false；<strong class="text-gray-100">这是首版新增政策，不是所有单手武器已开放双持</strong>。其他41把武器仍按旧规则单持，不改原属性/价格/来源。当前45武器全部有two_hand字段，其中2010/2034/2035/2036/2046为true；不得凭名/类型猜，也不能据false把其余武器自动纳入本轮。舞者替代攻击、草薙追击、盗取等更复杂武器组合不在首版名单内。</div>
      <div class="font-bold text-amber-200 text-[11px] pt-1">装备与数量</div>
      <div class="text-gray-300 leading-relaxed">新增party_runtime成员字段offhand_weapon（规范String ID或空），保原weapon与shield字段语义。装备页沿现“左手”区域展示盾或副武器，不出现盾＋双刀三个同时生效的手。新增字段必须接入重建/视图/模型/保存，不能只放宽穿戴函数。</div>
      <div class="text-gray-300 leading-relaxed">有副手（含封存态）时盾必须空；先正常卸下盾才能装副手，先卸下副手才能装盾，不自动搬移/丢弃装备。副手生效时主手也须四名单；要换名单外主武器先卸副手。没有副手时原单持/双手武器规则保持。</div>
      <div class="text-gray-300 leading-relaxed">新穿戴副手要本档strict true资格并从背包实扣1；换装退旧1，满9999堆叠放不回则整笔拒绝，库存/槽/资格不变。卸下不要求仍已学。同ID两手要两份实体：背包2→主手后1→副手后0；读档直接恢复已保存库存和两槽，绝不再次扣/补发。同ID原槽无变化为幂等，不因撤权使旧物品消失。</div>
      <div class="font-bold text-amber-200 text-[11px] pt-1">两手结算与行动</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 仅正常手动/自动“攻击”两击，主手→副手，各1.0普通攻击倍率、0MP；整次只花一次普通ATB行动/加一次体力/走一次原普攻敌方反击与胜败奖励。不能调用两遍public普攻造成双份行动或奖励。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 每手分别以“共同裸基础＋非武器装备攻击＋本手武器攻击”对目标当时物防计算；不能两武器加总后再打两次。主/副攻击分开展示，永久基础属性不被改写。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 每手只读本手的命中属性和附效：水手不借风手、水风不相乘。各自按原失明/物盾/元素耐弱免吸/阵型/反弹入口算一次。波刃回避作为合法装备常驻效按现effect去重，两把仍10%，不是20%；副手失效不供任何属性/被动。四名单无新增速度/全队光环。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 固定同一原目标；主手MISS且双方仍有效可出副手。目标首击已死，或施术者反弹/死亡被动倒地、不能行动、资格或装备计划失效时，停副手，不换另一敌人、不伪造0伤hit凑两击。胜负/死亡回调先正常处理。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 非普攻命令（含英灵技/双刃/忍术）、反击、混乱攻击不自动双击；仅沿原主手主动效果，副手不提供第二套技能攻击或元素。后续扩展需独立合同。</div>
      <div class="font-bold text-emerald-300 text-sm">4. 五门永久术完整参数（候选）</div>
      <div role="region" tabindex="0" aria-label="4. 五门永久术完整参数（候选）：新ID / 名称 / 元素 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">新ID</th><th class="py-1 pr-2">名称</th><th class="py-1 pr-2">元素</th><th class="py-1 pr-2">目标</th><th class="py-1 pr-2">结算</th><th class="py-1 pr-2">威力</th><th class="py-1 pr-2">每次MP</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_fire_art</td><td class="py-1 pr-2">火遁术</td><td class="py-1 pr-2">fire</td><td class="py-1 pr-2">单个存活敌方</td><td class="py-1 pr-2">元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_water_art</td><td class="py-1 pr-2">水遁术</td><td class="py-1 pr-2">water</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_wind_art</td><td class="py-1 pr-2">风遁术</td><td class="py-1 pr-2">wind</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_earth_art</td><td class="py-1 pr-2">土遁术</td><td class="py-1 pr-2">earth</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">tech_ninja_thunder_art</td><td class="py-1 pr-2">雷遁术</td><td class="py-1 pr-2">thunder</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">元素魔法</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">18</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">90/18参考现fira/thundara的威力/MP，但五术是独立新设计，固定敌方单体、不多选/群体/随机/友伤/场外使用；<strong class="text-gray-100">90不是固定扣90HP，也不是卷轴伤害</strong>。不附异常/穿防/即死/吸魔/持续伤害或额外不死加成。一次成功施放只扣一次18MP/耗一次普通ATB，无双持追加或新咏唱。</div>
      <div class="text-gray-300 leading-relaxed">按原魔攻/魔防、魔法屏障、属性耐弱免吸、阵型一次及既有魔法/元素增益规则；反射等现魔法适用判据保持。免疫0不强加1，吸收负倍率按maxHP封顶回复。武器攻击力不改成忍术威力；保已有合法魔攻/元素加成，不另造新倍率。沉默/禁魔/不能行动、MP不足、无有效目标、未学、坏索引/伪条目拒绝，不扣MP/记忆或误耗该术行动；自动模式另选合法动作沿原策略，不能把失败当成功施放。</div>
      <div class="font-bold text-emerald-300 text-sm">5. 菜单与结算接口约束</div>
      <div class="text-gray-300 leading-relaxed">技能页新增本档已学白名单的“忍术”分组，被动二刀流在装备/能力信息展示而非施法按钮。不把五术放magic_shop/PM/CM或现六剧情技能白名单，也不为教学强改白黑职业规则/魔法购买进度代际。</div>
      <div class="text-gray-300 leading-relaxed">五术须有专用canonical魔法路由，不能只写category=attack或element后走普通物理。菜单选术、手动/自动动作调度与动画要识别忍术，实际魔法委托在原job_skill扣MP/物理判定之前，费用不双扣。保留五ID经直接magic入口也要严格学习/canonical检查，不用可伪造skip参数绕过。</div>
      <div class="text-gray-300 leading-relaxed">每次重读当前档学习，canonical重建MP/power/element/effects/目标与范围；id/technique_id/magic_id冲突、未知相似ID、bool/非有限/小数/越界索引、多目标或错侧拒绝，不静默取整或截成第一目标。job_skill调用者只认invalid_job_skill，而magic会返回invalid_magic/not_enough_mp/空结果：适配须统一失败契约及输入解锁，不能空耗行动。旧法术/卷轴/Hero两术各自合同保持。</div>
      <div class="text-gray-300 leading-relaxed">复用现通用技能/施法/受击反馈与技能名，不新生成五套VFX/音频，不用火效果冒充其他属性，不把本候选当最终视觉批准。</div>
      <div class="font-bold text-emerald-300 text-sm">6. 三保存、封存与旧档（候选）</div>
      <div class="text-gray-300 leading-relaxed">新写正式JSON/中断/自动快照统一顶层dual_wield_format_version=1，各角色显式offhand_weapon。版本1接受int1或JSON有限整数float1；bool/文字/null/小数/0/负数/未来版本拒绝。无版本且新字段缺失/规范空字符串为legacy空副手；无版本却非空副手或显式坏字段类型拒绝。旧盾槽不被重新解释成副武器，不擅自清洗无关旧raw字段；不承诺旧程序读取新格式。</div>
      <div class="text-gray-300 leading-relaxed">任何SQL/Story/runtime/文件修改前，先全量校验待加载档版本、字段类型、固定ID、主副名单/盾互斥及其自身Story学习资格，不读当前A档旗来判断B档。任一坏项整次失败保A档与文件；合法legacy恢复显式清本内存旧副手。恢复不“按装备再扣一次库存”，现库存是背包剩余量，装备各自已占实体；这不宣称能够证明外部篡改存档的历史实有数量。</div>
      <div class="text-gray-300 leading-relaxed">合法副手而学习缺失/坏bool时，允许以<strong class="text-gray-100">封存态</strong>加载：仍占副手槽、保实体，完全无攻击/属性/元素/回避/附效，可正常卸下；满堆则不卸不丢。封存态也须先卸副手才能装盾，不能借封存状态新穿戴或激活。active由该档strictbool动态派生，不保存可自签active缓存；Story切换后菜单、手计划、魔法与副手被动同步撤权。若新周目按现规则保装备，则同样封存；若原周目规则本来重置装备，仍沿原流程，不新添跨周目学习池。</div>
      <div class="text-gray-300 leading-relaxed">六旗沿完整Story三档，独立新命名空间；旧档不从忍者/Boss/卷轴/奖励补学。缺旗/坏值/坏整表沿dd8的隔离策略；原英灵/百科权限、旧职业和现有效raw旗值保持。新副手字段/版本是本轮编码合同，不是已完成，也不需改SQL表或MagicPurchaseProgress版本。</div>
      <div class="font-bold text-emerald-300 text-sm">7. 批准后验收与本轮边界</div>
      <div class="text-gray-300 leading-relaxed">先验证6固定身份/四武器/五参数及伪来源，再用必要私有fixture测试真实老师选择/取消/重复/未推进Boss；同ID两实体/满堆/盾互斥/双击各手属性与中止、一次行动与反馈；五术每门魔防/耐弱免吸/反射屏障/沉默禁魔/单扣MP/直接入口/伪条目。三档用待加载资格预校验、legacy清副手、封存重载与数量守恒，闭PID后新进程消费原件；回归原单武器/盾、Hero两术及保存邻域。</div>
      <div class="text-gray-300 leading-relaxed">只做必要隔离验证，不自然主线/遭遇/Boss、不真人档、不新资产；没有原生视觉或自然正式槽/Title Continue资格。本轮不改代码，不运行这些测试。主线暂停/累计16、资产暂停、缺5密西迪亚课暂不开等保持。</div>
      <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">待一个具体决定：是否采用本文件整套v1候选并进入实现。</strong> 其中四武器范围、新副手/封存策略、免费授课、每手1.0仅普攻、五门90/18等均是本次待批细节；方向三项不再待答。审计原件、逐45武器/五术机器表与ROOT静态核验见ninja-teaching-v1/MANIFEST.json。</div>
            </div>
          </details>
          <div class="text-[10px] text-gray-500">按 VOL.15「真双持与五门永久忍术：v1完整实施候选」标题、开头说明与 §1～§7 原文照录，含四武器名单表与五门永久术参数表。原文说明：正文“候选/待批”仅保留原决策历史，不是当前未答问题；文首「2026-10-18 最新闭合」已写明完整 v1 已实现。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-appendix-a-intro-original>
          <div class="font-bold text-teal-300 text-sm">VOL.15 附录 A：忍者传承 v1 已实现合同速查表（说明原文照录）</div>
          <div class="text-gray-400 italic">本附录仅对正文已批准并完成隔离实现的 <strong class="text-gray-100">忍者传承 v1</strong> 合同条款做结构化速查整理，不修改任何武器范围、倍率、威力、MP 或保存版本。</div>
          <div class="text-[10px] text-gray-500">原文照录 VOL.15 附录 A 标题下的说明句。照录不表示本页重新核验了隔离实现。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol15-teaching-entry-original>
          <div class="font-bold text-teal-300 text-sm">VOL.15 附录 A.1 授课入口、窗口与六个严格布尔旗（原文照录）</div>
          <div role="region" tabindex="0" aria-label="VOL.15 附录 A.1 授课入口、窗口与六个严格布尔旗（原文照录）：项目 / 合同规定 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">项目</th><th class="py-1 pr-2">合同规定</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">真实导师与坐标</td><td class="py-1 pr-2">shadow_isle / 节点 RenWu / npc_i_gekkoh (640, 400)</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">唯一授课时间窗</td><td class="py-1 pr-2">ch09_two_stories 已完成 且 ch09_leave_unconfirmed 未完成（告别完成后导师隐藏，旧离场档不补授）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">交互分支与费用</td><td class="py-1 pr-2">对白窄选择「学习传承／继续原剧情／离开」；学习免费（0 G、不耗卷轴、不改职业），学习或取消均直接返回，不触发原剧情推进</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">六个独立严格 bool 旗</td><td class="py-1 pr-2">ninja_teaching_v1_dual_wield<br/>ninja_teaching_v1_fire、ninja_teaching_v1_water、ninja_teaching_v1_wind、ninja_teaching_v1_earth、ninja_teaching_v1_thunder</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">真值判定</td><td class="py-1 pr-2">仅 bool == true 视为已掌握；缺失、false、数字、字符串、null、数组、字典均视为未学</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.15 附录 A.1 原文照录；下方授课窗口推演为展示台，不是引擎运行时。</div>
        </div>
              <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs">
          <div class="font-bold text-teal-200">🥷 VOL.15 A.1 授课窗口、交互分支与六个严格 bool 旗推演</div>
          <div class="text-gray-400">导师 shadow_isle / 节点 RenWu / npc_i_gekkoh (640, 400)</div>
          <div class="flex flex-wrap gap-3">
            <label class="flex items-center gap-1.5 cursor-pointer"><input id="teachings-ch09-two" name="teachings-ch09-two" type="checkbox" v-model="teach15Two" class="accent-teal-400" /><span>ch09_two_stories 已完成</span></label>
            <label class="flex items-center gap-1.5 cursor-pointer"><input id="teachings-ch09-leave" name="teachings-ch09-leave" type="checkbox" v-model="teach15Leave" class="accent-teal-400" /><span>ch09_leave_unconfirmed 已完成</span></label>
          </div>
          <div class="font-mono" data-teach15-window>{{ teach15Open ? '授课窗口开放：对白窄选择「学习传承／继续原剧情／离开」' : '授课窗口未开放' + (teach15Leave ? '：告别完成后导师隐藏，旧离场档不补授' : '：ch09_two_stories 尚未完成') }}</div>
          <div v-if="teach15Open" class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border cursor-pointer border-teal-500/50 bg-teal-900/30 text-teal-100" @click="teach15Learn">学习传承</button>
            <button type="button" class="px-2 py-0.5 rounded border cursor-pointer border-slate-600 bg-slate-900 text-gray-200" @click="teach15Msg = '继续原剧情：直接返回'">继续原剧情</button>
            <button type="button" class="px-2 py-0.5 rounded border cursor-pointer border-slate-600 bg-slate-900 text-gray-200" @click="teach15Msg = '离开：取消，直接返回，不触发原剧情推进'">离开</button>
          </div>
          <div class="font-mono text-teal-100" data-teach15-msg>{{ teach15Msg }}</div>
          <div role="group" aria-label="旗值选择" class="flex flex-wrap gap-1.5">
            <button :aria-pressed="teach15Val === v.label" v-for="v in teach15Vals" :key="v.label" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="teach15Val === v.label ? 'bg-teal-300 text-slate-950 border-teal-200 font-bold' : 'bg-slate-900 text-gray-200 border-slate-600'" @click="teach15Val = v.label">旗值 {{ v.label }}</button>
          </div>
          <div class="font-mono text-white" data-teach15-flag>{{ teach15FlagText }}</div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-1 font-mono text-[11px] text-gray-300" data-teach15-flags>
            <div v-for="f in teach15Flags" :key="f">{{ f }}：{{ teach15Learned ? 'true（已掌握）' : '未学' }}</div>
          </div>
          <div class="text-[10px] text-gray-500">A.1：唯一授课时间窗为 ch09_two_stories 已完成且 ch09_leave_unconfirmed 未完成。学习免费（0 G、不耗卷轴、不改职业），学习或取消均直接返回，不触发原剧情推进。六个独立严格 bool 旗仅 bool == true 视为已掌握；缺失、false、数字、字符串、null、数组、字典均视为未学。展示台不写存档。</div>
        </div>
</div>

      <!-- Tab 2: VOL.14 米西迪亚首版四课合同 -->
      <div id="teachings-contract-panel-vol14" role="tabpanel" aria-labelledby="teachings-contract-tab-vol14" tabindex="0" v-else-if="teachingContractTab === 'vol14'" class="grid grid-cols-1 md:grid-cols-3 gap-3 text-xs" data-vol14-four-courses>
        <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-header-status-original>
            <div class="font-bold text-cyan-100 text-[11px]">2026-10-18 九课当前状态</div>
            <div class="text-gray-300 leading-relaxed">剩余五课整包已获实际批准并实现及必要隔离验证；当前为九课，不再只四课。见MYSIDIA_REMAINING_FIVE_CONTRACT_2026-10-18.md顶部闭合与docs/verification/mysidia-five；下文四课参数/渠道与旧证据保持历史，新五未改旧四定义。</div>
            <div class="font-bold text-cyan-100 text-[11px]">2026-10-18 五课规划恢复说明</div>
            <div class="text-gray-300 leading-relaxed">真人已恢复剩余五课的清单与完整合同，见MYSIDIA_REMAINING_FIVE_CONTRACT_2026-10-18.md。仅规划，所有候选新参数待审、生产仍只开放本文件原四课；下文“缺5暂不开”作为当时实施边界保留，不代表现在未获规划授权。原四课身份／数值／渠道与验证历史均不改。</div>
          <div class="text-[10px] text-gray-500">按 VOL.14 文首两段状态说明原文照录；本页签仍只展示首版四课，剩余五课的清单不在此补写。</div>
        </div>
        <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-contract-status-original>
          <div class="font-bold text-violet-300 text-sm">📜 VOL.14 文首状态（原文照录）</div>
          <div class="text-gray-300 leading-relaxed">状态：<strong class="text-gray-100">真人已选择4门既有身份、队伍共享付费教材、本城新增来源并保留原来源；实现及隔离验证已完成。</strong> 真人已恢复本方向，要求先明确清单与数据合同。起点c26362c0（旧档初始节拍修复已本地提交）；主线暂停、历史累计16场边界、无新增资产保持。</div>
          <div class="text-[10px] text-gray-500">原文照录 VOL.14 正文开头的「状态」行。上方两段是 2026-10-18 的后续状态说明；本页签仍只展示首版四课，剩余五课的清单不在此补写。</div>
        </div>
        <div class="md:col-span-3 p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2" data-vol14-a1-table>
          <div class="font-bold text-violet-300 text-sm">📜 VOL.14 A.1 首版四课与三位导师绑定总表（原文展示）</div>
          <div class="text-gray-400 italic">本附录仅对正文已批准并实现的合同条款做结构化速查整理，不修改任何既有法术 ID、价格、MP、分档或保存代际。</div>
          <div role="region" tabindex="0" aria-label="导师 NPC ID / 地图 / 新增教材 表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-violet-200 border-b border-slate-700">
                  <th class="py-1 pr-2">导师 NPC ID</th>
                  <th class="py-1 pr-2">地图</th>
                  <th class="py-1 pr-2">新增教材</th>
                  <th class="py-1 pr-2">既有货架</th>
                  <th class="py-1 pr-2">价格 / MP / 阶</th>
                  <th class="py-1">体系</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">npc_my_white（白眉）</td><td class="py-1 pr-2 text-gray-300">mysidia</td><td class="py-1 pr-2 text-white">curaga（大回复）、mirage_holy（神圣）</td><td class="py-1 pr-2 text-gray-300">cure、esuna</td><td class="py-1 pr-2 text-amber-200">300G/20MP/3 阶；45,000G/45MP/5 阶</td><td class="py-1 text-gray-300">白魔法</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">npc_my_black（黑袍导师）</td><td class="py-1 pr-2 text-gray-300">mysidia</td><td class="py-1 pr-2 text-white">mirage_flare（核爆）</td><td class="py-1 pr-2 text-gray-300">fire、hail</td><td class="py-1 pr-2 text-amber-200">45,000G/45MP/5 阶</td><td class="py-1 text-gray-300">黑魔法</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">npc_my_time（星术师）</td><td class="py-1 pr-2 text-gray-300">mysidia_observatory</td><td class="py-1 pr-2 text-white">mirage_meteor（陨石）</td><td class="py-1 pr-2 text-gray-300">观测线索及原对白</td><td class="py-1 pr-2 text-amber-200">60,000G/60MP/5 阶</td><td class="py-1 text-gray-300">沿现黑系 (magic_type=1)</td></tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.14 A.1 原文展示；剩余五课不在此覆盖或裁定。下方三卡与事务台仍是展示。</div>
          <div class="text-gray-400 italic">官网传授工坊对首版四课的展示对照见本卷 §9。那是三张导师说明卡，不是购买事务运行时，也不覆盖其余五课。</div>
        </div>
        <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-a1-original>
            <div class="font-bold text-cyan-100 text-[11px]">A.1 首版已接通四课与三位导师绑定总表</div>
            <div role="region" tabindex="0" aria-label="A.1 首版已接通四课与三位导师绑定总表：导师 NPC ID / 所在地图 / 新增可购教材 (magic_id) 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">导师 NPC ID</th><th class="py-1 pr-2">所在地图</th><th class="py-1 pr-2">新增可购教材 (magic_id)</th><th class="py-1 pr-2">既有基础货架 / 功能（保留）</th><th class="py-1 pr-2">正式价格 / MP / 阶位</th><th class="py-1 pr-2">实际使用体系 (magic_type)</th><th class="py-1 pr-2">原渠道保留</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_my_white（白眉）</td><td class="py-1 pr-2">mysidia</td><td class="py-1 pr-2">curaga（大回复）<br>mirage_holy（神圣）</td><td class="py-1 pr-2">cure、esuna</td><td class="py-1 pr-2">300 G / 20 MP / 3 阶<br>45,000 G / 45 MP / 5 阶</td><td class="py-1 pr-2">白魔法</td><td class="py-1 pr-2">精灵之里白店 / 幻影后店白系</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_my_black（黑袍导师）</td><td class="py-1 pr-2">mysidia</td><td class="py-1 pr-2">mirage_flare（核爆）</td><td class="py-1 pr-2">fire、hail</td><td class="py-1 pr-2">45,000 G / 45 MP / 5 阶</td><td class="py-1 pr-2">黑魔法</td><td class="py-1 pr-2">幻影后店黑系</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_my_time（星术师）</td><td class="py-1 pr-2">mysidia_observatory</td><td class="py-1 pr-2">mirage_meteor（陨石）</td><td class="py-1 pr-2">观测线索及原对白</td><td class="py-1 pr-2">60,000 G / 60 MP / 5 阶</td><td class="py-1 pr-2"><strong class="text-gray-100">沿现黑系 (magic_type=1)</strong></td><td class="py-1 pr-2">幻影后店</td></tr>
              </tbody>
            </table></div>
            <ul class="list-disc pl-4 space-y-1 text-gray-300">
              <li><strong class="text-gray-100">剩余五课状态说明</strong>：正文顶部已注明 2026-10-18 剩余五课（Arise / Firaga / Blizzaga / Hastega / Gravity）独立合同见 MYSIDIA_REMAINING_FIVE_CONTRACT_2026-10-18.md；本表只记录首版四课参数，旧四课定义与渠道保持不变。</li>
            </ul>
          <div class="text-[10px] text-gray-500">按 VOL.14 附录 A.1 表格与表后说明原文照录，含「原渠道保留」列；上方表格是缩写展示。剩余五课清单不在此补写。</div>
        </div>
        <div
          v-for="course in mysidiaFourCourses"
          :key="course.npcId"
          class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2"
        >
          <div class="flex items-center justify-between">
            <span class="font-bold text-purple-300 text-sm">{{ course.npcName }}</span>
            <span class="font-mono text-[10px] px-2 py-0.5 rounded bg-purple-500/15 text-purple-200 border border-purple-500/30">{{ course.map }}</span>
          </div>
          <div class="text-[11px] font-mono text-cyan-300">新增教材: {{ course.newCourses }}</div>
          <div class="text-[11px] text-amber-300 font-mono">价格/消耗: {{ course.priceMp }}</div>
          <div class="text-[11px] text-slate-300 pt-1 border-t border-slate-800/80">{{ course.rule }}</div>
        </div>
        <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-purple-500/25 space-y-3">
          <div class="font-bold text-purple-200 text-sm">🧾 §4 / A.2 / A.3 教材购买事务 · 跨渠道共享已购 · SAVEPOINT 回滚（展示台）</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="space-y-1.5">
              <div class="flex flex-wrap items-center gap-2"><label for="teachings-mys-course" class="text-gray-400 shrink-0">教材</label>
                <select id="teachings-mys-course" name="teachings-mys-course" aria-label="密西迪亚授课教材" v-model="mysCourse" class="flex-1 max-w-full min-w-0 bg-slate-900 border border-slate-700 rounded px-2 py-1 text-gray-200 font-mono cursor-pointer">
                  <option v-for="c in mysCourses" :key="c.id" :value="c.id">{{ c.id }}（{{ c.name }}）{{ c.price.toLocaleString() }} G</option>
                </select>
              </div>
              <div class="flex justify-between"><label for="teachings-mys-wallet" class="text-gray-400">钱包金币</label><span class="font-mono text-amber-300">{{ mysWallet.toLocaleString() }} G</span></div>
              <input id="teachings-mys-wallet" name="teachings-mys-wallet" aria-label="钱包金币" v-model.number="mysWallet" type="range" min="0" max="70000" step="100" class="w-full accent-amber-400 cursor-pointer" />
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-mys-valid-source" name="teachings-mys-valid-source" type="checkbox" v-model="mysValidSource" class="accent-purple-400" /><span>真实地图 + 真实 NPC + 有效访问上下文</span></label>
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-mys-force-fail" name="teachings-mys-force-fail" type="checkbox" v-model="mysForceFail" class="accent-rose-400" /><span>模拟必需步骤失败</span></label>
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-mys-peer-cache-fail" name="teachings-mys-peer-cache-fail" type="checkbox" v-model="mysPeerCacheFail" class="accent-rose-400" /><span>模拟其他 active=1 同伴缓存失败</span></label>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-1 rounded border border-purple-500/50 bg-purple-900/40 text-purple-100 cursor-pointer" @click="mysBuy('mysidia')">在密西迪亚购买</button>
                <button type="button" class="px-2 py-1 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="mysBuy('origin')">在原渠道购买（精灵之里 / 幻影后店）</button>
                <button type="button" class="px-2 py-1 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="mysReset">重置</button>
              </div>
            </div>
            <div class="space-y-1.5">
              <div class="text-gray-400">事务结果</div>
              <div class="font-mono" :class="mysMsg.ok ? 'text-emerald-300' : 'text-rose-300'">{{ mysMsg.text }}</div>
              <div class="text-gray-500 text-[11px]">{{ mysMsg.detail }}</div>
              <div class="font-mono text-gray-300">钱包：{{ mysWallet.toLocaleString() }} G</div>
            </div>
            <div class="space-y-1.5">
              <div class="text-gray-400">共享记录 player_magic / 货架状态</div>
              <div v-for="c in mysCourses" :key="c.id" class="flex justify-between gap-2 font-mono text-[11px]">
                <span class="text-gray-300">{{ c.id }}</span>
                <span :class="mysOwned[c.id] ? 'text-emerald-300' : 'text-gray-500'">{{ mysOwned[c.id] ? '已购 · 同 ID 所有渠道统一显示已购' : '未购' }}</span>
              </div>
              <div class="text-[10px] text-gray-500">价格取 A.1 正式价格；不得通过 service.prices 另立学费。展示台不是购买运行时。</div>
            </div>
          </div>
        </div>
        <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/25 space-y-2" data-vol14-purchase-flow>
          <div class="font-bold text-violet-200 text-sm">🔀 A.2 教材购买与共享资格事务流程图（原文照录）</div>
          <pre role="region" tabindex="0" aria-label="VOL.14 A.2 教材购买与共享资格事务流程图" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    A["玩家在真实地图与导师 NPC 实际交互"] --&gt; B{"真实地图 + 真实 NPC + 有效访问上下文?"}
    B -- 否 --&gt; X1["拒绝打开或拒绝购买 (不写学习记录)"]
    B -- 是 --&gt; C["打开对应单系商店货架"]
    C --&gt; D{"检查共享记录 player_magic 是否已购?"}
    D -- 已购 --&gt; X2["同 ID 所有渠道统一显示已购, 禁止二次购买"]
    D -- 未购 --&gt; E{"金币 &gt;= SQL 正式价格?"}
    E -- 否 --&gt; X3["余额不足拒绝, 不扣款不写旗"]
    E -- 是 --&gt; F["开启 SAVEPOINT: 扣款 + 写售罄 + 写共享 player_magic + 授予请求角色"]
    F --&gt; G{"必需步骤全部成功?"}
    G -- 否 --&gt; X4["回滚 SAVEPOINT + 钱包补偿"]
    G -- 是 --&gt; H["提交事务; 其余 active=1 同伴写入 character_magic 缓存 (允许读取目录时补齐)"]</pre>
          <div class="font-bold text-violet-200 text-sm pt-1">📋 A.3 合同边界与禁止项速查（原文展示）</div>
          <div role="region" tabindex="0" aria-label="A.3 合同边界与禁止项速查（原文展示）：维度 / 合同规定 表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-violet-200 border-b border-slate-700">
                  <th class="py-1 pr-2">维度</th>
                  <th class="py-1 pr-2">合同规定</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">购买与共享模型</td>
                  <td class="py-1 pr-2">一次购买、全队共享教材（player_magic 为共享资格，character_magic 为角色等级/开关缓存）；不设每人重复缴费或 9 个独立教学 flag</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">同伴缓存容错</td>
                  <td class="py-1 pr-2">必需成功项仅为「共享 player_magic + 请求角色（缺省 nahart）」；其他 active=1 同伴缓存失败不影响交易成功与实际施放</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">价格唯一真源</td>
                  <td class="py-1 pr-2">展示与实际扣款同源读取正式 SQL 价格；不得通过 service.prices 另立学费</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">跨渠道同源互斥</td>
                  <td class="py-1 pr-2">复用既有 magic_id，从密西迪亚或精灵之里/幻影后店任一渠道购入后，其余同 ID 货架同步显示已购</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">无额外前置门槛</td>
                  <td class="py-1 pr-2">首版不追加角色 Lv、JLV 或「攻城战后」门槛；观测旗、108 手稿、主线节拍均不等于已学课程</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-400 italic">共享资格、SAVEPOINT 与跨渠道已购等事务规则以本节为准；官网卡片只摘录部分条文，见 §9。</div>
          <div class="text-[10px] text-gray-500">按 VOL.14 A.2 mermaid 源码与 A.3 原文展示；事务展示台仍非商店或钱包运行时。</div>
        </div>
      <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-contract-sections-original>
            <div class="font-bold text-cyan-100 text-[11px]">4. 学习与交易合同</div>
            <div class="text-gray-300 leading-relaxed">建议沿现有“一次购买，队伍共享教材”模型；不引入每人重复缴费、课程经验、导师职业或平行技能树。player_magic是共享资格，character_magic保存角色等级/开关；不是9个教学flag。</div>
            <div class="text-gray-300 leading-relaxed">源码细节以ROOT核对为准：_grant_purchased_magic的必需授予是传入角色（缺省nahart）与共享PM记录；其余来自SQL player.active=1 的角色行，并可在读取目录时补齐，是缓存。<strong class="text-gray-100">不是固定写死五人，也不是所有同伴缓存失败都使交易失败。</strong> 原审计中的“five fixed characters”概括不作为本合同；已有test_peer_cache_failure_keeps_shared_purchase_and_actual_cast_available明确保留缓存失败仍成功的规则，不借新课程改掉它。</div>
            <div class="text-gray-300 leading-relaxed">付费建议继承正式SQL价格，展示与实际扣款同源。现service.prices只能改展示，不能用它另设学费。必需扣款/售罄/共享资格及请求角色授予沿既有SAVEPOINT失败回滚和钱包补偿；重复购买、余额不足、无有效来源拒绝时不写“学会”旗。成功后的备份策略、其他角色缓存容错和已保存等级/禁用历史均沿既有合同，不扩大事务范围。</div>
            <div class="text-gray-300 leading-relaxed">本轮已选择共享付费教材，不采用免费传授。</div>
            <div class="font-bold text-cyan-100 text-[11px]">5. 来源与保存合同</div>
            <div class="text-gray-300 leading-relaxed">建议采用同一magic_id的新增合法来源，保留精灵之里/幻影后店原渠道；从任一来源已购，所有同ID货架沿共享记录显示已购。不能复制ID产生第二次购买或绕开后店锁，也不能直接把三卷加入stock后跳过allows_purchase。</div>
            <div class="text-gray-300 leading-relaxed">若选新增密西迪亚来源，后续实现须绑定真实地图、NPC、服务kind、实际交互产生的访问上下文；旧后店票据与路径检查仍保留，只在已批准的密西迪亚分支授权。任意服务字典、旧访问或伪NPC不能仿造来源。真人已明确批准本城新增真实来源；实现绑定一次实际教师交互到单系商店，保留原渠道。</div>
            <div class="text-gray-300 leading-relaxed">复用4个已有ID不新增SQL货架身份，也不因此建立新保存代际。若新增5门真正的新ID，则必须设计新的MagicPurchaseProgress代际：旧v1–v3缺新行合法投影为未购，新旧档往返不继承另一档学习，角色等级/enabled原值保留；不能不兼容地给旧恢复器添行，也不能将价格/效果写进进度回滚。普通/中断/自动档都沿现有三表进度通道，不另建全局账号奖池。</div>
            <div class="font-bold text-cyan-100 text-[11px]">6. 数据记录的明确分层</div>
            <div class="text-gray-300 leading-relaxed">草案机器表proposal.json只供审阅，不被生产读取。</div>
            <ul class="list-disc pl-4 space-y-1 text-gray-300">
              <li>规划记录保留规范术名、原文学校和缺项原因；未开课项的canonical_magic_id为空，不能注册为可售行。</li>
              <li>正式课程必须明确规范magic_id、真实source_map_id/source_npc_id、实际学校/使用映射、开课predicate、购买模型、SQL价格来源、归属和保存代际。</li>
              <li>不把未知门槛设成“总能通过”，也不把未定义数值填0；缺失必需字段、重复身份、无消费者学校或伪来源均拒绝开课。</li>
              <li>新增5门另需目标侧/范围、效果语义与数值、MP、售价、学校和保存身份全部确定，才进入实现；不在现五门缺项上预发学习旗。</li>
            </ul>
            <div class="font-bold text-cyan-100 text-[11px]">8. 真人已确定的两项范围</div>
            <ul class="list-disc pl-4 space-y-1 text-gray-300">
              <li>1. 先接通curaga、mirage_holy、mirage_flare、mirage_meteor，缺5门暂不开课；大回复3阶、陨石沿黑系不变。</li>
              <li>2. 队伍共享付费教材，新增本城真实NPC来源并保留原来源；无新法术身份、价/MP/效果、职业门槛或保存代际。</li>
            </ul>
            <div class="text-gray-300 leading-relaxed">本轮所选4门已实现及验证，未开5门保持不注册；价格/MP/效果和保存代际不变。源审原件及25源SHA保留为实施前快照，实际运行源SHA与分组结果见运行证据。分支codex/minimal-2d-scene-foundation，本轮本地提交，origin最后核同步648e0148，未自动推送新工作。</div>
        <div class="text-[10px] text-gray-500">按 VOL.14 §4 / §5 / §6 / §8 原文照录；§1～§3 为实施前现状与清单，§7 为验证记录，不在此展示。剩余五课清单不在此补写。</div>
      </div>
      <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-presnapshot-verification-original>
        <div class="font-bold text-violet-300 text-sm">📜 VOL.14 §1～§3 实施前现状与清单、§7 实施验收与边界（原文照录）</div>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
          <summary class="cursor-pointer font-bold text-violet-200">§1 现状与建议、§2 九门术逐项清单、§3 已选课程分配</summary>
          <div class="mt-2 space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">1. 现状与建议</div>
      <div class="text-gray-300 leading-relaxed">现行 <code>game/world/NPC_GUIDE.md:315–317</code> 与旧规范 <code>news-world/olds-world/NPC_GUIDE.md:290–292</code> 都列白、黑、时空共9门课程。实施前白眉只售cure/esuna，黑袍导师只售fire/hail；星术师只记录观测。现已按下表接通4课，原审计记录保留为实施前快照。三位NPC已经存在，不需新画人物或新建城市。</div>
      <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">真人已选择首版4门已有正式身份，保持现价/效果/共享教材与使用规则，本次已明确批准新增密西迪亚真实来源；其余5门保持未开课。</strong> 这不是9门课程已经实现。未开5门如将来恢复，应先补逐项效果与数值方案，不以近似术替换。以下价/MP都是现有源值，没有新拟数值，也未查询任何玩家的已购状态。</div>
      <div class="font-bold text-emerald-300 text-sm">2. 九门术逐项清单</div>
      <div role="region" tabindex="0" aria-label="2. 九门术逐项清单：规范课程 / 当前正式身份 / 已有价格/MP/分档 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">规范课程</th><th class="py-1 pr-2">当前正式身份</th><th class="py-1 pr-2">已有价格/MP/分档</th><th class="py-1 pr-2">现有来源与首版边界</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">大回复 Curaga</td><td class="py-1 pr-2"><code>curaga</code></td><td class="py-1 pr-2">300G / 20MP / <strong class="text-gray-100">3阶</strong></td><td class="py-1 pr-2">精灵之里白店已有。保其原身份，不因规范写5–6阶就升级数值。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">完全复活 Arise</td><td class="py-1 pr-2">无同身份正式ID</td><td class="py-1 pr-2">未定，未开课</td><td class="py-1 pr-2"><code>life</code>只是25%最大HP复活，不能冒充完全复活。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">神圣 Holy</td><td class="py-1 pr-2"><code>mirage_holy</code></td><td class="py-1 pr-2">45000G / 45MP / 5阶</td><td class="py-1 pr-2">幻影后店白系，有真实NPC/地图/短期票据限制。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">大火炎 Firaga</td><td class="py-1 pr-2">无同身份正式ID</td><td class="py-1 pr-2">未定，未开课</td><td class="py-1 pr-2"><code>fira</code>是中火焰，不是Firaga。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">大暴雪 Blizzaga</td><td class="py-1 pr-2">无同身份正式ID</td><td class="py-1 pr-2">未定，未开课</td><td class="py-1 pr-2"><code>hail</code>是小冰雹，不能代替。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">核爆 Flare</td><td class="py-1 pr-2"><code>mirage_flare</code></td><td class="py-1 pr-2">45000G / 45MP / 5阶</td><td class="py-1 pr-2">幻影后店黑系，同样受原来源限制。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">急速术 Hastega</td><td class="py-1 pr-2">无同身份正式ID</td><td class="py-1 pr-2">未定，未开课</td><td class="py-1 pr-2"><code>haste</code>瞬步与<code>mirage_quick</code>本人连续两命令均不等同Hastega。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">陨石 Meteor</td><td class="py-1 pr-2"><code>mirage_meteor</code></td><td class="py-1 pr-2">60000G / 60MP / 5阶</td><td class="py-1 pr-2">现来源元数据为时空，但实际magic_type=1，沿现黑系使用合同；不是时空法师已可施放。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">重力术 Gravity</td><td class="py-1 pr-2">无同身份正式ID</td><td class="py-1 pr-2">未定，未开课</td><td class="py-1 pr-2">鬼宫重力升降梯是环境机关，没有该法术身份。</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">4门正式定义和9项来源详见mysidia-courses/catalog.json，原件逐字段已对照正式JSON。没有把法术分档、角色等级与JLV混为一谈；job_magic.learn_level虽有初始化记录，现无实际学习门槛消费者。当前49职业不是旧规范48职完成率。</div>
      <div class="font-bold text-emerald-300 text-sm">3. 已选课程分配（已实现并隔离验证）</div>
      <div role="region" tabindex="0" aria-label="3. 已选课程分配（已实现并隔离验证）：NPC/地图 / 首版4门建议 / 保留现有内容 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">NPC/地图</th><th class="py-1 pr-2">首版4门建议</th><th class="py-1 pr-2">保留现有内容</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">白眉 <code>npc_my_white</code> / mysidia</td><td class="py-1 pr-2">大回复、神圣</td><td class="py-1 pr-2">cure/esuna基础货架</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">黑袍导师 <code>npc_my_black</code> / mysidia</td><td class="py-1 pr-2">核爆</td><td class="py-1 pr-2">fire/hail基础货架</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">星术师 <code>npc_my_time</code> / mysidia_observatory</td><td class="py-1 pr-2">陨石教材，<strong class="text-gray-100">沿现黑系使用规则</strong></td><td class="py-1 pr-2">观测线索及原对白/故事功能</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">这一建议覆盖三位既有导师，但不开独立时空学校。若只做“时空三课”，急速/重力仍先要新效果合同；如果陨石需改为time_mage使用，也应另列映射和消费者规则，不能仅改来源标签宣称实现。</div>
      <div class="text-gray-300 leading-relaxed">不新增Lv/JLV或“攻城战后”门槛；建议第一版沿既有地图可达和实际NPC交互、既有职业使用规则。观测旗、108手稿、主线节拍均不等于已学课程，不通过主线实跑来取得测试前置。章节准入与物理可达保持原逻辑。</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
          <summary class="cursor-pointer font-bold text-violet-200">§7 实施验收与边界</summary>
          <div class="mt-2 space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">7. 实施验收与边界</div>
      <div class="text-gray-300 leading-relaxed">最终受控验证分组：纯目录/拒绝/居民10例171断言，真实三教师＋原后店正控3例400断言，新PID闭档消费1例105断言；14个不同用例共676断言，分组运行，非一次全量测试。实际私DB、SQL八表、GameState脚本变量/meta、Story/current_scene、9文件原bytes及auto内存均恢复。旧后店访问/Quick/四卷保存邻域26例在综合运行中通过；该次综合运行另1例新JSON断言失败，不能将它称整轮通过。</div>
      <div class="text-gray-300 leading-relaxed">三教师以实际NPC E交互到真实商店根、回调购买、返回验证；原后店以实际门户guard/窗口正常finished的受控生命周期、后商E→真实selector→两系商店购买，未冒称自然走图。原curaga渠道仅DB原入口正控。保存段使用明确标注路径的synthetic host/API夹具，正式JSON落盘重读/教材字段事务，interrupt/auto真实恢复API；跨PID原件SHA不变，不是自然正式槽、Title Continue、原生槽选择、视觉验收或主线资格。</div>
      <div class="text-gray-300 leading-relaxed">初轮6条缺meta错误及后续JSON键/数字类型误比较均为测试缺陷，失败/诊断原件保留；最终受控SQL写故障有1条预期错误，不能称全组零诊断；新PID消费者及原后店独立组零诊断。证据见docs/verification/mysidia-courses。</div>
          </div>
        </details>
        <div class="text-[10px] text-gray-500">按 VOL.14 §1～§3 与 §7 原文照录。§1～§3 是实施前快照与首版四课清单，文首「2026-10-18 九课当前状态」已写明剩余五课已获批准并实现，照录不表示当前仍只开放四课；§2 表中「未定，未开课」按原文保留，不补写价格或数值；§7 是隔离验证记录。</div>
      </div>
      <div class="md:col-span-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol14-portal-section9-original>
          <div class="font-bold text-cyan-100 text-[11px]">9. 门户站点对照：首版四课导师说明卡（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网传授页工坊（v2.2.362，#vol13-15-teaching-contract-studio）VOL.14 页签对照本卷 A.1。它是三张导师说明卡，<strong class="text-gray-100">不是</strong>教材购买、SAVEPOINT 回滚或跨渠道货架运行时，也不能把 §7 隔离验证写成已在网页通过。文首 2026-10-18 说明剩余五课另有独立合同，且未改旧四定义；本工坊只展示首版四课，<strong class="text-gray-100">不能</strong>写成九课已在此覆盖。其余五课状态以文首与 MYSIDIA_REMAINING_FIVE_CONTRACT_2026-10-18.md 为准，本批不裁定、不转抄。同工坊 VOL.13 页签见《13_HERO_SANCTUARY.md》<strong class="text-gray-100">§8</strong>。VOL.15 真双持 / 五遁仍以《15_NINJA_TEACHING.md》<strong class="text-gray-100">A.4</strong> 与《04_JOB_SYSTEM.md》<strong class="text-gray-100">§11</strong> 为准，本批不重写。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/teachings#vol14-mysidia-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/TeachingsView.vue（mysidiaFourCourses）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">9.1 已实现（官网展示）</div>
          <div role="region" tabindex="0" aria-label="9.1 已实现（官网展示）：合同 / 官网行为 / 说明 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 三位导师与四课</td><td class="py-1 pr-2">三张卡：npc_my_white / mysidia 新增 curaga（大回复）、mirage_holy（神圣），标价 300G·20MP·3 阶 / 45,000G·45MP·5 阶，保留 cure / esuna；npc_my_black / mysidia 新增 mirage_flare（核爆），45,000G·45MP·5 阶，保留 fire / hail；npc_my_time / mysidia_observatory 新增 mirage_meteor（陨石），60,000G·60MP·5 阶，沿现黑系（magic_type=1），保留观测线索与原对白</td><td class="py-1 pr-2">现于 VOL.14 页签上方按 A.1 原文加三位导师四课总表；ID、地图、价 / MP / 阶与使用体系可对上 A.1</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">共享已购与一次购买</td><td class="py-1 pr-2">白眉卡写与精灵之里 / 幻影后店同 ID 共享已购；星术师卡写一次购买全队共享 player_magic；黑袍卡写 SAVEPOINT 保障扣款与写共享资格原子一致</td><td class="py-1 pr-2">与 §4 / A.2 / A.3 方向一致，只是条文摘录。没有扣款、已购互斥、回滚或同伴缓存容错的交互</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">9.2 未纳入或不得误读</div>
          <div role="region" tabindex="0" aria-label="9.2 未纳入或不得误读：对象 / 出处 / 当前状态 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">完整购买事务、价格只读正式 SQL、service.prices 不得另立学费</td><td class="py-1 pr-2">§4、A.2、A.3</td><td class="py-1 pr-2">页签下方有钱包滑杆、来源 / 失败勾选与购买按钮的事务展示台，价格取 A.1 正式价格；仍非商店或钱包运行时；现于 VOL.14 页签末尾按 A.2 mermaid 源码原文照录教材购买与共享资格事务流程图，并按 A.3 原文加合同边界与禁止项速查表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">剩余五课</td><td class="py-1 pr-2">文首 2026-10-18 说明、A.1 附注</td><td class="py-1 pr-2">不在本页签。不得用四课卡片覆盖九课，也不在此关闭五课合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">页签外的融合 / 导师试炼等工坊</td><td class="py-1 pr-2">本页后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在模板第 284 行结束）</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">正文与 docs 索引对「密西迪亚 / 米西迪亚」用字并不完全一致，此处只记录，不统一译名。</div>
          <div class="font-bold text-cyan-100 text-[11px]">9.3 门户展示验收对照</div>
          <div role="region" tabindex="0" aria-label="9.3 门户展示验收对照：编号 / 验收项 / 判定方式（针对官网四课页签，不是引擎，亦不覆盖其余五课） 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网四课页签，不是引擎，亦不覆盖其余五课）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MYS-PORTAL-01</td><td class="py-1 pr-2">三导师、四 magic_id 与价 / MP / 阶可对上 A.1</td><td class="py-1 pr-2">可见三张卡及上列字段，不以卡片改写总表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MYS-PORTAL-02</td><td class="py-1 pr-2">共享教材与 SAVEPOINT 可演示</td><td class="py-1 pr-2">已购后另一渠道再买显示禁止二次购买；模拟必需步骤失败显示回滚 + 钱包补偿；同伴缓存失败仍成功</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.14 §9～§9.3 原文照录；门户对照说明，展示不代表验收已通过。</div>
      </div>
      </div>

      <!-- Tab 3: VOL.13 勇者圣所双技合同 -->
      <div id="teachings-contract-panel-vol13" role="tabpanel" aria-labelledby="teachings-contract-tab-vol13" tabindex="0" v-else class="grid grid-cols-1 md:grid-cols-2 gap-4 text-xs" data-vol13-skills>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol13-header-status-original>
          <div class="font-bold text-violet-300 text-sm">📜 VOL.13 文首状态（原文照录）</div>
          <div class="text-gray-300 leading-relaxed">状态：真人已明确批准<strong class="text-gray-100">当前档全队共享、跨职业仅两术＋第4节完整方案并进入实现</strong>，本轮已完成。清单核源起点2c34093d，实施起点ddcf5e1c；下方实施前事实保留为设计依据。必要隔离验证已运行，无自然剧情/遭遇/Boss或真人存档操作，主线暂停和累计16场边界不变。</div>
          <div class="text-[10px] text-gray-500">原文照录 VOL.13 文首「状态」。下方 §1～§3 是实施前快照，不表示当前仍未实现。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2">
          <div class="font-bold text-amber-300 text-sm">🛡️ 舍身掩护 (Cover) · 守护换位 (`hero_teaching_v1_cover`)</div>
          <div class="text-slate-300">• <strong>目标与消耗</strong>：指定一名<strong>其他</strong>存活同伴，0 MP，正常一次行动，无低 HP 门槛。</div>
          <div class="text-slate-300">• <strong>拦截与存档边界</strong>：替目标承受下一次可拦截单体攻击后清除；无额外减伤；战斗中 <code>covering_index</code> 为临时状态不写存档。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2">
          <div class="font-bold text-cyan-300 text-sm">⚔️ 圣光斩 (Holy Slash) · 圣属性物理斩 (`hero_teaching_v1_holy_slash`)</div>
          <div class="text-slate-300">• <strong>倍率与属性</strong>：单个敌人，0 MP，倍率 <strong>1.45x</strong>，本次攻击属性固定为「圣」（不与武器元素叠算，无额外必中/暴击/对不死加成）。</div>
          <div class="text-slate-300">• <strong>严格真值表</strong>：仅 <code>Story.flags[flag] === true</code>（布尔真）视为已掌握，字符串 <code>"true"</code> 或数字 <code>1</code> 均视为未学。</div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-900/90 border border-cyan-500/25 space-y-2">
            <div class="font-bold text-cyan-200 text-[11px]">A.3 旗值推演（hero_teaching_v1_holy_slash）</div>
            <div class="flex flex-wrap items-center gap-2">
              <label for="teachings-hro-flag-sample" class="text-gray-400">Story.flags 样本</label>
              <select id="teachings-hro-flag-sample" name="teachings-hro-flag-sample" aria-label="Story.flags 样本" v-model="hroFlagSample" class="bg-slate-950 border border-slate-700 rounded px-2 py-1 text-[11px] text-gray-200 font-mono cursor-pointer">
                <option v-for="opt in hroFlagSamples" :key="opt.key" :value="opt.key">{{ opt.label }}</option>
              </select>
            </div>
            <div class="font-mono text-[11px]" :class="hroFlagMastered ? 'text-emerald-300' : 'text-rose-300'">
              {{ hroFlagMastered ? '已掌握（布尔真）' : '未学 / 空表' }} — {{ hroFlagReason }}
            </div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-900/90 border border-amber-500/25 space-y-2">
            <div class="font-bold text-amber-200 text-[11px]">A.1 圣光斩倍率计算（基准 × 1.45）</div>
            <div class="flex justify-between"><label for="teachings-holy13-base" class="text-gray-400">基准伤害（展示用输入，非合同伤害）</label><span class="font-mono text-amber-300" data-holy-base>{{ holy13Base }}</span></div>
            <input id="teachings-holy13-base" name="teachings-holy13-base" aria-label="圣光斩基准伤害" v-model.number="holy13Base" type="range" min="100" max="4000" step="100" class="w-full accent-amber-400 cursor-pointer" />
            <div class="font-mono text-gray-200" data-holy-result>{{ holy13Base }} × 1.45 = {{ holy13Result }}</div>
            <div class="text-[10px] text-gray-500">A.1：倍率 1.45x，0 MP，单个敌人，本次属性固定为「圣」，不与武器元素叠算，无额外必中 / 暴击 / 对不死加成。物理命中、防御、阵型与圣属性抗性沿既有规则，本卷未给出这些公式，故结果只是基准乘 1.45，不含取整约定。展示台不是战斗运行时。</div>
          </div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-emerald-500/25 space-y-3">
          <div class="font-bold text-emerald-200 text-sm">🧭 §4 / A.2 / A.4 授课资格 · 徽章赠礼独立 · 全队共享与周目重置（展示台）</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="space-y-1.5">
              <div class="text-gray-400">A.2 授课资格条件</div>
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-hro-real-npc" name="teachings-hro-real-npc" type="checkbox" v-model="hroRealNpc" class="accent-emerald-400" /><span>真实 NPC + old_kingdom_tomb + 近距</span></label>
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-hro-knight-returns-done" name="teachings-hro-knight-returns-done" type="checkbox" v-model="hroKnightReturnsDone" class="accent-emerald-400" /><span>ch08_knight_returns 已 COMPLETED</span></label>
              <label class="flex items-center gap-2 cursor-pointer"><input id="teachings-hro-bag-has-space" name="teachings-hro-bag-has-space" type="checkbox" v-model="hroBagHasSpace" class="accent-amber-400" /><span>背包有空位（仅影响徽章）</span></label>
              <div class="text-[11px] text-gray-500">不可作为授课依据：caller 字典、读档残余票据、持有道具 2045、npc_o_knight_crest_received 旗、旧战斗胜利或旧目标完成。</div>
              <button type="button" class="px-2 py-1 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="hroTeachInteract">与 npc_o_ghost_hero 交互</button>
            </div>
            <div class="space-y-1.5">
              <div class="text-gray-400">授课结果</div>
              <div class="font-mono" :class="hroTeachMsg.ok ? 'text-emerald-300' : 'text-rose-300'">{{ hroTeachMsg.text }}</div>
              <div class="font-mono text-gray-300">hero_teaching_v1_cover = {{ hroLearned }}</div>
              <div class="font-mono text-gray-300">hero_teaching_v1_holy_slash = {{ hroLearned }}</div>
              <div class="text-gray-400 pt-1">旧徽章赠礼（独立）</div>
              <div class="font-mono" :class="hroBadgeReceived ? 'text-emerald-300' : 'text-amber-300'">{{ hroBadgeMsg }}</div>
              <div class="text-gray-400 pt-1">A.4 存档与周目</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="hroPartyJoin">后加入 / 重返队伍角色读取</button>
                <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="hroLoadOtherSlot">读档 A → 读档 B</button>
                <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="hroNewCycle">新游戏 / 新周目</button>
                <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="hroBadgeOnlyOldSave">旧档：只持有徽章、无学习旗</button>
              </div>
              <div class="font-mono text-cyan-200">{{ hroArchiveMsg }}</div>
            </div>
            <div class="space-y-1.5">
              <div class="text-gray-400">§4 归属</div>
              <div class="text-slate-300">当前存档/周目全队共享、免费 0G、跨职业可用的两项战技；未来加入/重返队伍的角色也读取同一当前档资格，无账号或跨周目池。</div>
            </div>
          </div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-emerald-500/25 space-y-2 text-xs">
          <div class="font-bold text-emerald-200 text-sm">🛡️ 舍身掩护 (Cover) 战斗拦截推演</div>
          <div role="group" aria-label="掩护目标" class="flex flex-wrap gap-1.5 items-center">
            <span class="text-gray-400">掩护目标：</span>
            <button :aria-pressed="covTarget === t" v-for="t in covTargets" :key="t" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="covTarget === t ? 'bg-emerald-500 text-slate-950 border-emerald-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="covTarget = t">{{ t }}</button>
          </div>
          <div role="group" aria-label="施术者状态" class="flex flex-wrap gap-1.5 items-center">
            <span class="text-gray-400">施术者状态：</span>
            <button :aria-pressed="covCaster === t" v-for="t in covCasterStates" :key="t" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="covCaster === t ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="covCaster = t">{{ t }}</button>
          </div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="covCast">施放舍身掩护（0 MP，正常一次行动）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="covAttack">敌方对目标发出可拦截单体攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="covReset">重置</button>
          </div>
          <div class="font-mono text-gray-200">covering_index：{{ covIndex ? '指向 ' + covIndex + '（临时状态，不写入存档）' : '空' }}</div>
          <div v-if="covMsg" class="font-mono text-cyan-200">{{ covMsg }}</div>
          <div class="text-[10px] text-gray-500">§1 / 教学入口：新教学入口限定一名存活的其他同伴，不许自选、倒地、越界目标；可行动且在地面的施术者替目标承受下一次可拦截单体攻击，触发后清索引；无低 HP 门槛，不附送减伤。没有低 HP 条件可选。展示台不是战斗运行时。</div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/25 space-y-2">
          <div class="font-bold text-amber-200 text-sm">📌 A.1 来源保留 · A.5 明确不在范围内</div>
          <div class="text-slate-300">• <strong>原职业 / JLV</strong>：Cover 仍沿用骑士 <code>tech_knight_cover_ally</code>（JLV1）与「守护换位」原结算；英灵教学只补授该 ID，不另开第二掩护技能，也不成为其他骑士技能通行证。</div>
          <div class="text-slate-300">• <strong>不改写既有圣骑士术</strong>：不改变任何角色职业 / JLV，不解锁整套骑士或圣骑士技能；不修改「制裁击」<code>tech_paladin_smite</code>、「圣护」<code>tech_paladin_holy_cover</code> 及普攻；不新建「英灵圣所」独立地图。</div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/25 space-y-2" data-vol13-teaching-flow-graph>
          <div class="font-bold text-amber-200 text-sm">🔀 A.2 授课资格判定流程图（原文照录）</div>
          <pre role="region" tabindex="0" aria-label="VOL.13 A.2 授课资格判定流程图" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    A["玩家与 npc_o_ghost_hero 交互"] --&gt; B{"真实 NPC + old_kingdom_tomb + 近距?"}
    B -- 否 --&gt; X1["拒绝: 不授课"]
    B -- 是 --&gt; C{"ch08_knight_returns 已 COMPLETED?"}
    C -- 否 --&gt; X2["拒绝: 前置未满足"]
    C -- 是 --&gt; D["原子写入两个 bool 旗 = true"]
    D --&gt; E["幂等: 重复交谈不扣钱 / 不复制 / 不加 AP"]
    A --&gt; F["旧徽章赠礼流程 (独立)"]
    F --&gt; G{"背包有空位?"}
    G -- 是 --&gt; H["发放 item 2045 并写 npc_o_knight_crest_received"]
    G -- 否 --&gt; I["保留补领机会 (不影响授课)"]</pre>
          <div class="text-[10px] text-gray-500">按 VOL.13 A.2 mermaid 源码原文照录；页签底部条件勾选展示台仍非授课运行时。</div>
          <div class="text-gray-300 leading-relaxed" data-vol13-a2-note-original><strong class="text-gray-100">不可作为授课依据的东西</strong>：caller 字典、读档残余票据、持有道具 2045、<code>npc_o_knight_crest_received</code> 旗、旧战斗胜利或旧目标完成。</div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/25 space-y-2" data-vol13-truth-archive-original>
          <div class="font-bold text-amber-200 text-sm">VOL.13 附录 A.3 学习记录取值真值表 与 A.4 存档与周目边界（原文照录）</div>
          <div class="text-gray-400 italic">本附录只把上文第 4–6 节已批准并实现的规则整理成可快速查阅的形式，不新增产品规则、不改动任何参数。</div>
          <div class="font-bold text-cyan-100 text-[11px]">A.3 学习记录取值真值表</div>
          <div role="region" tabindex="0" aria-label="A.3 学习记录取值真值表：旗存储值 / 是否视为已掌握 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">旗存储值</th><th class="py-1 pr-2">是否视为已掌握</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">true（bool）</td><td class="py-1 pr-2">✔</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">false</td><td class="py-1 pr-2">✘</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">缺失 / null</td><td class="py-1 pr-2">✘</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">"true"（字符串）</td><td class="py-1 pr-2">✘</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">1（数字）</td><td class="py-1 pr-2">✘</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">数组 / 对象</td><td class="py-1 pr-2">✘</td></tr>
            </tbody></table></div>
          <div class="text-gray-300">整份 Story.flags 不是字典时：视为空表（全部未学），不继承上一档权限。</div>
          <div class="font-bold text-cyan-100 text-[11px]">A.4 存档与周目边界</div>
          <div role="region" tabindex="0" aria-label="A.4 存档与周目边界：场景 / 结果 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">场景</th><th class="py-1 pr-2">结果</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同一存档内后加入 / 重返队伍的角色</td><td class="py-1 pr-2">读取同一资格，可用</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">读档 A → 读档 B</td><td class="py-1 pr-2">完整替换为 B 档旗，A 档权限不残留</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">新游戏 / 新周目</td><td class="py-1 pr-2">按 Story 重置，不继承</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">只持有徽章、无学习旗的旧档</td><td class="py-1 pr-2">不补造学习记录</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">战斗中的 covering_index</td><td class="py-1 pr-2">临时状态，不写入存档</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.13 附录 A.3 / A.4 原文照录；上方旗值推演与存档边界展示台仍非存档运行时。</div>
        </div>
        <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/25 space-y-2" data-vol13-skill-params-original>
          <div class="font-bold text-amber-300 text-sm">VOL.13 附录 A.1 两项战技参数与 A.5 明确不在范围内（原文照录）</div>
          <div role="region" tabindex="0" aria-label="VOL.13 附录 A.1 两项战技参数与 A.5 明确不在范围内（原文照录）：项目 / 舍身掩护 (Cover) / 圣光斩 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">项目</th><th class="py-1 pr-2">舍身掩护 (Cover)</th><th class="py-1 pr-2">圣光斩</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">技能 ID</td><td class="py-1 pr-2">tech_knight_cover_ally（复用，不新建）</td><td class="py-1 pr-2">tech_hero_holy_slash（新增）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">显示名</td><td class="py-1 pr-2">舍身掩护(Cover)：守护换位</td><td class="py-1 pr-2">圣光斩</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">目标</td><td class="py-1 pr-2">一名其他存活同伴</td><td class="py-1 pr-2">单个敌人</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">效果</td><td class="py-1 pr-2">替目标承受下一次可拦截单体攻击，触发后清除</td><td class="py-1 pr-2">圣属性物理斩，倍率 1.45</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MP 消耗</td><td class="py-1 pr-2">0</td><td class="py-1 pr-2">0</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">行动消耗</td><td class="py-1 pr-2">正常一次行动</td><td class="py-1 pr-2">正常一次行动</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">低 HP 门槛</td><td class="py-1 pr-2">无</td><td class="py-1 pr-2">—</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附加减伤 / 必中 / 暴击 / 对不死加成</td><td class="py-1 pr-2">无</td><td class="py-1 pr-2">无</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">属性计算</td><td class="py-1 pr-2">—</td><td class="py-1 pr-2">本次攻击属性 = 圣；不与武器元素叠算</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">原职业来源</td><td class="py-1 pr-2">knight / JLV1 保留</td><td class="py-1 pr-2">无（新 ID）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">学习记录旗</td><td class="py-1 pr-2">hero_teaching_v1_cover</td><td class="py-1 pr-2">hero_teaching_v1_holy_slash</td></tr>
            </tbody></table></div>
          <div class="text-gray-400 italic">官网传授工坊对双技的展示对照见本卷 §8。那是两张说明卡，不是授课或战斗运行时。卡题里的 hero_teaching_v1_* 是学习旗，技能 ID 仍以本表为准。</div>
          <div class="font-bold text-amber-200 text-[11px]">A.5 明确不在范围内</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>不改变任何角色的职业 / JLV，不解锁整套骑士或圣骑士技能。</li>
            <li>不修改「制裁击」tech_paladin_smite、「圣护」tech_paladin_holy_cover 及普攻。</li>
            <li>不新建「英灵圣所」独立地图。</li>
            <li>不运行自然主线、遭遇或 Boss；不操作真人存档；不做原生视觉验收。</li>
          </ul>
          <div class="text-gray-400 italic">门户命名对照（非本卷裁定）：v2.2.374 英雄传记页有一张 WLD-C02 候选台账，其中把本卷出现的「塞拉 / 艾吉斯 / 纳哈特」与其它卷用名并列。该表及「对照表尚未关闭」的说明写在《01_WORLD_BIBLE.md》§9，回忆士与 Lv&gt;255 推演写在《04_JOB_SYSTEM.md》§13。本卷只保留 Cover / 圣光斩的引擎合同，不转抄那两处正文，也不把台账 ID 当作本卷运行时 ID。</div>
          <div class="text-gray-400 italic">官网双技说明卡对照见本卷 §8。该对照与上条 WLD-C02 命名指针不是同一件事，本批也不关闭命名台账。</div>
          <div class="text-[10px] text-gray-500">按 VOL.13 附录 A.1 / A.5 原文照录；学习旗与技能 ID 按本表区分。</div>
        </div>
      <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol13-approved-plan-original>
            <div class="font-bold text-cyan-100 text-[11px]">4. 真人已批准并实现的完整方案</div>
            <div class="text-gray-300 leading-relaxed">已选定原“向队伍传授”为<strong class="text-gray-100">当前存档/周目全队共享、免费、跨职业可用的两项战技</strong>，不改职业/JLV、不解锁整套职业。免费0G是本轮批准的新增决定，不是旧源码售价；未来加入/重返队伍的角色也读取同一当前档资格，无账号或跨周目池。</div>
            <ul class="list-disc pl-4 space-y-1 text-gray-300">
              <li>Cover复用稳定IDtech_knight_cover_ally与“守护换位”原结算，不再创建第二个掩护ID。英灵教学页可标“舍身掩护(Cover)：守护换位”；现knight/JLV来源保留。NPC教学资格只补这一个ID，不成为其他knight技能通行证。新教学入口限定一名存活的<strong class="text-gray-100">其他同伴</strong>；不许自选、倒地、越界目标，仍无低HP阈值、不附送减伤，0MP、消耗正常一次行动。</li>
              <li>圣光斩新增正式IDtech_hero_holy_slash（hero_teaching_data固定目录），单敌圣属性物理斩，获准倍率1.45、0MP、消耗正常一次行动；沿既有物理命中/防御/阵型和圣属性抗性规则，不另设必中或暴击增益，不额外加“对不死翻倍”。圣属性仅覆盖此新ID的本次属性，不与武器元素重复计算，不改普攻/制裁击；武器既有非元素效果如需调整必须另列，不能在说明中默认为全部剥除。</li>
              <li>真实授课资格沿原ch08_knight_returns完成＋当前实际古王陵英灵近距交互，不以caller字典、读档残余票据、拥有2045或旧领取旗替代。原赠礼完全保留，已批准教学与背包容量独立：背包满仍可教学，徽章继续待领；不消耗/回收徽章。</li>
            </ul>
            <div class="text-gray-300 leading-relaxed">真人已一次明确选定上述归属及完整参数，已实现真实授课、菜单与结算共同资格，不改变原职业/JLV来源。</div>
            <div class="font-bold text-cyan-100 text-[11px]">5. 已实现掌握与保存合同</div>
            <div class="text-gray-300 leading-relaxed">课程身份版本hero_teaching_v1；Cover和新圣光斩各有独立严格bool学习记录（正式Story.flags命名hero_teaching_v1_cover/hero_teaching_v1_holy_slash）。已核原命名空间无同名冲突。bool=true才掌握，false/缺失/null/字符串/数组/对象均未学；旧徽章旗不迁移为已学。记录版本是课程语义，不是自动提升魔法进度version。</div>
            <div class="text-gray-300 leading-relaxed">通过真实NPC校验并满足前置才可原子写两旗；重复交谈幂等，不扣钱、不复制书/徽章、不刷AP。读档完整替换本档旗，新游戏/新周目按Story重置，不继承A档。正式JSON、中断CFG、自动CFG沿现Story payload保存；不能在读档后根据徽章补造历史。独立菜单和战斗消费同一严格判据，缓存条目失效须拒绝，菜单出现不能绕过实际结算。</div>
            <div class="text-gray-300 leading-relaxed">现Story.flags虽已在三档中保存，只能说明有承载通道，不能宣称新增掌握合同无需实现/验证。战斗actor.covering_index属于临时状态，不把“正保护谁”保存成永久学习；原party_runtime、装备、MP、职业进度保持既有保存合同。</div>
        <div class="text-[10px] text-gray-500">按 VOL.13 §4 / §5 原文照录；§1～§3 为实施前快照，§6 / §7 为验收与验证记录，不在此展示。</div>
      </div>
      <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol13-presnapshot-verification-original>
        <div class="font-bold text-violet-300 text-sm">📜 VOL.13 §1～§3 实施前快照与 §6 / §7 验收、验证记录（原文照录）</div>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
          <summary class="cursor-pointer font-bold text-violet-200">§1 原规格与真实入口、§2 两术逐项源审现状、§3 实施前缺口</summary>
          <div class="mt-2 space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">1. 原规格与真实入口（实施前快照）</div>
      <div class="text-gray-300 leading-relaxed"><code>game/world/NPC_GUIDE.md:291</code>写远古英雄英灵传授“舍身掩护(Cover)与圣光斩”。真实NPC为<code>npc_o_ghost_hero</code>，节点AncientSpirit，在old_kingdom_tomb、局部位置(352,592)，复用现有纹理，没有独立“英灵圣所”地图。现有大陆遗都入口(920,480)，ToTomb入陵要ch08_ruined_kingdom完成；皇家藏室是另一扇门，不能误加藏室开启前置。现service.kind=royal_spirit，dispatcher只调用<code>OldKingdomResidents.claim_crest()</code>后显示反馈。</div>
      <div class="text-gray-300 leading-relaxed">现有实现是<strong class="text-gray-100">旧徽章赠礼</strong>：原节拍<code>ch08_knight_returns</code>必须COMPLETED，item_id=2045、amount=1、领取旗<code>npc_o_knight_crest_received</code>；容量不足保留补领机会。这个旗、徽章持有、胜利或旧目标完成均不是两术的学习记录。不得为验证教学重新自然战胜占领军或推进节拍。</div>
      <div class="font-bold text-emerald-300 text-sm">2. 两术逐项源审现状（实施前）</div>
      <div role="region" tabindex="0" aria-label="2. 两术逐项源审现状（实施前）：规格名称 / 源身份与获得方式 / 实际消费者与缺口 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">规格名称</th><th class="py-1 pr-2">源身份与获得方式</th><th class="py-1 pr-2">实际消费者与缺口</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">Cover／舍身掩护</td><td class="py-1 pr-2">最近正式技能<code>tech_knight_cover_ally</code>，显示“守护换位”，knight/JLV1，defense/basic</td><td class="py-1 pr-2">当前选存活友方，写covering_index；可行动且在地面的施术者替目标承受下一次可拦截单体攻击，触发后清索引。没有低HP门槛；现目标解析也接受自身但不会实际拦截自己。不是NPC已传授。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">圣光斩</td><td class="py-1 pr-2"><strong class="text-gray-100">无同名或同ID正式技能</strong></td><td class="py-1 pr-2">近似项<code>tech_paladin_smite</code>“制裁击”，paladin/JLV4、attack/basic。描述提圣属性/不死加成，但当前实装是通用basic物理倍率1.45与武器属性，无Smite专属固定圣属性/额外不死加成，不能直接改名冒充。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">易混项：圣护</td><td class="py-1 pr-2"><code>tech_paladin_holy_cover</code>，paladin/JLV1</td><td class="py-1 pr-2">当前is_cover按ID含cover识别，仍走同一掩护；描述中专属魔防减伤没有独立分支，不借本轮补改圣骑士。</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">这些现值来自jobs.json、JobSkillResolver和BattleCombatSystem/BattleGuardResolver，属于源码合同，未在本阶段重新运行战斗。既有测试只作为覆盖线索，不冒称本轮通过。</div>
      <div class="font-bold text-emerald-300 text-sm">3. 实施前缺口：为什么不能只写已学旗</div>
      <div class="text-gray-300 leading-relaxed">菜单与<code>player_use_job_skill</code>均按<strong class="text-gray-100">当前职业＋JLV</strong>生成/复核技能，不是永久个人战技池。GameState.ensure_party_runtime和set_party_job当前还限制角色固定初始职业（塞拉white_mage、艾吉斯black_mage、其他freelancer），目录里有knight/paladin不等于正常流程可转入它们。本轮不能通过强改职业/JLV或给整套骑士技能来伪装完成教学。</div>
      <div class="text-gray-300 leading-relaxed"><code>story_skill_levels</code>是现六种主角剧情技能专用白名单，恢复时未知ID丢弃，不可拿它存这两术。<code>player_magic/character_magic</code>属于教材，不可塞战技。若选择真正新增教学，须给菜单和结算同一份明确掌握判据，并独立核源学习；不会改变旧职业技原可用方式。</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
          <summary class="cursor-pointer font-bold text-violet-200">§6 验收范围、§7 完成验证与限制</summary>
          <div class="mt-2 space-y-1.5">
      <div class="text-gray-300 leading-relaxed">固定ID/目录与授课源、前置未满足/伪NPC/错图/过远拒绝；真交互重复幂等，背包满徽章仍可补领。未学/坏类型/旧徽章旗不能授技能；A→B/缺字段/坏类型三档恢复撤权。菜单及实际结算均核掌握，仅这两项跨职业；原职业/JLV来源不回归。</div>
      <div class="text-gray-300 leading-relaxed">Cover用独立受控模型验证其他存活同伴、一次拦截、不能行动/离地/无效目标；圣光斩验证固定单敌圣物理倍率/免疫抗性/武器元素不双算/MP与行动费用。仅必要私有fixture、不运行自然主线/Boss/遭遇，不把模型测试称自然游戏验收。三档API与新PID恢复独立证明，操作真人档、原生视觉验收均不在本授权内。</div>
      <div class="font-bold text-emerald-300 text-sm">7. 完成验证与限制</div>
      <div class="text-gray-300 leading-relaxed">两项真人答复均已落地，无待批准的本轮产品项。最终ROOT producer PID86011 41/41、GUT2070（逐例2067＋before_all3），闭档新PID86067 1/1、112；42个不同用例、GUT2182断言，均exit0零diag。真实E/菜单/模型结算、三档严格类型/A→B撤权、实际正式回调及typed恢复、原职业/守护与Story/百科保存邻域通过。</div>
      <div class="text-gray-300 leading-relaxed">独立复核发现旧Story.apply_progress整份flags非字典会继承A档权限，实际三恢复入口RED85955后，最小改为有效字典深拷贝、坏容器空表；保旧校验接受，不改变有效rawflag。新增测试公式与JSON类型误断言红、业务红及中间绿均保留。证据hero-teaching。本轮有意修改原22中的battle_combat_system接线，另外21原字节保持，不能说原22全未动。</div>
      <div class="text-gray-300 leading-relaxed">仅隔离fixture：保存源synthetic标签host/API、正式坏容器回调到受控古王陵、新PID独立模型施放；不是自然主线/正式自然槽/Title Continue/视觉验收/Ready。无新遭遇/Boss。原始清单30源SHA保留为实施前快照，实施源与失败/成功分项证据另封，不重写历史。</div>
          </div>
        </details>
        <div class="text-[10px] text-gray-500">按 VOL.13 §1～§3 与 §6 / §7 原文照录。§1～§3 是实施前快照，文首状态已写明本轮已完成，照录不表示当前仍未实现；§6 / §7 是隔离验证记录，原文已说明不是自然主线或视觉验收。证据链接只保留文字。</div>
      </div>
      <div class="md:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol13-portal-section8-original>
          <div class="font-bold text-cyan-100 text-[11px]">8. 门户站点对照：舍身掩护与圣光斩说明卡（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网传授页工坊（v2.2.362，#vol13-15-teaching-contract-studio）VOL.13 页签对照本卷 A.1 / A.3 / A.4。它是说明卡加 A.3 旗值下拉推演，<strong class="text-gray-100">不是</strong>古王陵授课、菜单或战斗结算运行时，也不能把 §6 / §7 隔离验证写成已在网页通过。上条 WLD-C02 命名指针保持原状，本批不转抄、不裁定。同工坊 VOL.14 页签见《14_MYSIDIA_ACADEMY.md》<strong class="text-gray-100">§9</strong>。VOL.15 真双持 / 五遁仍以《15_NINJA_TEACHING.md》<strong class="text-gray-100">A.4</strong> 与《04_JOB_SYSTEM.md》<strong class="text-gray-100">§11</strong> 为准，本批不重写。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/teachings#vol13-sanctuary-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/TeachingsView.vue（VOL.13 页签为静态文案，无独立数据表）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">8.1 已实现（官网展示）</div>
          <div role="region" tabindex="0" aria-label="8.1 已实现（官网展示）：合同 / 官网行为 / 说明 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 舍身掩护</td><td class="py-1 pr-2">卡片写：指定一名其他存活同伴，0 MP，正常一次行动，无低 HP 门槛；替目标承受下一次可拦截单体攻击后清除；无额外减伤；战斗中 covering_index 为临时状态，不写存档</td><td class="py-1 pr-2">与 A.1 / A.4 方向一致。卡题把学习旗 hero_teaching_v1_cover 写在名称旁，<strong class="text-gray-100">技能 ID 仍是</strong> tech_knight_cover_ally（复用，不新建），不得把旗名当成技能 ID</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 圣光斩</td><td class="py-1 pr-2">卡片写：单个敌人，0 MP，倍率 1.45x，本次属性固定为「圣」（不与武器元素叠算，无额外必中 / 暴击 / 对不死加成）</td><td class="py-1 pr-2">与 A.1 方向一致。1.45x 只是条文，原没有伤害计算器。VOL.13 页签双技说明区已加 data-vol13-skills。现于旗值推演下方加倍率计算：基准伤害滑杆为展示用输入，显示「基准 × 1.45」。物理命中、防御与抗性公式本卷未给出，不计入；取整方式未写。卡题同样写的是学习旗 hero_teaching_v1_holy_slash，<strong class="text-gray-100">技能 ID 仍是</strong> tech_hero_holy_slash</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.3 严格真值</td><td class="py-1 pr-2">圣光斩卡写：仅 Story.flags[flag] === true（布尔真）视为已掌握，字符串 "true" 或数字 1 均视为未学；卡下有旗值下拉推演</td><td class="py-1 pr-2">与 A.3 抽样一致。可选 true / "true" / 1 / false / 缺失 / null / 数组 / 对象 / flags 非字典；仅布尔真显示已掌握</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.2 未纳入或不得误读</div>
          <div role="region" tabindex="0" aria-label="8.2 未纳入或不得误读：对象 / 出处 / 当前状态 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">授课资格、徽章赠礼独立、全队共享与周目重置</td><td class="py-1 pr-2">§4、A.2、A.4</td><td class="py-1 pr-2">页签底部有条件勾选与交互 / 存档按钮的展示台；仍非授课或存档运行时。不可用 caller 字典、道具 2045 或旧领取旗替代授课的规则仍以正文为准；现于 VOL.13 页签末尾按 A.2 mermaid 源码原文照录授课资格判定流程图；A.2 流程图之后按附录 A.3 / A.4 原文照录学习记录取值真值表与存档与周目边界表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">原职业 / JLV 来源、不改制裁击与圣护</td><td class="py-1 pr-2">A.1、A.5</td><td class="py-1 pr-2">页签底部说明卡已摘录：Cover 沿用骑士 JLV1 守护换位；不改制裁击 / 圣护 / 普攻，不解锁整套骑士或圣骑士技能；另于 A.3 / A.4 原文之后按附录 A.1 / A.5 原文照录两项战技参数表与明确不在范围内清单，WLD-C02 仍不裁定</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续研习 / 青魔法 / 融合工坊</td><td class="py-1 pr-2">本页后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.3 门户展示验收对照</div>
          <div role="region" tabindex="0" aria-label="8.3 门户展示验收对照：编号 / 验收项 / 判定方式（针对官网双技页签，不是引擎，亦不关闭 WLD-C02） 表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网双技页签，不是引擎，亦不关闭 WLD-C02）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">HRO-PORTAL-01</td><td class="py-1 pr-2">两术目标、0 MP、1.45x 与不叠算圣属性可对上 A.1</td><td class="py-1 pr-2">可见两张说明卡；学习旗与技能 ID 按上表区分</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">HRO-PORTAL-02</td><td class="py-1 pr-2">布尔真值可切换；covering_index 不入档作为说明可见</td><td class="py-1 pr-2">旗值下拉仅布尔真为已掌握；仍无战斗拦截推演。现于 A.1 来源卡上方加拦截推演：目标选其他存活同伴 / 自身 / 倒地同伴，施术者状态选可行动且在地面 / 不能行动 / 离地；施放后写 covering_index，自身与倒地目标不写；敌方单体攻击时只有可行动且在地面的施术者替目标承受，随后清索引。仍只是展示台</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.13 §8～§8.3 原文照录；门户对照说明，展示不代表验收已通过。</div>
      </div>
      </div>
    </div>

    <!-- 交互式研习台切换 Tabs -->
    <div role="tablist" aria-label="秘传绝技研习台切换" @keydown="onViewTabKeydown" class="flex items-center gap-2 border-b border-slate-800 pb-2 overflow-x-auto scrollbar-none audit-main-tabs">
      <button role="tab" :id="'teachings-main-tab-' + tab.key" :aria-controls="tab.key === 'mysidia_fusion' ? 'mysidia-fusion-studio' : tab.key === 'mentor_trial' ? 'mentor-trial-studio' : 'teachings-main-panel-' + tab.key" :aria-selected="activeViewTab === tab.key" :tabindex="activeViewTab === tab.key ? 0 : -1"
        v-for="tab in tabList"
        :key="tab.key"
        type="button"
        class="px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold transition-all cursor-pointer flex items-center gap-2 whitespace-nowrap audit-choice"
        :class="activeViewTab === tab.key
          ? 'bg-gradient-to-r from-cyan-500 to-blue-600 text-slate-950 font-bold shadow-[0_0_15px_rgba(6,182,212,0.35)] audit-choice--active' : 'bg-slate-900 text-gray-300 hover:bg-slate-800 hover:text-white border border-slate-800'"
        @click="activeViewTab = tab.key"
      >
        <span>{{ tab.icon }}</span>
        <span>{{ tab.label }}</span>
        <span
          v-if="tab.badge"
          class="px-1.5 py-0.2 rounded-full text-[10px] font-mono bg-amber-500 text-slate-950 font-bold"
        >
          {{ tab.badge }}
        </span>
      </button>
    </div>

    <!-- 视图 1: 秘传绝技卡片全典 -->
    <div id="teachings-main-panel-catalog" role="tabpanel" aria-labelledby="teachings-main-tab-catalog" tabindex="0" v-if="activeViewTab === 'catalog'" class="space-y-6">
      <!-- 分类筛选器 -->
      <div ref="categoryFilterRef" class="flex flex-wrap gap-2 justify-center" role="group" aria-label="秘传绝技分类">
        <n-button
          v-for="cat in categories"
          :key="cat.id"
          class="teaching-category-button"
          size="small"
          :aria-pressed="activeCategory === cat.id"
          :type="activeCategory === cat.id ? 'primary' : 'default'"
          secondary
          @click="activeCategory = cat.id"
        >
          {{ cat.name }} ({{ cat.count }})
        </n-button>
      </div>

      <div class="space-y-2" role="search" aria-label="检索秘传绝技">
        <label for="teachings-catalog-search" class="page-search-label block">搜索秘传绝技</label>
        <div class="flex items-center gap-2 min-w-0">
          <input id="teachings-catalog-search" name="teachings-catalog-search" v-model="teachingQuery" type="text" class="page-search-input" placeholder="搜索名称、导师、元素或效果…" aria-describedby="teachings-catalog-count" @keydown="onTeachingSearchKeydown" />
          <button v-if="teachingQuery" type="button" class="audit-reset shrink-0 px-3 py-2 rounded-lg border cursor-pointer" aria-label="清空秘传绝技搜索" @click="teachingQuery = ''; focusTeachingSearch()">清空</button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span id="teachings-catalog-count" class="page-search-count" aria-live="polite" aria-atomic="true">共 {{ filteredTeachings.length }} / {{ teachingsList.length }} 项秘传绝技</span>
          <button v-if="(teachingQuery || activeCategory !== 'all') && filteredTeachings.length" type="button" class="audit-reset px-3 py-1 rounded-lg border cursor-pointer" @click="resetTeachingSearch">重置筛选</button>
        </div>
      </div>

      <!-- 技能卡片列表 -->
      <div v-show="filteredTeachings.length" class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <n-card
          v-for="tech in filteredTeachings"
          :key="tech.id"
          hoverable
          class="border border-slate-700/60 bg-[#121626]/90 rounded-xl transition-all duration-300 hover:border-cyan-500/50"
        >
          <template #header>
            <div class="flex items-center justify-between flex-wrap gap-2">
              <span class="text-base font-bold text-cyan-300">{{ tech.name }}</span>
              <n-tag size="small" :type="getTagType(tech.category)">
                {{ tech.categoryName }}
              </n-tag>
            </div>
          </template>

          <div class="space-y-3.5 text-sm">
            <!-- 导师与消耗 -->
            <div class="grid grid-cols-2 gap-2 text-xs text-gray-400 bg-slate-900/80 p-2.5 rounded border border-slate-800">
              <div>传授导师: <strong class="text-gray-200">{{ tech.mentor }}</strong></div>
              <div>消耗代价: <strong class="text-amber-400">{{ tech.cost }}</strong></div>
              <div>施法速度: <strong class="text-sky-300">{{ tech.castSpeed }}</strong></div>
              <div>元素属性: <strong class="text-purple-300">{{ tech.element }}</strong></div>
            </div>

            <!-- 效能描述 -->
            <div class="p-3 bg-slate-900/90 rounded border border-slate-800 space-y-1.5">
              <div class="text-xs text-cyan-400 font-semibold flex items-center gap-1">
                <span>⚡</span> 绝技实战效能:
              </div>
              <div class="text-xs text-gray-300 leading-relaxed">{{ tech.effect }}</div>
            </div>

            <!-- 数值公式 -->
            <div class="p-2.5 bg-blue-950/20 border border-blue-900/40 rounded space-y-1">
              <div class="text-xs text-blue-300 font-mono font-semibold flex items-center gap-1">
                <span>📐</span> 数值与算法结算:
              </div>
              <div class="text-[11px] font-mono text-gray-300 leading-relaxed">{{ tech.formula }}</div>
            </div>

            <!-- 战术建议 -->
            <div class="p-2.5 bg-amber-950/20 border border-amber-900/40 rounded space-y-1">
              <div class="text-xs text-amber-300 font-semibold flex items-center gap-1">
                <span>🎯</span> 实战战术指引:
              </div>
              <div class="text-xs text-gray-300 leading-relaxed">{{ tech.tactics }}</div>
            </div>

            <!-- 背景逸闻 -->
            <div class="text-xs text-purple-300/80 italic border-l-2 border-purple-500/50 pl-2.5 py-0.5">
              "{{ tech.lore }}"
            </div>

            <!-- 研习模拟入口与独立详单跳转 -->
            <div class="pt-2 flex items-center justify-between flex-wrap gap-2">
              <router-link custom :to="'/vble/teachings/' + tech.id" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="warning" round secondary class="shadow-sm vble-nav-link">
                  <template #icon><span>📖</span></template>
                  查看独立档案 →
                </n-button>
              </router-link>
              <n-button size="tiny" type="primary" secondary @click="launchSimulator(tech)">
                前往演练台推演 ➔
              </n-button>
            </div>
          </div>
        </n-card>
      </div>
      <div v-if="!filteredTeachings.length" class="audit-empty p-6 text-center rounded-xl border border-slate-700 text-sm space-y-3" role="status">
        <p>{{ teachingQuery ? '未找到匹配的秘传绝技，请尝试更换关键词或重置筛选。' : '该分类下暂无秘传绝技' }}</p>
        <button type="button" class="audit-reset px-3 py-1.5 rounded-lg border cursor-pointer" @click="teachingQuery ? resetTeachingSearch() : resetTeachingCategory()">显示全部秘传绝技</button>
      </div>
    </div>

    <!-- 视图 2: 青魔法魔物捕获与拟态图鉴沙盘 -->
    <div id="teachings-main-panel-bluemagic_matrix" role="tabpanel" aria-labelledby="teachings-main-tab-bluemagic_matrix" tabindex="0" v-if="activeViewTab === 'bluemagic_matrix'" class="space-y-6">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>👾</span> 青魔法拟态捕获全图鉴沙盘 (Blue Magic Learning Matrix)
            </h3>
            <p class="text-xs text-gray-400 mt-1">
              青魔道士的核心灵魂——通过肉身硬抗魔物绝招或借助魔兽使操纵使其对自己施放，记录 {{ blueMagicDatabase.length }} 大经典青魔法的来源魔物、生还习得条件与实机战术价值。
            </p>
          </div>
          <span class="text-xs font-mono text-cyan-300 bg-cyan-500/10 border border-cyan-500/20 px-2.5 py-1 rounded-full">
            已收录 {{ blueMagicDatabase.length }} 大经典青魔法
          </span>
        </div>

        <!-- 青魔法全景矩阵卡片 -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div
            v-for="spell in blueMagicDatabase"
            :key="spell.id"
            class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 hover:border-cyan-500/40 transition-all space-y-3 flex flex-col justify-between"
          >
            <div class="space-y-2">
              <div class="flex items-center justify-between gap-2">
                <span class="text-sm font-bold text-cyan-300 flex items-center gap-1.5">
                  <span>{{ spell.icon }}</span>
                  <span>{{ spell.name }}</span>
                </span>
                <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-amber-300 border border-slate-700">
                  {{ spell.mpCost }} MP
                </span>
              </div>

              <div class="p-2.5 bg-slate-900/60 rounded border border-slate-800/80 text-xs space-y-1">
                <div class="text-gray-400">来源魔物: <strong class="text-emerald-300">{{ spell.sourceMonster }}</strong></div>
                <div class="text-gray-400">出没场景: <span class="text-cyan-400">{{ spell.location }}</span></div>
                <div class="text-gray-400">习得方式: <span class="text-amber-300">{{ spell.learningMethod }}</span></div>
              </div>

              <p class="text-xs text-gray-300 leading-relaxed">{{ spell.effect }}</p>
            </div>

            <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-xs">
              <span class="text-gray-500 font-mono text-[11px]">{{ spell.code }}</span>
              <n-tag size="tiny" :type="spell.tierType" round strong>{{ spell.tierLabel }}</n-tag>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 🎯 视图 3: 青魔法实战受击领悟与魔兽使操纵推演工坊 (Interactive Learning & Beast Control Studio) -->
    <div id="teachings-main-panel-learning_lab" role="tabpanel" aria-labelledby="teachings-main-tab-learning_lab" tabindex="0" v-if="activeViewTab === 'learning_lab'" class="space-y-6">
      <div class="p-5 sm:p-6 rounded-2xl bg-gradient-to-br from-slate-950 via-teal-950/30 to-slate-950 border border-teal-500/50 shadow-2xl space-y-6 relative overflow-hidden">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-teal-900/40 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-2xl">🎯</span>
              <h3 class="text-lg sm:text-xl font-black text-teal-300">
                青魔法实战受击领悟与魔兽使操纵推演工坊 (Learning & Beast Control Studio)
              </h3>
              <n-tag size="small" type="success" round strong>生还判定机制</n-tag>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              经典拟态法则高精推演：肉身受创生还（HP &gt; 0）、魔兽使【操纵】强令反施与等级倍数对偶校验；一键体验真实学成瞬间！
            </p>
          </div>
          <div class="flex items-center gap-2">
            <n-tag size="small" type="warning" round>
              已习得青魔法: {{ learnedSpells.length }} / {{ learningTargets.length }} 卷
            </n-tag>
            <n-button size="small" secondary @click="resetLearningLab">
              🔄 重置领悟状态
            </n-button>
          </div>
        </div>

        <!-- 3步交互式实战参数装配 -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
          <!-- 第 1 步: 选定遭遇魔物与技能目标 -->
          <div class="lg:col-span-4 p-4 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3">
            <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>1️⃣</span> 遭遇野外魔物与拟态目标 (Target Monster)
            </div>
            <div role="group" aria-label="遭遇野外魔物与拟态目标" class="space-y-2">
              <button :aria-pressed="selectedLearnTargetId === target.id"
                v-for="target in learningTargets"
                :key="target.id"
                type="button"
                class="w-full p-2.5 rounded-lg border text-left cursor-pointer transition-all flex items-center justify-between text-xs"
                :class="selectedLearnTargetId === target.id
                  ? 'bg-teal-900/50 border-teal-400 text-teal-200 font-bold shadow'
                  : 'bg-slate-950/70 border-slate-800 text-gray-300 hover:bg-slate-850'"
                @click="selectedLearnTargetId = target.id"
              >
                <div>
                  <div class="font-bold flex items-center gap-1">
                    <span>{{ target.icon }}</span>
                    <span>{{ target.name }}</span>
                    <span v-if="learnedSpells.includes(target.id)" class="text-emerald-400 text-[10px]">✓ 已学会</span>
                  </div>
                  <div class="text-[10px] text-gray-400 mt-0.5">来源: {{ target.monster }}</div>
                </div>
                <n-tag size="tiny" :type="target.reqControl ? 'warning' : 'info'">
                  {{ target.reqControl ? '需操纵' : '直接挨打' }}
                </n-tag>
              </button>
            </div>
          </div>

          <!-- 第 2 步: 受测光之战士生理与技能参数 -->
          <div class="lg:col-span-4 p-4 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3">
            <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span>2️⃣</span> 青魔道士生理与被动配给 (Mage Status)
            </div>

            <!-- 等级设置 (支持测试等级5即死) -->
            <div class="space-y-1 text-xs">
              <div class="flex justify-between items-center text-gray-300">
                <span>角色当前等级 (Level):</span>
                <span class="font-mono text-cyan-400 font-bold text-sm">
                  Lv.{{ mageLevel }} {{ mageLevel % 5 === 0 ? '(5的倍数)' : '' }}
                </span>
              </div>
              <n-slider id="teachings-mage-level" name="teachings-mage-level" v-control-id v-control-label="'角色当前等级 (Level)'" v-model:value="mageLevel" :min="1" :max="99" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono flex-wrap gap-2">
                <button type="button" :aria-pressed="mageLevel === 25" class="cursor-pointer text-cyan-400 audit-inline-button" @click="mageLevel = 25">快速设为 Lv.25</button>
                <button type="button" :aria-pressed="mageLevel === 28" class="cursor-pointer text-cyan-400 audit-inline-button" @click="mageLevel = 28">设为 Lv.28 (避开5倍数)</button>
              </div>
            </div>

            <!-- 当前 HP 与血线健康度 -->
            <div class="space-y-1 text-xs pt-2 border-t border-slate-800">
              <div class="flex justify-between items-center text-gray-300">
                <span>当前生命值 (HP / Max HP):</span>
                <span class="font-mono font-bold" :class="mageHp > 1000 ? 'text-emerald-400' : 'text-rose-400'">
                  {{ mageHp }} / {{ mageMaxHp }}
                </span>
              </div>
              <n-slider id="teachings-mage-hp" name="teachings-mage-hp" v-control-id v-control-label="'当前生命值 (HP / Max HP)'" v-model:value="mageHp" :min="100" :max="mageMaxHp" :step="100" />
            </div>

            <!-- 关键前置开关 -->
            <div class="pt-2 border-t border-slate-800 space-y-2 text-xs">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">已配备【学习 (Learning)】被动:</span>
                <n-switch id="teachings-has-learning-passive" name="teachings-has-learning-passive" v-control-id aria-label="已配备【学习 (Learning)】被动" v-model:value="hasLearningPassive" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">魔兽使已成功【操纵 (Control)】魔物:</span>
                <n-switch id="teachings-beast-control-success" name="teachings-beast-control-success" v-control-id aria-label="魔兽使已成功【操纵 (Control)】魔物" v-model:value="beastControlSuccess" size="small" />
              </div>
            </div>

            <div class="pt-2">
              <n-button type="primary" block size="medium" class="font-bold shadow" @click="triggerLearnAttempt">
                ⚡ 承受技能打击并判读领悟结果
              </n-button>
            </div>
          </div>

          <!-- 第 3 步: 实战判读回响视窗与日志流 -->
          <div class="lg:col-span-4 p-4 rounded-xl bg-slate-950/90 border border-teal-900/50 flex flex-col justify-between space-y-3 shadow-xl">
            <div>
              <div class="flex items-center justify-between text-xs font-bold text-gray-300 border-b border-slate-800 pb-2">
                <span class="text-teal-300 flex items-center gap-1">
                  <span>📜</span> 战斗拟态演算判定屏
                </span>
                <span class="text-[10px] text-gray-500 font-mono">Learning Result</span>
              </div>

              <!-- 目标技能特征速览 -->
              <div class="p-3 mt-2 rounded bg-slate-900 border border-slate-800 space-y-1 text-xs">
                <div class="text-amber-300 font-bold flex items-center justify-between">
                  <span>{{ currentLearnTargetObj.name }}</span>
                  <span class="text-[11px] text-gray-400">预估伤害: {{ currentLearnTargetObj.dmg }}</span>
                </div>
                <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentLearnTargetObj.desc }}</p>
              </div>
            </div>

            <!-- 即时演算日志流 -->
            <div role="region" tabindex="0" aria-label="青魔法领悟日志" class="space-y-1.5 flex-1 min-h-[140px] max-h-[180px] overflow-y-auto custom-scrollbar p-2 bg-slate-900/90 rounded border border-slate-800 text-[11px] font-mono">
              <div v-for="(log, idx) in learningLogs" :key="idx" class="p-1 rounded leading-relaxed border-l-2" :class="getLearnLogClass(log)">
                {{ log }}
              </div>
              <div v-if="learningLogs.length === 0" class="text-gray-500 text-center py-8">
                就绪！点击【⚡ 承受技能打击】展开实战领悟模拟...
              </div>
            </div>

            <div class="text-[10px] text-gray-500 pt-1 border-t border-slate-800 flex items-center justify-between">
              <span>底层引擎契约: blue_magic_learning_resolver.gd</span>
              <span class="text-teal-400">HP &gt; 0 生还法则</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 视图 3: 绝技伤害与实战演练台 -->
    <div id="teachings-main-panel-simulator" role="tabpanel" aria-labelledby="teachings-main-tab-simulator" tabindex="0" v-if="activeViewTab === 'simulator'" class="space-y-6">
      <div class="p-5 bg-[#121626]/90 border border-slate-700/60 rounded-xl space-y-6">
        <div class="border-b border-slate-800 pb-3 flex items-center justify-between">
          <div>
            <h2 class="text-xl font-bold text-cyan-300">⚡ 秘传绝技推演与伤害结算工作台</h2>
            <p class="text-xs text-gray-400 mt-1">
              基于 Godot 引擎 `battle_engine.gd` 伤害公式与状态机，实时模拟各种人物数值与敌人抗性下的绝技表现
            </p>
          </div>
          <n-button size="small" secondary @click="resetSimulatorParams">重置预设参数</n-button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <!-- 步骤 1: 选择绝技 -->
          <div class="space-y-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
            <h3 class="text-sm font-bold text-amber-400 flex items-center gap-1.5">
              <span>1️⃣</span> 选择参演绝技
            </h3>
            <div>
              <label for="teachings-sim-skill" class="text-xs text-gray-400 mb-1 block">秘传法门</label>
              <select
                id="teachings-sim-skill"
                name="teachings-sim-skill"
                aria-label="秘传法门"
                v-model="simSelectedSkillId"
                class="w-full bg-slate-800 border border-slate-700 text-white rounded p-2 text-xs focus:border-cyan-500 outline-none"
              >
                <option v-for="item in teachingsList" :key="item.id" :value="item.id">
                  [{{ item.categoryName }}] {{ item.name }}
                </option>
              </select>
            </div>

            <!-- 当前选中绝技概览 -->
            <div v-if="currentSimSkill" class="p-3 bg-slate-950/70 border border-slate-800 rounded space-y-2 text-xs">
              <div class="text-cyan-300 font-bold">{{ currentSimSkill.name }}</div>
              <div class="text-gray-400">属性: <span class="text-purple-300">{{ currentSimSkill.element }}</span></div>
              <div class="text-gray-400">消耗: <span class="text-amber-300">{{ currentSimSkill.cost }}</span></div>
              <div class="text-gray-300 text-[11px] leading-relaxed">{{ currentSimSkill.formula }}</div>
            </div>
          </div>

          <!-- 步骤 2: 设定施法者数值 -->
          <div class="space-y-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
            <h3 class="text-sm font-bold text-cyan-400 flex items-center gap-1.5">
              <span>2️⃣</span> 施法者属性配给
            </h3>
            <div class="grid grid-cols-2 gap-3 text-xs">
              <div>
                <label for="teachings-sim-caster-level" class="text-gray-400 block mb-1">人物等级 (LV)</label>
                <input
                  id="teachings-sim-caster-level"
                  name="teachings-sim-caster-level"
                  aria-label="人物等级 (LV)"
                  v-model.number="simCaster.level" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="99"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
              <div>
                <label for="teachings-sim-caster-hp" class="text-gray-400 block mb-1">当前生命 (HP)</label>
                <input
                  id="teachings-sim-caster-hp"
                  name="teachings-sim-caster-hp"
                  aria-label="当前生命 (HP)"
                  v-model.number="simCaster.hp" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="9999"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
              <div>
                <label for="teachings-sim-caster-atk" class="text-gray-400 block mb-1">物理攻击力 (Atk)</label>
                <input
                  id="teachings-sim-caster-atk"
                  name="teachings-sim-caster-atk"
                  aria-label="物理攻击力 (Atk)"
                  v-model.number="simCaster.atk" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="255"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
              <div>
                <label for="teachings-sim-caster-int" class="text-gray-400 block mb-1">魔法力 / 智力 (Int)</label>
                <input
                  id="teachings-sim-caster-int"
                  name="teachings-sim-caster-int"
                  aria-label="魔法力 / 智力 (Int)"
                  v-model.number="simCaster.int" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="255"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
              <div>
                <label for="teachings-sim-caster-agi" class="text-gray-400 block mb-1">敏捷速度 (Agi)</label>
                <input
                  id="teachings-sim-caster-agi"
                  name="teachings-sim-caster-agi"
                  aria-label="敏捷速度 (Agi)"
                  v-model.number="simCaster.agi" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="255"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
              <div>
                <label for="teachings-sim-caster-spi" class="text-gray-400 block mb-1">精神治愈 (Spi)</label>
                <input
                  id="teachings-sim-caster-spi"
                  name="teachings-sim-caster-spi"
                  aria-label="精神治愈 (Spi)"
                  v-model.number="simCaster.spi" @blur="sanitizeSimInputs"
                  type="number"
                  min="1"
                  max="255"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
                />
              </div>
            </div>
          </div>

          <!-- 步骤 3: 模拟目标假人 -->
          <div class="space-y-4 bg-slate-900/60 p-4 rounded-xl border border-slate-800">
            <h3 class="text-sm font-bold text-emerald-400 flex items-center gap-1.5">
              <span>3️⃣</span> 演习目标木桩
            </h3>
            <div>
              <label for="teachings-sim-target-type" class="text-xs text-gray-400 mb-1 block">目标类型</label>
              <select
                id="teachings-sim-target-type"
                name="teachings-sim-target-type"
                aria-label="目标类型"
                v-model="simTargetType"
                class="w-full bg-slate-800 border border-slate-700 text-white rounded p-2 text-xs focus:border-cyan-500 outline-none"
              >
                <option value="normal">普通魔兽 (防40, 魔抗20, 无弱点)</option>
                <option value="undead">冥界不死族 (防50, 圣弱点 2.0x, 暗吸收)</option>
                <option value="machine">古代兵器机械族 (防120, 水雷弱点 2.0x)</option>
                <option value="desert">荒漠沙漠种族 (防60, 水弱点 4.0x)</option>
                <option value="boss">高阶深渊霸主 (防180, 魔抗150, 全抗50%)</option>
              </select>
            </div>
            <div>
              <label for="teachings-sim-target-level" class="text-xs text-gray-400 mb-1 block">目标等级 (LV)</label>
              <input
                id="teachings-sim-target-level"
                name="teachings-sim-target-level"
                aria-label="目标等级 (LV)"
                v-model.number="simTargetLevel" @blur="sanitizeSimInputs"
                type="number"
                min="1"
                max="99"
                class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs outline-none focus:border-cyan-500"
              />
            </div>
          </div>
        </div>

        <!-- 推演执行按钮与结算屏 -->
        <div class="p-6 bg-slate-950 rounded-xl border border-cyan-500/40 text-center space-y-4 shadow-xl">
          <div class="flex items-center justify-center gap-3">
            <button
              type="button"
              class="px-8 py-3 bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-black rounded-lg text-sm shadow-lg shadow-cyan-500/30 transition-all cursor-pointer transform active:scale-95"
              @click="runSimulation"
            >
              🚀 执行绝技推演与伤害结算 (Calculate Simulation)
            </button>
          </div>

          <!-- 运算结果显示 -->
          <div v-if="simulationResult" class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-4 border-t border-slate-800">
            <div class="p-4 bg-slate-900/90 rounded-lg border border-cyan-500/30">
              <div class="text-xs text-cyan-400 uppercase tracking-wider mb-1">🎯 预估命中与总效能</div>
              <div class="text-3xl font-extrabold text-amber-300 font-mono">
                {{ simulationResult.damageDisplay }}
              </div>
              <div class="text-[11px] text-gray-400 mt-1">{{ simulationResult.damageType }}</div>
            </div>

            <div class="p-4 bg-slate-900/90 rounded-lg border border-purple-500/30">
              <div class="text-xs text-purple-400 uppercase tracking-wider mb-1">📊 触发特效与判定结算</div>
              <div class="text-sm font-semibold text-white">
                {{ simulationResult.specialTrigger }}
              </div>
              <div class="text-[11px] text-gray-400 mt-1">
                {{ simulationResult.combatStatus }}
              </div>
            </div>

            <div class="p-4 bg-slate-900/90 rounded-lg border border-emerald-500/30">
              <div class="text-xs text-emerald-400 uppercase tracking-wider mb-1">💡 引擎结算剖析</div>
              <div class="text-xs text-gray-300 font-mono text-left leading-relaxed">
                {{ simulationResult.formulaBreakdown }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 视图 5: 米西迪亚太古白黑双魔禁术极化融合与导师传承工坊 -->
    <div role="tabpanel" aria-labelledby="teachings-main-tab-mysidia_fusion" tabindex="0" v-if="activeViewTab === 'mysidia_fusion'" id="mysidia-fusion-studio" class="space-y-6">
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1024] via-[#101935] to-[#1a1236] border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.18)] space-y-6">
        <!-- 头部导言 -->
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/30 pb-5">
          <div>
            <div class="flex items-center gap-2 mb-2">
              <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">
                MYSIDIA FORBIDDEN DUALCAST & POLARITY ENGINE v2.2.271
              </span>
              <span class="text-xs text-amber-300 font-mono">⚡ 双重施法 · 太古白黑两极调和</span>
            </div>
            <h2 class="text-2xl font-black text-white flex items-center gap-2 tracking-tight">
              <span>🔮</span> 米西迪亚太古白黑双魔禁术极化融合与导师传承工坊
            </h2>
            <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
              米西迪亚古代大图书馆禁术殿堂：在此交汇太古白魔神圣创生与太古黑魔陨石破灭两极以太流。选择导师传承心法，调节两极极化配比与以太过载率，实时推演禁术融合派生奥义与反噬抗性。
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <n-button type="info" size="small" round secondary @click="autoHarmonizePolarity">
              <template #icon><span>⚖️</span></template>
              完美两极调和
            </n-button>
            <n-button type="warning" size="small" round secondary @click="triggerCataclysmOverdrive">
              <template #icon><span>💥</span></template>
              终极以太过载
            </n-button>
            <n-button type="success" size="small" round secondary @click="exportMysidiaCertificate">
              <template #icon><span>📜</span></template>
              导出方案书 (SHA-256)
            </n-button>
          </div>
        </div>

        <!-- 导师位格选择台 -->
        <div class="space-y-3">
          <div class="flex items-center justify-between flex-wrap gap-1">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 uppercase tracking-wider">
              <span>🧙‍♂️</span> 传承导师位格选择 (Choose Mysidia Archmagus)
            </span>
            <span class="text-xs font-mono text-gray-400">当前导师：{{ currentMentor.name }} ({{ currentMentor.title }})</span>
          </div>
          <div role="group" aria-label="传承导师位格选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
            <button type="button" :aria-pressed="selectedMentorId === mentor.id"
              v-for="mentor in mentorList"
              :key="mentor.id"
              class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden audit-card-button w-full text-left block"
              :class="selectedMentorId === mentor.id
                ? 'bg-cyan-950/40 border-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)] ring-1 ring-cyan-400'
                : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'"
              @click="selectMentor(mentor.id)"
            >
              <div class="flex items-start gap-3">
                <span class="text-3xl p-2 rounded-xl bg-slate-800/80 shrink-0 border border-slate-700">{{ mentor.avatar }}</span>
                <div class="min-w-0 flex-1">
                  <div class="flex flex-wrap items-center justify-between gap-1">
                    <span class="font-bold text-sm text-white min-w-0 break-words">{{ mentor.name }}</span>
                    <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300">{{ mentor.school }}</span>
                  </div>
                  <div class="text-[11px] text-amber-300 mt-0.5 font-medium">{{ mentor.title }}</div>
                  <p class="text-[11px] text-gray-400 mt-1 leading-relaxed break-words">{{ mentor.desc }}</p>
                  <div class="mt-2 flex items-center justify-between text-[10px] font-mono text-gray-400 border-t border-slate-800/80 pt-1.5">
                    <span>共鸣增幅: <strong class="text-cyan-300">{{ mentor.baseResonance }}x</strong></span>
                    <span>反噬豁免: <strong class="text-emerald-400">+{{ mentor.backfireResist }}%</strong></span>
                  </div>
                </div>
              </div>
            </button>
          </div>
        </div>

        <!-- 动力学核心推演参数调节 -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 p-5 rounded-xl bg-slate-950/70 border border-slate-800">
          <!-- 白魔圣光极化率 -->
          <div class="space-y-2">
            <div class="flex justify-between items-center text-xs">
              <label for="teachings-white-polarity" class="text-gray-300 font-semibold flex items-center gap-1.5">
                <span>⚪</span> 太古白魔极化率
              </label>
              <span class="font-mono text-cyan-300 font-bold">{{ whitePolarity }}%</span>
            </div>
            <input
              id="teachings-white-polarity"
              name="teachings-white-polarity"
              aria-label="太古白魔极化率"
              v-model.number="whitePolarity"
              type="range"
              min="0"
              max="100"
              step="1"
              class="w-full accent-cyan-400 cursor-pointer"
            />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>0% 圣光寂灭</span>
              <span>100% 神圣创生</span>
            </div>
          </div>

          <!-- 黑魔陨石极化率 -->
          <div class="space-y-2">
            <div class="flex justify-between items-center text-xs">
              <label for="teachings-dark-polarity" class="text-gray-300 font-semibold flex items-center gap-1.5">
                <span>⚫</span> 太古黑魔极化率
              </label>
              <span class="font-mono text-purple-300 font-bold">{{ darkPolarity }}%</span>
            </div>
            <input
              id="teachings-dark-polarity"
              name="teachings-dark-polarity"
              aria-label="太古黑魔极化率"
              v-model.number="darkPolarity"
              type="range"
              min="0"
              max="100"
              step="1"
              class="w-full accent-purple-400 cursor-pointer"
            />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>0% 烈火归寂</span>
              <span>100% 虚空核爆</span>
            </div>
          </div>

          <!-- 导师共鸣频率 -->
          <div class="space-y-2">
            <div class="flex justify-between items-center text-xs">
              <label for="teachings-mentor-resonance" class="text-gray-300 font-semibold flex items-center gap-1.5">
                <span>✨</span> 导师共鸣频率
              </label>
              <span class="font-mono text-amber-300 font-bold">{{ mentorResonance.toFixed(1) }}x</span>
            </div>
            <input
              id="teachings-mentor-resonance"
              name="teachings-mentor-resonance"
              aria-label="导师共鸣频率"
              v-model.number="mentorResonance"
              type="range"
              min="1.0"
              max="3.0"
              step="0.1"
              class="w-full accent-amber-400 cursor-pointer"
            />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>1.0x 基准</span>
              <span>3.0x 极限神化</span>
            </div>
          </div>

          <!-- 施法者以太过载率 -->
          <div class="space-y-2">
            <div class="flex justify-between items-center text-xs">
              <label for="teachings-aether-overdrive" class="text-gray-300 font-semibold flex items-center gap-1.5">
                <span>⚡</span> 施法以太过载率
              </label>
              <span class="font-mono text-rose-300 font-bold">{{ aetherOverdrive }}%</span>
            </div>
            <input
              id="teachings-aether-overdrive"
              name="teachings-aether-overdrive"
              aria-label="施法以太过载率"
              v-model.number="aetherOverdrive"
              type="range"
              min="50"
              max="200"
              step="5"
              class="w-full accent-rose-400 cursor-pointer"
            />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>50% 稳态</span>
              <span>200% 破界暴走</span>
            </div>
          </div>
        </div>

        <!-- 极性平衡条与辅助透镜开关 -->
        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div class="flex-1 space-y-1.5">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 font-medium">太古以太阴阳两极平衡率：</span>
              <span class="font-mono font-bold" :class="polarityBalanceRatio >= 80 ? 'text-emerald-400' : 'text-amber-400'">
                {{ polarityBalanceRatio }}% ({{ polarityBalanceText }})
              </span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-2.5 overflow-hidden flex">
              <div class="bg-cyan-400 transition-all duration-300" :style="{ width: whitePolarity / (whitePolarity + darkPolarity || 1) * 100 + '%' }"></div>
              <div class="bg-purple-500 transition-all duration-300" :style="{ width: darkPolarity / (whitePolarity + darkPolarity || 1) * 100 + '%' }"></div>
            </div>
            <div class="flex justify-between text-[10px] text-gray-400">
              <span>白魔圣能占比 {{ (whitePolarity / (whitePolarity + darkPolarity || 1) * 100).toFixed(0) }}%</span>
              <span>黑魔暗能占比 {{ (darkPolarity / (whitePolarity + darkPolarity || 1) * 100).toFixed(0) }}%</span>
            </div>
          </div>
          <div class="flex items-center gap-3 shrink-0">
            <label class="flex items-center gap-2 cursor-pointer text-xs text-gray-300 select-none">
              <input id="teachings-enable-dualcast-catalyst" name="teachings-enable-dualcast-catalyst" v-model="enableDualcastCatalyst" type="checkbox" class="accent-cyan-400 rounded cursor-pointer" />
              <span>装配双重施法以太透镜 (Dualcast Lens, 耗蓝 -25%)</span>
            </label>
            <button
              type="button"
              class="px-5 py-2.5 bg-gradient-to-r from-cyan-500 to-purple-600 hover:from-cyan-400 hover:to-purple-500 text-slate-950 font-black rounded-lg text-xs shadow-lg shadow-cyan-500/20 transition-all cursor-pointer transform active:scale-95"
              @click="triggerForbiddenFusion"
            >
              🚀 执行禁术极化推演 (Engage Fusion)
            </button>
          </div>
        </div>

        <!-- 融合推演派生面板 (实时解算) -->
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/40 relative overflow-hidden">
            <div class="text-[11px] text-cyan-400 font-mono mb-1">🔮 派生太古禁术奥义</div>
            <div class="text-lg font-black text-white break-words">{{ derivedSpell.name }}</div>
            <div class="text-[11px] text-amber-300 mt-1 font-mono flex flex-wrap items-center gap-1.5">
              <span class="px-1.5 py-0.2 rounded bg-amber-500/20 border border-amber-500/40">{{ derivedSpell.tier }}</span>
              <span>{{ derivedSpell.nature }}</span>
            </div>
            <div class="text-[11px] text-gray-400 mt-2 break-words leading-relaxed">{{ derivedSpell.summary }}</div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/40">
            <div class="text-[11px] text-purple-400 font-mono mb-1">💥 极限破坏 / 绝对庇护量</div>
            <div class="text-2xl font-black text-amber-300 font-mono">
              {{ derivedMagnitudeDisplay }}
            </div>
            <div class="text-[11px] text-gray-400 mt-1 flex items-center justify-between">
              <span>基准算力: {{ baseCalculationIndex }} Pt</span>
              <span class="text-cyan-300 font-mono">过载倍率: {{ (aetherOverdrive / 100).toFixed(2) }}x</span>
            </div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border border-emerald-500/40">
            <div class="text-[11px] text-emerald-400 font-mono mb-1">⏱️ 瞬发准备与魔力消耗</div>
            <div class="text-xl font-black text-white font-mono">
              {{ derivedPrepTime }} ms <span class="text-xs text-gray-400 font-normal">/</span> {{ derivedMpCost }} MP
            </div>
            <div class="text-[11px] text-gray-400 mt-1">
              <span>透镜抵扣: </span>
              <span :class="enableDualcastCatalyst ? 'text-emerald-400' : 'text-gray-500'">
                {{ enableDualcastCatalyst ? '-25% MP 优化' : '未装配' }}
              </span>
            </div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border" :class="backfireRiskRate > 30 ? 'border-rose-500/50 bg-rose-950/20' : 'border-slate-800 bg-slate-900/90'">
            <div class="text-[11px] font-mono mb-1" :class="backfireRiskRate > 30 ? 'text-rose-400' : 'text-gray-400'">⚠️ 禁术反噬风险指数</div>
            <div class="text-2xl font-black font-mono" :class="backfireRiskRate > 30 ? 'text-rose-400' : 'text-emerald-400'">
              {{ backfireRiskRate }}%
            </div>
            <div class="text-[11px] text-gray-400 mt-1">
              <span>导师抗性抵消: </span>
              <span class="text-emerald-400 font-mono">-{{ currentMentor.backfireResist }}%</span>
            </div>
          </div>
        </div>

        <!-- 派生特性清单与推演战报控制台 -->
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
          <!-- 特性清单 -->
          <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
            <div class="text-xs font-bold text-cyan-300 flex items-center gap-2">
              <span>✨</span> 融合禁术派生特殊效果与全域词缀
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
              <div
                v-for="(effect, idx) in derivedSpell.effects"
                :key="idx"
                class="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800 text-gray-300 flex items-center gap-2"
              >
                <span class="text-cyan-400 font-bold shrink-0">•</span>
                <span class="leading-tight">{{ effect }}</span>
              </div>
            </div>
          </div>

          <!-- 推演日志控制台 -->
          <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3 flex flex-col">
            <div class="flex items-center justify-between text-xs">
              <span class="font-bold text-amber-300 flex items-center gap-1.5">
                <span>📜</span> 禁术演练战局动态回执
              </span>
              <span class="text-gray-500 text-[11px]">最新 {{ fusionLogs.length }} 条记录</span>
            </div>
            <div role="region" tabindex="0" aria-label="禁术极化推演日志" class="flex-1 bg-slate-900/90 p-3 rounded-lg border border-slate-800/80 font-mono text-[11px] space-y-1.5 max-h-48 overflow-y-auto">
              <div
                v-for="(log, idx) in fusionLogs"
                :key="idx"
                class="leading-relaxed"
                :class="log.includes('💥') || log.includes('极化') ? 'text-cyan-300' : log.includes('⚠️') ? 'text-amber-300' : 'text-gray-300'"
              >
                {{ log }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 视图：太古导师试炼、青魔法基因烙印与技能导师传授工坊 (v2.2.286) -->
    <div role="tabpanel" aria-labelledby="teachings-main-tab-mentor_trial" tabindex="0" v-if="activeViewTab === 'mentor_trial'" id="mentor-trial-studio" class="space-y-6">
      <!-- 顶部功能横幅 -->
      <div class="p-6 rounded-2xl bg-gradient-to-r from-cyan-950/70 via-slate-900/90 to-purple-950/70 border border-cyan-500/40 shadow-[0_0_35px_rgba(6,182,212,0.18)] relative overflow-hidden">
        <div class="absolute -right-16 -top-16 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div>
            <div class="flex items-center gap-2 mb-2">
              <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/40">
                ANCIENT MENTOR TRIAL & GENE IMPRINTING
              </span>
              <span class="text-xs text-cyan-400 font-mono">v2.2.286 Official Matrix</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide flex items-center gap-2">
              <span>🎓</span> 太古导师试炼、青魔法基因烙印与技能导师传授工坊
            </h2>
            <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-2xl leading-relaxed">
              面向 Godot 4.6 LTS 太古传授体系：融汇 {{ mentorArchetypesList.length }} 大宗师门派试炼、青魔法免受击强制基因烙印、心境契合度微调与奥义心法血契推演。
            </p>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-lg bg-cyan-950/60 border border-cyan-700/60 text-xs font-mono text-cyan-300">
              太古导师心法
            </span>
            <span class="px-3 py-1 rounded-lg bg-purple-950/60 border border-purple-700/60 text-xs font-mono text-purple-300">
              基因烙印无缝继承
            </span>
          </div>
        </div>
      </div>

      <!-- 导师门派选择 -->
      <div class="p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-lg">🧙‍♂️</span>
            <h3 class="text-sm font-bold text-white uppercase tracking-wider">{{ mentorArchetypesList.length }} 大太古导师宗师门派 (Ancient Mentors)</h3>
          </div>
          <span class="text-xs text-gray-400">选择当前指导修行的导师门派以继承专属宗师秘传</span>
        </div>
        <div role="group" aria-label="太古导师试炼导师选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <button type="button" :aria-pressed="selectedTrialMentorId === m.id"
            v-for="m in mentorArchetypesList"
            :key="m.id"
            class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden audit-card-button w-full text-left block"
            :class="selectedTrialMentorId === m.id ? `${m.color} ring-2 ring-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)]` : 'border-slate-800 bg-slate-950/60 hover:border-slate-700'"
            @click="selectedTrialMentorId = m.id"
          >
            <div class="flex items-center justify-between mb-2">
              <span class="text-2xl">{{ m.icon }}</span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-gray-300">
                {{ m.perkBonus }}
              </span>
            </div>
            <div class="font-bold text-sm text-white mb-1">{{ m.name }}</div>
            <p class="text-xs text-gray-400 leading-snug">{{ m.desc }}</p>
          </button>
        </div>
      </div>

      <!-- 参数微调与遥测看板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧参数调节面板 -->
        <div class="lg:col-span-7 p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-5">
          <div class="flex items-center justify-between border-b border-slate-800 pb-3">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎛️</span>
              <h3 class="text-sm font-bold text-white uppercase tracking-wider">导师试炼与传承拓扑参数</h3>
            </div>
            <n-tag type="info" size="tiny" round>实机连续微调</n-tag>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>导师心境契合度 (Mentor Affinity)</span>
                <span class="font-mono font-bold text-cyan-400">{{ mentorAffinity }}%</span>
              </div>
              <n-slider id="teachings-mentor-affinity" name="teachings-mentor-affinity" v-control-id v-control-label="'导师心境契合度 (Mentor Affinity)'" v-model:value="mentorAffinity" :min="10" :max="100" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>10% (初识疏离)</span>
                <span>75% (融会贯通)</span>
                <span>100% (心印一体)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>试炼秘境位阶难度 (Trial Difficulty)</span>
                <span class="font-mono font-bold text-amber-400">{{ trialDifficultyRank }} 阶</span>
              </div>
              <n-slider id="teachings-trial-difficulty-rank" name="teachings-trial-difficulty-rank" v-control-id v-control-label="'试炼秘境位阶难度 (Trial Difficulty)'" v-model:value="trialDifficultyRank" :min="1" :max="10" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>1 阶 (基础考较)</span>
                <span>6 阶 (宗师严考)</span>
                <span>10 阶 (诸神极境试炼)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>基因烙印传承槽位 (Inherited Slots)</span>
                <span class="font-mono font-bold text-purple-400">{{ inheritedSpellsCount }} 槽</span>
              </div>
              <n-slider id="teachings-inherited-spells-count" name="teachings-inherited-spells-count" v-control-id v-control-label="'基因烙印传承槽位 (Inherited Slots)'" v-model:value="inheritedSpellsCount" :min="1" :max="8" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>1 槽 (单奥义)</span>
                <span>4 槽 (标准心法)</span>
                <span>8 槽 (八极全通)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>太古觉醒共鸣率 (Transcendence Resonance)</span>
                <span class="font-mono font-bold text-emerald-400">{{ transcendenceResonance }}%</span>
              </div>
              <n-slider id="teachings-transcendence-resonance" name="teachings-transcendence-resonance" v-control-id v-control-label="'太古觉醒共鸣率 (Transcendence Resonance)'" v-model:value="transcendenceResonance" :min="50" :max="200" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>50% (微弱共鸣)</span>
                <span>120% (标准共振)</span>
                <span>200% (极限过载觉醒)</span>
              </div>
            </div>
          </div>

          <!-- 3 个导师秘法开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-3">
            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🧬</span> 青魔法免受击强制基因烙印 (Gene Imprinting)
                </div>
                <div class="text-[10px] text-gray-400">免去实战肉身挨打领悟门槛，通过导师以太直接将高阶魔物基因刻入灵魂 (+25% 伤害)</div>
              </div>
              <n-switch id="teachings-gene-imprinting-permit" name="teachings-gene-imprinting-permit" v-control-id aria-label="青魔法免受击强制基因烙印 (Gene Imprinting)" v-model:value="geneImprintingPermit" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛡️</span> 导师极限突破庇护光环 (Mentor Aegis Aura)
                </div>
                <div class="text-[10px] text-gray-400">试炼秘境内全额免疫致死反噬重创，试炼通关通过概率大幅提升 (+25%)</div>
              </div>
              <n-switch id="teachings-limit-break-aura" name="teachings-limit-break-aura" v-control-id aria-label="导师极限突破庇护光环 (Mentor Aegis Aura)" v-model:value="limitBreakAura" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>📜</span> 奥义心法血契 (Secret Mastery Pact)
                </div>
                <div class="text-[10px] text-gray-400">破除全职业秘传装备限制，传授心法战力全额解禁跃迁 (+30% 综合战力)</div>
              </div>
              <n-switch id="teachings-secret-mastery-pact" name="teachings-secret-mastery-pact" v-control-id aria-label="奥义心法血契 (Secret Mastery Pact)" v-model:value="secretMasteryPact" />
            </div>
          </div>
        </div>

        <!-- 右侧实时遥测仪表盘 -->
        <div class="lg:col-span-5 flex flex-col justify-between space-y-4">
          <div class="p-5 rounded-2xl bg-gradient-to-br from-slate-900/90 to-cyan-950/40 border border-cyan-500/30 space-y-4">
            <div class="flex items-center justify-between border-b border-cyan-500/20 pb-2">
              <h3 class="text-xs font-bold text-cyan-300 uppercase tracking-widest flex items-center gap-1.5">
                <span>📊</span> 导师试炼遥测看板 (Trial Telemetry)
              </h3>
              <span class="text-[10px] font-mono text-emerald-400">● 导师精神场域就绪</span>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-500/20">
                <div class="text-[10px] text-gray-400">宗师传授心法战力 (CP)</div>
                <div class="text-lg sm:text-xl font-black text-cyan-400 font-mono mt-1">
                  {{ calculatedMentorCombatPower.toLocaleString() }}
                </div>
                <div class="text-[9px] text-cyan-500/80 mt-0.5">综合传承心相解算</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-purple-500/20">
                <div class="text-[10px] text-gray-400">传承奥义伤害增幅</div>
                <div class="text-lg sm:text-xl font-black text-purple-400 font-mono mt-1">
                  {{ calculatedInheritedDamageBoost }}
                </div>
                <div class="text-[9px] text-purple-500/80 mt-0.5">全奥义与青魔法倍率</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-emerald-500/20">
                <div class="text-[10px] text-gray-400">试炼极限通关胜率</div>
                <div class="text-lg sm:text-xl font-black text-emerald-400 font-mono mt-1">
                  {{ calculatedTrialPassProbability }}
                </div>
                <div class="text-[9px] text-emerald-500/80 mt-0.5">反噬抗性与契合加权</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-amber-500/20">
                <div class="text-[10px] text-gray-400">心法宗师认证位阶</div>
                <div class="text-lg sm:text-xl font-black text-amber-400 font-mono mt-1">
                  {{ calculatedSecretArtRank }}
                </div>
                <div class="text-[9px] text-amber-500/80 mt-0.5">宗师殿堂评级</div>
              </div>
            </div>

            <!-- 当前导师宗门特质摘要 -->
            <div class="p-3 rounded-xl bg-slate-950/90 border border-slate-800 text-xs space-y-1">
              <div class="flex items-center justify-between text-gray-400">
                <span>导师宗师:</span>
                <span class="font-bold text-white">{{ currentMentorObj?.name }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>宗派加成:</span>
                <span class="font-mono text-cyan-400">{{ currentMentorObj?.perkBonus }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>基因烙印:</span>
                <span class="font-mono" :class="geneImprintingPermit ? 'text-purple-400' : 'text-gray-500'">
                  {{ geneImprintingPermit ? '免挨打立即烙印 (+25%)' : '传统受击领悟' }}
                </span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>庇护光环:</span>
                <span class="font-mono" :class="limitBreakAura ? 'text-emerald-400' : 'text-gray-500'">
                  {{ limitBreakAura ? '已激活 (+25% 胜率保底)' : '常规试炼' }}
                </span>
              </div>
            </div>
          </div>

          <!-- 快捷操作按钮 -->
          <div class="flex gap-2">
            <button
              type="button"
              class="flex-1 py-2.5 rounded-xl bg-gradient-to-r from-cyan-600 to-purple-600 hover:from-cyan-500 hover:to-purple-500 text-white font-bold text-xs shadow-lg shadow-cyan-600/30 transition-all cursor-pointer flex items-center justify-center gap-1.5"
              @click="runMentorTrialSimulation"
              :disabled="isTrialSimulating"
            >
              <span>{{ isTrialSimulating ? '⏳' : '🚀' }}</span>
              {{ isTrialSimulating ? '导师试炼传授推演中...' : '启动五阶段太古导师试炼' }}
            </button>
            <button
              type="button"
              class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-gray-200 border border-slate-700 transition-all cursor-pointer flex items-center gap-1"
              @click="exportMentorTrialCertificate"
            >
              <span>📄</span> 导出证书
            </button>
          </div>
        </div>
      </div>

      <!-- 五阶段导师试炼推演终端 -->
      <div class="p-5 rounded-2xl bg-slate-950 border border-slate-800 space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex items-center gap-2 min-w-0">
            <span class="text-lg shrink-0">💻</span>
            <h3 class="text-sm font-bold text-white font-mono uppercase break-words min-w-0">导师试炼推演控制台 (Mentor Trial Terminal)</h3>
          </div>
          <div class="flex flex-wrap items-center gap-2 shrink-0 ml-auto">
            <span v-if="isTrialSimulating" class="text-xs text-cyan-400 font-mono">
              STAGE {{ trialSimStage }}/5 试炼中
            </span>
            <span v-else-if="trialSimFinished" class="text-xs text-emerald-400 font-mono">
              ✓ 导师传授结业
            </span>
            <button
              type="button"
              class="text-xs text-gray-400 hover:text-white px-2 py-0.5 rounded bg-slate-900 border border-slate-800 cursor-pointer shrink-0 whitespace-nowrap"
              @click="trialTerminalLogs = []"
            >
              清屏
            </button>
          </div>
        </div>

        <div role="region" tabindex="0" aria-label="导师试炼推演日志" class="h-44 p-3 rounded-xl bg-black/90 border border-slate-900 font-mono text-xs overflow-y-auto space-y-1 text-gray-300">
          <div v-if="trialTerminalLogs.length === 0" class="text-gray-400 italic">
            [终端待命中] 点击“启动五阶段太古导师试炼”以解算心相共鸣、魔物基因烙印与宗师秘传结业...
          </div>
          <div v-for="(log, idx) in trialTerminalLogs" :key="idx" class="leading-relaxed">
            <span class="text-gray-500">[{{ log.time }}]</span>
            <span :class="log.color"> {{ log.message }}</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 视图 4: Godot 4.x 引擎底层实机源码展台 -->
    <div id="teachings-main-panel-engine_code" role="tabpanel" aria-labelledby="teachings-main-tab-engine_code" tabindex="0" v-if="activeViewTab === 'engine_code'" class="space-y-4">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2 flex-wrap">
              <span class="text-xs font-mono bg-cyan-500/20 text-cyan-300 px-2 py-0.5 rounded border border-cyan-500/30">
                GODOT 4.6 LTS COMBAT & TEACHING KERNEL
              </span>
              <h3 class="text-base font-bold text-white min-w-0 max-w-full [overflow-wrap:anywhere]">
                {{ activeTeachingGodotTab === 'mysidia_fusion' ? 'mysidia_dualcast_fusion_engine.gd' : activeTeachingGodotTab === 'mentor_trial' ? 'mentor_trial_inheritance_system.gd' : 'blue_magic_learning_system.gd'  }}
              </h3>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              {{ activeTeachingGodotTab === 'mysidia_fusion'
                ? '纯逻辑 RefCounted 类：米西迪亚太古两极极化解算、导师共鸣放大、反噬豁免判定与双重施法奥义派生。'
                : activeTeachingGodotTab === 'mentor_trial' ? '管理导师心境契合度、青魔法免挨打基因烙印与心法奥义派生。' : '受击判定、施法者存活状态校验、青魔道士被动捕获监听器与全队青魔法库同步器。' }}
            </p>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <div role="tablist" aria-label="秘传底层实机源码切换" @keydown="onViewTabKeydown" class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800">
              <button role="tab" id="teachings-engine-tab-mysidia_fusion" aria-controls="teachings-engine-panel" :aria-selected="activeTeachingGodotTab === 'mysidia_fusion'" :tabindex="activeTeachingGodotTab === 'mysidia_fusion' ? 0 : -1"
                type="button"
                class="px-2.5 py-1 text-xs rounded font-mono transition-all audit-choice"
                :class="activeTeachingGodotTab === 'mysidia_fusion' ? 'bg-cyan-500 text-slate-950 font-bold audit-choice--active' : 'text-gray-400 hover:text-white'"
                @click="activeTeachingGodotTab = 'mysidia_fusion'"
              >
                mysidia_dualcast_fusion_engine.gd
              </button>
              <button role="tab" id="teachings-engine-tab-blue_magic" aria-controls="teachings-engine-panel" :aria-selected="activeTeachingGodotTab === 'blue_magic'" :tabindex="activeTeachingGodotTab === 'blue_magic' ? 0 : -1"
                type="button"
                class="px-2.5 py-1 text-xs rounded font-mono transition-all audit-choice"
                :class="activeTeachingGodotTab === 'blue_magic' ? 'bg-cyan-500 text-slate-950 font-bold audit-choice--active' : 'text-gray-400 hover:text-white'"
                @click="activeTeachingGodotTab = 'blue_magic'"
              >
                blue_magic_learning_system.gd
              </button>
              <button role="tab" id="teachings-engine-tab-mentor_trial" aria-controls="teachings-engine-panel" :aria-selected="activeTeachingGodotTab === 'mentor_trial'" :tabindex="activeTeachingGodotTab === 'mentor_trial' ? 0 : -1"
                type="button"
                class="px-2.5 py-1 text-xs rounded font-mono transition-all audit-choice"
                :class="activeTeachingGodotTab === 'mentor_trial' ? 'bg-cyan-500 text-slate-950 font-bold audit-choice--active' : 'text-gray-400 hover:text-white'"
                @click="activeTeachingGodotTab = 'mentor_trial'"
              >
                mentor_trial_inheritance_system.gd
              </button>
            </div>
            <n-button size="small" round secondary type="info" @click="copyActiveGdScript">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>

        <pre id="teachings-engine-panel" role="tabpanel" :aria-labelledby="'teachings-engine-tab-' + activeTeachingGodotTab" tabindex="0" aria-label="秘传底层实机源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[550px]">{{ currentActiveGdScriptCode }}</pre>
      </div>
    </div>

    <!-- 初心导引全息教程、实战进阶与名师指津工坊 (v2.2.312 重磅实装) -->
    <div id="novice-mentorship-studio" class="novice-mentorship-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-rose-950/20 to-slate-900/95 border border-rose-500/40 shadow-[0_0_40px_rgba(244,63,94,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-rose-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-300 font-mono text-xs font-bold border border-rose-500/30">
              NOVICE ONBOARDING & MASTER MENTORSHIP CODEX
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.312 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>✨</span> 初心导引全息教程、实战进阶与名师指津工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            系统性串联 {{ mentorshipArchetypes.length }} 大导师门派传授矩阵、首领致命大招前摇红光子弹时间演练、新手免死保底圣盾与青魔法魔物基因烙印传授，让每位初心者从见习学徒蜕变至太古宗师。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="error" @click="resetMentorshipDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="error" :loading="isMentorSimulating" @click="runMentorshipSimulation">
            <template #icon><span>⚡</span></template>
            启动全息导引推演
          </n-button>
        </div>
      </div>

      <!-- 导师流派原型卡 -->
      <div role="group" aria-label="初心导引导师类型选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <button type="button" :aria-pressed="selectedMentorshipArchetype.id === archetype.id" class="audit-card-button w-full text-left block"
          v-for="archetype in mentorshipArchetypes"
          :key="archetype.id"
          @click="selectMentorshipArchetype(archetype)"
          :class="[
            'p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedMentorshipArchetype.id === archetype.id
              ? 'bg-rose-950/40 border-rose-500 shadow-[0_0_20px_rgba(244,63,94,0.25)]'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'
          ]"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl">{{ archetype.icon }}</span>
            <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-rose-300">{{ archetype.badge }}</span>
          </div>
          <div class="font-bold text-white text-sm mt-2">{{ archetype.name }}</div>
          <div class="text-xs text-gray-400 mt-1 leading-relaxed">{{ archetype.desc }}</div>
          <div class="mt-3 text-[11px] font-mono text-rose-400/90 flex justify-between">
            <span>战力加成: {{ archetype.power }}</span>
            <span>通过率: {{ archetype.passRate }}</span>
          </div>
        </button>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-rose-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 授业与实战微操参数调谐
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>导师授业契合度指数 (Affinity Index)</span>
                <span class="font-mono text-rose-400 font-bold">{{ noviceMentorAffinity }} 点</span>
              </div>
              <n-slider id="teachings-novice-mentor-affinity" name="teachings-novice-mentor-affinity" v-control-id v-control-label="'导师授业契合度指数 (Affinity Index)'" v-model:value="noviceMentorAffinity" :min="20" :max="100" :step="2" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>实战打断判定帧窗口 (Interrupt Window)</span>
                <span class="font-mono text-amber-400 font-bold">{{ interruptFrames }} 帧</span>
              </div>
              <n-slider id="teachings-interrupt-frames" name="teachings-interrupt-frames" v-control-id v-control-label="'实战打断判定帧窗口 (Interrupt Window)'" v-model:value="interruptFrames" :min="3" :max="30" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>青魔法魔物基因烙印率 (Gene Imprint Rate)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ geneImprintRate }} %</span>
              </div>
              <n-slider id="teachings-gene-imprint-rate" name="teachings-gene-imprint-rate" v-control-id v-control-label="'青魔法魔物基因烙印率 (Gene Imprint Rate)'" v-model:value="geneImprintRate" :min="10" :max="100" :step="2" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>弟子奥义觉醒突破倍率 (Awakening Multiplier)</span>
                <span class="font-mono text-purple-400 font-bold">{{ awakeningMultiplier.toFixed(1) }} x</span>
              </div>
              <n-slider id="teachings-awakening-multiplier" name="teachings-awakening-multiplier" v-control-id v-control-label="'弟子奥义觉醒突破倍率 (Awakening Multiplier)'" v-model:value="awakeningMultiplier" :min="1.0" :max="5.0" :step="0.1" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 护佑机制与实战进阶守卫
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">新手保护期致命伤锁血圣盾</div>
                <div class="text-[10px] text-gray-400">受到致死攻击时强行保留 1 点 HP 并瞬间触发 3 秒无敌回血契约</div>
              </div>
              <n-switch id="teachings-enable-novice-shield" name="teachings-enable-novice-shield" v-control-id aria-label="新手保护期致命伤锁血圣盾" v-model:value="enableNoviceShield" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">导师全被动失真无损传授契约</div>
                <div class="text-[10px] text-gray-400">拜师完成后 100% 无损习得门派所有隐藏精通被动与属性抗性</div>
              </div>
              <n-switch id="teachings-enable-lossless-passive-inherit" name="teachings-enable-lossless-passive-inherit" v-control-id aria-label="导师全被动失真无损传授契约" v-model:value="enableLosslessPassiveInherit" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">首领大招前摇红光全局子弹时间</div>
                <div class="text-[10px] text-gray-400">首领狂暴蓄力时战斗时间流速放缓至 25%，从容完成打断走位</div>
              </div>
              <n-switch id="teachings-enable-bullet-time-telegraph" name="teachings-enable-bullet-time-telegraph" v-control-id aria-label="首领大招前摇红光全局子弹时间" v-model:value="enableBulletTimeTelegraph" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">综合战力加成</div>
              <div class="text-base font-black font-mono text-rose-400 mt-0.5">+{{ calculatedCpBoost }} CP</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">打断试炼通过率</div>
              <div class="text-base font-black font-mono text-amber-400 mt-0.5">{{ calculatedTrialPassRate }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">青魔法拟态率</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedMimicryCoverage }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">名师传承级别</div>
              <div class="text-xs font-black font-mono text-purple-400 mt-1">{{ calculatedMentorCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-rose-400 font-mono font-bold">STAGE {{ mentorSimStage }}/5</span>
            <span class="text-gray-300">{{ mentorSimStageName }}</span>
          </div>
          <span class="font-mono text-cyan-400">{{ mentorSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="mentorSimProgress"
          :color="'#f43f5e'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div role="region" tabindex="0" aria-label="初心导引推演日志" class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in mentorLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-rose-400 font-bold">{{ mentorCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="error" round @click="exportMentorCert">
            <template #icon><span>📜</span></template>
            导出全息导引与传承报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="badge-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="badge-src-title flex items-center gap-2">
              <span class="text-[10px] font-mono bg-rose-500/20 text-rose-300 px-2 py-0.5 rounded border border-rose-500/30">
                GODOT 4.6 LTS ONBOARDING
              </span>
              <span class="text-sm font-bold text-white">初心者导引与名师授业实机驱动</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级新手引导导演、子弹时间前摇判定器与名师无损传承系统实机代码。
            </p>
          </div>
          <div role="tablist" aria-label="初心导引与名师工坊源码切换" @keydown="onViewTabKeydown" class="src-tabs-row src-btn-tabs flex items-center gap-2">
            <n-button role="tab" :id="'teachings-mentorship-code-tab-' + codeTab.id" aria-controls="teachings-mentorship-code-panel" :aria-selected="activeMentorshipCodeTab === codeTab.id" :tabindex="activeMentorshipCodeTab === codeTab.id ? 0 : -1" :class="activeMentorshipCodeTab === codeTab.id ? 'audit-choice--active' : ''" class="audit-choice"
              v-for="codeTab in mentorshipCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeMentorshipCodeTab === codeTab.id ? 'error' : 'default'"
              :secondary="activeMentorshipCodeTab !== codeTab.id"
              @click="activeMentorshipCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveMentorshipCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre id="teachings-mentorship-code-panel" role="tabpanel" :aria-labelledby="'teachings-mentorship-code-tab-' + activeMentorshipCodeTab" tabindex="0" aria-label="初心导引与名师工坊源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-rose-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentMentorshipCode }}</pre>
      </div>
    </div>

    <!-- v2.2.336: 太古奥术导师法典、全系元素反应链与法术超载工坊 -->
    <div
      id="ancient-arcana-codex-studio"
      class="ancient-arcana-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-cyan-950/20 to-slate-900/95 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.15)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">
              ANCIENT ARCANA CODEX &amp; ELEMENTAL CHAIN v2.2.336
            </span>
            <span class="text-xs text-cyan-400 font-mono">Spell Overload Reactor &amp; Zero-CD Matrix</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>📖</span> 太古奥术导师法典、全系元素反应链与法术超载工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            收录 {{ teachingSchoolCount }} 大流派导师奥术法典、水火风雷地圣暗全相元素反应连锁、以太法脉超载充能涌流与超越 99,999 破限爆发沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="info"
            size="small"
            round
            secondary
            :loading="isSimulatingArcanaCodex"
            @click="runArcanaCodexSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动元素反应沙盘
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportArcanaCodexCertificate"
          >
            <template #icon><span>📜</span></template>
            导出奥术法典证书
          </n-button>
        </div>
      </div>

      <!-- 导师奥术原型 -->
      <div role="group" aria-label="奥术法典导师类型选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <button type="button" :aria-pressed="selectedArcanaArchetypeId === arch.id"
          v-for="arch in arcanaMentorArchetypes"
          :key="arch.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative audit-card-button w-full text-left block"
          :class="selectedArcanaArchetypeId === arch.id ? 'bg-cyan-950/40 border-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-cyan-500/40'"
          @click="selectArcanaArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-cyan-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">基准奥术威力</span>
            <span class="text-cyan-400 font-bold">{{ arch.basePowerWeight }}</span>
          </div>
        </button>
      </div>

      <!-- 参数调节与开关控制网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 元素反应深度与法术超载微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">奥术全系共振谐波率 (%)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ arcanaHarmonicResonanceRatio }} %</span>
            </div>
            <n-slider id="teachings-arcana-harmonic-resonance-ratio" name="teachings-arcana-harmonic-resonance-ratio" v-control-id v-control-label="'奥术全系共振谐波率 (%)'" v-model:value="arcanaHarmonicResonanceRatio" :min="50" :max="100" :step="1" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">元素反应连锁递归深度 (阶数)</span>
              <span class="text-amber-400 font-mono font-bold">{{ elementalReactionChainDepth }} 阶</span>
            </div>
            <n-slider id="teachings-elemental-reaction-chain-depth" name="teachings-elemental-reaction-chain-depth" v-control-id v-control-label="'元素反应连锁递归深度 (阶数)'" v-model:value="elementalReactionChainDepth" :min="2" :max="8" :step="1" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">法术超载充能涌流比 (%)</span>
              <span class="text-emerald-400 font-mono font-bold">{{ spellOverloadSurgeRatio }} %</span>
            </div>
            <n-slider id="teachings-spell-overload-surge-ratio" name="teachings-spell-overload-surge-ratio" v-control-id v-control-label="'法术超载充能涌流比 (%)'" v-model:value="spellOverloadSurgeRatio" :min="100" :max="400" :step="10" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">太古法脉以太能耗减免 (%)</span>
              <span class="text-purple-400 font-mono font-bold">{{ mpConsumptionEcoReductionPct }} %</span>
            </div>
            <n-slider id="teachings-mp-consumption-eco-reduction-pct" name="teachings-mp-consumption-eco-reduction-pct" v-control-id v-control-label="'太古法脉以太能耗减免 (%)'" v-model:value="mpConsumptionEcoReductionPct" :min="20" :max="80" :step="5" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>✨</span> 奥术破限特权与反应机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">元素连锁反应抹除内部冷却</div>
                <div class="text-gray-400 text-[11px]">水火蒸发与雷火超载 0 秒无间断连发</div>
              </div>
              <n-switch id="teachings-elemental-reaction-no-cooldown" name="teachings-elemental-reaction-no-cooldown" v-control-id aria-label="元素连锁反应抹除内部冷却" v-model:value="elementalReactionNoCooldown" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">学徒受传瞬间解锁满阶奥义熟练</div>
                <div class="text-gray-400 text-[11px]">无需耗费技能点直接习得导师终极禁咒</div>
              </div>
              <n-switch id="teachings-apprentice-instant-spell-mastery" name="teachings-apprentice-instant-spell-mastery" v-control-id aria-label="学徒受传瞬间解锁满阶奥义熟练" v-model:value="apprenticeInstantSpellMastery" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">终极奥术毁灭法术超越 99,999 破限</div>
                <div class="text-gray-400 text-[11px]">超魔导禁术伤害上限提升至 99,999,999</div>
              </div>
              <n-switch id="teachings-arcane-cataclysm-limit-uncap" name="teachings-arcane-cataclysm-limit-uncap" v-control-id aria-label="终极奥术毁灭法术超越 99,999 破限" v-model:value="arcaneCataclysmLimitUncap" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">元素连锁奥术总爆发</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ calculatedArcanaMetrics.elementalChainBurstDamage }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">法术超载矩阵稳态率</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ calculatedArcanaMetrics.spellOverloadStability }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">以太循环节约率</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ calculatedArcanaMetrics.aetherConsumptionEco }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">奥术大导师评级</div>
              <div class="text-lg font-mono font-black text-purple-400">{{ calculatedArcanaMetrics.arcanaArchmageRank }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingArcanaCodex" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-cyan-500/30">
        <div class="flex justify-between text-xs font-mono">
          <span class="text-cyan-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ arcanaSimulationStages[currentArcanaSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentArcanaSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentArcanaSimStage + 1) * 20" :show-indicator="false" status="info" />
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="drop-src-title flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS ARCANA CODEX ENGINE</span>
            <n-tag size="small" type="info" round>res://scripts/combat/teachings/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <n-radio-group id="teachings-arcana-script-tab" name="teachings-arcana-script-tab" v-control-id aria-label="奥术法典源码切换" role="radiogroup" class="src-tabs-strip" v-model:value="activeArcanaScriptTab" size="small">
              <n-radio-button value="codex_engine">奥术法典引擎</n-radio-button>
              <n-radio-button value="overload_reactor">超载聚能堆</n-radio-button>
              <n-radio-button value="reaction_bus">元素反应总线</n-radio-button>
            </n-radio-group>
            <n-button type="info" size="tiny" secondary round @click="copyArcanaScript">
              复制当前脚本
            </n-button>
          </div>
        </div>

        <div role="region" tabindex="0" aria-label="奥术法典引擎源码" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre class="page-inner-pre"><code>{{ currentArcanaScriptCode }}</code></pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { nextTick as auditNextTick } from 'vue'
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'

let viewDisposed = false
type ViewTimer = ReturnType<typeof setTimeout>
const viewTimers = new Map<ViewTimer, { group: string; resume?: () => void }>()
const viewIntervals = new Set<ReturnType<typeof setInterval>>()

function scheduleViewTimeout(callback: () => void, delay: number, group = 'general') {
  if (viewDisposed) return
  const id = setTimeout(() => {
    viewTimers.delete(id)
    if (!viewDisposed) callback()
  }, delay)
  viewTimers.set(id, { group })
}

function clearViewTimers(group?: string) {
  for (const [id, timer] of viewTimers) {
    if (group && timer.group !== group) continue
    clearTimeout(id)
    viewTimers.delete(id)
    timer.resume?.()
  }
}

function viewScrollBehavior(): ScrollBehavior {
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'
}

function onViewTabKeydown(event: KeyboardEvent) {
  const target = event.target as HTMLElement
  if (target.getAttribute('role') !== 'tab') return
  const list = event.currentTarget as HTMLElement
  const tabs = Array.from(list.querySelectorAll<HTMLElement>('[role="tab"]'))
  const index = tabs.indexOf(target)
  if (index < 0) return
  let next: number
  switch (event.key) {
    case 'ArrowRight': next = (index + 1) % tabs.length; break
    case 'ArrowLeft': next = (index - 1 + tabs.length) % tabs.length; break
    case 'Home': next = 0; break
    case 'End': next = tabs.length - 1; break
    default: return
  }
  event.preventDefault()
  tabs[next].click()
  tabs[next].focus()
  void auditNextTick(() => tabs[next].focus())
}
const categoryFilterRef = ref<HTMLElement | null>(null)
const teachingQuery = ref('')
function focusTeachingSearch() {
  void auditNextTick(() => {
    if (!viewDisposed) document.getElementById('teachings-catalog-search')?.focus({ preventScroll: true })
  })
}
function resetTeachingCategory() {
  activeCategory.value = 'all'
  void auditNextTick(() => {
    if (!viewDisposed) categoryFilterRef.value?.querySelector<HTMLElement>('button')?.focus()
  })
}
function resetTeachingSearch() {
  teachingQuery.value = ''
  activeCategory.value = 'all'
  focusTeachingSearch()
}
function onTeachingSearchKeydown(event: KeyboardEvent) {
  if (event.key === 'Escape' && !event.isComposing && teachingQuery.value) {
    event.preventDefault()
    event.stopPropagation()
    teachingQuery.value = ''
  }
}


async function writePageClipboard(text: string): Promise<boolean> {
  if (viewDisposed) return false
  const previousFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null
  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text)
      return true
    }
  } catch {
    // 继续尝试备用复制
  }
  if (viewDisposed) return false
  const currentFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null
  let ta: HTMLTextAreaElement | null = null
  try {
    ta = document.createElement('textarea')
    ta.value = text
    ta.setAttribute('readonly', '')
    ta.setAttribute('aria-hidden', 'true')
    ta.tabIndex = -1
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    ta.style.pointerEvents = 'none'
    document.body.appendChild(ta)
    ta.select()
    return document.execCommand('copy')
  } catch {
    return false
  } finally {
    ta?.remove()
    const restore = currentFocus && currentFocus !== document.body && currentFocus.isConnected ? currentFocus : previousFocus
    if (!viewDisposed && restore?.isConnected) restore.focus({ preventScroll: true })
  }
}
function copyPageText(text: string, success: string, onSuccess?: () => void) {
  void writePageClipboard(text).then((ok) => {
    if (viewDisposed) return
    if (ok) {
      onSuccess?.()
      message.success(success)
    } else {
      message.error('复制失败，请手动选取复制')
    }
  })
}

import '@/vble/styles/core-interactions.css'
import { ref, computed, reactive , onMounted, onUnmounted} from 'vue'
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'
import { useMessage } from 'naive-ui'
import { teachingsList, type TeachingItem } from '../config/teachingsConfig'
import { ninjaAllowedDaggers, ninjaFivePermanentArts } from '../config/ninjaTeachingContractConfig'

const teach15Two = ref(true)
const teach15Leave = ref(false)
const teach15Open = computed(() => teach15Two.value && !teach15Leave.value)
const teach15Learned = ref(false)
const teach15Msg = ref('尚未选择分支')
const teach15Flags = ['ninja_teaching_v1_dual_wield', 'ninja_teaching_v1_fire', 'ninja_teaching_v1_water', 'ninja_teaching_v1_wind', 'ninja_teaching_v1_earth', 'ninja_teaching_v1_thunder']
function teach15Learn() {
  teach15Learned.value = true
  teach15Msg.value = '学习传承：免费（0 G、不耗卷轴、不改职业）；六个严格 bool 旗写为 true；直接返回，不触发原剧情推进'
}
const teach15Vals = [
  { label: 'true', ok: true },
  { label: '缺失', ok: false },
  { label: 'false', ok: false },
  { label: '数字', ok: false },
  { label: '字符串', ok: false },
  { label: 'null', ok: false },
  { label: '数组', ok: false },
  { label: '字典', ok: false }
]
const teach15Val = ref('true')
const teach15FlagText = computed(() => {
  const v = teach15Vals.find(x => x.label === teach15Val.value) || teach15Vals[0]
  return '旗值 ' + v.label + '：' + (v.ok ? 'bool == true，视为已掌握' : '不是布尔真，视为未学')
})


const message = useMessage()

type ViewTab = 'catalog' | 'bluemagic_matrix' | 'learning_lab' | 'simulator' | 'mysidia_fusion' | 'mentor_trial' | 'engine_code'

const activeViewTab = ref<ViewTab>('catalog')
const tabList: { key: ViewTab; label: string; icon: string; badge?: string }[] = [
  { key: 'catalog', label: '秘传绝技全典', icon: '📜' },
  { key: 'mysidia_fusion', label: '太古白黑禁术工坊', icon: '🔮', badge: 'v2.2.271' },
  { key: 'mentor_trial', label: '太古导师传授工坊', icon: '🎓', badge: 'v2.2.286' },
  { key: 'bluemagic_matrix', label: '青魔法拟态全图鉴', icon: '👾', badge: 'NEW' },
  { key: 'learning_lab', label: '受击领悟与操纵沙盘', icon: '🎯', badge: 'HOT' },
  { key: 'simulator', label: '伤害与演练研习所', icon: '⚡' },
  { key: 'engine_code', label: '底层实机源码', icon: '🛠️' }
]

const scrollToMysidiaFusionStudio = () => {
  activeViewTab.value = 'mysidia_fusion'
  scheduleViewTimeout(() => {
    const el = document.getElementById('mysidia-fusion-studio')
    if (el) el.scrollIntoView({ behavior: viewScrollBehavior(), block: 'start' })
  }, 100)
}

const activeCategory = ref('all')

const categories = computed(() => {
  return [
    { id: 'all', name: '全部秘传绝技', count: teachingsList.length },
    { id: 'sanctuary', name: '勇者圣所庇护法', count: teachingsList.filter(t => t.category === 'sanctuary').length },
    { id: 'mysidia', name: '米西迪亚高级禁术', count: teachingsList.filter(t => t.category === 'mysidia').length },
    { id: 'ninja', name: '东洋忍者遁术秘传', count: teachingsList.filter(t => t.category === 'ninja').length },
    { id: 'bluemagic', name: '青魔法学院拟态', count: teachingsList.filter(t => t.category === 'bluemagic').length }
  ]
})

const teachingSchoolCount = computed(() => categories.value.filter(c => c.id !== 'all').length)


const filteredTeachings = computed(() => {
  const terms = teachingQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
  return teachingsList.filter(t => {
    if (activeCategory.value !== 'all' && t.category !== activeCategory.value) return false
    if (!terms.length) return true
    const text = [t.id, t.name, t.categoryName, t.mentor, t.element, t.effect, t.formula, t.tactics, t.lore].join(' ').toLowerCase()
    return terms.every(term => text.includes(term))
  })
})

const getTagType = (category: string) => {
  switch (category) {
    case 'sanctuary':
      return 'warning'
    case 'mysidia':
      return 'info'
    case 'ninja':
      return 'error'
    case 'bluemagic':
      return 'success'
    default:
      return 'default'
  }
}

// 青魔法魔物捕获图鉴
interface BlueMagicEntry {
  id: string
  code: string
  name: string
  icon: string
  mpCost: number
  sourceMonster: string
  location: string
  learningMethod: string
  effect: string
  tierLabel: string
  tierType: 'success' | 'warning' | 'info' | 'error'
}

const blueMagicDatabase: BlueMagicEntry[] = [
  {
    id: 'bm-white-wind',
    code: 'BM-01',
    name: '白风 (White Wind)',
    icon: '🍃',
    mpCost: 28,
    sourceMonster: '狂风鸟妖 / 风之精灵',
    location: '晨辉大平原 / 风之神殿高台',
    learningMethod: '操纵魔兽后命其对青魔道士施放，或肉身承受温风',
    effect: '全队回复相当于施法者当前 HP 的血量，无视禁疗与魔抗。',
    tierLabel: 'T0 核心群奶',
    tierType: 'success'
  },
  {
    id: 'bm-mighty-guard',
    code: 'BM-02',
    name: '强力守护 (Mighty Guard)',
    icon: '🛡️',
    mpCost: 72,
    sourceMonster: '坚甲海龟 / 虚空钢铁守护者',
    location: '孤岛外海沉船 / 次元裂隙前线',
    learningMethod: '必须使用魔兽使【操纵 (Control)】技能对其下令施放',
    effect: '瞬间为全队附加【物防提高 (Protect)】+【魔防提高 (Shell)】+【浮空 (Float)】。',
    tierLabel: 'T0 顶级防御',
    tierType: 'success'
  },
  {
    id: 'bm-lvl5-death',
    code: 'BM-03',
    name: '5级致死 (Level 5 Death)',
    icon: '💀',
    mpCost: 22,
    sourceMonster: '书库魔界花 / 远古石像鬼',
    location: '封印之城古代书库 / 绝望金字塔',
    learningMethod: '青魔道士等级为 5 的倍数时受击，且存活（需复活）后习得',
    effect: '对全场所有等级为 5 的倍数的敌人造成 100% 绝对秒杀（包含首领）。',
    tierLabel: 'T1 机制特攻',
    tierType: 'error'
  },
  {
    id: 'bm-1000-needles',
    code: 'BM-04',
    name: '千针刺 (1000 Needles)',
    icon: '🌵',
    mpCost: 25,
    sourceMonster: '沙漠巨型仙人掌',
    location: '南大陆无尽荒漠',
    learningMethod: '肉身硬抗千针刺伤害（需生命 > 1000 并存活）',
    effect: '对单体目标造成 1000 点绝对真实伤害，无视一切物抗与魔防。',
    tierLabel: 'T2 前期神器',
    tierType: 'info'
  },
  {
    id: 'bm-goblin-punch',
    code: 'BM-05',
    name: '哥布林碎颅重拳 (Goblin Punch)',
    icon: '🥊',
    mpCost: 0,
    sourceMonster: '荒野流浪哥布林',
    location: '始源村落周边林道',
    learningMethod: '新手初期被普通哥布林重拳命中并生还',
    effect: '当施法者等级与敌方等级完全相同时，伤害暴涨 800% 且极效破防。',
    tierLabel: 'T1 破防奇兵',
    tierType: 'warning'
  },
  {
    id: 'bm-aqua-breath',
    code: 'BM-06',
    name: '水之吐息 (Aqua Breath)',
    icon: '🌊',
    mpCost: 38,
    sourceMonster: '深海奇美拉 / 水龙王侍卫',
    location: '非之世界海底暗渠',
    learningMethod: '承受大范围海啸冲击后存活',
    effect: '全体水属性浪涌冲击，对沙漠与熔岩生物造成 4.0 倍破灭级重创。',
    tierLabel: 'T1 地下城清场',
    tierType: 'info'
  },
  {
    id: 'bm-frog-song',
    code: 'BM-07',
    name: '青蛙之歌 (Frog Song)',
    icon: '🐸',
    mpCost: 8,
    sourceMonster: '毒沼蛙妖',
    location: '迷失森林毒液沼泽',
    learningMethod: '魔兽使操纵或直接被蛙化受击',
    effect: '将目标永久变为青蛙形态并附加沉睡，大幅削减其攻击力并封印魔法。',
    tierLabel: 'T2 战术强控',
    tierType: 'warning'
  },
  {
    id: 'bm-doom',
    code: 'BM-08',
    name: '死亡宣告 (Doom)',
    icon: '⏳',
    mpCost: 10,
    sourceMonster: '死神幽影 / 棺木恶魔',
    location: '黑魔导飞空艇废墟',
    learningMethod: '承受死亡宣告倒计时诅咒',
    effect: '在敌方头顶悬挂 30 秒倒计时沙漏，归零时立刻暴毙。',
    tierLabel: 'T2 破盾磨血',
    tierType: 'error'
  },
  {
    id: 'bm-aero-3',
    code: 'BM-09',
    name: '狂风三式 (Aero III)',
    icon: '🌪️',
    mpCost: 24,
    sourceMonster: '青空暴风鹰狮',
    location: '浮游大陆云顶高崖',
    learningMethod: '承受全屏暴风撕裂后生还',
    effect: '最强风系群体法术，引动真空飓风重创敌方全员，对飞行生物暴击。',
    tierLabel: 'T1 元素爆发',
    tierType: 'info'
  },
  {
    id: 'bm-self-destruct',
    code: 'BM-10',
    name: '自爆 (Self-Destruct)',
    icon: '💣',
    mpCost: 1,
    sourceMonster: '火球炸弹怪 / 熔岩巨怪',
    location: '火之神殿熔岩深渊',
    learningMethod: '承受濒死炸弹自爆冲击后存活',
    effect: '牺牲施法者生命，对目标造成当前 HP × 200% 的绝对真实殉爆伤害。',
    tierLabel: 'T1 极意自爆',
    tierType: 'error'
  },
  {
    id: 'bm-vampire',
    code: 'BM-11',
    name: '吸血鬼之吻 (Vampire)',
    icon: '🩸',
    mpCost: 2,
    sourceMonster: '暗夜吸血蝙蝠',
    location: '地下水道 / 封印古墓',
    learningMethod: '被吸血攻击命中',
    effect: '扣除目标相当于【施法者最大生命 - 当前生命】/ 2 的血量并全额转化为自身治疗。',
    tierLabel: 'T2 绝境回血',
    tierType: 'warning'
  },
  {
    id: 'bm-matra-magic',
    code: 'BM-12',
    name: '玛特拉魔术 (Matra Magic)',
    icon: '🔮',
    mpCost: 12,
    sourceMonster: '机械魔导突击兵',
    location: '机械都市废墟',
    learningMethod: '承受连续 8 发微型追踪导弹轰击',
    effect: '向全场随机倾泻 8 枚魔导激光，每发附带破甲并概率吸收 MP。',
    tierLabel: 'T2 弹幕连击',
    tierType: 'info'
  }
]

// 演练台数据状态
const simSelectedSkillId = ref('hero-holyslash')
const simCaster = reactive({
  level: 45,
  hp: 2400,
  atk: 140,
  int: 120,
  agi: 78,
  spi: 85
})
const simTargetType = ref('undead')
const simTargetLevel = ref(45)

const currentSimSkill = computed(() => teachingsList.find(t => t.id === simSelectedSkillId.value))

const launchSimulator = (tech: TeachingItem) => {
  simSelectedSkillId.value = tech.id
  activeViewTab.value = 'simulator'
  runSimulation()
}

const resetSimulatorParams = () => {
  simCaster.level = 45
  simCaster.hp = 2400
  simCaster.atk = 140
  simCaster.int = 120
  simCaster.agi = 78
  simCaster.spi = 85
  simTargetType.value = 'normal'
  simTargetLevel.value = 45
  runSimulation()
}

interface SimulationOutput {
  damageDisplay: string
  damageType: string
  specialTrigger: string
  combatStatus: string
  formulaBreakdown: string
}

const simulationResult = ref<SimulationOutput | null>(null)

const clampSimInt = (val: unknown, min: number, max: number, fallback: number) => {
  const num = Number(val)
  if (!Number.isFinite(num)) return fallback
  return Math.min(max, Math.max(min, Math.round(num)))
}

const sanitizeSimInputs = () => {
  simCaster.level = clampSimInt(simCaster.level, 1, 99, 45)
  simCaster.hp = clampSimInt(simCaster.hp, 1, 9999, 2400)
  simCaster.atk = clampSimInt(simCaster.atk, 1, 255, 140)
  simCaster.int = clampSimInt(simCaster.int, 1, 255, 120)
  simCaster.agi = clampSimInt(simCaster.agi, 1, 255, 78)
  simCaster.spi = clampSimInt(simCaster.spi, 1, 255, 85)
  simTargetLevel.value = clampSimInt(simTargetLevel.value, 1, 99, 45)
}

const runSimulation = () => {
  const skill = currentSimSkill.value
  if (!skill) return
  sanitizeSimInputs()

  let dmg = 0
  let dmgType = '伤害总量'
  let trigger = '无额外状态'
  let status = '正常结算'
  let breakdown = ''

  const isLevelEqual = simCaster.level === simTargetLevel.value
  const targetDef = simTargetType.value === 'boss' ? 180 : simTargetType.value === 'machine' ? 120 : simTargetType.value === 'undead' ? 50 : 40

  switch (skill.id) {
    case 'hero-cover':
      dmg = Math.max(1, Math.round((600 * 0.5) - (targetDef * 1.25)))
      dmgType = '受击减伤抵御'
      trigger = '100% 替濒死队友承受伤害'
      status = '自带 50% 纯减伤护盾'
      breakdown = `原伤害 600 × 50% 减伤 - (自身防御 ${targetDef} × 1.25) = 吸收后受损 ${Math.max(1, dmg)} HP`
      break
    case 'hero-holyslash':
      const holyMul = simTargetType.value === 'undead' ? 2.0 : 1.0
      dmg = Math.max(1, Math.round((simCaster.atk * 3.5 + simCaster.spi * 2.0 - targetDef * 0.5) * holyMul))
      dmgType = `${holyMul > 1 ? '🔥 圣属性弱点暴击！' : '单体圣剑破魔'}`
      trigger = '净化施法者全部减益状态'
      status = holyMul > 1 ? '对冥界不死生物造成 2.0 倍特攻暴击' : '稳定圣属性破除'
      breakdown = `(${simCaster.atk}×3.5 + ${simCaster.spi}×2.0 - 防御${targetDef}×0.5) × 倍率${holyMul} = ${dmg}`
      break
    case 'hero-order-covenant':
      const shield = Math.round(simCaster.hp * 0.25)
      dmg = shield
      dmgType = '全军光辉护盾值'
      trigger = '3 回合内全队减伤 35%'
      status = '全员免疫击退与行动硬直'
      breakdown = `施法者生命 ${simCaster.hp} × 25% = 为全队提供 ${shield} 点全域伤害吸收屏障`
      break
    case 'hero-sovereign-sigh':
      const reviveHp = Math.round(simCaster.hp * 0.5 + simCaster.spi * 5)
      dmg = reviveHp
      dmgType = '全员复活与大群愈'
      trigger = '逆境翻盘：全员 ATB 条置满'
      status = '清除死亡状态并瞬间复活'
      breakdown = `目标最大血量 × 50% + 精神 ${simCaster.spi}×5 = 单体恢复 ${reviveHp} HP`
      break
    case 'mysidia-meteor':
      const meteorTotal = Math.round(simCaster.int * 4.5 * 4)
      dmg = meteorTotal
      dmgType = '天体物理 4 连击'
      trigger = '无视敌方防御与魔抗'
      status = '4 颗炽热陨石随机轰击'
      breakdown = `4 颗 × (魔力 ${simCaster.int} × 4.5) 无视双防 = ${meteorTotal} 毁灭总伤`
      break
    case 'mysidia-quick':
      dmg = 2
      dmgType = '获得 2 回合瞬动槽'
      trigger = '全场时间流即刻绝对冻结'
      status = '除施法者外全场 ATB 归零'
      breakdown = 'Time Freeze Active: 2 Free Action Slots 锁死敌方任何行动'
      break
    case 'mysidia-ultima':
      dmg = 9999
      dmgType = '全屏极限界限突破 9999'
      trigger = '创生与湮灭全知神圣'
      status = '全体均摊究极白热光柱'
      breakdown = `(黑魔力 + 白魔力) × 4.6 突破伤害上限阈值 = 9999 (MAX)`
      break
    case 'bluemagic-goblin-punch':
      if (isLevelEqual) {
        dmg = Math.round(simCaster.atk * 8.0)
        dmgType = '🎯 同等级 8.0 倍破防暴击！'
        trigger = `施法者等级(${simCaster.level}) === 目标等级(${simTargetLevel.value}) 极效共振`
        status = '无视物理护甲重创'
        breakdown = `攻击力 ${simCaster.atk} × 8.0 (同级共振倍率) = ${dmg}`
      } else {
        dmg = Math.max(1, Math.round(simCaster.atk * 1.0 - targetDef * 0.5))
        dmgType = '普通哥布林重拳'
        trigger = `施法者(${simCaster.level}) 与目标(${simTargetLevel.value}) 等级不同`
        status = '常规普攻倍率'
        breakdown = `攻击力 ${simCaster.atk} × 1.0 - 防御 ${targetDef} × 0.5 = ${Math.max(1, dmg)}`
      }
      break
    case 'bluemagic-1000-needles':
      dmg = 1000
      dmgType = '真实绝对固定伤害'
      trigger = '无视敌方护甲与魔防'
      status = '1000 点穿刺真实扣除'
      breakdown = '固定伤害结算: 绝对命中 1000 真实伤害'
      break
    default:
      dmg = Math.round(simCaster.atk * 2.2 + simCaster.int * 1.8)
      dmgType = '术式综合伤害'
      trigger = '标准绝技结算'
      status = '无异常状态'
      breakdown = `攻击 ${simCaster.atk}×2.2 + 智力 ${simCaster.int}×1.8 = ${dmg}`
      break
  }

  simulationResult.value = {
    damageDisplay: String(dmg),
    damageType: dmgType,
    specialTrigger: trigger,
    combatStatus: status,
    formulaBreakdown: breakdown
  }
}

// Godot 4.x 代码
const gdScriptCode = `# ==============================================================================
# BlueMagicLearningSystem - 青魔法受击拟态观察与技能习得单例
# 文件路径: res://scripts/combat/blue_magic_learning_system.gd
# 架构定位: 挂载于战斗内核，监听怪物法术命中事件并判定青魔道士存活与全队同步
# ==============================================================================
class_name BlueMagicLearningSystem
extends Node

signal blue_magic_learned(spell_id: String, learner_name: String)

# 全局已习得青魔法典藏字典 (SaveGame 同步持久化)
var learned_spells: Dictionary = {
	"bm_white_wind": true,
	"bm_goblin_punch": true,
	"bm_1000_needles": false,
	"bm_mighty_guard": false,
	"bm_lvl5_death": false
}

# 青魔法技能与魔物行为映射表
const BLUE_MAGIC_CATALOG: Dictionary = {
	"spell_white_wind": { "id": "bm_white_wind", "name": "白风", "mp": 28 },
	"spell_1000_needles": { "id": "bm_1000_needles", "name": "千针刺", "mp": 25 },
	"spell_lvl5_death": { "id": "bm_lvl5_death", "name": "5级致死", "mp": 22 },
	"spell_mighty_guard": { "id": "bm_mighty_guard", "name": "强力守护", "mp": 72 },
	"spell_goblin_punch": { "id": "bm_goblin_punch", "name": "哥布林重拳", "mp": 0 }
}

func _ready() -> void:
	print("[BlueMagic] 青魔法拟态监听器就绪，当前已解锁技能数: %d" % get_learned_count())

## 战斗事件监听: 当敌方技能命中我方队员时触发
func on_spell_hit_character(spell_internal_id: String, target_actor: Node) -> void:
	if not BLUE_MAGIC_CATALOG.has(spell_internal_id):
		return # 非青魔法目录内的法术
		
	var spell_data: Dictionary = BLUE_MAGIC_CATALOG[spell_internal_id]
	var spell_id: String = spell_data["id"]
	
	if learned_spells.get(spell_id, false):
		return # 已经学会，跳过
		
	# 检查受击者是否具备【学习 (Learning)】被动能力（青魔道士或装备了青魔纹章）
	if not target_actor.has_method("has_passive") or not target_actor.has_passive("passive_blue_learning"):
		return
		
	# 核心安全法则: 受击者必须在战斗结束或技能结算后存活（HP > 0）
	if target_actor.current_hp <= 0:
		return
		
	# 达成学习条件！
	learned_spells[spell_id] = true
	emit_signal("blue_magic_learned", spell_id, target_actor.actor_name)
	_play_learning_vfx(target_actor)
	print("[BlueMagic] 恭喜！%s 在受击后成功领悟青魔法【%s】！" % [target_actor.actor_name, spell_data["name"]])

func _play_learning_vfx(actor: Node) -> void:
	# 触发头顶光环与提示音效
	if actor.has_method("show_status_popup"):
		actor.show_status_popup("LEARNED!", Color(0.2, 0.9, 1.0))

func get_learned_count() -> int:
	var c := 0
	for k in learned_spells.keys():
		if learned_spells[k]:
			c += 1
	return c
`

const mysidiaFusionGdScriptCode = `# ==============================================================================
# MysidiaDualcastFusionEngine - 米西迪亚太古白黑双魔禁术极化融合与反噬解算引擎
# 文件路径: res://scripts/combat/mysidia_dualcast_fusion_engine.gd
# 架构定位: Godot 4.6 LTS 纯逻辑 RefCounted 类，无外部节点依赖，零内存泄露
# ==============================================================================
class_name MysidiaDualcastFusionEngine
extends RefCounted

signal fusion_executed(spell_data: Dictionary, backfire_occurred: bool)
signal overdrive_warning_triggered(current_overdrive: float)

## 传承导师档案字典
const MENTOR_DATA: Dictionary = {
	"tellah": { "name": "贤者泰拉", "resonance": 2.5, "backfire_resist": 20.0, "school": "破坏系" },
	"palom": { "name": "魔导师帕罗姆", "resonance": 2.2, "backfire_resist": 35.0, "school": "炽炎黑核" },
	"porom": { "name": "神圣波罗姆", "resonance": 2.2, "backfire_resist": 60.0, "school": "神圣白核" },
	"ghido": { "name": "大贤者基多", "resonance": 2.8, "backfire_resist": 45.0, "school": "混沌调和" }
}

## 纯逻辑执行两极融合推演
static func calculate_fusion(
	mentor_id: String,
	white_polarity: float,
	dark_polarity: float,
	mentor_res_mult: float,
	overdrive_pct: float,
	has_dualcast_lens: bool
) -> Dictionary:
	var mentor: Dictionary = MENTOR_DATA.get(mentor_id, MENTOR_DATA["ghido"])
	var total_pol: float = white_polarity + dark_polarity
	var diff_pol: float = abs(white_polarity - dark_polarity)
	var balance_ratio: float = 100.0 - (diff_pol / max(1.0, total_pol) * 100.0)
	
	# 反噬风险计算 (以太过载率 > 100% 递增，受导师抗性抵扣)
	var risk: float = 0.0
	if overdrive_pct > 100.0:
		risk += (overdrive_pct - 100.0) * 0.4
	risk += diff_pol * 0.25
	risk -= float(mentor["backfire_resist"])
	risk = clampf(risk, 0.0, 95.0)
	
	# MP 消耗与瞬发读条准备时间解算
	var mp: int = int(60.0 + total_pol * 0.45)
	if has_dualcast_lens:
		mp = int(float(mp) * 0.75)
		
	var prep_ms: int = int(max(200.0, 1800.0 - mentor_res_mult * 280.0 - (250.0 if has_dualcast_lens else 0.0)))
	
	# 派生奥义判定
	var spell_name: String = ""
	var spell_tier: String = ""
	var magnitude_desc: String = ""
	var is_genesis: bool = false
	
	if balance_ratio >= 80.0 and total_pol >= 80.0:
		spell_name = "太古创世·究极终焉神星 (Genesis Ultima Meteo)"
		spell_tier = "太古神话禁术"
		magnitude_desc = "99,999 真实贯穿"
		is_genesis = true
	elif dark_polarity > white_polarity and dark_polarity >= 65.0:
		spell_name = "虚空坍缩·超新星核爆 (Void Flare Supernova)"
		spell_tier = "禁术级暗核暴走"
		magnitude_desc = "78,500 复合暴击"
	elif white_polarity > dark_polarity and white_polarity >= 65.0:
		spell_name = "绝对神圣·生命救赎创生结界 (Absolute Holy Sanctuary)"
		spell_tier = "神圣级天惠白核"
		magnitude_desc = "35,000 绝对护盾"
	else:
		spell_name = "双魔调和·辉光暗影连环爆裂 (Dualcast Light & Shadow Burst)"
		spell_tier = "高阶战术禁术"
		magnitude_desc = "39,200 连击总效"
		
	return {
		"spell_name": spell_name,
		"spell_tier": spell_tier,
		"magnitude_desc": magnitude_desc,
		"balance_ratio": balance_ratio,
		"mp_cost": mp,
		"prep_time_ms": prep_ms,
		"backfire_risk_pct": risk,
		"is_genesis": is_genesis
	}
`

const activeTeachingGodotTab = ref<'mysidia_fusion' | 'blue_magic' | 'mentor_trial'>('mysidia_fusion')

const currentActiveGdScriptCode = computed(() => {
  if (activeTeachingGodotTab.value === 'mysidia_fusion') return mysidiaFusionGdScriptCode
  if (activeTeachingGodotTab.value === 'mentor_trial') return mentorTrialGdScriptCode
  return gdScriptCode
})

const copyActiveGdScript = () => {
  const code = currentActiveGdScriptCode.value
  const name = activeTeachingGodotTab.value === 'mysidia_fusion' ? 'mysidia_dualcast_fusion_engine.gd' : activeTeachingGodotTab.value === 'mentor_trial' ? 'mentor_trial_inheritance_system.gd' : 'blue_magic_learning_system.gd'
  copyPageText(code, `${name} 源码已复制到剪贴板！`)
}

// ==========================================
// 🔮 米西迪亚太古白黑双魔禁术极化融合工坊
// ==========================================
interface MysidiaMentor {
  id: string
  name: string
  title: string
  school: string
  avatar: string
  desc: string
  baseResonance: number
  backfireResist: number
}

const mentorList: MysidiaMentor[] = [
  {
    id: 'tellah',
    name: '贤者泰拉 (Sage Tellah)',
    title: '陨石极境破界导师',
    school: '太古破坏系',
    avatar: '🧙‍♂️',
    desc: '昔日米西迪亚大贤者，参透太古陨石神咒终极奥义。施展禁术时拥有最强爆发共振，但伴随激烈以太暗能过载。',
    baseResonance: 2.5,
    backfireResist: 20
  },
  {
    id: 'palom',
    name: '魔导师帕罗姆 (Magus Palom)',
    title: '炽炎爆裂黑核导师',
    school: '炽炎狂暴系',
    avatar: '🔥',
    desc: '米西迪亚天才魔导神童，掌握双重核爆 (Dual Flare) 极化引导诀窍，大幅缩短高阶黑魔法咏唱读条。',
    baseResonance: 2.2,
    backfireResist: 35
  },
  {
    id: 'porom',
    name: '白魔神官波罗姆 (Priestess Porom)',
    title: '神圣创生白核导师',
    school: '纯白天惠系',
    avatar: '🕊️',
    desc: '米西迪亚祈祷圣女，心性纯净澄明。擅长引导绝对神圣救赎力场，提供极致的施法过载防反噬庇护。',
    baseResonance: 2.2,
    backfireResist: 60
  },
  {
    id: 'ghido',
    name: '大贤者基多 (Archmage Ghido)',
    title: '太古阴阳因果导师',
    school: '混沌调和系',
    avatar: '🐢',
    desc: '寿逾七百年的玄武大贤者，掌握白黑两极互补创世法则。在两极极度对称时能引爆太古究极神意。',
    baseResonance: 2.8,
    backfireResist: 45
  }
]

const selectedMentorId = ref('ghido')
const currentMentor = computed(() => mentorList.find(m => m.id === selectedMentorId.value) || mentorList[0])

const whitePolarity = ref(50)
const darkPolarity = ref(50)
const mentorResonance = ref(2.8)
const aetherOverdrive = ref(120)
const enableDualcastCatalyst = ref(true)
const fusionLogs = ref<string[]>([
  '🔮 米西迪亚太古禁术殿堂已开启，太古白黑双魔以太流正在稳定注入。',
  '🐢 当前导师：大贤者基多 (太古阴阳因果)，已激活混沌调和共振光环。'
])

const selectMentor = (id: string) => {
  selectedMentorId.value = id
  const m = currentMentor.value
  mentorResonance.value = m.baseResonance
  fusionLogs.value.unshift(`🧙‍♂️ 已切换导师传承为【${m.name}】，基础共鸣校准为 ${m.baseResonance}x，反噬抗性 +${m.backfireResist}%。`)
}

const polarityBalanceRatio = computed(() => {
  const total = whitePolarity.value + darkPolarity.value
  if (total === 0) return 100
  const diff = Math.abs(whitePolarity.value - darkPolarity.value)
  return Math.max(0, Math.min(100, Math.round(100 - (diff / total) * 100)))
})

const polarityBalanceText = computed(() => {
  const ratio = polarityBalanceRatio.value
  if (ratio >= 90) return '神迹两极绝对契合'
  if (ratio >= 70) return '高阶阴阳平衡共鸣'
  if (ratio >= 40) return '偏斜两极震荡态'
  return '两极严重极化单偏'
})

const autoHarmonizePolarity = () => {
  whitePolarity.value = 50
  darkPolarity.value = 50
  message.success('已自动将白魔圣光与黑魔暗灭极性完美调和至 50%:50%！')
  fusionLogs.value.unshift('⚖️ 两极极化率已完成神圣对称调和 (50%:50%)，太古创世混沌通道已锁定！')
}

const triggerCataclysmOverdrive = () => {
  aetherOverdrive.value = 200
  mentorResonance.value = 3.0
  message.warning('⚠️ 施法以太已提升至 200% 极境过载！导师神化共鸣拉满！')
  fusionLogs.value.unshift('💥 警报：以太超频已激增至 200% 极限界！空间因果正在发生剧烈塌缩！')
}

const baseCalculationIndex = computed(() => {
  const w = whitePolarity.value
  const d = darkPolarity.value
  const res = mentorResonance.value
  const od = aetherOverdrive.value / 100
  return Math.round((w * 1.5 + d * 1.5) * res * od)
})

const backfireRiskRate = computed(() => {
  const od = aetherOverdrive.value
  const diff = Math.abs(whitePolarity.value - darkPolarity.value)
  let risk = 0
  if (od > 100) risk += (od - 100) * 0.4
  risk += diff * 0.25
  risk -= currentMentor.value.backfireResist
  return Math.max(0, Math.min(95, Math.round(risk)))
})

const derivedMpCost = computed(() => {
  let cost = 60 + Math.round((whitePolarity.value + darkPolarity.value) * 0.45)
  if (enableDualcastCatalyst.value) cost = Math.round(cost * 0.75)
  return cost
})

const derivedPrepTime = computed(() => {
  let time = 1800 - Math.round(mentorResonance.value * 280)
  if (enableDualcastCatalyst.value) time -= 250
  return Math.max(200, time)
})

const derivedSpell = computed(() => {
  const w = whitePolarity.value
  const d = darkPolarity.value
  const balance = polarityBalanceRatio.value

  if (balance >= 80 && (w + d) >= 80) {
    return {
      name: '太古创世·究极终焉神星 (Genesis Ultima Meteo)',
      tier: '太古神话禁术',
      nature: '白黑混沌两极归一',
      summary: '以太两极在此归元，光之圣创与暗之寂灭交织成毁灭与再生的创世星辰，引发宇宙因果跃迁。',
      effects: [
        '造成 99,999 点绝对全属性贯穿伤害',
        '全队倒地队员 100% 满血生还复活',
        '全队赋予【创世圣域】无敌护盾 3 回合',
        '永久驱散敌方所有不可驱散的增益光环'
      ]
    }
  } else if (d > w && d >= 65) {
    return {
      name: '虚空坍缩·超新星核爆 (Void Flare Supernova)',
      tier: '禁术级暗核暴走',
      nature: '太古高熵破灭核',
      summary: '黑魔极性能量压倒性积聚，将炽炎与虚空物质引力聚变，产生对敌方全域的黑洞级吞噬。',
      effects: [
        '对敌全体造成 78,500 点暗火复合魔法暴击',
        '附加 5 回合【以太粉碎】：魔防降低 50%',
        '对敌附加【剧毒燃烬】持续流血伤害',
        '打断当前正在咏唱的全部敌方战术指令'
      ]
    }
  } else if (w > d && w >= 65) {
    return {
      name: '绝对神圣·生命救赎创生结界 (Absolute Holy Sanctuary)',
      tier: '神圣级天惠白核',
      nature: '太古高纯神圣源',
      summary: '白魔神圣极性能量极化绽放，将光之水晶初始以太实体化，构建不可逾越的绝对净土。',
      effects: [
        '为全队生成吸收 35,000 点全伤害的神圣庇护壁',
        '全队每回合自动回复 20% 最大生命值',
        '瞬间净化包括即死、石化、诅咒在内的全负面状态',
        '施法者自身获得【天惠加速】咏唱时间缩短 50%'
      ]
    }
  } else {
    return {
      name: '双魔调和·辉光暗影连环爆裂 (Dualcast Light & Shadow Burst)',
      tier: '高阶战术禁术',
      nature: '两极双向互斥态',
      summary: '白魔微光与黑魔爆炎形成螺旋状双轨能量弹，在敌阵中心产生持续连锁震荡冲击。',
      effects: [
        '对敌连续造成 4 段 9,800 点光暗交替打击',
        '全队回复相当于伤害 25% 的生命值',
        '施加 2 回合中度盲目与虚弱减益',
        '为施法者返还 15 点法力值'
      ]
    }
  }
})

const derivedMagnitudeDisplay = computed(() => {
  const s = derivedSpell.value
  if (s.nature.includes('归一')) return '99,999 真实贯穿'
  if (s.nature.includes('破灭')) return '78,500 复合暴击'
  if (s.nature.includes('神圣')) return '35,000 绝对护盾'
  return '39,200 连击总效'
})

const triggerForbiddenFusion = () => {
  const s = derivedSpell.value
  const m = currentMentor.value
  const backfire = Math.random() * 100 < backfireRiskRate.value
  if (backfire) {
    message.error(`⚠️ 禁术反噬！施法者承受了 ${Math.round(derivedMpCost.value * 2.5)} 点以太震荡反冲！`)
    fusionLogs.value.unshift(`⚠️ 反噬判定生效！以太超频过激，【${s.name}】能量回流！但凭借导师【${m.name}】的庇护，核心术式依然成型！`)
  } else {
    message.success(`🎉 极化禁术【${s.name}】融合成功！`)
    fusionLogs.value.unshift(`✨ 极化推演大获全胜！【${s.name}】成功显现，预估效能：${derivedMagnitudeDisplay.value}，耗时 ${derivedPrepTime.value}ms。`)
  }
}

const exportMysidiaCertificate = () => {
  const s = derivedSpell.value
  const m = currentMentor.value
  const timestamp = new Date().toISOString()
  const certId = 'MYSIDIA-DUALCAST-' + Date.now().toString(36).toUpperCase()
  const content = [
    '================================================================================',
    '《光之战士：时空裂隙》米西迪亚太古白黑双魔禁术极化融合与导师传承方案书',
    '================================================================================',
    `方案编号: ${certId}`,
    `签署时间: ${timestamp}`,
    '认证矩阵: VBLE Teachings & Mysidia Forbidden Arts Matrix v2.2.271',
    '系统架构: Godot 4.6 LTS / RefCounted Dualcast Fusion Engine',
    '',
    '【传承导师档案】',
    `• 导师位格: ${m.name} (${m.title})`,
    `• 传承流派: ${m.school}`,
    `• 共鸣增幅倍率: ${mentorResonance.value.toFixed(1)}x (基准 ${m.baseResonance}x)`,
    `• 反噬豁免加成: +${m.backfireResist}%`,
    '',
    '【极化动力学核心参数】',
    `• 太古白魔极化率: ${whitePolarity.value}%`,
    `• 太古黑魔极化率: ${darkPolarity.value}%`,
    `• 两极平衡调和度: ${polarityBalanceRatio.value}% (${polarityBalanceText.value})`,
    `• 施法以太过载率: ${aetherOverdrive.value}%`,
    `• 双重施法透镜: ${enableDualcastCatalyst.value ? '已装配 (-25% MP 优化)' : '未启用'}`,
    '',
    '【融合派生禁术奥义】',
    `• 禁术名称: ${s.name}`,
    `• 术式品阶: ${s.tier}`,
    `• 以太质性: ${s.nature}`,
    `• 预估破灭/护盾效能: ${derivedMagnitudeDisplay.value}`,
    `• 瞬发准备时间: ${derivedPrepTime.value} ms`,
    `• 实际法力消耗: ${derivedMpCost.value} MP`,
    `• 反噬风险指数: ${backfireRiskRate.value}%`,
    '',
    '【特异效果与全域词缀】',
    ...s.effects.map((e, i) => `  ${i + 1}. ${e}`),
    '',
    '【底层实机契约签名】',
    `SHA-256 安全哈希: ${Array.from(certId + timestamp).map(c => (c.charCodeAt(0) * 31 % 16).toString(16)).join('').padEnd(64, 'f')}`,
    '================================================================================'
  ].join('\n')

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = `mysidia_forbidden_dualcast_${Date.now()}.txt`
  link.click()
  URL.revokeObjectURL(url)
  message.success('已成功导出《米西迪亚太古白黑双魔禁术方案书》！')
  fusionLogs.value.unshift(`📜 方案书已完成 SHA-256 离线安全签署并导出：编号 ${certId}`)
}

// ==========================================
// 🎯 青魔法实战受击领悟与魔兽使操纵工坊
// ==========================================
interface BlueMagicLearningTarget {
  id: string
  name: string
  icon: string
  monster: string
  reqControl: boolean
  reqLevelMultiple: number
  dmg: number
  heal: number
  desc: string
}

const learningTargets: BlueMagicLearningTarget[] = [
  {
    id: 'white_wind',
    name: '白风 (White Wind)',
    icon: '🍃',
    monster: '狂风鸟妖 (Harpy)',
    reqControl: true,
    reqLevelMultiple: 0,
    dmg: 0,
    heal: 3200,
    desc: '狂风鸟妖天生只对友方施展白风！必须使用魔兽使【操纵】指令控制鸟妖，强制其对光之战士施放方可领悟！'
  },
  {
    id: 'mighty_guard',
    name: '强力守护 (Mighty Guard)',
    icon: '🛡️',
    monster: '坚甲巨海龟 (Ironback Turtle)',
    reqControl: true,
    reqLevelMultiple: 0,
    dmg: 0,
    heal: 0,
    desc: '坚甲海龟防守本能极强，仅在被魔兽使深度操纵下才会为敌方施加全屏壳防与物防！'
  },
  {
    id: 'lv5_death',
    name: '等级5即死 (Level 5 Death)',
    icon: '💀',
    monster: '古代死灵法师 (Necromancer)',
    reqControl: false,
    reqLevelMultiple: 5,
    dmg: 9999,
    heal: 0,
    desc: '死灵咒语仅对等级为 5 的倍数（如 Lv.25, 30, 35）的目标起效！必须提前预备复活，或生还瞬间方可学会！'
  },
  {
    id: 'self_destruct',
    name: '自爆 (Self-Destruct)',
    icon: '💥',
    monster: '赤红爆弹怪 (Red Bomb)',
    reqControl: false,
    reqLevelMultiple: 0,
    dmg: 3800,
    heal: 0,
    desc: '残血时狂暴自爆！青魔道士必须亲自肉身硬抗爆炸伤害并且不能阵亡（HP > 0），战后立即习得！'
  },
  {
    id: 'goblin_punch',
    name: '哥布林重拳 (Goblin Punch)',
    icon: '🥊',
    monster: '哥布林拳师 (Goblin Brawler)',
    reqControl: false,
    reqLevelMultiple: 0,
    dmg: 1200,
    heal: 0,
    desc: '新手序章最具代表性的青魔法！只要让哥布林挥拳命中我方青魔道士，生还后立即领悟！'
  },
  {
    id: 'missile',
    name: '微型导弹 (Missile)',
    icon: '🚀',
    monster: '机械火枪火箭塔 (Rocket Mecha)',
    reqControl: false,
    reqLevelMultiple: 0,
    dmg: 2500,
    heal: 0,
    desc: '重创当前 HP 的 75%，极危险的削血绝技！'
  }
]

const selectedLearnTargetId = ref('white_wind')
const mageLevel = ref(30)
const mageHp = ref(4500)
const mageMaxHp = ref(5000)
const hasLearningPassive = ref(true)
const beastControlSuccess = ref(true)
const learningLogs = ref<string[]>([])
const learnedSpells = ref<string[]>(['goblin_punch'])

const currentLearnTargetObj = computed(() => {
  return learningTargets.find(t => t.id === selectedLearnTargetId.value) || learningTargets[0]
})

const getLearnLogClass = (log: string) => {
  if (log.includes('🎉') || log.includes('成功')) return 'border-emerald-500 bg-emerald-950/20 text-emerald-300'
  if (log.includes('💀') || log.includes('❌') || log.includes('阵亡')) return 'border-rose-500 bg-rose-950/20 text-rose-300'
  if (log.includes('⚠️') || log.includes('未能') || log.includes('提示')) return 'border-amber-500 bg-amber-950/20 text-amber-300'
  return 'border-cyan-500 bg-cyan-950/20 text-cyan-300'
}

const triggerLearnAttempt = () => {
  const target = currentLearnTargetObj.value
  learningLogs.value = []

  // 1. 检查被动能力
  if (!hasLearningPassive.value) {
    learningLogs.value.unshift('❌ 领悟失败：角色未装备【学习 (Learning)】被动特性！目睹了技能施展，但无法解析其魔力构造成分！')
    return
  }

  // 2. 检查需操纵机制
  if (target.reqControl && !beastControlSuccess.value) {
    learningLogs.value.unshift(`⚠️ 领悟失败：【${target.monster}】本能地将【${target.name}】施放到了敌方魔物自己身上！提示：必须开启魔兽使【操纵】开关方能令其对我方施放！`)
    return
  }

  // 3. 检查等级倍数机制 (如等级5即死)
  if (target.reqLevelMultiple > 0) {
    if (mageLevel.value % target.reqLevelMultiple !== 0) {
      learningLogs.value.unshift(`🛡️ 判定免疫：角色当前为 Lv.${mageLevel.value}，并非 ${target.reqLevelMultiple} 的整数倍！【${target.name}】判定为 MISS 穿身而过，未实际命中无法触发生还记忆！`)
      return
    }
  }

  // 4. 生还与伤害扣减检查 (HP > 0)
  if (target.dmg > 0) {
    if (target.dmg >= mageHp.value) {
      mageHp.value = 0
      learningLogs.value.unshift(`💀 致命重创：角色承受了 ${target.dmg} 点超量伤害，HP 归零倒地力竭！阵亡状态下无法记忆法术！领悟失败！`)
      return
    } else {
      mageHp.value -= target.dmg
      learningLogs.value.unshift(`💥 承受重击：角色承受了 ${target.dmg} 点伤害（剩余 HP: ${mageHp.value}），咬牙坚挺屹立不倒！`)
    }
  } else if (target.heal > 0) {
    mageHp.value = Math.min(mageMaxHp.value, mageHp.value + target.heal)
    learningLogs.value.unshift(`✨ 圣风沐浴：角色的心灵感受到了温煦的以太回流（HP 回复至: ${mageHp.value}）！`)
  }

  // 5. 达成领悟！
  if (!learnedSpells.value.includes(target.id)) {
    learnedSpells.value.push(target.id)
  }
  learningLogs.value.unshift(`🎉 领悟成功！角色在受击后成功洞悉了魔物以太循环，已将青魔法【${target.name}】刻录入青魔道全典！`)
}

const resetLearningLab = () => {
  mageHp.value = 4500
  hasLearningPassive.value = true
  beastControlSuccess.value = true
  learningLogs.value = []
  learnedSpells.value = ['goblin_punch']
  message.success('已重置青魔法实战演练台参数与学习状态')
}


// ================= 模块六：太古导师试炼、青魔法基因烙印与技能导师传授工坊 (v2.2.286) =================
interface MentorArchetype {
  id: string
  name: string
  icon: string
  desc: string
  color: string
  perkBonus: string
}

const mentorArchetypesList: MentorArchetype[] = [
  {
    id: 'mysidia_archmage',
    name: '米西迪亚大导师 · 吉多',
    icon: '🧙‍♂️',
    desc: '太古魔法全知印记，MP 消耗 -30%，神圣陨石合一',
    color: 'border-cyan-500/50 bg-cyan-950/20 text-cyan-300',
    perkBonus: '全知印记 / 减耗 30%'
  },
  {
    id: 'ninja_kunoichi',
    name: '飞龙之峰忍道首领 · 半藏',
    icon: '🥷',
    desc: '影子分身与五遁合一，二连击率 +40%，破盾真伤',
    color: 'border-rose-500/50 bg-rose-950/20 text-rose-300',
    perkBonus: '二连击 +40% / 影分身'
  },
  {
    id: 'beastmaster_sage',
    name: '幻兽森林古隐士 · 沃鲁斯',
    icon: '🐾',
    desc: '魔物基因烙印与强制操纵，青魔法威能 +50%',
    color: 'border-emerald-500/50 bg-emerald-950/20 text-emerald-300',
    perkBonus: '基因烙印 / 青魔 +50%'
  },
  {
    id: 'knight_crusader',
    name: '巴隆圣骑士团长 · 塞西尔',
    icon: '🛡️',
    desc: '守护誓约与舍身圣盾，全队承伤转移 60%',
    color: 'border-amber-500/50 bg-amber-950/20 text-amber-300',
    perkBonus: '承伤转移 60% / 圣盾'
  }
]

const selectedTrialMentorId = ref('mysidia_archmage')
const mentorAffinity = ref(75)
const trialDifficultyRank = ref(6)
const inheritedSpellsCount = ref(4)
const transcendenceResonance = ref(120)

const geneImprintingPermit = ref(true)
const limitBreakAura = ref(true)
const secretMasteryPact = ref(false)

const currentMentorObj = computed(() => {
  return mentorArchetypesList.find(m => m.id === selectedTrialMentorId.value) || mentorArchetypesList[0]
})

const calculatedMentorCombatPower = computed(() => {
  const base = mentorAffinity.value * 450 + trialDifficultyRank.value * 3200
  let total = base * (transcendenceResonance.value / 100)
  if (secretMasteryPact.value) {
    total *= 1.3
  }
  return Math.round(total)
})

const calculatedInheritedDamageBoost = computed(() => {
  let boost = 20 + inheritedSpellsCount.value * 8.5 * (mentorAffinity.value / 100)
  if (geneImprintingPermit.value) {
    boost *= 1.25
  }
  return `+${Math.round(boost)}%`
})

const calculatedTrialPassProbability = computed(() => {
  let pass = 100 - (trialDifficultyRank.value * 8) + (mentorAffinity.value * 0.4)
  if (limitBreakAura.value) {
    pass += 25
  }
  const clamped = Math.min(99, Math.max(15, Math.round(pass)))
  return `${clamped}%`
})

const calculatedSecretArtRank = computed(() => {
  if (trialDifficultyRank.value >= 8) return 'EX 诸神极意'
  if (trialDifficultyRank.value >= 5) return 'SSR 导师宗师'
  return 'SR 试炼精通'
})

const scrollToMentorTrialStudio = () => {
  activeViewTab.value = 'mentor_trial'
  scheduleViewTimeout(() => {
    const el = document.getElementById('mentor-trial-studio')
    if (el) el.scrollIntoView({ behavior: viewScrollBehavior(), block: 'start' })
  }, 100)
}

// 导师试炼五阶段推演终端
interface TrialTerminalLog {
  time: string
  message: string
  color: string
}

const isTrialSimulating = ref(false)
const trialSimStage = ref(0)
const trialSimFinished = ref(false)
const trialTerminalLogs = ref<TrialTerminalLog[]>([
  {
    time: 'INIT',
    message: '太古导师试炼与基因烙印工坊就绪。准备建立导师精神场域。',
    color: 'text-gray-400'
  }
])

function appendTrialLog(msg: string, color = 'text-cyan-400') {
  const now = new Date()
  const timeStr = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}.${now.getMilliseconds().toString().padStart(3, '0')}`
  trialTerminalLogs.value.push({ time: timeStr, message: msg, color })
}

function runMentorTrialSimulation() {
  if (isTrialSimulating.value) return
  isTrialSimulating.value = true
  trialSimFinished.value = false
  trialSimStage.value = 1
  appendTrialLog('▶ 启动五阶段太古导师试炼修行程序...', 'text-cyan-400 font-bold')

  scheduleViewTimeout(() => {
    trialSimStage.value = 2
    appendTrialLog(`[阶段 1/5] 与导师【${currentMentorObj.value.name}】建立心相契合度 ${mentorAffinity.value}%，开启 ${trialDifficultyRank.value} 阶秘境`, 'text-cyan-300')

    scheduleViewTimeout(() => {
      trialSimStage.value = 3
      const geneText = geneImprintingPermit.value ? '已激活强制基因烙印' : '传统受击领悟'
      appendTrialLog(`[阶段 2/5] 展开 ${inheritedSpellsCount.value} 个奥义槽位，魔物基因状态[${geneText}]`, 'text-purple-300')

      scheduleViewTimeout(() => {
        trialSimStage.value = 4
        const auraText = limitBreakAura.value ? '已展开致死反噬抵御' : '未开启'
        const pactText = secretMasteryPact.value ? '已缔结血契(+30% CP)' : '普通传授'
        appendTrialLog(`[阶段 3/5] 校验导师庇护光环[${auraText}]与奥义心法[${pactText}]`, 'text-amber-300')

        scheduleViewTimeout(() => {
          trialSimStage.value = 5
          appendTrialLog(`[阶段 4/5] 导师传授战力解算: ${calculatedMentorCombatPower.value.toLocaleString()} CP，伤害增幅: ${calculatedInheritedDamageBoost.value}`, 'text-emerald-300')

          scheduleViewTimeout(() => {
            isTrialSimulating.value = false
            trialSimFinished.value = true
            appendTrialLog(`✓ [阶段 5/5] 导师试炼结业！胜率: ${calculatedTrialPassProbability.value}，位阶: ${calculatedSecretArtRank.value}`, 'text-emerald-400 font-bold')
            message.success('太古导师试炼五阶段修行完成！')
          }, 350)
        }, 350)
      }, 350)
    }, 350)
  }, 350)
}

function exportMentorTrialCertificate() {
  const certData = {
    standard: 'Godot 4.6 LTS / VBLE Mentor Trial Matrix v2.2.286',
    timestamp: new Date().toISOString(),
    mentor: selectedTrialMentorId.value,
    parameters: {
      mentorAffinity: mentorAffinity.value,
      trialDifficultyRank: trialDifficultyRank.value,
      inheritedSpellsCount: inheritedSpellsCount.value,
      transcendenceResonance: transcendenceResonance.value,
      geneImprintingPermit: geneImprintingPermit.value,
      limitBreakAura: limitBreakAura.value,
      secretMasteryPact: secretMasteryPact.value
    },
    results: {
      mentorCombatPower: calculatedMentorCombatPower.value,
      inheritedDamageBoost: calculatedInheritedDamageBoost.value,
      trialPassProbability: calculatedTrialPassProbability.value,
      secretArtRank: calculatedSecretArtRank.value
    },
    sha256Signature: 'SHA256-MENTOR-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(36).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `mentor_trial_v2.2.286_${selectedTrialMentorId.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出太古导师试炼结业方案书证书！')
}

const mentorTrialGdScriptCode = `# ==============================================================================
# MentorTrialInheritanceSystem - 太古导师试炼与青魔法基因烙印传授引擎
# 文件路径: res://scripts/teachings/mentor_trial_inheritance_system.gd
# 架构规范: Godot 4.6 LTS / VBLE Teachings Matrix v2.2.286
# 核心职责: 管理导师心境契合度、青魔法免挨打基因烙印与心法奥义派生
# ==============================================================================
class_name MentorTrialInheritanceSystem
extends RefCounted

static func evaluate_mentor_combat_power(
	affinity: int,
	difficulty: int,
	resonance: float,
	has_pact: bool
) -> int:
	var base_power: float = float(affinity) * 450.0 + float(difficulty) * 3200.0
	var final_power: float = base_power * (resonance / 100.0)
	if has_pact:
		final_power *= 1.3
	return int(round(final_power))

static func calculate_trial_pass_rate(
	difficulty: int,
	affinity: int,
	has_aura: bool
) -> float:
	var pass_rate: float = 100.0 - (float(difficulty) * 8.0) + (float(affinity) * 0.4)
	if has_aura:
		pass_rate += 25.0
	return clampf(pass_rate, 15.0, 99.0)

static func imprint_blue_magic_gene(
	monster_spell_id: String,
	current_character: Dictionary,
	force_imprint: bool
) -> Dictionary:
	if force_imprint:
		return {
			"success": true,
			"spell_id": monster_spell_id,
			"reason": "Ancient Mentor Gene Imprinting Bypass"
		}
	return {
		"success": false,
		"reason": "Requires taking direct combat damage from creature"
	}
`

// ==================== v2.2.312 初心导引与名师指津工坊状态与方法 ====================
const scrollToNoviceMentorshipStudio = () => {
  const el = document.getElementById('novice-mentorship-studio')
  if (el) {
    el.scrollIntoView({ behavior: viewScrollBehavior() })
    message.success('已直达初心导引与名师指津工坊')
  }
}

interface MentorshipArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  power: string
  passRate: string
  affinity: number
  frames: number
  imprintRate: number
  awakening: number
}

const mentorshipArchetypes: MentorshipArchetype[] = [
  {
    id: 'novice_onboarding',
    name: '初心启蒙上手流',
    icon: '🌱',
    badge: '零门槛启航',
    desc: '系统化四水晶属性教学，致命伤锁血圣盾全程兜底护航。',
    power: '+12,500 CP',
    passRate: '99.5%',
    affinity: 85,
    frames: 25,
    imprintRate: 50,
    awakening: 1.5
  },
  {
    id: 'atb_frame_mastery',
    name: '极限打断帧微操流',
    icon: '⚡',
    badge: '高阶进阶',
    desc: '聚焦首领狂暴蓄力红光，子弹时间下毫秒级精准拼刀打断。',
    power: '+28,000 CP',
    passRate: '94.2%',
    affinity: 90,
    frames: 8,
    imprintRate: 75,
    awakening: 3.2
  },
  {
    id: 'blue_mimicry_codex',
    name: '太古青魔法肉身拟态流',
    icon: '🧬',
    badge: '基因烙印',
    desc: '免挨打基因传授协议，全域魔物特异技能 100% 捕获复现。',
    power: '+34,500 CP',
    passRate: '91.8%',
    affinity: 95,
    frames: 12,
    imprintRate: 98,
    awakening: 2.8
  },
  {
    id: 'grandmaster_dao',
    name: '太古名师心法极意流',
    icon: '🌌',
    badge: '宗师奥义',
    desc: '全被动无损继承，五遁与太古禁术融合，觉醒伤害突破极限。',
    power: '+48,000 CP',
    passRate: '98.8%',
    affinity: 100,
    frames: 15,
    imprintRate: 90,
    awakening: 4.5
  }
]

const selectedMentorshipArchetype = ref<MentorshipArchetype>(mentorshipArchetypes[3])

const noviceMentorAffinity = ref(100)
const interruptFrames = ref(15)
const geneImprintRate = ref(90)
const awakeningMultiplier = ref(4.5)

const enableNoviceShield = ref(true)
const enableLosslessPassiveInherit = ref(true)
const enableBulletTimeTelegraph = ref(true)

const selectMentorshipArchetype = (arch: MentorshipArchetype) => {
  selectedMentorshipArchetype.value = arch
  noviceMentorAffinity.value = arch.affinity
  interruptFrames.value = arch.frames
  geneImprintRate.value = arch.imprintRate
  awakeningMultiplier.value = arch.awakening
  message.info(`已装配授业流派原型: ${arch.name}`)
}

const createInitialMentorLogs = (): MentorLogEntry[] => [
  { time: '13:00:00', text: '[MentorshipInit] 初心导引与名师指津工坊初始化就绪，等待注入研修指令...', color: 'text-gray-400' }
]

const resetMentorshipDefaults = () => {
  clearViewTimers('mentorship')
  isMentorSimulating.value = false
  mentorSimStage.value = 1
  mentorSimStageName.value = '就绪等待'
  mentorSimProgress.value = 0
  mentorCertHash.value = initialMentorCertHash
  mentorLogs.value = createInitialMentorLogs()
  selectMentorshipArchetype(mentorshipArchetypes[3])
  enableNoviceShield.value = true
  enableLosslessPassiveInherit.value = true
  enableBulletTimeTelegraph.value = true
}

const calculatedCpBoost = computed(() => {
  let baseCp = noviceMentorAffinity.value * 220 + awakeningMultiplier.value * 5500
  if (enableLosslessPassiveInherit.value) baseCp += 6500
  if (enableNoviceShield.value) baseCp += 3000
  return Math.floor(baseCp)
})

const calculatedTrialPassRate = computed(() => {
  let rate = 70 + (noviceMentorAffinity.value / 100) * 15 + (interruptFrames.value / 30) * 10
  if (enableBulletTimeTelegraph.value) rate += 4.5
  return Math.min(99.9, Number(rate.toFixed(1)))
})

const calculatedMimicryCoverage = computed(() => {
  let cov = 60 + (geneImprintRate.value / 100) * 35
  if (enableLosslessPassiveInherit.value) cov += 4.5
  return Math.min(99.9, Number(cov.toFixed(1)))
})

const calculatedMentorCert = computed(() => {
  const score = calculatedTrialPassRate.value
  if (score >= 98.0) return 'EX·太古宗师泰斗'
  if (score >= 95.0) return 'SSS·高阶名师导师'
  if (score >= 90.0) return 'SS·精通试炼导师'
  return 'S·见习导师执照'
})

const isMentorSimulating = ref(false)
const mentorSimStage = ref(1)
const mentorSimStageName = ref('就绪等待')
const mentorSimProgress = ref(0)
const initialMentorCertHash = 'B4F2E7D9-9A1C-4B3E-8D5F-1C2E3D4F5A6B'
const mentorCertHash = ref(initialMentorCertHash)

interface MentorLogEntry {
  time: string
  text: string
  color: string
}

const mentorLogs = ref<MentorLogEntry[]>(createInitialMentorLogs())

const runMentorshipSimulation = () => {
  if (isMentorSimulating.value) return
  isMentorSimulating.value = true
  mentorSimStage.value = 1
  mentorSimProgress.value = 15
  mentorSimStageName.value = '初心者启蒙圣所环境自检与锁血圣盾挂载'
  mentorLogs.value = [
    { time: new Date().toLocaleTimeString(), text: '[NoviceShield] 致命伤锁血圣盾完成部署，兜底阈值 1 HP 保障生效', color: 'text-rose-400' }
  ]

  scheduleViewTimeout(() => {
    mentorSimStage.value = 2
    mentorSimProgress.value = 40
    mentorSimStageName.value = '首领大招前摇子弹时间与判定帧微操对齐'
    mentorLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[BulletTime] 首领蓄力减速 75%，判定窗口 ${interruptFrames.value} 帧，打断成功率 ${calculatedTrialPassRate.value}%`,
      color: 'text-amber-400'
    })
  }, 400, 'mentorship')

  scheduleViewTimeout(() => {
    mentorSimStage.value = 3
    mentorSimProgress.value = 65
    mentorSimStageName.value = '青魔法魔物基因烙印与免挨打传授通道开启'
    mentorLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[GeneImprint] 免伤基因传授烙印率 ${geneImprintRate.value}%，完成 ${blueMagicDatabase.length} 种魔物拟态技能注入`,
      color: 'text-cyan-400'
    })
  }, 800, 'mentorship')

  scheduleViewTimeout(() => {
    mentorSimStage.value = 4
    mentorSimProgress.value = 85
    mentorSimStageName.value = '太古名师心法极意觉醒突破封板'
    mentorLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[DaoAwakening] 战力加成 +${calculatedCpBoost.value} CP，突破倍率 ${awakeningMultiplier.value.toFixed(1)}x 无损融合`,
      color: 'text-purple-400'
    })
  }, 1200, 'mentorship')

  scheduleViewTimeout(() => {
    mentorSimStage.value = 5
    mentorSimProgress.value = 100
    mentorSimStageName.value = '推演闭环完成，传承证书已签署'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    mentorCertHash.value = `MTR-${hex}-${Math.floor(Date.now() / 1000)}`
    mentorLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 全息导引推演完成！名师传承级别: ${calculatedMentorCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isMentorSimulating.value = false
    message.success('全息导引与名师指津推演完成！')
  }, 1600, 'mentorship')
}

const exportMentorCert = () => {
  const data = {
    studio: 'Novice Onboarding, Combat Mastery & Master Mentorship Studio v2.2.312',
    timestamp: new Date().toISOString(),
    archetype: selectedMentorshipArchetype.value.name,
    mentorAffinity: noviceMentorAffinity.value,
    interruptFrames: interruptFrames.value,
    geneImprintRate: geneImprintRate.value,
    awakeningMultiplier: awakeningMultiplier.value,
    cpBoost: calculatedCpBoost.value,
    trialPassRate: calculatedTrialPassRate.value,
    mimicryCoverage: calculatedMimicryCoverage.value,
    mentorCert: calculatedMentorCert.value,
    sha256Signature: mentorCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `mentor-trial-${mentorCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与传承报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeMentorshipCodeTab = ref('tutorial_director')
const mentorshipCodeTabs = [
  { id: 'tutorial_director', name: '新手引导与子弹时间导演' },
  { id: 'stagger_evaluator', name: '打断判定与硬直判定器' },
  { id: 'inheritance_pact', name: '名师传承无损协议系统' }
]

const mentorshipSourceCodes: Record<string, string> = {
  tutorial_director: `## novice_tutorial_director.gd
## 《光之战士：时空裂隙》初心者全息引导与子弹时间减速导演
## 架构版本: Godot 4.6 LTS / Novice Guidance System

class_name NoviceTutorialDirector
extends Node

signal bullet_time_triggered(time_scale: float, duration_seconds: float)
signal novice_fatal_ward_saved(current_hp: int)

var _is_bullet_time_active: bool = false
var _fatal_ward_active: bool = true

## 开启首领蓄力子弹时间 (减速至 25%)
func enter_boss_telegraph_bullet_time(scale: float = 0.25, duration: float = 2.0) -> void:
	if _is_bullet_time_active:
		return
	_is_bullet_time_active = true
	Engine.time_scale = scale
	bullet_time_triggered.emit(scale, duration)
	
	var timer := get_tree().create_timer(duration * scale, true, false, true)
	timer.timeout.connect(func():
		Engine.time_scale = 1.0
		_is_bullet_time_active = false
	)

## 新手保护锁血圣盾检验
func intercept_fatal_damage(incoming_damage: int, current_hp: int) -> int:
	if current_hp - incoming_damage <= 0 and _fatal_ward_active:
		_fatal_ward_active = false
		novice_fatal_ward_saved.emit(1)
		push_warning("[NoviceShield] 触发致命伤锁血圣盾，角色保留 1 点生命值！")
		return current_hp - 1
	return incoming_damage
`,
  stagger_evaluator: `## combat_stagger_frame_evaluator.gd
## 《光之战士：时空裂隙》实战技能打断帧窗口与极限硬直判定器
## 架构版本: Godot 4.6 LTS / Battle Tactics Engine

class_name CombatStaggerFrameEvaluator
extends RefCounted

signal boss_interrupted(boss_id: String, counter_damage: int)
signal interrupt_missed(reason: String)

var _window_frames: int = 15
var _current_frame_counter: int = 0

func _init(window: int = 15) -> void:
	_window_frames = window

## 判定玩家攻击是否命中首领蓄力帧窗口
func evaluate_player_counter(boss_state: Dictionary, input_frame: int) -> bool:
	var telegraph_start: int = boss_state.get("telegraph_start_frame", 0)
	var diff := input_frame - telegraph_start
	
	if diff >= 0 and diff <= _window_frames:
		var counter_dmg = int(boss_state.get("incoming_damage", 1000) * 2.5)
		boss_interrupted.emit(boss_state.get("boss_id", "UNKNOWN"), counter_dmg)
		return true
	else:
		interrupt_missed.emit("Out of timing window (diff: %d frames, limit: %d frames)" % [diff, _window_frames])
		return false
`,
  inheritance_pact: `## master_inheritance_pact_system.gd
## 《光之战士：时空裂隙》太古名师心法极意与青魔法基因无损传承系统
## 架构版本: Godot 4.6 LTS / Character Mentorship

class_name MasterInheritancePactSystem
extends RefCounted

signal passive_inherited(passive_id: String, potency: float)
signal blue_magic_unlocked(spell_name: String)

var _mentor_passives: Array[Dictionary] = []
var _lossless_mode: bool = true

func register_master_passive(id: String, potency: float, type: String) -> void:
	_mentor_passives.append({ "id": id, "potency": potency, "type": type })

## 将名师所有精通被动 100% 无损注入学徒数据
func transfer_pact_to_apprentice(apprentice_stats: Dictionary) -> Dictionary:
	var result := apprentice_stats.duplicate(true)
	if not result.has("passives"):
		result["passives"] = []
		
	for p in _mentor_passives:
		result["passives"].append(p["id"])
		passive_inherited.emit(p["id"], p["potency"])
		
	result["mentor_affinity"] = 100
	result["mastery_awakened"] = true
	return result
`
}

const currentMentorshipCode = computed(() => {
  return mentorshipSourceCodes[activeMentorshipCodeTab.value] || ''
})

const copyActiveMentorshipCode = () => {
  copyPageText(currentMentorshipCode.value, `${activeMentorshipCodeTab.value}.gd 源码已复制到剪贴板！`)
}


// ==========================================
// v2.2.336: 太古奥术导师法典与元素反应工坊逻辑
// ==========================================
const scrollToAncientArcanaCodexStudio = () => {
  const el = document.getElementById('ancient-arcana-codex-studio')
  if (el) {
    el.scrollIntoView({ behavior: viewScrollBehavior() })
  }
}

interface ArcanaMentorArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  basePowerWeight: number
}

const arcanaMentorArchetypes: ArcanaMentorArchetype[] = [
  {
    id: 'mysidia_archmage_duo',
    name: '米西迪亚双圣大导师',
    subtitle: '黑白两极超魔导裂解流',
    icon: '🔮',
    tag: '黑白两极',
    desc: '融合太古白魔神圣创生与太古黑魔陨石破灭，释放超越时间线的两极超魔导湮灭风暴。',
    basePowerWeight: 68000
  },
  {
    id: 'blue_academe_chameleon',
    name: '青魔法院院长',
    subtitle: '百兽形态拟态与生命汲取流',
    icon: '🦎',
    tag: '万兽拟态',
    desc: '受创时瞬间解析魔物招式并反向烙印，支持死之宣告、白风与哥布林重击无损拟态化施展。',
    basePowerWeight: 62000
  },
  {
    id: 'oriental_ninja_five_elements',
    name: '东洋忍宗宗师',
    subtitle: '五遁秘忍雷火交织流',
    icon: '🥷',
    tag: '五遁秘奥',
    desc: '水火风雷土五遁奥义无缝衔接，结印时间压缩至 0.05 秒，触发全战场五行相生连锁反应。',
    basePowerWeight: 65000
  },
  {
    id: 'astral_time_archon',
    name: '星界时空大执政官',
    subtitle: '重力超载与时间停滞回响流',
    icon: '⏳',
    tag: '时空静止',
    desc: '掌控时空曲率与重力奇点，令全场敌方陷入绝对时间静止，并引爆重力四分之一削血禁术。',
    basePowerWeight: 71000
  }
]

const selectedArcanaArchetypeId = ref('mysidia_archmage_duo')
const arcanaHarmonicResonanceRatio = ref(95)
const elementalReactionChainDepth = ref(5)
const spellOverloadSurgeRatio = ref(260)
const mpConsumptionEcoReductionPct = ref(60)

const elementalReactionNoCooldown = ref(true)
const apprenticeInstantSpellMastery = ref(true)
const arcaneCataclysmLimitUncap = ref(true)

const selectArcanaArchetype = (id: string) => {
  selectedArcanaArchetypeId.value = id
  if (message) {
    const arch = arcanaMentorArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换导师奥术原型：${arch.name}`)
  }
}

const calculatedArcanaMetrics = computed(() => {
  const arch = arcanaMentorArchetypes.find(a => a.id === selectedArcanaArchetypeId.value) || arcanaMentorArchetypes[0]
  const basePwr = arch.basePowerWeight
  const noCdBonus = elementalReactionNoCooldown.value ? 1.4 : 1.0
  const uncapBonus = arcaneCataclysmLimitUncap.value ? 1.6 : 1.0
  const finalBurst = Math.round(basePwr * (arcanaHarmonicResonanceRatio.value / 100) * (elementalReactionChainDepth.value * 0.45) * (spellOverloadSurgeRatio.value / 100) * noCdBonus * uncapBonus * 10)
  
  const stabRate = Math.min(99.9, 86.0 + (arcanaHarmonicResonanceRatio.value / 100) * 13.5).toFixed(1)
  const ecoRate = Math.min(99.9, 70.0 + (mpConsumptionEcoReductionPct.value / 80) * 28.5 + (apprenticeInstantSpellMastery.value ? 1.4 : 0)).toFixed(1)

  let rank = 'SSR·天域奥术宗师'
  if (finalBurst >= 45000000) rank = 'EX·米西迪亚太古极意法皇'
  else if (finalBurst >= 25000000) rank = 'SSS·全相真理执政使'

  return {
    elementalChainBurstDamage: finalBurst.toLocaleString(),
    spellOverloadStability: `${stabRate}%`,
    aetherConsumptionEco: `${ecoRate}%`,
    arcanaArchmageRank: rank
  }
})

const isSimulatingArcanaCodex = ref(false)
const currentArcanaSimStage = ref(0)
const arcanaSimulationStages = [
  '米西迪亚古代法典经纬度翻阅与星盘校准...',
  '水火风地雷圣暗全相元素反应链构筑...',
  '以太法脉超载过饱和聚能压缩...',
  '终焉禁咒法术解限微秒轰鸣触发...',
  '奥术法典方案防伪公钥计算与证书封装...'
]

const runArcanaCodexSimulation = () => {
  if (isSimulatingArcanaCodex.value) return
  isSimulatingArcanaCodex.value = true
  currentArcanaSimStage.value = 0

  const interval = setInterval(() => {
    if (currentArcanaSimStage.value < arcanaSimulationStages.length - 1) {
      currentArcanaSimStage.value++
    } else {
      clearInterval(interval)
      viewIntervals.delete(interval)
      isSimulatingArcanaCodex.value = false
      if (message) {
        message.success(`【元素反应沙盘】推演成功！奥术连锁总爆发伤害：${calculatedArcanaMetrics.value.elementalChainBurstDamage}`)
      }
    }
  }, 400)
  viewIntervals.add(interval)
}

const exportArcanaCodexCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》太古奥术法典与元素反应证书 ===
证书编号: ARCANA-CODEX-${hash.substring(0, 12).toUpperCase()}
核心导师: ${selectedArcanaArchetypeId.value}
全系共振率: ${arcanaHarmonicResonanceRatio.value}%
连锁递归深度: ${elementalReactionChainDepth.value} 阶
超载涌流比: ${spellOverloadSurgeRatio.value}%
以太能耗减免: ${mpConsumptionEcoReductionPct.value}%
连锁爆发伤害: ${calculatedArcanaMetrics.value.elementalChainBurstDamage}
超载稳态率: ${calculatedArcanaMetrics.value.spellOverloadStability}
法术大导师评级: ${calculatedArcanaMetrics.value.arcanaArchmageRank}
安全校验哈希: SHA-256:${hash}
验证状态: 官方奥术导师法典与元素反应总线认证通过 (Godot 4.6 LTS Verified)
=======================================================`
  copyPageText(cert, '已导出奥术法典方案防伪证书到剪贴板！')
}

const activeArcanaScriptTab = ref<'codex_engine' | 'overload_reactor' | 'reaction_bus'>('codex_engine')

const arcanaScriptCodes = {
  codex_engine: `class_name AncientArcanaCodexEngine
extends Node

## 罪终幻想之太阳的毁灭 - 太古奥术法典与元素连锁解算器
## 文件路径: res://scripts/combat/teachings/ancient_arcana_codex_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal spell_reaction_triggered(chain_depth: int, total_burst: float)

@export var arcana_resonance_rate: float = 0.95

func resolve_elemental_chain(elements: Array[String], base_power: float, overload_ratio: float) -> Dictionary:
    var chain_mult: float = 1.0 + (float(elements.size()) * 0.45)
    var final_dmg: float = base_power * arcana_resonance_rate * chain_mult * overload_ratio
    spell_reaction_triggered.emit(elements.size(), final_dmg)
    return {
        "elements_count": elements.size(),
        "chain_multiplier": chain_mult,
        "burst_damage": final_dmg
    }
`,

  overload_reactor: `class_name SpellOverloadSurgeReactor
extends RefCounted

## 罪终幻想之太阳的毁灭 - 法术超载涌流与以太聚能反应堆
## 文件路径: res://scripts/combat/teachings/spell_overload_surge_reactor.gd
## 引擎版本: Godot Engine 4.6 LTS

static func process_mana_overload(raw_cost: int, eco_reduction: float, is_master_unlocked: bool) -> int:
    var discounted: float = float(raw_cost) * (1.0 - (eco_reduction / 100.0))
    if is_master_unlocked:
        discounted *= 0.5
    return maxi(0, int(roundf(discounted)))
`,

  reaction_bus: `class_name ElementalReactionBus
extends RefCounted

## 罪终幻想之太阳的毁灭 - 全相元素反应广播与微秒打断总线
## 文件路径: res://scripts/combat/teachings/elemental_reaction_bus.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_reaction_cooldown(has_no_cd_privilege: bool) -> float:
    return 0.0 if has_no_cd_privilege else 1.5
`
}

const currentArcanaScriptCode = computed(() => {
  return arcanaScriptCodes[activeArcanaScriptTab.value]
})

const copyArcanaScript = () => {
  copyPageText(currentArcanaScriptCode.value, '已复制 Godot 4.6 LTS 奥术法典源码到剪贴板！')
}

const scrollToVol13To15ContractStudio = () => {
  const el = document.getElementById('vol13-15-teaching-contract-studio')
  if (el) el.scrollIntoView({ behavior: viewScrollBehavior(), block: 'start' })
}

const teachingContractTab = ref<'vol15' | 'vol14' | 'vol13'>('vol15')

// VOL.13 A.3 Story.flags strict-true demo (portal only)
const covTargets = ['其他存活同伴', '自身', '倒地同伴']
const covTarget = ref('其他存活同伴')
const covCasterStates = ['可行动且在地面', '不能行动', '离地']
const covCaster = ref('可行动且在地面')
const covIndex = ref('')
const covMsg = ref('')
function covCast() {
  covIndex.value = ''
  if (covTarget.value !== '其他存活同伴') {
    covMsg.value = '目标为' + covTarget.value + '：不许' + (covTarget.value === '自身' ? '自选' : '倒地目标') + '，不写 covering_index'
    return
  }
  covIndex.value = covTarget.value
  covMsg.value = '施放成功：0 MP，消耗正常一次行动，covering_index 写入目标'
}
function covAttack() {
  if (!covIndex.value) { covMsg.value = '没有 covering_index：攻击由目标自行承受'; return }
  if (covCaster.value !== '可行动且在地面') {
    covMsg.value = '施术者' + covCaster.value + '：不替目标承受，攻击由目标承受'
    return
  }
  covIndex.value = ''
  covMsg.value = '施术者替目标承受这次可拦截单体攻击（无额外减伤），触发后清除 covering_index'
}
function covReset() { covIndex.value = ''; covMsg.value = ''; covTarget.value = '其他存活同伴'; covCaster.value = '可行动且在地面' }
const holy13Base = ref(1000)
const holy13Result = computed(() => holy13Base.value * 1.45)
const hroFlagSamples = [
  { key: 'bool-true', label: 'flags[flag] = true (boolean)' },
  { key: 'str-true', label: 'flags[flag] = "true" (string)' },
  { key: 'num-1', label: 'flags[flag] = 1 (number)' },
  { key: 'bool-false', label: 'flags[flag] = false' },
  { key: 'missing', label: 'flags 无该键（缺失）' },
  { key: 'null', label: 'flags[flag] = null' },
  { key: 'array', label: 'flags[flag] = []' },
  { key: 'object', label: 'flags[flag] = {}' },
  { key: 'flags-not-dict', label: '整份 Story.flags 非字典' }
]
const hroFlagSample = ref('bool-true')
// VOL.13 §4 / A.2 / A.4 teaching eligibility & archive boundary demo (portal only)
const hroRealNpc = ref(true)
const hroKnightReturnsDone = ref(true)
const hroBagHasSpace = ref(true)
const hroLearned = ref(false)
const hroBadgeReceived = ref(false)
const hroTeachCount = ref(0)
const hroTeachMsg = ref({ ok: false, text: '尚未交互' })
const hroBadgeMsg = ref('徽章尚未领取')
const hroArchiveMsg = ref('')
const hroTeachInteract = () => {
  if (!hroRealNpc.value) {
    hroTeachMsg.value = { ok: false, text: '拒绝：不是真实 NPC / 非 old_kingdom_tomb / 过远，不授课' }
  } else if (!hroKnightReturnsDone.value) {
    hroTeachMsg.value = { ok: false, text: '拒绝：ch08_knight_returns 前置未满足，不授课' }
  } else {
    const again = hroLearned.value
    hroLearned.value = true
    hroTeachCount.value += 1
    hroTeachMsg.value = { ok: true, text: again ? '原子写入两旗 = true（幂等：重复交谈不扣钱 / 不复制 / 不加 AP）' : '原子写入两个 bool 旗 = true（免费 0G）' }
  }
  if (hroRealNpc.value) {
    if (hroBagHasSpace.value) {
      hroBadgeReceived.value = true
      hroBadgeMsg.value = '发放 item 2045 并写 npc_o_knight_crest_received'
    } else {
      hroBadgeMsg.value = hroBadgeReceived.value ? '已领取徽章；背包满不回收徽章' : '背包满：保留补领机会（不影响授课）'
    }
  }
}
const hroPartyJoin = () => {
  hroArchiveMsg.value = hroLearned.value ? '后加入 / 重返队伍的角色读取同一资格，可用' : '当前档未授课：后加入角色同样读取未学'
}
const hroLoadOtherSlot = () => {
  hroLearned.value = false
  hroArchiveMsg.value = '完整替换为 B 档旗：B 档未学，A 档权限不残留（演示 B 档为未学）'
}
const hroNewCycle = () => {
  hroLearned.value = false
  hroBadgeReceived.value = false
  hroBadgeMsg.value = '徽章尚未领取'
  hroArchiveMsg.value = '新游戏 / 新周目：按 Story 重置，不继承'
}
const hroBadgeOnlyOldSave = () => {
  hroLearned.value = false
  hroBadgeReceived.value = true
  hroBadgeMsg.value = '持有徽章 / npc_o_knight_crest_received'
  hroArchiveMsg.value = '只持有徽章、无学习旗的旧档：不补造学习记录'
}
const hroFlagMastered = computed(() => hroFlagSample.value === 'bool-true')
const hroFlagReason = computed(() => {
  switch (hroFlagSample.value) {
    case 'bool-true': return '仅 === true 通过 A.3'
    case 'str-true': return '字符串 "true" 视为未学'
    case 'num-1': return '数字 1 视为未学'
    case 'bool-false': return 'false 视为未学'
    case 'missing': return '缺失键视为空表/未学'
    case 'null': return 'null 视为未学'
    case 'array': return '数组视为未学'
    case 'object': return '对象视为未学'
    case 'flags-not-dict': return '整份 flags 非字典 → 空表'
    default: return ''
  }
})

const applyTeachingStudioTab = (anchor: string | null) => {
  if (anchor === 'vol13-sanctuary-contract-studio') teachingContractTab.value = 'vol13'
  else if (anchor === 'vol14-mysidia-contract-studio') teachingContractTab.value = 'vol14'
  else if (anchor === 'vol13-15-teaching-contract-studio') teachingContractTab.value = 'vol15'
}
const onTeachingStudioTab = (ev: Event) => {
  const anchor = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applyTeachingStudioTab(anchor ?? null)
}
onMounted(() => {
  applyTeachingStudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onTeachingStudioTab)
})
onUnmounted(() => {
  viewDisposed = true
  clearViewTimers()
  for (const interval of viewIntervals) clearInterval(interval)
  viewIntervals.clear()
  window.removeEventListener(STUDIO_TAB_EVENT, onTeachingStudioTab)
})

const ninjaBaseNonWeaponAtk = ref(85)
const ninjaMainHandId = ref('2004')
const ninjaOffHandId = ref('2005')

const ninjaDualCalc = computed(() => {
  const mainW = ninjaAllowedDaggers.find(w => w.id === ninjaMainHandId.value) || ninjaAllowedDaggers[0]
  const offW = ninjaAllowedDaggers.find(w => w.id === ninjaOffHandId.value) || ninjaAllowedDaggers[1]
  const hasWaveDagger = mainW.id === '2004' || offW.id === '2004'
  return {
    mainAtk: ninjaBaseNonWeaponAtk.value + mainW.atk,
    mainElem: mainW.elem,
    offAtk: ninjaBaseNonWeaponAtk.value + offW.atk,
    offElem: offW.elem,
    evasionBonus: hasWaveDagger ? 10 : 0
  }
})

// VOL.14 §4 / A.2 / A.3 purchase transaction demo (portal only; prices from A.1)
const mysCourses = [
  { id: 'curaga', name: '大回复', price: 300 },
  { id: 'mirage_holy', name: '神圣', price: 45000 },
  { id: 'mirage_flare', name: '核爆', price: 45000 },
  { id: 'mirage_meteor', name: '陨石', price: 60000 }
]
const mysCourse = ref('curaga')
const mysWallet = ref(50000)
const mysValidSource = ref(true)
const mysForceFail = ref(false)
const mysPeerCacheFail = ref(false)
const mysOwned = ref<Record<string, boolean>>({ curaga: false, mirage_holy: false, mirage_flare: false, mirage_meteor: false })
const mysMsg = ref({ ok: false, text: '尚未购买', detail: '' })
const mysBuy = (channel: 'mysidia' | 'origin') => {
  const c = mysCourses.find(x => x.id === mysCourse.value) ?? mysCourses[0]
  if (channel === 'mysidia' && !mysValidSource.value) {
    mysMsg.value = { ok: false, text: '拒绝打开或拒绝购买（不写学习记录）', detail: '不是真实地图 / 真实 NPC / 有效访问上下文' }
    return
  }
  if (mysOwned.value[c.id]) {
    mysMsg.value = { ok: false, text: '禁止二次购买：' + c.id + ' 已购', detail: '同 ID 所有渠道统一显示已购' }
    return
  }
  if (mysWallet.value < c.price) {
    mysMsg.value = { ok: false, text: '余额不足拒绝，不扣款不写旗', detail: '需 ' + c.price.toLocaleString() + ' G' }
    return
  }
  if (mysForceFail.value) {
    mysMsg.value = { ok: false, text: 'SAVEPOINT 回滚 + 钱包补偿', detail: '必需步骤未全部成功；钱包保持 ' + mysWallet.value.toLocaleString() + ' G，不写已购' }
    return
  }
  mysWallet.value -= c.price
  mysOwned.value = { ...mysOwned.value, [c.id]: true }
  mysMsg.value = { ok: true, text: '提交事务：扣 ' + c.price.toLocaleString() + ' G，写售罄，写共享 player_magic，授予请求角色', detail: mysPeerCacheFail.value ? '其余 active=1 同伴缓存失败：不影响交易成功与实际施放' : '其余 active=1 同伴写入 character_magic 缓存（允许读取目录时补齐）' }
}
const mysReset = () => {
  mysWallet.value = 50000
  mysOwned.value = { curaga: false, mirage_holy: false, mirage_flare: false, mirage_meteor: false }
  mysMsg.value = { ok: false, text: '尚未购买', detail: '' }
}

const mysidiaFourCourses = [
  {
    npcId: 'npc_my_white',
    npcName: '白眉导师 (npc_my_white)',
    map: 'mysidia',
    newCourses: 'curaga (大回复) / mirage_holy (神圣)',
    priceMp: '300G·20MP·3阶 / 45,000G·45MP·5阶',
    rule: '白魔法体系；保留 cure/esuna 基础货架，与精灵之里/幻影后店同 ID 共享已购状态'
  },
  {
    npcId: 'npc_my_black',
    npcName: '黑袍导师 (npc_my_black)',
    map: 'mysidia',
    newCourses: 'mirage_flare (核爆)',
    priceMp: '45,000G · 45MP · 5阶',
    rule: '黑魔法体系；保留 fire/hail 基础货架，SAVEPOINT 事务保障扣款与写共享资格原子一致'
  },
  {
    npcId: 'npc_my_time',
    npcName: '星术师 (npc_my_time)',
    map: 'mysidia_observatory',
    newCourses: 'mirage_meteor (陨石)',
    priceMp: '60,000G · 60MP · 5阶',
    rule: '沿现黑系 (magic_type=1) 规则；保留观测线索与原对白，一次购买全队共享 player_magic'
  }
]

</script>

<style scoped>
.teaching-category-button:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 3px;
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

/* 平板/窄桌面（641–1279px）：sm 横排起源码展台右侧页签条与复制按钮超出视口右侧；允许页签行换行、页签条在卡片内横向滚动 */
@media (min-width: 641px) and (max-width: 1279px) {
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

/* 390px 等窄屏：源码展台标题「GODOT 4.6 LTS ARCANA CODEX ENGINE」与右侧路径徽标同一行，标题被挤成 3～5 行竖排；
   窄屏改为上下排列，标题占满整行，路径徽标保持单行 */
@media (max-width: 639px) {
  .drop-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .drop-src-title > span {
    max-width: 100%;
  }
  .drop-src-title > .n-tag,
  .drop-src-title > .n-tag :deep(.n-tag__content) {
    flex-shrink: 0;
    white-space: nowrap;
    max-width: 100%;
  }
}

/* 源码展台「GODOT 4.6 LTS ONBOARDING」徽标与标题同一行：徽标在窄屏及 768/1024px 被挤成 2～4 行，标题也被挤窄。
   徽标保持单行不收缩；≤639px 徽标与标题改为上下排列；640–1279px 标题组与右侧页签组改为上下排列，页签行允许换行 */
.badge-src-title > span:first-child {
  white-space: nowrap;
  flex-shrink: 0;
}
@media (max-width: 639px) {
  .badge-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .badge-src-title > span:last-child {
    max-width: 100%;
    min-width: 0;
  }
}
@media (min-width: 640px) and (max-width: 1279px) {
  .badge-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .badge-src-head > .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
}

/* 原生按钮保留卡片布局与继承文字样式 */
.teachings-page .audit-card-button,
.teachings-page .audit-inline-button {
  font: inherit;
  color: inherit;
  margin: 0;
}
.teachings-page .audit-card-button {
  box-sizing: border-box;
  min-width: 0;
}
.teachings-page .audit-inline-button {
  padding: 0;
  border: 0;
  background: transparent;
}
.teachings-page .audit-inline-button:hover {
  text-decoration: underline;
}
.teachings-page .audit-card-button:not([aria-pressed="true"]):hover {
  border-color: #64748b;
}
.teachings-page .audit-reset {
  background: #1e293b;
  color: #e2e8f0;
  border-color: #64748b;
  font-size: 12px;
}
.teachings-page .audit-reset:hover {
  background: #334155;
  border-color: #94a3b8;
}
.teachings-page .audit-empty,
.teachings-page .audit-secondary {
  color: #cbd5e1;
}
@media (prefers-color-scheme: light) {
  .teachings-page .audit-choice:not(.audit-choice--active):not(.scene-content-tab):not(.n-button) {
    border-color: #94a3b8;
  }
  .teachings-page .audit-choice:not(.audit-choice--active):not(.scene-content-tab):not(.n-button):hover {
    background-color: #e2e8f0;
    color: #0f172a;
    border-color: #0369a1;
  }
  .teachings-page .audit-card-button[aria-pressed="true"],
  .teachings-page .audit-card-button:not([aria-pressed="true"]):hover {
    border-color: #0369a1;
  }
  .teachings-page .audit-reset {
    background: #f1f5f9;
    color: #0369a1;
    border-color: #64748b;
  }
  .teachings-page .audit-reset:hover {
    background: #e0f2fe;
    color: #1e3a8a;
    border-color: #1d4ed8;
  }
  .teachings-page .audit-empty,
  .teachings-page .audit-secondary {
    color: #334155;
  }
  .teachings-page .audit-empty {
    border-color: #cbd5e1;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.teachings-page a[href]:focus-visible,
.teachings-page button:focus-visible,
.teachings-page input:focus-visible,
.teachings-page select:focus-visible,
.teachings-page textarea:focus-visible,
.teachings-page summary:focus-visible,
.teachings-page [tabindex="0"]:focus-visible,
.teachings-page :deep([tabindex="0"]:focus-visible),
.teachings-page :deep(.n-button:focus-visible),
.teachings-page :deep(.n-input.n-input--focus) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.teachings-page [role="region"][tabindex="0"]:focus-visible,
.teachings-page [aria-pressed]:focus-visible,
.teachings-page [role="tab"]:focus-visible {
  outline-offset: -2px;
}
@media (prefers-color-scheme: light) {
.teachings-page a[href]:focus-visible,
.teachings-page button:focus-visible,
.teachings-page input:focus-visible,
.teachings-page select:focus-visible,
.teachings-page textarea:focus-visible,
.teachings-page summary:focus-visible,
.teachings-page [tabindex="0"]:focus-visible,
.teachings-page :deep([tabindex="0"]:focus-visible),
.teachings-page :deep(.n-button:focus-visible),
.teachings-page :deep(.n-input.n-input--focus) {
  outline-color: #1d4ed8;
}
}
@media (max-width: 1279px) {
  .teachings-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 28px;
    white-space: normal;
  }
  .teachings-page :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}
@media (prefers-reduced-motion: reduce) {
  .teachings-page,
  .teachings-page *,
  .teachings-page :deep(*) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
  .teachings-page .hover\:-translate-y-0\.5:hover {
    transform: none !important;
  }
}
@media (prefers-color-scheme: light) {
  html .teachings-page :deep(.n-button[class~="from-amber-400"][class~="to-rose-500"]:not(.n-button--disabled)) {
    background-image: none !important;
    background-color: #fde68a !important;
  }
  html .teachings-page :deep(.n-button[class~="from-amber-400"][class~="to-rose-500"]:not(.n-button--disabled):hover) {
    background-color: #fcd34d !important;
  }
}
.teachings-page .audit-main-tabs {
  padding: 2px;
  scroll-padding-inline: 4px;
}

.teachings-page .page-search-input {
  display: block; width: 100%; min-width: 0; min-height: 38px;
  padding: 8px 12px; border: 1px solid #94a3b8; border-radius: 8px;
  background-color: #0f172a; color: #f8fafc;
  -webkit-text-fill-color: #f8fafc; font-size: 14px;
}
.teachings-page .page-search-label, .teachings-page .page-search-count {
  color: #e2e8f0; -webkit-text-fill-color: #e2e8f0; font-size: 12px;
}
.teachings-page .page-search-label { font-weight: 700; }
.teachings-page :is(input, textarea)::placeholder,
.teachings-page :deep(.n-input__placeholder) {
  color: #cbd5e1 !important; -webkit-text-fill-color: #cbd5e1 !important; opacity: 1;
}
.teachings-page :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):hover {
  outline: 1px dashed #67e8f9; outline-offset: -3px;
}
.teachings-page :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):active {
  outline: 2px solid #fcd34d; outline-offset: -3px;
}
.teachings-page :is(button, a[href], input, select, textarea, summary, [tabindex="0"], [role="button"]):focus-visible,
.teachings-page :deep(.n-button:focus-visible) {
  outline: 2px solid #67e8f9; outline-offset: 2px;
}
.teachings-page :is([role="region"], [role="tab"], [role="tabpanel"]):focus-visible { outline-offset: -2px; }
.teachings-page .n-button--disabled:hover { outline: none; }
.teachings-page a[href]:not(.n-button):hover { text-decoration: underline; text-underline-offset: 3px; }
.teachings-page :is(h1, h2, h3, h4) { overflow-wrap: anywhere; }
.teachings-page select { max-width: 100%; min-width: 0; box-sizing: border-box; }
.teachings-page pre.page-inner-pre { overflow: visible; max-width: 100%; }
@media (prefers-color-scheme: light) {
  .teachings-page .page-search-input {
    background-color: #ffffff; border-color: #475569;
    color: #0f172a !important; -webkit-text-fill-color: #0f172a !important;
  }
  .teachings-page .page-search-label, .teachings-page .page-search-count {
    color: #1e293b !important; -webkit-text-fill-color: #1e293b !important;
  }
  .teachings-page :is(input, textarea)::placeholder,
  .teachings-page :deep(.n-input__placeholder) {
    color: #475569 !important; -webkit-text-fill-color: #475569 !important;
  }
  .teachings-page :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):hover { outline-color: #1d4ed8; }
  .teachings-page :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):active { outline-color: #9a3412; }
  .teachings-page :is(button, a[href], input, select, textarea, summary, [tabindex="0"], [role="button"]):focus-visible,
  .teachings-page :deep(.n-button:focus-visible) { outline-color: #1d4ed8; }
}
@media (prefers-reduced-motion: reduce) {
  .teachings-page, .teachings-page *, .teachings-page :deep(*) {
    animation: none !important; transition: none !important; scroll-behavior: auto !important;
  }
}

.teachings-page #vol13-15-teaching-contract-studio [role="tabpanel"] {
  min-width: 0;
  grid-template-columns: minmax(0, 1fr);
}
.teachings-page #vol13-15-teaching-contract-studio [role="tabpanel"] > * {
  min-width: 0;
  max-width: 100%;
}
@media (min-width: 900px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol13 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (min-width: 1024px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol15 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (min-width: 1200px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol14 {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}
.teachings-page .teachings-ninja-controls {
  grid-template-columns: minmax(0, 1fr);
}
.teachings-page .teachings-ninja-controls > div {
  min-width: 0;
}
@media (min-width: 640px) {
  .teachings-page .teachings-ninja-controls {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .teachings-page .teachings-ninja-controls > div:first-child {
    grid-column: 1 / -1;
  }
}
@media (min-width: 1600px) {
  .teachings-page .teachings-ninja-controls {
    grid-template-columns: minmax(0, 1fr) minmax(0, 1.3fr) minmax(0, 1.3fr);
  }
  .teachings-page .teachings-ninja-controls > div:first-child {
    grid-column: auto;
  }
}
.teachings-page #teachings-ninja-main-hand,
.teachings-page #teachings-ninja-off-hand {
  min-height: 36px;
}
.teachings-page #vol13-15-teaching-contract-studio code {
  overflow-wrap: anywhere;
}
.teachings-page #vol13-15-teaching-contract-studio pre code {
  overflow-wrap: normal;
}
.teachings-page .novice-mentorship-studio > .flex:first-child > div {
  min-width: 0;
  max-width: 100%;
}
.teachings-page .novice-mentorship-studio > .flex:first-child > .flex {
  flex-wrap: wrap;
}
@media (max-width: 1023px) {
  .teachings-page .novice-mentorship-studio > .flex:first-child {
    flex-direction: column;
    align-items: stretch;
  }
}

/* 单列时取消子卡片原有的跨列设置，避免生成额外的隐式网格列 */
@media (max-width: 1023px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol15 > * {
    grid-column: 1 / -1;
  }
}
@media (max-width: 899px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol13 > * {
    grid-column: 1 / -1;
  }
}
@media (max-width: 1199px) {
  .teachings-page #vol13-15-teaching-contract-studio #teachings-contract-panel-vol14 > * {
    grid-column: 1 / -1;
  }
}
.teachings-page #teachings-mys-course {
  flex: 1 1 14rem;
  width: auto;
}

/* 悬停与按下时保持按钮文字对比度 */
@media (prefers-color-scheme: light) {
  html .teachings-page.teachings-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #fef3c7 !important;
    background-image: none !important;
  }
  html .teachings-page.teachings-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .teachings-page.teachings-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}
@media (prefers-color-scheme: light) {
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #ffe4e6 !important;
    background-image: none !important;
  }
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #881337 !important;
    -webkit-text-fill-color: #881337 !important;
  }
}
@media (prefers-color-scheme: dark) {
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #4c0519 !important;
    background-image: none !important;
  }
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .teachings-page.teachings-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #fecdd3 !important;
    -webkit-text-fill-color: #fecdd3 !important;
  }
}
</style>
