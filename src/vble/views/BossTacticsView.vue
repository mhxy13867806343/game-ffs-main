<template>
  <div class="boss-tactics-page p-3 sm:p-6 max-w-7xl mx-auto space-y-8 text-gray-200">
    <!-- 头部横幅 -->
    <header class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-red-950/80 via-slate-900/90 to-purple-950/80 border border-red-500/30 shadow-[0_0_35px_rgba(239,68,68,0.15)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-red-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="boss-hero-layout relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="boss-hero-content min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-red-500/20 text-red-300 font-mono font-bold text-xs border border-red-500/30 max-w-full break-words leading-snug">
              VBLE World Bosses, VOL.03 Boss Sheet &amp;VOL.18/19 Reaper Studio v2.2.371
            </span>
            <span class="text-xs text-gray-400 leading-snug">首领攻坚全鉴、复利削减契约、冥界死神殉爆与终焉首领破限处决</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0" aria-hidden="true">👹</span>
            <span class="min-w-0">{{ bossTacticsList.length }} 柱世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            收录风之神殿翼手龙、卡尔纳克液态火焰、大桥死斗，乃至神龙大海啸、欧米茄与终焉虚空首领破限处决工坊。全息实装狂暴破盾、连携机制与针对克制沙盘。
          </p>
        </div>
        <div class="boss-hero-actions flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="info"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToVol03BossContractStudio"
          >
            <template #icon><span>🛡️</span></template>
            VOL.03 {{ bossTacticsList.length }} 首领总表与源氏偷盗
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToDrainReaperStudio"
          >
            <template #icon><span>💀</span></template>
            削减契约与死神殉爆工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToDawnStaggerStudio"
          >
            <template #icon><span>💥</span></template>
            破晓极意破防工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToWorldBossAiStudio"
          >
            <template #icon><span>👹</span></template>
            前往已收录首领 AI 工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToExecutionStudio"
          >
            <template #icon><span>⚔️</span></template>
            前往虚空破限处决工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToDualRaidStudio"
          >
            <template #icon><span>⚡</span></template>
            前往深渊双神演练
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToStudio"
          >
            <template #icon><span>⚔️</span></template>
            前往攻坚推演沙盘
          </n-button>
          <router-link custom to="/vble/docs/03_BOSS_TACTICS" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="error" class="shadow-md vble-nav-link">
              <template #icon><span>📖</span></template>
              首领攻坚白皮书 (VOL.03)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/18_MULTI_PHASE_BOSS_SKILLS" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="error" class="shadow-md vble-nav-link">
              <template #icon><span>⚡</span></template>
              多阶段绝技白皮书 (VOL.18)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/19_SKELETON_REAPER_MYTH" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="warning" class="shadow-md vble-nav-link">
              <template #icon><span>💀</span></template>
              冥界骨王与死神 (VOL.19)
            </n-button>
          </router-link>
          <router-link custom to="/vble/monsters" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              查看魔物图鉴
            </n-button>
          </router-link>
        </div>
      </div>
    </header>

    <!-- 核心统计概览卡片 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">已收录史诗首领</div>
        <div class="text-2xl font-black text-rose-400 font-mono mt-1">{{ bossList.length }} 尊</div>
        <div class="text-[10px] text-gray-500 mt-0.5">跨越三界与虚空深渊</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">最高攻坚难度</div>
        <div class="text-2xl font-black text-purple-400 font-mono mt-1">T4 虚空超神</div>
        <div class="text-[10px] text-gray-500 mt-0.5">欧米茄 / 神龙 / 终焉埃克斯迪斯</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">核心转阶段杀招</div>
        <div class="text-2xl font-black text-amber-400 font-mono mt-1">42 项机制</div>
        <div class="text-[10px] text-gray-500 mt-0.5">形态轮转 / 狂暴 / 即死倒计时</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">实机攻坚算法</div>
        <div class="text-2xl font-black text-emerald-400 font-mono mt-1">Godot 4.x</div>
        <div class="text-[10px] text-gray-500 mt-0.5">boss_tactics_battle.gd</div>
      </div>
    </div>

    <!-- 🛡️ VOL.03 §7-§10 全域首领参数总表、天平断头台/3层反击熔断与吉尔伽美什源氏四件套偷盗工坊 (v2.2.371) -->
    <div
      id="vol03-boss-contract-studio"
      class="p-5 sm:p-6 rounded-2xl bg-gradient-to-br from-slate-950 via-red-950/15 to-slate-900 border border-cyan-500/35 shadow-xl space-y-4"
    >
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-mono font-bold">
              VOL.03 §7-§10 BOSS CONTRACT STUDIO
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/40 text-xs font-mono font-bold">
              bossTactics.ts {{ bossTacticsList.length }} 首领对齐 · 3层反击熔断 · 源氏{{ vol03GenjiSetItems.length }}件套偷盗 (BOS-AC-01~06)
            </span>
          </div>
          <h2 class="text-base sm:text-lg font-extrabold text-white">
            🛡️ VOL.03 全域 {{ bossList.length }} 大首领数值总表、死神判官天平裁决 (`ΔHP/MP > 30%`) 与吉尔伽美什 {{ vol03GilgameshBattles.length }} 战源氏偷盗矩阵
          </h2>
        </div>
        <div class="flex flex-wrap gap-1.5" role="tablist" aria-label="VOL.03 首领总表与机制" @keydown="handleBossTabKeydown">
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol03StudioTab === 'sheet' ? 'bg-cyan-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol03StudioTab = 'sheet'" id="boss-vol03-tab-sheet" role="tab" :aria-selected="vol03StudioTab === 'sheet'" :tabindex="vol03StudioTab === 'sheet' ? 0 : -1" aria-controls="boss-vol03-panel"
          >
            📋 全域 {{ bossList.length }} 大首领参数总表 (§7)
          </button>
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol03StudioTab === 'mechanics' ? 'bg-amber-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol03StudioTab = 'mechanics'" id="boss-vol03-tab-mechanics" role="tab" :aria-selected="vol03StudioTab === 'mechanics'" :tabindex="vol03StudioTab === 'mechanics' ? 0 : -1" aria-controls="boss-vol03-panel-2 boss-vol03-panel-3"
          >
            ⚖️ 天平断头台 / 3层反击熔断 / 源氏偷盗 (§8-§10)
          </button>
        </div>
      </div>

      <!-- Tab 1: 全域 bossList 首领数值总表 -->
      <div v-if="vol03StudioTab === 'sheet'" class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 overflow-x-auto text-xs" id="boss-vol03-panel" role="tabpanel" tabindex="0" aria-labelledby="boss-vol03-tab-sheet">
        <table class="w-full text-left border-collapse text-[11px]">
          <thead>
            <tr class="border-b border-slate-800 text-gray-400">
              <th class="py-1.5 pr-2" scope="col">阶位</th>
              <th class="py-1.5 px-2" scope="col">站点 ID</th>
              <th class="py-1.5 px-2" scope="col">首领名称</th>
              <th class="py-1.5 px-2" scope="col">遭遇地点</th>
              <th class="py-1.5 px-2" scope="col">标称 HP</th>
              <th class="py-1.5 px-2" scope="col">阶段数</th>
              <th class="py-1.5 px-2" scope="col">弱点 / 吸收</th>
              <th class="py-1.5 pl-2" scope="col">核心掉落 / 偷盗</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="b in vol03BossSheet" :key="b.id" class="border-b border-slate-900/80">
              <td class="py-1.5 pr-2 font-mono font-bold text-amber-300">{{ b.tier }}</td>
              <td class="py-1.5 px-2 font-mono text-cyan-300">{{ b.id }}</td>
              <td class="py-1.5 px-2 font-bold text-white">{{ b.name }}</td>
              <td class="py-1.5 px-2 text-gray-300">{{ b.location }}</td>
              <td class="py-1.5 px-2 font-mono text-rose-300 font-bold">{{ b.hp }}</td>
              <td class="py-1.5 px-2 font-mono text-gray-300">{{ b.phases }}</td>
              <td class="py-1.5 px-2 text-amber-200">{{ b.weakness }}</td>
              <td class="py-1.5 pl-2 text-emerald-300">{{ b.loot }}</td>
            </tr>
          </tbody>
        </table>
        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol03-doc-title-original>
          <div class="font-bold text-violet-300 text-[11px]">📄 VOL.03 文档标题（原文照录）</div>
            <div class="font-bold text-emerald-300 text-sm">03. 首领机制战役与魔物全书白皮书 (Boss Tactics &amp; Bestiary Encyclopedia Master Spec)</div>
        </div>
        <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-boss-sheet-original>
          <div class="font-bold text-orange-300 text-sm">VOL.03 §7 全域首领数值总表（原文照录）</div>
          <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：VOL.03 §7 全域首领数值总表（原文照录）"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-orange-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">阶位</th><th class="py-1 pr-2" scope="col">站点 ID</th><th class="py-1 pr-2" scope="col">首领名称</th><th class="py-1 pr-2" scope="col">遭遇地点</th><th class="py-1 pr-2" scope="col">标称 HP</th><th class="py-1 pr-2" scope="col">阶段数</th><th class="py-1 pr-2" scope="col">弱点 / 吸收</th><th class="py-1 pr-2" scope="col">核心掉落 / 偷盗</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T1</td><td class="py-1 pr-2">wing-raptor</td><td class="py-1 pr-2">翼手龙 (Wing Raptor)</td><td class="py-1 pr-2">风之神殿 顶部祭坛</td><td class="py-1 pr-2">250</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">弱雷 / 闭翼拒攻</td><td class="py-1 pr-2">不死鸟之尾、风之水晶残片</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T1</td><td class="py-1 pr-2">siren</td><td class="py-1 pr-2">塞壬 (Siren)</td><td class="py-1 pr-2">船之坟场 沉船甲板</td><td class="py-1 pr-2">900</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">生体弱火 / 亡灵弱圣与回复药</td><td class="py-1 pr-2">青铜盾、静默之杖</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T1</td><td class="py-1 pr-2">magissa-forza</td><td class="py-1 pr-2">玛吉莎 &amp; 弗鲁扎</td><td class="py-1 pr-2">北之山 悬崖古道</td><td class="py-1 pr-2">650 + 850</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">弱沉默、弱睡眠</td><td class="py-1 pr-2">战斧、皮铠</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T1</td><td class="py-1 pr-2">liquid-flame</td><td class="py-1 pr-2">液态火焰 (Liquid Flame)</td><td class="py-1 pr-2">卡尔纳克火力船 动力核心</td><td class="py-1 pr-2">3,000</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">弱冰 / 吸火</td><td class="py-1 pr-2">炎之水晶残片、炎之戒</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T2</td><td class="py-1 pr-2">archaeoavis</td><td class="py-1 pr-2">古代始祖龙 (Archaeoavis)</td><td class="py-1 pr-2">朗卡浮空遗迹 核心中枢</td><td class="py-1 pr-2">6,400 + 2,500</td><td class="py-1 pr-2">5</td><td class="py-1 pr-2">四形态轮换 + 复活亡灵</td><td class="py-1 pr-2">飞空艇部件、金发饰</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T2</td><td class="py-1 pr-2">amazon-leviathan-drake</td><td class="py-1 pr-2">远古翠绿羽蛇神</td><td class="py-1 pr-2">亚马逊丛林 雨林古树冠</td><td class="py-1 pr-2">28,000</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">弱冰、弱风</td><td class="py-1 pr-2">翠羽长弓、蛇神鳞甲、24,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T2~T4</td><td class="py-1 pr-2">gilgamesh</td><td class="py-1 pr-2">吉尔伽美什</td><td class="py-1 pr-2">大桥 / 舰队 / 要塞 / 次元之隙</td><td class="py-1 pr-2">2,000 ~ 55,000</td><td class="py-1 pr-2">6（6 战）</td><td class="py-1 pr-2">可偷取源氏四件套</td><td class="py-1 pr-2">源氏盾/铠/兜/护手、伪石中剑</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T3</td><td class="py-1 pr-2">bounty-a-king-chimera</td><td class="py-1 pr-2">强化奇美拉</td><td class="py-1 pr-2">混沌神殿 南侧中央通道</td><td class="py-1 pr-2">18,500</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">弱水、弱冰</td><td class="py-1 pr-2">耐火斗篷、护盾指环、35,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T3</td><td class="py-1 pr-2">exdeath</td><td class="py-1 pr-2">艾克斯德斯 (Exdeath)</td><td class="py-1 pr-2">艾克斯德斯要塞 虚空王座</td><td class="py-1 pr-2">32,768</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">弱圣</td><td class="py-1 pr-2">次元之隙传送门开启</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T3</td><td class="py-1 pr-2">abyssal-kraken-cthulhu</td><td class="py-1 pr-2">深渊海怪·克拉肯</td><td class="py-1 pr-2">陨星之礁 水下大殿（远期规划）</td><td class="py-1 pr-2">52,000</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">极弱雷、弱冰</td><td class="py-1 pr-2">海皇三叉戟、克拉肯墨囊、42,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T3</td><td class="py-1 pr-2">cross-world-skeleton-king</td><td class="py-1 pr-2">冥界骨王·奥尔克斯</td><td class="py-1 pr-2">古代圣墓 B3F 唤魂祭坛</td><td class="py-1 pr-2">68,000</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">极弱圣与圣水 / 吸暗</td><td class="py-1 pr-2">亡者法冠、冥府唤魂石、50,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T4</td><td class="py-1 pr-2">bounty-s-death-eye</td><td class="py-1 pr-2">死神之眼 (Death Eye)</td><td class="py-1 pr-2">混沌神殿 深处暗廊（二周目）</td><td class="py-1 pr-2">42,000</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">弱圣与圣水（不死系）</td><td class="py-1 pr-2">钻石胸甲、盗贼小手、100,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T4</td><td class="py-1 pr-2">shinryu</td><td class="py-1 pr-2">神龙 (Shinryu)</td><td class="py-1 pr-2">次元之隙 宝箱怪陷阱</td><td class="py-1 pr-2">55,500</td><td class="py-1 pr-2">1</td><td class="py-1 pr-2">弱龙特攻</td><td class="py-1 pr-2">龙之纹章、诸神之黄昏</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T4</td><td class="py-1 pr-2">omega</td><td class="py-1 pr-2">欧米茄 (Omega)</td><td class="py-1 pr-2">次元之隙 机械瀑布洞窟</td><td class="py-1 pr-2">55,537</td><td class="py-1 pr-2">1</td><td class="py-1 pr-2">弱雷 / 吸收其余全元素</td><td class="py-1 pr-2">欧米茄勋章</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T4</td><td class="py-1 pr-2">cross-world-reaper-judge</td><td class="py-1 pr-2">深渊死神判官</td><td class="py-1 pr-2">虚无裂隙 灵魂审判之秤</td><td class="py-1 pr-2">135,000</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">弱物理贯穿、弱时空逆流</td><td class="py-1 pr-2">死神大镰、裁决圣袍、80,000G</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T4</td><td class="py-1 pr-2">neo-exdeath</td><td class="py-1 pr-2">新·艾克斯德斯</td><td class="py-1 pr-2">次元之隙 终焉虚无核心</td><td class="py-1 pr-2">220,000（4 部位）</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">部位各异</td><td class="py-1 pr-2">通关殿堂、二周目真·深渊解锁</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.03 §7 表格原文照录；上方首领表的台上措辞（如吉尔伽美什弱点列、二周目/远期括注）不改写本表。不关闭 §9。</div>
        </div>
        <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-section7-notes-original>
          <div class="font-bold text-orange-300 text-sm">VOL.03 §7 全域首领数值总表前后说明（原文照录）</div>
          <div class="text-gray-400 italic">门户数据源 src/vble/config/bossTactics.ts 共收录 核心首领（含主线、隐藏超神、酒馆悬赏与跨界首领）：</div>
          <div class="text-gray-400 italic">官网首领表展示对照见本卷 §11。那是静态表格，不复制替代本表，也不关闭 §9。BOS-AC 编号若出现在弱点列，只是标注，不是验收已通过。</div>
          <div class="text-[10px] text-gray-500">按 VOL.03 §7 表前与表后说明原文照录；不关闭 §9。</div>
        </div>
      </div>

      <!-- Tab 2: 死神判官天平断头台、3层反击熔断与吉尔伽美什 6 战偷盗矩阵 -->
      <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs" id="boss-vol03-panel-2" role="tabpanel" tabindex="0" aria-labelledby="boss-vol03-tab-mechanics">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span class="font-bold text-cyan-300 text-sm">⚖️ §8.1 深渊死神判官：第 5 回合天平断头台 (`ΔHP/MP > 30%`)</span>
            <span
              class="px-2 py-0.5 rounded font-mono text-[11px] font-bold"
              :class="simReaperJudgeTriggered ? 'bg-rose-500/20 text-rose-300' : 'bg-emerald-500/20 text-emerald-300'"
            >
              {{ simReaperJudgeTriggered ? '⚠️ 触发【灵魂断头台】' : '✔ 天平平衡安全' }}
            </span>
          </div>
          <div class="grid grid-cols-2 gap-3">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">全队存活 HP% 最大差值 (ΔHP):</span>
                <span class="font-mono font-bold text-rose-300">{{ simDeltaHpPct }}%</span>
              </div>
              <n-slider aria-label="全队存活 HP% 最大差值 (ΔHP) 滑杆" v-model:value="simDeltaHpPct" :min="0" :max="95" :step="5" v-control-label="'全队存活 HP% 最大差值 (ΔHP) 滑杆'" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">全队存活 MP% 最大差值 (ΔMP):</span>
                <span class="font-mono font-bold text-cyan-300">{{ simDeltaMpPct }}%</span>
              </div>
              <n-slider aria-label="全队存活 MP% 最大差值 (ΔMP) 滑杆" v-model:value="simDeltaMpPct" :min="0" :max="95" :step="5" v-control-label="'全队存活 MP% 最大差值 (ΔMP) 滑杆'" />
            </div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 text-[11px] text-gray-300">
            <div>• <strong>天平判定 (`turn % 5 == 0`)：</strong><code>max(ΔHP={{ simDeltaHpPct }}%, ΔMP={{ simDeltaMpPct }}%) = {{ Math.max(simDeltaHpPct, simDeltaMpPct) }}%</code> {{ simReaperJudgeTriggered ? '> 30% → 立即对差值偏离最大者降下【灵魂断头台】！' : '<= 30% → 全队血魔比例均衡，跳过断头台处决。' }}</div>
            <div>• <strong>BOS-AC-04 反击堆栈熔断：</strong>单次主动行动初始化 <code>counter_depth = 0</code>，当 <code>counter_depth &gt;= 3</code> 时，后续一切反击判定直接跳过并输出调试日志 <code>COUNTER_STACK_CAP_REACHED</code>，防止无限互反死锁。</div>
            <div class="mt-2 pt-2 border-t border-slate-800 space-y-2">
              <div class="font-bold text-rose-200">§8.1 回合计数 × 天平裁决推演</div>
              <div class="flex justify-between"><span class="text-gray-400">当前回合 turn</span><span class="font-mono text-amber-300">{{ bosTurn }}</span></div>
              <input id="boss-tactics-bos-turn" name="boss-tactics-bos-turn" aria-label="当前回合 turn" v-model.number="bosTurn" type="range" min="1" max="20" step="1" class="w-full accent-rose-400 cursor-pointer" />
              <div class="font-mono" :class="bosTurn % 5 === 0 ? (simReaperJudgeTriggered ? 'text-rose-300' : 'text-emerald-300') : 'text-gray-400'">
                {{ bosTurn % 5 === 0 ? ('turn % 5 == 0：回合初比对，' + (simReaperJudgeTriggered ? 'max(ΔHP, ΔMP) > 30% → 立即对差值最大者施放【灵魂断头台】' : 'max(ΔHP, ΔMP) ≤ 30% → 不施放')) : ('turn % 5 = ' + (bosTurn % 5) + '：非每满 5 回合，不进行天平裁决') }}
              </div>
              <div class="mt-2 pt-2 border-t border-slate-800 space-y-2" data-guillotine-target>
                <div class="font-bold text-rose-200">§8.1 差值最大者（出战位）</div>
                <div v-for="m in guillotineMembers" :key="m.id" class="grid grid-cols-[72px_1fr_1fr] gap-2 items-center">
                  <span class="font-mono text-gray-300">出战位 {{ m.id }}</span>
                  <label :for="'boss-tactics-dhp-' + m.id" class="flex items-center gap-1">ΔHP% <input :id="'boss-tactics-dhp-' + m.id" name="boss-tactics-dhp" :aria-label="'出战位 ' + m.id + ' ΔHP%'" v-model.number="m.dhp" type="range" min="0" max="95" step="5" class="flex-1 accent-rose-400 cursor-pointer" /></label>
                  <label :for="'boss-tactics-dmp-' + m.id" class="flex items-center gap-1">ΔMP% <input :id="'boss-tactics-dmp-' + m.id" name="boss-tactics-dmp" :aria-label="'出战位 ' + m.id + ' ΔMP%'" v-model.number="m.dmp" type="range" min="0" max="95" step="5" class="flex-1 accent-cyan-400 cursor-pointer" /></label>
                </div>
                <div class="font-mono text-[11px] text-gray-300" data-guillotine-scores>{{ guillotineScores }}</div>
                <div class="font-mono" data-guillotine-pick>{{ guillotinePickMsg }}</div>
                <div class="text-[10px] text-gray-500">条文写「立即对差值最大者施放」。本台用出战位 1～4 的个人 max(ΔHP%, ΔMP%) 指定目标；并列最大时条文未给出决胜规则，本台列出全部并列位。角色姓名与 WLD-C02 无关，不在此裁定。</div>
              </div>

            </div>
            <div class="mt-2 pt-2 border-t border-slate-800 space-y-2">
              <div class="font-bold text-cyan-200">§8.2 反击堆栈推演（BOS-AC-04）</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-1 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="bosCounterDepth = 0; bosCounterLog = ['主动行动：counter_depth = 0']">新的主动行动</button>
                <button type="button" class="px-2 py-1 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="bosTriggerCounter">受击触发反击</button>
              </div>
              <div class="font-mono text-gray-200">counter_depth = {{ bosCounterDepth }}</div>
              <div v-for="(l, i) in bosCounterLog" :key="i" class="font-mono text-[10px]" :class="l.includes('COUNTER_STACK_CAP_REACHED') ? 'text-rose-300' : 'text-gray-300'">{{ l }}</div>
            </div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2.5">
          <div class="font-bold text-amber-300 text-sm">🗡️ BOS-AC-06：吉尔伽美什 {{ vol03GilgameshBattles.length }} 战进程与源氏{{ vol03GenjiSetItems.length }}件套偷盗矩阵</div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div
              v-for="enc in vol03GilgameshBattles"
              :key="enc.battle"
              class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] space-y-0.5"
            >
              <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
                <span class="font-bold text-white">{{ enc.battle }} · {{ enc.place }}</span>
                <span class="font-mono text-rose-300">{{ enc.hp }}</span>
              </div>
              <div class="font-mono text-emerald-300">🎁 {{ enc.battle === '第 4 战' ? '掉落' : '偷盗' }}: {{ enc.steal }}</div>
              <div v-if="bosGenjiBattles.includes(enc.battle)" class="flex items-center gap-2 pt-1 flex-wrap">
                <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="bosSteal(enc.battle)" :aria-label="'100% 偷盗测试：' + enc.battle + ' · ' + enc.place">100% 偷盗测试</button>
                <span class="font-mono text-[10px]" :class="bosStolen[enc.battle] ? 'text-emerald-300' : 'text-gray-500'">{{ bosStealMsg[enc.battle] || '未偷盗' }}</span>
              </div>
            </div>
          </div>
          <div class="text-[10px] text-gray-500">BOS-AC-06：第 1/3/5/6 战各执行 100% 偷盗测试，每场限偷 1 次。展示台不是偷盗运行时。</div>
        </div>
      </div>
      <div v-if="vol03StudioTab === 'mechanics'" class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs" id="boss-vol03-panel-3" role="tabpanel" tabindex="0" aria-labelledby="boss-vol03-tab-mechanics">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/25 space-y-2">
          <div class="font-bold text-sky-200 text-sm">🪽 BOS-AC-01 翼手龙：闭翼受击 100% 爪击反击</div>
          <div class="flex flex-wrap gap-1.5 items-center">
            <span class="text-gray-400">翼手龙形态：</span>
            <button v-for="f in bosAcWingForms" :key="f" type="button" :aria-pressed="bosAcWingForm === f" class="px-2 py-0.5 rounded border cursor-pointer" :class="bosAcWingForm === f ? 'bg-sky-500 text-slate-950 border-sky-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="bosAcSetWing(f)">{{ f }}</button>
          </div>
          <div class="text-gray-300">{{ bosAcWingForm === '闭翼形态' ? '闭翼形态：展开双翼包裹躯体，物理/魔法防御提升 1000%，任何受到攻击均会触发必杀反击「爪击风暴」（Claw Storm）。' : '开翼形态：物理防御低，受到攻击正常受创。' }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="bosAcWingAttack">对翼手龙执行普攻</button>
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="bosAcWingTwenty">闭翼期执行普攻 20 次</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="bosAcSetWing(bosAcWingForm)">重置计数</button>
          </div>
          <div class="font-mono text-gray-200">普攻 {{ bosAcWingHits }} 次 · 爪击反击 {{ bosAcWingCounters }} 次</div>
          <div v-if="bosAcWingMsg" class="font-mono text-cyan-200">{{ bosAcWingMsg }}</div>
          <div class="text-[10px] text-gray-500">§1.1 / BOS-AC-01：闭翼期执行普攻 20 次，反击触发 20 次。「爪击风暴」的伤害数值文档未给出，不取数；§1.1 与总表的弱点属性差异（BOS-C02）仍待裁定，此处不涉及。展示台不是战斗运行时。</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/25 space-y-2">
          <div class="font-bold text-orange-300 text-sm">🔥 BOS-AC-02 液态火焰：三形态受击切换与冰属性克制</div>
          <div class="flex flex-wrap gap-1.5 items-center">
            <span class="text-gray-400">当前形态：</span>
            <button v-for="(f, i) in bosAcLfForms" :key="f" type="button" :aria-pressed="bosAcLfForm === i" class="px-2 py-0.5 rounded border cursor-pointer" :class="bosAcLfForm === i ? 'bg-orange-500 text-slate-950 border-orange-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="bosAcLfForm = i">{{ f }}</button>
          </div>
          <div class="text-gray-300">{{ bosAcLfDesc[bosAcLfForm] }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/40 text-amber-100 cursor-pointer" @click="bosAcLfHit('物理攻击')">物理攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="bosAcLfHit('冰属性攻击')">冰属性攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="bosAcLfHit('火属性攻击')">火属性攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="bosAcLfHit('其他攻击')">其他攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="bosAcLfForm = 0; bosAcLfLog = []">重置为人形</button>
          </div>
          <div v-if="bosAcLfLog.length" class="font-mono text-gray-200 space-y-0.5">
            <div v-for="(l, i) in bosAcLfLog" :key="i">{{ l }}</div>
          </div>
          <div class="text-[10px] text-gray-500">§1.3：人形受物理攻击后「概率」变为手掌形，概率文档未给出，台上不自动切换；龙卷形受冰属性攻击必定切回人形；火属性伤害被吸收（§7 弱点/吸收：弱冰 / 吸火）。「或」连接的反击不在此随机选取。展示台不是战斗运行时。</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/25 space-y-2">
          <div class="font-bold text-violet-300 text-sm">🐉 BOS-AC-03 古代始祖龙：四形态击败后无缝进入亡灵第 5 形态</div>
          <div class="flex flex-wrap gap-1.5">
            <button v-for="(f, i) in bosAcAaForms" :key="f" type="button" :aria-pressed="bosAcAaForm === i" class="px-2 py-0.5 rounded border cursor-pointer" :class="bosAcAaForm === i ? 'bg-violet-500 text-white border-violet-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="bosAcAaForm = i; bosAcAaMsg = ''">{{ f }}</button>
          </div>
          <div class="font-mono text-gray-200">当前：{{ bosAcAaForms[bosAcAaForm] }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/40 text-purple-200 cursor-pointer" @click="bosAcAaDefeat">当前形态 HP 归零</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="bosAcAaForm = 0; bosAcAaMsg = ''">重置为 Form 1</button>
          </div>
          <div v-if="bosAcAaMsg" class="font-mono text-violet-300">{{ bosAcAaMsg }}</div>
          <div class="text-[10px] text-gray-500">§1.4 / §8.1 第 2 条 / BOS-AC-03：前四形态总 HP 6,400；第 4 形态 HP 归零不触发胜利界面，锁血 1 并切换至独立 HP 池 2,500 HP，不死系标签生效，第 5 形态吃不死系克制。各形态弱点与吸收属性、圣属性伤害数值文档未逐项给出，此处不列。展示台不是战斗运行时。</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-blue-500/25 space-y-2">
          <div class="font-bold text-blue-200 text-sm">🌊 BOS-AC-05 神龙：开局必定先制施放「大海啸」</div>
          <label for="boss-tactics-bos-ac-sh-agi" class="flex items-center gap-1.5 cursor-pointer"><input id="boss-tactics-bos-ac-sh-agi" name="boss-tactics-bos-ac-sh-agi" aria-label="我方角色敏捷 9999" type="checkbox" v-model="bosAcShAgi" class="accent-blue-400" /><span>我方角色敏捷 9999</span></label>
          <label for="boss-tactics-bos-ac-sh-masamune" class="flex items-center gap-1.5 cursor-pointer"><input id="boss-tactics-bos-ac-sh-masamune" name="boss-tactics-bos-ac-sh-masamune" aria-label="该角色持有正宗（先攻特权）" type="checkbox" v-model="bosAcShMasamune" class="accent-blue-400" /><span>该角色持有正宗（先攻特权）</span></label>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
            <label :for="'boss-tactics-coral-' + i" v-for="(m, i) in bosAcShParty" :key="i" class="flex items-center gap-1.5 cursor-pointer p-1.5 rounded bg-slate-900 border border-slate-800"><input :id="'boss-tactics-coral-' + i" name="boss-tactics-coral" :aria-label="'队员 ' + (i + 1) + ' 佩戴珊瑚之戒'" type="checkbox" v-model="m.coral" class="accent-cyan-400" /><span>队员 {{ i + 1 }} 佩戴珊瑚之戒</span></label>
          </div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="bosAcShStart">入场 · 开局</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="bosAcShLog = []">清空记录</button>
          </div>
          <div v-if="bosAcShLog.length" class="font-mono text-gray-200 space-y-0.5">
            <div v-for="(l, i) in bosAcShLog" :key="i">{{ l }}</div>
          </div>
          <div class="text-[10px] text-gray-500">§3.2 / BOS-AC-05：开局先制行动（无论玩家速度多高），必定打出全屏「大海啸」，造成 7000~8000 水属性伤害；敏捷 9999 角色入场仍在神龙之后行动（正宗先攻特权除外）；佩戴珊瑚之戒可吸收为治疗。队员 HP 与珊瑚之戒回血量文档未在此给出，不取数。正宗先攻时我方先于神龙的具体行动，本卷未展开。展示台不是战斗运行时。</div>
        </div>
        <div class="lg:col-span-2 grid grid-cols-1 lg:grid-cols-2 gap-4">
          <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/25 space-y-2">
            <div class="font-bold text-emerald-200 text-sm">📉 §8.1 第 1 条 生命阈值 70% / 40% 阶段切换推演</div>
            <div class="flex justify-between"><span class="text-gray-400">首领当前 HP（展示用输入）</span><span class="font-mono text-emerald-300">{{ phsHp }}%</span></div>
            <input id="boss-tactics-phs-hp" name="boss-tactics-phs-hp" aria-label="首领当前 HP（展示用输入）" v-model.number="phsHp" type="range" min="0" max="100" step="1" class="w-full accent-emerald-400 cursor-pointer" />
            <div class="flex flex-wrap gap-2">
              <label :for="'boss-tactics-status-' + s" v-for="s in phsStatusNames" :key="s" class="flex items-center gap-1.5 cursor-pointer"><input :id="'boss-tactics-status-' + s" name="boss-tactics-status" :aria-label="s" type="checkbox" v-model="phsStatus[s]" class="accent-emerald-400" /><span>{{ s }}</span></label>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="phsAct">执行一次行动并完全结算</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="phsReset">重置</button>
            </div>
            <div class="font-mono text-gray-200">已结算阶段：{{ phsPhase }} · 回合限制计数器：{{ phsTurn }} · 首领短期控制：{{ phsActiveStatus }}</div>
            <div v-if="phsLog.length" class="font-mono text-gray-200 space-y-0.5 max-h-40 overflow-auto" tabindex="0" role="region" aria-label="推演记录：生命阈值阶段切换">
              <div v-for="(l, i) in phsLog" :key="i">{{ l }}</div>
            </div>
            <div class="text-[10px] text-gray-500">阈值只取 §8.1 举例的 70% / 40%。阶段转换后的首领行为文档未在此给出，不补写。展示台不是战斗运行时。</div>
          </div>
          <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/25 space-y-2">
            <div class="font-bold text-lime-200 text-sm">🐉 §8.1 第 2 条 古代始祖龙 Form 5 锁血切池推演</div>
            <div class="flex justify-between"><span class="text-gray-400">本次行动伤害（展示用输入）</span><span class="font-mono text-lime-300">{{ adDmg.toLocaleString() }}</span></div>
            <input id="boss-tactics-ad-dmg" name="boss-tactics-ad-dmg" aria-label="本次行动伤害（展示用输入）" v-model.number="adDmg" type="range" min="100" max="3000" step="100" class="w-full accent-lime-400 cursor-pointer" />
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="adHit">对当前形态造成伤害</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="adReset">重置</button>
            </div>
            <div class="font-mono text-gray-200">{{ adPool === 'first' ? '前四形态总 HP：' + adHp.toLocaleString() + ' / 6,400' : 'Form 5 独立 HP 池：' + adHp.toLocaleString() + ' / 2,500' }} · 不死系标签：{{ adPool === 'first' ? '未生效' : '生效' }}</div>
            <div v-if="adLog.length" class="font-mono text-gray-200 space-y-0.5 max-h-40 overflow-auto" tabindex="0" role="region" aria-label="推演记录：行动伤害">
              <div v-for="(l, i) in adLog" :key="i">{{ l }}</div>
            </div>
            <div class="text-[10px] text-gray-500">前四形态总 HP 6,400 与 Form 5 独立 HP 池 2,500 取自 §8.1 第 2 条。展示台不是战斗运行时。</div>
          </div>
        </div>
      </div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol03-portal-section11-original>
        <div class="font-bold text-cyan-100 text-[11px]">11. 门户站点对照：首领表、天平阈值与源氏偷盗卡（非引擎运行时）</div>
        <div class="text-gray-400 italic">官网首领页工坊（v2.2.371，#vol03-boss-contract-studio）对照本卷 §7 / §8 / §10。它是 16 行静态表、ΔHP/ΔMP 滑杆和 6 张偷盗卡，<strong class="text-gray-100">不是</strong>战斗或偷盗运行时。页签写着 BOS-AC-01～06，<strong class="text-gray-100">不能</strong>据此写成验收已通过。BOS-C01～03 仍按 §9 待裁定。同页另有 #drain-reaper-studio（VOL.18 削减 / VOL.19 亡语），<strong class="text-gray-100">不属于</strong>本契约工坊；联合对照见《18_MULTI_PHASE_BOSS_SKILLS.md》<strong class="text-gray-100">§9</strong>，本卷不重复。</div>
        <ul class="list-disc pl-4 space-y-1 text-gray-300">
          <li><strong class="text-gray-100">入口</strong>：/vble/bosses#vol03-boss-contract-studio</li>
          <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/BossTacticsView.vue（vol03BossSheet / simReaperJudgeTriggered / vol03GilgameshBattles）</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">11.1 已实现（官网展示）</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：11.1 已实现（官网展示）"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">合同</th><th class="py-1 pr-2" scope="col">官网行为</th><th class="py-1 pr-2" scope="col">说明</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§7 十六行总表</td><td class="py-1 pr-2">16 个站点 ID、阶位、名称、地点、标称 HP、阶段数与本表一致</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复整表</strong>。弱点列常加验收或冲突编号，例如翼手龙写成「闭翼100%反击 (BOS-AC-01)」、克拉肯写成「(BOS-C03)」。这些是标注，不是 AC 已通过，也不关闭 C03。死神判官弱点写成「每5回合天平裁决」，本表原文是「弱物理贯穿、弱时空逆流」；天平规则在 §8.1，不能用它替换弱点列。吉尔伽美什掉落顺序写成护手/盔/盾/铠（对应该偷盗场次），本表是盾/铠/兜/护手。现已把总表死神判官弱点列改回本表原文「弱物理贯穿、弱时空逆流」，吉尔伽美什掉落列改回本表「源氏盾/铠/兜/护手、伪石中剑」</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-C02 翼手龙弱点</td><td class="py-1 pr-2">总表与 bossTactics.ts 一样写「弱雷」</td><td class="py-1 pr-2">§1.1 仍是「弱点火魔法」。台上跟随总表，<strong class="text-gray-100">不是</strong>已裁定</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-C01 场次</td><td class="py-1 pr-2">标题与偷盗卡均按 6 战陈列</td><td class="py-1 pr-2">与 §7 及 §2 表格一致，但 §2 导语仍写「8 次战役」，冲突未关闭</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8.1 灵魂断头台阈值</td><td class="py-1 pr-2">默认 ΔHP 35%、ΔMP 20%，max &gt; 30 显示触发；两者都不超过 30 显示安全</td><td class="py-1 pr-2">滑杆范围 0～95（步进 5）只是台上范围。说明下方有回合滑杆（1～20），仅 turn % 5 == 0 时按阈值给出裁决结果；仍不指定「差值最大者」是哪一名队员。现于回合裁决下方加出战位 1～4 的个人 ΔHP% / ΔMP% 滑杆：仅 turn % 5 == 0 且个人 max(ΔHP%, ΔMP%) &gt; 30% 时，把【灵魂断头台】指向个人 max 最大的出战位；并列最大时条文未给出决胜规则，列出全部并列位。这不是战斗回合运行时</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8.2 / BOS-AC-04 反击熔断</td><td class="py-1 pr-2">同一栏复述 counter_depth 与 COUNTER_STACK_CAP_REACHED</td><td class="py-1 pr-2">说明下方有「受击触发反击」按钮的堆栈推演，&gt;= 3 后输出 COUNTER_STACK_CAP_REACHED。原说明文案写达到 == 3 时终止，§8.2 是 &gt;= 3 后跳过后续反击。现已把说明文案改为 §8.2 原文：「当 counter_depth &gt;= 3 时，后续一切反击判定直接跳过并输出调试日志 COUNTER_STACK_CAP_REACHED，防止无限互反死锁。」不能写成 AC-04 已通过</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-AC-06 源氏四件</td><td class="py-1 pr-2">6 张卡：第 1/3/5/6 战分别标源氏护手、盔、盾、铠</td><td class="py-1 pr-2">与验收要偷的四件一致，第 1/3/5/6 战卡上有「100% 偷盗测试」按钮，同场再次点击显示每场限偷 1 次。第 1 战地点写作「艾克斯德斯城地牢」，§2 是「卡尔纳克地牢阻击」；第 3 战「泽扎」对 §2「泽萨」；第 5 战「幻影回廊」对「钟楼」。第 4 战卡面写成「偷盗伪石中剑」，§2 写的是「掉落」。现已把第 1 / 3 / 5 战地点改回 §2 的「卡尔纳克地牢阻击」「泽萨舰队袭击船舷」「次元之隙 钟楼」，第 4 战卡面标签改为「掉落」。各战 HP（2,000 / 6,500 / 12,000 / 24,000 / 38,000 / 55,000）只在推演台给出，§7 只有总区间 2,000～55,000，不得当作新的分战合同。英文 Glove/Gloves 只是括注</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">11.2 未纳入或不得误读</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：11.2 未纳入或不得误读"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">对象</th><th class="py-1 pr-2" scope="col">出处</th><th class="py-1 pr-2" scope="col">当前状态</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">闭翼反击、液态火焰切形态、始祖龙第 5 形态、神龙开局大海啸</td><td class="py-1 pr-2">BOS-AC-01 / 02 / 03 / 05</td><td class="py-1 pr-2">只在总表弱点列加了编号，没有对应推演 。现于机制页签按 §1.1～§1.6 原文加翼龙幼龙 / 卡鲁拉博斯 / 液态火焰 / 原型防卫者 / 艾克斯德斯 / 新艾克斯德斯说明卡；并按 §2 / §3 原文加吉尔伽美什六场战役表与欧米茄 / 神龙 / 八岐大蛇说明卡；并按 §4～§6 原文加 AI 反击堆栈、限回合/宝箱怪三回合与战斗突发事件说明；并按 §8 原文加阶段切换优先级与反击熔断堆栈说明；并现于机制页签下方加四组推演：翼手龙选开翼 / 闭翼，单次普攻或「闭翼期执行普攻 20 次」计数爪击反击，闭翼 20 次反击 20 次；液态火焰三形态按钮与物理 / 冰属性 / 火属性 / 其他攻击，人形受物理攻击的变身概率文档未给出，不自动切换，手掌形受击变龙卷形，龙卷形受击必反击「吸血」或全体火炎风暴，受冰属性攻击必定切回人形，火属性伤害被吸收；始祖龙 Form 1～5 按钮与「当前形态 HP 归零」，Form 4 归零不进胜利结算，锁血 1 并切换至独立 HP 池 2,500 HP、不死系标签生效；神龙「入场 · 开局」按敏捷 9999 与正宗先攻特权勾选给出行动先后，4 名队员各自勾选珊瑚之戒，佩戴者吸收为治疗。仍只是展示台</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">阶段阈值 70% / 40%、始祖龙锁血切池</td><td class="py-1 pr-2">§8.1 第 1～2 条</td><td class="py-1 pr-2">本工坊无阶段切换演示。现于机制页签四组推演下方加两组演示：首领 HP 百分比滑杆与睡眠 / 麻痹 / 沉默勾选，「执行一次行动并完全结算」后若跨过 70% / 40% 则插入阶段转换演出、清除短期控制、回合限制计数器不重置；始祖龙前四形态总 HP 6,400，「对当前形态造成伤害」归零时不进入胜利结算，锁血 1 并切换至独立 HP 池 2,500，不死系标签生效</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.18 削减、VOL.19 亡语与抉择</td><td class="py-1 pr-2">同页 #drain-reaper-studio</td><td class="py-1 pr-2">不属于本工坊；对照见《18_MULTI_PHASE_BOSS_SKILLS.md》§9，此处不重复；现于机制页签 §8 原文卡之后按 §9 / §10 原文加 BOS-C01～C03 跨卷一致性待裁定事项表与 BOS-AC-01～06 验收标准表，只陈列，不裁定也不代表验收通过；现于机制页签 §4 说明卡内按 §4 原文照录怪物 AI 决策树的 mermaid 源码</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">11.3 门户展示验收对照</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：11.3 门户展示验收对照"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">编号</th><th class="py-1 pr-2" scope="col">验收项</th><th class="py-1 pr-2" scope="col">判定方式（针对官网首领工坊，不是引擎，亦不关闭 §9）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-PORTAL-01</td><td class="py-1 pr-2">16 行 ID 与关键列可对上 §7</td><td class="py-1 pr-2">16 个站点 ID 均在；不以本页复制或替代总表，也不因弱点列标注而关闭 BOS-C01～03</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-PORTAL-02</td><td class="py-1 pr-2">天平阈值按 max(ΔHP, ΔMP) &gt; 30 显示</td><td class="py-1 pr-2">默认 35 / 20 显示触发；调到均 ≤ 30 显示安全。回合滑杆仅在 5 / 10 / 15 / 20 时给出裁决结果</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BOS-PORTAL-03</td><td class="py-1 pr-2">第 1/3/5/6 战卡片标出对应源氏部件</td><td class="py-1 pr-2">四件名称可对上 BOS-AC-06 的对象；这不是 100% 偷盗测试，地点与第 4 战「偷盗/掉落」口径仍以 §2 为准</td></tr>
          </tbody>
        </table></div>
      <div class="text-[10px] text-gray-500">按 VOL.03 §11～§11.3 原文照录；门户对照说明，展示不代表 BOS-AC 或 BOS-PORTAL 验收已通过。BOS-C01～03 仍待裁定。</div>
    </div>

    <!-- 💀 VOL.18 剧情技能【削减 (BattleAttributeDrain)】复利衰减 & VOL.19 冥界骨王/死神亡语殉爆与三向抉择联合测算工坊 -->
    <div id="drain-reaper-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#181124]/95 via-[#121629]/95 to-[#0f1322]/95 border border-rose-500/40 shadow-[0_0_30px_rgba(244,63,94,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-rose-500/20 pb-4">
        <div class="space-y-1">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-rose-500/20 text-rose-300 font-mono text-xs font-bold border border-rose-500/30">
              VOL.18 &amp; VOL.19 AUTHORIZED CONTRACT STUDIO
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>💀</span> 剧情技能【削减 (BattleAttributeDrain)】复利衰减与冥界死神亡语殉爆联合推演工坊
            </h2>
          </div>
          <p class="text-xs text-gray-400">
            严格对齐《VOL.18》第 8 章复利衰减正值保底 1 公式与《VOL.19》第 15 章死神六形态弱点加价、HP&lt;20% 绝境 500% 超载及亡语临界殉爆结算契约
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <router-link custom to="/vble/docs/18_MULTI_PHASE_BOSS_SKILLS" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="error" secondary class="vble-nav-link">VOL.18 削减契约附录 →</n-button>
          </router-link>
          <router-link custom to="/vble/docs/19_SKELETON_REAPER_MYTH" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="warning" secondary class="vble-nav-link">VOL.19 死神公式总表 →</n-button>
          </router-link>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <!-- 左栏：VOL.18 BattleAttributeDrain 复利衰减模拟器 -->
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span class="text-sm font-bold text-rose-300 flex items-center gap-1.5">
              <span>🩸</span> VOL.18 【削减 (ATTR_DRAIN)】复利衰减推演器
            </span>
            <span class="text-[11px] font-mono text-amber-300">升级累计消耗: {{ drainSppCost }} SPP</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            <div>
              <span id="boss-drain-level-label" class="text-gray-400 block mb-1">技能等级 (Lv.1 ~ Lv.3):</span>
              <div role="group" aria-labelledby="boss-drain-level-label" class="flex gap-1.5">
                <button
                  v-for="lv in ([1, 2, 3] as const)"
                  :key="lv"
                  type="button"
                  :aria-pressed="drainSkillLevel === lv"
                  class="flex-1 py-1.5 rounded font-mono font-bold border transition-all cursor-pointer"
                  :class="drainSkillLevel === lv ? 'bg-rose-500 text-white border-rose-400' : 'bg-slate-900 text-gray-400 border-slate-700'"
                  @click="drainSkillLevel = lv"
                >
                  Lv.{{ lv }}
                </button>
              </div>
            </div>
            <div>
              <span id="boss-drain-target-label" class="text-gray-400 block mb-1">施放目标类型:</span>
              <div role="group" aria-labelledby="boss-drain-target-label" class="flex gap-1.5">
                <button
                  type="button"
                  :aria-pressed="drainTargetType === 'boss'"
                  class="flex-1 py-1.5 rounded font-mono font-bold border transition-all cursor-pointer"
                  :class="drainTargetType === 'boss' ? 'bg-amber-500 text-slate-950 border-amber-400' : 'bg-slate-900 text-gray-400 border-slate-700'"
                  @click="drainTargetType = 'boss'"
                >
                  首领 ({{ (drainRate * 100).toFixed(0) }}%)
                </button>
                <button
                  type="button"
                  :aria-pressed="drainTargetType === 'normal'"
                  class="flex-1 py-1.5 rounded font-mono font-bold border transition-all cursor-pointer"
                  :class="drainTargetType === 'normal' ? 'bg-cyan-500 text-slate-950 border-cyan-400' : 'bg-slate-900 text-gray-400 border-slate-700'"
                  @click="drainTargetType = 'normal'"
                >
                  普通敌 ({{ (drainRate * 100).toFixed(0) }}%)
                </button>
              </div>
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">目标当前属性值 (V_cur):</span>
                <span class="font-mono font-bold text-cyan-300">{{ drainInitialValue.toLocaleString() }}</span>
              </div>
              <n-slider aria-label="目标当前属性值 (V_cur) 滑杆" v-model:value="drainInitialValue" :min="1" :max="120000" :step="100" v-control-label="'目标当前属性值 (V_cur) 滑杆'" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">连续施放次数 (Cast Count):</span>
                <span class="font-mono font-bold text-rose-300">{{ drainCastCount }} 次</span>
              </div>
              <n-slider aria-label="连续施放次数 (Cast Count) 滑杆" v-model:value="drainCastCount" :min="1" :max="10" :step="1" v-control-label="'连续施放次数 (Cast Count) 滑杆'" />
            </div>
          </div>

          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2 text-xs">
            <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
              <span class="text-gray-400">复利衰减序列 (V_next = max(1, floor(V_cur * (1 - r)))):</span>
              <span class="font-mono font-bold text-emerald-400">最终剩余: {{ drainSequence[drainSequence.length - 1]?.toLocaleString() }}</span>
            </div>
            <div class="flex flex-wrap items-center gap-1.5 font-mono text-[11px]">
              <span class="px-2 py-0.5 rounded bg-slate-800 text-slate-300">初始 {{ drainInitialValue.toLocaleString() }}</span>
              <template v-for="(val, idx) in drainSequence" :key="idx">
                <span class="text-slate-500">→</span>
                <span class="px-2 py-0.5 rounded bg-rose-950/60 text-rose-300 border border-rose-500/30">
                  #{{ idx + 1 }}: {{ val.toLocaleString() }}
                </span>
              </template>
            </div>
            <div class="text-[11px] text-amber-300 pt-1 border-t border-slate-800">
              {{ drainSkillLevel === 3
                ? '⚡ Lv.3 满级专属：当指定削减属性为 HP 时，额外附加 20% 破甲（防御降低 20%），持续目标自身 2 次有效行动；StatusPage 面板不显示虚构 Lv.4。'
                : `📌 当前 Lv.${drainSkillLevel}：StatusPage 显示当前比例并标明 Lv.${drainSkillLevel + 1}（未取得）下级预览；最小保底值为 1，绝不直接致死。` }}
            </div>
            <div class="pt-2 border-t border-slate-800 space-y-2 text-[11px]">
            <div class="pt-2 border-t border-slate-800 space-y-2 text-[11px]">
              <div class="font-bold text-amber-200">§8.1 StatusPage 削减养成说明四档（Lv.0 ~ Lv.3）</div>
              <div class="flex flex-wrap gap-1.5">
                <button :aria-pressed="statusDrainLevel === lv" v-for="lv in ([0, 1, 2, 3] as const)" :key="'sp' + lv" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :class="statusDrainLevel === lv ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="statusDrainLevel = lv">Lv.{{ lv }}{{ lv === 0 ? '（未取得）' : '' }}</button>
              </div>
              <div class="p-2 rounded bg-slate-950 border border-slate-700 space-y-0.5 font-mono text-gray-200">
                <div class="text-[10px] text-gray-500">StatusPage · ATTR_DRAIN 节点</div>
                <div v-for="(l, i) in statusDrainLines" :key="i">{{ l }}</div>
              </div>
              <div class="text-[10px] text-gray-500">按 §8.1 表：Lv.0 显示「未取得」及 Lv.1（未取得）下级预览；Lv.1 / Lv.2 显示当前正式比例并标明下一级（未取得）预览；Lv.3 满级只显示当前效果，不构造 Lv.4。比例：普通 25% / 35% / 50%，首领 5% / 8% / 12%；累计 SPP 0 / 10 / 55 / 160。此档位独立于上方推演器等级。</div>
            </div>
              <div class="font-bold text-rose-200">§8.1 / MPB-AC-02 指定削减属性 · Lv.3 HP 破甲持续推演</div>
              <div class="flex flex-wrap gap-1.5">
                <button :aria-pressed="drainAttr === at" v-for="at in drainAttrOptions" :key="at" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="drainAttr === at ? 'bg-rose-500 text-white border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="drainAttr = at; drainArmorReset()">{{ at }}</button>
              </div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="drainCastArmor">施放【削减】（Lv.{{ drainSkillLevel }} · {{ drainAttr }}）</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" :disabled="!drainArmorActive" @click="drainTargetAct(true)">目标有效行动</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" :disabled="!drainArmorActive" @click="drainTargetAct(false)">眩晕/麻痹跳过回合</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="drainArmorReset">重置</button>
              </div>
              <div class="font-mono" :class="drainArmorActive ? 'text-rose-300' : 'text-gray-300'">{{ drainArmorActive ? '破甲 20%（防御力降低 20%）生效中 · 目标已完成有效行动 ' + drainArmorActs + '/2' : '目标当前无破甲' }}</div>
              <div v-if="drainArmorMsg" class="font-mono text-cyan-200">{{ drainArmorMsg }}</div>
              <div class="text-[10px] text-gray-500">属性按 §8.1：HP / MP / 攻击 / 防御 / 魔力 / 精神 / 速度。仅 Lv.3 且指定 HP 时挂载破甲；目标完成第 2 次有效行动后立即移除，眩晕/麻痹跳过回合不计为有效行动。再次施放是否刷新持续期文档未写，本台再次满足条件时重新从 0 计。展示台不是战斗运行时。</div>
            </div>
          </div>
        </div>

        <!-- 右栏：VOL.19 冥界骨王与死神亡语殉爆 & 三向抉择结算器 -->
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span class="text-sm font-bold text-amber-300 flex items-center gap-1.5">
              <span>⚖️</span> VOL.19 死神亡语临界殉爆与战中三向抉择推演器
            </span>
            <span class="text-[11px] font-mono text-cyan-300">后备队员共享 50% AP</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">我方英雄最大生命 (Hero.MaxHP):</span>
                <span class="font-mono font-bold text-emerald-300">{{ reaperHeroMaxHp }}</span>
              </div>
              <n-slider aria-label="我方英雄最大生命 (Hero.MaxHP) 滑杆" v-model:value="reaperHeroMaxHp" :min="1500" :max="9999" :step="100" v-control-label="'我方英雄最大生命 (Hero.MaxHP) 滑杆'" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">死神魔攻面板 (Boss.MATK):</span>
                <span class="font-mono font-bold text-purple-300">{{ reaperBossMatk }}</span>
              </div>
              <n-slider aria-label="死神魔攻面板 (Boss.MATK) 滑杆" v-model:value="reaperBossMatk" :min="400" :max="3500" :step="50" v-control-label="'死神魔攻面板 (Boss.MATK) 滑杆'" />
            </div>
            <div>
              <span id="boss-reaper-choice-label" class="text-gray-400 block mb-1">HP&lt;20% 战中三向抉择分支:</span>
              <div role="group" aria-labelledby="boss-reaper-choice-label" class="boss-reaper-choices flex gap-1.5">
                <button :aria-pressed="reaperChoice === opt.key"
                  v-for="opt in reaperChoiceOptions"
                  :key="opt.key"
                  type="button"
                  class="flex-1 py-1.5 px-2 rounded font-mono text-[11px] font-bold border transition-all cursor-pointer"
                  :class="reaperChoice === opt.key ? 'bg-amber-500 text-slate-950 border-amber-400' : 'bg-slate-900 text-gray-400 border-slate-700'"
                  @click="reaperChoice = opt.key"
                >
                  {{ opt.label }}
                </button>
              </div>
            </div>
            <div class="flex items-center justify-between bg-slate-900/70 px-3 py-2 rounded-lg border border-slate-800">
              <span class="text-gray-300">挂载护盾 (Protect / Shell ×0.6):</span>
              <n-switch aria-label="挂载护盾 (Protect / Shell ×0.6)" v-model:value="reaperHasShield" size="small" />
            </div>
          </div>

          <div class="grid grid-cols-3 gap-2.5 text-center text-xs">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-rose-500/30">
              <div class="text-[10px] text-gray-400">亡语殉爆单人承伤</div>
              <div class="text-base font-black text-rose-400 font-mono mt-0.5">{{ reaperExplosionDamage }}</div>
              <div class="text-[10px] text-gray-500">占最大HP {{ ((reaperExplosionDamage / reaperHeroMaxHp) * 100).toFixed(1) }}%</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-cyan-500/30">
              <div class="text-[10px] text-gray-400">抉择奖励 (SPP / AP)</div>
              <div class="text-sm font-black text-cyan-300 font-mono mt-0.5">+{{ currentReaperChoice.spp }} SPP / +{{ currentReaperChoice.ap }} AP</div>
              <div class="text-[10px] text-gray-500">后备 +{{ currentReaperChoice.ap / 2 }} AP</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-amber-500/30">
              <div class="text-[10px] text-gray-400">经验与金币结算</div>
              <div class="text-sm font-black text-amber-300 font-mono mt-0.5">{{ currentReaperChoice.exp.toLocaleString() }} EXP</div>
              <div class="text-[10px] text-gray-500">{{ currentReaperChoice.gold.toLocaleString() }} G</div>
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-rose-500/30 space-y-2 text-xs">
            <div class="font-bold text-rose-200">§8.1 / SKR-AC-04 殉爆波及全员与 party_wiped_out 结算推演</div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2">
              <div v-for="(m, i) in wipeParty" :key="i" class="p-2 rounded bg-slate-950 border border-slate-800 space-y-1">
                <div class="flex justify-between"><label :for="'boss-tactics-wipe-hp-' + i" class="text-gray-300">队员 {{ i + 1 }}</label><span class="font-mono text-emerald-300">HP {{ m.hp.toLocaleString() }} / {{ reaperHeroMaxHp.toLocaleString() }}</span></div>
                <input :id="'boss-tactics-wipe-hp-' + i" name="boss-tactics-wipe-hp" :aria-label="'队员 ' + (i + 1) + ' HP'" v-model.number="m.hp" type="range" min="0" max="9999" step="50" class="w-full accent-emerald-400 cursor-pointer" @input="m.hp = Math.min(m.hp, reaperHeroMaxHp)" />
                <label :for="'boss-tactics-wipe-shield-' + i" class="flex items-center gap-1.5 cursor-pointer"><input :id="'boss-tactics-wipe-shield-' + i" name="boss-tactics-wipe-shield" :aria-label="'队员 ' + (i + 1) + ' protect / shell'" type="checkbox" v-model="m.shield" class="accent-rose-400" /><span>protect / shell</span></label>
              </div>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="wipeResolve">Boss HP 归零 · 结算殉爆</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="wipeReset">重置队员 HP</button>
            </div>
            <div v-if="wipeLog.length" class="font-mono text-gray-200 space-y-0.5">
              <div v-for="(l, j) in wipeLog" :key="j">{{ l }}</div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-1.5">
              <div v-for="d in wipeDrops" :key="d.key" class="p-1.5 rounded border" :class="reaperChoice === d.key ? 'border-amber-400 bg-amber-500/10' : 'border-slate-800 bg-slate-950'">
                <div class="font-bold text-amber-200">{{ d.label }}</div>
                <div class="text-gray-300">专属掉落：{{ d.drop }}</div>
                <div class="text-gray-300">NPC 状态：{{ d.npc }}</div>
              </div>
            </div>
            <div class="text-[10px] text-gray-500">每位队员按自身 Hero.MaxHP（上方滑杆）与各自护盾计算 §15.1 公式；队员编号、HP 为展示用输入。HP 为 0 的已倒地队员不追加受创。「或」连接的掉落不在此随机选取。防御姿态、减伤装备与保命被动的减免数值文档未给出，不纳入。展示台不是战役结算运行时。</div>
          </div>
        </div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-purple-500/30 space-y-3 text-xs">
        <div class="font-bold text-purple-300 text-sm">☠️ VOL.19 六形态弱点加价 · HP&lt;20% 500% 超载 · 分身隔离 · 五匙洗牌推演</div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-3">
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol19-header-toc-original>
        <div class="font-bold text-teal-300 text-sm">☠️ VOL.19 文首信息与目录（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">骷髅与死神双重角色系统设计规范 (Skeleton &amp; Reaper Boss/NPC Spec)</div>
        <div class="text-gray-400 italic leading-relaxed"><strong class="text-gray-100">版本</strong>：v1.4.0</div>
        <div class="text-gray-400 italic leading-relaxed"><strong class="text-gray-100">文档性质</strong>：策划设计与核心战斗/剧情交互技术架构规范（PRD / System Spec）</div>
        <div class="text-gray-400 italic leading-relaxed"><strong class="text-gray-100">状态</strong>：已评审并归档待落地</div>
        <div class="text-gray-400 italic leading-relaxed"><strong class="text-gray-100">关联规范</strong>：</div>
        <div class="text-gray-400 italic leading-relaxed">- 170+ 多形态 Boss 连战与剧情技能设计规范</div>
        <div class="text-gray-400 italic leading-relaxed">- 全 30 章节架构与场景生成规则规范</div>
        <div class="text-gray-400 italic leading-relaxed">- 不死系治疗反转与装备抗性规则</div>
        <div class="text-gray-400 italic leading-relaxed">- 战斗场景排布与体型常量定义 (<code>BODY_SIZE_VISUAL_LIMITS</code>)</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">目录</div>
        <div class="text-gray-300 leading-relaxed pl-3">1. 系统概述与设计定位</div>
        <div class="text-gray-300 leading-relaxed pl-3">2. 双重身份设计：NPC 探索与 Boss 战役</div>
        <div class="text-gray-300 leading-relaxed pl-3">3. 六大形态随机流变系统 (Randomized Hexa-Form System)</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 3.1 默认形态与 5 大元素特化形态定义</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 3.2 战斗内全随机变相机制与属性流转算法</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 3.3 克制惩罚机制（“弱点加价”公式）</div>
        <div class="text-gray-300 leading-relaxed pl-3">4. 全图鉴怪物与既往 Boss 召唤体系</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 4.1 深渊召徕范围：从者自身、常规魔物与既往 Boss 亡魂</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 4.2 战场空位与体型排布动态调度</div>
        <div class="text-gray-300 leading-relaxed pl-3">5. 商店可购魔法技能库与形态协同施法</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 5.1 全城镇商店可购魔法解析与映射</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 5.2 形态流变对商店魔法的增幅矩阵</div>
        <div class="text-gray-300 leading-relaxed pl-3">6. 生命阈值双阶段狂暴机制</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 6.1 HP &lt; 50%：属性强化觉醒</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 6.2 HP &lt; 20%：5 倍属性绝境爆发</div>
        <div class="text-gray-300 leading-relaxed pl-3">7. 体型制约分身机制与绝对伤害隔离</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 7.1 体型规格（Body Size）与分身上限算法</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 7.2 分身与主分身（本体）伤害隔离法则</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 7.3 分身战术行为与真假识别博弈</div>
        <div class="text-gray-300 leading-relaxed pl-3">8. 亡语绝杀机制：临界自爆（全存活成员受创）</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 8.1 自爆触发条件与结算规则</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 8.2 全员波及逻辑与战术博弈应对</div>
        <div class="text-gray-300 leading-relaxed pl-3">9. 战斗场景内 3 个剧情抉择系统</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 9.1 抉择触发时机与战局暂停交互</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 9.2 三项决策分支（“是否/中立”）与战局分支矩阵</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 9.3 对后续剧情、支线与 NPC 羁绊的影响</div>
        <div class="text-gray-300 leading-relaxed pl-3">10. 战利品掉落与动态随机「五匙辨真」解谜机制</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 10.1 三大掉落类别：剧情道具、高阶材料与五匙之谜</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 10.2 动态随机洗牌算法（4 假 1 真完全随机分配）</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 10.3 五把钥匙暗喻线索与动态真伪破绽特征</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 10.4 假钥匙误用惩罚与开锁陷阱</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 10.5 真钥匙鉴别途径与终极宝库收益</div>
        <div class="text-gray-300 leading-relaxed pl-3">11. 养成资源结算与点数获取体系（剧情点 SPP 与 AP/JP 机制）</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 11.1 核心概念对齐：SPP、AP (JP)、EXP 与金币定义</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 11.2 三大抉择路线的点数产出倾斜矩阵表</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 11.3 真钥匙宝库的二次点数大爆发</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 11.4 队伍分配与结算资格规范</div>
        <div class="text-gray-300 leading-relaxed pl-3">12. 战斗状态机与逻辑时序图</div>
        <div class="text-gray-300 leading-relaxed pl-3">13. GDScript 数据契约与核心系统草案</div>
        <div class="text-gray-300 leading-relaxed pl-3">14. 实施规划与落地路线 (Roadmap)</div>
        <div class="text-[10px] text-gray-500">按 VOL.19 文首标题、版本、文档性质、状态、关联规范与目录原文照录；目录链接只保留文字。</div>
      </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-purple-500/40 space-y-2 lg:col-span-2" data-vol19-overview>
            <div class="font-bold text-purple-200">§1 系统概述与设计定位（原文展示）</div>
            <div class="text-gray-300 text-[11px]">在本作的暗黑奇幻史诗架构中，骷髅（Skeleton） 与 死神（Reaper） 承担了极具张力的“双重镜像”生态位。它们既不是单纯的刷怪木桩，也不是扁平的恶魔傀儡，而是贯穿世界观主暗线的重要存在：</div>
            <ol class="space-y-1 text-[11px] text-gray-300">
              <li>1. 双重身份深度（Dual Role）：在探索场景中，他们是掌握古老禁忌知识、引渡亡魂、设立试炼的 NPC；在特定主线转折、深渊暗门或誓约崩坏时，他们将化身为压迫感极强的 场景/剧情 Boss。</li>
              <li>2. 六大形态全随机流变（Randomized Hexa-Form Shift）：具有 1 个属性均衡的默认基础形态，以及 5 个特化属性形态（火、水、风雷、地、暗）。开战初始形态与战斗过程中的变身皆采用动态完全随机抽取机制，变身带来针对性属性强化的同时，亦遵循严苛的“弱点加价”惩罚法则。</li>
              <li>3. 全图鉴与既往 Boss 召唤能力（Summoning Master）：除分身外，他们掌握跨越时间与冥界的召唤大权，能唤醒自身骨卫、常规魔物乃至前期已被击败的剧情 Boss 亡魂重临战场。</li>
              <li>4. 商店魔法精通（Shop Magic Repertoire）：娴熟施展凡间各大城镇商店贩售的全部白/黑魔法，并与自身当前随机抽取出的元素形态产生协同增幅。</li>
              <li>5. 阶梯式濒死压迫（Double HP Thresholds）：血量跌破 50% 属性激活强化；跌破 20% 触发绝境潜能，全属性跃升 5 倍，将战斗紧张度推向峰值。</li>
              <li>6. 体型约束分身与严格伤害隔离（Size-Capped Clones &amp; Damage Isolation）：分身数量由生物体型（body_size）与战场空间容积共同决定；更关键的是，主角击中分身只会削减分身自身的生命与属性，绝不波及主分身（本体），迫使玩家运用洞察、走位与群体驱散进行真假博弈。</li>
              <li>7. 临界亡语自爆绝杀（Death Throes Detonation）：死亡绝非终结，Boss 阵亡瞬间触发毁灭性灵魂大自爆，主角方只要活着的所有队员全员承受巨额伤害，贪刀残血将面临灭顶之灾。</li>
              <li>8. 战中剧情三向抉择（In-Battle 3-Choice Decision）：打破“遇怪即砍”的单一体验，在战斗激烈交锋中直接插入关键的剧情抉择弹窗，提供 3 个具有深远走向的“是否/特殊”分支，将战斗结果转化为剧情分水岭。</li>
              <li>9. 战后五匙动态随机解谜系统（Randomized Five Keys Mystery）：战利品掉落专属剧情道具、高阶稀有锻造材料及 5 把神秘钥匙；哪 1 把是真钥匙、哪 4 把是陷阱假钥匙完全由系统伪随机种子动态洗牌决定，彻底杜绝死记硬背与背板解密。</li>
              <li>10. 双轨高阶养成资源释放（SPP &amp; AP/JP Pipeline）：击溃或化解对决将释放丰厚的剧情技能点（SPP）与职业能力点（AP / 即经典 JP），不同决策路线产生明确的养成资源倾斜，真钥匙宝库更提供二次点数飞跃。</li>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.19 §1 原文展示；各项细则见下方对应章节卡。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-sky-500/40 space-y-2 lg:col-span-2" data-vol19-lifecycle>
            <div class="font-bold text-sky-200">§12.1 完整生命周期时序（含随机形态、召唤、魔法、自爆、动态五匙与点数结算 · 原文展示）</div>
            <ol class="space-y-0.5 font-mono text-[11px] text-gray-300">
              <li>Note over Boss: 开局：🎲 随机抽取初始形态；HP 100%</li>
              <li>Player-&gt;&gt;BM: 发起战役</li>
              <li>BM-&gt;&gt;Boss: 初始部署 (施加随机形态抗性与加价)</li>
              <li>loop 常态交锋 (HP &gt; 50%)</li>
              <li>Boss-&gt;&gt;Boss: 🎲 动态随机抽取下一个形态 0~5 (火/水/风/地/暗)</li>
              <li>Boss-&gt;&gt;SummonMgr: 召唤常规魔物/从者 (依空位排布)</li>
              <li>Boss-&gt;&gt;Player: 施放商店黑/白魔法 (火/冰/雷/猛毒等)</li>
              <li>Player-&gt;&gt;Boss: 针对实时 roll 出形态弱点加价 (2.5x 结算)</li>
              <li>（结束）</li>
              <li>Note over Boss: HP 跌破 50% 觉醒</li>
              <li>Boss-&gt;&gt;Boss: 全属性提升 35% · 随机变身频率提高</li>
              <li>Boss-&gt;&gt;SummonMgr: 召徕往昔 Boss 亡魂 (Garland/Astos 幻影)</li>
              <li>loop 激战阶段 (50% &gt; HP &gt; 20%)</li>
              <li>Player-&gt;&gt;Boss: 集火突破</li>
              <li>（结束）</li>
              <li>Note over Boss: HP 跌破 20% 绝境爆发!</li>
              <li>Boss-&gt;&gt;Boss: 全属性超载提升 5 倍 (500%)!</li>
              <li>Boss-&gt;&gt;SummonMgr: 依据 body_size 生成受限分身 (伤害绝对隔离)</li>
              <li>BM-&gt;&gt;UI: 挂起战斗时钟，弹出 3 个剧情抉择</li>
              <li>UI--&gt;&gt;Player: 展示【是否/特殊】3 选项</li>
              <li>Player-&gt;&gt;UI: 做出选择 (例如选择【选项 2: 决绝斩灭】)</li>
              <li>UI-&gt;&gt;BM: 派发抉择数据 (弱点加价 4.0x, 保持 5 倍)</li>
              <li>Player-&gt;&gt;Boss: 命中主分身本体, HP 降至 0!</li>
              <li>critical 临界亡语大自爆</li>
              <li>Boss-&gt;&gt;BM: 触发自爆绝技 (Death Detonation)</li>
              <li>BM-&gt;&gt;Player: 扫描主角方全部存活成员</li>
              <li>Player--&gt;&gt;Player: 存活全员强制承受巨额 AOE 伤害!</li>
              <li>（结束）</li>
              <li>alt 仍有队员存活 (HP &gt; 0)</li>
              <li>BM-&gt;&gt;RewardHelper: 结算养成资源 (发放 SPP +20, AP +160, EXP +30,000)</li>
              <li>BM-&gt;&gt;LootMgr: 触发战利品洗牌算法</li>
              <li>LootMgr--&gt;&gt;Player: 🎲 随机指定 1 真 4 假发放 5 把古钥匙与材料</li>
              <li>else 全员阵亡</li>
              <li>BM--&gt;&gt;Player: 同归于尽, 战斗失败 Game Over!</li>
              <li>（结束）</li>
            </ol>
            <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto whitespace-pre" data-vol19-lifecycle-source tabindex="0" role="region" aria-label="首领机制原文：§12.1 完整生命周期时序（含随机形态、召唤、魔法、自爆、动态五匙与点数结算 · 原文展示）">sequenceDiagram
    autonumber
    actor Player as 玩家队伍
    participant BM as BattleManager (战斗调度)
    participant Boss as SkeletonReaperBoss (主分身/本体)
    participant SummonMgr as SummonManager (召唤与分身调度)
    participant UI as BattleStoryUI (剧情抉择)
    participant RewardHelper as BattleRewardHelper (点数结算)
    participant LootMgr as FiveKeysResolver (战利品与动态五匙)

    Note over Boss: 开局：🎲 随机抽取初始形态&lt;br/&gt;HP 100%
    Player-&gt;&gt;BM: 发起战役
    BM-&gt;&gt;Boss: 初始部署 (施加随机形态抗性与加价)

    loop 常态交锋 (HP &gt; 50%)
        Boss-&gt;&gt;Boss: 🎲 动态随机抽取下一个形态 0~5 (火/水/风/地/暗)
        Boss-&gt;&gt;SummonMgr: 召唤常规魔物/从者 (依空位排布)
        Boss-&gt;&gt;Player: 施放商店黑/白魔法 (火/冰/雷/猛毒等)
        Player-&gt;&gt;Boss: 针对实时 roll 出形态弱点加价 (2.5x 结算)
    end

    Note over Boss: HP 跌破 50% 觉醒
    Boss-&gt;&gt;Boss: 全属性提升 35% · 随机变身频率提高
    Boss-&gt;&gt;SummonMgr: 召徕往昔 Boss 亡魂 (Garland/Astos 幻影)
    
    loop 激战阶段 (50% &gt; HP &gt; 20%)
        Player-&gt;&gt;Boss: 集火突破
    end

    Note over Boss: HP 跌破 20% 绝境爆发!
    Boss-&gt;&gt;Boss: 全属性超载提升 5 倍 (500%)!
    Boss-&gt;&gt;SummonMgr: 依据 body_size 生成受限分身 (伤害绝对隔离)
    
    BM-&gt;&gt;UI: 挂起战斗时钟，弹出 3 个剧情抉择
    UI--&gt;&gt;Player: 展示【是否/特殊】3 选项
    Player-&gt;&gt;UI: 做出选择 (例如选择【选项 2: 决绝斩灭】)
    UI-&gt;&gt;BM: 派发抉择数据 (弱点加价 4.0x, 保持 5 倍)

    Player-&gt;&gt;Boss: 命中主分身本体, HP 降至 0!
    
    critical 临界亡语大自爆
        Boss-&gt;&gt;BM: 触发自爆绝技 (Death Detonation)
        BM-&gt;&gt;Player: 扫描主角方全部存活成员
        Player--&gt;&gt;Player: 存活全员强制承受巨额 AOE 伤害!
    end

    alt 仍有队员存活 (HP &gt; 0)
        BM-&gt;&gt;RewardHelper: 结算养成资源 (发放 SPP +20, AP +160, EXP +30,000)
        BM-&gt;&gt;LootMgr: 触发战利品洗牌算法
        LootMgr--&gt;&gt;Player: 🎲 随机指定 1 真 4 假发放 5 把古钥匙与材料
    else 全员阵亡
        BM--&gt;&gt;Player: 同归于尽, 战斗失败 Game Over!
    end</pre>
            <div class="text-[10px] text-gray-500">按 VOL.19 §12.1 原文照录完整生命周期时序图 mermaid 源码；上方列表是同一时序的消息摘录。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §12.1 时序图逐行照录（省略参与者声明），不是战斗运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-amber-500/40 space-y-2 lg:col-span-2" data-vol19-formula-matrix>
            <div class="font-bold text-amber-200">§15.1 八大核心战斗/结算子系统公式速查表 &amp; §15.2 验收标准（原文展示）</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§15.1 八大核心战斗/结算子系统公式速查表 &amp; §15.2 验收标准（原文展示）">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">子系统模块</th>
                    <th class="py-1 pr-2" scope="col">触发条件 / 阶段阈值</th>
                    <th class="py-1 pr-2" scope="col">核心数学公式与数值常量</th>
                    <th class="py-1 pr-2" scope="col">护栏与边界约束</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">1. 六形态弱点加价</td>
                    <td class="py-1 pr-2">开局随机 / 行动前 35%（HP &lt;50% 时 60%）/ 单回合受创 &gt;10% MaxHP</td>
                    <td class="py-1 pr-2">• 本系抗性：0.2x（幽暗形态暗属性吸收）；• 克制弱点加价：火/水/风雷/地形态为 2.5x，幽暗形态圣属性为 3.0x（反转治疗 +50%）</td>
                    <td class="py-1 pr-2">每次随机变相必定排除当前形态（从其余 5 个形态中 1/5 等概率抽取）</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">2. 往昔 Boss 亡魂召徕</td>
                    <td class="py-1 pr-2">施放《冥门大开》/《因果回响》且 GameState.has_defeated_boss(id) == true</td>
                    <td class="py-1 pr-2">• 继承血量：HP_echo = ⌊HP_orig × 0.40⌋；• 冷却：3 ~ 4 回合</td>
                    <td class="py-1 pr-2">同场最多同时存在 1 尊往昔 Boss 亡魂；受 BODY_SIZE_LIMITS 网格容量限制</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">3. HP &lt; 50% 狂骨/死印觉醒</td>
                    <td class="py-1 pr-2">CurrentHP ≤ 0.50 × MaxHP（首次跌破）</td>
                    <td class="py-1 pr-2">• 物攻/物防/魔攻/魔防 ×1.35，速度 ×1.25；• 变相冷却降为 0 回合，解锁二连咏唱</td>
                    <td class="py-1 pr-2">不可逆单向阶段跃迁，回血超过 50% 不退回阶段 1</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">4. HP &lt; 20% 绝境超载</td>
                    <td class="py-1 pr-2">CurrentHP &lt; 0.20 × MaxHP（首次跌破）</td>
                    <td class="py-1 pr-2">• 物攻/物防/魔攻/魔防 ×5.00（500%）；• 速度平滑限制为 ×2.00</td>
                    <td class="py-1 pr-2">同步触发【禁忌分身秘术】与【战中三向剧情抉择弹窗】</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">5. 体型制约分身与伤害隔离</td>
                    <td class="py-1 pr-2">进入 HP &lt; 20% 阶段或主动施放分身技</td>
                    <td class="py-1 pr-2">MaxClones = BODY_SIZE_LIMITS[size] - 1；（small: 9 / medium: 5 / large: 3 / giant: 2 / boss: 1）</td>
                    <td class="py-1 pr-2">绝对单向伤害隔离：命中分身时本体 ΔHP ≡ 0</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">6. 亡语临界殉爆</td>
                    <td class="py-1 pr-2">本体 HP ≤ 0 且非选项 1（和解）收尾</td>
                    <td class="py-1 pr-2">Dmg_explode = ⌊0.40 × Hero.MaxHP⌋ + ⌊1.20 × Boss.MATK⌋；• 挂有 protect/shell 时乘以 0.60；选选项 3（封印）时伤害减半</td>
                    <td class="py-1 pr-2">波及所有在场存活队员；若全员因此归零则触发 party_wiped_out 判负</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">7. 战中三向抉择奖励倾斜</td>
                    <td class="py-1 pr-2">HP &lt; 20% 抉择分支结算</td>
                    <td class="py-1 pr-2">• 选项 1（和解）：40 SPP / 80 AP / 12,000 EXP / 5,000 G；• 选项 2（死战）：20 SPP / 160 AP / 30,000 EXP / 15,000 G；• 选项 3（封印）：30 SPP / 120 AP / 20,000 EXP / 8,000 G</td>
                    <td class="py-1 pr-2">后备未出战队员固定获得出战队员 50% 的 AP 共享</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">8. 动态随机五匙洗牌</td>
                    <td class="py-1 pr-2">战利品生成阶段 (generate_boss_rewards)</td>
                    <td class="py-1 pr-2">• 真钥匙槽位：active_true_key_index = randi() % 5（1 真 4 假）；• 真钥匙开启宝库：额外奖励 +50 SPP / +100 全队 AP / +20,000 G 及传世神装；• 假钥匙防爆陷阱：全员存活者扣除 35% MaxHP + 附加 3 回合 poison + 刷出 2 具黑铁骷髅伏兵</td>
                    <td class="py-1 pr-2">严禁写死固定槽位编号；必须通过线索词缀（“双蛇衔尾骨纹 / 冰凉彻骨”）或鉴定道具辨真</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="font-bold text-amber-200 text-[11px]">§15.2 验收标准（Acceptance Criteria）</div>
            <ul class="space-y-1 text-[11px] text-gray-300">
              <li>SKR-AC-01（分身伤害绝对隔离验证）：在 boss 体型（1 本体 + 1 分身）或 small 体型（1 本体 + 9 分身）下，对任意分身造成 99,999 溢出伤害，分身消散而主分身（本体）的 hp 与属性面板变化量必须严格为 0。</li>
              <li>SKR-AC-02（随机变相无原地踏步验证）：连续调用 roll_random_form() 100 次，每次返回的新形态 next_form 均不得等于调用前的 current_form，且形态切换后立即刷新 FORM_ELEMENT_TAX 弱点加价表（2.5x / 3.0x）。</li>
              <li>SKR-AC-03（往昔 Boss 亡魂未击败防剧透门禁）：当 GameState.has_defeated_boss(past_boss_id) 为 false 时，summon_past_boss_echo(past_boss_id) 必须返回 null，绝不在战斗中提前召唤玩家尚未在主线交手过的 Boss。</li>
              <li>SKR-AC-04（亡语自爆全灭与护盾减伤判定）：在选项 2（死战）路线击杀 Boss 触发 execute_death_throes_explosion 时，挂有 protect 或 shell 的角色承伤精确乘以 0.6；若自爆后我方存活人数为 0，必须发出 party_wiped_out 信号而非判定胜利。</li>
              <li>SKR-AC-05（五匙随机洗牌与陷阱触发验证）：多次生成战利品时，is_genuine == true 的钥匙在 0..4 槽位间均匀随机分布且每次恰有 1 把为真；使用假钥匙开锁时必定扣除存活队员 35% MaxHP、挂载 3 回合中毒并触发伏兵。</li>
            </ul>
            <div class="text-gray-400 italic">门户对照短指针（非本卷重复正文）：官网 #drain-reaper-studio 右栏对亡语公式与三向奖励的展示对照，写在《18_MULTI_PHASE_BOSS_SKILLS.md》§9（DRS-PORTAL-01–02）。那是单人承伤与奖励数字预览，不是战役运行时，也不能写成 SKR-AC 已通过。§9.2「自爆伤害削减 60%」与 §15.1「伤害减半」仍并存，本批不裁定。本工坊不是 VOL.03 天平裁决。六形态、分身、五匙不在该工坊。</div>
            <div class="text-gray-400 italic" data-vol19-closing-original>本文档由策划与系统工程组联合归档，技术细节修改须经主程与主策会签。</div>
            <div class="font-bold text-amber-200 text-[11px]">§14 实施规划与落地路线（Roadmap）</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§14 实施规划与落地路线（Roadmap）">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">阶段</th>
                    <th class="py-1 pr-2" scope="col">周期目标</th>
                    <th class="py-1 pr-2" scope="col">交付物与检验标准</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第一阶段</td>
                    <td class="py-1 pr-2">全随机六形态数据契约与商店魔法库</td>
                    <td class="py-1 pr-2">• 完成 BossFormController 动态随机抽取与 6 套形态配置；• 接入全系商店黑/白魔法映射及动态弱点加价公式（2.5x 承伤）；• 验证战斗内随机变相触发与抗性实时更新。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第二阶段</td>
                    <td class="py-1 pr-2">双重 HP 阈值暴走逻辑 (50% / 20%)</td>
                    <td class="py-1 pr-2">• 实现 HP &lt; 50% 觉醒数值增幅与随机变相概率提升；• 实现 HP &lt; 20% 时 5 倍属性乘算与 UI 濒死特效。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第三阶段</td>
                    <td class="py-1 pr-2">体型容积约束与分身绝对伤害隔离</td>
                    <td class="py-1 pr-2">• 接入 BODY_SIZE_VISUAL_LIMITS 计算小型 (9)、中型 (5)、大型 (3)、巨大 (2)、Boss (1) 分身上限；• 单元测试验证：攻击分身本体 HP 严格为 0 变化；分身死亡后移出目标队列。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第四阶段</td>
                    <td class="py-1 pr-2">战斗内 3 剧情抉择与自爆分支网关</td>
                    <td class="py-1 pr-2">• 实现战斗时钟安全暂停与 3 选项弹窗；• 接入【是（免自爆）/ 否（迎战自爆）/ 封印（自爆减半）】逻辑；• 验证死亡时主角全存活成员全员承伤及同归于尽判定。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第五阶段</td>
                    <td class="py-1 pr-2">动态随机五匙洗牌与解谜落地</td>
                    <td class="py-1 pr-2">• 接入 FiveKeysMysteryResolver 的 randi() % 5 动态真钥匙抽取与 4 假洗牌逻辑；• 编写假钥匙锁孔防爆陷阱与真钥匙幽冥宝库二次大爆发结算。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第六阶段</td>
                    <td class="py-1 pr-2">养成资源管道：SPP 与 AP (JP) 结算接入</td>
                    <td class="py-1 pr-2">• 接入剧情抉择分支的 SPP（+20~40）与 AP（+80~160）阶梯化发放；• 接入宝库二次点数大爆发（SPP +50、全队 AP +100）及后备队伍 50% AP 共享。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">第七阶段</td>
                    <td class="py-1 pr-2">全链路回归验收测试</td>
                    <td class="py-1 pr-2">• 与不死系反转（Cure 扣血）、耐火斗篷、170+ 多形态车轮战系统进行全套联调回归；• 产出完整验证日志与用例。</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §15.1 / §15.2 / §14 原文展示；验收条目只是清单，不代表已通过验收。§15.1 第 6 行“封印时伤害减半”与 §9.2“自爆伤害削减 60%”仍并存，本卡不裁定。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-sky-500/40 space-y-2 lg:col-span-2" data-vol19-gdscript-drafts-original>
            <div class="font-bold text-sky-300">十三、GDScript 数据契约与核心系统草案（原文照录）</div>
            <div class="text-gray-300 text-[11px]">以下代码遵循项目现有 QFramework、companion 脚本架构及中文注释规范。</div>
            <div class="font-bold text-sky-200 text-[11px]">13.1 六大形态数据定义与随机流转调度器 (<code>boss_form_controller.gd</code>)</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：13.1 六大形态数据定义与随机流转调度器 (boss_form_controller.gd)">class_name BossFormController
extends Node
## 管理骷髅与死神的形态属性流变、随机切换与克制加价计算

enum FormType {
	NEUTRAL_DEFAULT = 0, # 默认平衡形态
	PYRE_FIRE = 1,       # 火之形态
	ABYSSAL_WATER = 2,   # 水之形态
	STORM_WIND = 3,      # 风雷形态
	GEODE_EARTH = 4,     # 大地形态
	EREBUS_DARK = 5      # 幽暗形态
}

var current_form: FormType = FormType.NEUTRAL_DEFAULT
var boss_actor: Node = null

# 元素抗性与弱点加价表配置
const FORM_ELEMENT_TAX := {
	FormType.NEUTRAL_DEFAULT: {"fire": 1.0, "water": 1.0, "thunder": 1.0, "earth": 1.0, "dark": 1.0, "holy": 1.0},
	FormType.PYRE_FIRE:       {"fire": 0.2, "water": 2.5, "thunder": 1.0, "earth": 1.0, "dark": 1.0, "holy": 1.0},
	FormType.ABYSSAL_WATER:   {"fire": 1.0, "water": 0.2, "thunder": 2.5, "earth": 1.0, "dark": 1.0, "holy": 1.0},
	FormType.STORM_WIND:      {"fire": 1.0, "water": 1.0, "thunder": 0.2, "earth": 2.5, "dark": 1.0, "holy": 1.0},
	FormType.GEODE_EARTH:     {"fire": 2.5, "water": 1.0, "thunder": 1.0, "earth": 0.2, "dark": 1.0, "holy": 1.0},
	FormType.EREBUS_DARK:     {"fire": 1.0, "water": 1.0, "thunder": 1.0, "earth": 1.0, "dark": -1.0, "holy": 3.0} # -1.0 表示吸收
}


# 方法：roll_random_form，在战斗环境中完全随机抽取切换下一个形态
func roll_random_form() -&gt; FormType:
	var candidate_pool: Array[FormType] = []
	for form_val in FormType.values():
		if form_val != current_form:
			candidate_pool.append(form_val)
			
	# 从排除当前形态的候选池中随机抽取
	var next_form: FormType = candidate_pool[randi() % candidate_pool.size()]
	apply_form(next_form)
	return next_form


# 方法：apply_form，应用形态变化与属性抗性刷新
func apply_form(new_form: FormType) -&gt; void:
	current_form = new_form
	var tax_table: Dictionary = FORM_ELEMENT_TAX.get(current_form, {})
	
	if boss_actor != null:
		boss_actor.set_element_multipliers(tax_table)
		boss_actor.play_form_shift_vfx(current_form)</pre>
            <div class="font-bold text-sky-200 text-[11px]">13.2 召唤与分身调度器 (<code>boss_summon_and_clone_manager.gd</code>)</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：13.2 召唤与分身调度器 (boss_summon_and_clone_manager.gd)">class_name BossSummonAndCloneManager
extends Node
## 管理从者召唤、全图鉴魔物、往昔 Boss 亡魂及分身体型容积与伤害隔离

# 引用战斗场景体型容量配置
const BODY_SIZE_LIMITS := {
	"tiny": 10,
	"small": 10,
	"medium": 6,
	"large": 4,
	"giant": 3,
	"boss": 2,
}

var active_clones: Array[Node] = []
var active_summons: Array[Node] = []
var original_boss: Node = null


# 方法：can_summon_enemy，检查当前战区网格是否有足够空位容纳新单位
func can_summon_enemy(body_size: String) -&gt; bool:
	var max_capacity: int = int(BODY_SIZE_LIMITS.get(body_size, 2))
	var current_count: int = 1 + active_clones.size() + active_summons.size()
	return current_count &lt; max_capacity


# 方法：summon_past_boss_echo，召唤往昔已被击败的 Boss 亡魂
func summon_past_boss_echo(past_boss_id: String) -&gt; Node:
	if not GameState.has_defeated_boss(past_boss_id):
		return null
	if not can_summon_enemy("large"):
		return null
		
	var echo_instance := preload("res://gdscripts/scene/battle/echo_boss_actor.gd").new()
	echo_instance.init_as_echo(past_boss_id, 0.4) # 40% 血量继承
	active_summons.append(echo_instance)
	return echo_instance


# 方法：on_actor_damaged，核心伤害隔离网关：确保打到分身绝对不扣除本体 HP
func on_actor_damaged(target_actor: Node, raw_damage: int, damage_type: String) -&gt; void:
	if target_actor == original_boss:
		# 真实命中本体，扣除 Boss 主生命值
		_apply_damage_to_original(target_actor, raw_damage, damage_type)
	elif target_actor in active_clones:
		# 命中的是分身：仅削减该分身属性与血量，绝对隔离本体
		_apply_damage_to_clone_only(target_actor, raw_damage, damage_type)
	else:
		# 命中的是普通召唤物或往昔 Boss 幻影
		target_actor.take_damage(raw_damage)


func _apply_damage_to_clone_only(clone_actor: Node, damage: int, _damage_type: String) -&gt; void:
	clone_actor.hp = maxi(clone_actor.hp - damage, 0)
	clone_actor.show_damage_number(damage, "CLONE_HIT")
	if clone_actor.hp &lt;= 0:
		active_clones.erase(clone_actor)
		clone_actor.play_dissolve_and_free()


func _apply_damage_to_original(boss_actor: Node, damage: int, damage_type: String) -&gt; void:
	boss_actor.hp = maxi(boss_actor.hp - damage, 0)
	boss_actor.show_damage_number(damage, "CRITICAL_BOSS_HIT")</pre>
            <div class="font-bold text-sky-200 text-[11px]">13.3 临界亡语自爆控制器 (<code>boss_death_detonation.gd</code>)</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：13.3 临界亡语自爆控制器 (boss_death_detonation.gd)">class_name BossDeathDetonation
extends Node
## 处理 Boss 死亡时的临界全屏殉爆机制，波及全员存活主角

signal party_wiped_out
signal survived_explosion


# 方法：execute_death_throes_explosion，Boss 死亡瞬间触发
func execute_death_throes_explosion(boss_actor: Node, party_members: Array[Node], is_pacified: bool) -&gt; void:
	if is_pacified:
		# 若通过剧情抉择达成和解，和平消散，不触发自爆
		return
		
	# 播放全屏核爆/灵魂碎裂特写动画与音效
	boss_actor.play_death_detonation_fx()
	
	var base_atk: int = int(boss_actor.stats.get("magic_attack", 200))
	var has_survivor: bool = false
	
	for hero in party_members:
		if hero.is_alive():
			# 只要活着的主角，全员强制承受巨额爆炸伤害
			var max_hp: int = int(hero.stats.get("max_hp", 1000))
			var explode_dmg: int = int(max_hp * 0.4) + int(base_atk * 1.2)
			
			# 考虑护盾/魔抗减免
			if hero.has_status("protect") or hero.has_status("shell"):
				explode_dmg = int(explode_dmg * 0.6)
				
			hero.apply_damage_direct(explode_dmg)
			hero.show_damage_number(explode_dmg, "DEATH_EXPLOSION")
			
			if hero.is_alive():
				has_survivor = true
				
	if not has_survivor:
		party_wiped_out.emit()
	else:
		survived_explosion.emit()</pre>
            <div class="font-bold text-sky-200 text-[11px]">13.4 动态随机「五匙洗牌」解谜处理器 (<code>five_keys_mystery_resolver.gd</code>)</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：13.4 动态随机「五匙洗牌」解谜处理器 (five_keys_mystery_resolver.gd)">class_name FiveKeysMysteryResolver
extends Node
## 调度骷髅与死神的战利品结算、点数结算与完全随机五匙洗牌算法

# 钥匙生成模板库
const KEY_NAME_TEMPLATES := [
	"古朴骨纹钥匙",
	"幽冥雕纹钥匙",
	"深渊青铜钥匙",
	"黑铁锁魂钥匙",
	"原质冥玉钥匙"
]

# 运行时保存本局动态随机指定的真钥匙索引 (0 ~ 4)
var active_true_key_index: int = -1


# 方法：generate_boss_rewards，生成带随机洗牌钥匙的战利品
func generate_boss_rewards(boss_id: String, choice_option: int) -&gt; Dictionary:
	var spp: int = 20
	var ap: int = 160
	var exp_val: int = 30000
	var gold: int = 15000
	
	match choice_option:
		1: # 【是】和解
			spp = 40
			ap = 80
			exp_val = 12000
			gold = 5000
		2: # 【否】死战
			spp = 20
			ap = 160
			exp_val = 30000
			gold = 15000
		3: # 【第三解】封印
			spp = 30
			ap = 120
			exp_val = 20000
			gold = 8000
			
	# 🎲 完全随机抽取 1 个槽位作为真钥匙 (0 ~ 4)
	active_true_key_index = randi() % 5
	
	var generated_keys: Array[Dictionary] = []
	for i in range(5):
		var is_true: bool = (i == active_true_key_index)
		var key_dict := {
			"key_slot": i,
			"key_id": "abyss_ancient_key_%d" % i,
			"display_name": KEY_NAME_TEMPLATES[i],
			"is_genuine": is_true,
			"hint_text": "入手冰凉彻骨，正面刻有双蛇衔尾骨纹。" if is_true else _get_random_fake_hint()
		}
		generated_keys.append(key_dict)
		
	return {
		"spp": spp,
		"ap": ap,
		"exp": exp_val,
		"gold": gold,
		"story_items": ["stone_of_transmigration"],
		"materials": [
			{"id": "nether_bone_dust", "count": 4},
			{"id": "reaper_soul_fragment", "count": 1},
			{"id": "abyssal_mithril_thread", "count": 5},
			{"id": "void_crystal", "count": 1}
		],
		"keys": generated_keys
	}


func _get_random_fake_hint() -&gt; String:
	var fake_hints: Array[String] = [
		"手感过分轻浮，接缝隐约有铅斑与硫磺味。",
		"通体干涸血渍，齿痕参差不齐，掌心发烫。",
		"看似平凡的铁锈内侧，雕刻着自爆聚能符文。",
		"通体幽蓝半透明如虚无鬼火，没有实体重量。"
	]
	return fake_hints[randi() % fake_hints.size()]


# 方法：try_unlock_vault_gate，尝试开启深渊宝库大门 (校验是否为本局 roll 出的真钥匙)
func try_unlock_vault_gate(selected_key_slot: int, party_members: Array[Node]) -&gt; Dictionary:
	var result := {}
	
	if selected_key_slot == active_true_key_index:
		# 匹配到当前随机真钥匙，成功打开主宝库
		result["success"] = true
		result["message"] = "双蛇古纹契合！幽冥宝库大门轰然开启！"
		result["rewards"] = ["reaper_transmigration_robe", "holy_judge_greatsword"]
		# 二次点数大爆发奖励
		result["bonus_spp"] = 50
		result["bonus_team_ap"] = 100
		result["bonus_gold"] = 20000
	else:
		# 使用假钥匙，触发锁孔防爆陷阱
		result["success"] = false
		result["message"] = "锁孔卡死！毒雾与机关爆发，钥匙化为碎片！"
		
		# 扣除全员存活队员 35% HP 并附加猛毒
		for hero in party_members:
			if hero.is_alive():
				var dmg: int = int(hero.stats.get("max_hp", 1000) * 0.35)
				hero.apply_damage_direct(dmg)
				hero.apply_status_effect("poison", 3)
				
		result["spawn_ambush"] = true # 触发 2 具黑铁骷髅伏兵
		
	return result</pre>
            <div class="text-[10px] text-gray-500">按 VOL.19 §十三 原文照录（含 13.1～13.4 四段 GDScript 草案代码块）；这是设计草案，不是引擎运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-500/40 space-y-2 lg:col-span-2" data-vol19-dual-identity>
            <div class="font-bold text-slate-200">§2 双重身份设计：NPC 探索与 Boss 战役（原文展示）</div>
            <div class="text-gray-300 text-[11px]">骷髅与死神在游戏内具备完整的生命周期与身份转换逻辑：</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：骷髅与死神在游戏内具备完整的生命周期与身份转换逻辑：">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-slate-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">维度</th>
                    <th class="py-1 pr-2" scope="col">骷髅 (Skeleton / 亡骨战灵 / 骸骨统帅)</th>
                    <th class="py-1 pr-2" scope="col">死神 (Reaper / 幽冥死神 / 冥界引渡者)</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">基础定位</td>
                    <td class="py-1 pr-2">远古战场的不灭残躯，执掌武器秘法与骨魂誓约</td>
                    <td class="py-1 pr-2">深渊与现世边界的引渡使者，裁决生死与灵魂流向</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">常态 NPC 形态</td>
                    <td class="py-1 pr-2">遗迹驻守者 / 骸骨锻造师 / 游荡旅人；• 出没于迷雾森林、古代龙栖岭地下古墓、沙月黑街密道。• 为玩家提供亡灵语翻译、古代骨装强化、指引隐藏密室。</td>
                    <td class="py-1 pr-2">冥河引渡人 / 命轨占卜师 / 契约仲裁者；• 出没于烬堡废墟尽头、织造城深层冷库边缘、虚无裂隙入口。• 向玩家揭示灵魂碎片流向、兑换高阶禁忌遗物、警告命运分歧。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">Boss 战役触发场景</td>
                    <td class="py-1 pr-2">主线第 7/10 章关底、或第 14 章机密工坊守卫；• 当主角拒绝交出先祖古骨、或强行开启封印门扉时，骷髅卸下伪装，唤醒千骨武装进入 Boss 连战。</td>
                    <td class="py-1 pr-2">第 11 章火矶城深处熔岩暗室、或第 20 章暗之纪元末期终焉试炼；• 当主角直面命定死亡、或试图干涉因果线时，死神降临展开裁决 Boss 战。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">战后身份演化</td>
                    <td class="py-1 pr-2">战斗抉择影响：可恢复为友善 NPC 并驻留营地，或彻底碎裂遗留专属传世魂骨。</td>
                    <td class="py-1 pr-2">战斗抉择影响：可成为主线关键引路人、或被放逐至虚无裂隙等待最终合流。</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §2 原文展示；战后身份演化取决于战斗抉择，抉择条文见 §9 卡。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-purple-500/40 space-y-2 lg:col-span-2" data-vol19-hexa-forms>
            <div class="font-bold text-purple-200">§3.1 默认形态与 5 大元素特化形态定义（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px]">
              <div class="text-gray-300"><span class="text-amber-200 font-mono">形态 0</span> 默认形态（平衡均质态 / Neutral Balance）：全属性按标准数值平均分配；全元素抗性均为基准 1.0 倍。</div>
              <div class="text-gray-300"><span class="text-rose-300 font-mono">形态 1</span> 火之形态 (Pyre Form - 烈焰焚尽)：火抗承伤倍率降至 0.2，物攻与火魔攻提升 40%；水属性承伤加价至 2.5 倍。外观：烈焰骸骨 / 狱火镰刃。</div>
              <div class="text-gray-300"><span class="text-sky-300 font-mono">形态 2</span> 水之形态 (Abyssal Form - 冥水激荡)：水抗承伤倍率降至 0.2，魔防与生命缓回提升 35%；雷/风承伤加价至 2.5 倍。外观：冥水幽骨 / 霜渊死神。</div>
              <div class="text-gray-300"><span class="text-emerald-300 font-mono">形态 3</span> 风雷形态 (Storm Form - 疾风奔雷)：敏捷、闪避与 ATB 流速提升 60%，雷风抗降至 0.2；大地/重力承伤加价至 2.5 倍。外观：迅疾疾风 / 雷霆骨刃。</div>
              <div class="text-gray-300"><span class="text-amber-300 font-mono">形态 4</span> 大地形态 (Geode Form - 磐石重铠)：物防与地抗提高 80%，免疫击退与破甲；火与熔解类承伤加价至 2.5 倍。外观：坚岩骨盾 / 重力死神。</div>
              <div class="text-gray-300"><span class="text-violet-300 font-mono">形态 5</span> 幽暗形态 (Erebus Form - 极恶暗影)：暗属性伤害完全吸收并转化为自身 HP，吸血与暴击率提升 50%；圣属性承伤加价至 3.0 倍，不死系治疗反转伤害提高 50%。外观：暗影骨刺 / 虚无死神。</div>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §3.1 原文展示；下方 §3.2 / §3.3 推演台仍用加价属性与倍率按钮，二者对照不互相改写。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-fuchsia-500/40 space-y-2 lg:col-span-2" data-vol19-random-shift>
            <div class="font-bold text-fuchsia-200">§3.2 战斗内全随机变相机制与 §3.3 克制惩罚机制（原文展示）</div>
            <div class="text-gray-300 text-[11px]">为了避免固定脚本循环导致的“套路化背板打法”，Boss 的形态切换引入动态随机抽取机制：</div>
            <div class="text-gray-300 text-[11px]">1. 随机变相触发契机（Triggers）：</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-fuchsia-200 font-bold">开局随机</span>：战斗开始瞬间，Boss 在 6 大形态中完全随机 roll 出初始登场形态（默认为平衡态权重略高，但各特化态均可首发）；</div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-fuchsia-200 font-bold">回合流转随机</span>：Boss 每次行动开始时，有 35% 基础概率触发变相指令；若处于 HP &lt; 50% 觉醒阶段，该概率提升至 60%；</div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-fuchsia-200 font-bold">受击应激随机</span>：若在单回合内承受超过最大生命值 10% 的高额伤害，必定在回合末尾随机 roll 入下一个形态。</div>
            </div>
            <div class="text-gray-300 text-[11px]">2. 随机抽取规则（Random Roll Logic）：</div>
            <div class="text-gray-300 text-[11px]">• 每次切换从排除当前正在生效形态的其余 5 个候选形态中完全等概率随机选取（或加入反向克制权重的伪随机算法）；</div>
            <div class="text-gray-300 text-[11px]">• 每次随机成功后，战场画面立即播放原质重组粒子动画，顶层 UI 状态栏实时更新当前元素图标；</div>
            <div class="text-gray-300 text-[11px]">• 玩家必须眼明手快，实时观察 Boss 变相结果，迅速切出克制属性打出“弱点加价 2.5x”的巨额伤害。</div>
            <div class="font-bold text-fuchsia-200 text-[11px]">§3.3 克制惩罚机制（“弱点加价”公式）</div>
            <div class="text-gray-300 text-[11px]">当骷髅或死神随机切换到某一特化形态时，必须承担对应的法则代价（即“加价机制”）：</div>
            <div class="font-mono text-fuchsia-100 text-[11px]">FinalDamage = BaseDamage × FormResistanceMultiplier × WeaknessPenaltySurcharge</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：当骷髅或死神随机切换到某一特化形态时，必须承担对应的法则代价（即“加价机制”）：">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-fuchsia-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">当前随机形态</th>
                    <th class="py-1 pr-2" scope="col">增益属性与强化方向</th>
                    <th class="py-1 pr-2" scope="col">提升幅度</th>
                    <th class="py-1 pr-2" scope="col">对应受罚（加价）属性</th>
                    <th class="py-1 pr-2" scope="col">加价受伤倍率</th>
                    <th class="py-1" scope="col">战术克制弱点提示</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">0. 默认形态</td><td class="py-1 pr-2">各属性绝对平均分布</td><td class="py-1 pr-2">基准 100%</td><td class="py-1 pr-2">无加价（平衡）</td><td class="py-1 pr-2">1.0x</td><td class="py-1">无明显弱点，稳扎稳打</td></tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">1. 火形态</td><td class="py-1 pr-2">火防、火伤、单体近战物理攻击</td><td class="py-1 pr-2">+40% 攻 / 80% 火抗</td><td class="py-1 pr-2">水属性 (Water)</td><td class="py-1 pr-2">2.5x</td><td class="py-1">切换水系魔法/珊瑚剑实施爆发打击</td></tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2. 水形态</td><td class="py-1 pr-2">水防、魔防、每回合再生愈合</td><td class="py-1 pr-2">+35% 魔防 / 80% 水抗</td><td class="py-1 pr-2">雷/风属性 (Thunder)</td><td class="py-1 pr-2">2.5x</td><td class="py-1">切换雷电系技能集火打断愈合</td></tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">3. 风雷形态</td><td class="py-1 pr-2">速度、ATB流速、多段连击率</td><td class="py-1 pr-2">+60% 速度 / 80% 风雷抗</td><td class="py-1 pr-2">地属性 (Earth)</td><td class="py-1 pr-2">2.5x</td><td class="py-1">使用落石/地震/重力系法术破其高速</td></tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">4. 大地形态</td><td class="py-1 pr-2">物防、坚韧度、护甲反震</td><td class="py-1 pr-2">+80% 物防 / 80% 地抗</td><td class="py-1 pr-2">火属性 (Fire)</td><td class="py-1 pr-2">2.5x</td><td class="py-1">切换高温熔火/烈焰焚身融化重甲</td></tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">5. 幽暗形态</td><td class="py-1 pr-2">暗吸、吸血特技、暴击率与诅咒</td><td class="py-1 pr-2">暗吸收 / +50% 暴击</td><td class="py-1 pr-2">圣属性 (Holy) / 治愈</td><td class="py-1 pr-2">3.0x</td><td class="py-1">圣水、圣光魔法及反转治疗精准爆破</td></tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §3.2 / §3.3 原文展示；只列出变相触发契机、抽取规则与弱点加价表，不执行随机抽取，也不播放粒子动画。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-purple-500/40 space-y-2 lg:col-span-2" data-vol19-hexa-form-original>
            <div class="font-bold text-purple-200">VOL.19 §三 六大形态随机流变系统（原文照录）</div>
            <div class="text-gray-300">骷髅与死神均掌握古老的原质塑形秘术，在战斗中拥有 6 大形态（1 个初始默认平衡形态 + 5 个元素/战术特化形态）。</div>
            <div class="font-bold text-cyan-100 text-[11px]">3.1 默认形态与 5 大元素特化形态定义</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：3.1 默认形态与 5 大元素特化形态定义">flowchart TD
    Default["【形态 0：默认形态（均质平衡态）】&lt;br/&gt;全属性均等 · 无明显短板亦无额外属性偏向"] 
    Default &lt;--&gt; Form1["【形态 1：火之形态 (Pyre Form)】&lt;br/&gt;烈焰骸骨 / 狱火镰刃"]
    Default &lt;--&gt; Form2["【形态 2：水之形态 (Abyssal Form)】&lt;br/&gt;冥水幽骨 / 霜渊死神"]
    Default &lt;--&gt; Form3["【形态 3：风雷形态 (Storm Form)】&lt;br/&gt;迅疾疾风 / 雷霆骨刃"]
    Default &lt;--&gt; Form4["【形态 4：大地形态 (Geode Form)】&lt;br/&gt;坚岩骨盾 / 重力死神"]
    Default &lt;--&gt; Form5["【形态 5：幽暗形态 (Erebus Form)】&lt;br/&gt;暗影骨刺 / 虚无死神"]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>形态 0：默认形态（平衡均质态 / Neutral Balance）</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特点：全属性（物攻、物防、魔攻、魔防、速度、精神）按标准数值模型平均分配，无特别极端的偏向；</li>
                <li>抗性：全元素抗性均为基准 1.0 倍（受到火、水、风、地、暗、圣等属性伤害均不放大亦不缩减）。</li>
              </ul>
              <li>形态 1：火之形态 (Pyre Form - 烈焰焚尽)</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特化提升：火属性防御大幅提升（火抗承受倍率降低至 0.2，物攻与火魔攻提升 40%）；</li>
                <li>代价加价：水属性受到克制惩罚——水属性伤害承受倍率“加价”至 2.5 倍！</li>
              </ul>
              <li>形态 2：水之形态 (Abyssal Form - 冥水激荡)</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特化提升：水/冰属性防御提升（水抗承受倍率降至 0.2，魔防与生命缓回能力提升 35%）；</li>
                <li>代价加价：雷/风属性弱点加价——雷风系伤害承受倍率“加价”至 2.5 倍！</li>
              </ul>
              <li>形态 3：风雷形态 (Storm Form - 疾风奔雷)</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特化提升：敏捷、闪避率与行动条（ATB）流速提升 60%，雷风属性抗性降至 0.2；</li>
                <li>代价加价：大地/重力属性弱点加价——地属性物理与魔法伤害承受倍率“加价”至 2.5 倍！</li>
              </ul>
              <li>形态 4：大地形态 (Geode Form - 磐石重铠)</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特化提升：物理防御（PDEF）与地属性抗性大幅提高 80%，免疫击退与破甲；</li>
                <li>代价加价：烈火与侵蚀弱点加价——火属性与熔解类伤害承受倍率“加价”至 2.5 倍！</li>
              </ul>
              <li>形态 5：幽暗形态 (Erebus Form - 极恶暗影)</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>特化提升：暗属性伤害完全吸收并转化为自身 HP，吸血特技效果与暴击率提升 50%；</li>
                <li>代价加价：圣属性（Holy）与净化治疗弱点超级加价——圣属性攻击承伤“加价”至 3.0 倍，且不死系治疗反转伤害（Cure/Life）结算提高 50%！</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">3.2 战斗内全随机变相机制与属性流转算法</div>
            <div class="text-gray-300">为了避免固定脚本循环导致的“套路化背板打法”，Boss 的形态切换引入动态随机抽取机制：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：为了避免固定脚本循环导致的“套路化背板打法”，Boss 的形态切换引入动态随机抽取机制：">flowchart LR
    TriggerCheck{变相触发契机} --&gt;|开战初始/行动轮次/受击阈值| RollPhase[🎲 随机形态抽取器: roll_random_form]
    RollPhase --&gt; ExcludeCurrent[从 6 大形态候选池中排除当前形态]
    ExcludeCurrent --&gt; PickRandom[等概率均匀随机抽取新形态 (1/5)]
    PickRandom --&gt; ApplyShift[更新立绘滤镜/粒子特效/属性增益]
    ApplyShift --&gt; RefreshTax[即刻刷新对应属性防御与弱点加价]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>随机变相触发契机（Triggers）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>开局随机：战斗开始瞬间，Boss 在 6 大形态中完全随机 roll 出初始登场形态（默认为平衡态权重略高，但各特化态均可首发）；</li>
                <li>回合流转随机：Boss 每次行动开始时，有 35% 基础概率触发变相指令；若处于 HP &lt; 50% 觉醒阶段，该概率提升至 60%；</li>
                <li>受击应激随机：若在单回合内承受超过最大生命值 10% 的高额伤害，必定在回合末尾随机 roll 入下一个形态。</li>
              </ul>
              <li>随机抽取规则（Random Roll Logic）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>每次切换从排除当前正在生效形态的其余 5 个候选形态中完全等概率随机选取（或加入反向克制权重的伪随机算法）；</li>
                <li>每次随机成功后，战场画面立即播放原质重组粒子动画，顶层 UI 状态栏实时更新当前元素图标；</li>
                <li>玩家必须眼明手快，实时观察 Boss 变相结果，迅速切出克制属性打出“弱点加价 2.5x”的巨额伤害。</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">3.3 克制惩罚机制（“弱点加价”公式）</div>
            <div class="text-gray-300">当骷髅或死神随机切换到某一特化形态时，必须承担对应的法则代价（即“加价机制”）：</div>
            <div class="font-mono text-amber-100">FinalDamage = BaseDamage × FormResistanceMultiplier × WeaknessPenaltySurcharge</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：当骷髅或死神随机切换到某一特化形态时，必须承担对应的法则代价（即“加价机制”）： (10)"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">当前随机形态</th><th class="py-1 pr-2" scope="col">增益属性与强化方向</th><th class="py-1 pr-2" scope="col">提升幅度</th><th class="py-1 pr-2" scope="col">对应受罚（加价）属性</th><th class="py-1 pr-2" scope="col">加价受伤倍率</th><th class="py-1 pr-2" scope="col">战术克制弱点提示</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">0. 默认形态</td><td class="py-1 pr-2">各属性绝对平均分布</td><td class="py-1 pr-2">基准 100%</td><td class="py-1 pr-2">无加价（平衡）</td><td class="py-1 pr-2">1.0x</td><td class="py-1 pr-2">无明显弱点，稳扎稳打</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">1. 火形态</td><td class="py-1 pr-2">火防、火伤、单体近战物理攻击</td><td class="py-1 pr-2">+40% 攻 / 80% 火抗</td><td class="py-1 pr-2">水属性 (Water)</td><td class="py-1 pr-2">2.5x</td><td class="py-1 pr-2">切换水系魔法/珊瑚剑实施爆发打击</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2. 水形态</td><td class="py-1 pr-2">水防、魔防、每回合再生愈合</td><td class="py-1 pr-2">+35% 魔防 / 80% 水抗</td><td class="py-1 pr-2">雷/风属性 (Thunder)</td><td class="py-1 pr-2">2.5x</td><td class="py-1 pr-2">切换雷电系技能集火打断愈合</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">3. 风雷形态</td><td class="py-1 pr-2">速度、ATB流速、多段连击率</td><td class="py-1 pr-2">+60% 速度 / 80% 风雷抗</td><td class="py-1 pr-2">地属性 (Earth)</td><td class="py-1 pr-2">2.5x</td><td class="py-1 pr-2">使用落石/地震/重力系法术破其高速</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">4. 大地形态</td><td class="py-1 pr-2">物防、坚韧度、护甲反震</td><td class="py-1 pr-2">+80% 物防 / 80% 地抗</td><td class="py-1 pr-2">火属性 (Fire)</td><td class="py-1 pr-2">2.5x</td><td class="py-1 pr-2">切换高温熔火/烈焰焚身融化重甲</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">5. 幽暗形态</td><td class="py-1 pr-2">暗吸、吸血特技、暴击率与诅咒</td><td class="py-1 pr-2">暗吸收 / +50% 暴击</td><td class="py-1 pr-2">圣属性 (Holy) / 治愈</td><td class="py-1 pr-2">3.0x</td><td class="py-1 pr-2">圣水、圣光魔法及反转治疗精准爆破</td></tr>
              </tbody></table></div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §三 原文照录（§3.1～§3.3，含 mermaid 源码）；上方 §3 卡为台上摘录；弱点加价推演仍在推演台。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-cyan-500/40 space-y-2 lg:col-span-2" data-vol19-summon-pools>
            <div class="font-bold text-cyan-200">§4 全图鉴怪物与既往 Boss 召唤体系（原文展示）</div>
            <div class="text-gray-300 text-[11px]">除分身外，掌握【万象唤灵与往昔因果召徕】。战斗中可通过特技《冥门大开》、《唤骨集众》或《因果回响》从三大池库召唤：</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700">
                <div class="text-amber-200 font-bold mb-1">从者自身池</div>
                <div class="text-gray-300">骷髅刀客、白骨护卫、暗影镰灵、飞颅幽火；示例 black_skeleton 徘徊黑铁骷髅、reaper_shadow 影镰精魄。功能：护卫、嘲讽、替死或小范围自爆骚扰。</div>
              </div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700">
                <div class="text-emerald-200 font-bold mb-1">常规魔物图鉴池</div>
                <div class="text-gray-300">从普通怪物库随机或定向拉取 1~2 只；继承原本攻击特性与异常（毒、麻痹、石化）。文档举例：徘徊黑铁骷髅、荒野毒狼、石化蜥蜴、深海鱼人、帝国斥候等。</div>
              </div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700">
                <div class="text-rose-200 font-bold mb-1">往昔 Boss 亡魂池</div>
                <div class="text-gray-300">仅已击败 Boss 进入候选池。以幽冥残影显化；最大生命为原本 30%～50%，保留标志性技能与 AI。文档举例：加兰、阿斯托斯、海盗船长、熔岩巨兽。</div>
              </div>
            </div>
            <div class="text-gray-300 text-[11px]">§4.2 容量：召唤前计算网格权重；boss/large 亡魂需足够空位，否则降级 small/medium。冷却 3～4 回合；同场既往 Boss 亡魂最多同时 1 尊。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §4.1 / §4.2 原文展示；不是可运行的召唤沙盘。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-cyan-500/40 space-y-2 lg:col-span-2" data-vol19-summon-original>
            <div class="font-bold text-cyan-200">VOL.19 §四 全图鉴怪物与既往 Boss 召唤体系（原文照录）</div>
            <div class="text-gray-300">除了分身（自身复制）之外，骷髅与死神还掌握着冥界招徕的终极权柄——【万象唤灵与往昔因果召徕】。</div>
            <div class="font-bold text-cyan-100 text-[11px]">4.1 深渊召徕范围：从者自身、常规魔物与既往 Boss 亡魂</div>
            <div class="text-gray-300">Boss 在战斗中可通过特技《冥门大开》、《唤骨集众》或《因果回响》从以下三大池库中进行召唤：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：Boss 在战斗中可通过特技《冥门大开》、《唤骨集众》或《因果回响》从以下三大池库中进行召唤：">flowchart TD
    SummonSkill["【召徕权柄】&lt;br/&gt;冥门大开 / 因果回响"] --&gt; PoolA["【从者自身池 (Self &amp; Minions)】&lt;br/&gt;骷髅刀客、白骨护卫、暗影镰灵、飞颅幽火"]
    SummonSkill --&gt; PoolB["【全图鉴常规魔物池 (Normal Bestiary)】&lt;br/&gt;徘徊黑铁骷髅、荒野毒狼、石化蜥蜴、深海鱼人、帝国斥候等"]
    SummonSkill --&gt; PoolC["【往昔英灵/既往 Boss 亡魂池 (Defeated Bosses)】&lt;br/&gt;加兰 (Garland)、阿斯托斯 (Astos)、海盗船长、熔岩巨兽等往昔宿敌"]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>从者自身池（Self &amp; Kin）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>召唤忠诚的亡灵眷属（如 black_skeleton 徘徊黑铁骷髅、reaper_shadow 影镰精魄）。</li>
                <li>具备辅助护卫、嘲讽、替死或自爆小范围骚扰功能。</li>
              </ul>
              <li>常规魔物图鉴池（Normal Bestiary Catalog）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>从项目已有的普通怪物库（如 json/monsters/normal_monsters.json）中随机或定向拉取 1~2 只魔物；</li>
                <li>继承怪物原本的攻击特性与异常状态（如毒、麻痹、石化）。</li>
              </ul>
              <li>往昔 Boss 亡魂重现（Past Defeated Boss Echoes）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>唤醒前置条件：仅在玩家于当前周目或先前剧情中已经击败过的 Boss 才会进入召徕候选池（避免剧透与逻辑错乱）；</li>
                <li>Boss 亡魂属性规范：</li>
                <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                  <li>以“幽冥残影 / Phantom Echo”形式显化，身披半透明暗色滤镜；</li>
                  <li>最大生命值为原本 Boss 的 30% ～ 50%，但完全保留其标志性攻击技能与 AI 行为（例如加兰的剑技、阿斯托斯的黑暗魔法）；</li>
                  <li>极大地增加战场应对维度的复杂度，迫使玩家重温过往的战术博弈。</li>
                </ul>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">4.2 战场空位与体型排布动态调度</div>
            <div class="text-gray-300">召唤机制不是无上限堆砌，必须受底层排布与体型容量约束：</div>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>容量限制联动：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>每次召唤前，系统自动遍历战场现存怪物，计算当前占用的网格权重；</li>
                <li>若要召唤 boss 或 large 级别的往昔 Boss 亡魂，战场必须有足够的空闲槽位；若槽位已满，则降级召唤 small 或 medium 的常规怪物或骨卫。</li>
              </ul>
              <li>召唤冷却与波次限制：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>常规召唤技能设定固定冷却（3~4 回合）；</li>
                <li>同一场战斗中，既往 Boss 亡魂最多只能同时存在 1 尊，击溃后方可隔轮重新唤醒。</li>
              </ul>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.19 §四 原文照录（含 §4.1 召徕池 mermaid 源码）；上方 §4 卡为台上摘录；不是可运行的召唤沙盘。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-lime-500/40 space-y-2 lg:col-span-2" data-vol19-shop-magic>
            <div class="font-bold text-lime-200">§5 商店可购魔法技能库与形态协同施法（原文展示）</div>
            <div class="text-gray-300 text-[11px]">魔法池涵盖城镇商店可购全系法术（文档举例城镇：晨辉王都、火矶城、沙月城、精灵城 Elfheim、米希迪亚）。</div>
            <div class="overflow-x-auto max-h-56 overflow-y-auto" tabindex="0" role="region" aria-label="首领数据表格：魔法池涵盖城镇商店可购全系法术（文档举例城镇：晨辉王都、火矶城、沙月城、精灵城 Elfheim、米希迪亚）。">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2" scope="col">魔法分类</th>
                    <th class="py-1 pr-2" scope="col">商店可购对应法术</th>
                    <th class="py-1" scope="col">Boss 施法行为与战术意图</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol19ShopMagic" :key="r.cat" class="border-b border-slate-800/80 align-top">
                    <td class="py-1 pr-2 text-white whitespace-nowrap">{{ r.cat }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.spells }}</td>
                    <td class="py-1 text-gray-300">{{ r.intent }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-gray-300 text-[11px] space-y-1">
              <div class="font-bold text-lime-100">§5.2 形态共鸣加成（原文）</div>
              <div>火之形态：fire/fira/firaga 伤害 +50%，附加 2 回合不可驱散烈火灼烧。</div>
              <div>水之形态：blizzard/blizzara 暴击率 +30%；cure 类对我方产生强烈吸水枯竭。</div>
              <div>风雷形态：thunder/thundara 无视目标 40% 魔防；haste 持续回合翻倍。</div>
              <div>大地形态：protect/shell 强化至物防/魔防提高 70%。</div>
              <div>幽暗形态：blind/poison/silence 命中率直接提升至 90%。</div>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §5.1 / §5.2 原文展示；不播放实机施法。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-lime-500/40 space-y-2 lg:col-span-2" data-vol19-shop-magic-original>
            <div class="font-bold text-lime-200">VOL.19 §五 商店可购魔法技能库与形态协同施法（原文照录）</div>
            <div class="text-gray-300">骷髅与死神作为存活了千百年的古老施法大师，对人类城邦贩售的所有法术了如指掌。</div>
            <div class="font-bold text-cyan-100 text-[11px]">5.1 全城镇商店可购魔法解析与映射</div>
            <div class="text-gray-300">Boss 的魔法技能池不仅涵盖其专属大招，还完整配置了玩家在各大城镇（如晨辉王都、火矶城、沙月城、精灵城 Elfheim、米希迪亚）道具与魔法商店中可买到的全系魔法：</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：5.1 全城镇商店可购魔法解析与映射"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">魔法分类</th><th class="py-1 pr-2" scope="col">商店可购对应法术名（代码标识）</th><th class="py-1 pr-2" scope="col">Boss 施法行为与战术意图</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">黑魔法·火系</td><td class="py-1 pr-2">fire, fira, firaga (火炎 / 中火 / 大火)</td><td class="py-1 pr-2">单体高伤或全屏灼烧，用于压制我方轻甲与植物/弱火角色</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">黑魔法·冰水系</td><td class="py-1 pr-2">blizzard, blizzara, blizzaga (冰冻 / 中冰 / 暴风雪)</td><td class="py-1 pr-2">单体穿透与降速，施加迟缓 Debuff</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">黑魔法·雷电系</td><td class="py-1 pr-2">thunder, thundara, thundaga (雷电 / 中雷 / 狂雷)</td><td class="py-1 pr-2">破除我方重装金属铠甲，对机械或水生特性角色造成毁灭打击</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">白魔法·神圣/恢复</td><td class="py-1 pr-2">cure, cura, curaga (治愈 / 强疗)</td><td class="py-1 pr-2">战术反转：对我方使用为治疗；对自身使用在幽暗/亡灵形态下触发特殊机制，或为召唤出的非亡灵魔物加血</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">增益与防御白魔法</td><td class="py-1 pr-2">protect (护盾), shell (魔抗), haste (加速)</td><td class="py-1 pr-2">为主分身本体或召唤出的既往 Boss 施加 50% 物防/魔抗增益，或提升 ATB 流速</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">妨碍与状态黑魔法</td><td class="py-1 pr-2">poison (猛毒), blind (失明), silence (沉默)</td><td class="py-1 pr-2">封锁我方法系角色的施法，使近战角色命中率骤降</td></tr>
              </tbody></table></div>
            <div class="font-bold text-cyan-100 text-[11px]">5.2 形态流变对商店魔法的增幅矩阵</div>
            <div class="text-gray-300">当 Boss 切换不同形态时，施展这些原本普通的商店魔法将获得形态共鸣加成：</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>火之形态：施放 fire/fira/firaga 伤害提升 50%，并附加 2 回合不可驱散的持续烈火灼烧；</li>
              <li>水之形态：施放 blizzard/blizzara 暴击率提升 30%，施放 cure 类法术对我方产生强烈吸水枯竭；</li>
              <li>风雷形态：施放 thunder/thundara 无视目标 40% 魔防，施放 haste 持续回合翻倍；</li>
              <li>大地形态：施放 protect/shell 效果强化至物防/魔防提高 70%；</li>
              <li>幽暗形态：所有状态类魔法（blind/poison/silence）命中率直接提升至 90%。</li>
            </ul>
            <div class="text-[10px] text-gray-500">按 VOL.19 §五 原文照录（§5.1 / §5.2）；上方 §5 卡为台上摘录；不播放实机施法。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-orange-500/40 space-y-2 lg:col-span-2" data-vol19-hp-phases>
            <div class="font-bold text-orange-200">§6 生命阈值双阶段狂暴机制（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-gray-100 font-bold">阶段 1</span> HP 100%～50%：自由随机流转 6 大形态 · 试探与博弈。</div>
              <div class="p-2 rounded bg-slate-950/80 border border-amber-700/50 text-gray-300"><span class="text-amber-200 font-bold">阶段 2 · §6.1</span> HP≤50%：物攻/物防/魔攻/魔防 +35%；行动速度 +25%；形态切换冷却缩为 0；激活往昔 Boss 亡魂召徕与高阶商店魔法二连咏唱。</div>
              <div class="p-2 rounded bg-slate-950/80 border border-rose-700/50 text-gray-300"><span class="text-rose-200 font-bold">阶段 3 · §6.2</span> HP&lt;20%：攻/防/魔攻/魔防 ×5.0（500%）；速度 ×2.0（平滑限制）；体型限制分身大阵激活，战斗抉择弹窗开启。</div>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §6 / §6.1 / §6.2 原文展示；右侧 HP 滑杆推演仍只做阶段文案提示，二者对照。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-rose-500/40 space-y-2 lg:col-span-2" data-vol19-detonation-rules>
            <div class="font-bold text-rose-200">§8.1 亡语临界自爆触发与结算（原文展示）</div>
            <div class="text-gray-300 text-[11px]">武力将最后 1 HP 扣除时：若剧情抉择为【是】（契约和解）则平静消散不自爆；若【否】或跳过剧情武力击破则 100% 触发殉爆。</div>
            <div class="text-gray-300 text-[11px]">仅存活成员（HP&gt;0）受创；已倒地不追加。ExplodeDamage = TargetMaxHP × 0.40 + BossMagicAttack × 1.2（可受 Protect/Shell/防御姿态/减伤装备削减）。全员归零则同归于尽 Game Over。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §8.1 原文展示；下方全员殉爆推演仍非战役结算运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-rose-500/40 space-y-2 lg:col-span-2" data-vol19-detonation-tactics>
            <div class="font-bold text-rose-200">§8.2 全员波及逻辑与战术博弈应对（原文展示）</div>
            <div class="text-gray-300 text-[11px]">这一设计彻底杜绝了玩家“残血拼刀、赌命最后一击”的侥幸打法：</div>
            <div class="text-gray-300 text-[11px]">• 致命同归于尽风险：若玩家全队处于残血状态强行斩杀 Boss，Boss 自爆将直接带走全队存活角色，导致同归于尽判定为 Game Over（战斗失败）！</div>
            <div class="text-gray-300 text-[11px]">• 破局战术指引：</div>
            <ol class="pl-4 space-y-0.5 text-gray-300 text-[11px] list-decimal list-inside">
              <li>控血与斩杀前抬血：在打出致死一击前，必须由白魔法师施放全队大回血（Curaga）；</li>
              <li>防御减伤准备：全队提前铺设 Protect（护盾）、Shell（魔抗壁障）或开启防御姿态（Defend）；</li>
              <li>保命被动活用：依赖圣骑士的舍身守护、刺客的假死、或【坚毅不倒 (Last Stand)】锁 1 血被动抵挡殉爆冲击。</li>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.19 §8.2 原文展示；殉爆结算推演仍非战役结算运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-rose-500/40 space-y-2 lg:col-span-2" data-vol19-detonation-original>
            <div class="font-bold text-rose-200">VOL.19 §八 亡语绝杀机制：临界自爆（原文照录）</div>
            <div class="text-gray-300">骷髅与死神的肉身/灵体在战败瞬间不会平静溃散，而是引爆毕生积攒的怨念与死寂之力。</div>
            <div class="font-bold text-cyan-100 text-[11px]">8.1 自爆触发条件与结算规则</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：8.1 自爆触发条件与结算规则">flowchart TD
    BossDying[Boss HP 归零 / 触发致命一击] --&gt; CheckChoice{是否为和解抉择【是】?}
    CheckChoice --&gt;|是| PeacefulEnd[和平化解: 魂火熄灭, 不触发自爆!]
    CheckChoice --&gt;|否: 武力击杀/选项【否】| TriggerExplode[💥 触发亡语绝杀: 临界殉爆!]
    
    TriggerExplode --&gt; ScanParty[遍历我方全员状态]
    ScanParty --&gt; HeroFilter{成员是否存活 (HP &gt; 0)?}
    HeroFilter --&gt;|已倒地/死亡| Immune[已阵亡成员不受二次伤害]
    HeroFilter --&gt;|存活中 (Alive)| ApplyDamage[强制施加全屏殉爆巨额真实伤害!]
    
    ApplyDamage --&gt; WipeCheck{我方全员是否在此刻全部阵亡?}
    WipeCheck --&gt;|是: 团灭| Defeat[⚠️ 同归于尽! 战斗判定战败 Game Over]
    WipeCheck --&gt;|否: 仍有人存活| FinalVictory[🎉 险胜! 进入胜利结算与战利品发放]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>触发契机：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>当武力将 Boss 的最后 1 点 HP 扣除、宣告击倒时；</li>
                <li>若此前在 3 剧情选项中选择了【是】（契约和解），则 Boss 平静消散，不触发自爆；</li>
                <li>若选择了【否】（正面斩灭）或直接跳过剧情武力击破，必定 100% 触发自爆！</li>
              </ul>
              <li>全存活成员全员波及法则（Living Heroes Hit Rule）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>只要主角及队友当前活着（Alive，HP &gt; 0），每一个存活角色都会受到伤害！</li>
                <li>伤害公式：</li>
                <li><span class="font-mono text-amber-100">ExplodeDamage = TargetMaxHP × 0.40 + BossMagicAttack × 1.2</span></li>
                <li><span class="italic">（附注：受全员 Protect/Shell、防御姿态与减伤装备加成削减，保底扣除当前存活角色大量血量）</span></li>
              </ul>
              <li>倒地阵亡的队友不追加受创。</li>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">8.2 全员波及逻辑与战术博弈应对</div>
            <div class="text-gray-300">这一设计彻底杜绝了玩家“残血拼刀、赌命最后一击”的侥幸打法：</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>致命同归于尽风险：若玩家全队处于残血状态强行斩杀 Boss，Boss 自爆将直接带走全队存活角色，导致同归于尽判定为 Game Over（战斗失败）！</li>
              <li>破局战术指引：</li>
              <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
                <li>控血与斩杀前抬血：在打出致死一击前，必须由白魔法师施放全队大回血（Curaga）；</li>
                <li>防御减伤准备：全队提前铺设 Protect（护盾）、Shell（魔抗壁障）或开启防御姿态（Defend）；</li>
                <li>保命被动活用：依赖圣骑士的舍身守护、刺客的假死、或【坚毅不倒 (Last Stand)】锁 1 血被动抵挡殉爆冲击。</li>
              </ol>
            </ul>
            <div class="text-[10px] text-gray-500">按 VOL.19 §八 原文照录（§8.1 / §8.2，含 mermaid 源码）；上方 §8 卡为台上摘录；殉爆结算推演仍非战役结算运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-yellow-500/40 space-y-2 lg:col-span-2" data-vol19-story-choices>
            <div class="font-bold text-yellow-200">§9 战斗内三项剧情抉择（原文展示）</div>
            <div class="text-gray-300 text-[11px]">触发：默认 HP&lt;20% 绝境爆发后的第 1 个回合；ATB 挂起；classic_window 浮现三选项。</div>
            <div class="space-y-1" data-vol19-choice-intro-original>
              <div class="font-bold text-yellow-100 text-[11px]">VOL.19 §九 导语与 §9.1 抉择触发时机与战局暂停交互（原文照录）</div>
              <div class="font-bold text-cyan-100 text-[11px]">九、战斗场景内 3 个剧情抉择系统</div>
              <div class="text-gray-300">战斗不仅是数值的碰撞，更是灵魂观点的拷问。在战斗特定阶段，战场时间流动挂起，呼出核心剧情决策面板。</div>
              <div class="font-bold text-cyan-100 text-[11px]">9.1 抉择触发时机与战局暂停交互</div>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>触发时机：
                <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                  <li>默认设定在 HP &lt; 20% 绝境爆发后的第 1 个回合（或主线剧情 Boss 濒死跪地喘息时）；</li>
                </ul>
                </li>
                <li>交互呈现：
                <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                  <li>战斗时钟与 ATB 走条瞬间挂起暂停（Pause）；</li>
                  <li>沿用项目标准蓝底金框界面（classic_window / Dialogic 交互层），浮现骷髅或死神的对话与灵魂发问；</li>
                  <li>界面下方固定排布 3 个横向/纵向选项按钮，等待主角最终裁定。</li>
                </ul>
                </li>
              </ul>
            </div>
            <div class="overflow-x-auto max-h-64 overflow-y-auto" tabindex="0" role="region" aria-label="首领数据表格：触发：默认 HP&lt;20% 绝境爆发后的第 1 个回合；ATB 挂起；classic_window 浮现三选项。">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-yellow-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2" scope="col">抉择</th>
                    <th class="py-1 pr-2" scope="col">核心语义</th>
                    <th class="py-1 pr-2" scope="col">战局变化</th>
                    <th class="py-1" scope="col">自爆与战利品</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol19StoryChoices" :key="r.id" class="border-b border-slate-800/80 align-top">
                    <td class="py-1 pr-2 text-amber-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white">{{ r.meaning }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.battle }}</td>
                    <td class="py-1 text-gray-300">{{ r.loot }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §9.1 / §9.2 原文展示；不建立好感度关系值。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-yellow-500/40 space-y-2 lg:col-span-2" data-vol19-choice-followup>
            <div class="font-bold text-yellow-200">§9.3 抉择对后续剧情、支线与 NPC 羁绊的影响（原文展示）</div>
            <div class="text-gray-300 text-[11px]">1. 多周目与剧情分支标记：选项直接向 GameState.story_flags 写入标志位（如 skeleton_contract_accepted = true 或 reaper_slain = true）；</div>
            <div class="text-gray-300 text-[11px]">2. 章节场景生成联动：若在黑暗篇（第 11~20 章）选择了【是】，在合流篇（第 21~30 章）的虚无裂隙中，该角色将率领亡者援军在关键剧情战中协助主角破除结界；若选择了【否】，该处将替换为更艰险的自主突破关卡。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §9.3 原文展示；只列出剧情标志位与场景联动，不建立好感度关系值。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-teal-500/40 space-y-2 lg:col-span-2" data-vol19-loot-keys>
            <div class="font-bold text-teal-200">§10.1 三大掉落类别与五匙之谜（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-amber-200 font-bold">剧情信物</span>：死生引渡灵石 / 不朽先祖骨 / 冥界路标——章节通行硬性钥匙。</div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-emerald-200 font-bold">高阶素材</span>：幽冥骨尘×3～5、死神灵魄残片×1～2、深渊秘银丝×4～8、虚无结晶×1。</div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-700 text-gray-300"><span class="text-rose-200 font-bold">五匙之谜</span>：战后获得 5 把古钥匙；4 假 1 真在结算瞬间动态随机洗牌决定。</div>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §10.1 原文展示；下方五匙洗牌推演仍是展示台。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-teal-500/40 space-y-2 lg:col-span-2" data-vol19-key-clues>
            <div class="font-bold text-teal-200">§10.2～§10.5 五匙洗牌规则、暗喻线索、误用惩罚与鉴别途径（原文展示）</div>
            <div class="text-gray-300 text-[11px]">§10.2 随机性保障：即使同一玩家读档或在多周目重战 Boss，真钥匙的位置（Index 0~4）与外观载体全部重新随机生成，无法通过死记硬背通关。</div>
            <div class="text-gray-300 text-[11px]">§10.2 暗号动态依附：真钥匙的核心判定特征（“触感冰凉彻骨，正面刻有双蛇衔尾骨纹”）始终动态且唯一地绑定在被随机选中的真钥匙实例上。</div>
            <div class="text-gray-300 text-[11px]">§10.3 所有钥匙在背包中均命名为古钥匙，但在详细检查（Inspect）与文本暗号中暗藏玄机：</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§10.3 所有钥匙在背包中均命名为古钥匙，但在详细检查（Inspect）与文本暗号中暗藏玄机：">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-teal-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">动态分配属性</th>
                    <th class="py-1 pr-2" scope="col">随机生成特征名称</th>
                    <th class="py-1 pr-2" scope="col">物品详情暗语与材质特征（动态绑定）</th>
                    <th class="py-1 pr-2" scope="col">鉴别破绽点</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">随机假钥匙 A</td>
                    <td class="py-1 pr-2">镀金铅铸钥</td>
                    <td class="py-1 pr-2">“表面泛着璀璨的金芒，但掂在手心却异常轻浮，隐约能闻到硫磺与铅矿的气味。”</td>
                    <td class="py-1 pr-2">重量轻、镀层接缝有铅斑</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">随机假钥匙 B</td>
                    <td class="py-1 pr-2">血沁脆骨钥</td>
                    <td class="py-1 pr-2">“通体布满干涸血渍，齿痕参差不齐，握住时掌心发烫，仿佛有怨灵微弱嘶嚎。”</td>
                    <td class="py-1 pr-2">齿槽过脆、温度异常发烫</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">随机假钥匙 C</td>
                    <td class="py-1 pr-2">锈铁符文钥</td>
                    <td class="py-1 pr-2">“极不起眼的铁质锈钥匙，齿槽磨损严重，但其铁锈内侧似乎雕刻着微小的聚能符文。”</td>
                    <td class="py-1 pr-2">锈迹为符文伪装的陷阱触媒</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">随机假钥匙 D</td>
                    <td class="py-1 pr-2">幽火幻影钥</td>
                    <td class="py-1 pr-2">“通体幽蓝半透明，如鬼火般跳动，靠近锁孔时有虚无的寒气冒出。”</td>
                    <td class="py-1 pr-2">纯灵体投影，无法受物理扭矩</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">🎲 随机选中的真钥匙</td>
                    <td class="py-1 pr-2">冥玉原质真匙</td>
                    <td class="py-1 pr-2">“通体由远古冥玉雕琢，无浮夸金芒亦无血腥，入手冰凉彻骨，正面刻有双蛇衔尾骨纹。靠近深渊宝库大门时产生温和恒定共鸣。”</td>
                    <td class="py-1 pr-2">触感冰冷彻骨、双蛇骨纹、恒温共鸣</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="font-bold text-rose-200 text-[11px]">§10.4 假钥匙误用惩罚与开锁陷阱</div>
            <div class="text-gray-300 text-[11px]">若玩家未仔细鉴别，贸然使用假钥匙去尝试开启【远古幽冥原质宝库】或场景大门，将触发严苛的陷阱反制。</div>
            <div class="text-gray-300 text-[11px]">1. 锁孔反噬陷阱：锁芯内部机关剧烈震荡卡死，喷射【冥界死雾】，我方全员瞬间扣除当前 35% 生命值，并附加 3 回合不可驱散的中毒与致盲状态；触发警报唤醒 2 具精英骷髅守卫进战突袭。</div>
            <div class="text-gray-300 text-[11px]">2. 钥匙损毁：误用的假钥匙在锁孔内应声碎裂，从背包中移除，转换为杂物垃圾【碎裂的古骨残渣】（售价 1 G）。</div>
            <div class="text-gray-300 text-[11px]">3. 黑市套现旁支（灰产利用）：未使用的假钥匙虽无法开门，但由于外观古朴精美，可前往沙月城或织造城地下黑市，以每把 800 G 的价格典当给不明真相的黑市走私商人，转化为额外经济收益。</div>
            <div class="font-bold text-emerald-200 text-[11px]">§10.5 真钥匙鉴别途径与终极宝库收益</div>
            <div class="text-gray-300 text-[11px]">玩家无需盲目试错，游戏内提供多种严谨的真伪鉴别线索与交互链路：</div>
            <div class="text-gray-300 text-[11px]">1. 线索一：仔细阅读物品说明（高智商博弈）：只有当前 roll 中的真钥匙明确注明“触感冰凉彻骨，正面刻有双蛇衔尾骨纹”，其余 4 把在重量、温度、符文上均有明显破绽；</div>
            <div class="text-gray-300 text-[11px]">2. 线索二：战后 NPC 亲口指点（和解收益）：若此前在战斗抉择中选择了【选项 1：是（契约和解）】，化为营地 NPC 的骷髅/死神在对话中会动态读取本局真钥匙的特征并向主角揭秘：“吾留下的钥匙中仅有一枚是真货……记住，真正能触动幽冥之门的力量，绝无喧嚣金芒，唯有刺骨冰凉与衔尾古蛇……”</div>
            <div class="text-gray-300 text-[11px]">3. 线索三：城镇鉴定大师（常规消耗途径）：前往城邦鉴定所支付 500 G，由老学者进行魔法共鸣测试，可 100% 精准鉴定出当前随机到的真钥匙；</div>
            <div class="text-gray-300 text-[11px]">4. 线索四：剧情专属技能【预判】探测：若角色拥有 Lv.2 以上的【预判 (Prediction)】剧情技能，在背包选中钥匙时，当前被选为真钥匙的道具图标周围会流转金色神韵光辉。</div>
            <div class="font-bold text-indigo-200 text-[11px]">§11.4 队伍分配与结算资格规范</div>
            <div class="text-gray-300 text-[11px]">依循项目已有的 BattleRewardHelper 与状态异常限制规则：</div>
            <div class="text-gray-300 text-[11px]">1. 存活参战角色：全额享受 EXP 与 AP 收益；</div>
            <div class="text-gray-300 text-[11px]">2. 阵亡/石化角色：依据项目既有规范（DEFAULT_REWARD_BLOCKING_STATUSES），若战后处于倒地或石化状态未被救赎，无法获得当场 EXP 与 AP（但团队共享的 SPP 剧情点不受个人状态影响，全额入库）；</div>
            <div class="text-gray-300 text-[11px]">3. 后备队伍（Sub-Party）分摊：后备未出战角色享受 50% 的 AP（JP）协同领悟加成（例如结算 160 AP，后备队员各自获得 80 AP），确保多小队轮换体系下的全员同步成长。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §10.2～§10.5、§11.4 原文展示；下方五匙洗牌推演仍是展示台，不是掉落或结算运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-teal-500/40 space-y-2 lg:col-span-2" data-vol19-five-keys-original>
            <div class="font-bold text-teal-200">VOL.19 §十 战利品掉落与动态随机「五匙辨真」解谜机制（原文照录）</div>
            <div class="text-gray-300">战斗胜利（或和解成功）结算时，骷髅与死神将提供极其丰厚但暗藏凶险的战利品池。</div>
            <div class="font-bold text-cyan-100 text-[11px]">10.1 三大掉落类别：剧情道具、高阶材料与五匙之谜</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：10.1 三大掉落类别：剧情道具、高阶材料与五匙之谜">flowchart LR
    VictoryLoot[Boss 战利品结算] --&gt; CatA[【第一类：剧情信物】&lt;br/&gt;死生引渡灵石 / 不朽圣骨 / 冥界路标]
    VictoryLoot --&gt; CatB[【第二类：高阶锻造材料】&lt;br/&gt;幽冥骨尘 / 死神灵魄残片 / 深渊秘银 / 虚无结晶]
    VictoryLoot --&gt; CatC[【第三类：动态五匙之谜】&lt;br/&gt;获得 5 把古墓钥匙&lt;br/&gt;🎲 4 假 1 真完全随机决定!]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>剧情核心信物（Story Key Items）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>【死生引渡灵石 (Stone of Transmigration)】或【不朽先祖骨 (Sacred Forebear Bone)】；</li>
                <li>对应章节主线通行权或进入下一区域大门的硬性钥匙。</li>
              </ul>
              <li>稀有高阶素材（Rare Materials）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>幽冥骨尘 (Nether Bone Dust) × 3 ～ 5：打造 170+ 级顶级骨装武器与骨盾的核心催化剂；</li>
                <li>死神灵魄残片 (Reaper Soul Fragment) × 1 ～ 2：为防具赋予 20% 暗属性吸收与即死免疫附魔；</li>
                <li>深渊秘银丝 (Abyssal Mithril Thread) × 4 ～ 8：法袍开孔与高阶披风强化素材；</li>
                <li>虚无结晶 (Void Crystal) × 1：融合世界神级药剂配方必备素材。</li>
              </ul>
              <li>「五匙之谜」掉落套组（The Five Keys Mystery）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>战后玩家背包将收到一组共计 5 把古钥匙；</li>
                <li>核心法则：5 把钥匙中哪 1 把是真钥匙、哪 4 把是陷阱假钥匙，完全由系统在结算瞬间动态随机洗牌决定（Random Shuffle）！</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">10.2 动态随机洗牌算法（4 假 1 真完全随机分配）</div>
            <div class="text-gray-300">为了杜绝固定攻略背板，掉落生成器采用伪随机洗牌模型：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：为了杜绝固定攻略背板，掉落生成器采用伪随机洗牌模型：">flowchart TD
    StartGen[触发掉落生成] --&gt; SlotPool["准备 5 个钥匙槽位 [Slot 0, 1, 2, 3, 4]"]
    SlotPool --&gt; RandomPick["🎲 随机抽取真钥匙槽位: true_index = randi() % 5"]
    RandomPick --&gt; AssignTrue["将 Slot[true_index] 标记为【真钥匙】&lt;br/&gt;动态注入: 双蛇衔尾骨纹与冰凉彻骨暗语"]
    RandomPick --&gt; AssignFakes["将其余 4 个 Slot 标记为【假钥匙】&lt;br/&gt;动态随机赋予: 镀金轻浮/血腥发烫/微雕符文/虚无幻影陷阱特征"]
    AssignTrue &amp; AssignFakes --&gt; PackItems[打包发放进玩家背包]</pre>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>随机性保障：即使同一玩家读档或在多周目重战 Boss，真钥匙的位置（Index 0~4）与外观载体全部重新随机生成，无法通过死记硬背通关。</li>
              <li>暗号动态依附：真钥匙的核心判定特征（“触感冰凉彻骨，正面刻有双蛇衔尾骨纹”）始终动态且唯一地绑定在被随机选中的真钥匙实例上。</li>
            </ul>
            <div class="font-bold text-cyan-100 text-[11px]">10.3 五把钥匙暗喻线索与动态真伪破绽特征</div>
            <div class="text-gray-300">所有钥匙在背包中均命名为古钥匙，但在详细检查（Inspect）与文本暗号中暗藏玄机：</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：所有钥匙在背包中均命名为古钥匙，但在详细检查（Inspect）与文本暗号中暗藏玄机："><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">动态分配属性</th><th class="py-1 pr-2" scope="col">随机生成特征名称</th><th class="py-1 pr-2" scope="col">物品详情暗语与材质特征（动态绑定）</th><th class="py-1 pr-2" scope="col">鉴别破绽点</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">随机假钥匙 A</td><td class="py-1 pr-2">镀金铅铸钥</td><td class="py-1 pr-2">“表面泛着璀璨的金芒，但掂在手心却异常轻浮，隐约能闻到硫磺与铅矿的气味。”</td><td class="py-1 pr-2">重量轻、镀层接缝有铅斑</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">随机假钥匙 B</td><td class="py-1 pr-2">血沁脆骨钥</td><td class="py-1 pr-2">“通体布满干涸血渍，齿痕参差不齐，握住时掌心发烫，仿佛有怨灵微弱嘶嚎。”</td><td class="py-1 pr-2">齿槽过脆、温度异常发烫</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">随机假钥匙 C</td><td class="py-1 pr-2">锈铁符文钥</td><td class="py-1 pr-2">“极不起眼的铁质锈钥匙，齿槽磨损严重，但其铁锈内侧似乎雕刻着微小的聚能符文。”</td><td class="py-1 pr-2">锈迹为符文伪装的陷阱触媒</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">随机假钥匙 D</td><td class="py-1 pr-2">幽火幻影钥</td><td class="py-1 pr-2">“通体幽蓝半透明，如鬼火般跳动，靠近锁孔时有虚无的寒气冒出。”</td><td class="py-1 pr-2">纯灵体投影，无法受物理扭矩</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">🎲 随机选中的真钥匙</td><td class="py-1 pr-2">冥玉原质真匙</td><td class="py-1 pr-2">“通体由远古冥玉雕琢，无浮夸金芒亦无血腥，入手冰凉彻骨，正面刻有双蛇衔尾骨纹。靠近深渊宝库大门时产生温和恒定共鸣。”</td><td class="py-1 pr-2">触感冰冷彻骨、双蛇骨纹、恒温共鸣</td></tr>
              </tbody></table></div>
            <div class="font-bold text-cyan-100 text-[11px]">10.4 假钥匙误用惩罚与开锁陷阱</div>
            <div class="text-gray-300">若玩家未仔细鉴别，贸然使用假钥匙去尝试开启【远古幽冥原质宝库】或场景大门，将触发严苛的陷阱反制：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：若玩家未仔细鉴别，贸然使用假钥匙去尝试开启【远古幽冥原质宝库】或场景大门，将触发严苛的陷阱反制：">flowchart TD
    PlayerUnlock[玩家在古墓主门选择消耗 1 把钥匙] --&gt; CheckAuthenticity{该钥匙是否为当前随机生成的真钥匙?}
    CheckAuthenticity --&gt;|是: 真钥匙| SuccessUnlock[✨ 机关顺畅转动! 宝库主门缓缓开启, 获得传世神兵与秘宝]
    CheckAuthenticity --&gt;|否: 假钥匙| TriggerTrap[⚠️ 锁芯卡死! 触发古墓自卫防爆陷阱]

    TriggerTrap --&gt; TrapResult1[1. 剧毒尸气/毒液喷射: 全队扣除 35% HP 并附加持续猛毒]
    TriggerTrap --&gt; TrapResult2[2. 唤醒伏兵: 墓穴两侧跳出 2 具精英黑铁骷髅展开突袭战]
    TriggerTrap --&gt; TrapResult3[3. 道具损坏: 该假钥匙当场折断碎裂, 化为废品骨渣]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>锁孔反噬陷阱：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>锁芯内部机关剧烈震荡卡死，喷射【冥界死雾】，我方全员瞬间扣除当前 35% 生命值，并附加 3 回合不可驱散的中毒与致盲状态；</li>
                <li>触发警报唤醒 2 具精英骷髅守卫进战突袭。</li>
              </ul>
              <li>钥匙损毁：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>误用的假钥匙在锁孔内应声碎裂，从背包中移除，转换为杂物垃圾【碎裂的古骨残渣】（售价 1 G）。</li>
              </ul>
              <li>黑市套现旁支（灰产利用）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>未使用的假钥匙虽无法开门，但由于外观古朴精美，可前往沙月城或织造城地下黑市，以每把 800 G 的价格典当给不明真相的黑市走私商人，转化为额外经济收益。</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">10.5 真钥匙鉴别途径与终极宝库收益</div>
            <div class="text-gray-300">玩家无需盲目试错，游戏内提供多种严谨的真伪鉴别线索与交互链路：</div>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>线索一：仔细阅读物品说明（高智商博弈）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>只有当前 roll 中的真钥匙明确注明“触感冰凉彻骨，正面刻有双蛇衔尾骨纹”，其余 4 把在重量、温度、符文上均有明显破绽；</li>
              </ul>
              <li>线索二：战后 NPC 亲口指点（和解收益）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>若此前在战斗抉择中选择了【选项 1：是（契约和解）】，化为营地 NPC 的骷髅/死神在对话中会动态读取本局真钥匙的特征并向主角揭秘：“*吾留下的钥匙中仅有一枚是真货……记住，真正能触动幽冥之门的力量，绝无喧嚣金芒，唯有刺骨冰凉与衔尾古蛇……*”；</li>
              </ul>
              <li>线索三：城镇鉴定大师（常规消耗途径）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>前往城邦鉴定所支付 500 G，由老学者进行魔法共鸣测试，可 100% 精准鉴定出当前随机到的真钥匙；</li>
              </ul>
              <li>线索四：剧情专属技能【预判】探测：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>若角色拥有 Lv.2 以上的【预判 (Prediction)】剧情技能，在背包选中钥匙时，当前被选为真钥匙的道具图标周围会流转金色神韵光辉。</li>
              </ul>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.19 §十 原文照录（§10.1～§10.5，含 mermaid 源码与钥匙特征表）；上方 §10 卡为台上摘录；五匙洗牌推演仍是展示台。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-indigo-500/40 space-y-2 lg:col-span-2" data-vol19-spp-matrix>
            <div class="font-bold text-indigo-200">§11 养成资源结算：SPP / AP / EXP / 金币（原文展示）</div>
            <div class="text-gray-300 text-[11px]">SPP：专属剧情六技（克隆/预判/削减/重载/阵线交接/战意共鸣）Lv.0→3，升级消耗 10 / 45 / 105。AP：底层 ap 字段（经典 JP），职业 1～20 级与被动树。EXP / 金币：基础等级与购买力。</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§11 养成资源结算：SPP / AP / EXP / 金币（原文展示）">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-indigo-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">抉择路线</th>
                    <th class="py-1 pr-2" scope="col">SPP</th>
                    <th class="py-1 pr-2" scope="col">AP</th>
                    <th class="py-1 pr-2" scope="col">EXP</th>
                    <th class="py-1 pr-2" scope="col">金币</th>
                    <th class="py-1" scope="col">养成倾斜</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol19SppMatrix" :key="r.route" class="border-b border-slate-800/80 align-top">
                    <td class="py-1 pr-2 text-amber-200 whitespace-nowrap">{{ r.route }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.spp }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.ap }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.exp }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.gold }}</td>
                    <td class="py-1 text-gray-300">{{ r.tilt }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-gray-300 text-[11px]">§11.3 真钥匙宝库二次爆发：VaultBonus = { SPP: +50, Team_AP: +100, Gold: +20,000 }。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §11.1 / §11.2 / §11.3 原文展示；不是真实结算发奖。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-indigo-500/40 space-y-2 lg:col-span-2" data-vol19-reward-points-original>
            <div class="font-bold text-indigo-200">VOL.19 §十一 养成资源结算与点数获取体系（原文照录）</div>
            <div class="text-gray-300">骷髅与死神战役是全游戏最重要的养成资源爆发点之一。</div>
            <div class="font-bold text-cyan-100 text-[11px]">11.1 核心概念对齐：SPP、AP (JP)、EXP 与金币定义</div>
            <div class="text-gray-300">为了与现有系统契约保持绝对统一，对本战涉及的四项核心点数进行明确对齐：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：为了与现有系统契约保持绝对统一，对本战涉及的四项核心点数进行明确对齐：">flowchart LR
    BossClear[Boss 结算与宝库开启] --&gt; SPP["【SPP (Story Skill Point) 剧情技能点】&lt;br/&gt;用于解锁和升级 6 大剧情技能 (克隆/预判/削减等)&lt;br/&gt;专属于高阶 Boss 战与史诗抉择的战略点数"]
    BossClear --&gt; AP["【AP (Ability Point) / 经典 JP 职业点数】&lt;br/&gt;底层的 ap 字段 (即经典 JRPG/FF 的 Job Points)&lt;br/&gt;全队职业升级 (1~20级) 及被动特技树学习货币"]
    BossClear --&gt; EXP["【EXP 经验值】&lt;br/&gt;提升角色基础等级 (Base Level 1~170+)"]
    BossClear --&gt; Gold["【Gold (G) 流通金币】&lt;br/&gt;购买城邦物资、高级消耗品与黑市军备"]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>剧情技能点（SPP - Story Skill Points）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>专属于《170+ 多形态 Boss 连战与剧情技能设计规范》设定的专属货币；</li>
                <li>仅用于剧情专属六大神技（克隆、预判、削减、重载、阵线交接、战意共鸣）从 Lv.0 升级至 Lv.3（升级消耗分别为 10、45、105 点）；</li>
                <li>不受常规野外杀怪影响，仅在重大剧情分支与高阶 Boss 战后结算。</li>
              </ul>
              <li>职业能力点（AP - Ability Points / 等同经典 JP）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>术语统一说明：在经典日式回合制 RPG（如 FF 系列）中常被称为 JP（Job Points / 职业点），在本项目底层架构（如 BattleRewardHelper、GameState 及数据库）中统一使用 ap 字段进行承载；</li>
                <li>核心消耗方向：专门用于战士、黑魔法师、白魔法师、盗贼等各职业的职业等级提升（当前最高 20 级）以及技能树专精解锁；</li>
                <li>骷髅与死神战后结算发放的 AP 远超普通小怪，直接支持队伍实现多职业跨越式满级进阶。</li>
              </ul>
              <li>EXP 与金币：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>对应角色的基础属性等级成长（HP、MP、基础力量等）及经济购买力。</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">11.2 三大抉择路线的点数产出倾斜矩阵表</div>
            <div class="text-gray-300">玩家在战中作出的 3 个剧情抉择不仅改变战斗走向与自爆风险，还将决定养成资源的倾斜分配模式：</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：玩家在战中作出的 3 个剧情抉择不仅改变战斗走向与自爆风险，还将决定养成资源的倾斜分配模式："><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">抉择路线</th><th class="py-1 pr-2" scope="col">战后结算 SPP (剧情点)</th><th class="py-1 pr-2" scope="col">战后结算 AP (即 JP 职业点)</th><th class="py-1 pr-2" scope="col">战后结算 EXP</th><th class="py-1 pr-2" scope="col">战后结算金币 (G)</th><th class="py-1 pr-2" scope="col">养成倾斜与战术定位</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">路线 1：【是】(和平和解 / 免除自爆)</td><td class="py-1 pr-2">+40 点 (极高)</td><td class="py-1 pr-2">+80 点 (稳健)</td><td class="py-1 pr-2">12,000</td><td class="py-1 pr-2">5,000 G</td><td class="py-1 pr-2">剧情神技导向：规避了危险的自爆死伤，直接获取巨额 SPP，可立即将某项剧情技能连升两阶。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">路线 2：【否】(死战歼灭 / 迎战自爆)</td><td class="py-1 pr-2">+20 点 (基础)</td><td class="py-1 pr-2">+160 点 (超巨额 JP)</td><td class="py-1 pr-2">30,000</td><td class="py-1 pr-2">15,000 G</td><td class="py-1 pr-2">职业战力导向：承受了 5 倍暴走与全员殉爆自爆的高风险回报，全员 AP 瞬间暴涨，推动职业极速升至满级。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">路线 3：【第三解】(战术封印 / 弱化自爆)</td><td class="py-1 pr-2">+30 点 (均衡)</td><td class="py-1 pr-2">+120 点 (充沛)</td><td class="py-1 pr-2">20,000</td><td class="py-1 pr-2">8,000 G</td><td class="py-1 pr-2">智取均衡导向：分身反噬破敌，剧情点与职业点均衡兼得。</td></tr>
              </tbody></table></div>
            <div class="font-bold text-cyan-100 text-[11px]">11.3 真钥匙宝库的二次点数大爆发</div>
            <div class="text-gray-300">若玩家成功识破 4 把伪造钥匙，使用随机抽取的真钥匙【冥玉原质真匙】解开【远古幽冥原质宝库】，系统将在宝库界面发放二次点数大爆发奖励：</div>
            <div class="font-mono text-amber-100">VaultBonus = { SPP: +50, Team_AP: +100, Gold: +20,000 }</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>SPP 额外 +50 点：配合战斗结算收益，足以支撑将任一核心剧情技能（如【克隆】或【预判】）直接突破至 Lv.3 终极质变态！</li>
              <li>全队全员 AP 额外 +100 点：无论出战还是备选角色，均获得 100 AP 的职业点数巨幅注入，瞬间掌握中高阶职业招式。</li>
            </ul>
            <div class="font-bold text-cyan-100 text-[11px]">11.4 队伍分配与结算资格规范</div>
            <div class="text-gray-300">依循项目已有的 BattleRewardHelper 与状态异常限制规则：</div>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>存活参战角色：全额享受 EXP 与 AP 收益；</li>
              <li>阵亡/石化角色：依据项目既有规范（DEFAULT_REWARD_BLOCKING_STATUSES），若战后处于倒地或石化状态未被救赎，无法获得当场 EXP 与 AP（但团队共享的 SPP 剧情点不受个人状态影响，全额入库）；</li>
              <li>后备队伍（Sub-Party）分摊：后备未出战角色享受 50% 的 AP（JP）协同领悟加成（例如结算 160 AP，后备队员各自获得 80 AP），确保多小队轮换体系下的全员同步成长。</li>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.19 §十一 原文照录（§11.1～§11.4，含 mermaid 源码与倾斜矩阵）；上方 §11 卡为台上摘录；不是结算运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
            <div class="font-bold text-amber-200">§3.2 / §3.3 六形态弱点加价</div>
            <div class="flex flex-wrap gap-1.5">
              <button :aria-pressed="skrForm === f.n" v-for="f in skrForms" :key="f.n" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="skrForm === f.n ? 'bg-purple-500 text-white border-purple-400 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="skrForm = f.n">{{ f.n }}. {{ f.name }}</button>
              <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="skrRandomForm">随机变相</button>
            </div>
            <div class="font-mono text-gray-200">{{ skrCurrent.n }}. {{ skrCurrent.name }}：增益 {{ skrCurrent.buff }}（{{ skrCurrent.boost }}）</div>
            <div class="font-mono text-rose-300">加价属性：{{ skrCurrent.weak }} · 加价受伤倍率 {{ skrCurrent.mult }}</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
            <div class="font-bold text-amber-200">§6.2 HP &lt; 20% 绝境超载</div>
            <div class="flex justify-between"><span class="text-gray-400">Boss 当前 HP</span><span class="font-mono text-amber-300">{{ skrHpPct }}%</span></div>
            <input id="boss-tactics-skr-hp-pct" name="boss-tactics-skr-hp-pct" aria-label="Boss 当前 HP" v-model.number="skrHpPct" type="range" min="1" max="100" step="1" class="w-full accent-purple-400 cursor-pointer" />
            <div class="font-mono" :class="skrHpPct < 20 ? 'text-rose-300' : 'text-gray-300'">{{ skrHpPct < 20 ? 'HP < 20%：阶段 3 终末绝境超载，所有属性提升 5 倍（500%）；体型限制分身大阵激活，战斗抉择弹窗开启' : (skrHpPct < 50 ? 'HP 50% ~ 20%：阶段 2 狂骨/死印觉醒' : 'HP 100% ~ 50%：阶段 1 常态交锋，自由随机流转 6 大形态') }}</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs lg:col-span-2" data-vol19-clones>
            <div class="font-bold text-amber-300 text-sm">📖 VOL.19 §7 体型制约分身与伤害隔离（原文展示）</div>
            <div class="text-gray-300">当 Boss 进入 HP &lt; 20% 绝境爆发阶段时，会立刻激活【禁忌分身秘术】。MaxClones = BODY_SIZE_VISUAL_LIMITS[body_size] − 1。</div>
            <div class="overflow-x-auto max-h-56 overflow-y-auto" tabindex="0" role="region" aria-label="首领数据表格：📖 VOL.19 §7 体型制约分身与伤害隔离（原文展示）">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2" scope="col">角色阶段 / 变种</th>
                    <th class="py-1 pr-2" scope="col">body_size</th>
                    <th class="py-1 pr-2" scope="col">高度基准</th>
                    <th class="py-1 pr-2" scope="col">战场最大容纳</th>
                    <th class="py-1 pr-2" scope="col">最多分身</th>
                    <th class="py-1" scope="col">战术分布</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">游荡小骷髅 / 骷髅影卫</td><td class="py-1 pr-2 font-mono text-amber-200">small</td><td class="py-1 pr-2 text-gray-300">88.0 px</td><td class="py-1 pr-2 text-gray-300">10</td><td class="py-1 pr-2 text-amber-200">9</td><td class="py-1 text-gray-300">漫山遍野密集白骨阵</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">标准战灵骷髅 / 敏捷死神</td><td class="py-1 pr-2 font-mono text-amber-200">medium</td><td class="py-1 pr-2 text-gray-300">124.0 px</td><td class="py-1 pr-2 text-gray-300">6</td><td class="py-1 pr-2 text-amber-200">5</td><td class="py-1 text-gray-300">前后交错六芒星阵列</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">高阶骸骨统帅 / 巨镰死神</td><td class="py-1 pr-2 font-mono text-amber-200">large</td><td class="py-1 pr-2 text-gray-300">168.0 px</td><td class="py-1 pr-2 text-gray-300">4</td><td class="py-1 pr-2 text-amber-200">3</td><td class="py-1 text-gray-300">占据敌阵半壁江山</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">巨大化死神（融合姿态）</td><td class="py-1 pr-2 font-mono text-amber-200">giant</td><td class="py-1 pr-2 text-gray-300">220.0 px</td><td class="py-1 pr-2 text-gray-300">3</td><td class="py-1 pr-2 text-amber-200">2</td><td class="py-1 text-gray-300">体型遮蔽天日</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">终极史诗形态（主线关底）</td><td class="py-1 pr-2 font-mono text-amber-200">boss</td><td class="py-1 pr-2 text-gray-300">260.0 px</td><td class="py-1 pr-2 text-gray-300">2</td><td class="py-1 pr-2 text-amber-200">1</td><td class="py-1 text-gray-300">双生死神镜像对称施法</td></tr>
                </tbody>
              </table>
            </div>
            <div class="text-gray-300">§7.2 绝对单向隔离：攻击分身仅扣该分身 HP/临时属性，禁止传导至本体；AOE 中分身与本体各自独立结算。分身生成时复制形态与抗性，最大生命值仅为本体 20%～30%；受击致死即移出目标列表。</div>
            <div class="text-gray-300">§7.3 真假伪装外形一致；高阶预判/心眼可察主分身「魂火律动」；分身受击后属性衰减、攻速下滑可判虚妄分身。</div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §7.1～§7.3 原文展示；下方体型按钮推演仍非战役运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-orange-500/40 space-y-2 lg:col-span-2" data-vol19-rage-clone-originals>
            <div class="font-bold text-orange-200">VOL.19 §六 生命阈值双阶段狂暴机制 与 §七 体型制约分身机制（原文照录）</div>
            <div class="font-bold text-orange-100 text-[11px]">六、生命阈值双阶段狂暴机制</div>
            <div class="text-gray-300">骷髅与死神的生命值变化将触发不可逆的深度暴走狂暴，形成阶梯式的战力爆发：</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：骷髅与死神的生命值变化将触发不可逆的深度暴走狂暴，形成阶梯式的战力爆发：">flowchart LR
    Phase1["阶段 1：常态交锋&lt;br/&gt;HP: 100% ~ 50%&lt;br/&gt;自由随机流转 6 大形态 · 试探与博弈"] --&gt;|HP 跌破 50%| Phase2["阶段 2：狂骨/死印觉醒&lt;br/&gt;HP: 50% ~ 20%&lt;br/&gt;全属性提升 30%~50% · 召唤与中阶魔法"]
    Phase2 --&gt;|HP 跌破 20%| Phase3["阶段 3：终末绝境超载&lt;br/&gt;HP &lt; 20%&lt;br/&gt;所有属性提升 5 倍 (500%)！&lt;br/&gt;体型限制分身大阵激活 · 战斗抉择弹窗开启"]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">6.1 HP &lt; 50%：属性强化觉醒</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>触发判定：Boss 当前生命值首次满足 CurrentHP ≤ MaxHP × 0.5。</li>
              <li>状态演出：全场音效突变，播放骨骼重组轰鸣声（骷髅）或深渊死钟长鸣（死神），身周附带血色战意光环。</li>
              <li>属性提升：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>基础物攻、物防、魔攻、魔防全面提升 35%；</li>
                <li>行动速度提升 25%，形态随机切换冷却回合缩短为 0（允许每回合变身）；</li>
                <li>激活往昔 Boss 亡魂召徕与高阶商店魔法连发（二连咏唱）。</li>
              </ul>
            </ul>
            <div class="font-bold text-cyan-100 text-[11px]">6.2 HP &lt; 20%：5 倍属性绝境爆发</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>触发判定：Boss 当前生命值首次满足 CurrentHP &lt; MaxHP × 0.2。</li>
              <li>核心规则：所有核心战斗属性瞬间提升 5 倍（500%）！</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>Attack = BaseAttack × 5.0</li>
                <li>Defense = BaseDefense × 5.0</li>
                <li>MagicAttack = BaseMagicAttack × 5.0</li>
                <li>MagicDefense = BaseMagicDefense × 5.0</li>
                <li>Speed = BaseSpeed × 2.0（速度做平滑限制，避免敌方单方面持续无间断走条）。</li>
              </ul>
              <li>绝境压迫感：普攻足以击穿非防守角色护甲，魔法招式具备全队濒死威胁；此时唯有利用对应随机形态的弱点加价机制（2.5x ~ 3.0x）、剧情技能或战中抉择方能化险为夷。</li>
            </ul>
            <div class="font-bold text-orange-100 text-[11px]">七、体型制约分身机制与绝对伤害隔离</div>
            <div class="text-gray-300">当 Boss 进入 HP &lt; 20% 绝境爆发阶段时，会立刻激活【禁忌分身秘术】。</div>
            <div class="font-bold text-cyan-100 text-[11px]">7.1 体型规格（Body Size）与分身上限算法</div>
            <div class="text-gray-300">分身制造并非无止境的画面堆叠，必须严格依循实体模型体型（Body Size）与战场排布网格的物理容量进行限制。本项目沿用底层已有的 BODY_SIZE_VISUAL_LIMITS 约束契约：</div>
            <div class="font-mono text-amber-100">MaxClones = BODY_SIZE_VISUAL_LIMITS[body_size] - 1</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：MaxClones = BODY_SIZE_VISUAL_LIMITS[body_size] - 1"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">角色阶段 / 变种</th><th class="py-1 pr-2" scope="col">设定体型类别 (body_size)</th><th class="py-1 pr-2" scope="col">单体视觉高度基准</th><th class="py-1 pr-2" scope="col">战场最大容纳总数</th><th class="py-1 pr-2" scope="col">最多可制造分身数</th><th class="py-1 pr-2" scope="col">战术分布形态说明</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">游荡小骷髅 / 骷髅影卫</td><td class="py-1 pr-2">small</td><td class="py-1 pr-2">88.0 px</td><td class="py-1 pr-2">10</td><td class="py-1 pr-2">9 个分身</td><td class="py-1 pr-2">漫山遍野的密集白骨阵，极难快速找出真身</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">标准战灵骷髅 / 敏捷死神</td><td class="py-1 pr-2">medium</td><td class="py-1 pr-2">124.0 px</td><td class="py-1 pr-2">6</td><td class="py-1 pr-2">5 个分身</td><td class="py-1 pr-2">呈前后交错六芒星阵列站位，均衡护卫本体</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">高阶骸骨统帅 / 巨镰死神</td><td class="py-1 pr-2">large</td><td class="py-1 pr-2">168.0 px</td><td class="py-1 pr-2">4</td><td class="py-1 pr-2">3 个分身</td><td class="py-1 pr-2">占据敌阵半壁江山，极具威慑力与压制感</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">巨大化死神（融合姿态）</td><td class="py-1 pr-2">giant</td><td class="py-1 pr-2">220.0 px</td><td class="py-1 pr-2">3</td><td class="py-1 pr-2">2 个分身</td><td class="py-1 pr-2">体型遮蔽天日，战场空位仅容 2 个分身共存</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">终极史诗形态（主线关底）</td><td class="py-1 pr-2">boss</td><td class="py-1 pr-2">260.0 px</td><td class="py-1 pr-2">2</td><td class="py-1 pr-2">1 个分身</td><td class="py-1 pr-2">双生死神镜像，彼此对称施法，压迫感极致</td></tr>
              </tbody></table></div>
            <div class="font-bold text-cyan-100 text-[11px]">7.2 分身与主分身（本体）伤害隔离法则</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：7.2 分身与主分身（本体）伤害隔离法则">flowchart TD
    PlayerAtk[主角团队发起攻击] --&gt; TargetCheck{攻击目标判定}
    TargetCheck --&gt;|目标为: 分身 (Clone)| CloneHit[命中分身]
    TargetCheck --&gt;|目标为: 主分身/本体 (Original)| BodyHit[命中本体]

    CloneHit --&gt; DmgClone[扣除该分身当前血量/属性]
    DmgClone --&gt; CheckDead{分身 HP &lt;= 0?}
    CheckDead --&gt;|是| DestroyClone[分身溃散破碎消亡]
    CheckDead --&gt;|否| Remain[分身属性衰减但仍存活]
    DmgClone -.-&gt;|绝对物理隔离! 0 伤害传导| SafeBody[主分身本体 HP 与属性毫发无损!]

    BodyHit --&gt; DmgBody[真实扣除 Boss 核心总血量!]
    DmgBody --&gt; BossDefeatCheck{Boss HP &lt;= 0?}
    BossDefeatCheck --&gt;|是| Victory[Boss 彻底被击溃 进入自爆阶段]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>绝对单向隔离原则：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>主角攻击分身时，仅扣除被击中分身自身的 HP 与临时属性；</li>
                <li>绝对禁止任何将分身伤害传导、溅射或折算至主分身（本体）的逻辑。主分身的生命槽不会因此减少哪怕 1 点 HP。</li>
              </ul>
              <li>全屏/群攻技能（AOE）结算规则：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>当主角施放群体攻击魔法或大范围斩击时，所有被卷入的分身与本体各自独立跑伤害结算判定；</li>
                <li>分身承受其应受的群攻伤害，本体承受其应受的群攻伤害，两者数值互不相干、互不干涉。</li>
              </ul>
              <li>分身属性继承规范：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>分身生成时复制本体当前的形态与抗性，但分身的最大生命值仅为本体的 20% ～ 30%；</li>
                <li>分身受击致死后即刻化为骨粉/黑烟散去，移出战场目标列表。</li>
              </ul>
            </ol>
            <div class="font-bold text-cyan-100 text-[11px]">7.3 分身战术行为与真假识别博弈</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>真假伪装：分身与主分身在外形、名字、动作上完全一致，防止玩家单纯通过肉眼一眼识破；</li>
              <li>破绽感知机制：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>行动条与预判：拥有高阶【预判】剧情技能或心眼状态的角色，可观察到主分身带有极细微的“魂火律动”标识；</li>
                <li>属性削弱战术：分身受到攻击后属性会衰减，若一个目标受击后攻速明显下滑，则玩家可判定其为虚妄分身。</li>
              </ul>
            </ul>
            <div class="text-[10px] text-gray-500">按 VOL.19 §六 / §七 原文照录（含 mermaid 源码）；台上 §6、§7 卡为摘录；不是可运行的战斗结算。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-cyan-500/40 space-y-2 lg:col-span-2" data-vol19-diagrams>
            <div class="font-bold text-cyan-200">VOL.19 各节示意图与流程图（原文照录）</div>
            <div class="font-bold text-cyan-100 text-[11px]">§3.1 六大形态关系图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§3.1 六大形态关系图">flowchart TD
    Default["【形态 0：默认形态（均质平衡态）】&lt;br/&gt;全属性均等 · 无明显短板亦无额外属性偏向"] 
    Default &lt;--&gt; Form1["【形态 1：火之形态 (Pyre Form)】&lt;br/&gt;烈焰骸骨 / 狱火镰刃"]
    Default &lt;--&gt; Form2["【形态 2：水之形态 (Abyssal Form)】&lt;br/&gt;冥水幽骨 / 霜渊死神"]
    Default &lt;--&gt; Form3["【形态 3：风雷形态 (Storm Form)】&lt;br/&gt;迅疾疾风 / 雷霆骨刃"]
    Default &lt;--&gt; Form4["【形态 4：大地形态 (Geode Form)】&lt;br/&gt;坚岩骨盾 / 重力死神"]
    Default &lt;--&gt; Form5["【形态 5：幽暗形态 (Erebus Form)】&lt;br/&gt;暗影骨刺 / 虚无死神"]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§3.2 随机变相流转图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§3.2 随机变相流转图">flowchart LR
    TriggerCheck{变相触发契机} --&gt;|开战初始/行动轮次/受击阈值| RollPhase[🎲 随机形态抽取器: roll_random_form]
    RollPhase --&gt; ExcludeCurrent[从 6 大形态候选池中排除当前形态]
    ExcludeCurrent --&gt; PickRandom[等概率均匀随机抽取新形态 (1/5)]
    PickRandom --&gt; ApplyShift[更新立绘滤镜/粒子特效/属性增益]
    ApplyShift --&gt; RefreshTax[即刻刷新对应属性防御与弱点加价]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§4.1 深渊召徕池关系图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§4.1 深渊召徕池关系图">flowchart TD
    SummonSkill["【召徕权柄】&lt;br/&gt;冥门大开 / 因果回响"] --&gt; PoolA["【从者自身池 (Self &amp; Minions)】&lt;br/&gt;骷髅刀客、白骨护卫、暗影镰灵、飞颅幽火"]
    SummonSkill --&gt; PoolB["【全图鉴常规魔物池 (Normal Bestiary)】&lt;br/&gt;徘徊黑铁骷髅、荒野毒狼、石化蜥蜴、深海鱼人、帝国斥候等"]
    SummonSkill --&gt; PoolC["【往昔英灵/既往 Boss 亡魂池 (Defeated Bosses)】&lt;br/&gt;加兰 (Garland)、阿斯托斯 (Astos)、海盗船长、熔岩巨兽等往昔宿敌"]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§六 生命阈值双阶段狂暴图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§六 生命阈值双阶段狂暴图">flowchart LR
    Phase1["阶段 1：常态交锋&lt;br/&gt;HP: 100% ~ 50%&lt;br/&gt;自由随机流转 6 大形态 · 试探与博弈"] --&gt;|HP 跌破 50%| Phase2["阶段 2：狂骨/死印觉醒&lt;br/&gt;HP: 50% ~ 20%&lt;br/&gt;全属性提升 30%~50% · 召唤与中阶魔法"]
    Phase2 --&gt;|HP 跌破 20%| Phase3["阶段 3：终末绝境超载&lt;br/&gt;HP &lt; 20%&lt;br/&gt;所有属性提升 5 倍 (500%)！&lt;br/&gt;体型限制分身大阵激活 · 战斗抉择弹窗开启"]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§7.2 分身与本体伤害隔离流程图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§7.2 分身与本体伤害隔离流程图">flowchart TD
    PlayerAtk[主角团队发起攻击] --&gt; TargetCheck{攻击目标判定}
    TargetCheck --&gt;|目标为: 分身 (Clone)| CloneHit[命中分身]
    TargetCheck --&gt;|目标为: 主分身/本体 (Original)| BodyHit[命中本体]

    CloneHit --&gt; DmgClone[扣除该分身当前血量/属性]
    DmgClone --&gt; CheckDead{分身 HP &lt;= 0?}
    CheckDead --&gt;|是| DestroyClone[分身溃散破碎消亡]
    CheckDead --&gt;|否| Remain[分身属性衰减但仍存活]
    DmgClone -.-&gt;|绝对物理隔离! 0 伤害传导| SafeBody[主分身本体 HP 与属性毫发无损!]

    BodyHit --&gt; DmgBody[真实扣除 Boss 核心总血量!]
    DmgBody --&gt; BossDefeatCheck{Boss HP &lt;= 0?}
    BossDefeatCheck --&gt;|是| Victory[Boss 彻底被击溃 进入自爆阶段]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§8.1 自爆触发与结算流程图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§8.1 自爆触发与结算流程图">flowchart TD
    BossDying[Boss HP 归零 / 触发致命一击] --&gt; CheckChoice{是否为和解抉择【是】?}
    CheckChoice --&gt;|是| PeacefulEnd[和平化解: 魂火熄灭, 不触发自爆!]
    CheckChoice --&gt;|否: 武力击杀/选项【否】| TriggerExplode[💥 触发亡语绝杀: 临界殉爆!]
    
    TriggerExplode --&gt; ScanParty[遍历我方全员状态]
    ScanParty --&gt; HeroFilter{成员是否存活 (HP &gt; 0)?}
    HeroFilter --&gt;|已倒地/死亡| Immune[已阵亡成员不受二次伤害]
    HeroFilter --&gt;|存活中 (Alive)| ApplyDamage[强制施加全屏殉爆巨额真实伤害!]
    
    ApplyDamage --&gt; WipeCheck{我方全员是否在此刻全部阵亡?}
    WipeCheck --&gt;|是: 团灭| Defeat[⚠️ 同归于尽! 战斗判定战败 Game Over]
    WipeCheck --&gt;|否: 仍有人存活| FinalVictory[🎉 险胜! 进入胜利结算与战利品发放]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§9.2 三项决策分支示意图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§9.2 三项决策分支示意图">+--------------------------------------------------------------------------+
|  【幽冥契约之问】                                                         |
|  骷髅/死神：“生者啊……跨越万千骸骨至此，你所追求的终点，究竟是拯救还是毁灭？  |
|  吾之骨刃已碎，魂火将熄。现在，立下你的抉择：”                             |
|                                                                          |
|   [ 选项 A：【是】 缔结幽冥誓约，收纳残魂（宽恕与救赎 · 免除自爆） ]        |
|   [ 选项 B：【否】 拒绝邪祟蛊惑，彻底挥剑斩灭（斩绝与正义 · 迎战自爆） ]    |
|   [ 选项 C：【特殊/置之不理】 以魂为镜，封入魂晶化为战力（第三方收服/封印）]   |
+--------------------------------------------------------------------------+</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§10.1 三大掉落类别关系图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§10.1 三大掉落类别关系图">flowchart LR
    VictoryLoot[Boss 战利品结算] --&gt; CatA[【第一类：剧情信物】&lt;br/&gt;死生引渡灵石 / 不朽圣骨 / 冥界路标]
    VictoryLoot --&gt; CatB[【第二类：高阶锻造材料】&lt;br/&gt;幽冥骨尘 / 死神灵魄残片 / 深渊秘银 / 虚无结晶]
    VictoryLoot --&gt; CatC[【第三类：动态五匙之谜】&lt;br/&gt;获得 5 把古墓钥匙&lt;br/&gt;🎲 4 假 1 真完全随机决定!]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§10.2 五匙随机洗牌流程图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§10.2 五匙随机洗牌流程图">flowchart TD
    StartGen[触发掉落生成] --&gt; SlotPool["准备 5 个钥匙槽位 [Slot 0, 1, 2, 3, 4]"]
    SlotPool --&gt; RandomPick["🎲 随机抽取真钥匙槽位: true_index = randi() % 5"]
    RandomPick --&gt; AssignTrue["将 Slot[true_index] 标记为【真钥匙】&lt;br/&gt;动态注入: 双蛇衔尾骨纹与冰凉彻骨暗语"]
    RandomPick --&gt; AssignFakes["将其余 4 个 Slot 标记为【假钥匙】&lt;br/&gt;动态随机赋予: 镀金轻浮/血腥发烫/微雕符文/虚无幻影陷阱特征"]
    AssignTrue &amp; AssignFakes --&gt; PackItems[打包发放进玩家背包]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§10.4 假钥匙误用惩罚流程图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§10.4 假钥匙误用惩罚流程图">flowchart TD
    PlayerUnlock[玩家在古墓主门选择消耗 1 把钥匙] --&gt; CheckAuthenticity{该钥匙是否为当前随机生成的真钥匙?}
    CheckAuthenticity --&gt;|是: 真钥匙| SuccessUnlock[✨ 机关顺畅转动! 宝库主门缓缓开启, 获得传世神兵与秘宝]
    CheckAuthenticity --&gt;|否: 假钥匙| TriggerTrap[⚠️ 锁芯卡死! 触发古墓自卫防爆陷阱]

    TriggerTrap --&gt; TrapResult1[1. 剧毒尸气/毒液喷射: 全队扣除 35% HP 并附加持续猛毒]
    TriggerTrap --&gt; TrapResult2[2. 唤醒伏兵: 墓穴两侧跳出 2 具精英黑铁骷髅展开突袭战]
    TriggerTrap --&gt; TrapResult3[3. 道具损坏: 该假钥匙当场折断碎裂, 化为废品骨渣]</pre>
            <div class="font-bold text-cyan-100 text-[11px]">§11.1 养成资源结算关系图</div>
            <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：§11.1 养成资源结算关系图">flowchart LR
    BossClear[Boss 结算与宝库开启] --&gt; SPP["【SPP (Story Skill Point) 剧情技能点】&lt;br/&gt;用于解锁和升级 6 大剧情技能 (克隆/预判/削减等)&lt;br/&gt;专属于高阶 Boss 战与史诗抉择的战略点数"]
    BossClear --&gt; AP["【AP (Ability Point) / 经典 JP 职业点数】&lt;br/&gt;底层的 ap 字段 (即经典 JRPG/FF 的 Job Points)&lt;br/&gt;全队职业升级 (1~20级) 及被动特技树学习货币"]
    BossClear --&gt; EXP["【EXP 经验值】&lt;br/&gt;提升角色基础等级 (Base Level 1~170+)"]
    BossClear --&gt; Gold["【Gold (G) 流通金币】&lt;br/&gt;购买城邦物资、高级消耗品与黑市军备"]</pre>
            <div class="text-[10px] text-gray-500">按 VOL.19 §3.1、§3.2、§4.1、§六、§7.2、§8.1、§9.2、§10.1、§10.2、§10.4、§11.1 原文照录图示源码（mermaid 或 ASCII 示意）；§13 GDScript 草案不在此展示。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-lime-500/40 space-y-2 lg:col-span-2" data-vol19-choice-matrices-original>
            <div class="font-bold text-lime-200">VOL.19 §九 三项分支结算矩阵表与 §11.2 三大抉择路线点数产出倾斜矩阵表（原文展示）</div>
            <div class="font-bold text-lime-100 text-[11px]">三项分支结算矩阵表</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：三项分支结算矩阵表">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">抉择分支</th>
                    <th class="py-1 pr-2" scope="col">核心语义</th>
                    <th class="py-1 pr-2" scope="col">战斗内即时收益与战局变化</th>
                    <th class="py-1 pr-2" scope="col">自爆结算与战利品</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">选项 1：【是】(Yes / 缔结契约 / 宽恕救赎)</td>
                    <td class="py-1 pr-2">认可对方的守望使命，选择以柔和之道平息暴怒</td>
                    <td class="py-1 pr-2">• Boss 立即解除 5 倍暴走与全部实体分身/召唤物；• 战斗提前结束并判定“和解胜利”；• 我方全员受到【幽冥祝福】，战后恢复 50% HP/MP。</td>
                    <td class="py-1 pr-2">• 免除自爆：完全不触发亡语殉爆；• 专属掉落：剧情钥匙【死生引渡灵石】；• NPC 状态：在本地图退回友善 NPC 状态，开启高阶法术兑换。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">选项 2：【否】(No / 拒绝妥协 / 彻底斩杀)</td>
                    <td class="py-1 pr-2">彻底否定其理念，坚守主角誓约，以纯粹武力决胜</td>
                    <td class="py-1 pr-2">• Boss 暴走形态不解除，全属性保持 5 倍狂暴；• 但 Boss 因心智动摇产生破绽，所有弱点加价惩罚由 2.5x 提升至 4.0x；• 需继续战斗将其剩余 HP 彻底清零。</td>
                    <td class="py-1 pr-2">• 必定自爆：击杀瞬间全员承受全屏殉爆，存活方算胜；• 专属掉落：顶级战利品【死神绝望之镰】或【骸骨统帅战铠】；• NPC 状态：角色彻底灰飞烟灭。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">选项 3：【第三解】(Neutral / 破阵封印 / 夺魂)</td>
                    <td class="py-1 pr-2">不被善恶说辞绑架，以冷静的策略封印其力量源泉</td>
                    <td class="py-1 pr-2">• 战场所有分身瞬间石化并转为可被利用的掩体或炸弹，对主分身造成最大 HP 15% 的真实反噬伤害；• 主分身属性强化倍率由 5 倍削减为 2 倍。</td>
                    <td class="py-1 pr-2">• 弱化自爆：自爆伤害削减 60%；• 专属掉落：解锁专属召唤物/剧情技能秘典【魂影分身】；• NPC 状态：角色化为沉默的守护魂灯。</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="font-bold text-lime-100 text-[11px]">§11.2 三大抉择路线的点数产出倾斜矩阵表</div>
            <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§11.2 三大抉择路线的点数产出倾斜矩阵表">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700">
                    <th class="py-1 pr-2" scope="col">抉择路线</th>
                    <th class="py-1 pr-2" scope="col">战后结算 SPP (剧情点)</th>
                    <th class="py-1 pr-2" scope="col">战后结算 AP (即 JP 职业点)</th>
                    <th class="py-1 pr-2" scope="col">战后结算 EXP</th>
                    <th class="py-1 pr-2" scope="col">战后结算金币 (G)</th>
                    <th class="py-1 pr-2" scope="col">养成倾斜与战术定位</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">路线 1：【是】(和平和解 / 免除自爆)</td>
                    <td class="py-1 pr-2">+40 点 (极高)</td>
                    <td class="py-1 pr-2">+80 点 (稳健)</td>
                    <td class="py-1 pr-2">12,000</td>
                    <td class="py-1 pr-2">5,000 G</td>
                    <td class="py-1 pr-2">剧情神技导向：规避了危险的自爆死伤，直接获取巨额 SPP，可立即将某项剧情技能连升两阶。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">路线 2：【否】(死战歼灭 / 迎战自爆)</td>
                    <td class="py-1 pr-2">+20 点 (基础)</td>
                    <td class="py-1 pr-2">+160 点 (超巨额 JP)</td>
                    <td class="py-1 pr-2">30,000</td>
                    <td class="py-1 pr-2">15,000 G</td>
                    <td class="py-1 pr-2">职业战力导向：承受了 5 倍暴走与全员殉爆自爆的高风险回报，全员 AP 瞬间暴涨，推动职业极速升至满级。</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">路线 3：【第三解】(战术封印 / 弱化自爆)</td>
                    <td class="py-1 pr-2">+30 点 (均衡)</td>
                    <td class="py-1 pr-2">+120 点 (充沛)</td>
                    <td class="py-1 pr-2">20,000</td>
                    <td class="py-1 pr-2">8,000 G</td>
                    <td class="py-1 pr-2">智取均衡导向：分身反噬破敌，剧情点与职业点均衡兼得。</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.19 §九 三项分支结算矩阵表与 §11.2 原文展示；上方抉择表与点数表是台上摘录，本卡照录原文；不是真实结算发奖。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
            <div class="font-bold text-amber-200">§7.1 / §7.2 体型分身上限与伤害隔离</div>
            <div class="flex flex-wrap gap-1.5">
              <button :aria-pressed="skrSize === b.size" v-for="b in skrSizes" :key="b.size" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :class="skrSize === b.size ? 'bg-purple-500 text-white border-purple-400 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="skrSize = b.size; skrCloneMsg = ''">{{ b.size }}</button>
            </div>
            <div class="font-mono text-gray-200">{{ skrCurrentSize.who }}（{{ skrSize }}）：战场最大容纳 {{ skrCurrentSize.total }}，最多可制造 {{ skrCurrentSize.clones }} 个分身</div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="skrCloneMsg = '命中分身：仅扣除该分身自身的 HP 与临时属性；绝对隔离，主分身本体 HP 与属性毫发无损（0 伤害传导）'">攻击分身</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="skrCloneMsg = '命中本体：真实扣除 Boss 核心总血量'">攻击本体</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="skrCloneMsg = '群体攻击：分身与本体各自独立结算，分身承受其应受的群攻伤害，本体承受其应受的群攻伤害，互不相干'">群体攻击</button>
            </div>
            <div v-if="skrCloneMsg" class="font-mono text-cyan-200">{{ skrCloneMsg }}</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
            <div class="font-bold text-amber-200">§10.2 五匙动态随机洗牌（4 假 1 真）</div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="skrShuffleKeys">掉落生成 / 重新洗牌</button>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <button :aria-pressed="skrKeyPicked === k - 1" v-for="k in 5" :key="k" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :disabled="skrTrueKey < 0" :class="skrKeyPicked === k - 1 ? (skrTrueKey === k - 1 ? 'border-emerald-400 bg-emerald-500/30 text-emerald-100' : 'border-rose-400 bg-rose-500/30 text-rose-100') : 'border-slate-700 bg-slate-950 text-gray-300'" @click="skrKeyPicked = k - 1">Slot {{ k - 1 }}</button>
            </div>
            <div class="font-mono text-gray-200">{{ skrTrueKey < 0 ? '尚未生成' : (skrKeyPicked < 0 ? '已洗牌：真钥匙槽位 true_index 已随机，点击一把钥匙查看' : (skrKeyPicked === skrTrueKey ? 'Slot ' + skrKeyPicked + '：真钥匙 · 触感冰凉彻骨，正面刻有双蛇衔尾骨纹' : 'Slot ' + skrKeyPicked + '：假钥匙（陷阱）')) }}</div>
            <div class="text-[10px] text-gray-500">每次洗牌 true_index 重新随机（读档或重战也会重新随机）。假钥匙的外观特征文档只列类别，不在此分配。展示台不是战斗或掉落运行时。</div>
          </div>
        </div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-core-bosses>
        <div class="font-bold text-orange-300 text-sm">📖 VOL.03 §1 核心首领机制节选（原文展示）</div>
        <div class="space-y-1 text-xs" data-vol03-core-intro-original>
          <div class="font-bold text-cyan-100 text-[11px]">VOL.03 §1 核心首领机制与阶段战役全解导语（原文照录）</div>
          <div class="text-gray-300">本白皮书统一规范了游戏全流程 14 场核心战役的阶段转换（Phase Shift）、反击机制、伤害公式与克制要诀：</div>
        </div>
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-2">
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.1 翼龙幼龙 — 风之神殿</div>
            <div class="text-gray-300">开翼：物理防御低，单体爪击与风刃。闭翼：物/魔防提升 1000%，受击必触发「爪击风暴」反击。战术：闭翼时防御或喝药，开翼后集火弱点火魔法与重击。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.2 海兽卡鲁拉博斯 — 托尔纳运河</div>
            <div class="text-gray-300">高水属性吸收；周期性「尾针缠绕」（触电麻痹）与「水流大喷射」。雷属性 3 倍弱点；雷电术与雷之魔法剑可在 2 回合内破防击溃。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.3 液态火焰 — 卡尔纳克蒸汽火力船</div>
            <div class="text-gray-300">人形→（物理）手掌形（高物防+Reflect）→龙卷形（防御归零、受击反击）；冰属性全面克制，冰攻击使龙卷必定回人形。</div>
          </div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §1.1～§1.3 原文展示；下方 BOS-AC 推演仍是交互沙盘，二者对照。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs" data-vol03-core-bosses-late>
        <div class="font-bold text-rose-300 text-sm">📖 VOL.03 §1.4～§1.6 核心首领机制续（原文展示）</div>
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-2">
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.4 原型防卫者 — 朗卡浮空遗迹</div>
            <div class="text-gray-300">五形态：风→黄沙地→火→冰→不死复活。每转形态清 Debuff 并改弱点/吸收；最终形态免疫常规异常，全屏灼热吐息。靠圣属性白魔法与药师生体突破斩杀。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.5 艾克斯德斯 — 第二世界城堡</div>
            <div class="text-gray-300">阶段一魔人：真空波（即死/狂暴）与三级火/冰/雷。阶段二 HP&lt;30%：连续魔 Dualcast 或黑洞放逐队员。战术：卡邦库尔全队反射弹回高阶法术。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§1.6 新艾克斯德斯 — 终焉虚无核心</div>
            <div class="text-gray-300">四部位：右上魔法（Meteor/Flare）、左上物理、右下异常（三角封印）、左下虚无（Grand Cross）。全员缎带免疫异常；乱打+魔法剑核爆或二刀流优先集火左下。</div>
          </div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §1.4～§1.6 原文展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-core-bosses-original>
        <div class="font-bold text-orange-300 text-sm">VOL.03 §1.1～§1.6 核心首领机制（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">1.1 翼龙幼龙 (Wing Raptor) — 风之神殿</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>阶段转换机制：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>开翼形态（Open Wings）：物理防御低，受到攻击正常受创。主要释放单体爪击与风刃。</li>
            <li>闭翼形态（Closed Wings）：展开双翼包裹躯体，物理/魔法防御提升 1000%，任何受到攻击均会触发必杀反击“爪击风暴”（Claw Storm）反噬打残攻击者。</li>
          </ul>
          </li>
          <li>战术破法：闭翼形态全员执行“防御”或喝药，待其展开双翼后集火弱点火魔法与重击。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">1.2 海兽卡鲁拉博斯 (Karlabos) — 托尔纳运河</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>战术机制：拥有高水属性吸收，周期性施展“尾针缠绕”（触电麻痹状态）与“水流大喷射”。</li>
          <li>雷电弱点：雷属性受到 3 倍弱点伤害。黑魔法师雷电术（Thunder）与雷之魔法剑可在 2 回合内将其破防击溃。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">1.3 液态火焰 (Liquid Flame) — 卡尔纳克蒸汽火力船</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>三形态轮转机制：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>人形（Human Form）：施展单体强力火拳；受到物理攻击后概率变为手掌形。</li>
            <li>手掌形（Hand Form）：物理防御极高，常驻反射魔法（Reflect），施展“指火点燃”与“治疗自身”；受到攻击后变为龙卷形。</li>
            <li>龙卷形（Tornado Form）：防御归零，但受到攻击必反击“吸血”或全体火炎风暴；受到冰属性攻击必定切换回人形。</li>
          </ul>
          </li>
          <li>战术破法：冰属性（Blizzard）全面克制，手掌形态使用无视反射的时空魔法或物理技能，龙卷形态立刻以冰魔法制导。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">1.4 原型防卫者 (Archeoaevis) — 朗卡浮空遗迹</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>五形态属性连击：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>Form 1 (风属性) -&gt; Form 2 (黄沙地属性) -&gt; Form 3 (火属性) -&gt; Form 4 (冰属性) -&gt; Form 5 (不死复活形态)。</li>
            <li>每转换一次形态，清除所有弱化 Debuff，并改变弱点与吸收属性。</li>
            <li>最终复活形态免疫一切常规异常，施展全屏“灼热吐息”。需依靠圣属性白魔法与药师生体突破快速斩杀。</li>
          </ul>
          </li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">1.5 艾克斯德斯 (Exdeath) — 第二世界城堡决战</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>阶段一（魔人形态）：常驻“真空波”（即死/狂暴附带），周期性施展四属性高阶魔法（三级火/冰/雷）。</li>
          <li>阶段二（虚无召唤形态，HP &lt; 30%）：蓄力“连续魔”（Dualcast），一回合打出两次终极魔法或施展“黑洞”直接放逐一名队员离开战场。</li>
          <li>战术克制：必须装备卡邦库尔（Carbuncle）赋予全队反射结界，将魔王的高阶法术全额弹回。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">1.6 新艾克斯德斯 (Neo Exdeath) — 终焉虚无核心</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>四部位多目标独立判定：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>右上部位（魔法核心）：施展流星群（Meteor）、至高核爆（Flare）。</li>
            <li>左上部位（物理核心）：施展真空裂斩、狂暴冲击。</li>
            <li>右下部位（异常核心）：施展三角封印（即死/石化/缩小）、大震荡。</li>
            <li>左下部位（虚无核心）：施展终极湮灭光束“Grand Cross”（全宇宙随机赋予全员混乱/石化/盲目/濒死等致命状态）。</li>
          </ul>
          </li>
          <li>战术制胜法：全员必须配备“缎带”（Ribbon）完全免疫状态异常；利用游侠“乱打”（Rapid Fire）配合魔法剑核爆或二刀流，优先集火摧毁施展 Grand Cross 的下部位。</li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.03 §1.1～§1.6 原文照录；上方两张卡为台上摘录。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol03-gilgamesh>
        <div class="font-bold text-amber-300 text-sm">⚔️ VOL.03 §2 吉尔伽美什宿命战役全录（原文展示）</div>
        <div class="text-gray-300">传奇武人吉尔伽美什是横跨全流程的关键战术宿命对手，贯穿 8 次战役：</div>
        <div class="overflow-x-auto max-h-72 overflow-y-auto" tabindex="0" role="region" aria-label="首领数据表格：传奇武人吉尔伽美什是横跨全流程的关键战术宿命对手，贯穿 8 次战役：">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-amber-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                <th class="py-1 pr-2" scope="col">战役场次</th>
                <th class="py-1 pr-2" scope="col">遭遇地点</th>
                <th class="py-1 pr-2" scope="col">核心机制与台词演出</th>
                <th class="py-1" scope="col">关键掉落与偷盗秘宝</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第一战</td>
                <td class="py-1 pr-2 text-gray-300">卡尔纳克地牢阻击</td>
                <td class="py-1 pr-2 text-gray-300">初次试探，HP 扣减 50% 后逃跑</td>
                <td class="py-1 text-gray-300">偷盗：源氏之护手（Genji Glove）</td>
              </tr>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第二战</td>
                <td class="py-1 pr-2 text-gray-300">大桥之战 (Big Bridge)</td>
                <td class="py-1 pr-2 text-gray-300">战意激昂，半血触发“金刚不坏”四重增益（加速/物防/魔防/加速）</td>
                <td class="py-1 text-gray-300">偷盗：英雄之药；BGM《决战在即之大桥》名曲</td>
              </tr>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第三战</td>
                <td class="py-1 pr-2 text-gray-300">泽萨舰队袭击船舷</td>
                <td class="py-1 pr-2 text-gray-300">召唤助手“恩奇都”（Enkidu）协同攻击，风与白魔法互助</td>
                <td class="py-1 text-gray-300">偷盗：源氏之盔（Genji Helm）</td>
              </tr>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第四战</td>
                <td class="py-1 pr-2 text-gray-300">艾克斯德斯要塞 8 楼</td>
                <td class="py-1 pr-2 text-gray-300">伪石中剑事件！拔出“Excalipoor”砍向主角仅造成 1 点伤害，被艾克斯德斯放逐次元裂隙</td>
                <td class="py-1 text-gray-300">掉落：伪石中剑 Excalipoor</td>
              </tr>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第五战</td>
                <td class="py-1 pr-2 text-gray-300">次元之隙 钟楼</td>
                <td class="py-1 pr-2 text-gray-300">与主角化敌为友前夕的切磋，展示剑舞与跳跃</td>
                <td class="py-1 text-gray-300">偷盗：源氏之盾（Genji Shield）</td>
              </tr>
              <tr class="border-b border-slate-800/80 align-top">
                <td class="py-1 pr-2 text-white whitespace-nowrap">第六战 (决战)</td>
                <td class="py-1 pr-2 text-gray-300">虚无深渊魔王护法战</td>
                <td class="py-1 pr-2 text-gray-300">宿命自爆救主！当主角面对不可战胜的死灵法师时，吉尔伽美什突入战场，自爆同归于尽破除结界</td>
                <td class="py-1 text-gray-300">偷盗：源氏之铠（Genji Armor，凑齐源氏四件套）</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §2 原文展示；表内六场与文首「8 次」口径以白皮书为准，本卡不补写未列出的场次。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol03-superboss>
        <div class="font-bold text-fuchsia-300 text-sm">🐉 VOL.03 §3 至尊超级隐藏首领（原文展示）</div>
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-2">
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§3.1 欧米茄 (Omega)</div>
            <div class="text-gray-300">物理防御 254，魔法防御 150，常驻反射结界。每回合行动 2 次；首回合波动炮按全员最大 HP 50% 真实伤害并剧毒。受物理必反击火箭飞拳（濒死混乱）；受雷电以外魔法反击核爆。</div>
            <div class="text-gray-400">解法：火焰之戒吸火；爱之歌或诱导停止；二刀流魔法剑·雷电乱打穿甲斩杀。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§3.2 神龙 (Shinryu)</div>
            <div class="text-gray-300">开局先制全屏大海啸 7000~8000 水属性伤害。后续吹雪、原子射线、毒气吐息与轮盘赌（即死）。</div>
            <div class="text-gray-400">解法：入场前全员珊瑚之戒将大海啸转为生命吸收；龙骑士飞龙神枪（对龙 3 倍）配合龙剑与狂暴战斧。必掉诸神之黄昏（Ragnarok）。</div>
          </div>
          <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">§3.3 八岐大蛇 (Yamata-no-Orochi)</div>
            <div class="text-gray-300">八头轮流苏醒：火、冰、雷、毒、地、风、光、暗。当前头颅赋本体对应属性 100% 吸收，对对极属性 4 倍弱点。须按属性轮转矩阵逐一破头。</div>
          </div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §3.1～§3.3 原文展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol03-superboss-original>
        <div class="font-bold text-fuchsia-300 text-sm">VOL.03 §3 至尊超级隐藏首领（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">3. 至尊超级隐藏首领 (Superboss Encounters)</div>
        <div class="font-bold text-cyan-100 text-[11px]">3.1 欧米茄 (Omega) — 机械杀戮兵器</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>属性与机制：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>物理防御 254，魔法防御 150，常驻反射结界。</li>
            <li>每回合行动 2 次，首回合施展“波动炮”（Wave Cannon），按全员最大 HP 的 50% 造成真实伤害，并伴随剧毒。</li>
            <li>受到物理攻击必定反击“火箭飞拳”（濒死混乱）；受到雷电以外魔法攻击反击核爆。</li>
          </ul>
          </li>
          <li>战术终极解法：装备“火焰之戒”吸收火属性；使用吟游诗人“爱之歌”或诱导其停止；二刀流魔法剑·雷电乱打连续穿甲斩杀。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">3.2 神龙 (Shinryu) — 封印宝箱中的龙神</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>属性与机制：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>开局先制行动（无论玩家速度多高），必定打出全屏“大海啸”（Tidal Wave），造成 7000~8000 水属性灭顶伤害。</li>
            <li>后续行动包含“吹雪”、“原子射线”、“毒气吐息”与“轮盘赌”（即死）。</li>
          </ul>
          </li>
          <li>战术终极解法：入场前全员必须装备“珊瑚之戒”（Coral Ring）将大海啸全额转化为生命吸收；使用龙骑士飞龙神枪（对龙 3 倍伤害）配合龙剑与连续狂暴战斧终结战斗；胜利必掉终极神兵“诸神之黄昏”（Ragnarok）。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">3.3 八岐大蛇 (Yamata-no-Orochi) — 鬼子岛九层深渊</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>机制：八个头颅轮流苏醒，分别掌控：火、冰、雷、毒、地、风、光、暗八大属性。当前苏醒头颅对本体赋予对应属性 100% 伤害吸收，同时对对极属性呈现 4 倍致命弱点。必须按属性轮转矩阵逐一破头。</li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.03 §3 原文照录；上方卡为台上摘录。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-slate-500/30 space-y-2 text-xs" data-vol03-ai-counter>
        <div class="font-bold text-slate-200 text-sm">🧠 VOL.03 §4 怪物 AI 决策树与反击堆栈（原文展示）</div>
        <div class="text-gray-300">回合开始：若停止/麻痹/睡眠则跳过并衰减状态；否则生命值 &lt; 20% 时施展专属狂暴终极技，正常时按仇恨选目标——前排标准物理高伤，后排贯穿魔法或全体化法术。</div>
        <div class="text-gray-300">反击反应熔断堆栈：单回合反击堆栈上限为 3 深度，超过 3 层直接熔断当前序列，防止反击死循环。</div>
        <div class="font-bold text-slate-200 text-[11px]">§4 怪物 AI 决策树（原文照录）</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol03-ai-graph tabindex="0" role="region" aria-label="首领机制原文：§4 怪物 AI 决策树（原文照录）">graph TD
    Start["怪物回合开始"] --&gt; CheckCC{"是否处于停止/麻痹/睡眠?"}
    CheckCC --&gt;|是| Skip["跳过行动，维持状态量表衰减"]
    CheckCC --&gt;|否| CheckHP{"生命值 &lt; 20%?"}
    CheckHP --&gt;|是 濒死狂暴| DesperateAction["施展专属狂暴终极技 (大自爆 / 龙卷风)"]
    CheckHP --&gt;|否 正常循环| SelectTarget["AI 仇恨轮询与目标选择"]
    SelectTarget --&gt; CheckPartyRow{"目标位于前排还是后排?"}
    CheckPartyRow --&gt;|前排| PhysAttack["执行标准物理高伤技能"]
    CheckPartyRow --&gt;|后排| RangedMagic["执行贯穿魔法或全体化法术"]
    PhysAttack --&gt; ExecuteAction["指令执行"]
    RangedMagic --&gt; ExecuteAction</pre>
        <div class="text-[10px] text-gray-500">上方为 §4 决策树的 mermaid 源码照录。</div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §4 原文展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-slate-500/30 space-y-2 text-xs" data-vol03-ai-counter-original>
        <div class="font-bold text-slate-200 text-sm">VOL.03 §4 反击反应熔断堆栈（原文照录）</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>反击反应熔断堆栈（Counter Loop Breaker）：
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>为防止“玩家攻击 -&gt; 怪物反击 -&gt; 玩家白刃取反击 -&gt; 怪物再次反击”产生死循环崩溃，引擎层设置单回合反击堆栈上限为 3 深度。超过 3 层直接熔断当前序列。</li>
          </ul>
          </li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.03 §4 原文照录；§4 决策树 mermaid 源码见上方原块。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-turn-limits>
        <div class="font-bold text-orange-300 text-sm">⏱ VOL.03 §5 限回合决算与宝箱怪三回合（原文展示）</div>
        <div class="text-gray-300">剧情 Boss：最低默认 2 回合、最高 9999 回合；队伍等级过高按阶梯削减挑战回合，最低保底 2；达上限未击败则 Game Over。</div>
        <div class="text-gray-300">全域宝箱怪统一定格 3 回合；未击杀则时空吞噬，Game Over。详细公式见 VOL.11。</div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §5 原文展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-turn-limits-original>
        <div class="font-bold text-orange-300 text-sm">VOL.03 §5 剧情首领限回合决算与宝箱怪三回合绝杀法则（原文照录）</div>
        <div class="text-gray-300">为强化高阶战术压迫感与破局输出效率，所有剧情 Boss 战与宝箱怪战均纳入严格的回合时限控制：</div>
        <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
          <li>剧情 Boss 战限回合与等级压制递减：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>设定最低默认为 2 回合、最高上限为 9999 回合 的刚性边界。</li>
            <li>若玩家队伍等级过高，系统将根据超出等级的阶梯动态削减挑战回合数，最低保底 2 回合。</li>
            <li>达到规定回合上限若未击败 Boss，直接判定游戏失败（Game Over）。</li>
          </ul>
          <li>全域宝箱怪 3 回合绝杀：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>全游戏所有宝箱怪物战统一定格为 3 回合。</li>
            <li>3 回合内未完成击杀，宝箱怪触发时空吞噬，直接判定游戏失败（Game Over）。</li>
          </ul>
          <li>详细计算公式与状态面板表现：详见专项白皮书 11_BOSS_AND_CHEST_TURN_LIMIT_SPEC.md。</li>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.03 §5 原文照录；上方卡片为摘录。专项白皮书文件名只作文字展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol03-battle-events>
        <div class="font-bold text-lime-300 text-sm">🎲 VOL.03 §6 战斗突发事件与闪避身法（原文展示）</div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">敌方致命问答（四选一）：选错则 HP/MP 折半、全属性削弱 50%、即死或严重混乱/剧毒；战斗不强制中断。</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">生死剪刀石头布（三局两胜）：我方胜可斩杀或瘫痪重创；敌方胜我方承受等同问答失败的极刑削弱。</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">软泥怪谱系（黑/黄/红/紫）：普通物理除非超高穿透，否则 99% MISS；须用专属弱点魔法最大化伤害。</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">全局 MISS 浮字与朝向后撤闪避：未命中跳出 MISS；目标按站位与朝向向身体后方后撤再复位。</div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §6 原文展示；细则见 VOL.12。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol03-battle-events-original>
        <div class="font-bold text-orange-300 text-sm">VOL.03 §6 战斗突发随机事件、生死猜拳、软泥怪克制与全局闪避身法（原文照录）</div>
        <div class="text-gray-300">在第 6 章至第 30 章的特定地下城与精英战场中，引入深度情境交互与物理特化机制：</div>
        <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
          <li>敌方怪物致命问答（四选一）：由敌怪发起 4 选 1 试炼，选错将遭受当前 HP/MP 折半、全属性削弱 50%、即死处决或严重混乱/剧毒惩罚，但战斗不强制中断，继续决战。</li>
          <li>生死剪刀石头布（三局两胜）：我方获胜可直接斩杀敌怪或造成瘫痪重创；敌方获胜我方承受等同问答失败的极刑削弱。</li>
          <li>软泥怪谱系（黑/黄/红/紫）特化克制：软泥怪具备非牛顿流体特性，普通物理攻击除非达到超高穿透阈值，否则 99% 概率强制 MISS；必须使用专属弱点魔法才能实现伤害最大化。</li>
          <li>全局 MISS 浮字与朝向后撤闪避身法：未命中时跳出 MISS 浮字与音效；目标角色根据自身在战场中的站位方位与朝向，自适应执行向身体“后方”后撤再复位的身法补间动画。</li>
          <li>详细数据结构与表现算法：详见专项白皮书 12_BATTLE_EVENTS_CHOICE_RPS_SLIME_AND_MISS_EVASION_SPEC.md。</li>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.03 §6 原文照录；上方卡片为摘录。专项白皮书文件名只作文字展示。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol03-phase-shift>
        <div class="font-bold text-cyan-300 text-sm">🔄 VOL.03 §8 阶段切换与反击熔断（原文展示）</div>
        <div class="text-gray-300">§8.1 生命阈值：首领 HP 跨过阶段阈值（如 70% / 40%）时，当前行动完全结算完毕后插入阶段转换演出，清除短期控制（睡眠/麻痹/沉默），不重置回合限制计数器。</div>
        <div class="text-gray-300">§8.1 形态复活（如古代始祖龙 Form 5）：前四形态总 HP 6,400 归零时不进胜利结算，锁血 1 并切换至独立 HP 池 2,500（不死系标签生效）。</div>
        <div class="text-gray-300">§8.1 天平裁决（深渊死神判官）：每满 5 回合（turn % 5 == 0）在回合初比对存活成员 ΔHP% 与 ΔMP% 最大差值；max(ΔHP, ΔMP) &gt; 30% 则立即对差值最大者施放【灵魂断头台】。</div>
        <div class="text-gray-300">§8.2 反击熔断：每次主动行动初始化 counter_depth = 0；受击触发反击时 +1；counter_depth ≥ 3 时后续反击判定直接跳过并输出 COUNTER_STACK_CAP_REACHED。</div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §8.1～§8.2 原文展示。</div>
        <div class="text-gray-400 italic">官网天平阈值与反击熔断条文对照见本卷 §11。推演台只有 ΔHP/ΔMP 滑杆，没有回合计数或反击堆栈交互，不能写成 BOS-AC-04 已通过。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol03-phase-shift-original>
        <div class="font-bold text-cyan-300 text-sm">VOL.03 §8 阶段切换与反击熔断规则（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">8.1 阶段切换（Phase Shift）判定优先级</div>
        <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
          <li>生命阈值触发：当首领当前 HP 跨过阶段阈值（如 70% / 40%）时，在当前行动完全结算完毕后立即插入阶段转换演出，清除首领身上的短期控制状态（睡眠/麻痹/沉默），但不重置回合限制计数器。</li>
          <li>形态复活触发（如古代始祖龙 Form 5）：前四形态总 HP 6,400 归零时不进入战斗胜利结算，而是锁血 1 并切换至独立 HP 池（2,500 HP，不死系标签生效）。</li>
          <li>天平裁决触发（深渊死神判官）：每满 5 回合（turn % 5 == 0）在回合初比对全队存活成员的 HP% 最大差值 Δ_HP 与 MP% 最大差值 Δ_MP：
            <div class="font-mono text-amber-100">max(Δ_HP, Δ_MP) &gt; 30% ⟹ 立即对差值最大者施放【灵魂断头台】</div>
          </li>
        </ol>
        <div class="font-bold text-cyan-100 text-[11px]">8.2 反击熔断堆栈规则（对齐 §4）</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>每次主动行动初始化 counter_depth = 0。</li>
          <li>任意一方因受击触发反击时，counter_depth += 1。</li>
          <li>当 counter_depth &gt;= 3 时，后续一切反击判定直接跳过并输出调试日志 COUNTER_STACK_CAP_REACHED，防止无限互反死锁。</li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.03 §8.1 / §8.2 原文照录；公式改写为单行可读形式。上方卡片为摘录。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol03-cross-acceptance>
        <div class="font-bold text-amber-300 text-sm">⚖️ VOL.03 §9 跨卷一致性待裁定事项与 §10 验收标准（原文展示）</div>
        <div class="font-bold text-amber-200 text-[11px]">§9 跨卷一致性待裁定事项</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§9 跨卷一致性待裁定事项">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-amber-200 border-b border-slate-700">
                <th class="py-1 pr-2" scope="col">编号</th>
                <th class="py-1 pr-2" scope="col">差异点</th>
                <th class="py-1 pr-2" scope="col">位置 A</th>
                <th class="py-1 pr-2" scope="col">位置 B</th>
                <th class="py-1 pr-2" scope="col">说明与建议</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-C01</td>
                <td class="py-1 pr-2">吉尔伽美什战役总场次</td>
                <td class="py-1 pr-2">§2 导语写「贯穿 8 次战役」</td>
                <td class="py-1 pr-2">§2 表格与 bossTactics.ts 均为「共 6 战」</td>
                <td class="py-1 pr-2">建议统一将 §2 导语修正为 6 次战役</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-C02</td>
                <td class="py-1 pr-2">翼手龙弱点属性</td>
                <td class="py-1 pr-2">§1.1 写「弱点火魔法」</td>
                <td class="py-1 pr-2">bossTactics.ts 写「弱雷属性」</td>
                <td class="py-1 pr-2">需统一为火或雷（FF5 原作翼手龙无元素弱点，卡鲁拉博斯弱雷）</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-C03</td>
                <td class="py-1 pr-2">陨星之礁（坠星礁）克拉肯首领与 23 卷首版范围</td>
                <td class="py-1 pr-2">bossTactics.ts 收录「深渊海怪·克拉肯（陨星之礁水下大殿）」</td>
                <td class="py-1 pr-2">23_RUIN_METEOR_REEF.md 明确首版「不建设潜艇、深海氧气、地下层及新首领」</td>
                <td class="py-1 pr-2">克拉肯属于远期水下扩展规划，不纳入 23 卷首版登礁范围</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-gray-400 italic">官网总表把克拉肯标为「远期」并写上 BOS-C03，对照见 §11。这只是把本节待裁定项陈列出来，不是已关闭。BOS-C01 / C02 同样仍待裁定。</div>
        <div class="font-bold text-amber-200 text-[11px]">§10 验收标准 (Acceptance Criteria)</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：§10 验收标准 (Acceptance Criteria)">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-amber-200 border-b border-slate-700">
                <th class="py-1 pr-2" scope="col">编号</th>
                <th class="py-1 pr-2" scope="col">验收项</th>
                <th class="py-1 pr-2" scope="col">判定方式</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-01</td>
                <td class="py-1 pr-2">翼手龙闭翼状态受击 100% 触发爪击反击</td>
                <td class="py-1 pr-2">闭翼期执行普攻 20 次，反击触发 20 次</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-02</td>
                <td class="py-1 pr-2">液态火焰三形态受击切换与冰属性克制正确</td>
                <td class="py-1 pr-2">龙卷态受冰击切回人形，火属性伤害被吸收</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-03</td>
                <td class="py-1 pr-2">古代始祖龙四形态击败后无缝进入 2,500 HP 亡灵第 5 形态</td>
                <td class="py-1 pr-2">第 4 形态 HP 归零不触发胜利界面，第 5 形态吃不死系克制</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-04</td>
                <td class="py-1 pr-2">反击堆栈上限严格限制为 3 层</td>
                <td class="py-1 pr-2">构造双方 100% 反击配置，单次主动攻击最多产生 3 次反击后正常结束回合</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-05</td>
                <td class="py-1 pr-2">神龙开局必定先制施放「大海啸」，佩戴珊瑚之戒可吸收为治疗</td>
                <td class="py-1 pr-2">敏捷 9999 角色入场仍在神龙之后行动（正宗先攻特权除外），珊瑚之戒角色受击回血</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">BOS-AC-06</td>
                <td class="py-1 pr-2">吉尔伽美什第 1/3/5/6 战可分别偷出源氏护手/盔/盾/铠</td>
                <td class="py-1 pr-2">四场战斗各执行 100% 偷盗测试，产出对应源氏部件且每场限偷 1 次</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-gray-400 italic">官网页签虽列出 BOS-AC-01～06，对照见 §11：多数验收项只是总表标注或静态卡片，不能写成引擎或门户验收已通过。</div>
        <div class="text-[10px] text-gray-500">按 VOL.03 §9 / §10 原文展示；BOS-C01 / C02 / C03 仍待裁定，本表只陈列差异；BOS-AC-01～06 是验收清单，展示不代表已通过。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-3 text-xs" data-vol18-five>
        <div class="font-bold text-violet-300 text-sm">📜 §3.2 / §8 其余五项剧情技能（原文展示；保持未开放养成）</div>
        <div class="text-gray-300">依据 §8：六大剧情技能中目前仅【削减 (Attribute Drain / ATTR_DRAIN)】开放养成说明与正式常量引用；其余五项保持原文、原节点高度与禁用状态。</div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-2">
          <div v-for="s in vol18OtherStorySkills" :key="s.code" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="flex items-center justify-between gap-2">
              <div class="font-bold text-white">{{ s.title }}</div>
              <span class="font-mono text-[10px] text-violet-300">{{ s.code }} · 未开放</span>
            </div>
            <div class="text-amber-200">定位：{{ s.role }}</div>
            <div class="text-gray-300">基本机制：{{ s.mech }}</div>
            <div v-if="s.boss" class="text-gray-400">Boss 战平衡：{{ s.boss }}</div>
            <div class="text-gray-300">Lv.1：{{ s.lv1 }}</div>
            <div class="text-gray-300">Lv.2：{{ s.lv2 }}</div>
            <div class="text-gray-300">Lv.3：{{ s.lv3 }}</div>
          </div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §3.2 原文照录五项；削减仍以左栏推演为准。不把五项写成已开放养成。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol18-drain-skill-detail-original>
        <div class="font-bold text-violet-300 text-sm">VOL.18 §3.2 第 3 项【削减】定位、机制与等级成长（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">3. 【削减 (Attribute Drain / 维度崩解)】</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>定位：复利衰减百分比削弱。</li>
            <li>基本机制：按目标当前剩余值扣除 HP/MP 或攻、防、速、精神等属性。每次削弱均基于当前前一次剩余值计算，避免数值归零。</li>
            <li>Boss 战平衡方案：对普通怪满额削减；对 Boss 生效时转为“抗性衰减模型”，保证数值不被秒杀。</li>
            <li>等级成长：
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>Lv.1：随机削弱目标 1 项属性当前值的 25%（Boss 生效时衰减为 5%）。</li>
              <li>Lv.2：可手动指定削减某项特定属性（如定向削攻击或防），削减幅度提升至 35%（Boss 为 8%）。</li>
              <li>Lv.3 (质变)：削减幅度提升至 50%（Boss 为 12%），若指定削减 HP，额外附加破甲 20% 效果（持续 2 回合）。</li>
            </ul>
            </li>
          </ul>
        <div class="text-[10px] text-gray-500">按 VOL.18 §3.2 第 3 项原文照录；削减养成仍以左栏推演为准。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol18-spp-curve>
        <div class="font-bold text-violet-300 text-sm">📈 §3.1 / §4 剧情技能获取与 SPP 养成曲线（原文展示）</div>
        <div class="space-y-1 text-xs" data-vol18-spp-intro-original>
          <div class="font-bold text-cyan-100 text-[11px]">VOL.18 §4.1 升级消耗表导语（原文照录）</div>
          <div class="text-gray-300">所有剧情技能初始均为 Lv.0（未激活/未领悟）。</div>
        </div>
        <div class="space-y-1" data-vol18-acquisition-original>
          <div class="font-bold text-cyan-100 text-[11px]">3.1 基础定位与获取规则（原文照录）</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>不可售卖：各大常规城镇道具店、黑市商人均无法购买。</li>
            <li>获取途径：
              <ul class="list-disc pl-5 space-y-0.5">
                <li>主线章节史诗事件解锁；</li>
                <li>远古遗迹壁画领悟；</li>
                <li>隐藏剧情分支高道德/高难度抉择奖励；</li>
                <li>击败特定 170+ 多形态 Boss 阶段形态掉落专属技能秘典。</li>
              </ul>
            </li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.18 §3.1 原文照录；下方 §3.1 一行是摘录。</div>
        </div>
        <div class="text-gray-300">§3.1 不可售卖。获取：主线史诗事件解锁；远古遗迹壁画领悟；隐藏剧情高道德/高难度抉择奖励；击败特定 170+ 多形态 Boss 阶段掉落专属技能秘典。</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：VOL.18 §4.1 升级消耗表导语（原文照录）所有剧情技能初始均为 Lv.0（未激活/未领悟）。">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-violet-200 border-b border-slate-700">
                <th class="py-1 pr-2" scope="col">阶段转换</th>
                <th class="py-1 pr-2" scope="col">所需 SPP</th>
                <th class="py-1 pr-2" scope="col">累计消耗</th>
                <th class="py-1" scope="col">达标体验</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="r in vol18SppCurve" :key="r.stage" class="border-b border-slate-800/80">
                <td class="py-1 pr-2 font-mono text-amber-200">{{ r.stage }}</td>
                <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.cost }}</td>
                <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.total }}</td>
                <td class="py-1 text-gray-300">{{ r.feel }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="space-y-1" data-vol18-spp-total-original>
          <div class="text-gray-400 italic">养成总量：单技能升满需 160 点，6 个技能全部修满共需 960 点。</div>
        </div>
        <div class="text-gray-300 text-[11px]">单技能升满 160 点；6 技能全满共 960 点。产出：主线大章 30～50；形态首通 10～25；秘境石碑/宝箱 5～15；关键抉择 20。</div>
        <div class="space-y-1" data-vol18-spp-sources-original>
          <div class="font-bold text-violet-200 text-[11px]">VOL.18 §4.2 技能点产出途径规划（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">4.2 技能点产出途径规划</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>主线史诗大事件：通关每个主线大章战役，系统发放结算宝匣，奖励 30~50 点。</li>
            <li>多形态 Boss 阶段首通：首次击破 170+ 级 Boss 的任一形态，奖励 10~25 点。</li>
            <li>隐藏秘境探索：解开远古石碑、开启高难度隐藏宝箱，每次奖励 5~15 点。</li>
            <li>剧情关键抉择：在道德两难、阵营路线抉择中坚定心性，奖励 20 点。</li>
          </ol>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §3.1 / §4.1 / §4.2 原文展示；削减养成仍以左栏推演为准，其余五项保持未开放。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol18-phase-rules>
        <div class="font-bold text-sky-300 text-sm">📘 §2 170+ 级多形态 Boss 战斗机制（原文展示）</div>
        <div class="text-gray-300">§2.1 生效门槛：Boss 等级 ≥ 170。涵盖主线最终 Boss、隐藏世界 Boss、重大高难度剧情分支 Boss。形态阶级最低 2、最高 7；每一阶独立血量槽、行动点数、攻击模组、被动抗性与专属演出。</div>
        <div class="text-gray-300">§2.2 车轮战：击败形态 N 后不脱离场景，即刻进入 N+1。我方 HP/MP/怒气/Buff/Debuff 完整继承，不自动回满；须靠战中治愈、药品或换人被动续航。</div>
        <div class="text-gray-300">§2.3 当形态总数 &gt; 5（6 或 7 形态）时强制启用多小队：Team A/B/C 各 5 人，共 15 人；开战前可选首发小队。</div>
        <div class="text-gray-300">§2.4 击破形态后进入战区整顿：可保留当前队、切换待命队、或背包补给。当前队全灭时待命队接力且 Boss 保持残血；仅 15 人全灭才 Game Over。</div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §2.1～§2.4 原文展示；下方 §8.2 阶段表与推演仍以合同表为准。</div>
      </div>
      <div class="p-3 rounded-lg bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol18-phase-rules-original>
        <div class="font-bold text-sky-300 text-sm">VOL.18 §二 170+ 级高阶多形态 Boss 战斗机制（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">2.1 形态与触发规则</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>生效门槛：Boss 等级 ≥ 170 级。</li>
          <li>涵盖范围：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>主线最终 Boss（Final Boss）</li>
            <li>隐藏世界 Boss（Secret / Hidden Boss）</li>
            <li>重大高难度剧情分支 Boss（Scenario Boss）</li>
          </ul>
          <li>形态阶级：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>范围：最低 2 形态，最高 7 形态。</li>
            <li>强度规则：形态逐阶递增。每一阶形态拥有独立的血量槽、行动点数（AP）、攻击模组、被动抗性机制及专属演出。</li>
          </ul>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">2.2 车轮战与状态继承</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>连战机制：击败形态 N 后，战斗不脱离场景，即刻触发形态转换动画并进入形态 N+1 的对决。</li>
          <li>状态持久化（不自动回满）：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>我方状态：全员的当前生命值（HP）、魔法值（MP）、怒气/战意值、正负面持续 Buff/Debuff 均完整继承至下一形态。</li>
            <li>阵中恢复要求：玩家必须依靠战斗内的技能治愈、药品道具使用或特定换人被动，在战斗过程中维持团队续航。</li>
          </ul>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">2.3 三队 15 人多小队编组体系</div>
        <div class="text-gray-300">当 Boss 的形态总数 &gt; 5（即 6 形态或 7 形态顶级 Boss）时，自动强制启用【多小队战区编组】：</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>编队规模：3 支小队（Team A、Team B、Team C），每小队 5 名角色，共计 15 名参战角色。</li>
          <li>首发出战选择：开战前弹出战术编组面板，玩家可自由挑选由哪一支小队担任首发。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">2.4 队伍轮换、阶段整顿与团灭接力机制</div>
        <pre class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：2.4 队伍轮换、阶段整顿与团灭接力机制">flowchart TD
    Start([Boss 开战: 选定首发队伍]) --&gt; Combat[当前形态战斗中]
    Combat --&gt;|当前小队全灭| WipeCheck{是否还有待命队伍?}
    WipeCheck --&gt;|是: 团灭接力| ForceSwap[待命队伍立刻进场接力&lt;br/&gt;Boss 保持当前形态残血]
    WipeCheck --&gt;|否: 全军覆没| GameOver([战斗失败 Game Over])
    ForceSwap --&gt; Combat

    Combat --&gt;|成功击破当前形态| PhaseClear[阶段通关结算]
    PhaseClear --&gt; FinalCheck{是否为最终形态?}
    FinalCheck --&gt;|是| Victory([彻底胜利 结算奖励])
    FinalCheck --&gt;|否| RestUI[战前整顿与换人决策]
    
    RestUI --&gt; Choice{玩家决策}
    Choice --&gt;|保持当前队| NextPhase1[继承状态 迎战下一形态]
    Choice --&gt;|切换待命队伍| NextPhase2[换上新满状态队伍 迎战]
    Choice --&gt;|战前补给| Inventory[使用非战斗消耗品回血/回蓝]
    Inventory --&gt; RestUI
    NextPhase1 --&gt; Combat
    NextPhase2 --&gt; Combat</pre>
        <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
          <li>击破后战术决策（整顿面板）：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>每当击破 Boss 一个形态后，游戏暂停并进入【战区整顿】界面。</li>
            <li>玩家可选择：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>保留当前队伍继续进攻；</li>
              <li>切换为待命队伍（Team B 或 Team C）接力迎战；</li>
              <li>背包补给：可使用背包内的补给品（绷带、灵药等）对上阵或待命队员进行治疗。</li>
            </ul>
          </ul>
          <li>团灭接力机制（容错保障）：</li>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>若当前场上队伍不幸全灭，不直接判定 Game Over。</li>
            <li>系统将自动呼叫下一支存活的备用队伍进场，Boss 保持当前形态所剩的残余血量，形成前仆后继的史诗救援战。</li>
            <li>仅当 3 支队伍（15 人）全部阵亡时，判定最终战败。</li>
          </ul>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.18 §二 原文照录（含 §2.4 mermaid 源码）；上方 §2 卡为台上摘录；不是可运行的战斗。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-3 text-xs" data-vol18-phase-relay>
        <div class="font-bold text-cyan-300 text-sm">⚔️ §8.2 多形态 Boss 阶段数与小队接力 · MPB-AC-04 阶段锁血（原文展示）</div>
        <div class="text-gray-300">根据第三章规则，当 BossEncounterData.total_phases &gt; 5 时，BattleManager 自动激活 3 小队 15 人车轮战接力模式（enable_multi_party_relay = true）。</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：⚔️ §8.2 多形态 Boss 阶段数与小队接力 · MPB-AC-04 阶段锁血（原文展示）">
          <table class="w-full text-left border-collapse">
            <thead>
              <tr class="text-cyan-200 border-b border-slate-700">
                <th class="py-1.5 pr-2 font-semibold" scope="col">首领类别</th>
                <th class="py-1.5 pr-2 font-semibold" scope="col">代表首领 ID / 名称</th>
                <th class="py-1.5 pr-2 font-semibold" scope="col">阶段数</th>
                <th class="py-1.5 pr-2 font-semibold" scope="col">小队编制上限</th>
                <th class="py-1.5 pr-2 font-semibold" scope="col">阶段转换无敌锁血</th>
                <th class="py-1.5 font-semibold" scope="col">团灭接力规则</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in vol18PhaseRelayRows" :key="row.cat" class="border-b border-slate-800/80 align-top">
                <td class="py-1.5 pr-2 text-white font-medium whitespace-nowrap">{{ row.cat }}</td>
                <td class="py-1.5 pr-2 text-gray-300">{{ row.reps }}</td>
                <td class="py-1.5 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ row.phases }}</td>
                <td class="py-1.5 pr-2 text-gray-300">{{ row.party }}</td>
                <td class="py-1.5 pr-2 text-gray-300">{{ row.lock }}</td>
                <td class="py-1.5 text-gray-300">{{ row.relay }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2" data-vol18-lockhp>
          <div class="font-bold text-amber-200 text-sm">MPB-AC-04 阶段锁血与伤害溢出隔离（按 §8.3 验收例）</div>
          <div class="flex flex-wrap gap-3 items-end">
            <label for="boss-tactics-vol18-lock-dmg" class="space-y-1">
              <span class="text-[10px] text-gray-400 block">单次攻击伤害</span>
              <input id="boss-tactics-vol18-lock-dmg" name="boss-tactics-vol18-lock-dmg" aria-label="单次攻击伤害" type="number" v-model.number="vol18LockDmg" min="1" class="w-28 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-gray-100 font-mono" />
            </label>
            <label for="boss-tactics-vol18-lock-remain" class="space-y-1">
              <span class="text-[10px] text-gray-400 block">当前阶段剩余 HP</span>
              <input id="boss-tactics-vol18-lock-remain" name="boss-tactics-vol18-lock-remain" aria-label="当前阶段剩余 HP" type="number" v-model.number="vol18LockRemain" min="1" class="w-28 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-gray-100 font-mono" />
            </label>
            <button type="button" class="px-3 py-1.5 rounded-lg bg-cyan-700 hover:bg-cyan-600 text-white text-xs font-semibold" @click="resolveVol18LockHp">结算锁血隔离</button>
            <button type="button" class="px-3 py-1.5 rounded-lg bg-slate-700 hover:bg-slate-600 text-gray-100 text-xs" @click="vol18LockDmg = 9999; vol18LockRemain = 500; vol18LockNote = ''">复位 §8.3 例（9999 / 500）</button>
          </div>
          <div class="font-mono text-gray-200 whitespace-pre-wrap" data-vol18-lockhp-note>{{ vol18LockNote || '尚未结算。验收例：伤害 9999、剩余 HP 500 → 当前阶段归零，拦截溢出 9499，下一阶段新血条以 100% 满血初始化。' }}</div>
        </div>
        <div class="p-3 rounded-lg bg-slate-900/90 border border-emerald-700/40 space-y-2" data-vol18-ac05>
          <div class="font-bold text-emerald-200 text-sm">MPB-AC-05 &gt;5 阶段三队接力与阶段整顿（按 §8.2 / §8.3）</div>
          <div class="text-gray-300">当且仅当 total_phases &gt; 5 时开启 3 队 15 人编制；任一阶段击破后弹出【战区整顿面板】允许调换 Team A/B/C 出战顺序；当前出战小队团灭时自动切入下一支存活小队并保留 Boss 当前阶段剩余 HP。</div>
          <div class="flex flex-wrap gap-2 items-center">
            <span class="text-[10px] text-gray-400">total_phases：</span>
            <button :aria-pressed="vol18Ac05Phases === p" v-for="p in [2, 4, 6, 7]" :key="'ph'+p" type="button" class="px-2.5 py-1 rounded text-xs font-mono" :class="vol18Ac05Phases === p ? 'bg-emerald-600 text-white' : 'bg-slate-800 text-gray-300'" @click="setVol18Ac05Phases(p)">{{ p }}</button>
            <span class="font-mono text-amber-200 text-xs">{{ vol18Ac05Phases > 5 ? 'enable_multi_party_relay = true（3 队 15 人）' : '单队 4/5 人；队伍全灭直接 DEFEAT' }}</span>
          </div>
          <div v-if="vol18Ac05Phases > 5" class="space-y-2">
            <div class="flex flex-wrap gap-2 items-end">
              <label for="boss-tactics-vol18-ac05-boss-hp" class="space-y-1">
                <span class="text-[10px] text-gray-400 block">Boss 当前阶段剩余 HP</span>
                <input id="boss-tactics-vol18-ac05-boss-hp" name="boss-tactics-vol18-ac05-boss-hp" aria-label="Boss 当前阶段剩余 HP" type="number" v-model.number="vol18Ac05BossHp" min="1" class="w-28 px-2 py-1 rounded bg-slate-950 border border-slate-700 text-gray-100 font-mono" />
              </label>
              <button type="button" class="px-3 py-1.5 rounded-lg bg-emerald-700 hover:bg-emerald-600 text-white text-xs font-semibold" @click="vol18Ac05ClearPhase" :aria-expanded="vol18Ac05PanelOpen" aria-controls="boss-vol18-team-order">击破当前阶段 · 打开战区整顿</button>
              <button type="button" class="px-3 py-1.5 rounded-lg bg-rose-800 hover:bg-rose-700 text-white text-xs font-semibold" @click="vol18Ac05WipeTeam">当前出战小队团灭</button>
              <button type="button" class="px-3 py-1.5 rounded-lg bg-slate-700 hover:bg-slate-600 text-gray-100 text-xs" @click="resetVol18Ac05">复位 Team A→B→C</button>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-3 gap-2" id="boss-vol18-team-order">
              <div v-for="(t, idx) in vol18Ac05Order" :key="t.id" class="p-2 rounded border space-y-1" :class="t.wiped ? 'border-slate-700 bg-slate-950/50 opacity-60' : (idx === vol18Ac05Active ? 'border-emerald-400 bg-emerald-950/40' : 'border-slate-700 bg-slate-950/80')">
                <div class="flex items-center justify-between gap-1">
                  <span class="font-bold text-white">{{ t.id }}</span>
                  <span class="font-mono text-[10px]" :class="t.wiped ? 'text-rose-300' : (idx === vol18Ac05Active ? 'text-emerald-300' : 'text-gray-400')">{{ t.wiped ? '已团灭' : (idx === vol18Ac05Active ? '出战中' : '待命') }}</span>
                </div>
                <div class="text-[10px] text-gray-400">5 人编制（3 队共 15 人）</div>
                <div v-if="vol18Ac05PanelOpen && !t.wiped" class="flex gap-1">
                  <button type="button" class="px-2 py-0.5 rounded bg-slate-800 text-[10px] text-gray-200" :disabled="idx === 0" @click="vol18Ac05Move(idx, -1)" :aria-label="'上移 ' + t.id">上移</button>
                  <button type="button" class="px-2 py-0.5 rounded bg-slate-800 text-[10px] text-gray-200" :disabled="idx === vol18Ac05Order.length - 1" @click="vol18Ac05Move(idx, 1)" :aria-label="'下移 ' + t.id">下移</button>
                </div>
              </div>
            </div>
            <div v-if="vol18Ac05PanelOpen" class="text-amber-200 text-xs">【战区整顿面板】已打开：可调换 Team A/B/C 出战顺序；支持无损换队与背包补给（§8.2 隐藏六形态）。点击「关闭整顿继续」结束本阶段整顿。</div>
            <button v-if="vol18Ac05PanelOpen" type="button" class="px-3 py-1 rounded-lg bg-amber-700 hover:bg-amber-600 text-white text-xs" @click="vol18Ac05PanelOpen = false">关闭整顿继续</button>
          </div>
          <div class="font-mono text-gray-200 whitespace-pre-wrap text-xs" data-vol18-ac05-note>{{ vol18Ac05Note }}</div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §8.2 / MPB-AC-04 / MPB-AC-05 原文展示；不是战斗运行时，也不把 MPB-AC 写成已通过。</div>
        <div class="font-bold text-gray-200 text-[11px]">§2.4 队伍轮换、阶段整顿与团灭接力流程图（mermaid 源码照录）</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol18-relay-graph tabindex="0" role="region" aria-label="首领机制原文：§2.4 队伍轮换、阶段整顿与团灭接力流程图（mermaid 源码照录）">flowchart TD
    Start([Boss 开战: 选定首发队伍]) --&gt; Combat[当前形态战斗中]
    Combat --&gt;|当前小队全灭| WipeCheck{是否还有待命队伍?}
    WipeCheck --&gt;|是: 团灭接力| ForceSwap[待命队伍立刻进场接力&lt;br/&gt;Boss 保持当前形态残血]
    WipeCheck --&gt;|否: 全军覆没| GameOver([战斗失败 Game Over])
    ForceSwap --&gt; Combat

    Combat --&gt;|成功击破当前形态| PhaseClear[阶段通关结算]
    PhaseClear --&gt; FinalCheck{是否为最终形态?}
    FinalCheck --&gt;|是| Victory([彻底胜利 结算奖励])
    FinalCheck --&gt;|否| RestUI[战前整顿与换人决策]
    
    RestUI --&gt; Choice{玩家决策}
    Choice --&gt;|保持当前队| NextPhase1[继承状态 迎战下一形态]
    Choice --&gt;|切换待命队伍| NextPhase2[换上新满状态队伍 迎战]
    Choice --&gt;|战前补给| Inventory[使用非战斗消耗品回血/回蓝]
    Inventory --&gt; RestUI
    NextPhase1 --&gt; Combat
    NextPhase2 --&gt; Combat</pre>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol18-header-toc-original>
        <div class="font-bold text-fuchsia-300 text-sm">📑 VOL.18 文首信息与目录（原文照录）</div>
        <div class="space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">170+ 级多形态 Boss 连战与剧情技能系统设计规范</div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">版本</strong>：v1.0.0</div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">文档性质</strong>：策划设计与系统技术架构规范（PRD / System Spec）</div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">状态</strong>：已评审确认待落地</div>
      <div class="font-bold text-emerald-300 text-sm">目录</div>
      <div class="text-gray-300 leading-relaxed pl-3">1. 系统概述与设计目标</div>
      <div class="text-gray-300 leading-relaxed pl-3">2. 170+ 级高阶多形态 Boss 战斗机制</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 2.1 形态与触发规则</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 2.2 车轮战与状态继承</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 2.3 三队 15 人多小队编组体系</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 2.4 队伍轮换、阶段整顿与团灭接力机制</div>
      <div class="text-gray-300 leading-relaxed pl-3">3. 专属剧情技能系统规范</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 3.1 基础定位与获取规则</div>
      <div class="text-gray-300 leading-relaxed pl-7">• 3.2 六大剧情技能详解与 Lv.1 ~ Lv.3 成长路线</div>
      <div class="text-gray-300 leading-relaxed pl-3">4. 剧情技能点（SPP）产出与养成曲线</div>
      <div class="text-gray-300 leading-relaxed pl-3">5. 战斗逻辑与时序交互图</div>
      <div class="text-gray-300 leading-relaxed pl-3">6. 数据契约与数据结构草案 (GDScript)</div>
      <div class="text-gray-300 leading-relaxed pl-3">7. 实施分期规划 (Roadmap)</div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.18 标题、版本 / 文档性质 / 状态三行与「目录」原文照录；目录中的文内锚点链接只保留文字。</div>
      </div>


      <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol18-overview-acceptance>
        <div class="font-bold text-fuchsia-300 text-sm">📜 VOL.18 §一 系统概述、§五 战斗时序、§七 实施分期与 §8.3 验收标准（原文展示）</div>
        <div class="font-bold text-fuchsia-200 text-[11px]">§一 系统概述与设计目标</div>
        <div class="text-gray-300">为了支撑游戏后期（170 级及以上）的长线养成体验与高阶战术策略深度，本项目引入：</div>
        <ol class="space-y-1 text-gray-300">
          <li>1. 多形态 Boss 连战系统：将高难 Boss 战升级为跨越 2~7 个形态的持久车轮战，形态数量大于 5 的战斗需调配 3 支队伍（共 15 人）轮番接力，打破单一主力阵容通关的固化思维。</li>
          <li>2. 剧情专属技能系统：提供具有极高战术价值（克隆、重载、预判、削减、阵线交接、战意共鸣）的特殊能力，并配套专属剧情技能点（Story Skill Point），实现剧情探索度直接转化为战斗战术维度的正向反馈。</li>
        </ol>
        <div class="font-bold text-fuchsia-200 text-[11px]">§五 多形态多小队战斗时序图</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto whitespace-pre" data-vol18-sequence-source tabindex="0" role="region" aria-label="首领机制原文：§五 多形态多小队战斗时序图">sequenceDiagram
    autonumber
    actor Player as 玩家
    participant BM as BattleManager(战斗核心)
    participant UI as BattleUI / 整顿面板
    participant Boss as MultiPhaseBoss(170+)
    participant TeamA as 首发第1队(5人)
    participant TeamB as 备用第2队(5人)

    Player-&gt;&gt;BM: 发起 170+ Boss 挑战 (指定 TeamA 首发)
    BM-&gt;&gt;Boss: 载入形态 1 (Phase 1)
    BM-&gt;&gt;TeamA: 部署入场
    
    loop Phase 1 激战
        TeamA-&gt;&gt;Boss: 技能与攻击
        Boss-&gt;&gt;TeamA: 模组攻击 / AOE
    end

    Note over BM: Phase 1 血量归零
    BM-&gt;&gt;Boss: 播放阶段转换动画
    BM-&gt;&gt;UI: 呼出【战区整顿面板】
    
    alt 玩家选择保留当前队伍
        Player-&gt;&gt;UI: 确认保持 TeamA 出战 (使用药品补给)
        UI-&gt;&gt;BM: 继承 TeamA 当前 HP/MP
    else 玩家选择轮换生力军
        Player-&gt;&gt;UI: 切换为 TeamB (备用生力军)
        UI-&gt;&gt;BM: 唤出 TeamB (全满状态进场)
    end
    
    BM-&gt;&gt;Boss: 激活形态 2 (Phase 2, 强化攻击模组)
    BM-&gt;&gt;TeamB: 战斗开始</pre>
        <div class="text-[10px] text-gray-500">按 VOL.18 §五 原文照录时序图 mermaid 源码；下方列表是同一时序的消息摘录。</div>
        <ol class="space-y-0.5 font-mono text-[11px] text-gray-300">
          <li>Player-&gt;&gt;BM: 发起 170+ Boss 挑战 (指定 TeamA 首发)</li>
          <li>BM-&gt;&gt;Boss: 载入形态 1 (Phase 1)</li>
          <li>BM-&gt;&gt;TeamA: 部署入场</li>
          <li>loop Phase 1 激战</li>
          <li>TeamA-&gt;&gt;Boss: 技能与攻击</li>
          <li>Boss-&gt;&gt;TeamA: 模组攻击 / AOE</li>
          <li>（结束）</li>
          <li>Note over BM: Phase 1 血量归零</li>
          <li>BM-&gt;&gt;Boss: 播放阶段转换动画</li>
          <li>BM-&gt;&gt;UI: 呼出【战区整顿面板】</li>
          <li>alt 玩家选择保留当前队伍</li>
          <li>Player-&gt;&gt;UI: 确认保持 TeamA 出战 (使用药品补给)</li>
          <li>UI-&gt;&gt;BM: 继承 TeamA 当前 HP/MP</li>
          <li>else 玩家选择轮换生力军</li>
          <li>Player-&gt;&gt;UI: 切换为 TeamB (备用生力军)</li>
          <li>UI-&gt;&gt;BM: 唤出 TeamB (全满状态进场)</li>
          <li>（结束）</li>
          <li>BM-&gt;&gt;Boss: 激活形态 2 (Phase 2, 强化攻击模组)</li>
          <li>BM-&gt;&gt;TeamB: 战斗开始</li>
        </ol>
        <div class="font-bold text-fuchsia-200 text-[11px]">§七 实施分期规划 (Roadmap)</div>
        <ul class="space-y-0.5 text-gray-300">
          <li class="font-bold text-gray-200">1. 第一阶段：核心战斗状态机与多形态切换</li>
          <li class="pl-4">· 扩充 BattleManager，支持 Phase 1 -&gt; Phase N 连续切换不重置战斗。</li>
          <li class="pl-4">· 实现伤害结算、血条阶段刷新与转场动画播放。</li>
          <li class="font-bold text-gray-200">2. 第二阶段：多小队编成与整顿交互</li>
          <li class="pl-4">· 构建 3 队 15 人阵型配置数据模型。</li>
          <li class="pl-4">· 制作阶段通关后的【战区整顿面板】（队伍轮换、背包快速补给UI）。</li>
          <li class="pl-4">· 实现队伍全灭时的“团灭接力”进场逻辑。</li>
          <li class="font-bold text-gray-200">3. 第三阶段：六大剧情技能机制与 UI 呈现</li>
          <li class="pl-4">· 编写克隆技能的“技能窃取”解析器。</li>
          <li class="pl-4">· 编写预判系统的“AI 意图透视”浮层。</li>
          <li class="pl-4">· 编写削减系统的“当前值复利衰减”计算器。</li>
          <li class="font-bold text-gray-200">4. 第四阶段：剧情技能点与升级界面</li>
          <li class="pl-4">· 接入角色属性面板与剧情技能养成页签。</li>
          <li class="pl-4">· 配置首批 170+ Boss（最终 Boss 7 形态、隐藏 Boss 6 形态）的阶段数据。</li>
        </ul>
        <div class="text-gray-300 leading-relaxed" data-vol18-drain-description-note-original><span class="text-[10px] text-gray-500">VOL.18 §七 表后说明（原文照录）：</span>2026-10-22 原已开放削减的养成说明补齐：现StatusPage仅该技能显示当前等级效果与标明“未取得”的下级预览，直接引用正式BattleAttributeDrain常量，不另设比例；Lv3指定HP限定破甲与目标两次有效行动、当前剩余值和正值保留1明确，Lv0未取得/满级不造Lv4。原说明节点字号保留，仅该项高度230并实测四等级换行，五个未开放技能原文/高度/禁用保持，SPP升级/确认/战斗不改。新4/634及原防护/确认邻域22/22执行、3070零诊断全强私，含重复继承CRT与受控私升级后夹具恢复；证据 verification/story-drain-description-20261022，非自然施术或真人视觉验收。</div>
        <div class="font-bold text-fuchsia-200 text-[11px]">§8.3 验收标准（Acceptance Criteria）</div>
        <ul class="space-y-1 text-gray-300">
          <li>MPB-AC-01（复利衰减与正值保底 1）：对当前 HP 为 3 的普通敌人施放 Lv.3【削减】（50%），计算 ⌊3 × 0.5⌋ = 1；再次施放时 max(1, ⌊1 × 0.5⌋) = 1，目标 HP 恒定保留 1，不得因削减直接触发 0 HP 死亡结算。</li>
          <li>MPB-AC-02（Lv.3 破甲触发条件与持续期）：仅当 Lv.3【削减】指定属性为 HP 时才挂载 20% 破甲状态，且在目标完成第 2 次有效行动（眩晕/麻痹跳过回合不计为有效行动）后立即移除；指定 MP 或其他五维属性时不得误挂破甲。</li>
          <li>MPB-AC-03（StatusPage 削减养成说明四等级换行与边界）：StatusPage 中仅 ATTR_DRAIN 节点高度设为 230 并动态渲染 Lv.0~Lv.3 四档文本（直接读取 BattleAttributeDrain 常量，Lv.3 满级不生成 Lv.4 预览）；其余 5 个未开放剧情技能保持原文本、原高度与禁用态不变。</li>
          <li>MPB-AC-04（阶段锁血与伤害溢出隔离）：在多形态 Boss 战中，若玩家单次攻击造成 9999 伤害而当前阶段剩余 HP 仅为 500，当前阶段 HP 归零并立即拦截剩余 9499 伤害，下一阶段新血条必须以 100% 满血初始化。</li>
          <li>MPB-AC-05（&gt;5 阶段三队接力与阶段整顿）：当且仅当 total_phases &gt; 5 时开启 3 队 15 人编制；任一阶段击破后弹出【战区整顿面板】允许调换 Team A/B/C 出战顺序；当前出战小队团灭时自动切入下一支存活小队并保留 Boss 当前阶段剩余 HP。</li>
        </ul>
        <div class="text-[10px] text-gray-500">按 VOL.18 §一 / §五 / §七 / §8.3 原文展示；§五 时序逐行照录（省略参与者声明）。验收条目只是清单，不代表 MPB-AC 已通过。</div>
        <div class="text-gray-400 italic">官网削减复利推演对照见本卷 §9。那是属性滑杆上的公式预览，不是战斗施术或 StatusPage 运行时，也不能写成 MPB-AC 已通过。同工坊右侧亡语 / 抉择的权威条文在《19_SKELETON_REAPER_MYTH.md》，对照一并写在 §9，VOL.19 只保留短指针。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol18-drain-level-table>
        <div class="font-bold text-lime-300 text-sm">🩸 VOL.18 §8.1 削减等级、累计消耗与 StatusPage 表现表（原文展示）</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：🩸 VOL.18 §8.1 削减等级、累计消耗与 StatusPage 表现表（原文展示）">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-lime-200 border-b border-slate-700">
                <th class="py-1 pr-2" scope="col">等级 (current_level)</th>
                <th class="py-1 pr-2" scope="col">累计升级消耗 (SPP)</th>
                <th class="py-1 pr-2" scope="col">普通敌人单次削减比例 r_normal</th>
                <th class="py-1 pr-2" scope="col">Boss 单次削减比例 r_boss</th>
                <th class="py-1 pr-2" scope="col">Lv.3 专属附加效果</th>
                <th class="py-1 pr-2" scope="col">StatusPage 说明面板表现（节点高度 230）</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">Lv.0（未取得）</td>
                <td class="py-1 pr-2">0</td>
                <td class="py-1 pr-2">—</td>
                <td class="py-1 pr-2">—</td>
                <td class="py-1 pr-2">—</td>
                <td class="py-1 pr-2">显示“未取得”状态及 Lv.1（未取得）下级效果预览</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">Lv.1</td>
                <td class="py-1 pr-2">10</td>
                <td class="py-1 pr-2">25%</td>
                <td class="py-1 pr-2">5%</td>
                <td class="py-1 pr-2">无</td>
                <td class="py-1 pr-2">显示当前 Lv.1 正式比例，并标明 Lv.2（未取得）下级预览</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">Lv.2</td>
                <td class="py-1 pr-2">10 + 45 = 55</td>
                <td class="py-1 pr-2">35%</td>
                <td class="py-1 pr-2">8%</td>
                <td class="py-1 pr-2">无</td>
                <td class="py-1 pr-2">显示当前 Lv.2 正式比例，并标明 Lv.3（未取得）下级预览</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">Lv.3（满级）</td>
                <td class="py-1 pr-2">55 + 105 = 160</td>
                <td class="py-1 pr-2">50%</td>
                <td class="py-1 pr-2">12%</td>
                <td class="py-1 pr-2">仅当指定削减属性为 HP 时，额外对目标施加 20% 破甲（防御力降低 20%），持续时间为目标自身的 2 次有效行动</td>
                <td class="py-1 pr-2">仅显示当前 Lv.3 满级正式效果，不构造或显示虚构的 Lv.4 预览</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §8.1 复利衰减表原文展示；上方 StatusPage 四档仍是展示台。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol18-drain-contract-original>
        <div class="font-bold text-lime-300 text-sm">VOL.18 §八 / §8.1 已实装「削减」合同细则与复利衰减公式（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">8.1 BattleAttributeDrain 正式常量与复利衰减公式</div>
        <div class="text-gray-300">依据 2026-10-22 已实装合同（证据 verification/story-drain-description-20261022），六大剧情技能中目前仅 【削减 (Attribute Drain / ATTR_DRAIN)】 开放养成说明与正式常量引用，其余五项（CLONE、PREDICTION、RELOAD、TACTICAL_SWITCH、SOUL_RESONANCE）保持原文、原节点高度与禁用状态。</div>
        <div class="font-bold text-cyan-100 text-[11px]">复利衰减计算公式</div>
        <div class="text-gray-300">每次对目标单一指定属性（HP / MP / 攻击 / 防御 / 魔力 / 精神 / 速度）施放【削减】时，嚴格基于目标当前剩余值 V_cur（而非基础上限 V_max）执行向下取整衰减，并强制保留正值下限 1（绝不直接因削减归零致死）：</div>
        <div class="font-mono text-amber-100">V_next = max(1, ⌊ V_cur × (1 - r_level, target) ⌋)</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：V_next = max(1, ⌊ V_cur × (1 - r_level, target) ⌋)"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">等级 (current_level)</th><th class="py-1 pr-2" scope="col">累计升级消耗 (SPP)</th><th class="py-1 pr-2" scope="col">普通敌人单次削减比例 r_normal</th><th class="py-1 pr-2" scope="col">Boss 单次削减比例 r_boss</th><th class="py-1 pr-2" scope="col">Lv.3 专属附加效果</th><th class="py-1 pr-2" scope="col">StatusPage 说明面板表现（节点高度 230）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">Lv.0（未取得）</td><td class="py-1 pr-2">0</td><td class="py-1 pr-2">—</td><td class="py-1 pr-2">—</td><td class="py-1 pr-2">—</td><td class="py-1 pr-2">显示“未取得”状态及 Lv.1（未取得） 下级效果预览</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">Lv.1</td><td class="py-1 pr-2">10</td><td class="py-1 pr-2">25%</td><td class="py-1 pr-2">5%</td><td class="py-1 pr-2">无</td><td class="py-1 pr-2">显示当前 Lv.1 正式比例，并标明 Lv.2（未取得） 下级预览</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">Lv.2</td><td class="py-1 pr-2">10 + 45 = 55</td><td class="py-1 pr-2">35%</td><td class="py-1 pr-2">8%</td><td class="py-1 pr-2">无</td><td class="py-1 pr-2">显示当前 Lv.2 正式比例，并标明 Lv.3（未取得） 下级预览</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">Lv.3（满级）</td><td class="py-1 pr-2">55 + 105 = 160</td><td class="py-1 pr-2">50%</td><td class="py-1 pr-2">12%</td><td class="py-1 pr-2">仅当指定削减属性为 HP 时，额外对目标施加 20% 破甲（防御力降低 20%），持续时间为目标自身的 2 次有效行动</td><td class="py-1 pr-2">仅显示当前 Lv.3 满级正式效果，不构造或显示虚构的 Lv.4 预览</td></tr>
          </tbody></table></div>
        <div class="text-[10px] text-gray-500">按 VOL.18 §8.1 原文照录；公式改写为单行可读形式。其余五项剧情技能仍保持未开放养成。</div>
      </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol18-data-contract-original>
        <div class="font-bold text-sky-300 text-sm">🧩 VOL.18 §六 数据契约与数据结构草案 (GDScript)（原文照录）</div>
        <div class="font-bold text-sky-200 text-[11px]">1. Boss 多形态数据定义 (<code>boss_phase_data.gd</code>)</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：1. Boss 多形态数据定义 (boss_phase_data.gd)">class_name BossPhaseData
extends Resource

@export var phase_index: int = 1
@export var phase_name: String = ""
@export var max_hp: int = 500000
@export var attack_power: int = 3500
@export var defense: int = 2200
@export var speed: int = 180
@export var skills: Array[String] = []
@export var phase_transition_anim: String = "transform_p1_to_p2"
@export var background_music: AudioStream</pre>
        <div class="font-bold text-sky-200 text-[11px]">2. 剧情技能数据结构 (<code>story_skill_data.gd</code>)</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" tabindex="0" role="region" aria-label="首领机制原文：2. 剧情技能数据结构 (story_skill_data.gd)">class_name StorySkillData
extends Resource

enum SkillType {
	CLONE,          # 克隆
	PREDICTION,     # 预判
	ATTR_DRAIN,     # 削减
	RELOAD,         # 重载
	TACTICAL_SWITCH,# 阵线交接
	SOUL_RESONANCE  # 战意共鸣
}

@export var skill_id: String
@export var skill_type: SkillType
@export var skill_name: String
@export var current_level: int = 0 # 0 ~ 3
@export var unlock_requirement_text: String = ""

# 升级所需剧情技能点常量
const UPGRADE_COSTS: Dictionary = {
	1: 10,
	2: 45,
	3: 105
}

func can_upgrade(available_points: int) -&gt; bool:
	if current_level &gt;= 3:
		return false
	var next_level: int = current_level + 1
	return available_points &gt;= UPGRADE_COSTS.get(next_level, 999999)

func get_next_upgrade_cost() -&gt; int:
	if current_level &gt;= 3:
		return 0
	return UPGRADE_COSTS.get(current_level + 1, 0)</pre>
        <div class="text-[10px] text-gray-500">按 VOL.18 §六 代码块原文照录；这是数据结构草案，不是引擎运行时。其余五项剧情技能仍保持未开放养成。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol18-portal-section9-original>
        <div class="font-bold text-cyan-100 text-[11px]">九、门户站点对照：削减复利与亡语抉择推演（非引擎运行时）</div>
        <div class="text-gray-400 italic">官网首领页工坊（#drain-reaper-studio）左栏对照本卷 §8.1，右栏对照《19_SKELETON_REAPER_MYTH.md》§8 / §11.2 / §15.1。它是削减次数滑杆和亡语 / 抉择数值预览，<strong class="text-gray-100">不是</strong>剧情技能战斗、StatusPage 养成页或骷髅 / 死神战役运行时。不得把推演结果写成 MPB-AC / SKR-AC 已通过。本工坊也<strong class="text-gray-100">不是</strong> VOL.03 深渊死神判官的天平裁决（那是 #vol03-boss-contract-studio，对照见《03_BOSS_TACTICS.md》§11），二者不得混同。同页首领工坊已有对照，此处不重复。文首「待落地」与 §8「削减已实装」的分层本批不裁定。</div>
        <ul class="list-disc pl-4 space-y-1 text-gray-300">
          <li><strong class="text-gray-100">入口</strong>：/vble/bosses#drain-reaper-studio</li>
          <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/BossTacticsView.vue（drainSequence / reaperExplosionDamage / reaperChoiceOptions）</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">9.1 已实现（官网展示）</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：9.1 已实现（官网展示）"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">合同</th><th class="py-1 pr-2" scope="col">官网行为</th><th class="py-1 pr-2" scope="col">说明</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8.1 复利公式与比例</td><td class="py-1 pr-2">默认 Lv.3、首领目标、初值 50,000、连放 5 次；V_next = max(1, floor(V_cur * (1 - r)))；Lv.1/2/3 普通 25%/35%/50%，首领 5%/8%/12%；累计 SPP 显示 10 / 55 / 160</td><td class="py-1 pr-2">与本节常量和公式一致，可演示保底 1（例如初值 3、Lv.3 普通）。滑杆 1～120,000 与 1～10 次是台上范围。没有属性下拉，不能演示「指定 HP 才破甲」。现于序列下方增加指定削减属性按钮（HP / MP / 攻击 / 防御 / 魔力 / 精神 / 速度）与「施放【削减】」：仅 Lv.3 且指定 HP 时显示破甲 20% 生效；「目标有效行动」计 1 次，第 2 次后移除；「眩晕/麻痹跳过回合」不计。再次施放是否刷新持续期文档未写，台上重新从 0 计。仍只是展示台</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8.1 StatusPage / Lv.3 破甲说明</td><td class="py-1 pr-2">Lv.1–2 旁注写显示当前比例及下一级「未取得」预览；Lv.3 写指定 HP 时附加 20% 破甲、持续目标自身 2 次有效行动，且不显示虚构 Lv.4</td><td class="py-1 pr-2">只是文案。没有 StatusPage 四档节点，也没有 Lv.0。现于破甲推演上方加 StatusPage 四档切换（Lv.0 ~ Lv.3）：Lv.0 显示未取得与 Lv.1（未取得）预览，Lv.1 / Lv.2 显示当前比例与下一级（未取得）预览，Lv.3 不显示 Lv.4，并附 §8.1 表中的比例与累计 SPP。§3.2 曾写破甲「持续 2 回合」，本节写「2 次有效行动」；台上跟随本节，两处口径未在此抹平</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.19 §15.1 亡语公式与三向奖励</td><td class="py-1 pr-2">默认英雄 MaxHP 4,500、Boss MATK 1,200、护盾开、抉择「死战」。和解伤害为 0；死战 / 封印按 floor(0.40×MaxHP)+floor(1.20×MATK)，护盾再乘 0.60，封印再乘 0.50。奖励为和解 40/80/12,000/5,000、死战 20/160/30,000/15,000、封印 30/120/20,000/8,000；后备 AP 显示为出战值的一半</td><td class="py-1 pr-2">与 VOL.19 §15.1 / §11.2 方向一致。护盾是单一开关，未演示防御姿态或其他减伤。封印乘 0.50 跟随 §15.1「伤害减半」；§9.2 写的是「自爆伤害削减 60%」。两处未裁定，不以滑杆改写 VOL.19</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">9.2 未纳入或不得误读</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：9.2 未纳入或不得误读"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">对象</th><th class="py-1 pr-2" scope="col">出处</th><th class="py-1 pr-2" scope="col">当前状态</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">其余五项剧情技能、多形态小队接力与阶段锁血</td><td class="py-1 pr-2">本卷 §8.1 声明、§8.2、MPB-AC-04/05</td><td class="py-1 pr-2">不在本工坊。现于削减 / 亡语工坊末尾按 §3.2 原文加 CLONE / PREDICTION / RELOAD / TACTICAL_SWITCH / SOUL_RESONANCE 五张说明卡（定位、机制、Lv.1～3），并写明按 §8 保持未开放养成。现于阶段表上方按 §2.1～§2.4 原文加 170+ 形态门槛、车轮战继承、15 人三队与整顿/团灭接力规则展示；并按 §3.1 / §4.1 / §4.2 原文加获取途径与 SPP 升级消耗/产出展示。现于五项说明卡之后按 §8.2 原文加四类首领阶段/小队接力总表，并按 MPB-AC-04 验收例加阶段锁血与伤害溢出隔离推演（默认 9999 / 500 → 归零、拦截 9499、下一阶段 100% 满血）。现于同区按 MPB-AC-05 加三队接力推演：total_phases 2/4/6/7 切换（仅 &gt;5 开启 3 队 15 人），击破阶段打开【战区整顿面板】可上移/下移调换 Team A/B/C 出战顺序，当前出战小队团灭时切入下一存活队并保留 Boss 当前阶段剩余 HP，三队全灭判定 DEFEAT；并在削减 / 亡语工坊末尾按 §一 原文加系统概述、按 §五 原文逐行照录多形态多小队战斗时序、按 §七 原文加四阶段实施分期、按 §8.3 原文加 MPB-AC-01～05 验收清单；现于 §8.2 阶段接力卡末尾按 §2.4 原文照录队伍轮换、阶段整顿与团灭接力流程图的 mermaid 源码；现于 VOL.18 §一 / §五 / §七 / §8.3 原文卡之后按 §8.1 原文加削减等级、累计消耗与 StatusPage 表现表；§2 摘录卡之后按 VOL.18 §二 原文照录多形态战斗机制（§2.1～§2.4，含 §2.4 mermaid 源码）</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">六形态弱点加价、HP&amp;lt;20% 的 500% 超载、分身隔离、五匙洗牌</td><td class="py-1 pr-2">VOL.19 文首页眉、§6 / §7 / §10、SKR-AC-01/02/05</td><td class="py-1 pr-2">现于体型推演上方按 VOL.19 §7.1～§7.3 原文加分身上限表与隔离/真假识别说明；已在本工坊两栏下方加推演：形态 0～5 按钮与「随机变相」，显示 §3.2 加价属性与倍率；现于该推演上方按 VOL.19 §3.1 原文加六形态定义与外观/加价条文展示；并按 VOL.19 §4.1 / §4.2 原文加三大召徕池与容量/冷却规则展示；并按 VOL.19 §5.1 / §5.2 原文加商店可购魔法表与形态共鸣加成展示；并按 VOL.19 §6 / §8.1 原文加双阶段狂暴阈值与临界自爆结算条文展示；并按 VOL.19 §9.1 / §9.2 / §10.1 原文加三项剧情抉择矩阵与三大掉落/五匙之谜展示；并按 VOL.19 §11.1～§11.3 原文加 SPP/AP/EXP/金币倾斜矩阵与真钥匙宝库二次爆发展示；HP 百分比滑杆，&lt; 20% 显示 500% 超载与分身大阵；体型 small～boss 显示 §7.1 分身上限，攻击分身 / 本体 / 群体攻击按 §7.2 隔离；五匙 Slot 0～4 每次洗牌随机真钥匙。仍只是展示台；并按 VOL.19 §2 原文加双重身份对照表，按 §10.2～§10.5、§11.4 原文加五匙洗牌规则、暗喻线索表、误用惩罚、鉴别途径与结算资格说明；并在三项剧情抉择卡之后按 VOL.19 §9.3 原文加剧情标志位与章节场景联动说明，不建立好感度关系值；并在 §3.1 六形态卡之后按 VOL.19 §3.2 / §3.3 原文加随机变相触发契机、抽取规则与弱点加价表展示，不执行随机抽取；并在双重身份表之前按 VOL.19 §1 原文加系统概述十条、§12.1 完整生命周期时序逐行照录，以及 §15.1 八子系统公式速查表、§15.2 SKR-AC-01～05 与 §14 七阶段实施路线；并在 §8.1 亡语卡之后按 VOL.19 §8.2 原文加全员波及逻辑与战术博弈应对（同归于尽风险与三条破局战术指引）；并在 §7.1～§7.3 分身卡之后按 VOL.19 §3.1、§3.2、§4.1、§六、§7.2、§8.1、§9.2、§10.1、§10.2、§10.4、§11.1 原文照录各节示意图与流程图源码；现于 VOL.19 示意图原文卡之后按 §九 三项分支结算矩阵表与 §11.2 原文加两张抉择矩阵表（上方抉择表与点数表为台上摘录）；现于 §4 召唤体系摘录卡之后按 VOL.19 §四 原文照录全图鉴怪物与既往 Boss 召唤体系（含 §4.1 mermaid 源码）；分身卡之后按 VOL.19 §六 / §七 原文照录双阶段狂暴与体型制约分身机制；§3.2 / §3.3 卡之后按 VOL.19 §三 原文照录六大形态随机流变系统（§3.1～§3.3，含 mermaid 源码与弱点加价表）；§10.2～§10.5 卡之后按 VOL.19 §十 原文照录战利品掉落与五匙辨真（§10.1～§10.5，含 mermaid 源码与钥匙特征表）；§11 卡之后按 VOL.19 §十一 原文照录养成资源结算与点数获取体系（§11.1～§11.4）；§5 卡之后按 VOL.19 §五 原文照录商店可购魔法与形态协同施法（§5.1 / §5.2）</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">全队殉爆团灭、party_wiped_out、专属掉落与 NPC 去向</td><td class="py-1 pr-2">VOL.19 §8.1、SKR-AC-04、§9.2</td><td class="py-1 pr-2">只显示单人承伤与奖励数字，不是战役结算。现于结算器下方加全员推演：4 名队员各有 HP 滑杆与 protect / shell 勾选，「Boss HP 归零 · 结算殉爆」按 §8.1 只波及存活队员、已倒地不追加受创，全员归零发 party_wiped_out 判战败，否则 survived_explosion 险胜；和解不触发自爆并按 §9.2 恢复 50% HP/MP；三向抉择的专属掉落与 NPC 状态按 §9.2 表列出；§8.2 卡之后按 VOL.19 §八 原文照录亡语绝杀临界自爆（§8.1 / §8.2，含 mermaid 源码）</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页 #vol03-boss-contract-studio</td><td class="py-1 pr-2">《03_BOSS_TACTICS.md》§11</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本工坊，不在此重复首领 / 天平 / 源氏</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">9.3 门户展示验收对照</div>
        <div class="overflow-x-auto" tabindex="0" role="region" aria-label="首领数据表格：9.3 门户展示验收对照"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">编号</th><th class="py-1 pr-2" scope="col">验收项</th><th class="py-1 pr-2" scope="col">判定方式（针对本联合推演工坊，不是引擎，亦不关闭条文冲突）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DRS-PORTAL-01</td><td class="py-1 pr-2">削减比例、累计 SPP 与保底 1 的公式可对上 §8.1</td><td class="py-1 pr-2">默认 Lv.3 / 首领 / 初值 50,000 / 连放 5 次：比例 12%、SPP 160，序列为 44,000 → 38,720 → 34,073 → 29,984 → 26,385。初值 3、Lv.3 普通连续两次均为 1。不能把旁注写成 StatusPage 或 MPB-AC 已通过</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DRS-PORTAL-02</td><td class="py-1 pr-2">亡语承伤与三向奖励可对上 VOL.19 §15.1 / §11.2</td><td class="py-1 pr-2">默认 MaxHP 4,500、MATK 1,200、护盾开、死战时承伤 1,944；和解为 0；切到封印为 972（先 ×0.60 再 ×0.50）。三向奖励数字与 §11.2 一致。§9.2「削减 60%」仍以 VOL.19 正文并存，本批不裁定</td></tr>
          </tbody>
        </table></div>
      <div class="text-[10px] text-gray-500">按 VOL.18 §九～§9.3 原文照录；门户对照说明，展示不代表验收已通过。条文冲突不在此关闭。</div>
    </div>
    </div>

    <!-- 难度分层筛选与检索 -->
    <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-col xl:flex-row gap-4 items-stretch xl:items-center justify-between">
      <div class="flex flex-wrap items-center gap-2" role="group" aria-label="按攻坚难度筛选首领">
        <span class="text-xs text-gray-400 font-semibold mr-1">攻坚难度:</span>
        <button
          v-for="tier in tiers"
          :key="tier.id"
          type="button"
          :aria-pressed="activeTier === tier.id"
          class="px-3 py-1 rounded-lg text-xs font-medium transition-all"
          :class="activeTier === tier.id ? 'bg-rose-600 text-white shadow-[0_0_10px_rgba(225,29,72,0.5)]' : 'bg-slate-800 text-gray-400 hover:text-gray-200'"
          @click="activeTier = tier.id"
        >
          {{ tier.name }}
        </button>
      </div>

      <div class="flex items-center gap-3">
        <n-input
          v-model:value="searchKeyword"
          :input-props="{ 'aria-label': '搜索首领' }"
          placeholder="搜索首领、杀招、弱点、秘境..."
          size="small"
          clearable
          class="w-full xl:w-64"
        >
          <template #prefix><span aria-hidden="true">🔍</span></template>
        </n-input>
      </div>
    </div>

    <!-- 首领卡片网格 -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div
        v-for="boss in filteredBosses"
        :key="boss.id"
        class="rounded-xl bg-[#0f1422]/90 border transition-all duration-300 p-5 flex flex-col justify-between hover:shadow-[0_0_20px_rgba(239,68,68,0.2)]"
        :class="selectedBossId === boss.id ? 'border-rose-500 shadow-[0_0_15px_rgba(244,63,94,0.3)] ring-1 ring-rose-500/50' : 'border-slate-800 hover:border-slate-700'"
      >
        <div class="space-y-3.5">
          <!-- 卡片头部 -->
          <div class="flex items-start justify-between gap-2">
            <div>
              <div class="flex items-center gap-2">
                <span class="text-2xl" aria-hidden="true">{{ getBossIcon(boss.tier) }}</span>
                <h2 class="font-bold text-base text-rose-400">{{ boss.name }}</h2>
              </div>
              <div class="text-xs text-gray-400 mt-0.5">「{{ boss.title }}」</div>
            </div>
            <n-tag size="small" :type="getTierTagType(boss.tier)">
              {{ boss.tier }}
            </n-tag>
          </div>

          <!-- 战场与生命值概览 -->
          <div class="flex flex-wrap justify-between items-center gap-x-3 gap-y-1 text-xs text-gray-400 bg-slate-900/80 p-2.5 rounded-lg border border-slate-800/80 break-words">
            <span>📍 驻留战场: <strong class="text-gray-200">{{ boss.location }}</strong></span>
            <span>❤️ 总生命力: <strong class="text-amber-400 font-mono">{{ boss.hp }}</strong></span>
          </div>

          <!-- 弱点与破绽 -->
          <div class="text-xs">
            <span class="text-purple-400 font-bold">🎯 弱点与破绽: </span>
            <span class="text-cyan-300 font-medium">{{ boss.weakness }}</span>
          </div>

          <!-- 核心机制与杀招 -->
          <div class="p-3 bg-red-950/30 border border-red-900/40 rounded-lg space-y-1">
            <div class="text-xs text-red-400 font-bold flex items-center gap-1.5">
              <span>⚠️ 核心转阶段机制与狂暴杀招:</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">{{ boss.keyGimmick }}</p>
          </div>

          <!-- 破阵方案 -->
          <div class="p-3 bg-blue-950/30 border border-blue-900/40 rounded-lg space-y-1">
            <div class="text-xs text-cyan-400 font-bold flex items-center gap-1.5">
              <span>🛡️ 推荐战术构筑与破阵方案:</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">{{ boss.strategy }}</p>
          </div>

          <!-- 击破战利品 -->
          <div class="text-xs text-yellow-300/90 pt-1 border-t border-slate-800">
            🎁 击破掉落/偷取: <strong class="text-white">{{ boss.rewards }}</strong>
          </div>
        </div>

        <!-- 底部快捷载入与独立战术详单跳转按钮 -->
        <div class="pt-4 mt-3 border-t border-slate-800/80 flex flex-wrap items-center justify-between gap-2">
          <span class="text-[11px] font-mono text-cyan-300 font-bold">阶段: {{ boss.phases }} 阶转相</span>
          <div class="boss-card-actions flex items-center gap-2">
            <router-link custom :to="'/vble/boss-tactics/' + boss.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="error" size="small" round secondary class="shadow-sm vble-nav-link" :aria-label="'查看独立战术详单 → ' + boss.name">
                <template #icon><span>📑</span></template>
                查看独立战术详单 →
              </n-button>
            </router-link>
            <button :aria-pressed="selectedBossId === boss.id"
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1"
              :class="selectedBossId === boss.id ? 'bg-rose-500 text-white font-bold shadow-md' : 'bg-slate-800 text-rose-300 hover:bg-slate-700 border border-slate-700'"
              @click="selectForSimulation(boss.id)" :aria-label="(selectedBossId === boss.id ? '正在推演：' : '载入沙盘：') + boss.name"
            >
              <span>{{ selectedBossId === boss.id ? '✓ 正在推演' : '⚔️ 载入沙盘' }}</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="filteredBosses.length === 0" class="text-center py-12 bg-slate-900/90 border border-slate-800 rounded-xl space-y-2" role="status">
      <p class="text-gray-200 font-bold">暂无匹配的首领资料</p>
      <p class="text-xs text-gray-400">可尝试重置难度筛选或清除搜索关键词</p>
      <n-button size="small" type="primary" secondary @click="resetBossSearch">重置筛选</n-button>
    </div>
    <div v-else-if="activeTier !== 'all' || String(searchKeyword ?? '').trim()" class="flex flex-wrap items-center justify-between gap-2">
      <span class="text-xs text-gray-300" role="status">匹配 {{ filteredBosses.length }} / {{ bossList.length }} 位首领</span>
      <n-button size="small" quaternary @click="resetBossSearch">重置筛选</n-button>
    </div>

    <!-- 核心实机推演沙盘：首领攻坚与转阶段机制演练工坊 -->
    <div id="raid-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#120e17] via-[#171220] to-[#0d0a14] border border-rose-500/40 shadow-[0_0_30px_rgba(244,63,94,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30">
              RAID SIMULATION STUDIO
            </span>
            <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2">
              <span>🎯</span> 首领攻坚沙盘：转阶段轴与硬核克制推演
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            动态对齐 Godot 引擎 boss_tactics_battle.gd 机制树：推演首领生命百分比衰减、狂暴杀招触发门禁与针对装配生存率。
          </p>
        </div>

        <div class="flex items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetStudioParams">
            重置参数
          </n-button>
          <n-button size="small" type="error" class="font-bold shadow" @click="triggerOneClickAttack">
            ⚔️ 全力开火斩杀
          </n-button>
        </div>
      </div>

      <!-- 控制面板与输入栅格 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 第 1 栏：目标首领与当前阶段血量 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-rose-400 flex items-center gap-2">
            <span>👹</span> 首领状态配置 (Boss Status)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <span id="boss-tactics-selected-boss-id-label" class="text-gray-400 block mb-1">选定攻坚首领 (Target Boss)</span>
              <n-select aria-label="选定攻坚首领 (Target Boss)" aria-labelledby="boss-tactics-selected-boss-id-label"
                v-model:value="selectedBossId"
                :options="bossSelectOptions"
                size="small" v-control-label="'选定攻坚首领 (Target Boss)'"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>首领当前生命值百分比 (HP %):</span>
                <span class="font-mono text-rose-400 font-bold text-sm">{{ bossHpPercent }}%</span>
              </div>
              <n-slider aria-label="首领当前生命值百分比 (HP %) 滑杆" v-model:value="bossHpPercent" :min="1" :max="100" :step="1" v-control-label="'首领当前生命值百分比 (HP %) 滑杆'" />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>奥丁斩铁倒计时 (若适用):</span>
                <span class="font-mono text-amber-400 font-bold">{{ odinCountdown }} 秒 / 60 秒</span>
              </div>
              <n-slider aria-label="奥丁斩铁倒计时 (若适用) 滑杆" v-model:value="odinCountdown" :min="0" :max="60" :step="5" v-control-label="'奥丁斩铁倒计时 (若适用) 滑杆'" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">首领进入【狂暴/蓄力状态】:</span>
                <n-switch aria-label="首领进入【狂暴/蓄力状态】" v-model:value="isBossEnraged" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">翼手龙处于【双翼敛合】闭翼反击:</span>
                <n-switch aria-label="翼手龙处于【双翼敛合】闭翼反击" v-model:value="isWingRaptorClosed" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 2 栏：队伍装配与战术防线 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-cyan-300 flex items-center gap-2">
            <span>🛡️</span> 队伍配装与特化防线 (Loadout Defense)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <span id="boss-tactics-active-dps-strategy-label" class="text-gray-400 block mb-1">主力核心输出战术 (Primary DPS Strategy)</span>
              <n-select aria-label="主力核心输出战术 (Primary DPS Strategy)" aria-labelledby="boss-tactics-active-dps-strategy-label"
                v-model:value="activeDpsStrategy"
                :options="dpsStrategyOptions"
                size="small" v-control-label="'主力核心输出战术 (Primary DPS Strategy)'"
              />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">全员装备【珊瑚戒指】(防水灭世海啸):</span>
                <n-switch aria-label="全员装备【珊瑚戒指】(防水灭世海啸)" v-model:value="hasCoralRings" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">全员装备【缎带】(免死/免混乱/免石化):</span>
                <n-switch aria-label="全员装备【缎带】(免死/免混乱/免石化)" v-model:value="hasRibbons" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">常驻【卡邦库尔魔法反射壁】:</span>
                <n-switch aria-label="常驻【卡邦库尔魔法反射壁】" v-model:value="hasReflectActive" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">时魔道士开启【极速全体加速 (Hastega)】:</span>
                <n-switch aria-label="时魔道士开启【极速全体加速 (Hastega)】" v-model:value="hasHastegaBuff" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 3 栏：攻坚胜率与机制结算指标 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-rose-950/40 to-slate-900 border border-rose-500/30 flex flex-col justify-between space-y-4">
          <div>
            <div class="text-sm font-bold text-rose-300 flex items-center justify-between">
              <span class="flex items-center gap-2"><span>📊</span> 战局推演指标 (Raid Verdict)</span>
              <n-tag size="tiny" :type="raidResult.isWipeRisk ? 'error' : 'success'">
                {{ raidResult.isWipeRisk ? '高危灭团预警' : '胜券在握 · 稳固破阵' }}
              </n-tag>
            </div>

            <div class="mt-4 space-y-3">
              <!-- 胜率评级 -->
              <div class="p-3 bg-slate-950/70 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">综合破阵胜率评分 (Victory Probability)</div>
                <div class="text-3xl font-black font-mono mt-1 tracking-wider" :class="raidResult.scoreColor">
                  {{ raidResult.winRate }}% [评级: {{ raidResult.grade }}]
                </div>
                <div class="text-[10px] text-gray-500 mt-1">
                  {{ raidResult.gradeSummary }}
                </div>
              </div>

              <!-- 当前阶段与致死灭团技 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-amber-400 font-bold flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
                  <span>当前转阶段杀招:</span>
                  <span class="text-rose-400 font-mono font-bold">{{ raidResult.currentPhaseName }}</span>
                </div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ raidResult.incomingGimmickDesc }}
                </div>
              </div>

              <!-- 防守与反制结论 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-cyan-400 font-bold">破防对策命中度:</div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ raidResult.counterMeasureStatus }}
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 text-[10px] text-gray-500 border-t border-slate-800 flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span>引擎算法: boss_tactics_battle.gd</span>
            <span class="text-rose-400">VBLE Raid Engine v2.2.209</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 关键神装克制矩阵 (Hard Counter Matrix) -->
    <div class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
      <div class="flex items-center gap-2">
        <span class="text-xl">💎</span>
        <h2 class="text-lg font-bold text-white">针对性神装克制法则 (Hard Counter Matrix)</h2>
      </div>
      <p class="text-xs text-gray-400">
        面对顶级首领的不可抗毁灭机制，携带指定关键装备或职业技能即可瞬间化解必死杀招。
      </p>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 pt-2">
        <div
          v-for="hc in hardCounters"
          :key="hc.bossName"
          class="p-4 rounded-xl bg-slate-950/70 border border-slate-800/90 space-y-2 hover:border-rose-500/40 transition-all"
        >
          <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span class="font-bold text-rose-300 text-sm flex items-center gap-1.5">
              <span>{{ hc.icon }}</span>
              <span>{{ hc.bossName }}</span>
            </span>
            <n-tag size="tiny" type="error">{{ hc.killGimmick }}</n-tag>
          </div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-xs text-cyan-300 font-semibold">
            🛡️ 绝对克制方案: {{ hc.counterGear }}
          </div>
          <p class="text-xs text-gray-400 leading-relaxed">{{ hc.effect }}</p>
        </div>
      </div>
    </div>

    <!-- 专区 4: 首领多阶段伤害轴与狂暴时间轴演练工坊 (Boss Phase Timeline Studio) -->
    <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1a0f1d] via-[#150d18] to-[#0c0812] border border-rose-500/40 shadow-2xl space-y-6">
      <div class="boss-timeline-header flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-4">
        <div class="min-w-0">
          <div class="flex items-center gap-2 flex-wrap">
            <span class="text-2xl">⏱️</span>
            <h2 class="text-lg sm:text-xl font-black text-white text-glow-amber">首领多阶段机制轴与狂暴倒计时推演工坊 (Boss Timeline Studio)</h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            可视化复盘新·埃克斯迪斯、神龙、欧米茄与吉尔伽美什的秒级出招轴，演练大爆炸判定帧、开局海啸吸收帧与狂暴软灭团应对窗口。
          </p>
        </div>
        <div class="boss-timeline-tags flex flex-wrap items-center gap-2">
          <n-tag type="error" round size="small">秒级高精时间轴</n-tag>
          <n-tag type="warning" round size="small">阶段硬狂暴预警</n-tag>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 首领时间轴选择与播放控制 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <span class="text-xs font-bold text-rose-400 block flex items-center gap-1.5">
            <span>👹</span>
            <span>首领出招时间轴选择 (Timeline Scenario)</span>
          </span>

          <div class="space-y-3 text-xs">
            <div>
              <label for="boss-tactics-selected-timeline-boss" class="text-gray-400 block mb-1">选择攻坚战役时间轴:</label>
              <select id="boss-tactics-selected-timeline-boss" name="boss-tactics-selected-timeline-boss" aria-label="选择攻坚战役时间轴"
                v-model="selectedTimelineBoss"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-gray-200 rounded-lg p-2 focus:border-rose-400 focus:outline-none"
                @change="resetTimelinePlayback"
              >
                <option v-for="t in timelineBossOptions" :key="t.id" :value="t.id">
                  {{ t.name }} ({{ t.title }})
                </option>
              </select>
            </div>

            <!-- 播放进度与拖动条 -->
            <div class="space-y-1.5 pt-2">
              <div class="flex justify-between items-center text-xs">
                <span class="text-gray-400">战斗流逝时间 (Timeline Elapsed):</span>
                <span class="font-mono text-rose-400 font-bold text-sm">{{ currentTimelineSec.toFixed(1) }}s / 80.0s</span>
              </div>
              <n-slider aria-label="战斗流逝时间 (Timeline Elapsed) 滑杆" v-model:value="currentTimelineSec" :min="0" :max="80" :step="0.5" v-control-label="'战斗流逝时间 (Timeline Elapsed) 滑杆'" />
            </div>

            <div class="flex gap-2 pt-2">
              <button :aria-pressed="isTimelinePlaying"
                type="button"
                class="w-full py-2.5 rounded-lg bg-gradient-to-r from-rose-500 to-amber-500 hover:brightness-110 active:scale-98 text-slate-950 font-black text-xs transition-all shadow-md cursor-pointer flex items-center justify-center gap-1.5"
                @click="toggleTimelinePlay"
              >
                <span>{{ isTimelinePlaying ? '⏸️ 暂停时间轴推演' : '▶️ 播放战局时间轴' }}</span>
              </button>
              <n-button size="small" secondary round @click="resetTimelinePlayback">
                🔄 重置
              </n-button>
            </div>
          </div>
        </div>

        <!-- 栏 2: 当前时刻机制高亮与战术对策解算 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-slate-950 to-slate-900 border border-rose-500/30 flex flex-col justify-between space-y-3">
          <div class="space-y-3">
            <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>🎯</span>
                <span>当前时刻致命机制 (Active Attack)</span>
              </span>
              <n-tag size="tiny" :type="currentMechanism.dangerType">{{ currentMechanism.dangerLevel }}</n-tag>
            </div>

            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1.5">
              <div class="text-sm font-bold text-rose-400 flex items-center gap-1.5">
                <span>{{ currentMechanism.icon }}</span>
                <span>{{ currentMechanism.name }} (时刻: {{ currentMechanism.timeSec }}s)</span>
              </div>
              <p class="text-xs text-gray-300 leading-relaxed">
                {{ currentMechanism.description }}
              </p>
            </div>

            <div class="p-2.5 rounded bg-blue-950/40 border border-blue-500/40 space-y-1 text-xs">
              <div class="font-bold text-cyan-300">🛡️ 队伍黄金反制窗口 (Counter Window):</div>
              <div class="text-gray-300 text-[11px] leading-relaxed">
                {{ currentMechanism.counterMeasure }}
              </div>
            </div>
          </div>

          <div class="text-[10px] text-gray-500 font-mono text-right">
            阶段: {{ currentMechanism.phase }} · 规避率: {{ currentMechanism.avoidRate }}%
          </div>
        </div>

        <!-- 栏 3: 全程时间轴节点路线图 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-col justify-between space-y-3">
          <div class="space-y-2">
            <span class="text-xs font-bold text-gray-300 block">战役关键杀招时序表 (Key Event Nodes):</span>
            <div class="space-y-1.5 max-h-48 overflow-y-auto pr-1" tabindex="0" role="region" aria-label="战役关键杀招时序表 (Key Event Nodes)">
              <div role="button" tabindex="0" :aria-pressed="currentTimelineSec >= node.timeSec && currentTimelineSec < node.timeSec + 8" @keydown.enter.self.prevent="currentTimelineSec = node.timeSec" @keydown.space.self.prevent @keyup.space.self.prevent="currentTimelineSec = node.timeSec"
                v-for="node in currentTimelineNodes"
                :key="node.name + node.timeSec"
                class="p-2 rounded text-xs transition-all border flex items-center justify-between cursor-pointer flex-wrap gap-x-2 gap-y-1"
                :class="currentTimelineSec >= node.timeSec && currentTimelineSec < node.timeSec + 8 ? 'bg-rose-950/80 border-rose-400 text-white font-bold shadow-[0_0_8px_rgba(244,63,94,0.4)]' : 'bg-slate-950/60 border-slate-800/80 text-gray-400 hover:text-gray-200'"
                @click="currentTimelineSec = node.timeSec"
              >
                <div class="flex items-center gap-1.5 min-w-0">
                  <span class="text-sm shrink-0" aria-hidden="true">{{ node.icon }}</span>
                  <span class="min-w-0">{{ node.name }}</span>
                </div>
                <span class="font-mono text-[11px] text-amber-400 shrink-0">{{ node.timeSec }}s</span>
              </div>
            </div>
          </div>

          <div class="p-2 rounded bg-slate-950/80 border border-slate-800 text-[11px] text-gray-400">
            提示：点击任意时序节点可立即将进度拨至该机制触发时刻。
          </div>
        </div>
      </div>
    </div>

    <!-- 专区 5: 全息四阶段狂暴破盾与团队战术连携解算沙盘 (Boss Enrage Stagger & Tactical Synergy Studio) -->
    <div id="stagger-synergy-studio" class="p-6 rounded-2xl bg-gradient-to-br from-slate-950 via-rose-950/20 to-slate-950 border border-rose-500/40 shadow-2xl space-y-6">
      <!-- 头部导览与操作 -->
      <div class="border-b border-rose-900/40 pb-4 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="text-2xl">⚡</span>
            <h2 class="text-xl sm:text-2xl font-black text-rose-300">
              全息四阶段狂暴破盾与团队战术连携解算沙盘
            </h2>
            <n-tag size="small" type="error" round strong>Stagger Matrix 4.6 LTS</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            模拟史诗首领进入狂暴读条阶段的绝对护盾抗性；编排四位主角的极限输出与辅助连携，实时推演破盾时机、灭团容错与瘫痪易伤虚弱窗口！
          </p>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          <n-button size="small" secondary type="warning" @click="applyStaggerPreset('reset')">
            🔄 重置战术
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportStaggerCert">
            📜 导出狂暴破盾攻坚方案书
          </n-button>
        </div>
      </div>

      <!-- 快速战术预设套用 -->
      <div class="flex items-center gap-2 flex-wrap">
        <span class="text-xs font-bold text-gray-400">⚔️ 官方经典极限绝境战术套用:</span>
        <button :aria-pressed="selectedStaggerPresetId === preset.id"
          v-for="preset in staggerPresets"
          :key="preset.id"
          type="button"
          class="px-2.5 py-1 text-xs rounded border transition-all cursor-pointer flex items-center gap-1"
          :class="selectedStaggerPresetId === preset.id
            ? 'bg-rose-950/80 border-rose-400 text-white font-bold shadow-md shadow-rose-500/20 ring-1 ring-rose-400/50'
            : 'bg-slate-950/80 border-slate-800 text-gray-300 hover:border-slate-700'"
          @click="applyStaggerPreset(preset.id)"
        >
          <span>{{ preset.icon }}</span>
          <span>{{ preset.name }}</span>
        </button>
      </div>

      <!-- 首领狂暴护盾状态与读条倒计时 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 p-4 rounded-xl bg-slate-900/80 border border-slate-800">
        <!-- 靶标首领切换 -->
        <div class="space-y-1.5">
          <label for="boss-tactics-selected-stagger-boss-id" class="text-xs font-bold text-gray-300 flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span>👹 破盾靶标首领:</span>
            <span class="text-[10px] text-amber-400 font-mono">{{ currentStaggerBoss.weakness }}</span>
          </label>
          <select id="boss-tactics-selected-stagger-boss-id" name="boss-tactics-selected-stagger-boss-id" aria-label="破盾靶标首领"
            v-model="selectedStaggerBossId"
            class="w-full bg-slate-950 border border-slate-800 rounded-lg p-2 text-xs text-white focus:outline-none focus:border-rose-400"
          >
            <option v-for="b in staggerBossList" :key="b.id" :value="b.id">
              {{ b.name }} (狂暴盾: {{ b.shieldHp.toLocaleString() }} HP)
            </option>
          </select>
        </div>

        <!-- 狂暴读条倒计时滑块 -->
        <div class="space-y-1.5">
          <div class="flex justify-between items-center text-xs flex-wrap gap-x-2 gap-y-1">
            <span class="font-bold text-rose-400">灭团读条倒计时 (Cast Time):</span>
            <span class="font-mono font-bold text-amber-300">{{ staggerCastTimeSec }} 秒</span>
          </div>
          <input id="boss-tactics-stagger-cast-time-sec" name="boss-tactics-stagger-cast-time-sec" aria-label="灭团读条倒计时 (Cast Time)"
            type="range"
            min="6"
            max="25"
            step="1"
            v-model.number="staggerCastTimeSec"
            class="w-full accent-rose-400 cursor-pointer"
          />
          <div class="flex justify-between text-[9px] text-gray-500">
            <span>6s 极限高压</span>
            <span>15s 标准竞速</span>
            <span>25s 充裕窗口</span>
          </div>
        </div>

        <!-- 护盾弱点乘区状态 -->
        <div class="space-y-1 p-2.5 rounded-lg bg-slate-950 border border-slate-800 text-xs">
          <div class="text-gray-400 flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span>核心致命弱点:</span>
            <span class="text-cyan-300 font-bold font-mono">{{ currentStaggerBoss.weaknessTag }}</span>
          </div>
          <div class="text-gray-400 flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span>破防弱点倍率:</span>
            <span class="text-emerald-400 font-bold font-mono">+{{ currentStaggerBoss.weaknessBonus }}% 伤害加成</span>
          </div>
          <div class="text-gray-400 flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <span>狂暴灭团绝技:</span>
            <span class="text-rose-400 font-bold min-w-0" :title="currentStaggerBoss.wipeSkill">{{ currentStaggerBoss.wipeSkill }}</span>
          </div>
        </div>
      </div>

      <!-- 参战主角指令编排与右侧连携破盾解算 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧：主角动作指令选择器 -->
        <div class="lg:col-span-7 p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
            <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>👥</span> {{ squadCounterLoadout.length }} 大契约英雄攻坚指令编排 (Hero Commands):
            </div>
            <span class="text-[10px] text-gray-400">单轮并发连携输出</span>
          </div>

          <div class="space-y-2.5">
            <!-- 英雄 1: 巴兹 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="text-base">⚔️</span>
                <div>
                  <div class="text-xs font-bold text-white">巴兹 (Bartz) · 自由人主攻</div>
                  <div class="text-[10px] text-gray-400">双持诸神之黄昏 + 正宗</div>
                </div>
              </div>
              <select id="boss-tactics-hero1-action" name="boss-tactics-hero1-action" aria-label="巴兹 (Bartz) · 自由人主攻"
                v-model="hero1Action"
                class="bg-slate-900 border border-slate-700 rounded p-1.5 text-xs text-cyan-300 focus:outline-none"
              >
                <option value="rapid_spellblade_thunder">⚡ 魔法剑雷牙 + 乱打八连击 (24000 DMG)</option>
                <option value="ragnarok_cleave">🗡️ 诸神之黄昏破空重斩 (15000 DMG)</option>
                <option value="rapid_holy">✨ 魔法剑圣灵 + 乱打八连击 (26000 DMG)</option>
                <option value="attack_normal">普攻平 A 双手挥击 (6000 DMG)</option>
              </select>
            </div>

            <!-- 英雄 2: 蕾娜 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="text-base">💧</span>
                <div>
                  <div class="text-xs font-bold text-white">蕾娜 (Lenna) · 时魔/白魔支援</div>
                  <div class="text-[10px] text-gray-400">贤者之杖 + 连续魔咏唱</div>
                </div>
              </div>
              <select id="boss-tactics-hero2-action" name="boss-tactics-hero2-action" aria-label="蕾娜 (Lenna) · 时魔/白魔支援"
                v-model="hero2Action"
                class="bg-slate-900 border border-slate-700 rounded p-1.5 text-xs text-amber-300 focus:outline-none"
              >
                <option value="dual_hastega_quick">⏳ 连续魔·群体加速 + 极速 (Hastega + Quick)</option>
                <option value="dualcast_holy">✨ 连续魔·双重神圣圣裁 (18000 DMG)</option>
                <option value="curaja_heal">💖 白魔法·圣灵大痊愈 (全队满血补满)</option>
                <option value="dispel_shield">🛡️ 驱魔·瓦解护盾护甲 (-30% 护盾防御)</option>
              </select>
            </div>

            <!-- 英雄 3: 法利斯 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="text-base">🏴‍☠️</span>
                <div>
                  <div class="text-xs font-bold text-white">法利斯 (Faris) · 忍者机动暗杀</div>
                  <div class="text-[10px] text-gray-400">佐助之刀 + 极速身法</div>
                </div>
              </div>
              <select id="boss-tactics-hero3-action" name="boss-tactics-hero3-action" aria-label="法利斯 (Faris) · 忍者机动暗杀"
                v-model="hero3Action"
                class="bg-slate-900 border border-slate-700 rounded p-1.5 text-xs text-emerald-300 focus:outline-none"
              >
                <option value="zeninage_burst">💰 金币狂掷·真伤倾泻 (Zeninage 19998 DMG)</option>
                <option value="ninja_thunder_scroll">📜 秘术·轰天雷遁之卷 (12000 雷伤)</option>
                <option value="shadow_clone">👤 暗影分身·完全免疫下 2 次物理反制</option>
                <option value="knife_slice">🔪 双持小刀极速轻刺 (5500 DMG)</option>
              </select>
            </div>

            <!-- 英雄 4: 可露儿 -->
            <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="text-base">✨</span>
                <div>
                  <div class="text-xs font-bold text-white">可露儿 (Krile) · 召唤/药剂师奇策</div>
                  <div class="text-[10px] text-gray-400">龙之髭 + 始源神印共鸣</div>
                </div>
              </div>
              <select id="boss-tactics-hero4-action" name="boss-tactics-hero4-action" aria-label="可露儿 (Krile) · 召唤/药剂师奇策"
                v-model="hero4Action"
                class="bg-slate-900 border border-slate-700 rounded p-1.5 text-xs text-purple-300 focus:outline-none"
              >
                <option value="bahamut_megaflare">🐉 契约幻兽·巴哈姆特亿万核爆 (19000 DMG)</option>
                <option value="dragon_breath_mix">🧪 药剂师神级调合·龙之逆鳞 (16000 穿透)</option>
                <option value="ramuh_judgement">⚡ 幻兽拉姆·裁决雷光 (13500 雷伤)</option>
                <option value="elixir_support">🧪 圣灵灵药·全队 MP 满格恢复</option>
              </select>
            </div>
          </div>
        </div>

        <!-- 右侧：实时破盾演练解算看板 -->
        <div class="lg:col-span-5 p-4 rounded-xl bg-slate-900/80 border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-rose-400 flex items-center gap-1.5">
                <span>📊</span> 战役狂暴破盾实时裁决
              </span>
              <n-tag size="tiny" :type="staggerSimResult.tagType">
                {{ staggerSimResult.status }}
              </n-tag>
            </div>

            <!-- 破盾进度看板 -->
            <div class="p-4 bg-slate-950 rounded-xl border border-slate-800 space-y-2">
              <div class="flex justify-between items-center text-xs">
                <span class="text-gray-400">狂暴护盾击破进度:</span>
                <span class="font-mono font-bold" :class="staggerSimResult.isBroken ? 'text-emerald-400' : 'text-amber-400'">
                  {{ staggerSimResult.damageDealt.toLocaleString() }} / {{ currentStaggerBoss.shieldHp.toLocaleString() }} HP
                </span>
              </div>
              <div class="w-full bg-slate-900 h-2.5 rounded-full overflow-hidden border border-slate-800">
                <div
                  class="h-full rounded-full transition-all duration-300"
                  :class="staggerSimResult.isBroken ? 'bg-gradient-to-r from-emerald-500 to-cyan-400' : 'bg-gradient-to-r from-amber-500 to-rose-500'"
                  :style="{ width: `${staggerSimResult.breakPercent}%` }"
                ></div>
              </div>
              <div class="flex justify-between text-[10px] text-gray-500">
                <span>破盾达成率: {{ staggerSimResult.breakPercent }}%</span>
                <span>预估耗时: {{ staggerSimResult.timeRequiredSec.toFixed(1) }}s / 倒计时 {{ staggerCastTimeSec }}s</span>
              </div>
            </div>

            <!-- 核心数据指标 -->
            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">单轮并发爆发总量:</span>
                <span class="font-mono font-bold text-rose-400">{{ staggerSimResult.damageDealt.toLocaleString() }} 点输出</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">弱点克制伤害加权:</span>
                <span class="font-mono font-bold text-cyan-300">+{{ staggerSimResult.weaknessBonusTotal.toLocaleString() }} DMG</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-400">瘫痪易伤虚弱窗口:</span>
                <span class="font-mono font-bold" :class="staggerSimResult.isBroken ? 'text-emerald-400' : 'text-gray-500'">
                  {{ staggerSimResult.isBroken ? '易伤 +200% (持续 8 秒)' : '未击破 (无虚弱)' }}
                </span>
              </div>
            </div>
          </div>

          <div class="p-2.5 rounded bg-black/40 border border-slate-800 text-[10px] text-gray-400 leading-relaxed">
            {{ staggerSimResult.summaryAdvice }}
          </div>
        </div>
      </div>
    </div>

    <!-- 专区 6: 深渊双神 (神龙 & 欧米茄) 极限双核协同试炼与极限连携推演工坊 (Void Dual Superbosses Trial Studio) -->
    <div id="dual-raid-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#240a0a] via-[#160c18] to-[#0a0d18] border border-rose-500/40 shadow-[0_0_35px_rgba(244,63,94,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-rose-950 pb-5">
        <div>
          <div class="flex items-center gap-2 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30">
              DUAL VOID SUPERBOSSES RAID STUDIO
            </span>
            <span class="text-xs text-gray-400 font-mono">v2.2.265 官方实机矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>⚡</span> 深渊双神极限双核协同试炼与极限连携推演工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            神龙 (大海啸/诸神黄昏守护) 与欧米茄 (波动炮/双防220钢铁巨神) 同屏协同狂暴！支持 {{ dualStancesList.length }} 种致命协同态势模拟、四人攻坚针对配装互锁、五阶段连续破盾与 SHA-256 方案书一键导出。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetDualRaidParams">
            🔄 重置试炼战局
          </n-button>
          <n-button size="small" secondary type="error" @click="triggerDualCataclysm">
            💥 引爆终焉灭世双重唱
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportDualRaidCertificate">
            📜 导出协同攻坚认证书
          </n-button>
        </div>
      </div>

      <!-- 三栏主推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 双核首领态势与护盾共鸣 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
              <span class="text-xs font-bold text-rose-300 flex items-center gap-1.5">
                <span>🐉🤖</span>
                <span>深渊双神实时协同态势</span>
              </span>
              <n-tag size="tiny" type="error">{{ currentDualStance.tag }}</n-tag>
            </div>

            <!-- 协同态势切换 -->
            <div class="space-y-1.5">
              <label for="boss-tactics-selected-dual-stance-id" class="text-[11px] text-gray-400 block">选择双核协同态势 (Synergy Stance):</label>
              <select id="boss-tactics-selected-dual-stance-id" name="boss-tactics-selected-dual-stance-id" aria-label="选择双核协同态势 (Synergy Stance)"
                v-model="selectedDualStanceId"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-rose-300 font-bold rounded-lg p-2 focus:border-rose-400 focus:outline-none"
              >
                <option v-for="s in dualStancesList" :key="s.id" :value="s.id">
                  {{ s.name }} (威胁: {{ s.threatLevel }})
                </option>
              </select>
            </div>

            <!-- 态势描述卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-rose-500/30 space-y-2 text-xs">
              <div class="flex items-center justify-between flex-wrap gap-x-2 gap-y-1">
                <span class="font-bold text-white flex items-center gap-1.5 text-sm">
                  <span>{{ currentDualStance.icon }}</span>
                  <span>{{ currentDualStance.name }}</span>
                </span>
                <span class="text-[10px] text-rose-400 font-mono font-bold">{{ currentDualStance.threatLevel }}</span>
              </div>
              <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentDualStance.description }}</p>
              <div class="p-2 rounded bg-rose-950/40 border border-rose-900/50 text-[11px] space-y-1">
                <div class="text-amber-300 font-bold flex items-center gap-1 flex-wrap">
                  <span>⚡ 灭团机制:</span>
                  <span>{{ currentDualStance.wipeGimmick }}</span>
                </div>
                <div class="text-cyan-300 text-[10px]">🛡️ 破解对策: {{ currentDualStance.solution }}</div>
              </div>
            </div>

            <!-- 双神血线与总共鸣盾 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2 text-xs">
              <div class="flex justify-between items-center flex-wrap gap-x-2 gap-y-1">
                <span class="text-gray-400">🐉 神龙剩余血量:</span>
                <span class="font-mono font-bold text-cyan-400">{{ shinryuHp.toLocaleString() }} / 55,000 HP</span>
              </div>
              <div class="flex justify-between items-center flex-wrap gap-x-2 gap-y-1">
                <span class="text-gray-400">🤖 欧米茄剩余血量:</span>
                <span class="font-mono font-bold text-amber-400">{{ omegaHp.toLocaleString() }} / 55,000 HP</span>
              </div>
              <div class="flex justify-between items-center pt-1 border-t border-slate-800 flex-wrap gap-x-2 gap-y-1">
                <span class="text-gray-400">🛡️ 双核共鸣护盾值:</span>
                <span class="font-mono font-bold text-rose-400">{{ combinedAegisShield.toLocaleString() }} 盾值</span>
              </div>
            </div>
          </div>

          <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs text-gray-400 flex-wrap gap-x-2 gap-y-1">
            <span>试炼阶段:</span>
            <span class="font-mono font-bold text-emerald-400">Phase {{ dualRaidPhase }} / 5 ({{ dualRaidPhaseTitle }})</span>
          </div>
        </div>

        <!-- 栏 2: 主角针对配装互锁与战术调度 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span>🛡️</span>
              <span>四人攻坚配装防具互锁</span>
            </span>
            <span class="font-mono text-xs text-emerald-400 font-bold">配装契合度 100%</span>
          </div>

          <!-- 四位主角针对槽位卡片 -->
          <div class="space-y-2 text-xs">
            <div
              v-for="hero in squadCounterLoadout"
              :key="hero.id"
              class="p-2.5 rounded bg-slate-950 border border-slate-800 flex items-start justify-between gap-2"
            >
              <div class="space-y-0.5">
                <div class="font-bold text-white flex items-center gap-1">
                  <span>{{ hero.avatar }}</span>
                  <span>{{ hero.name }} ({{ hero.job }})</span>
                </div>
                <div class="text-[10px] text-cyan-300 font-medium">⚔️ 战术动作: {{ hero.tactic }}</div>
                <div class="text-[10px] text-gray-400">🛡️ 核心神装: {{ hero.gear }}</div>
              </div>
              <n-tag size="tiny" type="success">{{ hero.counterTarget }}</n-tag>
            </div>
          </div>

          <!-- 团队防御指标 -->
          <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-1.5 text-xs">
            <div class="flex justify-between">
              <span class="text-gray-400">水属性海啸吸收率:</span>
              <span class="font-mono font-bold text-cyan-400">100% (珊瑚戒指全员装备)</span>
            </div>
            <div class="flex justify-between">
              <span class="text-gray-400">异常状态绝对免疫:</span>
              <span class="font-mono font-bold text-purple-300">100% (全员缎带 Ribbon)</span>
            </div>
            <div class="flex justify-between">
              <span class="text-gray-400">雷属性穿甲真伤加成:</span>
              <span class="font-mono font-bold text-amber-300">+250% (魔法剑雷牙+乱打)</span>
            </div>
          </div>
        </div>

        <!-- 栏 3: 五阶段协同推演输出与战报 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-rose-950/20 to-slate-900 border border-rose-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>五阶段实机推演战况</span>
              </span>
              <n-tag size="tiny" :type="isDualRaidVictory ? 'success' : 'error'">
                {{ isDualRaidVictory ? '🏆 试炼通关' : '⚔️ 激战中' }}
              </n-tag>
            </div>

            <!-- 阶段推进卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">总并发破核输出伤害 (Combined Burst)</div>
              <div class="text-2xl sm:text-3xl font-black font-mono mt-1 text-rose-400">
                {{ totalDualBurstDamage.toLocaleString() }}
              </div>
              <div class="text-[10px] text-emerald-400 mt-0.5">
                {{ dualRaidStatusNote }}
              </div>
            </div>

            <!-- 实时战况输出流 -->
            <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto font-mono text-gray-300" tabindex="0" role="region" aria-label="推演记录：实时战况输出流">
              <div v-for="(log, idx) in dualRaidLogs" :key="idx" class="flex items-start gap-1">
                <span class="text-rose-400 shrink-0">•</span>
                <span>{{ log }}</span>
              </div>
            </div>
          </div>

          <!-- 推演推进按钮 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-rose-600 via-amber-600 to-rose-600 hover:from-rose-500 hover:to-amber-500 text-slate-950 font-black text-xs transition-all shadow-lg cursor-pointer"
              @click="stepDualRaidPhase"
            >
              ⏩ 推进下一试炼阶段 (Phase {{ dualRaidPhase }} &rarr; {{ Math.min(5, dualRaidPhase + 1) }})
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Godot 4.6 LTS 核心实机代码展台 (三 Tab 切换) -->
    <div class="p-6 rounded-2xl bg-[#090d16] border border-slate-800 space-y-3">
      <div class="boss-core-src-head flex items-center justify-between flex-wrap gap-2">
        <div class="boss-core-src-title flex items-center gap-2">
          <span class="text-base">📜</span>
          <span class="font-mono text-sm font-bold text-rose-400">
            Godot 4.6 LTS 史诗首领机制与双核协同引擎架构
          </span>
          <n-tag size="tiny" type="info">纯读安全 · 零内存泄漏</n-tag>
        </div>
        <div class="src-tabs-row flex items-center gap-2">
          <!-- 三 Tab 切换 -->
          <div class="src-tabs-strip inline-flex p-0.5 bg-slate-900 rounded-lg border border-slate-800" role="tablist" aria-label="史诗首领机制源码" @keydown="handleBossTabKeydown">
            <button
              type="button"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeBossGodotTab === 'tactics' ? 'bg-rose-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeBossGodotTab = 'tactics'" id="boss-godot-tab-tactics" role="tab" :aria-selected="activeBossGodotTab === 'tactics'" :tabindex="activeBossGodotTab === 'tactics' ? 0 : -1" aria-controls="boss-godot-panel"
            >
              📄 boss_tactics_battle.gd
            </button>
            <button
              type="button"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeBossGodotTab === 'stagger' ? 'bg-rose-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeBossGodotTab = 'stagger'" id="boss-godot-tab-stagger" role="tab" :aria-selected="activeBossGodotTab === 'stagger'" :tabindex="activeBossGodotTab === 'stagger' ? 0 : -1" aria-controls="boss-godot-panel"
            >
              📄 boss_stagger_enrage_resolver.gd
            </button>
            <button
              type="button"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeBossGodotTab === 'dual_raid' ? 'bg-amber-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeBossGodotTab = 'dual_raid'" id="boss-godot-tab-dual-raid" role="tab" :aria-selected="activeBossGodotTab === 'dual_raid'" :tabindex="activeBossGodotTab === 'dual_raid' ? 0 : -1" aria-controls="boss-godot-panel"
            >
              📄 void_dual_superboss_raid_engine.gd
            </button>
          </div>
          <n-button size="tiny" secondary type="error" @click="copyGodotCode">
            {{ copiedCode ? '✓ 已复制代码' : '复制代码' }}
          </n-button>
        </div>
      </div>

      <pre class="p-4 rounded-xl bg-slate-950 text-xs font-mono text-emerald-300 overflow-x-auto leading-relaxed border border-slate-900 max-h-56 custom-scrollbar" id="boss-godot-panel" role="tabpanel" tabindex="0" :aria-labelledby="'boss-godot-tab-' + activeBossGodotTab.replace('_', '-')"><code v-if="activeBossGodotTab === 'tactics'">{{ godotCodeText }}</code><code v-else-if="activeBossGodotTab === 'stagger'">{{ godotStaggerCodeText }}</code><code v-else>{{ godotDualRaidCodeText }}</code></pre>
    </div>

    <!-- 工坊 7: 终焉深渊虚空首领狂暴破盾与破限处决工坊 -->
    <div
      id="void-execution-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-950 via-slate-900 to-rose-950/70 border border-rose-500/30 shadow-[0_0_35px_rgba(244,63,94,0.2)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-rose-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>

      <!-- 头部标章与导出 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono bg-rose-500/20 text-rose-300 border border-rose-500/40">
              v2.2.283 重磅实装
            </span>
            <span class="text-xs text-gray-400">深渊首领处决 · 绝对粒子破盾 · 破限爆发伤害</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>⚔️</span> 终焉深渊虚空首领狂暴破盾与破限处决工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            深入神龙、欧米茄、新埃克斯迪斯与太古厄诺等终焉首领狂暴机制，推演绝对屏障击破、弱点硬直易伤、狂暴绝杀倒计时与破限处决爆发。
          </p>
        </div>

        <div class="studio-action-row flex items-center gap-2 shrink-0">
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingExecution"
            @click="runExecutionSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动破限处决推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportVoidExecutionCertificate"
          >
            <template #icon><span>📜</span></template>
            导出首领处决方案书
          </n-button>
        </div>
      </div>

      <!-- 深渊首领破限处决战姿 ({{ voidExecutionStances.length }}) -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedExecutionStanceId === stance.id" @keydown.enter.self.prevent="selectedExecutionStanceId = stance.id" @keydown.space.self.prevent @keyup.space.self.prevent="selectedExecutionStanceId = stance.id"
          v-for="stance in voidExecutionStances"
          :key="stance.id"
          class="p-3.5 rounded-xl border transition-all cursor-pointer flex flex-col justify-between"
          :class="selectedExecutionStanceId === stance.id
            ? 'bg-rose-950/40 border-rose-400 shadow-[0_0_15px_rgba(244,63,94,0.25)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectedExecutionStanceId = stance.id"
        >
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <span class="text-xl">{{ stance.icon }}</span>
              <span class="text-[9px] px-1.5 py-0.5 rounded font-mono" :class="selectedExecutionStanceId === stance.id ? 'bg-rose-500/30 text-rose-200' : 'bg-slate-800 text-gray-400'">
                {{ stance.tag }}
              </span>
            </div>
            <div class="font-bold text-xs text-gray-200">{{ stance.name }}</div>
            <div class="text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-relaxed">{{ stance.desc }}</div>
          </div>
          <div class="mt-2.5 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px] flex-wrap gap-x-2 gap-y-1">
            <span class="text-gray-400">处决战术:</span>
            <span class="font-mono font-bold text-rose-300">{{ stance.tactics }}</span>
          </div>
        </div>
      </div>

      <!-- 核心工作台：双栏交互面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 relative z-10">
        <!-- 左侧：全息处决雷达视窗与指标卡片 -->
        <div class="lg:col-span-7 space-y-4">
          <!-- 全息处决雷达视窗 -->
          <div class="relative min-h-64 sm:min-h-72 gap-4 rounded-xl bg-slate-950 border border-slate-800 overflow-hidden flex flex-col justify-between p-4 shadow-inner">
            <div class="absolute inset-0 pointer-events-none overflow-hidden flex items-center justify-center" aria-hidden="true">
              <div
                class="absolute w-80 h-80 rounded-full blur-3xl transition-all duration-700 pointer-events-none"
                :style="{
                  background: currentExecutionStance.gradient,
                  opacity: (executionEnergy / 1000 * 0.75 + 0.15).toFixed(2),
                  transform: `scale(${1 + staggerVulnerability / 500})`
                }" aria-hidden="true"
              ></div>
              <svg class="w-64 h-64 opacity-50 animate-[spin_45s_linear_infinite]" viewBox="0 0 200 200" aria-hidden="true">
                <circle cx="100" cy="100" r="88" fill="none" stroke="rgba(244,63,94,0.4)" stroke-width="1.5" stroke-dasharray="4 4" />
                <polygon points="100,20 180,100 100,180 20,100" fill="none" stroke="rgba(244,63,94,0.5)" stroke-width="1.2" />
                <circle cx="100" cy="100" r="38" fill="none" stroke="rgba(245,158,11,0.5)" stroke-width="1" stroke-dasharray="2 2" />
                <line x1="20" y1="20" x2="180" y2="180" stroke="rgba(244,63,94,0.3)" stroke-width="1" />
                <line x1="180" y1="20" x2="20" y2="180" stroke="rgba(244,63,94,0.3)" stroke-width="1" />
                <circle cx="100" cy="100" r="6" fill="rgba(244,63,94,0.9)" />
              </svg>
            </div>

            <!-- 顶部状态指示灯 -->
            <div class="relative z-10 flex items-center justify-between text-xs flex-wrap gap-x-2 gap-y-1">
              <div class="flex items-center gap-2 flex-wrap">
                <span class="w-2.5 h-2.5 rounded-full bg-rose-400 animate-pulse"></span>
                <span class="font-mono text-rose-300 font-bold">VOID EXECUTION TARGETED</span>
                <span class="text-gray-400 font-mono text-[10px]">| 狂暴 {{ enrageCountdown }}s 倒计时</span>
              </div>
              <div class="px-2 py-0.5 rounded bg-slate-900/80 border border-slate-700 text-[10px] font-mono text-amber-300">
                处决能量: {{ executionEnergy }} EP
              </div>
            </div>

            <!-- 中间标语 -->
            <div class="relative z-10 text-center my-auto">
              <div class="text-2xl font-black text-white/95 tracking-wider font-mono drop-shadow-[0_0_12px_rgba(244,63,94,0.8)]">
                {{ currentExecutionStance.name }}
              </div>
              <div class="text-xs text-rose-200/80 mt-1 font-mono">
                处决爆发: {{ calculatedExecutionDamage.toLocaleString() }} HP · 狂暴通关率: {{ calculatedClearChance }}%
              </div>
            </div>

            <!-- 底部性能微视窗 -->
            <div class="relative z-10 flex items-center justify-between pt-2 border-t border-slate-800/80 text-[11px] font-mono text-gray-400 flex-wrap gap-x-2 gap-y-1">
              <span>破盾所需最少动作: {{ calculatedRequiredActions }} 次连击</span>
              <span class="text-emerald-400 font-bold">
                击破易伤: {{ staggerVulnerability }}%
              </span>
            </div>
          </div>

          <!-- 4 维物理与战斗指标卡片 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">处决理论总爆发</div>
              <div class="font-mono text-amber-400 font-bold text-sm mt-0.5">{{ calculatedExecutionDamage.toLocaleString() }}</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ damageCapBreakerPermit ? '破限突破 500,000' : '封顶 99,999' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">最少破盾动作数</div>
              <div class="font-mono text-cyan-400 font-bold text-sm mt-0.5">{{ calculatedRequiredActions }} 次连击</div>
              <div class="text-[9px] text-gray-500 mt-0.5">破除绝对粒子屏障</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">狂暴前击杀率</div>
              <div class="font-mono text-emerald-400 font-bold text-sm mt-0.5">{{ calculatedClearChance }}%</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ counterImmunityAura ? '免疫濒死灭团技' : '常规濒死受击' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">战利品掠夺加成</div>
              <div class="font-mono text-purple-400 font-bold text-sm mt-0.5">{{ doubleLootPlunder ? '200% 双倍' : '100% 常规' }}</div>
              <div class="text-[9px] text-gray-500 mt-0.5">绝品神兵掉落率</div>
            </div>
          </div>

          <!-- 实时推演日志终端 -->
          <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 space-y-2 font-mono">
            <div class="flex items-center justify-between text-xs text-gray-400 pb-1.5 border-b border-slate-800 flex-wrap gap-x-2 gap-y-1">
              <span class="flex items-center gap-1.5 text-rose-300 font-bold">
                <span>💻</span> 首领破盾处决演练日志 (Execution Terminal)
              </span>
              <span class="text-[10px] text-gray-500">时序精度: 微秒级</span>
            </div>
            <div class="space-y-1 text-[11px] text-gray-300 max-h-28 overflow-y-auto custom-scrollbar" tabindex="0" role="region" aria-label="推演记录：💻 首领破盾处决演练日志 (Execution Terminal) 时序精度: 微秒级">
              <div v-for="(log, idx) in executionSimLogs" :key="idx" class="flex items-start gap-1.5">
                <span class="text-rose-400 select-none">&gt;</span>
                <span :class="log.includes('完成') || log.includes('成功') || log.includes('击破') ? 'text-emerald-400' : 'text-gray-300'">{{ log }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 右侧：无极物理调优与处决控制 -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <div class="text-xs font-bold text-rose-300 flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="flex items-center gap-1.5">
              <span>🎛️</span> 首领狂暴破盾参数微调 (Raid Uniforms)
            </span>
            <button
              type="button"
              class="studio-reset-button text-[10px] text-gray-400 hover:text-rose-300 cursor-pointer"
              @click="resetExecutionParams"
            >
              重置参数
            </button>
          </div>

          <!-- 首领狂暴护盾值 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>首领绝对护盾值 (Boss Shield HP):</span>
              <span class="font-mono text-rose-400 font-bold">{{ (bossShieldHp / 1000).toFixed(0) }}k HP</span>
            </div>
            <n-slider aria-label="首领绝对护盾值 (Boss Shield HP) 滑杆" v-model:value="bossShieldHp" :min="50000" :max="500000" :step="10000" v-control-label="'首领绝对护盾值 (Boss Shield HP) 滑杆'" />
            <div class="flex justify-between text-[9px] text-gray-500">
              <span>50k 弱质护盾</span>
              <span>200k 史诗屏障</span>
              <span>500k 绝对结界</span>
            </div>
          </div>

          <!-- 狂暴读条倒计时 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>狂暴灭团倒计时 (Enrage Timer):</span>
              <span class="font-mono text-amber-400 font-bold">{{ enrageCountdown }} 秒</span>
            </div>
            <n-slider aria-label="狂暴灭团倒计时 (Enrage Timer) 滑杆" v-model:value="enrageCountdown" :min="10" :max="120" :step="1" v-control-label="'狂暴灭团倒计时 (Enrage Timer) 滑杆'" />
          </div>

          <!-- 弱点暴露击破易伤率 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>弱点暴露击破易伤 (Stagger Vulnerability):</span>
              <span class="font-mono text-cyan-400 font-bold">{{ staggerVulnerability }} %</span>
            </div>
            <n-slider aria-label="弱点暴露击破易伤 (Stagger Vulnerability) 滑杆" v-model:value="staggerVulnerability" :min="100" :max="400" :step="10" v-control-label="'弱点暴露击破易伤 (Stagger Vulnerability) 滑杆'" />
          </div>

          <!-- 处决共鸣能量池 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>处决共鸣能量池 (Execution Energy):</span>
              <span class="font-mono text-purple-400 font-bold">{{ executionEnergy }} EP</span>
            </div>
            <n-slider aria-label="处决共鸣能量池 (Execution Energy) 滑杆" v-model:value="executionEnergy" :min="100" :max="999" :step="1" v-control-label="'处决共鸣能量池 (Execution Energy) 滑杆'" />
          </div>

          <!-- 3 项处决开关 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>💥</span> 绝对破限伤害处决解禁 (单击 500,000 上限)
              </span>
              <n-switch aria-label="绝对破限伤害处决解禁 (单击 500,000 上限)" v-model:value="damageCapBreakerPermit" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🛡️</span> 虚空反击死斗规避光环 (免疫首领濒死反噬)
              </span>
              <n-switch aria-label="虚空反击死斗规避光环 (免疫首领濒死反噬)" v-model:value="counterImmunityAura" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>💎</span> 全队双倍战利品掠夺 (双倍绝品神兵材料)
              </span>
              <n-switch aria-label="全队双倍战利品掠夺 (双倍绝品神兵材料)" v-model:value="doubleLootPlunder" size="small" />
            </div>
          </div>
        </div>
      </div>

      <!-- 下方：Godot 4.6 LTS 底层脚本契约矩阵 -->
      <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-4 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="spec-src-title flex items-center gap-2">
              <span class="text-xs font-bold text-rose-300 font-mono">GODOT 4.6 LTS ARCHITECTURE SPEC</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-rose-500/20 text-rose-300 border border-rose-500/30">纯粹 RefCounted 离线解算</span>
            </div>
            <div class="text-xs text-gray-400 mt-0.5">狂暴破盾解算器、弱点硬直时钟引擎与濒死自爆免疫控制器</div>
          </div>

          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div class="src-tabs-strip flex rounded-lg bg-slate-900 p-0.5 border border-slate-800 text-xs font-mono" role="tablist" aria-label="破限处决源码" @keydown="handleBossTabKeydown">
              <button
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeExecutionCodeTab === 'resolver' ? 'bg-rose-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeExecutionCodeTab = 'resolver'" id="boss-execution-tab-resolver" role="tab" :aria-selected="activeExecutionCodeTab === 'resolver'" :tabindex="activeExecutionCodeTab === 'resolver' ? 0 : -1" aria-controls="boss-execution-panel"
              >
                execution_resolver.gd
              </button>
              <button
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeExecutionCodeTab === 'stagger' ? 'bg-rose-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeExecutionCodeTab = 'stagger'" id="boss-execution-tab-stagger" role="tab" :aria-selected="activeExecutionCodeTab === 'stagger'" :tabindex="activeExecutionCodeTab === 'stagger' ? 0 : -1" aria-controls="boss-execution-panel"
              >
                stagger_stasis_engine.gd
              </button>
              <button
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeExecutionCodeTab === 'ward' ? 'bg-rose-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeExecutionCodeTab = 'ward'" id="boss-execution-tab-ward" role="tab" :aria-selected="activeExecutionCodeTab === 'ward'" :tabindex="activeExecutionCodeTab === 'ward' ? 0 : -1" aria-controls="boss-execution-panel"
              >
                counter_ward_controller.gd
              </button>
            </div>
            <n-button
              size="small"
              type="info"
              secondary
              round
              @click="copyExecutionCode"
            >
              复制源码
            </n-button>
          </div>
        </div>

        <div class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar" id="boss-execution-panel" role="tabpanel" tabindex="0" :aria-labelledby="'boss-execution-tab-' + activeExecutionCodeTab.replace('_', '-')">
          <pre><code>{{ currentExecutionCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- 👹 工坊 5: 世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊 -->
    <div
      id="world-boss-ai-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-red-950/80 via-slate-900/90 to-purple-950/80 border border-red-500/40 shadow-[0_0_40px_rgba(239,68,68,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-red-600/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="absolute -left-20 -bottom-20 w-72 h-72 bg-purple-600/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>

      <!-- 头部与操作区 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-red-900/60 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-black font-mono bg-red-500/20 text-red-300 border border-red-500/40">
              WORLD BOSS AI &amp; DESPAIR OVERDRIVE v2.2.304
            </span>
            <span class="text-xs text-red-300/80 font-mono">{{ bossTacticsList.length }} 柱世界首领 AI 状态机与转相机制</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 tracking-wide">
            <span>👹</span> {{ bossTacticsList.length }} 柱世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于 Godot 4.6 LTS 实时仿真：驱动 {{ bossTacticsList.length }} 柱世界首领多阶段状态机转移、狂暴灭团绝境防猝死锁血断路器、转相无敌膜穿透与 999999 破限爆发处决解算。
          </p>
        </div>

        <div class="flex items-center gap-2 flex-wrap self-start md:self-auto">
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="resetWorldBossAiParameters"
          >
            重置参数
          </n-button>
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingWorldBossAi"
            @click="runWorldBossAiSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动首领AI推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportWorldBossAiCertificate"
          >
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 世界首领代表原型 ({{ worldBossArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedWorldBossArchetypeId === archetype.id" @keydown.enter.self.prevent="selectedWorldBossArchetypeId = archetype.id" @keydown.space.self.prevent @keyup.space.self.prevent="selectedWorldBossArchetypeId = archetype.id"
          v-for="archetype in worldBossArchetypes"
          :key="archetype.id"
          class="p-4 rounded-xl cursor-pointer transition-all duration-300 border text-left"
          :class="selectedWorldBossArchetypeId === archetype.id
            ? 'bg-red-950/50 border-red-400 shadow-[0_0_20px_rgba(239,68,68,0.3)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-red-600/50'"
          @click="selectedWorldBossArchetypeId = archetype.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ archetype.icon }}</span>
            <n-tag size="tiny" :type="archetype.tagType" round>{{ archetype.tag }}</n-tag>
          </div>
          <div class="font-bold text-sm text-gray-100">{{ archetype.name }}</div>
          <div class="text-[11px] text-red-300/80 font-mono mt-0.5">{{ archetype.phases }}</div>
          <p class="text-xs text-gray-400 mt-2 line-clamp-2 leading-relaxed">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono flex-wrap gap-x-2 gap-y-1">
            <span>生命值: {{ (archetype.baseHp / 10000).toFixed(0) }}万</span>
            <span class="text-red-400">狂暴秒伤: {{ archetype.rageDmg.toLocaleString() }}</span>
          </div>
        </div>
      </div>

      <!-- 核心调控滑块与高能开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 relative z-10">
        <!-- 左侧参数微调面板 -->
        <div class="lg:col-span-7 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-800 pb-2 flex-wrap gap-x-2 gap-y-1">
            <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
              <span>⚙️</span> 首领阶段转移与狂暴倒计时微调
            </span>
            <span class="text-[11px] font-mono text-red-400">Continuous Boss Phase Dynamics</span>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">阶段转相血线阈值 (Phase Transition HP):</span>
                <span class="font-mono text-red-400 font-bold">{{ phaseTransitionHp }}%</span>
              </div>
              <n-slider aria-label="阶段转相血线阈值 (Phase Transition HP) 滑杆" v-model:value="phaseTransitionHp" :min="10" :max="50" :step="5" v-control-label="'阶段转相血线阈值 (Phase Transition HP) 滑杆'" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>濒死强袭 (10%)</span>
                <span>标准转相 (25%)</span>
                <span>高频变相 (50%)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">狂暴超时倒计时 (Rage Timer Limit):</span>
                <span class="font-mono text-amber-400 font-bold">{{ rageTimerLimitSec }} 秒</span>
              </div>
              <n-slider aria-label="狂暴超时倒计时 (Rage Timer Limit) 滑杆" v-model:value="rageTimerLimitSec" :min="60" :max="300" :step="15" v-control-label="'狂暴超时倒计时 (Rage Timer Limit) 滑杆'" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>极限竞速 (60s)</span>
                <span>标准攻坚 (180s)</span>
                <span>持久战力 (300s)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">绝境破防易伤乘数 (Despair Stagger Multiplier):</span>
                <span class="font-mono text-cyan-400 font-bold">{{ despairStaggerMultiplier.toFixed(1) }}x</span>
              </div>
              <n-slider aria-label="绝境破防易伤乘数 (Despair Stagger Multiplier) 滑杆" v-model:value="despairStaggerMultiplier" :min="1.5" :max="4.5" :step="0.1" v-control-label="'绝境破防易伤乘数 (Despair Stagger Multiplier) 滑杆'" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>常规破防 (1.5x)</span>
                <span>绝境易伤 (3.0x)</span>
                <span>创世裁决 (4.5x)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">全屏歼灭技蓄力前摇 (Annihilation Cast Window):</span>
                <span class="font-mono text-purple-400 font-bold">{{ annihilationCastWindowMs }} ms</span>
              </div>
              <n-slider aria-label="全屏歼灭技蓄力前摇 (Annihilation Cast Window) 滑杆" v-model:value="annihilationCastWindowMs" :min="800" :max="4000" :step="200" v-control-label="'全屏歼灭技蓄力前摇 (Annihilation Cast Window) 滑杆'" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5 flex-wrap gap-x-2 gap-y-1">
                <span>瞬时致命 (800ms)</span>
                <span>标准读条 (2200ms)</span>
                <span>蓄力终结 (4000ms)</span>
              </div>
            </div>
          </div>

          <!-- 三大高能保障开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">阶段转相无敌膜穿透符印 (Phase Piercing Rune)</div>
                <div class="text-[11px] text-gray-400">突破首领多阶段转相时的绝对无敌免伤盾，真伤穿透 100%，无视免疫</div>
              </div>
              <n-switch aria-label="阶段转相无敌膜穿透符印 (Phase Piercing Rune)" v-model:value="invinciblePhasePiercingRune" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">狂暴灭团绝境防猝死断路器 (Rage Wipe Circuit Breaker)</div>
                <div class="text-[11px] text-gray-400">首领狂暴大招判定命中时强制保留我方 1 HP 锁血并赠送 3 秒绝境反击无敌</div>
              </div>
              <n-switch aria-label="狂暴灭团绝境防猝死断路器 (Rage Wipe Circuit Breaker)" v-model:value="rageWipeCircuitBreaker" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">999999 破限爆发处决裁决锁 (Damage Cap Execution Governor)</div>
                <div class="text-[11px] text-gray-400">解除斩击 999999 伤害天花板，单次处决最高直击 9,999,999 极限真伤</div>
              </div>
              <n-switch aria-label="999999 破限爆发处决裁决锁 (Damage Cap Execution Governor)" v-model:value="damageCapExecutionGovernor" size="small" />
            </div>
          </div>
        </div>

        <!-- 右侧指标计算与沙盘推演 -->
        <div class="lg:col-span-5 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>📊</span> 实时解算首领狂暴与处决能效
              </span>
              <n-tag size="tiny" type="error" round>State Resolved</n-tag>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-red-950/30 border border-red-700/40">
                <div class="text-[11px] text-gray-400">首领狂暴有效秒伤</div>
                <div class="text-lg font-black text-red-300 font-mono mt-0.5">{{ calculatedRageDps.toLocaleString() }} DPS</div>
                <div class="text-[10px] text-red-400/80 mt-0.5">终焉过载毁灭输出</div>
              </div>

              <div class="p-3 rounded-lg bg-amber-950/30 border border-amber-700/40">
                <div class="text-[11px] text-gray-400">阶段转相剩余窗口</div>
                <div class="text-lg font-black text-amber-300 font-mono mt-0.5">{{ calculatedPhaseWindowSec }} 秒</div>
                <div class="text-[10px] text-amber-400/80 mt-0.5">破防打断安全时限</div>
              </div>

              <div class="p-3 rounded-lg bg-purple-950/30 border border-purple-700/40">
                <div class="text-[11px] text-gray-400">破防绝境处决真伤</div>
                <div class="text-lg font-black text-purple-300 font-mono mt-0.5">{{ calculatedExecutionDmg.toLocaleString() }} DMG</div>
                <div class="text-[10px] text-purple-400/80 mt-0.5">真伤处决破限峰值</div>
              </div>

              <div class="p-3 rounded-lg bg-cyan-950/30 border border-cyan-700/40">
                <div class="text-[11px] text-gray-400">攻坚战术难度评级</div>
                <div class="text-sm font-black text-cyan-300 font-mono mt-1">{{ calculatedRaidDifficultyTier }}</div>
                <div class="text-[10px] text-cyan-400/80 mt-0.5">太古猎人协会认证</div>
              </div>
            </div>
          </div>

          <!-- 推演终端 -->
          <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">五阶段首领 AI 状态推演进度:</span>
              <span class="font-mono text-red-400 font-bold">{{ worldBossAiSimStep }}/5 阶段</span>
            </div>
            <n-progress
              type="line"
              :percentage="(worldBossAiSimStep / 5) * 100"
              :status="worldBossAiSimStep === 5 ? 'success' : 'error'"
              :show-indicator="false"
              processing
            />
            <div class="text-[11px] text-gray-300 font-mono bg-slate-900/90 p-2 rounded border border-slate-800/80 min-h-[48px] flex items-center">
              <span>{{ worldBossAiSimCurrentLog }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 实机驱动源码展台 -->
      <div class="bg-slate-900/80 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-3 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div class="flex items-center gap-2 flex-wrap">
            <span class="text-sm font-bold text-gray-200">Godot 4.6 LTS 实机引擎源码架构展台</span>
            <n-tag size="tiny" type="warning" round>RefCounted 零开销架构</n-tag>
          </div>
          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800" role="tablist" aria-label="世界首领 AI 源码" @keydown="handleBossTabKeydown">
              <button
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeWorldBossCodeTab === 'fsm' ? 'bg-red-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWorldBossCodeTab = 'fsm'" id="boss-world-tab-fsm" role="tab" :aria-selected="activeWorldBossCodeTab === 'fsm'" :tabindex="activeWorldBossCodeTab === 'fsm' ? 0 : -1" aria-controls="boss-world-panel"
              >
                boss_fsm_engine.gd
              </button>
              <button
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeWorldBossCodeTab === 'piercer' ? 'bg-red-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWorldBossCodeTab = 'piercer'" id="boss-world-tab-piercer" role="tab" :aria-selected="activeWorldBossCodeTab === 'piercer'" :tabindex="activeWorldBossCodeTab === 'piercer' ? 0 : -1" aria-controls="boss-world-panel"
              >
                phase_invincible_piercer.gd
              </button>
              <button
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeWorldBossCodeTab === 'breaker' ? 'bg-red-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWorldBossCodeTab = 'breaker'" id="boss-world-tab-breaker" role="tab" :aria-selected="activeWorldBossCodeTab === 'breaker'" :tabindex="activeWorldBossCodeTab === 'breaker' ? 0 : -1" aria-controls="boss-world-panel"
              >
                rage_wipe_breaker.gd
              </button>
            </div>
            <n-button size="small" type="primary" secondary round @click="copyWorldBossAiCode">
              复制源码
            </n-button>
          </div>
        </div>

        <div class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar" id="boss-world-panel" role="tabpanel" tabindex="0" :aria-labelledby="'boss-world-tab-' + activeWorldBossCodeTab.replace('_', '-')">
          <pre><code>{{ currentWorldBossCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- v2.2.329: 全域首领攻坚全鉴、破晓极意破防与机制倒计时工坊 -->
    <div
      id="dawn-stagger-countdown-studio"
      class="dawn-stagger-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-rose-950/20 to-slate-900/95 border border-rose-500/30 shadow-[0_0_35px_rgba(244,63,94,0.12)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-rose-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded-full bg-rose-500/20 text-rose-300 font-mono font-bold text-xs border border-rose-500/30">
              DAWN STAGGER &amp; COUNTDOWN MATRIX v2.2.329
            </span>
            <span class="text-xs text-rose-400 font-mono">Real-Time Raid Breaker &amp; Stagger Pipeline</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>💥</span> 全域首领攻坚全鉴、破晓极意破防与机制倒计时工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            集成首领韧性槽微秒级击穿计算、大招狂暴倒计时雷达预警、多段破甲真伤灌注与团队名刀免疫保护。全流程联动 Godot 4.6 LTS 攻坚总线。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="error"
            size="small"
            round
            secondary
            :loading="isSimulatingDawnStagger"
            @click="runDawnStaggerSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动破晓破防沙盘推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportDawnStaggerCertificate"
          >
            <template #icon><span>📜</span></template>
            导出首领攻坚认证证书
          </n-button>
        </div>
      </div>

      <!-- 首领攻坚流派原型 ({{ dawnStaggerArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div role="button" tabindex="0" :aria-pressed="selectedDawnArchetypeId === arch.id" @keydown.enter.self.prevent="selectDawnArchetype(arch.id)" @keydown.space.self.prevent @keyup.space.self.prevent="selectDawnArchetype(arch.id)"
          v-for="arch in dawnStaggerArchetypes"
          :key="arch.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative"
          :class="selectedDawnArchetypeId === arch.id ? 'bg-rose-950/40 border-rose-400 shadow-[0_0_20px_rgba(244,63,94,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-rose-500/40'"
          @click="selectDawnArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 border border-rose-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-rose-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">破防易伤倍率</span>
            <span class="text-rose-400 font-bold">{{ arch.bonusMultiplier }}</span>
          </div>
        </div>
      </div>

      <!-- 参数调节与开关网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-rose-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 连续破防机制与时序参数微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">破晓极意破防虚弱窗口 (秒)</span>
              <span class="text-rose-400 font-mono font-bold">{{ dawnStaggerVulnerabilityWindow.toFixed(1) }} s</span>
            </div>
            <n-slider aria-label="破晓极意破防虚弱窗口 (秒) 滑杆" v-model:value="dawnStaggerVulnerabilityWindow" :min="3.0" :max="15.0" :step="0.5" v-control-label="'破晓极意破防虚弱窗口 (秒) 滑杆'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">首领狂暴倒计时阈值预警 (秒)</span>
              <span class="text-amber-400 font-mono font-bold">{{ dawnEnrageCountdownWarningSec }} s</span>
            </div>
            <n-slider aria-label="首领狂暴倒计时阈值预警 (秒) 滑杆" v-model:value="dawnEnrageCountdownWarningSec" :min="10" :max="120" :step="5" v-control-label="'首领狂暴倒计时阈值预警 (秒) 滑杆'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">多段连携破甲穿透率 (%)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ dawnMultiHitArmorBreakRatio }} %</span>
            </div>
            <n-slider aria-label="多段连携破甲穿透率 (%) 滑杆" v-model:value="dawnMultiHitArmorBreakRatio" :min="30" :max="95" :step="1" v-control-label="'多段连携破甲穿透率 (%) 滑杆'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">全队爆发聚能增幅 (%)</span>
              <span class="text-emerald-400 font-mono font-bold">{{ dawnPartyStaggerFocusBurstPct }} %</span>
            </div>
            <n-slider aria-label="全队爆发聚能增幅 (%) 滑杆" v-model:value="dawnPartyStaggerFocusBurstPct" :min="100" :max="500" :step="10" v-control-label="'全队爆发聚能增幅 (%) 滑杆'" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-rose-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>🛡️</span> 首领破限特权与免疫机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">首领绝招微秒级打断仲裁</div>
                <div class="text-gray-400 text-[11px]">狂暴咏唱时精准施加击晕打断</div>
              </div>
              <n-switch aria-label="首领绝招微秒级打断仲裁" v-model:value="dawnBossCastBarInterruptible" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">团队名刀死斗免疫符文</div>
                <div class="text-gray-400 text-[11px]">受到致死毁灭打击时保全 1 点 HP</div>
              </div>
              <n-switch aria-label="团队名刀死斗免疫符文" v-model:value="dawnPartyDeathImmunityRune" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">破防虚弱真伤解限破千倍</div>
                <div class="text-gray-400 text-[11px]">解除 999% 虚弱易伤倍率硬编码上限</div>
              </div>
              <n-switch aria-label="破防虚弱真伤解限破千倍" v-model:value="dawnStaggerDamageMultiplierUncap" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-rose-500/20 text-center">
              <div class="text-[11px] text-gray-400">破防真伤增幅</div>
              <div class="text-lg font-mono font-black text-rose-400">{{ dawnCalculatedMetrics.burstMultiplier }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-rose-500/20 text-center">
              <div class="text-[11px] text-gray-400">狂暴生还稳态率</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ dawnCalculatedMetrics.survivabilityIndex }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-rose-500/20 text-center">
              <div class="text-[11px] text-gray-400">微秒判定容错</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ dawnCalculatedMetrics.staggerToleranceMs }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-rose-500/20 text-center">
              <div class="text-[11px] text-gray-400">攻坚统帅评级</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ dawnCalculatedMetrics.raidCertification }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingDawnStagger" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-rose-500/30">
        <div class="flex justify-between text-xs font-mono flex-wrap gap-x-2 gap-y-1">
          <span class="text-rose-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ dawnSimulationStages[currentDawnSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentDawnSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentDawnSimStage + 1) * 20" :show-indicator="false" status="error" />
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="drop-src-title flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS RAID BREAKER ENGINE</span>
            <n-tag size="small" type="error" round>res://scripts/combat/boss/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <div role="tablist" aria-label="韧性破防源码页签" class="src-tabs-strip flex rounded-lg bg-slate-900 p-0.5 border border-slate-800 text-xs" @keydown="handleBossTabKeydown">
                <button v-for="tab in dawnScriptTabs" :id="'boss-dawn-tab-' + tab.value" :key="tab.value" type="button" role="tab" :aria-selected="activeDawnScriptTab === tab.value" :tabindex="activeDawnScriptTab === tab.value ? 0 : -1" aria-controls="boss-dawn-panel" class="px-2.5 py-1 rounded transition cursor-pointer" :class="activeDawnScriptTab === tab.value ? 'bg-rose-600 text-white font-bold' : 'text-gray-400 hover:text-white'" @click="activeDawnScriptTab = tab.value">{{ tab.label }}</button>
              </div>
            <n-button type="info" size="tiny" secondary round @click="copyDawnScript">
              复制当前脚本
            </n-button>
          </div>
        </div>

        <div id="boss-dawn-panel" role="tabpanel" tabindex="0" :aria-labelledby="'boss-dawn-tab-' + activeDawnScriptTab" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentDawnScriptCode }}</code></pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
import { ref, computed, onUnmounted } from 'vue'
import { vControlLabel } from '@/vble/utils/controlLabel'
import { useMessage } from 'naive-ui'
import { bossTacticsList, type BossTacticItem } from '../config/bossTactics'
import { ribbonImmunityStatuses } from '../config/ribbonImmunityConfig'
import { vol03GilgameshBattles, vol03GenjiSetItems } from '../config/vol03GilgameshContractConfig'

const message = useMessage()

const bossPendingTimeouts = new Set<ReturnType<typeof setTimeout>>()
let bossDawnInterval: ReturnType<typeof setInterval> | null = null
let bossCopyTimeout: ReturnType<typeof setTimeout> | null = null
let bossViewUnmounted = false

const scheduleBossTimeout = (callback: () => void, delay: number) => {
  if (bossViewUnmounted) return undefined
  const id = setTimeout(() => {
    bossPendingTimeouts.delete(id)
    if (!bossViewUnmounted) callback()
  }, delay)
  bossPendingTimeouts.add(id)
  return id
}

const bossScrollBehavior = (): ScrollBehavior =>
  typeof window !== 'undefined' && typeof window.matchMedia === 'function' && window.matchMedia('(prefers-reduced-motion: reduce)').matches
    ? 'auto'
    : 'smooth'

const dawnScriptTabs = [
  { value: 'stagger_gauge', label: '韧性破防器' },
  { value: 'countdown_timer', label: '机制倒计时' },
  { value: 'burst_coordinator', label: '团队爆发协同' }
] as const

const handleBossTabKeydown = (event: KeyboardEvent) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return
  const list = event.currentTarget as HTMLElement | null
  const target = event.target as HTMLElement | null
  if (!list || !target) return
  const tabs = Array.from(list.querySelectorAll<HTMLButtonElement>('[role="tab"]:not(:disabled)'))
  const current = target.closest<HTMLButtonElement>('[role="tab"]')
  if (!current) return
  const index = tabs.indexOf(current)
  if (index < 0 || tabs.length === 0) return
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
}

onUnmounted(() => {
  bossViewUnmounted = true
  bossPendingTimeouts.forEach(id => clearTimeout(id))
  bossPendingTimeouts.clear()
  if (bossDawnInterval) {
    clearInterval(bossDawnInterval)
    bossDawnInterval = null
  }
})


const activeTier = ref('all')
const searchKeyword = ref('')
const selectedBossId = ref('shinryu')
const copiedCode = ref(false)

// 沙盘推演状态
const bossHpPercent = ref(75)
const odinCountdown = ref(45)
const isBossEnraged = ref(false)
const isWingRaptorClosed = ref(false)

const activeDpsStrategy = ref('spellblade_rapid')
const hasCoralRings = ref(true)
const hasRibbons = ref(true)
const hasReflectActive = ref(true)
const hasHastegaBuff = ref(true)

const bossList = computed(() => bossTacticsList)

const tiers = [
  { id: 'all', name: `全部首领 (${bossTacticsList.length})` },
  { id: 'bounty', name: '王城高阶悬赏 (Bounty)' },
  { id: 'T1', name: '第一世界试炼 (T1)' },
  { id: 'T2', name: '第二世界崩解 (T2)' },
  { id: 'T3', name: '第三世界融合 (T3)' },
  { id: 'T4', name: '虚空深渊与隐藏超神 (T4)' }
]

const bossSelectOptions = computed(() => {
  return bossList.value.map((b: BossTacticItem) => ({
    label: `${b.name} (${b.tier})`,
    value: b.id
  }))
})

const dpsStrategyOptions = [
  { label: '魔法剑雷牙 + 乱打八连击 (针对欧米茄极限破防)', value: 'spellblade_rapid' },
  { label: '龙骑士飞龙枪跳跃流 (回避地面群攻与海啸)', value: 'dragon_jump' },
  { label: '双持忍者金币投掷 (巨额真实物理伤害)', value: 'ninja_zeninage' },
  { label: '双黑魔连续魔核爆 + 希瓦冻气 (极限法系轰炸)', value: 'dualcast_flare' },
  { label: '时空禁锢石化突刺 (针对奥丁/杂兵速杀)', value: 'break_spell' }
]

const filteredBosses = computed(() => {
  return bossList.value.filter((b: BossTacticItem) => {
    // 难度层级筛选
    if (activeTier.value === 'bounty') {
      if (!b.tier.includes('悬赏') && !b.id.startsWith('bounty-')) return false
    } else if (activeTier.value !== 'all') {
      if (!b.tier.includes(activeTier.value)) return false
    }

    // 搜索关键字匹配
    const keyword = String(searchKeyword.value ?? '').trim()
    if (keyword) {
      const q = keyword.toLowerCase()
      const match =
        b.name.toLowerCase().includes(q) ||
        b.title.toLowerCase().includes(q) ||
        b.weakness.toLowerCase().includes(q) ||
        b.keyGimmick.toLowerCase().includes(q) ||
        b.strategy.toLowerCase().includes(q) ||
        b.location.toLowerCase().includes(q)
      if (!match) return false
    }

    return true
  })
})

const resetBossSearch = () => {
  activeTier.value = 'all'
  searchKeyword.value = ''
}

const getBossIcon = (tier: string): string => {
  if (tier.includes('T4')) return '🐉'
  if (tier.includes('T3')) return '👿'
  if (tier.includes('T2')) return '⚔️'
  if (tier.includes('悬赏')) return '📜'
  return '🦅'
}

const getTierTagType = (tier: string): 'default' | 'info' | 'warning' | 'error' | 'success' => {
  if (tier.includes('T4')) return 'error'
  if (tier.includes('T3')) return 'warning'
  if (tier.includes('悬赏')) return 'success'
  return 'info'
}

const selectForSimulation = (id: string) => {
  selectedBossId.value = id
  scrollToStudio()
  message.success('已载入首领数据进入攻坚沙盘！')
}

const scrollToStudio = () => {
  const el = document.getElementById('raid-studio')
  if (el) {
    el.scrollIntoView({ behavior: bossScrollBehavior() })
  }
}

const resetStudioParams = () => {
  bossHpPercent.value = 75
  odinCountdown.value = 45
  isBossEnraged.value = false
  isWingRaptorClosed.value = false
  activeDpsStrategy.value = 'spellblade_rapid'
  hasCoralRings.value = true
  hasRibbons.value = true
  hasReflectActive.value = true
  hasHastegaBuff.value = true
  message.info('攻坚沙盘参数已重置')
}

const triggerOneClickAttack = () => {
  if (raidResult.value.isWipeRisk) {
    message.error(`灭团风险极高！当前缺少关键对策，${raidResult.value.incomingGimmickDesc}`)
    return
  }
  message.success(`⚔️ 破阵连携命中！成功化解 ${raidResult.value.currentPhaseName}，攻坚评级: ${raidResult.value.grade}`)
}

// 核心攻坚推演判定
const raidResult = computed(() => {
  const curBoss = bossList.value.find((b: BossTacticItem) => b.id === selectedBossId.value) || bossList.value[0]
  if (!curBoss) {
    return {
      winRate: 50,
      grade: 'B',
      gradeSummary: '平稳对决',
      scoreColor: 'text-yellow-400',
      isWipeRisk: false,
      currentPhaseName: '常规阶段',
      incomingGimmickDesc: '无异常',
      counterMeasureStatus: '正常运转'
    }
  }

  const id = curBoss.id
  let winRate = 70
  let isWipeRisk = false
  let currentPhaseName = 'P1 初始交锋'
  let incomingGimmickDesc = curBoss.keyGimmick
  let counterMeasureStatus = '常规战术应对'

  // 翼手龙双翼敛合
  if (id === 'wing-raptor') {
    if (isWingRaptorClosed.value) {
      currentPhaseName = 'P2 闭翼敛合模式'
      incomingGimmickDesc = '【双翼敛合】闭翼时受到任何攻击都会释放全体爪击反制并吸收伤害！必须停手防御！'
      winRate -= 50
      isWipeRisk = true
      counterMeasureStatus = '警告：当前处于闭翼状态，切勿出手反击！'
    } else {
      currentPhaseName = 'P1 张翼暴露弱点'
      winRate = 95
      counterMeasureStatus = '雷属性魔法与物理全力集火，安全输出'
    }
  }
  // 神龙开局大海啸
  else if (id === 'shinryu') {
    currentPhaseName = bossHpPercent.value > 50 ? 'P1 灭世大海啸突袭' : 'P2 乱打龙息轰炸'
    incomingGimmickDesc = '开局 100% 抢先释放【大海啸 (Tsunami)】，造成 8000+ 水属性秒杀暴击！'
    if (!hasCoralRings.value) {
      isWipeRisk = true
      winRate = 5
      counterMeasureStatus = '致命失误：未装备【珊瑚戒指】，开局大海啸必定直接导致全员 8000+ 暴毙灭团！'
    } else {
      winRate = 90
      counterMeasureStatus = '已装备【珊瑚戒指】，灭世海啸全额吸收转化为全员 8000+ 满血回春！'
    }
  }
  // 欧米茄
  else if (id === 'omega') {
    currentPhaseName = 'P1 反击极光波与导弹连击'
    incomingGimmickDesc = '高频反击一切常规物理，装备绝对防御。弱点仅为【雷属性】。'
    if (activeDpsStrategy.value === 'spellblade_rapid') {
      winRate = 88
      counterMeasureStatus = '完美克制：【魔法剑雷牙 + 乱打八连击】绕过反击直接造成 8 次必中国裂雷爆！'
    } else {
      winRate = 25
      isWipeRisk = true
      counterMeasureStatus = '非雷系魔法剑易触发极光波疯狂反制团灭，建议换用魔法剑乱打！'
    }
  }
  // 奥丁限时 1 分钟
  else if (id === 'odin') {
    currentPhaseName = '1 分钟斩铁生死竞速'
    incomingGimmickDesc = `倒计时剩余 ${odinCountdown.value} 秒。时间归零立即释放无视防御【真·斩铁剑】全员秒杀！`
    if (odinCountdown.value <= 10) {
      isWipeRisk = true
      winRate = 35
      counterMeasureStatus = '倒计时仅剩不到 10 秒，狂暴斩铁剑临近！立即使用时空石化突刺速决！'
    } else if (hasHastegaBuff.value) {
      winRate = 92
      counterMeasureStatus = '全员保持加速，ATB 运转充裕，输出窗口完全达标'
    }
  }
  // 新埃克斯迪斯
  else if (id === 'neo-exdeath') {
    currentPhaseName = bossHpPercent.value < 30 ? 'P3 宇宙大爆炸 (Grand Cross)' : 'P2 四核分身裂变'
    incomingGimmickDesc = '释放宇宙大爆炸，随机施加石化、即死、混乱、蛙变全异常状态！'
    if (!hasRibbons.value) {
      isWipeRisk = true
      winRate = 15
      counterMeasureStatus = '致命危机：未佩戴【缎带】，宇宙大爆炸将导致全员陷入即死与混乱自我残杀！'
    } else {
      winRate = 85
      counterMeasureStatus = '全员佩戴【缎带】，免疫宇宙大爆炸全部负面状态，攻坚稳健！'
    }
  }

  // 增益补正
  if (hasReflectActive.value) winRate += 5
  if (hasHastegaBuff.value) winRate += 5
  if (isBossEnraged.value) winRate -= 15
  winRate = Math.min(99, Math.max(5, winRate))

  let grade = 'S'
  let scoreColor = 'text-emerald-400'
  let gradeSummary = '战术构建无懈可击，可极速击破'

  if (winRate < 40) {
    grade = 'F'
    scoreColor = 'text-rose-500'
    gradeSummary = '存在致命机制缺陷，极高概率遭遇灭团'
  } else if (winRate < 70) {
    grade = 'B'
    scoreColor = 'text-amber-400'
    gradeSummary = '战术可行但存在翻车点，需谨慎操作'
  } else if (winRate < 85) {
    grade = 'A'
    scoreColor = 'text-cyan-400'
    gradeSummary = '破阵对策完备，稳健通关'
  }

  return {
    winRate,
    grade,
    gradeSummary,
    scoreColor,
    isWipeRisk,
    currentPhaseName,
    incomingGimmickDesc,
    counterMeasureStatus
  }
})

// 绝对针对神装克制法则
const hardCounters = [
  {
    bossName: '神龙 (Shinryu)',
    icon: '🐉',
    killGimmick: '开场大海啸 (Tsunami)',
    counterGear: '珊瑚戒指 (Coral Ring)',
    effect: '水属性伤害反转为 100% 吸收回血。神龙开局 8000+ 灭团海啸瞬间成为全队满血补给。'
  },
  {
    bossName: '欧米茄 (Omega)',
    icon: '🤖',
    killGimmick: '高频极光波 + 绝对物理防御',
    counterGear: '魔法剑雷牙 + 乱打 (Rapid Fire)',
    effect: '无视防御八连必中雷属性真实伤害，单回合直接蒸发欧米茄 20000+ 生命值。'
  },
  {
    bossName: '新·埃克斯迪斯 (Neo Exdeath)',
    icon: '🌌',
    killGimmick: '宇宙大爆炸 (Grand Cross)',
    counterGear: '缎带 (Ribbon) + 龙骑士跳跃',
    effect: `免疫缎带已收录的 ${ribbonImmunityStatuses.length} 项异常状态（不免即死）；跳跃出空直接避开大爆炸的判定帧。`
  }
]

// Godot 核心代码
const godotCodeText = `## boss_tactics_battle.gd
## 《光之战士：时空裂隙》史诗首领攻坚机制与转阶段判定核心引擎
extends Node
class_name BossTacticsBattle

signal phase_changed(boss_id: String, new_phase: int, gimmick: String)
signal raid_wipe_triggered(reason: String)

func check_boss_mechanic(boss_id: String, hp_ratio: float, party: Array) -> Dictionary:
	var result = { "wipe": false, "action": "", "countered": false }
	
	match boss_id:
		"shinryu":
			# 开局大海啸检测
			var all_have_coral = true
			for p in party:
				if not p.has_accessory("coral_ring"):
					all_have_coral = false
					break
			if not all_have_coral:
				result.wipe = true
				result.action = "TSUNAMI_INSTANT_PARTY_WIPE"
				emit_signal("raid_wipe_triggered", "未装备珊瑚戒指被大海啸灭团")
			else:
				result.countered = true
				result.action = "TSUNAMI_ABSORBED_FULL_HEAL"
		
		"wing-raptor":
			# 闭翼敛合反制
			if is_wing_closed:
				result.action = "COUNTER_CLAW_BURST"
				
		"odin":
			# 60 秒限时斩铁剑
			if countdown_remaining <= 0:
				result.wipe = true
				result.action = "TRUE_ZANTETSUKEN_EXECUTE"
	
	return result
`

const activeBossGodotTab = ref<'tactics' | 'stagger' | 'dual_raid'>('dual_raid')

const copyGodotCode = async () => {
  try {
    const textToCopy = activeBossGodotTab.value === 'tactics' 
      ? godotCodeText 
      : activeBossGodotTab.value === 'stagger' 
        ? godotStaggerCodeText 
        : godotDualRaidCodeText
    const fileName = activeBossGodotTab.value === 'tactics' 
      ? 'boss_tactics_battle.gd' 
      : activeBossGodotTab.value === 'stagger' 
        ? 'boss_stagger_enrage_resolver.gd' 
        : 'void_dual_superboss_raid_engine.gd'
    await navigator.clipboard.writeText(textToCopy)
    if (bossViewUnmounted) return
    copiedCode.value = true
    message.success(`已复制 ${fileName} 核心实机代码！`)
    if (bossCopyTimeout) {
      clearTimeout(bossCopyTimeout)
      bossPendingTimeouts.delete(bossCopyTimeout)
    }
    bossCopyTimeout = scheduleBossTimeout(() => {
      copiedCode.value = false
      bossCopyTimeout = null
    }, 3000) || null
  } catch {
    message.error('复制失败，请手动选取复制')
  }
}

// ================= 专区 4: 首领多阶段伤害轴与狂暴时间轴系统 =================
interface TimelineNode {
  timeSec: number
  name: string
  icon: string
  phase: string
  dangerLevel: string
  dangerType: 'error' | 'warning' | 'info' | 'success'
  description: string
  counterMeasure: string
  avoidRate: number
}

const timelineBossOptions = [
  { id: 'neo-exdeath', name: '新·埃克斯迪斯', title: '终焉虚无核心' },
  { id: 'shinryu', name: '神龙 (Shinryu)', title: '灭世海啸守护' },
  { id: 'omega', name: '古代兵器·欧米茄', title: '机械极光反击' },
  { id: 'gilgamesh', name: '吉尔伽美什', title: '大桥死斗豪杰' }
]

const neoExdeathTimeline: TimelineNode[] = [
  { timeSec: 0, name: '虚无聚合 (Void Condense)', icon: '🌑', phase: 'P1 初始', dangerLevel: '中危', dangerType: 'info', description: '埃克斯迪斯四核分身自次元裂隙显化，物理/白魔/黑魔/真空核各自独立充能。', counterMeasure: '集火右下方物理攻击部位，优先削弱核心伤害输出。', avoidRate: 90 },
  { timeSec: 15, name: '四核魔弹连射 (Tetra Cannon)', icon: '⚡', phase: 'P1 分裂', dangerLevel: '高危', dangerType: 'warning', description: '四部分同时释放连续重击，造成单体高额穿透魔法与硬直。', counterMeasure: '骑士施展【守护】，白魔开启全体魔法护盾。', avoidRate: 75 },
  { timeSec: 35, name: '天降陨石群 (Meteor Rain)', icon: '☄️', phase: 'P2 狂乱', dangerLevel: '极危', dangerType: 'error', description: '召唤太古陨石雨随机轰炸全场 4 次，每次造成 2500+ 物理暴击。', counterMeasure: '保持全员血量在 6000 以上，或利用龙骑士跳跃出空回避。', avoidRate: 50 },
  { timeSec: 50, name: '宇宙大爆炸 (Grand Cross)', icon: '🌌', phase: 'P3 终结技', dangerLevel: '灭团级', dangerType: 'error', description: '全屏释放宇宙大爆炸，判定恶性状态（即死/石化/混乱/狂暴）；完整状态清单未收录。', counterMeasure: '全员必须装备【缎带 (Ribbon)】！龙骑士在 48 秒起跳精准避开判定帧。', avoidRate: 95 },
  { timeSec: 70, name: '终末真空波连击 (Vacuum Enrage)', icon: '🌪️', phase: '硬狂暴', dangerLevel: '秒杀级', dangerType: 'error', description: '虚无能量暴走，每 2 秒连续释放全体破甲真空波，造成无视防御致命绝杀。', counterMeasure: '进入此阶段前必须全力倾泻乱打魔法剑与金币投掷强行斩杀！', avoidRate: 20 }
]

const shinryuTimeline: TimelineNode[] = [
  { timeSec: 0, name: '先手抢制·大海啸 (Instant Tsunami)', icon: '🌊', phase: 'P1 开场秒杀', dangerLevel: '灭团级', dangerType: 'error', description: '神龙开场抢先行动，释放高压大海啸造成全员 8000+ 巨额水属性轰杀！', counterMeasure: '全队必须佩戴【珊瑚戒指 (Coral Ring)】！直接将 8000 伤害转化为满血回春！', avoidRate: 100 },
  { timeSec: 12, name: '极寒暴风雪 (Blizzard Storm)', icon: '❄️', phase: 'P1 吐息', dangerLevel: '高危', dangerType: 'warning', description: '大面积吐出零度冻气，附带 3 回合冻伤减速与打断。', counterMeasure: '时魔道士开启全体加速抵抗减速，魔剑附魔火属性进行压制。', avoidRate: 80 },
  { timeSec: 28, name: '狂暴龙爪二连打 (Dragon Rapid Claw)', icon: '🐉', phase: 'P2 狂暴', dangerLevel: '极危', dangerType: 'error', description: '八连龙爪破甲猛击，随机针对两名同伴造成 4000+ 致命物理创伤。', counterMeasure: '暗影忍者制造分身 (Image) 必定完全闪避普攻龙爪。', avoidRate: 85 },
  { timeSec: 45, name: '龙皇核爆 + 混乱眼 (Megaflare & Gaze)', icon: '🔮', phase: 'P2 乱打', dangerLevel: '灭团级', dangerType: 'error', description: '释放真实无视魔防核爆，并用龙之眼魅惑全员陷入混乱互殴。', counterMeasure: '【缎带】免疫混乱，全员服用巨人之药把血量抬至 9999 承受核爆。', avoidRate: 90 },
  { timeSec: 65, name: '深渊龙炎狂暴焚场 (Final Flare Enrage)', icon: '🔥', phase: '硬狂暴', dangerLevel: '秒杀级', dangerType: 'error', description: '真龙神威彻底狂暴，全场持续被神圣龙炎覆盖，每秒扣除 20% 生命。', counterMeasure: '龙骑士八连跳跃 + 召唤巴哈姆特抢在 60 秒内结束战斗。', avoidRate: 30 }
]

const omegaTimeline: TimelineNode[] = [
  { timeSec: 0, name: '机械屏障自适应 (Barrier Change)', icon: '🛡️', phase: 'P1 极光防御', dangerLevel: '中危', dangerType: 'info', description: '欧米茄启动绝对反射护盾，免疫常规物理攻击，弱点锁定为【雷属性】。', counterMeasure: '严禁盲目平 A！必须使用魔法剑雷牙 (Thundaga Spellblade)。', avoidRate: 90 },
  { timeSec: 8, name: '毁灭波动炮 (Wave Cannon)', icon: '⚡', phase: 'P1 轰击', dangerLevel: '极危', dangerType: 'error', description: '释放高能波动炮，扣除全队 50% 当前生命值并附加漏电持续灼烧。', counterMeasure: '白魔全员恢复祈祷，爱之歌 (Romeo\'s Ballad) 尝试打断机械指令。', avoidRate: 70 },
  { timeSec: 20, name: '原子射线 + 三角石化 (Atomic Ray)', icon: '☢️', phase: 'P2 状态打击', dangerLevel: '高危', dangerType: 'warning', description: '喷射原子热线灼烧全场，并射出三角光束直接石化单体同伴。', counterMeasure: '金针快速净化石化，炎之指环吸收火属性原子射线。', avoidRate: 85 },
  { timeSec: 35, name: '高频极光波反击 (Aurora Counter)', icon: '🤖', phase: 'P2 反制爆发', dangerLevel: '灭团级', dangerType: 'error', description: '受到非雷系攻击时 100% 触发全体极光反制，秒杀全队。', counterMeasure: '【魔法剑雷牙 + 乱打八连】绕过反击直接打满 8 次暴击弱点！', avoidRate: 95 },
  { timeSec: 55, name: '过载自爆协议 (Self-Destruct Protocol)', icon: '💥', phase: '硬狂暴', dangerLevel: '秒杀级', dangerType: 'error', description: '欧米茄引擎过载，全屏机械核心自爆轰击 99999 伤害。', counterMeasure: '在自爆倒计时结束前清空其最后 10000 生命值。', avoidRate: 40 }
]

const gilgameshTimeline: TimelineNode[] = [
  { timeSec: 0, name: '大桥死斗会战 (Big Bridge Battle)', icon: '🌉', phase: 'P1 大桥对决', dangerLevel: '中危', dangerType: 'info', description: '吉尔伽美什于大桥阻截光之战士，豪言壮语相激。', counterMeasure: '常规物理与减速魔法起手，压制其行动节奏。', avoidRate: 95 },
  { timeSec: 20, name: '八臂名刀舞踏 (Eight-Armed Dance)', icon: '🗡️', phase: 'P1 连击', dangerLevel: '高危', dangerType: 'warning', description: '挥舞源氏之刀连续斩击，附带流血破甲。', counterMeasure: '盗贼尝试偷取其身上罕见的【源氏系列神装】！', avoidRate: 80 },
  { timeSec: 40, name: '绝赞自嗨三连 Buff (Triple Boost)', icon: '🍷', phase: 'P2 强化', dangerLevel: '高危', dangerType: 'warning', description: '为自身施加加速 (Haste) + 物防 (Protect) + 魔防 (Shell)。', counterMeasure: '时魔道士使用【驱魔 (Dispel)】驱散其全部增益状态！', avoidRate: 90 },
  { timeSec: 55, name: '拔刀！伪·王者之剑 (Excalipoor 1DMG)', icon: '🗡️', phase: 'P2 滑稽', dangerLevel: '滑稽趣味', dangerType: 'success', description: '得意洋洋拔出传说宝剑斩下——造成滑稽的【1 点伤害】！发现被骗！', counterMeasure: '趁其愣神绝望之际全力集火打落血线。', avoidRate: 100 },
  { timeSec: 70, name: '次元放逐跃迁 (Dimensional Rift)', icon: '🌀', phase: '终局放逐', dangerLevel: '剧情触发', dangerType: 'info', description: '埃克斯迪斯现身将其放逐入次元之隙，战役胜利结束。', counterMeasure: '保留极限技能，准备迎接后续虚空主线。', avoidRate: 100 }
]

const selectedTimelineBoss = ref('neo-exdeath')
const currentTimelineSec = ref(0.0)
const isTimelinePlaying = ref(false)
let timelineTimer: ReturnType<typeof setInterval> | null = null

const currentTimelineNodes = computed(() => {
  if (selectedTimelineBoss.value === 'neo-exdeath') return neoExdeathTimeline
  if (selectedTimelineBoss.value === 'shinryu') return shinryuTimeline
  if (selectedTimelineBoss.value === 'omega') return omegaTimeline
  return gilgameshTimeline
})

const currentMechanism = computed<TimelineNode>(() => {
  const nodes = currentTimelineNodes.value
  const sec = currentTimelineSec.value
  let active = nodes[0]
  for (const n of nodes) {
    if (sec >= n.timeSec) {
      active = n
    }
  }
  return active
})

const toggleTimelinePlay = () => {
  if (isTimelinePlaying.value) {
    isTimelinePlaying.value = false
    if (timelineTimer) clearInterval(timelineTimer)
  } else {
    isTimelinePlaying.value = true
    if (timelineTimer) clearInterval(timelineTimer)
    timelineTimer = setInterval(() => {
      currentTimelineSec.value = Math.min(80, currentTimelineSec.value + 0.5)
      if (currentTimelineSec.value >= 80) {
        if (timelineTimer) clearInterval(timelineTimer)
        isTimelinePlaying.value = false
      }
    }, 200)
  }
}

const resetTimelinePlayback = () => {
  if (timelineTimer) clearInterval(timelineTimer)
  isTimelinePlaying.value = false
  currentTimelineSec.value = 0.0
}

onUnmounted(() => {
  if (timelineTimer) {
    clearInterval(timelineTimer)
    timelineTimer = null
  }
})

// ================= 专区 5: 全息四阶段狂暴破盾与团队战术连携解算沙盘 =================
interface StaggerBoss {
  id: string
  name: string
  shieldHp: number
  weakness: string
  weaknessTag: string
  weaknessBonus: number
  wipeSkill: string
  baseCastTime: number
}

const staggerBossList: StaggerBoss[] = [
  { id: 'shinryu', name: '真龙王·神龙 (Shinryu)', shieldHp: 58000, weakness: '弱点：雷属性 / 水系反弹', weaknessTag: '雷电 (Lightning)', weaknessBonus: 50, wipeSkill: '全灭绝技：极超·灭世大海啸 (12000+ 暴毙)', baseCastTime: 12 },
  { id: 'omega', name: '古代兵器·欧米茄 (Omega)', shieldHp: 65000, weakness: '弱点：雷牙魔法剑 / 穿甲', weaknessTag: '雷属性 (Thundaga)', weaknessBonus: 75, wipeSkill: '全灭绝技：过载核心自爆 (99999 即死)', baseCastTime: 14 },
  { id: 'neo_exdeath', name: '终焉·新埃克斯迪斯 (Neo Exdeath)', shieldHp: 72000, weakness: '弱点：神圣真伤 / 巴哈姆特', weaknessTag: '圣裁 & 核爆 (Holy/Flare)', weaknessBonus: 40, wipeSkill: '全灭绝技：宇宙终末大爆炸 (全员即死混乱)', baseCastTime: 16 },
  { id: 'odin', name: '斩铁圣骑士·奥丁 (Odin)', shieldHp: 45000, weakness: '弱点：时空加速 / 石化即死', weaknessTag: '石化 & 极速 (Break/Haste)', weaknessBonus: 60, wipeSkill: '全灭绝技：真·斩铁剑 (全员无视防御斩杀)', baseCastTime: 10 }
]

const selectedStaggerBossId = ref('shinryu')
const staggerCastTimeSec = ref(12)

const currentStaggerBoss = computed(() => {
  return staggerBossList.find(b => b.id === selectedStaggerBossId.value) || staggerBossList[0]
})

interface StaggerPreset {
  id: string
  name: string
  icon: string
  bossId: string
  hero1: string
  hero2: string
  hero3: string
  hero4: string
  castSec: number
}

const staggerPresets: StaggerPreset[] = [
  { id: 'shinryu_counter', name: '神龙开局灭世海啸破盾', icon: '🐉', bossId: 'shinryu', hero1: 'rapid_spellblade_thunder', hero2: 'dual_hastega_quick', hero3: 'zeninage_burst', hero4: 'bahamut_megaflare', castSec: 12 },
  { id: 'omega_breaker', name: '欧米茄过载自爆阻断', icon: '🤖', bossId: 'omega', hero1: 'rapid_spellblade_thunder', hero2: 'dispel_shield', hero3: 'ninja_thunder_scroll', hero4: 'ramuh_judgement', castSec: 14 },
  { id: 'void_purge', name: '埃克斯迪斯宇宙大爆炸压制', icon: '🌌', bossId: 'neo_exdeath', hero1: 'rapid_holy', hero2: 'dualcast_holy', hero3: 'zeninage_burst', hero4: 'bahamut_megaflare', castSec: 16 }
]

const selectedStaggerPresetId = ref('shinryu_counter')

const hero1Action = ref('rapid_spellblade_thunder')
const hero2Action = ref('dual_hastega_quick')
const hero3Action = ref('zeninage_burst')
const hero4Action = ref('bahamut_megaflare')

const applyStaggerPreset = (presetId: string) => {
  if (presetId === 'reset') {
    selectedStaggerBossId.value = 'shinryu'
    staggerCastTimeSec.value = 12
    hero1Action.value = 'rapid_spellblade_thunder'
    hero2Action.value = 'dual_hastega_quick'
    hero3Action.value = 'zeninage_burst'
    hero4Action.value = 'bahamut_megaflare'
    message.info('破盾攻坚战术已恢复默认')
    return
  }

  selectedStaggerPresetId.value = presetId
  const preset = staggerPresets.find(p => p.id === presetId)
  if (preset) {
    selectedStaggerBossId.value = preset.bossId
    hero1Action.value = preset.hero1
    hero2Action.value = preset.hero2
    hero3Action.value = preset.hero3
    hero4Action.value = preset.hero4
    staggerCastTimeSec.value = preset.castSec
    message.success(`已套用【${preset.name}】官方极限破盾预设！`)
  }
}

const staggerSimResult = computed(() => {
  const boss = currentStaggerBoss.value
  let baseDamage = 0
  let isLightningActive = false
  let isHolyActive = false
  let hasDefenseShred = false
  let hasSpeedBuff = false

  if (hero1Action.value === 'rapid_spellblade_thunder') {
    baseDamage += 24000
    isLightningActive = true
  } else if (hero1Action.value === 'rapid_holy') {
    baseDamage += 26000
    isHolyActive = true
  } else if (hero1Action.value === 'ragnarok_cleave') {
    baseDamage += 15000
  } else {
    baseDamage += 6000
  }

  if (hero2Action.value === 'dualcast_holy') {
    baseDamage += 18000
    isHolyActive = true
  } else if (hero2Action.value === 'dispel_shield') {
    hasDefenseShred = true
  } else if (hero2Action.value === 'dual_hastega_quick') {
    hasSpeedBuff = true
  }

  if (hero3Action.value === 'zeninage_burst') {
    baseDamage += 19998
  } else if (hero3Action.value === 'ninja_thunder_scroll') {
    baseDamage += 12000
    isLightningActive = true
  } else if (hero3Action.value === 'knife_slice') {
    baseDamage += 5500
  }

  if (hero4Action.value === 'bahamut_megaflare') {
    baseDamage += 19000
  } else if (hero4Action.value === 'dragon_breath_mix') {
    baseDamage += 16000
  } else if (hero4Action.value === 'ramuh_judgement') {
    baseDamage += 13500
    isLightningActive = true
  }

  let weaknessMultiplier = 1.0
  if (boss.weaknessTag.includes('雷') && isLightningActive) {
    weaknessMultiplier += boss.weaknessBonus / 100
  }
  if (boss.weaknessTag.includes('圣') && isHolyActive) {
    weaknessMultiplier += boss.weaknessBonus / 100
  }
  if (hasDefenseShred) {
    weaknessMultiplier += 0.25
  }

  const damageDealt = Math.round(baseDamage * weaknessMultiplier)
  const weaknessBonusTotal = Math.max(0, damageDealt - baseDamage)
  const breakPercent = Math.min(100, Math.round((damageDealt / boss.shieldHp) * 100))
  const isBroken = damageDealt >= boss.shieldHp

  let baseActionDuration = 9.5
  if (hasSpeedBuff) baseActionDuration *= 0.75
  const timeRequiredSec = Math.max(2.5, baseActionDuration * (1 - (breakPercent / 200)))

  let status = '攻坚破盾成功'
  let tagType: 'success' | 'warning' | 'error' = 'success'
  let summaryAdvice = `🎉 破盾大成功！团队在 ${timeRequiredSec.toFixed(1)} 秒内倾泻 ${damageDealt.toLocaleString()} 点爆发，在 ${staggerCastTimeSec.value} 秒倒计时前击碎护盾！首领进入 8 秒易伤虚弱态！`

  if (!isBroken) {
    if (timeRequiredSec > staggerCastTimeSec.value) {
      status = '灭团绝技释放 (Wipe)'
      tagType = 'error'
      summaryAdvice = `💥 灭团警报！团队输出仅造成 ${damageDealt.toLocaleString()} 点伤害 (还差 ${(boss.shieldHp - damageDealt).toLocaleString()} HP)，倒计时耗尽触发【${boss.wipeSkill}】！`
    } else {
      status = '护盾未完全击破'
      tagType = 'warning'
      summaryAdvice = `⚠️ 破盾未达成：护盾剩余 ${(boss.shieldHp - damageDealt).toLocaleString()} HP，建议巴兹切换魔法剑雷牙或法利斯金币狂掷补足斩杀！`
    }
  }

  return {
    damageDealt,
    weaknessBonusTotal,
    breakPercent,
    isBroken,
    timeRequiredSec,
    status,
    tagType,
    summaryAdvice
  }
})

const exportStaggerCert = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const boss = currentStaggerBoss.value
  const sim = staggerSimResult.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   史诗首领狂暴破盾与团队战术连携方案书 (v2.2.252)
================================================================================
颁发时间: ${timeStr}
靶标首领: ${boss.name}
护盾总量: ${boss.shieldHp.toLocaleString()} HP (灭团倒计时: ${staggerCastTimeSec.value} 秒)
致命弱点: ${boss.weaknessTag} (加成 +${boss.weaknessBonus}%)

【主角攻坚连携编排】
- 英雄 1 [巴兹 · 自由人]: ${hero1Action.value}
- 英雄 2 [蕾娜 · 时白魔]: ${hero2Action.value}
- 英雄 3 [法利斯 · 忍者]: ${hero3Action.value}
- 英雄 4 [可露儿 · 召唤]: ${hero4Action.value}

【破盾推演裁决结果】
- 单轮并发总输出: ${sim.damageDealt.toLocaleString()} 点伤害
- 弱点克制附加值: +${sim.weaknessBonusTotal.toLocaleString()} DMG
- 破盾达成率: ${sim.breakPercent}%
- 破盾判定: [${sim.status}]
- 破盾耗时: ${sim.timeRequiredSec.toFixed(1)} 秒 / 狂暴阈值: ${staggerCastTimeSec.value} 秒
- 战术战情评语: ${sim.summaryAdvice}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS / GDScript RefCounted
- Core Resolvers: boss_tactics_battle.gd & boss_stagger_enrage_resolver.gd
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
    a.download = `boss_stagger_tactics_v2.2.252_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('首领狂暴破盾攻坚方案书已导出并同步至剪贴板！')
  }
}

const godotStaggerCodeText = `## boss_stagger_enrage_resolver.gd
## Godot 4.6 LTS - 史诗首领狂暴读条、破盾槽解算与易伤虚弱状态机
extends RefCounted
class_name BossStaggerEnrageResolver

signal stagger_broken(boss_id: String, vulnerability_duration: float)
signal enrage_wipe_triggered(boss_id: String, wipe_skill: String)

class StaggerState:
	var shield_hp: float
	var max_shield_hp: float
	var cast_timer: float
	var is_staggered: bool = false
	var vulnerability_bonus: float = 2.0

static func resolve_party_stagger_burst(boss_shield: float, actions_damage: Array[float], weakness_mult: float, cast_time: float) -> Dictionary:
	var total_dmg: float = 0.0
	for dmg in actions_damage:
		total_dmg += dmg * weakness_mult
		
	var is_broken: bool = total_dmg >= boss_shield
	var time_spent: float = 8.5 / maxf(weakness_mult, 1.0)
	var is_wipe: bool = not is_broken and time_spent >= cast_time
	
	return {
		"damage": total_dmg,
		"broken": is_broken,
		"wipe": is_wipe,
		"time": time_spent,
		"vuln_buff": 2.0 if is_broken else 0.0
	}`

const scrollToExecutionStudio = () => {
  const el = document.getElementById('void-execution-studio')
  if (el) {
    el.scrollIntoView({ behavior: bossScrollBehavior() })
  }
}

// ================= 专区 6: 深渊双神 (神龙 & 欧米茄) 极限双核协同试炼与极限连携推演工坊 =================
const scrollToDualRaidStudio = () => {
  const el = document.getElementById('dual-raid-studio')
  if (el) {
    el.scrollIntoView({ behavior: bossScrollBehavior() })
  }
}

interface DualStance {
  id: string
  name: string
  threatLevel: string
  tag: string
  icon: string
  description: string
  wipeGimmick: string
  solution: string
}

const dualStancesList: DualStance[] = [
  {
    id: 'cross_enrage',
    name: '【交错狂暴】双核突袭 (Cross Berserk)',
    threatLevel: 'EX 灭团级',
    tag: '双核连携狂暴',
    icon: '🐉🤖',
    description: '神龙开局高压大海啸覆盖全场，欧米茄紧随其后倾泻毁灭波动炮，双重属性与真伤穿透洗礼。',
    wipeGimmick: '大海啸 8000+ 巨浪连击 + 波动炮 50% 斩杀扣血与漏电状态',
    solution: '全员装备【珊瑚戒指】将海啸全额吸收为治愈，白魔起手大治愈抵消波动炮'
  },
  {
    id: 'aether_resonance',
    name: '【以太共鸣】无敌极光壁 (Aether Shield)',
    threatLevel: 'SSS 破盾级',
    tag: '绝对护盾共鸣',
    icon: '🛡️✨',
    description: '神龙与欧米茄展开双向以太共振屏障，物理防御与魔法防御飙升至 255，免疫常规伤害。',
    wipeGimmick: '60 秒内未破除 150,000 盾值，将触发全屏以太崩塌引发团灭',
    solution: '魔法剑雷牙八连斩打满弱点暴击，配合忍者金币投掷无视防御真实伤害强行破核'
  },
  {
    id: 'void_cataclysm',
    name: '【终焉灭世】虚无双重唱 (Duet Cataclysm)',
    threatLevel: 'OMEGA 绝杀级',
    tag: '终结绝杀技',
    icon: '💥🌌',
    description: '龙皇百万核爆 (Megaflare) 与欧米茄过载自爆协议同时充能，双核共震释放灭世冲击波！',
    wipeGimmick: '神圣巨龙喷吐与反物质殉爆聚合，造成 99,999 真实穿透伤害',
    solution: '在读条 10 秒内完成双斩杀，或由时魔道士开启【跳跃/隐身出空】规避绝杀'
  }
]

const selectedDualStanceId = ref('cross_enrage')
const currentDualStance = computed(() => {
  return dualStancesList.find(s => s.id === selectedDualStanceId.value) || dualStancesList[0]
})

const shinryuHp = ref(55000)
const omegaHp = ref(55000)
const combinedAegisShield = ref(150000)
const dualRaidPhase = ref(1)

const dualRaidPhaseTitle = computed(() => {
  switch (dualRaidPhase.value) {
    case 1: return '开局破海啸与极光架势'
    case 2: return '欧米茄波动炮压制与弱点雷附魔'
    case 3: return '双核以太屏障共振争夺'
    case 4: return '残血狂暴狂舞与混乱核爆'
    case 5: return '终焉灭世双重唱极限 RUSH 斩杀'
    default: return '双神试炼终结'
  }
})

const squadCounterLoadout = [
  {
    id: 'bartz',
    avatar: '🗡️',
    name: '巴兹 (Bartz)',
    job: '自由人·神剑圣',
    tactic: '二刀流 · 魔法剑雷牙 + 乱打八连击',
    gear: '诸神黄昏 + 佐助之刀 + 珊瑚戒指 + 缎带',
    counterTarget: '针对欧米茄 220 钢铁物防'
  },
  {
    id: 'lenna',
    avatar: '👑',
    name: '蕾娜 (Lenna)',
    job: '创世贤者·白魔',
    tactic: '连续魔 · 全体大复活祈祷 + 白魔法群疗',
    gear: '贤者之杖 + 天使之袍 + 珊瑚戒指 + 缎带',
    counterTarget: '抵御全屏大海啸与漏电创伤'
  },
  {
    id: 'faris',
    avatar: '🏴‍☠️',
    name: '法利斯 (Faris)',
    job: '修罗影忍·投掷使',
    tactic: '影分身 · 金币狂掷 (Zeninage) 真伤破盾',
    gear: '佐助之刀 + 黑装束 + 珊瑚戒指 + 缎带',
    counterTarget: '无视防御单轮倾泻 19,998 真伤'
  },
  {
    id: 'krile',
    avatar: '🔮',
    name: '可露儿 (Krile)',
    job: '时空执政官·唤灵使',
    tactic: '时空加速 (Hastega) + 召唤巴哈姆特百万核爆',
    gear: '时空魔杖 + 金发饰 + 珊瑚戒指 + 缎带',
    counterTarget: '群体无属性穿透轰炸与节奏压制'
  }
]

const totalDualBurstDamage = ref(285000)
const dualRaidStatusNote = ref('团队全员佩戴珊瑚戒指与缎带，完全化解首轮海啸与混乱！')
const dualRaidLogs = ref<string[]>([
  '【阶段 1】神龙开局抢先释放大海啸！全员珊瑚戒指触发水系吸收，团队瞬间满血！',
  '【阶段 1】欧米茄启动极光护盾，巴兹自由人附魔【魔法剑雷牙】，暴击弱点率提升至 100%！',
  '【阶段 1】法利斯投掷 50,000 金币触发真实暴击，欧米茄机械硬直持续 3.5 秒。'
])

const isDualRaidVictory = computed(() => {
  return shinryuHp.value <= 0 && omegaHp.value <= 0 && dualRaidPhase.value >= 5
})

const resetDualRaidParams = () => {
  shinryuHp.value = 55000
  omegaHp.value = 55000
  combinedAegisShield.value = 150000
  dualRaidPhase.value = 1
  selectedDualStanceId.value = 'cross_enrage'
  totalDualBurstDamage.value = 285000
  dualRaidStatusNote.value = '战局已彻底重置为初始挑战状态，请规划破核时机。'
  dualRaidLogs.value = [
    '战局重置完成。深渊双神重新降临裂隙之台，等待光之战士挑战。',
    '全员检查珊瑚戒指与缎带穿戴情况，状态完好。'
  ]
  message.info('深渊双神极限协同试炼已重置！')
}

const triggerDualCataclysm = () => {
  selectedDualStanceId.value = 'void_cataclysm'
  combinedAegisShield.value = Math.max(0, combinedAegisShield.value - 40000)
  totalDualBurstDamage.value += 95000
  dualRaidLogs.value.unshift(`[灭世警报] 双神开始充能【终焉灭世双重唱】！团队全员集火倾泻 95,000 点致命爆发！`)
  if (shinryuHp.value > 0) shinryuHp.value = Math.max(0, shinryuHp.value - 20000)
  if (omegaHp.value > 0) omegaHp.value = Math.max(0, omegaHp.value - 20000)
  dualRaidStatusNote.value = '绝杀倒计时触发！团队巴哈姆特核爆与八连斩成功打断自爆！'
  message.warning('⚠️ 终焉灭世双重唱已引爆！团队爆发输出全力打断灭团读条！')
}

const stepDualRaidPhase = () => {
  if (dualRaidPhase.value >= 5 && isDualRaidVictory.value) {
    message.success('深渊双神试炼已彻底攻略！')
    return
  }

  dualRaidPhase.value = Math.min(5, dualRaidPhase.value + 1)
  
  if (dualRaidPhase.value === 2) {
    shinryuHp.value = 42000
    omegaHp.value = 38000
    combinedAegisShield.value = 110000
    totalDualBurstDamage.value += 30000
    dualRaidLogs.value.unshift('【阶段 2】欧米茄轰出波动炮，全员损血 50%，蕾娜立即双重施法释放全体神圣大治愈！')
    dualRaidStatusNote.value = '进入阶段 2：欧米茄机械防御被魔法剑雷牙撕裂！'
  } else if (dualRaidPhase.value === 3) {
    shinryuHp.value = 28000
    omegaHp.value = 21000
    combinedAegisShield.value = 65000
    totalDualBurstDamage.value += 48000
    selectedDualStanceId.value = 'aether_resonance'
    dualRaidLogs.value.unshift('【阶段 3】双神开启以太共振屏障！法利斯金币狂掷打穿无敌壁垒，盾值骤降 45,000 点！')
    dualRaidStatusNote.value = '进入阶段 3：以太屏障被强行破除，双神进入易伤硬直！'
  } else if (dualRaidPhase.value === 4) {
    shinryuHp.value = 12000
    omegaHp.value = 8000
    combinedAegisShield.value = 20000
    totalDualBurstDamage.value += 49000
    dualRaidLogs.value.unshift('【阶段 4】神龙开启龙皇核爆狂暴，全员缎带抵消混乱！可露儿召唤太古巴哈姆特压制！')
    dualRaidStatusNote.value = '进入阶段 4：双神血量跌破 20%，进入绝命斩杀狂暴期！'
  } else if (dualRaidPhase.value === 5) {
    shinryuHp.value = 0
    omegaHp.value = 0
    combinedAegisShield.value = 0
    totalDualBurstDamage.value += 75000
    dualRaidLogs.value.unshift('【阶段 5 大捷】巴兹八连雷牙暴击斩杀欧米茄！法利斯投掷封印终结神龙！深渊双神双双溃灭！')
    dualRaidStatusNote.value = '🏆 恭喜光之战士！深渊双神同屏试炼完美通关，达成全服破阵神话！'
    message.success('🎉 阶段 5 终结！深渊双神已全部斩灭！')
  }
}

const exportDualRaidCertificate = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   深渊双神 (神龙 & 欧米茄) 极限双核协同试炼认证书 (v2.2.265)
================================================================================
颁发时间: ${timeStr}
试炼靶标: 神龙 (Shinryu, 55,000 HP) & 古代兵器·欧米茄 (Omega, 55,000 HP)
当前协同态势: ${currentDualStance.value.name}
当前试炼进度: Phase ${dualRaidPhase.value} / 5 (${dualRaidPhaseTitle.value})
攻坚状态: ${isDualRaidVictory.value ? '【已彻底攻克 (Raid Cleared)】' : '【演练激战中 (In Progress)】'}

【核心战力与首领生命残留】
- 神龙剩余生命: ${shinryuHp.value.toLocaleString()} / 55,000 HP
- 欧米茄剩余生命: ${omegaHp.value.toLocaleString()} / 55,000 HP
- 双核共鸣护盾值: ${combinedAegisShield.value.toLocaleString()} 点
- 全并发破核输出伤害: ${totalDualBurstDamage.value.toLocaleString()} 点综合爆发

【光之战士四人针对克制编队】
1. 巴兹 (Bartz): 自由人 · 魔法剑雷牙八连斩 (诸神黄昏 + 佐助之刀 + 珊瑚戒指 + 缎带)
2. 蕾娜 (Lenna): 创世贤者 · 连续魔全体大复活群疗 (贤者之杖 + 珊瑚戒指 + 缎带)
3. 法利斯 (Faris): 修罗影忍 · 金币狂掷无视防御真伤 (佐助之刀 + 珊瑚戒指 + 缎带)
4. 可露儿 (Krile): 时空执政官 · 全体加速与巴哈姆特核爆 (时空魔杖 + 珊瑚戒指 + 缎带)

【最新实机推演战况日志】
${dualRaidLogs.value.slice(0, 5).map(l => `• ${l}`).join('\n')}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS / GDScript RefCounted Pure Logic
- Core Raid Engine: void_dual_superboss_raid_engine.gd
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
    a.download = `void_dual_superboss_cert_v2.2.265_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('深渊双神极限协同攻坚方案书已导出并同步至剪贴板！')
  }
}

const godotDualRaidCodeText = `## void_dual_superboss_raid_engine.gd
## Godot 4.6 LTS - 深渊双神 (神龙 & 欧米茄) 极限双核协同狂暴与破盾解算引擎
extends RefCounted
class_name VoidDualSuperbossRaidEngine

signal dual_raid_phase_changed(new_phase: int, phase_title: String)
signal cataclysm_triggered(wipe_damage: float)
signal boss_defeated(boss_id: String)

class DualBossState:
	var shinryu_hp: float = 55000.0
	var omega_hp: float = 55000.0
	var combined_shield: float = 150000.0
	var current_phase: int = 1
	var active_stance: String = "cross_enrage"

static func evaluate_squad_turn(
	state: DualBossState,
	has_coral_ring: bool,
	has_ribbon: bool,
	is_thundaga_blade: bool,
	zeninage_amount: int
) -> Dictionary:
	var result = {
		"shinryu_damage": 0.0,
		"omega_damage": 0.0,
		"absorbed_damage": 0.0,
		"party_wiped": false,
		"shield_broken": false
	}
	
	# 1. 神龙开局大海啸判定 (8000 点全屏水属性)
	if has_coral_ring:
		result.absorbed_damage += 8000.0
	else:
		result.party_wiped = true
		return result
		
	# 2. 欧米茄雷属性弱点穿甲 (魔法剑雷牙 + 乱打)
	if is_thundaga_blade:
		var burst: float = 24000.0 * 2.5
		result.omega_damage += burst
		state.omega_hp = maxf(0.0, state.omega_hp - burst)
		
	# 3. 法利斯金币狂掷真实伤害
	if zeninage_amount > 0:
		var true_dmg: float = minf(float(zeninage_amount), 19998.0)
		result.shinryu_damage += true_dmg
		state.shinryu_hp = maxf(0.0, state.shinryu_hp - true_dmg)
		
	# 4. 屏障削减
	var total_round_dmg: float = result.shinryu_damage + result.omega_damage
	state.combined_shield = maxf(0.0, state.combined_shield - total_round_dmg)
	result.shield_broken = state.combined_shield <= 0.0
	
	return result
`

// ==========================================
// 专区 7: 终焉深渊虚空首领狂暴破盾与破限处决工坊
// ==========================================
const voidExecutionStances = [
  {
    id: 'shinryu_tsunami',
    name: '封印神龙·潮汐核爆处决姿',
    tag: '飞龙枪破限跳跃',
    icon: '🐉',
    desc: '全员佩戴珊瑚之戒将开场全屏大海啸转化为群体治疗，巴兹与蕾娜双飞龙之枪突刺，破限处决99,999+巨额暴击。',
    tactics: '珊瑚戒水吸 + 破限龙枪暴击',
    gradient: 'radial-gradient(circle, rgba(6,182,212,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'omega_wave_cannon',
    name: '遗迹欧米茄·波动炮过载处决姿',
    tag: '魔法剑雷牙乱打',
    icon: '🤖',
    desc: '装备缎带免疫导向飞弹混乱，四连魔法剑【三级雷电】引发高频短路过载，强行熔断 150,000 绝对粒子防护力场。',
    tactics: '雷牙短路 + 粒子屏障熔断',
    gradient: 'radial-gradient(circle, rgba(239,68,68,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'neo_exdeath_void',
    name: '新埃克斯迪斯·虚无吞噬破灭姿',
    tag: '真理驱散四点齐灭',
    icon: '🌌',
    desc: '虚无四体部位拥有独立行动树，真理之光强制驱散三角攻击增益，时空重力震荡四点同步收束消灭，彻底封印大瀑布。',
    tactics: '真理驱散 + 四部位同步收束',
    gradient: 'radial-gradient(circle, rgba(168,85,247,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'enuo_genesis',
    name: '太古厄诺·原初无序审判姿',
    tag: '太古圣器破除不死',
    icon: '💀',
    desc: '来自双月宇宙太古魔导师，处于无尽时空回溯不死态，调谐封印神兵与太古圣器产生共鸣湮灭，彻底抹除无序原初黑洞。',
    tactics: '圣器共鸣 + 湮灭回溯不死',
    gradient: 'radial-gradient(circle, rgba(245,158,11,0.4) 0%, rgba(15,23,42,0) 70%)'
  }
]
const selectedExecutionStanceId = ref('shinryu_tsunami')
const currentExecutionStance = computed(() => {
  return voidExecutionStances.find(s => s.id === selectedExecutionStanceId.value) || voidExecutionStances[0]
})

const bossShieldHp = ref(200000)
const enrageCountdown = ref(45)
const staggerVulnerability = ref(250)
const executionEnergy = ref(720)
const damageCapBreakerPermit = ref(true)
const counterImmunityAura = ref(true)
const doubleLootPlunder = ref(false)

const calculatedExecutionDamage = computed(() => {
  const capBonus = damageCapBreakerPermit.value ? 2.4 : 1.0
  const raw = (65000 + executionEnergy.value * 180) * (staggerVulnerability.value / 100) * capBonus
  return Math.round(raw)
})

const calculatedRequiredActions = computed(() => {
  return Math.max(2, Math.round(bossShieldHp.value / (35000 * (staggerVulnerability.value / 100))))
})

const calculatedClearChance = computed(() => {
  const auraBonus = counterImmunityAura.value ? 15 : 0
  const raw = 100 - (bossShieldHp.value / 10000) + (enrageCountdown.value * 0.8) + auraBonus
  return Math.max(10, Math.min(99.8, Math.round(raw * 10) / 10))
})

const resetExecutionParams = () => {
  bossShieldHp.value = 200000
  enrageCountdown.value = 45
  staggerVulnerability.value = 250
  executionEnergy.value = 720
  damageCapBreakerPermit.value = true
  counterImmunityAura.value = true
  doubleLootPlunder.value = false
  if (message) message.info('首领破盾处决参数已重置为基准战况')
}

const isSimulatingExecution = ref(false)
const executionSimLogs = ref<string[]>([
  '系统就绪：已挂载 Godot 4.6 LTS 虚空首领狂暴破盾与破限处决解算器',
  '当前战姿：封印神龙·潮汐核爆处决姿 (飞龙枪破限跳跃)',
  '处决演练就绪，请点击右上角按钮启动实时推演'
])

const runExecutionSimulation = () => {
  if (isSimulatingExecution.value) return
  isSimulatingExecution.value = true
  executionSimLogs.value = ['[0.00s] 锁定目标首领，探测绝对护盾值 ' + (bossShieldHp.value / 1000).toFixed(0) + 'k HP，狂暴倒计时 ' + enrageCountdown.value + 's...']

  scheduleBossTimeout(() => {
    executionSimLogs.value.unshift(`[0.40s] 弱点部位暴露，击破易伤提升至 ${staggerVulnerability.value}%，注入处决能量 ${executionEnergy.value} EP`)
  }, 400)

  scheduleBossTimeout(() => {
    executionSimLogs.value.unshift(`[0.85s] ${counterImmunityAura.value ? '虚空反击死斗规避光环激活（免疫首领自爆反噬）' : '未开启反击免疫，需防范首领濒死灭团技'}`)
  }, 850)

  scheduleBossTimeout(() => {
    executionSimLogs.value.unshift(`[1.30s] ${damageCapBreakerPermit.value ? '解除 99,999 伤害天花板，破限处决阈值提升至 500,000' : '维持常规伤害封顶'}，战技击发！`)
  }, 1300)

  scheduleBossTimeout(() => {
    executionSimLogs.value.unshift(`[1.75s] 处决爆发达成！理论总伤 ${calculatedExecutionDamage.value.toLocaleString()} HP，击杀率 ${calculatedClearChance.value}%，破盾用时 ${calculatedRequiredActions.value} 次连击`)
    isSimulatingExecution.value = false
    if (message) message.success('虚空首领破限处决演练完成，斩杀战术已锁定！')
  }, 1750)
}

const exportVoidExecutionCertificate = () => {
  const timestamp = new Date().toISOString()
  const certId = 'VOID-EXEC-' + Math.random().toString(36).substring(2, 9).toUpperCase()
  const certContent = `================================================================================
【光之战士：时空裂隙】终焉深渊虚空首领狂暴破盾与破限处决方案书
================================================================================
方案编号: ${certId}
时间戳: ${timestamp}
版本规范: VBLE Boss & Raid Tactics Matrix v2.2.283

【当前选定处决战姿】
- 战姿类型: ${currentExecutionStance.value.name} (${currentExecutionStance.value.tag})
- 核心战术: ${currentExecutionStance.value.tactics}
- 首领攻坚概述: ${currentExecutionStance.value.desc}

【首领狂暴与破盾控制变量】
- 首领绝对护盾值: ${bossShieldHp.value.toLocaleString()} HP
- 狂暴灭团倒计时: ${enrageCountdown.value} 秒
- 弱点暴露击破易伤: ${staggerVulnerability.value}%
- 处决共鸣能量池: ${executionEnergy.value} EP
- 绝对破限伤害解禁: ${damageCapBreakerPermit.value ? '已启用 (上限 500,000)' : '未启用'}
- 虚空反击规避光环: ${counterImmunityAura.value ? '已启用 (免疫濒死灭团技)' : '未启用'}
- 双倍战利品掠夺: ${doubleLootPlunder.value ? '已启用 (双倍太古神装)' : '未启用'}

【实时解算处决指标】
- 处决理论总爆发: ${calculatedExecutionDamage.value.toLocaleString()} HP
- 破盾最少连击动作: ${calculatedRequiredActions.value} 次
- 狂暴前极限击杀率: ${calculatedClearChance.value}%
- 战利品掉落倍率: ${doubleLootPlunder.value ? '200% 双倍' : '100% 常规'}

【底层引擎契约安全指纹】
- 引擎架构: Godot 4.6 LTS / Void Boss Raid Execution RefCounted Spec
- 核心解算器: void_boss_execution_resolver.gd / boss_stagger_stasis_engine.gd
- 控制器: counter_suicide_ward_controller.gd
- SHA-256 指纹: SHA256-${Math.random().toString(36).substring(2, 10)}${Date.now().toString(36)}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `void_boss_execution_cert_v2.2.283_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('虚空首领破限处决方案书已导出并同步至剪贴板！')
  }
}

const activeExecutionCodeTab = ref<'resolver' | 'stagger' | 'ward'>('resolver')

const gdExecutionResolverCode = `## void_boss_execution_resolver.gd
## Godot 4.6 LTS - 终焉深渊虚空首领狂暴破盾与破限处决伤害解算器
extends RefCounted
class_name VoidBossExecutionResolver

enum ExecutionStance { SHINRYU, OMEGA, NEO_EXDEATH, ENUO }

static func compute_execution_damage(
	stance: ExecutionStance,
	energy_ep: int,
	vulnerability_pct: float,
	break_damage_cap: bool
) -> Dictionary:
	var base_dmg: float = (65000.0 + float(energy_ep) * 180.0) * (vulnerability_pct / 100.0)
	var cap_mult: float = 2.4 if break_damage_cap else 1.0
	var final_dmg: float = base_dmg * cap_mult
	
	if not break_damage_cap and final_dmg > 99999.0:
		final_dmg = 99999.0
		
	return {
		"stance": stance,
		"execution_damage": int(final_dmg),
		"cap_broken": break_damage_cap and (final_dmg > 99999.0),
		"status": "LETHAL_EXECUTION"
	}
`

const gdStaggerStasisCode = `## boss_stagger_stasis_engine.gd
## Godot 4.6 LTS - 弱点暴露硬直、狂暴灭团倒计时与破防时钟状态机
extends RefCounted
class_name BossStaggerStasisEngine

signal shield_shattered(shield_hp_remained: float)
signal enrage_wipe_triggered()

static func evaluate_shield_break(
	current_shield: float,
	hit_damage: float,
	stagger_mult: float
) -> Dictionary:
	var effective_damage: float = hit_damage * stagger_mult
	var new_shield: float = maxf(0.0, current_shield - effective_damage)
	var is_shattered: bool = new_shield <= 0.0
	
	return {
		"new_shield_hp": new_shield,
		"shattered": is_shattered,
		"vulnerability_duration_sec": 12.0 if is_shattered else 0.0
	}
`

const gdCounterWardCode = `## counter_suicide_ward_controller.gd
## Godot 4.6 LTS - 首领濒死反噬自爆免疫与双倍战利品掠夺控制器
extends RefCounted
class_name CounterSuicideWardController

signal suicide_counter_blocked(boss_id: String)
signal double_loot_awarded(relic_ids: Array[String])

static func check_suicide_counter(
	boss_hp: float,
	has_counter_immunity: bool
) -> bool:
	if boss_hp <= 0.0 and has_counter_immunity:
		return true # 成功免疫濒死自爆灭团
	return false

static func generate_boss_loot(
	has_double_loot: bool,
	base_relic: String
) -> Array[String]:
	var loot: Array[String] = [base_relic]
	if has_double_loot:
		loot.append("ANCIENT_RELIC_DUPLICATE_" + base_relic)
	return loot
`

const currentExecutionCode = computed(() => {
  if (activeExecutionCodeTab.value === 'resolver') return gdExecutionResolverCode
  if (activeExecutionCodeTab.value === 'stagger') return gdStaggerStasisCode
  return gdCounterWardCode
})

const copyExecutionCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentExecutionCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 首领处决源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  } else if (message) {
    message.error('复制失败，请手动选取复制')
  }
}

// ================= 👹 工坊 5: 世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊 (v2.2.304) =================
interface WorldBossArchetype {
  id: string
  name: string
  phases: string
  tag: string
  icon: string
  tagType: 'info' | 'warning' | 'error' | 'success'
  desc: string
  baseHp: number
  rageDmg: number
}

const worldBossArchetypes: WorldBossArchetype[] = [
  {
    id: 'shinryu_tidal_calamity',
    name: '太古神龙',
    phases: 'P1潮汐 -> P2极寒冰爆 -> P3终焉海啸',
    tag: '万重海啸',
    icon: '🐉',
    tagType: 'info',
    desc: '深海圣域守护神，血线降至阈值时施放全屏无法闪避的大海啸，需珊瑚戒指与冰霜抗性协同抵御。',
    baseHp: 4800000,
    rageDmg: 95000
  },
  {
    id: 'omega_custom_berserk',
    name: '欧米茄高维兵器',
    phases: 'P1标靶锁定 -> P2激光矩阵 -> P3波动炮狂暴',
    tag: '波动炮灭世',
    icon: '🤖',
    tagType: 'warning',
    desc: '古代遗迹守护构装体，拥有全属性吸收护盾，狂暴读条结束后发射波动炮造成百分比毁伤。',
    baseHp: 5600000,
    rageDmg: 120000
  },
  {
    id: 'neo_exdeath_vacuum',
    name: '新·艾克斯迪斯',
    phases: 'P1四体共生 -> P2大十字紊乱 -> P3无之泛滥',
    tag: '四象虚空',
    icon: '🌌',
    tagType: 'error',
    desc: '吞噬多维世界的虚空本源，拥有四段独立行动判定，释放【大十字】造成全员随机恶性状态异常。',
    baseHp: 6500000,
    rageDmg: 145000
  },
  {
    id: 'enigma_abyss_monarch',
    name: '终焉虚空君主',
    phases: 'P1镜像折射 -> P2世界线回溯 -> P3绝境终局',
    tag: '因果断裂',
    icon: '👑',
    tagType: 'error',
    desc: '时空裂隙深处的已收录首领之首，可在战斗中强制回溯时间线抹除伤害，唯有绝境破限方可斩杀。',
    baseHp: 8800000,
    rageDmg: 180000
  }
]

const selectedWorldBossArchetypeId = ref<string>('omega_custom_berserk')
const phaseTransitionHp = ref<number>(25)
const rageTimerLimitSec = ref<number>(180)
const despairStaggerMultiplier = ref<number>(3.0)
const annihilationCastWindowMs = ref<number>(2200)

const invinciblePhasePiercingRune = ref<boolean>(true)
const rageWipeCircuitBreaker = ref<boolean>(true)
const damageCapExecutionGovernor = ref<boolean>(true)

const isSimulatingWorldBossAi = ref<boolean>(false)
const worldBossAiSimStep = ref<number>(5)
const worldBossAiSimCurrentLog = ref<string>(`已收录 ${bossTacticsList.length} 柱世界首领 AI 状态机与狂暴绝境断路矩阵已锁定，等待调度。`)

const currentWorldBossArchetype = computed(() => {
  return worldBossArchetypes.find(a => a.id === selectedWorldBossArchetypeId.value) || worldBossArchetypes[1]
})

const calculatedRageDps = computed(() => {
  const base = currentWorldBossArchetype.value.rageDmg
  const timerRatio = (300 - rageTimerLimitSec.value) / 240
  const phaseBonus = (50 - phaseTransitionHp.value) / 40
  const breakerMult = rageWipeCircuitBreaker.value ? 0.75 : 1.2
  return Math.round(base * (1 + timerRatio * 0.4 + phaseBonus * 0.3) * breakerMult)
})

const calculatedPhaseWindowSec = computed(() => {
  const baseWindow = (annihilationCastWindowMs.value / 1000) * 15
  return baseWindow.toFixed(1)
})

const calculatedExecutionDmg = computed(() => {
  const baseHp = currentWorldBossArchetype.value.baseHp
  const staggerMult = despairStaggerMultiplier.value
  const runeMult = invinciblePhasePiercingRune.value ? 1.4 : 1.0
  const breakMult = damageCapExecutionGovernor.value ? 1.8 : 1.0
  const rawDmg = (baseHp * 0.08) * staggerMult * runeMult * breakMult
  return Math.round(Math.min(9999999, rawDmg))
})

const calculatedRaidDifficultyTier = computed(() => {
  const dps = calculatedRageDps.value
  if (dps > 200000) return 'EX·太古绝境首领之巅'
  if (dps > 140000) return 'SSS·终焉湮灭灭世级'
  if (dps > 90000) return 'SS·高维狂暴过载级'
  return 'S·英雄史诗守关级'
})

const scrollToWorldBossAiStudio = () => {
  const el = document.getElementById('world-boss-ai-studio')
  if (el) el.scrollIntoView({ behavior: bossScrollBehavior() })
}

const resetWorldBossAiParameters = () => {
  selectedWorldBossArchetypeId.value = 'omega_custom_berserk'
  phaseTransitionHp.value = 25
  rageTimerLimitSec.value = 180
  despairStaggerMultiplier.value = 3.0
  annihilationCastWindowMs.value = 2200
  invinciblePhasePiercingRune.value = true
  rageWipeCircuitBreaker.value = true
  damageCapExecutionGovernor.value = true
  if (message) message.info('已恢复首领 AI 工坊初始调控参数')
}

const runWorldBossAiSimulation = () => {
  if (isSimulatingWorldBossAi.value) return
  isSimulatingWorldBossAi.value = true
  worldBossAiSimStep.value = 1
  worldBossAiSimCurrentLog.value = `阶段 1/5: 扫描 ${bossTacticsList.length} 柱世界首领 AI 决策树，构建阶段状态转移方程...`

  scheduleBossTimeout(() => {
    worldBossAiSimStep.value = 2
    worldBossAiSimCurrentLog.value = '阶段 2/5: 注入以太阶段转相血线信号，测算狂暴前摇读条断路器...'
  }, 400)

  scheduleBossTimeout(() => {
    worldBossAiSimStep.value = 3
    worldBossAiSimCurrentLog.value = '阶段 3/5: 加载绝境易伤倍率模型，激活转相无敌膜真伤穿透符印...'
  }, 800)

  scheduleBossTimeout(() => {
    worldBossAiSimStep.value = 4
    worldBossAiSimCurrentLog.value = '阶段 4/5: 挂载防猝死锁血断路器，校准 Godot 4.6 LTS 状态机时钟...'
  }, 1200)

  scheduleBossTimeout(() => {
    worldBossAiSimStep.value = 5
    worldBossAiSimCurrentLog.value = '阶段 5/5: 生成首领攻坚方案证书，锁定实机运行时物理逻辑参数！'
    isSimulatingWorldBossAi.value = false
    if (message) message.success('首领 AI 状态机推演完成！')
  }, 1600)
}

const exportWorldBossAiCertificate = () => {
  const arch = currentWorldBossArchetype.value
  const certContent = `================================================================================
  《光之战士：时空裂隙》${bossTacticsList.length} 柱世界首领 AI 转相与狂暴绝境断路方案证书 (v2.2.304)
  生成时间: ${new Date().toISOString()}
  原型构架: ${arch.name} (${arch.phases})
  攻坚评级: ${calculatedRaidDifficultyTier.value}
================================================================================
【调控参数】
- 阶段转相血线: ${phaseTransitionHp.value}%
- 狂暴倒计时限: ${rageTimerLimitSec.value} 秒
- 绝境破防易伤: ${despairStaggerMultiplier.value.toFixed(1)}x
- 歼灭读条前摇: ${annihilationCastWindowMs.value} ms
- 转相穿透符印: ${invinciblePhasePiercingRune.value ? '已开启' : '关闭'}
- 防猝死断路器: ${rageWipeCircuitBreaker.value ? '已开启' : '关闭'}
- 999999 破限处决: ${damageCapExecutionGovernor.value ? '已开启' : '关闭'}

【实时解算能效】
- 首领狂暴有效秒伤: ${calculatedRageDps.value.toLocaleString()} DPS
- 阶段转相剩余窗口: ${calculatedPhaseWindowSec.value} 秒
- 破防绝境处决真伤: ${calculatedExecutionDmg.value.toLocaleString()} DMG
- 认证安全指纹: SHA256-${Math.random().toString(36).substring(2, 10).toUpperCase()}-${Date.now()}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `world_boss_ai_cert_v2.2.304_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error('Export certificate error:', e)
  }

  if (message) message.success('首领 AI 攻坚方案证书已导出并同步至剪贴板！')
}

const activeWorldBossCodeTab = ref<'fsm' | 'piercer' | 'breaker'>('fsm')

const gdWorldBossFsmCode = `## world_boss_ai_state_machine.gd
## Godot 4.6 LTS - 已收录世界首领多阶段转相 AI 状态机
extends RefCounted
class_name WorldBossAiStateMachine

enum PhaseState { PHASE_1_NORMAL, PHASE_2_TRANSITION, PHASE_3_BERSERK, PHASE_4_ENRAGE }

static func evaluate_next_phase(
	current_hp_pct: float,
	threshold_pct: float,
	elapsed_sec: float,
	rage_limit_sec: float
) -> PhaseState:
	if elapsed_sec >= rage_limit_sec:
		return PhaseState.PHASE_4_ENRAGE
	if current_hp_pct <= threshold_pct * 0.5:
		return PhaseState.PHASE_3_BERSERK
	if current_hp_pct <= threshold_pct:
		return PhaseState.PHASE_2_TRANSITION
	return PhaseState.PHASE_1_NORMAL
`

const gdPhasePiercerCode = `## phase_transition_invincible_piercer.gd
## Godot 4.6 LTS - 阶段转相绝对无敌膜穿透器
extends RefCounted
class_name PhaseTransitionInvinciblePiercer

static func resolve_piercing_damage(
	incoming_damage: int,
	boss_is_invincible: bool,
	piercing_rune_active: bool
) -> Dictionary:
	if not boss_is_invincible:
		return { "applied_damage": incoming_damage, "is_pierced": false }
		
	if piercing_rune_active:
		return { "applied_damage": incoming_damage, "is_pierced": true }
		
	return { "applied_damage": 0, "is_pierced": false }
`

const gdRageWipeBreakerCode = `## rage_wipe_circuit_breaker.gd
## Godot 4.6 LTS - 狂暴灭团绝境防猝死锁血断路器
extends RefCounted
class_name RageWipeCircuitBreaker

signal anti_wipe_triggered(remaining_hp: int, invulnerable_sec: float)

static func check_lethal_incoming(
	party_current_hp: int,
	incoming_damage: int,
	breaker_active: bool
) -> Dictionary:
	if incoming_damage >= party_current_hp and breaker_active:
		return {
			"survived": true,
			"hp_after_hit": 1,
			"invulnerable_duration": 3.0,
			"breaker_triggered": true
		}
	var next_hp: int = maxi(0, party_current_hp - incoming_damage)
	return {
		"survived": next_hp > 0,
		"hp_after_hit": next_hp,
		"invulnerable_duration": 0.0,
		"breaker_triggered": false
	}
`

const currentWorldBossCode = computed(() => {
  if (activeWorldBossCodeTab.value === 'fsm') return gdWorldBossFsmCode
  if (activeWorldBossCodeTab.value === 'piercer') return gdPhasePiercerCode
  return gdRageWipeBreakerCode
})

const copyWorldBossAiCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentWorldBossCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 首领 AI 源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  } else if (message) {
    message.error('复制失败，请手动选取复制')
  }
}

// ==========================================
// v2.2.329: 破晓极意破防与机制倒计时工坊逻辑
// ==========================================
const scrollToDawnStaggerStudio = () => {
  const el = document.getElementById('dawn-stagger-countdown-studio')
  if (el) {
    el.scrollIntoView({ behavior: bossScrollBehavior() })
  }
}

interface DawnStaggerArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  bonusMultiplier: string
  baseToleranceMs: number
}

const dawnStaggerArchetypes: DawnStaggerArchetype[] = [
  {
    id: 'omega_supreme',
    name: '太古兵器欧米茄',
    subtitle: '波动炮倒计时与微秒破防流',
    icon: '🤖',
    tag: '机神克星',
    desc: '针对欧米茄波动炮咏唱实施微秒级打断，撕裂其绝对屏障并在狂暴前施展十万伏特过载破防。',
    bonusMultiplier: '780%',
    baseToleranceMs: 45
  },
  {
    id: 'shinryu_tidal',
    name: '渊海霸主神龙',
    subtitle: '潮汐海啸潮涌与绝对护盾击穿流',
    icon: '🐉',
    tag: '真龙斩杀',
    desc: '预判潮汐大海啸蓄力倒计时，雷霆共鸣刺穿龙鳞抗性，触发 12 秒破晓极意全虚弱易伤。',
    bonusMultiplier: '820%',
    baseToleranceMs: 50
  },
  {
    id: 'neo_exdeath_void',
    name: '终焉虚空埃克斯德斯',
    subtitle: '阿尔法法则崩解与极意连携流',
    icon: '🌌',
    tag: '虚空湮灭',
    desc: '在终焉真空引力坍缩前夕，以时空法则解构虚空铠甲，实现全员无损规避与极限伤害破限爆发。',
    bonusMultiplier: '950%',
    baseToleranceMs: 30
  },
  {
    id: 'gilgamesh_rift',
    name: '跨维豪杰吉尔伽美什',
    subtitle: '源氏名刀破招与反击断罪流',
    icon: '⚔️',
    tag: '名刀破招',
    desc: '抓取八刀流招式后摇微秒空档，以四连斩破招断刃，反制源氏威压并强制进入大虚弱状态。',
    bonusMultiplier: '660%',
    baseToleranceMs: 65
  }
]

const selectedDawnArchetypeId = ref('omega_supreme')
const dawnStaggerVulnerabilityWindow = ref(8.5)
const dawnEnrageCountdownWarningSec = ref(45)
const dawnMultiHitArmorBreakRatio = ref(78)
const dawnPartyStaggerFocusBurstPct = ref(320)

const dawnBossCastBarInterruptible = ref(true)
const dawnPartyDeathImmunityRune = ref(true)
const dawnStaggerDamageMultiplierUncap = ref(true)

const selectDawnArchetype = (id: string) => {
  selectedDawnArchetypeId.value = id
  if (message) {
    const arch = dawnStaggerArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换首领攻坚战术原型：${arch.name}`)
  }
}

const dawnCalculatedMetrics = computed(() => {
  const arch = dawnStaggerArchetypes.find(a => a.id === selectedDawnArchetypeId.value) || dawnStaggerArchetypes[0]
  const baseMult = parseFloat(arch.bonusMultiplier)
  const uncapBonus = dawnStaggerDamageMultiplierUncap.value ? 1.35 : 1.0
  const finalMult = Math.round(baseMult * (dawnPartyStaggerFocusBurstPct.value / 100) * (dawnMultiHitArmorBreakRatio.value / 100) * uncapBonus)
  
  const survRate = Math.min(99.9, 88.0 + (dawnEnrageCountdownWarningSec.value / 120) * 10 + (dawnPartyDeathImmunityRune.value ? 1.9 : 0)).toFixed(1)
  const tolMs = Math.round(arch.baseToleranceMs * (dawnBossCastBarInterruptible.value ? 1.4 : 1.0))
  
  let rank = 'SSR·宗师攻坚先锋'
  if (finalMult >= 1200) rank = 'EX·终焉屠龙极意统帅'
  else if (finalMult >= 800) rank = 'SSS·破晓苍穹裁决者'

  return {
    burstMultiplier: `+${finalMult}%`,
    survivabilityIndex: `${survRate}%`,
    staggerToleranceMs: `${tolMs} ms`,
    raidCertification: rank
  }
})

const isSimulatingDawnStagger = ref(false)
const currentDawnSimStage = ref(0)
const dawnSimulationStages = [
  '首领机制雷达扫描与杀招时序对齐...',
  '团队四相破盾弱点积蓄灌注...',
  '破晓极意击穿与绝对虚弱触发...',
  '伤害解限十段奥义极限斩杀...',
  '攻坚战绩防伪公钥计算与证书生成...'
]

const runDawnStaggerSimulation = () => {
  if (isSimulatingDawnStagger.value) return
  isSimulatingDawnStagger.value = true
  currentDawnSimStage.value = 0

  const interval = setInterval(() => {
    if (currentDawnSimStage.value < dawnSimulationStages.length - 1) {
      currentDawnSimStage.value++
    } else {
      clearInterval(interval)
      bossDawnInterval = null
      isSimulatingDawnStagger.value = false
      if (message) {
        message.success(`【破晓极意沙盘】推演成功！首领狂暴成功化解，斩杀倍率：${dawnCalculatedMetrics.value.burstMultiplier}`)
      }
    }
  }, 400)
  bossDawnInterval = interval
}

const exportDawnStaggerCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》首领攻坚全鉴与破晓破防认证证书 ===
证书编号: DAWN-RAID-${hash.substring(0, 12).toUpperCase()}
首领原型: ${selectedDawnArchetypeId.value}
破防虚弱窗口: ${dawnStaggerVulnerabilityWindow.value.toFixed(1)} 秒
狂暴倒计时阈值: ${dawnEnrageCountdownWarningSec.value} 秒
破甲穿透率: ${dawnMultiHitArmorBreakRatio.value}%
全队聚能增幅: ${dawnPartyStaggerFocusBurstPct.value}%
真伤增幅: ${dawnCalculatedMetrics.value.burstMultiplier}
狂暴生还稳态率: ${dawnCalculatedMetrics.value.survivabilityIndex}
攻坚统帅评级: ${dawnCalculatedMetrics.value.raidCertification}
安全校验哈希: SHA-256:${hash}
验证状态: 官方攻坚沙盘校验认证通过 (Godot 4.6 LTS Verified)
===================================================`
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(cert).then(() => {
      if (message && !bossViewUnmounted) message.success('已导出首领攻坚方案防伪证书到剪贴板！')
    }).catch(() => {
      if (message && !bossViewUnmounted) message.error('复制失败，请手动选取复制')
    })
  } else if (message) {
    message.error('复制失败，请手动选取复制')
  }
}

const activeDawnScriptTab = ref<'stagger_gauge' | 'countdown_timer' | 'burst_coordinator'>('stagger_gauge')

const dawnScriptCodes = {
  stagger_gauge: `class_name BossStaggerGaugeController
extends Node

## 罪终幻想之太阳的毁灭 - 首领韧性槽击穿与极意虚弱控制器
## 文件路径: res://scripts/combat/boss/boss_stagger_gauge_controller.gd
## 引擎版本: Godot Engine 4.6 LTS

signal stagger_break_triggered(multiplier: float, duration_sec: float)
signal stagger_gauge_updated(current_gauge: float, max_gauge: float)

@export var max_stagger_gauge: float = 10000.0
@export var current_stagger_gauge: float = 0.0
@export var base_stagger_duration: float = 8.5

func apply_posture_damage(raw_break_damage: float, armor_pen_ratio: float) -> void:
    var effective_break: float = raw_break_damage * (1.0 + armor_pen_ratio)
    current_stagger_gauge += effective_break
    stagger_gauge_updated.emit(current_stagger_gauge, max_stagger_gauge)
    
    if current_stagger_gauge >= max_stagger_gauge:
        trigger_dawn_stagger()

func trigger_dawn_stagger() -> void:
    current_stagger_gauge = 0.0
    stagger_break_triggered.emit(7.8, base_stagger_duration)
`,

  countdown_timer: `class_name BossMechanicsCountdownTimer
extends RefCounted

## 罪终幻想之太阳的毁灭 - 首领狂暴倒计时与微秒打断总线
## 文件路径: res://scripts/combat/boss/boss_mechanics_countdown_timer.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_cast_interruption(cast_remaining_ms: float, player_stagger_hit: bool, interrupt_allowed: bool) -> Dictionary:
    if interrupt_allowed and player_stagger_hit and cast_remaining_ms > 0:
        return {
            "interrupted": true,
            "boss_stunned_sec": 4.0,
            "enrage_halted": true
        }
    return {
        "interrupted": false,
        "boss_stunned_sec": 0.0,
        "enrage_halted": false
    }
`,

  burst_coordinator: `class_name PartyRaidBurstCoordinator
extends RefCounted

## 罪终幻想之太阳的毁灭 - 团队集火爆发与伤害破限裁决器
## 文件路径: res://scripts/combat/boss/party_raid_burst_coordinator.gd
## 引擎版本: Godot Engine 4.6 LTS

static func calculate_stagger_burst(base_dps: float, burst_pct: float, uncap_active: bool) -> Dictionary:
    var multiplier: float = (burst_pct / 100.0) * (1.35 if uncap_active else 1.0)
    var final_burst_damage: float = base_dps * multiplier
    return {
        "applied_multiplier": multiplier,
        "final_burst_damage": final_burst_damage,
        "is_uncapped": uncap_active
    }
`
}

const currentDawnScriptCode = computed(() => {
  return dawnScriptCodes[activeDawnScriptTab.value] || dawnScriptCodes.stagger_gauge
})

const copyDawnScript = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentDawnScriptCode.value || '').then(() => {
      if (message && !bossViewUnmounted) message.success('已复制 Godot 4.6 LTS 首领攻坚源码到剪贴板！')
    }).catch(() => {
      if (message && !bossViewUnmounted) message.error('复制失败，请手动选取复制')
    })
  } else if (message) {
    message.error('复制失败，请手动选取复制')
  }
}

const scrollToDrainReaperStudio = () => {
  const el = document.getElementById('drain-reaper-studio')
  if (el) el.scrollIntoView({ behavior: bossScrollBehavior(), block: 'start' })
}

const vol18Ac05Phases = ref(6)
const vol18Ac05BossHp = ref(500)
const vol18Ac05PanelOpen = ref(false)
const vol18Ac05Active = ref(0)
const vol18Ac05Order = ref([
  { id: 'Team A', wiped: false },
  { id: 'Team B', wiped: false },
  { id: 'Team C', wiped: false }
])
const vol18Ac05Note = ref('默认 total_phases = 6（>5），三队编制已开启。Boss 当前阶段剩余 HP 默认 500，仅作台上初值。')
const setVol18Ac05Phases = (p: number) => {
  vol18Ac05Phases.value = p
  vol18Ac05PanelOpen.value = false
  if (p <= 5) {
    vol18Ac05Note.value = 'total_phases = ' + p + '（≤5）：单队 4/5 人；队伍全灭直接判定 DEFEAT。不开启 3 队 15 人编制。'
  } else {
    vol18Ac05Note.value = 'total_phases = ' + p + '（>5）：enable_multi_party_relay = true，开启 3 队 15 人（Team A/B/C）。'
  }
}
const resetVol18Ac05 = () => {
  vol18Ac05Order.value = [
    { id: 'Team A', wiped: false },
    { id: 'Team B', wiped: false },
    { id: 'Team C', wiped: false }
  ]
  vol18Ac05Active.value = 0
  vol18Ac05PanelOpen.value = false
  vol18Ac05BossHp.value = 500
  vol18Ac05Note.value = '已复位出战顺序 Team A→B→C，Boss 当前阶段剩余 HP = 500。'
}
const vol18Ac05ClearPhase = () => {
  if (vol18Ac05Phases.value <= 5) {
    vol18Ac05Note.value = 'total_phases ≤ 5：不弹出三队战区整顿面板。'
    return
  }
  vol18Ac05PanelOpen.value = true
  vol18Ac05Note.value = '阶段击破：弹出【战区整顿面板】，允许调换 Team A/B/C 出战顺序；支持无损换队与背包补给。Boss 下一阶段新血条规则见 MPB-AC-04。'
}
const vol18Ac05WipeTeam = () => {
  if (vol18Ac05Phases.value <= 5) {
    vol18Ac05Note.value = 'total_phases ≤ 5：队伍全灭直接判定 DEFEAT。'
    return
  }
  const order = vol18Ac05Order.value
  const cur = order[vol18Ac05Active.value]
  if (!cur || cur.wiped) {
    vol18Ac05Note.value = '当前没有可团灭的出战小队。'
    return
  }
  cur.wiped = true
  const remain = Math.max(1, Math.floor(Number(vol18Ac05BossHp.value) || 0))
  vol18Ac05BossHp.value = remain
  const next = order.findIndex((t, i) => i > vol18Ac05Active.value && !t.wiped)
  const nextAny = order.findIndex((t) => !t.wiped)
  if (next >= 0) {
    vol18Ac05Active.value = next
    vol18Ac05Note.value = cur.id + ' 团灭 → 下一顺位存活小队 ' + order[next].id + ' 无缝滑入接替；Boss 当前阶段剩余 HP 保留为 ' + remain + '。'
    return
  }
  if (nextAny >= 0) {
    vol18Ac05Active.value = nextAny
    vol18Ac05Note.value = cur.id + ' 团灭 → 按出战顺序切入存活小队 ' + order[nextAny].id + '；Boss 当前阶段剩余 HP 保留为 ' + remain + '。'
    return
  }
  vol18Ac05Note.value = '三支小队全部团灭（15 人全灭）→ 判定 DEFEAT。Boss 当前阶段剩余 HP 仍为 ' + remain + '（战斗已结束）。'
}
const vol18Ac05Move = (idx: number, dir: number) => {
  const arr = [...vol18Ac05Order.value]
  const j = idx + dir
  if (j < 0 || j >= arr.length) return
  const activeId = arr[vol18Ac05Active.value]?.id
  const tmp = arr[idx]
  arr[idx] = arr[j]
  arr[j] = tmp
  vol18Ac05Order.value = arr
  if (activeId) {
    const ni = arr.findIndex((t) => t.id === activeId)
    if (ni >= 0) vol18Ac05Active.value = ni
  }
  vol18Ac05Note.value = '战区整顿：出战顺序已调整为 ' + arr.map((t) => t.id).join(' → ') + '。'
}

const vol18PhaseRelayRows = [
  {
    cat: '常规双形态首领',
    reps: 'gilgamesh（吉尔伽美什）、melusine（梅尔姬奴）',
    phases: '2',
    party: '单队 4/5 人',
    lock: 'P1 HP 归零锁 1 触发变身台词',
    relay: '队伍全灭直接判定 DEFEAT'
  },
  {
    cat: '三至四形态首领',
    reps: 'twintania（双塔尼亚）、apocalypse（启示录）',
    phases: '3 ~ 4',
    party: '单队 4/5 人',
    lock: '每阶段独立血条与 AI 状态机重置',
    relay: '队伍全灭直接判定 DEFEAT'
  },
  {
    cat: '隐藏六形态首领',
    reps: '虚空深渊隐藏首领群（如欧米茄改 / 神龙改）',
    phases: '6',
    party: '3 队 15 人 (Team A/B/C)',
    lock: '阶段通关弹出【战区整顿面板】，支持无损换队与背包补给',
    relay: '当前小队全灭时，下一顺位存活小队无缝滑入接替当前阶段剩余 HP'
  },
  {
    cat: '最终七形态首领',
    reps: 'exdeath / neo_exdeath（艾克斯德斯七形态连战）',
    phases: '7',
    party: '3 队 15 人 (Team A/B/C)',
    lock: 'P1~P7 连续切换不退出战斗场景；跨阶段清除负面 Debuff 并保留场地环境',
    relay: '三支小队全部团灭（15 人全灭）方判定 DEFEAT'
  }
]

const vol18LockDmg = ref(9999)
const vol18LockRemain = ref(500)
const vol18LockNote = ref('')
const resolveVol18LockHp = () => {
  const dmg = Math.max(1, Math.floor(Number(vol18LockDmg.value) || 0))
  const remain = Math.max(1, Math.floor(Number(vol18LockRemain.value) || 0))
  vol18LockDmg.value = dmg
  vol18LockRemain.value = remain
  if (dmg <= remain) {
    vol18LockNote.value = '伤害 ' + dmg + ' ≤ 剩余 HP ' + remain + '：当前阶段 HP 降至 ' + (remain - dmg) + '，未触发阶段切换；无溢出拦截，下一阶段不初始化。'
    return
  }
  const overflow = dmg - remain
  vol18LockNote.value = '单次攻击造成 ' + dmg + ' 伤害，当前阶段剩余 HP 为 ' + remain + '。\n当前阶段 HP 归零并立即拦截剩余 ' + overflow + ' 伤害。\n下一阶段新血条必须以 100% 满血初始化。（MPB-AC-04）'
}

const vol18OtherStorySkills = [
  {
    code: 'CLONE',
    title: '【克隆 (Clone / 拟态窃取)】',
    role: '战术复制与破局奇策。',
    mech: '选定敌方或友方单一目标，解析并窃取其拥有的 1 项技能，置换入当前快捷槽。若目标无技能或技能不可克隆，提示“克隆失败”。',
    boss: '',
    lv1: '可复制普通/中阶技能，复制后限在当前场内使用 1 回合。',
    lv2: '使用期限提升至 2 回合，允许自主在目标技能列表中选择 1 个技能，技能消耗降低 20%。',
    lv3: '使用期限提升至 3 回合，有 50% 概率直接克隆目标的终极绝技/高阶大招，且当前战斗中允许多次施放。'
  },
  {
    code: 'PREDICTION',
    title: '【预判 (Prediction / 心眼感知)】',
    role: '预知危险，精准规避与弱点打击。',
    mech: '读取并高亮显示目标下一回合的行动类型（攻击、蓄力、单体技能、AOE大招）及目标对象。',
    boss: '开放对 Boss 使用；采用冷却限制防止无脑预判。',
    lv1: '战斗第 5 回合起方可启用，窥探单个指定敌方目标下回合动作（冷却 4 回合）。',
    lv2: '战斗第 4 回合起可用，可窥探敌方全体下回合动作（冷却 3 回合）。',
    lv3: '战斗第 3 回合起即可使用，窥探全体动作；且预判成功后，我方全员对被预判目标的技能伤害/暴击率提升 25%（持续 1 回合）。'
  },
  {
    code: 'RELOAD',
    title: '【重载 (Reload / 战场回溯)】',
    role: '特定解谜/恶劣环境战场的重置保底。',
    mech: '仅在特殊机关场景、具备灾厄级场地的战斗中生效。敌我双方均可能触发；将战局重置为该形态初始状态。',
    boss: '',
    lv1: '重置当前形态战斗至第 1 回合初始状态（敌我生命重置，每场战斗限用 1 次）。',
    lv2: '重载后，保留我方全员已积攒的战意/怒气值，敌方状态完全重置。',
    lv3: '玩家可自主二选一：“完全重置战局”或“仅清除场上所有不可驱散的灾厄环境与我方全体负面状态”（无需重打）。'
  },
  {
    code: 'TACTICAL_SWITCH',
    title: '【阵线交接 (Tactical Switch)】（拓展推荐技能 1）',
    role: '车轮战队内急救与人选替换。',
    mech: '在当前形态未结束时，由施法者消耗本回合行动，将当前场上濒危或空蓝的 1 名队员，与待命小队中的 1 名健康角色对调进场。',
    boss: '',
    lv1: '每场战斗限用 1 次，换入的角色本回合处于防御待机状态。',
    lv2: '每场战斗可用 2 次，换入的角色入场立即获得 15% 护盾。',
    lv3: '换入的角色入场直接获得行动回合，并净化换出角色的异常状态。'
  },
  {
    code: 'SOUL_RESONANCE',
    title: '【战意共鸣 (Soul Resonance)】（拓展推荐技能 2）',
    role: '团灭接力与亡者护佑。',
    mech: '被动/主动触发。当前队伍有成员阵亡或队伍团灭撤退时，将余下的战力转化为光环赠予接力队伍。',
    boss: '',
    lv1: '队伍全灭接力时，新进场队伍全员攻击力提升 15%（持续 3 回合）。',
    lv2: '接力时新队伍继承上一队阵亡时 50% 的未消耗怒气值，全员全属性提升 20%（持续 3 回合）。',
    lv3: '接力队伍进场获得 1 回合【绝对免伤/无敌】壁障，吹响反击号角。'
  }
]

const drainSkillLevel = ref<1 | 2 | 3>(3)
const drainTargetType = ref<'boss' | 'normal'>('boss')
const drainInitialValue = ref(50000)
const drainCastCount = ref(5)
const statusDrainLevel = ref<0 | 1 | 2 | 3>(0)
const statusDrainLines = computed(() => {
  const lv = statusDrainLevel.value
  if (lv === 0) return ['未取得', '下级预览：Lv.1（未取得）', '累计升级消耗：0 SPP']
  if (lv === 1) return ['当前 Lv.1 正式比例：普通 25% / 首领 5%', '下级预览：Lv.2（未取得）', '累计升级消耗：10 SPP']
  if (lv === 2) return ['当前 Lv.2 正式比例：普通 35% / 首领 8%', '下级预览：Lv.3（未取得）', '累计升级消耗：10 + 45 = 55 SPP']
  return ['当前 Lv.3 满级正式效果：普通 50% / 首领 12%', '仅当指定削减属性为 HP 时，额外施加 20% 破甲，持续目标自身 2 次有效行动', '累计升级消耗：55 + 105 = 160 SPP', '满级：不显示 Lv.4 预览']
})
const vol18SppCurve = [
  { stage: 'Lv.0 → Lv.1', cost: '10', total: '10', feel: '解锁基础机制，可以登场使用' },
  { stage: 'Lv.1 → Lv.2', cost: '45', total: '55', feel: '消除苛刻限制，灵活性与数值明显增强' },
  { stage: 'Lv.2 → Lv.3', cost: '105', total: '160', feel: '机制质变，成为攻克 170+ Boss 的核心王牌' },
]

const vol19SppMatrix = [
  { route: '【是】和平和解', spp: '+40', ap: '+80', exp: '12,000', gold: '5,000 G', tilt: '剧情神技导向：规避自爆，巨额 SPP' },
  { route: '【否】死战歼灭', spp: '+20', ap: '+160', exp: '30,000', gold: '15,000 G', tilt: '职业战力导向：高风险超巨额 AP' },
  { route: '【第三解】战术封印', spp: '+30', ap: '+120', exp: '20,000', gold: '8,000 G', tilt: '智取均衡：SPP 与 AP 兼得' },
]

const vol19StoryChoices = [
  {
    id: '【是】缔结契约',
    meaning: '认可守望使命，柔和平息暴怒',
    battle: '立即解除 5 倍暴走与全部分身/召唤物；和解胜利；全员【幽冥祝福】战后恢复 50% HP/MP',
    loot: '免除自爆；掉落【死生引渡灵石】；退回友善 NPC，开启高阶法术兑换',
  },
  {
    id: '【否】彻底斩灭',
    meaning: '否定其理念，纯粹武力决胜',
    battle: '暴走不解除，保持 5 倍狂暴；弱点加价由 2.5x 提升至 4.0x；需继续清零剩余 HP',
    loot: '必定自爆；掉落【死神绝望之镰】或【骸骨统帅战铠】；角色灰飞烟灭',
  },
  {
    id: '【第三解】破阵封印',
    meaning: '冷静封印力量源泉',
    battle: '全部分身石化为掩体/炸弹，对主分身造成最大 HP 15% 真实反噬；强化倍率由 5 倍削为 2 倍',
    loot: '弱化自爆（伤害削减 60%）；解锁【魂影分身】秘典；化为沉默守护魂灯',
  },
]

const vol19ShopMagic = [
  { cat: '黑魔法·火系', spells: 'fire, fira, firaga（火炎 / 中火 / 大火）', intent: '单体高伤或全屏灼烧，压制轻甲与弱火角色' },
  { cat: '黑魔法·冰水系', spells: 'blizzard, blizzara, blizzaga（冰冻 / 中冰 / 暴风雪）', intent: '单体穿透与降速，施加迟缓 Debuff' },
  { cat: '黑魔法·雷电系', spells: 'thunder, thundara, thundaga（雷电 / 中雷 / 狂雷）', intent: '破除重装金属铠甲，打击机械或水生特性' },
  { cat: '白魔法·神圣/恢复', spells: 'cure, cura, curaga（治愈 / 强疗）', intent: '对我方为治疗；对自身在幽暗/亡灵形态触发特殊机制，或为非亡灵召唤物加血' },
  { cat: '增益与防御白魔法', spells: 'protect, shell, haste', intent: '为本体或既往 Boss 亡魂施加 50% 物防/魔抗增益，或提升 ATB 流速' },
  { cat: '妨碍与状态黑魔法', spells: 'poison, blind, silence', intent: '封锁法系施法，使近战命中率骤降' },
]

const skrForms = [
  { n: 0, name: '默认形态', buff: '各属性绝对平均分布', boost: '基准 100%', weak: '无加价（平衡）', mult: '1.0x' },
  { n: 1, name: '火形态', buff: '火防、火伤、单体近战物理攻击', boost: '+40% 攻 / 80% 火抗', weak: '水属性 (Water)', mult: '2.5x' },
  { n: 2, name: '水形态', buff: '水防、魔防、每回合再生愈合', boost: '+35% 魔防 / 80% 水抗', weak: '雷/风属性 (Thunder)', mult: '2.5x' },
  { n: 3, name: '风雷形态', buff: '速度、ATB流速、多段连击率', boost: '+60% 速度 / 80% 风雷抗', weak: '地属性 (Earth)', mult: '2.5x' },
  { n: 4, name: '大地形态', buff: '物防、坚韧度、护甲反震', boost: '+80% 物防 / 80% 地抗', weak: '火属性 (Fire)', mult: '2.5x' },
  { n: 5, name: '幽暗形态', buff: '暗吸、吸血特技、暴击率与诅咒', boost: '暗吸收 / +50% 暴击', weak: '圣属性 (Holy) / 治愈', mult: '3.0x' },
]
const skrForm = ref(0)
const skrCurrent = computed(() => skrForms.find(f => f.n === skrForm.value) ?? skrForms[0])
function skrRandomForm() {
  let n = skrForm.value
  while (n === skrForm.value) n = Math.floor(Math.random() * 6)
  skrForm.value = n
}
const skrHpPct = ref(100)
const skrSizes = [
  { size: 'small', who: '游荡小骷髅 / 骷髅影卫', total: 10, clones: 9 },
  { size: 'medium', who: '标准战灵骷髅 / 敏捷死神', total: 6, clones: 5 },
  { size: 'large', who: '高阶骸骨统帅 / 巨镰死神', total: 4, clones: 3 },
  { size: 'giant', who: '巨大化死神（融合姿态）', total: 3, clones: 2 },
  { size: 'boss', who: '终极史诗形态（主线关底）', total: 2, clones: 1 },
]
const skrSize = ref('medium')
const skrCurrentSize = computed(() => skrSizes.find(b => b.size === skrSize.value) ?? skrSizes[1])
const skrCloneMsg = ref('')
const skrTrueKey = ref(-1)
const skrKeyPicked = ref(-1)
function skrShuffleKeys() {
  skrTrueKey.value = Math.floor(Math.random() * 5)
  skrKeyPicked.value = -1
}
const drainAttrOptions = ['HP', 'MP', '攻击', '防御', '魔力', '精神', '速度']
const drainAttr = ref('HP')
const drainArmorActive = ref(false)
const drainArmorActs = ref(0)
const drainArmorMsg = ref('')
function drainArmorReset() {
  drainArmorActive.value = false; drainArmorActs.value = 0; drainArmorMsg.value = ''
}
function drainCastArmor() {
  if (drainSkillLevel.value === 3 && drainAttr.value === 'HP') {
    drainArmorActive.value = true
    drainArmorActs.value = 0
    drainArmorMsg.value = 'Lv.3 指定 HP：额外施加 20% 破甲，持续目标自身 2 次有效行动'
  } else {
    drainArmorActive.value = false
    drainArmorActs.value = 0
    drainArmorMsg.value = 'Lv.' + drainSkillLevel.value + ' 指定 ' + drainAttr.value + '：不挂载破甲'
  }
}
function drainTargetAct(effective: boolean) {
  if (!drainArmorActive.value) return
  if (!effective) { drainArmorMsg.value = '眩晕/麻痹跳过回合：不计为有效行动，破甲继续'; return }
  drainArmorActs.value += 1
  if (drainArmorActs.value >= 2) {
    drainArmorActive.value = false
    drainArmorMsg.value = '目标完成第 2 次有效行动：破甲立即移除'
  } else {
    drainArmorMsg.value = '目标完成第 1 次有效行动：破甲继续'
  }
}

const drainSppCost = computed(() => {
  if (drainSkillLevel.value === 1) return 10
  if (drainSkillLevel.value === 2) return 55
  return 160
})

const drainRate = computed(() => {
  const table = {
    1: { normal: 0.25, boss: 0.05 },
    2: { normal: 0.35, boss: 0.08 },
    3: { normal: 0.50, boss: 0.12 }
  }
  return table[drainSkillLevel.value][drainTargetType.value]
})

const drainSequence = computed(() => {
  const seq: number[] = []
  let cur = drainInitialValue.value
  const r = drainRate.value
  for (let i = 0; i < drainCastCount.value; i++) {
    cur = Math.max(1, Math.floor(cur * (1 - r)))
    seq.push(cur)
  }
  return seq
})

const reaperHeroMaxHp = ref(4500)
const reaperBossMatk = ref(1200)
const reaperChoice = ref<'reconcile' | 'fight' | 'seal'>('fight')
const reaperHasShield = ref(true)

const reaperChoiceOptions = [
  { key: 'reconcile' as const, label: '1.和解(免爆)', spp: 40, ap: 80, exp: 12000, gold: 5000 },
  { key: 'fight' as const, label: '2.死战(全爆)', spp: 20, ap: 160, exp: 30000, gold: 15000 },
  { key: 'seal' as const, label: '3.封印(半爆)', spp: 30, ap: 120, exp: 20000, gold: 8000 }
]

const wipeParty = ref([{ hp: 4500, shield: true }, { hp: 4500, shield: true }, { hp: 4500, shield: true }, { hp: 4500, shield: true }])
const wipeLog = ref<string[]>([])
const wipeDrops = [
  { key: 'reconcile', label: '选项 1【是】', drop: '剧情钥匙【死生引渡灵石】', npc: '在本地图退回友善 NPC 状态，开启高阶法术兑换' },
  { key: 'fight', label: '选项 2【否】', drop: '顶级战利品【死神绝望之镰】或【骸骨统帅战铠】', npc: '角色彻底灰飞烟灭' },
  { key: 'seal', label: '选项 3【第三解】', drop: '解锁专属召唤物/剧情技能秘典【魂影分身】', npc: '角色化为沉默的守护魂灯' },
]
function wipeReset() {
  wipeParty.value.forEach(m => { m.hp = reaperHeroMaxHp.value })
  wipeLog.value = []
}
function wipeMemberDamage(shield: boolean) {
  if (reaperChoice.value === 'reconcile') return 0
  let dmg = Math.floor(0.40 * reaperHeroMaxHp.value) + Math.floor(1.20 * reaperBossMatk.value)
  if (shield) dmg = Math.floor(dmg * 0.60)
  if (reaperChoice.value === 'seal') dmg = Math.floor(dmg * 0.50)
  return dmg
}
function wipeResolve() {
  const out: string[] = []
  if (reaperChoice.value === 'reconcile') {
    out.push('选项 1 和解：和平化解，魂火熄灭，不触发自爆')
    wipeParty.value.forEach((m, i) => {
      const before = m.hp
      m.hp = Math.min(reaperHeroMaxHp.value, m.hp + Math.floor(0.5 * reaperHeroMaxHp.value))
      out.push('队员 ' + (i + 1) + '：幽冥祝福，战后恢复 50% HP/MP，' + before.toLocaleString() + ' → ' + m.hp.toLocaleString())
    })
    wipeLog.value = out
    return
  }
  out.push('触发亡语绝杀：临界殉爆（' + (reaperChoice.value === 'fight' ? '选项 2 死战，必定自爆' : '选项 3 封印，弱化自爆，跟随 §15.1 伤害减半') + '）')
  wipeParty.value.forEach((m, i) => {
    if (m.hp <= 0) {
      out.push('队员 ' + (i + 1) + '：已倒地/死亡，不受二次伤害')
      return
    }
    const dmg = wipeMemberDamage(m.shield)
    const before = m.hp
    m.hp = Math.max(0, m.hp - dmg)
    out.push('队员 ' + (i + 1) + '：存活，承受殉爆 ' + dmg.toLocaleString() + (m.shield ? '（protect/shell ×0.60）' : '') + '，HP ' + before.toLocaleString() + ' → ' + m.hp.toLocaleString() + (m.hp <= 0 ? '，阵亡' : ''))
  })
  const alive = wipeParty.value.filter(m => m.hp > 0).length
  if (alive === 0) {
    out.push('我方全员此刻全部阵亡：party_wiped_out → 同归于尽，战斗判定战败 Game Over')
  } else {
    out.push('仍有 ' + alive + ' 名队员存活：survived_explosion → 险胜，进入胜利结算与战利品发放')
  }
  wipeLog.value = out
}
const currentReaperChoice = computed(() => {
  return reaperChoiceOptions.find(o => o.key === reaperChoice.value) || reaperChoiceOptions[1]
})

const reaperExplosionDamage = computed(() => {
  if (reaperChoice.value === 'reconcile') return 0
  let dmg = Math.floor(0.40 * reaperHeroMaxHp.value) + Math.floor(1.20 * reaperBossMatk.value)
  if (reaperHasShield.value) {
    dmg = Math.floor(dmg * 0.60)
  }
  if (reaperChoice.value === 'seal') {
    dmg = Math.floor(dmg * 0.50)
  }
  return dmg
})

// VOL.03 §7-§10 全域首领参数总表、天平断头台与吉尔伽美什源氏四件套偷盗工坊 (v2.2.371)
const scrollToVol03BossContractStudio = () => {
  document.getElementById('vol03-boss-contract-studio')?.scrollIntoView({ behavior: bossScrollBehavior(), block: 'start' })
}

const vol03StudioTab = ref<'sheet' | 'mechanics'>('sheet')

const vol03BossSheet = [
  { tier: 'T1', id: 'wing-raptor', name: '翼手龙 (Wing Raptor)', location: '风之神殿 顶部祭坛', hp: '250', phases: '2', weakness: '弱雷 / 闭翼100%反击 (BOS-AC-01)', loot: '不死鸟之尾、风之水晶残片' },
  { tier: 'T1', id: 'siren', name: '塞壬 (Siren)', location: '船之坟场 沉船甲板', hp: '900', phases: '2', weakness: '生体弱火 / 亡灵弱圣与回复药', loot: '青铜盾、静默之杖' },
  { tier: 'T1', id: 'magissa-forza', name: '玛吉莎 & 弗鲁扎', location: '北之山 悬崖古道', hp: '650 + 850', phases: '2', weakness: '弱沉默、弱睡眠', loot: '战斧、皮铠' },
  { tier: 'T1', id: 'liquid-flame', name: '液态火焰 (Liquid Flame)', location: '卡尔纳克火力船 动力核心', hp: '3,000', phases: '3', weakness: '弱冰 / 吸火 (BOS-AC-02)', loot: '炎之水晶残片、炎之戒' },
  { tier: 'T2', id: 'archaeoavis', name: '古代始祖龙 (Archaeoavis)', location: '朗卡浮空遗迹 核心中枢', hp: '6,400 + 2,500', phases: '5', weakness: '四形态轮换 + 亡灵第5形态 (BOS-AC-03)', loot: '飞空艇部件、金发饰' },
  { tier: 'T2', id: 'amazon-leviathan-drake', name: '远古翠绿羽蛇神', location: '亚马逊丛林 雨林古树冠', hp: '28,000', phases: '2', weakness: '弱冰、弱风', loot: '翠羽长弓、蛇神鳞甲、24,000G' },
  { tier: 'T2~T4', id: 'gilgamesh', name: '吉尔伽美什', location: '大桥 / 舰队 / 要塞 / 次元之隙', hp: '2,000 ~ 55,000', phases: `${vol03GilgameshBattles.length} (${vol03GilgameshBattles.length}战)`, weakness: `无元素弱点 / ${vol03GenjiSetItems.length}战可偷源氏套`, loot: '源氏盾/铠/兜/护手、伪石中剑' },
  { tier: 'T3', id: 'bounty-a-king-chimera', name: '强化奇美拉', location: '混沌神殿 南侧中央通道', hp: '18,500', phases: '2', weakness: '弱水、弱冰', loot: '耐火斗篷、护盾指环、35,000G' },
  { tier: 'T3', id: 'exdeath', name: '艾克斯德斯 (Exdeath)', location: '艾克斯德斯要塞 虚空王座', hp: '32,768', phases: '3', weakness: '弱圣 (神圣属性)', loot: '次元之隙传送门开启' },
  { tier: 'T3', id: 'abyssal-kraken-cthulhu', name: '深渊海怪·克拉肯', location: '陨星之礁 水下大殿 (远期)', hp: '52,000', phases: '3', weakness: '极弱雷、弱冰 (BOS-C03)', loot: '海皇三叉戟、克拉肯墨囊、42,000G' },
  { tier: 'T3', id: 'cross-world-skeleton-king', name: '冥界骨王·奥尔克斯', location: '古代圣墓 B3F 唤魂祭坛', hp: '68,000', phases: '3', weakness: '极弱圣与圣水 / 吸暗', loot: '亡者法冠、冥府唤魂石、50,000G' },
  { tier: 'T4', id: 'bounty-s-death-eye', name: '死神之眼 (Death Eye)', location: '混沌神殿 深处暗廊 (NG+)', hp: '42,000', phases: '2', weakness: '弱圣与圣水 (不死系)', loot: '钻石胸甲、盗贼小手、100,000G' },
  { tier: 'T4', id: 'shinryu', name: '神龙 (Shinryu)', location: '次元之隙 宝箱怪陷阱', hp: '55,500', phases: '1', weakness: '弱龙特攻 / 开局大海啸 (BOS-AC-05)', loot: '龙之纹章、诸神之黄昏' },
  { tier: 'T4', id: 'omega', name: '欧米茄 (Omega)', location: '次元之隙 机械瀑布洞窟', hp: '55,537', phases: '1', weakness: '弱雷 / 吸收其余全元素', loot: '欧米茄勋章' },
  { tier: 'T4', id: 'cross-world-reaper-judge', name: '深渊死神判官', location: '虚无裂隙 灵魂审判之秤', hp: '135,000', phases: '3', weakness: '弱物理贯穿、弱时空逆流', loot: '死神大镰、裁决圣袍、80,000G' },
  { tier: 'T4', id: 'neo-exdeath', name: '新·艾克斯德斯', location: '次元之隙 终焉虚无核心', hp: '220,000 (4部位)', phases: '2', weakness: '4部位弱点各异', loot: '通关殿堂、二周目真·深渊解锁' }
]

const guillotineMembers = ref([
  { id: 1, dhp: 35, dmp: 10 },
  { id: 2, dhp: 20, dmp: 5 },
  { id: 3, dhp: 15, dmp: 25 },
  { id: 4, dhp: 5, dmp: 0 }
])
const guillotineScores = computed(() => guillotineMembers.value.map(m => '出战位 ' + m.id + ' max=' + Math.max(m.dhp, m.dmp) + '%').join(' · '))
const guillotinePickMsg = computed(() => {
  if (bosTurn.value % 5 !== 0) return '非每满 5 回合：不进行天平裁决，不指定目标'
  const scores = guillotineMembers.value.map(m => ({ id: m.id, score: Math.max(m.dhp, m.dmp) }))
  const top = Math.max(...scores.map(s => s.score))
  if (top <= 30) return 'max(ΔHP, ΔMP) ≤ 30%：不施放【灵魂断头台】'
  const winners = scores.filter(s => s.score === top).map(s => '出战位 ' + s.id)
  return '立即对差值最大者施放【灵魂断头台】：' + winners.join('、') + '（个人 max=' + top + '%）'
})
const simDeltaHpPct = ref(35)
const simDeltaMpPct = ref(20)

// VOL.03 §8.1 / §8.2 / BOS-AC-06 demos (portal only)
const bosTurn = ref(5)
const bosCounterDepth = ref(0)
const bosCounterLog = ref<string[]>(['主动行动：counter_depth = 0'])
const bosTriggerCounter = () => {
  if (bosCounterDepth.value >= 3) {
    bosCounterLog.value = [...bosCounterLog.value, 'counter_depth >= 3：跳过后续反击判定，COUNTER_STACK_CAP_REACHED']
    return
  }
  bosCounterDepth.value += 1
  bosCounterLog.value = [...bosCounterLog.value, '反击触发：counter_depth += 1 → ' + bosCounterDepth.value + (bosCounterDepth.value >= 3 ? '（已达 3，后续反击将跳过）' : '')]
}
const bosGenjiBattles = ['第 1 战', '第 3 战', '第 5 战', '第 6 战']
const bosStolen = ref<Record<string, boolean>>({})
const bosStealMsg = ref<Record<string, string>>({})
const bosSteal = (battle: string) => {
  const enc = vol03GilgameshBattles.find(e => e.battle === battle)
  if (bosStolen.value[battle]) {
    bosStealMsg.value = { ...bosStealMsg.value, [battle]: '每场限偷 1 次：本场已偷过' }
    return
  }
  bosStolen.value = { ...bosStolen.value, [battle]: true }
  bosStealMsg.value = { ...bosStealMsg.value, [battle]: '100% 偷盗成功：' + (enc ? enc.steal : '') }
}

const simReaperJudgeTriggered = computed(() => {
  return Math.max(simDeltaHpPct.value, simDeltaMpPct.value) > 30
})

const phsStatusNames = ['睡眠', '麻痹', '沉默']
const phsHp = ref(100)
const phsStatus = ref<Record<string, boolean>>({ 睡眠: true, 麻痹: false, 沉默: true })
const phsPhase = ref('未跨过 70%')
const phsTurn = ref(0)
const phsCrossed70 = ref(false)
const phsCrossed40 = ref(false)
const phsLog = ref<string[]>([])
const phsActiveStatus = computed(() => phsStatusNames.filter(s => phsStatus.value[s]).join(' / ') || '无')
function phsAct() {
  phsTurn.value += 1
  const out = ['第 ' + phsTurn.value + ' 次行动完全结算完毕，首领 HP ' + phsHp.value + '%']
  const hit: string[] = []
  if (!phsCrossed70.value && phsHp.value <= 70) { phsCrossed70.value = true; hit.push('70%') }
  if (!phsCrossed40.value && phsHp.value <= 40) { phsCrossed40.value = true; hit.push('40%') }
  if (hit.length) {
    const before = phsActiveStatus.value
    phsStatusNames.forEach(s => { phsStatus.value[s] = false })
    phsPhase.value = phsCrossed40.value ? '已跨过 40%' : '已跨过 70%'
    out.push('跨过阶段阈值 ' + hit.join(' 与 ') + '：立即插入阶段转换演出；清除短期控制（原：' + before + '）；回合限制计数器不重置，仍为 ' + phsTurn.value)
  } else {
    out.push('未跨过新的阶段阈值，不插入阶段转换')
  }
  phsLog.value = [out.join('；'), ...phsLog.value].slice(0, 10)
}
function phsReset() {
  phsHp.value = 100
  phsStatus.value = { 睡眠: true, 麻痹: false, 沉默: true }
  phsPhase.value = '未跨过 70%'
  phsTurn.value = 0
  phsCrossed70.value = false
  phsCrossed40.value = false
  phsLog.value = []
}
const adDmg = ref(1000)
const adPool = ref<'first' | 'form5'>('first')
const adHp = ref(6400)
const adLog = ref<string[]>([])
function adHit() {
  const before = adHp.value
  adHp.value = Math.max(0, adHp.value - adDmg.value)
  let msg = '造成 ' + adDmg.value.toLocaleString() + ' 伤害，' + before.toLocaleString() + ' → ' + adHp.value.toLocaleString()
  if (adPool.value === 'first' && adHp.value <= 0) {
    adPool.value = 'form5'
    adHp.value = 2500
    msg += '：前四形态总 HP 归零，不进入战斗胜利结算，锁血 1 并切换至独立 HP 池 2,500，不死系标签生效'
  } else if (adPool.value === 'form5' && adHp.value <= 0) {
    msg += '：Form 5 独立 HP 池归零'
  }
  adLog.value = [msg, ...adLog.value].slice(0, 10)
}
function adReset() { adPool.value = 'first'; adHp.value = 6400; adLog.value = [] }
// VOL.03 BOS-AC-01 / 02 / 03 / 05 mechanic demos (portal only)
const bosAcWingForms = ['开翼形态', '闭翼形态']
const bosAcWingForm = ref('闭翼形态')
const bosAcWingHits = ref(0)
const bosAcWingCounters = ref(0)
const bosAcWingMsg = ref('')
function bosAcSetWing(f: string) { bosAcWingForm.value = f; bosAcWingHits.value = 0; bosAcWingCounters.value = 0; bosAcWingMsg.value = '' }
function bosAcWingStrike(): string {
  bosAcWingHits.value += 1
  if (bosAcWingForm.value === '闭翼形态') {
    bosAcWingCounters.value += 1
    return '闭翼受击：100% 触发必杀反击「爪击风暴」（Claw Storm）'
  }
  return '开翼受击：正常受创，不触发闭翼必杀反击'
}
function bosAcWingAttack() { bosAcWingMsg.value = bosAcWingStrike() }
function bosAcWingTwenty() {
  bosAcWingHits.value = 0; bosAcWingCounters.value = 0
  let last = ''
  for (let k = 0; k < 20; k++) last = bosAcWingStrike()
  bosAcWingMsg.value = last + '；共普攻 ' + bosAcWingHits.value + ' 次，反击 ' + bosAcWingCounters.value + ' 次'
}

const bosAcLfForms = ['人形（Human Form）', '手掌形（Hand Form）', '龙卷形（Tornado Form）']
const bosAcLfDesc = [
  '人形：施展单体强力火拳；受到物理攻击后概率变为手掌形。',
  '手掌形：物理防御极高，常驻反射魔法（Reflect）；受到攻击后变为龙卷形。',
  '龙卷形：防御归零，但受到攻击必反击「吸血」或全体火炎风暴；受到冰属性攻击必定切换回人形。',
]
const bosAcLfForm = ref(0)
const bosAcLfLog = ref<string[]>([])
function bosAcLfHit(kind: string) {
  const before = bosAcLfForm.value
  const out: string[] = [bosAcLfForms[before] + ' 受到' + kind]
  if (kind === '火属性攻击') out.push('火属性伤害被吸收')
  if (before === 0) {
    if (kind === '物理攻击') out.push('受到物理攻击后「概率」变为手掌形：概率文档未给出，台上保持人形，可手动选择「手掌形」')
    else out.push('§1.3 只写人形受物理攻击后概率变为手掌形，此处形态不变')
  } else if (before === 1) {
    bosAcLfForm.value = 2
    out.push('手掌形受到攻击后变为龙卷形')
  } else {
    out.push('龙卷形受到攻击必反击「吸血」或全体火炎风暴')
    if (kind === '冰属性攻击') { bosAcLfForm.value = 0; out.push('龙卷形受到冰属性攻击，必定切换回人形') }
  }
  bosAcLfLog.value = [...bosAcLfLog.value.slice(-5), out.join('；')]
}

const bosAcAaForms = ['Form 1 (风属性)', 'Form 2 (黄沙地属性)', 'Form 3 (火属性)', 'Form 4 (冰属性)', 'Form 5 (不死复活形态)']
const bosAcAaForm = ref(0)
const bosAcAaMsg = ref('')
function bosAcAaDefeat() {
  const f = bosAcAaForm.value
  if (f < 3) {
    bosAcAaForm.value = f + 1
    bosAcAaMsg.value = bosAcAaForms[f] + ' HP 归零 → ' + bosAcAaForms[f + 1] + '：清除所有弱化 Debuff，并改变弱点与吸收属性'
  } else if (f === 3) {
    bosAcAaForm.value = 4
    bosAcAaMsg.value = 'Form 4 (冰属性) HP 归零：前四形态总 HP 6,400 归零，不进入战斗胜利结算，锁血 1 并切换至独立 HP 池（2,500 HP，不死系标签生效）→ Form 5 (不死复活形态)；第 5 形态吃不死系克制'
  } else {
    bosAcAaMsg.value = 'Form 5 (不死复活形态) 独立 HP 池 2,500 归零 → 进入战斗胜利结算'
  }
}

const bosAcShAgi = ref(true)
const bosAcShMasamune = ref(false)
const bosAcShParty = ref([{ coral: true }, { coral: true }, { coral: false }, { coral: false }])
const bosAcShLog = ref<string[]>([])
function bosAcShStart() {
  const out: string[] = []
  if (bosAcShMasamune.value) {
    out.push('该角色持有正宗先攻特权：属于 BOS-AC-05 的「正宗先攻特权除外」，不适用「仍在神龙之后行动」')
  } else {
    out.push((bosAcShAgi.value ? '敏捷 9999 角色' : '我方角色') + '入场仍在神龙之后行动')
  }
  out.push('神龙开局先制行动，必定施放全屏「大海啸」（Tidal Wave），造成 7000~8000 水属性灭顶伤害')
  bosAcShParty.value.forEach((m, i) => {
    out.push('队员 ' + (i + 1) + '：' + (m.coral ? '佩戴珊瑚之戒，大海啸被吸收为治疗（受击回血）' : '未佩戴珊瑚之戒，承受大海啸水属性伤害'))
  })
  bosAcShLog.value = out
}


</script>

<style scoped>
.text-glow-amber {
  text-shadow: 0 0 12px rgba(245, 158, 11, 0.4);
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
  .studio-action-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .n-radio-group.src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
  }
  .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 平板/窄桌面（sm 横排起，含 1024px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
@media (min-width: 640px) and (max-width: 1279px) {
  .studio-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .studio-src-head > .studio-src-tabs {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .studio-src-head .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .studio-src-head .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 平板：史诗首领机制三 Tab 源码展台的 boss_stagger_enrage_resolver.gd / void_dual_superboss_raid_engine.gd 与「复制代码」在 768px 换行后仍超出卡片右侧；允许页签行换行、页签条在卡片内横向滚动 */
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

/* 390px 等窄屏：源码展台标题「GODOT 4.6 LTS RAID BREAKER ENGINE」与右侧路径徽标同一行，标题被挤成 3～5 行竖排；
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

/* 390px 等窄屏：「Godot 4.6 LTS 史诗首领机制与双核协同引擎架构」标题被右侧「纯读安全 · 零内存泄漏」标签挤窄、折成 3 行；
   图标 📜 留在标题首行左侧，标签换到标题下方 */
@media (max-width: 639px) {
  .boss-core-src-title {
    display: grid;
    grid-template-columns: auto minmax(0, 1fr);
    align-items: start;
    row-gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .boss-core-src-title > span.font-mono {
    min-width: 0;
  }
  .boss-core-src-title > .n-tag {
    grid-column: 2;
    justify-self: start;
    white-space: nowrap;
  }
  .boss-core-src-head > .src-tabs-row {
    max-width: 100%;
    min-width: 0;
  }
}

/* 390px 等窄屏：底层脚本契约矩阵「GODOT 4.6 LTS ARCHITECTURE SPEC」与右侧「纯粹 RefCounted 离线解算」徽标同一行，标题被挤成 2 行；
   窄屏改为上下排列，标题与徽标各占一行并保持单行 */
@media (max-width: 639px) {
  .spec-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .spec-src-title > span {
    max-width: 100%;
    white-space: nowrap;
  }
}

@media (max-width: 640px) {
  .studio-reset-button {
    flex-shrink: 0;
    white-space: nowrap;
    margin-left: 0.5rem;
  }
}

@media (max-width: 1339px) {
  .boss-reaper-choices {
    flex-wrap: wrap;
  }
  .boss-reaper-choices > button {
    flex: 1 0 auto;
    white-space: nowrap;
  }
  .boss-card-actions {
    flex-wrap: wrap;
    max-width: 100%;
  }
  .boss-card-actions > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 文本、代码与布局容器 */
.boss-tactics-page {
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
  overflow-wrap: anywhere;
}
.boss-tactics-page > *,
.boss-tactics-page :deep(.grid > *),
.boss-tactics-page :deep(.flex > *:not(.shrink-0)) {
  min-width: 0;
  max-width: 100%;
}
.boss-tactics-page :deep(:is(p, li, h1, h2, h3, h4, span, div, dd, dt, label)) {
  overflow-wrap: anywhere;
}
.boss-tactics-page :deep(pre) {
  max-width: 100%;
  box-sizing: border-box;
}
.boss-tactics-page :deep(pre code) {
  overflow-wrap: normal;
}
.boss-tactics-page :deep(:is(p, li, span, div) > code) {
  overflow-wrap: anywhere;
}
.boss-tactics-page :deep(:is(.overflow-x-auto, .overflow-y-auto, .overflow-auto, pre)) {
  max-width: 100%;
  scroll-padding: 4px;
}
.boss-tactics-page :deep(select),
.boss-tactics-page :deep(input) {
  max-width: 100%;
}
.boss-tactics-page :deep(.n-button) {
  max-width: 100%;
  height: auto;
  min-height: var(--n-height);
  white-space: normal;
}
.boss-tactics-page :deep(.n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
  text-align: center;
}
.boss-tactics-page :deep(button:not(.n-button)) {
  max-width: 100%;
  overflow-wrap: anywhere;
}
.boss-tactics-page :deep(.src-tabs-row) {
  flex-wrap: wrap;
  max-width: 100%;
}
.boss-tactics-page :deep([role="tablist"]) {
  max-width: 100%;
  scroll-padding: 4px;
}
.boss-tactics-page :deep(.n-switch),
.boss-tactics-page :deep(.n-tag) {
  flex-shrink: 0;
}
.boss-tactics-page :deep([id$="-studio"]) {
  scroll-margin-top: 1rem;
}

/* 键盘焦点 */
.boss-tactics-page :deep(:is(a, button, input, select, textarea, [tabindex], [role="button"], [role="switch"], [role="slider"], [role="tab"], .n-base-selection-label):focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 2px;
}
.boss-tactics-page :deep(:is(pre, [role="region"], [role="tab"], .overflow-x-auto *, .overflow-y-auto *, .overflow-auto *):focus-visible) {
  outline-offset: -3px;
}
.boss-tactics-page :deep(.n-input:focus-within) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 2px;
}

/* 表单控件边界 */
.boss-tactics-page :deep(select),
.boss-tactics-page :deep(input:not([type="checkbox"]):not([type="range"]):not(.n-input__input-el)) {
  border-color: #94a3b8;
}

@media (prefers-color-scheme: light) {
  .boss-tactics-page :deep(:is(a, button, input, select, textarea, [tabindex], [role="button"], [role="switch"], [role="slider"], [role="tab"], .n-base-selection-label):focus-visible),
  .boss-tactics-page :deep(.n-input:focus-within) {
    outline-color: #1d4ed8 !important;
  }
  .boss-tactics-page :deep(select),
  .boss-tactics-page :deep(input:not([type="checkbox"]):not([type="range"]):not(.n-input__input-el)) {
    border-color: #64748b !important;
  }
  .boss-tactics-page :deep([class~="hover:bg-slate-700"]:hover),
  .boss-tactics-page :deep([class~="hover:bg-slate-600"]:hover) {
    background-color: #cbd5e1 !important;
  }
  .boss-tactics-page :deep(.n-switch:not(.n-switch--active) .n-switch__rail) {
    box-shadow: inset 0 0 0 1px #64748b !important;
  }
  .boss-tactics-page :deep(.text-glow-amber) {
    text-shadow: none;
    filter: none;
  }
}

@media (prefers-color-scheme: dark) {
  .boss-tactics-page :deep(:is(.text-red-400, [class~="text-red-400/80"], [class~="text-red-300/80"])) {
    color: #fca5a5 !important;
  }
  .boss-tactics-page :deep(:is(.text-rose-400, [class~="text-rose-200/80"])) {
    color: #fda4af !important;
  }
  .boss-tactics-page :deep(:is(.text-purple-400, [class~="text-purple-400/80"])) {
    color: #d8b4fe !important;
  }
  .boss-tactics-page :deep([class~="text-amber-400/80"]) { color: #fcd34d !important; }
  .boss-tactics-page :deep([class~="text-cyan-400/80"]) { color: #a5f3fc !important; }

  .boss-tactics-page :deep(.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  .boss-tactics-page :deep(.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) :is(.n-button__content, .n-button__icon)) {
    color: #fda4af !important;
    -webkit-text-fill-color: #fda4af !important;
  }
  .boss-tactics-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  .boss-tactics-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) :is(.n-button__content, .n-button__icon)) {
    color: #7dd3fc !important;
    -webkit-text-fill-color: #7dd3fc !important;
  }
  .boss-tactics-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  .boss-tactics-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) :is(.n-button__content, .n-button__icon)) {
    color: #fcd34d !important;
    -webkit-text-fill-color: #fcd34d !important;
  }
}

@media (max-width: 639px) {
  .boss-tactics-page > :is(div, header):is([class~="p-5"], [class~="p-6"]) {
    padding: 1rem;
  }
  .boss-tactics-page :deep(.boss-reaper-choices > button),
  .boss-tactics-page :deep(.boss-card-actions > button) {
    white-space: normal;
  }
  .boss-tactics-page :deep(:is(.drop-src-title, .spec-src-title, .boss-core-src-title) .n-tag) {
    height: auto;
    min-height: var(--n-height);
  }
  .boss-tactics-page :deep(:is(.drop-src-title, .spec-src-title, .boss-core-src-title) .n-tag .n-tag__content),
  .boss-tactics-page :deep(.spec-src-title > span) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}

@media (max-width: 767px), (pointer: coarse) {
  .boss-tactics-page :deep(a[href]),
  .boss-tactics-page :deep(button),
  .boss-tactics-page :deep([role="button"]),
  .boss-tactics-page :deep(select),
  .boss-tactics-page :deep(input:not([type="checkbox"]):not(.n-input__input-el):not([type="radio"])) {
    min-height: 44px;
    min-width: 44px;
    box-sizing: border-box;
  }
  .boss-tactics-page :deep(button:not(.n-button)) {
    padding-left: 0.5rem;
    padding-right: 0.5rem;
  }
  .boss-tactics-page :deep(.n-button) {
    justify-content: center;
    padding-top: 6px;
    padding-bottom: 6px;
  }
  .boss-tactics-page :deep(label:has(input[type="checkbox"])),
  .boss-tactics-page :deep(label:has(input[type="range"])) {
    min-height: 44px;
  }
  .boss-tactics-page :deep(input[type="checkbox"]) {
    width: 20px;
    height: 20px;
    flex-shrink: 0;
  }
  .boss-tactics-page :deep(.n-switch) {
    min-width: 44px;
    min-height: 44px;
    justify-content: center;
  }
  .boss-tactics-page :deep(.n-switch) {
    align-items: center;
  }
  .boss-tactics-page :deep(.n-slider) {
    min-height: 44px;
    padding-top: 20px;
    padding-bottom: 20px;
    box-sizing: border-box;
  }
  .boss-tactics-page :deep(.n-input),
  .boss-tactics-page :deep(.n-base-selection) {
    --n-height: 44px !important;
    align-items: stretch;
  }
  .boss-tactics-page :deep(.n-input),
  .boss-tactics-page :deep(.n-base-selection-label),
  .boss-tactics-page :deep(.n-input__input-el) {
    min-height: 44px;
    box-sizing: border-box;
  }
  .boss-tactics-page :deep(.n-input .n-base-clear) {
    width: 32px;
    height: 32px;
  }
}

/* 顶部横幅：恢复右侧操作区宽度限制，保证标题区占据主要宽度 */
.boss-tactics-page > .header-card > .boss-hero-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  align-items: center;
  gap: 1rem;
  width: 100%;
  min-width: 0;
  max-width: 100%;
}
.boss-tactics-page > .header-card > .boss-hero-layout > .boss-hero-content,
.boss-tactics-page > .header-card > .boss-hero-layout > .boss-hero-actions {
  width: 100%;
  min-width: 0;
  max-width: 100%;
}
.boss-tactics-page > .header-card .boss-hero-content h1 {
  display: flex;
  width: 100%;
  max-width: 100%;
  min-width: 0;
}
.boss-tactics-page > .header-card .boss-hero-content h1 > span:not(.shrink-0) {
  flex: 1 1 0;
  min-width: 0;
}

@media (min-width: 1280px) {
  .boss-tactics-page > .header-card > .boss-hero-layout {
    grid-template-columns: minmax(0, 1fr) minmax(0, 460px);
    gap: 1.5rem;
  }
}

/* 原生滑块：html 的深色色彩方案会让浅色模式下的剩余轨道变黑，这里按主题显式设置 */
.boss-tactics-page :deep(input[type="range"]) {
  --boss-range-accent: #fda4af;
  color-scheme: dark;
  accent-color: var(--boss-range-accent);
  background: transparent;
}
.boss-tactics-page :deep(input[type="range"].accent-rose-400) { --boss-range-accent: #fda4af; }
.boss-tactics-page :deep(input[type="range"].accent-emerald-400) { --boss-range-accent: #6ee7b7; }
.boss-tactics-page :deep(input[type="range"].accent-lime-400) { --boss-range-accent: #bef264; }
.boss-tactics-page :deep(input[type="range"].accent-purple-400) { --boss-range-accent: #d8b4fe; }
.boss-tactics-page :deep(input[type="range"].accent-cyan-400) { --boss-range-accent: #67e8f9; }

@media (prefers-color-scheme: light) {
  .boss-tactics-page :deep(input[type="range"]) {
    color-scheme: light;
    background: transparent;
  }
  .boss-tactics-page :deep(input[type="range"]),
  .boss-tactics-page :deep(input[type="range"].accent-rose-400) { --boss-range-accent: #be123c; }
  .boss-tactics-page :deep(input[type="range"].accent-emerald-400) { --boss-range-accent: #047857; }
  .boss-tactics-page :deep(input[type="range"].accent-lime-400) { --boss-range-accent: #4d7c0f; }
  .boss-tactics-page :deep(input[type="range"].accent-purple-400) { --boss-range-accent: #7e22ce; }
  .boss-tactics-page :deep(input[type="range"].accent-cyan-400) { --boss-range-accent: #0e7490; }
}

@media (prefers-reduced-motion: reduce) {
  .boss-tactics-page,
  .boss-tactics-page :deep(*),
  .boss-tactics-page :deep(*::before),
  .boss-tactics-page :deep(*::after) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}
@media (prefers-color-scheme: light) {
  .boss-tactics-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .boss-tactics-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

.boss-tactics-page .boss-timeline-header {
  flex-wrap: wrap;
}
@media (min-width: 640px) {
  .boss-tactics-page .boss-timeline-header > div:first-child {
    flex: 1 1 320px;
    min-width: 0;
  }
}
.boss-tactics-page .boss-timeline-tags {
  flex-wrap: wrap;
  max-width: 100%;
  min-width: 0;
}

</style>
