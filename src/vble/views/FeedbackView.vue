<template>
  <div class="feedback-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4 min-h-[calc(100vh-120px)]">
    <!-- 顶部面包屑与标题区 -->
    <header class="header-card page-mobile-pad p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-purple-950/60 border border-blue-500/30 shadow-[0_0_30px_rgba(59,130,246,0.15)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="relative z-10">
        <nav aria-label="面包屑导航" class="flex flex-wrap items-center gap-2 text-xs text-gray-300 mb-3">
          <router-link
            to="/vble"
            class="feedback-breadcrumb-link hover:text-cyan-300 transition-colors rounded focus:outline-none focus-visible:ring-2 focus-visible:ring-cyan-400"
          >
            首页
          </router-link>
          <span aria-hidden="true">/</span>
          <span aria-current="page" class="feedback-breadcrumb-current text-cyan-300 font-medium">问题反馈</span>
        </nav>
        <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
          <span class="shrink-0" aria-hidden="true">💬</span>
          <span class="min-w-0">问题反馈</span>
        </h1>
        <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
          遇到问题或有改进建议，可以通过下面的反馈入口告诉我们。
        </p>
      </div>
    </header>

    <!-- 反馈入口列表（数组驱动，后续可在 feedbackChannels 中继续添加） -->
    <section aria-label="反馈渠道" class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div v-for="channel in feedbackChannels" :key="channel.id" class="feedback-channel min-w-0 flex flex-col gap-2">
      <a
        :href="channel.href"
        target="_blank"
        rel="noopener noreferrer"
        class="feedback-channel-card group block flex-1 p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 hover:border-cyan-400/60 hover:shadow-[0_0_25px_rgba(0,243,255,0.18)] transition-all no-underline focus:outline-none focus-visible:ring-2 focus-visible:ring-cyan-400 focus-visible:ring-offset-2 focus-visible:ring-offset-slate-900"
      >
        <div class="flex items-start gap-4">
          <div class="flex items-center justify-center w-12 h-12 rounded-xl bg-slate-800 border border-slate-700 text-cyan-300 shrink-0" aria-hidden="true">
            <svg class="w-6 h-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <circle cx="12" cy="12" r="10" />
              <path d="M12 8v4" />
              <path d="M12 16h.01" />
            </svg>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <h2 class="text-lg font-bold text-white group-hover:text-cyan-300 transition-colors break-words">{{ channel.title }}</h2>
              <span class="feedback-external-badge shrink-0 px-2 py-0.5 rounded-full bg-cyan-500/15 text-cyan-300 text-[11px] font-medium border border-cyan-500/30">外部链接</span>
            </div>
            <p class="text-xs sm:text-sm text-gray-300 mt-1.5 leading-relaxed">{{ channel.description }}</p>
            <div class="feedback-url mt-3 flex items-center gap-1.5 text-xs text-cyan-300 font-mono break-all">
              <span>{{ channel.href }}</span>
              <svg class="w-3.5 h-3.5 shrink-0" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6" />
                <polyline points="15 3 21 3 21 9" />
                <line x1="10" y1="14" x2="21" y2="3" />
              </svg>
              <span class="sr-only">（在新窗口打开）</span>
            </div>
          </div>
        </div>
      </a>
        <div class="page-toolbar">
          <button type="button" class="page-action" @click="copyPageText(channel.href, '反馈链接已复制')">复制反馈链接<span class="sr-only">：{{ channel.title }}</span></button>
        </div>
      </div>
    </section>
    <div class="feedback-copy">
      <p class="page-text text-xs page-copy-status" role="status" aria-live="polite" aria-atomic="true">{{ copyStatus }}</p>
      <div v-if="copyFallback" class="page-toolbar">
      <label for="feedback-copy-fallback" class="page-text text-xs">手动复制</label>
      <input id="feedback-copy-fallback" class="page-field" style="flex: 1 1 12rem" type="text" readonly :value="copyFallback" @focus="selectFallback" />
      </div>
    </div>

    <section aria-labelledby="feedback-comments-heading" class="p-5 sm:p-6 rounded-2xl bg-slate-900/80 border border-slate-800 space-y-3">
      <h2 id="feedback-comments-heading" class="text-lg font-bold text-white flex items-center gap-2">
        <span aria-hidden="true">💬</span>
        <span>站内评论</span>
      </h2>
      <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
        用 GitHub 账号登录后即可在这里留言。评论会保存到本仓库的 Discussions。
      </p>
      <div ref="giscusHost" id="feedback-comments" tabindex="-1" class="giscus-host page-section min-h-[120px]" :aria-busy="commentsState === 'loading'"></div>
      <div v-if="commentsState === 'error'" class="page-empty text-sm space-y-3" role="alert">
        <p>站内评论加载失败，可能是网络连接或浏览器拦截了评论组件。你可以重试，或前往 GitHub Discussions 留言。</p>
        <div class="page-toolbar">
          <button type="button" class="page-action" @click="retryComments">重新加载评论</button>
          <a href="https://github.com/mhxy13867806343/game-ffs-main/discussions" target="_blank" rel="noopener noreferrer" class="page-action">前往 GitHub Discussions<span class="sr-only">（在新窗口打开）</span></a>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { nextTick, onBeforeUnmount, onMounted, ref } from "vue"
import '@/vble/styles/core-interactions.css'

const giscusHost = ref<HTMLElement | null>(null)
const commentsState = ref<'loading' | 'loaded' | 'error'>('loading')
let commentsScript: HTMLScriptElement | null = null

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


function loadComments() {
  const host = giscusHost.value
  if (!host || disposed) return
  if (commentsScript) {
    commentsScript.onload = null
    commentsScript.onerror = null
    commentsScript = null
  }
  host.replaceChildren()
  commentsState.value = 'loading'
  const script = document.createElement("script")
  commentsScript = script
  script.src = "https://giscus.app/client.js"
  script.async = true
  script.crossOrigin = "anonymous"
  script.setAttribute("data-repo", "mhxy13867806343/game-ffs-main")
  script.setAttribute("data-repo-id", "R_kgDOVYsKvg")
  script.setAttribute("data-category", "Announcements")
  script.setAttribute("data-category-id", "DIC_kwDOVYsKvs4DNHws")
  script.setAttribute("data-mapping", "specific")
  script.setAttribute("data-term", "vble-feedback")
  script.setAttribute("data-strict", "1")
  script.setAttribute("data-reactions-enabled", "1")
  script.setAttribute("data-emit-metadata", "0")
  script.setAttribute("data-input-position", "bottom")
  script.setAttribute("data-theme", "preferred_color_scheme")
  script.setAttribute("data-lang", "zh-CN")
  script.setAttribute("data-loading", "lazy")

  script.onload = () => {
    if (disposed || commentsScript !== script) return
    commentsState.value = 'loaded'
  }
  script.onerror = () => {
    if (disposed || commentsScript !== script) return
    commentsState.value = 'error'
    host.replaceChildren()
    commentsScript = null
  }
  host.appendChild(script)
}

async function retryComments() {
  loadComments()
  await nextTick()
  if (!disposed) giscusHost.value?.focus({ preventScroll: true })
}

onMounted(loadComments)
onBeforeUnmount(() => {
  if (commentsScript) {
    commentsScript.onload = null
    commentsScript.onerror = null
    commentsScript = null
  }
})

interface FeedbackChannel {
  id: string
  title: string
  description: string
  href: string
}

// 反馈入口列表：目前只有 GitHub Issues 一个真实渠道，新渠道在此追加即可
const feedbackChannels: FeedbackChannel[] = [
  {
    id: 'github-issues',
    title: 'GitHub Issues 反馈',
    description: '前往本项目的 GitHub Issues 页面提交问题或建议。',
    href: 'https://github.com/mhxy13867806343/game-ffs-main/issues'
  }
]
</script>

<style scoped>
@media (prefers-color-scheme: light) {
  .feedback-view .header-card {
    background: linear-gradient(135deg, #eff6ff 0%, #ffffff 55%, #f5f3ff 100%) !important;
    border-color: rgba(59, 130, 246, 0.3) !important;
  }

  .feedback-view .feedback-breadcrumb-link {
    color: #334155 !important;
  }

  .feedback-view .feedback-breadcrumb-link:hover {
    color: #0e7490 !important;
  }

  .feedback-view .feedback-breadcrumb-current,
  .feedback-view .feedback-url {
    color: #0e7490 !important;
  }

  .feedback-view .feedback-external-badge {
    background-color: #ecfeff !important;
    color: #155e75 !important;
    border-color: rgba(14, 116, 144, 0.35) !important;
  }

  .feedback-view .feedback-channel-card:focus-visible {
    outline: 2px solid #0284c7;
    outline-offset: 2px;
  }
}

html .feedback-view.feedback-view :deep(.vble-nav-link.n-button) {
  min-height: 44px;
  height: auto;
  max-width: 100%;
  padding-top: 6px;
  padding-bottom: 6px;
  white-space: normal;
}
html .feedback-view.feedback-view :deep(.vble-nav-link.n-button .n-button__content) {
  white-space: normal;
  overflow-wrap: anywhere;
}
html .feedback-view.feedback-view :deep(.page-action) {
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
html .feedback-view.feedback-view :deep(.page-action:is(:hover, :focus-visible)) {
  background-color: #164e63;
  border-color: #67e8f9;
  color: #ecfeff !important;
  -webkit-text-fill-color: #ecfeff !important;
}
html .feedback-view.feedback-view :deep(.page-action:active) {
  background-color: #083344;
  border-color: #a5f3fc;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}
html .feedback-view.feedback-view :deep(.page-action:disabled),
html .feedback-view.feedback-view :deep(.page-action[aria-disabled="true"]) {
  cursor: wait;
}
html .feedback-view.feedback-view :deep(.page-field) {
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
html .feedback-view.feedback-view :deep(.page-field:hover) {
  border-color: #e2e8f0 !important;
}
html .feedback-view.feedback-view :deep(.page-field::placeholder) {
  color: #cbd5e1 !important;
  -webkit-text-fill-color: #cbd5e1 !important;
  opacity: 1 !important;
}
html .feedback-view.feedback-view .page-text,
html .feedback-view.feedback-view .page-empty {
  color: #e2e8f0 !important;
  -webkit-text-fill-color: #e2e8f0 !important;
  overflow-wrap: anywhere;
}
html .feedback-view.feedback-view .page-toolbar,
html .feedback-view.feedback-view .page-directory {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  min-width: 0;
}
html .feedback-view.feedback-view .page-section {
  scroll-margin-top: 112px;
  min-width: 0;
  overflow-wrap: anywhere;
}
html .feedback-view.feedback-view .page-empty {
  padding: 16px;
  border: 1px dashed #94a3b8;
  border-radius: 12px;
  line-height: 1.6;
}
html .feedback-view.feedback-view .page-copy-status:empty {
  position: absolute;
  width: 0;
  height: 0;
  margin: 0 !important;
  padding: 0;
  overflow: hidden;
}
html .feedback-view.feedback-view :deep(.vble-nav-link.n-button:focus-visible),
html .feedback-view.feedback-view :deep(.page-action:focus-visible),
html .feedback-view.feedback-view :deep(.page-field:focus-visible),
html .feedback-view.feedback-view :deep(.page-section:focus-visible),
html .feedback-view.feedback-view :deep(.feedback-breadcrumb-link:focus-visible),
html .feedback-view.feedback-view :deep(.feedback-channel-card:focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 3px !important;
}
@media (prefers-color-scheme: light) {
  html .feedback-view.feedback-view :deep(.page-action) {
    background-color: #ffffff;
    border-color: #475569;
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .feedback-view.feedback-view :deep(.page-action:is(:hover, :focus-visible)) {
    background-color: #cffafe;
    border-color: #155e75;
    color: #164e63 !important;
    -webkit-text-fill-color: #164e63 !important;
  }
  html .feedback-view.feedback-view :deep(.page-action:active) {
    background-color: #bae6fd;
    border-color: #0c4a6e;
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .feedback-view.feedback-view :deep(.page-field) {
    border-color: #475569 !important;
    background-color: #ffffff !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    color-scheme: light;
  }
  html .feedback-view.feedback-view :deep(.page-field:hover) {
    border-color: #1e293b !important;
  }
  html .feedback-view.feedback-view :deep(.page-field::placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1 !important;
  }
  html .feedback-view.feedback-view .page-text,
  html .feedback-view.feedback-view .page-empty {
    color: #1e293b !important;
    -webkit-text-fill-color: #1e293b !important;
  }
  html .feedback-view.feedback-view .page-empty {
    border-color: #475569;
  }
  html .feedback-view.feedback-view :deep(.vble-nav-link.n-button:focus-visible),
html .feedback-view.feedback-view :deep(.page-action:focus-visible),
html .feedback-view.feedback-view :deep(.page-field:focus-visible),
html .feedback-view.feedback-view :deep(.page-section:focus-visible),
html .feedback-view.feedback-view :deep(.feedback-breadcrumb-link:focus-visible),
html .feedback-view.feedback-view :deep(.feedback-channel-card:focus-visible) {
    outline-color: #1d4ed8 !important;
  }
}
@media (max-width: 639px) {
  html .feedback-view.feedback-view :deep(.page-field) {
    font-size: 16px;
  }
  html .feedback-view.feedback-view :deep(.page-mobile-pad) {
    padding: 16px;
  }
}
@media (prefers-reduced-motion: reduce) {
  html .feedback-view.feedback-view, html .feedback-view.feedback-view :deep(*) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}

html .feedback-view.feedback-view .feedback-copy {
  display: contents;
}
html .feedback-view.feedback-view .feedback-breadcrumb-link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 44px;
  min-height: 44px;
  padding: 0 8px;
  border-radius: 8px;
  text-decoration: underline;
  text-underline-offset: 3px;
}
html .feedback-view.feedback-view :deep(.giscus-host iframe),
html .feedback-view.feedback-view :deep(.giscus) {
  max-width: 100%;
  width: 100%;
  box-sizing: border-box;
}
html .feedback-view.feedback-view .feedback-channel-card {
  min-width: 0;
  overflow-wrap: anywhere;
}
html .feedback-view.feedback-view :deep(.feedback-channel-card:focus-visible) {
  box-shadow: none;
}
@media (prefers-color-scheme: light) {
  html .feedback-view.feedback-view .feedback-breadcrumb-link:is(:hover, :active, :focus-visible),
  html .feedback-view.feedback-view .feedback-breadcrumb-current,
  html .feedback-view.feedback-view .feedback-url,
  html .feedback-view.feedback-view .feedback-channel-card:hover h2 {
    color: #155e75 !important;
    -webkit-text-fill-color: #155e75 !important;
  }
  html .feedback-view.feedback-view .feedback-channel-card:is(:hover, :active) {
    border-color: #155e75 !important;
  }
}
@media (prefers-color-scheme: dark) {
  html .feedback-view.feedback-view .feedback-channel-card:is(:hover, :active) {
    border-color: #67e8f9;
  }
}
@media (max-width: 639px) {
  html .feedback-view.feedback-view .feedback-channel-card {
    padding: 16px;
  }
}
</style>
