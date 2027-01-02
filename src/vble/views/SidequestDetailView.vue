<template>
  <div class="sidequest-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <nav aria-label="面包屑" class="detail-breadcrumb flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/sidequests" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回支线任务列表
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-amber-300">支线任务独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold detail-breadcrumb-current" aria-current="page">{{ quest?.title || '未知支线' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        SIDEQUEST ARCHIVE
      </span>
    </nav>

    <section aria-labelledby="sidequest-missing-title" v-if="!quest" class="detail-card p-6 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 id="sidequest-missing-title" class="text-xl font-bold text-white mb-2">未找到指定支线任务档案</h1>
      <p class="text-sm text-slate-300 mb-4">该委托 ID 不在当前网页归档中，请从支线列表重新进入。</p>
      <router-link custom to="/vble/sidequests" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回支线总览</n-button>
      </router-link>
    </section>

    <template v-else>
      <header class="detail-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-amber-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40 font-mono">
                {{ quest.type || '未标注类型' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
                {{ quest.region || '未收录区域' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-emerald-300 text-xs border border-slate-700">
                {{ quest.status || '未收录状态' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700 font-mono">
                ID: {{ quest.id }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ quest.title }}
            </h1>

            <p v-if="quest.trigger" class="text-sm text-amber-100/90 border-l-2 border-amber-400 pl-3">
              触发前置：{{ quest.trigger }}
            </p>

            <p v-if="quest.desc" class="text-sm text-slate-200 leading-relaxed">
              {{ quest.desc }}
            </p>

            <p class="text-xs text-slate-400 italic">
              本页仅展示支线图鉴已收录字段；未写入的阶段流程、坐标细节等以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-3 w-full md:w-auto md:min-w-[220px] md:max-w-[360px] min-w-0">
            <div>
              <div class="text-xs text-slate-400">完成酬劳</div>
              <div class="text-sm font-bold text-amber-300 mt-0.5 leading-relaxed">
                {{ quest.reward || '未收录' }}
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">校验说明</div>
              <div class="text-xs text-cyan-300 mt-0.5 leading-relaxed">
                {{ quest.validation || '未收录' }}
              </div>
            </div>
          </div>
        </div>
      </header>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <section aria-labelledby="sidequest-summary-title" class="detail-card lg:col-span-2 p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 id="sidequest-summary-title" class="text-base font-bold text-white border-b border-slate-800 pb-2"><span aria-hidden="true">📜</span> 图鉴原文摘要</h2>
          <div class="space-y-2 text-sm text-slate-200">
            <p><span class="text-slate-400">触发：</span>{{ quest.trigger || '未收录' }}</p>
            <p><span class="text-slate-400">说明：</span>{{ quest.desc || '未收录' }}</p>
            <p><span class="text-slate-400">区域：</span>{{ quest.region || '未收录' }}</p>
          </div>
        </section>

        <section aria-labelledby="sidequest-index-title" class="detail-card p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 id="sidequest-index-title" class="text-base font-bold text-white border-b border-slate-800 pb-2"><span aria-hidden="true">📋</span> 支线索引</h2>
          <nav aria-labelledby="sidequest-index-title" class="detail-index-list space-y-1.5 max-h-80 overflow-y-auto">
            <router-link
              v-for="q in allSidequests"
              :key="q.id"
              :to="'/vble/sidequests/' + q.id"
              :title="q.title"
              :aria-current="q.id === quest.id ? 'page' : undefined"
              class="detail-index-link p-2 rounded-lg transition-colors flex flex-wrap items-center justify-between gap-2 text-xs"
              :class="q.id === quest.id
                ? 'bg-amber-950/60 text-amber-300 border border-amber-500/40'
                : 'hover:bg-slate-800 text-slate-300 border border-transparent'"
            >
              <span class="detail-index-title">{{ q.title }}</span>
              <span v-if="q.type" class="detail-index-type text-xs text-cyan-300 font-mono">{{ q.type }}</span>
            </router-link>
          </nav>
          <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" block size="small" round secondary type="info" class="block pt-1 vble-nav-link">前往场景城镇</n-button>
          </router-link>
        </section>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'

const route = useRoute()
const questId = computed(() => {
  const id = route.params.id
  const value = Array.isArray(id) ? id[0] : id
  return value === undefined || value === null ? '' : String(value)
})
const allSidequests = computed(() => Array.isArray(GAME_DATABASE.sidequests) ? GAME_DATABASE.sidequests.filter((q: any) => q && q.id !== undefined && q.id !== null) : [])
const quest = computed(() => {
  if (!questId.value) return null
  return allSidequests.value.find((q: any) => String(q.id) === questId.value) || null
})
</script>

<style scoped>
/* 390px 移动端：面包屑末尾的支线标题使用 truncate（nowrap），作为 flex 子项时最小宽度等于整段文字宽度，
   长标题（如「狼人凯鲁卡的故乡誓言 (Kelger Village Trials)」）会超出面包屑卡片右侧；限制最大宽度并允许收缩，超出部分省略号显示 */
.detail-breadcrumb-current {
  max-width: 100%;
  min-width: 0;
}

/* 390px 等窄屏：第二个分隔斜杠「/」原本是独立 flex 子项，换行时会单独落在行首，而长标题被挤到下一行；
   将斜杠与当前支线标题包成一组，换行时整体移到下一行，斜杠始终紧跟标题之前 */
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

/* 页面文本与容器：防止长标题、ID 和宽屏内容溢出 */
.sidequest-detail-page {
  min-width: 0;
  width: 100%;
  box-sizing: border-box;
  overflow-wrap: anywhere;
}
.sidequest-detail-page > * {
  min-width: 0;
  max-width: 100%;
}
.sidequest-detail-page :deep(:is(span, p, h1, h2, h3, div, li, code, a)) {
  overflow-wrap: anywhere;
}
.sidequest-detail-page :deep(.grid > *),
.sidequest-detail-page :deep(.flex > *) {
  min-width: 0;
}
.sidequest-detail-page :deep(.n-button) {
  max-width: 100%;
  height: auto;
  min-height: var(--n-height);
  white-space: normal;
}
.sidequest-detail-page :deep(.n-button__content),
.sidequest-detail-page :deep(.n-button__icon) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}
.detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.detail-index-list {
  padding: 4px;
  scroll-padding: 4px;
  overscroll-behavior-y: contain;
}
.detail-index-link {
  min-height: 44px;
  box-sizing: border-box;
  max-width: 100%;
}
.detail-index-title {
  flex: 1 1 7rem;
  min-width: 0;
  overflow-wrap: anywhere;
}
.detail-index-type {
  flex: 0 1 auto;
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}

.sidequest-detail-page :deep(a:focus-visible),
.sidequest-detail-page :deep(button:focus-visible),
.sidequest-detail-page :deep([tabindex]:focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 2px;
}
.sidequest-detail-page :deep(.detail-index-list a:focus-visible) {
  outline-offset: -3px;
}

@media (prefers-color-scheme: light) {
  .sidequest-detail-page :deep(a:focus-visible),
  .sidequest-detail-page :deep(button:focus-visible),
  .sidequest-detail-page :deep([tabindex]:focus-visible) {
    outline-color: #1d4ed8 !important;
  }
  .sidequest-detail-page :deep([class~="hover:bg-slate-800"]:hover) {
    background-color: #e2e8f0 !important;
  }
  .sidequest-detail-page :deep(.text-slate-400),
  .sidequest-detail-page :deep(.text-slate-500) {
    color: #334155 !important;
  }
}

@media (prefers-color-scheme: dark) {
  .sidequest-detail-page :deep(.text-slate-400),
  .sidequest-detail-page :deep(.text-slate-500) {
    color: #cbd5e1 !important;
  }
  .sidequest-detail-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"])),
  .sidequest-detail-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"]) *) {
    color: #fcd34d !important;
    -webkit-text-fill-color: #fcd34d !important;
  }
  .sidequest-detail-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"])),
  .sidequest-detail-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"]) *) {
    color: #7dd3fc !important;
    -webkit-text-fill-color: #7dd3fc !important;
  }
}

@media (max-width: 767px), (pointer: coarse) {
  .sidequest-detail-page :deep(a[href]),
  .sidequest-detail-page :deep(button),
  .sidequest-detail-page :deep(.n-button) {
    min-height: 44px;
    min-width: 44px;
    box-sizing: border-box;
  }
  .sidequest-detail-page :deep(.n-button) {
    align-items: center;
    justify-content: center;
    padding-top: 6px;
    padding-bottom: 6px;
  }
  .sidequest-detail-page > nav,
  .sidequest-detail-page :deep(.detail-breadcrumb) {
    gap: 0.75rem;
  }
  .sidequest-detail-page :deep(.detail-card) {
    padding: 1rem;
  }
}

@media (prefers-reduced-motion: reduce) {
  .sidequest-detail-page,
  .sidequest-detail-page :deep(*),
  .sidequest-detail-page :deep(*::before),
  .sidequest-detail-page :deep(*::after) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}

</style>
