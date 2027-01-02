<template>
  <div class="godot-notice-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav aria-label="面包屑导航" class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom :to="backPath" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            {{ backLabel }}
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="godot-breadcrumb-group text-sm font-bold text-teal-300">Godot 开发通知详单</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span aria-current="page" class="godot-breadcrumb-current text-sm font-mono text-amber-300 font-bold detail-breadcrumb-current">{{ notice?.title || '未知条目' }}</span>
        </span>
      </nav>
      <span class="godot-notice-badge px-2.5 py-1 rounded bg-teal-500/20 text-teal-300 text-xs font-mono font-bold border border-teal-500/40 max-w-full break-words">
        DEV NOTICE ARCHIVE
      </span>
    </div>

    <div v-if="!notice" role="status" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2">未找到指定开发通知</h1>
      <p class="text-sm text-slate-300 mb-4">该条目 ID 不在当前网页归档中，请从列表重新进入。</p>
      <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回场景页</n-button>
      </router-link>
    </div>

    <template v-else>
      <header class="godot-hero-card page-mobile-pad p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-teal-950/50 to-slate-900 border border-teal-500/40 shadow-[0_0_30px_rgba(20,184,166,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-teal-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="godot-notice-badge px-3 py-1 rounded-full text-xs font-bold bg-teal-500/20 text-teal-300 border border-teal-500/40">
              开发通知报告
            </span>
            <span class="godot-category-badge px-2.5 py-0.5 rounded bg-slate-800 text-slate-200 text-xs border border-slate-700">
              {{ categoryLabel }}
            </span>
            <span
              v-if="notice.regressionCount != null && notice.sourceCommit"
              class="godot-commit-badge px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs font-mono border border-slate-700 max-w-full break-all"
            >
              时点 {{ notice.regressionCount }} 条（{{ notice.sourceCommit }}）
            </span>
          </div>

          <h1 id="godot-notice-heading" tabindex="-1" class="page-section text-2xl sm:text-3xl font-black text-white tracking-tight flex items-start gap-3 min-w-0 leading-snug">
            <span class="shrink-0" aria-hidden="true">{{ notice.icon }}</span>
            <span class="godot-notice-title min-w-0 break-words" :class="notice.titleClass">{{ notice.title }}</span>
          </h1>

          <p class="godot-notice-summary text-sm sm:text-base text-slate-200 leading-relaxed border-l-2 border-teal-400 pl-3">
            {{ notice.summary }}
          </p>

          <p class="godot-disclaimer text-xs text-slate-300 italic leading-relaxed">
            本页仅展示仓库已收录的开发通知原文；具体坐标、解锁条件、敌人配置等细节以游戏实际实装为准。
          </p>
        <div class="page-toolbar"><button type="button" class="page-action" @click="copyNoticeLink">复制通知链接</button></div>
        <p class="page-text text-xs page-copy-status" role="status" aria-live="polite" aria-atomic="true">{{ copyStatus }}</p>
      <div v-if="copyFallback" class="page-toolbar">
      <label for="godot-copy-fallback" class="page-text text-xs">手动复制</label>
      <input id="godot-copy-fallback" class="page-field" style="flex: 1 1 12rem" type="text" readonly :value="copyFallback" @focus="selectFallback" />
      </div>
        </div>
      </header>

      <section aria-labelledby="godot-sibling-notices-heading" class="p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 id="godot-sibling-notices-heading" class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-2">
          <span aria-hidden="true">🗂️</span>
          <span>同组通知索引</span>
        </h2>
        <div class="godot-filter space-y-2" id="godot-notice-filter">
        <label for="godot-notice-search" class="page-text text-sm font-bold">搜索同组通知</label>
        <div class="page-toolbar">
          <div class="godot-search-wrap">
            <input
              id="godot-notice-search"
              ref="searchInput"
              v-model="searchQuery"
              type="search"
              class="page-field"
              placeholder="输入标题、内容或通知 ID"
              aria-controls="godot-notice-results"
              @keydown.esc="resetSearch"
            />
          </div>
          <button v-if="searchQuery" type="button" class="page-action" @click="resetSearch">重置搜索</button>
        </div>
        <p class="page-text text-xs" role="status" aria-live="polite" aria-atomic="true">显示 {{ filteredNotices.length }} / {{ siblingNotices.length }} 条通知</p>
      </div>

      <div v-if="!filteredNotices.length" class="page-empty text-sm space-y-3">
        <p>{{ siblingNotices.length ? '未找到匹配的通知，请更换关键词或重置搜索。' : '暂无同组通知。' }}</p>
        <button v-if="searchQuery" type="button" class="page-action" @click="resetSearch">重置搜索并显示全部通知</button>
      </div>
      <div id="godot-notice-results" class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          <router-link
            v-for="item in filteredNotices"
            :key="item.id"
            :to="'/vble/godot-notices/' + item.id"
            :title="item.title"
            :aria-current="item.id === notice.id ? 'page' : undefined"
            class="godot-notice-link p-3 rounded-xl border text-left transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-teal-400/80"
            :class="item.id === notice.id
              ? 'godot-notice-link--active bg-teal-950/50 border-teal-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600 hover:bg-slate-900/80'"
          >
            <div class="godot-notice-title text-xs font-bold break-words" :class="item.titleClass">
              <span aria-hidden="true">{{ item.icon }}</span> {{ item.title }}
            </div>
            <div class="godot-notice-summary text-xs text-slate-300 mt-1 leading-relaxed break-words">{{ item.summary }}</div>
          <div v-if="item.id === notice.id" class="godot-current-label page-text text-xs font-bold mt-2"><span aria-hidden="true">✓ </span>当前通知</div>
          </router-link>
        </div>
      </section>
    <nav v-if="siblingNotices.length > 1" aria-label="同组通知翻页" class="godot-pager">
      <router-link v-if="previousNotice" :to="'/vble/godot-notices/' + previousNotice.id" class="page-action" rel="prev"><span aria-hidden="true">←</span> 上一条：{{ previousNotice.title }}</router-link>
      <router-link v-if="nextNotice" :to="'/vble/godot-notices/' + nextNotice.id" class="page-action godot-pager-next" rel="next">下一条：{{ nextNotice.title }} <span aria-hidden="true">→</span></router-link>
    </nav>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import {
  getGodotNoticeById,
  getGodotNoticesByCategory,
  type GodotNoticeCategory
} from '../config/godotNoticesConfig'

const route = useRoute()
const router = useRouter()

const noticeId = computed(() => String(route.params.id || ''))
const notice = computed(() => getGodotNoticeById(noticeId.value))

const backPath = computed(() => notice.value?.listPath || '/vble/scenes')
const backLabel = computed(() => notice.value?.listLabel || '返回列表')

const categoryLabel = computed(() => {
  const map: Record<GodotNoticeCategory, string> = {
    'scene-route': '场景支路说明',
    'scene-minigame': '小游戏与场景确认',
    interaction: '交互与焦点说明'
  }
  return notice.value ? map[notice.value.category] : '开发通知'
})

const siblingNotices = computed(() => {
  if (!notice.value) return []
  return getGodotNoticesByCategory(notice.value.category)
})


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


const searchQuery = ref('')
const searchInput = ref<HTMLInputElement | null>(null)
const filteredNotices = computed(() => {
  const terms = searchQuery.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean)
  if (!terms.length) return siblingNotices.value
  return siblingNotices.value.filter(item => {
    const text = [item.title, item.summary, item.id, item.sourceCommit || ''].join(' ').toLocaleLowerCase()
    return terms.every(term => text.includes(term))
  })
})
const noticeIndex = computed(() => siblingNotices.value.findIndex(item => item.id === notice.value?.id))
const previousNotice = computed(() => noticeIndex.value > 0 ? siblingNotices.value[noticeIndex.value - 1] : undefined)
const nextNotice = computed(() => noticeIndex.value >= 0 ? siblingNotices.value[noticeIndex.value + 1] : undefined)

function resetSearch() {
  searchQuery.value = ''
  void nextTick(() => {
    if (!disposed) searchInput.value?.focus({ preventScroll: true })
  })
}

function copyNoticeLink() {
  if (!notice.value) return
  const resolved = router.resolve({ path: '/vble/godot-notices/' + notice.value.id })
  const url = new URL(resolved.href, window.location.href).href
  void copyPageText(url, '通知链接已复制')
}

watch(noticeId, () => {
  clearCopyState()
})
watch(() => notice.value?.category, () => {
  searchQuery.value = ''
})
</script>

<style scoped>
/* 390px 等窄屏：第二个分隔斜杠「/」与当前条目名称绑定为一组，避免换行时斜杠单独落在行首或长标题溢出卡片右侧 */
.detail-breadcrumb-current {
  max-width: 100%;
  min-width: 0;
}
.detail-breadcrumb-tail {
  flex: 0 1 auto;
}
/* 窄屏：第一个分隔斜杠「/」与紧随其后的面包屑分组绑定，避免斜杠单独留在行尾 */
.detail-breadcrumb-middle {
  flex: 0 1 auto;
}
.detail-breadcrumb-middle > span:last-child {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}

.godot-notice-detail-page .vble-nav-link:focus-visible {
  outline: 2px solid #2dd4bf;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .godot-notice-detail-page .godot-hero-card {
    background: linear-gradient(135deg, #f0fdfa 0%, #ffffff 55%, #f0f9ff 100%) !important;
    border-color: rgba(13, 148, 136, 0.35) !important;
  }

  .godot-notice-detail-page .godot-notice-badge {
    background-color: #ccfbf1 !important;
    color: #115e59 !important;
    border-color: rgba(13, 148, 136, 0.45) !important;
  }

  .godot-notice-detail-page .godot-category-badge {
    background-color: #f1f5f9 !important;
    color: #334155 !important;
    border-color: #cbd5e1 !important;
  }

  .godot-notice-detail-page .godot-commit-badge {
    background-color: #fef3c7 !important;
    color: #92400e !important;
    border-color: rgba(217, 119, 6, 0.4) !important;
  }

  .godot-notice-detail-page .godot-breadcrumb-group {
    color: #0f766e !important;
  }

  .godot-notice-detail-page .godot-breadcrumb-current {
    color: #92400e !important;
  }

  .godot-notice-detail-page .godot-disclaimer,
  .godot-notice-detail-page .godot-notice-summary {
    color: #334155 !important;
  }

  .godot-notice-detail-page .godot-notice-link--active {
    background-color: #ccfbf1 !important;
    border-color: #0d9488 !important;
  }

  /* 补齐 12 种通知标题色在亮色模式下的高对比度映射（含 theme-system.css 未覆盖的 orange/yellow/pink） */
  .godot-notice-detail-page .godot-notice-title.text-amber-300,
  .godot-notice-detail-page .godot-notice-title.text-yellow-300 {
    color: #92400e !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-orange-300 {
    color: #9a3412 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-cyan-300 {
    color: #155e75 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-sky-300,
  .godot-notice-detail-page .godot-notice-title.text-blue-300 {
    color: #1d4ed8 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-indigo-300 {
    color: #3730a3 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-purple-300 {
    color: #6b21a8 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-teal-300 {
    color: #115e59 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-emerald-300 {
    color: #065f46 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-rose-300,
  .godot-notice-detail-page .godot-notice-title.text-pink-300 {
    color: #9f1239 !important;
  }
}

html .godot-notice-detail-page.godot-notice-detail-page :deep(.vble-nav-link.n-button) {
  min-height: 44px;
  height: auto;
  max-width: 100%;
  padding-top: 6px;
  padding-bottom: 6px;
  white-space: normal;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.vble-nav-link.n-button .n-button__content) {
  white-space: normal;
  overflow-wrap: anywhere;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action) {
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
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:is(:hover, :focus-visible)) {
  background-color: #164e63;
  border-color: #67e8f9;
  color: #ecfeff !important;
  -webkit-text-fill-color: #ecfeff !important;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:active) {
  background-color: #083344;
  border-color: #a5f3fc;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:disabled),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action[aria-disabled="true"]) {
  cursor: wait;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field) {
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
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field:hover) {
  border-color: #e2e8f0 !important;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field::placeholder) {
  color: #cbd5e1 !important;
  -webkit-text-fill-color: #cbd5e1 !important;
  opacity: 1 !important;
}
html .godot-notice-detail-page.godot-notice-detail-page .page-text,
html .godot-notice-detail-page.godot-notice-detail-page .page-empty {
  color: #e2e8f0 !important;
  -webkit-text-fill-color: #e2e8f0 !important;
  overflow-wrap: anywhere;
}
html .godot-notice-detail-page.godot-notice-detail-page .page-toolbar,
html .godot-notice-detail-page.godot-notice-detail-page .page-directory {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  min-width: 0;
}
html .godot-notice-detail-page.godot-notice-detail-page .page-section {
  scroll-margin-top: 112px;
  min-width: 0;
  overflow-wrap: anywhere;
}
html .godot-notice-detail-page.godot-notice-detail-page .page-empty {
  padding: 16px;
  border: 1px dashed #94a3b8;
  border-radius: 12px;
  line-height: 1.6;
}
html .godot-notice-detail-page.godot-notice-detail-page .page-copy-status:empty {
  position: absolute;
  width: 0;
  height: 0;
  margin: 0 !important;
  padding: 0;
  overflow: hidden;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.vble-nav-link.n-button:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-section:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.godot-notice-link:focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 3px !important;
}
@media (prefers-color-scheme: light) {
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action) {
    background-color: #ffffff;
    border-color: #475569;
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:is(:hover, :focus-visible)) {
    background-color: #cffafe;
    border-color: #155e75;
    color: #164e63 !important;
    -webkit-text-fill-color: #164e63 !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:active) {
    background-color: #bae6fd;
    border-color: #0c4a6e;
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field) {
    border-color: #475569 !important;
    background-color: #ffffff !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    color-scheme: light;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field:hover) {
    border-color: #1e293b !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field::placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1 !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page .page-text,
  html .godot-notice-detail-page.godot-notice-detail-page .page-empty {
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page .page-empty {
    border-color: #475569;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.vble-nav-link.n-button:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-action:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-section:focus-visible),
html .godot-notice-detail-page.godot-notice-detail-page :deep(.godot-notice-link:focus-visible) {
    outline-color: #1d4ed8 !important;
  }
}
@media (max-width: 639px) {
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-field) {
    font-size: 16px;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.page-mobile-pad) {
    padding: 16px;
  }
}
@media (prefers-reduced-motion: reduce) {
  html .godot-notice-detail-page.godot-notice-detail-page, html .godot-notice-detail-page.godot-notice-detail-page :deep(*) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}

html .godot-notice-detail-page.godot-notice-detail-page .detail-breadcrumb-current {
  overflow-wrap: anywhere;
  white-space: normal;
}
html .godot-notice-detail-page.godot-notice-detail-page .godot-search-wrap {
  flex: 1 1 14rem;
  min-width: 0;
}
html .godot-notice-detail-page.godot-notice-detail-page .godot-notice-link {
  display: block;
  min-width: 0;
  min-height: 44px;
  overflow-wrap: anywhere;
}
html .godot-notice-detail-page.godot-notice-detail-page .godot-notice-link--active {
  border: 2px solid #2dd4bf !important;
}
html .godot-notice-detail-page.godot-notice-detail-page .godot-notice-link:hover {
  border-color: #2dd4bf;
}
html .godot-notice-detail-page.godot-notice-detail-page .godot-pager {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px;
  min-width: 0;
}
html .godot-notice-detail-page.godot-notice-detail-page :deep(.godot-pager-next) {
  margin-left: auto;
}
@media (prefers-color-scheme: light) {
  html .godot-notice-detail-page.godot-notice-detail-page .godot-notice-link--active {
    border-color: #0f766e !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page .godot-notice-link:hover {
    border-color: #0f766e;
  }
}
@media (max-width: 639px) {
  html .godot-notice-detail-page.godot-notice-detail-page section {
    padding: 16px;
  }
  html .godot-notice-detail-page.godot-notice-detail-page .godot-pager :deep(.page-action),
  html .godot-notice-detail-page.godot-notice-detail-page .godot-pager .page-action {
    width: 100%;
  }
}

@media (prefers-color-scheme: light) {
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)) {
    background-color: #e0f2fe !important;
    background-image: none !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :focus-visible, :active)) {
    background-color: #cffafe !important;
    background-image: none !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) *) {
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)) {
    background-color: #d1fae5 !important;
    background-image: none !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :focus-visible, :active)) {
    background-color: #a7f3d0 !important;
    background-image: none !important;
  }
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary)),
  html .godot-notice-detail-page.godot-notice-detail-page :deep(.n-button.vble-nav-link.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary) *) {
    color: #064e3b !important;
    -webkit-text-fill-color: #064e3b !important;
  }
}
</style>
