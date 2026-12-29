<template>
  <div class="vehicle-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/vehicles" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回载具名录
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-cyan-300">载具独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold truncate detail-breadcrumb-current">{{ vehicle?.name || '未知载具' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
        VEHICLE ARCHIVE
      </span>
    </div>

    <div v-if="!vehicle" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定载具档案</h2>
      <p class="text-sm text-slate-300 mb-4">该载具 ID 不在当前网页归档中，请从载具列表重新进入。</p>
      <router-link custom to="/vble/vehicles" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回载具总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/50 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
              {{ vehicle.type || '未标注类型' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700 font-mono">
              {{ vehicle.speed || '未收录速度' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ vehicle.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
            {{ vehicle.name }}
          </h1>

          <p v-if="vehicle.capability" class="text-sm text-cyan-100/90 border-l-2 border-cyan-400 pl-3">
            {{ vehicle.capability }}
          </p>

          <p v-if="vehicle.desc" class="text-sm text-slate-200 leading-relaxed">
            {{ vehicle.desc }}
          </p>

          <p v-if="vehicle.lore" class="text-xs text-purple-200/80 italic">
            {{ vehicle.lore }}
          </p>

          <p class="text-[11px] text-slate-500 italic">
            本页仅展示载具图鉴已收录字段；未写入的解锁条件、坐标或操控细节以游戏实装为准。
          </p>
        </div>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🚗 其他载具</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          <router-link
            v-for="item in allVehicles"
            :key="item.id"
            :to="'/vble/vehicles/' + item.id"
            :title="item.name"
            :aria-current="item.id === vehicle.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors"
            :class="item.id === vehicle.id
              ? 'bg-cyan-950/50 border-cyan-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-cyan-200 truncate">{{ item.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ item.type }} · {{ item.speed }}</div>
          </router-link>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const vehicleId = computed(() => String(route.params.id || ''))
const allVehicles = computed(() => GAME_DATABASE.vehicles || [])
const vehicle = computed(() => allVehicles.value.find((v: any) => v.id === vehicleId.value) || null)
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
</style>
