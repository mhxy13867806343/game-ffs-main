<template>
  <div class="job-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/jobs" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回职业体系
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-amber-300">经典职业独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ job?.name || '未知职业' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        JOB ARCHIVE
      </span>
    </div>

    <div v-if="!job" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定职业档案</h2>
      <p class="text-sm text-slate-300 mb-4">该职业 ID 不在当前网页归档中，请从职业列表重新进入。</p>
      <router-link custom to="/vble/jobs" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回职业体系列表</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl">
          <div class="flex flex-wrap items-center gap-2">
            <span
              class="px-3 py-1 rounded-full text-xs font-bold border"
              :class="getCrystalBadgeClass(job.crystal)"
            >
              {{ job.crystalName }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
              {{ job.role }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700">
              {{ job.equipTypes }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ job.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
            {{ job.name }}
          </h1>

          <p class="text-sm sm:text-base text-amber-100/90 border-l-2 border-amber-400 pl-3">
            固有天赋：{{ job.innateAbility }}
          </p>

          <p class="text-sm text-slate-200 leading-relaxed bg-slate-950/60 p-3 rounded-xl border border-slate-800">
            <span class="text-amber-300 font-bold">精通专精收益：</span>
            {{ job.masteryBonus }}
          </p>

          <p class="text-[11px] text-slate-500 italic">
            本页仅展示职业配置中心已收录字段；未写入的 ABP 数值表、技能 MP 消耗与六维补正倍率以游戏实装为准。
          </p>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <section class="lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">⚡ 标志性指令（原文）</h2>
          <div v-if="!job.signatureSkills.length" class="text-xs text-slate-500">未收录标志技能。</div>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div
              v-for="(skill, idx) in job.signatureSkills"
              :key="idx"
              class="p-3 rounded-xl bg-slate-950 border border-slate-800"
            >
              <div class="text-[10px] font-mono text-cyan-400 mb-1">SKILL {{ idx + 1 }}</div>
              <div class="text-sm font-bold text-white">{{ skill }}</div>
            </div>
          </div>
        </section>

        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🌀 职业索引</h2>
          <div class="space-y-1.5 max-h-80 overflow-y-auto">
            <router-link
              v-for="j in jobsList"
              :key="j.id"
              :to="'/vble/jobs/' + j.id"
              :title="j.name"
              :aria-current="j.id === job.id ? 'page' : undefined"
              class="p-2 rounded-lg transition-colors flex items-center justify-between gap-2 text-xs"
              :class="j.id === job.id
                ? 'bg-amber-950/60 text-amber-300 border border-amber-500/40'
                : 'hover:bg-slate-800 text-slate-300 border border-transparent'"
            >
              <span class="truncate min-w-0 max-w-[180px]">{{ j.name }}</span>
              <span class="text-[10px] text-slate-400 shrink-0">{{ j.crystalName }}</span>
            </router-link>
          </div>
          <router-link custom to="/vble/armory" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" block size="small" round secondary type="warning" class="block pt-1 vble-nav-link">前往配装模拟器</n-button>
          </router-link>
        </section>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { jobsList, type JobItem } from '../config/jobsConfig'

const route = useRoute()
const jobId = computed(() => String(route.params.id || ''))

const job = computed<JobItem | null>(() => {
  return jobsList.find(j => j.id === jobId.value) || null
})

const getCrystalBadgeClass = (crystal: string) => {
  switch (crystal) {
    case 'wind': return 'bg-emerald-500/20 text-emerald-300 border-emerald-500/40'
    case 'water': return 'bg-cyan-500/20 text-cyan-300 border-cyan-500/40'
    case 'fire': return 'bg-rose-500/20 text-rose-300 border-rose-500/40'
    case 'earth': return 'bg-amber-500/20 text-amber-300 border-amber-500/40'
    default: return 'bg-purple-500/20 text-purple-300 border-purple-500/40'
  }
}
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
