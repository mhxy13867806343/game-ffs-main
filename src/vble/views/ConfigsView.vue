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
          :input-props="{ id: 'configs-search-keyword', name: 'configs-search-keyword', 'aria-label': '搜索配置文件名称、用途或内容' }"
          v-model:value="keyword"
          clearable
          placeholder="搜索文件名、用途或内容…"
          size="small"
        />
        <div class="text-[11px] text-gray-400 px-1" aria-live="polite">共 {{ filteredFiles.length }} / {{ gameConfigFiles.length }} 个文件</div>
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
                  <span class="font-mono text-xs font-bold truncate" :class="f.name === current.name ? 'text-cyan-200' : 'text-gray-200'">{{ f.name }}</span>
                </div>
                <div class="text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-snug">{{ f.purpose }}</div>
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
            <div>没有匹配的文件</div>
            <button
              type="button"
              class="configs-reset-search px-2.5 py-1 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer"
              @click="resetSearch"
            >清空搜索</button>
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
          </div>
          <div class="flex flex-wrap items-center gap-2 shrink-0">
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
            class="config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]"
          ><code>{{ current.content }}</code></pre>
        </div>
        <div v-else-if="current.format === 'json'" class="p-3 sm:p-4">
          <pre
            tabindex="0"
            role="region"
            :aria-label="'格式化 JSON 内容：configs/' + current.name"
            class="config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]"
          ><code>{{ prettyJson }}</code></pre>
        </div>
        <div
          v-else
          tabindex="0"
          role="region"
          :aria-label="'渲染文档内容：configs/' + current.name"
          class="p-4 sm:p-6 overflow-auto max-h-[75vh]"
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

onBeforeUnmount(() => {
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

const filteredFiles = computed(() => {
  const k = keyword.value.trim().toLowerCase()
  if (!k) return gameConfigFiles
  return gameConfigFiles.filter(f =>
    f.name.toLowerCase().includes(k) || f.purpose.toLowerCase().includes(k) || f.content.toLowerCase().includes(k)
  )
})

function selectFile(name: string) {
  if (name !== currentName.value) router.replace({ query: { ...route.query, file: name } })
}

function resetSearch() {
  keyword.value = ''
  void nextTick(() => {
    searchInputRef.value?.focus?.()
  })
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
  return marked.parse(current.value.content, { async: false }) as string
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
  try {
    const ta = document.createElement('textarea')
    ta.value = text
    ta.setAttribute('readonly', '')
    ta.style.position = 'fixed'
    ta.style.opacity = '0'
    document.body.appendChild(ta)
    ta.select()
    const ok = document.execCommand('copy')
    document.body.removeChild(ta)
    return ok
  } catch {
    return false
  }
}

async function copyFile(f: GameConfigFile) {
  const ok = await writeClipboard(f.content)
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
    background-color: #0284c7 !important;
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
</style>
