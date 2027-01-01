<template>
  <header class="feather-header sticky top-0 z-50 w-full bg-[#0a0e17]/90 backdrop-blur-md border-b border-[#1e293b] select-none">
    <div class="feather-header-top content-container h-16 flex items-center justify-between">
      <!-- Brand Logo -->
      <router-link to="/feather" class="feather-brand flex items-center gap-3 group min-w-0 lg:shrink-0" :aria-current="isCurrent('/feather') ? 'page' : undefined">
        <div class="w-10 h-10 shrink-0 rounded-xl bg-gradient-to-br from-amber-500 via-orange-500 to-red-600 flex items-center justify-center shadow-[0_0_15px_rgba(245,158,11,0.4)] group-hover:scale-105 transition-transform">
          <span class="text-xl" aria-hidden="true">🪶</span>
        </div>
        <div class="feather-brand-text flex flex-col">
          <div class="flex items-center gap-2">
            <span class="feather-brand-title text-lg font-black tracking-wider text-white group-hover:text-amber-400 transition-colors whitespace-nowrap">
              裂空之羽
            </span>
            <span class="feather-version text-[10px] font-mono px-1.5 py-0.2 rounded bg-amber-500/15 border border-amber-500/30 text-amber-300">
              v1.3
            </span>
          </div>
          <span class="feather-brand-subtitle text-[11px] text-gray-400 font-sans tracking-wide lg:hidden xl:block">
            Feather of the Sky-Splitter · 2D 横版飞行射击
          </span>
        </div>
      </router-link>

      <!-- Navigation Links -->
      <nav class="feather-desktop-nav hidden lg:flex items-center gap-1" aria-label="裂空之羽主导航">
        <router-link
          v-for="item in navItems"
          :key="item.path"
          :to="item.path"
          :aria-current="isCurrent(item.path) ? 'page' : undefined"
          class="px-3.5 py-1.5 rounded-lg text-sm font-medium transition-all whitespace-nowrap"
          :class="isCurrent(item.path)
            ? 'bg-amber-500/15 text-amber-300 border border-amber-500/30 shadow-[0_0_12px_rgba(245,158,11,0.2)]'
            : 'text-gray-300 hover:text-white hover:bg-white/5'"
        >
          <span class="mr-1.5" aria-hidden="true">{{ item.icon }}</span>
          {{ item.name }}
        </router-link>
      </nav>

      <!-- Action Buttons -->
      <div class="feather-header-actions flex items-center gap-2.5 shrink-0 ml-2">
        <router-link
          to="/feather/play"
          :aria-current="isCurrent('/feather/play') ? 'page' : undefined"
          class="hidden sm:inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-lg bg-gradient-to-r from-amber-500 to-orange-500 hover:from-amber-400 hover:to-orange-400 text-gray-950 font-bold text-xs shadow-[0_0_12px_rgba(245,158,11,0.3)] transition-all hover:scale-105"
        >
          <span aria-hidden="true">🚀</span>
          <span>立即试玩</span>
        </router-link>

        <router-link
          to="/"
          class="feather-back px-3 py-1.5 rounded-lg bg-[#182234] hover:bg-[#233148] border border-[#2b3a55] text-cyan-400 hover:text-cyan-300 text-xs font-semibold flex items-center whitespace-nowrap gap-1.5 transition-colors"
        >
          <span class="feather-back-icon" aria-hidden="true">🎮</span>
          <span>返回大厅</span>
        </router-link>
      </div>
    </div>

    <!-- Mobile Navigation Bar -->
    <nav class="feather-mobile-nav lg:hidden flex items-center justify-around px-2 py-2 bg-[#0c121e] border-t border-[#1a2538] text-xs" aria-label="裂空之羽移动端导航">
      <router-link
        v-for="item in navItems"
        :key="item.path"
        :to="item.path"
        :aria-current="isCurrent(item.path) ? 'page' : undefined"
        class="flex flex-col items-center gap-0.5 px-2 py-1 rounded transition-colors"
        :class="isCurrent(item.path) ? 'text-amber-400 font-bold' : 'text-gray-400'"
      >
        <span aria-hidden="true">{{ item.icon }}</span>
        <span>{{ item.name }}</span>
      </router-link>
      <router-link
        to="/"
        class="feather-mobile-home flex flex-col items-center gap-0.5 px-2 py-1 rounded transition-colors text-cyan-400"
      >
        <span aria-hidden="true">🎮</span>
        <span>大厅</span>
      </router-link>
    </nav>
  </header>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'

const route = useRoute()
const isCurrent = (path: string) => {
  let current = route.path
  while (current.length > 1 && current.endsWith('/')) current = current.slice(0, -1)
  return current === path
}

const navItems = [
  { name: '首页概览', path: '/feather', icon: '🏠' },
  { name: '游戏试玩', path: '/feather/play', icon: '🎮' },
  { name: '8章48关', path: '/feather/stages', icon: '🗺️' },
  { name: '战机职业', path: '/feather/characters', icon: '⚔️' },
  { name: '设计文档', path: '/feather/doc', icon: '📜' }
]
</script>

<style scoped>
.feather-header {
  --chrome-focus: #67e8f9;
  box-sizing: border-box;
}
.feather-header-top {
  gap: 12px;
}
.feather-brand,
.feather-brand-text {
  min-width: 0;
}
.feather-brand {
  border-radius: 8px;
}
.feather-brand-subtitle {
  overflow-wrap: anywhere;
  line-height: 1.3;
}
.feather-header :deep(a:focus-visible) {
  outline: 2px solid var(--chrome-focus);
  outline-offset: 2px;
}
.feather-mobile-nav > a[aria-current="page"] > span:last-child {
  text-decoration: underline;
  text-underline-offset: 3px;
}
@media (prefers-color-scheme: dark) {
  .feather-header .feather-back {
    border-color: #8291a8 !important;
  }
  .feather-header .feather-desktop-nav > a[aria-current="page"] {
    border-color: #b98b36 !important;
  }
}
@media (prefers-color-scheme: light) {
  .feather-header {
    --chrome-focus: #0369a1;
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
  }
  .feather-mobile-nav {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
  }
  .feather-header .feather-brand-title {
    color: #0f172a !important;
  }
  .feather-header .feather-brand:hover .feather-brand-title,
  .feather-header .feather-version,
  .feather-header .feather-desktop-nav > a[aria-current="page"],
  .feather-header .feather-mobile-nav > a[aria-current="page"] {
    color: #92400e !important;
  }
  .feather-header .feather-brand-subtitle,
  .feather-header .feather-desktop-nav > a:not([aria-current]),
  .feather-header .feather-mobile-nav > a:not([aria-current]):not(.feather-mobile-home) {
    color: #475569 !important;
  }
  .feather-header .feather-desktop-nav > a:hover,
  .feather-header .feather-mobile-nav > a:hover {
    background-color: #f1f5f9 !important;
    color: #78350f !important;
  }
  .feather-header .feather-desktop-nav > a[aria-current="page"] {
    border-color: #b45309 !important;
  }
  .feather-header .feather-back {
    background-color: #ffffff !important;
    border-color: #64748b !important;
    color: #155e75 !important;
  }
  .feather-header .feather-back:hover {
    background-color: #ecfeff !important;
    color: #164e63 !important;
  }
  .feather-header .feather-mobile-nav > a.feather-mobile-home,
  .feather-header .feather-mobile-nav > a.feather-mobile-home:hover {
    color: #155e75 !important;
  }
}
@media (min-width: 1024px) and (max-width: 1279px) {
  .feather-header-top {
    gap: 8px;
  }
  .feather-desktop-nav > a {
    padding-left: 7px;
    padding-right: 7px;
  }
  .feather-header-actions {
    margin-left: 0;
  }
}
@media (max-width: 1023px) {
  .feather-header-top {
    height: auto;
    min-height: 64px;
    padding-top: 6px;
    padding-bottom: 6px;
    box-sizing: border-box;
  }
  .feather-header :deep(a) {
    box-sizing: border-box;
    min-width: 44px;
    min-height: 44px;
  }
  .feather-header .feather-back {
    justify-content: center;
  }
  .feather-mobile-nav {
    display: grid;
    grid-template-columns: repeat(6, minmax(0, 1fr));
    gap: 2px;
    box-sizing: border-box;
  }
  .feather-mobile-nav > a {
    justify-content: center;
    padding-left: 2px;
    padding-right: 2px;
    text-align: center;
    line-height: 1.2;
  }
}
@media (max-width: 479px) {
  .feather-header-top {
    padding-left: 12px;
    padding-right: 12px;
    gap: 8px;
  }
  .feather-brand {
    gap: 8px;
  }
  .feather-header-actions {
    margin-left: 0;
    gap: 6px;
  }
  .feather-header .feather-back {
    padding-left: 8px;
    padding-right: 8px;
  }
  .feather-back-icon {
    display: none;
  }
  .feather-brand-subtitle {
    font-size: 10px;
    letter-spacing: 0;
  }
}
@media (prefers-reduced-motion: reduce) {
  .feather-header,
  .feather-header :deep(*) {
    transition: none !important;
    transform: none !important;
  }
}
</style>
