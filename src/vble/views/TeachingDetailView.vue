<template>
  <div class="teaching-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <!-- 顶部导航与面包屑 -->
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-x-3 gap-y-2 min-w-0">
        <router-link custom to="/vble/teachings" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回秘传绝技列表
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-cyan-300">绝技秘传独立研习详单</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-baseline gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current">{{ teaching?.name || '未知秘传' }}</span>
        </span>
      </div>
      <div class="flex flex-wrap items-center gap-2">
        <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
          VBLE SECRET TEACHING v2.2.350
        </span>
      </div>
    </div>

    <!-- 未找到提示 -->
    <div v-if="!teaching" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定秘传绝技档案</h2>
      <p class="text-sm text-slate-300 mb-4">该绝技 ID 不在当前网页归档中，请从秘传列表重新进入。</p>
      <router-link custom to="/vble/teachings" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回秘传总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <!-- 主秘传头图名片卡片 -->
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/70 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div class="space-y-3 max-w-2xl min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono">
                {{ teaching.categoryName }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs font-mono border border-slate-700">
                导师: {{ teaching.mentor }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-rose-300 text-xs border border-slate-700">
                消耗: {{ teaching.cost }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-emerald-300 text-xs border border-slate-700">
                速度: {{ teaching.castSpeed }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-4xl font-black text-white tracking-tight leading-tight break-words">
              <span>{{ teaching.name }}</span>
            </h1>

            <p class="text-base text-cyan-200/90 italic border-l-2 border-cyan-400 pl-3 py-0.5">
              招式特效: {{ teaching.effect }}
            </p>

            <p class="text-xs sm:text-sm text-slate-200 leading-relaxed pt-1">
              {{ teaching.lore }}
            </p>
          </div>

          <!-- 右侧伤害公式与战术定式 -->
          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left lg:text-right space-y-3 w-full lg:w-auto lg:min-w-[240px] lg:max-w-[340px] shrink-0">
            <div>
              <div class="text-xs text-slate-400">实战数值伤害解算公式</div>
              <div class="text-xs font-mono font-bold text-amber-300 mt-0.5 leading-relaxed bg-slate-900 p-2 rounded border border-slate-800 break-words">{{ teaching.formula }}</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">官方战术克制与破阵思路</div>
              <div class="text-xs text-emerald-300 mt-0.5 leading-relaxed">{{ teaching.tactics }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 快速跳转至其他秘传 -->
      <div class="p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-3">
        <h2 class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-2">
          <span>⚡</span> 全秘传绝技索引目录
        </h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div
            v-for="t in allTeachings"
            :key="t.id"
            class="p-3 rounded-xl border transition-all"
            :class="t.id === teaching.id ? 'bg-cyan-950/60 border-cyan-500/40 text-cyan-300' : 'bg-slate-950 border-slate-800 hover:border-slate-700'"
          >
            <router-link :to="'/vble/teachings/' + t.id" :title="t.name" :aria-current="t.id === teaching.id ? 'page' : undefined" class="text-xs font-bold block truncate text-amber-300 mb-1">
              {{ t.name }}
            </router-link>
            <div class="flex justify-between text-[10px] text-slate-400">
              <span>{{ t.categoryName }}</span>
              <span class="text-cyan-300 font-mono">{{ t.cost }}</span>
            </div>
          </div>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { teachingsList, type TeachingItem } from '../config/teachingsConfig'

const route = useRoute()
const teachingId = computed(() => (route.params.id as string) || '')

const allTeachings = computed<TeachingItem[]>(() => teachingsList)

const teaching = computed<TeachingItem | null>(() => {
  return teachingsList.find(t => t.id === teachingId.value) || null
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
</style>
