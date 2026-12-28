<template>
  <footer class="w-full bg-[#080b10] border-t border-[#171f2e] text-gray-400 text-xs py-8 mt-12">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 flex flex-col items-center justify-center gap-3 text-center">
      <!-- 社交一键分享组件 -->
      <SocialShareBar mode="inline" />

      <div class="text-[11px] text-gray-500 leading-relaxed">
        <div class="text-sm text-amber-400 font-medium">罪终幻想之太阳的毁灭</div>
        <div lang="en" class="text-[10px] text-cyan-400 tracking-wider">ECLIPSE OF THE SUN</div>
        <div class="mt-1">© 2026 单机游戏列表首页 · 基于 Vue3 + Naive UI + UnoCSS + Dayjs + Vite 构建</div>
      </div>
    </div>
  </footer>
</template>

<script setup lang="ts">
import SocialShareBar from './SocialShareBar.vue'
</script>
