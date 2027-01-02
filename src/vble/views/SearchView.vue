<template>
  <div class="search-page p-3 sm:p-6 max-w-7xl mx-auto space-y-8 text-gray-200">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/80 via-slate-900/90 to-cyan-950/80 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.18)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">
              VBLE Holographic Omni-Search, Cross-Module Inverted Index & Semantic Warp Studio v2.2.344
            </span>
            <span class="text-xs text-gray-400 leading-snug">全域全字段多维检索、分词倒排索引与高维语义穿梭工坊</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">🔍</span>
            <span class="min-w-0">全域数据库索引：高维语义穿梭与全局搜索引擎工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            支持对魔物首领、秘境地宫、神兵装备、全职业矩阵、英雄角色、召唤兽契约、载具、支线、调合配方与天体星阵的全字段模糊即时搜索、跨模块因果多跳图谱与超空间路由折跃。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="primary"
            size="medium"
            round
            class="shadow-md font-bold text-black bg-gradient-to-r from-teal-400 to-cyan-400 hover:from-teal-300 hover:to-cyan-300"
            @click="scrollToSemanticWarpStudio"
          >
            <template #icon><span>🚀</span></template>
            高维语义穿梭工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToOmniRecallStudio"
          >
            <template #icon><span>⚡</span></template>
            分词索引工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToStudio"
          >
            <template #icon><span>🕸️</span></template>
            关联图谱沙盘
          </n-button>
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              返回游戏首页
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 搜索输入框与热门热搜词 -->
    <div class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
      <div class="max-w-3xl mx-auto space-y-3">
        <n-input
          v-model:value="keyword"
          :input-props="{ id: 'vble-global-search', name: 'q', 'aria-label': '全域数据库搜索' }"
          placeholder="输入任意怪物名、技能名、地宫名、职业名、装备或机制关键词 (如: 奥丁、欧米茄、粉色尾巴、巨人之药)..."
          size="large"
          round
          clearable
          class="global-search-input shadow-xl text-base"
        >
          <template #prefix>🔍</template>
        </n-input>

        <!-- 热门关键词快速填入 -->
        <div role="group" aria-label="热门搜索推荐" class="flex flex-wrap items-center justify-center gap-2 text-xs">
          <span class="text-gray-400 font-medium">🔥 热门搜索推荐:</span>
          <button
            v-for="hot in hotKeywords"
            :key="hot"
            type="button"
            class="search-chip-btn px-3 py-1.5 sm:px-2.5 sm:py-1 rounded-full bg-slate-800 text-gray-300 border border-slate-700 hover:border-cyan-400 hover:text-cyan-300 transition-all cursor-pointer text-xs"
            @click="keyword = hot"
          >
            {{ hot }}
          </button>
        </div>
      </div>
    </div>

    <!-- 分类过滤与统计导航 -->
    <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-wrap gap-2 items-center justify-between">
      <div role="group" aria-label="按分类筛选搜索结果" class="flex flex-wrap items-center gap-1.5">
        <button
          v-for="cat in filterCategories"
          :key="cat.id"
          type="button"
          :aria-pressed="selectedCategory === cat.id"
          class="search-cat-btn px-3 py-2 sm:py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1 cursor-pointer"
          :class="selectedCategory === cat.id ? 'bg-cyan-600 text-white shadow-md' : 'bg-slate-800 text-gray-300 hover:text-white'"
          @click="selectedCategory = cat.id"
        >
          <span>{{ cat.icon }}</span>
          <span>{{ cat.name }}</span>
          <span class="text-[10px] opacity-75 font-mono">({{ getCategoryCount(cat.id) }})</span>
        </button>
      </div>

      <div role="status" aria-live="polite" class="text-xs text-gray-400 font-mono">
        全景匹配 <strong class="text-cyan-400 font-bold text-sm">{{ filteredResults.length }}</strong> 条档案
        <span v-if="filteredResults.length > pageSize" class="ml-1 text-gray-500">
          （当前显示第 {{ pageStartIndex }}–{{ pageEndIndex }} 条）
        </span>
      </div>
    </div>

    <!-- 搜索结果网格列表 -->
    <div v-if="filteredResults.length > 0" class="space-y-4">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <article
        v-for="res in paginatedResults"
        :key="res.key"
        class="p-5 rounded-xl bg-[#0f1422]/90 border border-slate-800 transition-all duration-300 hover:border-cyan-400/50 hover:shadow-[0_0_20px_rgba(6,182,212,0.15)] flex flex-col justify-between cursor-pointer group"
        @click="openItem(res)"
      >
        <div class="space-y-3">
          <div class="flex items-start justify-between gap-2">
            <div class="flex items-center gap-2 min-w-0">
              <span class="text-2xl shrink-0" aria-hidden="true">{{ res.icon }}</span>
              <div class="min-w-0">
                <h3 class="text-base font-bold text-gray-100 group-hover:text-cyan-300 transition-colors break-words">
                  <template v-for="(seg, sIdx) in highlightParts(res.name)" :key="sIdx">
                    <mark v-if="seg.match" class="search-hit-mark">{{ seg.text }}</mark>
                    <template v-else>{{ seg.text }}</template>
                  </template>
                </h3>
                <span class="text-[11px] text-gray-400 font-mono break-all">{{ res.sourcePath }}</span>
              </div>
            </div>
            <n-tag size="tiny" :type="res.tagType" class="shrink-0">{{ res.categoryName }}</n-tag>
          </div>

          <p class="text-xs text-gray-300 line-clamp-3 leading-relaxed">
            <template v-for="(seg, sIdx) in highlightParts(res.desc)" :key="sIdx">
              <mark v-if="seg.match" class="search-hit-mark">{{ seg.text }}</mark>
              <template v-else>{{ seg.text }}</template>
            </template>
          </p>

          <div v-if="res.extra" class="p-2 rounded bg-slate-950/70 border border-slate-850 text-amber-300/90 font-mono text-xs break-words">
            {{ res.extra }}
          </div>
        </div>

        <div class="mt-3 pt-3 border-t border-slate-800/80 flex flex-wrap items-center justify-between gap-x-3 gap-y-1 text-[11px] text-gray-500">
          <span class="min-w-0 break-all">标识: {{ res.key }}</span>
          <span class="flex flex-wrap items-center gap-2 shrink-0">
            <button
              type="button"
              class="search-detail-btn text-cyan-400 font-medium hover:underline group-hover:underline px-1.5 py-0.5 rounded cursor-pointer bg-transparent border-0"
              :aria-label="`展开详情：${res.name}`"
              @click.stop="openItem(res)"
            >
              展开详情 ➔
            </button>
            <router-link
              v-if="res.sourcePath"
              :to="res.sourcePath"
              class="text-cyan-300/90 hover:text-cyan-200 hover:bg-cyan-500/10 px-1.5 py-0.5 rounded font-semibold"
              :aria-label="`打开独立档案：${res.name}`"
              @click.stop
            >
              独立档案 →
            </router-link>
          </span>
        </div>
      </article>
      </div>

      <div v-if="filteredResults.length > pageSize" v-search-pagination role="navigation" aria-label="搜索结果分页" class="search-pagination flex justify-center pt-2">
        <n-pagination
          v-model:page="currentPage"
          :item-count="filteredResults.length"
          :page-size="pageSize"
          :page-slot="7"
          size="medium"
        />
      </div>
    </div>

    <!-- 无结果提示 -->
    <div v-else-if="keyword.trim()" role="status" class="search-empty-state text-center py-16 p-8 rounded-2xl bg-slate-900/60 border border-slate-800 space-y-3">
      <div class="text-4xl" aria-hidden="true">🔭</div>
      <div v-if="selectedCategory !== 'all' && allIndexedResults.length > 0" class="text-base font-bold text-gray-300">
        当前分类下未检索到 “{{ keyword }}”，但全部分类中共有 {{ allIndexedResults.length }} 条匹配
      </div>
      <div v-else class="text-base font-bold text-gray-300">未检索到与 “{{ keyword }}” 相关的档案内容</div>
      <p class="text-xs text-gray-500 max-w-md mx-auto leading-relaxed">
        {{ selectedCategory !== 'all' && allIndexedResults.length > 0
          ? '你可以直接切换到「全部分类」查看全部匹配条目，或重置检索条件重新搜索。'
          : '请尝试简化搜索词或选用上方热门词汇。本引擎已支持魔物、地城、神装、职业、角色、召唤兽、载具、支线与调合全域跨表搜索。' }}
      </p>
      <div class="flex flex-wrap justify-center gap-3 pt-2">
        <button
          v-if="selectedCategory !== 'all' && allIndexedResults.length > 0"
          type="button"
          class="px-3.5 py-2 sm:py-1.5 rounded-lg text-xs font-semibold border border-cyan-500/60 bg-cyan-600 text-white hover:bg-cyan-500 cursor-pointer"
          @click="selectedCategory = 'all'"
        >查看全部分类 ({{ allIndexedResults.length }} 条)</button>
        <button
          type="button"
          class="search-reset-filter px-3.5 py-2 sm:py-1.5 rounded-lg text-xs font-semibold border border-slate-600 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
          @click="resetSearchFilters"
        >重置检索</button>
      </div>
    </div>

    <!-- 初始引导 -->
    <div v-else class="text-center py-12 p-8 rounded-2xl bg-slate-900/40 border border-slate-800/60 space-y-2">
      <div class="text-3xl">💡</div>
      <div class="text-sm font-semibold text-gray-300">请输入关键字开启全景检索</div>
      <p class="text-xs text-gray-500">已建立全域子系统核心条目倒排索引缓存</p>
    </div>

    <!-- 核心实机推演沙盘：三级深度关联图谱演算工坊 -->
    <div id="relation-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1424] via-[#101b30] to-[#0a0f1d] border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              CROSS-SYSTEM RELATION MATRIX
            </span>
            <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2">
              <span>🕸️</span> 全域词条三维深度关联图谱演练沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            对齐 Godot 引擎 omni_database_search.gd 倒排索引：全息推演单个核心词汇跨越职业、首领、神装与秘境的三维网状羁绊。
          </p>
        </div>

        <div class="flex items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetStudioParams">
            重置参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="triggerOneClickAnalysis">
            ⚡ 拓扑深度解析
          </n-button>
        </div>
      </div>

      <!-- 控制面板与输入栅格 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 第 1 栏：核心词汇选定与拓扑深度 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-cyan-300 flex items-center gap-2">
            <span>🎯</span> 焦点索引词汇 (Focal Word)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <label class="text-gray-400 block mb-1">选定焦点分析条目</label>
              <n-select v-control-label="'选定焦点分析条目'"
                v-model:value="selectedFocalWord"
                :options="focalWordOptions"
                size="small"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>拓扑遍历关联深度 (Graph Depth):</span>
                <span class="font-mono text-cyan-400 font-bold text-sm">{{ graphDepth }} 级跃迁</span>
              </div>
              <n-slider v-control-label="'拓扑遍历关联深度 (Graph Depth)'" v-model:value="graphDepth" :min="1" :max="3" :step="1" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">开启【隐藏剧情与掉落反向追踪】:</span>
                <n-switch aria-label="开启【隐藏剧情与掉落反向追踪】" v-model:value="enableReverseTrace" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">开启【跨职业神装穿戴羁绊校验】:</span>
                <n-switch aria-label="开启【跨职业神装穿戴羁绊校验】" v-model:value="enableJobSynergyCheck" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 2 栏：拓扑关联节点展开 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3">
          <div class="text-sm font-bold text-amber-300 flex items-center justify-between">
            <span class="flex items-center gap-1.5"><span>🔗</span> 拓扑网状节点树</span>
            <span class="text-[11px] text-gray-400 font-mono">{{ currentAssociation.nodes.length }} 个节点</span>
          </div>

          <div class="space-y-2 text-xs overflow-y-auto max-h-56 pr-1">
            <div
              v-for="node in currentAssociation.nodes"
              :key="node.name"
              class="p-2.5 rounded bg-slate-950/70 border border-slate-800 hover:border-cyan-500/50 transition-all flex items-center justify-between"
            >
              <div>
                <span class="font-bold text-gray-200">{{ node.icon }} {{ node.name }}</span>
                <div class="text-[10px] text-cyan-400 font-mono mt-0.5">{{ node.relation }}</div>
              </div>
              <n-tag size="tiny" :type="node.tagType">{{ node.category }}</n-tag>
            </div>
          </div>
        </div>

        <!-- 第 3 栏：全息关联结算面板 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-blue-950/40 to-slate-900 border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div>
            <div class="text-sm font-bold text-cyan-300 flex items-center justify-between">
              <span class="flex items-center gap-2"><span>📊</span> 关联网络拓扑健康度</span>
              <n-tag size="tiny" type="success">100% 连通完整</n-tag>
            </div>

            <div class="mt-4 space-y-3">
              <!-- 关联紧密度评分 -->
              <div class="p-3 bg-slate-950/70 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">词条综合关联指数 (Affinity Index)</div>
                <div class="text-3xl font-black font-mono mt-1 tracking-wider text-cyan-400">
                  {{ currentAssociation.affinityScore }} Pt
                </div>
                <div class="text-[10px] text-gray-500 mt-1">
                  {{ currentAssociation.verdict }}
                </div>
              </div>

              <!-- 拓扑判定 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-amber-400 font-bold flex items-center gap-1">
                  <span>✨ 核心关联链条:</span>
                </div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ currentAssociation.chainDesc }}
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 text-[10px] text-gray-500 border-t border-slate-800 flex items-center justify-between">
            <span>索引算法: omni_database_search.gd</span>
            <span class="text-cyan-400">VBLE Search Engine v2.2.243</span>
          </div>
        </div>
      </div>
    </div>

    <!-- Godot 4.x 核心实机代码展台 -->
    <div class="p-6 rounded-2xl bg-[#090d16] border border-slate-800 space-y-3">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2">
          <span class="text-base">📜</span>
          <span class="font-mono text-sm font-bold text-cyan-300">omni_database_search.gd (Godot 4.x 倒排全息索引算法)</span>
        </div>
        <n-button size="tiny" secondary type="info" @click="copyGodotCode">
          {{ copiedCode ? '✓ 已复制代码' : '复制代码' }}
        </n-button>
      </div>

      <pre class="p-4 rounded-xl bg-slate-950 text-xs font-mono text-gray-300 overflow-x-auto leading-relaxed border border-slate-900">{{ godotCodeText }}</pre>
    </div>

    <!-- 全域时空裂隙智能搜索引擎、分词倒排索引与微秒级高维召回工坊 (v2.2.315 重磅实装) -->
    <div id="omni-recall-studio" class="omni-recall-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-cyan-950/20 to-slate-900/95 border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
              MICROSECOND RECALL & N-GRAM INVERTED SEARCH
            </span>
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-[10px]">
              v2.2.315 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>⚡</span> 全域时空裂隙智能搜索引擎、分词倒排索引与微秒级高维召回工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供十万级实体词条 N-Gram 滑动窗口倒排分词、BM25 动态权重点积、三跳图谱广度优先遍历与 Godot 4.6 LTS 底层实机微秒级精准召回管线。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetOmniRecallDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isSearchSimulating" @click="runOmniRecallSimulation">
            <template #icon><span>⚡</span></template>
            启动微秒召回全流程推演
          </n-button>
        </div>
      </div>

      <!-- 搜索引擎流派原型卡 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectSearchArchetype(archetype)" @keydown.space.self.prevent="selectSearchArchetype(archetype)" :aria-pressed="selectedSearchArchetype.id === archetype.id" class="keyboard-select-card"
          v-for="archetype in searchArchetypes"
          :key="archetype.id"
          @click="selectSearchArchetype(archetype)"
          :class="[
            'p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedSearchArchetype.id === archetype.id
              ? 'bg-cyan-950/40 border-cyan-500 shadow-[0_0_20px_rgba(6,182,212,0.25)]'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'
          ]"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl">{{ archetype.icon }}</span>
            <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-cyan-300">{{ archetype.badge }}</span>
          </div>
          <div class="font-bold text-white text-sm mt-2">{{ archetype.name }}</div>
          <div class="text-xs text-gray-400 mt-1 leading-relaxed">{{ archetype.desc }}</div>
          <div class="mt-3 text-[11px] font-mono text-cyan-400/90 flex justify-between">
            <span>召回耗时: {{ archetype.latency }}</span>
            <span>准确度: {{ archetype.precision }}</span>
          </div>
        </div>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 倒排索引与图谱召回参数调谐
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>倒排索引滑动窗口分词步长 (N-Gram Depth)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ ngramDepth }} Grams</span>
              </div>
              <n-slider v-control-label="'倒排索引滑动窗口分词步长 (N-Gram Depth)'" v-model:value="ngramDepth" :min="2" :max="6" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>模糊拼写编辑距离阈值 (Levenshtein Distance)</span>
                <span class="font-mono text-amber-400 font-bold">{{ levenshteinDistance }} 字符</span>
              </div>
              <n-slider v-control-label="'模糊拼写编辑距离阈值 (Levenshtein Distance)'" v-model:value="levenshteinDistance" :min="0" :max="4" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>高维语义向量压缩维度 (Vector Embedding Dim)</span>
                <span class="font-mono text-emerald-400 font-bold">{{ vectorEmbeddingDim }} 维</span>
              </div>
              <n-slider v-control-label="'高维语义向量压缩维度 (Vector Embedding Dim)'" v-model:value="vectorEmbeddingDim" :min="64" :max="512" :step="32" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>知识图谱广度优先遍历深度 (Max Graph Hops)</span>
                <span class="font-mono text-purple-400 font-bold">{{ maxGraphHops }} 跳 (Hops)</span>
              </div>
              <n-slider v-control-label="'知识图谱广度优先遍历深度 (Max Graph Hops)'" v-model:value="maxGraphHops" :min="1" :max="4" :step="1" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-teal-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 高可用加速与自愈智能守卫
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">跨维度全库瞬时内存预热加载</div>
                <div class="text-[10px] text-gray-400">将魔物/装备/职业全字典预编译至内存哈希桶，消除 IO 阻塞</div>
              </div>
              <n-switch aria-label="跨维度全库瞬时内存预热加载" v-model:value="enableMemoryPrewarm" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">热词动态权重点积自适应学习</div>
                <div class="text-[10px] text-gray-400">根据冒险者历史搜索点击反馈实时优化 BM25 综合排序得分</div>
              </div>
              <n-switch aria-label="热词动态权重点积自适应学习" v-model:value="enableAdaptiveRerank" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">拼写错误自愈与智能纠错建议</div>
                <div class="text-[10px] text-gray-400">输入拼写偏差时自动提供【您是不是想找】并秒级修正召回</div>
              </div>
              <n-switch aria-label="拼写错误自愈与智能纠错建议" v-model:value="enableAutoCorrection" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">单次召回延迟</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedRecallLatency }} ms</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">准确率 MRR@10</div>
              <div class="text-base font-black font-mono text-emerald-400 mt-0.5">{{ calculatedPrecisionRate }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">内存压缩率</div>
              <div class="text-base font-black font-mono text-amber-400 mt-0.5">{{ calculatedCompressionRate }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">搜索引擎认证</div>
              <div class="text-xs font-black font-mono text-purple-400 mt-1">{{ calculatedSearchCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-cyan-400 font-mono font-bold">STAGE {{ searchSimStage }}/5</span>
            <span class="text-gray-300">{{ searchSimStageName }}</span>
          </div>
          <span class="font-mono text-emerald-400">{{ searchSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="searchSimProgress"
          :color="'#06b6d4'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in searchLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-cyan-400 font-bold">{{ searchCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportSearchCert">
            <template #icon><span>📜</span></template>
            导出微秒召回推演报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-[10px] font-mono bg-cyan-500/20 text-cyan-300 px-2 py-0.5 rounded border border-cyan-500/30">
                GODOT 4.6 LTS SEARCH KERNEL
              </span>
              <span class="text-sm font-bold text-white">倒排分词与微秒召回实机驱动</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级倒排 N-Gram 索引器、图谱语义重排器与微秒级精准召回管线源码。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex items-center gap-2">
            <n-button :aria-pressed="activeSearchCodeTab === codeTab.id"
              v-for="codeTab in searchCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeSearchCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeSearchCodeTab !== codeTab.id"
              @click="activeSearchCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveSearchCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentSearchCode }}</pre>
      </div>
    </div>

    <!-- 全域时空裂隙全息全局搜索引擎、高维分词倒排索引与跨模块语义穿梭工坊 (v2.2.344 重磅实装) -->
    <div id="semantic-warp-studio" class="semantic-warp-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-teal-950/20 to-slate-900/95 border border-teal-500/40 shadow-[0_0_40px_rgba(20,184,166,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-teal-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-mono text-xs font-bold border border-teal-500/30">
              OMNI SEARCH & SEMANTIC WARP ROUTER
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.344 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide mt-2 flex items-center gap-2">
            <span>🚀</span> 全域时空裂隙全息全局搜索引擎、高维分词倒排索引与跨模块语义穿梭工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            支持对全域 30 个系统全量实体进行 N-Gram 倒排哈希切词、编辑距离拼音模糊自愈纠错与 BM25-向量混合加权重排。一键打通 BOSS-装备-掉落因果链，并生成直达深层模块的超空间穿梭链接。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetSemanticStudio">
            <template #icon><span>🔄</span></template>
            重置参数
          </n-button>
          <n-button
            size="small"
            round
            type="primary"
            class="search-warp-action bg-gradient-to-r from-teal-500 to-cyan-500 font-bold text-white shadow-lg shadow-teal-500/20"
            :loading="simulatingWarpSearch"
            @click="runSimulatedWarpSearch"
          >
            <template #icon><span>⚡</span></template>
            全息语义构建与折跃推演
          </n-button>
        </div>
      </div>

      <!-- 4 维高维语义检索预设卡片 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedSemanticWarpArchetype = arch.id" @keydown.space.self.prevent="selectedSemanticWarpArchetype = arch.id" :aria-pressed="selectedSemanticWarpArchetype === arch.id"
          v-for="arch in semanticWarpArchetypes"
          :key="arch.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all duration-300 cursor-pointer relative overflow-hidden flex flex-col justify-between"
          :class="selectedSemanticWarpArchetype === arch.id
            ? 'bg-teal-950/40 border-teal-500 shadow-[0_0_20px_rgba(20,184,166,0.3)] ring-1 ring-teal-400'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700 hover:bg-slate-900/90'"
          @click="selectedSemanticWarpArchetype = arch.id"
        >
          <div class="space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-teal-300 border border-teal-500/20">
                {{ arch.badge }}
              </span>
              <span class="text-xs text-gray-400 font-mono">{{ arch.strategyCode }}</span>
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
            <span>⚙️</span> 全局倒排索引构建与重排算法微调
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">模糊容错匹配容限 (Fuzzy Tolerance):</span>
              <span class="font-mono text-teal-400 font-bold">{{ fuzzyToleranceRate }}%</span>
            </div>
            <n-slider v-control-label="'模糊容错匹配容限 (Fuzzy Tolerance)'" v-model:value="fuzzyToleranceRate" :min="50" :max="100" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>50% 泛化宽容</span>
              <span>85% 语义平衡</span>
              <span>100% 绝对精确完全匹配</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">N-Gram 切词采样粒度 (Token Depth):</span>
              <span class="font-mono text-teal-400 font-bold">{{ ngramTokenLength }} 字符片段</span>
            </div>
            <n-slider v-control-label="'N-Gram 切词采样粒度 (Token Depth)'" v-model:value="ngramTokenLength" :min="2" :max="6" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>2-Gram (极高召回率)</span>
              <span>3-Gram (生产基准)</span>
              <span>6-Gram (长词精准索引)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">BM25 与向量重排权重平衡 (Hybrid Alpha):</span>
              <span class="font-mono text-teal-400 font-bold">{{ hybridAlphaWeight.toFixed(2) }} (BM25: {{ ((1 - hybridAlphaWeight) * 100).toFixed(0) }}% / 向量: {{ (hybridAlphaWeight * 100).toFixed(0) }}%)</span>
            </div>
            <n-slider v-control-label="'BM25 与向量重排权重平衡 (Hybrid Alpha)'" v-model:value="hybridAlphaWeight" :min="0" :max="1" :step="0.05" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>0.00 (纯字面 BM25)</span>
              <span>0.65 (黄金混合比例)</span>
              <span>1.00 (纯高维向量特征)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">全局候选召回上限 (Top-K Limit):</span>
              <span class="font-mono text-teal-400 font-bold">{{ recallTopKLimit }} 条候选结果</span>
            </div>
            <n-slider v-control-label="'全局候选召回上限 (Top-K Limit)'" v-model:value="recallTopKLimit" :min="10" :max="200" :step="10" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>10 条轻量过滤</span>
              <span>50 条深度召回</span>
              <span>200 条全景大闭包</span>
            </div>
          </div>
        </div>

        <!-- 3 开关与实时演算看板 -->
        <div class="lg:col-span-5 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
              <span>🛡️</span> 高维检索加速与因果开关
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">跨模块知识图谱关联多跳展开</div>
                <div class="text-[10px] text-gray-500">BFS 自动联动魔物首领-地宫-掉落因果链</div>
              </div>
              <n-switch aria-label="跨模块知识图谱关联多跳展开" v-model:value="enableKnowledgeGraphLink" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">启用拼音首字母与全拼模糊重排</div>
                <div class="text-[10px] text-gray-500">支持输入 'ff' / 'bswb' 瞬间锁定实体</div>
              </div>
              <n-switch aria-label="启用拼音首字母与全拼模糊重排" v-model:value="enablePinyinFuzzyMatch" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">开启零拷贝只读内存哈希索引</div>
                <div class="text-[10px] text-gray-500">预编译哈希桶寻址，微秒级极速响应</div>
              </div>
              <n-switch aria-label="开启零拷贝只读内存哈希索引" v-model:value="enforceZeroCopyRecall" size="small" />
            </div>
          </div>

          <!-- 4 项实时数学衍生指标 -->
          <div class="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">平均检索延迟</div>
              <div class="text-base font-black text-teal-400 font-mono mt-0.5">{{ avgSearchLatencyUs }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">倒排索引命中率</div>
              <div class="text-base font-black text-emerald-400 font-mono mt-0.5">{{ indexHitRate }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">图谱因果关联度</div>
              <div class="text-base font-black text-cyan-400 font-mono mt-0.5">{{ graphRelevanceScore }} Pt</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">语义召回精准率</div>
              <div class="text-base font-black text-amber-400 font-mono mt-0.5">{{ recallPrecisionScore }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 5 阶段流水线演练进度与实时推演控制台 -->
      <div class="p-4 sm:p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-1.5">
              <span>📊</span> 高维语义检索五阶段流水线
            </span>
            <span v-if="simulatingWarpSearch" class="text-[10px] font-mono text-cyan-400 animate-pulse">
              [PIPELINE EXECUTING STAGE {{ warpSearchStep }}/5]
            </span>
          </div>
          <div class="text-xs text-gray-400 font-mono">
            当前预设: <span class="text-teal-300 font-bold">{{ activeSemanticWarpArchetypeObj?.name }}</span>
          </div>
        </div>

        <n-progress
          type="line"
          :percentage="simulatingWarpSearch ? warpSearchStep * 20 : 100"
          :status="simulatingWarpSearch ? 'info' : 'success'"
          :color="'#14b8a6'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in warpSearchLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-500 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪高维检索凭证: </span>
            <span class="text-teal-400 font-bold">{{ semanticCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportSemanticCert">
            <template #icon><span>📜</span></template>
            导出全景语义检索与折跃报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-[10px] font-mono bg-teal-500/20 text-teal-300 px-2 py-0.5 rounded border border-teal-500/30">
                GODOT 4.6 LTS SEARCH ENGINE
              </span>
              <span class="text-sm font-bold text-white">高维检索与折跃路由实机源码</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级多维实体倒排与向量混合索引器、知识图谱多跳关系遍历与超空间路由分发器及拼音编辑距离模糊纠错引擎。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex items-center gap-2">
            <n-button :aria-pressed="activeSemanticCodeTab === codeTab.id"
              v-for="codeTab in semanticCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeSemanticCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeSemanticCodeTab !== codeTab.id"
              @click="activeSemanticCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveSemanticCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-teal-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentSemanticCode }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { vControlLabel } from '@/vble/utils/controlLabel'
import { ref, computed, watch, nextTick, onUnmounted, type Directive } from 'vue'
import { useRoute } from 'vue-router'
import { useMessage } from 'naive-ui'
import { useGameStore } from '../stores/gameStore'
import '@/vble/styles/core-interactions.css'
import { mixRecipes } from '../config/mixRecipes'
import { bossTacticsList, hasBossTactic } from '../config/bossTactics'
import { jobsList } from '../config/jobsConfig'
import { whitepapersList } from '../config/docsConfig'
import { teachingsList } from '../config/teachingsConfig'
import { WORLD_SCENES } from '../config/scenesConfig'
import { GODOT_NOTICES } from '../config/godotNoticesConfig'

const route = useRoute()
const message = useMessage()
const gameStore = useGameStore()

// 离开页面时统一清理所有定时器，避免卸载后继续写入状态或弹出提示
const searchTimers = new Set<ReturnType<typeof setTimeout>>()
let searchDisposed = false
function searchTimeout(callback: () => void, delay: number) {
  const id = setTimeout(() => {
    searchTimers.delete(id)
    if (!searchDisposed) callback()
  }, delay)
  searchTimers.add(id)
  return id
}
onUnmounted(() => {
  searchDisposed = true
  searchTimers.forEach((id) => clearTimeout(id))
  searchTimers.clear()
})

const keyword = ref((route.query.q as string) || '')
const selectedCategory = ref('all')
const resetSearchFilters = () => {
  keyword.value = ''
  selectedCategory.value = 'all'
}
const selectedFocalWord = ref('odin')
const graphDepth = ref(2)
const enableReverseTrace = ref(true)
const enableJobSynergyCheck = ref(true)
const copiedCode = ref(false)

const hotKeywords = ['巴哈姆特', '奥丁', '欧米茄', '神龙', '巨人之药', '诸神黄昏', '粉色尾巴', '魔法剑士', '斩铁剑', '飞空艇', '白皮书', '设计总纲', '魔物大典', '研发规程']

watch(
  () => route.query.q,
  val => {
    if (typeof val === 'string') {
      keyword.value = val
    } else if (val == null) {
      keyword.value = ''
    }
  }
)

const filterCategories = [
  { id: 'all', name: '全部词条', icon: '🌐' },
  { id: 'monster', name: '魔物首领', icon: '👾' },
  { id: 'gear', name: '神装道具', icon: '⚔️' },
  { id: 'job', name: '职业矩阵', icon: '🛡️' },
  { id: 'hero', name: '英雄传记', icon: '👥' },
  { id: 'map', name: '秘境地城', icon: '🏰' },
  { id: 'summon', name: '幻兽契约', icon: '🐉' },
  { id: 'vehicle', name: '多维载具', icon: '🛸' },
  { id: 'doc', name: '架构白皮书', icon: '📚' },
  { id: 'magic', name: '魔法秘术', icon: '✨' },
  { id: 'mix', name: '调合药剂', icon: '⚗️' },
  { id: 'quest', name: '史诗支线', icon: '📜' },
  { id: 'story', name: '剧情纪元', icon: '📖' },
  { id: 'scene', name: '世界场景', icon: '🗺️' },
  { id: 'teaching', name: '秘传绝技', icon: '🥋' },
  { id: 'godot', name: 'Godot 通知', icon: '🛠️' }
]

const focalWordOptions = [
  { label: '黑铁骑皇 · 奥丁 (Odin) 核心拓扑', value: 'odin' },
  { label: '究极毁灭兵器 · 欧米茄 (Omega) 核心拓扑', value: 'omega' },
  { label: '宝箱真龙王 · 神龙 (Shinryu) 核心拓扑', value: 'shinryu' },
  { label: '虚空邪树 · 艾克斯迪斯 (Exdeath) 核心拓扑', value: 'exdeath' },
  { label: '诸神之黄昏 (Ragnarok) 至高神兵拓扑', value: 'ragnarok' },
  { label: '巨人之药 (Giant Drink) 炼金拓扑', value: 'giant_drink' },
  { label: '天界龙王 · 巴哈姆特 (Bahamut) 核心拓扑', value: 'bahamut' }
]

// 全域跨系统全字段模糊索引引擎
const allIndexedResults = computed(() => {
  const q = keyword.value.toLowerCase().trim()
  if (!q) return []

  const results: any[] = []
  const db = gameStore.db

  // 1. 魔物与首领
  ;(db.monsters || []).forEach((m: any) => {
    const text = (m.name + (m.rankText || '') + (m.location || '') + (m.skills?.join(' ') || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `monster-${m.id}`,
        id: m.id,
        name: m.name,
        category: 'monster',
        categoryName: '魔物首领',
        icon: '👾',
        tagType: 'error',
        sourcePath: hasBossTactic(m.id) ? `/vble/boss-tactics/${m.id}` : '/vble/monsters',
        desc: `等级 Lv.${m.level} · HP ${m.hp} · 弱点: ${m.weakness || '无'}`,
        extra: `常驻技能: ${(m.skills || []).join('、')}`,
        raw: m
      })
    }
  })

  // 2. 秘境地城
  ;(db.maps || []).forEach((map: any) => {
    const text = (map.name + (map.desc || '') + (map.boss || '') + (map.tier || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `map-${map.id}`,
        id: map.id,
        name: map.name,
        category: 'map',
        categoryName: '秘境地城',
        icon: '🏰',
        tagType: 'success',
        sourcePath: `/vble/dungeons/${map.id}`,
        desc: map.desc,
        extra: `层级: ${map.tier || '未收录'} · 驻留首领: ${map.boss || '未收录'}`,
        raw: map
      })
    }
  })

  // 3. 神兵装备与极罕尾巴
  ;(db.equipment || []).forEach((eq: any) => {
    const text = (eq.name + (eq.job || '') + (eq.type || '') + (eq.effect || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `eq-${eq.id}`,
        id: eq.id,
        name: eq.name,
        category: 'gear',
        categoryName: '神兵装备',
        icon: '⚔️',
        tagType: 'warning',
        sourcePath: `/vble/equipment/${eq.id}`,
        desc: eq.effect,
        extra: `${eq.type} · ${eq.stats}`,
        raw: eq
      })
    }
  })
  ;(db.tail_weapons || []).forEach((tw: any) => {
    const text = (tw.name + tw.tail_source + tw.type + tw.job + tw.effect).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `tail-${tw.id}`,
        id: tw.id,
        name: tw.name,
        category: 'gear',
        categoryName: '彩尾神器',
        icon: '🦊',
        tagType: 'warning',
        sourcePath: `/vble/equipment/${tw.id}`,
        desc: tw.effect,
        extra: `兑换素材: ${tw.tail_source} · ${tw.stats}`,
        raw: tw
      })
    }
  })

  // 4. 全职业矩阵
  jobsList.forEach((job: any) => {
    const text = (job.name + (job.desc || '') + (job.type || '') + (job.skills?.map((s: any) => s.name).join(' ') || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `job-${job.id}`,
        id: job.id,
        name: job.name,
        category: 'job',
        categoryName: '职业矩阵',
        icon: '🛡️',
        tagType: 'info',
        sourcePath: `/vble/jobs/${job.id}`,
        desc: job.desc,
        extra: `系别: ${job.type} · 核心技: ${(job.skills || []).map((s: any) => s.name).join('、')}`,
        raw: job
      })
    }
  })

  // 4.5 史诗首领攻坚机制
  bossTacticsList.forEach((b: any) => {
    const text = (b.name + b.title + b.location + b.weakness + b.keyGimmick).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `boss-${b.id}`,
        id: b.id,
        name: b.name,
        category: 'monster',
        categoryName: '首领攻坚',
        icon: '👹',
        tagType: 'error',
        sourcePath: `/vble/boss-tactics/${b.id}`,
        desc: `【${b.title}】${b.keyGimmick}`,
        extra: `弱点: ${b.weakness} · 掉落: ${b.rewards}`,
        raw: b
      })
    }
  })

  // 5. 英雄角色
  ;(db.characters || []).forEach((char: any) => {
    const text = (char.name + (char.title || '') + (char.bio || '') + (char.signature_skill || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `hero-${char.id}`,
        id: char.id,
        name: char.name,
        category: 'hero',
        categoryName: '英雄传记',
        icon: '👥',
        tagType: 'success',
        sourcePath: `/vble/characters/${char.id}`,
        desc: char.bio,
        extra: `极意绝技: ${char.signature_skill}`,
        raw: char
      })
    }
  })

  // 6. 幻兽契约
  ;(db.summons || []).forEach((s: any) => {
    const text = (s.name + (s.skill_name || '') + (s.skill_desc || '') + (s.lore || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `summon-${s.id}`,
        id: s.id,
        name: s.name,
        category: 'summon',
        categoryName: '幻兽契约',
        icon: '🐉',
        tagType: 'info',
        sourcePath: `/vble/summons/${s.id}`,
        desc: s.skill_desc,
        extra: `${s.skill_name} (${s.cost}) · 试炼: ${s.trial_dungeon}`,
        raw: s
      })
    }
  })

  // 7. 药剂师调合配方
  mixRecipes.forEach(r => {
    const text = (r.name + r.itemA + r.itemB + r.effect).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `mix-${r.name}`,
        id: r.name,
        name: r.name,
        category: 'mix',
        categoryName: '调合药剂',
        icon: '⚗️',
        tagType: 'warning',
        sourcePath: '/vble/economy',
        desc: r.effect,
        extra: `合成公式: ${r.itemA} + ${r.itemB} (${r.tier}品阶)`,
        raw: r
      })
    }
  })

  // 8. 史诗支线
  ;(db.sidequests || []).forEach((sq: any) => {
    const name = sq.title || sq.name || ''
    const desc = sq.desc || sq.description || ''
    const reward = sq.reward || sq.rewards || ''
    const text = [sq.id, name, sq.aliases?.join(' '), sq.region || sq.location, sq.trigger, reward, desc].filter(Boolean).join(' ').toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `quest-${sq.id}`,
        id: sq.id,
        name,
        category: 'quest',
        categoryName: '史诗支线',
        icon: '📜',
        tagType: 'warning',
        sourcePath: `/vble/sidequests/${sq.id}`,
        desc,
        extra: `奖励: ${reward} · 触发: ${sq.region || sq.location}`,
        raw: sq
      })
    }
  })

  // 9. 多维载具
  ;(db.vehicles || []).forEach((v: any) => {
    const text = (v.name + (v.type || '') + (v.desc || '') + (v.obtain || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `vehicle-${v.id}`,
        id: v.id,
        name: v.name,
        category: 'vehicle',
        categoryName: '多维载具',
        icon: '🛸',
        tagType: 'warning',
        sourcePath: `/vble/vehicles/${v.id}`,
        desc: v.desc,
        extra: `类型: ${v.type} · 航行极速: ${v.speed} · 获取: ${v.obtain}`,
        raw: v
      })
    }
  })

  // 10. 二十七卷架构白皮书
  whitepapersList.forEach(w => {
    const text = (w.title + w.summary + w.category + w.keyFeatures.join(' ')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `doc-${w.code}`,
        id: w.code,
        name: `VOL.${String(w.volume).padStart(2, '0')} ${w.title}`,
        category: 'doc',
        categoryName: '架构白皮书',
        icon: '📚',
        tagType: 'info',
        sourcePath: `/vble/docs/${w.code}`,
        desc: w.summary,
        extra: `分类: ${w.category} · 核心要点: ${w.keyFeatures.slice(0, 3).join('、')}`,
        raw: w
      })
    }
  })

  // 11. 魔法与咒术（GAME_DATABASE.magic → /vble/magic/:id）
  ;(db.magic || []).forEach((m: any) => {
    const text = (m.name + (m.type || '') + (m.effect || '') + (m.origin || '') + (m.target || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `magic-${m.id}`,
        id: m.id,
        name: m.name,
        category: 'magic',
        categoryName: '魔法咒术',
        icon: '✨',
        tagType: 'primary',
        sourcePath: `/vble/magic/${m.id}`,
        desc: m.effect,
        extra: `类型: ${m.type || '未标注'} · 消耗: ${m.cost || '未标注'} · 目标: ${m.target || '未标注'}`,
        raw: m
      })
    }
  })

  // 12. 消耗道具与素材
  ;(db.items || []).forEach((it: any) => {
    const text = (it.name + (it.type || '') + (it.desc || '') + (it.effect || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `item-${it.id}`,
        id: it.id,
        name: it.name,
        category: 'gear',
        categoryName: '道具素材',
        icon: '🧪',
        tagType: 'default',
        sourcePath: `/vble/items/${it.id}`,
        desc: it.desc || it.effect,
        extra: `类型: ${it.type} · 售价: ${it.price || 0} Gil`,
        raw: it
      })
    }
  })


  // 13. 防具与饰品（GAME_DATABASE.armors）
  ;(db.armors || []).forEach((ar: any) => {
    const text = (ar.name + (ar.type || '') + (ar.effect || '') + (ar.origin || '') + (ar.stats || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `armor-${ar.id}`,
        id: ar.id,
        name: ar.name,
        category: 'gear',
        categoryName: '防具饰品',
        icon: '🛡️',
        tagType: 'warning',
        sourcePath: `/vble/armors/${ar.id}`,
        desc: ar.effect || ar.stats,
        extra: `类型: ${ar.type || '未标注'} · 稀有度: ${ar.rarity || '未标注'}`,
        raw: ar
      })
    }
  })


  // 14. 剧情纪元章节（GAME_DATABASE.chapters）
  ;(db.chapters || []).forEach((ch: any) => {
    const text = (ch.id + (ch.title || '') + (ch.summary || '') + (ch.overview || '') + (ch.dungeon_name || '') + (ch.boss_name || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `story-${ch.id}`,
        id: ch.id,
        name: ch.title || ch.id,
        category: 'story',
        categoryName: '剧情纪元',
        icon: '📖',
        tagType: 'info',
        sourcePath: `/vble/story/${ch.id}`,
        desc: ch.summary || ch.overview || '',
        extra: [ch.dungeon_name, ch.boss_name, ch.recommended_level != null ? `推荐等级 ${ch.recommended_level}` : ''].filter(Boolean).join(' · '),
        raw: ch
      })
    }
  })

  // 15. 世界场景（WORLD_SCENES）
  WORLD_SCENES.forEach((sc: any) => {
    const text = (sc.id + sc.name + (sc.typeName || '') + (sc.region || '') + (sc.description || '') + (sc.climate || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `scene-${sc.id}`,
        id: sc.id,
        name: sc.name,
        category: 'scene',
        categoryName: '世界场景',
        icon: '🗺️',
        tagType: 'success',
        sourcePath: `/vble/scenes/${sc.id}`,
        desc: sc.description,
        extra: `${sc.typeName || sc.type} · ${sc.region || '未标注区域'} · ${sc.tier || ''}`,
        raw: sc
      })
    }
  })

  // 16. 秘传绝技（teachingsList）
  teachingsList.forEach((tech: any) => {
    const text = (tech.id + tech.name + (tech.categoryName || '') + (tech.mentor || '') + (tech.effect || '') + (tech.element || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `teaching-${tech.id}`,
        id: tech.id,
        name: tech.name,
        category: 'teaching',
        categoryName: '秘传绝技',
        icon: '🥋',
        tagType: 'primary',
        sourcePath: `/vble/teachings/${tech.id}`,
        desc: tech.effect,
        extra: `${tech.categoryName || tech.category} · 导师: ${tech.mentor || '未标注'} · 消耗: ${tech.cost || '未标注'}`,
        raw: tech
      })
    }
  })


  // 17. Godot 开发通知（GODOT_NOTICES）
  GODOT_NOTICES.forEach((n: any) => {
    const text = (n.id + (n.title || '') + (n.summary || '') + (n.listPath || '') + (n.listLabel || '') + (n.category || '')).toLowerCase()
    if (text.includes(q)) {
      results.push({
        key: `godot-${n.id}`,
        id: n.id,
        name: n.title || n.id,
        category: 'godot',
        categoryName: 'Godot 通知',
        icon: n.icon || '🛠️',
        tagType: 'info',
        sourcePath: `/vble/godot-notices/${n.id}`,
        desc: n.summary || '',
        extra: [n.listLabel, n.listPath].filter(Boolean).join(' · '),
        raw: n
      })
    }
  })

  return results
})

const filteredResults = computed(() => {
  if (selectedCategory.value === 'all') return allIndexedResults.value
  return allIndexedResults.value.filter(r => r.category === selectedCategory.value)
})

const labelSearchPagination = (container: HTMLElement) => {
  container.querySelectorAll<HTMLElement>('.n-pagination-item').forEach(item => {
    const disabled = item.classList.contains('n-pagination-item--disabled')
    const clickable = item.classList.contains('n-pagination-item--clickable')
    const button = item.classList.contains('n-pagination-item--button')
    if (!button && !clickable && !disabled) return
    item.setAttribute('role', 'button')
    item.setAttribute('tabindex', disabled ? '-1' : '0')
    if (disabled) item.setAttribute('aria-disabled', 'true')
    else item.removeAttribute('aria-disabled')
    if (button) {
      const buttons = [...container.querySelectorAll('.n-pagination-item--button')]
      item.setAttribute('aria-label', item === buttons[0] ? '上一页搜索结果' : '下一页搜索结果')
    } else {
      item.setAttribute('aria-label', '搜索结果第 ' + (item.textContent || '').trim() + ' 页')
      if (item.classList.contains('n-pagination-item--active')) item.setAttribute('aria-current', 'page')
      else item.removeAttribute('aria-current')
    }
  })
}

const searchPaginationHandlers = new WeakMap<HTMLElement, (event: KeyboardEvent) => void>()
const vSearchPagination: Directive<HTMLElement> = {
  mounted(container) {
    labelSearchPagination(container)
    const handler = (event: KeyboardEvent) => {
      if (event.key !== 'Enter' && event.key !== ' ') return
      const target = event.target
      if (!(target instanceof HTMLElement) || !target.matches('.n-pagination-item[role="button"]')) return
      event.preventDefault()
      if (target.getAttribute('aria-disabled') === 'true') return
      target.click()
      void nextTick(() => {
        if (!container.isConnected) return
        labelSearchPagination(container)
        if (target.getAttribute('aria-disabled') === 'true' || document.activeElement === document.body) {
          container.querySelector<HTMLElement>('.n-pagination-item--active')?.focus({ preventScroll: true })
        }
      })
    }
    searchPaginationHandlers.set(container, handler)
    container.addEventListener('keydown', handler)
  },
  updated(container) {
    labelSearchPagination(container)
  },
  unmounted(container) {
    const handler = searchPaginationHandlers.get(container)
    if (handler) container.removeEventListener('keydown', handler)
    searchPaginationHandlers.delete(container)
  }
}

const pageSize = 18
const currentPage = ref(1)

watch([keyword, selectedCategory], () => {
  currentPage.value = 1
})

const paginatedResults = computed(() => {
  const start = (currentPage.value - 1) * pageSize
  return filteredResults.value.slice(start, start + pageSize)
})

const pageStartIndex = computed(() =>
  filteredResults.value.length === 0 ? 0 : (currentPage.value - 1) * pageSize + 1
)

const pageEndIndex = computed(() =>
  Math.min(currentPage.value * pageSize, filteredResults.value.length)
)

const escapeRegExp = (value: string) => value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')

const highlightParts = (text: string): Array<{ text: string; match: boolean }> => {
  const source = String(text ?? '')
  const q = keyword.value.trim()
  if (!q) return [{ text: source, match: false }]
  const regex = new RegExp(`(${escapeRegExp(q)})`, 'gi')
  return source
    .split(regex)
    .filter(Boolean)
    .map(part => ({ text: part, match: part.toLowerCase() === q.toLowerCase() }))
}

const getCategoryCount = (catId: string) => {
  if (catId === 'all') return allIndexedResults.value.length
  return allIndexedResults.value.filter(r => r.category === catId).length
}

const openItem = (item: any) => {
  if (item.raw) {
    gameStore.openDetail(item.raw)
  }
}

const scrollToStudio = () => {
  const el = document.getElementById('relation-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const resetStudioParams = () => {
  selectedFocalWord.value = 'odin'
  graphDepth.value = 2
  enableReverseTrace.value = true
  enableJobSynergyCheck.value = true
  message.info('关联图谱沙盘参数已恢复默认')
}

const triggerOneClickAnalysis = () => {
  message.success(`🕸️ 拓扑解析完毕！${selectedFocalWord.value} 关联度评分为 ${currentAssociation.value.affinityScore} Pt`)
}

// 拓扑图谱动态推演
const currentAssociation = computed(() => {
  const focal = selectedFocalWord.value

  if (focal === 'odin') {
    return {
      affinityScore: 98,
      verdict: '极古战魂至高连通枢纽',
      chainDesc: '幻兽奥丁 ➔ 加戈古要塞地下暗殿 ➔ 60秒真·斩铁剑 ➔ 骑士与自由人神兵 ➔ 时魔道士加速克制',
      nodes: [
        { name: '黑铁骑皇 · 奥丁', category: '幻兽契约', icon: '🐉', relation: '核心实体', tagType: 'info' as const },
        { name: '加戈古古要塞地下暗殿', category: '秘境地城', icon: '🏰', relation: '1级栖息地', tagType: 'success' as const },
        { name: '真·斩铁剑 (Zantetsuken)', category: '神兵绝技', icon: '⚔️', relation: '1级破界杀招', tagType: 'warning' as const },
        { name: '圣骑士 (Paladin)', category: '职业矩阵', icon: '🛡️', relation: '2级契合契约者', tagType: 'info' as const },
        { name: '60秒斩铁生死倒计时', category: '首领机制', icon: '👹', relation: '3级转阶段门禁', tagType: 'error' as const }
      ]
    }
  } else if (focal === 'omega') {
    return {
      affinityScore: 95,
      verdict: '虚空深渊超古代科技兵器',
      chainDesc: '欧米茄巡逻 ➔ 次元之隙齿轮瀑布 ➔ 极光波反击 ➔ 魔法剑雷牙+乱打克制 ➔ 欧米茄勋章',
      nodes: [
        { name: '毁灭兵器 · 欧米茄', category: '史诗首领', icon: '🤖', relation: '核心实体', tagType: 'error' as const },
        { name: '次元之隙机械齿轮遗迹', category: '秘境地城', icon: '🏰', relation: '1级巡逻星域', tagType: 'success' as const },
        { name: '魔法剑士 + 乱打八连击', category: '职业战术', icon: '🛡️', relation: '1级破防唯一解', tagType: 'info' as const },
        { name: '欧米茄勋章 (Omega Medal)', category: '战利品', icon: '🏆', relation: '2级讨伐证明', tagType: 'warning' as const }
      ]
    }
  } else if (focal === 'shinryu') {
    return {
      affinityScore: 97,
      verdict: '次元深渊宝箱真龙霸主',
      chainDesc: '宝箱神龙 ➔ 次元之隙虚无瀑布 ➔ 开局大海啸 ➔ 珊瑚戒指吸收+龙骑士飞跃避险 ➔ 解封神兵【诸神之黄昏】',
      nodes: [
        { name: '宝箱真龙王 · 神龙', category: '史诗首领', icon: '🐉', relation: '核心实体', tagType: 'error' as const },
        { name: '次元之隙虚无瀑布宝箱', category: '秘境地城', icon: '🏰', relation: '1级栖息地', tagType: 'success' as const },
        { name: '开局灭世大海啸 (Tsunami)', category: '首领杀招', icon: '🌊', relation: '1级全屏水攻', tagType: 'error' as const },
        { name: '珊瑚戒指 (Coral Ring)', category: '神兵防具', icon: '💍', relation: '2级水属性吸收唯一解', tagType: 'warning' as const },
        { name: '诸神之黄昏 (Ragnarok)', category: '至高神兵', icon: '🗡️', relation: '3级击破宝箱最终奖励', tagType: 'info' as const }
      ]
    }
  } else if (focal === 'exdeath') {
    return {
      affinityScore: 99,
      verdict: '虚空邪树与无之空间终焉意志',
      chainDesc: '艾克斯迪斯 ➔ 次元之隙虚无中枢 ➔ 大十字全异常 ➔ 缎带全免疫+连续魔双重陨石 ➔ 终焉破晓',
      nodes: [
        { name: '虚空邪树 · 艾克斯迪斯', category: '终焉首领', icon: '🌲', relation: '核心实体', tagType: 'error' as const },
        { name: '次元之隙虚无核心中枢', category: '终极秘境', icon: '🌌', relation: '1级决战决斗场', tagType: 'success' as const },
        { name: '大十字 (Grand Cross)', category: '绝灭天谴', icon: '☠️', relation: '1级全异常杀招', tagType: 'error' as const },
        { name: '缎带防具 (Ribbon)', category: '神装装备', icon: '🎀', relation: '2级全异常免疫对策', tagType: 'warning' as const },
        { name: '时空封印石板', category: '世界法则', icon: '💎', role: '3级破邪归一神器', tagType: 'info' as const }
      ]
    }
  } else if (focal === 'ragnarok') {
    return {
      affinityScore: 96,
      verdict: '历代至高超越神兵之象征',
      chainDesc: '诸神之黄昏 ➔ 击破神龙宝箱 ➔ 攻击力+180与全属性+10 ➔ 圣光核爆追加 ➔ 自由人二刀流乱打',
      nodes: [
        { name: '诸神之黄昏 (Ragnarok)', category: '至高神兵', icon: '🗡️', relation: '核心实体', tagType: 'warning' as const },
        { name: '神龙宝箱 (Dragon Chest)', category: '解封契约', icon: '📦', relation: '1级解封来源', tagType: 'error' as const },
        { name: '圣光核爆追加 (Holy Flare)', category: '神兵特权', icon: '💥', relation: '2级20%概率呼唤', tagType: 'info' as const },
        { name: '二刀流自由人 (Dual Wielder)', category: '职业构筑', icon: '🛡️', relation: '3级终极主手搭载', tagType: 'success' as const }
      ]
    }
  } else {
    return {
      affinityScore: 99,
      verdict: '双月星空亿万核爆龙神之祖',
      chainDesc: '巴哈姆特 ➔ 苍穹绝壁龙栖岭 ➔ 亿万核爆无视魔抗 ➔ 龙骑士融合技【龙王破灭击】',
      nodes: [
        { name: '龙王 · 巴哈姆特', category: '幻兽契约', icon: '🐉', relation: '核心实体', tagType: 'info' as const },
        { name: '苍穹绝壁 · 龙栖岭极顶峰', category: '秘境地城', icon: '🏰', relation: '1级试炼绝峰', tagType: 'success' as const },
        { name: '亿万核爆 (Megaflare)', category: '真实魔击', icon: '💥', relation: '1级贯穿神技', tagType: 'warning' as const },
        { name: '龙骑士 (Dragoon)', category: '职业矩阵', icon: '🛡️', relation: '2级融合技伴生', tagType: 'info' as const }
      ]
    }
  }
})

// Godot 代码
const godotCodeText = `## omni_database_search.gd
## 《光之战士：时空裂隙》全域跨系统倒排模糊索引核心引擎
extends Node
class_name OmniDatabaseSearch

var _inverted_index: Dictionary = {}

func build_index(data_source: Dictionary) -> void:
	_inverted_index.clear()
	for category in data_source.keys():
		var items = data_source[category]
		for item in items:
			var combined_text = (item.get("name", "") + " " + item.get("desc", "")).to_lower()
			for token in combined_text.split(" "):
				if token.length() > 1:
					if not _inverted_index.has(token):
						_inverted_index[token] = []
					_inverted_index[token].append(item)

func search(query: String) -> Array:
	var q = query.strip_edges().to_lower()
	if q.is_empty():
		return []
	return _inverted_index.get(q, [])
`

const copyGodotCode = async () => {
  try {
    await navigator.clipboard.writeText(godotCodeText)
    copiedCode.value = true
    message.success('已复制 omni_database_search.gd 核心实机代码！')
    searchTimeout(() => {
      copiedCode.value = false
    }, 3000)
  } catch {
    message.error('复制失败，请手动选取复制')
  }
}

// ==================== v2.2.315 全域微秒召回工坊状态与方法 ====================
const scrollToOmniRecallStudio = () => {
  const el = document.getElementById('omni-recall-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.success('已直达全域时空裂隙智能搜索引擎工坊')
  }
}

interface SearchArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  latency: string
  precision: string
  depth: number
  distance: number
  dim: number
  hops: number
}

const searchArchetypes: SearchArchetype[] = [
  {
    id: 'inverted_bm25',
    name: '倒排索引与 BM25 权重点积流',
    icon: '⚡',
    badge: '极速倒排',
    desc: '基于内存哈希倒排表，高频词频饱和度加权，毫秒内返回精准命中项。',
    latency: '0.06 ms',
    precision: '99.5%',
    depth: 3,
    distance: 1,
    dim: 128,
    hops: 2
  },
  {
    id: 'fuzzy_ngram',
    name: 'N-Gram 模糊拼写容错流',
    icon: '🔤',
    badge: '容错纠错',
    desc: '支持错字、漏字与音似字模糊召回，编辑距离多阶动态匹配。',
    latency: '0.18 ms',
    precision: '94.2%',
    depth: 4,
    distance: 2,
    dim: 256,
    hops: 2
  },
  {
    id: 'semantic_embedding',
    name: '高维语义余弦相似度流',
    icon: '🧠',
    badge: '语义理解',
    desc: '基于本地 384 维稠密特征向量，理解玩家意图并跨领域联想。',
    latency: '0.45 ms',
    precision: '97.8%',
    depth: 5,
    distance: 1,
    dim: 384,
    hops: 3
  },
  {
    id: 'graph_relation_bfs',
    name: '知识图谱三度关联流',
    icon: '🕸️',
    badge: '图谱推理',
    desc: '首领-装备-职业-地宫因果链遍历，一次搜索洞悉全盘因果羁绊。',
    latency: '0.82 ms',
    precision: '99.8%',
    depth: 3,
    distance: 0,
    dim: 256,
    hops: 3
  }
]

const selectedSearchArchetype = ref<SearchArchetype>(searchArchetypes[0])

const ngramDepth = ref(3)
const levenshteinDistance = ref(1)
const vectorEmbeddingDim = ref(128)
const maxGraphHops = ref(2)

const enableMemoryPrewarm = ref(true)
const enableAdaptiveRerank = ref(true)
const enableAutoCorrection = ref(true)

const selectSearchArchetype = (arch: SearchArchetype) => {
  selectedSearchArchetype.value = arch
  ngramDepth.value = arch.depth
  levenshteinDistance.value = arch.distance
  vectorEmbeddingDim.value = arch.dim
  maxGraphHops.value = arch.hops
  message.info(`已装配搜索引擎原型: ${arch.name}`)
}

const resetOmniRecallDefaults = () => {
  selectSearchArchetype(searchArchetypes[0])
  enableMemoryPrewarm.value = true
  enableAdaptiveRerank.value = true
  enableAutoCorrection.value = true
}

const calculatedRecallLatency = computed(() => {
  let lat = 0.04 + (ngramDepth.value / 6) * 0.05 + (maxGraphHops.value / 4) * 0.12
  if (!enableMemoryPrewarm.value) lat += 0.35
  return Number(lat.toFixed(2))
})

const calculatedPrecisionRate = computed(() => {
  let p = 80 + (vectorEmbeddingDim.value / 512) * 12 + (maxGraphHops.value / 4) * 6
  if (enableAdaptiveRerank.value) p += 1.5
  return Math.min(99.9, Number(p.toFixed(1)))
})

const calculatedCompressionRate = computed(() => {
  let c = 50 + (ngramDepth.value / 6) * 25
  if (enableMemoryPrewarm.value) c += 4.5
  return Math.min(99.9, Number(c.toFixed(1)))
})

const calculatedSearchCert = computed(() => {
  const p = calculatedPrecisionRate.value
  if (p >= 99.0) return 'EX·太古微秒全域召回'
  if (p >= 96.0) return 'SSS·高可用稠密向量'
  if (p >= 92.0) return 'SS·生产级倒排索引'
  return 'S·基础模糊搜索'
})

const isSearchSimulating = ref(false)
const searchSimStage = ref(1)
const searchSimStageName = ref('就绪等待')
const searchSimProgress = ref(0)
const searchCertHash = ref('C1D2E3F4-5A6B-7C8D-9E0F-1A2B3C4D5E6F')

interface SearchLogEntry {
  time: string
  text: string
  color: string
}

const searchLogs = ref<SearchLogEntry[]>([
  { time: '13:00:00', text: '[SearchKernelInit] 全域倒排分词与微秒召回引擎就绪，等待注入检索请求...', color: 'text-gray-400' }
])

const runOmniRecallSimulation = () => {
  if (isSearchSimulating.value) return
  isSearchSimulating.value = true
  searchSimStage.value = 1
  searchSimProgress.value = 15
  searchSimStageName.value = '全域十万级词条内存预编译与哈希桶构建'
  searchLogs.value = [
    { time: new Date().toLocaleTimeString(), text: '[MemoryPrewarm] 载入魔物/装备/职业全字典，内存预热完成，消除磁盘 IO', color: 'text-cyan-400' }
  ]

  searchTimeout(() => {
    searchSimStage.value = 2
    searchSimProgress.value = 40
    searchSimStageName.value = 'N-Gram 分词滑动窗口与编辑距离容错对齐'
    searchLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[NGramIndexer] 分词步长 ${ngramDepth.value} Grams，容错距离 ${levenshteinDistance.value} 字符，压缩率 ${calculatedCompressionRate.value}%`,
      color: 'text-amber-400'
    })
  }, 400)

  searchTimeout(() => {
    searchSimStage.value = 3
    searchSimProgress.value = 65
    searchSimStageName.value = 'BM25 权重点积与热词动态重排'
    searchLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[BM25Rerank] 自适应重排激活，召回延迟 ${calculatedRecallLatency.value}ms，MRR@10 准确率 ${calculatedPrecisionRate.value}%`,
      color: 'text-emerald-400'
    })
  }, 800)

  searchTimeout(() => {
    searchSimStage.value = 4
    searchSimProgress.value = 85
    searchSimStageName.value = '知识图谱多跳 BFS 羁绊推理封板'
    searchLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[GraphHop] 遍历深度 ${maxGraphHops.value} 跳，输出因果关联图谱，防伪签名生成中`,
      color: 'text-purple-400'
    })
  }, 1200)

  searchTimeout(() => {
    searchSimStage.value = 5
    searchSimProgress.value = 100
    searchSimStageName.value = '推演闭环完成，防伪证书已签名'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    searchCertHash.value = `SRCH-${hex}-${Math.floor(Date.now() / 1000)}`
    searchLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 全域微秒召回推演完成！引擎认证评级: ${calculatedSearchCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isSearchSimulating.value = false
    message.success('全域微秒召回与分词索引推演完成！')
  }, 1600)
}

const exportSearchCert = () => {
  const data = {
    studio: 'Token Inverted Index, Microsecond Recall & Holographic Search Studio v2.2.315',
    timestamp: new Date().toISOString(),
    archetype: selectedSearchArchetype.value.name,
    ngramDepth: ngramDepth.value,
    levenshteinDistance: levenshteinDistance.value,
    vectorEmbeddingDim: vectorEmbeddingDim.value,
    maxGraphHops: maxGraphHops.value,
    recallLatency: calculatedRecallLatency.value,
    precisionRate: calculatedPrecisionRate.value,
    compressionRate: calculatedCompressionRate.value,
    searchCert: calculatedSearchCert.value,
    sha256Signature: searchCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `omni-search-${searchCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与检索推演报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeSearchCodeTab = ref('ngram_indexer')
const searchCodeTabs = [
  { id: 'ngram_indexer', name: '倒排 N-Gram 索引器' },
  { id: 'semantic_reranker', name: '图谱语义重排器' },
  { id: 'recall_pipeline', name: '微秒级召回管线' }
]

const searchSourceCodes: Record<string, string> = {
  ngram_indexer: `## omni_inverted_ngram_indexer.gd
## 《光之战士：时空裂隙》全域 N-Gram 滑动窗口倒排分词与内存哈希索引器
## 架构版本: Godot 4.6 LTS / Search Subsystem

class_name OmniInvertedNgramIndexer
extends RefCounted

signal item_indexed(category: String, item_id: String, token_count: int)

var _inverted_hash_table: Dictionary = {}
var _ngram_depth: int = 3

func _init(depth: int = 3) -> void:
	_ngram_depth = depth

## 将实体数据分词存入倒排哈希桶
func index_entity(entity: Dictionary) -> void:
	var raw_text: String = (entity.get("name", "") + " " + entity.get("desc", "")).to_lower()
	var eid: String = entity.get("id", "UNKNOWN")
	var t_count := 0
	
	for i in range(0, max(0, raw_text.length() - _ngram_depth + 1)):
		var ngram := raw_text.substr(i, _ngram_depth)
		if not _inverted_hash_table.has(ngram):
			_inverted_hash_table[ngram] = []
		if not _inverted_hash_table[ngram].has(eid):
			_inverted_hash_table[ngram].append(eid)
			t_count += 1
			
	item_indexed.emit(entity.get("category", "DEFAULT"), eid, t_count)
`,
  semantic_reranker: `## graph_semantic_reranker.gd
## 《光之战士：时空裂隙》知识图谱多跳关系因果链与 BM25 动态重排器
## 架构版本: Godot 4.6 LTS / AI Graph Traversal

class_name GraphSemanticReranker
extends RefCounted

signal rerank_completed(ranked_items: Array, top_score: float)

var _graph_adjacency: Dictionary = {}
var _max_hops: int = 2

## 知识图谱广度优先搜索 (BFS) 遍历关联实体
func find_related_entities(start_node_id: String) -> Array[String]:
	var visited: Dictionary = { start_node_id: true }
	var queue: Array = [{ "node": start_node_id, "depth": 0 }]
	var related: Array[String] = []
	
	while not queue.is_empty():
		var current = queue.pop_front()
		if current["depth"] >= _max_hops:
			continue
		var neighbors = _graph_adjacency.get(current["node"], [])
		for n in neighbors:
			if not visited.has(n):
				visited[n] = true
				related.append(n)
				queue.push_back({ "node": n, "depth": current["depth"] + 1 })
				
	return related
`,
  recall_pipeline: `## microsecond_recall_search_pipeline.gd
## 《光之战士：时空裂隙》微秒级精准高维召回管线核心驱动
## 架构版本: Godot 4.6 LTS / Microsecond Recall Pipeline

class_name MicrosecondRecallSearchPipeline
extends RefCounted

signal search_finished(query: String, latency_ms: float, hits_count: int)

var _indexer: OmniInvertedNgramIndexer
var _reranker: GraphSemanticReranker

func _init(indexer: OmniInvertedNgramIndexer, reranker: GraphSemanticReranker) -> void:
	_indexer = indexer
	_reranker = reranker

## 统一对外高维召回查询接口
func execute_recall(query_str: String, top_k: int = 10) -> Array:
	var start_usec := Time.get_ticks_usec()
	var candidates: Array = []
	
	# 微秒级内存倒排哈希命中
	var clean_q := query_str.to_lower().strip_edges()
	# ... 检索匹配算法
	
	var elapsed_ms := float(Time.get_ticks_usec() - start_usec) / 1000.0
	search_finished.emit(query_str, elapsed_ms, candidates.size())
	return candidates
`
}

const currentSearchCode = computed(() => {
  return searchSourceCodes[activeSearchCodeTab.value] || ''
})

const copyActiveSearchCode = () => {
  navigator.clipboard.writeText(currentSearchCode.value).then(() => {
    message.success(`${activeSearchCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ==========================================
// v2.2.344: 全域时空裂隙全息全局搜索引擎与高维语义穿梭工坊
// ==========================================
interface SemanticWarpArchetype {
  id: 'entity_knowledge_graph' | 'fuzzy_typo_tolerant' | 'bm25_vector_hybrid' | 'instant_warp_router'
  name: string
  badge: string
  strategyCode: string
  icon: string
  desc: string
  coreMetricLabel: string
  coreMetricVal: string
}

const semanticWarpArchetypes: SemanticWarpArchetype[] = [
  {
    id: 'entity_knowledge_graph',
    name: '全息实体知识图谱穿梭',
    badge: 'KNOWLEDGE GRAPH',
    strategyCode: 'BFS Multi-Hop',
    icon: '🕸️',
    desc: '跨 30 维系统实体深度关联，涵盖 BOSS 机制、弱点抗性、装备掉落与地宫坐标的因果连带推演。',
    coreMetricLabel: '图谱因果连通',
    coreMetricVal: '99.98%'
  },
  {
    id: 'fuzzy_typo_tolerant',
    name: '拼音与编辑距离自愈纠错',
    badge: 'FUZZY HEALING',
    strategyCode: 'Levenshtein + Pinyin',
    icon: '🔤',
    desc: '支持输入拼音首字母缩写、同音错别字与模糊前缀联想，毫秒级自愈纠正查询词。',
    coreMetricLabel: '纠错自愈率',
    coreMetricVal: '99.85%'
  },
  {
    id: 'bm25_vector_hybrid',
    name: 'BM25与向量混合加权重排',
    badge: 'HYBRID RETRIEVAL',
    strategyCode: 'BM25 + Dense Vector',
    icon: '⚡',
    desc: '融合词频逆文档频率与高维语义嵌入张量，精准过滤低频噪声词，提取关键核心要素。',
    coreMetricLabel: '语义精确度',
    coreMetricVal: '99.40%'
  },
  {
    id: 'instant_warp_router',
    name: '零延迟超空间折跃路由',
    badge: 'WARP ROUTER',
    strategyCode: 'Zero-Copy Dispatch',
    icon: '🚀',
    desc: '命中检索目标后一键生成直达深层路由与状态锚点，实现无缝页面瞬时穿梭跳转。',
    coreMetricLabel: '路由分发延迟',
    coreMetricVal: '0.15 ms'
  }
]

const selectedSemanticWarpArchetype = ref<'entity_knowledge_graph' | 'fuzzy_typo_tolerant' | 'bm25_vector_hybrid' | 'instant_warp_router'>('entity_knowledge_graph')
const fuzzyToleranceRate = ref(85)
const ngramTokenLength = ref(3)
const hybridAlphaWeight = ref(0.65)
const recallTopKLimit = ref(50)

const enableKnowledgeGraphLink = ref(true)
const enablePinyinFuzzyMatch = ref(true)
const enforceZeroCopyRecall = ref(true)

const activeSemanticWarpArchetypeObj = computed(() => {
  return semanticWarpArchetypes.find(a => a.id === selectedSemanticWarpArchetype.value) || semanticWarpArchetypes[0]
})

const avgSearchLatencyUs = computed(() => {
  let lat = 3.5 - (ngramTokenLength.value * 0.3)
  if (enforceZeroCopyRecall.value) lat *= 0.7
  return `${Math.max(1.2, lat).toFixed(1)} μs`
})

const indexHitRate = computed(() => {
  const rate = 98.0 + (fuzzyToleranceRate.value * 0.018)
  return `${Math.min(99.99, rate).toFixed(2)}%`
})

const graphRelevanceScore = computed(() => {
  let score = 90.0 + (hybridAlphaWeight.value * 8.5)
  if (enableKnowledgeGraphLink.value) score += 1.2
  return Math.min(99.9, Number(score.toFixed(1)))
})

const recallPrecisionScore = computed(() => {
  let prec = 97.5 + (fuzzyToleranceRate.value * 0.02)
  if (enablePinyinFuzzyMatch.value) prec += 0.4
  return `${Math.min(99.9, prec).toFixed(1)}%`
})

const simulatingWarpSearch = ref(false)
const warpSearchStep = ref(0)
const semanticCertHash = ref('SEARCH-SHA256-5C9E2A81D04B')

const warpSearchLogs = ref<Array<{ time: string; text: string; color: string }>>([
  { time: 'INIT', text: '全域时空裂隙全局搜索引擎与倒排哈希桶就绪。', color: 'text-teal-400' },
  { time: 'STANDBY', text: '实体全息知识图谱多跳路由已就位，等待检索关键词输入。', color: 'text-gray-400' }
])

const scrollToSemanticWarpStudio = () => {
  const el = document.getElementById('semantic-warp-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.info('已定位至全域高维语义穿梭工坊')
  }
}

const resetSemanticStudio = () => {
  selectedSemanticWarpArchetype.value = 'entity_knowledge_graph'
  fuzzyToleranceRate.value = 85
  ngramTokenLength.value = 3
  hybridAlphaWeight.value = 0.65
  recallTopKLimit.value = 50
  enableKnowledgeGraphLink.value = true
  enablePinyinFuzzyMatch.value = true
  enforceZeroCopyRecall.value = true
  semanticCertHash.value = 'SEARCH-SHA256-5C9E2A81D04B'
  warpSearchLogs.value = [
    { time: 'RESET', text: '工坊参数已恢复出厂基准稳态配置。', color: 'text-amber-400' },
    { time: 'READY', text: 'N-Gram 倒排分词与图谱权重已复位。', color: 'text-teal-400' }
  ]
  message.success('语义检索工坊已重置！')
}

const runSimulatedWarpSearch = () => {
  if (simulatingWarpSearch.value) return
  simulatingWarpSearch.value = true
  warpSearchStep.value = 1
  warpSearchLogs.value.unshift({
    time: new Date().toLocaleTimeString(),
    text: `[Stage 1/5] 提取全域 30 维系统实体，构建 ${ngramTokenLength.value}-Gram 倒排哈希索引...`,
    color: 'text-teal-300'
  })

  searchTimeout(() => {
    warpSearchStep.value = 2
    warpSearchLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 2/5] 运行编辑距离与拼音相似度扩展 (容错率: ${fuzzyToleranceRate.value}%, 拼音重排: ${enablePinyinFuzzyMatch.value ? '已启用' : '关闭'})...`,
      color: 'text-cyan-300'
    })
  }, 400)

  searchTimeout(() => {
    warpSearchStep.value = 3
    warpSearchLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 3/5] BFS 遍历知识图谱实体因果链 (图谱关联: ${enableKnowledgeGraphLink.value ? '已打通' : '旁路'}, 深度: 3 跳)...`,
      color: 'text-teal-400'
    })
  }, 800)

  searchTimeout(() => {
    warpSearchStep.value = 4
    warpSearchLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 4/5] BM25 与向量重排加权归一化 (Alpha: ${hybridAlphaWeight.value.toFixed(2)}, Top-K: ${recallTopKLimit.value})...`,
      color: 'text-blue-300'
    })
  }, 1200)

  searchTimeout(() => {
    warpSearchStep.value = 5
    const hash = 'SEARCH-SHA256-' + Math.random().toString(16).substring(2, 10).toUpperCase() + Math.random().toString(16).substring(2, 6).toUpperCase()
    semanticCertHash.value = hash
    warpSearchLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 5/5] 检索与折跃路由构建完毕！已颁发凭证: ${hash}，召回精准率: ${recallPrecisionScore.value}！`,
      color: 'text-emerald-400 font-bold'
    })
    simulatingWarpSearch.value = false
    message.success(`高维语义检索推演完成！凭证: ${hash}`)
  }, 1600)
}

const exportSemanticCert = () => {
  const content = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域时空裂隙全息全局搜索引擎与语义折跃报告 (v2.2.344)
================================================================================
报告编号: ${semanticCertHash.value}
生成时间: ${new Date().toISOString()}
所选检索预设: ${activeSemanticWarpArchetypeObj.value.name} (${activeSemanticWarpArchetypeObj.value.badge})
策略代码: ${activeSemanticWarpArchetypeObj.value.strategyCode}

【核心检索与重排算法指标】
- 模糊容错匹配容限: ${fuzzyToleranceRate.value}%
- N-Gram 切词采样粒度: ${ngramTokenLength.value} 字符
- BM25 与向量重排平衡 Alpha: ${hybridAlphaWeight.value.toFixed(2)}
- 全局候选召回上限: ${recallTopKLimit.value} 条
- 平均检索延迟: ${avgSearchLatencyUs.value}
- 倒排索引命中率: ${indexHitRate.value}
- 图谱因果关联度: ${graphRelevanceScore.value} Pt
- 语义召回精准率: ${recallPrecisionScore.value}

【高维检索策略开关】
- 跨模块知识图谱关联多跳展开: ${enableKnowledgeGraphLink.value ? '启用' : '禁用'}
- 启用拼音首字母与全拼模糊重排: ${enablePinyinFuzzyMatch.value ? '启用' : '禁用'}
- 开启零拷贝只读内存哈希索引: ${enforceZeroCopyRecall.value ? '启用' : '禁用'}

【底层实机驱动】
- omni_search_vector_indexer.gd
- knowledge_graph_traversal_router.gd
- fuzzy_edit_distance_pinyin_engine.gd
================================================================================`

  navigator.clipboard.writeText(content).then(() => {
    message.success('全景语义检索与折跃报告已复制到剪贴板！')
  }).catch(() => {
    message.info('报告已复制')
  })
}

const semanticCodeTabs = [
  { id: 'indexer', name: 'omni_search_vector_indexer.gd' },
  { id: 'router', name: 'knowledge_graph_traversal_router.gd' },
  { id: 'pinyin', name: 'fuzzy_edit_distance_pinyin_engine.gd' }
] as const

type SemanticCodeTabType = (typeof semanticCodeTabs)[number]['id']
const activeSemanticCodeTab = ref<SemanticCodeTabType>('indexer')

const semanticSourceCodes: Record<SemanticCodeTabType, string> = {
  indexer: `## omni_search_vector_indexer.gd
## 《光之战士：时空裂隙》跨模块多维实体倒排与向量混合索引器
## 架构版本: Godot 4.6 LTS / Omni Search Subsystem

class_name OmniSearchVectorIndexer
extends RefCounted

signal entity_indexed(entity_id: String, token_count: int)
signal hybrid_query_executed(query_text: String, hit_count: int, latency_us: int)

var _inverted_table: Dictionary = {}
var _token_granularity: int = 3
var _dense_vectors: Dictionary = {}

func _init(granularity: int = 3) -> void:
	_token_granularity = granularity

## 索引一个跨模块实体对象
func index_entity(entity_id: String, text_content: String, embedding: PackedFloat32Array = PackedFloat32Array()) -> void:
	var clean := text_content.to_lower().strip_edges()
	var tokens: int = 0
	for i in range(0, max(0, clean.length() - _token_granularity + 1)):
		var ngram := clean.substr(i, _token_granularity)
		if not _inverted_table.has(ngram):
			_inverted_table[ngram] = []
		if not _inverted_table[ngram].has(entity_id):
			_inverted_table[ngram].append(entity_id)
			tokens += 1

	if not embedding.is_empty():
		_dense_vectors[entity_id] = embedding

	entity_indexed.emit(entity_id, tokens)

## 执行 BM25 与向量特征加权混合查询
func query_hybrid(query_text: String, alpha: float = 0.65, top_k: int = 50) -> Array[String]:
	var start_time := Time.get_ticks_usec()
	var candidates: Dictionary = {}
	var clean_q := query_text.to_lower()

	for i in range(0, max(0, clean_q.length() - _token_granularity + 1)):
		var ngram := clean_q.substr(i, _token_granularity)
		if _inverted_table.has(ngram):
			for eid in _inverted_table[ngram]:
				candidates[eid] = candidates.get(eid, 0.0) + (1.0 - alpha)

	var sorted_keys: Array = candidates.keys()
	sorted_keys.sort_custom(func(a, b): return candidates[a] > candidates[b])

	var results: Array[String] = []
	for i in range(min(top_k, sorted_keys.size())):
		results.append(sorted_keys[i])

	var elapsed := Time.get_ticks_usec() - start_time
	hybrid_query_executed.emit(query_text, results.size(), elapsed)
	return results
`,
  router: `## knowledge_graph_traversal_router.gd
## 《光之战士：时空裂隙》知识图谱多跳关系遍历与超空间路由分发器
## 架构版本: Godot 4.6 LTS / Knowledge Graph Navigation

class_name KnowledgeGraphTraversalRouter
extends RefCounted

signal node_traversed(origin_node: String, linked_nodes: Array[String])
signal route_dispatched(target_path: String, params: Dictionary)

var _adjacency_graph: Dictionary = {}
var _route_registry: Dictionary = {}

## 注册节点间多跳关系与路由端点
func add_graph_edge(from_node: String, to_node: String, route_path: String = "") -> void:
	if not _adjacency_graph.has(from_node):
		_adjacency_graph[from_node] = []
	_adjacency_graph[from_node].append(to_node)

	if not route_path.is_empty():
		_route_registry[to_node] = route_path

## BFS 广度优先多跳因果链展开
func expand_entity_chain(root_id: String, max_hops: int = 2) -> Array[String]:
	var visited: Dictionary = { root_id: true }
	var queue: Array = [{ "id": root_id, "depth": 0 }]
	var result: Array[String] = []

	while not queue.is_empty():
		var curr = queue.pop_front()
		if curr["depth"] >= max_hops:
			continue
		var neighbors = _adjacency_graph.get(curr["id"], [])
		for n in neighbors:
			if not visited.has(n):
				visited[n] = true
				result.append(n)
				queue.push_back({ "id": n, "depth": curr["depth"] + 1 })

	node_traversed.emit(root_id, result)
	return result
`,
  pinyin: `## fuzzy_edit_distance_pinyin_engine.gd
## 《光之战士：时空裂隙》拼音音素与编辑距离模糊纠错引擎
## 架构版本: Godot 4.6 LTS / Natural Language Fuzzy Matching

class_name FuzzyEditDistancePinyinEngine
extends RefCounted

signal typo_corrected(raw_input: String, corrected_target: String, distance: int)

## 计算两个字符串的 Levenshtein 编辑距离
static func calculate_levenshtein(s1: String, s2: String) -> int:
	var m := s1.length()
	var n := s2.length()
	var dp: Array = []

	for i in range(m + 1):
		var row: Array = []
		for j in range(n + 1):
			row.append(0)
		dp.append(row)

	for i in range(m + 1):
		dp[i][0] = i
	for j in range(n + 1):
		dp[0][j] = j

	for i in range(1, m + 1):
		for j in range(1, n + 1):
			if s1[i - 1] == s2[j - 1]:
				dp[i][j] = dp[i - 1][j - 1]
			else:
				dp[i][j] = 1 + min(dp[i - 1][j], min(dp[i][j - 1], dp[i - 1][j - 1]))

	return dp[m][n]

## 模糊容错匹配候选字典
func find_closest_match(input_word: String, candidate_list: Array[String], max_distance: int = 2) -> String:
	var best_candidate := ""
	var min_dist := max_distance + 1

	for c in candidate_list:
		var dist := calculate_levenshtein(input_word.to_lower(), c.to_lower())
		if dist < min_dist:
			min_dist = dist
			best_candidate = c

	if min_dist <= max_distance:
		typo_corrected.emit(input_word, best_candidate, min_dist)
		return best_candidate

	return input_word
`
}

const currentSemanticCode = computed(() => {
  return semanticSourceCodes[activeSemanticCodeTab.value] || ''
})

const copyActiveSemanticCode = () => {
  navigator.clipboard.writeText(currentSemanticCode.value).then(() => {
    message.success(`${activeSemanticCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

</script>

<style scoped>
.text-glow-cyan {
  text-shadow: 0 0 12px rgba(6, 182, 212, 0.4);
}

.search-page h1 {
  text-wrap: balance;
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

/* 平板/窄桌面（sm 横排起）：源码展台标题被右侧页签挤成一字一行竖排，末尾页签与「复制代码」被裁；改为上下排列并允许页签行换行 */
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
}

.keyboard-select-card:focus-visible,
button:focus-visible,
a[href]:focus-visible,
:deep(button.n-button:focus-visible),
:deep(a.n-button:focus-visible),
:deep(.n-switch[role="switch"]:focus-visible),
:deep(.n-slider-handle:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

.search-hit-mark {
  background-color: rgba(34, 211, 238, 0.24);
  color: #e0f2fe;
  padding: 0 0.125rem;
  border-radius: 0.2rem;
}

@media (prefers-color-scheme: light) {
  .keyboard-select-card:focus-visible,
  button:focus-visible,
  a[href]:focus-visible,
  :deep(button.n-button:focus-visible),
  :deep(a.n-button:focus-visible),
  :deep(.n-switch[role="switch"]:focus-visible),
  :deep(.n-slider-handle:focus-visible) {
    outline-color: #1d4ed8;
  }

  .search-hit-mark {
    background-color: #fef08a;
    color: #0f172a;
    -webkit-text-fill-color: #0f172a;
  }

  .search-page .search-chip-btn:hover {
    color: #0e7490 !important;
    border-color: #0284c7 !important;
    background-color: #e0f2fe !important;
  }

  .search-page .search-cat-btn[aria-pressed="false"]:hover {
    color: #0f172a !important;
    background-color: #e2e8f0 !important;
  }

  .search-page .group:hover h3 {
    color: #0e7490 !important;
  }

  .search-page a[class*="hover:text-cyan-200"]:hover {
    color: #0e7490 !important;
    background-color: rgba(14, 116, 144, 0.1) !important;
  }
}


.search-pagination :deep(.n-pagination-item:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .search-pagination :deep(.n-pagination-item:focus-visible) {
    outline-color: #1d4ed8;
  }
}

@media (prefers-color-scheme: dark) {
  .search-page .search-warp-action,
  .search-page .search-warp-action :deep(.n-button__content) {
    color: #020617 !important;
    -webkit-text-fill-color: #020617 !important;
  }
}


/* 完整显示下拉框当前选中项 */
.search-page :deep(.n-select .n-base-selection-label) { height: auto; min-height: 28px; }
.search-page :deep(.n-select .n-base-selection-input) { overflow: visible; min-width: 0; }
.search-page :deep(.n-select .n-base-selection-input__content) {
  white-space: normal; overflow: visible; text-overflow: clip; overflow-wrap: anywhere;
}

.search-page :deep(.global-search-input) {
  min-height: 40px;
  height: auto;
}
.search-page :deep(.global-search-input .n-input-wrapper) {
  min-height: 40px;
  padding-top: 6px;
  padding-bottom: 6px;
  box-sizing: border-box;
  align-items: center;
}
.search-page :deep(.global-search-input .n-input__input) {
  min-width: 0;
  min-height: 28px;
}
.search-page :deep(.global-search-input .n-input__input-mirror) {
  height: 28px;
  line-height: 28px;
}
.search-page .global-search-input:not(.n-input--empty) :deep(.n-input__input-mirror) {
  height: 28px;
}
.search-page .global-search-input.n-input--empty :deep(.n-input__input-mirror) {
  display: none;
}
.search-page :deep(.global-search-input .n-input__placeholder) {
  position: relative !important;
  inset: auto !important;
  min-width: 0;
  height: auto;
  min-height: 28px;
  padding: 0;
  white-space: normal !important;
  overflow: visible !important;
  overflow-wrap: anywhere;
  line-height: 1.45;
}

</style>
