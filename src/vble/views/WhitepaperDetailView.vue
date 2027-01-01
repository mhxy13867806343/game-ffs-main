<template>
  <div class="whitepaper-detail-page p-3 sm:p-6 max-w-7xl mx-auto space-y-6 text-slate-100">
    <!-- 顶部导航与面包屑 -->
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-x-3 gap-y-2 min-w-0 max-w-full" aria-label="面包屑导航">
        <router-link custom to="/vble/docs" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回白皮书索引
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-cyan-300">技术白皮书独立阅览室</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-baseline gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">
          VOL.{{ String(doc?.volume ?? 0).padStart(2, '0') }} {{ doc?.title?.split('(')[0]?.trim() || docCode }}
        </span>
        </span>
      </nav>
      <div class="wp-header-actions flex flex-wrap items-center gap-2 min-w-0 max-w-full" role="group" aria-label="白皮书操作">
        <router-link custom v-if="doc?.relatedRoute" :to="doc.relatedRoute.path" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="success" class="vble-nav-link">
            <template #icon><span aria-hidden="true">{{ doc.relatedRoute.icon }}</span></template>
            直达业务工坊: {{ doc.relatedRoute.label }}
          </n-button>
        </router-link>
        <n-button tag="a" v-for="e in docEntryLinks" :key="e.href" :href="e.href" class="wp-action-entry inline-flex vble-nav-link" size="small" round secondary type="info">
            <template #icon><span aria-hidden="true">🔗</span></template>
            文中入口: {{ e.shortLabel }}
          </n-button>
        <n-button class="wp-action-copy" :disabled="!rawMarkdownContent" size="small" round secondary type="warning" @click="copyMarkdown">
          <template #icon><span aria-hidden="true">📋</span></template>
          复制全文 Markdown
        </n-button>
        <n-button class="wp-action-export" :disabled="!rawMarkdownContent || !doc" size="small" round secondary type="primary" @click="downloadMarkdown">
          <template #icon><span aria-hidden="true">💾</span></template>
          导出 .md 文件
        </n-button>
      </div>
    </div>

    <!-- 未找到白皮书 -->
    <section v-if="!doc" class="wp-state p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="whitepaper-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 id="whitepaper-missing-heading" class="text-xl font-bold text-white mb-2">未找到指定白皮书卷册</h1>
      <p class="text-sm text-slate-300 mb-4">该白皮书 ID 不在当前网页归档中，请从白皮书目录重新进入。</p>
      <router-link custom to="/vble/docs" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回白皮书全景目录</n-button>
      </router-link>
    </section>

    <template v-else>
      <!-- 主卷册名片头图卡片 -->
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/70 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] relative overflow-hidden" aria-labelledby="whitepaper-detail-heading">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono">
                VOL.{{ String(doc.volume).padStart(2, '0') }} 典藏卷
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs font-bold border border-slate-700">
                分类: {{ doc.category }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs font-mono border border-slate-700 max-w-full break-all">
                CODE: {{ doc.code }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight leading-snug break-words" id="whitepaper-detail-heading">
              <span>{{ doc.title }}</span>
            </h1>

            <p class="wp-summary text-sm sm:text-base text-cyan-200/90 leading-relaxed border-l-2 border-cyan-400 pl-3 py-0.5">
              {{ doc.summary }}
            </p>

            <div class="flex flex-wrap items-center gap-2 pt-1">
              <span class="text-xs text-slate-400 font-bold">核心模块:</span>
              <span
                v-for="feat in doc.keyFeatures"
                :key="feat"
                class="px-2 py-0.5 rounded text-xs bg-slate-950 text-cyan-300 border border-cyan-500/30 font-mono max-w-full break-words"
              >
                {{ feat }}
              </span>
            </div>
          </div>

          <!-- 右侧统计数据 -->
          <dl class="wp-stats p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left lg:text-right space-y-3 w-full lg:w-auto lg:min-w-[200px] lg:max-w-[280px] shrink-0">
            <div>
              <dt class="text-xs text-slate-400">规范字数体量</dt>
              <dd class="text-2xl font-mono font-black text-cyan-400 mt-0.5">{{ wordCount }} 字</dd>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <dt class="text-xs text-slate-400">预估研读耗时</dt>
              <dd class="text-sm font-mono text-amber-300 font-bold mt-0.5">约 {{ readingTimeMinutes }} 分钟</dd>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <dt class="text-xs text-slate-400">实机引擎规范对齐</dt>
              <dd class="text-xs text-emerald-400 font-bold mt-0.5">Godot 4.6 LTS Verified</dd>
            </div>
          </dl>
        </div>
      </header>

      <!-- 白皮书快捷翻阅导航 -->
      <nav class="p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-md" aria-label="白皮书切卷导航">
        <div class="flex flex-wrap items-center justify-between gap-2 mb-2">
          <span class="text-xs font-bold text-slate-300 flex items-center gap-1.5">
            <span aria-hidden="true">📚</span> 已收录白皮书快速检索切卷（{{ whitepapersList.length }} 卷）
          </span>
          <span class="text-xs text-cyan-400 font-mono">{{ whitepapersList.length }} 卷完整收录</span>
        </div>
        <div class="wp-volumes flex flex-wrap gap-1.5">
          <router-link
            v-for="w in whitepapersList"
            :key="w.code"
            :to="'/vble/docs/' + w.code"
            :title="'VOL.' + String(w.volume).padStart(2, '0') + ' ' + w.title"
            :aria-current="w.code === doc.code ? 'page' : undefined"
            class="wp-volume-link inline-flex items-center justify-center px-2.5 py-1 rounded text-xs transition-all font-mono"
            :aria-label="'VOL.' + String(w.volume).padStart(2, '0') + ' ' + w.title"
            :class="w.code === doc.code
              ? 'bg-cyan-500 text-slate-950 font-bold shadow-md shadow-cyan-500/20'
              : 'bg-slate-950 text-slate-300 hover:bg-slate-800 hover:text-white border border-slate-800'"
          >
            VOL.{{ String(w.volume).padStart(2, '0') }}
          </router-link>
        </div>
      </nav>

      <!-- 章节大纲与速查附录锚点导航条 -->
      <nav v-if="tocHeadings.length > 0" class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/30 shadow-md space-y-3" aria-label="白皮书章节目录">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <div class="flex flex-wrap items-center gap-2 min-w-0">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span aria-hidden="true">🧭</span> 卷内章节大纲与实机契约附录速查 ({{ filteredTocHeadings.length }}/{{ tocHeadings.length }} 节)
            </span>
            <span v-if="appendixCount > 0" class="px-2 py-0.5 rounded-full text-xs font-mono font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
              含 {{ appendixCount }} 节参数表/状态机/验收附录
            </span>
          </div>
          <div class="flex flex-wrap items-center gap-2">
            <button
              v-if="appendixCount > 0"
              type="button"
              class="wp-control px-2.5 py-1 rounded text-xs font-mono transition-colors cursor-pointer border"
              :class="showOnlyAppendix
                ? 'bg-amber-500 text-slate-950 font-bold border-amber-400'
                : 'bg-slate-950 text-amber-300 border-amber-500/40 hover:bg-slate-800'"
              :aria-pressed="showOnlyAppendix"
              aria-controls="whitepaper-toc"
              @click="showOnlyAppendix = !showOnlyAppendix"
            >
              <span aria-hidden="true">⚡</span> {{ showOnlyAppendix ? '显示全部章节' : '仅看附录/门户对照/验收' }}
            </button>
            <button
              type="button"
              class="wp-control wp-toc-toggle px-2.5 py-1 rounded text-xs font-mono bg-slate-800 text-slate-300 hover:text-white transition-colors cursor-pointer border border-slate-700"
              :aria-expanded="tocExpanded"
              aria-controls="whitepaper-toc"
              @click="tocExpanded = !tocExpanded"
            >
              {{ tocExpanded ? '收起目录' : '展开全部' }} <span aria-hidden="true">{{ tocExpanded ? '▲' : '▼' }}</span>
            </button>
          </div>
        </div>

        <div
          id="whitepaper-toc"
          class="flex flex-wrap gap-1.5 overflow-y-auto transition-all"
          :class="tocExpanded ? 'max-h-80' : 'max-h-24'"
        >
          <button
            v-for="h in filteredTocHeadings"
            :key="h.id"
            type="button"
            class="wp-toc-item px-2.5 py-1 rounded text-xs transition-all text-left flex items-center gap-1.5 cursor-pointer border"
            :class="[
              activeHeadingId === h.id
                ? 'bg-cyan-500 text-slate-950 font-bold border-cyan-400 shadow-sm'
                : h.isAppendix
                  ? 'bg-amber-950/40 text-amber-300 border-amber-500/40 hover:bg-amber-900/50'
                  : h.level === 2
                    ? 'bg-slate-950 text-cyan-200 border-slate-700 hover:bg-slate-800 hover:text-white font-semibold'
                    : 'bg-slate-950/60 text-slate-400 border-slate-800 hover:bg-slate-800 hover:text-slate-200 pl-3'
            ]"
            :aria-current="activeHeadingId === h.id ? 'location' : undefined"
            :title="h.text"
            @click="scrollToHeading(h.id)"
          >
            <span v-if="h.isAppendix" class="text-[10px]" aria-hidden="true">📌</span>
            <span v-else-if="h.level === 2" class="text-xs text-cyan-400" aria-hidden="true">§</span>
            <span class="wp-toc-text truncate max-w-[260px]">{{ h.text }}</span>
          </button>
        </div>
      </nav>

      <!-- Markdown 正文渲染视窗 -->
      <section class="wp-reader p-6 sm:p-10 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-xl min-h-[500px]" aria-label="白皮书正文与阅读工具" :aria-busy="loadingContent">
        <!-- 搜索与高亮过滤工具条 -->
        <div class="mb-6 pb-4 border-b border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div class="flex flex-wrap items-center gap-2 min-w-0 flex-1">
            <n-input
              :value="searchKeyword"
              @update:value="searchKeyword = $event ?? ''"
              @keydown.esc="searchKeyword = ''"
              :input-props="{ 'aria-label': '在当前白皮书内检索关键词', 'aria-controls': 'whitepaper-article' }"
              placeholder="在当前白皮书内检索关键词 (如: 弱点、公式、掉落、机制)..."
              size="small"
              clearable
              class="wp-search w-full sm:w-80"
            >
              <template #prefix><span aria-hidden="true">🔍</span></template>
            </n-input>
            <span class="wp-search-status" role="status" aria-live="polite" aria-atomic="true">
              <span v-if="searchKeyword.trim() && matchCount > 0" class="text-xs px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono font-bold">
                找到 {{ matchCount }} 处匹配
              </span>
              <span v-else-if="searchKeyword.trim()" class="text-xs text-slate-400">
                无匹配项
              </span>
            </span>
          </div>

          <div class="wp-font-controls flex flex-wrap items-center gap-2 text-xs text-slate-400" role="group" aria-labelledby="whitepaper-font-label">
            <span id="whitepaper-font-label">排版模式:</span>
            <button
              type="button"
              class="wp-control wp-font-button px-2.5 py-1 rounded transition-colors cursor-pointer"
              :class="fontSizeLevel === 'small' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'bg-slate-800 text-slate-400 hover:text-white'"
              :aria-pressed="fontSizeLevel === 'small'"
              @click="fontSizeLevel = 'small'"
            >
              紧凑
            </button>
            <button
              type="button"
              class="wp-control wp-font-button px-2.5 py-1 rounded transition-colors cursor-pointer"
              :class="fontSizeLevel === 'normal' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'bg-slate-800 text-slate-400 hover:text-white'"
              :aria-pressed="fontSizeLevel === 'normal'"
              @click="fontSizeLevel = 'normal'"
            >
              标准
            </button>
            <button
              type="button"
              class="wp-control wp-font-button px-2.5 py-1 rounded transition-colors cursor-pointer"
              :class="fontSizeLevel === 'large' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'bg-slate-800 text-slate-400 hover:text-white'"
              :aria-pressed="fontSizeLevel === 'large'"
              @click="fontSizeLevel = 'large'"
            >
              放大
            </button>
          </div>
        </div>

        <!-- 加载中状态 -->
        <div v-if="loadingContent" class="py-24 text-center space-y-3" role="status" aria-live="polite">
          <n-spin size="large" aria-hidden="true" />
          <p class="text-sm text-cyan-300 font-mono">正在检索与解析白皮书 Markdown 全文...</p>
        </div>

        <!-- 错误状态 -->
        <div v-else-if="docError" class="wp-state wp-error p-5 sm:p-8 text-center bg-red-950/20 border border-red-500/30 rounded-xl space-y-2" role="alert">
          <div class="text-2xl text-red-400" aria-hidden="true">⚠️</div>
          <h2 class="text-base font-bold text-white">白皮书读取受阻</h2>
          <p class="text-xs text-red-300">{{ docError }}</p>
          <n-button size="small" type="primary" secondary @click="fetchMarkdownContent">重新尝试加载</n-button>
        </div>

        <!-- 渲染正文 -->
        <p v-if="!loadingContent && !docError && !rawMarkdownContent.trim()" class="py-12 text-center text-sm text-slate-300" role="status">当前白皮书暂无正文内容</p>

        <article
          id="whitepaper-article"
          aria-labelledby="whitepaper-detail-heading"
          class="whitepaper-article-content text-slate-200 space-y-6"
          :class="{
            'text-[0.88rem] leading-[1.65]': fontSizeLevel === 'small',
            'text-[0.95rem] leading-[1.8]': fontSizeLevel === 'normal',
            'text-[1.08rem] leading-[1.95]': fontSizeLevel === 'large'
          }"
          @click="onArticleClick"
        >
          <div v-html="renderedMarkdown" class="markdown-body"></div>
        </article>

        <!-- 底部翻卷导航 -->
        <nav class="wp-prev-next mt-12 pt-6 border-t border-slate-800 flex flex-col sm:flex-row sm:items-center justify-between gap-4" aria-label="上一卷与下一卷">
          <div>
            <router-link custom v-if="prevDoc" :to="'/vble/docs/' + prevDoc.code" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" round secondary type="info" size="medium" class="vble-nav-link">
                <template #icon><span aria-hidden="true">←</span></template>
                上一卷: VOL.{{ String(prevDoc.volume).padStart(2, '0') }} {{ prevDoc.title.split('(')[0].trim() }}
              </n-button>
            </router-link>
          </div>
          <div>
            <router-link custom v-if="nextDoc" :to="'/vble/docs/' + nextDoc.code" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" round secondary type="primary" size="medium" class="vble-nav-link">
                下一卷: VOL.{{ String(nextDoc.volume).padStart(2, '0') }} {{ nextDoc.title.split('(')[0].trim() }}
                <template #icon><span aria-hidden="true">→</span></template>
              </n-button>
            </router-link>
          </div>
        </nav>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, watch, onMounted, onBeforeUnmount, nextTick } from 'vue'
import { useRoute } from 'vue-router'
import { useMessage } from 'naive-ui'
import { marked } from 'marked'
import { whitepapersList, type WhitepaperDoc } from '../config/docsConfig'
import {
  collectHeadingAnchors,
  discoverBookTitleCodes,
  docCodeFromHref,
  extractWhitepaperSectionAnchorFromHash,
  headingIdSet,
  linkifySectionRefs,
  portalHeadingIdAfterAppendix,
  resolveAppendixLetterId,
  buildHeadingSlugIdMap
} from '../utils/whitepaperAnchor'
import { useRouter } from 'vue-router'
import { scrollToStudioAnchor } from '../utils/studioAnchor'

const route = useRoute()
const router = useRouter()
const message = useMessage()

let currentRouteCode = ''
const docCode = computed(() => {
  // 离开页面的过渡期间保留当前白皮书，避免误加载默认卷册。
  if (route.name !== 'VbleWhitepaperDetail' && currentRouteCode) return currentRouteCode
  const param = route.params.code
  currentRouteCode = String((Array.isArray(param) ? param[0] : param) || '01_WORLD_BIBLE')
  return currentRouteCode
})

const doc = computed<WhitepaperDoc | null>(() => {
  return whitepapersList.find(w => w.code === docCode.value || w.code.replace(/^\d+_/, '') === docCode.value) || null
})

const currentIndex = computed(() => {
  return whitepapersList.findIndex(w => w.code === docCode.value || w.code.replace(/^\d+_/, '') === docCode.value)
})

const prevDoc = computed<WhitepaperDoc | null>(() => {
  if (currentIndex.value > 0) {
    return whitepapersList[currentIndex.value - 1]
  }
  return null
})

const nextDoc = computed<WhitepaperDoc | null>(() => {
  if (currentIndex.value >= 0 && currentIndex.value < whitepapersList.length - 1) {
    return whitepapersList[currentIndex.value + 1]
  }
  return null
})

const rawMarkdownContent = ref('')
const loadingContent = ref(false)
const docError = ref('')
const searchKeyword = ref('')
const fontSizeLevel = ref<'small' | 'normal' | 'large'>('normal')
const showOnlyAppendix = ref(false)
const tocExpanded = ref(false)
const activeHeadingId = ref('')

/** Heading ids of other volumes referenced by docs links or plain 《CODE.md》 citations. */
const crossDocIds = ref<Record<string, Set<string>>>({})
/** Portal-section id after 附录 X in those volumes (title-hash ids such as wp-h-daf8f). */
const crossPortalAfter = ref<Record<string, Record<string, string>>>({})
/** Appendix letter to actual heading id for hybrid「N. 附录 X」volumes. */
const crossAppendixLetter = ref<Record<string, Record<string, string>>>({})

const resolveDocCode = (code: string): string | null => {
  const hit = whitepapersList.find(w => w.code === code || w.code.replace(/^\d+_/, '') === code)
  return hit ? hit.code : null
}

const resolveVolumeNumber = (n: number): string | null => {
  const hit = whitepapersList.find(w => w.volume === n)
  return hit ? hit.code : null
}

const loadCrossDocIds = async (markdown: string) => {
  const codes = new Set<string>()
  for (const m of markdown.matchAll(/#\/(?:vble\/)?docs\/([A-Za-z0-9_]+)/g)) {
    const c = resolveDocCode(m[1])
    if (c && c !== doc.value?.code) codes.add(c)
  }
  for (const raw of discoverBookTitleCodes(markdown)) {
    const c = resolveDocCode(raw)
    if (c && c !== doc.value?.code) codes.add(c)
  }
  // 「NN 卷 §…」 references name another volume by number.
  for (const m of markdown.matchAll(/(?<![\d.])(\d{1,2})\s*卷/g)) {
    const c = resolveVolumeNumber(Number(m[1]))
    if (c && c !== doc.value?.code) codes.add(c)
  }
  // VOL.N mentions may be the antecedent of a later 「该卷 §…」 reference.
  for (const m of markdown.matchAll(/VOL\.?\s*0*(\d{1,2})(?!\d)/gi)) {
    const c = resolveVolumeNumber(Number(m[1]))
    if (c && c !== doc.value?.code) codes.add(c)
  }
  const missing = [...codes].filter((c) => !crossDocIds.value[c])
  if (!missing.length) return
  const next = { ...crossDocIds.value }
  const nextPortal = { ...crossPortalAfter.value }
  const nextApp = { ...crossAppendixLetter.value }
  await Promise.all(missing.map(async (c) => {
    try {
      const res = await fetch('./vble-docs/' + c + '.md')
      if (!res.ok) return
      const text = await res.text()
      next[c] = headingIdSet(text)
      const portal: Record<string, string> = {}
      const appMap: Record<string, string> = {}
      for (const letter of 'abcdefghijklmnopqrstuvwxyz') {
        const id = portalHeadingIdAfterAppendix(text, letter)
        if (id) portal[letter] = id
        const appId = resolveAppendixLetterId(text, letter)
        if (appId) appMap[letter] = appId
      }
      if (Object.keys(portal).length) nextPortal[c] = portal
      if (Object.keys(appMap).length) nextApp[c] = appMap
    } catch {
      // Leave the cross-volume reference unchanged if the target cannot be read.
    }
  }))
  if (disposed) return
  crossDocIds.value = { ...crossDocIds.value, ...next }
  crossPortalAfter.value = { ...crossPortalAfter.value, ...nextPortal }
  crossAppendixLetter.value = { ...crossAppendixLetter.value, ...nextApp }
}

interface TocHeading {
  id: string
  level: 2 | 3
  text: string
  isAppendix: boolean
}

const isAppendixHeading = (text: string) => {
  // VOL.25 §8: 「门户站点对照」 headings omit 附录/验收/台账 and were hidden by
  // the "只看附录" filter; keep 门户 / 门户展示 so those对照 sections stay visible.
  return /(附录|速查|状态机|参数|对账|验收|映射|契约|公式|一致性|矩阵|台账|门户)/.test(text)
}

const tocHeadings = computed<TocHeading[]>(() => {
  if (!rawMarkdownContent.value) return []
  return collectHeadingAnchors(rawMarkdownContent.value).map((h) => ({
    ...h,
    isAppendix: isAppendixHeading(h.text)
  }))
})

const appendixCount = computed(() => tocHeadings.value.filter(h => h.isAppendix).length)

const filteredTocHeadings = computed(() => {
  if (showOnlyAppendix.value) {
    return tocHeadings.value.filter(h => h.isAppendix)
  }
  return tocHeadings.value
})

let disposed = false
const timers = new Set<number>()
const scheduleTimer = (callback: () => void, delay: number) => {
  if (disposed) return
  const timer = window.setTimeout(() => {
    timers.delete(timer)
    if (!disposed) callback()
  }, delay)
  timers.add(timer)
}
const clearTimers = () => {
  for (const timer of timers) window.clearTimeout(timer)
  timers.clear()
}

const scrollBehaviorPreference = (): ScrollBehavior =>
  window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'

let suppressScrollSpyUntil = 0
const scrollToHeading = (id: string) => {
  activeHeadingId.value = id
  const el = document.getElementById(id)
  if (el) {
    sectionScrollToken++
    clearTimers()
    const behavior = scrollBehaviorPreference()
    suppressScrollSpyUntil = Date.now() + (behavior === 'smooth' ? 1200 : 150)
    el.scrollIntoView({ behavior, block: 'start' })
    if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '-1')
    el.focus({ preventScroll: true })
  }
}

const replaceSectionHash = (id: string) => {
  if (!doc.value || typeof window === 'undefined') return
  const next = '#/vble/docs/' + doc.value.code + '#' + id
  const current = window.location.pathname + window.location.search + window.location.hash
  const target = window.location.pathname + window.location.search + next
  if (current === target) return
  history.replaceState(history.state, '', target)
}

const onArticleClick = (event: MouseEvent) => {
  // 保留在新标签页或新窗口中打开链接的浏览器默认行为。
  if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
  const target = event.target as HTMLElement | null
  const docLink = target?.closest?.('a.wp-doc-link') as HTMLAnchorElement | null
  if (docLink) {
    const href = docLink.getAttribute('href') || ''
    const linked = docCodeFromHref(href)
    const linkedCode = linked ? resolveDocCode(linked) : null
    if (linkedCode) {
      event.preventDefault()
      router.push('/vble/docs/' + linkedCode)
      return
    }
  }
  const link = target?.closest?.('a[data-wp-anchor]') as HTMLAnchorElement | null
  if (!link) return
  const id = link.getAttribute('data-wp-anchor')
  if (!id) return
  const href = link.getAttribute('href') || ''
  const linked = docCodeFromHref(href)
  const linkedCode = linked ? resolveDocCode(linked) : null
  if (linkedCode && doc.value && linkedCode !== doc.value.code) {
    // Cross-volume reference: open the target volume at its section.
    event.preventDefault()
    router.push('/vble/docs/' + linkedCode + '#' + id)
    return
  }
  if (!link.classList.contains('wp-sec-link')) return
  event.preventDefault()
  sectionScrollToken++
  scrollToHeading(id)
  replaceSectionHash(id)
}


const renderedMarkdownResult = computed(() => {
  if (!rawMarkdownContent.value) return { html: '', count: 0 }
  const anchors = collectHeadingAnchors(rawMarkdownContent.value)
  let html = marked.parse(rawMarkdownContent.value) as string
  let headingIdx = 0
  html = html.replace(/<h([23])([^>]*)>/gi, (_full, level, attrs) => {
    const id = anchors[headingIdx]?.id || ('wp-h-fallback-' + headingIdx)
    headingIdx++
    const cleaned = String(attrs).replace(/\s*id=(["']).*?\1/gi, '')
    return '<h' + level + cleaned + ' id="' + id + '" class="scroll-mt-24">'
  })
  // 页面标题是唯一的 h1；正文一级标题降为二级，保留原有外观。
  html = html.replace(/<h1((?:\s[^>]*)?)>([\s\S]*?)<\/h1>/gi, (_full, attrs, inner) => '<h2' + attrs + ' class="wp-markdown-title">' + inner + '</h2>')
  const code = doc.value?.code || docCode.value
  const slugMap = buildHeadingSlugIdMap(rawMarkdownContent.value)
  html = linkifySectionRefs(html, code, new Set(anchors.map((a) => a.id)), {
    getTargetIds: (c) => crossDocIds.value[c],
    resolveCode: resolveDocCode,
    resolveVolumeNumber,
    resolveLocalSlug: (slug) => slugMap.get(slug) ?? slugMap.get(slug.replace(/-/g, '')) ?? null,
    resolveAppendixLetter: (c, letter) => {
      const key = letter.toLowerCase()
      if (doc.value && c === doc.value.code) {
        return resolveAppendixLetterId(rawMarkdownContent.value, key)
      }
      return crossAppendixLetter.value[c]?.[key] ?? null
    },
    getPortalAfterAppendix: (c, letter) => {
      const key = letter.toLowerCase()
      if (doc.value && c === doc.value.code) {
        return portalHeadingIdAfterAppendix(rawMarkdownContent.value, key)
      }
      return crossPortalAfter.value[c]?.[key] ?? null
    }
  })
  let count = 0
  const keyword = (searchKeyword.value ?? '').trim()
  if (keyword) {
    const q = keyword.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
    const reg = new RegExp(q, 'gi')
    // 仅检索解码后的文本，避免破坏 HTML 实体或标签属性。
    const parsed = new DOMParser().parseFromString(html, 'text/html')
    const walker = parsed.createTreeWalker(parsed.body, NodeFilter.SHOW_TEXT)
    const nodes: Text[] = []
    while (walker.nextNode()) nodes.push(walker.currentNode as Text)
    for (const node of nodes) {
      const text = node.data
      reg.lastIndex = 0
      let match: RegExpExecArray | null
      let last = 0
      let fragment: DocumentFragment | null = null
      while ((match = reg.exec(text)) !== null) {
        if (!match[0].length) break
        if (!fragment) fragment = parsed.createDocumentFragment()
        fragment.appendChild(parsed.createTextNode(text.slice(last, match.index)))
        const mark = parsed.createElement('mark')
        mark.className = 'bg-amber-400 text-slate-950 px-1 py-0.5 rounded font-bold shadow-sm'
        mark.textContent = match[0]
        fragment.appendChild(mark)
        count++
        last = match.index + match[0].length
      }
      if (fragment) {
        fragment.appendChild(parsed.createTextNode(text.slice(last)))
        node.parentNode?.replaceChild(fragment, node)
      }
    }
    html = parsed.body.innerHTML
  }
  let tableIndex = 0
  html = html.replace(/<table[^>]*>[\s\S]*?<\/table>/gi, (m) => '<div class="wp-table-wrap" tabindex="0" role="region" aria-label="白皮书表格 ' + (++tableIndex) + '，可横向滚动">' + m + '</div>')
  let preIndex = 0
  html = html.replace(/<pre>/gi, () => '<pre tabindex="0" role="region" aria-label="白皮书代码块 ' + (++preIndex) + '，可横向滚动">')
  return { html, count }
})

const matchCount = computed(() => renderedMarkdownResult.value.count)
const renderedMarkdown = computed(() => renderedMarkdownResult.value.html)
const docEntryLinks = computed(() => {
  const md = rawMarkdownContent.value
  if (!md) return [] as { href: string; studio: string; shortLabel: string }[]
  const out: { href: string; studio: string; shortLabel: string }[] = []
  const seen = new Set<string>()
  for (const line of md.split('\n')) {
    if (!/\*\*入口\*\*/.test(line)) continue
    const re = /(?:#\/vble\/|\/vble\/)([A-Za-z0-9_\-\/]+)#([A-Za-z][\w-]*)/g
    let m: RegExpExecArray | null
    while ((m = re.exec(line))) {
      const page = m[1].replace(/^\/+/, '')
      const studio = m[2]
      const key = page + '#' + studio
      if (seen.has(key)) continue
      seen.add(key)
      const shortLabel = studio.length > 28 ? studio.slice(0, 26) + '…' : studio
      out.push({ href: '#/vble/' + page + '#' + studio, studio, shortLabel })
      if (out.length >= 4) return out
    }
  }
  return out
})

const wordCount = computed(() => {
  return rawMarkdownContent.value.length
})

const readingTimeMinutes = computed(() => {
  return Math.max(1, Math.ceil(wordCount.value / 400))
})

/**
 * The loading spinner sits above the article and is removed once loading ends.
 * A smooth scroll started before that removal aims at the pre-removal position,
 * so wait until the spinner is gone, then re-align once more after it settles.
 */
let sectionScrollToken = 0
const realignSectionAnchor = (section: string, token: number, rounds = 0) => {
  scheduleTimer(() => {
    if (token !== sectionScrollToken) return
    if (extractWhitepaperSectionAnchorFromHash() !== section) return
    const el = document.getElementById(section)
    if (!el) return
    const top = el.getBoundingClientRect().top
    const margin = parseFloat(getComputedStyle(el).scrollMarginTop || '0') || 0
    if (Math.abs(top - margin) > 4) el.scrollIntoView({ behavior: 'auto', block: 'start' })
    if (rounds < 2) realignSectionAnchor(section, token, rounds + 1)
  }, rounds === 0 ? 1800 : 900)
}

const scrollToSectionAnchorFromHash = (attempts = 0) => {
  const section = extractWhitepaperSectionAnchorFromHash()
  if (!section) return
  if (loadingContent.value) {
    if (attempts < 40) scheduleTimer(() => scrollToSectionAnchorFromHash(attempts + 1), 50)
    return
  }
  const el = document.getElementById(section)
  if (el) {
    activeHeadingId.value = section
    suppressScrollSpyUntil = Date.now() + 1200
    el.scrollIntoView({ behavior: scrollBehaviorPreference(), block: 'start' })
    const token = ++sectionScrollToken
    realignSectionAnchor(section, token)
    return
  }
  if (attempts < 30) {
    scheduleTimer(() => scrollToSectionAnchorFromHash(attempts + 1), 80)
  }
}

let contentRequestId = 0
let contentAbort: AbortController | null = null

// 快速切卷时只采用最新一次请求，避免旧卷内容覆盖当前白皮书。
const fetchMarkdownContent = async () => {
  if (disposed) return
  const requestId = ++contentRequestId
  contentAbort?.abort()
  contentAbort = new AbortController()
  const signal = contentAbort.signal
  const currentDoc = doc.value
  sectionScrollToken++
  clearTimers()
  suppressScrollSpyUntil = 0
  loadingContent.value = false
  docError.value = ''
  rawMarkdownContent.value = ''
  if (!currentDoc) return
  loadingContent.value = true

  try {
    let res = await fetch(`./vble-docs/${currentDoc.code}.md`, { signal })
    if (requestId !== contentRequestId) return
    if (!res.ok) {
      // 尝试去除前缀数字后的文件名作为备用
      const fallbackName = currentDoc.code.replace(/^\d+_/, '')
      res = await fetch(`./vble-docs/${fallbackName}.md`, { signal })
      if (requestId !== contentRequestId) return
    }
    if (!res.ok) {
      throw new Error(`加载白皮书失败 (HTTP ${res.status})`)
    }
    const text = await res.text()
    if (requestId !== contentRequestId) return
    rawMarkdownContent.value = text
    await loadCrossDocIds(text)
    if (requestId !== contentRequestId) return
    await nextTick()
    if (requestId !== contentRequestId) return
    scrollToSectionAnchorFromHash()
    const section = extractWhitepaperSectionAnchorFromHash()
    if (section) scrollToStudioAnchor(section)
  } catch (err: any) {
    if (requestId === contentRequestId) {
      rawMarkdownContent.value = ''
      docError.value = err?.message || '读取白皮书文件异常，请检查网络或重试。'
    }
  } finally {
    if (requestId === contentRequestId) {
      loadingContent.value = false
    }
  }
}

const copyMarkdown = async () => {
  if (!rawMarkdownContent.value) return
  try {
    await navigator.clipboard.writeText(rawMarkdownContent.value)
    message.success('已复制白皮书 Markdown 全文到剪贴板！')
  } catch {
    message.error('复制失败，请手动选择复制')
  }
}

const downloadMarkdown = () => {
  if (!rawMarkdownContent.value || !doc.value) return
  const blob = new Blob([rawMarkdownContent.value], { type: 'text/markdown;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `${doc.value.code}.md`
  a.click()
  URL.revokeObjectURL(url)
  message.success(`已导出 ${doc.value.code}.md 文件！`)
}

watch(docCode, () => {
  // 切换卷册时重置当前卷的检索与目录状态，保留用户选择的字号。
  searchKeyword.value = ''
  showOnlyAppendix.value = false
  tocExpanded.value = false
  activeHeadingId.value = ''
  fetchMarkdownContent()
})

// 同步同一卷内由浏览器或外部链接触发的章节定位。
watch(() => route.hash, (hash) => {
  if (route.name !== 'VbleWhitepaperDetail' || !hash || loadingContent.value || !rawMarkdownContent.value) return
  const section = extractWhitepaperSectionAnchorFromHash()
  if (!section) return
  const el = document.getElementById(section)
  if (el && document.getElementById('whitepaper-article')?.contains(el)) {
    activeHeadingId.value = section
    suppressScrollSpyUntil = Date.now() + 1200
  }
})

let scrollFrame = 0
const updateActiveHeading = () => {
  scrollFrame = 0
  if (disposed || loadingContent.value || !rawMarkdownContent.value) return
  if (Date.now() < suppressScrollSpyUntil) return
  const article = document.getElementById('whitepaper-article')
  if (!article) return
  const headings = article.querySelectorAll<HTMLElement>('h2[id], h3[id]')
  if (!headings.length) return
  const offset = (parseFloat(getComputedStyle(headings[0]).scrollMarginTop || '0') || 96) + 8
  let current = ''
  for (const heading of headings) {
    if (heading.getBoundingClientRect().top <= offset) current = heading.id
    else break
  }
  if (!current) {
    if (tocHeadings.value.some(h => h.id === activeHeadingId.value)) activeHeadingId.value = ''
  } else if (tocHeadings.value.some(h => h.id === current)) {
    activeHeadingId.value = current
  }
}
const scheduleScrollSpy = () => {
  if (!disposed && !scrollFrame) scrollFrame = window.requestAnimationFrame(updateActiveHeading)
}

onMounted(() => {
  fetchMarkdownContent()
  window.addEventListener('scroll', scheduleScrollSpy, { passive: true })
  window.addEventListener('resize', scheduleScrollSpy, { passive: true })
})

onBeforeUnmount(() => {
  disposed = true
  contentRequestId++
  sectionScrollToken++
  contentAbort?.abort()
  clearTimers()
  if (scrollFrame) window.cancelAnimationFrame(scrollFrame)
  window.removeEventListener('scroll', scheduleScrollSpy)
  window.removeEventListener('resize', scheduleScrollSpy)
})
</script>

<style scoped>
:deep(.markdown-body) {
  color: #e2e8f0;
  font-size: inherit;
  line-height: inherit;
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}

:deep(.markdown-body h1) {
  color: #ffffff;
  font-size: 1.75rem;
  font-weight: 800;
  border-bottom: 2px solid rgba(6, 182, 212, 0.4);
  padding-bottom: 0.5rem;
  margin-top: 2rem;
  margin-bottom: 1rem;
}

:deep(.markdown-body h2) {
  color: #38bdf8;
  font-size: 1.4rem;
  font-weight: 700;
  border-bottom: 1px solid rgba(56, 189, 248, 0.2);
  padding-bottom: 0.4rem;
  margin-top: 1.75rem;
  margin-bottom: 0.75rem;
}

:deep(.markdown-body h3) {
  color: #fde047;
  font-size: 1.15rem;
  font-weight: 700;
  margin-top: 1.25rem;
  margin-bottom: 0.5rem;
}

:deep(.markdown-body p) {
  margin-bottom: 1rem;
  color: #cbd5e1;
}

:deep(.markdown-body code) {
  background-color: #0b1120;
  color: #67e8f9;
  padding: 0.2rem 0.4rem;
  border-radius: 0.25rem;
  font-family: monospace;
  font-size: 0.85em;
  border: 1px solid rgba(6, 182, 212, 0.2);
}

:deep(.markdown-body pre) {
  background-color: #020617;
  border: 1px solid #1e293b;
  border-radius: 0.75rem;
  padding: 1rem;
  overflow-x: auto;
  margin: 1.25rem 0;
}

:deep(.markdown-body pre code) {
  background-color: transparent;
  padding: 0;
  border: none;
  color: #93c5fd;
  font-size: 0.85rem;
}

:deep(.markdown-body ul) {
  list-style-type: disc;
  padding-left: 1.5rem;
  margin-bottom: 1rem;
  color: #cbd5e1;
}

:deep(.markdown-body ol) {
  list-style-type: decimal;
  padding-left: 1.5rem;
  margin-bottom: 1rem;
  color: #cbd5e1;
}

:deep(.markdown-body blockquote) {
  border-left: 3px solid #f59e0b;
  padding-left: 1rem;
  color: #fde68a;
  background-color: rgba(245, 158, 11, 0.05);
  padding-top: 0.5rem;
  padding-bottom: 0.5rem;
  margin: 1rem 0;
  border-radius: 0 0.5rem 0.5rem 0;
}

:deep(.markdown-body .wp-table-wrap) {
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 1.5rem 0;
}

/* 表格不继承正文的 overflow-wrap: anywhere，保持按词/短语换行；过宽时由 .wp-table-wrap 横向滚动 */
:deep(.markdown-body table),
:deep(.markdown-body th),
:deep(.markdown-body td) {
  overflow-wrap: normal;
  word-break: normal;
}

:deep(.markdown-body table) {
  width: max-content;
  min-width: 100%;
  border-collapse: collapse;
  margin: 0;
  font-size: 0.85rem;
}

:deep(.markdown-body th) {
  background-color: #0f172a;
  color: #38bdf8;
  border: 1px solid #334155;
  padding: 0.6rem 0.8rem;
  font-weight: 700;
}

:deep(.markdown-body td) {
  border: 1px solid #1e293b;
  padding: 0.5rem 0.8rem;
  color: #cbd5e1;
}

:deep(.markdown-body tr:nth-child(even)) {
  background-color: rgba(15, 23, 42, 0.4);
}

:deep(.markdown-body a.wp-sec-link),
:deep(.markdown-body a.wp-doc-link),
:deep(.markdown-body a.wp-studio-link) {
  color: #67e8f9;
  text-decoration: underline;
  text-underline-offset: 2px;
  cursor: pointer;
}

:deep(.markdown-body a.wp-sec-link:hover),
:deep(.markdown-body a.wp-doc-link:hover),
:deep(.markdown-body a.wp-studio-link:hover) {
  color: #a5f3fc;
}

/* 长卷名翻页按钮允许换行，避免在窄屏下超出卡片右侧（768~820px 平板横排时同样会超出） */
.wp-prev-next {
  flex-wrap: wrap;
}
.wp-prev-next > div {
  max-width: 100%;
  min-width: 0;
}
.wp-prev-next :deep(.n-button) {
  max-width: 100%;
}
@media (max-width: 900px) {
  .wp-prev-next :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 34px;
    padding-top: 6px;
    padding-bottom: 6px;
    white-space: normal;
  }
  .wp-prev-next :deep(.n-button__content) {
    white-space: normal;
    text-align: left;
    line-height: 1.35;
  }
}

/* 亮色模式：补齐 scoped :deep(.markdown-body) 对表格/引用/行内代码/锚点链接的对比度，避免 scoped 权重盖过 theme-system.css */
@media (prefers-color-scheme: light) {
  :deep(.markdown-body h2) {
    border-bottom-color: rgba(15, 23, 42, 0.14);
  }
  :deep(.markdown-body code) {
    background-color: #e2e8f0;
    color: #0369a1;
    border-color: rgba(3, 105, 161, 0.22);
  }
  :deep(.markdown-body pre code) {
    background-color: transparent;
    color: #93c5fd;
    border: none;
  }
  :deep(.markdown-body blockquote) {
    border-left-color: #d97706;
    color: #78350f;
    background-color: rgba(245, 158, 11, 0.08);
  }
  :deep(.markdown-body th) {
    background-color: #f1f5f9;
    color: #0f172a;
    border-color: #cbd5e1;
  }
  :deep(.markdown-body td) {
    border-color: #e2e8f0;
    color: #1e293b;
  }
  :deep(.markdown-body tr:nth-child(even)) {
    background-color: #f8fafc;
  }
  :deep(.markdown-body a.wp-sec-link),
  :deep(.markdown-body a.wp-doc-link),
  :deep(.markdown-body a.wp-studio-link) {
    color: #0369a1;
  }
  :deep(.markdown-body a.wp-sec-link:hover),
  :deep(.markdown-body a.wp-doc-link:hover),
  :deep(.markdown-body a.wp-studio-link:hover) {
    color: #0c4a6e;
  }
}

/* 窄屏顶部操作按钮允许收缩并换行，避免超出面包屑卡片 */
.wp-header-actions > a,
.wp-header-actions :deep(.n-button) {
  max-width: 100%;
  min-width: 0;
}
@media (max-width: 639px) {
  .wp-header-actions :deep(.n-button) {
    height: auto;
    min-height: 28px;
    padding-top: 4px;
    padding-bottom: 4px;
    white-space: normal;
  }
  .wp-header-actions :deep(.n-button__icon) {
    flex-shrink: 0;
  }
  .wp-header-actions :deep(.n-button__content) {
    min-width: 0;
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: left;
    line-height: 1.35;
  }
}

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

/* 亮色模式：提升顶部文中入口、复制全文与导出按钮的文字对比度 */
@media (prefers-color-scheme: light) {
  .wp-action-entry.n-button,
  .wp-action-entry.n-button :deep(.n-button__content) {
    color: #075985 !important;
  }
  .wp-action-copy.n-button,
  .wp-action-copy.n-button :deep(.n-button__content) {
    color: #92400e !important;
  }
  .wp-action-export.n-button,
  .wp-action-export.n-button :deep(.n-button__content) {
    color: #1e40af !important;
  }
}

/* 暗色模式：提升按钮文字对比度 */
@media (prefers-color-scheme: dark) {
  .wp-action-export.n-button,
  .wp-action-export.n-button :deep(.n-button__content) {
    color: #bfdbfe !important;
  }
}

.whitepaper-detail-page {
  min-width: 0;
  width: 100%;
  box-sizing: border-box;
  overflow-wrap: anywhere;
}
.whitepaper-detail-page :is(div, section, header, article, nav, dl, dt, dd, h1, h2, h3, p) {
  min-width: 0;
  max-width: 100%;
}
.whitepaper-detail-page .wp-stats {
  margin: 0;
}
.whitepaper-detail-page .wp-stats dd {
  margin: 0.125rem 0 0;
}
.detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}

/* 正文中的原一级标题保留视觉层级，语义上从属于页面唯一的 h1 */
:deep(.markdown-body h2.wp-markdown-title) {
  color: #ffffff;
  font-size: 1.75rem;
  font-weight: 800;
  border-bottom: 2px solid rgba(6, 182, 212, 0.4);
  padding-bottom: 0.5rem;
  margin-top: 2rem;
  margin-bottom: 1rem;
}
:deep(.markdown-body h4),
:deep(.markdown-body h5),
:deep(.markdown-body h6) {
  color: #fde047;
  font-size: 1.05em;
  font-weight: 700;
  margin-top: 1.25rem;
  margin-bottom: 0.5rem;
}
:deep(.markdown-body :is(h1, h2, h3, h4, h5, h6, a[id])) {
  scroll-margin-top: 104px;
}
@media (min-width: 768px) {
  :deep(.markdown-body :is(h1, h2, h3, h4, h5, h6, a[id])) {
    scroll-margin-top: 128px;
  }
}
:deep(.markdown-body a) {
  color: #67e8f9;
  text-decoration: underline;
  text-underline-offset: 2px;
}
:deep(.markdown-body a:hover) {
  color: #a5f3fc;
}
:deep(.markdown-body hr) {
  border: 0;
  border-top: 1px solid #64748b;
  margin: 1.75rem 0;
}
:deep(.markdown-body img),
:deep(.markdown-body svg) {
  max-width: 100%;
  height: auto;
}
:deep(.markdown-body pre) {
  box-sizing: border-box;
  max-width: 100%;
  overflow-x: auto;
  white-space: pre;
  overflow-wrap: normal;
  border-color: #64748b;
  -webkit-overflow-scrolling: touch;
}
:deep(.markdown-body pre code) {
  white-space: inherit;
  overflow-wrap: normal;
}
:deep(.markdown-body blockquote) {
  padding-right: 0.75rem;
}
:deep(.markdown-body blockquote p) {
  color: #fde68a;
}
:deep(.markdown-body blockquote > :last-child) {
  margin-bottom: 0;
}
:deep(.markdown-body li + li) {
  margin-top: 0.25rem;
}
:deep(.markdown-body li > :is(ul, ol)) {
  margin-top: 0.25rem;
  margin-bottom: 0;
}
:deep(.markdown-body th),
:deep(.markdown-body td) {
  max-width: 32rem;
}
:deep(.markdown-body :is(th, td) code) {
  overflow-wrap: anywhere;
}
:deep(.markdown-body tr:hover > td) {
  background-color: rgba(51, 65, 85, 0.35);
}
:deep(.markdown-body mark) {
  background-color: #fbbf24;
  color: #020617;
}

/* 目录与切卷控件 */
.whitepaper-detail-page :is(.wp-volumes, #whitepaper-toc) {
  padding: 3px;
  box-sizing: border-box;
  overflow-x: hidden;
  align-content: flex-start;
  scrollbar-width: thin;
}
.whitepaper-detail-page :is(.wp-toc-item, .wp-control) {
  min-width: 0;
  max-width: 100%;
  flex-shrink: 0;
  overflow-wrap: anywhere;
}
.whitepaper-detail-page .wp-toc-text {
  min-width: 0;
}
.whitepaper-detail-page .wp-font-button {
  border: 1px solid #64748b;
}
.whitepaper-detail-page :is(.wp-volume-link[aria-current="page"], .wp-toc-item[aria-current="location"]) {
  border: 1px solid #06b6d4;
  background-color: #22d3ee !important;
  color: #020617 !important;
  -webkit-text-fill-color: #020617 !important;
  text-decoration: underline;
  text-underline-offset: 3px;
}
.whitepaper-detail-page .wp-toc-item[aria-current="location"] > span {
  color: inherit !important;
  -webkit-text-fill-color: inherit !important;
}

.whitepaper-detail-page :deep(:is(a, button, [tabindex="0"]):focus-visible),
.whitepaper-detail-page :is(a, button, [tabindex="0"]):focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.whitepaper-detail-page #whitepaper-toc button:focus-visible,
.whitepaper-detail-page :deep(.markdown-body :is(.wp-table-wrap, pre):focus-visible) {
  outline-offset: -2px;
}
:deep(.markdown-body :is(h2, h3, a)[tabindex="-1"]:focus) {
  outline: none;
}
:deep(.markdown-body :is(h2, h3, a)[tabindex="-1"]:focus-visible) {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.whitepaper-detail-page :deep(.n-input__border) {
  border-color: #64748b !important;
}
.whitepaper-detail-page :deep(.n-input--focus .n-input__state-border) {
  border: 2px solid #67e8f9 !important;
  box-shadow: none !important;
}
.whitepaper-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.whitepaper-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (prefers-color-scheme: light) {
  .whitepaper-detail-page :deep(:is(a, button, [tabindex="0"]):focus-visible),
  .whitepaper-detail-page :is(a, button, [tabindex="0"]):focus-visible,
  :deep(.markdown-body :is(h2, h3, a)[tabindex="-1"]:focus-visible) {
    outline-color: #0369a1;
  }
  .whitepaper-detail-page :deep(.n-input--focus .n-input__state-border) {
    border-color: #0369a1 !important;
  }
  .whitepaper-detail-page [class~="border-slate-700"],
  .whitepaper-detail-page [class~="border-slate-800"]:is(a, button) {
    border-color: #64748b !important;
  }
  .whitepaper-detail-page :is(.text-slate-300, .text-slate-400, .text-slate-500) {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .whitepaper-detail-page :is(.text-cyan-200\/90, .text-cyan-300, .text-cyan-400, .wp-summary) {
    color: #155e75 !important;
    -webkit-text-fill-color: #155e75 !important;
  }
  .whitepaper-detail-page .text-amber-300 {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
  .whitepaper-detail-page .text-emerald-400 {
    color: #065f46 !important;
  }
  .whitepaper-detail-page [class~="bg-amber-500"]:is(button) {
    color: #020617 !important;
    -webkit-text-fill-color: #020617 !important;
    border-color: #92400e !important;
  }
  .whitepaper-detail-page :is(.wp-toc-item, .wp-volume-link):not([aria-current]):hover,
  .whitepaper-detail-page .wp-toc-toggle:hover,
  .whitepaper-detail-page .wp-font-button[aria-pressed="false"]:hover {
    background-color: #e2e8f0 !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
    border-color: #475569 !important;
  }
  .whitepaper-detail-page .wp-toc-item[class~="bg-amber-950/40"]:not([aria-current]):hover {
    background-color: #fde68a !important;
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
  .whitepaper-detail-page .wp-font-button[aria-pressed="true"] {
    background-color: #cffafe !important;
    border-color: #0e7490 !important;
  }
  .whitepaper-detail-page :deep(.n-input .n-input__placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
  }
  .whitepaper-detail-page :deep(.wp-header-actions .n-button--success-type),
  .whitepaper-detail-page :deep(.wp-header-actions .n-button--success-type .n-button__content),
  .whitepaper-detail-page :deep(.wp-header-actions .n-button--success-type .n-button__icon) {
    color: #065f46 !important;
    -webkit-text-fill-color: #065f46 !important;
  }
  .whitepaper-detail-page :deep(.n-button--info-type:not(.n-button--disabled)),
  .whitepaper-detail-page :deep(.n-button--info-type:not(.n-button--disabled) .n-button__content),
  .whitepaper-detail-page :deep(.n-button--info-type:not(.n-button--disabled) .n-button__icon) {
    color: #075985 !important;
    -webkit-text-fill-color: #075985 !important;
  }
  .whitepaper-detail-page .wp-error {
    background-color: #fff1f2;
    border-color: #be123c;
  }
  .whitepaper-detail-page .wp-error .text-red-300,
  .whitepaper-detail-page .wp-error .text-red-400 {
    color: #9f1239 !important;
  }
  :deep(.markdown-body h2.wp-markdown-title) {
    color: #0f172a;
    border-bottom-color: #0891b2;
  }
  :deep(.markdown-body h4),
  :deep(.markdown-body h5),
  :deep(.markdown-body h6),
  :deep(.markdown-body blockquote p) {
    color: #78350f !important;
  }
  :deep(.markdown-body a) {
    color: #0369a1;
  }
  :deep(.markdown-body a:hover) {
    color: #0c4a6e;
  }
  :deep(.markdown-body hr) {
    border-top-color: #94a3b8;
  }
  :deep(.markdown-body th) {
    border-color: #94a3b8;
  }
  :deep(.markdown-body td) {
    border-color: #cbd5e1;
  }
  :deep(.markdown-body tr:hover > td) {
    background-color: #eef6ff;
  }
}

@media (prefers-color-scheme: dark) {
  .whitepaper-detail-page [class~="border-slate-700"],
  .whitepaper-detail-page [class~="border-slate-800"]:is(a, button) {
    border-color: #64748b !important;
  }
  .whitepaper-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .whitepaper-detail-page .wp-font-button[aria-pressed="true"] {
    border-color: #22d3ee;
  }
  .whitepaper-detail-page .wp-error {
    border-color: #fb7185;
  }
  .whitepaper-detail-page .wp-error :is(.text-red-300, .text-red-400) {
    color: #fecdd3;
  }
  :deep(.markdown-body th),
  :deep(.markdown-body td) {
    border-color: #475569;
  }
  .whitepaper-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .whitepaper-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .whitepaper-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}

@media (max-width: 1023px) {
  .whitepaper-detail-page .wp-stats {
    text-align: left;
  }
}

@media (max-width: 900px) {
  .wp-header-actions :deep(.n-button) {
    height: auto;
    padding-top: 6px;
    padding-bottom: 6px;
    white-space: normal;
  }
  .wp-header-actions :deep(.n-button__icon) {
    flex-shrink: 0;
  }
  .wp-header-actions :deep(.n-button__content),
  .wp-prev-next :deep(.n-button__content) {
    min-width: 0;
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: left;
  }
}

@media (max-width: 768px), (pointer: coarse) {
  .whitepaper-detail-page :deep(.n-button) {
    height: auto;
    min-height: 44px;
    min-width: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
  .whitepaper-detail-page :is(.wp-volume-link, .wp-toc-item, .wp-control) {
    min-height: 44px;
    min-width: 44px;
    align-items: center;
  }
  .whitepaper-detail-page :deep(.wp-search.n-input) {
    min-height: 44px;
  }
  .whitepaper-detail-page :deep(.wp-search .n-input__input-el) {
    height: 44px;
    font-size: 16px;
  }
  .whitepaper-detail-page :deep(.wp-search .n-base-clear) {
    min-width: 32px;
    min-height: 44px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
  }
  .whitepaper-detail-page #whitepaper-toc:not(.max-h-80) {
    max-height: 13rem;
  }
  .whitepaper-detail-page #whitepaper-toc.max-h-80 {
    max-height: 24rem;
  }
  .whitepaper-detail-page .wp-toc-text {
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
    overflow-wrap: anywhere;
  }
}

@media (max-width: 767px) {
  .whitepaper-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .whitepaper-detail-page > :is(header, nav, section) {
    padding: 1rem;
  }
  .whitepaper-detail-page .wp-stats {
    padding: 1rem;
  }
  .whitepaper-detail-page :is(.wp-volumes, #whitepaper-toc) {
    gap: 0.5rem;
  }
  :deep(.markdown-body h2.wp-markdown-title) {
    font-size: 1.4rem;
  }
  :deep(.markdown-body h2:not(.wp-markdown-title)) {
    font-size: 1.25rem;
  }
  :deep(.markdown-body :is(ul, ol)) {
    padding-left: 1.25rem;
  }
  :deep(.markdown-body pre) {
    padding: 0.75rem;
  }
  :deep(.markdown-body th),
  :deep(.markdown-body td) {
    padding: 0.5rem 0.65rem;
    max-width: 18rem;
  }
  .wp-prev-next :deep(.n-button) {
    width: 100%;
  }
}

@media (prefers-reduced-motion: reduce) {
  .whitepaper-detail-page,
  .whitepaper-detail-page :deep(*),
  .whitepaper-detail-page :deep(*::before),
  .whitepaper-detail-page :deep(*::after) {
    transition: none !important;
    animation: none !important;
    scroll-behavior: auto !important;
  }
}
</style>
