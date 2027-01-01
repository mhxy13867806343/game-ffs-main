<template>
  <div class="content-container feather-stages py-8">
    <!-- Header -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
      <div class="min-w-0">
        <div class="feather-kicker inline-flex items-center gap-2 text-xs font-bold text-amber-400 uppercase tracking-wider mb-1">
          <span aria-hidden="true">🌈</span>
          <span>STORY & LEVEL ARCHIVE · 全 8 章 48 关全集</span>
        </div>
        <h1 class="text-3xl font-black text-white">七色光谱主线战役</h1>
      </div>

      <!-- Filters & Search -->
      <div class="flex flex-wrap items-center gap-3 w-full md:w-auto">
        <div class="relative flex-1 sm:flex-none min-w-0">
          <input
            id="feather-stage-search"
            v-model="searchKey"
            type="text"
            aria-label="搜索关卡名称、Boss 或掉落"
            placeholder="搜索关卡名称、Boss 或掉落..."
            class="feather-search-input min-h-[44px] md:min-h-[38px] bg-[#101726] border border-[#22314a] focus:border-amber-400 text-white placeholder-gray-400 text-xs px-3.5 py-2 pr-10 rounded-xl outline-none w-full sm:w-64 transition-colors"
            @keydown.esc="searchKey = ''"
          />
          <button
            v-if="searchKey"
            type="button"
            aria-label="清空关卡搜索关键词"
            @click="searchKey = ''"
            class="feather-clear-btn absolute right-1 top-1/2 -translate-y-1/2 min-w-[36px] min-h-[36px] inline-flex items-center justify-center text-gray-400 hover:text-white text-xs cursor-pointer bg-transparent border-0 rounded-lg"
          >
            ✕
          </button>
        </div>

        <div class="feather-filter-group flex flex-wrap bg-[#101726] border border-[#22314a] p-1 rounded-xl text-xs" role="group" aria-label="关卡类型筛选">
          <button
            v-for="type in filterTypes"
            :key="type.value"
            type="button"
            :aria-pressed="selectedType === type.value"
            @click="selectedType = type.value"
            class="feather-filter-btn px-3 py-1.5 rounded-lg transition-colors cursor-pointer"
            :class="selectedType === type.value ? 'feather-filter-btn-active bg-amber-500 text-gray-950 font-bold' : 'text-gray-400 hover:text-white'"
          >
            {{ type.label }}
          </button>
        </div>
      </div>
    </div>

    <!-- Chapter Selector Tabs -->
    <div class="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-2.5 mb-8" role="group" aria-label="主线章节切换">
      <button
        v-for="ch in CHAPTERS_DATA"
        :key="ch.id"
        type="button"
        :aria-pressed="activeChapterId === ch.id"
        @click="activeChapterId = ch.id"
        class="feather-chapter-btn min-h-[44px] p-3 rounded-xl border text-left transition-all flex flex-col justify-between cursor-pointer"
        :class="activeChapterId === ch.id
          ? 'feather-chapter-btn-active bg-[#152035] border-amber-400 shadow-[0_0_15px_rgba(245,158,11,0.25)] scale-[1.02]'
          : 'bg-[#0e1524] border-[#1f2a40] hover:border-gray-600'"
      >
        <div class="flex items-center justify-between mb-1.5 gap-1">
          <span aria-hidden="true" class="w-3 h-3 rounded-full shrink-0" :style="{ backgroundColor: ch.color, boxShadow: `0 0 6px ${ch.color}` }"></span>
          <span class="text-[10px] text-gray-400 font-mono">{{ ch.levelRange }}</span>
        </div>
        <div class="text-xs font-bold text-white mb-0.5 line-clamp-1">{{ ch.name }}</div>
        <div class="text-[10px] text-gray-400 line-clamp-1">{{ ch.theme }}</div>
      </button>
    </div>

    <!-- Current Chapter Info Banner -->
    <div
      v-if="currentChapter"
      class="feather-chapter-banner p-6 rounded-2xl border mb-6 flex flex-col md:flex-row md:items-center justify-between gap-6"
      :style="{ borderColor: `${currentChapter.color}50`, backgroundColor: `${currentChapter.color}0a` }"
    >
      <div class="space-y-1 min-w-0">
        <div class="flex flex-wrap items-center gap-2">
          <span class="feather-chapter-color inline-flex shrink-0 whitespace-nowrap px-2 py-0.5 rounded text-xs font-bold text-white" :style="{ backgroundColor: currentChapter.color }">
            {{ currentChapter.colorName }}
          </span>
          <span class="text-xs text-gray-400 font-mono">关卡范围: {{ currentChapter.levelRange }} · 推荐等级: {{ currentChapter.recommendLevel }}</span>
        </div>
        <h2 class="text-2xl font-extrabold text-white">
          {{ currentChapter.name }}
        </h2>
        <p class="text-sm text-gray-300">
          主题: {{ currentChapter.theme }} ｜ {{ currentChapter.subTheme }}
        </p>
      </div>

      <div class="feather-boss-banner bg-black/40 border border-white/10 px-5 py-3 rounded-xl flex items-center gap-4 shrink-0">
        <div aria-hidden="true" class="text-3xl">👑</div>
        <div class="min-w-0">
          <div class="text-[11px] text-gray-400">章节终极主 Boss:</div>
          <div class="feather-accent-amber text-base font-bold text-amber-300">{{ currentChapter.boss }}</div>
        </div>
      </div>
    </div>

    <!-- Live filter count summary -->
    <div class="flex flex-wrap items-center justify-between gap-2 mb-4 text-xs text-gray-400" role="status" aria-live="polite">
      <span>
        {{ currentChapter?.name }} · 显示 <strong class="text-white">{{ filteredLevels.length }}</strong> / {{ currentChapter?.levels.length ?? 0 }} 关
      </span>
      <button
        v-if="hasActiveFilters"
        type="button"
        @click="resetFilters"
        class="feather-reset-inline text-amber-400 hover:underline font-semibold cursor-pointer bg-transparent border-0 px-2 py-1 rounded"
      >
        重置筛选条件
      </button>
    </div>

    <!-- Levels Grid -->
    <div v-if="filteredLevels.length > 0" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
      <div
        v-for="lvl in filteredLevels"
        :key="lvl.code"
        class="feather-level-card p-5 rounded-2xl bg-[#0e1625] border border-[#1e2a42] hover:border-amber-400/50 transition-all flex flex-col justify-between group"
      >
        <div>
          <div class="flex flex-wrap items-center justify-between gap-2 mb-3">
            <span
              class="px-2.5 py-1 rounded-lg text-xs font-black font-mono"
              :class="{
                'feather-type-boss bg-red-500/20 text-red-400 border border-red-500/40': lvl.type === 'boss',
                'feather-type-elite bg-purple-500/20 text-purple-400 border border-purple-500/40': lvl.type === 'elite',
                'feather-type-normal bg-blue-500/20 text-blue-400 border border-blue-500/40': lvl.type === 'normal'
              }"
            >
              {{ lvl.code }} {{ lvl.type === 'boss' ? '【主Boss关】' : lvl.type === 'elite' ? '【精英关】' : '' }}
            </span>
            <span class="text-[11px] text-gray-400 font-mono">{{ lvl.recommendLevel }}</span>
          </div>

          <h3 class="text-lg font-bold text-white group-hover:text-amber-400 transition-colors mb-2">
            {{ lvl.name }}
          </h3>

          <div class="text-xs text-gray-300 mb-2">
            <span class="text-gray-400 font-medium">任务目标:</span> {{ lvl.target }}
          </div>

          <div v-if="lvl.boss" class="feather-level-boss text-xs text-red-300 mb-2">
            <span class="feather-accent-red text-red-400 font-medium">遭遇首领:</span> {{ lvl.boss }}
          </div>

          <p class="text-[11px] text-gray-400 leading-relaxed mb-4">
            <span class="text-gray-400 font-medium">关卡机制:</span> {{ lvl.features }}
          </p>
        </div>

        <div class="feather-level-drop pt-3 border-t border-[#182335] text-[11px] text-amber-300/90 font-mono">
          <span aria-hidden="true">🎁</span> 奖励掉落: {{ lvl.drops }}
        </div>
      </div>
    </div>

    <!-- Empty State -->
    <div
      v-else
      class="feather-empty-state text-center py-14 px-6 rounded-2xl bg-[#0e1625] border border-[#1e2a42] space-y-3"
    >
      <div aria-hidden="true" class="text-3xl">🔍</div>
      <div class="text-sm font-bold text-white">当前章节下未找到匹配的关卡</div>
      <p class="text-xs text-gray-400">可尝试清空搜索关键词、切换关卡类型，或选择其他章节查看。</p>
      <button
        type="button"
        @click="resetFilters"
        class="feather-reset-btn min-h-[44px] px-5 py-2 rounded-xl bg-amber-500 hover:bg-amber-400 text-gray-950 text-xs font-bold cursor-pointer transition-colors"
      >
        重置搜索与筛选
      </button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch } from 'vue'
import { useRoute } from 'vue-router'
import { CHAPTERS_DATA } from '../data/gameData'

const route = useRoute()

const parseChapterId = (raw: unknown): number => {
  const num = Number(raw)
  return CHAPTERS_DATA.some(c => c.id === num) ? num : (CHAPTERS_DATA[0]?.id ?? 1)
}

const activeChapterId = ref(parseChapterId(route.query.chapter))
const selectedType = ref<'all' | 'normal' | 'elite' | 'boss'>('all')
const searchKey = ref('')

watch(
  () => route.query.chapter,
  (nextChapter) => {
    if (nextChapter !== undefined) {
      activeChapterId.value = parseChapterId(nextChapter)
    }
  }
)

const filterTypes = [
  { label: '全部', value: 'all' as const },
  { label: '普通关', value: 'normal' as const },
  { label: '精英关', value: 'elite' as const },
  { label: 'Boss关', value: 'boss' as const }
]

const currentChapter = computed(() => {
  return CHAPTERS_DATA.find(c => c.id === activeChapterId.value) || CHAPTERS_DATA[0]
})

const hasActiveFilters = computed(() => {
  return selectedType.value !== 'all' || searchKey.value.trim().length > 0
})

const resetFilters = () => {
  selectedType.value = 'all'
  searchKey.value = ''
}

const filteredLevels = computed(() => {
  if (!currentChapter.value) return []
  const q = searchKey.value.trim().toLowerCase()
  return currentChapter.value.levels.filter(lvl => {
    const matchType = selectedType.value === 'all' || lvl.type === selectedType.value
    const matchSearch = !q ||
      lvl.name.toLowerCase().includes(q) ||
      lvl.code.toLowerCase().includes(q) ||
      lvl.target.toLowerCase().includes(q) ||
      lvl.drops.toLowerCase().includes(q) ||
      lvl.features.toLowerCase().includes(q) ||
      (lvl.boss ? lvl.boss.toLowerCase().includes(q) : false)
    return matchType && matchSearch
  })
})
</script>

<style scoped>
.feather-stages :is(a, button, input):focus-visible {
  outline: 2px solid #fbbf24;
  outline-offset: 2px;
}

.feather-chapter-color {
  background-color: #1e293b !important;
  background-image: none !important;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}

@media (max-width: 767px) {
  .feather-filter-btn,
  .feather-reset-inline {
    min-height: 44px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .feather-clear-btn {
    min-width: 44px;
    min-height: 44px;
  }
}

@media (prefers-color-scheme: light) {
  .feather-stages :is(a, button, input):focus-visible {
    outline-color: #b45309;
  }

  .feather-kicker,
  .feather-accent-amber,
  .feather-reset-inline {
    color: #b45309 !important;
  }

  .feather-accent-red,
  .feather-level-boss {
    color: #b91c1c !important;
  }

  .feather-filter-btn-active,
  .feather-reset-btn {
    color: #0f172a !important;
  }

  .feather-chapter-btn-active {
    background-color: #fffbeb !important;
    border-color: #d97706 !important;
    box-shadow: 0 4px 14px rgba(217, 119, 6, 0.16) !important;
  }

  .feather-chapter-banner {
    background-color: #ffffff !important;
  }

  .feather-boss-banner {
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
  }

  .feather-type-boss {
    background-color: #fee2e2 !important;
    border-color: #fca5a5 !important;
    color: #991b1b !important;
  }

  .feather-type-elite {
    background-color: #f3e8ff !important;
    border-color: #d8b4fe !important;
    color: #6b21a8 !important;
  }

  .feather-type-normal {
    background-color: #dbeafe !important;
    border-color: #93c5fd !important;
    color: #1d4ed8 !important;
  }

  .feather-level-drop {
    border-color: #e2e8f0 !important;
    color: #92400e !important;
  }
}
</style>
