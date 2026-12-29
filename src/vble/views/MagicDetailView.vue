<template>
  <div class="magic-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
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
          <span class="text-sm font-bold text-purple-300">魔法独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ magic?.name || '未知魔法' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-purple-500/20 text-purple-300 text-xs font-mono font-bold border border-purple-500/40">
        MAGIC ARCHIVE
      </span>
    </div>

    <div v-if="!magic" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定魔法档案</h2>
      <p class="text-sm text-slate-300 mb-4">该魔法 ID 不在当前网页归档中，请从道具大典的魔法列表重新进入。</p>
      <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回道具总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-purple-950/50 to-slate-900 border border-purple-500/40 shadow-[0_0_30px_rgba(168,85,247,0.12)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-purple-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl">
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-3 py-1 rounded-full text-xs font-bold bg-purple-500/20 text-purple-300 border border-purple-500/40">
              {{ magic.type || '未标注类型' }}
            </span>
            <span v-if="magic.cost" class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700 font-mono">
              {{ magic.cost }}
            </span>
            <span v-if="magic.target" class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700">
              目标：{{ magic.target }}
            </span>
            <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
              ID: {{ magic.id }}
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
            {{ magic.name }}
          </h1>

          <p v-if="magic.effect" class="magic-detail-effect text-sm text-purple-100/90 border-l-2 border-purple-400 pl-3">
            {{ magic.effect }}
          </p>

          <p v-if="magic.origin" class="text-xs text-slate-300">
            出处：<strong class="text-emerald-300">{{ magic.origin }}</strong>
          </p>

          <p class="text-[11px] text-slate-500 italic">
            本页仅展示魔法图鉴已收录字段；未写入的伤害公式、习得等级或职业限制以游戏实装为准。
          </p>
        </div>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">其他已收录魔法</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          <router-link
            v-for="entry in allMagics"
            :key="entry.id"
            :to="'/vble/magic/' + entry.id"
            :title="entry.name"
            :aria-current="entry.id === magic.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors"
            :class="entry.id === magic.id
              ? 'bg-purple-950/50 border-purple-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600'"
          >
            <div class="text-xs font-bold text-purple-200 truncate">{{ entry.name }}</div>
            <div class="text-[11px] text-slate-400 mt-1">{{ entry.type }} · {{ entry.cost }}</div>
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
const magicId = computed(() => String(route.params.id || ''))
const allMagics = computed(() => GAME_DATABASE.magic || [])
const magic = computed(() => allMagics.value.find((entry: any) => String(entry.id) === magicId.value) || null)
</script>

<style scoped>
/* 亮色模式：魔法效果文字 text-purple-100/90 为浅色主题未重映射的淡紫色，叠在浅紫色渐变头部上对比度约 1.0:1；改为深紫 */
@media (prefers-color-scheme: light) {
  .magic-detail-effect {
    color: #6b21a8 !important;
  }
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
</style>
