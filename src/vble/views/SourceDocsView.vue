<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { marked } from 'marked'
import indexData from '../data/gameSourceDocsIndex.json'

interface SourceDocEntry {
  path: string
  title: string
  bytes: number
  group: string
  codex: number
  antigravity: number
  focus: boolean
  prevOnSite: boolean
}

const entries = indexData as SourceDocEntry[]
const DEFAULT_DOC = 'CODEX_ANTIGRAVITY_OVERVIEW.md'
const route = useRoute()
const router = useRouter()

const keyword = ref('')
const scope = ref<'all' | 'focus' | 'missing'>('all')
const scopeOptions: { value: 'all' | 'focus' | 'missing'; label: string }[] = [
  { value: 'all', label: '全部' },
  { value: 'focus', label: 'Codex / Antigravity 相关' },
  { value: 'missing', label: '此前网站未引用' }
]

const currentPath = computed(() => {
  const q = route.query.doc
  const raw = Array.isArray(q) ? q[0] : q
  return raw && entries.some(e => e.path === raw) ? raw : DEFAULT_DOC
})
const current = computed(() => entries.find(e => e.path === currentPath.value) || entries[0])

const filtered = computed(() => {
  const kw = keyword.value.trim().toLowerCase()
  return entries.filter(e => {
    if (scope.value === 'focus' && !e.focus) return false
    if (scope.value === 'missing' && e.prevOnSite) return false
    if (!kw) return true
    return e.path.toLowerCase().includes(kw) || e.title.toLowerCase().includes(kw)
  })
})
const missingCount = computed(() => entries.filter(e => !e.prevOnSite).length)
const focusCount = computed(() => entries.filter(e => e.focus).length)

const rawText = ref('')
const loading = ref(false)
const loadError = ref('')
const contentEl = ref<HTMLElement | null>(null)
let requestId = 0
let activeController: AbortController | null = null

function fileUrl(p: string) {
  return import.meta.env.BASE_URL + 'game-source-docs/' + p.split('/').map(encodeURIComponent).join('/')
}

function dirOf(p: string) {
  const i = p.lastIndexOf('/')
  return i >= 0 ? p.slice(0, i + 1) : ''
}

function normalizePath(base: string, rel: string) {
  const parts = (base + rel).split('/')
  const out: string[] = []
  for (const part of parts) {
    if (!part || part === '.') continue
    if (part === '..') out.pop()
    else out.push(part)
  }
  return out.join('/')
}

function escapeAttr(s: string) {
  return s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')
}

const rendered = computed(() => {
  if (!rawText.value) return ''
  let html = marked.parse(rawText.value, { async: false }) as string
  const base = dirOf(currentPath.value)
  html = html.replace(/(href|src)="([^"]*)"/g, (all, attr: string, url: string) => {
    if (/^(https?:|mailto:|data:)/i.test(url)) {
      return attr === 'href' ? `href="${url}" target="_blank" rel="noopener noreferrer"` : all
    }
    if (url.startsWith('#')) return all
    const pathPart = url.split('#')[0]
    let decoded = pathPart
    try { decoded = decodeURIComponent(pathPart) } catch { /* keep raw */ }
    const target = normalizePath(base, decoded)
    if (attr === 'src') return `src="${escapeAttr(fileUrl(target))}"`
    if (target.endsWith('.md') && entries.some(e => e.path === target)) {
      const href = router.resolve({ path: '/vble/source-docs', query: { doc: target } }).href
      return `href="${escapeAttr(href)}" data-doc="${escapeAttr(target)}"`
    }
    if (/\.(svg|png)$/i.test(target) && target.startsWith('docs/diagrams/')) {
      return `href="${escapeAttr(fileUrl(target))}" target="_blank" rel="noopener noreferrer"`
    }
    return `data-unlinked="true" title="原仓库路径：${escapeAttr(decoded)}（未收录到网站）"`
  })
  let tableIndex = 0
  let codeIndex = 0
  html = html.replace(/<(table|pre)(\b[^>]*)>/g, (_, tag: string, attrs: string) => {
    const label = tag === 'table' ? '文档表格 ' + (++tableIndex) : '文档代码块 ' + (++codeIndex)
    return '<' + tag + attrs + ' tabindex="0" role="region" aria-label="' + label + '">'
  })
  return html
})

async function loadDoc(p: string) {
  const id = ++requestId
  activeController?.abort()
  const controller = new AbortController()
  activeController = controller
  loading.value = true
  loadError.value = ''
  try {
    const res = await fetch(fileUrl(p), { signal: controller.signal })
    if (id !== requestId) return
    if (!res.ok) throw new Error('HTTP ' + res.status)
    rawText.value = await res.text()
  } catch (err) {
    if (id !== requestId || (err instanceof DOMException && err.name === 'AbortError')) return
    rawText.value = ''
    loadError.value = '文档加载失败：' + (err instanceof Error ? err.message : String(err))
  } finally {
    if (id === requestId) {
      loading.value = false
      if (activeController === controller) activeController = null
    }
  }
}

watch(currentPath, (p) => { loadDoc(p) }, { immediate: true })

function selectDoc(p: string) {
  if (p === currentPath.value) return
  router.replace({ path: '/vble/source-docs', query: { doc: p } })
  nextTick(() => {
    if (window.innerWidth < 1024) contentEl.value?.scrollIntoView({ block: 'start' })
  })
}

function onContentClick(ev: MouseEvent) {
  const a = (ev.target as HTMLElement).closest('a')
  if (!a) return
  const doc = a.getAttribute('data-doc')
  if (doc) {
    ev.preventDefault()
    selectDoc(doc)
  }
}

function onSearchKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' && keyword.value) {
    keyword.value = ''
    e.stopPropagation()
  }
}

function resetFilters() {
  keyword.value = ''
  scope.value = 'all'
}

function formatSize(n: number) {
  return n >= 1024 ? (n / 1024).toFixed(1) + ' KB' : n + ' B'
}

const currentIndex = computed(() => filtered.value.findIndex(e => e.path === currentPath.value))
const canPrev = computed(() => filtered.value.length > 0 && (currentIndex.value < 0 || currentIndex.value > 0))
const canNext = computed(() => filtered.value.length > 0 && (currentIndex.value < 0 || currentIndex.value < filtered.value.length - 1))
function step(delta: number) {
  const list = filtered.value
  if (!list.length) return
  const i = currentIndex.value
  const next = i < 0 ? (delta > 0 ? 0 : list.length - 1) : Math.min(list.length - 1, Math.max(0, i + delta))
  selectDoc(list[next].path)
}

onBeforeUnmount(() => {
  requestId++
  activeController?.abort()
  activeController = null
})
</script>

<template>
  <div class="source-docs-view max-w-7xl mx-auto space-y-6 px-3 sm:px-6 py-4">
    <div class="header-card p-5 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-cyan-950/60 border border-cyan-500/30 relative overflow-hidden">
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">GAME SOURCE DOCS · docs/</span>
            <span class="text-xs text-gray-400">Codex 与 Google Antigravity 开发文档及历史源文档</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span aria-hidden="true">🗂️</span>
            <span class="min-w-0">源文档库</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            收录一代游戏仓库 <code class="sd-inline-code">godot-2d-turn-based</code> 的 <code class="sd-inline-code">docs/</code> 全部 {{ entries.filter(e => e.path.startsWith('docs/')).length }} 份 Markdown、图示与根目录 <code class="sd-inline-code">AGENTS.md</code>，原文逐字展示；另附本次整理的 Codex 与 Google Antigravity 开发文档总览。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <router-link custom to="/vble/docs" v-slot="{ href, navigate }">
            <n-button tag="a" :href="href" @click="navigate" type="info" size="medium" round secondary>架构白皮书</n-button>
          </router-link>
          <router-link custom to="/vble/configs" v-slot="{ href, navigate }">
            <n-button tag="a" :href="href" @click="navigate" type="success" size="medium" round secondary>游戏配置文件</n-button>
          </router-link>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
      <aside aria-label="源文档列表" class="lg:col-span-4 xl:col-span-3 space-y-2 lg:sticky lg:top-4 min-w-0">
        <label for="source-docs-search" class="sr-only">搜索源文档</label>
        <n-input
          :input-props="{ id: 'source-docs-search', name: 'source-docs-search', 'aria-label': '搜索源文档文件名或标题', onKeydown: onSearchKeydown }"
          v-model:value="keyword"
          clearable
          placeholder="搜索文件名或标题…（Esc 清空）"
          size="small"
        />
        <div role="group" aria-label="按范围筛选源文档" class="flex flex-wrap gap-1.5">
          <button
            v-for="opt in scopeOptions"
            :key="opt.value"
            type="button"
            class="sd-scope-btn px-2.5 py-1 rounded-md border text-[11px] cursor-pointer transition-colors"
            :class="scope === opt.value ? 'sd-scope-btn--active' : ''"
            :aria-pressed="scope === opt.value"
            @click="scope = opt.value"
          >{{ opt.label }} ({{ opt.value === 'all' ? entries.length : opt.value === 'focus' ? focusCount : missingCount }})</button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-2 px-1">
          <div class="text-[11px] text-gray-400" aria-live="polite">共 {{ filtered.length }} / {{ entries.length }} 份</div>
          <button v-if="keyword || scope !== 'all'" type="button" class="sd-reset px-2 py-0.5 rounded-md text-[11px] font-bold border cursor-pointer" @click="resetFilters">重置筛选</button>
        </div>
        <div tabindex="0" role="region" aria-label="源文档列表滚动区域" class="sd-list space-y-1.5 max-h-[45vh] lg:max-h-[70vh] overflow-y-auto pr-1 rounded-xl">
          <button
            v-for="e in filtered"
            :key="e.path"
            type="button"
            class="sd-item w-full text-left rounded-xl border p-2.5 cursor-pointer transition-all"
            :class="e.path === currentPath ? 'sd-item--active' : ''"
            :aria-current="e.path === currentPath ? 'true' : undefined"
            @click="selectDoc(e.path)"
          >
            <div class="sd-item-title text-xs font-bold leading-snug break-words">{{ e.title }}</div>
            <div class="sd-item-path font-mono text-[11px] mt-0.5 break-all">{{ e.path }}</div>
            <div class="flex flex-wrap gap-1 mt-1">
              <span class="sd-tag">{{ formatSize(e.bytes) }}</span>
              <span v-if="e.focus" class="sd-tag sd-tag--focus">Codex/Antigravity</span>
              <span class="sd-tag" :class="e.prevOnSite ? '' : 'sd-tag--missing'">{{ e.group === '本次整理' ? '本次整理' : e.prevOnSite ? '此前网站已引用文件名' : '此前网站未引用' }}</span>
            </div>
          </button>
          <div v-if="!filtered.length" class="text-xs text-gray-400 p-3 text-center space-y-2" role="status">
            <div>没有匹配的文档</div>
            <button type="button" class="sd-reset px-2 py-0.5 rounded-md text-[11px] font-bold border cursor-pointer" @click="resetFilters">重置筛选</button>
          </div>
        </div>
      </aside>

      <section ref="contentEl" aria-label="源文档正文" class="lg:col-span-8 xl:col-span-9 min-w-0 sd-panel rounded-2xl border p-4 sm:p-6 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-start justify-between gap-3 border-b sd-divider pb-3">
          <div class="min-w-0">
            <h2 class="sd-doc-title text-lg sm:text-xl font-extrabold leading-snug break-words">{{ current.title }}</h2>
            <div class="sd-item-path font-mono text-xs mt-1 break-all">{{ current.group === '本次整理' ? '网站整理 · ' : 'godot-2d-turn-based/' }}{{ current.path }}</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 shrink-0">
            <button type="button" class="sd-nav-btn px-2.5 py-1 rounded-md text-xs font-bold border cursor-pointer" :disabled="!canPrev" @click="step(-1)">上一份</button>
            <button type="button" class="sd-nav-btn px-2.5 py-1 rounded-md text-xs font-bold border cursor-pointer" :disabled="!canNext" @click="step(1)">下一份</button>
            <a :href="fileUrl(current.path)" target="_blank" rel="noopener noreferrer" class="sd-nav-btn px-2.5 py-1 rounded-md text-xs font-bold border">查看原文<span class="sr-only">（在新窗口打开）</span></a>
          </div>
        </div>
        <div v-if="loading" class="text-sm text-gray-400" role="status">正在加载文档…</div>
        <div v-else-if="loadError" class="text-sm sd-error flex flex-wrap items-center gap-3" role="alert">
          <span>{{ loadError }}</span>
          <button type="button" class="sd-reset px-2.5 py-1 rounded-md text-xs font-bold border cursor-pointer" @click="loadDoc(currentPath)">重试加载</button>
        </div>
        <article v-else class="sd-markdown min-w-0" @click="onContentClick" v-html="rendered"></article>
      </section>
    </div>
  </div>
</template>

<style scoped>
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
.sd-inline-code { font-family: ui-monospace, monospace; color: #a5f3fc; overflow-wrap: anywhere; }
.sd-scope-btn { background: #1e293b; border-color: #334155; color: #cbd5e1; }
.sd-scope-btn:hover { border-color: #22d3ee; }
.sd-scope-btn--active { background: #0e7490; border-color: #22d3ee; color: #ffffff; }
.sd-reset, .sd-nav-btn { background: #1e293b; border-color: #334155; color: #67e8f9; text-decoration: none; display: inline-block; }
.sd-reset:hover, .sd-nav-btn:not(:disabled):hover { border-color: #22d3ee; color: #a5f3fc; }
.sd-nav-btn:disabled { opacity: 0.45; cursor: not-allowed; }
.sd-item { background: rgba(15, 23, 42, 0.7); border-color: #1e293b; }
.sd-item:hover { border-color: #475569; }
.sd-item--active { background: rgba(6, 182, 212, 0.15); border-color: rgba(34, 211, 238, 0.7); }
.sd-item-title { color: #e5e7eb; }
.sd-item--active .sd-item-title { color: #a5f3fc; }
.sd-item-path { color: #94a3b8; }
.sd-tag { display: inline-block; font-size: 10px; padding: 0 6px; border-radius: 9999px; border: 1px solid #334155; color: #cbd5e1; }
.sd-tag--focus { border-color: #0891b2; color: #67e8f9; }
.sd-tag--missing { border-color: #b45309; color: #fcd34d; }
.sd-panel { background: rgba(15, 23, 42, 0.75); border-color: #1e293b; }
.sd-divider { border-color: #1e293b; }
.sd-doc-title { color: #f8fafc; }
.sd-error { color: #fca5a5; }

.sd-markdown { color: #d1d5db; font-size: 14px; line-height: 1.75; overflow-wrap: anywhere; }
.sd-markdown :deep(h1) { font-size: 1.5rem; font-weight: 800; color: #f8fafc; margin: 0.6em 0 0.4em; }
.sd-markdown :deep(h2) { font-size: 1.25rem; font-weight: 700; color: #67e8f9; border-bottom: 1px solid rgba(148, 163, 184, 0.25); padding-bottom: 0.25em; margin: 1.2em 0 0.5em; }
.sd-markdown :deep(h3) { font-size: 1.08rem; font-weight: 700; color: #fcd34d; margin: 1em 0 0.4em; }
.sd-markdown :deep(h4) { font-weight: 700; color: #e5e7eb; margin: 0.8em 0 0.3em; }
.sd-markdown :deep(p) { margin: 0.5em 0; }
.sd-markdown :deep(ul), .sd-markdown :deep(ol) { padding-left: 1.4em; margin: 0.5em 0; }
.sd-markdown :deep(ul) { list-style: disc; }
.sd-markdown :deep(ol) { list-style: decimal; }
.sd-markdown :deep(li) { margin: 0.2em 0; }
.sd-markdown :deep(table) { display: block; max-width: 100%; overflow-x: auto; border-collapse: collapse; margin: 0.8em 0; font-size: 12.5px; }
.sd-markdown :deep(th), .sd-markdown :deep(td) { border: 1px solid #334155; padding: 6px 8px; vertical-align: top; color: #e2e8f0; min-width: 4em; }
.sd-markdown :deep(th) { background: #1e293b; color: #f8fafc; }
.sd-markdown :deep(code) { font-family: ui-monospace, monospace; background: #1e293b; color: #a5f3fc; padding: 0 4px; border-radius: 4px; font-size: 0.9em; overflow-wrap: anywhere; }
.sd-markdown :deep(pre) { background: #0b1220; border: 1px solid #334155; border-radius: 8px; padding: 10px 12px; overflow-x: auto; max-width: 100%; }
.sd-markdown :deep(pre code) { background: transparent; color: #e2e8f0; padding: 0; white-space: pre; }
.sd-markdown :deep(a) { color: #67e8f9; text-decoration: underline; }
.sd-markdown :deep([data-unlinked]) { color: #cbd5e1; text-decoration: underline dotted; cursor: help; }
.sd-markdown :deep(blockquote) { border-left: 3px solid #0891b2; padding-left: 0.8em; color: #cbd5e1; margin: 0.6em 0; }
.sd-markdown :deep(hr) { border: 0; border-top: 1px solid rgba(148, 163, 184, 0.25); margin: 1em 0; }
.sd-markdown :deep(img) { max-width: 100%; height: auto; background: #ffffff; border-radius: 6px; }

@media (prefers-color-scheme: light) {
  .source-docs-view .header-card { background: linear-gradient(to right, #eff6ff, #ffffff, #ecfeff); border-color: #bae6fd; }
  .source-docs-view .header-card h1, .source-docs-view .header-card .text-white { color: #0f172a !important; }
  .source-docs-view .header-card .text-gray-300, .source-docs-view .header-card .text-gray-400 { color: #334155 !important; }
  .source-docs-view .header-card .text-cyan-300 { color: #0e7490 !important; background-color: #e0f2fe !important; border-color: #7dd3fc !important; }
  .sd-inline-code { color: #0e7490; }
  .sd-scope-btn { background: #f1f5f9; border-color: #cbd5e1; color: #1e293b; }
  .sd-scope-btn:hover { background: #e0f2fe; border-color: #0369a1; color: #0c4a6e; }
  .sd-scope-btn--active, .sd-scope-btn--active:hover { background: #0369a1; border-color: #0369a1; color: #ffffff; }
  .sd-reset, .sd-nav-btn { background: #f1f5f9; border-color: #cbd5e1; color: #075985; }
  .sd-reset:hover, .sd-nav-btn:not(:disabled):hover { background: #e0f2fe; border-color: #0369a1; color: #0c4a6e; }
  .source-docs-view :deep(.n-button.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #e0f2fe !important;
    background-image: none !important;
  }
  .source-docs-view :deep(.n-button.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  .source-docs-view :deep(.n-button.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #075985 !important;
    -webkit-text-fill-color: #075985 !important;
  }
  .source-docs-view :deep(.n-button.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)) {
    background-color: #d1fae5 !important;
    background-image: none !important;
  }
  .source-docs-view :deep(.n-button.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active)),
  .source-docs-view :deep(.n-button.n-button--success-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active) *) {
    color: #065f46 !important;
    -webkit-text-fill-color: #065f46 !important;
  }
  .sd-item { background: #ffffff; border-color: #e2e8f0; }
  .sd-item:hover { border-color: #94a3b8; }
  .sd-item--active { background: #e0f2fe; border-color: #0284c7; }
  .sd-item-title { color: #0f172a; }
  .sd-item--active .sd-item-title { color: #075985; }
  .sd-item-path { color: #475569; }
  .sd-tag { border-color: #cbd5e1; color: #334155; }
  .sd-tag--focus { border-color: #0e7490; color: #155e75; }
  .sd-tag--missing { border-color: #b45309; color: #92400e; }
  .sd-panel { background: #ffffff; border-color: #e2e8f0; }
  .sd-divider { border-color: #e2e8f0; }
  .sd-doc-title { color: #0f172a; }
  .sd-error { color: #b91c1c; }
  .source-docs-view .text-gray-400 { color: #475569; }
  .sd-markdown { color: #1e293b; }
  .sd-markdown :deep(h1) { color: #0f172a; }
  .sd-markdown :deep(h2) { color: #0369a1; border-bottom-color: rgba(15, 23, 42, 0.14); }
  .sd-markdown :deep(h3) { color: #92400e; }
  .sd-markdown :deep(h4) { color: #1e293b; }
  .sd-markdown :deep(th), .sd-markdown :deep(td) { border-color: #cbd5e1; color: #1e293b; }
  .sd-markdown :deep(th) { background: #f1f5f9; color: #0f172a; }
  .sd-markdown :deep(code) { background: #e2e8f0; color: #075985; }
  .sd-markdown :deep(pre) { background: #f8fafc; border-color: #cbd5e1; }
  .sd-markdown :deep(pre code) { background: transparent; color: #0f172a; }
  .sd-markdown :deep(a) { color: #0369a1; }
  .sd-markdown :deep([data-unlinked]) { color: #334155; }
  .sd-markdown :deep(blockquote) { border-left-color: #0284c7; color: #334155; }
}

.source-docs-view a[href]:focus-visible,
.source-docs-view button:focus-visible,
.source-docs-view input:focus-visible,
.source-docs-view [tabindex="0"]:focus-visible,
.source-docs-view :deep([tabindex="0"]:focus-visible),
.source-docs-view :deep(.n-button:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
@media (prefers-color-scheme: light) {
  .source-docs-view a[href]:focus-visible,
  .source-docs-view button:focus-visible,
  .source-docs-view input:focus-visible,
  .source-docs-view [tabindex="0"]:focus-visible,
  .source-docs-view :deep([tabindex="0"]:focus-visible),
  .source-docs-view :deep(.n-button:focus-visible) {
    outline-color: #1d4ed8;
  }
}

@media (prefers-color-scheme: dark) {
  html .source-docs-view.source-docs-view :deep(.n-input__placeholder) {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1;
  }
}
</style>
