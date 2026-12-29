<template>
  <div class="scene-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回场景城镇
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-cyan-300">场景城镇独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-amber-300 font-bold truncate detail-breadcrumb-current">{{ scene?.name || '未知场景' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold border border-cyan-500/40">
        WORLD SCENE ARCHIVE
      </span>
    </div>

    <div v-if="!scene" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定场景档案</h2>
      <p class="text-sm text-slate-300 mb-4">该场景 ID 不在当前网页归档中，请从场景列表重新进入。</p>
      <router-link custom to="/vble/scenes" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回场景城镇总览</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-cyan-950/50 to-slate-900 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-4 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-2xl" aria-hidden="true">{{ scene.isSafeZone ? '🏘️' : '🏰' }}</span>
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
                {{ scene.tier }} · {{ scene.tierName }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-200 text-xs border border-slate-700">
                {{ scene.typeName }}
              </span>
              <span
                class="px-2.5 py-0.5 rounded text-xs border"
                :class="scene.isSafeZone
                  ? 'bg-emerald-500/15 text-emerald-300 border-emerald-500/40'
                  : 'bg-amber-500/15 text-amber-300 border-amber-500/40'"
              >
                {{ scene.isSafeZone ? '安全城镇区 · 无遇敌' : '危险探索地貌' }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ scene.name }}
            </h1>

            <p class="text-sm sm:text-base text-slate-200 leading-relaxed border-l-2 border-cyan-400 pl-3">
              {{ scene.description }}
            </p>

            <div class="flex flex-wrap gap-3 text-xs text-slate-300">
              <span>📍 {{ scene.region }}</span>
              <span>⛅ {{ scene.climate }}</span>
              <span class="font-mono text-amber-300">⭐ 建议 Lv.{{ scene.recommendedLevel }}</span>
            </div>

            <div class="flex flex-wrap gap-1.5">
              <span
                v-for="(feature, idx) in scene.features"
                :key="idx"
                class="text-[11px] bg-slate-800/80 text-cyan-200 border border-cyan-700/40 px-2 py-0.5 rounded-md"
              >
                {{ feature }}
              </span>
            </div>

            <p class="text-[11px] text-slate-500 italic">
              本页仅展示场景配置中心已收录字段；未写入的坐标、解锁条件或出口细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left md:text-right space-y-3 min-w-[200px] shrink-0">
            <div>
              <div class="text-xs text-slate-400">常驻 NPC</div>
              <div class="text-xl font-mono font-black text-cyan-300">{{ scene.npcs.length }}</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">商铺</div>
              <div class="text-xl font-mono font-black text-amber-300">{{ scene.shops.length }}</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">周边魔物</div>
              <div class="text-xl font-mono font-black text-rose-300">{{ scene.monsters.length }}</div>
            </div>
          </div>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">👥 常驻 NPC</h2>
          <div v-if="!scene.npcs.length" class="text-xs text-slate-500">本场景未收录 NPC 名录。</div>
          <div
            v-for="npc in scene.npcs"
            :key="npc.id"
            class="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-1"
          >
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-sm font-bold text-cyan-200">{{ npc.name }}</span>
              <span class="text-[11px] text-amber-300">{{ npc.title }}</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                {{ npc.roleText }}
              </span>
            </div>
            <p v-if="npc.locationDetail" class="text-[11px] text-slate-400">📍 {{ npc.locationDetail }}</p>
            <p class="text-xs text-slate-300 leading-relaxed">{{ npc.dialogue }}</p>
          </div>
        </section>

        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🏪 商铺与货品</h2>
          <div v-if="!scene.shops.length" class="text-xs text-slate-500">本场景未收录商铺清单。</div>
          <div
            v-for="shop in scene.shops"
            :key="shop.id"
            class="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-2"
          >
            <div class="flex flex-wrap items-center justify-between gap-2">
              <div>
                <div class="text-sm font-bold text-amber-200">{{ shop.name }}</div>
                <div class="text-[11px] text-slate-400">{{ shop.shopTypeName }} · 店主 {{ shop.keeperName }}</div>
              </div>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700">
                {{ shop.items.length }} 种
              </span>
            </div>
            <p class="text-xs text-slate-300">{{ shop.description }}</p>
            <ul class="space-y-1">
              <li
                v-for="item in shop.items"
                :key="item.id"
                class="text-[11px] text-slate-300 flex flex-wrap items-baseline justify-between gap-2 border-t border-slate-800/80 pt-1"
              >
                <span>
                  <strong class="text-slate-100">{{ item.name }}</strong>
                  <span class="text-slate-500"> · {{ item.typeText }}</span>
                </span>
                <span class="font-mono text-amber-300 shrink-0">{{ item.price }} G</span>
              </li>
            </ul>
          </div>
        </section>

        <section class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
          <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">👾 周边魔物</h2>
          <div v-if="!scene.monsters.length" class="text-xs text-slate-500">本场景未收录周边魔物（多为安全城镇）。</div>
          <div
            v-for="monster in scene.monsters"
            :key="monster.id"
            class="p-3 rounded-xl bg-slate-950 border border-slate-800 space-y-1"
          >
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-sm font-bold text-rose-200">{{ monster.name }}</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 border border-slate-700 font-mono">
                Lv.{{ monster.level }}
              </span>
              <span class="text-[10px] px-1.5 py-0.5 rounded border"
                :class="monster.rank === 'boss'
                  ? 'bg-rose-500/15 text-rose-300 border-rose-500/40'
                  : monster.rank === 'elite'
                    ? 'bg-amber-500/15 text-amber-300 border-amber-500/40'
                    : 'bg-slate-800 text-slate-300 border-slate-700'"
              >
                {{ monster.rank }}
              </span>
            </div>
            <div class="text-[11px] text-slate-400 font-mono">HP {{ monster.hp }}</div>
            <div class="text-xs text-slate-300">弱点：{{ monster.weakness }}</div>
            <div class="text-xs text-amber-300/90">掉落：{{ monster.dropItem }}</div>
          </div>
        </section>
      </div>

      <div class="p-5 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🗂️ 其他已收录场景</h2>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5">
          <router-link
            v-for="item in siblingScenes"
            :key="item.id"
            :to="'/vble/scenes/' + item.id"
            :title="item.name"
            :aria-current="item.id === scene.id ? 'page' : undefined"
            class="p-3 rounded-xl border text-left transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-cyan-400/80"
            :class="item.id === scene.id
              ? 'bg-cyan-950/50 border-cyan-500/40'
              : 'bg-slate-950 border-slate-800 hover:border-slate-600 hover:bg-slate-900/80'"
          >
            <div class="text-xs font-bold text-cyan-200 truncate">
              <span aria-hidden="true">{{ item.isSafeZone ? '🏘️' : '🏰' }}</span>
              {{ item.name }}
            </div>
            <div class="text-[11px] text-slate-400 mt-1">{{ item.tier }} · {{ item.typeName }}</div>
          </router-link>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { WORLD_SCENES, getWorldSceneById } from '../config/scenesConfig'

const route = useRoute()
const sceneId = computed(() => String(route.params.id || ''))
const scene = computed(() => getWorldSceneById(sceneId.value))
const siblingScenes = computed(() => WORLD_SCENES)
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
</style>
