<template>
  <div class="character-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-3 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/characters" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回英雄列表
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-amber-300">英雄独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ character?.name || '未知英雄' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        HERO ARCHIVE
      </span>
    </div>

    <section v-if="!character" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="character-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="character-missing-heading">未找到指定英雄档案</h1>
      <p class="text-sm text-slate-300 mb-4">该英雄 ID 不在当前网页归档中，请从英雄列表重新进入。</p>
      <router-link custom to="/vble/characters" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回英雄传记总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span
                class="px-3 py-1 rounded-full text-xs font-bold border"
                :class="character.party === 'light'
                  ? 'bg-amber-500/20 text-amber-300 border-amber-500/40'
                  : 'bg-purple-500/20 text-purple-300 border-purple-500/40'"
              >
                {{ character.partyText || '未标注阵营' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs font-mono border border-slate-700">
                ID: {{ character.id }}
              </span>
              <span v-if="character.role" class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700">
                {{ character.role }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight" id="character-detail-heading">
              {{ character.name }}
              <span v-if="character.title" class="text-lg sm:text-xl font-medium text-amber-300">「{{ character.title }}」</span>
            </h1>

            <p v-if="character.quote" class="text-base text-amber-100/90 italic border-l-2 border-amber-400 pl-3">
              {{ character.quote }}
            </p>

            <p v-if="character.bio" class="text-sm text-slate-200 leading-relaxed">
              {{ character.bio }}
            </p>

            <p class="text-xs text-slate-300 italic leading-relaxed">
              本页仅展示人物图鉴已收录字段；未写入的等级派生公式、命之座觉醒等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left md:text-right space-y-3 min-w-[220px] shrink-0" data-detail-summary>
            <div>
              <div class="text-xs text-slate-400">宿命特异神威绝技</div>
              <div class="text-sm font-bold text-cyan-300 mt-0.5">
                {{ character.signature_skill || '未收录' }}
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">双月纪元终局归宿</div>
              <div class="text-xs text-emerald-300 mt-0.5 leading-relaxed">
                {{ character.ending || '未收录' }}
              </div>
            </div>
          </div>
        </div>
      </header>

      <div class="grid grid-cols-1 lg:grid-cols-3 lg:items-start gap-5">
        <section class="lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-4" aria-labelledby="character-section-1-heading">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="character-section-1-heading"><span aria-hidden="true">📊</span> 六维潜能（图鉴原文）</h2>
          <div v-if="!statList.length" class="text-xs text-slate-400">未收录六维数值。</div>
          <div v-else class="grid grid-cols-2 sm:grid-cols-3 gap-2">
            <div
              v-for="stat in statList"
              :key="stat.key"
              class="p-3 rounded-xl bg-slate-950 border border-slate-800 text-center"
            >
              <div class="text-xs text-slate-400">{{ stat.name }}</div>
              <div class="text-xl font-mono font-black text-cyan-300 mt-1">{{ stat.value }}</div>
            </div>
          </div>
        </section>

        <div class="space-y-4">
          <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3" aria-labelledby="character-section-2-heading">
            <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="character-section-2-heading"><span aria-hidden="true">🛡️</span> 适配转职</h2>
            <div v-if="!(character.best_jobs || []).length" class="text-xs text-slate-400">未收录推荐职业。</div>
            <div
              v-for="job in character.best_jobs || []"
              :key="job.id"
              class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between gap-2"
            >
              <div class="text-sm font-bold text-amber-300">{{ job.name }}</div>
              <router-link custom v-if="resolveJobId(job.id)" :to="'/vble/jobs/' + resolveJobId(job.id)" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" :aria-label="'职业档案：' + job.name" size="tiny" round secondary type="info" class="shrink-0 vble-nav-link">职业档案</n-button>
              </router-link>
              <router-link custom v-else to="/vble/jobs" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" title="未收录该职业的独立档案" :aria-label="'职业列表：' + job.name + '（未收录独立档案）'" size="tiny" round secondary type="info" class="shrink-0 vble-nav-link">职业列表</n-button>
              </router-link>
            </div>
          </section>

          <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3" aria-labelledby="character-section-3-heading">
            <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="character-section-3-heading"><span aria-hidden="true">📖</span> 活跃主线章节</h2>
            <div v-if="!(character.chapters || []).length" class="text-xs text-slate-400">未收录章节锚点。</div>
            <div
              v-for="ch in character.chapters || []"
              :key="ch.id"
              class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex items-center justify-between gap-2"
            >
              <div class="text-xs text-slate-200">{{ ch.title }}</div>
              <router-link custom :to="'/vble/story/' + ch.id" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" :aria-label="'章节详情：' + ch.title" size="tiny" text type="warning" class="shrink-0 vble-nav-link">章节详情 <span aria-hidden="true">→</span></n-button>
              </router-link>
            </div>
          </section>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'
import { jobsList } from '../config/jobsConfig'

const route = useRoute()
const charId = computed(() => String(route.params.id || ''))

const character = computed(() => {
  return (GAME_DATABASE.characters || []).find((c: any) => c.id === charId.value) || null
})

// 人物图鉴使用下划线职业 ID，职业档案使用连字符；仅匹配已存在的职业档案。
const resolveJobId = (id: string): string | null => {
  const exact = jobsList.find(j => j.id === id)
  if (exact) return exact.id
  const normalized = id.replace(/_/g, '-')
  return jobsList.find(j => j.id.replace(/_/g, '-') === normalized)?.id || null
}

const STAT_KEYS = ['str', 'agi', 'vit', 'mag', 'spr', 'luck'] as const
const STAT_LABELS: Record<(typeof STAT_KEYS)[number], string> = {
  str: '力量 STR',
  agi: '敏捷 AGI',
  vit: '体质 VIT',
  mag: '魔力 MAG',
  spr: '精神 SPR',
  luck: '幸运 LUCK'
}

const statList = computed(() => {
  const stats = character.value?.stats as Record<string, number> | undefined
  if (!stats) return []
  return STAT_KEYS
    .filter(key => typeof stats[key] === 'number')
    .map(key => ({ key, name: STAT_LABELS[key], value: stats[key] }))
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
.character-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.character-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.character-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.character-detail-page :deep(a:focus-visible),
.character-detail-page a:focus-visible,
.character-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.character-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.character-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .character-detail-page [data-detail-summary] {
    max-width: 38%;
    flex: 0 1 auto;
  }
}

@media (max-width: 767px) {
  .character-detail-page header,
  .character-detail-page section,
  .character-detail-page > nav {
    padding: 1rem;
  }
  .character-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .character-detail-page [data-detail-summary] {
    width: 100%;
    padding: 1rem;
  }
  .character-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .character-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .character-detail-page :deep(a:focus-visible),
  .character-detail-page a:focus-visible,
  .character-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .character-detail-page [class~="border-slate-700"],
  .character-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .character-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .character-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .character-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .character-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .character-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .character-detail-page [class~="border-slate-700"],
  .character-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .character-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .character-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .character-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .character-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .character-detail-page :deep(*) {
    transition: none !important;
  }
}
</style>
