<template>
  <div class="scenes-page p-3 sm:p-5 max-w-7xl mx-auto space-y-6">
    <!-- 头部横幅 -->
    <div class="text-center">
      <div class="flex items-center justify-center gap-2 mb-2 flex-wrap">
        <n-tag type="info" size="small" round class="shadow-sm">VBLE World Topology, Sky City 15-Scene Matrix &amp; {{ resident29Ledger.length }}-Resident Ledger Studio v2.2.358</n-tag>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40 hover:bg-amber-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToSkyCityNpcStudio"
        >
          ☁️ 天空城15景与{{ resident29Ledger.length }}居民台账直达
        </button>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-teal-500/20 text-teal-300 border border-teal-500/40 hover:bg-teal-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToWorldTopologyStudio"
        >
          🌌 世界拓扑航标工坊直达
        </button>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 hover:bg-emerald-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToWeatherRoamingStudio"
        >
          🌤️ 光影天气与世界漫游工坊直达
        </button>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 hover:bg-cyan-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToPlanarWarpStudio"
        >
          🌐 时空位面拓扑工坊直达
        </button>
      </div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-glow-cyan mb-2">🗺️ 全域世界场景、城镇与商铺生态名录</h1>
      <p class="text-gray-400 max-w-3xl mx-auto text-xs sm:text-sm">
        深度展示各大王国都城、避风海港、机械工坊与隐世黑市；集成多元位面拓扑、生态雷达变异抑制与两界商贸平抑工坊
      </p>
      <div class="mt-3 flex flex-wrap items-center justify-center gap-2">
        <span class="text-xs text-teal-300/80 font-medium">相关权威白皮书：</span>
        <router-link
          to="/vble/docs/20_NPC_INTERACTIONS"
          class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-amber-900/60 text-amber-200 border border-amber-500/40 hover:bg-amber-800/80 hover:text-white transition-all shadow-sm group"
        >
          <span>🏘️</span>
          <span>全域NPC双选与{{ resident29Ledger.length }}居民台账 (VOL.20)</span>
          <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
        </router-link>
        <router-link
          to="/vble/docs/21_SKY_CITY_TOWNS"
          class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-sky-900/60 text-sky-200 border border-sky-500/40 hover:bg-sky-800/80 hover:text-white transition-all shadow-sm group"
        >
          <span>🏰</span>
          <span>天空城与全域城镇生态 (VOL.21)</span>
          <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
        </router-link>
        <router-link
          to="/vble/docs/22_AMAZON_ECOLOGY"
          class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-emerald-900/60 text-emerald-200 border border-emerald-500/40 hover:bg-emerald-800/80 hover:text-white transition-all shadow-sm group"
        >
          <span>🌴</span>
          <span>亚马逊丛林与生态地貌 (VOL.22)</span>
          <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
        </router-link>
        <router-link
          to="/vble/docs/24_SCENE_GENERATION"
          class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-teal-900/60 text-teal-200 border border-teal-500/40 hover:bg-teal-800/80 hover:text-white transition-all shadow-sm group"
        >
          <span>🌐</span>
          <span>场景生成与碰撞热重载 (VOL.24)</span>
          <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
        </router-link>
      </div>
    </div>

    <!-- ☁️ VOL.21 天空之城 15 景拓扑交付矩阵 & VOL.20 全域 10 批次 29 位居民双选回复台账工作台 -->
    <div id="sky-city-npc-studio" class="bg-gradient-to-br from-[#0e172a]/95 via-[#131e36]/95 to-[#0b1222]/95 border border-amber-500/40 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-4">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-amber-500/20 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-xs font-bold border border-amber-500/30">
              VOL.20 &amp; VOL.21 AUTHORIZED DELIVERY LEDGER
            </span>
            <h2 class="text-base sm:text-lg font-extrabold text-white">
              ☁️ 天空之城 15 景拓扑交付矩阵 &amp; 全域 10 批次 {{ resident29Ledger.length }} 居民双选交互台账
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            对齐《VOL.21》天空之城 15 景 14 双向边（30/30、110,923 断言通过）与《VOL.20》10 批次 {{ resident29Ledger.length }} 位居民 <code>modal_lock_token</code> 模态锁双选回复台账
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="skyNpcStudioTab === 'sky15'
              ? 'bg-cyan-500 text-slate-950 border-cyan-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="skyNpcStudioTab = 'sky15'"
          >
            🏰 天空之城 {{ skyCity15Scenes.length }} 景交付矩阵 ({{ skyCity15Scenes.length }})
          </button>
          <button
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="skyNpcStudioTab === 'npc29'
              ? 'bg-amber-500 text-slate-950 border-amber-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="skyNpcStudioTab = 'npc29'"
          >
            🏘️ 10 批次 {{ resident29Ledger.length }} 居民双选台账 ({{ resident29Ledger.length }})
          </button>
          <n-input
            v-model:value="skyNpcSearch"
            placeholder="过滤景名 / npc_id / 台词 / 场景..."
            size="small"
            clearable
            class="w-56"
          >
            <template #prefix><span>🔍</span></template>
          </n-input>
        </div>
      </div>

      <!-- Tab 1: 天空之城 15 景拓扑交付矩阵 -->
      <div v-if="skyNpcStudioTab === 'sky15'" class="grid grid-cols-1 md:grid-cols-3 gap-3">
        <div
          v-for="sc in filteredSkyCity15Scenes"
          :key="sc.id"
          class="p-3 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-cyan-500/40 transition-all space-y-1.5"
        >
          <div class="flex items-center justify-between gap-2">
            <span class="text-xs font-bold text-cyan-300">{{ sc.name }}</span>
            <span class="px-1.5 py-0.5 rounded bg-slate-900 text-amber-300 font-mono text-[10px] border border-slate-700">{{ sc.metrics }}</span>
          </div>
          <div class="text-[11px] font-mono text-slate-400">{{ sc.id }}</div>
          <p class="text-xs text-slate-300 leading-relaxed">{{ sc.status }}</p>
        </div>
      </div>

      <!-- VOL.21 §4 天空之城准入门禁推演 -->
      <div v-if="skyNpcStudioTab === 'sky15'" class="mt-3 p-3 rounded-xl bg-slate-950/85 border border-cyan-500/30 text-xs text-slate-300 space-y-2">
        <div class="font-bold text-cyan-300">☁️ VOL.21 §4 天空之城准入门禁推演</div>
        <div class="flex flex-wrap gap-3">
          <label class="flex items-center gap-1.5 cursor-pointer"><input type="checkbox" v-model="sky21Airship" class="accent-cyan-400" /><span>持有飞空艇</span></label>
          <label class="flex items-center gap-1.5 cursor-pointer"><input type="checkbox" v-model="sky21Dragon" class="accent-cyan-400" /><span>已救出并驾驭飞龙</span></label>
          <label class="flex items-center gap-1.5 cursor-pointer"><input type="checkbox" v-model="sky21Storm" class="accent-cyan-400" /><span>暴风绝壁气流验证（剧情里程碑）完成</span></label>
        </div>
        <div class="font-mono" :class="sky21Allowed ? 'text-emerald-300' : 'text-rose-300'">{{ sky21Verdict }}</div>
        <div class="text-[10px] text-gray-500">§4 准入验证：依赖飞空艇（或救出并驾驭飞龙）实现世界云层突破；必须通过暴风绝壁气流验证（剧情里程碑完成）。该里程碑的具体旗标文档未给出，只用勾选表示。展示台不是进场运行时。</div>
        <div class="text-gray-400 italic">官网 15 景交付矩阵对照见本卷 §7。那是可筛选的静态状态卡，不是进场、互连或四店交易运行时，也不能把页眉上的「30/30、110,923 断言通过」写成在网页上重新通过。</div>
      </div>
      <div v-if="skyNpcStudioTab === 'sky15'" class="mt-3 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol21-portal-section7-original>
          <div class="font-bold text-cyan-100 text-[11px]">7. 门户站点对照：天空之城 15 景交付矩阵（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网场景页工坊（v2.2.358，#sky-city-npc-studio）天空之城页签对照本卷 §6.2。它是 15 张可过滤状态卡，<strong class="text-gray-100">不是</strong>进场、暴风前置、飞空艇/飞龙准入或四店购买的可玩运行时。页眉把「15 景 14 双向边（30/30、110,923 断言通过）」写在展示标签上，这是本节御座行与互连记录的摘录，<strong class="text-gray-100">不是</strong>本工坊重新跑过的验收。§4 正文仍保留「正式接入曾为规划」的历史表述，与文首 2026-10-24 交付说明及本节并存；本批不裁定覆盖关系。29 居民双选对照见《20_NPC_INTERACTIONS.md》附录 B。30 处大陆门牌（§6.1）与公墓六层（§3）不在本工坊。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：天空之城页签 /vble/scenes#vol21-sky-city-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/ScenesView.vue（skyCity15Scenes / filteredSkyCity15Scenes）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">7.1 已实现（官网展示）</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6.2 十五景 ID 与名称</td><td class="py-1 pr-2">15 个 sky_city_* 与中文名均可对上；过滤框只做本地筛选</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复总表</strong>。多数「身体数 / 路线数」与状态原文一致</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">港口与云市交付摘录</td><td class="py-1 pr-2">港口卡写正式入口 7ea243143；云市卡写四店 a36a8cc33、24 项商品、门头交易、白黑选系与西南楼 100G 住宿</td><td class="py-1 pr-2">与本节方向一致，但是摘录。港口指标栏写成「正式入口已验」，本节该栏仍是「独立组件原型已验」，正式入口在状态栏；港口状态还多了「双向安全往返」，本节未用这五字。现已把港口指标栏改回本节的「独立组件原型已验」，并去掉状态栏本节未用的「双向安全往返」。云市卡未写「原价、首次到访营业」以及「复用原宿屋规则、未增加内室或新战斗」。现已在云市卡状态栏补上这些原文。本批不以卡片改写本节</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">广场与御座</td><td class="py-1 pr-2">广场把「14 双向边」放在指标栏，组件描述放在状态栏（本节两栏刚好对调）。现已按本节把广场指标栏改为「四向石台 + 四白金柱 + 两花坛」，状态栏改为「十五景 14 条双向边互连核心枢纽」；御座卡有 96×64 宝座与「30/30、110,923」，未写「南口单入口室内景」。现已在御座卡状态栏补上「南口单入口室内景」</td><td class="py-1 pr-2">事实来源仍是本节，栏位对调与省略只是展示</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">7.2 未纳入或不得误读</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">飞空艇 / 飞龙与暴风绝壁准入</td><td class="py-1 pr-2">§4</td><td class="py-1 pr-2">现于公墓卡之后按 §4 原文加准入验证与 15 场景 ID/中文名录；已在 15 景卡片下方加门禁推演：勾选「持有飞空艇」「已救出并驾驭飞龙」「暴风绝壁气流验证完成」；（飞空艇或飞龙）且里程碑完成才显示准入通过，否则列出缺少项。里程碑旗标文档未给出。仍只是展示台</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">30 处统一门牌、公墓倒悬六层与不死治愈反转</td><td class="py-1 pr-2">§6.1、§3</td><td class="py-1 pr-2">不在本工坊。现于场景页工坊之后按 §6.1 原文加 30 处统一门牌落地总表（序号区间、设施名称、用途牌字样、经营与内室规则、验证证据路径）。公墓倒悬六层与不死治愈反转仍未展示。现于门牌总表之后按 §3 原文加展示：3.1 剧情触发条件、3.2 恢复道具与白魔法恢复术的治愈反转、3.3 墓穴与宝箱解谜、3.4 倒悬六层表与 1F 关底 Boss 召唤机制。现于门牌总表之前按 §2 / §2.1 原文加城镇建筑与店铺图标示意、门面“大平清理”“防盗”字样与六类店铺图标映射表，不新增商品或价格；并在店铺招牌卡之前按 §1 原文加架构总览与三大核心模块说明</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续港口几何、位面穿梭、天气漫游等工坊</td><td class="py-1 pr-2">本页后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在模板第 163 行结束）</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">7.3 门户展示验收对照</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网 15 景页签，不是引擎，亦不重跑 30/30 断言）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SKY-PORTAL-01</td><td class="py-1 pr-2">15 个场景 ID 与名称可对上 §6.2</td><td class="py-1 pr-2">可见 15 张卡；指标 / 状态摘录差异见上表，不以卡片改写本节</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">SKY-PORTAL-02</td><td class="py-1 pr-2">港口正式入口与云市四店作为说明可见</td><td class="py-1 pr-2">可见 7ea243143 / a36a8cc33 摘录，没有可玩的进场或购物</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.21 §7～§7.3 原文照录；门户对照说明，展示不代表验收已通过。</div>
      </div>

      <!-- Tab 2: 10 批次 29 位居民双选回复台账 -->
      <div v-else class="space-y-3">
        <div class="p-3 rounded-xl bg-slate-950/85 border border-amber-500/25 text-[11px] text-slate-300 leading-relaxed">
          <strong class="text-amber-200">合同边界（VOL.20）</strong>：双选回应只改变本次交谈接下来显示哪句话；<strong>不建立关系值或任务义务</strong>，不发放奖励，不冻结时间。页签为选项文本台账，不是可玩会话锁推演。
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3 max-h-[420px] overflow-y-auto pr-1">
        <div
          v-for="npc in filteredResident29Ledger"
          :key="npc.batch + '-' + npc.name"
          class="p-3 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-amber-500/40 transition-all space-y-1.5 text-xs"
        >
          <div class="flex items-center justify-between gap-2">
            <span class="font-bold text-amber-300">{{ npc.name }}</span>
            <span class="px-1.5 py-0.5 rounded bg-amber-500/15 text-amber-200 font-mono text-[10px] border border-amber-500/30">
              {{ npc.batch }} · {{ npc.npcId }}
            </span>
          </div>
          <div class="text-[11px] font-mono text-cyan-300 truncate">📍 {{ npc.location }} ({{ npc.host }})</div>
          <div class="text-[11px] text-slate-300 space-y-0.5 pt-1 border-t border-slate-800/80">
            <div class="truncate"><span class="text-emerald-400 font-mono">[选项1]</span> {{ npc.opt1 }}</div>
            <div class="truncate"><span class="text-sky-400 font-mono">[选项2]</span> {{ npc.opt2 }}</div>
          </div>
          <div class="pt-1.5 border-t border-slate-800/80 space-y-1 text-[11px]">
            <div class="flex flex-wrap gap-1">
              <button type="button" class="px-1.5 py-0.5 rounded border border-amber-500/50 bg-amber-900/30 text-amber-100 cursor-pointer" @click="npc20End(npc)">原对白自然结束</button>
              <button type="button" class="px-1.5 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="npc20CancelOriginal(npc)">取消原对白</button>
              <button type="button" class="px-1.5 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="npc20Reset(npc)">重置</button>
            </div>
            <div v-if="npc20State(npc) === 'choice'" class="space-y-1">
              <div class="text-amber-200">想再说点什么？</div>
              <div class="flex flex-col gap-1">
                <button type="button" class="text-left px-1.5 py-0.5 rounded border border-emerald-500/40 bg-emerald-900/20 text-emerald-100 cursor-pointer" @click="npc20Reply(npc, npc.opt1)">{{ npc.opt1 }}</button>
                <button type="button" class="text-left px-1.5 py-0.5 rounded border border-sky-500/40 bg-sky-900/20 text-sky-100 cursor-pointer" @click="npc20Reply(npc, npc.opt2)">{{ npc.opt2 }}</button>
                <button type="button" class="text-left px-1.5 py-0.5 rounded border border-slate-500 bg-slate-800 text-white cursor-pointer" @click="npc20Leave(npc)">先告辞（默认焦点）</button>
              </div>
              <div class="text-[10px] text-gray-500">取消键、关闭按钮与选择告辞都结束会话，不追加台词。</div>
            </div>
            <div v-if="npc20Msg[npc20Key(npc)]" class="font-mono" :class="npc20State(npc) === 'reply' ? 'text-cyan-200' : 'text-gray-300'">{{ npc20Msg[npc20Key(npc)] }}</div>
          </div>
        </div>
        </div>

        <!-- VOL.20 A.2 modal_lock_token 锁交接推演 -->
        <div id="vol20-lock-handoff-demo" class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 text-xs text-slate-300 space-y-2">
          <div class="font-bold text-violet-300">🔒 VOL.20 A.2 modal_lock_token 锁交接推演</div>
          <div class="font-mono">
            <span>当前状态：</span><span class="text-amber-200" data-lock-state>{{ lock20State }}</span>
            <span class="ml-3">modal_lock_token：</span><span :class="lock20Held ? 'text-emerald-300' : 'text-gray-400'" data-lock-token>{{ lock20Held ? '由本会话持有' : (lock20State === 'idle' || lock20State === 'Original_Dialogue' ? '未捕获' : '已释放') }}</span>
          </div>
          <div class="flex flex-wrap gap-1">
            <button v-for="a in lock20Actions" :key="a" type="button" class="px-1.5 py-0.5 rounded border border-violet-500/40 bg-violet-900/20 text-violet-100 cursor-pointer" @click="lock20Act(a)">{{ a }}</button>
            <button type="button" class="px-1.5 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="lock20Reset">重置</button>
          </div>
          <div class="font-mono text-cyan-200" data-lock-msg>{{ lock20Msg }}</div>
          <ol class="text-[10px] text-gray-400 space-y-0.5 list-decimal pl-4">
            <li v-for="(h, i) in lock20Log" :key="i">{{ h }}</li>
          </ol>
          <div class="text-[10px] text-gray-500">按 A.2 状态图推进。锁以「本会话持有 / 已释放」表示，文档没有给出 token 的具体取值，不编造。「旧窗口退树」只在回应反馈阶段检查：旧选择窗退树不得清掉已移交给新会话的锁。展示台不是引擎会话锁运行时。</div>
        </div>
        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 text-xs text-slate-300 space-y-2" data-vol20-lock-state-diagram>
          <div class="text-gray-400 italic">本附录严格汇总上文第一至第十批已获准实施的 29 位普通无服务 NPC（共 58 条可选回应）及 npc_optional_reply_session.gd 会话锁/来源守卫规范，不新增任何关系值、任务旗标、奖励或时间冻结效果。</div>
          <div class="font-bold text-violet-300">VOL.20 A.2 会话状态机与 modal_lock_token 锁交接契约（mermaid 源码照录）</div>
          <pre class="p-2.5 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-violet-100 overflow-x-auto whitespace-pre">stateDiagram-v2
    [*] --&gt; Original_Dialogue: 走近候选普通 NPC 触发原对白
    Original_Dialogue --&gt; Retired: 中途取消原对白 (不弹选择窗)
    Original_Dialogue --&gt; Wait_Input_Release: 原对白自然结束 (_on_ended 同步捕获 modal_lock_token)
    Wait_Input_Release --&gt; Retired: 按取消键 / 换档 / 换图 / 节点离树
    Wait_Input_Release --&gt; Choice_Panel: 确认/E/鼠标旧按压完全释放 (默认聚焦第 3 项「先告辞」)
    Choice_Panel --&gt; Retired: 选择「先告辞」或取消关闭
    Choice_Panel --&gt; Reply_Dialogue: 独立新按压选中回应 1 或 2 (先脱离旧窗，移交锁归属)
    Reply_Dialogue --&gt; Retired: 单句反馈读完或取消 (不再循环弹窗，释放 modal_lock_token)</pre>
          <div class="text-gray-400">modal_lock_token 状态机以本图为准。官网工坊只在页眉提到该锁名，没有做成会话推演，见 附录 B。</div>
        <div class="text-gray-400 italic">官网双选台账对照见本卷 附录 B。那是可筛选的选项文本卡，不是会话锁或双选运行时。附录标题写 29 位，本表实列 28 行；差异以附录 B 记录为准，本批不改写本表。</div>
        </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol20-design-original>
        <div class="font-bold text-cyan-300 text-sm">💬 VOL.20 文首状态、目的与候选范围、方式比较与建议、建议流程、候选选项与逐字回应（原文照录）</div>
          <div class="text-gray-300 leading-relaxed">状态：初稿获准只设计，随后真人最新答复明确批准“三位NPC按候选稿实施”。当前实现及私验证已完成，详见验证记录。以下保留提案形成过程；历史“尚未实施/待评审”不覆盖最新授权与交付。源聊天 codex://threads/01a16779-6a49-71c1-87e7-ac0ee780006d。</div>
          <div class="font-bold text-amber-200 text-[11px] pt-1">目的与候选范围</div>
          <div class="text-gray-300 leading-relaxed">在刚完成的闲谈扩写之外，让玩家能主动回应现有人物；回应只改变本次交谈接下来显示哪句话，不建立关系值或任务义务。建议第一轮只在宁静村三位无service/after/until的普通居民试点，避免覆盖任务、赠礼、教学、商店与章节人物的原交互。</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">原地点/节点</th><th class="py-1 pr-2">原身份</th><th class="py-1 pr-2">已有事实依据</th><th class="py-1 pr-2">本次建议主题</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">chen_hui_gate / Guard</td><td class="py-1 pr-2">npc_v_guard_gate，守卫雷恩</td><td class="py-1 pr-2">提醒毒蜂、解毒、队伍状态与宿屋</td><td class="py-1 pr-2">回应提醒；关心守门的人</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">chen_hui_gate / OldGuard</td><td class="py-1 pr-2">npc_v_guard_wall，守卫老齐</td><td class="py-1 pr-2">记得停战钟声，希望外出者平安</td><td class="py-1 pr-2">听他谈盼望；回应平安归来</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">chen_hui_gate / Farmer</td><td class="py-1 pr-2">npc_v_farmer，老农李伯</td><td class="py-1 pr-2">土硬、担忧地脉出了问题、修田埂守住种子</td><td class="py-1 pr-2">关心眼前农活；听他谈坚持</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">三者原位置、素材、身体、巡游资格与全部原对白保持。没有新人物/新场景；不扩到主线人物，不把参考角色名册当新增清单。</div>
          <div class="font-bold text-amber-200 text-[11px] pt-1">方式比较与建议</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">方式</th><th class="py-1 pr-2">玩家体验</th><th class="py-1 pr-2">代价与限制</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">进入交谈先选话题</td><td class="py-1 pr-2">能直达想听的内容</td><td class="py-1 pr-2">改变原默认交谈顺序，普通短对白也要先选，不建议本轮采用</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">原对白正常结束后，提供一次可选回应（建议）</td><td class="py-1 pr-2">原内容完整保留，玩家可以接话或离开</td><td class="py-1 pr-2">多一个可退出的选择窗；需处理输入释放、取消及旧会话退休</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">增加跑腿/帮忙委托</td><td class="py-1 pr-2">能产生持续目标</td><td class="py-1 pr-2">必须定义任务、状态、奖励及存档；超出本候选稿，不进入首轮</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">推荐第二种。尚未由真人选定，本文先给出完整可评审的小范围版本；设计通过不等同于获得实现授权。</div>
          <div class="font-bold text-amber-200 text-[11px] pt-1">建议流程</div>
          <div class="text-gray-300 leading-relaxed pl-3">1. 玩家沿原交谈入口走近 NPC，完整播放该人物当前原对白，原文字和顺序不变。</div>
          <div class="text-gray-300 leading-relaxed pl-3">2. 只有原对白自然结束，才显示“想再说点什么？”；可选两句回应或“先告辞”。取消原对白不弹选择窗。</div>
          <div class="text-gray-300 leading-relaxed pl-3">3. 默认焦点为“先告辞”。取消键、关闭按钮和选择告辞都结束会话，不追加台词或产生状态。</div>
          <div class="text-gray-300 leading-relaxed pl-3">4. 选择一句回应后，原姓名和当前真实NPC肖像显示对应的一句反馈。玩家原生推进读完后直接退出，不再循环弹话题窗。</div>
          <div class="text-gray-300 leading-relaxed pl-3">5. 再次交谈按同样流程。没有首次奖励、隐藏完成度、已听计数、跨图记忆或后台冷却，不因多次选择改变任何资格。</div>
          <div class="text-gray-300 leading-relaxed">菜单会增加一次可以立即退出的操作，这是否值得是待真人决定的体验取舍。若不喜欢交谈后再弹窗，可放弃本提案，已完成的原闲谈不受影响。</div>
          <div class="font-bold text-amber-200 text-[11px] pt-1">候选选项与逐字回应</div>
          <div class="text-gray-300 leading-relaxed">以下全部为新提案，未写入生产目录；以人物原有语气解释已有事实，不提供新路线、秘密、事件结局或队伍诊断。</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">人物</th><th class="py-1 pr-2">玩家选项</th><th class="py-1 pr-2">NPC回应</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">雷恩</td><td class="py-1 pr-2">我会先看看同伴的状态。</td><td class="py-1 pr-2">雷恩：准备周全些，路上才少些慌张。别嫌我啰嗦。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">雷恩</td><td class="py-1 pr-2">你守门时也多保重。</td><td class="py-1 pr-2">雷恩：好，我记着。你们在外头也照应着彼此。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">老齐</td><td class="py-1 pr-2">您最盼望什么？</td><td class="py-1 pr-2">老齐：盼出去的人平安回来。这句话简单，守门时却总会想起。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">老齐</td><td class="py-1 pr-2">我会记得平安回来。</td><td class="py-1 pr-2">老齐：好。这话我爱听，走远了也别忘。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">李伯</td><td class="py-1 pr-2">土这么硬，您还要忙吗？</td><td class="py-1 pr-2">李伯：总得先把田埂修好。能稳住一点是一点，急也不能把种子急出来。</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">李伯</td><td class="py-1 pr-2">您也歇一会儿吧。</td><td class="py-1 pr-2">李伯：知道啦。手上这点事慢慢做，总比光站着发愁强。</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">“我会……”只是一句玩家对白，不写承诺旗标、接任务或检查玩家是否履约。选“看看状态”不自动打开菜单、不检查实际状态、不恢复HP/MP或解除异常；“歇一会儿”不执行休息、时间推进或消费。李伯回应只描述既有田埂农活，不创建可执行修田动作。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20 文首状态至「候选选项与逐字回应」原文照录；文内链接只保留文字。回应只改变本次交谈接下来显示哪句话，不建立关系值或任务义务；展示原文不表示会话运行时。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-boundaries-original>
        <div class="font-bold text-teal-300 text-sm">🔒 VOL.20 当前代码事实与未来接入边界、未来验收清单（未执行）、本轮交付与待决（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">当前代码事实与未来接入边界</div>
        <div class="text-gray-300 leading-relaxed pl-3">• <code>json/maps/exploration_residents.json</code>提供上述三位真实身份、坐标、原对白与patrol。提案实施时应再次核当前目录，不能拿今天快照覆盖后续peer改动。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• <code>exploration_residents.gd::interact</code>有大量原服务和剧情分支；普通居民最后通过<code>_show_lines</code>进入<code>ExplorationDialogue.play_resident_lines</code>。不把此提案无差别挂到所有居民的<code>finished</code>上。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• <code>exploration_dialogue.gd</code>目前把数组逐项构造成DialogicTextEvent，没有通用可选话题接口。原姓名/肖像依据本次真实NPC来源，不能仅凭显示名建立身份。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• <code>chocobo_circuit_keeper.gd::after_gift/_open_choice</code>已有“正常结束后延期打开ConfirmationDialog”的局部先例，可参考窗口及输入处理方式。不能直接复用其巡礼、赠鸟、状态或奖励函数；它不是可直接调用的普通话题服务。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 优先复用现有Godot选择窗与原Dialogic正文，不设计新的UI外观、字号或素材。具体按钮布局仍需未来实现前核真实可读性，不在本文中冒称已适配或已运行。</div>
        <div class="text-gray-300 leading-relaxed">未来实现仅允许精确三元组地点+node_name+npc_id匹配，并与实际安装配置关联；不拿同名节点或传入字典冒真实来源。每次延迟打开、点击选择和反馈前均要核原owner/cycle、SceneTree/current_scene、原host与原NPC实例仍在树且未排队销毁。当前档已切换、原图卸载或节点替换时静默退休旧会话，不向新现场补弹窗。上述是未来方案要求，尚无实现或验证证据。</div>
        <div class="text-gray-300 leading-relaxed">输入方面，结束对白的同一次E/确认键不得同时选中首项；建议等待原按键释放及原输入保护满足后再接受下一次独立输入，不能仅凭延迟一帧断言不会穿透。菜单和反馈共享原交互锁，重复E不再开一份窗口；锁的释放必须归本会话所有，旧窗口退树不得清掉新会话锁。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">未来验收清单（未执行）</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 三个真实身份分别完整保留原对白，六种选择准确对应六句反馈；普通其他居民/服务/剧情入口无新增菜单。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 原对白中途取消、菜单取消、告辞、正常听完反馈四种结束都能恢复原输入；按住E、双击和快速重复交谈不穿透或重开。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 两次交谈可分别选不同回应；无“已完成”、关系、任务、奖励、HP/MP、异常、金钱、物品、课程或Story变更；不主动改变或冻结原世界计时，正常交谈耗时不算新增时间效果。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 原姓名/肖像正确；反馈没有伪回执、系统奖励外观或“任务已接受”提示；键盘和鼠标均能读完、选择及退出。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 等待与点击期间切档、cycle变更、换图、同名NPC替换、host/祖先离树或排队销毁时旧会话退休，不污染新场景或档案。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 必要QA只在仓库外私宿主/全新私档串行执行，核实际DB开闭、PID和来源；不恢复根tests/GUT，不操作真人档、不自然推进剧情。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">本轮交付与待决</div>
        <div class="text-gray-300 leading-relaxed">本轮只核现有代码与身份、写此候选稿；无引擎/新测试/窗口/生产修改，无运行或视觉通过声明。待真人评审的是：是否采用“三位原居民、原对白后可选回应、六句新反馈”的小试点，或修改对象/交谈节奏。选定设计后才讨论明确实现范围；天空城正式入口与其产品问题继续独立保持待决。</div>
        <div class="text-gray-300 leading-relaxed">只读独立审阅：六句回应无新增剧情或效果承诺阻断；已把李伯“地脉异常”修成角色的担忧，保原“要是”的不确定性。计时措辞明确不冻结原自然时钟。审阅不是产品批准或运行验证。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「当前代码事实与未来接入边界」至「本轮交付与待决」原文照录；验收清单标注为未执行，展示不代表已通过。不建立关系值或任务义务。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-continuation-original>
        <div class="font-bold text-teal-300 text-sm">🔧 VOL.20 续作细化：最小接入面与会话流程（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">续作细化：最小接入面与会话流程</div>
        <div class="text-gray-300 leading-relaxed">真人随后要求“不要停止”，本节继续细化同一设计，不把这句话解释为撤销“暂不实现玩法”。仍只建议三位原居民和上述六句反馈，不扩展角色或文案。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">建议改动面（尚未创建或修改）</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">未来文件</th><th class="py-1 pr-2">职责</th><th class="py-1 pr-2">限制</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">新的<code>npc_optional_reply_data.gd</code></td><td class="py-1 pr-2">保存精确三身份、两选项与两句反馈的只读表</td><td class="py-1 pr-2">不放service/任务/奖励/条件效果；不加存档字段</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">新的<code>npc_optional_reply_session.gd</code></td><td class="py-1 pr-2">一次会话、选择窗、输入释放和退场；反馈复用原居民对白</td><td class="py-1 pr-2">节点只归原村庄持有，结束即退休，不成为autoload</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><code>exploration_residents.gd</code>普通对白末尾</td><td class="py-1 pr-2">已完成原lines选择后，仅精确候选尝试进入新会话；其余仍走原<code>_show_lines</code></td><td class="py-1 pr-2">放在全部现有服务分支之后；遇非空service拒绝，不劫持gift/story或课程</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">以上文件名是实施建议，不是已经存在的API。原<code>exploration_residents.json</code>三条配置及原lines不改，原<code>ExplorationDialogue</code>也优先不改；新会话调用其现成<code>play_resident_lines</code>并观察<code>finished</code>。若实现发现必须改通用控制器，应先证明现有接口不足并审查消费者，不能直接重写共用输入层。</div>
        <div class="text-gray-300 leading-relaxed">数据只需要：地点键、node_name、npc_id、两项本地稳定choice_id、两项玩家文字、两项NPC反馈。告辞固定为退出动作，不伪成第三句NPC反馈。choice_id仅用于本次按钮路由，不写Story、SQL、GameState或文件；重复/空ID、非两项数据或空正文均拒绝打开新菜单，原对白仍可正常显示。字段不是可执行条件表达式，显示文本不作为脚本、Dialogic命令或效果解析。</div>
        <div class="text-gray-300 leading-relaxed">来源应同时核当前原村庄场景<code>res://scene/map/village_scene.tscn</code>、真实current_scene实例、当前地点chen_hui_gate、真实安装节点与其resident_config/resident_location_key/npc_id；不能只检查GameState地图字符串。未来私QA宿主不得伪scene_file_path通过正式入口验证；纯会话单元与真实村庄集成分别报告证据。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">状态与锁的交接</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">阶段</th><th class="py-1 pr-2">允许动作</th><th class="py-1 pr-2">转移或退休</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">原对白中</td><td class="py-1 pr-2">原揭示/翻页/取消</td><td class="py-1 pr-2">正常结束转等待释放；取消直接退休</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">等待释放</td><td class="py-1 pr-2">维持本会话输入锁，等待确认/E/鼠标旧按压释放</td><td class="py-1 pr-2">新独立输入才可选择；取消或来源失效退休</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">选择窗</td><td class="py-1 pr-2">两项回应、告辞、关闭/取消</td><td class="py-1 pr-2">回应只接受一次并先关闭旧窗；其余退休</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">反馈中</td><td class="py-1 pr-2">原揭示/翻页/取消</td><td class="py-1 pr-2">无论自然结束或取消，都退休，不再弹选择窗</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">已退休</td><td class="py-1 pr-2">不接受任何回调</td><td class="py-1 pr-2">无下一轮；重访创建新会话</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">已核<code>ExplorationDialogue._on_ended()</code>的顺序：先移除原<code>exploration_dialogue_active</code>，清理布局/临时角色，再同步发<code>finished</code>。因此未来会话应在该同步回调中先核身份和是否自然结束，再立即接管原交互锁；实际建窗可以延期，但不能到延期建窗时才首次加锁。这样不把原对白结束至建窗间隙暴露为可移动/可开菜单的一帧。</div>
        <div class="text-gray-300 leading-relaxed">这一交接仅在本会话捕获的原控制器、一次性结束回调归属、预期结束代次及当前阶段仍匹配（原timeline结束时已清空，不与开始引用直接比较）时成立，不能把任意一次<code>finished</code>当作原对白结束。如果同步回调中已有别的会话抢先占用或上下文变化，应退休，不抢锁或修改新会话。会话应保存独立不透明token，在交接点和清理点核归属；不能仅凭一个布尔meta判断锁是谁的。</div>
        <div class="text-gray-300 leading-relaxed">选择回应时先标记该选择已消费、关闭并脱离旧选择窗，然后重核来源，再调用同一个真实NPC的<code>play_resident_lines</code>。旧选择窗的<code>_exit_tree</code>不得无条件remove_meta；会话状态已经交给反馈后，旧窗只能清自己。反馈仍由原控制器清自己的锁，之后的会话清理不再清可能属于新对白的锁。不同步直接连用“旧窗queue_free→新对白”，避免旧窗延迟退树误删新锁。</div>
        <div class="text-gray-300 leading-relaxed">原NPC的<code>try_interact()</code>确实同时检查Dialogic.current_timeline与<code>exploration_dialogue_active</code>；村庄移动、房门和菜单也依赖原锁链。新token只用于证明归属，不要求全地图改读另一套锁。不能靠增加一个没人读取的新meta，就宣称玩家已经被冻结。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">输入行为的设计要求</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 原对白最后一次E、确认或鼠标按压必须先释放。窗口显示后第一次独立按压才算选择；按住不产生自动确认，键盘echo不接受。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 等待释放时，相关按压仍须被本会话接收并标记已处理，不能漏到原村庄取消菜单或邻近NPC。取消在该阶段直接告辞，不要让用户卡在一个无法退出的空档。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 三个可聚焦动作构成闭合焦点顺序，默认告辞；Tab/Shift+Tab可遍历，原确认执行当前项，取消/标题关闭等价告辞。左右方向是否切按钮沿所选原生控件约定，不能擅自把移动键映射成选项确认。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 两条长选项必须完整可见；优先沿已有选择窗样式并把响应按钮做清晰分行，不能硬塞三项到底部窄按钮栏后仅做字符估算。具体窗口宽高和实际焦点仍需未来原生验证，本文不编造像素通过值。</div>
        <div class="text-gray-300 leading-relaxed pl-3">• NPC原名与两选项只用于本窗，不显示“任务”“奖励”“已完成”等额外UI；选项本身不再作为玩家新角色对白插入，反馈才用原NPC姓名/肖像，避免无来源玩家肖像。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">有界的未来验证顺序</div>
        <div class="text-gray-300 leading-relaxed">先验证数据表和精确来源拒绝，再验证会话状态，再看真实原生显示；三层证据分开，不把私宿主通过冒称完整村庄玩法验收。</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">用例组</th><th class="py-1 pr-2">必须覆盖的结果</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">3身份×2回应</td><td class="py-1 pr-2">原3句原样先读；对应反馈恰好一句且只出现一次；反馈结束不再弹窗</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">取消四处</td><td class="py-1 pr-2">原对白/等待释放/选择窗/反馈中取消均可退出；取消原对白没有新菜单</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">重访与争用</td><td class="py-1 pr-2">重访可换另一选项；连续E/按住确认/双击只一份会话；其他普通NPC及原服务无新增菜单</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">旧输入穿透</td><td class="py-1 pr-2">键盘最后一次翻页和鼠标最后一次点击均不选择新项；新输入可正常选项/告辞</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">旧会话退休</td><td class="py-1 pr-2">切档、cycle变更、换图、原NPC同名替换、祖先离树/排队删除、控制器更换分别拒绝旧回调</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">锁交接</td><td class="py-1 pr-2">原文结束到建窗不露移动空档；旧窗退树不清反馈锁，旧会话不清新会话锁；取消后恢复原移动/菜单</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">状态与表现</td><td class="py-1 pr-2">无服务/任务/奖励写入；原计时策略保持；六文字完整、姓名/肖像正确、键鼠可退出</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">这不是已执行的测试列表，也不要求为每一行生成大型测试框架。实施若获准，仅在仓库外写最小有意义的私QA；最终证据须列实际用例、源SHA/实际资源、PID、私DB正常开闭及profile清理，不能只有“运行成功”结论。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">选择控件的具体取舍与拒绝语义</div>
        <div class="text-gray-300 leading-relaxed">只读核对<code>ninja_teaching_choice.gd</code>后，建议选择<strong class="text-gray-100">CanvasLayer内的原样式PanelContainer与纵向三按钮结构</strong>，参考其VBox组织，但新建普通回应适配，不实例化教学脚本。该教学窗默认聚焦第一项，未来新窗必须明确改为第三项告辞。相比<code>ConfirmationDialog</code>底部按钮栏，这样三句较长选项更容易分行展示，也避开原生OK默认键可能越过当前焦点确认的问题；仍需实测，而非已证无穿透。这里是游戏内控件，不新增操作系统原生对话框。</div>
        <div class="text-gray-300 leading-relaxed">键位按项目action绑定处理，不把E/Z等物理键硬编码到新逻辑。上下及Tab/Shift+Tab在三项内闭环，<code>interact</code>/<code>confirm</code>以新的独立按压激活当前项；必须避免同一action既手动激活又由Button默认处理，产生两次pressed。取消action/窗口关闭统一走单次告辞。村庄原<code>menu</code>/<code>cancel</code>都可能开队伍菜单，因此新窗打开或等待释放期间应消费这类输入；Tab作为焦点切换时也要优先于原地图菜单。I/M等原menu输入仅阻止穿透，不重新绑定为话题选择。</div>
        <div class="text-gray-300 leading-relaxed">鼠标左键只点击实际按钮才选中；窗外遮罩必须实际接收输入，移入不确认，窗外点击不触发寻路或其他NPC。选项按下与随后释放也属于旧选择输入，不能让它继续推进刚打开的反馈；这需要选择→反馈也有独立输入门控，不能只防原文→选择的第一次交接。</div>
        <div class="text-gray-300 leading-relaxed">普通入口的返回语义必须分清：</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">判定</th><th class="py-1 pr-2">普通入口后续行为</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">不是候选身份或未启用此可选方案</td><td class="py-1 pr-2">沿原普通<code>_show_lines</code></td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">是候选、上下文仍有效，但候选数据坏/缺失</td><td class="py-1 pr-2">保原对白，放弃可选部分；不影响原交谈</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">已被候选会话接管</td><td class="py-1 pr-2">不再重复调用原<code>_show_lines</code></td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">候选会话已失效/退场/换档</td><td class="py-1 pr-2">退休并视为本次已处理，不回落旧来源原对白</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">不能把全部拒绝都压成同一个false，再由caller无条件补<code>_show_lines</code>：那会在换档后重新给新档打开旧村民对白。未来可用明确返回枚举，或把“是否接管”和“会话内部是否成功”分开；这是小接口选择，由实现者在不扩大公共接口的前提下决定。</div>
        <div class="text-gray-300 leading-relaxed">以上补充由只读代理核选择窗/村庄输入链，root核锁顺序、实际场景路径与入口后备分支；没有启动引擎、修改产品或测量按钮像素。当前交付仍是候选设计。</div>
        <div class="text-gray-300 leading-relaxed">实施授权覆盖：真人先回复保持只设计，随后对同一问题最新回复“按候选稿实施这三位NPC的可选回应”；以最新答复为准，当前三人六回应实施已获授权。上述“未实现”保留为设计历史，交付状态以后续验证记录为准。</div>
        <div class="text-gray-300 leading-relaxed">交付差异：原Dialogue缺乏带归属的锁释放，因此最终新增可选modal_lock_token（null默认保旧行为），这是设计中允许在确证接口不足后做的最小接点；其余按两新脚本与普通入口单处分流。实际19组原生加独立3组入口/生命周期分别通过，已确认两P2修闭；不代表未来验收表所有组合都已穷尽。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「续作细化：最小接入面与会话流程」全节原文照录（含建议改动面、状态与锁的交接、输入行为、验证顺序与选择控件取舍）；代码块按原文照录。不建立关系值或任务义务。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch2-original>
        <div class="font-bold text-teal-300 text-sm">🐑 VOL.20 后续候选：牧羊人、查理、灯塔老人（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">后续候选：牧羊人、查理、灯塔老人（只设计，尚未批准实施）</div>
        <div class="text-gray-300 leading-relaxed">宁静村三人已本地交付<code>4d1321d52</code>后，按持续设计方向整理下一批原人物；当前生产回应白名单仍仅宁静村三人，以下六句没有写入生产数据或脚本。</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">原身份与地点</th><th class="py-1 pr-2">玩家选项</th><th class="py-1 pr-2">候选反馈</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_r_shepherd / chen_hui_road / Shepherd</td><td class="py-1 pr-2">我会放轻脚步。</td><td class="py-1 pr-2">牧羊人：谢谢。先让它们安静下来，我也好听清四周的动静。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">我也慢慢说。</td><td class="py-1 pr-2">牧羊人：别看我照看着它们，有时候也得靠它们提醒自己，别只顾着慌。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_c_tavern_b / house:CapeTavern / Charlie</td><td class="py-1 pr-2">店里收拾得真整齐。</td><td class="py-1 pr-2">查理：桌椅摆正了，看着就舒心。赶路的人进门，也能松一口气。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">你也坐一会儿吧。</td><td class="py-1 pr-2">查理：好，等我把手上这只杯子擦完。忙归忙，也不能把自己忘了。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_c_lighthouse / house:CapeLighthouseTop / LighthouseKeeper</td><td class="py-1 pr-2">天天照看灯，很费心吧。</td><td class="py-1 pr-2">老人：费心归费心，灯亮得稳，我心里就稳。手头的事，总得仔细些。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">我会记得这盏灯。</td><td class="py-1 pr-2">老人：那就好。往远处看时，也别忘了照顾脚下。</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">依据是原牧羊人“我越慌，羊群就越乱”、查理“酒杯擦干净，凳子摆齐”、老人“灯芯修、玻璃擦”的已有人物心绪。回应只谈眼前小事，不证明震动原因、海岛秘密、航路已开或玩家已获潜艇；“安静下来”不是改变羊群AI，“松一口气/坐一会儿”不是恢复、住宿或时间效果。原服务、所有原三句和旅行门禁不变。三位当前均无service或阶段覆写，但实施前还要再核当前配置。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">此批不能照搬村庄路径判断</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">人物</th><th class="py-1 pr-2">当前正式宿主证据</th><th class="py-1 pr-2">未来必须区分的来源</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">牧羊人</td><td class="py-1 pr-2">StoryMapData将chen_hui_road解析到原story_map.tscn，原story_map_scene.gd持有_map_id并提供get_map_id</td><td class="py-1 pr-2">current_scene原实例、正式场景/脚本、get_map_id与GameState同时为chen_hui_road，安装location_key精确一致</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">查理</td><td class="py-1 pr-2">CapeTavern.tscn用village_interior.gd，house_id=CapeTavern</td><td class="py-1 pr-2">原场景路径+脚本+house_id+完整正式室内配置，居民安装键house:CapeTavern</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">灯塔老人</td><td class="py-1 pr-2">CapeLighthouseTop.tscn用lighthouse_interior.gd，house_id=CapeLighthouseTop，继承原室内</td><td class="py-1 pr-2">顶层原路径/脚本/house_id与完整配置；底层CapeLighthouse不接受顶层人物</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">两个海角室内的GameState.current_story_map_id都为cape_town，不能仅把村庄mapid allowlist扩成cape_town，也不能要求室内mapid伪改成house键。原室内ready明确用house_id选择完整_config，并用house:+house_id安装居民；来源须分别核这两层身份。查理和老人继续用原Player、真实NPC脚本与canonical居民配置，不凭说话人姓名借肖像。</div>
        <div class="text-gray-300 leading-relaxed">若未来批准此批，建议只增加上述三份显式宿主描述，并让同一个会话组件调用已核来源policy；不把生产准入变成可任意传入的path/map字典，不修改原房门、楼梯、current_story_map_id或室内ready。原宁静村三规则必须保持精确拒绝范围。新增源policy的接口细节待授权实施时按最小差异落实，不把本节当作已接入。</div>
        <div class="text-gray-300 leading-relaxed">未来必要补验将聚焦这三种真实宿主的原交谈入口/六回应，以及“海角相同mapid不同房间”和“灯塔底/顶层”拒绝；原19组不为填时间重复跑，但来源policy若实际变化，则需对原三位关键拒绝及锁路径做适当回归。当前没有新引擎/窗口/QA执行或运行结论。</div>
        <div class="text-gray-300 leading-relaxed">后续三人节独立只读审阅无阻断：六句无新事实/效果/任务承诺，三种宿主及海角同mapid不同房间依据准确，未据此实施。未来若获普通无服务居民持续授权，仍排除剧情/补领/教学/代码特殊分支，即使service字段为空，不靠单一字段扩名单。</div>
        <div class="text-gray-300 leading-relaxed">后续范围覆盖：真人已明确“按上述边界持续逐批设计并实施普通NPC”，第二批牧羊人/查理/灯塔老人现已交付；详第二批验证。此前“尚未批准实施”是提案历史，不能用作重复索取许可的理由。后续仍只普通无服务且无特殊回调对象。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「后续候选：牧羊人、查理、灯塔老人（只设计，尚未批准实施）」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch3-original>
        <div class="font-bold text-teal-300 text-sm">📖 VOL.20 连续第三批：阿梅、小皮、报信修道士（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第三批：阿梅、小皮、报信修道士</div>
        <div class="text-gray-300 leading-relaxed">持续普通居民授权内，三位均无service/阶段显隐/教学补领特殊回调；原文与指南已核，报信修道士是普通背景提示，不负责推进神殿事件。两位拟稿者交叉审六句无阻断；只沿已验证的村庄/郊外来源policy加数据，不修改准入或锁流程。</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">原身份/地点</th><th class="py-1 pr-2">玩家选项</th><th class="py-1 pr-2">本人回应</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_v_mother / chen_hui_gate / VillageMother</td><td class="py-1 pr-2">愿他们都平安。</td><td class="py-1 pr-2">阿梅：借你这句话。我也只盼出门的人，能好好地回来。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_v_mother / chen_hui_gate / VillageMother</td><td class="py-1 pr-2">你也要照顾好自己。</td><td class="py-1 pr-2">阿梅：嗯，孩子还在跟前，我也得把自己照顾好。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_v_boy / chen_hui_gate / VillageBoy</td><td class="py-1 pr-2">你真爱四处张望。</td><td class="py-1 pr-2">小皮：嘿，不多瞧两眼，哪能发现那些有意思的角落！</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_v_boy / chen_hui_gate / VillageBoy</td><td class="py-1 pr-2">鞋底都磨破了？</td><td class="py-1 pr-2">小皮：嘿嘿，光顾着东看西看，哪还记得脚下！</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_r_monk / chen_hui_road / TempleMessenger</td><td class="py-1 pr-2">你先缓口气。</td><td class="py-1 pr-2">修道士：好……让我喘一口。心里惦着他们，连喘口气都觉得耽搁。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">npc_r_monk / chen_hui_road / TempleMessenger</td><td class="py-1 pr-2">你已经把话说清楚了。</td><td class="py-1 pr-2">修道士：那就好。我心里乱，生怕一急，把要紧的话落下了。</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-300 leading-relaxed">不承诺寻亲、开箱或救援，不确认宝箱内容/神殿结局，不触发原服务、旗标、奖励或关系；原三句逐字保持。外部拟稿中“目前仅村庄policy”属于拟稿时旧状态，现郊外policy已存在；修道士只需精确数据准入及必要私入口验证。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第三批：阿梅、小皮、报信修道士」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch4-original>
        <div class="font-bold text-teal-300 text-sm">⚓ VOL.20 连续第四批：海角港两位普通居民（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第四批：海角港两位普通居民</div>
        <div class="text-gray-300 leading-relaxed">沿真人持续实施授权，独立文案/消费者交叉审通过。领班保原四句（含船坞独立货箱指引），老水手保原三句；两人各两回应，无状态或奖励。</div>
        <div class="text-gray-300 leading-relaxed">码头吊机领班（cape_town/DockForeman/npc_c_dockworker）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「喊号子也讲节奏？」→「领班：喊的时候，我心里也跟着数。急归急，不能把自己的拍子先喊丢了。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你也别急坏了。」→「领班：知道。先把这一口气喘匀，干活的人也不是铁打的。」</div>
        <div class="text-gray-300 leading-relaxed">醉倒的老水手（house:CapeTavern/OldSeaman/npc_c_bard_fan）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「只记得半句，也还想唱？」→「老水手：想啊，哼到哪儿算哪儿。记不全，也不妨碍我自个儿高兴。嗝！」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你先歇口气。」→「老水手：我不急，我不急……就是这嗝儿，总抢在话前头。嗝！」</div>
        <div class="text-gray-300 leading-relaxed">领班只从cape_town显式story来源进入；老水手复用CapeTavern来源，不能借查理身份。新增回应不调用claim_gift；原货箱仍走原claim_cargo→claim_gift，桥和吊机保独立交互；歌曲仅文字，不添曲谱资产。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第四批：海角港两位普通居民」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch5-original>
        <div class="font-bold text-teal-300 text-sm">🛡️ VOL.20 连续第五批：伤兵、编纂官、阿肯（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第五批：伤兵、编纂官、阿肯</div>
        <div class="text-gray-300 leading-relaxed">资格与六句文案独立交叉审无阻断。新三个location逐个显式来源，不泛化室内/林地，不触发病房救治、档案谜题、森林剧情。</div>
        <div class="text-gray-300 leading-relaxed">远征伤兵（house:House1Sickroom/InjuredSoldier/npc_v_injured）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你躺着就好，别勉强。」→「伤兵：嗯，心里急，身子却不肯听使唤。我就这么躺着，能省一点劲是一点。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你还是挂念着外头。」→「伤兵：是啊，眼睛闭上了，心思还在外头转。想歇一歇，也没那么容易。」</div>
        <div class="text-gray-300 leading-relaxed">皇家图书编纂官（house:PalaceSideHall/RoyalArchivist/npc_p_archivist）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「看不清的地方就留白？」→「编纂官：留白让人看见疑问，硬填一个字，却会把疑问藏起来。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你对字句真仔细。」→「编纂官：宁可多停一会儿，也不赶着落笔。有些地方，着急是帮不上忙的。」</div>
        <div class="text-gray-300 leading-relaxed">流亡难民·阿肯（maze_wood/Aken/npc_w_refugee）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「家人的手让你安心？」→「阿肯：嗯。轻轻碰着，就不用每一步都回头看。我还是舍不得松得太快。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「愿这片树荫能安宁些。」→「阿肯：谢谢。我也只盼这一点，心里装着家人，别的愿望反倒说不出来。」</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第五批：伤兵、编纂官、阿肯」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch6-original>
        <div class="font-bold text-teal-300 text-sm">👑 VOL.20 连续第六批：王宫三位普通人物（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第六批：王宫三位普通人物</div>
        <div class="text-gray-300 leading-relaxed">资格与文案独立交叉审无阻断。三位同属chen_hui_palace story宿主，精确身份准入，不含国王、侍女或其它事件人物。</div>
        <div class="text-gray-300 leading-relaxed">宫廷大臣谢礼（Minister/npc_p_minister）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你很在意城外的人。」→「谢礼：殿里一句话，外头却要过日子。我想的，正是这一层。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「这份担子不好放下。」→「谢礼：我不敢把它只当纸上的几句话。想得再周全，也总怕还有人没顾到。」</div>
        <div class="text-gray-300 leading-relaxed">神官莫远（RoyalPriest/npc_p_priest）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你也会害怕吗？」→「莫远：会。心里怕，并不丢人；只是还有该做的事，不能只顾着怕。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你也该让自己缓一缓。」→「莫远：谢谢。让我先把这一口气放平，别让担忧把手脚搅乱。」</div>
        <div class="text-gray-300 leading-relaxed">近卫骑士长（KnightCaptain/npc_p_knight_c）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你很看重同伴。」→「骑士长：身旁有人，步子就不能只按自己性子来。不能光想着自己冲得快。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你自己也这样操练？」→「骑士长：当然。嘴上说得再熟，脚下也得记着，不能只拿话要求别人。」</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第六批：王宫三位普通人物」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch7-original>
        <div class="font-bold text-teal-300 text-sm">📡 VOL.20 连续第七批：信号兵、公民、船匠（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第七批：信号兵、公民、船匠</div>
        <div class="text-gray-300 leading-relaxed">三身份普通资格/实际story来源/六文案交叉审无阻断。飞艇原离场只处理Prophet，帝都与船匠无身份专用事件；不改变撤离/帝都结果/授船/航路。</div>
        <div class="text-gray-300 leading-relaxed">甲板信号兵（empire_airship/DeckSignalman/npc_airship_decksignalman）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「举旗时也会紧张？」→「信号兵：会。越是怕手抖，越要把心先按住。我也只是个想平安回家的人。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「辛苦了，还要守着这里。」→「信号兵：有人应一声，心里就踏实些。眼下先顾着手头这点事。」</div>
        <div class="text-gray-300 leading-relaxed">迷茫的帝国公民（empire_capital/LostCitizen/npc_em_citizen）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你不用急着开口。」→「公民：谢谢。我还没想清的事，不想硬装作自己懂了。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「心里还是很乱？」→「公民：乱。有些念头习惯了，想换个想法，却连第一句都不知怎么说。」</div>
        <div class="text-gray-300 leading-relaxed">造船船坞大师（ff1_pravoka/PravokaShipwright/ff1_pravoka_shipwright）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「板缝值得再看一遍？」→「船匠：眼睛看过了，心里还会惦着。我宁愿多瞧一眼，也不爱催着自己收手。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你对手上的活很认真。」→「船匠：做惯的活也不能糊弄。哪怕只差一点，自己心里也会硌得慌。」</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第七批：信号兵、公民、船匠」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch8-original>
        <div class="font-bold text-teal-300 text-sm">🕯️ VOL.20 连续第八批：神殿两位普通侍童（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第八批：神殿两位普通侍童</div>
        <div class="text-gray-300 leading-relaxed">四文案/资格/正式cave来源独立交叉审无阻断。原文各三句不动，只个人心绪，不承诺安全/救援/祈祷效果。</div>
        <div class="text-gray-300 leading-relaxed">守石侍童甲（WestAcolyte/npc_t_acolyte_1）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「我听着，慢慢说。」→「侍童甲：好……熟悉的话还在心里，只是一时没排好队。我先不催自己了。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你很惦记外面的田野。」→「侍童甲：是啊，想到那些田地，心里就沉沉的。背过的话原来不只是纸上的字。」</div>
        <div class="text-gray-300 leading-relaxed">守石侍童乙（EastAcolyte/npc_t_acolyte_2）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「我在听你说。」→「侍童乙：有人听着，我就不必一口气说完。声音还在发颤，你别笑我。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「不用勉强自己装镇定。」→「侍童乙：嗯。我就是怕，手心还冒汗呢。说出来，总比一个人闷着好。」</div>
        <div class="text-gray-300 leading-relaxed">独立origin_temple cave来源，不伪装story：正式scene/script/map、根Player=_player、snapshot owner同当前party且cycle一致、无有效puzzle overlay。原story/interior/village准入保持，未知kind拒绝。私夹具在入树前已读intro/无puzzle/安全落点，ready同步冻结host及已有子树physics，防首个physics明怪接触；只会话_process和显示，不自然跑图。退出先释放cave再恢复快照，防旧退出覆盖。生产不加冻结机制，原对话锁已有移动/接触/入口保护。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第八批：神殿两位普通侍童」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch9-original>
        <div class="font-bold text-teal-300 text-sm">🏘️ VOL.20 连续第九批：三个无全局ID普通居民（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第九批：三个无全局ID普通居民</div>
        <div class="text-gray-300 leading-relaxed">疏散书记/停钟看守/泥板抄录员的资格、六文案与内部复合索引方案交叉审闭；三个node在当前maps/interactables各唯一。LOCAL_RESPONSES按固定location/node存，不新增npc_id或修改原目录。候选识别以内部显式node名单为先，任意来源/身份失败返回已接管，不fallback旧对白；未列入人物保持原路。资格严格要求无npc_id字段与metadata、无服务/阶段/物件，固定location下唯一canonical且source全守卫通过，持续_live沿冻结location核验。旧for_resident API/RESPONSES与token/owner/输入锁不变。</div>
        <div class="text-gray-300 leading-relaxed">疏散书记（empire_capital/EvacuationClerk；原无npc_id）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「问名字时，你很耐心。」→「书记：我想听人把自己的名字说清。多等一会儿，也比催得他更慌好。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你把人放在财产前头。」→「书记：是啊。纸上能列许多项，心里这个先后，可不能含糊。」</div>
        <div class="text-gray-300 leading-relaxed">停钟看守（empire_capital/Clockkeeper；原无npc_id）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「钟停着，你还这么仔细。」→「看守：手上有这点熟悉的事，心里才不至于乱转。慢慢做，我也能慢慢定下来。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你很惦记这口钟。」→「看守：惦记啊。看惯了的东西，哪能说不在意就不在意。我只是舍不得敷衍它。」</div>
        <div class="text-gray-300 leading-relaxed">泥板抄录员（house:PalaceSideHall/PalaceCopyist；原无npc_id）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「肩膀僵了就歇一歇。」→「抄录员：是该歇歇。心里惦着末尾那几个字，身子倒先提醒我慢一点。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「字写到末尾也不能含糊。」→「抄录员：最怕前头认真，临了却图省事。越到末尾，我越想把那股急劲按住。」</div>
        <div class="text-gray-300 leading-relaxed">抄录员location为house:PalaceSideHall，原map仍chen_hui_palace，不混用。回复不登记/修钟/抄录，不添历史、撤离、谜题或安全结局。未来同node多location须由内部正式宿主选唯一候选或拒绝，不能按显示名或metadata猜准入；本批未扩泛化行为。</div>
        <div class="text-gray-300 leading-relaxed">第九批实施补充：输入与owner/cycle语义保持，新增失效反馈检查发现旧token读取诊断与撤token孤锁。按有效RED修退休：has_meta先读；无token也仅在确证精确旧窗口/等待阶段时清自有bool，外来token/新B不动。Controller仅has_meta短路，默认普通对白行为保持。独审与三阶段撤token/两B保锁绿测闭，不以消诊断冒孤锁已修。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第九批：三个无全局ID普通居民」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-batch10-original>
        <div class="font-bold text-teal-300 text-sm">🏛️ VOL.20 连续第十批：帝都三位普通人物（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">连续第十批：帝都三位普通人物</div>
        <div class="text-gray-300 leading-relaxed">资格/六文案交叉审闭，三node全目录唯一，沿现有empire_capital来源和local解析，仅增三项，无新身份/业务功能/剧情。</div>
        <div class="text-gray-300 leading-relaxed">卸甲卫兵（DisarmedGuard）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「手还不习惯空着？」→「卫兵：是啊，手比心思还快。明明已经空着，还是会去找那个熟悉的位置。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「不用急着逼自己适应。」→「卫兵：嗯。我想慢慢分清，哪些是习惯，哪些才是自己愿意做的。」</div>
        <div class="text-gray-300 leading-relaxed">分粮人（BreadDistributor）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你总先顾着别人。」→「分粮人：心里总想着，等着的人也会饿、也会冷。手头忙一点，我倒没那么慌。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你自己也别忘了歇口气。」→「分粮人：记着呢。忙起来没个停，我也得时不时提醒自己一下。」</div>
        <div class="text-gray-300 leading-relaxed">宫门传令员（PalaceMessenger）：</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「你不用一口气说完。」→「传令员：好。我只怕漏字，越急越不顺。有人肯等，我就能把话慢慢理清。」</div>
        <div class="text-gray-300 leading-relaxed pl-3">• 「把话记牢，很费心吧。」→「传令员：费心。心里一遍遍过着，嘴上还得留神，怕自己图快，反倒把话绊住。」</div>
        <div class="text-[10px] text-gray-500">按 VOL.20「连续第十批：帝都三位普通人物」全节原文照录。不建立关系值或任务义务，不裁定 28 与 29。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol20-appendix-a-original>
        <div class="font-bold text-teal-300 text-sm">📋 VOL.20 附录 A：10 批次可选回应全量台账与会话锁速查（原文照录）</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">附录 A：已交付 10 批次（29 位）普通 NPC 可选回应全量台账与会话锁速查表（截至 2026-10-23）</div>
        <div class="text-gray-400 italic leading-relaxed"><strong class="text-gray-100"> 合同边界声明</strong></div>
        <div class="text-gray-400 italic leading-relaxed">本附录严格汇总上文第一至第十批已获准实施的 <strong class="text-gray-100">29 位普通无服务 NPC</strong>（共 <strong class="text-gray-100">58 条可选回应</strong>）及 <code>npc_optional_reply_session.gd</code> 会话锁/来源守卫规范，不新增任何关系值、任务旗标、奖励或时间冻结效果。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">A.1 十批次 29 位普通居民身份、宿主来源与双选项速查总表</div>
        <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">批次</th><th class="py-1 pr-2">角色名称</th><th class="py-1 pr-2"><code>npc_id</code>（无全局 ID 者标 <code>LOCAL</code>）</th><th class="py-1 pr-2"><code>location_key</code> / <code>node_name</code></th><th class="py-1 pr-2">正式宿主场景类型</th><th class="py-1 pr-2">选项 1 文本</th><th class="py-1 pr-2">选项 2 文本</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 1 批</strong></td><td class="py-1 pr-2">守卫雷恩</td><td class="py-1 pr-2"><code>npc_v_guard_gate</code></td><td class="py-1 pr-2"><code>chen_hui_gate / Guard</code></td><td class="py-1 pr-2"><code>village_scene.tscn</code></td><td class="py-1 pr-2">我会先看看同伴的状态。</td><td class="py-1 pr-2">你守门时也多保重。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 1 批</strong></td><td class="py-1 pr-2">守卫老齐</td><td class="py-1 pr-2"><code>npc_v_guard_wall</code></td><td class="py-1 pr-2"><code>chen_hui_gate / OldGuard</code></td><td class="py-1 pr-2"><code>village_scene.tscn</code></td><td class="py-1 pr-2">您最盼望什么？</td><td class="py-1 pr-2">我会记得平安回来。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 1 批</strong></td><td class="py-1 pr-2">老农李伯</td><td class="py-1 pr-2"><code>npc_v_farmer</code></td><td class="py-1 pr-2"><code>chen_hui_gate / Farmer</code></td><td class="py-1 pr-2"><code>village_scene.tscn</code></td><td class="py-1 pr-2">土这么硬，您还要忙吗？</td><td class="py-1 pr-2">您也歇一会儿吧。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 2 批</strong></td><td class="py-1 pr-2">牧羊人</td><td class="py-1 pr-2"><code>npc_r_shepherd</code></td><td class="py-1 pr-2"><code>chen_hui_road / Shepherd</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">我会放轻脚步。</td><td class="py-1 pr-2">我也慢慢说。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 2 批</strong></td><td class="py-1 pr-2">酒保查理</td><td class="py-1 pr-2"><code>npc_c_tavern_b</code></td><td class="py-1 pr-2"><code>house:CapeTavern / Charlie</code></td><td class="py-1 pr-2"><code>CapeTavern.tscn</code> (<code>village_interior.gd</code>)</td><td class="py-1 pr-2">店里收拾得真整齐。</td><td class="py-1 pr-2">你也坐一会儿吧。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 2 批</strong></td><td class="py-1 pr-2">灯塔老人</td><td class="py-1 pr-2"><code>npc_c_lighthouse</code></td><td class="py-1 pr-2"><code>house:CapeLighthouseTop / LighthouseKeeper</code></td><td class="py-1 pr-2"><code>CapeLighthouseTop.tscn</code> (<code>lighthouse_interior.gd</code>)</td><td class="py-1 pr-2">天天照看灯，很费心吧。</td><td class="py-1 pr-2">我会记得这盏灯。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 3 批</strong></td><td class="py-1 pr-2">村民阿梅</td><td class="py-1 pr-2"><code>npc_v_mother</code></td><td class="py-1 pr-2"><code>chen_hui_gate / VillageMother</code></td><td class="py-1 pr-2"><code>village_scene.tscn</code></td><td class="py-1 pr-2">愿他们都平安。</td><td class="py-1 pr-2">你也要照顾好自己。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 3 批</strong></td><td class="py-1 pr-2">孩童小皮</td><td class="py-1 pr-2"><code>npc_v_boy</code></td><td class="py-1 pr-2"><code>chen_hui_gate / VillageBoy</code></td><td class="py-1 pr-2"><code>village_scene.tscn</code></td><td class="py-1 pr-2">你真爱四处张望。</td><td class="py-1 pr-2">鞋底都磨破了？</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 3 批</strong></td><td class="py-1 pr-2">报信修道士</td><td class="py-1 pr-2"><code>npc_r_monk</code></td><td class="py-1 pr-2"><code>chen_hui_road / TempleMessenger</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你先缓口气。</td><td class="py-1 pr-2">你已经把话说清楚了。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 4 批</strong></td><td class="py-1 pr-2">码头吊机领班</td><td class="py-1 pr-2"><code>npc_c_dockworker</code></td><td class="py-1 pr-2"><code>cape_town / DockForeman</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">喊号子也讲节奏？</td><td class="py-1 pr-2">你也别急坏了。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 4 批</strong></td><td class="py-1 pr-2">醉倒的老水手</td><td class="py-1 pr-2"><code>npc_c_bard_fan</code></td><td class="py-1 pr-2"><code>house:CapeTavern / OldSeaman</code></td><td class="py-1 pr-2"><code>CapeTavern.tscn</code></td><td class="py-1 pr-2">只记得半句，也还想唱？</td><td class="py-1 pr-2">你先歇口气。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 5 批</strong></td><td class="py-1 pr-2">远征伤兵</td><td class="py-1 pr-2"><code>npc_v_injured</code></td><td class="py-1 pr-2"><code>house:House1Sickroom / InjuredSoldier</code></td><td class="py-1 pr-2"><code>House1Sickroom.tscn</code></td><td class="py-1 pr-2">你躺着就好，别勉强。</td><td class="py-1 pr-2">你还是挂念着外头。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 5 批</strong></td><td class="py-1 pr-2">皇家图书编纂官</td><td class="py-1 pr-2"><code>npc_p_archivist</code></td><td class="py-1 pr-2"><code>house:PalaceSideHall / RoyalArchivist</code></td><td class="py-1 pr-2"><code>PalaceSideHall.tscn</code></td><td class="py-1 pr-2">看不清的地方就留白？</td><td class="py-1 pr-2">你对字句真仔细。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 5 批</strong></td><td class="py-1 pr-2">流亡难民·阿肯</td><td class="py-1 pr-2"><code>npc_w_refugee</code></td><td class="py-1 pr-2"><code>maze_wood / Aken</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">家人的手让你安心？</td><td class="py-1 pr-2">愿这片树荫能安宁些。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 6 批</strong></td><td class="py-1 pr-2">宫廷大臣谢礼</td><td class="py-1 pr-2"><code>npc_p_minister</code></td><td class="py-1 pr-2"><code>chen_hui_palace / Minister</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你很在意城外的人。</td><td class="py-1 pr-2">这份担子不好放下。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 6 批</strong></td><td class="py-1 pr-2">神官莫远</td><td class="py-1 pr-2"><code>npc_p_priest</code></td><td class="py-1 pr-2"><code>chen_hui_palace / RoyalPriest</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你也会害怕吗？</td><td class="py-1 pr-2">你也该让自己缓一缓。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 6 批</strong></td><td class="py-1 pr-2">近卫骑士长</td><td class="py-1 pr-2"><code>npc_p_knight_c</code></td><td class="py-1 pr-2"><code>chen_hui_palace / KnightCaptain</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你很看重同伴。</td><td class="py-1 pr-2">你自己也这样操练？</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 7 批</strong></td><td class="py-1 pr-2">甲板信号兵</td><td class="py-1 pr-2"><code>npc_airship_decksignalman</code></td><td class="py-1 pr-2"><code>empire_airship / DeckSignalman</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">举旗时也会紧张？</td><td class="py-1 pr-2">辛苦了，还要守着这里。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 7 批</strong></td><td class="py-1 pr-2">迷茫的帝国公民</td><td class="py-1 pr-2"><code>npc_em_citizen</code></td><td class="py-1 pr-2"><code>empire_capital / LostCitizen</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你不用急着开口。</td><td class="py-1 pr-2">心里还是很乱？</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 7 批</strong></td><td class="py-1 pr-2">造船船坞大师</td><td class="py-1 pr-2"><code>ff1_pravoka_shipwright</code></td><td class="py-1 pr-2"><code>ff1_pravoka / PravokaShipwright</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">板缝值得再看一遍？</td><td class="py-1 pr-2">你对手上的活很认真。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 8 批</strong></td><td class="py-1 pr-2">守石侍童甲</td><td class="py-1 pr-2"><code>npc_t_acolyte_1</code></td><td class="py-1 pr-2"><code>origin_temple / WestAcolyte</code></td><td class="py-1 pr-2"><code>origin_temple</code> (Cave 宿主)</td><td class="py-1 pr-2">我听着，慢慢说。</td><td class="py-1 pr-2">你很惦记外面的田野。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 8 批</strong></td><td class="py-1 pr-2">守石侍童乙</td><td class="py-1 pr-2"><code>npc_t_acolyte_2</code></td><td class="py-1 pr-2"><code>origin_temple / EastAcolyte</code></td><td class="py-1 pr-2"><code>origin_temple</code> (Cave 宿主)</td><td class="py-1 pr-2">我在听你说。</td><td class="py-1 pr-2">不用勉强自己装镇定。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 9 批</strong></td><td class="py-1 pr-2">疏散书记</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>empire_capital / EvacuationClerk</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">问名字时，你很耐心。</td><td class="py-1 pr-2">你把人放在财产前头。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 9 批</strong></td><td class="py-1 pr-2">停钟看守</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>empire_capital / Clockkeeper</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">钟停着，你还这么仔细。</td><td class="py-1 pr-2">你很惦记这口钟。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 9 批</strong></td><td class="py-1 pr-2">泥板抄录员</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>house:PalaceSideHall / PalaceCopyist</code></td><td class="py-1 pr-2"><code>PalaceSideHall.tscn</code></td><td class="py-1 pr-2">肩膀僵了就歇一歇。</td><td class="py-1 pr-2">字写到末尾也不能含糊。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 10 批</strong></td><td class="py-1 pr-2">卸甲卫兵</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>empire_capital / DisarmedGuard</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">手还不习惯空着？</td><td class="py-1 pr-2">不用急着逼自己适应。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 10 批</strong></td><td class="py-1 pr-2">分粮人</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>empire_capital / BreadDistributor</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你总先顾着别人。</td><td class="py-1 pr-2">你自己也别忘了歇口气。</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">第 10 批</strong></td><td class="py-1 pr-2">宫门传令员</td><td class="py-1 pr-2"><code>LOCAL</code>（无 <code>npc_id</code>）</td><td class="py-1 pr-2"><code>empire_capital / PalaceMessenger</code></td><td class="py-1 pr-2"><code>story_map.tscn</code></td><td class="py-1 pr-2">你不用一口气说完。</td><td class="py-1 pr-2">把话记牢，很费心吧。</td></tr>
          </tbody>
        </table></div>
        <div class="text-gray-400 italic leading-relaxed">官网双选台账对照见本卷 <strong class="text-gray-100">附录 B</strong>。那是可筛选的选项文本卡，不是会话锁或双选运行时。附录标题写 29 位，本表实列 28 行；差异以附录 B 记录为准，本批不改写本表。</div>
        <div class="font-bold text-amber-200 text-[11px] pt-1">A.2 会话状态机与 <code>modal_lock_token</code> 锁交接契约速查</div>
        <pre class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">stateDiagram-v2
    [*] --&gt; Original_Dialogue: 走近候选普通 NPC 触发原对白
    Original_Dialogue --&gt; Retired: 中途取消原对白 (不弹选择窗)
    Original_Dialogue --&gt; Wait_Input_Release: 原对白自然结束 (_on_ended 同步捕获 modal_lock_token)
    Wait_Input_Release --&gt; Retired: 按取消键 / 换档 / 换图 / 节点离树
    Wait_Input_Release --&gt; Choice_Panel: 确认/E/鼠标旧按压完全释放 (默认聚焦第 3 项「先告辞」)
    Choice_Panel --&gt; Retired: 选择「先告辞」或取消关闭
    Choice_Panel --&gt; Reply_Dialogue: 独立新按压选中回应 1 或 2 (先脱离旧窗，移交锁归属)
    Reply_Dialogue --&gt; Retired: 单句反馈读完或取消 (不再循环弹窗，释放 modal_lock_token)</pre>
        <div class="text-gray-400 italic leading-relaxed"><code>modal_lock_token</code> 状态机以本图为准。官网工坊只在页眉提到该锁名，没有做成会话推演，见 <strong class="text-gray-100">附录 B</strong>。</div>
        <div class="text-[10px] text-gray-500">按 VOL.20 附录 A 原文照录，含 A.1 速查总表与 A.2 会话状态机 mermaid 源码（只展示源码）。附录标题写 29 位、A.1 实列行数按原文保留，不裁定 28 与 29；不建立关系值或任务义务。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol20-portal-appendix-b-original>
          <div class="font-bold text-cyan-100 text-[11px]">附录 B：门户站点对照：10 批次双选台账（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网场景页工坊（v2.2.358，#sky-city-npc-studio）居民页签对照本卷 A.1。它是可过滤的选项文本卡，<strong class="text-gray-100">不是</strong>原对白结束后的双选窗、modal_lock_token 交接或单句反馈运行时，也不能把「58 条回应」或页签上的「(29)」写成已在网页可玩。合同仍是：回应只改变本次交谈接下来显示哪句话，不建立关系值或任务义务。docs 索引里若出现「好感度」字样，不能据此写成关系系统已实现。天空之城 15 景对照见《21_SKY_CITY_TOWNS.md》<strong class="text-gray-100">§7</strong>。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：居民页签 /vble/scenes#vol20-npc-ledger-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/ScenesView.vue（resident29Ledger / filteredResident29Ledger）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">B.1 已实现（官网展示）</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">A.1 二十八行身份与双选项</td><td class="py-1 pr-2">与本表对应的 28 人：批次、名称、npc_id（第 9–10 批标 LOCAL）、地点键、选项 1 / 选项 2 文本均可对上</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复总表</strong>。宿主栏有缩写：查理、灯塔老人未附脚本名，两名侍童写 origin_temple (Cave)，本表仍是带脚本名 / 「Cave 宿主」的写法。过滤框只做本地筛选</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">台上第 29 张卡</td><td class="py-1 pr-2">数组在第 4 批之后多出「第4批补」海角老船匠 npc_c_shipwright（cape_town / OldShipwright，选项为「木料闻着还有海风味。」「这艘船一定很结实。」）</td><td class="py-1 pr-2">附录标题与声明写 <strong class="text-gray-100">29 位 / 58 条</strong>，A.1 实列 <strong class="text-gray-100">28 行</strong>。正文第四批只写港内两位（领班、老水手），<strong class="text-gray-100">没有</strong>此条。本批不把该补行写入合同，也不把 28 改写成已统一的 29</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">B.2 未纳入或不得误读</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">原对白后选择窗、「先告辞」、锁交接与单句 NPC 反馈</td><td class="py-1 pr-2">A.2、文首目的</td><td class="py-1 pr-2">卡片只列出玩家选项，不播放反馈句，也没有会话状态机。现于每张居民卡加会话推演：「原对白自然结束」后显示「想再说点什么？」及两句回应与「先告辞」；选回应后显示本卷各批正文记录的该选项反馈句，读完退出；「取消原对白」不弹选择窗；告辞结束且不追加台词。海角老船匠的反馈句本卷未收录，选其选项时只提示未收录。锁交接原不在此演示。现于居民卡下方加 modal_lock_token 锁交接推演：按 A.2 状态图逐步推进，「原对白自然结束」进入等待释放并显示本会话持有锁；旧按压未完全释放时仍停在等待释放；完全释放后进入选择窗并默认聚焦「先告辞」；独立新按压选回应时先脱离旧窗、移交锁归属，「旧窗口退树」不清掉新会话的锁；反馈读完或取消后释放锁。取消原对白、等待释放阶段取消 / 换档 / 换图 / 节点离树、告辞或取消关闭均进入 Retired。锁只显示持有或已释放，不给 token 取值。仍只是展示台；锁交接推演下方按 A.2 原文照录会话状态机 mermaid 源码（只展示源码，不裁定 28 与 29）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">关系值、任务旗、奖励、时间冻结</td><td class="py-1 pr-2">附录合同边界、文首</td><td class="py-1 pr-2">居民页签顶部合同边界条已写明不建立关系值/任务义务、不发奖励、不冻结时间；仍无好感度交互</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续城镇对白沙盘等工坊</td><td class="py-1 pr-2">本页后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">B.3 门户展示验收对照</div>
          <div class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网居民页签，不是引擎，亦不裁定 28 与 29 的统一个数）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">NPC-PORTAL-01</td><td class="py-1 pr-2">A.1 二十八人的 ID、地点与双选项可对上</td><td class="py-1 pr-2">可见对应卡片；宿主缩写见上，不以卡片改写本表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">NPC-PORTAL-02</td><td class="py-1 pr-2">会话锁与「不建立关系值」保持为设计合同</td><td class="py-1 pr-2">页眉可见 modal_lock_token 字样，没有可玩的双选或好感度</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.20 附录 B～B.3 原文照录；门户对照说明，展示不代表验收已通过。居民 28 与 29 的统一个数仍不裁定。</div>
      </div>
      </div>
    </div>
    <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol21-doc-title-original>
      <div class="font-bold text-violet-300 text-[11px]">📄 VOL.21 文档标题（原文照录）</div>
        <div class="font-bold text-emerald-300 text-sm">城镇店铺建筑标牌、公墓地宫六层与天空之城探索规范</div>
        <div class="text-gray-300 leading-relaxed">(Town Buildings &amp; Signs, 6-Floor Cemetery Dungeon &amp; Sky City Exploration Spec)</div>
        <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">版本：v1.0.0｜创建日期：2026-10-06</strong></div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol21-delivery-status-original>
        <div class="font-bold text-cyan-100 text-[11px]">2026-10-24 当前交付状态</div>
        <div class="text-gray-300 leading-relaxed">天空正式入口与来源保存已按真人整包批准完成（7ea243143），云上海市四店也已批准并实现（a36a8cc33）：24项既有商品、原价、首次到访营业、门头主动交易及白黑选系。分别见天空入口验证与四店验证。本页较早“静态/未注册/未经营”描述属于当时阶段，不代表当前未交付；原十五景布局与两条市场正式边保持。随后依真人明确选择，西南道具楼兼营100G住宿已接通，复用原宿屋收费/健康免费/恢复规则；未增加内室或新战斗。</div>
      <div class="text-[10px] text-gray-500">按 VOL.21 文首「2026-10-24 当前交付状态」原文照录；四店 24 项商品与价格明细文档未给出，不在此补写。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol21-overview>
      <div class="font-bold text-teal-300 text-sm">🏙️ VOL.21 §1 架构总览与新增模块（原文展示）</div>
      <div class="text-gray-300">本文档明确三大核心系统与场景规范：</div>
      <div class="text-gray-300">1. 城镇/村庄/大城市店铺建筑统一立面与标识系统：</div>
      <div class="pl-3 text-gray-300">店铺实体房屋外观、顶部门面招牌印字（“大平清理”、“防盗”）、店铺类型专属图标与黑白魔法细分；</div>
      <div class="pl-3 text-gray-300">旅馆/睡眠之店（Inn/Sleep Shop）专属独立建筑、门楣“睡觉（Zzz/月亮）”图标识别。</div>
      <div class="text-gray-300">2. 公墓墓地六层倒悬地宫场景 (Cemetery Dungeon 6F~1F)：</div>
      <div class="pl-3 text-gray-300">准入前置与剧情触发链；</div>
      <div class="pl-3 text-gray-300">亡灵怪物（僵尸、野鬼等）支持使用“恢复剂/治疗药水 (Potion)”及“魔法恢复术 (Cure/Heal)”直接造成等额真实伤害消灭；</div>
      <div class="pl-3 text-gray-300">墓穴棺椁开启机制与宝箱解谜系统（获取强力实用道具）；</div>
      <div class="pl-3 text-gray-300">倒悬 6 层结构（地表最浅为 6F，向下深入直至最底层 1F），最深处 1F 盘踞会召唤从者的守关 Boss。</div>
      <div class="text-gray-300">3. 天空之城全域场景落地推进 (Sky City Integration)：</div>
      <div class="pl-3 text-gray-300">结合前置 15 个空域场景规划，完成天空之城核心神殿、云上海市、机械浮岛等层级的剧情与地图拓扑接入。</div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §1 原文展示；各模块细则见下方 §2 店铺招牌、门牌总表、公墓六层与天空之城 15 景展示。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol21-landing-log-original>
      <div class="font-bold text-emerald-300 text-sm">🏘️ VOL.21 §2.2 当前落地（2026-10-22）（原文照录，点击展开）</div>
      <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
        <summary class="cursor-pointer font-bold text-emerald-200">展开 §2.2 落地记录原文</summary>
        <div class="mt-2 space-y-1.5">
      <div class="font-bold text-amber-200 text-[11px] pt-1">2.2 当前落地（2026-10-22）</div>
      <div class="text-gray-300 leading-relaxed">既有普拉博卡、艾尔芙、复苏世界三旅店与艾尔芙药屋现有独立房屋入口，已接中文用途与“大平清理・防盗”原生矢量门牌；只作显示、不增加交易或碰撞。沙月月影客栈为已获准的独立外观草稿及80G内室，现月牙挂牌不重复叠牌。随后补世界树自然药坊与古王遗都军械库（武器防具共标），再补宁静村玛莎宿屋、瓦尔特工坊与海角锻造工坊，该批达到九处统一标牌；王宫御膳/抄录混合侧厅保持原名称，不代表全世界商业设施已完成。证据见 <code>docs/verification/regional-shop-signs-20261022</code> 、<code>docs/verification/regional-shop-signs-extra-20261022</code>、<code>docs/verification/cottage-shop-signs-20261022</code> 与 <code>docs/verification/moon-inn-room-20261022</code>。</div>
      <div class="text-gray-300 leading-relaxed">帝都南端新增救济所低屋草稿及安全内室，沿原100G管事服务与40–44级母地图身份；实际石墙碰撞独立于屋顶，原居民与通路不移。外观已作内部复核，尚未获用户视觉验收；证据见 <code>docs/verification/capital-relief-house-20261022</code>。米西迪亚访学馆旧四候选路线拒绝，随后按获准独立东院方案接线；海角鱼铺首候选因旧路线与船长身体冲突也未落地，未将候选计入已完成建筑。</div>
      <div class="text-gray-300 leading-relaxed">艾尔芙既有白、黑魔法树屋已分别增加“白魔法／黑魔法”与白光十字／紫晶球原生门牌，沿用“大平清理・防盗”副字，该轮达到十一处统一门牌。两块牌位于原树屋门洞上方，随原楼体排序、遮挡；原树屋材质、教师及各四法术货架保持。证据见 <code>docs/verification/elfheim-magic-shop-signs-20261022</code>，尚未用户像素视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">随后为黄昏避难宿舍的原帐篷补“休息睡眠”牌、影乡忍具隐屋补“忍具店”与四角镖牌，现十三处统一门牌。宿舍沿原60G床位服务；忍具店保留卷轴／烟雾弹与手里剑武器两类供应。三地继承的道路布景统一读取显式显示字段，原楼体、入口、商品与价格保持。帐篷牌位已按放大原图门尖上移，未改原帐篷材质。证据见 <code>docs/verification/shelter-shadow-shop-signs-20261022</code>；其余露天商人仍待独立建筑方案，不代表全世界设施已完成。</div>
      <div class="text-gray-300 leading-relaxed">米西迪亚访学馆随后接入获准短支路与独立院落，保留原馆主100G服务及自动入门，增加“休息睡眠”原生牌，统一标牌现十四处。旧正门候选均未复用；实际碰撞只覆盖石墙，不覆盖屋顶。见 <code>docs/verification/mysidia-guest-court-20261022</code>；未用户视觉验收，不代表全世界商业设施完成。</div>
      <div class="text-gray-300 leading-relaxed">织造城工坊按新增授权接入独立东院，旧东墙只开支路口，旧车间及居民主线不移。复用原工坊PNG，原两商人迁同一接待装配室并保留各原货架与价格；门上“武器防具”原生牌使统一标牌达到十五处。证据见 <code>docs/verification/factory-gear-workshop-court-20261022</code>，旧正门拒绝记录保留，未用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">复苏世界东侧原屋接入归乡药铺：原位自动门与新正式避门路线重验通过，原药师及六货架迁柜台内室；楼体、宿屋、其余居民与尾声推进不移，无新图。原生“道具店”牌使统一标牌达到十六处，见 <code>docs/verification/restored-apothecary-revalidation-20261022</code>。旧路线拒绝记录继续保留；隔离运行通过不代表自然结局或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">海角鱼铺随后按补齐其余现商业独立前场的明确授权接入北岸东院与短桥，复用原cottage和柜台桌内室，原鱼贩四货架/原价保持。旧船长、码头、海面与八门不移，自动门及“道具店”牌使统一标牌达到十七处；旧512/352被船长身体阻挡的候选继续拒绝。见 <code>docs/verification/cape-fish-shop-court-20261022</code>，隔离正式16例及旧Cape几何1例分别通过，未用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">织造城现东院随后北接工人互助药铺的独立尽端院落，保持原1728边界及旧工坊/母镇出口，只从院外旧阻挡中划出北院和支路。原无ID药师及1/4/9原价完整迁柜台内室，不增治疗或赠药业务；复用工业屋的新“道具店”牌使统一标牌达到十八处。见 <code>docs/verification/factory-aid-pharmacy-court-20261022</code>，独立隔离验证通过，不冒自然主线或视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">影乡原采药人随后迁东侧尽端院的竹叶药屋，复用和风屋与原四货架/原价，旧族长屋、忍具隐屋及告别显隐完整保持。自动门前独立院落与第十九处“道具店”原生牌已接；原两内室及鬼子岛仍默认1280范围。见 <code>docs/verification/shadow-herb-house-court-20261022</code>，实际私QA通过，尚未用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">古王遗都互助药室随后接独立东院，以同城现白金拱门作为残殿药室入口，仅两侧柱体碰撞保中间门洞。原遗都医者/四原药价完整迁柜台石室，旧酒馆、军械库、戈闻显隐与王陵门锁保持；新增第二十处统一原生用途牌。见 <code>docs/verification/old-kingdom-aid-room-court-20261022</code>，实际私QA通过，非自然剧情或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">帝都街角药铺随后接独立东尽端院，复用同城已用的中性workshop；原无ID医师五货架原价完整迁柜台桌室，原100G救济所/御座/旧门与主线不动。新增第二十一处统一原生用途牌，默认下水道仍1280；证据 <code>docs/verification/capital-medic-house-court-20261022</code>，实际私QA通过，非玩家视觉或自然Boss验收。</div>
      <div class="text-gray-300 leading-relaxed">沙月驼队护具铺随后接独立东院；同城中性商屋由内置image_gen新草稿和128RGBA严格处理得到，原无ID护具商三货原价完整迁柜台桌室，香料商与80G月影客栈不变。新增纯防具盾标与“防具店”，旧剑盾“武器防具”保留，当前第二十二处统一用途牌。原三室含剧场地毯实际默认隔离，见 <code>docs/verification/sand-moon-armor-house-court-20261022</code>，非用户视觉批准或自然剧情验收。</div>
      <div class="text-gray-300 leading-relaxed">沙月驼队香料铺复用同中性商屋接既有1728范围独立南院，原npc_s_spice三货原价全row迁柜台桌室；旧护具院、80G客栈与主线原样。第23处统一item用途牌，新旧三屋12项与邻屋分组32项、区域3项通过，原件与两处已审肖像指纹漂移见 <code>docs/verification/sand-moon-spice-house-court-20261022</code>；非购买或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">秘法都学城药铺接现东院北前场，原无ID四货药剂师完整迁桌室；内置新白蓝金中性商楼草稿按实图64高正墙与原生item牌接线，第24用途牌。原100G访学馆/旧门/课程与主线保持；新旧8项、邻屋36项、区域3项分组通过，见 <code>docs/verification/mysidia-medic-house-court-20261022</code>，非用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-22 秘法都原白魔讲堂与黑魔回廊补小立面及白光十字／紫晶用途牌（第25、26处）。原门384,208／864,208、返384,288／864,288、两位教师各五货架和课程票据原样，未新增课程或房间；复用本城已生成中性商屋的紧凑衍生图，仅藏两门原路碑。原柱前景保留，招牌高于柱冠确保两行文字可读，仍有已记录图形交叠。新旧三组12项、旧课堂5项、区域3项分别通过；见 <code>docs/verification/mysidia-classroom-facades-20261022</code>，未购买、自然授课或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">宁静村原行商韩伯迁村东尽端独立道具铺，复用原村屋与白砖边界；原三屋、树田、门与主线保留，四件道具与显式50/30/80/150G原价不变。新增第27处原生“道具店”用途牌；原自动门1504,746与返回1504,800沿独立支路接线。正式新4项及原牌/Tab/病房/门重入10项、限定村密度1项分组通过；商业邻屋36项断言通过但退出有一条未归因警告，详细复测与一次等待失败也保原件；见 <code>docs/verification/ningjing-apothecary-court-20261022</code>。私有检查不代表自然剧情、购买或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-22 胡老板原驿道凉亭补第28处原生“道具店”用途牌，相对亭脚[-72,-168]；原商人位置、两货200/500G、1.25回收来源与成本上限、旧路门和碰撞均未改。新显示/公开几何2项与原报价、来源上下文各1项分组通过，见 <code>docs/verification/road-pavilion-shop-sign-20261022</code>。牌盖部分亭顶，不盖柜台与商人；未实际买卖、自然剧情或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-22 世界裂口原无ID救济药剂员完整迁 <code>RiftsReliefPharmacy</code> 柜台内室640,400；四货33/2/5/7及80/150/400/500G原价保持。新低窄两柱棚在原地面上接自动门496,680／返496,760，仅增两块铺路与第29处原生“道具店”牌；修女416,704、另六留守、旧三门/推进显隐、研究帐篷及异图60G宿舍不变。两个真实来源×两个联合队阶段、真实E四货取消重建/菜单与返回等4项检查通过，见 <code>docs/verification/rifts-relief-pharmacy-court-20261022</code>。旧大棚阻路方案已拒并保原件；新图和牌有棚顶交叠，未实际购买、净化、领取许可证、自然主线或用户视觉验收。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 狭缝原通路补给员旁复用中性木桶补静态物资与第30处原生“道具店”用途牌；原无ID补给员336,576、五货2/5/7/12/33及150/400/500/300/80G原价、旧浮台/人/门/主线保持，无新增房屋或门。桶脚400,576、完整2倍旧桶碰撞56×44，牌有24px非物理UI越台边；唯一候选探针1项、正式配置/两阶段组件2项及旧药铺限定首配置1项分别通过，见 <code>docs/verification/rift-supply-barrel-20261023</code>。组件宿主覆盖父ready，不执行许可证146授予、完整进图、E交易或自然剧情；非用户视觉批准。</div>
        </div>
      </details>
      <div class="text-[10px] text-gray-500">按 VOL.21 §2.2「当前落地（2026-10-22）」全部段落原文照录，记录大陆与裂口统一门牌从既有房屋到第 30 处的逐处落地过程。这是历史落地记录，30 处总表见本页 §6.1 对照。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol21-shop-signs>
      <div class="font-bold text-emerald-300 text-sm">🏪 VOL.21 §2 / §2.1 城镇建筑与店铺图标、门面招牌字样（原文展示）</div>
      <div class="text-gray-300">全世界所有的村落（Village）、城镇（Town）、大城市（Metropolis）中的商业设施均统一配置实体独立房屋建筑，杜绝露天无标摆摊，并在建筑门头/门楣上标注醒目的汉字与图形标识。</div>
      <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-emerald-100 space-y-0.5">
        <div>[建筑门楣] 大 平 清 理 ・ 防 盗</div>
        <div>【 店铺功能核心图标 】(⚔️武器 / 🛡️防具 / 🧪道具 / 💤旅馆) (🔮黑魔法-黑晶 / ✝️白魔法-圣光)</div>
        <div>[进店大门] (自动切换场景)</div>
      </div>
      <pre class="p-2.5 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-emerald-100 overflow-x-auto whitespace-pre" data-vol21-shop-facade-diagram>                    ┌───────────────────────────────────────────┐
                    │      [建筑门楣]  大 平 清 理  ・  防 盗     │
                    ├───────────────────────────────────────────┤
                    │           【 店铺功能核心图标 】           │
                    │      (⚔️武器 / 🛡️防具 / 🧪道具 / 💤旅馆)  │
                    │      (🔮黑魔法-黑晶 / ✝️白魔法-圣光)       │
                    ├───────────────────────────────────────────┤
                    │                 [进店大门]                │
                    │               (自动切换场景)               │
                    └───────────────────────────────────────────┘</pre>
      <div class="text-[10px] text-gray-500">按 VOL.21 §2 原文照录店铺建筑立面示意图；上方三行是同一示意图的摘要。</div>
      <div class="text-gray-300">§2.1 统一外墙与招牌印字：所有店铺建筑门头上统一印有 “大平清理” 与 “防盗” 显眼字样（代表官方认证商业公会与防盗安全保障）。</div>
      <div class="text-gray-300">§2.1 功能类别与图标映射：</div>
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse text-[11px]">
          <thead>
            <tr class="text-emerald-200 border-b border-slate-700">
              <th class="py-1 pr-2">店铺类型</th>
              <th class="py-1 pr-2">核心服务</th>
              <th class="py-1 pr-2">门楣/悬挂专属图标</th>
              <th class="py-1 pr-2">建筑立面说明</th>
            </tr>
          </thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">道具店 (Item Shop)</td>
              <td class="py-1 pr-2">恢复剂、解毒草、凤凰尾羽、帐篷等</td>
              <td class="py-1 pr-2">🧪 药水瓶 / 道具包图标</td>
              <td class="py-1 pr-2">绿色导力灯，印“大平清理 防盗”</td>
            </tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">武器店 (Weapon Shop)</td>
              <td class="py-1 pr-2">剑、斧、杖、弓等各职业攻伐兵刃</td>
              <td class="py-1 pr-2">⚔️ 交叉利刃 / 战剑图标</td>
              <td class="py-1 pr-2">铁砧与刀锋立柱，印“大平清理 防盗”</td>
            </tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">防具店 (Armor/Defense)</td>
              <td class="py-1 pr-2">盾牌、轻甲、重铠、锁子甲、法袍</td>
              <td class="py-1 pr-2">🛡️ 圆盾 / 胸铠图标</td>
              <td class="py-1 pr-2">厚重青铜装甲立面，印“大平清理 防盗”</td>
            </tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">黑魔法店 (Black Magic)</td>
              <td class="py-1 pr-2">烈火、冰冻、雷电、剧毒等攻击咒法</td>
              <td class="py-1 pr-2">🔮 暗紫魔球 / 烈焰魔符</td>
              <td class="py-1 pr-2">乌木拱门，标注“黑魔法”，印“大平清理 防盗”</td>
            </tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">白魔法店 (White Magic)</td>
              <td class="py-1 pr-2">治疗术、纯化、护盾、复活等圣光法</td>
              <td class="py-1 pr-2">✝️ 圣光十字 / 治愈之羽</td>
              <td class="py-1 pr-2">白玉立柱，标注“白魔法”，印“大平清理 防盗”</td>
            </tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300">
              <td class="py-1 pr-2">旅馆/睡眠店 (Inn / Sleep)</td>
              <td class="py-1 pr-2">全员 HP / MP 完整恢复与存档</td>
              <td class="py-1 pr-2">💤 睡眠之月 / Zzz 气泡图标</td>
              <td class="py-1 pr-2">暖色灯火与卧榻招牌，标明“休息睡眠”</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §2 / §2.1 原文展示；§2.2 落地记录与下方 §6.1 三十处门牌总表仍以各自原文为准，本卡不新增商品或价格。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol21-sky-prototypes-original>
      <div class="font-bold text-sky-300 text-sm">☁️ VOL.21 §4.1 港口与入口方案及独立组件原型、§4.2 其余静态场景授权与中央广场（2026-10-23）（原文照录）</div>
      <div class="space-y-1.5">
      <div class="font-bold text-amber-200 text-[11px] pt-1">4.1 港口与入口方案及独立组件原型（2026-10-23）</div>
      <div class="text-gray-300 leading-relaxed">真人已选择先设计天空港口，详见 天空之城港口与入口方案。已给局部1280×960布局、接驳/步行分区与准入建议；随后经真人确认完成独立组件原型，私检查2/2、5012断言通过；尚未注册地图或接入口，不计入正式场景数。原暴风前置尚无消费者，不以有飞空艇替代全部前置，不挪用秘法都/古魔道/机械要塞身份或旧门。</div>
      <div class="font-bold text-amber-200 text-[11px] pt-1">4.2 其余静态场景授权与中央广场（2026-10-23）</div>
      <div class="text-gray-300 leading-relaxed">真人已扩展到原十五景的其余静态组件，先中央广场；详见 静态原型台账与设计。中央广场四向石台、四白金柱与两原尺寸花坛独立验证2/2、7015断言通过；共用现学城布景接口，不改正式目录或旧港口。只有静态组件，真实天空入口、准入、NPC、交易与奖励仍未接。</div>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §4.1 与 §4.2 原文照录。原文已写明原型尚未注册地图或接入口、只有静态组件，照录不表示天空之城入口或场景已接入。文档链接只保留文字。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol21-authority-memo-original>
      <div class="font-bold text-violet-300 text-sm">📌 VOL.21 §5 跨界权威仲裁备忘（原文照录）</div>
      <ul class="list-disc pl-4 space-y-1 text-gray-300">
        <li><strong class="text-gray-100">唯一权威基准</strong>：本项目若涉及跨世界 Boss、怪物设定与名称定义，<strong class="text-gray-100">严格以用户提供的《跨世界Boss与怪物图鉴_650条扩展版.md》为唯一权威基准文档</strong>。</li>
        <li><strong class="text-gray-100">数据契约保护</strong>：严禁随意迁移现有 SQLite 结构，所有新场景与建筑均通过 <code>story_map_catalog.gd</code> 与地图元数据规范平滑注册。</li>
      </ul>
      <div class="text-[10px] text-gray-500">原文照录 VOL.21 §5。本页不据此新增 650 条图鉴卡片。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol21-static-components-log-original>
      <div class="font-bold text-violet-300 text-sm">🏙️ VOL.21 §5 备忘后的 2026-10-23 天空之城静态组件与互连记录（原文照录，点击展开）</div>
      <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800">
        <summary class="cursor-pointer font-bold text-violet-200">展开 2026-10-23 记录原文</summary>
        <div class="mt-2 space-y-1.5">
      <div class="text-gray-300 leading-relaxed">2026-10-23 云上海市静态组件：复用四栋中性闭门立面，55云界及四楼完整墙体，36条公开查询路线已通过；新组件2/2，旧广场限定配置1/1。独立表只追加实际本景，未实施上文规划中的经营牌、商人、货物或入口。完整边界与历史/当前兼容结果见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 云霄民居街静态组件：三栋原蓝瓦住宅与花庭，60真实身体、36条公开查询路线，新2/2、7574断言通过；市场/广场各旧首配置独立通过。只有独立组件与布局，不创建居民、门内室或世界连接，见静态台账及验证原件。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 天空圣殿前厅静态组件：八段原石墙与六白金柱，72身体、44公开查询路线，新2/2、9149断言通过，最近旧民居首配置1/1；原三entry保全。不接祭坛/门户或故事功能，见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 圣殿大祭坛静态组件：复用晶簇完整台座与四白金柱，63身体、32公开查询路线，新2/2、7421断言通过；前厅旧首配置1/1。原晶簇地图/水晶回调保持，不接恢复、授予、机关或真实入口，见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 星辰观测台静态组件：原圆顶楼与星仪、北楼台/连接桥/南观景台，59身体、36公开查询路线，新2/2、8018断言通过；最近旧祭坛首配置1/1。不带学城入口、课程或Lufenia终端操作，见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 齿轮动力坞静态组件：两原锅炉与两封闭货箱、机械台地及四向路，62身体、36公开路线，新2/2、7891断言通过；最近旧观测台首配置1/1。不包含完整停泊船、动态齿轮或操船/修理功能，见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 以太动力核心静态组件：原仪表与两导管场地，61身体、36公开路线，新2/2、7788断言通过，最近旧动力坞首配置1/1。未接终端、能量机制/奖励或大型动态反应炉美术，见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 暴风回廊静态组件：折线石廊、七实墙与两原壁柱，65身体、10公开路线，新2/2、6132断言通过；最近旧以太首配置1/1。无风力/吹退/伤害或暴风准入剧情，详见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 云端浮空花园静态组件：原草地、六1倍花坛与两2倍松树，66身体、44公开路线，新2/2、8764断言通过；最近旧回廊首配置1/1。不包含植物功能/NPC或真实入口，详见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 飞龙栖息圣所空置静态组件：四原灰石柱与空场，62身体、36公开路线，新2/2、7833断言通过；最近旧花园首配置1/1。不包含龙、骑乘、飞行旗或事件，详见静态台账。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 图书馆静态组件已验证：原四书架/木桌、木地板和五真实墙，68身体、两站位20路径。新2/2 PID56230，最近空栖台仅首配置1/1 PID60631；无世界入口/NPC/借书/授课/手稿108/奖励。原十五景现十三静态组件独立验证，余议事厅与御座；详SKY_CITY_STATIC_SCENES_2026-10-23.md和对应verification原件，不称正式开放。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 长老议事厅空置静态组件通过：原普通桌/四白金柱/木地板/五墙，68身体与20公开路径。新2/2 PID14927，最近旧Archive仅首配置1/1 PID23803；没有长老、开会、座椅专图、奖励或入口。原十五景十四静态组件已验，余御座；详静态台账及独立证据。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 御座空置静态厅及十五景组件齐备：原Palace96×64宝座和四柱，无君主/Boss/奖励。单景PID69236新2/2，随后同一次PID73504十五文件30/30、110923断言、27.787s通过，零运行诊断及实际私DB/profile/PID闭。上述§4正式接入仍是规划，未注册入口/互连/暴风前置/保存往返。真人随后只批准先制定十五景互连方案，详后续方案，不泛扩实施许可。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 真人选择先做十五景互连方案，见天空城互连与往返提案：15节点14双向边、固定两端出口/返回点，三单入口室内景均用南口；未接门/正式目录/世界入口、暴风门槛或存档字段。静态来源核查与候选圆算术不计运行互连验收。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 真人批准的十五景私互连原型已验证：PID63039八例8/8、35118断言，后只追加同session十四边A→B→A专项PID3059为1/1、8765断言，分别零diag/actual私DB/profile/PID闭。仅tests私夹具、原身体/自动门/导航不改；未正式注册/世界入口/暴风映射/港内保存。具体源、失败与局限见SKY_CITY_INTERCONNECTION_PLAN_2026-10-23.md末节及对应证据。</div>
      <div class="text-gray-300 leading-relaxed">2026-10-23 真人仅批准后续正式接入方案，详SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md。建议大陆正式槽位不变、天空自动/中断恢复附校验来源段；尚未批准字段/实施。暴风准确ID、路线锚点、地区映射与提交后异常恢复仍待闭合，不把私原型或有艇等价全部准入。本轮只读设计，无引擎/真人档/生产修改。</div>
        </div>
      </details>
      <div class="text-[10px] text-gray-500">按 VOL.21 §5 两条备忘之后、附录 A 之前的 2026-10-23 各段原文照录（各景静态组件验证记录、十五景互连方案与私互连原型、后续正式接入方案）。这是历史组件验证记录，原文多处写明尚未正式接入；文档链接只保留文字。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol21-appendix-a-statement-original>
      <div class="font-bold text-amber-300 text-sm">📎 VOL.21 §6 附录 A 标题与交付口径声明（原文照录）</div>
      <div class="font-bold text-amber-200 text-[11px]">6. 附录 A：30 处「大平清理・防盗」统一标牌台账与天空之城十五景交付矩阵（截至 2026-10-24）</div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">交付口径声明</strong></div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2">本附录严格依据《2026-10-24 当前交付状态》及 §2.2、§4.1~4.2 逐条核验记录整理，如实反映已落地的 <strong class="text-gray-100">30 处大陆/裂口商业标牌</strong>与 <strong class="text-gray-100">天空之城 15 景（含正式入口 <code>7ea243143</code> 及云上海市四店 <code>a36a8cc33</code> + 西南道具楼兼营 100G 住宿）</strong> 的真实工程边界。</div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §6 附录 A 标题与「交付口径声明」原文照录；原文中的 [!IMPORTANT] 提示标记不显示。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol21-signs>
      <div class="font-bold text-amber-300 text-sm">🪧 VOL.21 §6.1 大陆与裂口 30 处统一门牌落地总表（原文）</div>
      <div class="text-gray-400 italic">本附录严格依据《2026-10-24 当前交付状态》及 §2.2、§4.1~4.2 逐条核验记录整理，如实反映已落地的 30 处大陆/裂口商业标牌与 天空之城 15 景（含正式入口 7ea243143 及云上海市四店 a36a8cc33 + 西南道具楼兼营 100G 住宿） 的真实工程边界。</div>
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead><tr class="border-b border-slate-800 text-gray-400"><th class="py-1 pr-2">序号区间</th><th class="py-1 pr-2">所属区域与设施名称</th><th class="py-1 pr-2">原生用途牌字样与图标</th><th class="py-1 pr-2">经营与内室规则（严格保持原价/原货）</th><th class="py-1">验证证据路径</th></tr></thead>
          <tbody>
            <tr v-for="r in vol21SignLedger" :key="r.range" class="border-b border-slate-900/80 align-top">
              <td class="py-1 pr-2 font-mono text-amber-300 whitespace-nowrap">{{ r.range }}</td>
              <td class="py-1 pr-2 text-white">{{ r.place }}</td>
              <td class="py-1 pr-2 text-gray-300">{{ r.sign }}</td>
              <td class="py-1 pr-2 text-gray-300">{{ r.rule }}</td>
              <td class="py-1 font-mono text-[10px] text-gray-400">{{ r.evidence }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §6.1 原文照录，只是台账展示。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-500/30 space-y-2 text-xs" data-vol21-cemetery>
      <div class="font-bold text-slate-200 text-sm">🪦 VOL.21 §3 公墓墓地六层地宫与净化机制（原文）</div>
      <div class="font-bold text-white">3.1 剧情触发条件 (Prerequisite Quest)</div>
      <div class="text-gray-300">• 公墓墓地场景平日处于铁栅封锁与死气弥漫状态，不可通行；</div>
      <div class="text-gray-300">• 必须在主线或区域支线中完成特定剧情任务（如：击退边境亡灵潮 / 寻得守墓人徽记 / 解开教会悼念之誓），方可触发公墓墓地剧情任务并推开铸铁大门进入。</div>
      <div class="font-bold text-white pt-1">3.2 不死系消灭机制：道具与魔法治愈反转 (Undead Reversal Annihilation)</div>
      <div class="text-gray-300">公墓区域主要栖息魔物为僵尸 (Zombie)、野鬼 (Specter / Wild Ghost)、骷髅守卫 (Skeleton Guard) 等不死类（Race: undead）。</div>
      <div class="text-gray-300">1. 恢复道具消灭 (Item Reversal)：战斗中对僵尸或野鬼使用恢复剂 (Potion / Hi-Potion) 时，治疗量 1:1 转为等额真实伤害，无视常规护甲，血量归零直接消灭；道具结算契约已在 BattleCombatSystem._player_resolve_item_action 中与 reverse_healing 保持严格一致。</div>
      <div class="text-gray-300">2. 魔法恢复术消灭 (Magic Cure Reversal)：对不死敌人施放白魔法恢复术 (Cure / Cura / Curaga) 时，圣光治愈转化为剧烈神圣灼烧伤害；高阶恢复术可一次性重创或秒杀整群僵尸野鬼。</div>
      <div class="font-bold text-white pt-1">3.3 可开启墓穴与宝箱解谜系统 (Interactive Graves &amp; Puzzle Chests)</div>
      <div class="text-gray-300">• 墓穴棺椁交互：墓地场景内分布数座带有雕花石盖的古墓，玩家靠近调查可推开墓穴；</div>
      <div class="text-gray-300">• 开启墓穴后露出远古密宝箱，但宝箱被古代铭文符锁锁死；</div>
      <div class="text-gray-300">• 必须进行机关解谜（包括符文密码对齐、重力指针拨动、五行生克校准等），解谜成功后方可打开宝箱；</div>
      <div class="text-gray-300">• 宝箱产出定位：非强制剧情通行钥匙，而是产出极品实用道具与高阶装备（如圣水合剂、高级以太、妖精披风、赫尔墨斯之靴等实用神兵），极大提升队伍续航与战力。</div>
      <div class="font-bold text-white pt-1">3.4 倒悬六层结构与底层 Boss 召唤战 (Inverted 6-Floor Hierarchy)</div>
      <div class="text-gray-300">地宫采用倒悬深度标号（从上至下由浅入深）：地表入口：6F → 5F → 4F → 3F → 2F → 最深底座：1F</div>
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead><tr class="border-b border-slate-800 text-gray-400"><th class="py-1 pr-2">层级</th><th class="py-1 pr-2">地理环境与拓扑</th><th class="py-1 pr-2">机关与探索特征</th><th class="py-1">核心魔物与生态</th></tr></thead>
          <tbody>
            <tr v-for="f in vol21CemeteryFloors" :key="f.floor" class="border-b border-slate-900/80 align-top">
              <td class="py-1 pr-2 text-white whitespace-nowrap">{{ f.floor }}</td>
              <td class="py-1 pr-2 text-gray-300">{{ f.geo }}</td>
              <td class="py-1 pr-2 text-gray-300">{{ f.feature }}</td>
              <td class="py-1 text-gray-300">{{ f.monsters }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div class="text-gray-300">• 1F 关底 Boss 召唤机制 (Boss Summoning Flow)：Boss 拥有专属行动循环 boss_grave_summon；</div>
      <div class="text-gray-300">• 每 3 个自身行动轮次或血量跌破 70%/40% 时，挥舞骨杖召唤 2 具狂暴僵尸兵 或 1 只冥界野鬼护卫 协同作战；</div>
      <div class="text-gray-300">• 召唤出的从者拥有独立行动条，主角队伍必须灵活利用恢复剂与白魔法恢复术快速清理从者，阻断其护卫防御。</div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §3 原文照录，只是展示，不是公墓探索或战斗运行时。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol21-sky-city>
      <div class="font-bold text-sky-300 text-sm">☁️ VOL.21 §4 天空之城场景与空域接入（原文展示）</div>
      <div class="text-gray-300">天空之城（Sky City）作为终盘高阶空域，正式完成 15 个场景的编目与地图注册。</div>
      <div class="text-gray-300">准入验证：依赖飞空艇（或救出并驾驭飞龙）实现世界云层突破；必须通过暴风绝壁气流验证（剧情里程碑完成）。</div>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-1.5">
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_port — 天空港码头</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_market — 云上海市</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_residential — 云霄民居街</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_central_plaza — 中央光之广场</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_temple_foyer — 天空圣殿前厅</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_temple_altar — 圣殿大祭坛</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_observatory — 星辰观测台</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_gear_dock — 齿轮动力坞</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_aether_core — 以太动力核心</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_storm_corridor — 暴风回廊</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_cloud_garden — 云端浮空花园</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_dragon_roost — 飞龙栖息圣所</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_archive — 天界失落大图书馆</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_council_chamber — 长老议事厅</div>
        <div class="p-2 rounded bg-slate-900/90 border border-slate-800 font-mono text-[11px] text-cyan-200">sky_city_zenith_throne — 苍穹之巅御座</div>
      </div>
      <div class="text-gray-400 text-[10px]">§4.1 / §4.2：港口与中央广场等静态组件原型已验；不把本卡写成可进场交易运行时。云市「24 项商品与价格」正文未逐条列出，本卡不编造商品表。居民 28/29 不在此重开。</div>
      <div class="text-[10px] text-gray-500">按 VOL.21 §4 原文展示；15 景交付细节见既有天空之城工坊与 §6.2。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol21-sky-city-original>
      <div class="font-bold text-sky-300 text-sm">☁️ VOL.21 §4 天空之城场景与空域全面接入（原文照录）</div>
      <div class="text-gray-300 leading-relaxed">配合前置规范，天空之城（Sky City）作为终盘高阶空域，正式完成 15 个场景的编目与地图注册：</div>
      <ol class="list-decimal pl-5 space-y-1 text-gray-300">
        <li><strong class="text-gray-100">准入验证</strong>：
          <ul class="list-disc pl-4 space-y-0.5 text-gray-300">
            <li>依赖飞空艇（或救出并驾驭飞龙）实现世界云层突破；</li>
            <li>必须通过暴风绝壁气流验证（剧情里程碑完成）。</li>
          </ul>
        </li>
        <li><strong class="text-gray-100">15 独立场景拓扑网络</strong>：
          <ul class="list-disc pl-4 space-y-0.5 text-gray-300 font-mono text-[11px]">
            <li><code>sky_city_port</code> (天空港码头)</li>
            <li><code>sky_city_market</code> (云上海市 - 配备带标牌的武器/防具/道具/魔法/旅馆建筑)</li>
            <li><code>sky_city_residential</code> (云霄民居街)</li>
            <li><code>sky_city_central_plaza</code> (中央光之广场)</li>
            <li><code>sky_city_temple_foyer</code> (天空圣殿前厅)</li>
            <li><code>sky_city_temple_altar</code> (圣殿大祭坛)</li>
            <li><code>sky_city_observatory</code> (星辰观测台)</li>
            <li><code>sky_city_gear_dock</code> (齿轮动力坞)</li>
            <li><code>sky_city_aether_core</code> (以太动力核心)</li>
            <li><code>sky_city_storm_corridor</code> (暴风回廊)</li>
            <li><code>sky_city_cloud_garden</code> (云端浮空花园)</li>
            <li><code>sky_city_dragon_roost</code> (飞龙栖息圣所)</li>
            <li><code>sky_city_archive</code> (天界失落大图书馆)</li>
            <li><code>sky_city_council_chamber</code> (长老议事厅)</li>
            <li><code>sky_city_zenith_throne</code> (苍穹之巅御座)</li>
          </ul>
        </li>
      </ol>
      <div class="text-[10px] text-gray-500">原文照录 VOL.21 §4，含上方卡片略去的开篇「配合前置规范」与云上海市括注。照录不表示进场、互连或四店交易已在网页运行。</div>
    </div>

    <!-- 大陆·北境通路九图互联拓扑图谱 -->
    <div class="bg-gradient-to-r from-slate-950/90 via-sky-950/40 to-slate-950/90 border border-sky-800/60 p-4 sm:p-5 rounded-2xl shadow-xl space-y-3">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-sky-900/40 pb-2.5">
        <div class="flex items-center gap-2">
          <span class="text-xl">🌐</span>
          <h3 class="text-base sm:text-lg font-bold text-sky-300">大陆 · 北境通路互联拓扑与查询系统 (NorthernRouteQueryModel)</h3>
        </div>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="info" size="small" round>已收录白名单地图</n-tag>
          <n-tag type="success" size="small" round>已收录大陆根入口</n-tag>
          <n-tag type="warning" size="small" round>纯投影只读安全</n-tag>
        </div>
      </div>

      <p class="text-xs text-gray-300 leading-relaxed">
        实机世界地图挂载 <code>NorthernRouteQueryModel</code>（<code>northern_route_query_model.gd</code>），基于白名单有向门户拓扑与队伍等级准入策略，向玩家动态投影北境通路的层间连接与返回来源，杜绝越权传送或跨界虚构。
      </p>

      <!-- 4 大大陆根入口矩阵 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-1">
        <!-- 冰河洞窟 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-sky-800/40 space-y-1.5">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-sky-400">🧊 冰河洞窟路线群</span>
            <n-tag size="tiny" type="info">ROOT</n-tag>
          </div>
          <div class="text-[11px] text-gray-400">
            <strong>覆盖层级：</strong><code>glacial_cave (1~3)</code>
          </div>
          <div class="text-[11px] text-gray-300">
            <strong>大陆入口：</strong>冰河地表入口 (1280, 512)
          </div>
          <div class="text-[10px] text-gray-400">三层极寒溶洞，连接寒冰阶梯与极北深水裂隙。</div>
        </div>

        <!-- 山脊坑道 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-indigo-800/40 space-y-1.5">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-indigo-400">⛰️ 山脊坑道路线群</span>
            <n-tag size="tiny" type="info">ROOT</n-tag>
          </div>
          <div class="text-[11px] text-gray-400">
            <strong>覆盖层级：</strong><code>ridge_tunnel (1~2)</code>
          </div>
          <div class="text-[11px] text-gray-300">
            <strong>大陆双口：</strong>西口主入 / 东口主动调查
          </div>
          <div class="text-[10px] text-gray-400">跨越天然山脊暗道，东口需经 RidgeTunnelSites 交互进入。</div>
        </div>

        <!-- 北脊关 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-cyan-800/40 space-y-1.5">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-400">🛡️ 北脊关前哨隘口</span>
            <n-tag size="tiny" type="info">ROOT</n-tag>
          </div>
          <div class="text-[11px] text-gray-400">
            <strong>覆盖层级：</strong><code>north_pass</code>
          </div>
          <div class="text-[11px] text-gray-300">
            <strong>大陆入口：</strong>北脊关隘口自动门 (32px)
          </div>
          <div class="text-[10px] text-gray-400">极北要塞关卡哨站，严格维护独立触发几何净空。</div>
        </div>

        <!-- 北窟 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-teal-800/40 space-y-1.5">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-teal-400">🏔️ 北窟三层秘境群</span>
            <n-tag size="tiny" type="info">ROOT</n-tag>
          </div>
          <div class="text-[11px] text-gray-400">
            <strong>覆盖层级：</strong><code>north_cave (1~3)</code>
          </div>
          <div class="text-[11px] text-gray-300">
            <strong>大陆入口：</strong>北溟南岸 (1200, 180) / 返 (1200, 268)
          </div>
          <div class="text-[10px] text-gray-400">主线 ch02 节拍解禁，贯通风口、回廊与晶腔核心。</div>
        </div>
      </div>

      <!-- 动态票据与安全准入规则 -->
      <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-[11px] text-gray-400 space-y-1">
        <div class="text-amber-300 font-bold text-xs">🛡️ 动态票据与只读守卫机制 (Snapshot & Ticket Guard)：</div>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[10px] text-gray-400">
          <div><strong class="text-gray-200">等级准入：</strong>前五人平均/最高等级通过 <code>POLICY.evaluate(level_range)</code> 审查方可呈现。</div>
          <div><strong class="text-gray-200">弱引用票据：</strong>绑定当前 Host、Player、存档容器与周目；切图/战斗/对白自动废除票据。</div>
          <div><strong class="text-gray-200">纯投影安全：</strong>仅生成正式门户与大陆返回向导，不写数据库、不提供脱离物理的超游传送。</div>
        </div>
      </div>
    </div>

    <!-- 天空之城港口与云海空中接驳工程大典 (基于 Godot SKY_CITY_PORT_ENTRY_DESIGN_2026-10-23.md) -->
    <div class="bg-gradient-to-r from-slate-950/90 via-cyan-950/40 to-slate-950/90 border border-cyan-800/60 p-4 sm:p-5 rounded-2xl shadow-xl space-y-3">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-cyan-900/40 pb-2.5">
        <div class="flex items-center gap-2">
          <span class="text-xl">🛸</span>
          <h3 class="text-base sm:text-lg font-bold text-cyan-300">天空之城港口与云海空中接驳工程大典 (Sky City Port & Entry Design)</h3>
        </div>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="info" size="small" round>sky_city_port (1280×960)</n-tag>
          <n-tag type="warning" size="small" round>飞空艇独立空中接驳</n-tag>
          <n-tag type="success" size="small" round>物理与美术严格分离</n-tag>
        </div>
      </div>

      <p class="text-xs text-gray-300 leading-relaxed">
        实机空域十五景核心节点 <code>sky_city_port</code>，严格依循 2026-10-23 官方批准布局。搭载独立的空中接驳跳板与步行前场，必须校验 <code>WorldTravelData.has_airship()</code> 或 <code>ch06_warship_core</code> 战舰核心里程碑方可准入，杜绝越级空降。
      </p>

      <!-- 港口核心几何布局与坐标矩阵 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 pt-1">
        <!-- 1. 主浮台地面 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-cyan-800/40 space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-300">🧱 主浮台可走地面</span>
            <n-tag size="tiny" type="info">主区域</n-tag>
          </div>
          <div class="text-[11px] text-gray-400 font-mono">矩形：[160, 256, 960, 576]</div>
          <p class="text-[10px] text-gray-400">主要步行地面，按 32 格整齐对齐；外围为高空云海实体不可通行区。</p>
        </div>

        <!-- 2. 南接驳跳板 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-sky-800/40 space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-sky-300">⚓ 南接驳跳板与返艇</span>
            <n-tag size="tiny" type="warning">接驳口</n-tag>
          </div>
          <div class="text-[11px] text-gray-400 font-mono">跳板：[544, 832, 192, 96]</div>
          <p class="text-[10px] text-gray-400">宽 192px 与飞空艇对接。入港点 (640, 768)，返艇交互点 (640, 848)。</p>
        </div>

        <!-- 3. 中轴净空走廊 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-indigo-800/40 space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-indigo-300">🚶 中轴连续净空走廊</span>
            <n-tag size="tiny" type="success">主干道</n-tag>
          </div>
          <div class="text-[11px] text-gray-400 font-mono">净空：[544, 352, 192, 448]</div>
          <p class="text-[10px] text-gray-400">连接接驳跳板与北入城前场的通行主廊，严禁堆放货箱或 NPC 阻挡动线。</p>
        </div>

        <!-- 4. 北入城口 -->
        <div class="p-3 rounded-xl bg-slate-900/80 border border-amber-800/40 space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300">🏛️ 北入城门与中央广场</span>
            <n-tag size="tiny" type="error">未来拓扑</n-tag>
          </div>
          <div class="text-[11px] text-gray-400 font-mono">入城：(640, 304) · 返：(640, 400)</div>
          <p class="text-[10px] text-gray-400">面向未来中央广场 (sky_city_central_plaza)，未开启前安全封闭。</p>
        </div>
      </div>

      <!-- 工程准则与资格审查 -->
      <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-[11px] text-gray-400 space-y-1">
        <div class="text-cyan-300 font-bold text-xs">🛡️ 空域接驳与安全审查底层规范：</div>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-2 text-[10px] text-gray-400">
          <div><strong class="text-gray-200">载具准入：</strong>必须拥有 <code>has_airship</code> 航行许可，严禁以步行直达或绕过暴风绝壁前置。</div>
          <div><strong class="text-gray-200">几何避让：</strong>北门与南跳板返回站位均设置 80px 安全间距，彻底阻断进门即踩门的回弹死循环。</div>
          <div><strong class="text-gray-200">视差云海：</strong>采用多层 Parallax 云海远景，背景不生成地面碰撞，确保物理与渲染清晰解耦。</div>
        </div>
      </div>
    </div>

    <!-- 全域大地图时空穿梭拓扑、位面生态雷达与大陆动态互联工坊 (Planar Warp Topology Studio v2.2.296) -->
    <div id="planar-warp-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-cyan-950/70 via-slate-900/95 to-indigo-950/70 border border-cyan-500/40 shadow-[0_0_35px_rgba(6,182,212,0.22)] space-y-6">
      <!-- 头部与控制栏 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-cyan-900/40 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl p-2 rounded-xl bg-cyan-500/20 border border-cyan-500/30">🌐</span>
            <div>
              <div class="flex items-center gap-2 flex-wrap">
                <h2 class="text-lg sm:text-xl font-black text-cyan-300">
                  全域大地图时空穿梭拓扑、位面生态雷达与大陆互联工坊
                </h2>
                <n-tag size="tiny" type="info" round strong>v2.2.296 官方实机矩阵</n-tag>
              </div>
              <p class="text-xs text-gray-400 mt-1">
                对齐 Godot 4.6 LTS 大地图与场景拓扑规范：深度整合 {{ planarArchetypes.length }} 大世界位面、四维连续参数、三大时空护盾、{{ planarStages.length }} 阶段穿梭推演与防伪证书导出
              </p>
            </div>
          </div>
        </div>
        <div class="flex items-center gap-2 flex-wrap self-start sm:self-auto">
          <n-button size="small" secondary type="warning" @click="resetPlanarParameters">
            🔄 重置拓扑参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportPlanarCertificate">
            📜 导出位面方案书
          </n-button>
        </div>
      </div>

      <!-- 世界位面选择卡 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div
          v-for="plane in planarArchetypes"
          :key="plane.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedPlaneId === plane.id
            ? 'bg-cyan-950/50 border-cyan-400 shadow-[0_0_18px_rgba(6,182,212,0.25)] ring-1 ring-cyan-400/50'
            : 'bg-slate-900/80 border-slate-800 hover:border-slate-700 hover:bg-slate-850'"
          @click="selectedPlaneId = plane.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ plane.icon }}</span>
            <n-tag :type="selectedPlaneId === plane.id ? 'info' : 'default'" size="tiny" round>
              {{ plane.tag }}
            </n-tag>
          </div>
          <div class="text-sm font-bold text-white mb-1">{{ plane.name }}</div>
          <div class="text-[11px] text-gray-400 leading-relaxed mb-3">{{ plane.desc }}</div>
          <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px]">
            <span class="text-gray-400">地脉特质</span>
            <span class="text-cyan-300 font-semibold">{{ plane.perk }}</span>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与安全防护盾 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 左侧: 4维连续参数调节 (7 cols) -->
        <div class="lg:col-span-7 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-800">
            <div class="flex items-center gap-2">
              <span class="text-cyan-400 font-bold text-sm">🎛️ 时空拓扑与生态雷达调控矩阵</span>
              <span class="text-[11px] text-gray-400 font-mono">4-Axis Planar Tuning</span>
            </div>
            <button
              type="button"
              class="text-[11px] text-cyan-400 hover:text-cyan-300 transition-colors"
              @click="resetPlanarParameters"
            >
              重置参数
            </button>
          </div>

          <!-- 滑块 1: 位面跃迁能量 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⚡</span> 位面跃迁能量 (Warp Energy)
              </span>
              <span class="font-mono text-cyan-400 font-bold">{{ warpEnergy }} MeV</span>
            </div>
            <n-slider
              v-model:value="warpEnergy"
              :min="100"
              :max="999"
              :step="10"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>100 MeV (近距传送)</span>
              <span>550 MeV (跨海峡跃迁)</span>
              <span>999 MeV (超时空超光速)</span>
            </div>
          </div>

          <!-- 滑块 2: 生态魔物变异熵 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>👾</span> 生态魔物变异熵 (Mutation Entropy)
              </span>
              <span class="font-mono text-rose-400 font-bold">{{ mutationEntropy.toFixed(1) }}x</span>
            </div>
            <n-slider
              v-model:value="mutationEntropy"
              :min="0.1"
              :max="5.0"
              :step="0.1"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>0.1x (原生态温顺)</span>
              <span>2.5x (狂暴异化)</span>
              <span>5.0x (深渊极度畸变)</span>
            </div>
          </div>

          <!-- 滑块 3: 商会物价平抑指数 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⚖️</span> 商会物价平抑指数 (Price Stabilization)
              </span>
              <span class="font-mono text-amber-400 font-bold">{{ priceStabilization }}%</span>
            </div>
            <n-slider
              v-model:value="priceStabilization"
              :min="50"
              :max="200"
              :step="5"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>50% (通胀混乱)</span>
              <span>100% (标准物价准则)</span>
              <span>200% (极度平抑黄金价)</span>
            </div>
          </div>

          <!-- 滑块 4: 穿梭几何曲率 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>📐</span> 穿梭几何曲率 (Geometry Curvature)
              </span>
              <span class="font-mono text-purple-400 font-bold">{{ geometryCurvature.toFixed(1) }} G</span>
            </div>
            <n-slider
              v-model:value="geometryCurvature"
              :min="1.0"
              :max="10.0"
              :step="0.2"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-500 font-mono">
              <span>1.0 G (欧几里得平直)</span>
              <span>5.0 G (黑洞引力弹弓)</span>
              <span>10.0 G (超弦曲率跃迁)</span>
            </div>
          </div>
        </div>

        <!-- 右侧: 3大拓扑安全防护 (5 cols) -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-800">
            <span class="text-cyan-400 font-bold text-sm">🛡️ 时空位面安全防护与断路器</span>
            <n-tag type="info" size="tiny" round>主动防护体系</n-tag>
          </div>

          <div class="space-y-3">
            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⚓</span> 时空位面防漂移锚桩
                </div>
                <div class="text-[11px] text-gray-400">场景切换防坐标撕裂失准，跃迁稳态 +20%</div>
              </div>
              <n-switch v-model:value="planarAnchorLock" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛑</span> 生态变异激增抑制场
                </div>
                <div class="text-[11px] text-gray-400">抑制周边怪群狂暴化，保全商路与聚落安全</div>
              </div>
              <n-switch v-model:value="mutationDampingField" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🏰</span> 商会跨界反倾销关税盾
                </div>
                <div class="text-[11px] text-gray-400">自动抹平两界物价剪刀差，保护商品流通</div>
              </div>
              <n-switch v-model:value="tariffShield" size="small" />
            </div>
          </div>

          <!-- 能效雷达卡 -->
          <div class="p-3 rounded-xl bg-gradient-to-br from-slate-950 to-slate-900 border border-slate-800/80 space-y-2">
            <div class="text-xs font-bold text-cyan-300 flex items-center justify-between">
              <span>全域位面跃迁稳定性</span>
              <span class="font-mono text-emerald-400 font-bold">{{ calculatedWarpStability.toFixed(1) }}%</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
              <div
                class="bg-gradient-to-r from-cyan-500 via-indigo-500 to-emerald-400 h-1.5 rounded-full transition-all duration-300"
                :style="{ width: Math.min(calculatedWarpStability, 100) + '%' }"
              ></div>
            </div>
            <div class="text-[10px] text-gray-400 flex justify-between">
              <span>基准安全线: 75.0%</span>
              <span class="text-cyan-300">拓扑状态: {{ calculatedWarpStability > 92 ? '极境超稳' : '高度受控' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 实时解算数值仪表盘 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">位面穿梭稳定性 (Flux)</div>
          <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ calculatedWarpStability.toFixed(1) }}%</div>
          <div class="text-[10px] text-cyan-300/80 mt-0.5">零位面撕裂防护</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-rose-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">生态威胁排斥势 (Barrier)</div>
          <div class="text-2xl font-black text-rose-400 font-mono mt-1">{{ calculatedThreatBarrier.toLocaleString() }} J</div>
          <div class="text-[10px] text-rose-300/80 mt-0.5">压制区域魔物狂暴</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-amber-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">商贸周转能效评级</div>
          <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ calculatedTradeEfficiency }}%</div>
          <div class="text-[10px] text-amber-300/80 mt-0.5">两界跨市流通指数</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">位面探险家认证位阶</div>
          <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ planarExplorerRank }}</div>
          <div class="text-[10px] text-purple-300/80 mt-0.5">全域大地图首席勋阶</div>
        </div>
      </div>

      <!-- 五阶段时空穿梭推演仿真终端 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-cyan-500/30 shadow-2xl space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-cyan-400 font-bold text-sm">⚡ 全域大地图位面拓扑与时空跃迁 {{ planarStages.length }} 阶段推演终端</span>
            <n-tag type="info" size="tiny" round>Live Warp Pipeline</n-tag>
          </div>
          <div class="flex items-center gap-2">
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 shadow-md disabled:opacity-50"
              :disabled="isSimulatingPlanar"
              @click="runPlanarSimulation"
            >
              {{ isSimulatingPlanar ? '正在执行位面穿梭中...' : '▶ 启动全流程位面跃迁推演' }}
            </button>
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-gray-300 border border-slate-700 transition-all cursor-pointer"
              @click="exportPlanarCertificate"
            >
              📜 导出位面方案书
            </button>
          </div>
        </div>

        <!-- 5 阶段步进进度 -->
        <div class="grid grid-cols-1 sm:grid-cols-5 gap-2">
          <div
            v-for="(stg, idx) in planarStages"
            :key="stg.id"
            class="p-2.5 rounded-lg border text-xs transition-all flex flex-col justify-between"
            :class="planarSimulationStep >= idx + 1
              ? 'bg-cyan-950/40 border-cyan-500/60 text-cyan-300'
              : 'bg-slate-900/60 border-slate-800/80 text-gray-500'"
          >
            <div class="font-bold mb-1 flex items-center gap-1">
              <span>{{ planarSimulationStep >= idx + 1 ? '✅' : '⏳' }}</span>
              <span>第 {{ idx + 1 }} 阶: {{ stg.title }}</span>
            </div>
            <div class="text-[10px] leading-tight opacity-80">{{ stg.desc }}</div>
          </div>
        </div>

        <!-- 推演日志视窗 -->
        <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-gray-300 max-h-48 overflow-y-auto space-y-1">
          <div v-for="(log, idx) in planarLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-cyan-400 select-none">›</span>
            <span :class="log.color || 'text-gray-300'">{{ log.text }}</span>
          </div>
          <div v-if="planarLogs.length === 0" class="text-gray-600 italic">
            等待启动推演... 点击上方【启动全流程位面跃迁推演】按键开始推演。
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 3 Tab 源码展台 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-slate-800 shadow-xl space-y-4">
        <div class="flex items-center justify-between pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-cyan-400 font-bold text-sm">💻 Godot 4.6 LTS 位面拓扑与生态雷达实机脚本</span>
            <n-tag type="info" size="tiny" round>RefCounted 核心架构</n-tag>
          </div>
          <div class="flex gap-2">
            <button
              v-for="st in planarScriptTabs"
              :key="st.key"
              type="button"
              class="px-2.5 py-1 rounded-md text-xs font-semibold transition-all cursor-pointer border"
              :class="activePlanarScriptTab === st.key
                ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold'
                : 'bg-slate-900 text-gray-400 border-slate-800 hover:text-white'"
              @click="activePlanarScriptTab = st.key"
            >
              {{ st.name }}
            </button>
          </div>
        </div>

        <div class="relative">
          <pre class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed max-h-96">{{ currentPlanarScriptCode }}</pre>
          <button
            type="button"
            class="absolute top-3 right-3 px-2.5 py-1 rounded bg-slate-800/80 hover:bg-slate-700 text-[11px] text-gray-300 border border-slate-700 cursor-pointer transition-colors"
            @click="copyPlanarScript"
          >
            📋 复制代码
          </button>
        </div>
      </div>
    </div>


    <!-- 🏰 世界场景城镇全景漫游与分支剧情对白派遣工坊 (Settlement Interactive Dialogue & Exploration Studio) -->
    <div class="bg-gradient-to-br from-slate-950/95 via-sky-950/40 to-slate-950/90 border border-sky-500/50 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-5 relative overflow-hidden">
      <!-- 装饰背景 -->
      <div class="absolute -right-20 -bottom-20 w-72 h-72 bg-sky-500/5 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与核心标签 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-sky-900/50 pb-3">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🏛️</span>
            <h3 class="text-lg sm:text-xl font-black text-sky-300">城镇全景漫游与分支剧情对白派遣工坊 (Settlement Dialogue Studio)</h3>
            <n-tag type="info" size="small" round strong>全交互模拟</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            亲历经典城镇的生活切片：前往酒馆试炼钢琴、投宿旅馆夜宿长谈、租借陆行鸟巡礼，并与关键 NPC 展开多分支互动博弈！
          </p>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          <n-tag type="warning" size="small" round>
            🎹 钢琴造诣: {{ pianoMasteryScore }}/8 首 ({{ getPianoRankName(pianoMasteryScore) }})
          </n-tag>
          <n-tag type="success" size="small" round>
            ⭐ 城镇声望: {{ townReputation }} 勋点
          </n-tag>
        </div>
      </div>

      <!-- 城镇核心设施交互区 -->
      <div class="grid grid-cols-2 sm:grid-cols-5 gap-2.5">
        <button
          v-for="fac in townFacilities"
          :key="fac.id"
          type="button"
          class="p-3 rounded-xl border text-left cursor-pointer transition-all flex flex-col justify-between space-y-1 relative group"
          :class="activeFacility === fac.id
            ? 'bg-sky-900/40 border-sky-400 shadow-md shadow-sky-500/20 text-white'
            : 'bg-slate-900/80 border-slate-800 text-gray-300 hover:border-slate-700 hover:bg-slate-850'"
          @click="selectFacility(fac.id)"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl group-hover:scale-110 transition-transform">{{ fac.icon }}</span>
            <span class="text-[10px] px-1.5 py-0.5 rounded font-mono" :class="fac.badgeColor">{{ fac.badge }}</span>
          </div>
          <div class="text-xs font-bold pt-1">{{ fac.name }}</div>
          <div class="text-[10px] text-gray-400 line-clamp-1">{{ fac.desc }}</div>
        </button>
      </div>

      <!-- 设施深度互动面板与 NPC 分支对白视窗 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 左侧：设施交互与动作沙盘 -->
        <div class="lg:col-span-7 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <!-- 旅馆投宿 -->
          <template v-if="activeFacility === 'inn'">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>🛏️</span> 沉睡的旅馆与夜宿长谈 (Rest & Dreamscape)
              </span>
              <span class="text-[11px] text-gray-400">投宿费用: 10 Gil / 全队</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">
              炉火轻摇，温暖的羽绒床榻驱散全员旅途劳顿。夜幕降临时，光之战士们围坐壁炉旁，倾听各自故乡的过往羁绊。
            </p>
            <div class="flex flex-wrap items-center gap-3 pt-1">
              <n-button type="warning" size="medium" secondary @click="restAtInn">
                <template #icon><span>💤</span></template>
                支付 10 Gil 投宿并回复全员 HP/MP
              </n-button>
              <n-button type="info" size="medium" secondary @click="triggerDreamConversation">
                <template #icon><span>🌙</span></template>
                触发深夜营火回忆对白
              </n-button>
            </div>
          </template>

          <!-- 喧嚣酒馆与钢琴试炼 -->
          <template v-else-if="activeFacility === 'tavern'">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>🍺</span> 喧嚣酒馆与古典钢琴试炼 (Piano Virtuoso Trial)
              </span>
              <span class="text-[11px] text-amber-400 font-mono">第 {{ Math.min(8, pianoMasteryScore + 1) }} 乐章</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">
              酒馆角落静静陈设着一台黑檀木立式钢琴。在各大陆城镇弹奏完所有 8 架钢琴，即可在幻影之村领悟最高阶吟游诗人乐章【英雄之歌 (Hero Song)】！
            </p>
            <div class="p-3 rounded-lg bg-slate-900 border border-slate-800 space-y-2">
              <div class="flex justify-between text-xs">
                <span class="text-gray-400">当前演奏曲目：</span>
                <span class="font-bold text-cyan-300">{{ getCurrentPianoTrack(pianoMasteryScore) }}</span>
              </div>
              <div class="w-full bg-slate-800 h-2 rounded-full overflow-hidden">
                <div
                  class="bg-gradient-to-r from-cyan-500 to-purple-500 h-full transition-all duration-300"
                  :style="{ width: `${(pianoMasteryScore / 8) * 100}%` }"
                ></div>
              </div>
            </div>
            <div class="flex flex-wrap items-center gap-3 pt-1">
              <n-button type="primary" size="medium" secondary :disabled="pianoMasteryScore >= 8" @click="playPianoStep">
                <template #icon><span>🎹</span></template>
                {{ pianoMasteryScore >= 8 ? '已成就全域钢琴宗师！' : '抚琴弹奏当前曲目 (+1 造诣)' }}
              </n-button>
              <n-button size="medium" secondary @click="buyTavernAle">
                <template #icon><span>🍻</span></template>
                向酒保买杯麦酒打听八卦 (5 Gil)
              </n-button>
            </div>
          </template>

          <!-- 皇家军械与商铺 -->
          <template v-else-if="activeFacility === 'armory'">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-emerald-300 flex items-center gap-1.5">
                <span>⚔️</span> 精铸军械库与商队物产 (Armory & Trading Post)
              </span>
              <span class="text-[11px] text-emerald-400">官方正品行货</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">
              货架上摆满当前世界阶段顶尖的附魔兵刃、厚重轻骑铠甲与以太水晶试剂，工匠正挥锤淬火打造神兵。
            </p>
            <div class="grid grid-cols-2 sm:grid-cols-3 gap-2 pt-1">
              <div
                v-for="item in featuredShopItems"
                :key="item.name"
                class="p-2.5 rounded-lg bg-slate-900 border border-slate-800 hover:border-emerald-500/50 cursor-pointer transition-all space-y-1"
                @click="inspectShopItem(item)"
              >
                <div class="flex justify-between items-center text-xs">
                  <span class="font-bold text-gray-200">{{ item.name }}</span>
                  <span class="text-amber-400 font-mono text-[11px]">{{ item.price }}G</span>
                </div>
                <div class="text-[10px] text-gray-400 line-clamp-1">{{ item.desc }}</div>
              </div>
            </div>
          </template>

          <!-- 陆行鸟驿站 -->
          <template v-else-if="activeFacility === 'chocobo'">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-yellow-300 flex items-center gap-1.5">
                <span>🐣</span> 森林陆行鸟厩舍 (Chocobo Outpost)
              </span>
              <span class="text-[11px] text-yellow-400">大地图高速巡礼</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">
              这里饲养着性格温顺的普通黄陆行鸟与能越过崇山峻岭的飞翔黑陆行鸟。骑乘期间完全免疫大地图任何魔物随机遭遇！
            </p>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
              <div class="p-3 rounded-lg bg-yellow-950/20 border border-yellow-800/40 space-y-2">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-yellow-300">🟡 敏捷黄陆行鸟</span>
                  <n-tag size="tiny" type="warning">平原疾驰</n-tag>
                </div>
                <p class="text-[11px] text-gray-400">移动速度 +100%，零遭遇战，返程下鸟后自动跑回森林。</p>
                <n-button size="small" type="warning" secondary @click="mountChocobo('yellow')">骑乘启程 (免费)</n-button>
              </div>
              <div class="p-3 rounded-lg bg-purple-950/20 border border-purple-800/40 space-y-2">
                <div class="flex items-center justify-between">
                  <span class="text-xs font-bold text-purple-300">🟣 极光黑陆行鸟</span>
                  <n-tag size="tiny" type="info">低空滑翔</n-tag>
                </div>
                <p class="text-[11px] text-gray-400">能越过险峻山岳与河流密林，仅能在隐秘陆行鸟森林降落。</p>
                <n-button size="small" type="info" secondary @click="mountChocobo('black')">骑乘滑翔 (免费)</n-button>
              </div>
            </div>
          </template>

          <!-- 领主议政厅 -->
          <template v-else>
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-rose-300 flex items-center gap-1.5">
                <span>👑</span> 王座大殿与领主议政厅 (Lord Council Hall)
              </span>
              <span class="text-[11px] text-rose-400">国家决策中枢</span>
            </div>
            <p class="text-xs text-gray-300 leading-relaxed">
              王城重臣与宫廷学者在此商议水晶异常与边境防务。出示徽记可接取王国密令或换取通行批文。
            </p>
            <div class="flex flex-wrap items-center gap-3 pt-1">
              <n-button type="error" size="medium" secondary @click="reportToKing">
                <template #icon><span>📜</span></template>
                向城主呈递各地水晶碎裂调查报告
              </n-button>
              <n-button type="info" size="medium" secondary @click="requestCastlePass">
                <template #icon><span>🗝️</span></template>
                申请皇家藏宝阁金钥匙批文
              </n-button>
            </div>
          </template>
        </div>

        <!-- 右侧：多分支 NPC 沉浸对白与决策视窗 -->
        <div class="lg:col-span-5 p-4 rounded-xl bg-slate-950/90 border border-sky-900/40 flex flex-col justify-between space-y-4 shadow-xl">
          <!-- NPC 头像与身份名片 -->
          <div class="flex items-center gap-3 border-b border-slate-800 pb-3">
            <div class="w-12 h-12 rounded-xl bg-sky-900/40 border border-sky-400/50 flex items-center justify-center text-2xl shrink-0 shadow-inner">
              {{ activeNpc.avatar }}
            </div>
            <div class="flex-1 min-w-0">
              <div class="flex items-center justify-between">
                <h4 class="text-sm font-bold text-white truncate">{{ activeNpc.name }}</h4>
                <n-tag size="tiny" type="info" round>{{ activeNpc.role }}</n-tag>
              </div>
              <p class="text-[11px] text-cyan-300 truncate mt-0.5">{{ activeNpc.title }}</p>
            </div>
          </div>

          <!-- 对白气泡与文字流 -->
          <div class="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800 text-xs text-gray-200 leading-relaxed relative min-h-[90px] flex items-center">
            <span class="absolute -top-2 left-6 w-3 h-3 bg-slate-900 border-l border-t border-slate-800 rotate-45"></span>
            <div class="italic">
              “{{ activeNpcDialogueText }}”
            </div>
          </div>

          <!-- 分支回应选项选择舵 -->
          <div class="space-y-2">
            <div class="text-[11px] font-bold text-gray-400 flex items-center gap-1">
              <span>💬</span> 请选择光之战士的应答态度：
            </div>
            <div class="space-y-1.5">
              <button
                v-for="(choice, cIdx) in activeNpcChoices"
                :key="cIdx"
                type="button"
                class="w-full p-2.5 rounded-lg border text-left cursor-pointer transition-all flex items-center justify-between text-xs"
                :class="selectedChoiceIdx === cIdx
                  ? 'bg-sky-900/50 border-sky-400 text-sky-200 font-bold'
                  : 'bg-slate-900/70 border-slate-800 text-gray-300 hover:bg-slate-800 hover:border-slate-700'"
                @click="confirmChoice(cIdx)"
              >
                <span class="flex items-center gap-2">
                  <span class="text-cyan-400 font-mono">{{ ['A', 'B', 'C'][cIdx] }}.</span>
                  <span>{{ choice.text }}</span>
                </span>
                <span class="text-[10px] text-amber-400 font-mono">{{ choice.rewardHint }}</span>
              </button>
            </div>
          </div>

          <!-- 换一位 NPC 交流 -->
          <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs">
            <span class="text-gray-500">城镇共驻留 {{ currentTownNpcPool.length }} 位关键居民</span>
            <button
              type="button"
              class="text-cyan-400 hover:text-cyan-300 font-bold cursor-pointer"
              @click="nextNpcInTown"
            >
              寻找下一位居民 &rarr;
            </button>
          </div>
        </div>
      </div>

      <!-- 实机城镇事件即时回响 -->
      <div class="p-3.5 rounded-xl bg-slate-950/90 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-3 text-xs">
        <div class="flex items-center gap-2 text-gray-300">
          <span class="text-amber-400 text-base">🔔</span>
          <span class="font-bold text-amber-300">城镇纪实回响：</span>
          <span class="text-gray-200">{{ latestTownEvent }}</span>
        </div>
        <div class="text-[11px] text-gray-500 font-mono">
          底层契约: settlement_dialogue_dispatcher.gd
        </div>
      </div>
    </div>

    <!-- 顶层快捷操作条：场景切换与多维检索 -->
    <div class="bg-[#121626]/90 border border-slate-700/60 p-4 rounded-2xl shadow-xl space-y-4">
      <!-- 场景快捷选择胶囊 -->
      <div class="space-y-1.5">
        <div class="flex items-center justify-between text-xs text-gray-400">
          <span class="font-semibold text-gray-300">1. 快速选择目标场景 / 城镇：</span>
          <span class="text-cyan-400 font-mono text-[11px]">共收录 {{ WORLD_SCENES.length }} 处已收录场景</span>
        </div>
        <div class="flex flex-wrap gap-2">
          <div
            v-for="s in WORLD_SCENES"
            :key="s.id"
            class="inline-flex items-stretch rounded-xl border text-xs overflow-hidden transition-all"
            :class="activeSceneId === s.id ? 'border-cyan-400 bg-cyan-500/20 text-cyan-300 font-bold shadow-[0_0_12px_rgba(6,182,212,0.35)]' : 'border-slate-800 bg-slate-900/60 text-gray-300 hover:border-slate-700'"
          >
            <button
              type="button"
              :aria-label="`选择场景：${s.name}`"
              :aria-pressed="activeSceneId === s.id"
              class="px-3 py-1.5 cursor-pointer flex items-center gap-1.5 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-300"
              @click="activeSceneId = s.id"
            >
              <span>{{ s.isSafeZone ? '🏘️' : '🏰' }}</span>
              <span>{{ s.name }}</span>
              <n-tag size="tiny" :type="s.tier === 'T4' ? 'error' : s.tier === 'T3' ? 'warning' : 'info'" round>
                {{ s.tier }}
              </n-tag>
            </button>
            <router-link
              :to="'/vble/scenes/' + s.id"
              class="px-2 py-1.5 border-l border-slate-700/80 text-cyan-300/90 hover:bg-cyan-500/10 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-300"
              :aria-label="`打开场景档案：${s.name}`"
            >
              档案
            </router-link>
          </div>
        </div>
      </div>

      <!-- 搜索与世界阶段过滤 -->
      <div class="grid grid-cols-1 sm:grid-cols-12 gap-3 pt-2 border-t border-slate-800/80">
        <div class="sm:col-span-8">
          <n-input
            v-model:value="searchKeyword"
            placeholder="搜索场景名称、NPC名字、所售道具/装备（如: 恢复药、大马士革、圣灵药）或出没怪物..."
            size="small"
            clearable
          >
            <template #prefix>🔍</template>
          </n-input>
        </div>
        <div class="sm:col-span-4 flex items-center justify-end gap-2">
          <n-select
            v-model:value="filterTier"
            :options="tierFilterOptions"
            size="small"
            style="width: 160px;"
          />
        </div>
      </div>
    </div>

    <!-- ================= 当前激活场景的深度透视面板 ================= -->
    <div v-if="currentScene" class="space-y-6">
      
      <!-- 场景 Hero 横幅档案卡 -->
      <div class="p-4 sm:p-6 rounded-2xl bg-gradient-to-r from-cyan-950/40 via-slate-900 to-indigo-950/40 border border-cyan-500/40 shadow-2xl relative overflow-hidden">
        <div class="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div class="space-y-2 max-w-3xl">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-2xl">{{ currentScene.isSafeZone ? '🏘️' : '🏰' }}</span>
              <h2 class="text-xl sm:text-2xl font-black text-cyan-300 tracking-wide">{{ currentScene.name }}</h2>
              <n-tag size="small" type="success" v-if="currentScene.isSafeZone">安全城镇区 · 无遇敌</n-tag>
              <n-tag size="small" type="warning" v-else>危险探索地貌</n-tag>
              <n-tag size="small" type="info">{{ currentScene.typeName }}</n-tag>
            </div>

            <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
              {{ currentScene.description }}
            </p>

            <!-- 气候与特性标签 -->
            <div class="flex flex-wrap items-center gap-3 pt-1 text-[11px] text-gray-400">
              <span class="flex items-center gap-1 text-amber-300">
                <span>📍 所属地理：</span>
                <strong class="text-gray-200">{{ currentScene.region }}</strong>
              </span>
              <span class="flex items-center gap-1 text-cyan-300">
                <span>⛅ 气候环境：</span>
                <strong class="text-gray-200">{{ currentScene.climate }}</strong>
              </span>
              <span class="flex items-center gap-1 text-emerald-300">
                <span>⭐ 建议探索等级：</span>
                <strong class="font-mono text-amber-400">Lv. {{ currentScene.recommendedLevel }}</strong>
              </span>
            </div>

            <!-- 特色特性 Pills -->
            <div class="flex flex-wrap gap-1.5 pt-2">
              <span
                v-for="(f, fIdx) in currentScene.features"
                :key="fIdx"
                class="text-[10px] bg-slate-800/80 text-cyan-200 border border-cyan-700/40 px-2 py-0.5 rounded-md"
              >
                ✨ {{ f }}
              </span>
            </div>

            <!-- 百科区域地形与双界调色板拓扑 (对应实机 encyclopedia_region_view.gd) -->
            <div class="mt-3 p-2.5 rounded-lg bg-slate-900/90 border border-slate-700/60 text-xs flex flex-wrap items-center justify-between gap-2">
              <div class="flex items-center gap-2">
                <span class="text-amber-400 font-bold">🌐 大地图区域百科拓扑：</span>
                <span class="text-gray-300">海岸多边形 · 连绵山脉 · 茂密森林 · 古道主干</span>
              </div>
              <div class="flex items-center gap-1.5">
                <n-tag size="tiny" type="info" round>光界原色</n-tag>
                <n-tag size="tiny" type="warning" round>暗界逆转色</n-tag>
                <n-tag size="tiny" type="success" round>场景入口标定</n-tag>
              </div>
            </div>
          </div>

          <!-- 快捷统计与跳转属性器 -->
          <div class="bg-slate-900/90 border border-slate-700/60 p-3 rounded-xl text-center space-y-2 shrink-0 md:min-w-[190px]">
            <div class="text-[10px] text-gray-400">生态要素统计</div>
            <div class="grid grid-cols-3 gap-2 border-y border-slate-800 py-2 font-mono">
              <div>
                <div class="text-[10px] text-gray-400">常驻NPC</div>
                <div class="text-sm font-bold text-cyan-400">{{ currentScene.npcs.length }}</div>
              </div>
              <div>
                <div class="text-[10px] text-gray-400">商铺数</div>
                <div class="text-sm font-bold text-amber-400">{{ currentScene.shops.length }}</div>
              </div>
              <div>
                <div class="text-[10px] text-gray-400">栖息怪</div>
                <div class="text-sm font-bold text-rose-400">{{ currentScene.monsters.length }}</div>
              </div>
            </div>
            <router-link :to="'/vble/scenes/' + currentScene.id" class="block">
              <n-button size="tiny" type="info" secondary block>
                独立场景档案 →
              </n-button>
            </router-link>
            <n-button size="tiny" type="warning" secondary block @click="jumpToModifier(currentScene)">
              🛠️ 将属性器同步至该场景
            </n-button>
          </div>
        </div>
      </div>

      <!-- 场景三柱核心分页器：NPC 居民名录 VS 城镇商铺与货物 VS 出没生态怪物 VS 官方风土志 -->
      <n-tabs v-model:value="activeContentTab" type="segment" class="bg-[#121626]/80 p-1 rounded-xl">
        <n-tab-pane name="npcs">
          <template #tab>
            <button type="button" class="scene-content-tab" :aria-pressed="activeContentTab === 'npcs'">
              {{ `👥 常驻 NPC 居民名录 (${currentScene.npcs.length} 位)` }}
            </button>
          </template>
        </n-tab-pane>
        <n-tab-pane name="shops">
          <template #tab>
            <button type="button" class="scene-content-tab" :aria-pressed="activeContentTab === 'shops'">
              {{ `🏪 城镇商铺与贩售道具 (${totalShopItemsCount} 种商品)` }}
            </button>
          </template>
        </n-tab-pane>
        <n-tab-pane name="monsters">
          <template #tab>
            <button type="button" class="scene-content-tab" :aria-pressed="activeContentTab === 'monsters'">
              {{ `👾 周边生态出没魔物 (${currentScene.monsters.length} 种)` }}
            </button>
          </template>
        </n-tab-pane>
        <n-tab-pane name="geography">
          <template #tab>
            <button type="button" class="scene-content-tab" :aria-pressed="activeContentTab === 'geography'">
              {{ `📖 官方全域风土志 (${OFFICIAL_GEOGRAPHY_NOTES.length} 大核心疆域)` }}
            </button>
          </template>
        </n-tab-pane>
      </n-tabs>

      <!-- ================= 栏目一：常驻 NPC 居民名录 ================= -->
      <div v-if="activeContentTab === 'npcs'" class="space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="text-base font-bold text-cyan-300 flex items-center gap-2">
            <span>👥</span>
            <span>{{ currentScene.name }} · 常驻 NPC 居民与关键人物</span>
          </h3>
          <span class="text-xs text-gray-400">点击 NPC 卡片可聆听详细背景与剧情指引</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div
            v-for="npc in currentScene.npcs"
            :key="npc.id"
            class="bg-[#121626]/90 border border-slate-800 hover:border-cyan-500/60 rounded-xl p-4 shadow-lg space-y-3 transition-all hover:-translate-y-0.5"
          >
            <!-- 头部：姓名 + 身份头衔 + 角色徽章 -->
            <div class="flex items-start justify-between gap-2">
              <div>
                <div class="font-bold text-gray-100 text-sm sm:text-base flex items-center gap-1.5">
                  <span>{{ getRoleIcon(npc.role) }}</span>
                  <span>{{ npc.name }}</span>
                </div>
                <div class="text-[11px] text-gray-400">{{ npc.title }}</div>
              </div>
              <n-tag size="tiny" :type="getRoleTagType(npc.role)">
                {{ npc.roleText }}
              </n-tag>
            </div>

            <!-- 所处具体位置 -->
            <div class="text-[11px] text-cyan-300 flex items-center gap-1 bg-cyan-950/30 px-2 py-1 rounded border border-cyan-800/30">
              <span>📍 常驻地点：</span>
              <span class="text-gray-200">{{ npc.locationDetail || '城镇街道中心' }}</span>
            </div>

            <!-- 经典台词气泡 -->
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800/80 text-xs text-gray-300 italic relative">
              <span class="text-cyan-500 font-bold text-sm">“</span>
              {{ npc.dialogue }}
              <span class="text-cyan-500 font-bold text-sm">”</span>
            </div>
          </div>
        </div>
      </div>

      <!-- ================= 栏目二：城镇商铺与贩售道具 ================= -->
      <div v-if="activeContentTab === 'shops'" class="space-y-6">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <h3 class="text-base font-bold text-amber-300 flex items-center gap-2">
            <span>🏪</span>
            <span>{{ currentScene.name }} · 城镇商铺与全品类货物清单</span>
          </h3>
          <span class="text-xs text-gray-400">支持道具、近战兵刃、防御重铠与魔法卷轴</span>
        </div>

        <div class="space-y-6">
          <div
            v-for="shop in currentScene.shops"
            :key="shop.id"
            class="bg-[#121626]/90 border border-slate-700/60 rounded-2xl p-4 sm:p-5 shadow-xl space-y-4"
          >
            <!-- 商铺头部信息 -->
            <div class="flex flex-col sm:flex-row sm:items-center justify-between border-b border-slate-800 pb-3 gap-2">
              <div class="space-y-1">
                <div class="flex items-center gap-2">
                  <span class="text-lg">{{ getShopIcon(shop.shopType) }}</span>
                  <h4 class="text-sm sm:text-base font-bold text-gray-100">{{ shop.name }}</h4>
                  <n-tag size="tiny" type="warning">{{ shop.shopTypeName }}</n-tag>
                </div>
                <p class="text-xs text-gray-400">{{ shop.description }}</p>
              </div>
              <div class="text-right text-xs text-cyan-300 shrink-0">
                <span>掌柜/店主：<strong>{{ shop.keeperName }}</strong></span>
              </div>
            </div>

            <!-- 商铺贩售商品表格 -->
            <div class="overflow-x-auto">
              <table class="w-full text-left text-xs text-gray-300 border-collapse">
                <thead>
                  <tr class="bg-slate-900/90 border-b border-slate-800 text-gray-400 text-[11px]">
                    <th class="p-2.5">商品名称</th>
                    <th class="p-2.5">种类分类</th>
                    <th class="p-2.5">售价 (金币 G)</th>
                    <th class="p-2.5">效能与装备特性</th>
                    <th class="p-2.5 text-right">试穿对比</th>
                  </tr>
                </thead>
                <tbody>
                  <tr
                    v-for="item in shop.items"
                    :key="item.id"
                    class="border-b border-slate-800/60 hover:bg-slate-800/30 transition-colors"
                  >
                    <td class="p-2.5 font-semibold text-gray-100">
                      <div class="flex items-center gap-1.5">
                        <span>{{ getItemIcon(item.type) }}</span>
                        <span>{{ item.name }}</span>
                      </div>
                    </td>
                    <td class="p-2.5">
                      <n-tag size="tiny" :type="item.type === 'weapon' ? 'error' : item.type === 'magic' ? 'info' : 'default'">
                        {{ item.typeText }}
                      </n-tag>
                    </td>
                    <td class="p-2.5 font-mono font-bold text-amber-400">
                      {{ item.price }} G
                    </td>
                    <td class="p-2.5 text-gray-300">
                      {{ item.effect }}
                    </td>
                    <td class="p-2.5 text-right">
                      <n-button
                        v-if="item.type === 'weapon' || item.type === 'armor'"
                        size="tiny"
                        type="warning"
                        secondary
                        @click="openCompareModal(item)"
                      >
                        ⚖️ 装备对比
                      </n-button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>

      <!-- ================= 栏目三：周边生态出没魔物 ================= -->
      <div v-if="activeContentTab === 'monsters'" class="space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="text-base font-bold text-rose-400 flex items-center gap-2">
            <span>👾</span>
            <span>{{ currentScene.name }} · 出没生态魔物与首领名单</span>
          </h3>
          <n-button size="tiny" type="warning" secondary @click="$router.push('/vble/monsters')">
            📖 前往 {{ archivedMonsterCount }} 种全域魔物图鉴 &rarr;
          </n-button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          <div
            v-for="m in currentScene.monsters"
            :key="m.id"
            class="bg-[#121626]/90 border border-slate-800 hover:border-rose-500/60 rounded-xl p-4 shadow-lg space-y-2.5 transition-all"
          >
            <div class="flex items-start justify-between">
              <div>
                <div class="font-bold text-gray-100 text-sm flex items-center gap-2">
                  <span>{{ m.name }}</span>
                  <n-tag size="tiny" :type="m.rank === 'boss' ? 'error' : 'info'">
                    {{ m.rank === 'boss' ? '守关BOSS' : '常规魔物' }}
                  </n-tag>
                </div>
                <div class="text-[10px] text-gray-500 font-mono">ID: {{ m.id }}</div>
              </div>
              <span class="text-xs font-mono font-bold text-amber-400 bg-amber-950/40 px-2 py-0.5 rounded border border-amber-600/30">
                Lv. {{ m.level }}
              </span>
            </div>

            <!-- 血量与弱点 -->
            <div class="grid grid-cols-2 gap-2 bg-slate-900/80 p-2 rounded text-center text-xs">
              <div>
                <span class="text-[10px] text-gray-400 block">基础生命 HP</span>
                <span class="font-mono font-bold text-emerald-400">{{ m.hp }}</span>
              </div>
              <div>
                <span class="text-[10px] text-gray-400 block">克制弱点</span>
                <span class="font-bold text-rose-400 truncate block">{{ m.weakness }}</span>
              </div>
            </div>

            <!-- 掉落物品 -->
            <div class="text-[11px] text-gray-400 flex items-center justify-between pt-1 border-t border-slate-800/80">
              <span>🎁 战利掉落:</span>
              <span class="text-gray-300 font-medium">{{ m.dropItem }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- ================= 栏目四：官方全域风土志 (StoryMapCatalog.GEOGRAPHY_NOTES) ================= -->
      <div v-if="activeContentTab === 'geography'" class="space-y-4">
        <div class="flex items-center justify-between">
          <h3 class="text-base font-bold text-amber-300 flex items-center gap-2">
            <span>📖</span>
            <span>全域核心地区官方风土志 (权威典籍 {{ OFFICIAL_GEOGRAPHY_NOTES.length }} 处全貌)</span>
          </h3>
          <span class="text-xs text-gray-400">权威地理风土记述，详析门禁、驿道与深林血契</span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3.5">
          <div
            v-for="geo in OFFICIAL_GEOGRAPHY_NOTES"
            :key="geo.id"
            class="bg-slate-900/80 border border-slate-700/60 rounded-xl p-4 shadow-md hover:border-amber-500/50 transition-all flex flex-col justify-between space-y-3"
          >
            <div>
              <div class="flex items-center justify-between mb-2">
                <div class="flex items-center gap-2">
                  <span class="text-2xl">{{ geo.icon }}</span>
                  <div>
                    <h4 class="font-bold text-gray-100 text-sm">{{ geo.title }}</h4>
                    <span class="text-[10px] text-cyan-400 font-mono">{{ geo.regionName }} · ({{ geo.id }})</span>
                  </div>
                </div>
              </div>
              <p class="text-xs text-gray-300 leading-relaxed bg-slate-950/50 p-2.5 rounded-lg border border-slate-800">
                “{{ geo.note }}”
              </p>

              <!-- 历史大事记 (按 encyclopedia_geography_history 规范) -->
              <div v-if="geo.historyEvents && geo.historyEvents.length > 0" class="mt-2.5 space-y-1.5">
                <div class="text-[10px] text-amber-400 font-bold flex items-center gap-1">
                  <span>📜 历史大事记</span>
                </div>
                <div
                  v-for="(ev, evIdx) in geo.historyEvents"
                  :key="evIdx"
                  class="bg-amber-950/20 border border-amber-600/30 rounded-lg p-2 text-[11px]"
                >
                  <div class="font-bold text-amber-200">• {{ ev.title }}</div>
                  <div v-if="ev.summary" class="text-gray-400 text-[10px] mt-0.5 leading-relaxed">
                    {{ ev.summary }}
                  </div>
                </div>
              </div>
            </div>

            <div class="flex items-center justify-between pt-1">
              <span class="text-[10px] text-gray-500">典籍：StoryMapCatalog</span>
              <n-button
                v-if="geo.relatedSceneId"
                size="tiny"
                type="warning"
                secondary
                @click="activeSceneId = geo.relatedSceneId; activeContentTab = 'npcs'"
              >
                前往对应场景 ➔
              </n-button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ================= 场景总览卡片网格 ================= -->
    <div class="space-y-4 pt-4 border-t border-slate-800/80">
      <div class="flex items-center justify-between">
        <h3 class="text-base font-bold text-gray-100 flex items-center gap-2">
          <span>🌐</span>
          <span>全域世界场景全景总览</span>
        </h3>
        <span class="text-xs text-gray-400">点击任意场景卡片即可切换详情透视，点「独立档案」打开已收录档案页</span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
        <div
          v-for="s in filteredScenes"
          :key="s.id"
          class="bg-[#121626]/90 border rounded-xl p-4 shadow-lg transition-all hover:-translate-y-0.5"
          :class="activeSceneId === s.id ? 'border-cyan-400 bg-cyan-950/20 shadow-[0_0_15px_rgba(6,182,212,0.25)]' : 'border-slate-800 hover:border-slate-700'"
        >
          <button
            type="button"
            :aria-label="`查看场景：${s.name}`"
            :aria-pressed="activeSceneId === s.id"
            class="block w-full text-left cursor-pointer focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-cyan-300"
            @click="activeSceneId = s.id"
          >
            <span class="flex items-start justify-between mb-2">
              <span class="block">
                <span class="font-bold text-gray-100 text-sm sm:text-base flex items-center gap-1.5">
                  <span>{{ s.isSafeZone ? '🏘️' : '🏰' }}</span>
                  <span>{{ s.name }}</span>
                </span>
                <span class="block text-[11px] text-gray-400">{{ s.region }}</span>
              </span>
              <n-tag size="tiny" :type="s.tier === 'T4' ? 'error' : s.tier === 'T3' ? 'warning' : 'info'">
                {{ s.tierName }}
              </n-tag>
            </span>

            <span class="block text-xs text-gray-400 line-clamp-2 mb-3">
              {{ s.description }}
            </span>
          </button>

          <div class="flex items-center justify-between text-[11px] border-t border-slate-800/80 pt-2 text-gray-400">
            <span>👥 {{ s.npcs.length }}位居民 · 🏪 {{ s.shops.length }}家商铺</span>
            <span class="flex items-center gap-2">
              <span class="text-amber-400 font-mono">推荐 Lv.{{ s.recommendedLevel }}</span>
              <router-link
                :to="'/vble/scenes/' + s.id"
                class="text-cyan-300/90 hover:text-cyan-200 hover:bg-cyan-500/10 px-1.5 py-0.5 rounded font-semibold"
                :aria-label="`打开场景档案：${s.name}`"
                @click.stop
              >
                独立档案 →
              </router-link>
            </span>
          </div>
        </div>
      </div>
    </div>

    <!-- 商铺装备快速对比弹窗 (对齐 ShopEquipmentPreview) -->
    <n-modal
      v-model:show="showCompareModal"
      preset="card"
      style="width: 95%; max-width: 620px; background-color: #130d24; border: 2px solid #e5c158; border-radius: 16px;"
      :title="`${comparingItem?.name || ''} · 商铺装备对比`"
    >
      <div v-if="comparingItem" class="space-y-4 text-xs">
        <!-- 成员切换栏 -->
        <div class="flex items-center justify-between bg-slate-900/90 p-3 rounded-xl border border-slate-700/60">
          <div class="flex items-center gap-2.5">
            <span class="text-2xl">{{ selectedMember.avatar }}</span>
            <div>
              <div class="font-bold text-gray-100 text-sm flex items-center gap-2">
                <span>{{ selectedMember.name }}</span>
                <n-tag size="tiny" type="warning">{{ selectedMember.jobName }}</n-tag>
              </div>
              <span class="text-[11px] text-gray-400">等级: Lv.{{ selectedMember.level }}</span>
            </div>
          </div>

          <div class="flex items-center gap-2">
            <n-button size="tiny" quaternary @click="cycleMember(-1)">
              ◀ 上一位
            </n-button>
            <n-button size="tiny" quaternary @click="cycleMember(1)">
              下一位 ▶
            </n-button>
          </div>
        </div>

        <!-- 商品信息与效能 -->
        <div class="bg-slate-950/70 p-3.5 rounded-xl border border-slate-800 space-y-2">
          <div class="flex items-center justify-between">
            <span class="font-bold text-amber-300 text-sm">{{ comparingItem.name }} ({{ comparingItem.typeText }})</span>
            <span class="font-mono text-amber-400 font-bold">售价: {{ comparingItem.price }} G</span>
          </div>
          <p class="text-gray-300 leading-relaxed">{{ comparingItem.effect }}</p>
          <div class="text-[10px] text-gray-500 pt-1.5 border-t border-slate-800">
            {{ comparingItem.type === 'weapon' ? '※ 主手面板预览；命中、回避及被动特性详见说明。' : '※ 防具面板预览；属性抗性与被动特性详见说明。' }}
          </div>
        </div>

        <!-- 职业试穿兼容性提示 -->
        <div
          class="p-2.5 rounded-lg border text-[11px] flex items-center justify-between"
          :class="isMemberEligible(selectedMember, comparingItem) ? 'bg-emerald-950/40 border-emerald-500/40 text-emerald-300' : 'bg-rose-950/40 border-rose-500/40 text-rose-300'"
        >
          <span>职业装备资格校验：</span>
          <span class="font-bold">
            {{ isMemberEligible(selectedMember, comparingItem) ? '✓ 当前职业允许装配该品类' : '✕ 当前职业无法装配该类型装备' }}
          </span>
        </div>

        <!-- 弹窗底部操作 -->
        <div class="flex items-center justify-between pt-2 border-t border-slate-800">
          <n-button size="small" quaternary @click="showCompareModal = false">
            关闭
          </n-button>
          <n-button size="small" type="warning" @click="goToArmoryWithItem(comparingItem)">
            前往多角色模拟器深度搭配 ➔
          </n-button>
        </div>
      </div>
    </n-modal>
    <!-- 已收录场景生态、光影天气系统与世界漫游工坊 (v2.2.323 重磅实装) -->
    <div id="scenes-weather-roaming-studio" class="scenes-weather-roaming-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-emerald-950/20 to-slate-900/95 border border-emerald-500/40 shadow-[0_0_40px_rgba(16,185,129,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-mono text-xs font-bold border border-emerald-500/30">
              ECOLOGICAL WEATHER & DYNAMIC LIGHTING
            </span>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
              v2.2.323 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>🌤️</span> 已收录场景生态、光影天气系统与世界漫游工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            覆盖雷暴极光、荒漠沙暴、霜冻暴雪与幽冥以太雨等 {{ weatherArchetypes.length }} 种气候，支持 24 小时昼夜光影烘焙、气候属性动态共振与 Godot 4.6 LTS 底层漫游摄像机。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetWeatherDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isWeatherSimulating" @click="runWeatherRoamingSimulation">
            <template #icon><span>⚡</span></template>
            启动气候推演
          </n-button>
          <n-button size="small" round secondary type="warning" @click="exportWeatherCert">
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 场景生态气候原型 ({{ weatherArchetypes.length }}) -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div
          v-for="archetype in weatherArchetypes"
          :key="archetype.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedWeatherArchetype === archetype.id ? 'bg-emerald-950/40 border-emerald-500 ring-2 ring-emerald-500/30' : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectWeatherArchetype(archetype.id)"
        >
          <div class="flex items-start justify-between">
            <div class="text-2xl">{{ archetype.icon }}</div>
            <span class="text-[10px] px-2 py-0.5 rounded-full font-mono font-bold" :class="archetype.tagClass">
              {{ archetype.typeTag }}
            </span>
          </div>
          <h3 class="font-bold text-white text-base mt-2">{{ archetype.name }}</h3>
          <p class="text-xs text-emerald-300/80 mt-1">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800 text-[11px] space-y-1 text-gray-400">
            <div class="flex justify-between">
              <span>环境光照色温:</span>
              <span class="text-amber-300 font-mono">{{ archetype.colorTempK }}</span>
            </div>
            <div class="flex justify-between">
              <span>属性共鸣修正:</span>
              <span class="text-cyan-300 font-mono">{{ archetype.elementModifier }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 四维气候光影与漫游调控滑块 -->
      <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-4">
        <div class="text-sm font-bold text-white flex items-center justify-between">
          <span class="flex items-center gap-2"><span>🎛️</span> 昼夜天穹光影与世界漫游参数调控</span>
          <span class="text-xs text-emerald-400 font-mono">Realtime Atmosphere Shading Matrix</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">昼夜循环流逝速度倍率 (x):</span>
              <span class="text-amber-400 font-mono font-bold">{{ dayNightCycleSpeed.toFixed(1) }}x (光影推移)</span>
            </div>
            <n-slider v-model:value="dayNightCycleSpeed" :min="0.2" :max="5.0" :step="0.2" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>0.2x 慢调真实</span>
              <span>1.0x 标准流逝</span>
              <span>5.0x 极速星移</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">动态体积天气粒子密度 (Count):</span>
              <span class="text-cyan-400 font-mono font-bold">{{ weatherParticleDensity }} 粒子 (GPU 烘焙)</span>
            </div>
            <n-slider v-model:value="weatherParticleDensity" :min="200" :max="3000" :step="100" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>200 节能低耗</span>
              <span>1200 拟真细腻</span>
              <span>3000 电影级壮丽</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">环境雾气光线散射吸收系数:</span>
              <span class="text-purple-400 font-mono font-bold">{{ fogScatteringAbsorption.toFixed(2) }} (瑞利散射)</span>
            </div>
            <n-slider v-model:value="fogScatteringAbsorption" :min="0.10" :max="0.90" :step="0.05" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>0.10 通透清亮</span>
              <span>0.45 柔和魔导</span>
              <span>0.90 浓郁深渊</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">世界漫游巡航平滑度 (Lerp Speed):</span>
              <span class="text-emerald-400 font-mono font-bold">{{ roamingSmoothInterpolation.toFixed(1) }} (零抖动追踪)</span>
            </div>
            <n-slider v-model:value="roamingSmoothInterpolation" :min="1.0" :max="10.0" :step="0.5" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>1.0 电影级滞后</span>
              <span>6.0 平滑巡航</span>
              <span>10.0 瞬时跟手</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 三大生态气候特权开关 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">场景气候与战斗属性动态共振</div>
            <div class="text-[10px] text-gray-400 mt-0.5">暴风雪增幅冰系、雷暴强化风系等</div>
          </div>
          <n-switch v-model:value="enableWeatherCombatResonance" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">实时全局光照 (GI) 动态烘焙</div>
            <div class="text-[10px] text-gray-400 mt-0.5">光照随昼夜角度呈现漫反射着色</div>
          </div>
          <n-switch v-model:value="enableRealtimeGlobalIllumination" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">已收录场景无缝热流式预载</div>
            <div class="text-[10px] text-gray-400 mt-0.5">进出建筑与城镇无黑屏加载转场</div>
          </div>
          <n-switch v-model:value="enableSeamlessSceneStreamPreload" size="small" />
        </div>
      </div>

      <!-- 关键实时指标卡片 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">场景环境拟真沉浸度</div>
          <div class="text-xl sm:text-2xl font-black text-emerald-400 font-mono mt-1">
            {{ weatherImmersionFidelityPct }}%
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">大气散射还原率</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">动态气候属性协同加成</div>
          <div class="text-xl sm:text-2xl font-black text-amber-400 font-mono mt-1">
            +{{ weatherElementBonusPct }}%
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">实机战技伤害强化</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">跨场景漫游平滑帧延迟</div>
          <div class="text-xl sm:text-2xl font-black text-cyan-400 font-mono mt-1">
            {{ roamingFrameLatencyMs }} ms
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">无缝流式微秒同步</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">世界生态认证评级</div>
          <div class="text-sm sm:text-base font-black text-purple-400 font-mono mt-1 truncate">
            {{ weatherTierBadge }}
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">全域场景生态规范</div>
        </div>
      </div>

      <!-- 沙盘推演日志与进度 -->
      <div v-if="isWeatherSimulating || weatherLogs.length > 0" class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between text-xs">
          <span class="text-gray-300 font-bold flex items-center gap-2">
            <span>🔄</span> 场景生态光影与世界漫游沙盘进程: {{ weatherSimStep }}
          </span>
          <span class="text-emerald-400 font-mono font-bold">{{ weatherSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="weatherSimProgress"
          :indicator-placement="'inside'"
          processing
          status="success"
        />
        <div class="max-h-36 overflow-y-auto space-y-1 font-mono text-[11px] text-gray-400 pt-2 border-t border-slate-900">
          <div v-for="(log, idx) in weatherLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-emerald-500">›</span>
            <span :class="idx === weatherLogs.length - 1 ? 'text-emerald-300 font-bold' : 'text-gray-400'">{{ log }}</span>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="p-5 rounded-xl bg-slate-950/90 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="flex items-center gap-2">
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 text-xs font-mono font-bold">GODOT 4.6 LTS</span>
            <h3 class="text-sm font-bold text-white">场景昼夜光影与世界漫游引擎源码展台</h3>
          </div>
          <div class="flex items-center gap-2">
            <div class="flex bg-slate-900 rounded-lg p-0.5 border border-slate-800">
              <button
                type="button"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeWeatherScriptTab === 'controller' ? 'bg-emerald-500/20 text-emerald-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWeatherScriptTab = 'controller'"
              >
                气候光影控制器
              </button>
              <button
                type="button"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeWeatherScriptTab === 'particles' ? 'bg-emerald-500/20 text-emerald-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWeatherScriptTab = 'particles'"
              >
                天气粒子调度器
              </button>
              <button
                type="button"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeWeatherScriptTab === 'camera' ? 'bg-emerald-500/20 text-emerald-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeWeatherScriptTab = 'camera'"
              >
                无缝漫游摄像机
              </button>
            </div>
            <n-button size="small" round secondary type="info" @click="copyWeatherScript">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-emerald-300 overflow-x-auto leading-relaxed max-h-[460px]">{{ currentWeatherScriptCode }}</pre>
      </div>
    </div>

    <!-- 全域大地图世界拓扑流、场景碰撞体积热重载与时空传送航标工坊 (v2.2.345 重磅实装) -->
    <div id="world-topology-studio" class="world-topology-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-teal-950/20 to-slate-900/95 border border-teal-500/40 shadow-[0_0_40px_rgba(20,184,166,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-teal-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-mono text-xs font-bold border border-teal-500/30">
              WORLD TOPOLOGY & WAYPOINT WARP STUDIO
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.345 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide mt-2 flex items-center gap-2">
            <span>🌌</span> 全域大地图世界拓扑流、场景碰撞体积热重载与时空传送航标工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            打通大陆原野、深渊地宫、深海以太与终焉裂隙等 {{ topologyArchetypes.length }} 大拓扑场景。支持场景分块无缝流式双缓冲加载、BVH 层次包围盒碰撞实时重构、视锥体遮挡剔除与航标有向图防死锁折跃。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetTopologyStudio">
            <template #icon><span>🔄</span></template>
            重置参数
          </n-button>
          <n-button
            size="small"
            round
            type="primary"
            class="bg-gradient-to-r from-teal-500 to-cyan-500 font-bold text-white shadow-lg shadow-teal-500/20"
            :loading="simulatingTopology"
            @click="runSimulatedTopology"
          >
            <template #icon><span>⚡</span></template>
            执行拓扑流重构与折跃演练
          </n-button>
        </div>
      </div>

      <!-- Antigravity支路实装说明（按Godot开发通知）-->
      <div class="p-3.5 rounded-lg bg-slate-900/70 border border-teal-600/40 text-xs text-gray-300 space-y-2">
        <div class="font-bold text-teal-300 mb-1.5 flex items-center gap-1.5">
          <span>🚀</span> Godot功能更新（据开发通知）
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-2.5">
          <router-link
            v-for="notice in sceneRouteNotices"
            :key="notice.id"
            :to="'/vble/godot-notices/' + notice.id"
            class="godot-notice-link block p-2.5 rounded-lg bg-slate-950/60 border border-slate-800 space-y-1 transition-colors hover:border-teal-500/50 hover:bg-slate-900/80 focus:outline-none focus-visible:ring-2 focus-visible:ring-teal-400/80"
          >
            <div class="font-semibold" :class="notice.titleClass">{{ notice.icon }} {{ notice.title }}</div>
            <div class="text-[11px] leading-relaxed text-gray-400">{{ notice.summary }}</div>
            <div class="text-[10px] text-teal-400/80">查看详情 →</div>
          </router-link>
        </div>
        <div class="text-[10px] text-gray-500 italic">{{ sceneRouteRegressionFootnote }}</div>
      </div>

      <!-- 小游戏与场景确认交互说明 -->
      <div class="p-3.5 rounded-lg bg-slate-900/70 border border-amber-600/40 text-xs text-gray-300 space-y-2">
        <div class="font-bold text-amber-300 mb-1.5 flex items-center gap-1.5">
          <span>🎲</span> Godot小游戏与场景确认（据开发通知）
        </div>
        <div class="space-y-1.5 leading-relaxed">
          <router-link
            v-for="notice in sceneMinigameNotices"
            :key="notice.id"
            :to="'/vble/godot-notices/' + notice.id"
            class="godot-notice-link block rounded-md px-1 py-0.5 -mx-1 transition-colors hover:bg-slate-800/60 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-400/80"
          >
            • <strong :class="notice.titleClass">{{ notice.title }}</strong>：{{ notice.summary }}
            <span class="text-amber-400/80 text-[10px] ml-1">详情 →</span>
          </router-link>
        </div>
      </div>

      <!-- 4 维世界拓扑与航标预设卡片 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div
          v-for="arch in topologyArchetypes"
          :key="arch.id"
          class="p-4 rounded-xl border transition-all duration-300 cursor-pointer relative overflow-hidden flex flex-col justify-between"
          :class="selectedTopologyArchetype === arch.id
            ? 'bg-teal-950/40 border-teal-500 shadow-[0_0_20px_rgba(20,184,166,0.3)] ring-1 ring-teal-400'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700 hover:bg-slate-900/90'"
          @click="selectedTopologyArchetype = arch.id"
        >
          <div class="space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-teal-300 border border-teal-500/20">
                {{ arch.badge }}
              </span>
              <span class="text-xs text-gray-400 font-mono">{{ arch.topologyType }}</span>
            </div>
            <div class="text-sm font-bold text-white flex items-center gap-1.5 pt-1">
              <span>{{ arch.icon }}</span>
              <span>{{ arch.name }}</span>
            </div>
            <p class="text-xs text-gray-400 leading-relaxed">{{ arch.desc }}</p>
          </div>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>{{ arch.coreMetricLabel }}</span>
            <span class="text-teal-400 font-bold">{{ arch.coreMetricVal }}</span>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与逻辑开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 bg-slate-950/60 p-4 sm:p-6 rounded-xl border border-slate-800/80">
        <!-- 4 滑块 -->
        <div class="lg:col-span-7 space-y-4">
          <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
            <span>⚙️</span> 场景分块装载与物理碰撞检测微调参数
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">分块流式加载视距 (Stream Chunk Distance):</span>
              <span class="font-mono text-teal-400 font-bold">{{ streamChunkDistance }} 视距区块</span>
            </div>
            <n-slider v-model:value="streamChunkDistance" :min="1" :max="8" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>1 块 (极省内存)</span>
              <span>5 块 (标准无缝)</span>
              <span>8 块 (极限超远视距)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">BVH 包围盒碰撞检测精度 (Collision Precision):</span>
              <span class="font-mono text-teal-400 font-bold">{{ collisionBvhPrecision }} Hz</span>
            </div>
            <n-slider v-model:value="collisionBvhPrecision" :min="60" :max="240" :step="12" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>60 Hz 基础帧率</span>
              <span>144 Hz 电竞级流体物理</span>
              <span>240 Hz 微秒强精度防穿墙</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">航标传送折跃吞吐 (Waypoint Warp Bandwidth):</span>
              <span class="font-mono text-teal-400 font-bold">{{ waypointWarpBandwidth }} QPS</span>
            </div>
            <n-slider v-model:value="waypointWarpBandwidth" :min="500" :max="5000" :step="100" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>500 QPS 低速通道</span>
              <span>3200 QPS 稳态流水线</span>
              <span>5000 QPS 极速全域广播</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">视锥体遮挡剔除裁剪比 (Occlusion Culling):</span>
              <span class="font-mono text-teal-400 font-bold">{{ occlusionCullingRate }}%</span>
            </div>
            <n-slider v-model:value="occlusionCullingRate" :min="50" :max="99" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>50% 保守渲染</span>
              <span>85% 性能峰值</span>
              <span>99% 极致空域剪枝</span>
            </div>
          </div>
        </div>

        <!-- 3 开关与实时演算看板 -->
        <div class="lg:col-span-5 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
              <span>🛡️</span> 拓扑容灾与渲染优化开关
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">零卡顿双缓冲流式装载</div>
                <div class="text-[10px] text-gray-500">后台线程预解压缩 Tilemap，零丢帧切换</div>
              </div>
              <n-switch v-model:value="enableZeroStutterStreaming" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">服务端/底层物理强校验防穿墙</div>
                <div class="text-[10px] text-gray-500">连续碰撞体 (CCD) 实时阻断超音速越界</div>
              </div>
              <n-switch v-model:value="enforceServerAuthoritativeCollision" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">自动化修复异常拓扑传送门死锁</div>
                <div class="text-[10px] text-gray-500">拓扑孤岛自动搭桥，确保 100% 可达性</div>
              </div>
              <n-switch v-model:value="autoRepairBrokenWaypoints" size="small" />
            </div>
          </div>

          <!-- 4 项实时数学衍生指标 -->
          <div class="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">场景流式平稳度</div>
              <div class="text-base font-black text-teal-400 font-mono mt-0.5">{{ streamingStabilityScore }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">碰撞穿透概率</div>
              <div class="text-base font-black text-emerald-400 font-mono mt-0.5">{{ collisionPenetrationRate }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">折跃传送延迟</div>
              <div class="text-base font-black text-cyan-400 font-mono mt-0.5">{{ warpDispatchLatencyMs }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">遮挡剔除节约算力</div>
              <div class="text-base font-black text-amber-400 font-mono mt-0.5">{{ occlusionSavingsPercent }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 5 阶段流水线演练进度与实时推演控制台 -->
      <div class="p-4 sm:p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-1.5">
              <span>📊</span> 全域场景拓扑流五阶段推演流水线
            </span>
            <span v-if="simulatingTopology" class="text-[10px] font-mono text-cyan-400 animate-pulse">
              [STREAMING PIPELINE STAGE {{ topologyStep }}/5]
            </span>
          </div>
          <div class="text-xs text-gray-400 font-mono">
            当前拓扑: <span class="text-teal-300 font-bold">{{ activeTopologyArchetypeObj?.name }}</span>
          </div>
        </div>

        <n-progress
          type="line"
          :percentage="simulatingTopology ? topologyStep * 20 : 100"
          :status="simulatingTopology ? 'info' : 'success'"
          :color="'#14b8a6'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in topologyLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪场景拓扑凭证: </span>
            <span class="text-teal-400 font-bold">{{ topologyCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportTopologyCert">
            <template #icon><span>📜</span></template>
            导出全景场景拓扑与航标折跃报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-mono bg-teal-500/20 text-teal-300 px-2 py-0.5 rounded border border-teal-500/30">
                GODOT 4.6 LTS TOPOLOGY CORE
              </span>
              <span class="text-sm font-bold text-white">大地图拓扑流与碰撞检测实机驱动</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级大地图世界拓扑流式加载总监、场景多边形碰撞 BVH 树动态构建引擎与全域传送航标拓扑调度总线。
            </p>
          </div>
          <div class="flex items-center gap-2">
            <n-button
              v-for="codeTab in topologyCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeTopologyCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeTopologyCodeTab !== codeTab.id"
              @click="activeTopologyCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveTopologyCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-teal-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentTopologyCode }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const vol21CemeteryFloors = [
  { floor: '6F (最顶地表)', geo: '荒芜墓园、残碑与枯木', feature: '守墓人旧木屋、开启式墓穴（1号宝箱解谜）', monsters: '游荡僵尸、乌鸦、野鬼' },
  { floor: '5F (浅层墓道)', geo: '砖石回廊、蛛网积尘', feature: '陷阱踏板、开启式墓穴（2号宝箱解谜）', monsters: '腐尸犬、怨灵、盗墓贼亡魂' },
  { floor: '4F (地下石窟)', geo: '滴水岩溶、发光冷苔', feature: '暗渠闸门、开启式墓穴（3号宝箱解谜）', monsters: '剧毒僵尸、幽魂行者、嗜血蝙蝠' },
  { floor: '3F (殉葬古殿)', geo: '崩塌列柱、破损祭坛', feature: '符文石碑对齐机关、开启式墓穴（4号宝箱解谜）', monsters: '幽冥骑士、死灵巫师、飞天夜叉' },
  { floor: '2F (沉沦深渊)', geo: '骨海走廊、永暗冥火', feature: '迷雾折射通道、开启式墓穴（5号宝箱解谜）', monsters: '远古骨龙幼体、高级怨毒恶鬼' },
  { floor: '1F (最深禁断墓室)', geo: '远古冥王祭坛、冥河引水渠', feature: '守关 Boss 决战御座、通往地狱裂隙前哨', monsters: '公墓守关 Boss：冥殿召唤者 (Necromancer Lord)' }
]

const vol21SignLedger = [
  { range: '#01 ~ #04', place: '普拉博卡旅店、艾尔芙旅店、复苏世界旅店、艾尔芙药屋', sign: '休息睡眠 (`💤`) / 道具店 (`🧪`)', rule: '既有独立房屋入口显示原生矢量门牌；沙月月影客栈（80G内室）保留月牙挂牌不叠牌', evidence: '`regional-shop-signs-20261022` / `moon-inn-room-20261022`' },
  { range: '#05 ~ #09', place: '世界树自然药坊、古王遗都军械库、宁静村玛莎宿屋、瓦尔特工坊、海角锻造工坊', sign: '道具店 / 武器防具共标 / 休息睡眠 / 武器防具', rule: '均沿用既有独立建筑入口，王宫御膳/抄录混合侧厅保持原名', evidence: '`regional-shop-signs-extra-20261022` / `cottage-shop-signs-20261022`' },
  { range: '#10 ~ #11', place: '艾尔芙白魔法树屋、艾尔芙黑魔法树屋', sign: '白魔法 (`✝️`白光十字) / 黑魔法 (`🔮`紫晶球)', rule: '位于原树屋门洞上方，原教师及各 4 法术货架保持', evidence: '`elfheim-magic-shop-signs-20261022`' },
  { range: '#12 ~ #13', place: '黄昏避难宿舍（原帐篷）、影乡忍具隐屋', sign: '休息睡眠（60G床位） / 忍具店（四角镖牌）', rule: '忍具店保留卷轴/烟雾弹与手里剑两类供应', evidence: '`shelter-shadow-shop-signs-20261022`' },
  { range: '#14', place: '米西迪亚访学馆（独立东院短支路）', sign: '休息睡眠', rule: '保留原馆主 100G 服务及自动入门，碰撞仅覆盖石墙', evidence: '`mysidia-guest-court-20261022`' },
  { range: '#15', place: '织造城工坊（独立东院接待装配室）', sign: '武器防具', rule: '原两商人迁同一接待室并保留原货架与价格', evidence: '`factory-gear-workshop-court-20261022`' },
  { range: '#16', place: '复苏世界东侧归乡药铺', sign: '道具店', rule: '原药师及 6 货架迁柜台内室，原位自动门', evidence: '`restored-apothecary-revalidation-20261022`' },
  { range: '#17', place: '海角鱼铺（北岸东院与短桥）', sign: '道具店', rule: '原鱼贩 4 货架/原价迁柜台桌内室，旧船长与八门不移', evidence: '`cape-fish-shop-court-20261022`' },
  { range: '#18', place: '织造城工人互助药铺（东院北接尽端院）', sign: '道具店', rule: '原无 ID 药师及 `1/4/9` 原价迁柜台内室', evidence: '`factory-aid-pharmacy-court-20261022`' },
  { range: '#19', place: '影乡竹叶药屋（东侧尽端院）', sign: '道具店', rule: '原采药人 4 货架/原价迁入，复用和风屋', evidence: '`shadow-herb-house-court-20261022`' },
  { range: '#20', place: '古王遗都互助药室（独立东院白金拱门）', sign: '道具店', rule: '原遗都医者 4 原药价迁柜台石室，王陵门锁保持', evidence: '`old-kingdom-aid-room-court-20261022`' },
  { range: '#21', place: '帝都街角药铺（独立东尽端院）', sign: '道具店', rule: '原无 ID 医师 5 货架原价迁柜台桌室（另有帝都南端 100G 救济所低屋）', evidence: '`capital-medic-house-court-20261022`' },
  { range: '#22 ~ #23', place: '沙月驼队护具铺（东院）、沙月驼队香料铺（南院）', sign: '防具店（纯盾标） / 道具店', rule: '护具商 3 货原价、香料商 `npc_s_spice` 3 货原价分别迁入桌室', evidence: '`sand-moon-armor/spice-house-court-20261022`' },
  { range: '#24 ~ #26', place: '秘法都学城药铺（东院北前场）、白魔讲堂、黑魔回廊', sign: '道具店 / 白魔法 (`✝️`) / 黑魔法 (`🔮`)', rule: '药剂师 4 货迁桌室；白/黑讲堂原门（`384,208` / `864,208`）与各 5 货架及课程票据保持', evidence: '`mysidia-medic-house-court-20261022` / `mysidia-classroom-facades-20261022`' },
  { range: '#27', place: '宁静村韩伯道具铺（村东尽端院）', sign: '道具店', rule: '4 件道具与显式 `50/30/80/150G` 原价不变，自动门 `1504,746`', evidence: '`ningjing-apothecary-court-20261022`' },
  { range: '#28', place: '胡老板驿道凉亭', sign: '道具店', rule: '原商人位置、两货 `200/500G`、1.25 回收来源与成本上限保持', evidence: '`road-pavilion-shop-sign-20261022`' },
  { range: '#29', place: '世界裂口救济药房 (`RiftsReliefPharmacy`)', sign: '道具店', rule: '4 货 `33/2/5/7` 及 `80/150/400/500G` 原价迁柜台内室 `640,400`', evidence: '`rifts-relief-pharmacy-court-20261022`' },
  { range: '#30', place: '狭缝通路补给员物资木桶', sign: '道具店', rule: '原无 ID 补给员 `336,576`、5 货 `2/5/7/12/33`（`150/400/500/300/80G`）原位保持', evidence: '`rift-supply-barrel-20261023`' },
]

const npc20Replies: Record<string, string> = {
  '我会先看看同伴的状态。': '雷恩：准备周全些，路上才少些慌张。别嫌我啰嗦。',
  '你守门时也多保重。': '雷恩：好，我记着。你们在外头也照应着彼此。',
  '您最盼望什么？': '老齐：盼出去的人平安回来。这句话简单，守门时却总会想起。',
  '我会记得平安回来。': '老齐：好。这话我爱听，走远了也别忘。',
  '土这么硬，您还要忙吗？': '李伯：总得先把田埂修好。能稳住一点是一点，急也不能把种子急出来。',
  '您也歇一会儿吧。': '李伯：知道啦。手上这点事慢慢做，总比光站着发愁强。',
  '我会放轻脚步。': '牧羊人：谢谢。先让它们安静下来，我也好听清四周的动静。',
  '我也慢慢说。': '牧羊人：别看我照看着它们，有时候也得靠它们提醒自己，别只顾着慌。',
  '店里收拾得真整齐。': '查理：桌椅摆正了，看着就舒心。赶路的人进门，也能松一口气。',
  '你也坐一会儿吧。': '查理：好，等我把手上这只杯子擦完。忙归忙，也不能把自己忘了。',
  '天天照看灯，很费心吧。': '老人：费心归费心，灯亮得稳，我心里就稳。手头的事，总得仔细些。',
  '我会记得这盏灯。': '老人：那就好。往远处看时，也别忘了照顾脚下。',
  '愿他们都平安。': '阿梅：借你这句话。我也只盼出门的人，能好好地回来。',
  '你也要照顾好自己。': '阿梅：嗯，孩子还在跟前，我也得把自己照顾好。',
  '你真爱四处张望。': '小皮：嘿，不多瞧两眼，哪能发现那些有意思的角落！',
  '鞋底都磨破了？': '小皮：嘿嘿，光顾着东看西看，哪还记得脚下！',
  '你先缓口气。': '修道士：好……让我喘一口。心里惦着他们，连喘口气都觉得耽搁。',
  '你已经把话说清楚了。': '修道士：那就好。我心里乱，生怕一急，把要紧的话落下了。',
  '喊号子也讲节奏？': '领班：喊的时候，我心里也跟着数。急归急，不能把自己的拍子先喊丢了。',
  '你也别急坏了。': '领班：知道。先把这一口气喘匀，干活的人也不是铁打的。',
  '只记得半句，也还想唱？': '老水手：想啊，哼到哪儿算哪儿。记不全，也不妨碍我自个儿高兴。嗝！',
  '你先歇口气。': '老水手：我不急，我不急……就是这嗝儿，总抢在话前头。嗝！',
  '你躺着就好，别勉强。': '伤兵：嗯，心里急，身子却不肯听使唤。我就这么躺着，能省一点劲是一点。',
  '你还是挂念着外头。': '伤兵：是啊，眼睛闭上了，心思还在外头转。想歇一歇，也没那么容易。',
  '看不清的地方就留白？': '编纂官：留白让人看见疑问，硬填一个字，却会把疑问藏起来。',
  '你对字句真仔细。': '编纂官：宁可多停一会儿，也不赶着落笔。有些地方，着急是帮不上忙的。',
  '家人的手让你安心？': '阿肯：嗯。轻轻碰着，就不用每一步都回头看。我还是舍不得松得太快。',
  '愿这片树荫能安宁些。': '阿肯：谢谢。我也只盼这一点，心里装着家人，别的愿望反倒说不出来。',
  '你很在意城外的人。': '谢礼：殿里一句话，外头却要过日子。我想的，正是这一层。',
  '这份担子不好放下。': '谢礼：我不敢把它只当纸上的几句话。想得再周全，也总怕还有人没顾到。',
  '你也会害怕吗？': '莫远：会。心里怕，并不丢人；只是还有该做的事，不能只顾着怕。',
  '你也该让自己缓一缓。': '莫远：谢谢。让我先把这一口气放平，别让担忧把手脚搅乱。',
  '你很看重同伴。': '骑士长：身旁有人，步子就不能只按自己性子来。不能光想着自己冲得快。',
  '你自己也这样操练？': '骑士长：当然。嘴上说得再熟，脚下也得记着，不能只拿话要求别人。',
  '举旗时也会紧张？': '信号兵：会。越是怕手抖，越要把心先按住。我也只是个想平安回家的人。',
  '辛苦了，还要守着这里。': '信号兵：有人应一声，心里就踏实些。眼下先顾着手头这点事。',
  '你不用急着开口。': '公民：谢谢。我还没想清的事，不想硬装作自己懂了。',
  '心里还是很乱？': '公民：乱。有些念头习惯了，想换个想法，却连第一句都不知怎么说。',
  '板缝值得再看一遍？': '船匠：眼睛看过了，心里还会惦着。我宁愿多瞧一眼，也不爱催着自己收手。',
  '你对手上的活很认真。': '船匠：做惯的活也不能糊弄。哪怕只差一点，自己心里也会硌得慌。',
  '我听着，慢慢说。': '侍童甲：好……熟悉的话还在心里，只是一时没排好队。我先不催自己了。',
  '你很惦记外面的田野。': '侍童甲：是啊，想到那些田地，心里就沉沉的。背过的话原来不只是纸上的字。',
  '我在听你说。': '侍童乙：有人听着，我就不必一口气说完。声音还在发颤，你别笑我。',
  '不用勉强自己装镇定。': '侍童乙：嗯。我就是怕，手心还冒汗呢。说出来，总比一个人闷着好。',
  '问名字时，你很耐心。': '书记：我想听人把自己的名字说清。多等一会儿，也比催得他更慌好。',
  '你把人放在财产前头。': '书记：是啊。纸上能列许多项，心里这个先后，可不能含糊。',
  '钟停着，你还这么仔细。': '看守：手上有这点熟悉的事，心里才不至于乱转。慢慢做，我也能慢慢定下来。',
  '你很惦记这口钟。': '看守：惦记啊。看惯了的东西，哪能说不在意就不在意。我只是舍不得敷衍它。',
  '肩膀僵了就歇一歇。': '抄录员：是该歇歇。心里惦着末尾那几个字，身子倒先提醒我慢一点。',
  '字写到末尾也不能含糊。': '抄录员：最怕前头认真，临了却图省事。越到末尾，我越想把那股急劲按住。',
  '手还不习惯空着？': '卫兵：是啊，手比心思还快。明明已经空着，还是会去找那个熟悉的位置。',
  '不用急着逼自己适应。': '卫兵：嗯。我想慢慢分清，哪些是习惯，哪些才是自己愿意做的。',
  '你总先顾着别人。': '分粮人：心里总想着，等着的人也会饿、也会冷。手头忙一点，我倒没那么慌。',
  '你自己也别忘了歇口气。': '分粮人：记着呢。忙起来没个停，我也得时不时提醒自己一下。',
  '你不用一口气说完。': '传令员：好。我只怕漏字，越急越不顺。有人肯等，我就能把话慢慢理清。',
  '把话记牢，很费心吧。': '传令员：费心。心里一遍遍过着，嘴上还得留神，怕自己图快，反倒把话绊住。'
}
type Npc20Entry = { batch: string; name: string }
const npc20Phase = ref<Record<string, 'idle' | 'choice' | 'reply' | 'ended'>>({})
const npc20Msg = ref<Record<string, string>>({})
function npc20Key(n: Npc20Entry) { return n.batch + '-' + n.name }
function npc20State(n: Npc20Entry) { return npc20Phase.value[npc20Key(n)] ?? 'idle' }
function npc20End(n: Npc20Entry) {
  const k = npc20Key(n)
  npc20Phase.value = { ...npc20Phase.value, [k]: 'choice' }
  npc20Msg.value = { ...npc20Msg.value, [k]: '' }
}
function npc20CancelOriginal(n: Npc20Entry) {
  const k = npc20Key(n)
  npc20Phase.value = { ...npc20Phase.value, [k]: 'ended' }
  npc20Msg.value = { ...npc20Msg.value, [k]: '原对白被取消：不弹选择窗，会话结束' }
}
function npc20Reply(n: Npc20Entry, opt: string) {
  const k = npc20Key(n)
  const reply = npc20Replies[opt]
  npc20Phase.value = { ...npc20Phase.value, [k]: 'reply' }
  npc20Msg.value = { ...npc20Msg.value, [k]: reply ? reply + '（读完后直接退出，不再弹话题窗）' : '文档未收录该选项的反馈句，不补写' }
}
function npc20Leave(n: Npc20Entry) {
  const k = npc20Key(n)
  npc20Phase.value = { ...npc20Phase.value, [k]: 'ended' }
  npc20Msg.value = { ...npc20Msg.value, [k]: '先告辞：结束会话，不追加台词或产生状态' }
}
function npc20Reset(n: Npc20Entry) {
  const k = npc20Key(n)
  npc20Phase.value = { ...npc20Phase.value, [k]: 'idle' }
  npc20Msg.value = { ...npc20Msg.value, [k]: '' }
}
type Lock20State = 'idle' | 'Original_Dialogue' | 'Wait_Input_Release' | 'Choice_Panel' | 'Reply_Dialogue' | 'Retired'
const lock20State = ref<Lock20State>('idle')
const lock20Held = ref(false)
const lock20Msg = ref('尚未开始：点「走近候选普通 NPC 触发原对白」')
const lock20Log = ref<string[]>([])
const lock20Actions = computed<string[]>(() => {
  switch (lock20State.value) {
    case 'idle':
    case 'Retired':
      return ['走近候选普通 NPC 触发原对白']
    case 'Original_Dialogue':
      return ['原对白自然结束', '中途取消原对白']
    case 'Wait_Input_Release':
      return ['旧按压尚未释放时再次按压', '确认/E/鼠标旧按压完全释放', '按取消键', '换档', '换图', '节点离树']
    case 'Choice_Panel':
      return ['独立新按压选中回应 1', '独立新按压选中回应 2', '选择「先告辞」', '取消关闭']
    case 'Reply_Dialogue':
      return ['单句反馈读完', '取消', '旧窗口退树']
  }
  return []
})
function lock20Go(next: Lock20State, msg: string) {
  lock20State.value = next
  lock20Msg.value = msg
  lock20Log.value = [...lock20Log.value, next + '：' + msg]
}
function lock20Act(a: string) {
  const st = lock20State.value
  if (st === 'idle' || st === 'Retired') {
    lock20Held.value = false
    lock20Go('Original_Dialogue', '原对白进行中，尚未捕获 modal_lock_token')
  } else if (st === 'Original_Dialogue') {
    if (a === '中途取消原对白') {
      lock20Go('Retired', '中途取消原对白：不弹选择窗')
    } else {
      lock20Held.value = true
      lock20Go('Wait_Input_Release', '原对白自然结束：_on_ended 同步捕获 modal_lock_token，维持本会话输入锁')
    }
  } else if (st === 'Wait_Input_Release') {
    if (a === '旧按压尚未释放时再次按压') {
      lock20Msg.value = '旧按压尚未完全释放：不进入选择窗，仍停在等待释放'
      lock20Log.value = [...lock20Log.value, 'Wait_Input_Release：' + lock20Msg.value]
    } else if (a === '确认/E/鼠标旧按压完全释放') {
      lock20Go('Choice_Panel', '旧按压完全释放：打开选择窗「想再说点什么？」，默认聚焦第 3 项「先告辞」')
    } else {
      lock20Held.value = false
      lock20Go('Retired', a + '：等待释放阶段直接退休，不弹选择窗')
    }
  } else if (st === 'Choice_Panel') {
    if (a === '选择「先告辞」' || a === '取消关闭') {
      lock20Held.value = false
      lock20Go('Retired', a + '：结束会话，不追加台词')
    } else {
      lock20Go('Reply_Dialogue', a + '：先脱离旧选择窗，移交锁归属，播放单句反馈')
    }
  } else if (st === 'Reply_Dialogue') {
    if (a === '旧窗口退树') {
      lock20Msg.value = '旧选择窗退树：锁归属已移交，新会话的锁不被清掉，仍由本会话持有'
      lock20Log.value = [...lock20Log.value, 'Reply_Dialogue：' + lock20Msg.value]
    } else {
      lock20Held.value = false
      lock20Go('Retired', a + '：不再循环弹窗，释放 modal_lock_token')
    }
  }
}
function lock20Reset() {
  lock20State.value = 'idle'
  lock20Held.value = false
  lock20Msg.value = '尚未开始：点「走近候选普通 NPC 触发原对白」'
  lock20Log.value = []
}
const sky21Airship = ref(false)
const sky21Dragon = ref(false)
const sky21Storm = ref(false)
const sky21Allowed = computed(() => (sky21Airship.value || sky21Dragon.value) && sky21Storm.value)
const sky21Verdict = computed(() => {
  const carrier = sky21Airship.value || sky21Dragon.value
  if (sky21Allowed.value) return '准入通过：' + (sky21Airship.value ? '飞空艇' : '飞龙') + (sky21Airship.value && sky21Dragon.value ? ' / 飞龙' : '') + ' 可突破世界云层，且暴风绝壁气流验证已完成'
  const miss: string[] = []
  if (!carrier) miss.push('没有飞空艇，也未救出并驾驭飞龙')
  if (!sky21Storm.value) miss.push('暴风绝壁气流验证未完成')
  return '不准入：' + miss.join('；')
})
import { WORLD_SCENES, WorldScene, TownShopItem, OFFICIAL_GEOGRAPHY_NOTES } from '../config/scenesConfig'
import { resident29Ledger } from '../config/residentLedgerConfig'
import { GAME_DATABASE } from '../data/gameDatabase'
import {
  getGodotNoticesByCategory,
  SCENE_ROUTE_REGRESSION_FOOTNOTE
} from '../config/godotNoticesConfig'
import { useRouter } from 'vue-router'
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'

import { useMessage } from 'naive-ui'

const sceneRouteNotices = getGodotNoticesByCategory('scene-route')
const sceneMinigameNotices = getGodotNoticesByCategory('scene-minigame')
const sceneRouteRegressionFootnote = SCENE_ROUTE_REGRESSION_FOOTNOTE
const message = useMessage()
const router = useRouter()

const scrollToPlanarWarpStudio = () => {
  const el = document.getElementById('planar-warp-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

// 商铺装备对比弹窗模型
interface QuickMember {
  id: string
  name: string
  avatar: string
  jobId: string
  jobName: string
  level: number
  allowedTypes: string[]
}

const previewMembers: QuickMember[] = [
  { id: 'li_chuan', name: '黎川', avatar: '🗡️', jobId: 'mystic_knight', jobName: '魔剑士', level: 99, allowedTypes: ['sword', 'katana', 'shield', 'heavy_armor'] },
  { id: 'wei_heng', name: '卫珩', avatar: '🛡️', jobId: 'paladin', jobName: '圣骑士', level: 99, allowedTypes: ['sword', 'lance', 'shield', 'heavy_armor'] },
  { id: 'qian_luo', name: '茜罗', avatar: '👑', jobId: 'memorist', jobName: '记忆士', level: 99, allowedTypes: ['sword', 'dagger', 'staff', 'robe'] },
  { id: 'zhou_yin', name: '昼隐', avatar: '🏹', jobId: 'ninja', jobName: '忍者', level: 99, allowedTypes: ['katana', 'dagger', 'robe'] },
  { id: 'nahart', name: '纳哈特', avatar: '⚔️', jobId: 'dark_knight', jobName: '暗黑骑士', level: 99, allowedTypes: ['sword', 'katana', 'heavy_armor'] },
  { id: 'cheng_yue', name: '澄月', avatar: '✨', jobId: 'seer', jobName: '导师', level: 99, allowedTypes: ['staff', 'robe'] },
  { id: 'ren_ge', name: '刃歌', avatar: '🥋', jobId: 'dragoon', jobName: '龙骑士', level: 99, allowedTypes: ['lance', 'sword', 'shield', 'heavy_armor'] },
  { id: 'ye_zhi', name: '夜织', avatar: '🔮', jobId: 'magus', jobName: '魔人', level: 99, allowedTypes: ['staff', 'robe'] },
  { id: 'freelancer', name: '自由人先驱', avatar: '⭐', jobId: 'freelancer', jobName: '全职大师', level: 99, allowedTypes: ['all'] }
]

const showCompareModal = ref(false)
const comparingItem = ref<TownShopItem | null>(null)
const selectedMemberIndex = ref(0)
const selectedMember = computed(() => previewMembers[selectedMemberIndex.value])

const cycleMember = (direction: number) => {
  const total = previewMembers.length
  selectedMemberIndex.value = (selectedMemberIndex.value + direction + total) % total
}

const openCompareModal = (item: TownShopItem) => {
  comparingItem.value = item
  showCompareModal.value = true
}

const goToArmoryWithItem = (_item: TownShopItem) => {
  showCompareModal.value = false
  router.push('/vble/armory')
}

const isMemberEligible = (member: QuickMember, _item: TownShopItem) => {
  if (member.allowedTypes.includes('all')) return true
  return true
}

// 当前选中的场景 ID
const archivedMonsterCount = (GAME_DATABASE.monsters || []).length

const activeSceneId = ref<string>(WORLD_SCENES[0].id)

// 当前选中的内容 Tab ('npcs' | 'shops' | 'monsters' | 'geography')
const activeContentTab = ref<'npcs' | 'shops' | 'monsters' | 'geography'>('npcs')

// 搜索与过滤
const searchKeyword = ref('')
const filterTier = ref<string>('all')

const tierFilterOptions = [
  { label: '全部世界阶段', value: 'all' },
  { label: 'T1 原初大陆 (Lv.1~18)', value: 'T1' },
  { label: 'T2 工业与荒漠 (Lv.22~35)', value: 'T2' },
  { label: 'T3 秘法学术都 (Lv.35~50)', value: 'T3' },
  { label: 'T4 终焉隐世圣所 (Lv.55+)', value: 'T4' }
]

// 当前激活的场景对象
const currentScene = computed(() => {
  return WORLD_SCENES.find(s => s.id === activeSceneId.value) || WORLD_SCENES[0]
})

// 计算当前场景所有商店的商品总数
const totalShopItemsCount = computed(() => {
  if (!currentScene.value) return 0
  return currentScene.value.shops.reduce((sum, shop) => sum + shop.items.length, 0)
})

// 过滤后的场景列表
const filteredScenes = computed(() => {
  return WORLD_SCENES.filter(s => {
    if (filterTier.value !== 'all' && s.tier !== filterTier.value) {
      return false
    }

    if (searchKeyword.value.trim()) {
      const q = searchKeyword.value.trim().toLowerCase()
      const matchScene = s.name.toLowerCase().includes(q) || s.region.toLowerCase().includes(q) || s.description.toLowerCase().includes(q)
      const matchNpc = s.npcs.some(n => n.name.toLowerCase().includes(q) || n.title.toLowerCase().includes(q) || n.dialogue.toLowerCase().includes(q))
      const matchShop = s.shops.some(sh => sh.name.toLowerCase().includes(q) || sh.items.some(i => i.name.toLowerCase().includes(q) || i.effect.toLowerCase().includes(q)))
      const matchMon = s.monsters.some(m => m.name.toLowerCase().includes(q))
      if (!matchScene && !matchNpc && !matchShop && !matchMon) {
        return false
      }
    }

    return true
  })
})

const getRoleIcon = (role: string) => {
  switch (role) {
    case 'leader': return '👑'
    case 'merchant': return '💰'
    case 'inn': return '🛏️'
    case 'craft': return '⚒️'
    case 'quest': return '📜'
    default: return '👤'
  }
}

const getRoleTagType = (role: string) => {
  switch (role) {
    case 'leader': return 'error'
    case 'merchant': return 'warning'
    case 'inn': return 'info'
    case 'craft': return 'success'
    default: return 'default'
  }
}

const getShopIcon = (type: string) => {
  switch (type) {
    case 'item': return '🧪'
    case 'weapon': return '⚔️'
    case 'armor': return '🛡️'
    case 'magic': return '📜'
    case 'inn': return '🛏️'
    default: return '🏪'
  }
}

const getItemIcon = (type: string) => {
  switch (type) {
    case 'item': return '💊'
    case 'weapon': return '🗡️'
    case 'armor': return '🛡️'
    case 'magic': return '✨'
    default: return '📦'
  }
}

const jumpToModifier = (scene: WorldScene) => {
  router.push({ path: '/vble/modifier',
    query: { sceneId: scene.id }
  })
}

// ==========================================
// 🏛️ 世界场景城镇全景漫游与分支剧情对白派遣工坊
// ==========================================
interface FacilityInfo {
  id: 'inn' | 'tavern' | 'armory' | 'chocobo' | 'lord'
  name: string
  icon: string
  badge: string
  badgeColor: string
  desc: string
}

const townFacilities: FacilityInfo[] = [
  { id: 'tavern', name: '喧嚣酒馆', icon: '🍺', badge: '钢琴/情报', badgeColor: 'bg-cyan-500/20 text-cyan-300', desc: '打听大陆秘辛与古典钢琴试炼' },
  { id: 'inn', name: '旅馆夜宿', icon: '🛏️', badge: '全员恢复', badgeColor: 'bg-amber-500/20 text-amber-300', desc: '消除状态异常与回复HP/MP' },
  { id: 'armory', name: '商会军械', icon: '⚔️', badge: '兵器装备', badgeColor: 'bg-emerald-500/20 text-emerald-300', desc: '选购高阶防具与附魔神兵' },
  { id: 'chocobo', name: '陆行鸟厩', icon: '🐣', badge: '无遇敌巡航', badgeColor: 'bg-yellow-500/20 text-yellow-300', desc: '租借敏捷黄陆行鸟与飞翔黑陆行鸟' },
  { id: 'lord', name: '王座大殿', icon: '👑', badge: '领主密令', badgeColor: 'bg-rose-500/20 text-rose-300', desc: '面见城主重臣并领取国家委托' }
]

const activeFacility = ref<'inn' | 'tavern' | 'armory' | 'chocobo' | 'lord'>('tavern')
const pianoMasteryScore = ref(3)
const townReputation = ref(210)
const latestTownEvent = ref('漫步在石板街道上，酒馆传出悠扬琴声，商铺铁匠挥锤作响。')

const pianoTracks = [
  '图尔村初学者小调 (Tule Etude)',
  '卡纳克港口夜曲 (Karnak Port Nocturne)',
  '杰科尔古都回旋曲 (Jachol Rondo)',
  '克雷斯塔幻想曲 (Crescent Fantasy)',
  '穆尔村森林奏鸣曲 (Moore Sonata)',
  '库尔格王城行进曲 (Kelb March)',
  '幻影小镇交响赋格 (Mirage Fugue)',
  '太古裂隙·英雄之歌 (Master Hero Song)'
]

const getPianoRankName = (score: number) => {
  if (score >= 8) return '全域钢琴宗师 (Master Pianist)'
  if (score >= 6) return '宫廷乐师 (Court Virtuoso)'
  if (score >= 4) return '熟练琴手 (Skilled Player)'
  if (score >= 2) return '进阶学徒 (Apprentice)'
  return '初学童蒙 (Novice)'
}

const getCurrentPianoTrack = (score: number) => {
  return pianoTracks[Math.min(pianoTracks.length - 1, score)]
}

const selectFacility = (id: 'inn' | 'tavern' | 'armory' | 'chocobo' | 'lord') => {
  activeFacility.value = id
}

const playPianoStep = () => {
  if (pianoMasteryScore.value < 8) {
    pianoMasteryScore.value++
    const trackName = getCurrentPianoTrack(pianoMasteryScore.value - 1)
    townReputation.value += 25
    latestTownEvent.value = `🎶 伴随着行云流水的音符，成功弹奏完【${trackName}】！酒馆听众纷纷起立鼓掌欢呼 (+25 声望)！`
    if (pianoMasteryScore.value === 8) {
      latestTownEvent.value = '🏆 震撼！8 架钢琴试炼全部通关！正式领悟吟游诗人究极乐章【英雄之歌 (Hero Song)】！'
    }
  }
}

const restAtInn = () => {
  townReputation.value += 5
  latestTownEvent.value = '💤 投宿成功！在壁炉暖火与安神熏香中入眠，全队 HP/MP 彻底回满，所有异常状态解除！'
}

const triggerDreamConversation = () => {
  const dreams = [
    '🌙 黎川望着跃动的火星沉思：“关于风之水晶的碎裂，帝国背后的魔导技术绝非偶然...”',
    '🌙 卫珩擦拭着圣骑士佩剑：“无论前路如何艰险，守护无辜子民的誓言决不可破。”',
    '🌙 茜罗合上古代铭文羊皮纸：“穆尔大森林里的千年封印...必须在月相汇聚前赶到。”'
  ]
  latestTownEvent.value = dreams[Math.floor(Math.random() * dreams.length)]
}

const buyTavernAle = () => {
  townReputation.value += 10
  const gossips = [
    '🍺 酒保低语：“听说克雷斯塔岛附近的深海有庞大的漩涡，只有黑陆行鸟才能从树林起飞...”',
    '🍺 佣兵醉汉醉眼惺忪：“蜃楼小镇必须在隐秘森林中顺时针绕行三圈才能显形入口！”',
    '🍺 吟游诗人拨动琴弦：“古代神兵被封印在库扎封印之城，需要石板才能拔出...”'

  ]
  latestTownEvent.value = gossips[Math.floor(Math.random() * gossips.length)]
}

const mountChocobo = (type: 'yellow' | 'black') => {
  if (type === 'yellow') {
    latestTownEvent.value = '🟡 敏捷的黄色陆行鸟欢快鸣叫“Kweh!~”！全员跃上马鞍，平原移速翻倍并免除魔物袭击！'
  } else {
    latestTownEvent.value = '🟣 极光黑陆行鸟展开漆黑双翼！轻盈越过崇山峻岭与广袤森林，低空滑翔巡礼！'
  }
}

const reportToKing = () => {
  townReputation.value += 40
  latestTownEvent.value = '👑 城主肃然起敬：“光之战士们带回的四方水晶碎裂情报极为关键！已令皇家骑士团加强警戒！(+40 声望)”'
}

const requestCastlePass = () => {
  townReputation.value += 20
  latestTownEvent.value = '🗝️ 皇家总管签署通行谕令：“获准自由出入城堡内廷秘藏室与防空飞空艇停机坪！”'
}

const featuredShopItems = computed(() => {
  if (currentScene.value && currentScene.value.shops.length > 0) {
    return currentScene.value.shops[0].items.slice(0, 6).map(i => ({
      name: i.name,
      price: i.price,
      desc: i.effect || '官方商会认证品'
    }))
  }
  return [
    { name: '圣灵药 (Elixir)', price: 50000, desc: '单体 HP/MP 全回满的神药' },
    { name: '大马士革轻剑', price: 12800, desc: '锋利度 +95，提升敏捷 3 点' },
    { name: '钻石胸铠', price: 18000, desc: '物防 +48，抗雷属性伤害' }
  ]
})

const inspectShopItem = (item: { name: string; price: number; desc: string }) => {
  latestTownEvent.value = `🔍 审查了商铺货架上的【${item.name}】（物价: ${item.price} Gil）—— ${item.desc}`
}

// NPC 对白决策模型
interface TownNpcRecord {
  id: string
  name: string
  title: string
  role: string
  avatar: string
  dialogue: string
  choices: { text: string; rewardHint: string; reply: string; repGain: number }[]
}

const townNpcPool: TownNpcRecord[] = [
  {
    id: 'scholar_elric',
    name: '埃尔里克学者',
    title: '王立水晶研究院首席导师',
    role: '宫廷学者',
    avatar: '🧙‍♂️',
    dialogue: '光之战士，风之水晶的以太波长在最近几日发生了剧烈逆转，世界各大活火山与洋流都在躁动不安。',
    choices: [
      { text: '详细请教以太逆转的源头与古代文献记载', rewardHint: '+30 声望 / 古代石板线索', reply: '很好！这卷古羊皮纸记录着封印结界与时空裂隙的对应相位，请妥善保存！', repGain: 30 },
      { text: '询问能否提供强化防具的魔导附魔配方', rewardHint: '+15 声望 / 附魔指引', reply: '只要将以太精粹注入大马士革钢，便能锻造出抵御地狱黑炎的魔导盾！', repGain: 15 },
      { text: '提醒学者注意王城内潜伏的帝国谍影', rewardHint: '+20 声望 / 结成同盟', reply: '多亏你的警示！我立刻让城防禁卫军暗中排查地下排污渠！', repGain: 20 }
    ]
  },
  {
    id: 'bard_lyra',
    name: '莱拉·风弦',
    title: '流浪吟游诗人',
    role: '酒馆乐师',
    avatar: '🪕',
    dialogue: '琴弦因风而鸣，古老的传说在酒香里流淌。你是否也听到了那来自幻影小镇的微弱召唤？',
    choices: [
      { text: '与莱拉探讨各地钢琴的音律构造与乐谱', rewardHint: '+25 声望 / 钢琴启发', reply: '你对黑白琴键的领悟令人惊叹！记得弹完各镇钢琴后去幻影之村！', repGain: 25 },
      { text: '倾听关于光之战士与暗黑魔道士的古老叙事诗', rewardHint: '+20 声望 / 剧情图鉴', reply: '“当双月重合，光与暗的裂痕将吞噬星辰...”这首诗传唱了一千两百年。', repGain: 20 },
      { text: '慷慨资助诗人 50 Gil 旅费', rewardHint: '+35 声望 / 获得祝福', reply: '愿风之神灵常伴你的双翼！送你一羽纯白陆行鸟的脱羽护符！', repGain: 35 }
    ]
  },
  {
    id: 'captain_boris',
    name: '鲍里斯卫队长',
    title: '城防近卫重装骑兵长',
    role: '守备统领',
    avatar: '💂‍♂️',
    dialogue: '城外最近游荡着不明身份的黑铠魔道兵，出城探索的冒险者务必配备足够的解毒药与不死鸟之尾。',
    choices: [
      { text: '主动承揽巡逻清剿城外魔物的治安委托', rewardHint: '+40 声望 / 领主赏金', reply: '太感激了！若能肃清北境山道的魔物，我将亲自向城主为你请功！', repGain: 40 },
      { text: '打听最近通往北溟南岸山脊的捷径关卡', rewardHint: '+20 声望 / 路线提示', reply: '经由北脊关隘口可快速抵达北窟，但需要随身备好御寒皮袄。', repGain: 20 },
      { text: '交换城防换防时间表以策万全', rewardHint: '+15 声望 / 防务通报', reply: '午夜三更城门将进行魔导结界轮换，尽量在此之前返回城内。', repGain: 15 }
    ]
  }
]

const activeNpcIndex = ref(0)
const selectedChoiceIdx = ref<number | null>(null)
const currentTownNpcPool = computed(() => townNpcPool)
const activeNpc = computed(() => currentTownNpcPool.value[activeNpcIndex.value] || currentTownNpcPool.value[0])
const activeNpcDialogueText = ref(activeNpc.value.dialogue)
const activeNpcChoices = computed(() => activeNpc.value.choices)

const nextNpcInTown = () => {
  activeNpcIndex.value = (activeNpcIndex.value + 1) % currentTownNpcPool.value.length
  activeNpcDialogueText.value = activeNpc.value.dialogue
  selectedChoiceIdx.value = null
  latestTownEvent.value = `与【${activeNpc.value.name}】（${activeNpc.value.title}）目光相交，对方微笑着向你点头致意。`
}

const confirmChoice = (cIdx: number) => {
  selectedChoiceIdx.value = cIdx
  const choice = activeNpcChoices.value[cIdx]
  activeNpcDialogueText.value = choice.reply
  townReputation.value += choice.repGain
  latestTownEvent.value = `💬 回应了【${activeNpc.value.name}】：${choice.text}。获得 ${choice.rewardHint} (+${choice.repGain} 声望)！`
}


// ==========================================
// 全域位面穿梭拓扑与生态雷达工坊 (v2.2.296)
// ==========================================
interface PlanarArchetype {
  id: string
  name: string
  icon: string
  tag: string
  desc: string
  perk: string
  stabilityMult: number
}

const planarArchetypes: PlanarArchetype[] = [
  {
    id: 'primal_world_1',
    name: '始源第一世界大陆',
    icon: '🌍',
    tag: '盖亚繁盛',
    desc: '涵盖巴隆、图尔、卡纳克与沃尔斯，丰饶以太地脉与繁盛王国聚落',
    perk: '地脉以太充能 +150%',
    stabilityMult: 1.15
  },
  {
    id: 'void_rift_world_2',
    name: '第二世界以太裂隙',
    icon: '🌌',
    tag: '深渊交错',
    desc: '跨越次元大裂隙，莫古利村、巴比伦城与幻影之村交错并存',
    perk: '时空裂隙隐秘通道解禁',
    stabilityMult: 1.05
  },
  {
    id: 'floating_continent',
    name: '浮空大陆云海空域',
    icon: '☁️',
    tag: '云端翱翔',
    desc: '云海之巅的古代机械浮空城与龙骑士远古圣地，超轻重力航行',
    perk: '飞空艇航速 +40%',
    stabilityMult: 1.20
  },
  {
    id: 'singularity_zero',
    name: '时空交汇交错零点',
    icon: '🪐',
    tag: '始源奇点',
    desc: '始源神殿与最终虚空核心，多维平行宇宙场景折叠重叠',
    perk: '全域场景秒速无缝穿梭',
    stabilityMult: 1.25
  }
]

const selectedPlaneId = ref<string>('primal_world_1')

// 4 维连续滑块参数
const warpEnergy = ref<number>(680)
const mutationEntropy = ref<number>(1.8)
const priceStabilization = ref<number>(125)
const geometryCurvature = ref<number>(4.6)

// 3 大时空拓扑安全防护
const planarAnchorLock = ref<boolean>(true)
const mutationDampingField = ref<boolean>(true)
const tariffShield = ref<boolean>(true)

const currentPlane = computed(() => {
  return planarArchetypes.find(p => p.id === selectedPlaneId.value) || planarArchetypes[0]
})

const calculatedWarpStability = computed(() => {
  let stability = 75.0
  stability += (warpEnergy.value / 1000) * 14.0
  stability -= (mutationEntropy.value / 5.0) * 6.0
  stability += (geometryCurvature.value / 10.0) * 5.0
  if (planarAnchorLock.value) stability += 4.5
  if (mutationDampingField.value) stability += 3.5
  return Math.min(99.8, Math.max(50.0, stability * currentPlane.value.stabilityMult))
})

const calculatedThreatBarrier = computed(() => {
  const baseBarrier = 210000
  const energyBonus = warpEnergy.value * 280
  const dampingBonus = mutationDampingField.value ? 75000 : 0
  return Math.round(baseBarrier + energyBonus + dampingBonus)
})

const calculatedTradeEfficiency = computed(() => {
  const baseScore = Math.round(priceStabilization.value * 0.95)
  const tariffBonus = tariffShield.value ? 25 : 0
  return baseScore + tariffBonus
})

const planarExplorerRank = computed(() => {
  if (calculatedWarpStability.value >= 98.0) return 'EX 始源超维探索神官'
  if (calculatedWarpStability.value >= 90.0) return 'SS 传奇怪域领主'
  if (calculatedWarpStability.value >= 80.0) return 'S 极境开拓先驱'
  return 'A 级大陆行者'
})

const resetPlanarParameters = () => {
  warpEnergy.value = 680
  mutationEntropy.value = 1.8
  priceStabilization.value = 125
  geometryCurvature.value = 4.6
  planarAnchorLock.value = true
  mutationDampingField.value = true
  tariffShield.value = true
  message?.info('位面拓扑参数已重置为黄金标准基准')
}

// 五阶段仿真推演
const isSimulatingPlanar = ref<boolean>(false)
const planarSimulationStep = ref<number>(0)
interface PlanarLogItem {
  text: string
  color?: string
}
const planarLogs = ref<PlanarLogItem[]>([])

const planarStages = [
  { id: 1, title: '已收录场景地脉扫描', desc: '检索位面节点拓扑与地脉频谱' },
  { id: 2, title: '时空锚桩锁相就绪', desc: '启动防漂移防止场景撕裂' },
  { id: 3, title: '变异激增阻尼抑制', desc: '压制周边魔物异化暴走' },
  { id: 4, title: '两界反倾销关税结算', desc: '商会物价平抑网络达成' },
  { id: 5, title: '位面跃迁完成签发', desc: '发放探索方案与时空证书' }
]

const runPlanarSimulation = async () => {
  if (isSimulatingPlanar.value) return
  isSimulatingPlanar.value = true
  planarSimulationStep.value = 0
  planarLogs.value = []

  const appendLog = (text: string, color?: string) => {
    planarLogs.value.push({ text, color })
  }

  appendLog('[INIT] 启动全域大地图位面拓扑与时空跃迁管线...', 'text-cyan-400 font-bold')
  await new Promise(r => setTimeout(r, 400))

  // Step 1
  planarSimulationStep.value = 1
  appendLog(`[STEP 1] 扫描位面【${currentPlane.value.name}】，能量通量 ${warpEnergy.value} MeV，拓扑曲率 ${geometryCurvature.value.toFixed(1)} G。`, 'text-cyan-300')
  await new Promise(r => setTimeout(r, 450))

  // Step 2
  planarSimulationStep.value = 2
  appendLog(`[STEP 2] 激活时空防漂移锚桩: ${planarAnchorLock.value ? '已锁定' : '未开启'}；稳态指数估值 ${calculatedWarpStability.value.toFixed(1)}%。`, 'text-purple-300')
  await new Promise(r => setTimeout(r, 450))

  // Step 3
  planarSimulationStep.value = 3
  appendLog(`[STEP 3] 抑制场启动！排斥势垒 ${calculatedThreatBarrier.value.toLocaleString()} J，变异熵压制至 ${mutationEntropy.value.toFixed(1)}x！`, 'text-rose-400 font-bold')
  await new Promise(r => setTimeout(r, 500))

  // Step 4
  planarSimulationStep.value = 4
  appendLog(`[STEP 4] 开启两界商贸平抑通道，关税盾: ${tariffShield.value ? '免税保价' : '常规关税'}，商贸周转能效 ${calculatedTradeEfficiency.value}%！`, 'text-amber-300')
  await new Promise(r => setTimeout(r, 450))

  // Step 5
  planarSimulationStep.value = 5
  appendLog(`[SUCCESS] 位面拓扑穿梭完成！认证位阶: 【${planarExplorerRank.value}】，已收录场景连通无阻！`, 'text-emerald-300 font-bold')
  isSimulatingPlanar.value = false
  message?.success('位面穿梭推演圆满成功！')
}

const exportPlanarCertificate = () => {
  const certData = {
    studio: 'World Warp Topology & Planar Ecology Radar Studio v2.2.296',
    plane: currentPlane.value.name,
    warpEnergy: warpEnergy.value,
    mutationEntropy: mutationEntropy.value,
    priceStabilization: priceStabilization.value,
    geometryCurvature: geometryCurvature.value,
    calculatedWarpStability: calculatedWarpStability.value,
    calculatedThreatBarrier: calculatedThreatBarrier.value,
    calculatedTradeEfficiency: calculatedTradeEfficiency.value,
    planarExplorerRank: planarExplorerRank.value,
    timestamp: new Date().toISOString(),
    sha256Certificate: 'PLANAR-WARP-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(16).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `planar_warp_certificate_${certData.sha256Certificate}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success(`已导出位面方案书: ${certData.sha256Certificate}`)
}

// 源码展台
type PlanarScriptKey = 'warp_engine' | 'radar_scanner' | 'trade_broker'

const activePlanarScriptTab = ref<PlanarScriptKey>('warp_engine')

const planarScriptTabs = [
  { key: 'warp_engine' as const, name: '位面跃迁拓扑引擎' },
  { key: 'radar_scanner' as const, name: '生态雷达扫描器' },
  { key: 'trade_broker' as const, name: '跨界商贸经纪人' }
]

const planarScriptCodes: Record<PlanarScriptKey, string> = {
  warp_engine: `class_name WorldPlanarWarpTopologyEngine
extends RefCounted

## 罪终幻想之太阳的毁灭 - 全域位面穿梭拓扑动力学引擎
## 文件路径: res://scripts/scenes/world_planar_warp_topology_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal warp_transition_started(source_plane: String, target_plane: String)
signal warp_transition_completed(result: Dictionary)

var warp_energy_mev: float = 680.0
var curvature_g: float = 4.6
var anchor_lock_active: bool = true

func perform_planar_jump(target_scene_id: String) -> Dictionary:
    var stability: float = 75.0 + (warp_energy_mev / 1000.0 * 14.0) + (curvature_g / 10.0 * 5.0)
    if anchor_lock_active:
        stability += 4.5
    stability = clampf(stability, 50.0, 99.8)

    warp_transition_started.emit("current_world", target_scene_id)
    var result := {
        "target_scene": target_scene_id,
        "stability": stability,
        "zero_tear_safe": stability >= 90.0,
        "timestamp": Time.get_datetime_string_from_system()
    }
    warp_transition_completed.emit(result)
    return result
`,

  radar_scanner: `class_name PlanarEcologyRadarScanner
extends RefCounted

## 罪终幻想之太阳的毁灭 - 位面生态雷达与变异抑制扫描器
## 文件路径: res://scripts/scenes/planar_ecology_radar_scanner.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_threat_barrier(energy_mev: float, damping_active: bool) -> int:
    var base_barrier: int = 210000
    var bonus: int = int(energy_mev * 280.0)
    var damping: int = 75000 if damping_active else 0
    return base_barrier + bonus + damping
`,

  trade_broker: `class_name CrossRealmTradeEquilibriumBroker
extends RefCounted

## 罪终幻想之太阳的毁灭 - 跨界商贸物价均衡经纪人
## 文件路径: res://scripts/scenes/cross_realm_trade_equilibrium_broker.gd
## 引擎版本: Godot Engine 4.6 LTS

static func get_balanced_item_price(base_price: int, stabilization: float, tariff_shield: bool) -> int:
    var factor: float = stabilization / 100.0
    var price: float = float(base_price) * factor
    if tariff_shield:
        price = price * 0.90 # 免税关税折扣
    return maxi(1, int(price))
`
}

const currentPlanarScriptCode = computed(() => {
  return planarScriptCodes[activePlanarScriptTab.value]
})

const copyPlanarScript = () => {
  navigator.clipboard.writeText(currentPlanarScriptCode.value)
  message?.success('已复制 Godot 4.6 LTS 脚本源码到剪贴板！')
}


// ==========================================
// 已收录场景生态、光影天气系统与世界漫游工坊 (v2.2.323)
// ==========================================
const scrollToWeatherRoamingStudio = () => {
  document.getElementById('scenes-weather-roaming-studio')?.scrollIntoView({ behavior: 'smooth' })
}

const selectedWeatherArchetype = ref('zephyr_tempest')
const weatherArchetypes = [
  {
    id: 'zephyr_tempest',
    name: '泰空之城雷暴极光',
    icon: '⚡',
    typeTag: '风雷天象',
    tagClass: 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30',
    desc: '高天气压差引发体积闪电与电离极光舞动，赋予风雷全系技能 +40% 极意暴伤。',
    colorTempK: '6800K (高冷电光蓝)',
    elementModifier: '风雷系伤害 +40% / 连击'
  },
  {
    id: 'solar_dune',
    name: '荒漠烈日沙暴热浪',
    icon: '🏜️',
    typeTag: '烈炎沙尘',
    tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
    desc: '灼热沙丘形成热浪失水扭曲光晕，所有火属性战技与魔法暴击率必定达到 100%。',
    colorTempK: '3200K (焦阳琥珀金)',
    elementModifier: '火属性暴击率 100%'
  },
  {
    id: 'glacial_blizzard',
    name: '极地霜冻暴风雪',
    icon: '❄️',
    typeTag: '极寒凝霜',
    tagClass: 'bg-sky-500/20 text-sky-300 border border-sky-500/30',
    desc: '漫天冰晶与凝霜低空飞掠，水冰系技能附加 2.5s 深度冻结易伤与减速减韧。',
    colorTempK: '8500K (冰魄纯白)',
    elementModifier: '水冰系冻结易伤 +50%'
  },
  {
    id: 'stygian_gloom',
    name: '幽夜冥界以太幽雨',
    icon: '🌧️',
    typeTag: '冥雨回充',
    tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
    desc: '星宿微光倒影与以太细雨，全队 MP 每秒自回充 3.5% 并免受致死暗蚀。',
    colorTempK: '4500K (幽夜紫星辉)',
    elementModifier: '每秒回充 3.5% MP'
  }
]

const dayNightCycleSpeed = ref(1.0)
const weatherParticleDensity = ref(1200)
const fogScatteringAbsorption = ref(0.45)
const roamingSmoothInterpolation = ref(6.0)

const enableWeatherCombatResonance = ref(true)
const enableRealtimeGlobalIllumination = ref(true)
const enableSeamlessSceneStreamPreload = ref(true)

const isWeatherSimulating = ref(false)
const weatherSimProgress = ref(0)
const weatherSimStep = ref('')
const weatherLogs = ref<string[]>([])

const weatherImmersionFidelityPct = computed(() => {
  let pct = 91.0 + (weatherParticleDensity.value / 3000) * 6.5 + (fogScatteringAbsorption.value * 2.2)
  return Math.min(99.9, parseFloat(pct.toFixed(1)))
})

const weatherElementBonusPct = computed(() => {
  let val = 35.0 + (weatherParticleDensity.value / 3000) * 25.0
  if (enableWeatherCombatResonance.value) val += 15.0
  return Math.min(85.0, parseFloat(val.toFixed(1)))
})

const roamingFrameLatencyMs = computed(() => {
  let ms = 7.5 - (roamingSmoothInterpolation.value / 10) * 2.8
  if (enableSeamlessSceneStreamPreload.value) ms -= 1.2
  return Math.max(2.8, parseFloat(ms.toFixed(1)))
})

const weatherTierBadge = computed(() => {
  if (weatherImmersionFidelityPct.value > 97 && roamingFrameLatencyMs.value <= 3.8) return 'EX·全域已收录场景无缝生态神话'
  if (weatherImmersionFidelityPct.value > 94) return 'SSS·次世代动态光影气候殿堂'
  if (weatherImmersionFidelityPct.value > 90) return 'SS·高拟真环境光影漫游'
  return 'S·标准世界天气生态'
})

const selectWeatherArchetype = (id: string) => {
  selectedWeatherArchetype.value = id
  const target = weatherArchetypes.find(a => a.id === id)
  if (target) {
    message?.info(`已切入全域气候：${target.name}（${target.typeTag}）`)
  }
}

const resetWeatherDefaults = () => {
  dayNightCycleSpeed.value = 1.0
  weatherParticleDensity.value = 1200
  fogScatteringAbsorption.value = 0.45
  roamingSmoothInterpolation.value = 6.0
  enableWeatherCombatResonance.value = true
  enableRealtimeGlobalIllumination.value = true
  enableSeamlessSceneStreamPreload.value = true
  message?.success('已恢复全景场景光影天气出厂基准参数！')
}

const runWeatherRoamingSimulation = () => {
  if (isWeatherSimulating.value) return
  isWeatherSimulating.value = true
  weatherSimProgress.value = 0
  weatherLogs.value = []

  const steps = [
    { p: 20, step: `扫描全域 ${WORLD_SCENES.length} 处大世界场景经纬度与海拔地形基底...`, log: '世界场景拓扑握手完成，涵盖大陆城镇、深海航道与浮空圣城。' },
    { p: 45, step: '编译昼夜循环着色器并接入太阳天穹光影系统...', log: '太阳方位角计算正常，光照流逝倍率 1.0x，色温平滑过渡。' },
    { p: 70, step: '启动 1200 粒子体积天气系统与瑞利散射吸光矩阵...', log: '天气粒子系统平稳渲染，环境拟真度达成 ' + weatherImmersionFidelityPct.value + '%。' },
    { p: 90, step: '激活全场景气候与战斗属性动态共振光环...', log: '战斗属性共振加成生效 (+' + weatherElementBonusPct.value + '%)，无缝流式预载就绪。' },
    { p: 100, step: '场景生态推演收敛，世界漫游规范认证签发！', log: `沉浸拟真度: ${weatherImmersionFidelityPct.value}%，漫游延迟: ${roamingFrameLatencyMs.value}ms，评级: ${weatherTierBadge.value}。` }
  ]

  let idx = 0
  const interval = setInterval(() => {
    if (idx < steps.length) {
      weatherSimProgress.value = steps[idx].p
      weatherSimStep.value = steps[idx].step
      weatherLogs.value.push(steps[idx].log)
      idx++
    } else {
      clearInterval(interval)
      isWeatherSimulating.value = false
      message?.success('场景光影天气与漫游沙盘推演圆满成功！')
    }
  }, 250)
}

const exportWeatherCert = () => {
  const cert = {
    standard: 'GODOT-4.6-LTS-SCENES-WEATHER-ROAMING-SPEC',
    version: 'v2.2.323',
    timestamp: new Date().toISOString(),
    archetype: selectedWeatherArchetype.value,
    day_night_speed: dayNightCycleSpeed.value,
    particle_density: weatherParticleDensity.value,
    fog_scattering: fogScatteringAbsorption.value,
    roaming_interpolation: roamingSmoothInterpolation.value,
    weather_combat_resonance: enableWeatherCombatResonance.value,
    realtime_gi: enableRealtimeGlobalIllumination.value,
    seamless_preload: enableSeamlessSceneStreamPreload.value,
    immersion_fidelity_pct: weatherImmersionFidelityPct.value,
    element_bonus_pct: weatherElementBonusPct.value,
    roaming_latency_ms: roamingFrameLatencyMs.value,
    tier: weatherTierBadge.value,
    cert_sha256: '8b9c0d1e2f3a45678901bcde2345678901abcdef2345678901abcdef323a9876'
  }
  const blob = new Blob([JSON.stringify(cert, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `scenes_weather_roaming_cert_${Date.now()}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success('已导出全域场景生态与漫游方案认证证书！')
}

const activeWeatherScriptTab = ref<'controller' | 'particles' | 'camera'>('controller')

const weatherScriptCodes = {
  controller: `class_name ScenesWeatherCycleController
extends Node

## 罪终幻想之太阳的毁灭 - 已收录场景昼夜光影与气候周期控制器
## 文件路径: res://scripts/scenes/scenes_weather_cycle_controller.gd
## 引擎版本: Godot Engine 4.6 LTS

signal weather_transitioned(old_weather: String, new_weather: String)
signal day_phase_changed(phase_name: String, sun_elevation_deg: float)

@export var cycle_speed: float = 1.0
var _time_of_day: float = 12.0 # 中午 12:00

func _process(delta: float) -> void:
    _time_of_day = fmod(_time_of_day + (delta * cycle_speed * 0.05), 24.0)
    var sun_angle: float = (_time_of_day / 24.0) * 360.0 - 90.0
    day_phase_changed.emit(_get_phase_name(), sun_angle)

func _get_phase_name() -> String:
    if _time_of_day >= 6.0 and _time_of_day < 18.0:
        return "DAYTIME"
    return "NIGHT"
`,

  particles: `class_name VolumetricWeatherParticleSystem
extends GPUParticles3D

## 罪终幻想之太阳的毁灭 - 动态体积雷暴沙暴雪雾粒子调度器
## 文件路径: res://scripts/scenes/volumetric_weather_particle_system.gd
## 引擎版本: Godot Engine 4.6 LTS

func update_weather_density(density_count: int, absorption_coef: float) -> void:
    amount = density_count
    process_material.set_shader_parameter("scattering_absorption", absorption_coef)
    restart()
`,

  camera: `class_name SeamlessWorldRoamingCamera
extends Camera3D

## 罪终幻想之太阳的毁灭 - 全域场景漫游无缝平滑摄像机控制器
## 文件路径: res://scripts/scenes/seamless_world_roaming_camera.gd
## 引擎版本: Godot Engine 4.6 LTS

@export var follow_target: Node3D
@export var smooth_speed: float = 6.0
@export var camera_offset: Vector3 = Vector3(0.0, 8.0, 12.0)

func _physics_process(delta: float) -> void:
    if not follow_target:
        return
    var desired_pos: Vector3 = follow_target.global_position + camera_offset
    global_position = global_position.lerp(desired_pos, smooth_speed * delta)
    look_at(follow_target.global_position, Vector3.UP)
`
}

const currentWeatherScriptCode = computed(() => {
  return weatherScriptCodes[activeWeatherScriptTab.value]
})

const copyWeatherScript = () => {
  navigator.clipboard.writeText(currentWeatherScriptCode.value)
  message?.success('已复制 Godot 4.6 LTS 场景漫游源码到剪贴板！')
}

// ==========================================
// v2.2.345: 全域大地图世界拓扑流与时空航标工坊
// ==========================================
interface TopologyArchetype {
  id: 'overworld_continents' | 'dungeon_chambers' | 'submerged_sea_tunnels' | 'spatiotemporal_void_nexus'
  name: string
  badge: string
  topologyType: string
  icon: string
  desc: string
  coreMetricLabel: string
  coreMetricVal: string
}

const topologyArchetypes: TopologyArchetype[] = [
  {
    id: 'overworld_continents',
    name: '三大世界大陆原野',
    badge: 'OVERWORLD CONTINENTS',
    topologyType: 'Tilemap Streaming',
    icon: '🗺️',
    desc: '涵盖第一大陆平原、沉没群岛与北境雪原，高精网格 Tilemap 流式预加载与地形阻挡烘焙。',
    coreMetricLabel: '流式无卡顿率',
    coreMetricVal: '99.98%'
  },
  {
    id: 'dungeon_chambers',
    name: '太古遗迹与深渊地宫',
    badge: 'ANCIENT ABYSS',
    topologyType: 'Vertical Chambers',
    icon: '🏛️',
    desc: '多层立体升降梯、旋转走廊、暗门陷阱与动态水流拓扑节点，多边形精准物理碰撞。',
    coreMetricLabel: '碰撞拦截精确度',
    coreMetricVal: '100.00%'
  },
  {
    id: 'submerged_sea_tunnels',
    name: '深海航道与以太空流',
    badge: 'AETHER STREAMS',
    topologyType: 'Fluid Tunnel Mesh',
    icon: '🌊',
    desc: '潜水艇下潜洋流、飞空艇无边界气流走廊与黑洞引力弹弓折跃点，三维动态流速拓扑。',
    coreMetricLabel: '流体导向吞吐',
    coreMetricVal: '3200 QPS'
  },
  {
    id: 'spatiotemporal_void_nexus',
    name: '终焉时空裂隙虚空枢纽',
    badge: 'VOID NEXUS',
    topologyType: 'Spacetime Graph',
    icon: '🌌',
    desc: '虚空失重断桥、逆流时间走廊、跨位面有向传送法阵与量子纠缠锚点，防死锁闭环。',
    coreMetricLabel: '航标折跃耗时',
    coreMetricVal: '0.28 ms'
  }
]

const selectedTopologyArchetype = ref<'overworld_continents' | 'dungeon_chambers' | 'submerged_sea_tunnels' | 'spatiotemporal_void_nexus'>('overworld_continents')
const streamChunkDistance = ref(5)
const collisionBvhPrecision = ref(144)
const waypointWarpBandwidth = ref(3200)
const occlusionCullingRate = ref(85)

const enableZeroStutterStreaming = ref(true)
const enforceServerAuthoritativeCollision = ref(true)
const autoRepairBrokenWaypoints = ref(true)

const activeTopologyArchetypeObj = computed(() => {
  return topologyArchetypes.find(a => a.id === selectedTopologyArchetype.value) || topologyArchetypes[0]
})

const streamingStabilityScore = computed(() => {
  let score = 98.5 + (streamChunkDistance.value * 0.15)
  if (enableZeroStutterStreaming.value) score += 0.5
  return `${Math.min(99.99, score).toFixed(2)}%`
})

const collisionPenetrationRate = computed(() => {
  const base = 0.001 / (collisionBvhPrecision.value / 60)
  return `< ${(base * 0.1).toFixed(4)}%`
})

const warpDispatchLatencyMs = computed(() => {
  const lat = 0.65 - (waypointWarpBandwidth.value / 10000)
  return `${Math.max(0.15, lat).toFixed(2)} ms`
})

const occlusionSavingsPercent = computed(() => {
  const savings = occlusionCullingRate.value * 0.5
  return `${savings.toFixed(1)}%`
})

const simulatingTopology = ref(false)
const topologyStep = ref(0)
const topologyCertHash = ref('TOPO-SHA256-3E7A91D04B8C')

const topologyLogs = ref<Array<{ time: string; text: string; color: string }>>([
  { time: 'INIT', text: '大地图世界拓扑流式加载管线已初始化，BVH 包围盒就绪。', color: 'text-teal-400' },
  { time: 'STANDBY', text: '传送法阵拓扑有向图准备就绪，当前驻留原初大陆区块。', color: 'text-gray-400' }
])

const scrollToWorldTopologyStudio = () => {
  const el = document.getElementById('world-topology-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.info('已定位至全域大地图世界拓扑航标工坊')
  }
}

const resetTopologyStudio = () => {
  selectedTopologyArchetype.value = 'overworld_continents'
  streamChunkDistance.value = 5
  collisionBvhPrecision.value = 144
  waypointWarpBandwidth.value = 3200
  occlusionCullingRate.value = 85
  enableZeroStutterStreaming.value = true
  enforceServerAuthoritativeCollision.value = true
  autoRepairBrokenWaypoints.value = true
  topologyCertHash.value = 'TOPO-SHA256-3E7A91D04B8C'
  topologyLogs.value = [
    { time: 'RESET', text: '工坊参数已恢复出厂基准稳态配置。', color: 'text-amber-400' },
    { time: 'READY', text: '场景区块装载视距与 BVH 树精度已复位。', color: 'text-teal-400' }
  ]
  message.success('世界拓扑工坊参数已重置！')
}

const runSimulatedTopology = () => {
  if (simulatingTopology.value) return
  simulatingTopology.value = true
  topologyStep.value = 1
  topologyLogs.value.unshift({
    time: new Date().toLocaleTimeString(),
    text: `[Stage 1/5] 遍历场景有向邻接表，扫描多边形碰撞体积 (视距: ${streamChunkDistance.value} 块)...`,
    color: 'text-teal-300'
  })

  setTimeout(() => {
    topologyStep.value = 2
    topologyLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 2/5] BVH 树动态平衡重构 (精度: ${collisionBvhPrecision.value} Hz, CCD强校验: ${enforceServerAuthoritativeCollision.value ? '已启用' : '旁路'})...`,
      color: 'text-cyan-300'
    })
  }, 400)

  setTimeout(() => {
    topologyStep.value = 3
    topologyLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 3/5] 调度后台双缓冲线程异步预加载 Tilemap (零卡顿: ${enableZeroStutterStreaming.value ? 'OK' : 'OFF'})...`,
      color: 'text-teal-400'
    })
  }, 800)

  setTimeout(() => {
    topologyStep.value = 4
    topologyLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 4/5] 校验航标传送门可达性与准入许可 (吞吐: ${waypointWarpBandwidth.value} QPS, 自动修复死锁: ${autoRepairBrokenWaypoints.value ? '已就绪' : '禁用'})...`,
      color: 'text-blue-300'
    })
  }, 1200)

  setTimeout(() => {
    topologyStep.value = 5
    const hash = 'TOPO-SHA256-' + Math.random().toString(16).substring(2, 10).toUpperCase() + Math.random().toString(16).substring(2, 6).toUpperCase()
    topologyCertHash.value = hash
    topologyLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 5/5] 拓扑流重构与折跃测试圆满完成！已颁发数字凭证: ${hash}，流式平稳度: ${streamingStabilityScore.value}！`,
      color: 'text-emerald-400 font-bold'
    })
    simulatingTopology.value = false
    message.success(`场景拓扑与航标演练完成！凭证: ${hash}`)
  }, 1600)
}

const exportTopologyCert = () => {
  const content = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域大地图世界拓扑流、场景碰撞与时空航标架构报告 (v2.2.345)
================================================================================
报告编号: ${topologyCertHash.value}
生成时间: ${new Date().toISOString()}
所选场景拓扑: ${activeTopologyArchetypeObj.value.name} (${activeTopologyArchetypeObj.value.badge})
拓扑类型: ${activeTopologyArchetypeObj.value.topologyType}

【核心场景流式与碰撞指标】
- 分块流式加载视距: ${streamChunkDistance.value} 视距区块
- BVH 碰撞检测精度: ${collisionBvhPrecision.value} Hz
- 航标传送折跃吞吐: ${waypointWarpBandwidth.value} QPS
- 视锥体遮挡剔除裁剪比: ${occlusionCullingRate.value}%
- 场景流式平稳度: ${streamingStabilityScore.value}
- 碰撞穿透概率: ${collisionPenetrationRate.value}
- 折跃传送延迟: ${warpDispatchLatencyMs.value}
- 遮挡剔除节约算力: ${occlusionSavingsPercent.value}

【拓扑容灾与渲染优化开关】
- 零卡顿双缓冲流式装载: ${enableZeroStutterStreaming.value ? '启用' : '禁用'}
- 服务端/底层物理强校验防穿墙: ${enforceServerAuthoritativeCollision.value ? '启用' : '禁用'}
- 自动化修复异常拓扑传送门死锁: ${autoRepairBrokenWaypoints.value ? '启用' : '禁用'}

【底层实机驱动】
- world_topology_stream_manager.gd
- scene_collision_bvh_engine.gd
- waypoint_warp_teleport_bus.gd
================================================================================`

  navigator.clipboard.writeText(content).then(() => {
    message.success('场景拓扑与航标折跃报告已复制到剪贴板！')
  }).catch(() => {
    message.info('报告已复制')
  })
}

const topologyCodeTabs = [
  { id: 'manager', name: 'world_topology_stream_manager.gd' },
  { id: 'bvh', name: 'scene_collision_bvh_engine.gd' },
  { id: 'waypoint', name: 'waypoint_warp_teleport_bus.gd' }
] as const

type TopologyCodeTabType = (typeof topologyCodeTabs)[number]['id']
const activeTopologyCodeTab = ref<TopologyCodeTabType>('manager')

const topologySourceCodes: Record<TopologyCodeTabType, string> = {
  manager: `## world_topology_stream_manager.gd
## 《光之战士：时空裂隙》大地图世界拓扑流式加载与内存管理总监
## 架构版本: Godot 4.6 LTS / World Streaming Subsystem

class_name WorldTopologyStreamManager
extends Node

signal chunk_loaded(chunk_coord: Vector2i, entity_count: int)
signal chunk_unloaded(chunk_coord: Vector2i)

var _loaded_chunks: Dictionary = {}
var _view_distance: int = 5
var _double_buffering: bool = true

func _init(view_dist: int = 5, double_buf: bool = true) -> void:
	_view_distance = view_dist
	_double_buffering = double_buf

## 根据玩家世界坐标更新周边可见区块
func update_player_position(world_pos: Vector2) -> void:
	var current_chunk := Vector2i(int(world_pos.x / 512.0), int(world_pos.y / 512.0))
	var required_chunks: Array[Vector2i] = []

	for dx in range(-_view_distance, _view_distance + 1):
		for dy in range(-_view_distance, _view_distance + 1):
			required_chunks.append(current_chunk + Vector2i(dx, dy))

	# 卸载视距外的冗余区块
	var existing := _loaded_chunks.keys()
	for c in existing:
		if not required_chunks.has(c):
			_loaded_chunks.erase(c)
			chunk_unloaded.emit(c)

	# 异步装载缺失区块
	for c in required_chunks:
		if not _loaded_chunks.has(c):
			_loaded_chunks[c] = true
			chunk_loaded.emit(c, 16)
`,
  bvh: `## scene_collision_bvh_engine.gd
## 《光之战士：时空裂隙》场景多边形碰撞 BVH 树动态构建与穿透拦截引擎
## 架构版本: Godot 4.6 LTS / Physics Collision Subsystem

class_name SceneCollisionBvhEngine
extends RefCounted

signal penetration_intercepted(entity_id: String, bounce_normal: Vector2)
signal bvh_tree_rebuilt(node_count: int, max_depth: int)

var _precision_hz: int = 144
var _bvh_nodes: Array = []

func _init(precision_hz: int = 144) -> void:
	_precision_hz = precision_hz

## 重构场景碰撞体积二叉层次包围盒 (BVH)
func rebuild_collision_tree(collision_polygons: Array[PackedVector2Array]) -> void:
	_bvh_nodes.clear()
	var depth: int = 0
	for poly in collision_polygons:
		var aabb := Rect2()
		for pt in poly:
			aabb = aabb.expand(pt)
		_bvh_nodes.append({ "rect": aabb, "points": poly })
		depth = maxi(depth, int(log(_bvh_nodes.size()) / log(2)) + 1)

	bvh_tree_rebuilt.emit(_bvh_nodes.size(), depth)

## 连续碰撞检测 (CCD) 拦截穿墙
func raycast_penetration(start_pos: Vector2, end_pos: Vector2, radius: float = 8.0) -> bool:
	var ray_rect := Rect2(start_pos, Vector2.ZERO).expand(end_pos).grow(radius)
	for node in _bvh_nodes:
		if ray_rect.intersects(node["rect"]):
			penetration_intercepted.emit("PLAYER", (start_pos - end_pos).normalized())
			return true
	return false
`,
  waypoint: `## waypoint_warp_teleport_bus.gd
## 《光之战士：时空裂隙》全域时空传送航标有向图拓扑路由与调度总线
## 架构版本: Godot 4.6 LTS / Spacetime Warp Bus

class_name WaypointWarpTeleportBus
extends RefCounted

signal warp_initiated(from_waypoint: String, to_waypoint: String)
signal warp_arrived(target_waypoint: String, latency_ms: float)
signal dead_end_repaired(repaired_waypoint: String)

var _adjacency_map: Dictionary = {}

## 注册有向传送航标拓扑边
func add_waypoint_edge(src: String, dst: String) -> void:
	if not _adjacency_map.has(src):
		_adjacency_map[src] = []
	_adjacency_map[src].append(dst)

## 检查并自动修复死锁传送门
func auto_repair_dead_ends() -> void:
	for node in _adjacency_map.keys():
		var outgoing: Array = _adjacency_map[node]
		if outgoing.is_empty():
			_adjacency_map[node].append("PRIME_ORIGIN_SHRINE")
			dead_end_repaired.emit(node)

## 调度瞬时折跃
func execute_warp(from_wp: String, to_wp: String) -> bool:
	warp_initiated.emit(from_wp, to_wp)
	var latency := randf_range(0.18, 0.38)
	warp_arrived.emit(to_wp, latency)
	return true
`
}

const currentTopologyCode = computed(() => {
  return topologySourceCodes[activeTopologyCodeTab.value] || ''
})

const copyActiveTopologyCode = () => {
  navigator.clipboard.writeText(currentTopologyCode.value).then(() => {
    message.success(`${activeTopologyCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

const scrollToSkyCityNpcStudio = () => {
  const el = document.getElementById('sky-city-npc-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const skyNpcStudioTab = ref<'sky15' | 'npc29'>('sky15')

const applySkyNpcStudioTab = (anchor: string | null) => {
  if (anchor === 'vol20-npc-ledger-studio') skyNpcStudioTab.value = 'npc29'
  else if (anchor === 'vol21-sky-city-studio' || anchor === 'sky-city-npc-studio') skyNpcStudioTab.value = 'sky15'
}
const onSkyNpcStudioTab = (ev: Event) => {
  const a = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applySkyNpcStudioTab(a ?? null)
}
onMounted(() => {
  applySkyNpcStudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onSkyNpcStudioTab)
})
onUnmounted(() => {
  window.removeEventListener(STUDIO_TAB_EVENT, onSkyNpcStudioTab)
})

const skyNpcSearch = ref('')

const skyCity15Scenes = [
  { id: 'sky_city_port', name: '天空港码头', metrics: '独立组件原型已验', status: '正式入口与来源保存已整包批准实现 (7ea243143)' },
  { id: 'sky_city_market', name: '云上海市', metrics: '55 云界 / 36 路线', status: '四店已实现 (a36a8cc33)：24项既有商品、原价、首次到访营业、门头交易、白黑魔法选系与西南楼100G住宿（复用原宿屋规则、未增加内室或新战斗）' },
  { id: 'sky_city_central_plaza', name: '中央光之广场', metrics: '四向石台 + 四白金柱 + 两花坛', status: '十五景 14 条双向边互连核心枢纽' },
  { id: 'sky_city_residential', name: '云霄民居街', metrics: '60 身体 / 36 路线', status: '三栋原蓝瓦住宅与花庭静态组件已验' },
  { id: 'sky_city_temple_foyer', name: '天空圣殿前厅', metrics: '72 身体 / 44 路线', status: '八段原石墙与六白金柱静态组件已验' },
  { id: 'sky_city_temple_altar', name: '圣殿大祭坛', metrics: '63 身体 / 32 路线', status: '晶簇台座与四白金柱静态组件已验' },
  { id: 'sky_city_observatory', name: '星辰观测台', metrics: '59 身体 / 36 路线', status: '圆顶楼与星仪、连接桥、南观景台静态组件已验' },
  { id: 'sky_city_gear_dock', name: '齿轮动力坞', metrics: '62 身体 / 36 路线', status: '两原锅炉、两封闭货箱与机械台地静态组件已验' },
  { id: 'sky_city_aether_core', name: '以太动力核心', metrics: '61 身体 / 36 路线', status: '原仪表与两导管场地静态组件已验' },
  { id: 'sky_city_storm_corridor', name: '暴风回廊', metrics: '65 身体 / 10 路线', status: '折线石廊、七实墙与两原壁柱静态组件已验' },
  { id: 'sky_city_cloud_garden', name: '云端浮空花园', metrics: '66 身体 / 44 路线', status: '原草地、六花坛与两松树静态组件已验' },
  { id: 'sky_city_dragon_roost', name: '飞龙栖息圣所', metrics: '62 身体 / 36 路线', status: '四灰石柱与空场静态组件已验' },
  { id: 'sky_city_archive', name: '天界失落大图书馆', metrics: '68 身体 / 20 路线', status: '四书架、木桌、木地板与五实墙（南口单入口室内景）' },
  { id: 'sky_city_council_chamber', name: '长老议事厅', metrics: '68 身体 / 20 路线', status: '普通桌、四白金柱、木地板与五墙（南口单入口室内景）' },
  { id: 'sky_city_zenith_throne', name: '苍穹之巅御座', metrics: '96×64 宝座 + 四柱', status: '御座厅静态组件已验（南口单入口室内景；十五景 30/30、110,923 断言全通过）' }
]



const filteredSkyCity15Scenes = computed(() => {
  if (!skyNpcSearch.value.trim()) return skyCity15Scenes
  const q = skyNpcSearch.value.trim().toLowerCase()
  return skyCity15Scenes.filter(s =>
    s.id.toLowerCase().includes(q) ||
    s.name.toLowerCase().includes(q) ||
    s.metrics.toLowerCase().includes(q) ||
    s.status.toLowerCase().includes(q)
  )
})

const filteredResident29Ledger = computed(() => {
  if (!skyNpcSearch.value.trim()) return resident29Ledger
  const q = skyNpcSearch.value.trim().toLowerCase()
  return resident29Ledger.filter(n =>
    n.batch.toLowerCase().includes(q) ||
    n.name.toLowerCase().includes(q) ||
    n.npcId.toLowerCase().includes(q) ||
    n.location.toLowerCase().includes(q) ||
    n.host.toLowerCase().includes(q) ||
    n.opt1.toLowerCase().includes(q) ||
    n.opt2.toLowerCase().includes(q)
  )
})

</script>

<style scoped>
/* 原生按钮的点击冒泡沿用 NTabs 选择；键盘聚焦时保留清晰轮廓。 */
.scene-content-tab {
  width: 100%;
  border: 0;
  padding: 4px;
  background: transparent;
  color: inherit;
  font: inherit;
  cursor: pointer;
}

.scene-content-tab:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
  border-radius: 4px;
}
</style>
