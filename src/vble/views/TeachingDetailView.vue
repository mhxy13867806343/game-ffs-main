<template>
  <div class="teaching-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <!-- 顶部导航与面包屑 -->
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-x-3 gap-y-2 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/teachings" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回秘传绝技列表
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-cyan-300">绝技秘传独立研习详单</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-baseline gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ teaching?.name || '未知秘传' }}</span>
        </span>
      </nav>
      <div class="flex flex-wrap items-center gap-2">
        <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
          VBLE SECRET TEACHING v2.2.350
        </span>
      </div>
    </div>

    <!-- 未找到提示 -->
    <section v-if="!teaching" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="teaching-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="teaching-missing-heading">未找到指定秘传绝技档案</h1>
      <p class="text-sm text-slate-300 mb-4">该绝技 ID 不在当前网页归档中，请从秘传列表重新进入。</p>
      <router-link custom to="/vble/teachings" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回秘传总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <!-- 主秘传头图名片卡片 -->
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/70 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] relative overflow-hidden" aria-labelledby="teaching-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-start justify-between gap-6">
          <div class="space-y-3 max-w-2xl min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono">
                {{ (teaching.categoryName !== undefined && teaching.categoryName !== null && teaching.categoryName !== '' ? teaching.categoryName : '未标注分类') }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs font-mono border border-slate-700">
                导师: {{ (teaching.mentor !== undefined && teaching.mentor !== null && teaching.mentor !== '' ? teaching.mentor : '未收录') }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-rose-300 text-xs border border-slate-700">
                消耗: {{ (teaching.cost !== undefined && teaching.cost !== null && teaching.cost !== '' ? teaching.cost : '未标注消耗') }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-emerald-300 text-xs border border-slate-700">
                速度: {{ (teaching.castSpeed !== undefined && teaching.castSpeed !== null && teaching.castSpeed !== '' ? teaching.castSpeed : '未收录') }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-4xl font-black text-white tracking-tight leading-tight break-words" id="teaching-detail-heading">
              <span>{{ teaching.name || '未知秘传' }}</span>
            </h1>

            <p class="text-base text-cyan-200/90 italic border-l-2 border-cyan-400 pl-3 py-0.5">
              招式特效: {{ (teaching.effect !== undefined && teaching.effect !== null && teaching.effect !== '' ? teaching.effect : '未收录') }}
            </p>

            <p v-if="teaching.lore" class="text-xs sm:text-sm text-slate-200 leading-relaxed pt-1">
              {{ teaching.lore }}
            </p>
          </div>

          <!-- 右侧伤害公式与战术定式 -->
          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left lg:text-right space-y-3 w-full lg:w-auto lg:min-w-[240px] lg:max-w-[340px] shrink-0" data-detail-summary>
            <div>
              <div class="text-xs text-slate-400">实战数值伤害解算公式</div>
              <div class="text-xs font-mono font-bold text-amber-300 mt-0.5 leading-relaxed bg-slate-900 p-2 rounded border border-slate-800 break-words">{{ (teaching.formula !== undefined && teaching.formula !== null && teaching.formula !== '' ? teaching.formula : '未收录') }}</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">官方战术克制与破阵思路</div>
              <div class="text-xs text-emerald-300 mt-0.5 leading-relaxed">{{ (teaching.tactics !== undefined && teaching.tactics !== null && teaching.tactics !== '' ? teaching.tactics : '未收录') }}</div>
            </div>
          </div>
        </div>
      </header>

      <!-- 快速跳转至其他秘传 -->
      <section class="p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-3 min-w-0" aria-labelledby="teaching-section-1-heading">
        <h2 class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-2" id="teaching-section-1-heading">
          <span aria-hidden="true">⚡</span> 全秘传绝技索引目录
        </h2>
        <nav class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 lg:items-start detail-index-list" aria-label="秘传绝技索引">
          <router-link
            v-for="(t, index) in allTeachings"
            :key="t.id + '-' + index"
            :to="'/vble/teachings/' + t.id"
            :title="t.name"
            :aria-current="t.id === teaching.id ? 'page' : undefined"
            class="p-3 rounded-xl border transition-all block detail-index-link"
            :class="t.id === teaching.id ? 'bg-cyan-950/60 border-cyan-500/40 text-cyan-300' : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <span class="text-xs font-bold block break-words text-amber-300 mb-1">
              {{ t.name || '未知秘传' }}
            </span>
            <span class="flex flex-wrap justify-between gap-x-2 gap-y-1 text-[10px] text-slate-400">
              <span>{{ t.categoryName || '未标注分类' }}</span>
              <span class="text-cyan-300 font-mono">{{ (t.cost !== undefined && t.cost !== null && t.cost !== '' ? t.cost : '未标注消耗') }}</span>
            </span>
          </router-link>
        </nav>
        <p v-if="!allTeachings.length" class="text-xs text-slate-400">未收录秘传绝技索引。</p>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { teachingsList, type TeachingItem } from '../config/teachingsConfig'

const route = useRoute()
const teachingId = computed(() => (Array.isArray(route.params.id) ? route.params.id[0] : route.params.id) || '')

const allTeachings = computed<TeachingItem[]>(() => (teachingsList || []).filter((entry): entry is TeachingItem => Boolean(entry) && entry.id != null))

const teaching = computed<TeachingItem | null>(() => {
  return allTeachings.value.find(t => String(t.id) === teachingId.value) || null
})
</script>

<style scoped>
/* 390px 等窄屏：第二个分隔斜杠「/」与当前条目名称绑定为一组，避免换行时斜杠单独落在行首或长标题溢出卡片右侧 */
.detail-breadcrumb-current {
  max-width: 100%;
  min-width: 0;
}
.detail-breadcrumb-tail {
  flex: 0 1 auto;
}
/* 窄屏：第一个分隔斜杠「/」与紧随其后的面包屑分组绑定，避免斜杠单独留在行尾 */
.detail-breadcrumb-middle {
  flex: 0 1 auto;
}
.detail-breadcrumb-middle > span:last-child {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.teaching-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.teaching-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.teaching-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.teaching-detail-page :deep(a:focus-visible),
.teaching-detail-page a:focus-visible,
.teaching-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.teaching-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.teaching-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 1024px) {
  .teaching-detail-page > header {
    container-type: inline-size;
    container-name: teaching-hero;
  }
  .teaching-detail-page header > .relative > div:first-child {
    flex: 1 1 0%;
  }
  .teaching-detail-page [data-detail-summary] {
    flex: 0 0 auto;
    width: 340px;
    min-width: 240px;
    max-width: min(340px, 40%);
  }
}

/* 可用宽度不足时（如平板或带侧栏的页面），将概览面板堆叠到正文下方 */
@container teaching-hero (max-width: 700px) {
  .teaching-detail-page > header > .relative {
    flex-direction: column;
    align-items: stretch;
  }
  .teaching-detail-page > header > .relative > [data-detail-summary] {
    width: 100%;
    min-width: 0;
    max-width: 100%;
    text-align: left;
  }
}

@media (max-width: 767px) {
  .teaching-detail-page header,
  .teaching-detail-page section,
  .teaching-detail-page > nav {
    padding: 1rem;
  }
  .teaching-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .teaching-detail-page [data-detail-summary] {
    width: 100%;
    max-width: 100%;
    min-width: 0;
    padding: 1rem;
  }
  .teaching-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .teaching-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .teaching-detail-page :deep(a:focus-visible),
  .teaching-detail-page a:focus-visible,
  .teaching-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .teaching-detail-page [class~="border-slate-700"],
  .teaching-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .teaching-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .teaching-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .teaching-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .teaching-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .teaching-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .teaching-detail-page [class~="border-slate-700"],
  .teaching-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .teaching-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .teaching-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .teaching-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .teaching-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .teaching-detail-page :deep(*) {
    transition: none !important;
  }
}

.teaching-detail-page .detail-index-list {
  padding: 3px;
}
.teaching-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.teaching-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .teaching-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .teaching-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #cffafe !important;
    border-color: #0e7490 !important;
  }
}
@media (prefers-color-scheme: dark) {
  .teaching-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .teaching-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #22d3ee !important;
  }
}

@media (max-width: 767px) {
  .teaching-detail-page .detail-index-list > :deep(a) {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
}
</style>
