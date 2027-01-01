<template>
  <div class="feather-gameplay content-container py-8 flex flex-col items-center">
    <!-- Header info -->
    <div class="w-full flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
      <div class="min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1">
          <span class="feather-stage-badge px-2 py-0.5 rounded bg-red-500/20 text-red-300 border border-red-500/30 text-xs font-bold">
            STAGE 1-6 · 赤鳍巨鲸
          </span>
          <span class="text-xs text-gray-400">单机 STG 战役实装版</span>
        </div>
        <h1 class="text-2xl sm:text-3xl font-black text-white">
          《裂空之羽》赤霞港空域作战
        </h1>
      </div>

      <nav aria-label="作战页面快捷导航" class="flex flex-wrap items-center gap-3">
        <router-link
          to="/feather/stages"
          class="feather-nav-btn min-h-[44px] px-4 py-2 rounded-lg bg-[#141d2f] hover:bg-[#1b273e] border border-[#24334f] text-gray-300 text-xs font-semibold transition-colors inline-flex items-center gap-1.5"
        >
          <span aria-hidden="true">🗺️</span>
          <span>全 8 章 48 关一览</span>
        </router-link>
        <router-link
          to="/feather/doc"
          class="feather-nav-btn feather-nav-doc min-h-[44px] px-4 py-2 rounded-lg bg-[#141d2f] hover:bg-[#1b273e] border border-[#24334f] text-amber-300 text-xs font-semibold transition-colors inline-flex items-center gap-1.5"
        >
          <span aria-hidden="true">📜</span>
          <span>设计文档</span>
        </router-link>
      </nav>
    </div>

    <!-- The Playable Canvas -->
    <div class="w-full mb-8">
      <GameCanvas />
    </div>

    <!-- Combat Guide & Instructions -->
    <section aria-label="作战操作与核心机制说明" class="w-full grid grid-cols-1 md:grid-cols-3 gap-6">
      <!-- Panel 1: Flight Controls -->
      <div class="p-5 rounded-2xl bg-[#0e1625] border border-[#1e2a42]">
        <h2 class="feather-accent-amber flex items-center gap-2 text-amber-400 font-bold text-sm mb-3">
          <span aria-hidden="true">🕹️</span>
          <span>操作手感与核心指令</span>
        </h2>
        <ul class="text-xs text-gray-300 space-y-2.5">
          <li class="flex flex-wrap items-center justify-between gap-2">
            <span class="text-gray-400">8 方向自由机动:</span>
            <kbd class="feather-kbd font-mono bg-black/40 px-2 py-0.5 rounded border border-gray-700 text-gray-200">W/A/S/D 或 方向键</kbd>
          </li>
          <li class="flex flex-wrap items-center justify-between gap-2">
            <span class="text-gray-400">常规弹幕开火:</span>
            <kbd class="feather-kbd font-mono bg-black/40 px-2 py-0.5 rounded border border-gray-700 text-gray-200">J / Z / 空格键</kbd>
          </li>
          <li class="flex flex-wrap items-center justify-between gap-2">
            <span class="text-gray-400">超载终结大招 (100%):</span>
            <kbd class="feather-kbd font-mono bg-black/40 px-2 py-0.5 rounded border border-gray-700 text-gray-200">K 键 或 屏幕按钮</kbd>
          </li>
          <li class="flex flex-wrap items-center justify-between gap-2">
            <span class="text-gray-400">微核心精准模式:</span>
            <kbd class="feather-kbd font-mono bg-black/40 px-2 py-0.5 rounded border border-gray-700 text-gray-200">按住 Shift / 切换开关</kbd>
          </li>
        </ul>
      </div>

      <!-- Panel 2: Graze & Overload -->
      <div class="p-5 rounded-2xl bg-[#0e1625] border border-[#1e2a42]">
        <h2 class="feather-accent-pink flex items-center gap-2 text-pink-400 font-bold text-sm mb-3">
          <span aria-hidden="true">✨</span>
          <span>擦弹 (Graze) 与超载爆发</span>
        </h2>
        <p class="text-xs text-gray-300 leading-relaxed mb-3">
          战机正中央拥有一个发光的 6×6 像素判定红心。只要敌方弹幕掠过机身外侧（28 像素内）而未命中红心，即可触发「擦弹」。
        </p>
        <div class="feather-callout-pink bg-pink-500/10 border border-pink-500/20 p-2.5 rounded-lg text-[11px] text-pink-300 leading-relaxed">
          <span aria-hidden="true">🔥</span> 每次擦弹可立刻增加得分并为超载爆发充能 4%！超载发动期间完全无敌并消灭常规弹幕。
        </div>
      </div>

      <!-- Panel 3: Shield & Recovery -->
      <div class="p-5 rounded-2xl bg-[#0e1625] border border-[#1e2a42]">
        <h2 class="feather-accent-cyan flex items-center gap-2 text-cyan-400 font-bold text-sm mb-3">
          <span aria-hidden="true">🛡️</span>
          <span>护盾与生命判定</span>
        </h2>
        <p class="text-xs text-gray-300 leading-relaxed mb-3">
          战机默认配备 3 格高能能量护盾。受弹时优先由护盾完全抵消，并赋予短暂的受创无敌时间。
        </p>
        <div class="feather-callout-cyan bg-cyan-500/10 border border-cyan-500/20 p-2.5 rounded-lg text-[11px] text-cyan-300 leading-relaxed">
          <span aria-hidden="true">⚡</span> 护盾耗尽后将直接扣除机体护甲 HP。若 HP 降至 0 则机体坠毁，注意随时避让高危弹幕！
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import GameCanvas from '../components/GameCanvas.vue'
</script>

<style scoped>
.feather-gameplay :is(a, button):focus-visible {
  outline: 2px solid #fbbf24;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .feather-gameplay :is(a, button):focus-visible {
    outline-color: #b45309;
  }

  .feather-stage-badge {
    background-color: #fee2e2 !important;
    border-color: #fca5a5 !important;
    color: #991b1b !important;
  }

  .feather-nav-btn {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }

  .feather-nav-btn:hover {
    background-color: #f8fafc !important;
    border-color: #d97706 !important;
  }

  .feather-nav-doc {
    color: #b45309 !important;
  }

  .feather-kbd {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }

  .feather-accent-amber {
    color: #b45309 !important;
  }

  .feather-accent-pink {
    color: #be185d !important;
  }

  .feather-accent-cyan {
    color: #0e7490 !important;
  }

  .feather-callout-pink {
    background-color: #fdf2f8 !important;
    border-color: #f9a8d4 !important;
    color: #9d174d !important;
  }

  .feather-callout-cyan {
    background-color: #ecfeff !important;
    border-color: #a5f3fc !important;
    color: #155e75 !important;
  }
}
</style>
