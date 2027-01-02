<template>
  <div class="systems-page p-4 max-w-7xl mx-auto space-y-8">
    <!-- 头部横幅 -->
    <div class="text-center">
      <n-tag type="info" size="small" round class="hero-version-tag mb-2">VBLE Core Systems, Save Migration v1-v5 &amp; VOL.25 Precedence DAG Studio v2.2.368</n-tag>
      <h1 class="text-3xl font-extrabold text-glow-cyan mb-2">全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊</h1>
      <p class="text-gray-400 max-w-2xl mx-auto text-sm">
        系统解析 49 层深渊斗技场规则、三层防崩溃持久化架构、音频总线 DSP 滤波器、ATB 动态调度管线、零拷贝环形跨线程调度与内存防泄漏沙盒体系
      </p>
      <div class="flex flex-wrap justify-center gap-2 mt-3">
        <n-button size="small" type="warning" secondary @click="scrollToVol08Vol25Studio">
          🏛️ VOL.08 存档迁移/通关计分 &amp; VOL.25 裁决总纲
        </n-button>
        <n-button size="small" type="success" secondary @click="scrollToMicrosecondMainLoopStudio">
          ⚡ 微秒主循环与内存稳态工坊
        </n-button>
        <n-button size="small" type="primary" secondary @click="scrollToEcsBusStudio">
          ⚙️ 快速切入底层 ECS 实体组件与微秒总线工坊
        </n-button>
        <n-button size="small" type="info" secondary @click="scrollToMultithreadStudio">
          🧵 跨线程沙盒工坊
        </n-button>
        <router-link custom to="/vble/docs/08_SYSTEM_ARCHITECTURE" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="primary" secondary class="vble-nav-link">
            📖 系统架构白皮书 (VOL.08)
          </n-button>
        </router-link>
        <router-link custom to="/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="warning" secondary class="vble-nav-link">
            🏛️ 游戏设计总纲 (VOL.25)
          </n-button>
        </router-link>
        <router-link custom to="/vble/updates" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="info" secondary class="vble-nav-link">
            🔄 查看最新开发日志
          </n-button>
        </router-link>
      </div>
    </div>

    <!-- Godot功能更新区域 -->
    <div class="p-3.5 rounded-lg bg-slate-900/70 border border-cyan-600/40 text-xs text-gray-300 space-y-2">
      <div class="font-bold text-cyan-300 mb-2 flex items-center gap-1.5">
        <span>⌨️</span> Godot功能更新（据开发通知）
      </div>
      <div class="space-y-1.5 leading-relaxed">
        <router-link
          v-for="notice in systemsGodotNotices"
          :key="notice.id"
          :to="'/vble/godot-notices/' + notice.id"
          class="godot-notice-link block rounded-md px-1 py-0.5 -mx-1 transition-colors hover:bg-slate-800/60 focus:outline-none focus-visible:ring-2 focus-visible:ring-cyan-400/80"
        >
          • <strong :class="notice.titleClass">{{ notice.title }}</strong>：{{ notice.summary }}
          <span class="text-cyan-400/80 text-[10px] ml-1">详情 →</span>
        </router-link>
      </div>
    </div>

    <!-- VOL.08 §5-§8 存档版本迁移链 (v1->v5)、通关 S/A/B/C 计分器与 VOL.25 五层架构裁决总纲工坊 (v2.2.368) -->
    <div
      id="vol08-vol25-contract-studio"
      class="rounded-2xl border border-cyan-500/30 bg-gradient-to-br from-slate-950 via-cyan-950/15 to-slate-900 p-4 sm:p-5 space-y-4"
    >
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-mono font-bold">
              VOL.08 §5-§8 &amp; VOL.25 §5-§7 CONTRACT
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/40 text-xs font-mono font-bold">
              schema_version v1→v5 · SAVE-E01~05 · 五层依赖 DAG
            </span>
          </div>
          <h2 class="text-base sm:text-lg font-extrabold text-white">
            🏛️ VOL.08 存档迁移链 (v1→v5) / 通关 S 级计分器 &amp; VOL.25 五层架构裁决优先级与跨卷一致性总账
          </h2>
        </div>
        <div @keydown="onContractTabKeydown" role="tablist" aria-label="VOL.08 与 VOL.25 架构合同切换" class="flex flex-wrap gap-1.5 audit-tab-bar">
          <button
            id="systems-tab-vol08"
            type="button"
            role="tab"
            :aria-selected="vol08Vol25Tab === 'vol08'"
            aria-controls="systems-panel-vol08" :tabindex="vol08Vol25Tab === 'vol08' ? 0 : -1"
            class="systems-contract-tab px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol08Vol25Tab === 'vol08' ? 'systems-contract-tab--cyan bg-cyan-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol08Vol25Tab = 'vol08'"
          >
            💾 VOL.08 存档迁移 (v1→v5) 与通关评级计分器
          </button>
          <button
            id="systems-tab-vol25"
            type="button"
            role="tab"
            :aria-selected="vol08Vol25Tab === 'vol25'"
            aria-controls="systems-panel-vol25" :tabindex="vol08Vol25Tab === 'vol25' ? 0 : -1"
            class="systems-contract-tab px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol08Vol25Tab === 'vol25' ? 'systems-contract-tab--amber bg-amber-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol08Vol25Tab = 'vol25'"
          >
            🏛️ VOL.25 五层架构 DAG 与跨卷一致性总账
          </button>
        </div>
      </div>

      <!-- Tab 1: VOL.08 存档版本迁移链、错误码与通关评级计分器 -->
      <div v-if="vol08Vol25Tab === 'vol08'" id="systems-panel-vol08" tabindex="0" role="tabpanel" aria-labelledby="systems-tab-vol08" class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="font-bold text-cyan-300 text-sm">💾 §5.1 存档版本逐级迁移链 (v1→v5) &amp; §7 SAVE-E01~05 错误码</div>
          <div class="space-y-1.5">
            <div
              v-for="step in vol08SaveMigrations"
              :key="step.step"
              class="systems-migration-row p-2 rounded bg-slate-900/90 border border-slate-800 flex flex-wrap items-center justify-between gap-2 text-[11px]"
            >
              <span class="font-mono font-bold text-cyan-300 shrink-0">{{ step.step }}</span>
              <span class="min-w-0 text-white">{{ step.rule }}</span>
              <span class="min-w-0 max-w-full text-gray-400 text-[10px] break-words">{{ step.fallback }}</span>
            </div>
          </div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5 pt-1">
            <div
              v-for="err in vol08SaveErrors"
              :key="err.code"
              class="p-2 rounded bg-slate-900/80 border border-slate-800 text-[11px]"
            >
              <div class="flex flex-wrap items-center justify-between gap-1">
                <span class="font-mono font-bold text-rose-300">{{ err.code }}</span>
                <span class="text-amber-300">{{ err.toast }}</span>
              </div>
              <div class="text-gray-400 text-[10px] mt-0.5">{{ err.action }}</div>
            </div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-rose-500/25 space-y-2 text-[11px]">
            <div class="font-bold text-rose-200">SAVE-E02 / SYS-AC-03 读档版本闸门推演</div>
            <div class="flex justify-between"><label for="systems-save-schema-sample" class="text-gray-400">样本 schema_version</label><span class="font-mono text-amber-300">{{ saveSchemaSample }}</span></div>
            <input id="systems-save-schema-sample" name="systems-save-schema-sample" aria-label="样本 schema_version" v-model.number="saveSchemaSample" type="range" min="1" max="99" step="1" class="w-full accent-rose-400 cursor-pointer" />
            <div class="font-mono" :class="saveSchemaVerdict.ok ? 'text-emerald-300' : 'text-rose-300'">{{ saveSchemaVerdict.msg }}</div>
            <div class="text-[10px] text-gray-500">当前链最新 = 5。默认可试 99 触发拒绝。展示台不是真实读档。</div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-emerald-500/25 space-y-2 text-[11px]">
            <div class="font-bold text-emerald-200">SYS-AC-02 逐级迁移推演（载入 v1～v4 样本）</div>
            <div class="flex flex-wrap gap-1.5">
              <button v-for="v in [1, 2, 3, 4]" :key="v" type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="mig08Load(v)">载入 v{{ v }} 样本</button>
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="mig08Step">迁移下一级</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="mig08Reset">重置</button>
            </div>
            <div class="font-mono text-gray-200" data-mig-state>{{ mig08From ? '样本 v' + mig08From + ' · 当前 schema_version ' + mig08Cur : '尚未载入样本' }}</div>
            <div class="font-mono text-gray-300" data-mig-fields>字段：{{ mig08Fields.length ? mig08Fields.join('，') : '—' }}</div>
            <div class="font-mono text-amber-200" data-mig-bak>备份：{{ mig08Bak || '—' }}</div>
            <ol class="text-[10px] text-gray-400 list-decimal pl-4 space-y-0.5"><li v-for="(h, i) in mig08Log" :key="i">{{ h }}</li></ol>
            <div class="text-[10px] text-gray-500">§5.1：按版本逐级迁移，禁止跨版本直接映射。v1→v2 补写 checksum（算法未规定，不写算法名）；v2→v3 补 quest_progress = {}；v3→v4 按已解锁载具写入各载具默认停靠点到 vehicle_positions（默认点内容未给出，不列坐标；默认点缺失时写入最近城镇）；v4→v5 补 mognet_letters_delivered = 0、piano_tier = 0。迁移前复制原文件为 slot_N.v{old}.bak，成功后保留最近 1 份备份。展示台不是真实读档或写盘。</div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-cyan-500/25 space-y-2 text-[11px]">
            <div class="font-bold text-cyan-200">§5.2 Autosave Slot 0 · 30 秒节流 / 禁写态（SYS-AC-04 / 05）</div>
            <div role="group" aria-label="自动存档场景" class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                :class="autosaveContext === 'idle' ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                :aria-pressed="autosaveContext === 'idle'" @click="autosaveContext = 'idle'">可操作（空闲）</button>
              <button type="button" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                :class="autosaveContext === 'battle' ? 'bg-rose-500 text-slate-950 border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                :aria-pressed="autosaveContext === 'battle'" @click="autosaveContext = 'battle'">战斗中</button>
              <button type="button" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                :class="autosaveContext === 'cutscene' ? 'bg-rose-500 text-slate-950 border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                :aria-pressed="autosaveContext === 'cutscene'" @click="autosaveContext = 'cutscene'">过场中</button>
              <button type="button" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                :class="autosaveContext === 'boarding' ? 'bg-rose-500 text-slate-950 border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                :aria-pressed="autosaveContext === 'boarding'" @click="autosaveContext = 'boarding'">Boarding</button>
            </div>
            <div class="flex justify-between"><label for="systems-autosave-since-last" class="text-gray-400">距上次自动存档（秒）</label><span class="font-mono text-amber-300">{{ autosaveSinceLast }}s</span></div>
            <input id="systems-autosave-since-last" name="systems-autosave-since-last" aria-label="距上次自动存档（秒）" v-model.number="autosaveSinceLast" type="range" min="0" max="60" step="1" class="w-full accent-cyan-400 cursor-pointer" />
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="tryAutosave('map')">进入新地图</button>
              <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="tryAutosave('boss')">首领战前（免节流）</button>
              <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="tryAutosave('beat')">主线 Beat 推进</button>
              <button type="button" class="px-2 py-1 rounded bg-slate-900 border border-slate-700 text-gray-200 cursor-pointer" @click="tryAutosave('key')">获得关键道具</button>
            </div>
            <div class="font-mono" :class="autosaveLast.ok ? 'text-emerald-300' : 'text-rose-300'">{{ autosaveLast.msg }}</div>
            <div class="text-[10px] text-gray-500">展示台：写入计数 {{ autosaveWriteCount }}（非真实 Slot 0 I/O）。SYS-AC-04：10 秒内连切地图应只写 1 次。</div>
          </div>
           <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-amber-500/25 space-y-2 text-[11px]">
             <div class="font-bold text-amber-200">SAVE-E05 无效地图 / 道具 ID 读档丢弃推演</div>
             <div class="flex flex-wrap gap-3">
               <label class="flex items-center gap-1.5 cursor-pointer"><input id="systems-e05-bad-map" name="systems-e05-bad-map" type="checkbox" v-model="e05BadMap" class="accent-amber-400" /><span>存档引用了不存在的地图 ID</span></label>
               <label class="flex items-center gap-1.5 cursor-pointer"><input id="systems-e05-bad-item" name="systems-e05-bad-item" type="checkbox" v-model="e05BadItem" class="accent-amber-400" /><span>存档引用了不存在的道具 ID</span></label>
             </div>
             <div class="flex flex-wrap gap-1.5">
               <button type="button" class="px-2 py-1 rounded border border-amber-500/50 bg-amber-900/40 text-amber-100 cursor-pointer" @click="e05Load">读档</button>
               <button type="button" class="px-2 py-1 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="e05Reset">重置</button>
             </div>
             <div v-if="e05Loaded" class="space-y-1 font-mono">
               <div v-if="e05BadMap || e05BadItem" class="text-amber-300">提示：「部分数据无法识别」</div>
               <div v-else class="text-emerald-300">读档完成：地图与道具引用均有效</div>
               <div class="text-gray-300">保留的引用：{{ e05Kept.join('、') }}</div>
               <div v-if="e05Discarded.length" class="text-rose-300">已丢弃：{{ e05Discarded.join('、') }}</div>
               <div v-for="(l, i) in e05Log" :key="i" class="text-[10px] text-gray-400">日志：{{ l }}</div>
             </div>
             <div class="text-[10px] text-gray-500">§7：引用了不存在的地图 / 道具 ID → 提示「部分数据无法识别」，丢弃无效引用并记录日志。引用只用「地图引用」「道具引用」泛称，不编造具体 ID。展示台不是真实读档。</div>
           </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-amber-300 text-sm">🏆 §6 通关评级计分公式推演器 (SYS-AC-06)</span>
            <span class="px-2.5 py-0.5 rounded font-mono font-black text-sm bg-amber-500/20 text-amber-300 border border-amber-500/40">
              {{ simClearRankResult.rank }} 级 ({{ simClearRankResult.score }} 分)
            </span>
          </div>
          <div class="grid grid-cols-2 gap-3">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">通关耗时 (hours):</span>
                <span class="font-mono text-white">{{ simClearHours }}h</span>
              </div>
              <n-slider id="systems-sim-clear-hours" name="systems-sim-clear-hours" v-control-id v-control-label="'通关耗时 (hours)'" v-model:value="simClearHours" :min="15" :max="75" :step="1" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">宝箱收集率 (R_chest):</span>
                <span class="font-mono text-cyan-300">{{ simChestRate }}%</span>
              </div>
              <n-slider id="systems-sim-chest-rate" name="systems-sim-chest-rate" v-control-id v-control-label="'宝箱收集率 (R_chest)'" v-model:value="simChestRate" :min="0" :max="100" :step="1" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">图鉴完成率 (R_codex):</span>
                <span class="font-mono text-emerald-300">{{ simCodexRate }}%</span>
              </div>
              <n-slider id="systems-sim-codex-rate" name="systems-sim-codex-rate" v-control-id v-control-label="'图鉴完成率 (R_codex)'" v-model:value="simCodexRate" :min="0" :max="100" :step="1" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">团灭次数 (wipes):</span>
                <span class="font-mono text-rose-300">{{ simWipeCount }} 次</span>
              </div>
              <n-slider id="systems-sim-wipe-count" name="systems-sim-wipe-count" v-control-id v-control-label="'团灭次数 (wipes)'" v-model:value="simWipeCount" :min="0" :max="15" :step="1" />
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 font-mono text-[11px]">
            <div>Score = 30·T ({{ simClearRankResult.tPart }}) + 30·R_chest ({{ simClearRankResult.cPart }}) + 30·R_codex ({{ simClearRankResult.xPart }}) + 10·W ({{ simClearRankResult.wPart }})</div>
            <div class="text-emerald-300 font-sans">
              🎁 <strong>二周目与彩蛋奖励：</strong>{{ simClearRankResult.reward }}
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol08-ngplus>
            <div class="font-bold text-violet-300 text-sm">📜 §4.3 通关评价与二周目继承规则（原文展示）</div>
            <div class="text-gray-300">通关评级结算：根据主线完成时间、全宝箱收集率、图鉴解锁率与团灭次数，评定 S / A / B / C 终极通关徽章。</div>
            <div class="text-gray-300">隐藏开发者客房（Dev Room）：达成 S 级评价后，可在幻影之村后院开启通往开发者彩蛋客房的隐藏通道，与制作团队 NPC 对话并获取纪念神器。</div>
            <div class="text-amber-200">二周目继承（NG+）— 允许继承：全部图鉴进度、成就徽章、累计金币、已领悟的青魔法与回忆士记忆碎片。</div>
            <div class="text-amber-200">二周目继承（NG+）— 可选重置：等级与装备（可勾选“继承”开启无双割草，或“重置”开启硬核限制挑战模式）。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §4.3 原文展示；§6 分数区间与公式仍以上方计分器为准。不得把「全继承特权」写成合同。</div>
            <div class="font-bold text-violet-200 text-[11px]">§4.3 段落后 2026-10-22 跳字表现首段接入备忘（原文照录）</div>
            <div class="text-gray-400 italic">2026-10-22 跳字表现首段接入：现有逐hit正HP结果strict critical放大150%与金轮廓，finite element_multiplier&gt;1附WEAK，同根数字生命周期；calculated显示值不作实伤资格。原数字接口/计时/伤害/AI/ATB/random不改，正伤反击缺原数字及状态/反射/合批放电未扩。新4/4、467与邻域30/31、1026/1027零引擎诊断；旧吸魔结算hits空一项在改前三源baseline仍3/4同败，不称邻域全过。证据 docs/verification/damage-number-badges-20261022，未自然战斗或真人视觉验收。</div>
            <div class="text-gray-400 italic">说明：上一段是 2026-10-22 引擎跳字徽章首段接入备忘，紧接在 §4.3 通关评价条文之后，不属于「S/A/B/C 通关徽章」或二周目继承规则。官网推演台对照见 §9；本备忘原文不改。</div>
            <div class="text-[10px] text-gray-500" data-vol08-note-original>以上按 VOL.08 原文照录。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs lg:col-span-2" data-vol08-clear-rank>
            <div class="font-bold text-amber-300 text-sm">🏅 §6 通关评级计分公式（原文展示）</div>
            <div class="font-mono text-cyan-200 text-[11px]">Score = 30·T + 30·R_chest + 30·R_codex + 10·W</div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-1.5">
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">T 时间分：clamp((60 − hours) / 30, 0, 1)；30 小时内满分，60 小时以上 0 分</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">R_chest 宝箱率：已开宝箱 / 总宝箱（0～1）</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">R_codex 图鉴率：四大图鉴平均完成率（0～1）</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">W 团灭分：max(0, 1 − wipes/10)；0 次满分，10 次以上 0 分</div>
            </div>
            <div class="text-gray-300">评级：S ≥ 90（开启开发者客房 + 纪念神器）；A 75～89（二周目初始金币 ×2）；B 50～74（×1.5）；C &lt; 50（无）。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §6 原文展示；S 级客房地点等叙述以 §4.3 为准。上方计分器仍是计算器，不是引擎通关验收。</div>
            <div class="text-gray-400 italic">官网通关评级推演器对照见本卷 §10。S 级客房地点等叙述以 §4.3 为准；§6 分数区间与公式以本节为准。</div>
            <div class="text-[10px] text-gray-500" data-vol08-note-original>以上按 VOL.08 原文照录。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs lg:col-span-2" data-vol08-errors>
            <div class="font-bold text-rose-300 text-sm">⚠️ §7 存档错误码约定（原文展示）</div>
            <div tabindex="0" role="region" aria-label="数据表格：VOL.08 §7 存档错误码约定" class="overflow-x-auto">
              <table class="m-scroll-table w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-rose-200 border-b border-slate-700">
                    <th scope="col" class="py-1 pr-2">错误码</th>
                    <th scope="col" class="py-1 pr-2">含义</th>
                    <th scope="col" class="py-1 pr-2">玩家可见提示</th>
                    <th scope="col" class="py-1">处理</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">SAVE-E01</td><td class="py-1 pr-2 text-white">checksum 不匹配</td><td class="py-1 pr-2 text-gray-300">「存档数据已损坏」</td><td class="py-1 text-gray-300">尝试读取 .bak，失败则标记槽位损坏</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">SAVE-E02</td><td class="py-1 pr-2 text-white">版本过高</td><td class="py-1 pr-2 text-gray-300">「存档来自更新版本」</td><td class="py-1 text-gray-300">拒绝读取</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">SAVE-E03</td><td class="py-1 pr-2 text-white">磁盘写入失败</td><td class="py-1 pr-2 text-gray-300">「保存失败，请检查存储空间」</td><td class="py-1 text-gray-300">保留 .tmp，不覆盖原档</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">SAVE-E04</td><td class="py-1 pr-2 text-white">坐标非法</td><td class="py-1 pr-2 text-gray-300">无提示</td><td class="py-1 text-gray-300">触发 Safe Landing Fallback</td></tr>
                  <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 font-mono text-amber-200">SAVE-E05</td><td class="py-1 pr-2 text-white">引用了不存在的地图 / 道具 ID</td><td class="py-1 pr-2 text-gray-300">「部分数据无法识别」</td><td class="py-1 text-gray-300">丢弃无效引用并记录日志</td></tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §7 原文展示；仍非真实读档。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol08-encyclopedias>
            <div class="font-bold text-cyan-300 text-sm">📚 §4.1 四大图鉴卷轴（原文展示）</div>
            <div class="text-gray-300">1. 魔物图鉴（Bestiary）：记录 128 种怪物的击败次数、弱点、掉落与偷盗槽位。</div>
            <div class="text-gray-300">2. 职业特技图鉴（Job Codex）：记录全部 48 职业特技与融合技解锁状态。</div>
            <div class="text-gray-300">3. 装备图鉴（Arsenal）：已获得的武器、防具与饰品属性。</div>
            <div class="text-gray-300">4. 地理游记（World Atlas）：全球城镇、迷宫与隐藏森林探索率。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §4.1 原文展示；条数与名称以本卷为准，不与导航栏魔物图鉴「148 怪」等入口计数混写为同一合同。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol08-i18n>
            <div class="font-bold text-emerald-300 text-sm">🌐 §4.2 多语言国际化排版规范（原文展示）</div>
            <div class="text-gray-300">采用 JSON 字典键值对映射，全面覆盖简体中文（zh_CN）、繁体中文（zh_TW）、英语（en_US）与日语（ja_JP）。</div>
            <div class="text-gray-300">文本渲染器内置动态折行（Dynamic Word Wrapping）与多字节字符防截断算法，确保英文长单词不发生中途截断、日文平假名自然换行。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §4.2 原文展示；本块不是可切换语言的运行时，亦不声称门户已接通四语包。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol08-audio-buses>
            <div class="font-bold text-amber-300 text-sm">🔊 §2.1 音量分轨与混音总线（原文展示）</div>
            <div class="font-mono text-[11px] text-gray-300 whitespace-pre-wrap leading-relaxed">Master
├── BGM（背景音乐总线）- 音量可调节，支持双音轨 0.8s 交叉淡入淡出（Crossfade）
├── SFX（音效总线）- UI 点击、挥剑击中、法术爆炸、雷达脉冲
└── Voice/Fanfare（号角与特写总线）- 战斗胜利、夜宿曲、升级全屏特写</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §2.1 原文展示；本块不是可调音量的混音台运行时。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs" data-vol08-boss-bgm>
            <div class="font-bold text-rose-300 text-sm">🎵 §2.2 战斗音轨解耦与首领战独立 BGM（原文展示）</div>
            <div class="text-gray-300">普通杂兵遭遇战：播放激昂经典战歌（BATTLE_BGM_STREAM）。</div>
            <div class="text-gray-300">剧情首领与 Boss 战：彻底解耦并独立切入终极首领专用曲（BOSS_BGM_STREAM，如 final_battle_legend_2.mp3）。</div>
            <div class="text-gray-300">战后结算：无缝切入胜利号角，关闭结算弹窗后平滑淡入回原场景环境 BGM。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §2.2 原文展示；不播放实机音频流。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol08-viewport>
            <div class="font-bold text-sky-300 text-sm">🖥️ §1.1 分辨率与视口适配架构（原文展示）</div>
            <div class="text-gray-300">基准设计视口：1280 × 1080（像素完美缩放，支持 16:9 与 4:3 边界自适应）。</div>
            <div class="text-gray-300">视口缩放模式：Godot 4.6 stretch_mode = canvas_items，aspect = expand，保证像素字体与精灵立绘不失真。</div>
            <div class="text-gray-300">经典蓝金配色规范 — 底板主色：深海渐变暗蓝 #0b1a30 到 #142d54；边框金线：双层发光金 #d4af37，内阴影深度 2px；选中高亮光标：白色闪烁三角指示箭，高亮边框渐变白金光环。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §1.1 原文展示；本块不是引擎视口设置面板。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol08-hp-damper>
            <div class="font-bold text-lime-300 text-sm">💚 §1.2 战斗生命值衰减阻尼与伤害数字漂浮（原文展示）</div>
            <div class="text-gray-300">血条阻尼双层渲染（HP Damper）：顶层瞬间掉落至真实生命值（绿色/黄色）；底层红白警示缓冲条以 1.5s 线性阻尼缓动回退，给玩家直观的受创沉浸感。</div>
            <div class="text-gray-300">跳字系统：暴击伤害字体放大 150%，带金黄轮廓；弱点伤害标记“WEAK”标签；受到吸收伤害显示绿色向上浮动。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §1.2 原文展示；跳字徽章资格推演仍见属性页 §9 工坊，勿与通关 S/A/B/C 徽章混读。</div>
            <div class="text-gray-400 italic">官网跳字徽章推演台对照见本卷 §9。2026-10-22 引擎首段实装备忘位于 §4.3 段落后（不是通关评级「徽章」条款），勿把两处「徽章」读成同一对象。</div>
            <div class="text-[10px] text-gray-500" data-vol08-note-original>以上按 VOL.08 原文照录。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-indigo-500/30 space-y-2 text-xs" data-vol08-save-slots>
            <div class="font-bold text-indigo-300 text-sm">💾 §3.1 3 槽位数据结构与校验和（原文字段展示）</div>
            <div class="text-gray-300">槽位字段照录：slot_id、save_time、checksum、current_beat、play_time_seconds、gold、map_context（map_id / player_position / facing_direction）、party、inventory、bestiary_flags、quest_progress。</div>
            <div class="font-mono text-[11px] text-cyan-200 whitespace-pre-wrap leading-relaxed">{
  "slot_id": 1,
  "save_time": "2026-09-07T20:30:00",
  "checksum": "a1b2c3d4e5f6...",
  "current_beat": 42,
  "play_time_seconds": 38400,
  "gold": 125000,
  "map_context": { "map_id": "res://scene/map/other_cave_scene.tscn", "player_position": [440.0, 550.0], "facing_direction": "down" }
}</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §3.1 原文示例字段展示；checksum 算法未在本卷规定，不得写成 SHA-256 合同。本块不是真实读档写盘。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-indigo-500/30 space-y-2 text-xs" data-vol08-save-json-full-original>
            <div class="font-bold text-indigo-300 text-sm">💾 §3.1 3 槽位数据结构与校验和（JSON 原文照录）</div>
            <div tabindex="0" role="region" aria-label="VOL.08 §3.1 3 槽位数据结构 JSON 示例" class="font-mono text-[11px] text-cyan-200 whitespace-pre overflow-x-auto leading-relaxed">{
  "slot_id": 1,
  "save_time": "2026-09-07T20:30:00",
  "checksum": "a1b2c3d4e5f6...",
  "current_beat": 42,
  "play_time_seconds": 38400,
  "gold": 125000,
  "map_context": {
    "map_id": "res://scene/map/other_cave_scene.tscn",
    "player_position": [440.0, 550.0],
    "facing_direction": "down"
  },
  "party": [
    {
      "id": "sol",
      "level": 255,
      "job_id": "freelancer",
      "hp": 65535,
      "max_hp": 65535,
      "mp": 9999,
      "max_mp": 9999,
      "stats": {"str": 9999, "agi": 9999, "vit": 9999, "spr": 9999, "mag": 9999},
      "equipment": {"r_hand": "excalibur", "l_hand": "genji_shield", "head": "genji_helm", "body": "genji_armor", "acc": "ribbon"}
    }
  ],
  "inventory": {"items": {}, "key_items": []},
  "bestiary_flags": {},
  "quest_progress": {}
}</div>
            <div class="text-[10px] text-gray-500">以上按 VOL.08 §3.1 原文照录完整 JSON 示例，含上方摘录未展开的 party（含 stats 与 equipment）、inventory、bestiary_flags 与 quest_progress。checksum 算法未在本卷规定，不得写成 SHA-256 合同。本块不是真实读档写盘。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol08-save-failover>
            <div class="font-bold text-fuchsia-300 text-sm">🛡️ §3.2 容灾备份与防卡模回弹（原文展示）</div>
            <div class="text-gray-300">每次写盘采用“写临时文件 .tmp -> 校验完整性 -> 原子重命名覆盖”机制，杜绝断电坏档。</div>
            <div class="text-gray-300">读档时若检测到角色坐标处于非法碰撞块内部，自动触发安全区坐标重置（Safe Landing Fallback）。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §3.2 原文展示；与上方存档迁移/自动存档推演互补，仍非真实 I/O。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs lg:col-span-2" data-vol08-save-migrate>
            <div class="font-bold text-sky-300 text-sm">📦 §5.1 存档版本迁移链（原文展示）</div>
            <div class="text-gray-300">存档根节点 schema_version（整数，单调递增）。读档时按版本逐级迁移，禁止跨版本直接映射：v1（无 checksum）→ v2（增加 checksum）→ v3（增加 quest_progress）→ v4（增加 vehicle_positions）→ v5（增加 mognet / piano 字段，当前）。</div>
            <div class="text-gray-300">v1→v2 补写 checksum；v2→v3 quest_progress 缺省 {}；v3→v4 vehicle_positions 按已解锁载具写入默认停靠点（缺失则最近城镇）；v4→v5 mognet_letters_delivered = 0、piano_tier = 0。</div>
            <div class="text-gray-300">迁移前复制 slot_N.v{old}.bak，成功后保留最近 1 份。版本高于当前客户端时拒绝读取并提示「存档来自更新版本」，不得降级解析。</div>
            <div class="space-y-1" data-vol08-save-migration-original>
              <div class="font-bold text-cyan-100 text-[11px]">5.1 存档版本号与迁移链（原文照录）</div>
              <div class="text-gray-300">存档根节点新增 schema_version（整数，单调递增）。读档时按版本逐级迁移，禁止跨版本直接映射：</div>
              <div tabindex="0" role="region" aria-label="数据表格：5.1 存档版本号与迁移链" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
                <thead><tr class="text-sky-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">迁移步骤</th><th scope="col" class="py-1 pr-2">处理规则</th><th scope="col" class="py-1 pr-2">失败策略</th></tr></thead>
                <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">v1 → v2</td><td class="py-1 pr-2">计算并补写 checksum</td><td class="py-1 pr-2">不可能失败</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">v2 → v3</td><td class="py-1 pr-2">quest_progress 缺省为 {}</td><td class="py-1 pr-2">—</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">v3 → v4</td><td class="py-1 pr-2">vehicle_positions 按已解锁载具写入各载具默认停靠点</td><td class="py-1 pr-2">默认点缺失时写入最近城镇</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">v4 → v5</td><td class="py-1 pr-2">mognet_letters_delivered = 0, piano_tier = 0</td><td class="py-1 pr-2">—</td></tr>
                </tbody></table></div>
              <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
                <li>迁移前先把原文件复制为 slot_N.v{old}.bak，迁移成功后保留最近 1 份备份。</li>
                <li>存档版本高于当前客户端支持版本时，拒绝读取并提示「存档来自更新版本」，不得尝试降级解析。</li>
              </ul>
              <div class="text-[10px] text-gray-500">按 VOL.08 §5.1 导语、迁移步骤表与两条说明原文照录；上方三行是摘录。checksum 算法本节未规定，不补写。</div>
            </div>
            <div class="font-bold text-gray-200 text-[11px]">§5.1 存档版本迁移链流程图（mermaid 源码照录）</div>
            <pre tabindex="0" role="region" aria-label="VOL.08 §5.1 存档版本迁移链流程图源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol08-migrate-graph>flowchart LR
    V1["v1 初版 (无 checksum)"] --&gt; V2["v2 增加 checksum"]
    V2 --&gt; V3["v3 增加 quest_progress"]
    V3 --&gt; V4["v4 增加 vehicle_positions"]
    V4 --&gt; V5["v5 增加 mognet / piano 字段 (当前)"]</pre>
            <div class="text-[10px] text-gray-500">按 VOL.08 §5.1 原文展示；checksum 算法本节未规定，不补写。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs lg:col-span-2" data-vol08-autosave>
            <div class="font-bold text-cyan-300 text-sm">⏱ §5.2 自动存档槽 Slot 0（原文展示）</div>
            <div class="text-gray-300">自动存档独立于 3 个手动槽位，使用 Slot 0，玩家不可手动覆盖。</div>
            <div class="grid grid-cols-1 md:grid-cols-2 gap-1.5">
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">进入新地图（城镇 / 迷宫 / 世界地图切换）：场景加载完成、玩家可操作后 1 帧写入</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">首领战开始前：进入首领战过场前写入，团灭后可「从首领战前重试」</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">主线 Beat 推进：current_beat 变化时写入</div>
              <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">获得关键道具：key_items 新增时写入</div>
            </div>
            <div class="text-gray-300">节流：两次自动存档间隔不少于 30 秒（首领战前写入不受节流）。战斗中、过场动画中、载具 Boarding 状态中禁止写入。</div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §5.2 原文展示；仍非真实 I/O。</div>
            <div class="text-gray-400 italic">官网系统页对迁移链、错误码与通关评级的推演对照见本卷 §10。那是查表与公式计算器，不是读档迁移或自动存档运行时。跳字徽章对照仍见 §9，本节不重复。</div>
            <div class="text-[10px] text-gray-500" data-vol08-note-original>以上按 VOL.08 原文照录。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs lg:col-span-2" data-vol08-acceptance>
            <div class="font-bold text-lime-300 text-sm">✅ VOL.08 §8 验收标准（原文展示）</div>
            <div tabindex="0" role="region" aria-label="数据表格：VOL.08 §8 验收标准" class="overflow-x-auto">
              <table class="w-full text-left border-collapse text-[11px]">
                <thead>
                  <tr class="text-lime-200 border-b border-slate-700">
                    <th scope="col" class="py-1 pr-2">编号</th>
                    <th scope="col" class="py-1 pr-2">验收项</th>
                    <th scope="col" class="py-1 pr-2">判定方式</th>
                  </tr>
                </thead>
                <tbody>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-01</td>
                    <td class="py-1 pr-2">写盘过程中强制杀进程不产生坏档</td>
                    <td class="py-1 pr-2">1000 次随机时刻中断，原档 100% 可读</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-02</td>
                    <td class="py-1 pr-2">v1 存档可逐级迁移到 v5</td>
                    <td class="py-1 pr-2">准备 v1~v4 样本各 1 份，全部读档成功且字段齐全</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-03</td>
                    <td class="py-1 pr-2">版本过高存档被拒绝</td>
                    <td class="py-1 pr-2">构造 schema_version = 99，提示 SAVE-E02 且不崩溃</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-04</td>
                    <td class="py-1 pr-2">自动存档 30 秒节流生效</td>
                    <td class="py-1 pr-2">10 秒内连续切换 3 张地图，只产生 1 次写入</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-05</td>
                    <td class="py-1 pr-2">战斗 / 过场中不触发自动存档</td>
                    <td class="py-1 pr-2">在战斗中获得关键道具，存档时间戳不变</td>
                  </tr>
                  <tr class="border-b border-slate-800/70 align-top text-gray-300">
                    <td class="py-1 pr-2">SYS-AC-06</td>
                    <td class="py-1 pr-2">评级公式边界正确</td>
                    <td class="py-1 pr-2">30h / 全收集 / 0 团灭 = 100 分 = S</td>
                  </tr>
                </tbody>
              </table>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.08 §8 原文展示；SYS-AC-01～06 是验收清单，展示不代表已通过。</div>
          </div>
        </div>
      </div>

      <!-- Tab 2: VOL.25 五层架构依赖 DAG、三级优先级裁决铁律与跨卷一致性总账 -->
      <div v-else id="systems-panel-vol25" tabindex="0" role="tabpanel" aria-labelledby="systems-tab-vol25" class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2.5">
          <div class="font-bold text-amber-300 text-sm">🏛️ VOL.25 §6 五层架构依赖有向无环图 (L0 → L4) &amp; 裁决铁律</div>
          <div class="space-y-1.5">
            <div
              v-for="layer in vol25ArchitectureLayers"
              :key="layer.code"
              class="p-2 rounded bg-slate-900/90 border border-slate-800"
            >
              <div class="flex items-center justify-between">
                <span class="font-mono font-bold text-cyan-300">{{ layer.code }} · {{ layer.name }}</span>
                <span class="text-[10px] font-mono text-amber-300">{{ layer.volumes }}</span>
              </div>
            </div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800 text-[11px] text-gray-300 space-y-1">
            <div class="font-bold text-white">⚖️ §6.1 规范优先级裁决铁律 (Precedence Rules)：</div>
            <div>1. <strong>P1 最高权：</strong>已批准并带运行验证证据的专项数据合同（VOL.13/14/15/16/23/26）。</div>
            <div>2. <strong>P2 次高权：</strong>实机 Godot 数据表与门户同源配置（<code>mainStoryBeatsConfig.ts</code>、<code>jobsConfig.ts</code> 等）。</div>
            <div>3. <strong>P3 基准权：</strong>主干设计白皮书与专规（VOL.01~12、VOL.17~22、VOL.24）。</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2">
          <div class="font-bold text-cyan-300 text-sm">📋 VOL.25 §7 全域跨卷一致性待裁定总账 (Global Consistency Ledger)</div>
          <div tabindex="0" role="region" aria-label="VOL.25 §7 全域跨卷一致性待裁定总账列表" class="space-y-1.5 max-h-[265px] overflow-y-auto">
            <div
              v-for="item in vol25ConsistencyLedger"
              :key="item.code"
              class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1 text-[11px]"
            >
              <div class="flex items-center justify-between">
                <span class="font-mono font-bold text-amber-300">{{ item.code }} ({{ item.vols }})</span>
                <span class="px-1.5 py-0.5 rounded bg-cyan-500/15 text-cyan-300 text-[10px]">{{ item.domain }}</span>
              </div>
              <div class="text-gray-300">{{ item.diff }}</div>
              <div class="text-emerald-300 font-mono text-[10px]">✔ 当前兜底: {{ item.fallback }}</div>
            </div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol25-consistency-ledger-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.25 §7 全域跨卷一致性待裁定总账（原文照录）</div>
            <div class="text-gray-300">汇总本轮各卷审查发现的跨文档口径差异，供策划与主程统一裁定：</div>
            <div tabindex="0" role="region" aria-label="数据表格：VOL.25 §7 全域跨卷一致性待裁定总账" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">类别</th><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">所在卷</th><th scope="col" class="py-1 pr-2">核心差异摘要</th><th scope="col" class="py-1 pr-2">当前兜底规则</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">叙事</td><td class="py-1 pr-2">WLD-C01</td><td class="py-1 pr-2">VOL.01 / VOL.10</td><td class="py-1 pr-2">12 章 96 节拍（FF5 致敬稿）vs 30 章编年（VOL.10）vs 实机 12 章 44 节拍（mainStoryBeatsConfig.ts）</td><td class="py-1 pr-2">实机节拍与门禁以 44 节拍为唯一真源</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">叙事</td><td class="py-1 pr-2">WLD-C02</td><td class="py-1 pr-2">VOL.01 / VOL.05 / VOL.13</td><td class="py-1 pr-2">主角中英命名混用（Sol/黎川、Nacht/纳哈特、Sarah/塞拉/昼隐、Aigis/艾吉斯）</td><td class="py-1 pr-2">以内部角色 ID（nahart/serah/aigis）映射</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">职业</td><td class="py-1 pr-2">JOB-C01</td><td class="py-1 pr-2">VOL.04 / VOL.14</td><td class="py-1 pr-2">职业总数存在 48 类（VOL.04 §1）、49 职（VOL.14 §2）、26 大（注释）、21 个（jobsConfig.ts 实录）四种说法</td><td class="py-1 pr-2">裁定前 UI 不展示未核实的固定职业总数</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">经济</td><td class="py-1 pr-2">ECO-C01~05</td><td class="py-1 pr-2">VOL.05 / VOL.07</td><td class="py-1 pr-2">诸神之黄昏通用/专属同名、纳哈特加成 50% vs 40%、调合配方表与 mixRecipes.ts 不同源、万灵药商店 vs 赌场</td><td class="py-1 pr-2">见 VOL.05 §7 逐项建议</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">地宫</td><td class="py-1 pr-2">DNG-C01~02</td><td class="py-1 pr-2">VOL.02 / VOL.04 / VOL.05</td><td class="py-1 pr-2">水晶解锁职业归属与 jobsConfig.ts 批次差异；诸神之黄昏神龙守护 vs 暗黑巴哈姆特守护</td><td class="py-1 pr-2">以 jobsConfig.ts 为准</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">首领</td><td class="py-1 pr-2">BOS-C01~03</td><td class="py-1 pr-2">VOL.03 / VOL.23</td><td class="py-1 pr-2">吉尔伽美什 8 战 vs 6 战；翼手龙弱火 vs 弱雷；克拉肯水下大殿属远期规划，不入 VOL.23 首版坠星礁</td><td class="py-1 pr-2">VOL.23 首版严格维持无战斗陆地礁岛</td></tr>
              </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.25 §7 原文照录；各项仍为待裁定，展示原文不表示冲突已关闭。上方卡片是台上摘录，完整条目与当前兜底以本节原文为准。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol25-ledger-portal-notes-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.25 §7 总账下方门户对照说明（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">25_MASTER_GAME_DESIGN_DOCUMENT.md §7</div>
          <div class="text-gray-400 italic">官网系统页工坊（v2.2.368，#vol25-ledger-studio）有本表的展示页签，完整条目与「当前兜底」仍以<strong class="text-gray-100">本节表格</strong>为准。现于页签总账卡片下方按 §7 原文照录本表，各项仍为待裁定，照录不表示冲突已关闭。并在其后再按 §3 / §5 原文照录主干白皮书导航索引与 27 卷编目矩阵。页签已列入 DNG-C01～02；个别兜底措辞若更绝对，<strong class="text-gray-100">不得</strong>当作本表冲突已关闭。同一工坊的存档迁移与通关评级对照写在《08_SYSTEM_ARCHITECTURE.md》<strong class="text-gray-100">§10</strong>，本节不转抄。阅览室检索与跳转用法见本卷 <strong class="text-gray-100">§8</strong>。；同一页签两栏下方按 §1 / §2 原文照录三大核心支柱与核心游玩主循环（含 ASCII 图与 mermaid 源码）；其后按 §6 / §6.1 原文照录五层架构依赖有向无环图（mermaid 源码）与规范优先级裁决铁律</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：一致性总账页签 /vble/systems#vol25-ledger-studio</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">MASTER_GAME_DESIGN_DOCUMENT.md §7（同名别名文件中的较早说明）</div>
          <div class="text-gray-400 italic">官网系统页工坊（v2.2.368）有本表的展示页签，完整条目与「当前兜底」仍以<strong class="text-gray-100">本节表格</strong>为准。页签未列入 DNG-C01～02，且个别兜底措辞更绝对，<strong class="text-gray-100">不得</strong>当作本表冲突已关闭。同一工坊的存档迁移与通关评级对照写在《08_SYSTEM_ARCHITECTURE.md》<strong class="text-gray-100">§10</strong>，本节不转抄。阅览室检索与跳转用法见本卷 <strong class="text-gray-100">§8</strong>。</div>
          <div class="text-[10px] text-gray-500">两份文件的说明原文并排列出；「页签已列入 DNG-C01～02」与「页签未列入 DNG-C01～02」的差异照录保留，不作裁决。展示原文不表示 §7 冲突已关闭。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol25-catalog-index-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.25 §3 新世界主干白皮书矩阵与导航索引、§5 全域 27 卷白皮书完整编目矩阵（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">3. 新世界主干白皮书矩阵与导航索引 (Master Whitepapers Index)</div>
          <div class="text-gray-300">为了彻底解决旧文档体系中 77 份 Markdown 文档存在的碎片化、同题割裂与标准不一问题，新世界架构体系（news-world/new-world/）全面重组为 12 大专业白皮书：</div>
          <div tabindex="0" role="region" aria-label="数据表格：新世界主干白皮书矩阵与导航索引" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">规范白皮书</th><th scope="col" class="py-1 pr-2">核心涵盖主题</th><th scope="col" class="py-1 pr-2">整合的旧世界文档源 (olds-world)</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">01_WORLD_BIBLE_AND_NARRATIVE_DESIGN.md</td><td class="py-1 pr-2">双月宇宙观、光暗双线、世界三阶段演变、全 12 章 96 节拍主线大纲、全域 NPC 行为树与过场演出</td><td class="py-1 pr-2">FINAL_FANTASY_DIMENSIONS_DESIGN_DOCUMENT.md, STORY_PROGRESSION_AND_MAP_CATALOG.md, WORLD_MERGE_AND_LANDSCAPE_SPEC.md, WORLD_MAP_COLLISION_AND_TRAVEL_SPEC.md, NPC_GUIDE.md, DIALOGUE_SCRIPT_AND_CUTSCENE_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">02_DUNGEON_TOPOLOGY_AND_GLOBAL_LOCATIONS.md</td><td class="py-1 pr-2">地下城拓扑导航（含后来增补的地狱/冥界层）、水下氧气倒计时、城堡 10 分钟脱出、双子分歧之塔两翼分队、熔岩陷阱。细则以 olds-world 专规为准，不能覆盖 30 章主线原稿</td><td class="py-1 pr-2">WIND_SHRINE_AND_TITAN_PASS_SPEC.md, TORNA_CANAL_AND_KARLABOS_SPEC.md, WALSE_TOWER_AND_WATER_CRYSTAL_SPEC.md, KARNAK_CASTLE_AND_FIRE_SHIP_SPEC.md, ANCIENT_LIBRARY_SEALED_VAULT_SPEC.md, RONKA_RUINS_AND_EARTH_CRYSTAL_SPEC.md, EXDEATH_CASTLE_AND_KELGER_SPEC.md, ELDER_TREE_AND_MOORE_FOREST_SPEC.md, FORK_TOWER_AND_SPLIT_PARTY_SPEC.md, GREAT_SEA_TRENCH_AND_DEEP_OCEAN_SPEC.md, SUNKEN_TOWER_AND_OXYGEN_SPEC.md, SUBMERSIBLE_TRENCH_AND_UNDERWATER_SPEC.md, FLYING_FORTRESS_AND_SKY_SANCTUARY_SPEC.md, LUNAR_SUBTERRANE_AND_TWIN_MOONS_SPEC.md, DIMENSIONAL_RIFT_AND_VOID_DUNGEON_SPEC.md, VOID_CORE_AND_FINAL_BOSS_SPEC.md, NETHERWORLD_AND_PANDEMONIUM_HELL_SPEC.md 等</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">03_BOSS_TACTICS_AND_BESTIARY_ENCYCLOPEDIA.md</td><td class="py-1 pr-2">14 场核心 Boss 战役多阶段转换与反击轴、吉尔伽美什 8 次宿命战役、欧米茄与神龙隐藏双首领、八岐大蛇破头、怪物 AI 决策树</td><td class="py-1 pr-2">BOSS_GUIDE.md, BESTIARY_AND_ENEMIES_CATALOG.md, COMBAT_AI_AND_TACTICS_SPEC.md, GILGAMESH_ENCOUNTERS_AND_GENJI_SPEC.md, SECRET_EX_DUNGEON_AND_SUPERBOSS_SPEC.md, ONI_ISLE_AND_YAMATA_DUNGEON_SPEC.md, SEALED_TEMPLE_EX_DUNGEON_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">04_JOB_SYSTEM_AND_GROWTH_ARCHITECTURE.md</td><td class="py-1 pr-2">48 类职业进阶树、二刀流/乱打/连续魔/魔法剑核心被动、全谱系融合技、青魔法 30 门研习、回忆士记忆碎片、突破 255 级平滑成长</td><td class="py-1 pr-2">JOB_SYSTEM_SPEC.md, JOB_CAP_BREAK_AND_GROWTH_SPEC.md, MEMORIST_SPEC.md, FUSION_ABILITIES_SPEC.md, BLUE_MAGIC_LEARNING_SPEC.md, SUMMONS_AND_EIDOLONS_SPEC.md, BEASTMASTER_CAPTURE_AND_RELEASE_SPEC.md, THIEF_STEAL_AND_LOOT_SPEC.md, TREASURE_HUNTER_AND_STEAL_TABLE_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">05_EQUIPMENT_REPRESENTATION_AND_MACRO_ECONOMY.md</td><td class="py-1 pr-2">库扎封印之城十二传说神兵、四大远古石板、药师调合配方矩阵、宏观经济金币产销平衡、城镇商店阶梯货架、幻影之村禁忌黑市</td><td class="py-1 pr-2">EQUIPMENT_AND_SHOP_GUIDE.md, LEGENDARY_WEAPONS_AND_RELICS_SPEC.md, SEALED_TEMPLE_AND_WEAPONS_SPEC.md, ANCIENT_SEALS_AND_FOUR_TABLETS_SPEC.md, ITEM_CRAFTING_AND_ALCHEMY_SPEC.md, ECONOMIC_SYSTEM_AND_DROP_RATES_SPEC.md, WANDERING_MERCHANTS_AND_BLACK_MARKET_SPEC.md, MIRAGE_VILLAGE_BLACK_MARKET_EXPEDITION_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">06_TRAVEL_VEHICLES_AND_EXPLORATION_MATRIX.md</td><td class="py-1 pr-2">全维交通网络（步行、帆船、黄白黑胖四色陆行鸟、潜艇海沟潜航、高空飞空艇机动基地）、迷宫半透暗道穿透、勘探者宝箱雷达、野外宿营</td><td class="py-1 pr-2">AIRSHIP_AND_VEHICLES_EXPEDITION_SPEC.md, CHOCOBO_ECOLOGY_AND_TRANSIT_SPEC.md, CHOCOBO_FOREST_AND_RANCH_SPEC.md, SECRET_CHOCOBO_FORESTS_SPEC.md, HIDDEN_PASSAGES_AND_EXPLORATION_SPEC.md, TREASURE_RADAR_AND_COMPASS_SPEC.md, REST_AND_RECOVERY_SYSTEM_SPEC.md, DUNGEON_PUZZLE_AND_MECHANISMS_SPEC.md, DUNGEON_TRAPS_AND_ENVIRONMENTAL_HAZARDS_SPEC.md, PUZZLE_SYSTEM_AND_DUNGEON_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">07_SIDEQUESTS_MINIGAMES_AND_LORE_SECRETS.md</td><td class="py-1 pr-2">全球史诗剧情支线公会悬赏看板、酒馆买醉打听情报、莫古利通信网 Mognet 全套信件、城镇钢琴大师考级、古代斗技场自律单挑下注、娱乐城博彩小游戏</td><td class="py-1 pr-2">SIDE_QUESTS_AND_BOUNTY_SPEC.md, TAVERN_RUMORS_AND_INTEL_SPEC.md, MOGNET_LETTER_AND_POSTMAN_SPEC.md, MOGNET_EXPEDITION_AND_LETTERS_SPEC.md, PIANO_MASTERY_AND_SONGS_SPEC.md, CASINO_AND_GAMBLING_SPEC.md, MINIGAMES_AND_CASINO_SPEC.md, ANCIENT_COLISEUM_LADDER_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">08_GAME_SYSTEM_ARCHITECTURE_AND_PERSISTENCE.md</td><td class="py-1 pr-2">1280×1080 蓝金视口规范、血条阻尼缓冲与跳字、动态混音与 Boss 音轨解耦、3 槽位全量持久化原子写入防卡模、四大图鉴百科、多语言国际化 i18n、S 级通关评价与二周目继承规则</td><td class="py-1 pr-2">SAVE_LOAD_AND_PERSISTENCE_SPEC.md, UI_UX_INTERACTION_SPEC.md, AUDIO_AND_SOUNDTRACK_SPEC.md, DYNAMIC_AUDIO_AND_FANFARE_SPEC.md, LOCALIZATION_AND_TEXT_SYSTEM_SPEC.md, ENCYCLOPEDIA_AND_SETTINGS_SPEC.md, ACHIEVEMENTS_AND_TROPHY_SPEC.md, PERFORMANCE_AND_MEMORY_SPEC.md, NEW_GAME_PLUS_AND_POSTGAME_SPEC.md, CLEAR_RATING_AND_DEV_ROOM_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">09_VOID_CASTLE_AND_CELESTIAL_SOLAR_SPEC.md</td><td class="py-1 pr-2">皇帝决战后剧情、次元虚空城极难生态与削血诅咒、八大水晶探索单挑、五行不可避群战、九大行星星轨决战与终焉太阳（25形态/5动/拟态心控）</td><td class="py-1 pr-2">VOID_CORE_AND_FINAL_BOSS_SPEC.md, DIMENSIONAL_RIFT_AND_VOID_DUNGEON_SPEC.md, COMBAT_AI_AND_TACTICS_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">10_THIRTY_CHAPTERS_CRYSTALS_AND_FIVE_ELEMENTS_SPEC.md</td><td class="py-1 pr-2">全 30 章主线水晶地空立体分布（4 地面天空 + 4 地下深渊）、地球正五行（金木水火地）与月球逆五行（地火水木金）镜像宇宙学矩阵</td><td class="py-1 pr-2">STORY_PROGRESSION_AND_MAP_CATALOG.md, 01_WORLD_BIBLE_AND_NARRATIVE_DESIGN.md, 09_VOID_CASTLE_AND_CELESTIAL_SOLAR_SPEC.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">11_BOSS_AND_CHEST_TURN_LIMIT_SPEC.md</td><td class="py-1 pr-2">剧情 Boss 战限回合决算与等级动态压制递减（最低默认为 2 次，最高 9999 次）、宝箱怪统一定格 3 回合绝杀与超时强制 Game Over 败北规范</td><td class="py-1 pr-2">COMBAT_AI_AND_TACTICS_SPEC.md, 03_BOSS_TACTICS_AND_BESTIARY_ENCYCLOPEDIA.md, 08_GAME_SYSTEM_ARCHITECTURE_AND_PERSISTENCE.md</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">12_BATTLE_EVENTS_CHOICE_RPS_SLIME_AND_MISS_EVASION_SPEC.md</td><td class="py-1 pr-2">第 6~30 章特殊场景突发怪物问答四选一极刑体系、生死剪刀石头布三局两胜决斗、软泥怪系（黑/黄/红/紫）99%物抗穿透门槛与特种魔法克制、全局 MISS 浮字及站位朝向自适应后撤闪避身法规范</td><td class="py-1 pr-2">COMBAT_AI_AND_TACTICS_SPEC.md, 03_BOSS_TACTICS_AND_BESTIARY_ENCYCLOPEDIA.md, 08_GAME_SYSTEM_ARCHITECTURE_AND_PERSISTENCE.md</td></tr>
            </tbody></table></div>
          <div class="font-bold text-cyan-100 text-[11px]">5. 全域 27 卷白皮书完整编目矩阵（VOL.01 ~ VOL.27，对齐 docsConfig.ts）</div>
          <div class="text-gray-400 italic">随着专项实施合同（VOL.13~16）、跨界生态与深渊扩展（VOL.17~24）以及顶层研发规程（VOL.25~27）的纳入，白皮书大典由最初的 12 卷演进为 27 卷全量矩阵：</div>
          <div tabindex="0" role="region" aria-label="数据表格：全域 27 卷白皮书完整编目矩阵" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">卷号</th><th scope="col" class="py-1 pr-2">规范代码 (code)</th><th scope="col" class="py-1 pr-2">标题</th><th scope="col" class="py-1 pr-2">架构分层</th><th scope="col" class="py-1 pr-2">性质</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.01</td><td class="py-1 pr-2">01_WORLD_BIBLE</td><td class="py-1 pr-2">世界圣经与叙事世界观</td><td class="py-1 pr-2">叙事编年层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.02</td><td class="py-1 pr-2">02_DUNGEON_TOPOLOGY</td><td class="py-1 pr-2">全域地貌拓扑与地下城导览</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.03</td><td class="py-1 pr-2">03_BOSS_TACTICS</td><td class="py-1 pr-2">首领攻坚全书与生态大典</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.04</td><td class="py-1 pr-2">04_JOB_SYSTEM</td><td class="py-1 pr-2">职业体系与转职成长</td><td class="py-1 pr-2">职业导师层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.05</td><td class="py-1 pr-2">05_EQUIPMENT_ECONOMY</td><td class="py-1 pr-2">神兵矩阵与宏观经济</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.06</td><td class="py-1 pr-2">06_TRAVEL_VEHICLES</td><td class="py-1 pr-2">多维载具与全域探索</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.07</td><td class="py-1 pr-2">07_SIDEQUESTS_SECRETS</td><td class="py-1 pr-2">十大支线、迷你游戏与秘宝</td><td class="py-1 pr-2">叙事编年层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.08</td><td class="py-1 pr-2">08_SYSTEM_ARCHITECTURE</td><td class="py-1 pr-2">游戏系统架构与三层持久化</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">主干设计</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.09</td><td class="py-1 pr-2">09_VOID_CASTLE</td><td class="py-1 pr-2">虚空天体与终焉空间</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">终局专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.10</td><td class="py-1 pr-2">10_CRYSTALS_ELEMENTS</td><td class="py-1 pr-2">三十章编年史与五大元素</td><td class="py-1 pr-2">叙事编年层</td><td class="py-1 pr-2">编年专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.11</td><td class="py-1 pr-2">11_TURN_LIMIT_SPEC</td><td class="py-1 pr-2">首领宝箱回合限制与惩罚</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">战斗专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.12</td><td class="py-1 pr-2">12_BATTLE_EVENTS_RPS</td><td class="py-1 pr-2">即时抉择与剪刀石头布</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">战斗专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.13</td><td class="py-1 pr-2">13_HERO_SANCTUARY</td><td class="py-1 pr-2">英灵圣所：Cover／圣光斩清单与数据合同</td><td class="py-1 pr-2">职业导师层</td><td class="py-1 pr-2">已实现合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.14</td><td class="py-1 pr-2">14_MYSIDIA_ACADEMY</td><td class="py-1 pr-2">密西迪亚高阶课程：清单与数据合同</td><td class="py-1 pr-2">职业导师层</td><td class="py-1 pr-2">已实现合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.15</td><td class="py-1 pr-2">15_NINJA_TEACHING</td><td class="py-1 pr-2">东洋忍者遁术秘传契约</td><td class="py-1 pr-2">职业导师层</td><td class="py-1 pr-2">已实现合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.16</td><td class="py-1 pr-2">16_TAIL_EXCHANGE</td><td class="py-1 pr-2">七色尾巴兑换与神兵认证</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">已实现合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.17</td><td class="py-1 pr-2">17_CROSS_WORLD_BOSSES</td><td class="py-1 pr-2">跨界首领生态与全域魔物大典</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">首领大典</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.18</td><td class="py-1 pr-2">18_MULTI_PHASE_BOSS_SKILLS</td><td class="py-1 pr-2">多阶段首领转阶段与剧情连携技</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">战斗专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.19</td><td class="py-1 pr-2">19_SKELETON_REAPER_MYTH</td><td class="py-1 pr-2">冥界骨王与死神系列首领/NPC 设计</td><td class="py-1 pr-2">叙事编年层</td><td class="py-1 pr-2">深渊专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.20</td><td class="py-1 pr-2">20_NPC_INTERACTIONS</td><td class="py-1 pr-2">全域 NPC 深度交互与抉择分支</td><td class="py-1 pr-2">叙事编年层</td><td class="py-1 pr-2">叙事专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.21</td><td class="py-1 pr-2">21_SKY_CITY_TOWNS</td><td class="py-1 pr-2">王城建筑群、圣墓秘境与天空之城</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">空间专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.22</td><td class="py-1 pr-2">22_AMAZON_ECOLOGY</td><td class="py-1 pr-2">热带雨林原始生态与远古巨兽</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">生态专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.23</td><td class="py-1 pr-2">23_RUIN_METEOR_REEF</td><td class="py-1 pr-2">坠星礁探索区域首版方案</td><td class="py-1 pr-2">关卡地貌层</td><td class="py-1 pr-2">已批准方案</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.24</td><td class="py-1 pr-2">24_SCENE_GENERATION</td><td class="py-1 pr-2">全域场景生成与无缝时空流转</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">系统专规</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.25</td><td class="py-1 pr-2">25_MASTER_GAME_DESIGN_DOCUMENT</td><td class="py-1 pr-2">游戏设计总纲与三大支柱</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">顶层总纲</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.26</td><td class="py-1 pr-2">26_LATEST_DEV_SPEC</td><td class="py-1 pr-2">全域研发总规程与任务分工矩阵</td><td class="py-1 pr-2">神兵总纲层</td><td class="py-1 pr-2">工程规程</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">VOL.27</td><td class="py-1 pr-2">27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC</td><td class="py-1 pr-2">跨界首领生态与全域魔物全景大典</td><td class="py-1 pr-2">战斗数值层</td><td class="py-1 pr-2">首领大典</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.25 §3 / §5 原文照录；§3 文件名只作文字展示，不新增跳转。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol25-reading-room-guide-original>
          <div class="font-bold text-slate-200 text-sm">VOL.25 §8 门户阅览室使用说明（检索、跳转与验收边界）（原文照录）</div>
          <div class="text-gray-400 italic">本节说明如何在官网白皮书阅览室找到各卷已写的「门户站点对照」，以及现有链接的实际能力。它不是新的游戏机制，也不关闭第 7 节待裁定项。存档迁移与通关评级对照仍见《08_SYSTEM_ARCHITECTURE.md》§10，本节不转抄。</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>检索：目录页 /vble/docs 的搜索匹配标题、摘要、卡片「要点」标签，以及 VOL.N / 文档 CODE（如 VOL.15、TURN_LIMIT）。要筛已写对照的卷，请搜字面量「门户对照」。打开「阅读独立全卷」后，对照节多在文末或附录。</li>
            <li>跨卷跳转：阅览室稳定路径是 #/vble/docs/{code}，例如 VOL.18。省略卷号前缀的路径（如 #/vble/docs/TURN_LIMIT_SPEC）当前也可打开对应卷。文中的「§9」「附录 D」等卷内引用，阅览室会按标题里的章节号／附录字母生成稳定锚点（不依赖标题先后序号）；点引用或打开形如 #/vble/docs/{code}#wp-sec-9 的链接会尝试滚到对应节。无对应标题时不跳转。同卷正文里的 #source-* / #chapter-N / #contents 等 HTML 锚点在哈希路由下会改写成 #/vble/docs/{code}#…，点按后留在阅览室并滚到目标。</li>
            <li>工坊入口：以各卷正文里的「入口」链接为准（#/vble/{页}#{studio-id}）。哈希路由下会进入对应页面；第二段 #studio-id 在页面挂载后会尝试滚到该工坊（若目标节点稍晚才渲染，可能仍需在页内查找）。目录卡和阅览页上的「直达业务工坊」只指向该卷默认相关页，不一定等于文中入口：例如 VOL.01 命名台账在人物页、VOL.10 / VOL.24 的映射桥在剧情页、VOL.15 双持在配装页、VOL.16 传奇进度在经济页；VOL.04 / 05 / 07 / 08 还跨多个工坊页。</li>
            <li>「只看附录」过滤：若开启只看附录，会留下标题中含「附录 / 验收 / 对账 / 台账 / 门户」等字的节（含「门户站点对照」与「门户展示验收对照」）。需要读入口与边界说明以外的正文时，请关闭该过滤。</li>
            <li>验收步骤：各卷「门户展示验收对照」表（如 DRS-PORTAL、CW-PORTAL）只约束官网展示是否对得上条文，不是引擎或产品验收已通过，也不能用来关闭第 7 节冲突。</li>
            <li>推演台输入边界：交互滑杆的可取值是从 min 起、按步进落在格子上的数；属性里写的 max 若不在格子上，并不一定能取到。验收请写明默认可复现输入，以及「刚好等于 / 小于阈值」这类边界。不要把滑杆刻度、非格子端点或翻倍后的显示值当成白皮书上限。</li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.25 §8 原文照录；链接只保留文字。不是新的游戏机制，也不关闭 §7 待裁定项。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol25-pillars-loop-original>
          <div class="font-bold text-amber-300 text-sm">VOL.25 §1 顶层设计哲学与三大核心支柱、§2 核心游玩主循环（原文照录）</div>
          <div class="font-bold text-amber-200 text-[11px]">1. 顶层设计哲学与三大核心支柱 (Core Design Pillars)</div>
          <div class="text-gray-300">本游戏以《最终幻想：传奇 / 时空之轮》(Final Fantasy Dimensions) 与《最终幻想5》(Final Fantasy V) 为核心范本，深度融合《最终幻想4》的宇宙双月宏大叙事与现代 Godot 4.6 2D 引擎技术架构。</div>
          <pre tabindex="0" role="region" aria-label="VOL.25 核心支柱结构图" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">                    ┌──────────────────────────────────────┐
                    │    核心支柱一：深度晶石与职业进化    │
                    │  48类职业分支 + 跨职业融合技 + 自由人│
                    └──────────────────┬───────────────────┘
                                       │
                    ┌──────────────────┴───────────────────┐
                    │    核心支柱二：全维立体探索与地貌变迁│
                    │  海陆空深海宇宙五维交通 + 世界融合浩劫│
                    └──────────────────┬───────────────────┘
                                       │
                    ┌──────────────────┴───────────────────┐
                    │    核心支柱三：高策略机制Boss战役    │
                    │  多阶段转换 + 属性克制 + 极致穿甲连携│
                    └──────────────────────────────────────┘</pre>
          <div class="font-bold text-amber-200 text-[11px]">2. 核心游玩主循环 (Core Gameplay Loop)</div>
          <pre tabindex="0" role="region" aria-label="VOL.25 核心游玩主循环流程图源码" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">graph TD
    Town["城镇整备与补给&lt;br/&gt;(宿屋、买卖货架、酒馆打听传闻、钢琴演奏)"] --&gt; Overworld["大地图全维探险&lt;br/&gt;(徒步、陆行鸟穿山、帆船跨海、潜艇海沟巡航)"]
    Overworld --&gt; Dungeon["地下城攻坚与机关解谜&lt;br/&gt;(重力踏板、隐藏暗道穿透、水下闭气倒计时)"]
    Dungeon --&gt; Combat["ATB/回合制战术决算&lt;br/&gt;(二刀流、魔法剑弱点、乱打穿甲、连续魔调合)"]
    Combat --&gt; Rewards["战斗胜利与成长结算&lt;br/&gt;(AP职业精通、全属性成长、掉落与稀有偷盗)"]
    Rewards --&gt; Fusion["晶石觉醒与技能连携&lt;br/&gt;(新职业解锁、跨职业融合技融合、十二神兵解封)"]
    Fusion --&gt; Story["推动剧情与世界变迁&lt;br/&gt;(第一世界 -&gt; 第二世界 -&gt; 融合世界 -&gt; 宇宙双月)"]
    Story --&gt; Town</pre>
          <div class="text-[10px] text-gray-500">按 VOL.25 §1 / §2 原文照录（含三大核心支柱 ASCII 图与主循环 mermaid 源码）；不是可运行的玩法流程。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol25-boundary-commitments-original>
          <div class="font-bold text-emerald-300 text-sm">VOL.25 §4 架构一致性与工程边界承诺（原文照录）</div>
          <ol class="list-decimal pl-5 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">零代码侵入原则</strong>：本轮文档体系的集约化与升华完全隔离于 <code>news-world/</code> 目录中，不修改、不污染现有引擎运行代码（<code>gdscripts/</code>）、场景文件（<code>scene/</code>）及现有 SQLite 数据库。</li>
            <li><strong class="text-gray-100">完全可追溯性</strong>：原 <code>game/world/</code> 下的 77 份全部历史文档已完整迁移归档至 <code>news-world/olds-world/</code>，并建立了详尽的文档对照目录索引，随时可回溯对照。</li>
            <li><strong class="text-gray-100">前瞻指导性</strong>：本 8 大白皮书构建了游戏未来全部内容（全 12 章战役、所有职业、全装备与终局 Boss）的唯一权威技术规格与设计准绳。</li>
          </ol>
          <div class="text-[10px] text-gray-500">按 VOL.25 §4 原文照录；属于文档工程边界说明，不关闭 §7 待裁定项。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol25-architecture-dag-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.25 §6 五层架构依赖有向无环图与 §6.1 规范优先级裁决铁律（原文照录）</div>
          <pre tabindex="0" role="region" aria-label="VOL.25 §6 五层架构依赖有向无环图源码" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TB
    L0["顶层总纲与工程规程层&lt;br/&gt;VOL.25 设计总纲 · VOL.26 研发规程 · VOL.08 系统架构 · VOL.24 场景生成"]
    L1["叙事编年与世界观层&lt;br/&gt;VOL.01 世界圣经 · VOL.07 支线秘闻 · VOL.10 三十章编年 · VOL.19 骨王死神 · VOL.20 NPC 交互"]
    L2["关卡地貌与立体交通层&lt;br/&gt;VOL.02 地宫拓扑 · VOL.06 载具探索 · VOL.09 虚空天体 · VOL.21 天空之城 · VOL.22 亚马逊生态 · VOL.23 坠星礁"]
    L3["职业导师与神装经济层&lt;br/&gt;VOL.04 职业成长 · VOL.05 神兵经济 · VOL.13 英灵圣所 · VOL.14 密西迪亚 · VOL.15 忍者秘传 · VOL.16 七色尾巴"]
    L4["战斗数值与首领生态层&lt;br/&gt;VOL.03 首领攻坚 · VOL.11 回合限制 · VOL.12 突发抉择 · VOL.17/27 跨界魔物大典 · VOL.18 多阶段首领"]

    L0 --&gt; L1
    L1 --&gt; L2
    L2 --&gt; L3
    L3 --&gt; L4</pre>
          <div class="font-bold text-cyan-100 text-[11px]">6.1 规范优先级裁决铁律 (Precedence Rules)</div>
          <div class="text-gray-300">当不同文档之间出现表述或数值差异时，按以下优先级从高到低裁决：</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>已批准并带运行验证证据的专项数据合同（VOL.13 英灵圣所、VOL.14 密西迪亚、VOL.15 忍者教学、VOL.16 七色尾巴、VOL.23 坠星礁、VOL.26 研发规程）。</li>
            <li>实机 Godot 数据表与门户同源配置（mainStoryBeatsConfig.ts、jobsConfig.ts、dungeonProgression.ts、bossTactics.ts）。</li>
            <li>主干设计白皮书与专规（VOL.01~12、VOL.17~22、VOL.24）。</li>
          </ol>
          <div class="text-[10px] text-gray-500">按 VOL.25 §6 / §6.1 原文照录（含 mermaid 源码）；上方五层卡片与裁决铁律为台上摘录；不裁定 §7 待裁定条目。</div>
        </div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol08-portal-section10-original>
          <div class="font-bold text-cyan-100 text-[11px]">10. 门户站点对照：存档迁移链与通关评级推演（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网系统架构页工坊（v2.2.368，#vol08-vol25-contract-studio）的「VOL.08」页签对照本卷 §5.1 / §6 / §7。它是迁移步骤与错误码的展示，加上通关分数的计算器，<strong class="text-gray-100">不是</strong>真实读档、写盘、校验和或自动存档运行时，也<strong class="text-gray-100">不能</strong>代替 §8 SYS-AC-01～06 的引擎验收。跳字徽章推演仍见本卷 <strong class="text-gray-100">§9</strong>，此处不重复。同一工坊另有 VOL.25 页签，只作交叉入口，细节以《25_MASTER_GAME_DESIGN_DOCUMENT.md》为准，本卷不转抄五层 DAG 或一致性总账。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/systems#vol08-vol25-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/SystemsView.vue（vol08SaveMigrations / vol08SaveErrors / simClearRankResult）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">10.1 已实现（官网推演）</div>
          <div tabindex="0" role="region" aria-label="数据表格：10.1 已实现（官网推演）" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">合同</th><th scope="col" class="py-1 pr-2">官网行为</th><th scope="col" class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§5.1 四级迁移 v1→v2→v3→v4→v5</td><td class="py-1 pr-2">列出四步及补写字段：checksum、quest_progress = {}、vehicle_positions、mognet_letters_delivered = 0 / piano_tier = 0</td><td class="py-1 pr-2">与迁移表一致。这是静态说明，原没有载入 v1～v4 样本或写出 slot_N.v{old}.bak。现于版本闸门下方加逐级迁移推演：载入 v1～v4 样本，「迁移下一级」每次只升一级并按迁移表补字段，到 v5 显示字段齐全；首次迁移前显示复制出 slot_N.v{old}.bak 并保留最近 1 份。checksum 算法仍不写。仍不能当成已完成 SYS-AC-02</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">checksum 算法</td><td class="py-1 pr-2">步骤文案写「补写 SHA-256 checksum」</td><td class="py-1 pr-2">§3.1 / §5.1 只规定存在 checksum 字段并在 v1→v2 补写，<strong class="text-gray-100">未规定</strong>哈希算法。SHA-256 只是推演台措辞，不是新合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">高于当前版本拒绝读取</td><td class="py-1 pr-2">SAVE-E02 行注明 schema_version &gt; 5 拒绝降级（当前链以 v5 为最新）；页内有版本滑杆</td><td class="py-1 pr-2">默认可取 99 显示拒绝；1～5 显示可进入迁移链。仍非真实读档，不能当成已完成 SYS-AC-03</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§7 SAVE-E01～E03 提示语</td><td class="py-1 pr-2">「存档数据已损坏」「存档来自更新版本」「保存失败，请检查存储空间」与表一致</td><td class="py-1 pr-2">E01 处理写「自动读取 .bak」，未写表中「失败则标记槽位损坏」。现已按 §7 改为「尝试读取 .bak，失败则标记槽位损坏」。E03 旁注 SYS-AC-01，但 SYS-AC-01 是杀进程不坏档，与磁盘写失败不是同一项验收</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SAVE-E04</td><td class="py-1 pr-2">展示标签「静默安全区回弹」，并写触发 Safe Landing Fallback</td><td class="py-1 pr-2">§7 规定玩家可见提示为 <strong class="text-gray-100">「无提示」</strong>。推演台这行是说明标签，不得改写成「引擎会弹出该提示」。现已把该行展示标签改为 §7 的「无提示」</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SAVE-E05</td><td class="py-1 pr-2">列出「部分数据无法识别」与丢弃无效地图/道具引用说明</td><td class="py-1 pr-2">与 §7 提示语一致。列表行本身仍是静态的；下方已另加可勾选坏引用并读档的 SAVE-E05 推演</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6 公式与评级区间</td><td class="py-1 pr-2">Score = 30·T + 30·R_chest + 30·R_codex + 10·W；S≥90、A≥75、B≥50、否则 C。滑杆：耗时 15～75 小时、宝箱/图鉴 0～100%、团灭 0～15。分数按十分位四舍五入显示</td><td class="py-1 pr-2">默认 28h、收集 100%、团灭 0，因 T 在 ≤30h 时为 1，得分 100.0、评级 S。将耗时调到 30h 同样是 100.0 / S，可对照 SYS-AC-06 的公式边界，但这是计算器结果，不是引擎通关验收</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6 / §4.3 奖励文案</td><td class="py-1 pr-2">S：开发者客房 + 纪念神器；A / B：二周目金币 ×2 / ×1.5；C：无额外金币倍率</td><td class="py-1 pr-2">S 文案补充「幻影之村后院」，地点与客房见 <strong class="text-gray-100">§4.3</strong>。推演台还写「全继承特权」，不能替代 §4.3 允许继承 / 可选重置清单。现已从 S 奖励文案去掉「全继承特权」，保留开发者客房与纪念神器。C 在 §6 表为「无」。现于通关评级计分器下方按 §4.3 原文加 NG+ 允许继承与可选重置清单展示；并按 §6 / §7 原文加计分公式与 SAVE-E01～E05 错误码表；并按 §4.1 / §4.2 原文加四大图鉴卷轴与四语 i18n 排版规范展示；并按 §2.1 / §2.2 原文加混音总线树与首领战独立 BGM 规则展示；并按 §1.1 / §1.2 原文加视口蓝金规范与血条阻尼/跳字条文展示；并按 §3.1 / §3.2 原文加 3 槽位字段示例与容灾写盘/Safe Landing Fallback 条文展示</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="数据表格：10.2 未纳入或不得误读" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">对象</th><th scope="col" class="py-1 pr-2">出处</th><th scope="col" class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SAVE-E05（无效地图 / 道具 ID）</td><td class="py-1 pr-2">§7</td><td class="py-1 pr-2">推演台已列出 E05 与提示语「部分数据无法识别」；仍无真实读档丢弃交互，不能当成引擎已验收。现于自动存档推演下方加 SAVE-E05 推演：勾选「存档引用了不存在的地图 ID / 道具 ID」后点「读档」，有无效引用时提示「部分数据无法识别」，丢弃该引用并写日志，有效引用保留。引用只用泛称。仍不是真实读档</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">自动存档 Slot 0、30 秒节流、战斗/过场/Boarding 禁写</td><td class="py-1 pr-2">§5.2 / SYS-AC-04 / SYS-AC-05</td><td class="py-1 pr-2">现于容灾卡下方按 §5.1 / §5.2 原文加迁移链与 Slot 0 触发/节流说明；VOL.08 页签另有上下文按钮、距上次秒数滑杆与四类触发；仍非真实 I/O；现于 §5.1 迁移链说明卡内按 §5.1 原文照录存档版本迁移链流程图的 mermaid 源码</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">写盘中杀进程不坏档</td><td class="py-1 pr-2">SYS-AC-01</td><td class="py-1 pr-2">无实际 I/O；现于 §5.2 自动存档原文卡之后按 §8 原文加 SYS-AC-01～06 验收标准表，展示不代表已通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">把 VOL.25 页签的「当前兜底」写成已关闭冲突</td><td class="py-1 pr-2">VOL.25 §7</td><td class="py-1 pr-2">禁止。尤其职业总数、WLD-C02 等仍待裁定；完整条目与兜底以 VOL.25 本节表格为准（VOL.25 页签已含 DNG-C01～02，个别措辞仍可能更绝对）</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.3 门户推演验收对照</div>
          <div tabindex="0" role="region" aria-label="数据表格：10.3 门户推演验收对照" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">验收项</th><th scope="col" class="py-1 pr-2">判定方式（针对官网系统页推演台）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SYS-PORTAL-06</td><td class="py-1 pr-2">SYS-AC-06 公式边界在计算器上成立</td><td class="py-1 pr-2">耗时 30h、宝箱与图鉴 100%、团灭 0 时，显示 100.0 分、评级 S</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SYS-PORTAL-07</td><td class="py-1 pr-2">默认值因 T 已封顶同为 S</td><td class="py-1 pr-2">默认 28h、全收集、0 团灭，同样是 100.0 / S</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SYS-PORTAL-08</td><td class="py-1 pr-2">时间与团灭下限为 C</td><td class="py-1 pr-2">耗时 60h 或 75h、收集 0%、团灭 10 或以上时，T 与 W 均为 0，得分 0.0、评级 C</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.08 §10 原文照录；门户对照说明，展示不代表验收已通过。</div>
      </div>
    </div>

    <!-- 🛠️ Godot 4.6 LTS 全局引擎拓扑、分帧性能剖析器与音频 DSP 混音工坊 -->
    <div class="bg-gradient-to-br from-[#0c1322]/95 via-[#13122c]/90 to-[#0e1628]/95 border border-cyan-500/50 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-5 relative overflow-hidden">
      <!-- 头部与控制栏 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-cyan-900/40 pb-3">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">⚙️</span>
            <h2 class="text-lg sm:text-xl font-black text-cyan-300">
              Godot 4.6 LTS 引擎子系统拓扑、帧预算剖析与音频 DSP 工坊 (Engine Architecture Studio)
            </h2>
            <n-tag size="small" type="success" round strong>60FPS 帧预算控制</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            实时推演 Godot 引擎主循环时序分配（16.6ms 帧预算）、逻辑/物理/渲染分帧调度、三层防崩溃存储镜像与 5 路音频总线 DSP 滤波器矩阵！
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetEngineStudio">
            🔄 重置基准参数
          </n-button>
          <n-button
            size="small"
            :type="isSimStress ? 'error' : 'primary'"
            :aria-pressed="isSimStress"
            class="font-bold shadow"
            @click="toggleStressSimulation"
          >
            {{ isSimStress ? '🛑 退出极限压力测试' : '🔥 模拟百人同屏核爆高压' }}
          </n-button>
        </div>
      </div>

      <!-- 三大核心工坊面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 栏 1: 帧预算分配与分阶段耗时分析 (6 cols) -->
        <div class="lg:col-span-6 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3.5 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-cyan-300 flex items-center gap-1.5">
                <span>📊</span> 实时帧预算负载 (16.6ms / 60 FPS)
              </span>
              <span class="font-mono text-xs" :class="totalFrameMs > 16.6 ? 'text-rose-400 font-bold' : 'text-emerald-400 font-bold'">
                {{ totalFrameMs.toFixed(1) }} ms / 16.6 ms ({{ currentFps }} FPS)
              </span>
            </div>

            <!-- 帧时间彩条 -->
            <div class="space-y-1.5">
              <div class="flex h-4 rounded-lg overflow-hidden border border-slate-700/80 text-[9px] font-mono font-bold text-slate-950">
                <div class="bg-cyan-400 flex items-center justify-center transition-all duration-300" :style="{ width: `${(frameMetrics.logic / 16.6) * 100}%` }">
                  LOGIC
                </div>
                <div class="bg-indigo-400 flex items-center justify-center transition-all duration-300" :style="{ width: `${(frameMetrics.physics / 16.6) * 100}%` }">
                  PHYS
                </div>
                <div class="bg-amber-400 flex items-center justify-center transition-all duration-300" :style="{ width: `${(frameMetrics.render / 16.6) * 100}%` }">
                  RENDER
                </div>
                <div class="bg-purple-400 flex items-center justify-center transition-all duration-300" :style="{ width: `${(frameMetrics.audio / 16.6) * 100}%` }">
                  AUDIO
                </div>
                <div class="bg-emerald-900/40 text-emerald-300 flex items-center justify-center flex-1">
                  IDLE
                </div>
              </div>
              <div class="flex items-center justify-between text-[10px] text-gray-400 font-mono">
                <span>0 ms</span>
                <span>8.3 ms (120 FPS)</span>
                <span>16.6 ms (60 FPS)</span>
              </div>
            </div>

            <!-- 分项耗时与滑块控制 -->
            <div class="grid grid-cols-2 gap-2 text-xs">
              <div class="p-2 rounded bg-slate-900 border border-slate-800 space-y-0.5">
                <div class="flex justify-between text-gray-400">
                  <span>🧠 游戏逻辑/AI:</span>
                  <span class="font-mono text-cyan-300">{{ frameMetrics.logic.toFixed(1) }} ms</span>
                </div>
                <div class="text-[10px] text-gray-500">ATB状态机、魔物仇恨决策树</div>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 space-y-0.5">
                <div class="flex justify-between text-gray-400">
                  <span>📐 碰撞与寻路:</span>
                  <span class="font-mono text-indigo-300">{{ frameMetrics.physics.toFixed(1) }} ms</span>
                </div>
                <div class="text-[10px] text-gray-500">A*网格寻路、障碍物包围盒</div>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 space-y-0.5">
                <div class="flex justify-between text-gray-400">
                  <span>🎨 渲染与DrawCalls:</span>
                  <span class="font-mono text-amber-300">{{ frameMetrics.render.toFixed(1) }} ms</span>
                </div>
                <div class="text-[10px] text-gray-500">CRT滤镜、全屏粒子、TileMap</div>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 space-y-0.5">
                <div class="flex justify-between text-gray-400">
                  <span>🎵 音频DSP与混音:</span>
                  <span class="font-mono text-purple-300">{{ frameMetrics.audio.toFixed(1) }} ms</span>
                </div>
                <div class="text-[10px] text-gray-500">低通滤波、卷积混响、环绕声</div>
              </div>
            </div>
          </div>

          <!-- 诊断状态 -->
          <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[10px] font-mono" :class="totalFrameMs > 16.6 ? 'text-rose-400' : 'text-emerald-400'">
            {{ frameHealthMessage }}
          </div>
        </div>

        <!-- 栏 2: 5 路音频总线 DSP 滤波器矩阵 (6 cols) -->
        <div class="lg:col-span-6 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3.5 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-amber-300 flex items-center gap-1.5">
                <span>🎚️</span> 5 路音频总线与 DSP 低通调谐
              </span>
              <span class="text-gray-400 font-mono text-[11px]">audio_dsp_bus_matrix.gd</span>
            </div>

            <!-- 常用声学情境预设切换 -->
            <div class="flex flex-wrap gap-1.5">
              <button
                v-for="preset in dspPresets"
                :key="preset.id"
                type="button"
                :aria-pressed="activeDspPresetId === preset.id"
                class="px-2.5 py-1 rounded-lg border text-xs cursor-pointer transition-all flex items-center gap-1"
                :class="activeDspPresetId === preset.id
                  ? 'bg-amber-950/60 border-amber-400 text-amber-200 font-bold'
                  : 'bg-slate-900/80 border-slate-800 text-gray-400 hover:border-slate-700'"
                @click="applyDspPreset(preset.id)"
              >
                <span>{{ preset.icon }}</span>
                <span>{{ preset.name }}</span>
              </button>
            </div>

            <!-- 总线滑块控制 -->
            <div class="space-y-2 text-xs">
              <div>
                <div class="flex justify-between text-gray-300 text-[11px] mb-0.5">
                  <span>主音量 (Master Bus):</span>
                  <span class="font-mono text-cyan-400 font-bold">{{ masterVolume }} dB</span>
                </div>
                <n-slider id="systems-dsp-master-volume" name="systems-dsp-master-volume" v-control-id v-control-label="'主音量 (Master Bus)'" v-model:value="masterVolume" :min="-40" :max="6" :step="1" />
              </div>

              <div>
                <div class="flex justify-between text-gray-300 text-[11px] mb-0.5">
                  <span>背景音乐 (BGM Bus):</span>
                  <span class="font-mono text-amber-400 font-bold">{{ bgmVolume }} dB</span>
                </div>
                <n-slider id="systems-dsp-bgm-volume" name="systems-dsp-bgm-volume" v-control-id v-control-label="'背景音乐 (BGM Bus)'" v-model:value="bgmVolume" :min="-40" :max="6" :step="1" />
              </div>

              <div>
                <div class="flex justify-between text-gray-300 text-[11px] mb-0.5">
                  <span>低通滤波截止频率 (Low-Pass Filter):</span>
                  <span class="font-mono font-bold" :class="lowPassCutoff <= 1000 ? 'text-rose-400' : 'text-emerald-400'">
                    {{ lowPassCutoff }} Hz {{ lowPassCutoff <= 1000 ? '(已阻隔高频 · 菜单微闷音质)' : '(全频放行)' }}
                  </span>
                </div>
                <n-slider id="systems-dsp-lowpass-cutoff" name="systems-dsp-lowpass-cutoff" v-control-id v-control-label="'低通滤波截止频率 (Low-Pass Filter)'" v-model:value="lowPassCutoff" :min="400" :max="20000" :step="200" />
              </div>
            </div>
          </div>

          <!-- DSP 审计回响 -->
          <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[10px] font-mono text-gray-300 flex flex-wrap items-center justify-between gap-2">
            <span class="systems-wrap-text flex-1">🔊 {{ dspStatusEcho }}</span>
            <n-tag size="tiny" :type="lowPassCutoff <= 1000 ? 'warning' : 'success'">
              {{ lowPassCutoff <= 1000 ? '800Hz 滤波激活' : '常规混音输出' }}
            </n-tag>
          </div>
        </div>
      </div>

      <!-- 实装审计底栏 -->
      <div class="p-3.5 rounded-xl bg-slate-950/90 border border-cyan-900/40 text-xs flex flex-col md:flex-row md:items-center justify-between gap-3">
        <div class="flex items-center gap-2">
          <span class="text-cyan-400 text-base">⚡</span>
          <span class="font-bold text-cyan-300">引擎总线调度回响：</span>
          <span class="text-gray-200 font-mono">{{ engineAuditLog }}</span>
        </div>
        <div class="text-[11px] text-gray-500 font-mono">
          底层契约: engine_subsystem_orchestrator.gd & audio_dsp_bus_matrix.gd
        </div>
      </div>
    </div>

    <!-- 架构卡片网格 -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- 49 层深渊斗技场 -->
      <n-card hoverable class="border border-purple-900/60 bg-[#15102a]/90 rounded-xl" title="🌀 49 层无限深渊斗技场 (Abyss Coliseum)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            位于次元之隙裂缝深处的极限 Roguelike 攀登挑战。玩家需携带预备队伍连续挑战 49 阶具有特殊词缀环境的试炼层。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
            <div class="text-purple-300 font-bold">⭐ 核心深渊机制:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>每 5 层首领据点:</strong> 遭遇强力强化版经典 Boss，掉落【深渊黑金代币】。</li>
              <li><strong>随机环境词缀:</strong> 包含【法力狂涌】、【物理重压】、【时间加速】与【虚空湮灭】。</li>
              <li><strong>终极 49F 守关者:</strong> 迎战【混沌虚无化身】，通关获赠唯一限定武器【诸神之黄昏·改】。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 三层持久化架构 -->
      <n-card hoverable class="border border-cyan-900/60 bg-[#0d1629]/90 rounded-xl" title="💾 三层数据持久化与崩溃防护架构">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            保障多端运行零回档风险的高容错存储架构，支持本地 JSON、内存快照与二进制镜像三重热备。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-cyan-900/30 space-y-1">
            <div class="text-cyan-300 font-bold">⭐ 存储流水分层:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>第一层 (内存状态机):</strong> 毫秒级内存镜像，记录即时战斗行动条与角色 HP/MP。</li>
              <li><strong>第二层 (本地快照持久化):</strong> 切图/通关触发 JSON 压缩序列化，附带 CRC32 完整性校验。</li>
              <li><strong>第三层 (安全回退槽位):</strong> 遇异常闪退时自动激活上一次安全营地镜像，杜绝死档坏档。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 音频总线 DSP 滤波器 -->
      <n-card hoverable class="border border-amber-900/60 bg-[#1f1910]/90 rounded-xl" title="🎵 音频总线 DSP 低通滤波与动态混音">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            Godot 4.4 深度定制音频总线管线，根据玩家所处游戏状态实现无缝情境混音。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
            <div class="text-amber-300 font-bold">⭐ 声效声场处理:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>菜单与暂停低通滤波:</strong> 打开道具栏或暂停时，BGM 自动平滑经过 800Hz 低通滤波器。</li>
              <li><strong>深海与洞窟混响:</strong> 在沉没塔与熔岩地宫触发卷积混响 (Convolution Reverb) 湿音强化。</li>
              <li><strong>战斗入场平滑过渡:</strong> 原野大地图音乐与战斗曲《最终决战》通过 0.4s 等功率平滑交叉淡化。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- ATB 动态蓄力调度管线 -->
      <n-card hoverable class="border border-green-900/60 bg-[#0d1e18]/90 rounded-xl" title="⏳ ATB 敏捷速率动态调度管线">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            基于敏捷度 (AGI) 与加速/减速/停滞状态的精准时间步进驱动。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-green-900/30 space-y-1">
            <div class="text-green-300 font-bold">⭐ 调度算法要点:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>动态步长累加:</strong> <code>gauge += (agi * speed_mult * delta) / max_gauge</code></li>
              <li><strong>法术蓄力前摇 (Cast Time):</strong> 高阶禁术追加吟唱充能进度条，期间受击有概率被打断。</li>
              <li><strong>指令响应队列:</strong> 支持等待模式 (Wait Mode) 与活跃模式 (Active Mode) 自由切换。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 键盘键位自定义与独立持久化偏好架构 -->
      <n-card hoverable class="border border-blue-900/60 bg-[#0b172a]/90 rounded-xl md:col-span-2" title="⌨️ 键盘键位自定义与独立偏好持久化架构 (Persistent Keyboard Rebinding)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            设置系统第三页全新引入全套动作改绑支持，采用与游戏存档解耦的单机偏好配置文件，具备完整的原子写入、异常回退与输入保护机制。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-blue-900/30 space-y-1">
              <div class="text-blue-300 font-bold">⭐ 9 大动作主键覆盖:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>探索移动:</strong> 上下左右四向移动绑定 (<code>move_up/down/left/right</code>)。</li>
                <li><strong>交互与探索:</strong> 奔跑 (<code>run</code>)、交谈／调查 (<code>interact</code>)、探索菜单 (<code>menu</code>)。</li>
                <li><strong>界面核心:</strong> 确认 (<code>confirm</code>)、取消 (<code>cancel</code>)。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-blue-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 存储与容灾隔离:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>独立系统偏好:</strong> 存储于 <code>user://keybindings.cfg</code>，换周目/换档零污染。</li>
                <li><strong>原子写入与刷新:</strong> 临时文件写入 + flush + 长度校验成功后原子替换。</li>
                <li><strong>坏包整包回退:</strong> 损坏文件整包退回原项目默认映射，保留原文件供用户排查。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-blue-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 输入保护与 GUI 兼容:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>基础兜底保底:</strong> 方向键、Enter/Space 与 Esc 永久常驻防死锁。</li>
                <li><strong>UI 事件同态映射:</strong> 自动同步发布 <code>ui_accept</code> / <code>ui_cancel</code> 驱动原生控件。</li>
                <li><strong>输入防冲突:</strong> 禁用 Tab 避免焦点冲突；修饰键仅奔跑允许单独使用。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 真实居民来源登记与主线雷达追踪架构 -->
      <n-card hoverable class="border border-indigo-900/60 bg-[#0e132c]/90 rounded-xl md:col-span-2" title="🧭 主线目标雷达追踪与真实居民来源登记架构 (ResidentSourceRegistry)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            全新设计的全域主线导航与探索居民来源安全管理体系。为 {{ mainStoryBeatsList.length }} 个主线剧情节拍与正式地图探索 NPC 建立弱引用生命周期管理与纯读雷达 Marker 投影。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-indigo-300 font-bold">⭐ 单宿主弱引用凭据控制:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>弱引用隔离:</strong> 仅保存 host、player、source 的 WeakRef，严禁静态全局强引用。</li>
                <li><strong>单节点管控:</strong> 每个正式地图 Scene 仅在根节点挂载唯一凭据控制器，杜绝同名冲突。</li>
                <li><strong>场景安全校验:</strong> 严格匹配 exact 脚本与地图场景类型，house 或非法节点拒不授标。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 纯读状态机门禁 (Lookup Guard):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>多状态动态阻断:</strong> 过场、对白锁、菜单打开、场景过渡、神殿机关覆盖时自动拒绝授标。</li>
                <li><strong>纯读无副作用:</strong> 查询过程绝不写入 GameState、不重绘物理实体、不产生垃圾。</li>
                <li><strong>瞬时解锁恢复:</strong> 退出对白或关闭菜单后，同访问票据瞬时无缝恢复有效。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 墓碑机制与全域 {{ mainStoryBeatsList.length }} 节拍:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>安全退役墓碑:</strong> 节点离树、场景切换或周目变更彻底注销凭据，杜绝复活与跨图伪冒。</li>
                <li><strong>{{ mainStoryBeatsList.length }} 节拍全域覆盖:</strong> ch01～ch12 全主线方位无缝分派，大地图 HUD 雷达精准标定。</li>
                <li><strong>实体级像素对齐:</strong> 居民雷达 Marker 与 NPC 实体坐标像素级实时对齐。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 机关解谜参与者锁定、单人遇袭破阵与现场题库架构 (基于 Godot D02 深度核查规范) -->
      <n-card hoverable class="border border-purple-900/60 bg-[#150f24]/90 rounded-xl md:col-span-2" title="🧩 机关解谜参与者锁定、单人遇袭破阵与现场题库体系 (Puzzle Participant & DecryptModule)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机解谜核心管线（<code>decrypt_module.gd</code> / <code>puzzle_system.gd</code>）与队伍状态机（<code>game_state_party.gd</code>）深度协同，确保解密机关过程严守<strong>首位队首锁定</strong>、<strong>中途禁止换位</strong>、<strong>单人遇袭入战</strong>与<strong>战后资源无损同步</strong>四项核心安全底线。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1.5">
              <div class="text-purple-300 font-bold">🔒 队首锁定与禁换位防御:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>队首角色绑定:</strong> 开启解谜瞬时锁定当前活跃领队（<code>get_party_leader_view</code>），切题不换人。</li>
                <li><strong>禁用换位作弊:</strong> 解题期间 <code>GameStateParty.swap</code> 强制拒绝，石化/睡眠/倒地者无法代派。</li>
                <li><strong>草稿与断点恢复:</strong> 退出解谜或遇袭中断时立即原子保存草稿，重入无损恢复输入。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1.5">
              <div class="text-amber-300 font-bold">⚔️ 明怪单人入战与资源同步:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>单人入战契约:</strong> 山洞第四门遇袭标记 <code>source="puzzle"</code>，仅锁定演员单枪匹马出战。</li>
                <li><strong>战后资源守恒:</strong> 胜出或逃跑后将演员实战 HP/MP/异常状态精确同步回大地图。</li>
                <li><strong>100px 避敌光环:</strong> 解密现场 100 像素范围内自动冻结暗雷遭遇，确保心流免受打扰。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-cyan-900/30 space-y-1.5">
              <div class="text-cyan-300 font-bold">🏛️ 现场两大实体剧情题与 38 题库:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>王宫档案柜:</strong> 晨辉王宫 <code>(320, 480)</code> 档案柜密码锁，完成初始晶石与职业后解禁。</li>
                <li><strong>龙栖石板:</strong> 龙巢 <code>(400, 400)</code> 远古铭文石板，结识苍蓝龙裔后开放念动解谜。</li>
                <li><strong>38 题目录收录:</strong> 14 道新手教程题 + 24 章节进阶题库，支持重试冷却与安全析构。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 冒险情报手册系统与酒馆情报购阅会话架构 (基于 Godot D07 研发规范) -->
      <n-card hoverable class="border border-amber-900/60 bg-[#16120d]/95 rounded-xl md:col-span-2" title="📖 冒险情报手册系统与酒馆情报购阅会话架构 (AdventureIntel & Session Memory)">
        <template #header-extra>
          <n-tag type="warning" size="small" round strong>Godot D07 实机规范对齐</n-tag>
        </template>
        <div class="space-y-4 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机底栏菜单扩展装配【冒险情报】指令按钮（<code>adventure_intel_menu.gd</code>: 544, 6 坐标，340×72 规格），搭载只读会话缓存记忆机制（<code>adventure_intel_session.gd</code>）与正式情报聚合模型（<code>adventure_intel_read_model.gd</code>），实现酒馆首购凭证引导、多维分类检索与跨档强类型安全失效。
          </p>

          <!-- 架构三柱石 -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1.5">
              <div class="text-amber-300 font-bold">🍺 酒馆情报购买与已购投影:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1 text-[11px]">
                <li><strong>麦酒首购收据 (Ale):</strong> 购买 10G 麦酒获取「始源神殿石径路线」，拆解为双事件对白防止 113px 视口裁切。</li>
                <li><strong>黑啤魔物情报 (Stout):</strong> 购买 25G 黑啤获取「绿色粘液怪弱点」，支持属性/物理/AI 行动四章节分段。</li>
                <li><strong>严格布尔购旗检验:</strong> 仅当 <code>flags[READ_FLAG] === true</code> 时才计入已购，未购地点与条目绝不泄露。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-cyan-900/30 space-y-1.5">
              <div class="text-cyan-300 font-bold">🛡️ 会话记忆与跨档防污染 (Session):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1 text-[11px]">
                <li><strong>三要素身份比对:</strong> 记录 <code>_owner</code>、<code>_cycle</code> 与 <code>_flags</code> 强引用，内容相等不能代替同一档案。</li>
                <li><strong>换档即刻遗忘 (forget):</strong> 换档或换周目立即赋新空字典释放引用，严禁把 A 档阅读位置授给 B 档。</li>
                <li><strong>滚动槽非负自然数:</strong> 记忆 <code>list_scroll</code> 与 <code>detail_scroll</code>，异常类型立即归零重置。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1.5">
              <div class="text-purple-300 font-bold">🔍 动态地点索引与章节裁决:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1 text-[11px]">
                <li><strong>纯已购地点计算:</strong> <code>locations()</code> 仅聚合真实已购条目所属地，杜绝未探索区域地名泄露。</li>
                <li><strong>分章节合法校验:</strong> 章节切换仅在有效已购条目支持分段时开放，未知章节安全退回 <code>all</code>。</li>
                <li><strong>只读纯净原则:</strong> 手册全流程不写系统设置、不写保存槽位、不产生额外持久化脏字段。</li>
              </ul>
            </div>
          </div>

          <!-- 交互演练台：酒馆情报购阅与手册多维阅读器模拟器 -->
          <div class="p-4 rounded-xl bg-slate-950/80 border border-amber-500/40 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-amber-500/20 pb-2">
              <div class="flex items-center gap-2">
                <span class="text-lg">🧪</span>
                <span class="font-bold text-amber-300">酒馆情报购阅与手册会话阅读演练台 (Interactive Intel Reader)</span>
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <n-button size="tiny" secondary type="warning" @click="simulateSwitchSave">
                  🔄 模拟换档 (切换 Owner)
                </n-button>
                <n-button size="tiny" secondary type="info" @click="simulateSwitchCycle">
                  ⏭️ 模拟换周目 (Cycle +1)
                </n-button>
              </div>
            </div>

            <!-- 控制区 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-2 bg-slate-900/70 p-3 rounded-lg border border-slate-800">
              <div>
                <span class="text-gray-400 text-[10px] block mb-1">晨辉酒馆首购状态:</span>
                <div class="flex items-center gap-3">
                  <label class="flex items-center gap-1 cursor-pointer text-gray-300 text-xs">
                    <input id="systems-intel-tavern-ale" name="systems-intel-tavern-ale" type="checkbox" v-model="intelFlags.tavern_ale_read" />
                    <span>麦酒情报 (10G)</span>
                  </label>
                  <label class="flex items-center gap-1 cursor-pointer text-gray-300 text-xs">
                    <input id="systems-intel-tavern-stout" name="systems-intel-tavern-stout" type="checkbox" v-model="intelFlags.tavern_stout_read" />
                    <span>黑啤情报 (25G)</span>
                  </label>
                </div>
              </div>

              <div>
                <span class="text-gray-400 text-[10px] block mb-1">动态地点过滤 (已购聚合):</span>
                <n-select id="systems-intel-location" name="systems-intel-location" v-control-id v-control-label="'动态地点过滤'" aria-label="动态地点过滤" v-model:value="selectedLocation" size="tiny" :options="availableLocations.map(l => ({ label: l === 'all' ? '全部已购地点' : l, value: l }))" />
              </div>

              <div>
                <span class="text-gray-400 text-[10px] block mb-1">章节分段选择器 (Sections):</span>
                <n-select id="systems-intel-section" name="systems-intel-section" v-control-id v-control-label="'章节分段选择器'" aria-label="章节分段选择器" v-model:value="selectedSection" size="tiny" :options="sectionOptions.map((s: any) => ({ label: s.title, value: s.id }))" />
              </div>

              <div>
                <label for="systems-intel-query" class="text-gray-400 text-[10px] block mb-1">快速关键词检索:</label>
                <n-input ref="intelQueryInputRef" v-model:value="activeQuery" :input-props="{ id: 'systems-intel-query', name: 'systems-intel-query', 'aria-label': '快速关键词检索', onKeydown: onIntelSearchKeydown }" size="tiny" placeholder="检索标题 / 地点..." clearable />
              </div>
            </div>

            <!-- 列表与正文展示 -->
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
              <!-- 左侧条目栏 -->
              <div class="p-2.5 rounded bg-slate-900 border border-slate-800 space-y-1.5">
                <div class="text-[11px] font-bold text-gray-400 flex flex-wrap items-center justify-between gap-1">
                  <span role="status" aria-live="polite" aria-atomic="true">已购情报清单 ({{ filteredIntelList.length }})</span>
                  <span class="text-[10px] text-amber-400 font-mono">MODEL.entries()</span>
                </div>
                <button
                  v-if="filteredIntelList.length && (activeQuery || selectedLocation !== 'all' || selectedSection !== 'all')"
                  type="button"
                  class="systems-reset-btn px-2.5 py-1 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
                  @click="resetIntelFilters"
                >重置筛选条件</button>
                <div v-if="filteredIntelList.length === 0" class="text-center py-6 text-gray-400 text-xs space-y-2" role="status">
                  <div>{{ activeQuery || selectedLocation !== 'all' ? '当前筛选条件下无匹配情报' : '暂无已购情报，请勾选上方酒馆购买' }}</div>
                  <button
                    v-if="activeQuery || selectedLocation !== 'all'"
                    type="button"
                    class="systems-reset-btn px-2.5 py-1 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
                    @click="resetIntelFilters"
                  >重置筛选条件</button>
                </div>
                <button
                  v-for="item in filteredIntelList"
                  :key="item.id"
                  type="button"
                  :aria-pressed="activeIntelEntry?.id === item.id"
                  @click="selectedEntryId = item.id; selectedSection = 'all'"
                  class="w-full text-left p-2 rounded cursor-pointer transition-colors text-xs block"
                  :class="selectedEntryId === item.id ? 'bg-amber-950/60 border border-amber-500/50 text-amber-200' : 'bg-slate-950/60 border border-slate-800 text-gray-300 hover:border-slate-700'"
                >
                  <div class="font-bold flex items-center justify-between">
                    <span>📜 {{ item.title }}</span>
                  </div>
                  <div class="text-[10px] text-gray-400 mt-0.5 flex items-center justify-between">
                    <span>{{ item.location }}</span>
                    <span class="text-amber-400 font-mono">{{ item.cost }}</span>
                  </div>
                </button>
              </div>

              <!-- 右侧正文与会话状态 -->
              <div class="md:col-span-2 p-3 rounded bg-slate-900 border border-slate-800 space-y-2">
                <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-2">
                  <div class="flex flex-wrap items-center gap-2 min-w-0">
                    <span class="min-w-0 text-sm font-bold text-amber-300">{{ activeIntelEntry ? activeIntelEntry.title : '未选中情报' }}</span>
                    <n-tag v-if="activeIntelEntry" size="tiny" type="info">{{ activeIntelEntry.location }}</n-tag>
                  </div>
                  <div class="text-[10px] text-cyan-300 font-mono">
                    Owner: {{ activeOwner }} | Cycle: {{ activeCycle }}
                  </div>
                </div>

                <div class="p-2.5 rounded bg-slate-950/90 border border-slate-800/80 min-h-[80px] text-gray-200 text-xs leading-relaxed whitespace-pre-line">
                  {{ displayContent }}
                </div>

                <!-- 会话日志 -->
                <div class="p-2 rounded bg-black/40 border border-slate-800/60 text-[10px] font-mono space-y-0.5">
                  <div class="text-gray-500 font-bold">会话内存日志 (Session Lifecycle Trace):</div>
                  <div v-for="(log, idx) in sessionLog" :key="idx" class="text-amber-400/90 systems-wrap-text">
                    &gt; {{ log }}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 酒馆微醺状态机与步数醒酒管线架构 (Tavern Buzz State & Sobering Walk Engine) -->
      <n-card hoverable class="border border-amber-900/60 bg-[#1a140b]/90 rounded-xl md:col-span-2" title="🍺 酒馆微醺状态机与步数醒酒管线架构 (Tavern Buzz State & Sobering Walk Engine)">
        <div class="space-y-4 text-xs leading-relaxed">
          <p class="text-gray-300">
            对齐 Godot 引擎 <code>tavern_buzz_drink.gd</code>、<code>tavern_buzz_effect.gd</code> 与 <code>tavern_buzz_state.gd</code> 最新实机管线：实装酒馆饮酒递进微醺状态机、28px 步距累加醒酒算法、Shader 径向色散滤镜与精灵步态摆动模拟。
          </p>

          <!-- 核心三大架构设计 -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 四阶微醺状态机 (Phase Machine):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>清醒 (Sober):</strong> 初始 0 杯，滤镜强度 strength = 0.0，无画面失真与步态偏摆。</li>
                <li><strong>微醺 (LightBuzz):</strong> 1~2 杯，酒意初起，保留清醒视界，重置当前已走步距。</li>
                <li><strong>酩酊大醉 (Drunk):</strong> &ge;3 杯，激活全屏径向色散与每 3 整步 &plusmn;4px 精灵交替晃动。</li>
                <li><strong>平滑醒酒 (Sobering):</strong> 走满 30 步 (840px) 触发平滑淡出，1 秒内强度渐变归零。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 视差色散与步态晃动算法:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>径向色散 Shader:</strong> 采用 <code>FILTER_SHADER</code> 在视口径向施加 R/B 频段偏移，平滑度与 strength 强关联。</li>
                <li><strong>交替晃动数学 (sway_pixels):</strong> <code>steps = floor(walked / 28px)</code>，步数&ge;3 且处于 Drunk 时，每 3 步在 &plusmn;4px 间反向震荡。</li>
                <li><strong>对白与静止避让:</strong> 仅计物理位移，对话或站立静止绝不推进醒酒步距。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-purple-300 font-bold">⭐ 零污染与场景生命周期安全:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>非持久化保全:</strong> 微醺杯数与步数绝不写入存档、StoryManager 旗标或战斗系统。</li>
                <li><strong>退场即时销毁 (_retire):</strong> 切图、换档或退出酒馆立即触发 <code>queue_free()</code>，杜绝跨场景幽灵滞留。</li>
                <li><strong>再来一杯经济锁:</strong> 单杯固定 10G，金币不足即刻终止且不扣除余额，已购情报永久免费重读。</li>
              </ul>
            </div>
          </div>

          <!-- 交互推演台: 酒馆买酒微醺与步距醒酒全息演练台 -->
          <div class="p-4 bg-slate-950/90 rounded-xl border border-amber-700/40 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-amber-900/30 pb-2">
              <div class="flex items-center gap-2">
                <span class="text-amber-400 font-bold text-sm">🧪 酒馆买酒微醺与步距醒酒全息演练台</span>
                <n-tag size="tiny" type="warning" round>Tavern Buzz Studio</n-tag>
              </div>
              <div class="flex items-center gap-2">
                <span class="text-gray-400 text-xs">金币钱包:</span>
                <span class="text-amber-400 font-mono font-bold text-xs">{{ buzzGold }} G</span>
                <n-button size="tiny" secondary type="warning" @click="buzzGold += 50">
                  +50G 充钱包
                </n-button>
                <n-button size="tiny" secondary type="error" @click="leaveTavern">
                  🚪 离开酒馆 (切图退役)
                </n-button>
              </div>
            </div>

            <!-- 控制按钮群与状态展示 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-3 bg-slate-900/70 p-3 rounded-lg border border-slate-800">
              <div class="space-y-1">
                <span class="text-gray-400 text-[10px] block">酒馆吧台交互 (10G/杯):</span>
                <n-button size="small" type="warning" block @click="buyDrink">
                  🍺 再来一杯 (10G)
                </n-button>
                <div class="text-[10px] text-gray-500">累计已饮: <strong class="text-amber-300 font-mono">{{ buzzCups }}</strong> 杯</div>
              </div>

              <div class="space-y-1">
                <span class="text-gray-400 text-[10px] block">物理移动模拟 (28px/步):</span>
                <div class="grid grid-cols-3 gap-1">
                  <n-button size="tiny" secondary @click="walkSteps(1)">+1 步</n-button>
                  <n-button size="tiny" secondary @click="walkSteps(5)">+5 步</n-button>
                  <n-button size="tiny" type="info" secondary @click="walkSteps(30)">+30 步</n-button>
                </div>
                <div class="text-[10px] text-gray-500">步数: <span class="text-cyan-300 font-mono">{{ buzzSteps }}</span>/30 步 ({{ buzzWalkedPixels }}px)</div>
              </div>

              <div class="space-y-1">
                <span class="text-gray-400 text-[10px] block">当前醉酒阶段 (Phase):</span>
                <div class="flex items-center gap-2">
                  <n-tag
                    :type="buzzPhase === 'Sober' ? 'default' : buzzPhase === 'LightBuzz' ? 'warning' : buzzPhase === 'Drunk' ? 'error' : 'success'"
                    size="small"
                  >
                    {{ buzzPhase === 'Sober' ? '😊 清醒 (Sober)' : buzzPhase === 'LightBuzz' ? '🍺 微醺 (LightBuzz)' : buzzPhase === 'Drunk' ? '🥴 酩酊大醉 (Drunk)' : '🍃 醒酒消退中' }}
                  </n-tag>
                </div>
                <div class="text-[10px] text-gray-400">滤镜强度: <span class="font-mono text-purple-300">{{ buzzStrength.toFixed(2) }}</span></div>
              </div>

              <div class="space-y-1">
                <span class="text-gray-400 text-[10px] block">精灵左右晃动偏移 (sway_pixels):</span>
                <div class="text-base font-black font-mono text-amber-300">
                  {{ buzzSway > 0 ? '+' : '' }}{{ buzzSway }} px
                </div>
                <div class="text-[10px] text-gray-500">每 3 步交替 &plusmn;4px &times; strength</div>
              </div>
            </div>

            <!-- 可视化视差与精灵摆动实时投影 -->
            <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
              <!-- 精灵步态模拟视窗 -->
              <div class="p-3 bg-slate-900 rounded-lg border border-slate-800 space-y-2">
                <div class="text-[11px] font-bold text-gray-300 flex items-center justify-between">
                  <span>角色精灵位移全息投影 (LeaderSprite.offset.x)</span>
                  <span class="text-[10px] text-cyan-400 font-mono">28px/Step · sway: {{ buzzSway }}px</span>
                </div>
                <div class="h-28 bg-gradient-to-b from-slate-950 to-slate-900 rounded border border-slate-800 flex items-center justify-center relative overflow-hidden">
                  <!-- 步态指示线 -->
                  <div class="absolute inset-y-0 left-1/2 w-0.5 bg-cyan-500/20 pointer-events-none"></div>
                  <!-- 精灵模拟物 -->
                  <div
                    class="transition-transform duration-200 flex flex-col items-center"
                    :style="{ transform: `translateX(${buzzSway * 6}px)` }"
                  >
                    <div class="text-3xl filter select-none" :style="{ filter: `blur(${buzzStrength * 1.5}px)` }">
                      {{ buzzPhase === 'Drunk' ? '🥴' : buzzPhase === 'LightBuzz' ? '😏' : '🧙‍♂️' }}
                    </div>
                    <span class="text-[10px] font-mono text-amber-300 mt-1">Offset: {{ buzzSway }}px</span>
                  </div>
                  <!-- 滤镜状态水印 -->
                  <div class="absolute bottom-1 right-2 text-[10px] font-mono text-gray-500">
                    Shader Dispersion: {{ (buzzStrength * 100).toFixed(0) }}%
                  </div>
                </div>
              </div>

              <!-- 状态机流水日志 -->
              <div class="p-3 bg-slate-900 rounded-lg border border-slate-800 space-y-2">
                <div class="text-[11px] font-bold text-gray-300 flex items-center justify-between">
                  <span>微醺生命周期审计追踪 (TavernBuzz Trace)</span>
                  <span class="text-[10px] text-amber-400 font-mono">SOBER_STEPS = 30</span>
                </div>
                <div class="p-2 rounded bg-black/40 border border-slate-800/80 min-h-[96px] text-[10px] font-mono space-y-1">
                  <div v-for="(log, idx) in buzzLog" :key="idx" class="text-amber-300/90 systems-wrap-text">
                    &gt; {{ log }}
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 米西迪亚秘术与白魔专属魔导消耗折减架构 (Mysidia Spells & Personal MP Cost Engine) -->
      <n-card hoverable class="border border-purple-900/60 bg-[#150f24]/90 rounded-xl md:col-span-2" title="🔮 米西迪亚秘术与白魔专属魔导消耗折减架构 (Mysidia Spells & Personal MP Cost Engine)">
        <div class="space-y-4 text-xs leading-relaxed">
          <p class="text-gray-300">
            对齐 Godot 引擎 <code>mysidia_magic_effects.gd</code> 与 <code>personal_magic_cost.gd</code> 最新实机管线：全息实装米西迪亚全复活、爆炎、爆雪、全域强加速与重力术等课业，白魔专属圣物 (Item 2121) 友方治疗/复活 50% MP 减半折扣算法，以及非 Boss 战时重力术削减 25% 当前生命的安全门禁。
          </p>

          <!-- 核心三大架构设计 -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-purple-300 font-bold">⭐ 米西迪亚秘术规约 ({{ mysidiaSpellOptions.length }}):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>mysidia_arise:</strong> 白魔法 Lv.6, 60 MP, 友方单体 100% 满生命复活。</li>
                <li><strong>mysidia_firaga:</strong> 黑魔法 Lv.5, 40 MP, 威力 240, 火属性单体 (支持全域分摊)。</li>
                <li><strong>mysidia_blizzaga:</strong> 黑魔法 Lv.5, 40 MP, 威力 240, 冰属性单体 (支持全域分摊)。</li>
                <li><strong>mysidia_hastega:</strong> 时魔导 Lv.5, 30 MP, 友方全域强加速 (+50% ATB 速率)。</li>
                <li><strong>mysidia_gravity:</strong> 时魔导 Lv.5, 24 MP, 削减目标 25% 当前生命 (非 Boss 独占)。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 白魔专属折减算法 (Item 2121):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>白名单契约:</strong> 仅作用于 <code>cure, cura, curaga, life, mysidia_arise</code>。</li>
                <li><strong>折减数学:</strong> <code>maxi(1, ceili(float(canonical_cost) * 0.5))</code>，60 MP 骤降为 30 MP！</li>
                <li><strong>友方限定守卫:</strong> 目标阵营必须为 <code>BattleModel.TEAM_PARTY</code>，敌对释放不享优惠。</li>
                <li><strong>零持久化污染:</strong> 仅在战斗中即时投影，不修改数据库条目真实规范 MP。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 重力术严苛安全门禁:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>Boss 免疫熔断:</strong> <code>is_boss == true</code> 或多阶段 Boss 全场随从严禁重力术。</li>
                <li><strong>状态免疫守卫:</strong> 目标持有 <code>gravity</code> 状态免疫时强制返回 0 伤害。</li>
                <li><strong>削减上限钳制:</strong> <code>mini(target.hp - 1, floor(target.hp * 0.25))</code>，绝不直接击杀。</li>
              </ul>
            </div>
          </div>

          <!-- 交互推演台: 米西迪亚秘术施法与折减推演台 -->
          <div class="p-4 bg-slate-950/90 rounded-xl border border-purple-700/40 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-purple-900/30 pb-2">
              <div class="flex items-center gap-2">
                <span class="text-purple-400 font-bold text-sm">🧪 米西迪亚秘术施法与折减推演台</span>
                <n-tag size="tiny" type="info" round>Mysidia Magic Studio</n-tag>
              </div>
              <div class="flex items-center gap-2">
                <n-button size="tiny" secondary type="warning" @click="resetMysidiaStudio">
                  🔄 重置演练
                </n-button>
              </div>
            </div>

            <!-- 控制面板 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-3 bg-slate-900/60 p-3 rounded-lg border border-slate-800">
              <div class="space-y-1 min-w-0 md:col-span-2">
                <div class="text-gray-400 text-[10px] font-bold">选择施法秘术 (Magic Spell):</div>
                <n-select id="systems-mysidia-spell" name="systems-mysidia-spell" v-control-id v-control-label="'选择施法秘术'" aria-label="选择施法秘术" v-model:value="selectedMysidiaSpell" size="small" :options="mysidiaSpellOptions" />
              </div>

              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">目标阵营与遭遇环境:</div>
                <label class="flex items-center gap-1.5 text-xs text-gray-300 cursor-pointer mt-1">
                  <input id="systems-mysidia-target-friend" name="systems-mysidia-target-friend" type="checkbox" v-model="mysidiaTargetIsFriend" />
                  <span>目标为友方同伴 (Team Party)</span>
                </label>
                <label class="flex items-center gap-1.5 text-xs text-gray-300 cursor-pointer">
                  <input id="systems-mysidia-boss-encounter" name="systems-mysidia-boss-encounter" type="checkbox" v-model="mysidiaIsBossEncounter" />
                  <span>当前处于 Boss 战遭遇</span>
                </label>
              </div>

              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">专属圣物 (Item 2121):</div>
                <label class="flex items-center gap-1.5 text-xs text-gray-300 cursor-pointer mt-1">
                  <input id="systems-mysidia-has-item-2121" name="systems-mysidia-has-item-2121" type="checkbox" v-model="mysidiaHasItem2121" />
                  <span>佩戴白魔专属圣物 (2121)</span>
                </label>
                <div class="text-[10px] text-cyan-400 mt-1">
                  生效状态: {{ mysidiaIsDiscountActive ? '✨ 治疗/复活 50% 折扣已激活' : '无魔导折减' }}
                </div>
              </div>

              <div class="space-y-1">
                <label for="systems-mysidia-target-hp" class="text-gray-400 text-[10px] font-bold block">目标当前生命值 (Target HP):</label>
                <div class="flex items-center gap-2">
                  <span class="text-xs font-mono text-amber-400 font-bold">{{ mysidiaTargetHp }} / 4000</span>
                </div>
                <input
                  id="systems-mysidia-target-hp"
                  name="systems-mysidia-target-hp"
                  aria-label="目标当前生命值 (Target HP)"
                  type="range"
                  v-model.number="mysidiaTargetHp"
                  :min="0"
                  :max="4000"
                  :step="50"
                  class="w-full accent-purple-500 cursor-pointer mt-1"
                />
              </div>
            </div>

            <!-- 施法演算与消耗对比 -->
            <div class="p-3 bg-slate-900 rounded-lg border border-slate-800 space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-2">
                <div class="flex items-center gap-2">
                  <n-button size="small" type="primary" secondary @click="castMysidiaSpell">
                    🪄 执行施法结算 (Cast Magic)
                  </n-button>
                  <span class="text-xs text-gray-400">
                    实扣 MP: <strong class="text-cyan-400 font-mono text-sm">{{ mysidiaResolvedMpCost }} MP</strong>
                    <span v-if="mysidiaIsDiscountActive" class="text-emerald-400 text-[11px] ml-1">
                      (原标价 {{ mysidiaBaseMpCost }} MP 降 50%)
                    </span>
                  </span>
                </div>

                <div class="text-[11px] font-mono text-purple-300">
                  SQL规范检验: valid_entry() == true
                </div>
              </div>

              <!-- 施法结果展示卡 -->
              <div v-if="lastMysidiaCastResult" class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-center pt-1">
                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">实付 MP 扣除</div>
                  <div class="text-lg font-mono font-bold text-cyan-400">{{ lastMysidiaCastResult.mpCost }} MP</div>
                  <div class="text-[9px] text-gray-500">{{ lastMysidiaCastResult.mpDesc }}</div>
                </div>

                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">秘术威力与效果</div>
                  <div class="text-lg font-mono font-bold" :class="lastMysidiaCastResult.success ? 'text-emerald-400' : 'text-rose-400'">
                    {{ lastMysidiaCastResult.effectText }}
                  </div>
                  <div class="text-[9px]" :class="lastMysidiaCastResult.success ? 'text-emerald-300' : 'text-rose-300'">
                    {{ lastMysidiaCastResult.effectDesc }}
                  </div>
                </div>

                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">目标生命结算变动</div>
                  <div class="text-lg font-mono font-bold text-amber-400">
                    {{ lastMysidiaCastResult.targetHpText }}
                  </div>
                  <div class="text-[9px] text-gray-500">{{ lastMysidiaCastResult.targetHpDesc }}</div>
                </div>
              </div>

              <!-- 审计追踪 -->
              <div class="p-2 rounded bg-black/40 border border-slate-800/80 text-[10px] font-mono space-y-1">
                <div class="text-gray-500 font-bold">米西迪亚秘术生命周期审计 (Mysidia Magic Resolver Trace):</div>
                <div v-for="(log, idx) in mysidiaTraceLogs" :key="idx" class="text-purple-300 systems-wrap-text">
                  &gt; {{ log }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </n-card>

      <!-- NG+ 多周目跃迁架构与继承预算推演台 (基于 new_game_plus.gd) -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#091812]/90 rounded-xl md:col-span-2" title="🔄 NG+ 多周目跃迁架构与继承预算推演台 (New Game+ Inheritance Studio)">
        <div class="space-y-4 text-xs leading-relaxed">
          <p class="text-gray-300">
            对齐 Godot 引擎 <code>new_game_plus.gd</code> 实机规约：从已通关存档发起新周目跃迁，等级回到 Lv.1 (41HP/15MP)，完整继承职业熟练度 (JLV/JP/AP) 与已购魔法库，剧情道具安全注销 (保留力量护腕2125)，支持金币/代币平滑转接与梦魇难度挑战。
          </p>

          <!-- 核心三大架构设计 -->
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 准入资格与事务备份防坏档:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>双星认证：</strong><code>clear_star == true</code> 且 <code>ng_plus_eligible == true</code>。</li>
                <li><strong>SAVEPOINT 安全保护：</strong>SQL 事务与 <code>player_magic.json</code> 预留回滚备份。</li>
                <li><strong>周目安全跃迁：</strong><code>cycle_index = cycle + 1</code>，防止大数溢出。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 基础重置与专属初始速度:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>基线数值：</strong>重置为 Lv.1, HP 41/41, MP 15/15, ATK 10, DEF 10, Spirit 10。</li>
                <li><strong>专属身手差异：</strong>纳哈特 12, 塞拉 10, 埃癸斯 9, 格雷夫 8, 索尔 7。</li>
                <li><strong>剧情道具清除：</strong>铜项链154与残卷清除，力量护腕2125沿装备库继承。</li>
              </ul>
            </div>

            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 职业极意与魔法全量保留:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>JLV/JP/AP 零抹除：</strong>各职业熟练度与已精通进度完整跨周目结转。</li>
                <li><strong>已购魔法免重购：</strong>白黑时全系已购法术直接在第一章即可调用。</li>
                <li><strong>梦魇模式 (Nightmare):</strong> 跃迁时可自选开启高难怪群修正。</li>
              </ul>
            </div>
          </div>

          <!-- 交互推演台: NG+ 周目跃迁试算 -->
          <div class="p-4 bg-slate-950/90 rounded-xl border border-emerald-700/40 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-emerald-900/30 pb-2">
              <div class="flex items-center gap-2">
                <span class="text-emerald-400 font-bold text-sm">🧪 NG+ 周目跃迁与通关继承推演台</span>
                <n-tag size="tiny" type="success" round>New Game+ Studio</n-tag>
              </div>
              <div class="flex items-center gap-2">
                <n-button size="tiny" secondary type="warning" @click="resetNgPlusStudio">
                  🔄 重置参数
                </n-button>
              </div>
            </div>

            <!-- 控制面板 -->
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-3 bg-slate-900/60 p-3 rounded-lg border border-slate-800">
              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">通关凭证状态 (Clear Certificate):</div>
                <label class="flex items-center gap-1.5 text-xs text-gray-300 cursor-pointer mt-1">
                  <input id="systems-ng-has-clear-star" name="systems-ng-has-clear-star" type="checkbox" v-model="ngHasClearStar" />
                  <span>持有通关星标 (clear_star)</span>
                </label>
                <label class="flex items-center gap-1.5 text-xs text-gray-300 cursor-pointer">
                  <input id="systems-ng-is-eligible" name="systems-ng-is-eligible" type="checkbox" v-model="ngIsEligible" />
                  <span>拥有 NG+ 继承资质 (eligible)</span>
                </label>
              </div>

              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">当前周目与通关次数 (Cycle / Clears):</div>
                <div class="flex items-center gap-2">
                  <span class="text-xs font-mono text-cyan-400 font-bold">第 {{ ngCurrentCycle }} 周目 · {{ ngClearCount }} 次通关</span>
                </div>
                <div class="flex items-center gap-1 mt-1">
                  <n-button size="tiny" secondary @click="ngClearCount = Math.max(1, ngClearCount - 1); ngCurrentCycle = ngClearCount">-1</n-button>
                  <n-button size="tiny" secondary @click="ngClearCount += 1; ngCurrentCycle = ngClearCount">+1</n-button>
                </div>
              </div>

              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">携带金币与赌场代币 (Gold / Tokens):</div>
                <div class="text-xs font-mono text-amber-400 font-bold">{{ ngGold }} G · {{ ngTokens }} 代币</div>
                <div class="flex items-center gap-1 mt-1">
                  <n-button size="tiny" secondary @click="ngGold += 500">+500G</n-button>
                  <n-button size="tiny" secondary @click="ngTokens += 50">+50代币</n-button>
                </div>
              </div>

              <div class="space-y-1">
                <div class="text-gray-400 text-[10px] font-bold">周目跃迁挑战选择:</div>
                <label class="flex items-center gap-1.5 text-xs text-rose-300 cursor-pointer mt-1">
                  <input id="systems-ng-nightmare-mode" name="systems-ng-nightmare-mode" type="checkbox" v-model="ngNightmareMode" />
                  <span>开启【梦魇模式】(Nightmare Mode)</span>
                </label>
                <div class="text-[10px] text-gray-500">怪群强度拉升，全Boss附带二阶段狂暴</div>
              </div>
            </div>

            <!-- 执行跃迁 -->
            <div class="p-3 bg-slate-900 rounded-lg border border-slate-800 space-y-3">
              <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-2">
                <div class="flex items-center gap-2">
                  <n-button size="small" type="primary" secondary @click="executeNgPlusTransition">
                    🚀 发起周目跃迁 (Begin New Game+)
                  </n-button>
                  <span class="text-xs text-gray-400">
                    跃迁后周目: <strong class="text-emerald-400 font-mono text-sm">第 {{ ngCurrentCycle + 1 }} 周目</strong>
                  </span>
                </div>

                <div class="text-[11px] font-mono text-emerald-300">
                  SAVEPOINT: new_game_plus_start (受事务保护)
                </div>
              </div>

              <!-- 跃迁结算结果 -->
              <div v-if="lastNgPlusResult" class="grid grid-cols-1 sm:grid-cols-3 gap-2 text-center pt-1">
                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">周目与通关状态</div>
                  <div class="text-lg font-mono font-bold" :class="lastNgPlusResult.success ? 'text-emerald-400' : 'text-rose-400'">
                    {{ lastNgPlusResult.cycleText }}
                  </div>
                  <div class="text-[9px] text-gray-500">{{ lastNgPlusResult.cycleDesc }}</div>
                </div>

                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">队伍数值基线与速度</div>
                  <div class="text-lg font-mono font-bold text-cyan-400">{{ lastNgPlusResult.statsText }}</div>
                  <div class="text-[9px] text-cyan-300">{{ lastNgPlusResult.statsDesc }}</div>
                </div>

                <div class="p-2 bg-slate-950 rounded border border-slate-800">
                  <div class="text-[10px] text-gray-400">传承资产与难度模式</div>
                  <div class="text-lg font-mono font-bold text-amber-400">{{ lastNgPlusResult.assetsText }}</div>
                  <div class="text-[9px] text-amber-300">{{ lastNgPlusResult.assetsDesc }}</div>
                </div>
              </div>

              <!-- 审计追踪 -->
              <div class="p-2 rounded bg-black/40 border border-slate-800/80 text-[10px] font-mono space-y-1">
                <div class="text-gray-500 font-bold">多周目跃迁审计日志 (NewGamePlus Trace):</div>
                <div v-for="(log, idx) in ngPlusTraceLogs" :key="idx" class="text-emerald-300 systems-wrap-text">
                  &gt; {{ log }}
                </div>
              </div>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 探索菜单独立露营快捷管线与休整恢复架构 -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#0a1c17]/90 rounded-xl md:col-span-2" title="⛺ 探索菜单独立露营快捷管线与休整恢复架构 (Dedicated Camping Shortcut)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            主菜单第 12 项指令全新实装【露营】专页（<code>CampPage</code>），专精野外行军扎营休整，深度结合场景安全许可与原子库存校验。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 第 12 核心主菜单指令:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>双列对称布局:</strong> 无缝填补第 6 行右侧槽位，完全保持主菜单原生面板尺寸。</li>
                <li><strong>零库存空态呈现:</strong> 队伍未携带扎营道具时安全展示空态，返回焦点优雅维持。</li>
                <li><strong>无缝场景过渡:</strong> 0.16 秒自然淡入淡出，不阻断底层逻辑输入监听。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 严格地理许可判据 (CampAccess):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>法定大地图许可:</strong> 仅在大地图（<code>world</code>）与鬼子岛法定光点激活。</li>
                <li><strong>迷宫城镇禁用:</strong> 普通洞窟、神殿与安全城镇自动置灰禁用，杜绝逻辑冲突。</li>
                <li><strong>纯函数边界判据:</strong> 鬼子岛特定光点精确核验坐标范围，防任意跨界滥用。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 原子休整与守恒机制:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>道具定向专精:</strong> 专精野营帐篷 (ID: 11) 与野营小屋 (ID: 21) 恢复逻辑。</li>
                <li><strong>按需使用不浪费:</strong> 队伍全员全健康且无异常时拒绝使用且不扣减道具。</li>
                <li><strong>全局状态守恒:</strong> 休整只变更当前生命/魔力与道具库存，全局状态机完全守恒。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 魔法列表原生双行属性标签架构 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#0d1c29]/90 rounded-xl" title="✨ 魔法列表原生双行属性标签架构 (MagicElementLabel)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            法术选择对话框（<code>item_dialog_entries.gd</code>）与队伍菜单魔法页（<code>magic_page.gd</code>）全面统一规范，无缝接入官方属性提取器（<code>magic_element_label.gd</code>），实现跨场景属性高对比度双行呈现。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
            <div class="text-sky-300 font-bold">⭐ 核心技术规范与容错设计:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>{{ statusElementKeys.length }} 大元素权威解析:</strong> 原生解析 <code>fire/ice/thunder/water/earth/wind/holy/dark</code> 映射为对应中文属性，空/<code>none</code> 显式标明“无属性”，不臆测未知属性。</li>
              <li><strong>双场景统一双行结构:</strong> 首行保留法术正式名称与 MP 消耗（或仅战斗可用状态），次行呈现 20px 高对比度属性行（<code>ElementLabel</code>），队伍菜单保持三列 84px 行高。</li>
              <li><strong>右侧费用列不动:</strong> 保持原有右侧 MP 消耗列对齐与几何尺寸，鼠标穿透（<code>MOUSE_FILTER_IGNORE</code>），不污染原有回传索引与 payload 字典。</li>
              <li><strong>法力不足同步置灰:</strong> 当角色 MP 不足或法术不可用时，属性标签与法术名称同步应用 <code>DISABLED_ENTRY_FONT_COLOR</code> 灰色状态。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 队伍图鉴成就八琴演奏地点清单回顾架构 -->
      <n-card hoverable class="border border-violet-900/60 bg-[#140e2b]/90 rounded-xl" title="🎹 队伍图鉴成就八琴演奏地点清单回顾架构 (PianoRecordList / piano_record_data.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍设置百科成就页（<code>settings_encyclopedia.gd</code>）升级为双列布局，左列 480px 维持总数与琴圣奖励，右列 470px 新增【钢琴演奏记录】只读滚动清单（<code>piano_record_list.gd</code> / <code>piano_record_data.gd</code>）。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-violet-900/30 space-y-1">
            <div class="text-violet-300 font-bold">⭐ 核心技术规范与脱敏防剧透设计:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>当前档 8 位掩码投影:</strong> 复用当前存档的 <code>visited_mask()</code>，严格按 1~8 号琴位索引投影，已演奏项高亮呈现（<code>Color("e0e0e0")</code>），未演奏项灰色呈现（<code>Color("8f96a6")</code>）。</li>
              <li><strong>数据层严密脱敏防剧透:</strong> 未演奏行底层数据结构完全不携带地图名称、地图 ID 或 tooltip，仅输出“d. 未发现钢琴”，从源头杜绝剧透。</li>
              <li><strong>纯只读与业务隔离:</strong> 界面操作纯只读，绝不调用演奏推进、到访写入或奖励下发，返回焦点与原按键链守恒。</li>
              <li><strong>生命周期全态守护:</strong> 隐藏即刻清空文本，切档、周目轮转、退出场景或祖先节点销毁时永久注销，杜绝旧文本残留复活。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 队伍背包已持有道具名称实时搜索过滤架构 -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#091a14]/90 rounded-xl md:col-span-2" title="🎒 队伍背包已持有道具名称实时搜索过滤架构 (ItemNameSearch / item_page.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍菜单道具背包界面（<code>item_page.gd</code>）标题行右侧（<code>x:600, y:4, 568×44</code>）正式接入专属搜索栏组件（<code>ItemNameSearch / item_name_search.gd</code>），实现分类内正持有道具的实时模糊检索。
          </p>
          <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
            <div class="text-emerald-300 font-bold">⭐ 核心技术规范与交互安全机制:</div>
            <ul class="list-disc list-inside text-gray-400 space-y-1">
              <li><strong>当前分类正持有量严格过滤:</strong> 仅对当前选定分类下数量 &gt; 0 的已持有道具名称参与 64 字符模糊检索，不搜索未持有道具，从底层防范信息泄露。</li>
              <li><strong>键盘与手柄焦点平滑流转:</strong> 检索有匹配项时按 <code>Enter</code> 快速将焦点下沉至道具网格首项；按 <code>Esc</code> 或轻点右侧 <code>X</code> 按钮即刻清空查询并无缝还原当前分类全量列表。</li>
              <li><strong>零结果独立空态与防误触:</strong> 无匹配项时网格呈现“未找到已持有道具”空态提示并自动禁用【使用】与【丢弃】操作，编辑焦点仍留在输入框避免断流。</li>
              <li><strong>露营专页与整理合同保持:</strong> 露营子页（<code>camp_page.gd</code>）显式不挂载搜索框保持精炼；道具整理（Sort）保留查询文本即时重排，Use 与 Discard 契约完全守恒。</li>
            </ul>
          </div>
        </div>
      </n-card>

      <!-- 角色状态参数页当前防护详情只读架构 -->
      <n-card hoverable class="border border-amber-900/60 bg-[#17130b]/90 rounded-xl md:col-span-2" title="🛡️ 角色状态参数页当前防护详情只读架构 (StatusProtectionView / status_protection_data.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍菜单角色状态参数界面（<code>status_page.gd</code>）底栏原空位正式接入【防护详情】（<code>ProtectionButton</code> / <code>status_protection_view.gd</code>），直接复用原刷新流程完成投影的当前角色本人数据，以 <code>1160×780</code> 暗金边框全景解析 {{ statusElementKeys.length }} 大元素与明确异常抗性。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ {{ statusElementKeys.length }} 大元素四象防护归类:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>标准元素序列:</strong> 严格按 <code>火、冰、雷、水、土、风、光、暗</code> 8 列顺序输出。</li>
                <li><strong>抗性倍率映射:</strong> <code>&gt; 1</code> 判定为弱点、<code>== 0</code> 判定为免疫、<code>&lt; 0</code> 判定为吸收、<code>&lt; 1</code> 判定为抗性、默认展现普通。</li>
                <li><strong>坏值防护保障:</strong> 遇到非有限数值整份拒绝，绝不用假倍率掩盖不可信的防护。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 明确异常免疫中文白名单:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>全免疫快照标识:</strong> 存在 <code>*</code> 通配符时直接输出“全状态免疫”。</li>
                <li><strong>词条规范对齐:</strong> 汇聚战斗常量白名单，增补数据库标准【即死】、【减速】与学城课程规范词【急速】。</li>
                <li><strong>顿号分隔与无状态说明:</strong> 明确去重并以顿号 <code>、</code> 串联；空状态明确标明“无”。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 零二次计算与生命周期隔离:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>严守只读防重算:</strong> 绝不新增队伍 getter、战斗 Actor 或二次 apply 装备属性。</li>
                <li><strong>法定作用域明示:</strong> 面板底端标明“菜单基础与已穿装备防护，不包含战斗临时屏障、反射或闪避”。</li>
                <li><strong>状态变更安全撤回:</strong> 换人、切周目、场景注销或剧情事件变更时即刻失效快照，防旧数据残留。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 队伍菜单已学魔法名称实时搜索过滤架构 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#091726]/90 rounded-xl md:col-span-2" title="🔮 队伍菜单已学魔法名称实时搜索过滤架构 (MagicNameSearch / magic_page.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍菜单魔法专页（<code>magic_page.gd</code>）标题行右侧空位全新引入【魔法名称搜索】组件（<code>MagicNameSearch / magic_name_search.gd</code>），直接复用已学魔法资格访问器（<code>JobMagicAccess</code>），对当前分类下具备施法资格的魔法名称进行 64 字符实时检索。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 当前分类与职业资格双重过滤:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>合资格已学魔法过滤:</strong> 仅在当前施法者职业合法且已习得的法术集合中检索，不跨分类不泄露未学法术。</li>
                <li><strong>跨分类保持与换人重置:</strong> 在白/黑/时/召唤等分类间切换时保留查询词，切换队伍施法者时自动清空。</li>
                <li><strong>清空与还原契约:</strong> 按 <code>Esc</code> 或轻点右侧 <code>X</code> 按钮即刻清空输入并完整恢复当前分类全部法术。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 目标选择与施法授权安全保护:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>施法选目标期间禁用搜索:</strong> 唤起目标选择界面时搜索框自动隐藏禁用，严守同一页面上下文的施法授权。</li>
                <li><strong>施法取消与成功保留状态:</strong> 无论施法成功扣减 MP 还是中途取消目标，均优雅保留搜索查询与键盘焦点。</li>
                <li><strong>零结果空态与防误触:</strong> 无匹配法术时呈现空态提示并禁用点击，光标保持在输入框中避免打断输入。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 既有视觉与排版 100% 守恒:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>三列 84px 行高保持:</strong> 保持原有网格几何规范，右侧 MP 消耗数值列穿透防误触。</li>
                <li><strong>原生双行属性标签守恒:</strong> 严格保留 <code>magic_element_label.gd</code> 高对比度双行属性呈现。</li>
                <li><strong>法力不足灰字联动:</strong> MP 不足或不可用法术保持 <code>DISABLED_ENTRY_FONT_COLOR</code> 禁用状态。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 队伍菜单装备名称实时搜索过滤架构 -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#08201a]/90 rounded-xl md:col-span-2" title="🛡️ 队伍菜单装备候选名称搜索过滤架构 (EquipmentNameSearch / equipment_page.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍菜单装备页（<code>equipment_page.gd</code>）新增【装备名称搜索】组件（<code>equipment_name_search.gd</code>），仅在当前部位已持有且当前角色可装备的候选中按名称检索，不扩大目录，不泄露未持有装备。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 检索范围与交互:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>仅缩小当前列表:</strong> 空查询保持原有灰项显示；输入后只匹配本部位持有且可装备的候选。</li>
                <li><strong>换人/换部位清空:</strong> 切换队员或点选新部位时自动清空查询。</li>
                <li><strong>Enter 聚焦首个结果:</strong> 回车仅将焦点移到首个可装备结果，“卸下”入口不充当零匹配默认确认。</li>
                <li><strong>零结果空态:</strong> 无匹配时显示“未找到可装备的名称”。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 换装事务守卫不变:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>资格判断共用:</strong> 与实际换装共用 <code>can_equip_party_equipment</code>，界面不解锁职业、不卸下旧档已穿装备。</li>
                <li><strong>最强装备不受限:</strong> “最强”选择继续直接调用原 <code>_equip</code>，不受查询限制。</li>
                <li><strong>失效即撤销:</strong> 搜索控件失效时仅撤销查询展示，不触碰换装事务状态。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 队伍菜单能力页名称搜索架构 -->
      <n-card hoverable class="border border-violet-900/60 bg-[#150d24]/90 rounded-xl md:col-span-2" title="📜 队伍菜单能力列表名称搜索架构 (AbilityNameSearch / ability_page.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            队伍菜单能力页（<code>ability_page.gd</code>）标题行空位新增【能力名称搜索】（<code>ability_name_search.gd</code>，继承物品页固定身份输入），只筛当前角色下方原有可见能力列表，上方职业技摘要保持不变。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-violet-900/30 space-y-1">
              <div class="text-violet-300 font-bold">⭐ 检索与交互:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>沿原目录筛选:</strong> 沿用原 <code>_collect_entries</code>（职业等级/旗标、共享教学、本人精通与原魔法），只筛缓存临时数组，不重读角色、资格或 SQL。</li>
                <li><strong>清空与换人:</strong> 清空即恢复全部；切换角色自动清空查询；排序保留当前查询。</li>
                <li><strong>Enter 只聚焦结果:</strong> 回车仅把焦点移到结果查看原说明，空结果持续编辑，Esc 清空查询。</li>
                <li><strong>独立空态:</strong> 下方无匹配有独立提示，原空目录仍显示原有说明。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-violet-900/30 space-y-1">
              <div class="text-fuchsia-300 font-bold">⭐ 范围与守卫:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>仅查看:</strong> 不增加装备、遗忘、施放或新的持久化。</li>
                <li><strong>页面身份绑定:</strong> 输入额外绑定场景与祖先退场，旧的被筛掉按钮不能回填正文，退场后不能复活同一输入。</li>
                <li><strong>不换资格口径:</strong> 不改用魔法页的 SQL 教材资格。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 地图实时悬赏 HUD 与动态巡航标记系统 -->
      <n-card hoverable class="border border-amber-900/60 bg-[#1f160b]/90 rounded-xl md:col-span-2" title="🧭 地图实时悬赏 HUD 与动态巡航标记系统 (BountyTrackingHUD & Marker)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机大地图与地宫新增常驻独立悬赏巡航图层（<code>bounty_tracking_hud.gd</code> 与 <code>bounty_tracking_marker.gd</code>），挂载于 CanvasLayer 5，实现全 5 阶悬赏任务（Rank D/C/B/A/S）的实时方位导向与回访交接。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ HUD 架构与状态投影:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>讨伐态与领赏态自动流转:</strong> 未击破时自动指示混沌神殿对应专属怪坐标；击破后无缝平滑切至晨辉酒馆【悬赏领赏员】交还方位。</li>
                <li><strong>幂等安装与旧档隔离:</strong> 读档或换图时执行 <code>install</code> 检查，销毁已撤权旧实例，防止跨档幽灵 HUD。</li>
                <li><strong>非侵入式画布渲染:</strong> 标识节点挂载于地图 CanvasLayer，始终处于原生菜单与任务对话框层级下方，零点击穿透。</li>
                <li><strong>折叠展开交互:</strong> 仅记录当前地图阶段展开状态，切图与转场不持久化脏状态。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-yellow-300 font-bold">⭐ 纯读门禁守卫:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>对话与移动锁定规避:</strong> 对话激活、菜单呼出或转场黑屏期间自动休眠，解除后瞬时重连。</li>
                <li><strong>三旗真布尔强校验:</strong> 严格读取 <code>accept_flag</code> / <code>victory_flag</code> / <code>complete_flag</code> 真实布尔类型，坏档整数不投影。</li>
                <li><strong>活来源验证:</strong> 仅当控制器 <code>_current()</code> 且宿主未锁定时授标，伪冒替身自动剥夺标记。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 酒馆微醺醒酒步距与情报点单体系 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#0d1827]/90 rounded-xl md:col-span-2" title="🍺 酒馆微醺醒酒步距与怪物属性情报点单系统 (TavernIntelSystem)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            晨辉王城酒馆新增点单交互与醒酒步距物理仿真体系（<code>tavern_ale_order.gd</code> 与 <code>tavern_stout_order.gd</code>），提供淡麦酒石径路线与矮人黑啤怪物元素属性情报。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 清冽淡麦酒 (10G) 与微醺步距:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>微醺与醉酒状态阶梯:</strong> 1～2 杯微醺、3 杯起醉酒，每次饮酒重置 30 步实际有效移动醒酒步距。</li>
                <li><strong>物理步距严谨判定:</strong> 静止、原地撞墙或对话锁定不计步；离开酒馆瞬时清醒，醉意不写入存档。</li>
                <li><strong>视觉动效尊重设置:</strong> 晃动动效遵从玩家全局震动开关，关闭时不展示醉步与色散。</li>
                <li><strong>已购情报回看:</strong> 购买后在原地理卷酒馆详情可免费回看始源神殿石径提示。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 矮人黑啤 (50G) 与属性情报浏览器:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>元素倍率深度情报:</strong> 购买解锁沼泽洞窟绿色粘液怪弱点与全元素承伤倍率。</li>
                <li><strong>常驻情报浏览器:</strong> 购买后在酒馆常驻 <code>tavern_monster_intel_browser.gd</code> 免费重读，永久免付费。</li>
                <li><strong>金币门禁与事务安全:</strong> 不足 50G 确认按钮自动禁用；取消或外部切图永久安全销毁订单。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 存档备份与字段预检系统架构 -->
      <n-card hoverable class="border border-teal-900/60 bg-[#081e1e]/90 rounded-xl md:col-span-2" title="🛡️ 外部存档备份字段预检与完整性自检系统 (SaveBackupInspection / save_backup_inspection.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            新增独立外部存档安全自检入口（<code>save_backup_inspection.gd</code> 与 <code>save_backup_inspection_ui.gd</code>），在玩家恢复备份或导入多槽位快照前执行非侵入式字段预检，杜绝坏档、死档与篡改污染。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-teal-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 零写入安全防线:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>8 MiB 文件体积上限保护:</strong> 限制入口解析体积不超过 8 MiB，防止超大异常文件内存耗尽。</li>
                <li><strong>检查前后双哈希校验:</strong> 读取前后对比二进制指纹（<code>before.bytes == after.bytes</code>），文件变动即时阻断。</li>
                <li><strong>纯读无副作用:</strong> 仅执行字段预检，不调用任何底层导入、恢复或持久化 API，当前活跃存档不受影响。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-teal-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 分页投影与整单把关:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>分页无损预览:</strong> 每页投影 5 份存档条目，支持翻页查阅角色属性、章节与时间戳。</li>
                <li><strong>整单整份拒绝策略:</strong> 一旦发现任意记录字段不合格，整份文件全部拒绝，防止残留破损槽位。</li>
                <li><strong>容量门禁显式告警:</strong> 超出 30 份上限的记录明确提示不进入列表，清晰明了。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 悬赏奖励装备瞬时假设对照系统 -->
      <n-card hoverable class="border border-indigo-900/60 bg-[#12132b]/90 rounded-xl md:col-span-2" title="⚔️ 悬赏奖励神装瞬时假设对照系统 (BountyRewardEquipmentCompare)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            晨辉酒馆领赏前新增瞬时对照服务（<code>bounty_reward_equipment_compare.gd</code>），在不入包、不穿戴、不初始化角色实体的前提下，为在控队员生成奖励神装与当前穿戴的数值对照。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-indigo-300 font-bold">⭐ 瞬时假设特性:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>仅借正式 Offer 比较:</strong> 仅根据领赏清单 ID 解析槽位与属性，假设替换右手武器与防具。</li>
                <li><strong>严格操控交集:</strong> 仅提取当前真正受控的在编队员，拒收非法数据与坏类型。</li>
                <li><strong>双持基底无损保留:</strong> 完整复制 <code>_dual_wield_base</code>，兼顾忍者双持与单手武器对比精度。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-blue-300 font-bold">⭐ 架构与边界安全:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>容量独立模型:</strong> 与 <code>bounty_reward_capacity_model.gd</code> 配合，有容量才发放，容量不足保留待领。</li>
                <li><strong>无状态泄漏:</strong> 对照完成后瞬时释放 RefCounted 对象，无全局引用滞留。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 全队装备预设方案与快照切换体系 -->
      <n-card hoverable class="border border-orange-900/60 bg-[#1e1509]/90 rounded-xl md:col-span-2" title="🎽 全队装备预设方案与快照切换体系 (EquipmentPresets / equipment_presets.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机队伍菜单与装备管理正式实装多预设方案架构（<code>equipment_presets.gd</code> 与 <code>equipment_preset_panel.gd</code>），每位在控角色拥有 {{ equipmentPresetSlots.length }} 份独立配装方案，实现一键捕获、差值对比与安全应用。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-orange-900/30 space-y-1">
              <div class="text-orange-300 font-bold">⭐ 方案契约与六槽规范:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>固定 {{ equipmentPresetSlots.length }} 份方案容量:</strong> 每位角色（nahart, sera, aegis, grave, sol）固定分配 {{ equipmentPresetSlots.length }} 份方案槽位。</li>
                <li><strong>合法槽位绑定:</strong> 覆盖 weapon, offhand_weapon, shield, head, armor, accessory。</li>
                <li><strong>快照捕获 (Capture):</strong> 仅捕获当前真实穿戴装备 ID，不根据高亮候选或显示总值倒推。</li>
                <li><strong>缺件容错与校验:</strong> 允许方案中保留当前背包暂时缺席的合法 ID，应用时显式提示缺件并拒绝违规穿戴。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-orange-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 差值演算与穿戴安全:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>预设对比 (Preview Diff):</strong> 应用前调用 <code>COMPARE</code> 计算攻防敏数值涨跌与属性变化。</li>
                <li><strong>职业规则共用守卫:</strong> 严格遵守各职业装备资质，忍者双持与盾牌槽位逻辑互斥守恒。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 魔法教材来源透视与共享/个人学习溯源体系 -->
      <n-card hoverable class="border border-cyan-900/60 bg-[#0a1827]/90 rounded-xl md:col-span-2" title="✨ 魔法教材来源透视与学习溯源体系 (MagicUILearningSource / magic_ui_learning_source.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            魔法详情页新增只读教材来源溯源组件（<code>magic_ui_learning_source.gd</code>），精准区分队伍共享教材与个人专精魔法，明确展示职业施法资格。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-cyan-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 双轨教材溯源:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>队伍共享教材（已取得）:</strong> 查验 <code>player_magic</code> 购买状态，只要队伍习得，符合职业的角色均可调配。</li>
                <li><strong>本人教材（已启用）:</strong> 查验 <code>character_magic</code> 角色专属魔法槽，记录个人专属觉醒特技。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-cyan-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 纯读与职业资格解释:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>职业资格动态解释:</strong> 结合角色当前职业解释施法权，杜绝职业不符时的错误引导。</li>
                <li><strong>无状态副作用:</strong> 纯读 SQLite 数据库，不修改魔法槽位或消耗道具。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 职业特技解锁入列资格判读架构 -->
      <n-card hoverable class="border border-blue-900/60 bg-[#09172e]/90 rounded-xl md:col-span-2" title="📜 职业特技解锁与战斗入列资格判读架构 (JobSkillDescriptionEligibility)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机职业页面新增特技解锁与入列判据组件（<code>job_skill_description_eligibility.gd</code> 与 <code>job_skill_description_view.gd</code>），精确向玩家说明特技是否真正入列当前战斗快捷队列。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-blue-900/30 space-y-1">
              <div class="text-blue-300 font-bold">⭐ 入列三要素审查:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>当前任职硬性约束:</strong> 仅当队员当前真正任职此职业时才允许入列，未任职者清晰标明“当前未任此职业”。</li>
                <li><strong>JLV 阶梯门禁:</strong> 严格比对本人职业 JLV 记录，未达到需求等级时显示“尚需 JLV X”。</li>
                <li><strong>剧情传承旗标校验:</strong> 涉及时空主线或秘传特技时比对 <code>required_story_flag</code>，缺旗显示“尚缺额外剧情传承”。</li>
                <li><strong>主动战斗特技过滤:</strong> 明确区分常驻被动与战斗入列指令，非战斗指令不作为主动战斗特技入列。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-blue-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 纯读无副作用保证:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>不调用补全履历方法:</strong> 拒读会触发自动补全或改写存档的队伍视图，杜绝坏记录自动合法化。</li>
                <li><strong>隔离多来源技能:</strong> 仅取当前职业目录来源，不混入全队教学或精通继承的同 ID 技能。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 道具使用对象与环境许可智能摘要系统 -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#0a1e16]/90 rounded-xl md:col-span-2" title="🎒 道具使用对象与环境许可智能摘要系统 (ItemUIUseSummary / item_ui_use_summary.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            道具菜单（<code>item_page.gd</code>）接入使用合同动态摘要组件（<code>item_ui_use_summary.gd</code>），只读解析道具目标对象与场景使用许可。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 智能目标与环境判定:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>重要道具保护:</strong> <code>category == important</code> 明确提示“重要道具 · 不能直接使用或丢弃”。</li>
                <li><strong>休息道具宿营许可:</strong> 帐篷与小屋道具依据 <code>camp_allowed</code> 区分“使用对象：当前全队”与“休息道具 · 无法在此使用”。</li>
                <li><strong>菜单可用性拦截:</strong> 仅在战斗中使用的道具显示“无法在菜单中使用”。</li>
                <li><strong>单体与全体目标回退:</strong> 全体道具显示“使用对象：当前全队”，单体道具高亮指向当前选定队员或首人。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 无损阅读合同:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>不预试算恢复量:</strong> 不虚构推算 HP/MP 恢复量或随机范围，避免因抗性浮动产生误导。</li>
                <li><strong>不消费道具:</strong> 仅生成阅读提示字符串，不扣减道具数量或触发任何行动状态机。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 大地图区域百科拓扑与双界调色板视图架构 -->
      <n-card hoverable class="border border-purple-900/60 bg-[#160d29]/90 rounded-xl md:col-span-2" title="🗺️ 大地图区域百科拓扑与双界调色板视图架构 (EncyclopediaRegionView / encyclopedia_region_view.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机大地图百科系统（<code>encyclopedia_region_view.gd</code> 与 <code>settings_encyclopedia.gd</code>）提供非侵入式区域风土多边形预览画布，实现地形拓扑与多入口漫游导航。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-purple-300 font-bold">⭐ 地形要素与双界渲染:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>精确海岸多边形:</strong> 严格读取世界地图 JSON 海岸水域多边形，不破坏底层共享数据。</li>
                <li><strong>山脉森林古道网格:</strong> 矢量化渲染连绵山岳、茂密丛林与主干大道矩形区域。</li>
                <li><strong>双界调色板切换:</strong> 根据 <code>is_dark</code> 切换光之界明亮风与暗之界虚无逆转调色方案。</li>
                <li><strong>多入口巡回 (Entrance Cycling):</strong> 支持前一个/后一个入口一键漫游居中对焦。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-fuchsia-300 font-bold">⭐ 零实体与手势防线:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>纯画布变换:</strong> 绝不生成探索场景、主相机节点、玩家实体或输入控制器，零性能开销。</li>
                <li><strong>手势严格作用域:</strong> 页面隐藏、失焦或配置刷新时瞬时释放拖拽状态，防卡死防串键。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 魔物已击败快照已知招式白名单解析系统 -->
      <n-card hoverable class="border border-rose-900/60 bg-[#1e0d16]/90 rounded-xl md:col-span-2" title="👾 魔物已击败快照已知招式白名单解析系统 (MonsterKnownMoves / monster_known_moves.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机图鉴百科新增已知基础招式解析服务（<code>monster_known_moves.gd</code> 与 <code>monster_known_moves_view.gd</code>），直接解析已击败快照中的无条件基础招式，规范招式类型与展示格式。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-rose-900/30 space-y-1">
              <div class="text-rose-300 font-bold">⭐ 招式分类与白名单过滤:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>四维基础类别分类:</strong> 涵盖 <code>physical</code> (物理招式)、<code>magic</code> (魔法招式)、<code>mp_drain</code> (MP吸收招式)、<code>status</code> (状态招式)。</li>
                <li><strong>严格参数键审查:</strong> 针对不同类型仅接受正式参数（如物理 multiplier/critical、魔法 power/magic_id、状态 duration），非白名单条件键一律拒收。</li>
                <li><strong>同名同型智能去重:</strong> 相同类型与招式名合并去重展示，提供清爽高对比度查阅面板。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-rose-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 权威安全防线:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>不推测下一招行为:</strong> 绝不执行内部怪物 AI 步进，不输出出招概率、伤害浮动或未触发状态。</li>
                <li><strong>零隐藏字段泄漏:</strong> 隐蔽资源路径、内部脚本键名与战斗系统私有状态严格屏蔽，只向玩家呈现正式名称与招式归类。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 道具菜单目标同伴快速切换架构 -->
      <n-card hoverable class="border border-teal-900/60 bg-[#091e1d]/90 rounded-xl md:col-span-2" title="🔄 道具菜单目标同伴快捷切换架构 (ItemUITargetSwitch / item_ui_target_switch.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机道具菜单（<code>item_page.gd</code>）在标题右侧接入目标快速轮换控制器（<code>item_ui_target_switch.gd</code>），实现“上一位 / 下一位”同伴快速循环，提升批量补给效率。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-teal-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 选人票据与修订版本防线:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>修订版本戳 (Revision Stamp):</strong> 记录 <code>_stamp</code> 并在名单/道具/选择变动时递增 <code>_revision</code>，使旧按钮回调永久失效，杜绝跨步错选。</li>
                <li><strong>单体与全体智能切换:</strong> 单体道具激活切换按钮，全体道具与不可用道具自动隐藏/禁用。</li>
                <li><strong>原生主题与尺寸对齐:</strong> 沿用 <code>PartyMenuChrome</code> 原生 16px 按钮几何规范，两端对称布局。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-teal-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 零持久化安全原则:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>仅写原菜单选择:</strong> 显式切换仅调用原菜单选人逻辑，不创建新选人场景，不补运行态。</li>
                <li><strong>退役后彻底销毁:</strong> 页面退场时解除绑定，字段不进入存档，无静态滞留。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 北窟三层地貌拓扑与安全出生点系统 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#0a1829]/90 rounded-xl md:col-span-2" title="🏔️ 北窟三层路线环境与安全出生点系统 (NorthCaveRouteTopology)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机北窟地下城全面实装路线环境拓扑组件（<code>north_cave_route_environment.gd</code>、<code>corridor</code> 与 <code>crystal</code>），统一底层碰撞与出生标定。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 三层地下拓扑连贯性:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>北窟一层风口 (north_cave):</strong> 静态层材质沿用，自动隐藏旧“未接”方向文字，保持视线清爽。</li>
                <li><strong>北窟二层回廊 (north_cave_corridor):</strong> 连通暗道与宝藏狭间，多点位坐标严格对齐。</li>
                <li><strong>北窟三层晶腔 (north_cave_crystal):</strong> 深层水晶祭坛核心，地表与碰撞物理层守恒。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-blue-300 font-bold">⭐ 安全落脚点审查 (Safe Foot):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>非法坐标校验:</strong> 跨图传送时严格验证 <code>safe_foot</code>，遇坏坐标自动回退本层基准出生点，杜绝穿墙落空。</li>
                <li><strong>非破坏性构建:</strong> 不移除 marker 节点或缩放角色碰撞体，保持原生移动阻挡一致。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 北窟双向门禁与原场景景物调查系统 -->
      <n-card hoverable class="border border-indigo-900/60 bg-[#0b1026]/90 rounded-xl md:col-span-2" title="🏛️ 北窟双向门禁与原场景景物调查系统 (NorthCaveRoute & NorthCaveSites)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机北窟核心路线（<code>north_cave_route.gd</code>）与景物调查系统（<code>north_cave_sites.gd</code>）构筑了受控地下网络，覆盖全套相邻门禁验证、主线节拍解锁与纯读景物交互。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-indigo-300 font-bold">⭐ 双向门禁与节拍解禁守卫:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>解禁节拍 GATE_BEAT (ch02_restore_trust):</strong> 严格要求完成龙骑士第 2 章任务【重拾信任】，未满足则阻断世界入口。</li>
                <li><strong>受控相邻跃迁 (Strict Adjacent Transition):</strong> 仅允许 1F↔2F、2F↔3F 双向相邻门禁通行，非法跨层或伪造目的地直接熔断。</li>
                <li><strong>大地图自动门几何避让:</strong> 世界返场点 (1200, 268) 严格调校，避让旧北脊关 (<code>loc_north_pass</code>) 32px 自动门重叠触发圆。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-indigo-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 原场景景物纯读交互 (NorthCaveSites):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>三处核心景物石刻:</strong> <code>ice_wind_crevice</code> (风口石刻)、<code>corridor_fragment_stone</code> (回廊铭文) 与 <code>polar_crystal_core</code> (晶腔核心)。</li>
                <li><strong>四重纯读安全核验:</strong> 交互时严格检查宿主节点 host、当前剧情图 story_map、活体队伍 active_party 与周目 cycle_index，不匹配直接拒绝。</li>
                <li><strong>零副作用零污染:</strong> 交互仅展示沉浸式风土文本，不写 SQL、不改角色属性、不创建多余持久化字段。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 大陆·北境通路查询模型与动态准入投影架构 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#071326]/90 rounded-xl md:col-span-2" title="🌐 大陆·北境通路查询模型与动态准入投影架构 (NorthernRouteQueryModel / northern_route_query_model.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机大地图引入 <code>NorthernRouteQueryModel</code>，负责统一查询并向玩家呈现北境已收录开放通路与大陆根入口（冰河洞窟、山脊坑道、北脊关与北窟）的实时门户连接与返回向导。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 白名单地图与等级准入:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>白名单区域 (IDS):</strong> 严格限定 <code>glacial_cave (1~3)</code>、<code>ridge_tunnel (1~2)</code>、<code>north_pass</code> 与 <code>north_cave (1~3)</code>，拒绝非白名单候选房间。</li>
                <li><strong>队伍等级准入过滤:</strong> 提取前五人等级 <code>party_projection()</code> 配合 <code>POLICY.evaluate(level_range)</code> 严格审查，未满足开放或等级条件的区域静默隐藏。</li>
                <li><strong>现场物理 Area 验证:</strong> 大陆入口必须具有可见、启用的碰撞体并匹配 <code>click_move_portal</code> 标记；东口严格匹配 <code>RidgeTunnelSites</code> 实例。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 弱引用票据与状态自毁 (Ticket Life-Cycle):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>快照票据捕获 (capture):</strong> 采用弱引用 (<code>WeakRef</code>) 绑定 Host 与 Player，记录 <code>owner</code>、<code>cycle</code> 与 <code>party</code>。</li>
                <li><strong>多重安全断路器:</strong> 遇切图、转场过渡 (<code>_is_transitioning</code>)、暂停、进入战斗、打开剧情对话时，即刻标记 <code>revoked=true</code> 阻断旧视图。</li>
                <li><strong>零超游零传送:</strong> 仅生成正式门户的有向指引文本，不提供跨图直传能力，杜绝穿透地形规则破坏探索体验。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 全域可选地图持久化扩充与北窟三层存档安全体系 -->
      <n-card hoverable class="border border-emerald-900/60 bg-[#071b16]/90 rounded-xl md:col-span-2" title="💾 全域可选地图持久化扩充与北窟三层存档安全体系 (GameStateSave & StoryMapScene)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机持久化引擎（<code>game_state_save.gd</code>）与剧情探索场景宿主（<code>story_map_scene.gd</code>）将受管辖的正式可选地宫扩展至 24 处全矩阵，北窟三层正式获得全套断点恢复与现场保存能力。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-emerald-300 font-bold">⭐ 24 处可选地宫现场存档准入 (can_save_progress):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>现场坐标恢复 (_uses_saved_cave_position):</strong> 涵盖北窟三层、冰河三层、山脊双孔、雷鸣三层等 24 处地图，读档精准复原合法在场脚点。</li>
                <li><strong>全生命周期安全锁:</strong> 严格检查 <code>optional_route_is_open</code>、未处于探索切图加载锁、未处于战斗切入状态且非过渡态。</li>
                <li><strong>附加读档格式审查 (_valid_optional_map_payload):</strong> 读档时不重新闯关解禁节拍，但严格校验有限脚点与步进模式，杜绝脏档回填。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-emerald-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 场景宿主弱引用生命周期观察器 (StoryMapScene):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>实体绑定 (_bind_north_cave_source):</strong> 角色实体建立后一次性绑定 <code>_north_cave_source_owner</code>、<code>cycle</code> 与 Player 弱引用。</li>
                <li><strong>多事件响应退役 (_observe_north_cave_source):</strong> 监听 <code>story_changed</code>、<code>inventory_changed</code> 与 <code>mode_changed</code>，遇换周目或换档即刻标记 <code>retired=true</code>。</li>
                <li><strong>零内存泄漏守卫:</strong> 场景退出树 (<code>tree_exiting</code>) 彻底切断连接，杜绝悬挂回调，保障单机长时间连续游玩的稳定性。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 悬赏奖励装备替换对象透视与结构化拒绝原因架构 -->
      <n-card hoverable class="border border-amber-900/60 bg-[#1f1709]/90 rounded-xl md:col-span-2" title="⚖️ 悬赏奖励装备替换对象透视与结构化拒绝原因架构 (BountyRewardEquipmentCompare & EquipmentComparison)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机悬赏奖励快速预览模块（<code>bounty_reward_equipment_compare.gd</code>）与通用装备对比器（<code>equipment_comparison.gd</code>）联动，支持被替换对象透视、同件/空槽识别及结构化不可用原因提示。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 替换对象识别 (replacement_text):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>单槽位精准映射:</strong> 读取当前同伴正式槽位装备 ID 与名称，生成「当前 [槽位]：[装备A] ➔ 假设替换为：[奖励B]」。</li>
                <li><strong>空槽与同件感知:</strong> 未装备时标明「空槽」；已装备同名装备时注明「当前已装备同件；本次假设不额外叠加」。</li>
                <li><strong>武器右手主槽位约定:</strong> 奖励单件武器固定假设替换右手主槽，副手逐手结算不强制叠加。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-rose-300 font-bold">⭐ 结构化拒绝原因 (REASON_TEXT):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>权威原因枚举映射:</strong> 当对比状态为 <code>unavailable</code> 时，读取 <code>COMPARE.REASON_TEXT[key]</code> 确切输出冲突（如双手武器持有时副手盾冲突、职业不可穿戴等）。</li>
                <li><strong>只读无副作用:</strong> 纯计算投影，描述标明「未领取、未穿戴」，不触发人物初始化、不改背囊、不执行装备穿脱。</li>
                <li><strong>快照票据防御:</strong> 弱引用当前队伍容器与周目，一旦发生数据变动即刻失效旧票据。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 北窟门户安全会话与转场事务回滚系统 -->
      <n-card hoverable class="border border-sky-900/60 bg-[#09182b]/90 rounded-xl md:col-span-2" title="🌀 北窟门户安全会话与转场事务回滚系统 (NorthCaveVisit / north_cave_visit.gd)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机大地图与北窟三层之间装配专属门户访问状态机（<code>north_cave_visit.gd</code>），实现强指纹物理门禁校验、单次消费令牌与切图失败安全回滚。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-sky-300 font-bold">⭐ 物理指纹校验与防重放令牌:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>碰撞体完整指纹:</strong> 门禁必须是宿主同名子节点，具备启用状态的 <code>CircleShape2D</code>（严格 32px 半径）并附带 <code>click_move_portal</code> 标记。</li>
                <li><strong>单次单序号令牌 (capture/consume):</strong> 递增序号 <code>_serial</code> 签发本地 ticket，消费时校验并即刻清空，彻底杜绝切图令牌重放漏洞。</li>
                <li><strong>对话/过渡态门禁:</strong> 处于剧情对话（<code>Dialogic</code>）或地图转场中时拒绝授标，阻断临时并发穿透。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-sky-900/30 space-y-1">
              <div class="text-teal-300 font-bold">⭐ 失败回滚事务 (begin_transfer/rollback):</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>四项快照镜像备份:</strong> 转场前备份 <code>current_story_map_id</code>、<code>cave_player_position</code>、<code>world_player_position</code> 与 <code>menu_return_scene_path</code>。</li>
                <li><strong>异常自动平滑恢复:</strong> 遇加载失败（<code>change_failed</code>）且未被外部篡改时，精确回滚四项状态并重置 <code>_is_transitioning = false</code>。</li>
                <li><strong>退出树安全退役:</strong> 宿主或 Player 节点触发 <code>tree_exiting</code> 时，即刻退役所有门户记录并销毁未完成凭证。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 魔物基础招式记载全息面板与模态焦点安全隔离 -->
      <n-card hoverable class="border border-purple-900/60 bg-[#160d2b]/90 rounded-xl md:col-span-2" title="📖 魔物基础招式记载全息面板与模态焦点安全隔离 (MonsterKnownMovesView & SettingsEncyclopedia)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机怪物百科（<code>settings_encyclopedia.gd</code>）在详情卡片下方集成「基础招式记载」按钮（<code>KnownMovesButton</code>），并挂载独立模态面板（<code>monster_known_moves_view.gd</code>）。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-purple-300 font-bold">⭐ 独占模态视窗与输入遮罩:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>底层控件遮蔽 (_covered.hide()):</strong> 模态打开时强制隐藏底层 <code>DetailCard</code>、<code>DetailNav</code> 与 <code>BottomBar</code>，彻底屏蔽旧按钮误触。</li>
                <li><strong>独立暗金视窗与滚动交互:</strong> 采用 <code>dark-gold-panel-frame</code> 全屏暗金边框，<code>MovesScroll</code> 支持滚轮与手柄上下键（±48px）顺滑滚动。</li>
                <li><strong>返回快捷键捕获 (_input):</strong> 支持 <code>ui_cancel</code> 快捷键或点击「返回当前详情」优雅退出，事件标记 handled。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-purple-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 弱引用票据与焦点恢复断路器:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>身份一致性校验 (_source_ticket):</strong> 绑定魔物 ID、<code>GameState.party_runtime</code>、<code>bestiary_records</code>、快照数据与周目编号。</li>
                <li><strong>焦点恢复与安全回退:</strong> 主动退出且票据未过期时安全归还焦点至原按钮；若遇数据过期或换档，平滑回退至列表视图，绝不误授焦点。</li>
                <li><strong>零伪造零预测:</strong> 仅列本档正式收录配置中的无条件基础招式，不承诺施放概率或下一招预测。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 王冠之托史诗任务链与会话票据安全核验架构 -->
      <n-card hoverable class="border border-amber-900/60 bg-[#1a1208]/90 rounded-xl md:col-span-2" title="👑 王冠之托史诗任务链与会话票据安全核验架构 (FF1CrownQuest & ExplorationObjectives)">
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            实机任务管线（<code>ff1_crown_quest.gd</code>）负责推进西方王城「王冠之托与神秘钥匙」史诗支线（<code>exploration_objectives.json:143–160</code>），贯穿已点名的关联地图，实现四阶实物交换闭环与异步对白生命周期安全守卫。
          </p>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-3">
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-amber-300 font-bold">⭐ 四阶实物链条与关联地图:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>四阶闭环交换:</strong> 111 王冠（沼泽洞窟拾回）➔ 112 水晶眼（归还玛托雅女巫）➔ 113 苏醒药（唤醒沉睡精灵王子）➔ 114 神秘钥匙（<code>ff1_mystic_key</code>）。</li>
                <li><strong>关联地图联动:</strong> 覆盖西方王城、沼泽洞窟地下一层、玛托雅洞窟、精灵城堡与全域封印宝库。</li>
                <li><strong>单次发放严格守卫:</strong> 严查背包容量，无容量保留待领，绝不重复发放钥匙或替换既有装备。</li>
              </ul>
            </div>
            <div class="p-3 bg-slate-900/80 rounded border border-amber-900/30 space-y-1">
              <div class="text-cyan-300 font-bold">⭐ 对白异步结束票据安全断路器:</div>
              <ul class="list-disc list-inside text-gray-400 space-y-1">
                <li><strong>会话身份冻结:</strong> 打开国王对话前冻结原 <code>party_owner</code>、<code>cycle</code>、<code>tree</code>、<code>current_scene</code>、Story 来源与 <code>_open_generation</code>。</li>
                <li><strong>对白代次锁严格审查:</strong> 对话自然结束时必须精确满足 <code>dialogue.get('_open_generation') == request.generation + 1</code> 且未处于 <code>is_active()</code>，阻断重复重入。</li>
                <li><strong>排队删除与换档拦截:</strong> 核验 <code>_exchange_host_live(host)</code>，宿主及祖先未处于 <code>is_queued_for_deletion</code>，彻底阻断向新周目/新队伍补接取。</li>
                <li><strong>取消操作纯读回退:</strong> Esc 或主动取消对话仅退出会话，不写接取旗标（<code>ff1_crown_accepted</code>），保持存档纯净。</li>
              </ul>
            </div>
          </div>
        </div>
      </n-card>
    </div>

    <!-- ⚙️ 全域底层引擎拓扑、零拷贝跨线程调度与内存防泄漏沙盒工坊 (v2.2.288) -->
    <div id="multithread-sandbox-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0a1220] via-[#0f172a] to-[#160e29] border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.2)] space-y-6">
      <!-- 头部横幅 -->
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-cyan-900/50 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/40">
              ZERO-COPY MULTITHREADING &amp; MEMORY GUARD
            </span>
            <span class="text-xs text-cyan-400 font-mono">v2.2.288 Engine Kernel</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide flex items-center gap-2">
            <span>⚙️</span> 全域底层引擎拓扑、零拷贝跨线程调度与内存防泄漏沙盒工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            面向 Godot 4.6 LTS 极限并发内核：主线程与渲染线程微秒无锁同步、环形缓冲区零拷贝环回、WeakRef 弱引用生命周期管理与死锁主动抢占防御。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <span class="px-3 py-1 rounded-lg bg-cyan-950/60 border border-cyan-700/60 text-xs font-mono text-cyan-300">
            WorkerThreadPool 任务窃取
          </span>
          <span class="px-3 py-1 rounded-lg bg-purple-950/60 border border-purple-700/60 text-xs font-mono text-purple-300">
            RingBuffer 零拷贝环回
          </span>
        </div>
      </div>

      <!-- 并发调度架构选择 -->
      <div class="p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-lg">🔀</span>
            <h3 class="text-sm font-bold text-white uppercase tracking-wider">{{ engineArchList.length }} 大引擎并发拓扑模式 (Engine Architectures)</h3>
          </div>
          <span class="text-xs text-gray-400">选择不同底层调度模型以校验跨线程吞吐量与内存边界</span>
        </div>
        <div role="group" aria-label="引擎并发拓扑模式选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <button
            v-for="arch in engineArchList"
            :key="arch.id"
            type="button"
            :aria-pressed="selectedEngineArchId === arch.id"
            class="w-full text-left p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden block"
            :class="selectedEngineArchId === arch.id ? `${arch.color} ring-2 ring-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)]` : 'border-slate-800 bg-slate-950/60 hover:border-slate-700'"
            @click="selectedEngineArchId = arch.id"
          >
            <div class="flex items-center justify-between mb-2">
              <span class="text-2xl" aria-hidden="true">{{ arch.icon }}</span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-gray-300">
                {{ arch.featureTag }}
              </span>
            </div>
            <div class="font-bold text-sm text-white mb-1">{{ arch.name }}</div>
            <p class="text-xs text-gray-400 leading-snug">{{ arch.desc }}</p>
          </button>
        </div>
      </div>

      <!-- 参数调节与遥测看板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧参数调节面板 -->
        <div class="lg:col-span-7 p-5 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-5">
          <div class="flex items-center justify-between border-b border-slate-800 pb-3">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎛️</span>
              <h3 class="text-sm font-bold text-white uppercase tracking-wider">跨线程与内存拓扑参数</h3>
            </div>
            <n-tag type="info" size="tiny" round>实机连续微调</n-tag>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>WorkerThreadPool 并发工作核心数 (Worker Threads)</span>
                <span class="font-mono font-bold text-cyan-400">{{ workerThreadsCount }} 核心</span>
              </div>
              <n-slider id="systems-worker-threads" name="systems-worker-threads" v-control-id v-control-label="'WorkerThreadPool 并发工作核心数'" v-model:value="workerThreadsCount" :min="2" :max="32" :step="2" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>2 核心 (轻量移动端)</span>
                <span>8 核心 (主流桌面端)</span>
                <span>32 核心 (工作站超线程)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>RingBuffer 共享内存区容量 (Shared Ring Buffer)</span>
                <span class="font-mono font-bold text-emerald-400">{{ ringBufferSizeMb }} MB</span>
              </div>
              <n-slider id="systems-ring-buffer-mb" name="systems-ring-buffer-mb" v-control-id v-control-label="'RingBuffer 共享内存区容量'" v-model:value="ringBufferSizeMb" :min="16" :max="512" :step="16" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>16 MB (紧凑缓存)</span>
                <span>128 MB (标准拓扑)</span>
                <span>512 MB (超大批处理)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>逻辑主帧预算微秒上限 (Frame Budget Target)</span>
                <span class="font-mono font-bold text-amber-400">{{ frameBudgetMicroseconds }} μs</span>
              </div>
              <n-slider id="systems-frame-budget-us" name="systems-frame-budget-us" v-control-id v-control-label="'逻辑主帧预算微秒上限'" v-model:value="frameBudgetMicroseconds" :min="4000" :max="16666" :step="333" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>4000 μs (240 FPS 极限竞技)</span>
                <span>8333 μs (120 FPS 高刷流畅)</span>
                <span>16666 μs (60 FPS 标准基准)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>WeakRef 孤儿与垃圾回收周期 (GC Sweep Interval)</span>
                <span class="font-mono font-bold text-purple-400">{{ gcCollectionIntervalSec }} 秒</span>
              </div>
              <n-slider id="systems-gc-sweep-sec" name="systems-gc-sweep-sec" v-control-id v-control-label="'WeakRef 孤儿与垃圾回收周期'" v-model:value="gcCollectionIntervalSec" :min="1" :max="30" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 mt-0.5">
                <span>1 秒 (激进即时清理)</span>
                <span>5 秒 (标准平衡周期)</span>
                <span>30 秒 (延时低峰回收)</span>
              </div>
            </div>
          </div>

          <!-- 3 个安全机制开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-3">
            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛡️</span> 死锁与竞态主动抢占侦测 (Deadlock Auto Detection)
                </div>
                <div class="text-[10px] text-gray-400">实时探测互斥锁有向环路依赖，监测到死锁隐患时自动按优先级强制解约避险</div>
              </div>
              <n-switch id="systems-deadlock-detection" name="systems-deadlock-detection" v-control-id aria-label="死锁与竞态主动抢占侦测" v-model:value="deadlockAutoDetection" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🧹</span> 内存泄漏哨兵探测器 (Memory Leak Sanitizer Guard)
                </div>
                <div class="text-[10px] text-gray-400">实时扫描未释放 RefCounted 与孤儿 Node 节点树，内存空间有效利用率 +3.5%</div>
              </div>
              <n-switch id="systems-memory-leak-sanitizer" name="systems-memory-leak-sanitizer" v-control-id aria-label="内存泄漏哨兵探测器" v-model:value="memoryLeakSanitizer" />
            </div>

            <div class="flex items-center justify-between p-3 rounded-xl bg-slate-950/70 border border-slate-800/80">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⚡</span> 物理与渲染高优先抢占队列 (Priority Preemption Queue)
                </div>
                <div class="text-[10px] text-gray-400">保证战斗 ATB 行动条与图形渲染时序零锁步，吞吐量提升 +25%，帧时抖动降低</div>
              </div>
              <n-switch id="systems-priority-preemption" name="systems-priority-preemption" v-control-id aria-label="物理与渲染高优先抢占队列" v-model:value="priorityPreemptionQueue" />
            </div>
          </div>
        </div>

        <!-- 右侧实时遥测看板 -->
        <div class="lg:col-span-5 flex flex-col justify-between space-y-4">
          <div class="p-5 rounded-2xl bg-gradient-to-br from-slate-900/90 to-cyan-950/40 border border-cyan-500/30 space-y-4">
            <div class="flex items-center justify-between border-b border-cyan-500/20 pb-2">
              <h3 class="text-xs font-bold text-cyan-300 uppercase tracking-widest flex items-center gap-1.5">
                <span>📊</span> 引擎并发精算遥测 (Kernel Telemetry)
              </h3>
              <span class="text-[10px] font-mono text-emerald-400">● 内核线程池就绪</span>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-cyan-500/20">
                <div class="text-[10px] text-gray-400">全域任务并发吞吐量</div>
                <div class="text-lg sm:text-xl font-black text-cyan-400 font-mono mt-1">
                  {{ calculatedThroughputOps }}
                </div>
                <div class="text-[9px] text-cyan-500/80 mt-0.5">多核心负载分发吞吐</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-amber-500/20">
                <div class="text-[10px] text-gray-400">主帧时间抖动均方根</div>
                <div class="text-lg sm:text-xl font-black text-amber-400 font-mono mt-1">
                  {{ calculatedFrameJitterMs }}
                </div>
                <div class="text-[9px] text-amber-500/80 mt-0.5">微秒帧时稳定性指数</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-emerald-500/20">
                <div class="text-[10px] text-gray-400">内存空间有效利用率</div>
                <div class="text-lg sm:text-xl font-black text-emerald-400 font-mono mt-1">
                  {{ calculatedMemoryEfficiency }}
                </div>
                <div class="text-[9px] text-emerald-500/80 mt-0.5">零拷贝内存压缩效率</div>
              </div>

              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-purple-500/20">
                <div class="text-[10px] text-gray-400">并发调度健康度评级</div>
                <div class="text-base sm:text-lg font-black text-purple-400 font-mono mt-1">
                  {{ calculatedConcurrencyHealth }}
                </div>
                <div class="text-[9px] text-purple-500/80 mt-0.5">无锁线程安全性评估</div>
              </div>
            </div>

            <!-- 当前并发架构特质摘要 -->
            <div class="p-3 rounded-xl bg-slate-950/90 border border-slate-800 text-xs space-y-1">
              <div class="flex items-center justify-between text-gray-400">
                <span>运行架构:</span>
                <span class="font-bold text-white">{{ currentEngineArchObj?.name }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>机制特性:</span>
                <span class="font-mono text-cyan-400">{{ currentEngineArchObj?.featureTag }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>死锁防御:</span>
                <span class="font-mono" :class="deadlockAutoDetection ? 'text-emerald-400' : 'text-amber-400'">
                  {{ deadlockAutoDetection ? '主动抢占防御 (有向环图监控)' : '被动阻塞' }}
                </span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>内存哨兵:</span>
                <span class="font-mono" :class="memoryLeakSanitizer ? 'text-cyan-400' : 'text-gray-500'">
                  {{ memoryLeakSanitizer ? '已布防 (孤儿Node自动截断)' : '常规引用计数' }}
                </span>
              </div>
            </div>
          </div>

          <!-- 快捷操作按钮 -->
          <div class="flex gap-2">
            <button
              type="button"
              class="flex-1 py-2.5 rounded-xl bg-gradient-to-r from-cyan-600 to-purple-600 hover:from-cyan-500 hover:to-purple-500 text-white font-bold text-xs shadow-lg shadow-cyan-600/30 transition-all cursor-pointer flex items-center justify-center gap-1.5"
              @click="runEngineConcurrencySimulation"
              :disabled="isEngineSimulating"
            >
              <span>{{ isEngineSimulating ? '⏳' : '🚀' }}</span>
              {{ isEngineSimulating ? '跨线程调度推演中...' : '启动五阶段跨线程零拷贝推演' }}
            </button>
            <button
              type="button"
              class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-gray-200 border border-slate-700 transition-all cursor-pointer flex items-center gap-1"
              @click="exportEngineArchitectureCertificate"
            >
              <span>📄</span> 导出报告
            </button>
          </div>
        </div>
      </div>

      <!-- 五阶段并发推演终端 -->
      <div class="p-5 rounded-2xl bg-slate-950 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-lg">💻</span>
            <h3 class="text-sm font-bold text-white font-mono uppercase">引擎并发调度控制台 (Concurrency Kernel Terminal)</h3>
          </div>
          <div class="flex items-center gap-2">
            <span v-if="isEngineSimulating" class="text-xs text-cyan-400 font-mono">
              STAGE {{ engineSimStage }}/5 推演中
            </span>
            <span v-else-if="engineSimFinished" class="text-xs text-emerald-400 font-mono">
              ✓ 引擎拓扑核验就绪
            </span>
            <button
              type="button"
              class="engine-terminal-clear text-xs text-gray-400 hover:text-white px-2 py-0.5 rounded bg-slate-900 border border-slate-800 cursor-pointer"
              @click="engineTerminalLogs = []"
            >
              清屏
            </button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="引擎并发调度控制台日志" class="systems-terminal h-44 p-3 rounded-xl bg-black/90 border border-slate-900 font-mono text-xs overflow-y-auto space-y-1 text-gray-300">
          <div v-if="engineTerminalLogs.length === 0" class="text-gray-600 italic">
            [终端待命中] 点击“启动五阶段跨线程零拷贝推演”以解算 WorkerThreadPool 任务池、RingBuffer 零拷贝与内存安全边界...
          </div>
          <div v-for="(log, idx) in engineTerminalLogs" :key="idx" class="leading-relaxed">
            <span class="text-gray-500">[{{ log.time }}]</span>
            <span :class="log.color"> {{ log.message }}</span>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 底层脚本展台 -->
      <div class="p-5 rounded-2xl bg-[#121626]/90 border border-slate-800 space-y-4">
        <div class="systems-engine-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
          <div class="flex items-center gap-2">
            <span class="text-xl">📜</span>
            <div>
              <h3 class="text-sm font-bold text-white font-mono">Godot 4.6 LTS 零拷贝跨线程与内存沙盒引擎源码</h3>
              <p class="text-xs text-gray-400">面向高吞吐低时延微秒调度内核的 RefCounted 独立类套件</p>
            </div>
          </div>
          <div tabindex="0" role="group" aria-label="零拷贝跨线程引擎源码切换" class="src-tabs-strip src-btn-tabs flex items-center gap-2">
            <n-button
              size="tiny"
              :type="activeEngineCodeTab === 'ring_buffer' ? 'primary' : 'default'"
              :aria-pressed="activeEngineCodeTab === 'ring_buffer'"
              secondary
              @click="activeEngineCodeTab = 'ring_buffer'"
            >
              zero_copy_ring_buffer_pipe.gd
            </n-button>
            <n-button
              size="tiny"
              :type="activeEngineCodeTab === 'worker_pool' ? 'primary' : 'default'"
              :aria-pressed="activeEngineCodeTab === 'worker_pool'"
              secondary
              @click="activeEngineCodeTab = 'worker_pool'"
            >
              engine_concurrency_worker_pool.gd
            </n-button>
            <n-button
              size="tiny"
              :type="activeEngineCodeTab === 'sanitizer' ? 'primary' : 'default'"
              :aria-pressed="activeEngineCodeTab === 'sanitizer'"
              secondary
              @click="activeEngineCodeTab = 'sanitizer'"
            >
              memory_leak_sanitizer_guard.gd
            </n-button>
          </div>
          <p class="src-tabs-hint">← 左右滑动查看更多 →</p>
        </div>

        <pre tabindex="0" role="region" aria-label="Godot 4.6 LTS 零拷贝跨线程与内存沙盒引擎源码" class="systems-code-pre p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed max-h-96">{{ currentEngineCodeSnippet }}</pre>
      </div>
    </div>

    <!-- ⚙️ 工坊 3: 全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊 (ECS Entity Architecture & Zero-Copy Bus Studio v2.2.309) -->
    <div
      id="ecs-bus-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1628]/95 via-[#0e172a]/90 to-[#18112e]/95 border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-cyan-600/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute -left-20 -bottom-20 w-72 h-72 bg-purple-600/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与操作区 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-900/60 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-black font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
              ECS KERNEL &amp; ZERO-COPY BUS v2.2.309
            </span>
            <span class="text-xs text-cyan-300/80 font-mono">底层ECS实体架构与零拷贝微秒总线</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 tracking-wide">
            <span>⚙️</span> 全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于 Godot 4.6 LTS 实时仿真：驱动稀疏集内存紧凑 ECS 实体内核、跨进程共享内存环形总线、无锁任务窃取并发调度管线与弱引用内存防泄漏沙盒。
          </p>
        </div>

        <div class="flex items-center gap-2 flex-wrap self-start md:self-auto">
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="resetEcsBusParameters"
          >
            重置参数
          </n-button>
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingEcsBus"
            @click="runEcsBusSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动架构推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportEcsBusCertificate"
          >
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 底层系统架构原型 -->
      <div role="group" aria-label="ECS 实体架构原型选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 relative z-10">
        <button
          v-for="archetype in ecsArchetypes"
          :key="archetype.id"
          type="button"
          :aria-pressed="selectedEcsArchetypeId === archetype.id"
          class="w-full p-4 rounded-xl cursor-pointer transition-all duration-300 border text-left block"
          :class="selectedEcsArchetypeId === archetype.id
            ? 'bg-cyan-950/50 border-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-cyan-600/50'"
          @click="selectedEcsArchetypeId = archetype.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl" aria-hidden="true">{{ archetype.icon }}</span>
            <n-tag size="tiny" :type="archetype.tagType" round>{{ archetype.tag }}</n-tag>
          </div>
          <div class="font-bold text-sm text-gray-100">{{ archetype.name }}</div>
          <div class="text-[11px] text-cyan-300/80 font-mono mt-0.5">{{ archetype.arch }}</div>
          <p class="audit-full-text text-xs text-gray-400 mt-2 leading-relaxed">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>吞吐: {{ (archetype.throughput / 10000).toFixed(0) }}万/s</span>
            <span class="text-emerald-400">时延: {{ archetype.latencyUs }}μs</span>
          </div>
        </button>
      </div>

      <!-- 核心调控滑块与高能开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 relative z-10">
        <!-- 左侧参数微调面板 -->
        <div class="lg:col-span-7 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
              <span>⚙️</span> ECS 实体容量与微秒总线参数微调
            </span>
            <span class="text-[11px] font-mono text-cyan-400">Continuous Kernel Parameters</span>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">实体并发处理容量 (ECS Entity Batch Capacity):</span>
                <span class="font-mono text-cyan-400 font-bold">{{ (ecsEntityBatchCapacity / 10000).toFixed(0) }} 万实体</span>
              </div>
              <n-slider id="systems-ecs-entity-capacity" name="systems-ecs-entity-capacity" v-control-id v-control-label="'实体并发处理容量'" v-model:value="ecsEntityBatchCapacity" :min="10000" :max="200000" :step="10000" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>轻量沙盒 (1万)</span>
                <span>标准大世界 (8万)</span>
                <span>百万级同屏 (20万)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">环形缓冲总线带宽 (Ring Buffer Bandwidth):</span>
                <span class="font-mono text-amber-400 font-bold">{{ ringBufferBandwidthGbps }} Gbps</span>
              </div>
              <n-slider id="systems-ring-bandwidth" name="systems-ring-bandwidth" v-control-id v-control-label="'环形缓冲总线带宽'" v-model:value="ringBufferBandwidthGbps" :min="10" :max="200" :step="10" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>标准传输 (10Gbps)</span>
                <span>超高速总线 (80Gbps)</span>
                <span>太古光纤极限 (200Gbps)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">帧预算时钟抖动容限 (Frame Budget Jitter Tolerance):</span>
                <span class="font-mono text-emerald-400 font-bold">{{ frameBudgetToleranceUs }} μs</span>
              </div>
              <n-slider id="systems-frame-tolerance-us" name="systems-frame-tolerance-us" v-control-id v-control-label="'帧预算时钟抖动容限'" v-model:value="frameBudgetToleranceUs" :min="100" :max="2000" :step="100" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>微秒精控 (100μs)</span>
                <span>流畅平稳 (400μs)</span>
                <span>宽松兜底 (2000μs)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">弱引用生命周期回收频次 (GC Collection Frequency):</span>
                <span class="font-mono text-purple-400 font-bold">{{ gcCollectionFrequencyHz }} Hz</span>
              </div>
              <n-slider id="systems-gc-frequency-hz" name="systems-gc-frequency-hz" v-control-id v-control-label="'弱引用生命周期回收频次'" v-model:value="gcCollectionFrequencyHz" :min="10" :max="120" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>低频防卡顿 (10Hz)</span>
                <span>对齐物理帧 (60Hz)</span>
                <span>极致零堆积 (120Hz)</span>
              </div>
            </div>
          </div>

          <!-- 三大高能保障开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">跨进程环形缓冲区零内存拷贝锁 (Zero-Copy Ring Buffer Lock)</div>
                <div class="text-[11px] text-gray-400">消除系统 memcpy 额外开销，直接通过物理页指针在核心间零延迟共享</div>
              </div>
              <n-switch id="systems-zero-copy-lock" name="systems-zero-copy-lock" v-control-id aria-label="跨进程环形缓冲区零内存拷贝锁" v-model:value="zeroCopyRingBufferLock" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">核心物理线程无锁工作窃取仲裁 (Lockfree Work Stealing)</div>
                <div class="text-[11px] text-gray-400">杜绝主线程等待互斥锁卡顿现象，让 8~16 个 CPU 物理核心始终满载运转</div>
              </div>
              <n-switch id="systems-lockfree-stealing" name="systems-lockfree-stealing" v-control-id aria-label="核心物理线程无锁工作窃取仲裁" v-model:value="lockfreeJobStealingArbitration" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">孤儿节点与循环引用内存防泄漏沙盒 (Memory Leak Sanitizer)</div>
                <div class="text-[11px] text-gray-400">自动侦测与切断 Node 树孤儿节点循环依赖，内存占用始终平稳零溢出</div>
              </div>
              <n-switch id="systems-leak-sandbox" name="systems-leak-sandbox" v-control-id aria-label="孤儿节点与循环引用内存防泄漏沙盒" v-model:value="memoryLeakSanitizerSandbox" size="small" />
            </div>
          </div>
        </div>

        <!-- 右侧指标计算与沙盘推演 -->
        <div class="lg:col-span-5 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>📊</span> 实时解算架构性能与时延指标
              </span>
              <n-tag size="tiny" type="info" round>Kernel Resolved</n-tag>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-cyan-950/30 border border-cyan-700/40">
                <div class="text-[11px] text-gray-400">系统实时吞吐速率</div>
                <div class="text-lg font-black text-cyan-300 font-mono mt-0.5">{{ (calculatedTotalThroughput / 10000).toFixed(0) }}万 ops/s</div>
                <div class="text-[10px] text-cyan-400/80 mt-0.5">零拷贝总线并发峰值</div>
              </div>

              <div class="p-3 rounded-lg bg-emerald-950/30 border border-emerald-700/40">
                <div class="text-[11px] text-gray-400">帧时钟调度抖动</div>
                <div class="text-lg font-black text-emerald-300 font-mono mt-0.5">{{ calculatedSchedulerJitterUs }} μs</div>
                <div class="text-[10px] text-emerald-400/80 mt-0.5">纳秒级无锁抢占</div>
              </div>

              <div class="p-3 rounded-lg bg-amber-950/30 border border-amber-700/40">
                <div class="text-[11px] text-gray-400">内存无碎片指数</div>
                <div class="text-lg font-black text-amber-300 font-mono mt-0.5">{{ calculatedMemorySafetyIndex }}%</div>
                <div class="text-[10px] text-amber-400/80 mt-0.5">紧凑稀疏集安全率</div>
              </div>

              <div class="p-3 rounded-lg bg-purple-950/30 border border-purple-700/40">
                <div class="text-[11px] text-gray-400">引擎架构认证评阶</div>
                <div class="text-sm font-black text-purple-300 font-mono mt-1">{{ calculatedEngineArchTier }}</div>
                <div class="text-[10px] text-purple-400/80 mt-0.5">Godot 官方认证基准</div>
              </div>
            </div>
          </div>

          <!-- 推演终端 -->
          <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">五阶段底层架构推演进度:</span>
              <span class="font-mono text-cyan-400 font-bold">{{ ecsSimStep }}/5 阶段</span>
            </div>
            <n-progress
              type="line"
              :percentage="(ecsSimStep / 5) * 100"
              :status="ecsSimStep === 5 ? 'success' : 'info'"
              :show-indicator="false"
              processing
            />
            <div class="text-[11px] text-gray-300 font-mono bg-slate-900/90 p-2 rounded border border-slate-800/80 min-h-[48px] flex items-center">
              <span>{{ ecsSimCurrentLog }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 实机驱动源码展台 -->
      <div class="bg-slate-900/80 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-3 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div class="flex items-center gap-2">
            <span class="text-sm font-bold text-gray-200">Godot 4.6 LTS 实机引擎源码架构展台</span>
            <n-tag size="tiny" type="warning" round>RefCounted 零开销架构</n-tag>
          </div>
          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div tabindex="0" role="group" aria-label="ECS 实体与零拷贝总线源码切换" class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800">
              <button
                type="button"
                :aria-pressed="activeEcsCodeTab === 'kernel'"
                class="systems-code-tab px-2.5 py-1 text-xs rounded transition-all cursor-pointer"
                :class="activeEcsCodeTab === 'kernel' ? 'systems-code-tab--active bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEcsCodeTab = 'kernel'"
              >
                ecs_sparse_set.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeEcsCodeTab === 'bus'"
                class="systems-code-tab px-2.5 py-1 text-xs rounded transition-all cursor-pointer"
                :class="activeEcsCodeTab === 'bus' ? 'systems-code-tab--active bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEcsCodeTab = 'bus'"
              >
                zero_copy_bus.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeEcsCodeTab === 'scheduler'"
                class="systems-code-tab px-2.5 py-1 text-xs rounded transition-all cursor-pointer"
                :class="activeEcsCodeTab === 'scheduler' ? 'systems-code-tab--active bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEcsCodeTab = 'scheduler'"
              >
                lockfree_scheduler.gd
              </button>
            </div>
            <n-button size="small" type="primary" secondary round @click="copyEcsBusCode">
              复制源码
            </n-button>
            <p class="src-tabs-hint">← 左右滑动查看更多 →</p>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="ECS 实体组件与零拷贝总线 Godot 源码" class="systems-code-box p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentEcsBusCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- v2.2.339: 全域底层核心系统架构、微秒级主循环调度与内存稳态工坊 -->
    <div
      id="microsecond-main-loop-memory-studio"
      class="microsecond-loop-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-cyan-950/20 to-slate-900/95 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.15)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">
              MICROSECOND MAIN LOOP &amp; MEMORY STEADY STATE v2.2.339
            </span>
            <span class="text-xs text-cyan-400 font-mono">Fiber Coroutine &amp; Slab Zero-Fragmentation Pipeline</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>⚡</span> 全域底层核心系统架构、微秒级主循环调度与内存稳态工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供微秒级光纤纤程调度、SLAB 页式内存对齐池、战斗每 Tick 零堆内存动态分配与段错误硬件信号静默热隔离推演沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="info"
            size="small"
            round
            secondary
            :loading="isSimulatingMicroLoop"
            @click="runMicroLoopSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动主循环推演沙盘
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportMicroLoopCertificate"
          >
            <template #icon><span>📜</span></template>
            导出架构方案证书
          </n-button>
        </div>
      </div>

      <!-- 系统架构原型 -->
      <div role="group" aria-label="底层主循环架构原型选择" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <button
          v-for="arch in systemArchitectureArchetypes"
          :key="arch.id"
          type="button"
          :aria-pressed="selectedArchArchetypeId === arch.id"
          class="w-full text-left p-4 rounded-xl border transition-all cursor-pointer relative block"
          :class="selectedArchArchetypeId === arch.id ? 'bg-cyan-950/40 border-cyan-400 shadow-[0_0_20px_rgba(6,182,212,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-cyan-500/40'"
          @click="selectArchArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl" aria-hidden="true">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-cyan-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">吞吐量基底</span>
            <span class="text-cyan-400 font-bold">{{ arch.baseThroughputKops }} K ops/s</span>
          </div>
        </button>
      </div>

      <!-- 参数调节与开关控制网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 主循环时序与内存池参数微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">主循环单帧硬预算微秒 (µs)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ mainLoopFrameBudgetBudgetMicros }} µs</span>
            </div>
            <n-slider id="systems-mainloop-frame-budget" name="systems-mainloop-frame-budget" v-control-id v-control-label="'主循环单帧硬预算微秒'" v-model:value="mainLoopFrameBudgetBudgetMicros" :min="5000" :max="16666" :step="200" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">SLAB 专属预分配内存池 (MB)</span>
              <span class="text-amber-400 font-mono font-bold">{{ slabMemoryPoolCapacityMb }} MB</span>
            </div>
            <n-slider id="systems-slab-pool-mb" name="systems-slab-pool-mb" v-control-id v-control-label="'SLAB 专属预分配内存池'" v-model:value="slabMemoryPoolCapacityMb" :min="128" :max="1024" :step="32" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">微秒纤程时间片轮转粒度 (µs)</span>
              <span class="text-emerald-400 font-mono font-bold">{{ fiberCoroutineQuantumMicros }} µs</span>
            </div>
            <n-slider id="systems-fiber-quantum-us" name="systems-fiber-quantum-us" v-control-id v-control-label="'微秒纤程时间片轮转粒度'" v-model:value="fiberCoroutineQuantumMicros" :min="10" :max="200" :step="5" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-purple-400">GC 垃圾回收硬上限微秒 (µs)</span>
              <span class="text-purple-400 font-mono font-bold">{{ garbageCollectionLatencyCeilingMicros }} µs</span>
            </div>
            <n-slider id="systems-gc-ceiling-us" name="systems-gc-ceiling-us" v-control-id v-control-label="'GC 垃圾回收硬上限微秒'" v-model:value="garbageCollectionLatencyCeilingMicros" :min="100" :max="2000" :step="50" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>🛡️</span> 架构特权与免退服稳态机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">战斗主循环每 Tick 零堆动态分配</div>
                <div class="text-gray-400 text-[11px]">全量对象预先驻留环形缓冲区，拒绝 GC 抖动</div>
              </div>
              <n-switch id="systems-zero-gc-tick" name="systems-zero-gc-tick" v-control-id aria-label="战斗主循环每 Tick 零堆动态分配" v-model:value="zeroGcPerTickAllocationPolicy" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">全域物理与技能判定强确定性</div>
                <div class="text-gray-400 text-[11px]">跨平台定点数运算，保障回放微秒级逐帧一致</div>
              </div>
              <n-switch id="systems-deterministic-lockstep" name="systems-deterministic-lockstep" v-control-id aria-label="全域物理与技能判定强确定性" v-model:value="deterministicLockstepExecution" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">内存段错误硬件信号热捕捉免崩溃</div>
                <div class="text-gray-400 text-[11px]">拦截 SIGSEGV 并无缝切换至冗余备用副本</div>
              </div>
              <n-switch id="systems-pagefault-guard" name="systems-pagefault-guard" v-control-id aria-label="内存段错误硬件信号热捕捉免崩溃" v-model:value="silentPageFaultCrashProofGuard" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">主循环抖动</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ calculatedLoopMetrics.averageMainLoopJitterUs }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">内存碎片率</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ calculatedLoopMetrics.memoryFragmentationRate }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">无泄漏稳态运行</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ calculatedLoopMetrics.continuousUptimeHours }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-cyan-500/20 text-center">
              <div class="text-[11px] text-gray-400">架构师考评评级</div>
              <div class="text-lg font-mono font-black text-purple-400">{{ calculatedLoopMetrics.systemArchitectCertRank }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingMicroLoop" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-cyan-500/30">
        <div class="flex flex-wrap justify-between gap-2 text-xs font-mono">
          <span class="min-w-0 text-cyan-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ microLoopStages[currentLoopSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentLoopSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentLoopSimStage + 1) * 20" :show-indicator="false" status="info" aria-label="主循环推演进度" />
        <button type="button" class="audit-reset-btn" @click="stopMicroLoopSimulation">停止并重置推演</button>
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="drop-src-title flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS CORE ARCHITECTURE ENGINE</span>
            <n-tag size="small" type="info" round>res://scripts/core/systems/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <n-radio-group tabindex="0" role="radiogroup" class="src-tabs-strip" id="systems-microloop-script-tab" name="systems-microloop-script-tab" v-control-id aria-label="主循环与内存沙盒源码切换" v-model:value="activeMicroLoopScriptTab" size="small">
              <n-radio-button value="fiber_scheduler">纤程调度器</n-radio-button>
              <n-radio-button value="slab_allocator">SLAB 内存池</n-radio-button>
              <n-radio-button value="crash_guard">段错误隔离器</n-radio-button>
            </n-radio-group>
            <n-button type="info" size="tiny" secondary round @click="copyMicroLoopScript">
              复制当前脚本
            </n-button>
            <p class="src-tabs-hint">← 左右滑动查看更多 →</p>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="微秒级主循环与内存沙盒 Godot 源码" class="systems-code-box p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentMicroLoopScriptCode }}</code></pre>
        </div>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { nextTick } from 'vue'
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'
import '@/vble/styles/core-interactions.css'
import { useMessage } from 'naive-ui'
import { getGodotNoticesByListPath } from '../config/godotNoticesConfig'
import { mainStoryBeatsList } from '../config/mainStoryBeatsConfig'
import { jobsList } from '../config/jobsConfig'
import { equipmentPresetSlots } from '../config/equipmentPresetSlotsConfig'

const statusElementKeys = ['fire', 'ice', 'thunder', 'water', 'earth', 'wind', 'holy', 'dark'] as const



const systemsGodotNotices = getGodotNoticesByListPath('/vble/systems')

const message = useMessage()
let systemsDisposed = false
const systemsScrollBehavior = (): ScrollBehavior =>
  window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'

const writeSystemsClipboard = async (text: string, success: string) => {
  let ok = false
  try {
    if (navigator.clipboard) {
      await navigator.clipboard.writeText(text)
      ok = true
    }
  } catch {
    // Continue with the legacy copy fallback.
  }
  if (systemsDisposed) return
  if (!ok) {
    const previousFocus = document.activeElement as HTMLElement | null
    const ta = document.createElement('textarea')
    try {
      ta.value = text
      ta.setAttribute('readonly', '')
      ta.setAttribute('aria-hidden', 'true')
      ta.tabIndex = -1
      ta.style.position = 'fixed'
      ta.style.opacity = '0'
      document.body.appendChild(ta)
      ta.select()
      ok = document.execCommand('copy')
    } catch {
      ok = false
    } finally {
      ta.remove()
      if (previousFocus?.isConnected) previousFocus.focus({ preventScroll: true })
    }
  }
  if (systemsDisposed) return
  if (ok) message.success(success)
  else message.error('复制失败，请手动选取复制')
}

// ================= 冒险情报手册会话模拟器 (Adventure Intel Session & Reading Model) =================
const intelQueryInputRef = ref<{ focus?: () => void } | null>(null)
const resetIntelFilters = () => {
  activeQuery.value = ''
  selectedLocation.value = 'all'
  selectedSection.value = 'all'
  void nextTick(() => {
    if (!systemsDisposed) intelQueryInputRef.value?.focus?.()
  })
}
const onIntelSearchKeydown = (event: KeyboardEvent) => {
  if (event.key === 'Escape' && !event.isComposing && activeQuery.value) {
    event.preventDefault()
    event.stopPropagation()
    activeQuery.value = ''
  }
}
const intelFlags = reactive({
  tavern_ale_read: true,
  tavern_stout_read: false
})

const activeOwner = ref('party_slot_1_hero')
const activeCycle = ref(1)
const activeQuery = ref('')
const selectedLocation = ref('all')
const selectedSection = ref('all')
const selectedEntryId = ref('tavern_ale_read')
const sessionLog = ref<string[]>([
  '初始载入：活跃队伍 [party_slot_1_hero]，周目 [Cycle 1]，已记忆麦酒情报阅读位置。'
])

const allIntelDatabase = [
  {
    id: 'tavern_ale_read',
    title: '始源神殿石径路线',
    location: '晨辉酒馆 · 晨辉郊外',
    cost: '10 G (麦酒 Ale)',
    detail: '穿过晨辉森林东北侧小径，即可抵达被结界封印的始源神殿。石径两侧生长着微光荧草，夜晚可作为辨路标识。注意：沿途暗伏低级哥布林斥候。'
  },
  {
    id: 'tavern_stout_read',
    title: '绿色粘液怪元素倍率与生理弱点',
    location: '晨辉酒馆 · 沼泽洞窟',
    cost: '25 G (黑啤 Stout)',
    sections: [
      { id: 'all', title: '全部全貌' },
      { id: 'weakness', title: '🔥 元素弱点克制' },
      { id: 'phys_res', title: '🛡️ 物理减伤机制' },
      { id: 'ai_pattern', title: '⚡ 行动与附着模式' }
    ],
    details: {
      all: '绿色粘液怪（Green Slime）常年滋生于潮湿阴暗的沼泽洞窟。拥有极高物理抗性与极度怕火特性，遭遇时切忌盲目物理平砍。',
      weakness: '【属性弱点】：火属性伤害享受 2.0x 暴击伤害倍率；雷属性造成 1.0x 基础伤害；水/冰属性造成 0.5x 减免伤害。',
      phys_res: '【物理减伤】：常驻 0.2x 极高物理减伤（仅承受 20% 物理攻击伤害），普通刀剑砍击极难破防，需破甲特技或火系魔导术。',
      ai_pattern: '【行动模式】：ATB 充满时倾向于释放「毒液喷溅」（40% 几率附加中毒状态）与「粘性纠缠」（降低我方角色 20% 行动速度持续 3 回合）。'
    }
  }
]

const availableLocations = computed(() => {
  const locs = new Set<string>()
  allIntelDatabase.forEach(item => {
    if (intelFlags[item.id as keyof typeof intelFlags]) {
      locs.add(item.location)
    }
  })
  return ['all', ...Array.from(locs)]
})

const filteredIntelList = computed(() => {
  return allIntelDatabase.filter(item => {
    // 1. 严格购旗验证 (_purchased)
    if (!intelFlags[item.id as keyof typeof intelFlags]) return false
    // 2. 地点过滤
    if (selectedLocation.value !== 'all' && item.location !== selectedLocation.value) return false
    // 3. 搜索匹配
    if (activeQuery.value.trim()) {
      const q = activeQuery.value.trim().toLowerCase()
      const matchTitle = item.title.toLowerCase().includes(q)
      const matchLoc = item.location.toLowerCase().includes(q)
      if (!matchTitle && !matchLoc) return false
    }
    return true
  })
})

const activeIntelEntry = computed(() => {
  return filteredIntelList.value.find(i => i.id === selectedEntryId.value) || filteredIntelList.value[0] || null
})

const sectionOptions = computed(() => {
  if (!activeIntelEntry.value || activeIntelEntry.value.id !== 'tavern_stout_read') {
    return [{ id: 'all', title: '全部' }]
  }
  return (activeIntelEntry.value as any).sections || [{ id: 'all', title: '全部' }]
})

const displayContent = computed(() => {
  if (!activeIntelEntry.value) return '未找到匹配的已购情报或当前分类下无条目。'
  if (activeIntelEntry.value.id === 'tavern_stout_read') {
    const sec = selectedSection.value
    const details = (activeIntelEntry.value as any).details as Record<string, string>
    return details[sec] || details['all']
  }
  return activeIntelEntry.value.detail
})

watch(availableLocations, locations => {
  if (!locations.includes(selectedLocation.value)) selectedLocation.value = 'all'
})
watch(sectionOptions, options => {
  if (!options.some((option: any) => option.id === selectedSection.value)) selectedSection.value = 'all'
})

const triggerInvalidation = (reason: string) => {
  sessionLog.value.unshift(`🚨 触发会话失效 [${reason}]：调用 forget() 清空阅读位置记忆、详情滚动槽与章节上下文。`)
  selectedSection.value = 'all'
  if (sessionLog.value.length > 5) sessionLog.value.pop()
}

const simulateSwitchSave = () => {
  activeOwner.value = activeOwner.value === 'party_slot_1_hero' ? 'party_slot_2_alt' : 'party_slot_1_hero'
  triggerInvalidation('切换存档队伍所有者 (Owner Invalidation)')
}

const simulateSwitchCycle = () => {
  activeCycle.value = activeCycle.value === 1 ? 2 : 1
  triggerInvalidation('周目跃迁 (Cycle Invalidation)')
}

// ================= 酒馆微醺状态机与步数醒酒模拟器 (Tavern Buzz State Simulator) =================
const buzzGold = ref(50)
const buzzCups = ref(0)
const buzzWalkedPixels = ref(0)
const buzzStrength = ref(0)
const buzzPhase = ref<'Sober' | 'LightBuzz' | 'Drunk' | 'Sobering'>('Sober')
const buzzLog = ref<string[]>([
  '进入晨辉酒馆：清醒状态 (Sober)，步距 0px，无晃动，滤镜强度 0.00。'
])
const STEP_LENGTH = 28 // 28px 一步
const SOBER_STEPS = 30 // 30 步清醒 (840px)
const SOBER_PIXELS = SOBER_STEPS * STEP_LENGTH

// 计算步数
const buzzSteps = computed(() => Math.floor(buzzWalkedPixels.value / STEP_LENGTH))

// 屏幕晃动位移 (sway_pixels)
const buzzSway = computed(() => {
  const steps = buzzSteps.value
  if (steps < 3 || buzzPhase.value !== 'Drunk') return 0
  const dir = Math.floor(steps / 3) % 2 === 1 ? 4 : -4
  return Number((dir * buzzStrength.value).toFixed(2))
})

// 模拟买酒再来一杯 (purchase)
const buyDrink = () => {
  if (buzzGold.value < 10) {
    buzzLog.value.unshift('❌ 再来一杯需10G。金币不足，未收取金币。')
    if (buzzLog.value.length > 6) buzzLog.value.pop()
    return
  }
  buzzGold.value -= 10
  buzzCups.value += 1
  buzzWalkedPixels.value = 0 // 重置醒酒步距
  if (buzzCups.value < 3) {
    buzzPhase.value = 'LightBuzz'
    buzzStrength.value = 0
  } else {
    buzzPhase.value = 'Drunk'
    buzzStrength.value = 1.0 // Drunk 阶段 strength 趋近于 1.0
  }
  buzzLog.value.unshift(`🍺 购买「再来一杯」已付10G (剩余 ${buzzGold.value}G)！当前累计: ${buzzCups.value} 杯，阶段: ${buzzPhase.value === 'LightBuzz' ? '微醺 (LightBuzz)' : '酩酊大醉 (Drunk)'}。`)
  if (buzzLog.value.length > 6) buzzLog.value.pop()
}

// 模拟行走位移 (travel)
const walkSteps = (steps: number) => {
  if (buzzPhase.value !== 'LightBuzz' && buzzPhase.value !== 'Drunk') {
    buzzLog.value.unshift(`🚶 行走了 ${steps} 步 (${steps * STEP_LENGTH}px)，当前为清醒状态，无需醒酒。`)
    if (buzzLog.value.length > 6) buzzLog.value.pop()
    return
  }
  const addedPx = steps * STEP_LENGTH
  buzzWalkedPixels.value += addedPx
  if (buzzWalkedPixels.value >= SOBER_PIXELS) {
    buzzCups.value = 0
    buzzPhase.value = 'Sobering'
    buzzStrength.value = 0
    buzzPhase.value = 'Sober'
    buzzLog.value.unshift(`✨ 走完了 ${buzzSteps.value} 步 (累计 ${buzzWalkedPixels.value}px >= 840px)，完全清醒！杯数清零，滤镜与晃动消退。`)
  } else {
    buzzLog.value.unshift(`🚶 移动 ${steps} 步 (累计 ${buzzSteps.value}/30 步, ${buzzWalkedPixels.value}/${SOBER_PIXELS}px)。当前晃动: ${buzzSway.value}px。`)
  }
  if (buzzLog.value.length > 6) buzzLog.value.pop()
}

// 离开酒馆清理退役 (_retire)
const leaveTavern = () => {
  buzzCups.value = 0
  buzzWalkedPixels.value = 0
  buzzPhase.value = 'Sober'
  buzzStrength.value = 0
  buzzLog.value.unshift('🚪 离开酒馆切图退役 (_retire)：TavernBuzzEffect 销毁，非持久化状态重置，零存档污染。')
  if (buzzLog.value.length > 6) buzzLog.value.pop()
}

// ================= 米西迪亚秘术与白魔专属魔导消耗折减架构 (mysidia_magic_effects.gd / personal_magic_cost.gd) =================
const selectedMysidiaSpell = ref('mysidia_arise')
const mysidiaTargetIsFriend = ref(true)
const mysidiaIsBossEncounter = ref(false)
const mysidiaHasItem2121 = ref(true)
const mysidiaTargetHp = ref(1200)

const mysidiaSpellOptions = [
  { label: 'mysidia_arise (米西迪亚全复活 · 白魔法Lv6 · 60 MP · 满血复苏)', value: 'mysidia_arise' },
  { label: 'mysidia_firaga (米西迪亚爆炎 · 黑魔法Lv5 · 40 MP · 威力240 火)', value: 'mysidia_firaga' },
  { label: 'mysidia_blizzaga (米西迪亚爆雪 · 黑魔法Lv5 · 40 MP · 威力240 冰)', value: 'mysidia_blizzaga' },
  { label: 'mysidia_hastega (米西迪亚全域强加速 · 时魔导Lv5 · 30 MP · +50% ATB速率)', value: 'mysidia_hastega' },
  { label: 'mysidia_gravity (米西迪亚重力术 · 时魔导Lv5 · 24 MP · 削减25%当前生命)', value: 'mysidia_gravity' },
  { label: 'cura (中级治疗术 · 常规白魔法Lv3 · 16 MP · 友方回复)', value: 'cura' },
  { label: 'curaga (高级治疗术 · 常规白魔法Lv5 · 32 MP · 友方巨额回复)', value: 'curaga' }
]

interface MysidiaSpellMeta {
  baseCost: number
  isHealingOrLife: boolean
  element: string
  power: number
  targetSide: 'friend' | 'enemy'
}

const mysidiaSpellMetas: Record<string, MysidiaSpellMeta> = {
  mysidia_arise: { baseCost: 60, isHealingOrLife: true, element: 'holy', power: 0, targetSide: 'friend' },
  mysidia_firaga: { baseCost: 40, isHealingOrLife: false, element: 'fire', power: 240, targetSide: 'enemy' },
  mysidia_blizzaga: { baseCost: 40, isHealingOrLife: false, element: 'ice', power: 240, targetSide: 'enemy' },
  mysidia_hastega: { baseCost: 30, isHealingOrLife: false, element: '', power: 0, targetSide: 'friend' },
  mysidia_gravity: { baseCost: 24, isHealingOrLife: false, element: '', power: 0, targetSide: 'enemy' },
  cura: { baseCost: 16, isHealingOrLife: true, element: 'holy', power: 120, targetSide: 'friend' },
  curaga: { baseCost: 32, isHealingOrLife: true, element: 'holy', power: 260, targetSide: 'friend' }
}

const mysidiaBaseMpCost = computed(() => {
  return mysidiaSpellMetas[selectedMysidiaSpell.value]?.baseCost || 0
})

const mysidiaIsDiscountActive = computed(() => {
  const meta = mysidiaSpellMetas[selectedMysidiaSpell.value]
  if (!meta) return false
  // personal_magic_cost.gd 判定：持有 2121 圣物 + 治疗/复活白名单 + 目标为友方同伴 (TEAM_PARTY)
  return mysidiaHasItem2121.value && meta.isHealingOrLife && mysidiaTargetIsFriend.value
})

const mysidiaResolvedMpCost = computed(() => {
  const base = mysidiaBaseMpCost.value
  if (!mysidiaIsDiscountActive.value) return base
  // maxi(1, ceili(float(canonical_cost) * 0.5))
  return Math.max(1, Math.ceil(base * 0.5))
})

interface MysidiaCastResult {
  mpCost: number
  mpDesc: string
  success: boolean
  effectText: string
  effectDesc: string
  targetHpText: string
  targetHpDesc: string
}

const lastMysidiaCastResult = ref<MysidiaCastResult | null>(null)
const mysidiaTraceLogs = ref<string[]>([
  '系统就绪: mysidia_magic_effects.gd 与 personal_magic_cost.gd 规范加载完成',
  '契约守卫: Item 2121 专享 50% 治疗折减，重力术严格排斥 Boss 战与免疫目标'
])

const castMysidiaSpell = () => {
  const spell = selectedMysidiaSpell.value
  const cost = mysidiaResolvedMpCost.value
  const discountActive = mysidiaIsDiscountActive.value

  let success = true
  let effectText = '施法成功'
  let effectDesc = ''
  let targetHpText = `${mysidiaTargetHp.value} HP`
  let targetHpDesc = '无生命变动'

  if (spell === 'mysidia_gravity') {
    // 重力术判定：非 Boss 战且非 Boss 随从
    if (mysidiaIsBossEncounter.value) {
      success = false
      effectText = '⛔ 重力术免疫生效'
      effectDesc = 'Boss 战遭遇中敌人持有 instant_death/gravity 免疫，伤害强制为 0'
      targetHpText = `${mysidiaTargetHp.value} HP (无伤)`
      targetHpDesc = '根据 gravity_amount() 规约：遭遇 context.is_boss 触发熔断保护'
      mysidiaTraceLogs.value.unshift(`[施法拦截] mysidia_gravity 遭遇 context.is_boss == true，重力削弱归零`)
    } else {
      // 正常减免当前生命的 25%: mini(target.hp - 1, floori(float(target.hp) * 0.25))
      const loss = Math.min(Math.max(0, mysidiaTargetHp.value - 1), Math.floor(mysidiaTargetHp.value * 0.25))
      const newHp = Math.max(1, mysidiaTargetHp.value - loss)
      effectText = `🔻 削减 ${loss} HP (25%)`
      effectDesc = '重力术命中：按目标当前生命值百分比完成 1/4 重力塌陷'
      targetHpText = `${mysidiaTargetHp.value} ➔ ${newHp} HP`
      targetHpDesc = `削减 ${loss} 点生命值，剩余 ${newHp} HP`
      mysidiaTargetHp.value = newHp
      mysidiaTraceLogs.value.unshift(`[重力命中] mysidia_gravity 削减 ${loss} HP (原 ${mysidiaTargetHp.value + loss} ➔ 现 ${newHp})`)
    }
  } else if (spell === 'mysidia_arise') {
    if (!mysidiaTargetIsFriend.value) {
      success = false
      effectText = '⚠️ 阵营不匹配'
      effectDesc = 'mysidia_arise 规约要求 allowed_sides: "friend"，无法对敌施放'
      mysidiaTraceLogs.value.unshift(`[施法异常] mysidia_arise 目标非友方，判定驳回`)
    } else {
      effectText = '🌟 100% 满生命起死回生'
      effectDesc = '米西迪亚全复活：目标完全复苏并回复至最大生命值'
      targetHpText = `${mysidiaTargetHp.value} ➔ 4000 HP`
      targetHpDesc = '满血复原 (Revive 100%)'
      mysidiaTargetHp.value = 4000
      mysidiaTraceLogs.value.unshift(`[全复活] mysidia_arise 触发：友方目标直接复苏满血 (4000 HP)`)
    }
  } else if (spell === 'mysidia_firaga' || spell === 'mysidia_blizzaga') {
    const isFire = spell === 'mysidia_firaga'
    const elemName = isFire ? '火' : '冰'
    const dmg = Math.floor(Math.random() * 80) + 760
    const newHp = Math.max(0, mysidiaTargetHp.value - dmg)
    effectText = `💥 ${dmg} 点 ${elemName} 属性魔法伤害`
    effectDesc = `米西迪亚爆${isFire ? '炎' : '雪'} (Power 240, can_multi: 1)`
    targetHpText = `${mysidiaTargetHp.value} ➔ ${newHp} HP`
    targetHpDesc = newHp === 0 ? '💀 目标生命耗尽已倒下' : `受创损耗 ${dmg} HP`
    mysidiaTargetHp.value = newHp
    mysidiaTraceLogs.value.unshift(`[法术输出] ${spell} 威力 240 轰击敌人，造成 ${dmg} 点 ${elemName} 伤`)
  } else if (spell === 'mysidia_hastega') {
    effectText = '⚡ 全员加速 +50%'
    effectDesc = 'mysidia_party_haste: 全体存活友方 ATB 充能速率拉升 1.5 倍'
    targetHpText = `${mysidiaTargetHp.value} HP`
    targetHpDesc = '状态加持 (ATB Speed 150%)'
    mysidiaTraceLogs.value.unshift(`[加速光环] mysidia_hastega 激活：全体同伴 ATB 充能提速 +50%`)
  } else {
    // 常规治疗
    const heal = spell === 'curaga' ? 1200 : 500
    const newHp = Math.min(4000, mysidiaTargetHp.value + heal)
    effectText = `💚 回复 +${heal} HP`
    effectDesc = `白魔法治疗：目标生命获得充沛滋养`
    targetHpText = `${mysidiaTargetHp.value} ➔ ${newHp} HP`
    targetHpDesc = `回复生命 ${heal} 点`
    mysidiaTargetHp.value = newHp
    mysidiaTraceLogs.value.unshift(`[治疗生效] ${spell} 为友方恢复 ${heal} HP`)
  }

  // 审计日志维持最大 8 条
  if (mysidiaTraceLogs.value.length > 8) {
    mysidiaTraceLogs.value = mysidiaTraceLogs.value.slice(0, 8)
  }

  lastMysidiaCastResult.value = {
    mpCost: cost,
    mpDesc: discountActive ? `Item 2121 折减: ${mysidiaBaseMpCost.value} ➔ ${cost} MP` : `原标价扣除: ${cost} MP`,
    success,
    effectText,
    effectDesc,
    targetHpText,
    targetHpDesc
  }
}

const resetMysidiaStudio = () => {
  selectedMysidiaSpell.value = 'mysidia_arise'
  mysidiaTargetIsFriend.value = true
  mysidiaIsBossEncounter.value = false
  mysidiaHasItem2121.value = true
  mysidiaTargetHp.value = 1200
  lastMysidiaCastResult.value = null
  mysidiaTraceLogs.value = [
    '重置完成: 米西迪亚秘术演练台已恢复初始状态',
    '默认设置: mysidia_arise, 友方目标, 佩戴 Item 2121 白魔圣物'
  ]
}

// ================= NG+ 多周目跃迁架构与继承预算推演台 (new_game_plus.gd) =================
const ngHasClearStar = ref(true)
const ngIsEligible = ref(true)
const ngCurrentCycle = ref(1)
const ngClearCount = ref(1)
const ngGold = ref(2400)
const ngTokens = ref(120)
const ngNightmareMode = ref(false)

interface NgPlusResult {
  success: boolean
  cycleText: string
  cycleDesc: string
  statsText: string
  statsDesc: string
  assetsText: string
  assetsDesc: string
}

const lastNgPlusResult = ref<NgPlusResult | null>(null)
const ngPlusTraceLogs = ref<string[]>([
  '系统就绪: new_game_plus.gd 跃迁模型加载完成',
  '契约守卫: 双星认证 (clear_star + eligible)、属性基准重置、职业与已购魔法全量结转'
])

const executeNgPlusTransition = () => {
  if (!ngHasClearStar.value || !ngIsEligible.value) {
    ngPlusTraceLogs.value.unshift('[跃迁驳回] 存档未满足双星认证 (clear_star == true && ng_plus_eligible == true)')
    lastNgPlusResult.value = {
      success: false,
      cycleText: '资格校验受阻',
      cycleDesc: '当前存档不具备 NG+ 资格，请先击败最终首领生成通关凭证',
      statsText: '维持现状',
      statsDesc: '未执行 SQL 属性重置',
      assetsText: '无资产转移',
      assetsDesc: '未写入周目资产预算'
    }
    return
  }

  const nextCycle = ngCurrentCycle.value + 1
  ngCurrentCycle.value = nextCycle
  ngClearCount.value += 1

  ngPlusTraceLogs.value.unshift(`[周目跃迁] 成功跃迁至第 ${nextCycle} 周目！SAVEPOINT 释放，职业/魔法历史继承完成`)
  ngPlusTraceLogs.value.unshift('[属性重置] 全员归零至 Lv.1 (HP 41/MP 15)，速度基线赋予：纳12 塞10 埃9 格8 索7')
  ngPlusTraceLogs.value.unshift(`[剧情收回] 铜项链154/残卷注销，力量护腕2125保留，金币结转 ${ngGold.value}G`)

  if (ngPlusTraceLogs.value.length > 8) {
    ngPlusTraceLogs.value = ngPlusTraceLogs.value.slice(0, 8)
  }

  lastNgPlusResult.value = {
    success: true,
    cycleText: `第 ${nextCycle} 周目 (${ngNightmareMode.value ? '梦魇模式' : '常规模式'})`,
    cycleDesc: `累计通关 ${ngClearCount.value} 次，已更新 cycle_index = ${nextCycle}`,
    statsText: 'Lv.1 (41HP/15MP)',
    statsDesc: '保留全职业熟练度 (JLV/JP/AP) 与已学魔法库',
    assetsText: `${ngGold.value}G + ${ngTokens.value} 代币`,
    assetsDesc: '继承金币/代币，重要装备沿用，关键剧情任务重置'
  }
}

const resetNgPlusStudio = () => {
  ngHasClearStar.value = true
  ngIsEligible.value = true
  ngCurrentCycle.value = 1
  ngClearCount.value = 1
  ngGold.value = 2400
  ngTokens.value = 120
  ngNightmareMode.value = false
  lastNgPlusResult.value = null
  ngPlusTraceLogs.value = [
    '重置完成: NG+ 演练台恢复初始参数',
    '默认设置: 第 1 周目通关档，拥有通关星标与 NG+ 资格'
  ]
}

// ================= ⚙️ Godot 4.6 LTS 引擎子系统与性能工坊 (engine_subsystem_orchestrator.gd / audio_dsp_bus_matrix.gd) =================
interface FrameMetrics {
  logic: number
  physics: number
  render: number
  audio: number
}

const frameMetrics = ref<FrameMetrics>({
  logic: 2.1,
  physics: 1.4,
  render: 4.8,
  audio: 0.6
})

const isSimStress = ref(false)

const totalFrameMs = computed(() => {
  return frameMetrics.value.logic + frameMetrics.value.physics + frameMetrics.value.render + frameMetrics.value.audio
})

const currentFps = computed(() => {
  const ms = Math.max(1, totalFrameMs.value)
  return Math.min(144, Math.round(1000 / ms))
})

const frameHealthMessage = computed(() => {
  if (totalFrameMs.value > 16.6) {
    return '⚠️ 帧预算超载！当前帧耗时超过 16.6ms 门槛，引擎分帧削峰器 (TimeSlicer) 已介入降频。'
  }
  const headroom = (16.6 - totalFrameMs.value).toFixed(1)
  return `✅ 帧预算余量充沛：尚有 ${headroom}ms VSync 闲置缓冲，稳定输出 60 FPS！`
})

const toggleStressSimulation = () => {
  isSimStress.value = !isSimStress.value
  if (isSimStress.value) {
    frameMetrics.value = {
      logic: 5.8,
      physics: 4.2,
      render: 8.9,
      audio: 1.2
    }
    engineAuditLog.value = '[高压负载注入] 模拟 100 个敌方同屏 + 全屏粒子核爆，DrawCalls 飙升至 450+！'
  } else {
    resetEngineStudio()
  }
}

// 5路音频总线与DSP调谐
interface DspPreset {
  id: string
  name: string
  icon: string
  cutoff: number
  master: number
  bgm: number
}

const dspPresets: DspPreset[] = [
  { id: 'normal', name: '大地图常规原野', icon: '🌲', cutoff: 20000, master: 0, bgm: 0 },
  { id: 'menu_pause', name: '菜单暂停 800Hz 滤波', icon: '⏸️', cutoff: 800, master: 0, bgm: -4 },
  { id: 'cave_reverb', name: '沉没塔深海卷积混响', icon: '🌊', cutoff: 3500, master: 2, bgm: -2 },
  { id: 'battle_fade', name: '战前等功率交叉淡化', icon: '⚔️', cutoff: 15000, master: 0, bgm: -6 }
]

const activeDspPresetId = ref('normal')
const masterVolume = ref(0)
const bgmVolume = ref(0)
const lowPassCutoff = ref(20000)
const dspStatusEcho = ref('就绪：全频放行，Master 总线 0 dB，BGM 总线 0 dB。')
const engineAuditLog = ref('Godot 4.6 LTS 架构拓扑调度器就绪: engine_subsystem_orchestrator.gd')

const applyDspPreset = (presetId: string) => {
  activeDspPresetId.value = presetId
  const p = dspPresets.find(pr => pr.id === presetId)!
  lowPassCutoff.value = p.cutoff
  masterVolume.value = p.master
  bgmVolume.value = p.bgm
  if (p.cutoff <= 1000) {
    dspStatusEcho.value = `[DSP低通激活] 800Hz 低通生效，高频泛音截断，模拟菜单阻隔氛围。`
  } else if (presetId === 'cave_reverb') {
    dspStatusEcho.value = `[卷积混响] 湿音比率提升 35%，激活湿润石壁声学反射。`
  } else {
    dspStatusEcho.value = `[常规声场] 音频总线恢复平坦直通输出。`
  }
  engineAuditLog.value = `[音频总线切换] 载入预设: ${p.name} (audio_dsp_bus_matrix.gd)`
}

const resetEngineStudio = () => {
  isSimStress.value = false
  frameMetrics.value = {
    logic: 2.1,
    physics: 1.4,
    render: 4.8,
    audio: 0.6
  }
  applyDspPreset('normal')
  engineAuditLog.value = '引擎拓扑与性能分帧调度器已恢复基准出厂配置。'
}

// ==========================================
// ⚙️ 全域底层引擎拓扑、零拷贝跨线程调度与内存沙盒工坊 (v2.2.288)
// ==========================================
interface EngineArchitecture {
  id: string
  name: string
  icon: string
  desc: string
  color: string
  featureTag: string
}

const engineArchList: EngineArchitecture[] = [
  {
    id: 'worker_thread_pool',
    name: 'WorkerThreadPool 任务窃取池',
    icon: '⚡',
    desc: '跨物理核心无锁任务分发，动态自适应工作窃取，并发吞吐量 +70%',
    color: 'border-cyan-500/50 bg-cyan-950/20 text-cyan-300',
    featureTag: '无锁任务窃取 / 吞吐量 +70%'
  },
  {
    id: 'ring_buffer_zerocopy',
    name: 'RingBuffer 环形零拷贝管道',
    icon: '🔄',
    desc: '共享内存原子指针环回，消除 IPC 序列化与跨进程拷贝开销',
    color: 'border-emerald-500/50 bg-emerald-950/20 text-emerald-300',
    featureTag: '原子指针环回 / 零拷贝开销'
  },
  {
    id: 'weak_ref_gc_guard',
    name: 'WeakRef 弱引用生命周期守卫',
    icon: '🛡️',
    desc: '解耦节点循环引用死锁，全生命周期跟踪并自动截断孤儿 Node',
    color: 'border-purple-500/50 bg-purple-950/20 text-purple-300',
    featureTag: '循环解耦 / 孤儿节点防御'
  },
  {
    id: 'fiber_coroutine_fiber',
    name: 'Fiber 微线程纤程协程驱动',
    icon: '🧵',
    desc: '纳秒级纤程上下文切换，单帧并发承载 10,000+ 实体行为树',
    color: 'border-amber-500/50 bg-amber-950/20 text-amber-300',
    featureTag: '纳秒切换 / 万级实体并发'
  }
]

const selectedEngineArchId = ref('worker_thread_pool')
const workerThreadsCount = ref(8)
const ringBufferSizeMb = ref(128)
const frameBudgetMicroseconds = ref(8333)
const gcCollectionIntervalSec = ref(5)

const deadlockAutoDetection = ref(true)
const memoryLeakSanitizer = ref(true)
const priorityPreemptionQueue = ref(true)

const activeEngineCodeTab = ref<'ring_buffer' | 'worker_pool' | 'sanitizer'>('ring_buffer')

const currentEngineArchObj = computed(() => {
  return engineArchList.find(a => a.id === selectedEngineArchId.value) || engineArchList[0]
})

const calculatedThroughputOps = computed(() => {
  const base = workerThreadsCount.value * 125000 * (ringBufferSizeMb.value / 128)
  let total = base
  if (priorityPreemptionQueue.value) {
    total *= 1.25
  }
  return `${Math.round(total).toLocaleString()} ops/s`
})

const calculatedFrameJitterMs = computed(() => {
  let jitter = 1.2 - (workerThreadsCount.value * 0.035)
  if (priorityPreemptionQueue.value) {
    jitter -= 0.3
  }
  return `${Math.max(0.05, jitter).toFixed(2)} ms`
})

const calculatedMemoryEfficiency = computed(() => {
  let eff = 88.0 + (ringBufferSizeMb.value / 512) * 8.0
  if (memoryLeakSanitizer.value) {
    eff += 3.5
  }
  return `${Math.min(99.8, eff).toFixed(1)}%`
})

const calculatedConcurrencyHealth = computed(() => {
  return deadlockAutoDetection.value ? 'PERFECT (无锁安全)' : 'WARN (潜在竞态风险)'
})

function scrollToMultithreadStudio() {
  const el = document.getElementById('multithread-sandbox-studio')
  if (el) {
    el.scrollIntoView({ behavior: systemsScrollBehavior() })
  }
}

// 五阶段推演终端
interface EngineTerminalLog {
  time: string
  message: string
  color: string
}

const isEngineSimulating = ref(false)
const engineSimStage = ref(0)
const engineSimFinished = ref(false)
const engineTerminalLogs = ref<EngineTerminalLog[]>([
  {
    time: 'INIT',
    message: '全域底层引擎拓扑与零拷贝跨线程沙盒工坊就绪。',
    color: 'text-gray-400'
  }
])

function appendEngineLog(msg: string, color = 'text-cyan-400') {
  const now = new Date()
  const timeStr = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}.${now.getMilliseconds().toString().padStart(3, '0')}`
  engineTerminalLogs.value.push({ time: timeStr, message: msg, color })
}

let engineSimTimers: ReturnType<typeof setTimeout>[] = []
function clearEngineSimTimers() {
  engineSimTimers.forEach(t => clearTimeout(t))
  engineSimTimers = []
}

function runEngineConcurrencySimulation() {
  if (isEngineSimulating.value) return
  clearEngineSimTimers()
  isEngineSimulating.value = true
  engineSimFinished.value = false
  engineSimStage.value = 1
  appendEngineLog('▶ 启动五阶段跨线程零拷贝推演...', 'text-cyan-400 font-bold')

  const schedule = (fn: () => void, delay: number) => {
    const id = setTimeout(fn, delay)
    engineSimTimers.push(id)
  }

  schedule(() => {
    engineSimStage.value = 2
    appendEngineLog(`[阶段 1/5] 激活架构【${currentEngineArchObj.value.name}】，配置 ${workerThreadsCount.value} 个并发工作核心与 ${ringBufferSizeMb.value} MB 环形共享缓冲区`, 'text-cyan-300')
  }, 350)

  schedule(() => {
    engineSimStage.value = 3
    appendEngineLog(`[阶段 2/5] 逻辑帧预算标界 ${frameBudgetMicroseconds.value} μs，全域吞吐量推演至: ${calculatedThroughputOps.value}`, 'text-amber-300')
  }, 700)

  schedule(() => {
    engineSimStage.value = 4
    const deadlockText = deadlockAutoDetection.value ? '已部署 (有向依赖环路监控)' : '未激活'
    const leakText = memoryLeakSanitizer.value ? '已开启孤儿节点截断' : '未开启'
    appendEngineLog(`[阶段 3/5] 死锁侦测[${deadlockText}]，内存泄漏哨兵[${leakText}]`, 'text-purple-300')
  }, 1050)

  schedule(() => {
    engineSimStage.value = 5
    appendEngineLog(`[阶段 4/5] 内存有效利用率 ${calculatedMemoryEfficiency.value}，帧时抖动降低至 ${calculatedFrameJitterMs.value}`, 'text-emerald-300')
  }, 1400)

  schedule(() => {
    isEngineSimulating.value = false
    engineSimFinished.value = true
    appendEngineLog(`✓ [阶段 5/5] 跨线程调度推演圆满完成！评级: ${calculatedConcurrencyHealth.value}，生成离线架构报告凭证`, 'text-emerald-400 font-bold')
    message.success('跨线程零拷贝沙盒五阶段推演完成！')
  }, 1750)
}

function exportEngineArchitectureCertificate() {
  const certData = {
    standard: 'Godot 4.6 LTS / VBLE Engine Concurrency Matrix v2.2.288',
    timestamp: new Date().toISOString(),
    architecture: selectedEngineArchId.value,
    parameters: {
      workerThreadsCount: workerThreadsCount.value,
      ringBufferSizeMb: ringBufferSizeMb.value,
      frameBudgetMicroseconds: frameBudgetMicroseconds.value,
      gcCollectionIntervalSec: gcCollectionIntervalSec.value,
      deadlockAutoDetection: deadlockAutoDetection.value,
      memoryLeakSanitizer: memoryLeakSanitizer.value,
      priorityPreemptionQueue: priorityPreemptionQueue.value
    },
    metrics: {
      throughputOps: calculatedThroughputOps.value,
      frameJitterMs: calculatedFrameJitterMs.value,
      memoryEfficiency: calculatedMemoryEfficiency.value,
      concurrencyHealth: calculatedConcurrencyHealth.value
    },
    sha256Signature: 'SHA256-ENGINE-KERNEL-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(36).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `engine_concurrency_v2.2.288_${selectedEngineArchId.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出底层引擎架构报告证书！')
}

const gdZeroCopyRingBufferPipeCode = `# ==============================================================================
# ZeroCopyRingBufferPipe - 环形缓冲区共享内存零拷贝跨线程管道
# 文件路径: res://scripts/core/zero_copy_ring_buffer_pipe.gd
# 架构规范: Godot 4.6 LTS / VBLE Engine Architecture Matrix v2.2.288
# 核心职责: 管理原子读写游标、内存无拷贝环回与多生产者单消费者无锁通信
# ==============================================================================
class_name ZeroCopyRingBufferPipe
extends RefCounted

var buffer_capacity_bytes: int = 128 * 1024 * 1024
var atomic_write_cursor: int = 0
var atomic_read_cursor: int = 0

func push_event_zero_copy(event_data: PackedByteArray) -> bool:
	var incoming_size: int = event_data.size()
	if incoming_size <= 0:
		return false
	
	# 原子推进写入游标，遇边界自动取模回环
	var next_cursor: int = (atomic_write_cursor + incoming_size) % buffer_capacity_bytes
	atomic_write_cursor = next_cursor
	return true

func evaluate_buffer_saturation() -> float:
	var delta: int = (atomic_write_cursor - atomic_read_cursor + buffer_capacity_bytes) % buffer_capacity_bytes
	return float(delta) / float(buffer_capacity_bytes)
`

const gdEngineConcurrencyWorkerPoolCode = `# ==============================================================================
# EngineConcurrencyWorkerPool - 多物理核心任务窃取工作线程池
# 文件路径: res://scripts/core/engine_concurrency_worker_pool.gd
# 架构规范: Godot 4.6 LTS / VBLE Engine Architecture Matrix v2.2.288
# 核心职责: 任务队列无锁窃取分发、ATB 与物理高优先抢占与时钟帧预算微调
# ==============================================================================
class_name EngineConcurrencyWorkerPool
extends RefCounted

const DEFAULT_THREAD_COUNT: int = 8

static func calculate_concurrency_throughput(threads: int, ring_mb: int, has_preemption: bool) -> int:
	var base: float = float(threads) * 125000.0 * (float(ring_mb) / 128.0)
	if has_preemption:
		base *= 1.25
	return int(round(base))

static func evaluate_frame_jitter(threads: int, has_preemption: bool) -> float:
	var jitter: float = 1.2 - (float(threads) * 0.035)
	if has_preemption:
		jitter -= 0.3
	return maxf(0.05, jitter)
`

const gdMemoryLeakSanitizerGuardCode = `# ==============================================================================
# MemoryLeakSanitizerGuard - 弱引用 WeakRef 生命周期与孤儿节点扫描守卫
# 文件路径: res://scripts/core/memory_leak_sanitizer_guard.gd
# 架构规范: Godot 4.6 LTS / VBLE Engine Architecture Matrix v2.2.288
# 核心职责: 探测孤儿 Node、切断循环引用死锁链并自动触发安全垃圾回收
# ==============================================================================
class_name MemoryLeakSanitizerGuard
extends RefCounted

static func inspect_node_tree_orphans(root_node: Node) -> Dictionary:
	var orphans_count: int = 0
	var inspected_refs: int = 0
	
	if is_instance_valid(root_node):
		inspected_refs += 1
		for child in root_node.get_children():
			inspected_refs += 1
			if not child.is_inside_tree():
				orphans_count += 1
				
	return {
		"orphans_found": orphans_count,
		"inspected_nodes": inspected_refs,
		"memory_safe": orphans_count == 0
	}
`

const currentEngineCodeSnippet = computed(() => {
  if (activeEngineCodeTab.value === 'ring_buffer') return gdZeroCopyRingBufferPipeCode
  if (activeEngineCodeTab.value === 'worker_pool') return gdEngineConcurrencyWorkerPoolCode
  return gdMemoryLeakSanitizerGuardCode
})

// ================= ⚙️ 工坊 3: 全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊 (v2.2.309) =================
interface EcsArchetype {
  id: string
  name: string
  arch: string
  tag: string
  icon: string
  tagType: 'info' | 'warning' | 'error' | 'success'
  desc: string
  throughput: number
  latencyUs: number
}

const ecsArchetypes: EcsArchetype[] = [
  {
    id: 'sparse_set_ecs_kernel',
    name: '稀疏集紧凑 ECS 内核',
    arch: '零内存碎片 / 缓存行对齐',
    tag: '实体内核',
    icon: '🧱',
    tagType: 'info',
    desc: '采用紧凑稠密数组与稀疏索引双轨结构，遍历实体组件命中 CPU 一级缓存，消除内存碎片。',
    throughput: 2800000,
    latencyUs: 1.2
  },
  {
    id: 'zero_copy_ipc_event_bus',
    name: '微秒级零拷贝事件总线',
    arch: '共享内存环形队列 / 纳秒广播',
    tag: '零拷贝总线',
    icon: '⚡',
    tagType: 'warning',
    desc: '依托 OS 共享内存物理页映射，事件派发完全免除数据内存拷贝，实现十微秒级全域无阻塞广播。',
    throughput: 5600000,
    latencyUs: 0.4
  },
  {
    id: 'lockfree_job_stealing_scheduler',
    name: '无锁任务窃取并发调度机',
    arch: '双端无锁队列 / 核心满载利用',
    tag: '无锁调度',
    icon: '🔄',
    tagType: 'error',
    desc: '每个物理核心独享双端工作队列，空闲核心自动从繁忙核心尾部窃取计算任务，CPU 利用率超 98%。',
    throughput: 4200000,
    latencyUs: 0.8
  },
  {
    id: 'quantum_state_persistence_engine',
    name: '原子快照状态持久化机',
    arch: 'WAL预写日志 / 崩溃秒级回滚',
    tag: '原子持久化',
    icon: '💾',
    tagType: 'success',
    desc: '基于写时复制与原子快照技术，后台异构异步写入存档，主线程零卡顿，遭遇异常断电瞬时回滚。',
    throughput: 1900000,
    latencyUs: 2.5
  }
]

const selectedEcsArchetypeId = ref<string>('zero_copy_ipc_event_bus')
const ecsEntityBatchCapacity = ref<number>(80000)
const ringBufferBandwidthGbps = ref<number>(80)
const frameBudgetToleranceUs = ref<number>(400)
const gcCollectionFrequencyHz = ref<number>(60)

const zeroCopyRingBufferLock = ref<boolean>(true)
const lockfreeJobStealingArbitration = ref<boolean>(true)
const memoryLeakSanitizerSandbox = ref<boolean>(true)

const isSimulatingEcsBus = ref<boolean>(false)
const ecsSimStep = ref<number>(5)
const ecsSimCurrentLog = ref<string>('底层 ECS 实体架构与零拷贝微秒总线已就绪，等待调度指令。')

const currentEcsArchetype = computed(() => {
  return ecsArchetypes.find(a => a.id === selectedEcsArchetypeId.value) || ecsArchetypes[1]
})

const calculatedTotalThroughput = computed(() => {
  const base = currentEcsArchetype.value.throughput
  const entityBonus = (ecsEntityBatchCapacity.value / 80000) * 0.45
  const bandwidthBonus = (ringBufferBandwidthGbps.value / 80) * 0.55
  const lockfreeMult = lockfreeJobStealingArbitration.value ? 1.35 : 1.0
  return Math.round(base * (1 + entityBonus + bandwidthBonus) * lockfreeMult)
})

const calculatedSchedulerJitterUs = computed(() => {
  const baseJitter = currentEcsArchetype.value.latencyUs
  const toleranceFactor = frameBudgetToleranceUs.value / 1000.0
  const zeroCopyReduction = zeroCopyRingBufferLock.value ? 0.35 : 0.8
  const jitter = baseJitter * toleranceFactor * zeroCopyReduction
  return jitter.toFixed(2)
})

const calculatedMemorySafetyIndex = computed(() => {
  const base = 95.0
  const gcBonus = (gcCollectionFrequencyHz.value / 120) * 3.5
  const sanitizerBonus = memoryLeakSanitizerSandbox.value ? 1.4 : 0
  return Math.min(99.9, base + gcBonus + sanitizerBonus).toFixed(1)
})

const calculatedEngineArchTier = computed(() => {
  const throughput = calculatedTotalThroughput.value
  if (throughput > 7000000) return 'EX·太古微秒极境内核'
  if (throughput > 5000000) return 'SSS·高维零拷贝主宰级'
  if (throughput > 3000000) return 'SS·高并发无锁调度级'
  return 'S·标准企业级游戏引擎'
})

const scrollToEcsBusStudio = () => {
  const el = document.getElementById('ecs-bus-studio')
  if (el) el.scrollIntoView({ behavior: systemsScrollBehavior() })
}

const resetEcsBusParameters = () => {
  selectedEcsArchetypeId.value = 'zero_copy_ipc_event_bus'
  ecsEntityBatchCapacity.value = 80000
  ringBufferBandwidthGbps.value = 80
  frameBudgetToleranceUs.value = 400
  gcCollectionFrequencyHz.value = 60
  zeroCopyRingBufferLock.value = true
  lockfreeJobStealingArbitration.value = true
  memoryLeakSanitizerSandbox.value = true
  clearEcsSimTimers()
  isSimulatingEcsBus.value = false
  ecsSimStep.value = 0
  ecsSimCurrentLog.value = '底层 ECS 实体架构与零拷贝微秒总线已就绪，等待调度指令。'
  message.info('已恢复底层架构工坊初始调控参数')
}

let ecsSimTimers: ReturnType<typeof setTimeout>[] = []
const clearEcsSimTimers = () => {
  ecsSimTimers.forEach(t => clearTimeout(t))
  ecsSimTimers = []
}

const runEcsBusSimulation = () => {
  if (isSimulatingEcsBus.value) return
  clearEcsSimTimers()
  isSimulatingEcsBus.value = true
  ecsSimStep.value = 1
  ecsSimCurrentLog.value = '阶段 1/5: 扫描底层硬件拓扑与 CPU 核心数，初始化 ECS 稀疏集实体容器...'

  ecsSimTimers.push(setTimeout(() => {
    ecsSimStep.value = 2
    ecsSimCurrentLog.value = '阶段 2/5: 映射物理共享内存页，挂载 80 Gbps 零拷贝微秒事件总线...'
  }, 400))

  ecsSimTimers.push(setTimeout(() => {
    ecsSimStep.value = 3
    ecsSimCurrentLog.value = '阶段 3/5: 加载任务窃取无锁队列，校准 60 FPS 物理帧预算时限...'
  }, 800))

  ecsSimTimers.push(setTimeout(() => {
    ecsSimStep.value = 4
    ecsSimCurrentLog.value = '阶段 4/5: 激活内存防泄漏沙盒，扫描孤儿 Node 节点与循环引用...'
  }, 1200))

  ecsSimTimers.push(setTimeout(() => {
    ecsSimStep.value = 5
    ecsSimCurrentLog.value = '阶段 5/5: 生成系统架构白皮书方案证书，锁定实机运行时底层配置！'
    isSimulatingEcsBus.value = false
    message.success('底层架构与零拷贝总线推演完成！')
  }, 1600))
}

const exportEcsBusCertificate = () => {
  const arch = currentEcsArchetype.value
  const certContent = `================================================================================
  《光之战士：时空裂隙》底层 ECS 实体架构与零拷贝总线方案证书 (v2.2.309)
  生成时间: ${new Date().toISOString()}
  原型构架: ${arch.name} (${arch.arch})
  认证位阶: ${calculatedEngineArchTier.value}
================================================================================
【调控参数】
- 实体并发处理容量: ${ecsEntityBatchCapacity.value.toLocaleString()} 实体
- 环形缓冲总线带宽: ${ringBufferBandwidthGbps.value} Gbps
- 帧预算时钟抖动: ${frameBudgetToleranceUs.value} μs
- GC 弱引用回收频次: ${gcCollectionFrequencyHz.value} Hz
- 零拷贝环形锁: ${zeroCopyRingBufferLock.value ? '已开启' : '关闭'}
- 无锁任务窃取: ${lockfreeJobStealingArbitration.value ? '已开启' : '关闭'}
- 内存防泄漏沙盒: ${memoryLeakSanitizerSandbox.value ? '已开启' : '关闭'}

【实时解算能效】
- 实时吞吐速率: ${calculatedTotalThroughput.value.toLocaleString()} ops/s
- 调度抖动时延: ${calculatedSchedulerJitterUs.value} μs
- 内存无碎片安全率: ${calculatedMemorySafetyIndex.value}%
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
    a.download = `ecs_zero_copy_cert_v2.2.309_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error('Export certificate error:', e)
  }

  message.success('系统架构方案证书已导出并同步至剪贴板！')
}

const activeEcsCodeTab = ref<'kernel' | 'bus' | 'scheduler'>('kernel')

const gdEcsSparseSetCode = `## ecs_sparse_set_entity_kernel.gd
## Godot 4.6 LTS - 稀疏集紧凑实体组件容器内核
extends RefCounted
class_name EcsSparseSetEntityKernel

var dense_entities: PackedInt32Array = PackedInt32Array()
var sparse_indices: PackedInt32Array = PackedInt32Array()

func register_entity(entity_id: int) -> void:
	if entity_id >= sparse_indices.size():
		sparse_indices.resize(entity_id + 1024)
	sparse_indices[entity_id] = dense_entities.size()
	dense_entities.append(entity_id)

func has_entity(entity_id: int) -> bool:
	if entity_id < 0 or entity_id >= sparse_indices.size():
		return false
	var dense_idx: int = sparse_indices[entity_id]
	return dense_idx < dense_entities.size() and dense_entities[dense_idx] == entity_id
`

const gdZeroCopyBusCode = `## zero_copy_shared_memory_bus.gd
## Godot 4.6 LTS - 共享内存页映射零拷贝事件总线
extends RefCounted
class_name ZeroCopySharedMemoryBus

static func dispatch_event_zero_copy(
	event_type_id: int,
	payload_ptr: int,
	payload_bytes: int,
	bandwidth_scale: float
) -> Dictionary:
	var transfer_latency_us: float = (float(payload_bytes) / (bandwidth_scale * 1024.0)) * 0.1
	return {
		"dispatched": true,
		"event_id": event_type_id,
		"zero_copy_applied": true,
		"latency_us": transfer_latency_us
	}
`

const gdLockfreeSchedulerCode = `## lockfree_job_stealing_queue.gd
## Godot 4.6 LTS - 核心满载任务窃取无锁调度机
extends RefCounted
class_name LockfreeJobStealingQueue

static func steal_task_from_tail(
	worker_thread_id: int,
	busy_thread_id: int,
	allow_preemption: bool
) -> Dictionary:
	return {
		"thief_core": worker_thread_id,
		"victim_core": busy_thread_id,
		"stolen_successfully": true,
		"preemption_triggered": allow_preemption
	}
`

const currentEcsBusCode = computed(() => {
  if (activeEcsCodeTab.value === 'kernel') return gdEcsSparseSetCode
  if (activeEcsCodeTab.value === 'bus') return gdZeroCopyBusCode
  return gdLockfreeSchedulerCode
})

const copyEcsBusCode = () => {
  void writeSystemsClipboard(currentEcsBusCode.value, 'Godot 4.6 LTS 底层架构源码已复制至剪贴板！')
}

// ==========================================
// v2.2.339: 微秒主循环与内存稳态工坊逻辑
// ==========================================
const scrollToMicrosecondMainLoopStudio = () => {
  const el = document.getElementById('microsecond-main-loop-memory-studio')
  if (el) {
    el.scrollIntoView({ behavior: systemsScrollBehavior() })
  }
}

interface SystemArchitectureArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  baseThroughputKops: number
}

const systemArchitectureArchetypes: SystemArchitectureArchetype[] = [
  {
    id: 'realtime_fiber_scheduler',
    name: '微秒光纤纤程调度器',
    subtitle: '非抢占协作主循环流',
    icon: '⚡',
    tag: '协作纤程',
    desc: '轻量化用户态纤程切换开销小于 15 纳秒，按优先级动态划分微秒时间片，保证 60FPS 帧预算零溢出。',
    baseThroughputKops: 1250
  },
  {
    id: 'slab_memory_allocator',
    name: 'SLAB 页式内存对齐池',
    subtitle: '零碎片堆栈防抖动流',
    icon: '🧱',
    tag: '内存对齐',
    desc: '采用定长页面块高速分配算法，连续分配释放 1000 万次碎片率恒定低于 0.05%，杜绝 GC 卡顿。',
    baseThroughputKops: 1680
  },
  {
    id: 'cache_coherent_bus',
    name: 'L1/L2 缓存行一致性拓扑',
    subtitle: '伪共享避免与向量指令流',
    icon: '🔄',
    tag: 'AVX向量化',
    desc: '实体数据 64 字节缓存行强制对齐，配合 SIMD AVX-512 并行向量批处理，物理与碰撞算力提升 400%。',
    baseThroughputKops: 1950
  },
  {
    id: 'triple_mirror_resilience',
    name: '三重内存镜像容灾断路',
    subtitle: '硬件异常静默热恢复流',
    icon: '🛡️',
    tag: '断路热备',
    desc: '主内存、影子副本与只读快照三路校验，发生位翻转或段错误时 0.2 毫秒内透明切换且不产生掉线。',
    baseThroughputKops: 1420
  }
]

const selectedArchArchetypeId = ref('realtime_fiber_scheduler')
const mainLoopFrameBudgetBudgetMicros = ref(12000)
const slabMemoryPoolCapacityMb = ref(512)
const fiberCoroutineQuantumMicros = ref(50)
const garbageCollectionLatencyCeilingMicros = ref(500)

const zeroGcPerTickAllocationPolicy = ref(true)
const deterministicLockstepExecution = ref(true)
const silentPageFaultCrashProofGuard = ref(true)

const selectArchArchetype = (id: string) => {
  selectedArchArchetypeId.value = id
  if (message) {
    const arch = systemArchitectureArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换底层架构原型：${arch.name}`)
  }
}

const calculatedLoopMetrics = computed(() => {
  const arch = systemArchitectureArchetypes.find(a => a.id === selectedArchArchetypeId.value) || systemArchitectureArchetypes[0]
  const zeroGcMod = zeroGcPerTickAllocationPolicy.value ? 0.35 : 1.0
  const jitterVal = ((fiberCoroutineQuantumMicros.value / 50) * 0.8 * zeroGcMod).toFixed(2)
  const fragRate = zeroGcPerTickAllocationPolicy.value ? '0.01%' : '0.12%'
  const uptime = silentPageFaultCrashProofGuard.value ? '99,999+ h (全稳态)' : '4,800 h'

  let rank = 'SSR·系统架构专家'
  if (arch.baseThroughputKops >= 1800) rank = 'EX·全域太古星海天象引航官'
  else if (arch.baseThroughputKops >= 1500) rank = 'SSS·内核微秒执政大师'

  return {
    averageMainLoopJitterUs: `${jitterVal} µs`,
    memoryFragmentationRate: fragRate,
    continuousUptimeHours: uptime,
    systemArchitectCertRank: rank
  }
})

const isSimulatingMicroLoop = ref(false)
const currentLoopSimStage = ref(0)
const microLoopStages = [
  'CPU 亲和性核心绑定与 L1/L2 缓存行预热...',
  'SLAB 内存池定长分区块无碎片对齐...',
  '纤程协作任务队列微秒级无锁分发...',
  '零动态分配每 Tick 压力测试注入...',
  '架构韧性安全审计哈希生成与证书封装...'
]

let microLoopInterval: ReturnType<typeof setInterval> | null = null
const clearMicroLoopInterval = () => {
  if (microLoopInterval !== null) {
    clearInterval(microLoopInterval)
    microLoopInterval = null
  }
}

const stopMicroLoopSimulation = () => {
  clearMicroLoopInterval()
  isSimulatingMicroLoop.value = false
  currentLoopSimStage.value = 0
  void nextTick(() => {
    if (!systemsDisposed) document.getElementById('microsecond-main-loop-memory-studio')?.querySelector<HTMLElement>('button')?.focus({ preventScroll: true })
  })
}

const runMicroLoopSimulation = () => {
  if (isSimulatingMicroLoop.value) return
  clearMicroLoopInterval()
  isSimulatingMicroLoop.value = true
  currentLoopSimStage.value = 0

  microLoopInterval = setInterval(() => {
    if (currentLoopSimStage.value < microLoopStages.length - 1) {
      currentLoopSimStage.value++
    } else {
      clearMicroLoopInterval()
      isSimulatingMicroLoop.value = false
      if (message) {
        message.success(`【底层架构沙盘】推演成功！主循环抖动低至：${calculatedLoopMetrics.value.averageMainLoopJitterUs}，碎片率：${calculatedLoopMetrics.value.memoryFragmentationRate}`)
      }
    }
  }, 400)
}

const exportMicroLoopCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》底层核心系统架构方案证书 ===
证书编号: CORE-SYSTEMS-${hash.substring(0, 12).toUpperCase()}
架构原型: ${selectedArchArchetypeId.value}
帧硬预算: ${mainLoopFrameBudgetBudgetMicros.value} µs
SLAB内存池: ${slabMemoryPoolCapacityMb.value} MB
纤程时间片: ${fiberCoroutineQuantumMicros.value} µs
主循环抖动: ${calculatedLoopMetrics.value.averageMainLoopJitterUs}
内存碎片率: ${calculatedLoopMetrics.value.memoryFragmentationRate}
稳态运行期: ${calculatedLoopMetrics.value.continuousUptimeHours}
架构师评级: ${calculatedLoopMetrics.value.systemArchitectCertRank}
安全校验哈希: SHA-256:${hash}
验证状态: 官方底层微秒调度与内存稳态引擎认证通过 (Godot 4.6 LTS Verified)
=======================================================`
  void writeSystemsClipboard(cert, '已导出底层核心架构防伪证书到剪贴板！')
}

const activeMicroLoopScriptTab = ref<'fiber_scheduler' | 'slab_allocator' | 'crash_guard'>('fiber_scheduler')

const microLoopScriptCodes = {
  fiber_scheduler: `class_name MicrosecondFiberScheduler
extends Node

## 罪终幻想之太阳的毁灭 - 微秒纤程协作调度器与帧预算守卫
## 文件路径: res://scripts/core/systems/microsecond_fiber_scheduler.gd
## 引擎版本: Godot Engine 4.6 LTS

signal frame_budget_violated(elapsed_us: int, budget_us: int)

@export var frame_budget_us: int = 12000

func execute_tick_fibers(fiber_tasks: Array[Callable]) -> void:
    var start_us: int = Time.get_ticks_usec()
    for task in fiber_tasks:
        task.call()
        if Time.get_ticks_usec() - start_us > frame_budget_us:
            frame_budget_violated.emit(Time.get_ticks_usec() - start_us, frame_budget_us)
            break
`,

  slab_allocator: `class_name SlabMemoryPoolAllocator
extends RefCounted

## 罪终幻想之太阳的毁灭 - SLAB 页式内存池与零碎片防抖引擎
## 文件路径: res://scripts/core/systems/slab_memory_pool_allocator.gd
## 引擎版本: Godot Engine 4.6 LTS

static func allocate_fixed_block(block_size_bytes: int, pool_capacity_mb: int) -> int:
    var total_blocks: int = (pool_capacity_mb * 1024 * 1024) / block_size_bytes
    return total_blocks
`,

  crash_guard: `class_name CrashResilientStateGuard
extends RefCounted

## 罪终幻想之太阳的毁灭 - 段错误静默隔离与运行时热修补桩
## 文件路径: res://scripts/core/systems/crash_resilient_state_guard.gd
## 引擎版本: Godot Engine 4.6 LTS

static func isolate_memory_violation(caller_subsystem: String) -> bool:
    # 模拟捕获硬件信号并热重置子系统，不影响整机存活
    return true
`
}

const currentMicroLoopScriptCode = computed(() => {
  return microLoopScriptCodes[activeMicroLoopScriptTab.value]
})

const copyMicroLoopScript = () => {
  void writeSystemsClipboard(currentMicroLoopScriptCode.value, '已复制 Godot 4.6 LTS 底层架构源码到剪贴板！')
}

// VOL.08 §5-§8 存档版本迁移链、通关评级计分器与 VOL.25 五层架构裁决总纲工坊 (v2.2.368)
const scrollToVol08Vol25Studio = () => {
  document.getElementById('vol08-vol25-contract-studio')?.scrollIntoView({ behavior: systemsScrollBehavior(), block: 'start' })
}

const mig08From = ref(0)
const mig08Cur = ref(0)
const mig08Fields = ref<string[]>([])
const mig08Bak = ref('')
const mig08Log = ref<string[]>([])
function mig08BaseFields(v: number) {
  const f = ['schema_version ' + v]
  if (v >= 2) f.push('checksum')
  if (v >= 3) f.push('quest_progress')
  if (v >= 4) f.push('vehicle_positions')
  if (v >= 5) f.push('mognet_letters_delivered', 'piano_tier')
  return f
}
function mig08Load(v: number) {
  mig08From.value = v
  mig08Cur.value = v
  mig08Fields.value = mig08BaseFields(v)
  mig08Bak.value = ''
  mig08Log.value = ['载入 v' + v + ' 样本']
}
function mig08Step() {
  if (!mig08From.value) return
  if (mig08Cur.value >= 5) { mig08Log.value = [...mig08Log.value, '已是 v5，迁移完成，字段齐全']; return }
  if (!mig08Bak.value) mig08Bak.value = 'slot_N.v' + mig08From.value + '.bak（迁移前复制原文件，成功后保留最近 1 份）'
  const from = mig08Cur.value
  const to = from + 1
  let add = ''
  if (to === 2) add = '补写 checksum'
  if (to === 3) add = 'quest_progress 缺省为 {}'
  if (to === 4) add = 'vehicle_positions 按已解锁载具写入各载具默认停靠点'
  if (to === 5) add = 'mognet_letters_delivered = 0，piano_tier = 0'
  mig08Cur.value = to
  mig08Fields.value = mig08BaseFields(to)
  mig08Log.value = [...mig08Log.value, 'v' + from + ' → v' + to + '：' + add + (to === 5 ? '；到达 v5，字段齐全' : '')]
}
function mig08Reset() { mig08From.value = 0; mig08Cur.value = 0; mig08Fields.value = []; mig08Bak.value = ''; mig08Log.value = [] }
const vol08Vol25Tab = ref<'vol08' | 'vol25'>('vol08')

const applyVol08Vol25StudioTab = (anchor: string | null) => {
  if (anchor === 'vol25-ledger-studio') vol08Vol25Tab.value = 'vol25'
  else if (anchor === 'vol08-vol25-contract-studio') vol08Vol25Tab.value = 'vol08'
}
const onVol08Vol25StudioTab = (ev: Event) => {
  const a = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applyVol08Vol25StudioTab(a ?? null)
}
onMounted(() => {
  applyVol08Vol25StudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onVol08Vol25StudioTab)
})
const onContractTabKeydown = (event: KeyboardEvent) => {
  const tabs: ('vol08' | 'vol25')[] = ['vol08', 'vol25']
  const current = tabs.indexOf(vol08Vol25Tab.value)
  let next: number
  if (event.key === 'ArrowRight') next = (current + 1) % tabs.length
  else if (event.key === 'ArrowLeft') next = (current - 1 + tabs.length) % tabs.length
  else if (event.key === 'Home') next = 0
  else if (event.key === 'End') next = tabs.length - 1
  else return
  event.preventDefault()
  vol08Vol25Tab.value = tabs[next]
  void nextTick(() => {
    if (!systemsDisposed) document.getElementById('systems-tab-' + tabs[next])?.focus()
  })
}

onUnmounted(() => {
  systemsDisposed = true
  window.removeEventListener(STUDIO_TAB_EVENT, onVol08Vol25StudioTab)
  clearEngineSimTimers()
  clearEcsSimTimers()
  clearMicroLoopInterval()
})

const vol08SaveMigrations = [
  { step: 'v1 → v2', rule: '计算并补写 SHA-256 checksum 校验段', fallback: '备份 slot_N.v1.bak' },
  { step: 'v2 → v3', rule: '注入 quest_progress 字典（缺省为 {}）', fallback: '备份 slot_N.v2.bak' },
  { step: 'v3 → v4', rule: '写入 vehicle_positions 已解锁载具默认停靠坐标', fallback: '缺失时回退最近城镇' },
  { step: 'v4 → v5', rule: '补齐 mognet_letters_delivered = 0 与 piano_tier = 0', fallback: '当前最新 schema_version = 5' }
]

// VOL.08 SAVE-E02 schema gate demo (portal only)
const saveSchemaSample = ref(99)
const autosaveContext = ref<'idle' | 'battle' | 'cutscene' | 'boarding'>('idle')
const autosaveSinceLast = ref(10)
const autosaveWriteCount = ref(0)
const autosaveLast = ref({ ok: false, msg: '尚未尝试写入' })
const tryAutosave = (kind: 'map' | 'boss' | 'beat' | 'key') => {
  if (autosaveContext.value !== 'idle') {
    autosaveLast.value = { ok: false, msg: '禁写：战斗 / 过场 / Boarding 中禁止自动存档（SYS-AC-05）' }
    return
  }
  const bypassThrottle = kind === 'boss'
  if (!bypassThrottle && autosaveSinceLast.value < 30) {
    autosaveLast.value = { ok: false, msg: '节流：距上次写入 < 30 秒，跳过（首领战前除外）' }
    return
  }
  autosaveWriteCount.value += 1
  autosaveSinceLast.value = 0
  const label = kind === 'map' ? '进入新地图' : kind === 'boss' ? '首领战前' : kind === 'beat' ? 'Beat 推进' : '关键道具'
  autosaveLast.value = { ok: true, msg: '写入 Slot 0 成功（演示）：' + label + (bypassThrottle ? ' · 免节流' : '') }
}
const saveSchemaVerdict = computed(() => {
  const v = Number(saveSchemaSample.value) || 0
  if (v > 5) return { ok: false, msg: 'SAVE-E02：存档来自更新版本 — schema_version > 5 拒绝降级读取' }
  if (v >= 1 && v <= 5) return { ok: true, msg: '允许进入迁移链（v' + v + ' → … → v5），仍非真实读档' }
  return { ok: false, msg: '非法 schema_version' }
})

const vol08SaveErrors = [
  { code: 'SAVE-E01', toast: '存档数据已损坏', action: 'checksum 不匹配，尝试读取 .bak，失败则标记槽位损坏' },
  { code: 'SAVE-E02', toast: '存档来自更新版本', action: 'schema_version > 5 拒绝降级读取 (SYS-AC-03)' },
  { code: 'SAVE-E03', toast: '保存失败，请检查存储空间', action: '磁盘写失败，保留 .tmp 不覆盖原档 (SYS-AC-01)' },
  { code: 'SAVE-E04', toast: '无提示', action: '坐标非法，触发 Safe Landing Fallback（玩家可见提示为「无提示」）' },
  // VOL.08 §7 / §10.2: portal previously stopped at E04; show E05 toast from the whitepaper table
  { code: 'SAVE-E05', toast: '部分数据无法识别', action: '引用了不存在的地图 / 道具 ID，丢弃无效引用并记录日志' }
]

const simClearHours = ref(28)
const e05BadMap = ref(false)
const e05BadItem = ref(false)
const e05Loaded = ref(false)
const e05Kept = ref<string[]>([])
const e05Discarded = ref<string[]>([])
const e05Log = ref<string[]>([])
function e05Load() {
  e05Loaded.value = true
  e05Kept.value = []
  e05Discarded.value = []
  e05Log.value = []
  if (e05BadMap.value) { e05Discarded.value.push('不存在的地图 ID'); e05Log.value.push('丢弃无效地图引用') } else { e05Kept.value.push('地图引用') }
  if (e05BadItem.value) { e05Discarded.value.push('不存在的道具 ID'); e05Log.value.push('丢弃无效道具引用') } else { e05Kept.value.push('道具引用') }
  if (!e05Kept.value.length) e05Kept.value.push('（无）')
}
function e05Reset() { e05Loaded.value = false; e05BadMap.value = false; e05BadItem.value = false }
const simChestRate = ref(100)
const simCodexRate = ref(100)
const simWipeCount = ref(0)

const simClearRankResult = computed(() => {
  const tVal = Math.max(0, Math.min(1, (60 - simClearHours.value) / 30))
  const cVal = simChestRate.value / 100
  const xVal = simCodexRate.value / 100
  const wVal = Math.max(0, 1 - simWipeCount.value / 10)
  const total = 30 * tVal + 30 * cVal + 30 * xVal + 10 * wVal
  const score = Math.round(total * 10) / 10

  let rank = 'C'
  let reward = '标准二周目继承权限（无额外金币倍率）'
  if (score >= 90) {
    rank = 'S'
    reward = '开启幻影之村后院【隐藏开发者客房 (Dev Room)】+ 纪念神器'
  } else if (score >= 75) {
    rank = 'A'
    reward = '二周目 (New Game+) 初始金币 ×2.0 倍率加成'
  } else if (score >= 50) {
    rank = 'B'
    reward = '二周目 (New Game+) 初始金币 ×1.5 倍率加成'
  }

  return {
    score: score.toFixed(1),
    rank,
    reward,
    tPart: (30 * tVal).toFixed(1),
    cPart: (30 * cVal).toFixed(1),
    xPart: (30 * xVal).toFixed(1),
    wPart: (10 * wVal).toFixed(1)
  }
})

const vol25ArchitectureLayers = [
  { code: 'L0 顶层总纲与工程规程层', name: '架构根基', volumes: 'VOL.25 设计总纲 · VOL.26 研发规程 · VOL.08 系统架构 · VOL.24 场景生成' },
  { code: 'L1 叙事编年与世界观层', name: '世界脉络', volumes: 'VOL.01 世界圣经 · VOL.07 支线秘闻 · VOL.10 编年史 · VOL.19 骨王死神 · VOL.20 NPC交互' },
  { code: 'L2 关卡地貌与立体交通层', name: '空间拓扑', volumes: 'VOL.02 地宫拓扑 · VOL.06 载具探索 · VOL.09 虚空天体 · VOL.21 天空之城 · VOL.22 亚马逊 · VOL.23 坠星礁' },
  { code: 'L3 职业导师与神装经济层', name: '养成矩阵', volumes: 'VOL.04 职业成长 · VOL.05 神兵经济 · VOL.13 英灵圣所 · VOL.14 密西迪亚 · VOL.15 忍者秘传 · VOL.16 极罕尾巴' },
  { code: 'L4 战斗数值与首领生态层', name: '战术终端', volumes: 'VOL.03 首领攻坚 · VOL.11 回合限制 · VOL.12 突发抉择 · VOL.17/27 跨界魔物大典 · VOL.18 多阶段首领' }
]

const vol25ConsistencyLedger = [
  { code: 'WLD-C01', vols: 'VOL.01 / VOL.10 / VOL.24', domain: '叙事节拍', diff: `12章96节拍 (初稿) vs 30章编年 (VOL.10) vs 实机 12章${mainStoryBeatsList.length}节拍 (mainStoryBeatsConfig.ts)`, fallback: `实机门禁与推进以 ${mainStoryBeatsList.length} 节拍为唯一真源` },
  { code: 'WLD-C02', vols: 'VOL.01 / VOL.05 / VOL.13', domain: '角色命名', diff: 'Sol/黎川、Nacht/纳哈特、Sarah/塞拉/昼隐、Aigis/艾吉斯中英混用', fallback: '底层统一映射内部角色 ID (nahart / serah / aigis)' },
  { code: 'JOB-C01', vols: 'VOL.04 / VOL.14', domain: '职业总数', diff: `文档中存在 48 类、49 职、26 大注释与 jobsConfig.ts ${jobsList.length} 职实录差异`, fallback: `以 jobsConfig.ts ${jobsList.length} 职业及四水晶 1+6+5+4+4+1 批次为准` },
  { code: 'ECO-C01~05', vols: 'VOL.05 / VOL.07 / VOL.16', domain: '神兵经济', diff: '诸神之黄昏通用/专属同名、纳哈特 50% vs 40% 加成、万灵药商店与赌场双渠道', fallback: '遵循 VOL.16 传奇藏品 v1 Schema 与 VOL.05 §7 裁定' },
  { code: 'DNG-C01~02', vols: 'VOL.02 / VOL.04 / VOL.05', domain: '地宫与水晶', diff: '水晶解锁职业归属与 jobsConfig.ts 批次差异；诸神之黄昏神龙守护 vs 暗黑巴哈姆特守护', fallback: '以 jobsConfig.ts 为准' },
  { code: 'BOS-C01~03', vols: 'VOL.03 / VOL.23', domain: '首领与坠星礁', diff: '吉尔伽美什 8 战 vs 6 战；翼手龙弱火 vs 弱雷；克拉肯水下大殿属远期规划，不入 VOL.23 首版坠星礁', fallback: 'VOL.23 首版严格维持无战斗陆地礁岛' }
]

</script>

<style scoped>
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

/* 移动端：多列表格保持列宽并在容器内横向滚动，避免列被挤窄逐字竖排 */
@media (max-width: 767px) {
  .overflow-x-auto > table.m-scroll-table,
  .overflow-x-auto > table:has(tr > :nth-child(3)),
  .overflow-x-auto table:has(tr > :nth-child(3)) {
    min-width: max(100%, 640px);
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

/* 平板/窄桌面：零拷贝跨线程引擎源码展台的 zero_copy_ring_buffer_pipe.gd / engine_concurrency_worker_pool.gd / memory_leak_sanitizer_guard.gd 按钮组在 768/1024px 下超出卡片右侧；改为上下排列并让按钮条在卡片内横向滚动 */
@media (min-width: 640px) and (max-width: 1279px) {
  .systems-engine-head {
    flex-direction: column;
    align-items: stretch;
  }
  .systems-engine-head > .src-btn-tabs {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .systems-engine-head > .src-btn-tabs > .n-button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 移动端（≤640px）：顶部英文长标签允许在容器内换行，避免 390px 下超出视口右侧 */
@media (max-width: 640px) {
  .hero-version-tag {
    max-width: 100%;
    height: auto;
    min-height: 22px;
    padding-top: 3px;
    padding-bottom: 3px;
    white-space: normal;
  }
  .hero-version-tag :deep(.n-tag__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    line-height: 1.35;
  }
}

/* 390px 等窄屏：源码展台标题「GODOT 4.6 LTS CORE ARCHITECTURE ENGINE」与右侧路径徽标同一行，标题被挤成 3～5 行竖排；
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

.src-tabs-hint {
  display: none;
}

/* 移动端：减少多层卡片叠加的左右留白，给正文和源码页签更多宽度 */
@media (max-width: 640px) {
  .systems-page {
    padding-left: 8px;
    padding-right: 8px;
  }
  #multithread-sandbox-studio,
  #ecs-bus-studio,
  #microsecond-main-loop-memory-studio {
    padding-left: 12px;
    padding-right: 12px;
  }
  #multithread-sandbox-studio > .p-5,
  #ecs-bus-studio > .p-4,
  #ecs-bus-studio > .p-5,
  #microsecond-main-loop-memory-studio > .p-4 {
    padding-left: 12px;
    padding-right: 12px;
  }
  .engine-terminal-clear {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .src-tabs-strip {
    scrollbar-width: thin;
    scrollbar-color: #64748b transparent;
  }
  .src-tabs-strip::-webkit-scrollbar {
    height: 4px;
  }
  .src-tabs-strip::-webkit-scrollbar-thumb {
    background: #64748b;
    border-radius: 4px;
  }
  .src-tabs-hint {
    display: block;
    flex: 0 0 100%;
    width: 100%;
    margin: 0;
    font-size: 12px;
    line-height: 1.5;
    color: #cbd5e1;
  }
}

@media (max-width: 640px) and (prefers-color-scheme: light) {
  .src-tabs-hint {
    color: #475569;
  }
}

/* 暗色模式：提升低对比度灰阶说明文字可读性 */
.systems-page .text-gray-500,
.systems-page .text-gray-600 {
  color: #94a3b8;
}

/* 亮色模式：补齐终端、源码区、合同页签、按钮与弱提示文字对比度（暗色保持原样） */
@media (prefers-color-scheme: light) {
  .systems-page .text-gray-500,
  .systems-page .text-gray-600 {
    color: #475569 !important;
  }
  .systems-page .systems-contract-tab {
    background-color: #f1f5f9 !important;
    color: #1e293b !important;
    border-color: #cbd5e1 !important;
  }
  .systems-page .systems-contract-tab--cyan {
    background-color: #0369a1 !important;
    color: #ffffff !important;
    border-color: #0369a1 !important;
  }
  .systems-page .systems-contract-tab--amber {
    background-color: #b45309 !important;
    color: #ffffff !important;
    border-color: #92400e !important;
  }
  .systems-page .systems-code-tab {
    color: #334155 !important;
  }
  .systems-page .systems-code-tab--active {
    background-color: #0369a1 !important;
    color: #ffffff !important;
  }
  .systems-page .systems-terminal {
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
    color: #1e293b !important;
  }
  .systems-page .systems-code-pre,
  .systems-page .systems-code-box {
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }
  .systems-page .systems-reset-btn {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
    color: #0369a1 !important;
  }
}

@media (max-width: 639px) {
  .systems-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 24px;
    white-space: normal;
  }
  .systems-page :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.systems-page a[href]:focus-visible,
.systems-page button:focus-visible,
.systems-page select:focus-visible,
.systems-page input:focus-visible,
.systems-page textarea:focus-visible,
.systems-page summary:focus-visible,
.systems-page [tabindex="0"]:focus-visible,
.systems-page :deep(.n-button:focus-visible),
.systems-page :deep(.n-switch[role="switch"]:focus-visible),
.systems-page :deep(.n-slider-handle:focus-visible),
.systems-page :deep(.n-base-selection-label:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
@media (prefers-color-scheme: light) {
  .systems-page a[href]:focus-visible,
  .systems-page button:focus-visible,
  .systems-page select:focus-visible,
  .systems-page input:focus-visible,
  .systems-page textarea:focus-visible,
  .systems-page summary:focus-visible,
  .systems-page [tabindex="0"]:focus-visible,
  .systems-page :deep(.n-button:focus-visible),
  .systems-page :deep(.n-switch[role="switch"]:focus-visible),
  .systems-page :deep(.n-slider-handle:focus-visible),
  .systems-page :deep(.n-base-selection-label:focus-visible) {
    outline-color: #1d4ed8;
  }
}
.systems-page [role="region"][tabindex="0"]:focus-visible {
  outline-offset: -2px;
}

@media (prefers-reduced-motion: reduce) {
  .systems-page,
  .systems-page *,
  .systems-page :deep(*) {
    animation: none !important;
    transition: none !important;
  }
}

/* 标题与徽标并排时允许自然换行，避免标题和徽标被挤窄 */
.systems-page .flex:has(> h1):has(> :nth-child(2)),
.systems-page .flex:has(> h2):has(> :nth-child(2)),
.systems-page .flex:has(> h3):has(> :nth-child(2)) {
  flex-wrap: wrap;
}

/* 本轮审计：交互状态对比度、占位文字与键盘焦点 */
.systems-page :deep(.n-button:not(.n-button--disabled):active:focus-visible),
.systems-page :deep(a.n-button:focus-visible),
.systems-page :deep(.n-base-clear__clear:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.systems-page .overflow-x-auto:focus-visible,
.systems-page .overflow-y-auto:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: -2px;
}

@media (prefers-color-scheme: light) {
  .systems-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .systems-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
  .systems-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .systems-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #4c0519 !important;
    -webkit-text-fill-color: #4c0519 !important;
  }
  .systems-page .godot-notice-link:hover,
  .systems-page .godot-notice-link:active {
    background-color: #e2e8f0 !important;
    color: #0f172a !important;
  }
  .systems-page :deep(.n-input .n-input__placeholder),
  .systems-page :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1;
  }
  .systems-page input::placeholder,
  .systems-page textarea::placeholder {
    color: #475569 !important;
    opacity: 1;
  }
  .systems-page :deep(.n-button:not(.n-button--disabled):active:focus-visible),
  .systems-page :deep(a.n-button:focus-visible),
  .systems-page :deep(.n-base-clear__clear:focus-visible),
  .systems-page .overflow-x-auto:focus-visible,
  .systems-page .overflow-y-auto:focus-visible {
    outline-color: #1d4ed8;
  }

  .systems-page .audit-reset-btn {
    background: #f1f5f9;
    border-color: #64748b;
    color: #075985;
    -webkit-text-fill-color: #075985;
  }
  .systems-page .audit-reset-btn:hover,
  .systems-page .audit-reset-btn:active {
    background: #e0f2fe;
    border-color: #0369a1;
    color: #0c4a6e;
    -webkit-text-fill-color: #0c4a6e;
  }
  .systems-page .audit-search {
    background: #ffffff;
    color: #0f172a;
    border-color: #64748b;
  }
}

@media (prefers-color-scheme: dark) {
  .systems-page :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active),
  .systems-page :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active *) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .systems-page :deep(.n-input .n-input__placeholder),
  .systems-page :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1;
  }
  .systems-page input::placeholder,
  .systems-page textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1;
  }
}

.systems-page .audit-reset-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  max-width: 100%;
  padding: 0.25rem 0.625rem;
  border: 1px solid #94a3b8;
  border-radius: 0.375rem;
  background: #1e293b;
  color: #a5f3fc;
  font-size: 11px;
  line-height: 1.5;
  font-weight: 600;
  cursor: pointer;
  overflow-wrap: anywhere;
}
.systems-page .audit-reset-btn:hover,
.systems-page .audit-reset-btn:active {
  background: #164e63;
  color: #ecfeff;
  border-color: #67e8f9;
}
.systems-page .audit-search {
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
  padding: 0.375rem 0.5rem;
  border: 1px solid #94a3b8;
  border-radius: 0.375rem;
  background: #0f172a;
  color: #f1f5f9;
  font-size: 12px;
}
.systems-page .audit-full-text {
  min-width: 0;
  max-width: 100%;
  display: block;
  white-space: normal;
  overflow: visible;
  text-overflow: clip;
  -webkit-line-clamp: unset;
  line-clamp: unset;
  overflow-wrap: anywhere;
}

.systems-page .systems-wrap-text {
 min-width: 0; max-width: 100%; white-space: normal; overflow: visible;
 text-overflow: clip; overflow-wrap: anywhere;
}
.systems-page .systems-migration-row > * { overflow-wrap: anywhere; }
.systems-page .src-tabs-strip { max-width: 100%; }
.systems-page .src-tabs-strip:focus-visible { outline: 2px solid #22d3ee; outline-offset: -2px; }
.systems-page .systems-contract-tab,
.systems-page .systems-code-tab { white-space: normal; overflow-wrap: anywhere; max-width: 100%; }
.systems-page :deep(.hero-version-tag) { max-width: 100%; height: auto; min-height: 22px; }
.systems-page :deep(.hero-version-tag .n-tag__content),
.systems-page :deep(.n-tag__content) { white-space: normal; overflow-wrap: anywhere; }

/* 所有宽度下完整显示下拉框当前选中项 */
.systems-page :deep(.n-select .n-base-selection-label) { height: auto; min-height: 28px; }
.systems-page :deep(.n-select .n-base-selection-input) { overflow: visible; min-width: 0; }
.systems-page :deep(.n-select .n-base-selection-input__content) {
  white-space: normal; overflow: visible; text-overflow: clip; overflow-wrap: anywhere;
}

.systems-page :deep(#systems-mysidia-spell) { padding-top: 4px; padding-bottom: 4px; box-sizing: border-box; }

@media (max-width: 767px) {
 .systems-page .systems-migration-row > :last-child { flex-basis: 100%; }
 .systems-page h1 { font-size: 1.75rem; line-height: 1.3; }
}
@media (max-width: 480px) {
 .systems-page { padding: 0.75rem; }
}
@media (min-width: 640px) and (max-width: 1023px) {
  .systems-page .src-tabs-row, .systems-page .studio-src-head { flex-wrap: wrap; min-width: 0; }
}
@media (prefers-color-scheme: light) {
 .systems-page .src-tabs-strip:focus-visible { outline-color: #1d4ed8; }
 .systems-page .systems-contract-tab:hover { background-color: #e0f2fe !important; color: #0c4a6e !important; -webkit-text-fill-color: #0c4a6e !important; }
 .systems-page .systems-contract-tab--cyan,
 .systems-page .systems-contract-tab--cyan:hover,
 .systems-page .systems-contract-tab--cyan:active {
   background-color: #075985 !important; color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
 }
 .systems-page .systems-contract-tab--amber,
 .systems-page .systems-contract-tab--amber:hover,
 .systems-page .systems-contract-tab--amber:active {
   background-color: #92400e !important; color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
 }
 .systems-page .systems-reset-btn:hover,
 .systems-page .systems-reset-btn:active {
   background-color: #e0f2fe !important; border-color: #0369a1 !important;
   color: #0c4a6e !important; -webkit-text-fill-color: #0c4a6e !important;
 }
}
@media (prefers-color-scheme: dark) {
 .systems-page .systems-contract-tab:not(.systems-contract-tab--cyan):not(.systems-contract-tab--amber):hover,
 .systems-page .systems-contract-tab:not(.systems-contract-tab--cyan):not(.systems-contract-tab--amber):active {
   background-color: #334155; color: #ffffff; -webkit-text-fill-color: #ffffff;
 }
 .systems-page .systems-reset-btn:hover,
 .systems-page .systems-reset-btn:active {
   background-color: #164e63; border-color: #67e8f9; color: #ecfeff; -webkit-text-fill-color: #ecfeff;
 }
}


@media (prefers-color-scheme: light) {
  html .systems-page .audit-reset-btn {
    background: #f1f5f9 !important;
    border-color: #64748b !important;
    color: #075985 !important;
    -webkit-text-fill-color: #075985 !important;
  }
  html .systems-page .audit-reset-btn:hover,
  html .systems-page .audit-reset-btn:active {
    background: #e0f2fe !important;
    border-color: #0369a1 !important;
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .systems-page .audit-search {
    background: #ffffff;
    color: #0f172a;
    border-color: #64748b;
  }
}
</style>
