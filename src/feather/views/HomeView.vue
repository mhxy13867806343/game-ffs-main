<template>
  <div class="feather-home w-full flex flex-col items-center overflow-x-hidden">
    <!-- Hero Section -->
    <section
      aria-labelledby="feather-home-title"
      class="feather-hero-section relative w-full py-16 lg:py-24 overflow-hidden border-b border-[#182335]"
    >
      <!-- Ambient Glows -->
      <div aria-hidden="true" class="feather-ambient-glow absolute top-1/4 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[600px] h-[350px] bg-amber-500/10 blur-[130px] rounded-full pointer-events-none"></div>
      <div aria-hidden="true" class="feather-ambient-glow absolute top-1/3 left-1/4 w-[400px] h-[300px] bg-red-600/10 blur-[120px] rounded-full pointer-events-none"></div>
      <div aria-hidden="true" class="feather-ambient-glow absolute top-1/3 right-1/4 w-[400px] h-[300px] bg-cyan-600/10 blur-[120px] rounded-full pointer-events-none"></div>

      <div class="content-container relative z-10 flex flex-col items-center text-center">
        <!-- Badge -->
        <div class="feather-hero-badge inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-gradient-to-r from-amber-500/20 via-orange-500/20 to-red-500/20 border border-amber-500/30 text-amber-300 text-xs font-semibold mb-6 shadow-[0_0_20px_rgba(245,158,11,0.2)]">
          <span aria-hidden="true" class="feather-pulse-dot w-2 h-2 rounded-full bg-amber-400 animate-ping"></span>
          <span>原创单机企划 · 2D 横版卷轴飞行射击 + 角色养成</span>
        </div>

        <!-- Main Title -->
        <h1 id="feather-home-title" class="text-4xl sm:text-6xl lg:text-7xl font-black tracking-tight text-white mb-6">
          《<span class="feather-title-accent text-gold-gradient">裂空之羽</span>》
        </h1>
        <p class="text-gray-300 text-lg sm:text-xl max-w-2xl font-light mb-8 leading-relaxed">
          云海浮岛「云垣」面临渊蚀侵袭。作为苍鹞骑士团王牌，击破七道虹脉的渊蚀巨舰，夺回七枚虹棱，登临虹上之天！
        </p>

        <!-- CTA Buttons -->
        <div class="flex flex-wrap items-center justify-center gap-4 mb-12 w-full">
          <router-link
            to="/feather/play"
            class="feather-cta-primary min-h-[44px] px-8 py-3.5 rounded-xl bg-gradient-to-r from-amber-500 via-orange-500 to-amber-600 hover:from-amber-400 hover:to-orange-400 text-gray-950 font-extrabold text-base shadow-[0_4px_25px_rgba(245,158,11,0.4)] transition-all transform hover:scale-105 active:scale-95 inline-flex items-center justify-center gap-2"
          >
            <span aria-hidden="true">🚀</span>
            <span>立即试玩作战 (第一章)</span>
          </router-link>

          <router-link
            to="/feather/stages"
            class="feather-cta-secondary min-h-[44px] px-7 py-3.5 rounded-xl bg-[#131b2c] hover:bg-[#1a253c] border border-[#26354f] text-gray-200 font-bold text-base transition-all hover:border-amber-400 inline-flex items-center justify-center gap-2"
          >
            <span aria-hidden="true">🗺️</span>
            <span>全 8 章 48 关全景图谱</span>
          </router-link>

          <router-link
            to="/feather/doc"
            class="feather-cta-doc min-h-[44px] px-7 py-3.5 rounded-xl bg-[#131b2c] hover:bg-[#1a253c] border border-[#26354f] text-amber-300 font-bold text-base transition-all hover:border-amber-400 inline-flex items-center justify-center gap-2"
          >
            <span aria-hidden="true">📜</span>
            <span>完整策划设计文档 (v1.3)</span>
          </router-link>
        </div>

        <!-- Rainbow Spectrum Pipeline -->
        <div class="feather-spectrum-panel w-full max-w-4xl p-4 rounded-2xl bg-[#0c1220]/80 border border-[#1e2a40] backdrop-blur">
          <div class="text-xs text-gray-400 font-semibold mb-3 flex flex-wrap items-center justify-between gap-2">
            <span class="flex items-center gap-1.5">
              <span aria-hidden="true" class="text-amber-400">🌈</span>
              <span>七色彩虹主线光谱与虹棱进度</span>
            </span>
            <span class="text-gray-400">单机 15~20 小时完整主线 · 无需联网</span>
          </div>

          <nav aria-label="七色彩虹主线章节快捷入口" class="grid grid-cols-2 sm:grid-cols-4 md:grid-cols-8 gap-2">
            <router-link
              v-for="ch in CHAPTERS_DATA"
              :key="ch.id"
              :to="{ path: '/feather/stages', query: { chapter: ch.id } }"
              class="feather-spectrum-item min-h-[44px] flex flex-col items-center justify-center p-2 rounded-xl border transition-all duration-200 group"
              :style="{ borderColor: `${ch.color}40`, backgroundColor: `${ch.color}10` }"
            >
              <div aria-hidden="true" class="w-3 h-3 rounded-full mb-1 group-hover:scale-125 transition-transform" :style="{ backgroundColor: ch.color, boxShadow: `0 0 8px ${ch.color}` }"></div>
              <span class="text-[11px] font-bold text-white group-hover:text-amber-300">{{ ch.name.split('·')[0].trim() }}</span>
              <span class="text-[10px] text-gray-400 line-clamp-1">{{ ch.name.split('·')[1]?.trim() }}</span>
            </router-link>
          </nav>
        </div>
      </div>
    </section>

    <!-- Embedded Playable Teaser -->
    <section
      aria-labelledby="feather-demo-heading"
      class="feather-demo-section w-full py-14 bg-[#080c14] border-b border-[#182335]"
    >
      <div class="content-container">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between mb-6 gap-3">
          <div class="min-w-0">
            <div class="feather-kicker inline-block text-amber-400 text-xs font-bold uppercase tracking-wider mb-1">
              LIVE CANVAS DEMO · 试玩演示
            </div>
            <h2 id="feather-demo-heading" class="text-2xl sm:text-3xl font-extrabold text-white">
              苍鹞初鸣 · 赤霞港上空接敌
            </h2>
          </div>
          <div class="text-xs text-gray-400 flex items-center gap-2">
            <span aria-hidden="true" class="feather-pulse-dot w-2 h-2 rounded-full bg-emerald-400 animate-pulse shrink-0"></span>
            <span>已支持按键移动、擦弹蓄力、超载爆发与赤鳍巨鲸 Boss 战斗</span>
          </div>
        </div>

        <GameCanvas />
      </div>
    </section>

    <!-- Core Highlights Grid -->
    <section aria-labelledby="feather-highlights-heading" class="w-full py-16 content-container">
      <div class="text-center mb-12">
        <h2 id="feather-highlights-heading" class="text-3xl font-extrabold text-white mb-3">四大核心玩法体系</h2>
        <p class="text-gray-400 text-sm max-w-xl mx-auto">
          忠实还原策划文档中的 STG 精髓与单机 RPG 装备成长节奏
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div class="feather-feature-card p-6 rounded-2xl bg-[#0e1524] border border-[#1e2a42] card-glow flex flex-col justify-between">
          <div>
            <div aria-hidden="true" class="w-12 h-12 rounded-xl bg-cyan-500/15 border border-cyan-500/30 text-cyan-400 flex items-center justify-center text-2xl mb-4">
              🎯
            </div>
            <h3 class="text-lg font-bold text-white mb-2">微核心精准擦弹 (Graze)</h3>
            <p class="text-xs text-gray-400 leading-relaxed mb-4">
              战机碰撞体仅 6×6 像素。贴近密集的敌方弹幕擦弹，即可快速蓄满超载能量槽，实现高风险高回报的刺激走位。
            </p>
          </div>
          <div class="feather-accent-cyan text-[11px] text-cyan-400 font-semibold">
            超载爆发期间全屏清弹并进入无敌 →
          </div>
        </div>

        <div class="feather-feature-card p-6 rounded-2xl bg-[#0e1524] border border-[#1e2a42] card-glow flex flex-col justify-between">
          <div>
            <div aria-hidden="true" class="w-12 h-12 rounded-xl bg-amber-500/15 border border-amber-500/30 text-amber-400 flex items-center justify-center text-2xl mb-4">
              ⚔️
            </div>
            <h3 class="text-lg font-bold text-white mb-2">{{ HERO_CLASSES.length }} 大专属战机职业</h3>
            <p class="text-xs text-gray-400 leading-relaxed mb-4">
              风行者（高机动近身）、铁壁炮手（双联重炮护壁）、秘术师（追踪以太飞弹）、机巧师（哨戒无人机）。
            </p>
          </div>
          <router-link to="/feather/characters" class="feather-accent-amber feather-inline-link text-xs text-amber-400 font-semibold hover:underline inline-flex items-center">
            浏览职业技能树与专属大招 →
          </router-link>
        </div>

        <div class="feather-feature-card p-6 rounded-2xl bg-[#0e1524] border border-[#1e2a42] card-glow flex flex-col justify-between">
          <div>
            <div aria-hidden="true" class="w-12 h-12 rounded-xl bg-red-500/15 border border-red-500/30 text-red-400 flex items-center justify-center text-2xl mb-4">
              👾
            </div>
            <h3 class="text-lg font-bold text-white mb-2">全 48 Boss 震撼登场</h3>
            <p class="text-xs text-gray-400 leading-relaxed mb-4">
              从赤霞港空天巨舰【赤鳍巨鲸】到火山机兵【熔炉巨像】，再到终局决战无色之源【虚冕·诺克提斯】，机制层层演进。
            </p>
          </div>
          <router-link to="/feather/stages" class="feather-accent-red feather-inline-link text-xs text-red-400 font-semibold hover:underline inline-flex items-center">
            查看 48 关与首领机制 →
          </router-link>
        </div>

        <div class="feather-feature-card p-6 rounded-2xl bg-[#0e1524] border border-[#1e2a42] card-glow flex flex-col justify-between">
          <div>
            <div aria-hidden="true" class="w-12 h-12 rounded-xl bg-purple-500/15 border border-purple-500/30 text-purple-400 flex items-center justify-center text-2xl mb-4">
              ⚙️
            </div>
            <h3 class="text-lg font-bold text-white mb-2">纯单机装备养成体系</h3>
            <p class="text-xs text-gray-400 leading-relaxed mb-4">
              霍恩工坊强化 +0~+10，固定关卡装备掉落，虹色模组副武器切换。彻底拒绝课金抽卡与体力限制。
            </p>
          </div>
          <router-link to="/feather/doc" class="feather-accent-purple feather-inline-link text-xs text-purple-400 font-semibold hover:underline inline-flex items-center">
            查阅养成与数值平衡设计 →
          </router-link>
        </div>
      </div>
    </section>

    <!-- Boss Showcase -->
    <section
      aria-labelledby="feather-bosses-heading"
      class="feather-boss-section w-full py-16 bg-[#080d17] border-t border-[#182335]"
    >
      <div class="content-container">
        <div class="flex flex-wrap items-end justify-between gap-3 mb-8">
          <div class="min-w-0">
            <div class="feather-kicker text-xs text-amber-400 font-bold uppercase tracking-wider mb-1">
              CHAPTER BOSSES · 章节主首领速览
            </div>
            <h2 id="feather-bosses-heading" class="text-2xl sm:text-3xl font-extrabold text-white">
              守卫虹棱的{{ BOSS_LIST.length }}大巅峰强敌
            </h2>
          </div>
          <router-link to="/feather/stages" class="feather-accent-amber feather-inline-link text-xs text-amber-400 hover:text-amber-300 inline-flex items-center gap-1 font-semibold">
            <span>浏览全 48 关 Boss 详情</span>
            <span aria-hidden="true">→</span>
          </router-link>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
          <div
            v-for="boss in BOSS_LIST"
            :key="boss.code"
            class="feather-boss-card p-4 rounded-xl bg-[#0f1728] border border-[#1f2b42] hover:border-amber-400/60 transition-all group flex flex-col justify-between"
          >
            <div>
              <div class="flex items-center justify-between text-xs mb-2 gap-2">
                <span class="feather-boss-code px-2 py-0.5 rounded bg-amber-500/15 text-amber-300 font-mono font-bold">{{ boss.code }}</span>
                <span class="text-gray-400">{{ boss.chapter }}</span>
              </div>
              <h3 class="text-base font-bold text-white group-hover:text-amber-400 transition-colors mb-1">
                {{ boss.name }}
              </h3>
              <div class="text-xs text-gray-400 mb-2">
                类型: <span class="text-gray-300">{{ boss.type }}</span>
              </div>
              <p class="text-[11px] text-gray-400 leading-relaxed line-clamp-3 mb-3">
                {{ boss.feature }}
              </p>
            </div>
            <div class="feather-boss-drop pt-3 border-t border-[#1a2335] text-[11px] text-amber-300/90 font-mono">
              <span aria-hidden="true">🎁</span> 核心掉落: {{ boss.drop }}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 社交一键分享横幅 (展示全部11个社交平台) -->
    <div class="content-container w-full py-6">
      <SocialShareBar mode="banner" />
    </div>
  </div>
</template>

<script setup lang="ts">
import GameCanvas from '../components/GameCanvas.vue'
import SocialShareBar from '@/components/SocialShareBar.vue'
import { CHAPTERS_DATA, BOSS_LIST, HERO_CLASSES } from '../data/gameData'
</script>

<style scoped>
.feather-home :is(a, button):focus-visible {
  outline: 2px solid #fbbf24;
  outline-offset: 2px;
}

@media (max-width: 767px) {
  .feather-inline-link {
    min-height: 44px;
    padding-top: 0.5rem;
    padding-bottom: 0.5rem;
  }
}

@media (prefers-reduced-motion: reduce) {
  .feather-pulse-dot {
    animation: none !important;
  }
}

@media (prefers-color-scheme: light) {
  .feather-home :is(a, button):focus-visible {
    outline-color: #b45309;
  }

  .feather-hero-section {
    background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
    border-color: #cbd5e1 !important;
  }

  .feather-ambient-glow {
    opacity: 0.35;
  }

  .feather-hero-badge {
    background: #fef3c7 !important;
    border-color: #f59e0b !important;
    color: #92400e !important;
    box-shadow: none !important;
  }

  .feather-title-accent {
    background: linear-gradient(90deg, #b45309, #d97706, #b45309);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
  }

  .feather-cta-primary {
    color: #0f172a !important;
  }

  .feather-cta-secondary {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }

  .feather-cta-secondary:hover {
    background-color: #f8fafc !important;
    border-color: #d97706 !important;
  }

  .feather-cta-doc {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #b45309 !important;
  }

  .feather-cta-doc:hover {
    background-color: #fffbeb !important;
    border-color: #d97706 !important;
  }

  .feather-spectrum-panel {
    background-color: rgba(255, 255, 255, 0.92) !important;
    border-color: #cbd5e1 !important;
  }

  .feather-spectrum-item:hover {
    border-color: #d97706 !important;
  }

  .feather-demo-section,
  .feather-boss-section {
    background-color: #f1f5f9 !important;
    border-color: #cbd5e1 !important;
  }

  .feather-boss-card {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
  }

  .feather-boss-code {
    background-color: #fef3c7 !important;
    color: #92400e !important;
  }

  .feather-boss-drop {
    border-color: #e2e8f0 !important;
    color: #92400e !important;
  }

  .feather-kicker,
  .feather-accent-amber {
    color: #b45309 !important;
  }

  .feather-accent-cyan {
    color: #0e7490 !important;
  }

  .feather-accent-red {
    color: #b91c1c !important;
  }

  .feather-accent-purple {
    color: #6d28d9 !important;
  }
}
</style>
