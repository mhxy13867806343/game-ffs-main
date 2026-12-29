<template>
  <div class="summon-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/summons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回召唤兽矩阵
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-amber-300">契约巨灵独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ summon?.name || '未知巨灵' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        SUMMON ARCHIVE
      </span>
    </div>

    <div v-if="!summon" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定召唤兽契约档案</h2>
      <p class="text-sm text-slate-300 mb-4">该巨灵 ID 不在当前网页归档中，请从召唤列表重新进入。</p>
      <router-link custom to="/vble/summons" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回召唤兽列表</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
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
                {{ summon.cost || '未标注消耗' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
                ID: {{ summon.id }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ summon.name }}
            </h1>

            <p v-if="summon.skill_name" class="text-base text-amber-100/90 italic border-l-2 border-amber-400 pl-3">
              极意招式：{{ summon.skill_name }}
            </p>

            <p v-if="summon.lore" class="text-sm text-slate-200 leading-relaxed">
              {{ summon.lore }}
            </p>

            <p class="text-[11px] text-slate-500 italic">
              本页仅展示召唤图鉴已收录字段；未写入的伤害数值、破韧点、动画时长等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-3 min-w-[220px] shrink-0">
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
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <section class="lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">✨ 招式机制（原文）</h2>
          <p class="text-sm text-slate-200 leading-relaxed">
            {{ summon.skill_desc || '未收录招式说明。' }}
          </p>
        </section>

        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🐉 召唤兽索引</h2>
          <div class="space-y-1.5 max-h-80 overflow-y-auto">
            <router-link
              v-for="s in allSummons"
              :key="s.id"
              :to="'/vble/summons/' + s.id"
              :title="s.name"
              :aria-current="s.id === summon.id ? 'page' : undefined"
              class="p-2 rounded-lg transition-colors flex items-center justify-between gap-2 text-xs"
              :class="s.id === summon.id
                ? 'bg-amber-950/60 text-amber-300 border border-amber-500/40'
                : 'hover:bg-slate-800 text-slate-300 border border-transparent'"
            >
              <span class="truncate min-w-0 max-w-[180px]">{{ s.icon }} {{ s.name }}</span>
              <span class="text-[10px] text-cyan-300 shrink-0">{{ s.cost }}</span>
            </router-link>
          </div>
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
const allSummons = computed(() => GAME_DATABASE.summons || [])
const summon = computed(() => allSummons.value.find((s: any) => s.id === summonId.value) || null)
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
