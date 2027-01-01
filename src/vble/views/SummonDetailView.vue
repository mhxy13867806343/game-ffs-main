<template>
  <div class="summon-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-3 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/summons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回召唤兽矩阵
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-amber-300">契约巨灵独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ summon?.name || '未知巨灵' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        SUMMON ARCHIVE
      </span>
    </div>

    <section v-if="!summon" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="summon-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="summon-missing-heading">未找到指定召唤兽契约档案</h1>
      <p class="text-sm text-slate-300 mb-4">该巨灵 ID 不在当前网页归档中，请从召唤列表重新进入。</p>
      <router-link custom to="/vble/summons" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回召唤兽列表</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden" aria-labelledby="summon-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-2xl" aria-hidden="true">{{ summon.icon || '🐉' }}</span>
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                {{ summon.rank || '未标注阶位' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
                {{ summon.element || '未标注属性' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-rose-300 text-xs border border-slate-700">
                {{ (summon.cost !== undefined && summon.cost !== null && summon.cost !== '' ? summon.cost : '未标注消耗') }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
                ID: {{ summon.id }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight break-words" id="summon-detail-heading">
              {{ summon.name || '未知巨灵' }}
            </h1>

            <p v-if="summon.skill_name" class="detail-accent text-base text-amber-100/90 italic border-l-2 border-amber-400 pl-3">
              极意招式：{{ summon.skill_name }}
            </p>

            <p v-if="summon.lore" class="text-sm text-slate-200 leading-relaxed">
              {{ summon.lore }}
            </p>

            <p class="text-xs text-slate-300 italic leading-relaxed">
              本页仅展示召唤图鉴已收录字段；未写入的伤害数值、破韧点、动画时长等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-3 min-w-[220px] shrink-0" data-detail-summary>
            <div>
              <div class="text-xs text-slate-400">契约试炼秘境</div>
              <div class="text-sm font-bold text-cyan-300 mt-0.5">
                {{ summon.trial_dungeon || '未收录' }}
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">全队常驻被动庇护</div>
              <div class="text-xs text-amber-300 mt-0.5 font-bold leading-relaxed">
                {{ summon.passive_blessing || '未收录' }}
              </div>
            </div>
          </div>
        </div>
      </header>

      <div class="grid grid-cols-1 lg:grid-cols-3 lg:items-start gap-5">
        <section class="lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="summon-section-1-heading">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="summon-section-1-heading"><span aria-hidden="true">✨</span> 招式机制（原文）</h2>
          <p class="text-sm text-slate-200 leading-relaxed">
            {{ summon.skill_desc || '未收录招式说明。' }}
          </p>
        </section>

        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="summon-section-2-heading">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="summon-section-2-heading"><span aria-hidden="true">🐉</span> 召唤兽索引</h2>
          <nav class="space-y-1.5 max-h-80 overflow-y-auto detail-index-list" aria-label="召唤兽索引">
            <router-link
              v-for="(s, index) in allSummons"
              :key="s.id + '-' + index"
              :to="'/vble/summons/' + s.id"
              :title="s.name"
              :aria-current="s.id === summon.id ? 'page' : undefined"
              class="p-2 rounded-lg transition-colors flex items-center justify-between gap-2 text-xs detail-index-link break-words flex-wrap"
              :class="s.id === summon.id
                ? 'bg-amber-950/60 text-amber-300 border border-amber-500/40'
                : 'hover:bg-slate-800 text-slate-300 border border-transparent'"
            >
              <span class="min-w-0 break-words"><span v-if="s.icon" aria-hidden="true">{{ s.icon }}</span> {{ s.name || '未知巨灵' }}</span>
              <span v-if="s.cost !== undefined && s.cost !== null && s.cost !== ''" class="text-[10px] text-cyan-300 shrink-0 break-words">{{ s.cost }}</span>
            </router-link>
          </nav>
          <p v-if="!allSummons.length" class="text-xs text-slate-400">未收录召唤兽索引。</p>
          <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" block size="small" round secondary type="warning" class="block pt-1 vble-nav-link">前往秘境地图</n-button>
          </router-link>
        </section>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const summonId = computed(() => String(route.params.id || ''))
const allSummons = computed(() => (GAME_DATABASE.summons || []).filter((entry: any) => Boolean(entry) && entry.id != null))
const summon = computed(() => allSummons.value.find((s: any) => String(s.id) === summonId.value) || null)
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
.summon-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.summon-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.summon-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.summon-detail-page :deep(a:focus-visible),
.summon-detail-page a:focus-visible,
.summon-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.summon-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.summon-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .summon-detail-page > header {
    container-type: inline-size;
    container-name: summon-hero;
  }
  .summon-detail-page header > .relative > div:first-child {
    flex: 1 1 0%;
  }
  .summon-detail-page [data-detail-summary] {
    flex: 0 0 auto;
    width: 320px;
    min-width: 220px;
    max-width: 40%;
  }
}

/* 可用宽度不足时（如平板或带侧栏的页面），将概览面板堆叠到正文下方 */
@container summon-hero (max-width: 700px) {
  .summon-detail-page > header > .relative {
    flex-direction: column;
    align-items: stretch;
  }
  .summon-detail-page > header > .relative > [data-detail-summary] {
    width: 100%;
    min-width: 0;
    max-width: 100%;
    text-align: left;
  }
}

@media (max-width: 767px) {
  .summon-detail-page header,
  .summon-detail-page section,
  .summon-detail-page > nav {
    padding: 1rem;
  }
  .summon-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .summon-detail-page [data-detail-summary] {
    width: 100%;
    max-width: 100%;
    min-width: 0;
    padding: 1rem;
  }
  .summon-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .summon-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .summon-detail-page :deep(a:focus-visible),
  .summon-detail-page a:focus-visible,
  .summon-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .summon-detail-page [class~="border-slate-700"],
  .summon-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .summon-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .summon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .summon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .summon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .summon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .summon-detail-page [class~="border-slate-700"],
  .summon-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .summon-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .summon-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .summon-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .summon-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .summon-detail-page :deep(*) {
    transition: none !important;
  }
}

.summon-detail-page .detail-index-list {
  padding: 3px;
}
.summon-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.summon-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .summon-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .summon-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #fef3c7 !important;
    border-color: #b45309 !important;
  }
}
@media (prefers-color-scheme: dark) {
  .summon-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .summon-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #fbbf24 !important;
  }
}

.summon-detail-page .detail-index-link:focus-visible {
  outline-offset: -2px;
}

@media (prefers-color-scheme: light) {
  .summon-detail-page .detail-accent {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}
</style>
