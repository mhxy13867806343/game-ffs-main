<template>
  <Teleport to="body">
    <div
      v-if="open && tool"
      class="lt-modal"
      :class="{ 'is-behind': suspended }"
      :aria-hidden="suspended ? 'true' : undefined"
      @click.self="requestClose"
      @keydown="onKeydown"
    >
      <div
        ref="dialogEl"
        class="lt-modal-dialog"
        role="dialog"
        aria-modal="true"
        :aria-labelledby="uid + '-title'"
        tabindex="-1"
      >
        <div class="lt-modal-bar">
          <div class="lt-modal-meta">
            <span class="lt-modal-kicker">版本历史 · 共 {{ versions.length }} 个版本</span>
            <h2 :id="uid + '-title'" class="lt-modal-title">{{ tool.name }}</h2>
          </div>
          <button
            ref="closeBtn"
            type="button"
            class="lt-modal-close"
            aria-label="关闭版本历史"
            @click="requestClose"
          >
            关闭 ✕
          </button>
        </div>

        <ol class="lt-version-list">
          <li v-for="(v, vi) in versions" :key="v.version" class="lt-version-item">
            <div class="lt-version-head">
              <span class="lt-version-badge">{{ v.version }}</span>
              <span v-if="v.version === tool.latestVersion" class="lt-version-latest">最新版本</span>
              <time class="lt-version-date" :datetime="v.releasedAt">更新时间：{{ v.releasedAt }}</time>
            </div>
            <h3 class="lt-version-title">{{ v.title }}</h3>
            <p class="lt-version-sub">本版本更新内容</p>
            <ul class="lt-version-highlights">
              <li v-for="(h, hi) in v.highlights" :key="hi">{{ h }}</li>
            </ul>
            <div v-if="shotsOf(v).length" class="lt-version-shots">
              <p class="lt-version-sub">本版本相关截图（{{ shotsOf(v).length }} 张，点击查看大图）</p>
              <ul class="lt-version-shot-grid">
                <li v-for="(s, si) in shotsOf(v)" :key="s.file">
                  <button
                    type="button"
                    class="lt-version-shot-btn"
                    :id="uid + '-shot-' + vi + '-' + si"
                    :aria-label="'查看大图：' + v.version + ' ' + s.title"
                    aria-haspopup="dialog"
                    @click="emit('open-shot', v, si, $event)"
                  >
                    <img
                      :src="localToolShotSrc(s.file)"
                      :alt="s.title"
                      :width="s.width"
                      :height="s.height"
                      loading="lazy"
                      decoding="async"
                    />
                    <span class="lt-version-shot-caption">{{ s.title }}</span>
                  </button>
                </li>
              </ul>
            </div>
          </li>
        </ol>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { computed, nextTick, ref, watch } from 'vue'
import {
  localToolShotSrc,
  sortedVersions,
  versionScreenshots,
  type LocalTool,
  type LocalToolVersion
} from '@/vble/config/localToolsData'
import '@/vble/styles/local-tools.css'

const props = defineProps<{
  open: boolean
  tool: LocalTool | null
  uid: string
  /** 大图预览叠在上方时，暂停本弹窗的键盘处理 */
  suspended?: boolean
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'open-shot', version: LocalToolVersion, index: number, ev: Event): void
}>()

const dialogEl = ref<HTMLElement | null>(null)
const closeBtn = ref<HTMLButtonElement | null>(null)

const versions = computed(() => (props.tool ? sortedVersions(props.tool) : []))

function shotsOf(v: LocalToolVersion) {
  return props.tool ? versionScreenshots(props.tool, v) : []
}

function requestClose() {
  emit('close')
}

function onKeydown(e: KeyboardEvent) {
  if (props.suspended) return
  if (e.key === 'Escape') {
    e.preventDefault()
    e.stopPropagation()
    requestClose()
  } else if (e.key === 'Tab') {
    const root = dialogEl.value
    if (!root) return
    const focusables = [...root.querySelectorAll<HTMLElement>('button:not([disabled]), [href], [tabindex]:not([tabindex="-1"])')]
    if (!focusables.length) return
    const first = focusables[0]
    const last = focusables[focusables.length - 1]
    const active = document.activeElement as HTMLElement | null
    if (e.shiftKey && (active === first || active === root)) {
      e.preventDefault()
      last.focus()
    } else if (!e.shiftKey && active === last) {
      e.preventDefault()
      first.focus()
    }
  }
}

watch(
  () => props.open,
  async (open) => {
    if (open) {
      await nextTick()
      closeBtn.value?.focus()
    }
  }
)

defineExpose({
  focusClose: () => closeBtn.value?.focus()
})
</script>
