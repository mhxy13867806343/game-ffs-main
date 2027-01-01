<template>
  <n-modal
    v-model:show="gameStore.isDetailModalOpen"
    class="global-detail-modal"
    aria-labelledby="global-detail-modal-title"
    preset="card"
    style="width: 90%; max-width: 720px;"
    :bordered="true"
    size="medium"
  >
    <template #header>
      <span id="global-detail-modal-title">{{ modalTitle }}</span>
    </template>
    <div v-if="item" class="leading-relaxed">
      <div class="mb-3 flex items-center gap-2 flex-wrap">
        <n-tag v-if="item.tier" type="info" size="small">{{ item.tier }}</n-tag>
        <n-tag v-if="item.category" type="warning" size="small">{{ item.category }}</n-tag>
        <n-tag v-if="item.type" type="default" size="small">{{ item.type }}</n-tag>
        <n-tag v-if="item.rank" type="error" size="small">{{ item.rank }}</n-tag>
      </div>

      <p v-if="item.desc || item.summary" class="global-detail-desc text-sm text-slate-200 mb-4">
        {{ item.desc || item.summary }}
      </p>

      <n-descriptions label-placement="left" :column="1" bordered size="small" class="my-3">
        <n-descriptions-item v-if="item.features" label="特色机制">
          {{ item.features }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.mechanics" label="极限制约">
          {{ item.mechanics }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.monsters" label="守卫Boss/魔物">
          {{ item.monsters }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.stats" label="基础属性">
          {{ item.stats }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.effect" label="专属效果">
          {{ item.effect }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.capability" label="通行能力">
          {{ item.capability }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.reward" label="通关成果">
          {{ item.reward }}
        </n-descriptions-item>
        <n-descriptions-item v-if="item.origin" label="获取渊源">
          {{ item.origin }}
        </n-descriptions-item>
      </n-descriptions>

      <div v-if="item.lore" class="global-detail-lore mt-3 px-3 py-2 rounded-md bg-black/40 text-slate-200 italic text-xs border-l-3 border-amber-400">
        “{{ item.lore }}”
      </div>
    </div>
    <template #footer>
      <div class="global-detail-footer flex flex-wrap justify-end gap-2">
        <n-button size="small" class="global-detail-close" @click="gameStore.closeDetail">关闭</n-button>
        <n-button size="small" type="primary" class="global-detail-search" @click="navigateToSearch">
          在全能资料库检索相似项
        </n-button>
      </div>
    </template>
  </n-modal>
</template>

<script setup lang="ts">
import { useGameStore } from '../stores/gameStore'

const router = useRouter()
const gameStore = useGameStore()

const item = computed(() => gameStore.activeDetailItem)
const modalTitle = computed(() => {
  if (!item.value) return '全息档案'
  return `${item.value.name || item.value.title || '情报'} · 全息档案`
})

const navigateToSearch = () => {
  const query = item.value?.name || item.value?.title || ''
  gameStore.closeDetail()
  router.push({ path: '/vble/search', query: { q: query } })
}
</script>

<style scoped>
.global-detail-close:focus-visible,
.global-detail-search:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}
@media (pointer: coarse), (max-width: 640px) {
  .global-detail-close,
  .global-detail-search {
    min-height: 40px;
  }
}
@media (prefers-color-scheme: light) {
  .global-detail-desc {
    color: #1e293b !important;
  }
  .global-detail-lore {
    background-color: #f8fafc !important;
    color: #334155 !important;
    border-left-color: #b45309 !important;
  }
  .global-detail-close:focus-visible,
  .global-detail-search:focus-visible {
    outline-color: #0369a1;
  }
  .global-detail-close,
  .global-detail-close :deep(.n-button__content) {
    color: #1e40af !important;
    -webkit-text-fill-color: #1e40af !important;
  }

  .global-detail-search {
    background-color: #1d4ed8 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }

  .global-detail-search :deep(.n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
</style>
