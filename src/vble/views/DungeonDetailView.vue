<template>
  <div class="dungeon-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回秘境地城
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-cyan-300">秘境地城独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold truncate detail-breadcrumb-current">{{ dungeon?.name || '未知秘境' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
        DUNGEON ARCHIVE
      </span>
    </div>

    <div v-if="!dungeon" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定秘境场景档案</h2>
      <p class="text-sm text-slate-300 mb-4">该秘境 ID 不在当前网页归档中，请从秘境列表重新进入。</p>
      <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回秘境地城总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/60 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden">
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

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ dungeon.name }}
            </h1>

            <p v-if="dungeon.desc" class="text-sm sm:text-base text-slate-200 leading-relaxed border-l-2 border-cyan-400 pl-3">
              {{ dungeon.desc }}
            </p>
            <p v-else class="text-sm text-slate-500 italic">
              当前条目尚未收录完整说明原文。
            </p>

            <p class="text-[11px] text-slate-500 italic">
              本页仅展示地宫拓扑/地图图鉴已收录字段；未写入的楼层数、宝箱、推荐等级等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-3 min-w-[220px] shrink-0">
            <div>
              <div class="text-xs text-slate-400">核心机制 / 地貌</div>
              <div class="text-sm text-cyan-200 mt-0.5 leading-relaxed">
                {{ dungeon.features || '未收录' }}
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">出没魔物</div>
              <div class="text-sm text-rose-300 mt-0.5 leading-relaxed">
                {{ dungeon.monsters || '未收录' }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <div v-if="dungeon.mechanics" class="p-5 rounded-2xl bg-slate-900/95 border border-amber-500/30 space-y-2">
        <h2 class="text-base font-bold text-amber-300">⚡ 专属极限制约</h2>
        <p class="text-sm text-slate-200 leading-relaxed">{{ dungeon.mechanics }}</p>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🗂️ {{ isMapOnly ? '其他已收录地图' : '拓扑演进邻近节点' }}</h2>
        <div class="flex flex-wrap gap-2">
          <router-link
            v-for="node in nearbyProgression"
            :key="node.id"
            :to="'/vble/dungeons/' + node.id"
            :aria-current="node.id === dungeon.id ? 'page' : undefined"
            class="px-3 py-1.5 rounded-xl border text-xs transition-colors max-w-full break-words"
            :class="node.id === dungeon.id
              ? 'bg-cyan-950/50 border-cyan-500/40 text-cyan-200 font-bold'
              : 'bg-slate-950 border-slate-800 text-slate-300 hover:border-slate-600'"
          >
            {{ node.name }}
            <span v-if="node.tier" class="text-slate-500 font-mono ml-1">{{ node.tier }}</span>
          </router-link>
        </div>
        <p v-if="isMapOnly" class="text-[11px] text-slate-500">
          该地图未列入地宫拓扑；此处按地图图鉴收录顺序展示邻近的地图条目。
        </p>
        <p v-else class="text-[11px] text-slate-500">
          仅链接拓扑配置中的节点；部分节点可能只有名称与阶位，详情页会如实显示“未收录”字段。
        </p>
      </div>

      <div class="flex flex-wrap gap-2">
        <router-link custom to="/vble/dungeons" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="info" class="vble-nav-link">返回秘境列表</n-button>
        </router-link>
        <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary class="vble-nav-link">前往场景城镇</n-button>
        </router-link>
      </div>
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

  const mapItem = (GAME_DATABASE.maps || []).find((m: any) => m.id === id)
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

  const prog = dungeonProgression.find(p => p.id === id)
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
  return dungeon.value?.sourceLabel === '地图图鉴' && !dungeonProgression.some(p => p.id === dungeonId.value)
})

const nearbyProgression = computed<{ id: string; name: string; tier?: string }[]>(() => {
  const id = dungeonId.value
  if (isMapOnly.value) {
    const maps: { id: string; name: string; tier?: string }[] = GAME_DATABASE.maps || []
    const mapIndex = maps.findIndex(m => m.id === id)
    const start = Math.max(0, mapIndex - 3)
    return maps.slice(start, start + 8)
  }
  const idx = dungeonProgression.findIndex(p => p.id === id)
  if (idx < 0) return dungeonProgression.slice(0, 8)
  const start = Math.max(0, idx - 3)
  return dungeonProgression.slice(start, start + 8)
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
