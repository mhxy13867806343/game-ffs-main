<template>
  <div class="home-view min-h-screen flex flex-col bg-[#0b0e14]">
    <!-- 主体区域 -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 flex-1 w-full flex flex-col gap-10">
      <!-- 全局社交分享横幅 (展示全部11个社交平台) -->
      <SocialShareBar mode="banner" />

      <!-- 板块一：游戏列表 -->
      <section class="home-section" aria-labelledby="home-games-heading">
        <div class="home-section-heading flex items-center justify-between gap-4 pb-4 border-b border-[#1c2538] mb-6">
          <div class="flex flex-wrap items-center gap-3 min-w-0">
            <div class="w-2.5 h-6 rounded bg-blue-500 shrink-0" aria-hidden="true"></div>
            <h1 id="home-games-heading" class="text-xl sm:text-2xl font-black text-white tracking-wide">
              游戏列表
            </h1>
            <span class="home-count text-xs text-gray-300 bg-white/5 px-2.5 py-0.5 rounded-full font-mono whitespace-nowrap">
              共 {{ filteredGames.length }} 款
            </span>
          </div>
        </div>

        <!-- 响应式游戏卡片网格 -->
        <div v-if="filteredGames.length > 0" class="home-grid grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          <GameCard
            v-for="game in filteredGames"
            :key="game.id"
            :game="game"
          />
        </div>

        <div v-else class="home-empty text-center px-4 py-12 text-gray-300 bg-[#121824] rounded-xl border border-[#1e273a]">
          未找到匹配的游戏
        </div>
      </section>

      <!-- 板块二：游戏文档 -->
      <section class="home-section" aria-labelledby="home-docs-heading">
        <div class="home-section-heading flex items-center justify-between gap-4 pb-4 border-b border-[#1c2538] mb-6">
          <div class="flex flex-wrap items-center gap-3 min-w-0">
            <div class="w-2.5 h-6 rounded bg-emerald-500 shrink-0" aria-hidden="true"></div>
            <h2 id="home-docs-heading" class="text-xl sm:text-2xl font-black text-white tracking-wide">
              游戏文档
            </h2>
            <span class="home-count text-xs text-gray-300 bg-white/5 px-2.5 py-0.5 rounded-full font-mono whitespace-nowrap">
              共 {{ filteredDocs.length }} 篇
            </span>
          </div>
        </div>

        <!-- 响应式文档卡片网格 -->
        <div v-if="filteredDocs.length > 0" class="home-grid grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-6">
          <DocCard
            v-for="doc in filteredDocs"
            :key="doc.id"
            :doc="doc"
          />
        </div>

        <div v-else class="home-empty text-center px-4 py-12 text-gray-300 bg-[#121824] rounded-xl border border-[#1e273a]">
          未找到匹配的文档
        </div>
      </section>
      <p class="sr-only" role="status" aria-live="polite" aria-atomic="true">{{ normalizedQuery ? '筛选结果：' + filteredGames.length + ' 款游戏，' + filteredDocs.length + ' 篇文档' : '' }}</p>
    </main>


    <!-- 极简页脚 -->
    <AppFooter />
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import GameCard from '@/components/GameCard.vue'
import DocCard from '@/components/DocCard.vue'
import AppFooter from '@/components/AppFooter.vue'
import SocialShareBar from '@/components/SocialShareBar.vue'
import { gameList, docList } from '@/data/games'

const props = defineProps<{
  searchQuery?: string
}>()

const normalizedQuery = computed(() => (props.searchQuery ?? '').trim().toLowerCase())

const matchesQuery = (item: { title: string; subtitle: string }) => {
  const q = normalizedQuery.value
  return (item.title ?? '').toLowerCase().includes(q) || (item.subtitle ?? '').toLowerCase().includes(q)
}

const filteredGames = computed(() => normalizedQuery.value ? gameList.filter(matchesQuery) : gameList)
const filteredDocs = computed(() => normalizedQuery.value ? docList.filter(matchesQuery) : docList)
</script>

<style scoped>
.home-view {
  width: 100%;
  min-width: 0;
}
.home-section,
.home-grid > :deep(*) {
  min-width: 0;
}
.home-section :is(h1, h2) {
  overflow-wrap: anywhere;
}
.home-grid {
  grid-template-columns: minmax(0, 1fr);
}
@media (min-width: 640px) {
  .home-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (min-width: 768px) {
  .home-grid {
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }
}
@media (min-width: 1024px) {
  .home-grid {
    grid-template-columns: repeat(4, minmax(0, 1fr));
  }
}
.home-view :deep(.home-portal-card) {
  max-width: 100%;
  min-height: 44px;
}
.home-view :deep(.home-portal-card:focus-visible),
.home-view :deep(main a:focus-visible),
.home-view :deep(main button:focus-visible) {
  outline: 3px solid #67e8f9;
  outline-offset: 2px;
}

@media (prefers-color-scheme: dark) {
  .home-section-heading,
  .home-empty {
    border-color: #475569;
  }
  .home-view .home-count,
  .home-view .home-empty,
  .home-view :deep(.home-portal-card :is(.text-gray-400, .text-gray-500)) {
    color: #cbd5e1 !important;
  }
  .home-view :deep(.home-portal-card) {
    border-color: #475569;
  }
  .home-view :deep(.home-portal-card:hover) {
    border-color: #60a5fa;
  }
}
@media (prefers-color-scheme: light) {
  .home-section-heading,
  .home-empty {
    border-color: #64748b !important;
  }
  .home-view .home-count,
  .home-view .home-empty {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .home-view :deep(.home-portal-card) {
    background-color: #ffffff !important;
    border-color: #64748b;
  }
  .home-view :deep(.home-portal-card:hover) {
    border-color: #0369a1;
  }
  .home-view :deep(.home-portal-card :is(.text-gray-400, .text-gray-500)) {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .home-view :deep(.home-portal-card .text-blue-400) {
    color: #1d4ed8 !important;
  }
  .home-view :deep(.home-portal-card .text-emerald-400) {
    color: #065f46 !important;
  }
  .home-view :deep(.home-portal-card h3.group-hover\:text-blue-400) {
    color: #0f172a !important;
  }
  .home-view :deep(.home-portal-card:hover h3) {
    color: #075985 !important;
  }
  .home-view :deep(.home-portal-card .home-portal-card-badge) {
    background-color: rgba(15, 23, 42, 0.86) !important;
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
  }
  .home-view :deep(.home-portal-card:focus-visible),
  .home-view :deep(main a:focus-visible),
  .home-view :deep(main button:focus-visible) {
    outline-color: #0369a1;
  }
}

@media (max-width: 767px) {
  .home-view > main {
    padding-top: 1.25rem;
    padding-bottom: 1.5rem;
    gap: 2rem;
  }
  .home-grid {
    gap: 1.25rem;
  }
  .home-section-heading {
    padding-bottom: 0.75rem;
    margin-bottom: 1rem;
  }
  .home-view :deep(main a),
  .home-view :deep(main button) {
    min-width: 44px;
    min-height: 44px;
  }
  .home-view :deep(footer .social-share-icon) {
    min-width: 44px;
    min-height: 44px;
  }
  .home-view :deep(.home-portal-card p.line-clamp-1) {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    white-space: normal;
    overflow-wrap: anywhere;
  }
  .home-view :deep(.home-portal-card h3) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
  .home-view :deep(.home-portal-card .border-t) {
    flex-wrap: wrap;
    gap: 0.5rem;
  }
}
@media (prefers-reduced-motion: reduce) {
  .home-view :deep(*),
  .home-view :deep(*::before),
  .home-view :deep(*::after) {
    transition: none !important;
    animation: none !important;
  }
  .home-view :deep(.home-portal-card:hover),
  .home-view :deep(.home-portal-card:hover *) {
    transform: none !important;
  }
}
</style>
