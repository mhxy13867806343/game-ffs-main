<template>
  <div class="feather-layout min-h-screen bg-[#070b12] text-[#f3f4f6] font-sans antialiased flex flex-col selection:bg-amber-500 selection:text-gray-950">
    <button type="button" class="feather-skip-link" @click="skipToMain">跳到主要内容</button>
    <FeatherHeader />

    <main id="feather-main-content" ref="mainRef" tabindex="-1" class="feather-main-content flex-1 w-full flex flex-col">
      <router-view />
    </main>

    <FeatherFooter />
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import FeatherHeader from './components/FeatherHeader.vue'
import FeatherFooter from './components/FeatherFooter.vue'

const mainRef = ref<HTMLElement | null>(null)
const skipToMain = () => {
  mainRef.value?.focus()
  mainRef.value?.scrollIntoView({ block: 'start', behavior: 'auto' })
}
</script>

<style scoped>
.feather-layout {
  min-height: 100vh;
  min-height: 100dvh;
  max-width: 100%;
  display: flex;
  flex-direction: column;
}
.feather-main-content {
  flex: 1;
  min-width: 0;
  scroll-margin-top: 72px;
}
.feather-main-content:focus {
  outline: none;
}
.feather-skip-link {
  position: fixed;
  top: 8px;
  left: 8px;
  z-index: 10000;
  padding: 10px 16px;
  min-height: 44px;
  border: 2px solid #fcd34d;
  border-radius: 8px;
  background: #0a0e17;
  color: #ffffff;
  cursor: pointer;
  transform: translateY(-200%);
}
.feather-skip-link:focus-visible {
  transform: none;
  outline: 3px solid #fcd34d;
  outline-offset: 2px;
}
@media (max-width: 1023px) {
  .feather-main-content {
    scroll-margin-top: 144px;
  }
}
</style>
