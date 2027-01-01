<template>
  <div
    role="region"
    aria-label="实时状态与快捷音乐条"
    class="live-status-strip flex flex-wrap items-center gap-x-3 gap-y-2 px-3 py-2 rounded-xl bg-slate-900/75 border border-cyan-500/25 text-xs"
    data-live-status-strip
  >
    <router-link to="/vble/api-hub" class="strip-link flex items-center gap-1.5 no-underline text-slate-200 hover:text-cyan-300 rounded px-1 py-0.5" title="查看访客 IP 与所在城市">
      <span aria-hidden="true">🌐</span>
      <span v-if="ipLoading" class="strip-muted text-slate-300">定位中…</span>
      <span v-else-if="ipInfo"><span class="strip-ip font-mono text-cyan-200">{{ ipInfo.ip }}</span> · {{ ipInfo.city || ipInfo.region || ipInfo.country }}</span>
      <span v-else class="strip-muted text-slate-300">IP / 城市</span>
    </router-link>
    <span class="strip-sep text-slate-600" aria-hidden="true">|</span>
    <router-link to="/vble/api-hub" class="strip-link flex items-center gap-1.5 no-underline text-slate-200 hover:text-cyan-300 rounded px-1 py-0.5" title="查看实时天气">
      <span aria-hidden="true">⛅</span>
      <span v-if="weatherLoading" class="strip-muted text-slate-300">天气加载中…</span>
      <span v-else-if="weather">{{ weather.city }} {{ weather.current.temp }}° {{ weather.current.weather }}</span>
      <span v-else class="strip-muted text-slate-300">实时天气</span>
    </router-link>
    <span class="strip-sep text-slate-600" aria-hidden="true">|</span>
    <div class="flex items-center gap-1.5 min-w-0">
      <span aria-hidden="true">🎵</span>
      <span class="strip-track truncate max-w-[160px] text-slate-200">{{ player.current ? player.current.name + ' - ' + player.current.singer : '网易云音乐' }}</span>
      <button
        type="button"
        class="strip-btn"
        :title="player.isPlaying ? '暂停' : '播放'"
        :aria-label="player.isPlaying ? '暂停' : '播放'"
        :aria-pressed="player.isPlaying"
        data-strip-toggle
        @click="onToggle"
      >{{ player.isLoading ? '◌' : player.isPlaying ? '⏸' : '▶' }}</button>
      <button v-if="player.current" type="button" class="strip-btn" title="下一首" aria-label="下一首" @click="player.next()">⏭</button>
      <button
        type="button"
        class="strip-btn"
        :class="{ 'strip-btn-active text-emerald-300': player.bgmMode }"
        :title="player.bgmMode ? '背景音乐播放中' : '开启背景音乐'"
        :aria-label="player.bgmMode ? '背景音乐播放中' : '开启背景音乐'"
        :aria-pressed="player.bgmMode"
        :disabled="player.bgmLoading"
        data-strip-bgm
        @click="player.startBgm('piano')"
      >🎼</button>
    </div>
    <router-link to="/vble/api-hub" class="strip-hub-link ml-auto no-underline text-cyan-300 hover:text-cyan-200 whitespace-nowrap font-semibold rounded px-1 py-0.5">
      天气 · 音乐 · 接口中心 <span aria-hidden="true">→</span>
    </router-link>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useLiveStatus } from '@/vble/composables/useLiveStatus'
import { useMusicPlayerStore } from '@/vble/stores/musicPlayerStore'

const { ipInfo, ipLoading, weather, weatherLoading, refreshLiveStatus } = useLiveStatus()
const player = useMusicPlayerStore()

function onToggle() {
  player.floatingVisible = true
  player.togglePlay()
}

onMounted(() => {
  void refreshLiveStatus()
})
</script>

<style scoped>
.strip-btn {
  width: 28px;
  height: 28px;
  border-radius: 9999px;
  border: 1px solid rgba(148, 163, 184, 0.38);
  background: rgba(30, 41, 59, 0.88);
  color: #f1f5f9;
  font-size: 11px;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}
.strip-btn:hover {
  border-color: rgba(34, 211, 238, 0.7);
  background: rgba(15, 23, 42, 0.95);
}
.strip-btn:focus-visible,
.strip-link:focus-visible,
.strip-hub-link:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}
.strip-btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}
@media (pointer: coarse), (max-width: 640px) {
  .strip-btn {
    width: 36px;
    height: 36px;
    font-size: 13px;
  }
}
@media (prefers-color-scheme: light) {
  .live-status-strip {
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
  }
  .strip-link,
  .strip-track {
    color: #0f172a !important;
  }
  .strip-link:hover {
    color: #0369a1 !important;
  }
  .strip-muted {
    color: #475569 !important;
  }
  .strip-ip,
  .strip-hub-link {
    color: #0369a1 !important;
  }
  .strip-hub-link:hover {
    color: #075985 !important;
  }
  .strip-sep {
    color: #94a3b8 !important;
  }
  .strip-btn {
    background: #ffffff !important;
    border-color: #94a3b8 !important;
    color: #0f172a !important;
  }
  .strip-btn:hover {
    border-color: #0369a1 !important;
    background: #f0f9ff !important;
  }
  .strip-btn-active {
    background: #ecfdf5 !important;
    border-color: #059669 !important;
    color: #047857 !important;
  }
  .strip-btn:focus-visible,
  .strip-link:focus-visible,
  .strip-hub-link:focus-visible {
    outline-color: #0369a1;
  }
}
@media (prefers-reduced-motion: reduce) {
  .strip-btn {
    transition: none !important;
  }
}
</style>
