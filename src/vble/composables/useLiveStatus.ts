import { computed, ref } from 'vue'
import { fetchMyIp, fetchWeather, TinyAiError, type MyIpInfo, type NormalizedWeather } from '../utils/tinyaiApi'

export const DEFAULT_WEATHER_CITY = '北京'

export const CITY_CHOICES = ['北京', '上海', '广州', '深圳', '杭州', '南京', '成都', '重庆', '武汉', '西安', '天津', '苏州', '长沙', '郑州', '青岛', '厦门', '宁波', '福州', '昆明', '哈尔滨', '沈阳', '济南', '合肥', '南昌', '贵阳', '南宁', '海口', '兰州', '香港', '澳门', '台北']

const ipInfo = ref<MyIpInfo | null>(null)
const ipLoading = ref(false)
const ipError = ref('')

const weather = ref<NormalizedWeather | null>(null)
const weatherCity = ref('')
const weatherLoading = ref(false)
const weatherError = ref('')
const weatherNote = ref('')
const manualCity = ref(false)

let started = false

/** 天气接口只支持中文城市名；IP 定位到境外或非中文城市时回退到默认城市 */
function resolveCity(ip: MyIpInfo | null): { city: string; note: string } {
  if (!ip) return { city: DEFAULT_WEATHER_CITY, note: `未能获取所在城市，已显示${DEFAULT_WEATHER_CITY}天气` }
  const isChina = /中国|china/i.test(ip.country || '')
  const city = (ip.city || '').trim()
  if (isChina && /[\u4e00-\u9fa5]/.test(city)) return { city, note: '' }
  const where = [ip.country, city].filter(Boolean).join(' · ')
  return { city: DEFAULT_WEATHER_CITY, note: `当前定位为${where || '境外'}，天气接口仅支持国内中文城市，已显示${DEFAULT_WEATHER_CITY}天气` }
}

export async function loadWeather(city: string) {
  weatherLoading.value = true
  weatherError.value = ''
  try {
    weather.value = await fetchWeather(city)
    weatherCity.value = city
  } catch (e) {
    weatherError.value = (e as Error).message || '天气加载失败'
  } finally {
    weatherLoading.value = false
  }
}

export async function chooseCity(city: string) {
  const c = city.trim()
  if (!c) return
  manualCity.value = true
  weatherNote.value = ''
  await loadWeather(c)
}

export async function refreshLiveStatus(force = false) {
  if (started && !force) return
  started = true
  ipLoading.value = true
  ipError.value = ''
  try {
    ipInfo.value = await fetchMyIp()
  } catch (e) {
    ipError.value = (e as Error).message || 'IP 信息加载失败'
    if (e instanceof TinyAiError && e.code === 401) {
      weatherError.value = ipError.value
      ipLoading.value = false
      return
    }
  } finally {
    ipLoading.value = false
  }
  if (!manualCity.value) {
    const r = resolveCity(ipInfo.value)
    weatherNote.value = r.note
    await loadWeather(r.city)
  }
}

export function useLiveStatus() {
  const locationText = computed(() => {
    const ip = ipInfo.value
    if (!ip) return ''
    return [ip.country, ip.region, ip.city].filter((v, i, arr) => v && arr.indexOf(v) === i).join(' · ')
  })
  return {
    ipInfo,
    ipLoading,
    ipError,
    locationText,
    weather,
    weatherCity,
    weatherLoading,
    weatherError,
    weatherNote,
    refreshLiveStatus,
    chooseCity
  }
}
