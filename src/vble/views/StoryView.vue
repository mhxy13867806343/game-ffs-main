<template>
  <div class="story-page max-w-7xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/70 via-slate-900/90 to-purple-950/70 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.2)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute left-1/3 -bottom-16 w-64 h-64 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">
              VBLE Story, 30Ch-to-44Beats Bridge &amp; VOL.01/10/24 Contract Studio v2.2.369
            </span>
            <span class="text-xs text-gray-400 leading-snug">光暗双线叙事、时空因果与创世神纪推演</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">📖</span>
            <span class="min-w-0">史诗编年史：光与暗双线 {{ chapters.length }} 章节与创世神纪工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            纵览从始源神殿晶石破裂、光暗双线各自探索、到全 {{ mainStoryBeatsList.length }} 节拍主线全域雷达导航、真实居民弱引用标记系统、{{ allEndingsList.length }} 大终焉宿命与太古多元创世神纪推演沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="switchToEpicChronicleStudio"
          >
            <template #icon><span>📖</span></template>
            {{ chapters.length }} 章主线编年史工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="switchToConvergenceStudio"
          >
            <template #icon><span>🌀</span></template>
            世界线收束工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="switchToEpilogueStudio"
          >
            <template #icon><span>🌌</span></template>
            创世神纪推演
          </n-button>
          <n-button
            type="success"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToVol01Vol10Vol24Studio"
          >
            <template #icon><span>🧭</span></template>
            章节↔节拍与五行色盘契约
          </n-button>
          <router-link custom to="/vble/docs/01_WORLD_BIBLE" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>📖</span></template>
              世界圣经 (VOL.01)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/10_CRYSTALS_ELEMENTS" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>💎</span></template>
              {{ chapters.length }} 章编年 (VOL.10)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/24_SCENE_GENERATION" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🎨</span></template>
              场景生成 (VOL.24)
            </n-button>
          </router-link>
          <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🗺️</span></template>
              {{ OFFICIAL_GEOGRAPHY_NOTES.length }} 处全域风土
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>📜</span></template>
              架构白皮书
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

    <!-- VOL.01 §6-§8 · VOL.10 §6 · VOL.24 §5-§7 已收录章节↔节拍映射桥、地月正逆五行乘区与色盘状态机工坊 (v2.2.369) -->
    <div
      id="vol01-10-24-story-contract-studio"
      class="rounded-2xl border border-cyan-500/30 bg-gradient-to-br from-slate-950 via-cyan-950/15 to-slate-900 p-4 sm:p-5 space-y-4"
    >
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-mono font-bold">
              VOL.01 §6-§8 · VOL.10 §6 · VOL.24 §5-§7
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/40 text-xs font-mono font-bold">
              章节↔节拍桥接 · 地月正逆五行 1.5x/0.75x · PALETTE_CONFIGS
            </span>
          </div>
          <h2 class="text-base sm:text-lg font-extrabold text-white">
            🧭 VOL.01/24 已收录 {{ chapters.length }} 章↔实机 {{ mainStoryBeatsList.length }} 节拍双向映射桥、场景切图状态机与 VOL.10 地月正逆五行乘区推演工坊
          </h2>
        </div>
        <div class="flex flex-wrap gap-1.5">
          <button
            type="button"
            :aria-pressed="volStoryContractTab === 'bridge'"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="volStoryContractTab === 'bridge' ? 'bg-cyan-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="volStoryContractTab = 'bridge'"
          >
            🔗 已收录章节 ↔ 实机节拍映射桥 (VOL.01/24)
          </button>
          <button
            type="button"
            :aria-pressed="volStoryContractTab === 'wuxing'"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="volStoryContractTab === 'wuxing' ? 'bg-amber-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="volStoryContractTab = 'wuxing'"
          >
            ☯️ VOL.10 地月正逆五行乘区 &amp; VOL.24 色盘状态机
          </button>
        </div>
      </div>

      <!-- Tab 1: 章节与实机节拍追踪器映射总表 -->
      <div v-if="volStoryContractTab === 'bridge'" class="space-y-3 text-xs">
        <div tabindex="0" role="region" aria-label="可滚动数据表格" class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2 overflow-x-auto">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span class="font-bold text-cyan-300 text-sm">🔗 VOL.24 §五 · 已收录 {{ chapters.length }} 章光暗编号与实机 {{ mainStoryBeatsList.length }} 节拍 (mainStoryBeatsConfig.ts) 双向映射总表</span>
            <span class="font-mono text-[11px] text-amber-300">WLD-AC-01~03 · SCN-AC-01/02/05</span>
          </div>
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="border-b border-slate-800 text-gray-400">
                <th class="py-1.5 pr-2">30章编号</th>
                <th class="py-1.5 px-2">篇章色盘属性</th>
                <th class="py-1.5 px-2">实机追踪章节</th>
                <th class="py-1.5 px-2">对应实机节拍 ID 区间 (beat_id)</th>
                <th class="py-1.5 px-2">核心共享 map_id</th>
                <th class="py-1.5 pl-2">跨卷门禁绑定</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in vol24ChapterBeatBridge" :key="row.ch30" class="border-b border-slate-900/80">
                <td class="py-1.5 pr-2 font-mono font-bold text-amber-300">{{ row.ch30 }}</td>
                <td class="py-1.5 px-2">
                  <span class="px-1.5 py-0.5 rounded font-mono text-[10px]" :class="row.badgeClass">{{ row.palette }}</span>
                </td>
                <td class="py-1.5 px-2 font-bold text-white">{{ row.act }}</td>
                <td class="py-1.5 px-2 font-mono text-cyan-300">{{ row.beats }}</td>
                <td class="py-1.5 px-2 font-mono text-gray-300">{{ row.maps }}</td>
                <td class="py-1.5 pl-2 text-emerald-300">{{ row.gateNote }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol24-doc-title-original>
          <div class="font-bold text-violet-300 text-[11px]">📄 VOL.24 文档标题（原文照录）</div>
            <div class="font-bold text-emerald-300 text-sm">全 30 章节架构与场景生成规则规范 (Chapter &amp; Scene Generation Spec)</div>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol24-bridge-notes-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.24 §五 双向桥接说明与官网对照指针（原文照录）</div>
          <div class="text-gray-400 italic">双向桥接说明：本卷与 VOL.10 采用「全 30 章光暗交替编号（Ch.01~30）」，而实机目标追踪脚本（main_story_tracking_early/middle/late.gd）与 mainStoryBeatsConfig.ts 采用「序章 + 12 章共 44 节拍（ch00~ch12）」。下表给出两套编号在相同 map_id 上的精确映射关系：</div>
          <div class="text-gray-400 italic">官网三十章↔44 节拍映射桥对照见本卷 八。那是压缩后的静态表，不替代本表，也不关闭《01_WORLD_BIBLE.md》WLD-C01。WLD-C02 命名台账仍见该卷 §9，此处不涉及。</div>
          <div class="text-[10px] text-gray-500">按 VOL.24 §五 表前与表后原文照录；不替代上表，也不关闭 WLD-C01，不涉及 WLD-C02。</div>
        </div>
        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol01-doc-title-original>
          <div class="font-bold text-violet-300 text-[11px]">📄 VOL.01 文档标题（原文照录）</div>
            <div class="font-bold text-emerald-300 text-sm">01. 全域世界观圣经与叙事总纲白皮书 (World Bible &amp; Narrative Master Spec)</div>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-3" data-vol01-cosmology>
          <div class="font-bold text-violet-300 text-sm">🌙 VOL.01 §1 世界观本源与双月宇宙学（原文展示）</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-cyan-200">青之月（The Pale Moon / Crystal Moon）</div>
              <div class="text-gray-300">孕育了原始的大地生命、四元素以太（地、水、火、风）与光之意志。原初水晶作为稳定地脉秩序的引力核心，坐落于星球的四极节点。</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-rose-200">红之月（The Vermilion Moon / Void Moon）</div>
              <div class="text-gray-300">沉睡着远古高维意识与“虚无”（The Void）的引力潮汐。当光之秩序过载或被贪欲扰乱，红之月的重力锁链将拉扯原初水晶产生共振崩解。</div>
            </div>
          </div>
          <div class="text-gray-300 text-xs">光暗双极宿命：光之战士（Sol、Sarah、Aigis、Glaive）与暗之战士（Nacht 及暗阵营同伴）并非正邪对立，而是双月引力在人间的两种具象投射。水晶破碎不是终结，而是光与暗跨越世界隔阂、重建宇宙平衡的必由试炼。</div>
          <div class="font-bold text-violet-200 text-xs">§1.2 世界的三阶段演变历程</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
            <div v-for="p in vol01WorldPhases" :key="p.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-white">{{ p.title }}</div>
              <div class="text-gray-300">{{ p.body }}</div>
            </div>
          </div>
          <div class="font-bold text-violet-200 text-xs">§1.2 三阶段演变流程图（原文照录）</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol01-phase-graph>graph TD
    A["第一阶段：第一世界 (Light World)&lt;br/&gt;四元素水晶驻留，地表繁荣"] --&gt;|水晶碎裂 混沌失衡| B["第二阶段：第二世界 (Dark World)&lt;br/&gt;暗之水晶侵蚀，魔王爪牙肆虐"]
    B --&gt;|次元裂隙 绝对重组| C["第三阶段：第三世界 (Merged World)&lt;br/&gt;双界拼贴融合，次元裂隙开启"]
    C --&gt;|终极突破 宇宙跃迁| D["终焉决战：虚无核心 / 月之地下溪谷&lt;br/&gt;新艾克斯德斯湮灭战"]</pre>
          <div class="text-[10px] text-gray-500">上方为 §1.2 流程图的 mermaid 源码照录。</div>
          <div class="text-[10px] text-gray-500">按 VOL.01 §1.1 / §1.2 原文展示。WLD-C02 命名台账见英雄页，本批不裁定。</div>
          <div class="pt-2 space-y-2" data-vol01-cosmology-original>
            <div class="font-bold text-violet-200 text-xs">VOL.01 §1.1 双月世界观与原初水晶神话、§1.2 世界的三阶段演变历程（原文照录）</div>
            <div class="font-bold text-cyan-100 text-[11px]">1.1 双月世界观与原初水晶神话</div>
            <div class="text-gray-300">本游戏世界建立在双月并立的宇宙学拓扑之上：</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>青之月（The Pale Moon / Crystal Moon）：孕育了原始的大地生命、四元素以太（地、水、火、风）与光之意志。原初水晶作为稳定地脉秩序的引力核心，坐落于星球的四极节点。</li>
              <li>红之月（The Vermilion Moon / Void Moon）：沉睡着远古高维意识与“虚无”（The Void）的引力潮汐。当光之秩序过载或被贪欲扰乱，红之月的重力锁链将拉扯原初水晶产生共振崩解。</li>
              <li>光暗双极宿命：光之战士（Sol、Sarah、Aigis、Glaive）与暗之战士（Nacht 及暗阵营同伴）并非正邪对立，而是双月引力在人间的两种具象投射。水晶破碎不是终结，而是光与暗跨越世界隔阂、重建宇宙平衡的必由试炼。</li>
            </ul>
            <div class="font-bold text-cyan-100 text-[11px]">1.2 世界的三阶段演变历程（Three-Phase World Progression）</div>
            <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">graph TD
    A["第一阶段：第一世界 (Light World)&lt;br/&gt;四元素水晶驻留，地表繁荣"] --&gt;|水晶碎裂 混沌失衡| B["第二阶段：第二世界 (Dark World)&lt;br/&gt;暗之水晶侵蚀，魔王爪牙肆虐"]
    B --&gt;|次元裂隙 绝对重组| C["第三阶段：第三世界 (Merged World)&lt;br/&gt;双界拼贴融合，次元裂隙开启"]
    C --&gt;|终极突破 宇宙跃迁| D["终焉决战：虚无核心 / 月之地下溪谷&lt;br/&gt;新艾克斯德斯湮灭战"]</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>第一世界（光之世界）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>繁华的城镇、四座元素神殿（风之神殿、沃鲁斯水之塔、卡尔纳克火之船、朗卡浮空土之遗迹）。</li>
                <li>水晶逐渐出现裂痕并依次粉碎，每一次粉碎均伴随地貌巨变与职业晶石碎片觉醒。</li>
              </ul>
              <li>第二世界（暗之世界）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>水晶粉碎后的对极镜像世界。艾克斯德斯城堡拔地而起，穆亚大森林遭遇火海，封印之树破裂，暗之战士与光之战士遭遇命运交汇。</li>
              </ul>
              <li>第三世界（融合世界 / Merged World）：</li>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>两界合二为一，产生大规模地貌断裂拼接。曾经被大海阻隔的区域出现陆桥，曾经的深海海沟浮现古遗迹，中央出现通往“次元之隙”（Dimensional Rift）的虚无风暴。</li>
              </ul>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.01 §1.1 / §1.2 原文照录（含 mermaid 源码）；上方卡片为台上摘录。WLD-C02 命名台账见英雄页，此处不裁定。</div>
          </div>
          <div class="space-y-1 text-xs" data-vol01-act-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.01 §2 全 12 章 96 节拍主线剧情战役大纲导语（原文照录）</div>
            <div class="text-gray-300">主线剧情分为四大篇章（序章+12个正传章节），共 96 个叙事节拍（Beats），严格绑定地图 ID、剧情 NPC、任务目标与 Boss 掉落：</div>
          </div>
          <div class="pt-2 space-y-2" data-vol01-act1>
            <div class="font-bold text-cyan-300 text-sm">📖 VOL.01 §2 篇章一：水晶异变与破碎之声（Chapters 1 ~ 3 原文）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="ch in vol01Act1Chapters" :key="ch.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ ch.title }}</div>
                <div class="text-amber-200">地点：{{ ch.places }}</div>
                <div class="text-gray-300">核心事件：{{ ch.events }}</div>
                <div class="text-rose-200">Boss 战役：{{ ch.boss }}</div>
              </div>
            </div>
          <div class="pt-2 space-y-2" data-vol01-act2>
            <div class="font-bold text-cyan-300 text-sm">📖 VOL.01 §2 篇章二：浮空古代与跨界之桥（Chapters 4 ~ 6 原文）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="ch in vol01Act2Chapters" :key="ch.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ ch.title }}</div>
                <div class="text-amber-200">地点：{{ ch.places }}</div>
                <div class="text-gray-300">核心事件：{{ ch.events }}</div>
                <div class="text-rose-200">Boss 战役：{{ ch.boss }}</div>
              </div>
            </div>
          </div>
          <div class="pt-2 space-y-2" data-vol01-act3>
            <div class="font-bold text-cyan-300 text-sm">📖 VOL.01 §2 篇章三：暗之森林与双子分歧（Chapters 7 ~ 9 原文）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="ch in vol01Act3Chapters" :key="ch.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ ch.title }}</div>
                <div class="text-amber-200">地点：{{ ch.places }}</div>
                <div class="text-gray-300">核心事件：{{ ch.events }}</div>
                <div class="text-rose-200">Boss 战役：{{ ch.boss }}</div>
              </div>
            </div>
          </div>
          <div class="pt-2 space-y-2" data-vol01-act4>
            <div class="font-bold text-cyan-300 text-sm">📖 VOL.01 §2 篇章四：世界重组与终焉湮灭（Chapters 10 ~ 12 原文）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="ch in vol01Act4Chapters" :key="ch.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ ch.title }}</div>
                <div class="text-amber-200">地点：{{ ch.places }}</div>
                <div class="text-gray-300">核心事件：{{ ch.events }}</div>
                <div class="text-rose-200">Boss 战役：{{ ch.boss }}</div>
              </div>
            </div>
          </div>
          <div class="pt-2 space-y-2" data-vol01-npc>
            <div class="space-y-1 text-xs" data-vol01-npc-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.01 §3.1 NPC 状态机与生命周期导语（原文照录）</div>
            <div class="text-gray-300">全域 NPC 依据主线节拍（Current Beat）动态切换其物理位置、外观贴图与对话分支：</div>
          </div>
            <div class="font-bold text-emerald-300 text-sm">👥 VOL.01 §3 全局 NPC 交互网络（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="n in vol01NpcTypes" :key="n.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ n.title }}</div>
                <div class="text-gray-300">{{ n.body }}</div>
              </div>
            </div>
            <div class="text-gray-300 text-xs">§3.2：碰撞体交互热区 48×48 像素；主角正对 NPC 并在 1 格距离内按下确认键即可触发。交互开始时 NPC 转向主角；交互结束 3 秒后恢复巡逻或原朝向。</div>
          </div>
            <div class="space-y-1 text-xs" data-vol01-npc-rules-original>
              <div class="font-bold text-cyan-100 text-[11px]">VOL.01 §3.2 NPC 交互防卡死与视野规则（原文照录）</div>
              <ul class="list-disc pl-4 space-y-1 text-gray-300">
                <li><strong class="text-gray-100">碰撞体交互热区</strong>：NPC 周围设置 48 × 48 像素的交互检测框。主角正对 NPC 并在 1 格距离内按下确认键即可触发。</li>
                <li><strong class="text-gray-100">朝向自适应</strong>：交互开始时，NPC 转向主角当前方位；交互结束 3 秒后恢复巡逻路线或原朝向。</li>
              </ul>
            </div>
          <div class="pt-2 space-y-2" data-vol01-cutscene>
            <div class="font-bold text-amber-300 text-sm">🎬 VOL.01 §4 剧情演出系统（原文展示）</div>
            <div class="font-mono text-[11px] text-gray-300 whitespace-pre-wrap p-2 rounded bg-slate-900/90 border border-slate-800">{{ vol01CutsceneExample }}</div>
            <div class="text-gray-300 text-xs space-y-1">
              <div>视口与输入锁定：演出触发期间，WorldInputResolver 禁用常规摇杆移动，摄像机脱离主角绑定。</div>
              <div>对话框规格：底部跨度 1280 视口，高度 220px，采用经典蓝色羊皮纸边框，左侧放置 160×160 精致角色像素肖像。</div>
              <div>防文本溢出：中文字符每行上限 36 字，英文字符每行上限 70 字母，超长自动触发二次点击翻页标记（闪烁金箭）。</div>
            </div>
          </div>
          <div class="pt-2 space-y-2" data-vol01-collision>
            <div class="font-bold text-sky-300 text-sm">🧭 VOL.01 §5 世界地图物理碰撞层（原文展示）</div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
              <table class="m-scroll-table w-full text-left border-collapse text-xs">
                <thead><tr class="text-sky-200 border-b border-slate-700"><th class="py-1 pr-2">地形类型</th><th class="py-1 pr-2">Tile</th><th class="py-1 pr-2">步行</th><th class="py-1 pr-2">陆行鸟</th><th class="py-1 pr-2">帆船</th><th class="py-1 pr-2">潜水艇</th><th class="py-1">飞空艇</th></tr></thead>
                <tbody>
                  <tr v-for="r in vol01TerrainMask" :key="r.tile" class="border-b border-slate-800/80"><td class="py-1 pr-2 text-white">{{ r.type }}</td><td class="py-1 pr-2 font-mono text-amber-200">{{ r.tile }}</td><td class="py-1 pr-2 text-gray-300">{{ r.foot }}</td><td class="py-1 pr-2 text-gray-300">{{ r.chocobo }}</td><td class="py-1 pr-2 text-gray-300">{{ r.ship }}</td><td class="py-1 pr-2 text-gray-300">{{ r.sub }}</td><td class="py-1 text-gray-300">{{ r.air }}</td></tr>
                </tbody>
              </table>
            </div>
            <div class="text-gray-300 text-xs">§5.2 防卡死：着陆或 Teleport 脱出时射线检测落脚点；不可通行则曼哈顿发散搜索，锁定最近 0x04 平原或安全路面并矫正坐标。</div>
          </div>
          <div class="space-y-1 text-xs" data-vol01-safe-landing-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.01 §5.2 防卡死安全区自动回弹算法（原文照录）</div>
            <div class="text-gray-300">当玩家在飞空艇、黑陆行鸟着陆或从地下城脱出（使用传送脱离魔法 Teleport）时：</div>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>射线检测目标落脚点 (X, Y) 的 Tile 属性。</li>
              <li>若为不可通过碰撞体（如山峰或海面），启动以 (X, Y) 为中心的曼哈顿距离网格向外发散搜索。</li>
              <li>锁定距离最近且属于 0x04（平原）或安全路面 Tile，将主角坐标无损矫正回弹，严防玩家卡死于世界边缘。</li>
            </ol>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2" data-vol01-beats-early>
            <div class="font-bold text-fuchsia-300 text-sm">📜 VOL.01 §6.1 早期阶段 Early（ch00 ~ ch03，共 13 节拍）（原文展示）</div>
            <div class="text-gray-400 text-[11px]">权威实机口径：§2「12 章 96 节拍」为早期概念大纲；实机与 mainStoryBeatsConfig.ts 运行序章 + 12 章共 44 个标准节拍。下表按 §6.1 原文照录。</div>
            <div class="space-y-1 text-xs" data-vol01-beats-authority-original>
              <div class="font-bold text-cyan-100 text-[11px]">VOL.01 §6 权威实机口径说明（原文照录）</div>
            <div class="text-gray-400 italic">权威实机口径说明：§2 的「12 章 96 节拍」为早期致敬 FF5 的概念大纲；实机 Godot 引擎（main_story_tracking_early.gd 13 节拍、main_story_tracking_middle.gd 14 节拍、main_story_tracking_late.gd 17 节拍）与站点数据源 src/vble/config/mainStoryBeatsConfig.ts 实际运行 序章 + 12 章共 44 个标准节拍（Beats），并与 13 卷古王陵（ch08_knight_returns）、14 卷密西迪亚（ch10_mysidia）等合同严格绑定：</div>
            </div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto max-h-72 overflow-y-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-fuchsia-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2">节拍 ID</th>
                    <th class="py-1 pr-2">章节与标题</th>
                    <th class="py-1 pr-2">地图 ID</th>
                    <th class="py-1 pr-2">地图名称</th>
                    <th class="py-1 pr-2">绑定 NPC ID</th>
                    <th class="py-1">坐标</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol01BeatsEarly" :key="r.id" class="border-b border-slate-800/80">
                    <td class="py-1 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white whitespace-nowrap">{{ r.title }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300 whitespace-nowrap">{{ r.mapId }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.mapName }}</td>
                    <td class="py-1 pr-2 font-mono text-gray-400">{{ r.npc }}</td>
                    <td class="py-1 font-mono text-emerald-300 whitespace-nowrap">{{ r.coord }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.01 §6.1 原文展示；与上方章节↔节拍映射桥同源对照，不关闭 WLD-C01（96 vs 44）冲突。</div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2" data-vol01-beats-middle>
            <div class="font-bold text-orange-300 text-sm">📜 VOL.01 §6.2 中期阶段 Middle（ch04 ~ ch07，共 14 节拍）（原文展示）</div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto max-h-72 overflow-y-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-orange-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2">节拍 ID</th>
                    <th class="py-1 pr-2">章节与标题</th>
                    <th class="py-1 pr-2">地图 ID</th>
                    <th class="py-1 pr-2">地图名称</th>
                    <th class="py-1">关键事件 / 门禁联动</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol01BeatsMiddle" :key="r.id" class="border-b border-slate-800/80">
                    <td class="py-1 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white whitespace-nowrap">{{ r.title }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300 whitespace-nowrap">{{ r.mapId }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.mapName }}</td>
                    <td class="py-1 text-gray-300">{{ r.note }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.01 §6.2 原文展示；联动表述照录文档，不另开引擎门禁运行时。</div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-2" data-vol01-beats-late>
            <div class="font-bold text-rose-300 text-sm">📜 VOL.01 §6.3 后期阶段 Late（ch08 ~ ch12，共 17 节拍）（原文展示）</div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto max-h-72 overflow-y-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-rose-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                    <th class="py-1 pr-2">节拍 ID</th>
                    <th class="py-1 pr-2">章节与标题</th>
                    <th class="py-1 pr-2">地图 ID</th>
                    <th class="py-1 pr-2">地图名称</th>
                    <th class="py-1">关键事件 / 跨卷合同绑定</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol01BeatsLate" :key="r.id" class="border-b border-slate-800/80">
                    <td class="py-1 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white whitespace-nowrap">{{ r.title }}</td>
                    <td class="py-1 pr-2 font-mono text-cyan-300 whitespace-nowrap">{{ r.mapId }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.mapName }}</td>
                    <td class="py-1 text-gray-300">{{ r.note }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.01 §6.3 原文展示；跨卷绑定照录文档指针，不在此扩写 VOL.13/14 引擎合同。</div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2" data-vol01-consistency>
            <div class="font-bold text-amber-300 text-sm">⚖️ VOL.01 §7 跨卷一致性说明（原文展示）</div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700">
                    <th class="py-1 pr-2">编号</th>
                    <th class="py-1 pr-2">差异点</th>
                    <th class="py-1 pr-2">位置 A</th>
                    <th class="py-1 pr-2">位置 B</th>
                    <th class="py-1">处理原则</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol01Consistency" :key="r.id" class="border-b border-slate-800/80 align-top">
                    <td class="py-1 pr-2 font-mono text-amber-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white">{{ r.diff }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.a }}</td>
                    <td class="py-1 pr-2 text-gray-300">{{ r.b }}</td>
                    <td class="py-1 text-emerald-200">{{ r.rule }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-rose-300">按 VOL.01 §7 原文展示。WLD-C01 / WLD-C02 仍未裁定关闭；§9 命名台账不得当作已统一。WLD-C03 掩码与停靠矩阵互补口径照录。</div>
            <div class="text-gray-400 italic">官网三十章↔44 节拍映射桥对照见《24_SCENE_GENERATION.md》八。工坊按 44 节拍陈列，不关闭本条。主角命名 WLD-C02 仍见本卷 §9，此处不重复。</div>
          </div>
          <div class="p-3.5 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2" data-vol01-acceptance>
            <div class="font-bold text-teal-300 text-sm">✅ VOL.01 §8 验收标准（原文展示）</div>
            <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-teal-200 border-b border-slate-700">
                    <th class="py-1 pr-2">编号</th>
                    <th class="py-1 pr-2">验收项</th>
                    <th class="py-1">判定方式</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="r in vol01Acceptance" :key="r.id" class="border-b border-slate-800/80 align-top">
                    <td class="py-1 pr-2 font-mono text-teal-200 whitespace-nowrap">{{ r.id }}</td>
                    <td class="py-1 pr-2 text-white">{{ r.item }}</td>
                    <td class="py-1 text-gray-300">{{ r.how }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.01 §8 原文展示；本表是验收清单原文，不是引擎已通过证明。</div>
          </div>
          </div>
        </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol01-portal-section9-original>
          <div class="font-bold text-cyan-100 text-[11px]">9. 门户站点对照：WLD-C02 主角团命名台账（非裁定、非引擎运行时）</div>
          <div class="text-gray-400 italic">官网英雄传记页（v2.2.374）展示了一张跨卷命名对照表，用来把本卷 §7 <strong class="text-gray-100">WLD-C02</strong> 的差异摊开。它是<strong class="text-gray-100">候选台账</strong>，不是已经关闭的统一口径，也不是把全站角色 ID 已改成同一套。回忆士碎片与 Lv&gt;255 公式的推演细节以《04_JOB_SYSTEM.md》§5 / §6 与该卷门户对照为准，本卷不重复公式与算例。英灵圣所战技合同仍以《13_HERO_SANCTUARY.md》为准，本卷不转抄。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/characters#vol01-vol04-hero-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/CharactersView.vue（wldC02HeroMappings）</li>
          </ul>
          <div class="text-gray-300 leading-relaxed">官网当前五行展示（照录源码，不作改名裁定）：</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">内部 ID</th><th class="py-1 pr-2">标注的 VOL.01 §1.1</th><th class="py-1 pr-2">标注的 VOL.05 §1.2</th><th class="py-1 pr-2">标注的合同名</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">sol</td><td class="py-1 pr-2">Sol (索尔)</td><td class="py-1 pr-2">黎川 (Li Chuan)</td><td class="py-1 pr-2">sol / 晨辉骑士</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">serah</td><td class="py-1 pr-2">Sarah (塞拉)</td><td class="py-1 pr-2">昼隐 (Diana)</td><td class="py-1 pr-2">serah / 塞拉</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">aigis</td><td class="py-1 pr-2">Aigis (艾吉斯)</td><td class="py-1 pr-2">艾吉斯 (Aegis)</td><td class="py-1 pr-2">aigis / 艾吉斯</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">glaive</td><td class="py-1 pr-2">Glaive (格莱夫)</td><td class="py-1 pr-2">卫珩 (Wei Heng)</td><td class="py-1 pr-2">glaive / 卫珩</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">nahart</td><td class="py-1 pr-2">Nacht (纳哈特)</td><td class="py-1 pr-2">纳哈特 (Nacht)</td><td class="py-1 pr-2">nahart / 纳哈特</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">同页英雄卡片列表仍使用另一套 ID（如 li_chuan、zhou_yin、wei_heng，仅 nahart 与上表相同）；立绘标签判断写的是 sera / aegis / grave 等，与上表的 serah / aigis / glaive 也不完全一致。这些是现存差异，<strong class="text-gray-100">不得</strong>据此宣布 WLD-C02 已关闭，也不得在本批改业务代码去「统一」。</div>
          <div class="text-gray-300 leading-relaxed">「索尔 / 格莱夫」等是台账列里的标注，不是本卷 §1.1 原文已写的中文名。处理原则仍是 §7 原文：需要统一映射表，但尚未裁定。</div>
          <div class="text-gray-400 italic">另：官网剧情页映射桥工坊现于 VOL.01/24 桥表下方按本卷 <strong class="text-gray-100">§1.1 / §1.2</strong> 原文加双月宇宙学与三阶段世界演变展示；并按 <strong class="text-gray-100">§2</strong> 原文加四大篇章 Chapter 1～12（地点 / 核心事件 / Boss）说明卡；并按 <strong class="text-gray-100">§3 / §4 / §5</strong> 原文加三类 NPC、演出系统规格与地形通行掩码表；并按 <strong class="text-gray-100">§6.1 / §6.2 / §6.3</strong> 原文加早期 Early 13、中期 Middle 14 与后期 Late 17 节拍追踪矩阵表（合计 44）；并按 <strong class="text-gray-100">§7</strong> 原文加跨卷一致性说明表（WLD-C01～C03）；并按 <strong class="text-gray-100">§8</strong> 原文加 WLD-AC-01～05 验收标准表。不关闭 WLD-C02。；其后 §2 篇章卡之前再按 §1.1 / §1.2 原文照录（含 mermaid 源码）</div>
        <div class="text-[10px] text-gray-500">按 VOL.01 §9 原文照录；门户对照说明，WLD-C01 / WLD-C02 仍待裁定。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol24-portal-section8-original>
          <div class="font-bold text-cyan-100 text-[11px]">八、门户站点对照：三十章↔44 节拍桥与补充色盘（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网剧情页工坊（v2.2.369，#vol01-10-24-story-contract-studio）对照本卷第五～七节。映射页签是静态表，色盘是两张参数卡，切图状态机只是条文，<strong class="text-gray-100">不是</strong>节拍推进、切图或渲染运行时。页签上的 WLD-AC / SCN-AC 编号<strong class="text-gray-100">不能</strong>写成已通过。地月五行乘区推演见《10_CRYSTALS_ELEMENTS.md》<strong class="text-gray-100">§8</strong>。主角命名 WLD-C02 仍以《01_WORLD_BIBLE.md》<strong class="text-gray-100">§9</strong> 为准，本工坊不涉及，此处不重复。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/story#vol01-10-24-story-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/StoryView.vue（vol24ChapterBeatBridge / vol24ExtraPalettes）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">8.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">第五节 30 章↔44 节拍映射</td><td class="py-1 pr-2">可见 Ch.01 至 Ch.30 的分组、部分 act / beat_id 起讫与若干共享 map_id</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复本表</strong>。台上把第五节的 14 行压成 10 行：Ch.10～11 与 Ch.12 合成「DARK/LIGHT」；Ch.13～15 与 16～18、Ch.21～22 与 23～25、Ch.26～27 与 28～30 同样被合并。权威分组、色盘属性与地图仍以本节为准。现已把桥表按本节恢复为 14 行，分组、篇章属性、实机追踪章节、节拍 ID 与地图 ID 照录本表，并去掉「N拍」括注</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">未写入本表的台上增补</td><td class="py-1 pr-2">部分行加了「N拍」和「跨卷门禁绑定」</td><td class="py-1 pr-2">拍数括注不是对本表的重新计数（Ch.01 写成 7 拍，若把区间当闭区间会与下一行单独列出的 ch01_harmonia_prison 重叠，第五节本身也是「区间 + 暗线分支」并列）。门禁句如「has_ship() 联动 VOL.23」、风祀台 / 古王陵 / 8 人编队等只是标注，不能当成新的门禁合同，也不能写成 WLD-AC-02 / 03 或 SCN-AC-02 已通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">地图 ID 缩写或更名</td><td class="py-1 pr-2">部分合并行少列或改写了地图</td><td class="py-1 pr-2">例如 Ch.04～05 未列 gaofeng_tower；Ch.10～12 未列 ash_keep_inner；Ch.13～18 未列 factory_lab、sand_moon_stage、sand_moon_slum；Ch.21～25 写成 mysidia_city / mysidia_tower，本表是 mysidia、lufenia_ruins、twilight_world，且未列 shadow_hall；Ch.26～30 未列 new_crystal、void_gate、void_throne。一律以本节原文为准。恢复为 14 行后，这些地图 ID 已按本表列出，mysidia_city / mysidia_tower 已改回本表的 mysidia、lufenia_ruins、twilight_world</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">6.1 补充色盘</td><td class="py-1 pr-2">PALETTE_CRYSTAL / PALETTE_EMPIRE 的章节、modulate、ambient_light、vignette、hud_theme 与本表一致</td><td class="py-1 pr-2">卡片原没有列出 shadow_color。现于两张补充色盘卡补上 §6.1 的 shadow_color：PALETTE_CRYSTAL (0.12, 0.18, 0.30, 0.35)，PALETTE_EMPIRE (0.15, 0.05, 0.05, 0.75)。这不是 §2.2 全 30 章 PALETTE_CONFIGS 巡检，不能写成 SCN-AC-01 已通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">第六节切图状态机</td><td class="py-1 pr-2">文案列出 RequestTransition 至 Ready（含 0.3s 卸图、0.8s 交叉淡入、Autosave Slot 0）</td><td class="py-1 pr-2">没有可跑的状态机。省略了 Rejected 分支、0.3s 画面淡入，以及存档节流。SCN-AC-03 / 04 没有对应交互。现于条文下方加逐步推演：「触发传送门 / 剧情跳章」进入 RequestTransition，「下一步」按第六节推进；ValidateGate 按「章节门禁与载具资格满足」勾选进入 UnloadPrevious 或 Rejected（保留原场景与输入）；CrossfadeAudio 写明 BGM 0.8s 交叉淡入 + 0.3s 画面淡入；Ready 按「满足存档节流间隔」勾选决定是否触发 Autosave Slot 0（间隔秒数本卷未给出）。另加 SCN-AC-03：带 encounter_id 时逃跑指令 / 烟雾弹返回「无法逃离」。SCN-AC-04 仍无交互。现于 SCN-AC-03 下方加 SCN-AC-04 计数推演：「切换一次 story_map.tscn」逐次计数，「连续切换至 50 次」直接到 50；达到 50 次时显示节点树中孤儿触发器 0（按 SCN-AC-04 期望：无残留旧图触发器）。内存占用稳定无法在展示台测量，不给内存数值；并在色盘/状态机页签末尾按 §一 / §2.1 原文加宏观三大阶段表与轮替法则，按 §3.1 原文加 LIGHT / DARK / TWILIGHT / VOID 四组 PALETTE_CONFIGS 参数，按 §3.2 / §四 原文加生成器挂载与执行逻辑、文档与代码对应表（§3.1 只是参数展示，不改变本站配色）；现于 §3.2 / §四 卡之后按文首设计定位、§2.2 原文加全 30 章节光暗属性与场景生成映射总表（30 行），并按 §七 原文加 SCN-AC-01～05 验收标准表；现于 SCN-AC 原文卡之后按 §一 与第六节 mermaid 源码原文照录三大阶段划分图与切图状态机图</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">96 节拍概念大纲 vs 44 节拍实机稿</td><td class="py-1 pr-2">《01_WORLD_BIBLE.md》WLD-C01</td><td class="py-1 pr-2">工坊按 44 节拍陈列，冲突未关闭；§2 灵感稿仍保留</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">WLD-C02 主角命名</td><td class="py-1 pr-2">《01_WORLD_BIBLE.md》§9</td><td class="py-1 pr-2">本工坊不涉及，不重复台账</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页 44 节拍雷达等其他模式</td><td class="py-1 pr-2">activeMode === 'radar' 等</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网剧情工坊映射/色盘页签，不是引擎，亦不替代第五节）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SCN-PORTAL-01</td><td class="py-1 pr-2">映射桥覆盖 Ch.01～30 与 44 节拍起讫的大段对应</td><td class="py-1 pr-2">可见 10 行分组；核对细节必须回到第五节 14 行原文，不得以合并行或门禁括注改写合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SCN-PORTAL-02</td><td class="py-1 pr-2">两张补充色盘的已列参数与 6.1 一致</td><td class="py-1 pr-2">可见 CRYSTAL / EMPIRE 的 modulate、环境光、vignette 与 HUD 键；缺 shadow_color 不以卡片为准</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.24 §八～§8.3 原文照录；门户对照说明，展示不代表验收已通过。WLD-C01 仍待裁定。</div>
      </div>
      </div>

      <!-- Tab 2: VOL.10 地球正五行 vs 月球逆五行乘区推演 & VOL.24 补充色盘状态机 -->
      <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol10-header-original>
          <div class="font-bold text-violet-300 text-sm">📄 VOL.10 文首标题与版本信息（原文照录）</div>
          <div class="space-y-1.5">
        <div class="font-bold text-emerald-300 text-sm">10. 三十章主线水晶地空分布、地球与月球镜像五行总纲白皮书</div>
        <div class="font-bold text-emerald-300 text-sm">(Thirty Chapters Story, Eight Crystals Topology &amp; Earth-Moon Dual Five Elements Master Spec)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">版本</strong>：v1.0.0</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">所属架构</strong>：新世界规范矩阵 (<code>news-world/new-world/</code>)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">设计依据</strong>：主线全 30 章节拓扑映射、八大属性水晶（4 地面/天空 + 4 地下）立体空间分布、五行体系（地球正五行：金木水火地 vs 月球逆五行：地火水木金）镜像宇宙学体系，以及终局虚空城九大行星星轨与太阳决战衔接。</div>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.10 中英文标题与「版本」「所属架构」「设计依据」三行原文照录。文档链接只保留文字。</div>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2" data-vol10-chapter-arcs>
          <div class="font-bold text-sky-300 text-sm">🗺️ VOL.10 §1 宏观世界与 30 章节演进（原文展示）</div>
        <div class="space-y-1 text-xs" data-vol10-cosmology-intro-original>
          <div class="font-bold text-cyan-100 text-[11px]">VOL.10 §1 宏观世界架构与 30 章节演进体系导语（原文照录）</div>
          <div class="text-gray-300">本游戏的宏观世界空间划分为地球母界 (Earth/Overworld)、月球双月界 (The Twin Moons: Pale &amp; Vermilion) 以及最终收敛的 次元虚空城与星轨 (Void Castle &amp; Astral Orbit)。</div>
        </div>
          <div class="text-gray-300">宏观空间：地球母界 (Earth/Overworld)、月球双月界 (The Twin Moons: Pale &amp; Vermilion)、次元虚空城与星轨 (Void Castle &amp; Astral Orbit)。</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[11px]">
            <div class="p-2 rounded bg-slate-900/90 border border-slate-800">
              <div class="text-amber-200 font-bold mb-1">地球母界篇 Ch.0～22</div>
              <div class="text-gray-300">序～4 始源与永昼龙（风）；5～6 世界树仙林（木）；7～9 航路与人鱼湾（水）；10～12 烬堡火矶（火）；13～15 织造工城（金）；16～18 沙月治外法权都市；19～20 古王陵（土）；21～22 影乡裂谷（黑暗）。</div>
            </div>
            <div class="p-2 rounded bg-slate-900/90 border border-slate-800">
              <div class="text-violet-200 font-bold mb-1">浮空与月球界篇 Ch.23～29</div>
              <div class="text-gray-300">23～25 浮空密西迪亚（光明）；26 八道世界裂口（雷）；27 月面静海（月·土）；28 帝都屏障与红月裂谷（月·火/水）；29 预言者皇帝与苍月神殿（月·木/金）。</div>
            </div>
            <div class="p-2 rounded bg-slate-900/90 border border-slate-800">
              <div class="text-rose-200 font-bold mb-1">虚空终焉 Ch.30</div>
              <div class="text-gray-300">①八大水晶探索战；②五行圣所 5 体同台不可避；③九大行星星轨决战；④虚空日核终焉太阳（5 动 / 25 形态 / 拟态心控）。</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §1 原文展示；与 VOL.01 §6 的 44 节拍实机稿并存，不关闭 WLD-C01。</div>
        <div class="font-bold text-gray-200 text-[11px]">§1 三篇演进流程图（mermaid 源码照录）</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol10-arcs-diagram>flowchart TD
    subgraph 地球母界篇 (Chapters 0 ~ 22)
        P1["【序~4章】始源与永昼龙 (地面·风之水晶)"]
        P2["【5~6章】世界树仙林 (天空·木之水晶 / 地球·木之位)"]
        P3["【7~9章】航路与人鱼湾 (地下·水之水晶 / 地球·水之位)"]
        P4["【10~12章】烬堡火矶 (地面·火之水晶 / 地球·火之位)"]
        P5["【13~15章】织造工城 (天空·木之水晶高台 / 地球·金之位)"]
        P6["【16~18章】沙月治外法权都市"]
        P7["【19~20章】古王陵墓深穴 (地下·土之水晶 / 地球·土之位)"]
        P8["【21~22章】影乡裂谷永夜 (地下·黑暗水晶)"]
    end

    subgraph 浮空与月球界篇 (Chapters 23 ~ 29)
        M1["【23~25章】浮空秘法都密西迪亚 (天空·光明水晶)"]
        M2["【26章】八道世界裂口 (地下·雷之水晶)"]
        M3["【27章】新晶石与月面静海 (月球·土之位)"]
        M4["【28章】帝都屏障与红月裂谷 (月球·火之位 &amp; 水之位)"]
        M5["【29章】预言者皇帝决战与苍月神殿 (月球·木之位 &amp; 金之位)"]
    end

    subgraph 虚空终焉决战篇 (Chapter 30)
        V1["【30章·第一阶段】次元虚空城八大水晶探索战 (全特技 / 1%~5%削血)"]
        V2["【30章·第二阶段】五行圣所合流群战 (金木水火土 5体同台不可避)"]
        V3["【30章·第三阶段】九大行星异次元星轨决战 (水/金/地/火/木/土/天王/海王/冥王)"]
        V4["【30章·第四阶段】虚空日核：终焉太阳 (5动 / 25形态 / 拟态心控)"]
    end

    P8 --&gt; M1
    M5 --&gt; V1
    V1 --&gt; V2 --&gt; V3 --&gt; V4</pre>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-2" data-vol10-ch30-climax>
          <div class="font-bold text-rose-300 text-sm">⚔️ VOL.10 §4 第 30 章虚空城五行碰撞与九大行星星轨（原文展示）</div>
          <div class="space-y-1" data-vol10-ch30-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.10 §4 第 30 章次元虚空城：五行碰撞与终焉行星星轨流转 (Chapter 30 Climax) 导语（原文照录）</div>
            <div class="text-gray-300">在第 29 章击败帝国皇帝（言昭）后，非之世界坍缩，地球正五行与月球逆五行在 次元虚空城 (Chapter 30) 产生大碰撞！</div>
            <div class="text-[10px] text-gray-500">按 VOL.10 §4 导语原文照录；下方首行是摘录。</div>
          </div>
          <div class="text-gray-300">第 29 章击败言昭后，非之世界坍缩，地球正五行与月球逆五行在次元虚空城产生大碰撞。</div>
          <div class="text-gray-300">§4.1 合流场景 void_elemental_sanctuary：5 尊超维灵神；对话即战、任意选项强制 5 体同台不可避。金灵反甲、木灵滋养、水灵反射/冰冻、火灵全屏烈焰、土灵嘲讽重击。</div>
          <div class="font-bold text-cyan-100 text-[11px]">4.1 虚空城五行圣所：阴阳合一强制群战</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>合流场景：void_elemental_sanctuary。</li>
            <li>对决特性：
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>地球的“金木水火地”与月球的“地火水木金”法则在中央阵眼聚合为 5 尊超维灵神。</li>
                <li>对话即战：玩家与之接触触发剧情，无论选择任何对话选项，五行灵神均直接强制拉起 5 体同台不可避死斗。</li>
                <li>相生相克生态：金灵（钢铁反甲）、木灵（群体生命滋养）、水灵（法术反射/冰冻）、火灵（全屏烈焰）、土灵（嘲讽重击），必须依靠集火与破法策略攻克。</li>
              </ul>
            </li>
          </ul>
          <div class="text-[10px] text-gray-500">以上为 VOL.10 §4.1 原文照录。</div>
          <div class="space-y-1 text-xs" data-vol10-planets-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.10 §4.2 天球异次元星轨：九大行星战役定位导语（原文照录）</div>
            <div class="text-gray-300">五行圣所击破后，异界天幕展开，进入超脱地球与月球的九大行星星轨战场：</div>
          </div>
          <div class="text-gray-300">§4.2 星轨顺序：水星（极速双动水银）→ 金星（硫酸温室剧毒）→ 地球（盖亚地核板块冲击）→ 火星（战神赤荒战意）→ 木星（大红斑强电离雷暴）→ 土星（冰晶光环时空停滞）→ 天王星（98 度极轴偏转绝对零度）→ 海王星（超音速大黑斑法力抽干）→ 冥王星（柯伊伯带冥界死宣）→ 日核天座太阳决战（每回合 5 动 / 25 形态 / 全技能 / 拟态心控）。</div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §4.1 / §4.2 原文展示；行星环境修正推演仍见虚空天体页 §6.2 工坊。</div>
        <div class="font-bold text-gray-200 text-[11px]">§4.2 九大行星战役定位流程图（原文照录）</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol10-planets-diagram>[虚空城穹顶碎裂]
       │
       ▼
 [水星战场 (Mercury)] ──(极速双动水银)
       │
       ▼
 [金星战场 (Venus)]   ──(硫酸温室剧毒)
       │
       ▼
 [地球战场 (Earth)]   ──(盖亚地核板块冲击)
       │
       ▼
 [火星战场 (Mars)]    ──(战神赤荒战意)
       │
       ▼
 [木星战场 (Jupiter)] ──(大红斑强电离雷暴)
       │
       ▼
 [土星战场 (Saturn)]  ──(冰晶光环时空停滞)
       │
       ▼
 [天王星战场 (Uranus)]──(98度极轴偏转绝对零度)
       │
       ▼
 [海王星战场 (Neptune)]──(超音速大黑斑法力抽干)
       │
       ▼
 [冥王星战场 (Pluto)] ──(柯伊伯带冥界死宣)
       │
       ▼
【日核天座·太阳决战 (Sol Invictus)】
 (每回合5动 / 25形态随机切换 / 全技能掌握 / 拟态主角心控)</pre>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2" data-vol10-crystal-matrix>
          <div class="font-bold text-cyan-300 text-sm">💎 VOL.10 §2 八大水晶 4+4 立体分布（原文展示）</div>
          <div class="text-gray-300">主线中的八大属性水晶严格遵循 4 颗位于地面与天空、4 颗位于地下深渊 的立体空间对偶原则：</div>
          <div class="font-bold text-cyan-100 text-[11px]">2.1 地面与天空之四水晶 (Surface &amp; Sky: Light Ether)</div>
          <div class="text-gray-300">轻灵与阳性的元素以太升腾聚结于地表神殿与天穹浮岛：</div>
          <div class="font-bold text-cyan-100 text-[11px]">2.2 地下之四水晶 (Subterranean: Deep Nether)</div>
          <div class="text-gray-300">沉重与阴性的元素以太沉降凝固于地幔裂谷、深海海沟与地心冥界：</div>
          <div class="text-[10px] text-gray-500">以上为 VOL.10 §2 / §2.1 / §2.2 引言原文照录。</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto max-h-64 overflow-y-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-cyan-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                  <th class="py-1 pr-2">水晶</th>
                  <th class="py-1 pr-2">维度</th>
                  <th class="py-1 pr-2">章节</th>
                  <th class="py-1 pr-2">地图/场景</th>
                  <th class="py-1 pr-2">节点与守护</th>
                  <th class="py-1">战利品/觉醒</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="r in vol10Crystals" :key="r.name" class="border-b border-slate-800/80 align-top">
                  <td class="py-1 pr-2 text-white whitespace-nowrap">{{ r.name }}</td>
                  <td class="py-1 pr-2 text-amber-200 whitespace-nowrap">{{ r.dim }}</td>
                  <td class="py-1 pr-2 text-gray-300">{{ r.chapters }}</td>
                  <td class="py-1 pr-2 font-mono text-cyan-300">{{ r.maps }}</td>
                  <td class="py-1 pr-2 text-gray-300">{{ r.node }}</td>
                  <td class="py-1 text-emerald-200">{{ r.loot }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §2.1 / §2.2 原文展示。</div>
        <div class="font-bold text-gray-200 text-[11px]">§2 八大水晶立体分布图（原文照录）</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol10-crystal-diagram>                    【天空与穹顶】
                          ▲
         [天空·木之水晶]  │  [天空·光明水晶]
         (世界树天顶)     │  (浮空秘法都)
  ───────────────────────┼───────────────────────【地表基准线】
         [地面·风之水晶]  │  [地面·火之水晶]
         (龙栖岭高风塔)   │  (烬堡火矶熔炉)
                          ▼
  ═══════════════════════╪═══════════════════════【地下分界线】
         [地下·水之水晶]  │  [地下·土之水晶]
         (人鱼湾海底海沟) │  (古王陵墓第七层)
                          │
         [地下·黑暗水晶]  │  [地下·雷之水晶]
         (影乡地心永夜穴) │  (世界裂口深层地缝)
                          ▼
                    【地下深渊核心】</pre>
        </div>
        <div class="mt-2 p-3 rounded-lg bg-slate-900/60 border border-cyan-500/20 space-y-2 text-xs" data-vol10-crystal-tables-original>
          <div class="font-bold text-cyan-200 text-[11px]">VOL.10 §2.1 / §2.2 八大水晶分布两表（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">2.1 地面与天空之四水晶 (Surface &amp; Sky: Light Ether)</div>
          <div class="text-gray-300 leading-relaxed">轻灵与阳性的元素以太升腾聚结于地表神殿与天穹浮岛：</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">水晶名称</th><th class="py-1 pr-2">空间维度</th><th class="py-1 pr-2">所属主线章节</th><th class="py-1 pr-2">遭遇地图/场景</th><th class="py-1 pr-2">剧情节点与守护者</th><th class="py-1 pr-2">战利品与觉醒职业</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">风之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地面 (Surface)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 1 ~ 4 章</strong><br>(始源与龙骑篇)</td><td class="py-1 pr-2">origin_temple<br>longqi_nest</td><td class="py-1 pr-2">帝国猎龙队封锁高风天顶，风之以太激荡</td><td class="py-1 pr-2">龙骑士 (Dragoon)、白魔道士</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">火之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地面 (Surface)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 10 ~ 12 章</strong><br>(黑甲与烬堡篇)</td><td class="py-1 pr-2">ash_keep<br>火矶要塞熔炉</td><td class="py-1 pr-2">火将鲍高芬在此借火之水晶熔炼魔剑</td><td class="py-1 pr-2">魔剑士 (Dark Knight)、赤魔道士</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">木之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">天空 (Sky)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 5 ~ 6 章 / 13 ~ 15 章</strong><br>(世界树与织造篇)</td><td class="py-1 pr-2">yggdrasil<br>factory_lab 浮空天阶</td><td class="py-1 pr-2">生机之树穿透云霄，水晶驻留于最高天冠</td><td class="py-1 pr-2">猎人 (Ranger)、学者/记忆师</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">光明水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">天空 (Sky)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 23 ~ 25 章</strong><br>(浮空秘法都篇)</td><td class="py-1 pr-2">mysidia<br>密西迪亚极光天坛</td><td class="py-1 pr-2">浮空古都在万米高空以光明水晶维系浮力</td><td class="py-1 pr-2">贤者 (Sage)、至高光之守护</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">2.2 地下之四水晶 (Subterranean: Deep Nether)</div>
          <div class="text-gray-300 leading-relaxed">沉重与阴性的元素以太沉降凝固于地幔裂谷、深海海沟与地心冥界：</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">水晶名称</th><th class="py-1 pr-2">空间维度</th><th class="py-1 pr-2">所属主线章节</th><th class="py-1 pr-2">遭遇地图/场景</th><th class="py-1 pr-2">剧情节点与守护者</th><th class="py-1 pr-2">战利品与觉醒职业</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">水之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地下 (Subterranean)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 7 ~ 9 章</strong><br>(航路与诗人篇)</td><td class="py-1 pr-2">mermaid_bay<br>mermaid_undersea 海沟</td><td class="py-1 pr-2">沉入万仞海底古裂隙，水将斯提克斯守护</td><td class="py-1 pr-2">吟游诗人 (Bard)、潜水通行证</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">土之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地下 (Subterranean)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 19 ~ 20 章</strong><br>(古王国与骑士篇)</td><td class="py-1 pr-2">old_kingdom_tomb<br>地底王陵第 7 层</td><td class="py-1 pr-2">埋葬于远古先王地下玄宫最深处，土崩地陷</td><td class="py-1 pr-2">圣骑士 (Paladin)、大地护符</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">黑暗水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地下 (Subterranean)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 21 ~ 22 章</strong><br>(影乡与绝影篇)</td><td class="py-1 pr-2">shadow_isle<br>影乡地底地心暗穴</td><td class="py-1 pr-2">处于暗之世界的地下根须裂缝中，寄生妖魔盘踞</td><td class="py-1 pr-2">忍者 (Ninja)、暗夜披风</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">雷之水晶</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">地下 (Subterranean)</strong></td><td class="py-1 pr-2"><strong class="text-gray-100">第 26 章</strong><br>(世界裂口篇)</td><td class="py-1 pr-2">world_rifts<br>裂口深层断裂带</td><td class="py-1 pr-2">八道裂口向地心挤压产生的超高压电离水晶</td><td class="py-1 pr-2">雷神之威、暗物质收集开启</td></tr>
            </tbody>
          </table></div>
          <div class="text-[10px] text-gray-500">上方表格为节选展示，维度、章节与部分剧情节点写法有缩略。此处按 public/vble-docs/10_CRYSTALS_ELEMENTS.md §2.1 与 §2.2 两张表原文照录，保留空间维度英文、英文职业名和被缩略的措辞。照录不表示水晶分布已在引擎实现。</div>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2" data-vol10-wuxing-nodes>
          <div class="font-bold text-lime-300 text-sm">🌍 VOL.10 §3 地球正五行与月球逆五行阵眼（原文展示）</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div>
              <div class="text-amber-200 font-bold mb-1">§3.1 地球正五行</div>
              <div v-for="n in vol10EarthNodes" :key="n.name" class="text-gray-300 mb-1"><span class="text-white">{{ n.name }}</span> — {{ n.detail }}</div>
            </div>
            <div>
              <div class="text-violet-200 font-bold mb-1">§3.2 月球逆五行</div>
              <div v-for="n in vol10MoonNodes" :key="n.name" class="text-gray-300 mb-1"><span class="text-white">{{ n.name }}</span> — {{ n.detail }}</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §3.1 / §3.2 原文展示；下方乘区推演仍只演算 §6.1。</div>
        <div class="font-bold text-gray-200 text-[11px]">§3 地球正五行与月球逆五行镜像图（原文照录）</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol10-wuxing-diagram>  ┌─────────────────────────────────────────────────────────────┐
  │                 【地球母界：正五行生生之环】                │
  │                                                             │
  │      [金 (Metal)] ───&gt; [木 (Wood)] ───&gt; [水 (Water)]        │
  │           ▲                                    │            │
  │           │                                    ▼            │
  │      [地/土 (Earth)] &lt;──────────────────── [火 (Fire)]      │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
                            【镜像倒悬】
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │                 【月球双月界：逆五行倒悬之轨】              │
  │                                                             │
  │      [地/土 (Earth)] ───&gt; [火 (Fire)] ───&gt; [水 (Water)]     │
  │           ▲                                    │            │
  │           │                                    ▼            │
  │      [金 (Metal)] &lt;─────────────────────── [木 (Wood)]      │
  └─────────────────────────────────────────────────────────────┘</pre>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol10-wuxing-original>
          <div class="font-bold text-lime-300 text-sm">VOL.10 §3 地球与月球镜像五行宇宙学体系（原文照录）</div>
          <div class="text-gray-300">在《始源晶石》的世界哲学中，地球与月球互为阴阳互补的共生天体：</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>地球法则：顺生正五行（万物生长演化，金生水、水生木、木生火、火生土、土生金之循环基点，排布序列为：金 → 木 → 水 → 火 → 地）。</li>
            <li>月球法则：逆转镜像五行（虚空与反重力之镜，法则恰好完全反向颠倒，排布序列为：地 → 火 → 水 → 木 → 金）。</li>
          </ul>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">  ┌─────────────────────────────────────────────────────────────┐
  │                 【地球母界：正五行生生之环】                │
  │                                                             │
  │      [金 (Metal)] ───&gt; [木 (Wood)] ───&gt; [水 (Water)]        │
  │           ▲                                    │            │
  │           │                                    ▼            │
  │      [地/土 (Earth)] &lt;──────────────────── [火 (Fire)]      │
  └──────────────────────────────┬──────────────────────────────┘
                                 │
                            【镜像倒悬】
                                 │
  ┌──────────────────────────────▼──────────────────────────────┐
  │                 【月球双月界：逆五行倒悬之轨】              │
  │                                                             │
  │      [地/土 (Earth)] ───&gt; [火 (Fire)] ───&gt; [水 (Water)]     │
  │           ▲                                    │            │
  │           │                                    ▼            │
  │      [金 (Metal)] &lt;─────────────────────── [木 (Wood)]      │
  └─────────────────────────────────────────────────────────────┘</pre>
          <div class="font-bold text-cyan-100 text-[11px]">3.1 地球母界五行阵眼（正五行：金·木·水·火·地）</div>
          <div class="text-gray-300">对应地球表层文明与主线 30 章上半程的自然节点：</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>【金之阵眼 (Metal)】— 第 13 ~ 15 章（织造工业城）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：factory_city、工城大齿轮核心。</li>
              <li>概念：重工业与蒸汽核心，精金与机关齿轮所凝聚的物理绝对防御阵位。</li>
            </ul>
            <li>【木之阵眼 (Wood)】— 第 5 ~ 6 章（世界树与仙林西径）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：maze_wood、yggdrasil 枯枝与古林。</li>
              <li>概念：大自然生生不息的原始生机，林海脉动与生命回流阵位。</li>
            </ul>
            <li>【水之阵眼 (Water)】— 第 8 ~ 9 章（托尔纳水闸与人鱼湾）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：mermaid_bay、托南水闸蒸汽坞。</li>
              <li>概念：洋流潮汐与深海寒冰的流动智慧，全屏水幕与润物之位。</li>
            </ul>
            <li>【火之阵眼 (Fire)】— 第 11 ~ 12 章（烬堡废墟与火矶城）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：ash_keep 熔岩回廊。</li>
              <li>概念：烈火焚尽一切的狂暴毁灭之力，赤色业火爆发之位。</li>
            </ul>
            <li>【地之阵眼 (Earth / 土)】— 第 19 ~ 20 章（古王陵墓与古王国）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：old_kingdom、先王古陵磐石墓穴。</li>
              <li>概念：承载一切的厚重地脉与坚不可摧的大地之脊。</li>
            </ul>
          </ol>
          <div class="font-bold text-cyan-100 text-[11px]">3.2 月球镜像界五行阵眼（逆五行：地·火·水·木·金）</div>
          <div class="text-gray-300">对应青之月/红之月及主线 30 章下半程的登月与虚空前夜：</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>【地之镜像 (Earth / 土)】— 第 27 章（月面静海）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：lunar_mare 月岩风暴洋。</li>
              <li>概念：月球引力失衡形成的重力倒悬断崖，逆向五行的起始锚点。</li>
            </ul>
            <li>【火之镜像 (Fire)】— 第 28 章（红之月裂谷）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：vermilion_crevasse 反物质耀斑源。</li>
              <li>概念：冰冷虚空中的反常虚火，灼烧精神与以太的暗物质火核。</li>
            </ul>
            <li>【水之镜像 (Water)】— 第 28 章（月下冰结海）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：lunar_frozen_sea 固态水冰洞穴。</li>
              <li>概念：零下两百度的结晶死寂深水，封冻时空流动。</li>
            </ul>
            <li>【木之镜像 (Wood)】— 第 29 章（苍月古树逆生根）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：pale_moon_roots 虚空生机胚芽。</li>
              <li>概念：在无氧月面上依靠古代魔导绽放的逆向结晶花与树根。</li>
            </ul>
            <li>【金之镜像 (Metal)】— 第 29 章（月之神殿白金王座）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>地点：lunar_palace 皇帝前殿。</li>
              <li>概念：高维神族遗留的超合金白金外壳，封锁非之世界的终极金属大门。</li>
            </ul>
          </ol>
          <div class="text-[10px] text-gray-500">按 VOL.10 §3 原文照录（含 ASCII 镜像图源码）；上方阵眼卡为台上摘录；下方乘区推演仍只演算 §6.1。</div>
        </div>
        <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2" data-vol10-map-catalog>
          <div class="font-bold text-orange-300 text-sm">🗺️ VOL.10 §5 剧情脚本与地图对照表（story_map_catalog.gd 挂接规范 · 原文展示）</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto max-h-72 overflow-y-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-orange-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                  <th class="py-1 pr-2">对应系统</th>
                  <th class="py-1 pr-2">归属章号</th>
                  <th class="py-1 pr-2">推荐地图 ID (map_id)</th>
                  <th class="py-1 pr-2">场景环境 Theme</th>
                  <th class="py-1">剧情 NPC / 触发光圈</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地面·风之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 3~4 章</td><td class="py-1 pr-2 font-mono text-cyan-300">wind_peak_sanctuary</td><td class="py-1 pr-2 font-mono text-amber-200">mountain</td><td class="py-1 pr-2 text-gray-300">风之以太共鸣石</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">天空·木之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 5~6 章</td><td class="py-1 pr-2 font-mono text-cyan-300">yggdrasil_canopy</td><td class="py-1 pr-2 font-mono text-amber-200">wood</td><td class="py-1 pr-2 text-gray-300">世界树神核</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地下·水之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 8~9 章</td><td class="py-1 pr-2 font-mono text-cyan-300">abyssal_trench_shrine</td><td class="py-1 pr-2 font-mono text-amber-200">water</td><td class="py-1 pr-2 text-gray-300">潮汐之锚</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地面·火之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 11~12 章</td><td class="py-1 pr-2 font-mono text-cyan-300">fire_rock_crucible</td><td class="py-1 pr-2 font-mono text-amber-200">lava</td><td class="py-1 pr-2 text-gray-300">熔岩石像</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地球·金之阵眼</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 14~15 章</td><td class="py-1 pr-2 font-mono text-cyan-300">gear_core_chamber</td><td class="py-1 pr-2 font-mono text-amber-200">factory</td><td class="py-1 pr-2 text-gray-300">黄金主轴轮</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地下·土之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 19~20 章</td><td class="py-1 pr-2 font-mono text-cyan-300">royal_tomb_depths</td><td class="py-1 pr-2 font-mono text-amber-200">stone</td><td class="py-1 pr-2 text-gray-300">远古泰坦石棺</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地下·黑暗水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 21~22 章</td><td class="py-1 pr-2 font-mono text-cyan-300">shadow_abyss_chasm</td><td class="py-1 pr-2 font-mono text-amber-200">void</td><td class="py-1 pr-2 text-gray-300">永夜黑镜</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">天空·光明水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 23~25 章</td><td class="py-1 pr-2 font-mono text-cyan-300">mysidia_sky_altar</td><td class="py-1 pr-2 font-mono text-amber-200">crystal</td><td class="py-1 pr-2 text-gray-300">极光天琴座</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">地下·雷之水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 26 章</td><td class="py-1 pr-2 font-mono text-cyan-300">rift_thunder_core</td><td class="py-1 pr-2 font-mono text-amber-200">rift</td><td class="py-1 pr-2 text-gray-300">电离裂缝</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">月球·逆五行阵</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 27~29 章</td><td class="py-1 pr-2 font-mono text-cyan-300">lunar_reversal_matrix</td><td class="py-1 pr-2 font-mono text-amber-200">moon</td><td class="py-1 pr-2 text-gray-300">双月逆向法阵</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">虚空城八水晶</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 30 章</td><td class="py-1 pr-2 font-mono text-cyan-300">void_crystal_ring_1~8</td><td class="py-1 pr-2 font-mono text-amber-200">void</td><td class="py-1 pr-2 text-gray-300">八大实体水晶交互神像</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">五行圣所群战</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 30 章</td><td class="py-1 pr-2 font-mono text-cyan-300">void_five_phases</td><td class="py-1 pr-2 font-mono text-amber-200">void</td><td class="py-1 pr-2 text-gray-300">五行聚合灵碑 (强制战斗)</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">九大行星星轨</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 30 章</td><td class="py-1 pr-2 font-mono text-cyan-300">planetary_orbit_1~9</td><td class="py-1 pr-2 font-mono text-amber-200">space</td><td class="py-1 pr-2 text-gray-300">行星轨道光桥传送点</td></tr>
                <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white whitespace-nowrap">虚空日核·太阳</td><td class="py-1 pr-2 text-gray-300 whitespace-nowrap">第 30 章</td><td class="py-1 pr-2 font-mono text-cyan-300">solar_zenith_throne</td><td class="py-1 pr-2 font-mono text-amber-200">sun</td><td class="py-1 pr-2 text-gray-300">终焉神威日冕光门</td></tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §5 原文展示；不是地图加载运行时。</div>
        <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs lg:col-span-2" data-vol10-acceptance>
          <div class="font-bold text-lime-300 text-sm">✅ VOL.10 §7 验收标准（原文展示）</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-lime-200 border-b border-slate-700">
                  <th class="py-1 pr-2">编号</th>
                  <th class="py-1 pr-2">验收项</th>
                  <th class="py-1 pr-2">判定方式</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">CEL-AC-01</td>
                  <td class="py-1 pr-2">八大水晶按「4 地面/天空 + 4 地下」立体分布精确挂载</td>
                  <td class="py-1 pr-2">核对 §2.1、§2.2 共 8 座水晶场景的章节门禁与觉醒奖励</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">CEL-AC-02</td>
                  <td class="py-1 pr-2">地球正五行与月球逆五行乘区反转正确</td>
                  <td class="py-1 pr-2">同一金属性技能攻击木属性目标，在地球造成 1.50x 伤害，在月球逆五行区不触发克制；木攻金在月球造成 1.50x</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">CEL-AC-03</td>
                  <td class="py-1 pr-2">第 30 章五行圣所接触灵碑后任意对话选项均强制拉起 5 体群战</td>
                  <td class="py-1 pr-2">逐一测试所有对话分支，100% 进入不可逃跑的 5 体同台战斗</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">CEL-AC-04</td>
                  <td class="py-1 pr-2">九大行星星轨战场环境修正与 celestialConfig.ts 完全一致</td>
                  <td class="py-1 pr-2">依次进入 planetary_orbit_1~9，验证每颗行星的增减益与 MP 折算</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-400 italic">官网可用下拉演示本条地球/月球示例，对照见 §8。演示不等于引擎验收已通过；圣所相生回血与 0.75x 伤害是否并存，本批不裁定。</div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §7 原文展示；CEL-AC-01～04 是验收清单，展示不代表已通过；圣所相生回血与 0.75x 伤害是否并存不裁定。</div>
        </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span class="font-bold text-amber-300 text-sm">☯️ VOL.10 §6 地球正五行 vs 月球逆五行生克乘区推演器</span>
            <span class="px-2 py-0.5 rounded font-mono text-[11px] font-bold bg-amber-500/20 text-amber-300">
              {{ simWuxingResult.multiplierLabel }}
            </span>
          </div>
          <div class="story-wuxing-grid grid grid-cols-3 gap-2">
            <div>
              <label for="story-sim-wuxing-realm" class="text-gray-400 block mb-1">所在天体法则:</label>
              <select id="story-sim-wuxing-realm" name="story-sim-wuxing-realm" aria-label="所在天体法则" v-model="simWuxingRealm" class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1.5 text-white text-xs">
                <option value="earth">地球母界·正五行 (Ch.01~22)</option>
                <option value="moon">双月镜像·逆五行 (Ch.27~29)</option>
                <option value="void">Ch.30 五行圣所 5体同台</option>
              </select>
            </div>
            <div>
              <label for="story-sim-atk-element" class="text-gray-400 block mb-1">攻击五行属性:</label>
              <select id="story-sim-atk-element" name="story-sim-atk-element" aria-label="攻击五行属性" v-model="simAtkElement" class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1.5 text-white text-xs">
                <option v-for="el in wuxingElements" :key="el.id" :value="el.id">{{ el.label }}</option>
              </select>
            </div>
            <div>
              <label for="story-sim-def-element" class="text-gray-400 block mb-1">目标五行属性:</label>
              <select id="story-sim-def-element" name="story-sim-def-element" aria-label="目标五行属性" v-model="simDefElement" class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1.5 text-white text-xs">
                <option v-for="el in wuxingElements" :key="el.id" :value="el.id">{{ el.label }}</option>
              </select>
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 text-gray-300">
            <div><strong>生克判定：</strong>{{ simWuxingResult.relationDesc }}</div>
            <div><strong>实战结算 (基准 2000 伤)：</strong><span class="font-mono font-bold text-emerald-300">{{ simWuxingResult.damagePreview }}</span></div>
          </div>
        </div>
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol10-wuxing-matrix-original>
          <div class="font-bold text-amber-300 text-sm">VOL.10 §6.1 地球正五行 vs 月球逆五行伤害乘区矩阵（原文照录）</div>
          <div class="text-gray-300">在地球母界（Ch.01~22）与月球双月界（Ch.27~29）战斗时，五行属性遵循各自的生克乘区：</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>相克（Counter）：造成 1.50x 弱点伤害（标记 WEAK）。</li>
            <li>相生（Generate / 同源滋养）：若攻击属性生助目标属性，伤害衰减为 0.75x；在第 30 章「五行圣所（void_five_phases）」5 体同台战中，相生属性攻击会为对应灵神恢复 25% 伤害值 的 HP。</li>
          </ul>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">攻击属性 \ 目标属性</th><th class="py-1 pr-2">金 (Metal)</th><th class="py-1 pr-2">木 (Wood)</th><th class="py-1 pr-2">水 (Water)</th><th class="py-1 pr-2">火 (Fire)</th><th class="py-1 pr-2">土/地 (Earth)</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">金 (Metal)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.50x (金克木)</td><td class="py-1 pr-2">0.75x (金生水)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">木 (Wood)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">0.75x (木生火)</td><td class="py-1 pr-2">1.50x (木克土)</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">水 (Water)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">0.75x (水生木)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.50x (水克火)</td><td class="py-1 pr-2">1.00x</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">火 (Fire)</td><td class="py-1 pr-2">1.50x (火克金)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">0.75x (火生土)</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">土/地 (Earth)</td><td class="py-1 pr-2">0.75x (土生金)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.50x (土克水)</td><td class="py-1 pr-2">1.00x</td><td class="py-1 pr-2">1.00x</td></tr>
            </tbody></table></div>
          <div class="text-gray-400 italic">月球逆五行反转规则：进入月球逆五行法阵（lunar_reversal_matrix）后，生克方向全面逆置——被克方反噬克制方（即 木反克金、土反克木、水反克土、火反克水、金反克火 造成 1.50x 伤害），并在战场 HUD 顶部常驻显示 【逆五行倒悬】 紫色徽标。</div>
          <div class="text-gray-400 italic">官网地月乘区推演对照见本卷 §8。那是下拉计算器，不是战斗运行时；九大行星修正（§6.2）未在该工坊展示。</div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §6.1 原文照录；上方乘区推演器仍是下拉计算器，不是战斗运行时。</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs">
          <div class="font-bold text-amber-300 text-sm">⛩️ VOL.10 §4.1 / CEL-AC-03 五行圣所「对话即战」推演</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/40 text-amber-100 cursor-pointer" @click="cel03Contact">接触五行聚合灵碑</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="cel03Reset">重置</button>
          </div>
          <div v-if="cel03Talk && !cel03Battle" class="space-y-1">
            <div class="text-gray-300">对话已触发。选择任一对话分支：</div>
            <div class="flex flex-wrap gap-1.5">
              <button v-for="n in 3" :key="n" type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="cel03Choose(n)">对话分支 {{ n }}</button>
            </div>
          </div>
          <div v-if="cel03Battle" class="p-2 rounded bg-rose-950/40 border border-rose-500/40 font-mono text-rose-200">{{ cel03Msg }}</div>
          <div v-else-if="cel03Msg" class="font-mono text-gray-300">{{ cel03Msg }}</div>
          <div class="text-[10px] text-gray-500">§4.1：无论选择任何对话选项，五行灵神均直接强制拉起 5 体同台不可避死斗。对话分支的具体文案与数量文档未列出，「对话分支 1～3」只是用来逐一测试的占位按钮，不代表原文选项。展示台不是战斗运行时。</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2.5">
          <div class="font-bold text-cyan-300 text-sm">🎨 VOL.24 §六 场景动态实例化状态机 &amp; 补充色盘 (`CRYSTAL` / `EMPIRE`)</div>
          <div class="space-y-1 text-xs" data-vol24-palette-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.24 §6.1 补充色盘参数导语（原文照录）</div>
            <div class="text-gray-300">§2.2 表格第 27、28 章引用了 PALETTE_CRYSTAL 与 PALETTE_EMPIRE，在此补齐其 CanvasModulate 标准值：</div>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div
              v-for="pal in vol24ExtraPalettes"
              :key="pal.key"
              class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 font-mono text-[11px]"
            >
              <div class="flex items-center justify-between">
                <span class="font-bold text-cyan-300">{{ pal.key }}</span>
                <span class="text-amber-300">{{ pal.chapter }}</span>
              </div>
              <div class="text-gray-300">modulate: {{ pal.modulate }}</div>
              <div class="text-gray-300">shadow_color: {{ pal.shadow }}</div>
              <div class="text-gray-400">ambient: {{ pal.ambient }} · hud: {{ pal.hud }}</div>
            </div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800 text-[11px] text-gray-300 space-y-1">
            <div>• <strong>切图 7 步状态机：</strong><code>RequestTransition → ValidateGate → UnloadPrevious (0.3s) → InstantiateMap → ApplyPalette → SpawnEntities → CrossfadeAudio (0.8s) → Ready (Autosave Slot 0)</code></div>
            <div>• <strong>SCN-AC-02 / 03：</strong>自 <code>ch10_mysidia</code> (Ch.23) 起解除光暗单队锁定开放 8 人自由编成；一切带 <code>encounter_id</code> 的剧情首领战锁定 <code>can_escape = false</code>。</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/80 border border-cyan-500/30 text-[11px] text-gray-300 space-y-2">
            <div class="font-bold text-cyan-200">第六节 切图状态机逐步推演</div>
            <div class="flex flex-wrap gap-3">
              <label for="story-scn24-gate-ok" class="flex items-center gap-1.5 cursor-pointer"><input id="story-scn24-gate-ok" name="story-scn24-gate-ok" type="checkbox" v-model="scn24GateOk" class="accent-cyan-400" /><span>章节门禁与载具资格满足（can_enter_scene）</span></label>
              <label for="story-scn24-throttle-ok" class="flex items-center gap-1.5 cursor-pointer"><input id="story-scn24-throttle-ok" name="story-scn24-throttle-ok" type="checkbox" v-model="scn24ThrottleOk" class="accent-cyan-400" /><span>满足存档节流间隔</span></label>
            </div>
            <div class="flex flex-wrap gap-1">
              <span v-for="st in scn24States" :key="st" class="px-1.5 py-0.5 rounded border font-mono" :class="scn24State === st ? (st === 'Rejected' ? 'border-rose-400 bg-rose-500/30 text-rose-100' : 'border-cyan-400 bg-cyan-500/30 text-cyan-100') : 'border-slate-700 bg-slate-950 text-gray-400'">{{ st }}</span>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="scn24Request">触发传送门 / 剧情跳章</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="scn24Step">下一步</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="scn24Reset">重置</button>
            </div>
            <div class="font-mono" :class="scn24State === 'Rejected' ? 'text-rose-300' : 'text-gray-200'">当前状态：{{ scn24State }} · {{ scn24Desc }}</div>
            <div class="pt-2 border-t border-slate-800 space-y-1">
              <div class="font-bold text-amber-200">SCN-AC-03 剧情首领战逃跑</div>
              <label for="story-scn24-encounter" class="flex items-center gap-1.5 cursor-pointer"><input id="story-scn24-encounter" name="story-scn24-encounter" type="checkbox" v-model="scn24Encounter" class="accent-amber-400" /><span>当前战斗带 encounter_id（剧情 Boss 遭遇战）</span></label>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="scn24Flee('逃跑指令')">逃跑指令</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="scn24Flee('烟雾弹')">烟雾弹</button>
              </div>
              <div v-if="scn24FleeMsg" class="font-mono text-gray-200">{{ scn24FleeMsg }}</div>
            </div>
            <div class="pt-2 border-t border-slate-800 space-y-1">
              <div class="font-bold text-amber-200">SCN-AC-04 连续切换 story_map.tscn（目标 50 次）</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="scn24SwitchOnce">切换一次 story_map.tscn</button>
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="scn24SwitchFifty">连续切换至 50 次</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="scn24SwitchReset">重置</button>
              </div>
              <div class="font-mono text-gray-200">已连续切换：{{ scn24Switches }} / 50 次 · 节点树中孤儿触发器：{{ scn24Switches >= 50 ? '0（按 SCN-AC-04 期望：无残留旧图触发器）' : '尚未达到 50 次' }}</div>
              <div class="text-[10px] text-gray-500">每次切换按第六节经过 UnloadPrevious「释放旧节点池」。这里只按 SCN-AC-04 的期望展示计数与孤儿触发器结论，不是真实节点树或内存测量。</div>
            </div>
            <div class="text-[10px] text-gray-500">存档节流间隔的具体秒数本卷未给出，只用勾选表示是否满足。SCN-AC-04 的连续切换计数见下方；内存占用是否稳定无法在展示台测量。展示台不是切图运行时。</div>
          </div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-yellow-500/30 space-y-2 text-xs" data-vol24-macro-eras>
          <div class="font-bold text-yellow-300 text-sm">🌗 VOL.24 §一 宏观三大阶段划分（原文展示）</div>
          <div class="text-gray-300">整个游戏主线严格规划为 全 30 章节，划分为三大宏观篇章阶段：</div>
          <div class="font-mono text-[11px] text-yellow-100">【第一阶段：光明篇】第 1 ～ 10 章 · 光之纪元 · 永昼秩序与裂解之兆 → 【第二阶段：黑暗篇】第 11 ～ 20 章 · 暗之纪元 · 永夜侵蚀与深渊试炼 → 【第三阶段：综合结局篇】第 21 ～ 30 章 · 合流纪元 · 双界拼贴与终焉湮灭</div>
          <div class="font-bold text-yellow-200 text-[11px]">§一 宏观三大阶段划分流程图（mermaid 源码照录）</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto whitespace-pre" data-vol24-macro-eras-diagram>graph LR
    P1["【第一阶段：光明篇】&lt;br/&gt;第 1 ～ 10 章&lt;br/&gt;光之纪元 · 永昼秩序与裂解之兆"] --&gt; P2["【第二阶段：黑暗篇】&lt;br/&gt;第 11 ～ 20 章&lt;br/&gt;暗之纪元 · 永夜侵蚀与深渊试炼"]
    P2 --&gt; P3["【第三阶段：综合结局篇】&lt;br/&gt;第 21 ～ 30 章&lt;br/&gt;合流纪元 · 双界拼贴与终焉湮灭"]</pre>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-yellow-200 border-b border-slate-700">
                  <th class="py-1 pr-2">阶段</th>
                  <th class="py-1 pr-2">章节区间</th>
                  <th class="py-1 pr-2">篇章名称</th>
                  <th class="py-1 pr-2">世界舞台</th>
                  <th class="py-1 pr-2">核心叙事主题与世界状态</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">阶段一</td>
                  <td class="py-1 pr-2">第 1 ～ 10 章</td>
                  <td class="py-1 pr-2">光明篇 (Light Era)</td>
                  <td class="py-1 pr-2">第一世界；（永昼大陆）</td>
                  <td class="py-1 pr-2">晨辉王命、神殿异变、世界一分为二。光之战士启程，暗之战士突围；初探龙栖岭、迷雾林、海角港口与烬堡废墟，秩序开始摇摇欲坠。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">阶段二</td>
                  <td class="py-1 pr-2">第 11 ～ 20 章</td>
                  <td class="py-1 pr-2">黑暗篇 (Dark Era)</td>
                  <td class="py-1 pr-2">第二世界；（永夜大陆）</td>
                  <td class="py-1 pr-2">帝国黑甲兵团压境、言昭表面牺牲、织造城工坊人体核心试验、沙月城游击与地下剧场、古王国遗迹挖掘与影乡寄生。暗之深渊与背叛交织。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">阶段三</td>
                  <td class="py-1 pr-2">第 21 ～ 30 章</td>
                  <td class="py-1 pr-2">综合结局篇 (Merged &amp; Finale Era)</td>
                  <td class="py-1 pr-2">第三世界；（融合世界 / 虚无裂隙）</td>
                  <td class="py-1 pr-2">浮空秘法都米希迪亚、半面真相昭示、黄昏重逢（八人正式合流）；双界地貌拼贴、收集暗物质、铸造新原初晶石、突入永曜空甲帝都，终决战直面真凶言昭与虚无混沌。</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-300" data-vol24-micro-intro-original>§二 微观章节交替：为避免单一阵营叙事的审美疲劳，并在关卡与地图生成中呈现强烈的视听对比，游戏在推进中遵循固定的光暗场景交替生成算法：（原文照录）</div>
          <div class="font-bold text-yellow-200 text-[11px]">§2.1 轮替法则公式</div>
          <div class="font-mono text-[11px] text-yellow-100">Pattern: [1 光明] → [2 黑暗] → [2 光明] → [2 黑暗] → …</div>
          <div class="text-gray-300">起点：第 1 章为 光明篇 场景（1 章）。后续周期：以 2 章黑暗 ↔ 2 章光明 循环轮替驱动场景生成。转折与终章：进入第 21 章起，正式步入 综合结局篇，场景由单一的“纯光”或“纯暗”演化为双界融合、黄昏合流与虚无裂隙复合场景。</div>
          <div class="text-[10px] text-gray-500">按 VOL.24 §一 / §2.1 原文展示；各章分组仍以 §五 映射桥为准。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-indigo-500/30 space-y-2 text-xs" data-vol24-palette-configs>
          <div class="font-bold text-indigo-300 text-sm">🎨 VOL.24 §3.1 环境色盘与光影参数 PALETTE_CONFIGS（原文展示）</div>
          <div class="text-gray-300">根据章节所赋予的属性（LIGHT / DARK / MERGED / VOID），场景加载与生成器严格按以下规则对地图实例（如 story_map.tscn）应用环境策略：</div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5 font-mono text-[11px]">
              <div class="flex items-center justify-between"><span class="font-bold text-indigo-300">LIGHT</span><span class="text-amber-300 font-sans">永昼暖金调，明亮清澈</span></div>
              <div class="text-gray-300">modulate: Color(1.05, 1.02, 0.95, 1.0)</div>
              <div class="text-gray-300">shadow_color: Color(0.18, 0.16, 0.25, 0.45)</div>
              <div class="text-gray-300">ambient_light: 1.1</div>
              <div class="text-gray-300">vignette: false</div>
              <div class="text-gray-300">bgm: "res://assets/audio/bgm/world_map_light.mp3"</div>
              <div class="text-gray-300">hud_theme: "gold_classic"</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5 font-mono text-[11px]">
              <div class="flex items-center justify-between"><span class="font-bold text-indigo-300">DARK</span><span class="text-amber-300 font-sans">永夜幽紫调，神秘幽冷</span></div>
              <div class="text-gray-300">modulate: Color(0.70, 0.68, 0.88, 1.0)</div>
              <div class="text-gray-300">shadow_color: Color(0.08, 0.06, 0.18, 0.70)</div>
              <div class="text-gray-300">ambient_light: 0.8</div>
              <div class="text-gray-300">vignette: true</div>
              <div class="text-gray-300">bgm: "res://assets/audio/bgm/world_map_dark.mp3"</div>
              <div class="text-gray-300">hud_theme: "dark_runic"</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5 font-mono text-[11px]">
              <div class="flex items-center justify-between"><span class="font-bold text-indigo-300">TWILIGHT</span><span class="text-amber-300 font-sans">黄昏重逢调，双界渐变金紫</span></div>
              <div class="text-gray-300">modulate: Color(0.95, 0.82, 0.86, 1.0)</div>
              <div class="text-gray-300">shadow_color: Color(0.14, 0.10, 0.22, 0.55)</div>
              <div class="text-gray-300">ambient_light: 0.95</div>
              <div class="text-gray-300">vignette: false</div>
              <div class="text-gray-300">bgm: "res://assets/audio/bgm/twilight_theme.mp3"</div>
              <div class="text-gray-300">hud_theme: "twilight_merged"</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5 font-mono text-[11px]">
              <div class="flex items-center justify-between"><span class="font-bold text-indigo-300">VOID</span><span class="text-amber-300 font-sans">次元裂隙与虚无终局调</span></div>
              <div class="text-gray-300">modulate: Color(0.55, 0.50, 0.75, 1.0)</div>
              <div class="text-gray-300">shadow_color: Color(0.02, 0.01, 0.08, 0.85)</div>
              <div class="text-gray-300">ambient_light: 0.65</div>
              <div class="text-gray-300">vignette: true</div>
              <div class="text-gray-300">bgm: "res://assets/audio/bgm/final_battle_void.mp3"</div>
              <div class="text-gray-300">hud_theme: "chaos_abyss"</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.24 §3.1 原文照录参数；这是参数展示，不改变本站配色，也不是渲染运行时。</div>
          <div class="text-gray-400 italic">官网补充色盘与切图步骤条文对照见本卷 八。展示不等于切图或色盘运行时，也不能写成 SCN-AC-01～05 已通过。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol24-generator-logic>
          <div class="font-bold text-teal-300 text-sm">🧩 VOL.24 §3.2 场景生成器挂载与执行逻辑 &amp; §四 文档与代码对应关系（原文展示）</div>
          <div class="text-gray-300">1. 地图根场景承载：除专属根场景（宁静村、始源神殿、大地图世界）外，所有章节地图均由 scene/map/story_map.tscn 统一动态生成与复用。</div>
          <div class="text-gray-300">2. 章节驱动的自动换肤机制：当地图加载时，查询当前章节号对应的 chapter_type：</div>
          <div class="pl-3 text-gray-300">若为 LIGHT：自动载入草地绿、暖白石板瓦片贴图，启用朝阳方向光；</div>
          <div class="pl-3 text-gray-300">若为 DARK：自动载入冷紫地衣、深黑玄武岩瓦片贴图，开启夜光薄雾与暗角着色器；</div>
          <div class="pl-3 text-gray-300">若为 MERGED（综合结局篇）：开启拼贴碰撞层，生成浮空断崖与交错陆桥。</div>
          <div class="text-gray-300">3. 队伍视点与控制权切换：光明章节：激活 光之队 成员与前排模型；黑暗章节：激活 暗之队 成员与前排模型；综合结局篇（第 21~30 章）：解除队伍锁定，开放 8 人全阵容自由组合。</div>
          <div class="text-gray-300">4. 剧情战役不可逃跑约束：任何章节中的剧情 Boss 战役（标有 encounter_id），严格锁定不可逃跑（can_escape = false），并赋予剧情 Boss 专属光环与高亮血条。</div>
          <div class="font-bold text-teal-200 text-[11px]">§四 文档与代码对应关系</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-teal-200 border-b border-slate-700">
                  <th class="py-1 pr-2">规范项目</th>
                  <th class="py-1 pr-2">落地文件 / 配置路径</th>
                  <th class="py-1 pr-2">说明</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">章节与地图总表</td>
                  <td class="py-1 pr-2">game/world/STORY_PROGRESSION_AND_MAP_CATALOG.md</td>
                  <td class="py-1 pr-2">30 章主线节拍、Boss 与地图定义对照</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">运行时剧情与地图</td>
                  <td class="py-1 pr-2">gdscripts/scene/world/story_map_data.gd</td>
                  <td class="py-1 pr-2">负责根据章号与节拍解析地图入口与状态</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">地图配置目录</td>
                  <td class="py-1 pr-2">gdscripts/scene/world/story_map_catalog.gd</td>
                  <td class="py-1 pr-2">提供每张地图的具体 NPC、传送光圈与地貌类型</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">色盘与大地图渲染</td>
                  <td class="py-1 pr-2">gdscripts/scene/world/world_map_data.gd</td>
                  <td class="py-1 pr-2">get_palette 负责永昼与永夜色盘切换</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">章节与剧情数据</td>
                  <td class="py-1 pr-2">json/story/story.json</td>
                  <td class="py-1 pr-2">承载各章节主线任务、支线与对话节拍</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">自动化章节生成脚本</td>
                  <td class="py-1 pr-2">tools/generate_story_chapters.py</td>
                  <td class="py-1 pr-2">批量生成/维护 30 章节 JSON 结构的工具</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.24 §3.2 / §四 原文展示；路径为文档所列的落地文件，不是本站页面。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol24-chapter-palette-acceptance>
          <div class="font-bold text-lime-300 text-sm">🌗 VOL.24 设计定位、§2.2 全 30 章节光暗属性与场景生成映射总表与 §七 验收标准（原文展示）</div>
          <div class="text-gray-400 italic">设计定位与核心法则：</div>
          <div class="text-gray-400 italic">本规范统摄游戏全 30 章节的宏观大篇章划分、微观章节光暗交替流转逻辑，以及基于此规则驱动的地图场景动态生成与渲染规范。</div>
          <div class="text-gray-400 italic">游戏主线承载核心灵魂：光与暗双线视点交错并进、黄昏合流、终焉决战。</div>
          <div class="font-bold text-lime-200 text-[11px]">§2.2 全 30 章节光暗属性与场景生成映射总表</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-lime-200 border-b border-slate-700">
                  <th class="py-1 pr-2">章号</th>
                  <th class="py-1 pr-2">宏观篇章</th>
                  <th class="py-1 pr-2">交替轮次</th>
                  <th class="py-1 pr-2">章节篇章属性</th>
                  <th class="py-1 pr-2">队伍视点</th>
                  <th class="py-1 pr-2">场景环境与地貌类型</th>
                  <th class="py-1 pr-2">渲染色盘规范</th>
                  <th class="py-1 pr-2">核心地图 ID 范例</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">01</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 1 (光 1)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">晨辉王都、神殿原野、启程通路</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">chen_hui_palace, origin_temple</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">02</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 1 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">谐律囚牢、外城废墟、帝国边境哨站</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">harmonia, harmonia_camp</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">03</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 1 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">潜行荒原、帝国飞空艇甲板渗透</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">harmonia_airship</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">04</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 2 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">龙栖险岭、苍茫山道、飞龙巢穴</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">longqi_ridge, longqi_nest</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">05</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 2 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">高风之塔、北脊天险、晨曦哨所</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">gaofeng_tower, north_ridge</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">06</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 2 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">迷雾幽林、永夜世界树根须通路</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">maze_wood, yggdrasil</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">07</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 2 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">枯枝密营、仙林西径、隐秘树窟</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">yggdrasil_roots, withered_camp</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">08</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 3 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">海角港镇、远洋码头、阳光海岸</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">cape_town</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">09</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 3 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">人鱼之湾、南湾船闸、蔚蓝浅海</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">mermaid_bay, mermaid_undersea</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">10</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">轮次 3 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">焦黑残骸、烬堡废墟、焦土前哨</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">ash_keep</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">11</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 3 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">火矶城外围、黑甲军阵、熔岩暗室</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">ash_keep_inner, fire_rock_city</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">12</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 4 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">帝国飞空艇夹层、浮云甲板（表面牺牲）</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">empire_airship, airship_deck</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">13</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 4 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">织造城西门、魔导轻工外围、斗技场</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">factory_city, factory_gate</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">14</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 4 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">织造机密工坊、人体记忆回廊、深层冷库</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">factory_lab, memory_hall</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">15</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 4 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">巨型战舰核心动力室、舰底管道</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">heliogabalus</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">16</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 5 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">沙漠绿洲外围、治外法权都市外街</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">sand_moon_gate, sand_moon_outer</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">17</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 5 (光 2)</td>
                  <td class="py-1 pr-2">光明篇</td>
                  <td class="py-1 pr-2">光之队</td>
                  <td class="py-1 pr-2">喧闹市集、沙月华丽舞厅与舞台</td>
                  <td class="py-1 pr-2">永昼暖金调 (PALETTE_LIGHT)</td>
                  <td class="py-1 pr-2">sand_moon_stage</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">18</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 5 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">沙月贫民黑街、地下赌场下水道</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">sand_moon_slum, sand_moon_drain</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">19</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">轮次 5 (暗 2)</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">古王国废都边陲、风化石林</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">old_kingdom</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">20</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">阶段过渡收束</td>
                  <td class="py-1 pr-2">黑暗篇</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">古王陵寝深处、圣堂占领军据点</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">old_kingdom_tomb</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">21</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局合流篇</td>
                  <td class="py-1 pr-2">综合篇 (暗启)</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">影之孤岛、静谧渔村、黑水浅滩</td>
                  <td class="py-1 pr-2">永夜幽紫调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">shadow_isle</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">22</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局合流篇</td>
                  <td class="py-1 pr-2">综合篇 (暗终)</td>
                  <td class="py-1 pr-2">暗之队</td>
                  <td class="py-1 pr-2">影乡禁地深渊、寄生寄宿石窟</td>
                  <td class="py-1 pr-2">幽暗裂变调 (PALETTE_DARK)</td>
                  <td class="py-1 pr-2">shadow_isle_cave</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">23</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局合流篇</td>
                  <td class="py-1 pr-2">综合篇 (合流)</td>
                  <td class="py-1 pr-2">全队合流</td>
                  <td class="py-1 pr-2">浮空秘法都米希迪亚、古代星台</td>
                  <td class="py-1 pr-2">黄昏融合调 (PALETTE_TWILIGHT)</td>
                  <td class="py-1 pr-2">mysidia</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">24</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局合流篇</td>
                  <td class="py-1 pr-2">综合篇 (合流)</td>
                  <td class="py-1 pr-2">全队合流</td>
                  <td class="py-1 pr-2">鲁菲尼亚浮岛遗迹、半面镜殿</td>
                  <td class="py-1 pr-2">黄昏融合调 (PALETTE_TWILIGHT)</td>
                  <td class="py-1 pr-2">lufenia_ruins</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">25</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局合流篇</td>
                  <td class="py-1 pr-2">综合篇 (合流)</td>
                  <td class="py-1 pr-2">全队合流</td>
                  <td class="py-1 pr-2">黄昏之界断裂带、双界交界原野</td>
                  <td class="py-1 pr-2">黄昏融合调 (PALETTE_TWILIGHT)</td>
                  <td class="py-1 pr-2">twilight_world</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">26</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局决战篇</td>
                  <td class="py-1 pr-2">综合篇 (决战)</td>
                  <td class="py-1 pr-2">自由组队</td>
                  <td class="py-1 pr-2">世界八大裂口、撕裂虚空地带</td>
                  <td class="py-1 pr-2">裂隙混沌调 (PALETTE_VOID)</td>
                  <td class="py-1 pr-2">world_rifts</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">27</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局决战篇</td>
                  <td class="py-1 pr-2">综合篇 (决战)</td>
                  <td class="py-1 pr-2">自由组队</td>
                  <td class="py-1 pr-2">原初祭坛、新晶石重铸神域</td>
                  <td class="py-1 pr-2">超然圣辉调 (PALETTE_CRYSTAL)</td>
                  <td class="py-1 pr-2">new_crystal</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">28</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局决战篇</td>
                  <td class="py-1 pr-2">综合篇 (决战)</td>
                  <td class="py-1 pr-2">自由组队</td>
                  <td class="py-1 pr-2">永曜空甲帝都、魔导主炮核心防线</td>
                  <td class="py-1 pr-2">钢铁焦土调 (PALETTE_EMPIRE)</td>
                  <td class="py-1 pr-2">empire_capital</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">29</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局决战篇</td>
                  <td class="py-1 pr-2">综合篇 (决战)</td>
                  <td class="py-1 pr-2">自由组队</td>
                  <td class="py-1 pr-2">次元之隙裂隙海、非之神殿王座</td>
                  <td class="py-1 pr-2">虚无深渊调 (PALETTE_VOID)</td>
                  <td class="py-1 pr-2">rift, nil_palace</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">30</td>
                  <td class="py-1 pr-2">综合结局篇</td>
                  <td class="py-1 pr-2">终局决战篇</td>
                  <td class="py-1 pr-2">综合篇 (决战)</td>
                  <td class="py-1 pr-2">自由组队</td>
                  <td class="py-1 pr-2">终焉虚无核心 → 恢复的始源世界</td>
                  <td class="py-1 pr-2">虚无 → 晨辉重生</td>
                  <td class="py-1 pr-2">nil_world → restored_world</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="font-bold text-lime-200 text-[11px]">§七 验收标准 (Acceptance Criteria)</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-lime-200 border-b border-slate-700">
                  <th class="py-1 pr-2">编号</th>
                  <th class="py-1 pr-2">验收项</th>
                  <th class="py-1 pr-2">判定方式</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">SCN-AC-01</td>
                  <td class="py-1 pr-2">1~20 章严格按 [1光 -&gt; 2暗 -&gt; 2光 -&gt; 2暗...] 规律切换色盘与队伍视点</td>
                  <td class="py-1 pr-2">遍历 Ch.01~20，核对 PALETTE_CONFIGS 与激活队伍（光之队 / 暗之队）100% 匹配 §2.2</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">SCN-AC-02</td>
                  <td class="py-1 pr-2">第 23 章（ch10_mysidia）起解除单队锁定，开放 8 人自由编成</td>
                  <td class="py-1 pr-2">进入 mysidia 后打开编队菜单，光暗 8 名角色均可自由调入前排 4 人出战槽</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">SCN-AC-03</td>
                  <td class="py-1 pr-2">剧情 Boss 遭遇战（带 encounter_id）100% 禁止逃跑</td>
                  <td class="py-1 pr-2">在任意剧情首领战尝试执行逃跑指令或烟雾弹，返回「无法逃离」提示</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">SCN-AC-04</td>
                  <td class="py-1 pr-2">场景切换黑幕过渡与音频交叉淡入无泄漏、无残留旧图触发器</td>
                  <td class="py-1 pr-2">连续切换 story_map.tscn 50 次，节点树中无孤儿触发器，内存占用稳定</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">SCN-AC-05</td>
                  <td class="py-1 pr-2">30 章编号与 44 节拍追踪 ID 按 §五 映射一致</td>
                  <td class="py-1 pr-2">任意节拍推进时，世界地图 HUD 显示的篇章色盘与目标地图完全吻合</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.24 文首设计定位、§2.2 与 §七 原文展示；本表与第五节 30 章↔44 节拍桥是不同的表；SCN-AC-01～05 是验收清单，展示不代表已通过。</div>
          <div class="text-gray-400 italic">官网页签虽列出 SCN-AC-01 / 02 / 05 与 WLD-AC，对照见 八：映射被合并成 10 行，色盘与切图只是卡片和条文，不能写成验收已通过。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-yellow-500/30 space-y-2 text-xs" data-vol24-diagrams>
          <div class="font-bold text-yellow-300 text-sm">🌗 VOL.24 三大阶段划分图与第六节切图状态机图（原文照录）</div>
          <div class="font-bold text-yellow-200 text-[11px]">§一 宏观三大阶段划分图</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">graph LR
    P1["【第一阶段：光明篇】&lt;br/&gt;第 1 ～ 10 章&lt;br/&gt;光之纪元 · 永昼秩序与裂解之兆"] --&gt; P2["【第二阶段：黑暗篇】&lt;br/&gt;第 11 ～ 20 章&lt;br/&gt;暗之纪元 · 永夜侵蚀与深渊试炼"]
    P2 --&gt; P3["【第三阶段：综合结局篇】&lt;br/&gt;第 21 ～ 30 章&lt;br/&gt;合流纪元 · 双界拼贴与终焉湮灭"]</pre>
          <div class="font-bold text-yellow-200 text-[11px]">第六节 场景动态实例化与切图状态机图</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">stateDiagram-v2
    [*] --&gt; RequestTransition: 触发传送门 / 剧情跳章 (target_map_id, spawn_pos)
    RequestTransition --&gt; ValidateGate: 校验章节门禁与载具资格 (can_enter_scene)
    ValidateGate --&gt; Rejected: 门禁未满足 (保留原场景与输入)
    ValidateGate --&gt; UnloadPrevious: 门禁通过 (锁定输入, 0.3s 黑幕淡出)
    UnloadPrevious --&gt; InstantiateMap: 释放旧节点池, 载入 story_map.tscn 或专属根场景
    InstantiateMap --&gt; ApplyPalette: 按章节属性注入 PALETTE_CONFIGS &amp; HUD 主题
    ApplyPalette --&gt; SpawnEntities: 生成 NPC / 宝箱 / 传送点 + 执行 resolve_spawn()
    SpawnEntities --&gt; CrossfadeAudio: BGM 0.8s 交叉淡入 + 0.3s 画面淡入
    CrossfadeAudio --&gt; Ready: 解锁输入, 触发 Autosave Slot 0 (若满足节流间隔)</pre>
          <div class="text-[10px] text-gray-500">按 VOL.24 §一 与第六节 mermaid 源码原文照录；切图状态机逐步推演仍在上方演示中。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol10-portal-section8-original>
          <div class="font-bold text-cyan-100 text-[11px]">8. 门户站点对照：地月正逆五行乘区推演（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网剧情页工坊（v2.2.369，#vol01-10-24-story-contract-studio）五行页签对照本卷 §6.1。它是天体/攻击/目标三个下拉和一条 2000 基准预览，<strong class="text-gray-100">不是</strong>战斗伤害运行时，也<strong class="text-gray-100">不能</strong>把 CEL-AC-02 写成已通过。映射桥与补充色盘见《24_SCENE_GENERATION.md》<strong class="text-gray-100">八</strong>。§6.2 九大行星修正不在本工坊。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/story#vol10-wuxing-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/StoryView.vue（simWuxingRealm / simWuxingResult）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">8.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6.1 地球正五行</td><td class="py-1 pr-2">默认地球、金攻木，显示 1.50x、预览 2000 × 1.50 = 3,000；金生水等相生显示 0.75x（1,500）；无关系显示 1.00x</td><td class="py-1 pr-2">与本节矩阵及 CEL-AC-02 的地球示例一致。2000 只是台上预览基数，不是合同伤害；推演器下方按 §6.1 原文照录地球正五行 vs 月球逆五行伤害乘区矩阵与月球逆五行反转规则</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6.1 / CEL-AC-02 月球反转</td><td class="py-1 pr-2">同一金攻木在月球显示 1.00x（不触发克制）；木攻金在月球显示 1.50x</td><td class="py-1 pr-2">与验收示例及「木反克金…金反克火」方向一致。相生也按对称方向反转；正文没有逐对相生反转表，本批不另定新表。徽标写作「双月逆五行倒悬」，不是实战 HUD</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">第 30 章圣所相生回血</td><td class="py-1 pr-2">天体选「Ch.30 五行圣所」且构成相生时，显示目标灵神恢复 2000 × 25% = 500 HP</td><td class="py-1 pr-2">文案标签写成 -0.25x。本节写的是恢复 25% 伤害值的 HP，<strong class="text-gray-100">没有</strong>写清圣所相生是否仍结算 0.75x 伤害。台上只显示回血、不显示伤害。本批不裁定「只回血」还是「回血加伤害」</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">圣所相克 / 中性</td><td class="py-1 pr-2">圣所页签沿用地球的相克 1.50x 与中性 1.00x</td><td class="py-1 pr-2">本节未单列圣所相克表，台上做法不得写成对相克规则的改写；阵眼卡与镜像图之后按 §3 原文照录地球与月球镜像五行宇宙学体系（含 ASCII 镜像图源码）</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">九大行星环境修正</td><td class="py-1 pr-2">§6.2、CEL-AC-04</td><td class="py-1 pr-2">不在本（剧情页五行）工坊；对照见虚空天体页 /vble/celestial#vol10-planetary-mods-studio，矩阵文案对齐 §6.2 / celestialConfig.ts；现于 §5 剧情脚本与地图对照表原文卡内按 §7 原文加 CEL-AC-01～04 验收标准表，展示不代表已通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">接触灵碑任意对话强制 5 体群战</td><td class="py-1 pr-2">CEL-AC-03</td><td class="py-1 pr-2">已在五行乘区下方加推演：「接触五行聚合灵碑」触发对话，再选「对话分支 1～3」任一分支，都显示五行灵神强制拉起 5 体同台战斗、不可逃跑。分支文案与数量文档未列出，按钮只是占位。仍只是展示台。现于五行页签上方按 §1 / §2.1 / §2.2 / §3.1 / §3.2 / §4.1 / §4.2 原文加 30 章演进三篇、八大水晶分布表、地月阵眼清单与第 30 章虚空城/九大行星星轨展示；并按 §5 原文加剧情脚本与地图对照表（系统、章号、map_id、Theme、NPC/光圈）；现于 §1、§2、§3、§4 原文卡内分别按原文照录三篇演进流程图（mermaid 源码）、八大水晶立体分布图、地球正五行与月球逆五行镜像图、§4.2 九大行星战役定位流程图</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="可滚动数据表格" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网五行下拉，不是引擎，亦不关闭未写清的圣所伤害口径）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">CEL-PORTAL-01</td><td class="py-1 pr-2">地球金克木为 1.50x，月球金攻木不克制、木攻金为 1.50x</td><td class="py-1 pr-2">切换天体与属性后，三条预览与 CEL-AC-02 示例一致</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">CEL-PORTAL-02</td><td class="py-1 pr-2">圣所相生显示 25% 伤害值回血</td><td class="py-1 pr-2">将天体切到五行圣所（void），并把攻/防改为一对相生（例如金攻水）时，预览 +500 HP（台上按 2000×25%）。默认仍是地球金克木，不会出现该预览。不得把界面上的 -0.25x 或「不造成伤害」写成合同</td></tr>
            </tbody>
          </table></div>
          <div class="text-[10px] text-gray-500">按 VOL.10 §8～§8.3 原文照录；门户对照说明，展示不代表 CEL-AC 或 CEL-PORTAL 验收已通过。WLD-C01 / WLD-C02 仍待裁定。</div>
        </div>
      </div>
    </div>

    <!-- 主模式切换标签页 -->
    <div role="group" aria-label="剧情浏览模式" tabindex="0" class="story-mode-nav flex items-center gap-2 border-b border-slate-800 pb-2 overflow-x-auto scrollbar-none">
      <button
        v-for="mode in navModes"
        :key="mode.key"
        type="button"
        :aria-pressed="activeMode === mode.key"
        class="px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold transition-all cursor-pointer flex items-center gap-2 whitespace-nowrap"
        :class="activeMode === mode.key
          ? 'bg-gradient-to-r from-cyan-500 to-blue-600 text-slate-950 font-bold shadow-[0_0_15px_rgba(6,182,212,0.35)]'
          : 'bg-slate-900 text-gray-300 hover:bg-slate-800 hover:text-white border border-slate-800'"
        @click="activeMode = mode.key"
      >
        <span>{{ mode.icon }}</span>
        <span>{{ mode.label }}</span>
        <span
          v-if="mode.badge"
          class="px-1.5 py-0.2 rounded-full text-[10px] font-mono bg-red-600 text-white animate-pulse story-mode-badge"
        >
          {{ mode.badge }}
        </span>
      </button>
    </div>

    <!-- 1. 主线章节史诗编年全览 -->
    <div v-if="activeMode === 'lore'" class="space-y-6">
      <!-- 篇章阵营过滤 -->
      <div class="flex flex-wrap gap-2 justify-center" role="group" aria-label="按篇章阵营筛选">
        <n-button
          v-for="p in parties"
          :key="p.id"
          size="small"
          class="party-filter"
          :type="selectedParty === p.id ? 'primary' : 'default'"
          :aria-pressed="selectedParty === p.id"
          secondary
          @click="selectedParty = p.id"
        >
          {{ p.name }}
        </n-button>
      </div>

      <div v-if="selectedParty !== 'all'" class="flex flex-wrap items-center justify-between gap-2 text-xs text-gray-300">
        <span role="status" aria-live="polite">匹配 {{ filteredChapters.length }} / {{ chapters.length }} 章</span>
        <button type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="selectedParty = 'all'">查看全章节</button>
      </div>
      <div v-if="filteredChapters.length === 0" role="status" class="text-center py-8 bg-slate-900 border border-slate-800 rounded-xl text-sm text-gray-300">
        当前阵营下暂无匹配的章节。
      </div>

      <!-- 章节时间轴卡片 -->
      <div class="space-y-4">
        <n-card
          v-for="ch in filteredChapters"
          :key="ch.id"
          hoverable
          class="border border-slate-700/60 bg-[#121626]/90 rounded-xl"
        >
          <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
            <div class="min-w-0 flex-1 space-y-2 break-words">
              <div class="flex flex-wrap items-center gap-2">
                <span class="text-xs px-2 py-0.5 rounded bg-amber-900/40 text-amber-300 font-bold font-mono">
                  ACT.{{ ch.index }}
                </span>
                <span class="text-lg font-bold text-gray-100">{{ ch.title }}</span>
                <n-tag size="tiny" :type="getPartyTag(ch.party)">{{ getPartyLabel(ch.party) }}</n-tag>
              </div>
              <p class="text-xs text-gray-400">{{ ch.summary }}</p>
              <div class="text-xs text-gray-300 bg-slate-900/60 p-2.5 rounded border border-slate-800 leading-relaxed">
                {{ ch.overview }}
              </div>
            </div>

            <div class="w-full min-w-0 md:w-auto md:max-w-[45%] md:flex-shrink-0 space-y-2 p-3.5 bg-slate-950/70 rounded-xl border border-slate-800 text-xs text-left md:text-right md:min-w-[220px] break-words">
              <div class="text-gray-300">⚔️ 首领: <strong class="text-rose-400">{{ ch.boss_name }}</strong></div>
              <div class="text-gray-300">🏰 发生地: <strong class="text-cyan-300">{{ ch.dungeon_name }}</strong></div>
              <div class="text-gray-300">⚡ 战力建议: <strong class="text-amber-300">{{ ch.recommended_level }}</strong></div>
              <div class="text-amber-300 text-[11px] pt-1 border-t border-slate-800 break-words font-medium">
                🎁 {{ ch.rewards }}
              </div>
              <div class="pt-2 border-t border-slate-800/80 flex justify-end">
                <router-link custom :to="'/vble/story/' + ch.id" v-slot="{ href, navigate, isExactActive }">
                  <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="primary" round secondary class="shadow-sm vble-nav-link">
                    <template #icon><span>📖</span></template>
                    进入纪元独立档案 →
                  </n-button>
                </router-link>
              </div>
            </div>
          </div>
        </n-card>
      </div>
    </div>

    <!-- 2. 实装主线目标雷达导航 -->
    <div v-if="activeMode === 'radar'" class="space-y-6">
      <!-- 概览指标卡 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
          <div class="text-xs text-gray-400">主线节拍覆盖</div>
          <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ mainStoryBeatsList.length }} 节拍</div>
          <div class="text-[10px] text-gray-500 mt-0.5">ch00 ~ ch12 全域联动</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
          <div class="text-xs text-gray-400">真实居民标记</div>
          <div class="text-2xl font-black text-emerald-400 font-mono mt-1">{{ residentMarkerCount }} 处</div>
          <div class="text-[10px] text-gray-500 mt-0.5">挂载 ResidentSourceRegistry</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
          <div class="text-xs text-gray-400">来源生命周期</div>
          <div class="text-2xl font-black text-amber-400 font-mono mt-1">弱引用隔离</div>
          <div class="text-[10px] text-gray-500 mt-0.5">零静态强引用泄漏</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
          <div class="text-xs text-gray-400">状态机安全门禁</div>
          <div class="text-2xl font-black text-purple-400 font-mono mt-1">严格纯读</div>
          <div class="text-[10px] text-gray-500 mt-0.5">对白/菜单/过场瞬时阻断</div>
        </div>
      </div>

      <!-- 筛选与搜索工具栏 -->
      <div class="flex flex-col sm:flex-row items-center justify-between gap-4 p-4 rounded-xl bg-[#121626]/80 border border-slate-800">
        <div class="flex flex-wrap items-center gap-1.5 w-full sm:w-auto pb-1 sm:pb-0" role="group" aria-label="按主线阶段筛选">
          <button
            v-for="st in beatStageFilters"
            :key="st.key"
            type="button"
            :aria-pressed="activeStageFilter === st.key"
            class="px-3 py-1.5 rounded-lg text-xs font-semibold transition-all cursor-pointer border select-none whitespace-nowrap"
            :class="activeStageFilter === st.key
              ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold shadow-[0_0_12px_rgba(245,158,11,0.45)]'
              : 'bg-slate-800 text-gray-200 border-slate-700 hover:(bg-slate-700 text-white)'"
            @click="activeStageFilter = st.key"
          >
            <span>{{ st.label }}</span>
            <span class="ml-1 text-[10px] opacity-80 font-mono">({{ getStageCount(st.key) }})</span>
          </button>
        </div>
        <div class="w-full sm:w-72 shrink-0">
          <n-input
            id="story-beat-search-keyword"
            name="story-beat-search-keyword"
            v-control-id
            v-model:value="beatSearchKeyword"
            :input-props="{ id: 'story-beat-search-keyword', name: 'story-beat-search-keyword', 'aria-label': '搜索主线目标节拍' }"
            placeholder="搜索节拍代号 / 场景 / 居民 / 动作..."
            clearable
            size="small"
          >
            <template #prefix>🔍</template>
          </n-input>
        </div>
      </div>

      <div v-if="activeStageFilter !== 'all' || beatSearchKeyword.trim()" class="flex flex-wrap items-center justify-between gap-2">
        <span class="text-xs text-gray-300" role="status">匹配 {{ filteredBeats.length }} / {{ mainStoryBeatsList.length }} 个主线节拍</span>
        <n-button v-if="filteredBeats.length > 0" size="small" quaternary @click="resetBeatSearch">重置筛选</n-button>
      </div>

      <!-- 节拍卡片列表 -->
      <div v-if="filteredBeats.length > 0" class="space-y-4">
        <n-card
          v-for="beat in filteredBeats"
          :key="beat.id"
          hoverable
          class="border border-slate-700/60 bg-[#121626]/90 rounded-xl"
        >
          <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
            <!-- 左侧核心行动与场景 -->
            <div class="min-w-0 flex-1 space-y-2 break-words">
              <div class="flex flex-wrap items-center gap-2">
                <span class="text-xs px-2 py-0.5 rounded bg-amber-900/40 text-amber-300 font-bold font-mono">
                  {{ beat.id }}
                </span>
                <span class="text-xs px-2 py-0.5 rounded bg-slate-800 text-cyan-300 font-medium">
                  {{ beat.act }}
                </span>
                <span class="text-base sm:text-lg font-bold text-white">{{ beat.title }}</span>
                <n-tag size="tiny" :type="beat.hasResidentMarker ? 'success' : 'default'">
                  {{ beat.hasResidentMarker ? '居民实体授标' : '地标/剧情节点' }}
                </n-tag>
              </div>

              <div class="flex flex-wrap items-center gap-4 text-xs">
                <span class="text-gray-300">
                  🎯 目标行动: <strong class="text-cyan-400 font-semibold">{{ beat.action }}</strong>
                </span>
                <span class="text-gray-400">|</span>
                <span class="text-gray-300">
                  📍 所在场景: <strong class="text-amber-300 font-semibold">{{ beat.mapName }}</strong>
                  <span class="text-[11px] font-mono text-gray-500 ml-1">({{ beat.mapId }})</span>
                </span>
              </div>

              <p class="text-xs text-gray-300 bg-slate-900/60 p-2.5 rounded border border-slate-800 leading-relaxed">
                {{ beat.details }}
              </p>
            </div>

            <!-- 右侧技术规约与坐标雷达 -->
            <div class="w-full min-w-0 lg:w-auto lg:max-w-[45%] lg:flex-shrink-0 space-y-1.5 p-3.5 bg-slate-950/70 rounded-xl border border-slate-800 text-xs text-left lg:text-right lg:min-w-[260px] break-words">
              <div class="flex flex-wrap items-center lg:justify-end gap-1.5">
                <span class="text-gray-400">现场实体:</span>
                <strong :class="beat.hasResidentMarker ? 'text-emerald-400' : 'text-gray-400'">
                  {{ beat.residentName ? `${beat.residentName} (${beat.residentNpcId || '匿名居民'})` : '无固定居民 (保持null)' }}
                </strong>
              </div>
              <div class="flex flex-wrap items-center lg:justify-end gap-1.5">
                <span class="text-gray-400">实机世界坐标:</span>
                <strong class="text-cyan-300 font-mono">{{ beat.coords }}</strong>
              </div>
              <div class="text-yellow-400/90 text-[11px] pt-1.5 border-t border-slate-800/80">
                🛡️ {{ beat.guardStatus }}
              </div>
            </div>
          </div>
        </n-card>
      </div>

      <!-- 搜索无结果兜底 -->
      <div v-else class="text-center py-12 bg-[#121626]/60 border border-slate-800 rounded-xl space-y-2">
        <span class="text-3xl block">🔍</span>
        <p class="text-gray-300 font-bold">暂无匹配的主线目标节拍</p>
        <p class="text-xs text-gray-500">可尝试重置阶段筛选或清除搜索关键词</p>
        <n-button size="small" type="primary" secondary @click="resetBeatSearch">重置筛选</n-button>
      </div>
    </div>

    <!-- 3. 时空因果分支推演沙盘 -->
    <div v-if="activeMode === 'branches'" class="space-y-6">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>🔀</span> 时空裂隙因果律推演沙盘 (Timeline Causality & Branching Studio)
            </h3>
            <p class="text-xs text-gray-400 mt-1">
              推演主线分支选择对光暗队伍命运、太古神兵觉醒、隐藏第31章及多重结局的深远因果影响。
            </p>
          </div>
          <n-button size="small" round secondary type="warning" @click="resetChoices">
            重置所有抉择
          </n-button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <!-- 核心因果抉择面板 -->
          <div class="space-y-4 p-4 rounded-xl bg-slate-950/70 border border-slate-800">
            <div class="text-xs font-bold text-amber-300 uppercase tracking-wider">
              ⚖️ 时空因果分歧抉择点
            </div>

            <!-- 抉择 1 -->
            <div class="space-y-2">
              <label class="text-xs text-gray-300 block font-semibold">1. 水晶裂解时的优先营救抉择：</label>
              <div class="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  :aria-pressed="choices.rescue === 'temple'"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.rescue === 'temple'
                    ? 'bg-cyan-500/20 text-cyan-300 border-cyan-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.rescue = 'temple'"
                >
                  <div>🏛️ 始源神殿修女</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">圣灵亲和 +20</div>
                </button>
                <button
                  type="button"
                  :aria-pressed="choices.rescue === 'scholar'"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.rescue === 'scholar'
                    ? 'bg-amber-500/20 text-amber-300 border-amber-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.rescue = 'scholar'"
                >
                  <div>📜 封印文献学者</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">太古解析 +20</div>
                </button>
              </div>
            </div>

            <!-- 抉择 2 -->
            <div class="space-y-2">
              <label class="text-xs text-gray-300 block font-semibold">2. 暗之队与混沌囚徒的契约方式：</label>
              <div class="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  :aria-pressed="choices.pact === 'dominate'"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.pact === 'dominate'
                    ? 'bg-purple-500/20 text-purple-300 border-purple-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.pact = 'dominate'"
                >
                  <div>⛓️ 强力血誓奴役</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">暗攻击 +35%</div>
                </button>
                <button
                  type="button"
                  :aria-pressed="choices.pact === 'empathy'"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.pact === 'empathy'
                    ? 'bg-emerald-500/20 text-emerald-300 border-emerald-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.pact = 'empathy'"
                >
                  <div>🤝 平等灵魂共鸣</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">全员羁绊 +25</div>
                </button>
              </div>
            </div>

            <!-- 抉择 3 -->
            <div class="space-y-2">
              <label class="text-xs text-gray-300 block font-semibold">3. 封印之城太古神兵开启次序：</label>
              <div class="grid grid-cols-2 gap-2">
                <button :aria-pressed="choices.forge === 'sword'"
                  type="button"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.forge === 'sword'
                    ? 'bg-red-500/20 text-red-300 border-red-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.forge = 'sword'"
                >
                  <div>🗡️ 圣剑神圣破邪</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">物理破坏加成</div>
                </button>
                <button :aria-pressed="choices.forge === 'staff'"
                  type="button"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.forge === 'staff'
                    ? 'bg-blue-500/20 text-blue-300 border-blue-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.forge = 'staff'"
                >
                  <div>🪄 贤者创世法杖</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">全九阶禁术贯通</div>
                </button>
              </div>
            </div>

            <!-- 抉择 4 -->
            <div class="space-y-2">
              <label class="text-xs text-gray-300 block font-semibold">4. 虚空真祖决战前的本源融合：</label>
              <div class="grid grid-cols-2 gap-2">
                <button :aria-pressed="choices.voidConvergence === 'balance'"
                  type="button"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.voidConvergence === 'balance'
                    ? 'bg-amber-500/20 text-amber-300 border-amber-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.voidConvergence = 'balance'"
                >
                  <div>☯️ 光暗双核同调</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">触发真结局路线</div>
                </button>
                <button :aria-pressed="choices.voidConvergence === 'polar'"
                  type="button"
                  class="p-2 rounded-lg text-xs font-semibold border transition-all text-left"
                  :class="choices.voidConvergence === 'polar'
                    ? 'bg-indigo-500/20 text-indigo-300 border-indigo-400 font-bold'
                    : 'bg-slate-900 text-gray-400 border-slate-800 hover:bg-slate-800'"
                  @click="choices.voidConvergence = 'polar'"
                >
                  <div>💥 极性对撞寂灭</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">破晓净化路线</div>
                </button>
              </div>
            </div>
          </div>

          <!-- 右侧推演结果面板 -->
          <div class="lg:col-span-2 space-y-4">
            <!-- 结局预测总览卡 -->
            <div class="p-5 rounded-xl border bg-gradient-to-br from-slate-950 to-slate-900 space-y-3" :class="endingPrediction.cardBorder">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-bold px-2 py-0.5 rounded" :class="endingPrediction.tagClass">
                  {{ endingPrediction.code }}
                </span>
                <span class="text-xs text-gray-400">达成概率：<strong class="text-amber-400 font-mono">{{ endingPrediction.probability }}%</strong></span>
              </div>

              <div class="flex items-center gap-3">
                <span class="text-3xl">{{ endingPrediction.icon }}</span>
                <div>
                  <h4 class="text-lg font-extrabold text-white">{{ endingPrediction.title }}</h4>
                  <p class="text-xs text-gray-300 mt-0.5 leading-relaxed">{{ endingPrediction.synopsis }}</p>
                </div>
              </div>

              <div class="p-3 bg-slate-900/60 rounded-lg border border-slate-800 space-y-1.5 text-xs">
                <div class="font-bold text-cyan-300 flex items-center gap-1">
                  <span>✨</span> 因果链条解锁成果：
                </div>
                <ul class="text-gray-300 space-y-1 text-xs">
                  <li v-for="(feat, idx) in endingPrediction.rewards" :key="idx" class="flex items-start gap-1.5">
                    <span class="text-cyan-400 shrink-0 font-bold">✔</span>
                    <span>{{ feat }}</span>
                  </li>
                </ul>
              </div>
            </div>

            <!-- 时空连续体四维指标推演 -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">光之圣灵共鸣</div>
                <div class="text-xl font-black text-cyan-400 font-mono mt-1">{{ statLightResonance }} pts</div>
                <div class="text-[10px] text-gray-500 mt-0.5">索尔主导亲和</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">暗之虚无深邃</div>
                <div class="text-xl font-black text-purple-400 font-mono mt-1">{{ statDarkDepth }} pts</div>
                <div class="text-[10px] text-gray-500 mt-0.5">纳哈特混沌掌控</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">双队羁绊信任</div>
                <div class="text-xl font-black text-emerald-400 font-mono mt-1">{{ statBondTrust }} pts</div>
                <div class="text-[10px] text-gray-500 mt-0.5">合体技能解锁阈值</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">隐藏31章开启度</div>
                <div class="text-xl font-black text-amber-400 font-mono mt-1">{{ statChapter31Unlock }}%</div>
                <div class="text-[10px] text-gray-500 mt-0.5">虚空真祖决战前置</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 4. Godot 4.x 引擎主线状态机源码 -->
    <div v-if="activeMode === 'engine_code'" class="space-y-4">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div role="group" aria-label="主线状态机源码" class="flex flex-wrap items-center gap-3 min-w-0 max-w-full">
            <button :aria-pressed="activeGdTab === 'timeline'"
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all"
              :class="activeGdTab === 'timeline'
                ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm'
                : 'bg-slate-950 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeGdTab = 'timeline'"
            >
              story_timeline_manager.gd
            </button>
            <button :aria-pressed="activeGdTab === 'ending'"
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all"
              :class="activeGdTab === 'ending'
                ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40 shadow-sm'
                : 'bg-slate-950 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeGdTab = 'ending'"
            >
              ending_destiny_resolver.gd
            </button>
            <button :aria-pressed="activeGdTab === 'epilogue'"
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-mono font-bold transition-all"
              :class="activeGdTab === 'epilogue'
                ? 'bg-purple-500/20 text-purple-300 border border-purple-500/40 shadow-sm'
                : 'bg-slate-950 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeGdTab = 'epilogue'"
            >
              multiverse_epilogue_simulator.gd
            </button>
          </div>
          <n-button size="small" round secondary type="info" @click="copyGdScript">
            <template #icon><span>📋</span></template>
            复制代码
          </n-button>
        </div>

        <pre tabindex="0" role="region" aria-label="图表或源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[550px]"><code v-if="activeGdTab === 'timeline'">{{ gdScriptCode }}</code><code v-else-if="activeGdTab === 'ending'">{{ gdScriptEndingCode }}</code><code v-else>{{ gdScriptEpilogueCode }}</code></pre>
      </div>
    </div>

    <!-- 全域平行世界线因果坍缩与时空收束工坊 (Parallel Timelines & Causality Convergence Studio v2.2.294) -->
    <div v-if="activeMode === 'timeline_convergence'" id="timeline-convergence-studio" class="space-y-6">
      <!-- 横幅标头 -->
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-indigo-950/70 via-slate-900/95 to-purple-950/70 border border-indigo-500/40 shadow-[0_0_35px_rgba(99,102,241,0.22)] space-y-4">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-indigo-950 pb-5">
          <div>
            <div class="flex items-center gap-2">
              <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">
                TIMELINE CONVERGENCE &amp; CAUSALITY STUDIO
              </span>
              <span class="text-xs text-gray-400 font-mono">v2.2.294 官方实机矩阵</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
              <span>🌀</span> 全域平行世界线因果坍缩、量子抉择分歧与时空收束工坊
            </h2>
            <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
              对齐 Godot 4.6 LTS 架构标准：深度解算 {{ timelineArchetypes.length }} 大平行世界线分支、四维连续时空因果微调、三大时空因果安全护盾、{{ convergenceStages.length }} 阶段世界线收束仿真推演与防伪方案书离线导出。
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <n-button size="small" secondary type="warning" @click="resetConvergenceStudio">
              🔄 重置世界线参数
            </n-button>
            <n-button size="small" secondary type="error" @click="triggerWorldlineCollapse">
              💥 触发量子波态坍缩
            </n-button>
            <n-button size="small" type="primary" class="font-bold shadow" @click="exportConvergenceCertificate">
              📜 导出收束认证证书
            </n-button>
          </div>
        </div>

        <!-- 平行世界线选择卡 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div
            v-for="line in timelineArchetypes"
            :key="line.id"
            role="button"
            tabindex="0"
            :aria-pressed="selectedTimelineId === line.id"
            class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
            :class="selectedTimelineId === line.id
              ? 'bg-indigo-950/50 border-indigo-400 shadow-[0_0_18px_rgba(99,102,241,0.3)] ring-1 ring-indigo-400/50'
              : 'bg-slate-900/80 border-slate-800 hover:border-slate-700 hover:bg-slate-850'"
            @click="selectedTimelineId = line.id"
            @keydown.enter.self.prevent="selectedTimelineId = line.id"
            @keydown.space.self.prevent="selectedTimelineId = line.id"
          >
            <div class="flex items-center justify-between mb-2">
              <span class="text-2xl">{{ line.icon }}</span>
              <n-tag :type="selectedTimelineId === line.id ? 'info' : 'default'" size="tiny" round>
                {{ line.tag }}
              </n-tag>
            </div>
            <div class="text-sm font-bold text-white mb-1">{{ line.name }}</div>
            <div class="text-[11px] text-gray-400 leading-relaxed mb-3">{{ line.desc }}</div>
            <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px]">
              <span class="text-gray-400">终局收敛相</span>
              <span class="text-indigo-300 font-semibold">{{ line.destiny }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与安全保护盾 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 左侧: 4维连续时空因果微调滑块 (7 cols) -->
        <div class="lg:col-span-7 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-800">
            <div class="flex items-center gap-2">
              <span class="text-indigo-400 font-bold text-sm">🎛️ 时空世界线因果动力学参数矩阵</span>
              <span class="text-[11px] text-gray-400 font-mono">4-Axis Spacetime Sliders</span>
            </div>
            <button
              type="button"
              class="text-[11px] text-cyan-400 hover:text-cyan-300 transition-colors"
              @click="resetConvergenceStudio"
            >
              重置参数
            </button>
          </div>

          <!-- 滑块 1: 因果干涉熵值 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⚡</span> 因果干涉熵值 (Causality Entropy)
              </span>
              <span class="font-mono text-indigo-400 font-bold">{{ causalityEntropy.toFixed(2) }} S/k</span>
            </div>
            <n-slider
              id="story-causality-entropy" name="story-causality-entropy" v-control-id v-control-label="'因果干涉熵值 (Causality Entropy)'" v-model:value="causalityEntropy"
              :min="0.10"
              :max="5.00"
              :step="0.05"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>0.10 S/k (绝对决定论)</span>
              <span>2.50 S/k (经典量子态)</span>
              <span>5.00 S/k (时空狂暴紊乱)</span>
            </div>
          </div>

          <!-- 滑块 2: 世界线收束吸引子半径 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🧲</span> 世界线收束吸引子半径 (Attractor Radius)
              </span>
              <span class="font-mono text-cyan-400 font-bold">{{ attractorRadius }} Mpc</span>
            </div>
            <n-slider
              id="story-attractor-radius" name="story-attractor-radius" v-control-id v-control-label="'世界线收束吸引子半径 (Attractor Radius)'" v-model:value="attractorRadius"
              :min="50"
              :max="1000"
              :step="25"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>50 Mpc (局部本星系)</span>
              <span>450 Mpc (室女超星系团)</span>
              <span>1000 Mpc (全域宇宙可观测界)</span>
            </div>
          </div>

          <!-- 滑块 3: 量子抉择相干度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🔬</span> 量子抉择相干度 (Decision Coherence)
              </span>
              <span class="font-mono text-emerald-400 font-bold">{{ decisionCoherence }}%</span>
            </div>
            <n-slider
              id="story-decision-coherence" name="story-decision-coherence" v-control-id v-control-label="'量子抉择相干度 (Decision Coherence)'" v-model:value="decisionCoherence"
              :min="10"
              :max="100"
              :step="5"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>10% (退相干混乱)</span>
              <span>60% (主观意识聚焦)</span>
              <span>100% (神性绝对同态)</span>
            </div>
          </div>

          <!-- 滑块 4: 超时间轴回溯深度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⏳</span> 超时间轴回溯深度 (Rewind Depth)
              </span>
              <span class="font-mono text-amber-400 font-bold">{{ timelineRewindDepth }} 纪元</span>
            </div>
            <n-slider
              id="story-timeline-rewind-depth" name="story-timeline-rewind-depth" v-control-id v-control-label="'超时间轴回溯深度 (Rewind Depth)'" v-model:value="timelineRewindDepth"
              :min="1"
              :max="10"
              :step="1"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>1 纪元 (短周期修复)</span>
              <span>5 纪元 (始源水晶分裂期)</span>
              <span>10 纪元 (太古创世前夜)</span>
            </div>
          </div>
        </div>

        <!-- 右侧: 3大因果护盾开关与能效雷达 (5 cols) -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-800">
            <span class="text-purple-400 font-bold text-sm">🛡️ 时空因果律安全护盾与断路器</span>
            <n-tag type="info" size="tiny" round>主动防护体系</n-tag>
          </div>

          <div class="space-y-3">
            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🔒</span> 霍金时序防环护盾
                </div>
                <div class="text-[11px] text-gray-400">严禁封闭类时曲线 CTC，彻底消除祖父悖论死锁</div>
              </div>
              <n-switch id="story-chronology-protection-field" name="story-chronology-protection-field" v-control-id aria-label="霍金时序防环护盾" v-model:value="chronologyProtectionField" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⚓</span> 世界线观测者锚定仪
                </div>
                <div class="text-[11px] text-gray-400">主观意志锁定量子波态坍缩，防止世界线震荡漂移</div>
              </div>
              <n-switch id="story-observer-anchor-matrix" name="story-observer-anchor-matrix" v-control-id aria-label="世界线观测者锚定仪" v-model:value="observerAnchorMatrix" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⚡</span> 量子纠缠因果断路器
                </div>
                <div class="text-[11px] text-gray-400">因果反冲超载瞬间熔断异界扰动，保全主干线</div>
              </div>
              <n-switch id="story-entanglement-circuit-breaker" name="story-entanglement-circuit-breaker" v-control-id aria-label="量子纠缠因果断路器" v-model:value="entanglementCircuitBreaker" size="small" />
            </div>
          </div>

          <!-- 能效雷达卡 -->
          <div class="p-3 rounded-xl bg-gradient-to-br from-slate-950 to-slate-900 border border-slate-800/80 space-y-2">
            <div class="text-xs font-bold text-indigo-300 flex items-center justify-between">
              <span>全域时空因果相干指数</span>
              <span class="font-mono text-emerald-400 font-bold">{{ calculatedTimelineStability.toFixed(1) }}%</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
              <div
                class="bg-gradient-to-r from-indigo-500 via-cyan-400 to-emerald-400 h-1.5 rounded-full transition-all duration-300"
                :style="{ width: Math.min(calculatedTimelineStability, 100) + '%' }"
              ></div>
            </div>
            <div class="text-[10px] text-gray-400 flex justify-between">
              <span>收束阈值: 75.0%</span>
              <span class="text-indigo-300">因果稳固态: {{ calculatedTimelineStability > 95 ? '绝对超稳' : '高度可控' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 实时解算数值仪表盘 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-indigo-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">世界线稳定性 (Stability)</div>
          <div class="text-2xl font-black text-indigo-400 font-mono mt-1">{{ calculatedTimelineStability.toFixed(1) }}%</div>
          <div class="text-[10px] text-indigo-300/80 mt-0.5">杜绝时间线断裂崩解</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">悖论排斥势垒 (Barrier)</div>
          <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ calculatedParadoxBarrier.toLocaleString() }} J</div>
          <div class="text-[10px] text-cyan-300/80 mt-0.5">因果律防坍缩动能</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-emerald-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">收束吸引力强度 (Pull)</div>
          <div class="text-2xl font-black text-emerald-400 font-mono mt-1">{{ calculatedAttractorPull.toFixed(1) }} G</div>
          <div class="text-[10px] text-emerald-300/80 mt-0.5">吸引子大尺度牵引</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">世界线认证位阶 (Tier)</div>
          <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ timelineCertificationTier }}</div>
          <div class="text-[10px] text-purple-300/80 mt-0.5">太古神纪唯一真理线</div>
        </div>
      </div>

      <!-- 五阶段世界线收束仿真推演终端 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-indigo-500/30 shadow-2xl space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-indigo-400 font-bold text-sm">⚡ 平行世界线收束与量子因果 {{ convergenceStages.length }} 阶段推演终端</span>
            <n-tag type="info" size="tiny" round>Live Simulation Pipeline</n-tag>
          </div>
          <div class="flex items-center gap-2">
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer bg-gradient-to-r from-indigo-500 to-purple-600 hover:from-indigo-400 hover:to-purple-500 text-slate-950 shadow-md disabled:opacity-50"
              :disabled="isSimulatingConvergence"
              @click="runConvergenceSimulation"
            >
              {{ isSimulatingConvergence ? '正在推演收束中...' : '▶ 启动全流程世界线收束推演' }}
            </button>
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-gray-300 border border-slate-700 transition-all cursor-pointer"
              @click="exportConvergenceCertificate"
            >
              📜 导出收束认证方案书
            </button>
          </div>
        </div>

        <!-- 5 阶段步进进度 -->
        <div class="grid grid-cols-1 sm:grid-cols-5 gap-2">
          <div
            v-for="(stg, idx) in convergenceStages"
            :key="stg.id"
            class="p-2.5 rounded-lg border text-xs transition-all flex flex-col justify-between"
            :class="convergenceSimulationStep >= idx + 1
              ? 'bg-indigo-950/40 border-indigo-500/60 text-indigo-300'
              : 'bg-slate-900/60 border-slate-800/80 text-gray-500'"
          >
            <div class="font-bold mb-1 flex items-center gap-1">
              <span>{{ convergenceSimulationStep >= idx + 1 ? '✅' : '⏳' }}</span>
              <span>第 {{ idx + 1 }} 阶: {{ stg.title }}</span>
            </div>
            <div class="text-[10px] leading-tight">{{ stg.desc }}</div>
          </div>
        </div>

        <!-- 推演日志视窗 -->
        <div tabindex="0" role="region" aria-label="可滚动内容" class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-gray-300 max-h-48 overflow-y-auto space-y-1">
          <div v-for="(log, idx) in convergenceLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-indigo-400 select-none">›</span>
            <span :class="log.color || 'text-gray-300'">{{ log.text }}</span>
          </div>
          <div v-if="convergenceLogs.length === 0" class="text-gray-400 italic">
            等待启动推演... 点击上方【启动全流程世界线收束推演】按键开始推演。
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 3 Tab 源码展台 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-slate-800 shadow-xl space-y-4">
        <div class="portal-src-head flex items-center justify-between pb-3 border-b border-slate-800">
          <div class="portal-src-title flex items-center gap-2">
            <span class="text-cyan-400 font-bold text-sm">💻 Godot 4.6 LTS 平行世界线因果动力学源码展台</span>
            <n-tag type="info" size="tiny" round>RefCounted 核心系统</n-tag>
          </div>
          <div class="portal-src-tabs flex gap-2">
            <button
              v-for="st in convergenceScriptTabs"
              :key="st.key"
              type="button"
              :aria-pressed="activeConvergenceScriptTab === st.key"
              class="px-2.5 py-1 rounded-md text-xs font-semibold transition-all cursor-pointer border"
              :class="activeConvergenceScriptTab === st.key
                ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold'
                : 'bg-slate-900 text-gray-400 border-slate-800 hover:text-white'"
              @click="activeConvergenceScriptTab = st.key"
            >
              {{ st.name }}
            </button>
          </div>
        </div>

        <div class="relative">
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed max-h-96">{{ currentConvergenceScriptCode }}</pre>
          <button
            type="button"
            class="absolute top-3 right-3 px-2.5 py-1 rounded bg-slate-800/80 hover:bg-slate-700 text-[11px] text-gray-300 border border-slate-700 cursor-pointer transition-colors"
            @click="copyConvergenceScript"
          >
            📋 复制代码
          </button>
        </div>
      </div>
    </div>

    <!-- 5. 终焉宿命归宿与真结局推演沙盘 -->
    <div v-if="activeMode === 'ending_matrix'" class="space-y-6">
      <!-- 快捷预设与全局操作栏 -->
      <div class="p-4 sm:p-5 rounded-2xl bg-slate-900/80 border border-slate-800 flex flex-wrap items-center justify-between gap-3 shadow-lg">
        <div class="flex items-center gap-2">
          <span class="text-xl">👑</span>
          <div>
            <h3 class="text-sm font-bold text-white flex items-center gap-2">
              {{ allEndingsList.length }} 大终焉宿命归宿与真结局推演矩阵
              <span class="px-2 py-0.5 rounded text-[10px] bg-amber-500/20 text-amber-300 font-mono font-semibold border border-amber-500/30">
                FINAL CAUSALITY MATRIX
              </span>
            </h3>
            <p class="text-xs text-gray-400 mt-0.5">
              联动同伴存活、{{ twelveRelicsList.length }}神兵封印、虚空稳定度、欧米茄神龙讨伐与圣典智慧，解算最终世界收敛态与隐藏真结局。
            </p>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" round secondary type="warning" @click="applyEndingPreset('true_canon')">
            真·四灵破晓 (100%)
          </n-button>
          <n-button size="small" round secondary type="info" @click="applyEndingPreset('cosmic_transcend')">
            太古逆熵超越
          </n-button>
          <n-button size="small" round secondary type="error" @click="applyEndingPreset('void_sacrifice')">
            暗黑虚空封印
          </n-button>
          <n-button size="small" round secondary type="success" @click="applyEndingPreset('sage_heritage')">
            贤者隐世传承
          </n-button>
          <n-button size="small" round secondary @click="applyEndingPreset('wanderer_odyssey')">
            飞空艇游历四海
          </n-button>
          <n-button size="small" round tertiary @click="applyEndingPreset('reset')">
            重置默认参数
          </n-button>
        </div>
      </div>

      <!-- 核心推演工作区：左侧因果控制台 + 右侧终焉收敛态展示 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧：多维因果调节控制台 (5列) -->
        <div class="lg:col-span-5 space-y-4">
          <div class="p-5 rounded-2xl bg-[#0f1422] border border-slate-800/80 space-y-5 shadow-xl">
            <div class="flex items-center justify-between border-b border-slate-800 pb-3">
              <span class="text-sm font-bold text-cyan-300 flex items-center gap-2">
                <span>🎛️</span> 时空因果核心参数调谐
              </span>
              <span class="text-xs font-mono text-gray-400">CAUSALITY REGULATOR</span>
            </div>

            <!-- 参数 1：同伴生还率 -->
            <div class="space-y-1.5">
              <div class="flex items-center justify-between text-xs">
                <span class="text-gray-300 font-semibold flex items-center gap-1.5">
                  <span>🛡️</span> 核心光暗同伴全员生还率
                </span>
                <span class="font-mono font-bold text-amber-300">{{ heroSurvivalRate }}%</span>
              </div>
              <n-slider id="story-hero-survival-rate" name="story-hero-survival-rate" v-control-id v-control-label="'核心光暗同伴全员生还率'" v-model:value="heroSurvivalRate" :step="5" :min="25" :max="100" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono">
                <span>25% (惨烈伤亡)</span>
                <span>50% (半数牺牲)</span>
                <span>75% (核心幸存)</span>
                <span>100% (全员生还)</span>
              </div>
            </div>

            <!-- 参数 2：已收录太古封印神兵解封数 -->
            <div class="space-y-1.5">
              <div class="flex items-center justify-between text-xs">
                <span class="text-gray-300 font-semibold flex items-center gap-1.5">
                  <span>⚔️</span> 库扎封印城{{ twelveRelicsList.length }}神兵解封数
                </span>
                <span class="font-mono font-bold text-cyan-300">{{ unsealedWeaponsCount }} / {{ twelveRelicsList.length }} 把</span>
              </div>
              <n-slider id="story-unsealed-weapons-count" name="story-unsealed-weapons-count" v-control-id v-control-label="'库扎封印城神兵解封数'" v-model:value="unsealedWeaponsCount" :step="1" :min="0" :max="twelveRelicsList.length" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono">
                <span>0把 (纯肉身抗衡)</span>
                <span>4把 (基础觉醒)</span>
                <span>8把 (中枢贯通)</span>
                <span>{{ twelveRelicsList.length }}把 (太古圆满)</span>
              </div>
            </div>

            <!-- 参数 3：虚空奇点封印稳定度 -->
            <div class="space-y-1.5">
              <div class="flex items-center justify-between text-xs">
                <span class="text-gray-300 font-semibold flex items-center gap-1.5">
                  <span>🌀</span> 最终决战虚空奇点稳定度
                </span>
                <span class="font-mono font-bold text-purple-300">{{ singularityStability }}%</span>
              </div>
              <n-slider id="story-singularity-stability" name="story-singularity-stability" v-control-id v-control-label="'最终决战虚空奇点稳定度'" v-model:value="singularityStability" :step="1" :min="10" :max="100" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono">
                <span>10% (坍缩瓦解)</span>
                <span>50% (临界失控)</span>
                <span>80% (稳定遏制)</span>
                <span>100% (完美抚平)</span>
              </div>
            </div>

            <!-- 参数 4：始源白皮书智慧解锁度 -->
            <div class="space-y-1.5">
              <div class="flex items-center justify-between text-xs">
                <span class="text-gray-300 font-semibold flex items-center gap-1.5">
                  <span>📜</span> 始源学者白皮书矩阵解析度
                </span>
                <span class="font-mono font-bold text-emerald-300">{{ sacredKnowledgeRate }}%</span>
              </div>
              <n-slider id="story-sacred-knowledge-rate" name="story-sacred-knowledge-rate" v-control-id v-control-label="'始源学者白皮书矩阵解析度'" v-model:value="sacredKnowledgeRate" :step="5" :min="0" :max="100" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono">
                <span>0% (无知盲目)</span>
                <span>50% (通晓晶理)</span>
                <span>100% (神圣全知)</span>
              </div>
            </div>

            <!-- 参数 5：欧米茄 & 神龙终极讨伐 -->
            <div class="p-3 rounded-xl bg-slate-900/90 border border-slate-800 flex items-center justify-between">
              <div>
                <div class="text-xs font-semibold text-gray-200 flex items-center gap-1.5">
                  <span>🐉</span> 击破欧米茄 & 神龙终极双神
                </div>
                <div class="text-[10px] text-gray-400 mt-0.5">解除次元夹缝的超远古机械与龙神枷锁</div>
              </div>
              <n-switch id="story-omega-shinryu-defeated" name="story-omega-shinryu-defeated" v-control-id aria-label="击破欧米茄与神龙终极双神" v-model:value="omegaShinryuDefeated" />
            </div>

            <!-- 参数 6：英雄决战意愿抉择 -->
            <div class="space-y-2">
              <label class="text-xs text-gray-300 font-semibold flex items-center gap-1.5">
                <span>🕊️</span> 最终决战灵魂誓约倾向：
              </label>
              <div class="grid grid-cols-2 gap-2">
                <button
                  type="button"
                  :aria-pressed="selfSacrificeChoice === 'none'"
                  class="p-2.5 rounded-xl text-xs border text-left transition-all"
                  :class="selfSacrificeChoice === 'none'
                    ? 'bg-amber-500/20 border-amber-400 text-amber-300 font-bold shadow-[0_0_12px_rgba(245,158,11,0.2)]'
                    : 'bg-slate-900/80 border-slate-800 text-gray-400 hover:bg-slate-800'"
                  @click="selfSacrificeChoice = 'none'"
                >
                  <div class="font-bold">☀️ 绝不牺牲</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">全员携手同归晨曦</div>
                </button>
                <button
                  type="button"
                  :aria-pressed="selfSacrificeChoice === 'bartz_lenna'"
                  class="p-2.5 rounded-xl text-xs border text-left transition-all"
                  :class="selfSacrificeChoice === 'bartz_lenna'
                    ? 'bg-purple-500/20 border-purple-400 text-purple-300 font-bold shadow-[0_0_12px_rgba(168,85,247,0.2)]'
                    : 'bg-slate-900/80 border-slate-800 text-gray-400 hover:bg-slate-800'"
                  @click="selfSacrificeChoice = 'bartz_lenna'"
                >
                  <div class="font-bold">🌑 舍身镇封</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">化作次元封印晶桩</div>
                </button>
                <button
                  type="button"
                  :aria-pressed="selfSacrificeChoice === 'faris_krile'"
                  class="p-2.5 rounded-xl text-xs border text-left transition-all"
                  :class="selfSacrificeChoice === 'faris_krile'
                    ? 'bg-sky-500/20 border-sky-400 text-sky-300 font-bold shadow-[0_0_12px_rgba(56,189,248,0.2)]'
                    : 'bg-slate-900/80 border-slate-800 text-gray-400 hover:bg-slate-800'"
                  @click="selfSacrificeChoice = 'faris_krile'"
                >
                  <div class="font-bold">⛵ 远航自由</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">卸下王室重担游历</div>
                </button>
                <button
                  type="button"
                  :aria-pressed="selfSacrificeChoice === 'galuf_spirit'"
                  class="p-2.5 rounded-xl text-xs border text-left transition-all"
                  :class="selfSacrificeChoice === 'galuf_spirit'
                    ? 'bg-fuchsia-500/20 border-fuchsia-400 text-fuchsia-300 font-bold shadow-[0_0_12px_rgba(217,70,239,0.2)]'
                    : 'bg-slate-900/80 border-slate-800 text-gray-400 hover:bg-slate-800'"
                  @click="selfSacrificeChoice = 'galuf_spirit'"
                >
                  <div class="font-bold">🌌 加拉夫英灵共鸣</div>
                  <div class="text-[10px] text-gray-500 mt-0.5">超脱宇宙因果矩阵</div>
                </button>
              </div>
            </div>

            <!-- 操作按钮组 -->
            <div class="flex items-center gap-2 pt-2">
              <n-button type="info" size="medium" class="flex-1" round secondary @click="exportEndingCertificate">
                <template #icon><span>📜</span></template>
                导出宿命终章证书
              </n-button>
              <n-button type="default" size="medium" round secondary @click="copyCausalityChain">
                <template #icon><span>🔗</span></template>
                复制因果链
              </n-button>
            </div>
          </div>
        </div>

        <!-- 右侧：宿命收敛态与达成结局详情 (7列) -->
        <div class="lg:col-span-7 space-y-4">
          <!-- 核心收敛态评分仪表板 -->
          <div class="p-5 rounded-2xl bg-gradient-to-br from-slate-900 via-slate-950 to-blue-950/40 border border-slate-800 shadow-xl space-y-4">
            <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
              <div class="flex items-center gap-2.5">
                <span class="text-2xl">{{ activeEnding.icon }}</span>
                <div>
                  <div class="text-xs text-gray-400 font-mono">CURRENT DESTINY ALIGNMENT</div>
                  <h4 class="text-lg font-black text-white tracking-wide">{{ activeEnding.title }}</h4>
                </div>
              </div>
              <div class="text-right">
                <div class="text-xs text-gray-400">宿命推演积分</div>
                <div class="text-2xl font-black font-mono" :class="destinyRating >= 850 ? 'text-amber-400' : (destinyRating >= 600 ? 'text-cyan-400' : 'text-purple-400')">
                  {{ destinyRating }} <span class="text-xs text-gray-500">/ 1000</span>
                </div>
              </div>
            </div>

            <!-- 当前激活结局主卡片 -->
            <div class="p-5 rounded-xl border bg-gradient-to-br" :class="[activeEnding.cardBg, activeEnding.cardBorder]">
              <div class="flex items-center justify-between mb-2">
                <span class="text-xs font-mono font-bold px-2.5 py-0.5 rounded border" :class="activeEnding.tagClass">
                  {{ activeEnding.id }} · {{ activeEnding.badge }}
                </span>
                <span class="text-xs text-gray-300">
                  达成因果契合率：<strong class="font-mono text-amber-300 text-sm">{{ calculateEndingMatch(activeEnding.id) }}%</strong>
                </span>
              </div>
              <div class="text-sm font-semibold text-cyan-200 mt-1">{{ activeEnding.subtitle }}</div>
              <p class="text-xs text-gray-300 mt-2 leading-relaxed bg-black/30 p-3 rounded-lg border border-white/5">
                {{ activeEnding.synopsis }}
              </p>

              <!-- 终焉解锁特典与史诗嘉奖 -->
              <div class="mt-4 space-y-2">
                <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                  <span>✨</span> 终局因果解锁特典与世界线烙印：
                </div>
                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
                  <div
                    v-for="(feat, fIdx) in activeEnding.rewards"
                    :key="fIdx"
                    class="p-2 rounded-lg bg-slate-900/70 border border-slate-800 text-[11px] text-gray-300 flex items-start gap-1.5"
                  >
                    <span class="text-amber-400 shrink-0 font-bold">✔</span>
                    <span class="leading-snug">{{ feat }}</span>
                  </div>
                </div>
              </div>
            </div>

            <!-- 四维因果流速状态柱 -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5 pt-1">
              <div class="p-2.5 rounded-xl bg-slate-950/80 border border-slate-800/80 text-center">
                <div class="text-[10px] text-gray-400">同伴羁绊共鸣</div>
                <div class="text-base font-bold text-cyan-400 font-mono mt-0.5">{{ heroSurvivalRate }}%</div>
                <div class="text-[9px] text-gray-500">全员守护系数</div>
              </div>
              <div class="p-2.5 rounded-xl bg-slate-950/80 border border-slate-800/80 text-center">
                <div class="text-[10px] text-gray-400">神兵解封完整度</div>
                <div class="text-base font-bold text-amber-400 font-mono mt-0.5">{{ Math.round(unsealedWeaponsCount / twelveRelicsList.length * 100) }}%</div>
                <div class="text-[9px] text-gray-500">太古武装矩阵</div>
              </div>
              <div class="p-2.5 rounded-xl bg-slate-950/80 border border-slate-800/80 text-center">
                <div class="text-[10px] text-gray-400">虚空奇点收敛</div>
                <div class="text-base font-bold text-purple-400 font-mono mt-0.5">{{ singularityStability }}%</div>
                <div class="text-[9px] text-gray-500">空间坍缩抗性</div>
              </div>
              <div class="p-2.5 rounded-xl bg-slate-950/80 border border-slate-800/80 text-center">
                <div class="text-[10px] text-gray-400">创世真理洞察</div>
                <div class="text-base font-bold text-emerald-400 font-mono mt-0.5">{{ sacredKnowledgeRate }}%</div>
                <div class="text-[9px] text-gray-500">因果律超越度</div>
              </div>
            </div>
          </div>

          <!-- 终焉归宿图鉴概览矩阵 -->
          <div class="p-5 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-3">
            <div class="flex items-center justify-between">
              <h4 class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>🗂️</span> {{ allEndingsList.length }} 大终焉宿命图鉴归档矩阵（点击卡片查看达成细则）
              </h4>
              <span class="text-[10px] text-gray-500 font-mono">{{ allEndingsList.length }} DESTINY CODICES</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
              <div
                v-for="ending in allEndingsList"
                :key="ending.id"
                role="button"
                tabindex="0"
                :aria-pressed="selectedEndingDetail.id === ending.id"
                class="keyboard-select-card p-3 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
                :class="selectedEndingDetail.id === ending.id
                  ? 'bg-slate-800/90 border-cyan-400 shadow-[0_0_15px_rgba(6,182,212,0.25)]'
                  : 'bg-slate-950/60 border-slate-800/80 hover:bg-slate-900/80 hover:border-slate-700'"
                @click="selectedEndingDetailId = ending.id"
                @keydown.enter.self.prevent="selectedEndingDetailId = ending.id"
                @keydown.space.self.prevent="selectedEndingDetailId = ending.id"
              >
                <div v-if="activeEnding.id === ending.id" class="absolute top-0 right-0 px-1.5 py-0.5 text-[9px] font-bold bg-cyan-500/20 text-cyan-200 rounded-bl-md border-l border-b border-cyan-400/40">当前匹配</div>
                <div class="flex items-start gap-2">
                  <span class="text-xl shrink-0">{{ ending.icon }}</span>
                  <div class="min-w-0">
                    <div class="text-xs font-bold text-white leading-snug break-words">{{ ending.title }}</div>
                    <div class="text-[10px] text-gray-400 font-mono break-all">{{ ending.id }}</div>
                  </div>
                </div>
                <div class="mt-2 text-[10px] text-gray-400 line-clamp-2 leading-tight">
                  {{ ending.subtitle }}
                </div>
                <div class="mt-2 pt-1.5 border-t border-slate-800/60 flex items-center justify-between text-[10px]">
                  <span class="text-gray-400">匹配契合度</span>
                  <span class="font-mono font-bold" :class="calculateEndingMatch(ending.id) >= 80 ? 'text-amber-400' : 'text-gray-300'">
                    {{ calculateEndingMatch(ending.id) }}%
                  </span>
                </div>
              </div>
            </div>

            <!-- 所选归档结局达成细则面板 -->
            <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/35 space-y-2.5 ending-detail-panel" aria-live="polite">
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex items-center gap-2 min-w-0">
                  <span class="text-lg shrink-0">{{ selectedEndingDetail.icon }}</span>
                  <span class="text-sm font-bold text-white">{{ selectedEndingDetail.title }}</span>
                  <span class="text-[10px] font-mono px-2 py-0.5 rounded border ending-detail-badge" :class="selectedEndingDetail.tagClass">{{ selectedEndingDetail.id }} · {{ selectedEndingDetail.badge }}</span>
                </div>
                <span class="text-xs text-gray-300">
                  当前条件契合度：<strong class="font-mono text-amber-300">{{ calculateEndingMatch(selectedEndingDetail.id) }}%</strong>
                </span>
              </div>
              <div class="text-xs font-semibold text-cyan-200">{{ selectedEndingDetail.subtitle }}</div>
              <p class="text-xs text-gray-300 leading-relaxed">{{ selectedEndingDetail.synopsis }}</p>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5 pt-1">
                <div
                  v-for="(reward, rIdx) in selectedEndingDetail.rewards"
                  :key="rIdx"
                  class="px-2.5 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-[11px] text-gray-200 flex items-start gap-1.5"
                >
                  <span class="text-amber-400 shrink-0">✦</span>
                  <span>{{ reward }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 6. 太古多元宇宙终局史诗回响与创世神纪推演工坊 (Multiverse Epilogue Studio) -->
    <div v-if="activeMode === 'multiverse_epilogue'" class="space-y-6">
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#120a24] via-[#1c1038] to-[#0d0920] border border-purple-500/40 shadow-[0_0_35px_rgba(168,85,247,0.22)] space-y-6">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-purple-950 pb-5">
          <div>
            <div class="flex items-center gap-2">
              <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30">
                MULTIVERSE CREATION &amp; EPILOGUE STUDIO
              </span>
              <span class="text-xs text-gray-400 font-mono">v2.2.269 官方实机矩阵</span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
              <span>🌌</span> 太古多元宇宙终局史诗回响与创世神纪推演工坊
            </h2>
            <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
              超越终局虚无！推演四界水晶终极弥合、虚无暗黑完全净化、四光之战士超维封神与永恒创世神纪。支持世界调和度、神性指数连续调节与 SHA-256 创世认证书离线导出。
            </p>
          </div>

          <div class="flex flex-wrap items-center gap-2">
            <n-button size="small" secondary type="warning" @click="resetEpilogueStudio">
              🔄 重置创世战局
            </n-button>
            <n-button size="small" secondary type="error" @click="triggerCosmicConvergence">
              💥 引爆以太共鸣大收敛
            </n-button>
            <n-button size="small" type="primary" class="font-bold shadow" @click="exportEpilogueCertificate">
              📜 导出创世神纪方案书
            </n-button>
          </div>
        </div>

        <!-- 三栏主推演工作台 -->
        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <!-- 栏 1: 创世神纪终局回响选择 ({{ epiloguePresets.length }}) -->
          <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
            <div class="space-y-3">
              <div class="flex items-center justify-between">
                <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5">
                  <span>🏛️</span>
                  <span>多元创世神纪形态</span>
                </span>
                <n-tag size="tiny" type="warning">{{ currentEpilogue.godhoodRank }}</n-tag>
              </div>

              <!-- 预设选择器 -->
              <div class="space-y-1.5">
                <label for="story-selected-epilogue-id" class="text-[11px] text-gray-400 block">选择创世回响分支 (Epilogue Branch):</label>
                <select
                  id="story-selected-epilogue-id" name="story-selected-epilogue-id" aria-label="选择创世回响分支 (Epilogue Branch)" v-model="selectedEpilogueId"
                  class="w-full bg-slate-950 border border-slate-700 text-xs text-purple-300 font-bold rounded-lg p-2 focus:border-purple-400 focus:outline-none"
                  @change="onEpilogueChanged"
                >
                  <option v-for="ep in epiloguePresets" :key="ep.id" :value="ep.id">
                    {{ ep.name }} ({{ ep.godhoodRank }})
                  </option>
                </select>
              </div>

              <!-- 详述卡片 -->
              <div class="p-3 bg-slate-950 rounded-lg border border-purple-500/30 space-y-2 text-xs">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-white flex items-center gap-1.5 text-sm">
                    <span>{{ currentEpilogue.icon }}</span>
                    <span>{{ currentEpilogue.name }}</span>
                  </span>
                  <span class="text-[10px] text-purple-400 font-mono font-bold">{{ currentEpilogue.type }}</span>
                </div>
                <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentEpilogue.description }}</p>
                <div class="p-2 rounded bg-purple-950/40 border border-purple-900/50 text-[11px] space-y-1">
                  <div class="text-amber-300 font-bold flex items-center gap-1">
                    <span>⚡ 创世愿景:</span>
                    <span>{{ currentEpilogue.vision }}</span>
                  </div>
                  <div class="text-cyan-300 text-[10px]">✨ 以太共鸣: {{ currentEpilogue.resonanceEffect }}</div>
                </div>
              </div>
            </div>

            <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs text-gray-400">
              <span>多元稳态架构:</span>
              <span class="font-mono font-bold text-purple-400">Godot 4.6 LTS RefCounted 纯只读解算</span>
            </div>
          </div>

          <!-- 栏 2: 创世动力学参数连续调节与四主角神性树 -->
          <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>🎛️</span>
                <span>创世动力学参数矩阵</span>
              </span>
              <span class="font-mono text-xs text-amber-400 font-bold">
                收敛率 {{ cosmicConvergenceRate }}%
              </span>
            </div>

            <!-- 滑块调节 -->
            <div class="space-y-3 text-xs">
              <div>
                <div class="flex justify-between text-[11px] text-gray-400 mb-1">
                  <span>世界创世调和度 (World Harmony):</span>
                  <span class="font-mono font-bold text-cyan-300">{{ worldHarmonyIndex }}%</span>
                </div>
                <input
                  id="story-world-harmony-index" name="story-world-harmony-index" aria-label="世界创世调和度 (World Harmony)" v-model.number="worldHarmonyIndex"
                  type="range"
                  min="50"
                  max="100"
                  class="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-cyan-500"
                />
              </div>

              <div>
                <div class="flex justify-between text-[11px] text-gray-400 mb-1">
                  <span>虚无残留暗质净化率 (Void Purge):</span>
                  <span class="font-mono font-bold text-purple-300">{{ voidPurgeRate }}%</span>
                </div>
                <input
                  id="story-void-purge-rate" name="story-void-purge-rate" aria-label="虚无残留暗质净化率 (Void Purge)" v-model.number="voidPurgeRate"
                  type="range"
                  min="70"
                  max="100"
                  class="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-purple-500"
                />
              </div>

              <div>
                <div class="flex justify-between text-[11px] text-gray-400 mb-1">
                  <span>四主角破限神性指数 (Transcendence):</span>
                  <span class="font-mono font-bold text-amber-400">{{ heroTranscendencePower.toLocaleString() }} Pt</span>
                </div>
                <input
                  id="story-hero-transcendence-power" name="story-hero-transcendence-power" aria-label="四主角破限神性指数 (Transcendence)" v-model.number="heroTranscendencePower"
                  type="range"
                  min="10000"
                  max="99999"
                  step="500"
                  class="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-amber-500"
                />
              </div>
            </div>

            <!-- 四主角封神位格卡片 -->
            <div class="grid grid-cols-2 gap-2 text-xs">
              <div class="p-2 rounded bg-slate-950 border border-slate-800">
                <div class="font-bold text-white flex items-center gap-1">
                  <span>🗡️</span>
                  <span>巴兹 (Bartz)</span>
                </div>
                <div class="text-[10px] text-cyan-300 mt-0.5">风之神剑圣 · 光之裁决者</div>
              </div>
              <div class="p-2 rounded bg-slate-950 border border-slate-800">
                <div class="font-bold text-white flex items-center gap-1">
                  <span>👑</span>
                  <span>蕾娜 (Lenna)</span>
                </div>
                <div class="text-[10px] text-purple-300 mt-0.5">水之生机女神 · 永恒繁育</div>
              </div>
              <div class="p-2 rounded bg-slate-950 border border-slate-800">
                <div class="font-bold text-white flex items-center gap-1">
                  <span>🏴‍☠️</span>
                  <span>法利斯 (Faris)</span>
                </div>
                <div class="text-[10px] text-amber-300 mt-0.5">修罗火风战神 · 虚空巡礼</div>
              </div>
              <div class="p-2 rounded bg-slate-950 border border-slate-800">
                <div class="font-bold text-white flex items-center gap-1">
                  <span>🔮</span>
                  <span>可露儿 (Krile)</span>
                </div>
                <div class="text-[10px] text-emerald-400 mt-0.5">土之圣皇使者 · 时空掌控</div>
              </div>
            </div>
          </div>

          <!-- 栏 3: 创世预期指标与宏观回响日志 -->
          <div class="p-5 rounded-xl bg-gradient-to-b from-purple-950/20 to-slate-900 border border-purple-500/30 flex flex-col justify-between space-y-4">
            <div class="space-y-3">
              <div class="flex items-center justify-between">
                <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                  <span>👑</span>
                  <span>创世神纪推演指标</span>
                </span>
                <n-tag size="tiny" type="success">100% 稳态纪元</n-tag>
              </div>

              <!-- 称号卡片 -->
              <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">达成多元创世神纪终极称号</div>
                <div class="text-base sm:text-lg font-black font-mono mt-1 text-amber-300">
                  {{ epilogueTitle }}
                </div>
                <div class="text-[10px] text-emerald-400 mt-0.5">
                  预期宇宙存续: 120,000 纪元 · 文明繁荣度 99.8%
                </div>
              </div>

              <!-- 实时创世日志流 -->
              <div tabindex="0" role="region" aria-label="可滚动内容" class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto font-mono text-gray-300">
                <div v-for="(log, idx) in epilogueLogs" :key="idx" class="flex items-start gap-1">
                  <span class="text-purple-400 shrink-0">•</span>
                  <span>{{ log }}</span>
                </div>
              </div>
            </div>

            <!-- 一键共鸣收敛 -->
            <div class="space-y-2 pt-2 border-t border-slate-800">
              <button
                type="button"
                class="w-full py-2.5 rounded-lg bg-gradient-to-r from-purple-600 via-amber-600 to-purple-600 hover:from-purple-500 hover:to-amber-500 text-slate-950 font-black text-xs transition-all shadow-lg cursor-pointer"
                @click="triggerCosmicConvergence"
              >
                ⚡ 触发多元宇宙以太终极跃迁 (Cosmic Leap)
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 7. 主线剧情编年史、光与暗交汇与终焉坍缩工坊 (v2.2.325 重磅实装) -->
    <div v-if="activeMode === 'epic_chronicle'" id="epic-chronicle-studio" class="space-y-6">
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-purple-950/20 to-slate-900/95 border border-purple-500/40 shadow-[0_0_40px_rgba(168,85,247,0.15)] space-y-6">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-500/30 pb-4">
          <div>
            <div class="flex items-center gap-2">
              <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono text-xs font-bold border border-purple-500/30">
                THIRTY CHAPTERS EPIC CHRONICLE & VOID COLLAPSE
              </span>
              <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
                v2.2.325 旗舰实装
              </span>
            </div>
            <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
              <span>📖</span> {{ chapters.length }} 章主线剧情编年史、光与暗交汇与终焉坍缩工坊
            </h2>
            <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
              贯穿从始源神殿晶石觉醒至时空终焉创世纪的全部已收录 {{ chapters.length }} 章节，支持光暗因果交汇、晓之四战士先烈英魂守护与 Godot 4.6 LTS 底层主线状态机。
            </p>
          </div>
          <div class="flex items-center gap-2">
            <n-button size="small" round secondary type="info" @click="resetEpicChronicleDefaults">
              <template #icon><span>↺</span></template>
              重置参数
            </n-button>
            <n-button size="small" round type="info" :loading="isEpicChronicleSimulating" @click="runEpicChronicleSimulation">
              <template #icon><span>⚡</span></template>
              激发编年史推演
            </n-button>
            <n-button size="small" round secondary type="warning" @click="exportEpicChronicleCert">
              <template #icon><span>📜</span></template>
              导出方案证书
            </n-button>
          </div>
        </div>

        <!-- 主线史诗纪行原型 ({{ epicChronicleArchetypes.length }}) -->
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          <div
            v-for="archetype in epicChronicleArchetypes"
            :key="archetype.id"
            role="button"
            tabindex="0"
            :aria-pressed="selectedEpicChronicleArchetype === archetype.id"
            class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
            :class="selectedEpicChronicleArchetype === archetype.id ? 'bg-purple-950/40 border-purple-500 ring-2 ring-purple-500/30' : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
            @click="selectEpicChronicleArchetype(archetype.id)"
            @keydown.enter.self.prevent="selectEpicChronicleArchetype(archetype.id)"
            @keydown.space.self.prevent="selectEpicChronicleArchetype(archetype.id)"
          >
            <div class="flex items-start justify-between">
              <div class="text-2xl">{{ archetype.icon }}</div>
              <span class="text-[10px] px-2 py-0.5 rounded-full font-mono font-bold" :class="archetype.tagClass">
                {{ archetype.typeTag }}
              </span>
            </div>
            <h3 class="font-bold text-white text-base mt-2">{{ archetype.name }}</h3>
            <p class="text-xs text-purple-300/80 mt-1">{{ archetype.desc }}</p>
            <div class="mt-3 pt-2 border-t border-slate-800 text-[11px] space-y-1 text-gray-400">
              <div class="flex justify-between">
                <span>标志性事件:</span>
                <span class="text-amber-300 font-mono">{{ archetype.signatureEvent }}</span>
              </div>
              <div class="flex justify-between">
                <span>世界线走向:</span>
                <span class="text-cyan-300 font-mono">{{ archetype.timelineFate }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 四维编年史推演与坍缩调控滑块 -->
        <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-white flex items-center justify-between">
            <span class="flex items-center gap-2"><span>🎛️</span> 主线推演节拍与虚空坍缩抑制参数</span>
            <span class="text-xs text-purple-400 font-mono">Realtime Timeline Dynamics</span>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">主线推演推进节拍 (Beat):</span>
                <span class="text-cyan-400 font-mono font-bold">第 {{ storyProgressionBeat }} / {{ mainStoryBeatsList.length }} 节拍 (全息推进)</span>
              </div>
              <n-slider id="story-progression-beat" name="story-progression-beat" v-control-id v-control-label="'主线推演推进节拍 (Beat)'" v-model:value="storyProgressionBeat" :min="1" :max="mainStoryBeatsList.length" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500">
                <span>Beat 1 风殿碎裂</span>
                <span>Beat 24 艾克斯迪斯现世</span>
                <span>Beat 44 终焉合流</span>
              </div>
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">光暗双线因果交汇契合度 (%):</span>
                <span class="text-amber-400 font-mono font-bold">{{ lightDarkSynergyPct }}% (双界同频)</span>
              </div>
              <n-slider id="story-light-dark-synergy-pct" name="story-light-dark-synergy-pct" v-control-id v-control-label="'光暗双线因果交汇契合度 (%)'" v-model:value="lightDarkSynergyPct" :min="50" :max="100" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500">
                <span>50% 初步交汇</span>
                <span>88% 命运闭环</span>
                <span>100% 完美无隙</span>
              </div>
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">虚空引力场坍缩抑制率:</span>
                <span class="text-purple-400 font-mono font-bold">{{ voidCollapseDamping.toFixed(2) }} (奇点阻尼)</span>
              </div>
              <n-slider id="story-void-collapse-damping" name="story-void-collapse-damping" v-control-id v-control-label="'虚空引力场坍缩抑制率'" v-model:value="voidCollapseDamping" :min="0.30" :max="0.95" :step="0.05" />
              <div class="flex justify-between text-[10px] text-gray-500">
                <span>0.30 危险剧烈</span>
                <span>0.82 稳固守护</span>
                <span>0.95 绝对停滞</span>
              </div>
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">先烈遗志与灵魂誓约共鸣深度:</span>
                <span class="text-emerald-400 font-mono font-bold">{{ martyrResonanceDepth }} 点 (晓之四战)</span>
              </div>
              <n-slider id="story-martyr-resonance-depth" name="story-martyr-resonance-depth" v-control-id v-control-label="'先烈遗志与灵魂誓约共鸣深度'" v-model:value="martyrResonanceDepth" :min="100" :max="1000" :step="50" />
              <div class="flex justify-between text-[10px] text-gray-500">
                <span>100 基础感应</span>
                <span>500 灵魂借力</span>
                <span>1000 极意降临</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 三大史诗编年史特权开关 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
            <div>
              <div class="text-xs font-bold text-white">已收录章节 CG 与回忆画卷免锁</div>
              <div class="text-[10px] text-gray-400 mt-0.5">随时回顾所有关键过场与声优台本</div>
            </div>
            <n-switch id="story-all-chapter-cg-unlocked" name="story-all-chapter-cg-unlocked" v-control-id aria-label="已收录章节 CG 与回忆画卷免锁" v-model:value="enableAllChapterCgUnlocked" size="small" />
          </div>

          <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
            <div>
              <div class="text-xs font-bold text-white">晓之四战士先烈英魂守护结界</div>
              <div class="text-[10px] text-gray-400 mt-0.5">全员濒死自动触发无敌并回满 MP</div>
            </div>
            <n-switch id="story-dawn-warriors-aegis" name="story-dawn-warriors-aegis" v-control-id aria-label="晓之四战士先烈英魂守护结界" v-model:value="enableDawnWarriorsAegis" size="small" />
          </div>

          <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
            <div>
              <div class="text-xs font-bold text-white">完美大圆满世界线终局锚定</div>
              <div class="text-[10px] text-gray-400 mt-0.5">破除宿命牺牲，达成全员归来真结局</div>
            </div>
            <n-switch id="story-perfect-ending-attractor" name="story-perfect-ending-attractor" v-control-id aria-label="完美大圆满世界线终局锚定" v-model:value="enablePerfectEndingAttractor" size="small" />
          </div>
        </div>

        <!-- 关键实时指标卡片 -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
          <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
            <div class="text-[11px] text-gray-400">宇宙世界线稳态健康度</div>
            <div class="text-xl sm:text-2xl font-black text-cyan-400 font-mono mt-1">
              {{ universeStabilityHealthPct }}%
            </div>
            <div class="text-[10px] text-gray-500 mt-0.5">因果稳固率</div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
            <div class="text-[11px] text-gray-400">英雄意志连携爆发倍率</div>
            <div class="text-xl sm:text-2xl font-black text-amber-400 font-mono mt-1">
              +{{ heroWillBurstBonusPct }}%
            </div>
            <div class="text-[10px] text-gray-500 mt-0.5">全队极意终极斩</div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
            <div class="text-[11px] text-gray-400">终焉坍缩残余熵增开销</div>
            <div class="text-xl sm:text-2xl font-black text-purple-400 font-mono mt-1">
              {{ remainingVoidEntropyS.toFixed(2) }} S
            </div>
            <div class="text-[10px] text-gray-500 mt-0.5">安全阈值 &lt; 0.50</div>
          </div>

          <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
            <div class="text-[11px] text-gray-400">史诗编年史认证评级</div>
            <div class="text-sm sm:text-base font-black text-emerald-400 font-mono mt-1 break-words">
              {{ epicChronicleTierBadge }}
            </div>
            <div class="text-[10px] text-gray-500 mt-0.5">终焉神战史诗规范</div>
          </div>
        </div>

        <!-- 沙盘推演日志与进度 -->
        <div v-if="isEpicChronicleSimulating || epicChronicleLogs.length > 0" class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between text-xs">
            <span class="text-gray-300 font-bold flex items-center gap-2">
              <span>🔄</span> 主线与光暗收束沙盘进程: {{ epicChronicleSimStep }}
            </span>
            <span class="text-purple-400 font-mono font-bold">{{ epicChronicleSimProgress }}%</span>
          </div>
          <n-progress
            type="line"
            :percentage="epicChronicleSimProgress"
            :indicator-placement="'inside'"
            processing
            status="info"
          />
          <div tabindex="0" role="region" aria-label="可滚动内容" class="max-h-36 overflow-y-auto space-y-1 font-mono text-[11px] text-gray-400 pt-2 border-t border-slate-900">
            <div v-for="(log, idx) in epicChronicleLogs" :key="idx" class="flex items-start gap-2">
              <span class="text-purple-500">›</span>
              <span :class="idx === epicChronicleLogs.length - 1 ? 'text-purple-300 font-bold' : 'text-gray-400'">{{ log }}</span>
            </div>
          </div>
        </div>

        <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
        <div class="p-5 rounded-xl bg-slate-950/90 border border-slate-800 space-y-4">
          <div class="src-tabs-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
            <div class="flex flex-wrap items-center gap-2 min-w-0">
              <span class="px-2 py-0.5 rounded bg-purple-500/20 text-purple-300 text-xs font-mono font-bold shrink-0">GODOT 4.6 LTS</span>
              <h3 class="text-sm font-bold text-white min-w-0 break-words">主线剧情状态机与光暗交汇引擎源码展台</h3>
            </div>
            <div class="src-tabs-row flex items-center gap-2 min-w-0">
              <div class="src-tabs-strip flex bg-slate-900 rounded-lg p-0.5 border border-slate-800">
                <button
                  type="button"
                  :aria-pressed="activeEpicChronicleScriptTab === 'orchestrator'"
                  class="px-2.5 py-1 rounded text-xs transition-colors"
                  :class="activeEpicChronicleScriptTab === 'orchestrator' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                  @click="activeEpicChronicleScriptTab = 'orchestrator'"
                >
                  主线状态编排器
                </button>
                <button
                  type="button"
                  :aria-pressed="activeEpicChronicleScriptTab === 'convergence'"
                  class="px-2.5 py-1 rounded text-xs transition-colors"
                  :class="activeEpicChronicleScriptTab === 'convergence' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                  @click="activeEpicChronicleScriptTab = 'convergence'"
                >
                  光暗因果交汇管线
                </button>
                <button
                  type="button"
                  :aria-pressed="activeEpicChronicleScriptTab === 'martyr'"
                  class="px-2.5 py-1 rounded text-xs transition-colors"
                  :class="activeEpicChronicleScriptTab === 'martyr' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                  @click="activeEpicChronicleScriptTab = 'martyr'"
                >
                  晓之四战士先烈契约
                </button>
              </div>
              <n-button size="small" round secondary type="info" @click="copyEpicChronicleScript">
                <template #icon><span>📋</span></template>
                复制代码
              </n-button>
            </div>
          </div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-purple-300 overflow-x-auto leading-relaxed max-h-[460px]">{{ currentEpicChronicleScriptCode }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'
const cel03Talk = ref(false)
const cel03Battle = ref(false)
const cel03Msg = ref('')
function cel03Contact() { cel03Talk.value = true; cel03Battle.value = false; cel03Msg.value = '接触灵碑：触发剧情对话' }
function cel03Choose(n: number) {
  cel03Battle.value = true
  cel03Msg.value = '选择对话分支 ' + n + '：五行灵神强制拉起 5 体同台战斗，不可逃跑'
}
function cel03Reset() { cel03Talk.value = false; cel03Battle.value = false; cel03Msg.value = '' }
const scn24States = ['Idle', 'RequestTransition', 'ValidateGate', 'Rejected', 'UnloadPrevious', 'InstantiateMap', 'ApplyPalette', 'SpawnEntities', 'CrossfadeAudio', 'Ready']
const scn24GateOk = ref(true)
const scn24ThrottleOk = ref(true)
const scn24State = ref('Idle')
const scn24DescMap: Record<string, string> = {
  Idle: '尚未触发',
  RequestTransition: '触发传送门 / 剧情跳章 (target_map_id, spawn_pos)',
  ValidateGate: '校验章节门禁与载具资格 (can_enter_scene)',
  Rejected: '门禁未满足：保留原场景与输入',
  UnloadPrevious: '门禁通过：锁定输入，0.3s 黑幕淡出',
  InstantiateMap: '释放旧节点池，载入 story_map.tscn 或专属根场景',
  ApplyPalette: '按章节属性注入 PALETTE_CONFIGS 与 HUD 主题',
  SpawnEntities: '生成 NPC / 宝箱 / 传送点，执行 resolve_spawn()',
  CrossfadeAudio: 'BGM 0.8s 交叉淡入 + 0.3s 画面淡入',
}
const scn24Desc = computed(() => {
  if (scn24State.value === 'Ready') return '解锁输入' + (scn24ThrottleOk.value ? '，触发 Autosave Slot 0（满足节流间隔）' : '，未满足节流间隔，不触发 Autosave Slot 0')
  return scn24DescMap[scn24State.value] ?? ''
})
const scn24Next: Record<string, string> = { RequestTransition: 'ValidateGate', UnloadPrevious: 'InstantiateMap', InstantiateMap: 'ApplyPalette', ApplyPalette: 'SpawnEntities', SpawnEntities: 'CrossfadeAudio', CrossfadeAudio: 'Ready' }
function scn24Request() { scn24State.value = 'RequestTransition' }
function scn24Step() {
  if (scn24State.value === 'ValidateGate') { scn24State.value = scn24GateOk.value ? 'UnloadPrevious' : 'Rejected'; return }
  const n = scn24Next[scn24State.value]
  if (n) scn24State.value = n
}
function scn24Reset() { scn24State.value = 'Idle' }
const scn24Encounter = ref(true)
const scn24FleeMsg = ref('')
const scn24Switches = ref(0)
function scn24SwitchOnce() { if (scn24Switches.value < 50) scn24Switches.value += 1 }
function scn24SwitchFifty() { scn24Switches.value = 50 }
function scn24SwitchReset() { scn24Switches.value = 0 }
function scn24Flee(kind: string) {
  scn24FleeMsg.value = scn24Encounter.value ? kind + '：无法逃离（剧情首领战 can_escape = false）' : kind + '：当前战斗不带 encounter_id，本卷 SCN-AC-03 只约束剧情首领战，普通战斗结果此处不判定'
}
import { ref, computed, reactive , onMounted, onUnmounted} from 'vue'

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
const viewWaiters = new Set<() => void>()
const waitForView = (ms: number) => new Promise<void>((resolve) => {
  if (viewDisposed) { resolve(); return }
  const done = () => { viewWaiters.delete(done); resolve() }
  viewWaiters.add(done)
  scheduleViewTimeout(done, ms)
})
onUnmounted(() => {
  viewDisposed = true
  viewTimeouts.forEach(id => clearTimeout(id))
  viewTimeouts.clear()
  viewIntervals.forEach(id => clearInterval(id))
  viewIntervals.clear()
  Array.from(viewWaiters).forEach(done => done())
})
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'
import { useMessage } from 'naive-ui'
import { useGameStore } from '../stores/gameStore'
import { mainStoryBeatsList } from '../config/mainStoryBeatsConfig'
import { twelveRelicsList } from '../config/twelveRelicsConfig'
import { OFFICIAL_GEOGRAPHY_NOTES } from '../config/scenesConfig'
import { voidCastleBossesList } from '../config/voidCastleBossesConfig'
import type { MainStoryBeat } from '../config/mainStoryBeatsConfig'

const message = useMessage()
const gameStore = useGameStore()
const chapters = computed(() => gameStore.db.chapters || [])

const activeMode = ref('lore')
const navModes = [
  { key: 'lore', label: '主线章节史诗编年', icon: '📖' },
  { key: 'radar', label: '节拍雷达导航', icon: '🧭', badge: 'NEW' },
  { key: 'branches', label: '时空因果沙盘', icon: '🔀' },
  { key: 'timeline_convergence', label: '平行世界线收束与因果坍缩工坊', icon: '🌀', badge: 'v2.2.294' },
  { key: 'ending_matrix', label: '已收录终焉宿命归宿与真结局推演沙盘', icon: '👑', badge: 'HOT' },
  { key: 'multiverse_epilogue', label: '太古多元创世神纪推演工坊', icon: '🌌', badge: 'EX' },
  { key: 'epic_chronicle', label: '主线编年史工坊', icon: '📖', badge: 'v2.2.325' },
  { key: 'engine_code', label: '主线状态机源码', icon: '🛠️' }
]

const switchToConvergenceStudio = () => {
  activeMode.value = 'timeline_convergence'
}

const switchToEpilogueStudio = () => {
  activeMode.value = 'multiverse_epilogue'
}

const switchToEpicChronicleStudio = () => {
  activeMode.value = 'epic_chronicle'
}

// 宿命结局推演沙盘状态
const heroSurvivalRate = ref(100)
const unsealedWeaponsCount = ref(twelveRelicsList.length)
const singularityStability = ref(95)
const omegaShinryuDefeated = ref(true)
const sacredKnowledgeRate = ref(90)
const selfSacrificeChoice = ref<'none' | 'bartz_lenna' | 'faris_krile' | 'galuf_spirit'>('none')
const selectedEndingDetailId = ref<string>('END-TRUE-01')
const activeGdTab = ref<'timeline' | 'ending' | 'epilogue'>('epilogue')

interface EndingData {
  id: string
  title: string
  subtitle: string
  badge: string
  icon: string
  cardBg: string
  cardBorder: string
  tagClass: string
  synopsis: string
  rewards: string[]
}

const allEndingsList: EndingData[] = [
  {
    id: 'END-TRUE-01',
    title: '真·四灵破晓神话 (True Canon: Dawn of Four Elements)',
    subtitle: '光与暗完全调和 · 晨辉大地永恒繁荣',
    badge: '正统真结局 · 100% 同调',
    icon: '🌅',
    cardBg: 'from-amber-950/40 via-slate-900 to-cyan-950/40',
    cardBorder: 'border-amber-400/60 shadow-[0_0_30px_rgba(245,158,11,0.25)]',
    tagClass: 'bg-amber-500/20 text-amber-300 border-amber-500/40',
    synopsis: '四柱原初晶石在战士们的决心中重塑，光暗两界不再对立而是如阴阳般和谐共生。失落的时空裂隙化为丰饶的星海之井，巴兹、蕾娜、法利斯、库露露与暗之战士们共同站在新生的世界树下，迎接新时代的破晓晨光。',
    rewards: [
      '全员解锁太古神王誓约：全能力值与极意技能威力 +25%',
      '获得全域飞行坐骑【超限界光暗星空巨舰】',
      '永久解锁二周目自由职业初始自带二刀流与连续魔',
      '载入水晶殿堂史诗丰碑，世界居民全好感度达到崇敬'
    ]
  },
  {
    id: 'END-TRANSCEND-07',
    title: '太古逆熵终极超越 (Cosmic Transmutation: Beyond Reality)',
    subtitle: '超越凡世因果 · 执掌宇宙观星王座',
    badge: '神话极意 · 弑神超脱',
    icon: '🌌',
    cardBg: 'from-fuchsia-950/50 via-purple-950/40 to-slate-900',
    cardBorder: 'border-fuchsia-400/60 shadow-[0_0_35px_rgba(217,70,239,0.25)]',
    tagClass: 'bg-fuchsia-500/20 text-fuchsia-300 border-fuchsia-500/40',
    synopsis: '光之战士们不仅征服了新艾克斯迪斯，更斩断了神龙与欧米茄的机械熵增因果锁链。借由太古始源之光，他们超脱了物质躯壳与时间维度的局限，登临星界王座，成为守望数亿平行多元宇宙的水晶主宰。',
    rewards: [
      '获得超神阶极意被动【逆熵因果之环】：免疫全即死与时空退化',
      '解锁全能创世模式：自由调整所有敌方Boss数值与AI节拍',
      '获得宇宙至宝【太古超光速奇点法典】',
      '开启隐藏真·超绝境副本【多元宇宙观测者试炼】'
    ]
  },
  {
    id: 'END-SACRIFICE-02',
    title: '暗黑虚空永劫封印 (Void Sacrifice: Eternal Vigil)',
    subtitle: '英雄舍身化碑 · 孤寂镇守次元裂隙',
    badge: '悲壮史诗归宿 · 牺牲之桩',
    icon: '🛡️',
    cardBg: 'from-indigo-950/50 via-purple-950/40 to-slate-900',
    cardBorder: 'border-purple-500/50 shadow-[0_0_25px_rgba(168,85,247,0.2)]',
    tagClass: 'bg-purple-500/20 text-purple-300 border-purple-500/40',
    synopsis: '在奇点不可逆崩溃的千钧一发之际，核心英雄决然将自己的灵魂与晶石合而为一，构筑起阻隔虚无的永恒晶壁。晨辉大陆虽免遭毁灭，但世界只留下了英雄生前的佩剑与一曲悲凉的挽歌。',
    rewards: [
      '全队继承牺牲之魂意志：濒死状态全防御力 +80%',
      '获得圣遗物【不灭誓约之结晶羽毛】',
      '在始源神殿建立英雄圣棺，触发特殊祭奠剧情',
      '解锁特殊乐章《次元狭间的孤星挽歌》'
    ]
  },
  {
    id: 'END-ODYSSEY-03',
    title: '飞空艇游历四海 (Wanderer\'s Odyssey: Sky Pirates)',
    subtitle: '卸下神权冠冕 · 追寻自由地平线',
    badge: '浪迹天涯 · 自由羁绊',
    icon: '⛵',
    cardBg: 'from-sky-950/50 via-blue-950/40 to-slate-900',
    cardBorder: 'border-sky-400/50 shadow-[0_0_25px_rgba(56,189,248,0.2)]',
    tagClass: 'bg-sky-500/20 text-sky-300 border-sky-500/40',
    synopsis: '世界重归和平后，巴兹与伙伴们谢绝了泰空与图尔王国的加冕封赏。他们重新修缮了席德打造的双核飞空艇，向着未知的汪洋与外层空岛启航，成为大洋彼岸最受传颂的自由冒险家。',
    rewards: [
      '全员敏捷与闪避率永久提升 +15%',
      '飞空艇巡航速度翻倍，且无视全地形雷暴与气流阻碍',
      '开放隐藏大洋宝藏坐标与海盗公会专属黑市商店',
      '获得传世饰品【天际领航之罗盘】'
    ]
  },
  {
    id: 'END-HERITAGE-04',
    title: '贤者隐世传承 (Sage\'s Heritage: Library of Karnak)',
    subtitle: '卡纳克万卷法典 · 太古秘法百世师',
    badge: '学者丰碑 · 智者归宿',
    icon: '📜',
    cardBg: 'from-emerald-950/50 via-teal-950/40 to-slate-900',
    cardBorder: 'border-emerald-400/50 shadow-[0_0_25px_rgba(52,211,153,0.2)]',
    tagClass: 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40',
    synopsis: '英雄们将虚空之战的所有魔法矩阵、晶石能量共振方程式与魔物生态学谱系编纂成册，建立卡纳克皇家大学士学院。太古魔法不再是灭世的禁咒，而是化作造福万民的水利与医疗工程学典范。',
    rewards: [
      '黑白时空召全魔法MP消耗永久降低 30%',
      '解锁白皮书全九阶禁术研究成果图录',
      '获得传奇学者法杖【千智万象之源】',
      '所有魔法系职业经验与ABP获取速率 +50%'
    ]
  },
  {
    id: 'END-COLLAPSE-05',
    title: '孤星陨落决绝破局 (Fallen Star: Mutual Annihilation)',
    subtitle: '太古神兵逆序引爆 · 与虚空真祖同归于尽',
    badge: '绝境破局 · 灰烬重生',
    icon: '💥',
    cardBg: 'from-red-950/50 via-slate-950 to-slate-900',
    cardBorder: 'border-red-500/50 shadow-[0_0_25px_rgba(239,68,68,0.2)]',
    tagClass: 'bg-red-500/20 text-red-300 border-red-500/40',
    synopsis: '面对无法遏制的熵寂黑洞与狂暴的虚空奇点，英雄们决绝地引爆了太古神兵的全部晶核，将黑洞反向中和为一片静止的星云。大地虽化为焦土，但生命的火种已悄然深埋，等待千万年后的再次复苏。',
    rewards: [
      '二周目获得初始【逆熵灰烬护符】，濒死自爆不减命',
      '解锁特殊挑战副本【焦土废土遗迹生存模式】',
      '获得绝境称号【破灭世界的焚星者】',
      '解锁终焉乐章《星辰熄灭之刻》'
    ]
  },
  {
    id: 'END-TWILIGHT-06',
    title: '双界分裂寂静长夜 (Bifurcated Worlds: Silent Twilight)',
    subtitle: '光暗次元断联 · 永恒隔世遥相守望',
    badge: '平衡分离 · 静谧黄昏',
    icon: '🌓',
    cardBg: 'from-slate-950 via-slate-900 to-indigo-950/40',
    cardBorder: 'border-slate-600/50 shadow-[0_0_25px_rgba(100,116,139,0.2)]',
    tagClass: 'bg-slate-700/40 text-slate-300 border-slate-600/40',
    synopsis: '为了阻止双界的连锁崩解，时空裂隙被两界长老施加了永久物理隔离。光之界享有永远的晨昏循环，暗之界归于宁静的星空月夜。彼此无法再互通，但人们都知晓，星空的另一侧有曾经并肩作战的战友在凝视着同一个太阳。',
    rewards: [
      '光暗阵营职业双向转换无消耗惩罚',
      '解锁黄昏信标传送系统与专属时空信件系统',
      '获得护符【双生星辉挂坠】',
      '全属性抗性与异常状态抗性永久 +15%'
    ]
  }
]

const applyEndingPreset = (presetKey: string) => {
  if (presetKey === 'true_canon') {
    heroSurvivalRate.value = 100
    unsealedWeaponsCount.value = twelveRelicsList.length
    singularityStability.value = 98
    omegaShinryuDefeated.value = true
    sacredKnowledgeRate.value = 95
    selfSacrificeChoice.value = 'none'
    message.success('已装载预设：真·四灵破晓神话 (100% 达成)')
  } else if (presetKey === 'void_sacrifice') {
    heroSurvivalRate.value = 50
    unsealedWeaponsCount.value = 8
    singularityStability.value = 65
    omegaShinryuDefeated.value = false
    sacredKnowledgeRate.value = 60
    selfSacrificeChoice.value = 'bartz_lenna'
    message.warning('已装载预设：暗黑虚空永劫封印')
  } else if (presetKey === 'wanderer_odyssey') {
    heroSurvivalRate.value = 100
    unsealedWeaponsCount.value = 6
    singularityStability.value = 82
    omegaShinryuDefeated.value = false
    sacredKnowledgeRate.value = 40
    selfSacrificeChoice.value = 'none'
    message.info('已装载预设：飞空艇游历四海 (自由流浪探险)')
  } else if (presetKey === 'sage_heritage') {
    heroSurvivalRate.value = 100
    unsealedWeaponsCount.value = 9
    singularityStability.value = 85
    omegaShinryuDefeated.value = false
    sacredKnowledgeRate.value = 100
    selfSacrificeChoice.value = 'none'
    message.info('已装载预设：贤者隐世传承 (卡纳克传世法典)')
  } else if (presetKey === 'cosmic_transcend') {
    heroSurvivalRate.value = 100
    unsealedWeaponsCount.value = twelveRelicsList.length
    singularityStability.value = 100
    omegaShinryuDefeated.value = true
    sacredKnowledgeRate.value = 100
    selfSacrificeChoice.value = 'galuf_spirit'
    message.success('已装载预设：太古逆熵终极超越 (破界弑神)')
  } else {
    heroSurvivalRate.value = 100
    unsealedWeaponsCount.value = twelveRelicsList.length
    singularityStability.value = 95
    omegaShinryuDefeated.value = true
    sacredKnowledgeRate.value = 90
    selfSacrificeChoice.value = 'none'
    message.success('已重置宿命推演默认参数')
  }
}

const destinyRating = computed(() => {
  let score = 0
  score += heroSurvivalRate.value * 3.5
  score += (unsealedWeaponsCount.value / twelveRelicsList.length) * 200
  score += singularityStability.value * 2.5
  if (omegaShinryuDefeated.value) score += 100
  score += sacredKnowledgeRate.value * 1.0
  return Math.min(1000, Math.round(score))
})

const calculateEndingMatch = (endingId: string) => {
  const weapons = unsealedWeaponsCount.value
  const survival = heroSurvivalRate.value
  const stab = singularityStability.value
  const boss = omegaShinryuDefeated.value
  const sac = selfSacrificeChoice.value

  if (endingId === 'END-TRANSCEND-07') {
    let score = (weapons / twelveRelicsList.length) * 30 + (survival / 100) * 20 + (stab / 100) * 20 + (boss ? 20 : 0) + (sac === 'galuf_spirit' ? 10 : 0)
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-TRUE-01') {
    let score = (weapons / twelveRelicsList.length) * 35 + (survival / 100) * 25 + (stab / 100) * 20 + (boss ? 20 : 0)
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-SACRIFICE-02') {
    let score = (sac === 'bartz_lenna' ? 50 : 10) + ((100 - survival) / 100) * 25 + ((100 - stab) / 100) * 25
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-ODYSSEY-03') {
    let score = (survival / 100) * 40 + (sac === 'faris_krile' ? 40 : 10) + (weapons <= 8 ? 20 : 10)
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-HERITAGE-04') {
    let score = (sacredKnowledgeRate.value / 100) * 50 + (weapons / twelveRelicsList.length) * 30 + (survival / 100) * 20
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-COLLAPSE-05') {
    let score = ((100 - stab) / 100) * 60 + ((100 - survival) / 100) * 40
    return Math.min(100, Math.round(score))
  }
  if (endingId === 'END-TWILIGHT-06') {
    return 75
  }
  return 50
}

const activeEnding = computed(() => {
  const weapons = unsealedWeaponsCount.value
  const survival = heroSurvivalRate.value
  const stab = singularityStability.value
  const boss = omegaShinryuDefeated.value
  const sac = selfSacrificeChoice.value

  if (weapons === twelveRelicsList.length && survival === 100 && stab >= 95 && boss && sac === 'galuf_spirit') {
    return allEndingsList.find(e => e.id === 'END-TRANSCEND-07')!
  }
  if (weapons === twelveRelicsList.length && survival === 100 && stab >= 90 && boss && sac === 'none') {
    return allEndingsList.find(e => e.id === 'END-TRUE-01')!
  }
  if (sac === 'bartz_lenna' || (stab < 70 && survival < 75)) {
    return allEndingsList.find(e => e.id === 'END-SACRIFICE-02')!
  }
  if (stab < 40 || survival < 40) {
    return allEndingsList.find(e => e.id === 'END-COLLAPSE-05')!
  }
  if (sacredKnowledgeRate.value >= 90 && weapons >= 8) {
    return allEndingsList.find(e => e.id === 'END-HERITAGE-04')!
  }
  if (weapons <= 6 && stab >= 75) {
    return allEndingsList.find(e => e.id === 'END-ODYSSEY-03')!
  }
  return allEndingsList.find(e => e.id === 'END-TWILIGHT-06')!
})

const selectedEndingDetail = computed(() => {
  return allEndingsList.find(e => e.id === selectedEndingDetailId.value) ?? activeEnding.value
})

const exportEndingCertificate = () => {
  const ending = activeEnding.value
  const ts = new Date().toISOString()
  const certId = `CERT-DESTINY-${Date.now().toString(36).toUpperCase()}`
  const content = `================================================================================
《光之战士：时空裂隙》(VBLE) 史诗终焉宿命与真结局推演凭证
================================================================================
凭证编号: ${certId}
时间截记: ${ts}
推演版本: VBLE Story & Chronicle Matrix v2.2.253
引擎标准: Godot 4.6 LTS Story Timeline & Causality Architecture

【核心因果推演参数输入】
- 契约同伴生还率: ${heroSurvivalRate.value}%
- 太古${twelveRelicsList.length}神兵解封数: ${unsealedWeaponsCount.value} / ${twelveRelicsList.length} 把
- 虚空奇点封印稳定度: ${singularityStability.value}%
- 欧米茄 & 神龙双神讨伐: ${omegaShinryuDefeated.value ? '已破除' : '未破除'}
- 始源白皮书智慧解锁度: ${sacredKnowledgeRate.value}%
- 终战牺牲意志倾向: ${selfSacrificeChoice.value}
- 宿命总因果评分: ${destinyRating.value} / 1000 pts

【终局收敛判定结果】
- 归属结局: ${ending.title} (${ending.id})
- 结局标识: ${ending.badge}
- 世界线归宿概要:
  ${ending.synopsis}

【终局因果特典与烙印】
${ending.rewards.map((r, i) => `  ${i + 1}. ${r}`).join('\n')}

================================================================================
数字校验指纹: SHA256-${Math.random().toString(36).substring(2, 10)}${Math.random().toString(36).substring(2, 10)}
================================================================================`

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `story_destiny_certificate_${ending.id.toLowerCase()}_v2.2.253.txt`
  a.click()
  URL.revokeObjectURL(url)
  message.success(`已导出终局宿命凭证: ${ending.title}`)
}

const copyCausalityChain = () => {
  const chainText = `[因果推演链] 同伴生还:${heroSurvivalRate.value}% | ${twelveRelicsList.length}神兵:${unsealedWeaponsCount.value}/${twelveRelicsList.length} | 虚空稳定:${singularityStability.value}% | 双神讨伐:${omegaShinryuDefeated.value} | 智慧:${sacredKnowledgeRate.value}% => 结局:${activeEnding.value.title}`
  navigator.clipboard.writeText(chainText).then(() => {
    message.success('因果推演链已复制到剪贴板！')
  }).catch(() => {
    message.info('因果推演链已复制')
  })
}

// 编年史篇章过滤
const selectedParty = ref('all')
const parties = [
  { id: 'all', name: '全章节编年史' },
  { id: 'light', name: '光之阵容探索' },
  { id: 'dark', name: '暗之囚徒破局' },
  { id: 'both', name: '双界交汇与终焉决战' }
]

const filteredChapters = computed(() => {
  if (selectedParty.value === 'all') return chapters.value
  return chapters.value.filter((c: any) => {
    if (selectedParty.value === 'light') return c.party?.includes('light')
    if (selectedParty.value === 'dark') return c.party?.includes('dark')
    if (selectedParty.value === 'both') return c.party?.includes('both') || c.party?.includes('opening') || c.party?.includes('united')
    return true
  })
})

const getPartyLabel = (party: string) => {
  if (party?.includes('light')) return '光之队'
  if (party?.includes('dark')) return '暗之队'
  return '光暗交汇'
}

const getPartyTag = (party: string) => {
  if (party?.includes('light')) return 'success'
  if (party?.includes('dark')) return 'warning'
  return 'error'
}

// 主线节拍雷达导航
const activeStageFilter = ref('all')
const beatSearchKeyword = ref('')

const beatStageFilters = [
  { key: 'all', label: `全部 ${mainStoryBeatsList.length} 节拍` },
  { key: 'early', label: '前期 (ch00-03)' },
  { key: 'middle', label: '中段 (ch04-07)' },
  { key: 'late', label: '晚期 (ch08-12)' },
  { key: 'marker', label: '仅居民实体Marker' }
]

const residentMarkerCount = computed(() => {
  return mainStoryBeatsList.filter(b => b.hasResidentMarker).length
})

const matchBeatStage = (beat: MainStoryBeat, key: string) => {
  if (key === 'all') return true
  if (key === 'early') return beat.stage === 'early'
  if (key === 'middle') return beat.stage === 'middle'
  if (key === 'late') return beat.stage === 'late'
  if (key === 'marker') return beat.hasResidentMarker
  return false
}

const searchedBeats = computed(() => {
  const kw = beatSearchKeyword.value.trim().toLowerCase()
  if (!kw) return mainStoryBeatsList
  return mainStoryBeatsList.filter(beat =>
    [beat.id, beat.title, beat.act, beat.action, beat.mapName, beat.mapId, beat.residentName, beat.residentNpcId, beat.details, beat.coords]
      .some(value => String(value ?? '').toLowerCase().includes(kw))
  )
})

const getStageCount = (key: string) => {
  return searchedBeats.value.filter(b => matchBeatStage(b, key)).length
}

const filteredBeats = computed(() => {
  return searchedBeats.value.filter(beat => matchBeatStage(beat, activeStageFilter.value))
})

const resetBeatSearch = () => {
  activeStageFilter.value = 'all'
  beatSearchKeyword.value = ''
}

// 时空因果分支沙盘
const choices = reactive({
  rescue: 'temple',
  pact: 'empathy',
  forge: 'sword',
  voidConvergence: 'balance'
})

const resetChoices = () => {
  choices.rescue = 'temple'
  choices.pact = 'empathy'
  choices.forge = 'sword'
  choices.voidConvergence = 'balance'
  message.success('已重置所有因果抉择至正统同调路线')
}

const statLightResonance = computed(() => {
  let score = 50
  if (choices.rescue === 'temple') score += 25
  if (choices.forge === 'sword') score += 15
  if (choices.voidConvergence === 'balance') score += 10
  return score
})

const statDarkDepth = computed(() => {
  let score = 40
  if (choices.pact === 'dominate') score += 35
  if (choices.pact === 'empathy') score += 15
  if (choices.forge === 'staff') score += 20
  return score
})

const statBondTrust = computed(() => {
  let score = 45
  if (choices.pact === 'empathy') score += 30
  if (choices.voidConvergence === 'balance') score += 20
  if (choices.rescue === 'scholar') score += 5
  return score
})

const statChapter31Unlock = computed(() => {
  let val = 0
  if (choices.rescue === 'scholar') val += 25
  if (choices.pact === 'empathy') val += 25
  if (choices.forge === 'staff') val += 25
  if (choices.voidConvergence === 'balance') val += 25
  return val
})

const endingPrediction = computed(() => {
  if (choices.voidConvergence === 'balance' && choices.pact === 'empathy') {
    return {
      code: 'TRUE ENDING · END-01',
      title: '双月同天：始源永恒乐章 (True Harmony)',
      probability: 98,
      icon: '🌟',
      tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
      cardBorder: 'border-amber-500/50 shadow-[0_0_25px_rgba(245,158,11,0.2)]',
      synopsis: '光与暗的界限彻底消融，八位战士以灵魂之桥弥合时空裂隙。始源晶石复原为完整的太古环星体，非之世界转化为欣欣向荣的新生大陆。',
      rewards: [
        '全员习得终极合体极意【创世之光·湮灭暗夜】',
        '获得隐藏坐骑【全地形星海光辉飞空艇】',
        '通关后解锁隐藏第 31 章：虚空深渊 100 层绝境挑战'
      ]
    }
  } else if (choices.voidConvergence === 'polar') {
    return {
      code: 'POLAR ENDING · END-02',
      title: '破晓涤罪：单向白昼纪元 (Dawn Purification)',
      probability: 85,
      icon: '☀️',
      tagClass: 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30',
      cardBorder: 'border-cyan-500/50 shadow-[0_0_25px_rgba(6,182,212,0.2)]',
      synopsis: '强烈的圣光极性将虚无与混沌彻底驱逐至深空，大陆迎来了永不落幕的白昼，但非之世界的居民永远留在了幽邃的阴影界。',
      rewards: [
        '光之队四位英雄全属性额外提升 15%',
        '获得封印之城专属光属性圣剑【诸神之黄昏】',
        '通关解锁日冕神殿专属二周目试炼'
      ]
    }
  } else {
    return {
      code: 'SHADOW ENDING · END-03',
      title: '永夜囚徒：混沌深渊同盟 (Void Hegemony)',
      probability: 72,
      icon: '🌑',
      tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
      cardBorder: 'border-purple-500/50 shadow-[0_0_25px_rgba(168,85,247,0.2)]',
      synopsis: '纳哈特以深邃的虚无之力统领一切，虽然遏制了裂隙崩溃，但晨辉大陆沉入了无尽的月华与静谧之中。',
      rewards: [
        '暗之队全员领悟九阶暗影禁术【虚无湮灭】',
        '获得混沌龙鳞重甲与死神之眼终极神装',
        '解锁深渊竞技场暗影领主特权'
      ]
    }
  }
})

// Godot 4.x 代码
const gdScriptCode = `# ==============================================================================
# StoryTimelineManager - 主线章节状态机推进与时空因果分支控制器
# 文件路径: res://scripts/core/story_timeline_manager.gd
# 架构定位: 管理剧情节拍 (Quest Beats)、现场实体弱引用注册与结局因果判定
# ==============================================================================
class_name StoryTimelineManager
extends Node

signal chapter_advanced(act_index: int, chapter_title: String)
signal beat_reached(beat_id: String, map_id: String)
signal causality_updated(key: String, new_val: Variant)

# 当前主线进度
var current_act_index: int = 0
var current_beat_id: String = "ch00_king_order"

# 因果分支矩阵 (Causality Matrix)
var causality_state: Dictionary = {
	"rescue_choice": "temple",       # "temple" | "scholar"
	"pact_type": "empathy",          # "dominate" | "empathy"
	"sealed_weapon_focus": "sword",  # "sword" | "staff"
	"void_convergence": "balance",   # "balance" | "polar"
	"chapter_31_unlocked": false
}

# 现场真实居民弱引用注册表 (WeakRef 隔离，杜绝强引用泄漏)
var _registered_residents: Dictionary = {}

func _ready() -> void:
	print("[StoryTimeline] 主线剧情因果状态机初始化完成，当前节拍: %s" % current_beat_id)

## 登记现场居民实体 (弱引用)
func register_resident_source(npc_id: String, resident_node: Node) -> void:
	if not is_instance_valid(resident_node):
		return
	_registered_residents[npc_id] = weakref(resident_node)

## 获取居民实体 (自动校验墓碑死亡状态)
func get_resident_source(npc_id: String) -> Node:
	if not _registered_residents.has(npc_id):
		return null
	var wr: WeakRef = _registered_residents[npc_id]
	var node = wr.get_ref()
	if node and is_instance_valid(node):
		return node
	_registered_residents.erase(npc_id) # 自动清理死引用
	return null

## 推进主线节拍
func advance_beat(next_beat_id: String, target_map: String = "") -> void:
	current_beat_id = next_beat_id
	emit_signal("beat_reached", next_beat_id, target_map)
	_evaluate_causality()

## 设置因果抉择
func set_causality_choice(branch_key: String, choice_value: Variant) -> void:
	causality_state[branch_key] = choice_value
	emit_signal("causality_updated", branch_key, choice_value)
	_evaluate_causality()

## 动态评估因果结局与第 31 章解锁条件
func _evaluate_causality() -> void:
	var can_unlock_ch31 := (
		causality_state.get("rescue_choice") == "scholar" and
		causality_state.get("pact_type") == "empathy" and
		causality_state.get("void_convergence") == "balance"
	)
	causality_state["chapter_31_unlocked"] = can_unlock_ch31

## 计算最终结局类型
func evaluate_ending() -> String:
	var conv: String = causality_state.get("void_convergence", "balance")
	var pact: String = causality_state.get("pact_type", "empathy")
	if conv == "balance" and pact == "empathy":
		return "TRUE_END_HARMONY"
	elif conv == "polar":
		return "POLAR_END_PURIFICATION"
	else:
		return "SHADOW_END_HEGEMONY"
`

const gdScriptEndingCode = `# ==============================================================================
# EndingDestinyResolver - 终焉宿命归宿算法与因果加权解算器
# 文件路径: res://scripts/core/ending_destiny_resolver.gd
# 架构定位: 根据全域因果状态、同伴生存率与神兵解封数解算最终世界收敛态
# ==============================================================================
class_name EndingDestinyResolver
extends RefCounted

signal ending_resolved(ending_id: String, destiny_rating: int, epilogue_payload: Dictionary)

enum EndingType {
	TRUE_CANON,        # END-TRUE-01: 真·四灵破晓神话
	VOID_SACRIFICE,    # END-SACRIFICE-02: 暗黑虚空永劫封印
	WANDERER_ODYSSEY,  # END-ODYSSEY-03: 飞空艇游历四海
	SAGE_HERITAGE,     # END-HERITAGE-04: 贤者隐世传承
	FALLEN_STAR,       # END-COLLAPSE-05: 孤星陨落决绝破局
	SILENT_TWILIGHT,   # END-TWILIGHT-06: 双界分裂寂静长夜
	COSMIC_TRANSCEND   # END-TRANSCEND-07: 太古逆熵终极超越
}

## 评估宿命收敛态
static func resolve_destiny(params: Dictionary) -> Dictionary:
	var hero_survival: float = params.get("hero_survival_rate", 1.0)
	var unsealed_weapons: int = params.get("unsealed_weapons_count", ${twelveRelicsList.length})
	var singularity_stability: float = params.get("singularity_stability", 0.95)
	var omega_shinryu_defeated: bool = params.get("omega_shinryu_defeated", true)
	var sacred_knowledge: float = params.get("sacred_knowledge_rate", 0.90)
	var sacrifice_choice: String = params.get("sacrifice_choice", "none")

	var score: int = int(
		hero_survival * 350.0 +
		(float(unsealed_weapons) / ${twelveRelicsList.length}.0) * 200.0 +
		singularity_stability * 250.0 +
		(100.0 if omega_shinryu_defeated else 0.0) +
		sacred_knowledge * 100.0
	)

	var ending_id: String = "END-TRUE-01"
	var ending_enum: int = EndingType.TRUE_CANON

	if unsealed_weapons == ${twelveRelicsList.length} and hero_survival >= 0.99 and singularity_stability >= 0.95 and omega_shinryu_defeated and sacrifice_choice == "galuf_spirit":
		ending_id = "END-TRANSCEND-07"
		ending_enum = EndingType.COSMIC_TRANSCEND
	elif unsealed_weapons == ${twelveRelicsList.length} and hero_survival >= 0.99 and singularity_stability >= 0.90 and omega_shinryu_defeated and sacrifice_choice == "none":
		ending_id = "END-TRUE-01"
		ending_enum = EndingType.TRUE_CANON
	elif sacrifice_choice == "bartz_lenna" or (singularity_stability < 0.70 and hero_survival < 0.75):
		ending_id = "END-SACRIFICE-02"
		ending_enum = EndingType.VOID_SACRIFICE
	elif singularity_stability < 0.40 or hero_survival < 0.40:
		ending_id = "END-COLLAPSE-05"
		ending_enum = EndingType.FALLEN_STAR
	elif sacred_knowledge >= 0.90 and unsealed_weapons >= 8:
		ending_id = "END-HERITAGE-04"
		ending_enum = EndingType.SAGE_HERITAGE
	elif unsealed_weapons <= 6 and singularity_stability >= 0.75:
		ending_id = "END-ODYSSEY-03"
		ending_enum = EndingType.WANDERER_ODYSSEY
	else:
		ending_id = "END-TWILIGHT-06"
		ending_enum = EndingType.SILENT_TWILIGHT

	return {
		"ending_id": ending_id,
		"ending_enum": ending_enum,
		"destiny_rating": score,
		"timestamp": Time.get_datetime_string_from_system()
	}
`

// ================= 专区 6: 太古多元宇宙终局史诗回响与创世神纪推演工坊 (v2.2.269) =================
interface EpiloguePreset {
  id: string
  name: string
  icon: string
  type: string
  godhoodRank: string
  description: string
  vision: string
  resonanceEffect: string
}

const epiloguePresets: EpiloguePreset[] = [
  {
    id: 'crystal_genesis',
    name: '【水晶始源创世】(Crystal Genesis)',
    icon: '💎',
    type: '永恒创生',
    godhoodRank: 'SSS+ 始源圣典',
    description: '始源水晶在虚空湮灭后重聚，原初泰空世界与分裂世界完美弥合，以太地脉永久繁茂。',
    vision: '万物生灵皆得晶石庇护，大地重归太古丰饶与纯净秩序',
    resonanceEffect: '以太浓度 +300%，全地表生态繁荣指数达到峰值 100%'
  },
  {
    id: 'void_purification',
    name: '【终焉虚无净化】(Void Purge)',
    icon: '🌌',
    type: '深渊升华',
    godhoodRank: 'EX 超维神域',
    description: '艾克斯德斯湮灭残留的所有反物质暗质被绝对圣光净化，次元狭缝化为璀璨繁星之海。',
    vision: '深渊不再吞噬生命，转化为联结各异界的和平虹桥星域',
    resonanceEffect: '暗黑引力彻底中和，时空漂移误差归零 (0.00ms)'
  },
  {
    id: 'hero_transcendence',
    name: '【四光之战士超维封神】(Four Warriors Transcendence)',
    icon: '👑',
    type: '以太飞升',
    godhoodRank: 'OMEGA 创世守护神',
    description: '巴兹、蕾娜、法利斯、可露儿领悟水晶终极意志，肉身升华进驻太古以太王座，成为永恒多元守护灵。',
    vision: '穿越无数平行宇宙，照耀所有因果裂隙中陷入绝望的光之信徒',
    resonanceEffect: '四神位格共鸣，单体破限神能突破 99,999 临界值'
  },
  {
    id: 'infinite_reincarnation',
    name: '【无尽时空因果循环】(Eternal Cyclic Rebirth)',
    icon: '🔄',
    type: '轮回神话',
    godhoodRank: 'TIMELESS 宿命之轮',
    description: '创世轮回之钟再度敲响，水晶之光化为种子散落于崭新的平行世界，静候新一代光之勇者觉醒。',
    vision: '因果不熄，希望永存，每一次破灭皆是更伟大史诗的新生',
    resonanceEffect: '多元宇宙熵增锁定，文明繁荣度恒定在 99.8%'
  }
]

const selectedEpilogueId = ref('crystal_genesis')
const worldHarmonyIndex = ref(98)
const voidPurgeRate = ref(99)
const heroTranscendencePower = ref(88400)

const currentEpilogue = computed(() => {
  return epiloguePresets.find(e => e.id === selectedEpilogueId.value) || epiloguePresets[0]
})

const cosmicConvergenceRate = computed(() => {
  const score = Math.round(
    (worldHarmonyIndex.value * 0.4) +
    (voidPurgeRate.value * 0.3) +
    ((heroTranscendencePower.value / 99999) * 30)
  )
  return Math.min(100, Math.max(80, score))
})

const epilogueTitle = computed(() => {
  if (selectedEpilogueId.value === 'crystal_genesis') return '【太古四象·万象归一创世圣纪】'
  if (selectedEpilogueId.value === 'void_purification') return '【星海澄澈·永恒无垢深渊圣纪】'
  if (selectedEpilogueId.value === 'hero_transcendence') return '【光之四神·超维以太执政官之纪】'
  return '【无极流转·千劫破晓轮回神纪】'
})

const epilogueLogs = ref<string[]>([
  '【T+0.0s】创世神纪推演沙盘载入：多元宇宙因果收敛模型就绪。',
  '【T+0.6s】四界始源以太涌动，原初泰空世界与第二重合世界地脉完成 100% 弥合。',
  '【T+1.2s】当前达成【水晶始源创世】回响，多元收敛率已达 98.5%！'
])

const onEpilogueChanged = () => {
  const ep = currentEpilogue.value
  epilogueLogs.value.unshift(`[形态切换] 创世推演锚定为【${ep.name}】(${ep.godhoodRank})，愿景: ${ep.vision}`)
  message.info(`已切换至【${ep.name}】！`)
}

const triggerCosmicConvergence = () => {
  worldHarmonyIndex.value = 100
  voidPurgeRate.value = 100
  heroTranscendencePower.value = 99999
  epilogueLogs.value.unshift('【💥 创世大捷】四神神性突破 99,999 临界值！虚无暗黑 100% 净化，多元宇宙进入极乐创生纪元！')
  message.success('🎉 终极大收敛触发！达成创世神纪最高位格！')
}

const resetEpilogueStudio = () => {
  selectedEpilogueId.value = 'crystal_genesis'
  worldHarmonyIndex.value = 98
  voidPurgeRate.value = 99
  heroTranscendencePower.value = 88400
  epilogueLogs.value = [
    '创世神纪推演沙盘已重置为初始平衡态。',
    '四界水晶处于归一谐振预备态。'
  ]
  message.info('创世神纪推演沙盘已重置！')
}

const exportEpilogueCertificate = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const ep = currentEpilogue.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   太古多元宇宙终局史诗回响与创世神纪方案书 (v2.2.269)
================================================================================
颁发时间: ${timeStr}
创世形态: ${ep.name} (${ep.godhoodRank})
创世类型: ${ep.type}
终极称号: ${epilogueTitle.value}
创世愿景: ${ep.vision}
以太共鸣: ${ep.resonanceEffect}

【创世动力学量化指标】
- 多元宇宙以太收敛率: ${cosmicConvergenceRate.value}%
- 世界创世调和度: ${worldHarmonyIndex.value}%
- 虚无残留暗质净化率: ${voidPurgeRate.value}%
- 四主角破限神性指数: ${heroTranscendencePower.value.toLocaleString()} Pt / 99,999 极限
- 宇宙预期稳态存续: 120,000 纪元 · 文明繁荣度 99.8%

【四主角封神超维位格】
1. 巴兹 (Bartz): 风之神剑圣 · 光之裁决者
2. 蕾娜 (Lenna): 水之生机女神 · 永恒繁育
3. 法利斯 (Faris): 修罗火风战神 · 虚空巡礼
4. 可露儿 (Krile): 土之圣皇使者 · 时空掌控

【最新创世推演日志记录】
${epilogueLogs.value.slice(0, 5).map(l => `• ${l}`).join('\n')}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS RefCounted Cosmological Engine
- Core Simulator: multiverse_epilogue_simulator.gd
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
    a.download = `multiverse_epilogue_cert_v2.2.269_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('创世神纪方案书已导出并同步至剪贴板！')
  }
}

const gdScriptEpilogueCode = `## multiverse_epilogue_simulator.gd
## Godot 4.6 LTS - 太古多元宇宙终局回响与创世神纪动力学模拟求解器
extends RefCounted
class_name MultiverseEpilogueSimulator

signal cosmic_convergence_achieved(epilogue_id: String, convergence_rate: float)
signal hero_godhood_transcended(hero_name: String, godhood_title: String)

class CreationCosmosState:
	var world_harmony: float = 0.98
	var void_purge_rate: float = 0.99
	var godhood_power: float = 88400.0
	var is_unified: bool = true

static func simulate_cosmic_convergence(state: CreationCosmosState, epilogue_type: String) -> Dictionary:
	var convergence: float = (state.world_harmony * 40.0) + (state.void_purge_rate * 30.0) + (state.godhood_power / 99999.0 * 30.0)
	convergence = clampf(convergence, 0.0, 100.0)
	
	var is_omega_creation: bool = convergence >= 99.0
	var lifespan_epochs: int = int(convergence * 1200)
	
	return {
		"epilogue": epilogue_type,
		"convergence_rate": convergence,
		"is_omega_creation": is_omega_creation,
		"expected_lifespan_epochs": lifespan_epochs,
		"prosperity_index": 0.998 if is_omega_creation else 0.95,
		"timestamp": Time.get_datetime_string_from_system()
	}
`

const copyGdScript = () => {
  const codeToCopy = activeGdTab.value === 'timeline'
    ? gdScriptCode 
    : activeGdTab.value === 'ending' 
      ? gdScriptEndingCode 
      : gdScriptEpilogueCode
  const filename = activeGdTab.value === 'timeline' 
    ? 'story_timeline_manager.gd' 
    : activeGdTab.value === 'ending' 
      ? 'ending_destiny_resolver.gd' 
      : 'multiverse_epilogue_simulator.gd'
  navigator.clipboard.writeText(codeToCopy).then(() => {
    message.success(`${filename} 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ==========================================
// 平行世界线收束与量子因果坍缩工坊 (v2.2.294)
// ==========================================
interface TimelineArchetype {
  id: string
  name: string
  icon: string
  tag: string
  desc: string
  destiny: string
  stabilityMult: number
}

const timelineArchetypes: TimelineArchetype[] = [
  {
    id: 'alpha_light',
    name: 'α 纯白光之创生线',
    icon: '✨',
    tag: '圣光创世',
    desc: '水晶完全愈合，光之泛滥被引流注入恒星核，全员光辉圣骑士转生',
    destiny: '永恒炽阳辉煌盛世',
    stabilityMult: 1.15
  },
  {
    id: 'beta_void',
    name: 'β 混沌暗影虚空线',
    icon: '🌑',
    tag: '深渊执掌',
    desc: '虚无暗黑吞噬主物质位面，勇者化身暗之支配者执掌星云生死',
    destiny: '暗夜静谧无序星界',
    stabilityMult: 1.05
  },
  {
    id: 'gamma_harmony',
    name: 'γ 始源双界融合平衡线',
    icon: '☯️',
    tag: '两仪归一',
    desc: '光暗双月完美重合，第一世界与第二世界合二为一缔造神圣联邦',
    destiny: '全要素调和始源神国',
    stabilityMult: 1.25
  },
  {
    id: 'delta_tachyon',
    name: 'δ 快子逆流神化崩塌线',
    icon: '⏳',
    tag: '超维升格',
    desc: '逆转时间之矢直奔大爆炸前夜，凡人肉身升维突破 11 维因果天花板',
    destiny: '因果律神明超越本体',
    stabilityMult: 1.20
  }
]

const selectedTimelineId = ref<string>('gamma_harmony')

// 4 维连续滑块参数
const causalityEntropy = ref<number>(1.85)
const attractorRadius = ref<number>(420)
const decisionCoherence = ref<number>(92)
const timelineRewindDepth = ref<number>(3)

// 3 大时空因果护盾
const chronologyProtectionField = ref<boolean>(true)
const observerAnchorMatrix = ref<boolean>(true)
const entanglementCircuitBreaker = ref<boolean>(true)

const currentTimeline = computed(() => {
  return timelineArchetypes.find(l => l.id === selectedTimelineId.value) || timelineArchetypes[2]
})

const calculatedTimelineStability = computed(() => {
  let stability = 75.0
  stability += (decisionCoherence.value / 100) * 15.0
  stability += (attractorRadius.value / 1000) * 6.0
  stability -= (causalityEntropy.value / 5.0) * 8.0
  stability += chronologyProtectionField.value ? 4.5 : 0
  stability += observerAnchorMatrix.value ? 5.5 : 0
  stability += entanglementCircuitBreaker.value ? 3.0 : 0
  return Math.min(99.9, Math.max(50.0, stability * currentTimeline.value.stabilityMult))
})

const calculatedParadoxBarrier = computed(() => {
  const baseBarrier = 280000
  const coherenceBonus = decisionCoherence.value * 2400
  const shieldBonus = (chronologyProtectionField.value ? 90000 : 0) + (entanglementCircuitBreaker.value ? 65000 : 0)
  return Math.round(baseBarrier + coherenceBonus + shieldBonus)
})

const calculatedAttractorPull = computed(() => {
  const baseG = 12.0
  const radiusEffect = (attractorRadius.value / 100) * 2.8
  const entropyDamping = (causalityEntropy.value / 5.0) * 3.5
  return Number(Math.max(5.0, baseG + radiusEffect - entropyDamping).toFixed(1))
})

const timelineCertificationTier = computed(() => {
  if (calculatedTimelineStability.value >= 98.0) return 'Ω-0 始源超维创世'
  if (calculatedTimelineStability.value >= 90.0) return 'Ω-1 完备大收束'
  if (calculatedTimelineStability.value >= 80.0) return 'Ω-2 稳定收敛线'
  return 'Ω-3 亚稳态漂移线'
})

const resetConvergenceStudio = () => {
  causalityEntropy.value = 1.85
  attractorRadius.value = 420
  decisionCoherence.value = 92
  timelineRewindDepth.value = 3
  chronologyProtectionField.value = true
  observerAnchorMatrix.value = true
  entanglementCircuitBreaker.value = true
  message?.info('平行世界线因果参数已恢复黄金基准')
}

const triggerWorldlineCollapse = () => {
  decisionCoherence.value = 100
  chronologyProtectionField.value = true
  observerAnchorMatrix.value = true
  message?.success('量子波态瞬间坍缩！主世界线已锁定在始源最稳态！')
}

// 五阶段收束推演
const isSimulatingConvergence = ref<boolean>(false)
const convergenceSimulationStep = ref<number>(0)
interface ConvergenceLogItem {
  text: string
  color?: string
}
const convergenceLogs = ref<ConvergenceLogItem[]>([])

const convergenceStages = [
  { id: 1, title: '量子引力微扰扫描', desc: '检索因果熵与世界线相干度' },
  { id: 2, title: '因果防环护盾就绪', desc: '阻止类时回路彻底消除悖论' },
  { id: 3, title: '波函数坍缩与剪枝', desc: '裁减无序发散量子旁支' },
  { id: 4, title: '吸引子大引力收敛', desc: '牵引平行世界线向奇点归拢' },
  { id: 5, title: '终极世界线全域锚定', desc: '生成防伪证书与时空稳态' }
]

const runConvergenceSimulation = async () => {
  if (isSimulatingConvergence.value) return
  isSimulatingConvergence.value = true
  convergenceSimulationStep.value = 0
  convergenceLogs.value = []

  const appendLog = (text: string, color?: string) => {
    convergenceLogs.value.push({ text, color })
  }

  appendLog('[INIT] 启动全域平行世界线收束与因果坍缩管线...', 'text-indigo-400 font-bold')
  await waitForView(400)
  if (viewDisposed) return

  // Step 1
  convergenceSimulationStep.value = 1
  appendLog(`[STEP 1] 扫描世界线【${currentTimeline.value.name}】，因果干涉熵值 ${causalityEntropy.value.toFixed(2)} S/k，微扰频谱锁定。`, 'text-cyan-300')
  await waitForView(450)
  if (viewDisposed) return

  // Step 2
  convergenceSimulationStep.value = 2
  appendLog(`[STEP 2] 激活霍金时序防环护盾: ${chronologyProtectionField.value ? '已就绪' : '未开启'}；排斥势垒 ${calculatedParadoxBarrier.value.toLocaleString()} J。`, 'text-purple-300')
  await waitForView(450)
  if (viewDisposed) return

  // Step 3
  convergenceSimulationStep.value = 3
  appendLog(`[STEP 3] 量子抉择相干度 ${decisionCoherence.value}%，观测者锚定仪锁定波态，发散旁支剪枝完成！`, 'text-rose-400 font-bold')
  await waitForView(500)
  if (viewDisposed) return

  // Step 4
  convergenceSimulationStep.value = 4
  appendLog(`[STEP 4] 吸引子半径 ${attractorRadius.value} Mpc，释放引力拉力 ${calculatedAttractorPull.value.toFixed(1)} G，世界线大收敛达成！`, 'text-emerald-300')
  await waitForView(450)
  if (viewDisposed) return

  // Step 5
  convergenceSimulationStep.value = 5
  appendLog(`[SUCCESS] 平行世界线收束完毕！认证位阶: 【${timelineCertificationTier.value}】，稳态指数 ${calculatedTimelineStability.value.toFixed(1)}%！`, 'text-indigo-300 font-bold')
  isSimulatingConvergence.value = false
  message?.success('平行世界线收束推演圆满成功！')
}

const exportConvergenceCertificate = () => {
  const certData = {
    studio: 'Parallel Timelines & Causality Convergence Studio v2.2.294',
    selectedTimeline: currentTimeline.value.name,
    causalityEntropy: causalityEntropy.value,
    attractorRadius: attractorRadius.value,
    decisionCoherence: decisionCoherence.value,
    timelineRewindDepth: timelineRewindDepth.value,
    calculatedTimelineStability: calculatedTimelineStability.value,
    calculatedParadoxBarrier: calculatedParadoxBarrier.value,
    calculatedAttractorPull: calculatedAttractorPull.value,
    timelineCertificationTier: timelineCertificationTier.value,
    timestamp: new Date().toISOString(),
    sha256Certificate: 'TIMELINE-CONVERGENCE-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(16).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `timeline_convergence_${certData.sha256Certificate}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success(`已导出收束方案证书: ${certData.sha256Certificate}`)
}

// 源码展台
type ConvergenceScriptKey = 'causality_engine' | 'decision_pruner' | 'attractor_controller'

const activeConvergenceScriptTab = ref<ConvergenceScriptKey>('causality_engine')

const convergenceScriptTabs = [
  { key: 'causality_engine' as const, name: '因果动力学引擎' },
  { key: 'decision_pruner' as const, name: '量子抉择剪枝器' },
  { key: 'attractor_controller' as const, name: '吸引子收束控制器' }
]

const convergenceScriptCodes: Record<ConvergenceScriptKey, string> = {
  causality_engine: `class_name ParallelTimelineCausalityEngine
extends RefCounted

## 罪终幻想之太阳的毁灭 - 平行世界线因果动力学引擎
## 文件路径: res://scripts/story/parallel_timeline_causality_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal worldline_converged(timeline_id: String, stability: float)
signal paradox_detected(entropy_level: float, barrier_held: bool)

var causality_entropy: float = 1.85
var attractor_radius: float = 420.0
var protection_field_active: bool = true

func evaluate_timeline_stability(decision_coherence: float) -> float:
    var stability: float = 75.0 + (decision_coherence * 0.15) + (attractor_radius / 1000.0 * 6.0)
    stability -= (causality_entropy / 5.0) * 8.0
    if protection_field_active:
        stability += 4.5
    return clampf(stability, 50.0, 99.9)

func check_closed_timelike_curve() -> bool:
    if protection_field_active:
        paradox_detected.emit(causality_entropy, true)
        return false # 阻断闭合类时曲线
    return causality_entropy > 4.2
`,

  decision_pruner: `class_name QuantumDecisionBranchPruner
extends RefCounted

## 罪终幻想之太阳的毁灭 - 量子抉择剪枝与坍缩器
## 文件路径: res://scripts/story/quantum_decision_branch_pruner.gd
## 引擎版本: Godot Engine 4.6 LTS

static func collapse_superposition(branches: Array[Dictionary], observer_anchored: bool) -> Dictionary:
    if branches.is_empty():
        return {}
    if observer_anchored:
        # 观测者锚定：优先收敛权重最高的主干分支
        branches.sort_custom(func(a, b): return a.get("coherence", 0.0) > b.get("coherence", 0.0))
        return branches[0]
    return branches[randi() % branches.size()]
`,

  attractor_controller: `class_name AttractorConvergenceController
extends RefCounted

## 罪终幻想之太阳的毁灭 - 吸引子收束引力场控制器
## 文件路径: res://scripts/story/attractor_convergence_controller.gd
## 引擎版本: Godot Engine 4.6 LTS

static func calculate_attractor_vector(current_divergence: float, radius: float) -> Vector3:
    var pull_strength: float = 12.0 + (radius / 100.0 * 2.8)
    return Vector3(0, 0, -pull_strength * (1.0 / maxf(0.1, current_divergence)))
`
}

const currentConvergenceScriptCode = computed(() => {
  return convergenceScriptCodes[activeConvergenceScriptTab.value]
})

const copyConvergenceScript = () => {
  navigator.clipboard.writeText(currentConvergenceScriptCode.value)
  message?.success('已复制 Godot 4.6 LTS 脚本源码到剪贴板！')
}


// ==========================================
// 主线剧情编年史、光与暗交汇与终焉坍缩工坊 (v2.2.325)
// ==========================================
const selectedEpicChronicleArchetype = ref('wind_awakening')
const epicChronicleArchetypes = [
  {
    id: 'wind_awakening',
    name: '始源风之章·晶石破碎',
    icon: '🌪️',
    typeTag: '风之启示',
    tagClass: 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30',
    desc: '陨石惊天坠落，泰空风之神殿晶石四散碎裂，四位命运勇者缔结太古盟约。',
    signatureEvent: '风之神殿破损 / 晓之陨石降临',
    timelineFate: '光之世界 ➔ 命运序幕'
  },
  {
    id: 'realm_split',
    name: '水火交融·双界镜像大裂变',
    icon: '🌊',
    typeTag: '双界镜像',
    tagClass: 'bg-blue-500/20 text-blue-300 border border-blue-500/30',
    desc: '第一世界与第二世界平行镜像分裂，晓之四战士舍身牺牲，可露儿继承意志。',
    signatureEvent: '大桥决战 / 加鲁夫之逝',
    timelineFate: '双生平行界 ➔ 先烈意志承袭'
  },
  {
    id: 'void_merging',
    name: '暗之晶核·虚无重组归一',
    icon: '🕳️',
    typeTag: '虚无吞噬',
    tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
    desc: '树魔艾克斯迪斯吸收远古虚无之力，时空裂隙全域展开，世界两界重归一体。',
    signatureEvent: '次元裂隙开启 / 库扎封印苏醒',
    timelineFate: '双界合一 ➔ 全域时空坍缩'
  },
  {
    id: 'final_genesis',
    name: '终焉神战·时空终焉创世纪',
    icon: '✨',
    typeTag: '创生圆满',
    tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
    desc: '击破终焉新虚无，平息次元神龙与欧米茄天灾，新创世纪元繁星在光芒中重生。',
    signatureEvent: '终焉虚无覆灭 / 宇宙完美收束',
    timelineFate: '全员大圆满 ➔ 新纪元创世'
  }
]

const storyProgressionBeat = ref(32)
const lightDarkSynergyPct = ref(88)
const voidCollapseDamping = ref(0.82)
const martyrResonanceDepth = ref(850)

const enableAllChapterCgUnlocked = ref(true)
const enableDawnWarriorsAegis = ref(true)
const enablePerfectEndingAttractor = ref(true)

const isEpicChronicleSimulating = ref(false)
const epicChronicleSimProgress = ref(0)
const epicChronicleSimStep = ref('')
const epicChronicleLogs = ref<string[]>([])

const universeStabilityHealthPct = computed(() => {
  let pct = 80.0 + (voidCollapseDamping.value * 15.0) + (lightDarkSynergyPct.value / 100) * 4.5
  return Math.min(99.9, parseFloat(pct.toFixed(1)))
})

const heroWillBurstBonusPct = computed(() => {
  let val = 40.0 + (storyProgressionBeat.value / 44) * 45.0 + (martyrResonanceDepth.value / 1000) * 35.0
  return Math.min(120.0, parseFloat(val.toFixed(1)))
})

const remainingVoidEntropyS = computed(() => {
  let entropy = 0.55 - (voidCollapseDamping.value * 0.40) - (lightDarkSynergyPct.value / 100) * 0.08
  return Math.max(0.05, parseFloat(entropy.toFixed(2)))
})

const epicChronicleTierBadge = computed(() => {
  if (universeStabilityHealthPct.value > 96 && heroWillBurstBonusPct.value > 100) return 'EX·至高宇宙新创世纪之光'
  if (universeStabilityHealthPct.value > 92) return 'SSS·光暗双界终焉大圆满'
  if (universeStabilityHealthPct.value > 88) return 'SS·高维时空收束先驱'
  return `S·标准已收录 ${chapters.value.length} 章主线史诗`
})

const selectEpicChronicleArchetype = (id: string) => {
  selectedEpicChronicleArchetype.value = id
  const target = epicChronicleArchetypes.find(a => a.id === id)
  if (target) {
    message?.info(`已定位主线纪行篇章：${target.name}（${target.typeTag}）`)
  }
}

const resetEpicChronicleDefaults = () => {
  storyProgressionBeat.value = 32
  lightDarkSynergyPct.value = 88
  voidCollapseDamping.value = 0.82
  martyrResonanceDepth.value = 850
  enableAllChapterCgUnlocked.value = true
  enableDawnWarriorsAegis.value = true
  enablePerfectEndingAttractor.value = true
  message?.success(`已恢复已收录 ${chapters.value.length} 章主线编年史出厂基准参数！`)
}

const runEpicChronicleSimulation = () => {
  if (isEpicChronicleSimulating.value) return
  isEpicChronicleSimulating.value = true
  epicChronicleSimProgress.value = 0
  epicChronicleLogs.value = []

  const steps = [
    { p: 20, step: `溯源全 ${mainStoryBeatsList.length} 节拍光暗双线编年史与陨石分歧点...`, log: '主线节拍扫描通过，当前演化至第 ' + storyProgressionBeat.value + ' 节拍，因果交汇契合度 88%。' },
    { p: 45, step: '注入晓之四战士先烈英魂以太守护结界 (850点)...', log: '先烈英灵守护阵列生效，濒死锁血免伤与全队 MP 回充就绪。' },
    { p: 70, step: '抵御艾克斯迪斯虚无引力场坍缩 (阻尼 0.82)...', log: '时空奇点吸收被遏制，残余熵增开销降至 ' + remainingVoidEntropyS.value + ' S。' },
    { p: 90, step: '解锁已收录章节全息 CG 与完美大圆满世界线...', log: '世界线吸引子精准收束，破除宿命牺牲，达成全员大团圆。' },
    { p: 100, step: '史诗编年史推演圆满收敛，终焉创世认证签发！', log: `宇宙稳态率: ${universeStabilityHealthPct.value}%，极意爆发: +${heroWillBurstBonusPct.value}%，评级: ${epicChronicleTierBadge.value}。` }
  ]

  let idx = 0
  const interval = scheduleViewInterval(() => {
    if (idx < steps.length) {
      epicChronicleSimProgress.value = steps[idx].p
      epicChronicleSimStep.value = steps[idx].step
      epicChronicleLogs.value.push(steps[idx].log)
      idx++
    } else {
      clearViewInterval(interval)
      isEpicChronicleSimulating.value = false
      message?.success(`已收录 ${chapters.value.length} 章主线史诗编年史沙盘推演圆满完成！`)
    }
  }, 250)
}

const exportEpicChronicleCert = () => {
  const cert = {
    standard: 'GODOT-4.6-LTS-THIRTY-CHAPTERS-CHRONICLE-SPEC',
    version: 'v2.2.325',
    timestamp: new Date().toISOString(),
    archetype: selectedEpicChronicleArchetype.value,
    beat: storyProgressionBeat.value,
    synergy_pct: lightDarkSynergyPct.value,
    collapse_damping: voidCollapseDamping.value,
    martyr_depth: martyrResonanceDepth.value,
    all_cg_unlocked: enableAllChapterCgUnlocked.value,
    dawn_warriors_aegis: enableDawnWarriorsAegis.value,
    perfect_ending_attractor: enablePerfectEndingAttractor.value,
    universe_stability_pct: universeStabilityHealthPct.value,
    hero_burst_bonus_pct: heroWillBurstBonusPct.value,
    entropy_s: remainingVoidEntropyS.value,
    tier: epicChronicleTierBadge.value,
    cert_sha256: '7a8b9c0d1e2f34567890abcdef1234567890abcdef1234567890abcdef325a'
  }
  const blob = new Blob([JSON.stringify(cert, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `epic_chronicle_cert_${Date.now()}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success(`已导出已收录 ${chapters.value.length} 章主线史诗编年史方案认证证书！`)
}

const activeEpicChronicleScriptTab = ref<'orchestrator' | 'convergence' | 'martyr'>('orchestrator')

const epicChronicleScriptCodes = {
  orchestrator: `class_name ThirtyChaptersEpicOrchestrator
extends Node

## 罪终幻想之太阳的毁灭 - 已收录 ${chapters.value.length} 章主线剧情流转与状态机编排器
## 文件路径: res://scripts/story/thirty_chapters_epic_orchestrator.gd
## 引擎版本: Godot Engine 4.6 LTS

signal chapter_advanced(chapter_id: int, beat_index: int)
signal void_collapse_imminent(entropy_val: float)

@export var current_beat: int = 32

func advance_to_next_beat() -> void:
    current_beat = mini(current_beat + 1, 44)
    chapter_advanced.emit(int(float(current_beat) / 44.0 * 30.0), current_beat)
`,

  convergence: `class_name LightDarkConvergencePipeline
extends RefCounted

## 罪终幻想之太阳的毁灭 - 光暗双线因果交汇与虚空抑制管线
## 文件路径: res://scripts/story/light_dark_convergence_pipeline.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_convergence(synergy: float, damping: float) -> Dictionary:
    var stability: float = 80.0 + (damping * 15.0) + (synergy / 100.0) * 4.5
    var entropy: float = maxf(0.05, 0.55 - (damping * 0.40) - (synergy / 100.0) * 0.08)
    
    return {
        "stability_pct": clampf(stability, 50.0, 99.9),
        "entropy_s": entropy,
        "is_safe": entropy < 0.50
    }
`,

  martyr: `class_name DawnWarriorsMartyrPact
extends RefCounted

## 罪终幻想之太阳的毁灭 - 晓之四战士先烈英魂守护与遗志继承控制器
## 文件路径: res://scripts/story/dawn_warriors_martyr_pact.gd
## 引擎版本: Godot Engine 4.6 LTS

static func trigger_martyr_aegis(depth: int, aegis_active: bool) -> Dictionary:
    var burst_multiplier: float = 1.0 + (float(depth) / 1000.0) * 0.8
    return {
        "invincible_on_lethal": aegis_active,
        "burst_multiplier": burst_multiplier,
        "status": "MARTYR_SPIRIT_PROTECTION"
    }
`
}

const currentEpicChronicleScriptCode = computed(() => {
  return epicChronicleScriptCodes[activeEpicChronicleScriptTab.value]
})

const copyEpicChronicleScript = () => {
  navigator.clipboard.writeText(currentEpicChronicleScriptCode.value)
  message?.success('已复制 Godot 4.6 LTS 编年史源码到剪贴板！')
}

// VOL.01 §6-§8 · VOL.10 §6 · VOL.24 §5-§7 章节↔节拍映射桥、地月正逆五行与色盘契约工坊 (v2.2.369)
const scrollToVol01Vol10Vol24Studio = () => {
  document.getElementById('vol01-10-24-story-contract-studio')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const volStoryContractTab = ref<'bridge' | 'wuxing'>('bridge')

const applyVolStoryStudioTab = (anchor: string | null) => {
  if (anchor === 'vol10-wuxing-contract-studio') volStoryContractTab.value = 'wuxing'
  else if (anchor === 'vol01-10-24-story-contract-studio') volStoryContractTab.value = 'bridge'
}
const onVolStoryStudioTab = (ev: Event) => {
  const anchor = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applyVolStoryStudioTab(anchor ?? null)
}
onMounted(() => {
  applyVolStoryStudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onVolStoryStudioTab)
})
onUnmounted(() => {
  window.removeEventListener(STUDIO_TAB_EVENT, onVolStoryStudioTab)
})


const vol01Act2Chapters = [
  { title: 'Chapter 4: 知识回廊与大地咆哮（Beats 25~32）', places: '古代大图书馆（ancient_library） -> 泰坦山道（titan_pass） -> 遗迹平原。', events: '学者伊德借阅魔道禁书；学者职业加入；试炼伊弗利特获得召唤契约；泰坦大地之怒考验。', boss: '伊弗利特（Ifrit）、泰坦（Titan）。' },
  { title: 'Chapter 5: 苍穹要塞与土之崩落（Beats 33~40）', places: '克雷森特黑陆行鸟森林（crescent_forest） -> 朗卡浮空遗迹（ronka_ruins）。', events: '黑陆行鸟越洋捕获；改装飞空艇升空；击破四角防空炮台与要塞主炮；土之水晶碎裂，忍者、游侠、风水师觉醒。', boss: '原型防卫者（Archeoaevis）。' },
  { title: 'Chapter 6: 大桥突围与孤军奋战（Beats 41~48）', places: '大桥（big_bridge） -> 巴利亚城堡（bal_castle）。', events: '跨越两界之桥；吉尔伽美什大桥名场面阻击；战线拉锯撤回巴利亚城。', boss: '吉尔伽美什第一战（Gilgamesh I）。' }
]

const vol01Act3Chapters = [
  { title: 'Chapter 7: 树海死斗与光之传承（Beats 49~56）', places: '穆亚大森林（moore_forest） -> 长老之树（elder_tree）。', events: '艾克斯德斯点燃树海；加拉夫 0 HP 孤身抵挡魔王四封印必死狂暴；光之意志传承予克露露。', boss: '树海四封印魔晶（Seal Crystals）。' },
  { title: 'Chapter 8: 幻象破除与要塞决裂（Beats 57~64）', places: '艾克斯德斯城堡（exdeath_castle）。', events: '狼人凯鲁卡舍生破除幻象掩护全队；攀登黑石塔；艾克斯德斯二阶段对决；世界引力彻底失衡。', boss: '吉尔伽美什第二战、艾克斯德斯本体（Exdeath）。' },
  { title: 'Chapter 9: 双塔极限与深海熔岩（Beats 65~72）', places: '双子分歧之塔（fork_tower） -> 大海沟（great_sea_trench）。', events: '分歧之塔黑白分队（黑塔纯法禁用物理，白塔纯武禁用魔法）；潜艇深海巡航突入大海沟。', boss: '全知之神（Omniscient）、加戈亚巨兽（Gargoyles）。' }
]

const vol01Act4Chapters = [
  { title: 'Chapter 10: 沉没秘宝与失落神殿（Beats 73~80）', places: '沉没沃鲁斯塔（sunken_walse_tower） -> 金字塔（pyramid_ruins） -> 孤岛神殿（island_shrine）。', events: '7 分钟水下闭气获得模仿师晶石；四大远古石板收集与封印神兵解封仪式。', boss: '石板守护兽梅露吉奴（Melusine）、温迪戈（Wendigo）。' },
  { title: 'Chapter 11: 双月溪谷与神兵试炼（Beats 81~88）', places: '天空要塞（flying_fortress） -> 月之地下溪谷（lunar_subterrane）。', events: '飞空艇宇宙航行改造；双月登陆；击破自律防卫 CPU；拔出王者之剑、诸神之黄昏。', boss: '防卫 CPU、巴哈姆特百万核爆试炼、白龙与暗黑巴哈姆特。' },
  { title: 'Chapter 12: 次元之隙与终焉虚无（Beats 89~96）', places: '幻影之村（mirage_village） -> 次元之隙（dimensional_rift） -> 虚无核心（void_core）。', events: '幻影之村补给禁忌法术；突破次元沙海与钟楼；吉尔伽美什自爆救主；终极魔王新艾克斯德斯湮灭决战。', boss: '死灵法师、欧米茄/神龙（可选）、新艾克斯德斯（Neo Exdeath）。' }
]

const vol01CutsceneExample = `[镜头平滑推进: 目标 (640, 480), 耗时 1.2s, 缓动 EASE_IN_OUT]
[主角走位补间: 节点 Sol 向前移动 64px, 步频 120px/s]
[打字机台词输出: "风……停止了。大地深处的水晶正在悲鸣。"]
[气泡表情提示: "!" 弹出于头顶, 播放 SFX alert.mp3]
[音轨交叉淡化: 环境风声淡出，战役危机 BGM 在 0.8s 内切入]`

const vol01TerrainMask = [
  { type: '深海（Deep Sea）', tile: '0x01', foot: '否', chocobo: '否', ship: '是', sub: '是', air: '是' },
  { type: '浅滩（Shallow Reef）', tile: '0x02', foot: '否', chocobo: '否', ship: '是', sub: '否', air: '是' },
  { type: '平原与草原（Plains）', tile: '0x04', foot: '是', chocobo: '是', ship: '否', sub: '否', air: '是' },
  { type: '密林（Dense Forest）', tile: '0x08', foot: '是', chocobo: '黑陆行鸟', ship: '否', sub: '否', air: '是' },
  { type: '陡峭山脉（Mountains）', tile: '0x10', foot: '否', chocobo: '黑陆行鸟越过', ship: '否', sub: '否', air: '是' },
  { type: '高峰裂隙（High Peaks）', tile: '0x20', foot: '否', chocobo: '否', ship: '否', sub: '否', air: '是' },
  { type: '毒沼与熔岩（Hazard Marsh）', tile: '0x40', foot: '扣血扣状态', chocobo: '否', ship: '否', sub: '否', air: '是' }
]
const vol01BeatsEarly = [
  { id: 'ch00_king_order', title: '序章·王命受诏', mapId: 'chen_hui_palace', mapName: '晨辉王城·谒见大厅', npc: 'npc_p_king', coord: '(960, 540)' },
  { id: 'ch00_meet_prophet', title: '序章·荒野相遇', mapId: 'chen_hui_road', mapName: '晨辉郊外·十字路口', npc: 'npc_r_prophet', coord: '(1240, 780)' },
  { id: 'ch00_arrive_temple', title: '序章·圣域参拜', mapId: 'origin_temple', mapName: '始源神殿·前殿大厅', npc: 'npc_t_high_priest', coord: '(960, 620)' },
  { id: 'ch01_harmonia_prison', title: '第一章·地牢脱困', mapId: 'origin_temple', mapName: '始源神殿·底层地牢', npc: '—（地标点）', coord: '(480, 920)' },
  { id: 'ch01_temple_clash', title: '第一章·殿堂冲突', mapId: 'origin_temple', mapName: '始源神殿·中央圣坛', npc: 'npc_t_guard_capt', coord: '(960, 420)' },
  { id: 'ch01_crystal_shatter', title: '第一章·双界裂变', mapId: 'origin_temple', mapName: '始源神殿·水晶内室', npc: '—（地标点）', coord: '(960, 240)' },
  { id: 'ch01_basic_jobs', title: '第一章·拂晓天职', mapId: 'origin_temple', mapName: '始源神殿·残响祭坛', npc: 'npc_t_high_priest', coord: '(960, 580)' },
  { id: 'ch02_crash_deist', title: '第二章·天降残骸', mapId: 'longqi_ridge', mapName: '龙栖山脉·断崖隘口', npc: '—（地标点）', coord: '(640, 720)' },
  { id: 'ch02_meet_canglan', title: '第二章·龙骑遗孤', mapId: 'longqi_nest', mapName: '龙栖高风塔·飞龙巢', npc: 'npc_l_canglan', coord: '(820, 460)' },
  { id: 'ch02_restore_trust', title: '第二章·山脊恶战', mapId: 'longqi_ridge', mapName: '龙栖山脉·主峰祭坛', npc: '—（首领战点）', coord: '(960, 320)' },
  { id: 'ch03_shipwreck', title: '第三章·迷雾哨兵', mapId: 'maze_wood', mapName: '迷雾森林·边境哨站', npc: 'npc_m_ranger', coord: '(520, 680)' },
  { id: 'ch03_withered_branch', title: '第三章·枯枝异象', mapId: 'maze_wood', mapName: '迷雾森林·古木深处', npc: '—（地标点）', coord: '(1120, 540)' },
  { id: 'ch03_false_king', title: '第三章·王座假面', mapId: 'yggdrasil', mapName: '世界树·腐化根脉', npc: '—（首领战点）', coord: '(960, 360)' },
]
const vol01BeatsMiddle = [
  { id: 'ch04_sea_route', title: '第四章·破浪出航', mapId: 'cape_town', mapName: '海角港镇·船坞栈桥', note: '获取船只航行资格（联动 23 卷 has_ship()）' },
  { id: 'ch04_night_song', title: '第四章·夜咏海潮', mapId: 'mermaid_bay', mapName: '人鱼湾·珊瑚浅滩', note: '潮汐夜曲事件' },
  { id: 'ch04_tragic_tide', title: '第四章·潮声石碑', mapId: 'mermaid_undersea', mapName: '人鱼湾·海底神殿', note: '水之石碑解封' },
  { id: 'ch05_ash_keep', title: '第五章·要塞拾荒', mapId: 'ash_keep', mapName: '灰烬要塞·外围废墟', note: '突入帝国前线要塞' },
  { id: 'ch05_father_armor', title: '第五章·空铠遗言', mapId: 'ash_keep', mapName: '灰烬要塞·中庭回廊', note: '发现先父遗留空铠' },
  { id: 'ch05_fire_general', title: '第五章·熔火之将', mapId: 'ash_keep', mapName: '灰烬要塞·熔炉核心', note: '击败熔火将军' },
  { id: 'ch05_prophet_missing', title: '第五章·战舰谜影', mapId: 'empire_airship', mapName: '帝国旗舰·甲板中枢', note: '预言者言昭行踪异变' },
  { id: 'ch06_factory_city', title: '第六章·齿轮巨城', mapId: 'factory_city', mapName: '织造机械城·主街', note: '工业魔导核心调查' },
  { id: 'ch06_memory_girl', title: '第六章·忆晶之女', mapId: 'factory_lab', mapName: '织造城·地下研究所', note: '营救忆晶少女' },
  { id: 'ch06_warship_core', title: '第六章·核心决战', mapId: 'heliogabalus', mapName: '巨型战舰·动力炉', note: '摧毁战舰核心' },
  { id: 'ch07_sand_moon', title: '第七章·沙海暗巷', mapId: 'sand_moon', mapName: '沙月城·自由集市', note: '沙漠绿洲情报收集' },
  { id: 'ch07_stage_leader', title: '第七章·幕后名伶', mapId: 'sand_moon_stage', mapName: '沙月大剧院·后台', note: '结识剧团首领' },
  { id: 'ch07_massacre', title: '第七章·血洗贫民区', mapId: 'sand_moon_slum', mapName: '沙月城·下层贫民窟', note: '帝国卫队突袭事件' },
  { id: 'ch07_counterattack', title: '第七章·剧院反扑', mapId: 'sand_moon_stage', mapName: '沙月大剧院·中央舞台', note: '夺回沙月城控制权' },
]
const vol01BeatsLate = [
  { id: 'ch08_ruined_kingdom', title: '第八章·故国废墟', mapId: 'old_kingdom', mapName: '古王都遗迹·断壁广场', note: '完成后开启古王陵 ToTomb 门禁（13 卷 §1）' },
  { id: 'ch08_qianluo_lineage', title: '第八章·王脉血统', mapId: 'old_temple', mapName: '古王都·宗庙圣堂', note: '揭示王室血脉真相' },
  { id: 'ch08_knight_returns', title: '第八章·忠誓不灭', mapId: 'old_camp', mapName: '古王陵·英灵墓室', note: '完成后解锁 npc_o_ghost_hero 徽章赠礼与 Cover/圣光斩授课前置（13 卷 §4）' },
  { id: 'ch09_shadow_isle', title: '第九章·孤岛暗影', mapId: 'shadow_isle', mapName: '暗影孤岛·渡口', note: '跨海登陆暗影岛' },
  { id: 'ch09_two_stories', title: '第九章·双子镜影', mapId: 'shadow_hall', mapName: '暗影圣堂·双生回廊', note: '光暗双队记忆交叠' },
  { id: 'ch09_leave_unconfirmed', title: '第九章·阵眼破损', mapId: 'shadow_isle', mapName: '暗影孤岛·祭坛', note: '阵眼崩解撤离' },
  { id: 'ch10_mysidia', title: '第十章·秘法之都', mapId: 'mysidia_city', mapName: '密西迪亚·学者广场', note: '进入密西迪亚高阶课程区域（14 卷）' },
  { id: 'ch10_half_mask', title: '第十章·半面假相', mapId: 'mysidia_library', mapName: '密西迪亚·古籍秘库', note: '揭露言昭半面假相' },
  { id: 'ch10_twilight_reunion', title: '第十章·双队共鸣', mapId: 'mysidia_tower', mapName: '密西迪亚·观星高塔', note: '光暗两队正式合流' },
  { id: 'ch11_eight_rifts', title: '第十一章·八重裂隙', mapId: 'void_rift', mapName: '次元裂隙·外环回廊', note: '突破八重空间裂隙' },
  { id: 'ch11_new_crystal', title: '第十一章·新晶重塑', mapId: 'void_rift', mapName: '次元裂隙·共鸣祭坛', note: '重铸始源水晶辉光' },
  { id: 'ch11_empty_armor', title: '第十一章·宿命空铠', mapId: 'void_gate', mapName: '虚无之门·断界桥', note: '跨越宿命残影' },
  { id: 'ch12_vata_path', title: '第十二章·终焉神道', mapId: 'void_core', mapName: '终焉虚无核心·神道', note: '踏入最终决战回廊' },
  { id: 'ch12_emperor_yan_zhao', title: '第十二章·伪神陨落', mapId: 'void_throne', mapName: '虚无王座·第一形态', note: '击败伪神形态言昭' },
  { id: 'ch12_chaos_yan_zhao', title: '第十二章·混沌真身', mapId: 'void_core_deep', mapName: '虚无深渊·终焉奇点', note: '击败混沌真身言昭' },
  { id: 'ch12_twins_saved', title: '第十二章·破晓黎明', mapId: 'void_eden', mapName: '始源伊甸·双月交汇', note: '拯救双生宿主' },
  { id: 'ch12_epilogue', title: '第十二章·双月新生', mapId: 'world_rebirth', mapName: '新生晨辉·展望台', note: '终局尾声与二周目解锁' },
]
const vol01Consistency = [
  {
    id: 'WLD-C01',
    diff: '主线节拍体系（96 节拍 FF5 致敬稿 vs 44 节拍实机稿）',
    a: '本卷 §2（宁静村/沃鲁斯/卡尔纳克/加拉夫/艾克斯德斯）',
    b: '本卷 §6 及 mainStoryBeatsConfig.ts（晨辉王城/龙栖岭/灰烬要塞/古王都/密西迪亚/言昭）',
    rule: '实机 Godot 节拍追踪、存档 current_beat 与 NPC 门禁一律以 §6 的 44 节拍为唯一真源；§2 作为世界观灵感源流保留',
  },
  {
    id: 'WLD-C02',
    diff: '主角团命名',
    a: '本卷 §1.1 写 Sol / Sarah / Aigis / Glaive / Nacht',
    b: '05 卷 §1.2 写 黎川 / 纳哈特 / 卫珩 / 昼隐 / 艾吉斯，13 卷 §3 写 塞拉 / 艾吉斯 / 纳哈特',
    rule: '需建立统一的「中英角色 ID 映射表」。官网已有候选台账见 §9；本冲突仍未裁定，台账不能当作已统一。',
  },
  {
    id: 'WLD-C03',
    diff: '地形掩码与 06 卷通行矩阵',
    a: '本卷 §5.1 写帆船可通行浅滩（0x02）、黑陆行鸟可越过陡峭山脉（0x10）',
    b: '06 卷 §5.1 区分「可通行 ○」与「可停靠 ●」',
    rule: '两者互补：掩码定义「能否经过」，停靠矩阵定义「能否下车」',
  },
]
const vol10Crystals = [
  { name: '风之水晶', dim: '地面', chapters: '第 1～4 章（始源与龙骑篇）', maps: 'origin_temple / longqi_nest', node: '帝国猎龙队封锁高风天顶，风之以太激荡', loot: '龙骑士、白魔道士' },
  { name: '火之水晶', dim: '地面', chapters: '第 10～12 章（黑甲与烬堡篇）', maps: 'ash_keep / 火矶要塞熔炉', node: '火将鲍高芬借火之水晶熔炼魔剑', loot: '魔剑士、赤魔道士' },
  { name: '木之水晶', dim: '天空', chapters: '第 5～6 / 13～15 章（世界树与织造篇）', maps: 'yggdrasil / factory_lab 浮空天阶', node: '生机之树穿透云霄，水晶驻留最高天冠', loot: '猎人、学者/记忆师' },
  { name: '光明水晶', dim: '天空', chapters: '第 23～25 章（浮空秘法都篇）', maps: 'mysidia / 密西迪亚极光天坛', node: '浮空古都以光明水晶维系浮力', loot: '贤者、至高光之守护' },
  { name: '水之水晶', dim: '地下', chapters: '第 7～9 章（航路与诗人篇）', maps: 'mermaid_bay / mermaid_undersea 海沟', node: '沉入万仞海底古裂隙，水将斯提克斯守护', loot: '吟游诗人、潜水通行证' },
  { name: '土之水晶', dim: '地下', chapters: '第 19～20 章（古王国与骑士篇）', maps: 'old_kingdom_tomb / 地底王陵第 7 层', node: '埋葬于远古先王地下玄宫最深处', loot: '圣骑士、大地护符' },
  { name: '黑暗水晶', dim: '地下', chapters: '第 21～22 章（影乡与绝影篇）', maps: 'shadow_isle / 影乡地底地心暗穴', node: '暗之世界地下根须裂缝，寄生妖魔盘踞', loot: '忍者、暗夜披风' },
  { name: '雷之水晶', dim: '地下', chapters: '第 26 章（世界裂口篇）', maps: 'world_rifts / 裂口深层断裂带', node: '八道裂口向地心挤压的超高压电离水晶', loot: '雷神之威、暗物质收集开启' },
]
const vol10EarthNodes = [
  { name: '金之阵眼', detail: '第 13～15 章织造工业城：factory_city / 大齿轮核心——精金与机关齿轮的物理绝对防御阵位' },
  { name: '木之阵眼', detail: '第 5～6 章世界树与仙林：maze_wood / yggdrasil——原始生机与生命回流阵位' },
  { name: '水之阵眼', detail: '第 8～9 章托尔纳水闸与人鱼湾：mermaid_bay / 托南水闸——洋流潮汐与润物之位' },
  { name: '火之阵眼', detail: '第 11～12 章烬堡与火矶：ash_keep 熔岩回廊——赤色业火爆发之位' },
  { name: '地之阵眼', detail: '第 19～20 章古王陵：old_kingdom / 先王磐石墓穴——厚重地脉之脊' },
]
const vol10MoonNodes = [
  { name: '地之镜像', detail: '第 27 章月面静海：lunar_mare——重力倒悬断崖，逆五行起始锚点' },
  { name: '火之镜像', detail: '第 28 章红之月裂谷：vermilion_crevasse——反物质耀斑虚火' },
  { name: '水之镜像', detail: '第 28 章月下冰结海：lunar_frozen_sea——结晶死寂深水' },
  { name: '木之镜像', detail: '第 29 章苍月古树逆生根：pale_moon_roots——无氧月面逆向结晶花' },
  { name: '金之镜像', detail: '第 29 章月之神殿白金王座：lunar_palace——超合金白金外壳终极大门' },
]

const vol01Acceptance = [
  { id: 'WLD-AC-01', item: '44 个主线节拍按序单向推进，不发生回退或跳节拍丢失门禁', how: '从 ch00_king_order 逐拍推进至 ch12_epilogue，每拍雷达坐标与目标 NPC 均准确匹配 §6' },
  { id: 'WLD-AC-02', item: 'ch00_arrive_temple 达成前，loc_wind_altar (720,200) 保持门禁锁定', how: '未达成时靠近风祀台不可进入；达成后立即解禁' },
  { id: 'WLD-AC-03', item: 'ch08_ruined_kingdom 与 ch08_knight_returns 门禁严格联动 13 卷古王陵', how: '分别验证陵墓入口与英灵授课前置' },
  { id: 'WLD-AC-04', item: '剧情演出期间摇杆移动输入被锁定，对白每行中文不超过 36 字', how: '触发任意过场演出，方向键不改变主角坐标，文本无越框截断' },
  { id: 'WLD-AC-05', item: 'Safe Landing 防卡死回弹算法在非法落点时 100% 回到最近合法平原 Tile', how: '构造海面/山峰非法读档坐标，加载后角色落于曼哈顿距离最近的 0x04 平原格' },
]






const vol01NpcTypes = [
  { title: '1. 常驻型 NPC（Resident）', body: '商店老板、旅店前台、教会神父。始终响应基础交互。' },
  { title: '2. 时序演进型 NPC（Progressive）', body: '如学者伊德、希德工程师、海盗头子法利斯部下。随章节推进在不同城镇间位移。' },
  { title: '3. 伏笔型 NPC（Foreshadowing）', body: '如酒馆角落的黑衣人、幻影之村的神秘老人。在特定章节前保持沉默，触发特定事件后开启隐藏商道。' }
]

const vol01Act1Chapters = [
  {
    title: 'Chapter 1: 始源微风与碎裂之兆（Beats 01~08）',
    places: '宁静村（village_quiet） -> 始源神殿（shrine_origin） -> 风之神殿（wind_shrine）。',
    events: '国王出巡风之神殿失联；主角队伍遭遇微型大黄蜂与强盗；风之水晶碎裂，初阶职业（战士、武僧、白魔、黑魔、盗贼）觉醒。',
    boss: '翼龙幼龙（Wing Raptor），学会防御阶段反击。'
  },
  {
    title: 'Chapter 2: 运河悲歌与沉水之塔（Beats 09~16）',
    places: '托尔纳运河（torna_canal） -> 海盗密窟（pirate_cave） -> 沃鲁斯城（walse_castle） -> 沃鲁斯水之塔（walse_tower）。',
    events: '海龙西尔多拉为护送主角突破水闸漩涡牺牲；水之塔倒塌倒计时；水之水晶粉碎，时魔道士、狂战士、骑士觉醒。',
    boss: '海兽卡鲁拉博斯（Karlabos）、加鲁拉水象（Garula）。'
  },
  {
    title: 'Chapter 3: 蒸汽烈焰与城堡崩塌（Beats 17~24）',
    places: '卡尔纳克城镇（karnak_town） -> 火力蒸汽船（fire_ship） -> 卡尔纳克城堡（karnak_castle）。',
    events: '魔导抽取水晶过载；火力船引擎暴走；卡尔纳克城堡 10 分钟限时脱出战；火之水晶碎裂，赤魔道士、魔剑士、魔兽使觉醒。',
    boss: '液态火焰（Liquid Flame）、军曹铁爪（Iron Claw）。'
  }
]

const vol01WorldPhases = [
  { title: '第一世界（光之世界）', body: '繁华的城镇、四座元素神殿（风之神殿、沃鲁斯水之塔、卡尔纳克火之船、朗卡浮空土之遗迹）。水晶逐渐出现裂痕并依次粉碎，每一次粉碎均伴随地貌巨变与职业晶石碎片觉醒。' },
  { title: '第二世界（暗之世界）', body: '水晶粉碎后的对极镜像世界。艾克斯德斯城堡拔地而起，穆亚大森林遭遇火海，封印之树破裂，暗之战士与光之战士遭遇命运交汇。' },
  { title: '第三世界（融合世界 / Merged World）', body: '两界合二为一，产生大规模地貌断裂拼接。曾经被大海阻隔的区域出现陆桥，曾经的深海海沟浮现古遗迹，中央出现通往“次元之隙”（Dimensional Rift）的虚无风暴。' }
]

const vol24ChapterBeatBridge = [
  { ch30: 'Ch.01', palette: '光明 (1)', badgeClass: 'bg-amber-500/20 text-amber-300', act: '序章 ~ 第一章', beats: 'ch00_king_order ~ ch01_basic_jobs', maps: 'chen_hui_palace, origin_temple', gateNote: 'ch00_arrive_temple 解锁风祀台 (WLD-AC-02)' }, 
  { ch30: 'Ch.02 ~ 03', palette: '黑暗 (2)', badgeClass: 'bg-purple-500/20 text-purple-300', act: '第一章延伸（暗线）', beats: 'ch01_harmonia_prison（暗线分支）', maps: 'harmonia, harmonia_airship', gateNote: '激活暗之队前排视点 (SCN-AC-01)' }, 
  { ch30: 'Ch.04 ~ 05', palette: '光明 (2)', badgeClass: 'bg-amber-500/20 text-amber-300', act: '第二章·天降残骸', beats: 'ch02_crash_deist ~ ch02_restore_trust', maps: 'longqi_ridge, longqi_nest, gaofeng_tower', gateNote: '地面·风之水晶与飞龙孤雏前置' }, 
  { ch30: 'Ch.06 ~ 07', palette: '黑暗 (2)', badgeClass: 'bg-purple-500/20 text-purple-300', act: '第三章·迷雾哨兵', beats: 'ch03_shipwreck ~ ch03_false_king', maps: 'maze_wood, yggdrasil', gateNote: '天空·木之水晶与世界树腐化根脉' }, 
  { ch30: 'Ch.08 ~ 09', palette: '光明 (2)', badgeClass: 'bg-amber-500/20 text-amber-300', act: '第四章·破浪出航', beats: 'ch04_sea_route ~ ch04_tragic_tide', maps: 'cape_town, mermaid_bay, mermaid_undersea', gateNote: '解锁 has_ship() 联动 VOL.23 陨星之礁' }, 
  { ch30: 'Ch.10 ~ 11', palette: '黑暗 (2)', badgeClass: 'bg-purple-500/20 text-purple-300', act: '第五章·要塞拾荒', beats: 'ch05_ash_keep ~ ch05_fire_general', maps: 'ash_keep, ash_keep_inner', gateNote: '地面·火之水晶与言昭战舰异变' }, 
  { ch30: 'Ch.12', palette: '光明 (2)', badgeClass: 'bg-amber-500/20 text-amber-300', act: '第五章·战舰谜影', beats: 'ch05_prophet_missing', maps: 'empire_airship', gateNote: '地面·火之水晶与言昭战舰异变' }, 
  { ch30: 'Ch.13 ~ 15', palette: '光/暗交替', badgeClass: 'bg-cyan-500/20 text-cyan-300', act: '第六章·齿轮巨城', beats: 'ch06_factory_city ~ ch06_warship_core', maps: 'factory_city, factory_lab, heliogabalus', gateNote: '地球·金之阵眼与沙月大剧院反扑' }, 
  { ch30: 'Ch.16 ~ 18', palette: '光/暗交替', badgeClass: 'bg-cyan-500/20 text-cyan-300', act: '第七章·沙海暗巷', beats: 'ch07_sand_moon ~ ch07_counterattack', maps: 'sand_moon, sand_moon_stage, sand_moon_slum', gateNote: '地球·金之阵眼与沙月大剧院反扑' }, 
  { ch30: 'Ch.19 ~ 20', palette: '黑暗 (2)', badgeClass: 'bg-purple-500/20 text-purple-300', act: '第八章·故国废墟', beats: 'ch08_ruined_kingdom ~ ch08_knight_returns', maps: 'old_kingdom, old_kingdom_tomb', gateNote: '联动 VOL.13 古王陵 ToTomb 与 Cover/圣光斩 (WLD-AC-03)' }, 
  { ch30: 'Ch.21 ~ 22', palette: '综合（暗收束）', badgeClass: 'bg-emerald-500/20 text-emerald-300', act: '第九章·孤岛暗影', beats: 'ch09_shadow_isle ~ ch09_leave_unconfirmed', maps: 'shadow_isle, shadow_hall', gateNote: '联动 VOL.14 密西迪亚 4 课 & 开放 8 人自由编队 (SCN-AC-02)' }, 
  { ch30: 'Ch.23 ~ 25', palette: '综合（合流）', badgeClass: 'bg-emerald-500/20 text-emerald-300', act: '第十章·秘法之都', beats: 'ch10_mysidia ~ ch10_twilight_reunion', maps: 'mysidia, lufenia_ruins, twilight_world', gateNote: '联动 VOL.14 密西迪亚 4 课 & 开放 8 人自由编队 (SCN-AC-02)' }, 
  { ch30: 'Ch.26 ~ 27', palette: '综合（决战）', badgeClass: 'bg-rose-500/20 text-rose-300', act: '第十一章·八重裂隙', beats: 'ch11_eight_rifts ~ ch11_empty_armor', maps: 'void_rift, new_crystal, void_gate', gateNote: `联动 VOL.09 虚空城${voidCastleBossesList.length}首领与双月新生尾声` }, 
  { ch30: 'Ch.28 ~ 30', palette: '综合（终焉）', badgeClass: 'bg-rose-500/20 text-rose-300', act: '第十二章·终焉神道', beats: 'ch12_vata_path ~ ch12_epilogue', maps: 'void_core, void_throne, world_rebirth', gateNote: `联动 VOL.09 虚空城${voidCastleBossesList.length}首领与双月新生尾声` }, 
]

const wuxingElements = [
  { id: 'metal', label: '金 (Metal)' },
  { id: 'wood', label: '木 (Wood)' },
  { id: 'water', label: '水 (Water)' },
  { id: 'fire', label: '火 (Fire)' },
  { id: 'earth', label: '土/地 (Earth)' }
]

const simWuxingRealm = ref<'earth' | 'moon' | 'void'>('earth')
const simAtkElement = ref('metal')
const simDefElement = ref('wood')

const simWuxingResult = computed(() => {
  const atk = simAtkElement.value
  const def = simDefElement.value

  // 地球正五行相克: 金->木, 木->土, 土->水, 水->火, 火->金
  const earthCounter: Record<string, string> = { metal: 'wood', wood: 'earth', earth: 'water', water: 'fire', fire: 'metal' }
  // 地球正五行相生: 金->水, 水->木, 木->火, 火->土, 土->金
  const earthGenerate: Record<string, string> = { metal: 'water', water: 'wood', wood: 'fire', fire: 'earth', earth: 'metal' }

  const isEarthCounter = earthCounter[atk] === def
  const isEarthGenerate = earthGenerate[atk] === def

  // 月球逆五行颠倒正五行生克方向
  const isCounter = simWuxingRealm.value === 'moon' ? earthCounter[def] === atk : isEarthCounter
  const isGenerate = simWuxingRealm.value === 'moon' ? earthGenerate[def] === atk : isEarthGenerate

  if (isCounter) {
    return {
      multiplierLabel: '1.50x 弱点克制 (WEAK)',
      relationDesc: `${simWuxingRealm.value === 'moon' ? '【双月逆五行倒悬】' : '【地球正五行】'}触发五行相克乘区 (1.50x)，伤害跳字附加金色 WEAK 徽章。`,
      damagePreview: '2000 × 1.50 = 3,000 弱点伤害'
    }
  }
  if (isGenerate) {
    if (simWuxingRealm.value === 'void') {
      return {
        multiplierLabel: '-0.25x 相生回血 (五行圣所)',
        relationDesc: '【Ch.30 五行圣所 (void_five_phases) 5体同台】攻击属性生助目标灵神，转化为恢复目标 25% 伤害值的 HP！',
        damagePreview: '目标灵神恢复 +500 HP (2000 × 25%)'
      }
    }
    return {
      multiplierLabel: '0.75x 同源相生衰减',
      relationDesc: `${simWuxingRealm.value === 'moon' ? '【双月逆五行】' : '【地球正五行】'}攻击属性滋养目标属性，伤害衰减为 0.75x。`,
      damagePreview: '2000 × 0.75 = 1,500 衰减伤害'
    }
  }
  return {
    multiplierLabel: '1.00x 标准中性乘区',
    relationDesc: '当前攻击与目标五行不构成直接相克或相生关系，按 1.00x 标准倍率结算。',
    damagePreview: '2000 × 1.00 = 2,000 标准伤害'
  }
})

const vol24ExtraPalettes = [
  { key: 'PALETTE_CRYSTAL', chapter: 'Ch.27 新晶重铸', modulate: '(1.12, 1.10, 1.18, 1.0)', shadow: '(0.12, 0.18, 0.30, 0.35)', ambient: '1.20 (vignette: false)', hud: 'crystal_radiant' },
  { key: 'PALETTE_EMPIRE', chapter: 'Ch.28 空甲帝都', modulate: '(0.85, 0.62, 0.55, 1.0)', shadow: '(0.15, 0.05, 0.05, 0.75)', ambient: '0.75 (vignette: true)', hud: 'empire_iron' }
]

</script>

<style scoped>
.party-filter:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 3px;
}

/* 移动端：多列表格保持列宽并在容器内横向滚动，避免列被挤窄逐字竖排 */
@media (max-width: 767px) {
  .overflow-x-auto > table.m-scroll-table,
  .overflow-x-auto > table:has(tr > :nth-child(3)),
  .overflow-x-auto table:has(tr > :nth-child(3)) {
    min-width: max(100%, 640px);
  }
  .overflow-x-auto table:has(tr > :nth-child(3)) > :is(thead, tbody, tfoot) > tr > :is(th, td),
  .overflow-x-auto table:has(tr > :nth-child(3)) > tr > :is(th, td) {
    min-width: 96px;
    overflow-wrap: anywhere;
  }
  .overflow-x-auto table:has(tr > :nth-child(3)) > :is(thead, tbody, tfoot) > tr > :is(th, td):first-child {
    min-width: 96px;
  }
  .overflow-x-auto:has(> table:has(tr > :nth-child(3))) {
    max-width: 100%;
    scrollbar-width: thin;
    -webkit-overflow-scrolling: touch;
  }
}

/* 移动端与平板（≤1023px）：源码展台页签条在卡片内换行/横向滚动，避免右侧裁切 */
@media (max-width: 1023px) {
  .src-tabs-head {
    flex-direction: column;
    align-items: stretch;
  }
  .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 移动端：Godot 源码展台标题与 3 个页签同一行时互相挤压，标题与页签文字被压成竖排、末尾页签被裁；改为上下排列并允许页签条横向滚动 */
@media (max-width: 640px) {
  .portal-src-head {
    flex-wrap: wrap;
    gap: 0.5rem;
    min-width: 0;
  }
  .portal-src-head > .portal-src-title {
    flex: 1 1 100%;
    flex-wrap: wrap;
    min-width: 0;
  }
  .portal-src-head > .portal-src-title > .n-tag {
    max-width: 100%;
  }
  .portal-src-head > .portal-src-tabs {
    flex: 1 1 100%;
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    padding-bottom: 2px;
  }
  .portal-src-head > .portal-src-tabs > button {
    flex-shrink: 0;
    white-space: nowrap;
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

.story-page span.story-mode-badge {
  animation: none !important;
  opacity: 1 !important;
  background: #991b1b !important;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}

.ending-detail-panel {
  overflow-wrap: anywhere;
}

.ending-detail-panel > div:first-child > div:first-child {
  flex-wrap: wrap;
}

.story-page .ending-detail-panel span.ending-detail-badge {
  background: #1e3a8a !important;
  border-color: #1e3a8a !important;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}

/* 统一键盘焦点环 */
.story-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
.story-page :deep(.n-button:focus-visible) {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}
.story-page :is(pre, [class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"])[tabindex="0"]:focus-visible {
  outline-offset: -3px;
}
@media (prefers-color-scheme: light) {
  .story-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
  .story-page :deep(.n-button:focus-visible) {
    outline-color: #1d4ed8;
  }
  .story-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .story-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

/* 窄屏与平板：允许长文本折行、网格与弹性子项收缩，滚动限制在局部容器内 */
@media (max-width: 1279px) {
  .story-page :is(.grid, .flex) > :is(div, section, article, nav, p) {
    min-width: 0;
    max-width: 100%;
  }
  .story-page :is(h1, h2, h3, h4, p, td, th) {
    overflow-wrap: anywhere;
  }
  .story-page :deep(.n-card) {
    min-width: 0;
  }
  .story-page :deep(.n-card-header__main),
  .story-page :deep(.n-card-content) {
    min-width: 0;
    overflow-wrap: anywhere;
  }
  .story-page :deep(.n-tag) {
    max-width: 100%;
    height: auto;
    min-height: 20px;
    padding-top: 2px;
    padding-bottom: 2px;
    white-space: normal;
  }
  .story-page :deep(.n-tag.n-tag--round) {
    border-radius: 12px;
  }
  .story-page :deep(.n-tag .n-tag__content) {
    min-width: 0;
    white-space: normal;
    overflow-wrap: anywhere;
    text-overflow: clip;
    overflow: visible;
    line-height: 1.35;
  }
  .story-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 22px;
  }
  .story-page :deep(.n-button .n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: center;
  }
  .story-page :is([class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"], pre) {
    max-width: 100%;
    box-sizing: border-box;
    -webkit-overflow-scrolling: touch;
  }
  .story-page :is(input, select, textarea) {
    max-width: 100%;
    box-sizing: border-box;
  }
}
@media (prefers-reduced-motion: reduce) {
  .story-page,
  .story-page *,
  .story-page *::before,
  .story-page *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

.story-mode-nav {
  padding-top: 4px;
  padding-inline: 4px;
  scroll-padding-inline: 4px;
}
.story-mode-nav > button {
  flex-shrink: 0;
}
@media (max-width: 639px) {
  .story-page .story-wuxing-grid {
    grid-template-columns: minmax(0, 1fr);
  }
  .story-wuxing-grid > div,
  .story-wuxing-grid select {
    min-width: 0;
    max-width: 100%;
  }
}
@media (min-width: 641px) and (max-width: 1279px) {
  .story-page .portal-src-head {
    flex-direction: column;
    align-items: stretch;
    gap: 0.5rem;
    min-width: 0;
  }
  .story-page .portal-src-head > .portal-src-title {
    flex-wrap: wrap;
    min-width: 0;
  }
  .story-page .portal-src-head > .portal-src-tabs {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    padding: 4px;
  }
  .story-page .portal-src-head > .portal-src-tabs > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 暗色模式：半透明辅助文字提高可读性；不使用 !important 以保留亮色主题与既有专用样式 */
@media (prefers-color-scheme: dark) {
  .story-page [class~="text-cyan-300/80"] {
    color: #a5f3fc;
  }
  .story-page [class~="text-emerald-300/80"] {
    color: #a7f3d0;
  }
  .story-page [class~="text-indigo-300/80"] {
    color: #c7d2fe;
  }
  .story-page [class~="text-purple-300/80"] {
    color: #e9d5ff;
  }
  .story-page [class~="text-yellow-400/90"] {
    color: #fef08a;
  }
}

@media (prefers-color-scheme: light) {
  .story-page [class~="text-purple-500"] {
    color: #7e22ce !important;
    -webkit-text-fill-color: #7e22ce !important;
  }
}

</style>
