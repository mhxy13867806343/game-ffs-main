<template>
  <div class="api-hub-view max-w-7xl mx-auto space-y-6 px-2 sm:px-4 py-3" data-api-hub>
    <!-- 顶部横幅 -->
    <div class="p-5 sm:p-7 rounded-2xl bg-gradient-to-r from-cyan-950/70 via-slate-900/90 to-violet-950/70 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.18)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">TINYAI API HUB</span>
            <span class="px-2.5 py-0.5 rounded-full bg-violet-500/20 text-violet-300 text-xs font-bold border border-violet-500/30 max-w-full break-words leading-snug">天气 · IP · 城市 · 音乐</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">🛰️</span>
            <span class="min-w-0">天气 · 音乐 · 实用接口中心</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            接入 TinyAI 开放接口：自动识别访客 IP 与所在城市、展示实时天气；内置网易云音乐播放器（搜索、排行榜、歌单、歌词、背景音乐），并汇总每日一句、历史上的今天、农历黄历、新闻、壁纸、免费游戏与热榜等实用数据。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }"><n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round secondary class="vble-nav-link">← 返回一代首页</n-button></router-link>
          <n-button tag="a" href="https://api.tinyaii.cn/" target="_blank" rel="noopener noreferrer" size="medium" round quaternary class="no-underline vble-nav-link">TinyAI 接口站 ↗</n-button>
        </div>
      </div>
    </div>

    <div v-if="!keyConfigured" class="p-3 rounded-xl bg-rose-500/10 border border-rose-500/30 text-xs text-rose-200" data-key-missing>
      当前构建未配置 TinyAI 接口密钥，实时数据暂时无法加载。
    </div>

    <!-- 实时状态：IP / 所在城市 / 天气 -->
    <section class="grid grid-cols-1 lg:grid-cols-12 gap-4" data-live-status>
      <div class="lg:col-span-4 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="flex items-center justify-between">
          <h2 class="text-base font-bold text-white flex items-center gap-2"><span>🌐</span> 访客 IP 与所在城市</h2>
          <button type="button" aria-label="刷新访客 IP 与天气" class="api-hub-refresh-btn text-xs text-cyan-300 hover:text-cyan-200 bg-transparent border-0 cursor-pointer rounded px-1.5 py-0.5 focus-visible:outline-2 focus-visible:outline-cyan-400" @click="refreshLiveStatus(true)">刷新</button>
        </div>
        <div v-if="ipLoading" class="text-xs text-gray-400">正在获取…</div>
        <div v-else-if="ipError" class="text-xs text-rose-300">{{ ipError }}</div>
        <template v-else-if="ipInfo">
          <div>
            <div class="text-[11px] text-gray-400">IP 地址</div>
            <div class="text-xl font-mono font-bold text-cyan-200 break-all" data-live-ip>{{ ipInfo.ip }}</div>
          </div>
          <div>
            <div class="text-[11px] text-gray-400">所在城市</div>
            <div class="text-lg font-bold text-white" data-live-city>{{ locationText || '未知' }}</div>
          </div>
          <div class="grid grid-cols-2 gap-2 text-[11px]">
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">运营商</div><div class="text-gray-200 truncate">{{ ipInfo.isp || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">时区</div><div class="text-gray-200 truncate">{{ ipInfo.timezone || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">ASN</div><div class="text-gray-200 truncate">{{ ipInfo.asn || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">经纬度</div><div class="text-gray-200 truncate">{{ ipInfo.latitude ?? '—' }}, {{ ipInfo.longitude ?? '—' }}</div></div>
          </div>
        </template>
      </div>

      <div class="lg:col-span-8 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3" data-live-weather>
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <h2 class="text-base font-bold text-white flex items-center gap-2"><span>⛅</span> 实时天气 <span v-if="weather" class="text-cyan-300">· {{ weather.city }}</span></h2>
          <form class="flex items-center gap-1.5 flex-wrap" @submit.prevent="submitCity">
            <select
              v-model="citySelect"
              class="px-2 py-1 rounded-lg bg-slate-900/80 border border-slate-700 text-xs text-white outline-none"
              aria-label="选择城市"
              id="api-hub-city-select"
              name="api-hub-city-select"
              data-city-select
              @change="onCitySelect"
            >
              <option value="">切换城市</option>
              <option v-for="c in CITY_CHOICES" :key="c" :value="c">{{ c }}</option>
            </select>
            <input
              v-model="cityInput"
              type="text"
              placeholder="输入国内城市，如 苏州"
              aria-label="输入国内城市名称"
              id="api-hub-city-input"
              name="api-hub-city-input"
              class="w-full sm:w-36 min-w-0 flex-1 sm:flex-none px-2 py-1 rounded-lg bg-slate-900/80 border border-slate-700 text-xs text-white placeholder-gray-400 outline-none focus:border-cyan-400"
              data-city-input
            />
            <button type="submit" class="px-2.5 py-1 rounded-lg bg-cyan-500/20 border border-cyan-400/50 text-cyan-200 text-xs font-bold cursor-pointer" data-city-btn>查询</button>
          </form>
        </div>

        <div v-if="weatherNote" class="text-[11px] text-amber-300 bg-amber-500/10 border border-amber-500/25 rounded-lg px-2.5 py-1.5" data-weather-note>{{ weatherNote }}</div>
        <div v-if="weatherLoading" class="text-xs text-gray-400">天气加载中…</div>
        <div v-else-if="weatherError" class="text-xs text-rose-300">{{ weatherError }}</div>
        <template v-else-if="weather">
          <div class="flex flex-wrap items-end gap-x-6 gap-y-2">
            <div class="flex items-end gap-2">
              <span class="text-5xl font-black text-white leading-none" data-weather-temp>{{ weather.current.temp }}°</span>
              <span class="text-lg text-cyan-200 font-bold pb-1">{{ weather.current.weather }}</span>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-[11px] flex-1 min-w-[220px]">
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">体感</div><div class="text-gray-200">{{ weather.current.feelsLike ?? '—' }}°</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">湿度</div><div class="text-gray-200">{{ weather.current.humidity ?? '—' }}%</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">风</div><div class="text-gray-200">{{ weather.current.wind || '—' }}</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800"><div class="text-gray-400">气压</div><div class="text-gray-200">{{ weather.current.pressure ?? '—' }} hPa</div></div>
            </div>
          </div>

          <div v-if="weather.daily.length" class="grid grid-cols-3 gap-2">
            <div v-for="d in weather.daily" :key="d.date" class="p-2.5 rounded-xl bg-slate-900/60 border border-slate-800 text-center min-w-0 break-words">
              <div class="text-xs font-bold text-white">{{ d.day }}</div>
              <div class="text-[10px] text-gray-400 font-mono">{{ d.date }}</div>
              <div class="text-[11px] text-gray-300 mt-1">{{ d.dayWeather }}<span v-if="d.nightWeather"> / {{ d.nightWeather }}</span></div>
              <div class="text-xs font-mono text-cyan-200 mt-0.5">{{ d.minTemp }}° ~ {{ d.maxTemp }}°</div>
            </div>
          </div>

          <div v-if="weather.hourly.length" class="flex gap-2 overflow-x-auto pb-1">
            <div v-for="h in weather.hourly" :key="h.time" class="flex-shrink-0 w-16 p-1.5 rounded-lg bg-slate-900/50 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400 font-mono">{{ h.time }}</div>
              <div class="text-xs text-white font-bold">{{ h.temp }}°</div>
              <div class="text-[10px] text-gray-400 truncate">{{ h.weather }}</div>
            </div>
          </div>

          <div v-if="weather.indexes.length" class="flex flex-wrap gap-1.5">
            <span v-for="ix in weather.indexes" :key="ix.name" class="text-[11px] px-2 py-0.5 rounded-full bg-slate-800/80 border border-slate-700 text-gray-300">
              {{ ix.name }}：{{ ix.level }}<span v-if="ix.value" class="text-gray-400">（{{ ix.value }}）</span>
            </span>
          </div>
          <div class="text-[10px] text-gray-400">数据来源：TinyAI /{{ weather.source === 'weather3' ? 'v1/weather3' : 'v1/weather2' }}</div>
        </template>
      </div>
    </section>

    <!-- 音乐播放器 -->
    <section class="space-y-3" id="music-player">
      <div class="flex items-center justify-between gap-2 flex-wrap">
        <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🎧</span> 网易云音乐播放器</h2>
        <span class="text-[11px] text-gray-400">搜索 · 排行榜 · 歌单解析 · 歌词 · 背景音乐；离开本页后右下角悬浮播放器会继续播放</span>
      </div>
      <MusicPlayerPanel />
    </section>

    <!-- 更多实用接口 -->
    <section class="space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🧰</span> 更多实用接口</h2>
      <TinyAiExtrasPanel />
    </section>

    <p class="text-[11px] text-gray-400 leading-relaxed">
      数据来自 <a href="https://api.tinyaii.cn/" target="_blank" rel="noopener noreferrer" class="text-cyan-400">api.tinyaii.cn</a>，音乐内容版权归网易云音乐及版权方所有，仅供在线试听。部分歌曲因版权或会员限制无法获取播放地址，播放器会自动跳过。
    </p>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
import { onMounted, ref } from 'vue'
import MusicPlayerPanel from '@/vble/components/MusicPlayerPanel.vue'
import TinyAiExtrasPanel from '@/vble/components/TinyAiExtrasPanel.vue'
import { CITY_CHOICES, useLiveStatus } from '@/vble/composables/useLiveStatus'
import { hasTinyAiKey } from '@/vble/utils/tinyaiApi'
import { useMusicPlayerStore } from '@/vble/stores/musicPlayerStore'

const { ipInfo, ipLoading, ipError, locationText, weather, weatherLoading, weatherError, weatherNote, refreshLiveStatus, chooseCity } = useLiveStatus()
const keyConfigured = hasTinyAiKey()
const citySelect = ref('')
const cityInput = ref('')
const player = useMusicPlayerStore()

function onCitySelect() {
  if (citySelect.value) void chooseCity(citySelect.value)
}
function submitCity() {
  if (cityInput.value.trim()) {
    void chooseCity(cityInput.value)
    citySelect.value = ''
  }
}

onMounted(() => {
  void refreshLiveStatus()
  // 在本页播放过音乐后，离开页面时由全局悬浮播放器接管
  if (player.current) player.floatingVisible = true
})
</script>

<style scoped>
@media (prefers-color-scheme: light) {
  .api-hub-refresh-btn {
    color: #0369a1;
  }
  .api-hub-refresh-btn:hover {
    color: #075985;
  }
  .api-hub-view [data-city-btn] {
    background-color: #0369a1;
    border-color: #0369a1;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .api-hub-view [data-city-btn]:hover {
    background-color: #075985;
  }
}
</style>
