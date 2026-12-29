<template>
  <div class="character-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/characters" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回英雄列表
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-amber-300">英雄独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ character?.name || '未知英雄' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        HERO ARCHIVE
      </span>
    </div>

    <div v-if="!character" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定英雄档案</h2>
      <p class="text-sm text-slate-300 mb-4">该英雄 ID 不在当前网页归档中，请从英雄列表重新进入。</p>
      <router-link custom to="/vble/characters" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回英雄传记总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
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

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ character.name }}
              <span v-if="character.title" class="text-lg sm:text-xl font-medium text-amber-300">「{{ character.title }}」</span>
            </h1>

            <p v-if="character.quote" class="text-base text-amber-100/90 italic border-l-2 border-amber-400 pl-3">
              {{ character.quote }}
            </p>

            <p v-if="character.bio" class="text-sm text-slate-200 leading-relaxed">
              {{ character.bio }}
            </p>

            <p class="text-[11px] text-slate-500 italic">
              本页仅展示人物图鉴已收录字段；未写入的等级派生公式、命之座觉醒等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left md:text-right space-y-3 min-w-[220px] shrink-0">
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
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <section class="lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-4">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">📊 六维潜能（图鉴原文）</h2>
          <div v-if="!statList.length" class="text-xs text-slate-500">未收录六维数值。</div>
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

        <section class="space-y-4">
          <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
            <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🛡️ 适配转职</h2>
            <div v-if="!(character.best_jobs || []).length" class="text-xs text-slate-500">未收录推荐职业。</div>
            <div
              v-for="job in character.best_jobs || []"
              :key="job.id"
              class="p-3 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between gap-2"
            >
              <div class="text-sm font-bold text-amber-300">{{ job.name }}</div>
              <router-link custom v-if="resolveJobId(job.id)" :to="'/vble/jobs/' + resolveJobId(job.id)" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="info" class="shrink-0 vble-nav-link">职业档案</n-button>
              </router-link>
              <router-link custom v-else to="/vble/jobs" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" title="未收录该职业的独立档案" size="tiny" round secondary type="info" class="shrink-0 vble-nav-link">职业列表</n-button>
              </router-link>
            </div>
          </div>

          <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
            <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">📖 活跃主线章节</h2>
            <div v-if="!(character.chapters || []).length" class="text-xs text-slate-500">未收录章节锚点。</div>
            <div
              v-for="ch in character.chapters || []"
              :key="ch.id"
              class="p-2.5 rounded-lg bg-slate-950 border border-slate-800 flex items-center justify-between gap-2"
            >
              <div class="text-xs text-slate-200">{{ ch.title }}</div>
              <router-link custom :to="'/vble/story/' + ch.id" v-slot="{ href, navigate, isExactActive }">
                <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" text type="warning" class="vble-nav-link">章节详情 →</n-button>
              </router-link>
            </div>
          </div>
        </section>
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
</style>
