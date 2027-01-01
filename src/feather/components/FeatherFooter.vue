<template>
  <footer class="feather-footer w-full bg-[#070a10] border-t border-[#182335] mt-16 py-10 text-xs text-gray-500">
    <div class="content-container flex flex-col md:flex-row items-center justify-between gap-6">
      <div class="feather-footer-brand flex items-center gap-3">
        <div class="w-8 h-8 shrink-0 rounded-lg bg-amber-500/20 border border-amber-500/40 flex items-center justify-center text-amber-400 font-bold" aria-hidden="true">
          🪶
        </div>
        <div class="min-w-0">
          <div class="feather-footer-title text-gray-300 font-bold text-sm">《裂空之羽》Feather of the Sky-Splitter</div>
          <div class="footer-muted text-[11px] text-gray-500">单机 2D 横版卷轴飞行射击 + 角色养成 · 全 8 章 48 关 · 七色彩虹主线</div>
        </div>
      </div>

      <nav class="feather-footer-nav flex flex-wrap items-center justify-center gap-x-6 gap-y-2 text-gray-400" aria-label="裂空之羽页脚导航">
        <router-link to="/feather/play" class="hover:text-amber-400 transition-colors" :aria-current="current('/feather/play')">试玩作战</router-link>
        <router-link to="/feather/stages" class="hover:text-amber-400 transition-colors" :aria-current="current('/feather/stages')">关卡档案</router-link>
        <router-link to="/feather/characters" class="hover:text-amber-400 transition-colors" :aria-current="current('/feather/characters')">职业与工坊</router-link>
        <router-link to="/feather/doc" class="hover:text-amber-400 transition-colors" :aria-current="current('/feather/doc')">策划文档 v1.3</router-link>
        <router-link to="/" class="footer-portal hover:text-cyan-400 transition-colors" :aria-current="current('/')">游戏中心 Portal</router-link>
        <router-link to="/vble" class="footer-portal hover:text-cyan-400 transition-colors" :aria-current="current('/vble')">
          <span class="block">罪终幻想之太阳的毁灭</span>
          <span lang="en" class="block text-[10px] tracking-wider">ECLIPSE OF THE SUN</span>
        </router-link>
      </nav>
    </div>
    <div class="footer-muted content-container mt-6 pt-6 border-t border-[#111827] flex flex-col sm:flex-row items-center justify-between text-[11px] text-gray-600 gap-3">
      <div>原创单机游戏企划 · 纯单机离线游玩 · 无需联网 · 无课金抽卡</div>
      <!-- 社交一键分享组件 -->
      <SocialShareBar mode="inline" :show-label="false" />
      <div>集成于 罪终幻想之太阳的毁灭 统一游戏中心 (Hash 路由)</div>
    </div>
  </footer>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'
import SocialShareBar from '@/components/SocialShareBar.vue'

const route = useRoute()
const current = (path: string) => {
  let actual = route.path
  while (actual.length > 1 && actual.endsWith('/')) actual = actual.slice(0, -1)
  return actual === path ? 'page' : undefined
}
</script>

<style scoped>
.feather-footer {
  --chrome-focus: #67e8f9;
  box-sizing: border-box;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.feather-footer :deep(.social-share-inline),
.feather-footer :deep(.social-share) {
  max-width: 100%;
  min-width: 0;
  justify-content: center;
}
.feather-footer :deep(a:focus-visible),
.feather-footer :deep(button:focus-visible) {
  outline: 2px solid var(--chrome-focus);
  outline-offset: 2px;
}
.feather-footer :deep(.social-share-icon:focus-visible) {
  outline-color: var(--chrome-focus);
}
.feather-footer :deep(a[aria-current="page"]:not(.social-share-icon)) {
  color: #fcd34d !important;
  font-weight: 700;
  text-decoration: underline;
  text-underline-offset: 4px;
}
@media (prefers-color-scheme: dark) {
  .feather-footer .footer-muted,
  .feather-footer .footer-muted > div:last-child {
    color: #b6c2d2 !important;
  }
  .feather-footer :deep(.social-share-inline > button) {
    border-color: #8291a8 !important;
  }
}
@media (prefers-color-scheme: light) {
  .feather-footer {
    --chrome-focus: #0369a1;
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #334155 !important;
  }
  .feather-footer > div {
    border-color: #cbd5e1 !important;
  }
  .feather-footer .footer-muted,
  .feather-footer .footer-muted > div:last-child,
  .feather-footer :deep(.social-share-inline > span) {
    color: #475569 !important;
  }
  .feather-footer :deep(.social-share-inline > button) {
    border-color: #64748b !important;
    color: #334155 !important;
  }
  .feather-footer :deep(.social-share-inline > button:hover) {
    color: #0f172a !important;
    background-color: #f1f5f9 !important;
  }
}
@media (max-width: 1023px) {
  .feather-footer :deep(.social-share-inline .social-share-icon) {
    width: 44px !important;
    height: 44px !important;
    min-width: 44px;
    min-height: 44px;
    line-height: 42px !important;
    margin: 1px !important;
    box-sizing: border-box;
  }
  .feather-footer :deep(.social-share-inline > button) {
    min-width: 44px;
    min-height: 44px;
    justify-content: center;
    box-sizing: border-box;
  }
  .feather-footer :deep(.wechat-popover button) {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 44px;
    min-height: 44px;
    flex-shrink: 0;
  }
}
@media (prefers-reduced-motion: reduce) {
  .feather-footer :deep(*) {
    transition: none !important;
  }
}
</style>

<style>
/* 仅在音乐播放器显示时为页脚预留空间，保持其他情况下的原有间距 */
body:has([data-global-music-player]) footer.feather-footer {
  padding-bottom: calc(2.5rem + 56px + env(safe-area-inset-bottom, 0px));
}
</style>

<style scoped>
.feather-footer-brand {
  min-width: 0;
  max-width: 100%;
}
.feather-footer-nav {
  min-width: 0;
  max-width: 100%;
}
.feather-footer-nav > a {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  max-width: 100%;
  text-align: center;
  border-radius: 4px;
}
@media (prefers-color-scheme: light) {
  .feather-footer .feather-footer-title {
    color: #0f172a !important;
  }
  .feather-footer .feather-footer-nav {
    color: #334155 !important;
  }
  .feather-footer .feather-footer-nav > a {
    color: #334155 !important;
  }
  .feather-footer .feather-footer-nav > a:hover {
    color: #92400e !important;
  }
  .feather-footer .feather-footer-nav > a.footer-portal:hover {
    color: #155e75 !important;
  }
  .feather-footer :deep(a[aria-current="page"]:not(.social-share-icon)) {
    color: #92400e !important;
  }
}
@media (max-width: 767px) {
  .feather-footer-brand {
    text-align: left;
  }
  .feather-footer-nav {
    width: 100%;
    gap: 4px 16px;
  }
}
@media (max-width: 1023px) {
  .feather-footer .feather-footer-nav > a {
    min-width: 44px;
    min-height: 44px;
    padding: 4px;
    box-sizing: border-box;
  }
}
@media (max-width: 639px) {
  .feather-footer > .footer-muted {
    text-align: center;
  }
}
</style>
