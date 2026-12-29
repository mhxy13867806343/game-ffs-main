<template>
  <div
    v-if="player.floatingVisible && !hiddenOnHub"
    class="global-music-player fixed z-[9998] bottom-4 right-3 sm:right-5 select-none"
    data-global-music-player
  >
    <!-- 收起状态：迷你条 -->
    <div
      v-if="!player.floatingExpanded"
      class="flex items-center gap-2 pl-1.5 pr-2 py-1.5 rounded-full bg-[#0d1322]/95 border border-cyan-500/35 shadow-[0_8px_30px_rgba(0,0,0,0.55)] backdrop-blur-md max-w-[calc(100vw-1.5rem)]"
    >
      <button
        type="button"
        class="relative w-9 h-9 rounded-full overflow-hidden bg-slate-800 border border-white/10 flex-shrink-0 cursor-pointer p-0"
        :title="player.floatingExpanded ? '收起' : '展开播放器'"
        :aria-label="player.floatingExpanded ? '收起' : '展开播放器'"
        @click="player.floatingExpanded = true"
      >
        <img v-if="player.current?.cover" :src="player.current.cover" alt="" class="w-full h-full object-cover" :class="{ 'animate-spin-slow': player.isPlaying }" referrerpolicy="no-referrer" />
        <span v-else class="text-base">🎵</span>
      </button>
      <button type="button" class="min-w-0 max-w-[120px] sm:max-w-[180px] text-left bg-transparent border-0 p-0 cursor-pointer" :aria-label="'展开播放器：' + (player.current?.name || '音乐播放器')" @click="player.floatingExpanded = true">
        <div class="text-xs font-bold text-white truncate">{{ player.current?.name || '音乐播放器' }}</div>
        <div class="text-[10px] text-gray-400 truncate">{{ player.current?.singer || '网易云音乐 · TinyAI' }}</div>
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
      class="w-[320px] max-w-[calc(100vw-1.5rem)] rounded-2xl bg-[#0d1322]/97 border border-cyan-500/35 shadow-[0_12px_40px_rgba(0,0,0,0.6)] backdrop-blur-md p-3 space-y-2.5"
    >
      <div class="flex items-center gap-2.5">
        <div class="w-12 h-12 rounded-lg overflow-hidden bg-slate-800 border border-white/10 flex items-center justify-center flex-shrink-0">
          <img v-if="player.current?.cover" :src="player.current.cover" alt="" class="w-full h-full object-cover" referrerpolicy="no-referrer" />
          <span v-else class="text-xl">🎵</span>
        </div>
        <div class="min-w-0 flex-1">
          <div class="text-sm font-bold text-white truncate">{{ player.current?.name || '还没有播放的歌曲' }}</div>
          <div class="text-[11px] text-gray-400 truncate">{{ player.current?.singer || '搜索歌曲或开启背景音乐' }}</div>
        </div>
        <router-link to="/vble/api-hub" class="text-[11px] text-cyan-300 no-underline hover:text-cyan-200 whitespace-nowrap">完整播放器 →</router-link>
        <button type="button" class="ctrl-btn" title="收起" aria-label="收起播放器面板" @click="player.floatingExpanded = false">—</button>
      </div>

      <div v-if="player.statusMessage" class="text-[11px] text-amber-300 bg-amber-500/10 border border-amber-500/25 rounded-lg px-2 py-1 leading-snug">
        {{ player.statusMessage }}
      </div>

      <div class="flex items-center gap-2 text-[10px] text-gray-400 font-mono">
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
          class="flex-1 text-[11px] font-bold rounded-lg px-2 py-1.5 border cursor-pointer transition-colors"
          :class="player.bgmMode ? 'bg-emerald-500/20 border-emerald-400/50 text-emerald-300' : 'bg-slate-800/80 border-slate-700 text-gray-200 hover:border-emerald-400/60'"
          :disabled="player.bgmLoading"
          @click="player.startBgm('piano')"
        >
          {{ player.bgmLoading ? '加载中…' : player.bgmMode ? '🎼 背景音乐播放中' : '🎼 开启背景音乐' }}
        </button>
        <button type="button" class="text-[11px] rounded-lg px-2 py-1.5 border border-slate-700 bg-slate-800/80 text-gray-300 cursor-pointer hover:text-white" @click="player.floatingVisible = false">
          隐藏
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { useMusicPlayerStore } from '@/vble/stores/musicPlayerStore'

const player = useMusicPlayerStore()
const route = useRoute()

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
</style>
