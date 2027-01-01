<template>
  <div class="feather-doc-page content-container py-8">
    <!-- Top Meta Bar -->
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6 pb-6 border-b border-[#1f2b42]">
      <div class="min-w-0">
        <div class="flex flex-wrap items-center gap-2 mb-1.5">
          <span class="feather-doc-badge px-2.5 py-0.5 rounded bg-amber-500/20 text-amber-300 border border-amber-500/30 text-xs font-bold font-mono">
            DOC v1.3 ORIGINAL SPEC
          </span>
          <span class="text-xs text-gray-400">单机 2D 横版卷轴飞行射击 · 完整策划设计书</span>
        </div>
        <h1 class="text-2xl sm:text-3xl font-black text-white">
          《裂空之羽》关卡与数值策划文档
        </h1>
      </div>

      <div class="flex flex-wrap items-center gap-3 w-full md:w-auto">
        <!-- Search filter with match count -->
        <div class="feather-doc-search-wrap relative w-full basis-full sm:basis-auto sm:w-auto sm:flex-none min-w-0">
          <input
            id="feather-doc-search"
            v-model="searchQuery"
            type="text"
            aria-label="检索裂空之羽策划文档关键词"
            placeholder="检索文档关键词 (如: 擦弹, 赤鳍巨鲸, 掉落)..."
            class="feather-doc-input min-h-[44px] md:min-h-[38px] bg-[#101726] border border-[#22314a] focus:border-amber-400 text-white placeholder-gray-400 text-xs px-3.5 py-2 pr-24 rounded-xl outline-none w-full sm:w-64 transition-colors"
            @keydown.esc="searchQuery = ''"
          />
          <div
            v-if="searchQuery.trim()"
            class="absolute right-1.5 top-1/2 -translate-y-1/2 flex items-center gap-1"
          >
            <span
              class="feather-match-pill text-[10px] font-mono px-1.5 py-0.5 rounded"
              :class="matchCount > 0 ? 'feather-match-hit bg-amber-500/20 text-amber-300' : 'feather-match-miss bg-red-500/20 text-red-400'"
            >
              {{ matchCount }} 处
            </span>
            <button
              type="button"
              aria-label="清空文档搜索关键词"
              class="feather-clear-btn min-w-[28px] min-h-[28px] inline-flex items-center justify-center text-gray-400 hover:text-white text-xs cursor-pointer bg-transparent border-0 rounded"
              @click="searchQuery = ''"
            >
              ✕
            </button>
          </div>
        </div>

        <!-- 字号排版切换 -->
        <div class="feather-size-group flex items-center bg-[#101726] border border-[#22314a] rounded-xl p-1 gap-1 text-xs" role="group" aria-label="文档字号排版切换">
          <button
            type="button"
            :aria-pressed="fontSizeLevel === 'small'"
            aria-label="紧凑排版"
            class="feather-size-btn px-2.5 py-1.5 rounded-lg text-xs transition-colors cursor-pointer"
            :class="fontSizeLevel === 'small' ? 'feather-size-btn-active bg-amber-400 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
            @click="fontSizeLevel = 'small'"
            title="紧凑排版"
          >
            A-
          </button>
          <button
            type="button"
            :aria-pressed="fontSizeLevel === 'normal'"
            aria-label="标准排版"
            class="feather-size-btn px-2.5 py-1.5 rounded-lg text-xs transition-colors cursor-pointer"
            :class="fontSizeLevel === 'normal' ? 'feather-size-btn-active bg-amber-400 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
            @click="fontSizeLevel = 'normal'"
            title="标准排版"
          >
            A
          </button>
          <button
            type="button"
            :aria-pressed="fontSizeLevel === 'large'"
            aria-label="放大排版"
            class="feather-size-btn px-2.5 py-1.5 rounded-lg text-xs transition-colors cursor-pointer"
            :class="fontSizeLevel === 'large' ? 'feather-size-btn-active bg-amber-400 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
            @click="fontSizeLevel = 'large'"
            title="放大排版"
          >
            A+
          </button>
        </div>

        <!-- 复制 Markdown 全文 -->
        <button
          type="button"
          class="feather-action-btn min-h-[44px] md:min-h-[38px] px-3 py-2 rounded-xl bg-[#141e30] hover:bg-[#1e2d48] border border-[#263753] text-gray-200 text-xs font-semibold flex items-center gap-1.5 transition-colors cursor-pointer"
          @click="copyMarkdown"
        >
          <span aria-hidden="true">📋</span>
          <span>{{ copyStatusLabel }}</span>
        </button>

        <!-- Download raw md button -->
        <a
          href="./md/关卡设计文档_裂空之羽_v1.3.md"
          download="关卡设计文档_裂空之羽_v1.3.md"
          class="feather-action-btn min-h-[44px] md:min-h-[38px] px-3.5 py-2 rounded-xl bg-[#141e30] hover:bg-[#1e2d48] border border-[#263753] text-gray-200 text-xs font-semibold flex items-center gap-1.5 transition-colors"
        >
          <span aria-hidden="true">📥</span>
          <span>下载原始 .md</span>
        </a>
      </div>
    </div>

    <!-- Screen-reader live region for search & copy status -->
    <p class="sr-only" role="status" aria-live="polite">
      {{ liveAnnouncement }}
    </p>

    <!-- 社交一键全平台分享横幅 -->
    <SocialShareBar mode="banner" />

    <!-- 移动端折叠目录抽屉 -->
    <nav aria-label="移动端文档目录" class="lg:hidden mb-6 p-4 rounded-2xl bg-[#0b101c] border border-[#1b273e] text-xs space-y-3">
      <div class="flex items-center justify-between gap-2">
        <div class="feather-accent-amber font-bold text-amber-400 flex items-center gap-1.5">
          <span aria-hidden="true">📑</span>
          <span>文档目录索引 ({{ filteredTocList.length }} 节)</span>
        </div>
        <button
          type="button"
          :aria-expanded="mobileTocOpen"
          aria-controls="feather-mobile-toc-panel"
          class="feather-toc-toggle min-h-[44px] px-3 py-1.5 rounded-lg bg-[#141e30] text-amber-300 border border-[#263753] font-mono cursor-pointer"
          @click="mobileTocOpen = !mobileTocOpen"
        >
          {{ mobileTocOpen ? '收起目录 ▲' : '展开目录 ▼' }}
        </button>
      </div>
      <div v-if="mobileTocOpen" id="feather-mobile-toc-panel" class="space-y-2 pt-2 border-t border-[#1b273e]">
        <div class="relative">
          <input
            id="feather-doc-mobile-toc-filter"
            v-model="tocFilterQuery"
            type="text"
            aria-label="过滤移动端文档目录章节"
            placeholder="过滤章节标题..."
            class="feather-doc-input min-h-[44px] w-full bg-[#101726] border border-[#22314a] focus:border-amber-400 text-white placeholder-gray-400 text-xs px-3 pr-9 py-1.5 rounded-lg outline-none"
            @keydown.esc="tocFilterQuery = ''"
          />
          <button
            v-if="tocFilterQuery"
            type="button"
            aria-label="清空目录过滤"
            class="absolute right-1 top-1/2 -translate-y-1/2 min-w-[36px] min-h-[36px] inline-flex items-center justify-center text-gray-400 hover:text-white bg-transparent border-0 cursor-pointer"
            @click="tocFilterQuery = ''"
          >
            ✕
          </button>
        </div>
        <div v-if="filteredTocList.length > 0" class="max-h-60 overflow-y-auto space-y-1">
          <button
            v-for="item in filteredTocList"
            :key="item.id"
            type="button"
            :aria-current="activeTocId === item.id ? 'location' : undefined"
            class="feather-toc-item min-h-[44px] w-full text-left flex items-center py-1.5 px-2 rounded hover:bg-white/5 transition-colors cursor-pointer"
            :class="[
              activeTocId === item.id ? 'feather-toc-item-active bg-amber-500/20 text-amber-300 font-bold' : '',
              item.level === 1 ? 'feather-toc-l1 text-amber-300 font-bold' : item.level === 2 ? 'feather-toc-l2 text-cyan-300 pl-4' : 'text-gray-400 pl-6 text-[11px]'
            ]"
            @click="scrollToTocHeading(item.id, true)"
          >
            <span class="truncate">{{ item.title }}</span>
          </button>
        </div>
        <div v-else class="py-4 text-center text-gray-400 space-y-2">
          <div>未找到匹配的目录章节</div>
          <button
            type="button"
            class="feather-accent-amber text-amber-400 hover:underline font-semibold bg-transparent border-0 cursor-pointer min-h-[44px] px-3"
            @click="tocFilterQuery = ''"
          >
            清空目录过滤
          </button>
        </div>
      </div>
    </nav>

    <!-- Layout: Sidebar TOC + Main Markdown Content -->
    <div class="grid grid-cols-1 lg:grid-cols-4 gap-8 items-start">
      <!-- Sticky Sidebar TOC -->
      <aside aria-label="文档目录索引" class="hidden lg:block lg:col-span-1 sticky top-20 max-h-[calc(100vh-100px)] overflow-y-auto p-4 rounded-2xl bg-[#0b101c] border border-[#1b273e] text-xs space-y-3">
        <div class="feather-accent-amber font-bold text-amber-400 flex items-center justify-between">
          <span class="flex items-center gap-1.5">
            <span aria-hidden="true">📑</span>
            <span>文档目录索引</span>
          </span>
          <span class="text-[10px] font-mono text-gray-400">{{ filteredTocList.length }} 节</span>
        </div>
        <div class="relative">
          <input
            id="feather-doc-sidebar-toc-filter"
            v-model="tocFilterQuery"
            type="text"
            aria-label="检索侧边栏文档目录章节"
            placeholder="检索目录章节..."
            class="feather-doc-input w-full bg-[#101726] border border-[#22314a] focus:border-amber-400 text-white placeholder-gray-400 text-xs px-2.5 pr-7 py-1.5 rounded-lg outline-none transition-colors"
            @keydown.esc="tocFilterQuery = ''"
          />
          <button
            v-if="tocFilterQuery"
            type="button"
            aria-label="清空侧边栏目录过滤"
            class="absolute right-1.5 top-1/2 -translate-y-1/2 text-gray-400 hover:text-white bg-transparent border-0 cursor-pointer px-1"
            @click="tocFilterQuery = ''"
          >
            ✕
          </button>
        </div>
        <div v-if="filteredTocList.length > 0" class="space-y-1">
          <button
            v-for="item in filteredTocList"
            :key="item.id"
            type="button"
            :aria-current="activeTocId === item.id ? 'location' : undefined"
            class="feather-toc-item w-full text-left block py-1.5 px-2 rounded hover:bg-white/5 transition-colors truncate cursor-pointer"
            :class="[
              activeTocId === item.id ? 'feather-toc-item-active bg-amber-500/20 text-amber-300 font-bold border-l-2 border-amber-400' : '',
              item.level === 1 ? 'feather-toc-l1 text-amber-300 font-bold' : item.level === 2 ? 'feather-toc-l2 text-cyan-300 pl-4' : 'text-gray-400 pl-6 text-[11px]'
            ]"
            @click="scrollToTocHeading(item.id, false)"
          >
            {{ item.title }}
          </button>
        </div>
        <div v-else class="py-4 text-center text-gray-400 space-y-2">
          <div>未找到匹配的目录章节</div>
          <button
            type="button"
            class="feather-accent-amber text-amber-400 hover:underline font-semibold bg-transparent border-0 cursor-pointer"
            @click="tocFilterQuery = ''"
          >
            重置过滤
          </button>
        </div>
      </aside>

      <!-- Main Document Viewer -->
      <article aria-label="策划文档正文" class="lg:col-span-3 min-w-0 p-5 sm:p-10 rounded-2xl bg-[#0b101c] border border-[#1b273e] shadow-xl">
        <div v-if="loading" class="py-20 text-center text-gray-400">
          <div aria-hidden="true" class="text-3xl mb-3 animate-spin">⏳</div>
          <div>正在解析全本策划文档 (2688 行)...</div>
        </div>

        <div
          v-else
          class="markdown-body transition-all min-w-0 break-words"
          :class="{
            'text-[0.88rem] leading-[1.65]': fontSizeLevel === 'small',
            'text-[0.95rem] leading-[1.8]': fontSizeLevel === 'normal',
            'text-[1.08rem] leading-[1.95]': fontSizeLevel === 'large'
          }"
          v-html="renderedResult.html"
        ></div>
      </article>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { marked } from 'marked'
import SocialShareBar from '@/components/SocialShareBar.vue'
import rawDoc from '../data/关卡设计文档_裂空之羽_v1.3.md?raw'

interface TocItem {
  id: string
  title: string
  level: number
}

const loading = ref(true)
const docMarkdown = ref('')
const searchQuery = ref('')
const tocFilterQuery = ref('')
const mobileTocOpen = ref(false)
const activeTocId = ref('')
const fontSizeLevel = ref<'small' | 'normal' | 'large'>('normal')
const copyState = ref<'idle' | 'copied' | 'error'>('idle')
const tocList = ref<TocItem[]>([])
let copyTimer: ReturnType<typeof setTimeout> | null = null

const copyStatusLabel = computed(() => {
  if (copyState.value === 'copied') return '已复制！'
  if (copyState.value === 'error') return '复制失败'
  return '复制全文'
})

const filteredTocList = computed(() => {
  if (!tocFilterQuery.value.trim()) return tocList.value
  const q = tocFilterQuery.value.trim().toLowerCase()
  return tocList.value.filter(item => item.title.toLowerCase().includes(q))
})

const scrollToTocHeading = (id: string, closeMobile: boolean) => {
  activeTocId.value = id
  if (closeMobile) {
    mobileTocOpen.value = false
  }
  const el = document.getElementById(id)
  if (el) {
    el.scrollIntoView({ behavior: 'smooth', block: 'start' })
    el.focus({ preventScroll: true })
  }
}

const copyMarkdown = async () => {
  if (!docMarkdown.value) return
  if (copyTimer) {
    clearTimeout(copyTimer)
    copyTimer = null
  }
  try {
    if (!navigator.clipboard?.writeText) {
      throw new Error('Clipboard API unavailable')
    }
    await navigator.clipboard.writeText(docMarkdown.value)
    copyState.value = 'copied'
  } catch (err) {
    console.error('Failed to copy', err)
    copyState.value = 'error'
  } finally {
    copyTimer = setTimeout(() => {
      copyState.value = 'idle'
      copyTimer = null
    }, 2000)
  }
}

onMounted(() => {
  docMarkdown.value = rawDoc

  // Parse Headers for TOC (skipping fenced code blocks)
  const lines = rawDoc.split('\n')
  const tocs: TocItem[] = []
  let inCodeBlock = false
  let idx = 0
  lines.forEach((line: string) => {
    if (line.trim().startsWith('```')) {
      inCodeBlock = !inCodeBlock
      return
    }
    if (inCodeBlock) return
    const match = line.match(/^(#{1,3})\s+(.+)$/)
    if (match) {
      const level = match[1].length
      const title = match[2].replace(/[`*_~]/g, '').trim()
      const id = `feather-toc-${idx++}`
      tocs.push({ id, title, level })
    }
  })
  tocList.value = tocs
  loading.value = false
})

onUnmounted(() => {
  if (copyTimer) {
    clearTimeout(copyTimer)
    copyTimer = null
  }
})

// Base HTML parsed once from markdown: demote h1->h2, h2->h3, h3->h4 to keep a single page <h1>,
// add TOC ids & focusable targets, wrap wide tables and make <pre> keyboard-scrollable.
const baseHtml = computed(() => {
  if (!docMarkdown.value) return ''

  let html = marked.parse(docMarkdown.value) as string
  let headingIdx = 0

  html = html.replace(/<h([123])([^>]*)>([\s\S]*?)<\/h\1>/gi, (_full, levelStr, attrs, inner) => {
    const origLevel = Number(levelStr)
    const nextLevel = Math.min(origLevel + 1, 6)
    const id = `feather-toc-${headingIdx++}`
    return `<h${nextLevel}${attrs} id="${id}" tabindex="-1" class="scroll-mt-24">${inner}</h${nextLevel}>`
  })

  html = html.replace(/<table\b([^>]*)>([\s\S]*?)<\/table>/gi, (_full, attrs, inner) => {
    return `<div class="doc-table-wrap" tabindex="0" role="region" aria-label="策划文档数据表"><table${attrs}>${inner}</table></div>`
  })

  html = html.replace(/<pre\b([^>]*)>/gi, '<pre$1 tabindex="0">')

  return html
})

// Safe highlight pass: splits on HTML tags and HTML entities so neither tags nor &amp;/&lt;/etc. are corrupted.
const renderedResult = computed(() => {
  const html = baseHtml.value
  const trimmed = searchQuery.value.trim()
  if (!html || !trimmed) {
    return { html, count: 0 }
  }

  const escaped = trimmed.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
  const matchRegex = new RegExp(`(${escaped})`, 'gi')
  const parts = html.split(/(<[^>]+>|&[a-zA-Z0-9#]+;)/g)
  let count = 0

  const highlighted = parts
    .map((part, i) => {
      // Odd indices are matched tags or HTML entities — leave untouched
      if (i % 2 === 1 || !part) return part
      return part.replace(matchRegex, (m) => {
        count += 1
        return `<mark class="feather-doc-mark bg-amber-400 text-slate-950 px-1 py-0.5 rounded font-bold shadow-sm">${m}</mark>`
      })
    })
    .join('')

  return { html: highlighted, count }
})

const matchCount = computed(() => renderedResult.value.count)

const liveAnnouncement = computed(() => {
  if (copyState.value === 'copied') return '已复制策划文档全文到剪贴板'
  if (copyState.value === 'error') return '复制失败，请手动选择复制或下载原始文件'
  if (searchQuery.value.trim()) {
    return `文档检索“${searchQuery.value.trim()}”共找到 ${matchCount.value} 处匹配`
  }
  return ''
})
</script>

<style scoped>
.feather-doc-page :is(a, button, input):focus-visible,
.feather-doc-page :deep(:is(.doc-table-wrap, pre, h2[tabindex="-1"], h3[tabindex="-1"], h4[tabindex="-1"]):focus-visible) {
  outline: 2px solid #fbbf24;
  outline-offset: 2px;
}

.feather-doc-page :deep(.doc-table-wrap) {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 1rem 0;
  border-radius: 0.75rem;
}

.feather-doc-page :deep(pre) {
  overflow-x: auto;
  max-width: 100%;
}

@media (max-width: 767px) {
  .feather-size-btn {
    min-width: 44px;
    min-height: 44px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }

  .feather-clear-btn {
    min-width: 36px;
    min-height: 36px;
  }
}

@media (prefers-color-scheme: light) {
  .feather-doc-page :is(a, button, input):focus-visible,
  .feather-doc-page :deep(:is(.doc-table-wrap, pre, h2[tabindex="-1"], h3[tabindex="-1"], h4[tabindex="-1"]):focus-visible) {
    outline-color: #b45309;
  }

  .feather-doc-badge {
    background-color: #fef3c7 !important;
    border-color: #f59e0b !important;
    color: #92400e !important;
  }

  .feather-match-hit {
    background-color: #fef3c7 !important;
    color: #92400e !important;
  }

  .feather-match-miss {
    background-color: #fee2e2 !important;
    color: #991b1b !important;
  }

  .feather-size-btn-active {
    background-color: #92400e !important;
    color: #ffffff !important;
  }

  .feather-action-btn,
  .feather-toc-toggle {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }

  .feather-toc-toggle {
    color: #b45309 !important;
  }

  .feather-accent-amber,
  .feather-toc-l1 {
    color: #b45309 !important;
  }

  .feather-toc-l2 {
    color: #0e7490 !important;
  }

  .feather-toc-item:hover {
    background-color: rgba(15, 23, 42, 0.06) !important;
  }

  .feather-toc-item-active {
    background-color: #fef3c7 !important;
    color: #92400e !important;
    border-color: #d97706 !important;
  }

  .feather-doc-page :deep(.feather-doc-mark) {
    background-color: #fde047 !important;
    color: #0f172a !important;
  }
}
</style>
