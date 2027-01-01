<template>
  <div class="item-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-3 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回道具大典
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-emerald-300">道具独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ item?.name || '未知道具' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-emerald-500/20 text-emerald-300 text-xs font-mono font-bold border border-emerald-500/40">
        ITEM ARCHIVE
      </span>
    </div>

    <section v-if="!item" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="item-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="item-missing-heading">未找到指定道具档案</h1>
      <p class="text-sm text-slate-300 mb-4">该道具 ID 不在当前网页归档中，请从道具大典列表重新进入。</p>
      <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回道具总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-emerald-950/50 to-slate-900 border border-emerald-500/40 shadow-[0_0_30px_rgba(16,185,129,0.15)] relative overflow-hidden" aria-labelledby="item-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
              {{ item.type || '未标注类型' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
              {{ item.category || '未标注分类' }}
            </span>
            <span v-if="item.price !== undefined && item.price !== null && item.price !== ''" class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700 font-mono">
              {{ item.price }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ item.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight break-words" id="item-detail-heading">
            {{ item.name || '未知道具' }}
          </h1>

          <p v-if="item.effect" class="item-detail-effect text-sm text-emerald-100/90 border-l-2 border-emerald-400 pl-3">
            {{ item.effect }}
          </p>

          <p v-if="item.desc" class="text-sm text-slate-200 leading-relaxed">
            {{ item.desc }}
          </p>

          <p class="text-xs text-slate-300 italic leading-relaxed">
            本页仅展示道具图鉴已收录字段；未写入的掉落坐标、合成配方或使用限制以游戏实装为准。
          </p>
        </div>
      </header>

      <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="item-section-1-heading">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="item-section-1-heading">其他已收录道具</h2>
        <nav class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5 lg:items-start detail-index-list" aria-label="道具索引">
          <router-link
            v-for="(entry, index) in allItems"
            :key="entry.id + '-' + index"
            :to="'/vble/items/' + entry.id"
            :title="entry.name"
            :aria-current="entry.id === item.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors detail-index-link break-words"
            :class="entry.id === item.id
              ? 'bg-emerald-950/50 border-emerald-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-emerald-200 break-words">{{ entry.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ (entry.type !== undefined && entry.type !== null && entry.type !== '' ? entry.type : '未标注类型') }} <span aria-hidden="true">·</span> {{ (entry.category !== undefined && entry.category !== null && entry.category !== '' ? entry.category : '未标注分类') }}</div>
          </router-link>
        </nav>
        <p v-if="!allItems.length" class="text-xs text-slate-400">未收录道具索引。</p>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const itemId = computed(() => String(route.params.id || ''))
const allItems = computed(() => (GAME_DATABASE.items || []).filter((entry: any) => Boolean(entry) && entry.id != null))
const item = computed(() => allItems.value.find((entry: any) => String(entry.id) === itemId.value) || null)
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
.item-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.item-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.item-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.item-detail-page :deep(a:focus-visible),
.item-detail-page a:focus-visible,
.item-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.item-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.item-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .item-detail-page [data-detail-summary] {
    max-width: 38%;
    flex: 0 1 auto;
  }
}

@media (max-width: 767px) {
  .item-detail-page header,
  .item-detail-page section,
  .item-detail-page > nav {
    padding: 1rem;
  }
  .item-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .item-detail-page [data-detail-summary] {
    width: 100%;
    padding: 1rem;
  }
  .item-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .item-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .item-detail-page :deep(a:focus-visible),
  .item-detail-page a:focus-visible,
  .item-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .item-detail-page [class~="border-slate-700"],
  .item-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .item-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .item-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .item-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .item-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .item-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .item-detail-page [class~="border-slate-700"],
  .item-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .item-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .item-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .item-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .item-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .item-detail-page :deep(*) {
    transition: none !important;
  }
}

.item-detail-page .detail-index-list {
  padding: 3px;
}
.item-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.item-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .item-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .item-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #d1fae5 !important;
    border-color: #047857 !important;
  }
}
@media (prefers-color-scheme: dark) {
  .item-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .item-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #34d399 !important;
  }
}

@media (max-width: 767px) {
  .item-detail-page .detail-index-list > :deep(a) {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
}

/* 亮色模式：道具效果文字 text-emerald-100/90 为浅色主题未重映射的淡绿色，叠在浅绿色渐变头部上对比度约 1.0:1；改为深绿 */
@media (prefers-color-scheme: light) {
  .item-detail-effect {
    color: #065f46 !important;
  }
}
</style>
