<template>
  <div class="v1-progress-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 顶部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-emerald-950/60 border border-emerald-500/30 shadow-[0_0_30px_rgba(16,185,129,0.15)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-48 h-48 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 mb-2 flex-wrap">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-mono font-bold text-xs border border-emerald-500/30">
              GENERATION I · DEV PROGRESS
            </span>
            <span class="text-xs text-gray-400">整理日期：2026-12-23（上海时间）</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>📗</span> 一代开发进度纪要
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            一代（第 1–30 章光暗合流主线）已基本完成收尾。本页汇总一代最近几天（12-21、12-22）与今天（12-23）的开发进展、收口决策和后续验收安排。内容依据游戏仓库的提交记录、<code>docs/PROJECT_SCHEDULE.md</code> 与 <code>docs/V1_TO_V2_SCOPE_CUT_AND_HANDOFF_2026-12-23.md</code> 整理，只记录已发生的开发事实。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start md:self-auto">
          <router-link to="/vble/v2">
            <n-button type="primary" size="medium" round class="shadow-md font-bold">
              <template #icon><span>🚀</span></template>
              前往二代页面 →
            </n-button>
          </router-link>
          <router-link to="/vble/updates">
            <n-button type="info" size="medium" round secondary>更新日志</n-button>
          </router-link>
          <router-link to="/vble">
            <n-button size="medium" round tertiary>返回一代首页</n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 概览 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div v-for="s in summaryCards" :key="s.label" class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">{{ s.label }}</div>
        <div class="text-lg sm:text-xl font-black font-mono mt-1 leading-tight" :class="s.color">{{ s.value }}</div>
        <div class="text-[10px] text-gray-500 mt-0.5">{{ s.note }}</div>
      </div>
    </div>

    <!-- 一代收口 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🏁</span> 一代收口：范围与终点</h2>
      <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
        2026-12-23 的《一代瘦身裁切与二代〈星海方舟〉交接架构报告》明确：一代主线推进至第 30 章，击败最终 Boss（皇帝言昭 → 混沌言昭）、救出双子、复原世界并播放尾声后正式结束，不再继续扩编周边支线与微工坊。已合入一代的功能与存档键不删除，保持旧档兼容，通过「功能冻结 + 入口收束 + 资产移交二代」完成瘦身。
      </p>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
        <div class="p-3 rounded-xl bg-slate-900/60 border border-emerald-800/40">
          <div class="font-bold text-emerald-300 mb-1.5">✅ 核心保留</div>
          <ul class="space-y-1 text-gray-300">
            <li>• 序章 + 30 章主线（光明篇 / 黑暗篇 / 合流篇）与终局收尾、尾声</li>
            <li>• 核心战斗与养成：49 职业、50 炼金、50 驭兽、30 青魔法等，转入数值平衡与回归</li>
            <li>• 已实现的通关评级（S/A/B/C/D）与《遗忘篇》已落盘内容</li>
            <li>• 音画资源与体验辅助：难度与免遇敌、快捷传送、无障碍、手柄提示、存档体检、图鉴与音乐盒等</li>
          </ul>
        </div>
        <div class="p-3 rounded-xl bg-slate-900/60 border border-rose-800/40">
          <div class="font-bold text-rose-300 mb-1.5">⏸ 冻结 / 停做（移交二代或封存）</div>
          <ul class="space-y-1 text-gray-300">
            <li>• 星辉研习院、冒险者公会、体验与辅助中心的同类微工坊、明信集、古董匣停止新增</li>
            <li>• 200 级亡灵之城、地狱篇 24 层等大型异界地城不并入一代主干</li>
            <li>• 万象栖息地与大世界微挑战停止扩充新支路</li>
            <li>• <code>art-review/</code> 未审候选图包不再接入一代发行包</li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 最近进展 -->
    <section class="space-y-4">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🗓️</span> 最近进展（2026-12-21 ～ 12-22）</h2>
      <div v-for="d in recentDays" :key="d.date" class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="flex items-center gap-2 flex-wrap border-b border-slate-800/80 pb-2">
          <span class="text-base font-bold text-white">{{ d.title }}</span>
          <span class="text-xs font-mono text-gray-400">📅 {{ d.date }}</span>
        </div>
        <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
          <li v-for="(item, i) in d.items" :key="i" class="flex items-start gap-2">
            <span class="text-cyan-400 font-bold shrink-0">•</span><span>{{ item }}</span>
          </li>
        </ul>
      </div>
    </section>

    <!-- 今天 -->
    <section class="space-y-4">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>📌</span> 今天的进展（2026-12-23）</h2>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="text-base font-bold text-white">方向调整</div>
        <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
          <li v-for="(item, i) in todayDirection" :key="i" class="flex items-start gap-2">
            <span class="text-amber-400 font-bold shrink-0">•</span><span>{{ item }}</span>
          </li>
        </ul>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="text-base font-bold text-white">主线收尾：序章、终战、片尾与 END（世界分支）</div>
        <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
          <li v-for="(item, i) in todayStory" :key="i" class="flex items-start gap-2">
            <span class="text-cyan-400 font-bold shrink-0">•</span><span>{{ item }}</span>
          </li>
        </ul>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="text-base font-bold text-white">新游戏、休整点与辅助功能</div>
        <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
          <li v-for="(item, i) in todaySystems" :key="i" class="flex items-start gap-2">
            <span class="text-cyan-400 font-bold shrink-0">•</span><span>{{ item }}</span>
          </li>
        </ul>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="text-base font-bold text-white">主线引导与存读档打磨（按章节）</div>
        <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
          <li v-for="(item, i) in todayGuidance" :key="i" class="flex items-start gap-2">
            <span class="text-cyan-400 font-bold shrink-0">•</span><span>{{ item }}</span>
          </li>
        </ul>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="text-base font-bold text-white">体验与辅助中心：纯一代实用工具与趣味互动（Wave 1–17）</div>
        <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
          今天共完成 Wave 1–17，累计 67 项新功能/升级与 202 张无损像素配图，每波终检 <code>tools/audit_release_readiness.py --summary</code> 均为 17/17 通过。
        </p>
        <div class="overflow-x-auto">
          <table class="w-full text-xs text-left border-collapse">
            <thead>
              <tr class="text-cyan-300 border-b border-slate-700">
                <th class="py-2 pr-3 whitespace-nowrap">波次</th>
                <th class="py-2 pr-3 whitespace-nowrap">时间</th>
                <th class="py-2">内容</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="w in todayWaves" :key="w.wave" class="border-b border-slate-800/70 align-top">
                <td class="py-2 pr-3 font-mono text-emerald-300 whitespace-nowrap">{{ w.wave }}</td>
                <td class="py-2 pr-3 font-mono text-gray-400 whitespace-nowrap">{{ w.time }}</td>
                <td class="py-2 text-gray-300">{{ w.text }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- 后续安排 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🧭</span> 后续安排（摘自交接报告）</h2>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-bold shrink-0">•</span><span>阶段 B · 2027-01-01 至 01-20：从标题页开新档，不改档、不跳关，实走第 1–30 章直至通关并导出传承档。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-bold shrink-0">•</span><span>阶段 C · 2027-01-21 至 02-15：真机窗口验收战斗帧率、数值与职业平衡、音频、手柄/键鼠与长程切图稳定性。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-bold shrink-0">•</span><span>阶段 D · 2027-02-16 至 03-01：导出干净发行包并复测；2027-03-01 一代验收交付后转入二代开发。</span></li>
      </ul>
      <p class="text-[11px] text-gray-500">里程碑：2026-12-30 首轮整合试玩版 → 2027-02-05 首轮全流程复测 → 2027-03-01 一代正式开发交付验收。</p>
    </section>

    <!-- 二代入口 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-indigo-950/60 via-slate-900/80 to-purple-950/60 border border-indigo-500/30 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
      <div>
        <div class="text-base font-bold text-white">🚀 二代《星海方舟》</div>
        <p class="text-xs text-gray-300 mt-1">一代结局 300 年后的独立篇章，已有独立预告页面。</p>
      </div>
      <router-link to="/vble/v2">
        <n-button type="primary" round class="font-bold">跳转到二代页面 →</n-button>
      </router-link>
    </section>
  </div>
</template>

<script setup lang="ts">
const summaryCards = [
  { label: '一代状态', value: '基本完成', note: '进入收尾打磨与验收', color: 'text-emerald-400' },
  { label: '主线范围', value: '序章 + 30 章', note: '第 30 章混沌言昭终战收官', color: 'text-cyan-400' },
  { label: '今日新增', value: '67 项 / 202 图', note: '体验与辅助中心 Wave 1–17', color: 'text-amber-400' },
  { label: '交付目标', value: '2027-03-01', note: '一代正式开发交付验收', color: 'text-purple-400' }
]

const recentDays = [
  {
    date: '2026-12-21',
    title: '批量开发与世界探索并行',
    items: [
      '星辉研习院、冒险者公会、体验与辅助中心三大模块完成 47 批定时开发，新增 282 套图文交互功能与 846 张原创像素配图，17:40 收官，终检 17/17 通过。',
      '世界分支并行开发世界探索新玩法及配图，首批为飞龙巢内巢分火与马特尔矿镇验矿。'
    ]
  },
  {
    date: '2026-12-22',
    title: '继续批量开发，世界探索夜间提前收尾',
    items: [
      '三大模块完成 Swarm 定时开发 Batch 48–61 共 14 批，新增 84 套图文功能与 252 张原创像素配图，终检 17/17 通过。',
      '世界分支继续两路世界探索玩法；夜间按要求提前停止，第 44 至 47 批共 8 项玩法、24 关推送到世界分支。'
    ]
  }
]

const todayDirection = [
  '早上确定分代收尾：一代第 30 章最终 Boss 胜利即收尾；同时产出《一代瘦身裁切与二代〈星海方舟〉交接架构报告》。',
  '随后用户暂停二代，当前只做一代；二代衔接扩展暂停。',
  '用户明确移动端不用管，今天只验收桌面端。',
  '14:48–14:51 确认 22 项一代桌面端收尾功能并锁定范围；之后按用户要求追加新游戏补给、开局装备、各章固定休整点与游戏辅助齿轮。'
]

const todayStory = [
  '09:53 混沌言昭终战后播放制作名单和终曲，以 END 收尾，保留战绩与通关存档。',
  '09:55 确认五人姓名和外观后播放动态序章；序章随后加入晨钟、神殿和出发簿等像素小景，并支持暂停与四档阅读速度。',
  '10:56 可从正式通关档详情只读重看片尾和 END，并返回原详情。',
  '11:09 END 增加八人归乡和城门灯影的四十帧像素演出。',
  '13:57 旧档首次完成尾声时补播制作名单与 END；序章与 END 支持按键回翻、一次性竖琴提示音。',
  '14:36–14:46 修复首帧暂停与跳过失效、双击越过 END 或误写通关档等问题；建队姓名写入序章签名情节。',
  '14:57 序章和片尾支持分段跳转、快捷暂停、隐藏操作栏、倍速记忆和按档续看；存读档可按通关、周目和终战前进度筛选。',
  '15:06 终战前在大陆提醒存档，混沌言昭战败后可选档重读。',
  '15:21 标题页可选档重看序章和欣赏终曲，片尾按周目回顾旅程；读档前回顾已完成剧情，战败显示本场战况。',
  '15:24–15:30 通关纪念卡：用归乡画面与周目战绩绘制，可编辑题词、署名或隐名，导出 PNG。',
  '16:19 一代开发者房间鸣谢碑藏入五人旧约，通关后再读可见二代预告。'
]

const todaySystems = [
  '新游戏补给：保留默认 500 G，另赠 1000 G，恢复药、以太、不死鸟之尾、解毒药、眼药各 5 个，只在确认新游戏时发放。',
  '新游戏装备：五人各穿短剑、木盾、皮帽、皮夹克、青铜戒指，并免费学习小回复、解毒、小火焰、小冰雹；不改旧存档。',
  '各章固定休整点：每章及主线 Boss 战前增设睡觉营地和回复泉；帐篷或小屋消耗一件，泉水使全队 HP、MP 全满并清除异常。',
  '游戏辅助齿轮：标题、开局及探索右上角可开关 1–4 倍速、经验加成、金币保底、不死、锁定 HP/MP、免异常、装备位置及隐藏道具查询等，进度随档保存。',
  '15:34 将怪物、剧情遭遇及玩法静态表迁入 JSON（json/static/）并更新离线校验。',
  '15:42 修复始源神殿泉水和影岛营地点击误选居民的问题。'
]

const todayGuidance = [
  '第一章与开局：晨钟引导新队伍找到宁静村与村长；郊外提前显示进殿等级差距。',
  '猎龙与世界树：龙栖岭按装备和职业指引猎龙战；携带开局短剑的队伍也能看到战前换装提示。',
  '海角与海底：随夜歌、补给与水将战果更新往返提示；海角镇入场等级不足时提示光队可前往的练级地图。',
  '烬堡与织造城：按光暗队伍提示战前准备，引导至船舱治疗并提前显示织造城等级要求。',
  '沙月城与古王遗都：按剧场和反击进度恢复路线提示；补全遗都离场后的王陵与戈闻指引。',
  '影乡：离村补给后按族长证言和忍术学习状态提示回程，返艇保留船舱医务与甲板练级提示。',
  '秘法都攻城与终战前：按队伍伤势和物资指引回复泉，补齐倒地撤退路线，并统一战前回复泉指引。',
  '八道裂口与黄昏界：按玩家存档标注章节范围；战后低血时提示休养。',
  '通关后：指引内殿南桥、回复泉和纪事人回看入口。'
]

const todayWaves = [
  { wave: 'Wave 1', time: '09:48', text: '一代瘦身裁切报告；同期 7 套二代衔接功能随后按指示暂停扩展。' },
  { wave: 'Wave 2', time: '09:58', text: '一代精简模式大厅落地（研习院折叠至核心 13 项、公会折叠至核心 11 项）+ 4 套收口图文功能。' },
  { wave: 'Wave 3', time: '10:27', text: '49 职业、50 炼金 / 30 青魔法、12 据点补给声景等 3 套实用攻略图文工具。' },
  { wave: 'Wave 4', time: '11:12', text: '50 驭兽 / 9 合体技、属性异常战术卡、通关前收集自查仪 3 套。' },
  { wave: 'Wave 5', time: '12:09', text: '5 主角成长配装卡、原声带情绪歌单手册 2 套。' },
  { wave: 'Wave 6', time: '13:33', text: '黑 / 白 / 时 / 召唤法术速查卡、装备神兵图谱 2 套。' },
  { wave: 'Wave 7', time: '14:54', text: '消耗道具图鉴、30 章世界观词典 2 套。' },
  { wave: 'Wave 8', time: '15:03', text: '快捷键图板、伤害治疗试算器、分阶段练级指南 3 套。' },
  { wave: 'Wave 9', time: '15:11', text: '开荒避坑清单、隐藏机制小百科、护眼预设、旅团履历名录卡 4 套。' },
  { wave: 'Wave 10', time: '15:20', text: '弱点快答、连招剧场、五主角合拍、星辉魔骰、听音猜曲 5 套趣味互动。' },
  { wave: 'Wave 11', time: '15:30', text: '光暗水晶符文翻板、随机挑战签筒、炼金试配沙盒、羁绊测验、旅途回忆录墙 5 套。' },
  { wave: 'Wave 12–13', time: '16:00', text: '5 套策略工具（怪物图鉴、斗技场备战、阵容体检、JP 规划、装备对比）+ 5 套休闲小游戏。' },
  { wave: 'Wave 14–16', time: '16:32', text: '体验中心升级为常用置顶 + 5 大分类 + 关键词搜索；新增垂钓、滑行迷宫、跑商等小游戏与锻造、拼图、烟花等彩蛋。' },
  { wave: 'Wave 17', time: '16:57', text: '封板：召唤兽演出剧场、元素三角对决、荣誉称号名片柜 3 套。' }
]
</script>
