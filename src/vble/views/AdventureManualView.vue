<template>
  <div class="adventure-manual" :style="{ '--manual-top': navHeight + 'px' }">
    <header class="manual-header">
      <div class="manual-header-text">
        <div class="manual-kicker">{{ manual.kicker }}</div>
        <h1>{{ manual.title }}</h1>
        <p>{{ manual.intro }}</p>
      </div>
      <span class="manual-emblem" aria-hidden="true">✧</span>
    </header>

    <div id="adventure-manual-contents" ref="contentsRef" class="manual-search-area" tabindex="-1">
      <div class="manual-search">
        <label for="adventure-manual-search" class="sr-label">搜索冒险手册</label>
        <input
          id="adventure-manual-search"
          name="adventure-manual-search"
          ref="searchRef"
          v-model="query"
          type="search"
          autocomplete="off"
          placeholder="搜索冒险手册，例如：精灵、存档、MP"
          @keydown.enter="onSearchEnter"
          @keydown.esc="onSearchEscape"
        />
        <button v-if="query" type="button" class="manual-button" @click="clearSearch">显示全文</button>
      </div>
      <div class="manual-search-status">
        <span aria-live="polite" aria-atomic="true">
          <template v-if="terms.length">找到 {{ visibleSections.length }} 个匹配章节</template>
          <template v-else>共 {{ manual.chapters.length }} 章及{{ manual.keys }}</template>
        </span>
        <span v-if="terms.length && matchCount" class="manual-match-nav" role="group" aria-label="搜索匹配项导航">
          <button type="button" class="manual-button" @click="moveMatch(-1)">上一处</button>
          <span>{{ matchCursor + 1 }} / {{ matchCount }}</span>
          <button type="button" class="manual-button" @click="moveMatch(1)">下一处</button>
        </span>
      </div>
    </div>

    <div class="manual-downloads" role="group" aria-label="下载冒险手册">
      <button type="button" class="manual-button manual-download-primary" data-download="html" @click="downloadFull('html')">
        ↓ 下载完整离线 HTML
      </button>
      <button type="button" class="manual-button" data-download="md" @click="downloadFull('md')">
        ↓ 下载完整 Markdown
      </button>
      <button type="button" class="manual-button" data-download="zip" @click="downloadFull('zip')">
        ↓ 打包下载 ZIP
      </button>
      <span class="manual-download-status" role="status" aria-live="polite">{{ downloadStatus }}</span>
    </div>

    <div class="manual-layout">
      <aside class="manual-sidebar">
        <nav ref="sidebarRef" class="manual-nav" aria-label="冒险手册目录" :tabindex="isNarrow ? undefined : 0" @keydown.esc="closeMobileToc">
          <button
            type="button"
            class="manual-toc-toggle"
            :aria-expanded="tocOpen"
            aria-controls="adventure-manual-toc"
            @click="toggleToc"
          >
            <span>{{ manual.contents }}</span>
            <span class="manual-current">{{ activeTitle }}</span>
            <span class="manual-toc-state" aria-hidden="true">{{ tocOpen ? '收起 ▴' : '展开 ▾' }}</span>
          </button>
          <strong class="manual-toc-title">{{ manual.contents }}</strong>
          <div
            id="adventure-manual-toc"
            class="manual-toc"
            :class="{ 'is-open': tocOpen }"
            :tabindex="isNarrow && tocOpen ? 0 : undefined"
            :role="isNarrow && tocOpen ? 'region' : undefined"
            :aria-label="isNarrow && tocOpen ? '冒险手册目录列表' : undefined"
          >
            <a
              v-for="section in visibleSections"
              :key="section.id"
              :href="chapterHref(section.id)"
              :class="{ active: activeId === section.id }"
              :aria-current="activeId === section.id ? 'location' : undefined"
              :data-toc="section.id"
              @click="onChapterClick($event, section.id)"
            >
              <b>{{ section.number }}</b>
              <span><template v-for="(part, pi) in splitText(section.title)" :key="pi"><mark v-if="part.hit">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></span>
            </a>
          </div>
        </nav>
      </aside>

      <article ref="articleRef" class="manual-article">
        <div v-if="!visibleSections.length" class="manual-empty">
          <p>没有找到与「{{ query.trim() }}」相关的内容。</p>
          <button type="button" class="manual-button" @click="clearSearch">显示全文</button>
        </div>

        <section
          v-for="section in visibleSections"
          :id="'adventure-manual-' + section.id"
          :key="section.id"
          class="manual-section"
          :data-section="section.id"
          :aria-labelledby="'adventure-manual-heading-' + section.id"
          tabindex="-1"
        >
          <h2 :id="'adventure-manual-heading-' + section.id" tabindex="-1">
            <b v-if="section.id !== 'keys'">{{ section.number }}</b>
            <span><template v-for="(part, pi) in splitText(section.title)" :key="pi"><mark v-if="part.hit">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></span>
          </h2>
          <p><template v-for="(part, pi) in splitText(section.body)" :key="pi"><mark v-if="part.hit">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></p>
          <ol v-if="section.tips.length">
            <li v-for="(tip, ti) in section.tips" :key="ti">
              <template v-for="(part, pi) in splitText(tip)" :key="pi"><mark v-if="part.hit">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template>
            </li>
          </ol>
          <pre v-if="section.controls" class="manual-controls" tabindex="0" role="region" :aria-label="section.title"><template v-for="(part, pi) in splitText(section.controls)" :key="pi"><mark v-if="part.hit">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></pre>
          <div class="manual-section-footer">
            <button type="button" class="manual-back" @click="backToContents">{{ manual.back }}</button>
            <div class="manual-section-actions">
              <button type="button" class="manual-copy manual-chapter-download" data-format="md" :title="'下载本章 Markdown：' + section.title" :aria-label="(downloadedChapter === section.id + ':md' ? '已下载 Markdown：' : '下载本章 Markdown：') + section.title" @click="downloadChapter(section.id, 'md')">
                {{ downloadedChapter === section.id + ':md' ? '已下载 Markdown' : '↓ 下载本章' }}
              </button>
              <button type="button" class="manual-copy manual-chapter-download" data-format="html" :title="'下载本章离线 HTML：' + section.title" :aria-label="(downloadedChapter === section.id + ':html' ? '已下载 HTML：' : '下载本章 HTML：') + section.title" @click="downloadChapter(section.id, 'html')">
                {{ downloadedChapter === section.id + ':html' ? '已下载 HTML' : '↓ 本章 HTML' }}
              </button>
              <button type="button" class="manual-copy" :aria-label="(copiedId === section.id ? '已复制链接：' : '复制本章链接：') + section.title" @click="copyChapter(section.id)">
                {{ copiedId === section.id ? '已复制链接' : '复制本章链接' }}
              </button>
            </div>
          </div>
        </section>
      </article>
    </div>

    <div class="sr-label" role="status" aria-live="polite">{{ copiedId ? '已复制链接' : '' }}</div>

    <button
      v-if="showFloatingBack"
      ref="floatingBackRef"
      type="button"
      class="manual-floating-back"
      :class="{ 'is-yielding': floatingBackYields }"
      :aria-hidden="floatingBackYields ? 'true' : undefined"
      :tabindex="floatingBackYields ? -1 : undefined"
      @click="backToContents"
    >{{ manual.back }}</button>
  </div>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import manual from '../data/adventureManual.json'
import { chapterDownload, fullDownload, saveManualDownload } from '../utils/adventureManualExport'

interface ManualSection {
  id: string
  number: string
  title: string
  body: string
  tips: string[]
  controls?: string
}

const route = useRoute()
const router = useRouter()
const query = ref('')
const tocOpen = ref(false)
const isNarrow = ref(false)
let disposed = false
const navHeight = ref(110)
const activeId = ref(manual.chapters[0]?.id ?? 'keys')
const contentsRef = ref<HTMLElement | null>(null)
const searchRef = ref<HTMLInputElement | null>(null)
const sidebarRef = ref<HTMLElement | null>(null)
const articleRef = ref<HTMLElement | null>(null)
const showFloatingBack = ref(false)
const floatingBackRef = ref<HTMLButtonElement | null>(null)
const floatingBackYields = ref(false)
let floatingBackSize = { width: 116, height: 46 }
watch(showFloatingBack, async visible => {
  if (!visible) return
  await nextTick()
  onScroll()
})
const copiedId = ref('')
const matchCount = ref(0)
const matchCursor = ref(-1)

let copyTimer: number | undefined
let initialTimer: number | undefined
let frame = 0
let observer: ResizeObserver | undefined
let siteNav: HTMLElement | null = null
let scrollLockUntil = 0

const sections: ManualSection[] = [
  ...manual.chapters.map((chapter, index) => ({
    ...chapter,
    number: String(index + 1).padStart(2, '0')
  })),
  {
    id: 'keys',
    number: '⌨',
    title: manual.keys,
    body: manual.keys_note,
    tips: [],
    controls: manual.controls
  }
]

const terms = computed(() => {
  const words = query.value.trim().split(/\s+/).filter(Boolean)
  return Array.from(new Set(words.map(word => word.toLowerCase())))
})

const visibleSections = computed(() => {
  if (!terms.value.length) return sections
  return sections.filter(section => {
    const text = [section.title, section.body, ...section.tips, section.controls ?? ''].join('\n').toLowerCase()
    return terms.value.every(term => text.includes(term))
  })
})

const activeTitle = computed(() => sections.find(section => section.id === activeId.value)?.title ?? '')

function splitText(text: string): { text: string; hit: boolean }[] {
  if (!terms.value.length) return [{ text, hit: false }]
  const lower = text.toLowerCase()
  const flags = new Array<boolean>(text.length).fill(false)
  for (const term of terms.value) {
    let index = lower.indexOf(term)
    while (index !== -1) {
      for (let i = index; i < index + term.length; i++) flags[i] = true
      index = lower.indexOf(term, index + term.length)
    }
  }
  const parts: { text: string; hit: boolean }[] = []
  for (let i = 0; i < text.length; i++) {
    const last = parts[parts.length - 1]
    if (last && last.hit === flags[i]) last.text += text[i]
    else parts.push({ text: text[i], hit: flags[i] })
  }
  return parts
}

function chapterHref(id: string) {
  return router.resolve({ path: '/vble/manual', query: { chapter: id } }).href
}

function behavior(): ScrollBehavior {
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth'
}

function scrollToElement(el: HTMLElement, smooth = true) {
  const top = window.scrollY + el.getBoundingClientRect().top - navHeight.value - 16
  window.scrollTo({ top: Math.max(0, top), behavior: smooth ? behavior() : 'auto' })
}

let internalChapter: string | undefined

function cancelInitialJump() {
  window.clearTimeout(initialTimer)
  initialTimer = undefined
}

async function goToChapter(id: string, updateUrl = true, smooth = true, focus = false) {
  if (disposed || !sections.some(section => section.id === id)) return
  cancelInitialJump()
  if (!visibleSections.value.some(section => section.id === id)) {
    query.value = ''
    await nextTick()
  }
  tocOpen.value = false
  await nextTick()
  if (disposed) return
  const el = document.getElementById('adventure-manual-' + id)
  if (!el) return
  activeId.value = id
  scrollLockUntil = Date.now() + (smooth ? 900 : 100)
  scrollToElement(el, smooth)
  if (focus) document.getElementById('adventure-manual-heading-' + id)?.focus({ preventScroll: true })
  if (updateUrl && route.query.chapter !== id) {
    internalChapter = id
    try {
      await router.replace({ path: '/vble/manual', query: { ...route.query, chapter: id } })
      await nextTick()
    } finally {
      if (internalChapter === id) internalChapter = undefined
    }
  }
}

function onChapterClick(event: MouseEvent, id: string) {
  if (event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
  event.preventDefault()
  void goToChapter(id, true, true, true)
}

function toggleToc() {
  cancelInitialJump()
  tocOpen.value = !tocOpen.value
}

function closeMobileToc(event: KeyboardEvent) {
  if (!isNarrow.value || !tocOpen.value || event.isComposing) return
  event.preventDefault()
  tocOpen.value = false
  sidebarRef.value?.querySelector<HTMLButtonElement>('.manual-toc-toggle')?.focus({ preventScroll: true })
}

async function backToContents() {
  cancelInitialJump()
  if (window.matchMedia('(max-width: 800px)').matches) tocOpen.value = true
  await nextTick()
  if (contentsRef.value) scrollToElement(contentsRef.value)
  contentsRef.value?.focus({ preventScroll: true })
}

function clearSearch() {
  query.value = ''
  searchRef.value?.focus({ preventScroll: true })
}

function onSearchEscape(event: KeyboardEvent) {
  if (event.isComposing) return
  query.value = ''
}

function moveMatch(direction: number) {
  const marks = Array.from(articleRef.value?.querySelectorAll<HTMLElement>('mark') ?? [])
  matchCount.value = marks.length
  if (!marks.length) return
  marks.forEach(mark => mark.classList.remove('current-match'))
  if (matchCursor.value < 0) {
    matchCursor.value = direction > 0 ? 0 : marks.length - 1
  } else {
    matchCursor.value = (matchCursor.value + direction + marks.length) % marks.length
  }
  const mark = marks[matchCursor.value]
  mark.classList.add('current-match')
  const container = mark.closest<HTMLElement>('pre')
  if (container && container.scrollWidth > container.clientWidth) {
    const outer = container.getBoundingClientRect()
    const inner = mark.getBoundingClientRect()
    if (inner.left < outer.left) container.scrollLeft -= outer.left - inner.left + 8
    else if (inner.right > outer.right) container.scrollLeft += inner.right - outer.right + 8
  }
  scrollLockUntil = Date.now() + (behavior() === 'smooth' ? 900 : 100)
  const section = mark.closest<HTMLElement>('[data-section]')
  if (section?.dataset.section) activeId.value = section.dataset.section
  const top = mark.getBoundingClientRect().top
  window.scrollTo({
    top: Math.max(0, window.scrollY + top - Math.max(navHeight.value + 40, window.innerHeight / 3)),
    behavior: behavior()
  })
}

function onSearchEnter(event: KeyboardEvent) {
  if (event.isComposing || event.keyCode === 229) return
  if (terms.value.length) moveMatch(event.shiftKey ? -1 : 1)
}

const downloadStatus = ref('')
const downloadedChapter = ref('')
let downloadTimer: number | undefined

function feedbackDownload(message: string, chapter = '') {
  if (disposed) return
  downloadStatus.value = message
  downloadedChapter.value = chapter
  window.clearTimeout(downloadTimer)
  downloadTimer = window.setTimeout(() => {
    downloadStatus.value = ''
    downloadedChapter.value = ''
  }, 2500)
}

function downloadFull(format: 'html' | 'md' | 'zip') {
  try {
    const file = fullDownload(format)
    saveManualDownload(file)
    feedbackDownload('已开始下载：' + file.name)
  } catch {
    feedbackDownload('下载失败，请重试')
  }
}

function downloadChapter(id: string, format: 'html' | 'md') {
  try {
    const file = chapterDownload(id, format)
    saveManualDownload(file)
    feedbackDownload('已开始下载：' + file.name, id + ':' + format)
  } catch {
    feedbackDownload('下载失败，请重试')
  }
}

let copyRequest = 0
async function copyChapter(id: string) {
  const request = ++copyRequest
  const url = new URL(chapterHref(id), window.location.href).href
  try {
    await navigator.clipboard.writeText(url)
    if (disposed || request !== copyRequest) return
    copiedId.value = id
    window.clearTimeout(copyTimer)
    copyTimer = window.setTimeout(() => { copiedId.value = '' }, 1800)
  } catch {
    if (disposed || request !== copyRequest) return
    window.clearTimeout(copyTimer)
    copiedId.value = ''
    window.prompt('复制本章链接', url)
  }
}

function updateScroll() {
  frame = 0
  if (contentsRef.value) {
    const pastContents = contentsRef.value.getBoundingClientRect().bottom < navHeight.value
    // Hide the floating button once the site footer scrolls up to it, so footer links stay readable and clickable.
    const footer = document.querySelector<HTMLElement>('.vble-layout > footer')
    const footerReached = !!footer && footer.getBoundingClientRect().top < window.innerHeight - 64
    showFloatingBack.value = pastContents && !footerReached

    // The footer has its own inline sharing controls; keep its links clear of the floating share button.
    const share = document.querySelector<HTMLElement>('.share-fab-trigger')
    const shareTop = share ? share.getBoundingClientRect().top : window.innerHeight - 120
    const shareFooterReached = !!footer && footer.getBoundingClientRect().top < shareTop + 8
    document.documentElement.classList.toggle('adventure-manual-footer', shareFooterReached)

    // On narrow screens, let the floating button yield to chapter-end actions, which include their own return button.
    let yields = false
    if (showFloatingBack.value && window.matchMedia('(max-width: 800px)').matches) {
      if (floatingBackRef.value) {
        const r = floatingBackRef.value.getBoundingClientRect()
        if (r.width && r.height) floatingBackSize = { width: r.width, height: r.height }
      }
      const left = 12, right = left + floatingBackSize.width
      const bottom = window.innerHeight - 20, top = bottom - floatingBackSize.height
      const gap = 8
      for (const el of articleRef.value?.querySelectorAll<HTMLElement>('.manual-section-footer button') ?? []) {
        const r = el.getBoundingClientRect()
        if (r.width && r.height && r.right > left - gap && r.left < right + gap && r.bottom > top - gap && r.top < bottom + gap) {
          yields = true
          break
        }
      }
    }
    floatingBackYields.value = yields
  }
  if (Date.now() < scrollLockUntil) return
  const elements = Array.from(articleRef.value?.querySelectorAll<HTMLElement>('[data-section]') ?? [])
  if (!elements.length) return
  let current = elements[0].dataset.section ?? activeId.value
  for (const el of elements) {
    if (el.getBoundingClientRect().top <= navHeight.value + 40) {
      current = el.dataset.section ?? current
    } else {
      break
    }
  }
  const last = elements[elements.length - 1]
  const lastRect = last.getBoundingClientRect()
  if (lastRect.top < window.innerHeight && lastRect.bottom <= window.innerHeight && lastRect.top > navHeight.value) {
    current = last.dataset.section ?? current
  }
  const atBottom = window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4
  if (atBottom && last.getBoundingClientRect().top < window.innerHeight) {
    current = last.dataset.section ?? current
  }
  activeId.value = current
}

function onScroll() {
  if (!disposed && !frame) frame = window.requestAnimationFrame(updateScroll)
}

function releaseScrollLock() {
  scrollLockUntil = 0
}

function measureNav() {
  isNarrow.value = window.matchMedia('(max-width: 800px)').matches
  if (siteNav) navHeight.value = Math.ceil(siteNav.getBoundingClientRect().height)
}

function onResize() {
  measureNav()
  onScroll()
}

function onKeydown(event: KeyboardEvent) {
  // Keep native browser find available across the complete manual.
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'f' && query.value) {
    query.value = ''
  }
}

watch(query, () => {
  if (disposed) return
  cancelInitialJump()
  articleRef.value?.querySelectorAll('mark.current-match').forEach(mark => mark.classList.remove('current-match'))
  matchCount.value = articleRef.value?.querySelectorAll('mark').length ?? 0
  matchCursor.value = -1
  if (!visibleSections.value.some(section => section.id === activeId.value)) {
    activeId.value = visibleSections.value[0]?.id ?? ''
  }
}, { flush: 'post' })

watch(activeId, async id => {
  await nextTick()
  const sidebar = sidebarRef.value
  if (!sidebar || window.matchMedia('(max-width: 800px)').matches) return
  const link = Array.from(sidebar.querySelectorAll<HTMLElement>('[data-toc]')).find(el => el.dataset.toc === id)
  if (!link) return
  const outer = sidebar.getBoundingClientRect()
  const inner = link.getBoundingClientRect()
  if (inner.top < outer.top) sidebar.scrollTop -= outer.top - inner.top + 8
  else if (inner.bottom > outer.bottom) sidebar.scrollTop += inner.bottom - outer.bottom + 8
})

watch(() => route.query.chapter, chapter => {
  if (route.name !== 'VbleAdventureManual') return
  cancelInitialJump()
  if (typeof chapter !== 'string') return
  if (internalChapter === chapter) {
    internalChapter = undefined
    return
  }
  const target = document.getElementById('adventure-manual-' + chapter)
  if (chapter !== activeId.value || !target) void goToChapter(chapter, false)
})

onMounted(() => {
  document.documentElement.classList.add('adventure-manual-active')
  document.body.classList.add('adventure-manual-active')
  siteNav = document.querySelector<HTMLElement>('.vble-layout > header')
  measureNav()
  if (siteNav && typeof ResizeObserver !== 'undefined') {
    observer = new ResizeObserver(measureNav)
    observer.observe(siteNav)
  }
  window.addEventListener('scroll', onScroll, { passive: true })
  window.addEventListener('resize', onResize)
  window.addEventListener('wheel', releaseScrollLock, { passive: true })
  window.addEventListener('touchstart', releaseScrollLock, { passive: true })
  window.addEventListener('keydown', onKeydown)
  if (typeof route.query.chapter === 'string') {
    initialTimer = window.setTimeout(() => {
      if (typeof route.query.chapter === 'string') {
        void goToChapter(route.query.chapter, false, false)
      }
    }, 300)
  }
  onScroll()
})

onBeforeUnmount(() => {
  disposed = true
  document.documentElement.classList.remove('adventure-manual-active')
  document.documentElement.classList.remove('adventure-manual-footer')
  document.body.classList.remove('adventure-manual-active')
  observer?.disconnect()
  window.removeEventListener('scroll', onScroll)
  window.removeEventListener('resize', onResize)
  window.removeEventListener('wheel', releaseScrollLock)
  window.removeEventListener('touchstart', releaseScrollLock)
  window.removeEventListener('keydown', onKeydown)
  window.clearTimeout(copyTimer)
  window.clearTimeout(downloadTimer)
  window.clearTimeout(initialTimer)
  if (frame) window.cancelAnimationFrame(frame)
})
</script>

<style scoped>
.adventure-manual {
  --m-bg: #0b1325;
  --m-surface: #14223b;
  --m-text: #e4ebf6;
  --m-muted: #c3d4e7;
  --m-heading: #ffe1a1;
  --m-accent: #8fe2e5;
  --m-border: #475a73;
  --m-control-border: #7186a0;
  --m-focus: #8fe2e5;
  --m-active: #1d354d;
  --m-mark: #ffe08a;
  --m-mark-text: #231b05;
  max-width: 1200px;
  margin: 0 auto;
  background: var(--m-bg);
  color: var(--m-text);
  border: 1px solid var(--m-border);
  border-radius: 16px;
  font: 17px/1.85 system-ui, 'PingFang SC', 'Microsoft YaHei', sans-serif;
  overflow-wrap: anywhere;
  min-width: 0;
}
.adventure-manual *, .adventure-manual *::before, .adventure-manual *::after { box-sizing: border-box; }
.manual-header {
  position: relative;
  padding: 42px 40px;
  border-bottom: 1px solid #56543f;
  border-radius: 15px 15px 0 0;
  background: radial-gradient(ellipse at 80% 120%, #254969, transparent 70%), #101c34;
  color: #e4ebf6;
  overflow: hidden;
}
.manual-header-text { position: relative; z-index: 1; max-width: 78%; }
.manual-kicker { color: #ffe1a1; font-size: 13px; letter-spacing: .18em; font-weight: 600; }
.manual-header h1 { font: 700 clamp(2.15rem, 5vw, 3.2rem)/1.35 serif; letter-spacing: .12em; margin: .2em 0; color: #ffe1a1; }
.manual-header p { margin: 6px 0 0; color: #c3d4e7; }
.manual-emblem {
  position: absolute; right: 6%; top: 50%;
  transform: translateY(-50%) rotate(12deg);
  display: grid; place-items: center;
  border: 1px solid #e3cd9177;
  outline: 1px dashed #e3cd9166;
  outline-offset: 12px;
  border-radius: 50%;
  width: 128px; height: 128px;
  font: 108px/1 serif; color: #f7d997;
}
.manual-search-area { padding: 24px 32px 0; outline: none; }
.manual-search { display: flex; gap: 10px; align-items: center; }
.manual-search input {
  flex: 1; min-width: 0; width: 100%;
  padding: 12px 16px;
  border: 1px solid var(--m-control-border);
  border-radius: 10px;
  background: var(--m-surface);
  color: var(--m-text);
  font: inherit; font-size: 16px;
}
.manual-search input::placeholder { color: var(--m-muted); opacity: 1; }
.sr-label { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0,0,0,0); white-space: nowrap; border: 0; }
.manual-search-status { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; margin-top: 8px; color: var(--m-muted); font-size: 14px; }
.manual-match-nav { display: inline-flex; align-items: center; gap: 8px; }
.manual-button {
  cursor: pointer; flex-shrink: 0;
  border: 1px solid var(--m-control-border); border-radius: 8px;
  background: var(--m-surface); color: var(--m-accent);
  padding: 5px 12px; font-size: 14px; line-height: 1.6;
}
.manual-button:hover { border-color: var(--m-accent); background: var(--m-active); }
.manual-button { max-width: 100%; min-height: 36px; }
.manual-match-nav { flex-wrap: wrap; max-width: 100%; }
.manual-search-status { min-width: 0; }
.manual-download-status { overflow-wrap: anywhere; }
.manual-downloads { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; padding: 16px 32px 0; }
.manual-downloads .manual-button { padding: 8px 14px; }
.manual-downloads .manual-download-primary { background: var(--m-active); border-color: var(--m-accent); font-weight: 600; }
.manual-download-status { color: var(--m-muted); font-size: 13px; min-width: 0; }
.manual-section-actions { display: flex; flex-wrap: wrap; justify-content: flex-end; align-items: center; gap: 8px 18px; }
.manual-layout { display: grid; grid-template-columns: 246px minmax(0, 1fr); gap: clamp(28px, 5vw, 72px); padding: 24px 32px 96px; }
.manual-sidebar { min-width: 0; }
.manual-nav {
  position: sticky;
  top: calc(var(--manual-top) + 16px);
  max-height: calc(100vh - var(--manual-top) - 92px);
  max-height: calc(100dvh - var(--manual-top) - 92px);
  overflow-y: auto;
  overscroll-behavior: contain;
  padding: 0 10px 24px 0;
}
.manual-toc-title { display: block; color: var(--m-heading); letter-spacing: .2em; margin-bottom: 12px; }
.manual-toc-toggle { display: none; }
.manual-toc a {
  display: flex; align-items: baseline; gap: 10px;
  padding: 8px 10px;
  font-size: 15px; line-height: 1.5;
  color: var(--m-text); text-decoration: none;
  border-bottom: 1px solid var(--m-border);
  border-left: 3px solid transparent;
}
.manual-toc a:hover, .manual-toc a.active { background: var(--m-active); color: var(--m-heading); border-left-color: var(--m-accent); }
.manual-toc a.active { font-weight: 700; }
.manual-toc b { flex: 0 0 24px; }
.manual-toc a span, .manual-section h2 span { min-width: 0; }
.manual-toc a.active { background: var(--m-active); color: var(--m-heading); }
.manual-section ol, .manual-section pre { border-left-color: var(--m-accent); }
b, li::marker { color: var(--m-accent); font-weight: 600; font-variant-numeric: tabular-nums; }
.manual-article { min-width: 0; }
.manual-section { padding-bottom: 28px; margin-bottom: 32px; border-bottom: 1px solid var(--m-border); outline: none; }
.manual-section:last-child { margin-bottom: 0; border-bottom: 0; padding-bottom: 0; }
.manual-section h2 { display: flex; align-items: baseline; gap: 16px; color: var(--m-heading); font-size: 1.5rem; font-weight: 700; line-height: 1.5; margin: 0 0 .65em; }
.manual-section h2 b { font-size: 1.1rem; }
.manual-section p { margin: 0 0 1em; }
.manual-section ol, .manual-section pre {
  padding: 18px 26px 18px 48px;
  background: var(--m-surface);
  border-left: 3px solid var(--m-accent);
  border-radius: 0 10px 10px 0;
  margin: 0 0 14px;
}
.manual-section ol { list-style-type: decimal; }
.manual-section li { display: list-item; padding-left: 6px; }
.manual-section li + li { margin-top: 10px; }
.manual-section pre { padding-left: 24px; white-space: pre-wrap; font: inherit; max-width: 100%; overflow: auto; color: var(--m-text); }
.manual-section-footer { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; }
.manual-back, .manual-copy { cursor: pointer; background: none; border: 0; padding: 2px 0; color: var(--m-accent); font-size: .86rem; }
.manual-back:hover, .manual-copy:hover { text-decoration: underline; text-underline-offset: 5px; }
.adventure-manual :focus-visible,
.adventure-manual .manual-search-area:focus-visible,
.adventure-manual .manual-section:focus-visible { outline: 2px solid var(--m-focus); outline-offset: 3px; }
.adventure-manual .manual-nav:focus-visible,
.adventure-manual .manual-toc:focus-visible,
.adventure-manual .manual-toc a:focus-visible,
.adventure-manual .manual-toc-toggle:focus-visible { outline-offset: -3px; }
.manual-section h2 { border-radius: 4px; }
mark { background: var(--m-mark); color: var(--m-mark-text); border-radius: 3px; padding: 0 1px; }
mark.current-match { background: #fdba74; color: #231b05; outline: 2px solid #fdba74; outline-offset: 1px; font-weight: 700; }
@media (prefers-color-scheme: light) {
  mark.current-match { background: #fdba74; color: #231b05; outline-color: #9a3412; }
}
.manual-empty { padding: 24px; background: var(--m-surface); border-radius: 10px; }
.manual-empty p { margin-bottom: 12px; }
.manual-floating-back.is-yielding { visibility: hidden; pointer-events: none; }
.manual-floating-back {
  position: fixed; left: 20px; bottom: 20px; z-index: 900;
  padding: 9px 16px; border-radius: 999px;
  border: 1px solid var(--m-border);
  background: var(--m-surface); color: var(--m-accent);
  box-shadow: 0 4px 18px rgba(0,0,0,.25);
  cursor: pointer; font-size: 14px;
}
.manual-floating-back:hover { border-color: var(--m-accent); background: var(--m-active); }
@media (prefers-color-scheme: light) {
  .adventure-manual {
    --m-bg: #ffffff;
    --m-surface: #f1f5f9;
    --m-text: #1e293b;
    --m-muted: #475569;
    --m-heading: #854d0e;
    --m-accent: #155e75;
    --m-border: #b8c5d5;
    --m-control-border: #64748b;
    --m-focus: #1d4ed8;
    --m-active: #cffafe;
    --m-mark: #fde68a;
    --m-mark-text: #422006;
  }
}
/* Tablet / desktop: keep the floating back button aligned above the bottom edge. */
@media (min-width: 768px) and (max-width: 1339px) {
  .manual-floating-back { bottom: 20px; }
}
@media (max-width: 800px) {
  .manual-header { padding: 28px 20px; }
  .manual-header-text { max-width: none; }
  .manual-emblem { display: none; }
  .manual-search-area { padding: 18px 16px 0; }
  .manual-downloads { display: grid; align-items: stretch; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; padding: 14px 16px 0; }
  .manual-downloads .manual-button { padding: 8px 6px; font-size: 13px; }
  .manual-downloads .manual-download-primary, .manual-download-status { grid-column: 1 / -1; }
  .manual-download-status:empty { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  .manual-section-actions { justify-content: flex-start; gap: 8px 14px; }
  .manual-layout { display: block; padding: 16px 16px 88px; }
  .manual-sidebar { margin-bottom: 28px; }
  .manual-nav { position: static; max-height: none; overflow: visible; padding: 0; border: 1px solid var(--m-border); border-radius: 10px; background: var(--m-surface); }
  .manual-toc-title { display: none; }
  .manual-toc-toggle { display: flex; align-items: center; gap: 10px; width: 100%; padding: 12px 14px; background: transparent; border: 0; border-radius: 9px; color: var(--m-heading); font-size: 15px; text-align: left; cursor: pointer; }
  .manual-toc-toggle:hover { background: var(--m-active); }
  .manual-current { flex: 1; min-width: 0; color: var(--m-muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .manual-toc { display: none; padding: 0 8px 8px; max-height: 60vh; overflow-y: auto; }
  .manual-toc.is-open { display: block; }
  .manual-section h2 { font-size: 1.3rem; gap: 10px; }
  .manual-section ol { padding: 16px 14px 16px 36px; }
  .manual-section pre { padding: 16px; }
  .manual-floating-back { left: 12px; bottom: 20px; }
}
@media (max-width: 480px) {
  .manual-header { padding: 22px 16px; }
  .manual-kicker { letter-spacing: .08em; }
  .manual-header h1 { font-size: 2rem; letter-spacing: .06em; }
  .manual-search { flex-wrap: wrap; gap: 8px; }
  .manual-search .manual-button { padding-inline: 8px; white-space: nowrap; }
  .manual-match-nav { width: 100%; justify-content: space-between; }
  .manual-match-nav .manual-button { white-space: nowrap; }
  .manual-toc-toggle { padding: 12px 10px; gap: 8px; }
  .manual-toc-toggle > span:first-child, .manual-toc-state { flex-shrink: 0; white-space: nowrap; }
  .manual-section-footer { align-items: center; }
  .manual-section-actions { width: 100%; }
}
@media (max-width: 800px) {
  .manual-back, .manual-copy { min-height: 36px; padding: 6px 2px; text-align: left; }
  .manual-toc { max-height: min(60dvh, 60vh); }
  .manual-search input { flex-basis: 0; min-width: 0; }
}
@media (min-width: 801px) {
  .manual-nav { max-height: max(12rem, calc(100dvh - var(--manual-top) - 92px)); padding-top: 3px; padding-left: 3px; }
}
@media (prefers-reduced-motion: reduce) {
  .adventure-manual,
  .adventure-manual *,
  .adventure-manual *::before,
  .adventure-manual *::after {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}
@media print {
  .adventure-manual { background: white; color: black; border: 0; }
  .manual-sidebar, .manual-search-area, .manual-downloads, .manual-section-footer, .manual-floating-back { display: none !important; }
  .manual-layout { display: block; padding: 16px 0; }
  .manual-section { break-inside: avoid; }
}
</style>

<style>
/* The site's overflow-x: hidden otherwise prevents sticky navigation. */
html.adventure-manual-active,
body.adventure-manual-active {
  overflow-x: clip !important;
}

/* On the manual page, tuck the floating share button into a compact bottom-right icon
   above GlobalMusicPlayer so it never covers the left TOC or "返回目录 ↑" buttons. */
@media screen {
  html.adventure-manual-active .share-fab {
    left: auto;
    right: 0.75rem;
    bottom: 4.75rem;
    align-items: flex-end;
  }
  html.adventure-manual-active .share-fab-trigger {
    width: 44px;
    height: 44px;
    padding: 0;
    justify-content: center;
    gap: 0;
  }
  html.adventure-manual-active .share-fab-label,
  html.adventure-manual-active .share-fab-count {
    display: none;
  }
  html.adventure-manual-active.adventure-manual-footer .share-fab {
    visibility: hidden;
    pointer-events: none;
  }
}

/* Short viewports: place sharing to the left of the vertically centered right-side dock. */
@media screen and (min-width: 768px) and (max-height: 735px) {
  html.adventure-manual-active .share-fab {
    right: 70px;
  }
}
</style>

<style>
@media (prefers-color-scheme: light) {
  .adventure-manual .manual-header {
    background: linear-gradient(120deg, #fffbeb, #f0fdfa) !important;
    border-color: #d6c49b;
  }
  .adventure-manual .manual-header h1,
  .adventure-manual .manual-header .manual-kicker,
  .adventure-manual .manual-header .manual-emblem {
    color: #854d0e !important;
    -webkit-text-fill-color: #854d0e !important;
  }
  .adventure-manual .manual-header p {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .adventure-manual .manual-emblem {
    border-color: rgba(133, 77, 14, 0.35);
    outline-color: rgba(133, 77, 14, 0.25);
  }
}
</style>
