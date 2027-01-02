<template>
  <div class="story-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <!-- 顶部导航与面包屑 -->
    <nav aria-label="面包屑" class="detail-breadcrumb flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-x-3 gap-y-2 min-w-0">
        <router-link custom to="/vble/story" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回全域编年史
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-cyan-300">主线章节纪元档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-baseline gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ chapter?.title || '未知章节' }}</span>
        </span>
      </div>
      <div class="flex flex-wrap items-center gap-2 min-w-0 max-w-full">
        <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
          VBLE CHRONICLE CHAPTER v2.2.348
        </span>
      </div>
    </nav>

    <!-- 未找到提示 -->
    <section v-if="!chapter" aria-labelledby="story-missing-title" class="detail-card p-6 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 id="story-missing-title" class="text-xl font-bold text-white mb-2">未找到指定剧情纪元</h1>
      <p class="text-sm text-slate-300 mb-4">该章节 ID 不在当前网页归档中，请从编年史列表重新进入。</p>
      <router-link custom to="/vble/story" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回编年史列表</n-button>
      </router-link>
    </section>

    <template v-else>
      <!-- 章节头图名片卡片 -->
      <header class="detail-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/70 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.18)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div class="space-y-3 max-w-2xl min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 font-mono">
                STAGE {{ chapter.index !== undefined ? chapter.index : 'HISTORIC' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700">
                推荐战力: {{ chapter.recommended_level || '未收录' }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-emerald-300 text-xs border border-slate-700">
                出战阵营: {{ getPartyLabel(chapter.party) }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-4xl font-black text-white tracking-tight leading-tight break-words">
              <span>{{ chapter.title }}</span>
            </h1>

            <p v-if="chapter.summary" class="text-base text-cyan-200/90 italic border-l-2 border-cyan-400 pl-3 py-0.5">
              {{ chapter.summary }}
            </p>

            <p class="text-sm text-slate-200 leading-relaxed pt-1">
              {{ chapter.overview || chapter.summary || '未收录章节详述。' }}
            </p>
            <p class="text-xs text-slate-400 italic">
              本页仅展示编年史图鉴已收录字段；未写入的推荐等级、守关首领、奖励等细节以游戏实装为准。
            </p>
          </div>

          <!-- 右侧秘境与守关首领 -->
          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left lg:text-right space-y-3 w-full lg:w-auto lg:min-w-[220px] lg:max-w-[320px] shrink-0">
            <div>
              <div class="text-xs text-slate-400">关卡核心秘境</div>
              <div class="text-sm font-bold text-cyan-300 mt-0.5">{{ chapter.dungeon_name || '未收录' }}</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">守关决战首领</div>
              <div class="text-sm font-bold text-rose-400 mt-0.5 flex flex-wrap items-center justify-start lg:justify-end gap-1.5">
                <span>{{ chapter.boss_name || '未收录' }}</span>
                <router-link custom v-if="chapter.boss_id && hasBossTactic(chapter.boss_id)" :to="'/vble/boss-tactics/' + chapter.boss_id" v-slot="{ href, navigate, isExactActive }">
                  <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" text type="error" class="shrink-0 vble-nav-link">攻坚对策 →</n-button>
                </router-link>
                <span v-else-if="chapter.boss_id" class="inline-flex flex-wrap items-center gap-1.5 text-xs font-normal text-slate-400">
                  未收录该首领的独立攻坚对策
                  <router-link custom to="/vble/boss-tactics" v-slot="{ href, navigate, isExactActive }">
                    <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" text type="info" class="shrink-0 vble-nav-link">首领战术总览 →</n-button>
                  </router-link>
                </span>
              </div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">通关晶石与战利品</div>
              <div class="text-xs text-amber-300 mt-0.5 font-bold">{{ chapter.rewards || '未收录' }}</div>
            </div>
          </div>
        </div>
      </header>

      <!-- 核心节拍演进与世界线抉择 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 左侧 2 列: 章节故事节拍与任务脉络 -->
        <section aria-labelledby="story-beats-title" class="detail-card lg:col-span-2 p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-5">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <h2 id="story-beats-title" class="text-lg font-bold text-white flex items-center gap-2">
              <span aria-hidden="true">📜</span> 章节剧情节拍与任务演进脉络
            </h2>
            <span class="text-xs text-cyan-300 font-mono">Narrative Beats Progression</span>
          </div>

          <!-- 节拍时间线流水 -->
          <ol v-if="relatedStoryBeats.length > 0" class="story-beats space-y-3">
            <li
              v-for="beat in relatedStoryBeats"
              :key="beat.id"
              class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2"
            >
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex flex-wrap items-center gap-2 min-w-0">
                  <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs">
                    ACT {{ beat.actNumber }}
                  </span>
                  <h3 class="text-sm font-bold text-white m-0">{{ beat.title }}</h3>
                </div>
                <span class="text-xs text-amber-300 font-bold">目标: {{ beat.action }}</span>
              </div>
              <p class="text-xs text-slate-300 leading-relaxed">{{ beat.details }}</p>
              <div class="flex flex-wrap items-center justify-between gap-2 text-[11px] text-slate-400 border-t border-slate-800/80 pt-2">
                <span><span aria-hidden="true">📍</span> 地点: {{ beat.mapName }} {{ beat.coords }}</span>
                <span class="text-emerald-400"><span aria-hidden="true">🛡️</span> 保护机制: {{ beat.guardStatus }}</span>
              </div>
            </li>
          </ol>

          <div v-if="relatedStoryBeats.length === 0" class="space-y-3">
            <!-- 兜底展示默认叙事段落 -->
            <div v-if="relatedStoryBeats.length === 0" class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2">
              <div class="text-xs font-bold text-amber-300 mb-1">【世界线编年史官方叙事记录】</div>
              <p class="text-xs sm:text-sm text-slate-200 leading-relaxed">
                {{ chapter.overview || chapter.summary || '未收录章节详述。' }}
              </p>
            </div>
          </div>
        </section>

        <!-- 右侧 1 列: 登场核心英雄与关联跳转 -->
        <aside class="space-y-4 min-w-0" aria-label="章节关联内容">
          <section aria-labelledby="story-heroes-title" class="detail-card p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-4">
            <h2 id="story-heroes-title" class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-3">
              <span aria-hidden="true">👥</span> 本纪元核心登场英雄
            </h2>
            <div class="space-y-3">
              <div
                v-for="hero in castHeroes"
                :key="hero.id"
                class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 flex flex-wrap items-center justify-between gap-2"
              >
                <div>
                  <div class="text-sm font-bold text-amber-300">{{ hero.name }}</div>
                  <div class="text-xs text-slate-400 mt-0.5">{{ hero.title }}</div>
                </div>
                <router-link custom :to="'/vble/characters/' + hero.id" v-slot="{ href, navigate, isExactActive }">
                  <n-button :aria-label="'英雄详情 → ' + hero.name" tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="warning" class="vble-nav-link">英雄详情 →</n-button>
                </router-link>
              </div>
            </div>
          </section>

          <!-- 快速跳转至其他章节 -->
          <section aria-labelledby="story-index-title" class="detail-card p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-3">
            <h2 id="story-index-title" class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-2">
              <span aria-hidden="true">📖</span> 全域章节索引
            </h2>
            <nav aria-labelledby="story-index-title" class="detail-index-list space-y-1.5 max-h-60 overflow-y-auto">
              <div
                v-for="ch in allChapters"
                :key="ch.id"
                class="story-index-row rounded-lg transition-colors"
                :class="ch.id === chapter.id ? 'bg-cyan-950/60 text-cyan-300 border border-cyan-500/40' : 'hover:bg-slate-800 text-slate-300 border border-transparent'"
              >
                <router-link :to="'/vble/story/' + ch.id" class="story-index-link detail-index-link p-2 rounded-lg text-xs flex flex-wrap items-center justify-between gap-2" :title="ch.title" :aria-current="ch.id === chapter.id ? 'page' : undefined">
                  <span class="detail-index-title">{{ ch.title }}</span>
                  <span v-if="ch.recommended_level" class="detail-index-type text-xs text-slate-400 font-mono">{{ ch.recommended_level }}</span>
                </router-link>
              </div>
            </nav>
          </section>
        </aside>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { GAME_DATABASE } from '../data/gameDatabase'
import { mainStoryBeatsList } from '../config/mainStoryBeatsConfig'
import { hasBossTactic } from '../config/bossTactics'

const route = useRoute()
const chapterId = computed(() => {
  const id = route.params.id
  const value = Array.isArray(id) ? id[0] : id
  return value === undefined || value === null ? '' : String(value)
})

const allChapters = computed(() => Array.isArray(GAME_DATABASE.chapters) ? GAME_DATABASE.chapters.filter((c: any) => c && c.id !== undefined && c.id !== null) : [])

const chapter = computed(() => {
  const id = chapterId.value
  if (!id) return null
  return allChapters.value.find((c: any) => String(c.id) === id)
    || allChapters.value.find((c: any) => c.index !== undefined && c.index !== null && String(c.index) === id)
    || null
})

const getPartyLabel = (party: string) => {
  if (party === 'opening_light' || party === 'light') return '光之战士小队 (晨辉)'
  if (party === 'dark') return '暗之战士小队 (永曜)'
  return '光暗命运交织 (全队联动)'
}

const relatedStoryBeats = computed(() => {
  if (!chapter.value) return []
  const ch = chapter.value
  const chKey = ch.id ? String(ch.id).split('_')[0] : ''
  const titlePrefix = typeof ch.title === 'string' ? ch.title.substring(0, 3) : ''
  return (Array.isArray(mainStoryBeatsList) ? mainStoryBeatsList : []).filter(b =>
    b && ((chKey && typeof b.id === 'string' && b.id.startsWith(chKey))
      || (titlePrefix && typeof b.act === 'string' && b.act.includes(titlePrefix)))
  )
})

const castHeroes = computed(() => {
  if (!chapter.value) return []
  const cid = chapter.value.id
  return (Array.isArray(GAME_DATABASE.characters) ? GAME_DATABASE.characters : []).filter((char: any) => {
    return char && Array.isArray(char.chapters) && char.chapters.some((ch: any) => ch && ch.id === cid)
  })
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

/* 页面文本与容器：防止长标题、ID 和宽屏内容溢出 */
.story-detail-page {
  min-width: 0;
  width: 100%;
  box-sizing: border-box;
  overflow-wrap: anywhere;
}
.story-detail-page > * {
  min-width: 0;
  max-width: 100%;
}
.story-detail-page :deep(:is(span, p, h1, h2, h3, div, li, code, a)) {
  overflow-wrap: anywhere;
}
.story-detail-page :deep(.grid > *),
.story-detail-page :deep(.flex > *) {
  min-width: 0;
}
.story-detail-page :deep(.n-button) {
  max-width: 100%;
  height: auto;
  min-height: var(--n-height);
  white-space: normal;
}
.story-detail-page :deep(.n-button__content),
.story-detail-page :deep(.n-button__icon) {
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

.story-detail-page :deep(a:focus-visible),
.story-detail-page :deep(button:focus-visible),
.story-detail-page :deep([tabindex]:focus-visible) {
  outline: 3px solid #67e8f9 !important;
  outline-offset: 2px;
}
.story-detail-page :deep(.detail-index-list a:focus-visible) {
  outline-offset: -3px;
}

@media (prefers-color-scheme: light) {
  .story-detail-page :deep(a:focus-visible),
  .story-detail-page :deep(button:focus-visible),
  .story-detail-page :deep([tabindex]:focus-visible) {
    outline-color: #1d4ed8 !important;
  }
  .story-detail-page :deep([class~="hover:bg-slate-800"]:hover) {
    background-color: #e2e8f0 !important;
  }
  .story-detail-page :deep(.text-slate-400),
  .story-detail-page :deep(.text-slate-500) {
    color: #334155 !important;
  }
}

@media (prefers-color-scheme: dark) {
  .story-detail-page :deep(.text-slate-400),
  .story-detail-page :deep(.text-slate-500) {
    color: #cbd5e1 !important;
  }
  .story-detail-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"])),
  .story-detail-page :deep(.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"]) *) {
    color: #fcd34d !important;
    -webkit-text-fill-color: #fcd34d !important;
  }
  .story-detail-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"])),
  .story-detail-page :deep(.n-button--info-type:not(.n-button--disabled):is(.n-button--secondary, [style*="--n-color: #0000;"]) *) {
    color: #7dd3fc !important;
    -webkit-text-fill-color: #7dd3fc !important;
  }
}

@media (max-width: 767px), (pointer: coarse) {
  .story-detail-page :deep(a[href]),
  .story-detail-page :deep(button),
  .story-detail-page :deep(.n-button) {
    min-height: 44px;
    min-width: 44px;
    box-sizing: border-box;
  }
  .story-detail-page :deep(.n-button) {
    align-items: center;
    justify-content: center;
    padding-top: 6px;
    padding-bottom: 6px;
  }
  .story-detail-page > nav,
  .story-detail-page :deep(.detail-breadcrumb) {
    gap: 0.75rem;
  }
  .story-detail-page :deep(.detail-card) {
    padding: 1rem;
  }
}

@media (prefers-reduced-motion: reduce) {
  .story-detail-page,
  .story-detail-page :deep(*),
  .story-detail-page :deep(*::before),
  .story-detail-page :deep(*::after) {
    animation: none !important;
    transition: none !important;
    scroll-behavior: auto !important;
  }
}

.story-beats {
  list-style: none;
  margin: 0;
  padding: 0;
}
.story-index-link {
  width: 100%;
  color: inherit;
  text-decoration: none;
}

@media (prefers-color-scheme: light) {
  .story-detail-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .story-detail-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

</style>
