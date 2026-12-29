<template>
  <div class="armor-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回道具大典
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-amber-300">防具独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ armor?.name || '未知防具' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        ARMOR ARCHIVE
      </span>
    </div>

    <div v-if="!armor" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定防具档案</h2>
      <p class="text-sm text-slate-300 mb-4">该防具 ID 不在当前网页归档中，请从道具大典的防具列表重新进入。</p>
      <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回道具总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/40 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.12)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
              {{ armor.rarity || '未标注稀有度' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
              {{ armor.type || '未标注类型' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700">
              {{ armor.category || '未标注分类' }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ armor.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
            {{ armor.name }}
          </h1>

          <p v-if="armor.stats" class="text-sm font-semibold text-amber-200/90 border-l-2 border-amber-400 pl-3">
            {{ armor.stats }}
          </p>

          <p v-if="armor.effect" class="text-sm text-slate-200 leading-relaxed">
            {{ armor.effect }}
          </p>

          <div class="flex flex-wrap gap-3 text-xs text-slate-300">
            <span v-if="armor.job">装配权限：<strong class="text-cyan-300">{{ armor.job }}</strong></span>
            <span v-if="armor.origin">产出途径：<strong class="text-emerald-300">{{ armor.origin }}</strong></span>
          </div>

          <p class="text-[11px] text-slate-500 italic">
            本页仅展示防具图鉴已收录字段；未写入的精炼消耗、掉落坐标或套装共鸣以游戏实装为准。
          </p>
        </div>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">其他已收录防具</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          <router-link
            v-for="entry in allArmors"
            :key="entry.id"
            :to="'/vble/armors/' + entry.id"
            :title="entry.name"
            :aria-current="entry.id === armor.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors"
            :class="entry.id === armor.id
              ? 'bg-amber-950/50 border-amber-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-amber-200 truncate">{{ entry.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ entry.type }} · {{ entry.rarity }}</div>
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
const armorId = computed(() => String(route.params.id || ''))
const allArmors = computed(() => GAME_DATABASE.armors || [])
const armor = computed(() => allArmors.value.find((entry: any) => String(entry.id) === armorId.value) || null)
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
