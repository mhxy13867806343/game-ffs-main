<template>
  <div class="dungeon-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-3 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回秘境地城
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-cyan-300">秘境地城独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ dungeon?.name || '未知秘境' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
        DUNGEON ARCHIVE
      </span>
    </div>

    <section v-if="!dungeon" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="dungeon-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="dungeon-missing-heading">未找到指定秘境场景档案</h1>
      <p class="text-sm text-slate-300 mb-4">该秘境 ID 不在当前网页归档中，请从秘境列表重新进入。</p>
      <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回秘境地城总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/60 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden" aria-labelledby="dungeon-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono">
                {{ dungeon.tier }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700">
                {{ dungeon.typeText }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700 font-mono">
                ID: {{ dungeon.id }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700">
                来源：{{ dungeon.sourceLabel }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight break-words" id="dungeon-detail-heading">
              {{ dungeon.name || '未知秘境' }}
            </h1>

            <p v-if="dungeon.desc" class="text-sm sm:text-base text-slate-200 leading-relaxed border-l-2 border-cyan-400 pl-3">
              {{ dungeon.desc }}
            </p>
            <p v-else class="text-sm text-slate-400 italic">
              当前条目尚未收录完整说明原文。
            </p>

            <p class="text-xs text-slate-300 italic leading-relaxed">
              本页仅展示地宫拓扑/地图图鉴已收录字段；未写入的楼层数、宝箱、推荐等级等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-3 min-w-[220px] shrink-0" data-detail-summary>
            <div>
              <div class="text-xs text-slate-400">核心机制 / 地貌</div>
              <div class="text-sm text-cyan-200 mt-0.5 leading-relaxed detail-summary-balance">
                {{ dungeon.features || '未收录' }}
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">出没魔物</div>
              <div class="text-sm text-rose-300 mt-0.5 leading-relaxed detail-summary-balance">
                {{ dungeon.monsters || '未收录' }}
              </div>
            </div>
          </div>
        </div>
      </header>

      <section v-if="dungeon.mechanics" class="p-5 rounded-2xl bg-slate-900/95 border border-amber-500/30 space-y-2 min-w-0" aria-labelledby="dungeon-section-1-heading">
        <h2 class="text-base font-bold text-amber-300" id="dungeon-section-1-heading"><span aria-hidden="true">⚡</span> 专属极限制约</h2>
        <p class="text-sm text-slate-200 leading-relaxed">{{ dungeon.mechanics }}</p>
      </section>

      <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="dungeon-section-2-heading">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="dungeon-section-2-heading"><span aria-hidden="true">🗂️</span> {{ isMapOnly ? '其他已收录地图' : '拓扑演进邻近节点' }}</h2>
        <nav class="flex flex-wrap gap-2 detail-index-list" aria-label="秘境索引">
          <router-link
            v-for="(node, index) in nearbyProgression"
            :key="node.id + '-' + index"
            :to="'/vble/dungeons/' + node.id"
            :aria-current="node.id === dungeon.id ? 'page' : undefined"
            class="px-3 py-1.5 rounded-xl border text-xs transition-colors max-w-full break-words detail-index-link detail-node-link"
            :class="node.id === dungeon.id
              ? 'bg-cyan-950/50 border-cyan-500/40 text-cyan-200 font-bold'
              : 'bg-slate-950 border-slate-800 text-slate-300 hover:border-slate-600'"
          >
            <span>{{ node.name || '未知秘境' }}</span>
            <span v-if="node.tier" class="text-slate-400 font-mono ml-1">{{ node.tier }}</span>
          </router-link>
        </nav>
        <p v-if="!nearbyProgression.length" class="text-xs text-slate-400">未收录秘境索引。</p>
        <p v-if="isMapOnly" class="text-[11px] text-slate-400">
          该地图未列入地宫拓扑；此处按地图图鉴收录顺序展示邻近的地图条目。
        </p>
        <p v-else class="text-[11px] text-slate-400">
          仅链接拓扑配置中的节点；部分节点可能只有名称与阶位，详情页会如实显示“未收录”字段。
        </p>
      </section>

      <nav class="flex flex-wrap gap-2" aria-label="秘境相关入口">
        <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="info" class="vble-nav-link">返回秘境列表</n-button>
        </router-link>
        <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary class="vble-nav-link">前往场景城镇</n-button>
        </router-link>
      </nav>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { dungeonProgression } from '../config/dungeonProgression'
import { GAME_DATABASE } from '../data/gameDatabase'

interface DungeonDetailModel {
  id: string
  name: string
  tier: string
  typeText: string
  desc: string
  features: string
  monsters: string
  mechanics?: string
  sourceLabel: string
}

const route = useRoute()
const dungeonId = computed(() => String(route.params.id || ''))

const dungeon = computed<DungeonDetailModel | null>(() => {
  const id = dungeonId.value
  if (!id) return null

  const mapItem = (GAME_DATABASE.maps || []).find((m: any) => m?.id != null && String(m.id) === id)
  if (mapItem) {
    return {
      id: mapItem.id,
      name: mapItem.name,
      tier: mapItem.tier || '未标注阶位',
      typeText: mapItem.type || '地图图鉴条目',
      desc: mapItem.desc || '',
      features: mapItem.features || '',
      monsters: mapItem.monsters || '',
      mechanics: mapItem.mechanics || undefined,
      sourceLabel: '地图图鉴'
    }
  }

  const prog = (dungeonProgression || []).find(p => p?.id != null && String(p.id) === id)
  if (prog) {
    return {
      id: prog.id,
      name: prog.name,
      tier: prog.tier || '未标注阶位',
      typeText: '地宫拓扑演进节点',
      desc: prog.desc || '',
      features: '',
      monsters: '',
      sourceLabel: '地宫拓扑'
    }
  }

  return null
})

const isMapOnly = computed(() => {
  return dungeon.value?.sourceLabel === '地图图鉴' && !(dungeonProgression || []).some(p => p?.id != null && String(p.id) === dungeonId.value)
})

const nearbyProgression = computed<{ id: string; name: string; tier?: string }[]>(() => {
  const id = dungeonId.value
  if (!dungeon.value) return []
  const nodes: { id: string; name: string; tier?: string }[] =
    ((isMapOnly.value ? GAME_DATABASE.maps : dungeonProgression) || [])
      .filter((node: any) => Boolean(node) && node.id != null)
  const idx = nodes.findIndex(node => String(node.id) === id)
  if (idx < 0) return nodes.slice(0, 8)
  const start = Math.max(0, idx - 3)
  return nodes.slice(start, start + 8)
})
</script>

<style scoped>
/* 概览面板文字换行时均衡各行长度，避免末行只剩一个字（如 375px 与桌面端 320px 面板下的「…世界分裂裂痕」） */
.dungeon-detail-page [data-detail-summary] .detail-summary-balance {
  text-wrap: balance;
}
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
.dungeon-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.dungeon-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.dungeon-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.dungeon-detail-page :deep(a:focus-visible),
.dungeon-detail-page a:focus-visible,
.dungeon-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.dungeon-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.dungeon-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .dungeon-detail-page > header {
    container-type: inline-size;
    container-name: dungeon-hero;
  }
  .dungeon-detail-page header > .relative > div:first-child {
    flex: 1 1 0%;
  }
  .dungeon-detail-page [data-detail-summary] {
    flex: 0 0 auto;
    width: 320px;
    min-width: 220px;
    max-width: 40%;
  }
}

/* 可用宽度不足时（如平板或带侧栏的页面），将概览面板堆叠到正文下方 */
@container dungeon-hero (max-width: 700px) {
  .dungeon-detail-page > header > .relative {
    flex-direction: column;
    align-items: stretch;
  }
  .dungeon-detail-page > header > .relative > [data-detail-summary] {
    width: 100%;
    min-width: 0;
    max-width: 100%;
    text-align: left;
  }
}

@media (max-width: 767px) {
  .dungeon-detail-page header,
  .dungeon-detail-page section,
  .dungeon-detail-page > nav {
    padding: 1rem;
  }
  .dungeon-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .dungeon-detail-page [data-detail-summary] {
    width: 100%;
    max-width: 100%;
    min-width: 0;
    padding: 1rem;
  }
  .dungeon-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .dungeon-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .dungeon-detail-page :deep(a:focus-visible),
  .dungeon-detail-page a:focus-visible,
  .dungeon-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .dungeon-detail-page [class~="border-slate-700"],
  .dungeon-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .dungeon-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .dungeon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .dungeon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .dungeon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .dungeon-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .dungeon-detail-page [class~="border-slate-700"],
  .dungeon-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .dungeon-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .dungeon-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .dungeon-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .dungeon-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .dungeon-detail-page :deep(*) {
    transition: none !important;
  }
}

.dungeon-detail-page .detail-index-list {
  padding: 3px;
}
.dungeon-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.dungeon-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .dungeon-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .dungeon-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #cffafe !important;
    border-color: #0e7490 !important;
  }
}
@media (prefers-color-scheme: dark) {
  .dungeon-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .dungeon-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #22d3ee !important;
  }
}

.dungeon-detail-page :deep(.detail-node-link) {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.25rem;
}
</style>
