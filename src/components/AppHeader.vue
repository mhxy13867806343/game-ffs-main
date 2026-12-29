<template>
  <header class="sticky top-0 z-50 w-full bg-[#0a0d14]/90 backdrop-blur-md border-b border-[#1b2333]">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 min-h-16 py-2 flex flex-wrap sm:flex-nowrap items-center justify-between gap-3 sm:gap-4">
      <!-- 品牌 LOGO -->
      <router-link to="/" class="flex items-center gap-3 text-decoration-none group min-w-0 sm:shrink-0">
        <div class="w-9 h-9 rounded-lg bg-gradient-to-br from-blue-500 to-indigo-600 flex items-center justify-center shadow-md shadow-blue-500/20 group-hover:scale-105 transition-transform">
          <span class="text-white font-black text-xl tracking-tighter">FF</span>
        </div>
        <div class="flex flex-col min-w-0">
          <span class="text-white font-bold text-base sm:text-lg leading-tight tracking-wide break-words">
            罪终幻想之太阳的毁灭
          </span>
          <span lang="en" class="text-[10px] text-cyan-400 tracking-wider mt-0.5 leading-tight break-words">ECLIPSE OF THE SUN</span>
        </div>
      </router-link>

      <!-- 搜索框 -->
      <div class="flex-1 min-w-0 max-w-md hidden sm:block">
        <n-input
          :value="modelValue"
          size="small"
          placeholder="搜索游戏或文档..."
          clearable
          class="bg-[#121824] rounded-full text-xs"
          @update:value="$emit('update:modelValue', $event)"
        >
          <template #prefix>
            <span class="text-gray-400 text-xs">🔍</span>
          </template>
        </n-input>
      </div>

      <!-- 右侧统计 -->
      <div class="flex items-center gap-2 shrink-0">
        <span class="text-xs text-gray-400 bg-[#121824] border border-[#1e273a] px-3 py-1 rounded-full whitespace-nowrap">
          <span class="text-blue-400 font-bold font-mono">{{ totalGames }}</span> 款游戏 ·
          <span class="text-emerald-400 font-bold font-mono">{{ totalDocs }}</span> 篇文档
        </span>
      </div>
    </div>

    <!-- 移动端搜索框 -->
    <div class="sm:hidden px-4 pb-3">
      <n-input
        :value="modelValue"
        size="small"
        placeholder="搜索游戏或文档..."
        clearable
        class="bg-[#121824] rounded-lg text-xs"
        @update:value="$emit('update:modelValue', $event)"
      >
        <template #prefix>
          <span class="text-gray-400 text-xs">🔍</span>
        </template>
      </n-input>
    </div>
  </header>
</template>

<script setup lang="ts">
defineProps<{
  modelValue?: string
  totalGames: number
  totalDocs: number
}>()

defineEmits<{
  (e: 'update:modelValue', value: string): void
}>()
</script>
