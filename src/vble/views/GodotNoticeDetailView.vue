<template>
  <div class="godot-notice-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav aria-label="面包屑导航" class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom :to="backPath" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            {{ backLabel }}
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="godot-breadcrumb-group text-sm font-bold text-teal-300">Godot 开发通知详单</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span aria-current="page" class="godot-breadcrumb-current text-sm font-mono text-amber-300 font-bold truncate detail-breadcrumb-current">{{ notice?.title || '未知条目' }}</span>
        </span>
      </nav>
      <span class="godot-notice-badge px-2.5 py-1 rounded bg-teal-500/20 text-teal-300 text-xs font-mono font-bold border border-teal-500/40 max-w-full break-words">
        DEV NOTICE ARCHIVE
      </span>
    </div>

    <div v-if="!notice" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2">未找到指定开发通知</h1>
      <p class="text-sm text-slate-300 mb-4">该条目 ID 不在当前网页归档中，请从列表重新进入。</p>
      <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回场景页</n-button>
      </router-link>
    </div>

    <template v-else>
      <header class="godot-hero-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-teal-950/50 to-slate-900 border border-teal-500/40 shadow-[0_0_30px_rgba(20,184,166,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-teal-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 space-y-4 max-w-3xl min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="godot-notice-badge px-3 py-1 rounded-full text-xs font-bold bg-teal-500/20 text-teal-300 border border-teal-500/40">
              开发通知报告
            </span>
            <span class="godot-category-badge px-2.5 py-0.5 rounded bg-slate-800 text-slate-200 text-xs border border-slate-700">
              {{ categoryLabel }}
            </span>
            <span
              v-if="notice.regressionCount != null && notice.sourceCommit"
              class="godot-commit-badge px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs font-mono border border-slate-700 max-w-full break-all"
            >
              时点 {{ notice.regressionCount }} 条（{{ notice.sourceCommit }}）
            </span>
          </div>

          <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight flex items-start gap-3 min-w-0 leading-snug">
            <span class="shrink-0" aria-hidden="true">{{ notice.icon }}</span>
            <span class="godot-notice-title min-w-0 break-words" :class="notice.titleClass">{{ notice.title }}</span>
          </h1>

          <p class="text-sm sm:text-base text-slate-200 leading-relaxed border-l-2 border-teal-400 pl-3">
            {{ notice.summary }}
          </p>

          <p class="godot-disclaimer text-xs text-slate-300 italic leading-relaxed">
            本页仅展示仓库已收录的开发通知原文；具体坐标、解锁条件、敌人配置等细节以游戏实际实装为准。
          </p>
        </div>
      </header>

      <section aria-labelledby="godot-sibling-notices-heading" class="p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 id="godot-sibling-notices-heading" class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-2">
          <span aria-hidden="true">🗂️</span>
          <span>同组通知索引</span>
        </h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2.5">
          <router-link
            v-for="item in siblingNotices"
            :key="item.id"
            :to="'/vble/godot-notices/' + item.id"
            :title="item.title"
            :aria-current="item.id === notice.id ? 'page' : undefined"
            class="godot-notice-link p-3 rounded-xl border text-left transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-teal-400/80"
            :class="item.id === notice.id
              ? 'godot-notice-link--active bg-teal-950/50 border-teal-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600 hover:bg-slate-900/80'"
          >
            <div class="godot-notice-title text-xs font-bold truncate" :class="item.titleClass">
              <span aria-hidden="true">{{ item.icon }}</span> {{ item.title }}
            </div>
            <div class="godot-notice-summary text-xs text-slate-300 mt-1 line-clamp-2 leading-relaxed">{{ item.summary }}</div>
          </router-link>
        </div>
      </section>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import {
  getGodotNoticeById,
  getGodotNoticesByCategory,
  type GodotNoticeCategory
} from '../config/godotNoticesConfig'

const route = useRoute()

const noticeId = computed(() => String(route.params.id || ''))
const notice = computed(() => getGodotNoticeById(noticeId.value))

const backPath = computed(() => notice.value?.listPath || '/vble/scenes')
const backLabel = computed(() => notice.value?.listLabel || '返回列表')

const categoryLabel = computed(() => {
  const map: Record<GodotNoticeCategory, string> = {
    'scene-route': '场景支路说明',
    'scene-minigame': '小游戏与场景确认',
    interaction: '交互与焦点说明'
  }
  return notice.value ? map[notice.value.category] : '开发通知'
})

const siblingNotices = computed(() => {
  if (!notice.value) return []
  return getGodotNoticesByCategory(notice.value.category)
})
</script>

<style scoped>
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

.godot-notice-detail-page .vble-nav-link:focus-visible {
  outline: 2px solid #2dd4bf;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .godot-notice-detail-page .godot-hero-card {
    background: linear-gradient(135deg, #f0fdfa 0%, #ffffff 55%, #f0f9ff 100%) !important;
    border-color: rgba(13, 148, 136, 0.35) !important;
  }

  .godot-notice-detail-page .godot-notice-badge {
    background-color: #ccfbf1 !important;
    color: #115e59 !important;
    border-color: rgba(13, 148, 136, 0.45) !important;
  }

  .godot-notice-detail-page .godot-category-badge {
    background-color: #f1f5f9 !important;
    color: #334155 !important;
    border-color: #cbd5e1 !important;
  }

  .godot-notice-detail-page .godot-commit-badge {
    background-color: #fef3c7 !important;
    color: #92400e !important;
    border-color: rgba(217, 119, 6, 0.4) !important;
  }

  .godot-notice-detail-page .godot-breadcrumb-group {
    color: #0f766e !important;
  }

  .godot-notice-detail-page .godot-breadcrumb-current {
    color: #92400e !important;
  }

  .godot-notice-detail-page .godot-disclaimer,
  .godot-notice-detail-page .godot-notice-summary {
    color: #334155 !important;
  }

  .godot-notice-detail-page .godot-notice-link--active {
    background-color: #ccfbf1 !important;
    border-color: #0d9488 !important;
  }

  /* 补齐 12 种通知标题色在亮色模式下的高对比度映射（含 theme-system.css 未覆盖的 orange/yellow/pink） */
  .godot-notice-detail-page .godot-notice-title.text-amber-300,
  .godot-notice-detail-page .godot-notice-title.text-yellow-300 {
    color: #92400e !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-orange-300 {
    color: #9a3412 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-cyan-300 {
    color: #155e75 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-sky-300,
  .godot-notice-detail-page .godot-notice-title.text-blue-300 {
    color: #1d4ed8 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-indigo-300 {
    color: #3730a3 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-purple-300 {
    color: #6b21a8 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-teal-300 {
    color: #115e59 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-emerald-300 {
    color: #065f46 !important;
  }
  .godot-notice-detail-page .godot-notice-title.text-rose-300,
  .godot-notice-detail-page .godot-notice-title.text-pink-300 {
    color: #9f1239 !important;
  }
}
</style>
