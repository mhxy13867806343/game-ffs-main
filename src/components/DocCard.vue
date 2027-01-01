<template>
  <div
    class="group relative bg-[#121824] rounded-xl overflow-hidden border border-[#1f283c] hover:border-emerald-500/70 transition-all duration-300 hover:-translate-y-1.5 hover:shadow-2xl hover:shadow-emerald-500/10 flex flex-col cursor-pointer home-portal-card"
    :role="doc.path ? 'link' : undefined"
    :tabindex="doc.path ? 0 : undefined"
    :aria-label="doc.title"
    @click="goToDoc"
    @keydown.enter.self.prevent="goToDoc"
  >
    <!-- 卡片封面图 -->
    <div class="relative w-full aspect-[16/10] overflow-hidden bg-[#0c1017]">
      <img
        :src="doc.coverUrl"
        :alt="doc.title"
        class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-106"
        loading="lazy"
      />
      <div class="absolute inset-0 bg-gradient-to-t from-[#121824] via-transparent to-transparent opacity-80"></div>

      <!-- 分类标签 -->
      <div class="home-portal-card-badge absolute top-2.5 right-2.5 bg-black/60 backdrop-blur-md px-2.5 py-0.5 rounded text-xs font-medium text-emerald-300 border border-emerald-500/20">
        {{ doc.category }}
      </div>
    </div>

    <!-- 卡片文字信息 -->
    <div class="p-4 flex-1 flex flex-col justify-between">
      <div>
        <h3 class="text-base font-bold text-white group-hover:text-emerald-400 transition-colors" :class="doc.path.startsWith('/vble') ? 'break-words leading-snug' : 'truncate'">
          {{ doc.title }}
        </h3>
        <p v-if="doc.path.startsWith('/vble')" lang="en" class="text-[10px] text-cyan-400 tracking-wider mt-1 leading-snug break-words">ECLIPSE OF THE SUN</p>
        <p class="home-portal-card-subtitle text-xs text-slate-300 mt-1 line-clamp-1">
          {{ doc.subtitle }}
        </p>
      </div>

      <!-- 底部进入提示 -->
      <div class="home-portal-card-footer mt-4 pt-3 border-t border-[#1a2334] flex items-center justify-between gap-2">
        <span class="home-portal-card-cta text-xs text-emerald-300 font-medium group-hover:translate-x-1 transition-transform flex items-center gap-1">
          阅读文档 <span aria-hidden="true">→</span>
        </span>
        <span class="home-portal-card-meta text-[11px] text-slate-300">
          {{ doc.updateTime }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import type { DocItem } from '@/types/game'

const props = defineProps<{
  doc: DocItem
}>()

const router = useRouter()

function goToDoc() {
  if (props.doc.path) {
    if (props.doc.path.startsWith('http')) {
      window.open(props.doc.path, '_blank', 'noopener,noreferrer')
    } else {
      router.push(props.doc.path)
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
    color: #047857 !important;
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
