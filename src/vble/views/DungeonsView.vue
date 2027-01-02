<template>
  <div class="dungeons-view max-w-7xl mx-auto space-y-6 p-3 sm:p-6 text-gray-200">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-purple-950/80 via-slate-900/90 to-blue-950/80 border border-purple-500/30 shadow-[0_0_35px_rgba(168,85,247,0.2)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-purple-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono font-bold text-xs border border-purple-500/30 max-w-full break-words leading-snug">
              VBLE Dungeon Topology, Special State-Machines &amp; Ruin Meteor Reef Studio v2.2.364
            </span>
            <span class="text-xs text-gray-400 leading-snug">全域空间解构、{{ vol02SpecialDungeonRules.length }} 大秘境特例状态机与陨星之礁登礁返海合同</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">🏛️</span>
            <span class="min-w-0">全域地貌拓扑与地宫导览：秘境机制、隐秘通道与多维裂隙坍缩工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            纵览苍穹、地表、深海、地狱冥界与终局虚无；收录全域 {{ dungeons.length }} 处地宫与探索地点。实装全域空间行进拓扑轴、实景走格子动态战争迷雾与多维裂隙重力坍缩逃逸推演沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="info"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToVol02Vol23Studio"
          >
            <template #icon><span>☄️</span></template>
            秘境状态机与陨星礁登船合同
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToSecretChainStudio"
          >
            <template #icon><span>⛓️</span></template>
            地宫密室机关工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToGuardianBreakerStudio"
          >
            <template #icon><span>⚔️</span></template>
            守护领主破限工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToDimensionStudio"
          >
            <template #icon><span>🌀</span></template>
            前往裂隙坍缩工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToSecretPassageStudio"
          >
            <template #icon><span>🗝️</span></template>
            前往秘境机关解密
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToLabyrinthStudio"
          >
            <template #icon><span>🌌</span></template>
            前往迷宫探秘沙盘
          </n-button>
          <router-link custom to="/vble/docs/02_DUNGEON_TOPOLOGY" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="warning" class="shadow-md vble-nav-link">
              <template #icon><span>📖</span></template>
              地貌拓扑白皮书 (VOL.02)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/23_RUIN_METEOR_REEF" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="warning" class="shadow-md vble-nav-link">
              <template #icon><span>🌌</span></template>
              陨星之礁与远古遗迹 (VOL.23)
            </n-button>
          </router-link>
          <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              世界区域风土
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

    <!-- ☄️ VOL.02 核心地宫特例状态机 & VOL.23 陨星之礁 (2428,320) 船态登礁/返海协议与 RMR-T01~T09 验收沙盘 -->
    <div id="vol02-vol23-dungeon-contract-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#141129]/95 via-[#10182d]/95 to-[#0b1020]/95 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.16)] space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-cyan-500/20 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
              VOL.02 §5-§7 &amp; VOL.23 APPENDIX B/C AUTHORIZED CONTRACTS
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>☄️</span> {{ vol02SpecialDungeonRules.length }} 大核心地宫特殊机制状态机 &amp; 陨星之礁 (2428,320) 登礁/返海安全协议沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            严格对齐《VOL.02》卡尔纳克 600s 倒计时、双子塔物理/魔法分流、高托 120s 静置试炼、大海沟熔岩步损及《VOL.23》船态唯一登礁与返海免二次等级门禁合同
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <button :aria-pressed="vol02Vol23Tab === 'vol02'"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol02Vol23Tab === 'vol02'
              ? 'bg-purple-500 text-white border-purple-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol02Vol23Tab = 'vol02'"
          >
            🏛️ VOL.02 {{ vol02SpecialDungeonRules.length }} 大地宫特例状态机与验收
          </button>
          <button :aria-pressed="vol02Vol23Tab === 'vol23'"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol02Vol23Tab === 'vol23'
              ? 'bg-cyan-500 text-slate-950 border-cyan-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol02Vol23Tab = 'vol23'"
          >
            ☄️ VOL.23 陨星之礁登礁/返海与 RMR-T01~T09
          </button>
        </div>
      </div>

      <!-- Tab 1: VOL.02 地宫特殊机制状态机与大海沟步损推演 -->
      <div v-if="vol02Vol23Tab === 'vol02'" class="space-y-4 text-xs">
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          <div
            v-for="rule in vol02SpecialDungeonRules"
            :key="rule.code"
            class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-purple-500/40 transition-all space-y-1.5"
          >
            <div class="flex items-center justify-between gap-2">
              <span class="font-bold text-purple-300">{{ rule.title }}</span>
              <span class="px-2 py-0.5 rounded bg-purple-500/15 text-purple-200 font-mono text-[10px] border border-purple-500/30">
                {{ rule.code }}
              </span>
            </div>
            <p class="text-slate-300 leading-relaxed">{{ rule.mechanic }}</p>
            <div class="text-[11px] font-mono text-amber-300 pt-1 border-t border-slate-800/80">
              ✅ 验收: {{ rule.acceptance }}
            </div>
          </div>
        </div>
      <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol02-doc-title-original>
        <div class="font-bold text-violet-300 text-[11px]">📄 VOL.02 文档标题（原文照录）</div>
          <div class="font-bold text-emerald-300 text-sm">02. 全域地宫拓扑与探险战役白皮书 (Dungeon Topology &amp; Global Locations Master Spec)</div>
      </div>
      <div class="p-3 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol02-topology-tiers>
        <div class="font-bold text-sky-300 text-sm">🗺️ VOL.02 §1 全球核心地下城六大维度（原文展示）</div>
        <div class="text-gray-300" data-vol02-topology-intro-original>本游戏地下城架构纵贯地表、深海、苍穹高空、地狱冥界、宇宙双月与虚无异界六大维度：</div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2">
          <div v-for="t in vol02TopologyTiers" :key="t.name" class="p-2 rounded bg-slate-900/90 border border-slate-800">
            <div class="font-bold text-white">{{ t.name }}</div>
            <div class="text-gray-300 text-[11px]">{{ t.sites }}</div>
          </div>
        </div>
        <div class="font-bold text-sky-200 text-[11px]">§1 空间拓扑图（原文照录）</div>
        <pre tabindex="0" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol02-topology-graph>graph TB
    subgraph 苍穹与宇宙层 (Sky &amp; Space Tier)
        DF["天空要塞 浮游城&lt;br/&gt;(Flying Fortress)"]
        LM["月之地下溪谷 12层&lt;br/&gt;(Lunar Subterrane)"]
        RR["朗卡浮空遗迹&lt;br/&gt;(Ronka Ruins)"]
    end
    subgraph 地表层 (Overworld Tier)
        WS["风之神殿&lt;br/&gt;(Wind Shrine)"]
        WT["沃鲁斯水之塔&lt;br/&gt;(Walse Tower)"]
        KC["卡尔纳克城堡与火力船&lt;br/&gt;(Karnak Castle &amp; Fire Ship)"]
        AL["古代大图书馆 封印回廊&lt;br/&gt;(Ancient Library)"]
        FT["双子分歧之塔&lt;br/&gt;(Fork Tower)"]
        MF["穆亚大森林与长老之树&lt;br/&gt;(Elder Tree &amp; Moore Forest)"]
        EC["艾克斯德斯要塞&lt;br/&gt;(Exdeath's Castle)"]
    end
    subgraph 深海与海沟层 (Abyssal Ocean Tier)
        TC["托尔纳水闸运河&lt;br/&gt;(Torna Canal)"]
        SWT["沉没沃鲁斯塔&lt;br/&gt;(Sunken Walse Tower)"]
        GST["大海沟熔岩地宫&lt;br/&gt;(Great Sea Trench)"]
    end
    subgraph 地狱与冥界层 (Netherworld &amp; Hell Tier)
        JP["翡翠冥河通道&lt;br/&gt;(Jade Passage)"]
        PD["万魔殿 潘地曼尼南&lt;br/&gt;(Pandemonium Keep)"]
        AV["奈落地狱 虚无裂隙&lt;br/&gt;(Abyssal Void Chamber)"]
    end
    subgraph 终局虚无层 (Void &amp; Dimensional Rift)
        DR["次元之隙 复合地宫&lt;br/&gt;(Dimensional Rift)"]
        VC["终焉虚无核心&lt;br/&gt;(Void Core)"]
        OI["鬼子岛 八岐神殿&lt;br/&gt;(Oni Isle Yamata)"]
        ST["封印神殿 EX隐藏地宫&lt;br/&gt;(Sealed Temple EX)"]
    end

    WS --&gt; TC --&gt; WT --&gt; KC --&gt; AL --&gt; RR --&gt; EC --&gt; MF --&gt; FT --&gt; GST --&gt; SWT --&gt; JP --&gt; PD --&gt; AV --&gt; DF --&gt; LM --&gt; DR --&gt; VC</pre>
        <div class="text-[10px] text-gray-300">上方为 §1 拓扑图的 mermaid 源码照录。</div>
        <div class="text-[10px] text-gray-300">按 VOL.02 §1 原文维度归类展示；18 座参数总表 / 32 节点仍按 §8.2 本工坊不展示。不裁定 DNG-C01/C02。</div>
      </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-3" data-vol02-landmarks>
          <div class="font-bold text-cyan-300 text-sm">📜 §2 其余标志性地宫机制原文展示（无 DNG-AC 编号；非验收）</div>
          <div class="text-gray-300 text-xs">下列四卡按 §2.1 / §2.3 / §2.4 / §2.8 原文照录。上方五张仍对照 §5 / §7 验收编号；本区不印「✅ 验收」，也不改写 DNG-C01 / C02 或分叉塔同步窗口。</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div v-for="card in vol02LandmarkMechanics" :key="card.sec" class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1.5 text-xs">
              <div class="flex items-center justify-between gap-2">
                <span class="font-bold text-white">{{ card.title }}</span>
                <span class="font-mono text-[10px] text-cyan-300">{{ card.sec }}</span>
              </div>
              <div v-for="(line, i) in card.lines" :key="card.sec + '-' + i" class="text-gray-300 leading-relaxed">{{ line }}</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-300">按 VOL.02 §2 原文展示；不是地宫运行时。§2.8「诸神之黄昏」地点口径见 §6 DNG-C02，本批不裁定。</div>
          <div class="pt-2 space-y-3" data-vol02-nether>
            <div class="font-bold text-rose-300 text-sm">☠️ §2.9 地狱与冥界·万魔殿与奈落深渊（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-xs">
              <div v-for="n in vol02NetherworldParts" :key="n.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-white">{{ n.title }}</div>
                <div class="text-gray-300 leading-relaxed">{{ n.body }}</div>
              </div>
            </div>
            <div class="text-gray-300 text-xs">超度法则：亡灵系魔物被常规击杀会留下魂火在 3 回合内复活，需使用白魔法【转生 (Life/Arise)】或圣属性神圣攻击超度净化。</div>
          </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-nether-original>
            <div class="font-bold text-rose-300 text-sm">VOL.02 §2.9 地狱与冥界·万魔殿与奈落深渊（原文照录）</div>
            <div class="font-bold text-cyan-100 text-[11px]">2.9 地狱与冥界·万魔殿与奈落深渊 (Netherworld &amp; Pandemonium)</div>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>拓扑规格：对标 FF2 翡翠通道与地狱魔宫潘地曼尼南，以及 FFD 奈落地狱与虚无圣所：
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>翡翠冥河 (Jade Passage)：生者渡河，全境禁止逃跑，忘川暗流与吸魂结界（每回合汲取 MP）。</li>
                <li>万魔魔宫 (Pandemonium)：反重力阶梯与镜面传送阵，潜伏着铁巨人冥界将、红莲魔神别西卜与地狱三头犬。</li>
                <li>奈落深渊 (Abyssal Void)：冥皇·哈迪斯（三形态对决），守护着吸血神兵【血之剑 (Blood Sword)】与 8 阶终极黑魔法【至高核爆 (Flare Tier 8)】。</li>
                <li>超度法则：亡灵系魔物被常规击杀会留下魂火在 3 回合内复活，需使用白魔法【转生 (Life/Arise)】或圣属性神圣攻击超度净化。</li>
              </ul>
              </li>
              <li class="nether-spec-reference">详见专规：NETHERWORLD_AND_PANDEMONIUM_HELL_SPEC.md（game/world 有同步副本）。</li>
            </ul>
            <div class="text-[10px] text-gray-300">按 VOL.02 §2.9 原文照录；上方卡为台上摘录。专规文件名只作文字展示。</div>
          </div>
          <div class="pt-2 space-y-3" data-vol02-traps>
            <div class="font-bold text-amber-300 text-sm">⚙️ §3.1 三大核心机关题型（原文展示）</div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-xs">
              <div v-for="t in vol02TrapTypes" :key="t.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
                <div class="font-bold text-amber-100">{{ t.title }}</div>
                <div class="text-gray-300 leading-relaxed">{{ t.body }}</div>
              </div>
            </div>
          </div>
          <div class="pt-2 space-y-3" data-vol02-trap-matrix>
            <div class="font-bold text-lime-300 text-sm">🛡️ §3.2 陷阱与危害防护矩阵（原文展示）</div>
            <div tabindex="0" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-xs">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700">
                    <th class="py-1.5 pr-2">陷阱类型</th>
                    <th class="py-1.5 pr-2">地貌表现</th>
                    <th class="py-1.5 pr-2">触发效果</th>
                    <th class="py-1.5">免疫对策</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="row in vol02TrapMatrix" :key="row.type" class="border-b border-slate-800/80 align-top">
                    <td class="py-1.5 pr-2 text-white font-medium whitespace-nowrap">{{ row.type }}</td>
                    <td class="py-1.5 pr-2 text-gray-300">{{ row.look }}</td>
                    <td class="py-1.5 pr-2 text-gray-300">{{ row.effect }}</td>
                    <td class="py-1.5 text-gray-300">{{ row.immune }}</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-landmark-originals>
            <div class="font-bold text-cyan-300 text-sm">📜 VOL.02 §2.2 / §2.5 / §2.7 标志性地宫机制（原文展示）</div>
            <div class="font-bold text-cyan-200 text-[11px]">§2.2 卡尔纳克城堡 10 分钟限时脱出战</div>
            <ul class="space-y-1 text-gray-300">
              <li>时序触发：击败火力船引擎 Boss 液态火焰后，火之水晶因魔导过载过热引爆，卡尔纳克城堡启动 10 分钟毁灭倒计时。</li>
              <li>极限制约：
              <ul class="list-disc pl-5 space-y-0.5">
                <li>屏幕右上角常驻显示红色发光倒计时 HUD：09:59:99。</li>
                <li>倒计时在开菜单与战斗过程中继续计时，极度考验玩家的战斗抉择效率与逃跑果断性。</li>
                <li>沿途分布 15 处隐藏宝箱（包含丝带、精灵斗篷、火之杖等神器），每个宝箱均潜伏强力宝箱怪（Gigantoad / Sorcerer）。</li>
                <li>脱离城堡大门时触发关卡终极 Boss“军曹铁爪”（Iron Claw）截杀，必须在倒计时归零前将其击败。</li>
              </ul>
            </li>
            </ul>
            <div class="font-bold text-cyan-200 text-[11px]">§2.5 双子分歧之塔两翼分队战役</div>
            <ul class="space-y-1 text-gray-300">
              <li>分队机制：进入塔前，玩家必须将 8 人阵容分为两支 4 人分队，分别进入黑之塔（左）与白之塔（右）。</li>
              <li>规则绝对制约：
              <ul class="list-disc pl-5 space-y-0.5">
                <li>黑之塔（纯魔法之塔）：严禁使用任何物理攻击指令（若选择“攻击”或物理战技，直接触发全塔反噬警报扣除 9999 HP）；必须全员配备黑魔法师、召唤士、时魔道士等施法职业，Boss 为“全知之神”（Omniscient），施展物理攻击会立刻触发其无敌咏唱并重置战斗。</li>
                <li>白之塔（纯物理之塔）：严禁使用任何魔法指令与 MP 技能；必须全员配备狂战士、骑士、武僧、忍者，Boss 为“加戈亚”（Minotaur），受到魔法会触发反圣光即死惩罚。</li>
              </ul>
            </li>
              <li>同步通关判定：两座塔的 Boss 必须在同一步骤被击败，若黑塔击败而白塔团灭，两座塔均发生虚空湮灭重置。</li>
            </ul>
            <div class="font-bold text-cyan-200 text-[11px]">§2.7 大海沟熔岩迷宫与三种族 Boss 连携</div>
            <ul class="space-y-1 text-gray-300">
              <li>环境危害：迷宫全域覆盖熔岩流，未装备风水师特性“轻步（Light Step）”时，全队走一步扣减 50 点 HP 并附加灼烧异常。</li>
              <li>矮人王国：迷宫深处坐落着古矮人锻造所，可消耗远古矿石重铸矮人重斧。</li>
              <li>三巨头连战：三种族石板守护兽（Phobos, Nereid, Triton），拥有地、水、火三种属性吸收，且死后 3 回合未全灭会相互无限复活，必须使用全体多属性复合魔法同一回合集体清场。</li>
            </ul>
            <div class="text-[10px] text-gray-300">按 VOL.02 §2.2 / §2.5 / §2.7 原文展示；分叉塔同步窗口仍未裁定，本卡只照录原文，不作裁定。</div>
          </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-sunken-gogo>
            <div class="font-bold text-sky-300 text-sm">🌊 §2.6 沉没沃鲁斯塔水下 7 分钟闭气与模仿师试炼 (Sunken Walse Tower)（原文展示）</div>
            <div class="text-gray-300">水下氧气系统：队伍潜水进入水下 300 米的沉没水塔，全员头顶显示氧气量表（420 秒）。</div>
            <div class="text-gray-300">模仿师高托（Gogo）的禅宗试炼：</div>
            <div class="pl-3 text-gray-300">核心机制：绝对不动（Do Nothing）。</div>
            <div class="pl-3 text-gray-300">战斗开始后，高托会声明“你能模仿我的一切吗？”。若玩家攻击、施法、甚至喝药，高托会以双倍圣光、流星群反击灭队。</div>
            <div class="pl-3 text-gray-300">破解方案：全员静置等待 2 分钟不进行任何操作，高托会感叹“真乃高深的模仿之道”，主动退让并赠予最终终极职业——模仿师（Mime）水晶。</div>
            <div class="text-[10px] text-gray-300">按 VOL.02 §2.6 原文展示；上方沉没沃鲁斯塔说明卡的台上措辞差异仍按 §8.1 对照，本卡不改写。</div>
          </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-consistency-acceptance>
            <div class="font-bold text-amber-300 text-sm">⚖️ VOL.02 §6 跨卷一致性说明与 §7 验收标准（原文展示）</div>
            <div class="font-bold text-amber-200 text-[11px]">§6 跨卷一致性说明</div>
            <div tabindex="0" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700">
                    <th class="py-1 pr-2">编号</th>
                    <th class="py-1 pr-2">关联点</th>
                    <th class="py-1 pr-2">说明</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-C01</td>
                    <td class="py-1 pr-2">水晶解锁职业归属与 04 卷存在差异</td>
                    <td class="py-1 pr-2">本卷 §2.1 写沃鲁斯水之塔觉醒「时魔道士、骑士、狂战士」，§2.4 写朗卡遗迹觉醒「游侠、忍者、风水师」；而 04 卷 §7（对齐 jobsConfig.ts）中骑士属风之水晶、猎人(游侠)/忍者/风水士属火之水晶。以 jobsConfig.ts 为准或待策划统一</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-C02</td>
                    <td class="py-1 pr-2">诸神之黄昏守护地点</td>
                    <td class="py-1 pr-2">本卷 §2.8 写月之地下溪谷 B7F 由「暗黑巴哈姆特」守护诸神之黄昏；05 卷 §1.1 写「次元之隙（神龙守护）/ 月之溪谷 B7F」双途径，需明确是唯一掉落还是两处各一把</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="font-bold text-amber-200 text-[11px]">§7 验收标准 (Acceptance Criteria)</div>
            <div tabindex="0" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-amber-200 border-b border-slate-700">
                    <th class="py-1 pr-2">编号</th>
                    <th class="py-1 pr-2">验收项</th>
                    <th class="py-1 pr-2">判定方式</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-01</td>
                    <td class="py-1 pr-2">卡尔纳克倒计时在菜单与战斗中不停止</td>
                    <td class="py-1 pr-2">打开菜单停留 10 秒，HUD 倒计时减少 10 秒</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-02</td>
                    <td class="py-1 pr-2">卡尔纳克倒计时归零立即触发团灭</td>
                    <td class="py-1 pr-2">在地图或铁爪战中令 t = 0，立即进入 Game Over</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-03</td>
                    <td class="py-1 pr-2">双子分歧之塔黑塔禁物理、白塔禁魔法</td>
                    <td class="py-1 pr-2">黑塔选「攻击」扣 9999 HP；白塔选任意魔法触发反圣光</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-04</td>
                    <td class="py-1 pr-2">沉没水塔 420 秒氧气耗尽触发团灭，静置 120 秒通过高托战</td>
                    <td class="py-1 pr-2">高托战全员不操作满 120 秒，战斗直接胜利并获得模仿师水晶</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-05</td>
                    <td class="py-1 pr-2">大海沟熔岩地板每步扣 50 HP，装备「轻步」或「浮空」后扣 0 HP</td>
                    <td class="py-1 pr-2">无被动走 10 步扣 500 HP；有被动走 10 步扣 0 HP</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">DNG-AC-06</td>
                    <td class="py-1 pr-2">奈落地狱亡灵未超度 3 回合后复活</td>
                    <td class="py-1 pr-2">普通击杀亡灵后等待 3 回合，目标以 50% HP 复活；用神圣/转生则直接消灭</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-gray-400 italic">官网页签虽列出 DNG-AC-01～06，对照见 §8：五张卡片是条文展示，若干口径与本节或 §2 / §5 并不相同，不能写成验收已通过。</div>
            <div class="text-[10px] text-gray-300">按 VOL.02 §6 / §7 原文展示；DNG-C01 / DNG-C02 仍待裁定，本表只陈列差异；DNG-AC-01～06 是验收清单，展示不代表已通过。</div>
          </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-section4-notes-original>
            <div class="font-bold text-sky-300 text-sm">📜 VOL.02 §4 / §4.1 站点拓扑数据源对照说明（原文照录）</div>
            <div class="text-gray-400 italic">门户站点 src/vble/config/dungeonProgression.ts 共收录 32 个节点（含 18 座主战地宫与 14 处安全观览 / 研习子区），按四大世界阶段（T1~T4）编排：</div>
            <div class="text-gray-400 italic">站点未收录的 2 座隐藏地宫：§1 拓扑图中的 鬼子岛 八岐神殿 (Oni Isle Yamata) 与 封印神殿 EX (Sealed Temple EX) 尚未写入 dungeonProgression.ts；反之，站点中的 14 处安全观览 / 研习子区（如 longqi-inner 飞龙巢内巢、mermaid-trench 珊瑚海沟、mysidia-* 米西迪亚四区等）无随机遇敌与首领战，不计入 18 座战斗地宫。</div>
            <div class="text-gray-400 italic">官网特殊机制工坊见本卷 §8，不包含本表 18 座参数，也不改写上述 2 座隐藏地宫尚未入库的差异。</div>
            <div class="text-[10px] text-gray-300">按 VOL.02 §4 引言与 §4.1 表后两条说明原文照录；§4.1 的 18 座参数总表按文档说明不在本工坊展示；DNG-C01 / DNG-C02 仍待裁定。</div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2">
          <div class="font-bold text-orange-300 text-sm">🌋 DNG-AC-05 大海沟熔岩地板步损推演（每步 50 HP）</div>
          <div class="flex flex-wrap gap-3">
            <label class="flex items-center gap-2 cursor-pointer"><input id="dungeons-trench-light-step" name="dungeons-trench-light-step" type="checkbox" v-model="trenchLightStep" class="accent-orange-400" @change="trenchReset" /><span>装备「轻步」(Light Step)</span></label>
            <label class="flex items-center gap-2 cursor-pointer"><input id="dungeons-trench-float" name="dungeons-trench-float" type="checkbox" v-model="trenchFloat" class="accent-orange-400" @change="trenchReset" /><span>浮空 (Float)</span></label>
          </div>
          <div class="flex justify-between"><label for="dungeons-trench-start-hp" class="text-gray-400">起始 HP（展示用输入）</label><span class="font-mono text-orange-300">{{ trenchStartHp }}</span></div>
          <input id="dungeons-trench-start-hp" name="dungeons-trench-start-hp" v-model.number="trenchStartHp" type="range" min="100" max="2000" step="50" aria-label="大海沟熔岩地板推演起始 HP" class="w-full accent-orange-400 cursor-pointer" @input="trenchReset" />
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="trenchWalk(1)">走 1 步</button>
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="trenchWalk(10)">走 10 步</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="trenchReset">重置</button>
          </div>
          <div class="font-mono text-gray-200">已走 {{ trenchSteps }} 步 · 每步扣 {{ trenchLightStep || trenchFloat ? 0 : 50 }} HP · 累计扣除 {{ trenchLost }} HP · 当前 HP {{ trenchHp }}</div>
          <div v-if="trenchMsg" class="font-mono text-orange-100">{{ trenchMsg }}</div>
          <div class="text-[10px] text-gray-300">DNG-AC-05：无浮空 / 轻步时每步 50 HP，有被动走 10 步扣 0 HP；无被动走 10 步扣 500 HP。HP 扣到 0 以下时的处理文档未写「最低保留 1 HP」，本台不采用该说法，只显示扣后数值并不低于 0。展示台不是地宫运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2">
          <div class="font-bold text-amber-300 text-sm">⏱️ 卡尔纳克 600 秒倒计时推演（DNG-AC-01 / 02）</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakStart">击败液态火焰</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakPass(10, '移动')">移动 10 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakPass(10, '打开菜单停留')">打开菜单停留 10 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakPass(10, '战斗中')">战斗中经过 10 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakPass(10, '过场对白演出')">过场对白演出 10 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakGate">抵达城门</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="karnakSergeant">击败军曹铁爪</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="karnakReset">重置</button>
          </div>
          <div class="font-mono text-gray-200" data-karnak-state>状态：{{ karnakState }} · 剩余 {{ karnakT }} 秒</div>
          <div v-if="karnakMsg" class="font-mono text-amber-100" data-karnak-msg>{{ karnakMsg }}</div>
          <div class="text-[10px] text-gray-300">§5.1：击败液态火焰后 t = 600 秒；移动、开菜单、战斗中持续递减；仅过场对白演出期间暂停；抵达城门且 t &gt; 0 进入军曹铁爪战，击败后脱出；t ≤ 0 城堡引爆 Game Over。按钮按秒数手动推进，不是真实时钟。展示台不是地宫运行时。</div>
          <div class="font-bold text-amber-200 text-[11px]">§5.1 卡尔纳克 10 分钟限时脱出状态图（原文照录）</div>
          <pre tabindex="0" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol02-karnak-state-graph>stateDiagram-v2
    state "卡尔纳克 10 分钟限时脱出" as Karnak {
        [*] --&gt; TimerRunning: 击败液态火焰 (t = 600.0s)
        TimerRunning --&gt; TimerRunning: 移动 / 开菜单 / 战斗中持续递减
        TimerRunning --&gt; BossGate: 抵达城门 (t &gt; 0)
        BossGate --&gt; Escaped: 击败军曹铁爪 (t &gt; 0)
        TimerRunning --&gt; GameOver: t &lt;= 0 (城堡引爆)
        BossGate --&gt; GameOver: 战斗中 t &lt;= 0
    }</pre>
          <div class="text-[10px] text-gray-300">上方为 §5.1 状态图的 mermaid 源码照录；上方倒计时仍是展示台。</div>
        </div>
          <div class="pt-2 space-y-2 text-xs" data-vol02-special-rules-table>
            <div class="font-bold text-lime-200 text-[11px]">§5.1 特殊地宫机制规则表（原文展示）</div>
            <div tabindex="0" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700">
                    <th class="py-1 pr-2">机制项</th>
                    <th class="py-1 pr-2">规则细节</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">卡尔纳克倒计时暂停条件</td>
                    <td class="py-1 pr-2">仅在过场对白演出（Cutscene）期间暂停；打开主菜单、整理装备、宝箱怪战斗、军曹铁爪战斗期间一律继续跳秒</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">双子分歧之塔违规惩罚</td>
                    <td class="py-1 pr-2">黑之塔执行 Attack 或物理战技 → 立即触发全塔警报扣除施放者 9999 HP（无视护盾）；白之塔执行任何魔法或消耗 MP 指令 → 立即触发反圣光即死</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">双子分歧之塔同步窗口</td>
                    <td class="py-1 pr-2">一侧分队击败首领后，自动切换至另一侧分队；另一侧必须在 3 回合内完成击杀，否则若另一侧逃跑或团灭，两塔同时重置回分队前存档点</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">沉没水塔高托试炼</td>
                    <td class="py-1 pr-2">进入高托战后启动 120 秒静置计时器；任意队员执行攻击、魔法、特技、道具、防御、换排均视为「破戒」，清零静置计时并招致双倍反击</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">亡灵魂火超度（奈落地狱）</td>
                    <td class="py-1 pr-2">亡灵系敌人 HP 归零时进入 Soulfire 倒计时状态（3 回合，不可被普攻选中）；期间对其施放 Life / Arise / Holy 则彻底消灭，否则 3 回合后以 50% HP 复活</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-300">按 VOL.02 §5.1 原文展示；双子分歧之塔同步窗口仍未裁定，本表只照录原文，不作裁定。</div>
          <div class="text-gray-400 italic">官网地宫页对 §5 / §7 的卡片对照见本卷 §8。那是静态说明卡，不是倒计时或步损运行时；卡片上的「✅ 验收」不能写成 DNG-AC-01～06 已通过。DNG-C01 / C02 仍待裁定。</div>
          </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2">
          <div class="font-bold text-sky-300 text-sm">🫧 沉没沃鲁斯塔 420 秒氧气与高托 120 秒静置推演（DNG-AC-04）</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="gogoDive">潜水进入沉没水塔</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="gogoOxygen(60)">氧气经过 60 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="gogoStart">进入高托战</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="gogoIdle(30)">静置 30 秒</button>
            <button v-for="a in gogoBreaks" :key="a" type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="gogoBreak(a)">{{ a }}</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="gogoReset">重置</button>
          </div>
          <div class="font-mono text-gray-200" data-gogo-state>氧气剩余 {{ gogoO2 }} 秒 · 静置 {{ gogoIdleSec }} / 120 秒 · {{ gogoState }}</div>
          <div v-if="gogoMsg" class="font-mono text-sky-100" data-gogo-msg>{{ gogoMsg }}</div>
          <div class="text-[10px] text-gray-300">§2.6 / §5.1 / DNG-AC-04：氧气量表 420 秒，耗尽触发团灭；进入高托战后启动 120 秒静置计时，全员静置满 120 秒战斗直接胜利并获得模仿师水晶；攻击、魔法、特技、道具、防御、换排均视为破戒，清零静置计时并招致双倍反击。反击的具体伤害与氧气在战斗中是否递减文档未给出数值或口径，此处不写。按钮手动推进，不是真实时钟。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-purple-500/30 space-y-2">
          <div class="font-bold text-purple-300 text-sm">👻 奈落地狱亡灵魂火超度推演（DNG-AC-06）</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/30 text-purple-100 cursor-pointer" @click="soul02Kill">普通击杀亡灵（HP 归零）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/30 text-purple-100 cursor-pointer" @click="soul02Wait">等待 1 回合</button>
            <button type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/30 text-purple-100 cursor-pointer" @click="soul02Normal">普攻选中</button>
            <button v-for="sp in soul02Spells" :key="sp" type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/30 text-purple-100 cursor-pointer" @click="soul02Cast(sp)">施放 {{ sp }}</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="soul02Reset">重置</button>
          </div>
          <div class="font-mono text-gray-200" data-soul-state>状态：{{ soul02State }}<span v-if="soul02State === 'Soulfire'"> · 魂火倒计时剩余 {{ soul02Left }} 回合 · 不可被普攻选中</span></div>
          <div v-if="soul02Msg" class="font-mono text-purple-100" data-soul-msg>{{ soul02Msg }}</div>
          <div class="text-[10px] text-gray-300">§5.1 / DNG-AC-06：亡灵系敌人 HP 归零时进入 Soulfire 倒计时状态（3 回合，不可被普攻选中）；期间对其施放 Life / Arise / Holy 则彻底消灭，否则 3 回合后以 50% HP 复活。台上卡片把凤凰尾写成超度手段，§5.1 没有，故不设凤凰尾按钮。展示台不是战斗运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2">
          <div class="font-bold text-fuchsia-300 text-sm">🗼 双子分歧之塔禁令推演（DNG-AC-03）</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('black', '攻击')">黑之塔：攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('black', '物理战技')">黑之塔：物理战技</button>
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('black', '魔法')">黑之塔：魔法</button>
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('white', '魔法')">白之塔：魔法</button>
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('white', '消耗 MP 指令')">白之塔：消耗 MP 指令</button>
            <button type="button" class="px-2 py-0.5 rounded border border-fuchsia-500/50 bg-fuchsia-900/30 text-fuchsia-100 cursor-pointer" @click="fork02Act('white', '攻击')">白之塔：攻击</button>
          </div>
          <div v-if="fork02Msg" class="font-mono text-fuchsia-100" data-fork-msg>{{ fork02Msg }}</div>
          <div class="text-[10px] text-gray-300">§5.1 / DNG-AC-03：黑之塔（魔之塔）执行 Attack 或物理战技，立即触发全塔警报扣除施放者 9999 HP（无视护盾）；白之塔（力之塔）执行任何魔法或消耗 MP 指令，立即触发反圣光即死。另一侧指令是否违规、以及两塔同步窗口（§2.5「同一步骤」、§5.1「3 回合」、台上「10 秒」）文档口径尚未同一，此处不判定。展示台不是战斗运行时。</div>
        </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol02-portal-section8-original>
          <div class="font-bold text-cyan-100 text-[11px]">8. 门户站点对照：特殊地宫机制卡片（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网地宫页工坊（v2.2.364，#vol02-vol23-dungeon-contract-studio）VOL.02 页签对照本卷 §2 / §5 / §7。它是五张静态说明卡，<strong class="text-gray-100">没有</strong> 600 秒倒计时、120 秒静置或熔岩步数滑杆，<strong class="text-gray-100">不是</strong>地宫或战斗运行时。卡片上印着「✅ 验收」并写上 DNG-AC 编号，<strong class="text-gray-100">不能</strong>据此写成验收已通过。DNG-C01 / C02 仍按 §6 待裁定。两座隐藏地宫与 dungeonProgression.ts 的差异仍以 <strong class="text-gray-100">§4</strong> 为准，本工坊未涉及，本批也不重开或裁定。陨星之礁对照见 《23_RUIN_METEOR_REEF.md》附录 D。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/dungeons#vol02-vol23-dungeon-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/DungeonsView.vue（vol02SpecialDungeonRules）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">8.1 已实现（官网展示）与不得误读的口径</div>
          <div tabindex="0" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">卡片（台上编号）</th><th class="py-1 pr-2">与白皮书可对上的部分</th><th class="py-1 pr-2">台上自拟或偏离处（不得写成合同修订）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">卡尔纳克（DNG-AC-01 / 02）</td><td class="py-1 pr-2">10 分钟 / 600 秒；战斗中倒计时不暂停；归零 Game Over</td><td class="py-1 pr-2">触发写成「火之水晶碎裂」，未写清须先击败液态火焰。宝箱写成「12 个上锁箱强制 Sergeant + 3 IronClaw」，§2.2 是 15 处隐藏箱与 Gigantoad / Sorcerer。出口写成 LiquidFlame / IronClaw，§2.2 / §5.1 出口首领只有军曹铁爪。额外写了禁用 Teleport、回滚到水晶房前自动存档，本节与 §7 都没有。现已按 §2 / §2.2 / §5.1 改写该卡：触发写明须先击败液态火焰，宝箱写 15 处隐藏箱与 Gigantoad / Sorcerer，出口首领写军曹铁爪，并去掉本节与 §7 没有的禁用 Teleport 与回滚存档点</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">双子分歧之塔（DNG-AC-03）</td><td class="py-1 pr-2">左/黑为禁物理的魔之塔（Boss Omniscient），右/白为禁魔法的力之塔（Boss Minotaur）；§2.5 确有全知之神受物理会 Reset</td><td class="py-1 pr-2">写成两队各 2 人，§2.5 是 8 人分为两支 4 人队。现已把该卡分队人数改为 §2.5 的 8 人分为两支 4 人队。同步窗口「10 秒 / 同一步骤 / 3 回合」口径仍未裁定，该卡同步句未改。同步窗口写成「10 秒内摘除封印并解锁 Holy / Flare」；§2.5 写「同一步骤」，§5.1 写「3 回合」。这两处白皮书口径本身尚未完全同一，台上 10 秒也不是其中任何一句。本批不裁定</td><td class="py-1 pr-2">现于魂火推演下方加禁令推演：黑之塔「攻击」「物理战技」显示扣除施放者 9999 HP（无视护盾）；白之塔「魔法」「消耗 MP 指令」显示反圣光即死。另一侧指令与同步窗口口径不判定。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">沉没沃鲁斯塔（DNG-AC-04）</td><td class="py-1 pr-2">420 秒氧气；高托（Gogo）静置 120 秒；破戒会遭反击；通过后得模仿师水晶</td><td class="py-1 pr-2">标题写作「沃尔斯塔」。额外允许「3 回合全员不攻击」作为通过条件，§5.1 / §7 只有 120 秒、且防御/换排也算破戒。反击写成「连续 3 发 Meteor」，§2.6 是双倍圣光与流星群。写成「直接解锁 Mime 职业」，验收原文是获得模仿师水晶。现已按 §5.1 / §7 / §2.6 改写该卡：去掉「3 回合全员不攻击」，破戒含防御/换排并清零静置计时，反击写双倍圣光与流星群，通过后写获得模仿师水晶。标题「沃尔斯塔」用字未改。现于 §2 原文展示区末尾按 §2.6 原文加沉没沃鲁斯塔水下氧气与模仿师高托试炼说明卡，说明卡本身的台上措辞不改</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">大海沟（DNG-AC-05）</td><td class="py-1 pr-2">无浮空/轻步时每步 50 HP；Float 或 Light Step 免疫</td><td class="py-1 pr-2">没有 10 步 ×50 的推演算式。现于五张说明卡下方加步损推演：「轻步」「浮空」勾选，「走 1 步」「走 10 步」按每步 50 HP 累计；无被动走 10 步扣 500 HP，有被动扣 0 HP。额外写「最低保留 1 HP 不致死」「全图杂兵均为 Undead」「持有正统石板碎片潜入」，§2.7 / §7 都没有这些作为本验收条款。现已把该卡机制栏改为 §2.7 原文：未装备轻步时全队走一步扣减 50 点 HP 并附加灼烧异常，并去掉上述三处额外写法</td><td class="py-1 pr-2">现于步损推演下方再加卡尔纳克 600 秒倒计时推演（击败液态火焰后 t = 600；移动、打开菜单停留、战斗中各推进 10 秒均递减，过场对白演出期间暂停；抵达城门后进入军曹铁爪战，击败脱出；t ≤ 0 立即 Game Over）与沉没沃鲁斯塔 420 秒氧气 / 高托 120 秒静置推演（氧气耗尽团灭；静置满 120 秒胜利并获得模仿师水晶；攻击、魔法、特技、道具、防御、换排破戒并清零静置计时、招致双倍反击）。两者都是手动按秒推进，不是真实时钟。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">奈落地狱（DNG-AC-06）</td><td class="py-1 pr-2">常规击杀后 3 回合以 50% HP 复活；Holy / Arise 可彻底消灭</td><td class="py-1 pr-2">把 Phoenix Down（凤凰尾）写成超度手段，并省略「魂火期间不可被普攻选中」与 Life。不得把凤凰尾补进合同。现已把该卡验收栏改为 §7 原文：魂火期间不可被普攻选中，期间施放 Life / Arise / Holy 则彻底消灭</td><td class="py-1 pr-2">现于计时推演下方加魂火推演：普通击杀后进入 Soulfire 3 回合倒计时，期间「普攻选中」提示不可选中；「等待 1 回合」推进，满 3 回合以 50% HP 复活；期间施放 Life / Arise / Holy 则彻底消灭。不设凤凰尾按钮。</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.2 未纳入或不得误读</div>
          <div tabindex="0" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">18 座战斗地宫参数总表、32 节点、2 座隐藏地宫未入库</td><td class="py-1 pr-2">§4</td><td class="py-1 pr-2">本工坊不展示；差异不在本批重开。另：§2.1 / §2.3 / §2.4 / §2.8 原先未进五张 DNG-AC 卡。现于五卡下方按 §2 原文加四张标志性地宫说明卡（沃鲁斯塔、古代大图书馆、朗卡浮空遗迹、月之地下溪谷）；并按 §2.9 原文加翡翠冥河 / 万魔魔宫 / 奈落深渊三卡与超度法则，按 §3.1 原文加重力踏板 / 镜面折射 / 时钟齿轮三大机关卡，按 §3.2 原文加隐形落穴 / 熔岩毒沼 / 尖刺翻板 / 传送魔方防护矩阵。不印「✅ 验收」，不入库两座隐藏地宫，也不裁定 DNG-C02。现于地宫工坊按 §1 原文加六大维度归类展示（非 18 座参数总表）；现于六大维度卡内按 §1 原文照录空间拓扑图的 mermaid 源码，并在卡尔纳克倒计时推演下方按 §5.1 原文照录卡尔纳克 10 分钟限时脱出状态图的 mermaid 源码；现于 §2.6 原文卡之后按 §6 / §7 原文加 DNG-C01 / DNG-C02 跨卷一致性说明表与 DNG-AC-01～06 验收标准表，只陈列，不裁定也不代表验收通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DNG-C01 水晶职业归属、DNG-C02 诸神之黄昏地点</td><td class="py-1 pr-2">§6</td><td class="py-1 pr-2">仍待裁定；现于卡尔纳克 §5.1 状态图原文之后按 §5.1 原文加特殊地宫机制规则表，同步窗口只照录，不裁定</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续多元宇宙裂隙工坊</td><td class="py-1 pr-2">#dungeon-labyrinth-studio</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊；现于 §2.6 原文卡之前按 §2.2 / §2.5 / §2.7 原文加卡尔纳克限时脱出、双子分歧之塔与大海沟机制，分叉塔同步窗口只照录，不裁定</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">8.3 门户展示验收对照</div>
          <div tabindex="0" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网地宫工坊 VOL.02 页签，不是引擎，亦不关闭 DNG 清单）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DNG-PORTAL-01</td><td class="py-1 pr-2">五张卡覆盖 Karnak 蒸汽城、分叉塔、沉没沃尔斯塔、大海沟、冥界主题</td><td class="py-1 pr-2">可见标题「Karnak 蒸汽城 10 分钟自毁逃脱」「分叉塔 (Fork Tower) 双队物理/魔法硬隔离」「沉没沃尔斯塔 420s 氧气与 Gogo 无为试炼」「大海沟 (Great Trench) 熔岩地形与正宗封印」「冥界 (Netherworld) 魂火不死再生契约」及对应 DNG-AC 编号；不得因印有「✅ 验收」视为 AC 通过；不以标题用词改写 §2 / §5 / §7 原文合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DNG-PORTAL-02</td><td class="py-1 pr-2">本页签没有可跑的状态机</td><td class="py-1 pr-2">看不到 600 秒/120 秒计时或熔岩步数滑杆；上述偏离口径仍按 §2 / §5 / §7 原文，不以卡片为准</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-300">按 VOL.02 §8～§8.3 原文照录；门户对照说明，展示不代表 DNG-AC 或 DNG-PORTAL 验收已通过。DNG-C01 / C02 与分叉塔同步窗口仍待裁定；§4.1 的 18 座地宫参数总表按文档口径不在此展示。</div>
      </div>
      </div>

      <!-- Tab 2: VOL.23 陨星之礁 (2428,320) 登礁/返海门禁模拟器与 RMR-T01~T09 用例 -->
      <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol23-header-status-original>
          <div class="font-bold text-orange-300 text-sm">VOL.23 文首状态与目标（原文照录）</div>
          <div class="text-gray-300 leading-relaxed">状态：真人已选择候选①，并明确答复“按方案实施（推荐）”，本首版设计已获准实施。批准时尚未生成图片或修改运行代码。</div>
          <div class="font-bold text-cyan-100 text-[11px]">目标与来源</div>
          <div class="text-gray-300 leading-relaxed">新增能实际进入、步行调查、保存恢复并返回海域的坠星礁。真人本次选择包含本区域配套图片；这不解除其它区域、人物、音频或战斗资产的原限制。</div>
          <div class="text-[10px] text-gray-300">按 VOL.23 文首状态句与「目标与来源」首段原文照录。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-cyan-300 text-sm">⛵ 陨星之礁 (2428,320) 载具登礁与返海准入模拟器</span>
            <span
              class="px-2 py-0.5 rounded font-mono text-[11px] font-bold"
              :class="reefBoardingResult.allowed ? 'bg-emerald-500/20 text-emerald-300' : 'bg-rose-500/20 text-rose-300'"
            >
              {{ reefBoardingResult.badge }}
            </span>
          </div>
          <div class="grid grid-cols-2 gap-2">
            <div>
              <label for="dungeons-reef-vehicle" class="text-gray-400 block mb-1">当前靠近载具状态:</label>
              <select
                id="dungeons-reef-vehicle"
                name="dungeons-reef-vehicle"
                v-model="reefVehicleMode"
                class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1.5 text-white font-mono text-xs"
              >
                <option value="ship">航海船态 (has_ship = true)</option>
                <option value="foot">徒步 / 黄色陆行鸟</option>
                <option value="airship">飞空艇 / 黑色陆行鸟</option>
              </select>
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">当前队伍等级:</span>
                <span class="font-mono font-bold text-amber-300">Lv.{{ reefPartyLevel }}</span>
              </div>
              <n-slider id="dungeons-reef-party-level" name="dungeons-reef-party-level" v-control-id v-control-label="'当前队伍等级'" v-model:value="reefPartyLevel" :min="1" :max="60" :step="1" />
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 text-slate-300">
            <div><strong>登礁判定：</strong>{{ reefBoardingResult.enterMsg }}</div>
            <div><strong>返海判定 (RMR-T06)：</strong>{{ reefBoardingResult.returnMsg }}</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2 max-h-[240px] overflow-y-auto">
          <div class="font-bold text-amber-300 text-sm">📋 VOL.23 附录 C：RMR-T01 ~ RMR-T09 标准验收测试集</div>
          <div
            v-for="tc in reefTestCases"
            :key="tc.id"
            class="p-2 rounded bg-slate-900/90 border border-slate-800 flex items-start justify-between gap-2"
          >
            <div>
              <span class="font-mono font-bold text-cyan-300 mr-1.5">{{ tc.id }}</span>
              <span class="font-bold text-white">{{ tc.name }}：</span>
              <span class="text-gray-300">{{ tc.expected }}</span>
            </div>
          </div>
        </div>
         <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs lg:col-span-2" data-vol23-appendix-c-original>
           <div class="font-bold text-lime-300 text-sm">📋 VOL.23 附录 C：测试用例清单（原文展示）</div>
           <div tabindex="0" class="overflow-x-auto">
             <table class="w-full text-left border-collapse text-[11px]">
               <thead>
                 <tr class="text-lime-200 border-b border-slate-700">
                   <th class="py-1 pr-2">编号</th>
                   <th class="py-1 pr-2">场景</th>
                   <th class="py-1 pr-2">步骤</th>
                   <th class="py-1 pr-2">期望</th>
                 </tr>
               </thead>
               <tbody>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T01</td>
                   <td class="py-1 pr-2">正常登礁返海</td>
                   <td class="py-1 pr-2">船态近身 → 登礁 → 走到返回点 → 返海</td>
                   <td class="py-1 pr-2">回到 (2428,320) 船态</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T02</td>
                   <td class="py-1 pr-2">三处调查</td>
                   <td class="py-1 pr-2">依次触发三处调查并取消一次</td>
                   <td class="py-1 pr-2">文本正确，取消无副作用，可再次调查</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T03</td>
                   <td class="py-1 pr-2">碰撞</td>
                   <td class="py-1 pr-2">尝试走入坑体、海水、礁壁</td>
                   <td class="py-1 pr-2">全部被阻挡</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T04</td>
                   <td class="py-1 pr-2">礁内存档冷读</td>
                   <td class="py-1 pr-2">礁内存档 → 退出进程 → 读档</td>
                   <td class="py-1 pr-2">位置保持，可正常返海</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T05</td>
                   <td class="py-1 pr-2">非法坐标冷读</td>
                   <td class="py-1 pr-2">手改存档坐标到坑体内 → 读档</td>
                   <td class="py-1 pr-2">回退到登岸点，不是入口外或坑内</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T06</td>
                   <td class="py-1 pr-2">低等级合法船档</td>
                   <td class="py-1 pr-2">Lv13 以下合法船档登礁 → 返海</td>
                   <td class="py-1 pr-2">返海不被二次等级检查困住</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T07</td>
                   <td class="py-1 pr-2">错误载具</td>
                   <td class="py-1 pr-2">飞空艇 / 黑鸟靠近</td>
                   <td class="py-1 pr-2">无交互</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T08</td>
                   <td class="py-1 pr-2">防自动往返</td>
                   <td class="py-1 pr-2">返海后立即靠近登礁点</td>
                   <td class="py-1 pr-2">需离开触发圈后才可再次登礁</td>
                 </tr>
                 <tr class="border-b border-slate-800/70 align-top text-gray-300">
                   <td class="py-1 pr-2">RMR-T09</td>
                   <td class="py-1 pr-2">无关状态隔离</td>
                   <td class="py-1 pr-2">登礁返海前后对比存档</td>
                   <td class="py-1 pr-2">除位置与地图上下文外无字段变化</td>
                 </tr>
               </tbody>
             </table>
           </div>
           <div class="text-gray-400 italic">官网也列出名为 RMR-T01～T09 的清单，对照见 附录 D：台上标题与期望与本表不是同一套，尤其不得用台上的遇敌/奖励条覆盖正文「无战斗、无奖励」。</div>
           <div class="text-[10px] text-gray-300">按 VOL.23 附录 C 原文展示；上方台上 RMR-T01～T09 列表与本表不是同一套，以本表原文为准；展示不代表用例已通过。</div>
         </div>
         <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol23-appendix-d-intro-original>
           <div class="font-bold text-cyan-100 text-[11px]">附录 D：门户站点对照：登礁／返海模拟器（非引擎运行时）</div>
           <div class="text-gray-400 italic">官网地宫页工坊（v2.2.364，#vol02-vol23-dungeon-contract-studio）VOL.23 页签对照本卷附录 B / C。它是载具下拉、队伍等级滑杆和一份用例列表，<strong class="text-gray-100">不是</strong>登礁切图、礁内步行、调查或存档运行时，也<strong class="text-gray-100">不能</strong>把屏幕上的「允许登礁」写成附录 C 已通过。特殊地宫卡片见 《02_DUNGEON_TOPOLOGY.md》§8。</div>
           <ul class="list-disc pl-4 space-y-1 text-gray-300">
             <li><strong class="text-gray-100">入口</strong>：/vble/dungeons#vol23-reef-contract-studio</li>
             <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/DungeonsView.vue（reefVehicleMode / reefBoardingResult / reefTestCases）</li>
           </ul>
           <div class="font-bold text-cyan-100 text-[11px]">D.1 已实现（官网展示）</div>
           <div tabindex="0" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
             <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
             <tbody>
               <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录 B：仅船态可登礁</td><td class="py-1 pr-2">下拉为「航海船态 / 徒步或黄鸟 / 飞空艇或黑鸟」；仅 ship 显示允许，另外两项拒绝</td><td class="py-1 pr-2">与「徒步/黄鸟、飞空艇/黑鸟无交互」方向一致。拒绝理由写成「深水 Tile」「星陨磁暴」以及「先在海盗洞窟/托尔纳运河解锁船」，正文只要求无交互、不能借此入口绕过原规则。这些路径与场面描写是台上措辞。现于附录 A 原文卡之后按正文原文加目标与来源、采用方式与取舍、玩家流程、视觉交付、返回存档与隔离、改动边界、验收与只读可实现性审阅，并按附录 B 原文照录登礁 / 返海流程图源码与拒绝场景表</td></tr>
               <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">返海不再做第二次入场等级检查</td><td class="py-1 pr-2">船态分支的返海句写「回到 (2428, 320) 并恢复航海船乘骑态 (RMR-T06)」</td><td class="py-1 pr-2">原只是固定文案，没有「先做第二次检查再对比」的演示。现于 RMR-T09 下方加 RMR-T06 对照推演：等级滑杆默认 12，合法船档登礁后点「返海」；Lv13 以下时先写明若再做第二次新地区入场等级检查（原海区入场策略 Lv13–16）会被困在礁内，再写实际返海不再执行第二次检查，回到 (2428,320) 船态。滑杆只是展示输入。地名册坐标是 (2380,320)，(2428,320) 是方案适配的登岸/返回点；台上只写后者。地图 ID 写作 ruin_meteor_reef，正文草案是 loc_ruin_meteor</td></tr>
               <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">不新加登礁等级硬门</td><td class="py-1 pr-2">默认 Lv.38，等级滑杆 1–60 步进 1；Lv &lt; 22 时显示「弹出低等级高危警告但允许进入」，Lv &gt;= 22 时显示「满足推荐等级区间」</td><td class="py-1 pr-2"><strong class="text-gray-100">22 级警告线只存在于推演台</strong>，源码可复现 Lv.22/21/1 判定。正文明确不新加 Lv13 登礁门，新登礁仍走原地区 policy。本模拟器在船态下 Lv.1 也显示允许，并没有复现原海区入场 policy。徒步/飞空艇分支拒绝文案不读取等级；现于 VOL.23 页签末尾按附录 A.1～A.3 原文加区域分区表、三处调查点表与示例文本、调查数据 JSON 草案（坐标均为建议值）</td></tr>
             </tbody>
           </table></div>
           <div class="text-[10px] text-gray-300">按 VOL.23 附录 D 开头与 D.1 原文照录；门户对照说明，不是登礁运行时。</div>
         </div>
         <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol23-d2-original>
           <div class="font-bold text-amber-300 text-sm">VOL.23 附录 D.2 台上 RMR-T01～T09 不得当作附录 C（原文照录）</div>
           <div class="text-gray-300">附录 C 原文是：正常登礁返海、三处调查、碰撞阻挡、礁内冷读、非法坐标回退登岸点、低等级合法船档返海免二次检查、错误载具无交互、离开触发圈后才能再登、无关状态隔离。 现于台上用例列表下方按附录 C 原文加测试用例清单表（编号、场景、步骤、期望），展示不代表用例已通过。</div>
           <div class="text-gray-300">台上同名编号被改写，例如：T02 写成「非船态拦截」（更接近原文 T07），T03 写成「软等级门槛」，T04 写成「三段动态遇敌」，T05 写成「星核遗物一次性拾取并发放奖励」，T07 写成 Teleport 回锚点，T08 写成「礁内全灭回滚」。其中 T04 / T05 / T08 与正文「场内为无战斗探索区、调查无物品奖励」直接冲突，本批不把它们写成合同修订或验收通过。</div>
           <div class="text-gray-300">调查点、碰撞、冷读回退、owner/cycle 拒绝、中途取消、rearm_distance 防自动往返、无关字段隔离，本页签都没有做成交互。现于载具模拟器下方加推演：三处调查按钮显示 A.2 示例文本并可取消；A.1 五个分区按钮显示可行走或被阻挡；T04/T05 冷读；过期 owner/cycle 回调、中途取消、登礁/返海加载失败回滚；返海后按 rearm_distance 80 的距离滑杆决定能否再次登礁。RMR-T09 无关字段隔离仍未演示。现于其下方加 RMR-T09 推演：「船态近身 → 登礁」「礁内调查一次」「走到返回点 → 返海」后「对比登礁前与返海后存档」，并列显示登礁前、当前、返海后的位置与地图上下文，并标明无关游戏状态（原档 / seed 等）未改动；文档未逐项列出无关字段名，不另起字段名。同页后续裂隙工坊不属于本契约工坊。</div>
           <div class="text-[10px] text-gray-300">按 VOL.23 附录 D.2 原文照录；台上改写与正文的冲突照原文记录，本页不据此改写合同。</div>
         </div>
         <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol23-appendix-d3-original>
           <div class="font-bold text-cyan-100 text-[11px]">D.3 门户展示验收对照</div>
           <div tabindex="0" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
             <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网地宫工坊 VOL.23 页签，不是引擎，亦不改写本卷用例）</th></tr></thead>
             <tbody>
               <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">RMR-PORTAL-01</td><td class="py-1 pr-2">船态允许、徒步/飞空艇拒绝、默认Lv.38/滑杆1-60步进1、Lv&lt;22警告&gt;=22推荐</td><td class="py-1 pr-2">三种载具切换后，仅航海船态显示允许登礁；等级滑杆默认38、范围1-60步进1可拖动；Lv&lt;22显示「弹出低等级高危警告但允许进入」、Lv&gt;=22显示「满足推荐等级区间」，源码可复现Lv.22/21/1判定边界；22级警告线只存在于推演台，不是正文合同门槛</td></tr>
               <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">RMR-PORTAL-02</td><td class="py-1 pr-2">用例列表不得覆盖附录 C</td><td class="py-1 pr-2">可见 T01～T09 九条，但须按 D.2 对照原文；不得把遇敌或遗物奖励当成已批准范围</td></tr>
             </tbody>
           </table></div>
           <div class="text-[10px] text-gray-300">按 VOL.23 附录 D.3 原文照录；门户展示验收对照，展示不代表验收已通过。</div>
         </div>

        <!-- VOL.23 附录 A/B/C 调查、碰撞、冷读、回调拒绝、取消、防自动往返推演 -->
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-3 text-xs">
          <div class="font-bold text-cyan-300 text-sm">☄️ VOL.23 附录 A/B/C 礁内调查 · 碰撞 · 冷读 · 回调拒绝 · 取消 · 防自动往返推演</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T02 三处调查（附录 A.2）</div>
              <div class="flex flex-wrap gap-1.5">
                <button v-for="p in reefInspectPoints" :key="p.id" type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="reefInspect(p.id)">{{ p.label }}</button>
              </div>
              <div v-if="reefInspectOpen" class="p-2 rounded bg-slate-950 border border-slate-700 space-y-1">
                <div class="font-mono text-gray-400">{{ reefInspectOpen.id }}</div>
                <div class="text-gray-100">「{{ reefInspectOpen.text }}」</div>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefInspectCancel">取消</button>
              </div>
              <div class="font-mono text-gray-300">{{ reefInspectMsg || '尚未调查' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T03 碰撞（附录 A.1）</div>
              <div class="flex flex-wrap gap-1.5">
                <button v-for="z in reefZones" :key="z.id" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="z.walk ? 'border-emerald-500/50 bg-emerald-900/30 text-emerald-100' : 'border-rose-500/50 bg-rose-900/30 text-rose-100'" @click="reefZoneMsg = '尝试走入 ' + z.name + '（' + z.id + '）：' + (z.walk ? '可行走' : '被阻挡')">{{ z.name }}</button>
              </div>
              <div class="font-mono text-gray-300">{{ reefZoneMsg || '尚未移动' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T04 / T05 礁内冷读</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefColdMsg = '礁内存档 → 退出进程 → 读档：合法礁内保存位置保持，可正常返海（RMR-T04）'">合法礁内位置冷读</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefColdMsg = '手改存档坐标到坑体内 → 读档：非法位置只退到已验证登岸点 landing_spawn (640, 840)，不是入口外或坑内（RMR-T05）'">坐标改到坑体内冷读</button>
              </div>
              <div class="font-mono text-gray-300">{{ reefColdMsg || '尚未冷读' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">附录 B 回调拒绝与中途取消</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefFlowMsg = '过期 owner / cycle 回调：丢弃，不切场景'">过期 owner / cycle 回调</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefFlowMsg = '登礁中途关闭菜单 / 取消：保持原海面船态'">登礁中途取消</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefFlowMsg = '加载失败回滚：保持原海面船态（R3）'">登礁加载失败</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefFlowMsg = '返海加载失败回滚：保留礁内现场（R4）'">返海加载失败</button>
              </div>
              <div class="font-mono text-gray-300">{{ reefFlowMsg || '尚未触发' }}</div>
            </div>
            <div class="md:col-span-2 p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T08 防自动往返（return_to_ship，radius 40，rearm_distance 80）</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="reefReturnSea">在返回点返海</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefTryBoard">返海后立即靠近登礁点</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="reefResetRearm">重置</button>
              </div>
              <div class="flex justify-between"><label for="dungeons-reef-dist" class="text-gray-400">距登礁触发点距离（像素，展示用滑杆）</label><span class="font-mono text-amber-300">{{ reefDist }} px</span></div>
              <input id="dungeons-reef-dist" name="dungeons-reef-dist" v-model.number="reefDist" type="range" min="0" max="160" step="4" aria-label="距登礁触发点距离（像素）" class="w-full accent-cyan-400 cursor-pointer" @input="reefMove" />
              <div class="font-mono" :class="reefArmed ? 'text-emerald-300' : 'text-rose-300'">{{ reefArmed ? '已重新允许触发登礁' : '尚未离开触发圈：不可再次登礁' }}</div>
              <div v-if="reefRearmMsg" class="font-mono text-gray-300">{{ reefRearmMsg }}</div>
              <div class="text-[10px] text-gray-300">A.3：离开返回点 80 像素后才重新允许触发。滑杆范围 0～160 只是展示范围。坐标均为附录建议值。调查不写入奖励、任务或计数字段。RMR-T09 无关字段隔离见下方。展示台不是切图或存档运行时。</div>
            </div>
            <div class="md:col-span-2 p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T09 无关状态隔离（登礁返海前后对比存档）</div>
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="isoBoard">船态近身 → 登礁</button>
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="isoInspect">礁内调查一次</button>
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="isoReturn">走到返回点 → 返海</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="isoCompare">对比登礁前与返海后存档</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="isoReset">重置</button>
              </div>
              <div class="grid grid-cols-1 md:grid-cols-3 gap-2 font-mono">
                <div class="p-2 rounded bg-slate-950 border border-slate-800"><div class="text-gray-400">登礁前存档</div><div class="text-gray-200">位置：(2428,320) 船态</div><div class="text-gray-200">地图上下文：世界船态 ship</div><div class="text-gray-200">无关游戏状态：原档 / seed 等</div></div>
                <div class="p-2 rounded bg-slate-950 border border-slate-800"><div class="text-gray-400">当前</div><div class="text-gray-200">位置：{{ isoPos }}</div><div class="text-gray-200">地图上下文：{{ isoCtx }}</div><div class="text-gray-200">无关游戏状态：原档 / seed 等（未改动）</div></div>
                <div class="p-2 rounded bg-slate-950 border border-slate-800"><div class="text-gray-400">返海后存档</div><div class="text-gray-200">{{ isoReturned ? '位置：(2428,320) 船态' : '尚未返海' }}</div><div class="text-gray-200">{{ isoReturned ? '地图上下文：世界船态 ship' : '' }}</div><div class="text-gray-200">{{ isoReturned ? '无关游戏状态：原档 / seed 等' : '' }}</div></div>
              </div>
              <div v-if="isoMsg" class="font-mono text-gray-200">{{ isoMsg }}</div>
              <div class="text-[10px] text-gray-300">期望：除位置与地图上下文外无字段变化。文档只写「原档 / seed 及无关游戏状态」，未逐项列出字段名，这里不另起字段名。坐标取自附录建议值。展示台不是存档运行时。</div>
            </div>
            <div class="md:col-span-2 p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
              <div class="font-bold text-amber-200">RMR-T06 低等级合法船档返海：不再做第二次入场等级检查</div>
              <div class="flex justify-between"><label for="dungeons-t06-level" class="text-gray-400">合法船档队伍等级（展示用滑杆）</label><span class="font-mono text-amber-300">Lv.{{ t06Level }}</span></div>
              <input id="dungeons-t06-level" name="dungeons-t06-level" v-model.number="t06Level" type="range" min="1" max="30" step="1" aria-label="合法船档队伍等级" class="w-full accent-cyan-400 cursor-pointer" @input="t06Reset" />
              <div class="flex flex-wrap gap-1.5">
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="t06Board">Lv 合法船档登礁</button>
                <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="t06Return">返海</button>
                <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="t06Reset">重置</button>
              </div>
              <div class="font-mono text-gray-200" data-t06-state>位置：{{ t06Pos }}</div>
              <div v-if="t06Msg" class="font-mono text-cyan-100" data-t06-msg>{{ t06Msg }}</div>
              <div class="text-[10px] text-gray-300">RMR-T06：Lv13 以下合法船档登礁后返海，不被二次等级检查困住。原世界海区入场策略为 Lv13–16；返海只恢复已验证停泊上下文，不再执行第二次新地区入场等级检查，并回到 (2428,320) 恢复航海船乘骑态。对照行只说明若再做第二次检查会困在礁内，不是实际执行。文档写明不新加 Lv13 登礁门。展示台不是切图运行时。</div>
            </div>
          </div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol23-appendix-a>
          <div class="font-bold text-orange-300 text-sm">☄️ VOL.23 附录 A 礁内布局与调查点数据草案（原文展示）</div>
          <div class="text-gray-300">本附录只把上文已批准的范围细化为可实施的数据结构。所有坐标均为 1280×960 子地图内的建议值，须在真实生成图与完整碰撞冻结后复核；不新增奖励、战斗、人物、音乐或主线信息。</div>
          <div class="font-bold text-orange-200 text-[11px]">A.1 区域分区（建议值）</div>
          <div tabindex="0" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-orange-200 border-b border-slate-700">
                  <th class="py-1 pr-2">分区 ID</th>
                  <th class="py-1 pr-2">名称</th>
                  <th class="py-1 pr-2">大致矩形 (x, y, w, h)</th>
                  <th class="py-1 pr-2">可行走</th>
                  <th class="py-1 pr-2">说明</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">zone_landing</td>
                  <td class="py-1 pr-2">南侧登岸空地</td>
                  <td class="py-1 pr-2">(520, 780, 240, 140)</td>
                  <td class="py-1 pr-2">✔</td>
                  <td class="py-1 pr-2">入场落点与返回停泊船只交互点所在</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">zone_ring_path</td>
                  <td class="py-1 pr-2">环形岩路</td>
                  <td class="py-1 pr-2">环绕中心，路宽约 96</td>
                  <td class="py-1 pr-2">✔</td>
                  <td class="py-1 pr-2">唯一可行走通道</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">zone_crater</td>
                  <td class="py-1 pr-2">中央坠星坑</td>
                  <td class="py-1 pr-2">圆心 (640, 440)，半径约 180</td>
                  <td class="py-1 pr-2">✘</td>
                  <td class="py-1 pr-2">坑体完整碰撞，不可进入</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">zone_reef_wall</td>
                  <td class="py-1 pr-2">外圈海蚀礁壁</td>
                  <td class="py-1 pr-2">地图外缘</td>
                  <td class="py-1 pr-2">✘</td>
                  <td class="py-1 pr-2">完整碰撞</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">zone_sea</td>
                  <td class="py-1 pr-2">外侧海水</td>
                  <td class="py-1 pr-2">礁壁之外</td>
                  <td class="py-1 pr-2">✘</td>
                  <td class="py-1 pr-2">不可行走</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="font-bold text-orange-200 text-[11px]">A.2 三处调查点</div>
          <div tabindex="0" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-orange-200 border-b border-slate-700">
                  <th class="py-1 pr-2">调查点 ID</th>
                  <th class="py-1 pr-2">位置描述</th>
                  <th class="py-1 pr-2">建议坐标</th>
                  <th class="py-1 pr-2">触发半径</th>
                  <th class="py-1 pr-2">可重复</th>
                  <th class="py-1 pr-2">文本原则</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">inspect_tide_mark</td>
                  <td class="py-1 pr-2">登岸潮痕</td>
                  <td class="py-1 pr-2">(600, 800)</td>
                  <td class="py-1 pr-2">48</td>
                  <td class="py-1 pr-2">✔</td>
                  <td class="py-1 pr-2">只描述潮水留下的痕迹、湿润岩面</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">inspect_crater_rubble</td>
                  <td class="py-1 pr-2">坑缘碎石</td>
                  <td class="py-1 pr-2">(820, 470)</td>
                  <td class="py-1 pr-2">48</td>
                  <td class="py-1 pr-2">✔</td>
                  <td class="py-1 pr-2">只描述碎石形状、颜色、散布</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">inspect_meteor_edge</td>
                  <td class="py-1 pr-2">中央陨石残骸可达观察边缘</td>
                  <td class="py-1 pr-2">(640, 640)</td>
                  <td class="py-1 pr-2">56</td>
                  <td class="py-1 pr-2">✔</td>
                  <td class="py-1 pr-2">只描述从岩路边缘能看到的残骸外观</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-300">调查文本示例（仅可见事实，不涉及来源或历史）：</div>
          <div class="pl-3 text-gray-300">潮痕：「岩面上留着一道道深浅不一的水痕，最高的一道比现在的海面高出许多。」</div>
          <div class="pl-3 text-gray-300">碎石：「坑缘散落着边角锐利的黑色碎石，越靠近坑口越密集。」</div>
          <div class="pl-3 text-gray-300">残骸：「坑底中央躺着一块表面焦黑、布满气孔的巨大岩块。」</div>
          <div class="font-bold text-orange-200 text-[11px]">A.3 调查数据 JSON 草案</div>
          <pre tabindex="0" class="p-2.5 rounded bg-slate-900/90 border border-slate-800 font-mono text-[10px] text-gray-300 overflow-x-auto">{
  "map_id": "loc_ruin_meteor",
  "world_unlock": "ship",
  "world_exit_position": [2428, 320],
  "landing_spawn": [640, 840],
  "inspections": [
    { "id": "inspect_tide_mark", "pos": [600, 800], "radius": 48, "text_key": "ruin_meteor.tide_mark" },
    { "id": "inspect_crater_rubble", "pos": [820, 470], "radius": 48, "text_key": "ruin_meteor.crater_rubble" },
    { "id": "inspect_meteor_edge", "pos": [640, 640], "radius": 56, "text_key": "ruin_meteor.meteor_edge" }
  ],
  "exit_point": { "id": "return_to_ship", "pos": [640, 900], "radius": 40, "rearm_distance": 80 }
}</pre>
          <div class="text-gray-300">调查不写入任何奖励、任务或计数字段；text_key 走现有 i18n 字典。</div>
          <div class="text-gray-300">rearm_distance：离开返回点 80 像素后才重新允许触发，对应正文「离开入口圈后才能再次触发」。</div>
          <div class="text-[10px] text-gray-300">按 VOL.23 附录 A.1～A.3 原文展示；坐标均为建议值，上方推演仍是展示台。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol23-plan-flow>
          <div class="font-bold text-cyan-300 text-sm">☄️ VOL.23 坠星礁探索区域首版方案：目标与来源、采用方式、玩家流程、视觉交付、返回存档与隔离、改动边界、验收、审阅与附录 B（原文展示）</div>
          <div class="font-bold text-cyan-200 text-[11px]">目标与来源</div>
          <div class="text-gray-300">新增能实际进入、步行调查、保存恢复并返回海域的坠星礁。真人本次选择包含本区域配套图片；这不解除其它区域、人物、音频或战斗资产的原限制。</div>
          <div class="text-gray-300">原地名册的 loc_ruin_meteor 为东曜海北 (2380,320) 的坠星礁；它与东曜海南 (2480,1600) 的 loc_meteor_sea“陨石坠海”是不同地点，不合并身份。当前正式地图目录未注册前者。</div>
          <div class="font-bold text-cyan-200 text-[11px]">采用方式与取舍</div>
          <ul class="space-y-1 text-gray-300">
            <li>已选择：独立礁岛子地图、现有船只近身登礁、原路返海。能同时交付新场景与探索交互。</li>
            <li>未选择：只绘制世界海标，不能提供岛内探索。</li>
            <li>未选择：同步建设潜艇、深海氧气、地下层及新首领；这些会扩展本次玩法和数值范围。</li>
          </ul>
          <div class="font-bold text-cyan-200 text-[11px]">玩家流程</div>
          <ul class="space-y-1 text-gray-300">
            <li>沿用当前 has_ship() 船只资格及原航行规则，不再追加章节、等级硬门或收费。现有统一地区入场规则继续适用，不通过给角色补等级绕过。</li>
            <li>世界海标保持地名册 (2380,320)。该点靠近现岸线，不能直接假设船的完整身体可达；建议在其东侧 (2428,320) 设置明确的“坠星礁登岸”交互点和返回船位。此偏移是本方案新增适配，不是原稿坐标；实施须核完整船体净空，若不成立先修订方案，不改大陆岸线或放宽全局通行。</li>
            <li>仅当前真实大陆宿主、真实船态、具备船只资格且身体近身时，新独立交互键/点击才登礁。原普通城镇仍要求下船，不能全局放开 can_enter_scene()。</li>
            <li>在一张 1280×960 独立子地图步行，从南侧登岸空地进入，沿环形岩路绕过中央坠星坑；中央坑体、外侧海水及完整礁壁不可穿行。</li>
            <li>设置三处可反复调查的景物：登岸潮痕、坑缘碎石、中央陨石残骸的可达观察边缘。仅描述眼前可见事实，不编造水晶来源、古代历史或新主线。调查可取消，无收费、物品、战斗或完成任务奖励。</li>
            <li>从南侧“返回停泊船只”明确离开，恢复真实船态与已验证的东侧海面落点；离开入口圈后才能再次触发，避免自动往返。</li>
          </ul>
          <div class="font-bold text-cyan-200 text-[11px]">视觉交付</div>
          <div class="text-gray-300">沿现有俯视地图风格，以人鱼湾海岸、泰昆坑景和大陆水面为参考。海水、基础地砖和原角色复用；新生成两类透明环境图片：海蚀礁壁组合、陨石坑与残骸组合。原始稿、提示词、来源参考及处理元数据保留。运行图按现有最近邻缩放与脚点规则接入；切图尺寸、锚点和完整碰撞须依真实生成图冻结，不用缩碰撞凑路径。</div>
          <div class="text-gray-300">采用分层地砖与道具拼装，保留可行走区，不把一张完整画面充当可玩的地图。光暗两界沿原世界配色与调制，不额外生成两套地图。生成稿先展示，技术导入或私运行不冒称真人视觉批准。</div>
          <div class="font-bold text-cyan-200 text-[11px]">返回、存档与隔离</div>
          <div class="text-gray-300">复用原 PartyMenu、SavePage、LoadSave 与现有场景恢复链；礁内角色以步行显示和碰撞运行，世界船态 ship 仅作为停泊/返回上下文。目录使用 world_unlock: "ship" 及明确 world_exit_position，初定为上述 (2428,320)，不让通用南偏 +88 落点接管返海。不得凭临时 Node 引用或只在内存中的票据实现存档后的返海。优先复用既有 world_travel_mode、世界坐标与 current_story_map_id，只在确证不够时提出最小新状态，不先迁移 schema。</div>
          <div class="text-gray-300">新环境必须提供与完整碰撞一致的 resolve_spawn()：合法礁内保存位置保持，非法位置只退到已验证登岸点，不能把冷读一概重置到入口或放入坑体。共用地图的实际 ready 与保存安全回退均需覆盖，不将存在通用 API 当作本区域恢复已经通过。</div>
          <div class="text-gray-300">登岸与返海接点须绑定真实宿主、owner/cycle、原场景和独立请求，拒绝过期回调；失败回滚应保留原现场，不把船态步行放在海水中。拒绝无船/飞空艇/黑陆行鸟借此入口绕过原规则。正常保存、冷读和菜单返回均须恢复礁内位置及安全返海能力。</div>
          <div class="text-gray-300">实施交界裁定：现世界海区原入场策略为Lv13–16，旧有船低等级档合法登礁后若返海再过一次新入场门，会被困在礁内。管理采实施者推荐，仅本区返海作为恢复已验证停泊上下文，不再执行第二次新地区入场等级检查；新登礁仍过原policy，通用城镇/其它返图/任意坐标规则不变。不补角色等级、不新加Lv13登礁门。实际固定海位完整身体/当前真实礁根、ship资格与owner/cycle/请求有效性仍必须核，加载失败回滚礁内现场。这是防止进得去回不来的局部恢复语义，须有准确低级合法ship私例验证，不代表旧海域矩阵重测。</div>
          <div class="font-bold text-cyan-200 text-[11px]">改动边界</div>
          <div class="text-gray-300">独立地图环境、视觉 JSON、调查数据与登岸适配；中央目录、世界入口、共用地图安装点和地区百科按精确路径串行认领。原海岸、载具速度、既有港口、自然遇敌、主线、悬赏和陨石坠海身份保持。场内为无战斗探索区，不新增宝箱奖励、晶石事件、人物、音乐或自然战斗/Boss 运行。</div>
          <div class="font-bold text-cyan-200 text-[11px]">验收</div>
          <ul class="space-y-1 text-gray-300">
            <li>核新图透明边缘、原风格、显示尺寸与完整碰撞；实际展示整景截图。</li>
            <li>原身体能从登岸点走到三处调查位置并返回，不能踩海水/坑底/穿礁壁，点击路线可达。</li>
            <li>实际船态近身登礁及返海，错误载具拒绝，旧 owner/退树回调无效；原港口/城镇准入不扩大。</li>
            <li>独立私槽保存与新进程实际恢复、菜单取消返回、调查取消和重复进入；数据库实际开闭，原档/seed及无关游戏状态不受影响。</li>
            <li>Godot 串行锁、仓库外私验证、原红与警告保真；仅本人路径本地提交，不 push，不恢复旧 tests/GUT。</li>
          </ul>
          <div class="text-gray-300">实现与验证分阶段，不把合成前置或局部海路私运行称为从新游戏自然开船到达。现有十三聊天的定向监听继续，选定实施后在当前聊天内安排实际工作，不额外创建第十六个聊天。</div>
          <div class="font-bold text-cyan-200 text-[11px]">只读可实现性审阅</div>
          <div class="text-gray-300">独立审阅未发现需要新增产品规则的架构阻断，已补明确返海坐标和礁内落点解析两项。当前岸线在 y=320 附近约为 x=2391，东侧候选点为静态几何建议；没有执行完整船体/海路/引擎或素材视觉验证，不能将审阅作为运行验收。</div>
          <div class="font-bold text-cyan-200 text-[11px]">附录 B 登礁 / 返海流程与拒绝条件</div>
          <pre tabindex="0" data-vol23-appendix-b-flow class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    A["船态靠近 (2428,320)"] --&gt; B{"真实大陆宿主 + 船态 + has_ship() + 完整身体近身?"}
    B -- 否 --&gt; R1["不显示登礁交互"]
    B -- 是 --&gt; C["玩家按交互键"]
    C --&gt; D{"原地区入场 policy 通过?"}
    D -- 否 --&gt; R2["提示并留在船上"]
    D -- 是 --&gt; E["绑定 owner/cycle/请求 ID, 加载礁内地图"]
    E --&gt; F{"加载成功?"}
    F -- 否 --&gt; R3["回滚: 保持原海面船态"]
    F -- 是 --&gt; G["在 landing_spawn 步行"]
    G --&gt; H["到达 return_to_ship 并交互"]
    H --&gt; I["恢复船态到 world_exit_position (不再做第二次入场等级检查)"]
    I --&gt; J{"加载成功?"}
    J -- 否 --&gt; R4["回滚: 保留礁内现场"]
    J -- 是 --&gt; K["回到海面船态"]</pre>
          <div tabindex="0" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-cyan-200 border-b border-slate-700">
                  <th class="py-1 pr-2">拒绝场景</th>
                  <th class="py-1 pr-2">期望结果</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">徒步 / 黄色陆行鸟靠近</td>
                  <td class="py-1 pr-2">无登礁交互</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">飞空艇 / 黑色陆行鸟靠近</td>
                  <td class="py-1 pr-2">无登礁交互，不能借此入口绕过原规则</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">过期 owner / cycle 回调</td>
                  <td class="py-1 pr-2">丢弃，不切场景</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">登礁中途关闭菜单 / 取消</td>
                  <td class="py-1 pr-2">保持原海面船态</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-400 italic">官网登礁/返海模拟器对照见 附录 D。那是载具下拉与等级滑杆上的文案，不是切图或存档运行时；附录 C 用例仍以本卷原文为准。</div>
          <div class="text-[10px] text-gray-300">上方为附录 B 流程图的 mermaid 源码照录。</div>
          <div class="text-[10px] text-gray-300">按 VOL.23 正文与附录 B 原文展示；(2428,320) 等偏移为方案建议值，附录 C 用例与台上 RMR-T01～T09 的差异仍按附录 D.2 对照。</div>
        </div>
      </div>
    </div>

    <!-- 拓扑演进流 -->
    <n-card class="mb-4 bg-slate-900/80 border-slate-800" title="🌐 全域空间行进拓扑轴 (配置化数据驱动)">
      <div class="flex flex-wrap items-center gap-2">
        <template v-for="(node, index) in dungeonProgression" :key="node.id">
          <router-link
            :to="'/vble/dungeons/' + node.id"
            class="inline-flex rounded-full focus-visible:(outline outline-2 outline-cyan-400 outline-offset-2) hover:scale-105 transition-transform"
            :aria-label="`打开地城档案：${node.name}`"
          >
            <n-tag
              :type="node.type"
              :color="node.color ? { color: node.color, textColor: node.textColor } : undefined"
              size="medium"
              round
            >
              {{ node.name }}
            </n-tag>
          </router-link>
          <span v-if="index < dungeonProgression.length - 1" class="text-cyan-400 font-bold">&rarr;</span>
        </template>
      </div>
    </n-card>

    <!-- 过滤器与搜索 -->
    <div class="dungeon-filter-bar flex flex-wrap items-center justify-between gap-3 mb-4">
      <div ref="tierFilters" class="dungeon-tier-filters flex flex-wrap gap-2 min-w-0" role="group" aria-label="地宫层级筛选">
        <button
          v-for="t in tiers"
          :key="t.id"
          type="button"
          :aria-pressed="selectedTier === t.id"
          class="shrink-0 whitespace-nowrap px-3 py-1.5 rounded-lg text-xs md:text-sm font-semibold transition-all duration-200 border cursor-pointer select-none"
          :class="selectedTier === t.id
            ? 'bg-cyan-500 text-slate-950 border-cyan-400 shadow-md shadow-cyan-500/30 font-black'
            : 'bg-slate-800 text-gray-200 border-slate-700 hover:bg-slate-700 hover:text-white'"
          @click="selectedTier = t.id"
        >
          {{ t.name }} ({{ countByTier(t.id) }})
        </button>
      </div>
      <n-input
        ref="searchInput"
        v-model:value="searchQuery"
        placeholder="搜索地宫名称、Boss或机关..."
        size="small"
        clearable
        class="dungeon-search w-full md:w-60 shrink-0"
        :input-props="{ id: 'dungeons-search', name: 'dungeons-search', 'aria-label': '搜索地宫名称、Boss或机关' }"
      >
        <template #prefix>🔍</template>
      </n-input>
    </div>

    <div
      v-if="dungeons.length > 0 && filteredDungeons.length === 0"
      role="status"
      class="mb-5 p-6 text-center rounded-lg border border-slate-700 bg-slate-900/80"
    >
      <p class="text-base font-semibold text-gray-200">当前筛选下没有匹配地宫</p>
      <p class="text-sm text-gray-400 mt-2 break-words">
        当前层级：{{ tiers.find(t => t.id === selectedTier)?.name }}；
        关键词：{{ searchQuery.trim() || '未设置' }}。
        请调整上方层级或关键词后重试，现有选择已保留。
      </p>
      <div class="flex flex-wrap justify-center gap-3 mt-4">
        <n-button size="small" @click="focusTierFilter">返回层级选择</n-button>
        <n-button size="small" @click="searchInput?.focus()">修改关键词</n-button>
        <n-button size="small" type="primary" secondary @click="resetDungeonFilters">重置筛选</n-button>
      </div>
    </div>

    <!-- 地宫卡片列表 -->
    <n-grid cols="1 s:2 m:3" responsive="screen" :x-gap="16" :y-gap="16" class="dungeon-card-grid mb-5">
      <n-grid-item v-for="d in paginatedList" :key="d.id">
        <n-card hoverable class="relative h-full cursor-pointer bg-slate-900/85 border-slate-800/80 transition-all hover:border-cyan-500/50">
          <div class="flex justify-between items-center mb-2">
            <n-tag :type="getTierTagType(d.tier || '')" size="small">{{ d.tier || '地表与秘境' }}</n-tag>
            <span class="text-xs text-gray-400">{{ d.type }}</span>
          </div>
          <h4 class="text-base font-bold text-amber-400 mb-2 break-words">🏰 {{ d.name }}</h4>
          <p class="text-xs text-gray-400 mb-3 line-clamp-2 leading-relaxed">{{ d.desc }}</p>

          <div class="mb-2 p-2 rounded bg-cyan-950/30 border-l-3 border-cyan-400">
            <div class="text-xs text-cyan-400 font-bold">⚙️ 核心机制：</div>
            <div class="text-xs text-gray-200 mt-0.5">{{ d.features }}</div>
          </div>

          <div v-if="d.mechanics" class="mb-3 p-2 rounded bg-amber-950/30 border-l-3 border-amber-500">
            <div class="text-xs text-amber-400 font-bold">⚡ 专属极限制约：</div>
            <div class="text-xs text-gray-200 mt-0.5">{{ d.mechanics }}</div>
          </div>

          <div class="flex flex-wrap justify-between items-center gap-2 pt-2 border-t border-slate-800 relative z-10">
            <span class="text-xs text-rose-400 truncate max-w-[150px]" :title="typeof d.monsters === 'string' ? d.monsters : undefined">👹 {{ d.monsters }}</span>
            <router-link custom :to="'/vble/dungeons/' + d.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click.stop="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="info" round secondary class="shadow-sm vble-nav-link" :aria-label="'打开地宫档案：' + d.name">
                查看独立档案 →
              </n-button>
            </router-link>
          </div>
          <button
            type="button"
            class="dungeon-detail-trigger absolute inset-0 w-full h-full border-0 bg-transparent rounded-inherit cursor-pointer"
            :aria-label="`查看地宫详情：${d.name}`"
            @click="gameStore.openDetail(d)"
          ></button>
        </n-card>
      </n-grid-item>
    </n-grid>

    <!-- 分页导航 -->
    <div v-if="filteredDungeons.length > 0" role="navigation" aria-label="地宫列表分页" class="flex justify-center items-center py-4 mb-6">
      <n-pagination id="dungeons-pagination" name="dungeons-pagination" v-control-id
        v-model:page="currentPage"
        v-model:page-size="pageSize"
        :item-count="total"
        :page-sizes="[6, 9, 12, 18]"
        show-size-picker
        show-quick-jumper
        :simple="isMobile"
        @update:page="handlePageChange"
        @update:page-size="handlePageSizeChange"
      >
        <!-- 原生按钮提供键盘激活，点击冒泡仍交由分页器维护页码与边界。 -->
        <template #prev="{ page }">
          <button type="button" class="dungeons-pagination-control" aria-label="上一页地宫目录" :disabled="page <= 1">‹</button>
        </template>
        <template #label="{ type, node, active }">
          <button
            v-if="type === 'page'"
            type="button"
            class="dungeons-pagination-control"
            :aria-label="`地宫目录第 ${node} 页`"
            :aria-current="active ? 'page' : undefined"
          >{{ node }}</button>
          <component :is="node" v-else />
        </template>
        <template #next="{ page, pageCount }">
          <button type="button" class="dungeons-pagination-control" aria-label="下一页地宫目录" :disabled="page >= pageCount">›</button>
        </template>
        <template #prefix="{ itemCount }">
          <span class="text-xs text-gray-400 hidden sm:inline">当前匹配 {{ itemCount }} 处地宫与探索地点</span>
        </template>
      </n-pagination>
    </div>

    <!-- 🌌 多元宇宙裂隙深渊迷宫与战争迷雾密室推演工坊 (Interactive Multiverse Rift Dungeon Navigator & Fog-of-War Studio) -->
    <n-card id="dungeon-labyrinth-studio" class="mb-6 bg-gradient-to-br from-slate-900/95 via-purple-950/40 to-slate-900/95 border-purple-500/50 shadow-2xl relative overflow-hidden" title="🌌 多元宇宙裂隙深渊迷宫与战争迷雾密室推演工坊 (Dungeon Fog-of-War Studio)">
      <template #header-extra>
        <div class="flex items-center gap-2 flex-wrap">
          <n-button size="tiny" secondary round type="info" @click="exportDungeonSurveyReport">
            <template #icon><span>📜</span></template>
            导出勘探报告
          </n-button>
          <n-tag type="warning" size="small" round strong>Godot 4.6 迷宫拓扑引擎</n-tag>
          <n-tag type="info" size="small" round>动态视野与环境制约</n-tag>
        </div>
      </template>

      <div class="space-y-5">
        <!-- 顶部导言与机制指引 -->
        <div class="p-3.5 rounded-xl bg-purple-950/30 border border-purple-800/40 text-xs text-gray-300 leading-relaxed flex flex-col md:flex-row md:items-center justify-between gap-3">
          <div class="space-y-1">
            <div class="text-purple-300 font-bold flex items-center gap-1.5 text-sm">
              <span>🧭</span> 核心探索法则：动态战争迷雾 (Fog of War) × 环境极限制约沙盘
            </div>
            <p class="text-gray-400 text-[11px]">
              支持在经典终极地宫之间即时跃迁；移动触发视野驱散（曼哈顿半径视野），实时演算落穴、熔岩毒沼、双生禁制与水下氧气损耗。配备盗贼鹰眼洞悉与风水师全息浮空术！
            </p>
          </div>
          <div class="studio-action-row flex items-center gap-2 shrink-0">
            <n-button size="small" type="primary" secondary @click="resetDungeon">
              🔄 重置本层迷宫
            </n-button>
          </div>
        </div>

        <!-- 4大特色地宫预设切换 -->
        <div class="flex flex-wrap items-center gap-2">
          <button :aria-pressed="selectedDungeonPreset.id === d.id"
            v-for="d in dungeonPresets"
            :key="d.id"
            type="button"
            class="px-3.5 py-1.5 rounded-lg text-xs font-bold transition-all border cursor-pointer select-none flex items-center gap-1.5"
            :class="selectedDungeonPreset.id === d.id
              ? 'bg-purple-600 text-white border-purple-400 shadow-lg shadow-purple-600/30 ring-2 ring-purple-400/40'
              : 'bg-slate-900/90 text-gray-300 border-slate-700 hover:bg-slate-800 hover:text-white'"
            @click="switchDungeonPreset(d.id)"
          >
            <span>{{ d.icon }}</span>
            <span>{{ d.name }}</span>
            <n-tag size="tiny" :type="d.tagType" round class="dungeon-preset-tag" :class="{ 'dungeon-preset-tag-active': selectedDungeonPreset.id === d.id }">{{ d.difficulty }}</n-tag>
          </button>
        </div>

        <!-- 迷宫主战盘与右侧状态面板 -->
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
          <!-- 左侧：6x6 动态迷宫地块画布与方向舵 -->
          <div class="lg:col-span-7 flex flex-col items-center p-4 rounded-2xl bg-slate-950/80 border border-purple-900/50 shadow-inner">
            <div class="flex flex-wrap gap-2 items-center justify-between w-full mb-3 text-xs text-gray-400 px-2">
              <span class="text-purple-300 font-bold flex items-center gap-1">
                <span>📍</span> 现处区域：{{ selectedDungeonPreset.name }}
              </span>
              <span class="font-mono text-cyan-400">坐标: ({{ playerPos.r }}, {{ playerPos.c }})</span>
            </div>

            <!-- 6x6 迷宫网格 -->
            <div class="dungeon-map-grid grid grid-cols-6 gap-1.5 p-3 rounded-xl bg-slate-900/90 border border-slate-800 shadow-2xl" role="group" aria-label="迷宫地图">
              <template v-for="(row, r) in dungeonGrid" :key="`r-${r}`">
                <div role="button" :tabindex="Math.abs(playerPos.r - r) + Math.abs(playerPos.c - c) <= 1 ? 0 : -1" :aria-label="getTileTooltip(tile, r, c)" @keydown.enter.self.prevent="tryMoveTo(r, c)" @keydown.space.self.prevent="tryMoveTo(r, c)"
                  v-for="(tile, c) in row"
                  :key="`c-${r}-${c}`"
                  class="keyboard-select-card dungeon-tile w-11 h-11 sm:w-13 sm:h-13 rounded-lg flex flex-col items-center justify-center font-bold text-xs sm:text-sm select-none transition-all duration-200 relative border"
                  :class="getTileClass(tile, r, c)"
                  :title="getTileTooltip(tile, r, c)"
                  @click="tryMoveTo(r, c)"
                >
                  <!-- 战争迷雾状态 -->
                  <template v-if="!tile.revealed && !revealedAll">
                    <span class="text-gray-300 text-lg opacity-80 animate-pulse">🌫️</span>
                  </template>

                  <!-- 玩家在场图标 -->
                  <template v-else-if="playerPos.r === r && playerPos.c === c">
                    <span class="text-xl sm:text-2xl drop-shadow-[0_0_10px_rgba(34,211,238,0.9)] animate-bounce">
                      {{ playerIcon }}
                    </span>
                    <span v-if="floatDuration > 0" class="absolute -top-1 -right-1 text-[9px] bg-cyan-500 text-slate-950 px-1 rounded-full font-black">
                      羽
                    </span>
                  </template>

                  <!-- 揭示后的真实地块 -->
                  <template v-else>
                    <span class="text-base sm:text-lg">{{ getTileSymbol(tile) }}</span>
                    <span v-if="tile.type === 'portal'" class="absolute bottom-0 text-[8px] text-amber-300 font-mono scale-90">出口</span>
                    <span v-else-if="tile.type === 'switch' && tile.triggered" class="absolute bottom-0 text-[8px] text-emerald-400 font-mono scale-90">解禁</span>
                  </template>
                </div>
              </template>
            </div>

            <!-- 虚拟方向按键控制十字舵与特技栏 -->
            <div class="w-full mt-4 flex flex-col sm:flex-row items-center justify-between gap-4 pt-3 border-t border-slate-800">
              <!-- 特技快捷动作 -->
              <div class="flex flex-wrap items-center gap-2">
                <n-button
                  size="small"
                  type="info"
                  secondary
                  :disabled="scoutActive"
                  @click="castThiefScout"
                >
                  <template #icon><span>👁️</span></template>
                  盗贼破妄鹰眼 (全显宝箱)
                </n-button>
                <n-button
                  size="small"
                  type="success"
                  secondary
                  :disabled="floatDuration > 0"
                  @click="castFloatWalk"
                >
                  <template #icon><span>🪶</span></template>
                  风水师全息浮空 (剩 {{ floatDuration }} 步)
                </n-button>
              </div>

              <!-- 方向移动舵 -->
              <div class="grid grid-cols-3 gap-1.5 w-32 shrink-0">
                <div></div>
                <button
                  type="button"
                  class="h-9 rounded bg-slate-800 hover:bg-purple-600 text-white font-bold border border-slate-700 active:scale-95 transition-all cursor-pointer flex items-center justify-center text-sm"
                  aria-label="向上移动"
                  @click="movePlayer(-1, 0)"
                >
                  ▲
                </button>
                <div></div>
                <button
                  type="button"
                  class="h-9 rounded bg-slate-800 hover:bg-purple-600 text-white font-bold border border-slate-700 active:scale-95 transition-all cursor-pointer flex items-center justify-center text-sm"
                  aria-label="向左移动"
                  @click="movePlayer(0, -1)"
                >
                  ◀
                </button>
                <button
                  type="button"
                  class="h-9 rounded bg-slate-800 hover:bg-purple-600 text-white font-bold border border-slate-700 active:scale-95 transition-all cursor-pointer flex items-center justify-center text-sm"
                  aria-label="向下移动"
                  @click="movePlayer(1, 0)"
                >
                  ▼
                </button>
                <button
                  type="button"
                  class="h-9 rounded bg-slate-800 hover:bg-purple-600 text-white font-bold border border-slate-700 active:scale-95 transition-all cursor-pointer flex items-center justify-center text-sm"
                  aria-label="向右移动"
                  @click="movePlayer(0, 1)"
                >
                  ▶
                </button>
              </div>
            </div>
            <div class="text-[11px] text-gray-300 mt-2 text-center">
              💡 提示：支持点击邻近揭示地块或点击方向舵箭头步进探索；键盘方向键亦可操作！
            </div>
          </div>

          <!-- 右侧：实机探险状态仪、环境参数与事件日志 -->
          <div class="lg:col-span-5 flex flex-col space-y-4">
            <!-- 队伍探险状态仪表盘 -->
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
              <div class="text-xs font-bold text-gray-200 flex items-center justify-between">
                <span class="flex items-center gap-1.5 text-cyan-400">
                  <span>🛡️</span> 队伍探索生理与资源状态
                </span>
                <span class="text-xs font-mono text-gray-400">已探索: {{ explorationRate }}%</span>
              </div>

              <!-- 生命值 HP 条 -->
              <div class="space-y-1">
                <div class="flex justify-between text-xs">
                  <span class="text-gray-400">队伍综合生命值 (HP)</span>
                  <span class="font-mono font-bold" :class="playerHp > 2000 ? 'text-emerald-400' : 'text-rose-400'">
                    {{ playerHp }} / 9999
                  </span>
                </div>
                <div class="w-full bg-slate-800 h-2.5 rounded-full overflow-hidden">
                  <div
                    class="h-full transition-all duration-300"
                    :class="playerHp > 4000 ? 'bg-gradient-to-r from-emerald-500 to-cyan-400' : 'bg-gradient-to-r from-rose-500 to-amber-500'"
                    :style="{ width: `${Math.max(5, (playerHp / 9999) * 100)}%` }"
                  ></div>
                </div>
              </div>

              <!-- 核心环境参数指示器 (根据地宫动态变化) -->
              <div class="grid grid-cols-2 gap-2 text-xs pt-1">
                <div class="p-2.5 rounded-lg bg-slate-900 border border-slate-800">
                  <div class="text-gray-400 text-[10px]">{{ selectedDungeonPreset.envParam.name }}</div>
                  <div class="font-mono font-bold text-base text-amber-300 mt-0.5">
                    {{ selectedDungeonPreset.envParam.value }} {{ selectedDungeonPreset.envParam.unit || '' }}
                  </div>
                </div>
                <div class="p-2.5 rounded-lg bg-slate-900 border border-slate-800">
                  <div class="text-gray-400 text-[10px]">宝箱搜刮率</div>
                  <div class="font-mono font-bold text-base text-cyan-300 mt-0.5">
                    {{ collectedChests }} / {{ totalChests }} 个
                  </div>
                </div>
              </div>

              <!-- 状态词条标签 -->
              <div class="flex flex-wrap items-center gap-1.5 pt-1">
                <n-tag size="tiny" :type="floatDuration > 0 ? 'success' : 'default'">
                  {{ floatDuration > 0 ? `🪶 浮空状态 (${floatDuration}步)` : '🦶 脚踏实地' }}
                </n-tag>
                <n-tag size="tiny" :type="portalUnlocked ? 'primary' : 'warning'">
                  {{ portalUnlocked ? '🌀 传送门禁已解锁' : '🔒 终焉门禁锁死' }}
                </n-tag>
                <n-tag size="tiny" type="info">
                  👣 移动步数: {{ stepCount }} 步
                </n-tag>
              </div>
            </div>

            <!-- 地宫特殊机制战术速查 -->
            <div class="p-3.5 rounded-xl bg-purple-950/20 border border-purple-900/40 text-xs space-y-1.5">
              <div class="font-bold text-purple-300 flex items-center gap-1">
                <span>⚡</span> {{ selectedDungeonPreset.name }} · 核心极限制约
              </div>
              <p class="text-gray-400 text-[11px] leading-relaxed">
                {{ selectedDungeonPreset.mechanicDetail }}
              </p>
            </div>

            <!-- 即时探险事件与行动记录流 -->
            <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 flex-1 flex flex-col">
              <div class="text-xs font-bold text-gray-300 mb-2 flex items-center justify-between">
                <span class="flex items-center gap-1 text-amber-400">
                  <span>📜</span> 探险战术动态日志
                </span>
                <button
                  type="button"
                  class="text-[10px] text-gray-300 hover:text-gray-300 cursor-pointer"
                  @click="dungeonLogs = []"
                >
                  清空日志
                </button>
              </div>
              <div class="h-44 overflow-y-auto space-y-1.5 text-[11px] font-mono pr-1 custom-scrollbar">
                <div
                  v-for="(log, idx) in dungeonLogs"
                  :key="idx"
                  class="p-1.5 rounded leading-relaxed border-l-2"
                  :class="getLogClass(log.type)"
                >
                  <span class="text-gray-300 text-[10px]">[{{ log.time }}]</span>
                  <span class="ml-1 text-gray-200">{{ log.text }}</span>
                </div>
                <div v-if="dungeonLogs.length === 0" class="text-gray-300 text-center py-8">
                  探险队就绪，请在迷宫中迈出探索的第一步...
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 引擎底层工程实现说明与 Godot 4.6 源码架构对齐 -->
        <div class="p-4 rounded-xl bg-slate-950/90 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between flex-wrap gap-2 border-b border-slate-800 pb-2">
            <div role="tablist" aria-label="地宫生成与机关脚本切换" class="src-tabs-strip flex items-center gap-2">
              <button role="tab" :aria-selected="activeDungeonGdTab === 'generator'"
                type="button"
                class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all"
                :class="activeDungeonGdTab === 'generator'
                  ? 'bg-purple-500/20 text-purple-300 border border-purple-500/40 shadow-sm'
                  : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
                @click="activeDungeonGdTab = 'generator'"
              >
                dungeon_maze_generator.gd
              </button>
              <button role="tab" :aria-selected="activeDungeonGdTab === 'resolver'"
                type="button"
                class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all"
                :class="activeDungeonGdTab === 'resolver'
                  ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm'
                  : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
                @click="activeDungeonGdTab = 'resolver'"
              >
                procedural_labyrinth_resolver.gd
              </button>
              <button role="tab" :aria-selected="activeDungeonGdTab === 'puzzle'"
                type="button"
                class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all"
                :class="activeDungeonGdTab === 'puzzle'
                  ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40 shadow-sm'
                  : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
                @click="activeDungeonGdTab = 'puzzle'"
              >
                dungeon_secret_puzzle_mechanisms.gd
              </button>
            </div>
            <div class="src-copy-row flex flex-wrap items-center gap-2">
              <n-tag size="tiny" type="success">支持 TileMapLayer 烘焙、A* 路径与暗道解密</n-tag>
              <n-button class="dungeon-copy-gd" size="tiny" secondary round type="info" @click="copyDungeonGdCode">
                <template #icon><span>📋</span></template>
                复制代码
              </n-button>
            </div>
          </div>
          <p class="text-xs text-gray-400 leading-relaxed">
            游戏实机地宫完全遵循 <code>DungeonMazeGenerator</code> 与 <code>DungeonSecretPuzzleMechanisms</code> 声明式网格驱动。采用双层 TileMapLayer 分离地形与动态战争迷雾遮罩，通过曼哈顿距离 <code>_update_fog_of_war()</code> 实时更新着色器 Alpha 渐变，并在切图转场期间依托 <code>GameStateSave</code> 进行完整迷雾位图压缩持久化。
          </p>
          <div tabindex="0" class="p-3 rounded-lg bg-slate-900 border border-slate-800 font-mono text-[11px] text-emerald-300 overflow-x-auto max-h-56 custom-scrollbar">
            <pre tabindex="0"><code v-if="activeDungeonGdTab === 'generator'">{{ gdDungeonGeneratorCode }}</code><code v-else-if="activeDungeonGdTab === 'resolver'">{{ gdDungeonResolverCode }}</code><code v-else>{{ gdDungeonPuzzleCode }}</code></pre>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 北窟三层地下路线与原场景景物调查专题指南 -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-sky-950/40 to-slate-900/95 border-sky-800/60 shadow-xl" title="🏔️ 北溟南岸·北窟三层地下秘境路线大典与景物调查指南">
      <template #header-extra>
        <n-tag type="info" size="small" round strong>主线解禁：ch02_restore_trust (重拾信任)</n-tag>
      </template>
      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          北窟位于极北之境【北溟南岸】（世界坐标：入口 <code>(1200, 180)</code>，安全返场 <code>(1200, 268)</code>）。内部共分三层地下构造，全面搭载 <code>NorthCaveRoute</code> 双向门禁与 <code>NorthCaveSites</code> 原场景纯读景物调查体系。
        </p>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- 1F 北窟风口 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-sky-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-sky-400">一层 · 北窟风口</span>
              <n-tag size="tiny" type="info">north_cave</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <span class="text-gray-300 font-bold">出生基准：</span><code>(640, 800)</code>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-cyan-300">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400">
                <li>南口 <code>(640, 880)</code> &rarr; 大地图北溟南岸 <code>(1200, 268)</code></li>
                <li>东北通道 <code>(1080, 360)</code> &rarr; 北窟回廊 <code>(272, 520)</code></li>
              </ul>
            </div>
            <div class="p-2 rounded bg-sky-950/50 border border-sky-900/40 text-[11px] space-y-0.5">
              <span class="text-amber-300 font-bold">📜 原场景景物：</span>
              <div class="text-gray-300 font-medium">冰裂风口石刻 (ice_wind_crevice)</div>
              <p class="text-gray-400 text-[10px]">记录极北永冻土层风貌与古拉米亚氏族迁徙旧迹，需有效剧情场景上下文。</p>
            </div>
          </div>

          <!-- 2F 北窟回廊 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-indigo-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-indigo-400">二层 · 北窟回廊</span>
              <n-tag size="tiny" type="info">north_cave_2</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <span class="text-gray-300 font-bold">出生基准：</span><code>(272, 520)</code>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-cyan-300">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400">
                <li>西口 <code>(200, 520)</code> &rarr; 北窟风口 <code>(1008, 360)</code></li>
                <li>东北通道 <code>(1080, 280)</code> &rarr; 北窟晶腔 <code>(640, 800)</code></li>
              </ul>
            </div>
            <div class="p-2 rounded bg-indigo-950/50 border border-indigo-900/40 text-[11px] space-y-0.5">
              <span class="text-amber-300 font-bold">📜 原场景景物：</span>
              <div class="text-gray-300 font-medium">回廊断壁铭文 (corridor_fragment_stone)</div>
              <p class="text-gray-400 text-[10px]">雕刻古老封印真言与极寒黑石矿脉分布图，只读审查队伍与周目，不污染持久化。</p>
            </div>
          </div>

          <!-- 3F 北窟晶腔 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-teal-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-teal-400">三层 · 北窟晶腔</span>
              <n-tag size="tiny" type="info">north_cave_3</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <span class="text-gray-300 font-bold">出生基准：</span><code>(640, 800)</code>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-cyan-300">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400">
                <li>南口 <code>(640, 880)</code> &rarr; 北窟回廊 <code>(1008, 280)</code></li>
                <li>深层祭坛 &rarr; 极寒晶核守护阵列 (深层封印空间)</li>
              </ul>
            </div>
            <div class="p-2 rounded bg-teal-950/50 border border-teal-900/40 text-[11px] space-y-0.5">
              <span class="text-amber-300 font-bold">📜 原场景景物：</span>
              <div class="text-gray-300 font-medium">极地晶腔核心 (polar_crystal_core)</div>
              <p class="text-gray-400 text-[10px]">散发淡蓝微光的万年玄冰以太晶柱，与极光脉动共鸣，揭示极地龙裔古老盟约。</p>
            </div>
          </div>
        </div>

        <!-- 关键底线与拓扑避让原则 -->
        <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 text-xs text-gray-300 space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-cyan-300 font-bold">🛡️ 北窟路线底层工程与安全规范：</span>
            <div class="flex items-center gap-2">
              <n-tag size="tiny" type="warning" round>推荐等级：Lv.45~60</n-tag>
              <n-tag size="tiny" type="success" round>正式支持现场存档</n-tag>
            </div>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2 text-[11px] text-gray-400 mt-1">
            <div>
              <strong class="text-gray-200">• 正式目录收录：</strong>已并入 <code>StoryMapCatalog</code> 24 处正式可选地宫全矩阵，受 <code>optional_route_is_open</code> 统一门禁管辖。
            </div>
            <div>
              <strong class="text-gray-200">• 现场安全存档：</strong><code>GameStateSave</code> 全面开放三层在场进度保存与脚点断点恢复 (<code>_uses_saved_cave_position</code>)，切图加载锁守卫。
            </div>
            <div>
              <strong class="text-gray-200">• 转场事务守卫：</strong>搭载 <code>NorthCaveVisit</code> 会话控制器，碰撞指纹校验与防重放令牌，切图失败安全回滚四项状态。
            </div>
            <div>
              <strong class="text-gray-200">• 相邻门禁校验：</strong>严禁跨层直跳，仅允许一层↔二层、二层↔三层单步受控跃迁；非法跳转强制熔断。
            </div>
            <div>
              <strong class="text-gray-200">• 门禁几何避让：</strong>大地图返场落脚点严格避让旧北脊关 (<code>loc_north_pass</code>) 32px 自动门重叠触发区，杜绝瞬移循环。
            </div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 风祀台古代遗迹实装规范指南 (对齐 Godot 4.3 2026-10-27 wind_altar_route.gd 实机实装) -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-teal-950/40 to-slate-900/95 border-teal-800/60 shadow-xl" title="🌀 始源风穴·风祀台古代神殿秘境路线与环境声学大典">
      <template #header-extra>
        <n-tag type="success" size="small" round strong>序章解禁：ch00_arrive_temple (初抵神殿)</n-tag>
      </template>
      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          风祀台座落于始源神殿东侧山峦隘口（世界坐标：入口 <code>loc_wind_altar (720, 200)</code>，安全返场坐标 <code>(800, 180)</code>，精准避开山体与旧门碰撞）。内部为古风灵汇聚的单室神殿空间 (<code>wind_altar_in</code>)，作为序章探索与安全休憩的圣地。
        </p>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- 拓扑与门禁 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-teal-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-teal-300">🏛️ 空间拓扑与门禁</span>
              <n-tag size="tiny" type="success">wind_altar_in</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <span class="text-gray-300 font-bold">室内出生点：</span><code>(640, 780)</code>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-teal-400">🚪 门禁规则：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400">
                <li>南口 <code>(640, 880)</code> &rarr; 大地图东侧山麓 <code>(800, 180)</code></li>
                <li>准入等级门禁：Lv.3 ~ 5 (与 origin_temple 同步)</li>
                <li>在场进度守卫：关闭剧情门后在场仍允许南口安全撤离</li>
              </ul>
            </div>
          </div>

          <!-- 景物调查与声音环境 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-cyan-300">📜 晶石台景物与声学</span>
              <n-tag size="tiny" type="info">WindStaticCrystal</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <span class="text-gray-300 font-bold">晶石台坐标：</span><code>(640, 512)</code>
            </div>
            <div class="p-2 rounded bg-teal-950/50 border border-teal-900/40 text-[11px] space-y-1">
              <div class="text-amber-300 font-bold">风之呢喃实机台词：</div>
              <p class="text-gray-300 italic text-[10px]">
                “风声从石柱间穿过，在晶石台旁回荡。<br>南口可返回大陆。”
              </p>
              <div class="text-[10px] text-gray-400 pt-0.5 border-t border-teal-900/50">
                🎵 触发音频：<code>draft1.ogg</code> (局部 SFX -20dB，单次播放 2s 自动销毁)
              </div>
            </div>
          </div>

          <!-- 安全性与无战斗保障 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-emerald-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-emerald-300">🛡️ 纯净安全探索区</span>
              <n-tag size="tiny" type="success">Safe Exploration</n-tag>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1 leading-relaxed">
              <div><strong class="text-emerald-400">✨ 核心设计原则：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400 text-[10px]">
                <li>零遇敌、零陷阱、无战斗惩罚</li>
                <li>无职业限制、无强制主线推进</li>
                <li>支持现场随时安全存读档与冷读恢复</li>
                <li>对白取消/换场景立即卸载音频流引用</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 北溟之巅·北之洞窟三层秘境探索路线与安全科考大典 (对齐 Godot 4.3 2026-10-27 north_cave_route.gd / sites.gd / visit.gd 实机规范) -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-sky-950/40 to-slate-900/95 border-sky-800/60 shadow-xl" title="🏔️ 北溟之巅·北窟三层秘境探索路线与安全科考大典 (North Cave 1~3F)">
      <template #header-extra>
        <n-tag type="info" size="small" round strong>节拍门禁：ch02_restore_trust (龙骑士信赖修复)</n-tag>
      </template>
      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          北之洞窟群座落于大陆极北北溟南岸山麓隘口（大地图入口坐标 <code>WORLD_ENTRY (1200, 180)</code>，安全返场坐标 <code>WORLD_RETURN (1232, 268)</code>，南侧返场特别东移 32 像素以精准避开北脊关自动门碰撞体）。全域由三层纵深岩层构成，定性为<strong>纯净安全探索区域（安全探索 · 无战斗）</strong>，无遭遇战、无机关压制，专供古代地质科考与静谧休憩。
        </p>

        <!-- 三层详细拓扑与门禁路线 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- 1F 北窟风口 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-sky-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-sky-300">🌬️ 第一层：北窟风口</span>
              <n-tag size="tiny" type="info">north_cave</n-tag>
            </div>
            <div class="text-[11px] text-gray-400 space-y-0.5">
              <div><span class="text-gray-300 font-bold">出生坐标：</span><code>(640, 800)</code></div>
              <div><span class="text-gray-300 font-bold">静态视觉：</span><code>north_wind_static_visual.json</code></div>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-sky-400">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400 text-[10px]">
                <li><code>WorldExit (640, 880)</code> &rarr; 返回北溟南岸 <code>(1232, 268)</code></li>
                <li><code>ToNorthCorridor (1080, 360)</code> &rarr; 北窟回廊 <code>(272, 520)</code></li>
              </ul>
            </div>
            <div class="p-2 rounded bg-sky-950/40 border border-sky-900/30 text-[10px] space-y-1">
              <div class="text-amber-300 font-bold">🔍 景物调查：NorthWindRockSurvey (640, 432)</div>
              <p class="text-gray-300 italic">“四座岩台分列通道两侧，北侧横廊与中央石径相接。南口返回北溟南岸；东北通道通往北窟回廊。”</p>
            </div>
          </div>

          <!-- 2F 北窟回廊 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-indigo-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-indigo-300">🌀 第二层：北窟回廊</span>
              <n-tag size="tiny" type="info">north_cave_2</n-tag>
            </div>
            <div class="text-[11px] text-gray-400 space-y-0.5">
              <div><span class="text-gray-300 font-bold">出生坐标：</span><code>(272, 520)</code></div>
              <div><span class="text-gray-300 font-bold">静态视觉：</span><code>north_corridor_static_visual.json</code></div>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-indigo-400">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400 text-[10px]">
                <li><code>BackNorthWind (200, 520)</code> &rarr; 返回风口 <code>(1008, 360)</code></li>
                <li><code>ToNorthCrystal (1080, 280)</code> &rarr; 北窟晶腔 <code>(640, 800)</code></li>
              </ul>
            </div>
            <div class="p-2 rounded bg-indigo-950/40 border border-indigo-900/30 text-[10px] space-y-1">
              <div class="text-amber-300 font-bold">🔍 景物调查：NorthCorridorRockSurvey (640, 624)</div>
              <p class="text-gray-300 italic">“一座完整岩体立在回廊中央，南侧横院与两边通道留有绕行的空地。西口返回北窟风口；东北通道通往北窟晶腔。”</p>
            </div>
          </div>

          <!-- 3F 北窟晶腔 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-sm font-bold text-cyan-300">💎 第三层：北窟晶腔</span>
              <n-tag size="tiny" type="info">north_cave_3</n-tag>
            </div>
            <div class="text-[11px] text-gray-400 space-y-0.5">
              <div><span class="text-gray-300 font-bold">出生坐标：</span><code>(640, 800)</code></div>
              <div><span class="text-gray-300 font-bold">静态视觉：</span><code>north_crystal_static_visual.json</code></div>
            </div>
            <div class="text-[11px] text-gray-300 space-y-1">
              <div><strong class="text-cyan-400">🚪 门禁连接：</strong></div>
              <ul class="list-disc list-inside space-y-0.5 text-gray-400 text-[10px]">
                <li><code>BackNorthCorridor (640, 880)</code> &rarr; 返回回廊 <code>(1008, 280)</code></li>
                <li>终点深处：仅单向折返回廊，原路返回大陆</li>
              </ul>
            </div>
            <div class="p-2 rounded bg-cyan-950/40 border border-cyan-900/30 text-[10px] space-y-1">
              <div class="text-amber-300 font-bold">🔍 景物调查：NorthCrystalSurvey (640, 500)</div>
              <p class="text-gray-300 italic">“蓝色晶簇立在北侧石地上，中央石径与横向庭地在它南面相交。南口返回北窟回廊，再经风口返回大陆。”</p>
            </div>
          </div>
        </div>

        <!-- 引擎架构底层准入与退役守卫 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px] text-gray-300 space-y-1">
          <div class="font-bold text-amber-300 flex items-center gap-1.5">
            <span>🛡️</span>
            <span>Godot 引擎原生守卫规范 (north_cave_route.gd / north_cave_visit.gd)</span>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-gray-400 text-[10px]">
            <div><strong class="text-gray-200">1. 实体活性检验 (_live_host)：</strong>仅当前活动主场景且 Player 处于步行模式 (foot) 下响应，切入战斗或探险加载中一概拦截。</div>
            <div><strong class="text-gray-200">2. 门禁安全回退机制：</strong>若后续剧情关闭门禁，已身处洞内的探险队伍仍享有“逐层原路撤离”的绝对特权，杜绝死锁。</div>
            <div><strong class="text-gray-200">3. 碰撞安全脚标 (safe_foot)：</strong>环境动态加载三子类拓扑组件，严禁把晶簇图片轮廓当角色实体碰撞，防止落空穿墙。</div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 石纹窟三层可选参观支路大典 (对齐 Godot 4.3 vein_cave_route.gd / vein_cave_sites.gd 实机规范) -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-amber-950/30 to-slate-900/95 border-amber-700/60 shadow-xl" title="⛏️ 石纹窟三层全域可选参观支路拓扑大典 (Vein Cave 1~3F System)">
      <template #header-extra>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="warning" size="small" round strong>假王节拍前置 (ch03_false_king)</n-tag>
          <n-tag type="success" size="small" round>安全探索 · 无遇敌</n-tag>
        </div>
      </template>

      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          对齐 Godot 引擎 <code>vein_cave_route.gd</code> 与 <code>vein_cave_sites.gd</code> 架构：石纹窟为击破假王阿斯托斯（<code>ch03_false_king</code>）后开放的原地貌可选参观支路。全 3 层环境采用纯静态石质陈设组件（<code>vein_cave_static_environment.gd</code> / <code>vein_bone_static_environment.gd</code> / <code>vein_fang_static_environment.gd</code>），不增塞伪主线与怪物战斗，保持全层 <code>safe_zone = true</code>。
        </p>

        <!-- 坐标与西侧陆地安全返程 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-2.5">
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-amber-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">大地图入口坐标</span>
            <div class="text-xs font-mono font-bold text-amber-300">(2040, 1240)</div>
            <div class="text-[10px] text-gray-300">首层独占大陆标记 loc_vein_cave</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-amber-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">西侧陆地返程坐标 (WORLD_RETURN)</span>
            <div class="text-xs font-mono font-bold text-emerald-300">(1952, 1240)</div>
            <div class="text-[10px] text-gray-300">西移 88px，精准避开内湾与普拉博卡碰撞</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-amber-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">层间传送门半径</span>
            <div class="text-xs font-mono font-bold text-cyan-300">RADIUS = 32.0 px</div>
            <div class="text-[10px] text-gray-300">落点置于门圈外，杜绝进出循环回弹</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-amber-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">安全探索状态</span>
            <div class="text-xs font-mono font-bold text-purple-300">safe_zone: true</div>
            <div class="text-[10px] text-gray-300">HUD 提示：安全探索 · WASD移动 / 点击调查</div>
          </div>
        </div>

        <!-- 三层地貌分层拓扑 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- 1F 石纹窟口 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-amber-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-400">1F 石纹窟口 (vein_cave)</span>
              <n-tag size="tiny" type="warning">ruins</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              南口 (640, 880) &rarr; 返回大地图 (1952, 1240)<br />
              东北口 (1080, 360) &rarr; 下层骨廊 (272, 520)
            </div>
            <div class="p-2 rounded bg-amber-950/20 border border-amber-900/40 text-[10px] text-gray-300">
              残墙与石柱分列石路两侧。东北通道下至骨廊，南口返回大陆。
            </div>
          </div>

          <!-- 2F 骨廊 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-amber-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-400">2F 骨廊 (vein_cave_2)</span>
              <n-tag size="tiny" type="warning">tomb</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              西口 (200, 520) &rarr; 返回窟口 (1008, 360)<br />
              东北口 (1080, 280) &rarr; 下层牙厅 (640, 780)
            </div>
            <div class="p-2 rounded bg-amber-950/20 border border-amber-900/40 text-[10px] text-gray-300">
              两具石棺和石柱分居通道两侧，中央短墙前后留有过道。
            </div>
          </div>

          <!-- 3F 牙厅 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-amber-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-400">3F 牙厅 (vein_cave_3)</span>
              <n-tag size="tiny" type="warning">keep</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              南口 (640, 880) &rarr; 返回骨廊 (1008, 280)
            </div>
            <div class="p-2 rounded bg-amber-950/20 border border-amber-900/40 text-[10px] text-gray-300">
              六根石柱分为左右两列，中间石路通向前庭短墙。绝不装空目标推进门。
            </div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 海潮洞窟三层可选参观支路大典 (对齐 Godot 4.3 tide_cave_route.gd / tide_cave_sites.gd 实机规范) -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-cyan-950/30 to-slate-900/95 border-cyan-700/60 shadow-xl" title="🌊 海潮洞窟三层全域可选参观支路拓扑大典 (Tide Cave 1~3F System)">
      <template #header-extra>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="info" size="small" round strong>海路重开前置 (ch04_sea_route)</n-tag>
          <n-tag type="success" size="small" round>安全探索 · 无遇敌</n-tag>
        </div>
      </template>

      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          对齐 Godot 引擎 <code>tide_cave_route.gd</code> 与 <code>tide_cave_sites.gd</code> 架构：海潮洞窟（潮窟）为航路重开（<code>ch04_sea_route</code>）后解禁的近海礁岩秘境。全 3 层环境采用纯静态海风与珊瑚礁环境组件（<code>tide_cave_static_environment.gd</code> / <code>tide_hideout_static_environment.gd</code> / <code>tide_lock_static_environment.gd</code>），不承接船钥匙主线责任，全域 <code>safe_zone = true</code>。
        </p>

        <!-- 坐标与西岸安全返程 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-2.5">
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-cyan-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">大地图入口坐标</span>
            <div class="text-xs font-mono font-bold text-cyan-300">(300, 1180)</div>
            <div class="text-[10px] text-gray-300">西岸浅滩大陆标记 loc_tide_cave</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-cyan-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">西岸出口安全返点</span>
            <div class="text-xs font-mono font-bold text-emerald-300">西岸平整陆地</div>
            <div class="text-[10px] text-gray-300">南口直通大陆西岸，零海面死锁风险</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-cyan-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">传送门光标与色彩</span>
            <div class="text-xs font-mono font-bold text-sky-300">RGBA(0.45, 0.75, 1, 0.85)</div>
            <div class="text-[10px] text-gray-300">蔚蓝海潮光标，离开原32px触发圈</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-950/80 border border-cyan-900/40 space-y-1">
            <span class="text-[10px] text-gray-400 block">安全探索状态</span>
            <div class="text-xs font-mono font-bold text-teal-300">safe_zone: true</div>
            <div class="text-[10px] text-gray-300">纯探索布景，无怪物刷新扰动</div>
          </div>
        </div>

        <!-- 三层地貌分层拓扑 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <!-- 1F 潮窟口 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-400">1F 潮窟口 (tide_cave)</span>
              <n-tag size="tiny" type="info">bay</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              南口 (640, 880) &rarr; 返回西岸大陆<br />
              东北口 (1080, 360) &rarr; 下层海贼藏 (272, 520)
            </div>
            <div class="p-2 rounded bg-cyan-950/20 border border-cyan-900/40 text-[10px] text-gray-300">
              沙岸与礁岩之间留着通路，深水和珊瑚分列两侧。
            </div>
          </div>

          <!-- 2F 海贼藏 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-400">2F 海贼藏 (tide_cave_hide)</span>
              <n-tag size="tiny" type="info">cape</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              西口 (200, 520) &rarr; 返回潮窟口 (1008, 360)<br />
              东口 (1080, 520) &rarr; 下层潮闸厅 (640, 780)
            </div>
            <div class="p-2 rounded bg-cyan-950/20 border border-cyan-900/40 text-[10px] text-gray-300">
              木板廊道连接两侧通路，普通货物摆在水边。
            </div>
          </div>

          <!-- 3F 潮闸厅 -->
          <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-800/40 space-y-2">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-400">3F 潮闸厅 (tide_cave_lock)</span>
              <n-tag size="tiny" type="info">undersea</n-tag>
            </div>
            <div class="text-[11px] text-gray-400">
              <strong>传送门：</strong><br />
              南口 (640, 880) &rarr; 返回海贼藏 (1008, 520)
            </div>
            <div class="p-2 rounded bg-cyan-950/20 border border-cyan-900/40 text-[10px] text-gray-300">
              石柱沿中央通道两侧排列，珊瑚留在侧廊。
            </div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 全域隐藏秘境地下城勘探大典 (基于桌面 Godot 2026-10 最新实机实装规范) -->
    <n-card class="mb-5 bg-gradient-to-br from-slate-900/95 via-indigo-950/40 to-slate-900/95 border-indigo-800/60 shadow-xl" title="🗺️ 全域高阶探索秘境：地宫机关、实机坐标与拓扑解谜指南">
      <template #header-extra>
        <n-tag type="warning" size="small" round strong>实机引擎静态场景真实验证</n-tag>
      </template>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <!-- 1. 极寒冰河洞窟群 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-sky-800/50 space-y-2 hover:border-sky-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-sky-300 flex items-center gap-1.5">
              <span>🧊</span>
              <span>极寒冰河洞窟 (Glacial Cave 1~3F)</span>
            </span>
            <n-tag size="tiny" type="info">Lv.40~55</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>glacial_cave</code> (世界坐标 1280, 512)
          </p>
          <div class="p-2 rounded bg-sky-950/40 border border-sky-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-sky-300">⚙️ 核心机关：</strong>永冻滑行冰面（不可中途转向）、极地冰锥落石陷阱、冰魄反光镜折射解谜。</div>
            <div><strong class="text-amber-300">⚔️ 守关首领：</strong>极寒冰霜巨龙（三阶段锁血，弱火，吸收水/冰）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>寒冰神剑、冰魄护灵法冠、龙鳞防具。</div>
          </div>
        </div>

        <!-- 2. 雷光电磁通路 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-amber-800/50 space-y-2 hover:border-amber-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-amber-300 flex items-center gap-1.5">
              <span>⚡</span>
              <span>雷光通路与电磁回廊 (Fulmination Route)</span>
            </span>
            <n-tag size="tiny" type="warning">Lv.35~50</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>fulmination_route</code> (世界坐标 960, 480)
          </p>
          <div class="p-2 rounded bg-amber-950/40 border border-amber-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-amber-300">⚙️ 核心机关：</strong>周期性高压离子电网（需按节奏闪避）、避雷针导电充能开关、磁场反极性悬浮。</div>
            <div><strong class="text-rose-300">⚔️ 守关首领：</strong>雷帝震怒电灵（全屏雷暴闪电，极弱地/水属性附魔）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>雷神之锤、绝缘电磁指环、雷光卷轴。</div>
          </div>
        </div>

        <!-- 3. 铁脉废弃矿坑 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-orange-800/50 space-y-2 hover:border-orange-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-orange-300 flex items-center gap-1.5">
              <span>⛏️</span>
              <span>铁脉矿坑地下城 (Iron Vein Mines B1~B3)</span>
            </span>
            <n-tag size="tiny" type="warning">Lv.30~45</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>iron_vein</code> (世界坐标 720, 640)
          </p>
          <div class="p-2 rounded bg-orange-950/40 border border-orange-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-orange-300">⚙️ 核心机关：</strong>双轨矿车变速扳手、炸药引线定点爆破暗壁、瓦斯易燃毒气区域需风系驱散。</div>
            <div><strong class="text-rose-300">⚔️ 守关首领：</strong>熔炉钢铁巨像（高物防超耐打，需雷击破甲或魔法侵蚀）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>精炼秘银巨剑、重装泰坦板甲、黑金矿石×5。</div>
          </div>
        </div>

        <!-- 4. 分歧双子之塔 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-purple-800/50 space-y-2 hover:border-purple-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-purple-300 flex items-center gap-1.5">
              <span>🗼</span>
              <span>分歧双子之塔 (Fork Spire Left & Right)</span>
            </span>
            <n-tag size="tiny" type="error">Lv.50~65</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>fork_spire</code> (世界坐标 1440, 820)
          </p>
          <div class="p-2 rounded bg-purple-950/40 border border-purple-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-purple-300">⚙️ 核心机制：</strong>分队兵分两路！左塔为【物理封魔禁域】（施法即死反噬），右塔为【魔力灵体之塔】（物理绝对MISS）。</div>
            <div><strong class="text-rose-300">⚔️ 守关首领：</strong>双子武圣与全知法皇（双塔必须同步击破，否则触发复活）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>古代究极魔法【核爆 (Flare)】、传说圣剑【石中剑 (Excalibur)】。</div>
          </div>
        </div>

        <!-- 5. 余烬之塔与火之祭坛 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-red-800/50 space-y-2 hover:border-red-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-red-300 flex items-center gap-1.5">
              <span>🔥</span>
              <span>余烬之塔与火之祭坛 (Ember Spire 1~4F)</span>
            </span>
            <n-tag size="tiny" type="error">Lv.45~60</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>ember_spire</code> (世界坐标 380, 750)
          </p>
          <div class="p-2 rounded bg-red-950/40 border border-red-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-red-300">⚙️ 核心机关：</strong>岩浆浪潮周期涌动（每3回合退避至高台）、火精灵四象图腾点火仪式、耐火踏板解密。</div>
            <div><strong class="text-rose-300">⚔️ 守关首领：</strong>余烬之王·拉格纳罗斯之影（熔火核心全屏AOE，弱冰水）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>炎之神杖、炽火红莲披风、火之水晶原石。</div>
          </div>
        </div>

        <!-- 6. 天空港口与反重力船坞 -->
        <div class="p-4 rounded-xl bg-slate-950/80 border border-cyan-800/50 space-y-2 hover:border-cyan-500/60 transition-colors">
          <div class="flex items-center justify-between">
            <span class="text-sm font-bold text-cyan-300 flex items-center gap-1.5">
              <span>🛸</span>
              <span>天空港口与反重力船坞 (Sky City Port & Docks)</span>
            </span>
            <n-tag size="tiny" type="info">Lv.55~70</n-tag>
          </div>
          <p class="text-[11px] text-gray-400">
            <strong>大陆入口：</strong><code>sky_city_port</code> (世界坐标 1600, 200)
          </p>
          <div class="p-2 rounded bg-cyan-950/40 border border-cyan-900/40 text-[11px] text-gray-300 space-y-1">
            <div><strong class="text-cyan-300">⚙️ 核心机制：</strong>反重力能量锚点校准、强对流风洞滑翔伞索道跳跃、飞空艇停机坪声纳识别门禁。</div>
            <div><strong class="text-rose-300">⚔️ 守关首领：</strong>暴风神鹰领主（高空盘旋无敌帧，需防空魔导炮台射击使其落地）。</div>
            <div><strong class="text-emerald-300">🎁 秘宝掉落：</strong>黑隼号飞空艇全域航渡许可、星界定位罗盘、疾风羽翼。</div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 陷阱与防御对策表 -->
    <n-card title="⚠️ 环境陷阱与全队生存防护矩阵" class="mb-4 bg-slate-900/80 border-slate-800">
      <div tabindex="0" class="trap-matrix-scroll overflow-x-auto">
      <n-table striped size="small">
        <thead>
          <tr>
            <th>陷阱类型</th>
            <th>地貌特征</th>
            <th>触发惩罚与危害</th>
            <th>最佳免疫与对策</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="text-amber-400 font-bold">🕳️ 隐形落穴 (Pitfalls)</td>
            <td>地砖外观完全无异，潜伏在狭窄过道</td>
            <td>全队跌入下层地宫，损失当前 HP 的 20%</td>
            <td><n-tag type="success" size="small">风水师被动【洞悉陷阱】</n-tag> 或盗贼【警惕】</td>
          </tr>
          <tr>
            <td class="text-rose-400 font-bold">🌋 熔岩与毒沼 (Lava/Poison)</td>
            <td>翻滚气泡的赤红熔岩或紫色毒泥</td>
            <td>移动每步扣除全员 50 HP，高概率附加中毒</td>
            <td><n-tag type="success" size="small">风水师【轻步 (Light Step)】</n-tag> 或全员【浮空 (Float)】</td>
          </tr>
          <tr>
            <td class="text-cyan-400 font-bold">🗡️ 尖刺翻板 (Spike Floors)</td>
            <td>周期性从地底伸缩突出的尖锐铁刺</td>
            <td>刺穿造成中量真实物理伤害，队伍硬直 1 秒</td>
            <td>把握刺矛收回的 1.5 秒空歇期间隙快速通过</td>
          </tr>
          <tr>
            <td class="text-sky-400 font-bold">🎲 传送魔方 (Warp Cubes)</td>
            <td>虚空中浮动变幻的多色以太立方体</td>
            <td>打乱队伍空间坐标至入口或怪物巢穴</td>
            <td>按红&rarr;蓝&rarr;紫&rarr;金的相位光谱序列依次触碰</td>
          </tr>
        </tbody>
      </n-table>
      </div>
    </n-card>

    <!-- 🗝️ 专区: 全域秘境机关解密、隐秘通道与多维宝箱推演工坊 (Secret Passage & Dungeon Puzzle Mechanism Studio) -->
    <div id="secret-passage-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#180e28] via-[#1f1236] to-[#0f0d22] border border-purple-500/40 shadow-[0_0_35px_rgba(168,85,247,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-purple-950 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-purple-500/20 text-purple-300 border border-purple-500/30">
              ANCIENT SANCTUARY PUZZLE &amp; SECRET PASSAGE STUDIO
            </span>
            <span class="text-xs text-gray-400 font-mono">v2.2.267 官方实机矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>🗝️</span> 全域秘境机关解密、隐秘通道与多维宝箱推演工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            深入太古神殿机关核心！支持 {{ sanctuaryList.length }} 大经典秘境（穆亚金字塔、封印城库扎、双子分歧之塔、次元狭缝回廊）拓扑排查，涵盖盗贼隐秘暗墙探查、风水士陷阱落穴轻足规避、四联动机关拉杆解密与真伪宝箱甄别系统。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetSecretPuzzleStudio">
            🔄 重置机关推演
          </n-button>
          <n-button :aria-pressed="isSecretEyeActive"
            size="small"
            :type="isSecretEyeActive ? 'success' : 'default'"
            secondary
            @click="toggleSecretEye"
          >
            👁️ 盗贼秘宝之眼: {{ isSecretEyeActive ? '已开启' : '已关闭' }}
          </n-button>
          <n-button :aria-pressed="isLightStepActive"
            size="small"
            :type="isLightStepActive ? 'info' : 'default'"
            secondary
            @click="toggleLightStep"
          >
            🪶 风水士轻足术: {{ isLightStepActive ? '已激活' : '未激活' }}
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportSecretPuzzleCertificate">
            📜 导出秘境解密方案书
          </n-button>
        </div>
      </div>

      <!-- 三栏主推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 太古秘境与探险队拓扑 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5">
                <span>🏛️</span>
                <span>太古秘境拓扑选定</span>
              </span>
              <n-tag size="tiny" type="warning">{{ currentSanctuary.dangerLevel }}</n-tag>
            </div>

            <!-- 秘境选择器 -->
            <div class="space-y-1.5">
              <label for="dungeons-sanctuary-select" class="text-[11px] text-gray-400 block">选择探索秘境 (Ancient Sanctuary):</label>
              <select
                id="dungeons-sanctuary-select"
                name="dungeons-sanctuary-select"
                v-model="selectedSanctuaryId"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-purple-300 font-bold rounded-lg p-2 focus:border-purple-400 focus:outline-none"
                @change="onSanctuaryChanged"
              >
                <option v-for="s in sanctuaryList" :key="s.id" :value="s.id">
                  {{ s.name }} (难度: {{ s.tier }})
                </option>
              </select>
            </div>

            <!-- 秘境详述卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-purple-500/30 space-y-2 text-xs">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white flex items-center gap-1.5 text-sm">
                  <span>{{ currentSanctuary.icon }}</span>
                  <span>{{ currentSanctuary.name }}</span>
                </span>
                <span class="text-[10px] text-purple-400 font-mono font-bold">{{ currentSanctuary.tier }}</span>
              </div>
              <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentSanctuary.description }}</p>
              <div class="p-2 rounded bg-purple-950/40 border border-purple-900/50 text-[11px] space-y-1">
                <div class="text-amber-300 font-bold flex items-center gap-1">
                  <span>⚡ 核心机关:</span>
                  <span>{{ currentSanctuary.gimmick }}</span>
                </div>
                <div class="text-cyan-300 text-[10px]">🗝️ 破解线索: {{ currentSanctuary.clue }}</div>
              </div>
            </div>

            <!-- 队伍探查配置 -->
            <div class="party-traits-card p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-1.5 text-xs">
              <div class="text-gray-400 font-bold text-[11px] mb-1">探险先锋阵容特质感知：</div>
              <div class="party-traits-scroll overflow-x-auto max-w-full min-w-0" tabindex="0" role="region" aria-label="探险先锋阵容特质感知">
              <div class="party-traits-list space-y-1.5">
              <div class="flex justify-between items-center">
                <span class="text-gray-300">🗡️ 巴兹 (骑士):</span>
                <span class="font-mono text-cyan-400">重盾破击 / 机关顶防</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-300">👑 蕾娜 (白魔):</span>
                <span class="font-mono text-purple-300">浮空术 (Float) 规避地刺</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-300">🏴‍☠️ 法利斯 (盗贼):</span>
                <span class="font-mono text-amber-300">隐秘通道洞察 (Passage Vision)</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-300">🔮 可露儿 (风水士):</span>
                <span class="font-mono text-emerald-400">轻足陷阱免除 (Light Step)</span>
              </div>
              </div>
              </div>
            </div>
          </div>

          <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs text-gray-400">
            <span>空间拓扑架构:</span>
            <span class="font-mono font-bold text-purple-400">Godot 4.6 TileMapLayer 多层图元</span>
          </div>
        </div>

        <!-- 栏 2: 四联动机关拉杆与隐秘通道解密 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>🕹️</span>
              <span>太古拉杆联锁解密</span>
            </span>
            <n-tag size="tiny" :type="isGateUnlocked ? 'success' : 'error'">
              {{ isGateUnlocked ? '🔓 封印大门已开启' : '🔒 封印大门紧锁' }}
            </n-tag>
          </div>

          <!-- 四联动机关拉杆控制排 -->
          <div class="space-y-2">
            <span class="text-[11px] text-gray-400 block">四联动机关拉杆交互控制 (目标序列: [上, 下, 上, 上]):</span>
            <div class="lever-grid grid grid-cols-2 sm:grid-cols-4 gap-2">
              <button :aria-pressed="lever"
                v-for="(lever, idx) in levers"
                :key="idx"
                type="button"
                class="p-3 rounded-lg border text-center transition-all cursor-pointer font-mono"
                :class="lever ? 'bg-amber-500/20 border-amber-500/50 text-amber-300 shadow-md' : 'bg-slate-950 border-slate-800 text-gray-300 hover:text-gray-300'"
                @click="toggleLever(idx)"
              >
                <div class="text-lg">{{ lever ? '⬆️' : '⬇️' }}</div>
                <div class="text-xs font-bold mt-1">拉杆 #{{ idx + 1 }}</div>
                <div class="text-[10px] mt-0.5">{{ lever ? '【拉起】' : '【推下】' }}</div>
              </button>
            </div>
          </div>

          <!-- 隐秘通道探索板 -->
          <div class="p-3 bg-slate-950 rounded-lg border border-purple-500/30 space-y-2 text-xs">
            <div class="flex flex-col sm:flex-row sm:flex-wrap sm:items-center sm:justify-between gap-1.5">
              <span class="font-bold text-white flex items-center gap-1.5 min-w-0 max-w-full">
                <span class="shrink-0">🚪</span>
                <span class="secret-passage-heading min-w-0">暗墙隐秘通道探知</span>
              </span>
              <n-tag class="self-start sm:self-auto shrink-0" size="tiny" :type="secretPassageFound ? 'success' : 'default'">
                {{ secretPassageFound ? '✨ 暗道已定位' : '🧱 未探明暗壁' }}
              </n-tag>
            </div>
            <p class="text-[11px] text-gray-300 leading-relaxed">
              {{ secretPassageFound ? '已成功探出隐藏通道！暗墙向内滑移，露出直通太古宝库的密闭走廊！' : '前方石壁呈现不规则纹理，开启【盗贼秘宝之眼】可穿透视线显化隐藏石门。' }}
            </p>
            <div class="pt-1">
              <button
                type="button"
                class="w-full py-2 rounded bg-purple-600 hover:bg-purple-500 text-white font-bold text-xs transition cursor-pointer"
                @click="inspectSecretPassage"
              >
                🔍 敲击排查暗壁接缝 (Inspect Wall)
              </button>
            </div>
          </div>

          <!-- 陷阱规避状态指示器 -->
          <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-1.5 text-xs">
            <div class="flex justify-between items-center">
              <span class="text-gray-400">地面落穴落石抗性:</span>
              <span class="font-mono font-bold" :class="isLightStepActive ? 'text-emerald-400' : 'text-rose-400'">
                {{ isLightStepActive ? '100% 绝对免疫 (轻足术已生效)' : '0% 极易踩空致残' }}
              </span>
            </div>
            <div class="flex justify-between items-center">
              <span class="text-gray-400">暗墙隐藏通道感知率:</span>
              <span class="font-mono font-bold" :class="isSecretEyeActive ? 'text-amber-300' : 'text-gray-300'">
                {{ isSecretEyeActive ? '100% 全息高亮显化' : '20% 仅凭盲碰概率' }}
              </span>
            </div>
          </div>
        </div>

        <!-- 栏 3: 宝箱甄别与解密推演日志 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-purple-950/20 to-slate-900 border border-purple-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300 flex items-center gap-1.5">
                <span>🎁</span>
                <span>太古秘宝开箱甄别</span>
              </span>
              <n-tag size="tiny" :type="chestOpened ? 'success' : 'info'">
                {{ chestOpened ? '🏆 已开启' : '📦 待启封' }}
              </n-tag>
            </div>

            <!-- 宝箱卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2 text-xs">
              <div class="flex justify-between items-center">
                <span class="font-bold text-white text-sm flex items-center gap-1">
                  <span>{{ chestRewardIcon }}</span>
                  <span>{{ currentSanctuary.chestName }}</span>
                </span>
                <span class="text-[10px] text-amber-300 font-mono font-bold">安全性 {{ chestPurityPercent }}%</span>
              </div>
              <div class="flex justify-between text-[11px] text-gray-400">
                <span>宝箱怪伪装率:</span>
                <span class="font-mono" :class="chestPurityPercent < 80 ? 'text-rose-400 font-bold' : 'text-emerald-400'">
                  {{ 100 - chestPurityPercent }}% ({{ chestPurityPercent >= 90 ? '安全无害' : '疑似封印狂暴怪' }})
                </span>
              </div>
              <div class="text-[10px] text-gray-400">
                {{ chestOpenResultText }}
              </div>
              <button
                type="button"
                class="w-full py-2 rounded bg-amber-500 hover:bg-amber-400 text-slate-950 font-black text-xs transition cursor-pointer"
                :disabled="chestOpened"
                @click="openChest"
              >
                {{ chestOpened ? '✓ 宝物已收入背包' : '🗝️ 破除封印开启宝箱' }}
              </button>
            </div>

            <!-- 实时推演日志流 -->
            <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto font-mono text-gray-300">
              <div v-for="(log, idx) in puzzleLogs" :key="idx" class="flex items-start gap-1">
                <span class="text-purple-400 shrink-0">•</span>
                <span>{{ log }}</span>
              </div>
            </div>
          </div>

          <!-- 解密大捷按钮 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-purple-600 via-amber-600 to-purple-600 hover:from-purple-500 hover:to-amber-500 text-slate-950 font-black text-xs transition-all shadow-lg cursor-pointer"
              @click="autoSolveAllPuzzles"
            >
              ⚡ 一键推演全域机关破解流程 (Auto Solve)
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 工坊 3: 全域多维深渊裂隙迷宫地牢拓扑推演与重力坍缩逃逸工坊 -->
    <div
      id="dimension-rift-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-950 via-slate-900 to-indigo-950/70 border border-indigo-500/30 shadow-[0_0_35px_rgba(99,102,241,0.2)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-indigo-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部标章与导出 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono bg-indigo-500/20 text-indigo-300 border border-indigo-500/40">
              v2.2.279 重磅实装
            </span>
            <span class="text-xs text-gray-400">非欧几里得高维流形 · 奇点重力潮汐剪切 · 测地线量子逃逸</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>🌀</span> 全域多维深渊裂隙迷宫地牢拓扑推演与重力坍缩逃逸工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            针对莫比乌斯流形、非欧几里得超立方结界、奇点视界重力陷阱与螺旋晶体迷阵进行高维拓扑测地线推演与逃逸解算。
          </p>
        </div>

        <div class="studio-action-row flex items-center gap-2 shrink-0">
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingDimension"
            @click="runDimensionSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动拓扑测地线逃逸推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportDimensionRiftCertificate"
          >
            <template #icon><span>📜</span></template>
            导出拓扑逃逸方案书
          </n-button>
        </div>
      </div>

      <!-- 四相高维裂隙拓扑形态 (4 Topologies) -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedTopologyId = topo.id" @keydown.space.self.prevent="selectedTopologyId = topo.id" :aria-pressed="selectedTopologyId === topo.id"
          v-for="topo in dimensionTopologies"
          :key="topo.id"
          class="keyboard-select-card p-3.5 rounded-xl border transition-all cursor-pointer flex flex-col justify-between"
          :class="selectedTopologyId === topo.id
            ? 'bg-indigo-950/40 border-indigo-400 shadow-[0_0_15px_rgba(99,102,241,0.25)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectedTopologyId = topo.id"
        >
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <span class="text-xl">{{ topo.icon }}</span>
              <span class="text-[9px] px-1.5 py-0.5 rounded font-mono" :class="selectedTopologyId === topo.id ? 'bg-indigo-500/30 text-indigo-200' : 'bg-slate-800 text-gray-400'">
                {{ topo.tag }}
              </span>
            </div>
            <div class="font-bold text-xs text-gray-200">{{ topo.name }}</div>
            <div class="text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-relaxed">{{ topo.desc }}</div>
          </div>
          <div class="mt-2.5 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px]">
            <span class="text-gray-400">流形自洽度:</span>
            <span class="font-mono font-bold text-indigo-300">{{ topo.safeFactor }}</span>
          </div>
        </div>
      </div>

      <!-- 核心工作台：双栏交互面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 relative z-10">
        <!-- 左侧：全息测地线视窗与指标卡片 -->
        <div class="lg:col-span-7 space-y-4">
          <!-- 全息迷宫拓扑雷达视窗 -->
          <div class="relative h-64 sm:h-72 rounded-xl bg-slate-950 border border-slate-800 overflow-hidden flex flex-col justify-between p-4 shadow-inner">
            <div class="absolute inset-0 pointer-events-none overflow-hidden flex items-center justify-center">
              <div
                class="absolute w-80 h-80 rounded-full blur-3xl transition-all duration-700 pointer-events-none"
                :style="{
                  background: currentTopology.gradient,
                  opacity: (calculatedEscapeProbability / 100 * 0.75 + 0.15).toFixed(2),
                  transform: `scale(${1 + shearCurvature / 200})`
                }"
              ></div>
              <svg class="w-64 h-64 opacity-50 animate-[spin_60s_linear_infinite]" viewBox="0 0 200 200">
                <polygon points="100,15 180,55 180,145 100,185 20,145 20,55" fill="none" stroke="rgba(99,102,241,0.5)" stroke-width="1.5" stroke-dasharray="3 3" />
                <polygon points="100,40 155,70 155,130 100,160 45,130 45,70" fill="none" stroke="rgba(168,85,247,0.4)" stroke-width="1.2" />
                <circle cx="100" cy="100" r="28" fill="none" stroke="rgba(56,189,248,0.6)" stroke-width="1" stroke-dasharray="2 2" />
                <line x1="100" y1="15" x2="100" y2="185" stroke="rgba(99,102,241,0.3)" stroke-width="1" />
                <line x1="20" y1="55" x2="180" y2="145" stroke="rgba(99,102,241,0.3)" stroke-width="1" />
                <line x1="20" y1="145" x2="180" y2="55" stroke="rgba(99,102,241,0.3)" stroke-width="1" />
                <circle cx="100" cy="100" r="5" fill="rgba(99,102,241,0.9)" />
              </svg>
            </div>

            <!-- 顶部状态指示灯 -->
            <div class="relative z-10 flex items-center justify-between text-xs">
              <div class="flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
                <span class="font-mono text-indigo-300 font-bold">MANIFOLD GEODESIC ACTIVE</span>
                <span class="text-gray-400 font-mono text-[10px]">| 深度 {{ riftDepth }}F</span>
              </div>
              <div class="px-2 py-0.5 rounded bg-slate-900/80 border border-slate-700 text-[10px] font-mono text-amber-300">
                引力梯度: {{ gravityGradient }} G
              </div>
            </div>

            <!-- 中间标语 -->
            <div class="relative z-10 text-center my-auto">
              <div class="text-2xl font-black text-white/95 tracking-wider font-mono drop-shadow-[0_0_12px_rgba(99,102,241,0.8)]">
                {{ currentTopology.name }}
              </div>
              <div class="text-xs text-indigo-200/80 mt-1 font-mono">
                逃逸概率: {{ calculatedEscapeProbability }}% · 畸变应力: {{ calculatedDistortionStress }} MPa
              </div>
            </div>

            <!-- 底部性能与管线参数微视窗 -->
            <div class="relative z-10 flex items-center justify-between pt-2 border-t border-slate-800/80 text-[11px] font-mono text-gray-400">
              <span>坍缩剩余时限: {{ calculatedSurvivalTime }} 秒</span>
              <span :class="calculatedEscapeProbability >= 50 ? 'text-emerald-400 font-bold' : 'text-rose-400 font-bold'">
                通道状态: {{ calculatedEscapeProbability >= 50 ? '稳定可通行' : '严重闭合坍缩' }}
              </span>
            </div>
          </div>

          <!-- 4 维物理与战斗指标卡片 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">陷阱瞬时撕裂伤害</div>
              <div class="font-mono text-rose-400 font-bold text-sm mt-0.5">{{ calculatedTrapDamage.toLocaleString() }}</div>
              <div class="text-[9px] text-gray-300 mt-0.5">{{ negativeEnergyShield ? '负能盾削减 50%' : '未受护盾防护' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">奇点逃逸综合率</div>
              <div class="font-mono text-emerald-400 font-bold text-sm mt-0.5">{{ calculatedEscapeProbability }}%</div>
              <div class="text-[9px] text-gray-300 mt-0.5">量子态干涉补偿</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">空间畸变张量</div>
              <div class="font-mono text-indigo-400 font-bold text-sm mt-0.5">{{ calculatedDistortionStress }} MPa</div>
              <div class="text-[9px] text-gray-300 mt-0.5">测地线剪切度规</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">视界生存时限</div>
              <div class="font-mono text-amber-400 font-bold text-sm mt-0.5">{{ calculatedSurvivalTime }}s</div>
              <div class="text-[9px] text-gray-300 mt-0.5">{{ chronoRewindLoop ? '时空回溯回路激活' : '常规线性时流' }}</div>
            </div>
          </div>

          <!-- 实时推演日志终端 -->
          <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 space-y-2 font-mono">
            <div class="flex items-center justify-between text-xs text-gray-400 pb-1.5 border-b border-slate-800">
              <span class="flex items-center gap-1.5 text-indigo-300 font-bold">
                <span>💻</span> 裂隙拓扑推演与逃逸日志 (Geodesic Terminal)
              </span>
              <span class="text-[10px] text-gray-300">度规张量: 实时同步</span>
            </div>
            <div class="space-y-1 text-[11px] text-gray-300 max-h-28 overflow-y-auto custom-scrollbar">
              <div v-for="(log, idx) in dimensionSimLogs" :key="idx" class="flex items-start gap-1.5">
                <span class="text-indigo-400 select-none">&gt;</span>
                <span :class="log.includes('完成') || log.includes('成功') || log.includes('稳定') ? 'text-emerald-400' : 'text-gray-300'">{{ log }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 右侧：高维物理参数与量子偏转防壁控制 -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <div class="text-xs font-bold text-indigo-300 flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="flex items-center gap-1.5">
              <span>🎛️</span> 裂隙拓扑物理调优 (Manifold Uniforms)
            </span>
            <button
              type="button"
              class="text-[10px] text-gray-400 hover:text-indigo-300 cursor-pointer"
              @click="resetDimensionParams"
            >
              重置参数
            </button>
          </div>

          <!-- 裂隙探索深度 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>裂隙探索深度 (Rift Depth):</span>
              <span class="font-mono text-indigo-400 font-bold">{{ riftDepth }} 层</span>
            </div>
            <n-slider id="dungeons-rift-depth" name="dungeons-rift-depth" v-control-id v-control-label="'裂隙探索深度 (Rift Depth)'" v-model:value="riftDepth" :min="1" :max="100" :step="1" />
            <div class="flex justify-between text-[9px] text-gray-300">
              <span>1F 浅层裂隙</span>
              <span>50F 虚空过渡带</span>
              <span>100F 终焉奇点</span>
            </div>
          </div>

          <!-- 重力异常梯度 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>重力异常梯度 (Gravity Gradient):</span>
              <span class="font-mono text-amber-400 font-bold">{{ gravityGradient }} G</span>
            </div>
            <n-slider id="dungeons-gravity-gradient" name="dungeons-gravity-gradient" v-control-id v-control-label="'重力异常梯度 (Gravity Gradient)'" v-model:value="gravityGradient" :min="0.1" :max="5.0" :step="0.1" />
          </div>

          <!-- 空间剪切曲率 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>空间剪切曲率 (Shear Curvature):</span>
              <span class="font-mono text-cyan-400 font-bold">{{ shearCurvature }} %</span>
            </div>
            <n-slider id="dungeons-shear-curvature" name="dungeons-shear-curvature" v-control-id v-control-label="'空间剪切曲率 (Shear Curvature)'" v-model:value="shearCurvature" :min="10" :max="100" :step="1" />
          </div>

          <!-- 逃生路径熵值 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>逃生路径熵值 (Escape Entropy):</span>
              <span class="font-mono text-purple-400 font-bold">{{ escapeEntropy }}</span>
            </div>
            <n-slider id="dungeons-escape-entropy" name="dungeons-escape-entropy" v-control-id v-control-label="'逃生路径熵值 (Escape Entropy)'" v-model:value="escapeEntropy" :min="1.0" :max="10.0" :step="0.1" />
          </div>

          <!-- 3 项量子防壁与时空回溯开关 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🚪</span> 量子叠加回响门 (Superposition Door)
              </span>
              <n-switch id="dungeons-quantum-superposition" name="dungeons-quantum-superposition" aria-label="量子叠加回响门 (Superposition Door)" v-model:value="quantumSuperposition" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🛡️</span> 负能量坍缩偏转盾 (-50% 潮汐伤害)
              </span>
              <n-switch id="dungeons-negative-energy-shield" name="dungeons-negative-energy-shield" aria-label="负能量坍缩偏转盾 (-50% 潮汐伤害)" v-model:value="negativeEnergyShield" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>⏳</span> 局域时空回溯回路 (+45s 生存时限)
              </span>
              <n-switch id="dungeons-chrono-rewind-loop" name="dungeons-chrono-rewind-loop" aria-label="局域时空回溯回路 (+45s 生存时限)" v-model:value="chronoRewindLoop" size="small" />
            </div>
          </div>
        </div>
      </div>

      <!-- 下方：Godot 4.6 LTS 底层高维拓扑与坍缩逃逸脚本契约矩阵 -->
      <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-4 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-xs font-bold text-indigo-300 font-mono">GODOT 4.6 LTS ARCHITECTURE SPEC</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-500/20 text-indigo-300 border border-indigo-500/30">纯粹 RefCounted 离线解算</span>
            </div>
            <div class="text-xs text-gray-400 mt-0.5">高维拓扑测地线求解、重力潮汐剪切状态机与非欧空间曲率着色器</div>
          </div>

          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div role="tablist" aria-label="高维裂隙脚本切换" class="src-tabs-strip flex rounded-lg bg-slate-900 p-0.5 border border-slate-800 text-xs font-mono">
              <button role="tab" :aria-selected="activeDimensionCodeTab === 'resolver'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeDimensionCodeTab === 'resolver' ? 'bg-indigo-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeDimensionCodeTab = 'resolver'"
              >
                topology_resolver.gd
              </button>
              <button role="tab" :aria-selected="activeDimensionCodeTab === 'engine'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeDimensionCodeTab === 'engine' ? 'bg-indigo-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeDimensionCodeTab = 'engine'"
              >
                spatial_collapse_engine.gd
              </button>
              <button role="tab" :aria-selected="activeDimensionCodeTab === 'shader'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeDimensionCodeTab === 'shader' ? 'bg-indigo-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeDimensionCodeTab = 'shader'"
              >
                spatial_warp.gdshader
              </button>
            </div>
            <n-button
              class="dungeon-copy-dimension"
              size="small"
              type="info"
              secondary
              round
              @click="copyDimensionCode"
            >
              复制源码
            </n-button>
          </div>
        </div>

        <div tabindex="0" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre tabindex="0"><code>{{ currentDimensionCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- 工坊 4: 全域高难地宫迷宫探险、机关陷阱解密与守护领主狂暴破限工坊 (Guardian Overdrive Breaker Studio v2.2.297) -->
    <div
      id="guardian-breaker-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-rose-950/70 via-slate-900/95 to-amber-950/70 border border-rose-500/40 shadow-[0_0_35px_rgba(244,63,94,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-rose-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与控制栏 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-rose-950/50 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono bg-rose-500/20 text-rose-300 border border-rose-500/40">
              v2.2.297 重磅实装
            </span>
            <span class="text-xs text-gray-400">守门领主狂暴状态机 · 陷阱逆向解密 · 伤害上限破限</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>⚔️</span> 全域高难地宫迷宫探险、机关陷阱解密与守护领主狂暴破限工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            对齐 Godot 4.6 LTS 高阶地宫与守门 BOSS 狂暴状态机规范：深度解密 {{ guardianArchetypes.length }} 大地宫守门领主、四维连续地宫参数、三大绝境断路器、{{ guardianStages.length }} 阶段地宫攻坚仿真推演与防伪证书导出。
          </p>
        </div>

        <div class="flex items-center gap-2 shrink-0 flex-wrap">
          <n-button size="small" secondary type="warning" @click="resetGuardianParameters">
            🔄 重置地宫参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportGuardianCertificate">
            📜 导出征服者方案书
          </n-button>
        </div>
      </div>

      <!-- 地宫守门领主选择卡 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedGuardianId = g.id" @keydown.space.self.prevent="selectedGuardianId = g.id" :aria-pressed="selectedGuardianId === g.id"
          v-for="g in guardianArchetypes"
          :key="g.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedGuardianId === g.id
            ? 'bg-rose-950/50 border-rose-400 shadow-[0_0_18px_rgba(244,63,94,0.3)] ring-1 ring-rose-400/50'
            : 'bg-slate-900/80 border-slate-800 hover:border-slate-700 hover:bg-slate-850'"
          @click="selectedGuardianId = g.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ g.icon }}</span>
            <n-tag :type="selectedGuardianId === g.id ? 'error' : 'default'" size="tiny" round>
              {{ g.tag }}
            </n-tag>
          </div>
          <div class="text-sm font-bold text-white mb-1">{{ g.name }}</div>
          <div class="text-[11px] text-gray-400 leading-relaxed mb-3">{{ g.desc }}</div>
          <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px]">
            <span class="text-gray-400">破防要害</span>
            <span class="text-rose-300 font-semibold">{{ g.weakness }}</span>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与安全防护盾 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 左侧: 4维连续参数调节 (7 cols) -->
        <div class="lg:col-span-7 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-800">
            <div class="flex items-center gap-2">
              <span class="text-rose-400 font-bold text-sm">🎛️ 地宫狂暴破限连续调控矩阵</span>
              <span class="text-[11px] text-gray-400 font-mono">4-Axis Overdrive Sliders</span>
            </div>
            <button
              type="button"
              class="text-[11px] text-cyan-400 hover:text-cyan-300 transition-colors"
              @click="resetGuardianParameters"
            >
              重置参数
            </button>
          </div>

          <!-- 滑块 1: 领主狂暴烈度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🔥</span> 领主狂暴烈度 (Overdrive Intensity)
              </span>
              <span class="font-mono text-rose-400 font-bold">{{ overdriveIntensity }}%</span>
            </div>
            <n-slider id="dungeons-overdrive-intensity" name="dungeons-overdrive-intensity" v-control-id v-control-label="'领主狂暴烈度 (Overdrive Intensity)'"
              v-model:value="overdriveIntensity"
              :min="100"
              :max="500"
              :step="20"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>100% (常规常态)</span>
              <span>280% (狂怒狂暴)</span>
              <span>500% (极灭真神降临)</span>
            </div>
          </div>

          <!-- 滑块 2: 机关陷阱密度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🗝️</span> 机关陷阱密度 (Trap Density)
              </span>
              <span class="font-mono text-amber-400 font-bold">{{ trapDensity }} 个/层</span>
            </div>
            <n-slider id="dungeons-trap-density" name="dungeons-trap-density" v-control-id v-control-label="'机关陷阱密度 (Trap Density)'"
              v-model:value="trapDensity"
              :min="10"
              :max="100"
              :step="5"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>10 个 (简易地牢)</span>
              <span>45 个 (密布机关阵)</span>
              <span>100 个 (致死刀阵迷窟)</span>
            </div>
          </div>

          <!-- 滑块 3: 晶核以太过载 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⚡</span> 晶核以太过载 (Core Overload)
              </span>
              <span class="font-mono text-cyan-400 font-bold">{{ coreAetherOverload.toFixed(1) }} GW</span>
            </div>
            <n-slider id="dungeons-core-aether-overload" name="dungeons-core-aether-overload" v-control-id v-control-label="'晶核以太过载 (Core Overload)'"
              v-model:value="coreAetherOverload"
              :min="1.0"
              :max="10.0"
              :step="0.5"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>1.0 GW (平稳共振)</span>
              <span>5.5 GW (脉冲过载)</span>
              <span>10.0 GW (超临界聚变)</span>
            </div>
          </div>

          <!-- 滑块 4: 全员破韧削能效率 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🛡️</span> 全员破韧削能效率 (Stagger Efficiency)
              </span>
              <span class="font-mono text-emerald-400 font-bold">{{ breakStaggerEfficiency }}%</span>
            </div>
            <n-slider id="dungeons-break-stagger-efficiency" name="dungeons-break-stagger-efficiency" v-control-id v-control-label="'全员破韧削能效率 (Stagger Efficiency)'"
              v-model:value="breakStaggerEfficiency"
              :min="50"
              :max="250"
              :step="10"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>50% (基础攻坚)</span>
              <span>150% (神兵破甲)</span>
              <span>250% (绝对真实破韧)</span>
            </div>
          </div>
        </div>

        <!-- 右侧: 3大地宫绝境断路器 (5 cols) -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-800">
            <span class="text-amber-400 font-bold text-sm">🛡️ 地宫绝境断路器与破限特权</span>
            <n-tag type="warning" size="tiny" round>主动防护特权</n-tag>
          </div>

          <div class="space-y-3">
            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⏳</span> 致死机关时空回溯钟
                </div>
                <div class="text-[11px] text-gray-400">踩中秒杀机关瞬间时间倒流 3 秒，免于团灭</div>
              </div>
              <n-switch id="dungeons-temporal-rewind-chronometer" name="dungeons-temporal-rewind-chronometer" aria-label="致死机关时空回溯钟" v-model:value="temporalRewindChronometer" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛑</span> 狂暴过载安全泄压阀
                </div>
                <div class="text-[11px] text-gray-400">领主狂暴超频时触发柔性泄流，伤害削减 35%</div>
              </div>
              <n-switch id="dungeons-overdrive-release-valve" name="dungeons-overdrive-release-valve" aria-label="狂暴过载安全泄压阀" v-model:value="overdriveReleaseValve" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>👑</span> 全队伤害上限解禁符
                </div>
                <div class="text-[11px] text-gray-400">突破 99999 伤害天花板，单次暴击达 999,999</div>
              </div>
              <n-switch id="dungeons-damage-cap-breaker-talisman" name="dungeons-damage-cap-breaker-talisman" aria-label="全队伤害上限解禁符" v-model:value="damageCapBreakerTalisman" size="small" />
            </div>
          </div>

          <!-- 能效雷达卡 -->
          <div class="p-3 rounded-xl bg-gradient-to-br from-slate-950 to-slate-900 border border-slate-800/80 space-y-2">
            <div class="text-xs font-bold text-rose-300 flex items-center justify-between">
              <span>领主狂暴瘫痪概率</span>
              <span class="font-mono text-emerald-400 font-bold">{{ calculatedStaggerRate.toFixed(1) }}%</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
              <div
                class="bg-gradient-to-r from-rose-500 via-amber-500 to-emerald-400 h-1.5 rounded-full transition-all duration-300"
                :style="{ width: Math.min(calculatedStaggerRate, 100) + '%' }"
              ></div>
            </div>
            <div class="text-[10px] text-gray-400 flex justify-between">
              <span>破防门槛: 70.0%</span>
              <span class="text-amber-300">攻坚稳健度: {{ calculatedStaggerRate > 90 ? '极佳斩杀态' : '稳定破韧' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 实时解算数值仪表盘 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-rose-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">破限爆发期望伤害</div>
          <div class="text-2xl font-black text-rose-400 font-mono mt-1">{{ calculatedBurstDmg.toLocaleString() }} DMG</div>
          <div class="text-[10px] text-rose-300/80 mt-0.5">破限无视防御真实伤害</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-amber-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">领主狂暴瘫痪率</div>
          <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ calculatedStaggerRate.toFixed(1) }}%</div>
          <div class="text-[10px] text-amber-300/80 mt-0.5">韧性耗尽进入虚弱状态</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">机关陷阱拆除胜率</div>
          <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ calculatedTrapDisarmRate.toFixed(1) }}%</div>
          <div class="text-[10px] text-cyan-300/80 mt-0.5">全域安全开辟道路</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">地宫征服者认证位阶</div>
          <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ dungeonConquerorRank }}</div>
          <div class="text-[10px] text-purple-300/80 mt-0.5">全域地下城最高荣誉</div>
        </div>
      </div>

      <!-- 五阶段地宫攻坚推演仿真终端 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-rose-500/30 shadow-2xl space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-rose-400 font-bold text-sm">⚡ 全域高难地宫迷宫攻坚与狂暴破限 {{ guardianStages.length }} 阶段推演终端</span>
            <n-tag type="warning" size="tiny" round>Live Raid Pipeline</n-tag>
          </div>
          <div class="flex items-center gap-2">
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer bg-gradient-to-r from-rose-500 to-amber-600 hover:from-rose-400 hover:to-amber-500 text-slate-950 shadow-md disabled:opacity-50"
              :disabled="isSimulatingGuardian"
              @click="runGuardianSimulation"
            >
              {{ isSimulatingGuardian ? '正在攻坚推演中...' : '▶ 启动全流程地宫攻坚推演' }}
            </button>
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-gray-300 border border-slate-700 transition-all cursor-pointer"
              @click="exportGuardianCertificate"
            >
              📜 导出征服者方案书
            </button>
          </div>
        </div>

        <!-- 5 阶段步进进度 -->
        <div class="grid grid-cols-1 sm:grid-cols-5 gap-2">
          <div
            v-for="(stg, idx) in guardianStages"
            :key="stg.id"
            class="p-2.5 rounded-lg border text-xs transition-all flex flex-col justify-between"
            :class="guardianSimulationStep >= idx + 1
              ? 'bg-rose-950/40 border-rose-500/60 text-rose-300'
              : 'bg-slate-900/60 border-slate-800/80 text-gray-300'"
          >
            <div class="font-bold mb-1 flex items-center gap-1">
              <span>{{ guardianSimulationStep >= idx + 1 ? '✅' : '⏳' }}</span>
              <span>第 {{ idx + 1 }} 阶: {{ stg.title }}</span>
            </div>
            <div class="text-[10px] leading-tight opacity-80">{{ stg.desc }}</div>
          </div>
        </div>

        <!-- 推演日志视窗 -->
        <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-gray-300 max-h-48 overflow-y-auto space-y-1">
          <div v-for="(log, idx) in guardianLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-rose-400 select-none">›</span>
            <span :class="log.color || 'text-gray-300'">{{ log.text }}</span>
          </div>
          <div v-if="guardianLogs.length === 0" class="text-gray-300 italic">
            等待启动推演... 点击上方【启动全流程地宫攻坚推演】按键开始推演。
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 3 Tab 源码展台 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-slate-800 shadow-xl space-y-4">
        <div class="portal-src-head flex items-center justify-between pb-3 border-b border-slate-800">
          <div class="portal-src-title flex items-center gap-2">
            <span class="text-cyan-400 font-bold text-sm">💻 Godot 4.6 LTS 地宫守门狂暴破限实机脚本</span>
            <n-tag type="info" size="tiny" round>RefCounted 核心架构</n-tag>
          </div>
          <div role="tablist" aria-label="地宫守卫脚本切换" class="portal-src-tabs flex gap-2">
            <button role="tab" :aria-selected="activeGuardianScriptTab === st.key"
              v-for="st in guardianScriptTabs"
              :key="st.key"
              type="button"
              class="px-2.5 py-1 rounded-md text-xs font-semibold transition-all cursor-pointer border"
              :class="activeGuardianScriptTab === st.key
                ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold'
                : 'bg-slate-900 text-gray-400 border-slate-800 hover:text-white'"
              @click="activeGuardianScriptTab = st.key"
            >
              {{ st.name }}
            </button>
          </div>
        </div>

        <div class="relative">
          <pre tabindex="0" class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed max-h-96">{{ currentGuardianScriptCode }}</pre>
          <button
            type="button"
            class="absolute top-3 right-3 px-2.5 py-1 rounded bg-slate-800/80 hover:bg-slate-700 text-[11px] text-gray-300 border border-slate-700 cursor-pointer transition-colors"
            @click="copyGuardianScript"
          >
            📋 复制代码
          </button>
        </div>
      </div>
    </div>

    <!-- 全域已收录地下城空间拓扑、密室锁链与迷宫机关工坊 -->
    <div id="secret-chain-studio" class="secret-chain-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-purple-950/20 to-slate-900/95 border border-purple-500/40 shadow-[0_0_40px_rgba(168,85,247,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-purple-500/20 text-purple-300 font-mono text-xs font-bold border border-purple-500/30">
              DUNGEON TOPOLOGY & SECRET CHAIN MECHANISMS
            </span>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
              v2.2.322 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>⛓️</span> 全域已收录地下城空间拓扑、密室锁链与迷宫机关工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供重力石板符文锁链、熔岩潮汐浮岛控制阀、以太隐形光桥与莫比乌斯量子坍缩回廊，支持时空回溯防致死断路器与 Godot 4.6 LTS 底层迷宫拓扑求解器。
          </p>
        </div>
        <div class="studio-action-row flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetSecretChainDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isSecretChainSimulating" @click="runSecretChainSimulation">
            <template #icon><span>⚡</span></template>
            激发机关推演
          </n-button>
          <n-button size="small" round secondary type="warning" @click="exportSecretChainCert">
            <template #icon><span>📜</span></template>
            导出机关方案
          </n-button>
        </div>
      </div>

      <!-- 地宫拓扑机关原型 -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectSecretChainArchetype(archetype.id)" @keydown.space.self.prevent="selectSecretChainArchetype(archetype.id)" :aria-pressed="selectedSecretChainArchetype === archetype.id"
          v-for="archetype in secretChainArchetypes"
          :key="archetype.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedSecretChainArchetype === archetype.id ? 'bg-purple-950/40 border-purple-500 ring-2 ring-purple-500/30' : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectSecretChainArchetype(archetype.id)"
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
              <span>核心锁链机制:</span>
              <span class="text-amber-300 font-mono">{{ archetype.chainMechanism }}</span>
            </div>
            <div class="flex justify-between">
              <span>空间拓扑维度:</span>
              <span class="text-cyan-300 font-mono">{{ archetype.topologyDim }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 四维地宫解谜与机关调控滑块 -->
      <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-4">
        <div class="text-sm font-bold text-white flex items-center justify-between">
          <span class="flex items-center gap-2"><span>🎛️</span> 地宫多维空间深度与机关容错调优</span>
          <span class="text-xs text-purple-400 font-mono">Realtime Topology Matrix</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">迷宫拓扑深度层级 (层):</span>
              <span class="text-purple-400 font-mono font-bold">{{ secretChainDepthLayers }} 层 (纵深迷宫)</span>
            </div>
            <n-slider id="dungeons-secret-chain-depth-layers" name="dungeons-secret-chain-depth-layers" v-control-id v-control-label="'迷宫拓扑深度层级 (层)'" v-model:value="secretChainDepthLayers" :min="3" :max="18" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>3 层 入门洞窟</span>
              <span>9 层 经典圣殿</span>
              <span>18 层 终焉无尽深渊</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">密室机关解密容错时间 (秒):</span>
              <span class="text-cyan-400 font-mono font-bold">{{ secretPuzzleToleranceSec }} 秒 (窗口期)</span>
            </div>
            <n-slider id="dungeons-secret-puzzle-tolerance-sec" name="dungeons-secret-puzzle-tolerance-sec" v-control-id v-control-label="'密室机关解密容错时间 (秒)'" v-model:value="secretPuzzleToleranceSec" :min="5" :max="60" :step="5" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>5s 极速竞速</span>
              <span>25s 沉着破解</span>
              <span>60s 充分容错</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">陷阱致死率对冲阻尼系数:</span>
              <span class="text-amber-400 font-mono font-bold">{{ secretTrapMitigationFactor.toFixed(2) }} (伤害缓冲)</span>
            </div>
            <n-slider id="dungeons-secret-trap-mitigation-factor" name="dungeons-secret-trap-mitigation-factor" v-control-id v-control-label="'陷阱致死率对冲阻尼系数'" v-model:value="secretTrapMitigationFactor" :min="0.20" :max="0.95" :step="0.05" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>0.20 严苛伤害</span>
              <span>0.75 圣盾吸收</span>
              <span>0.95 濒死无敌</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">空间隐秘密道侦测灵敏度 (%):</span>
              <span class="text-emerald-400 font-mono font-bold">{{ secretDetectSensitivity }}% (盗贼感知)</span>
            </div>
            <n-slider id="dungeons-secret-detect-sensitivity" name="dungeons-secret-detect-sensitivity" v-control-id v-control-label="'空间隐秘密道侦测灵敏度 (%)'" v-model:value="secretDetectSensitivity" :min="50" :max="100" :step="5" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>50% 基础直觉</span>
              <span>88% 探宝高手</span>
              <span>100% 洞察万象</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 三大地宫探险特权开关 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">盗贼全队陷阱感知与拆除</div>
            <div class="text-[10px] text-gray-400 mt-0.5">全域尖刺与落穴陷阱直接解除</div>
          </div>
          <n-switch id="dungeons-enable-thief-trap-disarm" name="dungeons-enable-thief-trap-disarm" aria-label="盗贼全队陷阱感知与拆除" v-model:value="enableThiefTrapDisarm" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">密室机关时空回溯保护</div>
            <div class="text-[10px] text-gray-400 mt-0.5">机关触发错误自动倒流 3 秒</div>
          </div>
          <n-switch id="dungeons-enable-temporal-rewind-protection" name="dungeons-enable-temporal-rewind-protection" aria-label="密室机关时空回溯保护" v-model:value="enableTemporalRewindProtection" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">全息迷宫拓扑无盲区罗盘</div>
            <div class="text-[10px] text-gray-400 mt-0.5">透视全层密道与太古宝箱位置</div>
          </div>
          <n-switch id="dungeons-enable-omni-topology-compass" name="dungeons-enable-omni-topology-compass" aria-label="全息迷宫拓扑无盲区罗盘" v-model:value="enableOmniTopologyCompass" size="small" />
        </div>
      </div>

      <!-- 关键实时指标卡片 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">密室通关逃逸成功率</div>
          <div class="text-xl sm:text-2xl font-black text-purple-400 font-mono mt-1">
            {{ secretEscapeSuccessPct }}%
          </div>
          <div class="text-[10px] text-gray-300 mt-0.5">拓扑测地线安全率</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">队伍陷阱致死免除率</div>
          <div class="text-xl sm:text-2xl font-black text-cyan-400 font-mono mt-1">
            {{ trapImmunityPct }}%
          </div>
          <div class="text-[10px] text-gray-300 mt-0.5">断路回溯防护</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">隐秘宝箱完全发掘率</div>
          <div class="text-xl sm:text-2xl font-black text-emerald-400 font-mono mt-1">
            {{ secretChestDiscoveryPct }}%
          </div>
          <div class="text-[10px] text-gray-300 mt-0.5">全域密室探索度</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">探险家认证评级</div>
          <div class="text-sm sm:text-base font-black text-amber-400 font-mono mt-1 truncate">
            {{ secretChainTierBadge }}
          </div>
          <div class="text-[10px] text-gray-300 mt-0.5">太古空间拓扑</div>
        </div>
      </div>

      <!-- 沙盘推演日志与进度 -->
      <div v-if="isSecretChainSimulating || secretChainLogs.length > 0" class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between text-xs">
          <span class="text-gray-300 font-bold flex items-center gap-2">
            <span>🔄</span> 地下城拓扑与密室机关沙盘进程: {{ secretChainSimStep }}
          </span>
          <span class="text-purple-400 font-mono font-bold">{{ secretChainSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="secretChainSimProgress"
          :indicator-placement="'inside'"
          processing
          status="success"
        />
        <div class="max-h-36 overflow-y-auto space-y-1 font-mono text-[11px] text-gray-400 pt-2 border-t border-slate-900">
          <div v-for="(log, idx) in secretChainLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-purple-500">›</span>
            <span :class="idx === secretChainLogs.length - 1 ? 'text-purple-300 font-bold' : 'text-gray-400'">{{ log }}</span>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="p-5 rounded-xl bg-slate-950/90 border border-slate-800 space-y-4">
        <div class="flex flex-col xl:flex-row xl:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="flex flex-wrap items-center gap-2 min-w-0">
            <span class="shrink-0 whitespace-nowrap px-2 py-0.5 rounded bg-purple-500/20 text-purple-300 text-xs font-mono font-bold">GODOT 4.6 LTS</span>
            <h3 class="text-sm font-bold text-white min-w-0">地宫多维空间拓扑与机关连锁解析引擎源码展台</h3>
          </div>
          <div class="flex flex-wrap items-center gap-2 min-w-0 max-w-full">
            <div tabindex="0" role="tablist" aria-label="密室机关脚本切换" class="flex bg-slate-900 rounded-lg p-0.5 border border-slate-800 overflow-x-auto max-w-full min-w-0">
              <button role="tab" :aria-selected="activeSecretChainScriptTab === 'solver'"
                type="button"
                class="shrink-0 whitespace-nowrap px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeSecretChainScriptTab === 'solver' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeSecretChainScriptTab = 'solver'"
              >
                拓扑锁链解析器
              </button>
              <button role="tab" :aria-selected="activeSecretChainScriptTab === 'puzzle'"
                type="button"
                class="shrink-0 whitespace-nowrap px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeSecretChainScriptTab === 'puzzle' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeSecretChainScriptTab = 'puzzle'"
              >
                符文重力石板
              </button>
              <button role="tab" :aria-selected="activeSecretChainScriptTab === 'rewind'"
                type="button"
                class="shrink-0 whitespace-nowrap px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeSecretChainScriptTab === 'rewind' ? 'bg-purple-500/20 text-purple-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeSecretChainScriptTab = 'rewind'"
              >
                时空断路回溯
              </button>
            </div>
            <n-button class="dungeon-copy-secret" size="small" round secondary type="info" @click="copySecretChainScript">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-purple-300 overflow-x-auto leading-relaxed max-h-[460px]">{{ currentSecretChainScriptCode }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { vControlLabel } from '@/vble/utils/controlLabel'
import { vControlId } from '@/vble/utils/controlId'
import { ref, computed, watch, onMounted, onUnmounted, nextTick } from 'vue'

let isComponentUnmounted = false
const trackedTimeouts = new Set<ReturnType<typeof setTimeout>>()
const scheduleTimeout = (fn: () => void, ms: number) => {
  const id = setTimeout(() => {
    trackedTimeouts.delete(id)
    if (!isComponentUnmounted) fn()
  }, ms)
  trackedTimeouts.add(id)
  return id
}
const waitMs = (ms: number) => new Promise<boolean>((resolve) => {
  const id = setTimeout(() => {
    trackedTimeouts.delete(id)
    resolve(!isComponentUnmounted)
  }, ms)
  trackedTimeouts.add(id)
})
let secretChainInterval: ReturnType<typeof setInterval> | null = null
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'
import { useMessage, type InputInst } from 'naive-ui'
import { useGameStore } from '../stores/gameStore'
import { dungeonProgression } from '../config/dungeonProgression'
import { usePagination } from '@/composables/usePagination'
import '@/vble/styles/core-interactions.css'

const message = useMessage()

const scrollToLabyrinthStudio = () => {
  const el = document.getElementById('dungeon-labyrinth-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const scrollToSecretPassageStudio = () => {
  const el = document.getElementById('secret-passage-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const scrollToGuardianBreakerStudio = () => {
  const el = document.getElementById('guardian-breaker-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const scrollToDimensionStudio = () => {
  const el = document.getElementById('dimension-rift-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const gameStore = useGameStore()
const { width } = useWindowSize()
const isMobile = computed(() => width.value < 640)

const dungeons = computed(() => gameStore.db.maps || [])
const selectedTier = ref('all')
const searchQuery = ref('')
const searchInput = ref<InputInst | null>(null)
const tierFilters = ref<HTMLElement | null>(null)

// 空结果恢复只回到原筛选器，不清除用户当前的组合条件。
const focusTierFilter = () => {
  tierFilters.value?.querySelector<HTMLButtonElement>('[aria-pressed="true"]')?.focus()
}

const tiers = [
  { id: 'all', name: '全部地貌维度' },
  { id: 'overworld', name: '地表层' },
  { id: 'sky', name: '苍穹与宇宙层' },
  { id: 'ocean', name: '深海与海沟层' },
  { id: 'hell', name: '地狱与冥界层' },
  { id: 'void', name: '终局虚无层' }
]

const countByTier = (tierId: string) => {
  if (tierId === 'all') return dungeons.value.length
  return dungeons.value.filter((d: any) => {
    const t = (d.tier || d.type || '').toLowerCase()
    if (tierId === 'overworld') return t.includes('地表') || t.includes('overworld') || t.includes('主线序章')
    if (tierId === 'sky') return t.includes('苍穹') || t.includes('宇宙') || t.includes('sky')
    if (tierId === 'ocean') return t.includes('海') || t.includes('ocean')
    if (tierId === 'hell') return t.includes('地狱') || t.includes('冥界') || t.includes('hell')
    if (tierId === 'void') return t.includes('虚无') || t.includes('void') || t.includes('终极地下城')
    return false
  }).length
}

const filteredDungeons = computed(() => {
  let list = dungeons.value
  if (selectedTier.value !== 'all') {
    list = list.filter((d: any) => {
      const t = (d.tier || d.type || '').toLowerCase()
      if (selectedTier.value === 'overworld') return t.includes('地表') || t.includes('overworld') || t.includes('主线序章')
      if (selectedTier.value === 'sky') return t.includes('苍穹') || t.includes('宇宙') || t.includes('sky')
      if (selectedTier.value === 'ocean') return t.includes('海') || t.includes('ocean')
      if (selectedTier.value === 'hell') return t.includes('地狱') || t.includes('冥界') || t.includes('hell')
      if (selectedTier.value === 'void') return t.includes('虚无') || t.includes('void') || t.includes('终极地下城')
      return false
    })
  }
  if (searchQuery.value.trim()) {
    const q = searchQuery.value.toLowerCase().trim()
    list = list.filter((d: any) =>
      d.name?.toLowerCase().includes(q) ||
      d.desc?.toLowerCase().includes(q) ||
      d.features?.toLowerCase().includes(q) ||
      d.monsters?.toLowerCase().includes(q) ||
      d.mechanics?.toLowerCase().includes(q)
    )
  }
  return list
})

const {
  currentPage,
  pageSize,
  total,
  paginatedList,
  resetPage,
  handlePageChange,
  handlePageSizeChange
} = usePagination(filteredDungeons, { pageSize: 6 })

watch([selectedTier, searchQuery], () => {
  resetPage()
})

const resetDungeonFilters = async () => {
  selectedTier.value = 'all'
  searchQuery.value = ''
  resetPage()
  await nextTick()
  searchInput.value?.focus()
}

const getTierTagType = (tier: string) => {
  if (!tier) return 'default'
  const t = tier.toLowerCase()
  if (t.includes('苍穹') || t.includes('宇宙')) return 'warning'
  if (t.includes('海')) return 'info'
  if (t.includes('地狱') || t.includes('冥界')) return 'error'
  if (t.includes('虚无')) return 'primary'
  return 'success'
}

// ==========================================
// 🌌 多元宇宙深渊迷宫与战争迷雾工坊系统
// ==========================================
interface DungeonTile {
  type: 'wall' | 'floor' | 'trap' | 'chest' | 'switch' | 'portal' | 'hazard' | 'boss'
  name: string
  revealed: boolean
  collected?: boolean
  triggered?: boolean
  description?: string
}

interface DungeonPresetConfig {
  id: string
  name: string
  icon: string
  tagType: 'primary' | 'info' | 'warning' | 'error' | 'success'
  difficulty: string
  mechanicDetail: string
  envParam: { name: string; value: string | number; unit?: string }
  start: [number, number]
  layout: string[]
}

const dungeonPresets: DungeonPresetConfig[] = [
  {
    id: 'void_castle',
    name: '次元裂隙·虚无之城核心',
    icon: '🌌',
    tagType: 'primary',
    difficulty: 'Lv.70+ 终焉极难',
    mechanicDetail: '虚空重力坍缩与虚无黑洞视界：误踩黑洞陷阱将损失 2500 点真实 HP；触碰中央时空核心机关解除封印，方能开启终焉跃迁门。',
    envParam: { name: '虚空重力极化率', value: '184.5', unit: 'G-Flux' },
    start: [5, 0],
    layout: [
      '#.C.BP',
      '..#...',
      'T#S#T.',
      '....#.',
      '#T#.C.',
      '..#.C.'
    ]
  },
  {
    id: 'sunken_walse',
    name: '沉没的沃尔斯水之塔',
    icon: '🌊',
    tagType: 'info',
    difficulty: 'Lv.45+ 水下竞速',
    mechanicDetail: '水下高压缺氧环境：总计 420 秒氧气储备，每移动 1 步消耗 15 秒！必须在氧气耗尽前捞取失落的水晶碎片并激活排水闸门。',
    envParam: { name: '水下氧气余量', value: 420, unit: '秒' },
    start: [5, 1],
    layout: [
      '#C..SP',
      '..##..',
      '.C.T#.',
      '#..#..',
      'T.#.C.',
      '.#....'
    ]
  },
  {
    id: 'fork_tower',
    name: '双生分歧之塔 (魔与力)',
    icon: '🏛️',
    tagType: 'warning',
    difficulty: 'Lv.55+ 双生制约',
    mechanicDetail: '以太与力量双生相位：左翼物理禁制（魔法反制 100% 伤害），右翼禁魔结界（禁用以太吟唱）。踩下以太交错机关均衡两极能量方可撤离。',
    envParam: { name: '两极偏振状态', value: '双塔共鸣 均衡', unit: '' },
    start: [5, 2],
    layout: [
      'P.S.C#',
      '.#.#..',
      'C..#T.',
      '#T...#',
      '..#.#C',
      '..S...'
    ]
  },
  {
    id: 'north_cave',
    name: '极北玄冰洞窟 (深层)',
    icon: '🏔️',
    tagType: 'success',
    difficulty: 'Lv.50+ 永冻冰穴',
    mechanicDetail: '永冻绝对零度与冰裂陷阱：洞窟遍布冰锥坍塌区与氏族石刻，开启风水师浮空可无视冰面阻滑，探明古代玄冰晶核。',
    envParam: { name: '永冻严寒度', value: '-85.4', unit: '°C' },
    start: [5, 0],
    layout: [
      '#C..SP',
      '..T#..',
      '#...C.',
      '.#T.#.',
      'C...T.',
      '..#...'
    ]
  }
]

const selectedDungeonId = ref('void_castle')
const selectedDungeonPreset = computed(() => {
  return dungeonPresets.find(p => p.id === selectedDungeonId.value) || dungeonPresets[0]
})

const playerPos = ref({ r: 5, c: 0 })
const dungeonGrid = ref<DungeonTile[][]>([])
const revealedAll = ref(false)
const playerHp = ref(9999)
const stepCount = ref(0)
const floatDuration = ref(0)
const scoutActive = ref(false)
const portalUnlocked = ref(false)

interface DungeonLogItem {
  time: string
  text: string
  type: 'info' | 'warn' | 'success' | 'danger'
}
const dungeonLogs = ref<DungeonLogItem[]>([])

const playerIcon = computed(() => {
  if (selectedDungeonId.value === 'sunken_walse') return '🤿'
  if (selectedDungeonId.value === 'fork_tower') return '🧙‍♂️'
  if (selectedDungeonId.value === 'north_cave') return '🧗‍♂️'
  return '🚶‍♂️'
})

const addLog = (text: string, type: 'info' | 'warn' | 'success' | 'danger' = 'info') => {
  const d = new Date()
  const time = `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}:${String(d.getSeconds()).padStart(2, '0')}`
  dungeonLogs.value.unshift({ time, text, type })
  if (dungeonLogs.value.length > 40) {
    dungeonLogs.value.pop()
  }
}

const totalChests = computed(() => {
  let count = 0
  for (const row of dungeonGrid.value) {
    for (const t of row) {
      if (t.type === 'chest') count++
    }
  }
  return count
})

const collectedChests = computed(() => {
  let count = 0
  for (const row of dungeonGrid.value) {
    for (const t of row) {
      if (t.type === 'chest' && t.collected) count++
    }
  }
  return count
})

const explorationRate = computed(() => {
  let total = 0
  let revealed = 0
  for (const row of dungeonGrid.value) {
    for (const t of row) {
      total++
      if (t.revealed) revealed++
    }
  }
  if (!total) return 0
  return Math.round((revealed / total) * 100)
})

const initDungeonGrid = () => {
  const preset = selectedDungeonPreset.value
  playerPos.value = { r: preset.start[0], c: preset.start[1] }
  playerHp.value = 9999
  stepCount.value = 0
  floatDuration.value = 0
  scoutActive.value = false
  portalUnlocked.value = false
  revealedAll.value = false

  if (preset.id === 'sunken_walse') {
    preset.envParam.value = 420
  }

  const grid: DungeonTile[][] = []
  for (let r = 0; r < 6; r++) {
    const row: DungeonTile[] = []
    const line = preset.layout[r] || '......'
    for (let c = 0; c < 6; c++) {
      const char = line[c] || '.'
      let type: DungeonTile['type'] = 'floor'
      let name = '以太通道'
      let description = '平整的地下石板路径'

      if (char === '#') {
        type = 'wall'
        name = '坚实岩壁'
        description = '不可通行的重力魔导石壁'
      } else if (char === 'T') {
        type = 'trap'
        name = '落穴陷阱'
        description = '致命的地底落穴与裂隙'
      } else if (char === 'C') {
        type = 'chest'
        name = '秘宝神箱'
        description = '散发远古微光的远古神兵宝箱'
      } else if (char === 'S') {
        type = 'switch'
        name = '以太解禁核心'
        description = '解除终焉封印的古代机关晶核'
      } else if (char === 'P') {
        type = 'portal'
        name = '次元传送跃迁门'
        description = '通往下一未知深渊的传送大门'
      } else if (char === 'B') {
        type = 'boss'
        name = '深渊守门恶魔'
        description = '潜伏在通往出口咽喉要道的深渊守卫'
      }

      row.push({
        type,
        name,
        revealed: false,
        collected: false,
        triggered: false,
        description
      })
    }
    grid.push(row)
  }

  dungeonGrid.value = grid
  revealAround(playerPos.value.r, playerPos.value.c)
  addLog(`已进入【${preset.name}】；初始坐标 (${playerPos.value.r}, ${playerPos.value.c})，请留意环境极限制约！`, 'info')
}

const revealAround = (r: number, c: number, radius = 1) => {
  for (let dr = -radius; dr <= radius; dr++) {
    for (let dc = -radius; dc <= radius; dc++) {
      const nr = r + dr
      const nc = c + dc
      if (nr >= 0 && nr < 6 && nc >= 0 && nc < 6) {
        dungeonGrid.value[nr][nc].revealed = true
      }
    }
  }
}

const switchDungeonPreset = (id: string) => {
  selectedDungeonId.value = id
  initDungeonGrid()
}

const resetDungeon = () => {
  initDungeonGrid()
  addLog('已重新重置当前地宫层级与战争迷雾！', 'info')
}

const movePlayer = (dr: number, dc: number) => {
  const nr = playerPos.value.r + dr
  const nc = playerPos.value.c + dc

  if (nr < 0 || nr >= 6 || nc < 0 || nc >= 6) {
    addLog('已触及地宫空间外壁边缘，无法继续前进！', 'warn')
    return
  }

  const targetTile = dungeonGrid.value[nr][nc]
  if (targetTile.type === 'wall') {
    addLog(`前方是【${targetTile.name}】，无法通行！`, 'warn')
    return
  }

  // 移动成功
  playerPos.value = { r: nr, c: nc }
  stepCount.value++
  revealAround(nr, nc)

  if (floatDuration.value > 0) {
    floatDuration.value--
    if (floatDuration.value === 0) {
      addLog('🪶 风水师浮空术效果已结束，全员重新脚踏实地。', 'info')
    }
  }

  // 环境参数损耗 (如沉没沃尔斯塔氧气消耗)
  if (selectedDungeonId.value === 'sunken_walse') {
    const curO2 = Number(selectedDungeonPreset.value.envParam.value) || 0
    const newO2 = Math.max(0, curO2 - 15)
    selectedDungeonPreset.value.envParam.value = newO2
    if (newO2 <= 60 && newO2 > 0) {
      addLog(`⚠️ 水下氧气告急！仅剩 ${newO2} 秒，请迅速寻找出口或补给！`, 'danger')
    } else if (newO2 === 0) {
      playerHp.value = Math.max(1, playerHp.value - 1200)
      addLog('💀 氧气彻底耗尽！全员承受水下无氧窒息剧痛 (-1200 HP)！', 'danger')
    }
  }

  // 地块交互触发
  if (targetTile.type === 'trap' && !targetTile.triggered) {
    if (floatDuration.value > 0) {
      addLog(`🪶 浮空状态生效中！敏捷滑过【${targetTile.name}】，完全免除陷阱伤害！`, 'success')
    } else {
      targetTile.triggered = true
      const dmg = 2500
      playerHp.value = Math.max(1, playerHp.value - dmg)
      addLog(`💥 触发了【${targetTile.name}】！地面塌陷受到 -${dmg} 真实物理伤害！`, 'danger')
    }
  } else if (targetTile.type === 'chest' && !targetTile.collected) {
    targetTile.collected = true
    const rewards = ['圣剑·王者之剑 (Excalibur)', '诸神黄昏 (Ragnarok)', '以太特酿药水 ×3', '龙之逆鳞 ×1', '源氏之铠 (Genji Armor)']
    const reward = rewards[Math.floor(Math.random() * rewards.length)]
    addLog(`🎁 开启了【${targetTile.name}】！搜获绝版神器：${reward}！`, 'success')
  } else if (targetTile.type === 'switch' && !targetTile.triggered) {
    targetTile.triggered = true
    portalUnlocked.value = true
    addLog(`✨ 成功启动【${targetTile.name}】！古老机械轰鸣转动，终焉传送门禁已解除封印！`, 'success')
  } else if (targetTile.type === 'boss') {
    addLog(`👹 遭遇【${targetTile.name}】！深渊邪神散发强烈以太风暴 (-1000 HP)，守卫已被击溃！`, 'danger')
    playerHp.value = Math.max(1, playerHp.value - 1000)
    targetTile.type = 'floor'
  } else if (targetTile.type === 'portal') {
    if (portalUnlocked.value) {
      addLog('🎉 恭喜！全队成功踏入【次元传送跃迁门】，成功通关本层深渊密境！', 'success')
    } else {
      addLog('🔒 传送门处于绝对封印状态！必须先踩下场景内的以太解禁核心！', 'warn')
    }
  }
}

const tryMoveTo = (r: number, c: number) => {
  const dr = r - playerPos.value.r
  const dc = c - playerPos.value.c
  if (Math.abs(dr) + Math.abs(dc) === 1) {
    movePlayer(dr, dc)
  }
}

const castThiefScout = () => {
  scoutActive.value = true
  revealAround(playerPos.value.r, playerPos.value.c, 2)
  for (const row of dungeonGrid.value) {
    for (const t of row) {
      if (t.type === 'chest' || t.type === 'switch' || t.type === 'portal') {
        t.revealed = true
      }
    }
  }
  addLog('👁️ 盗贼【敏锐鹰眼】发动！全图宝箱、机关核心与传送门方位已全息标记！', 'info')
}

const castFloatWalk = () => {
  floatDuration.value = 6
  addLog('🪶 风水师【全息浮空】发动！全员身披以太羽翼，未来 6 步内免疫一切陷阱与落穴！', 'success')
}

const getTileClass = (tile: DungeonTile, r: number, c: number) => {
  if (!tile.revealed && !revealedAll.value) {
    return 'bg-slate-950 border-slate-900 cursor-not-allowed text-slate-700'
  }
  if (playerPos.value.r === r && playerPos.value.c === c) {
    return 'bg-cyan-950/80 border-cyan-400 shadow-md shadow-cyan-500/40 text-cyan-200 font-black ring-2 ring-cyan-400/50'
  }
  if (tile.type === 'wall') {
    return 'bg-slate-900 border-slate-800 text-slate-600 cursor-not-allowed opacity-80'
  }
  if (tile.type === 'portal') {
    return portalUnlocked.value
      ? 'bg-purple-900/60 border-purple-400 text-purple-200 hover:scale-105 cursor-pointer shadow-lg shadow-purple-500/40 animate-pulse'
      : 'bg-slate-900 border-purple-900/50 text-purple-400 cursor-pointer'
  }
  if (tile.type === 'switch') {
    return tile.triggered
      ? 'bg-emerald-950/60 border-emerald-500 text-emerald-300'
      : 'bg-amber-950/60 border-amber-500 text-amber-300 hover:scale-105 cursor-pointer'
  }
  if (tile.type === 'chest') {
    return tile.collected
      ? 'bg-slate-900 border-slate-800 text-gray-500 opacity-60'
      : 'bg-amber-900/50 border-amber-400 text-amber-300 hover:scale-105 cursor-pointer animate-pulse'
  }
  if (tile.type === 'trap') {
    return tile.triggered
      ? 'bg-rose-950/80 border-rose-600 text-rose-400'
      : 'bg-slate-900/60 border-slate-800 text-slate-400 hover:bg-slate-800 cursor-pointer'
  }
  if (tile.type === 'boss') {
    return 'bg-red-950/70 border-red-500 text-red-400 hover:scale-105 cursor-pointer'
  }
  return 'bg-slate-900/50 border-slate-800/80 text-gray-400 hover:bg-slate-850 hover:border-slate-700 cursor-pointer'
}

const getTileSymbol = (tile: DungeonTile) => {
  if (tile.type === 'wall') return '🧱'
  if (tile.type === 'portal') return '🌀'
  if (tile.type === 'switch') return tile.triggered ? '🔘' : '💎'
  if (tile.type === 'chest') return tile.collected ? '📦' : '🎁'
  if (tile.type === 'trap') return tile.triggered ? '🕳️' : '·'
  if (tile.type === 'boss') return '👹'
  return '·'
}

const getTileTooltip = (tile: DungeonTile, r: number, c: number) => {
  if (!tile.revealed && !revealedAll.value) return `未知迷雾区域 (${r}, ${c})`
  if (playerPos.value.r === r && playerPos.value.c === c) return `当前探险队所在位置 (${r}, ${c})`
  return `${tile.name} (${r}, ${c}): ${tile.description}`
}

const getLogClass = (type: string) => {
  if (type === 'danger') return 'border-rose-500 bg-rose-950/20 text-rose-300'
  if (type === 'warn') return 'border-amber-500 bg-amber-950/20 text-amber-300'
  if (type === 'success') return 'border-emerald-500 bg-emerald-950/20 text-emerald-300'
  return 'border-cyan-500 bg-cyan-950/20 text-cyan-300'
}

const handleKeydown = (e: KeyboardEvent) => {
  const target = e.target
  if (gameStore.isDetailModalOpen) return
  if (target instanceof Element && target.closest('input, select, textarea, [contenteditable="true"], [role="combobox"], [role="slider"], [role="listbox"], [role="dialog"], [role="radiogroup"], .n-base-selection')) return
  if (e.ctrlKey || e.metaKey || e.altKey || e.defaultPrevented) return
  const fromMap = target instanceof Element && !!target.closest('.dungeon-tile')
  if (fromMap && ['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'KeyW', 'KeyA', 'KeyS', 'KeyD'].includes(e.code)) {
    void nextTick(() => {
      const map = (target as Element).closest('.dungeon-map-grid')
      const tiles = map?.querySelectorAll<HTMLElement>('.dungeon-tile')
      const columns = dungeonGrid.value[0]?.length || 0
      tiles?.[playerPos.value.r * columns + playerPos.value.c]?.focus({ preventScroll: true })
    })
  }
  if (['ArrowUp', 'KeyW'].includes(e.code)) {
    e.preventDefault()
    movePlayer(-1, 0)
  } else if (['ArrowDown', 'KeyS'].includes(e.code)) {
    e.preventDefault()
    movePlayer(1, 0)
  } else if (['ArrowLeft', 'KeyA'].includes(e.code)) {
    e.preventDefault()
    movePlayer(0, -1)
  } else if (['ArrowRight', 'KeyD'].includes(e.code)) {
    e.preventDefault()
    movePlayer(0, 1)
  }
}

onMounted(() => {
  initDungeonGrid()
  window.addEventListener('keydown', handleKeydown)
})

onUnmounted(() => {
  isComponentUnmounted = true
  window.removeEventListener('keydown', handleKeydown)
  if (secretChainInterval) {
    clearInterval(secretChainInterval)
    secretChainInterval = null
  }
  trackedTimeouts.forEach((id) => clearTimeout(id))
  trackedTimeouts.clear()
})

const activeDungeonGdTab = ref<'generator' | 'resolver' | 'puzzle'>('puzzle')

const exportDungeonSurveyReport = () => {
  const p = selectedDungeonPreset.value
  const ts = new Date().toISOString()
  const certId = `CERT-DUNGEON-${Date.now().toString(36).toUpperCase()}`
  const content = `================================================================================
《光之战士：时空裂隙》(VBLE) 全域地貌拓扑与深渊迷宫勘探认证方案书
================================================================================
凭证编号: ${certId}
时间截记: ${ts}
推演版本: VBLE Dungeon & Spatial Topology Matrix v2.2.256
引擎标准: Godot 4.6 LTS Dungeon Topology & Maze Generator Architecture

【当前勘探地宫概况】
- 目标地质区域: ${p.name} (${p.id})
- 勘探危险层级: ${p.difficulty}
- 核心极限制约: ${p.mechanicDetail}
- 实时环境指标: ${p.envParam.name} = ${p.envParam.value} ${p.envParam.unit || ''}

【实机探索进度指标】
- 迷雾驱散率: ${explorationRate.value}%
- 搜获宝箱数: ${collectedChests.value} / ${totalChests.value} 个
- 当前队伍生命: ${playerHp.value} / 9999 HP
- 累计移动步数: ${stepCount.value} 步
- 浮空状态步数: ${floatDuration.value} 步
- 终焉门禁状态: ${portalUnlocked.value ? '已解锁' : '未解锁'}

================================================================================
数字校验哈希: SHA256-${Math.random().toString(36).substring(2, 10)}${Math.random().toString(36).substring(2, 10)}
================================================================================`

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `dungeon_topology_survey_${p.id}_v2.2.256.txt`
  a.click()
  URL.revokeObjectURL(url)
  message.success(`已导出地质勘探方案书: ${p.name}`)
}

const gdDungeonGeneratorCode = `# ==============================================================================
# DungeonMazeGenerator - 动态迷宫拓扑生成与战争迷雾遮罩内核
# 文件路径: res://scripts/core/dungeon_maze_generator.gd
# 架构定位: 管理 6x6~12x12 声明式地质网格、曼哈顿视距驱散与环境制约持久化
# ==============================================================================
class_name DungeonMazeGenerator
extends Node

signal fog_updated(uncovered_count: int, total_tiles: int)
signal hazard_triggered(hazard_type: String, damage_amount: int)

@export var maze_size: Vector2i = Vector2i(6, 6)
@export var sight_radius: int = 1

var fog_matrix: Array = []
var is_floating: bool = false
var oxygen_remaining: float = 420.0

func explore_tile(pos: Vector2i, has_float_buff: bool) -> Dictionary:
	var result = {"safe": true, "event": "none", "damage": 0}
	is_floating = has_float_buff

	# 曼哈顿视野动态驱散
	for dx in range(-sight_radius, sight_radius + 1):
		for dy in range(-sight_radius, sight_radius + 1):
			var nx = pos.x + dx
			var ny = pos.y + dy
			if nx >= 0 and nx < maze_size.x and ny >= 0 and ny < maze_size.y:
				fog_matrix[nx][ny] = true

	emit_signal("fog_updated", count_revealed(), maze_size.x * maze_size.y)
	return result

func check_hazard_immunity(hazard_type: String) -> bool:
	if is_floating and hazard_type in ["pitfall", "lava_marsh", "spike"]:
		return true # 浮空状态完美规避地面致伤机制
	return false

func count_revealed() -> int:
	var count: int = 0
	for row in fog_matrix:
		for cell in row:
			if cell:
				count += 1
	return count
`

const gdDungeonResolverCode = `# ==============================================================================
# ProceduralLabyrinthResolver - 地宫迷宫自律程序解算与 A* 寻路调度器
# 文件路径: res://scripts/core/procedural_labyrinth_resolver.gd
# 架构定位: 动态生成地质拓扑网格、计算最短解密路径与环境落穴避障
# ==============================================================================
class_name ProceduralLabyrinthResolver
extends RefCounted

signal path_calculated(waypoints: Array[Vector2i], total_cost: float)
signal hazard_mitigated(tile_pos: Vector2i, hazard_name: String)

static func solve_shortest_path(grid_layout: Array, start_pos: Vector2i, target_pos: Vector2i) -> Dictionary:
	var astar := AStar2D.new()
	var height: int = grid_layout.size()
	var width: int = grid_layout[0].length() if height > 0 else 0

	for r in range(height):
		for c in range(width):
			var idx: int = r * width + c
			astar.add_point(idx, Vector2(c, r))

	var start_idx: int = start_pos.y * width + start_pos.x
	var target_idx: int = target_pos.y * width + target_pos.x
	var path_points: PackedVector2Array = astar.get_point_path(start_idx, target_idx)

	return {
		"path_length": path_points.size(),
		"is_reachable": path_points.size() > 0,
		"timestamp": Time.get_datetime_string_from_system()
	}
`

const copyDungeonGdCode = () => {
  const code = activeDungeonGdTab.value === 'generator' 
    ? gdDungeonGeneratorCode 
    : activeDungeonGdTab.value === 'resolver' 
      ? gdDungeonResolverCode 
      : gdDungeonPuzzleCode
  const filename = activeDungeonGdTab.value === 'generator' 
    ? 'dungeon_maze_generator.gd' 
    : activeDungeonGdTab.value === 'resolver' 
      ? 'procedural_labyrinth_resolver.gd' 
      : 'dungeon_secret_puzzle_mechanisms.gd'
  navigator.clipboard.writeText(code).then(() => {
    message.success(`${filename} 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ================= 专区: 全域秘境机关解密、隐秘通道与多维宝箱推演工坊 (v2.2.267) =================
interface SanctuaryItem {
  id: string
  name: string
  icon: string
  tier: string
  dangerLevel: string
  description: string
  gimmick: string
  clue: string
  chestName: string
  safeLeverSequence: boolean[]
}

const sanctuaryList: SanctuaryItem[] = [
  {
    id: 'pyramid_moore',
    name: '穆亚大金字塔 (Pyramid of Moore)',
    icon: '🔺',
    tier: '太古神殿 (EX)',
    dangerLevel: '极度危险',
    description: '隐藏于穆亚大森林深处的太古石板金字塔，机关重重，遍布穿墙暗道、流沙与毒蛇落穴。',
    gimmick: '隐形悬空石板桥 + 阿斯皮尔吸魔石像 + 毒蛇穿刺陷阱',
    clue: '拉起拉杆 #1 与 #3，推下拉杆 #2，最后拉起 #4，即可使隐形桥石化显形',
    chestName: '太古第一石板之匣 (Cursed Tablet Box)',
    safeLeverSequence: [true, false, true, true]
  },
  {
    id: 'kuza_sealed',
    name: '封印之城库扎 (Sealed Castle Kuza)',
    icon: '🏰',
    tier: '神兵祭坛 (SSS)',
    dangerLevel: '超维禁地',
    description: '太古封印神兵的供奉圣殿，由古代石化盾龙守卫，地下三层拥有绝对反重力深井。',
    gimmick: '盾龙石化反击 + 太古神兵封印锁柱 + 反物质吸光井',
    clue: '四拉杆必须依照【偶数推下，奇数拉起】解除神兵石化力场',
    chestName: '太古神兵封印石 (Ancient Sealed Stone)',
    safeLeverSequence: [true, false, true, false]
  },
  {
    id: 'fork_tower',
    name: '双子分歧之塔 (Fork Tower)',
    icon: '🗼',
    tier: '魔武双极 (EX+)',
    dangerLevel: '法则惩戒',
    description: '撕裂空间的魔导之塔。左侧力量之塔禁止一切魔法，右侧魔法之塔禁止一切物理平砍。',
    gimmick: '法则禁制结界 + 违者即死神圣反噬 + 双核同步破封',
    clue: '全员分队进入后，四拉杆必须全部推向【上方位】以平衡魔武力场',
    chestName: '究极白魔法【神圣】与究极黑魔法【核爆】宝匣',
    safeLeverSequence: [true, true, true, true]
  },
  {
    id: 'void_rift',
    name: '次元狭缝深渊回廊 (Void Rift Corridor)',
    icon: '🌌',
    tier: '终焉深渊 (MAX)',
    dangerLevel: '秒杀级灾厄',
    description: '时空裂隙深处的错位迷宫，空间连续性断裂，逆向传送门与伪装的神龙宝箱交错并存。',
    gimmick: '逆向维度法阵 + 水晶隐形暗道 + 隐藏神龙开盖大海啸',
    clue: '盗贼秘宝之眼可透视假箱裂隙，拉杆序列按【下、上、下、上】解除传送死循环',
    chestName: '真·诸神黄昏神剑宝箱 (神龙守护)',
    safeLeverSequence: [false, true, false, true]
  }
]

const selectedSanctuaryId = ref('pyramid_moore')
const currentSanctuary = computed(() => {
  return sanctuaryList.find(s => s.id === selectedSanctuaryId.value) || sanctuaryList[0]
})

const isSecretEyeActive = ref(true)
const isLightStepActive = ref(true)
const levers = ref<boolean[]>([true, false, true, true])
const secretPassageFound = ref(true)
const chestOpened = ref(false)
const chestPurityPercent = ref(95)
const chestRewardIcon = ref('💎')
const chestOpenResultText = ref('未开启：经盗贼透视排查，箱内散发纯正太古以太辉光，非宝箱怪伪装。')

const isGateUnlocked = computed(() => {
  const target = currentSanctuary.value.safeLeverSequence
  return levers.value.every((val, idx) => val === target[idx])
})

const puzzleLogs = ref<string[]>([
  '【T+0.0s】进入穆亚大金字塔：全员处于【盗贼秘宝之眼】与【风水士轻足术】防护态。',
  '【T+0.8s】暗壁缝隙排查：发现金字塔二层右侧隐秘暗道，成功绕开毒蛇落穴陷阱！',
  '【T+1.5s】拉杆机关就绪：四联动机关已对齐 [上, 下, 上, 上]，封印石门轰然开启！'
])

const onSanctuaryChanged = () => {
  const s = currentSanctuary.value
  levers.value = [...s.safeLeverSequence]
  secretPassageFound.value = isSecretEyeActive.value
  chestOpened.value = false
  chestPurityPercent.value = s.id === 'void_rift' ? 65 : 95
  chestOpenResultText.value = `切换至【${s.name}】：已加载太古拓扑数据与机关位点。`
  puzzleLogs.value.unshift(`[秘境切换] 队伍进入【${s.name}】(${s.tier})，核心机制: ${s.gimmick}`)
  message.info(`已切换至【${s.name}】！`)
}

const toggleLever = (index: number) => {
  levers.value[index] = !levers.value[index]
  const stateStr = levers.value[index] ? '拉起' : '推下'
  puzzleLogs.value.unshift(`[拉杆操作] 探险者将拉杆 #${index + 1} 拨动为【${stateStr}】。`)
  if (isGateUnlocked.value) {
    puzzleLogs.value.unshift('【🔓 机关解锁】四联动机关完全吻合太古律令！封印大门轰鸣滑开！')
    message.success('🎉 封印大门已成功解锁！')
  }
}

const toggleSecretEye = () => {
  isSecretEyeActive.value = !isSecretEyeActive.value
  if (isSecretEyeActive.value) {
    secretPassageFound.value = true
    puzzleLogs.value.unshift('[盗贼特质] 秘宝之眼激活：全域隐秘暗道与假墙轮廓高亮显化！')
    message.success('已开启盗贼秘宝之眼！隐秘暗道全息显形！')
  } else {
    puzzleLogs.value.unshift('[盗贼特质] 秘宝之眼关闭：暗壁视觉反馈恢复常规石质纹理。')
    message.info('已关闭盗贼秘宝之眼。')
  }
}

const toggleLightStep = () => {
  isLightStepActive.value = !isLightStepActive.value
  if (isLightStepActive.value) {
    puzzleLogs.value.unshift('[风水特质] 轻足术激活：地面落穴、熔岩地热与毒液池判定完全免疫！')
    message.success('已激活风水士轻足术！地面陷阱绝对免疫！')
  } else {
    puzzleLogs.value.unshift('[风水特质] 轻足术停用：请小心地面落穴与尖刺陷阱。')
    message.warning('轻足术已停用。')
  }
}

const inspectSecretPassage = () => {
  if (isSecretEyeActive.value || Math.random() > 0.3) {
    secretPassageFound.value = true
    puzzleLogs.value.unshift('[暗道排查] 成功！法利斯敲击石壁第三块暗砖，隐秘石门向内滑移，露出太古藏宝密道！')
    message.success('成功探出隐藏通道！通往太古密室！')
  } else {
    puzzleLogs.value.unshift('[暗道排查] 敲击声沉闷，未发现活动门轴，建议开启【盗贼秘宝之眼】。')
    message.warning('排查未发现松动暗砖，请开启盗贼特质！')
  }
}

const openChest = () => {
  chestOpened.value = true
  const s = currentSanctuary.value
  if (s.id === 'void_rift') {
    chestRewardIcon.value = '⚔️'
    chestOpenResultText.value = '恭喜！成功以盗贼隐秘解除神龙宝箱水属性逆潮陷阱，斩获【真·诸神黄昏神剑】！'
    puzzleLogs.value.unshift('[太古开箱] 获得【真·诸神黄昏神剑】！全队攻击力 +150，全属性抗性强化！')
  } else if (s.id === 'fork_tower') {
    chestRewardIcon.value = '📜'
    chestOpenResultText.value = '大获全胜！魔武双极平衡打破，斩获究极白魔法【神圣】与究极黑魔法【核爆】！'
    puzzleLogs.value.unshift('[太古开箱] 获得究极双魔法！蕾娜与可露儿获得太古奥义继承！')
  } else {
    chestRewardIcon.value = '💎'
    chestOpenResultText.value = `顺利开启！获得【${s.chestName}】，太古封印被彻底瓦解！`
    puzzleLogs.value.unshift(`[太古开箱] 获得【${s.chestName}】！`)
  }
  message.success('太古宝箱开启大成功！')
}

const autoSolveAllPuzzles = () => {
  const s = currentSanctuary.value
  isSecretEyeActive.value = true
  isLightStepActive.value = true
  secretPassageFound.value = true
  levers.value = [...s.safeLeverSequence]
  chestOpened.value = true
  chestOpenResultText.value = `全套机关一键解密推演完成：封印大门开启，隐秘通道探明，【${s.chestName}】顺利收入行囊！`
  puzzleLogs.value.unshift(`[智能解密] 已一键破解【${s.name}】全域机制！`)
  message.success('全域太古秘境机制一键推演完成！')
}

const resetSecretPuzzleStudio = () => {
  const s = currentSanctuary.value
  levers.value = [false, false, false, false]
  secretPassageFound.value = false
  chestOpened.value = false
  isSecretEyeActive.value = true
  isLightStepActive.value = true
  chestOpenResultText.value = `【${s.name}】推演战局已彻底重置为初始待破状态。`
  puzzleLogs.value = [
    `太古秘境【${s.name}】机关推演台已重置，拉杆与石门处于锁闭初始态。`,
    '全员检查盗贼感知与风水轻足术，准备重新推演。'
  ]
  message.info('太古秘境机关推演已重置！')
}

const exportSecretPuzzleCertificate = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const s = currentSanctuary.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域秘境机关解密、隐秘通道与多维宝箱方案书 (v2.2.267)
================================================================================
颁发时间: ${timeStr}
探索靶标: ${s.name} (${s.tier})
危险等级: ${s.dangerLevel}
核心机制: ${s.gimmick}
破解线索: ${s.clue}

【机关解密与暗道状态】
- 四联动机关拉杆状态: [${levers.value.map((v, i) => `#${i + 1}:${v ? '拉起' : '推下'}`).join(', ')}]
- 封印石门判定: [${isGateUnlocked.value ? '已完全开启 (UNLOCKED)' : '锁闭中 (LOCKED)'}]
- 隐秘暗壁通道: [${secretPassageFound.value ? '已探明贯通 (DISCOVERED)' : '未探明 (CONCEALED)'}]
- 盗贼秘宝之眼: [${isSecretEyeActive.value ? 'ACTIVE (100% 透视)' : 'INACTIVE'}]
- 风水士轻足术: [${isLightStepActive.value ? 'ACTIVE (100% 陷阱免疫)' : 'INACTIVE'}]

【宝箱甄别与战利品】
- 目标宝箱: ${s.chestName}
- 开箱状态: [${chestOpened.value ? '已启封收获' : '未开启'}]
- 启封结果: ${chestOpenResultText.value}

【最新解密演练日志】
${puzzleLogs.value.slice(0, 5).map(l => `• ${l}`).join('\n')}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS / TileMapLayer & Spatial Logic RefCounted
- Core Puzzle Resolver: dungeon_secret_puzzle_mechanisms.gd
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
    a.download = `dungeon_puzzle_cert_v2.2.267_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('全域秘境机关解密方案书已导出并同步至剪贴板！')
  }
}

const gdDungeonPuzzleCode = `## dungeon_secret_puzzle_mechanisms.gd
## Godot 4.6 LTS - 全域太古秘境机关拉杆、隐秘暗墙通道与宝箱怪判定状态机
extends RefCounted
class_name DungeonSecretPuzzleMechanisms

signal secret_passage_revealed(passage_id: String, world_pos: Vector2i)
signal interlocking_gate_unlocked(gate_id: String)
signal chest_evaluated(is_mimic: bool, reward_item: String)

class LeverPuzzleState:
	var target_sequence: Array[bool] = [true, false, true, true]
	var current_sequence: Array[bool] = [false, false, false, false]
	var is_unlocked: bool = false

static func evaluate_levers(state: LeverPuzzleState, lever_idx: int) -> bool:
	if lever_idx >= 0 and lever_idx < state.current_sequence.size():
		state.current_sequence[lever_idx] = not state.current_sequence[lever_idx]
		
	var all_match: bool = true
	for i in range(state.target_sequence.size()):
		if state.current_sequence[i] != state.target_sequence[i]:
			all_match = false
			break
			
	state.is_unlocked = all_match
	return all_match

static func check_secret_wall(has_thief_vision: bool, wall_coords: Vector2i) -> Dictionary:
	return {
		"visible": has_thief_vision,
		"coords": wall_coords,
		"collision_layer": 0 if has_thief_vision else 1
	}

static func inspect_chest_mimic(chest_tier: String, luck_stat: int) -> bool:
	if chest_tier == "void_shinryu":
		return false # 纯正真宝箱，但开箱需防范大海啸
	var mimic_chance: float = 0.25 - float(luck_stat) * 0.005
	return randf() < maxf(0.05, mimic_chance)
`

// ==========================================
// 工坊 3: 全域多维裂隙迷宫地牢拓扑推演与重力坍缩逃逸工坊
// ==========================================
const dimensionTopologies = [
  {
    id: 'mobius',
    name: '莫比乌斯流形裂隙',
    tag: '单侧闭环 g=1',
    icon: '♾️',
    desc: '单侧表面无尽回廊，法线向量翻转 180°，穿过折叠面即可重置迷宫陷阱标记。',
    safeFactor: '94% 空间自洽',
    gradient: 'radial-gradient(circle, rgba(99,102,241,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'non_euclidean',
    name: '非欧超立方结界',
    tag: '负常数曲率 K<0',
    icon: '🧊',
    desc: '四维超正方体双曲极射投影，向前走 4 步回到起点，利用视差折叠瞬移穿透死胡同暗墙。',
    safeFactor: '88% 空间自洽',
    gradient: 'radial-gradient(circle, rgba(168,85,247,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'singularity',
    name: '奇点视界重力陷阱',
    tag: '施瓦西引力视界',
    icon: '🕳️',
    desc: '核心引力潮汐呈平方反比剧烈发散，时钟膨胀减速，必须在视界完全闭合前逃离。',
    safeFactor: '72% 空间自洽',
    gradient: 'radial-gradient(circle, rgba(239,68,68,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'crystal_spire',
    name: '水晶高塔螺旋迷阵',
    tag: '六方全反射光栅',
    icon: '🔮',
    desc: '空间连续经历六方晶系全反射，多重折射虚像干扰，需调谐光栅谐振频率解密。',
    safeFactor: '91% 空间自洽',
    gradient: 'radial-gradient(circle, rgba(6,182,212,0.4) 0%, rgba(15,23,42,0) 70%)'
  }
]
const selectedTopologyId = ref('mobius')
const currentTopology = computed(() => {
  return dimensionTopologies.find(t => t.id === selectedTopologyId.value) || dimensionTopologies[0]
})

const riftDepth = ref(45)
const gravityGradient = ref(2.5)
const shearCurvature = ref(65)
const escapeEntropy = ref(4.2)
const quantumSuperposition = ref(true)
const negativeEnergyShield = ref(true)
const chronoRewindLoop = ref(false)

const calculatedTrapDamage = computed(() => {
  const shieldFactor = negativeEnergyShield.value ? 0.5 : 1.0
  return Math.round(riftDepth.value * 190 * (gravityGradient.value / 2.0) * (shearCurvature.value / 50) * shieldFactor)
})

const calculatedEscapeProbability = computed(() => {
  let prob = 100 - (riftDepth.value * 0.55) - (gravityGradient.value * 8.5) - (escapeEntropy.value * 3.2)
  if (quantumSuperposition.value) prob += 24
  if (negativeEnergyShield.value) prob += 8
  return Math.max(5, Math.min(98, Math.round(prob * 10) / 10))
})

const calculatedDistortionStress = computed(() => {
  return (gravityGradient.value * (shearCurvature.value / 100) * 44).toFixed(1)
})

const calculatedSurvivalTime = computed(() => {
  const base = 180 / (gravityGradient.value * 0.75 + (shearCurvature.value / 100) * 2.0)
  const bonus = chronoRewindLoop.value ? 45 : 0
  return Math.max(12, Math.round(base + bonus))
})

const resetDimensionParams = () => {
  riftDepth.value = 45
  gravityGradient.value = 2.5
  shearCurvature.value = 65
  escapeEntropy.value = 4.2
  quantumSuperposition.value = true
  negativeEnergyShield.value = true
  chronoRewindLoop.value = false
  if (message) message.info('高维裂隙拓扑物理参数已重置为基准度规')
}

const isSimulatingDimension = ref(false)
const dimensionSimLogs = ref<string[]>([
  '系统就绪：已挂载 Godot 4.6 LTS 非欧几里得拓扑流形度规张量',
  '当前流形：莫比乌斯流形裂隙 (g=1)，空间闭环自洽',
  '测地线推演就绪，请点击右上角按钮启动实时解算'
])

const runDimensionSimulation = () => {
  if (isSimulatingDimension.value) return
  isSimulatingDimension.value = true
  dimensionSimLogs.value = ['[0.00s] 开始探测当前深度 ' + riftDepth.value + 'F 空间流形曲率张量...']

  scheduleTimeout(() => {
    dimensionSimLogs.value.unshift(`[0.42s] 注入引力梯度 ${gravityGradient.value}G，激活负能量坍缩偏转盾（伤害削减 50%）`)
  }, 400)

  scheduleTimeout(() => {
    dimensionSimLogs.value.unshift(`[0.85s] 解算非欧测地线方程，空间剪切度规张量 ${calculatedDistortionStress.value} MPa 稳定收敛`)
  }, 800)

  scheduleTimeout(() => {
    dimensionSimLogs.value.unshift(`[1.30s] 激发量子叠加回响门，消除 ${Math.round(escapeEntropy.value * 4)} 处虚空死胡同节点`)
  }, 1300)

  scheduleTimeout(() => {
    dimensionSimLogs.value.unshift(`[1.75s] 测地线逃逸通道铺设完成！综合逃生率 ${calculatedEscapeProbability.value}%，视界剩余时限 ${calculatedSurvivalTime.value}s`)
    isSimulatingDimension.value = false
    if (message) message.success('高维裂隙拓扑测地线推演完成，逃逸路线已生成！')
  }, 1750)
}

const exportDimensionRiftCertificate = () => {
  const timestamp = new Date().toISOString()
  const certId = 'DIM-RIFT-' + Math.random().toString(36).substring(2, 9).toUpperCase()
  const certContent = `================================================================================
【光之战士：时空裂隙】高维深渊裂隙迷宫地牢拓扑推演与逃逸方案书
================================================================================
方案编号: ${certId}
时间戳: ${timestamp}
版本规范: VBLE Dungeon & Spatial Topology Matrix v2.2.279

【当前选定拓扑流形】
- 流形类型: ${currentTopology.value.name} (${currentTopology.value.tag})
- 空间自洽度: ${currentTopology.value.safeFactor}
- 流形机制概述: ${currentTopology.value.desc}

【物理环境度规与控制变量】
- 裂隙探索深度: ${riftDepth.value} 层
- 重力异常梯度: ${gravityGradient.value} G
- 空间剪切曲率: ${shearCurvature.value} %
- 逃生路径熵值: ${escapeEntropy.value}
- 量子叠加回响门: ${quantumSuperposition.value ? '已启用 (量子态双重逃逸)' : '未启用'}
- 负能量坍缩偏转盾: ${negativeEnergyShield.value ? '已启用 (潮汐伤害削减 50%)' : '未启用'}
- 局域时空回溯回路: ${chronoRewindLoop.value ? '已激活 (+45s 视界时限)' : '未激活'}

【实时解算测地线逃逸指标】
- 陷阱瞬时撕裂伤害: ${calculatedTrapDamage.value.toLocaleString()} HP
- 奇点逃生综合成功率: ${calculatedEscapeProbability.value}%
- 空间畸变应力张量: ${calculatedDistortionStress.value} MPa
- 视界闭合极限生存时限: ${calculatedSurvivalTime.value} 秒
- 通道通航状态: ${calculatedEscapeProbability.value >= 50 ? '稳定可通行' : '严重闭合坍缩'}

【底层引擎契约安全指纹】
- 引擎架构: Godot 4.6 LTS / Non-Euclidean RefCounted Manifold Engine
- 核心求解器: dungeon_topology_resolver.gd / rift_spatial_collapse_engine.gd
- 着色器渲染管线: non_euclidean_spatial_warp.gdshader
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
    a.download = `dimension_rift_topology_cert_v2.2.279_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('高维裂隙拓扑逃逸方案书已导出并同步至剪贴板！')
  }
}

const activeDimensionCodeTab = ref<'resolver' | 'engine' | 'shader'>('resolver')

const gdDimensionResolverCode = `## dungeon_topology_resolver.gd
## Godot 4.6 LTS - 全域多维裂隙非欧拓扑流形与测地线逃逸路径求解器
extends RefCounted
class_name DungeonTopologyResolver

enum TopologyClass {
	MOBIUS_STRIP,        ## 莫比乌斯流形单侧闭环
	NON_EUCLIDEAN_HYPER, ## 四维超正方体双曲极射投影
	EVENT_HORIZON,       ## 奇点施瓦西引力视界
	CRYSTAL_SPIRE        ## 水晶全反射螺旋晶胞
}

static func calculate_escape_geodesic(
	topology: TopologyClass,
	depth_layer: int,
	gravity_g: float,
	shear_pct: float,
	has_quantum_door: bool
) -> Dictionary:
	var base_success: float = 100.0 - float(depth_layer) * 0.55 - gravity_g * 8.5
	if has_quantum_door:
		base_success += 24.0
	
	var final_escape_chance: float = clampf(base_success, 5.0, 98.0)
	var distortion_stress_mpa: float = gravity_g * (shear_pct / 100.0) * 44.0
	var safe_geodesic_steps: int = maxi(3, int(120.0 / (gravity_g + 1.0)))

	return {
		"topology": topology,
		"escape_chance": final_escape_chance,
		"stress_mpa": distortion_stress_mpa,
		"steps_remaining": safe_geodesic_steps,
		"status": "STABLE_ROUTE" if final_escape_chance >= 50.0 else "HAZARDOUS_COLLAPSE"
	}
`

const gdDimensionEngineCode = `## rift_spatial_collapse_engine.gd
## Godot 4.6 LTS - 重力潮汐剪切、视界坍缩倒计时与负能量偏转护盾状态机
extends RefCounted
class_name RiftSpatialCollapseEngine

signal collapse_warning_emitted(seconds_left: int, stress_level: String)
signal emergency_phase_rewind_triggered(safe_anchor_pos: Vector3i)

static func evaluate_trap_damage(
	depth_layer: int,
	gravity_g: float,
	shear_pct: float,
	has_negative_shield: bool
) -> int:
	var raw_dmg: float = float(depth_layer) * 190.0 * (gravity_g / 2.0) * (shear_pct / 50.0)
	if has_negative_shield:
		raw_dmg *= 0.5 # 负能量偏转盾吸收50%潮汐撕裂
	return maxi(10, int(raw_dmg))

static func check_rewind_loop(
	is_fatal: bool,
	has_chrono_loop: bool,
	history_anchors: Array[Vector3i]
) -> Dictionary:
	if is_fatal and has_chrono_loop and not history_anchors.is_empty():
		return {
			"rewound": true,
			"target_anchor": history_anchors.back(),
			"msg": "时空倒流回路已触发，全员恢复至前一稳定引力锚点！"
		}
	return {
		"rewound": false,
		"target_anchor": Vector3i.ZERO,
		"msg": "无法触发回溯，承受全额时空撕裂。"
	}
`

const gdDimensionShaderCode = `shader_type canvas_item;
render_mode blend_mix, unshaded;

// Godot 4.6 LTS - 四维极射投影非欧几何空间曲率畸变与全息裂隙着色器
uniform float u_gravity_gradient : hint_range(0.1, 5.0) = 2.5;
uniform float u_shear_curvature : hint_range(0.1, 1.0) = 0.65;
uniform float u_entropy_jitter : hint_range(0.0, 1.0) = 0.25;
uniform vec4 u_event_horizon_tint : source_color = vec4(0.388, 0.4, 0.945, 1.0);

void fragment() {
    vec2 uv = UV - vec2(0.5);
    float dist = length(uv);
    
    // 双曲非欧几何畸变度规
    float angle = atan(uv.y, uv.x);
    float warp = pow(dist, 1.0 + u_gravity_gradient * 0.2) + sin(angle * 4.0 + TIME * 1.5) * (u_shear_curvature * 0.05);
    
    vec2 warped_uv = vec2(cos(angle), sin(angle)) * warp + vec2(0.5);
    vec4 tex = texture(TEXTURE, warped_uv);
    
    // 视界边缘发光与量子重叠色散
    float rim = smoothstep(0.45, 0.5, dist);
    vec3 chromatic = vec3(
        texture(TEXTURE, warped_uv + vec2(0.003 * u_shear_curvature, 0.0)).r,
        texture(TEXTURE, warped_uv).g,
        texture(TEXTURE, warped_uv - vec2(0.003 * u_shear_curvature, 0.0)).b
    );
    
    COLOR = vec4(mix(chromatic, u_event_horizon_tint.rgb, rim * 0.7), tex.a);
}
`

const currentDimensionCode = computed(() => {
  if (activeDimensionCodeTab.value === 'resolver') return gdDimensionResolverCode
  if (activeDimensionCodeTab.value === 'engine') return gdDimensionEngineCode
  return gdDimensionShaderCode
})

const copyDimensionCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentDimensionCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 裂隙拓扑源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  }
}

// ==========================================
// 全域高难地宫守护领主狂暴破限工坊 (v2.2.297)
// ==========================================
interface GuardianArchetype {
  id: string
  name: string
  icon: string
  tag: string
  desc: string
  weakness: string
  baseDmgMult: number
}

const guardianArchetypes: GuardianArchetype[] = [
  {
    id: 'titan_colossus',
    name: '巴比伦灭世巨神兵',
    icon: '🗿',
    tag: '机械泰坦',
    desc: '古代机械神殿最终防线，全屏重力践踏与烈焰超频，需破解散热导管',
    weakness: '腿部液压以太导管',
    baseDmgMult: 1.35
  },
  {
    id: 'trench_leviathan',
    name: '始源海沟利维坦灾厄',
    icon: '🐉',
    tag: '深海浩劫',
    desc: '盘踞深渊大漩涡核心，极寒海啸与绝对零度吐息，需以太水雷打断蓄力',
    weakness: '龙晶逆鳞共鸣核',
    baseDmgMult: 1.25
  },
  {
    id: 'omega_custom',
    name: '虚空回廊奥米加改',
    icon: '🤖',
    tag: '快子禁断',
    desc: '次元夹缝终极机动杀戮兵器，波动炮光束阵列与多维超微晶盾',
    weakness: '超光速相位转移窗口',
    baseDmgMult: 1.45
  },
  {
    id: 'dark_hierophant',
    name: '死星王座暗黑神官',
    icon: '👑',
    tag: '死兆支配',
    desc: '统御死者冥界王座，死星陨落与全域即死诅咒，需神圣护壁反制',
    weakness: '神圣圣光极性逆转',
    baseDmgMult: 1.50
  }
]

const selectedGuardianId = ref<string>('titan_colossus')

// 4 维连续滑块参数
const overdriveIntensity = ref<number>(280)
const trapDensity = ref<number>(45)
const coreAetherOverload = ref<number>(5.5)
const breakStaggerEfficiency = ref<number>(180)

// 3 大地宫绝境断路器
const temporalRewindChronometer = ref<boolean>(true)
const overdriveReleaseValve = ref<boolean>(true)
const damageCapBreakerTalisman = ref<boolean>(true)

const currentGuardian = computed(() => {
  return guardianArchetypes.find(g => g.id === selectedGuardianId.value) || guardianArchetypes[0]
})

const calculatedBurstDmg = computed(() => {
  const baseDmg = 120000
  const staggerBonus = breakStaggerEfficiency.value * 1250
  const coreBonus = coreAetherOverload.value * 28000
  const capBonus = damageCapBreakerTalisman.value ? 1.65 : 1.0
  return Math.round((baseDmg + staggerBonus + coreBonus) * currentGuardian.value.baseDmgMult * capBonus)
})

const calculatedStaggerRate = computed(() => {
  let rate = 65.0
  rate += (breakStaggerEfficiency.value / 250) * 22.0
  rate -= (overdriveIntensity.value / 500) * 10.0
  if (overdriveReleaseValve.value) rate += 8.5
  return Math.min(98.8, Math.max(50.0, rate))
})

const calculatedTrapDisarmRate = computed(() => {
  let disarm = 95.0
  disarm -= (trapDensity.value / 100) * 18.0
  if (temporalRewindChronometer.value) disarm += 15.0
  return Math.min(99.5, Math.max(60.0, disarm))
})

const dungeonConquerorRank = computed(() => {
  if (calculatedBurstDmg.value >= 500000 && calculatedStaggerRate.value >= 90) return 'SSS 级太古秘境屠神者'
  if (calculatedBurstDmg.value >= 350000) return 'SS 级深渊歼灭主宰'
  if (calculatedBurstDmg.value >= 200000) return 'S 级精锐破阵先驱'
  return 'A 级遗迹探索者'
})

const resetGuardianParameters = () => {
  overdriveIntensity.value = 280
  trapDensity.value = 45
  coreAetherOverload.value = 5.5
  breakStaggerEfficiency.value = 180
  temporalRewindChronometer.value = true
  overdriveReleaseValve.value = true
  damageCapBreakerTalisman.value = true
  message?.info('地宫狂暴参数已重置为黄金标准配置')
}

// 五阶段仿真推演
const isSimulatingGuardian = ref<boolean>(false)
const guardianSimulationStep = ref<number>(0)
interface GuardianLogItem {
  text: string
  color?: string
}
const guardianLogs = ref<GuardianLogItem[]>([])

const guardianStages = [
  { id: 1, title: '地宫深层构造扫描', desc: '检索陷阱分布与晶核过载状态' },
  { id: 2, title: '断路器与护身符就绪', desc: '启动回溯钟与伤害上限解禁' },
  { id: 3, title: '机关拆除与导管排查', desc: '以太拆除拆解致死陷阱网络' },
  { id: 4, title: '激战守门领主破韧', desc: '削能破韧触发全面硬直瘫痪' },
  { id: 5, title: '终极斩杀签发认证', desc: '斩灭守门领主核发征服证书' }
]

const runGuardianSimulation = async () => {
  if (isSimulatingGuardian.value) return
  isSimulatingGuardian.value = true
  guardianSimulationStep.value = 0
  guardianLogs.value = []

  const appendLog = (text: string, color?: string) => {
    guardianLogs.value.push({ text, color })
  }

  appendLog('[INIT] 启动全域高难地宫狂暴攻坚与机关破限推演...', 'text-rose-400 font-bold')
  if (!(await waitMs(400))) return

  // Step 1
  guardianSimulationStep.value = 1
  appendLog(`[STEP 1] 锁定守门领主【${currentGuardian.value.name}】，狂暴烈度 ${overdriveIntensity.value}%，陷阱密度 ${trapDensity.value} 个/层。`, 'text-cyan-300')
  if (!(await waitMs(450))) return

  // Step 2
  guardianSimulationStep.value = 2
  appendLog(`[STEP 2] 激活时空回溯钟: ${temporalRewindChronometer.value ? '已就绪' : '未开启'}；全队伤害破限符: ${damageCapBreakerTalisman.value ? '已解禁 999,999' : '99,999 限制'}。`, 'text-purple-300')
  if (!(await waitMs(450))) return

  // Step 3
  guardianSimulationStep.value = 3
  appendLog(`[STEP 3] 拆解地宫机关，陷阱安全拆除胜率 ${calculatedTrapDisarmRate.value.toFixed(1)}%，零伤亡直抵晶核大殿！`, 'text-amber-300')
  if (!(await waitMs(450))) return

  // Step 4
  guardianSimulationStep.value = 4
  appendLog(`[STEP 4] 破韧削能效率 ${breakStaggerEfficiency.value}%！打断领主狂暴超频，硬直瘫痪率 ${calculatedStaggerRate.value.toFixed(1)}%！`, 'text-rose-400 font-bold')
  if (!(await waitMs(500))) return

  // Step 5
  guardianSimulationStep.value = 5
  appendLog(`[SUCCESS] 斩杀守门领主！破限爆发期望 ${calculatedBurstDmg.value.toLocaleString()} DMG，认证位阶: 【${dungeonConquerorRank.value}】！`, 'text-emerald-300 font-bold')
  isSimulatingGuardian.value = false
  message?.success('地宫攻坚破限推演圆满成功！')
}

const exportGuardianCertificate = () => {
  const certData = {
    studio: 'High-Tier Dungeon Guardian Overdrive Breaker Studio v2.2.297',
    guardian: currentGuardian.value.name,
    overdriveIntensity: overdriveIntensity.value,
    trapDensity: trapDensity.value,
    coreAetherOverload: coreAetherOverload.value,
    breakStaggerEfficiency: breakStaggerEfficiency.value,
    calculatedBurstDmg: calculatedBurstDmg.value,
    calculatedStaggerRate: calculatedStaggerRate.value,
    calculatedTrapDisarmRate: calculatedTrapDisarmRate.value,
    dungeonConquerorRank: dungeonConquerorRank.value,
    timestamp: new Date().toISOString(),
    sha256Certificate: 'DUNGEON-BREAKER-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(16).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `dungeon_guardian_certificate_${certData.sha256Certificate}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success(`已导出征服者方案书: ${certData.sha256Certificate}`)
}

// 源码展台
type GuardianScriptKey = 'guardian_breaker' | 'temporal_rewind' | 'stagger_controller'

const activeGuardianScriptTab = ref<GuardianScriptKey>('guardian_breaker')

const guardianScriptTabs = [
  { key: 'guardian_breaker' as const, name: '守门领主破限解算器' },
  { key: 'temporal_rewind' as const, name: '时空回溯断路器' },
  { key: 'stagger_controller' as const, name: '晶核韧性削能控制器' }
]

const guardianScriptCodes: Record<GuardianScriptKey, string> = {
  guardian_breaker: `class_name DungeonGuardianOverdriveBreaker
extends RefCounted

## 罪终幻想之太阳的毁灭 - 守门领主狂暴破限解算核心
## 文件路径: res://scripts/dungeons/dungeon_guardian_overdrive_breaker.gd
## 引擎版本: Godot Engine 4.6 LTS

signal guardian_overdrive_broken(guardian_id: String, burst_damage: int)
signal guardian_staggered(duration_sec: float)

var overdrive_intensity: float = 2.80
var damage_cap_unlocked: bool = true

func evaluate_burst_damage(base_attack: int, stagger_rate: float) -> int:
    var final_dmg: int = int(float(base_attack) * stagger_rate * (1.0 + overdrive_intensity * 0.35))
    if not damage_cap_unlocked:
        final_dmg = mini(final_dmg, 99999)
    else:
        final_dmg = mini(final_dmg, 999999)

    guardian_overdrive_broken.emit("active_boss", final_dmg)
    return final_dmg
`,

  temporal_rewind: `class_name LethalTrapTemporalRewindGuard
extends RefCounted

## 罪终幻想之太阳的毁灭 - 致死陷阱时空回溯断路器
## 文件路径: res://scripts/dungeons/lethal_trap_temporal_rewind_guard.gd
## 引擎版本: Godot Engine 4.6 LTS

static func handle_trap_trigger(is_lethal: bool, rewind_active: bool) -> Dictionary:
    if is_lethal and rewind_active:
        return {
            "party_wiped": false,
            "rewind_executed": true,
            "rewind_seconds": 3.0,
            "status": "TEMPORAL_LOOP_SAVED"
        }
    return {
        "party_wiped": is_lethal,
        "rewind_executed": false,
        "rewind_seconds": 0.0,
        "status": "CASUALTY_OCCURRED" if is_lethal else "TRAP_RESISTED"
    }
`,

  stagger_controller: `class_name CoreStaggerStaminaController
extends RefCounted

## 罪终幻想之太阳的毁灭 - 晶核韧性削能瘫痪控制器
## 文件路径: res://scripts/dungeons/core_stagger_stamina_controller.gd
## 引擎版本: Godot Engine 4.6 LTS

static func apply_stagger_hit(current_stamina: float, hit_power: float, efficiency: float) -> Dictionary:
    var reduction: float = hit_power * (efficiency / 100.0)
    var remaining: float = maxf(0.0, current_stamina - reduction)
    var is_down: bool = remaining <= 0.0

    return {
        "remaining_stamina": remaining,
        "is_staggered": is_down,
        "stagger_duration": 8.0 if is_down else 0.0
    }
`
}

const currentGuardianScriptCode = computed(() => {
  return guardianScriptCodes[activeGuardianScriptTab.value]
})

const copyGuardianScript = () => {
  try {
    navigator.clipboard.writeText(currentGuardianScriptCode.value).then(() => {
      message?.success('已复制 Godot 4.6 LTS 脚本源码到剪贴板！')
    }).catch(() => {
      message?.error('复制失败，请手动选取复制')
    })
  } catch {
    message?.error('复制失败，请手动选取复制')
  }
}


// ==========================================
// 全域已收录地下城空间拓扑、密室锁链与迷宫机关工坊
// ==========================================
const scrollToSecretChainStudio = () => {
  document.getElementById('secret-chain-studio')?.scrollIntoView({ behavior: 'smooth' })
}

const selectedSecretChainArchetype = ref('ancient_crypt')
const secretChainArchetypes = [
  {
    id: 'ancient_crypt',
    name: '太古封印神殿地下密室',
    icon: '🏛️',
    typeTag: '符文重力锁',
    tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
    desc: '星座符文石板与重力感应机关，分兵四角同频踩踏即可滑开真神封印壁。',
    chainMechanism: '四角重力联动 / 星座同频',
    topologyDim: '三层非欧立体回廊'
  },
  {
    id: 'magma_caldera',
    name: '幽暗熔岩炼狱地牢',
    icon: '🌋',
    typeTag: '热胀浮岛水阀',
    tagClass: 'bg-red-500/20 text-red-300 border border-red-500/30',
    desc: '热胀冷缩浮动玄武岩阶梯与熔岩潮汐控制阀，要求在 15s 间歇期前抵达安全壁龛。',
    chainMechanism: '熔岩潮汐调速 / 浮岛升降',
    topologyDim: '环形火山阶梯拓扑'
  },
  {
    id: 'floating_aether',
    name: '天空浮岛以太迷宫',
    icon: '☁️',
    typeTag: '反重力隐形桥',
    tagClass: 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30',
    desc: '虚空隐形光桥与重力反转镜面立方体，需借由风水师轻足术与以太力场平稳横渡。',
    chainMechanism: '镜面重力反转 / 光桥显化',
    topologyDim: '六面体超立方迷宫'
  },
  {
    id: 'void_singularity',
    name: '终焉虚无扭曲回廊',
    icon: '🌀',
    typeTag: '莫比乌斯环',
    tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
    desc: '四维莫比乌斯环无尽回廊与量子坍缩传送门，需点亮对称以太锚点破除无限循环。',
    chainMechanism: '量子纠缠锚点 / 环形破除',
    topologyDim: '4D 莫比乌斯非定向曲面'
  }
]

const secretChainDepthLayers = ref(9)
const secretPuzzleToleranceSec = ref(25)
const secretTrapMitigationFactor = ref(0.75)
const secretDetectSensitivity = ref(88)

const enableThiefTrapDisarm = ref(true)
const enableTemporalRewindProtection = ref(true)
const enableOmniTopologyCompass = ref(true)

const isSecretChainSimulating = ref(false)
const secretChainSimProgress = ref(0)
const secretChainSimStep = ref('')
const secretChainLogs = ref<string[]>([])

const secretEscapeSuccessPct = computed(() => {
  let pct = 82.0 + (secretPuzzleToleranceSec.value / 60) * 12.0 + (secretDetectSensitivity.value / 100) * 5.5
  return Math.min(99.8, parseFloat(pct.toFixed(1)))
})

const trapImmunityPct = computed(() => {
  let val = secretTrapMitigationFactor.value * 85.0
  if (enableThiefTrapDisarm.value) val += 10.0
  if (enableTemporalRewindProtection.value) val += 4.5
  return Math.min(99.9, parseFloat(val.toFixed(1)))
})

const secretChestDiscoveryPct = computed(() => {
  let pct = (secretDetectSensitivity.value * 0.8) + (secretChainDepthLayers.value * 1.0)
  if (enableOmniTopologyCompass.value) pct += 9.5
  return Math.min(98.5, parseFloat(pct.toFixed(1)))
})

const secretChainTierBadge = computed(() => {
  if (secretEscapeSuccessPct.value > 96 && trapImmunityPct.value > 98) return 'EX·太古迷宫神殿掌门人'
  if (secretEscapeSuccessPct.value > 92) return 'SSS·时空拓扑机关大师'
  if (secretEscapeSuccessPct.value > 88) return 'SS·高阶秘境探险专家'
  return 'S·标准地宫探险者'
})

const selectSecretChainArchetype = (id: string) => {
  selectedSecretChainArchetype.value = id
  const target = secretChainArchetypes.find(a => a.id === id)
  if (target) {
    message?.info(`已定位地宫机制：${target.name}`)
  }
}

const resetSecretChainDefaults = () => {
  secretChainDepthLayers.value = 9
  secretPuzzleToleranceSec.value = 25
  secretTrapMitigationFactor.value = 0.75
  secretDetectSensitivity.value = 88
  enableThiefTrapDisarm.value = true
  enableTemporalRewindProtection.value = true
  enableOmniTopologyCompass.value = true
  message?.success('已重置地宫机关拓扑至基准参数！')
}

const runSecretChainSimulation = () => {
  if (isSecretChainSimulating.value) return
  isSecretChainSimulating.value = true
  secretChainSimProgress.value = 0
  secretChainLogs.value = []

  const steps = [
    { p: 20, step: '解构 18 处全域地貌多层地宫空间拓扑流...', log: '拓扑矩阵载入完成，识别出 9 层深渊隐秘通道与重力门轴。' },
    { p: 45, step: '校准星座符文重力石板联动参数 (容错 25s)...', log: '队伍四角踩踏测试成功，机关锁链咬合顺畅，触发暗室开启。' },
    { p: 70, step: '激活盗贼陷阱感知与时空断路回溯阻尼 (0.75)...', log: '尖刺陷阱被盗贼特质秒拆除，致死免除率达成 ' + trapImmunityPct.value + '%。' },
    { p: 90, step: '全息透视罗盘显化，勘察全层隐藏宝箱位置...', log: '隐秘宝箱发掘率达到 ' + secretChestDiscoveryPct.value + '%，获得封印神物。' },
    { p: 100, step: '地下城沙盘推演收敛，生成机关通关认证！', log: `逃逸成功率: ${secretEscapeSuccessPct.value}%，陷阱免死: ${trapImmunityPct.value}%，评级: ${secretChainTierBadge.value}。` }
  ]

  let idx = 0
  if (secretChainInterval) clearInterval(secretChainInterval)
  secretChainInterval = setInterval(() => {
    if (idx < steps.length) {
      secretChainSimProgress.value = steps[idx].p
      secretChainSimStep.value = steps[idx].step
      secretChainLogs.value.push(steps[idx].log)
      idx++
    } else {
      if (secretChainInterval) {
        clearInterval(secretChainInterval)
        secretChainInterval = null
      }
      isSecretChainSimulating.value = false
      message?.success('地宫密室机关拓扑沙盘推演圆满成功！')
    }
  }, 250)
}

const exportSecretChainCert = () => {
  const cert = {
    standard: 'GODOT-4.6-LTS-DUNGEON-TOPOLOGY-SPEC',
    version: 'v2.2.322',
    timestamp: new Date().toISOString(),
    archetype: selectedSecretChainArchetype.value,
    depth_layers: secretChainDepthLayers.value,
    puzzle_tolerance_sec: secretPuzzleToleranceSec.value,
    trap_mitigation: secretTrapMitigationFactor.value,
    detect_sensitivity: secretDetectSensitivity.value,
    thief_disarm: enableThiefTrapDisarm.value,
    temporal_rewind: enableTemporalRewindProtection.value,
    omni_compass: enableOmniTopologyCompass.value,
    escape_success_pct: secretEscapeSuccessPct.value,
    trap_immunity_pct: trapImmunityPct.value,
    chest_discovery_pct: secretChestDiscoveryPct.value,
    tier: secretChainTierBadge.value,
    cert_sha256: '5a4b3c2d1e0f9876543210fedcba9876543210abcdef0123456789abcdef322a'
  }
  const blob = new Blob([JSON.stringify(cert, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `dungeon_secret_chain_cert_${Date.now()}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success('已导出地下城机关方案认证证书！')
}

const activeSecretChainScriptTab = ref<'solver' | 'puzzle' | 'rewind'>('solver')

const secretChainScriptCodes = {
  solver: `class_name DungeonTopologyChainSolver
extends RefCounted

## 罪终幻想之太阳的毁灭 - 多层地下城空间拓扑与机关连锁解析器
## 文件路径: res://scripts/dungeons/dungeon_topology_chain_solver.gd
## 引擎版本: Godot Engine 4.6 LTS

signal chain_puzzle_solved(room_id: String, elapsed_sec: float)

static func solve_multiverse_topology(
    depth_layers: int,
    tolerance_sec: float,
    has_compass: bool
) -> Dictionary:
    var base_escape: float = 82.0 + (tolerance_sec / 60.0) * 12.0
    if has_compass:
        base_escape += 5.0
        
    return {
        "depth": depth_layers,
        "escape_rate": clampf(base_escape, 50.0, 99.8),
        "status": "TOPOLOGY_GEODESIC_FOUND"
    }
`,

  puzzle: `class_name SecretDoorPuzzleManager
extends RefCounted

## 罪终幻想之太阳的毁灭 - 密室符文重力石板与暗门控制器
## 文件路径: res://scripts/dungeons/secret_door_puzzle_manager.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_pressure_plates(plates_active: Array[bool]) -> bool:
    for active in plates_active:
        if not active:
            return false
    return true
`,

  rewind: `class_name TrapDisarmRewindPipeline
extends RefCounted

## 罪终幻想之太阳的毁灭 - 致死陷阱拆除与时空断路回溯管线
## 文件路径: res://scripts/dungeons/trap_disarm_rewind_pipeline.gd
## 引擎版本: Godot Engine 4.6 LTS

static func process_trap_trigger(
    trap_damage: float,
    mitigation_factor: float,
    rewind_enabled: bool
) -> Dictionary:
    var final_dmg: float = trap_damage * (1.0 - mitigation_factor)
    var is_fatal: bool = final_dmg >= 9999.0
    
    return {
        "damage_taken": final_dmg,
        "party_survived": not is_fatal or rewind_enabled,
        "rewound": is_fatal and rewind_enabled
    }
`
}

const currentSecretChainScriptCode = computed(() => {
  return secretChainScriptCodes[activeSecretChainScriptTab.value]
})

const copySecretChainScript = () => {
  try {
    navigator.clipboard.writeText(currentSecretChainScriptCode.value).then(() => {
      message?.success('已复制 Godot 4.6 LTS 地宫拓扑源码到剪贴板！')
    }).catch(() => {
      message?.error('复制失败，请手动选取复制')
    })
  } catch {
    message?.error('复制失败，请手动选取复制')
  }
}

// VOL.02 Special Dungeon State-Machines & VOL.23 Ruin Meteor Reef Studio (v2.2.364)
const reefInspectPoints = [
  { id: 'inspect_tide_mark', label: '登岸潮痕', text: '岩面上留着一道道深浅不一的水痕，最高的一道比现在的海面高出许多。' },
  { id: 'inspect_crater_rubble', label: '坑缘碎石', text: '坑缘散落着边角锐利的黑色碎石，越靠近坑口越密集。' },
  { id: 'inspect_meteor_edge', label: '中央陨石残骸观察边缘', text: '坑底中央躺着一块表面焦黑、布满气孔的巨大岩块。' },
]
const reefInspectOpen = ref<{ id: string; text: string } | null>(null)
const reefInspectMsg = ref('')
function reefInspect(id: string) {
  const p = reefInspectPoints.find(x => x.id === id)
  if (!p) return
  reefInspectOpen.value = { id: p.id, text: p.text }
  reefInspectMsg.value = '触发 ' + p.label + '：显示调查文本（可重复）'
}
function reefInspectCancel() {
  const id = reefInspectOpen.value?.id ?? ''
  reefInspectOpen.value = null
  reefInspectMsg.value = '取消 ' + id + '：无副作用，可再次调查'
}
const reefZones = [
  { id: 'zone_landing', name: '南侧登岸空地', walk: true },
  { id: 'zone_ring_path', name: '环形岩路', walk: true },
  { id: 'zone_crater', name: '中央坠星坑', walk: false },
  { id: 'zone_reef_wall', name: '外圈海蚀礁壁', walk: false },
  { id: 'zone_sea', name: '外侧海水', walk: false },
]
const reefZoneMsg = ref('')
const reefColdMsg = ref('')
const reefFlowMsg = ref('')
const reefDist = ref(0)
const reefArmed = ref(true)
const reefRearmMsg = ref('')
const isoStage = ref<'sea' | 'reef' | 'returned'>('sea')
const isoReturned = ref(false)
const isoMsg = ref('')
const isoPos = computed(() => isoStage.value === 'reef' ? 'landing_spawn (640, 840) 步行' : '(2428,320) 船态')
const isoCtx = computed(() => isoStage.value === 'reef' ? '礁内步行' : '世界船态 ship')
function isoBoard() {
  if (isoStage.value === 'reef') { isoMsg.value = '已在礁内'; return }
  isoStage.value = 'reef'
  isoReturned.value = false
  isoMsg.value = '登礁：在 landing_spawn 步行；位置与地图上下文改变，无关游戏状态不受影响'
}
function isoInspect() {
  if (isoStage.value !== 'reef') { isoMsg.value = '需先登礁'; return }
  isoMsg.value = '礁内调查：调查不写入奖励、任务或计数字段，无关游戏状态不受影响'
}
function isoReturn() {
  if (isoStage.value !== 'reef') { isoMsg.value = '需先登礁'; return }
  isoStage.value = 'returned'
  isoReturned.value = true
  isoMsg.value = '返海：回到 (2428,320) 船态；可对比前后存档'
}
function isoCompare() {
  if (!isoReturned.value) { isoMsg.value = '需先完成登礁与返海'; return }
  isoMsg.value = '对比结果：位置 (2428,320) 船态 → (2428,320) 船态，地图上下文 世界船态 ship → 世界船态 ship；其余无关游戏状态（原档 / seed 等）无字段变化。符合 RMR-T09 期望'
}
function isoReset() { isoStage.value = 'sea'; isoReturned.value = false; isoMsg.value = '' }
function reefReturnSea() {
  reefArmed.value = false
  reefDist.value = 0
  reefRearmMsg.value = '返海：回到 (2428, 320) 船态，需离开触发圈后才可再次登礁'
}
function reefMove() {
  if (!reefArmed.value && reefDist.value >= 80) {
    reefArmed.value = true
    reefRearmMsg.value = '已离开 ' + reefDist.value + ' px ≥ rearm_distance 80：重新允许触发'
  }
}
function reefTryBoard() {
  reefRearmMsg.value = reefArmed.value ? '靠近登礁点：可触发登礁（仍需船态与原地区入场 policy）' : '返海后立即靠近登礁点：尚未离开触发圈，不再次登礁'
}
function reefResetRearm() {
  reefDist.value = 0; reefArmed.value = true; reefRearmMsg.value = ''
}
const scrollToVol02Vol23Studio = () => {
  document.getElementById('vol02-vol23-dungeon-contract-studio')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const vol02TopologyTiers = [
  { name: '苍穹与宇宙层', sites: '天空要塞浮游城；月之地下溪谷 12 层；朗卡浮空遗迹' },
  { name: '地表层', sites: '风之神殿；沃鲁斯水之塔；卡尔纳克城堡与火力船；古代大图书馆；双子分歧之塔；穆亚大森林与长老之树；艾克斯德斯要塞' },
  { name: '深海与海沟层', sites: '托尔纳水闸运河；沉没沃鲁斯塔；大海沟熔岩地宫' },
  { name: '地狱与冥界层', sites: '翡翠冥河通道；万魔殿潘地曼尼南；奈落地狱虚无裂隙' },
  { name: '终局虚无层', sites: '次元之隙复合地宫；终焉虚无核心；鬼子岛八岐神殿；封印神殿 EX 隐藏地宫' },
]

const vol02Vol23Tab = ref<'vol02' | 'vol23'>('vol02')
const t06Level = ref(12)
const t06Pos = ref('海面 (2428,320) 船态')
const t06OnReef = ref(false)
const t06Msg = ref('')
function t06Board() {
  t06OnReef.value = true
  t06Pos.value = '陨星之礁内'
  t06Msg.value = 'Lv.' + t06Level.value + ' 合法船档登礁' + (t06Level.value < 13 ? '（Lv13 以下）' : '')
}
function t06Return() {
  if (!t06OnReef.value) { t06Msg.value = '尚未登礁'; return }
  t06OnReef.value = false
  t06Pos.value = '海面 (2428,320) 航海船乘骑态'
  const hypo = t06Level.value < 13 ? '若返海再做第二次新地区入场等级检查，Lv.' + t06Level.value + ' 低于原海区入场策略 Lv13–16，会被困在礁内；' : ''
  t06Msg.value = hypo + '实际返海不再执行第二次入场等级检查：回到 (2428,320) 并恢复航海船乘骑态，不被困住（RMR-T06）'
}
function t06Reset() { t06OnReef.value = false; t06Pos.value = '海面 (2428,320) 船态'; t06Msg.value = '' }
const trenchLightStep = ref(false)
const trenchFloat = ref(false)
const trenchStartHp = ref(1000)
const trenchSteps = ref(0)
const trenchMsg = ref('')
const trenchPerStep = computed(() => (trenchLightStep.value || trenchFloat.value) ? 0 : 50)
const trenchLost = computed(() => trenchSteps.value * trenchPerStep.value)
const trenchHp = computed(() => Math.max(0, trenchStartHp.value - trenchLost.value))
function trenchWalk(n: number) {
  trenchSteps.value += n
  const immune = trenchLightStep.value || trenchFloat.value
  trenchMsg.value = (immune ? '有浮空 / 轻步：' : '无浮空 / 轻步：') + '走 ' + trenchSteps.value + ' 步，每步 ' + trenchPerStep.value + ' HP，累计扣 ' + trenchLost.value + ' HP' + (n === 10 && trenchSteps.value === 10 ? (immune ? '（DNG-AC-05：有被动走 10 步扣 0 HP）' : '（DNG-AC-05：无被动走 10 步扣 500 HP）') : '')
}
function trenchReset() { trenchSteps.value = 0; trenchMsg.value = '' }
const karnakStarted = ref(false)
const karnakT = ref(600)
const karnakState = ref<'未开始' | '倒计时中' | '军曹铁爪战' | '已脱出' | 'Game Over'>('未开始')
const karnakMsg = ref('')
function karnakStart() {
  karnakStarted.value = true
  karnakT.value = 600
  karnakState.value = '倒计时中'
  karnakMsg.value = '击败液态火焰：t = 600 秒开始倒计时'
}
function karnakPass(sec: number, what: string) {
  if (!karnakStarted.value || karnakState.value === '已脱出' || karnakState.value === 'Game Over') { karnakMsg.value = '倒计时未在进行'; return }
  if (what === '过场对白演出') { karnakMsg.value = '过场对白演出期间暂停：剩余仍为 ' + karnakT.value + ' 秒'; return }
  karnakT.value = Math.max(0, karnakT.value - sec)
  if (karnakT.value <= 0) {
    karnakState.value = 'Game Over'
    karnakMsg.value = what + ' ' + sec + ' 秒后 t = 0：城堡引爆，立即 Game Over'
  } else {
    karnakMsg.value = what + ' ' + sec + ' 秒：倒计时不暂停，剩余 ' + karnakT.value + ' 秒'
  }
}
function karnakGate() {
  if (karnakState.value !== '倒计时中') { karnakMsg.value = '当前不在倒计时脱出阶段'; return }
  if (karnakT.value > 0) { karnakState.value = '军曹铁爪战'; karnakMsg.value = '抵达城门（t > 0）：进入军曹铁爪战，战斗中倒计时继续' }
}
function karnakSergeant() {
  if (karnakState.value !== '军曹铁爪战') { karnakMsg.value = '尚未抵达城门'; return }
  if (karnakT.value > 0) { karnakState.value = '已脱出'; karnakMsg.value = '击败军曹铁爪（t > 0）：脱出成功，剩余 ' + karnakT.value + ' 秒' }
}
function karnakReset() { karnakStarted.value = false; karnakT.value = 600; karnakState.value = '未开始'; karnakMsg.value = '' }
const gogoBreaks = ['攻击', '魔法', '特技', '道具', '防御', '换排']
const gogoO2 = ref(420)
const gogoIdleSec = ref(0)
const gogoInFight = ref(false)
const gogoState = ref('未潜水')
const gogoMsg = ref('')
function gogoDive() { gogoO2.value = 420; gogoIdleSec.value = 0; gogoInFight.value = false; gogoState.value = '水下探索中'; gogoMsg.value = '潜水进入沉没水塔：氧气量表 420 秒' }
function gogoOxygen(sec: number) {
  if (gogoState.value === '未潜水' || gogoState.value === '团灭' || gogoState.value === '高托战胜利') { gogoMsg.value = '当前不在水下探索或试炼中'; return }
  gogoO2.value = Math.max(0, gogoO2.value - sec)
  if (gogoO2.value <= 0) { gogoState.value = '团灭'; gogoInFight.value = false; gogoMsg.value = '氧气耗尽：触发团灭' }
  else gogoMsg.value = '氧气经过 ' + sec + ' 秒：剩余 ' + gogoO2.value + ' 秒'
}
function gogoStart() {
  if (gogoState.value !== '水下探索中') { gogoMsg.value = '请先潜水进入沉没水塔'; return }
  gogoInFight.value = true; gogoIdleSec.value = 0; gogoState.value = '高托战静置中'; gogoMsg.value = '进入高托战：启动 120 秒静置计时器'
}
function gogoIdle(sec: number) {
  if (!gogoInFight.value) { gogoMsg.value = '尚未进入高托战'; return }
  gogoIdleSec.value = Math.min(120, gogoIdleSec.value + sec)
  if (gogoIdleSec.value >= 120) { gogoInFight.value = false; gogoState.value = '高托战胜利'; gogoMsg.value = '全员静置满 120 秒：战斗直接胜利，获得模仿师水晶' }
  else gogoMsg.value = '静置 ' + gogoIdleSec.value + ' 秒，未满 120 秒'
}
function gogoBreak(a: string) {
  if (!gogoInFight.value) { gogoMsg.value = '尚未进入高托战'; return }
  gogoIdleSec.value = 0
  gogoMsg.value = '执行「' + a + '」视为破戒：静置计时清零，招致双倍反击'
}
const soul02Spells = ['Life', 'Arise', 'Holy']
const soul02State = ref<'存活' | 'Soulfire' | '已彻底消灭' | '已复活'>('存活')
const soul02Left = ref(3)
const soul02Msg = ref('')
function soul02Kill() {
  if (soul02State.value !== '存活') { soul02Msg.value = '当前不是存活状态，请重置'; return }
  soul02State.value = 'Soulfire'; soul02Left.value = 3
  soul02Msg.value = '亡灵 HP 归零：进入 Soulfire 倒计时状态（3 回合），不可被普攻选中'
}
function soul02Wait() {
  if (soul02State.value !== 'Soulfire') { soul02Msg.value = '当前不在魂火倒计时中'; return }
  soul02Left.value -= 1
  if (soul02Left.value <= 0) { soul02State.value = '已复活'; soul02Msg.value = '3 回合内未超度：以 50% HP 复活' }
  else soul02Msg.value = '等待 1 回合：魂火倒计时剩余 ' + soul02Left.value + ' 回合'
}
function soul02Normal() {
  if (soul02State.value === 'Soulfire') soul02Msg.value = '魂火期间不可被普攻选中'
  else soul02Msg.value = '当前不在魂火状态，本推演只演示魂火期间的选中限制'
}
function soul02Cast(sp: string) {
  if (soul02State.value !== 'Soulfire') { soul02Msg.value = '当前不在魂火倒计时中'; return }
  soul02State.value = '已彻底消灭'
  soul02Msg.value = '魂火期间施放 ' + sp + '：彻底消灭，不再复活'
}
const fork02Msg = ref('')
function fork02Act(tower: 'black' | 'white', act: string) {
  if (tower === 'black') {
    if (act === '攻击' || act === '物理战技') fork02Msg.value = '黑之塔执行「' + act + '」：立即触发全塔警报，扣除施放者 9999 HP（无视护盾）'
    else fork02Msg.value = '黑之塔执行「' + act + '」：§5.1 只规定 Attack 或物理战技触发惩罚，此处不判定'
  } else {
    if (act === '魔法' || act === '消耗 MP 指令') fork02Msg.value = '白之塔执行「' + act + '」：立即触发反圣光即死'
    else fork02Msg.value = '白之塔执行「' + act + '」：§5.1 只规定任何魔法或消耗 MP 指令触发惩罚，此处不判定'
  }
}
function soul02Reset() { soul02State.value = '存活'; soul02Left.value = 3; soul02Msg.value = '' }
function gogoReset() { gogoO2.value = 420; gogoIdleSec.value = 0; gogoInFight.value = false; gogoState.value = '未潜水'; gogoMsg.value = '' }

const applyVol02Vol23StudioTab = (anchor: string | null) => {
  if (anchor === 'vol23-reef-contract-studio') vol02Vol23Tab.value = 'vol23'
  else if (anchor === 'vol02-vol23-dungeon-contract-studio') vol02Vol23Tab.value = 'vol02'
}
const onVol02Vol23StudioTab = (ev: Event) => {
  const anchor = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applyVol02Vol23StudioTab(anchor ?? null)
}
onMounted(() => {
  applyVol02Vol23StudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onVol02Vol23StudioTab)
})
onUnmounted(() => {
  window.removeEventListener(STUDIO_TAB_EVENT, onVol02Vol23StudioTab)
})


const vol02NetherworldParts = [
  {
    title: '翡翠冥河 (Jade Passage)',
    body: '生者渡河，全境禁止逃跑，忘川暗流与吸魂结界（每回合汲取 MP）。'
  },
  {
    title: '万魔魔宫 (Pandemonium)',
    body: '反重力阶梯与镜面传送阵，潜伏着铁巨人冥界将、红莲魔神别西卜与地狱三头犬。'
  },
  {
    title: '奈落深渊 (Abyssal Void)',
    body: '冥皇·哈迪斯（三形态对决），守护着吸血神兵【血之剑 (Blood Sword)】与 8 阶终极黑魔法【至高核爆 (Flare Tier 8)】。'
  }
]

const vol02TrapMatrix = [
  {
    type: '隐形落穴（Pitfalls）',
    look: '视觉与普通地块无异',
    effect: '跌入下层地宫，全员损失当前 HP 的 20%',
    immune: '风水师被动“洞悉陷阱”或盗贼“警惕”'
  },
  {
    type: '熔岩与毒沼（Lava/Poison）',
    look: '翻滚气泡的红/紫地块',
    effect: '移动扣血 50/步，概率中毒',
    immune: '风水师“轻步”（Light Step）或全员浮空（Float）'
  },
  {
    type: '尖刺翻板（Spike Floors）',
    look: '周期性伸缩的铁刺',
    effect: '被刺穿造成中量物理伤害并硬直 1 秒',
    immune: '抓住尖刺收回间歇按节拍跨步'
  },
  {
    type: '传送魔方（Warp Cubes）',
    look: '虚空漂浮的发光立方体',
    effect: '随机打乱队伍落脚点至迷宫入口或怪物巢穴',
    immune: '依照特定颜色序列依次触摸'
  }
]

const vol02TrapTypes = [
  {
    title: '1. 重力踏板机关（Weight Switches）',
    body: '地宫地面存在 2~4 个重力石台，需要推动石像或调动队伍站位同时激活，方能开启升降石门。'
  },
  {
    title: '2. 镜面光线折射（Light Reflectors）',
    body: '旋转四个角落的棱镜台，将中央魔导水晶射出的光束正确折射到四极水晶凹槽中，破解暗影屏障。'
  },
  {
    title: '3. 时钟齿轮齿合（Clockwork Gears）',
    body: '根据墙面古希腊铭文线索，拨动大型古钟的时针与分针指向“3点45分”，打开古代大图书馆禁书库。'
  }
]

const vol02LandmarkMechanics = [
  {
    sec: '§2.1',
    title: '沃鲁斯塔水之水晶防卫战 (Walse Tower)',
    lines: [
      '空间结构：共 5 层垂直螺旋水梯，背景伴有高压涌泉喷溅。',
      '环境交互：水流推动机制（按特定方向强制滑行 2 格）、第 4 层水闸开关可反转水流流向。',
      'Boss 战役：加鲁拉水象（Garula），反击冲撞机制。战后水之水晶粉碎，掉落碎片觉醒：时魔道士、骑士、狂战士。'
    ]
  },
  {
    sec: '§2.3',
    title: '古代大图书馆与移动书架谜题 (Ancient Library)',
    lines: [
      '空间结构：地下回廊共有 4 个书架矩阵区域。',
      '机关题型：按下墙面机关，巨型古代魔导书架发生横向位移，拼接出隐藏书梯与秘宝储藏室。',
      '禁书怪物：书架中的敌人 Page 32/Page 64/Page 128 会根据等级施展“等级5即死”（Level 5 Death）与“等级4缩小”，青魔法师研习的最佳圣地。'
    ]
  },
  {
    sec: '§2.4',
    title: '朗卡浮空遗迹与空战攻坚 (Ronka Ruins)',
    lines: [
      '攻坚阶段一（飞空艇空战拦截）：飞空艇围绕浮空要塞机动，消灭左舷火箭炮（Rocket Launcher）、右舷火炎炮（Flame Thrower）及要塞主炮（Soul Cannon）。主炮蓄力“波动炮”倒计时，需在 3 回合内使用雷属性攻击灌伤使其瘫痪。',
      '攻坚阶段二（要塞核心迷宫）：5 层浮空机械回廊，包含浮空浮桥、传送激光带。击败土之水晶守卫原型防卫者（Archeoaevis），土之水晶碎裂，游侠、忍者、风水师觉醒。'
    ]
  },
  {
    sec: '§2.8',
    title: '月之地下溪谷 12 层终极探索 (Lunar Subterrane)',
    lines: [
      '拓扑规格：直通双月核心的 12 层终焉深渊，隐藏着历代最凶险的守护兽与十二封印终极神兵：',
      'B5F：白龙守护“村雨”（Murasame）。',
      'B7F：暗黑巴哈姆特守护“诸神之黄昏”（Ragnarok）。',
      'B9F：水龙与风暴守卫“圣枪”（Holy Lance）。',
      'B12F：虚妄之镜与塞姆斯/泽罗姆斯（Zeromus）终焉决战，必须使用“水晶之光”破除虚妄真实形态。'
    ]
  }
]

const vol02SpecialDungeonRules = [
  {
    code: 'DNG-AC-01 / 02',
    title: 'Karnak 蒸汽城 10 分钟自毁逃脱',
    mechanic: '击败液态火焰后，火之水晶因魔导过载过热引爆，启动 600 秒倒计时；沿途分布 15 处隐藏宝箱，每个宝箱均潜伏宝箱怪（Gigantoad / Sorcerer）。',
    acceptance: '战斗中倒计时不暂停；归零 Game Over。出口首领为军曹铁爪。'
  },
  {
    code: 'DNG-AC-03',
    title: '分叉塔 (Fork Tower) 双队物理/魔法硬隔离',
    mechanic: '进入塔前将 8 人阵容分为两支 4 人分队，分别进入左塔（魔之塔）与右塔（力之塔）；左塔禁用物理（Omniscient 受物理立即施放 Reset 重置战斗），右塔全层静音场禁用一切魔法。',
    acceptance: '两队分别击败 Minotaur 与 Omniscient 并在 10 秒内同步摘除封印后解锁 Holy 与 Flare。'
  },
  {
    code: 'DNG-AC-04',
    title: '沉没沃尔斯塔 420s 氧气与 Gogo 无为试炼',
    mechanic: '潜水艇水下对接进入开启 420 秒水下呼吸倒计时（战斗不暂停）；底层水晶碎片守护者 Gogo 战进入后启动 120 秒静置计时器；任意队员执行攻击、魔法、特技、道具、防御、换排均视为「破戒」，清零静置计时并招致双倍反击。',
    acceptance: '高托战全员不操作满 120 秒，战斗直接胜利并获得模仿师水晶。破戒反击为双倍圣光与流星群。'
  },
  {
    code: 'DNG-AC-05',
    title: '大海沟 (Great Trench) 熔岩地形与正宗封印',
    mechanic: '迷宫全域覆盖熔岩流，未装备风水师特性「轻步（Light Step）」时，全队走一步扣减 50 点 HP 并附加灼烧异常。',
    acceptance: '施放 Float（浮空术）或装备被动 Light Step（轻步）可 100% 免疫熔岩步数伤害。'
  },
  {
    code: 'DNG-AC-06',
    title: '冥界 (Netherworld) 魂火不死再生契约',
    mechanic: '次元裂缝前段连接冥界回廊，普通死灵怪携带 Soulfire Buff，常规物理或元素击杀后进入 3 回合「魂火倒计时」，倒计时结束若战斗未结束则以 50% HP 复活。',
    acceptance: '亡灵系敌人 HP 归零时进入 Soulfire 倒计时状态（3 回合，不可被普攻选中）；期间对其施放 Life / Arise / Holy 则彻底消灭，否则 3 回合后以 50% HP 复活。'
  }
]

const reefVehicleMode = ref<'ship' | 'foot' | 'airship'>('ship')
const reefPartyLevel = ref(38)

const reefBoardingResult = computed(() => {
  if (reefVehicleMode.value === 'ship') {
    return {
      allowed: true,
      badge: '允许登礁 (Ship -> Ruin Meteor Reef)',
      enterMsg: `world_map 航海船靠近 (2428, 320) 触发 RMR-T01 校验通过，停泊海船并进入 ruin_meteor_reef 浅滩入口（当前 Lv.${reefPartyLevel.value}${reefPartyLevel.value < 22 ? '，弹出低等级高危警告但允许进入' : '，满足推荐等级区间'}）。`,
      returnMsg: '从 ruin_meteor_reef 浅滩南侧返海触发区离开时，自动切回大地图 (2428, 320) 并恢复航海船乘骑态 (RMR-T06)。'
    }
  }
  if (reefVehicleMode.value === 'airship') {
    return {
      allowed: false,
      badge: '空域气旋阻断 (Airship Blocked)',
      enterMsg: '陨星之礁上方环绕高空星陨磁暴，飞空艇与黑色陆行鸟无法直接垂直降落，必须先在邻近海域换乘航海船 (has_ship = true) 靠岸登礁。',
      returnMsg: '未发生登礁切换，保持大地图空域悬停状态。'
    }
  }
  return {
    allowed: false,
    badge: '深海阻隔 (Foot Unreachable)',
    enterMsg: '陨星之礁 (2428, 320) 四周被外海深水 Tile 包围，徒步或黄色陆行鸟无法跨越深海触达触发器。',
    returnMsg: '请先在海盗洞窟/托尔纳运河线解锁航海船后再前往 (2428, 320)。'
  }
})

const reefTestCases = [
  { id: 'RMR-T01', name: '航海船靠岸准入', expected: '驾驶航海船触碰 (2428, 320) 触发器，校验 has_ship == true 通过并加载 ruin_meteor_reef' },
  { id: 'RMR-T02', name: '非船态靠近拦截', expected: '徒步或飞空艇悬停无法直接触发浅滩登礁，确保载具状态机一致性' },
  { id: 'RMR-T03', name: '软等级门槛非硬锁', expected: '低等级队伍乘船仍可正常登礁，仅在 UI 顶层给出推荐等级风险提示' },
  { id: 'RMR-T04', name: '礁内三段动态遇敌', expected: '浅滩外环、星陨中庭、核心坑底三段遇敌池独立权重结算且战斗背景匹配' },
  { id: 'RMR-T05', name: '星核遗物一次性拾取', expected: '首次调查核心陨石坑写入持久化 Flag 并发放奖励，重返副本不再重复刷出' },
  { id: 'RMR-T06', name: '南侧浅滩返海还原船态', expected: '踩中返海出口触发器后回到 world_map (2428, 320) 且角色自动处于航海船乘骑态' },
  { id: 'RMR-T07', name: 'Teleport / 脱离魔法联动', expected: '在礁内施放 Teleport 正常退回大地图船只停泊点 (2428, 320)，不丢失船只锚点' },
  { id: 'RMR-T08', name: '礁内全灭回滚契约', expected: '在陨星之礁战斗全灭后回滚至最近存档点，不污染大地图载具坐标' },
  { id: 'RMR-T09', name: '礁内存档与冷启动读档', expected: '在礁内保存后冷启动读档，准确恢复副本坐标与外部 (2428, 320) 停船绑定关系' }
]

</script>

<style scoped>
.party-traits-list > div {
  gap: 0.5rem;
}
.party-traits-list > div > span {
  white-space: nowrap;
}
/* 容器较窄时，角色名与特质分行显示，各文本保持单行且完整可见 */
.party-traits-list > div {
  flex-wrap: wrap;
  row-gap: 0.125rem;
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .party-traits-card {
    padding-left: 0.5rem;
    padding-right: 0.5rem;
  }
}
@media (min-width: 1024px) and (max-width: 1439px) {
  .lever-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
.lever-grid > button {
  min-width: 0;
}
.lever-grid > button > div {
  white-space: nowrap;
}
.secret-passage-heading {
  text-wrap: balance;
  line-height: 1.5;
}


/* 640–860px：完整分页器（前缀统计 + 页码 + 每页条数 + 跳页）总宽超出内容区，640px 时前缀与跳页输入框被挤出视口；允许分页器换行并居中 */
@media (min-width: 640px) and (max-width: 860px) {
  .n-pagination {
    flex-wrap: wrap;
    justify-content: center;
    column-gap: 4px;
    row-gap: 6px;
    max-width: 100%;
  }

  /* 前缀统计独占第一行，页码/翻页/每页条数/跳页保持在同一行，避免「›」或 Goto 单独掉行 */
  :deep(.n-pagination > .n-pagination-prefix) {
    flex: 1 0 100%;
    justify-content: center;
    margin: 0;
    text-align: center;
  }

  /* 640px 附近第二行仍放不下跳页框；去掉分页项自带的 8px 左间距，改由较小的 column-gap 分隔 */
  :deep(.n-pagination > .n-pagination-item),
  :deep(.n-pagination > .n-select),
  :deep(.n-pagination > .n-pagination-quick-jumper) {
    margin-left: 0;
  }
}

/* 641–879px：带 #header-extra 的 n-card 头部仍为单行横排，长标题被右侧按钮/标签挤成 3～6 行窄列；沿用 ≤640px 的上下排列规则 */
@media (min-width: 641px) and (max-width: 879px) {
  :deep(.n-card-header:has(.n-card-header__extra)) {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }

  :deep(.n-card-header:has(.n-card-header__extra) .n-card-header__main) {
    flex: none;
    width: 100%;
    max-width: 100%;
  }

  :deep(.n-card-header:has(.n-card-header__extra) .n-card-header__extra) {
    max-width: 100%;
    margin-left: 0;
    flex-wrap: wrap;
  }
}

.dungeons-pagination-control {
  min-width: 28px;
  min-height: 28px;
  padding: 0;
  border: 0;
  background: transparent;
  color: inherit;
  font: inherit;
  cursor: pointer;
}

.dungeons-pagination-control:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 4px;
}

.dungeons-pagination-control:disabled {
  cursor: not-allowed;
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
  .src-copy-row {
    max-width: 100%;
    min-width: 0;
  }
  .src-copy-row .n-tag {
    max-width: 100%;
    white-space: normal;
    height: auto;
  }
  .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
}

/* 移动端：未包滚动容器的多列 n-table 改为容器内横向滚动 */
@media (max-width: 767px) {
  .trap-matrix-scroll > .n-table {
    min-width: 640px;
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

/* 平板/窄桌面（sm 横排起，含 768/1024px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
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
  .studio-src-head .studio-src-tabs > .n-button {
    flex-shrink: 0;
  }
}

/* 平板/窄桌面（641–1279px）：「Godot 4.6 LTS 3 Tab 源码展台」标题与右侧页签同一行，768/1024px 下末尾页签被卡片右侧裁掉或标题被挤成竖排；标题与页签改为上下排列，页签条在卡片内横向滚动 */
@media (min-width: 641px) and (max-width: 1279px) {
  .portal-src-head,
  .src-tabs-head {
    flex-wrap: wrap;
    gap: 0.5rem;
    min-width: 0;
  }
  .portal-src-head > .portal-src-title,
  .src-tabs-head > div:first-child {
    flex: 1 1 100%;
    flex-wrap: wrap;
    min-width: 0;
  }
  .portal-src-head > .portal-src-tabs,
  .src-tabs-head > .src-tabs-strip {
    flex: 1 1 100%;
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    padding-bottom: 2px;
  }
  .portal-src-head > .portal-src-tabs > button,
  .src-tabs-head > .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 窄屏：长文件名允许在列表内折行，避免撑出页面 */
@media (max-width: 767px) {
  .nether-spec-reference {
    overflow-wrap: anywhere;
  }
}

/* 亮色模式：提升复制按钮文字对比度 */
@media (prefers-color-scheme: light) {
  .dungeon-copy-gd.n-button,
  .dungeon-copy-gd.n-button :deep(.n-button__content),
  .dungeon-copy-dimension.n-button,
  .dungeon-copy-dimension.n-button :deep(.n-button__content),
  .dungeon-copy-secret.n-button,
  .dungeon-copy-secret.n-button :deep(.n-button__content) {
    color: #075985 !important;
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
h1, h2, h3 {
  overflow-wrap: anywhere;
}
button:not(.n-button) {
  max-width: 100%;
  overflow-wrap: anywhere;
}
:deep(.n-pagination),
.n-pagination {
  flex-wrap: wrap;
  justify-content: center;
  row-gap: 6px;
  max-width: 100%;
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

/* 迷宫固定尺寸地块在窄屏和中屏下会超出容器，改为等比例收缩 */
.dungeon-map-grid {
  width: 100%;
  max-width: 23rem;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  box-sizing: border-box;
}
.dungeon-map-grid .dungeon-tile {
  width: 100%;
  height: auto;
  aspect-ratio: 1;
  min-width: 0;
}
@media (max-width: 420px) {
  .dungeon-map-grid {
    padding: 0.5rem;
    gap: 0.25rem;
  }
}
.dungeon-detail-trigger:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: -3px;
  border-radius: 0.5rem;
}
@media (prefers-color-scheme: light) {
  .dungeon-detail-trigger:focus-visible {
    outline-color: #1d4ed8;
  }
}

/* 地宫层级筛选与搜索：覆盖 Naive UI 输入框默认的整行宽度，空间不足时整组换行。 */
.dungeon-filter-bar {
  width: 100%;
  min-width: 0;
}
.dungeon-tier-filters {
  flex: 1 1 36rem;
  min-width: 0;
  max-width: 100%;
}
.dungeon-tier-filters > button {
  flex: 0 0 auto;
  white-space: nowrap;
  overflow-wrap: normal;
  word-break: normal;
  writing-mode: horizontal-tb;
}
.dungeon-filter-bar :deep(.n-input.dungeon-search) {
  flex: 0 0 auto;
  width: 100%;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
}
@media (min-width: 768px) {
  .dungeon-filter-bar :deep(.n-input.dungeon-search) {
    width: 15rem;
    margin-left: auto;
  }
}
@media (max-width: 767px) {
  .dungeon-tier-filters {
    flex: 1 1 100%;
  }
}
.dungeon-card-grid > div {
  min-width: 0;
}


/* 统一键盘焦点环、亮色警示次级按钮悬停对比度与减少动态效果支持 */
.dungeons-view :is(a, button, [role="button"], [role="tab"], input, select, textarea, [tabindex="0"]):focus-visible {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .dungeons-view :is(a, button, [role="button"], [role="tab"], input, select, textarea, [tabindex="0"]):focus-visible {
    outline-color: #0284c7;
  }
  .dungeons-view :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .dungeons-view :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .dungeons-view *,
  .dungeons-view *::before,
  .dungeons-view *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
</style>
