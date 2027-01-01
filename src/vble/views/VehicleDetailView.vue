<template>
  <div class="vehicle-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-3 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/vehicles" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回载具名录
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-cyan-300">载具独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ vehicle?.name || '未知载具' }}</span>
        </span>
      </nav>
      <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
        VEHICLE ARCHIVE
      </span>
    </div>

    <section v-if="!vehicle" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="vehicle-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="vehicle-missing-heading">未找到指定载具档案</h1>
      <p class="text-sm text-slate-300 mb-4">该载具 ID 不在当前网页归档中，请从载具列表重新进入。</p>
      <router-link custom to="/vble/vehicles" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回载具总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/50 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden" aria-labelledby="vehicle-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
              {{ vehicle.type || '未标注类型' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700 font-mono">
              {{ (vehicle.speed !== undefined && vehicle.speed !== null && vehicle.speed !== '' ? vehicle.speed : '未收录速度') }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ vehicle.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight break-words" id="vehicle-detail-heading">
            {{ vehicle.name || '未知载具' }}
          </h1>

          <p v-if="vehicle.capability" class="detail-capability text-sm text-cyan-100/90 border-l-2 border-cyan-400 pl-3">
            {{ vehicle.capability }}
          </p>

          <p v-if="vehicle.desc" class="text-sm text-slate-200 leading-relaxed">
            {{ vehicle.desc }}
          </p>

          <p v-if="vehicle.lore" class="detail-lore text-xs text-purple-200/80 italic">
            {{ vehicle.lore }}
          </p>

          <p class="text-xs text-slate-300 italic leading-relaxed">
            本页仅展示载具图鉴已收录字段；未写入的解锁条件、坐标或操控细节以游戏实装为准。
          </p>
        </div>
      </header>

      <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3 min-w-0" aria-labelledby="vehicle-section-1-heading">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2" id="vehicle-section-1-heading"><span aria-hidden="true">🚗</span> 其他载具</h2>
        <nav class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5 lg:items-start detail-index-list" aria-label="载具索引">
          <router-link
            v-for="(item, index) in allVehicles"
            :key="item.id + '-' + index"
            :to="'/vble/vehicles/' + item.id"
            :title="item.name"
            :aria-current="item.id === vehicle.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors detail-index-link break-words"
            :class="item.id === vehicle.id
              ? 'bg-cyan-950/50 border-cyan-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-cyan-200 break-words">{{ item.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ (item.type !== undefined && item.type !== null && item.type !== '' ? item.type : '未标注类型') }} <span aria-hidden="true">·</span> {{ (item.speed !== undefined && item.speed !== null && item.speed !== '' ? item.speed : '未收录速度') }}</div>
          </router-link>
        </nav>
        <p v-if="!allVehicles.length" class="text-xs text-slate-400">未收录载具索引。</p>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const vehicleId = computed(() => String(route.params.id || ''))
const allVehicles = computed(() => (GAME_DATABASE.vehicles || []).filter((entry: any) => Boolean(entry) && entry.id != null))
const vehicle = computed(() => allVehicles.value.find((v: any) => String(v.id) === vehicleId.value) || null)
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
.vehicle-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.vehicle-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.vehicle-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.vehicle-detail-page :deep(a:focus-visible),
.vehicle-detail-page a:focus-visible,
.vehicle-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.vehicle-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.vehicle-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 768px) {
  .vehicle-detail-page [data-detail-summary] {
    max-width: 38%;
    flex: 0 1 auto;
  }
}

@media (max-width: 767px) {
  .vehicle-detail-page header,
  .vehicle-detail-page section,
  .vehicle-detail-page > nav {
    padding: 1rem;
  }
  .vehicle-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .vehicle-detail-page [data-detail-summary] {
    width: 100%;
    padding: 1rem;
  }
  .vehicle-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .vehicle-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .vehicle-detail-page :deep(a:focus-visible),
  .vehicle-detail-page a:focus-visible,
  .vehicle-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .vehicle-detail-page [class~="border-slate-700"],
  .vehicle-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .vehicle-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .vehicle-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .vehicle-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .vehicle-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .vehicle-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .vehicle-detail-page [class~="border-slate-700"],
  .vehicle-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .vehicle-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .vehicle-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .vehicle-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .vehicle-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .vehicle-detail-page :deep(*) {
    transition: none !important;
  }
}

.vehicle-detail-page .detail-index-list {
  padding: 3px;
}
.vehicle-detail-page :deep(.detail-index-link) {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.vehicle-detail-page :deep(.detail-index-link[aria-current="page"] > :first-child) {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .vehicle-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #f1f5f9 !important;
    border-color: #475569 !important;
  }
  .vehicle-detail-page :deep(.detail-index-link[aria-current="page"]) {
    background-color: #cffafe !important;
    border-color: #0e7490 !important;
  }
}
@media (prefers-color-scheme: dark) {
  .vehicle-detail-page :deep(.detail-index-link:is(:hover, :active):not([aria-current="page"])) {
    background-color: #1e293b !important;
    border-color: #64748b !important;
  }
  .vehicle-detail-page :deep(.detail-index-link[aria-current="page"]) {
    border-color: #22d3ee !important;
  }
}

@media (max-width: 767px) {
  .vehicle-detail-page .detail-index-list > :deep(a) {
    display: flex;
    flex-direction: column;
    justify-content: center;
  }
}

@media (prefers-color-scheme: light) {
  .vehicle-detail-page .detail-capability {
    color: #155e75 !important;
    -webkit-text-fill-color: #155e75 !important;
  }
  .vehicle-detail-page .detail-lore {
    color: #6b21a8 !important;
    -webkit-text-fill-color: #6b21a8 !important;
  }
}
</style>
