<template>
  <div class="lt-page">
    <nav class="lt-breadcrumb" aria-label="页面位置导航">
      <router-link to="/vble" class="lt-crumb-link">首页</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <router-link to="/vble/modifier" class="lt-crumb-link">属性修改器</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <router-link to="/vble/local-tools" class="lt-crumb-link">本地修改器列表</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <span class="lt-crumb-current">{{ tool ? tool.name : '未找到该工具' }}</span>
    </nav>

    <section v-if="!tool" class="lt-not-found" aria-labelledby="lt-not-found-title">
      <h1 id="lt-not-found-title" class="lt-title">未找到本地修改器工具</h1>
      <p class="lt-subtitle">
        没有名为「{{ slug }}」的本地修改器工具。请返回本地修改器列表，从卡片进入对应工具的详情与编译指南。
      </p>
      <div class="lt-link-row">
        <router-link to="/vble/local-tools" class="lt-btn lt-btn-primary">返回本地修改器列表</router-link>
      </div>
    </section>

    <template v-else>
      <header class="lt-detail-head">
        <div class="lt-badges">
          <span class="lt-tag" :class="tool.stackTone === 'python' ? 'lt-tag-python' : 'lt-tag-go'">
            {{ tool.stackTags.join(' · ') }}
          </span>
          <span class="lt-meta-size">{{ tool.packageMeta }}</span>
        </div>
        <h1 class="lt-title">{{ tool.name }}</h1>
        <div class="lt-detail-meta">
          <button
            type="button"
            class="lt-version-trigger"
            :id="'lt-version-btn-' + tool.slug"
            :aria-label="'查看 ' + tool.name + ' 的版本历史，当前版本 ' + tool.latestVersion"
            aria-haspopup="dialog"
            @click="openVersions($event)"
          >
            {{ tool.latestVersion }}
            <span class="lt-version-trigger-hint">版本历史</span>
          </button>
          <span class="lt-updated">最新更新：<time :datetime="tool.updatedAt">{{ tool.updatedAt }}</time></span>
        </div>
        <p class="lt-subtitle">{{ tool.summary }}</p>
        <div class="lt-link-row">
          <a :href="localToolZipUrl(tool)" :download="tool.zipFile" class="lt-btn lt-btn-primary">下载 {{ tool.zipFile }}</a>
          <a :href="tool.githubUrl" target="_blank" rel="noopener noreferrer" class="lt-btn lt-btn-outline">GitHub 源码目录</a>
          <router-link to="/vble/local-tools" class="lt-btn lt-btn-secondary">返回列表</router-link>
        </div>
      </header>

      <!-- 功能更新与对应截图 -->
      <section class="lt-section-box" aria-labelledby="lt-updates-title">
        <div>
          <h2 id="lt-updates-title" class="lt-section-title">功能更新与对应截图</h2>
          <p class="lt-section-lead">
            按版本列出更新了哪些功能，并展示该版本对应的实机界面总览截图。点击任意截图可查看高清大图，支持左右切换与键盘方向键浏览。
          </p>
        </div>

        <div v-for="(v, vi) in versions" :key="v.version" class="lt-version-block">
          <div class="lt-version-head">
            <span class="lt-version-badge">{{ v.version }}</span>
            <span v-if="v.version === tool.latestVersion" class="lt-version-latest">最新版本</span>
            <time class="lt-version-date" :datetime="v.releasedAt">更新时间：{{ v.releasedAt }}</time>
          </div>
          <h3 class="lt-version-title">{{ v.title }}</h3>
          <ul class="lt-highlight-list">
            <li v-for="(h, hi) in v.highlights" :key="hi">{{ h }}</li>
          </ul>

          <ul v-if="shotsOf(v).length" class="lt-gallery" :aria-label="v.version + ' 对应的实机截图'">
            <li v-for="(shot, si) in shotsOf(v)" :key="shot.file" class="lt-shot-item">
              <button
                type="button"
                class="lt-shot-btn"
                :id="'lt-shot-' + tool.slug + '-' + vi + '-' + si"
                :aria-label="'查看大图：' + shot.title + '（第 ' + (si + 1) + ' / ' + shotsOf(v).length + ' 张）'"
                aria-haspopup="dialog"
                @click="openLightbox(shotsOf(v), si, v.version, $event)"
              >
                <span class="lt-shot-thumb">
                  <img
                    :src="localToolShotSrc(shot.file)"
                    :alt="shot.title"
                    :width="shot.width"
                    :height="shot.height"
                    loading="lazy"
                    decoding="async"
                  />
                </span>
                <span class="lt-shot-body">
                  <span class="lt-shot-index">截图 {{ si + 1 }} / {{ shotsOf(v).length }} · {{ v.version }}</span>
                  <span class="lt-shot-title">{{ shot.title }}</span>
                  <span class="lt-shot-desc">{{ shot.desc }}</span>
                  <span class="lt-shot-hint" aria-hidden="true">点击查看大图</span>
                </span>
              </button>
            </li>
          </ul>
        </div>
      </section>

      <!-- 简介与环境 -->
      <section class="lt-section-box">
        <div class="lt-section-header">
          <div>
            <h2 class="lt-section-title">1. 工具简介、源码下载与环境前置要求</h2>
            <p class="lt-section-lead">适用场景：{{ tool.scenario }}</p>
          </div>
          <div class="lt-link-row">
            <a :href="localToolZipUrl(tool)" :download="tool.zipFile" class="lt-btn lt-btn-primary">下载 {{ tool.zipFile }}</a>
            <a :href="tool.githubUrl" target="_blank" rel="noopener noreferrer" class="lt-btn lt-btn-outline">GitHub 源码目录</a>
          </div>
        </div>
        <ul class="lt-req-list">
          <li v-for="(r, ri) in tool.requirements" :key="ri">{{ r }}</li>
        </ul>
      </section>

      <!-- 一行命令 -->
      <section class="lt-section-box">
        <h2 class="lt-section-title">2. 一行命令直接下载并编译（推荐）</h2>
        <p class="lt-section-lead">
          无需安装 Git，复制到系统终端执行即可自动从官方 Pages 下载源码包、解压、安装依赖或编译，并输出产物路径。
        </p>
        <div v-for="cmd in [tool.oneLine.windows, tool.oneLine.mac]" :key="cmd.id" class="lt-cmd-card">
          <div class="lt-cmd-head">
            <span class="lt-cmd-label">{{ cmd.label }}</span>
            <button type="button" class="lt-copy-btn" @click="copyCmd(cmd.id, cmd.code)">
              {{ copiedKey === cmd.id ? '已复制' : '一键复制' }}
            </button>
          </div>
          <pre class="lt-pre"><code>{{ cmd.code }}</code></pre>
        </div>
      </section>

      <!-- 分步 -->
      <section class="lt-section-box">
        <h2 class="lt-section-title">3. 分步自行编译命令</h2>
        <p class="lt-section-lead">{{ tool.stepIntro }}</p>
        <div class="lt-cmd-grid">
          <div v-for="cmd in [tool.steps.windows, tool.steps.mac]" :key="cmd.id" class="lt-cmd-card">
            <div class="lt-cmd-head">
              <span class="lt-cmd-label">{{ cmd.label }}</span>
              <button type="button" class="lt-copy-btn" @click="copyCmd(cmd.id, cmd.code)">
                {{ copiedKey === cmd.id ? '已复制' : '一键复制' }}
              </button>
            </div>
            <pre class="lt-pre"><code>{{ cmd.code }}</code></pre>
          </div>
        </div>
      </section>

      <!-- FAQ -->
      <section class="lt-section-box">
        <h2 class="lt-section-title">4. {{ tool.faqTitle }}</h2>
        <ul class="lt-faq-list">
          <li v-for="(f, fi) in tool.faqs" :key="fi">
            <strong>{{ f.q }}</strong>：{{ f.a }}
            <div v-if="f.command" class="lt-cmd-card lt-cmd-inline">
              <div class="lt-cmd-head">
                <span class="lt-cmd-label">{{ f.command.label }}</span>
                <button type="button" class="lt-copy-btn" @click="copyCmd(f.command.id, f.command.code)">
                  {{ copiedKey === f.command.id ? '已复制' : '一键复制' }}
                </button>
              </div>
              <pre class="lt-pre"><code>{{ f.command.code }}</code></pre>
            </div>
          </li>
        </ul>
      </section>
    </template>

    <div class="sr-only" aria-live="polite">{{ copyStatusAnnouncement }}</div>

    <LocalToolsVersionDialog
      uid="lt-versions-detail"
      :open="versionOpen"
      :tool="tool || null"
      :suspended="lightboxOpen"
      @close="closeVersions"
      @open-shot="onVersionShot"
    />
    <LocalToolsLightbox
      uid="lt-lightbox-detail"
      :open="lightboxOpen"
      :shots="lightboxShots"
      :index="lightboxIndex"
      :tool-label="lightboxLabel"
      @close="closeLightbox"
      @update:index="lightboxIndex = $event"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import LocalToolsLightbox from '@/vble/components/LocalToolsLightbox.vue'
import LocalToolsVersionDialog from '@/vble/components/LocalToolsVersionDialog.vue'
import {
  findLocalTool,
  localToolShotSrc,
  localToolZipUrl,
  sortedVersions,
  versionScreenshots,
  type LocalToolScreenshot,
  type LocalToolVersion
} from '@/vble/config/localToolsData'
import '@/vble/styles/local-tools.css'

const route = useRoute()
const slug = computed(() => String(route.params.slug || ''))
const tool = computed(() => findLocalTool(slug.value))
const versions = computed(() => (tool.value ? sortedVersions(tool.value) : []))

function shotsOf(v: LocalToolVersion) {
  return tool.value ? versionScreenshots(tool.value, v) : []
}

const copiedKey = ref('')
const copyStatusAnnouncement = ref('')
let copyTimer: ReturnType<typeof setTimeout> | null = null

async function copyCmd(key: string, text: string) {
  try {
    if (navigator.clipboard && window.isSecureContext) {
      await navigator.clipboard.writeText(text)
    } else {
      const ta = document.createElement('textarea')
      ta.value = text
      ta.style.position = 'fixed'
      ta.style.opacity = '0'
      document.body.appendChild(ta)
      ta.select()
      document.execCommand('copy')
      document.body.removeChild(ta)
    }
    copiedKey.value = key
    copyStatusAnnouncement.value = '命令已复制到剪贴板'
    if (copyTimer) clearTimeout(copyTimer)
    copyTimer = setTimeout(() => {
      copiedKey.value = ''
      copyStatusAnnouncement.value = ''
    }, 2200)
  } catch {
    copyStatusAnnouncement.value = '复制失败，请手动选中代码块复制'
  }
}

const versionOpen = ref(false)
let versionTrigger: HTMLElement | null = null

const lightboxOpen = ref(false)
const lightboxShots = ref<LocalToolScreenshot[]>([])
const lightboxIndex = ref(0)
const lightboxLabel = ref('')
let lightboxTrigger: HTMLElement | null = null
let lightboxFromVersion = false
let previousBodyOverflow = ''

function lockScroll() {
  previousBodyOverflow = document.body.style.overflow
  document.body.style.overflow = 'hidden'
}
function unlockScroll() {
  document.body.style.overflow = previousBodyOverflow
}

function openVersions(ev: Event) {
  versionTrigger = ev.currentTarget as HTMLElement
  lockScroll()
  versionOpen.value = true
}

async function closeVersions() {
  if (!versionOpen.value) return
  versionOpen.value = false
  unlockScroll()
  const t = versionTrigger
  versionTrigger = null
  await nextTick()
  t?.focus()
}

function openLightbox(shots: LocalToolScreenshot[], index: number, version: string, ev: Event) {
  if (!tool.value) return
  lightboxShots.value = shots
  lightboxIndex.value = index
  lightboxLabel.value = tool.value.name + ' · ' + version
  lightboxTrigger = ev.currentTarget as HTMLElement
  lightboxFromVersion = false
  lockScroll()
  lightboxOpen.value = true
}

function onVersionShot(version: LocalToolVersion, index: number, ev: Event) {
  if (!tool.value) return
  lightboxShots.value = versionScreenshots(tool.value, version)
  lightboxIndex.value = index
  lightboxLabel.value = tool.value.name + ' · ' + version.version
  lightboxTrigger = ev.currentTarget as HTMLElement
  lightboxFromVersion = true
  lightboxOpen.value = true
}

async function closeLightbox() {
  if (!lightboxOpen.value) return
  lightboxOpen.value = false
  if (!lightboxFromVersion) unlockScroll()
  const t = lightboxTrigger
  lightboxTrigger = null
  await nextTick()
  t?.focus()
}

watch(slug, () => {
  if (lightboxOpen.value || versionOpen.value) {
    lightboxOpen.value = false
    versionOpen.value = false
    unlockScroll()
  }
})

watch(
  tool,
  (t) => {
    if (typeof document !== 'undefined' && t) {
      document.title = t.name + ' 详情与编译指南 - 罪终幻想之太阳的毁灭'
    }
  },
  { immediate: true }
)

onBeforeUnmount(() => {
  if (lightboxOpen.value || versionOpen.value) unlockScroll()
})
</script>
