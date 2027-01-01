<template>
  <div class="lt-page">
    <nav class="lt-breadcrumb" aria-label="页面位置导航">
      <router-link to="/vble" class="lt-crumb-link">首页</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <router-link to="/vble/modifier" class="lt-crumb-link">属性修改器</router-link>
      <span class="lt-crumb-sep" aria-hidden="true">/</span>
      <span class="lt-crumb-current" aria-current="page">本地修改器源码与自行编译指南</span>
    </nav>

    <header class="lt-hero">
      <div class="lt-hero-body">
        <div class="lt-badges">
          <span class="lt-badge lt-badge-amber">源码直供 · 本地自编译</span>
          <span class="lt-badge lt-badge-cyan">Windows / macOS 双平台</span>
          <span class="lt-badge lt-badge-green">支持一行命令自动下载并编译</span>
          <span class="lt-badge lt-badge-cyan">含实机界面总览截图 · 可点击查看大图</span>
        </div>
        <h1 class="lt-title">本地修改器源码与自行编译指南</h1>
        <p class="lt-subtitle">
          官方提供 {{ tools.length }} 套可离线编译的本地修改器源码。每张卡片展示工具简介、当前版本与本版本更新内容；点击版本号可查看版本历史，点击「查看详情与编译指南」进入对应工具的详情页，查看源码下载、Windows / macOS 编译命令、一行下载编译命令与实机截图。
        </p>
      </div>
      <div class="lt-hero-actions">
        <router-link to="/vble/modifier" class="lt-btn lt-btn-secondary">返回网页修改器</router-link>
        <router-link to="/vble/download" class="lt-btn lt-btn-secondary">客户端下载大厅</router-link>
      </div>
    </header>

    <section aria-labelledby="lt-list-title">
      <h2 id="lt-list-title" class="sr-only">本地修改器工具列表</h2>
      <ul class="lt-tool-list">
        <li v-for="tool in tools" :key="tool.slug" class="lt-tool-card" :data-tool="tool.slug">
          <div class="lt-tool-card-head">
            <span class="lt-tag" :class="tool.stackTone === 'python' ? 'lt-tag-python' : 'lt-tag-go'">
              {{ tool.stackTags.join(' · ') }}
            </span>
            <span class="lt-meta-size">{{ tool.packageMeta }}</span>
          </div>

          <h3 class="lt-tool-card-title">{{ tool.name }}</h3>

          <div class="lt-detail-meta">
            <button
              type="button"
              class="lt-version-trigger"
              :id="'lt-version-btn-' + tool.slug"
              :aria-label="'查看 ' + tool.name + ' 的版本历史，当前版本 ' + tool.latestVersion"
              aria-haspopup="dialog"
              @click="openVersions(tool, $event)"
            >
              {{ tool.latestVersion }}
              <span class="lt-version-trigger-hint">版本历史</span>
            </button>
            <span class="lt-updated">最新更新：<time :datetime="tool.updatedAt">{{ tool.updatedAt }}</time></span>
          </div>

          <p class="lt-tool-card-desc">{{ tool.summary }}</p>

          <div v-if="latestOf(tool)">
            <p class="lt-highlight-title">{{ tool.latestVersion }} 更新内容</p>
            <ul class="lt-highlight-list">
              <li v-for="(h, hi) in latestOf(tool)!.highlights" :key="hi">{{ h }}</li>
            </ul>
          </div>

          <button
            v-if="tool.screenshots.length"
            type="button"
            class="lt-card-preview"
            :id="'lt-preview-' + tool.slug"
            :aria-label="'查看大图：' + tool.name + ' ' + tool.screenshots[0].title + '（共 ' + tool.screenshots.length + ' 张截图）'"
            aria-haspopup="dialog"
            @click="openLightbox(tool, tool.screenshots, 0, $event)"
          >
            <img
              :src="localToolShotSrc(tool.screenshots[0].file)"
              :alt="tool.name + '：' + tool.screenshots[0].title"
              :width="tool.screenshots[0].width"
              :height="tool.screenshots[0].height"
              loading="lazy"
              decoding="async"
            />
          </button>
          <span class="lt-shot-count">实机界面总览截图 {{ tool.screenshots.length }} 张 · 点击缩略图查看大图</span>

          <div class="lt-tool-card-actions">
            <router-link :to="'/vble/local-tools/' + tool.slug" class="lt-btn lt-btn-primary">
              查看详情与编译指南
            </router-link>
            <a :href="localToolZipUrl(tool)" :download="tool.zipFile" :aria-label="'下载源码 ZIP：' + tool.zipFile" class="lt-btn lt-btn-outline">
              下载源码 ZIP
            </a>
          </div>
        </li>
      </ul>
    </section>

    <LocalToolsVersionDialog
      ref="versionDialogRef"
      uid="lt-versions-list"
      :open="versionOpen"
      :tool="versionTool"
      :suspended="lightboxOpen"
      @close="closeVersions"
      @open-shot="onVersionShot"
    />
    <LocalToolsLightbox
      uid="lt-lightbox-list"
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
import { nextTick, onBeforeUnmount, ref } from 'vue'
import LocalToolsLightbox from '@/vble/components/LocalToolsLightbox.vue'
import LocalToolsVersionDialog from '@/vble/components/LocalToolsVersionDialog.vue'
import {
  localTools,
  localToolShotSrc,
  localToolZipUrl,
  sortedVersions,
  versionScreenshots,
  type LocalTool,
  type LocalToolScreenshot,
  type LocalToolVersion
} from '@/vble/config/localToolsData'
import '@/vble/styles/local-tools.css'

const tools = localTools

function latestOf(tool: LocalTool): LocalToolVersion | undefined {
  return sortedVersions(tool)[0]
}

const versionOpen = ref(false)
const versionTool = ref<LocalTool | null>(null)
const versionDialogRef = ref<{ focusClose: () => void } | null>(null)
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

function openVersions(tool: LocalTool, ev: Event) {
  versionTool.value = tool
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

function openLightbox(tool: LocalTool, shots: LocalToolScreenshot[], index: number, ev: Event) {
  lightboxShots.value = shots
  lightboxIndex.value = index
  lightboxLabel.value = tool.name
  lightboxTrigger = ev.currentTarget as HTMLElement
  lightboxFromVersion = false
  lockScroll()
  lightboxOpen.value = true
}

function onVersionShot(version: LocalToolVersion, index: number, ev: Event) {
  if (!versionTool.value) return
  lightboxShots.value = versionScreenshots(versionTool.value, version)
  lightboxIndex.value = index
  lightboxLabel.value = versionTool.value.name + ' · ' + version.version
  lightboxTrigger = ev.currentTarget as HTMLElement
  lightboxFromVersion = true
  lightboxOpen.value = true
}

async function closeLightbox() {
  if (!lightboxOpen.value) return
  const fromVersion = lightboxFromVersion
  lightboxOpen.value = false
  lightboxFromVersion = false
  if (!fromVersion) unlockScroll()
  const t = lightboxTrigger
  lightboxTrigger = null
  await nextTick()
  if (t && t.isConnected) {
    t.focus()
  } else if (fromVersion) {
    versionDialogRef.value?.focusClose()
  }
}

onBeforeUnmount(() => {
  if (lightboxOpen.value || versionOpen.value) unlockScroll()
})
</script>
