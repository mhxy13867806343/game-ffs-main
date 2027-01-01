<template>
  <section class="music-panel grid grid-cols-1 lg:grid-cols-12 gap-4" data-music-panel aria-label="在线音乐播放器">
    <!-- 左侧：正在播放 + 控制 + 歌词 -->
    <div class="lg:col-span-5 space-y-4">
      <div class="p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-4">
        <div class="flex items-center gap-4">
          <div class="w-24 h-24 sm:w-28 sm:h-28 rounded-2xl overflow-hidden bg-slate-800 border border-white/10 flex items-center justify-center flex-shrink-0 shadow-xl">
            <img
              v-if="player.current?.cover"
              :src="player.current.cover"
              :alt="player.current?.name ? `${player.current.name} 专辑封面` : '专辑封面'"
              class="w-full h-full object-cover"
              :class="{ 'animate-spin-slow': player.isPlaying }"
              referrerpolicy="no-referrer"
            />
            <span v-else class="text-4xl" aria-hidden="true">🎵</span>
          </div>
          <div class="min-w-0 flex-1">
            <div class="text-[11px] text-cyan-300 font-mono mb-1">{{ player.bgmMode ? '🎼 背景音乐' : '正在播放' }}</div>
            <h3 class="text-lg font-extrabold text-white truncate" data-now-playing-title>{{ player.current?.name || '选择一首歌开始播放' }}</h3>
            <div class="text-xs text-gray-300 truncate mt-0.5">{{ player.current?.singer || '网易云音乐 · 由 TinyAI 接口提供' }}</div>
            <div v-if="player.current?.album" class="text-[11px] text-gray-400 truncate mt-0.5">专辑：{{ player.current.album }}</div>
            <div class="text-[11px] text-gray-400 mt-1">列表：{{ player.queueTitle }}（{{ player.queue.length }} 首）</div>
          </div>
        </div>

        <div
          v-if="player.statusMessage"
          role="status"
          aria-live="polite"
          class="text-xs text-amber-300 bg-amber-500/10 border border-amber-500/25 rounded-lg px-3 py-2 leading-relaxed"
          data-player-status
        >
          {{ player.statusMessage }}
        </div>

        <!-- 进度条 -->
        <div class="flex items-center gap-2 text-[11px] text-gray-400 font-mono">
          <span class="w-9 text-right">{{ fmt(player.currentTime) }}</span>
          <input
            id="music-player-seek"
            name="music-player-seek"
            type="range"
            min="0"
            :max="player.duration || 0"
            step="0.1"
            :value="player.currentTime"
            class="music-range flex-1 accent-cyan-400 cursor-pointer"
            aria-label="播放进度"
            data-player-seek
            @input="onSeek"
          />
          <span class="w-9">{{ fmt(player.duration) }}</span>
        </div>

        <!-- 控制按钮 -->
        <div class="flex items-center justify-between gap-2 flex-wrap">
          <button type="button" class="pbtn" :title="loopTitle" data-player-loop :aria-label="loopTitle" @click="player.cycleLoopMode()">
            <span aria-hidden="true">{{ loopIcon }}</span> <span class="text-[10px] ml-1 hidden sm:inline">{{ loopTitle }}</span>
          </button>
          <div class="flex items-center gap-2">
            <button type="button" class="pbtn" title="上一首" data-player-prev aria-label="上一首" @click="player.prev()"><span aria-hidden="true">⏮</span></button>
            <button type="button" class="pbtn pbtn-main" :title="player.isPlaying ? '暂停' : '播放'" data-player-toggle :aria-label="player.isPlaying ? '暂停' : '播放'" @click="player.togglePlay()">
              <span v-if="player.isLoading" class="inline-block animate-spin" aria-hidden="true">◌</span>
              <span v-else aria-hidden="true">{{ player.isPlaying ? '⏸' : '▶' }}</span>
            </button>
            <button type="button" class="pbtn" title="下一首" data-player-next aria-label="下一首" @click="player.next()"><span aria-hidden="true">⏭</span></button>
          </div>
          <div class="flex items-center gap-1.5">
            <button type="button" class="pbtn" :title="player.muted ? '取消静音' : '静音'" :aria-label="player.muted ? '取消静音' : '静音'" :aria-pressed="player.muted" @click="player.toggleMute()"><span aria-hidden="true">{{ player.muted ? '🔇' : '🔊' }}</span></button>
            <input
              id="music-player-volume"
              name="music-player-volume"
              type="range"
              min="0"
              max="1"
              step="0.01"
              :value="player.volume"
              class="music-range w-20 accent-cyan-400 cursor-pointer"
              aria-label="音量"
              data-player-volume
              @input="onVolume"
            />
          </div>
        </div>

        <!-- 背景音乐 -->
        <div class="pt-3 border-t border-slate-800/80 space-y-2">
          <div class="flex items-center justify-between gap-2">
            <div class="text-xs font-bold text-emerald-300"><span aria-hidden="true">🎼 </span>背景音乐（BGM）</div>
            <span class="text-[10px] text-gray-400">切换页面时持续播放</span>
          </div>
          <div class="flex flex-wrap gap-1.5">
            <button
              type="button"
              v-for="p in BGM_PRESETS"
              :key="p.key"
              class="music-focus text-[11px] px-2.5 py-1 rounded-full border cursor-pointer transition-colors"
              :class="player.bgmMode && player.queueTitle.includes(p.label.replace(/^\S+\s/, ''))
                ? 'bg-emerald-500/20 border-emerald-400/60 text-emerald-200'
                : 'bg-slate-800/80 border-slate-700 text-gray-300 hover:border-emerald-400/60'"
              :disabled="player.bgmLoading"
              :data-bgm-preset="p.key"
              :aria-pressed="player.bgmMode && player.queueTitle.includes(p.label.replace(/^\S+\s/, ''))"
              @click="player.startBgm(p.key)"
            >
              {{ p.label }}
            </button>
          </div>
        </div>
      </div>

      <!-- 歌词 -->
      <div class="p-4 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg">
        <div class="flex items-center justify-between mb-2">
          <h3 class="text-sm font-bold text-white flex items-center gap-1.5"><span aria-hidden="true">📜</span> 歌词</h3>
          <span v-if="player.lyricLoading" role="status" aria-live="polite" class="text-[11px] text-gray-400">加载中…</span>
        </div>
        <div ref="lyricBox" class="lyric-box h-56 overflow-y-auto pr-1 space-y-1.5 text-center" data-lyric-box>
          <div v-if="!player.current" class="text-xs text-gray-400 pt-20">播放歌曲后显示歌词</div>
          <div v-else-if="player.lyricError" role="status" aria-live="polite" class="text-xs text-gray-400 pt-20">{{ player.lyricError }}</div>
          <p
            v-for="(line, i) in player.lyrics"
            :key="i"
            class="music-focus text-xs sm:text-sm leading-relaxed transition-colors cursor-pointer rounded px-1 py-0.5"
            :class="i === player.activeLyricIndex ? 'text-cyan-300 font-bold text-sm sm:text-base' : 'text-gray-400 hover:text-gray-200'"
            :data-lyric-active="i === player.activeLyricIndex ? 'true' : undefined"
            @click="player.seek(line.time)"
            role="button"
            tabindex="0"
            :aria-current="i === player.activeLyricIndex ? 'true' : undefined"
            @keydown.enter.self.prevent="player.seek(line.time)"
            @keydown.space.self.prevent
            @keyup.space.self.prevent="player.seek(line.time)"
          >
            {{ line.text }}
          </p>
        </div>
      </div>
    </div>

    <!-- 右侧：搜索 / 排行榜 / 歌单 / 队列 -->
    <div class="lg:col-span-7 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <div class="flex flex-wrap gap-1.5" role="tablist" aria-label="音乐播放器分类" @keydown="onTabKeydown">
        <button
          v-for="t in tabs"
          :id="`music-tab-${t.key}`"
          :key="t.key"
          ref="tabButtonRefs"
          type="button"
          role="tab"
          class="music-focus text-xs px-3 py-1.5 rounded-lg border cursor-pointer transition-colors font-semibold"
          :class="tab === t.key ? 'bg-cyan-500/20 border-cyan-400/60 text-cyan-200' : 'bg-slate-800/60 border-slate-700 text-gray-300 hover:border-cyan-500/40'"
          :data-music-tab="t.key"
          :aria-selected="tab === t.key"
          :aria-controls="`music-tabpanel-${t.key}`"
          :tabindex="tab === t.key ? 0 : -1"
          @click="switchTab(t.key)"
        >
          {{ t.label }}
        </button>
      </div>

      <!-- 搜索 -->
      <div
        v-if="tab === 'search'"
        id="music-tabpanel-search"
        role="tabpanel"
        aria-labelledby="music-tab-search"
        class="space-y-3"
      >
        <form class="flex gap-2" @submit.prevent="doSearch()">
          <input
            id="music-player-search"
            name="music-player-search"
            aria-label="搜索网易云音乐：歌名、歌手"
            v-model="keyword"
            type="search"
            placeholder="搜索网易云音乐：歌名、歌手…"
            class="music-focus flex-1 min-w-0 px-3 py-2 rounded-lg bg-slate-900/80 border border-slate-700 text-sm text-white placeholder-gray-400 outline-none focus:border-cyan-400"
            data-music-search-input
          />
          <button type="submit" class="music-focus px-4 py-2 rounded-lg bg-cyan-500/25 border border-cyan-400/50 text-cyan-200 text-sm font-bold cursor-pointer hover:bg-cyan-500/35" data-music-search-btn>
            {{ searchLoading ? '搜索中…' : '搜索' }}
          </button>
        </form>
        <div class="flex flex-wrap gap-1.5">
          <button
            type="button"
            v-for="k in hotKeywords"
            :key="k"
            class="music-focus text-[11px] px-2.5 py-1 rounded-full bg-slate-800/80 border border-slate-700 text-gray-300 cursor-pointer hover:border-cyan-400/60"
            @click="keyword = k; doSearch()"
          >
            {{ k }}
          </button>
        </div>
        <div v-if="searchError" role="alert" class="text-xs text-rose-300">{{ searchError }}</div>
        <div v-else-if="searched && !searchResults.length && !searchLoading" role="status" aria-live="polite" class="text-xs text-gray-400">没有找到相关歌曲</div>
        <TrackList :tracks="searchResults" :loading="searchLoading" @play="onPlayFrom(searchResults, $event, '搜索结果')" />
        <div v-if="searchResults.length" class="flex items-center justify-between text-[11px] text-gray-400">
          <span>共约 {{ searchTotal }} 条结果</span>
          <div class="flex gap-2">
            <button type="button" class="music-focus px-2.5 py-1 rounded border border-slate-700 bg-slate-800/60 text-gray-300 cursor-pointer disabled:opacity-40" :disabled="searchOffset === 0 || searchLoading" @click="changePage(-1)">上一页</button>
            <button type="button" class="music-focus px-2.5 py-1 rounded border border-slate-700 bg-slate-800/60 text-gray-300 cursor-pointer disabled:opacity-40" :disabled="searchLoading || searchOffset + pageSize >= searchTotal" @click="changePage(1)">下一页</button>
          </div>
        </div>
      </div>

      <!-- 排行榜 -->
      <div
        v-else-if="tab === 'rank'"
        id="music-tabpanel-rank"
        role="tabpanel"
        aria-labelledby="music-tab-rank"
        class="space-y-3"
      >
        <div v-if="toplistError" role="alert" class="text-xs text-rose-300">{{ toplistError }}</div>
        <div v-if="!activeToplist" class="grid grid-cols-2 sm:grid-cols-3 gap-2" data-toplist-grid>
          <div v-if="toplistLoading" role="status" aria-live="polite" class="col-span-full text-xs text-gray-400">榜单加载中…</div>
          <button
            type="button"
            v-for="tl in toplists"
            :key="tl.id"
            class="music-focus flex items-center gap-2 p-2 rounded-xl bg-slate-900/70 border border-slate-800 hover:border-cyan-400/60 cursor-pointer text-left"
            @click="openToplist(tl)"
          >
            <img :src="https(tl.cover)" alt="" class="w-10 h-10 rounded-lg object-cover bg-slate-800" loading="lazy" referrerpolicy="no-referrer" />
            <div class="min-w-0">
              <div class="text-xs font-bold text-white truncate">{{ tl.name }}</div>
              <div class="text-[10px] text-gray-400 truncate">{{ tl.update_frequency }}</div>
            </div>
          </button>
        </div>
        <div v-else class="space-y-2">
          <div class="flex items-center justify-between gap-2">
            <button type="button" class="music-focus text-xs text-cyan-300 bg-transparent border-0 cursor-pointer p-1 rounded" @click="activeToplist = null">← 返回榜单列表</button>
            <div class="text-xs font-bold text-white">{{ activeToplist.name }}</div>
            <button type="button" class="music-focus text-[11px] px-2.5 py-1 rounded border border-cyan-500/40 bg-cyan-500/15 text-cyan-200 cursor-pointer" @click="player.playList(toplistSongs, 0, activeToplist.name)"><span aria-hidden="true">▶ </span>播放全部</button>
          </div>
          <TrackList :tracks="toplistSongs" :loading="toplistSongsLoading" show-rank @play="onPlayFrom(toplistSongs, $event, activeToplist!.name)" />
        </div>
      </div>

      <!-- 歌单 -->
      <div
        v-else-if="tab === 'playlist'"
        id="music-tabpanel-playlist"
        role="tabpanel"
        aria-labelledby="music-tab-playlist"
        class="space-y-3"
      >
        <form class="flex gap-2" @submit.prevent="loadPlaylist()">
          <input
            id="music-player-playlist"
            name="music-player-playlist"
            aria-label="网易云歌单 ID"
            v-model="playlistId"
            type="text"
            placeholder="输入网易云歌单 ID，例如 3778678"
            class="music-focus flex-1 min-w-0 px-3 py-2 rounded-lg bg-slate-900/80 border border-slate-700 text-sm text-white placeholder-gray-400 outline-none focus:border-cyan-400"
            data-playlist-input
          />
          <button type="submit" class="music-focus px-4 py-2 rounded-lg bg-cyan-500/25 border border-cyan-400/50 text-cyan-200 text-sm font-bold cursor-pointer" data-playlist-btn>
            {{ playlistLoading ? '解析中…' : '解析歌单' }}
          </button>
        </form>
        <div class="flex flex-wrap gap-1.5 text-[11px]">
          <span class="text-gray-400 self-center">推荐：</span>
          <button
            type="button"
            v-for="p in playlistPresets"
            :key="p.id"
            class="music-focus px-2.5 py-1 rounded-full bg-slate-800/80 border border-slate-700 text-gray-300 cursor-pointer hover:border-cyan-400/60"
            @click="playlistId = p.id; loadPlaylist()"
          >
            {{ p.name }}
          </button>
        </div>
        <div v-if="playlistError" role="alert" class="text-xs text-rose-300">{{ playlistError }}</div>
        <div v-if="playlist" class="flex items-center gap-3 p-2 rounded-xl bg-slate-900/60 border border-slate-800" data-playlist-info>
          <img :src="https(playlist.cover)" alt="" class="w-12 h-12 rounded-lg object-cover bg-slate-800" referrerpolicy="no-referrer" />
          <div class="min-w-0 flex-1">
            <div class="text-sm font-bold text-white truncate">{{ playlist.name }}</div>
            <div class="text-[11px] text-gray-400">{{ playlist.creator }} · {{ playlist.songs.length }} 首 · 播放 {{ formatCount(playlist.play_count) }}</div>
          </div>
          <button type="button" class="music-focus text-[11px] px-2.5 py-1 rounded border border-cyan-500/40 bg-cyan-500/15 text-cyan-200 cursor-pointer" @click="player.playList(playlist.songs, 0, playlist.name)"><span aria-hidden="true">▶ </span>播放全部</button>
        </div>
        <TrackList v-if="playlist" :tracks="playlist.songs" :loading="playlistLoading" show-rank @play="onPlayFrom(playlist!.songs, $event, playlist!.name)" />
      </div>

      <!-- 播放队列 -->
      <div
        v-else
        id="music-tabpanel-queue"
        role="tabpanel"
        aria-labelledby="music-tab-queue"
        class="space-y-2"
      >
        <div class="flex items-center justify-between text-xs text-gray-400">
          <span>{{ player.queueTitle }} · {{ player.queue.length }} 首</span>
        </div>
        <div v-if="!player.queue.length" class="text-xs text-gray-400 py-6 text-center">播放队列为空，去搜索或选择榜单吧</div>
        <ul v-else class="divide-y divide-slate-800/70 max-h-[520px] overflow-y-auto" data-queue-list>
          <li
            v-for="(t, i) in player.queue"
            :key="t.id + '-' + i"
            class="flex items-center gap-2 py-1.5 px-1 rounded cursor-pointer hover:bg-slate-800/50"
            :class="{ 'bg-cyan-500/10': i === player.currentIndex }"
            @click="player.playIndex(i)"
            :aria-current="i === player.currentIndex ? 'true' : undefined"
          >
            <span class="w-6 text-center text-[11px] font-mono" :class="i === player.currentIndex ? 'text-cyan-300' : 'text-gray-400'" aria-hidden="true">
              {{ i === player.currentIndex && player.isPlaying ? '🔊' : i + 1 }}
            </span>
            <div class="music-focus min-w-0 flex-1 rounded" role="button" tabindex="0"
                @keydown.enter.self.prevent="player.playIndex(i)"
                @keydown.space.self.prevent
                @keyup.space.self.prevent="player.playIndex(i)">
              <div class="text-xs truncate" :class="i === player.currentIndex ? 'text-cyan-200 font-bold' : 'text-gray-200'">
                {{ t.name }}
                <span v-if="player.unplayableIds.includes(t.id)" class="ml-1 text-[10px] text-amber-400">（暂无播放地址）</span>
              </div>
              <div class="text-[10px] text-gray-400 truncate">{{ t.singer }}</div>
            </div>
            <span class="text-[10px] text-gray-400 font-mono">{{ fmt((t.duration || 0) / 1000) }}</span>
            <button type="button" class="music-queue-remove music-focus text-gray-400 hover:text-rose-300 bg-transparent border-0 cursor-pointer text-xs rounded inline-flex items-center justify-center" title="从队列移除" :aria-label="'从队列移除：' + t.name" @click.stop="player.removeFromQueue(i)"><span aria-hidden="true">✕</span></button>
          </li>
        </ul>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import { defineComponent, h, nextTick, onMounted, ref, watch, computed, type PropType } from 'vue'
import { useMusicPlayerStore, BGM_PRESETS } from '@/vble/stores/musicPlayerStore'
import {
  fetchNeteasePlaylist,
  fetchNeteaseToplist,
  fetchNeteaseToplists,
  searchNetease,
  toHttps,
  type NeteaseTrack,
  type NeteaseToplist
} from '@/vble/utils/tinyaiApi'

const player = useMusicPlayerStore()

type TabKey = 'search' | 'rank' | 'playlist' | 'queue'
const tabs: Array<{ key: TabKey; label: string }> = [
  { key: 'search', label: '🔍 搜索' },
  { key: 'rank', label: '🏆 排行榜' },
  { key: 'playlist', label: '📃 歌单解析' },
  { key: 'queue', label: '📑 播放队列' }
]
const tab = ref<TabKey>('search')
const tabButtonRefs = ref<HTMLButtonElement[]>([])

const hotKeywords = ['钢琴曲', '纯音乐', '周杰伦', '轻音乐', '古风', '电音']
const playlistPresets = [
  { id: '3778678', name: '热歌榜' },
  { id: '19723756', name: '飙升榜' },
  { id: '3779629', name: '新歌榜' }
]

const prefersReducedMotion = () =>
  typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

function https(u?: string) {
  return toHttps(u)
}
function fmt(sec: number) {
  if (!Number.isFinite(sec) || sec <= 0) return '0:00'
  const m = Math.floor(sec / 60)
  const s = Math.floor(sec % 60)
  return `${m}:${String(s).padStart(2, '0')}`
}
function formatCount(n: number) {
  if (!n) return '0'
  return n >= 100000000 ? (n / 100000000).toFixed(1) + ' 亿' : n >= 10000 ? (n / 10000).toFixed(1) + ' 万' : String(n)
}

const loopIcon = computed(() => (player.loopMode === 'one' ? '🔂' : player.loopMode === 'shuffle' ? '🔀' : '🔁'))
const loopTitle = computed(() => (player.loopMode === 'one' ? '单曲循环' : player.loopMode === 'shuffle' ? '随机播放' : '列表循环'))

function onSeek(e: Event) {
  player.seek(Number((e.target as HTMLInputElement).value))
}
function onVolume(e: Event) {
  player.volume = Number((e.target as HTMLInputElement).value)
}

function onPlayFrom(list: NeteaseTrack[], index: number, title: string) {
  void player.playList(list, index, title)
}

/* 搜索 */
const keyword = ref('钢琴曲')
const pageSize = 20
const searchOffset = ref(0)
const searchResults = ref<NeteaseTrack[]>([])
const searchTotal = ref(0)
const searchLoading = ref(false)
const searchError = ref('')
const searched = ref(false)

async function doSearch(keepOffset = false) {
  const kw = keyword.value.trim()
  if (!kw) return
  if (!keepOffset) searchOffset.value = 0
  searchLoading.value = true
  searchError.value = ''
  try {
    const r = await searchNetease(kw, pageSize, searchOffset.value)
    searchResults.value = r.list || []
    searchTotal.value = r.total || searchResults.value.length
    searched.value = true
  } catch (e) {
    searchError.value = (e as Error).message || '搜索失败'
  } finally {
    searchLoading.value = false
  }
}
function changePage(dir: number) {
  searchOffset.value = Math.max(0, searchOffset.value + dir * pageSize)
  void doSearch(true)
}

/* 排行榜 */
const toplists = ref<NeteaseToplist[]>([])
const toplistLoading = ref(false)
const toplistError = ref('')
const activeToplist = ref<NeteaseToplist | null>(null)
const toplistSongs = ref<NeteaseTrack[]>([])
const toplistSongsLoading = ref(false)

async function loadToplists() {
  if (toplists.value.length || toplistLoading.value) return
  toplistLoading.value = true
  toplistError.value = ''
  try {
    toplists.value = await fetchNeteaseToplists()
  } catch (e) {
    toplistError.value = (e as Error).message || '榜单加载失败'
  } finally {
    toplistLoading.value = false
  }
}
async function openToplist(tl: NeteaseToplist) {
  activeToplist.value = tl
  toplistSongs.value = []
  toplistSongsLoading.value = true
  try {
    const r = await fetchNeteaseToplist(tl.id)
    toplistSongs.value = r.songs || []
  } catch (e) {
    toplistError.value = (e as Error).message || '榜单歌曲加载失败'
  } finally {
    toplistSongsLoading.value = false
  }
}

/* 歌单 */
const playlistId = ref('3778678')
const playlist = ref<Awaited<ReturnType<typeof fetchNeteasePlaylist>> | null>(null)
const playlistLoading = ref(false)
const playlistError = ref('')

async function loadPlaylist() {
  const raw = playlistId.value.trim()
  const m = raw.match(/(?:id=)?(\d{3,})/)
  const id = m ? m[1] : raw
  if (!id) return
  playlistLoading.value = true
  playlistError.value = ''
  try {
    playlist.value = await fetchNeteasePlaylist(id)
  } catch (e) {
    playlist.value = null
    playlistError.value = (e as Error).message || '歌单解析失败'
  } finally {
    playlistLoading.value = false
  }
}

function switchTab(k: TabKey) {
  tab.value = k
  if (k === 'rank') void loadToplists()
  if (k === 'playlist' && !playlist.value) void loadPlaylist()
}

function onTabKeydown(e: KeyboardEvent) {
  const currentIdx = tabs.findIndex(t => t.key === tab.value)
  if (currentIdx < 0) return
  let nextIdx = currentIdx
  if (e.key === 'ArrowRight') nextIdx = (currentIdx + 1) % tabs.length
  else if (e.key === 'ArrowLeft') nextIdx = (currentIdx - 1 + tabs.length) % tabs.length
  else if (e.key === 'Home') nextIdx = 0
  else if (e.key === 'End') nextIdx = tabs.length - 1
  else return
  e.preventDefault()
  switchTab(tabs[nextIdx].key)
  nextTick(() => {
    tabButtonRefs.value[nextIdx]?.focus()
  })
}

/* 歌词自动滚动 */
const lyricBox = ref<HTMLElement | null>(null)
watch(
  () => player.activeLyricIndex,
  async idx => {
    await nextTick()
    const box = lyricBox.value
    if (!box || idx < 0) return
    const el = box.querySelector('[data-lyric-active="true"]') as HTMLElement | null
    if (el) {
      box.scrollTo({
        top: el.offsetTop - box.clientHeight / 2 + el.clientHeight / 2,
        behavior: prefersReducedMotion() ? 'auto' : 'smooth'
      })
    }
  }
)

onMounted(() => {
  void doSearch()
})

/* 歌曲列表子组件 */
const TrackList = defineComponent({
  name: 'TrackList',
  props: {
    tracks: { type: Array as PropType<NeteaseTrack[]>, required: true },
    loading: { type: Boolean, default: false },
    showRank: { type: Boolean, default: false }
  },
  emits: ['play'],
  setup(props, { emit }) {
    return () => {
      if (props.loading) return h('div', { class: 'text-xs text-gray-400 py-4', role: 'status', 'aria-live': 'polite' }, '加载中…')
      if (!props.tracks.length) return null
      return h(
        'ul',
        { class: 'divide-y divide-slate-800/70 max-h-[520px] overflow-y-auto', 'data-track-list': '' },
        props.tracks.map((t, i) => {
          const isCurrent = player.current?.id === t.id
          const noUrl = player.unplayableIds.includes(t.id)
          return h(
            'li',
            {
              key: t.id,
              class: ['music-focus flex items-center gap-2.5 py-1.5 px-1.5 rounded cursor-pointer hover:bg-slate-800/50', isCurrent ? 'bg-cyan-500/10' : ''],
              'data-track-id': t.id,
              onClick: () => emit('play', i),
              role: 'button',
              tabindex: 0,
              'aria-current': isCurrent ? 'true' : undefined,
              onKeydown: (e: KeyboardEvent) => {
                if (e.target !== e.currentTarget) return
                if (e.key === 'Enter') {
                  e.preventDefault()
                  emit('play', i)
                } else if (e.key === ' ') {
                  e.preventDefault()
                }
              },
              onKeyup: (e: KeyboardEvent) => {
                if (e.target === e.currentTarget && e.key === ' ') {
                  e.preventDefault()
                  emit('play', i)
                }
              }
            },
            [
              h(
                'span',
                { class: ['w-6 text-center text-[11px] font-mono flex-shrink-0', isCurrent ? 'text-cyan-300' : 'text-gray-400'], 'aria-hidden': 'true' },
                isCurrent && player.isPlaying ? '🔊' : props.showRank ? String(i + 1) : '▶'
              ),
              t.cover
                ? h('img', { src: toHttps(t.cover), alt: '', class: 'w-9 h-9 rounded-md object-cover bg-slate-800 flex-shrink-0', loading: 'lazy', referrerpolicy: 'no-referrer' })
                : h('div', { class: 'w-9 h-9 rounded-md bg-slate-800 flex items-center justify-center text-sm flex-shrink-0', 'aria-hidden': 'true' }, '🎵'),
              h('div', { class: 'min-w-0 flex-1' }, [
                h('div', { class: ['text-xs truncate', isCurrent ? 'text-cyan-200 font-bold' : 'text-gray-100'] }, [
                  t.name,
                  noUrl ? h('span', { class: 'ml-1 text-[10px] text-amber-400' }, '（暂无播放地址）') : null
                ]),
                h('div', { class: 'text-[10px] text-gray-400 truncate' }, [t.singer, t.album ? ` · ${t.album}` : ''])
              ]),
              h('span', { class: 'text-[10px] text-gray-400 font-mono flex-shrink-0' }, fmt((t.duration || 0) / 1000))
            ]
          )
        })
      )
    }
  }
})
</script>

<style scoped>
.pbtn {
  min-width: 36px;
  height: 36px;
  padding: 0 8px;
  border-radius: 9999px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  color: #e5e7eb;
  background: rgba(30, 41, 59, 0.85);
  border: 1px solid rgba(148, 163, 184, 0.3);
  cursor: pointer;
  transition: all 0.15s ease;
}
.pbtn:hover {
  border-color: rgba(34, 211, 238, 0.65);
  color: #67e8f9;
}
.pbtn:focus-visible,
.music-focus:focus-visible,
.music-range:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.pbtn-main {
  width: 44px;
  height: 44px;
  font-size: 16px;
  background: rgba(6, 182, 212, 0.25);
  border-color: rgba(34, 211, 238, 0.65);
  color: #a5f3fc;
}
.music-queue-remove {
  min-width: 28px;
  min-height: 28px;
}
.lyric-box {
  scrollbar-width: thin;
}
.animate-spin-slow {
  animation: spin-slow 10s linear infinite;
}
@keyframes spin-slow {
  to {
    transform: rotate(360deg);
  }
}

@media (pointer: coarse) {
  .pbtn {
    min-width: 40px;
    height: 40px;
  }
  .music-queue-remove {
    min-width: 36px;
    min-height: 36px;
  }
}

@media (prefers-color-scheme: light) {
  .pbtn {
    color: #0f172a;
    background: #f1f5f9;
    border-color: rgba(15, 23, 42, 0.2);
  }
  .pbtn:hover {
    color: #0369a1;
    background: #e0f2fe;
    border-color: rgba(2, 132, 199, 0.5);
  }
  .pbtn:focus-visible,
  .music-focus:focus-visible,
  .music-range:focus-visible {
    outline-color: #0284c7;
  }
  .music-panel button.pbtn.pbtn-main {
    background: #e0f2fe;
    border-color: #0369a1;
  }
  .music-panel button.pbtn.pbtn-main:hover {
    background: #bae6fd;
    border-color: #075985;
  }
  .music-panel button.pbtn.pbtn-main,
  .music-panel button.pbtn.pbtn-main:hover,
  .music-panel button.pbtn.pbtn-main span {
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .animate-spin-slow {
    animation: none;
  }
  .pbtn {
    transition: none;
  }
}
</style>
