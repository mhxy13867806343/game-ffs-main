import { defineStore } from 'pinia'
import {
  fetchNeteaseLyric,
  fetchNeteaseSong,
  searchNetease,
  toHttps,
  type NeteaseTrack
} from '../utils/tinyaiApi'

export type LoopMode = 'list' | 'one' | 'shuffle'

export interface LyricLine {
  time: number
  text: string
}

export interface BgmPreset {
  key: string
  label: string
  keyword: string
}

/** 背景音乐预设：实测这些关键词下的纯音乐/钢琴曲大多能返回可播放地址 */
export const BGM_PRESETS: BgmPreset[] = [
  { key: 'piano', label: '🎹 钢琴曲', keyword: '钢琴曲' },
  { key: 'pure', label: '🎼 纯音乐', keyword: '纯音乐' },
  { key: 'light', label: '🍃 轻音乐', keyword: '轻音乐' },
  { key: 'bgm', label: '🎮 游戏 BGM', keyword: 'BGM' }
]

const LS_VOLUME = 'tinyai_player_volume'
const LS_LOOP = 'tinyai_player_loop'

function readNumber(key: string, fallback: number) {
  try {
    const v = localStorage.getItem(key)
    if (v == null) return fallback
    const n = Number(v)
    return Number.isFinite(n) ? n : fallback
  } catch {
    return fallback
  }
}

function parseLrc(lrc: string): LyricLine[] {
  const lines: LyricLine[] = []
  for (const raw of (lrc || '').split(/\r?\n/)) {
    const m = raw.match(/^((?:\[\d{1,2}:\d{1,2}(?:[.:]\d{1,3})?\])+)(.*)$/)
    if (!m) continue
    const text = m[2].trim()
    const tags = m[1].match(/\[(\d{1,2}):(\d{1,2})(?:[.:](\d{1,3}))?\]/g) || []
    for (const tag of tags) {
      const t = tag.match(/\[(\d{1,2}):(\d{1,2})(?:[.:](\d{1,3}))?\]/)
      if (!t) continue
      const frac = t[3] ? Number(t[3]) / (t[3].length === 3 ? 1000 : 100) : 0
      lines.push({ time: Number(t[1]) * 60 + Number(t[2]) + frac, text })
    }
  }
  return lines.filter(l => l.text).sort((a, b) => a.time - b.time)
}

export const useMusicPlayerStore = defineStore('tinyaiMusicPlayer', () => {
  const audio = typeof Audio !== 'undefined' ? new Audio() : null
  if (audio) audio.preload = 'metadata'

  const queue = ref<NeteaseTrack[]>([])
  const queueTitle = ref('播放列表')
  const currentIndex = ref(-1)
  const current = computed<NeteaseTrack | null>(() => queue.value[currentIndex.value] ?? null)

  const isPlaying = ref(false)
  const isLoading = ref(false)
  const currentTime = ref(0)
  const duration = ref(0)
  const volume = ref(Math.min(1, Math.max(0, readNumber(LS_VOLUME, 0.7))))
  const muted = ref(false)
  const loopMode = ref<LoopMode>((() => {
    try {
      const v = localStorage.getItem(LS_LOOP) as LoopMode | null
      return v === 'one' || v === 'shuffle' ? v : 'list'
    } catch {
      return 'list'
    }
  })())
  const statusMessage = ref('')
  const unplayableIds = ref<number[]>([])
  const bgmMode = ref(false)
  const floatingVisible = ref(false)
  const floatingExpanded = ref(false)

  const lyrics = ref<LyricLine[]>([])
  const lyricLoading = ref(false)
  const lyricError = ref('')

  let playToken = 0
  let retriedForCurrent = false

  if (audio) {
    audio.volume = volume.value
    audio.addEventListener('timeupdate', () => {
      currentTime.value = audio.currentTime
    })
    audio.addEventListener('durationchange', () => {
      duration.value = Number.isFinite(audio.duration) ? audio.duration : 0
    })
    audio.addEventListener('play', () => {
      isPlaying.value = true
    })
    audio.addEventListener('pause', () => {
      isPlaying.value = false
    })
    audio.addEventListener('ended', () => {
      isPlaying.value = false
      if (loopMode.value === 'one') {
        audio.currentTime = 0
        void audio.play().catch(() => {})
      } else {
        void next(true)
      }
    })
    audio.addEventListener('error', () => {
      // 播放地址过期或加载失败：重新解析一次，仍失败则跳到下一首
      if (!current.value) return
      if (!retriedForCurrent) {
        retriedForCurrent = true
        void playIndex(currentIndex.value, { isRetry: true })
      } else {
        statusMessage.value = `「${current.value.name}」音频加载失败，已跳到下一首`
        void skipToNextPlayable()
      }
    })
  }

  watch(volume, v => {
    if (audio) audio.volume = v
    try {
      localStorage.setItem(LS_VOLUME, String(v))
    } catch {}
  })
  watch(loopMode, v => {
    try {
      localStorage.setItem(LS_LOOP, v)
    } catch {}
  })

  async function loadLyrics(id: number) {
    lyricLoading.value = true
    lyricError.value = ''
    lyrics.value = []
    try {
      const d = await fetchNeteaseLyric(id)
      if (current.value?.id !== id) return
      lyrics.value = parseLrc(d.lyric || '')
      if (!lyrics.value.length) lyricError.value = '暂无歌词'
    } catch (e) {
      if (current.value?.id === id) lyricError.value = (e as Error).message || '歌词加载失败'
    } finally {
      if (current.value?.id === id) lyricLoading.value = false
    }
  }

  const activeLyricIndex = computed(() => {
    const t = currentTime.value
    let idx = -1
    for (let i = 0; i < lyrics.value.length; i++) {
      if (lyrics.value[i].time <= t + 0.2) idx = i
      else break
    }
    return idx
  })

  function setQueue(tracks: NeteaseTrack[], title = '播放列表') {
    queue.value = tracks.map(t => ({ ...t, cover: toHttps(t.cover) }))
    queueTitle.value = title
  }

  /** 播放队列中的第 index 首；无法播放时自动向后寻找可播放的歌曲 */
  async function playIndex(index: number, opts: { isRetry?: boolean; skipped?: number } = {}) {
    if (!audio || !queue.value.length) return
    const len = queue.value.length
    const idx = ((index % len) + len) % len
    const track = queue.value[idx]
    const token = ++playToken
    if (!opts.isRetry) retriedForCurrent = false
    currentIndex.value = idx
    isLoading.value = true
    floatingVisible.value = true
    if (!opts.isRetry && !opts.skipped) statusMessage.value = ''
    if (!opts.skipped) void loadLyrics(track.id)

    try {
      const detail = await fetchNeteaseSong(track.id)
      if (token !== playToken) return
      if (detail.cover && !track.cover) track.cover = detail.cover
      if (!detail.url) {
        if (!unplayableIds.value.includes(track.id)) unplayableIds.value.push(track.id)
        const skipped = (opts.skipped ?? 0) + 1
        statusMessage.value = `「${track.name}」暂无可用播放地址（可能受版权或会员限制），已自动跳过`
        if (skipped >= Math.min(len, 15)) {
          statusMessage.value = `连续 ${skipped} 首暂无可用播放地址，请换一个列表或试试背景音乐`
          isLoading.value = false
          audio.pause()
          return
        }
        await playIndex(idx + 1, { skipped })
        return
      }
      audio.src = detail.url
      await audio.play()
      if (token !== playToken) return
      isLoading.value = false
    } catch (e) {
      if (token !== playToken) return
      isLoading.value = false
      const err = e as Error
      if (err?.name === 'NotAllowedError') {
        statusMessage.value = '浏览器阻止了自动播放，请点击播放按钮开始播放'
      } else {
        statusMessage.value = `播放失败：${err?.message || '未知错误'}`
      }
    }
  }

  async function skipToNextPlayable() {
    if (!queue.value.length) return
    await playIndex(currentIndex.value + 1, { skipped: 1 })
  }

  /** 用一个列表替换队列并从指定位置开始播放 */
  async function playList(tracks: NeteaseTrack[], startIndex = 0, title = '播放列表', asBgm = false) {
    if (!tracks.length) return
    setQueue(tracks, title)
    bgmMode.value = asBgm
    await playIndex(startIndex)
  }

  /** 点击单曲：若不在队列中则追加到队列并播放 */
  async function playTrack(track: NeteaseTrack) {
    const i = queue.value.findIndex(t => t.id === track.id)
    bgmMode.value = false
    if (i >= 0) {
      await playIndex(i)
    } else {
      queue.value = [...queue.value, { ...track, cover: toHttps(track.cover) }]
      if (queue.value.length === 1) queueTitle.value = '播放列表'
      await playIndex(queue.value.length - 1)
    }
  }

  function togglePlay() {
    if (!audio) return
    if (!current.value) {
      if (queue.value.length) void playIndex(0)
      else void startBgm()
      return
    }
    if (audio.paused) {
      if (!audio.src) void playIndex(currentIndex.value)
      else void audio.play().catch(() => {})
    } else {
      audio.pause()
    }
  }

  async function next(auto = false) {
    if (!queue.value.length) return
    if (loopMode.value === 'shuffle' && queue.value.length > 1) {
      let r = currentIndex.value
      while (r === currentIndex.value) r = Math.floor(Math.random() * queue.value.length)
      await playIndex(r)
      return
    }
    if (auto && loopMode.value === 'list' && currentIndex.value === queue.value.length - 1) {
      // 列表循环回到第一首
    }
    await playIndex(currentIndex.value + 1)
  }

  async function prev() {
    if (!queue.value.length) return
    if (audio && audio.currentTime > 3) {
      audio.currentTime = 0
      return
    }
    await playIndex(currentIndex.value - 1)
  }

  function seek(time: number) {
    if (!audio || !Number.isFinite(time)) return
    audio.currentTime = Math.max(0, Math.min(time, duration.value || time))
    currentTime.value = audio.currentTime
  }

  function cycleLoopMode() {
    loopMode.value = loopMode.value === 'list' ? 'one' : loopMode.value === 'one' ? 'shuffle' : 'list'
  }

  function toggleMute() {
    muted.value = !muted.value
    if (audio) audio.muted = muted.value
  }

  const bgmLoading = ref(false)

  /** 一键背景音乐：搜索纯音乐/钢琴曲并开始播放 */
  async function startBgm(presetKey = 'piano') {
    const preset = BGM_PRESETS.find(p => p.key === presetKey) || BGM_PRESETS[0]
    bgmLoading.value = true
    statusMessage.value = ''
    try {
      const res = await searchNetease(preset.keyword, 30)
      const list = res.list || []
      if (!list.length) {
        statusMessage.value = '没有找到背景音乐，请稍后再试'
        return
      }
      await playList(list, 0, `背景音乐 · ${preset.label.replace(/^\S+\s/, '')}`, true)
    } catch (e) {
      statusMessage.value = `背景音乐加载失败：${(e as Error).message}`
    } finally {
      bgmLoading.value = false
    }
  }

  function removeFromQueue(index: number) {
    if (index < 0 || index >= queue.value.length) return
    const wasCurrent = index === currentIndex.value
    queue.value = queue.value.filter((_, i) => i !== index)
    if (index < currentIndex.value) currentIndex.value--
    if (wasCurrent) {
      if (!queue.value.length) {
        audio?.pause()
        if (audio) audio.src = ''
        currentIndex.value = -1
      } else {
        void playIndex(Math.min(index, queue.value.length - 1))
      }
    }
  }

  return {
    queue,
    queueTitle,
    currentIndex,
    current,
    isPlaying,
    isLoading,
    currentTime,
    duration,
    volume,
    muted,
    loopMode,
    statusMessage,
    unplayableIds,
    bgmMode,
    bgmLoading,
    floatingVisible,
    floatingExpanded,
    lyrics,
    lyricLoading,
    lyricError,
    activeLyricIndex,
    setQueue,
    playIndex,
    playList,
    playTrack,
    togglePlay,
    next,
    prev,
    seek,
    cycleLoopMode,
    toggleMute,
    startBgm,
    removeFromQueue
  }
})
