<template>
  <div class="api-hub-view max-w-7xl mx-auto space-y-6 px-2 sm:px-4 py-3" data-api-hub>
    <!-- 顶部横幅 -->
    <div class="page-mobile-pad p-5 sm:p-7 rounded-2xl bg-gradient-to-r from-cyan-950/70 via-slate-900/90 to-violet-950/70 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.18)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">TINYAI API HUB</span>
            <span class="px-2.5 py-0.5 rounded-full bg-violet-500/20 text-violet-300 text-xs font-bold border border-violet-500/30 max-w-full break-words leading-snug">天气 · IP · 城市 · 音乐</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0" aria-hidden="true">🛰️</span>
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

    <nav class="page-directory" aria-label="接口中心页面导航">
      <button v-for="section in sections" :key="section.id" type="button" class="page-action" :aria-controls="section.id" @click="jumpToSection(section.id)">{{ section.label }}</button>
    </nav>

    <div v-if="!keyConfigured" class="p-3 rounded-xl bg-rose-500/10 border border-rose-500/30 text-xs text-rose-200" data-key-missing>
      当前构建未配置 TinyAI 接口密钥，实时数据暂时无法加载。
    </div>

    <!-- 实时状态：IP / 所在城市 / 天气 -->
    <section id="api-live-status" tabindex="-1" aria-label="访客 IP 与实时天气" class="page-section grid grid-cols-1 lg:grid-cols-12 gap-4" data-live-status>
      <div class="lg:col-span-4 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <h2 class="text-base font-bold text-white flex items-center gap-2"><span aria-hidden="true">🌐</span> 访客 IP 与所在城市</h2>
          <button type="button" aria-label="刷新访客 IP 与天气" class="api-hub-refresh-btn page-action" :aria-disabled="ipLoading || weatherLoading" @click="refreshPage">刷新</button>
        </div>
        <div v-if="ipLoading" class="text-xs text-gray-400" role="status">正在获取…</div>
        <div v-else-if="ipError" class="text-xs text-rose-300 break-words" role="alert">{{ ipError }}</div>
        <template v-else-if="ipInfo">
          <div>
            <div class="text-[11px] text-gray-400">IP 地址</div>
            <div class="flex flex-wrap items-center justify-between gap-2"><div class="text-xl font-mono font-bold text-cyan-200 break-all min-w-0" data-live-ip>{{ ipInfo.ip }}</div><button v-if="ipInfo.ip" type="button" class="page-action" @click="copyPageText(ipInfo.ip, 'IP 地址已复制')">复制 IP</button></div>
          </div>
          <div>
            <div class="text-[11px] text-gray-400">所在城市</div>
            <div class="text-lg font-bold text-white break-words" data-live-city>{{ locationText || '未知' }}</div>
          </div>
          <div class="grid grid-cols-2 gap-2 text-[11px]">
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">运营商</div><div class="text-gray-200 break-all">{{ ipInfo.isp || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">时区</div><div class="text-gray-200 break-all">{{ ipInfo.timezone || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">ASN</div><div class="text-gray-200 break-all">{{ ipInfo.asn || '—' }}</div></div>
            <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">经纬度</div><div class="text-gray-200 break-all">{{ ipInfo.latitude ?? '—' }}, {{ ipInfo.longitude ?? '—' }}</div></div>
          </div>
        </template>
        <div v-else class="page-empty text-xs">暂无访客 IP 信息，可点击“刷新”重试。</div>
      <p class="page-text text-xs page-copy-status" role="status" aria-live="polite" aria-atomic="true">{{ copyStatus }}</p>
      <div v-if="copyFallback" class="page-toolbar">
      <label for="api-hub-copy-fallback" class="page-text text-xs">手动复制</label>
      <input id="api-hub-copy-fallback" class="page-field" style="flex: 1 1 12rem" type="text" readonly :value="copyFallback" @focus="selectFallback" />
      </div>
      </div>

      <div class="lg:col-span-8 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3" data-live-weather>
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <h2 class="min-w-0 break-words text-base font-bold text-white flex flex-wrap items-center gap-2"><span aria-hidden="true">⛅</span> 实时天气 <span v-if="weather" class="text-cyan-300">· {{ weather.city }}</span></h2>
          <form class="api-city-form flex items-center gap-1.5 flex-wrap min-w-0 max-w-full" role="search" aria-label="查询城市天气" @submit.prevent="submitCity">
            <select
              v-model="citySelect"
              class="page-field px-2 py-1 rounded-lg bg-slate-900/80 border border-slate-700 text-xs text-white"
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
              class="page-field w-full sm:w-36 min-w-0 flex-1 sm:flex-none px-2 py-1 rounded-lg bg-slate-900/80 border border-slate-700 text-xs text-white placeholder-gray-400 focus:border-cyan-400"
              data-city-input
              ref="cityInputEl"
              enterkeyhint="search"
              :aria-invalid="cityHint ? true : undefined"
              :aria-describedby="cityHint ? 'api-hub-city-hint' : undefined"
              @input="cityHint = ''"
              @keydown.enter="onCityEnter"
              @keydown.esc="clearCityInput"
            />
            <button type="submit" class="px-2.5 py-1 rounded-lg bg-cyan-500/20 border border-cyan-400/50 text-cyan-200 text-xs font-bold cursor-pointer" data-city-btn>查询</button>
            <button v-if="cityInput || citySelect || cityHint" type="button" class="page-action" data-city-clear @click="clearCityInput">清空输入</button>
            <p v-if="cityHint" class="page-text text-xs w-full" id="api-hub-city-hint" role="alert">{{ cityHint }}</p>
          </form>
        </div>

        <div v-if="weatherNote" class="text-[11px] text-amber-300 bg-amber-500/10 border border-amber-500/25 rounded-lg px-2.5 py-1.5" data-weather-note>{{ weatherNote }}</div>
        <div v-if="weatherLoading" class="text-xs text-gray-400" role="status">天气加载中…</div>
        <div v-else-if="weatherError" class="page-toolbar"><p class="text-xs text-rose-300 break-words min-w-0" role="alert">{{ weatherError }}</p><button v-if="lastRequestedCity" type="button" class="page-action" @click="chooseCity(lastRequestedCity)">重试天气查询</button></div>
        <template v-else-if="weather">
          <div class="flex flex-wrap items-end gap-x-6 gap-y-2">
            <div class="flex items-end gap-2">
              <span class="text-5xl font-black text-white leading-none" data-weather-temp>{{ weather.current.temp }}°</span>
              <span class="text-lg text-cyan-200 font-bold pb-1">{{ weather.current.weather }}</span>
            </div>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-[11px] flex-1 min-w-0 basis-full sm:basis-[220px]">
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">体感</div><div class="text-gray-200">{{ weather.current.feelsLike ?? '—' }}°</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">湿度</div><div class="text-gray-200">{{ weather.current.humidity ?? '—' }}%</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">风</div><div class="text-gray-200">{{ weather.current.wind || '—' }}</div></div>
              <div class="p-2 rounded-lg bg-slate-900/60 border border-slate-800 min-w-0 break-words"><div class="text-gray-400">气压</div><div class="text-gray-200">{{ weather.current.pressure ?? '—' }} hPa</div></div>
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

          <div v-if="weather.hourly.length" class="page-section api-hourly flex gap-2 overflow-x-auto pb-2" tabindex="0" role="region" aria-label="逐小时天气预报，可左右滚动">
            <div v-for="h in weather.hourly" :key="h.time" class="flex-shrink-0 w-20 p-1.5 rounded-lg break-words bg-slate-900/50 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400 font-mono">{{ h.time }}</div>
              <div class="text-xs text-white font-bold">{{ h.temp }}°</div>
              <div class="text-[10px] text-gray-400 break-words">{{ h.weather }}</div>
            </div>
          </div>

          <div v-if="weather.indexes.length" class="flex flex-wrap gap-1.5">
            <span v-for="ix in weather.indexes" :key="ix.name" class="max-w-full break-words text-[11px] px-2 py-0.5 rounded-full bg-slate-800/80 border border-slate-700 text-gray-300">
              {{ ix.name }}：{{ ix.level }}<span v-if="ix.value" class="text-gray-400">（{{ ix.value }}）</span>
            </span>
          </div>
          <div v-if="!weather.daily.length && !weather.hourly.length" class="page-empty text-xs">暂无该城市的未来天气预报。</div>
          <div class="text-[10px] text-gray-400 break-words">数据来源：TinyAI /{{ weather.source === 'weather3' ? 'v1/weather3' : 'v1/weather2' }}</div>
        </template>
        <div v-else class="page-empty text-xs">暂无天气数据，请选择或输入城市进行查询。</div>
      </div>
    </section>

    <!-- 音乐播放器 -->
    <section class="space-y-3 page-section" id="music-player" tabindex="-1" aria-labelledby="api-music-heading">
      <div class="flex items-center justify-between gap-2 flex-wrap">
        <h2 id="api-music-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🎧</span> 网易云音乐播放器</h2>
        <span class="text-[11px] text-gray-400">搜索 · 排行榜 · 歌单解析 · 歌词 · 背景音乐；离开本页后右下角悬浮播放器会继续播放</span>
      </div>
      <MusicPlayerPanel />
    </section>

    <!-- 更多实用接口 -->
    <section id="api-more-tools" tabindex="-1" aria-labelledby="api-more-heading" class="space-y-3 page-section">
      <h2 id="api-more-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🧰</span> 更多实用接口</h2>
      <TinyAiExtrasPanel />
    </section>

    <p class="text-[11px] text-gray-400 leading-relaxed">
      数据来自 <a href="https://api.tinyaii.cn/" target="_blank" rel="noopener noreferrer" class="api-source-link text-cyan-400 underline underline-offset-4">api.tinyaii.cn</a>，音乐内容版权归网易云音乐及版权方所有，仅供在线试听。部分歌曲因版权或会员限制无法获取播放地址，播放器会自动跳过。
    </p>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
import { nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { extractStudioAnchorFromHash } from '@/vble/utils/studioAnchor'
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

const cityInputEl = ref<HTMLInputElement | null>(null)
const cityHint = ref('')
const lastRequestedCity = ref('')
const route = useRoute()
const router = useRouter()
const sections = [
  { id: 'api-live-status', label: 'IP 与实时天气' },
  { id: 'music-player', label: '网易云音乐播放器' },
  { id: 'api-more-tools', label: '更多实用接口' }
]

const copyStatus = ref('')
const copyFallback = ref('')
let disposed = false
let copyTimer: ReturnType<typeof setTimeout> | undefined
let copySequence = 0

function selectFallback(event: FocusEvent) {
  (event.target as HTMLInputElement).select()
}

function clearCopyState() {
  copySequence++
  if (copyTimer) clearTimeout(copyTimer)
  copyTimer = undefined
  copyStatus.value = ''
  copyFallback.value = ''
}

async function copyPageText(text: string, success: string) {
  if (disposed) return
  clearCopyState()
  const sequence = copySequence
  const previousFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null
  let ok = false
  try {
    if (navigator.clipboard?.writeText) {
      await navigator.clipboard.writeText(text)
      ok = true
    }
  } catch {
    // 继续尝试备用复制
  }
  if (disposed || sequence !== copySequence) return
  if (!ok) {
    const currentFocus = document.activeElement instanceof HTMLElement ? document.activeElement : null
    let ta: HTMLTextAreaElement | null = null
    try {
      ta = document.createElement('textarea')
      ta.value = text
      ta.setAttribute('readonly', '')
      ta.setAttribute('aria-hidden', 'true')
      ta.tabIndex = -1
      ta.style.position = 'fixed'
      ta.style.opacity = '0'
      ta.style.pointerEvents = 'none'
      document.body.appendChild(ta)
      ta.select()
      ok = document.execCommand('copy')
    } catch {
      ok = false
    } finally {
      ta?.remove()
      const restore = currentFocus && currentFocus !== document.body && currentFocus.isConnected ? currentFocus : previousFocus
      if (restore?.isConnected) restore.focus({ preventScroll: true })
    }
  }
  copyStatus.value = ok ? success : '复制失败，请手动选取下方内容复制'
  copyFallback.value = ok ? '' : text
  if (ok) {
    copyTimer = setTimeout(() => {
      copyStatus.value = ''
      copyTimer = undefined
    }, 3000)
  }
}

onBeforeUnmount(() => {
  disposed = true
  clearCopyState()
})

function currentSection() {
  const hash = extractStudioAnchorFromHash() || (route.hash ? route.hash.replace(/^#/, '') : '')
  return hash || (typeof route.query.section === 'string' ? route.query.section : '')
}

let internalSection = ''
let internalSectionTimer: ReturnType<typeof setTimeout> | undefined

async function jumpToSection(id: string, updateUrl = true) {
  if (!sections.some(section => section.id === id)) return
  if (updateUrl) {
    internalSection = id
    if (internalSectionTimer) clearTimeout(internalSectionTimer)
    internalSectionTimer = setTimeout(() => {
      internalSection = ''
      internalSectionTimer = undefined
    }, 1500)
    await router.replace({ path: route.path, query: { ...route.query }, hash: '#' + id })
  }
  await nextTick()
  if (disposed || route.path !== '/vble/api-hub') return
  const target = document.getElementById(id)
  if (!target) return
  const candidates = document.querySelectorAll<HTMLElement>('header, .custom-navbar, nav')
  let height = 0
  candidates.forEach(nav => {
    const position = getComputedStyle(nav).position
    if (position === 'fixed' || position === 'sticky') {
      const rect = nav.getBoundingClientRect()
      if (rect.top <= 32 && rect.bottom > 0 && rect.width > window.innerWidth / 2) {
        height = Math.max(height, Math.max(0, rect.top) + rect.height)
      }
    }
  })
  target.style.scrollMarginTop = Math.max(112, height + 16) + 'px'
  target.scrollIntoView({
    behavior: updateUrl && !window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'smooth' : 'auto',
    block: 'start'
  })
  target.focus({ preventScroll: true })
}

let navTimer: ReturnType<typeof setTimeout> | undefined
function applyDeepLink() {
  if (disposed || route.path !== '/vble/api-hub') return
  if (navTimer) clearTimeout(navTimer)
  navTimer = setTimeout(() => {
    navTimer = undefined
    if (disposed || route.path !== '/vble/api-hub') return
    const id = currentSection()
    if (id === internalSection) return
  if (id && sections.some(section => section.id === id)) void jumpToSection(id, false)
  }, 0)
}
onMounted(applyDeepLink)
watch(() => [route.path, route.hash, route.query.section], applyDeepLink)
if (typeof window !== 'undefined') window.addEventListener('hashchange', applyDeepLink)
onBeforeUnmount(() => {
  window.removeEventListener('hashchange', applyDeepLink)
  if (internalSectionTimer) clearTimeout(internalSectionTimer)
  if (navTimer) clearTimeout(navTimer)
})

function refreshPage() {
  if (ipLoading.value || weatherLoading.value) return
  void refreshLiveStatus(true)
}
function queryCity(city: string) {
  lastRequestedCity.value = city.trim()
  cityHint.value = ''
  void chooseCity(city)
}
function onCitySelect() {
  if (citySelect.value) {
    cityInput.value = ''
    queryCity(citySelect.value)
  }
}
function clearCityInput() {
  cityInput.value = ''
  citySelect.value = ''
  cityHint.value = ''
  void nextTick(() => {
    if (!disposed) cityInputEl.value?.focus({ preventScroll: true })
  })
}
function onCityEnter(event: KeyboardEvent) {
  if (event.isComposing || event.keyCode === 229) event.preventDefault()
}
function submitCity() {
  if (cityInput.value.trim()) {
    queryCity(cityInput.value)
    citySelect.value = ''
  } else if (citySelect.value) {
    queryCity(citySelect.value)
  } else {
    cityHint.value = '请先选择城市或输入城市名称'
    cityInputEl.value?.focus()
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

html .api-hub-view.api-hub-view :deep(.vble-nav-link.n-button) {
  min-height: 44px;
  height: auto;
  max-width: 100%;
  padding-top: 6px;
  padding-bottom: 6px;
  white-space: normal;
}
html .api-hub-view.api-hub-view :deep(.vble-nav-link.n-button .n-button__content) {
  white-space: normal;
  overflow-wrap: anywhere;
}
html .api-hub-view.api-hub-view :deep(.page-action) {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  min-height: 44px;
  min-width: 44px;
  max-width: 100%;
  box-sizing: border-box;
  padding: 8px 12px;
  border: 1px solid #94a3b8;
  border-radius: 8px;
  background-color: #1e293b;
  background-image: none;
  color: #f8fafc !important;
  -webkit-text-fill-color: #f8fafc !important;
  font-size: 13px;
  line-height: 1.4;
  text-align: center;
  text-decoration: none;
  overflow-wrap: anywhere;
  cursor: pointer;
}
html .api-hub-view.api-hub-view :deep(.page-action:is(:hover, :focus-visible)) {
  background-color: #164e63;
  border-color: #67e8f9;
  color: #ecfeff !important;
  -webkit-text-fill-color: #ecfeff !important;
}
html .api-hub-view.api-hub-view :deep(.page-action:active) {
  background-color: #083344;
  border-color: #a5f3fc;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}
html .api-hub-view.api-hub-view :deep(.page-action:disabled),
html .api-hub-view.api-hub-view :deep(.page-action[aria-disabled="true"]) {
  cursor: wait;
}
html .api-hub-view.api-hub-view :deep(.page-field) {
  display: block;
  width: 100%;
  min-width: 0;
  min-height: 44px;
  box-sizing: border-box;
  padding: 8px 12px;
  border: 1px solid #94a3b8 !important;
  border-radius: 8px;
  background-color: #0f172a !important;
  color: #f8fafc !important;
  -webkit-text-fill-color: #f8fafc !important;
  font-size: 14px;
  color-scheme: dark;
}
html .api-hub-view.api-hub-view :deep(.page-field:hover) {
  border-color: #e2e8f0 !important;
}
html .api-hub-view.api-hub-view :deep(.page-field::placeholder) {
  color: #cbd5e1 !important;
  -webkit-text-fill-color: #cbd5e1 !important;
  opacity: 1 !important;
}
html .api-hub-view.api-hub-view .page-text,
html .api-hub-view.api-hub-view .page-empty {
  color: #e2e8f0 !important;
  -webkit-text-fill-color: #e2e8f0 !important;
  overflow-wrap: anywhere;
}
html .api-hub-view.api-hub-view .page-toolbar,
html .api-hub-view.api-hub-view .page-directory {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  min-width: 0;
}
html .api-hub-view.api-hub-view .page-section {
  scroll-margin-top: 112px;
  min-width: 0;
  overflow-wrap: anywhere;
}
html .api-hub-view.api-hub-view .page-empty {
  padding: 16px;
  border: 1px dashed #94a3b8;
  border-radius: 12px;
  line-height: 1.6;
}
html .api-hub-view.api-hub-view .page-copy-status:empty {
  position: absolute;
  width: 0;
  height: 0;
  margin: 0 !important;
  padding: 0;
  overflow: hidden;
}
html .api-hub-view.api-hub-view :deep(.vble-nav-link.n-button:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-action:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-field:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-section:focus-visible),
html .api-hub-view.api-hub-view :deep([data-city-btn]:focus-visible),
html .api-hub-view.api-hub-view :deep(.api-source-link:focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 3px !important;
}
@media (prefers-color-scheme: light) {
  html .api-hub-view.api-hub-view :deep(.page-action) {
    background-color: #ffffff;
    border-color: #475569;
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .api-hub-view.api-hub-view :deep(.page-action:is(:hover, :focus-visible)) {
    background-color: #cffafe;
    border-color: #155e75;
    color: #164e63 !important;
    -webkit-text-fill-color: #164e63 !important;
  }
  html .api-hub-view.api-hub-view :deep(.page-action:active) {
    background-color: #bae6fd;
    border-color: #0c4a6e;
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .api-hub-view.api-hub-view :deep(.page-field) {
    border-color: #475569 !important;
    background-color: #ffffff !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    color-scheme: light;
  }
  html .api-hub-view.api-hub-view :deep(.page-field:hover) {
    border-color: #1e293b !important;
  }
  html .api-hub-view.api-hub-view :deep(.page-field::placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1 !important;
  }
  html .api-hub-view.api-hub-view .page-text,
  html .api-hub-view.api-hub-view .page-empty {
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .api-hub-view.api-hub-view .page-empty {
    border-color: #475569;
  }
  html .api-hub-view.api-hub-view :deep(.vble-nav-link.n-button:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-action:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-field:focus-visible),
html .api-hub-view.api-hub-view :deep(.page-section:focus-visible),
html .api-hub-view.api-hub-view :deep([data-city-btn]:focus-visible),
html .api-hub-view.api-hub-view :deep(.api-source-link:focus-visible) {
    outline-color: #1d4ed8 !important;
  }
}
@media (max-width: 639px) {
  html .api-hub-view.api-hub-view :deep(.page-field) {
    font-size: 16px;
  }
  html .api-hub-view.api-hub-view :deep(.page-mobile-pad) {
    padding: 16px;
  }
}
@media (prefers-reduced-motion: reduce) {
  html .api-hub-view.api-hub-view, html .api-hub-view.api-hub-view :deep(*) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}

html .api-hub-view.api-hub-view [data-live-status] > div {
  min-width: 0;
}
html .api-hub-view.api-hub-view [data-city-btn] {
  min-height: 44px;
  min-width: 56px;
  padding: 8px 14px;
  background-color: #164e63;
  border-color: #67e8f9;
  color: #ecfeff !important;
  -webkit-text-fill-color: #ecfeff !important;
  font-size: 13px;
}
html .api-hub-view.api-hub-view [data-city-btn]:is(:hover, :focus-visible) {
  background-color: #155e75;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}
html .api-hub-view.api-hub-view [data-city-btn]:active {
  background-color: #083344;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}
html .api-hub-view.api-hub-view :deep(#api-hub-city-select) {
  width: auto;
  max-width: 100%;
}
html .api-hub-view.api-hub-view :deep(#api-hub-city-input) {
  width: 160px;
}
html .api-hub-view.api-hub-view :deep(.api-hourly:focus-visible) {
  outline-offset: -3px !important;
}
@media (prefers-color-scheme: light) {
  html .api-hub-view.api-hub-view [data-city-btn] {
    background-color: #0369a1;
    border-color: #0369a1;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  html .api-hub-view.api-hub-view [data-city-btn]:is(:hover, :focus-visible, :active) {
    background-color: #075985;
    border-color: #075985;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (max-width: 639px) {
  html .api-hub-view.api-hub-view .api-city-form {
    width: 100%;
  }
  html .api-hub-view.api-hub-view :deep(#api-hub-city-select) {
    width: 100%;
  }
  html .api-hub-view.api-hub-view :deep(#api-hub-city-input) {
    flex: 1 1 9rem;
    width: auto;
  }
}

@media (prefers-color-scheme: light) {
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)) {
    background-color: #e0f2fe !important;
    background-image: none !important;
  }
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :focus-visible, :active)) {
    background-color: #cffafe !important;
    background-image: none !important;
  }
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) *) {
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)) {
    background-color: #d1fae5 !important;
    background-image: none !important;
  }
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :focus-visible, :active)) {
    background-color: #a7f3d0 !important;
    background-image: none !important;
  }
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  html .api-hub-view.api-hub-view :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) *) {
    color: #064e3b !important;
    -webkit-text-fill-color: #064e3b !important;
  }
}
</style>
