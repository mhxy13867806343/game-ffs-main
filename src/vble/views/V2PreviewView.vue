<template>
  <div class="v2-preview-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 顶部横幅 -->
    <header class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-indigo-950/70 via-slate-900/90 to-purple-950/70 border border-indigo-500/30 shadow-[0_0_35px_rgba(99,102,241,0.2)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-56 h-56 bg-indigo-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="absolute left-1/3 -bottom-16 w-64 h-64 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none" aria-hidden="true"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="v2-badge-indigo px-2.5 py-0.5 rounded-full bg-indigo-500/20 text-indigo-300 font-mono font-bold text-xs border border-indigo-500/30 max-w-full break-words leading-snug">
              GENERATION II · PREVIEW
            </span>
            <span class="v2-badge-amber px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 text-xs font-bold border border-amber-500/30 max-w-full break-words leading-snug">
              完整开发暂停中
            </span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0" aria-hidden="true">🚀</span>
            <span class="min-w-0">二代《星海方舟》</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            二代是一代的独立续篇，设定在一代结局 300 年后。本页是二代的独立预告页，先收录目前已确定的设定与开发记录；更完整的内容会在二代开发推进后补充。
          </p>
        </div>
        <div class="v2-actions flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" size="medium" round class="shadow-md font-bold vble-nav-link">
              <template #icon><span aria-hidden="true">←</span></template>
              返回一代首页
            </n-button>
          </router-link>
          <router-link custom to="/vble/v1-progress" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="success" size="medium" round secondary class="vble-nav-link">← 一代开发进度纪要</n-button>
          </router-link>
        </div>
      </div>
    </header>

    <!-- 基本设定 -->
    <section aria-labelledby="v2-basics-heading" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 id="v2-basics-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🌌</span> 基本设定</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs sm:text-sm">
        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800">
          <div class="v2-accent-label font-bold text-indigo-300 mb-1">时间</div>
          <p class="text-gray-300 leading-relaxed">一代结局（第 30 章击败混沌言昭、迎战太阳之影、救出双子）之后 300 年。一代结局作为二代「纪元 0 年」的历史起点。</p>
        </div>
        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800">
          <div class="v2-accent-label font-bold text-indigo-300 mb-1">题材</div>
          <p class="text-gray-300 leading-relaxed">人类与八境文明建造的巨型晶能飞船「星海方舟」启航飞往太空的深空冒险。</p>
        </div>
        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800">
          <div class="v2-accent-label font-bold text-indigo-300 mb-1">主角规模</div>
          <p class="text-gray-300 leading-relaxed">二代仅四人；目标约 24 小时流程，场景量约为一代的 10%。</p>
        </div>
        <div class="p-3 rounded-xl bg-slate-900/60 border border-slate-800">
          <div class="v2-accent-label font-bold text-indigo-300 mb-1">当前状态</div>
          <p class="text-gray-300 leading-relaxed">2026-12-23 用户暂停二代，当前只做一代；二代完整开发仍暂停，待一代验收交付后再正式启航。</p>
        </div>
      </div>
    </section>

    <!-- 三百年时间轴 -->
    <section aria-labelledby="v2-timeline-heading" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 id="v2-timeline-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🕰️</span> 三百年时间轴（纪元 0 年 → 纪元 300 年）</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
        <div v-for="e in timeline" :key="e.era" class="p-3 rounded-xl bg-slate-900/60 border border-indigo-800/40">
          <div class="v2-accent-label font-mono font-bold text-indigo-300">{{ e.era }}</div>
          <div class="font-bold text-white mt-0.5">{{ e.title }}</div>
          <p class="text-gray-300 mt-1 leading-relaxed">{{ e.text }}</p>
        </div>
      </div>
      <p class="v2-source-note text-xs text-slate-300 leading-relaxed">来源：《一代瘦身裁切与二代〈星海方舟〉交接架构报告》§5.1（纪元 0 年与 300 年按 2026-12-26 本地未提交的修订更新，含结局剧透）。</p>
    </section>

    <!-- 一代中的二代预告 -->
    <section aria-labelledby="v2-teaser-heading" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 id="v2-teaser-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🗿</span> 一代中的二代预告（隐藏彩蛋）</h2>
      <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
        2026-12-23 在一代开发者房间的鸣谢碑背面藏入了五人旧约；通关后再读，可以看到二代预告：
      </p>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>混沌言昭败亡三百年后，太阳依然挂在天上。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>四名主角从一代世界中未登场的城市抄近路回家，跌入一座神秘山洞。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>他们遇到一代固定第五人索尔（沿用玩家命名）。索尔讲述太阳和宇宙飞船。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>飞船需要的十二件零件，索尔只找到了三件，剩下九件要拜托四人去找。</span></li>
      </ul>
      <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
        2026-12-26 一代终章「太阳之影」已在本地提交（3d8849eaf，含结局剧透）：一代五人在混沌言昭死后迎战太阳投下的影子，四人战死，索尔独自逃脱。三百年后他在二代遇见四名新主角，并在二代死去。索尔在二代中的死亡时机和死因待定。交接报告的时间轴改写已随同提交；二代完整开发仍暂停。
      </p>
    </section>

    <!-- 二代试玩序章 -->
    <section aria-labelledby="v2-prologue-heading" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 id="v2-prologue-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🛸</span> 二代试玩序章《晨汐首航》</h2>
      <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
        2026-12-23 新增独立的二代试玩序章：一代终战三百年后，从谐律城出发，驾驶晨汐号飞向太空；旧飞空艇的信号灯还能接收五句灯语。序章独立运行，不依赖一代通关档，也不写入一代存档。标题和船名暂定。
      </p>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>可选晨光或暮色航线，从左向右飞行，在上、中、下三轨之间变轨。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>跨一轨消耗一格晶能，斜纹气流额外消耗一格；金色菱形可收录一句灯语。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>抵达后可读回收集到的灯语，漏掉的句子以横线显示，可重飞或切换航线。</span></li>
      </ul>
    </section>

    <!-- 一代传承 -->
    <section aria-labelledby="v2-legacy-heading" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 id="v2-legacy-heading" class="text-lg font-bold text-white flex items-center gap-2"><span aria-hidden="true">🔗</span> 一代 → 二代的传承（规划）</h2>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>一代通关后导出独立的传承 JSON（<code class="v2-inline-code px-1.5 py-0.5 rounded bg-slate-800/80 text-indigo-200 font-mono text-[0.9em] break-all">v1_to_v2_legacy_v1</code>），只包含最小、纯净的快照，不整包搬运一代存档标记。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>记录通关状态与评级、终局队伍的姓名与等级，以及最多 3 件遗物；金币、星尘折算设有上限。</span></li>
        <li class="flex items-start gap-2"><span class="v2-bullet text-indigo-400 font-bold shrink-0" aria-hidden="true">•</span><span>一代的部分资产计划移交二代：云上五国浮空载具包、跨世界图鉴、336 件万象藏品、特效与音频管线等。</span></li>
      </ul>
    </section>

    <!-- 返回一代 -->
    <section aria-labelledby="v2-back-heading" class="v2-back-cta p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-emerald-950/60 border border-emerald-500/30 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <h2 id="v2-back-heading" class="text-base font-bold text-white flex items-center gap-2">
          <span aria-hidden="true">📗</span>
          <span>回到一代</span>
        </h2>
        <p class="text-xs text-gray-300 mt-1">一代官方门户、开发进度纪要与更新日志。</p>
      </div>
      <div class="v2-actions flex flex-wrap gap-2">
        <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }"><n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="info" round class="font-bold vble-nav-link">← 返回一代首页</n-button></router-link>
        <router-link custom to="/vble/v1-progress" v-slot="{ href, navigate, isExactActive }"><n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="success" round secondary class="vble-nav-link">一代开发进度纪要</n-button></router-link>
        <router-link custom to="/vble/updates" v-slot="{ href, navigate, isExactActive }"><n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" round tertiary class="vble-nav-link">更新日志</n-button></router-link>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import '@/vble/styles/core-interactions.css'
const timeline = [
  { era: '纪元 0 年', title: '一代结局', text: '混沌言昭死后，五人迎战太阳投下的影子。四人战死，索尔逃脱，双子获救。' },
  { era: '纪元 1–100 年', title: '晶能复兴', text: '始源晶石解密，光暗合流重建；研习院与公会转型星象联合学府。' },
  { era: '纪元 100–200 年', title: '方舟立项', text: '捕获深空双月与外域信号；八境合建世代飞船「星海方舟」。' },
  { era: '纪元 300 年', title: '二代开幕', text: '四名新主角跌入山洞，遇见索尔，受托寻找飞船剩余的九件零件。' }
]
</script>

<style scoped>
.v2-actions > :deep(.n-button) {
  max-width: 100%;
}

.v2-preview-view .vble-nav-link:focus-visible {
  outline: 2px solid #38bdf8;
  outline-offset: 2px;
}

@media (max-width: 420px) {
  .v2-actions > :deep(.n-button .n-button__content) {
    white-space: normal;
  }
}

@media (prefers-color-scheme: light) {
  .v2-preview-view .header-card {
    background: linear-gradient(135deg, #eef2ff 0%, #ffffff 55%, #f5f3ff 100%) !important;
    border-color: rgba(99, 102, 241, 0.35) !important;
  }

  .v2-preview-view .v2-back-cta {
    background: linear-gradient(135deg, #eff6ff 0%, #ffffff 55%, #ecfdf5 100%) !important;
    border-color: rgba(16, 185, 129, 0.35) !important;
  }

  .v2-preview-view .v2-badge-indigo {
    background-color: #e0e7ff !important;
    color: #3730a3 !important;
    border-color: rgba(79, 70, 229, 0.35) !important;
  }

  .v2-preview-view .v2-badge-amber {
    background-color: #fef3c7 !important;
    color: #92400e !important;
    border-color: rgba(217, 119, 6, 0.4) !important;
  }

  .v2-preview-view .v2-accent-label,
  .v2-preview-view .v2-bullet {
    color: #4338ca !important;
  }

  .v2-preview-view .v2-source-note {
    color: #475569 !important;
  }

  .v2-preview-view .v2-inline-code {
    background-color: #eef2ff !important;
    color: #3730a3 !important;
  }
}
</style>
