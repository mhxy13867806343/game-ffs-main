<template>
  <footer class="app-footer w-full bg-[#080b10] border-t border-[#171f2e] text-gray-400 text-xs py-8 mt-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col items-center justify-center gap-3 text-center">
      <!-- 社交一键分享组件 -->
      <SocialShareBar mode="inline" />

      <div class="footer-muted text-[11px] text-gray-500 leading-relaxed">
        <div class="app-footer-title text-sm text-amber-400 font-medium">罪终幻想之太阳的毁灭</div>
        <div lang="en" class="app-footer-subtitle text-[10px] text-cyan-400 tracking-wider">ECLIPSE OF THE SUN</div>
        <div class="app-footer-copy mt-1">© 2026 单机游戏列表首页 · 基于 Vue3 + Naive UI + UnoCSS + Dayjs + Vite 构建</div>
      </div>
    </div>
  </footer>
</template>

<script setup lang="ts">
import SocialShareBar from './SocialShareBar.vue'
</script>

<style scoped>
.app-footer {
  --chrome-focus: #67e8f9;
  box-sizing: border-box;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.app-footer :deep(.social-share-inline),
.app-footer :deep(.social-share) {
  max-width: 100%;
  min-width: 0;
  justify-content: center;
}
.app-footer :deep(a:focus-visible),
.app-footer :deep(button:focus-visible) {
  outline: 2px solid var(--chrome-focus);
  outline-offset: 2px;
}
.app-footer :deep(.social-share-icon:focus-visible) {
  outline-color: var(--chrome-focus);
}
.app-footer :deep(a[aria-current="page"]:not(.social-share-icon)) {
  color: #fcd34d !important;
  font-weight: 700;
  text-decoration: underline;
  text-underline-offset: 4px;
}
@media (prefers-color-scheme: dark) {
  .app-footer .footer-muted,
  .app-footer .footer-muted > div:last-child {
    color: #b6c2d2 !important;
  }
  .app-footer :deep(.social-share-inline > button) {
    border-color: #8291a8 !important;
  }
}
@media (prefers-color-scheme: light) {
  .app-footer {
    --chrome-focus: #0369a1;
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #334155 !important;
  }
  .app-footer > div {
    border-color: #cbd5e1 !important;
  }
  .app-footer .footer-muted,
  .app-footer .footer-muted > div:last-child,
  .app-footer :deep(.social-share-inline > span) {
    color: #475569 !important;
  }
  .app-footer :deep(.social-share-inline > button) {
    border-color: #64748b !important;
    color: #334155 !important;
  }
  .app-footer :deep(.social-share-inline > button:hover) {
    color: #0f172a !important;
    background-color: #f1f5f9 !important;
  }
}
@media (max-width: 1023px) {
  .app-footer :deep(.social-share-inline .social-share-icon) {
    width: 44px !important;
    height: 44px !important;
    min-width: 44px;
    min-height: 44px;
    line-height: 42px !important;
    margin: 1px !important;
    box-sizing: border-box;
  }
  .app-footer :deep(.social-share-inline > button) {
    min-width: 44px;
    min-height: 44px;
    justify-content: center;
    box-sizing: border-box;
  }
  .app-footer :deep(.wechat-popover button) {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-width: 44px;
    min-height: 44px;
    flex-shrink: 0;
  }
}
@media (prefers-reduced-motion: reduce) {
  .app-footer :deep(*) {
    transition: none !important;
  }
}
</style>

<style>
/* 仅在音乐播放器显示时为页脚预留空间，保持其他情况下的原有间距 */
body:has([data-global-music-player]) footer.app-footer {
  padding-bottom: calc(2rem + 56px + env(safe-area-inset-bottom, 0px));
}
</style>

<style scoped>
.app-footer .footer-muted {
  min-width: 0;
  max-width: 100%;
}
@media (prefers-color-scheme: light) {
  .app-footer .app-footer-title {
    color: #92400e !important;
  }
  .app-footer .app-footer-subtitle {
    color: #155e75 !important;
  }
}
</style>
