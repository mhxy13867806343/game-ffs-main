<template>
  <Teleport to="body">
    <div
      v-if="open && currentShot"
      class="lt-lightbox"
      @click.self="requestClose"
      @keydown="onKeydown"
    >
      <div
        ref="dialogEl"
        class="lt-lightbox-dialog"
        role="dialog"
        aria-modal="true"
        :aria-labelledby="uid + '-title'"
        :aria-describedby="uid + '-desc'"
        tabindex="-1"
        @click.self="requestClose"
      >
        <div class="lt-lightbox-bar">
          <div class="lt-lightbox-meta">
            <span class="lt-lightbox-tool">{{ toolLabel }}</span>
            <h2 :id="uid + '-title'" class="lt-lightbox-title">{{ currentShot.title }}</h2>
          </div>
          <div class="lt-lightbox-counter" aria-live="polite">{{ index + 1 }} / {{ shots.length }}</div>
          <button
            ref="closeBtn"
            type="button"
            class="lt-lightbox-btn lt-lightbox-close"
            aria-label="关闭大图预览"
            @click="requestClose"
          >
            关闭 ✕
          </button>
        </div>

        <div class="lt-lightbox-stage" :class="{ 'is-single': !hasMultiple }" @click.self="requestClose">
          <button
            v-if="hasMultiple"
            type="button"
            class="lt-lightbox-btn lt-lightbox-nav"
            aria-label="上一张截图"
            @click="step(-1)"
          >
            ‹ 上一张
          </button>
          <img
            class="lt-lightbox-img"
            :src="localToolShotSrc(currentShot.file)"
            :alt="currentShot.title + '：' + currentShot.desc"
            :width="currentShot.width"
            :height="currentShot.height"
          />
          <button
            v-if="hasMultiple"
            type="button"
            class="lt-lightbox-btn lt-lightbox-nav"
            aria-label="下一张截图"
            @click="step(1)"
          >
            下一张 ›
          </button>
        </div>

        <p :id="uid + '-desc'" class="lt-lightbox-desc">
          {{ currentShot.desc }}
          <span class="lt-lightbox-keys">{{ hasMultiple ? '键盘 ← / → 切换，Esc 关闭' : '按 Esc 关闭' }}</span>
        </p>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { computed, nextTick, onBeforeUnmount, ref, watch } from 'vue'
import { localToolShotSrc, type LocalToolScreenshot } from '@/vble/config/localToolsData'
import '@/vble/styles/local-tools.css'

const props = defineProps<{
  open: boolean
  shots: LocalToolScreenshot[]
  index: number
  toolLabel: string
  uid: string
}>()

const emit = defineEmits<{
  (e: 'close'): void
  (e: 'update:index', value: number): void
}>()

const dialogEl = ref<HTMLElement | null>(null)
const closeBtn = ref<HTMLButtonElement | null>(null)
const currentShot = computed(() => props.shots[props.index])
const hasMultiple = computed(() => props.shots.length > 1)

function requestClose() {
  emit('close')
}

function step(delta: number) {
  const n = props.shots.length
  if (n <= 1) return
  emit('update:index', (props.index + delta + n) % n)
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape') {
    e.preventDefault()
    e.stopPropagation()
    requestClose()
  } else if (e.key === 'ArrowLeft' && hasMultiple.value) {
    e.preventDefault()
    step(-1)
  } else if (e.key === 'ArrowRight' && hasMultiple.value) {
    e.preventDefault()
    step(1)
  } else if (e.key === 'Tab') {
    trapTab(e, dialogEl.value)
  }
}

function trapTab(e: KeyboardEvent, root: HTMLElement | null) {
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

watch(
  () => props.open,
  async (open) => {
    if (open) {
      await nextTick()
      closeBtn.value?.focus()
    }
  }
)

onBeforeUnmount(() => {
  // 由父组件负责恢复 body 滚动与焦点
})
</script>
