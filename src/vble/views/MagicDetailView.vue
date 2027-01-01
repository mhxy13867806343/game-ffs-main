<template>
  <div class="magic-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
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
          <span class="text-sm font-bold text-purple-300">魔法独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ magic?.name || '未知魔法' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-purple-500/20 text-purple-300 text-xs font-mono font-bold border border-purple-500/40">
        MAGIC ARCHIVE
      </span>
    </div>

    <section v-if="!magic" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="magic-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="magic-missing-heading">未找到指定魔法档案</h1>
      <p class="text-sm text-slate-300 mb-4">该魔法 ID 不在当前网页归档中，请从道具大典的魔法列表重新进入。</p>
      <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回道具总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/50 to-slate-900 border border-purple-500/40 shadow-[0_0_30px_rgba(168,85,247,0.12)] relative overflow-hidden" aria-labelledby="magic-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-purple-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-purple-500/20 text-purple-300 border border-purple-500/40">
              {{ magic.type || '未标注类型' }}
            </span>
            <span v-if="magic.cost !== undefined && magic.cost !== null && magic.cost !== ''" class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700 font-mono">
              {{ magic.cost }}
            </span>
            <span v-if="magic.target !== undefined && magic.target !== null && magic.target !== ''" class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700">
              目标：{{ magic.target }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ magic.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight break-words" id="magic-detail-heading">
            {{ magic.name || '未知魔法' }}
          </h1>

          <p v-if="magic.effect" class="magic-detail-effect text-sm text-purple-100/90 border-l-2 border-purple-400 pl-3">
            {{ magic.effect }}
          </p>

          <p v-if="magic.origin" class="text-xs text-slate-300">
            出处：<strong class="text-emerald-300">{{ magic.origin }}</strong>
          </p>

          <p class="text-xs text-slate-300 italic leading-relaxed">
            本页仅展示魔法图鉴已收录字段；未写入的伤害公式、习得等级或职业限制以游戏实装为准。
          </p>
        </div>
      </header>

      <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="magic-section-1-heading">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="magic-section-1-heading">其他已收录魔法</h2>
        <nav class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5 lg:items-start detail-index-list" aria-label="魔法索引">
          <router-link
            v-for="(entry, index) in allMagics"
            :key="entry.id + '-' + index"
            :to="'/vble/magic/' + entry.id"
            :title="entry.name"
            :aria-current="entry.id === magic.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors detail-index-link break-words"
            :class="entry.id === magic.id
              ? 'bg-purple-950/50 border-purple-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-purple-200 break-words">{{ entry.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ (entry.type !== undefined && entry.type !== null && entry.type !== '' ? entry.type : '未标注类型') }} <span aria-hidden="true">·</span> {{ (entry.cost !== undefined && entry.cost !== null && entry.cost !== '' ? entry.cost : '未标注消耗') }}</div>
          </router-link>
        </nav>
        <p v-if="!allMagics.length" class="text-xs text-slate-400">未收录魔法索引。</p>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const magicId = computed(() => String(route.params.id || ''))
const allMagics = computed(() => (GAME_DATABASE.magic || []).filter((entry: any) => Boolean(entry) && entry.id != null))
const magic = computed(() => allMagics.value.find((entry: any) => String(entry.id) === magicId.value) || null)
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
.magic-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.magic-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.magic-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.magic-detail-page :deep(a:focus-visible),
.magic-detail-page a:focus-visible,
.magic-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.magic-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.magic-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .magic-detail-page [data-detail-summary] {
    max-width: 38%;
    flex: 0 1 auto;
  }
}

@media (max-width: 767px) {
  .magic-detail-page header,
  .magic-detail-page section,
  .magic-detail-page > nav {
    padding: 1rem;
  }
  .magic-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .magic-detail-page [data-detail-summary] {
    width: 100%;
    padding: 1rem;
  }
  .magic-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .magic-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .magic-detail-page :deep(a:focus-visible),
  .magic-detail-page a:focus-visible,
  .magic-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .magic-detail-page [class~="border-slate-700"],
  .magic-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .magic-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .magic-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .magic-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .magic-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .magic-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .magic-detail-page [class~="border-slate-700"],
  .magic-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .magic-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .magic-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .magic-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .magic-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .magic-detail-page :deep(*) {
    transition: none !important;
  }
}

.magic-detail-page .detail-index-list {
  padding: 3px;
}
.magic-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.magic-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .magic-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .magic-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #f3e8ff !important;
    border-color: #7e22ce !important;
  }
}
@media (prefers-color-scheme: dark) {
  .magic-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .magic-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #c084fc !important;
  }
}

@media (max-width: 767px) {
  .magic-detail-page .detail-index-list > :deep(a) {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
}

/* 亮色模式：魔法效果文字 text-purple-100/90 为浅色主题未重映射的淡紫色，叠在浅紫色渐变头部上对比度约 1.0:1；改为深紫 */
@media (prefers-color-scheme: light) {
  .magic-detail-effect {
    color: #6b21a8 !important;
  }
}
</style>
