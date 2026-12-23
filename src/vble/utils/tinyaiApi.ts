/**
 * TinyAI (https://api.tinyaii.cn) 公共请求方法与接口封装
 *
 * 认证：请求头 Authorization: Bearer <key>
 * 密钥来源：构建时环境变量 VITE_TINYAI_API_KEY
 *   - 本地：.env.local（已被 .gitignore 忽略）
 *   - 线上：GitHub Actions Secret VITE_TINYAI_API_KEY（部署工作流构建时注入）
 * 所有接口统一使用 GET + URL 查询参数（POST JSON Body 在部分接口上不生效）。
 */

export const TINYAI_BASE_URL = 'https://api.tinyaii.cn'

export type TinyAiParams = Record<string, string | number | boolean | null | undefined>

export interface TinyAiEnvelope<T> {
  code: number
  message?: string
  data: T | null
}

export class TinyAiError extends Error {
  code: number
  constructor(message: string, code = -1) {
    super(message)
    this.name = 'TinyAiError'
    this.code = code
  }
}

function getApiKey(): string {
  const key = import.meta.env.VITE_TINYAI_API_KEY
  return typeof key === 'string' ? key.trim() : ''
}

/** 是否已配置 TinyAI 密钥（未配置时页面给出提示，而不是发起必然失败的请求） */
export function hasTinyAiKey(): boolean {
  return getApiKey().length > 0
}

/**
 * 公共请求方法：调用 TinyAI 任意 /v1 接口并返回 data 字段。
 * @param path 接口路径，如 '/v1/myip'
 * @param params 查询参数
 */
export async function callTinyAi<T = unknown>(
  path: string,
  params?: TinyAiParams,
  options?: { signal?: AbortSignal; timeoutMs?: number }
): Promise<T> {
  const key = getApiKey()
  if (!key) {
    throw new TinyAiError('未配置 TinyAI API 密钥（VITE_TINYAI_API_KEY）', 401)
  }
  const url = new URL(path.startsWith('http') ? path : TINYAI_BASE_URL + path)
  if (params) {
    for (const [k, v] of Object.entries(params)) {
      if (v !== undefined && v !== null && v !== '') url.searchParams.set(k, String(v))
    }
  }

  const controller = new AbortController()
  const timeout = setTimeout(() => controller.abort(), options?.timeoutMs ?? 20000)
  if (options?.signal) {
    options.signal.addEventListener('abort', () => controller.abort(), { once: true })
  }

  let res: Response
  try {
    res = await fetch(url.toString(), {
      method: 'GET',
      headers: { Authorization: `Bearer ${key}` },
      signal: controller.signal
    })
  } catch (e) {
    clearTimeout(timeout)
    if ((e as Error)?.name === 'AbortError') throw new TinyAiError('请求超时，请稍后重试')
    throw new TinyAiError('网络错误，无法连接 TinyAI 接口')
  }
  clearTimeout(timeout)

  let body: TinyAiEnvelope<T> | null = null
  try {
    body = (await res.json()) as TinyAiEnvelope<T>
  } catch {
    body = null
  }

  if (res.status === 401 || body?.code === 401) {
    throw new TinyAiError(body?.message || 'TinyAI API 密钥无效', 401)
  }
  if (!res.ok) {
    throw new TinyAiError(body?.message || `接口请求失败（HTTP ${res.status}）`, res.status)
  }
  if (!body) throw new TinyAiError('接口返回格式异常')
  if (body.code !== 200 || body.data == null) {
    throw new TinyAiError(body.message || `接口返回错误（code ${body.code}）`, body.code)
  }
  return body.data
}

/* ------------------------------------------------------------------ */
/* IP 与所在城市                                                        */
/* ------------------------------------------------------------------ */

export interface MyIpInfo {
  ip: string
  city: string
  region: string
  country: string
  isp: string
  org?: string
  asn?: string
  latitude?: number
  longitude?: number
  timezone?: string
}

export function fetchMyIp() {
  return callTinyAi<MyIpInfo>('/v1/myip')
}

export function fetchIpLocation(ip: string) {
  return callTinyAi<MyIpInfo>('/v1/ip', { ip })
}

/* ------------------------------------------------------------------ */
/* 天气                                                                 */
/* ------------------------------------------------------------------ */

export interface WeatherCurrent {
  temp: string
  feelsLike?: string
  weather: string
  humidity?: string
  wind?: string
  pressure?: string
  visibility?: string
  uv?: string
}

export interface WeatherDaily {
  day: string
  date: string
  dayWeather: string
  nightWeather?: string
  maxTemp: string
  minTemp: string
}

export interface WeatherHourly {
  time: string
  weather: string
  temp: string
}

export interface WeatherIndex {
  name: string
  level?: string
  value?: string
}

export interface NormalizedWeather {
  city: string
  source: 'weather3' | 'weather2'
  current: WeatherCurrent
  daily: WeatherDaily[]
  hourly: WeatherHourly[]
  indexes: WeatherIndex[]
}

interface Weather3Raw {
  city: string
  current?: Record<string, string>
  daily?: Array<Record<string, string>>
  hourly?: Array<Record<string, string>>
  indexes?: Array<Record<string, string>>
}

interface Weather2Raw {
  city: string
  current?: Record<string, string>
  forecast?: Array<{
    date: string
    avg_temp?: string
    hourly?: Array<Record<string, string>>
  }>
}

const hasChinese = (s?: string) => !!s && /[\u4e00-\u9fa5]/.test(s)

/** 天气接口偶尔返回英文天气描述，这里转成中文显示 */
const WEATHER_ZH: Record<string, string> = {
  sunny: '晴', clear: '晴', 'partly cloudy': '局部多云', cloudy: '多云', overcast: '阴',
  mist: '薄雾', fog: '雾', 'freezing fog': '冻雾', haze: '霾', smoke: '烟霾', 'smoky haze': '烟霾',
  'patchy rain possible': '可能有零星小雨', 'patchy rain nearby': '附近有零星小雨', 'patchy light drizzle': '零星小毛毛雨',
  'light drizzle': '小毛毛雨', drizzle: '毛毛雨', 'patchy light rain': '零星小雨', 'light rain': '小雨',
  'moderate rain': '中雨', 'heavy rain': '大雨', 'light rain shower': '小阵雨', 'moderate or heavy rain shower': '中到大阵雨',
  'thundery outbreaks possible': '可能有雷雨', 'patchy snow possible': '可能有零星小雪', 'light snow': '小雪',
  'moderate snow': '中雪', 'heavy snow': '大雪', 'light freezing rain': '小冻雨', 'freezing rain': '冻雨',
  'blowing snow': '吹雪', blizzard: '暴雪', sleet: '雨夹雪', 'light sleet': '小雨夹雪'
}
export function weatherToZh(text?: string): string {
  if (!text) return '--'
  if (hasChinese(text)) return text
  return WEATHER_ZH[text.trim().toLowerCase()] || text
}

/** weather3（增强版）：当前天气 + 逐时 + 3 日 + 生活指数 */
export async function fetchWeather3(city: string): Promise<NormalizedWeather> {
  const d = await callTinyAi<Weather3Raw>('/v1/weather3', { city })
  const c = d.current || {}
  const wind = [c.wind_dir ? `${c.wind_dir}风`.replace('风风', '风') : '', c.wind_speed ? `${c.wind_speed} km/h` : '']
    .filter(Boolean)
    .join(' ')
  return {
    city: d.city || city,
    source: 'weather3',
    current: {
      temp: c.temp ?? '--',
      feelsLike: c.feels_like,
      weather: weatherToZh(hasChinese(c.weather) ? c.weather : c.weather_en || c.weather),
      humidity: c.humidity,
      wind,
      pressure: c.pressure,
      visibility: c.visibility,
      uv: c.uv_level || c.uv_index
    },
    daily: (d.daily || []).map(x => ({
      day: x.day || '',
      date: x.date || '',
      dayWeather: x.day_weather ? weatherToZh(x.day_weather) : '',
      nightWeather: x.night_weather ? weatherToZh(x.night_weather) : undefined,
      maxTemp: x.max_temp ?? '',
      minTemp: x.min_temp ?? ''
    })),
    hourly: (d.hourly || []).map(x => ({ time: x.time || '', weather: x.weather ? weatherToZh(x.weather) : '', temp: x.temp ?? '' })),
    indexes: (d.indexes || []).map(x => ({ name: x.name || '', level: x.level, value: x.value }))
  }
}

/** weather2：weather3 失败时的备用数据源 */
export async function fetchWeather2(city: string): Promise<NormalizedWeather> {
  const d = await callTinyAi<Weather2Raw>('/v1/weather2', { city })
  const c = d.current || {}
  const forecast = d.forecast || []
  return {
    city: d.city || city,
    source: 'weather2',
    current: {
      temp: c.temp ?? '--',
      feelsLike: c.feels_like,
      weather: weatherToZh(c.weather),
      humidity: c.humidity,
      wind: [c.wind_dir, c.wind_speed ? `${c.wind_speed} km/h` : ''].filter(Boolean).join(' '),
      pressure: c.pressure,
      visibility: c.visibility,
      uv: c.uv_index
    },
    daily: forecast.map((f, i) => {
      const temps = (f.hourly || []).map(h => Number(h.temp)).filter(n => !Number.isNaN(n))
      return {
        day: ['今天', '明天', '后天'][i] || f.date,
        date: f.date,
        dayWeather: weatherToZh(f.hourly?.[4]?.weather || f.hourly?.[0]?.weather || ''),
        maxTemp: temps.length ? String(Math.max(...temps)) : f.avg_temp || '',
        minTemp: temps.length ? String(Math.min(...temps)) : f.avg_temp || ''
      }
    }),
    hourly: (forecast[0]?.hourly || []).map(x => ({ time: x.time || '', weather: x.weather ? weatherToZh(x.weather) : '', temp: x.temp ?? '' })),
    indexes: []
  }
}

/** 天气查询：优先 weather3，失败自动回退 weather2 */
export async function fetchWeather(city: string): Promise<NormalizedWeather> {
  try {
    return await fetchWeather3(city)
  } catch (e) {
    if (e instanceof TinyAiError && e.code === 401) throw e
    return await fetchWeather2(city)
  }
}

/* ------------------------------------------------------------------ */
/* 网易云音乐                                                           */
/* ------------------------------------------------------------------ */

export interface NeteaseTrack {
  id: number
  name: string
  singer: string
  album: string
  cover: string
  /** 毫秒 */
  duration: number
}

export interface NeteaseSearchResult {
  keyword: string
  count: number
  total: number
  list: NeteaseTrack[]
}

export interface NeteaseSongDetail extends NeteaseTrack {
  /** 可播放地址；版权/VIP 等原因无法播放时为 null */
  url: string | null
  level?: string | null
  size?: number
  note?: string
}

export interface NeteaseToplist {
  id: number
  name: string
  cover: string
  track_count: number
  update_frequency: string
}

export interface NeteaseLyric {
  id: string
  lyric: string
  translation?: string
  romaji?: string
}

export interface NeteaseComment {
  avatar?: string
  content: string
  liked?: number
  time?: number
  user?: string
}

/** 把 http:// 音频/图片地址升级为 https://，避免 HTTPS 页面的混合内容拦截 */
export function toHttps(url?: string | null): string {
  if (!url) return ''
  return url.replace(/^http:\/\//i, 'https://')
}

export function searchNetease(keyword: string, limit = 30, offset = 0) {
  return callTinyAi<NeteaseSearchResult>('/v1/netease/search', { keyword, limit, offset })
}

export async function fetchNeteaseSong(id: number | string, level?: string): Promise<NeteaseSongDetail> {
  const d = await callTinyAi<NeteaseSongDetail>('/v1/netease/song', { id, level })
  return { ...d, url: d.url ? toHttps(d.url) : null, cover: toHttps(d.cover) }
}

export async function fetchNeteaseToplists(): Promise<NeteaseToplist[]> {
  const d = await callTinyAi<{ toplists: NeteaseToplist[]; total: number }>('/v1/netease/toplist')
  return d.toplists || []
}

export function fetchNeteaseToplist(id: number | string) {
  return callTinyAi<{ id: string; name: string; songs: NeteaseTrack[]; total: number }>('/v1/netease/toplist', { id })
}

export function fetchNeteasePlaylist(id: number | string) {
  return callTinyAi<{
    id: string
    name: string
    cover: string
    creator: string
    play_count: number
    songs: NeteaseTrack[]
    total: number
  }>('/v1/netease/playlist', { id })
}

export function fetchNeteaseLyric(id: number | string) {
  return callTinyAi<NeteaseLyric>('/v1/netease/lyric', { id })
}

export function fetchNeteaseComments(id: number | string, limit = 10, offset = 0) {
  return callTinyAi<{ comments: NeteaseComment[]; hot?: NeteaseComment[] }>('/v1/netease/comments', { id, limit, offset })
}

/* ------------------------------------------------------------------ */
/* 其他实用接口                                                         */
/* ------------------------------------------------------------------ */

export interface QuoteData {
  content: string
  author: string
  source: string
  category: string
  category_name: string
}
export const fetchQuote = (type?: string) => callTinyAi<QuoteData>('/v1/quote', { type })

export interface HistoryTodayData {
  date: string
  total: number
  list: Array<{ year: number; date: string; description: string; category: string }>
}
export const fetchHistoryToday = () => callTinyAi<HistoryTodayData>('/v1/history/today')

export interface LunarData {
  solar: string
  weekday: string
  lunar: { year: number; month: string; day: string; year_gan_zhi: string; animal: string; festival: string }
}
export const fetchLunar = (date?: string) => callTinyAi<LunarData>('/v1/lunar', { date })

export interface HolidayTodayData {
  date: string
  weekday: string
  is_holiday: boolean
  is_workday: boolean
  holiday_name: string
}
export const fetchHolidayToday = (date?: string) => callTinyAi<HolidayTodayData>('/v1/holiday', { date })

export interface HolidayYearData {
  year: number
  holidays: Array<{ name: string; start: string; end: string; days: number }>
}
export const fetchHolidayYear = (year: number | string) => callTinyAi<HolidayYearData>('/v1/holiday', { year })

export interface AlmanacData {
  date: string
  week: string
  yi: string[]
  ji: string[]
  jishen: string[]
  xiongsha: string[]
  pengzu: string
  chonghe: string
  details: Record<string, string>
}
export const fetchAlmanac = (date?: string) => callTinyAi<AlmanacData>('/v1/almanac', { date })

export interface WorldTimeData {
  timezone: string
  datetime: string
  date: string
  time: string
  utc_offset: string
  weekday_cn: string
}
export const fetchWorldTime = (timezone = 'Asia/Shanghai') => callTinyAi<WorldTimeData>('/v1/time', { timezone })

export interface News60sData {
  data: {
    date: string
    day_of_week: string
    lunar_date: string
    news: string[]
    tip?: string
    image?: string
    cover?: string
    api_updated?: string
  }
}
export const fetchNews60s = () => callTinyAi<News60sData>('/v1/news/60s')

export interface BingWallpaperData {
  count: number
  images: Array<{
    title: string
    copyright: string
    description: string
    date: string
    url: string
    url_1920?: string
    url_base?: string
  }>
}
export const fetchBingWallpaper = (days = 1) => callTinyAi<BingWallpaperData>('/v1/bing/wallpaper', { days })

export interface SteamFreeData {
  count: number
  total_count: number
  games: Array<{
    appid: string
    name: string
    type: string
    header_image: string
    original_price: string
    final_price: string
    store_url: string
    developers?: string[]
    genres?: string[]
  }>
}
export const fetchSteamFree = () => callTinyAi<SteamFreeData>('/v1/steam/free')

export interface EpicFreeGame {
  title: string
  description: string
  image: string
  start_date: string
  end_date: string
  type: string
}
export interface EpicFreeData {
  current: EpicFreeGame[]
  current_count: number
  upcoming: EpicFreeGame[]
  upcoming_count: number
}
export const fetchEpicFree = () => callTinyAi<EpicFreeData>('/v1/epic/free')

export interface HotListData {
  platform: string
  name: string
  total: number
  list: Array<{ rank: number; title: string; hot: string; url: string }>
}
export const fetchHotList = (platform = 'weibo') => callTinyAi<HotListData>('/v1/hot', { platform })
