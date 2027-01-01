<template>
  <div
    class="group relative bg-[#121824] rounded-xl overflow-hidden border border-[#1f283c] hover:border-blue-500/70 transition-all duration-300 hover:-translate-y-1.5 hover:shadow-2xl hover:shadow-blue-500/10 flex flex-col cursor-pointer home-portal-card"
    :role="game.path ? 'link' : undefined"
    :tabindex="game.path ? 0 : undefined"
    :aria-label="game.title"
    @click="goToGame"
    @keydown.enter.self.prevent="goToGame"
  >
    <!-- 卡片封面图 -->
    <div class="relative w-full aspect-[16/10] overflow-hidden bg-[#0c1017]">
      <img
        :src="game.coverUrl"
        :alt="game.title"
        class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-106"
        loading="lazy"
      />
      <!-- 渐变阴影 -->
      <div class="absolute inset-0 bg-gradient-to-t from-[#121824] via-transparent to-transparent opacity-80"></div>

      <!-- 分类标签 -->
      <div class="home-portal-card-badge absolute top-2.5 right-2.5 bg-black/60 backdrop-blur-md px-2.5 py-0.5 rounded text-xs font-medium text-blue-300 border border-blue-500/20">
        {{ game.category }}
      </div>
    </div>

    <!-- 卡片文字信息 -->
    <div class="p-4 flex-1 flex flex-col justify-between">
      <div>
        <h3 class="text-base font-bold text-white group-hover:text-blue-400 transition-colors truncate">
          {{ game.title }}
        </h3>
        <p class="home-portal-card-subtitle text-xs text-slate-300 mt-1 line-clamp-1">
          {{ game.subtitle }}
        </p>
      </div>

      <!-- 底部简洁进入提示 -->
      <div class="home-portal-card-footer mt-4 pt-3 border-t border-[#1a2334] flex items-center justify-between gap-2">
        <span class="home-portal-card-cta text-xs text-sky-300 font-medium group-hover:translate-x-1 transition-transform flex items-center gap-1">
          进入游戏 <span aria-hidden="true">→</span>
        </span>
        <span class="home-portal-card-meta text-[11px] text-slate-300 group-hover:text-white transition-colors">
          点击进入
        </span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import type { GameItem } from '@/types/game'

const props = defineProps<{
  game: GameItem
}>()

const router = useRouter()

function goToGame() {
  if (props.game.path) {
    if (props.game.path.startsWith('http')) {
      window.open(props.game.path, '_blank', 'noopener,noreferrer')
    } else {
      router.push(props.game.path)
    }
  }
}
</script>

<style scoped>
.home-portal-card:focus-visible {
  outline: 3px solid #38bdf8;
  outline-offset: 3px;
}
@media (prefers-color-scheme: light) {
  .home-portal-card:focus-visible {
    outline-color: #0369a1;
  }
  .home-portal-card-badge {
    background-color: rgba(15, 23, 42, 0.88) !important;
    color: #f8fafc !important;
    border-color: rgba(255, 255, 255, 0.24) !important;
  }
  .home-portal-card-subtitle,
  .home-portal-card-meta {
    color: #334155 !important;
  }
  .home-portal-card-cta {
    color: #1d4ed8 !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .home-portal-card,
  .home-portal-card img,
  .home-portal-card-cta {
    transition: none !important;
    transform: none !important;
  }
}
</style>
