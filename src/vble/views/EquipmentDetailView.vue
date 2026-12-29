<template>
  <div class="equipment-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <div class="flex flex-wrap items-center gap-3 min-w-0">
        <router-link custom to="/vble/equipment" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round secondary size="medium" class="vble-nav-link">
            <template #icon><span>←</span></template>
            返回神兵装备矩阵
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-bold text-amber-300">神装全息独立档案</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-500 shrink-0">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold truncate detail-breadcrumb-current">{{ equip?.name || '未知神装' }}</span>
        </span>
      </div>
      <span class="px-2.5 py-1 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold border border-amber-500/40">
        VBLE ARMORY ARCHIVE
      </span>
    </div>

    <div v-if="!equip" class="p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h2 class="text-xl font-bold text-white mb-2">未找到指定神装档案</h2>
      <p class="text-sm text-slate-300 mb-4">该装备 ID 不在当前网页归档中，请从装备矩阵列表重新进入。</p>
      <router-link custom to="/vble/equipment" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回神兵装备库</n-button>
      </router-link>
    </div>

    <template v-else>
      <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-indigo-950/60 to-slate-900 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.15)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-amber-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col md:flex-row md:items-start justify-between gap-6">
          <div class="space-y-3 max-w-3xl min-w-0">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40">
                {{ equip.rarityText }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs border border-slate-700">
                {{ equip.typeName }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-300 text-xs border border-slate-700 font-mono">
                ID: {{ equip.id }}
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-slate-400 text-xs border border-slate-700">
                来源：{{ equip.sourceLabel }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-3xl font-black text-white tracking-tight">
              {{ equip.name }}
            </h1>

            <p class="text-sm sm:text-base text-amber-100/90 leading-relaxed border-l-2 border-amber-400 pl-3">
              {{ equip.effect }}
            </p>

            <div class="flex flex-wrap gap-3 text-xs text-slate-300">
              <span>装配权限：<strong class="text-cyan-300">{{ equip.jobText }}</strong></span>
              <span>产出途径：<strong class="text-emerald-300">{{ equip.origin }}</strong></span>
              <span v-if="equip.tailSource">兑换素材：<strong class="text-amber-300">{{ equip.tailSource }}</strong></span>
            </div>

            <p class="text-[11px] text-slate-500 italic">
              本页仅展示图鉴/配装库已收录字段；未写入的精炼材料消耗、星纹百分比等细节以游戏实装为准。
            </p>
          </div>

          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 space-y-2 min-w-[220px] shrink-0">
            <div class="text-xs text-slate-400">属性面板（原文）</div>
            <div class="text-sm font-bold text-amber-300 leading-relaxed">
              {{ equip.statsText }}
            </div>
          </div>
        </div>
      </div>

      <div v-if="equip.numericStats.length" class="p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">⚔️ 配装库数值字段</h2>
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center">
          <div
            v-for="stat in equip.numericStats"
            :key="stat.label"
            class="p-3 rounded-lg bg-slate-950 border border-slate-800"
          >
            <div class="text-xs text-slate-400">{{ stat.label }}</div>
            <div class="text-xl font-mono font-black text-amber-300 mt-1">{{ stat.value }}</div>
          </div>
        </div>
        <div v-if="equip.lore" class="text-xs text-slate-300 leading-relaxed border-t border-slate-800 pt-3">
          {{ equip.lore }}
        </div>
        <div v-if="equip.specialPassives?.length" class="flex flex-wrap gap-1.5">
          <span
            v-for="(passive, idx) in equip.specialPassives"
            :key="idx"
            class="text-[11px] px-2 py-0.5 rounded bg-slate-800 text-cyan-200 border border-cyan-700/40"
          >
            {{ passive }}
          </span>
        </div>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-slate-900/95 border border-slate-700 space-y-3">
        <h2 class="text-base font-bold text-white border-b border-slate-800 pb-2">🔗 相关入口</h2>
        <div class="flex flex-wrap gap-2">
          <router-link custom to="/vble/equipment" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="info" class="vble-nav-link">返回神兵图鉴</n-button>
          </router-link>
          <router-link custom v-if="equip.tailSource" to="/vble/economy" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="warning" class="vble-nav-link">返回隐士洞窟兑换</n-button>
          </router-link>
          <router-link custom to="/vble/armory" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" round secondary type="warning" class="vble-nav-link">前往配装模拟器</n-button>
          </router-link>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { ARMORY_ITEMS, type ArmoryItem } from '../config/armoryEquipmentConfig'
import { GAME_DATABASE } from '../data/gameDatabase'

interface EquipmentDetailModel {
  id: string
  name: string
  typeName: string
  rarityText: string
  jobText: string
  origin: string
  effect: string
  statsText: string
  sourceLabel: string
  lore?: string
  specialPassives?: string[]
  numericStats: { label: string; value: string }[]
  tailSource?: string
}

const route = useRoute()
const equipId = computed(() => String(route.params.id || ''))

const formatNumericStats = (item: ArmoryItem) => {
  const rows: { label: string; value: string }[] = []
  const push = (label: string, value: number | undefined) => {
    if (typeof value === 'number') rows.push({ label, value: String(value) })
  }
  push('物理攻击 ATK', item.atk)
  push('魔法攻击 MATK', item.matk)
  push('物理防御 DEF', item.def)
  push('魔法防御 MDEF', item.mdef)
  push('力量 STR', item.str)
  push('敏捷 AGI', item.agi)
  push('体力 VIT', item.vit)
  push('魔力 MAG', item.mag)
  push('精神 SPR', item.spr)
  push('幸运 LUCK', item.luck)
  push('生命加成', item.hpBonus)
  push('魔力加成', item.mpBonus)
  push('暴击率', item.critRate)
  push('闪避', item.evasion)
  return rows
}

const equip = computed<EquipmentDetailModel | null>(() => {
  const id = equipId.value
  if (!id) return null

  // 与神兵图鉴列表同源：优先 GAME_DATABASE.equipment
  const catalogItem = (GAME_DATABASE.equipment || []).find((e: any) => e.id === id)
  if (catalogItem) {
    return {
      id: catalogItem.id,
      name: catalogItem.name,
      typeName: catalogItem.type || '未标注槽位',
      rarityText: catalogItem.rarity || '未标注稀有度',
      jobText: catalogItem.job || '未标注职业权限',
      origin: catalogItem.origin || '未标注产出途径',
      effect: catalogItem.effect || '未收录特效说明',
      statsText: catalogItem.stats || '未收录属性面板原文',
      sourceLabel: '神兵图鉴',
      numericStats: []
    }
  }

  // 与经济页彩尾神器列表同源：GAME_DATABASE.tail_weapons
  const tailItem = (GAME_DATABASE.tail_weapons || []).find((e: any) => e.id === id)
  if (tailItem) {
    return {
      id: tailItem.id,
      name: tailItem.name,
      typeName: tailItem.type || '未标注槽位',
      rarityText: tailItem.rarity || '未标注稀有度',
      jobText: tailItem.job || '未标注职业权限',
      origin: tailItem.origin || '未标注产出途径',
      effect: tailItem.effect || '未收录特效说明',
      statsText: tailItem.stats || '未收录属性面板原文',
      sourceLabel: '彩尾神器图鉴',
      tailSource: tailItem.tail_source || undefined,
      numericStats: []
    }
  }

  const armoryItem = ARMORY_ITEMS.find((e: ArmoryItem) => e.id === id)
  if (armoryItem) {
    const jobText = armoryItem.allowedJobs?.length
      ? armoryItem.allowedJobs.join(' · ')
      : '未标注职业权限'
    return {
      id: armoryItem.id,
      name: armoryItem.name,
      typeName: armoryItem.typeName || armoryItem.type || '未标注槽位',
      rarityText: armoryItem.rarityText || `稀有度 ${armoryItem.rarity}`,
      jobText,
      origin: armoryItem.origin || '未标注产出途径',
      effect: armoryItem.effect || '未收录特效说明',
      statsText: formatNumericStats(armoryItem).map(s => `${s.label} ${s.value}`).join(' · ') || '未收录数值字段',
      sourceLabel: '配装库',
      lore: armoryItem.lore,
      specialPassives: armoryItem.specialPassives,
      numericStats: formatNumericStats(armoryItem)
    }
  }

  return null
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
</style>
