<template>
  <div
    v-if="player.floatingVisible && !hiddenOnHub"
    role="region"
    aria-label="悬浮音乐播放器"
    class="global-music-player fixed z-[9998] bottom-4 right-3 sm:right-5 select-none"
    data-global-music-player
  >
    <!-- 收起状态：迷你条 -->
    <div
      v-if="!player.floatingExpanded"
      class="gmp-mini flex items-center gap-1.5 sm:gap-2 pl-1.5 pr-2 py-1.5 rounded-full bg-[#0d1322]/95 border border-cyan-500/35 shadow-[0_8px_30px_rgba(0,0,0,0.55)] backdrop-blur-md max-w-[calc(100vw-1.5rem)]"
    >
      <button
        ref="expandTriggerRef"
        type="button"
        class="gmp-cover-btn relative w-9 h-9 rounded-full overflow-hidden bg-slate-800 border border-white/10 flex-shrink-0 cursor-pointer p-0"
        :title="player.floatingExpanded ? '收起' : '展开播放器'"
        :aria-label="player.floatingExpanded ? '收起' : '展开播放器'"
        :aria-expanded="player.floatingExpanded"
        @click="player.floatingExpanded = true"
      >
        <img v-if="player.current?.cover" :src="player.current.cover" alt="" class="w-full h-full object-cover" :class="{ 'animate-spin-slow': player.isPlaying }" referrerpolicy="no-referrer" />
        <span v-else class="text-base" aria-hidden="true">🎵</span>
      </button>
      <button type="button" class="gmp-title-btn min-w-0 flex-1 max-w-[110px] sm:max-w-[180px] text-left bg-transparent border-0 p-0 cursor-pointer rounded" :aria-label="'展开播放器：' + (player.current?.name || '音乐播放器')" :aria-expanded="player.floatingExpanded" @click="player.floatingExpanded = true">
        <div class="gmp-title text-xs font-bold text-white truncate">{{ player.current?.name || '音乐播放器' }}</div>
        <div class="gmp-subtitle text-[10px] text-slate-300 truncate">{{ player.current?.singer || '网易云音乐 · TinyAI' }}</div>
      </button>
      <button type="button" class="ctrl-btn" title="上一首" aria-label="上一首" @click="player.prev()">⏮</button>
      <button type="button" class="ctrl-btn ctrl-main" :title="player.isPlaying ? '暂停' : '播放'" :aria-label="player.isPlaying ? '暂停' : '播放'" @click="player.togglePlay()">
        <span v-if="player.isLoading" class="inline-block animate-spin">◌</span>
        <span v-else>{{ player.isPlaying ? '⏸' : '▶' }}</span>
      </button>
      <button type="button" class="ctrl-btn" title="下一首" aria-label="下一首" @click="player.next()">⏭</button>
      <router-link to="/vble/api-hub" class="ctrl-btn no-underline" title="打开音乐与接口中心" aria-label="打开音乐与接口中心">⤢</router-link>
      <button type="button" class="ctrl-btn text-gray-300 hover:text-white" title="收起播放器" aria-label="收起播放器" @click="player.floatingVisible = false">✕</button>
    </div>

    <!-- 展开状态：小面板 -->
    <div
      v-else
      class="gmp-panel w-[320px] max-w-[calc(100vw-1.5rem)] rounded-2xl bg-[#0d1322]/97 border border-cyan-500/35 shadow-[0_12px_40px_rgba(0,0,0,0.6)] backdrop-blur-md p-3 space-y-2.5"
    >
      <div class="flex items-center gap-2.5">
        <div class="w-12 h-12 rounded-lg overflow-hidden bg-slate-800 border border-white/10 flex items-center justify-center flex-shrink-0">
          <img v-if="player.current?.cover" :src="player.current.cover" alt="" class="w-full h-full object-cover" referrerpolicy="no-referrer" />
          <span v-else class="text-xl" aria-hidden="true">🎵</span>
        </div>
        <div class="min-w-0 flex-1">
          <div class="gmp-title text-sm font-bold text-white truncate">{{ player.current?.name || '还没有播放的歌曲' }}</div>
          <div class="gmp-subtitle text-[11px] text-slate-300 truncate">{{ player.current?.singer || '搜索歌曲或开启背景音乐' }}</div>
        </div>
        <router-link to="/vble/api-hub" class="gmp-link text-[11px] text-cyan-300 no-underline hover:text-cyan-200 whitespace-nowrap rounded px-1 py-0.5">完整播放器 <span aria-hidden="true">→</span></router-link>
        <button type="button" class="ctrl-btn" title="收起" aria-label="收起播放器面板" @click="collapsePanel">—</button>
      </div>

      <div v-if="player.statusMessage" role="status" aria-live="polite" class="gmp-status text-[11px] text-amber-200 bg-amber-500/15 border border-amber-500/30 rounded-lg px-2 py-1 leading-snug">
        {{ player.statusMessage }}
      </div>

      <div class="gmp-time flex items-center gap-2 text-[10px] text-slate-300 font-mono">
        <span>{{ fmt(player.currentTime) }}</span>
        <input
          type="range"
          min="0"
          :max="player.duration || 0"
          step="0.1"
          :value="player.currentTime"
          class="flex-1 accent-cyan-400 h-1 cursor-pointer"
          aria-label="播放进度"
          @input="onSeek"
        />
        <span>{{ fmt(player.duration) }}</span>
      </div>

      <div class="flex items-center justify-between">
        <button type="button" class="ctrl-btn" :title="loopTitle" :aria-label="loopTitle" @click="player.cycleLoopMode()">{{ loopIcon }}</button>
        <div class="flex items-center gap-1.5">
          <button type="button" class="ctrl-btn" title="上一首" aria-label="上一首" @click="player.prev()">⏮</button>
          <button type="button" class="ctrl-btn ctrl-main" :title="player.isPlaying ? '暂停' : '播放'" :aria-label="player.isPlaying ? '暂停' : '播放'" @click="player.togglePlay()">
            <span v-if="player.isLoading" class="inline-block animate-spin">◌</span>
            <span v-else>{{ player.isPlaying ? '⏸' : '▶' }}</span>
          </button>
          <button type="button" class="ctrl-btn" title="下一首" aria-label="下一首" @click="player.next()">⏭</button>
        </div>
        <div class="flex items-center gap-1">
          <button type="button" class="ctrl-btn" :title="player.muted ? '取消静音' : '静音'" :aria-label="player.muted ? '取消静音' : '静音'" @click="player.toggleMute()">{{ player.muted ? '🔇' : '🔊' }}</button>
          <input
            type="range"
            min="0"
            max="1"
            step="0.01"
            :value="player.volume"
            class="w-14 accent-cyan-400 h-1 cursor-pointer"
            aria-label="音量"
            @input="onVolume"
          />
        </div>
      </div>

      <div class="flex items-center gap-2 pt-0.5">
        <button
          type="button"
          class="gmp-action-btn flex-1 text-[11px] font-bold rounded-lg px-2.5 py-2 border cursor-pointer transition-colors"
          :class="player.bgmMode ? 'gmp-bgm-active bg-emerald-500/20 border-emerald-400/50 text-emerald-200' : 'bg-slate-800/80 border-slate-700 text-slate-100 hover:border-emerald-400/60'"
          :aria-pressed="player.bgmMode"
          :disabled="player.bgmLoading"
          @click="player.startBgm('piano')"
        >
          {{ player.bgmLoading ? '加载中…' : player.bgmMode ? '🎼 背景音乐播放中' : '🎼 开启背景音乐' }}
        </button>
        <button type="button" class="gmp-action-btn text-[11px] rounded-lg px-3 py-2 border border-slate-700 bg-slate-800/80 text-slate-200 cursor-pointer hover:text-white" @click="player.floatingVisible = false">
          隐藏
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import { useMusicPlayerStore } from '@/vble/stores/musicPlayerStore'

const player = useMusicPlayerStore()
const route = useRoute()
const expandTriggerRef = ref<HTMLButtonElement | null>(null)

async function collapsePanel() {
  player.floatingExpanded = false
  await nextTick()
  expandTriggerRef.value?.focus()
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' && player.floatingVisible && player.floatingExpanded && !hiddenOnHub.value) {
    void collapsePanel()
  }
}

onMounted(() => {
  window.addEventListener('keydown', onKeydown)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKeydown)
})

// 接口中心页本身有完整播放器，避免重复显示悬浮窗
const hiddenOnHub = computed(() => route.path === '/vble/api-hub')

const loopIcon = computed(() => (player.loopMode === 'one' ? '🔂' : player.loopMode === 'shuffle' ? '🔀' : '🔁'))
const loopTitle = computed(() => (player.loopMode === 'one' ? '单曲循环' : player.loopMode === 'shuffle' ? '随机播放' : '列表循环'))

function fmt(sec: number) {
  if (!Number.isFinite(sec) || sec <= 0) return '0:00'
  const m = Math.floor(sec / 60)
  const s = Math.floor(sec % 60)
  return `${m}:${String(s).padStart(2, '0')}`
}

function onSeek(e: Event) {
  player.seek(Number((e.target as HTMLInputElement).value))
}
function onVolume(e: Event) {
  player.volume = Number((e.target as HTMLInputElement).value)
}
</script>

<style scoped>
.ctrl-btn {
  width: 28px;
  height: 28px;
  border-radius: 9999px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  color: #e5e7eb;
  background: rgba(30, 41, 59, 0.8);
  border: 1px solid rgba(148, 163, 184, 0.25);
  cursor: pointer;
  padding: 0;
  flex-shrink: 0;
  transition: all 0.15s ease;
}
.ctrl-btn:hover {
  border-color: rgba(34, 211, 238, 0.6);
  color: #67e8f9;
}
.ctrl-main {
  width: 32px;
  height: 32px;
  background: rgba(6, 182, 212, 0.25);
  border-color: rgba(34, 211, 238, 0.55);
  color: #a5f3fc;
}
.animate-spin-slow {
  animation: spin-slow 8s linear infinite;
}
@keyframes spin-slow {
  to {
    transform: rotate(360deg);
  }
}
.ctrl-btn:focus-visible,
.gmp-cover-btn:focus-visible,
.gmp-title-btn:focus-visible,
.gmp-link:focus-visible,
.gmp-action-btn:focus-visible,
.global-music-player input[type='range']:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}
@media (pointer: coarse), (max-width: 640px) {
  .gmp-panel .ctrl-btn {
    width: 38px;
    height: 38px;
    font-size: 14px;
  }
  .gmp-panel .ctrl-main {
    width: 44px;
    height: 44px;
  }
  .gmp-mini .ctrl-btn {
    width: 34px;
    height: 34px;
    font-size: 13px;
  }
  .gmp-mini .ctrl-main {
    width: 36px;
    height: 36px;
  }
  .gmp-action-btn {
    min-height: 40px;
  }
}
@media (prefers-color-scheme: light) {
  /* 悬浮播放器沿用全局主题中的深色面板，统一使用浅色文字与图标 */
  .global-music-player .gmp-mini,
  .global-music-player .gmp-panel {
    background-color: rgba(13, 19, 34, 0.97) !important;
    border-color: rgba(34, 211, 238, 0.45) !important;
    color: #f8fafc !important;
  }
  .global-music-player .gmp-title {
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
  }
  .global-music-player .gmp-subtitle,
  .global-music-player .gmp-time,
  .global-music-player .gmp-time > span {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .global-music-player .gmp-link,
  .global-music-player .gmp-link:hover {
    color: #a5f3fc !important;
    -webkit-text-fill-color: #a5f3fc !important;
  }
  .global-music-player .gmp-status {
    background-color: rgba(245, 158, 11, 0.15) !important;
    border-color: rgba(251, 191, 36, 0.35) !important;
    color: #fde68a !important;
    -webkit-text-fill-color: #fde68a !important;
  }
  .global-music-player .ctrl-btn,
  .global-music-player .ctrl-btn.text-gray-300 {
    background-color: #1e293b !important;
    border-color: rgba(148, 163, 184, 0.35) !important;
    color: #f1f5f9 !important;
    -webkit-text-fill-color: #f1f5f9 !important;
  }
  .global-music-player .ctrl-btn:hover,
  .global-music-player .ctrl-btn.text-gray-300:hover {
    border-color: #67e8f9 !important;
    color: #a5f3fc !important;
    -webkit-text-fill-color: #a5f3fc !important;
  }
  .global-music-player .ctrl-btn.ctrl-main,
  .global-music-player .ctrl-btn.ctrl-main:hover {
    background-color: #155e75 !important;
    border-color: #22d3ee !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .global-music-player .ctrl-btn.ctrl-main span {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .global-music-player .gmp-action-btn,
  .global-music-player .gmp-action-btn:hover {
    background-color: #1e293b !important;
    color: #f1f5f9 !important;
    -webkit-text-fill-color: #f1f5f9 !important;
  }
  .global-music-player .gmp-action-btn.gmp-bgm-active,
  .global-music-player .gmp-action-btn.gmp-bgm-active:hover {
    background-color: #064e3b !important;
    border-color: #34d399 !important;
    color: #d1fae5 !important;
    -webkit-text-fill-color: #d1fae5 !important;
  }
  .ctrl-btn:focus-visible,
  .gmp-cover-btn:focus-visible,
  .gmp-title-btn:focus-visible,
  .gmp-link:focus-visible,
  .gmp-action-btn:focus-visible,
  .global-music-player input[type='range']:focus-visible {
    outline-color: #38bdf8 !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .animate-spin-slow {
    animation: none !important;
  }
  .ctrl-btn,
  .gmp-action-btn {
    transition: none !important;
  }
}
</style>
