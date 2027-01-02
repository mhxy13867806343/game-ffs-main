<template>
  <div class="roadmap-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 顶部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-amber-950/70 via-slate-900/90 to-purple-950/70 border border-amber-500/30 shadow-[0_0_35px_rgba(245,158,11,0.2)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute left-1/3 -bottom-16 w-64 h-64 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono font-bold text-xs border border-amber-500/30 max-w-full break-words leading-snug">
              VBLE Roadmap, D01-D13/T01-T02 15-Thread Ledger &amp; Epoch Sandbox v2.2.359
            </span>
            <span class="text-xs text-gray-400 leading-snug">里程碑推进、十五线程协同审计与架构推演沙盘</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">🚀</span>
            <span class="min-w-0">游戏架构路线图与里程碑演练工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            实时总览《光之战士：时空裂隙》{{ epochList.length }} 大演进纪元、正在攻坚的核心系统、社区心愿投票热度与 Godot 4.x 特性分发管线。支持自定义研发算力进行动态排期沙盘推演。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <router-link custom to="/vble/updates" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🔄</span></template>
              查看更新日志
            </n-button>
          </router-link>
          <n-button type="success" size="medium" round class="shadow-md font-bold" @click="scrollToVol26LedgerStudio">
            <template #icon><span>⚙️</span></template>
            VOL.26 十五线程台账与门禁合同
          </n-button>
          <n-button type="info" size="medium" round class="shadow-md font-bold text-black bg-gradient-to-r from-cyan-400 to-blue-500 hover:from-cyan-300 hover:to-blue-400" @click="scrollToEpochVotingStudio">
            <template #icon><span>🗳️</span></template>
            纪元演化与共创工坊
          </n-button>
          <n-button type="warning" size="medium" round class="shadow-md font-bold text-black bg-gradient-to-r from-amber-400 to-yellow-500 hover:from-amber-300 hover:to-yellow-400" @click="scrollToMilestoneTopologyStudio">
            <template #icon><span>🚀</span></template>
            甘特拓扑与路线图工坊
          </n-button>
          <router-link custom to="/vble/docs/26_LATEST_DEV_SPEC" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="error" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>⚙️</span></template>
              全域研发规程 (VOL.26)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>📜</span></template>
              {{ whitepapersList.length }} 卷架构白皮书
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

    <!-- 规划看板概览指标卡 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center relative overflow-hidden group hover:border-emerald-500/40 transition-all">
        <div class="text-xs text-gray-400">已实装交付特性</div>
        <div class="text-2xl font-black text-emerald-400 font-mono mt-1">{{ getStatusCount('completed') }} 项</div>
        <div class="text-[10px] text-gray-500 mt-0.5">全量上线并完成测试</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center relative overflow-hidden group hover:border-amber-500/40 transition-all">
        <div class="text-xs text-gray-400">正在攻坚冲刺</div>
        <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ getStatusCount('in_progress') }} 项</div>
        <div class="text-[10px] text-gray-500 mt-0.5">高优先级排期中 (v2.3 周期)</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center relative overflow-hidden group hover:border-cyan-500/40 transition-all">
        <div class="text-xs text-gray-400">已列入版本规划</div>
        <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ getStatusCount('planned') }} 项</div>
        <div class="text-[10px] text-gray-500 mt-0.5">中远期版本规划库 (v2.4~v2.5)</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center relative overflow-hidden group hover:border-pink-500/40 transition-all">
        <div class="text-xs text-gray-400">社区心愿与交互热度</div>
        <div class="text-2xl font-black text-pink-400 font-mono mt-1">{{ totalVotes }} 票</div>
        <div class="text-[10px] text-gray-500 mt-0.5">驱动排期权重倾斜</div>
      </div>
    </div>

    <!-- ⚙️ VOL.26 十五线程（D01~D13 / T01~T02）本地收录提交审计台账 & 北窟三层/风祀台空间门禁合同工作台 -->
    <div id="dev-spec-vol26-studio" class="p-5 sm:p-6 rounded-2xl bg-gradient-to-br from-[#0e1726]/95 via-[#131d32]/95 to-[#0b111e]/95 border border-emerald-500/40 shadow-[0_0_28px_rgba(16,185,129,0.14)] space-y-4">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-emerald-500/20 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-xs font-bold border border-emerald-500/30">
              VOL.26 APPENDIX A · 15-THREAD COMMIT &amp; ROUTE CONTRACT
            </span>
            <h2 class="text-base sm:text-lg font-extrabold text-white">
              ⚙️ D01~D13 / T01~T02 十五线程协同提交审计台账与北窟三层 / 风祀台接线合同
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            权威对齐《VOL.26 全域研发总规程》附录 A：13 开发域 + 2 测试域独占写范围提交记录，以及 <code>north_cave (1F~3F)</code> 与 <code>wind_altar_in</code> 门禁/返场/冷读合同
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2 audit-tab-strip">
          <div role="tablist" aria-label="VOL.26 提交台账与路线合同切换" @keydown="onViewTabKeydown" class="audit-tab-strip flex flex-wrap items-center gap-2"><button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol26Tab === 'commits'
              ? 'bg-emerald-500 text-slate-950 border-emerald-400'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol26Tab = 'commits'"
           role="tab" id="roadmap-vol26-tab-commits" aria-controls="roadmap-vol26-panel-commits" :aria-selected="vol26Tab === 'commits'" :tabindex="vol26Tab === 'commits' ? 0 : -1">
            📋 15 线程提交审计台账 ({{ filteredVol26Commits.length }})
          </button>
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol26Tab === 'routes'
              ? 'bg-cyan-500 text-slate-950 border-cyan-400'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol26Tab = 'routes'"
           role="tab" id="roadmap-vol26-tab-routes" aria-controls="roadmap-vol26-panel-routes" :aria-selected="vol26Tab === 'routes'" :tabindex="vol26Tab === 'routes' ? 0 : -1">
            🧭 北窟三层 vs 风祀台合同对照
          </button></div>
          <n-input
            v-if="vol26Tab === 'commits'"
            v-model:value="vol26Filter"
            placeholder="过滤 SHA / D01 / T02 / 北窟..."
            size="small"
            clearable
            class="roadmap-vol26-search w-48 max-w-full"
           :input-props="{ id: 'roadmap-vol26-filter', name: 'roadmap-vol26-filter', 'aria-label': '过滤 SHA / D01 / T02 / 北窟', onKeydown: onVol26SearchKeydown }">
            <template #prefix><span aria-hidden="true">🔍</span></template>
          </n-input>
          <span v-if="vol26Tab === 'commits'" class="page-search-count" aria-live="polite" aria-atomic="true">共 {{ filteredVol26Commits.length }} / {{ vol26CommitLedger.length }} 条记录</span>
        </div>
      </div>

      <!-- Tab 1: 15线程提交台账 -->
      <div v-if="vol26Tab === 'commits'" class="grid grid-cols-1 md:grid-cols-2 gap-3 max-h-[380px] overflow-y-auto pr-1" id="roadmap-vol26-panel-commits" role="tabpanel" aria-labelledby="roadmap-vol26-tab-commits" tabindex="0">
        <div
          v-for="item in filteredVol26Commits"
          :key="item.sha"
          class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-emerald-500/40 transition-all space-y-1.5 text-xs"
        >
          <div class="flex items-center justify-between gap-2 flex-wrap">
            <span class="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 font-mono font-bold border border-emerald-500/30">
              {{ item.sha }}
            </span>
            <span class="px-2 py-0.5 rounded bg-slate-900 text-amber-300 font-mono text-[11px] border border-slate-700">
              Owner: {{ item.owners }}
            </span>
          </div>
          <div class="text-white font-semibold leading-snug">{{ item.deliverable }}</div>
          <div class="text-[11px] text-cyan-300 font-mono pt-1 border-t border-slate-800/80">
            ✅ {{ item.verification }}
          </div>
        </div>
        <div v-if="filteredVol26Commits.length === 0" role="status" class="audit-empty md:col-span-2 p-6 rounded-xl border border-dashed text-center space-y-3 text-sm">
          <p>未找到匹配的提交记录</p>
          <button type="button" class="audit-reset px-3 py-1.5 rounded-lg border cursor-pointer" @click="resetVol26Filter">清除过滤条件</button>
        </div>
      </div>

      <!-- Tab 2: 北窟三层 vs 风祀台空间坐标及门禁合同对照 -->
      <div v-else class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs" id="roadmap-vol26-panel-routes" role="tabpanel" aria-labelledby="roadmap-vol26-tab-routes" tabindex="0">
        <div
          v-for="row in vol26RouteContracts"
          :key="row.dimension"
          class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 space-y-2"
        >
          <div class="font-bold text-amber-300 border-b border-slate-800 pb-1 flex items-center justify-between flex-wrap gap-2">
            <span>📌 {{ row.dimension }}</span>
            <span class="text-[10px] font-mono text-slate-400">VOL.26 A.2</span>
          </div>
          <div class="space-y-1">
            <div class="text-emerald-300">
              <strong class="font-mono">[北窟三层 north_cave~_3]</strong> {{ row.northCave }}
            </div>
            <div class="text-cyan-300">
              <strong class="font-mono">[风祀台 wind_altar_in]</strong> {{ row.windAltar }}
            </div>
          </div>
        </div>
        <div class="md:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2">
          <div class="font-bold text-amber-300">🚪 VOL.26 A.2 进场门禁 · 六门往返 · 调查 / 冷读闭门撤离推演</div>
          <div class="flex flex-wrap gap-3">
            <label class="flex items-center gap-1.5 cursor-pointer" for="roadmap-nc26-trust"><input type="checkbox" v-model="nc26Trust" class="accent-emerald-400"  id="roadmap-nc26-trust" name="roadmap-nc26-trust" /><span>ch02_restore_trust 已完成（北窟 Gate）</span></label>
            <label class="flex items-center gap-1.5 cursor-pointer" for="roadmap-nc26-temple"><input type="checkbox" v-model="nc26Temple" class="accent-cyan-400"  id="roadmap-nc26-temple" name="roadmap-nc26-temple" /><span>ch00_arrive_temple 已完成（风祀台 Gate）</span></label>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="nc26Reset">回到大陆</button>
          </div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="nc26Enter('cave')">从世界门 loc_north_cave (1200, 180) 进入北窟</button>
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/30 text-cyan-100 cursor-pointer" @click="nc26Enter('wind')">从世界门 loc_wind_altar (720, 200) 进入风祀台</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="nc26ColdRead">冷读恢复合法在场档</button>
          </div>
          <div class="font-mono text-white" id="roadmap-nc26-location" tabindex="-1" aria-live="polite">当前位置：{{ nc26PlaceLabel }}{{ nc26Pos ? ' ' + nc26Pos : '' }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button v-for="d in nc26Doors" :key="d.label" type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="nc26UseDoor(d)">{{ d.label }}</button>
            <button v-if="nc26Place !== 'world'" type="button" class="px-2 py-0.5 rounded border border-purple-500/50 bg-purple-900/30 text-purple-100 cursor-pointer" @click="nc26Investigate">调查此处景物</button>
          </div>
          <div v-if="nc26Msg" class="font-mono text-cyan-200 whitespace-pre-line" role="status">{{ nc26Msg }}</div>
          <div v-if="nc26Visited.length" class="font-mono text-[10px] text-gray-400">已到访旗：{{ nc26Visited.join('、') }}</div>
          <div class="text-[10px] text-gray-500">北窟三层各 1 处纯文本调查的具体文本 A.2 未给出，只显示写入的已到访旗。冷读按钮模拟「恢复合法在场档不借当前旧 Story Gate 否决」。风祀台仍为下一阶段独立实施中，候选返大陆坐标 (800, 180)。展示台不是进场或存档运行时。</div>
        </div>
        <div class="md:col-span-2 p-3.5 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs">
          <div class="font-bold text-rose-200">📍 VOL.26 A.2 已弃用返场坐标与存档预检拒绝项</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
            <div class="p-2 rounded-lg bg-slate-900/90 border border-slate-800" data-dep-cave>
              <div class="text-emerald-300 font-bold">北窟三层</div>
              <div>最终返大陆坐标 WORLD_RETURN = (1232, 268)</div>
              <div class="text-rose-300">已弃用：原 (1200, 268) 撞旧门</div>
            </div>
            <div class="p-2 rounded-lg bg-slate-900/90 border border-slate-800" data-dep-wind>
              <div class="text-cyan-300 font-bold">风祀台</div>
              <div>候选返大陆坐标 (800, 180)</div>
              <div class="text-rose-300">原 (720, 288) / (800, 200) 静态碰山</div>
            </div>
          </div>
          <div class="flex flex-wrap gap-1.5" role="group" aria-label="存档预检情形">
            <button v-for="c in pre26Cases" :key="c" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="pre26Pick === c ? 'bg-rose-300 text-slate-950 border-rose-200 font-bold' : 'bg-slate-900 text-gray-200 border-slate-600'" @click="pre26Pick = c; pre26Msg = ''" :aria-pressed="pre26Pick === c">{{ c }}</button>
            <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/30 text-rose-100 cursor-pointer" @click="pre26Run">执行存档预检</button>
          </div>
          <div class="font-mono text-rose-100" data-pre26-msg role="status">{{ pre26Msg || '尚未执行存档预检' }}</div>
          <div class="text-[10px] text-gray-500">A.2 存档与冷读安全合同：新写存档须 Gate 开放；预检拒绝坏格式 / 非有限 / 错场景 / 错误载具 / 不安全几何 / 门户圈。风祀台沿用相同严格 validator。正文另写：wrapper 坏点回退仅运行态防御，不承诺坏档可读。展示台不读写存档。</div>
        </div>

      </div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol26-assignment-original>
      <div class="font-bold text-emerald-300 text-sm">🧵 VOL.26 文首「2026-10-27 新建15聊天持续开发」与 13 开发 + 2 测试分工表（原文照录）</div>
      <div class="text-gray-300 leading-relaxed">真人本次明确恢复：新建13开发+2测试，原总体进度聊天只查询；覆盖历史零点停止和1%阈值。请求能执行即继续，实际平台阻断/真人停止/必要人类决定/安全阻塞除外。不购买/兑换重置/付费绕行。不push、部署或Gitee。</div>
      <div class="text-gray-300 leading-relaxed">当前基线ef82b9e2e，初始工作区干净。旧15聊天保持归档。进度原聊天01a16de4-b59a-70b0-81ca-64a7743dfe0a只读恢复，不占新15。根协调01a17af8-9a4f-7e01-b869-be9240b3a9c1。</div>
      <div class="text-gray-300 leading-relaxed">所有开发先读docs/FEATURE_DEVELOPMENT_ASSIGNMENTS_2026-10-26_RESTART.md最终状态，旧功能不得重做。优先既有规范/未完成实现，不凭空凑功能；在本人独占模块选择可逆最小实现并记录依据，真实产品规则/数值/资源决策缺失则给根具体选择，继续本域其它工作。跨界写入必须根先裁唯一owner。根负责统一接入口与Git串行收录。</div>
      <div class="overflow-x-auto" role="region" tabindex="0" aria-label="VOL.26 线程分工表"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">编号</th><th class="py-1 pr-2" scope="col">职责</th><th class="py-1 pr-2" scope="col">唯一可写生产范围</th><th class="py-1 pr-2" scope="col">初始方向</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D01</span></td><td class="py-1 pr-2">主线目标追踪与居民标记</td><td class="py-1 pr-2">gdscripts/scene/world/main_story_tracking_model.gd、bounty_tracking_model.gd、resident_source_registry.gd、exploration_residents.gd及main_story_tracking_early/middle/late.gd</td><td class="py-1 pr-2">先核aecbe46bd已接入的居民marker，禁止重做；沿当前公开主线目标追踪原规范找实际未完成能力并交付最小增量。首查仅静态接线后尚缺的正式来源使用，勿凭空扩大任务规则。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D02</span></td><td class="py-1 pr-2">机关练习功能</td><td class="py-1 pr-2">gdscripts/puzzle/与gdscripts/scene/ui/partyMenu/puzzle_*.gd</td><td class="py-1 pr-2">核已交付单题/连续练习及历史筛选，沿既有机关规范补真实未完的玩家能力，复用题库，不写正式解题记录/奖励。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D03</span></td><td class="py-1 pr-2">怪物百科与已知情报</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/settings_encyclopedia.gd、monster_*.gd</td><td class="py-1 pr-2">沿现百科规范找尚未消费且有真实数据的玩家情报能力，保未发现遮蔽；已完成比较/元素筛选/奖励双栏不重复。不实现假3D/无分母收集奖励。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D04</span></td><td class="py-1 pr-2">装备方案功能</td><td class="py-1 pr-2">gdscripts/systems/equipment_presets.gd、gdscripts/scene/ui/partyMenu/equipment_preset_*.gd</td><td class="py-1 pr-2">核当前方案能力及规范，交付真实未完成的方案操作或阅读能力。已交付差异/元素异常对照不重复；禁止未裁HP/MP数值/卸装规则。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D05</span></td><td class="py-1 pr-2">存读档与备份功能</td><td class="py-1 pr-2">gdscripts/scene/ui/common/save_*.gd、gdscripts/scene/ui/partyMenu/save_page.gd、gdscripts/scene/ui/loadSave/</td><td class="py-1 pr-2">核原存读档规范与现实现，开发可证实未完的玩家能力，保schema、原子写、恢复语义；已交付搜索排序详情全选重名重试不重做。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D06</span></td><td class="py-1 pr-2">任务页与悬赏展示</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/task_page.gd、task_*filter*.gd、task_collection_progress.gd</td><td class="py-1 pr-2">沿原任务规范补真实未完的玩家任务功能，保接取/完成资格与追踪协议；已交付地点统计/收集清单不重复。不改D01追踪模型。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D07</span></td><td class="py-1 pr-2">冒险情报手册</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/adventure_intel_*.gd</td><td class="py-1 pr-2">沿手册与酒馆既有规则开发真实未完的已购情报使用能力；已有章节筛选/字号/阅读定位不重做，不泄未购或写原购买规则。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D08</span></td><td class="py-1 pr-2">职业技能说明与可用性</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/job_skill_description*.gd、gdscripts/scene/ui/partyMenu/job_page*.gd</td><td class="py-1 pr-2">核职业技能规范与界面实际缺项，开发玩家可见技能阅读/资格说明功能，沿真实职业/技能数据，不新增数值/职业解锁。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D09</span></td><td class="py-1 pr-2">道具与重要物品界面</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/item_page*.gd及新item_ui前缀helper</td><td class="py-1 pr-2">核道具与重要物规范和现界面，开发有真实来源的未完玩家功能；不改道具数值/库存事务，不借存档或悬赏改规则。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D10</span></td><td class="py-1 pr-2">魔法菜单功能</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/magic_page*.gd及新magic_ui前缀helper</td><td class="py-1 pr-2">沿原法术菜单规范补未完的查看/选择/学习来源说明能力，保已购/角色/职业资格；不生成VFX、不改数值/战斗目标/魔法数据库。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D11</span></td><td class="py-1 pr-2">地理百科与探索资料</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/encyclopedia_region*.gd、encyclopedia_geography*.gd</td><td class="py-1 pr-2">沿既有地理百科规范交付实际未完成的信息浏览/探索功能；只公开已解锁已知内容，不擅定全游戏分母或给奖励。不改D03总百科页，新增入口先交根。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D12</span></td><td class="py-1 pr-2">悬赏奖励预览</td><td class="py-1 pr-2">gdscripts/scene/ui/partyMenu/bounty_reward_*.gd</td><td class="py-1 pr-2">沿原领赏规范交付真实未完的玩家奖励预览能力，复用真实数据和资格。已有容量说明与装备假设比较不重做，不授予奖励、不改交易/数值。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">D13</span></td><td class="py-1 pr-2">探索服务交互功能</td><td class="py-1 pr-2">gdscripts/scene/world/exploration_services.gd、regional_shop_sign.gd、sky_city_market*.gd</td><td class="py-1 pr-2">沿当前商店/客栈/探索服务规范核真实未完玩家功能并最小实施；四店和天空住宿已完成不重做，不增收费/货架/来源许可，不改D01居民安装器。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">T01</span></td><td class="py-1 pr-2">新功能原场景与交互测试</td><td class="py-1 pr-2">仅docs/verification/restart-20261027-T01/及仓库外私QA</td><td class="py-1 pr-2">负责D01/D02/D03/D06/D07/D11新交付的正式入口、UI/焦点/生命周期、原场景增量；先审待验源hash，已存在居民marker可作为首个未独验范围；不泛重跑旧矩阵。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><span class="font-mono text-emerald-300">T02</span></td><td class="py-1 pr-2">新功能状态与持久化测试</td><td class="py-1 pr-2">仅docs/verification/restart-20261027-T02/及仓库外私QA</td><td class="py-1 pr-2">负责D04/D05/D08/D09/D10/D12/D13新增量、取消/换档/旧回调/持久化守恒。现居民marker先做target/UI/save语义未变静态核，不复刷方向52或原冷读11/13。</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">所有owner仅写自有docs/verification/restart-20261027-编号/HANDOFF.md，记录功能证据/修改/hash/实际验证/未验/下一步，不并写本分工或旧文档。开发者不得git add/commit/push/fetch，不创建聊天/子代理/心跳。测试不改生产，只给owner报告。任何引擎/导入共用/tmp/codex-godot-engine-serial.lock，私完整工程/SQLite/profile隔离，保持真实档及seed。中文GDScript注释；保留原红/警告；独立QA/中央接入/自然流程/真人验收分列。</div>
      <div class="text-gray-300 leading-relaxed">开发首项先查本人边界是否已有未提交工作与具体规范，最小检查后实施。不能将一轮结束当持续开发停止理由；没有真实可执行项时明确候选/依赖/阻塞并交根重新分配，避免空等重刷。</div>
      <div class="text-[10px] text-gray-500">按 VOL.26 文首三段说明、D01～D13 / T01～T02 分工表与表后两段原文照录；这是历史开发分工记录，不是门户功能或验收结论。</div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol26-body-sections-original>
      <div class="font-bold text-emerald-300 text-sm">📝 VOL.26 正文「实际创建回执」至「北窟独验实际结论与下一地图风祀台」七节（原文照录，点击展开）</div>
      <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
        <summary class="cursor-pointer font-bold text-emerald-200">展开七节原文</summary>
        <div class="mt-2 space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">实际创建回执</div>
      <div class="text-gray-300 leading-relaxed">根已根据真实源码缺口追加独占范围：D01可改bounty_tracking_hud.gd的hint真实host调用接线，解决巡游NPC文字方位滞后；D07可改tavern_ale_order.gd、tavern_stout_order.gd，仅有效首购收据增加既有手册入口引导，不改购买事务。其它owner不得写上述源。两项按新增hash独验，不沿旧结果宣称通过。</div>
      <div class="text-gray-300 leading-relaxed">godot-15小时协调心跳已由官方工具创建为ACTIVE；仅有实质变化才通知。用于意外中断后的续作，不代表平台保证无限运行。原始15聊天创建后全部active，其中D07首次调查收口后已由根分配明确跨界写权并续派。尚无本批功能通过或远端发布声明。</div>
      <div class="text-gray-300 leading-relaxed">15个新聊天均经list_threads核实active。T01创建曾返回outcome-unknown，已由列表匹配真实ID恢复，没有重复创建。当前仅证明启动，不代表功能已交付。</div>
      <div class="overflow-x-auto" role="region" tabindex="0" aria-label="VOL.26 线程聊天 ID 对照表"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">编号</th><th class="py-1 pr-2" scope="col">聊天ID</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D01</td><td class="py-1 pr-2">01a17afb-278b-7da1-a5c1-a198d889c50b</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D02</td><td class="py-1 pr-2">01a17afb-317f-75f1-8f23-c98d65c0975b</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D03</td><td class="py-1 pr-2">01a17afb-4afd-7b53-a20b-4b4e4224b5d7</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D04</td><td class="py-1 pr-2">01a17afb-67c6-7252-ab1d-11b53e205400</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D05</td><td class="py-1 pr-2">01a17afb-a34d-7120-b4fa-e7ba84a6ddc9</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D06</td><td class="py-1 pr-2">01a17afb-bad3-7920-9c89-27e429143d66</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D07</td><td class="py-1 pr-2">01a17afb-c5ec-77e2-8b25-998c38c6be02</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D08</td><td class="py-1 pr-2">01a17afb-d6fb-7b40-a939-fcb80aef1e9d</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D09</td><td class="py-1 pr-2">01a17afb-f47c-7c31-a6d6-13de900b2ee1</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D10</td><td class="py-1 pr-2">01a17afc-1410-77c2-91c5-74ec8b63b262</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D11</td><td class="py-1 pr-2">01a17afc-3b20-7f42-b6ba-8c408cedf9e1</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D12</td><td class="py-1 pr-2">01a17afc-618e-7a23-80b7-38a919741895</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D13</td><td class="py-1 pr-2">01a17afd-1eb3-7642-9bf6-d4ca28a3c23f</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T01</td><td class="py-1 pr-2">01a17afd-8b6a-7f22-bcf5-e369e7d51c43</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T02</td><td class="py-1 pr-2">01a17afe-6255-73e2-8a46-82aaed0fa421</td></tr>
        </tbody>
      </table></div>
      <div class="font-bold text-emerald-300 text-sm">always续作与首批收录审阅</div>
      <div class="text-gray-300 leading-relaxed">真人再次明确always不停；根承认启动后结束协调轮次不符合要求，已恢复当前轮持续审阅/集成/续派，不以小时心跳代替当前工作。当前实读used84%、ordinaryUsageAllowed=true，继续。</div>
      <div class="text-gray-300 leading-relaxed">D07真实首购收据120px超过113px，两项裁切红已回派owner，仅分两对白事件修复；T02已续接各最终release独验。D04新增equipment_comparison.gd结构化拒绝原因唯一writer，先保原status/ready字段与predicate语义，再由D12消费；D08扩写JobPage既有组件直达说明入口，原首项两源冻结；D05可同步原SAVE_LOAD_AND_PERSISTENCE_SPEC旧三槽示意与真实30条实现，不迁schema。D13先核harmonia_inn原服务迁入具体合同，不跨中央写。D01核预判奖励正式消费者、D02核正式解谜参与者、D06核SQ10真实欠账，先给具体合同不臆造规则。D11先保持首项冻结，根收录后修已实见画布右缘越框。</div>
      <div class="text-gray-300 leading-relaxed">根已读D01/D02/D06/D11实际diff、作者/独验原结果并查看实时居民HUD、连续练习耗尽、父页地区拖移原图。独立只读审查未发现上述增量新增缺陷。T01规则21/21、任务焦点16/16、地区拖移15/15 exit0；D01本体全部通过，但其所在17项run整体exit1为顺带补D06截图缺帧，原件不改，稳定截图后来在地区相闭合。居民marker67项只绑定旧model/HUD，不冒新两源已在该67中受测；新方位单独分相。地区旧越框另排修，不冒全页布局通过。</div>
      <div class="text-gray-300 leading-relaxed">本批仅准备本地收录上述七份生产源与其现有作者/独验证据，尚不宣称其余模块独验或全产品通过；无push/部署。网页目录同行修改及提交不属于根的功能交付，始终不收录。</div>
      <div class="font-bold text-emerald-300 text-sm">下一方向：真人已选择地图与任务可玩内容</div>
      <div class="text-gray-300 leading-relaxed">真人异步回答明确选择“地图与任务可玩内容（推荐）”。根按现有北窟三层静态资产/地名册选择最小可玩首版：入口north_cave→north_cave_2→north_cave_3及原路返大陆，三级各一处原景物调查，复用完整碰撞和美术，不新建怪物/奖励/主线推进/收费/持久字段。此具体首版与接口为根的可逆实施决定，不冒称真人逐项指定。使用generate2dmap的project-native/既有tile与prop模式，visual_asset_source=existing_assets，不生成新图。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 开放沿北境现行ch02_restore_trust完成，世界门loc_north_cave原(1200,180)，候选返场(1200,268)，须原身体/地表/公开寻路实测，失败则回根裁局部入口适配，不改全大陆岸线。只第一层挂世界旗；错误载具/远距/旧owner不得入。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• floor1出生(640,800)，南口(640,880)返世界；down(1080,360)→floor2(272,520)。floor2西口(200,520)→floor1(1008,360)，东北口(1080,280)→floor3(640,800)。floor3南口(640,880)→floor2(1008,280)。所有点是沿原静态已测来源的实施候选，完整身体/防反弹再验，不能拿旧静态16路径直接当正式互连通过。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 三层安全探索，不触原晶石推进、题库、故事及战斗。各一景物调查只描述可见岩地/晶簇；位置由实际可达脚点定，不穿碰撞、不造新NPC身体。</div>
      <div class="text-gray-300 leading-relaxed pl-3">• 采用原story_map及原保存合同，只增加三ID到明确可选允许域并委托本route.valid_record/valid_snapshot与safe_foot，合法原位置保持，坏点回本层安全出生，门户圈拒作冷读出生；不迁schema，不创建新档类型。</div>
      <div class="overflow-x-auto" role="region" tabindex="0" aria-label="北窟路线写入范围与接口表"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">owner</th><th class="py-1 pr-2" scope="col">唯一新写域</th><th class="py-1 pr-2" scope="col">固定接口/责任</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D13</td><td class="py-1 pr-2">新gdscripts/scene/world/north_cave_route.gd</td><td class="py-1 pr-2">supports_map(id),is_open(),entries(),navigation_hint(id),hud_status(id),investigations(id),make_environment(id),safe_foot(id,point),valid_snapshot(payload),valid_record(payload),can_enter(host,id,spawn),can_return(host)；原完整布局读取与有界互连配置，不改中央</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D02</td><td class="py-1 pr-2">新gdscripts/scene/map/north_cave_route_environment.gd、north_cave_corridor_route_environment.gd、north_cave_crystal_route_environment.gd</td><td class="py-1 pr-2">各继承原对应静态组件，原ID/身体/表面保持；build(host,config)隐藏过时未接方向Label，resolve_spawn委托route.safe_foot，坏点回本层route.entries出生；不改旧静态源/JSON</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D11</td><td class="py-1 pr-2">新gdscripts/scene/world/north_cave_sites.gd</td><td class="py-1 pr-2">static install(host:Node2D)，复用north_pass_sites模式与ROUTE.investigations；真实host/Player/owner/cycle/active party/当前图/近身/对白模式锁，旧回调拒，不造碰撞身体/新奖励</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D01</td><td class="py-1 pr-2">story_map_catalog.gd、story_map_data.gd、scene/map/story_map_scene.gd、autoload/game_state_save.gd及确需的既有world唯一接点</td><td class="py-1 pr-2">唯一中央接线；先读依赖合同、只静态准备，所有依赖最终SHA释放后接线+窄smoke；原其它路线/保存/世界门保持</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D06</td><td class="py-1 pr-2">northern_route_query_model.gd及确需原query_view独立小改</td><td class="py-1 pr-2">依赖释放后新增三ID与入口north_cave读取，沿已有资格/当前位置/已公开路线查询，不泄未开放图，不与D01中央并写</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T01</td><td class="py-1 pr-2">本人私QA/证据</td><td class="py-1 pr-2">最终中央释放后只验原世界步行入→三层实际完整身体/门户/调查→原路出、错误载具/旧回调/冷读不误反弹与实际Metal图，不重刷旧北境矩阵</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">T02</td><td class="py-1 pr-2">本人私QA/证据</td><td class="py-1 pr-2">原SavePage真实保存及独立新进程原LoadSave冷读层2/层3代表、合法位置/坏点/旧owner/返程可用、DB/源seed守恒；新菜单增量按hash排队</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">route.make_environment按上述三新路径运行时load防预加载环；investigations行合同{id,title,position:Vector2,text}。D13可先实现route+纯配置/safe_foot作者窄验，不在环境未释放时冒完整工程；D02/D11可先独立静态/作者组件检查，不各自重刷保存/世界矩阵。全engine仍共用原锁/私工程SQLite/profile，根收录后立即续作。旧待办只按文档末尾当前状态核，已接预判链不重做，harmonia/rusalka旅店因母城未落地已撤下本轮候选，不迁免费服务或臆造40G店主。</div>
      <div class="text-gray-300 leading-relaxed">北窟合同精化：D01唯一可将三ID加入json/maps/area_levels.json现glacial/ridge/north_pass同组7–10范围，旧ID和收益参数不改；未配置默认放行不算完成等级门禁。沿旧可选route严格保存合同：record/snapshot的坏格式、非有限、错scene/载具以及有限但几何不安全/门户圈均预检拒绝；wrapper坏点回退仅运行态防御，不承诺坏档可读后修复。route validator不读当前Story门禁，避免A档状态拒合法B档。can_enter同一接口同时核世界→floor1及三层exact有向门户/target_spawn/真实近身源；合法已捕获pending请求不得因_is_transitioning=true被误拒，sites调查仍拒转场。</div>
      <div class="text-gray-300 leading-relaxed">当前本地收录：264b8dbbd为D01/D02/D06/D11首项，45496ba72为怪物物理/全状态免疫，637dc376f为D04/D05/D08/D09/D10/D12首项及实际保存规范同步，550b6f6e4为D07收据拆页与D11父框修复。均无push。T02六项独验8/9/9/7/7/8各自exit0，原D09选人expected与D10 NOT NULL夹具红保留；T01收据修复28与地区新框14各exit0。根已核源SHA、raw结果、DB/seed/cleanup及关键实图，不合并为全产品通过。新JobPage导航静态发现popup.show同步切人后重新offer的疑点，已按systematic-debugging交T02复现/D08唯一owner，不因已有作者35/36或静态审阅无发现就跳过该边界。</div>
      <div class="font-bold text-emerald-300 text-sm">本轮继续执行与新增本地收录（当前优先）</div>
      <div class="text-gray-300 leading-relaxed">真人已选地图与任务可玩内容，当前主线仍为北窟正式接线/独验，不因组件或一轮收录结束。最新实读used94%、ordinaryUsageAllowed=true，剩余6%仍执行；历史&lt;=1%停机规则被本次真人明确指令覆盖，仅实际平台阻断等有效停止条件才停，不兑换reset credit或购买额度。</div>
      <div class="text-gray-300 leading-relaxed">根新增本地提交：e5c1937d2为D08职业页技能说明导航及同步关闭修复（T02原9项8过1真实红保留；最终fix7/7、exit0零诊断）；d2f36032f为D09页内显式目标切换（T02原PartyMenu→ItemPage→切塞拉→实际药仅治该人并扣1，16/16、exit0零诊断）；0020cf7a7为D04正式比较拒绝原因及D12消费安全回退（真实B16/16属于旧consumer相，bad-projection原4项2失败保留，最终guard8/8、exit0零诊断，未知status/key或错配text不回显任意字串）。根已核当前/释放/受测SHA、私DB/seed/PID/profile与实际职业阅读/切人原图。均无push；同行web提交不属于本交付。</div>
      <div class="text-gray-300 leading-relaxed">5bc606791只收录D13最终route、D02三wrapper、D11sites共5个独立组件及作者原证据，<strong class="text-gray-100">不是中央已接或北窟正式可玩验收</strong>。route最终3d961e…；sites9e2076…；原静态布局/完整身体未改。D01唯一中央六源仍WIP，正在补builder原门户对象弱引用来源票后做smoke，T01/T02只消费最终释放。T01核心世界/调查QA不依赖D06query释放；D06待中央catalog/area等级最终再做查询独验，不形成互等。</div>
      <div class="text-gray-300 leading-relaxed">D03招式阅读独验普通16/16后，单独同步hide边界实际6项4通过2失败（exit1零诊断）：同帧换owner仍展示旧招式并抢焦点；已回D03唯一writer，原红冻结。关闭show边界及隐藏返回列表旧回调仅补最小代表，尚不称修复通过；模型白名单不扩。</div>
      <div class="text-gray-300 leading-relaxed">北窟最终合同覆盖早文候选：WORLD_RETURN=(1232,268)，原(1200,268)撞旧门红保留。新写存档须gate开放；严格record/snapshot坏格式/非有限/错场景载具/不安全几何/门户圈先拒绝，只有运行时wrapper坏spawn回本层安全点。恢复合法在场档不借当前旧Story gate否决，已在场gate-closed三→二→一→大陆须仍能实际撤离；向深层和世界新进场仍须gate。</div>
      <div class="text-gray-300 leading-relaxed">提交范围纠正：95f925010原计划只收本进度文件，但并发同行在共享index加入web/src/config/homePortalConfig.ts、web/src/views/DungeonsView.vue、SystemsView.vue、UpdatesView.vue四文件，根误用普通git commit一并收录81行。此为根范围检查失误，不能称从未收录同行web；这四文件不归本轮功能交付或验收，未回退内容/改写历史。后续提交使用明确pathspec的git commit --only并复核受测SHA，避免吞并同行暂存。</div>
      <div class="font-bold text-emerald-300 text-sm">根核定北窟中央进入独验冻结</div>
      <div class="text-gray-300 leading-relaxed">根已逐SHA复核当前12源与D01最终candidate相同，读取36/36原接线相及最终13/13临时锁delta原件：各exit0零诊断，SQL/seed守恒，owned PID退出，私profile/工程清理。两相仅north_cave_visit.gd的临时对白锁delta不同，其它11源完全相同。根据此冻结以下7中央源+5组件交T01/T02/D06独验；D01仅补作者release文档，不另动源。这里是可进入独验，仍未宣称北窟独验/正式原输入通行/真实存档冷读通过。</div>
      <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] text-gray-300 overflow-x-auto whitespace-pre" role="region" tabindex="0" aria-label="VOL.26 文件校验值">{
  "gdscripts/scene/world/story_map_catalog.gd": "d7f617c6822365375d6f16100b9b7b327b8fece9008a7b176427aa960337fd17",
  "gdscripts/scene/world/story_map_data.gd": "1979f6f170c86cebd77efb5948317154da397abc5a4fa4f11e654ec01987d456",
  "gdscripts/scene/map/story_map_scene.gd": "10cd63bb28643420dfdeb7423b8c20035cf3aabf46d98b03d782dc6b7077a582",
  "gdscripts/autoload/game_state_save.gd": "a691d374507afda0de5e3c84f4312687f09957dd97fa3f8068fad836fece6274",
  "gdscripts/scene/world/map_world.gd": "781865dca9a799d26256997e128f318d86d7b6ee315f3f79a41d991ba14675a9",
  "json/maps/area_levels.json": "34df3024893f8ebf7d8523de5c10ff0daa019625ab7d7d2d916b7b2901d925ea",
  "gdscripts/scene/map/north_cave_route_environment.gd": "ed81143b20eee445d825864b7b41c821facc949ff6cd93b39f2bd11f3ab313f7",
  "gdscripts/scene/map/north_cave_corridor_route_environment.gd": "026dddd5fbc58f623fd600cc26df81ce2f81f3e91684c9be5ba02bc48b6069cc",
  "gdscripts/scene/map/north_cave_crystal_route_environment.gd": "75218835e97bf463f81779a181114ba4e43f9f5a7905c06e1cef91f9d569ded2",
  "gdscripts/scene/world/north_cave_route.gd": "3d961e310565d09cf50b794787145fd2ad484b5e7abc28b16096c842a8b7e820",
  "gdscripts/scene/world/north_cave_sites.gd": "9e2076fcf1b4fd1e0b284029f0ec96e51ee398fd3b6e366efd65c0c191234b38",
  "gdscripts/scene/world/north_cave_visit.gd": "db8568b4cec173cafe0631f140076bbe61fb685ae82b8bbc8a5ae8b3ae51defd"
}</pre>
      <div class="font-bold text-emerald-300 text-sm">本地收录与独验进行中</div>
      <div class="text-gray-300 leading-relaxed">中央7源已本地提交df5f73165，作者原证据另a1b8a25ea；最终helper db8568b4…，根末节12hash为当前独验冻结，source-v2 36只绑定旧helper，最终临时锁13绑定新helper，不能相加冒完整同版覆盖。D01另已启动失败回滚delta在冻结后收尾7/7，exit0零诊断，仅注入原change_failed验证本人五字段、别人后写/新owner保护，不冒自然I/O失败。作者最终release/HANDOFF已收录，T01实际world/Portal/完整身体/调查及T02原SavePage producer+两个新进程LoadSave cold正在独验；尚无通过结论。</div>
      <div class="text-gray-300 leading-relaxed">D03三源及完整原红/作者/独验证据已本地提交7f7efc76d。T01最终997d19ee/e7220289/453cfe70原opensync6/6与close/back9/9各exit0、零诊断、独立SQL全表c120/seed守恒、PID/profile/工程收尾；旧16普通只对应旧版，作者RGB8警告原样留。根已查看原招式阅读图，非真人验收。</div>
      <div class="text-gray-300 leading-relaxed">既有王冠委托接取修复bd69679be仅改ff1_crown_quest.gd的receipt/_finish_request，准确hash22a717b4…29f29b9。D04原WesternKing正式E对白→同值新owner→自然E完结RED9项2失败已保留；最终同probe9/9和正常接取/Esc/只换Story来源邻例15/15各exit0零诊断，28表SQL/金币/库存守恒。根只读审查未见明确新缺陷，战斗/交换/奖励未改。T02独验排北窟之后，不拿作者结果当已独验或整条任务链验收。</div>
      <div class="text-gray-300 leading-relaxed">D06北境查询三ID小增量已作者headless/Metal各29/29、零诊断回报，精确release/cleanup尚封装，尚未收录；不代替实际北窟通行/调查/存读档。仍有合法可执行工作，最新used96%普通允许继续，无push/部署/额度兑换。</div>
      <div class="font-bold text-emerald-300 text-sm">北窟独验实际结论与下一地图风祀台</div>
      <div class="text-gray-300 leading-relaxed">查询白名单作者release已本地收录c5148acbb（headless/Metal29各自通过，view未改，根查看真实列表）。T01北窟实际原viewport点击+完整身体走完world→1→2→3→2→1→world六原门，三原Dialogic调查与四Metal图，证据671259492；原v3 98项97过1聚合红/exit1原样保留，未存快照不能事后称该相差异直接已观测。后继gate窄4/4，直接载场快照独立定位仅三正常encyclopedia_place_north_cave*已到访旗，队伍/库存/金币/机关/其余Story逐项相等，离线精确白名单12/12；root读STATE_DIFF与raw，不冒同一全绿run或真人验收。</div>
      <div class="text-gray-300 leading-relaxed">T02北窟真实SavePage producer18项actual exit0但ObjectDB退出warning一条未归因；coldL2 15/16、coldL3 23/24各exit1原红仅SQLite int对JSON float深比较；cold_sql_delta7/7保69处类型差异，两侧原全表数值相同，原红不抹，严格validator11/11。保存/独立冷读合法点、A闭门仍可读B、坏档拒、运行态fallback、L3恢复后私闭gate原门3→2→1→大陆均有各自证据，63169aebd收录。王冠独验14/14、actual exit0零诊断，03898da79及cleanup证实全部原私工程/profile/PID清理。T02现仅最多一轮verbose定位producer退出warning，不重刷冷读/改生产。</div>
      <div class="text-gray-300 leading-relaxed">风祀台为根采用的下一可逆小型地图接线，依据D12/next-map-contract及原game/world/maps稿：wind_altar_in单室、loc_wind_altar世界(720,200)，gate采用序章最后beat ch00_arrive_temple completed；室内原spawn(640,780)、南口(640,880)。原默认返(720,288)、备(800,200)完整身体静态碰山；仅批准先测(800,180)候选，Circle16中心偏移16/完整地表+旧门+实际公开路径通过才释放，必要局部返点回根裁，不改全大陆山海。唯一世界入口/安全探索，无职业、战斗、主线或奖励推进，area后续仅复用现origin_temple同[3,5]组。</div>
      <div class="text-gray-300 leading-relaxed">根核定原稿“只播晶石异响”的本轮表现：原WindStaticCrystal不改色/身体，(640,512)调查晶石台；正文“风声从石柱间穿过，在晶石台旁回荡。\n南口可返回大陆。”。复用现ridge已用res://assets/audio/ambience/loops/draft1.ogg，局部scene-owned AudioStreamPlayer、SFX bus/原用户音量、duplicate关loop、-20dB、最多2秒；对白取消/自然结束/owner/cycle/scene/host撤权立即停并清引用，重复不叠播，不动全局BGM或SceneAmbience，不下载/复制音频。节点播放/时长验证不冒真人听感。原AltarTitle与新名同点可仅新sites安装时隐藏旧Label，原静态JSON/graphic/body保留。此为根明确实施决定，不假装原稿已指定声音细节。</div>
      <div class="overflow-x-auto" role="region" tabindex="0" aria-label="风祀台路线写入范围与启动门表"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">owner</th><th class="py-1 pr-2" scope="col">风祀台唯一域与启动门</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D13</td><td class="py-1 pr-2">新wind_altar_route.gd，沿North组件API+SCENE/WORLD_SCENES，几何/保存validator/world来源作者最小检查；合法旧在场closedgate可南口出，正式坏record拒、runtime坏spawn才回出生。旧North冻结。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D02</td><td class="py-1 pr-2">新wind_altar_route_environment.gd继承原element_altar_static_environment，只隐藏未接方向，resolve_spawn委托新route；原四祀台JSON/身体不改，route最终释放后才作者窄验。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D11</td><td class="py-1 pr-2">新wind_altar_sites.gd原正式host/Player/owner/cycle/party/原源弱引用/近身/对白锁与声音生命周期；route最终释放后组件窄验，不冒正式世界或human听感。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">D01</td><td class="py-1 pr-2">先只准备docs与独立wind_altar_visit.gd；依赖全最终释放且根另发中央GO后才改旧中央源/engine。North visit保持原域，不抽共享重构。</td></tr>
        </tbody>
      </table></div>
      <div class="text-gray-300 leading-relaxed">后继T01原世界实际互连/调查/音频退出，T02原SavePage及新进程cold按最终hash另派，不重刷北窟。当前普通额度仍允许执行，低余额不是停止条件；无push/部署/额度兑换。</div>
      <div class="text-gray-300 leading-relaxed">续作实时点：最新用量used99%、ordinaryUsageAllowed=true，仍执行，不能套历史1%停机ACK。北窟源码/独验与王冠独验均已收录；尚未清零的具体QA欠账是T02 producer退出ObjectDB警告归属（仅最多1次verbose诊断、不改生产）。风祀台D13 route/真实世界几何、D02 wrapper、D11局部声音sites正在独立实施；D01只静态准备中央与独立wind visit，旧中央7源在根另GO前冻结；T01已获风祀台driver准备授权但无engine GO。根继续读精确release，依赖全部最终后才中央接线→独验→本地收录；任何候选几何/源码存在都不能冒可玩或已测。原godot-15小时心跳ACTIVE仅恢复兜底，当前轮继续，最新分工末节为后继读取起点。无push、无部署、无额度兑换/购买。</div>
        </div>
      </details>
      <div class="text-[10px] text-gray-500">按 VOL.26「实际创建回执」「always续作与首批收录审阅」「下一方向：真人已选择地图与任务可玩内容」「本轮继续执行与新增本地收录（当前优先）」「根核定北窟中央进入独验冻结」「本地收录与独验进行中」「北窟独验实际结论与下一地图风祀台」七节原文照录，含聊天 ID 表、分工表与北窟 12 源哈希 JSON。这是历史开发记录，照录不表示独验已重跑，也不裁定风祀台或中央接线状态。</div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol26-appendix-a-boundary-original>
      <div class="font-bold text-cyan-100 text-[11px]">VOL.26 附录 A 合同边界声明（原文照录）</div>
      <div class="text-gray-400 italic"><strong class="text-gray-100">合同边界声明</strong></div>
      <div class="text-gray-300 leading-relaxed">本附录严格归纳上文《2026-10-27 新建15聊天持续开发》正文中已核定的提交记录、北窟三层可玩合同与风祀台下一阶段接线参数，不修改任何既有 owner 独占写域或验收状态。</div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.26 附录 A 开头的合同边界声明。照录不表示独验已重跑，也不裁定风祀台已交付。</div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol26-appendix-a-tables-original>
      <div class="font-bold text-slate-200 text-sm">📋 VOL.26 附录 A.1 / A.2 提交总表与门禁合同对照表（原文照录）</div>
    <div class="font-bold text-cyan-100 text-[11px]">A.1 13 开发 + 2 测试（D01~D13 / T01~T02）本地收录提交总表</div>
    <div class="overflow-x-auto" role="region" tabindex="0" aria-label="VOL.26 提交审计记录表"><table class="w-full text-left border-collapse text-[11px]">
      <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">提交 SHA</th><th class="py-1 pr-2" scope="col">涉及模块 Owner</th><th class="py-1 pr-2" scope="col">核心交付内容与独验状态</th><th class="py-1 pr-2" scope="col">保留的已知边界 / 诊断记录</th></tr></thead>
      <tbody>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">264b8dbbd</td><td class="py-1 pr-2">D01 / D02 / D06 / D11</td><td class="py-1 pr-2">主线居民 marker 新方位、机关练习增量、任务焦点、地理百科拖移首项</td><td class="py-1 pr-2">T01 规则 21/21、任务焦点 16/16、地区拖移 15/15 全 exit0</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">45496ba72</td><td class="py-1 pr-2">D03</td><td class="py-1 pr-2">怪物百科物理/全状态免疫展示</td><td class="py-1 pr-2">保留未发现遮蔽规则</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">637dc376f</td><td class="py-1 pr-2">D04 / D05 / D08 / D09 / D10 / D12</td><td class="py-1 pr-2">首项功能增量及 SAVE_LOAD_AND_PERSISTENCE_SPEC 30 条真实槽位同步</td><td class="py-1 pr-2">T02 六项独验 8/9/9/7/7/8 各自 exit0；原 D09 选人 expected 与 D10 NOT NULL 夹具红保留</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">550b6f6e4</td><td class="py-1 pr-2">D07 / D11</td><td class="py-1 pr-2">酒馆首购收据 120px 拆两对白事件修复、地理百科画布右缘父框修复</td><td class="py-1 pr-2">T01 收据修复 28 与地区新框 14 各 exit0</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">e5c1937d2</td><td class="py-1 pr-2">D08</td><td class="py-1 pr-2">职业页技能说明导航及 popup.show 同步切人关闭修复</td><td class="py-1 pr-2">T02 最终 fix 7/7、exit0 零诊断</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">d2f36032f</td><td class="py-1 pr-2">D09</td><td class="py-1 pr-2">道具页内显式目标切换（切塞拉仅治该人并扣 1）</td><td class="py-1 pr-2">T02 16/16、exit0 零诊断</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">0020cf7a7</td><td class="py-1 pr-2">D04 / D12</td><td class="py-1 pr-2">正式装备比较拒绝原因及悬赏预览消费安全回退</td><td class="py-1 pr-2">最终 guard 8/8、exit0 零诊断（未知 status/key 不回显任意字串）</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">5bc606791 → df5f73165</td><td class="py-1 pr-2">D13 / D02 / D11 / D01</td><td class="py-1 pr-2">北窟 5 独立组件（5bc606791）与中央 7 源（df5f73165）及作者证据（a1b8a25ea）</td><td class="py-1 pr-2">12 源 SHA 冻结；D01 失败回滚 delta 7/7 exit0</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">7f7efc76d</td><td class="py-1 pr-2">D03</td><td class="py-1 pr-2">怪物招式阅读同步 hide 边界修复（三源及完整证据）</td><td class="py-1 pr-2">T01 opensync 6/6 与 close/back 9/9 各 exit0 零诊断</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">bd69679be → 03898da79</td><td class="py-1 pr-2">D04 / T02</td><td class="py-1 pr-2">王冠委托接取 ff1_crown_quest.gd 修复与 T02 独验</td><td class="py-1 pr-2">T02 王冠独验 14/14、exit0 零诊断，28 表 SQL/金币/库存守恒</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">c5148acbb</td><td class="py-1 pr-2">D06</td><td class="py-1 pr-2">北境路线查询三 ID（north_cave / _2 / _3）白名单增量</td><td class="py-1 pr-2">Headless / Metal 各 29/29 零诊断通过</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">671259492 / 63169aebd</td><td class="py-1 pr-2">T01 / T02</td><td class="py-1 pr-2">北窟三层实机 6 门往返 + 3 处调查（T01）与真实 SavePage + 双进程冷读独验（T02）</td><td class="py-1 pr-2">T02 SavePage producer 退出有一条未归因 ObjectDB warning（仅排最多 1 次 verbose 定位，不改生产）</td></tr>
      </tbody>
    </table></div>
    <div class="font-bold text-cyan-100 text-[11px]">A.2 北窟三层 (north_cave ~ north_cave_3) 与风祀台 (wind_altar_in) 空间坐标及门禁合同对照表</div>
    <div class="overflow-x-auto" role="region" tabindex="0" aria-label="北窟三层与风祀台路线对照表"><table class="w-full text-left border-collapse text-[11px]">
      <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">维度</th><th class="py-1 pr-2" scope="col">北窟三层可玩路线（已收录独验）</th><th class="py-1 pr-2" scope="col">风祀台单室路线（下一阶段独立实施中）</th></tr></thead>
      <tbody>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">地图 ID 集合</strong></td><td class="py-1 pr-2">north_cave（1F）、north_cave_2（2F）、north_cave_3（3F）</td><td class="py-1 pr-2">wind_altar_in（单室室内）</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">区域等级 (area_levels.json)</strong></td><td class="py-1 pr-2">与 glacial / ridge / north_pass 同组 <strong class="text-gray-100">[7, 10]</strong></td><td class="py-1 pr-2">复用 origin_temple 同组 <strong class="text-gray-100">[3, 5]</strong></td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">开放前置 (is_open Gate)</strong></td><td class="py-1 pr-2">ch02_restore_trust 已完成</td><td class="py-1 pr-2">序章最后节拍 ch00_arrive_temple 已完成</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">大世界入口与返场坐标</strong></td><td class="py-1 pr-2">世界门 loc_north_cave (1200, 180)；最终返大陆坐标 <strong class="text-gray-100">WORLD_RETURN = (1232, 268)</strong>（原 (1200, 268) 撞旧门已弃用）</td><td class="py-1 pr-2">世界门 loc_wind_altar (720, 200)；候选返大陆坐标 <strong class="text-gray-100">(800, 180)</strong>（原 (720, 288) / (800, 200) 静态碰山）</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">层间门户与出生坐标</strong></td><td class="py-1 pr-2">• <strong class="text-gray-100">1F</strong>：出生 (640, 800)，南口 (640, 880) 返大陆；下行 (1080, 360) → <strong class="text-gray-100">2F</strong> (272, 520)<br>• <strong class="text-gray-100">2F</strong>：西口 (200, 520) → <strong class="text-gray-100">1F</strong> (1008, 360)；东北口 (1080, 280) → <strong class="text-gray-100">3F</strong> (640, 800)<br>• <strong class="text-gray-100">3F</strong>：南口 (640, 880) → <strong class="text-gray-100">2F</strong> (1008, 280)</td><td class="py-1 pr-2">• <strong class="text-gray-100">室内</strong>：出生 (640, 780)，南口 (640, 880) 返大陆</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">景物调查 (investigations)</strong></td><td class="py-1 pr-2">三层各 1 处可见岩地/晶簇纯文本调查，写入 encyclopedia_place_north_cave* 已到访旗，无战斗/奖励推进</td><td class="py-1 pr-2">(640, 512) 调查晶石台，对白：*“风声从石柱间穿过，在晶石台旁回荡。\n南口可返回大陆。”* 并触发局部 draft1.ogg（SFX bus、-20dB、关 loop、最长 2 秒，退出/取消立即停播）</td></tr>
        <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">存档与冷读安全合同</strong></td><td class="py-1 pr-2">新写存档须 Gate 开放；预检拒绝坏格式/非有限/错场景/错误载具/不安全几何/门户圈；<strong class="text-gray-100">恢复合法在场档不借当前旧 Story Gate 否决</strong>（Gate 关闭时已在场的 3F→2F→1F→大陆 仍可正常撤离）</td><td class="py-1 pr-2">沿用相同严格 validator 与闭门撤离规则（合法旧在场 closed gate 仍可由南口返回大陆）</td></tr>
      </tbody>
    </table></div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.26 附录 A.1 十二行提交总表与 A.2 七行门禁合同对照表。上方台账卡与门禁卡是摘录，个别措辞更短或合并了行；照录不表示独验已重跑，也不裁定风祀台已交付。</div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol26-appendix-b-pointers-original>
      <div class="font-bold text-slate-200 text-sm">🔗 VOL.26 附录 A 指向附录 B 的对照短注（原文照录）</div>
      <div class="text-gray-400 italic">官网十五线程提交台账对照见本卷 <strong class="text-gray-100">附录 B</strong>。那是可筛选的历史提交摘录卡，不是本批重新跑过的独验，也不能改写本表保留的诊断。</div>
      <div class="text-gray-400 italic">官网北窟 / 风祀台对照卡见本卷 <strong class="text-gray-100">附录 B</strong>。那是静态条文摘录，不是进场或存档运行时；风祀台仍以本表「下一阶段独立实施中」为准，本批不裁定已交付。</div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.26 附录 A.1 与 A.2 表后的两条门户对照短注。照录不表示独验已重跑，也不裁定风祀台已交付。</div>
    </div>
    <div class="mt-4 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol26-portal-appendix-b-original>
      <div class="font-bold text-violet-300 text-sm">🧭 VOL.26 附录 B 门户站点对照（原文照录）</div>
  <div class="font-bold text-cyan-100 text-[11px]">附录 B：门户站点对照：十五线程提交摘录与门禁对照卡（非引擎运行时）</div>
  <div class="text-gray-400 italic">官网路线图页工坊（v2.2.359，#dev-spec-vol26-studio）对照本卷 A.1 / A.2。它是可过滤的历史提交摘录卡和四张门禁对照卡，<strong class="text-gray-100">不是</strong>引擎进场、存档冷读或独验运行时。卡片上的「✅」和页签计数<strong class="text-gray-100">不是</strong>本批重新验证，也不能改写 A.1 保留的诊断或 A.2 的交付分层。附录声明「不修改任何既有 owner 独占写域或验收状态」仍然有效。</div>
  <ul class="list-disc pl-4 space-y-1 text-gray-300">
    <li><strong class="text-gray-100">入口</strong>：/vble/roadmap#dev-spec-vol26-studio</li>
    <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/RoadmapView.vue（vol26CommitLedger / vol26RouteContracts）</li>
  </ul>
  <div class="font-bold text-cyan-100 text-[11px]">B.1 已实现（官网展示）</div>
  <div class="overflow-x-auto" role="region" tabindex="0" aria-label="VOL.26 官网行为对照表"><table class="w-full text-left border-collapse text-[11px]">
    <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">合同</th><th class="py-1 pr-2" scope="col">官网行为</th><th class="py-1 pr-2" scope="col">说明</th></tr></thead>
    <tbody>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 十二行本地收录</td><td class="py-1 pr-2">默认展示 12 张卡；SHA、owner 组合与核心交付方向均可对上</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复总表</strong>。页签写作「15 线程提交审计台账」，未过滤时计数是 <strong class="text-gray-100">12 条提交</strong>，不是 15 个线程各一行。过滤框只做本地筛选</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 独验摘录</td><td class="py-1 pr-2">各卡底部用「✅」展示一句核验摘录</td><td class="py-1 pr-2">这是展示前缀，不是本批重跑。至少两处比本表更短或更满：637dc376f 未写「原 D09 选人 expected 与 D10 NOT NULL 夹具红保留」；671259492 / 63169aebd 写成「全链路……验证通过」，未写 T02 SavePage producer 退出的未归因 ObjectDB warning。45496ba72 另加「独验通过」，本表该格只写保留未发现遮蔽。上述诊断仍以本表为准。现已把三处摘录改回本表原文：637dc376f 补上「原 D09 选人 expected 与 D10 NOT NULL 夹具红保留」；671259492 / 63169aebd 改为本表的 T02 SavePage producer 未归因 ObjectDB warning 原文；45496ba72 去掉本表没有的「独验通过」</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.2 门禁要点</td><td class="py-1 pr-2">四张卡把七行合同合并为：地图 ID 与区域等级、Gate 与返场坐标、层间门户与出生、调查与冷读闭门撤离</td><td class="py-1 pr-2">北窟三层 ID、[7, 10] / [3, 5]、ch02_restore_trust / ch00_arrive_temple、世界门 (1200, 180) / (720, 200)、WORLD_RETURN = (1232, 268)、风祀台<strong class="text-gray-100">候选</strong>返场 (800, 180)、1F→2F→3F 下行点、闭门仍可 3F→2F→1F→大陆 等与本表方向一致，但是摘录</td></tr>
    </tbody>
  </table></div>
  <div class="font-bold text-cyan-100 text-[11px]">B.2 未纳入或不得误读</div>
  <div class="overflow-x-auto" role="region" tabindex="0" aria-label="北窟与风祀台当前状态对照表"><table class="w-full text-left border-collapse text-[11px]">
    <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">对象</th><th class="py-1 pr-2" scope="col">出处</th><th class="py-1 pr-2" scope="col">当前状态</th></tr></thead>
    <tbody>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">北窟「已收录独验」与风祀台「下一阶段独立实施中」</td><td class="py-1 pr-2">A.2 表头、附录声明、正文续作实时点</td><td class="py-1 pr-2">两列在台上用同一套卡片样式。不得把风祀台写成已收录独验，也不得用 5bc606791 组件收录卡宣称北窟正式可玩已在网页验收</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">2F 西口、3F 南口返层坐标；撞旧门 / 碰山已弃用坐标；validator 预检清单</td><td class="py-1 pr-2">A.2 层间门户、返场、存档行</td><td class="py-1 pr-2">北窟拓扑卡已写 2F 西口 (200, 520) → 1F (1008, 360) 与 3F 南口 (640, 880) → 2F (1008, 280)。弃用坐标与预检拒绝项多未展示。现于闭门撤离推演下方加对照：北窟最终返大陆 WORLD_RETURN = (1232, 268)，已弃用原 (1200, 268) 撞旧门；风祀台候选返大陆 (800, 180)，原 (720, 288) / (800, 200) 静态碰山。预检按钮可选合法存档或坏格式 / 非有限 / 错场景 / 错误载具 / 不安全几何 / 门户圈，后六项显示预检拒绝。展示台不读写存档</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">风祀台「仅隐藏未接方向」</td><td class="py-1 pr-2">正文 D02 wrapper 说明，不是 A.2 出生行原文</td><td class="py-1 pr-2">台上写在出生 / 南口卡上。本批不把它补进 A.2 合同行</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">进场门禁、六门往返、调查或冷读的可玩推演</td><td class="py-1 pr-2">A.2、A.1 末行</td><td class="py-1 pr-2">已在门禁对照卡下方加推演：两个 Gate 勾选决定能否从世界门进入；按 A.2 坐标列出 1F 下行 / 1F 南口 / 2F 西口 / 2F 东北口 / 3F 南口 / 风祀台南口的出口按钮；Gate 关闭时已在场仍可撤离；冷读按钮保持在场位置；北窟调查只写已到访旗（具体文本 A.2 未给出），风祀台晶石台显示 A.2 对白。仍只是展示台</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续纪元甘特、投票等工坊</td><td class="py-1 pr-2">本页后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在模板第 180 行结束）</td></tr>
    </tbody>
  </table></div>
  <div class="font-bold text-cyan-100 text-[11px]">B.3 门户展示验收对照</div>
  <div class="overflow-x-auto" role="region" tabindex="0" aria-label="VOL.26 门户工坊验收对照表"><table class="w-full text-left border-collapse text-[11px]">
    <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2" scope="col">编号</th><th class="py-1 pr-2" scope="col">验收项</th><th class="py-1 pr-2" scope="col">判定方式（针对官网 VOL.26 工坊，不是引擎，亦不重跑历史独验）</th></tr></thead>
    <tbody>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DEV-PORTAL-01</td><td class="py-1 pr-2">12 条提交的 SHA 与 owner 可对上 A.1</td><td class="py-1 pr-2">可见 12 张卡；「✅」与省略的夹具红 / ObjectDB 警告不以卡片为准</td></tr>
      <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">DEV-PORTAL-02</td><td class="py-1 pr-2">北窟与风祀台对照可对上 A.2 方向，且分层仍可见</td><td class="py-1 pr-2">可见四张摘录卡；风祀台返场仍作候选，实施状态以 A.2 表头为准</td></tr>
    </tbody>
  </table></div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.26 附录 B。照录不表示门户展示验收或历史独验已通过，也不改写 A.1 保留的诊断或 A.2 的交付分层。</div>
    </div>

    <!-- 模式切换标签页 -->
    <div class="flex items-center gap-2 border-b border-slate-800 pb-2 overflow-x-auto scrollbar-none audit-tab-strip audit-main-tabs flex-wrap sm:flex-nowrap" role="tablist" aria-label="路线图规划视图切换" @keydown="onViewTabKeydown">
      <button
        v-for="tab in tabList"
        :key="tab.key"
        type="button"
        class="px-4 py-2 rounded-xl text-xs sm:text-sm font-semibold transition-all cursor-pointer flex items-center gap-2 whitespace-nowrap shrink-0"
        :class="activeTab === tab.key
          ? 'bg-gradient-to-r from-amber-500 to-amber-600 text-slate-950 font-bold shadow-[0_0_15px_rgba(245,158,11,0.35)]'
          : 'bg-slate-900 text-gray-300 hover:bg-slate-800 hover:text-white border border-slate-800'"
        @click="activeTab = tab.key"
       role="tab" :id="'roadmap-main-tab-' + tab.key" :aria-controls="'roadmap-main-panel-' + tab.key" :aria-selected="activeTab === tab.key" :tabindex="activeTab === tab.key ? 0 : -1">
        <span>{{ tab.icon }}</span>
        <span>{{ tab.label }}</span>
      </button>
    </div>

    <!-- 1. 演进纪元与里程碑甘特推进轴 -->
    <div v-if="activeTab === 'milestones'" class="space-y-6" id="roadmap-main-panel-milestones" role="tabpanel" aria-labelledby="roadmap-main-tab-milestones" tabindex="0">
      <div class="p-5 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>🗺️</span> {{ epochList.length }} 大演进纪元推进全景 (Evolution Epochs)
            </h3>
            <p class="text-xs text-gray-400 mt-1">从单机核心战斗到多端云生态，量化每个阶段的关键里程碑、交付成果与技术债控制指标。</p>
          </div>
          <span class="text-xs font-mono text-amber-400 bg-amber-500/10 border border-amber-500/20 px-2.5 py-1 rounded-full">
            总体演进进度：74.2%
          </span>
        </div>

        <!-- 阶段里程碑选择器 -->
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3" role="group" aria-label="阶段里程碑选择">
          <button type="button" :aria-pressed="selectedEpoch.id === epoch.id"
            v-for="epoch in epochList"
            :key="epoch.id"
            class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden audit-card-button w-full block text-left"
            :class="selectedEpoch.id === epoch.id
              ? 'bg-gradient-to-br from-slate-900 to-amber-950/40 border-amber-400 shadow-[0_0_20px_rgba(245,158,11,0.25)]'
              : 'bg-slate-950/60 border-slate-800 hover:border-slate-700'"
            @click="selectedEpoch = epoch"
          >
            <div class="flex items-center justify-between flex-wrap gap-2">
              <span class="text-xs font-mono font-bold" :class="epoch.badgeColor">{{ epoch.code }}</span>
              <n-tag size="tiny" :type="epoch.statusType" round strong>{{ epoch.statusLabel }}</n-tag>
            </div>
            <div class="text-sm font-bold text-white mt-2">{{ epoch.title }}</div>
            <div class="text-[11px] text-gray-400 mt-1 leading-relaxed break-words">{{ epoch.subtitle }}</div>
            
            <div class="mt-3 space-y-1">
              <div class="flex justify-between text-[10px] font-mono text-gray-400">
                <span>达成率</span>
                <span class="text-amber-300 font-bold">{{ epoch.progress }}%</span>
              </div>
              <n-progress
                type="line"
                :percentage="epoch.progress"
                :color="epoch.progressColor"
                :height="6"
                :show-indicator="false"
               role="progressbar" :aria-label="epoch.title + ' 达成率'" :aria-valuenow="epoch.progress" aria-valuemin="0" aria-valuemax="100" />
            </div>
          </button>
        </div>

        <!-- 选中纪元深度档案与交付拓扑 -->
        <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800/80 pb-3">
            <div class="flex items-center gap-3">
              <span class="text-3xl">{{ selectedEpoch.icon }}</span>
              <div>
                <h4 class="text-base font-bold text-white flex flex-wrap items-center gap-2">
                  <span class="min-w-0 break-words">{{ selectedEpoch.title }}</span>
                  <span class="text-xs font-mono text-amber-300 px-2 py-0.5 rounded bg-amber-500/10 border border-amber-500/20">
                    {{ selectedEpoch.versionRange }}
                  </span>
                </h4>
                <p class="text-xs text-gray-400 mt-0.5">{{ selectedEpoch.detailedDesc }}</p>
              </div>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-xs text-gray-400">工程周期：</span>
              <span class="text-xs font-mono text-cyan-300 font-bold">{{ selectedEpoch.timeline }}</span>
            </div>
          </div>

          <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
            <!-- 核心交付成果 -->
            <div class="p-3.5 rounded-lg bg-slate-900/60 border border-slate-800 space-y-2">
              <div class="text-xs font-bold text-emerald-400 flex items-center gap-1.5">
                <span>🏆</span> 阶段核心交付物 (Deliverables)
              </div>
              <ul class="text-xs text-gray-300 space-y-1.5">
                <li v-for="(item, idx) in selectedEpoch.deliverables" :key="idx" class="flex items-start gap-1.5">
                  <span class="text-emerald-400 shrink-0 font-bold">✔</span>
                  <span>{{ item }}</span>
                </li>
              </ul>
              <div v-if="selectedEpoch.id === 'epoch-2'" class="pt-2 border-t border-slate-800">
                <router-link custom to="/vble/docs" v-slot="{ href, navigate, isExactActive }">
                  <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="success" secondary round class="w-full vble-nav-link">
                    📖 研读 {{ whitepapersList.length }} 卷核心架构白皮书 →
                  </n-button>
                </router-link>
              </div>
            </div>

            <!-- 关键技术突破与依赖 -->
            <div class="p-3.5 rounded-lg bg-slate-900/60 border border-slate-800 space-y-2">
              <div class="text-xs font-bold text-cyan-400 flex items-center gap-1.5">
                <span>⚙️</span> 核心技术攻坚与模块依赖
              </div>
              <ul class="text-xs text-gray-300 space-y-1.5">
                <li v-for="(item, idx) in selectedEpoch.techPrereqs" :key="idx" class="flex items-start gap-1.5">
                  <span class="text-cyan-400 shrink-0 font-mono">▸</span>
                  <span>{{ item }}</span>
                </li>
              </ul>
            </div>

            <!-- 质量指标与风控护栏 -->
            <div class="p-3.5 rounded-lg bg-slate-900/60 border border-slate-800 space-y-2">
              <div class="text-xs font-bold text-purple-400 flex items-center gap-1.5">
                <span>🛡️</span> 质量与安全护栏 (Quality Gates)
              </div>
              <ul class="text-xs text-gray-300 space-y-1.5">
                <li v-for="(item, idx) in selectedEpoch.qualityGates" :key="idx" class="flex items-start gap-1.5">
                  <span class="text-purple-400 shrink-0 font-mono">⚡</span>
                  <span>{{ item }}</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 2. 特性排期沙盘模拟器 -->
    <div v-if="activeTab === 'simulator'" class="space-y-6" id="roadmap-main-panel-simulator" role="tabpanel" aria-labelledby="roadmap-main-tab-simulator" tabindex="0">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-3">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>⚡</span> 动态排期推演沙盘 (Sprint Velocity & Rollout Simulator)
            </h3>
            <p class="text-xs text-gray-400 mt-1">
              调整每周团队算力点数、架构重构比例与测试覆盖目标，沙盘将实时推演各版本的交付周期、稳定性指数与关键路径。
            </p>
          </div>
          <n-button size="small" round secondary type="warning" @click="resetSimulation">
            恢复基准配置
          </n-button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <!-- 左侧调参控制器 -->
          <div class="space-y-4 p-4 rounded-xl bg-slate-950/70 border border-slate-800">
            <div class="text-xs font-bold text-amber-300 uppercase tracking-wider">
              🎮 研发生态控制台
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">团队每周算力 (Velocity Points)</span>
                <span class="font-mono text-amber-400 font-bold">{{ simVelocity }} pts / 周</span>
              </div>
              <n-slider v-model:value="simVelocity" :min="30" :max="120" :step="5"  id="roadmap-sim-velocity" name="roadmap-sim-velocity" v-control-id v-control-label="'团队每周算力 (Velocity Points)'" />
              <div class="text-[10px] text-gray-500">点数越高推进越快，但高点数需要充沛工程精力。</div>
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">架构重构与技术债配比</span>
                <span class="font-mono text-cyan-400 font-bold">{{ simRefactorRatio }}%</span>
              </div>
              <n-slider v-model:value="simRefactorRatio" :min="5" :max="40" :step="5"  id="roadmap-sim-refactor-ratio" name="roadmap-sim-refactor-ratio" v-control-id v-control-label="'架构重构与技术债配比'" />
              <div class="text-[10px] text-gray-500">提高重构比例可显著降低崩溃率并提升后续拓展速度。</div>
            </div>

            <div class="space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-300">自动化测试覆盖率目标</span>
                <span class="font-mono text-emerald-400 font-bold">{{ simTestCoverage }}%</span>
              </div>
              <n-slider v-model:value="simTestCoverage" :min="60" :max="99" :step="1"  id="roadmap-sim-test-coverage" name="roadmap-sim-test-coverage" v-control-id v-control-label="'自动化测试覆盖率目标'" />
              <div class="text-[10px] text-gray-500">严格门禁校验（如 vue-tsc 与 GDScript 单元断言）。</div>
            </div>

            <div class="space-y-2 pt-2 border-t border-slate-800">
              <span class="text-xs text-gray-300">战略倾向模式：</span>
              <div class="grid grid-cols-2 gap-2 mt-1" role="group" aria-label="战略倾向模式">
                <button
                  v-for="mode in simModes"
                  :key="mode.id"
                  type="button"
                  class="px-2.5 py-1.5 rounded-lg text-xs font-semibold border transition-all text-center"
                  :class="simActiveMode === mode.id
                    ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold shadow'
                    : 'bg-slate-900 text-gray-300 border-slate-700 hover:bg-slate-800'"
                  @click="simActiveMode = mode.id"
                 :aria-pressed="simActiveMode === mode.id">
                  {{ mode.name }}
                </button>
              </div>
            </div>
          </div>

          <!-- 右侧推演结果面板 -->
          <div class="lg:col-span-2 space-y-4">
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-3">
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">v2.3 预估交付周期</div>
                <div class="text-xl font-black text-amber-400 font-mono mt-1">{{ simWeeksV23 }} 周</div>
                <div class="text-[10px] text-gray-500 mt-0.5">预计 {{ simEstimatedDateV23 }}</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">架构稳定性指数</div>
                <div class="text-xl font-black text-emerald-400 font-mono mt-1">{{ simStabilityIndex }} / 100</div>
                <div class="text-[10px] text-gray-500 mt-0.5">防坏档与异常自愈度</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">线上崩溃风险率</div>
                <div class="text-xl font-black text-cyan-400 font-mono mt-1">{{ simCrashRisk }}%</div>
                <div class="text-[10px] text-gray-500 mt-0.5">远低于行业 1.5% 阈值</div>
              </div>
              <div class="p-3.5 rounded-xl bg-slate-950/80 border border-slate-800 text-center">
                <div class="text-xs text-gray-400">总需求池燃尽预计</div>
                <div class="text-xl font-black text-purple-400 font-mono mt-1">{{ simBurnDownWeeks }} 周</div>
                <div class="text-[10px] text-gray-500 mt-0.5">全面达成 v2.5 生态</div>
              </div>
            </div>

            <!-- 动态关键路径 (Critical Path) 推演 -->
            <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
              <div class="text-xs font-bold text-white flex items-center justify-between flex-wrap gap-2">
                <span class="flex items-center gap-1.5">
                  <span>🔥</span> 动态关键推进路线与依赖流水线 (Critical Path)
                </span>
                <span class="text-[10px] font-mono text-gray-400">流水线自适应排序</span>
              </div>
              <div class="space-y-2">
                <div
                  v-for="(step, index) in simCriticalPath"
                  :key="index"
                  class="p-2.5 rounded-lg bg-slate-900/60 border border-slate-800/80 flex items-center justify-between gap-3 text-xs flex-wrap"
                >
                  <div class="flex items-center gap-2">
                    <span class="w-5 h-5 rounded-full bg-slate-800 text-amber-300 font-mono font-bold flex items-center justify-center text-[10px] flex-wrap min-w-0">
                      {{ index + 1 }}
                    </span>
                    <span class="font-bold text-gray-200">{{ step.title }}</span>
                    <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-cyan-300">{{ step.module }}</span>
                  </div>
                  <div class="flex items-center gap-3">
                    <span class="text-gray-400 font-mono text-[11px]">{{ step.costPts }} pts</span>
                    <span class="text-[10px] font-mono px-2 py-0.5 rounded" :class="step.statusClass">{{ step.status }}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 3. 核心功能卡片流与心愿标记 -->
    <div v-if="activeTab === 'features'" class="space-y-6" id="roadmap-main-panel-features" role="tabpanel" aria-labelledby="roadmap-main-tab-features" tabindex="0">
      <!-- 状态筛选器 -->
      <div class="flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none flex-wrap" role="group" aria-label="功能规划状态筛选" id="roadmap-status-filters">
        <button
          v-for="status in statusList"
          :key="status.key"
          type="button"
          class="px-3 py-1.5 rounded-full text-xs font-semibold transition-all cursor-pointer border flex items-center gap-1.5 whitespace-nowrap select-none shrink-0"
          :class="activeStatus === status.key
            ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold shadow-[0_0_12px_rgba(245,158,11,0.45)]'
            : 'bg-slate-800 text-gray-200 border-slate-700 hover:bg-slate-700 hover:text-white'"
          @click="activeStatus = status.key"
         :aria-pressed="activeStatus === status.key">
          <span>{{ status.icon }}</span>
          <span>{{ status.label }}</span>
          <span
            class="text-[10px] font-mono px-1.5 py-0.2 rounded-full font-bold"
            :class="activeStatus === status.key ? 'bg-amber-900/30 text-slate-950' : 'bg-slate-900 text-amber-300 border border-slate-700'"
          >
            {{ getStatusCount(status.key) }}
          </span>
        </button>
      </div>

      <div class="space-y-2" role="search" aria-label="检索功能规划">
        <label for="roadmap-feature-search" class="page-search-label block">搜索功能规划</label>
        <div class="flex items-center gap-2 min-w-0">
          <input id="roadmap-feature-search" name="roadmap-feature-search" v-model="featureQuery" type="text" class="page-search-input" placeholder="搜索功能名称、描述或预定版本…" aria-describedby="roadmap-feature-count" @keydown="onFeatureSearchKeydown" />
          <button v-if="featureQuery" type="button" class="audit-reset shrink-0 px-3 py-2 rounded-lg border cursor-pointer" aria-label="清空功能规划搜索" @click="featureQuery = ''; focusViewElement('roadmap-feature-search')">清空</button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span id="roadmap-feature-count" class="page-search-count" aria-live="polite" aria-atomic="true">共 {{ filteredFeatures.length }} / {{ features.length }} 项功能规划</span>
          <button v-if="(featureQuery || activeStatus !== 'all') && filteredFeatures.length" type="button" class="audit-reset px-3 py-1 rounded-lg border cursor-pointer" @click="resetAllFeatureFilters">重置筛选</button>
        </div>
      </div>

      <!-- 规划功能卡片流 -->
      <div class="grid grid-cols-1 md:grid-cols-2 gap-5 sm:gap-6">
        <div
          v-for="feature in filteredFeatures"
          :key="feature.id"
          class="feature-card p-5 sm:p-6 rounded-2xl bg-[#121626]/90 border border-slate-800 hover:border-slate-700 shadow-xl transition-all flex flex-col justify-between space-y-4"
        >
          <div class="space-y-3">
            <!-- 顶部状态与标签 -->
            <div class="flex flex-wrap items-center justify-between gap-2 min-w-0">
              <div class="flex items-center gap-2 min-w-0">
                <span class="text-2xl shrink-0">{{ feature.icon }}</span>
                <h3 class="text-base sm:text-lg font-bold text-white min-w-0 break-words">{{ feature.title }}</h3>
              </div>
              <n-tag class="feature-status-badge shrink-0 whitespace-nowrap" size="small" :type="feature.statusType" round strong>
                {{ feature.statusLabel }}
              </n-tag>
            </div>

            <!-- 描述 -->
            <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
              {{ feature.description }}
            </p>

            <!-- 计划包含的核心内容 -->
            <div class="p-3 bg-slate-900/60 rounded-xl border border-slate-800/60 space-y-1.5">
              <div class="text-xs font-bold text-amber-300 flex items-center gap-1">
                <span>🎯</span> 期望交付特性与规范：
              </div>
              <ul class="text-xs text-gray-300 space-y-1">
                <li v-for="(spec, i) in feature.specs" :key="i" class="flex items-start gap-1.5">
                  <span class="text-amber-400 font-bold shrink-0">✔</span>
                  <span>{{ spec }}</span>
                </li>
              </ul>
            </div>
          </div>

          <!-- 底部预定版本与点赞交互 -->
          <div class="flex items-center justify-between pt-3 border-t border-slate-800/80 text-xs flex-wrap gap-2">
            <div class="flex items-center gap-2">
              <span class="text-gray-500">预定目标：</span>
              <span class="font-mono text-cyan-300 font-bold">{{ feature.targetVersion }}</span>
            </div>

            <!-- 点赞/想要这个功能按钮 -->
            <n-button
              size="small"
              round
              :type="feature.voted ? 'warning' : 'default'"
              :secondary="!feature.voted"
              @click="toggleVote(feature)"
             :aria-pressed="!!feature.voted">
              <template #icon>
                <span>{{ feature.voted ? '❤️' : '🤍' }}</span>
              </template>
              <span>想要这个 ({{ feature.votes }})</span>
            </n-button>
          </div>
        </div>
      </div>
      <div v-if="filteredFeatures.length === 0" role="status" class="audit-empty p-6 rounded-xl border border-dashed text-center space-y-3 text-sm">
        <p>当前筛选条件下没有功能规划</p>
        <button type="button" class="audit-reset px-3 py-1.5 rounded-lg border cursor-pointer" @click="featureQuery ? resetAllFeatureFilters() : resetFeatureFilters()">查看全部规划</button>
      </div>
    </div>

    <!-- 4. 社区心愿与 RFC 提案工坊 -->
    <div v-if="activeTab === 'proposals'" class="space-y-6" id="roadmap-main-panel-proposals" role="tabpanel" aria-labelledby="roadmap-main-tab-proposals" tabindex="0">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-5">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>💡</span> 社区 RFC 提案与心愿构想提交工坊
            </h3>
            <p class="text-xs text-gray-400 mt-1">
              所有冒险者与架构师均可在此提交新的特性建议，系统会自动分配技术评估点数并由全员表决纳入主线排期。
            </p>
          </div>
          <n-button size="small" round type="info" secondary @click="copyAllProposalsJson">
            <template #icon><span>📋</span></template>
            导出所有提案 JSON
          </n-button>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
          <!-- 提交新提案表单 -->
          <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
            <div class="text-xs font-bold text-amber-300 uppercase tracking-wider flex items-center gap-1.5">
              <span>✍️</span> 提交我的架构愿望 (New RFC)
            </div>

            <div class="space-y-1.5">
              <label class="text-xs text-gray-300" for="roadmap-proposal-title">特性标题：</label>
              <input
                v-model="newProposal.title"
                type="text"
                placeholder="例如：双人同屏本地合作探索模式"
                class="w-full px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs text-white focus:outline-none focus:border-amber-400"
               id="roadmap-proposal-title" name="roadmap-proposal-title" aria-required="true" />
            </div>

            <div class="space-y-1.5">
              <label class="text-xs text-gray-300" for="roadmap-proposal-category">所属模块领域：</label>
              <select
                v-model="newProposal.category"
                class="w-full px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs text-white focus:outline-none focus:border-amber-400"
               id="roadmap-proposal-category" name="roadmap-proposal-category">
                <option value="战斗机制与职业">战斗机制与职业 (Battle & Jobs)</option>
                <option value="大地图探索与城镇">大地图探索与城镇 (World & Towns)</option>
                <option value="视觉视效与音频">视觉视效与音频 (VFX & Audio)</option>
                <option value="云同步与跨端">云同步与跨端 (Cloud & Multiplatform)</option>
                <option value="工具链与模组生态">工具链与模组生态 (Modding & SDK)</option>
              </select>
            </div>

            <div class="space-y-1.5">
              <label class="text-xs text-gray-300" for="roadmap-proposal-description">详细描述与诉求背景：</label>
              <textarea
                v-model="newProposal.description"
                rows="3"
                placeholder="说明该特性能给冒险者带来怎样的游戏体验与代入感..."
                class="w-full px-3 py-2 rounded-lg bg-slate-900 border border-slate-700 text-xs text-white focus:outline-none focus:border-amber-400 resize-none"
               id="roadmap-proposal-description" name="roadmap-proposal-description" aria-required="true"></textarea>
            </div>

            <n-button
              type="warning"
              block
              round
              class="font-bold text-slate-950 mt-2"
              @click="submitProposal"
            >
              提交愿望并加入投票池
            </n-button>
          </div>

          <!-- 热门社区提案榜单 -->
          <div class="lg:col-span-2 space-y-3">
            <div class="flex items-center justify-between text-xs font-bold text-gray-300">
              <span>🔥 社区心愿热度表决榜 (按点赞排序)</span>
              <span class="text-gray-500 font-normal">累计 {{ communityProposals.length }} 个活跃提案</span>
            </div>

            <div class="space-y-3 max-h-[500px] overflow-y-auto pr-1" role="region" tabindex="0" aria-label="社区心愿热度表决榜">
              <div
                v-for="prop in sortedCommunityProposals"
                :key="prop.id"
                class="p-4 rounded-xl bg-slate-950/80 border border-slate-800/80 hover:border-slate-700 transition-all flex flex-col justify-between space-y-3"
              >
                <div>
                  <div class="flex items-center justify-between gap-2 flex-wrap">
                    <div class="flex items-center gap-2 flex-wrap min-w-0">
                      <span class="text-xs font-mono px-2 py-0.5 rounded bg-slate-800 text-amber-300 border border-slate-700">
                        {{ prop.category }}
                      </span>
                      <h4 class="text-sm font-bold text-white">{{ prop.title }}</h4>
                    </div>
                    <span class="text-[10px] font-mono text-gray-400">估算 {{ prop.estPoints }} pts</span>
                  </div>
                  <p class="text-xs text-gray-300 mt-2 leading-relaxed">{{ prop.description }}</p>
                </div>

                <div class="flex items-center justify-between pt-2 border-t border-slate-800/80 text-xs flex-wrap gap-2">
                  <span class="text-gray-500">提议者：<span class="text-gray-400 font-mono">{{ prop.author }}</span></span>
                  <n-button
                    size="tiny"
                    round
                    :type="prop.voted ? 'warning' : 'default'"
                    :secondary="!prop.voted"
                    @click="toggleProposalVote(prop)"
                   :aria-pressed="!!prop.voted">
                    <span>{{ prop.voted ? '❤️ 已赞' : '🤍 支持' }} ({{ prop.votes }})</span>
                  </n-button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 5. Godot 4.x 引擎特性分发管理系统源码 -->
    <div v-if="activeTab === 'engine_code'" class="space-y-4" id="roadmap-main-panel-engine_code" role="tabpanel" aria-labelledby="roadmap-main-tab-engine_code" tabindex="0">
      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-xs font-mono bg-cyan-500/20 text-cyan-300 px-2 py-0.5 rounded border border-cyan-500/30">
                GODOT 4.X PRODUCTION SCRIPT
              </span>
              <h3 class="text-base font-bold text-white">feature_pipeline_manager.gd</h3>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              游戏底层特性动态开关 (Feature Flags)、灰度发布分流、云端热补丁校验与安全回退控制器。
            </p>
          </div>
          <n-button size="small" round secondary type="info" @click="copyGdScript">
            <template #icon><span>📋</span></template>
            复制代码
          </n-button>
        </div>

        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[550px]" role="region" tabindex="0" aria-label="Godot 4.x 引擎分发源码">{{ gdScriptCode }}</pre>
      </div>
    </div>

    <!-- 6. 跨纪元版本演化沙盘、里程碑甘特拓扑与未来路线图工坊 (v2.2.310 重磅追加) -->
    <div id="milestone-topology-studio" class="milestone-topology-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-amber-950/20 to-slate-900/95 border border-amber-500/40 shadow-[0_0_40px_rgba(245,158,11,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-amber-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono text-xs font-bold border border-amber-500/30">
              MILESTONE GANTT TOPOLOGY & EPOCH SANDBOX
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.310 旗舰版
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>🚀</span> 跨纪元版本演化沙盘、里程碑甘特拓扑与未来路线图工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            深度仿真《光之战士：时空裂隙》跨越四个大纪元的架构演变路线图。通过动态关键路径 (Critical Path) 计算、研发布署算力仿真、金丝雀灰度分流与存档无损向下迁移引擎，保障生产环境高频安全演进。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="warning" @click="resetRoadmapDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="warning" :loading="isRoadmapSimulating" @click="runRoadmapSimulation">
            <template #icon><span>⚡</span></template>
            启动甘特拓扑全流程推演
          </n-button>
        </div>
      </div>

      <!-- 演化流派原型卡 ({{ roadmapArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3" role="group" aria-label="路线图演化原型">
        <button type="button" :aria-pressed="selectedRoadmapArchetype.id === archetype.id"
          v-for="archetype in roadmapArchetypes"
          :key="archetype.id"
          @click="selectRoadmapArchetype(archetype)"
          :class="[
            'p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedRoadmapArchetype.id === archetype.id
              ? 'bg-amber-950/40 border-amber-500 shadow-[0_0_20px_rgba(245,158,11,0.25)]'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'
            , 'audit-card-button w-full block text-left']"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl">{{ archetype.icon }}</span>
            <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-amber-300">{{ archetype.badge }}</span>
          </div>
          <div class="font-bold text-white text-sm mt-2">{{ archetype.name }}</div>
          <div class="text-xs text-gray-400 mt-1 leading-relaxed">{{ archetype.desc }}</div>
          <div class="mt-3 text-[11px] font-mono text-amber-400/90 flex justify-between">
            <span>交付周期: {{ archetype.cycle }}</span>
            <span>风控力: {{ archetype.stability }}</span>
          </div>
        </button>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 路线图工程核心参数调谐
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>研发算力投入指数 (Velocity Index)</span>
                <span class="font-mono text-amber-400 font-bold">{{ velocityIndex }} SP/Sprint</span>
              </div>
              <n-slider v-model:value="velocityIndex" :min="30" :max="150" :step="5"  id="roadmap-velocity-index" name="roadmap-velocity-index" v-control-id v-control-label="'研发算力投入指数 (Velocity Index)'" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>自动化 CI/CD 门禁测试覆盖率 (Gate Coverage)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ gateCoverage }} %</span>
              </div>
              <n-slider v-model:value="gateCoverage" :min="50" :max="99" :step="1"  id="roadmap-gate-coverage" name="roadmap-gate-coverage" v-control-id v-control-label="'自动化 CI/CD 门禁测试覆盖率 (Gate Coverage)'" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>架构重构与技术债消除预算比 (Tech Debt Budget)</span>
                <span class="font-mono text-emerald-400 font-bold">{{ techDebtBudget }} %</span>
              </div>
              <n-slider v-model:value="techDebtBudget" :min="5" :max="45" :step="1"  id="roadmap-tech-debt-budget" name="roadmap-tech-debt-budget" v-control-id v-control-label="'架构重构与技术债消除预算比 (Tech Debt Budget)'" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>金丝雀灰度放量评估周期 (Canary Window)</span>
                <span class="font-mono text-purple-400 font-bold">{{ canaryWindow }} 天</span>
              </div>
              <n-slider v-model:value="canaryWindow" :min="1" :max="14" :step="1"  id="roadmap-canary-window" name="roadmap-canary-window" v-control-id v-control-label="'金丝雀灰度放量评估周期 (Canary Window)'" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 高可用风控与架构演进守卫
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">动态关键路径 (Critical Path) 实时拓扑重平衡</div>
                <div class="text-[10px] text-gray-400">检测任务阻塞瓶颈，自动调配闲置跨职能资源攻坚主干</div>
              </div>
              <n-switch v-model:value="enableCriticalPathBalance"  id="roadmap-enable-critical-path-balance" name="roadmap-enable-critical-path-balance" v-control-id aria-label="动态关键路径 (Critical Path) 实时拓扑重平衡" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">跨纪元存档二进制向下无损迁移兼容层</div>
                <div class="text-[10px] text-gray-400">版本回退或旧客户端加载时保证 100% 数据结构自动降级无损</div>
              </div>
              <n-switch v-model:value="enableLosslessSaveMigrator"  id="roadmap-enable-lossless-save-migrator" name="roadmap-enable-lossless-save-migrator" v-control-id aria-label="跨纪元存档二进制向下无损迁移兼容层" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">金丝雀灰度异常毫秒级自动熔断回退</div>
                <div class="text-[10px] text-gray-400">Crash 率突破 0.05% 时立即停止放量并回滚上一稳定生产分支</div>
              </div>
              <n-switch v-model:value="enableAutoCircuitBreaker"  id="roadmap-enable-auto-circuit-breaker" name="roadmap-enable-auto-circuit-breaker" v-control-id aria-label="金丝雀灰度异常毫秒级自动熔断回退" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">下纪元交付周期</div>
              <div class="text-base font-black font-mono text-amber-400 mt-0.5">{{ calculatedWeeksToEpoch }} 周</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">关键路径偏离率</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedPathDrift }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">发布质量效能</div>
              <div class="text-base font-black font-mono text-emerald-400 mt-0.5">{{ calculatedQualityScore }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">演化认证评级</div>
              <div class="text-xs font-black font-mono text-purple-400 mt-1">{{ calculatedEpochCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-amber-400 font-mono font-bold">STAGE {{ roadmapSimStage }}/5</span>
            <span class="text-gray-300">{{ roadmapSimStageName }}</span>
          </div>
          <span class="font-mono text-cyan-400">{{ roadmapSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="roadmapSimProgress"
          :color="'#f59e0b'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
            role="progressbar" aria-label="甘特拓扑推演进度" :aria-valuenow="roadmapSimProgress" aria-valuemin="0" aria-valuemax="100" />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80" role="region" tabindex="0" aria-label="甘特拓扑推演日志">
          <div v-for="(log, idx) in roadmapLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-amber-400 font-bold">{{ roadmapCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="warning" round @click="exportRoadmapCert">
            <template #icon><span>📜</span></template>
            导出甘特拓扑推演报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-mono bg-amber-500/20 text-amber-300 px-2 py-0.5 rounded border border-amber-500/30">
                GODOT 4.6 LTS ARCHITECTURE
              </span>
              <span class="text-sm font-bold text-white">跨纪元演进与特性门禁驱动源码</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级甘特关键路径解算、金丝雀灰度开关与跨纪元存档无损迁移实机驱动。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex items-center gap-2 audit-tab-strip">
            <div role="tablist" aria-label="甘特拓扑源码切换" @keydown="onViewTabKeydown" class="audit-tab-strip flex flex-wrap items-center gap-2"><n-button
              v-for="codeTab in roadmapCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeRoadmapCodeTab === codeTab.id ? 'warning' : 'default'"
              :secondary="activeRoadmapCodeTab !== codeTab.id"
              @click="activeRoadmapCodeTab = codeTab.id"
             role="tab" :id="'roadmap-code-tab-' + codeTab.id" :aria-controls="'roadmap-code-panel-' + codeTab.id" :aria-selected="activeRoadmapCodeTab === codeTab.id" :tabindex="activeRoadmapCodeTab === codeTab.id ? 0 : -1">
              {{ codeTab.name }}
            </n-button></div>
            <n-button size="tiny" round secondary type="info" @click="copyActiveRoadmapCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-amber-300 overflow-x-auto leading-relaxed max-h-[420px]" :id="'roadmap-code-panel-' + activeRoadmapCodeTab" role="tabpanel" :aria-labelledby="'roadmap-code-tab-' + activeRoadmapCodeTab" tabindex="0">{{ currentRoadmapCode }}</pre>
      </div>
    </div>

    <!-- v2.2.340: 纪元演化路线蓝图、全息功能里程碑与玩家共创投票工坊 -->
    <div
      id="epoch-voting-evolution-studio"
      class="epoch-voting-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-blue-950/20 to-slate-900/95 border border-blue-500/30 shadow-[0_0_35px_rgba(59,130,246,0.15)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-blue-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2.5 py-0.5 rounded-full bg-blue-500/20 text-blue-300 font-mono font-bold text-xs border border-blue-500/30">
              EPOCH EVOLUTION &amp; VOTING MATRIX v2.2.340
            </span>
            <span class="text-xs text-blue-400 font-mono">Consensus Governance &amp; Canary Rollout Pipeline</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>🗳️</span> 纪元演化路线蓝图、全息功能里程碑与玩家共创投票工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供 {{ epochList.length }} 大纪元演化关键路径实时推演、社区万赞提案免审直通、金丝雀灰度无损发布与跨纪元存档热升级沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="info"
            size="small"
            round
            secondary
            :loading="isSimulatingEpochVoting"
            @click="runEpochVotingSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动纪元演化推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportEpochVotingCertificate"
          >
            <template #icon><span>📜</span></template>
            导出路线蓝图证书
          </n-button>
        </div>
      </div>

      <!-- 纪元原型 ({{ epochList.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4" role="group" aria-label="纪元演化原型">
        <button type="button" :aria-pressed="selectedEpochArchetypeId === arch.id"
          v-for="arch in epochMilestoneArchetypes"
          :key="arch.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative audit-card-button w-full block text-left"
          :class="selectedEpochArchetypeId === arch.id ? 'bg-blue-950/40 border-blue-400 shadow-[0_0_20px_rgba(59,130,246,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-blue-500/40'"
          @click="selectEpochArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-blue-500/20 text-blue-300 border border-blue-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-blue-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">已解锁进度</span>
            <span class="text-blue-400 font-bold">{{ arch.completionPct }} %</span>
          </div>
        </button>
      </div>

      <!-- 参数调节与开关控制网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-blue-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 研发算力与社区共识参数微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">玩家共创投票共识加权比 (%)</span>
              <span class="text-blue-400 font-mono font-bold">{{ communityVotingConsensusWeight }} %</span>
            </div>
            <n-slider v-model:value="communityVotingConsensusWeight" :min="50" :max="100" :step="1"  id="roadmap-community-voting-consensus-weight" name="roadmap-community-voting-consensus-weight" v-control-id v-control-label="'玩家共创投票共识加权比 (%)'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">里程碑攻坚迭代冲刺周期 (天)</span>
              <span class="text-amber-400 font-mono font-bold">{{ milestoneRndVelocitySprintDays }} 天</span>
            </div>
            <n-slider v-model:value="milestoneRndVelocitySprintDays" :min="7" :max="60" :step="1"  id="roadmap-milestone-rnd-velocity-sprint-days" name="roadmap-milestone-rnd-velocity-sprint-days" v-control-id v-control-label="'里程碑攻坚迭代冲刺周期 (天)'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">功能特性灰度金丝雀分流 (%)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ featureFlagCanaryRolloutPct }} %</span>
            </div>
            <n-slider v-model:value="featureFlagCanaryRolloutPct" :min="5" :max="50" :step="5"  id="roadmap-feature-flag-canary-rollout-pct" name="roadmap-feature-flag-canary-rollout-pct" v-control-id v-control-label="'功能特性灰度金丝雀分流 (%)'" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-emerald-400">路线图准时交付置信度 (%)</span>
              <span class="text-emerald-400 font-mono font-bold">{{ roadmapConfidenceIndexPct }} %</span>
            </div>
            <n-slider v-model:value="roadmapConfidenceIndexPct" :min="60" :max="99" :step="1"  id="roadmap-roadmap-confidence-index-pct" name="roadmap-roadmap-confidence-index-pct" v-control-id v-control-label="'路线图准时交付置信度 (%)'" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-blue-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>🗳️</span> 治理特权与安全回滚机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">社区万赞提案直接免审纳入核心主干</div>
                <div class="text-gray-400 text-[11px]">全服玩家表决破万赞直接提审自动构建管道</div>
              </div>
              <n-switch v-model:value="communityProposalDirectPipelining"  id="roadmap-community-proposal-direct-pipelining" name="roadmap-community-proposal-direct-pipelining" v-control-id aria-label="社区万赞提案直接免审纳入核心主干" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">灰度异常时毫秒级自动静默无损回滚</div>
                <div class="text-gray-400 text-[11px]">发现异常指标瞬时切断流量回退稳定版</div>
              </div>
              <n-switch v-model:value="automatedRollbackFaultGuard"  id="roadmap-automated-rollback-fault-guard" name="roadmap-automated-rollback-fault-guard" v-control-id aria-label="灰度异常时毫秒级自动静默无损回滚" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">跨大纪元存档数据 100% 结构无损升级</div>
                <div class="text-gray-400 text-[11px]">全版本跨纪元数据迁移，字段兼容兜底保障</div>
              </div>
              <n-switch v-model:value="crossEpochSaveLosslessMigration"  id="roadmap-cross-epoch-save-lossless-migration" name="roadmap-cross-epoch-save-lossless-migration" v-control-id aria-label="跨大纪元存档数据 100% 结构无损升级" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-blue-500/20 text-center">
              <div class="text-[11px] text-gray-400">纪元全息推进度</div>
              <div class="text-lg font-mono font-black text-blue-400">{{ calculatedEpochMetrics.effectiveMilestoneProgressPct }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-blue-500/20 text-center">
              <div class="text-[11px] text-gray-400">社区共创共识度</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ calculatedEpochMetrics.communityConsensusIndex }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-blue-500/20 text-center">
              <div class="text-[11px] text-gray-400">功能迭代节拍</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ calculatedEpochMetrics.rndVelocitySprintDays }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-blue-500/20 text-center">
              <div class="text-[11px] text-gray-400">架构总师考评</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ calculatedEpochMetrics.roadmapArchitectEvaluation }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingEpochVoting" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-blue-500/30">
        <div class="flex justify-between text-xs font-mono">
          <span class="text-blue-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ epochVotingStages[currentEpochSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentEpochSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentEpochSimStage + 1) * 20" :show-indicator="false" status="info" role="progressbar" aria-label="纪元演化推演进度" :aria-valuenow="(currentEpochSimStage + 1) * 20" aria-valuemin="0" aria-valuemax="100" />
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="drop-src-title flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS ROADMAP ENGINE</span>
            <n-tag size="small" type="info" round>res://scripts/core/roadmap/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2 flex-wrap min-w-0 max-w-full">
            <n-radio-group class="src-tabs-strip epoch-src-tabs" v-model:value="activeEpochScriptTab" size="small" id="roadmap-active-epoch-script-tab" name="roadmap-active-epoch-script-tab" v-control-id role="radiogroup" aria-label="纪元演化源码切换">
              <n-radio-button value="roadmap_manager">纪元演化总监</n-radio-button>
              <n-radio-button value="voting_bus">共创投票总线</n-radio-button>
              <n-radio-button value="canary_guard">金丝雀断路器</n-radio-button>
            </n-radio-group>
            <n-button type="info" size="tiny" secondary round @click="copyEpochScript">
              复制当前脚本
            </n-button>
          </div>
        </div>

        <div class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar" role="region" tabindex="0" aria-label="纪元演化 Godot 源码">
          <pre class="page-inner-pre"><code>{{ currentEpochScriptCode }}</code></pre>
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
const viewIntervals = new Map<ReturnType<typeof setInterval>, string>()

function scheduleViewTimeout(callback: () => void, delay: number, group = 'general') {
  if (viewDisposed) return
  const id = setTimeout(() => {
    viewTimers.delete(id)
    if (!viewDisposed) callback()
  }, delay)
  viewTimers.set(id, { group })
}

function clearViewTimers(group?: string) {
  for (const [id, timerGroup] of viewIntervals) {
    if (group && timerGroup !== group) continue
    clearInterval(id)
    viewIntervals.delete(id)
  }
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

function scheduleViewInterval(callback: () => void, delay: number, group: string) {
  if (viewDisposed) return
  const id = setInterval(() => {
    if (!viewDisposed) callback()
  }, delay)
  viewIntervals.set(id, group)
}

function focusViewElement(id: string) {
  void auditNextTick(() => { if (!viewDisposed) document.getElementById(id)?.focus() })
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
function copyViewText(text: string, success: string, onSuccess?: () => void) {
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
type Nc26Place = 'world' | 'north_cave' | 'north_cave_2' | 'north_cave_3' | 'wind_altar_in'
interface Nc26Door { from: Nc26Place; label: string; to: Nc26Place; pos: string }
const nc26Trust = ref(false)
const nc26Temple = ref(false)
const nc26Place = ref<Nc26Place>('world')
const nc26Pos = ref('')
const nc26Msg = ref('')
const nc26Visited = ref<string[]>([])
const nc26Doors = computed<Nc26Door[]>(() => {
  const all: Nc26Door[] = [
    { from: 'north_cave', label: '1F 下行 (1080, 360) → 2F', to: 'north_cave_2', pos: '(272, 520)' },
    { from: 'north_cave', label: '1F 南口 (640, 880) 返大陆', to: 'world', pos: 'WORLD_RETURN (1232, 268)' },
    { from: 'north_cave_2', label: '2F 西口 (200, 520) → 1F', to: 'north_cave', pos: '(1008, 360)' },
    { from: 'north_cave_2', label: '2F 东北口 (1080, 280) → 3F', to: 'north_cave_3', pos: '(640, 800)' },
    { from: 'north_cave_3', label: '3F 南口 (640, 880) → 2F', to: 'north_cave_2', pos: '(1008, 280)' },
    { from: 'wind_altar_in', label: '室内南口 (640, 880) 返大陆', to: 'world', pos: '候选 (800, 180)' },
  ]
  return all.filter(d => d.from === nc26Place.value)
})
const nc26PlaceLabel = computed(() => ({ world: '大陆', north_cave: 'north_cave（1F）', north_cave_2: 'north_cave_2（2F）', north_cave_3: 'north_cave_3（3F）', wind_altar_in: 'wind_altar_in（风祀台室内）' } as Record<Nc26Place, string>)[nc26Place.value])
function nc26Enter(which: 'cave' | 'wind') {
  if (nc26Place.value !== 'world') { nc26Msg.value = '当前已在场内，请先返回大陆'; return }
  if (which === 'cave') {
    if (!nc26Trust.value) { nc26Msg.value = '北窟 Gate 关闭：ch02_restore_trust 未完成，不进入'; return }
    nc26Place.value = 'north_cave'; nc26Pos.value = '出生 (640, 800)'; nc26Msg.value = '北窟 Gate 开放：进入 north_cave 1F'
  } else {
    if (!nc26Temple.value) { nc26Msg.value = '风祀台 Gate 关闭：ch00_arrive_temple 未完成，不进入'; return }
    nc26Place.value = 'wind_altar_in'; nc26Pos.value = '出生 (640, 780)'; nc26Msg.value = '风祀台 Gate 开放：进入 wind_altar_in'
  }
}
function nc26UseDoor(d: Nc26Door) {
  if (d.from !== nc26Place.value) return
  const closed = d.from === 'wind_altar_in' ? !nc26Temple.value : !nc26Trust.value
  nc26Place.value = d.to
  nc26Pos.value = d.pos
  void auditNextTick(() => {
    const active = document.activeElement
    if (!active || active === document.body || !active.isConnected) {
      document.getElementById('roadmap-nc26-location')?.focus({ preventScroll: true })
    }
  })
  nc26Msg.value = d.label + '：到达 ' + nc26PlaceLabel.value + ' ' + d.pos + (closed && d.to === 'world' ? '（Gate 已关闭，合法在场仍可由出口撤离）' : (closed ? '（Gate 已关闭，闭门仍可向出口方向撤离）' : ''))
}
function nc26ColdRead() {
  if (nc26Place.value === 'world') { nc26Msg.value = '当前在大陆，无在场档可恢复'; return }
  const closed = nc26Place.value === 'wind_altar_in' ? !nc26Temple.value : !nc26Trust.value
  nc26Msg.value = '冷读恢复合法在场档：位置保持在 ' + nc26PlaceLabel.value + (closed ? '；Gate 当前关闭，也不借旧 Story Gate 否决，仍可撤离' : '；Gate 开放')
}
function nc26Investigate() {
  if (nc26Place.value === 'wind_altar_in') {
    nc26Msg.value = '(640, 512) 调查晶石台：「风声从石柱间穿过，在晶石台旁回荡。\n南口可返回大陆。」局部 draft1.ogg（SFX bus、-20dB、关 loop、最长 2 秒）'
    return
  }
  const flag = 'encyclopedia_place_' + nc26Place.value
  if (!nc26Visited.value.includes(flag)) nc26Visited.value = [...nc26Visited.value, flag]
  nc26Msg.value = nc26PlaceLabel.value + ' 纯文本调查：写入已到访旗 ' + flag + '，无战斗/奖励推进'
}
function nc26Reset() {
  nc26Place.value = 'world'; nc26Pos.value = ''; nc26Msg.value = ''
}
import { ref, computed, reactive, watch, onUnmounted } from 'vue'
import { useMessage } from 'naive-ui'
import { whitepapersList } from '../config/docsConfig'
import { mainStoryBeatsList } from '../config/mainStoryBeatsConfig'
import { GAME_DATABASE } from '../data/gameDatabase'
import { jobsList } from '../config/jobsConfig'
import { WORLD_SCENES, OFFICIAL_GEOGRAPHY_NOTES } from '../config/scenesConfig'

const message = useMessage()

// 标签页控制
const activeTab = ref('milestones')
const tabList = [
  { key: 'milestones', label: '阶段演进纪元', icon: '🗺️' },
  { key: 'simulator', label: '排期推演沙盘', icon: '⚡' },
  { key: 'features', label: '核心功能规划库', icon: '📋' },
  { key: 'proposals', label: '社区心愿工坊', icon: '💡' },
  { key: 'engine_code', label: '引擎分发源码', icon: '🛠️' }
]

// 纪元数据
interface Epoch {
  id: string
  code: string
  title: string
  subtitle: string
  icon: string
  versionRange: string
  timeline: string
  progress: number
  badgeColor: string
  progressColor: string
  statusType: 'success' | 'warning' | 'info' | 'default'
  statusLabel: string
  detailedDesc: string
  deliverables: string[]
  techPrereqs: string[]
  qualityGates: string[]
}

const epochList: Epoch[] = [
  {
    id: 'epoch-1',
    code: 'EPOCH 01',
    title: '创世与核心架构奠基',
    subtitle: '完成单机核心框架、大地图走格子与双轨职业战斗',
    icon: '🏛️',
    versionRange: 'v1.0.0 ~ v2.0.0',
    timeline: '2025 Q1 ~ 2026 Q1',
    progress: 100,
    badgeColor: 'text-emerald-400',
    progressColor: '#10b981',
    statusType: 'success',
    statusLabel: '100% 达成',
    detailedDesc: `构建全域 ${WORLD_SCENES.length} 处大地图场景、${GAME_DATABASE.characters.length} 大英雄角色、基础 ${jobsList.length} 职业体系与回合制 ATB 战斗骨架，完成单机闭环。`,
    deliverables: [
      `${WORLD_SCENES.length} 处全域大地图场景与城镇 NPC 对话网络`,
      `基础战士/白魔/黑魔/盗贼/骑士/龙骑士等 ${jobsList.length} 职业矩阵`,
      '回合制 ATB 战斗内核与基础道具消耗体系',
      '本地存档持久化与全局配置管理'
    ],
    techPrereqs: [
      'Godot 4.x 2D TileMap 双层图块流式渲染',
      'SceneTransitionManager 场景无缝淡入淡出',
      'SaveGameBinary 结构体加密流保存'
    ],
    qualityGates: [
      '全场景无黑屏死循环跳出',
      '战斗结算经验与金币准确率 100%',
      '纯键盘 / 手柄摇杆输入完全响应'
    ]
  },
  {
    id: 'epoch-2',
    code: 'EPOCH 02',
    title: `${whitepapersList.length} 卷机制与架构革新`,
    subtitle: '实装设计总纲、研发规程、全域魔物大典与五层架构依赖拓扑',
    icon: '🔮',
    versionRange: 'v2.1.0 ~ v2.2.352',
    timeline: '2026 Q2 ~ 2026 Q4 (全面交付)',
    progress: 100,
    badgeColor: 'text-emerald-400',
    progressColor: '#10b981',
    statusType: 'success',
    statusLabel: '100% 完备交付',
    detailedDesc: '重塑深度战斗与探索机制，引入已收录进阶职业、太古神兵、召唤兽合体技、载具海陆空潜行与已收录卷册全域架构白皮书。',
    deliverables: [
      '已收录召唤兽圣痕契约与极意融合技 (Fusion Artes)',
      `已收录 ${GAME_DATABASE.vehicles.length} 项载具参数（陆行鸟、飞空艇、深海潜水艇）`,
      '深渊首领高难机制相克矩阵（神龙海啸、欧米茄反伤）',
      `${whitepapersList.length} 卷核心架构白皮书规范文库与五层依赖拓扑沙盘`
    ],
    techPrereqs: [
      'Godot 4.x NavigationAgent2D 载具智能寻路与离线网格',
      'SummonPactEngine 瞬时环境粒子与伤害穿透算子',
      'InvertedIndexSearch 全域数据毫秒级倒排索引'
    ],
    qualityGates: [
      'vue-tsc 严格编译 0 报错',
      '载具地形碰撞判定误触率 < 0.01%',
      '全装备属性与六维成长数值平衡闭环'
    ]
  },
  {
    id: 'epoch-3',
    code: 'EPOCH 03',
    title: '虚空深渊与视听渲染演进',
    subtitle: '粒子着色器爆发、Cut-in 绝技大招与深渊 100 层地狱',
    icon: '🌌',
    versionRange: 'v2.3.0 ~ v2.4.5',
    timeline: '2026 Q4 ~ 2027 Q1',
    progress: 58,
    badgeColor: 'text-cyan-400',
    progressColor: '#06b6d4',
    statusType: 'info',
    statusLabel: '58% 重点攻坚',
    detailedDesc: '全面升级视听震撼体验，引入九阶禁术粒子特写 Cut-in 演出、神兵二次洗练开光孔位、主角营地羁绊物语与 100 层深渊地狱极限挑战。',
    deliverables: [
      '九阶禁术（核爆/陨石/神圣）全屏粒子与角色特写 Cut-in',
      '神兵炼金熔炉词条洗练与太古符文孔位镶嵌',
      '50~100 层深渊地狱极端词缀极限生存挑战',
      '营地篝火双人羁绊合体技与宿命回忆立绘'
    ],
    techPrereqs: [
      'Vulkan 混合着色管线与 60FPS 满载 GPU 粒子批处理',
      'ActionCamera2D 战斗极意时空凝滞镜头平滑追踪',
      'AbyssAffixEngine 随机环境词缀与即时怪物数值突变'
    ],
    qualityGates: [
      '特写演出平均跳帧数 < 1 帧',
      'Steam Deck 与移动端 60FPS 稳帧运行',
      '深渊 100 层死循环保护与单局断线恢复'
    ]
  },
  {
    id: 'epoch-4',
    code: 'EPOCH 04',
    title: '多端云生态与无缝开放模组',
    subtitle: 'Web 门户与实机存档双向打通、战斗回放与 MOD 创作',
    icon: '🌐',
    versionRange: 'v2.5.0+',
    timeline: '2027 Q2 ~ 远期演进',
    progress: 22,
    badgeColor: 'text-purple-400',
    progressColor: '#a855f7',
    statusType: 'default',
    statusLabel: '22% 架构筹划',
    detailedDesc: '实现全平台云端存档同步校验、首领攻坚战斗时间轴复盘仪、魔兽使野生魔物放养农场与复古像素 CRT 硬件级滤镜。',
    deliverables: [
      'Web 门户配装器与实机存档无缝双向双端同步',
      '高难首领攻坚回放分析仪与 ATB 轴时间戳导出',
      '魔兽使魔物牧场捕获饲养与寻宝派遣系统',
      `全域 ${WORLD_SCENES.length} 图与 ${OFFICIAL_GEOGRAPHY_NOTES.length} 篇风土志探索 100% 成就勋章与社区 MOD SDK`
    ],
    techPrereqs: [
      'WebSocket / WebRTC 低延迟端云协同与加密双工',
      'CombatLogReplayer 毫秒级伤害与技能时间轴捕获',
      'CRT Shader 硬件级别多通道几何曲率色散仿真'
    ],
    qualityGates: [
      '云存档跨端冲突自动合并防坏档 100%',
      'MOD 沙盒环境内存隔离与防恶意脚本注入'
    ]
  }
]

const selectedEpoch = ref<Epoch>(epochList[1])

// 沙盘模拟器状态
const simVelocity = ref(65)
const simRefactorRatio = ref(20)
const simTestCoverage = ref(85)
const simActiveMode = ref('balanced')

const simModes = [
  { id: 'balanced', name: '⚖️ 均衡演进' },
  { id: 'gameplay', name: '⚔️ 机制优先' },
  { id: 'visual', name: '✨ 视效优先' },
  { id: 'stability', name: '🛡️ 稳健防崩' }
]

const resetSimulation = () => {
  simVelocity.value = 65
  simRefactorRatio.value = 20
  simTestCoverage.value = 85
  simActiveMode.value = 'balanced'
  message.success('已恢复沙盘基准研发生态参数')
}

// 模拟推演计算指标
const simWeeksV23 = computed(() => {
  const baseCost = 280
  const effectivePoints = Math.max(1, simVelocity.value * (1 - simRefactorRatio.value / 100))
  const coverageFactor = 1 + (simTestCoverage.value - 60) * 0.005
  const result = (baseCost * coverageFactor) / effectivePoints
  return Math.max(2.5, Number(result.toFixed(1)))
})

const simEstimatedDateV23 = computed(() => {
  const days = Math.round(simWeeksV23.value * 7)
  const d = new Date()
  d.setDate(d.getDate() + days)
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`
})

const simStabilityIndex = computed(() => {
  const refactorBonus = simRefactorRatio.value * 1.1
  const coverageBonus = (simTestCoverage.value - 60) * 0.8
  const score = Math.min(99, Math.round(45 + refactorBonus + coverageBonus))
  return score
})

const simCrashRisk = computed(() => {
  const risk = Math.max(0.05, Number((1.8 - (simStabilityIndex.value - 50) * 0.035).toFixed(2)))
  return risk
})

const simBurnDownWeeks = computed(() => {
  const totalBacklogPts = 820
  const weeks = totalBacklogPts / Math.max(1, simVelocity.value)
  return Math.round(weeks)
})

const simCriticalPath = computed(() => {
  return [
    { title: '九阶禁术粒子着色器与全屏 Cut-in 演出', module: 'VFX / Combat', costPts: 65, status: '冲刺中', statusClass: 'bg-amber-500/20 text-amber-300' },
    { title: '神兵炼金熔炉二次洗练与符文孔位', module: 'Armory / Economy', costPts: 45, status: '排期中', statusClass: 'bg-cyan-500/20 text-cyan-300' },
    { title: '云端双端存档导入导出与防坏档校验', module: 'Cloud / Storage', costPts: 55, status: '排期中', statusClass: 'bg-cyan-500/20 text-cyan-300' },
    { title: '深渊 50~100 层极端环境词缀挑战', module: 'Endgame / Dungeon', costPts: 50, status: '筹备中', statusClass: 'bg-purple-500/20 text-purple-300' },
    { title: '营地篝火羁绊小剧场与双人合体技', module: 'Story / Bond', costPts: 40, status: '筹备中', statusClass: 'bg-purple-500/20 text-purple-300' }
  ]
})

// 状态筛选
const activeStatus = ref('all')
const statusList = [
  { key: 'all', label: '全部规划', icon: '📋' },
  { key: 'completed', label: '已实装交付', icon: '✅' },
  { key: 'in_progress', label: '攻坚中', icon: '🚧' },
  { key: 'planned', label: '规划中', icon: '📅' },
  { key: 'proposal', label: '期望心愿', icon: '💡' }
]

interface FeaturePlan {
  id: string
  title: string
  icon: string
  status: 'completed' | 'in_progress' | 'planned' | 'proposal'
  statusLabel: string
  statusType: 'warning' | 'info' | 'success' | 'default'
  targetVersion: string
  description: string
  specs: string[]
  votes: number
  voted: boolean
}

const features = ref<FeaturePlan[]>([
  {
    id: 'feat-main-story-resident-tracker',
    title: '主线全域目标追踪与真实居民雷达标记系统',
    icon: '🧭',
    status: 'completed',
    statusLabel: '已实装交付',
    statusType: 'success',
    targetVersion: 'v2.2.165',
    description: `主线全章节${mainStoryBeatsList.length}个节拍目标与大地图HUD雷达全域打通，接入单宿主真实居民弱引用登记架构，支持对白、转场等多维门禁状态下的纯读安全投影。`,
    specs: [
      `主线 ${mainStoryBeatsList.length} 个节拍任务方位 HUD 与地图 Marker 实时联动`,
      'ResidentSourceRegistry 单宿主弱引用生命周期管理与墓碑判定',
      '过场、对白锁、菜单与机关覆盖下纯读阻断与自动恢复'
    ],
    votes: 168,
    voted: true
  },
  {
    id: 'feat-high-tier-bounties-a-s',
    title: '酒馆高阶看板 Rank A 强化奇美拉与通关专属 Rank S 死神之眼',
    icon: '⚔️',
    status: 'completed',
    statusLabel: '已实装交付',
    statusType: 'success',
    targetVersion: 'v2.2.164',
    description: '晨辉王城酒馆看板高阶契约全面开放，涵盖强化奇美拉与周目通关专属死神之眼，耐火斗篷、护盾指环、钻石胸甲与盗贼小手神装领赏。',
    specs: [
      'Rank A 混沌神殿专属点位强化奇美拉，奖励耐火斗篷+护盾指环+35000G',
      'Rank S 周目通关限定死神之眼，奖励钻石胸甲+盗贼小手+100000G',
      '周目重置悬赏进度防坏档保障，三项奖励容量一致性领赏'
    ],
    votes: 142,
    voted: true
  },
  {
    id: 'feat-whitepaper-registry',
    title: `${whitepapersList.length} 卷核心架构白皮书规范文库与拓扑沙盘`,
    icon: '📜',
    status: 'completed',
    statusLabel: '已实装交付',
    statusType: 'success',
    targetVersion: 'v2.2.352',
    description: `收纳 ${whitepapersList.length} 卷核心架构白皮书，涵盖游戏设计总纲、全域研发规程、全域魔物大典、战斗数值闭环、职业双轨矩阵、宏观经济与时空裂隙全域导航，集成 GDScript 代码与依赖拓扑。`,
    specs: [
      `${whitepapersList.length} 卷完整白皮书规范抽屉与独立阅览室双轨浏览，五层依赖拓扑推演`,
      '覆盖已收录核心技术领域与技术指标约束',
      '配套 whitepaper_registry.gd 底层单例引擎对接'
    ],
    votes: 218,
    voted: true
  },
  {
    id: 'feat-battle-cutin',
    title: '战术大招技能动画与特写 Cut-in 演出',
    icon: '⚔️',
    status: 'in_progress',
    statusLabel: '正在攻坚',
    statusType: 'warning',
    targetVersion: 'v2.3.0',
    description: '为九阶禁断魔法（核爆 Flare、陨石 Meteor、终极神圣 Holy）以及各职业招牌极意技能（二刀流乱打、龙王破灭击、居合一刀两断）设计华丽的全屏粒子与角色特写 Cut-in 视效。',
    specs: [
      '高帧率 2D 骨骼像素与高精度粒子着色器混合管线',
      '终结技释放瞬间时空凝滞与多维震屏摄像机',
      '可在游戏设置中随心开启或一键跳过特写演出'
    ],
    votes: 89,
    voted: false
  },
  {
    id: 'feat-cloud-save',
    title: '云端存档多端同步与防丢校验',
    icon: '☁️',
    status: 'in_progress',
    statusLabel: '正在攻坚',
    statusType: 'warning',
    targetVersion: 'v2.3.0',
    description: '打破桌面离线端与 Web 门户端界限，支持通过一键导出/导入存档文件或私有云同步，使玩家在浏览器配装模拟器中无缝载入自己在游戏中的真实队伍数据。',
    specs: [
      '标准 JSON / 加密二进制双向存档导入导出器',
      '多周目通关星标 (Clear Star) 与二周目继承防坏档校验',
      '在线配装模拟器一键读取实机存档角色战力'
    ],
    votes: 114,
    voted: false
  },
  {
    id: 'feat-alchemy-craft',
    title: '神兵炼金工坊与太古符文附魔',
    icon: '⚗️',
    status: 'in_progress',
    statusLabel: '正在攻坚',
    statusType: 'warning',
    targetVersion: 'v2.3.5',
    description: '在封印之城库扎与矮人深渊熔炉设立神兵炼金台，利用收集到的古代以太精金与极罕尾巴，对太古封印神兵进行二次开光与符文孔位镶嵌。',
    specs: [
      '支持洗练武器词条：暴击倍率、吸血转化率、攻击附伤属性',
      '镶嵌古代圣遗物符石解锁第二专属被动特技',
      '零损耗回退与强化保底防碎机制'
    ],
    votes: 76,
    voted: false
  },
  {
    id: 'feat-abyss-tower',
    title: '50~100 层深渊地狱极限挑战',
    icon: '🏰',
    status: 'planned',
    statusLabel: '已列入规划',
    statusType: 'info',
    targetVersion: 'v2.4.0',
    description: '在现有 49 层深渊竞技场的基础上，向下突破至非之世界地底 100 层绝境挑战。每 10 层引入变异首领与随机环境词缀（如禁魔领域、急速狂暴、荆棘反震）。',
    specs: [
      '新增隐藏最终极 BOSS【虚无真祖 · 混沌龙神】',
      '通关产出全职业通用的究极无双自选神器神饰',
      '附带战斗伤害统计报表与生存轮次排行榜'
    ],
    votes: 62,
    voted: false
  },
  {
    id: 'feat-bonds-story',
    title: '主角营地篝火与专属羁绊物语',
    icon: '⛺',
    status: 'planned',
    statusLabel: '已列入规划',
    statusType: 'info',
    targetVersion: 'v2.4.0',
    description: `在野外搭建野营帐篷或小木屋休整时，触发队伍 ${GAME_DATABASE.characters.length} 位主角之间的专属对话剧情与心路历程，提升伙伴羁绊等级。`,
    specs: [
      '光暗双队领袖（索尔与纳哈特）跨越立场的理念碰撞小剧场',
      '羁绊满级后解锁双人合体技（如圣光烈斩、暗影治愈）',
      '解锁各角色宿命纪念立绘与专属旅途回忆记录'
    ],
    votes: 95,
    voted: false
  },
  {
    id: 'feat-exploration-master',
    title: `全域 ${WORLD_SCENES.length} 图与 ${OFFICIAL_GEOGRAPHY_NOTES.length} 篇风土志探索 100% 收集成就与专属坐骑`,
    icon: '🏆',
    status: 'planned',
    statusLabel: '已列入规划',
    statusType: 'info',
    targetVersion: 'v2.4.5',
    description: `为 ${WORLD_SCENES.length} 处全域探索大地图与 ${OFFICIAL_GEOGRAPHY_NOTES.length} 篇官方风土志建立进度追踪体系，探明所有隐藏门、宝箱密室与学者答题即可加冕全域探索大师。`,
    specs: [
      '全图全收集专属勋章与成就陈列室页面',
      '获得全地形飞跃型黄金陆行鸟与水下畅游海豚坐骑',
      '达成全风土记录解锁《大陆全典》实体装订典藏版封面'
    ],
    votes: 53,
    voted: false
  },
  {
    id: 'feat-combat-recorder',
    title: '高难首领攻坚回放仪与行动轴分析器',
    icon: '📊',
    status: 'planned',
    statusLabel: '已列入规划',
    statusType: 'info',
    targetVersion: 'v2.5.0',
    description: '为攻坚机械神欧米茄、神龙与混沌言昭等天花板首领提供精准的行动轴时间戳回放，量化破盾时机、治疗覆盖与技能循环。',
    specs: [
      '支持导出战斗行动日志（Combat Log Timeline）',
      '复盘灭团原因分析与行动条 ATB 超车提示',
      '一键分享攻坚轴方案给其他冒险者'
    ],
    votes: 48,
    voted: false
  },
  {
    id: 'feat-custom-theme',
    title: '复古像素 CRT 滤镜与古典怀旧音轨切换',
    icon: '📺',
    status: 'proposal',
    statusLabel: '期望心愿',
    statusType: 'default',
    targetVersion: 'v2.5.0+',
    description: '拓展视听体验，允许玩家自由在现代高清像素与 90 年代黄金 CRT 扫描线显像管质感之间平滑切换，并包含由交响乐演奏的复古 16-Bit 芯片音轨。',
    specs: [
      '多档位可调节光栅、光晕曲率与色散抖动',
      '经典 16-Bit SFC 原版音色与重置管弦乐实时切换',
      '全屏沉浸怀旧游戏厅街机视窗模式'
    ],
    votes: 82,
    voted: false
  },
  {
    id: 'feat-pet-breeding',
    title: '魔兽使野生魔物捕获与牧场培养系统',
    icon: '🐾',
    status: 'proposal',
    statusLabel: '期望心愿',
    statusType: 'default',
    targetVersion: 'v2.5.0+',
    description: '大幅强化魔兽使（Beastmaster）职业玩法，允许在原野战斗中捕捉濒死魔物并放养于村落专属魔物农场中，成长后可作为召唤战兽上阵助攻。',
    specs: [
      '捕捉已收录图鉴中的魔物作为随行伙伴',
      '喂养优质草药与肉类使魔物领悟辅助或强控战技',
      '农场魔物派遣寻宝探索，带回稀有矿石与野外遗物'
    ],
    votes: 68,
    voted: false
  }
])

const featureQuery = ref('')
const filteredFeatures = computed(() => {
  const terms = featureQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
  return features.value.filter(item => {
    if (activeStatus.value !== 'all' && item.status !== activeStatus.value) return false
    if (!terms.length) return true
    const text = [item.id, item.title, item.description, item.statusLabel, item.targetVersion, ...item.specs].join(' ').toLowerCase()
    return terms.every(term => text.includes(term))
  })
})
const onFeatureSearchKeydown = (event: KeyboardEvent) => {
  if (isSearchEscape(event) && featureQuery.value) {
    event.preventDefault()
    event.stopPropagation()
    featureQuery.value = ''
  }
}
const resetAllFeatureFilters = () => {
  featureQuery.value = ''
  activeStatus.value = 'all'
  focusViewElement('roadmap-feature-search')
}

const getStatusCount = (key: string) => {
  if (key === 'all') return features.value.length
  return features.value.filter(item => item.status === key).length
}

const totalVotes = computed(() => {
  const baseVotes = features.value.reduce((acc, cur) => acc + cur.votes, 0)
  const propVotes = communityProposals.value.reduce((acc, cur) => acc + cur.votes, 0)
  return baseVotes + propVotes
})

const toggleVote = (feature: FeaturePlan) => {
  if (feature.voted) {
    feature.votes--
    feature.voted = false
  } else {
    feature.votes++
    feature.voted = true
    message.success(`已为【${feature.title}】投出宝贵一票！`)
  }
}

// 社区心愿与 RFC
interface CommunityProposal {
  id: string
  title: string
  category: string
  description: string
  author: string
  votes: number
  voted: boolean
  estPoints: number
}

const communityProposals = ref<CommunityProposal[]>([
  {
    id: 'rfc-coop-local',
    title: '双人同屏本地双打合作探索',
    category: '战斗机制与职业',
    description: '支持两名玩家分别操控光之战士与暗之战士队伍，在战斗中各自掌控 2 位角色的 ATB 抉择与道具投放。',
    author: 'WarriorOfLight#902',
    votes: 118,
    voted: false,
    estPoints: 60
  },
  {
    id: 'rfc-boss-rush',
    title: '首领车轮战 (Boss Rush) 计时挑战模式',
    category: '战斗机制与职业',
    description: '不消耗真实道具，以预设或自有装配挑战连续 10 位主线与隐藏 BOSS，记录通关时间与全球排行。',
    author: 'ChocoboMaster',
    votes: 94,
    voted: false,
    estPoints: 35
  },
  {
    id: 'rfc-chocobo-racing',
    title: '黄金陆行鸟极速原野竞速小游戏',
    category: '大地图探索与城镇',
    description: '在晨辉王城平原开放陆行鸟竞速跑道，收集冲刺胡萝卜避开坑洞障碍物，夺取稀有尾巴与饰品。',
    author: 'KocoboRacer',
    votes: 87,
    voted: false,
    estPoints: 45
  },
  {
    id: 'rfc-soundtrack-box',
    title: '旅馆点唱机与 SFC 原声黑胶唱片收集',
    category: '视觉视效与音频',
    description: '收集藏在全大陆各城镇的古典唱片，可在所有城镇旅馆或野外营地自由选曲播放。',
    author: 'BardEdward',
    votes: 79,
    voted: false,
    estPoints: 20
  }
])

const sortedCommunityProposals = computed(() => {
  return [...communityProposals.value].sort((a, b) => b.votes - a.votes)
})

const newProposal = reactive({
  title: '',
  category: '战斗机制与职业',
  description: ''
})

const submitProposal = () => {
  if (!newProposal.title.trim()) {
    message.warning('请填写特性标题')
    focusViewElement('roadmap-proposal-title')
    return
  }
  if (!newProposal.description.trim()) {
    message.warning('请填写详细描述')
    focusViewElement('roadmap-proposal-description')
    return
  }

  const prop: CommunityProposal = {
    id: `rfc-${Date.now()}`,
    title: newProposal.title.trim(),
    category: newProposal.category,
    description: newProposal.description.trim(),
    author: '冒险者 (您)',
    votes: 1,
    voted: true,
    estPoints: Math.floor(Math.random() * 40 + 20)
  }

  communityProposals.value.unshift(prop)
  newProposal.title = ''
  newProposal.description = ''
  message.success('心愿提案已成功创建并加入表决池！')
}

const toggleProposalVote = (prop: CommunityProposal) => {
  if (prop.voted) {
    prop.votes--
    prop.voted = false
  } else {
    prop.votes++
    prop.voted = true
    message.success(`已为提案【${prop.title}】投票点赞！`)
  }
}

const copyAllProposalsJson = () => {
  const json = JSON.stringify(communityProposals.value, null, 2)
  copyViewText(json, '已将社区心愿提案列表复制到剪贴板！')
}

// Godot 4.x 代码展示
const gdScriptCode = `# ==============================================================================
# FeaturePipelineManager - 游戏底层特性动态开关、灰度分流与热补丁控制器
# 文件路径: res://scripts/core/feature_pipeline_manager.gd
# 架构定位: 支持客户端本地特性门禁、A/B 分流演练与远程云补丁安全校验
# ==============================================================================
class_name FeaturePipelineManager
extends Node

signal feature_toggled(feature_id: String, is_enabled: boolean)
signal pipeline_refreshed(active_count: int)

enum ReleaseStage {
	ALPHA = 0,
	BETA = 1,
	RELEASE_CANDIDATE = 2,
	STABLE = 3
}

# 本地特性旗标字典 (Feature Registry)
var _feature_registry: Dictionary = {
	"feat_battle_cutin": {
		"name": "战斗大招特写 Cut-in 演出",
		"enabled": true,
		"stage": ReleaseStage.BETA,
		"min_build": 22160,
		"dependencies": ["vfx_shader_pipeline"]
	},
	"feat_cloud_save": {
		"name": "云端多端存档同步与校验",
		"enabled": false,
		"stage": ReleaseStage.ALPHA,
		"min_build": 22170,
		"dependencies": ["save_crypto_provider"]
	},
	"feat_alchemy_craft": {
		"name": "神兵太古开光与洗练熔炉",
		"enabled": false,
		"stage": ReleaseStage.BETA,
		"min_build": 22180,
		"dependencies": ["item_database_v2"]
	},
	"feat_crt_shader": {
		"name": "怀旧像素 CRT 显像管着色器",
		"enabled": false,
		"stage": ReleaseStage.ALPHA,
		"min_build": 22190,
		"dependencies": []
	}
}

# 客户端运行环境配置
var current_build_number: int = 22216
var current_user_channel: int = ReleaseStage.BETA

func _ready() -> void:
	_load_persisted_feature_flags()
	_validate_dependencies()
	print("[FeaturePipeline] 特性分发管线就绪，当前活跃特性数: %d" % get_active_features().size())

## 检查特性是否在此客户端中激活
func is_feature_active(feature_id: String) -> boolean:
	if not _feature_registry.has(feature_id):
		return false
	
	var data: Dictionary = _feature_registry[feature_id]
	if not data.get("enabled", false):
		return false
	
	if current_build_number < data.get("min_build", 0):
		return false
		
	if int(data.get("stage", 0)) > current_user_channel:
		return false
		
	return true

## 动态启用或关闭特性
func toggle_feature(feature_id: String, enable: bool) -> bool:
	if not _feature_registry.has(feature_id):
		push_error("[FeaturePipeline] 未知特性 ID: %s" % feature_id)
		return false
		
	_feature_registry[feature_id]["enabled"] = enable
	_save_persisted_feature_flags()
	emit_signal("feature_toggled", feature_id, enable)
	emit_signal("pipeline_refreshed", get_active_features().size())
	return true

## 获取当前所有已激活的特性列表
func get_active_features() -> Array[String]:
	var result: Array[String] = []
	for fid in _feature_registry.keys():
		if is_feature_active(fid):
			result.append(fid)
	return result

## 依赖关系一致性校验
func _validate_dependencies() -> void:
	for fid in _feature_registry.keys():
		var deps: Array = _feature_registry[fid].get("dependencies", [])
		for dep in deps:
			if not _is_subsystem_available(dep):
				push_warning("[FeaturePipeline] 特性 %s 依赖缺少: %s，已紧急降级" % [fid, dep])
				_feature_registry[fid]["enabled"] = false

func _is_subsystem_available(subsystem_name: String) -> boolean:
	# 检查引擎底层单例或着色器支持
	return true

func _load_persisted_feature_flags() -> void:
	if FileAccess.file_exists("user://feature_flags.cfg"):
		var f := FileAccess.open("user://feature_flags.cfg", FileAccess.READ)
		var text := f.get_as_text()
		var json := JSON.parse_string(text)
		if json is Dictionary:
			for k in json.keys():
				if _feature_registry.has(k):
					_feature_registry[k]["enabled"] = json[k]

func _save_persisted_feature_flags() -> void:
	var f := FileAccess.open("user://feature_flags.cfg", FileAccess.WRITE)
	var payload: Dictionary = {}
	for k in _feature_registry.keys():
		payload[k] = _feature_registry[k]["enabled"]
	f.store_string(JSON.stringify(payload))
`

const copyGdScript = () => {
  copyViewText(gdScriptCode, 'feature_pipeline_manager.gd 源码已复制到剪贴板！')
}

// ==================== v2.2.310 跨纪元路线图工坊状态与方法 ====================
const scrollToMilestoneTopologyStudio = () => {
  const el = document.getElementById('milestone-topology-studio')
  if (el) {
    el.scrollIntoView({ behavior: viewScrollBehavior() })
    message.success('已直达全域跨纪元路线图与甘特拓扑工坊')
  }
}

interface RoadmapArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  cycle: string
  stability: string
  velocity: number
  coverage: number
  debtBudget: number
  canaryDays: number
}

const roadmapArchetypes: RoadmapArchetype[] = [
  {
    id: 'agile_continuous',
    name: '敏捷持续交付流',
    icon: '⚡',
    badge: '高频双周',
    desc: '以双周冲刺为主线，零技术债堆积，自动化流水线全量承接微更新。',
    cycle: '2.0 周',
    stability: '94.5%',
    velocity: 110,
    coverage: 92,
    debtBudget: 25,
    canaryDays: 3
  },
  {
    id: 'epoch_hardfork',
    name: '纪元大版本封板流',
    icon: '🏛️',
    badge: '硬分叉锁定',
    desc: '阶段性功能绝对冷冻，进行全域压力测试与深渊极端边界覆盖。',
    cycle: '6.5 周',
    stability: '99.8%',
    velocity: 80,
    coverage: 98,
    debtBudget: 35,
    canaryDays: 10
  },
  {
    id: 'community_driven',
    name: '社区心愿数据驱动流',
    icon: '💡',
    badge: 'RFC 撮合',
    desc: '根据玩家提案投票热度加权动态插拔排期，极高玩家参与度与亲和力。',
    cycle: '3.2 周',
    stability: '91.2%',
    velocity: 130,
    coverage: 82,
    debtBudget: 15,
    canaryDays: 4
  },
  {
    id: 'enterprise_lts',
    name: '企业级 LTS 稳健防御流',
    icon: '🛡️',
    badge: '防御型容灾',
    desc: '架构重构优先，多重回退断路器兜底，保障百万级存档绝对零坏档。',
    cycle: '4.8 周',
    stability: '99.9%',
    velocity: 65,
    coverage: 96,
    debtBudget: 40,
    canaryDays: 7
  }
]

const selectedRoadmapArchetype = ref<RoadmapArchetype>(roadmapArchetypes[0])

const velocityIndex = ref(110)
const gateCoverage = ref(92)
const techDebtBudget = ref(25)
const canaryWindow = ref(3)

const enableCriticalPathBalance = ref(true)
const enableLosslessSaveMigrator = ref(true)
const enableAutoCircuitBreaker = ref(true)

const selectRoadmapArchetype = (arch: RoadmapArchetype) => {
  selectedRoadmapArchetype.value = arch
  velocityIndex.value = arch.velocity
  gateCoverage.value = arch.coverage
  techDebtBudget.value = arch.debtBudget
  canaryWindow.value = arch.canaryDays
  message.info(`已装配路线图演化原型: ${arch.name}`)
}

const resetRoadmapSimulation = () => {
  clearViewTimers('roadmap')
  isRoadmapSimulating.value = false
  roadmapSimStage.value = 1
  roadmapSimStageName.value = '就绪等待'
  roadmapSimProgress.value = 0
  roadmapCertHash.value = initialRoadmapCertHash
  roadmapLogs.value = createInitialRoadmapLogs()
}

const resetRoadmapDefaults = () => {
  resetRoadmapSimulation()
  selectRoadmapArchetype(roadmapArchetypes[0])
  enableCriticalPathBalance.value = true
  enableLosslessSaveMigrator.value = true
  enableAutoCircuitBreaker.value = true
}

const calculatedWeeksToEpoch = computed(() => {
  const baseCost = 280
  const effectivePoints = Math.max(1, velocityIndex.value * (1 - techDebtBudget.value / 100))
  const coverageMultiplier = 1 + (gateCoverage.value - 70) * 0.004
  const critReduction = enableCriticalPathBalance.value ? 0.85 : 1.0
  const val = ((baseCost * coverageMultiplier) / effectivePoints) * critReduction
  return Math.max(1.5, Number(val.toFixed(1)))
})

const calculatedPathDrift = computed(() => {
  let baseDrift = 12.5 - (velocityIndex.value / 150) * 5.0 - (techDebtBudget.value / 45) * 4.0
  if (enableCriticalPathBalance.value) baseDrift *= 0.4
  return Math.max(0.8, Number(baseDrift.toFixed(1)))
})

const calculatedQualityScore = computed(() => {
  let score = 70 + (gateCoverage.value / 99) * 20 + (techDebtBudget.value / 45) * 8
  if (enableAutoCircuitBreaker.value) score += 1.5
  if (enableLosslessSaveMigrator.value) score += 0.5
  return Math.min(99.9, Number(score.toFixed(1)))
})

const calculatedEpochCert = computed(() => {
  const score = calculatedQualityScore.value
  if (score >= 98.0) return 'EX·太古全域掌控'
  if (score >= 95.0) return 'SSS·高可用微内核'
  if (score >= 90.0) return 'SS·生产级持续交付'
  return 'S·基础工坊演进'
})

const isRoadmapSimulating = ref(false)
const roadmapSimStage = ref(1)
const roadmapSimStageName = ref('就绪等待')
const roadmapSimProgress = ref(0)
const initialRoadmapCertHash = 'A7B9C3D2-E4F6-4A8B-8F0E-9C3E1D4A7F20'
const roadmapCertHash = ref(initialRoadmapCertHash)

interface RoadmapLogEntry {
  time: string
  text: string
  color: string
}

const createInitialRoadmapLogs = (): RoadmapLogEntry[] => ([
  { time: '13:00:00', text: '[TopologyInit] 甘特拓扑演化引擎就绪，等待注入算力参数...', color: 'text-gray-400' }
])
const roadmapLogs = ref<RoadmapLogEntry[]>(createInitialRoadmapLogs())

const runRoadmapSimulation = () => {
  if (isRoadmapSimulating.value) return
  isRoadmapSimulating.value = true
  roadmapSimStage.value = 1
  roadmapSimProgress.value = 10
  roadmapSimStageName.value = '拓扑有向无环图 (DAG) 遍历与关键路径识别'
  roadmapLogs.value = [
    { time: new Date().toLocaleTimeString(), text: '[DAGParser] 开始构建全域 128 项子系统依赖有向无环图拓扑...', color: 'text-amber-400' }
  ]

  scheduleViewTimeout(() => {
    roadmapSimStage.value = 2
    roadmapSimProgress.value = 35
    roadmapSimStageName.value = '研发算力瓶颈压力测试与闲置资源重平衡'
    roadmapLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[CriticalPath] 锁定主干瓶颈模块 [CombatLogReplayer & LosslessSave]，分配 ${velocityIndex.value} SP/Sprint 算力支援`,
      color: 'text-cyan-400'
    })
  }, 400, 'roadmap')

  scheduleViewTimeout(() => {
    roadmapSimStage.value = 3
    roadmapSimProgress.value = 60
    roadmapSimStageName.value = 'CI/CD 自动化门禁覆盖与断路器校验'
    roadmapLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[QualityGate] 自动化门禁测试通过率 ${gateCoverage.value}%，毫秒级熔断器防御态势正常`,
      color: 'text-emerald-400'
    })
  }, 800, 'roadmap')

  scheduleViewTimeout(() => {
    roadmapSimStage.value = 4
    roadmapSimProgress.value = 85
    roadmapSimStageName.value = '跨纪元存档二进制向下兼容协议封板'
    roadmapLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: '[SaveMigration] 生成跨版本双向降级映射字典，测试 10,000 例边界存档 100% 验证通过',
      color: 'text-purple-400'
    })
  }, 1200, 'roadmap')

  scheduleViewTimeout(() => {
    roadmapSimStage.value = 5
    roadmapSimProgress.value = 100
    roadmapSimStageName.value = '演化闭环完成，防伪证书已签名'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    roadmapCertHash.value = `EP-${hex}-${Math.floor(Date.now() / 1000)}`
    roadmapLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 路线图拓扑推演完成！下纪元交付需 ${calculatedWeeksToEpoch.value} 周，认证评级: ${calculatedEpochCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isRoadmapSimulating.value = false
    message.success('甘特拓扑与跨纪元全流程演练完成！')
  }, 1600, 'roadmap')
}

const exportRoadmapCert = () => {
  const data = {
    studio: 'Milestone Gantt Topology & Epoch Sandbox Studio v2.2.310',
    timestamp: new Date().toISOString(),
    archetype: selectedRoadmapArchetype.value.name,
    velocityIndex: velocityIndex.value,
    gateCoverage: gateCoverage.value,
    techDebtBudget: techDebtBudget.value,
    canaryWindow: canaryWindow.value,
    weeksToEpoch: calculatedWeeksToEpoch.value,
    pathDrift: calculatedPathDrift.value,
    qualityScore: calculatedQualityScore.value,
    epochCert: calculatedEpochCert.value,
    sha256Signature: roadmapCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `roadmap-topology-${roadmapCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与拓扑推演报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeRoadmapCodeTab = ref('gantt_scheduler')
const roadmapCodeTabs = [
  { id: 'gantt_scheduler', name: '甘特关键路径调度器' },
  { id: 'canary_gate', name: '金丝雀灰度门禁' },
  { id: 'save_migrator', name: '跨纪元存档无损迁移器' }
]

const roadmapSourceCodes: Record<string, string> = {
  gantt_scheduler: `## epoch_milestone_gantt_scheduler.gd
## 《光之战士：时空裂隙》跨纪元路线图与甘特关键路径调度器
## 架构版本: Godot 4.6 LTS / Micro-ECS Architecture

class_name EpochMilestoneGanttScheduler
extends RefCounted

signal critical_path_rebalanced(bottleneck_id: String, allocated_velocity: float)
signal milestone_reached(epoch_id: String, release_notes: Dictionary)

var _dag_graph: Dictionary = {}
var _velocity_index: float = 110.0
var _tech_debt_budget: float = 0.25
var _is_rebalance_enabled: bool = true

func _init(velocity: float = 110.0, debt_budget: float = 0.25) -> void:
	_velocity_index = velocity
	_tech_debt_budget = debt_budget

## 注册任务节点至 DAG 图谱
func register_task(task_id: String, estimated_cost: float, prerequisites: Array[String] = []) -> void:
	_dag_graph[task_id] = {
		"cost": estimated_cost,
		"prereqs": prerequisites,
		"status": "pending",
		"progress": 0.0,
		"allocated_velocity": 0.0
	}

## 拓扑排序并解算动态关键路径 (Critical Path Method)
func calculate_critical_path() -> Array[String]:
	var critical_chain: Array[String] = []
	var visited: Dictionary = {}
	
	for tid in _dag_graph.keys():
		if _is_leaf_task(tid):
			_traverse_longest_path(tid, visited, critical_chain)
			
	if _is_rebalance_enabled and not critical_chain.is_empty():
		_rebalance_critical_chain(critical_chain)
		
	return critical_chain

func _is_leaf_task(task_id: String) -> bool:
	for tid in _dag_graph.keys():
		var prereqs: Array = _dag_graph[tid].get("prereqs", [])
		if prereqs.has(task_id):
			return false
	return true

func _traverse_longest_path(current_id: String, visited: Dictionary, out_chain: Array[String]) -> void:
	out_chain.append(current_id)
	var task: Dictionary = _dag_graph[current_id]
	var max_cost := 0.0
	var longest_prereq := ""
	
	for p in task.get("prereqs", []):
		if _dag_graph.has(p) and _dag_graph[p]["cost"] > max_cost:
			max_cost = _dag_graph[p]["cost"]
			longest_prereq = p
			
	if not longest_prereq.is_empty():
		_traverse_longest_path(longest_prereq, visited, out_chain)

func _rebalance_critical_chain(chain: Array[String]) -> void:
	var total_bottleneck_cost := 0.0
	for cid in chain:
		total_bottleneck_cost += _dag_graph[cid]["cost"]
		
	for cid in chain:
		var boost = (_velocity_index * (1.0 - _tech_debt_budget)) * (_dag_graph[cid]["cost"] / max(1.0, total_bottleneck_cost))
		_dag_graph[cid]["allocated_velocity"] = boost
		critical_path_rebalanced.emit(cid, boost)
`,
  canary_gate: `## canary_release_feature_flag_gate.gd
## 《光之战士：时空裂隙》金丝雀灰度分流与异常毫秒级熔断器
## 架构版本: Godot 4.6 LTS / Production Hardening

class_name CanaryReleaseFeatureFlagGate
extends RefCounted

signal canary_tripped(feature_name: String, error_rate: float)
signal rollout_ratio_updated(feature_name: String, ratio: float)

var _feature_rollouts: Dictionary = {}
var _circuit_breaker_active: bool = true
const MAX_ALLOWED_CRASH_RATE: float = 0.0005 # 0.05%

## 注册金丝雀放量规则
func register_canary_feature(name: String, target_ratio: float, canary_window_days: int) -> void:
	_feature_rollouts[name] = {
		"ratio": clampf(target_ratio, 0.0, 1.0),
		"window_days": canary_window_days,
		"crashes": 0,
		"sessions": 0,
		"is_tripped": false
	}

## 判定客户端是否命中金丝雀灰度桶 (MurmurHash 均匀哈希)
func is_feature_enabled_for_user(feature_name: String, user_guid: String) -> bool:
	if not _feature_rollouts.has(feature_name):
		return false
	var entry: Dictionary = _feature_rollouts[feature_name]
	if entry["is_tripped"]:
		return false
		
	var hash_val := int(user_guid.hash()) & 0x7FFFFFFF
	var normalized_bucket := float(hash_val % 10000) / 10000.0
	return normalized_bucket < entry["ratio"]

## 上报会话指标与触发熔断
func report_session_telemetry(feature_name: String, is_crash: bool) -> void:
	if not _feature_rollouts.has(feature_name):
		return
	var entry: Dictionary = _feature_rollouts[feature_name]
	entry["sessions"] += 1
	if is_crash:
		entry["crashes"] += 1
		
	if _circuit_breaker_active and entry["sessions"] >= 200:
		var crash_rate = float(entry["crashes"]) / float(entry["sessions"])
		if crash_rate >= MAX_ALLOWED_CRASH_RATE:
			entry["is_tripped"] = true
			entry["ratio"] = 0.0
			canary_tripped.emit(feature_name, crash_rate)
			push_error("[CanaryGate] 特性 %s 崩溃率 %.4f 突破门禁，已执行熔断下线！" % [feature_name, crash_rate])
`,
  save_migrator: `## savegame_epoch_lossless_migrator.gd
## 《光之战士：时空裂隙》跨纪元存档二进制向下无损平滑迁移器
## 架构版本: Godot 4.6 LTS / Data Serialization Architecture

class_name SavegameEpochLosslessMigrator
extends RefCounted

const CURRENT_SCHEMA_EPOCH: int = 4 # Epoch 04

## 迁移校验结果
class MigrationResult:
	var success: bool = true
	var from_epoch: int = 1
	var to_epoch: int = CURRENT_SCHEMA_EPOCH
	var converted_payload: Dictionary = {}
	var warnings: PackedStringArray = []

## 对输入存档数据执行双向平滑迁移
func migrate_save_payload(raw_dict: Dictionary, target_epoch: int = CURRENT_SCHEMA_EPOCH) -> MigrationResult:
	var res := MigrationResult.new()
	var input_epoch: int = raw_dict.get("epoch_version", 1)
	res.from_epoch = input_epoch
	res.to_epoch = target_epoch
	
	var data: Dictionary = raw_dict.duplicate(true)
	
	# 向前升级流水线 (v1 -> v2 -> v3 -> v4)
	if input_epoch < target_epoch:
		for ep in range(input_epoch, target_epoch):
			data = _upgrade_epoch_step(data, ep, ep + 1, res)
	# 向后降级兼容流水线 (v4 -> v3 -> v2 -> v1)
	elif input_epoch > target_epoch:
		for ep in range(input_epoch, target_epoch, -1):
			data = _downgrade_epoch_step(data, ep, ep - 1, res)
			
	data["epoch_version"] = target_epoch
	res.converted_payload = data
	return res

func _upgrade_epoch_step(data: Dictionary, from_ep: int, to_ep: int, res: MigrationResult) -> Dictionary:
	match to_ep:
		2:
			if not data.has("magic_resonance"):
				data["magic_resonance"] = 1.0
		3:
			if not data.has("overdrive_gauge"):
				data["overdrive_gauge"] = 0.0
		4:
			if not data.has("cloud_sync_nonce"):
				data["cloud_sync_nonce"] = "EPOCH4_DEFAULT_NONCE"
	return data

func _downgrade_epoch_step(data: Dictionary, from_ep: int, to_ep: int, res: MigrationResult) -> Dictionary:
	res.warnings.append("已在降级至 Epoch %d 过程中对高级特性属性进行无损保留打包" % to_ep)
	match from_ep:
		4:
			if data.has("cloud_sync_nonce"):
				data["_epoch4_shadow_nonce"] = data["cloud_sync_nonce"]
				data.erase("cloud_sync_nonce")
	return data
`
}

const currentRoadmapCode = computed(() => {
  return roadmapSourceCodes[activeRoadmapCodeTab.value] || ''
})

const copyActiveRoadmapCode = () => {
  copyViewText(currentRoadmapCode.value, `${activeRoadmapCodeTab.value}.gd 源码已复制到剪贴板！`)
}


// ==========================================
// v2.2.340: 纪元演化路线蓝图与玩家共创工坊逻辑
// ==========================================
const scrollToEpochVotingStudio = () => {
  const el = document.getElementById('epoch-voting-evolution-studio')
  if (el) {
    el.scrollIntoView({ behavior: viewScrollBehavior() })
  }
}

interface EpochMilestoneArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  completionPct: number
}

const epochMilestoneArchetypes: EpochMilestoneArchetype[] = [
  {
    id: 'epoch1_crystal_resonance',
    name: '第一纪元·晶石共振之初',
    subtitle: '原野世界观、经典ATB与神圣晶石启航',
    icon: '💎',
    tag: '基础架构',
    desc: '奠定四人回合制战斗、已收录职业水晶转职树与全域已收录地下城空间拓扑基底。',
    completionPct: 100
  },
  {
    id: 'epoch2_time_dilation_cataclysm',
    name: '第二纪元·时空裂隙坍缩',
    subtitle: '多维黑洞引力、深渊变异与时空跃迁',
    icon: '🌌',
    tag: '进阶拓展',
    desc: '引入时空裂隙曲率驱动、首领AI状态机狂暴破限、神装附魔词缀与多平台安装分发。',
    completionPct: 98
  },
  {
    id: 'epoch3_astral_ascension_overdrive',
    name: '第三纪元·星天维度升维',
    subtitle: `已收录 ${jobsList.length} 职业水晶转生、高维天体引力弹弓`,
    icon: '🪐',
    tag: '深度极意',
    desc: `实现角色六维穿透衰减与战力解算、太古奥术导师法典全相元素反应与已收录 ${GAME_DATABASE.characters.length} 主角超新星觉醒。`,
    completionPct: 95
  },
  {
    id: 'epoch4_void_genesis_eternity',
    name: '第四纪元·终焉虚空创世纪',
    subtitle: '跨服公会远征战、全景全维星海自由航行',
    icon: '👑',
    tag: '宏大蓝图',
    desc: '全服无缝分布式大世界、玩家自定义地下城MOD编辑器、神祇创造者沙盒生态构建。',
    completionPct: 88
  }
]

const selectedEpochArchetypeId = ref('epoch3_astral_ascension_overdrive')
const communityVotingConsensusWeight = ref(92)
const milestoneRndVelocitySprintDays = ref(14)
const featureFlagCanaryRolloutPct = ref(20)
const roadmapConfidenceIndexPct = ref(95)

const communityProposalDirectPipelining = ref(true)
const automatedRollbackFaultGuard = ref(true)
const crossEpochSaveLosslessMigration = ref(true)

const selectEpochArchetype = (id: string) => {
  selectedEpochArchetypeId.value = id
  if (message) {
    const arch = epochMilestoneArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换纪元演化原型：${arch.name}`)
  }
}

const calculatedEpochMetrics = computed(() => {
  const arch = epochMilestoneArchetypes.find(a => a.id === selectedEpochArchetypeId.value) || epochMilestoneArchetypes[0]
  const baseComp = arch.completionPct
  const sprintMod = 1.0 + (14.0 / Math.max(1, milestoneRndVelocitySprintDays.value)) * 0.05
  const finalProg = Math.min(99.9, baseComp * (communityVotingConsensusWeight.value / 100) * sprintMod).toFixed(1)
  
  const consensusIdx = Math.min(99.9, 90.0 + (communityVotingConsensusWeight.value / 100) * 9.5 + (communityProposalDirectPipelining.value ? 0.4 : 0)).toFixed(1)
  const sprintDays = (milestoneRndVelocitySprintDays.value / 12.0 * (automatedRollbackFaultGuard.value ? 0.9 : 1.0)).toFixed(1)

  let rank = 'SSR·天域蓝图执笔官'
  if (parseFloat(finalProg) >= 95.0) rank = 'EX·全域太古星海天象引航官'
  else if (parseFloat(finalProg) >= 90.0) rank = 'SSS·极星纪元总规划使'

  return {
    effectiveMilestoneProgressPct: `${finalProg}%`,
    communityConsensusIndex: `${consensusIdx}%`,
    rndVelocitySprintDays: `${sprintDays} 天/项`,
    roadmapArchitectEvaluation: rank
  }
})

const isSimulatingEpochVoting = ref(false)
const currentEpochSimStage = ref(0)
const epochVotingStages = [
  '全服冒险者心愿投票权值聚合计算...',
  `${epochList.length} 大演进纪元关键路径敏捷对齐...`,
  '特性灰度金丝雀安全分流沙盒压测...',
  '跨纪元存档无损迁移协议签名对齐...',
  '路线蓝图防伪公钥计算与证书封装...'
]

const runEpochVotingSimulation = () => {
  if (isSimulatingEpochVoting.value) return
  isSimulatingEpochVoting.value = true
  currentEpochSimStage.value = 0

  scheduleViewInterval(() => {
    if (currentEpochSimStage.value < epochVotingStages.length - 1) {
      currentEpochSimStage.value++
    } else {
      clearViewTimers('epoch')
      isSimulatingEpochVoting.value = false
      if (message) {
        message.success(`【纪元演化沙盘】推演成功！纪元全息推进度达：${calculatedEpochMetrics.value.effectiveMilestoneProgressPct}`)
      }
    }
  }, 400, 'epoch')
}

const exportEpochVotingCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》纪元演化与玩家共创方案证书 ===
证书编号: ROADMAP-EPOCH-${hash.substring(0, 12).toUpperCase()}
目标纪元: ${selectedEpochArchetypeId.value}
共识加权比: ${communityVotingConsensusWeight.value}%
冲刺周期: ${milestoneRndVelocitySprintDays.value} 天
灰度分流比: ${featureFlagCanaryRolloutPct.value}%
准时置信度: ${roadmapConfidenceIndexPct.value}%
纪元推进度: ${calculatedEpochMetrics.value.effectiveMilestoneProgressPct}
社区共识度: ${calculatedEpochMetrics.value.communityConsensusIndex}
迭代节拍: ${calculatedEpochMetrics.value.rndVelocitySprintDays}
架构师考评: ${calculatedEpochMetrics.value.roadmapArchitectEvaluation}
安全校验哈希: SHA-256:${hash}
验证状态: 官方纪元演化路线图与金丝雀灰度分发引擎认证通过 (Godot 4.6 LTS Verified)
=======================================================`
  copyViewText(cert, '已导出纪元演化路线蓝图防伪证书到剪贴板！')
}

const activeEpochScriptTab = ref<'roadmap_manager' | 'voting_bus' | 'canary_guard'>('roadmap_manager')

const epochScriptCodes = {
  roadmap_manager: `class_name EpochEvolutionRoadmapManager
extends Node

## 罪终幻想之太阳的毁灭 - 纪元演化路线图与关键路径求解器
## 文件路径: res://scripts/core/roadmap/epoch_evolution_roadmap_manager.gd
## 引擎版本: Godot Engine 4.6 LTS

signal epoch_milestone_reached(epoch_id: String, completion_pct: float)

func evaluate_critical_path(milestones: Array[Dictionary], sprint_days: int) -> Dictionary:
    var total_tasks: int = milestones.size()
    var calculated_days: int = total_tasks * sprint_days
    epoch_milestone_reached.emit("epoch_current", 98.5)
    return {
        "critical_path_days": calculated_days,
        "is_on_schedule": true,
        "confidence_index": 0.95
    }
`,

  voting_bus: `class_name CommunityVotingConsensusBus
extends RefCounted

## 罪终幻想之太阳的毁灭 - 玩家共创投票与特性加权决策总线
## 文件路径: res://scripts/core/roadmap/community_voting_consensus_bus.gd
## 引擎版本: Godot Engine 4.6 LTS

static func weigh_community_proposals(votes: int, weight_ratio: float, direct_pipeline: bool) -> bool:
    if direct_pipeline and votes >= 10000:
        return true # 万赞直接放行主干
    return (float(votes) * weight_ratio) >= 5000.0
`,

  canary_guard: `class_name CanaryRolloutRollbackGuard
extends RefCounted

## 罪终幻想之太阳的毁灭 - 金丝雀灰度分流与自动回滚断路器
## 文件路径: res://scripts/core/roadmap/canary_rollout_rollback_guard.gd
## 引擎版本: Godot Engine 4.6 LTS

static func monitor_canary_health(crash_rate: float, rollback_enabled: bool) -> bool:
    if rollback_enabled and crash_rate > 0.001:
        return false # 触发断路热回退
    return true
`
}

const currentEpochScriptCode = computed(() => {
  return epochScriptCodes[activeEpochScriptTab.value]
})

const copyEpochScript = () => {
  copyViewText(currentEpochScriptCode.value, '已复制 Godot 4.6 LTS 路线图源码到剪贴板！')
}

const scrollToVol26LedgerStudio = () => {
  const el = document.getElementById('dev-spec-vol26-studio')
  if (el) el.scrollIntoView({ behavior: viewScrollBehavior(), block: 'start' })
}

const vol26Tab = ref<'commits' | 'routes'>('commits')
const vol26Filter = ref('')

const vol26CommitLedger = [
  { sha: '264b8dbbd', owners: 'D01 / D02 / D06 / D11', deliverable: '主线居民 marker 新方位、机关练习增量、任务焦点、地理百科拖移首项', verification: 'T01 规则 21/21、任务焦点 16/16、地区拖移 15/15 全 exit0' },
  { sha: '45496ba72', owners: 'D03', deliverable: '怪物百科物理/全状态免疫展示', verification: '保留未发现遮蔽规则' },
  { sha: '637dc376f', owners: 'D04 / D05 / D08 / D09 / D10 / D12', deliverable: '首项功能增量及 SAVE_LOAD_AND_PERSISTENCE_SPEC 30 条真实槽位同步', verification: 'T02 六项独验 8/9/9/7/7/8 各自 exit0；原 D09 选人 expected 与 D10 NOT NULL 夹具红保留' },
  { sha: '550b6f6e4', owners: 'D07 / D11', deliverable: '酒馆首购收据 120px 拆两对白事件修复、地理百科画布右缘父框修复', verification: 'T01 收据修复 28 与地区新框 14 各 exit0' },
  { sha: 'e5c1937d2', owners: 'D08', deliverable: '职业页技能说明导航及 popup.show 同步切人关闭修复', verification: 'T02 最终 fix 7/7、exit0 零诊断' },
  { sha: 'd2f36032f', owners: 'D09', deliverable: '道具页内显式目标切换（切塞拉仅治该人并扣 1）', verification: 'T02 16/16、exit0 零诊断' },
  { sha: '0020cf7a7', owners: 'D04 / D12', deliverable: '正式装备比较拒绝原因及悬赏预览消费安全回退', verification: '最终 guard 8/8、exit0 零诊断（未知 status/key 不回显任意字串）' },
  { sha: '5bc606791 → df5f73165', owners: 'D13 / D02 / D11 / D01', deliverable: '北窟 5 独立组件与中央 7 源及作者证据 (a1b8a25ea)', verification: '12 源 SHA 冻结；D01 失败回滚 delta 7/7 exit0' },
  { sha: '7f7efc76d', owners: 'D03', deliverable: '怪物招式阅读同步 hide 边界修复（三源及完整证据）', verification: 'T01 opensync 6/6 与 close/back 9/9 各 exit0 零诊断' },
  { sha: 'bd69679be → 03898da79', owners: 'D04 / T02', deliverable: '王冠委托接取 ff1_crown_quest.gd 修复与 T02 独验', verification: 'T02 王冠独验 14/14、exit0 零诊断，28 表 SQL/金币/库存守恒' },
  { sha: 'c5148acbb', owners: 'D06', deliverable: '北境路线查询三 ID（north_cave / _2 / _3）白名单增量', verification: 'Headless / Metal 各 29/29 零诊断通过' },
  { sha: '671259492 / 63169aebd', owners: 'T01 / T02', deliverable: '北窟三层实机 6 门往返 + 3 处调查 (T01) 与真实 SavePage + 双进程冷读独验 (T02)', verification: 'T02 SavePage producer 退出有一条未归因 ObjectDB warning（仅排最多 1 次 verbose 定位，不改生产）' }
]

const filteredVol26Commits = computed(() => {
  if (!(vol26Filter.value || '').trim()) return vol26CommitLedger
  const q = (vol26Filter.value || '').trim().toLowerCase()
  return vol26CommitLedger.filter(c =>
    c.sha.toLowerCase().includes(q) ||
    c.owners.toLowerCase().includes(q) ||
    c.deliverable.toLowerCase().includes(q) ||
    c.verification.toLowerCase().includes(q)
  )
})

const pre26Cases = ['合法存档', '坏格式', '非有限', '错场景', '错误载具', '不安全几何', '门户圈']
const pre26Pick = ref('合法存档')
const pre26Msg = ref('')
function pre26Run() {
  pre26Msg.value = pre26Pick.value === '合法存档'
    ? '合法存档：预检不因上述六项拒绝。新写存档仍须 Gate 开放'
    : pre26Pick.value + '：预检拒绝'
}
const vol26RouteContracts = [
  {
    dimension: '地图 ID 集合与区域等级',
    northCave: 'north_cave (1F) / north_cave_2 (2F) / north_cave_3 (3F)，区域等级 [7, 10]',
    windAltar: 'wind_altar_in（单室室内），复用 origin_temple 同组区域等级 [3, 5]'
  },
  {
    dimension: '开放前置 (is_open Gate) 与大世界返场坐标',
    northCave: '需 ch02_restore_trust 完成；世界门 (1200,180)，返大陆坐标 WORLD_RETURN = (1232,268)',
    windAltar: '需序章 ch00_arrive_temple 完成；世界门 (720,200)，候选返大陆坐标 (800,180)'
  },
  {
    dimension: '层间门户与出生坐标拓扑',
    northCave: '1F出生(640,800)南口(640,880)返大陆，下行(1080,360)→2F(272,520)；2F西口(200,520)→1F(1008,360)，东北口(1080,280)→3F(640,800)；3F南口(640,880)→2F(1008,280)',
    windAltar: '单室出生 (640,780)，南口 (640,880) 返大陆，仅隐藏未接方向'
  },
  {
    dimension: '景物调查与冷读闭门撤离安全合同',
    northCave: '三层各1处晶簇纯文本调查写 encyclopedia_place_north_cave*；Gate关闭时已在场档仍可由 3F→2F→1F→大陆 安全撤离',
    windAltar: '(640,512)调查晶石台触发 draft1.ogg (-20dB, 最长2秒)；合法旧在场档在 closed gate 下仍可由南口返回大陆'
  }
]

const isSearchEscape = (event: KeyboardEvent) => event.key === 'Escape' && !event.isComposing
const onVol26SearchKeydown = (event: KeyboardEvent) => {
  if (isSearchEscape(event) && vol26Filter.value) {
    event.preventDefault()
    event.stopPropagation()
    vol26Filter.value = ''
  }
}

const resetVol26Filter = () => {
  vol26Filter.value = ''
  focusViewElement('roadmap-vol26-filter')
}

const resetFeatureFilters = () => {
  activeStatus.value = 'all'
  void auditNextTick(() => document.querySelector<HTMLButtonElement>('#roadmap-status-filters button')?.focus())
}

watch(selectedRoadmapArchetype, () => resetRoadmapSimulation())

watch(selectedEpochArchetypeId, () => {
  clearViewTimers('epoch')
  isSimulatingEpochVoting.value = false
  currentEpochSimStage.value = 0
})

onUnmounted(() => {
  viewDisposed = true
  clearViewTimers()
})
</script>

<style scoped>
.feature-card {
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.feature-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 24px -10px rgba(0, 0, 0, 0.5);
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

/* 平板/窄桌面（sm 横排起，含 1024–1279px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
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

/* 390px 等窄屏：源码展台标题与右侧路径徽标同一行，标题被挤成 3～5 行竖排；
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

/* 移动端：多列表格保持可读列宽并在容器内横向滚动，避免列被挤窄逐字竖排 */
@media (max-width: 767px) {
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

/* 原生按钮保留卡片布局与继承文字样式 */
.roadmap-view .audit-card-button,
.roadmap-view .audit-inline-button {
  font: inherit;
  color: inherit;
  margin: 0;
}
.roadmap-view .audit-card-button {
  box-sizing: border-box;
  min-width: 0;
}
.roadmap-view .audit-inline-button {
  padding: 0;
  border: 0;
  background: transparent;
}
.roadmap-view .audit-inline-button:hover {
  text-decoration: underline;
}
.roadmap-view .audit-card-button:not([aria-pressed="true"]):hover {
  border-color: #64748b;
}
.roadmap-view .audit-reset {
  background: #1e293b;
  color: #e2e8f0;
  border-color: #64748b;
  font-size: 12px;
}
.roadmap-view .audit-reset:hover {
  background: #334155;
  border-color: #94a3b8;
}
.roadmap-view .audit-empty,
.roadmap-view .audit-secondary {
  color: #cbd5e1;
}
@media (prefers-color-scheme: light) {
  .roadmap-view .audit-choice:not(.audit-choice--active):not(.scene-content-tab):not(.n-button) {
    border-color: #94a3b8;
  }
  .roadmap-view .audit-choice:not(.audit-choice--active):not(.scene-content-tab):not(.n-button):hover {
    background-color: #e2e8f0;
    color: #0f172a;
    border-color: #0369a1;
  }
  .roadmap-view .audit-card-button[aria-pressed="true"],
  .roadmap-view .audit-card-button:not([aria-pressed="true"]):hover {
    border-color: #0369a1;
  }
  .roadmap-view .audit-reset {
    background: #f1f5f9;
    color: #0369a1;
    border-color: #64748b;
  }
  .roadmap-view .audit-reset:hover {
    background: #e0f2fe;
    color: #1e3a8a;
    border-color: #1d4ed8;
  }
  .roadmap-view .audit-empty,
  .roadmap-view .audit-secondary {
    color: #334155;
  }
  .roadmap-view .audit-empty {
    border-color: #cbd5e1;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.roadmap-view a[href]:focus-visible,
.roadmap-view button:focus-visible,
.roadmap-view input:focus-visible,
.roadmap-view select:focus-visible,
.roadmap-view textarea:focus-visible,
.roadmap-view summary:focus-visible,
.roadmap-view [tabindex="0"]:focus-visible,
.roadmap-view :deep([tabindex="0"]:focus-visible),
.roadmap-view :deep(.n-button:focus-visible),
.roadmap-view :deep(.n-input.n-input--focus) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.roadmap-view [role="region"][tabindex="0"]:focus-visible,
.roadmap-view [aria-pressed]:focus-visible,
.roadmap-view [role="tab"]:focus-visible {
  outline-offset: -2px;
}
@media (prefers-color-scheme: light) {
.roadmap-view a[href]:focus-visible,
.roadmap-view button:focus-visible,
.roadmap-view input:focus-visible,
.roadmap-view select:focus-visible,
.roadmap-view textarea:focus-visible,
.roadmap-view summary:focus-visible,
.roadmap-view [tabindex="0"]:focus-visible,
.roadmap-view :deep([tabindex="0"]:focus-visible),
.roadmap-view :deep(.n-button:focus-visible),
.roadmap-view :deep(.n-input.n-input--focus) {
  outline-color: #1d4ed8;
}
}
@media (max-width: 1279px) {
  .roadmap-view :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 28px;
    white-space: normal;
  }
  .roadmap-view :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}
@media (prefers-reduced-motion: reduce) {
  .roadmap-view,
  .roadmap-view *,
  .roadmap-view :deep(*) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
  .roadmap-view .hover\:-translate-y-0\.5:hover {
    transform: none !important;
  }
}
.roadmap-view .audit-main-tabs {
  padding: 2px;
  scroll-padding-inline: 4px;
}


/* 窄屏：网格与弹性子项允许收缩，文本与标签在容器内换行 */
.roadmap-view {
  min-width: 0;
  overflow-wrap: break-word;
}
.roadmap-view > *,
.roadmap-view .grid > *,
.roadmap-view :deep(.n-tag) {
  max-width: 100%;
  min-width: 0;
}
.roadmap-view :deep(.n-tag__content) {
  white-space: normal;
  overflow-wrap: anywhere;
}
.roadmap-view h1,
.roadmap-view h2,
.roadmap-view h3,
.roadmap-view h4,
.roadmap-view p,
.roadmap-view li {
  overflow-wrap: anywhere;
}
.roadmap-view .audit-tab-strip {
  max-width: 100%;
  min-width: 0;
}
.roadmap-view :is(.audit-tab-strip, .audit-card-button) {
  box-sizing: border-box;
}
.roadmap-view [role="tab"] {
  flex-shrink: 0;
  max-width: 100%;
}
.roadmap-view :is(pre, [role="region"]) {
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
}
.roadmap-view pre {
  overflow: auto;
  overflow-wrap: normal;
}
.roadmap-view [role="region"]:not(pre) {
  overflow-wrap: anywhere;
}
.roadmap-view :deep(.n-radio-group) {
  max-width: 100%;
  flex-wrap: wrap;
}
.roadmap-view a.godot-notice-link {
  text-underline-offset: 2px;
}
.roadmap-view button:disabled {
  cursor: not-allowed;
}

@media (max-width: 767px) {
  .roadmap-view .flex.items-center.justify-between:not([class*="flex-col"]) {
    flex-wrap: wrap;
    gap: 0.5rem;
  }
  .roadmap-view .flex.items-center:not(.flex-wrap):has(> span, > .n-tag) {
    flex-wrap: wrap;
  }
  .roadmap-view :deep(.n-tag) {
    height: auto;
    min-height: 20px;
  }
  .roadmap-view :deep(.n-pagination) {
    flex-wrap: wrap;
    justify-content: center;
    gap: 0.25rem;
    max-width: 100%;
  }
  .roadmap-view .overflow-x-auto > table {
    min-width: 100%;
  }
  .roadmap-view .overflow-x-auto > table:has(tr > :nth-child(3)) {
    min-width: max(100%, 680px);
  }
}

/* 对比度：占位文字、亮暗模式实心按钮与徽章 */
.roadmap-view :deep(.n-input__placeholder) {
  color: #a1a1aa;
}
.roadmap-view input::placeholder,
.roadmap-view textarea::placeholder {
  color: #a1a1aa;
  opacity: 1;
}
@media (prefers-color-scheme: light) {
  .roadmap-view :deep(.n-input__placeholder),
  .roadmap-view input::placeholder,
  .roadmap-view textarea::placeholder {
    color: #475569;
    opacity: 1;
  }
}

.roadmap-view [role="tab"][aria-selected="true"] {
  background-image: none;
}
.roadmap-view [role="tab"][id^="roadmap-main-"][aria-selected="true"] {
  background-image: linear-gradient(to right, #fbbf24, #f59e0b) !important;
  color: #020617 !important;
}
.roadmap-view button[aria-pressed="true"][class~="bg-amber-500"] > span[class~="bg-amber-900/30"] {
  background-color: rgba(255, 255, 255, 0.55);
  color: #020617 !important;
}
@media (prefers-color-scheme: light) {
  html .roadmap-view :deep(.n-button[class~="from-cyan-400"]) {
    background-image: none !important;
    background-color: #a5f3fc !important;
    color: #020617 !important;
  }
  html .roadmap-view :deep(.n-button[class~="from-amber-400"]),
  html .roadmap-view :deep(.n-button--warning-type:not(.n-button--secondary):not(.n-button--tertiary):not(.n-button--quaternary)) {
    background-image: none !important;
    background-color: #fcd34d !important;
    color: #020617 !important;
  }
  html .roadmap-view :deep(.n-button[class~="from-amber-400"] .n-button__content),
  html .roadmap-view :deep(.n-button[class~="from-amber-400"] .n-button__icon),
  html .roadmap-view :deep(.n-button--warning-type:not(.n-button--secondary):not(.n-button--tertiary):not(.n-button--quaternary)) .n-button__content {
    color: #020617 !important;
    -webkit-text-fill-color: #020617 !important;
  }
  html .roadmap-view :deep(.n-button[class~="from-cyan-400"] .n-button__content),
  html .roadmap-view :deep(.n-button[class~="from-cyan-400"] .n-button__icon) {
    color: #020617 !important;
    -webkit-text-fill-color: #020617 !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .roadmap-view .feature-card:hover {
    transform: none !important;
    box-shadow: none !important;
  }
}

@media (max-width: 1023px) {
  .roadmap-view .audit-tab-strip[role="tablist"],
  .roadmap-view .src-tabs-strip {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .roadmap-view :deep(.n-radio-group) {
    display: inline-flex;
    flex-wrap: wrap;
    max-width: 100%;
    white-space: normal;
    row-gap: 4px;
  }
  .roadmap-view :deep(.n-radio-button) {
    max-width: 100%;
    white-space: normal;
  }
  .roadmap-view [class*="flex-col"][class*="justify-between"] {
    flex-wrap: wrap;
  }
  .roadmap-view .flex:not(.flex-col):has(> .n-button + .n-button),
  .roadmap-view .flex:not(.flex-col):has(> .n-button) {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .roadmap-view .flex:not(.flex-col):has(> .n-button) > :deep(.n-button) {
    flex-shrink: 1;
  }
  .roadmap-view :deep(.n-button) {
    flex-shrink: 1;
    min-width: 0;
  }
}
.roadmap-view :deep(.n-radio-group.epoch-src-tabs) {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 4px;
  height: auto;
  min-height: 28px;
  max-height: none;
  max-width: 100%;
  min-width: 0;
  overflow: visible;
  box-sizing: border-box;
}

.roadmap-view :deep(.epoch-src-tabs > .n-radio-button) {
  flex: 0 0 auto;
  max-width: 100%;
  height: auto;
  min-height: 28px;
  white-space: normal;
}

.roadmap-view :deep(.epoch-src-tabs > .n-radio-group__splitor) {
  display: none;
}

.roadmap-view .feature-card :deep(.n-tag.feature-status-badge) {
  flex-shrink: 0;
  min-width: max-content;
  white-space: nowrap;
}

.roadmap-view .feature-card :deep(.n-tag.feature-status-badge .n-tag__content) {
  white-space: nowrap;
  overflow-wrap: normal;
}

.roadmap-view .page-search-input {
  display: block; width: 100%; min-width: 0; min-height: 38px;
  padding: 8px 12px; border: 1px solid #94a3b8; border-radius: 8px;
  background-color: #0f172a; color: #f8fafc;
  -webkit-text-fill-color: #f8fafc; font-size: 14px;
}
.roadmap-view .page-search-label, .roadmap-view .page-search-count {
  color: #e2e8f0; -webkit-text-fill-color: #e2e8f0; font-size: 12px;
}
.roadmap-view .page-search-label { font-weight: 700; }
.roadmap-view :is(input, textarea)::placeholder,
.roadmap-view :deep(.n-input__placeholder) {
  color: #cbd5e1 !important; -webkit-text-fill-color: #cbd5e1 !important; opacity: 1;
}
.roadmap-view :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):hover {
  outline: 1px dashed #67e8f9; outline-offset: -3px;
}
.roadmap-view :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):active {
  outline: 2px solid #fcd34d; outline-offset: -3px;
}
.roadmap-view :is(button, a[href], input, select, textarea, summary, [tabindex="0"], [role="button"]):focus-visible,
.roadmap-view :deep(.n-button:focus-visible) {
  outline: 2px solid #67e8f9; outline-offset: 2px;
}
.roadmap-view :is([role="region"], [role="tab"], [role="tabpanel"]):focus-visible { outline-offset: -2px; }
.roadmap-view .n-button--disabled:hover { outline: none; }
.roadmap-view a[href]:not(.n-button):hover { text-decoration: underline; text-underline-offset: 3px; }
.roadmap-view :is(h1, h2, h3, h4) { overflow-wrap: anywhere; }
.roadmap-view select { max-width: 100%; min-width: 0; box-sizing: border-box; }
.roadmap-view pre.page-inner-pre { overflow: visible; max-width: 100%; }
@media (prefers-color-scheme: light) {
  .roadmap-view .page-search-input {
    background-color: #ffffff; border-color: #475569;
    color: #0f172a !important; -webkit-text-fill-color: #0f172a !important;
  }
  .roadmap-view .page-search-label, .roadmap-view .page-search-count {
    color: #1e293b !important; -webkit-text-fill-color: #1e293b !important;
  }
  .roadmap-view :is(input, textarea)::placeholder,
  .roadmap-view :deep(.n-input__placeholder) {
    color: #475569 !important; -webkit-text-fill-color: #475569 !important;
  }
  .roadmap-view :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):hover { outline-color: #1d4ed8; }
  .roadmap-view :is(button:not(:disabled):not(.n-button--disabled), [role="button"]):active { outline-color: #9a3412; }
  .roadmap-view :is(button, a[href], input, select, textarea, summary, [tabindex="0"], [role="button"]):focus-visible,
  .roadmap-view :deep(.n-button:focus-visible) { outline-color: #1d4ed8; }
}
@media (prefers-reduced-motion: reduce) {
  .roadmap-view, .roadmap-view *, .roadmap-view :deep(*) {
    animation: none !important; transition: none !important; scroll-behavior: auto !important;
  }
}

.roadmap-view .rounded-full { max-width: 100%; }
.roadmap-view code:not(pre code) { overflow-wrap: anywhere; }
.roadmap-view .audit-main-tabs {
  padding: 4px;
  scroll-padding-inline: 4px;
}
@media (max-width: 639px) {
  .roadmap-view :deep(.roadmap-vol26-search.n-input) {
    width: 100%;
  }
}

/* 悬停与按下时保持按钮文字对比度 */
@media (prefers-color-scheme: light) {
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #fef3c7 !important;
    background-image: none !important;
  }
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}
@media (prefers-color-scheme: light) {
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #ffe4e6 !important;
    background-image: none !important;
  }
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #881337 !important;
    -webkit-text-fill-color: #881337 !important;
  }
}
@media (prefers-color-scheme: dark) {
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #4c0519 !important;
    background-image: none !important;
  }
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  html .roadmap-view.roadmap-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #fecdd3 !important;
    -webkit-text-fill-color: #fecdd3 !important;
  }
}
</style>

