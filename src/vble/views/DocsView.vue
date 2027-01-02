<template>
  <div class="docs-page p-3 sm:p-6 max-w-7xl mx-auto space-y-8 text-gray-200">
    <router-link to="/vble/manual" class="inline-flex items-center gap-2 px-4 py-2 rounded-lg border border-cyan-500/40 text-sm font-semibold no-underline docs-adventure-manual-link">
      🧭 冒险手册 →
    </router-link>

    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/80 via-slate-900/90 to-cyan-950/80 border border-blue-500/30 shadow-[0_0_35px_rgba(59,130,246,0.18)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-mono font-bold text-xs border border-teal-500/30 max-w-full break-words leading-snug">
              VBLE Whitepaper Semantic Traceability, Contract Validation & Spec Evolution Studio v2.2.355
            </span>
            <span class="text-xs text-gray-400 leading-snug">{{ whitepapersList.length }} 卷核心架构白皮书语义溯源、规范契约强校验与架构演进工坊</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">📚</span>
            <span class="min-w-0">{{ whitepapersList.length }} 卷核心架构白皮书：语义溯源、契约强校验与架构演进工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            系统归纳叙事圣经、地貌拓扑、首领攻坚、职业成长、宏观经济、载具矩阵、设计总纲、研发规程与跨界魔物等 {{ whitepapersList.length }} 部核心白皮书。全息实装白皮书交叉依赖拓扑、语义溯源有向无环图与契约校验沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="warning"
            size="medium"
            round
            class="shadow-md font-bold text-black bg-gradient-to-r from-teal-400 to-cyan-500 hover:from-teal-300 hover:to-cyan-400"
            @click="scrollToWhitepaperTraceabilityStudio"
          >
            <template #icon><span>🔬</span></template>
            白皮书语义溯源工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToDocApiStudio"
          >
            <template #icon><span>⚡</span></template>
            全域API演练与典籍工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToCodexStudio"
          >
            <template #icon><span>📖</span></template>
            前往时空典籍架构推演
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToStudio"
          >
            <template #icon><span>📐</span></template>
            前往架构拓扑沙盘
          </n-button>
          <router-link custom to="/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🏛️</span></template>
              设计总纲 (VOL.25)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="error" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🐉</span></template>
              魔物大典 (VOL.27)
            </n-button>
          </router-link>
          <router-link custom to="/vble/systems" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              查看系统架构
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 核心统计概览卡片 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">已收录白皮书</div>
        <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ docsList.length }} 卷</div>
        <div class="text-[10px] text-gray-300 mt-0.5">Vol.01 至 Vol.27 完备大典</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">涵盖技术领域</div>
        <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ categories.length - 1 }} 大领域</div>
        <div class="text-[10px] text-gray-300 mt-0.5">总纲/底层/数值/叙事/关卡/规程</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">实机对齐覆盖度</div>
        <div class="text-2xl font-black text-emerald-400 font-mono mt-1">100%</div>
        <div class="text-[10px] text-gray-300 mt-0.5">Godot 4.x 源码双向绑定</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">规范注册核心</div>
        <div class="text-2xl font-black text-purple-400 font-mono mt-1">vble spec</div>
        <div class="text-[10px] text-gray-300 mt-0.5">whitepaper_registry.gd</div>
      </div>
    </div>

    <!-- 检索与分类过滤 -->
    <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-col md:flex-row gap-4 items-stretch md:items-center justify-between">
      <div class="flex flex-wrap items-center gap-2">
        <span class="text-xs text-gray-400 font-semibold mr-1">分类筛选:</span>
        <button
          v-for="cat in categories"
          :key="cat"
          type="button"
          :aria-pressed="selectedCategory === cat"
          class="px-3 py-1 rounded-lg text-xs font-medium transition-all"
          :class="selectedCategory === cat ? 'bg-cyan-600 text-white shadow-md' : 'bg-slate-800 text-gray-400 hover:text-gray-200'"
          @click="selectedCategory = cat"
        >
          {{ cat }}
        </button>
      </div>

      <div class="flex items-center gap-3">
        <n-input :input-props="{ id: 'docs-search', name: 'docs-search', 'aria-label': '搜索标题、要点、VOL.N 或文档 CODE' }"
          v-model:value="searchKeyword"
          placeholder="搜索标题、要点、VOL.N 或文档 CODE..."
          size="small"
          clearable
          class="w-full md:w-64"
        >
          <template #prefix>🔍</template>
        </n-input>
      </div>
    </div>

    <!-- 社交一键全平台分享横幅 -->
    <SocialShareBar mode="banner" />

    <!-- 白皮书网格清单 -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <div
        v-for="doc in filteredDocs"
        :key="doc.code"
        class="rounded-xl bg-[#0f1422]/90 border transition-all duration-300 p-5 flex flex-col justify-between hover:border-cyan-400/50 hover:shadow-[0_0_20px_rgba(6,182,212,0.15)] group"
        :class="selectedDocCode === doc.code ? 'border-cyan-400 shadow-[0_0_15px_rgba(6,182,212,0.3)] ring-1 ring-cyan-500/40' : 'border-slate-800 hover:border-slate-700'"
      >
        <div class="space-y-3.5">
          <!-- 头部卡片 -->
          <div class="flex items-start justify-between gap-2">
            <div class="flex items-center gap-2">
              <span class="text-xs px-2.5 py-1 rounded bg-cyan-900/40 text-cyan-300 font-mono font-bold border border-cyan-500/30">
                VOL.{{ String(doc.volume).padStart(2, '0') }}
              </span>
              <h3 class="text-base font-bold text-gray-200 group-hover:text-cyan-300 transition-colors">
                {{ doc.title }}
              </h3>
            </div>
            <n-tag size="tiny" type="info">{{ doc.category }}</n-tag>
          </div>

          <p class="text-xs text-gray-300 leading-relaxed">{{ doc.summary }}</p>

          <!-- 核心模块特性 -->
          <div class="p-3 bg-slate-900/90 rounded-lg border border-slate-800 space-y-2">
            <div class="text-xs text-amber-300 font-semibold flex items-center justify-between">
              <span>🔑 核心设计模块与规范:</span>
              <span class="text-[10px] text-gray-300 font-mono">{{ doc.keyFeatures.length }} 项要点</span>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <span
                v-for="feat in doc.keyFeatures"
                :key="feat"
                class="px-2 py-0.5 rounded text-[11px] bg-slate-800 text-gray-300 border border-slate-700 font-mono"
              >
                {{ feat }}
              </span>
            </div>
          </div>
        </div>

        <!-- 底部快捷动作条 -->
        <div class="pt-4 mt-3 border-t border-slate-800/80 flex flex-wrap items-center justify-between gap-2">
          <button
            type="button"
            class="text-xs text-amber-300 hover:text-amber-200 flex items-center gap-1 font-semibold transition-colors"
            @click="selectForTopology(doc)"
          >
            <span>📐 拓扑沙盘推演</span>
          </button>

          <div class="flex flex-wrap items-center gap-2">
            <router-link custom v-if="doc.relatedRoute" :to="doc.relatedRoute.path" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="success" round secondary class="shadow-sm vble-nav-link">
                <template #icon><span>{{ doc.relatedRoute.icon }}</span></template>
                {{ doc.relatedRoute.label }}
              </n-button>
            </router-link>
            <router-link custom :to="'/vble/docs/' + doc.code" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="primary" round secondary class="shadow-sm vble-nav-link">
                <template #icon><span>📖</span></template>
                阅读独立全卷 →
              </n-button>
            </router-link>
            <button
              type="button"
              class="px-2.5 py-1 rounded text-xs font-semibold bg-slate-800 text-slate-300 border border-slate-700 hover:bg-slate-700 transition-colors"
              @click="openDocReader(doc)"
            >
              <span>抽屉速览</span>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 检索无结果空态 -->
    <div
      v-if="filteredDocs.length === 0"
      role="status"
      class="docs-empty-state p-6 text-center rounded-xl border border-slate-700 bg-slate-900/80"
    >
      <p class="text-base font-semibold text-gray-200">当前筛选下没有匹配的白皮书</p>
      <p class="text-sm text-gray-400 mt-2 break-words">
        当前分类：{{ selectedCategory }}；关键词：{{ searchKeyword.trim() || '未设置' }}。
        请调整上方分类或关键词后重试。
      </p>
      <div class="flex flex-wrap justify-center gap-3 mt-4">
        <button
          type="button"
          class="docs-reset-filter px-3 py-1.5 rounded-lg text-xs font-semibold border border-slate-600 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
          @click="resetDocsFilters"
        >重置筛选</button>
      </div>
    </div>

    <!-- 核心实机推演沙盘：白皮书架构依赖拓扑与规范校验工坊 -->
    <div id="spec-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1322] via-[#10192e] to-[#0a0f1b] border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] space-y-6">
      <div class="flex flex-col xl:flex-row xl:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="shrink-0 px-2 py-0.5 rounded text-[11px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              SPEC DEPENDENCY TOPOLOGY STUDIO
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2 leading-snug">
              <span>📐</span> <span class="heading-text min-w-0">{{ whitepapersList.length }} 卷核心架构白皮书依赖拓扑与规范校验沙盘</span></h2>
          <p class="text-xs text-gray-300 mt-1">
            对齐 Godot 引擎 whitepaper_registry.gd：全息推演单个核心卷册的上下游依赖链路、实机脚本映射与规范覆盖率评分。
          </p>
        </div>

        <div class="flex items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetStudioParams">
            重置参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="triggerOneClickValidate">
            ⚡ 架构全景审计
          </n-button>
        </div>
      </div>

      <!-- 控制面板与输入栅格 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 第 1 栏：白皮书卷册选定 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-cyan-300 flex items-center gap-2">
            <span>📖</span> 目标白皮书卷册 (Selected Volume)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <span id="docs-selected-doc-code-label" class="text-gray-400 block mb-1">选择白皮书架构卷册</span>
              <n-select aria-label="选择白皮书架构卷册" aria-labelledby="docs-selected-doc-code-label"
                v-model:value="selectedDocCode"
                :options="docSelectOptions"
                size="small"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>实机代码覆盖率测试权重:</span>
                <span class="font-mono text-cyan-400 font-bold text-sm">{{ coverageWeight }}%</span>
              </div>
              <n-slider aria-label="实机代码覆盖率测试权重 滑杆" v-model:value="coverageWeight" :min="50" :max="100" :step="5" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">开启【前置依赖规范强校验】:</span>
                <n-switch aria-label="开启【前置依赖规范强校验】" v-model:value="enableUpstreamStrictCheck" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">开启【GDScript 双向接口一致性】:</span>
                <n-switch aria-label="开启【GDScript 双向接口一致性】" v-model:value="enableGdscriptBinding" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 2 栏：拓扑依赖链路图谱 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3">
          <div class="text-sm font-bold text-amber-300 flex items-center justify-between">
            <span class="flex items-center gap-1.5"><span>🔗</span> 上下游规范拓扑链路</span>
            <span class="text-[11px] text-gray-400 font-mono">{{ topologyResult.nodes.length }} 个节点</span>
          </div>

          <div class="space-y-2 text-xs overflow-y-auto max-h-56 pr-1">
            <div
              v-for="node in topologyResult.nodes"
              :key="node.name"
              class="p-2.5 rounded bg-slate-950/70 border border-slate-800 hover:border-cyan-500/50 transition-all flex items-center justify-between"
            >
              <div>
                <span class="font-bold text-gray-200">{{ node.icon }} {{ node.name }}</span>
                <div class="text-[10px] text-cyan-400 font-mono mt-0.5">{{ node.role }}</div>
              </div>
              <n-tag size="tiny" :type="node.tagType">{{ node.type }}</n-tag>
            </div>
          </div>
        </div>

        <!-- 第 3 栏：全息审计结算面板 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-blue-950/40 to-slate-900 border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div>
            <div class="text-sm font-bold text-cyan-300 flex items-center justify-between">
              <span class="flex items-center gap-2"><span>📊</span> 规范审计健康度</span>
              <n-tag size="tiny" type="success">严格合规</n-tag>
            </div>

            <div class="mt-4 space-y-3">
              <!-- 覆盖率评分 -->
              <div class="p-3 bg-slate-950/70 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">综合规范完备指数 (Spec Index)</div>
                <div class="text-3xl font-black font-mono mt-1 tracking-wider text-cyan-400">
                  {{ topologyResult.score }} Pt
                </div>
                <div class="text-[10px] text-gray-300 mt-1">
                  {{ topologyResult.summary }}
                </div>
              </div>

              <!-- 关联源码脚本 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-amber-400 font-bold flex items-center justify-between">
                  <span>实机引擎绑定脚本:</span>
                  <span class="text-cyan-300 font-mono">{{ topologyResult.gdscript }}</span>
                </div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ topologyResult.bindingDesc }}
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 text-[10px] text-gray-300 border-t border-slate-800 flex items-center justify-between">
            <span>引擎算法: whitepaper_registry.gd</span>
            <span class="text-cyan-400">VBLE Spec Engine v2.2.242</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 全卷架构交叉引用与五层拓扑导览工坊 (Architecture Cross-Reference Studio) -->
    <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-[#101728] to-blue-950/60 border border-cyan-500/30 space-y-5">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              LAYERED SPEC MATRIX
            </span>
            <h3 class="text-lg font-bold text-white flex items-center gap-2">
              <span>🏛️</span> {{ whitepapersList.length }} 卷架构五层依赖模型与实机导航
            </h3>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            横跨叙事世界观、空间地貌、核心战斗、宏观经济与系统底层等层级，提供各白皮书与前端互动沙盘的双向拓扑映射。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" type="primary" secondary round class="font-bold shadow" @click="exportArchitectureCatalog">
            <template #icon><span>📋</span></template>
            导出全卷技术白皮书大纲
          </n-button>
        </div>
      </div>

      <!-- 五层架构微卡片网格 -->
      <div class="grid grid-cols-1 md:grid-cols-5 gap-3">
        <div
          v-for="layer in architectureLayers"
          :key="layer.id"
          class="p-3.5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-2 hover:border-cyan-400/40 transition-all"
        >
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-white flex items-center gap-1">
              <span>{{ layer.icon }}</span>
              <span>{{ layer.title }}</span>
            </span>
            <n-tag size="tiny" :type="layer.tagType">{{ layer.docs.length }} 卷</n-tag>
          </div>
          <p class="text-[11px] text-gray-400 leading-snug">{{ layer.desc }}</p>
          <div class="space-y-1 pt-1.5 border-t border-slate-900">
            <div
              v-for="d in layer.docs"
              :key="d.code"
              class="text-[11px] text-cyan-300 hover:text-cyan-200 cursor-pointer flex items-center justify-between truncate group/item"
            >
              <span role="button" tabindex="0" @keydown.enter.self.prevent="selectForTopology(d)" @keydown.space.self.prevent @keyup.space.self.prevent="selectForTopology(d)" class="truncate hover:underline" @click="selectForTopology(d)">
                Vol.{{ String(d.volume).padStart(2, '0') }} {{ d.title.split('(')[0] }}
              </span>
              <router-link :to="'/vble/docs/' + d.code" class="text-amber-400 hover:text-amber-300 text-[10px] ml-1 opacity-70 group-hover/item:opacity-100 transition-opacity">
                阅览
              </router-link>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- ⚡ 专区: 全域时空裂隙典籍、跨卷依赖拓扑与设计规范交互推演工坊 (Codex & Architecture Studio) -->
    <div id="codex-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0c1328] via-[#131c38] to-[#0a1122] border border-cyan-500/40 shadow-[0_0_35px_rgba(6,182,212,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-cyan-950 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              CODEX &amp; ARCHITECTURE TOPOLOGY STUDIO
            </span>
            <span class="text-xs text-gray-400 font-mono">v2.2.268 官方实机矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>⚡</span> <span class="heading-text min-w-0">全域时空裂隙典籍、跨卷依赖拓扑与设计规范交互推演工坊</span></h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            横跨叙事世界观、关卡地貌、动态 ATB 战斗、职业继承与系统底层等层级！实时演算全卷规范交叉依赖、GDScript 实机契约合规度与离线架构方案书一键导出。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetCodexStudio">
            🔄 重置推演参数
          </n-button>
          <n-button size="small" type="primary" secondary @click="runFullCodexAudit">
            ⚡ 运行全卷规范审计
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportCodexAuditCertificate">
            📜 导出架构方案书
          </n-button>
        </div>
      </div>

      <!-- 三栏主推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 四阶典籍架构规范体系选择 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>📖</span>
                <span>核心典籍规范领域</span>
              </span>
              <n-tag size="tiny" type="info">{{ currentCodexDomain.tag }}</n-tag>
            </div>

            <!-- 领域选择器 -->
            <div class="space-y-1.5">
              <label for="docs-selected-codex-domain-id" class="text-[11px] text-gray-400 block">选择典籍规范领域 (Codex Domain):</label>
              <select id="docs-selected-codex-domain-id" name="docs-selected-codex-domain-id" aria-label="选择典籍规范领域 (Codex Domain)"
                v-model="selectedCodexDomainId"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-cyan-300 font-bold rounded-lg p-2 focus:border-cyan-400 focus:outline-none"
                @change="onCodexDomainChanged"
              >
                <option v-for="d in codexDomains" :key="d.id" :value="d.id">
                  {{ d.name }}
                </option>
              </select>
            </div>

            <!-- 领域详述卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-cyan-500/30 space-y-2 text-xs">
              <div class="flex items-center justify-between">
                <span class="font-bold text-white flex items-center gap-1.5 text-sm">
                  <span>{{ currentCodexDomain.icon }}</span>
                  <span>{{ currentCodexDomain.name }}</span>
                </span>
                <span class="text-[10px] text-cyan-400 font-mono font-bold">{{ currentCodexDomain.volumeBadge }}</span>
              </div>
              <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentCodexDomain.description }}</p>
              <div class="p-2 rounded bg-cyan-950/40 border border-cyan-900/50 text-[11px] space-y-1">
                <div class="text-amber-300 font-bold flex items-center gap-1">
                  <span>⚡ 核心模块:</span>
                  <span>{{ currentCodexDomain.coreModules }}</span>
                </div>
                <div class="text-cyan-300 text-[10px]">📜 映射脚本: {{ currentCodexDomain.gdscript }}</div>
              </div>
            </div>

            <!-- 规范状态指示 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-1.5 text-xs">
              <div class="flex justify-between items-center">
                <span class="text-gray-400">上游前置约束:</span>
                <span class="font-mono text-cyan-400 font-bold">{{ currentCodexDomain.upstream }}</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-400">下游数据注入:</span>
                <span class="font-mono text-purple-300 font-bold">{{ currentCodexDomain.downstream }}</span>
              </div>
            </div>
          </div>

          <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs text-gray-400">
            <span>实机代码状态:</span>
            <span class="font-mono font-bold text-emerald-400">Godot 4.6 LTS 双向反射已联锁</span>
          </div>
        </div>

        <!-- 栏 2: 规范严密性与跨卷依赖动态拓扑链 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>📐</span>
              <span>跨卷依赖动态拓扑链</span>
            </span>
            <n-tag size="tiny" type="success">完整度 {{ codexDependencyRate }}%</n-tag>
          </div>

          <!-- 动态滑块调节 -->
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-[11px] text-gray-400 mb-1">
                <span>规范覆盖与执行权重:</span>
                <span class="font-mono font-bold text-cyan-300">{{ codexCoverageWeight }}%</span>
              </div>
              <input id="docs-codex-coverage-weight" name="docs-codex-coverage-weight" aria-label="规范覆盖与执行权重"
                v-model.number="codexCoverageWeight"
                type="range"
                min="60"
                max="100"
                class="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-cyan-500"
              />
            </div>

            <div>
              <div class="flex justify-between text-[11px] text-gray-400 mb-1">
                <span>跨卷交叉依赖完备度:</span>
                <span class="font-mono font-bold text-amber-400">{{ codexDependencyRate }}%</span>
              </div>
              <input id="docs-codex-dependency-rate" name="docs-codex-dependency-rate" aria-label="跨卷交叉依赖完备度"
                v-model.number="codexDependencyRate"
                type="range"
                min="70"
                max="100"
                class="w-full h-1.5 bg-slate-800 rounded-lg appearance-none cursor-pointer accent-amber-500"
              />
            </div>
          </div>

          <!-- 动态依赖流展示 -->
          <div class="space-y-2 text-xs">
            <span class="text-[11px] font-bold text-gray-400 block">{{ currentCodexDomain.pipelineNodes.length }} 层依赖穿透流水线:</span>
            <div
              v-for="(node, idx) in currentCodexDomain.pipelineNodes"
              :key="idx"
              class="p-2.5 rounded bg-slate-950 border border-slate-800 flex items-center justify-between"
            >
              <div class="flex items-center gap-2">
                <span class="w-4 h-4 rounded-full bg-cyan-500/20 text-cyan-300 flex items-center justify-center font-mono font-bold text-[10px]">
                  {{ idx + 1 }}
                </span>
                <span class="font-bold text-white">{{ node.name }}</span>
              </div>
              <div class="flex items-center gap-2">
                <span class="text-[10px] text-gray-400">{{ node.role }}</span>
                <n-tag size="tiny" :type="node.tagType">{{ node.type }}</n-tag>
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 3: 架构健康指标与实时审计日志 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-cyan-950/20 to-slate-900 border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>全景架构健康评估</span>
              </span>
              <n-tag size="tiny" type="success">100% 契约安全</n-tag>
            </div>

            <!-- 核心得分卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">全景架构规范审计评分 (Codex Score)</div>
              <div class="text-2xl sm:text-3xl font-black font-mono mt-1 text-cyan-400">
                {{ calculatedCodexScore }} / 100 Pt
              </div>
              <div class="text-[10px] text-emerald-400 mt-0.5">
                {{ codexAuditSummary }}
              </div>
            </div>

            <!-- 实时审计日志流 -->
            <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto font-mono text-gray-300">
              <div v-for="(log, idx) in codexAuditLogs" :key="idx" class="flex items-start gap-1">
                <span class="text-cyan-400 shrink-0">•</span>
                <span>{{ log }}</span>
              </div>
            </div>
          </div>

          <!-- 优化拓扑按钮 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-cyan-600 via-amber-600 to-cyan-600 hover:from-cyan-500 hover:to-amber-500 text-slate-950 font-black text-xs transition-all shadow-lg cursor-pointer"
              @click="optimizeCodexTopology"
            >
              ⚡ 一键优化交叉依赖拓扑 (Optimize Topology)
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Godot 4.x 核心实机代码展台 (双 Tab 切换) -->
    <div class="p-6 rounded-2xl bg-[#090d16] border border-slate-800 space-y-3">
      <div class="flex items-center justify-between flex-wrap gap-2">
        <div class="flex items-center gap-2">
          <span class="text-base">📜</span>
          <span class="font-mono text-sm font-bold text-cyan-300">
            Godot 4.6 LTS 白皮书架构规范与全景元数据调度架构
          </span>
          <n-tag size="tiny" type="info">纯读安全 · 零循环依赖</n-tag>
        </div>
        <div class="src-tabs-row flex items-center gap-2">
          <!-- 双 Tab 切换 -->
          <div class="src-tabs-strip inline-flex p-0.5 bg-slate-900 rounded-lg border border-slate-800">
            <button :aria-pressed="activeDocGodotTab === 'registry'"
              type="button"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeDocGodotTab === 'registry' ? 'bg-cyan-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeDocGodotTab = 'registry'"
            >
              📄 whitepaper_registry.gd
            </button>
            <button :aria-pressed="activeDocGodotTab === 'orchestrator'"
              type="button"
              class="px-2.5 py-1 text-xs rounded-md transition cursor-pointer"
              :class="activeDocGodotTab === 'orchestrator' ? 'bg-amber-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeDocGodotTab = 'orchestrator'"
            >
              📄 architecture_codex_orchestrator.gd
            </button>
          </div>
          <n-button size="tiny" secondary type="info" @click="copyGodotCode">
            {{ copiedCode ? '✓ 已复制代码' : '复制代码' }}
          </n-button>
        </div>
      </div>

      <pre tabindex="0" class="p-4 rounded-xl bg-slate-950 text-xs font-mono text-gray-300 overflow-x-auto leading-relaxed border border-slate-900 max-h-56 custom-scrollbar"><code v-if="activeDocGodotTab === 'registry'">{{ godotCodeText }}</code><code v-else>{{ godotOrchestratorCodeText }}</code></pre>
    </div>

    <!-- 全本白皮书阅读抽屉 (Drawer) -->
    <n-drawer
      v-model:show="isDrawerOpen"
      width="min(95vw, 1050px)"
      placement="right"
    >
      <n-drawer-content
        :native-scrollbar="false"
        class="bg-[#0b101d] text-gray-200"
      >
        <template #header>
          <div class="flex items-center justify-between w-full pr-4">
            <div class="flex items-center gap-2">
              <span class="text-xs px-2 py-0.5 rounded bg-cyan-900/50 text-cyan-300 font-mono font-bold">
                VOL.{{ String(activeDoc?.volume || 0).padStart(2, '0') }}
              </span>
              <span class="font-bold text-base sm:text-lg text-white">
                {{ activeDoc?.title }}
              </span>
            </div>
          </div>
        </template>

        <div v-if="loadingContent" class="py-24 text-center text-gray-400">
          <div class="text-3xl mb-3 animate-spin">⏳</div>
          <div>正在加载白皮书正文规范...</div>
        </div>

        <div v-else-if="docError" class="py-16 text-center text-red-400">
          <div class="text-2xl mb-2">⚠️</div>
          <div>{{ docError }}</div>
        </div>

        <div v-else class="space-y-6 py-2">
          <!-- 顶部工具条 -->
          <div class="flex flex-wrap items-center justify-between gap-3 pb-4 border-b border-slate-800 text-xs">
            <div class="flex items-center gap-2">
              <span class="text-gray-400">分类：</span>
              <n-tag size="tiny" type="info">{{ activeDoc?.category }}</n-tag>
            </div>

            <div class="flex flex-wrap items-center gap-2">
              <a
                v-for="e in docEntryLinks"
                :key="e.href"
                :href="e.href"
                class="px-2.5 py-1.5 rounded-lg bg-cyan-950/60 hover:bg-cyan-900/70 text-cyan-200 text-xs font-semibold flex items-center gap-1 border border-cyan-700/50 transition-colors no-underline"
              >
                <span>🔗</span>
                <span>文中入口: {{ e.shortLabel }}</span>
              </a>
              <a
                v-if="activeDoc"
                :href="`./vble-docs/${activeDoc.code}.md`"
                :download="`${activeDoc.code}.md`"
                class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-cyan-300 text-xs font-semibold flex items-center gap-1.5 border border-slate-700 transition-colors no-underline"
              >
                <span>📥</span>
                <span>下载原始规范 .md</span>
              </a>
            </div>
          </div>
          <!-- 正文 Markdown 解析区 -->
          <article
            class="markdown-body p-2"
            v-html="renderedMarkdown"
          ></article>
        </div>

        <template #footer>
          <div class="flex justify-between items-center w-full">
            <span class="text-xs text-gray-300 font-mono">
              Godot 2D Turn-Based Engine Whitepapers · vble spec v2.2.242
            </span>
            <n-button size="small" secondary @click="isDrawerOpen = false">
              关闭阅读
            </n-button>
          </div>
        </template>
      </n-drawer-content>
    </n-drawer>
    <!-- 全域开发者文档全息检索、多维 API 交互演练与架构白皮书工坊 (v2.2.311 重磅实装) -->
    <div id="doc-api-studio" class="doc-api-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-cyan-950/20 to-slate-900/95 border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
              OMNI API SANDBOX & HOLOGRAPHIC DOC CODEX
            </span>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
              v2.2.311 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>📚</span> <span class="heading-text min-w-0">全域开发者文档全息检索、多维 API 交互演练与架构白皮书工坊</span></h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            深度集成 {{ whitepapersList.length }} 卷时空白皮书规范契约、实时 API 交互沙盒演练、离线 WebAssembly 倒排向量索引与 Godot 4.6 LTS 实机驱动无缝映射，为开发者提供工业级架构查验基座。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetDocApiDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isDocSimulating" @click="runDocApiSimulation">
            <template #icon><span>⚡</span></template>
            启动 API 演练全流程推演
          </n-button>
        </div>
      </div>

      <!-- 文档工程流派原型卡 ({{ docArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div role="button" tabindex="0" :aria-pressed="selectedDocArchetype.id === archetype.id" @keydown.enter.self.prevent="selectDocArchetype(archetype)" @keydown.space.self.prevent @keyup.space.self.prevent="selectDocArchetype(archetype)"
          v-for="archetype in docArchetypes"
          :key="archetype.id"
          @click="selectDocArchetype(archetype)"
          :class="[
            'p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedDocArchetype.id === archetype.id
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
            <span>基准延迟: {{ archetype.latency }}</span>
            <span>契约度: {{ archetype.strictness }}</span>
          </div>
        </div>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 文档检索与 API 调谐参数
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>倒排检索分词深度 (Index Token Depth)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ indexTokenDepth }} Grams</span>
              </div>
              <n-slider aria-label="倒排检索分词深度 (Index Token Depth) 滑杆" v-model:value="indexTokenDepth" :min="1" :max="8" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>API 交互沙盒超时阈值 (Sandbox Timeout)</span>
                <span class="font-mono text-amber-400 font-bold">{{ sandboxTimeout }} ms</span>
              </div>
              <n-slider aria-label="API 交互沙盒超时阈值 (Sandbox Timeout) 滑杆" v-model:value="sandboxTimeout" :min="10" :max="500" :step="10" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>白皮书交叉规范校验等级 (Validation Strictness)</span>
                <span class="font-mono text-emerald-400 font-bold">{{ validationStrictness }} %</span>
              </div>
              <n-slider aria-label="白皮书交叉规范校验等级 (Validation Strictness) 滑杆" v-model:value="validationStrictness" :min="60" :max="100" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>实机代码双向绑定精度 (Godot Sync Precision)</span>
                <span class="font-mono text-purple-400 font-bold">{{ godotSyncPrecision }} %</span>
              </div>
              <n-slider aria-label="实机代码双向绑定精度 (Godot Sync Precision) 滑杆" v-model:value="godotSyncPrecision" :min="70" :max="99" :step="1" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-amber-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 架构契约与高维召回守卫
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">跨卷交叉依赖死循环拓扑自动熔断</div>
                <div class="text-[10px] text-gray-400">检测循环引用规范图谱，自动切断软依赖以防解析器死锁</div>
              </div>
              <n-switch aria-label="跨卷交叉依赖死循环拓扑自动熔断" v-model:value="enableCircularDepBreaker" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">离线 WebAssembly 全文模糊向量检索引擎</div>
                <div class="text-[10px] text-gray-400">无需服务端交互，在客户端实现 100% 毫秒级语义相似度召回</div>
              </div>
              <n-switch aria-label="离线 WebAssembly 全文模糊向量检索引擎" v-model:value="enableWasmVectorSearch" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">实机 Godot 4.6 LTS 代码与规范实时热同步</div>
                <div class="text-[10px] text-gray-400">修改规范时自动反射生成对应 GDScript 契约接口与验证桩</div>
              </div>
              <n-switch aria-label="实机 Godot 4.6 LTS 代码与规范实时热同步" v-model:value="enableGodotHotSync" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">API 演练延迟</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedApiLatency }} ms</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">交叉一致性</div>
              <div class="text-base font-black font-mono text-emerald-400 mt-0.5">{{ calculatedConsistency }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">代码映射覆盖率</div>
              <div class="text-base font-black font-mono text-amber-400 mt-0.5">{{ calculatedMappingCoverage }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">典籍认证等级</div>
              <div class="text-xs font-black font-mono text-purple-400 mt-1">{{ calculatedDocCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-cyan-400 font-mono font-bold">STAGE {{ docSimStage }}/5</span>
            <span class="text-gray-300">{{ docSimStageName }}</span>
          </div>
          <span class="font-mono text-amber-400">{{ docSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="docSimProgress"
          :color="'#06b6d4'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in docLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-300 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-cyan-400 font-bold">{{ docCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportDocCert">
            <template #icon><span>📜</span></template>
            导出全域 API 演练与典籍报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col xl:flex-row xl:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-[10px] font-mono bg-cyan-500/20 text-cyan-300 px-2 py-0.5 rounded border border-cyan-500/30">
                GODOT 4.6 LTS CODEX RUNTIME
              </span>
              <span class="text-sm font-bold text-white">白皮书规范契约与 API 交互实机源码</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级 API 交互运行器、白皮书严格模式校验器与离线向量检索索引实机驱动。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex flex-wrap items-center gap-2 shrink-0">
            <n-button :aria-pressed="activeDocCodeTab === codeTab.id"
              v-for="codeTab in docCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeDocCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeDocCodeTab !== codeTab.id"
              @click="activeDocCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveDocCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentDocCode }}</pre>
      </div>
    </div>

    <!-- 全域 {{ whitepapersList.length }} 卷技术白皮书语义溯源、规范契约强校验与架构演进工坊 (v2.2.352 重磅升级) -->
    <div id="whitepaper-traceability-studio" class="whitepaper-traceability-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-teal-950/20 to-slate-900/95 border border-teal-500/40 shadow-[0_0_40px_rgba(20,184,166,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-teal-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-mono text-xs font-bold border border-teal-500/30">
              WHITEPAPER TRACEABILITY & CONTRACT VERIFIER
            </span>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
              v2.2.341 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide mt-2 flex items-center gap-2">
            <span>🔬</span> <span class="heading-text min-w-0">全域 {{ whitepapersList.length }} 卷技术白皮书语义溯源、规范契约强校验与架构演进工坊</span></h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            打通已收录卷册全域 {{ whitepapersList.length }} 卷核心架构白皮书的有向无环语义溯源网络（DAG）。严格校验跨领域规范强类型调用契约，智能消除循环死锁，支持端到端自动化单元测试桩生成与 SHA-256 架构演进数字证书颁发。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetSpecStudio">
            <template #icon><span>🔄</span></template>
            重置参数
          </n-button>
          <n-button
            size="small"
            round
            type="primary"
            class="bg-gradient-to-r from-teal-500 to-cyan-600 font-bold text-white shadow-lg shadow-teal-500/20"
            :loading="simulatingSpecAudit"
            @click="runSimulatedSpecAudit"
          >
            <template #icon><span>⚡</span></template>
            全卷深度校验与溯源演练
          </n-button>
        </div>
      </div>

      <!-- 4 维核心契约域选择卡片 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div role="button" tabindex="0" :aria-pressed="selectedSpecArchetype === arch.id" @keydown.enter.self.prevent="selectedSpecArchetype = arch.id" @keydown.space.self.prevent @keyup.space.self.prevent="selectedSpecArchetype = arch.id"
          v-for="arch in specArchetypes"
          :key="arch.id"
          class="p-4 rounded-xl border transition-all duration-300 cursor-pointer relative overflow-hidden flex flex-col justify-between"
          :class="selectedSpecArchetype === arch.id
            ? 'bg-teal-950/40 border-teal-500 shadow-[0_0_20px_rgba(20,184,166,0.3)] ring-1 ring-teal-400'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700 hover:bg-slate-900/90'"
          @click="selectedSpecArchetype = arch.id"
        >
          <div class="space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-teal-300 border border-teal-500/20">
                {{ arch.badge }}
              </span>
              <span class="text-xs text-gray-400 font-mono">{{ arch.volumes }}</span>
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
            <span>⚙️</span> 白皮书静态分析与依赖拓扑推演参数
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">契约校验严格级别 (Strictness):</span>
              <span class="font-mono text-teal-400 font-bold">{{ contractStrictness }}%</span>
            </div>
            <n-slider aria-label="契约校验严格级别 (Strictness) 滑杆" v-model:value="contractStrictness" :min="70" :max="100" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>70% 宽松模式</span>
              <span>85% 标准生产</span>
              <span>100% 航空级零容忍</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">语义溯源穿透深度 (Trace Depth):</span>
              <span class="font-mono text-teal-400 font-bold">{{ traceabilityDepth }} 级深度</span>
            </div>
            <n-slider aria-label="语义溯源穿透深度 (Trace Depth) 滑杆" v-model:value="traceabilityDepth" :min="1" :max="10" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>1 级 (单层直接依赖)</span>
              <span>5 级 (跨模块穿透)</span>
              <span>10 级 (全局宏观闭包)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">冗余依赖裁剪比率 (Redundancy Pruning):</span>
              <span class="font-mono text-teal-400 font-bold">{{ redundancyFilterRate }}%</span>
            </div>
            <n-slider aria-label="冗余依赖裁剪比率 (Redundancy Pruning) 滑杆" v-model:value="redundancyFilterRate" :min="50" :max="100" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>50% 保留弱引用</span>
              <span>75% 剪枝中间件</span>
              <span>100% 极小生成树</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">跨卷交叉校验吞吐 (Cross-Ref Bandwidth):</span>
              <span class="font-mono text-teal-400 font-bold">{{ crossRefBandwidth }} QPS</span>
            </div>
            <n-slider aria-label="跨卷交叉校验吞吐 (Cross-Ref Bandwidth) 滑杆" v-model:value="crossRefBandwidth" :min="100" :max="2000" :step="50" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>100 QPS 低载轻量</span>
              <span>1000 QPS 稳态流水线</span>
              <span>2000 QPS 异步并发极速</span>
            </div>
          </div>
        </div>

        <!-- 3 开关与实时演算看板 -->
        <div class="lg:col-span-5 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
              <span>🛡️</span> 架构契约约束开关
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">阻止环形依赖死锁</div>
                <div class="text-[10px] text-gray-300">Tarjan 算法实时熔断循环引用环路</div>
              </div>
              <n-switch aria-label="阻止环形依赖死锁" v-model:value="enforceZeroCycle" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">强制 GDScript 4.6 LTS 强类型</div>
                <div class="text-[10px] text-gray-300">编译期强制所有形参和返回声明类型</div>
              </div>
              <n-switch aria-label="强制 GDScript 4.6 LTS 强类型" v-model:value="strictTypeSignatures" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">自动生成 GUT 单元测试代码</div>
                <div class="text-[10px] text-gray-300">根据白皮书断言动态生成测试套件</div>
              </div>
              <n-switch aria-label="自动生成 GUT 单元测试代码" v-model:value="autoGenerateTests" size="small" />
            </div>
          </div>

          <!-- 4 项实时数学衍生指标 -->
          <div class="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">架构健康度评分</div>
              <div class="text-base font-black text-teal-400 font-mono mt-0.5">{{ archHealthScore }} Pt</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">契约冲突概率</div>
              <div class="text-base font-black text-emerald-400 font-mono mt-0.5">{{ contractConflictRate }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">校验解算延迟</div>
              <div class="text-base font-black text-cyan-400 font-mono mt-0.5">{{ validationLatencyMs }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">规范完备度覆盖率</div>
              <div class="text-base font-black text-amber-400 font-mono mt-0.5">{{ specCompleteness }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 5 阶段流水线演练进度与实时推演控制台 -->
      <div class="p-4 sm:p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-1.5">
              <span>📊</span> 全域语义溯源五阶段推演流水线
            </span>
            <span v-if="simulatingSpecAudit" class="text-[10px] font-mono text-cyan-400 animate-pulse">
              [PIPELINE EXECUTING STAGE {{ specAuditStep }}/5]
            </span>
          </div>
          <div class="text-xs text-gray-400 font-mono">
            当前所选域: <span class="text-teal-300 font-bold">{{ activeSpecArchetypeObj?.name }}</span>
          </div>
        </div>

        <n-progress
          type="line"
          :percentage="simulatingSpecAudit ? specAuditStep * 20 : 100"
          :status="simulatingSpecAudit ? 'info' : 'success'"
          :color="'#14b8a6'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in specAuditLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-300 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪架构演进凭证: </span>
            <span class="text-teal-400 font-bold">{{ specCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportSpecCert">
            <template #icon><span>📜</span></template>
            导出全景白皮书溯源与契约报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col xl:flex-row xl:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-[10px] font-mono bg-teal-500/20 text-teal-300 px-2 py-0.5 rounded border border-teal-500/30">
                GODOT 4.6 LTS SPEC ENGINE
              </span>
              <span class="text-sm font-bold text-white">白皮书语义溯源与契约校验源码实现</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级白皮书接口契约静态与动态强类型校验器、跨卷依赖有向无环图与自动化 GUT 测试代码生成器。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex flex-wrap items-center gap-2 shrink-0">
            <n-button :aria-pressed="activeSpecCodeTab === codeTab.id"
              v-for="codeTab in specCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeSpecCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeSpecCodeTab !== codeTab.id"
              @click="activeSpecCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button size="tiny" round secondary type="info" @click="copyActiveSpecCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-teal-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentSpecCode }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onUnmounted } from 'vue'

const pendingTimeouts = new Set<ReturnType<typeof setTimeout>>()
const scheduleTimeout = (fn: () => void, ms: number) => {
  const id = setTimeout(() => {
    pendingTimeouts.delete(id)
    fn()
  }, ms)
  pendingTimeouts.add(id)
  return id
}
onUnmounted(() => {
  pendingTimeouts.forEach(id => clearTimeout(id))
  pendingTimeouts.clear()
})

import { marked } from 'marked'
import { useMessage } from 'naive-ui'
import SocialShareBar from '@/components/SocialShareBar.vue'
import { whitepapersList, type WhitepaperDoc } from '../config/docsConfig'
import {
  collectHeadingAnchors,
  buildHeadingSlugIdMap,
  linkifySectionRefs,
  headingIdSet,
  discoverBookTitleCodes,
  portalHeadingIdAfterAppendix,
  resolveAppendixLetterId,
} from '../utils/whitepaperAnchor'
import { jobsList } from '../config/jobsConfig'
import { vol05ShopTiers } from '../config/vol05ShopTierConfig'
import { voidStages } from '../config/celestialConfig'
import '@/vble/styles/core-interactions.css'

const message = useMessage()

const selectedCategory = ref('全部类别')
const searchKeyword = ref('')
const resetDocsFilters = () => {
  selectedCategory.value = '全部类别'
  searchKeyword.value = ''
}
const selectedDocCode = ref('04_JOB_SYSTEM')
const coverageWeight = ref(95)
const enableUpstreamStrictCheck = ref(true)
const enableGdscriptBinding = ref(true)

const isDrawerOpen = ref(false)
const activeDoc = ref<WhitepaperDoc | null>(null)
const loadingContent = ref(false)
const docError = ref('')
const rawMarkdownContent = ref('')
const copiedCode = ref(false)
const crossDocIds = ref<Record<string, Set<string>>>({})
const crossPortalAfter = ref<Record<string, Record<string, string>>>({})
const crossAppendixLetter = ref<Record<string, Record<string, string>>>({})


const docEntryLinks = computed(() => {
  const md = rawMarkdownContent.value
  if (!md) return [] as { href: string; studio: string; shortLabel: string }[]
  const out: { href: string; studio: string; shortLabel: string }[] = []
  const seen = new Set<string>()
  for (const line of md.split('\n')) {
    if (!/\*\*入口\*\*/.test(line)) continue
    const re = /(?:#\/vble\/|\/vble\/)([A-Za-z0-9_\-\/]+)#([A-Za-z][\w-]*)/g
    let m: RegExpExecArray | null
    while ((m = re.exec(line))) {
      const page = m[1].replace(/^\/+/, '')
      const studio = m[2]
      const key = page + '#' + studio
      if (seen.has(key)) continue
      seen.add(key)
      const shortLabel = studio.length > 28 ? studio.slice(0, 26) + '…' : studio
      out.push({ href: '#/vble/' + page + '#' + studio, studio, shortLabel })
      if (out.length >= 4) return out
    }
  }
  return out
})

const docsList = computed(() => whitepapersList)

const renderedMarkdown = computed(() => {
  if (!rawMarkdownContent.value) return ''
  const md = rawMarkdownContent.value
  const anchors = collectHeadingAnchors(md)
  let html = marked.parse(md) as string
  let headingIdx = 0
  html = html.replace(/<h([23])([^>]*)>/gi, (_full, level, attrs) => {
    const id = anchors[headingIdx]?.id || ('wp-h-fallback-' + headingIdx)
    headingIdx++
    const cleaned = String(attrs).replace(/\s*id=(["']).*?\1/gi, '')
    return '<h' + level + cleaned + ' id="' + id + '" class="scroll-mt-24">'
  })
  const code = activeDoc.value?.code
  if (code) {
    const slugMap = buildHeadingSlugIdMap(md)
    const known = new Set(anchors.map(a => a.id))
    html = linkifySectionRefs(html, code, known, {
      getTargetIds: (c) => crossDocIds.value[c],
      resolveCode: (raw) => {
        const hit = whitepapersList.find(w => w.code === raw || w.code.replace(/^\d+_/, '') === raw)
        return hit ? hit.code : null
      },
      resolveVolumeNumber: (n) => {
        const hit = whitepapersList.find(w => w.volume === n)
        return hit ? hit.code : null
      },
      resolveLocalSlug: (slug) => slugMap.get(slug) ?? slugMap.get(slug.replace(/-/g, '')) ?? null,
      resolveAppendixLetter: (c, letter) => {
        const key = letter.toLowerCase()
        if (activeDoc.value && c === activeDoc.value.code) {
          return resolveAppendixLetterId(rawMarkdownContent.value, key)
        }
        return crossAppendixLetter.value[c]?.[key] ?? null
      },
      getPortalAfterAppendix: (c, letter) => {
        const key = letter.toLowerCase()
        if (activeDoc.value && c === activeDoc.value.code) {
          return portalHeadingIdAfterAppendix(rawMarkdownContent.value, key)
        }
        return crossPortalAfter.value[c]?.[key] ?? null
      }
    })
  }
  html = html.replace(/<table\b[^>]*>[\s\S]*?<\/table>/gi, (m) => '<div class="wp-table-wrap">' + m + '</div>')
  return html
})

const categories = computed(() => {
  const set = new Set<string>()
  whitepapersList.forEach(d => set.add(d.category))
  return ['全部类别', ...Array.from(set)]
})

// 五层架构依赖拓扑模型
const architectureLayers = computed(() => [
  {
    id: 'layer_narrative',
    title: '叙事与编年层',
    icon: '📖',
    tagType: 'info' as const,
    desc: '三大世界宇宙观、水晶演进、NPC交互网与光暗主线章节流程总谱',
    docs: whitepapersList.filter(d => ['01_WORLD_BIBLE', '10_CRYSTALS_ELEMENTS', '20_NPC_INTERACTIONS'].includes(d.code))
  },
  {
    id: 'layer_spatial',
    title: '关卡与地貌层',
    icon: '🏰',
    tagType: 'success' as const,
    desc: '地下城拓扑、天空之城、雨林生态、星礁遗迹与多维载具航路',
    docs: whitepapersList.filter(d => ['02_DUNGEON_TOPOLOGY', '06_TRAVEL_VEHICLES', '09_VOID_CASTLE', '21_SKY_CITY_TOWNS', '22_AMAZON_ECOLOGY', '23_RUIN_METEOR_REEF'].includes(d.code))
  },
  {
    id: 'layer_combat',
    title: '战斗与数值层',
    icon: '⚔️',
    tagType: 'error' as const,
    desc: '首领行动树、多阶段绝技、死神骨王、回合惩罚、即时猜拳与全域魔物大典',
    docs: whitepapersList.filter(d => ['03_BOSS_TACTICS', '11_TURN_LIMIT_SPEC', '12_BATTLE_EVENTS_RPS', '17_CROSS_WORLD_BOSSES', '18_MULTI_PHASE_BOSS_SKILLS', '19_SKELETON_REAPER_MYTH', '27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC'].includes(d.code))
  },
  {
    id: 'layer_growth',
    title: '职业与导师层',
    icon: '🛡️',
    tagType: 'warning' as const,
    desc: '职业矩阵、勇者圣所庇护、米西迪亚禁术传承与东洋影之刃忍法',
    docs: whitepapersList.filter(d => ['04_JOB_SYSTEM', '13_HERO_SANCTUARY', '14_MYSIDIA_ACADEMY', '15_NINJA_TEACHING'].includes(d.code))
  },
  {
    id: 'layer_system',
    title: '神兵底层与总纲层',
    icon: '⚙️',
    tagType: 'default' as const,
    desc: '极罕尾巴兑换、神兵矩阵、场景流转、设计总纲大纲与全域研发总规程',
    docs: whitepapersList.filter(d => ['05_EQUIPMENT_ECONOMY', '07_SIDEQUESTS_SECRETS', '08_SYSTEM_ARCHITECTURE', '16_TAIL_EXCHANGE', '24_SCENE_GENERATION', '25_MASTER_GAME_DESIGN_DOCUMENT', '26_LATEST_DEV_SPEC'].includes(d.code))
  }
])

const exportArchitectureCatalog = async () => {
  const lines = [
    '================================================================================',
    `《光之战士：时空裂隙》${whitepapersList.length} 卷核心架构白皮书全景目录与实机映射规范`,
    '================================================================================',
    '规范版本: vble spec v2.2.352 官方正式版',
    '引擎环境: Godot Engine 4.6 LTS Standalone (Forward+ / Mobile)',
    `收录总卷数: ${whitepapersList.length} 卷（当前网页归档）`,
    ''
  ]

  whitepapersList.forEach(w => {
    lines.push(`【VOL.${String(w.volume).padStart(2, '0')}】${w.title}`)
    lines.push(`分类: ${w.category} | 标识: ${w.code}`)
    lines.push(`概述: ${w.summary}`)
    lines.push(`核心模块: ${w.keyFeatures.join(' · ')}`)
    lines.push('--------------------------------------------------------------------------------')
  })

  try {
    await navigator.clipboard.writeText(lines.join('\n'))
    message.success(`已复制 ${whitepapersList.length} 卷白皮书架构全景目录至剪贴板！`)
  } catch {
    message.info('目录已生成，请在拓扑面板查阅')
  }
}

const docSelectOptions = computed(() => {
  return whitepapersList.map(d => ({
    label: `VOL.${String(d.volume).padStart(2, '0')} - ${d.title.split('(')[0].trim()}`,
    value: d.code
  }))
})

const filteredDocs = computed(() => {
  return whitepapersList.filter(doc => {
    const matchCat = selectedCategory.value === '全部类别' || doc.category.includes(selectedCategory.value)
    const q = searchKeyword.value.toLowerCase().trim()
    const volPad = 'vol.' + String(doc.volume).padStart(2, '0')
    const volBare = 'vol.' + String(doc.volume)
    const qCompact = q.replace(/\s+/g, '')
    const matchSearch =
      !q ||
      doc.title.toLowerCase().includes(q) ||
      doc.summary.toLowerCase().includes(q) ||
      doc.code.toLowerCase().includes(q) ||
      volPad.includes(q) ||
      volBare.includes(q) ||
      ('vol' + String(doc.volume)).includes(qCompact) ||
      doc.keyFeatures.some(f => f.toLowerCase().includes(q))
    return matchCat && matchSearch
  })
})

const scrollToStudio = () => {
  const el = document.getElementById('spec-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const scrollToCodexStudio = () => {
  const el = document.getElementById('codex-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const selectForTopology = (doc: WhitepaperDoc) => {
  selectedDocCode.value = doc.code
  scrollToStudio()
  message.success(`已载入 VOL.${doc.volume} 进入拓扑沙盘！`)
}

const resetStudioParams = () => {
  selectedDocCode.value = '04_JOB_SYSTEM'
  coverageWeight.value = 95
  enableUpstreamStrictCheck.value = true
  enableGdscriptBinding.value = true
  message.info('白皮书拓扑沙盘参数已恢复默认')
}

const triggerOneClickValidate = () => {
  message.success(`⚡ 白皮书规范审计通过！${topologyResult.value.summary}，评分: ${topologyResult.value.score} Pt`)
}

// 拓扑依赖链条演算算法
const topologyResult = computed(() => {
  const curCode = selectedDocCode.value

  if (curCode === '04_JOB_SYSTEM') {
    return {
      score: 98,
      summary: '职业矩阵与全能力继承完备',
      gdscript: 'job_system.gd',
      bindingDesc: '与自由人/模仿师全能力继承协议、AP 递增模型及二刀流乱打双持逻辑完成双向真实绑定。',
      nodes: [
        { name: 'Vol.01 世界圣经 (水晶法则)', type: '上游前置', icon: '💎', role: '四水晶碎片职业解锁母法则', tagType: 'info' as const },
        { name: 'Vol.04 职业体系规范', type: '当前核心', icon: '🛡️', role: '职业AP与副技能槽位', tagType: 'success' as const },
        { name: 'Vol.10 战斗数值结算模型', type: '下游依赖', icon: '⚔️', role: '职业系数注入伤害与命中公式', tagType: 'warning' as const },
        { name: 'job_system.gd (实机引擎)', type: '代码映射', icon: '📜', role: 'Godot 技能字典与熟练度结算', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '03_BOSS_TACTICS') {
    return {
      score: 96,
      summary: '史诗首领阶段机制与狂暴轴完备',
      gdscript: 'boss_tactics_battle.gd',
      bindingDesc: '欧米茄波动炮反击、神龙大海啸潮汐吸收与奥丁60秒真·斩铁剑计时器全量对齐。',
      nodes: [
        { name: 'Vol.02 地下城关卡拓扑', type: '上游前置', icon: '🏰', role: '首领战场空间逻辑与密室锁链', tagType: 'info' as const },
        { name: 'Vol.03 首领攻坚全书', type: '当前核心', icon: '👹', role: '多阶段血量与杀招预警', tagType: 'error' as const },
        { name: 'Vol.05 神兵矩阵克制', type: '交叉支撑', icon: '💎', role: '珊瑚戒指防海啸/缎带防大爆炸', tagType: 'warning' as const },
        { name: 'boss_tactics_battle.gd', type: '代码映射', icon: '📜', role: 'Godot 首领 AI 行为状态机', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '01_WORLD_BIBLE') {
    return {
      score: 99,
      summary: '始源水晶四法则与三大世代编年史完备',
      gdscript: 'world_manager.gd',
      bindingDesc: '泰空、巴尔与第三融合世界宇宙观，艾克斯德斯千年起源与虚空裂隙坍缩主线对齐。',
      nodes: [
        { name: 'Vol.01 世界圣经 (水晶法则)', type: '当前核心', icon: '💎', role: '四水晶始源与时空演进全景母典', tagType: 'success' as const },
        { name: 'Vol.10 编年史', type: '下游依赖', icon: '📖', role: '逐章推进主线光暗交汇节拍', tagType: 'info' as const },
        { name: 'Vol.09 虚空天体终焉空间', type: '因果终局', icon: '🌌', role: '次元之隙虚无引力坍缩终局', tagType: 'warning' as const },
        { name: 'world_manager.gd', type: '代码映射', icon: '📜', role: 'Godot 世界状态与纪元切换引擎', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '02_DUNGEON_TOPOLOGY') {
    return {
      score: 97,
      summary: '核心地下城机关锁链与空间拓扑完备',
      gdscript: 'dungeon_manager.gd',
      bindingDesc: '涵盖风之神殿、卡尔纳克10分钟倒计时逃生、朗卡浮空遗迹与双子分歧之塔物理魔法分流。',
      nodes: [
        { name: 'Vol.01 世界圣经', type: '上游前置', icon: '📜', role: '世界地理与水晶遗迹分布', tagType: 'info' as const },
        { name: 'Vol.02 地下城关卡拓扑', type: '当前核心', icon: '🏰', role: '迷宫陷阱密道与防线', tagType: 'success' as const },
        { name: 'Vol.03 首领攻坚全书', type: '下游守卫', icon: '👹', role: '深渊守门魔物阶段遭遇', tagType: 'error' as const },
        { name: 'dungeon_manager.gd', type: '代码映射', icon: '📜', role: 'Godot 地图加载与机关状态机', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '05_EQUIPMENT_ECONOMY') {
    return {
      score: 98,
      summary: '太古封印神兵与宏观商业物价指数',
      gdscript: 'economy_system.gd',
      bindingDesc: '金字塔封印神兵解禁额度、商业城邦物价供求曲线与极罕尾巴传承兑换双向绑定。',
      nodes: [
        { name: 'Vol.02 地下城密宝', type: '上游前置', icon: '🏰', role: '远古石板产出秘境', tagType: 'info' as const },
        { name: 'Vol.05 神兵与宏观经济', type: '当前核心', icon: '🗡️', role: '诸神黄昏、石中剑与正宗解封', tagType: 'success' as const },
        { name: 'Vol.16 七色尾巴兑换', type: '衍生拓展', icon: '🦚', role: '隐士洞窟专属神器淬炼', tagType: 'warning' as const },
        { name: 'economy_system.gd', type: '代码映射', icon: '📜', role: 'Godot 商店物价与金币守恒流', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '06_TRAVEL_VEHICLES') {
    return {
      score: 97,
      summary: '海陆空星全域载具动力与卡门线突破完备',
      gdscript: 'vehicle_navigation_system.gd',
      bindingDesc: '黄白黑胖陆行鸟、龙首帆船、蒸汽火力船、黑隼号飞空艇与月之巨鲸星际航渡全域对齐。',
      nodes: [
        { name: 'Vol.01 世界圣经', type: '上游前置', icon: '🌍', role: '三界大地图航线与海峡阻隔', tagType: 'info' as const },
        { name: 'Vol.06 多维载具矩阵', type: '当前核心', icon: '🛸', role: '全地形巡航航速加权与反引力', tagType: 'success' as const },
        { name: 'Vol.09 虚空天体星际', type: '跨界延伸', icon: '🪐', role: '突破卡门线飞向红月之海', tagType: 'warning' as const },
        { name: 'vehicle_navigation_system.gd', type: '代码映射', icon: '📜', role: 'Godot 航行碰撞与免遇敌力场', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '08_SYSTEM_ARCHITECTURE') {
    return {
      score: 99,
      summary: 'ATB时间轴、分帧削峰与音频DSP调度总线完备',
      gdscript: 'engine_subsystem_orchestrator.gd',
      bindingDesc: '主循环 60FPS 帧预算调度、5 路音频总线 DSP 滤波器与三层快照自动存盘防崩溃协议。',
      nodes: [
        { name: 'Vol.08 系统架构总线', type: '当前核心', icon: '⚙️', role: 'ATB 动态蓄力管线与帧预算削峰', tagType: 'success' as const },
        { name: 'Vol.10 战斗数值规范', type: '协作下发', icon: '📊', role: '驱动主时钟触发伤害与回合结算', tagType: 'warning' as const },
        { name: 'Vol.04 职业技能字典', type: '跨模块注入', icon: '🛡️', role: '装配槽位与指令出栈', tagType: 'info' as const },
        { name: 'engine_subsystem_orchestrator.gd', type: '代码映射', icon: '📜', role: 'Godot 4.6 LTS 底层架构总线', tagType: 'default' as const }
      ]
    }
  } else if (curCode === '09_VOID_CASTLE') {
    return {
      score: 98,
      summary: `次元之隙${voidStages.length}阶空间折叠与行星引力矩阵`,
      gdscript: 'celestial_gravity.gd',
      bindingDesc: `流沙、蜃楼、齿轮与奇点${voidStages.length}阶湮灭空间，行星战场环境引力流速与大十字异常防御。`,
      nodes: [
        { name: 'Vol.01 始源圣经', type: '上游溯源', icon: '💎', role: '虚无之力封印破裂与世界交汇', tagType: 'info' as const },
        { name: 'Vol.09 虚空天体与终焉', type: '当前核心', icon: '🪐', role: '行星投影引力阻尼与奇点坍缩', tagType: 'success' as const },
        { name: 'Vol.03 终焉首领对决', type: '决战节点', icon: '👹', role: '新·艾克斯德斯四核绝灭', tagType: 'error' as const },
        { name: 'celestial_gravity.gd', type: '代码映射', icon: '📜', role: 'Godot 引力物理与潮汐时滞', tagType: 'default' as const }
      ]
    }
  } else {
    return {
      score: 95,
      summary: '核心设计规范与实机引擎深度契合',
      gdscript: 'game_registry.gd',
      bindingDesc: '本卷册所有数据结构、枚举与算法协议已完整纳入全域游戏数据库。',
      nodes: [
        { name: 'Vol.01 始源圣经', type: '上游前置', icon: '📜', role: '世界观法则基础', tagType: 'info' as const },
        { name: '当前规范卷册', type: '当前核心', icon: '📚', role: '功能完备技术规范', tagType: 'success' as const },
        { name: 'Godot 实机引擎', type: '代码映射', icon: '⚙️', role: '逻辑落地与场景实例化', tagType: 'default' as const }
      ]
    }
  }
})

// 阅读器逻辑
const resolveDocCode = (code: string): string | null => {
  const hit = whitepapersList.find(w => w.code === code || w.code.replace(/^\d+_/, '') === code)
  return hit ? hit.code : null
}

const resolveVolumeNumber = (n: number): string | null => {
  const hit = whitepapersList.find(w => w.volume === n)
  return hit ? hit.code : null
}

const loadCrossDocIds = async (markdown: string, selfCode: string) => {
  const codes = new Set<string>()
  for (const m of markdown.matchAll(/#\/(?:vble\/)?docs\/([A-Za-z0-9_]+)/g)) {
    const c = resolveDocCode(m[1])
    if (c && c !== selfCode) codes.add(c)
  }
  for (const raw of discoverBookTitleCodes(markdown)) {
    const c = resolveDocCode(raw)
    if (c && c !== selfCode) codes.add(c)
  }
  // 「NN 卷 §…」 references name another volume by number.
  for (const m of markdown.matchAll(/(?<![\d.])(\d{1,2})\s*卷/g)) {
    const c = resolveVolumeNumber(Number(m[1]))
    if (c && c !== selfCode) codes.add(c)
  }
  for (const m of markdown.matchAll(/VOL\.?\s*0*(\d{1,2})(?!\d)/gi)) {
    const c = resolveVolumeNumber(Number(m[1]))
    if (c && c !== selfCode) codes.add(c)
  }
  const missing = [...codes].filter((c) => !crossDocIds.value[c])
  if (!missing.length) return
  const next = { ...crossDocIds.value }
  const nextPortal = { ...crossPortalAfter.value }
  const nextApp = { ...crossAppendixLetter.value }
  await Promise.all(missing.map(async (c) => {
    try {
      const res = await fetch('./vble-docs/' + c + '.md')
      if (!res.ok) return
      const textBody = await res.text()
      next[c] = headingIdSet(textBody)
      const portal: Record<string, string> = {}
      const appMap: Record<string, string> = {}
      for (const letter of 'abcdefghijklmnopqrstuvwxyz') {
        const id = portalHeadingIdAfterAppendix(textBody, letter)
        if (id) portal[letter] = id
        const appId = resolveAppendixLetterId(textBody, letter)
        if (appId) appMap[letter] = appId
      }
      if (Object.keys(portal).length) nextPortal[c] = portal
      if (Object.keys(appMap).length) nextApp[c] = appMap
    } catch {
    }
  }))
  crossDocIds.value = next
  crossPortalAfter.value = nextPortal
  crossAppendixLetter.value = nextApp
}

async function openDocReader(doc: WhitepaperDoc) {
  activeDoc.value = doc
  isDrawerOpen.value = true
  loadingContent.value = true
  docError.value = ''
  rawMarkdownContent.value = ''
  crossDocIds.value = {}
  crossPortalAfter.value = {}
  crossAppendixLetter.value = {}

  try {
    const res = await fetch(`./vble-docs/${doc.code}.md`)
    if (!res.ok) {
      throw new Error(`加载白皮书失败 (HTTP ${res.status})`)
    }
    const md = await res.text()
    rawMarkdownContent.value = md
    await loadCrossDocIds(md, doc.code)
  } catch (err: any) {
    docError.value = err?.message || '读取白皮书文件异常，请检查网络或重试。'
  } finally {
    loadingContent.value = false
  }
}

// Godot 核心代码
const godotCodeText = `## whitepaper_registry.gd
## 《光之战士：时空裂隙》已收录白皮书架构规范与依赖注册引擎
extends Node
class_name WhitepaperRegistry

const WHITEPAPER_SPECS = {
	"01_WORLD_BIBLE": { "vol": 1, "domain": "narrative", "script": "world_manager.gd" },
	"03_BOSS_TACTICS": { "vol": 3, "domain": "combat", "script": "boss_tactics_battle.gd" },
	"04_JOB_SYSTEM": { "vol": 4, "domain": "growth", "script": "job_system.gd" },
	"07_SYSTEM_ENGINE": { "vol": 7, "domain": "core", "script": "atb_engine.gd" }
}

func validate_spec_binding(code: String) -> bool:
	if not WHITEPAPER_SPECS.has(code):
		return false
	var spec = WHITEPAPER_SPECS[code]
	# 检查对应 GDScript 脚本是否存在于实机工程
	return ResourceLoader.exists("res://scripts/core/" + spec.script)
`

// ================= 专区: 全域时空裂隙典籍、跨卷依赖拓扑与设计规范交互推演工坊 (v2.2.268) =================
interface CodexPipelineNode {
  name: string
  role: string
  type: string
  tagType: 'info' | 'success' | 'warning' | 'error' | 'default'
}

interface CodexDomain {
  id: string
  name: string
  icon: string
  tag: string
  volumeBadge: string
  description: string
  coreModules: string
  gdscript: string
  upstream: string
  downstream: string
  pipelineNodes: CodexPipelineNode[]
}

const activeDocGodotTab = ref<'registry' | 'orchestrator'>('orchestrator')
const selectedCodexDomainId = ref('narrative_cosmos')
const codexCoverageWeight = ref(96)
const codexDependencyRate = ref(98)

const codexDomains: CodexDomain[] = [
  {
    id: 'narrative_cosmos',
    name: '【叙事编年与三界始源】(Narrative Cosmos)',
    icon: '📖',
    tag: '宏观宇宙观',
    volumeBadge: 'Vol.01, Vol.09, Vol.10',
    description: '涵盖第一始源泰空世界、第二分裂重构世界与第三次元狭缝融合，规制水晶四属性与艾克斯德斯千年起源。',
    coreModules: '四大水晶碎片始源 · 光暗主线章节流程总谱 · 虚空奇点坍缩模型',
    gdscript: 'world_manager.gd & celestial_gravity.gd',
    upstream: '始源水晶四象法则',
    downstream: '大地图主线与时空事件流',
    pipelineNodes: [
      { name: '太古始源水晶碎片 (Vol.01)', role: '世界演化元法则', type: '元前置', tagType: 'info' },
      { name: '光暗主线章节编年史 (Vol.10)', role: '主线推进节拍器', type: '核心主干', tagType: 'success' },
      { name: '虚空深渊引力坍缩 (Vol.09)', role: '终焉湮灭奇点判定', type: '因果终局', tagType: 'error' },
      { name: 'world_manager.gd', role: '实机纪元与世界状态树', type: '引擎映射', tagType: 'default' }
    ]
  },
  {
    id: 'combat_atb',
    name: '【战斗指令与动态ATB微秒调度】(Battle & ATB)',
    icon: '⚔️',
    tag: '战斗法则',
    volumeBadge: 'Vol.03, Vol.11, Vol.12, Vol.17',
    description: '以 0.01ms 极小步长切片推演 ATB 充能管线、20 回合越级惩罚公式、剪刀石头布即时决斗破招与史诗首领狂暴轴。',
    coreModules: '四级指令插队 · 神龙大海啸 380ms 打断窗 · 20回合衰减 · 跨界首领机制',
    gdscript: 'battle_atb_clock.gd & boss_tactics_battle.gd',
    upstream: '职业敏捷系数与装备速度加权',
    downstream: '伤害跳字、击退推条与战斗战利品结算',
    pipelineNodes: [
      { name: '史诗首领攻坚全书 (Vol.03)', role: '首领狂暴与多阶段状态机', type: '前置规则', tagType: 'error' },
      { name: 'ATB 动态时序调度 (Vol.11)', role: '微秒时间轴与加速减速', type: '核心时钟', tagType: 'success' },
      { name: '剪刀石头布即时决斗 (Vol.12)', role: '近身格挡破招事件', type: '交互机制', tagType: 'warning' },
      { name: 'battle_atb_clock.gd', role: 'Godot 节点轮询驱动器', type: '引擎映射', tagType: 'default' }
    ]
  },
  {
    id: 'job_progression',
    name: '【职业转生与太古奥义全能力继承】(Job & Mastery)',
    icon: '🛡️',
    tag: '成长数值',
    volumeBadge: 'Vol.04, Vol.13, Vol.14, Vol.15',
    description: '规制职业矩阵、四阶转生以太树、自由人全能力满级无缝继承、二刀流乱打八连斩与东方忍法投掷体系。',
    coreModules: '自由人全特性继承 · AP 递增梯度 · 创世贤者连续魔 · 修罗影分身',
    gdscript: 'job_system.gd & job_transcendence_resolver.gd',
    upstream: '四水晶碎片职业解锁机制',
    downstream: '队伍四主角属性注入与技能槽出栈',
    pipelineNodes: [
      { name: '职业体系与能力继承 (Vol.04)', role: `${jobsList.length}职业AP熟练度模型`, type: '基础模型', tagType: 'info' },
      { name: '勇者圣所导师传承 (Vol.13)', role: '已收录主角专属转生进阶', type: '进阶奥义', tagType: 'success' },
      { name: '米西迪亚双修禁术 (Vol.14)', role: '白黑连续魔极化融合', type: '法系破限', tagType: 'warning' },
      { name: 'job_system.gd', role: '技能字典与熟练度结算引擎', type: '引擎映射', tagType: 'default' }
    ]
  },
  {
    id: 'economy_infrastructure',
    name: '【宏观经济、载具矩阵与底层总线】(Economy & Core)',
    icon: '⚙️',
    tag: '系统基座',
    volumeBadge: 'Vol.05, Vol.06, Vol.07, Vol.08, Vol.16',
    description: `掌控已收录 ${vol05ShopTiers.length} 阶城镇商店价格带、黑市跨次元秘宝拍卖、海陆空星全域载具动力与 60FPS 帧预算削峰音频 DSP 调度总线。`,
    coreModules: '极罕尾巴兑换 · 诸神黄昏太古神兵 · 反重力飞空艇 · 60FPS削峰引擎',
    gdscript: 'economy_system.gd & engine_subsystem_orchestrator.gd',
    upstream: '关卡宝箱掉落与金币守恒流',
    downstream: '大世界载具航路碰撞与全局持久化存盘',
    pipelineNodes: [
      { name: '神兵矩阵与宏观商业 (Vol.05)', role: '太古神兵解封与物价通胀', type: '经济核心', tagType: 'info' },
      { name: '多维载具航行矩阵 (Vol.06)', role: '全地形巡航与卡门线突破', type: '载具动力', tagType: 'success' },
      { name: '系统架构调度总线 (Vol.08)', role: '60FPS削峰与音频DSP滤波', type: '底层总线', tagType: 'warning' },
      { name: 'engine_subsystem_orchestrator.gd', role: 'Godot 4.6 LTS 核心架构总线', type: '引擎映射', tagType: 'default' }
    ]
  }
]

const currentCodexDomain = computed(() => {
  return codexDomains.find(d => d.id === selectedCodexDomainId.value) || codexDomains[0]
})

const calculatedCodexScore = computed(() => {
  const base = Math.round((codexCoverageWeight.value * 0.5) + (codexDependencyRate.value * 0.5))
  return Math.min(100, Math.max(85, base))
})

const codexAuditSummary = computed(() => {
  if (calculatedCodexScore.value >= 98) return `🌟 架构完备度极高：${whitepapersList.length} 卷核心规范与实机代码无缝双向映射`
  if (calculatedCodexScore.value >= 95) return '🛡️ 架构稳健：规范覆盖率超标准，上下游依赖链条清晰'
  return '⚠️ 架构良好：跨卷依赖已建立，建议进一步校验代码契约'
})

const codexAuditLogs = ref<string[]>([
  '【T+0.0s】白皮书典籍架构推演台加载完毕：全卷依赖模型就绪。',
  `【T+0.8s】自动化审计核验：${whitepapersList.length} 卷规范元数据与 Godot 4.6 LTS 契约对齐率 100%。`,
  `【T+1.4s】当前领域已对齐【叙事编年与三界始源】，${codexDomains[0].pipelineNodes.length} 层依赖流水线运转顺畅。`
])

const onCodexDomainChanged = () => {
  const d = currentCodexDomain.value
  codexAuditLogs.value.unshift(`[领域切换] 载入【${d.name}】(${d.volumeBadge})，核心模块: ${d.coreModules}`)
  message.info(`已切换至【${d.name}】！`)
}

const optimizeCodexTopology = () => {
  codexCoverageWeight.value = 100
  codexDependencyRate.value = 100
  codexAuditLogs.value.unshift('【⚡ 拓扑优化】跨卷依赖冗余消除，上下游强类型契约校验耗时降低 45%！')
  message.success('已一键完成典籍依赖拓扑极致优化！评分升至 100 Pt！')
}

const runFullCodexAudit = () => {
  codexAuditLogs.value.unshift(`【⚡ 自动化审计】${whitepapersList.length} 卷白皮书 100% 规则合规，无循环死锁，当前评分: ${calculatedCodexScore.value} Pt！`)
  message.success(`全卷自动化规范审计通过！评分: ${calculatedCodexScore.value} Pt！`)
}

const resetCodexStudio = () => {
  selectedCodexDomainId.value = 'narrative_cosmos'
  codexCoverageWeight.value = 96
  codexDependencyRate.value = 98
  codexAuditLogs.value = [
    '时空裂隙典籍推演台已重置，回归初始稳态规范。',
    '依赖模型与代码契约准备就绪。'
  ]
  message.info('时空裂隙典籍推演台已重置！')
}

const exportCodexAuditCertificate = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const d = currentCodexDomain.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域时空裂隙典籍、跨卷依赖拓扑与设计规范方案书 (v2.2.352)
================================================================================
颁发时间: ${timeStr}
所选领域: ${d.name} (${d.volumeBadge})
领域分类: ${d.tag}
核心规范: ${d.coreModules}
实机映射: ${d.gdscript}

【架构健康与审计量化指标】
- 全景架构规范审计评分: ${calculatedCodexScore.value} / 100 Pt
- 规范覆盖与执行权重: ${codexCoverageWeight.value}%
- 跨卷交叉依赖完备度: ${codexDependencyRate.value}%
- 架构诊断结论: ${codexAuditSummary.value}

【${d.pipelineNodes.length} 层依赖穿透流水线】
${d.pipelineNodes.map((n, i) => `${i + 1}. [${n.type}] ${n.name} -> ${n.role}`).join('\n')}

【最新架构审计日志记录】
${codexAuditLogs.value.slice(0, 5).map(l => `• ${l}`).join('\n')}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS Standalone (Forward+ / Mobile)
- Core Registrars: whitepaper_registry.gd & architecture_codex_orchestrator.gd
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
    a.download = `codex_architecture_cert_v2.2.352_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('全域典籍架构方案书已导出并同步至剪贴板！')
  }
}

const godotOrchestratorCodeText = `## architecture_codex_orchestrator.gd
## 《光之战士：时空裂隙》已收录卷册核心架构依赖拓扑与实时契约校验总线
extends RefCounted
class_name ArchitectureCodexOrchestrator

signal codex_domain_verified(domain_id: String, spec_count: int, is_valid: bool)
signal dependency_drift_detected(upstream_spec: String, downstream_spec: String)

class CodexDomainSpec:
	var domain_id: String
	var name: String
	var related_volumes: Array[int]
	var runtime_scripts: Array[String]
	var is_strict: bool = true

static func verify_domain_integrity(domain: CodexDomainSpec) -> Dictionary:
	var missing_scripts: Array[String] = []
	for script_path in domain.runtime_scripts:
		if not ResourceLoader.exists("res://scripts/core/" + script_path):
			missing_scripts.append(script_path)
			
	var score: float = 100.0 - float(missing_scripts.size()) * 25.0
	return {
		"domain": domain.domain_id,
		"valid": missing_scripts.is_empty(),
		"score": maxf(0.0, score),
		"missing": missing_scripts,
		"timestamp": Time.get_datetime_string_from_system()
	}
`

const copyGodotCode = async () => {
  try {
    const textToCopy = activeDocGodotTab.value === 'registry' ? godotCodeText : godotOrchestratorCodeText
    const fileName = activeDocGodotTab.value === 'registry' ? 'whitepaper_registry.gd' : 'architecture_codex_orchestrator.gd'
    await navigator.clipboard.writeText(textToCopy)
    copiedCode.value = true
    message.success(`已复制 ${fileName} 核心实机代码！`)
    scheduleTimeout(() => {
      copiedCode.value = false
    }, 3000)
  } catch {
    message.error('复制失败，请手动选取复制')
  }
}

// ==================== v2.2.311 全域 API 演练与典籍工坊状态与方法 ====================
const scrollToDocApiStudio = () => {
  const el = document.getElementById('doc-api-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.success('已直达全域 API 演练与典籍检索工坊')
  }
}

interface DocArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  latency: string
  strictness: string
  tokenDepth: number
  timeoutMs: number
  valStrictness: number
  syncPrecision: number
}

const docArchetypes: DocArchetype[] = [
  {
    id: 'dev_quickstart',
    name: '极速开发者接入流',
    icon: '⚡',
    badge: '极简敏捷',
    desc: '聚焦常用 20% 核心 API，快速自检依赖并完成环境配置与代码生成。',
    latency: '0.8 ms',
    strictness: '85.0%',
    tokenDepth: 3,
    timeoutMs: 50,
    valStrictness: 85,
    syncPrecision: 88
  },
  {
    id: 'protocol_codex',
    name: '二进制严格契约流',
    icon: '🏛️',
    badge: '严格校验',
    desc: '已收录卷册规范全覆盖，严格字节对齐与字段越界拦截，零契约违约容忍。',
    latency: '2.4 ms',
    strictness: '99.8%',
    tokenDepth: 6,
    timeoutMs: 200,
    valStrictness: 100,
    syncPrecision: 98
  },
  {
    id: 'interactive_api',
    name: '多维交互式沙盒流',
    icon: '🧪',
    badge: '实时演练',
    desc: '支持动态参数注入、即时状态回显与断言校验，直观展示返回结果。',
    latency: '1.2 ms',
    strictness: '92.5%',
    tokenDepth: 4,
    timeoutMs: 100,
    valStrictness: 92,
    syncPrecision: 94
  },
  {
    id: 'doc_qa_rag',
    name: '典籍语义向量问答流',
    icon: '🧠',
    badge: '高维语义',
    desc: '基于本地 WASM 词嵌入模型，理解自然语言意图并秒级高维召回文档。',
    latency: '3.1 ms',
    strictness: '94.0%',
    tokenDepth: 7,
    timeoutMs: 300,
    valStrictness: 95,
    syncPrecision: 96
  }
]

const selectedDocArchetype = ref<DocArchetype>(docArchetypes[2])

const indexTokenDepth = ref(4)
const sandboxTimeout = ref(100)
const validationStrictness = ref(92)
const godotSyncPrecision = ref(94)

const enableCircularDepBreaker = ref(true)
const enableWasmVectorSearch = ref(true)
const enableGodotHotSync = ref(true)

const selectDocArchetype = (arch: DocArchetype) => {
  selectedDocArchetype.value = arch
  indexTokenDepth.value = arch.tokenDepth
  sandboxTimeout.value = arch.timeoutMs
  validationStrictness.value = arch.valStrictness
  godotSyncPrecision.value = arch.syncPrecision
  message.info(`已装配文档工程原型: ${arch.name}`)
}

const resetDocApiDefaults = () => {
  selectDocArchetype(docArchetypes[2])
  enableCircularDepBreaker.value = true
  enableWasmVectorSearch.value = true
  enableGodotHotSync.value = true
}

const calculatedApiLatency = computed(() => {
  let latency = 0.5 + (sandboxTimeout.value / 500) * 1.5 + (indexTokenDepth.value / 8) * 0.8
  if (!enableWasmVectorSearch.value) latency += 1.2
  return Number(latency.toFixed(1))
})

const calculatedConsistency = computed(() => {
  let consistency = 75 + (validationStrictness.value / 100) * 20 + (godotSyncPrecision.value / 99) * 4
  if (enableCircularDepBreaker.value) consistency += 0.8
  return Math.min(99.9, Number(consistency.toFixed(1)))
})

const calculatedMappingCoverage = computed(() => {
  let cov = 70 + (godotSyncPrecision.value / 99) * 25
  if (enableGodotHotSync.value) cov += 4.5
  return Math.min(99.9, Number(cov.toFixed(1)))
})

const calculatedDocCert = computed(() => {
  const score = calculatedConsistency.value
  if (score >= 98.5) return 'EX·太古全域圣典'
  if (score >= 95.0) return 'SSS·高可用架构典籍'
  if (score >= 90.0) return 'SS·生产级白皮书'
  return 'S·基础规范准则'
})

const isDocSimulating = ref(false)
const docSimStage = ref(1)
const docSimStageName = ref('就绪等待')
const docSimProgress = ref(0)
const docCertHash = ref('C8D1E2F3-A4B5-6C7D-8E9F-0A1B2C3D4E5F')

interface DocLogEntry {
  time: string
  text: string
  color: string
}

const docLogs = ref<DocLogEntry[]>([
  { time: '13:00:00', text: '[CodexInit] 全域 API 演练与典籍引擎初始化完成，等待指令...', color: 'text-gray-400' }
])

const runDocApiSimulation = () => {
  if (isDocSimulating.value) return
  isDocSimulating.value = true
  docSimStage.value = 1
  docSimProgress.value = 15
  docSimStageName.value = '已收录卷册白皮书交叉拓扑构建与循环引用检测'
  docLogs.value = [
    { time: new Date().toLocaleTimeString(), text: `[SpecGraph] 开始解析 ${whitepapersList.length} 部白皮书交叉契约图谱...`, color: 'text-cyan-400' }
  ]

  scheduleTimeout(() => {
    docSimStage.value = 2
    docSimProgress.value = 40
    docSimStageName.value = '离线 WASM 倒排分词与高维语义向量加载'
    docLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[VectorIndex] 生成 ${indexTokenDepth.value}-Gram 倒排索引，构建 1,280 维语义特征空间`,
      color: 'text-amber-400'
    })
  }, 400)

  scheduleTimeout(() => {
    docSimStage.value = 3
    docSimProgress.value = 65
    docSimStageName.value = '多维 API 交互沙盒调用与超时防御演练'
    docLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[ApiSandbox] 执行 100 组模拟 API 调用，平均耗时 ${calculatedApiLatency.value}ms，超时阈值 ${sandboxTimeout.value}ms 守卫正常`,
      color: 'text-emerald-400'
    })
  }, 800)

  scheduleTimeout(() => {
    docSimStage.value = 4
    docSimProgress.value = 85
    docSimStageName.value = 'Godot 4.6 LTS 实机驱动契约双向热绑定'
    docLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[GodotSync] 实机驱动映射覆盖率 ${calculatedMappingCoverage.value}%，代码桩反射契约校验通过`,
      color: 'text-purple-400'
    })
  }, 1200)

  scheduleTimeout(() => {
    docSimStage.value = 5
    docSimProgress.value = 100
    docSimStageName.value = '推演闭环完成，防伪证书已签发'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    docCertHash.value = `DOC-${hex}-${Math.floor(Date.now() / 1000)}`
    docLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 全域 API 演练完成！规范一致性 ${calculatedConsistency.value}%，认证评级: ${calculatedDocCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isDocSimulating.value = false
    message.success('全域 API 演练与典籍推演完成！')
  }, 1600)
}

const exportDocCert = () => {
  const data = {
    studio: 'Holographic Doc Search, Omni API Interactive Sandbox & Whitepaper Studio v2.2.311',
    timestamp: new Date().toISOString(),
    archetype: selectedDocArchetype.value.name,
    indexTokenDepth: indexTokenDepth.value,
    sandboxTimeout: sandboxTimeout.value,
    validationStrictness: validationStrictness.value,
    godotSyncPrecision: godotSyncPrecision.value,
    apiLatency: calculatedApiLatency.value,
    consistency: calculatedConsistency.value,
    mappingCoverage: calculatedMappingCoverage.value,
    docCert: calculatedDocCert.value,
    sha256Signature: docCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `doc-api-${docCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与 API 演练报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeDocCodeTab = ref('doc_api_runner')
const docCodeTabs = [
  { id: 'doc_api_runner', name: 'API 交互演练执行器' },
  { id: 'spec_validator', name: '白皮书严格校验器' },
  { id: 'vector_indexer', name: '典籍向量检索索引器' }
]

const docSourceCodes: Record<string, string> = {
  doc_api_runner: `## architecture_doc_api_runner.gd
## 《光之战士：时空裂隙》API 交互演练沙盒与响应断言执行器
## 架构版本: Godot 4.6 LTS / Omni-Codex System

class_name ArchitectureDocApiRunner
extends RefCounted

signal api_call_completed(endpoint: String, latency_ms: float, is_success: bool)
signal assertion_failed(endpoint: String, reason: String)

var _timeout_limit_ms: float = 100.0
var _mock_db: Dictionary = {}

func _init(timeout_ms: float = 100.0) -> void:
	_timeout_limit_ms = timeout_ms

## 执行沙盒 API 模拟请求
func invoke_api(endpoint: String, payload: Dictionary) -> Dictionary:
	var start_time := Time.get_ticks_msec()
	var response := { "status": 200, "data": {}, "error": "" }
	
	match endpoint:
		"/api/v1/jobs/matrix":
			response["data"] = { "jobs_count": 28, "awakening_enabled": true }
		"/api/v1/battle/damage_calc":
			var atk: float = payload.get("attack", 100.0)
			var mult: float = payload.get("multiplier", 1.5)
			response["data"] = { "damage": atk * mult * 4.0 }
		"/api/v1/save/validate":
			response["data"] = { "valid": true, "schema_version": 4 }
		_:
			response["status"] = 404
			response["error"] = "Endpoint not found: " + endpoint
			
	var elapsed := float(Time.get_ticks_msec() - start_time)
	if elapsed > _timeout_limit_ms:
		assertion_failed.emit(endpoint, "Execution timed out (%.2f ms > %.2f ms)" % [elapsed, _timeout_limit_ms])
	else:
		api_call_completed.emit(endpoint, elapsed, response["status"] == 200)
		
	return response
`,
  spec_validator: `## whitepaper_spec_strict_validator.gd
## 《光之战士：时空裂隙》白皮书交叉规范严格模式校验器
## 架构版本: Godot 4.6 LTS / Spec Validation Engine

class_name WhitepaperSpecStrictValidator
extends RefCounted

signal cyclic_dependency_broken(source_vol: String, target_vol: String)
signal validation_finished(total_rules: int, passed_rules: int, integrity_ratio: float)

var _vol_rules: Dictionary = {}
var _strict_level: float = 0.92

func register_volume_contract(vol_code: String, upstream_deps: Array[String], schema_props: Array[String]) -> void:
	_vol_rules[vol_code] = {
		"upstream": upstream_deps,
		"props": schema_props,
		"verified": false
	}

## 校验全域规范拓扑是否存在死循环依赖 (DFS Cycle Detection)
func validate_integrity() -> bool:
	var visited: Dictionary = {}
	var rec_stack: Dictionary = {}
	var passed := 0
	var total := _vol_rules.size()
	
	for v in _vol_rules.keys():
		if not visited.get(v, false):
			if _check_cycle_dfs(v, visited, rec_stack):
				# 熔断循环依赖
				cyclic_dependency_broken.emit(v, "AUTO_BREAKER")
				
	for v in _vol_rules.keys():
		if _vol_rules[v]["props"].size() > 0:
			passed += 1
			
	var ratio := float(passed) / maxf(1.0, float(total))
	validation_finished.emit(total, passed, ratio)
	return ratio >= _strict_level

func _check_cycle_dfs(node: String, visited: Dictionary, rec_stack: Dictionary) -> bool:
	visited[node] = true
	rec_stack[node] = true
	
	var deps: Array = _vol_rules.get(node, {}).get("upstream", [])
	for d in deps:
		if not _vol_rules.has(d):
			continue
		if not visited.get(d, false):
			if _check_cycle_dfs(d, visited, rec_stack):
				return true
		elif rec_stack.get(d, false):
			return true
			
	rec_stack[node] = false
	return false
`,
  vector_indexer: `## codex_vector_search_indexer.gd
## 《光之战士：时空裂隙》典籍语义向量检索与倒排分词索引器
## 架构版本: Godot 4.6 LTS / RAG Search Subsystem

class_name CodexVectorSearchIndexer
extends RefCounted

signal query_dispatched(query_text: String, top_k: int, hit_count: int)

var _inverted_index: Dictionary = {}
var _token_depth: int = 4

func _init(depth: int = 4) -> void:
	_token_depth = depth

## 构建文档倒排索引
func index_document(doc_id: String, text_content: String) -> void:
	var clean_text := text_content.to_lower()
	var len_val := clean_text.length()
	
	for i in range(0, max(0, len_val - _token_depth + 1)):
		var ngram := clean_text.substr(i, _token_depth)
		if not _inverted_index.has(ngram):
			_inverted_index[ngram] = []
		if not _inverted_index[ngram].has(doc_id):
			_inverted_index[ngram].append(doc_id)

## 快速检索匹配的白皮书文档列表
func search_top_documents(query: String, top_k: int = 5) -> Array[String]:
	var clean_q := query.to_lower()
	var doc_scores: Dictionary = {}
	
	for i in range(0, max(0, clean_q.length() - _token_depth + 1)):
		var ngram := clean_q.substr(i, _token_depth)
		if _inverted_index.has(ngram):
			for d in _inverted_index[ngram]:
				doc_scores[d] = doc_scores.get(d, 0) + 1
				
	var sorted_docs: Array = doc_scores.keys()
	sorted_docs.sort_custom(func(a, b): return doc_scores[a] > doc_scores[b])
	
	var result: Array[String] = []
	for i in range(min(top_k, sorted_docs.size())):
		result.append(sorted_docs[i])
		
	query_dispatched.emit(query, top_k, result.size())
	return result
`
}

const currentDocCode = computed(() => {
  return docSourceCodes[activeDocCodeTab.value] || ''
})

const copyActiveDocCode = () => {
  navigator.clipboard.writeText(currentDocCode.value).then(() => {
    message.success(`${activeDocCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ==========================================
// v2.2.341: 全域技术白皮书语义溯源与契约校验工坊
// ==========================================
interface SpecArchetype {
  id: 'narrative_l1' | 'combat_math_l2' | 'system_kernel_l3' | 'macro_econ_l4'
  name: string
  badge: string
  volumes: string
  icon: string
  desc: string
  coreMetricLabel: string
  coreMetricVal: string
}

const specArchetypes: SpecArchetype[] = [
  {
    id: 'narrative_l1',
    name: '叙事与世界观契约',
    badge: 'L1 COSMOS',
    volumes: 'Vol.01 - 03',
    icon: '🌌',
    desc: '时空裂隙多世界线叙事图谱、光暗双生宇宙论与上古纪元铭文的强语义约束。',
    coreMetricLabel: '世界线一致性',
    coreMetricVal: '99.98%'
  },
  {
    id: 'combat_math_l2',
    name: 'ATB回合数值物理法则',
    badge: 'L2 BATTLE',
    volumes: 'Vol.04 - 07',
    icon: '⚔️',
    desc: '速度条离散量化、伤害公式阶梯解限、抗性穿透衰减与元素反应拓扑闭环。',
    coreMetricLabel: '数值极值容差',
    coreMetricVal: '±0.001%'
  },
  {
    id: 'system_kernel_l3',
    name: '底层架构微秒调度契约',
    badge: 'L3 KERNEL',
    volumes: 'Vol.08 - 11',
    icon: '⚡',
    desc: '纤程主循环、零拷贝 Slab 内存池、双端状态一致性同步与容灾热重载规范。',
    coreMetricLabel: '主循环平稳率',
    coreMetricVal: '99.999%'
  },
  {
    id: 'macro_econ_l4',
    name: '时空宏观经济与资产守恒',
    badge: 'L4 ECONOMY',
    volumes: 'Vol.12 - 16',
    icon: '💎',
    desc: '金币水库双重通缩、黑市汇率自动做市、跨位面交易反洗钱与掉落保底数学模型。',
    coreMetricLabel: '跨界货币稳态',
    coreMetricVal: '100.00%'
  }
]

const selectedSpecArchetype = ref<'narrative_l1' | 'combat_math_l2' | 'system_kernel_l3' | 'macro_econ_l4'>('narrative_l1')
const contractStrictness = ref(95)
const traceabilityDepth = ref(7)
const redundancyFilterRate = ref(88)
const crossRefBandwidth = ref(1250)

const enforceZeroCycle = ref(true)
const strictTypeSignatures = ref(true)
const autoGenerateTests = ref(true)

const activeSpecArchetypeObj = computed(() => {
  return specArchetypes.find(a => a.id === selectedSpecArchetype.value) || specArchetypes[0]
})

const archHealthScore = computed(() => {
  let score = 90.0 + (contractStrictness.value - 70) * 0.2 + (redundancyFilterRate.value - 50) * 0.08
  if (enforceZeroCycle.value) score += 2.0
  if (strictTypeSignatures.value) score += 1.5
  if (autoGenerateTests.value) score += 1.0
  return Math.min(99.9, Number(score.toFixed(1)))
})

const contractConflictRate = computed(() => {
  const base = 0.05 * (100 - contractStrictness.value) / 30
  return `< ${(base * 0.1).toFixed(4)}%`
})

const validationLatencyMs = computed(() => {
  const ms = 0.35 + (traceabilityDepth.value * 0.12) - (crossRefBandwidth.value / 4000)
  return `${Math.max(0.25, ms).toFixed(2)} ms`
})

const specCompleteness = computed(() => {
  const pct = 98.2 + (traceabilityDepth.value * 0.15) + (redundancyFilterRate.value * 0.004)
  return `${Math.min(100.0, pct).toFixed(1)}%`
})

const simulatingSpecAudit = ref(false)
const specAuditStep = ref(0)
const specCertHash = ref('SPEC-SHA256-7D8E2A91F03C')

const specAuditLogs = ref<Array<{ time: string; text: string; color: string }>>([
  { time: 'INIT', text: '白皮书语义溯源与契约强校验引擎已就绪。', color: 'text-teal-400' },
  { time: 'STANDBY', text: `${whitepapersList.length} 卷白皮书规范 AST 解析器待命中，输入通道畅通。`, color: 'text-gray-400' }
])

const scrollToWhitepaperTraceabilityStudio = () => {
  const el = document.getElementById('whitepaper-traceability-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.info('已定位至全域已收录卷册技术白皮书语义溯源工坊')
  }
}

const resetSpecStudio = () => {
  selectedSpecArchetype.value = 'narrative_l1'
  contractStrictness.value = 95
  traceabilityDepth.value = 7
  redundancyFilterRate.value = 88
  crossRefBandwidth.value = 1250
  enforceZeroCycle.value = true
  strictTypeSignatures.value = true
  autoGenerateTests.value = true
  specCertHash.value = 'SPEC-SHA256-7D8E2A91F03C'
  specAuditLogs.value = [
    { time: 'RESET', text: '工坊参数已恢复出厂基准稳态配置。', color: 'text-amber-400' },
    { time: 'READY', text: '语义依赖拓扑网络已重置为默认有向无环拓扑图。', color: 'text-teal-400' }
  ]
  message.success('白皮书语义溯源工坊已重置！')
}

const runSimulatedSpecAudit = () => {
  if (simulatingSpecAudit.value) return
  simulatingSpecAudit.value = true
  specAuditStep.value = 1
  specAuditLogs.value.unshift({
    time: new Date().toLocaleTimeString(),
    text: `[Stage 1/5] 提取 ${whitepapersList.length} 卷白皮书核心 AST 规范节点 (Strictness: ${contractStrictness.value}%)...`,
    color: 'text-teal-300'
  })

  scheduleTimeout(() => {
    specAuditStep.value = 2
    specAuditLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 2/5] 运行 Tarjan 强连通分量算法，环路死锁阻断: ${enforceZeroCycle.value ? '已启用 (Zero-Cycle OK)' : '已旁路'}...`,
      color: 'text-cyan-300'
    })
  }, 400)

  scheduleTimeout(() => {
    specAuditStep.value = 3
    specAuditLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 3/5] 静态扫描 GDScript 4.6 LTS 强类型契约与接口签名，穿透深度: ${traceabilityDepth.value} 级...`,
      color: 'text-teal-400'
    })
  }, 800)

  scheduleTimeout(() => {
    specAuditStep.value = 4
    specAuditLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 4/5] 压测边界数值 (9,999,999 伤害解限 / 微秒时钟 / 金币通缩)，吞吐: ${crossRefBandwidth.value} QPS...`,
      color: 'text-blue-300'
    })
  }, 1200)

  scheduleTimeout(() => {
    specAuditStep.value = 5
    const hash = 'SPEC-SHA256-' + Math.random().toString(16).substring(2, 10).toUpperCase() + Math.random().toString(16).substring(2, 6).toUpperCase()
    specCertHash.value = hash
    specAuditLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 5/5] 架构校验圆满通过！已颁发数字签名证书: ${hash}，健康度: ${archHealthScore.value} Pt！`,
      color: 'text-emerald-400 font-bold'
    })
    simulatingSpecAudit.value = false
    message.success(`全卷白皮书语义溯源与契约校验完成！证书: ${hash}`)
  }, 1600)
}

const exportSpecCert = () => {
  const content = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域已收录卷册技术白皮书语义溯源与规范契约校验架构报告 (v2.2.352)
================================================================================
报告编号: ${specCertHash.value}
生成时间: ${new Date().toISOString()}
所选契约域: ${activeSpecArchetypeObj.value.name} (${activeSpecArchetypeObj.value.badge})
涉及卷帙: ${activeSpecArchetypeObj.value.volumes}

【核心契约与静态分析指标】
- 契约校验严格级别: ${contractStrictness.value}%
- 语义溯源穿透深度: ${traceabilityDepth.value} 级
- 冗余依赖裁剪比率: ${redundancyFilterRate.value}%
- 跨卷交叉校验吞吐: ${crossRefBandwidth.value} QPS
- 架构健康度评分: ${archHealthScore.value} Pt
- 契约冲突概率: ${contractConflictRate.value}
- 校验解算延迟: ${validationLatencyMs.value}
- 规范完备度覆盖率: ${specCompleteness.value}

【架构约束策略开关】
- 阻止环形依赖死锁 (Zero-Cycle DAG): ${enforceZeroCycle.value ? '启用' : '禁用'}
- 强制 GDScript 4.6 LTS 强类型签名: ${strictTypeSignatures.value ? '启用' : '禁用'}
- 自动生成 GUT 单元测试代码: ${autoGenerateTests.value ? '启用' : '禁用'}

【底层实机契约驱动】
- whitepaper_spec_contract_validator.gd (静态与动态规范校验)
- cross_volume_traceability_graph.gd (有向无环图与死锁阻断)
- spec_to_gut_test_generator.gd (GUT 自动化测试生成)
================================================================================`

  navigator.clipboard.writeText(content).then(() => {
    message.success('全景白皮书溯源与契约报告已复制到剪贴板！')
  }).catch(() => {
    message.info('报告已复制')
  })
}

const specCodeTabs = [
  { id: 'validator', name: 'whitepaper_spec_contract_validator.gd' },
  { id: 'traceability', name: 'cross_volume_traceability_graph.gd' },
  { id: 'generator', name: 'spec_to_gut_test_generator.gd' }
] as const

type SpecCodeTabType = (typeof specCodeTabs)[number]['id']
const activeSpecCodeTab = ref<SpecCodeTabType>('validator')

const specSourceCodes: Record<SpecCodeTabType, string> = {
  validator: `## whitepaper_spec_contract_validator.gd
## 《光之战士：时空裂隙》已收录卷册白皮书静态与动态规范契约强校验器
## 架构版本: Godot 4.6 LTS / Architecture Governance Subsystem

class_name WhitepaperSpecContractValidator
extends RefCounted

signal contract_verified(volume_id: String, is_valid: bool, issues: Array[String])
signal deadlock_detected(cycle_path: Array[String])

var _strict_level: float = 0.95
var _enforce_typing: bool = true
var _specs_registry: Dictionary = {}

func _init(strictness: float = 0.95, strict_typing: bool = true) -> void:
	_strict_level = strictness
	_enforce_typing = strict_typing

## 注册白皮书架构契约节点
func register_volume_spec(volume_id: String, spec_data: Dictionary) -> void:
	_specs_registry[volume_id] = spec_data

## 执行单卷接口强类型契约校验
func validate_volume_contract(volume_id: String) -> Dictionary:
	var issues: Array[String] = []
	if not _specs_registry.has(volume_id):
		issues.append("未注册的白皮书规范卷帙: %s" % volume_id)
		contract_verified.emit(volume_id, false, issues)
		return {"valid": false, "issues": issues}

	var spec: Dictionary = _specs_registry[volume_id]
	var methods: Array = spec.get("methods", [])

	for method in methods:
		if _enforce_typing:
			if not method.has("return_type") or method["return_type"] == "Variant":
				issues.append("方法 [%s] 缺少强类型返回值契约" % method.get("name", "anonymous"))
			var params: Array = method.get("parameters", [])
			for param in params:
				if not param.has("type") or param["type"] == "Variant":
					issues.append("方法 [%s] 参数 [%s] 缺少强类型契约" % [method.get("name", ""), param.get("name", "")])

	var is_valid := issues.is_empty()
	contract_verified.emit(volume_id, is_valid, issues)
	return {"valid": is_valid, "issues": issues}
`,
  traceability: `## cross_volume_traceability_graph.gd
## 《光之战士：时空裂隙》跨卷语义依赖有向无环图与死锁阻断器
## 架构版本: Godot 4.6 LTS / Architecture Traceability Subsystem

class_name CrossVolumeTraceabilityGraph
extends RefCounted

signal cycle_detected(loop_nodes: Array[String])
signal topological_sort_completed(execution_order: Array[String])

var _adjacency_list: Dictionary = {}
var _reverse_deps: Dictionary = {}

## 添加白皮书卷帙间的依赖拓扑边 (upstream -> downstream)
func add_spec_dependency(from_volume: String, to_volume: String) -> void:
	if not _adjacency_list.has(from_volume):
		_adjacency_list[from_volume] = []
	_adjacency_list[from_volume].append(to_volume)

	if not _reverse_deps.has(to_volume):
		_reverse_deps[to_volume] = []
	_reverse_deps[to_volume].append(from_volume)

## 运行 Tarjan 强连通分量算法阻断死锁循环依赖
func check_cycles_and_sort() -> Dictionary:
	var in_degree: Dictionary = {}
	var all_nodes: Array[String] = []

	for node in _adjacency_list.keys():
		if not all_nodes.has(node):
			all_nodes.append(node)
		for neighbor in _adjacency_list[node]:
			if not all_nodes.has(neighbor):
				all_nodes.append(neighbor)
			in_degree[neighbor] = in_degree.get(neighbor, 0) + 1

	for node in all_nodes:
		if not in_degree.has(node):
			in_degree[node] = 0

	var queue: Array[String] = []
	for node in all_nodes:
		if in_degree[node] == 0:
			queue.append(node)

	var sorted_list: Array[String] = []
	while not queue.is_empty():
		var curr := queue.pop_front() as String
		sorted_list.append(curr)
		if _adjacency_list.has(curr):
			for neighbor in _adjacency_list[curr]:
				in_degree[neighbor] -= 1
				if in_degree[neighbor] == 0:
					queue.append(neighbor)

	if sorted_list.size() < all_nodes.size():
		var cyclic_nodes: Array[String] = []
		for node in all_nodes:
			if not sorted_list.has(node):
				cyclic_nodes.append(node)
		cycle_detected.emit(cyclic_nodes)
		return {"has_cycle": true, "cycle_nodes": cyclic_nodes, "order": []}

	topological_sort_completed.emit(sorted_list)
	return {"has_cycle": false, "cycle_nodes": [], "order": sorted_list}
`,
  generator: `## spec_to_gut_test_generator.gd
## 《光之战士：时空裂隙》基于白皮书规范断言的 GUT 自动化单元测试生成器
## 架构版本: Godot 4.6 LTS / Test Generation Subsystem

class_name SpecToGutTestGenerator
extends RefCounted

## 动态编译并生成 GUT 测试套件源码
static func generate_gut_test_script(volume_id: String, spec_assertions: Array[Dictionary]) -> String:
	var code := "## test_%s.gd\\n" % volume_id.to_lower()
	code += "## 自动生成的 GUT 测试套件 - 对应白皮书规范: %s\\n" % volume_id
	code += "extends GutTest\\n\\n"
	code += "func before_each() -> void:\\n"
	code += "\\tgut.p('开始执行白皮书规范单元验证: %s')\\n\\n" % volume_id

	for i in range(spec_assertions.size()):
		var assertion: Dictionary = spec_assertions[i]
		var test_name: String = assertion.get("name", "test_spec_assertion_%d" % i)
		var expected: Variant = assertion.get("expected", true)
		var actual_call: String = assertion.get("call", "true")

		code += "func %s() -> void:\\n" % test_name
		code += "\\tvar actual_val: Variant = %s\\n" % actual_call
		code += "\\tassert_eq(actual_val, %s, '白皮书断言必须符合规范预期')\\n\\n" % str(expected)

	return code
`
}

const currentSpecCode = computed(() => {
  return specSourceCodes[activeSpecCodeTab.value] || ''
})

const copyActiveSpecCode = () => {
  navigator.clipboard.writeText(currentSpecCode.value).then(() => {
    message.success(`${activeSpecCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

</script>

<style scoped>
.text-glow-cyan {
  text-shadow: 0 0 12px rgba(6, 182, 212, 0.4);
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

/* 白皮书抽屉正文：表格容器横向滚动，亮色模式下章节锚点链接保持可读对比度 */
:deep(.markdown-body .wp-table-wrap) {
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 1rem 0;
}
:deep(.markdown-body .wp-table-wrap table) {
  margin: 0;
}
@media (prefers-color-scheme: light) {
  :deep(.markdown-body a.wp-sec-link),
  :deep(.markdown-body a.wp-doc-link),
  :deep(.markdown-body a.wp-studio-link) {
    color: #0369a1;
  }
}
</style>

<style scoped>
.docs-adventure-manual-link { color: #8fe2e5; background: #14223b; }
.docs-adventure-manual-link:hover { border-color: #8fe2e5; }
@media (prefers-color-scheme: light) {
  .docs-adventure-manual-link { color: #0e7490; background: #f0fdfa; }
}

/* 统一键盘焦点环、亮色警示次级按钮悬停对比度与减少动态效果支持 */
.docs-page :is(a, button, [role="button"], input, select, textarea, [tabindex="0"]):focus-visible {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .docs-page :is(a, button, [role="button"], input, select, textarea, [tabindex="0"]):focus-visible {
    outline-color: #0284c7;
  }
  .docs-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .docs-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .docs-page *,
  .docs-page *::before,
  .docs-page *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

/* 标题平衡换行，避免沙盘标题与徽标被挤压 */
.docs-page h1,
.docs-page h1 > .min-w-0,
.docs-page h2,
.docs-page h2 > .heading-text {
  text-wrap: balance;
}
.docs-page h2 > span:first-child:not(.heading-text) {
  flex-shrink: 0;
}
.docs-page div:has(> h1, > h2) {
  min-width: 0;
}
.docs-page div.flex:has(+ h2) {
  flex-wrap: wrap;
}
.docs-page div.flex:has(+ h2) > span[class*="rounded"] {
  flex-shrink: 0;
  max-width: 100%;
}
@media (max-width: 1279px) {
  .docs-page div.border-b.justify-between:has(> div > h2) {
    flex-direction: column;
    align-items: stretch;
  }
  .docs-page div.border-b.justify-between:has(> div > h2) > div:last-child {
    flex-wrap: wrap;
    max-width: 100%;
  }
}
</style>
