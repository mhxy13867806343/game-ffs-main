<template>
  <div class="boss-detail-page p-3 sm:p-6 max-w-6xl mx-auto space-y-6 text-slate-100">
    <!-- 顶部导航与面包屑 -->
    <div class="flex flex-wrap items-center justify-between gap-4 p-4 rounded-xl bg-slate-900/90 border border-slate-700 shadow-lg">
      <nav class="flex flex-wrap items-center gap-x-3 gap-y-2 min-w-0" aria-label="面包屑导航">
        <router-link custom to="/vble/boss-tactics" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="error" round secondary size="medium" class="vble-nav-link">
            <template #icon><span aria-hidden="true">←</span></template>
            返回首领攻坚战术
          </n-button>
        </router-link>
        <span class="detail-breadcrumb-middle inline-flex items-center gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-bold text-rose-400">首领攻坚独立战术详单</span>
        </span>
        <span class="detail-breadcrumb-tail inline-flex items-baseline gap-3 min-w-0 max-w-full">
          <span class="text-slate-400 shrink-0" aria-hidden="true">/</span>
          <span class="text-sm font-mono text-cyan-300 font-bold break-words detail-breadcrumb-current" aria-current="page">{{ boss?.name || '未知首领' }}</span>
        </span>
      </nav>
      <div class="flex flex-wrap items-center gap-2">
        <span class="px-2.5 py-1 rounded bg-rose-500/20 text-rose-300 text-xs font-mono font-bold border border-rose-500/40">
          VBLE BOSS TACTICS v2.2.348
        </span>
      </div>
    </div>

    <!-- 未找到提示 -->
    <section v-if="!boss" class="p-8 sm:p-12 text-center rounded-2xl bg-slate-900/90 border border-red-500/30" aria-labelledby="boss-missing-heading">
      <div class="text-4xl mb-3" aria-hidden="true">⚠️</div>
      <h1 class="text-xl font-bold text-white mb-2" id="boss-missing-heading">未找到首领攻坚档案</h1>
      <p class="text-sm text-slate-300 mb-4">该首领 ID 不在当前网页归档中，请从首领战术列表重新进入。</p>
      <router-link custom to="/vble/boss-tactics" v-slot="{ href, navigate, isExactActive }">
        <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" round class="vble-nav-link">返回首领攻坚列表</n-button>
      </router-link>
    </section>

    <template v-else>
      <!-- 主首领头图名片卡片 -->
      <header class="p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-slate-900 via-rose-950/70 to-slate-900 border border-rose-500/40 shadow-[0_0_30px_rgba(244,63,94,0.18)] relative overflow-hidden">
        <div class="absolute -right-12 -top-12 w-48 h-48 bg-rose-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
        <div class="relative z-10 flex flex-col lg:flex-row lg:items-center justify-between gap-6">
          <div class="space-y-3 max-w-2xl min-w-0 flex-1">
            <div class="flex flex-wrap items-center gap-2">
              <span class="px-3 py-1 rounded-full text-xs font-bold bg-rose-500/20 text-rose-300 border border-rose-500/40">
                阶位: {{ boss.tier || 'T1' }} 极度危险
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-cyan-300 text-xs font-mono border border-slate-700">
                战斗阶段: {{ boss.phases || 2 }} 阶段演变
              </span>
              <span class="px-2.5 py-0.5 rounded bg-slate-800 text-amber-300 text-xs border border-slate-700">
                出没秘境: {{ boss.location }}
              </span>
            </div>

            <h1 class="text-2xl sm:text-4xl font-black text-white tracking-tight flex flex-wrap items-baseline gap-x-3 gap-y-1 leading-tight" id="boss-detail-heading">
              <span class="break-words">{{ boss.name }}</span>
              <span class="text-lg sm:text-xl font-medium text-rose-300 break-words">「{{ boss.title }}」</span>
            </h1>

            <div class="p-3 rounded-lg bg-slate-950/90 border border-slate-800 text-xs sm:text-sm text-slate-200">
              <div class="font-bold text-amber-300 mb-1">【核心机制与灭队特技】</div>
              <div>{{ boss.keyGimmick }}</div>
            </div>
          </div>

          <!-- 右侧血量与掉落 -->
          <div class="p-5 rounded-xl bg-slate-950/80 border border-slate-700 text-left lg:text-right space-y-3 w-full lg:w-auto lg:min-w-[220px] lg:max-w-[320px] shrink-0" data-detail-summary>
            <div>
              <div class="text-xs text-slate-400">基础估算生命总值</div>
              <div class="text-2xl font-mono font-black text-rose-400 mt-0.5">{{ boss.hp }} HP</div>
            </div>
            <div class="border-t border-slate-800 pt-2">
              <div class="text-xs text-slate-400">首通与概率战利品</div>
              <div class="text-xs text-amber-300 mt-0.5 font-bold leading-relaxed">{{ boss.rewards }}</div>
            </div>
          </div>
        </div>
      </header>

      <!-- 攻坚策略拆解与阶段演化 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 左侧 2 列: 分阶段拆解与机制对策 -->
        <section class="lg:col-span-2 p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-5" aria-labelledby="boss-section-1-heading">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-3">
            <h2 class="text-lg font-bold text-white flex items-center gap-2" id="boss-section-1-heading">
              <span aria-hidden="true">⚔️</span> 首领阶段性破局攻坚法则
            </h2>
            <span class="text-xs text-cyan-300 font-mono">Phase Strategy &amp; Countermeasures</span>
          </div>

          <!-- 官方攻坚总结 -->
          <div class="p-4 rounded-xl bg-slate-950 border border-slate-800">
            <h3 class="text-xs font-bold text-emerald-400 mb-1 flex items-center gap-1.5">
              <span aria-hidden="true">🛡️</span> 推荐实战通关策略：
            </h3>
            <p class="text-xs sm:text-sm text-slate-200 leading-relaxed">
              {{ boss.strategy }}
            </p>
          </div>

          <!-- 多阶段动态拆解流程 -->
          <div class="space-y-3">
            <h3 class="text-xs font-bold text-slate-300">多阶段战斗机制剖析：</h3>
            <div
              v-for="(phase, idx) in phaseBreakdown"
              :key="idx"
              class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-2"
            >
              <div class="flex flex-wrap items-center justify-between gap-2">
                <div class="flex flex-wrap items-center gap-2 min-w-0">
                  <span class="px-2 py-0.5 rounded bg-rose-500/20 text-rose-300 font-mono font-bold text-xs">
                    PHASE 0{{ idx + 1 }}
                  </span>
                  <h4 class="text-sm font-bold text-white">{{ phase.title }}</h4>
                </div>
                <span class="text-xs font-mono text-amber-400">{{ phase.hpRange }}</span>
              </div>
              <p class="text-xs text-slate-300 leading-relaxed">{{ phase.desc }}</p>
              <div class="text-[11px] text-cyan-300 bg-slate-900 p-2 rounded border border-slate-800">
                <span aria-hidden="true">💡</span> <span class="font-bold">对策指南:</span> {{ phase.tip }}
              </div>
            </div>
          </div>

          <!-- 弱点与抗性矩阵 -->
          <div class="border-t border-slate-800 pt-4">
            <h3 class="text-xs font-bold text-slate-300 mb-3 flex items-center gap-2">
              <span aria-hidden="true">🎯</span> 属性弱点、控制状态与破韧抗性
            </h3>
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center">
              <div class="p-3 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-xs text-slate-400">致命弱点属性</div>
                <div class="text-sm font-bold text-amber-300 mt-1">{{ boss.weakness }}</div>
              </div>
              <div class="p-3 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-xs text-slate-400">异常状态抗性</div>
                <div class="text-sm font-bold text-rose-400 mt-1">免疫即死 / 石化</div>
              </div>
              <div class="p-3 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-xs text-slate-400">破韧蓄力条</div>
                <div class="text-sm font-bold text-cyan-400 mt-1">120 点 (弱雷/弱火)</div>
              </div>
              <div class="p-3 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-xs text-slate-400">狂暴时间倒数</div>
                <div class="text-sm font-bold text-purple-400 mt-1">18 回合全域灭队</div>
              </div>
            </div>
          </div>
        </section>

        <!-- 右侧 1 列: 推荐小队配置与快捷导航 -->
        <div class="space-y-4">
          <!-- 推荐出战英雄与职业 -->
          <section class="p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-4" aria-labelledby="boss-section-2-heading">
            <h2 class="text-lg font-bold text-white flex items-center gap-2 border-b border-slate-800 pb-3" id="boss-section-2-heading">
              <span aria-hidden="true">👥</span> 推荐攻坚小队配置
            </h2>
            <div class="space-y-3">
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="text-xs text-amber-400 font-bold mb-1"><span aria-hidden="true">🛡️</span> 前排主坦 (Main Tank)</div>
                <div class="text-sm font-bold text-white">卫珩 / 圣骑士 (Paladin)</div>
                <div class="text-xs text-slate-400 mt-0.5">负责覆盖【坚壁庇护】拦截 Boss 狂暴爪击</div>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="text-xs text-cyan-400 font-bold mb-1"><span aria-hidden="true">⚔️</span> 主力破韧 (Primary DPS)</div>
                <div class="text-sm font-bold text-white">黎川 / 魔法剑士 (Mystic Knight)</div>
                <div class="text-xs text-slate-400 mt-0.5">附魔对应属性弱点，加速清空首领破韧槽</div>
              </div>
              <div class="p-3 rounded-xl bg-slate-950 border border-slate-800">
                <div class="text-xs text-emerald-400 font-bold mb-1"><span aria-hidden="true">🕊️</span> 团队续航 (Support / Healer)</div>
                <div class="text-xs font-bold text-white">昼隐 / 白魔导师 (White Mage)</div>
                <div class="text-xs text-slate-400 mt-0.5">维持全员持续再生，转阶段预先释放大痊愈</div>
              </div>
            </div>
          </section>

          <!-- Godot 4.6 LTS 首领 AI 逻辑脚本一览 -->
          <section class="p-6 rounded-2xl bg-slate-900/95 border border-slate-700 shadow-md space-y-3" aria-labelledby="boss-code-heading">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-slate-800 pb-2">
              <h2 class="text-xs font-mono font-bold text-rose-300" id="boss-code-heading">GODOT 4.6 LTS AI</h2>
              <span class="text-[10px] text-slate-400">boss_ai_behavior.gd</span>
            </div>
            <pre tabindex="0" role="region" aria-label="boss_ai_behavior.gd" class="bg-slate-950 p-3 rounded-lg border border-slate-800 text-[11px] font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-48">func evaluate_boss_phase() -> void:
    if current_hp <= max_hp * 0.4:
        trigger_enrage_mode()
    elif current_hp <= max_hp * 0.7:
        enter_stance_transition()
    else:
        execute_standard_rotation()</pre>
          </section>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import { getBossTacticById } from '../config/bossTactics'

const route = useRoute()
const bossId = computed(() => (route.params.id as string) || '')

// 仅展示 bossTacticsList 中已收录的战术详单，不为普通魔物图鉴条目编造机制/奖励
const boss = computed(() => getBossTacticById(bossId.value) || null)

const phaseBreakdown = computed(() => {
  return [
    {
      title: '常规交战阶段 (Opening Stance)',
      hpRange: '100% ~ 70% HP',
      desc: '首领以基础技能轮替出招，试探小队前排坦度。伤害中等，重点在于建立仇恨并快速积累小队 ATB。',
      tip: '全员保留神威极限技槽，优先由辅助角色上好护盾与增伤 buff。'
    },
    {
      title: '狂暴机制转阶段 (Transition Stance)',
      hpRange: '70% ~ 35% HP',
      desc: '首领进入特殊防御或狂暴姿态，释放标志性强击机制，攻击频率提升 50%，伴随全屏环境持续伤害。',
      tip: '严禁盲目攻击反伤姿态，根据首领动作执行【全员防御】或利用属性弱点强行破韧打断。'
    },
    {
      title: '终焉决战狂暴期 (Enrage Phase)',
      hpRange: '35% ~ 0% HP',
      desc: '首领开启终极蓄力灭队大招，进入倒计时狂暴阶段。如果未能在限时内击破韧性槽或直接击杀，将释放全体秒杀技。',
      tip: '立刻开启全员极限连携技与召唤兽降临，倾泻所有以太药剂全力斩杀！'
    }
  ]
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
.boss-detail-page {
  min-width: 0;
  max-width: 100%;
  overflow-wrap: anywhere;
}
.boss-detail-page :is(div, section, header, nav, h1, h2, h3, h4, p, li, span) {
  min-width: 0;
  max-width: 100%;
}
.boss-detail-page .detail-breadcrumb-current {
  white-space: normal;
  overflow-wrap: anywhere;
}
.boss-detail-page h3, .boss-detail-page h4 {
  margin: 0;
}
.boss-detail-page h3.mb-1 { margin-bottom: 0.25rem; }
.boss-detail-page h3.mb-3 { margin-bottom: 0.75rem; }
.boss-detail-page :deep(a:focus-visible),
.boss-detail-page a:focus-visible,
.boss-detail-page [tabindex="0"]:focus-visible {
  outline: 2px solid #67e8f9;
  outline-offset: 2px;
}
.boss-detail-page :deep(.vble-nav-link) {
  max-width: 100%;
  white-space: normal;
}
.boss-detail-page :deep(.vble-nav-link .n-button__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}

@media (min-width: 1024px) {
  .boss-detail-page [data-detail-summary] {
    max-width: 38%;
    flex: 0 1 auto;
  }
}

@media (max-width: 767px) {
  .boss-detail-page header,
  .boss-detail-page section,
  .boss-detail-page > nav {
    padding: 1rem;
  }
  .boss-detail-page > div:first-child {
    padding: 0.75rem;
    gap: 0.75rem;
  }
  .boss-detail-page [data-detail-summary] {
    width: 100%;
    padding: 1rem;
  }
  .boss-detail-page :deep(a) {
    min-height: 44px;
    min-width: 44px;
    max-width: 100%;
  }
  .boss-detail-page :deep(.vble-nav-link) {
    height: auto;
    min-height: 44px;
    padding: 6px 12px;
    line-height: 1.4;
  }
}

@media (prefers-color-scheme: light) {
  .boss-detail-page :deep(a:focus-visible),
  .boss-detail-page a:focus-visible,
  .boss-detail-page [tabindex="0"]:focus-visible {
    outline-color: #0369a1;
  }
  .boss-detail-page [class~="border-slate-700"],
  .boss-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .boss-detail-page .text-slate-400 {
    color: #334155 !important;
    -webkit-text-fill-color: #334155 !important;
  }
  .boss-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible)),
  .boss-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__content),
  .boss-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon),
  .boss-detail-page :deep(.vble-nav-link.n-button--warning-type:is(:hover, :active, :focus-visible) .n-button__icon span) {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}

@media (prefers-color-scheme: dark) {
  .boss-detail-page [class~="border-slate-700"],
  .boss-detail-page a[class~="border-slate-800"] {
    border-color: #64748b !important;
  }
  .boss-detail-page .text-slate-400 {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
  }
  .boss-detail-page :deep(.vble-nav-link.n-button--primary-type:active) {
    background-color: #1e40af !important;
  }
  .boss-detail-page :deep(.vble-nav-link.n-button--primary-type:active),
  .boss-detail-page :deep(.vble-nav-link.n-button--primary-type:active .n-button__content) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .boss-detail-page :deep(*) {
    transition: none !important;
  }
}

.boss-detail-page pre {
  overflow-wrap: normal;
  white-space: pre;
  max-width: 100%;
}
</style>
