<template>
  <header class="app-header sticky top-0 z-50 w-full bg-[#0a0d14]/90 backdrop-blur-md border-b border-[#1b2333]">
    <div class="app-header-inner max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 min-h-16 py-2 flex flex-wrap sm:flex-nowrap items-center justify-between gap-3 sm:gap-4">
      <!-- 品牌 LOGO -->
      <router-link to="/" class="app-header-brand flex items-center gap-3 text-decoration-none group min-w-0 sm:shrink-0" :aria-current="route.path === '/' ? 'page' : undefined">
        <div class="app-header-logo w-9 h-9 shrink-0 rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shadow-md shadow-blue-500/20 group-hover:scale-105 transition-transform" aria-hidden="true">
          <span class="text-white font-black text-xl tracking-tighter">FF</span>
        </div>
        <div class="flex flex-col min-w-0">
          <span class="app-header-title text-white font-bold text-base sm:text-lg leading-tight tracking-wide break-words">
            罪终幻想之太阳的毁灭
          </span>
          <span lang="en" class="app-header-subtitle text-[10px] text-cyan-400 tracking-wider mt-0.5 leading-tight break-words">ECLIPSE OF THE SUN</span>
        </div>
      </router-link>

      <!-- 搜索框 -->
      <div class="flex-1 min-w-0 max-w-md hidden sm:block" role="search" aria-label="搜索游戏或文档">
        <n-input
          :value="modelValue"
          size="small"
          placeholder="搜索游戏或文档..."
          :input-props="searchInputProps"
          clearable
          class="bg-[#121824] rounded-full text-xs"
          @update:value="emit('update:modelValue', $event)"
          @keydown="handleSearchKeydown"
        >
          <template #prefix>
            <span class="text-gray-400 text-xs" aria-hidden="true">🔍</span>
          </template>
        </n-input>
      </div>

      <!-- 右侧统计 -->
      <div class="flex items-center gap-2 shrink-0">
        <span class="app-header-stats text-xs text-gray-400 bg-[#121824] border border-[#1e273a] px-3 py-1 rounded-full whitespace-nowrap">
          <span class="stats-games text-blue-400 font-bold font-mono">{{ totalGames }}</span> 款游戏 ·
          <span class="stats-docs text-emerald-400 font-bold font-mono">{{ totalDocs }}</span> 篇文档
        </span>
      </div>
    </div>

    <!-- 移动端搜索框 -->
    <div class="app-header-mobile-search sm:hidden px-4 pb-3" role="search" aria-label="搜索游戏或文档">
      <n-input
        :value="modelValue"
        size="small"
        placeholder="搜索游戏或文档..."
        :input-props="searchInputProps"
        clearable
        class="bg-[#121824] rounded-lg text-xs"
        @update:value="emit('update:modelValue', $event)"
        @keydown="handleSearchKeydown"
      >
        <template #prefix>
          <span class="text-gray-400 text-xs" aria-hidden="true">🔍</span>
        </template>
      </n-input>
    </div>
  </header>
</template>

<script setup lang="ts">
import { useRoute } from 'vue-router'

const props = defineProps<{
  modelValue?: string
  totalGames: number
  totalDocs: number
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()

const route = useRoute()
const searchInputProps = {
  'aria-label': '搜索游戏或文档',
  enterkeyhint: 'search' as const
}

const handleSearchKeydown = (e: KeyboardEvent) => {
  if (e.key === 'Escape' && !e.isComposing && props.modelValue) {
    e.preventDefault()
    emit('update:modelValue', '')
  }
}
</script>

<style scoped>
.app-header {
  --chrome-focus: #67e8f9;
  --chrome-border: #8291a8;
  box-sizing: border-box;
}
.app-header-brand {
  border-radius: 8px;
}
.app-header :deep(a:focus-visible),
.app-header :deep(.n-input:focus-within) {
  outline: 2px solid var(--chrome-focus);
  outline-offset: 2px;
}
.app-header :deep(.n-input .n-input__border) {
  border-color: var(--chrome-border) !important;
}
.app-header :deep(.n-input .n-input__state-border) {
  border-color: transparent;
}
.app-header :deep(.n-input.n-input--focus .n-input__state-border) {
  border-color: var(--chrome-focus) !important;
}
.app-header :deep(.n-base-clear__clear) {
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 28px;
  min-height: 28px;
}
@media (prefers-color-scheme: dark) {
  .app-header :deep(.n-input .n-input__placeholder) {
    color: #b6c2d2 !important;
  }
  .app-header .app-header-stats {
    border-color: #64748b !important;
  }
}
@media (prefers-color-scheme: light) {
  .app-header {
    --chrome-focus: #0369a1;
    --chrome-border: #64748b;
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
  }
  .app-header .app-header-title {
    color: #0f172a !important;
  }
  .app-header .app-header-subtitle {
    color: #155e75 !important;
  }
  .app-header .app-header-stats {
    color: #334155 !important;
    background-color: #ffffff !important;
    border-color: #64748b !important;
  }
  .app-header .stats-games {
    color: #1d4ed8 !important;
  }
  .app-header .stats-docs {
    color: #065f46 !important;
  }
  .app-header :deep(.n-input .n-input__placeholder) {
    color: #475569 !important;
  }
}
@media (max-width: 1023px) {
  .app-header .app-header-brand {
    min-width: 44px;
    min-height: 44px;
    box-sizing: border-box;
  }
  .app-header :deep(.n-input) {
    --n-height: 44px !important;
    min-height: 44px;
  }
  .app-header :deep(.n-input .n-input-el) {
    height: 44px;
    min-height: 44px;
  }
  .app-header :deep(.n-input__suffix .n-base-clear) {
    width: 44px;
    height: 44px;
    margin-right: -8px;
  }
  .app-header :deep(.n-base-clear__clear) {
    width: 44px;
    min-width: 44px;
    height: 44px;
    min-height: 44px;
  }
}
@media (max-width: 639px) {
  .app-header :deep(.n-input),
  .app-header :deep(.n-input .n-input-el) {
    font-size: 16px;
  }
  .app-header :deep(.n-input .n-input__placeholder) {
    font-size: 14px;
  }
}
@media (max-width: 389px) {
  .app-header-inner,
  .app-header-mobile-search {
    padding-left: 12px;
    padding-right: 12px;
  }
  .app-header-inner {
    gap: 8px;
  }
  .app-header-brand {
    gap: 6px;
  }
  .app-header-logo {
    width: 32px;
    height: 32px;
  }
  .app-header-logo > span {
    font-size: 17px;
  }
  .app-header-title {
    font-size: 14px;
    letter-spacing: 0;
  }
  .app-header-stats {
    padding-left: 7px;
    padding-right: 7px;
    font-size: 11px;
    letter-spacing: -0.01em;
  }
}
@media (prefers-reduced-motion: reduce) {
  .app-header :deep(*) {
    transition: none !important;
  }
}
</style>
