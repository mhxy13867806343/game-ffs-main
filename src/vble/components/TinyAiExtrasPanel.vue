<template>
  <section class="extras-panel p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-4" data-extras-section aria-label="实用信息扩展面板">
    <div class="flex flex-wrap gap-1.5" role="tablist" aria-label="实用信息扩展页签">
      <button
        v-for="t in tabs"
        :key="t.key"
        type="button"
        role="tab"
        :aria-selected="tab === t.key"
        :aria-pressed="tab === t.key"
        class="extras-tab-btn text-xs px-3 py-1.5 rounded-lg border cursor-pointer transition-colors font-semibold"
        :class="tab === t.key ? 'extras-tab-active bg-violet-500/20 border-violet-400/60 text-violet-200' : 'bg-slate-800/60 border-slate-700 text-slate-200 hover:border-violet-500/40'"
        :data-extra-tab="t.key"
        @click="open(t.key)"
      >
        {{ t.label }}
      </button>
    </div>

    <div v-if="state[tab].loading" role="status" aria-live="polite" class="extras-muted text-xs text-slate-300 py-6 text-center">加载中…</div>
    <div v-else-if="state[tab].error" role="alert" class="extras-error text-xs text-rose-300 py-4">
      {{ state[tab].error }}
      <button type="button" class="ml-2 text-cyan-300 bg-transparent border-0 cursor-pointer" @click="load(tab, true)">重试</button>
    </div>

    <!-- 每日一句 -->
    <div v-else-if="tab === 'quote' && quote" class="space-y-3" data-extra-quote>
      <blockquote class="text-base sm:text-lg text-white leading-relaxed font-medium">“{{ quote.content }}”</blockquote>
      <div class="text-xs text-gray-400">
        —— {{ [quote.author, quote.source].filter(Boolean).join(' · ') || '佚名' }}
        <span v-if="quote.category_name" class="ml-2 px-1.5 py-0.5 rounded bg-violet-500/15 text-violet-300 border border-violet-500/30">{{ quote.category_name }}</span>
      </div>
      <div class="flex gap-2">
        <button type="button" class="xbtn" @click="load('quote', true)">换一句</button>
        <button type="button" class="xbtn" @click="copy(quote.content)">{{ copied ? '已复制' : '复制' }}</button>
      </div>
    </div>

    <!-- 历史上的今天 -->
    <div v-else-if="tab === 'history' && history" class="space-y-2" data-extra-history>
      <div class="text-xs text-gray-400">{{ history.date }} · 共 {{ history.list.length }} 条</div>
      <ul class="space-y-1.5 max-h-[420px] overflow-y-auto pr-1">
        <li v-for="(h, i) in history.list" :key="i" class="flex gap-2 text-xs sm:text-sm text-gray-300 leading-relaxed">
          <span class="font-mono text-amber-300 whitespace-nowrap">{{ h.date || h.year }}</span>
          <span>{{ h.description }}</span>
        </li>
      </ul>
    </div>

    <!-- 农历 / 黄历 / 节假日 -->
    <div v-else-if="tab === 'calendar'" class="grid grid-cols-1 md:grid-cols-3 gap-3" data-extra-calendar>
      <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1.5">
        <div class="text-xs font-bold text-cyan-300">🌙 农历</div>
        <template v-if="lunar">
          <div class="text-lg font-bold text-white">{{ lunar.lunar.year_gan_zhi }}（{{ lunar.lunar.animal }}年）{{ lunar.lunar.month }}{{ lunar.lunar.day }}</div>
          <div class="text-xs text-gray-400">公历 {{ lunar.solar }} {{ lunar.weekday }}</div>
          <div v-if="lunar.lunar.festival" class="text-xs text-amber-300">节日：{{ lunar.lunar.festival }}</div>
        </template>
      </div>
      <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1.5">
        <div class="text-xs font-bold text-emerald-300">📅 今日节假日</div>
        <template v-if="holidayToday">
          <div class="text-lg font-bold text-white">{{ holidayToday.holiday_name || (holidayToday.is_workday ? '工作日' : '休息日') }}</div>
          <div class="text-xs text-gray-400">{{ holidayToday.date }} {{ holidayToday.weekday }} · {{ holidayToday.is_holiday ? '法定节假日' : holidayToday.is_workday ? '工作日' : '非工作日' }}</div>
        </template>
        <div v-if="holidayYear" class="pt-1 space-y-0.5">
          <div class="text-[11px] text-gray-500">{{ holidayYear.year }} 年节假日安排</div>
          <div v-for="h in holidayYear.holidays" :key="h.name" class="text-[11px] text-gray-300 flex justify-between gap-2">
            <span>{{ h.name }}</span><span class="font-mono text-gray-400">{{ h.start }}{{ h.end !== h.start ? ' ~ ' + h.end : '' }}（{{ h.days }}天）</span>
          </div>
        </div>
      </div>
      <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800 space-y-1.5">
        <div class="text-xs font-bold text-amber-300">📜 老黄历</div>
        <template v-if="almanac">
          <div class="text-xs"><span class="text-emerald-300 font-bold">宜：</span><span class="text-gray-300">{{ (almanac.yi || []).join('、') }}</span></div>
          <div class="text-xs"><span class="text-rose-300 font-bold">忌：</span><span class="text-gray-300">{{ (almanac.ji || []).join('、') }}</span></div>
          <div class="text-[11px] text-gray-400">冲煞：{{ almanac.chonghe }}</div>
          <div class="text-[11px] text-gray-400">彭祖百忌：{{ almanac.pengzu }}</div>
          <div class="text-[11px] text-gray-400">吉神：{{ (almanac.jishen || []).join('、') || '—' }}</div>
          <div class="text-[11px] text-gray-400">凶煞：{{ (almanac.xiongsha || []).join('、') || '—' }}</div>
        </template>
      </div>
    </div>

    <!-- 世界时间 -->
    <div v-else-if="tab === 'time'" class="space-y-3" data-extra-time>
      <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-2">
        <div v-for="w in worldTimes" :key="w.timezone" class="p-3 rounded-xl bg-slate-900/60 border border-slate-800">
          <div class="text-[11px] text-gray-400">{{ w.label }}</div>
          <div class="text-lg font-mono font-bold text-white">{{ w.data?.time || '--:--:--' }}</div>
          <div class="text-[10px] text-gray-500">{{ w.data?.date }} · {{ w.data?.utc_offset }}</div>
        </div>
      </div>
      <button type="button" class="xbtn" @click="load('time', true)">刷新</button>
    </div>

    <!-- 60 秒新闻 -->
    <div v-else-if="tab === 'news' && news" class="space-y-2" data-extra-news>
      <div class="text-xs text-gray-400">{{ news.data.date }} {{ news.data.day_of_week }} · 农历 {{ news.data.lunar_date }}</div>
      <ol class="space-y-1.5 list-decimal list-inside">
        <li v-for="(n, i) in news.data.news" :key="i" class="text-xs sm:text-sm text-gray-300 leading-relaxed">{{ n }}</li>
      </ol>
      <div v-if="news.data.tip" class="text-xs text-amber-200/90 pt-1">💡 {{ news.data.tip }}</div>
    </div>

    <!-- 必应壁纸 -->
    <div v-else-if="tab === 'bing' && bing" class="space-y-3" data-extra-bing>
      <div v-for="img in bing.images" :key="img.date" class="space-y-2">
        <a :href="img.url_base || img.url" target="_blank" rel="noopener noreferrer" class="block rounded-xl overflow-hidden border border-slate-800">
          <img :src="img.url_1920 || img.url" :alt="img.title" class="w-full max-h-[420px] object-cover" loading="lazy" referrerpolicy="no-referrer" />
        </a>
        <div class="text-sm font-bold text-white">{{ img.title }}</div>
        <div class="text-xs text-gray-400">{{ img.copyright || img.description }}</div>
      </div>
    </div>

    <!-- 免费游戏 -->
    <div v-else-if="tab === 'games'" class="grid grid-cols-1 md:grid-cols-2 gap-4" data-extra-games>
      <div class="space-y-2">
        <div class="text-xs font-bold text-sky-300">🎮 Steam 限时免费</div>
        <div v-if="!steam?.games?.length" class="text-xs text-gray-500">当前没有限时免费游戏</div>
        <a
          v-for="g in steam?.games || []"
          :key="g.appid"
          :href="g.store_url"
          target="_blank"
          rel="noopener noreferrer"
          class="flex gap-3 p-2 rounded-xl bg-slate-900/60 border border-slate-800 hover:border-sky-400/60 no-underline"
        >
          <img :src="g.header_image" alt="" class="w-28 h-14 object-cover rounded-lg bg-slate-800" loading="lazy" referrerpolicy="no-referrer" />
          <div class="min-w-0">
            <div class="text-sm font-bold text-white truncate">{{ g.name }}</div>
            <div class="text-[11px] text-gray-400"><span class="line-through">{{ g.original_price }}</span> → <span class="text-emerald-300 font-bold">{{ g.final_price }}</span> · {{ g.type }}</div>
          </div>
        </a>
      </div>
      <div class="space-y-2">
        <div class="text-xs font-bold text-purple-300">🕹️ Epic 限时免费</div>
        <div class="text-[11px] text-gray-500">当前免费</div>
        <div v-if="!epic?.current?.length" class="text-xs text-gray-500">暂无</div>
        <div v-for="g in epic?.current || []" :key="g.title" class="flex gap-3 p-2 rounded-xl bg-slate-900/60 border border-slate-800">
          <img :src="g.image" alt="" class="w-20 h-14 object-cover rounded-lg bg-slate-800" loading="lazy" referrerpolicy="no-referrer" />
          <div class="min-w-0">
            <div class="text-sm font-bold text-white truncate">{{ g.title }}</div>
            <div class="text-[11px] text-gray-400">截止 {{ fmtDate(g.end_date) }}</div>
          </div>
        </div>
        <div class="text-[11px] text-gray-500 pt-1">即将免费</div>
        <div v-for="g in epic?.upcoming || []" :key="g.title" class="flex gap-3 p-2 rounded-xl bg-slate-900/40 border border-slate-800/70">
          <img :src="g.image" alt="" class="w-20 h-14 object-cover rounded-lg bg-slate-800" loading="lazy" referrerpolicy="no-referrer" />
          <div class="min-w-0">
            <div class="text-sm font-bold text-gray-200 truncate">{{ g.title }}</div>
            <div class="text-[11px] text-gray-400">{{ fmtDate(g.start_date) }} 开始</div>
          </div>
        </div>
      </div>
    </div>

    <!-- 全网热榜 -->
    <div v-else-if="tab === 'hot'" class="space-y-3" data-extra-hot>
      <div class="flex flex-wrap gap-1.5">
        <button
          v-for="p in hotPlatforms"
          :key="p.key"
          type="button"
          :aria-pressed="hotPlatform === p.key"
          class="text-[11px] px-2.5 py-1 rounded-full border cursor-pointer"
          :class="hotPlatform === p.key ? 'bg-rose-500/20 border-rose-400/60 text-rose-200' : 'bg-slate-800/80 border-slate-700 text-gray-300'"
          @click="switchHot(p.key)"
        >
          {{ p.label }}
        </button>
      </div>
      <div v-if="hot" class="text-xs text-gray-400">{{ hot.name }} · {{ hot.list.length }} 条</div>
      <ol class="space-y-1 max-h-[460px] overflow-y-auto pr-1">
        <li v-for="item in hot?.list || []" :key="item.rank" class="flex items-center gap-2 text-xs sm:text-sm py-1 border-b border-slate-800/60">
          <span class="w-6 text-center font-mono font-bold" :class="item.rank <= 3 ? 'text-rose-400' : 'text-gray-500'">{{ item.rank }}</span>
          <a :href="item.url" target="_blank" rel="noopener noreferrer" class="flex-1 min-w-0 truncate text-gray-200 no-underline hover:text-cyan-300">{{ item.title }}</a>
          <span v-if="item.hot" class="text-[10px] text-gray-500 whitespace-nowrap">{{ item.hot }}</span>
        </li>
      </ol>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onBeforeUnmount, onMounted, reactive, ref } from 'vue'
import {
  fetchAlmanac,
  fetchBingWallpaper,
  fetchEpicFree,
  fetchHistoryToday,
  fetchHolidayToday,
  fetchHolidayYear,
  fetchHotList,
  fetchLunar,
  fetchNews60s,
  fetchQuote,
  fetchSteamFree,
  fetchWorldTime,
  type AlmanacData,
  type BingWallpaperData,
  type EpicFreeData,
  type HistoryTodayData,
  type HolidayTodayData,
  type HolidayYearData,
  type HotListData,
  type LunarData,
  type News60sData,
  type QuoteData,
  type SteamFreeData,
  type WorldTimeData
} from '@/vble/utils/tinyaiApi'

type TabKey = 'quote' | 'history' | 'calendar' | 'time' | 'news' | 'bing' | 'games' | 'hot'
const tabs: Array<{ key: TabKey; label: string }> = [
  { key: 'quote', label: '💬 每日一句' },
  { key: 'history', label: '📜 历史上的今天' },
  { key: 'calendar', label: '🗓️ 农历 / 黄历 / 节假日' },
  { key: 'time', label: '🕒 世界时间' },
  { key: 'news', label: '📰 60 秒新闻' },
  { key: 'bing', label: '🖼️ 必应壁纸' },
  { key: 'games', label: '🎁 Steam / Epic 免费游戏' },
  { key: 'hot', label: '🔥 全网热榜' }
]
const tab = ref<TabKey>('quote')
const state = reactive<Record<TabKey, { loading: boolean; error: string; loaded: boolean }>>({
  quote: { loading: false, error: '', loaded: false },
  history: { loading: false, error: '', loaded: false },
  calendar: { loading: false, error: '', loaded: false },
  time: { loading: false, error: '', loaded: false },
  news: { loading: false, error: '', loaded: false },
  bing: { loading: false, error: '', loaded: false },
  games: { loading: false, error: '', loaded: false },
  hot: { loading: false, error: '', loaded: false }
})

const quote = ref<QuoteData | null>(null)
const history = ref<HistoryTodayData | null>(null)
const lunar = ref<LunarData | null>(null)
const holidayToday = ref<HolidayTodayData | null>(null)
const holidayYear = ref<HolidayYearData | null>(null)
const almanac = ref<AlmanacData | null>(null)
const news = ref<News60sData | null>(null)
const bing = ref<BingWallpaperData | null>(null)
const steam = ref<SteamFreeData | null>(null)
const epic = ref<EpicFreeData | null>(null)
const hot = ref<HotListData | null>(null)
const hotPlatform = ref('weibo')
const hotPlatforms = [
  { key: 'weibo', label: '微博' },
  { key: 'zhihu', label: '知乎' },
  { key: 'bilibili', label: '哔哩哔哩' },
  { key: 'douyin', label: '抖音' },
  { key: 'baidu', label: '百度' }
]
const zones = [
  { timezone: 'Asia/Shanghai', label: '北京' },
  { timezone: 'Asia/Tokyo', label: '东京' },
  { timezone: 'Europe/London', label: '伦敦' },
  { timezone: 'Europe/Paris', label: '巴黎' },
  { timezone: 'America/New_York', label: '纽约' },
  { timezone: 'America/Los_Angeles', label: '洛杉矶' }
]
const worldTimes = ref<Array<{ timezone: string; label: string; data: WorldTimeData | null }>>(zones.map(z => ({ ...z, data: null })))
const copied = ref(false)

async function load(k: TabKey, force = false) {
  const s = state[k]
  if (s.loading || (s.loaded && !force)) return
  s.loading = true
  s.error = ''
  try {
    if (k === 'quote') quote.value = await fetchQuote()
    else if (k === 'history') history.value = await fetchHistoryToday()
    else if (k === 'calendar') {
      const year = new Date().getFullYear()
      const [a, b, c, d] = await Promise.all([fetchLunar(), fetchHolidayToday(), fetchHolidayYear(year), fetchAlmanac()])
      lunar.value = a
      holidayToday.value = b
      holidayYear.value = c
      almanac.value = d
    } else if (k === 'time') {
      const results = await Promise.all(zones.map(z => fetchWorldTime(z.timezone).catch(() => null)))
      worldTimes.value = zones.map((z, i) => ({ ...z, data: results[i] }))
    } else if (k === 'news') news.value = await fetchNews60s()
    else if (k === 'bing') bing.value = await fetchBingWallpaper(1)
    else if (k === 'games') {
      const [a, b] = await Promise.all([fetchSteamFree(), fetchEpicFree()])
      steam.value = a
      epic.value = b
    } else if (k === 'hot') hot.value = await fetchHotList(hotPlatform.value)
    s.loaded = true
  } catch (e) {
    s.error = (e as Error).message || '加载失败'
  } finally {
    s.loading = false
  }
}

function open(k: TabKey) {
  tab.value = k
  void load(k)
}

async function switchHot(p: string) {
  hotPlatform.value = p
  state.hot.loading = true
  state.hot.error = ''
  try {
    hot.value = await fetchHotList(p)
  } catch (e) {
    state.hot.error = (e as Error).message || '热榜加载失败'
  } finally {
    state.hot.loading = false
  }
}

let copyTimer: ReturnType<typeof setTimeout> | null = null

async function copy(text: string) {
  try {
    await navigator.clipboard.writeText(text)
    copied.value = true
    if (copyTimer) clearTimeout(copyTimer)
    copyTimer = setTimeout(() => {
      copied.value = false
      copyTimer = null
    }, 1500)
  } catch {}
}

function fmtDate(iso: string) {
  if (!iso) return ''
  const d = new Date(iso)
  if (Number.isNaN(d.getTime())) return iso
  return d.toLocaleString('zh-CN', { timeZone: 'Asia/Shanghai', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit' })
}

onMounted(() => {
  void load('quote')
})

onBeforeUnmount(() => {
  if (copyTimer) {
    clearTimeout(copyTimer)
    copyTimer = null
  }
})
</script>

<style scoped>
.xbtn {
  font-size: 12px;
  padding: 5px 12px;
  border-radius: 8px;
  border: 1px solid rgba(139, 92, 246, 0.5);
  background: rgba(139, 92, 246, 0.18);
  color: #ede9fe;
  cursor: pointer;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}
.xbtn:hover {
  background: rgba(139, 92, 246, 0.3);
  border-color: rgba(167, 139, 250, 0.8);
}
.extras-tab-btn:focus-visible,
.xbtn:focus-visible,
.extras-panel a:focus-visible,
.extras-panel button:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}
@media (pointer: coarse), (max-width: 640px) {
  .extras-tab-btn,
  .xbtn {
    min-height: 38px;
    padding-top: 7px;
    padding-bottom: 7px;
  }
}
@media (prefers-color-scheme: light) {
  .extras-panel {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }
  .extras-tab-btn {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
    color: #1e293b !important;
  }
  .extras-tab-btn.extras-tab-active {
    background-color: #5b21b6 !important;
    border-color: #4c1d95 !important;
    color: #ffffff !important;
  }
  .xbtn {
    background-color: #f5f3ff !important;
    border-color: #7c3aed !important;
    color: #4c1d95 !important;
  }
  .xbtn:hover {
    background-color: #ede9fe !important;
  }
  .extras-muted {
    color: #475569 !important;
  }
  .extras-error {
    color: #b91c1c !important;
  }
  .extras-tab-btn:focus-visible,
  .xbtn:focus-visible,
  .extras-panel a:focus-visible,
  .extras-panel button:focus-visible {
    outline-color: #0369a1;
  }
}
@media (prefers-reduced-motion: reduce) {
  .extras-tab-btn,
  .xbtn {
    transition: none !important;
  }
}
</style>
