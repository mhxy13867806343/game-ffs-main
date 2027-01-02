<template>
  <div class="configs-view max-w-7xl mx-auto space-y-6 px-3 sm:px-6 py-4">
    <!-- 顶部横幅 -->
    <div class="header-card p-5 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-cyan-950/60 border border-cyan-500/30 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">
              GAME CONFIGS · configs/
            </span>
            <span class="text-xs text-gray-400 leading-snug">一代桌面端标准配置文件</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0" aria-hidden="true">🗂️</span>
            <span class="min-w-0">游戏配置文件</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            展示游戏仓库 <code class="configs-inline-code">configs/</code> 目录下的全部 {{ gameConfigFiles.length }} 个文件，内容与原文件逐字一致。每个文件都可以一键复制原文或下载原文件；页面底部分享栏可分享本页。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button type="info" size="medium" round secondary class="shadow-md" @click="copyAll">
            <template #icon><span aria-hidden="true">📋</span></template>
            {{ allCopied ? '已复制全部！' : '复制全部文件' }}
          </n-button>
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">返回首页</n-button>
          </router-link>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
      <!-- 文件列表 -->
      <aside aria-label="配置文件列表" class="lg:col-span-4 xl:col-span-3 space-y-2 lg:sticky lg:top-4 min-w-0">
        <n-input
          ref="searchInputRef"
          id="configs-search-keyword"
          name="configs-search-keyword"
          v-control-id
          :input-props="{ id: 'configs-search-keyword', name: 'configs-search-keyword', 'aria-label': '搜索配置文件名称、用途或内容', onKeydown: onSearchKeydown }"
          v-model:value="keyword"
          clearable
          placeholder="搜索文件名、用途或内容…"
          size="small"
        />
        <div role="group" aria-label="按配置文件格式筛选" class="configs-format-filter flex flex-wrap gap-1.5">
          <button
            v-for="opt in formatOptions"
            :key="opt.value"
            type="button"
            class="configs-format-btn px-2.5 py-1 rounded-md border text-[11px] cursor-pointer transition-colors"
            :class="formatFilter === opt.value ? 'configs-format-btn--active' : ''"
            :aria-pressed="formatFilter === opt.value"
            @click="formatFilter = opt.value"
          >{{ opt.label }} ({{ formatCount(opt.value) }})</button>
        </div>
        <div class="flex flex-wrap items-center justify-between gap-2 px-1">
          <div class="text-[11px] text-gray-400" aria-live="polite" aria-atomic="true">共 {{ filteredFiles.length }} / {{ gameConfigFiles.length }} 个文件</div>
          <button v-if="hasFilters && filteredFiles.length" type="button" class="configs-reset-search px-2 py-0.5 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer" @click="resetSearch">重置筛选</button>
        </div>
        <div
          tabindex="0"
          role="region"
          aria-label="配置文件列表滚动区域"
          class="configs-file-list space-y-1.5 max-h-[45vh] lg:max-h-[70vh] overflow-y-auto pr-1 rounded-xl"
        >
          <div
            v-for="f in filteredFiles"
            :key="f.name"
            class="configs-file-item rounded-xl border transition-all"
            :class="f.name === current.name
              ? 'configs-file-item--active bg-cyan-500/15 border-cyan-400/70'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-600'"
          >
            <div class="flex items-center gap-2 p-2.5">
              <button
                type="button"
                class="configs-file-select flex-1 min-w-0 text-left cursor-pointer bg-transparent border-0 p-0 rounded-md"
                :aria-current="f.name === current.name ? 'true' : undefined"
                @click="selectFile(f.name)"
              >
                <div class="flex items-center gap-1.5">
                  <span class="text-sm shrink-0" aria-hidden="true">{{ f.format === 'json' ? '🧾' : '📄' }}</span>
                  <span class="configs-file-name font-mono text-xs font-bold min-w-0" :class="f.name === current.name ? 'text-cyan-200' : 'text-gray-200'">{{ f.name }}</span>
                </div>
                <div class="text-[11px] text-gray-400 mt-0.5 leading-snug break-words">{{ f.purpose }}</div>
              </button>
              <button
                type="button"
                class="configs-copy-btn shrink-0 px-2 py-1 rounded-md text-[10px] font-bold border cursor-pointer transition-colors"
                :class="copiedName === f.name ? 'configs-copy-btn--copied bg-emerald-500/20 border-emerald-400 text-emerald-300' : 'bg-slate-800 border-slate-700 text-cyan-300 hover:border-cyan-400'"
                :aria-label="'复制 ' + f.name"
                @click.stop="copyFile(f)"
              >
                {{ copiedName === f.name ? '已复制' : '复制' }}
              </button>
            </div>
          </div>
          <div v-if="!filteredFiles.length" class="text-xs text-gray-400 p-3 text-center space-y-2" role="status">
            <div>没有匹配的文件，请调整关键词或文件格式</div>
            <button
              type="button"
              class="configs-reset-search px-2.5 py-1 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
              @click="resetSearch"
            >重置筛选</button>
          </div>
        </div>
      </aside>

      <!-- 文件内容 -->
      <section
        :aria-label="'文件内容：configs/' + current.name"
        class="configs-content-card lg:col-span-8 xl:col-span-9 min-w-0 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg overflow-hidden"
      >
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-4 border-b border-slate-800/80">
          <div class="min-w-0">
            <div class="flex items-center gap-2 flex-wrap">
              <span class="font-mono text-sm sm:text-base font-bold text-white break-all">configs/{{ current.name }}</span>
              <n-tag size="small" :type="current.format === 'json' ? 'info' : 'success'" round>{{ current.format.toUpperCase() }}</n-tag>
            </div>
            <div class="text-xs text-gray-400 mt-1">{{ current.purpose }}</div>
            <div class="text-[11px] text-gray-400 mt-0.5 font-mono">{{ current.content.length }} 字符 · {{ lineCount }} 行</div>
            <div v-if="!filteredFiles.some(f => f.name === current.name)" class="configs-current-notice text-[11px] mt-1" role="status">当前显示的文件不在筛选结果中，请从列表选择匹配文件或重置筛选。</div>
          </div>
          <div class="flex flex-wrap items-center gap-2 shrink-0 max-w-full">
            <div role="group" aria-label="文件内容视图模式" class="configs-mode-group inline-flex rounded-lg border border-slate-700 overflow-hidden text-xs">
              <button
                type="button"
                class="configs-mode-btn px-2.5 py-1 cursor-pointer border-0 transition-colors"
                :class="viewMode === 'formatted' ? 'configs-mode-btn--active bg-cyan-500 text-slate-950 font-bold' : 'bg-slate-800 text-gray-300 hover:text-white'"
                :aria-pressed="viewMode === 'formatted'"
                @click="viewMode = 'formatted'"
              >{{ current.format === 'json' ? '格式化' : '渲染' }}</button>
              <button
                type="button"
                class="configs-mode-btn px-2.5 py-1 cursor-pointer border-0 transition-colors"
                :class="viewMode === 'raw' ? 'configs-mode-btn--active bg-cyan-500 text-slate-950 font-bold' : 'bg-slate-800 text-gray-300 hover:text-white'"
                :aria-pressed="viewMode === 'raw'"
                @click="viewMode = 'raw'"
              >原文</button>
            </div>
            <button
              v-if="viewMode === 'raw' || current.format === 'json'"
              type="button"
              class="configs-format-btn px-2.5 py-1 rounded-md border text-xs cursor-pointer transition-colors"
              :aria-pressed="wrapCode"
              :class="wrapCode ? 'configs-format-btn--active' : ''"
              @click="wrapCode = !wrapCode"
            >自动换行</button>
            <n-button size="small" type="primary" round @click="copyFile(current)">
              {{ copiedName === current.name ? '✅ 已复制' : '📋 复制内容' }}
            </n-button>
            <n-button tag="a" :href="downloadHref(current)" :download="current.name" size="small" secondary round class="no-underline vble-nav-link">⬇️ 下载原文件</n-button>
          </div>
        </div>

        <div v-if="viewMode === 'raw'" class="p-3 sm:p-4">
          <pre
            tabindex="0"
            role="region"
            :aria-label="'原文内容：configs/' + current.name"
            class="config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]" :class="{ 'config-pre--wrap': wrapCode }"
          ><code>{{ current.content }}</code></pre>
        </div>
        <div v-else-if="current.format === 'json'" class="p-3 sm:p-4">
          <pre
            tabindex="0"
            role="region"
            :aria-label="'格式化 JSON 内容：configs/' + current.name"
            class="config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]" :class="{ 'config-pre--wrap': wrapCode }"
          ><code>{{ prettyJson }}</code></pre>
        </div>
        <div
          v-else
          tabindex="0"
          role="region"
          :aria-label="'渲染文档内容：configs/' + current.name"
          class="p-3 sm:p-6 overflow-auto max-h-[75vh]"
        >
          <div class="config-markdown text-xs sm:text-sm text-gray-300 leading-relaxed" v-html="renderedMarkdown"></div>
        </div>
      </section>
    </div>

    <!-- 分享（复用站点已有分享组件） -->
    <SocialShareBar mode="banner" />
  </div>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useMessage } from 'naive-ui'
import { marked } from 'marked'
import SocialShareBar from '@/components/SocialShareBar.vue'
import { gameConfigFiles, type GameConfigFile } from '../data/gameConfigsData'
import { vControlId } from '@/vble/utils/controlId'
import '@/vble/styles/core-interactions.css'

const route = useRoute()
const router = useRouter()
const message = useMessage()

const searchInputRef = ref<{ focus?: () => void } | null>(null)
const keyword = ref('')
const viewMode = ref<'formatted' | 'raw'>('formatted')
const copiedName = ref('')
const allCopied = ref(false)
let copiedTimer: ReturnType<typeof setTimeout> | undefined
let allCopiedTimer: ReturnType<typeof setTimeout> | undefined

let disposed = false
onBeforeUnmount(() => {
  disposed = true
  if (copiedTimer) clearTimeout(copiedTimer)
  if (allCopiedTimer) clearTimeout(allCopiedTimer)
})

const currentName = computed(() => {
  const q = route.query.file
  const name = Array.isArray(q) ? q[0] : q
  return gameConfigFiles.some(f => f.name === name) ? (name as string) : gameConfigFiles[0].name
})
const current = computed(() => gameConfigFiles.find(f => f.name === currentName.value)!)
const lineCount = computed(() => current.value.content.replace(/\n$/, '').split('\n').length)

type FormatFilter = 'all' | GameConfigFile['format']
const formatFilter = ref<FormatFilter>('all')
const wrapCode = ref(false)
const formatOptions: { value: FormatFilter; label: string }[] = [
  { value: 'all', label: '全部' },
  ...Array.from(new Set(gameConfigFiles.map(f => f.format))).map(format => ({ value: format, label: format.toUpperCase() }))
]
const formatCount = (format: FormatFilter) => format === 'all' ? gameConfigFiles.length : gameConfigFiles.filter(f => f.format === format).length
const hasFilters = computed(() => !!keyword.value || formatFilter.value !== 'all')

const filteredFiles = computed(() => {
  const terms = keyword.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
  return gameConfigFiles.filter(f => {
    if (formatFilter.value !== 'all' && f.format !== formatFilter.value) return false
    if (!terms.length) return true
    const fields = [f.name, f.purpose, f.content].map(v => v.toLowerCase())
    return terms.every(term => fields.some(field => field.includes(term)))
  })
})

function selectFile(name: string) {
  if (name !== currentName.value) router.replace({ query: { ...route.query, file: name } })
}

function resetSearch() {
  keyword.value = ''
  formatFilter.value = 'all'
  void nextTick(() => {
    if (!disposed) searchInputRef.value?.focus?.()
  })
}

function onSearchKeydown(event: KeyboardEvent) {
  if (event.key === 'Escape' && !event.isComposing && hasFilters.value) {
    event.preventDefault()
    event.stopPropagation()
    resetSearch()
  }
}

watch(currentName, () => { viewMode.value = 'formatted' })

const prettyJson = computed(() => {
  if (current.value.format !== 'json') return current.value.content
  try {
    return JSON.stringify(JSON.parse(current.value.content), null, 2)
  } catch {
    return current.value.content
  }
})

const renderedMarkdown = computed(() => {
  if (current.value.format !== 'md') return ''
  const html = marked.parse(current.value.content, { async: false }) as string
  let tableIndex = 0
  let codeIndex = 0
  return html.replace(/<(table|pre)>/g, (_, tag: string) => {
    const label = tag === 'table' ? '文档表格 ' + (++tableIndex) : '文档代码块 ' + (++codeIndex)
    return '<' + tag + ' tabindex="0" role="region" aria-label="' + label + '">'
  })
})

function downloadHref(f: GameConfigFile) {
  return import.meta.env.BASE_URL + 'game-configs/' + encodeURIComponent(f.name)
}

async function writeClipboard(text: string): Promise<boolean> {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text)
      return true
    }
  } catch {
    // fall through to legacy copy
  }
  if (disposed) return false
  const previousFocus = document.activeElement as HTMLElement | null
  let ta: HTMLTextAreaElement | null = null
  try {
    ta = document.createElement('textarea')
    ta.value = text
    ta.setAttribute('readonly', '')
    ta.setAttribute('aria-hidden', 'true')
    ta.tabIndex = -1
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    document.body.appendChild(ta)
    ta.select()
    return document.execCommand('copy')
  } catch {
    return false
  } finally {
    ta?.remove()
    if (!disposed && previousFocus?.isConnected) previousFocus.focus({ preventScroll: true })
  }
}

async function copyFile(f: GameConfigFile) {
  const ok = await writeClipboard(f.content)
  if (disposed) return
  if (ok) {
    copiedName.value = f.name
    message.success('已复制 ' + f.name + ' 的内容到剪贴板')
    if (copiedTimer) clearTimeout(copiedTimer)
    copiedTimer = setTimeout(() => { copiedName.value = '' }, 2000)
  } else {
    message.error('复制失败，请切换到「原文」后手动选择复制')
    viewMode.value = 'raw'
  }
}

async function copyAll() {
  const text = gameConfigFiles.map(f => '===== configs/' + f.name + ' =====\n' + f.content.replace(/\n$/, '')).join('\n\n')
  const ok = await writeClipboard(text)
  if (disposed) return
  if (ok) {
    allCopied.value = true
    message.success('已复制全部 ' + gameConfigFiles.length + ' 个配置文件的内容')
    if (allCopiedTimer) clearTimeout(allCopiedTimer)
    allCopiedTimer = setTimeout(() => { allCopied.value = false }, 2000)
  } else {
    message.error('复制失败，请逐个文件复制')
  }
}

</script>

<style scoped>
.configs-inline-code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  background: rgba(30, 41, 59, 0.75);
  color: #a5f3fc;
  padding: 0.1em 0.35em;
  border-radius: 4px;
}

.config-pre code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
.config-markdown :deep(h1) { font-size: 1.4em; font-weight: 800; color: #fff; margin: 0.6em 0 0.4em; }
.config-markdown :deep(h2) { font-size: 1.2em; font-weight: 700; color: #67e8f9; margin: 1em 0 0.4em; border-bottom: 1px solid rgba(148,163,184,0.2); padding-bottom: 0.2em; }
.config-markdown :deep(h3) { font-size: 1.05em; font-weight: 700; color: #fcd34d; margin: 0.8em 0 0.3em; }
.config-markdown :deep(p) { margin: 0.4em 0; }
.config-markdown :deep(ul), .config-markdown :deep(ol) { padding-left: 1.4em; margin: 0.4em 0; }
.config-markdown :deep(li) { margin: 0.2em 0; }
.config-markdown :deep(table) { border-collapse: collapse; width: 100%; margin: 0.6em 0; display: block; overflow-x: auto; }
.config-markdown :deep(th), .config-markdown :deep(td) { border: 1px solid rgba(148,163,184,0.3); padding: 4px 8px; text-align: left; vertical-align: top; }
.config-markdown :deep(th) { background: rgba(30,41,59,0.6); color: #e2e8f0; }
.config-markdown :deep(code) { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; background: rgba(30,41,59,0.7); padding: 1px 4px; border-radius: 4px; color: #a5f3fc; }
.config-markdown :deep(pre) { background: rgba(15,23,42,0.85); border: 1px solid rgba(148,163,184,0.2); border-radius: 8px; padding: 0.75rem; overflow-x: auto; margin: 0.6em 0; }
.config-markdown :deep(pre code) { background: transparent; padding: 0; color: #e2e8f0; }
.config-markdown :deep(a) { color: #7dd3fc; text-decoration: underline; word-break: break-all; }
.config-markdown :deep(blockquote) { border-left: 3px solid rgba(6,182,212,0.5); margin: 0.5em 0; padding: 0.2em 0.8em; color: #cbd5e1; }
.config-markdown :deep(hr) { border: 0; border-top: 1px solid rgba(148,163,184,0.25); margin: 0.8em 0; }

/* 亮色模式：补齐文件列表、内容卡片、切换按钮、代码块与 Markdown 对比度（暗色保持原样） */
@media (prefers-color-scheme: light) {
  .configs-inline-code {
    background: #e2e8f0;
    color: #0369a1;
  }
  .configs-file-item--active {
    background-color: #e0f2fe !important;
    border-color: #0284c7 !important;
  }
  .configs-file-item--active .font-mono {
    color: #0c4a6e !important;
  }
  .configs-copy-btn {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
    color: #0369a1 !important;
  }
  .configs-copy-btn:hover {
    border-color: #0284c7 !important;
    background-color: #e0f2fe !important;
  }
  .configs-copy-btn--copied {
    background-color: #dcfce7 !important;
    border-color: #16a34a !important;
    color: #15803d !important;
  }
  .configs-reset-search {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
    color: #0369a1 !important;
  }
  .configs-mode-group {
    border-color: #cbd5e1 !important;
  }
  .configs-mode-btn {
    background-color: #f1f5f9 !important;
    color: #334155 !important;
  }
  .configs-mode-btn--active {
    background-color: #0369a1 !important;
    color: #ffffff !important;
  }
  .config-pre {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    color: #0f172a !important;
  }
  .config-markdown :deep(h1) { color: #0f172a; }
  .config-markdown :deep(h2) { color: #0369a1; border-bottom-color: rgba(15,23,42,0.14); }
  .config-markdown :deep(h3) { color: #92400e; }
  .config-markdown :deep(th), .config-markdown :deep(td) { border-color: #cbd5e1; color: #1e293b; }
  .config-markdown :deep(th) { background: #f1f5f9; color: #0f172a; }
  .config-markdown :deep(code) { background: #e2e8f0; color: #0369a1; }
  .config-markdown :deep(pre) { background: #f8fafc; border-color: #cbd5e1; }
  .config-markdown :deep(pre code) { background: transparent; color: #0f172a; }
  .config-markdown :deep(a) { color: #0369a1; }
  .config-markdown :deep(blockquote) { border-left-color: #0284c7; color: #334155; }
  .config-markdown :deep(hr) { border-top-color: rgba(15,23,42,0.14); }
}

@media (max-width: 639px) {
  .configs-view .header-card {
    padding: 1rem;
  }
  .configs-view :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 28px;
    white-space: normal;
  }
  .configs-view :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.configs-view a[href]:focus-visible,
.configs-view button:focus-visible,
.configs-view input:focus-visible,
.configs-view [tabindex="0"]:focus-visible,
.configs-view :deep(.n-button:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
@media (prefers-color-scheme: light) {
  .configs-view a[href]:focus-visible,
  .configs-view button:focus-visible,
  .configs-view input:focus-visible,
  .configs-view [tabindex="0"]:focus-visible,
  .configs-view :deep(.n-button:focus-visible) {
    outline-color: #1d4ed8;
  }
}
.configs-view [role="region"][tabindex="0"]:focus-visible {
  outline-offset: -2px;
}

@media (prefers-reduced-motion: reduce) {
  .configs-view,
  .configs-view *,
  .configs-view :deep(*) {
    animation: none !important;
    transition: none !important;
  }
}

/* 本轮审计：交互状态对比度、占位文字与键盘焦点 */
.configs-view :deep(.n-button:not(.n-button--disabled):active:focus-visible),
.configs-view :deep(a.n-button:focus-visible),
.configs-view :deep(.n-base-clear__clear:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.configs-view .overflow-x-auto:focus-visible,
.configs-view .overflow-y-auto:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: -2px;
}

@media (prefers-color-scheme: light) {
  .configs-view :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .configs-view :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
  .configs-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .configs-view :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #4c0519 !important;
    -webkit-text-fill-color: #4c0519 !important;
  }
  .configs-view .godot-notice-link:hover,
  .configs-view .godot-notice-link:active {
    background-color: #e2e8f0 !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
  }
  .configs-view :deep(.n-input .n-input__placeholder),
  .configs-view :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1;
  }
  .configs-view input::placeholder,
  .configs-view textarea::placeholder {
    color: #475569 !important;
    opacity: 1;
  }
  .configs-view :deep(.n-button:not(.n-button--disabled):active:focus-visible),
  .configs-view :deep(a.n-button:focus-visible),
  .configs-view :deep(.n-base-clear__clear:focus-visible),
  .configs-view .overflow-x-auto:focus-visible,
  .configs-view .overflow-y-auto:focus-visible {
    outline-color: #1d4ed8;
  }

}

@media (prefers-color-scheme: dark) {
  .configs-view :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active),
  .configs-view :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active *) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .configs-view :deep(.n-input .n-input__placeholder),
  .configs-view :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1;
  }
  .configs-view input::placeholder,
  .configs-view textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1;
  }
}


.configs-view { width: 100%; min-width: 0; max-width: 100%; box-sizing: border-box; }
.configs-view > *, .configs-content-card > div { min-width: 0; max-width: 100%; box-sizing: border-box; }
.configs-view .configs-file-name, .configs-view .configs-inline-code, .configs-content-card { overflow-wrap: anywhere; }
.configs-file-select { display: block; }
.config-pre, .config-markdown :deep(pre) { max-width: 100%; box-sizing: border-box; overflow-x: auto; overflow-wrap: normal; }
.config-markdown :deep(pre code) { overflow-wrap: normal; }
.config-pre.config-pre--wrap { white-space: pre-wrap; overflow-wrap: anywhere; }
.config-markdown :deep(img) { max-width: 100%; height: auto; }

.configs-view .configs-format-btn { background-color: #1e293b; border-color: #94a3b8; color: #e2e8f0; -webkit-text-fill-color: #e2e8f0; }
.configs-view .configs-format-btn:hover,
.configs-view .configs-format-btn:active,
.configs-view .configs-reset-search:hover,
.configs-view .configs-reset-search:active { background-color: #334155; border-color: #67e8f9; color: #ffffff; -webkit-text-fill-color: #ffffff; }
.configs-view .configs-format-btn--active,
.configs-view .configs-format-btn--active:hover,
.configs-view .configs-format-btn--active:active { background-color: #22d3ee; border-color: #22d3ee; color: #0f172a; -webkit-text-fill-color: #0f172a; font-weight: 700; }
.configs-current-notice { color: #fcd34d; }
.config-markdown :deep(table:focus-visible),
.config-markdown :deep(pre:focus-visible),
.config-markdown :deep(a:focus-visible) { outline: 2px solid #22d3ee; outline-offset: -2px; }
.configs-view .configs-mode-group .configs-mode-btn:focus-visible { outline-offset: -3px; }

@media (max-width: 1023px) {
 .configs-view > .grid { grid-template-columns: minmax(0, 1fr); }
}

@media (prefers-color-scheme: dark) {
 .configs-view .configs-copy-btn:hover,
 .configs-view .configs-copy-btn:active { background-color: #164e63; border-color: #67e8f9; color: #ecfeff; -webkit-text-fill-color: #ecfeff; }
 .configs-view .configs-copy-btn--copied,
 .configs-view .configs-copy-btn--copied:hover { background-color: #064e3b; border-color: #6ee7b7; color: #d1fae5; -webkit-text-fill-color: #d1fae5; }
 .configs-view .configs-mode-btn:not(.configs-mode-btn--active):hover { background-color: #334155; color: #ffffff; -webkit-text-fill-color: #ffffff; }
}

@media (prefers-color-scheme: light) {
 .configs-view .configs-file-item:not(.configs-file-item--active) { background-color: #ffffff; border-color: #cbd5e1; }
 .configs-view .configs-file-item:not(.configs-file-item--active):hover { background-color: #f8fafc; border-color: #0284c7; }
 .configs-view .configs-format-btn,
 .configs-view .configs-reset-search { background-color: #f1f5f9; border-color: #64748b !important; color: #075985; -webkit-text-fill-color: #075985; }
 .configs-view .configs-format-btn:hover,
 .configs-view .configs-format-btn:active,
 .configs-view .configs-reset-search:hover,
 .configs-view .configs-reset-search:active { background-color: #e0f2fe; border-color: #0369a1 !important; color: #0c4a6e; -webkit-text-fill-color: #0c4a6e; }
 .configs-view .configs-format-btn--active,
 .configs-view .configs-format-btn--active:hover,
 .configs-view .configs-format-btn--active:active { background-color: #075985; border-color: #075985; color: #ffffff; -webkit-text-fill-color: #ffffff; }
 .configs-view .configs-copy-btn:hover { border-color: #0369a1 !important; background-color: #e0f2fe !important; color: #0c4a6e !important; -webkit-text-fill-color: #0c4a6e !important; }
 .configs-view .configs-copy-btn.configs-copy-btn--copied { background-color: #dcfce7 !important; border-color: #15803d !important; color: #166534 !important; -webkit-text-fill-color: #166534 !important; }
 .configs-view .configs-mode-btn:hover:not(.configs-mode-btn--active) { background-color: #e0f2fe !important; color: #0c4a6e !important; -webkit-text-fill-color: #0c4a6e !important; }
 .configs-current-notice { color: #92400e; }
 .config-markdown :deep(table:focus-visible),
 .config-markdown :deep(pre:focus-visible),
 .config-markdown :deep(a:focus-visible) { outline-color: #1d4ed8; }
}

</style>
