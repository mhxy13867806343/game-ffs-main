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
            <span class="text-xs text-gray-400">整理日期：2026-12-26（上海时间）</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>📗</span> 一代开发进度纪要
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed">
            一代（第 1–30 章光暗合流主线）已基本完成收尾。本页汇总一代最近几天（12-21、12-22）、12-23 与 12-24 上午的开发进展、收口决策和后续验收安排。内容依据游戏仓库的提交记录、<code>docs/PROJECT_SCHEDULE.md</code> 与 <code>docs/V1_TO_V2_SCOPE_CUT_AND_HANDOFF_2026-12-23.md</code> 整理，只记录已发生的开发事实。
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
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>📌</span> 12-23 白天的进展</h2>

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

    <!-- 12-23 晚间与 12-24 上午 -->
    <section class="space-y-4">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🌙</span> 12-23 晚间与 12-24 上午的进展</h2>
      <p class="text-xs text-gray-400">依据 <code>codex/world-20261215</code> 分支提交记录、<code>docs/PROJECT_SCHEDULE.md</code>、<code>docs/CODEX_2026-12-23.md</code> 与 <code>docs/CODEX_2026-12-24.md</code> 整理。晚间增量保留在本地 Codex 分支；验证均为隔离无窗口测试，尚未做窗口目测。</p>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="flex items-center gap-2 flex-wrap border-b border-slate-800/80 pb-2">
          <span class="text-base font-bold text-white">12-23 晚间 · 休整建议与一代桌面追加</span>
          <span class="text-xs font-mono text-gray-400">📅 2026-12-23 21:06 – 21:32</span>
        </div>
        <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">21:03 用户追加一项一代功能（休整建议）；随后晚间追加，先完成已列 25 项，范围限定为桌面端一代的战斗、手记、补给、换装及探索体验，不扩二代。</p>
        <ul class="space-y-2 text-xs sm:text-sm text-gray-300">
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:06</span><span><strong class="text-white">营地和回复泉按实际伤势与库存给出休整建议</strong>：物资、伤势或异常变化时更新建议，显示恢复后仍缺的 HP、MP 和剩余异常；效果相同时提示保留小屋。选择仍由玩家确认，不改焦点、价格、扣除规则或存档格式。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:28</span><span><strong class="text-white">串联旅途手记、营地夜话、商店保护、战斗辅助与通关荣誉</strong>：晚间追加一代桌面 25 项：战斗与结局 9 项（同进程再战对比、战报、濒危提醒、通关个人荣誉、蓄力范围、魔法快捷键、状态剩余时长、治疗预览、指令记忆）；探索与手记 10 项（逐人休整预览、出发缺货提醒、存档备注与检索、休整记录、剧情回看、营地夜话、分队预览、洞窟足迹、剧情节点提醒、战败遗言）；商店与换装 6 项（F6 同款锁定或保留数量、F7 按目标填单、F8 本店逐单找回、Ctrl/⌘+Z 恢复当前角色入页装备、方案缺件查持有人和图鉴已知来源）。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:29</span><span><strong class="text-white">手记：按角色核对魔法快捷格并逐项管理补给目标和装备锁</strong>：新页按当前职业解析四格魔法，显示补给保留量、目标差额及同款锁，确认后单独清除。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:31</span><span><strong class="text-white">道具店：合并手填补货单并实时显示实付总价与金币缺口</strong>：F7 只追加差额，成交数量退出待购单，批量时按原限购与容量规则更新总价及余额。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:32</span><span><strong class="text-white">商店：一键出售前核对可售库存、保护数量和实际入账</strong>：一键出售按所选品种的全部可售库存预览，普通出售仍按填写数量；确认前重算，数量、保护或入账变化需重新确认。</span></li>
        </ul>
        <p class="text-[11px] text-gray-500">20:40 另在 <code>antigravity/starlight-academy-20261215</code> 分支新增 <code>configs/</code> 完整配置（14 份 JSON + 3 份 MD），已在本站「配置文件」页展示。</p>
      </div>

      <div class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
        <div class="flex items-center gap-2 flex-wrap border-b border-slate-800/80 pb-2">
          <span class="text-base font-bold text-white">12-24 上午 · 一代桌面追加 20 项（10:08 清单 20/20 完成）</span>
          <span class="text-xs font-mono text-gray-400">📅 2026-12-24 09:43 – 12:33</span>
        </div>
        <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">用户确认全部开发，先完成 20 项清单再追加有价值的功能，计划上海时间 17:35 结束。截至 10:08，清单 20 项已全部完成（20/20）；随后 10:09–12:33 又完成 56 项追加改进（追加 01–56），并修复了追加 18 引入的一处回归，以及波间整备回复量误计入上一波行动者战绩的问题。</p>
        <ul class="space-y-2 text-xs sm:text-sm text-gray-300">
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:43</span><span><strong class="text-white">存档：支持锁定防误删覆盖及久别归来的剧情回顾</strong>：存档编辑窗口新增锁定，保护覆盖、混合删除及整库导入；经存档页读取距保存满三天的剧情档时，先显示该档前情、去向及备注。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:44</span><span><strong class="text-white">战后按血量优先补给并保留指定数量的恢复药</strong>：手记随身设置可选战后补血阈值 25/50/75/100%，默认关闭、保留三瓶，终战不消耗。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:46</span><span><strong class="text-white">战斗道具快捷栏支持共享换绑和库存检查</strong>：全队道具栏 5–8 默认恢复药、以太、不死鸟之尾、解毒药，可在列表换绑，按实时库存进入原选人流程。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:47</span><span><strong class="text-white">战斗：近期行动、致倒招式复盘与首次无伤纪念章</strong>：手动战斗按 L 查看 60 条战况；战败时统计最近十次倒地和敌方主动致倒技能；首个无伤胜利给每位 Boss 一枚手记纪念章。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:48</span><span><strong class="text-white">装备愿望单记录缺款报价并在购买后清除</strong>：普通装备商店单买或批量缺款时，记录导致超支的装备、店名及单价，手记显示差额并可移除，购买后清理。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:49</span><span><strong class="text-white">新装备入包后按实际队员资格提示显著提升</strong>：登记最近 20 件新装备，下次打开队伍菜单时按真实装备预览推荐提升明显的候选，不自动换装。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:53</span><span><strong class="text-white">装备：三槽整队方案，支持跨队员换装及缺件保护</strong>：装备页进入装备方案→整队方案，3 个槽位随存档保存；只对同一组出战成员生效，缺件或库存变化时拒绝且不改动。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:55</span><span><strong class="text-white">对白：完整读完才记录，重看自动快进并允许暂停</strong>：主线对白按节拍、阶段与全文摘要在本机记录已读；快进默认开启，按确认暂停本段，可在手记中关闭。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:56</span><span><strong class="text-white">探索小地图支持四类手动标记与分区保存</strong>：小地图右键可放置宝箱、暗道、危险、待办四类标记，每图最多 20 个，迷雾地图不启用。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:58</span><span><strong class="text-white">手记：跨层迷宫进度与藏室未开宝箱近距感应</strong>：手记迷宫探索按 21 组共 65 个地图 ID 合并统计，其余有登记宝箱的地图单列；对 7 个登记隐秘区域内已出现的未开箱作 128 像素近距提示，迷雾下不提示。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:00</span><span><strong class="text-white">片尾：五人按本档等级与个人战绩留下归途寄语</strong>：片尾旅程回顾后加入五人归途寄语，按所选档的姓名、等级及输出/治疗/承伤最高项取词，老档缺战绩时回退。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:04</span><span><strong class="text-white">探索：同种讨伐连胜结算和巡游首领出场预兆</strong>：普通随机战与普通明怪按同种连胜计数，连续讨伐后额外结算本场金币 20%（向上取整），逃跑或战败中止；巡游首领出场前显示 1.25 秒双环预兆。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:08</span><span><strong class="text-white">旅途：行进队员提示与七位居民的章节闲谈</strong>：队员行进中提示重伤、附近明怪与缺药，单次访问每类一次，可在随身设置中按档关闭；七位居民各追加四段闲谈。至此 12-24 追加清单 20/20 完成。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:09</span><span><strong class="text-white">旅途手记：查看连胜物种和下次加奖距离</strong>：清单完成后的追加 01：旅途手记 → 个人荣誉显示讨伐物种、已连胜场次、下次加奖距离与中断条件。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:10</span><span><strong class="text-white">探索：手记汇总各地图的手动标记与方位</strong>：追加 02：旅途手记 → 迷宫探索末尾按地图列出自己留下的标记、类别、九宫方位与相对位置；未收录的地图暂回退为地点编号。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:13</span><span><strong class="text-white">手记：跨地图整理标记并隔离竞技场各层</strong>：追加 03：可在随身设置中跨地图改类、逐个确认移除标记；深渊竞技场入口与各层分开记录，旧标记保留于手记并说明楼层未知，室内按房名展示。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:15</span><span><strong class="text-white">小地图：追踪手动标记并随档恢复方向提示</strong>：追加 04：可在小地图右键或随身设置中追踪一个手动标记，仅在同一地图用虚线和圆环提示方向；改类后保留追踪，移除标记则取消，读档时丢弃失效坐标。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:17</span><span><strong class="text-white">探索：放大小地图查看泉水营地位置、恢复规则和物资</strong>：追加 05：放大小地图后显示青色回复泉和金色营地，悬停可读取实时库存与恢复规则。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:19</span><span><strong class="text-white">旅途手记：合并补货与愿望装备的出发预算</strong>：追加 06：手记随身设置按商店单价、补货净缺口和装备愿望单上次报价显示预算差额。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:20</span><span><strong class="text-white">商店：补货填单后提示仍缺的物资</strong>：追加 07：道具店按 F7 填单后，按实际订单提示仍未满足的补货目标；超过两种时列出第一项和总种数。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:23</span><span><strong class="text-white">战前整备：手记可更改战斗道具快捷键</strong>：追加 08：手记随身设置可在战前换绑战斗道具快捷键 5–8，选首项可恢复默认；库存为零时保留原绑定，补货后可继续使用。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:25</span><span><strong class="text-white">存档：终战重选档预览战斗补给、快捷键与库存差异</strong>：追加 09：终战前重新选档时直接显示该档的五项战斗补给，悬停与存档详情显示该档 5–8 键快捷道具的库存，双档对照时逐项列出差异。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:26</span><span><strong class="text-white">战后补血：预估用药并一键加入补货目标</strong>：追加 10：按当前伤势与保留量预估所需恢复药，可手动加入补货目标，不会降低已有目标。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:28</span><span><strong class="text-white">战斗：记录整场道具净变化和当前快捷栏库存</strong>：追加 11：按 L 查看的战况列出快捷道具库存，战况与结算显示相对首波的物资净变化（多波战斗以首波库存为基准）。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:29</span><span><strong class="text-white">战斗：快捷键区分道具缺货和暂时禁用</strong>：追加 12：快捷道具提示区分已用完、未收录和当前禁止使用三种情况，绑定都会保留。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:35</span><span><strong class="text-white">战前整备：按队员搜索并绑定战斗魔法</strong>：追加 13：手记随身设置可在战前按队员点击配置魔法快捷键 1–4，按名称或类别搜索，并按当前 MP 显示预计可用次数；职业不符或未习得的旧绑定显示为暂不可用并保留，除非手动清除。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:37</span><span><strong class="text-white">战斗：快捷施法提示实际耗魔与封锁原因</strong>：追加 14：战斗中快捷施法失败时，显示该魔法的禁用原因；若因 MP 不足，同时列出当前 MP 与所需 MP。当前无法使用魔法时提示原绑定已保留；当前职业未开放或尚未习得时，也保留原绑定。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:38</span><span><strong class="text-white">战况：显示本回合魔法快捷键和使用条件</strong>：追加 15：战斗中按 L 打开的战况页，按当前行动者列出已绑定的魔法快捷键 1–4、即时耗魔和禁用原因，并显示当前 MP；当前职业不符或未习得的绑定会单独注明。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:39</span><span><strong class="text-white">转职：提示本次停用或重新可用的魔法快捷键</strong>：追加 16：转职成功后提示本次变为暂不可用、以及重新可用的魔法快捷键；原绑定不变。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:42</span><span><strong class="text-white">存档：按队员查看并比较魔法快捷键</strong>：追加 17：存档详情与双档对照按队员展示魔法快捷键 1–4；名称从静态目录翻译，不读取当前习得表。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:44</span><span><strong class="text-white">战斗：R 键按当前技能页调取剧情特技</strong>：追加 18：按 R 可调取上次的剧情技能，并按本轮正式技能页定位；职业不符、道具耗尽、空记录和防御待确认会分开提示。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:46</span><span><strong class="text-white">背包：按 F5 推荐单体用药对象并预告实际效果</strong>：追加 19：背包中按 F5 为单体用药推荐同伴，按 HP/MP 缺口比例、复活资格和可解除异常数选择，同分沿用原队列顺序，并限定在当前可见分队；F5 只切换所选同伴，不使用道具。没有需要这件道具的同伴时，提示当前没有需要这件道具的同伴。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:49</span><span><strong class="text-white">背包：悬停逐人比较回复效果与剩余异常</strong>：追加 20：在背包中悬停单体道具的目标栏时，逐人显示恢复前后的数值、可解除的异常和仍残留的异常，并标出当前选中的同伴；只列出当前可见分队。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:55</span><span><strong class="text-white">战斗：修复道具快捷键调取时的数组类型错误</strong>：修复追加 18 的回归：调取道具时不再给强类型页签赋空数组。隔离无窗口验证了终战中用 5 号键消耗生鱼片、1 号键火魔法，以及 R 重选剧情预判。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:55</span><span><strong class="text-white">战斗：胜败页可翻阅战绩与最近六十条行动</strong>：追加 21：胜利页和战败页可按 L 或「战斗复盘」查看本场战绩与最近 60 条行动（最新在前）；左右键切页，上下键和翻页键滚动，Esc 返回原来的焦点。翻页和关闭不会重算奖励。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:57</span><span><strong class="text-white">存读档：按列表实际顺序支持键盘翻页和首末跳转</strong>：追加 22：读档页和存档列表可按 Home / End 把焦点移到首条或末条记录，按 PgUp / PgDn 根据可见高度翻页；按筛选后的显示顺序移动，不改变当前选择或批量勾选。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:58</span><span><strong class="text-white">存读档：快捷搜索并安全定位首条匹配记录</strong>：追加 23：存读档页按 Ctrl / ⌘ + F 聚焦搜索框并全选已有文字，回车把焦点移到筛选后的第一条记录；没有匹配时焦点留在输入框，不会误选下方的新增存档。提交检索只移动焦点。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:00</span><span><strong class="text-white">战斗：行动记录支持键盘翻页并恢复原指令焦点</strong>：追加 24：战斗中按 L 打开行动记录时，焦点落在正文，可用 PgUp / PgDn、Home / End 翻页；按 Esc 关闭后回到原来的指令焦点。记录已打开时不会再叠开一份。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:04</span><span><strong class="text-white">连战：保留波间药品选择，支持快捷选药和整备内键盘导航</strong>：追加 25–26：波间整备使用道具后保留同一种药和所选队员，该药耗尽后要求重新选择，不会改用其他药。按下使用后若改了道具或队员、队伍被替换，或重复点击继续，不会误用道具或跳波。按 5–8 只选对应的快捷道具，空槽或波间不可用的道具不会代用；Tab 只在整备层内循环。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:06</span><span><strong class="text-white">连战：预览波间用药效果并按实际伤势推荐队员</strong>：追加 27–28：波间整备按 F5 推荐单体用药对象；悬停队员栏可预览每位队员的收益与剩余异常。普通治疗不会复活倒地队员，禁魔状态下不会白白消耗以太，装备带来的常驻急速不会被净化；命名道具按背包中的真实键查询。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:07</span><span><strong class="text-white">连战：出发前预告下一位裂口将与倒地石化名单</strong>：追加 29：整备的「继续下一战」按钮会预告下一波序号、裂口将姓名，以及倒地和石化的人数，悬停可列出具体队员；换波后旧按钮失效，不会误操作。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:08</span><span><strong class="text-white">连战：按实际恢复和消耗记录波间补给</strong>：追加 30：波间用药会写入战斗记录，附上波次、用药对象或实际生效人数、恢复总量、解除的状态项数和剩余数量；没有效果时明确提示未消耗。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:10</span><span><strong class="text-white">连战：键盘逐人查看补给效果并同步刷新选择提示</strong>：追加 31：波间整备按 F6 查看下一位队员的用药效果，按 Shift + F6 查看上一位；手动更换道具或目标时提示同步刷新，群体道具会注明对全队生效。预览不会消耗道具。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:13</span><span><strong class="text-white">战斗：连战行动标记波次并独立汇总每波战绩</strong>：追加 32–33：连战中的行动记录会按波次或形态标记；按 L 打开的复盘新增分波战绩页，保留每一波的敌名、胜败和三项合计。单场战斗仍为两页。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:14</span><span><strong class="text-white">战斗：再战跨波显示进度，避免比较不同敌人的余血</strong>：追加 34：重新挑战时，如果上次与本次到达的波次不同，会显示两次各自到达的波次及胜败；只有在同一波时才比较回合数和敌方剩余血量。该记录只在本次运行中保留，不写入存档。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:15</span><span><strong class="text-white">胜利：在复盘整页查看本次奖励和队员成长</strong>：追加 35：胜利后的复盘新增整页奖励明细，按实际结算展示掉落、待领取奖励、青魔法，以及队员和后备的成长；没有战绩的研习只显示奖励页。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:17</span><span><strong class="text-white">结算：按实际入账显示金币和掉落容量上限</strong>：追加 36：胜利页和复盘会显示金币实际入账的数量，并逐条标出因容量上限而溢出的掉落；沿用原有的堆叠和唯一物品规则，不改动原奖励表。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:19</span><span><strong class="text-white">结算：在明细解释地区、强敌、深渊与装备奖励修正</strong>：追加 37：奖励明细会汇总实际结算中的地区倍率、动态强敌最高倍率、深渊，以及极速经验和猫耳帽在上限前的加成；只做展示，不会重新计算或发放奖励。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:20</span><span><strong class="text-white">修复连战整备的回复量误计入上一波行动者战绩</strong>：波间整备使用补给产生的回复量，不再被算进上一波行动队员的个人治疗战绩；下一波战斗中的治疗仍正常计入。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:24</span><span><strong class="text-white">商店：按钱包容量全额回收并逐行预览可售数量</strong>：追加 38–39：普通出售、批量出售和一键出售共用按货架顺序全额收款的规则，钱包空间不足或没有正回收价的物品留在背包；数量提示显示可售数量与入账金额，悬停可逐行预览“填、售、余”，成交后扣减已填写的待售数量。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:26</span><span><strong class="text-white">商店：按 F9 在其他商品预算内填入本行最大数量</strong>：追加 40：F9 为当前行填入可负担的最大购买量，或可全额收款的最大出售量；批量填写时会保留其他已填行占用的预算，持有上限沿用真实堆叠与店内限购，装备批量购买也会显示总价。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:28</span><span><strong class="text-white">商店：按 F10 翻阅本次买卖明细和库存变化</strong>：追加 41：F10 打开明细核对本次购买或出售，按单项或批量显示小计、差额、库存变化，以及受保护和超量的件数；按 Esc 返回货架并恢复原焦点。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:29</span><span><strong class="text-white">商店：核单时可清空并撤销当前订单填写</strong>：追加 42：F10 核单窗口可清空本单填写的数量，关闭前可以撤销；其他模式和未列出的行保持不变，若数量、货架、档案或容量已变化，则不用旧单覆盖后来的填写。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:34</span><span><strong class="text-white">商店：支持按出售记录分件找回并保留最近整笔快捷操作</strong>：追加 43–44：Shift+F8 打开本次到店的卖出记录（最新在前），可挑选任意一笔，按原成交单价分件找回，并可按余额和背包空间填入最多数量；F8 仍找回最近一整笔。离开商店后记录清空，凭据失效。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:36</span><span><strong class="text-white">商店：按 Shift+F7 优先为选中商品分配补货预算</strong>：追加 45：道具店买入页按 Shift+F7 在保留手填数量及其花费后，先为当前选中商品、再按货架顺序补入补货缺口，只填写订单、不自动购买；若已填商品超出余额，则保留原单并提示差额。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:38</span><span><strong class="text-white">商店：核单逐项列出缺货和限购并计算加购费用</strong>：追加 46：道具店 F10 核单按可成交数量逐项列出补货目标缺口，标明可加购件数与价格、单次限购后仍缺的件数，以及本店未售的物品，并合计可加购部分另需的金币。尚未填写但有缺口时只读显示缺口；空单且没有缺口时仍提示先填写数量。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:40</span><span><strong class="text-white">商店：卖空后仍提示下一笔找回内容和缺款缺位</strong>：追加 47：货架卖空后，详情仍显示按 F8 将找回的下一笔商品、数量和退还金币，以及 Shift+F8 可选的笔数和离店失效提示；找回失败时列出背包还少几件空间、还差几 G。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:43</span><span><strong class="text-white">宿屋：预览逐人恢复与住宿余额，结算显示实际治疗总量</strong>：追加 48–49：宿屋按队员展示复活、HP/MP 增量和异常解除，并预告住宿后的余额或还差的金币；结算按实际效果显示恢复人数、HP/MP 总量和解除异常人数，不把入住前的预估当作已恢复量。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:53</span><span><strong class="text-white">露营：显示休整后物资余量并在耗尽时提示补货</strong>：追加 50：营地和回复泉在现场提示与手记中保留使用后的物资数量；背包与露营菜单使用帐篷或小屋后也提示剩余数量。该物资用尽而另一种仍有库存时，提示另一种的余量；两种都用尽时提示补充露营用品。没有效果时提示未消耗道具。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:02</span><span><strong class="text-white">休整：逐人预告帐篷、小屋和住宿会解除或保留的状态</strong>：追加 51：营地、回复泉和宿屋的逐人预览按队员列出本次将解除的异常和仍会保留的异常，名称沿用战斗中的显示名称；某一类超过四种时只显示前三种并注明总数。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:12</span><span><strong class="text-white">背包与露营：悬停预览帐篷和小屋对每位队员的效果</strong>：追加 52：背包和露营菜单选中帐篷或小屋后，悬停可逐人查看 HP、MP 使用前后的数值、复苏以及将解除和保留的异常，并提示确认后消耗 1 件或当前无效果、不消耗道具；此处不能露营时提示无法在此使用。预览不会改变选人、队伍或库存。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:22</span><span><strong class="text-white">背包：全队道具逐人预览并反馈实际受益人数和余量</strong>：追加 53–54：背包选中普通全队道具后，悬停逐人显示使用效果，并提示预计对几人生效、共消耗 1 件，或当前无效果、不消耗道具；使用后提示实际对几人生效和剩余件数，全队都没有效果时提示未消耗道具。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:33</span><span><strong class="text-white">统一单体用药预览与倒地规则，显示实际恢复量和库存</strong>：追加 55–56：单体用药预览与全队道具一样按装备结算后的上限计算；倒地队员只有在不带复苏的回血药下才提示需先复苏，净化和回魔仍可生效，预览中标注「倒地中」；F5 推荐优先选择能立即行动的同伴，复苏药仍只推荐倒地者；单体用药后提示目标队员、实际 HP/MP 增量和净化结果以及剩余件数，没有效果时提示未消耗道具。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:36</span><span><strong class="text-white">计划：一代桌面两批 140 项追加清单</strong>：docs/PROJECT_SCHEDULE.md 记录，12:36 用户要求把前述 50 + 90 项全部加入，逐项核对现有能力并补齐，17:35 停止开发后，无论进度均提交并推送本次一代全部成果到 Codeup，未完留待后续；排除二代、移动端及重复开发。新增的 docs/CODEX_140.md 把两次提案拆分为 140 项实施候选（前 50 项、后 90 项分别编号），目前 140 项均标记为「待核」，尚无对应的新提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:39</span><span><strong class="text-white">140 项清单 001–006 完成</strong>：交接记录写明 12:39 新清单 001–006（施放后剩余MP、可支付次数、实际治疗合计、实际净化人数、复苏对象预览、净化对象预览）完成，进度 6/140，docs/CODEX_140.md 中这 6 项标记为「新增且有验证」，其余仍为「待核」。修改 gdscripts/autoload/game_state_inventory.gd、character_pick.gd、magic_page.gd；隔离模拟测试 SPELL_140_PASS，无脚本错误，退出时有 ObjectDB 与 2 个资源占用提示，未做窗口或自然流程验收。按计划此前不提交，本地最新提交仍为 12:33 的 64fec79e9。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:43</span><span><strong class="text-white">140 项清单累计完成 10 项、部分 1 项</strong>：交接记录写明 014–016、018（换装净收益、属性损失提示、换装失去免疫、整队缺装定位）完成；017 套装拆散提醒为部分完成，本人已保存搭配已支持，战斗套装共鸣编号待核（2154 赛用铠甲不能直接视为偷盗套装）。本轮修改 equipment_comparison.gd 与 equipment_page.gd。隔离测试 EQUIP140_PASS：模拟穿卸 2154，真实页面悬停提示失去混乱免疫、脱离保存搭配及物防 -45、魔防 -24，键盘聚焦反向为 +45/+24，空槽列出塞拉与格雷夫，预览不改队伍和背包；无脚本错误，未验窗口。007–013 已见 battle_scene_ui_sync.gd 中的动态弱点、蓄力及吸收结算，需再查战前选敌及战斗实际显示后才记分。未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:54</span><span><strong class="text-white">140 项清单累计完成 16 项、部分 1 项</strong>：交接记录写明 007、009–013（已知弱点提示、敌方蓄力警告、濒死提示、属性吸收提示、反击风险、护盾剩余量）完成，归属 gdscripts/scene/battle/ui/battleCommand/battle_command_actions.gd，新增单体选敌提示：选中单个敌人时，在「选择敌人」提示后追加蓄力中、濒死、物理反伤或近战反咬、物盾与魔盾剩余次数、吸收属性和弱点等情报；多项并存时按宽度分两行显示，群体、随机目标与确认阶段不借用某名敌人的情报，取消或切换目标时收起本人的提示。已有部分敌人名牌蓄力、轮转弱点和结果吸收提示，本次仅计出手前选敌功能。隔离测试 tactics140b.log 实际从世界进入混沌言昭战，模拟目标条件，验证普攻提示蓄力、濒死、反伤20%、物盾2魔盾1、轮转弱冰；水魔法预警吸收，分析后显示多弱点与反咬，隐藏血条不泄露濒死，取消收起且未消耗盾。TACTICS_PASS，无脚本错误，未做窗口及全怪自然验收。008 伤害区间仍待核，不以面板攻击冒充结算。下一轮可查 019 起探索。未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:04</span><span><strong class="text-white">140 项清单累计完成 24 项、部分 1 项</strong>：交接记录写明 019–021、024–028（未探区域、遗漏宝箱、最近出口、已探索楼层索引、休息物资不足提醒、Boss前整备检查、最近休息点、补给可支撑次数）完成，归属 gdscripts/scene/world/expedition_progress.gd、exploration_minimap.gd 和 gdscripts/scene/ui/partyMenu/travel_journal.gd。手记列出已探楼层及遗漏宝箱，未到访区域只统计数量；休整页新增当前分队的战前检查，以及物资为零份、仅剩最后一份的预警和可休整总次数；旧小地图已有的零份提示不另计。放大小地图悬停时按直线距离找公开出口及休息点，不承诺实际通行。隔离测试 guide140c.log EXPLORE_PASS，无脚本错误：皇家藏室实景中原返回门标题隐藏，确认不泄露；模拟公开标题和回复泉验证南 441、北 92，雾、登船及剧情触发区被过滤；实开手记核对 1/3 已探、漏箱 1、0/1/4 份物资，预览不改变队伍。022–023 返回路线与单向通道提醒仍待核，008 伤害区间仍待核，017 仍为部分完成。未做窗口与全图验收，未提交、未推送。下一轮查 022–023 返程与单向通道的权威资料，以及 029 起的队伍项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:14</span><span><strong class="text-white">140 项清单累计完成 30 项、部分 1 项</strong>：交接记录写明 022–023、029、031–033（返回路线、单向通道提醒、阵容短板、职业搭配、解异常手段、队伍抗性缺口）完成，归属 gdscripts/scene/world/expedition_progress.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd 和新增的 json/maps/expedition_one_way.json。手记探索页按登记的返回门列出返回大陆的参考路线，并以现场开放情况为准；新增数据登记了四张地图共五条确认的单向通道，当前地图遇到时提示无法原路折返，未遍历特殊传送。首领战前整备补充存活前排与后排名单，前排无人存活时建议先复苏或调整站位，仅一人在前排存活时提示注意保护；列出各队员职业及分工；对有异常的队员按背包中场外可用药品逐件试算可解除的异常，没有适用药品时显示「暂无适用药品」；并按当前装备列出元素承伤倍率高于 1 的队员，临时战斗护盾不计入。隔离测试 party140c.log EXPLORE_PASS，无脚本错误：核对皇家藏室两级返程、泵房等四图单向提醒和大陆空结果；模拟烈火盾的冰弱点、仅星野在前排、解毒药 3→0、净化后保留黑暗，查看不改变队伍。030 异常来源未计，旧存档只保留状态。008 伤害区间仍待核，017 仍为部分完成。未做窗口或全程实走，未提交、未推送。下一轮可从 battle_scene_ui_sync.gd 的 status_added 实际命中记录异常来源，或先做 034 商店。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:20</span><span><strong class="text-white">140 项清单累计完成 31 项、部分 1 项</strong>：交接记录写明 030 异常来源完成。gdscripts/scene/battle/battleScene/party_report.gd 在按 L 打开的战斗记录中新增「异常来源 · 最近命中（含已解除）」，列出敌方主动行动最近六次造成的异常命中，格式为来源敌人与招式指向队员和异常名，连战保留跨波历史；只记录实际命中结果，不推断旧存档或没有记录的来源，也不表示异常当前仍在生效。隔离测试 source140a.log 从槽 30 走入终战，模拟单体、群体、未命中、重复和越界情况并打开记录核对，SOURCES_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。未做窗口或自然触发验收，未提交、未推送。下一轮查 034–037 商店需求。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:24</span><span><strong class="text-white">140 项清单累计完成 35 项、部分 1 项</strong>：交接记录写明 034–037（缺货提醒、按队伍需求筛选、复苏品预算、当前异常对应商品）完成，归属 gdscripts/scene/ui/shop/shop_page.gd、同目录新增的 shop_party_needs.gd 和 gdscripts/scene/ui/partyMenu/item_target_advice.gd。道具店买入页按 F5 打开「队伍需求」窗口，按当前分队的即时药效筛选并定位商品，展示适用目标、净化与残余异常、缺货情况及复苏品预算，选择后只定位货架、不改订单；这与旧的 F7 按存档目标补货不同。隔离测试 needs140b.log 从槽 30 步行进入宁静村道具店，核对 F5 与定位、缺少沉默药、全员健康时的空态，以及 F7 预算与缺口回归，草稿与金币等不变；模拟追加复苏商品，三人倒地、库存一件时，需补 2 件共 200 G，还差 80 G。NEEDS_PASS 和 GAPS_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。未验窗口与全商店，未提交、未推送。下一轮查 038–042 剧情，注意避免把暂时锁定误判为永久错过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:34</span><span><strong class="text-white">140 项清单累计完成 39 项、部分 1 项</strong>：交接记录写明 038–041（隐藏事件线索、离章遗漏提醒、章节可选事件进度、支线前置提示）完成。gdscripts/scene/ui/partyMenu/travel_journal.gd 新增「章节线索」页，gdscripts/scene/world/optional_event_notes.gd 按已完成的前置剧情列出 17 条有章节归属的可选事件，离章提醒为手记内本章待核数；新增的 json/story/optional_event_requirements.json 补充 4 个门槛。槽 30 隔离模拟幼龙救治、草药接取和交付，事件进度 0/2→1/2→2/2，未解锁的笛音保持隐藏，旗标只读。首次排序方法错误已纠正，events140b.log EVENTS_PASS，无脚本错误。当时交接记录写明 042 未找到永久错过依据，不要根据跨章推断。008 伤害区间仍待核，017 仍为部分完成。未做窗口、全章节自然路线验收，未提交、未推送。下一轮可查 043–046 通关回顾。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:35</span><span><strong class="text-white">140 项清单累计完成 40 项、部分 1 项</strong>：交接记录写明 042 已错过事件标注完成，范围限于有进度记录且已离章的营地夜话。归属 gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 chapter_event_notes.gd，以及新增的 json/story/chapter_event_notes.json。剧情回忆增加营地夜话进度及两条隐藏物品线索。record_rest 仅按当前章循环，13 个章节各 4 段；只对已完成且离开的章节中有记录的未听部分标注本周目错过，缺少计数的旧存档显示无记录，不推断普通支线永久过期。终战会触发连续结算，因此提前在混沌言昭战前提醒。已去除并行新增的章节线索页中重复的支线逻辑。隔离测试 notes140c.log 模拟缺少记录、1/4、7 次封顶、终战前 2→4 段、泉水不增加、领取后线索消失，并打开剧情回忆及章节线索页，NOTES_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。未验全程或窗口，未提交、未推送。下一轮先核实 043 起是否有并行工作。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:42</span><span><strong class="text-white">认领 140 项清单 047–050 背包与快捷键</strong>：交接记录写明本轮认领 047–050（背包键盘轮选、批量清理预览、末件复苏药防误弃、快捷键冲突提示），范围为 item_page.gd 和独立预览脚本。043–046 通关回顾留给并行接续，避免同时改结局文件。此时清单仍为累计完成 40 项、部分 1 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:43</span><span><strong class="text-white">140 项清单累计完成 44 项、部分 1 项</strong>：交接记录写明 047–050（背包键盘轮选、批量清理预览、末件复苏药防误弃、快捷键冲突提示）完成，归属 gdscripts/scene/ui/partyMenu/item_page.gd、新增的 item_cleanup_preview.gd 和 travel_journal.gd。背包按 Q / E 沿当前筛选后的顺序首尾循环轮选，只移交焦点、不触发确认；按 F6 打开只读的「批量清理预览」，限定当前分类和搜索结果，每种至少保留一件，并遵循锁定、快捷栏、保留量和补货目标，跳过重要物品、非消耗品、已锁定、快捷栏与单体复苏药，不提供扣除物品的入口。丢弃时若所选是末件单体复苏药，会提示已保留最后一件，仍可正常使用。手记随身设置提示重复的道具键（并注明共用同一份库存），以及同一角色的重复魔法键，不自动改绑。隔离测试 cleanup140a.log 实际按 Q/E/F6，核对保留 2、多余 3 且库存未变，两种复苏药从 2 件减到 1 件后拦截丢弃，道具 5/6 与魔法 1/3 的重复提示，以及恢复默认后提示消失，CLEANUP_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。043–046 尚待核实并行进度，无人在做时接续。未做窗口验收，未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:52</span><span><strong class="text-white">接续 140 项清单 043–046 通关回顾</strong>：交接记录写明正在接续 043–046（个人战绩、冒险纪念、旅程统计、最险胜利回忆），范围为 story_roll.gd、party_report.gd、game_state_save.gd 及通关回顾辅助脚本。此时清单仍为累计完成 44 项、部分 1 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:54</span><span><strong class="text-white">140 项清单累计完成 48 项、部分 1 项</strong>：交接记录写明 043–046（个人战绩、冒险纪念、旅程统计、最险胜利回忆）新增验证，归属 gdscripts/scene/battle/battleScene/party_report.gd、新增的 victory_memories.gd、gdscripts/autoload/game_state_save.gd 和 gdscripts/scene/ui/textScroll/story_roll.gd。片尾列出五人胜场累计的输出、治疗、承伤，以及自记录开始的首次战胜首领、胜利场数、首领战胜利场数和胜场总回合；最险胜利按战后补血前的全队剩余 HP 比例保留，不追补旧档。隔离测试 victory140b.log 步行进入最终战后，模拟三胜一败与重复结算，得到胜场 3、回合 12、最险 2/6351 HP，并核对读档清洗、无战绩档、改名转义与真实片尾控件，VICTORY140_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。未做冷启动存档、窗口或自然全程验收，未提交、未推送。下一轮先看 051 起的羁绊归属，注意同一战斗多波只结算一次。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:02</span><span><strong class="text-white">接续 140 项清单 051–058 同伴羁绊</strong>：交接记录写明本轮接续 051–058 同伴羁绊（共同参战、互救记录、搭档里程碑、首次互救对话、共同击败首领、伙伴称号、羁绊查看、羁绊回忆），负责 party_report、战斗确认、存档与手记页。docs/CODEX_140.md 中这 8 项仍标记为待核。此时清单仍为累计完成 48 项、部分 1 项，008 伤害区间仍待核，017 仍为部分完成。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:04</span><span><strong class="text-white">140 项清单累计完成 56 项、部分 1 项</strong>：交接记录写明 051–058（共同参战、互救记录、搭档里程碑、首次互救对话、共同击败首领、伙伴称号、羁绊查看、羁绊回忆）新增验证，归属 gdscripts/scene/battle/battleScene/party_report.gd、battle_scene_ui_sync.gd 和新增的 party_bonds.gd，gdscripts/autoload/game_state_save.gd，gdscripts/scene/ui/partyMenu/travel_journal.gd，以及新增的 json/story/party_bonds.json。羁绊按胜场且同波曾站立的队员配对，整场去重；实际 HP 由零转正时，按本波行动队员归属互救，波间整备只更新基线。首领、双向次数、首救和回救对白、1/5/15/30 场称号及回忆可在手记羁绊页查看，不影响公会系统。隔离测试 bonds140b.log 在终战场景模拟五胜一败、重复提交、重复通知、互救 5/1、跨波分队和整备排除、坏档与改名回看，BONDS_PASS，无脚本错误。008 伤害区间仍待核，017 仍为部分完成。未验窗口、自然全程、冷启动或各复活技的具体行动来源，未提交、未推送。下一轮核实 059–064 夜谈，交接记录注明 063 已具备基础章节轮换。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:12</span><span><strong class="text-white">认领 140 项清单 059–064 营地夜谈</strong>：交接记录写明本轮认领 059–064 营地夜谈（首宿夜谈、山洞夜谈、败后鼓励、首领前夜谈、章节夜谈、营地特殊事件），处理手记、休息交互与战败提示。此时 docs/CODEX_140.md 中 059–064 仍标记为待核，清单仍为累计完成 56 项、部分 1 项，008 伤害区间仍待核，017 仍为部分完成。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:14</span><span><strong class="text-white">140 项清单累计完成 62 项、部分 1 项</strong>：交接记录写明 059–064（首宿夜谈、山洞夜谈、败后鼓励、首领前夜谈、章节夜谈、营地特殊事件）新增验证，归属 gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 camp_nights.gd、gdscripts/scene/world/rest_point_choice.gd、gdscripts/scene/battle/battleScene/party_report.gd、gdscripts/autoload/game_state_save.gd，以及新增的 json/story/camp_nights.json。063 在原有章节轮换之外新增已听篇目回看，原轮换不计入新增；首宿、洞穴、首领前、复苏添碗与败后再胜的夜话写入休整手记，战败回顾附上鼓励，是否再战沿同一进程的挑战对照判断。隔离测试 nights140b.log 在深层晶石洞穴实际使用帐篷，随后模拟泉水、首领战前、回看和标记清洗，NIGHT_PASS；期间修正字符串键，避免洞穴标记在读档时丢失，退出时有 ObjectDB 警告。retry140b.log 在终战场景模拟败后再战并复测片尾，RETRY_NIGHT_PASS、VICTORY140_PASS。均无脚本报错。008 伤害区间仍待核，017 仍为部分完成。未验冷启动、窗口和自然全流程，未提交、未推送。下一轮查 065–072 生态的现有覆盖。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:23</span><span><strong class="text-white">认领 140 项清单 065–072 生态</strong>：交接记录写明本轮认领 065–072 生态（栖息地索引、出没条件、天敌关系、稀有踪迹、群落遭遇、伏击征兆、季候变体、精英护卫），先查栖息地目录、图鉴与手记。此时清单仍为累计完成 62 项、部分 1 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:27</span><span><strong class="text-white">140 项清单累计完成 68 项、部分 1 项</strong>：交接记录写明 065、066、068–070、072（栖息地索引、出没条件、稀有踪迹、群落遭遇、伏击征兆、精英护卫）新增，归属 gdscripts/scene/world/habitat_ecology.gd、gdscripts/scene/ui/habitat_panel.gd、gdscripts/scene/map/habitat_environment.gd 与 gdscripts/scene/ui/partyMenu/travel_journal.gd。手记生态页列出入口与等级，向导按搜索定位特殊生物出现的驻点，双蝠与呼群有预警，普通驻点可选同页高阶护卫进行双敌战。静态检查 1984 个驻点均有不同编号的候选。隔离测试 habitat140a.log 首测加载未完成，延长等待后 habitat140b.log 核对索引 28 区、螺梦祭司第 2 处预览未移动、双蝠预警，以及水晶谷群落实际入战 enemies=2，无错误警告。067 天敌关系、071 季候变体未做，docs/CODEX_140.md 中仍标记为待核；008 伤害区间仍待核，017 仍为部分完成。未验窗口、全驻点战斗和结算，未提交、未推送。下一轮连同 073–078 查昼夜天气。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:37</span><span><strong class="text-white">认领 140 项清单 067、071、073–078</strong>：交接记录写明本轮认领 067 天敌关系、071 季候变体，以及 073–078 天气相关项（昼夜切换、天气变化、昼夜遭遇、雨天影响、夜间视野、天气预报），查既有探索气候并补驻点变体。此时清单仍为累计完成 68 项、部分 1 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:39</span><span><strong class="text-white">140 项清单累计新增验证 73 项、已有 3 项、部分 1 项</strong>：交接记录写明 067、071、075、076、078（天敌关系、季候变体、昼夜遭遇、雨天影响、天气预报）新增；073 昼夜切换、074 天气变化、077 夜间视野记为已有，沿用 exploration_climate.gd 的昼夜、天气、夜间变暗与灯光，未新增视距限制。归属 gdscripts/scene/world/habitat_ecology.gd、gdscripts/scene/ui/habitat_panel.gd、gdscripts/scene/map/habitat_environment.gd，以及新增的 json/maps/habitats/ecology.json。室外预报显示两段，季候按每轮昼夜轮换；护卫的昼夜与雨天速度变化、天敌减防只影响可选群落。隔离测试 climate140b.log 测四季、299.5 秒预报、日夜灯光、雨天速度 -1、夜间速度 +2，以及水晶谷无天气时实际入战；predator140a.log 在春湖第 62 处验证薮猫使青蛙防御 -2，雨天预览后时钟跳到夜间仍以春芽昼行入战。两次均为双敌，无错误警告。017 仍为部分完成。未验窗口与自然长时切换，未提交、未推送。下一轮查 079–083 隐职精通。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:42</span><span><strong class="text-white">认领 140 项清单 079–083 隐职精通</strong>：交接记录写明本轮认领 079–083（隐职线索、隐职试炼、精通纪念、精通奖励、跨职业传承），先查职业页、职业规则与实际解锁路径。此时 docs/CODEX_140.md 中 079–083 仍标记为待核，清单仍为累计新增验证 73 项、已有 3 项、部分 1 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:44</span><span><strong class="text-white">140 项清单累计新增验证 75 项、已有 6 项、部分 1 项、待核 58 项</strong>：交接记录写明 079、081（隐职线索、精通纪念）新增；080 记为已有，沿用沉塔礁试炼；082、083 记为已有，沿用本人精通属性奖励，以及自由人、模仿师传承（job_mastery_rules、database_manager_growth），不另发重复奖励。归属 gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 mastery_memorial.gd，以及新增的 json/job/mastery_memorial.json。个人荣誉增加隐职分段线索、本人精通印记与当前加成。隔离测试 master140a.log 读取手记中的五人，模拟白魔 19/20 无章、20/20 留印，自由人及模仿师 HP+337、MP+232，骑士无传承；终章档设置船模式及位置后实际进入沉塔内廊，定位晶石后静默三轮，已解锁模仿师并刷新线索，无错误警告。交接记录注明仅在之后改了岸边的重复标题，并静态核对文案。017 仍为部分完成。未验自然航行、练级与窗口，未提交、未推送。下一轮查 084–089 及 017，区分源氏偷盗与赛用同名装备。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:52</span><span><strong class="text-white">认领 140 项清单 017、084–089 套装</strong>：交接记录写明本轮认领 017 套装拆散提醒，以及 084–089（套装识别、两件效果、完整套装效果、组合特性、套装收藏、缺件来源），核实套装数据与当前装备计算。此时 docs/CODEX_140.md 中 017 仍为部分完成，084–089 仍为待核，清单仍为累计新增验证 75 项、已有 6 项、部分 1 项、待核 58 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:54</span><span><strong class="text-white">140 项清单累计新增验证 82 项、已有 6 项、待核 52 项</strong>：交接记录写明 084–089（套装识别、两件效果、完整套装效果、组合特性、套装收藏、缺件来源）新增，并补齐 017 套装拆散提醒；此前的部分完成项已补齐，清单不再单列部分完成。归属 gdscripts/systems/equipment_stats_resolver.gd、新增的 gdscripts/systems/gear_sets.gd、gdscripts/scene/ui/partyMenu/equipment_comparison.gd、equipment_page.gd、travel_journal.gd，以及新增的 json/equipment/gear_sets.json。宁静村皮具及赛场重装按本人槽位识别，2 件、盾甲组合、3 件分别平加；个人荣誉列出全队现持收藏与缺件来源，赛甲不当作偷盗收集。交接记录注明首轮脚本预载 GameState 过早，已改为传入。隔离测试 sets140b.log 输出 EQUIP140_PASS，无错误警告：皮具三件、两件、单件时速度、物防、精神分别为 11/20/12、11/18/10、10/13/10；模拟赛场三件后，在真实装备页做卸铠预览，保留坚阵，失去守势和凯旋，攻击 -5、物防 -45、魔防 -27，逆向一致，未改队伍和背包。未验自然获取、窗口与实战平衡，未提交、未推送。下一轮 090–097 居民。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:14</span><span><strong class="text-white">认领 140 项清单 090–097 居民</strong>：交接记录写明本轮认领 090–097（好感变化、回访事件、居民委托、交付核对、委托奖励、居民近况、特殊谢礼、委托回顾），复用居民任务的正式来源和发奖门禁。此时 docs/CODEX_140.md 中 090–097 仍标记为待核，清单仍为累计新增验证 82 项、已有 6 项、待核 52 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:16</span><span><strong class="text-white">140 项清单累计新增验证 87 项、已有 9 项、待核 44 项</strong>：交接记录写明 090、091、095–097（好感变化、回访事件、居民近况、特殊谢礼、委托回顾）新增；092–094（居民委托、交付核对、委托奖励）记为已有，沿用 SQ03/04/06/09 的居民委托、交付核对及报酬。归属 gdscripts/scene/world/resident_letters.gd、exploration_residents.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd，以及 json/story/resident_letters.json。按接取、完成、首次回访派生三档好感，剧情回忆附上近况、交付提示与回信。隔离测试 letters140a.log 模拟已救幼龙后走原接取、缺草拒绝、采草、满仓保留、交付领靴，并在飞龙巢进行实际居民交谈，帐篷满仓可重试，2→3 且不可重复；return140a.log 模拟其余三线结案后在各地图近身调用回访，阿肯以太 +2、老斥候不死鸟之尾 +2、守墓人特级以太 +1，重复均不发放，手记记录三条知己。两次均无错误警告。未验自然全支线、窗口、冷启动，未提交、未推送。下一轮查 098–103 藏宝，先核公会大厅和塔记录。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:24</span><span><strong class="text-white">认领 140 项清单 098–103 藏宝</strong>：交接记录写明本轮认领 098–103（残图收集、拼图线索、宝图定位、宝藏挖掘、隐藏宝藏、寻宝手记），查三径寻宝、罗盘后续及挖掘入口。此时 docs/CODEX_140.md 中 098–103 仍标记为待核，清单仍为累计新增验证 87 项、已有 9 项、待核 44 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:26</span><span><strong class="text-white">140 项清单累计新增验证 90 项、已有 12 项、待核 38 项</strong>：交接记录写明 100、102、103（宝图定位、隐藏宝藏、寻宝手记）新增；098、099、101（残图收集、拼图线索、宝藏挖掘）记为已有，沿用三径寻宝的残图、合图与挖掘。归属 gdscripts/scene/ui/three_trails_panel.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 gdscripts/systems/trail_caches.gd，以及新增的 json/maps/trail_caches.json。手记按已开放路线列出世界入口坐标、商路箱方位和逐镇领取记录，领取罗盘后各镇可挖一处暗藏。隔离测试 trails140b.log 用终章档直接进入三镇，定位箱前先走面板：三张残图和合图完成前暗藏保持隐藏，领取罗盘后各题唯一解，满仓时未落旗，再挖和重复领取只分别增加不死鸟之尾 3、特级以太 2、圣灵药 1；测距后三镇原有金星均保留，手记数据正确，无错误警告。未验自然步行、窗口与冷启动，未提交、未推送。下一轮 104–109 机关密室。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:34</span><span><strong class="text-white">认领 140 项清单 104–109 机关</strong>：交接记录写明本轮认领 104–109（压板机关、顺序机关、机关重置、密室线索、密室探索、首开记录），核沙脊压板、顺序机关与秘室记录。上一轮 15:26 记录的清单为累计新增验证 90 项、已有 12 项、待核 38 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:35</span><span><strong class="text-white">140 项清单累计新增验证 94 项、已有 14 项、待核 32 项</strong>：交接记录写明 105、107–109（顺序机关、密室线索、密室探索、首开记录）新增，内容为守水人井印顺序、手记线索、碑内密室三处调查及首开时长；104、106（压板机关、机关重置）记为已有，沿用沙脊压板与复位。归属 gdscripts/scene/ui/sand_plate_panel.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 gdscripts/systems/water_keeper_room.gd，以及新增的 json/maps/water_keeper_room.json。隔离测试 keeper140a.log 直接切楼层定位：三处操作台按提示分别用 6、14、19 步解开，重置后历史均清零，三处压板完成前不出现提示，错序及手动复位后按碑文解开；重复调查仍为 3/3，快进 120 秒重进墓室后首开时间仍为 4:27:52，无错误警告。交接记录注明密室为碑内交互探索，未验窗口、冷启动或连续走图，未提交、未推送。下一轮查 110–115 战斗挑战记录。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:44</span><span><strong class="text-white">认领 140 项清单 110–115 挑战</strong>：交接记录写明本轮认领 110–115（限回合、不用药、零倒地、不使用魔法、低等级挑战、挑战记录），核对战斗事件与战报持久化。此时 docs/CODEX_140.md 中 110–115 仍标记为待核，清单仍为累计新增验证 94 项、已有 14 项、待核 32 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:46</span><span><strong class="text-white">140 项清单累计新增验证 100 项、已有 14 项、待核 26 项</strong>：交接记录写明 110–115（限回合、不用药、零倒地、不使用魔法、低等级挑战、挑战记录）新增。归属 gdscripts/scene/battle/battleScene/party_report.gd、gdscripts/scene/battle/battleScene/battle_scene.gd、新增的 gdscripts/scene/battle/battleScene/boss_trials.gd、gdscripts/systems/battle_combat_system.gd、gdscripts/autoload/game_state_save.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd，以及新增的 json/battle/boss_trials.json。首领可选战绩分项累计，原硬限时不变。默认 ≤5 回合、全波最高 ≤20 级、不用背包道具（含整备）、零倒地（含入场）、不施法，恢复中的战斗不授予。隔离测试 trials140a.log 实入混沌言昭：无效目标未计，雷电和恢复药实用均计，模拟胜利 0/5 及 5/5，战报和读档清洗正常。trials_wave140a.log 模拟跨波带入记录、等级 17→23、倒地复活只得速胜，恢复战不发，坏型过滤，无错误警告。交接记录注明未验自然击杀、实际波间换人、冷启动与窗口，未提交、未推送。下一轮 116–120 查合成，先核柜台和配方来源。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:55</span><span><strong class="text-white">认领 140 项清单 116–120 合成</strong>：交接记录写明本轮认领 116–120（稀有材料、配方发现、材料缺口、物品合成、批量制作），审计已有锻造和消耗品合成。此时 docs/CODEX_140.md 中 116–120 仍标记为待核，清单仍为累计新增验证 100 项、已有 14 项、待核 26 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:57</span><span><strong class="text-white">140 项清单累计新增验证 104 项、已有 15 项、待核 21 项</strong>：交接记录写明 116（稀有材料）记为已有，沿用远古晶石等稀有掉落；117–120（配方发现、材料缺口、物品合成、批量制作）新增。归属 gdscripts/scene/ui/partyMenu/travel_journal.gd、新增的 gdscripts/scene/ui/partyMenu/field_workbench.gd、gdscripts/autoload/game_state_save.gd，以及新增的 json/item/field_recipes.json。手记合成页列出 7 张消耗品配方，持有首项材料进入后发现，按掉落表标注来源，扣除保留库存后计算缺口，可选 1、5、10 份；并修正首次页签未显示即读取的问题及滚动区域最小尺寸。交接记录称 7 张配方的材料均已核对正常怪物目录。隔离测试 craft140c.log 实际打开手记并模拟库存：万灵药由锁定变为发现，保留 1 件时缺口为 1 且禁止制作，成品满仓时禁止制作，库存变化时阻断，重新核对后 5 份一次交付，余远古晶石 1 件，配方读档清洗正常，无错误警告。交接记录注明仅验证无窗口布局，未验自然掉落和冷启动，未提交、未推送。下一轮 121–125 查钓点烹饪，避开 Antigravity 大厅小游戏。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:04</span><span><strong class="text-white">认领 140 项清单 121–125 生活</strong>：交接记录写明本轮认领 121–125，查光点来源、鱼获和料理增益接入。此时 docs/CODEX_140.md 中 121–125（钓点发现、鱼获记录、营地烹饪、食谱解锁、料理增益）仍标记为待核，清单仍为累计新增验证 104 项、已有 15 项、待核 21 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:16</span><span><strong class="text-white">140 项清单累计新增验证 109 项、已有 15 项、待核 16 项</strong>：交接记录写明 121–125（钓点发现、鱼获记录、营地烹饪、食谱解锁、料理增益）新增。归属 gdscripts/scene/world/rest_point_choice.gd、新增的 gdscripts/scene/world/spring_kitchen.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd、gdscripts/autoload/game_state_save.gd、gdscripts/scene/battle/battleScene/battle_scene.gd，以及新增的 json/story/spring_kitchen.json。晶石洞穴、海角镇、世界树泉边可定时收竿，手记载录累计鱼获及余量，首次钓获解锁营地食谱；烹饪消耗一条鱼，仅强化下场战斗的首波，恢复、解谜及训练对决不计入。首测发现的类型错误和营地未挂到场景树导致的钓竿泄漏已修复。隔离测试 kitchen140c.log 直接定位三处光点：提前收竿落空，三种鱼解锁食谱，在世界树营地烤鱼并阻止二次烹饪，读档清洗正常；实际水晶谷战斗中首位队员物防由 330 变为 335，再次调整仍为 335，队伍基础值为 330，无错误警告。交接记录注明未验另外两道菜的实战、冷启动与窗口，未提交、未推送。下一轮 126–130 城镇复兴。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:24</span><span><strong class="text-white">认领 140 项清单 126–130 烬堡复兴</strong>：交接记录写明本轮认领 126–130 烬堡复兴，避开白花、烽火和原有居民服务。此时 docs/CODEX_140.md 中 126–130（城镇修复、商店恢复、居民返乡、复兴委托、世界变化回顾）仍标记为待核，清单仍为累计新增验证 109 项、已有 15 项、待核 16 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:27</span><span><strong class="text-white">140 项清单累计新增验证 114 项、已有 15 项、待核 11 项</strong>：交接记录写明 126–130（城镇修复、商店恢复、居民返乡、复兴委托、世界变化回顾）新增。归属新增的 gdscripts/scene/world/ash_rebuilding.gd、gdscripts/scene/world/exploration_residents.gd、新增的 gdscripts/scene/ui/ash_rebuilding_panel.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd，以及新增的 json/maps/ash_rebuilding.json。烬堡东市在火将战后，可交付 2 顶帐篷搭棚，再交付 1 间小屋迎回药商青禾，复用现有物资箱、棚屋、商贩图和交易页；迷宫探索页追加按阶段回顾。隔离测试 market140a.log 模拟库存并定位现场：两个阶段在留量不足时拦截，双击只扣除一次，重进地图后显示居民返乡和开店。marketwalk140b.log 在模拟已复兴的状态下，从 (960, 796) 点击寻路实际进入药铺，货架有 8 件货，按指定数量 1 购买后帐篷 +1、金币 -300，无错误警告。交接记录注明未验窗口、冷启动和自然全剧情，未提交、未推送。下一轮 131–135 五人个人事件。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:34</span><span><strong class="text-white">认领 140 项清单 131–135 五人个人事件</strong>：交接记录写明本轮认领 131–135，做营地可选个人事件，并与自动夜话区分。此时 docs/CODEX_140.md 中 131–135（星野个人事件、塞拉个人事件、艾吉斯个人事件、索尔个人事件、格雷夫个人事件）仍标记为待核，清单仍为累计新增验证 114 项、已有 15 项、待核 11 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:35</span><span><strong class="text-white">140 项清单累计新增验证 119 项、已有 15 项、待核 6 项</strong>：交接记录写明 131–135（星野个人事件、塞拉个人事件、艾吉斯个人事件、索尔个人事件、格雷夫个人事件）新增，待核的 6 项为 008 及 136–140。归属 gdscripts/scene/world/rest_point_choice.gd、新增的 gdscripts/scene/world/camp_confidences.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd、gdscripts/autoload/game_state_save.gd，以及新增的 json/story/camp_confidences.json。「围炉谈心」独立于原有夜话与物资，当前分队中存活的成员可选个人事件，首次选择落档后，可从营地或手记回看。隔离测试 conf140a.log 在晶石洞穴营地逐个操作五人两支、共十条：原立绘加载正常，改名星野及晴川后显示正常，自选后不会被第二次改写，读档清洗后各保留 5 条；模拟暗队时只显示晴川和格雷夫，退回原营地后库存不变，无错误警告。交接记录注明未验冷启动与窗口，未提交、未推送。下一轮 136–140 纪念，随后回查 008。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:40</span><span><strong class="text-white">认领 140 项清单 136–140 纪念</strong>：交接记录写明本轮认领 136–140，衔接通关手记和旧档。此时 docs/CODEX_140.md 中 136–140（首通纪念、五人合影、隐藏致谢、彩蛋线索、通关纪念册）仍标记为待核，清单仍为累计新增验证 119 项、已有 15 项、待核 6 项（008 及 136–140）。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:43</span><span><strong class="text-white">140 项清单累计新增验证 124 项、已有 15 项、待核 1 项</strong>：交接记录写明 136–140（首通纪念、五人合影、隐藏致谢、彩蛋线索、通关纪念册）新增，待核的 1 项为 008。归属 gdscripts/scene/ui/textScroll/story_roll.gd、新增的 gdscripts/scene/ui/textScroll/clear_album.gd、gdscripts/scene/ui/partyMenu/travel_journal.gd、gdscripts/scene/ui/partyMenu/field_workbench.gd、gdscripts/autoload/game_state_save.gd，以及新增的 json/story/clear_album.json。隔离测试 album140b.log 模拟终章通关：首次记录 4:27:43，重复标记不覆盖；在 END 打开五张人物图逐一留言、查看隐藏致谢、返回 END 和手记入口均通过。另修复未访问工坊时的孤立控件，craft140d.log 复测制作万灵药 ×5 及存档，两次退出无报错或泄漏提示。交接记录注明未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:43</span><span><strong class="text-white">续核 140 项清单 008 伤害区间</strong>：交接记录写明继续核对 008，按现有战斗公式显示基础参考，不调用扣费或随机结算。此时 docs/CODEX_140.md 中 008 伤害区间仍标记为待核。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:45</span><span><strong class="text-white">008 伤害区间完成，140 项清单 125 项新增验证、15 项已有、0 项待核</strong>：交接记录写明 008 完成，追加清单累计 125 项新增且有针对性验证、15 项已有、0 项待核，不重复计入此前 76 项；docs/CODEX_140.md 中 008 伤害区间已标记为完成。归属 gdscripts/scene/battle/ui/battleCommand/battle_command_actions.gd。隔离测试 range140a.log 进入混沌言昭战，模拟物盾、反伤、分析与暴击率：有物盾时提示被挡，撤盾后基础约 243～486；重复十次悬停未改变 MP，切换魔法、取消及护盾层数检查输出 TACTICS_PASS。该数值仅为单体普攻面板参考，不含排位、元素和特殊武器等最终修正。另将 62 个变动运行文件与隔离副本对照，仅岸边旧文案有差异，已同步，master140b.log 沉塔解锁通过。交接记录注明未做全流程桌面验收，17:30 前优先查首通旧档、跨存档与结局联动，不再扩清单，未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:46</span><span><strong class="text-white">136 首通纪念跨周目补验</strong>：交接记录写明对 136 做跨周目补验，归属 gdscripts/systems/new_game_plus.gd。发现 NG+ 重置整本手记后会丢失首通时长，已改为从所选星标档仅继承这一字段。隔离测试 plus140a.log 在标题页构造有首通记录和无记录两份输入，调用真实 begin 后均进入周目 2；模拟再通关后分别保留 4:27:43 与空记录，未携带制作记录，也未串入其他档，无报错。交接记录注明未提交、未推送，后续优先验证真实最终战 → END → 星标落盘后的冷读。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:49</span><span><strong class="text-white">136–140 纪念联动复核</strong>：交接记录写明对 136–140 做联动复核，不增加计数。归属 gdscripts/scene/ui/textScroll/story_roll.gd，关闭纪念册后焦点归还原入口。隔离测试中，end140a 为战败流程；end140b 在胜利后测试于 END 透明首帧过早触发按钮，已调整测试等待淡入。end140c.log 使用第 30 槽终战前旧档，实际走图、野战，并用手动指令击败混沌言昭：跳过对话，字幕自然滚动、音乐播放状态、END、五人图及隐藏致谢、返回焦点均正常，满槽时覆盖第 30 槽并保留其他 29 槽，输出 WRITE_PASS。endcold140a.log 在新进程中从标题读回大陆，星标、次数 1、手记首通 4:54:31 一致，输出 COLD_PASS。两次通过的日志无错误警告。交接记录注明未做窗口画面或听感验收，未提交、未推送。下轮可核开局资源与选角后滚动序章联动。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:59</span><span><strong class="text-white">开局联动复验</strong>：交接记录写明进行开局联动复验，仅追加证据，不新增计数。隔离测试 voyagebellnew140a、voyagebellnames140a 从标题选角确认，默认名和自取名（同名、方括号及第五人晴川）均通过序章上滚、暂停继续、自然结束，且只进入一次大陆。开局资源为 1500 金，恢复药、以太、不死鸟之尾、解毒药、眼药各 5，帐篷 3；五人各 5 件装备逐件卸下后重装，四种起始魔法已启用且 MP 足够。扣除 50 金和一瓶药后再存档，进出村庄未重复发放。voyagebellcold140a 误选了第 1 槽旧档（500 金、空包），该隔离脚本已终止；voyagebellcoldnames140a 在新进程中读取实际新增的第 2 槽再进入村庄，姓名、1450 金、剩余 4 瓶药、装备及魔法均正确，输出 COLD_PASS。三次通过的日志无错误警告。交接记录注明未实窗，未提交、未推送。下轮建议检查每章休息点与 Boss 前的补给覆盖。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:07</span><span><strong class="text-white">休息点与 Boss 前补给覆盖检查</strong>：隔离测试 restcheck140a.log 逐一加载 18 张地图，检查实际节点、坐标和小地图提示，统计为 17 处泉、16 处营地，输出 ALL_REST 18 0 PASS，无警告错误。交叉核对 json/story/story.json，序章至 12 章均有覆盖，15 个 encounter_id 节拍所在的同一地图有补给。交接记录注明这不代表已逐场步行验证可达性或支线覆盖，并写明用户本轮先看候选，只提案、不扩开发范围，未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:10</span><span><strong class="text-white">回复泉帐篷与小屋实测</strong>：隔离测试 spring140tent、spring140cottage、spring140cancel 三次从第 30 槽终战前档步行至非之世界南桥回复泉。分别点击帐篷、小屋时，均复苏 3 人、清除 1 项异常，HP +4342、MP +468 至全满，仅扣除对应物资 1 件，金币、另一物资和正式存档不变。按 Esc 取消未改动队员、金钱、背包和手记，并解除对话锁。测试无错误警告。交接记录另写明候选初筛结果：05 战斗反馈调速、28 改键、30 评级已有，06 受击闪烁、10 败因、24 装备预览部分或主要已有，未新增。未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:16</span><span><strong class="text-white">计划更新：后续功能以 275 项封顶，完成后做两轮各 100 次验证</strong>：docs/PROJECT_SCHEDULE.md 在「两批 140 项」同一行续写，后续功能以 275 项封顶；完成后先对近日新增内容做 100 轮完整回归，再从新游戏至结局做 100 次全流程，发现问题修复复验。交接记录写明当前两轮正式计数均为 0/100，此前的分段脚本及单点隔离验证不计入。下一步先处理候选 02 配方追踪，归属 field_workbench.gd、travel_journal.gd、game_state_save.gd，尚未完成。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:18</span><span><strong class="text-white">候选范围确认：上限 275 项，不是已定稿条目数</strong>：交接记录写明，275 项上限含此前提出的 50 项，旧 76 项和 140 项单列，已具备的不重做，没有新增第 51 项以后的条目。50 项候选按原提案顺序保存，未标已有的仍需查重。当天仍按时提交推送，未完成部分等用户下次通知。待全部开发后，第一阶段每轮覆盖近日新增全清单，第二阶段每次新建角色从序章连续玩到混沌言昭、END 及通关读档；不把旧快照、跳章节或零散单项测试折算成整轮。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:19</span><span><strong class="text-white">候选 02 配方追踪完成</strong>：归属 field_workbench.gd、travel_journal.gd、game_state_save.gd。隔离测试 pin275a 首次切页失败，已修复 JSON 份数浮点与运行期整数匹配；pin275b 中未发现配方禁止追踪、保留库存、缺口、齐料、制作、取消、异常记录过滤均通过。pinwrite275 将正式存档写入第 30 槽，pincold275 在新进程中从标题读档，分队页显示万灵药×5 缺远古晶石×1，合成页恢复正确配方和份数。仅为隔离验证，不计入两轮 100 次，未提交、未推送。17:30 起仅收尾，17:35 后按原计划提交推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:20</span><span><strong class="text-white">候选 03 开始核对</strong>：按实际大陆已开放地标与当前难度查询材料线索，归属随行工坊 field_workbench.gd。交接记录目前只写明开工，尚无完成或测试通过的记录。未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">275 候选当天范围小结</strong>：当天实际新增或完善共 9 项（含候选 02，不把此前的 76 项和 140 项重复计入）；01 商店误售找回已在 33f4d63e6 实现，04、05、10、15、26、28、34 等优先复用已有功能；其余等用户下次通知，正式两轮 100 次尚未开始。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 03 材料出没地点完成</strong>：合成页按难度、可见入口和正式物种池，匹配大陆坐标或地图内部并避开安全区；地标只作方向参考，不保证掉落，也没有自动寻路；routes275e 通过，终章档中级、高级覆盖 9 种材料，初级 7 种，未查到的不编造；未逐个实走刷出。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 21 休息提醒</strong>：按进程开启时长，每小时在行走时提醒，可随队员提醒静音，优先显示伤势、敌人和缺药警告；break275a 模拟到期、静音和防重复通过，未实际等待一小时。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 22 敌方异常剩余</strong>：战斗指令中按本人行动、停止机会、咒术睡眠量表分开呈现；测试 b 在终战模拟异常，混乱 2、停 1 次、睡眠 75%、解除后隐藏等检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 25、29 章节完成度与对话搜索</strong>：章节线索显示主线百分比，与已开放支线分列；回忆支持对已解锁文本整段查询；final275search275 覆盖 13 章比例、命中、无匹配和清空恢复，检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 33 魔法收藏</strong>：魔法页可用 F8 将本人当前分类的已学法术收藏置顶；favorite275a 验证顺序、焦点、分人记录、序列化和不耗魔，检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 43 目标距离</strong>：展开小地图并手动追踪标记时，显示方向及直线距离；distance275a 检查通过，未实现自动寻路。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:28</span><span><strong class="text-white">候选 46 换装撤销</strong>：装备页可用 F8 撤销本人上次换装或全卸，保留 Ctrl/⌘+Z 整页还原；undo275a 因数值类型比较差异失败，undo275b 改为逐物品核对数量后通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:29</span><span><strong class="text-white">当天收尾与推送前状态</strong>：最终隔离副本与本轮 64 个运行文件（47 个脚本、17 份 JSON）逐字节一致；开局流程、终战前档实战到 END 与纪念册、新进程读档三段分段验证均通过，无错误警告；这不是完整通关轮次，也未做窗口或听感验收，功能回归和完整通关仍均为 0/100；记录计划 17:35 之后提交并推送，写下时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:37</span><span><strong class="text-white">跨功能冷读补测</strong>：用户将收尾时间由 17:35 改为 17:40；linkedwrite275 在同一存档保存暗道追踪、万灵药×5 配方追踪和塞拉复苏魔法收藏，linkedcold275 新进程读档核对方向距离、材料缺口与出没地点、回忆查询、章节线索和法术置顶均通过；直接退出时的音频等待由测试帧上限参数引起，去除后退出干净，未改动音频或其他生产代码。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40</span><span><strong class="text-white">截止时间再延至 17:50</strong>：用户继续延长当天开发，此前 17:35、17:40 的截止时间均作废，剩余候选仍等用户通知；追加核对候选 50 跨周目名人堂。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40 后</span><span><strong class="text-white">候选 50 跨周目名人堂</strong>：按同一存档传承，仅记录本周目首次通关的难度、时长、讨伐种数、倒地与逃走；hall275a 模拟新旧星档继承及重复通关均通过，旧档不推算缺失历史。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40 后</span><span><strong class="text-white">候选 37 单次战绩榜</strong>：按单目标实际血量变化记录普攻、魔法伤害和治疗，仅胜场更新，允许并列；peak275a、peakcold275a 覆盖野战、终战至 END、纪念册、星档与重启读档，检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40 后</span><span><strong class="text-white">候选 12 怪物掉落收集进度</strong>：只记录正常掉落且实际入包的不同物品，卖掉后仍保留，不从旧档库存推断；drop275a 模拟满包、剧情赠品、重复及售出，real275a 将隔离野战掉落固定为狼皮并正式入包，realcold275a 重启读档后记录仍在。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40 后</span><span><strong class="text-white">候选 49 人物关系图</strong>：羁绊页按角色表顺序显示人物关系图；graph275a 覆盖同波胜场、改名、首次救援及互救对白、单向救援、未相遇隐藏，均通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:40 后</span><span><strong class="text-white">候选 08 背包自定义排序</strong>：普通背包可用 F7/F8 交换相邻显示项，整理时恢复默认，重要物品不手排；order275a 验证边界、往返移动与焦点、库存不变、存档数据回读和恢复默认，均通过；以上均为隔离或模拟验证，写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:49</span><span><strong class="text-white">候选累计 14 项与冷读复核</strong>：275 候选当天累计实际新增或完善 14 项；last275a 终战战败，未进入存档环节，rested275b 改在隔离档终战前回满队伍后，野战固定掉落、终战、END、纪念册与星档写入通过；lastcold275b 新进程核对背包顺序、掉落、人物关系图、单次榜和名人堂均通过，没有调整正式战斗难度；用户将当天截止时间再延至 18:00，届时停止开发并提交推送，写入时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56</span><span><strong class="text-white">截止时间再延至 18:10，候选累计 20 项</strong>：用户将当天统一停止开发和提交推送的时间由 18:00 延至 18:10；275 候选当天累计新增或完善 20 项；候选 18 酒馆情报、30 通关评级、48 增益倒计时已有相应入口，不重复计数。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 19 纪念品收藏</strong>：旅途手记以持有物和交付标记回顾 12 件纪念品，未获得的不揭示名称；souvenir275a 发现 JSON 数值编号与文本编号不一致，修正后 souvenir275b 验证空档、持有、交付、未得隐藏及 5/12 进度，均通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 24 商店试穿</strong>：商店装备预览显示换装后的套装变化；try275a 验证切换五名队员、皮夹克激活护身及整套安心，金币、库存和已穿装备均未改变，检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 42 暗门提示</strong>：队员提示新增暗门线索；door275a 在烬堡及沙月贫民区实际地图中验证，距离远、被遮蔽或未获线索时不提示，走近已解锁的暗门时提示一次，检查通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 35 自动辅助优先级</strong>：默认先救低血队员，开启设置后优先解毒；priority275a 用终战模型与设置开关验证缺药回退、还原优先级与序列化，均通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 16 营地赠礼</strong>：围炉谈心后可自愿手作赠礼，每人按所选选项留下一种纪念；gifts275a 验证五人各两种选项、重复点击保护、分队回看与不扣库存，均通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 前后</span><span><strong class="text-white">候选 31 弱敌退散</strong>：默认关闭，仅对大地图随机战生效，须图鉴已讨伐、队长等级超出地区等级且收益归零才会退散；repel275a 在大地图实测遇敌槽满后清零、未切入战斗、金币不变，首次遭遇、剧情来源和首领战均保留；以上均为开发侧隔离或模拟验证，写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 后</span><span><strong class="text-white">候选 07 大字对白</strong>：探索对白原字号 28，新增大字 34（回顾 32），长句随内容向上扩展；font275a 发现原字号长句高 160，超过可用的 113，修复后 fit275a 验证普通与大字均能容纳，切回普通正常；战斗对白使用独立布局，此时未更改，测试用超长台词在原战斗框为 120/119，未作真机目视验收。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 后</span><span><strong class="text-white">候选 14 职业精通头像框</strong>：按正式职业精通条件给队伍头像加金框和星标；frame275a 因测试变量重名、frame275b 因沿用刷新前的引用未得到有效结果，frame275c 重取记录后验证白魔 19 级无框、20 级金框、自由职业恢复原框，星标在头像框内且不截获鼠标。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 后</span><span><strong class="text-white">候选 11 稀有悬赏</strong>：每个地区每周目可领取一次 100 G 稀有悬赏；contract275a 在水晶谷第 8 驻点实战双蝠，实收 280 G（含悬赏 100 G），并验证重复提交不加奖、钱包已满时保留资格、移除挑战标记不发奖，手记及序列化均通过。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:56 后</span><span><strong class="text-white">候选 40 驱魔香</strong>：用 1 枚烟雾弹制作，可抵消 3 次大地图普通暗雷；incense275a 发现剩余次数在读回时丢失，改用字符串键并限制上限，incense275b、incense275c 因测试等待时机未能完成，incense275d 验证物资保留、双击、防重复消耗、弱敌免费退散、次数递减、读回及第 4 次进入战斗，均通过；以上均为开发侧隔离或模拟验证，写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">18:05</span><span><strong class="text-white">候选 07 补核</strong>：战斗对白字号仍为 28，首句开始后按实际边距计算最低高度，长句才扩框；allfit275a 验证战斗长句 120/126、默认 160/166、大字 196/202、切回普通 160/166，均通过，解决此前战斗长句 120/119 的溢出。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">18:05 后</span><span><strong class="text-white">候选 23 掉落折叠与综合冷读</strong>：随身设置可折叠已入包过的普通掉落，保留详细收据与悬停清单；fold275a 模拟重复掉落、首次获得、重要物品与满包，结果正确；combined275b 野战通过但终战战败，combined275c 用隔离档固定野战掉落、预置设置，并在终战前回满队伍、补 8 件复活道具后，实战到 END 与通关写档通过；combinedcold275c 独立进程读档核对背包排序、掉落、羁绊、战绩、名人堂、赠礼、悬赏、驱魔香余次及四个开关，均通过；未修改正式战斗数值，写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">18:08</span><span><strong class="text-white">当天收尾，候选累计 25 项</strong>：275 候选当天累计完成或完善 25 项；最终隔离副本与本轮 74 个运行文件（55 个脚本、19 份 JSON）逐字节一致；动态序章、五人开局及返村、纪念品收藏、整点提醒、背包排序及清理、两图暗门和救援顺序分段检查均通过，未见引擎错误或警告；仅为桌面 Godot 无头分段测试，未做窗口、听感及不间断全流程验收，近日新增回归和完整通关仍均为 0/100，未完成部分等用户通知。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">18:10</span><span><strong class="text-white">一代本批成果已提交并推送</strong>：提交 b12b9a74b「完善一代桌面战斗、探索、工坊、旅途手记与通关纪念」，共 77 个文件；连同此前 63 个本地提交一并推送，远端 codex/world-20261215 与本地一致，前述各条「尚未提交」的内容至此均已入库。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">20:52</span><span><strong class="text-white">夜间续开发</strong>：用户通知一代继续开发，至上海时间 12 月 25 日 00:00 停止，届时提交并推送本轮自有代码，剩余等用户通知；以 18:10 已推送的 25 项（b12b9a74b）为基线，沿原候选清单去重，275 项封顶，不涉及二代和移动端；先核对候选 47 装备调拨，写入记录时尚无新增完成项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">20:59</span><span><strong class="text-white">候选 47 装备调拨完成，候选累计 26 项</strong>：装备页按 F7 可按当前焦点部位选择同队队友，预览交换结果后确认，支持空位转交；沿用正式职业与副手资格，不经背包中转，双人写齐后只发一次库存通知；exchange275a、exchange275b 隔离实测通过，后者验证键盘切换部位、空位、两件互换、库存不变、每笔只通知一次，以及拒绝旧请求和分队外队员；下一项为候选 39 试接原出口；写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:03</span><span><strong class="text-white">候选 39 固定脱出绳进行中</strong>：范围为固定洞穴脱出绳，不扣库存、不提供恢复、不绕过剧情锁；复用原传送回调，深层晶石洞穴营地回山洞，始源神殿泉边回大陆；rope275a 第一段成功，第二段因测试寻找不存在的神殿睡眠营地而失败，已改泉边入口和测试并重跑，写入记录时未计入累计。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:05</span><span><strong class="text-white">候选 39 固定脱出绳完成，候选累计 27 项</strong>：rope275b 在深层营地和始源神殿泉边实按两次，先回山洞再回大陆，按钮在窗口内、库存无变化，通过且无引擎错误或警告；5 个运行脚本与隔离副本一致；写入记录时尚未提交，按用户指示到 00:00 统一提交推送；近日新增回归和完整通关两轮各 100 次均未开始。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:10</span><span><strong class="text-white">候选 17 营地组合对白完成，候选累计 28 项</strong>：原有章节夜话与首次互救对白之外，补上五人固定搭档的营地组合对白，共 10 组，沿用羁绊胜场和本周目营地记录；pair275a 隔离实测通过，验证每晚最多一组、泉水不解锁、10 组不重复、存档读回、历史轮替后回看、改名和分队隐藏，无错误或警告；其中羁绊、泉水与后续多晚休整为模拟；候选 32 训练场核对为竞技场接待处已有的训练单挑，复用不计数；写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:19</span><span><strong class="text-white">核对候选 13 专武成长</strong>：原有五件个人装备已有绑定、职业与专属战斗效果，本项补本人持装获胜的周目成长，沿用正式授权，训练不参与；写入记录时尚未完成，不计入累计 28 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:22</span><span><strong class="text-white">候选 13 专武成长完成，候选累计 29 项</strong>：统计五件专属装备由本人实际装备并获胜的场次，只计大地图暗雷、场景明怪、剧情战和栖息地的胜利；本周目满 3、10、25 场分别加 1、2、3 点，不叠加，四件武器加攻击或魔攻，神圣神盾加物防；growth275a 隔离实测使用预置五人专属装备和 2 胜的旧档，实战击败狂暴寄居蟹后五件均到 3 胜，存档读回和荣誉页通过，并逐件核对 2、3、10、25 场的实装与预览、卸下后不加成，无引擎错误或警告；未覆盖装备的自然获取；写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:26</span><span><strong class="text-white">核对候选 20 通关后自由探索</strong>：free275a 从真实通关档进入大地图，4 个物理帧内的移动未通过“大于 16 像素”的断言；测试已改为每个方向 20 个物理帧并打印位移，排队重跑，写入记录时尚无结果；若确认自由行走与存档可用，则沿用已有功能、不计数，否则继续诊断；累计仍为 29 项，尚未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:30</span><span><strong class="text-white">候选 20 通关后自由探索核对完成，属已有功能、不计新增</strong>：free275b 冷读真实通关存档进入大地图，实按右移 20 个物理帧，横坐标从 320 移到约 375.4，可正常行走；可存档、星标、通关次数和纪念品均符合预期，无错误或警告；累计仍为 29 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:35</span><span><strong class="text-white">候选 27 损坏存档导入时另存有效记录完成，候选累计 30 项</strong>：读档页导入的 JSON 可解析但部分记录损坏时，仍整份拒绝导入，确认后可把预检通过的非空记录另存到独立目录，下次导入时定位到该副本；限 8 MiB、30 份以内，无法修复被截断的文件；rescue275a 在隔离环境的真实读档页验证 1 份有效加 2 份损坏、取消、确认、原文件与当前存档不变，全坏、全好或空清单不弹窗，以及手动导入副本，无错误或警告；未实测系统原生文件选择器；写入记录时尚未提交。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:35</span><span><strong class="text-white">候选 36 末波清场立绘放大进行中</strong>：末波清场时立绘短暂放大，已接入战斗反馈脚本，尊重减少闪烁与倍速设置；focus275a 只测第一个敌人，未观察到缩放，已改为逐帧检查全阵型；focus275b 因测试脚本变量重名出错，已修正，待查看 focus275c 结果；写入记录时未计入累计 30 项，午夜前不提交、不推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:38</span><span><strong class="text-white">候选 36 末波清场立绘放大完成，候选累计 31 项</strong>：focus275c 逐帧复核全阵型，实战两只狂暴寄居蟹，终击时可见立绘从原比例放大到 1.32 倍再回到 1.0，专武结算正常，无错误或警告；仅做无头逐帧检查，未做桌面目视验收。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:42</span><span><strong class="text-white">六项候选查重，沿用已有功能、不计新增</strong>：01 商店一键出售选单、18 晨辉酒馆淡麦酒石径情报及宝箱进度、30 冒险统计评级、41 沼泽三层守箱伏击（箱内守卫，不另设新怪种）、44 铁矿窟一层与三层双向升降机、45 深渊补给层游商与锻造；以上仅为源码核对。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:46</span><span><strong class="text-white">候选 38 搭档合击进行中</strong>：共同取得 5 胜后，每战首个符合条件的普通单体攻击由搭档同步踏步，威力 125%，不额外消耗行动；tandem275a 用预置羁绊的隔离环境验证 4 胜不触发、5 胜时跳过无法行动者、不可重复领取、人物关系图说明和野战实际触发一次，均通过；随后改为保留原有吸收、反弹等提示，写入记录时待查看 tandem275b 复测结果。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:47</span><span><strong class="text-white">候选 38 搭档合击完成，候选累计 32 项</strong>：tandem275b 实战中星野与塞拉并肩一击触发一次，原目标、180 伤害和击倒信息保留，终击还原通过，无错误或警告；下一步核对候选 09 战败页返回战前，写入记录时该项尚未改代码；本轮改动未提交、未推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:11</span><span><strong class="text-white">候选 09 战败页返回战前与候选 48 增益倒计时完成，候选累计 34 项</strong>：候选 09 为正式剧情战保留本次进程内的战前快照，bossback275a 从第 30 槽走到混沌言昭，模拟全员倒地和消耗，验证换档后旧按钮被拒、战前金币、背包及五人 HP/MP 恢复、正式存档不变、可再次交战；候选 48 接入 5 种增益的倒计时，buff275a 在实际野战中预置庇护、凯歌、疾影、神盾、要塞，验证状态行和提示从 2 到 1 再到消失；两份日志均无警告或错误；原 50 项候选中 34 项新增或完善、16 项沿用已有功能；两轮正式全量测试均为 0/100。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:16</span><span><strong class="text-white">夜间合并复测结束</strong>：用预置的终战前存档和补给实战，野战掉落折叠、混沌言昭、字幕、END、通关写档与冷启动读回通过；matrix275a 因临时脚本缺少辅助函数未完成，补齐后 matrix275b 对五人 20 种有向组合完成 100 个断言，均通过，库存不变；另一组选角改名、开场滚动与暂停、发放及消耗后往返通过，其首次冷读因隔离目录设置有误不计入，修正后复读第 2 槽并进入村庄通过；以上均为分段测试，正式新增回归和从头通关仍各为 0/100；下一轮优先交叉复核旧档与换装撤销、调拨，以及营地赠礼与夜话共存；写入记录时改动未提交，午夜前不推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:19</span><span><strong class="text-white">两项交叉回归通过</strong>：undogear275a 实际卸下武器、用 F7 转交唯一的皮夹克后，F8 和 Ctrl+Z 不会复制装备或改动库存，归还后用 ⌘+Z 可恢复整套；pairgift275a 误选了已倒地的塞拉，核对后确认正式界面只允许与存活同伴交谈，pairgift275b 改为先对五人赠礼再模拟倒地，实按帐篷后补足模拟的多夜记录，验证 10 组对白与 5 份赠礼共存、探索快照恢复及分队回看；通过的日志无错误或警告；未新增候选条目，也不计入全量轮次；写入记录时建议下一轮查合击在多波次、受控和减闪下的表现，以及损坏存档副本与锁定存档的互斥。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:29</span><span><strong class="text-white">三组隔离检查通过</strong>：lockrescue275a 验证首槽锁定时不弹出恢复提示，末槽锁定时不能导入副本，解锁后可以导入，锁定期间正式存档文件不变；control275a 注入混乱、石化、睡眠、停止四种状态，验证受控者不能出手或配合，模拟战报换波后合击次数不重置，减闪设置下实战合击一次，立绘保持 1.0 倍，专武正常结算；guardtimer275a 在野战中调用正式防护结算，预览、未命中和非物理攻击都保留神盾，首次物理命中后图标和文字及时消失，凯歌保留，第二击不再被挡；本次没有实际打多波战斗，也不计入整轮测试，候选累计仍为 34 项；写入记录时建议下一轮检查实际多波战斗、读档重试和训练场奖励隔离。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:39</span><span><strong class="text-white">三组隔离测试通过</strong>：duowaves275a 将野战遭遇预置为两波，实打两波并按整备继续，合击仅在首波触发一次，终击仅在末波放大至 1.32 倍后复位，五件专武各只增加 1 胜；training275a 直接建立正式训练会话（未经过接待处），纳哈特单挑森林狼获胜后返回竞技场，金币、物品、专武胜数和羁绊均无变化；loadinstead275a 在终战模拟团灭后选档重读，紧接着投递旧的“回到战前”按钮事件，仍正确聚焦第 30 槽并返回大陆，金币、物品、剧情与正式文件一致；本次未新增计数，候选累计仍为 34 项；写入记录时建议下一轮核对失败路径，如恢复副本时遇到文件变动、读档页退场、旧个人装备成长与职业资格。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:48</span><span><strong class="text-white">坏档恢复与旧专属装备两组隔离检查通过</strong>：stalerescue275a 复核坏档恢复窗口开启后源文件被替换的情况，仅按已预览的记录写入独立副本，新的源文件保留；页面已排队销毁时，迟到的确认不会创建目录，现有存档保持原样；oldjobs275a 在第 30 槽预置 5 件专属装备，核对异常旧字段、超大胜数封顶、串用角色、非法职业与过期预览拒绝、恢复原职业后的加成，以及字符串胜数拒绝；日志无警告或错误；写入记录时建议下一轮交叉核对本批开关、收藏与成长在真实新周目重置和普通读档之间的隔离，并先核对其正式保留规则。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">22:58</span><span><strong class="text-white">新周目与原通关档隔离检查通过</strong>：ngcarry275a 使用克隆的通关存档，腾出一个隔离槽并预置专武 25 胜、夜话、收藏与设置，实际按下新周目，先取消再确认，旅途记录只继承源档的 keepsakes，新周目写入第 30 槽；ngback275a 在独立进程中先读第 30 槽确认为周目 2，再注入不同的成长记录后切回第 29 槽原通关档，周目 1、星标、专武 25 胜、夜话、收藏和设置均恢复；日志无警告或错误；候选累计仍为 34 项，两轮正式全量测试均为 0/100；写入记录时建议下一轮检查源档开始新周目时存档槽已满、装备交换弹窗旧请求与换档等实际边界，午夜前不提交推送。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">23:09</span><span><strong class="text-white">修复装备调拨同帧取消仍转交的问题，满槽新周目检查通过</strong>：ngfullnight275 在 30 个存档槽真实占满时，从通关档开启新周目，未进入覆盖确认，存档和剧情均不变；stalegear275a 向调拨弹窗在同一帧发送取消和确认按钮信号，复现了取消后皮夹克仍被错误转交的问题，cancelcheck275a 证实取消信号先到、但窗口此时尚未隐藏；equipment_page.gd 现在收到取消信号后立即断开本次确认；stalegear275b 复测换档、换部位、目标装备已变和同帧取消，均未调拨，正常确认仅执行一次；undogear275b 复测 F8 与整页还原通过；通过的日志无警告或错误；候选累计仍为 34 项，写入记录时改动未提交；建议下一轮复核恢复副本的同帧取消、同分队切换及入口关闭后的异步交互。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">23:21</span><span><strong class="text-white">修复隐藏窗口后旧确认仍生效的问题</strong>：switchgear275a、hiderescue275a 手动隐藏窗口后在同一帧投递旧的确认信号，复现了装备调拨仍生效、存档恢复仍写出副本的问题；equipment_page.gd 与 load_save_mail_export.gd 改为确认时先核对窗口可见且未排队销毁，再主动关闭；复测换角色、分队、隐藏、取消与连按，交付和写副本均只发生一次或被正确拒绝；3500 帧硬截止的一组日志在测试通过后出现音频释放警告，去除帧截止并沿正式退出流程重跑后，lockrescue、stalerescue、switchgear、stalegear 四组均正常退出且无警告或错误，音频代码未改；候选累计仍为 34 项。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">23:28</span><span><strong class="text-white">收尾时间提前至 23:30，原 50 项去重核对完成</strong>：用户将本轮收尾时间从午夜提前至上海时间 12 月 24 日 23:30；原 50 项中，日间完成 25 项，夜间新增或完善候选 09、13、17、27、36、38、39、47、48 共 9 项，沿用已有实现 16 项；275 项为上限，无新增候选；20 个运行文件与隔离副本一致，3 份 JSON 解析正常；两轮正式全量测试仍均为 0/100，尚未完成手动桌面验收；余项等用户通知。</span></li>
          <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">23:30</span><span><strong class="text-white">夜间成果已提交并推送</strong>：提交 d59581674「完善一代桌面剧情战恢复、双人合击、专武成长与营地探索等九项功能」，共 22 个文件（20 个运行文件和 2 份文档）；远端 codex/world-20261215 与本地一致，20:52 以来各条夜间记录中「未提交」的代码改动至此均已入库。</span></li>
        </ul>
      </div>
    </section>


    <!-- 12-25 回归 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🧪</span> 12-25 一代桌面回归</h2>
      <p class="text-xs text-gray-400">依据 <code>codex/world-20261215</code> 提交 <code>a63f815a0</code>、<code>b187d19d9</code>、<code>8d0ce1b90</code>、<code>17600d8ab</code>、<code>324c37841</code>、<code>090b615f7</code>、<code>f96cae2d5</code>、<code>a8a4431ae</code>、<code>e8d10a25c</code>、<code>71b9b2dd5</code>、<code>d0d03238c</code>、<code>9a7be245b</code>、<code>2f876c1e1</code>、<code>fcd6de230</code>、<code>2030366f8</code>、<code>7b898b1dd</code>、<code>6908cc5f6</code>、<code>2bc01b29c</code>、<code>426b6a64f</code>、<code>aa5eaf31f</code>、<code>29d27f2b7</code>、<code>d98104ec1</code>、<code>7c5a793d1</code>、<code>c8d180dce</code>、<code>f7b132a02</code>、<code>a1aec2ceb</code>、<code>21a708c98</code>、<code>8fa28b5b6</code>、<code>c2fb57c0a</code>、<code>c85575fc4</code>、<code>2cb61e604</code>、<code>bf06ccdbc</code>、<code>2f082c9e4</code>、<code>8a4ad6885</code>、<code>95d0be2d7</code>、<code>0b4aa2c77</code>、<code>ca8d289a1</code> 与 <code>docs/CODEX_2026-12-25.md</code>、<code>docs/PROJECT_SCHEDULE.md</code> 整理。前几条提交只登记回归记录和排期；<code>a8a4431ae</code> 修改了烬堡东市棚屋和药商的创建时机。</p>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:57</span><span><strong class="text-white">记录一代桌面 45 组隔离回归及跨周目读档结果</strong>：提交 a63f815a0「记录一代桌面45组隔离回归及跨周目读档结果」，仅新增 docs/CODEX_2026-12-25.md。分支 codex/world-20261215，运行基线 d59581674；沿用 12 月 24 日清单的候选编号。前两批 76、140 项单列；第三批 50 项中改动 34 项，沿用 16 项。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:57</span><span><strong class="text-white">专项复验 45/45 组通过</strong>：在隔离副本核对受版本管理的 gdscripts、scene、json 和 project.godot。Godot 4.6.3 无头模式，固定 10 FPS，持锁串行运行；每个进程独立 HOME、数据库和日志，冷读使用上一步退出后复制的存档。覆盖装备、职业与背包，存档保护，探索、手记与营地，战斗，终战及跨周目，联动存档，新档开局，以及训练、显示与地图。45/45 组通过，进程退出码均为 0，逐组核对通过标记、隔离库打开与关闭路径，无引擎错误或警告。首次汇总把 order 输出的 WARNING_TEXT 判为异常；该行是测试主动打印的「重复道具键 5、6」界面文案，ORDER_PASS 与 CLEANUP_PASS 均存在。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">09:57</span><span><strong class="text-white">仍未完成的验收</strong>：近日新增全量回归 0/100，前两批 76 和 140 的逐项覆盖尚未核完。新建角色连续通关 0/100；两段各自冷读成功，但开局第 1 槽与预置终战档来源不同，后续须让同一新档从序章走到混沌言昭、END 和重启读档，不得拼接计数。尚未进行桌面画面与声音人工验收。未改游戏逻辑、正式存档、共享排期或其他分支。检查时本地 codex/world-20261215 比远端超前 1 个提交，a63f815a0 尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:11</span><span><strong class="text-white">登记一代回归截止时间和五组存档战斗复验</strong>：提交 b187d19d9「登记一代回归截止时间和五组存档战斗复验」，改动 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md，共新增 6 行。排期新增 2026-12-25「一代桌面 · 回归续测」：用户要求定时持续至上海时间当天 17:45，每 10 分钟接续，届时停止；近日新增功能全量回归与新档连续通关各 100 次，专项和分段不折算，保留未完成进度。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:11</span><span><strong class="text-white">新增 5 组通过，累计 50 组专项</strong>：10:09 至 17:45 定时续测。batch5 的 lock24 → unlock24 验证锁档、覆盖和混删保护、备注及重启解锁；care24 野战结算消耗两瓶恢复药，补 100 HP 剩 4 瓶；item24 实按快捷键进入同伴选择；range140 复核选敌条的盾、反伤与伤害范围。正式全量与连续通关均 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:11</span><span><strong class="text-white">下一批 39 组已启动</strong>：下一批在 /tmp/codex-dec25-qa/list6 登记 39 组，已启动串行测试，结果逐行写 batch6，先查进程与已完成项。原临时筛选脚本与 Python 标准库 select 重名，启动前报错，已更名并改用 python3 -I。逐项核查失败和覆盖，不把同一功能的多组断言折算成轮次。17:45 停止。检查时本地 codex/world-20261215 比远端超前 2 个提交，a63f815a0 与 b187d19d9 尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:28</span><span><strong class="text-white">记录一代道具、战报和章节提示回归与旧测试修正</strong>：提交 8d0ce1b90「记录一代道具、战报和章节提示回归与旧测试修正」，仅在 docs/CODEX_2026-12-25.md 新增 2 行。10:28 batch6 前 37 个脚本直接通过 31 个，余 6 个查明是旧测试准备或断言过时。batch7/9 修正后通过两组 F5（动态 get_tooltip，回血对倒地者提示复苏，净化按具体状态）、无补货缺口订单、战报和行动历史（使用 BattleModel 并释放测试节点）。spellmp24 改 MP 未刷新战斗界面，已由同批通过的 spelllog24 覆盖零 MP 入场、提示不足、恢复并同步后选敌施法。未改运行代码。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:28</span><span><strong class="text-white">batch8 前 6 组继续核对</strong>：cleanup140、gear140、guide140、needs140 通过；events140 按「支线已完成 2/2　已开放支线已完成」在 batch9 复验通过。bonds140 固定最后页、notes140 直接取容器 text 已过时，分别核对 graph275 按羁绊节点、search275 按 Passages 的同版通过结果，不重复计数。继续查 batch6 尾两组、batch8 后续及 BAD 原始日志，已启动的勿重跑。两轮仍 0/100。检查时本地 codex/world-20261215 比远端超前 3 个提交，a63f815a0、b187d19d9 与 8d0ce1b90 尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:38</span><span><strong class="text-white">记录整队、地图与战斗快捷栏的跨进程回归结果</strong>：提交 17600d8ab「记录整队、地图与战斗快捷栏的跨进程回归结果」，仅在 docs/CODEX_2026-12-25.md 新增 2 行。batch6 收尾 waveempty24、wavekeep24 通过，batch8 后六项 party140、retry140、sets140、source140、tactics140、victory140 通过。batch10 全部 8 个进程通过，每对均先写后换进程，整队装备、标记追踪、道具 25 选人、艾吉斯雷电选敌成功。batch13 已读快进与冷读也通过，d140spell1 核对合疗 7、净化一人、复苏 394 和施法余量。以上仅算专项。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:38</span><span><strong class="text-white">batch1–14 已结束进程复核</strong>：用 /tmp/codex-dec25-qa/check_batches.py 复核退出码、日志、通过状态和数据库开闭路径，audit25.json 记录 131 个通过、10 个旧测试或测试资源释放问题（前文有复验对应关系）。数量按进程含复验，不是功能数。batch11–14 继续持锁串行。words24 进入地图后回看节点已释放，原成功脚本是停在选档页的 wordsload24，已启动 batch15 复验。全量与新档连续通关仍各 0/100。检查时本地 codex/world-20261215 比远端超前 4 个提交，a63f815a0、b187d19d9、8d0ce1b90 与 17600d8ab 尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:49</span><span><strong class="text-white">记录八波再战、首领预兆及专项覆盖索引</strong>：提交 324c37841「记录八波再战、首领预兆及专项覆盖索引」，仅在 docs/CODEX_2026-12-25.md 新增 2 行。10:48 专项累计 152 个进程通过检查（含复验）。batch15–18 完成选档页片尾寄语、切页后读取个人荣誉、倒地同伴回魔与净化、首领预兆及八波再战比较。旧脚本中固定页序、未等待预兆结束、用字典代替 BattleModel 等已在隔离测试修正。首领复测固定生成随机种子并等待实际标记，坐标相同；原随机失败具体原因未定。夜话 NIGHT_PASS 后退出有 ObjectDB 警告，batch19 加回标题流程和 verbose 排查；回访脚本改读剧情回忆/Passages，batch20 已启动。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:49</span><span><strong class="text-white">专项覆盖索引仍待核对</strong>：进度复核在 /tmp/codex-dec25-qa 依次运行 python3 -I check_batches.py 和 python3 -I coverage25.py。后者按原 20、追加 56、追加清单 125 项新增、后续 34 项关联专项日志，打印未通过或待跑的组，关联不代表每项完整验收。batch11–14、19–20 尚需核对尾部结果。未改运行文件，正式整轮各 0/100。检查时本地 codex/world-20261215 比远端超前 5 个提交，324c37841 及此前 4 个本地提交尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">10:55</span><span><strong class="text-white">夜话对白复验通过</strong>：提交 <code>090b615f7</code>「记录夜话对白退出复验和一代新档推进至烬堡的存档链」在 <code>docs/CODEX_2026-12-25.md</code> 新增「新档回归路线」一节。10:55 batch21 复验三组通过：波间物资统计改用真实 BattleModel；休息点小地图等待异步地图载入；夜话首次使用帐篷后确有反馈对白，旧测试在对白结束前切图，verbose 留下 <code>_play_lines</code>，改为等 Dialogic 输入读完再切图，NIGHT_PASS 且正常退出。运行文件未改。截至 batch21，187 个测试进程中 168 个干净通过，含复验。原 20、追加 56、追加清单新增 125、后续改动 34 均已关联到通过的专项组，但仍有旧预置档、代理断言和交叉覆盖，不计正式整轮。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:03</span><span><strong class="text-white">一代新档推进至烬堡</strong>：同一提交记录 11:03 在 d59581674 运行版本上，从全空隔离目录 fresh25b 的标题画面新建存档。自取名，序章自然结束，经过村长、国王、预言者、练级和始源神殿。初版 fresh25a 卡在升级窗口，改为走继续按钮。fresh25c 从新档经宿屋和神殿守卫到职业晶石；fresh25d 实买战斧并击败猎龙队。暗队 10 级首战打到 22 回合仍差 146 HP，读取本次第 4 槽正常遇敌练到 12 级再战通过，path25kingtrain 存第 5 槽。光队首次移动 14 段后仍差 3 点经验，调整练级路线到 13 级，path25bokaTrain 击败海盗并取得船，存第 6 槽。path25sea55c 击败水将军，抵达 ch05_ash_keep，存第 7 槽。trace25.py 核对每次存档时旧槽内容保持，五人名字和游戏时长衔接。新档路线尚未走完，没有接入此前的终战存档。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:04</span><span><strong class="text-white">烬堡退出泄漏，第七槽复验开始</strong>：提交 <code>f96cae2d5</code>「补记烬堡退出警告与第七槽复验起点」在同一文档补 1 行。11:04 batch28 到达烬堡对话后 ASH_PASS，但退出时泄漏 2 个 CanvasItem，后续已停。batch29 从本次海湾第 7 槽启动，烬堡对话结束后返回标题再退出，检查 path25ashreturn.log。以 batch29 为准，trace25.py 已同步。整轮回归与新建角色连续通关仍各为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:06</span><span><strong class="text-white">烬堡东市解锁后才创建棚屋和药商</strong>：提交 <code>a8a4431ae</code>「烬堡东市解锁后才创建棚屋和药商，避免提前离图泄漏精灵」修改 <code>gdscripts/scene/world/ash_rebuilding.gd</code>，并在回归文档补 1 行。11:06 修复第 5 章烬堡首次到访的泄漏：火将战前 EastMarket 已安装，交互点尚未生成，两个 Sprite2D 原先在脚本初始化时创建，没有挂入场景树。batch30 直接释放未解锁市场后，这两个对象仍存活，实例 ID 与 verbose 泄漏清单一致。改为交互点创建时再实例化棚屋和药商，并由交互点持有。batch31 验证未解锁时精灵数为 0，并核对物资保留、两段交付、复访药商，以及购买 1 个帐篷扣除 300 G。batch32 的 path25ashfixed 从本次第 7 槽重走入堡、独眼和空甲对白再回标题，ASH_PASS 且正常退出，无 RID 或 ObjectDB 警告。第 8 槽保留此前全部记录。此后运行基线包含这一处单文件补丁。检查时本地 codex/world-20261215 比远端超前 8 个提交，这些本地提交尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:13</span><span><strong class="text-white">记录一代桌面新档至暗影岛的分段复验</strong>：提交 <code>e8d10a25c</code>「记录一代桌面新档至暗影岛的分段复验」，仅在 <code>docs/CODEX_2026-12-25.md</code> 新增 1 行，未改运行文件。11:13 在本地 a8a4431ae 修复后，batch32 全部 10 段通过，含火将战前再次进堡退出、战舰，以及飞艇至古王遗都。batch33 墓地、护甲通过，旧测试走法在宁静村东侧被挡。batch34 从第 19 槽改走上方绕行，正常购买帐篷（437 → 137 G），击败帝国军并进入第 9 章。trace25.py 校验 19 个进程、20 个槽的历史一致。跨版本分段仍不计整轮，两项目标均余 100。batch34 继续串行，末项 lighttrain15 成功后才自动接 batch35 到第 29 槽。下次先核对两批日志，再处理第 30 槽覆盖校验。检查时本地 codex/world-20261215 比远端超前 9 个提交，尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:22</span><span><strong class="text-white">记录秘法都至两队合流及满槽覆盖复验</strong>：提交 <code>71b9b2dd5</code>「记录秘法都至两队合流及满槽覆盖复验」，仅在 <code>docs/CODEX_2026-12-25.md</code> 新增 1 行，未改运行文件。11:22 batch34–36 全部 17 段通过。影乡战后领取补给、换光队，秘法都读档研习、攻城回复泉消耗帐篷、战后换甲、半面具、两队合流均通过。第 11 章冷读保留五人，黄昏界宿舍恢复全队。trace25.py 记录本次新档 35 个进程的 35 份不同存档摘要；第 30 槽首次写入后连续覆盖 6 次，逐次核对前 29 槽不变、末槽内容更新、游玩时长不倒退。batch37 已从 path25shelter25 启动，依次核对八连战、终战及通关冷读。跨版本分段不计整轮，全量回归与独立新档通关仍各余 100。检查时本地 codex/world-20261215 比远端超前 10 个提交，尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:34</span><span><strong class="text-white">记录裂口八连战队长等级与地区收益复验</strong>：提交 <code>d0d03238c</code>「记录裂口八连战队长等级与地区收益复验」，仅在 <code>docs/CODEX_2026-12-25.md</code> 新增 1 行，未改运行文件。11:34 batch38 正常住宿、找瓦达领图，研究组符文重复交谈只领取一次；八连战收齐 8 份暗物质，通过新晶石并取得内钥。47 级队长在 37–40 级裂口按地区规则收益为零，神将战败；batch39 回到黄昏界，同样零收益。batch40 从本次备药档分支，调用队伍换位让 42 级索尔带队，八连战后换回，主角经验 6364 → 14557，暗物质 8 份。未修改等级、掉落或平衡。继续查看 batch40 前五项；神将通过后由等待进程单独启动 batch41。batch40 旧参数的最后五项依赖有错，会显示 BLOCKED，以 batch41 为准。trace25.py 已切到该线路。冷读通过后再用 build_round25.py 生成同版新档路线，full25.py 尚未启动，160 个专项依赖及无标记项需逐项复核。仍各余 100。检查时本地 codex/world-20261215 比远端超前 11 个提交，尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:43</span><span><strong class="text-white">新档路线击败混沌言昭并冷读通关档</strong>：提交 <code>9a7be245b</code>「记录一代混沌言昭终战冷读与同版回归进度」，仅在 <code>docs/CODEX_2026-12-25.md</code> 新增 6 行，未改运行文件。batch40 高等级组也在神将猜拳后战败；batch42 调整出拳顺序后，原阵容通过神将、瓦达、皇帝，休整后击败混沌言昭。片尾滚动到 END，第 30 槽写入星档；独立进程重播并读回大陆，通关 1 次且可开二周目，写档与冷读后文件 SHA-256 前 12 位一致。trace25.py 串起同一新档的 49 个进程，因过章期间有补丁和分支复测，不计为完整轮次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:43</span><span><strong class="text-white">同版整轮回归已开始，尚无完整轮次</strong>：version25.py 核对 a8a4431ae 的 5545 个受管脚本、场景、JSON 与项目配置。full25.py 从空 HOME 开始，按同版路线生成回归用档，再串行跑 168 个检查（160 个清单关联用例和 8 个补充用例）。首轮尝试 regression1 在始源神殿北口遇敌后停在出口，未拿到职业晶石；测试脚本已加入退出门区再走回的分支。regression2 重新开档已过职业晶石，未触发该分支。完整回归和独立连续通关仍为 0/100，未做实窗人工验收。检查时本地 codex/world-20261215 比远端超前 12 个提交，尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:53</span><span><strong class="text-white">同版回归推进到影乡，博卡训练弹窗改列可选</strong>：提交 <code>2f876c1e1</code>「记录同版影乡进度及博卡可选训练判定」，仅在 <code>docs/CODEX_2026-12-25.md</code> 新增 1 行，未改运行文件。regression2 已进入影乡（内部 ch09，存档显示第 21–22 章），前 20 个进程、21 个存档已核对。第 5 个进程的博卡战正常结束并写入第 6 槽，但检查脚本额外要求练级弹窗的 KEY_PASS；光队进场时全员已 13 级，未走可选训练。复核原日志和存档，营地、夺船、保存均成功，因此把练级确认区分为可选项，原判定记录保留，帝都内钥的 KEY_PASS 仍必查。168 个检查尚未开始，完整回归和独立连续通关仍为 0/100。检查时本地 codex/world-20261215 比远端超前 13 个提交，尚未推送。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:04</span><span><strong class="text-white">同档八连战核对完成，黄昏界训练因等级差无收益，改路线重试</strong>：提交 <code>fcd6de230</code>「记录同档八连战和黄昏界等级差复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。regression2 已核对 41/49 个路线进程；八连战 8 份暗物质入袋，由 41 级索尔带队，主角经验 6451 → 14783。两名倒地队员在宿舍复苏后分别为 42、39 级。82 级主角带队回黄昏界训练收益为零，原脚本未达到全队 40 级断言，该失败进程已终止并留存证据；改为从本次宿舍档重试，由最低等级者带队，之后再换回。记录时仍在运行，尚未计入整轮。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:13</span><span><strong class="text-white">同版新档路线 50/50，终战冷读通过，168 个检查已核 15 个</strong>：提交 <code>2030366f8</code>「记录同版终战冷读与首批回归复验」，仅改 docs/CODEX_2026-12-25.md。39 级队员带队升到 41 级；神将猜拳战败后，同档换出拳顺序重试通过。在帝都练级越过 44 级门槛，再从同档狭缝中路练到 48 级，进内殿击败混沌言昭。END、写入第 30 槽、冷启重播及读回均通过，冷读前后存档 SHA-256 一致。该路线含重试和分段，只作本轮专项输入，不计独立连续通关。168 个检查中，修正旧队序、宁静村阻挡绕行和钱物核对方式，终战战败回退再入、药铺预算、战后补血、连胜复验通过，原错误日志保留。记录时主进程仍在串行推进，完整回归和独立连续通关仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:24</span><span><strong class="text-white">星档冷读与二周目继承通过，168 个检查已核 46 个</strong>：提交 <code>7b898b1dd</code>「记录星档跨周目和快捷栏冷读复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。combined 检查按本次队序复验通过，生成的星档交给 6 个直接或间接依赖它的检查使用，冷读、二周目继承和切回原档均通过。旧档自带的 5 键绑定在新档不存在，检查流程改为先在设置页绑定生鱼片并保存，再冷启复验空库存提示；原空日志保留。地图与夜间两项检查安排各备一件帐篷、小屋后复验，记录未写明结果。主队列记录时仍在运行，完整回归和独立连续通关仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:34</span><span><strong class="text-white">同版检查通过 78/168，宿屋账单、夜话与终战读档复验</strong>：提交 <code>6908cc5f6</code>「记录宿屋账单、夜话与终战读档复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。专项在隔离副本中按场景设置三人倒地、各一件物资、复苏与异常，验证宿屋退款、晚到损伤入账、夜话、整备预览、羁绊互救及自定义姓名。料理物防基值 602，首波 607，再次上菜仍为 607，本体保持 602。延长终战等待后实际战败，选档重读第 30 槽通过。这些模拟前置不用于连续通关。needs140 与部分魔法快捷键检查待核；记录时主进程仍在运行，正式整轮各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:44</span><span><strong class="text-white">168 个检查已核 127 个，营地耗材、悬停与八波按键复验通过</strong>：提交 <code>2bc01b29c</code>「记录营地耗材、悬停与八波按键回归」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。补货缺口、营地与泉边用尽提示、自定义姓名悬停、裂口八波按键补给与结算均复验通过。魔法快捷键的前置检查 spellclick24 已通过，后续复验仍在等 spelllog24 的原结果。记录时主进程与 reviewloss24 复验仍在串行运行，下一轮尚未启动，正式计数仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">12:54</span><span><strong class="text-white">预检核完：主线 50/50、专项 168/168，下一轮完整回归已启动</strong>：提交 <code>426b6a64f</code>「记录一代桌面回归预检结果及首轮启动进度」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。regression2 的结果含分段复验，不计入正式次数。末批检查按实际魔法和道具绑定执行，从菜单保存补货目标后重读；整队方案冷读通过。qualified25.json 已冻结 218 项，next_full25.py 3 已启动，记录中尚无该轮结果。正式两项仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">13:35</span><span><strong class="text-white">第 3 至 5 批均未计整轮，按等级门槛调整隔离脚本</strong>：提交 <code>aa5eaf31f</code>「记录新档等级门槛与隔离回归调整」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。森林 24 段移动后仍可能不足 Lv.12，山脊也会因个别成员未到 Lv.7 被拦。隔离脚本 kingMore25 延长野外训练上限，gate7leader25 轮换低等级领队并修正越界点击，等级与通关断言保留。记录时第 6 批新档复验仍在进行，尚无结果。正式两项仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:00</span><span><strong class="text-white">山脊受阻定位到队员石化，旅店解石化复验通过</strong>：提交 <code>29d27f2b7</code>「记录石化阻断升级的旅店复验及退出告警」，仅改 docs/CODEX_2026-12-25.md，未改游戏规则。第 6 批主线 24/50 后，旧王国练级存盘退出时提示 ObjectDB 泄漏；同源详细日志两次未复现，保留告警，后续该段开启详细日志。第 7 批山脊受阻已定位到存档中 sera 石化，轮换领队无效。隔离脚本 innGatePay25 改为回村旅店付费解石化，原失败档实测金币 1900→1890、经验 255→349、Lv.6→7，并正常到达 ch03_shipwreck。第 8 批已从新档启动，记录中尚无结果。正式两项仍各余 100 次。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:16</span><span><strong class="text-white">村庄绕行复验通过，暗队石化正在验证回村治疗</strong>：提交 <code>d98104ec1</code>「记录村庄绕行复验及暗队石化进度」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 8 批 18/50 后村内直行受阻，新增绕行，正常和强制绕行两条路线到军团战存盘均通过。第 9 批暗队 grave 石化，隔离脚本 darkGate25.py 正以失败档验证暗队回村治疗，成功后自动启动第 10 批，记录中尚无结果。正式计数均为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:35</span><span><strong class="text-white">第 9 批暗队石化解除，第 10 批旧王国退出复验通过</strong>：提交 <code>7c5a793d1</code>「记录暗队恢复与第十批旧王国退出复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 9 批原档经旅店解除石化，隔离脚本 darkForest25 在森林内继续战斗，grave 从 Lv.6 升到 Lv.13，休整、精灵王战及存盘通过。第 10 批新档已核主线 26/50，军团战、旧王国练级和退出均通过；详细日志本次未见 ObjectDB 泄漏，记录未将其定性为已修复。第 10 批继续运行，两项正式计数仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">14:45</span><span><strong class="text-white">第 10 批停在暮色世界等级检查，倒地复活专项通过</strong>：提交 <code>c8d180dce</code>「记录暮色世界倒地复活专项及新档进度」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 10 批主线到 35/50，暮色世界练级中 grave 倒地停在 Lv.36，未通过全员 Lv.37 检查。仅调整隔离测试 campRev25，继续练级前按物品表使用自有复活道具。原档重跑通过，但未触发倒地；另用模拟倒地副本验证复活道具 5→4、恢复 122 HP、达标及存盘。两次复验均不计整轮。第 11 批新档已过 4/50，两项目标仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:05</span><span><strong class="text-white">第 11 批在暮色世界团灭，低等级领队复验通过</strong>：提交 <code>f7b132a02</code>「记录暮色世界领队与经验复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 11 批主线到 35/50，暮色世界两名 Lv.36 成员复活后，领队已 Lv.47；多次战后两人经验仍为 4308，最终团灭。隔离测试 campLead25 调整为由最低等级成员领队、战后换回，重伤时回宿舍。原档复验中低等级两人升到 Lv.44 并存盘，未触发回宿舍。模拟双倒地专项与第 12 批独立新档串行执行中，记录中尚无结果。两项整轮仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:25</span><span><strong class="text-white">宿舍恢复专项通过，第 12 批过裂口八波战</strong>：提交 a1aec2ceb「记录宿舍复验与第十二批裂口八波战通过」，仅改 docs/CODEX_2026-12-25.md。双倒地隔离专项验证宿舍扣费 825→765，全队恢复、继续练级并存盘通过。第 12 批新档主线到 40/50，已过暮色世界与裂口八波战，该批仍在运行。两项整轮仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:35</span><span><strong class="text-white">旅店两种计费复验通过，终章分段冷读一致</strong>：提交 <code>21a708c98</code>「记录旅店两种计费及终章冷读分段复验」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 12 批主线到 47/50；裂口练级前全员已超过 Lv.48，健康队伍住店无需付费，而旧测试断言固定扣 100。隔离测试 innFees25 改为按进店状态验证费用及提示，原档免费 2809→2809、受损档 5387→5287 均通过。原档分段跑到 END 并冷读，30 槽一致，不计整轮。第 13 批独立新档到 7/50。两项整轮仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:41</span><span><strong class="text-white">第 13 批火将战后出现退出警告，沿原档续跑</strong>：提交 <code>8fa28b5b6</code>「记录第13批火将战退出警告及原档续测位置」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 13 批第 10 段火将战获胜和存盘均通过，随后进程退出时出现 ObjectDB 警告，原日志已保留。同源复跑未再出现警告，沿该存档串行续跑，第 11 段通过。这部分只记分段，两项整轮仍各余 100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">15:55</span><span><strong class="text-white">第 13 批同档续跑到 36/50，暮色世界通过</strong>：提交 <code>c2fb57c0a</code>「记录第十三批同档续测与专项启动条件」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 13 批同档续跑已核 36/50，暮色世界中实际触发宿舍恢复后通过。续跑结束且核满 50 段后，才会接着跑同批 168 项专项；原退出警告保留，结果不折算整轮。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:05</span><span><strong class="text-white">第 13 批分段主线到 50/50，最终战第三次获胜</strong>：提交 <code>c85575fc4</code>「记录第十三批最终战重试、冷读与专项接续」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 13 批沿原档分段跑完主线 50/50。最终战前两次战败，第三次从同一战前存档重读后获胜；END 写盘、冷启动读取及 30 槽一致性均通过。原退出警告和两次战败日志均保留，不计整轮，两项正式计数仍各为 0/100。同批专项已核 17/168，仍在运行。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">16:37</span><span><strong class="text-white">第 13 批审计完毕，分段主线 50/50、专项 168/168</strong>：提交 <code>2cb61e604</code>「记录第十三批分段审计和后续独立新档回归」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 13 批已退出并审计完毕。复验时，账单缺口 468 MP 改为按实际容量分摊，原档已有野狼连胜时先切换物种，两处均保留原断言并通过。该批含退出告警后重跑、战败重读及专项复验，不计整轮，两项正式计数仍各为 0/100。文档记录下一轮为第 14 批独立新档，主线启用详细退出日志。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:06</span><span><strong class="text-white">第 14 批新档主线 50/50，最终战与终章冷读首次通过</strong>：提交 <code>bf06ccdbc</code>「记录第十四批主线及终章冷读首次通过」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 14 批同轮新档跑完主线 50/50，最终战、END 写盘及冷启动重读均首次通过，30 槽一致。专项已通过 5/168，仍在运行。主线属于第一阶段全量回归，未达整轮，不计第二阶段独立连续通关，两项正式计数仍各为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:22</span><span><strong class="text-white">第 14 批专项已核 72/168，暗门天气与住宿账单复验通过</strong>：提交 <code>2f082c9e4</code>「记录第十四批天气、账单复验和隔离存档核验路径」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。暗门原档夜雾压制正确，补测两图雾中隐藏、晴天靠近仅提示一次。住宿账单按本轮队员最大生命独立算出 HP +4974、MP +468，核对通过。两项复验不折算整轮，专项仍在串行运行。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">17:35</span><span><strong class="text-white">第 14 批回归收尾，专项 132/168，剩余 36 项留档</strong>：提交 <code>8a4ad6885</code>「收尾一代桌面第十四批回归并保留剩余三十六项清单」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 14 批在 17:34:27 触发截止保护后退出，新档主线 50/50，最终战、END 写盘与冷读 30 槽一致。专项 132/168，其中暗门、住宿账单两项为修正测试条件后复验。已核 182 份隔离运行记录，已执行项无未解决的失败。旧王国和火将战偶发的 ObjectDB 退出告警本批未复现，原因未定。第 14 批未达整轮，正式全量回归与独立新档连续通关仍各为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">20:04</span><span><strong class="text-white">排期新增「一代桌面 · 晚间续测」</strong>：docs/PROJECT_SCHEDULE.md 新增一行，检查时尚未提交。续测到上海时间 12 月 25 日 24:00 结束，先接第 14 批剩余 36 项，再按同版全量回归、独立新档通关的顺序推进，各以 100 轮为目标。分段与复验单列，到点保留进度。本次只有排期，没有新的测试结果，专项仍为 132/168，两项正式计数仍各为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">20:11</span><span><strong class="text-white">第 14 批剩余 36 项全部首次通过，专项 168/168</strong>：提交 <code>95d0be2d7</code>「补齐一代桌面第十四批剩余36项并记录午夜截止安排」，改 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md，无游戏代码变更。20:04 从第 14 批原档接续，20:11 上述 36 项全部首次通过，和下午的待测清单逐项一致。第 14 批主线 50/50、专项 168/168，核对 218 份脚本、日志、存档依赖和隔离数据库开关记录。第 30 槽通关档重启前后相同。两项下午复验保留原记录，本批不计正式轮次。20:11 第 15 批独立开档，保留暗门雾天、晴天两种断言和按本档生命上限计算的住宿账单。按全部首次通过且审核通过的轮次计数，独立通关另计。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">21:38</span><span><strong class="text-white">第 17 批整轮通过，正式全量回归 1/100</strong>：提交 <code>0b4aa2c77</code>「记录一代桌面首轮新档主线及168项专项完整通过」，仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。第 15 批首段在始源神殿北门遇敌，回图后连点门内，未离开洞窟，保留原失败日志。第 16 批主线 43 步通过，神将战猜拳失利后团灭。第 17 批从 20:35:16 至 21:31:21，主线 50/50、专项 168/168，全部首次通过，未复跑；神将战猜拳再次失利，按实际库存救治主力后同场取胜。针对前两批的失败，只调整了隔离测试操作。暗门实测两张地图，住宿账单实际 HP +3542、MP +468、解除异常 1 人。终战、END、星档重启读回和 30 槽一致性通过，旧王国和火将战退出告警本轮未复现。正式全量回归 1/100，独立连续通关仍为 0/100，第 18 批已另开新档。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">23:44</span><span><strong class="text-white">正式全量回归 3/100，第 21 批按要求提前停止</strong>：提交 <code>ca8d289a1</code>「记录一代桌面三轮全量回归通过及第21批提前停止位置」，改 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md，无游戏代码变更。第 18 批 22:24:14 完成，第 20 批 23:39:19 完成，主线均为 50/50、专项均为 168/168。第 19 批 48 步后在混沌言昭战团灭，未计数；第 20 批隔离测试将第三名主力纳入复活优先顺序，终战用最后一根不死鸟之尾复活首位队员。第 17、18、20 批使用同一版游戏，各从空档开始，共核对 654 份通过记录。两处偶发 ObjectDB 警告未复现，根因未定。未做实窗画面和试听验收。23:43:19 按要求停止，取代午夜截止安排；第 21 批通过前 6 步，第 7 步收到停止信号退出，无通过记录，不算游戏故障。未修改游戏难度、战斗数值或玩家存档。正式全量回归 3/100，独立连续通关 0/100，后续等另行通知。</span></li>
      </ul>
    </section>

    <!-- 12-26 回归 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🧪</span> 12-26 一代桌面回归接续</h2>
      <p class="text-xs text-gray-400">依据 <code>codex/world-20261215</code> 提交 <code>0c7501089</code>、<code>da83efa91</code>、<code>de58af394</code> 与 <code>docs/CODEX_2026-12-26.md</code>、<code>docs/PROJECT_SCHEDULE.md</code> 整理。三条提交只改文档，无游戏代码变更。</p>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">07:17</span><span><strong class="text-white">恢复回归，第 22 批中止，第 23 批开始</strong>：提交 <code>0c7501089</code>「记录一代回归续测、龙栖岭泉水两种结算及烬堡存档复核」。始源神殿北门复验通过；第 19 批混沌言昭战前档的副本复验击败终敌并看到 END，这两项单列，不计正式轮次。第 22 批前 2 步通过，第 3 步在龙栖岭恢复泉中止：队伍当时无需恢复，旧测试脚本却固定要求扣一顶帐篷，该批不计入全量。隔离测试脚本改为按点按前的实际伤势判定后，两份存档复验通过：无需恢复时帐篷 3 → 3，受损时 HP +137、MP +56，帐篷 3 → 2。07:12:35 第 23 批从空档启动，07:16:58 主线 7/50、专项 0/168，已通过上次停测的烬堡。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">08:04</span><span><strong class="text-white">第 23 批终战失利，定时接续定于 11:00</strong>：提交 <code>da83efa91</code>「记录第23批终战与上海时间11点定时接续安排」。第 23 批主线 48/50，第 49 步混沌言昭战败，07:37:47 队列退出，没有整轮新增。用背包现有装备补齐空槽后的第一次复验仍战败。按排期，12 月 26 日 11:00（上海时间）首次接续，之后每 10 分钟检查一次，11:00 前暂停测试。正式全量回归仍为 3/100，独立连续通关仍为 0/100。未改动游戏代码、难度或玩家存档，未做实窗画面和试听验收。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:18</span><span><strong class="text-white">第 23 批终战四次复验均战败，第 24 批启动</strong>：提交 <code>de58af394</code>「记录第23批终战复验和第24批定时接续」。11:08 首次定时接续，从第 23 批第 48 步同一战前档分别尝试末段集中进攻、转职站前排、调整复活分工和全员忍术，四次都战败，不计入正式轮次。第三阶段本体每次有效行动后恢复 500 HP，主力倒下时伤害不足；集中进攻一轮最低记录到 1036 HP，随后又回升，尚未找到该档的稳定打法。11:18:09 第 24 批空档队列启动，沿用原有判定，未采用失败的复验策略；11:18:39 首步仍在等待另一隔离项目导入结束、释放引擎锁。正式全量回归仍为 3/100，独立新档仍为 0/100。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:30</span><span><strong class="text-white">排期新增：Windows 属性控制器（开发中）</strong>：依据 <code>docs/PROJECT_SCHEDULE.md</code> 本地未提交的新增排期，由 Codex 认领。需求为独立手动启动，持久化多个标签，按单个、指定多个或全体目标配置多项属性，切换即映射，保留备份并用隔离档验证。范围包括 <code>tools/attribute_controller</code>、属性配置与运行桥接，最小接入队伍投影、怪物和物品读取；避开命中、防御公式和山洞场景，不改排期节点。目前尚无对应提交或验收记录。</span></li>
      </ul>
    </section>

    <!-- 12-26 功能提交 -->
    <section class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg space-y-3">
      <h2 class="text-lg font-bold text-white flex items-center gap-2"><span>🪨</span> 12-26 山洞岩壁、轻甲突击与菜单修复</h2>
      <p class="text-xs text-gray-400">依据 <code>antigravity/starlight-academy-20261215</code> 本地提交 <code>d587a9209</code>、<code>2433c93cb</code>、<code>a8d8b10bb</code>、<code>1939e88e5</code> 的代码差异，以及 <code>docs/PROJECT_SCHEDULE.md</code> 未提交的新增排期整理。同步时四条提交尚未推送到远端，提交说明未附验收记录。</p>
      <ul class="space-y-1.5 text-xs sm:text-sm text-gray-300">
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:37</span><span><strong class="text-white">队伍菜单预载修复</strong>：提交 <code>d587a9209</code>「修复队伍菜单预载公会模块时的静态星尘方法调用」。涉及 124 个文件，公会模块发放星尘时改为直接调用静态方法，去掉原先的方法存在判断。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:38</span><span><strong class="text-white">轻甲突击同步当前防具</strong>：提交 <code>2433c93cb</code>「轻甲突击按当前防具同步物防和回避，卸装撤销装备效果」。启用该词条后，受击结算会核对身体、头部、盾牌和饰品四个槽位，按当前装备重算属性。卸下装备会撤销它带来的开场分身或护盾，战中换回不补发，其他来源的护盾不受影响。未启用时仍沿用开战快照。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:38</span><span><strong class="text-white">勇者挑战入口与开关</strong>：提交 <code>a8d8b10bb</code>「修通队伍菜单的勇者挑战入口与轻甲突击开关」。体验中心展开工坊后，条目放进独立滚动区，避免把挑战入口和下方设置挤出窗口；同时处理了面板关闭后仍引用旧控件的问题。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:39</span><span><strong class="text-white">山洞每次入图生成岩壁和明暗</strong>：提交 <code>1939e88e5</code>「山洞每次入图独立生成岩壁和明暗并保留原有通路」。每次进洞随机决定明暗与岩壁位置，暗洞中队长带一圈暖光。入口、宝箱和调查点周围留出空间，会切断通路的岩壁不放置。生成结果不写入存档，洞内也不再叠加室外天空和闪电。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">排期</span><span><strong class="text-white">新增两条支线</strong>：均由 Codex 认领，登记排期时没有对应提交或验收记录，后续进展见 11:52 与 11:57，其中《庚子·一针一线》已被替换。<br />《庚子·一针一线》：接入记忆回廊，以 1900 年北京为背景，内容为虚构的街口寻人、井院传信与重逢；沿用忆纱解锁条件，不推进主线。<br />《空船也点灯》：重开航路后，在卡文渡查簿、辨灯、接人，选择渡口去向并回访；保留既有站点与出口，不改主线。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:46</span><span><strong class="text-white">排期新增：正城与逆城（开发中）</strong>：依据 <code>docs/PROJECT_SCHEDULE.md</code> 本地未提交的新增排期，由 Codex 认领。需求为正城、上下颠倒的逆城，以及双城剧情与 NPC；双城在大陆可变位置出现，仅触发逆城剧情时要求等级 ≥120。双城使用独立场景、数据和交互，沿用原存档，计划用隔离副本与独立存档核验。目前没有对应提交或验收记录。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:47</span><span><strong class="text-white">《庚子·一针一线》说明文档（已被替换，见 11:57）</strong>：依据本地未提交的 <code>docs/GENGZI_MEMORY.md</code>。完成织造城工坊的「忆纱」事件后，从大陆进入记忆回廊，沿十字路向东进入。共前门街口和南城井院两张图，按玩法虚构布置，人物与布信为原创，寻人簿把史实题记与街坊留言分开。进度保存为本周目剧情旗标，旧档从起点开始；布信不占背包，不改变主线、职业、经验或货币。文档列出 5 步试玩与复测流程，未记录复测结果，对应代码也未提交。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:52</span><span><strong class="text-white">卡文渡支线《空船也点灯》已提交</strong>：<code>antigravity/starlight-academy-20261215</code> 本地提交 <code>50b89187f</code>「在卡文渡加入《空船也点灯》支线、两种船期与首航回访」，附 <code>docs/CARWEN_LANTERN.md</code>。重开航路后，在卡文渡找守灯人芦青接取，查渡簿、辨岸灯并排出灯号与船单，再从夜学渡和巡诊渡中选定一条，两者互斥；首航后可领取一顶帐篷。文档记录两种线索顺序、两种船期、错误输入、满包补领和跨进程读档均在隔离副本的无窗口测试中通过；未做从序章自然通关、窗口目视或发行包验收。同步时提交尚未推送到远端。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:55</span><span><strong class="text-white">《空船也点灯》记录的大陆依赖</strong>：<code>docs/CARWEN_LANTERN.md</code> 写明，旧版 <code>world_sparkles.gd</code> 会让大陆初始化中断并报脚本错误，但仍能进村、返程，支线进度保留。换用地图负责人提供的版本后，从卡文渡返回大陆再进村无报错；该版本不在支线提交内，同步时仍是本地未提交改动。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:55</span><span><strong class="text-white">排期新增：架空支线《雪夜回邮》（开发中）</strong>：依据 <code>docs/PROJECT_SCHEDULE.md</code> 本地未提交的新增排期，由 Codex 认领。纯虚构剧情，由失物夜邮的一封家书引出守灯队与铁翼军的雪夜交战和伤员过桥，进度随档。只接入夜邮面板与独立的剧情、战斗数据及显示脚本，避开地图、公共结算和主线。目前没有对应提交或验收记录。</span></li>
        <li class="flex items-start gap-2"><span class="text-cyan-400 font-mono font-bold shrink-0">11:57</span><span><strong class="text-white">《庚子·一针一线》改为架空支线《灯鱼归队》（开发中）</strong>：<code>docs/PROJECT_SCHEDULE.md</code> 本地未提交的排期已替换原支线，题材改为完全架空，原说明文档 <code>docs/GENGZI_MEMORY.md</code> 已移除。新内容为：忆纱的梦里，星梭八国联军派出引路灯鱼，玩家替走散的母子传信，找回第八尾灯鱼；地点改为记忆回廊东侧的浮铃集市和棱泉小院。解锁条件与原返程不变，不推进主线。目前没有对应提交或验收记录。</span></li>
      </ul>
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
