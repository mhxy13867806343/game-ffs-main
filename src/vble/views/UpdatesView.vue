<template>
  <div class="updates-view max-w-6xl mx-auto space-y-8 px-3 sm:px-6 py-4">
    <!-- 顶部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-purple-950/60 border border-blue-500/30 shadow-[0_0_30px_rgba(59,130,246,0.15)] relative overflow-hidden">
      <div class="absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <div class="flex items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">
              CHANGELOG & TIMELINE
            </span>
            <span class="text-xs text-gray-400">项目内容与开发记录</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>🔄</span> 最新更新页面
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            记录游戏底层源码、大地图风土志、神兵装备、城镇 NPC、战斗机制与 Web 前端门户的每一次增量演进与最新成果。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start md:self-auto">
          <n-button
            type="info"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="triggerSimulateUpdate"
          >
            <template #icon><span>⚡</span></template>
            测试更新弹窗
          </n-button>
          <router-link custom to="/vble/v1-progress" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="success" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>📗</span></template>
              一代开发进度纪要
            </n-button>
          </router-link>
          <router-link custom to="/vble/v2" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="primary" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🚀</span></template>
              二代《星海方舟》
            </n-button>
          </router-link>
          <router-link custom to="/vble/roadmap" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" type="warning" size="medium" round secondary class="shadow-md vble-nav-link">
              <template #icon><span>🚀</span></template>
              查看未来功能规划
            </n-button>
          </router-link>
          <router-link custom to="/vble" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              返回首页
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 关键版本统计微视窗 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">门户世界区域</div>
        <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ WORLD_SCENES.length }} 区</div>
        <div class="text-[10px] text-gray-500 mt-0.5">当前世界区域目录</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">门户风土条目</div>
        <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ OFFICIAL_GEOGRAPHY_NOTES.length }} 条</div>
        <div class="text-[10px] text-gray-500 mt-0.5">当前门户收录内容</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">神装与专属神兵</div>
        <div class="text-lg sm:text-xl font-black text-emerald-400 font-mono mt-1 leading-tight">{{ sealedAltarWeaponIds.length }} / {{ rareTailWeaponIds.length }} / {{ protagonistPersonalWeaponIds.length }}</div>
        <div class="text-[10px] text-gray-500 mt-0.5">封印 / 彩尾兑换 / 主角专属（按已收录编号分项计件，不加总）</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">最近更新记录</div>
        <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ updateList[0]?.version || '暂无记录' }}</div>
        <div class="text-[10px] text-gray-500 mt-0.5">{{ updateList[0]?.date || '等待更新' }}</div>
      </div>
    </div>

    <!-- 分类筛选器 (高对比度夜间清晰优化) -->
    <div class="flex items-center gap-2 overflow-x-auto pb-2 scrollbar-none">
      <button
        v-for="cat in updateCategories"
        :key="cat.key"
        type="button"
        class="px-3 py-1.5 rounded-full text-xs font-semibold transition-all cursor-pointer border flex items-center gap-1.5 whitespace-nowrap select-none"
        :class="activeCategory === cat.key
          ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold shadow-[0_0_12px_rgba(6,182,212,0.45)]'
          : 'bg-slate-800 text-gray-200 border-slate-700 hover:(bg-slate-700 text-white border-slate-500)'"
        @click="handleCategoryChange(cat.key)"
      >
        <span>{{ cat.icon }}</span>
        <span>{{ cat.label }}</span>
        <span
          class="text-[10px] font-mono px-1.5 py-0.2 rounded-full font-bold"
          :class="activeCategory === cat.key ? 'bg-cyan-900/30 text-slate-950' : 'bg-slate-900 text-cyan-300 border border-slate-700'"
        >
          {{ getCategoryCount(cat.key) }}
        </span>
      </button>
    </div>

    <!-- 更新记录时间轴 (已接入分页) -->
    <div class="space-y-6">
      <div
        v-for="record in paginatedUpdates"
        :key="record.id"
        class="p-5 sm:p-6 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg hover:border-slate-700 transition-all space-y-4 backdrop-blur-md"
      >
        <!-- 头部元信息 -->
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800/80 pb-3">
          <div class="flex items-center gap-2.5 flex-wrap">
            <span class="text-lg">{{ record.icon }}</span>
            <span class="text-base sm:text-lg font-bold text-white">{{ record.title }}</span>
            <n-tag size="small" :type="record.tagType" round strong>{{ record.version }}</n-tag>
            <span class="px-2 py-0.5 rounded text-[11px] font-mono bg-slate-800 text-gray-300">
              {{ record.categoryName }}
            </span>
          </div>
          <div class="text-xs font-mono text-gray-400 flex items-center gap-2">
            <span>📅 {{ record.date }}</span>
          </div>
        </div>

        <!-- 详细内容说明 -->
        <p class="text-xs sm:text-sm text-gray-300 leading-relaxed">
          {{ record.description }}
        </p>

        <!-- 关键特性要点清单 -->
        <div v-if="record.highlights?.length" class="bg-slate-900/60 rounded-xl p-3 sm:p-4 border border-slate-800/60">
          <div class="text-xs font-bold text-cyan-300 mb-2 flex items-center gap-1.5">
            <span>✨</span> 核心演进要点：
          </div>
          <ul class="space-y-1.5 text-xs text-gray-300">
            <li v-for="(item, idx) in record.highlights" :key="idx" class="flex items-start gap-2">
              <span class="text-cyan-400 font-bold shrink-0">•</span>
              <span>{{ item }}</span>
            </li>
          </ul>
        </div>

        <!-- 底部快捷跳转模块链接 -->
        <div v-if="record.relatedLinks?.length" class="flex flex-wrap items-center gap-2 pt-1 text-xs">
          <span class="text-gray-500">快速验证对应模块：</span>
          <router-link
            v-for="link in record.relatedLinks"
            :key="link.path"
            :to="link.path"
            class="px-2.5 py-1 rounded-lg bg-blue-950/40 text-blue-300 border border-blue-800/50 hover:bg-blue-900/60 hover:text-white transition-colors flex items-center gap-1"
          >
            <span>{{ link.icon }}</span>
            <span>{{ link.label }}</span>
            <span>&rarr;</span>
          </router-link>
        </div>
      </div>

      <!-- Naive UI 精美分页器 (支持移动端自适应) -->
      <div v-if="filteredUpdates.length > pageSize" class="flex justify-center items-center py-5 border-t border-slate-800/80">
        <n-pagination
          v-model:page="currentPage"
          v-model:page-size="pageSize"
          :item-count="filteredUpdates.length"
          :page-sizes="[4, 8, 16]"
          :simple="isMobile"
          show-size-picker
          show-quick-jumper
          @update:page="handlePageChange"
          @update:page-size="handlePageSizeChange"
        >
          <template #prefix="{ itemCount }">
            <span class="text-xs text-gray-300 mr-2 font-medium">共 {{ itemCount }} 条更新记录</span>
          </template>
        </n-pagination>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { WORLD_SCENES, OFFICIAL_GEOGRAPHY_NOTES } from '../config/scenesConfig'
import { sealedAltarWeaponIds, rareTailWeaponIds, protagonistPersonalWeaponIds } from '../config/legendaryWeaponIdsConfig'
import { useMessage } from 'naive-ui'

const message = useMessage()
const activeCategory = ref('all')

const triggerSimulateUpdate = () => {
  if (typeof window !== 'undefined' && (window as unknown as { __simulateVersionUpdate?: () => void }).__simulateVersionUpdate) {
    ;(window as unknown as { __simulateVersionUpdate: () => void }).__simulateVersionUpdate()
  } else {
    message.info('版本监听器正在后台待命，当前已是最新环境')
  }
}

const updateCategories = [
  { key: 'all', label: '全部动态', icon: '📋' },
  { key: 'system', label: '架构演进', icon: '⚡' },
  { key: 'maps', label: '地貌与风土', icon: '🗺️' },
  { key: 'equipment', label: '神装与数值', icon: '⚔️' },
  { key: 'npc', label: 'NPC与室内', icon: '🏛️' },
  { key: 'ui', label: '交互与动效', icon: '✨' }
]

interface UpdateRecord {
  id: string
  version: string
  date: string
  title: string
  category: 'maps' | 'equipment' | 'npc' | 'ui' | 'system'
  categoryName: string
  icon: string
  tagType: 'success' | 'warning' | 'info' | 'error' | 'default'
  description: string
  highlights?: string[]
  relatedLinks?: { label: string; path: string; icon: string }[]
}

const updateList: UpdateRecord[] = [
  {
    id: 'up-game-v1-jan02-2305-practice-focus',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 23:08：手札练习首次 Tab 进入操作区，桌面提交音效与皮肤清理',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 23:04:51（上海时间）的提交 d60486f7f「让键鼠打开手札练习后的首次 Tab 进入操作区」整理。文档该节标题为 23:05。此前 23:02 的禁用按钮导航已写入进度页和源文档。桌面 antigravity/starlight-academy-20261215 随后在 23:08:45 提交 a7a364c62，并更新了排期。',
    highlights: [
      '23:05 提交 d60486f7f（23:04:51）：复现接字巷按 B 进入后首次 Tab 落到地图导航。现在从练习区开始导航，保留船坞默认提议和三处画板的原始焦点。文档记录无头和 Metal 480×520 验证 18 处练习经 B 键和鼠标两种入口共 36 次首次 Tab，双向循环、确认键与三地试炼 9/9 均通过。下一步写明核对 18 处独立练习各自的成功条件，解决跨地点查看时分不清本次已练完哪些地点的问题。只在手札进程内标记，不写存档。',
      '桌面分支 antigravity/starlight-academy-20261215 在 23:08:45 提交 a7a364c62「feat(gen1): complete 2027-01-02 audio/skin/reduce_flash polish, fix necropolis P0 parse error, eliminate 100+ signal leaks, and add readiness gate」。相对 cab28a514 共 182 个文件，1648 行新增、53 行删除，其中 28 个是新增的战斗或魔法 MP3 .import，并新增 tools/audit_gen1_readiness.py。docs/PROJECT_SCHEDULE.md 把原先 Batch 1–32 的排期行改为 Batch 1–43，写明 23:07 按用户指令停止，并提交推送至阿里云 Codeup origin，未推 Gitee。提交之后仍有 json/equipment/equipment.json 与 json/item/item.json 未提交，只是部分行首空格改成制表符，解析后语义相同。随后核对时工作区还有未跟踪的 Godot .uid 2081 个和 .import 1305 个。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2255-chapter-focus',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 23:02：回访返回保留路线位置，章节目录确认键跟随焦点，桌面未提交改动增至 154 项',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 23:02:19（上海时间）的提交 fd550d5b8「让独立手札键盘导航跳过禁用按钮并验证十八处练习」整理。此前还有 23:00:06 的 e7fed396e「区分三处练习的画板与按钮确认并恢复右键标记焦点」。此前还有 22:55:41 的 975a0af43「让章节目录的确认键响应当前焦点按钮」。此前还有 22:53:03 的 9221561a4「保留独立手札回访与练习返回时的路线页和点位焦点」。22:44 至 22:49 的支线进场方位、章节目录与翻章已写入进度页和源文档。桌面 antigravity/starlight-academy-20261215 的 HEAD 仍为 cab28a514，已跟踪未提交改动为 153 个文件，加上未跟踪的 tools/audit_gen1_readiness.py 合计 154 项。',
    highlights: [
      '22:53 提交 9221561a4（22:53:03）：复现接字巷从入口页查看回访后退回点位页。区分焦点恢复与主动选点，章节、回访和练习返回时保留原路线页、按钮文字和点位。主动点击或按数字键仍可查看该点。文档记录无头与 Metal 480×520 通过 21 地回访、18 处练习各三页共 117 次键盘返回，另测接字巷鼠标往返与再次点击原点位。章节目录和三地试炼 9/9 通过。',
      '22:55 提交 975a0af43（22:55:41）：复现 Shift+Tab 移到下一章后按回车误跳地点。移除目录对回车和空格的统一拦截，改由当前焦点按钮响应，保留方向键选行与翻章快捷键。文档记录无头与 Metal 480×520 通过完整按下和松开事件，覆盖 Shift+Tab 翻章、Tab 后空格返回地图、回车返回试炼与选中地点。原有章节跳转、三地试炼 9/9 通过。下一步写明检查拓叶庭、收露台、叠蜡间在操作按钮获得焦点后，确认键会否误触刻墨、发射或试合。',
      '23:00 提交 e7fed396e（23:00:06）：复现聚焦试印后回车误刻墨。拓叶庭、收露台和叠蜡间的回车、空格现按当前焦点确认，方向键与 E 可切回画板。拓叶庭还会跳过禁用的撤回按钮，右键打叉后恢复画板焦点。文档记录无头和 Metal 480×520 验证 Tab 选择试印、减力、折上边及按键松开，右键标记和原画板操作均通过，三地试炼 9/9。下一步写明核对独立手札其余练习中禁用控件的 Tab 焦点。',
      '23:02 提交 fd550d5b8（23:02:19）：复现补伞院无记录时 Tab 仍会选中取下。按 Tab 或 Shift+Tab 时跳过连续禁用按钮，撤回或重置后按当前可用状态导航。文档记录无头和 Metal 480×520 通过全部 18 处练习的可见按钮双向循环、分伞撤回前后顺序、章节目录确认与三地试炼 9/9。下一步写明核对刚进入练习时首个 Tab 是否能直接到达练习操作区。',
      '桌面分支仍停在 cab28a514。相对此前 151 个已跟踪未提交文件，新增 gdscripts/core/ui/classic_window.gd（22:53:17）：非中性样式的上下渐变色和银边改为通过皮肤系统读取 BG_PANEL_SELECTED、BG_PANEL_DARK 与 BORDER_GOLD，并保留原来的默认色。随后 22:58:48 又修改 gdscripts/scene/ui/mainMenu/main_menu_panels.gd：退出确认卡片的底色和描边改为通过皮肤系统读取 BG_PANEL_DARK 与 BORDER_GOLD，并保留原来的默认色。已跟踪未提交改动为 153 个文件，另有未跟踪的 tools/audit_gen1_readiness.py，合计 154 项。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2226-print-practice',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 22:38：拓叶庭至接字巷练习，桌面排期改记 Batch 1–32，未提交改动增至 151 个文件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 22:38:17（上海时间）的提交 0729d7b1「在独立手札加入接字巷双路线练习和七处回访」整理。此前还有 22:35:27 的 8ed4549e「在独立手札加入叠蜡间试折与错折展开检查」。此前还有 22:23:08 的 f34bedf31、22:26:21 的 38d14d7b、22:29:01 的 4012f804 与 22:31:58 的 72d628c5。同时记录桌面 antigravity/starlight-academy-20261215 截至 22:40 尚未提交的 151 个已跟踪文件，以及 22:34:56 修订的 docs/PROJECT_SCHEDULE.md。',
    highlights: [
      '22:23 提交 f34bedf31（22:23:08）：四季地图选拓叶庭按 B，方向键选格，E 或左键刻墨，6 或右键打叉，7 试印，Z 撤回。复用正式画板，独立副本将 JSON 墨段数字转为整数，避免误判。四季五处均可练习。新增 tools/exploration_0102/print_practice.gd。文档记录无头和 Metal 480×520 验证空行、行对列错、撤回还原光标与叉号、25 格成图、成功锁定和重置，核对红叶截图，三地试炼 9/9。下一步写明核对《林间四事》的收露台、藏栎坡、叠蜡间和接字巷入口、接取与回访数据。',
      '22:26 提交 38d14d7b（22:26:21）：新增林间分组，开放收露台、藏栎坡、叠蜡间、接字巷的点位、路线和结局预览。按正式 GATE 与 pages 标记接取，叠蜡间只有弥蜡的 start 有接取选项，和说明文档不同。接字巷八个点位支持 1–8，窄按钮避免木轮铺和灯架重叠。文档记录无头和 Metal 480×520 验证五组 21 地、27 个接取点、90 个点位、63 页路线、42 条结局、138 段回访及三地试炼 9/9，并核对四张新地图截图。下一步写明核对收露台弹叶架的风向、角度和浇花判定，加入独立练习。',
      '22:29 提交 4012f804（22:29:01）：林间地图选收露台按 B，左右调力、上下调角，E 弹出，R 重来。复用正式弹叶架、三张花图和风势配置。飞行中锁定参数，离场或重来取消在途露珠。新增 tools/exploration_0102/dew_practice.gd。文档记录无头和 Metal 480×520 验证近远偏差、三种风势命中、飞行锁定、跨帧落地和取消，核对顺风飞行截图，三地试炼 9/9。下一步写明核对藏栎坡五窝木槽的播种方向、入仓和重试规则。',
      '22:32 提交 72d628c5（22:31:58）：林间地图选藏栎坡按 B，点木窝或按 1–5 向右播果，Z 撤回整手，R 重来。复用正式播棋盘，标明窝号、颗数、上次取空与过满的木窝。新增 tools/exploration_0102/acorn_practice.gd。文档记录无头和 Metal 480×520 验证颗数不符不记手、第五窝过满、撤回还原仓数和上次标记、十一手入仓与重置，核对过满截图，三地试炼 9/9。下一步写明核对叠蜡间样板、试折方向及撤回判定。',
      '22:35 提交 8ed4549e（22:35:27）：林间地图选叠蜡间按 B，方向键或点击选外边往里折，Z 展开，E 试合，R 重来。沿用正式折布规则，练习副本将蜡点转为整数，避免小数挤出圆点。新增 tools/exploration_0102/fold_practice.gd。文档记录无头和 Metal 480×520 验证横纵禁折、尺寸相同但点数不符、展开纠错、六折试合与重置。复核四格整数样板截图，三地试炼 9/9。下一步写明核对接字巷两条接字路径和中途换路条件。',
      '22:38 提交 0729d7b1（22:38:17）：林间地图选接字巷按 B，按 1–7 或点选人物与招牌，E 确认，R 重来。沿用正式事件页，展示接词记录，途中可找雨禾换路。两条路线均能选两种结局并查看七处回访。新增 tools/exploration_0102/word_practice.gd。文档记录无头与 Metal 480×520 验证提前到灯架、四处换路、四种路线与结局组合、七处回访和重置。核对起始、接到灯、花灯回访截图。三地试炼 9/9。文档写明五份 wayside 数据合计 21 处已覆盖，下一步核对全表的入口、返程及接取提示与源数据是否一致。',
      '桌面分支仍停在 cab28a514，已跟踪的未提交改动增至 151 个文件（972 行新增、48 行删除），另有未跟踪的 tools/audit_gen1_readiness.py。相对此前记录的 92 个文件，22:22:52 新增 airship_autopilot.gd、ash_roster_field.gd、bounty_tracking_hud.gd、cave_overview_page.gd、chapter_tablet.gd、clockwork_exchange.gd、clockwork_field.gd、dragon_herb_field.gd、fulmination_sites.gd、karnak_coast_connections_view.gd、lix_wayfinder.gd、lost_necklace_encounter.gd、northern_route_query_view.gd、oasis_spring_field.gd、old_knight_sword_field.gd、outer_sea_beacons.gd、resident_source_registry.gd 与 sea_bounty_field.gd；22:25:55 又新增 sq10_ancient_terminal_service.gd、tavern_ale_field.gd、tavern_ale_order.gd、tavern_bounty_a_board.gd、tavern_bounty_a_field.gd、tavern_bounty_b_board.gd、tavern_bounty_b_field.gd、tavern_bounty_board.gd、tavern_bounty_c_board.gd、tavern_bounty_c_field.gd、tavern_bounty_capacity_view.gd、tavern_bounty_field.gd、tavern_bounty_s_board.gd、tavern_bounty_s_field.gd、tavern_bounty_selector.gd、tavern_buzz_effect.gd、tavern_drink_selector.gd、tavern_monster_intel_browser.gd、tavern_stout_order.gd、tavern_vintage_order.gd、temple_manuscript_field.gd 与 wreck_shoal_sites.gd；22:28:52 又新增 equipment_preset_compare.gd、equipment_preset_panel.gd、puzzle_history_page.gd、rift_supply_budget.gd、shop_menu.gd 与 shop_page.gd；22:32:00 又新增 forgotten_archive.gd、forgotten_garden.gd、forgotten_harbor.gd、forgotten_mirror_slice.gd、forgotten_old_town.gd、forgotten_outer_gate.gd、istory_grove_weather.gd、story_map_scene.gd、equipment_page.gd、item_page.gd 与 party_menu.gd；22:32:42 又新增 twilight_environment.gd。这些脚本在退出时断开已连接的剧情、背包、金币或模式信号。twilight_environment.gd 把原先的局部刷新回调保存下来，退出时再断开。22:38:02 又新增 gdscripts/systems/sq10_ancient_seal_service.gd，在结束会话时断开剧情、模式和退出信号。这些改动尚未提交。22:34:56 桌面修订了未提交的 docs/PROJECT_SCHEDULE.md：2027-01-02 Antigravity 批量开发一行由 Batch 1–11 改为 Batch 1–32，并补记商店、亡灵之城、见闻面板音效，以及 story_map_scene、party_menu 等信号清理和 tools/audit_gen1_readiness.py。该文件校验和由 284e1b2a95582b8d7d3ccce63635fdaa0f58bf34330a9133615ba31faaac70c1 变为 a27e0cc7ebe46453c0fa9f5100ba94e6d205de5f931e374de370aba96f1be35f。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2217-seed-practice',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 22:20：四季见闻手札分组，听风棚至秤心铺练习，桌面未提交改动增至 92 个文件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 22:19:57（上海时间）的提交 f8cbd1b1e「在独立手札加入秤心铺称糖练习并验证六种封包」整理。此前还有 22:07:42 的 ebe45aaee、22:12:04 的 a986b26aa、22:14:02 的 55007da25 与 22:17:08 的 3abf23286。同时记录桌面 antigravity/starlight-academy-20261215 截至 22:20 尚未提交的 92 个已跟踪文件。',
    highlights: [
      '22:08 提交 ebe45aaee（22:07:42）：独立手札新增四季见闻的听风棚、斜舱坪、种灯坡、秤心铺、拓叶庭。地图上排选工坊、街巷、见闻、四季，下排选地点。左右方括号仍跨组循环。新增五地目前只开放查询和回访预览。文档记录无头与 Metal 480×520 通过四组 17 地、22 个接取点、70 个点位、51 页路线、34 个结局、106 段回访及原有练习。',
      '22:12 提交 a986b26aa（22:12:04）：四季地图选听风棚按 B 练习，按 1、2 或点击约定两种手势，起飞出错回蒲扣处核对，回巢出错重新试飞。R 重置，沿用正式对白与肖像，独立运行。文档记录无头和 Metal 480×520 检查通过两套约定、两类纠错、两个结局与重置。三地试炼 9/9。',
      '22:14 提交 55007da25（22:14:02）：四季地图选斜舱坪按 B，用方向键或点击推车，Z 撤回，R 重置。复用正式滑轨盘与车图，提前到站显示缺少的铁钉数，收齐后停在双框才完成练习。文档记录无头和 Metal 480×520 通过撞墙不计步、空车靠岸、撤回还钉、九步交车和重置。三地试炼 9/9。',
      '22:17 提交 3abf23286（22:17:08）：四季地图选种灯坡按 B，方向键或点击移动青点，R 重来。按正式配置模拟三段风轨、缩圈和落地判定，漏接在原处重试。练习用独立脚点，不连接剧情旗与存档。文档记录无头与 Metal 480×520 验证 74 单位边界成功、75 单位漏接、原地重试、键鼠移动、三次定时落地和重置。三地试炼 9/9。下一步写明核对秤心铺配重规则。',
      '22:20 提交 f8cbd1b1e（22:19:57）：四季地图选秤心铺按 B，点击或按 1–6 轮换左右盘和桌面，7 称量。复用正式天平，保留两张秤单，证据唯一时才能选包。R 重新随机封包，不能撤销已记下的称量。文档记录无头和 Metal 480×520 逐一验证六个铜模位置、空秤不记单、证据不足、误选锁定、重新封包与鼠标点击。三地试炼 9/9。下一步写明核对拓叶庭。',
      '桌面分支仍停在 cab28a514，已跟踪的未提交改动增至 92 个文件（781 行新增、45 行删除），另有未跟踪的 tools/audit_gen1_readiness.py。相对此前记录的 81 个文件，新增 earth_altar_visit.gd、isle_shrine_route.gd，以及 capital_sw_gate_visit.gd、capo_fisher_visit.gd、ember_spire_visit.gd、factory_west_gate_visit.gd、fuga_stage_visit.gd、gardenia_visit.gd、liene_gate_visit.gd，以及 22:19:49 的 deist_village_route.gd 与 tide_lamp_route.gd。这些脚本在退出时断开已连接的剧情、背包、模式、切图失败和场景切换信号。此前 81 个文件中的 fusion_awakening_flash.gd 在减少闪烁开启时跳过合体觉醒闪光；battle_result.gd、battle_scene.gd、forgotten_epilogue.gd 与 wildway_hunt.gd 在退出时断开视口尺寸信号。这些改动尚未提交。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2159-spotlight-practice',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 22:05：补伞院、影偶台、涌泉坳与轮休室练习，桌面未提交改动仍为 76 个文件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 22:04:48（上海时间）的提交 f60d2ab1a「加入轮休室取筹练习与双方记录并验证39条终局路径」整理。此前还有 21:55:51 的 e21ccaa7e 与 21:59:03 的 bfadae214。同时记录桌面 antigravity/starlight-academy-20261215 截至核对时尚未提交的 76 个文件。',
    highlights: [
      '21:56 提交 e21ccaa7e（21:55:51）：补伞院地图按 B 练习分伞。显示纸檐、葵帽的两份记录和四张领伞条。按 1–4 或点原图挑伞，E 核对，Z 从末尾取下，R 重来。用正式 wayside_games.gd 的 mismatch 和 undo，首个错配的条子与伞同时标亮，不触发剧情。文档记录按两份记录独立核对 24 种排列，只有一种完全正确。无头及 Metal 480×520 通过首次错配、重复挂伞、提前核对、鼠标撤回和完成锁定。十二地与九关回归通过。',
      '21:59 提交 bfadae214（21:59:03）：影偶台地图按 B 打开走灯练习。1 / E 定影，2 切连续与逐格，3 前进，R 重来。使用原小鼠、纸狗贴图和正式 tick / advance_lamp；照空保留已演幕次，末幕停灯，不接正式剧情。文档记录无头与 Metal 480×520 验证三幕 0.46 / 0.37 / 0.31 秒间隔、折返、手动暂停、落空、末幕锁定、重来、大帧只进一格。实测真实帧自动走灯，返回地图后 0.55 秒灯位不变。十二地及九关回归通过。',
      '22:02 提交 e5562ce64（22:02:04）：涌泉坳按 B 进入推石练习，使用正式棋面与 walk、covered、undo。方向键或按钮移动，Z 退一步，R 重来。区分岩壁与连推阻挡，涉水、压稳分别标记，完成仍可撤回。文档记录无头与 Metal 480×520 通过墙面阻挡、禁止连推、石头移开后涉水与恢复泉眼、双泉覆盖、完成锁定与撤回。键鼠混合走通 11 步再逐步还原初始棋面。十二地及九关回归通过。',
      '22:05 提交 f60d2ab1a（22:04:48）：轮休室按 B 练习取筹。数字 1–4 或点按钮取左一、左二、右一、右二；R 重新交班。直接复用正式 take 和 remaining。文档记录从左四右五独立枚举铜勺策略下的 39 条终局路径，3 条玩家胜、36 条负。无头和 Metal 480×520 对照验证通过。文档写明四处街巷练习已覆盖。桌面 22:05:03 另有未跟踪文件 tools/audit_gen1_readiness.py，说明为一键静态门禁，尚未提交，也没有附带运行结果。',
      '桌面分支仍停在 cab28a514，工作区有 76 个尚未提交的改动文件（621 行新增、44 行删除）。相对已记录的 69 个文件，新增 map_pin_editor.gd、memorist_allocation_page.gd、fat_chocobo_vault_page.gd、achievement_shelf.gd、travel_journal_settings.gd、settings_frame_rate.gd 与 wild_journal.gd。settings_frame_rate.gd 在退出时断开帧率范围变化信号。wild_journal.gd 在五境辨影答对时播放增益音效，答错时播放不可用音效，练习完成时播放升级音效。地图标记在追踪、删除或改标记时补确认、取消或存档点音效；记忆点分配在重置时播放取消音效、应用时播放增益音效；陆行鸟仓库在库存变化或容量不足时播放不可用音效，存取成功时播放存档点音效；成就架切换时播放菜单点击音效；旅途手记在魔法快捷格绑定变化时播放存档点音效，加入补货目标时播放菜单确认音效。这些改动尚未提交。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2149-frame-practice',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:53：西风围场加入赶驹练习，桌面未提交改动增至 69 个文件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:52:58（上海时间）的提交 531984106「在独立手札加入西风围场赶驹练习并验证围栏和进圈判定」整理。此前还有 21:43 的 ac15121ea、21:46 的 05728a680 与 21:49 的 ece3c0eef。同时记录桌面 antigravity/starlight-academy-20261215 截至核对时尚未提交的 69 个文件。',
    highlights: [
      '21:44 提交 ac15121ea（21:43:51）：补翼棚地图按 B 打开缝补练习。原样复制正式 wayside_board.gd、wayside_folio.gd 到临时项目，用同一画布、针孔与判定。1–6 或点击穿针，Z 退针，R 重来，B / Esc 回地图。文档记录无头及 Metal 480×520 验证针孔命中、死端、撤回与重来。未修改正式脚本。',
      '21:46 提交 05728a680：存色室地图按 B 进入比色练习，点击或 1–4 换片，5 / E 比色，R 重来。使用正式画册的判定和记录，临时项目直接读取四张原始 PNG，配上形状与颜色名称，保留最近四次结果。不写正式存档。文档记录独立按形状数量交集校验 256 种排列。无头及 Metal 480×520 回归通过。正式脚本与图片均未改动。',
      '21:49 提交 ece3c0eef：芦影汀按 B 打开取景练习。正式画册与原有猫、兔、狗、木桩 PNG 在临时项目中显示，方向键或按钮平移，5 变焦，6 / E 落笔，R 重来。画面等比缩放，判定沿用原尺寸。练习完成不触发剧情。文档记录无头和 Metal 480×520 验证三档四向停边、木桩相切与侵入一个像素、猫脸和兔脸边缘、键鼠混合落笔、完成锁定与重置。十二地及九关回归通过。',
      '21:53 提交 531984106（21:52:58）：西风围场按 B 练习赶驹。方向键或点击草地移动，R 重来，B / Esc 退出。沿用原翼驹 PNG、距离、速度、围栏与东圈判定。练习独立模拟，青点代表玩家，练习步速自定为 168，进圈不写档。文档记录无头和 Metal 480×520 验证赶驹、进圈与复位。十二地与九关回归通过。未验证正式地图的队长移动。文档写明五处见闻练习已覆盖。',
      '桌面分支仍停在 cab28a514，工作区有 69 个尚未提交的改动文件（590 行新增、43 行删除）。相对已记录的 61 个文件，新增 carwen_lantern_panel.gd、necropolis_remedies.gd、necropolis_riddle.gd、fengdu_panel.gd、surgate_voice_case.gd、wayside_journeys_panel.gd、wayside_stories_panel.gd 与 wayside_workshop_panel.gd，为灯笼、亡灵用药、谜题、酆都问答、声纹案件和路边见闻补了确认、不可用、升级、增益、存档点或首领登场音效。这些改动尚未提交。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2131-wayside-query',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:31：独立手札补齐四处街巷支线查询，桌面排期新增批量开发记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:31:58（上海时间）的提交 4672a1899「在独立手札接入四处街巷支线的路线与回访查询」整理。该提交接在已记录的 97af9e699 之后。同时记录桌面 docs/PROJECT_SCHEDULE.md 在 21:32 新增的未提交排期行。',
    highlights: [
      '独立手札的 M 地图补齐补伞院、影偶台、涌泉坳、轮休室。按各自原地图 GATE、坐标和事件表显示入口、交谈与收尾顺序、返程，按 decision 目标区分两种回访。四处仅供查询，保留原三地九关。',
      '文档记录核对四处实际脚本与 docs/WAYSIDE_STORIES.md；无头和 Metal 480×520 通过七地 28 点位命中及不重叠、21 页路线、14 个结局、42 段回访与原九关回归。逐张检查新增四图。未走正式游戏。',
      '桌面 docs/PROJECT_SCHEDULE.md 新增一行「一 · 批量开发（01-02～01-04 视听接入与 01-05～01-08 功能收口）」，负责人为 Antigravity。该行写明 Batch 1–11 每 3 分钟定时推进至 00:00，并记录视听、循环、信号清理和存档诊断探针。验收栏写明相关审计与无头编译验证已通过，待真机窗口试听与后续定时收尾。该行尚未提交。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2128-visit-scroll',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:28：回访预览支持长文滚动，桌面补工作台音效与探索音频诊断',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:28:31（上海时间）的提交 97af9e699「让回访预览支持长文滚动并隔离缺失的分支内容」整理。该提交接在已记录的 7e4e184cc 之后。同时记录桌面 antigravity/starlight-academy-20261215 在 21:29 的未提交改动。',
    highlights: [
      '可选回访提示或对白缺失时仅标注缺段，缺选项名显示分支编号。超长标题在正文完整展示，正文支持滚轮、Page Up / Down、Home / End。切换分支回到顶部，底部按钮固定。',
      '文档记录用内存副本模拟缺项、24 行标题和 900 字正文。无头和 Metal 480×520 窗口通过，检查末段完整显示、切换复位、另一分支可读及九关回归。正式数据未修改。下一步写明对照 docs/WAYSIDE_STORIES.md 与实际地图，核对补伞院、影偶台、涌泉坳、轮休室在独立手札的路线查询缺口。',
      '桌面目录 HEAD 仍是 cab28a514，21:29 核对时有 57 个尚未提交的改动文件（515 行新增、40 行删除）。21:29 又改了 field_workbench.gd 与 save_diagnostics_panel.gd：工作台在制作条件变化、制作成功和切换配方固定时补音效，退出时断开库存变化信号；存档诊断面板增加探索音频覆盖检查。这些改动尚未提交，也没有附带验证记录。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2122-map-and-desktop-audio',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:25：三地试炼补回访预览，桌面继续调整音效循环与皮肤色',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:16 至 21:22（上海时间）的提交，以及桌面目录 antigravity/starlight-academy-20261215 此后尚未提交的改动整理。21:16 为 e40af5fdf「在潮田练习提交后预览相邻两畦水量并验证全部分水组合」，21:19 为 8102747c3「按两旗距离修正雪尺坪方向提示并逐格验证读数」，21:22 为 da94734d5「允许在首关独立查阅三地现场方位和往返路线」，21:25 为 7e4e184cc「为独立方位图增加按需开启的六条支线回访预览」。四者接在已记录的 c3bd599bc 之后。',
    highlights: [
      '21:16 提交 e40af5fdf 新增 tools/exploration_0102/water_hint.gd 与 water_check.gd。潮田未达标提交后显示第一处偏差、对应闸门、下一拨两畦的实际水量变化。满闸会提示该闸下次全给右畦。用试算副本预览，不自动操作，拨闸或撤回后旧提示清除。文档记录三关共 192 个分水局面逐个检查，按提示均能在 9 拨以内达标，预览与实际拨闸一致，原试算和撤回记录保留。无头和 Metal 480×520 窗口回归通过，检查满闸画面和提交按钮位置。',
      '21:19 提交 8102747c3 新增 tools/exploration_0102/survey_check.gd。旧雪尺坪提示只看西旗，三关候选方向中有 12 个越界、28 个使目标更远。现按两旗距离差与和选一步，提交未命中才提示方向和下一格的两旗读数。文档记录以出题格为独立参照，从 75 个起点按界面文字用方向键共走 240 步。每步均为相邻格，到目标距离减一，实际读数与预报一致。九关无头与 Metal 窗口均通过。可用 tools/exploration_0102/run.sh --check-window 直接复现 480×520 窗口回归。',
      '21:22 提交 da94734d5 更新 docs/EXPLORATION_0102.md、challenge.gd 与 site_map.gd。从首关按 M 即可查阅全部三地，点地点标签或按左右方括号切换，H 查看所选地点的入口、现场与返程，再按一次回到点位。切换只替换地图，关卡及复练权限保持原样。文档记录无头与 Metal 480×520 通过首关查三地、九页路线、首尾循环、鼠标返回点位、焦点与关卡恢复、九关回归，并检查潮田入口画面，中文和按钮完整。下一步写明核对地图查询与现场文案的一致性。',
      '桌面目录 HEAD 仍是 cab28a514，21:26 核对时有 56 个尚未提交的改动文件（496 行新增、40 行删除）。21:17 之后 audio_manager.gd 为 mix_、fusion_、tech_、blue_ 前缀分别分发炼金调合、合体技、职业特技和青魔法音效；battle_scene_actions.gd 在合体领悟时播放升级音效，并在炼金调合成功时播放 bubble_replenish.mp3；21:20 mini_bgm_capsule.gd 复制独立音频副本，对 MP3 或 Ogg 启用循环，播放音量由 -2.0 改为 -7.0。21:23 又改了 academy_ui_theme.gd、soundtrack_jukebox_panel.gd、qol_v1_fireworks_festival_panel.gd 和 qol_v1_soundtrack_mood_panel.gd，播放前复制独立音频副本，并对 MP3 或 Ogg 启用循环。21:26 又改了 abyss_trade_style.gd，金色描边、正文色和默认面板底色、边框色改为读取皮肤色。这些改动尚未提交，也没有附带验证记录。21:25 提交 7e4e184cc 更新 docs/EXPLORATION_0102.md、challenge.gd 与 site_map.gd。地图按 V 打开结局预览，按 1 或 2 查看对应的回访提示、两位人物及操作台变化。Esc / V 回地图，切换地点自动隐藏，M 返回练习。文档写明未调用剧情或存档系统。无头与 Metal 小窗口覆盖六条分支、18 段内容、关闭隐藏和九关回归。未在正式游戏选择结局。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2113-kiln-undo-hint',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:13：灰釉窑练习提示最少撤回步数，桌面继续补退出时的信号断开',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:13:20（上海时间）的提交 c3bd599bc「为灰釉窑练习计算最少撤回步数并覆盖全部合法调火序列」整理。该提交接在已记录的 6f75b2307 之后。',
    highlights: [
      '灰釉窑在无法同时满足收火与累计受热时立即提示最少撤回步数。只在副本上用正式规则试算，允许继续操作；恢复可行后清除提示。越界和满轮达标分别提示。',
      '文档记录独立枚举每关 243 种五步组合，三关分别有 2、1、2 种解。Godot 对照检查共 333 条合法操作序列（含每关空序列），检查最少撤回步数和原试算未变。无头与 Metal 480×520 通过三关越界、死局、提前提交、撤回恢复、满轮及九关回归。',
      '这次提交新增 tools/exploration_0102/kiln_check.gd，并更新 docs/EXPLORATION_0102.md、challenge.gd 与 run.sh。下一步写明检查潮田相邻水闸的联动提示。',
      '桌面目录在已记录的未提交改动之外，又有多个界面脚本在退出时断开信号，包括 ash_rebuilding_panel.gd、abyss_trade_panel.gd、mognet_notice.gd、dragon_oath.gd、ending_page.gd、lufenia_archive_order.gd、mysidia_course_budget.gd、bounty_reward_preview.gd、field_workbench.gd、task_page.gd、roster_picker.gd、pilgrim_supply_plan.gd 和 queen_revival.gd。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2107-exploration-return-guide',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:10：三地试炼补全现场与返程指引，并增加现场方位图',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 codex/exploration-20270102 在 2027-01-02 21:07 至 21:10（上海时间）的提交整理。21:07 为 852637a49「补全三地试炼现场与返程指引并验证翻页保留试算」，21:10 为 6f75b2307「为三地试炼增加可切换的现场方位图和点位查询」。二者接在已记录的 4386517da 之后。',
    highlights: [
      'H 或按钮依次切换入口、现场、返程和操作。现场按委托人、搭档、操作台、回访排列。返程区分支线南口、原地点落脚点与返回大陆的位置。',
      '文档记录无头及 Metal 480×520 窗口均在三类试算中途翻页，检查读数与历史不变后继续完成。九关及三类复练通过。',
      '临时副本模拟支线错配、缺失 WORLD_RETURN、坐标非数字，三项均报出对应地图并以 1 退出，无脚本异常。文档写明未改正式地图或走正式游戏路线。下一步是增加可切换的现场方位图。',
      '21:10 提交 6f75b2307 新增 tools/exploration_0102/site_map.gd。M 或「地图」查看三地现场方位。按 1–4 或点击查看委托人、搭档、操作台、南口的名称、位置与用途。M、Esc 或返回按钮关闭，恢复原焦点和试算。按坐标等比缩放，示意图不代表通行路径。文档记录 Godot 无头和 480×520 Metal 窗口通过三图 12 个点位、键鼠开关、试算隔离及九关回归，并逐张核对三图渲染，名称与按钮无重叠。只改独立工具。21:07 提交改了 docs/EXPLORATION_0102.md 和 tools/exploration_0102/challenge.gd。桌面目录随后又出现未提交改动：gdscripts/scene/world/ 下 23 个脚本在退出或退役时断开已连接的信号。其中 north_cave_visit.gd 与 wind_altar_visit.gd 断开剧情、背包、模式、加载失败和场景切换信号；oni_orochi_overworld_visual.gd 的王座节点断开 story_changed；tavern_vintage_intel.gd 在退役时改为调用 _retire()，并断开剧情、模式和场景切换信号；hunter_crystal_hunt.gd 断开视口尺寸信号；village_treasure_hint.gd 断开剧情和模式信号；其余多为退出时断开 StoryManager.story_changed。configs/ 与 player_manual.json 无变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-jan02-2101-exploration-trial',
    version: 'game-2027-01-02',
    date: '2027-01-02',
    title: '一代 01-02 21:04：独立三地探索试炼推进到 4386517da，桌面另有未提交的音效与皮肤改动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据本地分支 codex/exploration-20270102 在 2027-01-02 20:55 至 21:04（上海时间）的 4 个提交，以及桌面目录 antigravity/starlight-academy-20261215 当时尚未提交的改动整理。该分支从已同步的 cab28a514 拉出，尖端为 4386517da「在三地试炼中显示主线条件和入口并同步键鼠焦点」。',
    highlights: [
      '20:55 提交 3f8f5d521「新增独立三地探索试炼与九关回归检查」：新增 docs/EXPLORATION_0102.md、tools/exploration_0102/challenge.gd 与 tools/exploration_0102/run.sh，并在 docs/PROJECT_SCHEDULE.md 增加一行。雪尺坪、灰釉窑、潮田各三关，从可行操作生成新目标，用正式规则判定。练习不读取存档，不发放正式奖励，正式游戏没有新增入口。文档记录 run.sh --check 在 Godot 4.6.3 无头通过九关、九次误提交、六次撤回、九次重试和最终结算，当时尚未窗口验收。',
      '20:58 提交 10d14c433「支持三地试炼键盘解题、通关复练和小窗口布局检查」：方向键选雪格，1–3 调火或拨闸，E 提交，Z 撤回，R 重试。九关完成后可点数字或用 Shift 加 1–9 复练。文档记录无头输入回归通过，面板尺寸在 480×520 内，尚未验收实际窗口和中文字体。',
      '21:01 提交 2873a5aa1：三类试炼采用蓝底金色标题和等宽操作区，选到旗位时保留旗名；未解题提交时按实际距离、轮数、收火、累计受热或缺水量反馈。文档记录 Godot 4.6.3 默认 Metal 窗口 480×520 复核第 1、5、9 关选关状态下的失败画面，中文与按钮完整；无头九关及三类复练通过。实窗为脚本驱动，尚未验证鼠标真实坐标命中。',
      '桌面工作区仍停在 cab28a514，但有未提交修改：docs/PROJECT_SCHEDULE.md 已含上述 2027-01-02 排期行；gdscripts/scene/ui/cave_station_panel.gd 接入皮肤配色、打开时淡入，并在按钮确认、取消和悬停时播放菜单音效；djinn_panel.gd 的按钮描边改为读取全局皮肤色；dungeon_step_panel.gd 在方向、求助、重试等按键处理时补播确认音效；json/maps/exploration_audio.json 新增 40 个地图音频归类和 3 个主题映射。随后又改了 djinn_battle.gd、ai_tech_duel_panel.gd 与 dream_chapter.gd：精灵战斗按元素播放魔法音效，斗技面板在格挡、胜负时补音效并在防闪烁时降低受击色，梦境章节补菜单与场景音效，并在防闪烁时减弱闪光。21:04 提交 4386517da「在三地试炼中显示主线条件和入口并同步键鼠焦点」：坐标点击东旗后切到方向键时，焦点会停在旧格，这次同步了焦点。H 或「路线」可切换主线开放条件、大陆地点坐标和当地支线入口。文档写明仅展示，不读取存档。无头和 Metal 480×520 窗口均通过九关、坐标点击、路线切换和复练；坐标由 Godot 视口注入，未手动操作正式游戏。桌面随后又有未提交改动：bp_exchange_panel.gd 在打开、切换商品、兑换成败和关闭时补音效，并在退出时断开视口尺寸信号；team_equipment_panel.gd 为按钮确认和悬停、记录成功、应用成功或失败、预览失效补音效；snow_letter_panel.gd 按胜负和行动类型播放音效；journey_card_panel.gd 的背景改读皮肤色，返回和保存成败时播放音效。ai_tech_duel_panel.gd 使用了 ACCESSIBILITY.is_reduce_flash()，该文件内未见 ACCESSIBILITY 的声明或预加载。这些桌面改动核对时仍未提交。',
      'configs/ 仍为 17 个文件，树校验和仍是 c8734524bee5e2ecb03d711315a06232ef43d985692ffd17915171ec83eaece9。json/static/scene/ui/player_manual.json 校验和仍是 576e4debf4764cb6976e4530be77bf5dcbbf47ae69c8dd83cc79746e26cb93dd。《冒险手册》源文件没有变化。codex/world-20261215 仍停在 857b766b6，二代分支 codex/hold-sequel-20261223 仍停在 4e31664db。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec31-0922-rewrite-cab28a514',
    version: 'game-2026-12-31',
    date: '2026-12-31',
    title: '一代 12-31 09:22：分支重写为 cab28a514，文档不变，排除无损压图结果与 3 个测试脚本',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-31 09:22（上海时间）的本地重写整理。09:22:18 从已同步尖端 58b679889 建立备份分支 backup/20261230-full-with-pngs；09:22:35 重置到 63057f124；09:22:37 提交 cab28a514「chore(sync): integrate 2026-12-30 Gen-1 code, Codex 00-32 fixes, QoL/i18n/UI polish, and docs (exclude heavy PNG blobs & test scripts)」。',
    highlights: [
      '相对父提交 63057f124，cab28a514 改了 162 个文件，新增 4294 行、删除 1158 行。相对备份尖端 58b679889，三份文档 docs/PROJECT_SCHEDULE.md、docs/GEN1_1231_PROGRESS.md、docs/ANTIGRAVITY_TO_CODEX_HANDOFF_2026-12-30.md 内容相同。',
      '相对 58b679889，非 PNG 差异只有删除 tools/audit_1230_integration_smoke.gd、tools/audit_qol_and_save_gates.py、tools/test_qol_and_asset_tools.py。另有 1222 个 PNG 与备份尖端不同，并与 63057f124 一致。tools/optimize_ui_pngs.py 仍保留。',
      '核对时 origin/antigravity/starlight-academy-20261215 已指向 cab28a514，工作区干净。configs/ 树校验和仍是 c8734524bee5e2ecb03d711315a06232ef43d985692ffd17915171ec83eaece9，player_manual.json 校验和仍是 576e4debf4764cb6976e4530be77bf5dcbbf47ae69c8dd83cc79746e26cb93dd。codex/world-20261215（857b766b6）与二代分支 codex/hold-sequel-20261223（4e31664db）无新增提交。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec30-1624-waves-1-25-and-gen1-1231',
    version: 'game-2026-12-30',
    date: '2026-12-30',
    title: '一代 12-30：Waves 1–25 整合打磨、面板回归修复、终战收口与全天无损压图 90.66 MB',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'success',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 63057f124..58b679889（3c035c71a 至 58b679889，共 118 个提交；作者时间 2026-12-30 09:27:53 至 16:24:43 +0800，最新提交 58b679889 提交者时间 2026-12-30 19:51:06 +0800）以及 docs/PROJECT_SCHEDULE.md（+19 行）、docs/GEN1_1231_PROGRESS.md（+243 行）与新增交接台账 docs/ANTIGRAVITY_TO_CODEX_HANDOFF_2026-12-30.md（297 行）整理。',
    highlights: [
      '12-30 整合 Waves 1–16（3c035c71a..f32128cf4）：修复开发期 quick_assist 齿轮在探索右上角与菜单/帮助按钮重叠；F9（随身听）/F12（快捷截图）接入 InputRebindingSystem 与动态键位提示；资料馆/全怪物图鉴/体验中心/随身听/监视浮标与多批参考及配装面板统一接入 UiSkinThemeSystem 动态皮肤与三语 UI.t()（localization/ui_systems.{zh,en,ja}.po 对齐至 374 键）；DialogueBlipSystem 将 34 名一代角色映射至 15 套声线；世界地图、亡灵之城、特效及追踪器补齐 _exit_tree() 信号与补间清理；离线 HTML 百科同步 650 条跨世界图鉴。',
      '一代 1231 面板回归修复与主线导航收口（00dd14379..8c5df13bc）：集中修复 12 个公会面板、46 个研习院面板、首领攻略、成就厅、体验中心、鉴定所、图鉴、战斗模拟器、连招剧场、混音台与奇遇重开等交互刷新问题；补全装备图谱与全域搜索 41 种中文效果说明；同步裂口分布图/符文进度与帝都御座指引，修复飞越休息点误弹营地、手记翻页跳页与禁魔忍术；终战相关提交区分太阳之影被击碎战报、保留告别逃离所选外观，并按单人撤离与通关探索更新备战清单；docs/GEN1_1231_PROGRESS.md 同步补记至 13:32。',
      '下午段 Waves 17–25（AF1–AF10，f855f6a08..58b679889，11 个提交与 antigravity/afternoon-20261230 尖端 086b93fc8 补丁等价）：深化 audit_qol_and_save_gates.py 并新增 7 项 unittest 套件 test_qol_and_asset_tools.py；为 5 个 QoL 面板、天象台与演武场补齐皮肤/reduce_flash/信号卸载守卫并扩展 audit_1230_integration_smoke.gd；无损 RGBA 重压 ui/monsters/maps 共 858 张 PNG，下午段减 62,103,085 字节（约 62.10 MB），全天累计减 90,660,866 字节（约 90.66 MB，Pillow RGBA 逐像素零差异）；5 项自动化门禁（unittest 7/7、音频覆盖、QoL/存档门禁、发行门禁 7/7 与 12-30 集成冒烟 leaks=0）全部通过。',
      '文档与分支核对：docs/PROJECT_SCHEDULE.md 校验和更新为 4c90284d770e06a7a1ae2e3f10030738bda1768aa78d9b17736a8db0d2321dbb，docs/GEN1_1231_PROGRESS.md 校验和更新为 55e6c5aa0ed4e3e73011fe7ccbe8bf7f86221eef966d1c3453f0965c5db3f419。configs/（树校验和 c8734524bee5e2ecb03d711315a06232ef43d985692ffd17915171ec83eaece9）与 player_manual.json（576e4debf4764cb6976e4530be77bf5dcbbf47ae69c8dd83cc79746e26cb93dd）无变化；该分支当前领先远端 118 个提交，codex/world-20261215（857b766b6）与二代分支 codex/hold-sequel-20261223（4e31664db）无新增提交。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1735-dev-data-studio',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 17:35：补充提交开发数据工坊自测脚本与工坊模块更新',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 63057f124「补充提交开发数据工坊自测脚本与工坊模块更新」整理。提交时间 2026-12-29 17:35:02（上海时间），改了 9 个文件，新增 399 行、删除 12 行。',
    highlights: [
      '提交说明写明新增 tools/dev_data_studio/self_test.py，并提交 balance_sandbox、build_mac、dev_bridge、health_validator、main、save_studio、widgets 与 README.md 的源码更新。',
      '这 9 个文件都在 tools/dev_data_studio/ 下：新增 self_test.py，其余 8 个为修改。官方文档不展开该本地开发工坊的实现细节。',
      'docs/PROJECT_SCHEDULE.md 的内容校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，docs/GEN1_1231_PROGRESS.md 的校验和仍是 ef79d67f132e587a3b59bc43ba74570941d82fa2192bd4a3b3895cbff3b18100，都没有变化。configs/ 与 player_manual.json 没有变化。',
      '核对时该分支与 origin/antigravity/starlight-academy-20261215 一致，远端已指向 63057f124。codex/world-20261215 仍停在 857b766b6。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1534-boss-levels-roster',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 15:34：校准首领等级与高阶血量曲线，并完善 34 名角色数据',
    category: 'equipment',
    categoryName: '一代游戏开发进度',
    icon: '⚔️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 02afb33f8「校准首领等级与高阶血量曲线、完善34角色数据与开发数据工坊源码及音画QoL更新」整理。提交时间 2026-12-29 15:34:30（上海时间），改了 141 个文件，新增 24591 行、删除 577 行。',
    highlights: [
      '34 名角色的 character_roster.json 均补上等级 1、职业、基础属性和成长数据。数值上限文件把等级硬上限从 99 改为 255，生命硬上限从 9999 改为 65535，魔力硬上限从 999 改为 9999。',
      '欧米茄最大生命从 65535 改为 880000000000，并写入等级 680；神龙最大生命从 55000 改为 720000000000，并写入等级 650。亡灵之城守护者生命从 90000 改为 35000000，等级从 200 改为 480，并补上经验 95000、金币 9800、职业点 90。审判数据新增等级 620、生命 350000000000，以及经验 180000、金币 25000、职业点 150。',
      '动态首领观察数据在原有曲线后补上等级 150 与 200 的倍率。标题页怪物列表增加本地收藏和「仅看收藏」，较大数值改用万、亿显示。',
      '该提交还纳入此前未提交的音画与 QoL 改动，以及 tools/dev_data_studio/ 源码。相关排期行此前已同步，本次不重复展开工坊实现。排期文件内容校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22。该提交尚未推送，分支领先远端 105 个提交，远端仍停在 918ebf093。configs/ 与 player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1431-shadow-isle-knight-crystal',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:31：戈闻复职后在影乡导航中列出遗都骑士晶石尚可学习的职业和独立试炼',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 76a91b9e0「戈闻复职后在影乡导航中列出遗都骑士晶石尚可学习的职业和独立试炼」整理。提交时间 2026-12-29 14:31:14（上海时间），改了 1 个文件，新增 25 行、删除 2 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 新增 _knight_crystal_hint。注释写明：复职战后，直接授职和主动试炼分别按本档已学职业收起，不作为影乡门槛。',
      '当前剧情地图不在空、world、old_kingdom 时不提示。骑士晶石课程已完成时，列出本档尚未学会的课程职业；独立试炼已完成且尚未学会试炼职业时，追加可另行挑战该职业试炼。没有待办时不追加。',
      '当前目标为 ch09_shadow_isle 时，把这段提示接到任务详情后面；若同时需要分队接力，换队提示仍保留这段详情。',
      '该提交尚未推送。截至该提交，该分支领先远端 104 个提交，远端仍停在 918ebf093。docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1430-stardust-replay-slot27',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:30：记录星尘兑换回归、艾诺败局回放与第27槽核账',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 03cb544b9「记录星尘兑换回归、艾诺败局回放与第27槽核账」整理。提交时间 2026-12-29 14:30:26（上海时间），改了 1 个文件，新增 7 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 文末新增「12 月 29 日 14:30 · 星尘军需刷新与终门整合验证」。16 从 f3fa7ffa 经发条演武擂台 9 胜、18 次钱袋兑换，金币 5436→15236。飞空艇买入 30 份不死鸟之尾，库存 45、余额 236，保存 3509be62 并冷读。旧版兑换完成后报空回调 18 次，已核实每次实际入账。',
      '00 在 1f25ecf91 把递归闭包改为面板刷新函数，拦截待移除卡片的回调。新界面 8 张卡初始价格与可用态通过。16 另从 30 星尘分支连续换两袋，星尘 30→15→0，金币 15236→15536→15836，可用按钮 6→3→0；禁用后点击无多扣、无发奖，重开累计 20 次，零报错。验证分支未计入采购档。',
      '固定版 e5645b582 第三波败局误记首波胜利。00 在含 c1e507b3d 的 de5786a72 重走三波，第 73 回合败退。10 核实六敌总伤 155331，仅新增一条战败回放，前七条保留，当前连胜 138→0、最高 138。另由 3509be62 实走，第 60 回合五人满血进入第三形态，第 69 回合全灭，敌余 22107。终门首胜仍待验。',
      '30 戈闻复职战 39 回合，佩戴指环首胜实收 90000，特种币 196000→286000。第 26、27 槽 87e96f95、fb888d6a，一访两单、14 条回执。下一步为暗队解石、推进影乡。以上均为本地记录，未推送。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 ef79d67f132e587a3b59bc43ba74570941d82fa2192bd4a3b3895cbff3b18100。截至该提交，该分支领先远端 103 个提交，远端仍停在 918ebf093。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1427-stardust-shop-refresh',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:27：修复星尘军需兑换后刷新失败及旧卡片重复响应',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 1f25ecf91「修复星尘军需兑换后刷新失败及旧卡片重复响应」整理。提交时间 2026-12-29 14:27:05（上海时间），改了 1 个文件，新增 73 行、删除 70 行。',
    highlights: [
      'guild_stardust_shop_panel.gd 把原先在 open 里赋值的递归闭包 refresh 改成静态刷新函数 _refresh。注释写明：兑换后的按钮回调需重新读取余额，避免闭包捕获赋值前的空 Callable。',
      '刷新时若面板已失效或正在排队删除则直接返回。购买回调在面板或卡片正在排队删除时直接返回，避免旧卡片重复响应。',
      '星尘不足时提示「星尘不足，无法兑换。」；兑换成功后提示兑换成功并带上剩余星尘和金币，再刷新余额与按钮可用态。',
      '该提交尚未推送。截至该提交，该分支领先远端 102 个提交，远端仍停在 918ebf093。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1418-fork-tower-enuo-third-form',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:18：记录双叉塔练级、艾诺四球击破及第三形态实战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 23a7d664d「记录双叉塔练级、艾诺四球击破及第三形态实战」整理。提交时间 2026-12-29 14:18:21（上海时间），改了 1 个文件，新增 7 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 文末新增「12 月 29 日 14:18 · 艾诺四球实战与第三形态」。25 由第 30 槽 89708ded 转三名龙骑士、吟游诗人、舞者，均 4 级，保存 42bfbd49。00 三次独立读档比较跳跃与龙剑，分别于第 9、23、19 回合败退。战斗消耗带回中枢和大陆，正式存档未写入。',
      '另从 89708ded 在双叉塔大厅自然遇敌 57 场，每人 3704 经验、138 AP，金币 3328→5436，89–91 级。13 返图保存并冷读 b6da6427，25 再经菜单转职保存 f3fa7ffa。',
      '00 从 f3fa7ffa 挑战艾诺，第 32 回合击破本体，第 67 回合四球各剩 27 HP 时一击全灭，进入 40000 HP 的第三形态。第 68 回合全灭，敌余 37803 HP。三印保留，无终门首奖，南门返回大陆 (1560,608)。无头日志证明换波，合体画面未做前台验收。下一步处理大十字后的异常与恢复。',
      '30 的第 24、25 槽 a156ec23、d2317412 已落盘，余额 196000，光队均级 27.33；18 核对三段夜谈在两次重启及下一槽均各保留一次。仅本地记录。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 961274bc76fd2a14adadfbb3835fc2aa681d2d3781736137148640285fc20b44。该提交尚未推送。截至该提交，该分支领先远端 101 个提交，远端仍停在 918ebf093。docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1408-three-seal-gear-retry',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:08：补记三印配装、北门二战用药和魂狱重试验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 45432e0df「补记三印配装、北门二战用药和魂狱重试验收」整理。提交时间 2026-12-29 14:08:39（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 文末新增「12 月 29 日 14:08 · 三印配装、北门再战与存读档」。01 在 ad172cae2 增加当周目三印导航，双印不提前提示，三印传送后指向北门及东侧恢复晶石。见 /tmp/compass01relay.K0WHZHiD/handoff.txt。待最终胜利自然档复验指引收起。',
      '14 从 739d7546 经菜单换装并保存为 89708ded，五人面板攻击合计 1484→1742，装备与背包总量、前 29 槽、三印回执不变。00 标题读回、恢复后再战艾诺，第一形态 9 回合败退，敌方 60000→45897。24 核对复活 7 次、万灵药 1 次，第 4 回合全员存活时合计恢复 6903 HP；败后保留三印、3328 金，无终门首奖。战术和换装均有变化，伤害差异不单归因于装备。下一步验证补给与可用职业技能。',
      '10 在 de5786a72 分别冷读魂狱两份返图自动档，八条战报及奖励保留；另一次同进程救援后重开，双头龙首击 25000→24636，未覆盖败局。09、08 核对欧米茄中断档 e91837a9 在确认后消耗，正式档与交接原件保留。均为独立验证，仅本地提交。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 8f310ab9f97a8ae6b98cc7131051d1d4f2651f7a4863d49256301d6bf230a6a7。该提交尚未推送。截至该提交，该分支领先远端 100 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1402-clear-compass-north-gate',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 14:02：通关导航仪按本周目三印引导前往中枢北门',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ad172cae2「通关导航仪按本周目三印引导前往中枢北门」整理。提交时间 2026-12-29 14:02:00（上海时间），改了 1 个文件，新增 14 行、删除 1 行。同批还有 14:01:22 的本地提交 13942167c「记录章题分段实走补齐、艾诺首战与完整魂狱回放」，改了 1 个文件，新增 7 行。',
    highlights: [
      '13942167c：docs/GEN1_1231_PROGRESS.md 文末新增「12 月 29 日 14:01 · 章题补齐、北门首战与回放复验」。06 从 e5645b582 的第 12、13 槽实走龙纹石板和世界树枯根，均首答正确、零提示，回访无重复奖励。至此章题分段实走 24/24，跨存档与版本统计，新增两题未做答后冷读。',
      '32 从 beae7b5f 接力，借戴珊瑚戒指，40 回合击破神龙，2153、2291 各增一，三印三领取，前 29 槽不变。00 由标题读取第 30 槽 739d7546，恢复后进北门，艾诺第一形态第 5 回合团灭，回中枢保留三印、3328 金，无终门奖励。下一步用现有装备与治疗指令再战。',
      '10 在 de5786a72 分别从 d804f0b0 验证魂狱四波败局（109 回合，88288 伤害）与五波胜局（111 回合，162000 伤害），各只写一条完整终局回放，保留此前七条。两次独立读档，不计作同进程重试。30 从第 22 槽 10c1e2fc 接反攻首领，特种币 101000→146000，第 23 槽 18969541，仍为一访两件。二访待现役最高等级达到 50。以上仅本地记录，未推送。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 bca7d172e50852d0b4923ca09eca56f423cdc43063d4e96ed12a3973a13968f1。截至 13942167c，该分支领先远端 98 个提交，远端仍停在 918ebf093。',
      'ad172cae2：qol_v1_mainline_compass_panel.gd 新增 _trial_hint。注释写明通关后只在本周目三印齐全、北门试炼尚未完成时提示可选路线。不能进入 ex_enuo 或该试炼已完成时返回空字符串。在中枢时提示向北进入「虚无终焉裂隙」，并写明东侧晶石可恢复全队。在试炼地图内返回空字符串。其他地图提示北门已开，并指引从「飞空艇快捷传送」选择「封印神殿·异界中枢」。',
      '打开导航仪时，若 GameState.clear_star 为真，目标文字改用 _trial_hint，否则仍用 _current_goal。这次提交没有附带实机验证结果。该提交尚未推送。截至该提交，该分支领先远端 99 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1355-altar-chapter-relay',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:55：记录祭坛修复、22 道章题实走及封印神殿双印接力',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 5974b3811「记录祭坛修复、22 道章题实走及封印神殿双印接力」整理。提交时间 2026-12-29 13:55:31（上海时间），改了 1 个文件，新增 19 行。同批还有 13:54:18 的本地提交 ad8ac9d2c「搜索与图谱按本周目领奖记录补齐封印神殿出处，区分元素增伤与抗性」，改了 2 个文件，新增 58 行、删除 14 行。',
    highlights: [
      'ad8ac9d2c：qol_v1_armory_atlas_panel.gd 新增 catalog_sources。注释写明试炼奖励可能另有取得途径，仅在本档本周目已有胜利和领奖回执时公开回廊。没有星标则只返回商人来源。领奖标记须等于当前周目，且试炼已通关、可以进入，才写入回廊奖励出处。has_source 还要求来源键一致，注释写明不能只凭编号挂到其他同名藏品。',
      '同一提交把元素输出增幅与承伤抗性分开显示。若条目有 element_damage_multipliers，按投影结果把不等于 0 的百分比写成属性伤害增减。注释写明波动炮核心等没有被动编号的装备也有真实词条。',
      'qol_v1_omni_search_panel.gd 打开索引时改读 catalog_sources。物品来源会保留限定购买或原有来源，并在来源键匹配时追加图谱来源，多项用「 / 」连接。这次提交没有附带实机验证结果。截至该提交，该分支领先远端 96 个提交，远端仍停在 918ebf093。',
      '5974b3811：docs/GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 13:55 上海时间 · 章题入口与两门接力」。01 从第 9 槽实进始源神殿，发现洞窟未安装「祭坛四铭」。00 提交 de5786a72，沿用题库规定的 (352,376)，校验洞窟宿主并隔离第四门练习。第 8 槽对峙未完成时提示等待剧情，第四门仍能打开、退出教程。第 9 槽首测两次途中遇敌，改为实战返图后接续，两战后首次答对，回访只读。标题续读自动档，再次回访后解题记录和奖励未变，角色锁释放，菜单可正常打开。',
      '24 道章题有 22 道实走记录。除修复后的祭坛外，其余从 e5645b582 的不同自然档分段核验。龙纹石板、世界树枯根待续。原地回访与重启分列，未把分支合成单档。',
      '13 组补给后 113 回合完成魂之牢狱，英雄之药 10 件、缎带 2 件，胜后自动档续读并经菜单保存 a68281a1。12 组接同一档，127 回合击破欧米茄，波动炮核心与动力护甲各一，双印双领奖，北门仅缺神龙，保存 beae7b5f。旧版魂狱多波回放误记首波，胜印与回放分开验收。整合版另测。',
      '30 组在 c1e507b3d 从 62a7a946 第 19 槽接续，战舰守卫 45 回合击破，实收 45000 币。首访购指环和名刀，501000→51000，十笔回执；工坊内经场景自动档续玩后返图保存，第 20、21 槽分别为 a70338f1、36636ebd。二、三访继续。未推送。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 ce5114a0802a3ffe3a5747f6f3e5ff6fdcfbd26d5492a10c9426d2b405a3cafd。该提交尚未推送。截至该提交，该分支领先远端 97 个提交，远端仍停在 918ebf093。docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1352-origin-temple-inscription',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:52：在始源神殿接入祭坛四铭，隔离第四门练习与读碑操作',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 de5786a72「在始源神殿接入祭坛四铭，隔离第四门练习与读碑操作」整理。提交时间 2026-12-29 13:52:48（上海时间），改了 2 个文件，新增 26 行、删除 7 行。',
    highlights: [
      'gdscripts/scene/map/cave_scene.gd 在 _ready 中、神殿手稿安装之后，接入 chapter_tablet.gd。_unhandled_input 在正在转场、解谜覆盖页有效之外，若 exploration_dialogue_active 为真也直接返回。',
      'gdscripts/scene/world/chapter_tablet.gd 新增注释：始源神殿有独立的洞窟场景，不能用当前剧情地图号替代石碑的实际宿主。新增 _field_map：宿主是 cave_scene.tscn 时返回 origin_temple，是 story_map.tscn 时返回宿主地图号，否则返回空字符串。安装时地图号为空则直接返回，章题条目改为按实际宿主地图匹配。',
      '登记表 puzzle_ch04_inscription「祭坛四铭」的 map_id 为 origin_temple。_current 不再要求宿主必须是剧情地图场景，改为比较宿主的实际地图与当前剧情地图。',
      '可读碑条件增加：宿主是始源神殿洞窟时，解谜覆盖页不能处于有效状态。提示改为 _notice：始源神殿洞窟调用 _show_story_lines，其他场景仍调用 _show_lines。未解锁、已有其他解谜进行中、当前参与者无法行动这三种提示都走这条路径。',
      '这次提交没有附带实机验证结果，也没有改动 docs/。该提交尚未推送。截至该提交，该分支领先远端 95 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。docs/GEN1_1231_PROGRESS.md 校验和仍是 a9de965968b40bf6533aa1e1e826b0bee6fa8797349d020350effd77da1ec3e7。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1339-cross-build-merchant-gates',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:39：记录跨版商人冷读、通关支线与封印神殿北门验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 888586136「记录跨版商人冷读、通关支线与封印神殿北门验收」整理。提交时间 2026-12-29 13:39:09（上海时间），改了 1 个文件，新增 8 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 表格「32 世界站点」结果列从「32 组累计 252 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」改为「32 组累计 253 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」。',
      '文末新增「2026-12-29 · 13:38 上海时间 · 跨版存读与通关支线」。00 在 b76c72d1d 隔离工程从标题读取 e5645b582 星标 d804f0b0、普通二周目 5133e986，章节、周目、姓名、金币与星标一致。初测帧数上限不足未返图，延长后两档均通过，源文件不变。旧星标未补发特种币，首访商人在场时菜单保存 2d2e1276，前 29 槽不变。重启保留首访及 (1488,782)，商品提示差 150000 枚，点击禁用购买未扣款、未成交，离开正常撤柜。见 /tmp/cross00.TrAGvvF0/ 下 star-long.log、ng-long.log、legacy_save2nd.log、legacy_cold2nd.log。',
      '32 星标独立分支实走谐律难民营琴师，三页谱面冷读通过，累计 253 站。02 复核返图档 f4fcbd5c，万灵药入图鉴，名产卷检索与详情通过，库存仍一件。见 /tmp/iron32.BqhEtwOH/camp-proof-final.txt 和 /tmp/g1-02-elixir.LcEKdr0Q/evidence.txt。17 手记第 46 段与纪念册核对通过，26 复核原版 89 条已读。23 半面与瓦达共享一次祝福，伤害模型专项验证两场言昭战 100→80，八将和随机战仍为 100。',
      '13 魂之牢狱自然实战，第 73 回合击败双头龙，107 回合败于灾厄巨兽。返中枢后全队满血满魔，回到原大陆坐标，未误发奖励或开终门，见 /tmp/g13souls.KHZtI8Lo/proof.txt。三门胜局另验，独立分支不合档。30 同版新档已过火将第 17 槽 23c74edd，继续推进。未推送。',
      '00 从同版星标走快捷传送到封印神殿中枢，零印时实点北门，缺少三项的提示完整，未进终门。南门返大陆 (1680,788)，金币、物品、首领记录及正式档均未变化，见 /tmp/enuo00.e5uO4XjY/gate.log。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 a9de965968b40bf6533aa1e1e826b0bee6fa8797349d020350effd77da1ec3e7。该提交尚未推送。截至该提交，该分支领先远端 94 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1329-same-build-clear-star',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:29：记录同版实走通关星、投影双分支及普通和梦魇二周目冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 b76c72d1d「记录同版实走通关星、投影双分支及普通和梦魇二周目冷读」整理。提交时间 2026-12-29 13:29:11（上海时间），改了 1 个文件，新增 9 行、删除 2 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 开头说明由「尚未取得同版全流程通过证据。」改为「固定版 e5645b582 已从新档自然实走至通关星，见 12 月 29 日 13:28 记录。商人整合版另验。」',
      '表格「32 世界站点」结果列从「32 组累计 251 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」改为「32 组累计 252 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」。',
      '文末新增「2026-12-29 · 13:28 上海时间 · 同版新档至通关星」。00 固定 e5645b582 无头自然实走，使用正常中断与场景续读。标题续读 f55b31d0，击碎太阳之影，六句告别后回图，868c7dcd。救回双子后 20092a5b，尚未登记通关。尾声首次脚本点击越界，重读同一中断档，滚动到「继续探索」并点击，返回大陆 (1680, 788)。第 30 槽 d804f0b0，前 29 槽与 84722865 逐项相同。证据在 /tmp/gen1same00.Xj9rpiHA/play30-dawn_phoenix00.log、play30-dawn_rescue00.log、play30-roll_star00.log 和 /tmp/star00.CioY89oF/save_records.json。',
      '04 读档页实开体检，星标、继承资格、通关一次，C 级实收 20000 G 和一件万灵药，共 22328 G，无待领。见 /tmp/gen1_04_star.Uv1ipWh7/evidence.txt。07 从同一场景自动档自然走未击碎分支，六句告别、救援、尾声、星标 a3355977 冷读和回放通过，见 /tmp/sunbranch07.ZDA6CvJi/evidence.txt。两分支分开保留。混沌战记第 78 胜、首领第 15 胜、图鉴第 44 种，投影未重复计胜或羁绊。',
      '25 八项晶石试炼分别在独立副本实走并重启验证，见 /tmp/gen1-25-onion.cWGYwdAy/trials.tsv。32 铁矿窟三段及升降机返程冷读通过，作为一站计入 252 站，见 /tmp/iron32.BqhEtwOH/proof.txt。专项不计入主线星标档。新版三访、两种二周目与可见窗口验收另记，未推送。',
      '同节新增「13:29 二周目」。00 仅在独立备份副本实点管理存档，腾出第 29 槽，原星标前移至第 29 槽且内容不变。从标题选星标、普通继承、新增第 30 槽，重启冷读 5133e986 到 ch00_homecoming。中级、22328 G、周目 2、通关次数 1，星标和继承资格已重置。见上述目录 play30-fresh_star00.log、play30-fresh_cold00.log。09 独立副本从标题勾选梦魇，经临时腾槽和中断续读后另存第 29 槽，保留前 28 槽与第 30 槽星标。重启后五人等级回到 1，职业成长和姓名保留，见 /tmp/09nightstar.Tus7cUYE/verify.txt。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 36a8571c1659770c57d136d2eb65db14e4620aa1b5424bb7e8c4ea44ce0672cb。该提交尚未推送。截至该提交，该分支领先远端 93 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1322-eight-generals-chaos-victory',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:22：记录八将、帝都与混沌胜局及太阳之影告别待验',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 8c122883a「记录八将、帝都与混沌胜局及太阳之影告别待验」整理。提交时间 2026-12-29 13:22:57（上海时间），改了 1 个文件，新增 8 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 表格「32 世界站点」结果列从「32 组累计 248 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」改为「32 组累计 251 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」。',
      '文末新增「2026-12-29 · 13:20 上海时间 · 八将至终战前」。00 固定 e5645b582。上一轮第 69 回合进程中断，无结算。从同一战前档 3a1f23c3 重新实走，71 回合、七次波间整备后清完八将，暗物质 144 共八份，66→2328 G，胜场 74→75、首领 11→12，十对羁绊各加一胜。仅第 30 槽变化，胜局 84722865。见 /tmp/gen1same00.Xj9rpiHA/play30-eight_relay11.log 与 /tmp/won00._niiwezl/save_records.json。',
      '00 续走新晶石消耗八份暗物质，帝都下水道领钥匙 110，再领被拒。左右卫战完成四次猜拳，15 回合过关，取得神将徽章和帝都许可证。瓦达开路后 12 回合击败皇帝，获得预言帝杖，晴川甲独存 481 HP。对应中断档 55e482cd、91166a0c、120cdd70、f7644ddb、157d1334，正式档保持不变。背包两份不死鸟之尾复活纳哈特和格雷夫至各 585 HP，混沌言昭两次败北，敌余 535 和 374 HP。下一步先领瓦达祝福，必要时回帝都住宿。日志同目录 play30-late_*、play30-end_*。',
      '01 导航仪提交 43dd45bd2、2eea179d0，按晶石、领卡及瓦达开路进度指引。25 职业试炼独立分支分别验证双职业解锁 37→39、星骑士 37→38，未合档。32 站点清单六项补完，累计 251 站，见 /tmp/bloom32.6hYOWbQJ/branch32.md。30 在 c1e507b3d 另起同版新档，前 12 槽已写入，树屋首次交谈与复谈通过，续走世界树。旧版通关与新版三访分别验收，未推送。',
      '同节新增「13:22 续记」。01 提交 2431174e3，补齐倒地人数、复苏余量和非之世界入口切换。00 从 157d1334 复苏两人、领取瓦达祝福并复谈，绕行至东北入口，12 回合击败混沌言昭。战后自动档 f55b31d0。太阳之影第 30 回合第 88 次攻击击碎投影，实战信号已到，脚本漏接独立告别对话 SunShadowFarewell，未计作返图或通关。见 play30-vward_phoenix00.log。已单独补测告别输入。30 第 13 槽 814ad23f，土将实收 45000 币。',
      '提交后的 docs/GEN1_1231_PROGRESS.md SHA-256 为 8c245d39190d2dba95b83da738afe38e5830598631d9e2ac00ab5a63f80c66cc。该提交尚未推送。截至该提交，该分支领先远端 92 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区校验和仍是 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22，与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1321-chaos-compass-fallen',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:21：混沌言昭备战显示倒地与复苏余量，入场后改指中央回声',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2431174e3「混沌言昭备战显示倒地与复苏余量，入场后改指中央回声」整理。提交时间 2026-12-29 13:21:05（上海时间），改了 1 个文件，新增 10 行。',
    highlights: [
      'gdscripts/scene/ui/qol_v1_mainline_compass_panel.gd 的 _current_goal 新增注释：混沌战按均级放行，倒地的队员也计入均级；另列可用的复苏手段。',
      '当前节点为 ch12_chaos_yan_zhao，且当前地图是 nil_palace 或 nil_world 时进入这段处理。若当前地图是 nil_world，任务说明改为「调查中央的混沌回声。末阶段言昭行动后会回血，留好爆发技能。战前可从西侧回宫殿，经狭缝返回帝都。」',
      '随后统计出战队伍前 5 名中生命值小于等于 0 的人数。倒地人数大于 0 时，若背包中物品 7 的数量大于 0，补上「背包有不死鸟之尾 ×数量，可复苏队员。」；若当前地图是 nil_palace，再接上 ROUTES.route_hint("nil_palace") 返回的路线提示。然后把「倒地人数 名出战队员倒地。」和上述补充写在原任务说明前面，中间换行。',
      '这段处理位于瓦达开路后的狭缝导航之后、入场等级检查之前。这次提交没有附带实机验证结果。该提交尚未推送。截至该提交，该分支领先远端 91 个提交，远端仍停在 918ebf093。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1316-wada-rift-north-gate',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:16：瓦达开路后在导航仪标明狭缝北门与可选休整路线',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2eea179d0「瓦达开路后在导航仪标明狭缝北门与可选休整路线」整理。提交时间 2026-12-29 13:16:08（上海时间），改了 1 个文件，新增 9 行。',
    highlights: [
      'gdscripts/scene/ui/qol_v1_mainline_compass_panel.gd 的 _current_goal 新增注释：瓦达开路后仍在狭缝。有人倒地时保留北门方向，休整不作为进殿前置。',
      '当前节点为 ch12_emperor_yan_zhao，且当前地图是 rift 时，读取 ROUTES.route_hint("rift")。若 capital_permit_reward.gd 的 can_enter() 为假，任务说明改为这段路线提示。',
      '若 can_enter() 为真，任务说明改为「从狭缝北门进殿。」后接原任务说明。若当前队伍中有生命值小于等于 0 的成员，再补上「如需休整，」和这段路线提示。',
      '这段处理位于晶石与钥匙卡导航之后、入场等级检查之前。这次提交没有附带实机验证结果。该提交尚未推送。截至该提交，该分支领先远端 90 个提交，远端仍停在 918ebf093。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1312-crystal-capital-compass',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:12：晶石破障后指向帝都东门，领卡后改引御座',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 43dd45bd2「晶石破障后指向帝都东门，领卡后改引御座」整理。提交时间 2026-12-29 13:12:36（上海时间），改了 1 个文件，新增 7 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 的 _current_goal 新增注释：晶石破障后先过东门。拿到内廷钥匙卡就改指御座，避免在下水道重复找近卫。',
      '当前节点为 ch11_empty_armor，且剧情标记 npc_em_inner_key_received 为真时，任务说明改为「内廷钥匙卡已到手。」后接「调查中央御座迎战左右卫。战后记得带走帝都许可证。」若当前地图是 empire_sewer，两句之间插入「南口回帝都广场，」。',
      '当前节点为 ch11_empty_armor，尚未设置 npc_em_inner_key_received，且当前地图是 new_crystal 时，在原任务说明前加上 ROUTES.route_hint("new_crystal") 返回的路线提示。',
      '这段处理位于裂口导航处理之后、入场等级检查之前。',
      '这次提交没有附带实机验证结果。该提交尚未推送。截至该提交，该分支领先远端 89 个提交，远端仍停在 918ebf093。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1302-multiwave-replay-rift-preparation',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 13:02：记录多波攻城回放验收、跨版奖励及裂口整备进度',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 7fb2e8075「记录多波攻城回放验收、跨版奖励及裂口整备进度」整理。提交时间 2026-12-29 13:02:49（上海时间），改了 1 个文件，新增 8 行、删除 2 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 表格「10 战报与重试」依据列从「b6537e66c 胜负页」改为「b6537e66c 胜负页、c1e507b3d 多波回放」，结果列未改。',
      '表格「32 世界站点」结果列从「32 组累计 226 站，141/141 标准面板已有实测和冷读记录，剩余 20 项详见 11:49 交接」改为「32 组累计 248 站，141/141 标准面板已有实测和冷读记录，专项与自然分支分开统计」。',
      'docs/GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 13:02 上海时间 · 多波回放与八将整备」。00 已合入 c1e507b3d。首波和后续波按难度记录入场血量，排除动态上限调整，只在终局写回放、评级及连胜。提交版和含本机其他改动的工作区分别与上次 116 项专项通过的版本逐文件核对，外部音效与画面改动未提交。10 组从 d5793a4f 跨版实走，第 26 回合炮台清空未结算，第 93 回合击败主舰，回放伤害 16091，连胜 69→70，54→613 G，引擎一件，特种币 45000 一次。返图保存 f66751e2。另一次败退回到战前，恢复位置、回放、69 连胜和 35 份补给。见 /tmp/g10replay.9N8boS9y 下 victory-audit.txt、return-audit.txt。30 组跨版冷读确认货架七件、未补发历史奖励。另从 c1e507b3d 开新档推进同版三访。',
      '00 固定版 e5645b582 无头实走。裂口图和防护符文实领，研究员再访不重发，ab80a269。米洛装备符文，药棚购特级圣水四份、特级以太和不死鸟之尾各一，1606→386 G，646ab47d。卖蜥蜴尾后买生鱼片四份、解毒草一份，余 66 G。战前档 /tmp/rifts00.Ediuk4Po/save_records.json，3a1f23c3。火、冰两波已过，整备用两份特级圣水解除塞拉和米洛石化与停止。详见 /tmp/gen1same00.Xj9rpiHA/play30-eight_ready11d.log。八将最终结算待验证。',
      '01 本地提交 ad8c88a89，导航按领图和符文进度指向下一站。11 核实战斗快捷栏收起时逃跑按钮不可聚焦，展开后键鼠均只提交一次。32 晶花演化六关、泰昆与沃水引力星帆共六段均两星，重启后保留，见 /tmp/bloom32.6hYOWbQJ/handoff.md。未推送。',
      'docs/GEN1_1231_PROGRESS.md 提交版和工作区的 SHA-256 均为 a38e022552381f79377dd967578ff7dd8ca6b58a59aa013ecd67c0573803e442。',
      '该提交尚未推送。截至该提交，该分支领先远端 88 个提交，远端仍停在 918ebf093。',
      'docs/PROJECT_SCHEDULE.md 工作区内容与上次同步相同。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1259-multiwave-replay',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:59：多波战斗仅在终局记录回放及连胜',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 c1e507b3d「多波战斗仅在终局记录回放及连胜，按实际难度与动态血量统计伤害」整理。提交时间 2026-12-29 12:59:33（上海时间），改了 2 个文件，新增 36 行、删除 19 行。',
    highlights: [
      'qol_battle_bridge.gd 把开战时的难度换算和敌群血量快照收进 bind_replay_wave。注释写明换波和换形态共用首波的难度入口，演员的缩放标记防止重复换算，战报只刷新血量基线。换波时清空上一波血量、生命上限和半血触发记录，并把新出现的敌名并入敌群摘要。',
      '注释写明队友倒地或复活会按比例重算强敌生命上限，这部分变化不属于实际伤害。生命上限变化且此前生命大于 0 时，先按新旧上限比例换算上一拍生命，再比较实际掉血。',
      '连胜在结果为「战败」「败北」或「全灭」时清零。注释写明中间波胜利后仍可能败退，回放、连胜和评级只在整场结束时写入。结果为胜利且还有下一波时，不写入这次记录。',
      'battle_scene.gd 把首波战报绑定挪到体验桥接绑定之后。注释写明首波在难度换算完成后记录真实入场生命，倒流仍由开局还原完成后绑定。进入下一波时，若存在 QoLBattleBridge，则调用 bind_replay_wave。',
      '这次提交没有附带实机验证结果。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1258-rift-compass-progress',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:58：裂口导航按领取进度指向研究帐篷或瓦达',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ad8c88a89「裂口导航按领取进度指向研究帐篷或瓦达，避免重复取图领符文」整理。提交时间 2026-12-29 12:58:52（上海时间），改了 1 个文件，新增 7 行、删除 1 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 新增注释：离开集落后仍按瓦达和学者的领取记录指路，装备符文不会重置进度。',
      '当前节点为 ch11_eight_rifts，且剧情标记 npc_tw_rift_map_received 为真时，按防护符文是否已领取改写任务说明。',
      '若 npc_tw_protective_rune_received 也为真，说明改为「裂口图和防护符文已到手。备好解石药，找裂口集落中央的瓦达连战八将。」否则改为「裂口图已到手。去裂口集落西南的研究帐篷，找学者领取防护符文。」',
      '这段改写在入区缺员检查之前。尚未进入目标地图且入场判定未通过时，裂口仍把「入区未达标」和未达标成员写在这段说明前面。',
      '这次提交没有附带实机验证结果。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1252-reunion-rift-record',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:52：记录合流队自然达标、裂口首读与多波回放专项验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 dc331b411「记录合流队自然达标、裂口首读与多波回放专项验收」整理。提交时间 2026-12-29 12:52:45（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 12:52 上海时间 · 合流队达标与裂口首读」。00 固定版 e5645b582 同档实走，海角卖四类材料及药品，购 12 份生鱼片，553→1259→59 G。解毒药按居民价封顶为 23 G，16 组核对 31 种库存一致。',
      '流沙巨蜥与守护巨像两胜后，最低 40 级、均级 41.6。混编战败，标题续读巨像战后自动档，保留 1666 G、9 份生鱼片、巨像连胜 1。第 30 槽 2484132f。再次支付 60 G 后进入世界裂口，首读两句、获得裂口图 109，研究帐篷途中遇敌。符文与八战仍待验收。',
      '记录写明 01 本地提交 4c7da3986，半面任务随分队与星图更新，裂口列出入区缺员和均级差。13 组实际打开荣誉页，合流后 11 条挑战完整，超舰攻城阵 85 回合、1/5，返回焦点及大陆坐标保留。23 组四封信、二级药铺和两笔订单同档串联至秘法都学生五句对白。32、28 组分支完成巨窟三蝠解锁及三箱重启防重。',
      '10 多波回放候选在桌面副本与独立 HEAD 副本各通过 116 项无头专项检查，含四档难度、后波败退、连胜与伤害。等同档攻城实走及复盘，未合入。以上均未推送。',
      'docs/PROJECT_SCHEDULE.md 工作区内容与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1243-half-mask-compass',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:43：半面导航按分队与星图更新，裂口备战列出入区缺员',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 4c7da3986「半面导航按分队与星图更新，裂口备战列出入区缺员」整理。提交时间 2026-12-29 12:43:37（上海时间），改了 1 个文件，新增 21 行、删除 3 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 新增注释：先换队也能在秘法都换甲，进废墟后只指引终端或半面。当前节点为 ch10_half_mask 时，若当前剧情地图不是秘法都、观星台、抄写室或卢芬尼亚废墟，则按世界地图取路线提示。',
      '当前分队是光队时，已持有物品 167 则改用任务说明，否则改用世界地图路线提示。当前分队不是光队，且地图是世界地图或秘法都，并已持有物品 167 时，在路线提示后补上「也可找秘法都广场东南的忆纱改制护甲。」下一步不为空时，返回当前主线的地点、标题和这段下一步。',
      '原注释「秘法都入城按每人等级，攻城舰按出战均级」改为「入场按每人等级，首领按出战均级」。尚未进入目标地图且入场判定未通过时，除影乡和秘法都外，第十一章 ch11_eight_rifts 也列出缺口。',
      '影乡仍单独返回练级提示。裂口备战把「入区未达标」和未达标成员写在原有任务说明前面；秘法都仍写「入城需每名出战成员达到」相应等级和未达标成员。',
      '这次提交没有附带实机验证结果。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1242-flagship-dusk-record',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:42：记录主舰胜局、黄昏合流与多波回放缺口',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2c567bb10「记录主舰胜局、黄昏合流与多波回放缺口」整理。提交时间 2026-12-29 12:42:35（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 12:42 上海时间 · 攻城胜利与黄昏合流」。00 固定版 e5645b582 自然战胜主舰。第 27 回合拆掉两座炮台，第 76 回合耗尽 35 份生鱼片，第 85 回合最后一击前主舰剩 2 HP。晴川甲、塞拉、米洛分别剩 8、3、0 HP。54→613 G，战舰引擎零件一份，贤者解锁。',
      '第 30 槽 b1a702fc。忆纱改制云桥动力铠，重复兑换被拒，换暗队后 5a4163da。半面授职后 c32147c0，合流五人后 c620a1a4。已进入第十一章 ch11_eight_rifts。装备动力铠，在避难宿舍支付 60 G，五人全部恢复，余 553 G，d392dac6。',
      '队员等级合计 182，入区要求每人 37，首领平均 39。首次黄昏界练级战全灭，保留战前槽，继续备料。手记首领挑战记录 85 回合正确，辅助中心回放却只收录炮台 27 回合。10 组正验证多波结算修复，未计入已解决项。',
      '独立自然档分支，14 组合流后两套分队方案可预览且不能套用，新五人方案重启后恢复穿戴，30 个装备位与背包对齐。32 组取得潮窟两道航印，28 组开箱帐篷 1→2、重启防重通过；18 组用另一副本完成夜谈，帐篷 1→0，恢复 179 HP、22 MP。无头验证，未推送。',
      'docs/PROJECT_SCHEDULE.md 工作区内容与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1232-siege-focus-record',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:32：记录攻城补给、同进程重试、秘法洞接力和四页返回焦点验证',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e30cfaa92「记录攻城补给、同进程重试、秘法洞接力和四页返回焦点验证」整理。提交时间 2026-12-29 12:32:33（上海时间），改了 1 个文件，新增 7 行。',
    highlights: [
      'GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 12:32 上海时间 · 攻城备战与入口焦点」。00 固定版 e5645b582，秘法都拆掉两座炮台后败于主舰。从场景自动档回到城内，F5 依次给塞拉、米洛使用金针，4→3→2，两人石化解除且生命不变。第 30 槽 d059629a 复战用尽 6 份生鱼片，再次败北。',
      '古王遗都五胜，队长 35 级已超出该区收益范围，1004 G 不变。单种流沙巨蜥首胜记 1，换毒蝎重新记 1，混编清零。海角鱼铺出售 6 份以太和 4 份不死鸟之尾，分别留 1 份。1004→1454→2954 G，购 29 份生鱼片后剩 54 G、35 份生鱼片。正式第 30 槽 d5793a4f 重启读回，主舰胜局尚待确认。',
      '10 独立副本同进程验证：影乡第 46 回合败退，点击回到战前后同地点再战，第 73 回合胜，晶核仅结算一枚。32 与 28 接力从光队自然档拼齐秘法洞三卷，开启封藏箱获得一本学者笔记，重启回访不重复发放。',
      '记录写明 443e66898 按实际分队人数提示入场门槛，保留前五位上限；ebceedd7f、9e1a863cf 修复搜索、图谱、青魔法速查和收集雷达的返回焦点。隔离专项覆盖旧入口销毁、退出、重新打开和其他弹窗已接管焦点。正式入口置顶分槽保存。均为无头验证，本地提交，未推送。',
      'docs/PROJECT_SCHEDULE.md 工作区内容与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1231-codex-radar-focus',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:31：青魔法速查和收集雷达关闭后归还体验中心焦点',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9e1a863cf「青魔法速查和收集雷达关闭后归还体验中心焦点，避开新弹窗与已转移焦点」整理。提交时间 2026-12-29 12:31:42（上海时间），改了 2 个文件，新增 41 行。',
    highlights: [
      '青魔法速查面板新增 bind_hub_return。注释写明速查和收集雷达都从体验中心打开，换档会重建一整行，不能把焦点交回旧按钮。',
      '打开时若当前焦点是体验中心内的按钮，则记下体验中心实例编号和按钮的实际文字，并让关闭按钮取得焦点。面板退出后延迟按打开时的译名定位。窗口已换、焦点已转移、宿主待删除，或另有更高模态层时不接管。',
      '恢复时按记下的文字寻找未禁用且可以接收焦点的同名按钮。找不到时保留玩家筛选，只交回搜索框。收集雷达在关闭按钮加入后调用同一绑定。',
      '这次提交本身没有附带验证结果。随后 12:32 的进度记录写明隔离专项覆盖了返回焦点相关情况。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1225-party-size-entry',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:25：按当前分队人数显示入场等级要求，保留前五位判定',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 443e66898「按当前分队人数显示入场等级要求，保留前五位判定」整理。提交时间 2026-12-29 12:25:12（上海时间），改了 1 个文件，新增 4 行、删除 1 行。',
    highlights: [
      'scene_entry_policy.gd 开头注释仍写明只检查当前队列前五位，后备不阻挡入场。判定仍遍历前五位范围内的出战角色，这次没有改判定范围。',
      '无法进入时的提示原先固定写「前 5 位出战角色均需达到」相应等级。现在队伍非空且不足 5 人时，改为「当前 N 位出战角色均需达到」相应等级。',
      '队伍为空，或出战人数达到 5 人及以上时，提示仍写「前 5 位出战角色」。',
      '这次提交没有附带实机验证结果。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1223-hub-return-focus',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:23：修复保留搜索或图谱换档后返回体验中心的焦点',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ebceedd7f「修复保留搜索或图谱换档后返回体验中心的焦点，跳过待删除入口」整理。提交时间 2026-12-29 12:23:44（上海时间），改了 1 个文件，新增 32 行、删除 2 行。',
    highlights: [
      'qol_v1_armory_atlas_panel.gd 新增焦点检查。注释写明排队删除的入口和整行在帧末前仍然可见，不能让键盘焦点短暂落在它们身上。控件须仍在树中、可见、自身和父节点都未排队删除，才会交还焦点。',
      '退场回调只保留原焦点的实例编号，避免捕获换档时已释放的节点。若原焦点是体验中心内的按钮，则记下体验中心实例编号和按钮的实际译名，避免依赖旧行号或默认文案。',
      '原控件仍存在时，只在它可以接收焦点时交还。原控件已不存在时，按记下的译名在当前体验中心寻找同名按钮。新档未置顶该功能时不改筛选，焦点留在体验中心的工具搜索框。',
      '这次提交没有附带实机验证结果。该提交尚未推送。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1222-shadow-mysidia-pins',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:22：记录影乡胜局、秘法都实走及换档保护验证',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 62496d4d5「记录影乡胜局、秘法都实走及换档保护验证」整理。提交时间 2026-12-29 12:22:51（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 12:23 上海时间 · 影乡胜局、秘法都与换档保护」。固定版 e5645b582 同档无头实走：影乡第 73 回合击败寄体和两个碎片，生鱼片 15→6，23→262 G，影之晶核 ×1，忍者、盗贼和六项传承冷读保留。',
      '古王遗都混编胜一场，晴川甲 Lv.29→35，均级 33.67→35.67，1004 G。已实进秘法都，学生两次追问、观星和抄写室手稿通过。首轮攻城两人带石化，已拆两座炮台，主舰仍待胜利落盘。',
      '记录写明本地合入 a1f2fdbed 后，原版复现，修复版两槽与重启对照通过；保留窗口换档属于专项。6c62ec580 备战导航同时显示入城个人等级和攻城均级差。',
      '隔离专项通过：11 强力斩 R 键预览与取消 4/4，26 影乡三句零输入播放，17 告别回看排除下一站提示，03 补给与津贴跨进程不重领，22 沙洲虫潮合计 +130 G。32 组新增 19 站，累计 245 站。记录写明使用预设队伍和部分战斗辅助，单列为站点验证。未推送。',
      'docs/PROJECT_SCHEDULE.md 工作区内容与上次同步相同。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1217-mysidia-compass',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:17：秘法都备战导航同时列出入城未达标成员和攻城舰均级差',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6c62ec580「秘法都备战导航同时列出入城未达标成员和攻城舰均级差」整理。提交时间 2026-12-29 12:17:56（上海时间），改了 1 个文件，新增 9 行、删除 5 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 的注释写明秘法都入城按每人等级，攻城舰按出战均级。两者可能同时未达标，分别列出缺口。',
      '原先只有影乡首访在尚未进入该地图、且入场判定未通过时，单独提示出战成员均需达到的等级和还需练级的成员。现在影乡和秘法都都走这段入场判定。',
      '影乡仍单独返回原来的练级提示。秘法都把入城未达标成员写在原有任务说明前面，再继续显示原来的主线标题、说明和提示。',
      '这次提交没有附带实机验证结果。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1215-experience-pins',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:15：阻止体验中心换档后旧星标覆盖新存档置顶列表',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 a1f2fdbed「阻止体验中心换档后旧星标覆盖新存档置顶列表，保留筛选和扩展字段」整理。提交时间 2026-12-29 12:15:25（上海时间），改了 1 个文件，新增 22 行、删除 5 行。',
    highlights: [
      'qol_experience_hub_menu.gd 的注释写明置顶属于当前手记，保留原筛选和搜索，每次建行都从这份手记读回列表。',
      '每次重建列表时重新读取当前手记的置顶，并记下当时的剧情旗表。点击星标时，若旧行、面板或宿主已待删除，则直接返回。',
      '若剧情旗表已变化，或当前置顶已和建行时读到的不同，则重建列表并返回，避免旧行的星标状态改动另一份手记。剧情变化时延迟重建，面板退出时断开连接。',
      '此前进度记录写明 02 组体验中心跨档置顶仍为候选，等待原版与修复版对照。这次提交没有附带对照结果，不能据此写成对照已经通过。该提交尚未推送。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1212-shadow-supply-stations',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:12：记录影乡补给、随舰治疗和四处站点冷读验证',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 976986004「记录影乡补给、随舰治疗和四处站点冷读验证」整理。提交时间 2026-12-29 12:12:49（上海时间），改了 1 个文件，新增 5 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 文末新增「2026-12-29 · 12:13 上海时间 · 影乡整备与站点复访」。',
      '00 固定版 e5645b582 同档实走。古王遗都三胜，暗队两人 30→34 级，508→1023 G。海角镇购入 10 份生鱼片，库存 5→15，余 23 G。',
      '两人黑暗，眼药仅一份，改走烬堡登舰。随舰医务员免费解除异常，HP 从 353、350 回满至各 509，MP 各 102，未消耗眼药。三次满槽确认后第 30 槽摘要依次为 b873ea18、ff32b240、55a3a212，重启已回到影乡。记录写明寄体胜局与第十章另计。',
      '32 组石纹窟三层拓碑、永曜外垒三曜祭台、伊水村钟阵和双叉塔双顶专项冷读通过。02 组体验中心跨档置顶仍为候选，等待原版与修复版对照。未推送。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1207-schedule-devdatastudio',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:07：排期新增 DevDataStudio 全量测试、公式校准与「--」逻辑适配',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 工作区尚未提交的 docs/PROJECT_SCHEDULE.md 整理。文件修改时间 2026-12-29 12:07:41（上海时间），工作区校验和由 ea44450f71bbcec3093480b3017501841014d1f34847d8e9ba85afefd0b4143c 变为 c1d686b111f515226d9aa3a85621ef839257c4a3e026e20a19f1bebc30c2eb22。本地提交仍为 2ceaac5f3，没有新的提交。',
    highlights: [
      '文末新增一行「一代桌面 · DevDataStudio 全量测试、公式校准与 -- 逻辑适配」，负责人为 Antigravity。',
      '该行写明定时巡检至 17:35，每 5 分钟一轮：核对 ItemData、EquipmentData 与 shop_page_trade.gd 原逻辑，并新增 DataStore.resolve_trade_state()。剧情、重要、不可买卖道具在表格与表单统一显示 --，且禁止误改。',
      '按全仓 122 只怪物与 365 件装备实测回归弹性重构 formula_engine.py，修复 sell_price: orig 硬编码覆盖、通配符覆盖失效、reward/sell_price 反向误改，并新增 item 域与 QDoubleSpinBox。完成 3,799 份 JSON（18,436 条记录）逐条体检，以及模块 #1–#8 各 1,000 次压力测试全绿。',
      '状态写明第 1 轮 #1–#8 全部 1000/1000 PASS；模块 #9–#24 与 .app 重打包由定时任务持续推进至 17:35。排期写明严格隔离 tools/dev_data_studio/ 与 local/dev_data_studio/，不入库。这是本机开发期数据工坊的排期记录，不是已发布的游戏功能，也不能写成后续模块已经完成。',
      '这条排期改动仍未提交。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1203-shadow-retry',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:03：登记影乡回到战前实测与两院、存读档整合修复',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2ceaac5f3「登记影乡回到战前实测与两院、存读档整合修复」整理。提交时间 2026-12-29 12:03:31（上海时间），改了 1 个文件，新增 7 行。',
    highlights: [
      '文末新增 12:03「影乡与两院刷新」：00 固定版 e5645b582 继续同档。暗队各 28 级入场，第 28 槽两人黑暗，船舱医务员免费恢复至 387 HP、80 MP，第 29 槽重启后走完影乡两段证言。第 30 槽出战平均 28，挑战需 30。两场实战升至 30，173→508 G，剧毒囊 +2。',
      '先放弃再学习刃无传承，六项标记和复访禁用通过。寄体战耗尽五份生鱼片后败北。实际点击「回到战前」，返回影乡原节拍，遭遇清空，两人 HP/MP 分别恢复至 386/80、387/80，金币、特种币、背包与正式档摘要均一致。QA 10 BACK VERIFIED 为恢复通过，末尾 FAIL 表示主线战未胜。继续练级备战。',
      '整合版 380600daf 恢复公会和研习院分类，136→86、160→1；60c8f4fdf 修复补给、津贴和收藏空回调。00 隔离验证补给 +80 G、15 星尘，津贴 +150 G，重复领取被拒，收藏与取消均刷新，子页返回刷新一次，同帧退出不刷新。',
      'cde8948ef 合入 09 存读档双页改名定位、保留仍有效筛选和提示条避让，两页可立即再次编辑。另有 41dcd927f 工坊追踪缺料、2acc2bb93 面板退场释放回调、f57ee16f1 巡游首领缺省等级缩放。32 报考布牧村已通过，累计 227 站。均未推送。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1201-hub-refresh',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 12:01：修复公会补给、研习院津贴与收藏操作后列表不刷新的问题',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 60c8f4fdf「修复公会补给、研习院津贴与收藏操作后列表不刷新的问题」整理。提交时间 2026-12-29 12:01:49（上海时间），改了 2 个文件，新增 3 行、删除 3 行。',
    highlights: [
      '公会大厅的补给操作原先调用 refresh_cb.call()，改为发出 hub_refresh_requested。',
      '研习院大厅的津贴操作和收藏切换同样由 refresh_cb.call() 改为发出 hub_refresh_requested。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1156-save-rename',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:56：存档改名后保留有效筛选并定位原槽，提示条避开双页编辑按钮',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 cde8948ef「存档改名后保留有效筛选并定位原槽，提示条避开双页编辑按钮」整理。提交时间 2026-12-29 11:56:43（上海时间），改了 2 个文件，新增 13 行、删除 3 行。',
    highlights: [
      '存档改名保存成功后，若存在记录筛选且来源记录非空，则沿用正式保存的定位规则，保留仍匹配的筛选并定位原槽。',
      '恢复焦点时，清除旧查询后列表可能从一行扩回整页，改为等下一帧容器重算滚动范围再校正当前焦点。',
      '提示条放在列表下方的预留区，避免保存后短暂遮挡底栏，导致再次点击编辑无效。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1156-roaming-level',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:56：巡游首领缺少原等级时按剧情遭遇等级缩放属性与奖励',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f57ee16f1「巡游首领缺少原等级时按剧情遭遇等级缩放属性与奖励」整理。提交时间 2026-12-29 11:56:33（上海时间），改了 1 个文件，新增 20 行、删除 2 行。',
    highlights: [
      '剧情模板常省略等级。用原遭遇的门槛作基准，避免低级地区把后期首领当成一级继续放大。',
      '若模板带有等级则仍用该等级；否则按敌人编号查找剧情遭遇等级。裂口诸将等共用遭遇编号，图鉴按各自的敌人编号记录，只缓存目录映射，不改写旧档。找不到时回退为 1。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1155-hub-filter',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:55：修复公会和研习院分类切换时刷新回调为空',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 380600daf「修复公会和研习院分类切换时刷新回调为空」整理。提交时间 2026-12-29 11:55:20（上海时间），改了 2 个文件，新增 4 行、删除 2 行。',
    highlights: [
      '公会和研习院的分类按钮原先调用 refresh_cb.call()。',
      '注释写明分类按钮在刷新闭包内创建，借大厅已有信号重建列表，避免捕获未赋值的回调。分类切换改为发出 hub_refresh_requested。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1154-panel-exit',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:54：据点巡礼和战术卡面板退场时释放列表刷新回调',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2acc2bb93「据点巡礼和战术卡面板退场时释放列表刷新回调」整理。提交时间 2026-12-29 11:54:31（上海时间），改了 2 个文件，新增 11 行。',
    highlights: [
      '战术卡面板注释写明：卡片与刷新闭包互相引用，关闭或随队伍菜单退场时统一释放。面板退场时清空刷新回调；卡片点击后若刷新回调已空则直接返回。',
      '据点巡礼面板注释写明：篇章和据点按钮通过数组回调刷新，连同队伍菜单退场时也要断开循环引用。面板退场时清空刷新回调；篇章和据点点击后若刷新回调已空则直接返回。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1152-workbench-notice',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:52：工坊发现新配方时保留追踪材料的最新缺口',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 41dcd927f「工坊发现新配方时保留追踪材料的最新缺口」整理。提交时间 2026-12-29 11:52:49（上海时间），改了 1 个文件，新增 4 行、删除 1 行。',
    highlights: [
      'gdscripts/scene/ui/partyMenu/field_workbench.gd 注释写明：同一趟取材可能解锁其他配方，保留刚按实收材料更新的追踪缺口。',
      '发现新配方时，若提示文字非空则先换行，再追加发现提示，不再覆盖原提示。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1150-crystal-report',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:50：核实骑士晶石追加三职与城门战报，明确回到战前验证范围',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f775500b4「核实骑士晶石追加三职与城门战报，明确回到战前验证范围」整理。提交时间 2026-12-29 11:50:07（上海时间），改了 1 个文件，新增 8 行、删除 2 行。',
    highlights: [
      '32 世界站点改为：32 组累计 226 站，141/141 标准面板已有实测和冷读记录，剩余 20 项详见 11:49 交接。',
      '11:32 城门战败记录改为：败页「回到战前」可见且启用，本次未点击，后续由标题读档，战前文件逐字节未变。',
      '文末新增 11:49「职业晶石、战报与站点复核」：25 在第 27 槽副本触碰骑士晶石，原有骑士、青魔道士，战后再获圣骑士、时魔道士和咒术师，28→31 职。符文骑士仅开放试炼，战后提示准确。独立副本第 28 槽重启通过，前 27 槽未变。',
      '10 核对城门战报，实伤 11814、实疗 2712，累计 49 胜，切换暗队后最近八条与个人统计保留。首败只验证「回到战前」的按钮状态，未实际点击。31 核对战旗碎片与掉落手记均从 0 增至 1，旧档无虚假记录。',
      '32 隔离台账共 209 行记录，按同图多站分列、排除巡诊渡重复项后计 226 站。主机高负载暂缓，resume32.tsv 有 20 项待验，其中 10 项已备脚本。待负载缓解从牧羊、雷鸣窟穿环与旅人乡采风接续。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1149-shadow-entry',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:49：影乡换暗队后按实际入场等级列出未达标队员',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e12337297「影乡换暗队后按实际入场等级列出未达标队员」整理。提交时间 2026-12-29 11:49:32（上海时间），改了 1 个文件，新增 10 行、删除 1 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 注释写明：光队城门战后改由暗队入岛。影乡首访没有首领，入场按每名出战队员的等级判定。',
      '当节拍为 ch09_shadow_isle 且当前剧情地图还不是该节拍地图时，按目标区域和出战队伍判定入场；若不允许进入，主线提示列出要求等级和还需练级的队员。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1143-gate-shadow',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:43：记录城门战首胜、影乡第27槽冷读与站点进展',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 4a973cb3e「记录城门战首胜、影乡第27槽冷读与站点进展」整理。提交时间 2026-12-29 11:43:18（上海时间），改了 1 个文件，新增 6 行、删除 1 行。',
    highlights: [
      '32 世界站点改为：32 组阶段回报累计 221 站，141/141 标准面板已有实测和冷读记录，奖励复核中。',
      '文末新增 11:43「古王遗都至影乡」：00 固定版在织造城两次遇敌，第 26 槽重启光队平均 31.33。海角镇买 6 份生鱼片，797→197 G，城门战用完 14 份，第 94 回合第 267 次攻击获胜。三人均存活，实收帝国战旗碎片 1 件，余额 643 G。第 27 槽重启为 ch09_shadow_isle、已读 60 条。',
      '影乡入口弹出对话，尚未入岛。25 已接隔离副本核对骑士晶石实际授职与战后提示。32 阶段回报守光六波、满包补领和重启防重均通过。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1132-gate-sites',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:32：登记城门战败保护及世界站点领奖与评级复查',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 d94bc0900「登记城门战败保护及世界站点领奖与评级复查」整理。提交时间 2026-12-29 11:32:52（上海时间），改了 1 个文件，新增 6 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 的 32 世界站点改为：32 组阶段回报累计 195 站，141/141 标准面板已有实测和冷读记录，奖励复核中。',
      '文末新增 11:32「城门战败与站点领奖」：00 首战生鱼片 8→0，三名帝国士兵倒下，指挥官剩 1053，三人生命归零。战斗结束信号为负，败页重试入口可用，战前文件逐字节未变。',
      '复战走海角镇两次遭遇，购入 6 份生鱼片，627→27 G。第 65 回合临时脚本触及 180 次攻击上限，未取得胜负，标题已不能续接场景自动档。保留原第 25 槽，放宽临时脚本上限后从标题读回练级。',
      '32 阶段回报，巴勒城温室、枯枝营归鸟在背包满时保留领取资格，腾出空间后实领一次，重启不重复发放。弦月津布墨与障光塔明暗格独立通过升至二级，重启后用提示不降级。',
      'docs/PROJECT_SCHEDULE.md、configs/ 与 json/static/scene/ui/player_manual.json 相对上次同步没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1122-desert-tomb',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:22：记录沙漠反攻与王墓连续冷读及站点专项进度',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 c95fceb78「记录沙漠反攻与王墓连续冷读及站点专项进度」整理。提交时间 2026-12-29 11:22:53（上海时间），改了 1 个文件，新增 7 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 的 32 世界站点改为：32 组阶段回报累计 161 站，含双叉塔分队、潮窟、雷鸣窟、再生塔和潮灯村旗语，最终清单待汇总。',
      '文末新增 11:22「沙漠反攻至戈闻复职战前」：00 继续使用 e5645b582 隔离同档，无窗口操作。标题续接场景自动档，暗队第 55 回合击败再临的阿斯摩，生鱼片 11→8、113→627 G、沙漠之核 1 件，二人升至 26 级。第 24 槽冷读为古王遗都，已读 54 条。',
      '换光队经酒馆、王墓走完茜罗身世，第 25 槽冷读为戈闻复职，已读 59 条。背包推荐目标实扣 4 瓶药，米洛生命 122→272、塞拉 206→256，出战平均 30.33 达到 27 级要求，已进入城门战。两次冷读摘要均与落盘一致。',
      '32 组另报土祀台撤回后通过得一级，重新无撤回通过升二级，读档重玩不降级。该项为站点专项。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1117-workshop-mail',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:17：登记工坊七配方、三钓点与旧档商人和二周目邮递冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e87056b6e「登记工坊七配方、三钓点与旧档商人和二周目邮递冷读」整理。提交时间 2026-12-29 11:17:55（上海时间），改了 1 个文件，新增 13 行、删除 5 行。',
    highlights: [
      '19 休整与料理改为：修复换队误扣料和住宿费，三处钓点料理首战生效、第二战消退，海角镇含快照恢复专项。',
      '21 工坊改为：94f78129b 地区零收益提示，7/7 配方自然合成与冷读通过，含二周目取材。',
      '29 邮递改为：同一星标档 20/20，465 点，冷读、二周目清账与首封重投防重通过；旧八环另计。30 特种币与商人改为：自然三访、七件、首次通关、继承与旧档解锁前后切档通过，余额 10009000 保留。',
      '32 世界站点改为：32 组阶段回报累计 143 站，含双叉塔分队与两翼，最终清单待汇总。',
      '文末新增 11:17「工坊、料理与跨周目读档」：00 固定版本从第 22 槽出发，暗队两人解毒，买入生鱼片和解毒草，两次实战后均由 22 升至 24，第 23 槽余 833 G。标题读回，反攻要求 24、出战平均 24、缺口 0。',
      '19 三个钓点各用独立副本。海角镇过期自动档仅在测试中按旧快照恢复钓获，换图新自动档由标题继续，盐焗海鲈首战攻击 +5，第二战消退。21 已完成 7/7。二周目保留稀有材料，正常采集两份灵木之实、两份熊胆，先后制作圣灵药与万灵药各一，黑暗物质碎屑 3→1、远古晶石 1→0，冷读追踪和保留槽一致。',
      '29 在 b65eeb50b 核对原星标档仍为 20/20、465 点。普通二周目清空信箱、印花、积分及回执，020 锁定。首投 001 实收 1 枚印花、10 点、3 个以太，重复点击不增发，冷读仍有效。',
      '30 在 84f616306 按 21→20→22 读固定版旧档。战舰前无访客，战舰后光暗两队各自首访，余额零无补发，首件差 15 万，未成交。另存第 23 槽后测试器直接比较 JSON 浮点访次与运行整数，首轮误报。00 仅重测修正后的冷读，经正式账本解析后访次为 1、无在场商人、订单和回执为空，文件逐字节一致。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1109-sandmoon-letters',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:09：补记暗队沙月门槛与居民来信、藏宝机关同档验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 84f616306「补记暗队沙月门槛与居民来信、藏宝机关同档验收」整理。提交时间 2026-12-29 11:09:07（上海时间），改了 1 个文件，新增 10 行、删除 3 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 的 17 旅途手记改为：自然星标档 46 段回忆、通关荣誉、五人纪念册及隐藏致谢通过，四封居民来信同档检索、重开与回访防重通过。',
      '28 藏宝与机关改为：三镇、压板井印、烬堡和沙月暗门同档 20/20 读回，三泉见 19。',
      '10:57「舰核补给与居民来信」把首战舰核卫士的记录改为：日志止于第 37 回合，00 结束了该隔离进程，未取到战果，仍不计胜利。',
      '文末新增 11:08「工坊返程与同档支线」：00 固定版使用战后自然场景自动档从暗矿返回工坊，经织造城出城，第 21 槽冷读后换暗队，沙月剧场询问舞者取得暗道线索，见幸存者后到 ch07_counterattack。剧场回城后从自动档读到平均等级 22、要求 24 的提示，确认后按方向键离城，保存第 22 槽。10 复核舰核首战不具备胜负证据，后续临时探针增加战斗结束信号和胜负页区分。',
      '17 / 23 四项委托实际接取、交付、回访，同档四封各一。手记筛选命中 4、2、1、0 封，跨页与重启不重发。',
      '28 第 3 槽三镇与压板进度接沙月施舍、军火藏室及烬堡地窖，金币 105→5，护盾指环和烈火盾各加一。第 6 槽重启后 20 项一致，其他 29 槽不变。',
      '22 强化队伍并隔离普通遇敌，击败加兰德及巡游后冷读，图鉴击杀 2 次、等级 6，模板仍为 3。并行音频改动后另测首战，非致命受击与退场均不再出现原第 670 行错误。仅无窗口触发验证。',
      'docs/PROJECT_SCHEDULE.md、configs/ 与 json/static/scene/ui/player_manual.json 相对上次同步没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1102-schedule-battle-sfx',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:02：排期新增战斗受击人声、怪物与魔法音效补全',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 工作区尚未提交的 docs/PROJECT_SCHEDULE.md 整理。文件修改时间 2026-12-29 11:02:49（上海时间），工作区校验和由 d23c375ba93c64ede71a8962a630038658f52320c3ebe397cde49067badbee1d 变为 ea44450f71bbcec3093480b3017501841014d1f34847d8e9ba85afefd0b4143c。',
    highlights: [
      '新增一行「一代桌面 · 战斗受击人声/怪物/魔法音效补全与测试」，负责人为 Antigravity。',
      '该行记录从小森平免费音效补齐 28 条角色受击/倒地（男女分池）、怪物分型受击/退场与水/地/暗/光/奥术/高阶火魔法音效，写入 battle_voice_magic_sfx_20261229_sources.json 与 sfx_loudness_profile.json（219 条）。并写明升级 AudioManager（12 路池、防叠音冷却、修复 cura/curaga/mirage_flare/mirage_meteor 路由），通过 QoLBattleBridge 接入实战。',
      '状态写明已通过 ffmpeg 电平/时长/去重校验、Godot 无头战斗音效实测及音频覆盖体检；真机人耳听感待窗口试听。这些排期改动仍未提交。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1102-core-mail',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 11:02：登记舰核复战、同档二十封信与继承提示叠加验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 a0a78ed14「登记舰核复战、同档二十封信与继承提示叠加验收」整理。提交时间 2026-12-29 11:02:12（上海时间），改了 1 个文件，新增 7 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 的 29 邮递改为：同一星标档 20/20，465 点，回执与信箱冷读通过，待整合版二周目隔离；旧八环另计。',
      '文末新增 11:02「舰核复战与同档邮递」：00 由第 20 槽重启，背包用 F5 实耗两瓶眼药解除失明，经大陆 (1968,1007) 绕开沿线入口进入织造城。舰核卫士第 47 回合胜利，生鱼片 9→0，金币 1084→1379，学者与飞空艇解锁，返场位置一致，推进至 ch07_sand_moon。固定版本 e5645b582。',
      '29 在 30 组候选版自然星标副本上按 020、001–019 顺序完成投递。冷读后 20 枚印花、465 点、次元极速大师、虚空星界莫古徽章，20 封均已读已投，无待取件。途中 013 在自动档复核收件凭据，前 29 槽、主线与通关星保留。该档转整合版隔离验证跨周目清账。',
      '00 继承提示另做 360×640 无窗口边界专项。在内存副本叠加特种币和 VIP 积分上限、通行证、佩戴戒指与待补发奖励，普通和梦魇均显示 12/12 行，按钮未相交，取消后文件摘要未变。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1057-core-letters',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:57：补记舰核首战、海角补给、居民来信与旧八环验收边界',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 b65eeb50b「补记舰核首战、海角补给、居民来信与旧八环验收边界」整理。提交时间 2026-12-29 10:57:44（上海时间），改了 1 个文件，新增 8 行、删除 1 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 的 17 旅途手记改为：自然星标档 46 段回忆、通关荣誉、五人纪念册及隐藏致谢通过，四封居民来信分槽已核，待同档共存。',
      '文末新增 10:57「舰核补给与居民来信」：00 固定版第 19 槽后，在织造城自然遇敌四场。首次用药检查发错 F5 事件，改用实体键输入后金针解除石化，恢复药 10→2。首战舰核卫士耗尽三份生鱼片，最后一次出手前敌方余 1169 HP，第 37 回合停止响应，未取到战果，不计胜利。',
      '由战前场景自动档原路返回，读完研究室对话，海角镇批购生鱼片 6、解毒草 3，1804→1084 G，保存至第 20 槽并重启读回。返程首次点击误入竞技场，下一步绕行复战。',
      '17、23 老斥候、幼龙、阿肯、守墓人来信均完成分槽读取、检索、重开与防重，同档共存另验。21 特级以太实耗灵木之实 2、麻痹触须 1，制作后第 17 槽冷读通过，累计 5/7。余下两种用原星标副本自然开启二周目保留稀有材料，待低级队伍取材。',
      '29 旧八环独立核对。accbae8f6、13c2741cc 已验证旧信改投、防重与里程碑。正常投递共八印，十印仅在预置两枚的旧档专项通过。原规范另两印来自隐藏树洞救援，尚未找到正式点位，未改三位编号邮路。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1046-factory-merchant-notes',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:46：记录工厂城第十九槽与商人继承、手记、回访的分项证据',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 bcc1bb91a「记录工厂城第十九槽与商人继承、手记、回访的分项证据」整理。提交时间 2026-12-29 10:46:04（上海时间），改了 1 个文件，新增 16 行、删除 8 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新 05、07、09、13、17、26、29、32。05 记商人五件装备与两件道具的解锁前后搜索通过，待可见窗口验收。32 改为累计 55 站冷读回访通过。',
      '文末新增 10:45 记录：00 固定版从第 14 槽继续，完成冥河水之宝珠、补给、火将、飞空艇与工厂城，存至第 19 槽 ch06_warship_core。该版未启用商人，不与 30 的七件商品通关混计。',
      '09 整合版梦魇继承通过，五人等级归 1，职业成长及 10009000 特种金币保留，七件商品和账本清空。233a2fe1a 的选中档确认提示在隔离版复测普通、梦魇、取消和十组显示条件，七行完整。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1045-ngplus-merchant-preview',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:45：新周目确认时预告选中档的特种币余额、商人商品和账本去留',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 233a2fe1a「新周目确认时预告选中档的特种币余额、商人商品和账本去留」整理。提交时间 2026-12-29 10:45:10（上海时间），改了 1 个文件，新增 22 行、删除 1 行。',
    highlights: [
      'ng_plus_page.gd 新增商人继承说明。注释写明旧档可能只有背包或已穿戴的商品，仅在没有余额和账本时用副本核对实际清退范围。',
      '需要提示时写明特种金币全额继承；固定顺序货架时写明神秘商人的商品不继承（含已装备物品），并写明商人账本重置，来访、购买和领奖记录清空。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1043-merchant-inherit-scroll',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:43：说明神秘商人商品与余额的继承差异，修正极意卷轴有效期',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6dc637274「说明神秘商人商品与余额的继承差异，修正极意卷轴有效期」整理。提交时间 2026-12-29 10:43:48（上海时间），改了 2 个文件，新增 2 行、删除 2 行。',
    highlights: [
      'story_merchant_panel.json 的离开提示改为「依次购买，每件限一，离开即收摊。剧情与深渊竞技场可赚币。新周目保留余额，不继承本店商品。」',
      'item.json 中「地狱断章·极意卷轴」的描述改为「本周目持有时，全队对敌武器暴击伤害提高 20%，普通命中不变。」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1042-omni-merchant-item-source',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:42：全域搜索按订单解锁商人道具出处，道具和装备共用一次货架读取',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 54cdca13f「全域搜索按订单解锁商人道具出处，道具和装备共用一次货架读取」整理。提交时间 2026-12-29 10:42:32（上海时间），改了 2 个文件，新增 18 行、删除 15 行。',
    highlights: [
      'qol_v1_armory_atlas_panel.gd 把商人出处整理改为公开的 merchant_sources()。注释写明每次建目录只核一次正式货架，按商品类别分开编号，未见商人或尚未解锁时不把出处写进索引。',
      '结果按 equipment 和 item 分开。已公开的货号记为「神秘商人」和「剧情特种金币兑换」，未公开的记为「指定商店」。账本有效且来访次数大于 0 时，公开当前可购买的货号以及已有订单中的货号。',
      'qol_v1_omni_search_panel.gd 打开时只读取一次货架。道具若属于商人道具货号，就写出来源标签；装备条目使用同一次读取的装备部分。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1038-merchant-atlas-source',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:38：按正式货架与本档解锁进度标注图谱和全域搜索的神秘商人装备来源',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 eddc6886c「按正式货架与本档解锁进度标注图谱和全域搜索的神秘商人装备来源」整理。提交时间 2026-12-29 10:38:14（上海时间），改了 2 个文件，新增 26 行、删除 2 行。',
    highlights: [
      'qol_v1_armory_atlas_panel.gd 读取正式商人货架。注释写明正式货架校验商品名、类别和 source_id；见过商人后，仅对已购及当前解锁的装备公开出处。',
      '账本有效且来访次数大于 0 时，公开当前可购买的货号，以及已有订单中的货号。已公开的货架装备分组记为「神秘商人」，出处记为「剧情特种金币兑换」；尚未公开的记为「指定商店」。',
      '深渊层首领限定仍优先按原唯一掉落标注。全域搜索共用 get_all_equipment() 这份目录。图谱文案新增「神秘商人」和「剧情特种金币兑换」。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1034-ending-toolbar',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:34：固定尾声操作栏，避免片尾结束后继续探索被正文滚动区裁掉',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 010f1e8dd「固定尾声操作栏，避免片尾结束后继续探索被正文滚动区裁掉」整理。提交时间 2026-12-29 10:34:23（上海时间），改了 1 个文件，新增 7 行、删除 3 行。',
    highlights: [
      'ending_page.gd 把尾声正文滚动区和操作按钮放进同一个纵向布局，按钮移出正文滚动区。',
      '注释写明片尾退场后正文才完成换行，焦点跟随可能把按钮留在裁剪区外，因此底栏独立于正文滚动。',
      '正文滚动不再跟随焦点，滚动区纵向撑满，横向滚动仍关闭。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1032-merchant-clear-mail',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:32：登记商人合入、自然通关继承与二十封邮递验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 747b7e33f「一代1231：登记商人合入、自然通关继承与二十封邮递验收」整理。提交时间 2026-12-29 10:32:58（上海时间），改了 1 个文件，新增 16 行、删除 9 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新 01、07、09、11、17、25、29、30、32。29 改为 001–020 自然档分段验收通过，共 465 点，未验证单档连续集齐。30 改为 3ce4d528b 已接通三访、七件商品、特种币、装备效果与继承清账，自然三访、七件、首次通关、普通继承及重启冷读通过，余额 10009000 保留。',
      '新增 10:31 首次通关及继承：第 30 槽星标、通关数 1、继承资格齐全。普通继承仅在测试副本进行，原星标移至第 29 槽，新增第 30 槽二周目。',
      '3ce4d528b 本地合入 30 全部五份补丁，未纳入本机热更新。29 的 020 在真实星标下领取、交付，实收 1 枚印花、100 点，两端回访不重领。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1031-merchant-seven-offers',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:31：接通一代三访商人七件商品、特种币来源、装备效果与新周目清账',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3ce4d528b「接通一代三访商人七件商品、特种币来源、装备效果与新周目清账」整理。提交时间 2026-12-29 10:31:39（上海时间），改了 18 个文件，新增 866 行、删除 60 行。',
    highlights: [
      '正式商品共 7 件：星界代币增幅指环、名刀·正宗真打、地狱断章·极意卷轴、神圣埃癸斯之盾、贤者圣灵之泉、真·彩虹缎带、始源水晶之心。',
      '固定顺序每次只出售下一件，错过一次来访仍从原来的位次继续。离开提示改为「依次购买，每件限一。离开即收摊。剧情和深渊竞技场可获取特种金币。」',
      '结果页只读取本场已入账的商人特种币与圣泉。新周目只回收当周目商人系列，不反向修改所选通关档。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1027-enemy-list-bottom-padding',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:27：战斗名单按指令层实际底部偏移留白，五行末敌可完整点选',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9eda49031「战斗名单按指令层实际底部偏移留白，五行末敌可完整点选」整理。提交时间 2026-12-29 10:27:06（上海时间），改了 1 个文件，新增 4 行、删除 2 行。',
    highlights: [
      'battle_command_view.gd 的底部留白改为取原安全边距与指令根节点实际底部偏移中的较大值。',
      '注释写明指令根节点贴底时仍有场景偏移，避免末行的鼠标区域越过视口。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1025-epilogue-south-bridge',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:25：尾声导航标明双子已获救并指向南桥出口',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 62ffe3f6a「尾声导航标明双子已获救并指向南桥出口」整理。提交时间 2026-12-29 10:25:03（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 在尾声节拍、当前地图为非之世界、且双子救援已完成时，若路线提示非空，显示「双子已获救。」并附上路线提示。',
      '注释写明救援后仍在非之世界，先指向已开放的南桥；过桥后恢复纪事人的具体位置。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1023-finale-progress',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:23：记录终局对白、救援与第十八封信分段实走',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 27f7a111d「一代1231：记录终局对白、救援与第十八封信分段实走」整理。提交时间 2026-12-29 10:23:25（上海时间），改了 1 个文件，新增 12 行、删除 6 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新 01、10、28、29、30、32。29 记为 001–019 已有自然档证据，018 寄收与冷读通过，020 等通关星标。30 记为候选三访、七件、太阳之影及双子救援通过，10009000 特种币，待星标及真实继承。',
      '新增 10:23 终局对白与自然分支：26 候选 2c6d2416c、65c18ff06 已合入。10 正式战斗场景 21 项、07 正式地图首读和重启快进各 9 句通过，均预置影战结果。',
      '00 固定版 e5645b582 击败帝国猎龙队，第 12 槽 ch03_shipwreck。迷雾林获得叶纹信物 1 件，重访不重发。记录写明测试脚本遇到的转场超时、镜头外点击未认定为游戏缺陷。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1022-twins-compass-todo',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:22：撤离导航仪将双子救援显示为待办，按存档姓名提示单人行动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 83e92ddfc「撤离导航仪将双子救援显示为待办，按存档姓名提示单人行动」整理。提交时间 2026-12-29 10:22:24（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'qol_v1_mainline_compass_panel.gd 在当前节拍为 ch12_twins_saved 时，把导航目标显示为「救回双子」，不再沿用完成后的结果标题。',
      '注释写明调查裂口前只提示行动，避免误以为双子已经获救。若存档标记 sun_shadow_survivor 为 sol，再按存档显示名提示独自行动，无需补齐队伍。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1019-twin-rescue-read',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:19：双子救援旁白按完整台词独立记读，保留瓦达开路的居民来源',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 65c18ff06「双子救援旁白按完整台词独立记读，保留瓦达开路的居民来源」整理。提交时间 2026-12-29 10:19:22（上海时间），改了 1 个文件，新增 5 行、删除 1 行。',
    highlights: [
      'finale_sequence.gd 在救援演出时按节拍和 intro 分开显示开场旁白，其余情况仍保留瓦达开路的居民来源。',
      '注释写明开路首句来自仍在场的瓦达；救援演出开场是旁白，沿用无居民来源。救援旁白与进图开场同属一个节拍，按各自完整正文分开记读。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1019-enemy-list-center',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:19：战斗左下敌方名单按存活行数整体上下居中',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f618f2aa2「战斗左下敌方名单按存活行数整体上下居中」整理。提交时间 2026-12-29 10:19:07（上海时间），改了 2 个文件，新增 4 行。',
    highlights: [
      '排期新增「一代桌面 · 战斗敌方名单上下居中」：左下角按当前存活名单整体居中，单行对齐右侧第三行。保留原行高、点击区域和大字滚动。',
      '结果写明随敌人减少自动重排，保留目标编号，里程碑不变。代码注释写明名单未满时上下平分余量，大字模式溢出时仍从首行滚动。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1018-schedule-seven-batch2',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:18：排期更新 7 项独立功能校验结果，并新增扩展二批',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 工作区尚未提交的 docs/PROJECT_SCHEDULE.md 整理。文件修改时间 2026-12-29 10:18:16（上海时间），工作区校验和为 d23c375ba93c64ede71a8962a630038658f52320c3ebe397cde49067badbee1d。',
    highlights: [
      '此前已同步的「7 项独立功能与视听/性能打磨」状态，由「待跑全量自动化校验并记录结果」改为「已通过全部无头与 Python 自动化校验」。',
      '新增「7 项独立功能扩展二批」，记录按键映射、F12 截图、迷你 BGM 随身听、资料馆深化、UI 皮肤、默认关闭的监视浮标和离线 HTML 百科。状态写明已完成并通过全部无头校验、三语 PO 262 条对齐与 RELEASE_GATES_AUDIT_PASSED。',
      '这些排期改动仍未提交。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1017-sun-shadow-farewell',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:17：太阳之影告别按战果与实际台词登记已读，保留跳过与单次返场',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2c6d2416c「太阳之影告别按战果与实际台词登记已读，保留跳过与单次返场」整理。提交时间 2026-12-29 10:17:28（上海时间），改了 1 个文件，新增 2 行、删除 1 行。',
    highlights: [
      'sun_shadow_finale.gd 的告别对白改为按本次完整台词登记已读。注释写明两种战果与建队姓名都会改变告别正文。',
      '原有说明仍写明跳过告别对白与自然读完都回到裂口，只由后续尾声页登记通关星。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1012-crystal-chain-saves',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:12：记录职业晶石、连战结算及空铠后自然档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 b4724376f「一代1231：记录职业晶石、连战结算及空铠后自然档」整理。提交时间 2026-12-29 10:12:52（上海时间），改了 1 个文件，新增 10 行、删除 4 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新 12、24、30、32。12 改为七次整备、末波重建、八份暗物质及返图自动档防重通过。24 改为 e5645b582 同版标题读档、实战补给、保留量、数据库和冷读均通过。',
      '30 改为候选三访购齐、八将、新晶石及空铠通过，9719000 特种币，待自然通关继承。32 改为 33 站完整验收，继续秤心铺等站点。',
      '新增 10:12 同版主线与连战：00 完成职业晶石首访与重访，并冷读第 11 槽 ch02_crash_deist。12 正式配置八战暗物质 +8，金币 105→2367，返图无二次发放。30 私有候选进入 ch12_vata_path，余额 9719000。尚无真实星标继承，五份补丁继续留候选。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。工作区排期仍保留此前已同步的未提交 7 项独立功能记录。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1010-battle-idle-roster',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:10：战斗双方加入错峰待机，完整显示多敌名单并支持大字滚动与预览',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 8b259773c「战斗双方加入错峰待机，完整显示多敌名单并支持大字滚动与预览」整理。提交时间 2026-12-29 10:10:37（上海时间），改了 10 个文件，新增 367 行、删除 18 行。',
    highlights: [
      '排期新增「一代桌面 · 战斗双方待机与多敌名单」：队员和普通地面敌人错开轻跳，飞行敌人浮动，大型敌人和首领呼吸。保留专属帧动画，出招、受击及不可行动时让出姿势。',
      '敌方名单超过五行时默认完整显示，可切换大字滚动。切换字号只改行高，保留焦点和实际目标索引。',
      '新增独立预览 tools/battle_idle_preview.tscn，支持 1–10 只、每种数量三组。排期记录 Godot 隔离验证 30 组共 165 个位置、目标编号、滚动与动作切换，窗口复核 1、8、9、10 只。不改正式遭遇与数值。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1005-ten-groups',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:05：同步十组实走进度及王命、预言者存档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 c64e9e520「一代1231：同步十组实走进度及王命、预言者存档」整理。提交时间 2026-12-29 10:05:47（上海时间），改了 1 个文件，新增 12 行、删除 10 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新多组状态。12 改为七次整备、末波重建和 210 AP 通过，待正式配置八战暗物质实收与返图防重。21 记为 94f78129b 地区零收益提示，自然取材合成小屋与第 27 槽冷读、满包保护通过。',
      '27 记为自然退散与剧情战保留连胜通过，c922e2c78 修复始源神殿普通明怪漏计。30 记为候选三访购齐、八将及新晶石通过，9629000 特种币，待空铠、自然通关与继承。32 记为 26 站返程冷读通过。',
      '新增 10:05 续测：00 王命第二槽标题冷读后，改走村南街进宫，王命、旅行预言者两段完成并逐段重启，已保存第 4 槽 ch00_arrive_temple。30 候选交付暗物质 8 份进入 ch11_empty_armor，尚未解锁 018。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1003-hunt-chain-cave',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:03：让始源神殿普通明怪的当前波次参与连续讨伐，排除解谜与剧情战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 c922e2c78「让始源神殿普通明怪的当前波次参与连续讨伐，排除解谜与剧情战」整理。提交时间 2026-12-29 10:03:17（上海时间），改了 1 个文件，新增 14 行、删除 2 行。',
    highlights: [
      '连续讨伐原先只接受 world_random 或 scene_visible 来源。始源神殿明怪由现场波次组队，没有普通来源标签。',
      '新增判断只认返回场景为始源神殿、且来源就是本场当前波的遭遇：当前波没有来源标签，波次编号对得上，已交战编号非空并与来源一致。',
      '首领、带战斗类型、带剧情波次或带遭遇编号的战斗仍不参与。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1003-progress-notes',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:03：记录归乡、图鉴隔离与商人候选八连战进展',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 1afd5b33f「一代1231：记录归乡、图鉴隔离与商人候选八连战进展」整理。提交时间 2026-12-29 10:03:15（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 新增 10:03「00 合入与自然流程」。记录 f6d19a553 合入 22 图鉴换档隔离、32 沃水镇雨珠链待领提示，相关专项通过。',
      '00 在 e5645b582 隔离版新建五人队，跳过序章、首槽写入、重启读档、归乡与村长对话、王命第二槽写入通过，原槽不变。19 三个钓点实走完成，23 三城旧闻 26 句通过。',
      '30 私有候选沿同一存档打完八将。正式槽仍为一周目，未合入商人候选。下一步推进新晶石、自然通关与继承。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1002-bestiary-rain-beads',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:02：隔离跨档图鉴引用，提示沃水镇雨珠链待领谢礼',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f6d19a553「隔离跨档图鉴引用，提示沃水镇雨珠链待领谢礼」整理。提交时间 2026-12-29 10:02:17（上海时间），改了 2 个文件，新增 5 行、删除 3 行。',
    highlights: [
      '读档恢复图鉴时，不再清空原图鉴容器，而是换成新的字典。注释写明换档时同步更换图鉴容器，旧界面持有的引用不能写入新档，并保留原输入以支持自恢复。',
      '旅途记录里的沃水镇雨珠链：已领取谢礼时仍显示「谢礼已领」；雨珠链完成 6 段且尚未领取时，显示「回珠盒领取圣灵药 ×2」。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-1000-schedule-seven-items',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 10:00：排期补记 7 项独立功能与视听、性能打磨',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 工作区中尚未提交的 docs/PROJECT_SCHEDULE.md 整理。文件修改时间 2026-12-29 10:00:13（上海时间）。核对时该分支本地提交已到 590dabce8，领先远端 37 个提交，远端同名分支仍停在 918ebf093。',
    highlights: [
      '排期新增「一代桌面 · 7 项独立功能与视听/性能打磨（避开 Codex 00–32）」，负责人为 Antigravity，状态为「待跑全量自动化校验并记录结果」。',
      '该行记录的事项包括：补齐近期地图的探索音频与主题映射，并为场景环境音增加 0.45 秒淡入；为备份检查、存档改名和音乐盒面板补入场动效；研习院与公会完整模式分批填充卡片。',
      '同一行还记录标题页怪物收藏筛选、只读「万象资料馆」、战斗手感反馈，以及 5 套氛围预设。第 7 项写明本机 DevDataStudio 的音频检查与经济分析严格仅留本机不入库，因此没有把这些本机工具内容当作已发布功能。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0959-random-loot-check',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:59：实战核对普通怪随机掉落、胜利页返图入包和跨进程冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 590dabce8「一代1231 31：实战核对普通怪随机掉落、胜利页返图入包和跨进程冷读」整理。提交时间 2026-12-29 09:59:29（上海时间），新增 1 个文件，共 105 行。',
    highlights: [
      '新增 tools/check_gen1_static_random_loot.gd。脚本说明写明在空白临时 HOME 下，分别以无头、固定 30 帧的脚本启动 write 和 read 两个进程。',
      '读取进程会解析核对文件，并要求恢复中断档后回到大地图且内容匹配。写入进程要求没有中断档，也还没有该核对文件。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0955-group-acceptance',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:55：同步分组实走、共享修复与商人候选验收记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e5645b582「一代1231：同步分组实走、共享修复与商人候选验收记录」整理。提交时间 2026-12-29 09:55:39（上海时间），改了 1 个文件，新增 12 行、删除 7 行。截至本次核对，该分支领先远端 36 个提交，尚未推送，远端同名分支仍停在 918ebf093。',
    highlights: [
      'docs/GEN1_1231_PROGRESS.md 更新分组状态：02 记为预置剧情研习实战学会吸血，返图核对速查、雷达与名录 1/32 通过；07 记为预置影战后第五只碗、星标冷读和纪念卡导出通过，待自然撤离；16 记为自然航路登船、买卖找回、船位与靠岸通过。',
      '新增 09:55「00 共享修复与整合核验」：45041d10d 修复首次观星、制标本和两院庆祝动画名；第 30 槽自然档副本初次操作 105→335 G，体检 2/14，重复操作不重复登记。两院 8 个动画片段播放专项通过，未验可见窗口。',
      '同一节记录 30 以 881f90699 已提交脚本增量整合私有候选，标题读回七件及五把神兵、余额 9539000，预设资格下周目清货清账通过。正式仓库仍未接入，待真实通关继承。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0955-field-workbench-yield',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:55：野外工坊按队长地区收益筛选取材点，提示零掉落原因',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 94f78129b「野外工坊按队长地区收益筛选取材点，提示零掉落原因」整理。提交时间 2026-12-29 09:55:29（上海时间），改了 2 个文件，新增 35 行、删除 6 行。',
    highlights: [
      '野外工坊指南按战斗队首的等级，结合地区收益判断取材点。注释写明当前配方只使用普通材料，地区收益归零时即使遇到目标怪也不会掉料。',
      '同池的两张地图等级区间可能不同，零收益地图不能遮住可取材的入口。未配置等级的区域与战斗结算一样，保留正常收益。',
      '若已查到的地点对当前队长收益为零，提示改为「当前队长在已查到的地点收益为零，换合适等级的队长后再查。」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0955-postal-milestones',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:55：旧邮路按首次跨档位返回印花奖励，八环去重并防止重领终奖',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 13c2741cc「旧邮路按首次跨档位返回印花奖励，八环去重并防止重领终奖」整理。提交时间 2026-12-29 09:55:27（上海时间），改了 2 个文件，新增 25 行、删除 13 行。',
    highlights: [
      '旧邮路交付时，若当前任务已在完成列表中，会清掉进行中的任务编号，并返回 already_completed，不再再次盖章或发放物品。',
      '里程碑奖励沿用旧档已有印花，仅本次跨过门槛时返回新奖励：跨过 3 枚返回 wpn_mog_bell，跨过 6 枚返回 relic_thief_bracer，跨过 10 枚返回 title_speedy_green_postman。达到 10 枚时仍会打开速度加成。',
      '八环邮递把旧档里的环号统一成整数，只认 1 到所需环数内的不同编号。终奖 item_postman_ribbon 只在本次首次取得该环且八环已齐时返回。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0955-rest-circle-reload',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:55：大陆休息圈内读档和切队免弹窗，保留步行点按及重新进入',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3319789cc「大陆休息圈内读档和切队免弹窗，保留步行点按及重新进入」整理。提交时间 2026-12-29 09:55:05（上海时间），改了 2 个文件，新增 7 行、删除 1 行。',
    highlights: [
      '回到林地建立玩家后，大陆休整点会忽略初始重叠。注释写明读档及换队回到林地时先交还地图输入，原地点击或重新走入仍可休整。',
      '点按休整点时，大陆休整点只允许步行交互，与寻路占位规则一致。章节休整点仍按原来的可见地标处理。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0955-gear-slot-focus',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:55：调拨及撤销后恢复原装备部位键盘焦点',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 0fd2060c4「调拨及撤销后恢复原装备部位键盘焦点」整理。提交时间 2026-12-29 09:55:04（上海时间），改了 1 个文件，新增 12 行、删除 2 行。',
    highlights: [
      '调拨或撤销后部位按钮会重建。刷新后若当前没有焦点，会把键盘焦点放回原来的装备部位，便于继续选装。',
      '撤销和调拨成功后的刷新都改走这一步。若刷新后已有焦点，则不改动。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0954-static-battle-settlement',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:54：核验调合扣料、融合授技与战后掉落的跨进程读档和去重',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3914c003e「一代1231 31：核验调合扣料、融合授技与战后掉落的跨进程读档和去重」整理。提交时间 2026-12-29 09:54:33（上海时间），新增 1 个文件，共 95 行。',
    highlights: [
      '新增 tools/check_gen1_static_battle_settlement.gd。脚本说明写明：临时项目用同一独立 HOME 分两次运行，分别执行 write 和 read。',
      '冷读路径会恢复中断档；写入路径要求空白临时 HOME，并重置运行态后准备调合材料。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0953-academy-first-actions',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:53：修复研习院首次观星与制标本，兼容两院庆祝特效的原始动画名',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 45041d10d「修复研习院首次观星与制标本，兼容两院庆祝特效的原始动画名」整理。提交时间 2026-12-29 09:53:10（上海时间），改了 4 个文件，新增 14 行、删除 6 行。',
    highlights: [
      '观星状态读取 charted、标本状态读取 collected 时，原先把缺省空数组写进类型判断，首次没有该字段时判断不成立。现改为检查已保存的值本身是不是数组，不是数组时再补空数组。',
      '研习院与公会的像素特效若没有 default 动画，会改用导入时的「编号_cast」动画名；两种动画都没有时不播放。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0952-mainline-compass',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:52：主线导航仪显示当前目标与首领等级差，分队接力时先提示换队',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 15ec66aaa「主线导航仪显示当前目标与首领等级差，分队接力时先提示换队」整理。提交时间 2026-12-29 09:52:06（上海时间），改了 1 个文件，新增 31 行、删除 4 行。',
    highlights: [
      '主线导航仪新增当前主线目标。注释写明手动翻看其他篇章时仍保留当前目标，等级提示与地图追踪共用出战队伍和首领门槛。已通关或剧情完成时不显示这段目标。',
      '分队接力且当前篇章队伍等于待切换队伍时，先显示换队提示，避免拿上一队的均级判定下一场战斗。归乡且尚未接取首个任务时，显示对应的主线步骤。',
      '实时检测改为显示第几章、在队人数、持有金币和是否已通关。原「终局备战核对清单」标题改为「终局备战建议（可勾选，不影响主线推进）」。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0951-academy-registry',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:51：研习院授勋筛选与领奖后即时刷新，按竞速结算名次选择庆祝效果',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 901bd2bb2「研习院授勋筛选与领奖后即时刷新，按竞速结算名次选择庆祝效果」整理。提交时间 2026-12-29 09:51:20（上海时间），改了 2 个文件，新增 6 行、删除 3 行。',
    highlights: [
      '授勋面板的按钮闭包会捕获创建时的刷新回调。现先给面板加上 academy_refresh 信号，再让筛选和领奖通过该信号刷新，避免调用空回调。',
      '竞速结束时的庆祝效果改为读取 player_rank。名次为 1 时播放 fx_confetti_celebrate，否则播放 ui_level_up。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0950-static-settlement',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:50：核验锻造与鉴宝外置表、面板奖励到账和重复领取',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 881f90699「一代1231 31：核验锻造与鉴宝外置表、面板奖励到账和重复领取」整理。提交时间 2026-12-29 09:50:39（上海时间），新增 1 个文件，共 126 行。',
    highlights: [
      '新增 tools/check_gen1_static_settlement.gd。脚本说明写明在独立 HOME 的临时项目内以无头脚本运行，只操作进程内旗标和余额。',
      '脚本会查找面板按钮并触发按下；重复点击检查会模拟排队的第二次点击，用来检验回调自身的去重。用户数据目录不在临时 HOME 下时退出。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0950-ng-plus-slot',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:50：新周目预览绑定原通关槽，换位或替换后拦截旧确认并刷新列表',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f269df3ab「新周目预览绑定原通关槽，换位或替换后拦截旧确认并刷新列表」整理。提交时间 2026-12-29 09:50:33（上海时间），改了 1 个文件，新增 17 行、删除 2 行。',
    highlights: [
      '打开新周目预览时记下原通关槽的位置和记录引用。注释写明预览快照只核对内容，原槽和引用还要防止换位或被同内容副本替换。',
      '确认时若原位置已越界、该位置不再是原来的记录，或记录内容已不等于预览快照，会取消确认、刷新列表并回到第一条，提示「通关存档已变化，请重新选择」。关闭确认窗时清掉记下的槽位。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0950-search-focus',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:50：修复全域搜索与装备图谱开窗、选行及返回时的键盘焦点',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 1854479a5「修复全域搜索与装备图谱开窗、选行及返回时的键盘焦点」整理。提交时间 2026-12-29 09:50:27（上海时间），改了 2 个文件，新增 39 行、删除 4 行。',
    highlights: [
      '装备图谱和全域搜索开窗后把焦点放到搜索框。提交搜索词后，焦点移到第一条仍有效的结果。关窗时，若焦点仍在该层内，则交还原入口。',
      '重建结果行时，若焦点原本在这些行里，会保留滚动位置并把焦点放回当前选中行；否则滚动回到顶部。注释写明点选行时保留原滚动位置，避免键盘焦点落到底层。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0950-mognet-letter',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:50：旧八环邮递拒绝空地点与未知编号盖章，补回第七封代币数量',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 accbae8f6「旧八环邮递拒绝空地点与未知编号盖章，补回第七封代币数量」整理。提交时间 2026-12-29 09:50:01（上海时间），改了 1 个文件，新增 10 行、删除 8 行。',
    highlights: [
      '信件配置为空时返回 letter_not_found。注释写明旧档可能混有其他邮路的编号，空地点不能与缺失的配置相匹配并盖章。',
      '当前地点为空，或不等于原地点、也不等于世界合并后的备用地点时，返回 wrong_delivery_location。',
      '信件配置含 token_amount 时，成功结果会带回该代币数量。注释写明第七封以代币数量描述奖励，没有物品编号。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0949-defeat-return',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:49：战败返回只接受进页队伍与遭遇，阻止换档后重复切图',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 8ec995cf5「一代1231 · 战败返回只接受进页队伍与遭遇，阻止换档后重复切图」整理。提交时间 2026-12-29 09:49:51（上海时间），改了 1 个文件，新增 12 行、删除 11 行。',
    highlights: [
      '返回确认改为核对接页时记下的队伍、周目和遭遇，不再用按下当时重新读取的队伍和周目。注释写明延迟到达的返回键只能操作进页时的队伍与遭遇，不能借用刚读入的新档。',
      '回到标题的模式通知之后，若当前模式已不是标题，或已不是进页时的队伍与遭遇，旧败页不再安排一次切图。注释写明模式通知可同步读档或换页。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0948-group-windows',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:48：按用户确认补齐 00–32 窗口，记录自然返图和分组验收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 5defe049c「一代1231：按用户确认补齐 00–32 窗口，记录自然返图和分组验收」整理。提交时间 2026-12-29 09:48:08（上海时间），改了 2 个文件，新增 8 行。',
    highlights: [
      'docs/PROJECT_SCHEDULE.md 新增「一代桌面 · 一代1231 补齐 00–32 分组窗口」：用户确认 00 主窗口统筹，01–32 每组独立对话。原有 4 个窗口按实际任务归入 12、18、30、32，补开其余 28 个窗口。09:46 起覆盖 32 组，沿用两分钟接续、十分钟汇报和 12 月 31 日截止。',
      'docs/GEN1_1231_PROGRESS.md 新增 09:47 分组窗口记录：32 个分组首次全员运行已核实。07 隔离预置结局页导出两份 1280×800 PNG。30 私有候选已自然返图，正式接入仍待真实通关继承，未直接启用。',
      '这次没有改分组表的状态行。分组表状态在稍后的 e5645b582 更新。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0947-wave-gear',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:47：八将波间整备加入队员换装与卸装，下一波重算穿戴属性',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e1f9315af「八将波间整备加入队员换装与卸装，下一波重算穿戴属性」整理。提交时间 2026-12-29 09:47:02（上海时间），改了 1 个文件，新增 107 行、删除 3 行。',
    highlights: [
      '换装入口只在八将连战的前七次整备开放。注释写明普通连战、同首领换形和末波均不创建换装入口。',
      '选项只列出本人符合穿戴资格的装备，并保存原装备，避免确认时替换另一件。确认换装只提交库存交换，不重建当前演员，也不恢复生命或魔力。提示写明下一波重新计算属性。',
      '若确认时穿戴已变化，提示「穿戴已变化，请重新选择。」并刷新选项。换装失败时提示检查库存、背包容量和穿戴条件。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0943-wave-intermission',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:43：波间整备核对手记、周目与实时轮换资格，拒绝旧面板换人',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f8eb6fc1b「波间整备核对手记、周目与实时轮换资格，拒绝旧面板换人」整理。提交时间 2026-12-29 09:43:49（上海时间），改了 1 个文件，新增 9 行、删除 1 行。截至本次核对，该分支领先远端 20 个提交，尚未推送，远端同名分支仍停在 918ebf093。',
    highlights: [
      '波间整备在就绪时记下当时的手记和周目。核对是否仍是本场战斗时，周目变化或手记已被替换都会返回否。',
      '确认轮换并继续时，会再读当前遭遇的 allow_party_rotation。注释写明同一遭遇可原地撤销轮换资格，不能只信任建窗时的开关。出场与入场选择控件也必须仍然有效。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0941-battle-shortcuts',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:41：战斗快捷绑定与指令记忆核验本场手记和队伍，拒绝跨档旧操作',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 a92dc583f「战斗快捷绑定与指令记忆核验本场手记和队伍，拒绝跨档旧操作」整理。提交时间 2026-12-29 09:41:38（上海时间），改了 2 个文件，新增 24 行、删除 3 行。该提交之后还有波间整备的本地提交，见同日稍后的记录。',
    highlights: [
      '道具页就绪时记下当时的队伍运行态、手记和周目。注释写明快捷栏归属整场战斗，换波和换人仍用同一份手记，切档后旧输入永久失效。',
      '绑定快捷键、记住手动指令、召回条目和战斗指令召回，都会先核对本场快捷栏。魔法分类下绑定还要求当前角色等于切到该模式时记下的角色。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0940-hub-exit-refresh',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:40：研习院和公会大厅退场时取消子面板延迟刷新，避免访问已释放控件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6d94ea2b4「研习院和公会大厅退场时取消子面板延迟刷新，避免访问已释放控件」整理。提交时间 2026-12-29 09:40:45（上海时间），改了 4 个文件，新增 27 行、删除 22 行。其后还有战斗快捷栏的本地提交，见同日稍后的记录。',
    highlights: [
      '研习院和公会大厅改为由大厅自身延迟派发子面板退出后的刷新。注释写明同帧退场时随大厅撤销，避免延迟闭包再访问已释放的卡片和标签。',
      '台账新增「2026-12-29 · 09:40 上海时间 · 两院退场和分组验收」。04 记录自然档公会入口结算、重启读取与防重通过，并写明同时退出大厅与子面板会调用已释放控件，修改后单独关闭子面板均刷新一次，同时退出均不再刷新。',
      '同一台账还记录 15 的换装试穿与晋阶专项、20 的救援后返程，以及 25 的转职后治疗术与旧档收藏按钮拦截。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0939-magic-favorite-book',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:39：魔法收藏绑定打开时的手记，阻止换档后旧行改写新档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 0c33ee6e3「魔法收藏绑定打开时的手记，阻止换档后旧行改写新档」整理。提交时间 2026-12-29 09:39:09（上海时间），改了 1 个文件，新增 6 行、删除 2 行。该提交之后还有两院退场和战斗快捷栏的本地提交，见同日稍后的记录。',
    highlights: [
      '魔法页在就绪时记下当时的 journey_log。注释写明读档可保留同一队伍容器，旧页收藏不能落到替换后的手记。',
      '切换收藏时，若打开时记下的手记已不是当前手记，或收藏来源已变化，则直接返回。写入前再核对一次，收藏写入打开时记下的手记。',
      '该提交只改了 gdscripts/scene/ui/partyMenu/magic_page.gd，docs/ 没有随这次提交变动。configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0936-daily-contract',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:36：公会每日委托校验当日清单，并修复换档发错星尘和旧面板派遣',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 d0b1d5408「公会每日委托校验当日清单，修复换档发错星尘和旧面板派遣」整理。提交时间 2026-12-29 09:36:07（上海时间），改了 3 个文件，新增 27 行、删除 4 行。截至本次核对，该分支领先远端 16 个提交，尚未推送，远端同名分支仍停在 918ebf093。',
    highlights: [
      '不在当日清单中的委托会被拒绝。结算时先保存委托状态并加星尘，再加金币，避免金币通知同步读档后把星尘发给新档。',
      '每日委托面板记录打开时的档案。切档后旧面板关闭，旧的战术和派遣按钮不再替另一队接单。',
      '台账记录自然 ch11_eight_rifts 存档副本连按两次仅得 380 G、11 星尘，另起进程读回 485 G、51 星尘。29 的 018、020 在预置前置后连续投递及冷读通过，待自然解锁。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0935-upstream-minimap',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:35：救援后在展开的小地图标出已开放的逆流出口和距离',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 dac9be380「救援后在展开的小地图标出已开放的逆流出口和距离」整理。提交时间 2026-12-29 09:35:25（上海时间），改了 1 个文件，新增 27 行、删除 2 行。其后还有每日委托的本地提交，见同日稍后的记录。',
    highlights: [
      '非之世界在通往 restored_world 的终章路线已打开后，展开的小地图会标出 ToRestored。出口仍须核对可见性、碰撞和锁自身是否显示。',
      '附近地标原先不列出门牌未显示的出口；已开放的逆流出口即使门牌只在近处显示，也会列入，从而可以显示距离。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0934-equipment-hints',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:34：换装与试穿显示本人套装件数、已激活效果和专属装备胜场成长',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 7cd5f3beb「换装与试穿显示本人套装件数、已激活效果和专属装备胜场成长」整理。提交时间 2026-12-29 09:34:49（上海时间），改了 3 个文件，新增 52 行、删除 9 行。',
    highlights: [
      '换装页在候选说明前显示当前角色的套装件数和已激活效果，以及专属装备的胜场与成长状态。零胜和封顶也显示，阈值与荣誉页相同。',
      '试穿对比按候选装备投影后的穿着列出同样的提示。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0933-nil-return',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:33：补齐非之世界封路、裂口救援与南侧逆流返程提示',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 dac9b91ed「补齐非之世界封路、裂口救援与南侧逆流返程提示」整理。提交时间 2026-12-29 09:33:27（上海时间），改了 1 个文件，新增 10 行、删除 1 行。其后还有换装提示与小地图出口的本地提交，见同日稍后的记录。',
    highlights: [
      'expedition_progress.gd 在非之世界已封路、且通往 restored_world 的终章路线尚未打开时，追加「来路已封 · 」加上当前主线步骤文字。太阳之影未完成时取 ch12_sun_shadow，已完成时取 ch12_twins_saved。',
      '终章封路后，若出口是 ToRestored 且目标是 restored_world，标题前加上「南侧石桥」，并允许这条逆向出口进入返程提示。',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0932-search-atlas',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:32：全域搜索和装备图谱读档后重建目录，并拦截旧档收藏和鉴赏',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6ceaf052d「全域搜索和装备图谱读档重建目录，保留筛选并拦截旧档收藏和鉴赏」整理。提交时间 2026-12-29 09:32:43（上海时间），改了 2 个文件，新增 65 行。',
    highlights: [
      '全域搜索和装备图谱记下打开时的剧情旗表、队伍运行态和周目。来源已变时，选择、筛选、翻页、收藏、鉴赏和领奖不再执行。',
      '切档后沿用原筛选条件，按新档重建目录，页码回到 0，并清空选中项和详情滚动。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0932-cold-read',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:32：核对导航双槽、两院领奖与探索冷读进度',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 b99a90381「一代1231：核对导航双槽、两院领奖与探索冷读进度」整理。提交时间 2026-12-29 09:32:12（上海时间），改了 1 个文件，新增 12 行、删除 6 行。',
    highlights: [
      '台账把 01 记为体验中心入口、同帧保护与双槽冷读通过，待自然流程验收；02 记为结算及跨档专项通过，待自然战斗后返图打开速查；03 记为预置资格领奖、重载及防重通过，待从零竞速与远征。',
      '22 记为天气、预告与接触战斗场景通过，待完整战斗。28 记为三镇残图、机关、三泉鱼获与暗门专项冷读通过，待全程自然探索。29 补记 018、020 分段实景冷读通过，待连续实走。',
      '09:31 记录写明导航按槽索引 0→1→0 冷读后篇章与勾选正确。开拓者铜印受金币通知重入时，原发 700 G、40 星尘，修后单领和批领只结算一次。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0930-memoir',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:30：回忆墙与名录切档后重建，阻止旧短句和领奖写入新档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 5fca6cebf「回忆墙与名录切档重建，阻止旧短句和领奖操作写入新档」整理。提交时间 2026-12-29 09:30:34（上海时间），改了 3 个文件，新增 46 行、删除 7 行。',
    highlights: [
      '新增 qol_v1_memoir_session.gd。名录和回忆墙的按钮、草稿及领奖反馈只属于打开时的档案。',
      '切档后若菜单仍在原场景，关闭旧页并按原打开函数重建，避免旧控件的延迟信号写入新档。',
      '回忆墙的切换瞬间、星级、推荐短句、保存短句、点亮领奖、复制和全亮礼赞，在来源已变时直接返回。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0929-compass',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:29：主线导航仪切档时重定位篇章，并拦截旧档备战操作',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 7dbacc9e4「主线导航仪切档时重定位篇章并拦截旧档备战操作」整理。提交时间 2026-12-29 09:29:52（上海时间），改了 2 个文件，新增 23 行、删除 1 行。',
    highlights: [
      '导航仪记录打开时的剧情旗表、队伍运行态和周目。切档后，篇章按钮、备战勾选、精简模式和自动扫描不再改写新档。',
      '切档且面板仍打开时，下一帧把篇章改回当前存档的主线阶段，并提示「已按当前存档更新主线阶段与备战清单。」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0928-medal-receipt',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:28：公会勋章先记收据，防止金币通知重入重复发奖',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ed2e92bf2「公会勋章单领和一键领取先记收据，防止金币通知重入重复发奖」整理。提交时间 2026-12-29 09:28:15（上海时间），改了 1 个文件，新增 9 行、删除 6 行。',
    highlights: [
      'guild_chronicle_system.gd 新增 _commit_medals：先保存已领勋章和称号，再加星尘，最后加金币。',
      '单领和一键领取都改为先记下收据，再发放奖励，避免金币通知同步再次领奖或读档后回写旧档。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0927-group-handoff',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:27：记录双复苏药配单与四组专项验收进度',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 89a312b2f「一代1231：记录双复苏药配单与四组专项验收进度」整理。提交时间 2026-12-29 09:27:16（上海时间），改了 1 个文件，新增 6 行。',
    highlights: [
      '台账新增「2026-12-29 · 09:27 上海时间 · 分组交接」。隔离测试把世界树露水加入临时货架后，草稿已有 1 件露水时，F5 只填 1 件不死鸟之尾，重开两种都不再建议添购，12441 G 不变。记录写明未测试双药成交与窗口布局。',
      '02 青魔法速查的模拟受招、胜利结算、筛选、跨档与关闭清理通过，待自然战斗返图。22 预报与接触战斗数据专项一致；当时退出出现战斗资源错误，待区分原因。',
      '29 分别完成 018、020 交付，50、100 点，各 1 枚印花，待重启及连续路线。30 自然路线 35 层补给、34 层中断冷读，余 4659000、首访两件。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0925-roaming-boss',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:25：巡游首领接触时保留预告队序和领队等级加成',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 06273f722「巡游首领接触时保留预告队序和领队等级加成」整理。提交时间 2026-12-29 09:25:20（上海时间），改了 2 个文件，新增 17 行、删除 4 行。',
    highlights: [
      '接触巡游首领时沿用预告顺序，不再按图鉴顺序替换领队。预告中的首领若已不可用，则撤销该次遭遇。',
      '只固定标记已展示的领队等级加成。跨区接触仍按当地等级重算。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0925-blue-magic',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:25：青魔法速查随战后书库与切档刷新，并拦截旧档收藏及预演',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 da6becb38「青魔法速查随战后书库与切档刷新，拦截旧档收藏及预演」整理。提交时间 2026-12-29 09:25:17（上海时间），改了 1 个文件，新增 22 行。',
    highlights: [
      '速查打开期间比较队伍、剧情旗表、周目和青魔法书库。战斗结算直接替换书库时也会刷新，并提示「已按当前档案更新研习记录和收藏。」',
      '收藏和预演在来源已不是当前档案、按钮已禁用或面板正在关闭时直接返回。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0925-revive-fill',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:25：药店按倒地人数和现有订单补齐随身复苏药',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f2b24c76b「一代1231：按倒地人数和现有订单补齐随身复苏药，记录四窗口接续」整理。提交时间 2026-12-29 09:25:14（上海时间），改了 4 个文件，新增 53 行、删除 10 行。',
    highlights: [
      '队伍需求在仍有复苏缺口时，为可购买的随身复苏药增加填单按钮。批量订单会扣除其他随身复苏药草稿，避免同一缺口填两遍，并为其他商品预留金币。',
      '填单只写入草稿，仍由玩家确认购买。报价变化时提示重新打开队伍需求。',
      '排期新增「一代桌面 · 一代1231 四窗口定时接续」。台账记录隔离药店中两人倒地后变为一人，旧报价失效，重新填入不死鸟之尾 1 件，确认后 12441→11641 G。未验双复苏药同店及窗口排版。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0917-hunt-chain',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:17：连续讨伐手记补明剧情战、退散与成功逃跑的计数边界',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 a192a1852「补明连续讨伐手记中剧情战、退散与成功逃跑的计数边界」整理。提交时间 2026-12-29 09:17:32（上海时间），改了 1 个文件，新增 1 行、删除 1 行。这三次 09:17 的本地提交尚未推送，远端同名分支仍停在 918ebf093。',
    highlights: [
      'json/static/systems/hunt_chain.json 的 guide 把「混合敌群、逃跑或战败中断」改为「混合敌群、成功逃跑或战败中断」。',
      '原文「剧情、悬赏和首领战不参与。」改为「剧情、悬赏和首领战保留连胜，不计场次，也不消耗驱魔香。弱敌退散或驱魔香避战同样保留连胜。」',
      'configs/ 与 json/static/scene/ui/player_manual.json 没有变化。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0917-shop-care',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:17：药店按战后补血缺口和批购预算填单',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 b9df55773「一代1231：药店按战后补血缺口和批购预算填单」整理。提交时间 2026-12-29 09:17:26（上海时间），改了 4 个文件，新增 60 行、删除 2 行。',
    highlights: [
      'shop_party_needs.gd 在开启战后补血且仍有缺口时，按现有库存、保留数、容量和预算计算可填的恢复药数量。批量订单会先扣除其他商品占用的金币。',
      '可填数量大于当前草稿时出现填单按钮；预算或容量不足时保留原单。填单只写入草稿并定位货架，仍由玩家确认购买。需求或报价变化时要求重新打开队伍需求。',
      'docs/PROJECT_SCHEDULE.md 新增 2026-12-29「一代桌面 · 一代1231 多窗口两分钟扩展」一行，排期校验和变为 d6035b6ba68785b9f94c254ed3abe03a0aa82953163d259520cf05d2fe55be51。',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-29 · 16 / 24 药店按战后补血缺口填单」。无窗口复测中，确认购买后恢复药 3→208，12441→1891 G；另一轮在其他商品改为 80 件后，旧报价被拒，重开按剩余预算仅填 8 瓶。记录写明未验窗口排版与整合版全流程。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec29-0917-field-workbench',
    version: 'game-2026-12-29',
    date: '2026-12-29',
    title: '一代 12-29 09:17：野外工坊追踪仅查询缺料，入库后更新缺口与制作提示',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 51bde7c30「野外工坊追踪仅查询缺料，入库即时更新缺口与制作提示」整理。提交时间 2026-12-29 09:17:18（上海时间），改了 2 个文件，新增 33 行、删除 10 行。',
    highlights: [
      'field_workbench.gd 连接库存变化。仅当当前配方的计划与预览不同时刷新，避免无关掉落冲掉地点提示或制作回执。',
      '正在追踪的配方查询材料出没地点时，只查询仍缺的材料；已经不缺时刷新面板并返回。',
      '材料已齐时，若成品空间不足，提示「成品空间不足，请减少份数。」，否则提示「材料已齐，可在合成页确认制作。」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2329-title-commit',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:29：提交品牌统一、标题动效、热更新模拟与全怪物图鉴',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 918ebf093「feat(title,ui): 统一品牌名与HD-2D动效、新增热更新模拟及8433全怪物图鉴与发版自检」整理。提交时间 2026-12-28 23:29:29（上海时间），改了 29 个文件，新增 5611 行、删除 18 行。远端同名分支已指向该提交。',
    highlights: [
      'docs/PROJECT_SCHEDULE.md 在这次提交中新增 9 行，写入此前未提交的标题页与怪物列表排期，以及定时批量开发至 Batch 12 的状态。排期校验和为 986911eeca822c2a956c3b9c7a0756b94f04a129324a14aa86794fe3df61a2a9。',
      '提交纳入 title_monster_list_panel.gd（2482 行）、title_update_overlay.gd、title_update_simulator.gd、主菜单大气与按钮动效，以及 hd2d_panel_motion.gd。',
      '存档对照 save_record_compare_ui.gd、存档详情 save_record_details_ui.gd 和备份导出 save_backup_export_ui.gd 也在这次提交中。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2325-batch12',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:25：排期记下 Batch 12，三处存档界面接入弹窗入场动效',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 的 docs/PROJECT_SCHEDULE.md 整理。修改时间 2026-12-28 23:25:55（上海时间），校验和为 986911eeca822c2a956c3b9c7a0756b94f04a129324a14aa86794fe3df61a2a9。随后本地提交 918ebf093（2026-12-28 23:29:29，上海时间）写入该排期，并已推送到远端。',
    highlights: [
      '排期中定时批量开发一行的状态，由 23:16 的 Batch 11 记录，改为「Batch 1–11 全部完成并通过全绿无头校验；Batch 12（存档对照 save_record_compare_ui.gd、存档详情 save_record_details_ui.gd、备份导出选择器/重试窗 save_backup_export_ui.gd 接入 Hd2dPanelMotion）已完成」。',
      'save_record_compare_ui.gd、save_record_details_ui.gd 和 save_backup_export_ui.gd 的修改时间都是 2026-12-28 23:25:55（上海时间），三份脚本都预载了 hd2d_panel_motion.gd。',
      '怪物列表 title_monster_list_panel.gd 仍是 23:16:46 的版本，校验和 efb2d67cb4dffb79aa505b3f4e88f655769b692bae4d7c46fea08972b23c4414。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2325-shop-commit',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:25：提交深渊游商与外置数组类型修复，核验战后补给及四十层返场',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 040e7139f「一代1231：修复深渊游商与八项外置数组类型错误，核验战后补给及四十层返场」整理。提交时间 2026-12-28 23:25:56（上海时间）。提交后的台账校验和为 bc7de5e480e53b4b0cbc3ee40f224ddb894d3004c6b4d79b158ad42a0eac9590。远端分支随后到达 918ebf093，已包含这次提交。',
    highlights: [
      '分组表「24 用药与补给」改为：背包推荐、战中用药与战后补给在隔离版实走通过，待整合复测。「31 静态数据」改为：修复深渊游商等 11 处数组类型错误，待整合版动态结算。',
      '新增小节「2026-12-28 23:18 上海时间 · 31 外置数据、16 / 24 游商与补给、30 深渊筹款」。c30d40c 战中再用 5 次不死鸟之尾，未能击倒暴虐远古龙，第 27 轮最后出手前余 1397 HP。c30train45 原地走动实战五胜，余额 1539000→2839000。',
      'c24shop 首点游商时 abyss_trade_panel.gd 把 JSON 普通数组直接写入 Array[Dictionary]，无法交易，改为深复制后按原类型装入。compat-fixed 八项通过且无引擎报错。',
      'c24shopd 实走游商→药店→原层，24 瓶恢复药 7803→6603 G，特种币不变。c24careb 冷读中断后遭遇魔导战车，结算回执 21 瓶共 +1050 HP，库存 24→3，余额 3099000。',
      '提交时台账又追加：c24keep、c30budget 合计三场后余额 3879000，首次自然筹足余下五件所需 3700000。c30stock45 购入 90 恢复药、6 特级恢复药、3 不死鸟之尾、4 以太，共 9400 G。c30dragond 核准首领胜利后战果箱避让落点，实得弑龙神枪 2070 一件，39 层中断。筹足预算不等于完成购买。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2316-batch11',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:16：排期记下 Batch 11，怪物列表新增随机抽看与跳至最底',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 和 title_monster_list_panel.gd 整理。两处修改时间都是 2026-12-28 23:16:46（上海时间）。排期校验和为 4ebfcf81f323c7fce431addd2921c439fd088b4adeace5cfe99208caf20f4445，怪物列表校验和为 efb2d67cb4dffb79aa505b3f4e88f655769b692bae4d7c46fea08972b23c4414。23:16 时尚未提交；随后本地提交 918ebf093（2026-12-28 23:29:29，上海时间）写入这些文件，并已推送到远端。',
    highlights: [
      '排期中定时批量开发一行的状态，改为「Batch 1–10 全部完成并通过全绿无头校验；Batch 11（全怪物图鉴新增「随机抽看」与「跳至最底」快捷导航按钮并紧凑化提示条）已完成」。',
      'title_monster_list_panel.gd 由 23:05 的 2456 行增至 2482 行。等级行在「重置筛选」之后新增「随机抽看」按钮 RandomMonsterButton 和「跳至最底」按钮 ScrollBottomButton。',
      '「随机抽看」在当前筛选结果非空时滚到随机一张卡片；「跳至最底」滚到列表底部。同一行右侧提示为「↑↓ / PgUp / PgDn / Home / End」。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2305-batch10',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:05：排期记下 Batch 10，怪物列表新增重置筛选',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 和 title_monster_list_panel.gd 整理。两处修改时间都是 2026-12-28 23:05:36（上海时间）。排期校验和为 ba877d43c0cc7a7194e5e16c23c12af1609a09c139b69bbf29afd12c12f56315，怪物列表校验和为 d179c6c24c11f653a2de8a06bb808884fec71179ca4ea792843f832484278898。这些改动仍未提交。',
    highlights: [
      '排期中定时批量开发一行的状态，由 22:55 的 Batch 9 记录，改为「Batch 1–9 全部完成并通过全绿无头校验；Batch 10（全怪物图鉴新增「重置筛选」一键清空分类/等级/弱点/搜索条件）已完成」。相对 22:55 的排期，只有这一处状态变化。',
      'title_monster_list_panel.gd 由 22:35 的 2437 行增至 2456 行。等级行在弱点下拉之后新增「重置筛选」按钮 ResetFiltersButton。',
      '按下后播放点击音效，把分类、等级段和弱点恢复为全部，清空搜索词和搜索框，把弱点下拉选回第一项，刷新分类与等级按钮样式，再重新筛选。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2305-mail-commit',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:05：提交战斗列表点击拦截、深渊菜单修复与邮路核验',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f6d3fc816「一代1231：阻止战斗列表点击穿透，修复深渊菜单切场空引用并核验邮路」整理。提交时间 2026-12-28 23:05:50（上海时间），改了台账、battle_scene_input.gd 和 coliseum_abyss_scene.gd。提交后的台账校验和为 bb69b960332f064c890adb13b39dd485815ffc5c5f0992e14f61437dd1520cde。该提交尚未推送。',
    highlights: [
      '提交把此前未提交的 22:49 小节和 23:01 小节写入台账，并在 23:01 小节末尾追加 23:05 续测。',
      '23:05 续测，c30d40 直接挑战暴虐远古龙第 24 轮战败，最后一次出手前首领余 2302 HP。c30d40b 从同一中断 F5 推荐不死鸟之尾，艾吉斯 0→125，库存 6→5，余额不变，第 22 轮战败。',
      '保留 homes/read26-c30d47d，后续从 40 层 1799000 继续，优先核验战中复活和补给；首领掉落、解封、商人二三访仍未通过。战斗列表点击拦截和深渊菜单键先标记已处理，也随这次提交写入。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2301-abyss-floors',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:01：台账补记战斗列表点击、深渊菜单与楼层实走',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该文件修改于 2026-12-28 23:01:11（上海时间），校验和为 4f4ea52a975486815a2bbf9735dcdc7a65e74fcd450c3bc19a3bb96fd8838639，分支仍停在本地提交 569c9e608。相对 22:49 的 1dd6505f，文末新增小节「2026-12-28 23:01 上海时间 · 11 / 24 战斗列表点击、30 深渊菜单与楼层」。这段台账仍未提交。',
    highlights: [
      '隔离 coins30，Godot 4.6.3。c30descend 首次点击风珠未计入，校正测试窗口原点后 c30d49 从 49 层走至 47 层并中断。c30d47 在 41 层遭两只巨蜥团灭。c30d47b 第五轮点生鱼片 (215.89,460.99)，结算提前开始，指令角色由 4 变 2，待用物为空，库存仍为 7。',
      'battle_scene_input.gd 在道具或技能列表可见期间拦住坐标选人和角色直接点击，保留 GUI 处理。隔离输入探针中，打开列表时普攻 / 换人由 3 / 2 变为 0 / 0，关闭后为 3 / 2。另修复深渊 F5 先切场景再取视口的空引用，c30d47c 虽到 40 层但报两次 coliseum_abyss_scene.gd:536，改为先标记输入已处理。',
      'c30d47d 同一 47 层中断另开目录，F5 用针、解谜、战斗、返场、菜单中断均无脚本报错。五次生鱼片中三次点位命中后方敌人 0，均正确进入选人，确认后塞拉每次回复 200，库存 7→2。实戴戒指 1539000→1799000，到 40 层，正式槽仍为 711af942。仅为隔离候选分支实走，尚未接入七件商品，未计入整合通关。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2300-abyss-menu',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 23:00：深渊场景打开队伍菜单前先标记菜单键已处理',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 gdscripts/scene/map/coliseum_abyss_scene.gd 整理。该文件修改于 2026-12-28 23:00:45（上海时间），校验和为 664e8c791fa3f053431aa51bed2dd21cfdce1cee5c2c667579f1761388a0ea5d，现为 706 行。分支仍停在本地提交 569c9e608。这处改动仍未提交。',
    highlights: [
      '_unhandled_input 在按下菜单键时，原先先调用 EXPLORE.open_party_menu(self, RUN.SCENE_PATH, _player)，再标记输入已处理。',
      '现在先执行 get_viewport().set_input_as_handled()，再打开队伍菜单。新增注释写明：打开队伍菜单会立即移除本场景，先标记输入已处理。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2258-action-list',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:58：指令列表可见时，点击不再穿透到场上角色',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 gdscripts/scene/battle/battleScene/battle_scene_input.gd 整理。该文件修改于 2026-12-28 22:58:20（上海时间），校验和为 5780f3ef703462da0157f7ad50aef83f879cbcdcd33aa4b938c99c06d789ce40，现为 576 行。分支仍停在本地提交 569c9e608。这处改动仍未提交。',
    highlights: [
      '新增注释写明：指令面板在 GUI 分发前已收到按下事件。列表及淡出期间不能让同一次点击穿透到场上角色。',
      '新增 _action_list_visible()，读取 UI/ItemDialog；节点存在且在树中可见时返回真。',
      '_select_target_visual_from_position、_handle_enemy_visual_click 和 _handle_party_visual_click 在开头检查该方法，列表可见时直接返回假，不再按场上位置选目标。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2255-batch9',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:55：排期记下 Batch 9，标题更新浮层补充退树释放',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 和 title_update_overlay.gd 整理。排期修改于 2026-12-28 22:55:35（上海时间），校验和为 01c272f3eb74b3015ae0ed9bc998be4fd701236a34abef6faf4d698c214791cb；标题更新浮层修改于 22:55:34（上海时间），校验和为 db809ee20c8efb6e08d448d3b5d276d56d68c7936479a997b1b73d8a0f501914。分支仍停在本地提交 569c9e608。这些改动仍未提交。',
    highlights: [
      '排期中定时批量开发一行的状态，由 22:46 的「Batch 1–7 完成并通过全绿无头校验；Batch 8（体验与辅助中心 qol_experience_hub_menu.gd 接入最近访问快捷条并完成三大大厅脚本无头加载校验）已完成」，改为「Batch 1–8 全部完成；Batch 9（补充 title_update_overlay.gd 退树释放与 git 暂存区/DevDataStudio 零入库隔离核查）已完成，全部三套无头校验全绿」。相对 22:46 的排期，只有这一处状态变化。',
      'title_update_overlay.gd 现为 1114 行。当前文件有 _exit_tree()：若 _blur_tween 不为空且仍有效，就停止该补间并置空；然后清空 _preset_buttons，并把 _blur_material 置空。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2249-mail-abyss',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:49：台账补记 008、017 邮路实走与深渊筹款分支',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该文件修改于 2026-12-28 22:49:49（上海时间），校验和为 1dd6505fc40d088c788c932fe8ca416f919df4e807492f9eb9b2b643164be533，分支仍停在本地提交 569c9e608。相对已同步的 0b261c0c，分组表「29 邮递」改为 002–017、019 实走冷读通过，只剩 018、020 待逐封实走，并在文末新增小节「2026-12-28 22:49 上海时间 · 29 世界树及研究帐篷、30 深渊筹款分支」。',
    highlights: [
      '隔离 coins30，Godot 4.6.3，主线第 30 槽 504a2371 两份独立副本。008 改用大陆已解锁的世界树入口；017 先向西走近研究帐篷，再从帐篷内向南走到出口可见后点击。两条线路从迷雾林北飞到 y=999 时西行都停在 (1008.5,999)，改由 y=966 西行抵达裂口。未改地图。',
      'mail30-8-run、cold 世界树精灵守卫至世界裂口测绘信使，正文 140 字，1 枚、25 点，摘要 76898cfb。mail30-17-run、cold 研究帐篷学者至迷雾林森林哨戒队长，正文 125 字，1 枚、20 点，摘要 553b53af。均核对寄收取消重试、交付前后阅读、前 29 槽不变、冷读回访两端及正式档不变。剩 018 需完成 ch11_empty_armor，020 需完成 ch12_epilogue 并持通关星标。',
      '30 对照经济规格 3.4 与 story_merchant_visit.gd，商人出现后离图即消耗机会，未擅改门槛。深渊分支从战前自然槽 711af942 进入。play30-c30arena 首战流沙巨蜥两只，实戴 2301，759000→1019000，返图后中断。c30resume 再胜两场，逐场 260000，第三胜最高 51 级、1539000。深渊排除商人，仍只 1 访 2 笔，正式槽未改。这只证明场内筹款，不代表已带出、已购买或通关。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2246-batch8',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:46：排期记下 Batch 8，体验与辅助中心接入最近访问快捷条',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 和 qol_experience_hub_menu.gd 整理。排期修改于 2026-12-28 22:46:00（上海时间），校验和为 1cf060915a88a512e5421fd8bba878347f8e52f808e204fa86116e9b08a8b7a9；体验与辅助中心脚本修改于 22:45:59（上海时间），校验和为 4bd7e60780e3fa27ee8d85630af15d5559030b0ae9995d3233003c25880e19b2。分支仍停在本地提交 569c9e608。这些改动仍未提交。',
    highlights: [
      '排期中定时批量开发一行的状态，由「Batch 1–6 完成并通过全绿无头校验；Batch 7（全怪物图鉴新增「对比」按钮与双怪 12 项属性并排差值对比浮层）已完成」，改为「Batch 1–7 完成并通过全绿无头校验；Batch 8（体验与辅助中心 qol_experience_hub_menu.gd 接入最近访问快捷条并完成三大大厅脚本无头加载校验）已完成」。相对上次同步的排期，只有这一处状态变化。',
      'qol_experience_hub_menu.gd 相对已提交版本新增 1 行，现为 2257 行。新增行在工具行加入按钮之后，调用 hub_recent_bar.gd 的 install，参数为 root、tools_scroll、tools_row、"qol_hub" 和 UI.BORDER_GOLD。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2236-eight-generals',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:36：提交八将七次整备和统一结算，记录商人预算缺口',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 569c9e608「一代1231：核验八将七次整备和统一结算，记录商人跨门槛预算缺口」整理。提交时间 2026-12-28 22:36:29（上海时间），只改 docs/GEN1_1231_PROGRESS.md，校验和为 0b261c0cd42da7973d99a3911a5ba319f03b2a6a0d927cff369990f84ebfd8c3。',
    highlights: [
      '提交写入此前未提交的 22:22 小节，并追加 play30-c30waves11c：艾吉斯从特技分组使用水遁与火遁，MP 逐次扣 18。第八战切换分组时临时脚本访问已释放的按钮，停止该隔离进程，不计战败。d 版加长波间等待、刷新后重新按技能编号取按钮并校验行动者，末战改用火遁。',
      '22:36 play30-c30waves11d 第 30 槽重新进入，七次整备，实耗特级圣水 1 和生鱼片 7，第 48 回合第 257 次攻击击破裂口守军。五人存活、无异常，统一结算暗物质 144 共 8，2301 双倍实收 90000，仅记一次。余额 849000，2367G。',
      '30 自然流程暴露预算问题。战前等级 41/44/40/40/40，战后 76/78/75/74/74。胜利页账本仍为 1 访，返图再出大陆后正式槽已为 3 访，商人仍只有首访两笔，距购齐缺 2851000。不能将本档认作七件通过。七件未接入，未推送。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2235-monster-compare',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:35：排期记下 Batch 7，怪物列表新增双怪对比',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 和 title_monster_list_panel.gd 整理。排期修改于 2026-12-28 22:35:57（上海时间），校验和为 097fd45e43329e0bddf840f0234f1e5676cfa4b3b18447090e739a49d2038d1d；怪物列表修改于 22:35:56（上海时间），校验和为 9a400f019e4e03a3c7465806ac080bf8e3f39d8502728f8f8c092a5204b704c9。这些改动仍未提交。',
    highlights: [
      '22:25 排期状态曾记 Batch 6 已完成：全怪物图鉴新增「元素弱点」下拉筛选。22:35 状态改为「Batch 1–6 完成并通过全绿无头校验；Batch 7（全怪物图鉴新增「对比」按钮与双怪 12 项属性并排差值对比浮层）已完成」',
      'title_monster_list_panel.gd 由 22:26 的 2245 行增至 2437 行。22:26 已有弱点下拉：全部弱点，以及火、冰、雷、风、土、水、圣、暗',
      '卡片新增「对比」按钮。先选一只作为对比目标 A，再点另一只，打开「双怪属性并排对比」。浮层并排显示 12 项：等级、HP、MP、物攻、物防、魔攻、魔防、速度、精神、经验、金币、职业点，中间显示 A 减 B 的差值',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2222-eight-rifts',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:22：台账补记 00/12/24/25/30 八道裂口连战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该文件修改于 2026-12-28 22:21:48（上海时间），校验和为 e5d395b5f4a2d8848aa064385752dd233579c545c75b41495355c97618aeb322，分支仍停在本地提交 cb002fe9e。相对 PR 968 已同步的 fdf4cc98，只在文末新增小节「2026-12-28 22:22 上海时间 · 00/12/24/25/30 八道裂口连战」。这段台账仍未提交。',
    highlights: [
      '隔离 coins30，Godot 4.6.3，play30-c30rations11 冷读 66459825。药棚购入的特级圣水 4、防护符文实穿与裂口图均保留。海角镇两场普通遭遇各得 24000 特种币，711000→759000。鱼铺买 8 生鱼片与 1 解毒药，1005→165G。黄昏宿舍实扣 60G，满血满魔出营地。第 30 槽 711af942，105G。',
      'play30-c30waves11 第二次波间整备中，脚本直接向内嵌弹窗输入未能移动焦点。临时独立界面复核后，改从根视口输入上下键和确认键，继续用 F5 推荐、鼠标确认实际物品。未修改游戏或存档。',
      'play30-c30waves11b 七次整备均显示下一战，冰将之后对纳哈特、艾吉斯各用 1 特级圣水，各解除两项状态。随后五份生鱼片实际各恢复 200 HP，逐次核扣。纯强力斩到末战第 63 回合，第 313 次攻击前守军余 650 HP，随后全灭。未计胜利。',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2215-release-gates',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:15：新增导出门控与怪物资源健康自检，排期记下 Batch 5',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 tools/audit_title_and_release_gates.gd 和 docs/PROJECT_SCHEDULE.md 整理。两处修改于 2026-12-28 22:15:41（上海时间），分支停在本地提交 cb002fe9e。这些改动仍未提交。',
    highlights: [
      '新增 audit_title_and_release_gates.gd，81 行。脚本只读检查导出门控字符串、品牌名、标题素材，以及怪物数量、立绘和活动区域',
      '门控检查覆盖 title_update_simulator.gd、quick_assist.gd、data_loader.gd 和 title_monster_list_panel.gd，要求包含编辑器且非导出模板的判断',
      '排期状态新增 Batch 5 已完成。Batch 4 的写法去掉了 0.65s，并把「已完成」改成「完成」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2208-rift-stock',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:08：提交第015与019封邮路、黄昏住宿和裂口备战记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 22:08:55（上海时间）的本地提交 cb002fe9e「一代1231：核验第015与019封邮路、黄昏住宿和裂口备战」整理。该提交只改了 docs/GEN1_1231_PROGRESS.md。此前未提交、已在 PR 967 同步的 22:02 邮路和宿舍记录随这次提交入库，下面只记其后新增的内容。提交尚未推送。',
    highlights: [
      'play30-c30train11 在营地西南自然遭遇守护巨像，金币 573→1952，未掉特种币。第 30 槽 663220e2',
      '裂口遭遇后 2301 实收 44000，667000→711000。瓦达发 109 一份，联合研究帐篷两次交谈共发 2047 一份。末槽 4c37cefb，纳哈特带石化',
      '22:08 play30-c30stock11 用金针解除纳哈特石化，艾吉斯装备 2047。裂口救济药棚批量购入后实扣 1220G，剩 1005G。archive30-rift 摘要 66459825da6d35',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2205-eclipse-mood',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:05：标题页按时段切换日蚀三态氛围，标题 BGM 以 0.65 秒淡入',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区在 2026-12-28 22:05:50（上海时间）的未提交改动整理。对照的是这三处相对 PR 967 已同步版本的实际差异。这些改动仍未提交。',
    highlights: [
      'main_menu_atmosphere_fx.gd 由 312 行增至 347 行。按系统小时划分 dawn、eclipse_dusk、starlight_night：17–19 点为日蚀黄昏，20 点至次日 5 点为星夜，其余为晨曦',
      '绘制时增加随时段变化的天光底晕，并把标题处日蚀光晕从固定金色改为随时段变化的颜色。周围放射线仍是原来的金色',
      'main_menu.gd 在播放标题 BGM 后，非无头时先把音量降低 18 dB，再用 0.65 秒正弦缓出补间回到原音量。这段只有淡入',
      '排期状态缩短了 Batch 1 至 Batch 3 的写法，并新增 Batch 4 已完成：标题日蚀三态时段氛围光影与 0.65s 标题 BGM 柔和淡入',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2202-shelter-mail',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 22:02：台账补记后山与酒窖邮路，以及黄昏避难宿舍恢复',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该文件修改于 2026-12-28 22:02:43（上海时间），分支仍停在本地提交 2e5c91047。这段台账仍未提交。',
    highlights: [
      '第 29 组邮递说明改为 002–007、009–016、019 实走冷读通过，008、017、018、020 待逐封实走',
      'mail30-15 从晨辉郊外牧羊人接到后山清泉黑陆行鸟饲养员，正文 139 字，1 枚、15 点，摘要 a6ef7a89',
      'mail30-19 从酒窖钢琴演奏家交到古王陵远古英雄英灵，正文 143 字，1 枚、30 点，摘要 2eb7f87c。古王遗都南口直点东北未通行，改经 (640,455) 和 (870,430)',
      'play30-c30shelter11 冷读保留合流五人、禁换队与合流回执。索尔换上 2139，原 34004 返包。西南避难宿舍实扣 60G，633→573G，特种币 667000 不变。艾吉斯从 0 恢复到 371 HP，五人 HP/MP 全满。第 30 槽 1e98a9b0',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2156-hub-recent',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:56：公会与研习院大厅挂载最近访问快捷条，排期记下 Batch 3',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的大厅脚本和排期整理。核对时该分支停在本地提交 2e5c91047。这些改动仍未提交。',
    highlights: [
      '新增 hub_recent_bar.gd：记录当前会话在快捷区点开过的模块，最多 4 项；未点击时自动隐藏不占空间，点击胶囊可直接重开对应模块',
      'academy_hub_menu.gd 与 guild_hub_menu.gd 各新增 1 行，分别以 academy_hub、青色边框和 guild_hub、金色边框安装该快捷条',
      '排期中定时批量开发一行的状态改为 Batch 1 已完成，Batch 2 已完成，Batch 3 已完成。上一版写的是 Batch 1 已完成并通过无头校验，Batch 2 已完成',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2156-mail-join',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:56：提交第014与016封邮路、战舰改制和黄昏合流记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 21:56:25（上海时间）的本地提交 2e5c91047「一代1231：核验第014与016封邮路、战舰改制和黄昏合流」整理。该提交只改了 docs/GEN1_1231_PROGRESS.md，新增 10 行、删除 1 行。提交尚未推送。',
    highlights: [
      '第 29 组邮递说明改为 002–007、009–014、016 实走冷读通过，008、015、017–020 待逐封实走',
      'mail30-14 从黑魔回廊 BlackMaster 接到观星台时钟轮盘星术师，阅读 154 字，摘要 68a560f6。mail30-16 从晨辉郊外 TempleMessenger 接到白魔讲堂白眉，阅读 133 字，摘要 13bf9f2e。两封各自 1 枚、20 点，未合并进主线档',
      '忆纱收 167 战舰零件 1，换得 2139 云桥动力铠 1，再点提示零件不足。古魔道废墟记录双月星图，黑魔法师与魔道士解锁',
      '21:56 飞抵黄昏界后合流旗生效，实际队伍五人，不能再切换分队。一次性入账 100000，567000→667000。第 30 槽 ch11_eight_rifts，archive30-united 摘要 4fc81b3c562b7b',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2146-siege-commit',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:46：提交秘法都攻城结算、医务员恢复与道具选人复现记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 21:46:27（上海时间）的本地提交 9581420c8「一代1231：核验秘法都攻城结算与医务员恢复，记录道具选人复现」整理。该提交只改了 docs/GEN1_1231_PROGRESS.md，新增 9 行。提交尚未推送。',
    highlights: [
      '此前未提交的 21:42 小节随提交写入，并新增 21:46 的攻城结算与下一批安排',
      'play30-c30siege10e 第 44 回合纳哈特击破超舰，2301 实收 90000 且仅记一次，477000→567000，贤者解锁',
      '返回大陆 (1520,488)，633G。第 30 槽 ch10_half_mask。下一批先核对 14 30、16 30 的投递与冷读',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2145-modal-motion',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:45：确认弹窗、开场回放与外观选择接入弹窗入场动效',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的界面脚本和排期整理。核对时该分支停在本地提交 9581420c8。这些改动仍未提交。',
    highlights: [
      'menu_confirm_popup.gd、opening_replay.gd 与 character_appearance_dialog.gd 各新增 1 行，调用 hd2d_panel_motion.gd 的 animate_modal_open，时长分别为 0.15、0.18 和 0.16 秒',
      '排期中定时批量开发一行的状态改为 Batch 1 已完成并通过无头校验，Batch 2 已完成',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2143-schedule-monster-filter',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:43：排期新增定时批量开发，怪物列表补上等级筛选与复制档案',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/PROJECT_SCHEDULE.md 与 title_monster_list_panel.gd 整理。该分支停在本地提交 704db9584。这些改动仍未提交。',
    highlights: [
      '排期文末新增「一代桌面 · 定时批量开发至 00:00（严格隔离 DevDataStudio）」，时段为 21:42 至 2026-12-29 00:00 上海时间，每 10 分钟一轮，状态为定时已启动、Batch 1 进行中',
      '该行约束开发期数据工坊相关改动仅留本机，严禁提交或推送至远端',
      'title_monster_list_panel.gd 由 2074 行增至 2218 行。当前有等级筛选：全等级、Lv.1–30、Lv.31–80、Lv.81–150、Lv.151–200，以及卡片上的「复制档案」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2142-siege-items',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:42：未提交台账记录超舰攻城复战与道具选择',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该文件修改于 2026-12-28 21:41:53（上海时间），分支仍停在本地提交 704db9584。这段台账随后在 21:46:27 随本地提交 9581420c8 写入。',
    highlights: [
      '新增小节「2026-12-28 21:42 上海时间 · 00/11/24/30 超舰攻城复战与道具选择」',
      '旧王国八战后光队 35/36/34，金币 510→714G。海角镇购物后为 74G、453000 特种币；离店后第二次随机遭遇 2301 双倍实收 24000，末槽 5035e9be 冷读确认余额 477000',
      'c30siege10 第 54 回合团灭，塞拉带石化进场。随后用金针解除石化。第 8 回合道具选择复现按钮失效且行动者 2→0，记录写明不能算修好',
      'c30siege10d 九次道具选人保持原行动者。第 40 回合最后一次攻击前超舰 1118 HP，随后团灭。升级后艾吉斯攻击 67。c30med10 经医务员免费恢复后返大陆，第 30 槽 8788a74e，74G、477000 特种币',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2140-jobs-overlay',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:40：开发期覆盖表写入职业表，仅缩进与正式表不同',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据桌面工作区被忽略的 local/dev_data_studio/ 覆盖文件整理。manifest 与职业覆盖表修改于 2026-12-28 21:40:18（上海时间）。正式 json/job/jobs.json 没有改动，这份覆盖没有提交。',
    highlights: [
      'manifest revision 5，note 为 save_overlay:job/jobs.json，overlay_files 列出 job/jobs.json',
      '覆盖表与正式职业表解析后的对象相同，没有字段值差异；正式文件用制表符缩进，覆盖文件改用空格缩进',
      '此前 21:35:55 的 manifest 为 revision 4，overlay_files 为空，note 为 discard_all，当时覆盖目录为空',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2137-studio-reset',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:37：未提交的开发期数据工坊补上按基准字段的公式与重置操作',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 21:40（上海时间）尚未提交的开发期数据工坊文件整理。该分支停在本地提交 704db9584。这些工坊文件在 21:36 至 21:37 再次改写，仍未提交。',
    highlights: [
      'formula_engine.py 由 438 行增至 450 行。当前默认公式在怪物和角色下按 hp、mp 和 _default 分组，在装备下按 price 和 _default 分组',
      'widgets.py 由 2510 行增至 2558 行。当前可见「锁定新基准」「同步相关属性」「重置本条为默认」，以及公式区的「基准字段」「重算」「重置本项公式」「全局默认公式」',
      'main.py 由 638 行增至 669 行，主工具栏当前可见「撤销」「重置当前表」和「全局重置」。data_store.py 仍为 1094 行，但校验和已变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2135-overlay-discard',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:35：开发期覆盖被全局丢弃',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据桌面工作区被忽略的 local/dev_data_studio/manifest.json 整理。该文件修改于 2026-12-28 21:35:55（上海时间），当时覆盖目录为空。正式装备表和怪物表没有改动，这次丢弃没有提交。',
    highlights: [
      'manifest revision 4，overlay_files 为空数组，note 为 discard_all',
      '此前记录的装备覆盖表与怪物覆盖表当时已不在 overlay 目录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2130-formula-engine',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:30：未提交的开发期数据工坊增加联动公式',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 21:30（上海时间）尚未提交的开发期数据工坊文件整理。该分支停在本地提交 704db9584。这些工坊文件仍未提交。',
    highlights: [
      '新增 formula_engine.py，438 行，说明是用 AST 安全求值的关联属性公式引擎，并持久化用户预设',
      'data_store.py 变为 1094 行，新增 compute_linked_sync 与 batch_linked_sync。widgets.py 增至 2510 行，加入实时联动、可编辑联动公式和勾选联动同步',
      'main.py 增至 638 行。这些文件仍未提交，也尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2126-oldnews-mysidia',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:26：提交四句旧闻自然回访、满槽覆盖与秘法都攻城首战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 21:26:30（上海时间）的本地提交 704db9584「一代1231：记录四句旧闻自然回访、满槽覆盖与秘法都攻城首战」整理。该提交只改了 docs/GEN1_1231_PROGRESS.md，新增 9 行、删除 1 行。提交尚未推送。',
    highlights: [
      '第 23 组居民与烬堡改为：回访、交料与药铺专项通过，候选版自然进城四句旧闻及二次交谈通过，待整合版复测',
      '新增小节「2026-12-28 21:22 上海时间 · 23 四句旧闻与 00/25/30 秘法都备战」。工厂城与旧王国的两次交谈均依次显示两句原文、一句旧闻、一句近况；秘法都两次点击学生均依次显示两句原文、两句旧闻与一句近况',
      '满槽后通过存档界面确认覆盖隔离副本末槽，前 29 槽逐条不变，摘要 5265cbd0。光队练级至 34/35/33 后门槛放行',
      '观星台观测后三门课程含 mirage_meteor。苏菲攻城首战第 40 回合团灭，第 39 回合最后一次攻击前攻城阵仍有 3736 HP，未计过关',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2125-dev-overlay',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:25：开发期覆盖表写入装备价格与林地野狼数值',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据桌面工作区被忽略的 local/dev_data_studio/ 覆盖文件整理。equipment 覆盖表修改于 2026-12-28 21:24:37（上海时间），怪物覆盖表和 manifest 修改于 21:25:29。正式 json 没有改动，这些覆盖没有提交。',
    highlights: [
      'manifest revision 2，note 为 save_overlay:monsters/normal_monsters.json，列出 equipment/equipment.json 与 monsters/normal_monsters.json',
      '覆盖表中狙击者价格 1200→4184、售价 600→1395、攻击 12→17；刺客小刀价格 1800→3695、售价 900→1848；秘银匕首价格 700→1677、售价 350→838',
      '覆盖表中林地野狼经验 12→9、金币 10→8、HP 28→26、最大 HP 28→21、物攻 10→6、物防 4→3、魔攻 10→8、魔防 4→3、速度 8→7、精神 8→6',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2112-shadow-commit',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:12：提交影乡传承、寄体首领奖励与族长回访记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 21:12:16（上海时间）的本地提交 ef5a985af「一代1231：核实影乡传承、寄体首领奖励与族长回访」整理。该提交只改了 docs/GEN1_1231_PROGRESS.md。提交尚未推送。',
    highlights: [
      '第 24 组用药与补给补上背包推荐及战中用药实走通过，待自然战后补给。第 25 组职业与魔法补上影乡六项传承实走通过，待自然精通',
      '21:06 影乡与刃无传承小节随提交写入。影乡一条改为「与老族长交谈取得证言」，train9d 改为从织造城内自动档返大陆',
      '新增 ninja3、ninja4 和 21:12 的 play30-c30ninja5.log。第 24 回合清掉最后的寄生体，未戴戒指实收 45000，408000→453000。忍者与盗贼解锁',
      '第 30 槽 ch10_mysidia，大陆 (400,808)，暗队 34 级，846G，已归档到 archive30-ch10。二访目标余额差 597000',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2108-dev-data-studio',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:08：未提交的开发期数据工坊与热更新覆盖',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 21:18（上海时间）尚未提交的开发期数据工坊文件整理。该分支仍停在本地提交 bb2c121d9，没有新提交。排期和一代台账在这次核对中没有再改。这些文件仍在陆续写入。',
    highlights: [
      'game_state.gd 在开发辅助可用时挂上新增的 dev_data_hot_reload.gd。data_loader.gd 增加 res://local/dev_data_studio/overlay/，仅编辑器开发期优先读取覆盖表，导出包仍直读正式配置',
      'dev_data_hot_reload.gd 共 127 行，监听 local/dev_data_studio/manifest.json。变更后清空静态表缓存；剧情管理器可用时还会重新读取剧情数据并刷新目录，然后提示已热更新开发数据',
      'tools/dev_data_studio 新增 data_store.py（21:15:59 增至 1173 行）、widgets.py（21:17:07 增至 2194 行）、main.py（21:17:36 增至 619 行）、README.md、run.sh、launch.command，以及 21:15 新增的 project_locator.py（181 行，项目自动发现与设置持久化），以及 build_mac.py（118 行，打包独立 macOS .app 和 .dmg）。窗口标题为「罪终幻想 · 开发期数据工坊 (Dev Data Studio - 仅开发使用)」。README 写明仅限开发期，导出包不加载覆盖目录，发布前备份并支持回滚。这些改动仍未提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2106-shadow-isle',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:06：未提交台账记录影乡与刃无传承',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 21:07（上海时间）尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该分支仍停在本地提交 bb2c121d9，没有新提交。台账新增小节「2026-12-28 21:06 上海时间 · 00/24/25/30 影乡与刃无传承」。',
    highlights: [
      'play30-c30isle.log 第 27 槽冷读。塞拉换回铁战斧，格雷夫装备 2302。刃无开场，老族长听完证言才置旗，影枫结算 328000→378000，未自动开战。提示暗队均级 28，需 30，返回大陆第 28 槽 e6efe714',
      'train9 直飞被艇坪拦停。海角镇与织造城补货后余额 408000。织造城上限 22，队长 29 超出 7 级，奖励按 area_reward_policy.gd 衰减至零。随后改往 25–28 级的遗都，实战升至 32，500G，第 29 槽 f46d0842',
      '刃无选择离开未授课，再选学习，六项登记均为真，再访学习按钮禁用。挑战寄体时首战第 13 回合点生鱼片没有生成目标票据。ninja2 重试时临时脚本持有的旧按钮失效，已停止该隔离进程，未将测试脚本故障计为战败',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2057-monster-rewards',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 21:02：未提交的怪物列表收益展示与栖息地数值分化',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 21:03（上海时间）尚未提交的排期、怪物列表和栖息地数值改动整理。该分支仍停在本地提交 bb2c121d9，没有新提交。排期写明待无头校验与窗口实机预览确认。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '排期中「一代桌面 · 怪物列表全量扩充至 8,400+ 只与虚拟滚动升级」一行再次改写，新增独立「活动区域/地标」行与 12 格属性收益网格，突出经验 EXP、金币 G、职业点 AP，并写明回填主线首领真实收益、补齐 avis/fiend 译名、优化排序按钮与右上角开发齿轮避让。负责人为 Antigravity，待无头校验与窗口实机预览确认',
      '未跟踪的 title_monster_list_panel.gd 由 1972 行增至 2051 行。卡片新增「活动区域：」一行',
      '属性网格为 3 行 × 4 列：HP、MP、物攻、物防、魔攻、魔防、速度、精神、经验 EXP、金币 G、职业点 AP、逃跑。主线首领收益在原值为 0 时用剧情战数据回填',
      'avis 译为「飞禽」，fiend 译为「妖魔」。排序按钮改为较大的 HD-2D 按钮，默认仍是等级升序',
      '21:02 排期同一行又补上共享 habitat_stat_profile.gd，让战斗与图鉴实现万象怪物一怪一数值分化，并写明细化次元城/四季守卫梯度、修复右侧越界裁切',
      '新增未跟踪文件 habitat_stat_profile.gd（157 行）。habitat_encounter.gd 和 title_monster_list_panel.gd 都改为调用它计算栖息地怪物属性与奖励。图鉴文件增至 2074 行。这些改动仍未提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2052-monster-sort',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:52：未提交的怪物列表等级与 HP 排序',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 20:55（上海时间）尚未提交的排期和怪物列表改动整理。该分支仍停在本地提交 bb2c121d9，没有新提交。排期写明待无头校验与窗口实机预览确认。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '排期中已有的「一代桌面 · 怪物列表全量扩充至 8,400+ 只与虚拟滚动升级」一行被改写，补上按等级/HP 排序（默认等级升序，底端达 Lv.200），并修正亡灵之城不死族 Lv.199 数值读取。负责人为 Antigravity，待无头校验与窗口实机预览确认',
      '未跟踪的 title_monster_list_panel.gd 由 1904 行增至 1972 行。默认排序为等级升序，按钮初始文案为「排序：等级 ↑」',
      '排序按钮依次切换为等级降序、HP 降序、默认分组，再回到等级升序。亡灵之城相关读取在缺省时使用等级 199。副标题会显示最高 Lv.200',
      '这些改动仍未提交。分组台账没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2048-mail7-monster-expand',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:48：007 邮递、背包解除异常、遗都首领双倍实收与怪物列表扩充',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 20:48:33（上海时间）的新提交 bb2c121d9，以及截至 20:50 仍未提交的排期和标题页怪物列表改动整理。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '提交 bb2c121d9 只改分组台账。上次已同步的 20:39 小节末尾新增鱼铺补给、换装败北，以及 20:48 背包解除异常后的遗都首领复测',
      'play30-c30fish8.log 购入 6 份生鱼片和 1 件 26 号道具，672→32G，第 26 槽。play30-c30blade.log 换装后第 31 回合败北，回查时纳哈特、卫珩石化，三名光队队员有黑暗状态',
      '20:48 复测 play30-c30cure.log：用 2 金针解除两人石化、3 眼药解除三人黑暗、7 恢复药依次补血。战中用完 7 份生鱼片，第 38 回合击败指挥官。纳哈特实戴 2301，首领实收 45000×2，238000→328000，获得帝国战旗碎片。第 27 槽 ch09_shadow_isle，448G，摘要 3a119f1d',
      '排期新增「一代桌面 · 怪物列表全量扩充至 8,400+ 只与虚拟滚动升级」，写明接入 12 大真实数据源、虚拟滚动复用池、180×180 放大立绘与 27px 大号字，并增加右上角开发齿轮避让占位。负责人为 Antigravity，待无头校验与窗口实机预览确认',
      '未跟踪的 title_monster_list_panel.gd 由 1118 行增至 1904 行。注释写明聚合多类真实怪物共 8,400+ 种，并采用虚拟滚动复用池。该文件和排期仍未提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2037-title-monster-list',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:39：第 007 封邮递、遗都占领军与标题页全怪物列表',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 20:39（上海时间）尚未提交的分组台账和标题页改动整理。该分支仍停在本地提交 5680ac64e，没有新提交。标题页排期写明待无头校验与窗口实机预览确认。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组改为 002–007、009–013 实走冷读通过，008、014–020 待逐封实走。新增小节「2026-12-28 20:39 上海时间 · 29 第 007 封与 00/30 遗都占领军」',
      '第 007 封改从沙月城 (640,335) 经 (890,330) 点门进入剧场，弦月岛取件并读正文 139 字，投给金牙后复访，返回大陆新增第 24 槽。重启回访两端，1 枚 20 点，摘要 c3b541de 不变',
      'play30-c30knight.log 冷读第 24 槽，织造城实战两场，光队等级 28/27/27，349G、238000 特种币，新增第 25 槽。play30-c30commander.log 通过遗都门槛后戈闻开战，先击倒三名士兵，生鱼片一份耗尽，第 42 回合败北',
      'play30-c30fund.log 第 25 槽重读，织造城六场 349→672G，未达临时脚本预设的 760G。六场均没有特种币掉落，台账写明不作为倍率证据。本批未修改桌面货架',
      '排期新增「一代桌面 · 标题页新增全怪物只读展示列表与扫光三角化修复」：在「在线文档」下方新增「怪物列表」入口，全量聚合主线首领、超级首领、经典首领、常规魔物与遗忘篇强敌，采用大尺寸无分页上下滚动展示全属性、弱点、抗性、状态与点击放大立绘。负责人为 Antigravity，待无头校验与窗口实机预览确认',
      'main_menu.gd 新增「怪物列表」按钮 MonsterListButton，插在「在线文档」之后。打开时隐藏标题舞台并收起按钮动效，关闭面板后还原标题焦点',
      '新增未跟踪文件 title_monster_list_panel.gd（1118 行），面板标题为「全怪物图鉴一览」。可按全部、首领、常规、遗忘篇筛选，并按名称、属性、弱点、免疫状态和技能即时筛选。卡片展示 HP、MP、物攻、物防、魔攻、魔防、速度、精神，以及元素弱点和状态',
      '排期同时记录修复 main_menu_button_animator.gd 扫光极端切片多边形三角化告警。扫光切片仅在至少 3 个点且三角化结果非空时才填充。该文件仍未提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2021-rest-title-rename',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:29：休息林地休整、王陵结算、007 受阻与品牌统一',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 20:27:12（上海时间）的新提交 5680ac64e，以及截至 20:28 仍未提交的标题页改动整理。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账 20:18 小节末尾新增休息林地与遗都记录。play30-c30rest.log 从标题读返村自动档后到休息林地，帐篷已消耗，临时脚本误等大陆没有的对白窗口',
      'play30-c30rest2.log 复测扣帐篷 1，光队 48/0/0 恢复为 351/281/281，未扣币。正常飞抵遗都进旧酒馆，戈闻结算键与专项一致。王陵茜罗剧情一次性实收 50000，188000→238000。回城后遇等级提示，未触发首领开场',
      'play30-c30oldout.log 核对王陵已完成、戒指武器仍穿戴，提示光队均级 25.3、需 27。大陆 (920,568) 新增第 24 槽 ch08_knight_returns，摘要 f655a39b',
      '提交 5680ac64e 另记 007 尚未通过。secondmail7、thirdmail7 已进弦月岛并取信，正文 139 字。第四、五次卡在沙月城东行，门落在屏幕 (992,273)，点击未换图。未计投递或冷读',
      '排期新增「一代桌面 · 标题页主标题更名与英文副标题」：主菜单标题更名为「罪终幻想之太阳的毁灭」，下方增加英文副标题「ECLIPSE OF THE SUN」，并同步更新退出确认提示文案。负责人为 Antigravity，待无头校验与窗口实机预览确认',
      '代码里标题由「最终幻想录」改为「罪终幻想之太阳的毁灭」，字号由 74 改为 46。副标题节点实际显示为拉开字距的「E C L I P S E   O F   T H E   S U N」。退出确认改为「确定要退出《罪终幻想之太阳的毁灭》吗？」',
      '排期随后新增「一代桌面 · 品牌统一与日蚀氛围/热更断点/弹窗动效升级」。project.godot 的项目名改为「罪终幻想之太阳的毁灭」。尾声页标题同步更名并加上英文副标题。制作人员面板首行改为「《罪终幻想之太阳的毁灭》（ECLIPSE OF THE SUN）· 2D 经典回合制 RPG」',
      '新增 hd2d_panel_motion.gd（60 行）通用弹窗入场动效，研习院和公会弹窗各接入一行。热更新模拟增加第 6 场景断网续传，浮层增加可折叠的更新说明和断点续传重试。标题大气层增加日蚀纹章、左侧余烬金屑与标题金线流金扫光。负责人为 Antigravity，待无头回归校验与窗口实机预览确认',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2018-tavern-mail5-title',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:18：未提交的旧酒馆已读结算、第005封邮递与标题页改动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 20:19（上海时间）尚未提交的改动整理。该分支仍停在本地提交 d599548ea，没有新提交。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 26 组改为：归乡取消、首读、重读、王命冷读通过，旧酒馆结算已修并验证首读重读，待后续章节',
      '第 29 组「邮递」改为：001 实景和 38 端点通过，004–006、009–013 实走冷读通过，007、008、014–020 待逐封实走',
      '新增小节「2026-12-28 20:18 上海时间 · 26 旧酒馆结算、29 第 005 封和 00/30 第八章」。旧酒馆改为仅将首访成功且非空的原结算正文传给 play_story_lines。首次完整读完后已读从 54 增至 55 条，重启读同一旧槽可快进，仍为 55 条。定向进屋不计自然通关',
      '第 005 封：第 23 槽独立副本由海角镇船长寄至沙月城送水人，正文 138 字，新增第 24 槽。重启回访两端维持 1 枚 20 点，摘要不变',
      '主档直飞在艇坪降落。改用暗队进宁静村，药铺帐篷 449→149G，两场遇敌各获 12000 特种币。切回光队后，返程飞行再次落在艇坪',
      '排期新增标题页 HD-2D 活体景观与按钮微动效扩展，以及标题页退出游戏确认弹窗。两行均待无头校验与窗口实机预览确认。新增 main_menu_atmosphere_fx.gd，退出游戏改为先打开确认弹窗',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2010-menu-button-hd2d',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:10：未提交的主菜单按钮 HD-2D 动效',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区截至 2026-12-28 20:11（上海时间）尚未提交的主菜单按钮动效改动整理。该分支仍停在本地提交 d599548ea。排期写明待无头校验与窗口实机预览确认。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '新增未跟踪文件 main_menu_button_animator.gd（501 行）和 main_button_slide.gdshader（8 行）',
      '动效层注释写明：交错入场、悬停右移、切角流光、呼吸金辉与双菱形追踪指针。着色器只在顶点阶段平移按钮，避免改动布局或影响像素釉面与字体',
      'main_menu.gd 在此前已同步的标题页热更新模拟接入之外，挂上按钮动效层；若本帧将自动弹出热更新模拟遮罩，则先挂起指针与粒子，关闭遮罩后再播放按钮级联入场',
      '排期新增「一代桌面 · 主菜单按钮 HD-2D 动效」：顶点级错峰入场滑入、悬停/焦点右移、切角斜向流光扫光、流金呼吸光晕、双菱形追踪指针与星尘粒子，遵循防闪烁与无头静默，不改动原按钮节点与布局。负责人为 Antigravity，待无头校验与窗口实机预览确认',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-d599548ea',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:07：记录009邮递冷读、暗队补给与阿斯摩返程结算',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 20:07:17（上海时间）的本地提交 d599548ea「一代1231：记录009邮递冷读、暗队补给与阿斯摩返程结算」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。20:04 未提交台账里的第 009 封邮递冷读、暗队补给和阿斯摩战败已在上次同步写入，这次提交把该内容入库，并在同一小节末尾补上 20:07 复测。此前已同步的标题页热更新模拟未提交改动仍在，内容没有再变。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '20:04 小节末尾新增：20:07 复测 play30-c30asimo2.log，从第 22 槽先去鱼铺补货 771→51G，返回沙月城，第 25 回合击败阿斯摩',
      '暗队未戴 2301，首领一次性实收 45000，119000→164000，取得沙漠之核 1 件，返场未重复结算',
      '大陆 (400,1408) 新增第 23 槽 ch08_ruined_kingdom，449G，暗队均为 28 级，摘要 bbab223f',
      '下批已备第 23 槽独立副本，串行运行 letter9 的 5 23 与 7 23。主档沿 c30asimo2.gd 冷读进第八章，留意光队两名队员倒地，先休整。候选仍仅首访购入两件，尚未接入正式版',
      '分组台账第 29 组「邮递」仍是：001 实景和 38 端点通过，004、006、009–013 实走冷读通过，005、007、008、014–020 待逐封实走',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2004-mail9-dark-supply',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 20:04：未提交台账补记第009封邮递冷读与暗队补给、阿斯摩战败',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 桌面工作区在 2026-12-28 20:04:02（上海时间）尚未提交的 docs/GEN1_1231_PROGRESS.md 整理。该分支仍停在本地提交 476eb9c18，没有新提交。此前已同步的标题页热更新模拟未提交改动仍在，内容没有再变。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，004、006、009–013 实走冷读通过，005、007、008、014–020 待逐封实走',
      '新增小节「2026-12-28 20:04 上海时间 · 29 第 009 封与 00/30 暗队补给」。接续 476eb9c18，仍为 coins30 隔离候选，独立 HOME 串行无窗口。仅记录实际走到的节点',
      '第 009 封：第 20 槽独立副本从织造城工坊哈兰收信，读正文 141 字，送至帝国飞空艇甲板信号兵，新增第 21 槽。冷读返访寄件地与收件地，1 枚 15 点，摘要与投递后相同',
      '暗队补给：先北行绕开南湾码头，暗队佩戴 2090，海角镇鱼铺批购 6 份生鱼片及 3 件 26 号物品，扣 720G。海角镇两战、织造城一战，消耗 4 份治疗，实收 6000 特种币。暗队两人从 22 升至 26，第 22 槽 771G、119000 币',
      '第 22 槽回沙月城，通过等级门槛，在中央街与摩陀雅交谈开战。阿斯摩初始 6885 HP，用完 2 份生鱼片后第 23 回合战败',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-476eb9c18',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:53：核实006与011邮递冷读、沙月暗道和返程存档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:53:14（上海时间）的本地提交 476eb9c18「一代1231：核实006与011邮递冷读、沙月暗道和返程存档」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。此前已同步的标题页热更新模拟未提交改动仍在，内容没有再变。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，004、006、010–013 实走冷读通过，005、007–009、014–020 待逐封实走',
      '新增小节「2026-12-28 19:52 上海时间 · 29 第 006、011 封与 00/30 沙月暗道」。接续 6d87c66da，沿用 coins30 隔离候选和独立 HOME，Godot 4.6.3 串行无窗口。专项进度不计桌面整版通关',
      'mail30-6、mail30-11 的 run 和 cold 各用第 19 槽独立副本。海角镇码头到飞空艇轮机员的 006 正文 136 字，1 枚 15 点。海底到甲板瞭望员的 011 正文 150 字，1 枚 25 点。各自新增第 20 槽，冷读再访两端均未重复计奖，文件摘要各自不变',
      '第 20 槽冷读首访订单、装备和余额，换暗队，格雷夫实装 2302 替换 2137。会面摩陀雅后直走 ToSlum 被拦；按提示去包厢问伴舞、出门再走暗道成功，舞台一次性 50000，余额 63000→113000。贫民区常规保存受原地图限制，未开放额外存档位置',
      '从贫民区场景自动档核实暗道旗、两件实装和余额，再访幸存者后返回剧场。剧场自动档先左行再点 BackTown 成功。空已读键为等级提示，暗队均级 22，首领要求 24。出大陆后新增第 21 槽 ch07_counterattack，前 20 槽不变',
      '下批拟核对第 21 槽，先实战升至 24，回城找 MotoyaReturn / npc_s_matoya 挑战 asimo_return。后续二访仍需积累 105 万。未改桌面货架，未计首领通过',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-6d87c66da',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:40：记录004冷读与商人首访自然交易、实戴及返程',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:40:51（上海时间）的本地提交 6d87c66da「一代1231：记录004冷读与商人首访自然交易、实戴及返程」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。此前已同步的标题页热更新模拟未提交改动仍在，内容没有再变。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，004、010、012、013 实走冷读通过，005–009、011、014–020 待逐封实走',
      '第 30 组「特种币与商人」改为：隔离模拟购齐七件，首访自然购入两件；待二三访与新周目实走后接入',
      '新增小节「2026-12-28 19:41 上海时间 · 29 第 004 封与 00/30 商人首访」。接续 7bebe3d65，沿用 coins30 隔离候选，独立 HOME 串行无窗口。本批只提交台账，未改桌面货架或并行的标题页、排期修改',
      '第 19 槽独立副本：mail30-4-run、cold 通过。织造城劳工寄信，读正文 143 字，晨辉王宫铸甲师收信。新增第 20 槽，冷读回访两端保持 1 枚、15 点，文件摘要不变',
      '舰核卫士首战败北后换装再试。战舰实收 45000，468000→513000，七首领三剧情均有一次性回执。旧脚本断言 mentor 失败，核对后实为 scholar，未改游戏',
      '商人首访实付 150000 和 300000，余额 513000→363000→63000，取得 2301、2302，纳哈特实戴 2301。返程后核实一访两件、戒指实戴且未重生。第 20 槽 ch07_sand_moon，1054G、63000 特种币。仅证明候选自然首访，二访、末访和周目仍待验证',
      '下一批拟在第 19 槽独立副本串行实走 letter10 与 letter12，再续写第七章。商人二访前需积累 105 万，留意 50 级门槛。未授权将预置收益计入主线',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-1934-title-update-simulator',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:37：工作区未提交的标题页热更新模拟组件',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:37（上海时间）仍未提交的工作区改动整理。该分支最新本地提交仍是 7bebe3d65。排期新增一行写明该组件待无头全场景校验与窗口实机预览确认，因此不记为已经完成验收。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'docs/PROJECT_SCHEDULE.md 新增一行「一代桌面 · 标题页热更新模拟组件」：新增开发期标题页热更新模拟遮罩，覆盖毛玻璃模糊底层主按钮、模式 1 更新后进入、模式 2 更新后重启、模式 0 无需更新、多波次动态追加补丁与非 WiFi 流量确认；正式导出包自动隐藏，不改原主菜单逻辑与里程碑。负责人为 Antigravity，状态为待无头全场景校验与窗口实机预览确认',
      'main_menu.gd 未提交新增 96 行，预加载 title_update_overlay.gd 和 title_update_simulator.gd，仅开发模拟可用时挂载左下角「更新模拟」按钮，并在首次打开时自动打开默认场景',
      '新增未跟踪浮层 title_update_overlay.gd，注释写明这是标题页热更新浮层，支持多波次动态补丁、非 WiFi 确认与模式 1/2 收尾',
      '另有未跟踪的 title_update_simulator.gd 和 update_backdrop_blur.gdshader。前者提供模拟数据，后者用于背景模糊',
      '这些改动尚未提交，也尚未推送。排期仍写待校验，没有记录已经通过的复测结果',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-7bebe3d65',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:30：记录010冷读、飞空艇补给及忆纱自然结算',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:30:27（上海时间）的本地提交 7bebe3d65「一代1231：记录010冷读、飞空艇补给及忆纱自然结算」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，010、012、013 实走冷读通过，004–009、011、014–020 待逐封实走',
      '新增小节「2026-12-28 19:30 上海时间 · 29 第 010 封与 00/30 飞空艇、织造城」。从 d7225ca41 接续，沿用 coins30 隔离候选、独立 HOME 无窗口串行。未计整合版通关',
      '第 17 槽副本：mail30-10-run、cold 通过，读信 136 字，在晨辉王宫交给神官莫远，两端取消重试无误发。另存第 18 槽，冷启两端回访仍为 1 枚、20 点，存档摘要不变',
      '原主线第 17 槽：复测烬堡遗物 2032、2033 各一件，重复交谈未增加。医务员免费恢复光队三人，船舱补给 1 号 7→10，重复领取未增。甲板言昭推进，第 18 槽 ch06_factory_city，545G、418000 特种币',
      '冷读第 18 槽，劳工推进不发币，工坊忆纱剧情按预期 418000→468000。返回织造城再出大陆。第 19 槽 ch06_warship_core，光队 21 级，三剧情六首领回执，无商人来访',
      '下批核战舰守卫、首访十张回执、两件购买与戒指实戴；另由第 19 槽副本实走 004、006、011。不要把候选测试当桌面上线',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-d7225ca41',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:21：记录暗队补给、烬堡剧情及火将收入复测',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:21:01（上海时间）的本地提交 d7225ca41「一代1231：记录暗队补给、烬堡剧情及火将收入复测」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '新增小节「2026-12-28 19:21 上海时间 · 00/30 烬堡火将」。从 cf5756263 台账接续，沿用 coins30 隔离候选与原 read26-c30 第 15 槽。本批只调整临时路线输入，未改桌面规则或角色数据',
      '补给记录：鱼铺 25 号六份、26 号三份，1059G→339G；返途战后至 504G，帐篷 0→1，余 204G。四战返图，暗队均 20 级，第 16 槽仍为 ch05_ash_keep，特种币 373000。未复用失败场次收益',
      '从第 16 槽冷读重走，父亲铠甲剧情完成，泉边帐篷 1→0，格雷夫 42、索尔 79 HP 均回到 257。火将按预期实收 45000，373000→418000，204G→545G，魔剑士解锁。第 17 槽 ch05_prophet_missing，六首领两剧情，商人未到访。未计整合版通关',
      '下一批先在独立副本走 010 烬堡至晨辉王宫；主线取遗物、查飞空艇，第 18 槽后核 006 和 011',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-cf5756263',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 19:04：记录水将实收、海底返程与012投递冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 19:04:58（上海时间）的本地提交 cf5756263「一代1231：记录水将实收、海底返程与012投递冷读」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，012、013 实走冷读通过，004–011、014–020 待逐封实走',
      '新增小节「2026-12-28 19:05 上海时间 · 00/30 水将与 29 第 012 封」。仅计候选实走，桌面货架未开启',
      '原第 14 槽经宁静村药铺购帐篷，1511G→1211G。海角镇鱼铺批购后特种币保持 328000。水将固定收入 45000 实收，余额 373000、614G→803G，水之宝珠一件，诗人解锁。第 15 槽 ch05_ash_keep，五首领、两剧情回执，商人未到访',
      '012 独立复制第 15 槽。交换商领取，读 134 字，宁静村守卫雷恩投递，另存第 16 槽，前 15 槽未动。冷启回访双方仍为 1 枚、10 点，磁盘摘要相同。仅确认键鼠混合路线通过',
      'docs/PROJECT_SCHEDULE.md 没有变化。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-0c470e222',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 18:56：记录枯枝复谈、海区练级和两场首领实收',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 18:56:57（上海时间）的本地提交 0c470e222「一代1231：记录枯枝复谈、海区练级和两场首领实收」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '新增小节「2026-12-28 18:57 上海时间 · 00/30 枯枝、土将与海角镇」。沿用同步 dfa82c848 的 coins30 私有候选，独立 HOME read26-c30 串行无窗口，从第 12 槽连续实走。未改桌面数值，不计整合版通关',
      '树屋枯枝首访 176000→226000、信物一件，复谈均不变。世界树泉边库存 2→1，土将首领实收 45000，645G→1006G，土之护符一件。猎人解锁，穿迷雾林返回大陆，第 13 槽 ch04_sea_route 余额 271000',
      '旧脚本光队 13 级即进海角镇，遇无已读键对白，未进入预期开场。当前博卡要求均级 14，旧练级路段八场仍停在 13 级。未变更正式剧情和门槛',
      '重读第 13 槽后，光队在海角镇外围练级。实测初始区 0–5 级对 13 级队长收益 0%，海区 13–16 级为 100%。三人自然升至 17 后入镇，博卡首领按预期 271000→316000，1192G→1511G，获得帆船。第 14 槽 ch04_night_song，四首领两剧情回执，无商人来访',
      '下一批从第 14 槽查帐篷、鱼铺、人鱼湾与水将。docs/PROJECT_SCHEDULE.md 没有变化。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-9b0417a7f',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 18:44：记录第013封实走、重启回访与防重复结算',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 18:44:12（上海时间）的本地提交 9b0417a7f「一代1231：记录第013封实走、重启回访与防重复结算」整理。该提交只改动 docs/GEN1_1231_PROGRESS.md，尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '分组台账第 29 组「邮递」改为：001 实景和 38 端点通过，013 实走冷读通过，004–012、014–020 待逐封实走',
      '第 013 封从龙栖岭飞龙巢苍岚领取，手记读正文 137 字，到宁静村村长交付，双方取消后重开未误记。南门回大陆，新存第 13 槽，前 12 槽未变，印花 1 枚、邮政点 15',
      '重启回访寄收两端未重发，冷读前后文件摘要相同。见 mail30-13-run.log、mail30-13-cold.log。此为候选分支实走，未计整合版通关',
      '下一批回到原 read26-c30 主线第 12 槽，执行 chain30 13 13（暗队、枯枝与土将），之后 14、15 分批。仓库定时任务已恢复，未授权自动推送',
      'docs/PROJECT_SCHEDULE.md 没有变化。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-1841-resume',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 18:41：排期记录恢复开发，分组台账补记第 20 组飞龙巢入口专项',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 18:41:54（上海时间）的本地提交 dfa82c848「一代1231：收起任务追踪时释放飞龙巢入口点击区域」整理。上次同步记到 4486a303f。该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'docs/PROJECT_SCHEDULE.md 新增 1 行「一代桌面 · 一代1231 恢复开发」：用户要求继续完成 00–32 的未完功能，仍以 12 月 31 日为截止。说明写明 18:39 上海时间恢复当前对话每五分钟接续，沿用分组台账，优先解决实走阻塞，再做同版流程验收',
      'docs/GEN1_1231_PROGRESS.md 新增小节「2026-12-28 18:41 上海时间 · 恢复 20、29、30」，写明从已推送的 4486a303f 接续',
      '第 20 组首败 beforetracker20.log：龙栖岭任务栏收起仍高 115，点击飞龙巢命中 TaskToggle，角色未移动。空白运行态只套剧情旗时能移动但未过图，未计通过',
      '随后桌面独立 HOME 载入候选第 12 槽副本，鼠标连续收起、展开、再收起，栏高 47→308→47，原点击位置不再命中控件，玩家步行触发 ToNest，成功载入 longqi_nest（tracker20.log）。仅计入口专项',
      '提交同时包含此前 15:41 已同步的任务栏留白改动，内容没有再变。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-1541-task-tracker',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:41：收起剧情任务栏后缩小上下留白，避免挡住飞龙巢入口',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 工作区在 2026-12-28 15:41（上海时间）尚未提交的 gdscripts/scene/world/exploration_task_tracker.gd 整理。该分支仍停在本地提交 4486a303f，没有新提交。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '桌面分支仍停在 4486a303f。工作区未提交改动只有 gdscripts/scene/world/exploration_task_tracker.gd，新增 14 行、删除 4 行',
      '边距容器改为成员 _margin。注释写明：收起后只保留标题按钮；装饰框的上下留白也会拦截鼠标，挡住龙栖岭的飞龙巢入口',
      '收起时隐藏 FrameOverlay，上边距和下边距改为 4；展开时恢复上边距 40、下边距 36。左右边距仍为 28',
      '这次工作区改动没有附带复测记录，尚未提交到游戏仓库',
      'configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-4486a303f',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:38：记录军需官、飞龙巢返程与猎龙首领自然结算',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 15:38:24 +0800（上海时间）的本地提交 4486a303f「一代1231：记录军需官、飞龙巢返程与猎龙首领自然结算」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏逻辑，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 15:38:24 +0800（上海时间）提交 4486a303f，涉及 1 个文件（M 1），共新增 9 行、删除 0 行',
      '新增小节「2026-12-28 15:38 上海时间 · 00/30 龙栖岭」。继续同一 coins30 私有候选及 read26-c30 新局，桌面代码未改',
      '从第 10 槽经大陆至晨辉王宫军需官，购买 2137 五件，1871G→371G，特种币保持 119000。光队纳哈特、塞拉、艾吉斯各装备一件，第 11 槽冷读保留原账本',
      '飞龙巢门户中心在屏幕 x=1300，超出 1280 视口。鼠标点击路径多次未走动，坐标与追踪栏标题重合，鼠标路径待单独确认。后改用方向键进入',
      '重读第 11 槽，方向键进飞龙巢，完成苍岚交谈，经 BackRidge 回到龙栖岭。泉边库存 3→2，塞拉 0→141 HP。猎龙队首领预期 45000 特种币，实际 131000→176000，440G→645G，猎龙队徽章一枚。龙骑士已解锁',
      '第 12 槽 ch03_shipwreck，三项固定领取记录，商人未到访。只计私有候选实走',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2f93f0b93',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:20：记录候选新局神殿首领实收和晶石重访防重',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 15:20:41 +0800（上海时间）的本地提交 2f93f0b93「一代1231：记录候选新局神殿首领实收和晶石重访防重」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏逻辑，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 15:20:41 +0800（上海时间）提交 2f93f0b93，涉及 1 个文件（M 1），共新增 9 行、删除 0 行',
      '新增小节「2026-12-28 15:19 上海时间 · 00/30 隔离新局首领收入」。沿用 d8ff23912 加 coins04 五份候选，独立目录 homes/read26-c30，无窗口逐次从标题读取最新槽',
      'train7a、temple7c、flight7a、near7a：战斗反馈 1→2，跳过首战教程，普攻练级后最低等级 1→4。至第 8 槽五人均 9 级，特种币 12000，无一次性领取记录，商人来访 0',
      'boss7b：预期始源神殿首领固定 45000，实际特种币 12000→57000、金币 1775G→1852G，始源晶石碎片 1 件。再存第 9 槽 ch01_basic_jobs，余额保持 57000',
      'bossCrystal7d 首次停在晶石对白。冷读第 9 槽重新实走后，首访特种币 57000→107000，基础五职解锁，切光队三人。进出沃水陨石再碰晶石仍为 107000',
      '第 10 槽 ch02_crash_deist，账本仅首领和 story/ch01_basic_jobs 两笔，未触发商人。仍属私有候选流程，未计整合版通关',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-9c315d48a',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:14：核对商人候选经济、静态数据与站点存档，记录新局至预言者',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 15:14:22 +0800（上海时间）的本地提交 9c315d48a「一代1231：核对商人候选经济、静态数据与站点存档，记录新局至预言者」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏逻辑，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 15:14:22 +0800（上海时间）提交 9c315d48a，涉及 1 个文件（M 1），共新增 13 行、删除 3 行',
      '30 特种币与商人：隔离模拟购齐七件，待自然收入、三访与新周目实走后接入。七件购买等 232 项通过，单周目模拟 162 项通过。桌面货架仍空',
      '31 静态数据：调合、JP、变体与共享目录专项通过，待自然动态结算。32 世界站点：脚本、面板和两槽冷读专项通过',
      '29 第 10 槽仍在 ch01_harmonia_prison。004 要求完成 ch06_memory_girl，余下最早可核的是 013，020 要求 ch12_epilogue 且有通关星标。未改旗跳关',
      '00/30 私有候选从空 HOME 新建五人队，跳过序章并正式存一槽。依次冷读后，归乡村长、王宫王命、预言者均完成，第四槽 ch00_arrive_temple。仅作候选自然收入验证，尚未通关',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-d8ff23912',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:09：记录20至29专项、归乡重读与旧八环核查',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 15:09:13 +0800（上海时间）的本地提交 d8ff23912「一代1231：记录20至29专项、归乡重读与旧八环核查」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏逻辑，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 15:09:13 +0800（上海时间）提交 d8ff23912，涉及 1 个文件（M 1），共新增 22 行、删除 10 行',
      '20 标记与返程：标记换图与冷读通过，待实走混沌后封路。迷宫单向返程专项通过，两次按钮防重且 HP、库存不变',
      '21 至 25：追踪缺料与合成、栖息地与悬赏、回访交料与药铺、用药和战后补给、转职收藏与施法专项通过。旧闻提前触发仍不计通过',
      '26 已读与主线：归乡取消、首读、重读、王命冷读通过，待后续章节。对白与指引专项 68 项，已读数 0→2→2→3',
      '27 至 28：连续讨伐、退散、驱魔香与巡游预兆 84 项及手记制作通过。三径暗藏、压板井印、暗门与三泉鱼获专项通过',
      '29 邮递：001 实景和 38 端点通过，004–020 待逐封实走。旧解析器独立逐封 01–08，未找到正式脚本调用该解析器，未把旧奖励混入三位编号邮路',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 15:09 上海时间 · 20–29」小节。下批从 004 对照故事前置继续寄收、读档与防重，受阻先记条件并推进 30 隔离验证及 31、32',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-faf050e65',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 15:01：切换分队后撤销旧休整确认并退回未生效住宿费',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 15:01:51 +0800（上海时间）的本地提交 faf050e65「一代1231 · 切换分队后撤销旧休整确认并退回未生效住宿费」整理。该提交修改 docs/GEN1_1231_PROGRESS.md、gdscripts/scene/ui/shop/sleep_shop.gd 和 gdscripts/scene/world/rest_point_choice.gd，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 15:01:51 +0800（上海时间）提交 faf050e65，涉及 3 个文件（M 3），共新增 41 行、删除 3 行',
      '营地休整：光队 3 人开窗后切暗队 2 人，旧确认曾将帐篷 3→2、格雷夫 HP 2→41。现在校验开窗时的受控成员，换队撤销旧操作且不写流水。复测保留帐篷 3、格雷夫 2 HP、塞拉 3 HP',
      '宿屋住宿：付款后切队，旧结束回调曾误治新队并收取 100G。现按报价时的分队核对确认、扣费、淡出和恢复，换队中止未完成住宿、退款并更新预览。复测记录退回 1500G，双方伤势未动',
      '18 羁绊与夜谈：合击次数、分队宿营与夜谈专项通过，待自然分队和合击命中。19 休整与料理：修复换队后误扣料和住宿费，泉钓、料理、夜谈专项通过，待自然到访',
      '世界树泉边与营地使用预置光点。咬钩收获青叶鳟 1 尾，制作叶香鳟汤仅扣 1 尾，未耗帐篷、未写休息记录。正式类型首波魔攻仅加 5',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 15:01 上海时间 · 18–19」小节，下批接 20，继续核对迷宫返程与单向路线。未计入自然剧情到访或窗口验收',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-229bec198',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:57：核对村店与船团交易、手记切档和羁绊夜谈',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:57:05 +0800（上海时间）的本地提交 229bec198「一代1231 · 核对村店与船团交易、手记切档和羁绊夜谈」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏逻辑，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:57:05 +0800（上海时间）提交 229bec198，涉及 1 个文件（M 1），共新增 13 行、删除 3 行',
      '16 商店：村店交易与冷读、船团满包及找回专项通过，待自然航路。村店余款不足时拒绝整单找回，七笔流水与余额吻合',
      '16 船团补给：高级恢复药堆满 9999 时整单找回拒绝且不动资金、流水、凭据。存档再读保留 39G、保留量 1、补货量 4。未计自然航路',
      '17 旅途手记：入口、搜索、切档、旧档及预置星标档通过。从标题按 2→1→2 读 11 组两槽，book17.log 记录 686 项断言',
      '18 羁绊与夜谈：合击次数和夜谈专项通过，待实际分队、合击命中与宿营。合击倍率 1.25，跨波仅一次',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:57 上海时间 · 16–18」小节，下一批接 18 实际分队与 19 休整、料理，随后核对 20 标记、迷宫与返程',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-8bf74171d',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:51：记录八波挑战、整队调拨冷读和套装专武专项',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:51:50 +0800（上海时间）的本地提交 8bf74171d「一代1231 · 记录八波挑战、整队调拨冷读和套装专武专项」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，本批未改游戏代码，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:51:50 +0800（上海时间）提交 8bf74171d，涉及 1 个文件（M 1），共新增 15 行、删除 5 行',
      '11 指令与快捷栏：同键分人、取消、消耗、重放、限额与选目标时换人拦截通过。回复选队友、火焰选敌时分别尝试把行动权切给其余四人，均被拒',
      '12–13 使用 rift_generals 正式八波配置和战报接口。两波专项和八将配置通过，待自然八将、后备轮换；八波胜败及条件专项通过，待自然挑战与手记冷读。未计自然八将或真实后备换入',
      '14 村内购买、调拨、取消、撤销、三套切换及冷读通过。向皮具婆婆花 80G 买一件皮夹克，余额 1420G，皮夹克总量始终为一',
      '15 五件成长与两套属性专项通过，待自然胜场和换装界面。两套各三件共 16 种组合，修正脚本预期后通过',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:51 上海时间 · 11–15」小节，下批接 16。已备商店脚本尚未运行',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-e3ddb49b8',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:46：波间补给未生效时不再回写队伍或追加战报',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:46:49 +0800（上海时间）的本地提交 e3ddb49b8「一代1231 · 波间补给未生效时不再回写队伍或追加战报」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:46:49 +0800（上海时间）提交 e3ddb49b8，涉及 2 个文件（M 2），共新增 14 行、删除 3 行',
      '波间整备仅在道具生效时发出用药信号；无效用药只在整备面板提示，避免宿主按成功用药回写队伍并追加战报',
      '11 开启指令限制后，实按 R 和 1 检验拒绝，未进入选人，原行动者、指令记忆、库存和 15 MP 不变',
      '12 预置两波补给、速度顺序、金币与返图通过，未计入正式八将或试炼通关',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:46 上海时间 · 11–12」小节，下一批核对 11 切换行动者的旧目标、12 正式连战与轮换前置，再接 13',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-67f4a1d6c',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:41：核实神殿重战防重、职业 AP 与实战快捷键冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:41:31 +0800（上海时间）的本地提交 67f4a1d6c「一代1231 · 核实神殿重战防重、职业 AP 与实战快捷键冷读」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:41:31 +0800（上海时间）提交 67f4a1d6c，涉及 1 个文件（M 1），共新增 12 行、删除 2 行',
      '10 战报与重试：神殿失败、还原、重战、复盘关闭和返图防重通过，待终战分支。全员未转职，AP 无增加',
      '10 预置转白魔、黑魔后调用个人收据与结算接口：基础 3 AP，白魔含圣水 5、后备黑魔 3、自由人 0，合计 8 与各自到账一致。未代替自然转职实战',
      '11 指令与快捷栏：同键分人、取消、实际消耗与重放已核，待换人失效及限制开启。重启读第 2 槽后步行遇敌，战胜返图位置与两人绑定正确',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:41 上海时间 · 10–11」小节。本批为旧档、预置和新档局部流程，未计自然通关',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-1ef8d7cf4',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:36：记录回顾鼠标确认、双模式继承冷读和神殿重试断点',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:36:28 +0800（上海时间）的本地提交 1ef8d7cf4「一代1231 · 记录回顾鼠标确认、双模式继承冷读和神殿重试断点」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:36:28 +0800（上海时间）提交 1ef8d7cf4，涉及 1 个文件（M 1），共新增 11 行、删除 2 行',
      '09 回顾弹窗：向根窗口按弹窗偏移先移动再按下、松开后，确认按钮收到事件，进入大陆唯一匹配第 17 槽，原档未动；记录写明无需改游戏',
      '09 预置普通和梦魇继承冷读已核：两种模式均保留正确开关、二周目、通关 1 次和清除星标；未计自然通关继承',
      '10 旧档失败还原、再战胜利已核。五人均为 freelancer，未转职不获 AP，实测四人各获 119 经验，AP 全部不变，保留游戏规则',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:36 上海时间 · 09–10」小节，下一批对未转职标志与零 AP 单独断言，接续复盘和返图防重',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-34697a7c5',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:30：记录锁档拦截及跨周目筛选定位、对照专项',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:30:35 +0800（上海时间）的本地提交 34697a7c5「一代1231 · 记录锁档拦截及跨周目筛选定位、对照专项」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:30:35 +0800（上海时间）提交 34697a7c5，涉及 1 个文件（M 1），共新增 11 行、删除 2 行',
      '08 存档保护：第 17 槽上锁后，单删、含首尾槽的混删、菜单覆盖及整表导入均返回锁定错误，内存列表和文件摘要未变',
      '09 存读档定位：日期倒序下的对照，以及四种排序、星标和周目筛选、滚动、关键词定位后按回车进入，已核；回顾弹窗的模拟点击未触发确认，回车通过不计鼠标通过',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:30 上海时间 · 08–09」小节，下一批定位回顾弹窗点击，再核对普通、梦魇继承及 10 战报重试',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-206845bfc',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:25：记录序章双路径、片尾专项与备份恢复冷读',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:25:41 +0800（上海时间）的本地提交 206845bfc「记录一代1231序章双路径、片尾专项与备份恢复冷读」整理。该提交只修改 docs/GEN1_1231_PROGRESS.md，尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:25:41 +0800（上海时间）提交 206845bfc，涉及 1 个文件（M 1），共新增 12 行、删除 3 行',
      '06 动态序章：两个空目录从标题新游戏进入，完整播放和点击跳过均进入晨辉大陆并新增正式槽；完整播放档重启后冷读一致',
      '07 片尾与纪念：预置结局专项已核星标与回看，待自然撤离、第五只碗与落盘；未验自然通关、星标冷读、纪念卡导出及窗口音画',
      '08 存档保护：备份恢复与冷读已核，待锁定槽覆盖拦截；同名及写入原档路径均被拒，未覆盖系统文件选择窗',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:26 上海时间 · 06–08」小节，下一批核对 08 锁定槽覆盖、混删及整表导入保护，再接 09 定位与对比',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-b7e441737',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:20：修复同日委托清单缺损和进度误判，补齐装备检索词条',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:20:15 +0800（上海时间）的本地提交 b7e441737「一代1231 · 修复同日委托清单缺损和进度误判，补齐装备检索词条」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:20:15 +0800（上海时间）提交 b7e441737，涉及 4 个文件（M 4），共新增 39 行、删除 13 行',
      '装备图谱在打开时生成公开词条，检索和详情共用这份词条',
      '每日委托新增清单有效性判定；同日旧档只补回缺损清单，不重置已领取的委托',
      '存档体检把不是数组、或未通过有效性判定的每日生成清单记为未知',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:20 · 04 至 06」小节，记录同日委托修复、装备检索和标题回看的无窗口专项',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-2685e658f',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:14：修正旅团名录误计勋章，并单独核验实战青魔法书库',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:14:45 +0800（上海时间）的本地提交 2685e658f「一代1231 · 修正旅团名录误计勋章并单独核验实战青魔法书库」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:14:45 +0800（上海时间）提交 2685e658f，涉及 4 个文件（M 4），共新增 27 行、删除 8 行',
      '旅团名录计数改为只认编号列表，不再把同名进度字典当作领奖凭据；重复、未知编号不增计，旧序列化列表仍可读',
      '存档体检页分开展示当前实战青魔法书库和资源特效典籍；书库有效时显示已习得门数，含重复或未知编号时提示无法核验',
      'docs/GEN1_1231_PROGRESS.md 新增「2026-12-28 14:14 · 02 至 04」小节，记录隔离无窗口专项，并写明这些证据不计自然通关',
      '提交之后的装备图谱、每日委托和存档体检修改，已在 14:20 的 b7e441737 中提交',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-7eadff71d',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:09：记录青魔法三处计数及第002、003封邮递与冷读复测',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:09:41 +0800（上海时间）的本地提交 7eadff71d「一代1231 · 记录青魔法三处计数及第002、003封邮递与冷读复测」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:09:41 +0800（上海时间）提交 7eadff71d，涉及 1 个文件（M 1），共新增 4 行',
      'docs/GEN1_1231_PROGRESS.md 补记：02、03 在 c20eb6d33 用隔离数据核对 32 门青魔法，五种情况下速查、雷达、名录分子分母一致，浏览未改书库或剧情旗',
      '29 在隔离旧档中重现停步，并走完 002 阿梅至胡老板、003 骑士长至老齐；印花 1→3、邮政点 10→30，原槽未变',
      '29 另起 Godot 冷读第 10 槽，002、003 已读与投递记录、寄收两端回访和原对白检查通过，仍为 3 枚印花、30 点',
      '接续顺序写明先核 02 其余收集项与实战学习、03 勋章，再按编号进入 04；30 五份候选补丁仅通过 git apply --check',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-c20eb6d33',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 14:03：建立33组核对台账，主线导航按实际进度定位至决战和尾声',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 14:03:54 +0800（上海时间）的本地提交 c20eb6d33「一代1231 · 建立33组核对台账并让主线导航按实际进度定位至决战和尾声」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 14:03:54 +0800（上海时间）提交 c20eb6d33，涉及 5 个文件（A 1，M 4），共新增 94 行、删除 36 行',
      '打开导航仪时按当前存档显示章号定位篇章；第 30 章在通关星标、剧情完成或尾声节拍时定位到「第五只碗」',
      '五段篇章改为「晶石碎裂与两队启程」「从烬堡到古王遗都」「黄昏重逢与八道裂口」「非之世界的决战」「第五只碗」',
      '终局清单的通关项改为「击败太阳之影并完成尾声」',
      '新增 docs/GEN1_1231_PROGRESS.md，列出 00 至 32 共 33 组。docs/PROJECT_SCHEDULE.md 新增「一代桌面 · 一代1231 定时接续」一行',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-4d83351fa',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 13:57：补听三城居民在进城前已过期的四句旧闻',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 13:57:44 +0800（上海时间）的本地提交 4d83351fa「一代1231 · 23 补听三城居民在进城前已过期的四句旧闻」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 13:57:44 +0800（上海时间）提交 4d83351fa「一代1231 · 23 补听三城居民在进城前已过期的四句旧闻」，涉及 3 个文件（M 3），共新增 9 行、删除 1 行',
      '织造城守门人、古王遗都归乡旅人各补第一句，秘法都低年级学生补前两句。重访可重听，原当章对白接在后面',
      '补听句数取当前阶段和 chapter_recap_count 中的较小值，先加入当章之前的句子，再加入当章对白',
      'docs/PROJECT_SCHEDULE.md 新增 2026-12-28「一代桌面 · 一代1231 第 23 组居民旧闻补听」一行。排期写明隔离无窗口核对共 15 项通过，未计自然进城、旧档冷读或窗口验收',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-6fd4448aa',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 13:40：显示主线首领练级差额并在战后升级达标时提示',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 13:40:42 +0800（上海时间）的本地提交 6fd4448aa「显示主线首领练级差额并在战后升级达标时提示」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 13:40:42 +0800（上海时间）提交 6fd4448aa「显示主线首领练级差额并在战后升级达标时提示」，涉及 6 个文件（M 6），共新增 30 行、删除 2 行',
      '地图追踪栏和进行中的任务日志在尚未达标时，把括号里的「未达标」换成「出战成员合计还差 %d 级」',
      '战后升级若使同一进行中的主线首领等级要求达标，升级标题改为「等级提升 · 主线首领等级已达标（%d 级）」',
      '只核对本场升级前后同一进行中的目标。代码注释写明按实际入账等级核对，避免预估升级被装备拦截时误报',
      'docs/PROJECT_SCHEDULE.md 新增 2026-12-28「一代桌面 · 主线首领练级进度与达标提示」一行。codex/world-20261215 仍停在 857b766b6',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-1afe26c85',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 13:27：在地图追踪栏和任务日志提前显示剧情首领等级要求',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 13:27:01 +0800（上海时间）的本地提交 1afe26c85「在地图追踪栏和任务日志提前显示剧情首领等级要求」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 13:27:01 +0800（上海时间）提交 1afe26c85「在地图追踪栏和任务日志提前显示剧情首领等级要求」，涉及 5 个文件（M 5），共新增 31 行、删除 14 行',
      '地图追踪栏和进行中的任务日志显示出战均级、首领等级和达标状态，提示为「出战均级 %.1f · 首领 %d 级（已达标）」或「出战均级 %.1f · 首领 %d 级（未达标）」',
      '等级判断抽到 StoryEncounterResolver.level_status，与剧情入口共用；按出战顺序计入倒地角色，后备不参与，最多计入前五位，比较时不四舍五入',
      '已完成的主线不附这句等级提示。代码注释写明提示只说明等级是否达标，其他剧情前置仍以原目标为准',
      'docs/PROJECT_SCHEDULE.md 新增 2026-12-28「一代桌面 · 主线任务提前显示首领等级」一行。codex/world-20261215 仍停在 857b766b6',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec28-ca469eafa',
    version: 'game-2026-12-28',
    date: '2026-12-28',
    title: '一代 12-28 13:10：按当前出战队伍平均等级限制剧情 Boss 开场与挑战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-28 13:10:24 +0800（上海时间）的本地提交 ca469eafa「按当前出战队伍平均等级限制剧情 Boss 开场与挑战」整理。该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-28 13:10:24 +0800（上海时间）提交 ca469eafa「按当前出战队伍平均等级限制剧情 Boss 开场与挑战」，涉及 6 个文件（M 6）',
      '当前出战队伍平均等级低于首领等级时，不触发该场剧情开场和战斗；达到同级即可挑战',
      '按出战顺序计入倒地角色，后备不参与，最多计入前五位，比较时不四舍五入',
      '海盗首领博卡按新增的 BOSS_LEVELS 记为 14 级。太阳之影按混沌言昭的等级计算，战役名录中混沌言昭的推荐等级是 50',
      'docs/PROJECT_SCHEDULE.md 新增 2026-12-28「一代桌面 · 剧情 Boss 等级限制」一行。codex/world-20261215 仍停在 857b766b6',
      '该提交尚未推送到 origin。configs/ 没有新变化。《冒险手册》源文件没有变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-afternoon-overview',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 19:02：桌面分支推进到火力船 HD-2D 地表更新',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据本地仓库 antigravity/starlight-academy-20261215 从 7a5074b02 之后到 74cb4b56a 的 74 个提交，以及 codex/world-20261215 从 78cc41197 之后到 857b766b6 的 3 个提交整理。截至 2026-12-28 09:37（上海时间），这些新提交都还没有推送到游戏仓库的 origin。configs/ 没有新变化。《冒险手册》源文件 player_manual.json 没有变化。',
    highlights: [
      '桌面分支最新提交是 2026-12-27 19:02:43（上海时间）的 74cb4b56a「更新火力船 HD-2D 地表与管线表现，删除全部测试审计脚本及历史验证目录」',
      '世界分支最新提交是 2026-12-27 18:34:52（上海时间）的 857b766b6「同步一代桌面体验排查、分批本地交付及相关排期记录」',
      '桌面分支领先 origin 74 个提交，世界分支领先 origin 3 个提交。二代分支 codex/hold-sequel-20261223 仍停在 4e31664db',
      'docs/PROJECT_SCHEDULE.md 在桌面分支新增 13 行 12-27 安排，世界分支新增其中 12 行',
      '新增 docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md，记录 8 条玩家反馈和 21 条排查与联测。文档写明这些记录不能视为全程通关',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-74cb4b56a',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 19:02：更新火力船 HD-2D 地表与管线表现，删除全部测试审计脚本及历史验证目录',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 19:02:43 +0800（上海时间）的提交 74cb4b56a「更新火力船 HD-2D 地表与管线表现，删除全部测试审计脚本及历史验证目录」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 19:02:43 +0800（上海时间）提交 74cb4b56a「更新火力船 HD-2D 地表与管线表现，删除全部测试审计脚本及历史验证目录」',
      '涉及 3548 个文件（D 3544，M 4）',
      '修改 4 个文件、删除 3544 个文件。修改涉及火力船地表着色器、地表脚本、json/static/scene/battle/hd2d.json 和 tools/README.md',
      '删除内容包括 docs/verification 下 2890 个历史验证文件，以及部分测试审计脚本和历史目录',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-7f512eec6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:54：为火力船五张探索地图铺设与战场一致的地表、投影和冷却光照',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:54:37 +0800（上海时间）的提交 7f512eec6「为火力船五张探索地图铺设与战场一致的地表、投影和冷却光照」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:54:37 +0800（上海时间）提交 7f512eec6「为火力船五张探索地图铺设与战场一致的地表、投影和冷却光照」',
      '涉及 9 个文件（M 7，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-a4c6f646e',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:51：同步战斗敌名与形态，保留正在选取的敌人行和死亡编号',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:51:52 +0800（上海时间）的提交 a4c6f646e「同步战斗敌名与形态，保留正在选取的敌人行和死亡编号」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:51:52 +0800（上海时间）提交 a4c6f646e「同步战斗敌名与形态，保留正在选取的敌人行和死亡编号」',
      '涉及 4 个文件（M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-6fd446523',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:48：保留四句居民闲谈的原章节，补记首次进城后的听取与验收',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:48:41 +0800（上海时间）的提交 6fd446523「保留四句居民闲谈的原章节，补记首次进城后的听取与验收」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:48:41 +0800（上海时间）提交 6fd446523「保留四句居民闲谈的原章节，补记首次进城后的听取与验收」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-f576da31f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:44：为火力船六种敌人和熔炉之心三种形态接入独立像素立绘',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:44:00 +0800（上海时间）的提交 f576da31f「为火力船六种敌人和熔炉之心三种形态接入独立像素立绘」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:44:00 +0800（上海时间）提交 f576da31f「为火力船六种敌人和熔炉之心三种形态接入独立像素立绘」',
      '涉及 7 个文件（M 4，A 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-857b766b6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:34：同步一代桌面体验排查、分批本地交付及相关排期记录',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 codex/world-20261215 在 2026-12-27 18:34:52 +0800（上海时间）的提交 857b766b6「同步一代桌面体验排查、分批本地交付及相关排期记录」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'codex/world-20261215 在 2026-12-27 18:34:52 +0800（上海时间）提交 857b766b6「同步一代桌面体验排查、分批本地交付及相关排期记录」',
      '涉及 2 个文件（A 1，M 1）',
      '文档变动：A docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md、M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4ccb333d7',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:34：记录两座大厅分段耗时、重开复测和首次等待波动',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:34:40 +0800（上海时间）的提交 4ccb333d7「记录两座大厅分段耗时、重开复测和首次等待波动」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:34:40 +0800（上海时间）提交 4ccb333d7「记录两座大厅分段耗时、重开复测和首次等待波动」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4056ffe0d',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:34：为火力船四舱、熔炉之心和撤离拦截战接入 HD-2D 战场与炉火',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:34:27 +0800（上海时间）的提交 4056ffe0d「为火力船四舱、熔炉之心和撤离拦截战接入 HD-2D 战场与炉火」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:34:27 +0800（上海时间）提交 4056ffe0d「为火力船四舱、熔炉之心和撤离拦截战接入 HD-2D 战场与炉火」',
      '涉及 8 个文件（M 4，A 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-cc007aa83',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:32：让公会与研习院卡片取得主题后再填文字，减少开窗时的重复排版',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:32:11 +0800（上海时间）的提交 cc007aa83「让公会与研习院卡片取得主题后再填文字，减少开窗时的重复排版」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:32:11 +0800（上海时间）提交 cc007aa83「让公会与研习院卡片取得主题后再填文字，减少开窗时的重复排版」',
      '涉及 2 个文件（M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-c21bc0fa6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:28：登记一代月底批次的本地交付与候选留存要求',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:28:17 +0800（上海时间）的提交 c21bc0fa6「登记一代月底批次的本地交付与候选留存要求」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:28:17 +0800（上海时间）提交 c21bc0fa6「登记一代月底批次的本地交付与候选留存要求」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-89a3c0d94',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:25：海沟下潜后隐藏室外天气与天空，保留海面氛围和各层音频',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:25:17 +0800（上海时间）的提交 89a3c0d94「海沟下潜后隐藏室外天气与天空，保留海面氛围和各层音频」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:25:17 +0800（上海时间）提交 89a3c0d94「海沟下潜后隐藏室外天气与天空，保留海面氛围和各层音频」',
      '涉及 2 个文件（M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-9318c2cbd',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:23：让施法范围面板沿用青金嵌线，分开图标和选中高亮',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:23:12 +0800（上海时间）的提交 9318c2cbd「让施法范围面板沿用青金嵌线，分开图标和选中高亮」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:23:12 +0800（上海时间）提交 9318c2cbd「让施法范围面板沿用青金嵌线，分开图标和选中高亮」',
      '涉及 2 个文件（M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-cd7607fcf',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:22：登记首次职业晶石完整对白的已读状态，保留取消与重访的原有结算',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:22:31 +0800（上海时间）的提交 cd7607fcf「登记首次职业晶石完整对白的已读状态，保留取消与重访的原有结算」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:22:31 +0800（上海时间）提交 cd7607fcf「登记首次职业晶石完整对白的已读状态，保留取消与重访的原有结算」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-327ff5c6a',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:20：记录三个大厅首次及重开耗时、研习院可用范围和已交回的复测结果',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:20:37 +0800（上海时间）的提交 327ff5c6a「记录三个大厅首次及重开耗时、研习院可用范围和已交回的复测结果」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:20:37 +0800（上海时间）提交 327ff5c6a「记录三个大厅首次及重开耗时、研习院可用范围和已交回的复测结果」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-bf9a6764d',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:20：三个大厅按需读取子页与可见卡片，恢复研习院完整学科列表和精简模式空间',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:20:09 +0800（上海时间）的提交 bf9a6764d「三个大厅按需读取子页与可见卡片，恢复研习院完整学科列表和精简模式空间」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:20:09 +0800（上海时间）提交 bf9a6764d「三个大厅按需读取子页与可见卡片，恢复研习院完整学科列表和精简模式空间」',
      '涉及 6 个文件（M 5，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-86abe5ae3',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:14：为漩涡鳐、潮泥怪及幼体和水凝胶区分战斗立绘与落影',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:14:32 +0800（上海时间）的提交 86abe5ae3「为漩涡鳐、潮泥怪及幼体和水凝胶区分战斗立绘与落影」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:14:32 +0800（上海时间）提交 86abe5ae3「为漩涡鳐、潮泥怪及幼体和水凝胶区分战斗立绘与落影」',
      '涉及 5 个文件（M 3，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-2ffb67ccd',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:10：剧情地图右上角按钮避让队长，离开角落及换场时恢复锚点',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:10:01 +0800（上海时间）的提交 2ffb67ccd「剧情地图右上角按钮避让队长，离开角落及换场时恢复锚点」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:10:01 +0800（上海时间）提交 2ffb67ccd「剧情地图右上角按钮避让队长，离开角落及换场时恢复锚点」',
      '涉及 2 个文件（A 1，M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-58039e18f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:08：保留战后完整对白跨帧清理时的已读计数，撤权或取消仍不登记',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:08:40 +0800（上海时间）的提交 58039e18f「保留战后完整对白跨帧清理时的已读计数，撤权或取消仍不登记」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:08:40 +0800（上海时间）提交 58039e18f「保留战后完整对白跨帧清理时的已读计数，撤权或取消仍不登记」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-bbe40f3bc',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:05：支持城镇和洞窟从开放边缘多向离场，修复近墙移动和返程落点',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:05:49 +0800（上海时间）的提交 bbe40f3bc「支持城镇和洞窟从开放边缘多向离场，修复近墙移动和返程落点」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:05:49 +0800（上海时间）提交 bbe40f3bc「支持城镇和洞窟从开放边缘多向离场，修复近墙移动和返程落点」',
      '涉及 21 个文件（M 20，A 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-c6363bcaa',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:03：汇总二十八条体验记录、首战与存读档实测、卡顿对比及窗口分工',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:03:37 +0800（上海时间）的提交 c6363bcaa「汇总二十八条体验记录、首战与存读档实测、卡顿对比及窗口分工」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:03:37 +0800（上海时间）提交 c6363bcaa「汇总二十八条体验记录、首战与存读档实测、卡顿对比及窗口分工」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-c59f39dd5',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:03：同步桌面场景加载音效需求与验证范围',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 codex/world-20261215 在 2026-12-27 18:03:17 +0800（上海时间）的提交 c59f39dd5「同步桌面场景加载音效需求与验证范围」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'codex/world-20261215 在 2026-12-27 18:03:17 +0800（上海时间）提交 c59f39dd5「同步桌面场景加载音效需求与验证范围」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-b086f86b8',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:02：让战斗魔法与特技按原动画帧在目标脚下投光，减闪时禁用',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:02:53 +0800（上海时间）的提交 b086f86b8「让战斗魔法与特技按原动画帧在目标脚下投光，减闪时禁用」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:02:53 +0800（上海时间）提交 b086f86b8「让战斗魔法与特技按原动画帧在目标脚下投光，减闪时禁用」',
      '涉及 4 个文件（M 2，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-484b05a96',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:02：为探索加载页加入轻风与行进脚步，避开房门声和后台预读',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:02:45 +0800（上海时间）的提交 484b05a96「为探索加载页加入轻风与行进脚步，避开房门声和后台预读」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:02:45 +0800（上海时间）提交 484b05a96「为探索加载页加入轻风与行进脚步，避开房门声和后台预读」',
      '涉及 8 个文件（M 6，A 2）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-96854d457',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 18:00：选敌期间保留未变化的敌方按钮，避免队员刷新吞掉松开事件',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 18:00:59 +0800（上海时间）的提交 96854d457「选敌期间保留未变化的敌方按钮，避免队员刷新吞掉松开事件」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 18:00:59 +0800（上海时间）提交 96854d457「选敌期间保留未变化的敌方按钮，避免队员刷新吞掉松开事件」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-2a1da09ad',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:59：修复黎恩关等地图上沿无法点地移动和贴墙绕行无响应',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:59:48 +0800（上海时间）的提交 2a1da09ad「修复黎恩关等地图上沿无法点地移动和贴墙绕行无响应」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:59:48 +0800（上海时间）提交 2a1da09ad「修复黎恩关等地图上沿无法点地移动和贴墙绕行无响应」',
      '涉及 4 个文件（M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4bf51615a',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:52：为海沟四层与三潮守卫接入独立 HD-2D 战场、地表折光和礁石装饰',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:52:27 +0800（上海时间）的提交 4bf51615a「为海沟四层与三潮守卫接入独立 HD-2D 战场、地表折光和礁石装饰」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:52:27 +0800（上海时间）提交 4bf51615a「为海沟四层与三潮守卫接入独立 HD-2D 战场、地表折光和礁石装饰」',
      '涉及 21 个文件（M 9，A 12）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-e2c7e45e6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:51：队伍页按需加载公会、研习院和辅助中心，关闭弹窗时撤下对应提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:51:33 +0800（上海时间）的提交 e2c7e45e6「队伍页按需加载公会、研习院和辅助中心，关闭弹窗时撤下对应提示」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:51:33 +0800（上海时间）提交 e2c7e45e6「队伍页按需加载公会、研习院和辅助中心，关闭弹窗时撤下对应提示」',
      '涉及 8 个文件（M 7，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-d772b9f8c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:49：调整存读档筛选栏、图标与空状态边距，长章节按整字省略',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:49:05 +0800（上海时间）的提交 d772b9f8c「调整存读档筛选栏、图标与空状态边距，长章节按整字省略」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:49:05 +0800（上海时间）提交 d772b9f8c「调整存读档筛选栏、图标与空状态边距，长章节按整字省略」',
      '涉及 3 个文件（M 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-c7e1d6a3c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:35：分开混战、自动停止键和提示，按敌我立绘、名称与游标错开战斗飘字',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:35:09 +0800（上海时间）的提交 c7e1d6a3c「分开混战、自动停止键和提示，按敌我立绘、名称与游标错开战斗飘字」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:35:09 +0800（上海时间）提交 c7e1d6a3c「分开混战、自动停止键和提示，按敌我立绘、名称与游标错开战斗飘字」',
      '涉及 4 个文件（A 1，M 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-bdbe2a549',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:32：预读大陆时一并加载接驳脚本，减少初次进图的主线程停顿',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:32:49 +0800（上海时间）的提交 bdbe2a549「预读大陆时一并加载接驳脚本，减少初次进图的主线程停顿」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:32:49 +0800（上海时间）提交 bdbe2a549「预读大陆时一并加载接驳脚本，减少初次进图的主线程停顿」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-d45dddb57',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:32：让战果道具区完整显示两行并保留长列表滚动',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:32:04 +0800（上海时间）的提交 d45dddb57「让战果道具区完整显示两行并保留长列表滚动」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:32:04 +0800（上海时间）提交 d45dddb57「让战果道具区完整显示两行并保留长列表滚动」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-2cd66760f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:29：首战提示避开队伍与返回键，换场时收起来源提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:29:50 +0800（上海时间）的提交 2cd66760f「首战提示避开队伍与返回键，换场时收起来源提示」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:29:50 +0800（上海时间）提交 2cd66760f「首战提示避开队伍与返回键，换场时收起来源提示」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-0ec704a99',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:29：序章快跳和点档改用异步地图预读，失败可重试并阻止过期读档覆盖进度',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:29:49 +0800（上海时间）的提交 0ec704a99「序章快跳和点档改用异步地图预读，失败可重试并阻止过期读档覆盖进度」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:29:49 +0800（上海时间）提交 0ec704a99「序章快跳和点档改用异步地图预读，失败可重试并阻止过期读档覆盖进度」',
      '涉及 4 个文件（M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-c982fef3d',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:29：统一标题、建队和队伍页的 HD-2D 视觉，分开地图图例、状态和操作提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:29:39 +0800（上海时间）的提交 c982fef3d「统一标题、建队和队伍页的 HD-2D 视觉，分开地图图例、状态和操作提示」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:29:39 +0800（上海时间）提交 c982fef3d「统一标题、建队和队伍页的 HD-2D 视觉，分开地图图例、状态和操作提示」',
      '涉及 13 个文件（A 2，M 11）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-e753bc6af',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:29：登记桌面玩家体验排查、分派、复现路径和首轮验证',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:29:25 +0800（上海时间）的提交 e753bc6af「登记桌面玩家体验排查、分派、复现路径和首轮验证」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:29:25 +0800（上海时间）提交 e753bc6af「登记桌面玩家体验排查、分派、复现路径和首轮验证」',
      '涉及 2 个文件（A 1，M 1）',
      '文档变动：A docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md、M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-ea75f2f47',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:22：让永夜返图沿用月光草地、紫灰石路和银蓝水面，保留晨辉地表',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:22:01 +0800（上海时间）的提交 ea75f2f47「让永夜返图沿用月光草地、紫灰石路和银蓝水面，保留晨辉地表」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:22:01 +0800（上海时间）提交 ea75f2f47「让永夜返图沿用月光草地、紫灰石路和银蓝水面，保留晨辉地表」',
      '涉及 4 个文件（M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-369163e1f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:21：复用静态地图目录，按当前剧情一次计算解锁并减少密道和小地图逐帧查询',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:21:16 +0800（上海时间）的提交 369163e1f「复用静态地图目录，按当前剧情一次计算解锁并减少密道和小地图逐帧查询」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:21:16 +0800（上海时间）提交 369163e1f「复用静态地图目录，按当前剧情一次计算解锁并减少密道和小地图逐帧查询」',
      '涉及 6 个文件（M 6）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-88b855009',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:20：修复选人搜索与浮层焦点丢失，避免网络角标同步阻塞和推迟采样',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:20:58 +0800（上海时间）的提交 88b855009「修复选人搜索与浮层焦点丢失，避免网络角标同步阻塞和推迟采样」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:20:58 +0800（上海时间）提交 88b855009「修复选人搜索与浮层焦点丢失，避免网络角标同步阻塞和推迟采样」',
      '涉及 4 个文件（M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-619e8005c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:18：扩展双大陆道路、永夜草林、船战和始源神殿的 HD-2D 布景与光色',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:18:55 +0800（上海时间）的提交 619e8005c「扩展双大陆道路、永夜草林、船战和始源神殿的 HD-2D 布景与光色」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:18:55 +0800（上海时间）提交 619e8005c「扩展双大陆道路、永夜草林、船战和始源神殿的 HD-2D 布景与光色」',
      '涉及 17 个文件（M 5，A 12）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-b82448aa4',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 17:18：修正普通遇敌混编和职业 AP 实收，统一探索加载画面并消除移动时逐帧查库',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 17:18:05 +0800（上海时间）的提交 b82448aa4「修正普通遇敌混编和职业 AP 实收，统一探索加载画面并消除移动时逐帧查库」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 17:18:05 +0800（上海时间）提交 b82448aa4「修正普通遇敌混编和职业 AP 实收，统一探索加载画面并消除移动时逐帧查库」',
      '涉及 20 个文件（M 20）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-b6537e66c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:49：沿用速度行动顺序接入战报、波间整备、实收结算与失败重试',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:49:41 +0800（上海时间）的提交 b6537e66c「沿用速度行动顺序接入战报、波间整备、实收结算与失败重试」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:49:41 +0800（上海时间）提交 b6537e66c「沿用速度行动顺序接入战报、波间整备、实收结算与失败重试」',
      '涉及 20 个文件（M 17，A 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-68a8bfdb2',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:49：接入手记与战前档保护、读档排序筛选、对比和周目入口',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:49:37 +0800（上海时间）的提交 68a8bfdb2「接入手记与战前档保护、读档排序筛选、对比和周目入口」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:49:37 +0800（上海时间）提交 68a8bfdb2「接入手记与战前档保护、读档排序筛选、对比和周目入口」',
      '涉及 28 个文件（M 27，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-1581d560c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:49：接入旅途手记、泉边休整、地图标记和支线探索入口',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:49:34 +0800（上海时间）的提交 1581d560c「接入旅途手记、泉边休整、地图标记和支线探索入口」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:49:34 +0800（上海时间）提交 1581d560c「接入旅途手记、泉边休整、地图标记和支线探索入口」',
      '涉及 55 个文件（M 34，A 21）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-ea0ba18e3',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:49：保留旧档商人账本和关闭状态的事件接口，维持空货架与零产出',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:49:30 +0800（上海时间）的提交 ea0ba18e3「保留旧档商人账本和关闭状态的事件接口，维持空货架与零产出」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:49:30 +0800（上海时间）提交 ea0ba18e3「保留旧档商人账本和关闭状态的事件接口，维持空货架与零产出」',
      '涉及 10 个文件（M 2，A 8）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-1dc39ccfa',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:46：恢复公会入口与设施滚动、名录焦点并释放纪念碑回调',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:46:59 +0800（上海时间）的提交 1dc39ccfa「恢复公会入口与设施滚动、名录焦点并释放纪念碑回调」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:46:59 +0800（上海时间）提交 1dc39ccfa「恢复公会入口与设施滚动、名录焦点并释放纪念碑回调」',
      '涉及 5 个文件（M 5）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-1e5868b71',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:44：接入整队配装、调拨与撤销，防止取消后同帧重复响应',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:44:24 +0800（上海时间）的提交 1e5868b71「接入整队配装、调拨与撤销，防止取消后同帧重复响应」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:44:24 +0800（上海时间）提交 1e5868b71「接入整队配装、调拨与撤销，防止取消后同帧重复响应」',
      '涉及 10 个文件（M 5，A 5）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-3d7b7584b',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:41：补齐职业精通纪念、转职快捷格提示与魔法收藏',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:41:54 +0800（上海时间）的提交 3d7b7584b「补齐职业精通纪念、转职快捷格提示与魔法收藏」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:41:54 +0800（上海时间）提交 3d7b7584b「补齐职业精通纪念、转职快捷格提示与魔法收藏」',
      '涉及 5 个文件（M 3，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-a579d53a0',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:41：补齐工坊合成、居民回访和烬堡重建材料核验',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:41:52 +0800（上海时间）的提交 a579d53a0「补齐工坊合成、居民回访和烬堡重建材料核验」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:41:52 +0800（上海时间）提交 a579d53a0「补齐工坊合成、居民回访和烬堡重建材料核验」',
      '涉及 12 个文件（A 9，M 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-788d153cd',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:41：接入商店订货、误售找回与背包目标预览和战后补给',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:41:49 +0800（上海时间）的提交 788d153cd「接入商店订货、误售找回与背包目标预览和战后补给」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:41:49 +0800（上海时间）提交 788d153cd「接入商店订货、误售找回与背包目标预览和战后补给」',
      '涉及 27 个文件（A 15，M 12）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4e6cae8f6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:38：接入莫古邮递后十九封正文、居民交接、印花和跨档校验',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:38:19 +0800（上海时间）的提交 4e6cae8f6「接入莫古邮递后十九封正文、居民交接、印花和跨档校验」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:38:19 +0800（上海时间）提交 4e6cae8f6「接入莫古邮递后十九封正文、居民交接、印花和跨档校验」',
      '涉及 15 个文件（M 13，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-69258d030',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:38：补全手动指令预览、道具与魔法快捷栏和指令记忆',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:38:18 +0800（上海时间）的提交 69258d030「补全手动指令预览、道具与魔法快捷栏和指令记忆」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:38:18 +0800（上海时间）提交 69258d030「补全手动指令预览、道具与魔法快捷栏和指令记忆」',
      '涉及 9 个文件（M 4，A 5）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-5e5b30396',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:25：整合既有探索站点及独立配置，保留桌面门户、交付条件与支路',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:25:46 +0800（上海时间）的提交 5e5b30396「整合既有探索站点及独立配置，保留桌面门户、交付条件与支路」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:25:46 +0800（上海时间）提交 5e5b30396「整合既有探索站点及独立配置，保留桌面门户、交付条件与支路」',
      '涉及 1009 个文件（A 761，M 248）',
      '该提交新增 761 个文件、修改 248 个文件',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-3a9f6d45b',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:25：补齐逐段阅读记忆、村口引导、路线提示与三径探索规则',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:25:35 +0800（上海时间）的提交 3a9f6d45b「补齐逐段阅读记忆、村口引导、路线提示与三径探索规则」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:25:35 +0800（上海时间）提交 3a9f6d45b「补齐逐段阅读记忆、村口引导、路线提示与三径探索规则」',
      '涉及 18 个文件（A 14，M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-853170455',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:25：共用物品容量校验与装备调拨，记录背包变动及实际施法消耗',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:25:33 +0800（上海时间）的提交 853170455「共用物品容量校验与装备调拨，记录背包变动及实际施法消耗」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:25:33 +0800（上海时间）提交 853170455「共用物品容量校验与装备调拨，记录背包变动及实际施法消耗」',
      '涉及 2 个文件（M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-acf7dff71',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:21：修复怪物图鉴选中和收藏刷新及导航仪退出泄漏，外置图鉴静态数据',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:21:09 +0800（上海时间）的提交 acf7dff71「修复怪物图鉴选中和收藏刷新及导航仪退出泄漏，外置图鉴静态数据」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:21:09 +0800（上海时间）提交 acf7dff71「修复怪物图鉴选中和收藏刷新及导航仪退出泄漏，外置图鉴静态数据」',
      '涉及 3 个文件（M 2，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-35a9db413',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:18：接入栖息地生态、连续讨伐、野外退散与巡游提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:18:46 +0800（上海时间）的提交 35a9db413「接入栖息地生态、连续讨伐、野外退散与巡游提示」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:18:46 +0800（上海时间）提交 35a9db413「接入栖息地生态、连续讨伐、野外退散与巡游提示」',
      '涉及 11 个文件（M 3，A 8）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-12497d8c0',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:18：统一装备套装属性、专武胜场成长及新装备建议规则',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:18:44 +0800（上海时间）的提交 12497d8c0「统一装备套装属性、专武胜场成长及新装备建议规则」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:18:44 +0800（上海时间）提交 12497d8c0「统一装备套装属性、专武胜场成长及新装备建议规则」',
      '涉及 7 个文件（M 2，A 5）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-74173036e',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:18：补入首领挑战、分队羁绊及营地谈话的结算规则和静态表',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:18:43 +0800（上海时间）的提交 74173036e「补入首领挑战、分队羁绊及营地谈话的结算规则和静态表」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:18:43 +0800（上海时间）提交 74173036e「补入首领挑战、分队羁绊及营地谈话的结算规则和静态表」',
      '涉及 9 个文件（A 9）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-85fed909e',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:18：衔接太阳之影尾声与通关纪念回看，保留星标槽与播放位置',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:18:41 +0800（上海时间）的提交 85fed909e「衔接太阳之影尾声与通关纪念回看，保留星标槽与播放位置」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:18:41 +0800（上海时间）提交 85fed909e「衔接太阳之影尾声与通关纪念回看，保留星标槽与播放位置」',
      '涉及 7 个文件（M 4，A 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-76ee98b00',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 16:00：以林地景深和青金面板统一装备与魔法页，留足两行装备说明空间',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 16:00:45 +0800（上海时间）的提交 76ee98b00「以林地景深和青金面板统一装备与魔法页，留足两行装备说明空间」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 16:00:45 +0800（上海时间）提交 76ee98b00「以林地景深和青金面板统一装备与魔法页，留足两行装备说明空间」',
      '涉及 4 个文件（A 2，M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-0571d5a38',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:59：修复战斗状态栏连续重建的悬空回调，统一战斗法术列表与返回键样式',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:59:17 +0800（上海时间）的提交 0571d5a38「修复战斗状态栏连续重建的悬空回调，统一战斗法术列表与返回键样式」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:59:17 +0800（上海时间）提交 0571d5a38「修复战斗状态栏连续重建的悬空回调，统一战斗法术列表与返回键样式」',
      '涉及 1 个文件（M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-bca86b433',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:57：在首战前加入无奖励引导，设定支持教程回看与离线 HTML 冒险手册',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:57:44 +0800（上海时间）的提交 bca86b433「在首战前加入无奖励引导，设定支持教程回看与离线 HTML 冒险手册」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:57:44 +0800（上海时间）提交 bca86b433「在首战前加入无奖励引导，设定支持教程回看与离线 HTML 冒险手册」',
      '涉及 17 个文件（M 14，A 3）',
      '文档变动：M docs/DJINN_JOURNEY.md',
      'docs/DJINN_JOURNEY.md 将应声改为轮到同样达级的队员行动时进行，并将「不消耗量表」「行动条消耗」改为「不消耗行动」「行动次数消耗」',
      '当前 player_manual.json 校验和仍与上次同步一致',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-ac074678c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:53：外置战斗与据点模板、锻造和珍宝参数及商店文案并保留动态结算',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:53:07 +0800（上海时间）的提交 ac074678c「外置战斗与据点模板、锻造和珍宝参数及商店文案并保留动态结算」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:53:07 +0800（上海时间）提交 ac074678c「外置战斗与据点模板、锻造和珍宝参数及商店文案并保留动态结算」',
      '涉及 16 个文件（M 14，A 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4a0c5f3c1',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:52：为晨辉大陆地表、水面、地点和行走居民加入像素光影',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:52:46 +0800（上海时间）的提交 4a0c5f3c1「为晨辉大陆地表、水面、地点和行走居民加入像素光影」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:52:46 +0800（上海时间）提交 4a0c5f3c1「为晨辉大陆地表、水面、地点和行走居民加入像素光影」',
      '涉及 11 个文件（A 7，M 4）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-9f9fd9c66',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:51：接入五人建队序章、标题回看和滚动演出所需的旅途与阅读记录',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:51:22 +0800（上海时间）的提交 9f9fd9c66「接入五人建队序章、标题回看和滚动演出所需的旅途与阅读记录」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:51:22 +0800（上海时间）提交 9f9fd9c66「接入五人建队序章、标题回看和滚动演出所需的旅途与阅读记录」',
      '涉及 38 个文件（A 28，M 10）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-6ff7a7df6',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:45：修复研习院答题和公会派遣按钮调用空刷新的问题',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:45:57 +0800（上海时间）的提交 6ff7a7df6「修复研习院答题和公会派遣按钮调用空刷新的问题」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:45:57 +0800（上海时间）提交 6ff7a7df6「修复研习院答题和公会派遣按钮调用空刷新的问题」',
      '涉及 2 个文件（M 2）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-87c954d19',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:45：为晨辉草地和密林战斗接入 HD-2D 布景、角色投影、青金界面和命中特效',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:45:29 +0800（上海时间）的提交 87c954d19「为晨辉草地和密林战斗接入 HD-2D 布景、角色投影、青金界面和命中特效」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:45:29 +0800（上海时间）提交 87c954d19「为晨辉草地和密林战斗接入 HD-2D 布景、角色投影、青金界面和命中特效」',
      '涉及 15 个文件（A 14，M 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-91bdfddd0',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:45：外置调合配方、誓师与职业规划数据并核对既有顺序和类型',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:45:00 +0800（上海时间）的提交 91bdfddd0「外置调合配方、誓师与职业规划数据并核对既有顺序和类型」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:45:00 +0800（上海时间）提交 91bdfddd0「外置调合配方、誓师与职业规划数据并核对既有顺序和类型」',
      '涉及 7 个文件（M 4，A 3）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-77cafaed9',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:40：登记首战前无奖励教程与设定离线帮助的独立安排',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:40:34 +0800（上海时间）的提交 77cafaed9「登记首战前无奖励教程与设定离线帮助的独立安排」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:40:34 +0800（上海时间）提交 77cafaed9「登记首战前无奖励教程与设定离线帮助的独立安排」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-e89bfe189',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:40：登记一代邮递二十封与特种币七件的实施和隔离验收要求',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:40:08 +0800（上海时间）的提交 e89bfe189「登记一代邮递二十封与特种币七件的实施和隔离验收要求」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:40:08 +0800（上海时间）提交 e89bfe189「登记一代邮递二十封与特种币七件的实施和隔离验收要求」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-ed53d0e09',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:34：按真实剧情与档位核对章号、收集雷达和名录，修复相册回放及字号读取写旗',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:34:16 +0800（上海时间）的提交 ed53d0e09「按真实剧情与档位核对章号、收集雷达和名录，修复相册回放及字号读取写旗」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:34:16 +0800（上海时间）提交 ed53d0e09「按真实剧情与档位核对章号、收集雷达和名录，修复相册回放及字号读取写旗」',
      '涉及 17 个文件（M 16，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4e9424a22',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:26：登记一代 HD-2D 分批转换与地图遇敌验证安排',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:26:23 +0800（上海时间）的提交 4e9424a22「登记一代 HD-2D 分批转换与地图遇敌验证安排」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:26:23 +0800（上海时间）提交 4e9424a22「登记一代 HD-2D 分批转换与地图遇敌验证安排」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-fc7a7d96c',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:24：修正存档体检误判并按正式名册统一装备图谱和全域搜索',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:24:42 +0800（上海时间）的提交 fc7a7d96c「修正存档体检误判并按正式名册统一装备图谱和全域搜索」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:24:42 +0800（上海时间）提交 fc7a7d96c「修正存档体检误判并按正式名册统一装备图谱和全域搜索」',
      '涉及 6 个文件（M 5，A 1）',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-39a71d9c4',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:24：补记一代1231逐条实走验收、首败与复测要求',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:24:29 +0800（上海时间）的提交 39a71d9c4「补记一代1231逐条实走验收、首败与复测要求」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:24:29 +0800（上海时间）提交 39a71d9c4「补记一代1231逐条实走验收、首败与复测要求」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-20719fba5',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:24：同步桌面战斗移除进度条与速度顺序需求',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 codex/world-20261215 在 2026-12-27 15:24:07 +0800（上海时间）的提交 20719fba5「同步桌面战斗移除进度条与速度顺序需求」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'codex/world-20261215 在 2026-12-27 15:24:07 +0800（上海时间）提交 20719fba5「同步桌面战斗移除进度条与速度顺序需求」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-9cab8461f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:23：移除战场头像进度条，每回合按敌我有效速度依次行动',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:23:33 +0800（上海时间）的提交 9cab8461f「移除战场头像进度条，每回合按敌我有效速度依次行动」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:23:33 +0800（上海时间）提交 9cab8461f「移除战场头像进度条，每回合按敌我有效速度依次行动」',
      '涉及 15 个文件（M 13，D 2）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-81722b5d2',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 15:07：登记一代1231桌面补全范围、验收与停工时间',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 15:07:31 +0800（上海时间）的提交 81722b5d2「登记一代1231桌面补全范围、验收与停工时间」整理。截至 2026-12-28 09:37（上海时间），该提交尚未推送到游戏仓库的 origin。configs/ 没有新变化。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 2026-12-27 15:07:31 +0800（上海时间）提交 81722b5d2「登记一代1231桌面补全范围、验收与停工时间」',
      '涉及 1 个文件（M 1）',
      '文档变动：M docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-28 09:37（上海时间），该提交尚未推送到 origin。configs/ 没有新变化',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-schedule-experience',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27：排期新增专项补全、速度行动与体验排查等安排',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据桌面分支与世界分支在 2026-12-27 下午至傍晚提交中的 docs/PROJECT_SCHEDULE.md 和 docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md 整理。configs/ 没有新变化。',
    highlights: [
      '桌面分支排期新增 13 行：一代1231 专项补全、战斗按速度轮流行动、一代1231 全流程逐项验收、全面 HD-2D 视觉分批转换、一代1231 邮递与特种币裁定、首战教程与离线帮助、探索与战斗试玩反馈、体验、卡顿与 UI 排查、HD-2D 界面重叠实测、城镇与洞窟多向离场、场景加载音效、一代1231 分批本地提交、一代1231 四句居民旧闻',
      '世界分支排期新增前 12 行，没有「一代1231 四句居民旧闻」',
      '专项补全写明最迟上海时间 2026-12-31 23:59:59 停止，仅在桌面分批本地提交，不推送',
      '战斗按速度轮流行动写明移除战场左上角头像进度条，每回合敌我一起按速度从快到慢出手，敌人最快时由敌人先行动',
      '体验排查单写明最初版本 b6537e66c，共 8 条玩家反馈、21 条排查与联测记录；新档连续实走到首战、返图、存档、退出再读，中后期以旧档抽查，不能视为全程通关',
      '首战后开队伍菜单的最长一帧从 5.91 秒降至 0.26 秒。文档写明完整新档连续通关、长时间运行、真实难度和未抽到的剧情分支仍需单独验收',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-78cc41197',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 08:15：第 32 批全量首过与 12-27 暂停交接',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 codex/world-20261215 在 2026-12-27 08:15:05（上海时间）的提交 78cc41197「记录第 32 批全量首过及 12 月 27 日暂停交接」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      '新增 docs/CODEX_2026-12-27.md：第 32 批于 08:12:18 完成，主线 50/50、专项 168/168 全部首次通过，顺序与清单一致，零重试，原始凭证通过审核',
      '第 17、18、20、29、30、32 批通过审核，正式全量累计 6/100，独立新档通关 0/100。A 至 K 组的整合版通关单独记录',
      '第 31 批停在主线 3/50、专项 0/168，不计入正式成绩。06:09:12 用第 3 步原档副本复验通过，只计单项复验',
      '第 32 批写入结果后、归档前，磁盘可用约 4.80 GiB，队列因磁盘保留空间退出并保留原始目录。交接记录要求仅在用户明确复工且空间超过 5 GiB 后，先核验及归档第 32 批，再从第 33 批新档接续',
      '08:13 游戏项目已按用户要求全部暂停，48 个原会话均空闲，自动唤醒、汇报和回归均已暂停',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-7a5074b02',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 08:15：游戏项目排期记录林间四事与 12-27 暂停',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 08:15:05（上海时间）的提交 7a5074b02「同步林间四事排期并记录 12 月 27 日全项目暂停」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'docs/PROJECT_SCHEDULE.md 新增三行 2026-12-27 记录：「人间林间四事」「恢复原会话与回归」「暂停全部当前任务」。codex/world-20261215 的 78cc41197 包含相同的排期内容',
      '恢复记录写明，用户通知复工后，原 33 个会话与追加截图中的 15 个会话按既有分工接续，保留同版回归和整合版复测各自的凭证及计数',
      '暂停记录写明，用户要求暂停全部运行中的游戏项目任务，确认停止后提交，并将桌面和 Codex 两个分支分别推送至 Codeup。08:13 已确认 48 个原会话均空闲，游戏项目的自动唤醒、汇报和回归暂停，保留停工标记与测试现场，等待用户明确复工',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-4d9f5319d',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 07:08：校订首领补给、招式和太阳之影推进顺序',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 07:08:04（上海时间）的提交 4d9f5319d「按沙月、影乡与终战实测校订补给、招式和太阳之影推进顺序」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'game/world/BOSS_GUIDE.md 为土将·阿斯摩·再战补充补给：月影客栈住宿 80 G，可回满生命和魔力；海角镇阿海出售海产生鱼片，每份 100 G。阿斯摩举盾后物理伤害减半，并按实际扣血的 10% 反弹，原说明为「坚壁之怒会反弹物理伤害」',
      '影乡寄生体的参考属性改为本体基础 HP 1700（实战随队伍缩放）、攻击 98、防御 66、速度 70，圣属性伤害 ×1.5、暗属性伤害 ×0.5。本体生命降到 60% 或以下时，可在行动时发动一次分裂体，召出两只基础生命为 600 的小体',
      '影乡寄生体的策略补充：双战士也能用学到的忍术，可用雷遁集中攻击本体。雷遁每次消耗 18 MP，以太可恢复 30 MP，竹叶药屋的采药人出售特级以太，每瓶 400 G',
      '皇帝·言昭一节改为：击败混沌后退路关闭，先迎战太阳之影，再到中央裂口救人，最后走南桥。混沌言昭一节改为：战胜后先迎战太阳之影，告别剧情结束后调查中央的救援裂口，接回昼隐与夜织。混沌言昭的参考攻击由 130 改为 128；原推荐道具储备改为进战前用回复泉整备，保留不死鸟之尾救起主力，并注明小屋只能用于战外休整',
      '提交说明写明按沙月、影乡与终战实测校订；该提交只修改首领说明文档',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-97c3c7e70',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:52：四处地点新增林间四事',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:52:48（上海时间）的提交 97c3c7e70「在龙草圃等四地加入林间四事与抛露、播棋、折蜡布及沿街接词」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      '新增 docs/WAYSIDE_CANOPY.md：龙草圃通收露台《不肯低头的花》，长老树西径通藏栎坡《一颗都不许少》，莫古林通叠蜡间《带一角夏天上路》，绒耳窝通接字巷《从一场雨走到一盏灯》。四处都从原地点步行进入，沿用原地点门槛，南口随时能回去',
      '收露台用抛露给三朵高枝上的花浇水；藏栎坡用播棋把十一颗橡果播进仓里；叠蜡间按样板折蜡布；接字巷沿街读招牌，用前一个词的尾字接后一个词的首字，让灯豆学会从「雨」走到「灯」',
      '每条故事可先向两位居民打听，选定后再回来。Esc 关窗，R 重开当前操作板，播棋与折蜡布支持 Z 撤回。已接委托、接词进度、完成操作和结局随正常存档保存，四条支线不消耗道具或金币',
      '隔离验证使用 Godot 4.6.3 无窗口模式，五份正式存档在新进程读回，八种结局均检查了对话、操作台与回访。没有跑完整主线，也没有进行人工画面验收。首次导入时 Better Terrain 在编辑器退出阶段报告空引用，同一副本复导入无报错或警告',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-aaf5b1858',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:45：灯鱼归队补齐引路册、布信与小生物',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:45:29（上海时间）的提交 aaf5b1858「补齐灯鱼归队的晶印引路册、布信与小生物，演出红鱼归队并修正北巷指路」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'docs/STARLOOM_MEMORY.md：两张梦境图的小地图下沿显示灯鱼数量和八枚晶印。左上角按钮或集市东南角的桌子可打开引路册；接信后按钮变为「读布信」，翻阅不会替玩家送信。重逢后露弥送的「绯线晶印」保存在当周目的引路册里，布信和绯线晶印都不占背包',
      '集市东边可摸拉车的铃壳蜗牛咚咚，小院里的绣翅蝶点点会用翅尖指路。两只小生物均为可选互动，不触发战斗或改变任务进度',
      '露弥和帕梭在两条线索齐全后均引向北巷，问过育灯师后均指向泉东。接信中途取消则不接信；交信中断时红鱼不会提前归队，可以重新送信',
      '红鱼由露弥手边的布信游向晶石上方的空位，归位时点亮最后的灯与晶印。读档后直接显示八尾，不重复播放',
      '隔离验证使用 Godot 4.6.3，预置忆纱完成，从浮铃集市开始。交付与红鱼归队通过 49 项检查，重启读档、人物位置和离开回廊支线通过 41 项检查，另一条路线的场景位置、指路、交互与布信提示通过 57 项检查。未从序章自然通关或验收发行包',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-8b15c3c5f',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:44：修复断网时帧率角标的网络识别',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:44:57（上海时间）的提交 8b15c3c5f「修复断网时 FPS 角标将 IPv6 回环地址识别为其他网络的问题」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'gdscripts/core/ui/frame_rate_display.gd 在判断网络地址时，同时忽略压缩和展开形式的 IPv6 回环地址及未指定地址，例如 ::1 和 0:0:0:0:0:0:0:1',
      '判断网络类型时跳过 lo、lo0 以及名称含 loopback 的回环接口，避免断网时显示为「其他网络」',
      '该提交没有附带验证记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-677d342e2',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:36：迷雾林低血提示按背包选择休整方式',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:36:36（上海时间）的提交 677d342e2「迷雾林换队低血提示按背包选择帐篷、小屋或一般休整」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'ch03_shipwreck 阶段，暗队有成员倒地或不足半血时，世界地图按背包内容给出前往迷雾林前的提示',
      '优先在有帐篷时提示「可先用帐篷露营，再去龙栖岭东南的迷雾林。」；没有帐篷但有小屋时提示「可先用小屋休整，再去龙栖岭东南的迷雾林。」；两者都没有时提示「先恢复体力，再去龙栖岭东南的迷雾林。」',
      '该提交没有附带验证记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-d1597fb12',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:14：影乡告别前同时提示学艺与告别',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:14:08（上海时间）的提交 d1597fb12「影乡告别前同时提示授课与剧情选项，避免重复指向学习」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      '影乡（shadow_isle）在 ch09_leave_unconfirmed 阶段，暗队的路线提示由「找刃无学传承，战中可用以太回魔。」改为「找刃无学艺或告别，战中可用以太回魔。」，同时提示授课与剧情选项',
      '该提交没有附带验证记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-bffa2f89e',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:13：关闭轻甲突击时沿用开战物防和回避',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:13:40（上海时间）的提交 bffa2f89e「关闭轻甲突击时戒指状态查询沿用开战物防和回避」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'gdscripts/systems/personal_equipment_projection.gd 修改装备刷新条件：关闭轻甲突击时，查询戒指状态或免疫也不再提前替换本场的物防和回避，继续沿用开战装备',
      '启用轻甲突击时，戒指状态或免疫查询仍只撤销旧装备赋予的开场护盾，保留法术护盾和公主指环的濒死判定',
      '该提交没有附带验证记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-80f7fbd28',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 06:12：梦境醒来后施放时间倒流的隔离实测',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 在 2026-12-27 06:12:36（上海时间）的提交 80f7fbd28「记录梦境醒来后从第二回合施放时间倒流的隔离实测」整理。截至 2026-12-27 14:56（上海时间），该提交已推送到游戏仓库的 origin（Codeup）。configs/ 没有新变化。',
    highlights: [
      'docs/DREAM_CHAPTER.md 新增隔离实测记录：在 feb40e8a1 的隔离副本中用 Godot 4.6.3 无窗口运行，使用独立存档和数据库。测试预置第 6 章门槛、五人队全员 60 级、第五人的时魔道士及教材资格，将入梦概率设为 100%、林地野狼生命调到 99,000；正式配置不变',
      '醒来后回到同一场普通遭遇，全队行动进入第 2 回合，野狼剩 98,751 HP。第五人从「魔法 → 时空魔法 → 时间倒流」施放，战斗回到第 1 波第 1 回合，野狼恢复至 99,000 HP，施法者 MP 从 252 变为 251',
      '队伍生命、其余魔力、双方状态、阵型、先手、背包和金币与开局一致。梦境保持完成，再次用该普通遭遇检查入梦，即使概率为 100% 也无法重入',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec27-0003-local-commits',
    version: 'game-2026-12-27',
    date: '2026-12-27',
    title: '一代 12-27 00:03：此前未提交的内容已在本地提交',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '2026-12-27 00:03（上海时间），本地两个分支分别提交了此前文档记为尚未提交的对应内容。已核对的文件内容与此前同步时一致，没有再改。此前条目中的「未提交」是当时记录的状态。',
    highlights: [
      'antigravity/starlight-academy-20261215 在 00:03:37 新增本地提交 feb40e8a1「完善帧率与网络显示、战斗补给和转场，补充剧情引导与控制器验证」，相对 d6a00e68f 涉及 41 个文件',
      'codex/world-20261215 在 00:03:38 新增本地提交 080484e14「同步 12 月 26 日项目排期与第 30 批回归记录」，只改 docs/CODEX_2026-12-26.md 和 docs/PROJECT_SCHEDULE.md',
      '截至 2026-12-27 00:06（上海时间），两次提交都没有推送到各自的 origin：antigravity/starlight-academy-20261215 领先 103 个提交，codex/world-20261215 领先 15 个提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2358-hints-fps-network',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 23:58：章节补给指引、混沌言昭说明、帧率旁网络类型与守城开场',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 23:57 至 23:58 仍未提交的探索目标、路线提示、首领说明、帧率角标和战斗开场改动整理。本地分支 HEAD 仍是 d6a00e68f。',
    highlights: [
      '迷雾林前补上检查体力，沙月反攻补上客栈休整，影乡告别补上战中可用以太，混沌言昭补上末阶段行动后回血',
      '首领说明改写阿斯摩再战、影乡寄生体的推荐，并把混沌言昭的生命与三阶段改按比例和行动结束回血描述',
      '帧率角标左侧显示无网络、Wi-Fi、有线网络、移动网络或其他网络',
      '影乡告别和秘法都守城加入共用地图开场的节拍，避免交稿后又催取手稿',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2356-schedule-review-network',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 23:56：排期新增四处战斗复核与 FPS 左侧网络类型',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 23:56 仍未提交的 docs/PROJECT_SCHEDULE.md 整理。configs/ 没有新变化。',
    highlights: [
      '新增「四处战斗与转场释放复核」，并写明用户再次确认 23:59 停工，等另行通知后继续',
      '新增「FPS 左侧网络类型」：帧率角标左侧显示当前网络类型，断网时保留「无网络」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2355-mysidia-hints',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 23:55：秘法都按尚缺的手稿或观测分别提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 23:55 仍未提交的秘法都居民与地图推进提示整理。本地分支 HEAD 仍是 d6a00e68f。',
    highlights: [
      '昼隐在手稿已交付后，按守城是否完成、观测是否取得给出不同台词',
      '索菲和广场推进点只提示尚缺的那一份资料，两份都缺时仍用原来的先后提示',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2354-audio-assist-floor',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 23:54：小回复尾音、小冰雹音量、解毒上浮与双攻保底升级扣回',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 23:54 仍未提交的音频、战斗表现和升级结算改动整理。本地分支 HEAD 仍是 d6a00e68f，桌面仓库的 docs/ 与 configs/ 没有新变化。',
    highlights: [
      '小冰雹 hail 的冰系音量增加 -3.0 分贝；注释写明其余冰系仍按原音量播放',
      '小回复 cure 与神圣共用 holy_magic_cast.mp3，只缩短这次治疗的尾音：保持 0.32 秒后，用 0.52 秒淡到 -60.0 分贝再停止',
      '音效池轮转时先取消复用节点上的旧淡出，避免停掉新声音',
      '解毒动画着色为 #36ffcb，并从目标身前向上移动 32.0 像素；注释写明快进时仍与六帧动画同步结束',
      '入战记录双攻保底实际补足的差额，战末升级时扣回，使升级前后按正常属性计算',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2351-batch30',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 23:51：第 30 批回归整轮通过，正式全量 5/100',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 codex/world-20261215 工作区中尚未提交的 docs/CODEX_2026-12-26.md 整理。该分支 HEAD 仍是 2db9f5ffe。',
    highlights: [
      '23:51:44 第 30 批主线 50/50、专项 168/168 均首次通过，归档后复核 218 份凭证通过',
      '同版计入第 17、18、20、29、30 批，独立新档通关 0/100',
      '23:51:52 原队列自动进入第 31 批，未计入整轮；按排期最晚 23:59 停止',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2235-wave-intermission',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 22:35：波次整备的补给目标改为显示序号、状态和生命魔力',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 22:35 仍未提交的 battle_wave_intermission 脚本和数据整理。本地分支 HEAD 仍是 d6a00e68f，docs/ 与 configs/ 没有新变化。',
    highlights: [
      '整备目标下拉不再只显示姓名，改为按出战队列序号显示序号、姓名、状态、生命和魔力',
      '生命不大于 0 时标注「（倒地）」；否则若处于石化，标注「（石化）」',
      '注释写明即使角色同名，也能按实际序号分清受伤者',
      '使用道具后立即刷新全队目标文字，但不重建选项；注释写明这样可避免群体恢复后跳回第一名队员',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2227-portal-title',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 22:27：剧情门牌在布景后按领取进度恢复',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 22:27 仍未提交的 gdscripts/scene/map/twilight_environment.gd 整理。本地分支 HEAD 仍是 d6a00e68f，改动尚未提交。',
    highlights: [
      '布景完成后，若剧情推进门上有 TitleLabel，且当前地图活动节拍在 portal_titles 中有记录，就按领取进度重写门牌',
      '注释写明布景会写入固定地名；回营或首次抵达晶台时立即恢复门牌，无需再触发背包变动',
      '这段恢复写在仅处理 new_crystal 东侧图案之前，因此不限于新晶石地图',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2221-shadow-dialogue',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 22:21：影乡剧情对白与居民回访有未提交改动',
    category: 'npc',
    categoryName: '一代游戏开发进度',
    icon: '🏛️',
    tagType: 'info',
    description: '依据 22:21 仍未提交的影乡剧情对白、居民回访和战斗开场改动整理。本地分支 HEAD 仍是 d6a00e68f，docs/ 与 configs/ 没有新变化。',
    highlights: [
      '影乡三个节拍的开场和完成对白被改写：抵达时点出刃无被说成背叛影乡，两段往事之后先听老族长再去东边找影枫',
      '告别节拍开场新增刃无说明这一仗之后要走，想学二刀流和五门忍术可在开战前来找他',
      '告别完成后写明盗贼和忍者职业已解锁，离岛前可回东北的族长居所领取补给；刃无离队后岸边留着一行脚印，生死仍未写成确认',
      '听过老族长证言后，再与刃无交谈会指向东边竹林的影枫；影枫说明真相后，再找老族长不再重复登记证言',
      '影乡告别与太阳之影、戈闻复职一样，地图和战斗共用开场：只跳过当前节拍已读对白，直接进入战斗时仍补播',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2155-fengdu-retest',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:55：酆都说明补上多难度实战复测',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 21:55 仍未提交的 docs/FENGDU.md 整理。该文档新增「多难度实战复测」，改动尚未提交。',
    highlights: [
      '从同一份 25 级测试存档出发，用四队交叉测试四档全局难度和三档普通怪',
      '记录通过还阳及重启读档核验的 18 趟，共 324 战，两种结局各 9 趟',
      '每格为整趟总回合数和倒地人次；文档写明单次通关不能推算胜率',
      '星穹极难叠加高级时，改在 5F 开场用圣水后，战士双黑魔和双战士黑魔都打过了红莲狱主',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2145-fengdu-doc',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:45：酆都说明改成分档花膏表，并调整战斗准备',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 21:45 仍未提交的 docs/FENGDU.md 整理。该文档改动尚未提交，这次改写没有另附复测记录。',
    highlights: [
      '花膏说明改成按全局档位和普通怪分列的表：剧情和标准合计 18，困难初级或中级合计 20，困难高级合计 28，极难初级或中级合计 28，极难高级合计 43',
      '表前写明全程常规战利品中有 16 份彼岸花膏，黄泉路和酆都交互各给 1 份；每行独立计算，选定两档难度并保持到还阳',
      '战斗准备改为进墓道前补满生命，并备好恢复药、解毒药、以太和不死鸟之尾',
      '新增建议：星穹极难且普通怪为高级时，可在 5F 开场用 6F 石棺里的净墓圣水打掉守陵骷髅',
      '难度设置补上困难试炼下狂暴僵尸兵 257 生命、98 攻击，星穹极难下 333 生命、117 攻击',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2137-fengdu',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:37：酆都战斗提示与分档花膏补给有未提交改动',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 21:37 尚未提交的 json/static/scene/world/fengdu_battle.json，以及 21:26 尚未提交的 fengdu_battle.gd 整理。这些文件仍未提交，也没有对应的验收记录。docs/FENGDU.md 没有随这次改动更新。',
    highlights: [
      '公墓 5F 提示改为「用净墓圣水先除守陵骷髅，再用火攻两翼的腐尸犬。」',
      '新增 supplies，补给道具是彼岸花膏；困难档默认只在公墓 1F 额外给 2 份',
      '普通怪设为高级时，困难档改为公墓 6F 3 份、4F 2 份、3F 2 份、1F 3 份',
      '极难档默认是公墓 6F、4F、3F 各 2 份，1F 4 份；高级时改为 6F 8 份、5F 2 份、4F 4 份、3F 3 份、1F 4 份，忘川渡和沉冤牢各 2 份',
      '脚本写明高级怪叠加全局困难或极难时使用替代表，不累加两档补给，额外补给只给队首追加一次',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2125-stop',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:25：排期新增今晚停工与提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 21:25 仍未提交的 docs/PROJECT_SCHEDULE.md 整理。新增「今晚停工与提交」。同一份未提交排期还补入了此前这份工作区排期里没有的较早行，其中一部分与 codex/world-20261215 已提交排期相同。这一行本身没有执行记录。',
    highlights: [
      '用户指定上海时间 12 月 26 日 23:59 停止本项目所有运行中的对话、自动接续和测试',
      '12 月 27 日 00:00 由本次调度对话统一在本地提交全部项目代码',
      '到点保留进度，分支分别核对并提交，不推送；仅本次，不改里程碑',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2125-speaker',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:25：开局选人卡改用独立喇叭按钮',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据本地提交 d6a00e68f「开局选人卡改用独立喇叭按钮，满员也能试听且不改队伍顺序」整理。提交说明本身没有另附试听验收记录。',
    highlights: [
      '点击角色卡右上角的喇叭即可试听，选满五人后也能听，队员和顺序保持不变',
      '关闭语音或该角色没有当前语言的录音时隐藏喇叭',
      '喇叭独占点击，不触发外层卡片的选人、退队或满员提示',
      '排期「一代桌面 · 选人卡喇叭试听」随这次提交写入版本库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2124-controller',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:24：属性控制器说明补上新神龙返程自动档备份',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚡',
    tagType: 'info',
    description: '依据 21:24 尚未提交的 tools/attribute_controller/README.md 整理。这些文件仍未提交，说明本身没有附这次检查的通过记录。',
    highlights: [
      '新神龙胜利和补领写入的返程快照也使用 scene_autosave.cfg，有该文件时下一次切换会备份当前版本',
      '还原备份不会延长游戏的五分钟有效期',
      '游戏内置辅助只在编辑器中开放，导出的 Windows 游戏忽略其保底和加成设置；独立控制器不依赖该开关',
      'verify_game.gd 新增返程快照备份检查，不触发胜利或领取',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2123-transition',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:23：进战过渡在取回加载前短暂等待',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚡',
    tagType: 'info',
    description: '依据 21:23 尚未提交的 battle_entry_transition.gd 整理。该改动仍未提交，也没有对应的验收记录。',
    highlights: [
      '正常进战和撤销共用一次取回已完成的线程加载',
      '取回前按真实时间等待静态表中的 COLLECT_GRACE_USEC，新增值为 1000 微秒',
      '回收期间如果已经退出、换图或读档，旧请求只交还资源，不再切入战斗',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2123-autosave',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:23：新神龙胜利和补领更新五分钟场景自动档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚡',
    tagType: 'info',
    description: '依据本地提交 189ab0f9f「为新神龙胜利和补领更新五分钟场景自动档，保留正式存档」整理。提交说明本身没有另附复测记录。',
    highlights: [
      '新神龙胜利后、结算页出现前，为当前真实胜利保存返程断点，写回原探索图',
      '胜利时快照记下本周目胜利；奖励仍可领取时写入计划奖励和领取标记，满堆时只记胜利，留给古碑补领',
      '回到中枢实际入包或补领后，若结果包含新神龙，再按现场结果改存',
      '不改变五分钟期限和独立槽位；快照未生成或保存失败时保留原自动档',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2120-search',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:20：开局按姓名全局查找队员',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据本地提交 ccc25bc85「开局按姓名全局查找队员，已选浮层支持逐个取消和全部取消」整理。提交说明本身没有另附验收记录。',
    highlights: [
      '页眉搜索覆盖所有作品，当前网格只显示其中一个作品时也可以跨作品点选',
      '右上角已选人数改为按钮，可在不模糊背景的浮层里逐个或全部取消',
      '全部取消会一次清空全部作品中的队员；仍须选满五人才能继续',
      '排期「一代桌面 · 开局全局搜人和已选管理」随这次提交写入版本库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2119-voice',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:19：开局选人接入 33 组原创中日语音',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据本地提交 bbb897249「开局选人接入 33 组原创中日语音，塞西尔保留点击反馈」整理。此前 21:13 记录的未提交选角语音现已写入版本库。提交说明本身没有另附试听验收记录。',
    highlights: [
      '提交包含开局选角语音核对表、中文和日语语音，以及 roster_voice.gd',
      '提交时的核对表仍写明只在成功入队时播放最新一句，塞西尔保留点击声',
      '排期「一代桌面 · 开局选角双语语音」随这次提交写入版本库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2117',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:17：排期新增开局搜人、已选管理和喇叭试听',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据仍未提交的 docs/PROJECT_SCHEDULE.md 整理。21:14 新增「开局全局搜人和已选管理」，21:17 又新增「选人卡喇叭试听」。两行本身没有完成或验收记录。',
    highlights: [
      '「开局全局搜人和已选管理」：名册输入一个字即可跨作品下拉选人；点右上角已选人数，在不模糊背景的浮层里逐个或全部取消',
      '搜索结果、头像、队伍顺序、已选人数和下一步同步，仍须选满五人，不改里程碑',
      '「选人卡喇叭试听」：将「声」角标改为独立喇叭按钮，选满 5 人后仍可试听其他角色',
      '试听只播放当前语言已有的录音，不改变队员、顺序和下一步状态',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2113-voice',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:13：开局选角补上未提交的中日双语语音',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 21:13 尚未提交的 assets/audio/sfx/roster/README.md 和 roster_voice.gd 整理。这些文件仍未提交，核对表没有另附试听验收记录。',
    highlights: [
      '核对表按开局名册的 34 个 ID 核对，公开资料能确认其中 17 位在其他作品有日语配音',
      '游戏中的回应均为本项目原创台词；选人页可在中文、日语、关闭之间切换',
      '只在成功入队时播放最新一句，取消和未配音角色保留菜单点击声',
      '塞西尔经确认留空；中文和日语目录各有 33 个 MP3，没有塞西尔的语音文件',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2113',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:13：修正游戏辅助生效值的整型属性声明',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚡',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 2cc20bf70「修正游戏辅助生效值的整型属性声明」整理。提交说明本身没有另附复测记录。',
    highlights: [
      '提交只改 quick_assist.gd 中读档和开局共用的生效值',
      '生效值改为带整型声明的属性；辅助可用时保留传入值，不可用时写成 0',
      '原注释仍写明导出包保留原始存档设置，运行时始终按全部关闭处理',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2109',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:09：开局选人支持按作品筛选',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9580d23fb「开局选人支持按作品筛选，跨作品保留五人阵容和入队顺序」整理。提交说明本身没有另附验收记录。',
    highlights: [
      '开局名册顶部新增作品分类：全部、最终幻想一至最终幻想六，以及维度',
      '筛选只隐藏名册卡片，保留先前选择和入队顺序，可跨作品选择',
      '单个作品会放大头像并列出套装侧重；从改名页返回时先展示全员',
      '排期「选人页按作品筛选」随这次提交写入版本库；「开局选角双语语音」仍未提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2108',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 21:08：补齐古王遗都戈闻和茜罗的剧情对白',
    category: 'npc',
    categoryName: '一代游戏开发进度',
    icon: '🏛️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 395786edd「补齐古王遗都戈闻和茜罗的剧情对白，避免复职战重播返城开场」整理。提交说明本身没有另附复测记录。',
    highlights: [
      '古王遗都开场改为去东南边的旧酒馆找戈闻，随后在旧酒馆交代去城东北古王陵看茜罗的姐姐',
      '茜罗在石棺前的对白补上对姐姐的追忆，并决定回城找戈闻一起守住城门',
      '戈闻复职开场改为两人一起守到最后一个人过门',
      '太阳之影与戈闻复职若已在地图上播过同一段开场，战斗中只跳过当前节拍的已读对白；直入战斗时仍补播',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2059',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:59：排期新增开局选角双语语音',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 20:59 仍未提交的 docs/PROJECT_SCHEDULE.md 整理。新增行本身没有完成或验收记录。',
    highlights: [
      '未提交排期在「选人页按作品筛选」之后新增「开局选角双语语音」',
      '按当前 34 人名册核查配音出处，成功入队时按角色播放中日双语原创短句，可切换语言',
      '塞西尔按用户确认预留两种语音，沿用点击声',
      '保留作品筛选与五人顺序，音效音量沿用玩家设置，不改里程碑',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2057',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:57：酆都说明补上难度设置与分档花膏补给',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 20:57 仍未提交的 docs/FENGDU.md 整理。该文档改动尚未提交，说明本身没有另附这次改动的复测记录。',
    highlights: [
      '补给句改为每组由队首结算一次，并写明常规花膏每次掉两份',
      '困难试炼击败公墓 1F 召唤者后额外获得 2 份花膏；星穹极难在公墓 6F、4F、3F 战后各增加 2 份，1F 战后增加 4 份，两档都保留原有掉落',
      '算上黄泉路和酆都的交互奖励，剧情、标准、困难和极难全程分别能拿到 18、18、20 和 28 份花膏',
      '新增「难度设置」：普通怪初级、中级、高级沿用 85%、100%、120% 属性倍率，影响 12 场普通战，不影响六组首领及其援军',
      '标准冒险下，入口游荡僵尸的生命依次为 374、440、528，攻击为 64、75、90；全局档位再调整所有敌人的生命和攻击',
      '原「中级难度复测」标题改为「标准冒险 · 普通怪中级复测」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2051',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:51：开局 34 人换上手绘头像，六位初代队员改用姓名',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 d532eb878「为开局 34 人换上手绘头像并给六位初代队员命名」整理。提交说明本身没有另附验收记录。',
    highlights: [
      '提交替换了 34 张选角头像和 34 张图鉴头像',
      '初代六人的默认姓名改为雷铎、罗斐尔、伊芙琳、诺弥、米洛、塔岚',
      '开局选角说明随提交入库：选角、改名和换人页使用 34 张单独重绘的透明手绘头像，角色图鉴另用同一批画像的 64×64 版本',
      '排期「34 张手绘开局头像」和「开局六人改用姓名」随这次提交写入版本库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2049',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:49：游戏辅助仅限编辑器开发，并补记选人页作品筛选',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 106deb298「仅编辑器开发时开放游戏辅助，导出包忽略辅助设置与旧档加成」，以及 20:48 未提交的 docs/PROJECT_SCHEDULE.md 整理。提交说明本身没有另附复测记录。新增的「选人页按作品筛选」仍未提交。',
    highlights: [
      '提交 106deb298：仅编辑器运行项目时提供游戏辅助，调试导出和正式导出均不开放',
      '导出包不创建辅助面板，运行时按全部关闭处理，并保留原始存档设置',
      '同一次提交把排期「一代桌面 · 游戏辅助仅限开发」写入版本库',
      '20:48 的排期把「34 张手绘开局头像」改为整套换好再启动，并写明 96×96 选人头像和 64×64 图鉴头像规格；这一改写随后随 20:51 的提交 d532eb878 入库',
      '未提交排期新增「选人页按作品筛选」：开局名册顶部新增作品分类，默认显示全部，切换时保留已选顺序，跨作品选满五人才能继续',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2034',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:34：排期新增开局六人改用姓名',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 在 20:34 的未提交更新整理。这一行排期仍未提交，排期本身没有写明已经完成或验收。同一时间，开局选角说明和角色名册也有未提交改动。',
    highlights: [
      '用户指出选人卡把六个职业当作姓名，要求改用人名。全部 34 张手绘头像换好后再启动游戏',
      '六人按原顺序取名雷铎、罗斐尔、伊芙琳、诺弥、米洛、塔岚',
      '选人卡、入队摘要、默认姓名与专属装备归属共用名册名，保留旧档自定义名、角色 ID 和职业系统，不改里程碑',
      '未提交的开局选角说明改为：选角、改名和换人页使用 34 张单独重绘的透明手绘头像，并写明初代六人已取本作默认姓名',
      '当时工作区有 26 张角色头像文件处于未提交修改状态，其中包括 20:33 新改的四名最终幻想五代角色头像',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2028',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:28：排期新增游戏辅助仅限开发与实时帧率提示',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 在 20:28 的未提交更新整理。新增的两行排期仍未提交，排期本身没有写明已经完成或验收。工作区另有相关的未提交代码和头像文件改动，也没有对应提交或验收记录。',
    highlights: [
      '游戏辅助仅限开发：按用户要求，编辑器开发时保留游戏辅助，导出后隐藏齿轮和提示，停用新局偏好和旧档中的辅助效果',
      '仅调整辅助入口和生效条件，保留原存档数据、常规游戏设置和其他功能，里程碑不变',
      '实时帧率与限帧提示：用户要求在游戏角落查看实测帧率，可设固定帧率，按当前硬件判断范围并在超出时提示',
      '沿用设定第一页和全局显示偏好，按窗口所在屏幕刷新率调整上限，区分实测与目标，持续偏离再提醒',
      '此后本地又修改了 leon、四名最终幻想三代角色和四名最终幻想四代角色的头像文件，当前共 22 张角色头像处于未提交修改状态',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2014',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:14：排期新增 34 张手绘开局头像',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 在 20:14 的未提交更新整理。这一行排期仍未提交。同一时间有 13 张角色头像文件在本地被修改，也尚未提交，没有附带验收记录。',
    highlights: [
      '用户确认以第一张纳哈特的画风逐人重绘现有 34 人，并直接换入游戏，已完成的批次先接入',
      '沿用玩家截图的角色造型、现有名册及 96×96 透明头像规格，核对选人、改名和换人预览',
      '保留套装、存档及另外 27 套的待绑定状态，不改里程碑',
      '本地未提交修改涉及 aegis、六名最终幻想初代职业角色、firion、guy、maria、glaive、nacht 和 sarah 的头像文件',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2010',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:10：扩展游戏辅助的战斗收益、金币和物魔攻击保底',
    category: 'ui',
    categoryName: '一代游戏开发进度',
    icon: '✨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 13e559693「扩展游戏辅助的战斗收益、金币和物魔攻击保底，保留旧档设置」整理。同一次提交把排期「一代桌面 · 游戏辅助扩展」写入版本库，该行写明隔离环境已验证，两页窗口均已目验。提交说明本身没有另附复测记录。',
    highlights: [
      '游戏辅助分成「战斗收益」和「保底与探索」两页；战斗经验、职业 AP、战斗金币和普通掉率可各自关闭，或选择 +50% 至 +500% 的既有七档',
      '金币保底可选关闭，或 9,999、99,999、999,999；物攻和魔攻保底可选关闭，或 999、4,999、9,999',
      '普通掉率按比例提高，最高 100%，重要道具不变；金币只补差额，调低或关闭后不扣回；物攻和魔攻仅在战斗中保底，且不降低原有属性',
      '新增档位避开旧档已用的位置，旧开关启用且高位全零时仍取原来的首档',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2008',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:08：补齐沙月排水道与风化石林向导漏报的挑战对手',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 1c94bd2c4「补齐沙月排水道与风化石林向导漏报的三种挑战对手」整理。提交没有附带复测记录。',
    highlights: [
      '沙月排水道听水人改为提示东边有食人鱼、红食人鱼、巨鳄和白鳄，挑哪一种都行',
      '风化石林拓碑匠的东边挑战提示补上进化大嘴花，原有大嘴花和九头巨蛇仍列出',
      '两处仍分别提示回沙月贫民区走南口、回古王遗都走南边',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-2000',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 20:00：装备速查显示室内店名，并登记源氏之盔的限时偷盗条件',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6ed3da2d3「装备速查显示室内店名并登记源氏之盔的限时偷盗条件」整理。提交没有附带复测记录。',
    highlights: [
      '装备速查读取 village_interiors.json，把以房屋编号登记的室内地点显示为进门时的城镇和店铺名',
      '源氏之盔（编号 2271）登记取得途径：狭缝 · 瓦达开路后调查王座残影 (752, 576)',
      '该途径写明吉尔伽美什第四战现出四臂后由盗贼手动偷盗，击败后无法再取',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1956',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:56：排期新增酆都冥案多难度实战、开局角色头像对照与游戏辅助扩展',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 在 19:56 的未提交更新整理。这三行排期仍未提交，也没有对应的完成或验收记录。',
    highlights: [
      '酆都冥案多难度实战：用户要求实跑其余难度，换多种队伍检查怪物与首领，遇到失衡直接修复',
      '分开核对普通怪初级和高级、全局剧情模式、困难试炼与星穹极难，并验证战斗、两种取证顺序、还阳与读档',
      '开局角色头像对照：玩家指出选人页的简化像素头像与网站角色图不符，待收到提供的原图或多人合集后再逐一核对；当前尚未替换头像',
      '游戏辅助扩展：延续经验档位，战斗金币、职业 AP、普通掉率可各自选档，金币保底、物攻与魔攻保底可独立调节',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1952',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:52：修复飞空艇甲板碰撞加载，补齐烬堡遗物、换队与终章前置指引',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ae4c2da45「修复飞空艇甲板碰撞加载，补齐烬堡遗物、换队与终章前置指引」整理。提交没有附带复测记录。',
    highlights: [
      '飞空艇甲板把静态表里的普通数组先转成碰撞矩形数组，再交给两侧引擎',
      '推进门牌按前置条件变化：八裂口依次为先找瓦达领图、缺符文、决战；终章空甲在领到钥匙卡前显示缺钥匙卡',
      '路线提示补上烬堡先找空甲领遗物、飞空艇换光队与船舱免费治疗，以及裂口图和符文的领取顺序',
      '密西迪亚探索目标补上先打炮台，再用雷击破核心',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1950',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:50：影乡寄生石窟接入随机岩壁与明暗',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 fa4b281c5「接入影乡寄生石窟随机岩壁与明暗，保留支图通道并绕开休整触发圈」整理。提交没有附带复测记录。',
    highlights: [
      'exploration_climate.json 把 shadow_isle_cave 加入洞窟气候名单',
      '支图保留预留通道，休整点与楼梯一样不能借道，避免途中切图或弹出休息',
      '岩壁排在支图地面和布景之后、人物和洞口之前，并沿用地面的明暗',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1946',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:46：属性控制器可按部位预览待绑定的开局套装',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 69d8248f3「按部位预览待绑定的开局套装，阻止预留装备触发配置写入」整理。提交没有附带复测记录。',
    highlights: [
      '「待绑定」分类可按套装名和部位查看 27 套预备装备的编号和基础加成，合计 135 件',
      '这些编号尚未绑定角色，也不登记到穿戴目录，因此不参与单选修改、多选和全选，也不会写入背包或存档',
      '查看时仍使用当前标签的原设置；下拉框停在只读条目时，单选或多选会提示先选择可调对象',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1945',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:45：神秘骰子、金发饰和猫耳帽的每周目限兑说明入库',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ef688ac8d「神秘骰子、金发饰和猫耳帽各自每周目限兑一次」整理。此前 19:36 记过的未提交娱乐城兑换说明随这次提交入库。提交没有附带复测记录。',
    highlights: [
      '娱乐城说明写明神秘骰子、金发饰、猫耳帽和源氏之盾每周目各限兑一次，四件独立计次，新周目全部重置',
      '兑换面板为神秘骰子、金发饰和猫耳帽分别加上每周目兑换标记',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1944',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:44：属性控制器保留休息旧标签，龙王断崖注释改为由中枢结算',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 72134ed7b「按实际休息规则保留旧标签并接入封印神殿奖励来源与撤回验证」和 185ac8ed7「同步龙王断崖首胜由中枢结算的说明」整理。这些提交没有附带复测记录。',
    highlights: [
      '帐篷和小屋可调持有量、标价和卖价；休息按地点和道具种类结算，不读取道具表的复活比例或回复量',
      '旧标签里帐篷和小屋的恢复设置仍保留，并标出「休息不生效」；同组普通药品仍按原设置生效',
      '封印神殿奖励可按试炼名搜索并单选；修改数量不会改写试炼胜利或领取记录',
      '龙王断崖注释改为：每周目首胜由中枢按胜利印记统一结算，并清除竞技场母版的金币和掉落，防止重复发放',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1941',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:41：预备 27 套开局专属装备入库',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f9c83f8ae「预备 27 套开局专属装备，保留现有 34 位选角」整理。提交没有附带复测记录。',
    highlights: [
      '此前未提交的开局选角说明随这次提交入库：选角页沿用原有 34 张像素头像，另有 27 套装备已准备好，待绑定',
      'opening_gear.json 的 pending_sets 与排期「预备 27 套专属装备」一并写入版本库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1940',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:40：开局选角说明补上待绑定的 27 套装备',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 docs/CHARACTER_APPEARANCE_SELECTION.md 在 19:40 的未提交更新整理。该说明仍未提交，也没有附带验收记录。',
    highlights: [
      '选角页沿用原有 34 张像素头像；另有 27 套装备已准备好，待用户提供角色素材后再绑定',
      '新增「待绑定的 27 套」，编号 35 至 61，每种属性侧重各准备三套，合计 135 件',
      '说明写明选角和发放只读取 sets，pending_sets 中的装备不会进入背包或存档',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1937',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:37：开局同屏手选五人入库，排期新增预备 27 套专属装备',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3af3f779c「开始游戏时同屏展示全名册，手选满五人后再改名出发」，以及 docs/PROJECT_SCHEDULE.md 的未提交新增排期整理。',
    highlights: [
      '开局改为同屏展示现有 34 位角色，手选满 5 人后再改名、核对装备并出发；此前未提交的开局选角说明随这次提交入库',
      '排期「开局全员同屏选五人」随这次提交写入版本库',
      '排期（未提交）新增预备 27 套专属装备：保留现有 34 位与原有头像，先准备另外 27 套共 135 件，等上传角色素材再绑定',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1936',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:36：属性控制器说明改为 719 条装备，娱乐城四件秘宝改为各限兑一次',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据尚未提交的 tools/attribute_controller/README.md 与 game/world/CASINO_AND_GAMBLING_SPEC.md 整理。两份说明都没有附带验收记录。',
    highlights: [
      '属性控制器说明（未提交）改为按已提交版本 8b79aefc6 核对，装备由 714 条改为 719 条，其中普通装备表由 272 件改为 277 件',
      '属性控制器说明新增封印神殿奖励：可搜索“封印神殿”或试炼名，修改数量不会改写试炼胜利或领取记录',
      '娱乐城兑换说明（未提交）写明神秘骰子、金发饰、猫耳帽和源氏之盾每周目各限兑一次，四件独立计次，新周目全部重置',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1934',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:34：魂之牢狱改为五轮全胜后由中枢统一结算奖励',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 84198d2fe「更新魂之牢狱地图说明，注明五轮全胜后由中枢统一结算」整理。提交没有附带复测记录。',
    highlights: [
      '魂之牢狱地图说明改为：房间仅在五轮全部胜出后向中枢回传通关结果',
      '回廊奖励由中枢统一处理，首领不沿用深渊模板的掉落',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1933',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:33：封印神殿四处试炼按周目发奖，章节支图修复遮挡与镜头',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 8b79aefc6、3599b49f9，以及新增的 docs/ex_rewards.md 整理。这些提交没有附带复测记录。',
    highlights: [
      '封印神殿四处试炼改为每个周目首次胜利后回到中枢时自动领取；已有本周目胜利印记的旧档进入中枢即可补领',
      '魂之牢狱给英雄之药 ×10 与缎带 ×2；龙王断崖给神龙之角与飞龙之枪；机械坟场给波动炮核心与动力护甲；虚无终焉裂隙给创世神剑与大师王冠',
      '创世神剑基础攻击为 180，每次物理出手按当前生命比例计算，满血 450、半血 270',
      '七处章节支图会在角色跨过地标时重排遮挡，前景和挡住队长的信息面板可临时淡出；镜头不再露出地图外灰底，影乡寄生石窟预留通道',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1931',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:31：酆都冥案校准难度与补给，并补记中级难度复测',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f5caf4b54「校准酆都冥案全程难度与补给，修复异常计时和用药报错」整理。此前未提交的 docs/FENGDU.md 随这次提交入库，并新增中级难度复测记录。',
    highlights: [
      '酆都说明新增中级难度复测：25 级光队两次均完成 18 战，升至 39 级，无人倒下，并在退出后重新读档核对',
      '同乘往生、先西后东的普通战为 3–6 回合，六组首领为 9、12、8、7、11、11 回合；留作引渡、先东后西的普通战为 1–6 回合，六组首领为 9、9、8、7、11、11 回合',
      '本支线的一次性明敌和援军改为跳过等级放大，避免普通怪从 30 级起再次放大属性和战利品',
      '显式计时的单体沉默和失明改为按受术者行动倒数；数字编号的库存道具不再被当成武器施法指令',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1923',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:23：游戏辅助支持七档战斗经验加成',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 5622a9969「游戏辅助支持七档战斗经验加成，兼容旧档与新游戏偏好」整理。该提交把此前未提交的「战斗经验加成」排期写入 docs/PROJECT_SCHEDULE.md。另据 tools/attribute_controller/README.md 的未提交更新，补记帐篷和小屋的可调项。',
    highlights: [
      '游戏辅助里的「战斗经验 +50%」改为「战斗经验」，可选关闭，或 +50%、+100%、+150%、+200%、+250%、+300%、+500%',
      '所选比例在地区、梦魇和难度修正后追加，只对最终经验取整一次',
      '旧档已开启的经验加成仍按 +50% 结算；一键开启保留已选档位，原先关闭时沿用 +50%',
      '排期写明已在隔离环境核对七档结算、关闭、旧档、两槽重启读回和实际窗口布局，里程碑不变',
      '属性控制器说明（未提交）新增帐篷和小屋：可调持有量、标价和卖价；旧标签里这两件的恢复设置仍保留，左栏标出「休息不生效」',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1916',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:16：开局五人选角与专属装备入库，十八图接回回复泉和扎营点',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 e6344ee93、d8724d5b1、00e7de5f4、8ba24f33b、8de55ba7d、284a196b4、55491df91，以及 docs/CHARACTER_APPEARANCE_SELECTION.md 的未提交更新整理。这些提交均未附带复测记录。',
    highlights: [
      '大陆和地图指路按当前任务、出战队伍与实际等级更新；帐篷标价改为 300，小屋标价改为 500，居民商店同步这两档报价',
      '开局五人选角与 34 套角色专属装备已提交，说明写明五人出发合计穿戴 25 件，另有 27 位等待素材',
      'AI 科技战按入场选角显示队员动作；没有独立动作的外观沿用原队员帧组',
      '十八图接回固定回复泉与扎营点：回复泉消耗一件物资后全队 HP、MP 回满并解除异常，在回复泉使用帐篷也按完整恢复结算',
      '营地和回复泉支持点击图标或文字后寻路走入，已在圈内时可再次打开休息提示；读档或返场时若已站在圈中，不自动弹窗',
      '命令是否耗尽改为按当前有效目标判断；队首倒地时可由存活同伴确认时间倒流，已触发的复活戒指回到原佩戴者的空饰品栏',
      '属性控制器说明改为按已提交版本 8ba24f33b 核对 714 条装备，其中开局专属装备 170 件，可按角色名或套装名筛选',
      '开局选角说明（未提交）改为先选满 5 人，再进入改名和核对装备；进入名册时从 0/5 开始，第 6 人不会替换已选队员',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1900',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 19:05：四季见闻与开局补给入库，源氏之盾改为每周目限兑一次',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 110c18521、71db31a87、c7d5bea7d、7fd09864e、03d8644ae、2ad78ebda、7d5676057、86a99566e、ef6b18e77、2ea6d9118，以及 docs/FENGDU.md、docs/PROJECT_SCHEDULE.md、docs/CHARACTER_APPEARANCE_SELECTION.md 的未提交更新整理。这些提交均未附带复测记录。',
    highlights: [
      '属性控制器扩展栖息地、支图和专属装备映射：目录写明怪物身份扩到 8,508 个，道具 197 条，银色法杖至盗贼手镯增加 20 件，34 套选角装备生成 170 件',
      '游荡再战跳过旧图鉴中空缺、嵌套或身份错配的原模板',
      '七处章节支图加入现场见闻和挑战返程指引，现场人物为听水人、拓碑匠、听潮哨、校镜师、寻亲登记员、听晶师和校炮员',
      '确认建队时发放五人基础魔法 cure、esuna、fire、hail；新局标记只对自由人放宽这四门课，旧档缺标记时不扩大职业权限',
      '五条人间四季见闻及互动玩法已提交，docs/WAYSIDE_SEASONS.md 随提交入库；文档中的隔离验证仍未覆盖完整主线和画面人工验收',
      '提交接通七处支图和十七场选战，装备表新增银色法杖至盗贼手镯共 20 件；地下药商出售英雄之药，标价 8000',
      '轻甲突击若先查询戒指状态，会撤销已卸指环留下的开场护盾，保留法术护盾和公主指环的濒死判定',
      '仅在确认新局时授予恢复药、以太、不死鸟之尾、解毒药、眼药各 5 个，帐篷 3 顶，以及基础 500 G 加额外 1000 G；读档不重复发放',
      '酆都说明（未提交）改为每组只结算一种补给：花膏每次掉两份，公墓 3F 和纸钱坊会掉落忘川露；并写明夺光、封口纸的失明和沉默持续三次行动，18 战基础经验合计 2345',
      '排期（未提交）新增战斗经验加成：可关闭，或选择 +50%、+100%、+150%、+200%、+250%、+300%、+500%；旧档已开启的保留 +50%',
      '开局选角说明（未提交）补上头像对照来源，写明网络图片仅供外观核对，未替换游戏资源',
      '金牙柜台的源氏之盾改为每周目限兑一次，存读档保留兑换记录；继承或其他途径获得的盾不占兑换次数',
      '排期（未提交）新增开局全员同屏选五人：同屏展示现有 34 位，初始不预选，由玩家选满 5 位不同角色',
      '章节支图入口与归程落点已调整，提交说明为避开章节休息点、云台边墙和旧酒馆门框',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1846',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 18:51：章节支图接通母图往返，并接入十七场自选战与王座残影第四战',
    category: 'maps',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 dedf5bc0d、971eac20b、3160307c8、3e6bd0956，以及 docs/WAYSIDE_SEASONS.md、docs/CHARACTER_APPEARANCE_SELECTION.md、docs/FENGDU.md 的未提交更新整理。这些提交均未附带复测记录。',
    highlights: [
      '七处章节支图新增地表、地标与可通行碰撞边界：沙月排水道、风化石林、影乡寄生石窟、半面镜殿、双界交界原野、原初祭坛、魔炮阵线',
      '七处支图接入十七场自选战。再战首领按独立编号展示；支图选战只负责出战，奖励、图鉴和返图交给普通胜利流程',
      '狭缝王座残影加入城堡第四战：吉尔伽美什生命降到约 55% 现出四臂后，盗贼手动偷盗可一次性取得源氏之盔；击败后残影永久消失',
      '18:47 提交接通七处支图与母图往返：母图追加支图入口，南门回母图且不查剧情旗；开放门槛沿用各章原节拍，支图与母图共用地区等级。章节目录文档已随该提交入库',
      '人间四季见闻文档把滑车钉子由铜钉改为铁钉，并补上 2026-12-26 的隔离验证记录；未跑完整主线，也未做画面人工验收',
      '开局选角说明改为现有 34 位各有一套五件专属装备，另有 27 位等待素材；旧档不补发。该文档尚未提交',
      '酆都说明（未提交）改为每组只在队首结算一次补给：圣水基础掉率 45%，花膏和忘川露为 100%，召唤物没有额外奖励，并新增战斗准备说明',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1836',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 18:36：图鉴改用中文稀有度，并登记武器施法规则与开局选将排期',
    category: 'equipment',
    categoryName: '一代游戏开发进度',
    icon: '⚔️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 d6c8317b2、d779fa274，以及 docs/WAYSIDE_SEASONS.md、docs/FENGDU.md、docs/PROJECT_SCHEDULE.md 的未提交更新整理。这些提交均未附带复测记录。',
    highlights: [
      '图鉴展示和检索共用中文稀有度：普通、稀有、史诗、传说；原始稀有度保留，英文检索仍可用。八域装备和道具可按卡片上的「候选藏品」检索',
      '新增雷神之锤、明光斧的装备施法规则：分别对一名敌人施放震雷或神圣强光，占用本次行动，不消耗武器或 MP。大地之锤在普通攻击造成实际正伤后，有 25% 概率追加威力 180 的全体地震',
      '武器施法规则只从当前行动者主手取得资格。该提交只新增规则文件，战斗接入和三件装备数据仍在本地修改，尚未提交',
      '未提交文档人间四季见闻写出五处故事及两种收尾：听风棚《风里没有口哨》、斜舱坪《小车，请靠岸》、种灯坡《等风借一盏灯》、秤心铺《多出半两的糖》、拓叶庭《把秋天印给春天》。五地不改主线节拍，不消耗背包物品或金币',
      '酆都说明把进入条件改写为：在「第19–20章：光队·骑士的复职」完成「古王遗都」节点后，从大陆进入旧王墓道。节点编号仍为 ch08_ruined_kingdom',
      '排期新增开局选将与专属装备：先接已有 34 位角色，选人后每人穿一套五件专属装备，并列出素材缺口等用户补齐。旧档不补发。目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1826',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 18:33：沙月驼队增设普通刀剑摊，并登记复活戒指、盗贼手镯与两件道具规则',
    category: 'npc',
    categoryName: '一代游戏开发进度',
    icon: '🗡️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3058ee7dd、88f5ff9f8、ec8f96756、3326e916d，以及 docs/PROJECT_SCHEDULE.md、docs/CHAPTER_SCENE_DOC_COVERAGE_2026-10-30.md 未提交的更新整理。这些提交均未附带复测记录。',
    highlights: [
      '沙月护具铺新增驼队刀匠，出售刺客小刀（1,600 G）、破刃剑（1,400 G）和空气匕首（900 G）；提交说明写明保留赌场与封印限定',
      '静态表检查会追踪跨表子字典别名；图片路径模板出错后，仍继续检查其他模板和普通缺图，并补充了回归用例',
      '排期新增剩余 49 条补齐与整轮复测，以及人间四季见闻：听风棚、斜舱坪、种灯坡、秤心铺、拓叶庭。两项都还没有对应提交',
      '新增复活戒指与盗贼手镯的判定规则：复活戒指只消耗本人佩戴的那一枚，并按最大生命的 25% 恢复，至少 1 点；盗贼手镯只加成手动偷盗的道具判定，倍率 2，稀有结果为高级恢复药',
      '登记睡袋与英雄之药：睡袋仅限大地图，为当前全队存活同伴各恢复 50 HP，标价 100；英雄之药仅炼金术士本人可在战斗中使用，战斗等级提升 10 级，本场最多提升 50 级，标价 8,000',
      '章节目录文档（未提交）把原先待核实的 7 个独立地点改记为可选支图，并写明目录注册、宿主门禁、布景、交互和主动挑战需分项验收',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1806',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 18:06：第 29 批回归整轮通过，正式全量 4/100，第 30 批已开始',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '✅',
    tagType: 'success',
    description: '依据 codex/world-20261215 本地提交 2db9f5ffe 整理。本次只有回归记录，没有游戏内容改动。',
    highlights: [
      '第 29 批主线 50 步、专项 168 项均首次通过，包含上一批战败的 combined',
      '正式全量由 3/100 增至 4/100，独立新档通关仍为 0/100',
      '原队列已自动进入第 30 批',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1729',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 17:29：开发会话改为每分钟检查唤醒，进度仍每 5 分钟汇报',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⏱️',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 57f1191ef 与 docs/PROJECT_SCHEDULE.md 未提交的排期整理。本次只有开发流程记录，没有游戏内容改动。',
    highlights: [
      '每分钟检查一次 33 个原会话，每 5 分钟集中汇报一次',
      '执行中、监听中或排队中的工作不重派，停止或暂停指示优先',
      '会话状态与实际开发、回归结果分开汇报',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1714',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 17:14：属性控制器接入酆都怪物与道具固定伤害，公墓四层接入随机岩壁',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🎛️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 f0d6f2cf7、5ff1f2148 与 tools/attribute_controller/README.md 整理。两个提交均未附带运行结果。',
    highlights: [
      '属性控制器可选怪物身份由 237 个增至 264 个，新增 27 个酆都身份，可按普通怪物、首领和援军筛选',
      '可选道具由 192 条增至 195 条，装备由 505 条增至 524 条',
      '圣水、净墓圣水、火遁卷轴和水遁卷轴可调固定伤害，两种圣水仍只对不死系生效',
      '公墓四层冷苔石窟每次进入时随机生成岩壁和明暗',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1709',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 17:09：酆都冥案已提交，王宫至古王遗都新增十一件装备，百宝箱与迷雾林修正',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏮',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 4e2f47479、a0beab61e、362a32af0、e225f50cd、83abe1de8，codex/world-20261215 本地提交 8c67140b5、6786a0cc1，以及 docs/PROJECT_SCHEDULE.md 未提交的排期整理。五个游戏改动提交均未附带复测记录。',
    highlights: [
      '酆都冥案的代码、数据和说明文档已提交：20 张本地地图、18 组明敌，其中 6 组为首领战',
      '晨辉王宫、海角镇、沙月和古王遗都的商店共新增 11 件常规装备，王宫宽刃剑改为可购买',
      '百宝箱标明道具用途、交易限制、藏品状态和装备来源，隐藏地点的说明在取得后才展开',
      '修复迷雾林右侧林障的数组赋值失败',
      '章节地图目录已提交，7 个独立地点仍待核实',
      '第 29 批回归仍在运行，17:00 的记录为正式全量 3/100、独立通关 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1659',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:59：艾诺次元斩、游荡首领、赌场兑换与剧情衔接修正，梦境篇「时间倒流」隔离已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔧',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 21b91fd0b、08c4a3595、5a17bf122、530ebb1ce、0d8fd5382，以及 docs/CHAPTER_SCENE_DOC_COVERAGE_2026-10-30.md 未提交的更新整理。',
    highlights: [
      '艾诺的次元斩不再消耗「天机·逆算核心」的闪避次数',
      '太阳之影和护卫、炮台等随战单位不再进入游荡首领的再战名单',
      '赌场兑换按正式货架核对编号和价格：源氏之盾 80,000 筹码，圣灵药 120 筹码；缎带不提供兑换',
      '同一张地图的下一段剧情会在收束对白后接着播放开场，衔接期间不能连续推进',
      '梦境篇隔离「时间倒流」并修正按钮排版，补充图形窗口检查；手柄实机、发行包和完整主线仍未验收',
      '章节目录复核（未提交）：主线为 13 大章 46 拍，7 个独立地点待核实',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1655',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:55：居民回访对白随主线更新，酆都冥案说明写成，梦境篇完成「时间倒流」复测',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏮',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9c23d7646，以及本地未提交的 docs/FENGDU.md 与 docs/DREAM_CHAPTER.md 整理。',
    highlights: [
      '宁静村村长、晨辉王宫及沿途居民会在对应主线节点后换用新的回访对白，提交没有附带复测记录',
      '酆都冥案说明写成（未提交）：完成第 8 章「遗都」节点后从旧王墓道进入，共 20 张本地地图、18 组明敌，其中 6 组首领战，有两种结局',
      '酆都的代码和数据仍未提交，也没有验证记录，以后可能调整',
      '梦境篇「时间倒流」专项复测（未提交）：修复后梦战双方都不能使用；检查 654 条招式记录，去重后 199 招各执行一次施放和一次克隆',
      '梦境篇未遍历全部职业和装备组合，也未做手柄实机、发行包或完整主线验收',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1649',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:49：属性控制器补齐剧情与试炼怪物，修复轻甲突击残留与太阳之影重复对白',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛠️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 a89e9d442、ddf65228a、834065740、5e4637e8a，以及 docs/PROJECT_SCHEDULE.md 与 docs/DREAM_CHAPTER.md 未提交的更新整理。',
    highlights: [
      '属性控制器可选怪物身份由 197 个增至 237 个，加入太阳之影、次元城守卫、白契案首领和 EX 试炼；装备 505 条，魔法 28 个，新增身份需要同版游戏才能生效',
      '修复轻甲突击换戴源氏护手后减伤、护盾和闪避残留',
      '修复终章太阳之影入战时重复播放已读的开场对白',
      '数据检查工具可展开图片路径模板，并检查跨表引用的字段，没有改动游戏内容',
      '梦境篇说明补充：梦中队员和织梦者都不能使用「时间倒流」，醒来后仍可在原战斗中使用（未提交）',
      '排期新增全流程内容查缺与分项补修：从序章核对至结局，目前没有对应提交或缺口清单',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1641',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:41：第 28 批专项终战复验通过，第 29 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 97ad3c5d0 与 docs/CODEX_2026-12-26.md 整理。',
    highlights: [
      '用第 48 步存档副本复验：后排改用土遁、前排继续破甲，第 6 回合击败混沌言昭',
      '重复掉落折叠、END、五人相册、第 30 槽覆写及新进程读档全部通过；只计两项复验，第 28 批原成绩仍为主线 50/50、专项 17/168',
      '第 29 批已启动，218 项用例只有专项 combined 换用新打法，原断言和通过标记保留',
      '正式全量回归仍为 3/100，独立通关仍为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1633',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:33：排期新增「人间墓地与酆都冥案」，尚无提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🪦',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 本地未提交的新增排期整理。',
    highlights: [
      '计划从人间墓地扩展到酆都、枉死城、阎罗殿等深层场景，加入交互、怪物、首领、装备与道具',
      '旧王墓道计划接六层公墓与十四处阴间地图，含分路取证、地狱与还阳',
      '保留原守夜枭、亡灵之城及地狱篇的挑战规则，不改里程碑；目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1629',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 16:29：第 28 批主线 50/50 通过，专项终战失利后正在复验',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 c2bc0aacf、docs/CODEX_2026-12-26.md，以及 docs/PROJECT_SCHEDULE.md 未提交的新增排期整理。',
    highlights: [
      '第 28 批主线首次通过 50/50：终战、END、第 30 槽写盘与冷读均通过',
      '专项测试通过 17/168，第 18 项的重复掉落折叠已通过，随后混沌言昭战团灭，没有产生专项结局和写盘凭证',
      '用第 48 步存档副本调整打法，首测仍战败；第二次改为后排在终段优先使用土遁，16:26 已进入队列，记录时尚无结果',
      '复验和各项校验全部通过后才会接续第 29 批；正式全量回归仍为 3/100，独立通关仍为 0/100',
      '排期新增多会话接续：33 个原会话按原分工推进，每 5 分钟集中汇报一次，回归仍由原队列独占执行',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1553',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 15:53：第 27 批主线 50/50 首次通过，专项测试因雾天时机中止，第 28 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🌫️',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 593954da1 与 docs/CODEX_2026-12-26.md 整理。',
    highlights: [
      '第 27 批主线 50/50 首次通过：击败混沌言昭并到达 END，第 30 槽写盘后由新进程读档成功',
      '专项测试通过 5/168，第 6 项要求立即出现近敌提示，但当时正在起雾，而游戏在雾中会隐藏敌人；本批不计正式全量或独立通关',
      '只修正了两个专项共用测试段的时机：先确认雾中不提示，等雾散后再执行全部原断言；雾天档和晴天档的四项隔离验证均通过，游戏代码未改',
      '第 28 批已从新档启动，218 项用例只替换上述两项；正式全量回归仍为 3/100，独立通关仍为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1522',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 15:22：第 26 批因海角镇退出告警中止，第 27 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🐟',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 eaccc3664 与 docs/CODEX_2026-12-26.md 整理。',
    highlights: [
      '第 26 批主线 8/50，第 9 步海角镇鱼店采购和写盘成功，但退出时出现 ObjectDB 告警；退出码虽为 0，仍不计通过',
      '用第 8 步存档的隔离副本复验同一步骤，采购和写盘正常，退出未见告警',
      '告警根因尚未确定，没有改动游戏或放宽判定',
      '第 27 批已从新档启动，版本清单和 218 项用例与第 26 批一致；正式全量回归仍为 3/100，独立通关仍为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1512',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 15:12：第 25 批终战失利，改用破甲打法复验通过，第 26 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🛡️',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 23d11485a 与 docs/CODEX_2026-12-26.md 整理。',
    highlights: [
      '第 25 批通过主线 48 步，第 49 步混沌言昭战团灭，原始败局保留，不计入整轮',
      '用第 48 步存档的隔离副本复验：三名前排战士连续使用破甲击，后排保留吟游诗人和舞者，击败混沌言昭并到达 END',
      '复验在第 30 槽写盘后由新进程读回世界地图，前 29 槽和难度不变，仅作复验',
      '第 26 批已从新档启动，第 49 步改用破甲打法，判定与存档来源不变；正式全量回归仍为 3/100，独立通关仍为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1442',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 14:42：第 24 批终战失利后复验通过，第 25 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔁',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 83140c655 与 docs/CODEX_2026-12-26.md 整理。',
    highlights: [
      '第 24 批通过主线 48 步，第 49 步混沌言昭战败，原始败局保留，不计入通过',
      '用第 48 步存档的隔离副本，沿用第 23 批复验通过的打法，击败混沌言昭并到达 END；第 30 槽写盘后由新进程读回世界地图，仅作复验',
      '第 25 批已从新档启动，第 49 步改用这套打法，判定、存档来源与其余步骤不变',
      '正式全量回归仍为 3/100，独立通关仍为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1420',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 14:20：封印神殿 EX 四处试炼均已提交，新增艾诺、欧米茄 Mk.II 与五轮连战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏛️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 6ecc721d3、c23d9fc52、6accb1a75、65992eb2c 与 docs/ex_enuo.md 整理。',
    highlights: [
      '封印神殿 EX 在本周目取得通关星标后开放，可从缄印城地窖、飞空艇或世界风物志进入；集齐另外三处试炼的印记才能挑战艾诺',
      '虚无终焉裂隙：艾诺共三个形态，第二形态须在 60 秒内击破四颗灵球，全破后合为一颗四色巨球进入第三形态',
      '机械坟场：升起栈桥后挑战欧米茄 Mk.II，它永久反射、弱雷，干扰脉冲使非瞬发法术咏唱时间增加 30%',
      '魂之牢狱：双头龙、灾厄巨兽、亡者导师、奇美拉王、阿尔卡罗五轮连战，体力和魔力逐轮继承，不能逃跑或使用帐篷、小屋',
      '这三处试炼的原定装备与道具奖励尚未接入正式物品，暂不发放；提交没有附带复测记录，联测结果尚待确认',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1412',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 14:12：探索换图加载调整已提交，针对退出残留',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔧',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 eb3dc8229 整理。',
    highlights: [
      '探索地图换图时，等加载完成画面停留结束后再取回场景，用来避开 Godot 4.6.3 线程收尾时的退出残留',
      '保留异步加载，完成画面的停留时间仍为 0.12 秒',
      '对应排期中的「异步换图退出复核」；提交没有附带复测记录，ObjectDB 退出警告是否已消除尚待确认',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1406',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 14:06：「时间倒流」、EX 龙王断崖与 AI 科技战奖励已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⏪',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 c28ad9d8c、a4b8dd4b8、6c5d73a65，以及本地工作区未提交的 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '五阶时空魔法「时间倒流」已提交：普通战斗中施放后从第一回合重开，并清空全员命令限制，基础费用 1 MP',
      '教材在海沟 B4「深渊祭坛」东南角的宝箱中；剧情战、首领、限额宝箱战和专用试炼不能使用',
      '封印神殿 EX 龙王断崖已提交：登顶开箱迎战新·神龙，珊瑚戒指可吸收开场的「千亿大海啸」，东侧龙灯可借戴',
      '两件 EX 战利品尚无实装道具，暂不发放；试炼共用流程脚本和中枢改动仍未提交',
      'AI 科技战奖励已提交：BP、首胜称号、连胜赠礼、三枚芯片与「天机·逆算核心」，规则与此前文档一致',
      '以上三项提交都没有记录复测结果',
      '排期新增艾诺四球合体：第二形态四颗灵球全部击破后合为一颗大灵球，目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1402',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 14:02：白契案双首领战已提交，AI 科技战奖励写入说明文档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚔️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 27ac39aa8，以及本地工作区未提交的 docs/AI_TECH_DUEL.md 整理。',
    highlights: [
      '白契案双首领战已提交：先战闻铎、后战晏衡，两战均胜才能继续解契，保留两种结局',
      '已结案的旧档可以直接回访，也可以按顺序追忆两战，不能改判',
      '隔离验证：五次无窗口运行共 679 项、960×810 窗口共 186 项检查通过',
      '验证使用预置进度和 20 级队伍，未从序章通关，难度平衡仍需按正常养成进度体验',
      'AI 科技战奖励写入说明文档（未提交）：BP 与首胜称号、三枚芯片、「天机·逆算核心」和两份连胜赠礼，尚无复测记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1351',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:51：《第九声》改为首周目逐只开放，五处见闻与次元城已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔔',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 7ef4ba9c7、9d2acc09a、1d537d677，以及本地工作区未提交的 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '精灵支线《第九声》改为首周目开放：八只精灵各对应一个主线任务和一个等级，从微风 2 级到锻造 32 级',
      '当前队长达到等级才能邀请精灵同行，附身、释放和召唤也按角色自身等级限制',
      '排期记录写明，隔离档验证八处获取、差一级拦截和重启读回通过',
      '五处人间见闻已提交：西风围场、芦影汀、补翼棚、平底船坞、存色室，每处两种结局，已做无窗口专项验证',
      '五处见闻未从序章自然打到，未验收窗口画面和发行包',
      '次元城双十二挑战已提交：十二时辰 150 级起，十二生肖 160 级起且仅白昼开放；生肖图待美术验收，尚无复测记录',
      '排期新增异步换图退出复核：查找消除 ObjectDB 退出警告的方法，目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1345',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:45：第 23 批终战复验通过，万象环线三处猎场已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏹',
    tagType: 'info',
    description: '依据 codex/world-20261215 本地提交 ab3901658、antigravity/starlight-academy-20261215 本地提交 9463947a7，以及本地工作区未提交的 docs/WAYSIDE_JOURNEYS.md 和 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '第 23 批终战复验通过：隔离副本中第二次尝试击败混沌言昭，走完 END，第 30 槽写盘后由新进程读回；不计入正式整轮',
      '第 24 批已从第 22 步恢复，接续时正式全量为 3/100，独立新档为 0/100',
      '万象环线三处猎场已提交：月潮浅庭、霜星遗台、熔霞炉岸共十四种可选挑战',
      '猎场已做隔离专项测试，不计作新档通关或自然成长平衡验收，三幅新全景图仍待美术复核',
      '五处人间见闻新增说明文档（未提交）：西风围场、芦影汀、补翼棚、平底船坞、存色室，每处两种收尾，尚无复测记录',
      '排期新增 AI 科技战奖励：计划加入 BP、连胜与首胜奖励、三枚芯片和「天机·逆算核心」，目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1337',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:37：梦境篇已提交，排期新增「时间倒流」',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🌙',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 af25c7266，以及本地工作区未提交的 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '梦境篇已提交：普通遇敌随机入梦，五人逐层救援，最后合战千面织梦者',
      '梦境篇只在隔离副本中以无窗口方式验证，未做图形窗口观感、手柄实机、发行包或完整主线验收',
      '排期新增「时间倒流」：计划按原五阶时空魔法接入普通战斗，施放后重开本场，并清除全员的命令限制，沿用 1 MP 费用',
      '「时间倒流」由 Codex 认领，正在开发，目前没有对应提交或验收记录',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1331',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:31：梦境篇补充隔离验证记录，次元城与封印神殿 EX 新增说明文档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🕰️',
    tagType: 'info',
    description: '依据本地工作区未提交的 docs/DREAM_CHAPTER.md、docs/CHRONO_CITY.md、docs/ex_enuo.md 和 docs/PROJECT_SCHEDULE.md 整理，各项都还没有对应提交。',
    highlights: [
      '梦境篇：两份隔离副本各通过同一组 851 项断言；未做图形窗口观感、手柄实机、发行包或完整主线验收',
      '次元城双十二挑战：十二时辰 150 级起昼夜可遇，十二生肖 160 级起仅白昼开放，集齐两区 24 枚印记后回站找司刻',
      '次元城守卫接触后敌方先手，战中不可逃跑；预警时退离阵盘可以避战',
      '封印神殿 EX：通关后开放，北门须先取得魂之牢狱、龙王断崖、机械坟场三枚印记',
      '封印神殿 EX 的最终奖励没有对应的正式物品编号，暂不发放，只保留胜利印记',
      '次元城和封印神殿 EX 的文档都没有记录复测结果',
      '排期新增五处人间见闻（尚无对应提交）：西风围场、芦影汀、补翼棚、平底船坞、存色室',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1326',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:26：四处小镇支线已提交，精灵招式纳入命令限制',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '☂️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 fe3896ed4、13524e208 及 docs/WAYSIDE_STORIES.md 整理。',
    highlights: [
      '我方命令限制新增「精灵」类别（已提交）：精灵战技和石板召唤共用，按行动角色本人记录；来客应声不占用命令',
      '命令限制的这次提交没有附验收记录',
      '四处小镇支线已提交：补伞院分伞、影偶台走灯、涌泉坳推石、轮休室取筹，每处两种结局',
      '四处支线文档记录两次无窗口运行无报错或警告；未覆盖从序章自然推进、窗口画面和发行包',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1319',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:19：AI 科技战已提交，白契案双战说明与两项排期更新',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🤖',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9fc0e2ebc，以及本地工作区未提交的 docs/SURGATE_VOICE_CASE.md、docs/WILDWAY_HUNTS.md 和 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      'AI 科技战已提交：二周目起在深渊竞技场大厅进入，每名出战角色须达到 150 级且等级为偶数；文档没有记录复测结果',
      '白契案双战说明更新（未提交）：先战闻铎、后战晏衡，迎战后不能逃跑；已结案旧档可直接回访，也可追忆应战，不能改判',
      '万象环线三处猎场写明入场条件（未提交）：队列前五位出战成员均须达到该地区等级下限，后备不计',
      '排期新增四处小镇支线（尚无对应提交）：补伞院、影偶台、涌泉坳、轮休室',
      '排期调整《第九声》（尚无对应提交）：计划改为首周目随主线分阶段遇到八只精灵，每只等级不同；已提交的版本仍是通关后开放',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1310',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:10：通关后精灵支线《第九声》与战斗命令限制已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔔',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 ce810721d、35bab6910，以及本地工作区未提交的 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '精灵支线《第九声》在通关后开放，旧通关档可直接探索；八只精灵分布在大陆随机战、城市、山洞和鸣响的宝箱',
      '精灵会附在出战队员身上，可手动释放；待机精灵可用于召唤扎甘、梅盖拉、尤利西斯三种石板',
      '集齐八只精灵后有两种结局选择，回访对白不同',
      '「设定 → 战斗反馈」新增我方命令限制，默认关闭；开启后从第二回合起，每名队员用过的命令类别在本场禁用',
      '命令用尽时，从当前合法的攻击和防御中随机放开一项；战斗结束后重置',
      '以上两项提交都没有附复测或验收结果',
      '排期新增（尚无对应提交）：先解决第 23 批混沌言昭战败，暂停第 24 批；次元城双十二挑战，150 级起遭遇十二时辰，160 级起白天遭遇十二生肖',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1307',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 13:07：三地支线已提交，Windows 合包流程与猎场说明更新',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏺',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 4e71f4890、0815b6605、22adb3953，以及本地工作区未提交的 docs/WILDWAY_HUNTS.md 和 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '三地支线已提交：冰川外沿通雪尺坪（勘测），灰山镇通灰釉窑（控火），无旗岛通潮田（分水），共六名居民，每处两种收尾',
      '三地支线的无窗口专项已通过；未从序章自然推进，未做窗口画面或发行包验收',
      'Windows 游戏与属性控制器的合包流程和 x64 导出预设已提交；测试构建未签名，没有附 Windows 实机验收结果',
      '《雪夜回邮》修复 ⌘X、Ctrl+X 等组合键误关信页或邮箱',
      '万象环线三处猎场新增说明文档（未提交）：月潮浅庭、霜星遗台、熔霞炉岸，可先观察魔物，再决定是否挑战',
      '排期新增封印神殿 EX 四处试炼和白契案双 Boss（尚无对应提交）',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1254',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:54：终章太阳之影已提交，梦境篇新增说明文档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🌘',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 3d8849eaf，以及本地工作区未提交的 docs/DREAM_CHAPTER.md 和 docs/PROJECT_SCHEDULE.md 整理。含一代结局剧透。',
    highlights: [
      '太阳之影已提交：混沌言昭死后自动开战，胜负都无法杀死太阳；四人战死，索尔逃脱，随后救出双子并播放尾声',
      '交接报告的结局与二代时间轴改写随同提交；提交说明没有附验收记录',
      '梦境篇：显示第 6 章起，五人都达到 60 级后，每次普通明怪或暗雷进战有 20% 的机会入梦；梦中不消耗现实道具和魔力，可以暂离',
      '梦境篇：五人依次从 30 层下到 1 层，先打倒一名随机同伴才能救出另一名；第五次救援后，五人共同对战千面织梦者',
      '梦境篇尚未提交，文档列出了复测步骤，没有记录复测结果',
      '排期新增万象环线三处猎场（尚无对应提交）：盘根岩室、回声水窟、极光台各接一条可选支路，原地观察，确认后挑战',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' },
      { label: '二代预告', path: '/vble/v2', icon: '🚀' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1238',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:38：AI 科技战新增说明文档，战斗命令限制规则已明确',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🤖',
    tagType: 'info',
    description: '依据本地工作区未提交的 docs/AI_TECH_DUEL.md 和 docs/PROJECT_SCHEDULE.md 整理，三项均尚无对应提交。',
    highlights: [
      'AI 科技战：二周目起在深渊竞技场大厅进入，先选起手，看到战车锁定的招式后再变招；战后不发战利品，不改主线进度',
      'AI 科技战文档列出了复测步骤，没有记录复测结果',
      '我方战斗命令限制：开关默认关闭；从第二回合起，各队员已使用的命令类别在本场禁用，没有可用命令时随机放行一项',
      '排期新增双城换图退出排查：复核正城与逆城连续换图后的 ObjectDB 警告，目前没有结论',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1236',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:36：排期新增梦境篇、三地支线、Windows 游戏与控制器合包',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🗺️',
    tagType: 'info',
    description: '依据本地工作区未提交的 docs/PROJECT_SCHEDULE.md 新增排期整理，三项均在开发中，尚无对应提交或验收记录。',
    highlights: [
      '梦境篇：显示第 6 章起，五人都达到 60 级后，普通遇敌会随机入梦；从 30 层下到最难的 1 层，并有五人合战 Boss',
      '三地支线：冰川外沿通雪尺坪、灰山镇通灰釉窑、无旗岛通潮田，玩法分别为勘测、控火和分水，沿用原剧情门槛',
      'Windows 合包：计划把 Windows x64 游戏与属性控制器一起交付，导出模板须获批准后再下载',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1224',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:24：《谁替我应了声》已提交，交接报告改写一代结局',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '⚖️',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 619d19c07 及其附带的 docs/SURGATE_VOICE_CASE.md，以及未提交的 docs/PROJECT_SCHEDULE.md 和一代到二代交接报告整理。',
    highlights: [
      '《谁替我应了声》：完成火将事件后，在萨给特城从八旬城务进入「白契案」，结案有两种处置，之后可以回访',
      '隔离副本验证：无窗口 241 项、窗口 134 项检查通过；从预置火将事件的档开始，未从序章自然推进，也未验收发行包',
      '排期新增我方战斗命令限制：设置页独立开关，从第二回合起按条件禁用命令，具体条件待明确，在开发中，尚无对应提交',
      '排期新增 AI 科技战：二周目起可挑战，每名出战角色均须至少 150 级且等级为偶数，后备不计，在开发中，尚无对应提交',
      '交接报告按「太阳之影」改写一代结局，并调整二代开幕与时间轴，尚未提交；二代预告页已同步，含结局剧透',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1217',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:17：《雪夜回邮》已提交，排期新增《第九声》与太阳之影',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '📮',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 9911ce04d，以及本地工作区未提交的 docs/SURGATE_VOICE_CASE.md 和 docs/PROJECT_SCHEDULE.md 整理。',
    highlights: [
      '《雪夜回邮》：从失物夜邮的红邮箱进入，驾驶灯甲打两场战斗，护送三副担架过雪铃桥；战间选择会影响第二战和回信',
      '《谁替我应了声》已有说明文档，尚未提交：在萨给特城查验三件物证、当庭对质、按顺序解契，再从两种处置中选一种结案',
      '两份文档都列出了复测步骤，没有记录复测结果',
      '排期新增精灵支线《第九声》，沿用通关后开放的条件和四元素八只名册，精灵须玩家自行获取，在开发中',
      '排期新增太阳之影：在一代终章的混沌言昭战后加入影战并调整结局，在开发中，尚无对应提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1206',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 12:06：《灯鱼归队》、正城与逆城、Windows 属性控制器已提交',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🔔',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 be113444f、68e92d085、90dedb599 及其附带文档，以及 docs/PROJECT_SCHEDULE.md 未提交的新增排期整理。',
    highlights: [
      '《灯鱼归队》：在浮铃集市收集两条线索，到棱泉小院取布信再送回；专项验证在隔离副本中进行，未从序章自然通关或验收发行包',
      '正城与逆城：从大陆五处空地随机选一处出现，两城各有一条剧情，不分先后；逆城剧情要求当前队长达到 120 级',
      'Windows 属性控制器：独立配置标签最多 9 个，切换前备份存档；已用隔离档核验，Windows 实机待验',
      '修正 world_sparkles.gd 等处的动态表常量，提交说明称其会阻塞启动和进入世界地图',
      '排期新增架空支线《谁替我应了声》，地点为萨给特城，在开发中，尚无对应提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1157',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 11:57：卡文渡支线《空船也点灯》已提交，排期调整两条架空支线',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏮',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 本地提交 50b89187f、docs/CARWEN_LANTERN.md，以及未提交的 docs/PROJECT_SCHEDULE.md 整理。同步时该提交尚未推送到远端。',
    highlights: [
      '《空船也点灯》：重开航路后在卡文渡接取，查渡簿、辨岸灯、排船单，夜学渡与巡诊渡二选一，首航后可回访',
      '该支线的专项测试在隔离副本中无窗口通过；未做从序章自然通关、窗口目视或发行包验收',
      '《庚子·一针一线》改为完全架空的《灯鱼归队》，地点换成浮铃集市与棱泉小院，在开发中，尚无对应提交',
      '排期新增架空支线《雪夜回邮》，在开发中，尚无对应提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1147',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 11:47：排期新增正城与逆城，《庚子·一针一线》补充说明文档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🏙️',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 未提交的新增排期与新增的 docs/GENGZI_MEMORY.md 整理。两项均在开发中，尚无对应提交或验收记录。',
    highlights: [
      '正城与逆城：新增正城、上下颠倒的逆城、双城剧情与 NPC，在大陆可变位置出现',
      '仅触发逆城剧情时要求等级 ≥120；双城使用独立场景、数据和交互，沿用原存档',
      '《庚子·一针一线》（11:57 已改为《灯鱼归队》）：完成「忆纱」事件后，从记忆回廊沿十字路向东进入，共前门街口与南城井院两张图',
      '该支线进度按本周目保存，不改变主线、职业、经验或货币；文档列出复测步骤，未记录复测结果',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1139',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 11:39：山洞随机岩壁、轻甲突击与队伍菜单修复，排期新增两条支线',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🪨',
    tagType: 'info',
    description: '依据 antigravity/starlight-academy-20261215 的 4 条本地提交（d587a9209 至 1939e88e5）与 docs/PROJECT_SCHEDULE.md 未提交的新增排期整理。同步时提交尚未推送到远端，提交说明未附验收记录。',
    highlights: [
      '山洞每次入图独立生成岩壁和明暗，保留原有通路，结果不写入存档',
      '启用轻甲突击后，受击结算按当前防具重算属性，卸装撤销该件装备的开场效果',
      '修通队伍菜单的勇者挑战入口与轻甲突击开关，并修复公会模块的静态星尘方法调用',
      '排期新增支线《庚子·一针一线》（11:57 已改为《灯鱼归队》）与《空船也点灯》，登记时均无对应提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1130',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 11:30：排期新增 Windows 属性控制器（开发中）',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🗓️',
    tagType: 'info',
    description: '依据 docs/PROJECT_SCHEDULE.md 本地未提交的新增排期整理，由 Codex 认领。目前尚无对应提交或验收记录。',
    highlights: [
      '需求：独立手动启动，持久化多个标签，按单个、指定多个或全体目标配置多项属性，切换即映射',
      '要求保留备份，并用隔离档验证',
      '范围：tools/attribute_controller、属性配置与运行桥接，最小接入队伍投影、怪物和物品读取',
      '避开命中、防御公式和山洞场景，不改排期节点',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-1118',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 11:18：第 23 批终战四次复验均战败，第 24 批启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 de58af394 与 docs/CODEX_2026-12-26.md 整理。该提交仅改文档，无游戏代码变更。正式全量回归仍为 3/100，独立新档仍为 0/100。',
    highlights: [
      '11:08 首次定时接续，从第 23 批第 48 步同一战前档复验混沌言昭',
      '分别尝试末段集中进攻、转职站前排、调整复活分工和全员忍术，四次都战败，不计入正式轮次',
      '第三阶段本体每次有效行动后恢复 500 HP；集中进攻一轮最低记录到 1036 HP 后又回升，尚未找到该档稳定打法',
      '11:18:09 第 24 批空档队列启动，沿用原有判定；11:18:39 首步仍在等待另一隔离项目释放引擎锁',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec26-0804',
    version: 'game-2026-12-26',
    date: '2026-12-26',
    title: '一代 12-26 08:04：第 23 批终战失利，正式全量回归仍为 3/100',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 0c7501089、da83efa91 与 docs/CODEX_2026-12-26.md、docs/PROJECT_SCHEDULE.md 整理。两条提交仅改文档，无游戏代码变更。独立连续通关仍为 0/100。',
    highlights: [
      '始源神殿北门复验通过；第 19 批混沌言昭战前档的副本复验击败终敌并看到 END，两项单列，不计正式轮次',
      '第 22 批在第 3 步龙栖岭恢复泉中止：旧测试脚本固定要求扣一顶帐篷，与队伍无需恢复的情况不符，该批不计入全量',
      '隔离测试脚本改按实际伤势判定后，两份存档复验通过：无需恢复时帐篷 3 → 3；受损时 HP +137、MP +56，帐篷 3 → 2',
      '第 23 批 07:12:35 从空档启动，主线 48/50，第 49 步混沌言昭战败，07:37:47 队列退出；补齐空装备槽后的第一次复验仍战败',
      '排期定于 12 月 26 日 11:00（上海时间）首次接续，之后每 10 分钟检查一次，11:00 前暂停测试',
      '未改动游戏代码、难度或玩家存档；未做实窗画面和试听验收',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-2344',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 23:44：正式全量回归 3/100，第 21 批按要求提前停止',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 ca8d289a1 与 docs/CODEX_2026-12-25.md、docs/PROJECT_SCHEDULE.md 整理。该提交仅改这两份文档，无游戏代码变更。独立连续通关仍为 0/100，回归已停。',
    highlights: [
      '提交 ca8d289a1「记录一代桌面三轮全量回归通过及第21批提前停止位置」，仅改 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md',
      '第 18 批 22:24:14 完成，第 20 批 23:39:19 完成，主线均为 50/50、专项均为 168/168；连同第 17 批，正式全量回归 3/100',
      '第 19 批 48 步后在混沌言昭战团灭，未计数；第 20 批隔离测试将第三名主力纳入复活优先顺序，终战用最后一根不死鸟之尾复活首位队员',
      '三轮使用同一版游戏，各从空档开始，共核对 654 份通过记录；两处偶发 ObjectDB 警告未复现，根因未定；未做实窗画面和试听验收',
      '23:43:19 按要求停止，取代午夜截止安排；第 21 批通过前 6 步，第 7 步收到停止信号退出，无通过记录，不算游戏故障',
      '未修改游戏难度、战斗数值或玩家存档；独立连续通关 0/100，后续等另行通知',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-2138',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 21:38：第 17 批整轮首次通过，正式全量回归 1/100',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 0b4aa2c77 与 docs/CODEX_2026-12-25.md 整理。该提交仅改 docs/CODEX_2026-12-25.md，无游戏代码变更。独立连续通关仍为 0/100。',
    highlights: [
      '提交 0b4aa2c77「记录一代桌面首轮新档主线及168项专项完整通过」，仅改 docs/CODEX_2026-12-25.md',
      '第 15 批首段在始源神殿北门遇敌，回图后连点门内，未离开洞窟，保留原失败日志',
      '第 16 批主线 43 步通过，神将战猜拳失利后团灭；针对前两批的失败，只调整了隔离测试操作',
      '第 17 批从 20:35:16 至 21:31:21，主线 50/50、专项 168/168，全部首次通过，未复跑；神将战猜拳再次失利，按实际库存救治主力后同场取胜',
      '暗门实测两张地图，住宿账单实际 HP +3542、MP +468、解除异常 1 人；终战、END、星档重启读回和 30 槽一致性通过，旧王国和火将战退出告警本轮未复现',
      '正式全量回归 1/100，独立连续通关 0/100；第 18 批已另开新档',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-2011',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 20:11：第 14 批剩余 36 项全部首次通过，专项 168/168',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 95d0be2d7 与 docs/CODEX_2026-12-25.md 整理。该提交改了 docs/CODEX_2026-12-25.md 和 docs/PROJECT_SCHEDULE.md，无游戏代码变更。第 14 批不计正式轮次。',
    highlights: [
      '提交 95d0be2d7「补齐一代桌面第十四批剩余36项并记录午夜截止安排」，改 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md',
      '20:04 从第 14 批原档接续；20:11 上述 36 项全部首次通过，和下午的待测清单逐项一致',
      '第 14 批主线 50/50、专项 168/168，核对 218 份脚本、日志、存档依赖和隔离数据库开关记录',
      '第 30 槽通关档重启前后相同；两项下午复验保留原记录，本批不计正式轮次',
      '20:11 第 15 批独立开档，保留暗门雾天、晴天两种断言和按本档生命上限计算的住宿账单',
      '按全部首次通过且审核通过的轮次计数，独立通关另计；无头运行不代表画面或试听已验收',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-2004',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 20:04：排期新增晚间续测，先接第 14 批剩余 36 项',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🗓️',
    tagType: 'info',
    description: '依据 codex/world-20261215 工作树中 docs/PROJECT_SCHEDULE.md 的新增排期整理，检查时该改动尚未提交。这次只有排期，没有新的测试结果或游戏代码提交。',
    highlights: [
      '排期新增「一代桌面 · 晚间续测」，到上海时间 12 月 25 日 24:00 结束',
      '先接第 14 批剩余 36 项，再按同版全量回归、独立新档通关的顺序推进，各以 100 轮为目标',
      '分段与复验单列，到点保留进度',
      '最近一次记录仍是 17:37 的提交 8a4ad6885：专项 132/168，两项正式计数各为 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1735',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 17:35：第 14 批回归收尾，专项 132/168，剩余 36 项留档',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 8a4ad6885 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。第 14 批未达整轮，两项正式计数仍各为 0/100。',
    highlights: [
      '提交 8a4ad6885「收尾一代桌面第十四批回归并保留剩余三十六项清单」，仅改 docs/CODEX_2026-12-25.md',
      '第 14 批在 17:34:27 触发截止保护后退出；新档主线 50/50，最终战、END 写盘与冷读 30 槽一致',
      '专项 132/168，其中暗门、住宿账单两项为修正测试条件后复验；剩余 36 项已列出清单',
      '已核 182 份隔离运行记录，已执行项无未解决的失败',
      '正式全量回归与独立新档连续通关仍各为 0/100；第 13 批的分段覆盖不能补足第 14 批',
      '旧王国和火将战偶发的 ObjectDB 退出告警本批未复现，原因未定',
      '检查时本地分支比远端超前 34 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1722',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 17:22：第 14 批专项已核 72/168，暗门天气与住宿账单复验通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 2f082c9e4 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。第 14 批专项记录时仍在运行。',
    highlights: [
      '提交 2f082c9e4「记录第十四批天气、账单复验和隔离存档核验路径」，仅改 docs/CODEX_2026-12-25.md',
      '第 14 批主线 50/50，专项已核 72/168，仍在串行运行',
      '暗门原档夜雾压制正确；补测两图，雾中隐藏，晴天靠近仅提示一次',
      '住宿账单按本轮队员最大生命独立算出 HP +4974、MP +468，核对通过',
      '以上两项复验不折算整轮',
      '文档记录了隔离存档的核验方法，可审核存档链、脚本与日志摘要及独立数据库开关记录',
      '检查时本地分支比远端超前 33 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1706',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 17:06：第 14 批新档主线 50/50，最终战与终章冷读首次通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 bf06ccdbc 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项正式计数仍各为 0/100。',
    highlights: [
      '提交 bf06ccdbc「记录第十四批主线及终章冷读首次通过」，仅改 docs/CODEX_2026-12-25.md',
      '第 14 批同轮新档跑完主线 50/50，最终战、END 写盘及冷启动重读均首次通过，30 槽一致',
      '专项已通过 5/168，仍在运行',
      '主线属于第一阶段全量回归，未达整轮，不计第二阶段独立连续通关',
      '检查时本地分支比远端超前 32 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1637',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 16:37：第 13 批审计完毕，分段主线 50/50、专项 168/168',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 2cb61e604 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项正式计数仍各为 0/100。',
    highlights: [
      '提交 2cb61e604「记录第十三批分段审计和后续独立新档回归」，仅改 docs/CODEX_2026-12-25.md',
      '第 13 批已退出并审计完毕：分段主线 50/50，专项 168/168',
      '账单缺口 468 MP 改为按实际容量分摊，原档已有野狼连胜时先切换物种，均保留原断言复验通过',
      '该批含退出告警后重跑、战败重读及专项复验，不计整轮',
      '文档记录下一轮为第 14 批独立新档，主线启用详细退出日志',
      '检查时本地分支比远端超前 31 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1605',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 16:05：第 13 批分段主线到 50/50，最终战第三次获胜',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 c85575fc4 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项正式计数仍各为 0/100。',
    highlights: [
      '提交 c85575fc4「记录第十三批最终战重试、冷读与专项接续」，仅改 docs/CODEX_2026-12-25.md',
      '第 13 批沿原档分段跑完主线 50/50；最终战前两次战败，第三次从同一战前存档重读后获胜',
      'END 写盘、冷启动读取及 30 槽一致性均通过',
      '原退出警告和两次战败日志均保留，分段结果不计整轮',
      '同批专项已核 17/168，仍在运行',
      '检查时本地分支比远端超前 30 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1555',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 15:55：第 13 批同档续跑到 36/50，暮色世界通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 c2fb57c0a 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。',
    highlights: [
      '提交 c2fb57c0a「记录第十三批同档续测与专项启动条件」，仅改 docs/CODEX_2026-12-25.md',
      '第 13 批同档续跑已核 36/50，暮色世界中实际触发宿舍恢复后通过',
      '续跑结束且核满 50 段后，才会接着跑同批 168 项专项；原退出警告保留，结果不折算整轮',
      '检查时本地分支比远端超前 29 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1541',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 15:41：第 13 批火将战后出现退出警告，沿原档续跑',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 8fa28b5b6 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项整轮仍各余 100。',
    highlights: [
      '提交 8fa28b5b6「记录第13批火将战退出警告及原档续测位置」，仅改 docs/CODEX_2026-12-25.md',
      '第 13 批第 10 段火将战获胜和存盘均通过，随后进程退出时出现 ObjectDB 警告，原日志已保留',
      '同源复跑未再出现警告，沿该存档串行续跑，第 11 段通过；只记分段，不计整轮',
      '检查时本地分支比远端超前 28 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1535',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 15:35：旅店两种计费复验通过，终章分段冷读一致',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 21a708c98 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项整轮仍各余 100。',
    highlights: [
      '提交 21a708c98「记录旅店两种计费及终章冷读分段复验」，仅改 docs/CODEX_2026-12-25.md',
      '第 12 批主线到 47/50；裂口练级前全员已超过 Lv.48，健康队伍住店无需付费，而旧测试断言固定扣 100',
      '隔离测试 innFees25 改为按进店状态验证费用及提示，原档免费 2809→2809、受损档 5387→5287 均通过',
      '原档分段跑到 END 并冷读，30 槽一致，不计整轮',
      '第 13 批独立新档到 7/50',
      '检查时本地分支比远端超前 27 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1525',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 15:25：宿舍恢复专项通过，第 12 批过裂口八波战',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 a1aec2ceb 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项整轮仍各余 100。',
    highlights: [
      '提交 a1aec2ceb「记录宿舍复验与第十二批裂口八波战通过」，仅改 docs/CODEX_2026-12-25.md',
      '双倒地隔离专项验证宿舍扣费 825→765，全队恢复、继续练级并存盘通过',
      '第 12 批新档主线到 40/50，已过暮色世界与裂口八波战，该批仍在运行',
      '检查时本地分支比远端超前 26 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1505',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 15:05：第 11 批在暮色世界团灭，低等级领队复验通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 f7b132a02 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项整轮仍各余 100。',
    highlights: [
      '提交 f7b132a02「记录暮色世界领队与经验复验」，仅改 docs/CODEX_2026-12-25.md',
      '第 11 批主线到 35/50，暮色世界两名 Lv.36 成员复活后，领队已 Lv.47；多次战后两人经验仍为 4308，最终团灭',
      '隔离测试 campLead25 调整为由最低等级成员领队、战后换回，重伤时回宿舍',
      '原档复验中低等级两人升到 Lv.44 并存盘，未触发回宿舍',
      '模拟双倒地专项与第 12 批独立新档串行执行中，记录中尚无结果',
      '检查时本地分支比远端超前 25 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1445',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 14:45：第 10 批停在暮色世界等级检查，倒地复活专项通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 c8d180dce 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项目标仍各余 100。',
    highlights: [
      '提交 c8d180dce「记录暮色世界倒地复活专项及新档进度」，仅改 docs/CODEX_2026-12-25.md',
      '第 10 批主线到 35/50，暮色世界练级中 grave 倒地停在 Lv.36，未通过全员 Lv.37 检查',
      '仅调整隔离测试 campRev25：继续练级前按物品表使用自有复活道具',
      '原档重跑通过但未触发倒地；另用模拟倒地副本验证复活道具 5→4、恢复 122 HP、达标及存盘，两次复验均不计整轮',
      '第 11 批新档已过 4/50',
      '检查时本地分支比远端超前 24 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1435',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 14:35：第 9 批暗队石化解除，第 10 批旧王国练级和退出通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 7c5a793d1 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。两项正式计数仍各余 100。',
    highlights: [
      '提交 7c5a793d1「记录暗队恢复与第十批旧王国退出复验」，仅改 docs/CODEX_2026-12-25.md',
      '第 9 批原档经旅店解除石化，隔离脚本 darkForest25 在森林内继续战斗，grave 从 Lv.6 升到 Lv.13，休整、精灵王战及存盘通过',
      '第 10 批新档已核主线 26/50，军团战、旧王国练级和退出均通过，该批仍在运行',
      '旧王国退出的详细日志本次未见 ObjectDB 泄漏，记录未将其定性为已修复',
      '检查时本地分支比远端超前 23 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1416',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 14:16：村庄绕行两条路线复验通过，第 9 批暗队石化正在验证回村治疗',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 d98104ec1 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。正式计数均为 0/100。',
    highlights: [
      '提交 d98104ec1「记录村庄绕行复验及暗队石化进度」，仅改 docs/CODEX_2026-12-25.md',
      '第 8 批 18/50 后村内直行受阻，新增绕行；正常和强制绕行两条路线到军团战存盘均通过',
      '第 9 批暗队 grave 石化，隔离脚本 darkGate25.py 正以失败档验证暗队回村治疗，记录中尚无结果',
      '验证成功后会自动启动第 10 批',
      '检查时本地分支比远端超前 22 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1400',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 14:00：山脊受阻定位到队员石化，旅店解石化复验通过，第 8 批已从新档启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 29d27f2b7 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，未改游戏规则。正式两项仍各余 100 次。',
    highlights: [
      '提交 29d27f2b7「记录石化阻断升级的旅店复验及退出告警」，仅改 docs/CODEX_2026-12-25.md',
      '第 6 批主线 24/50 后，旧王国练级存盘退出时提示 ObjectDB 泄漏；同源详细日志两次未复现，保留告警，后续该段开启详细日志',
      '第 7 批山脊受阻已定位到存档中 sera 石化，轮换领队无效',
      '隔离脚本 innGatePay25 改为回村旅店付费解石化：原失败档实测金币 1900→1890、经验 255→349、Lv.6→7，并正常到达 ch03_shipwreck',
      '第 8 批已从新档启动，记录中尚无结果',
      '检查时本地分支比远端超前 21 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1335',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 13:35：第 3 至 5 批均未计整轮，按等级门槛调整隔离脚本后复验第 6 批',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 aa5eaf31f 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。正式两项仍各余 100 次。',
    highlights: [
      '提交 aa5eaf31f「记录新档等级门槛与隔离回归调整」，仅改 docs/CODEX_2026-12-25.md',
      '第 3 至 5 批均未计整轮：森林 24 段移动后仍可能不足 Lv.12，山脊也会因个别成员未到 Lv.7 被拦',
      '隔离脚本 kingMore25 延长野外训练上限，gate7leader25 轮换低等级领队并修正越界点击，保留等级与通关断言',
      '记录时第 6 批新档复验仍在进行，尚无结果',
      '检查时本地分支比远端超前 20 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1254',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:54：预检核完主线 50/50、专项 168/168，下一轮完整回归已启动',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 426b6a64f 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录。预检结果含分段复验，不计入正式次数，正式两项仍各余 100 次。',
    highlights: [
      '提交 426b6a64f「记录一代桌面回归预检结果及首轮启动进度」，仅改 docs/CODEX_2026-12-25.md',
      'regression2 已核主线 50/50、专项 168/168，含分段复验',
      '末批按实际魔法和道具绑定检查，从菜单保存补货目标后重读；整队方案冷读通过',
      'qualified25.json 已冻结 218 项，next_full25.py 3 已启动，记录中尚无该轮结果',
      '检查时本地分支比远端超前 19 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1244',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:44：168 个检查已核 127 个，营地耗材、悬停与八波按键复验通过',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 2bc01b29c 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录。168 个检查已核 127 个，记录时主进程仍在运行，下一轮尚未启动，正式计数仍各余 100 次。',
    highlights: [
      '提交 2bc01b29c「记录营地耗材、悬停与八波按键回归」，仅改 docs/CODEX_2026-12-25.md',
      '补货缺口、营地与泉边用尽提示、自定义姓名悬停复验通过',
      '裂口八波按键补给与结算复验通过',
      '魔法快捷键的前置检查 spellclick24 已通过，后续复验仍在等 spelllog24 的原结果',
      '检查时本地分支比远端超前 18 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1234',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:34：同版检查通过 78/168，宿屋账单、夜话与终战读档复验',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 6908cc5f6 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录。同版检查通过 78/168，记录时主进程仍在运行，正式整轮各余 100 次。',
    highlights: [
      '提交 6908cc5f6「记录宿屋账单、夜话与终战读档复验」，仅改 docs/CODEX_2026-12-25.md',
      '隔离副本按场景设置三人倒地、各一件物资、复苏与异常，验证宿屋退款、晚到损伤入账、夜话、整备预览、羁绊互救及自定义姓名',
      '料理物防基值 602，首波 607，再次上菜仍为 607，本体保持 602',
      '延长终战等待后实际战败，选档重读第 30 槽通过；上述模拟前置不用于连续通关',
      'needs140 与部分魔法快捷键检查待核',
      '检查时本地分支比远端超前 17 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1224',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:24：星档冷读与二周目继承通过，168 个检查已核 46 个',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 7b898b1dd 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录。同档专项 168 个检查已核 46 个，记录时主队列仍在运行。完整回归和独立连续通关仍各余 100 次。',
    highlights: [
      '提交 7b898b1dd「记录星档跨周目和快捷栏冷读复验」，仅改 docs/CODEX_2026-12-25.md',
      'combined 检查按本次队序复验通过，星档交给 6 个直接或间接依赖它的检查使用；冷读、二周目继承和切回原档均通过',
      '旧档自带的 5 键绑定在新档不存在，检查流程改为先在设置页绑定生鱼片并保存，再冷启复验空库存提示，原空日志保留',
      '地图与夜间两项检查安排各备一件帐篷、小屋后复验，记录未写明结果',
      '检查时本地分支比远端超前 16 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1213',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:13：同版新档路线 50/50，终战冷读通过，首批检查复验',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 2030366f8 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录。regression2 同版新档路线 50/50，168 个检查已核 15 个，记录时仍在运行。完整回归和独立连续通关仍各余 100 次。',
    highlights: [
      '提交 2030366f8「记录同版终战冷读与首批回归复验」，仅改 docs/CODEX_2026-12-25.md',
      '39 级队员带队升到 41 级；神将猜拳战败后，同档换出拳顺序重试通过',
      '在帝都练级越过 44 级门槛，再从同档狭缝中路练到 48 级，进内殿击败混沌言昭；END、写入第 30 槽、冷启重播及读回均通过，冷读前后存档 SHA-256 一致',
      '该路线含重试和分段，只作本轮专项输入，不计独立连续通关',
      '修正旧队序、宁静村阻挡绕行和钱物核对方式；终战战败回退再入、药铺预算、战后补血、连胜复验通过，原错误日志保留',
      '检查时本地分支比远端超前 15 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1204',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 12:04：同档八连战核对完成，黄昏界训练改路线重试',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 fcd6de230 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，无游戏代码变更。regression2 已核对 41/49 个路线进程，记录时仍在运行，尚未计入整轮。',
    highlights: [
      '提交 fcd6de230「记录同档八连战和黄昏界等级差复验」，仅改 docs/CODEX_2026-12-25.md',
      '八连战 8 份暗物质入袋，由 41 级索尔带队，主角经验 6451 → 14783；两名倒地队员在宿舍复苏后分别为 42、39 级',
      '82 级主角带队回黄昏界训练收益为零，原脚本未达到全队 40 级断言，该失败进程已终止，失败证据留存',
      '改为从本次宿舍档重试，按队伍换位规则让最低等级者带队，之后再换回',
      '检查时本地分支比远端超前 14 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1153',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:53：同版回归推进到影乡，博卡训练弹窗改列可选',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 2f876c1e1 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，未改运行文件。regression2 已进入影乡，前 20 个进程、21 个存档已核对。168 个检查尚未开始，完整回归和独立连续通关仍为 0/100。',
    highlights: [
      '11:53 提交 2f876c1e1「记录同版影乡进度及博卡可选训练判定」，仅改 docs/CODEX_2026-12-25.md',
      'regression2 已进入影乡（内部 ch09，存档显示第 21–22 章），前 20 个进程、21 个存档已核对，未拼接其他档',
      '博卡战正常结束并写入第 6 槽；光队进场时全员已 13 级，未走可选训练，因此缺少脚本要求的练级弹窗 KEY_PASS',
      '复核原日志和存档，营地、夺船、保存均成功；练级确认改列可选，原判定记录保留，帝都内钥的 KEY_PASS 仍必查',
      '检查时本地分支比远端超前 13 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1143',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:43：混沌言昭终战冷读与同版回归进度已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 9a7be245b 与 docs/CODEX_2026-12-25.md 整理。该提交仅新增回归记录，未改运行文件。同一新档分段推进至击败混沌言昭，片尾到 END，通关档经独立进程读回；因途中有补丁和分支复测，不计为完整轮次。同版整轮回归已开始，完整回归和独立连续通关仍为 0/100。',
    highlights: [
      '11:43 提交 9a7be245b「记录一代混沌言昭终战冷读与同版回归进度」，仅改 docs/CODEX_2026-12-25.md',
      'batch40 高等级组也在神将猜拳后战败；batch42 调整出拳顺序后，原阵容通过神将、瓦达、皇帝，休整后击败混沌言昭',
      '第 30 槽写入星档，独立进程读回大陆，通关 1 次且可开二周目；trace25.py 串起同一新档的 49 个进程',
      'full25.py 从空 HOME 开始生成同版回归用档，再串行跑 168 个检查（160 个清单关联用例和 8 个补充用例）',
      'regression1 在始源神殿北口遇敌后停在出口，未拿到职业晶石；regression2 重新开档已过职业晶石。未做实窗人工验收。检查时本地分支比远端超前 12 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1134',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:34：裂口八连战队长等级与地区收益复验已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 d0d03238c 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 11:34 提交「记录裂口八连战队长等级与地区收益复验」，仅新增该日回归记录，未改运行文件。47 级队长在 37–40 级裂口按地区规则收益为零，神将战败。改由 42 级索尔带队后，八连战使主角经验从 6364 增至 14557，并取得 8 份暗物质。全量回归与独立新档通关仍各余 100。',
    highlights: [
      '11:34 提交 d0d03238c「记录裂口八连战队长等级与地区收益复验」，仅改 docs/CODEX_2026-12-25.md',
      'batch38 正常住宿、找瓦达领图，研究组符文重复交谈只领取一次；八连战收齐 8 份暗物质，通过新晶石并取得内钥',
      '47 级队长在 37–40 级裂口按地区规则收益为零，神将战败；batch39 回到黄昏界，同样零收益',
      'batch40 从本次备药档分支，调用队伍换位让 42 级索尔带队，八连战后换回，主角经验 6364 → 14557，暗物质 8 份。未修改等级、掉落或平衡',
      'batch40 旧参数的最后五项依赖有错，会显示 BLOCKED，以 batch41 为准。full25.py 尚未启动。仍各余 100。检查时本地分支比远端超前 11 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1122',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:22：秘法都至两队合流及满槽覆盖复验已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 71b9b2dd5 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 11:22 提交「记录秘法都至两队合流及满槽覆盖复验」，仅新增该日回归记录，未改运行文件。batch34–36 全部 17 段通过，覆盖秘法都研习、两队合流和第 30 槽连续覆盖。跨版本分段不计整轮，全量回归与独立新档通关仍各余 100。',
    highlights: [
      '11:22 提交 71b9b2dd5「记录秘法都至两队合流及满槽覆盖复验」，仅改 docs/CODEX_2026-12-25.md',
      'batch34–36 全部 17 段通过：影乡战后领取补给、换光队，秘法都读档研习、攻城回复泉消耗帐篷、战后换甲、半面具、两队合流均通过',
      '第 11 章冷读保留五人，黄昏界宿舍恢复全队',
      'trace25.py 记录本次新档 35 个进程的 35 份不同存档摘要；第 30 槽首次写入后连续覆盖 6 次，逐次核对前 29 槽不变、末槽内容更新、游玩时长不倒退',
      'batch37 已从 path25shelter25 启动，依次核对八连战、终战及通关冷读。跨版本分段不计整轮，全量回归与独立新档通关仍各余 100。检查时本地分支比远端超前 10 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1113',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:13：新档至暗影岛的分段复验已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 e8d10a25c 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 11:13 提交「记录一代桌面新档至暗影岛的分段复验」，仅新增该日回归记录，未改运行文件。本地 a8a4431ae 修复后，batch32 全部 10 段通过。batch34 从第 19 槽改走上方绕行，击败帝国军并进入第 9 章。跨版本分段仍不计整轮，两项目标均余 100。',
    highlights: [
      '11:13 提交 e8d10a25c「记录一代桌面新档至暗影岛的分段复验」，仅改 docs/CODEX_2026-12-25.md',
      '本地 a8a4431ae 修复后，batch32 全部 10 段通过，含火将战前再次进堡退出、战舰，以及飞艇至古王遗都',
      'batch33 墓地、护甲通过，旧测试走法在宁静村东侧被挡；batch34 从第 19 槽改走上方绕行，正常购买帐篷（437 → 137 G），击败帝国军并进入第 9 章',
      'trace25.py 校验 19 个进程、20 个槽的历史一致；跨版本分段仍不计整轮，两项目标均余 100',
      'batch34 继续串行，末项 lighttrain15 成功后才自动接 batch35 到第 29 槽；下次先核对两批日志，再处理第 30 槽覆盖校验。检查时本地分支比远端超前 9 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1106',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 11:06：新档推进至烬堡，并修复东市提前离图的精灵泄漏',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description: '依据 codex/world-20261215 提交 090b615f7、f96cae2d5、a8a4431ae 与 docs/CODEX_2026-12-25.md 整理。10:55 batch21 复验三组通过，夜话对白读完后正常退出。11:03 从标题画面新建存档，推进到烬堡并保存第 7 槽，新档路线尚未走完。11:04 烬堡对话后退出泄漏 2 个 CanvasItem。11:06 改为东市交互点创建时才实例化棚屋和药商，复验正常退出。整轮回归与新建角色连续通关仍各为 0/100。',
    highlights: [
      '090b615f7「记录夜话对白退出复验和一代新档推进至烬堡的存档链」与 f96cae2d5「补记烬堡退出警告与第七槽复验起点」只改 docs/CODEX_2026-12-25.md',
      '10:55 batch21 复验三组通过；截至 batch21，187 个测试进程中 168 个干净通过，含复验，不计正式整轮',
      '11:03 从全空隔离目录的标题画面新建存档，经村长、国王、预言者、练级和始源神殿，再经宿屋、职业晶石、猎龙队、海盗船与水将军，抵达烬堡并保存第 7 槽；没有接入此前的终战存档',
      '11:04 batch28 到烬堡对话后 ASH_PASS，但退出泄漏 2 个 CanvasItem，后续停止；batch29 从本次第 7 槽复验返回标题再退出',
      'a8a4431ae 修改 ash_rebuilding.gd：棚屋和药商改为交互点创建时再实例化。batch31 验证未解锁时精灵数为 0，购买 1 个帐篷扣除 300 G；batch32 从第 7 槽重走后正常退出，无 RID 或 ObjectDB 警告',
      '检查时本地 codex/world-20261215 比远端超前 8 个提交，尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ],
  },
  {
    id: 'up-game-v1-dec25-1049',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 10:49：八波再战、首领预兆及专项覆盖索引已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 提交 324c37841 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 10:49 提交「记录八波再战、首领预兆及专项覆盖索引」，仅新增该日回归记录，未改运行文件。10:48 专项累计 152 个进程通过检查（含复验）。batch15–18 完成选档页片尾寄语、切页后读取个人荣誉、倒地同伴回魔与净化、首领预兆及八波再战比较。正式整轮仍各 0/100。检查时本地分支比远端超前 5 个提交。',
    highlights: [
      '10:49 提交 324c37841「记录八波再战、首领预兆及专项覆盖索引」，仅改 docs/CODEX_2026-12-25.md',
      '10:48 专项累计 152 个进程通过检查（含复验）；batch15–18 完成选档页片尾寄语、切页后读取个人荣誉、倒地同伴回魔与净化、首领预兆及八波再战比较',
      '旧脚本中固定页序、未等待预兆结束、用字典代替 BattleModel 等已在隔离测试修正；首领复测固定生成随机种子并等待实际标记，坐标相同，原随机失败具体原因未定',
      '夜话 NIGHT_PASS 后退出有 ObjectDB 警告，batch19 加回标题流程和 verbose 排查；回访脚本改读剧情回忆/Passages，batch20 已启动',
      'coverage25.py 按原 20、追加 56、追加清单 125 项新增、后续 34 项关联专项日志，关联不代表每项完整验收；batch11–14、19–20 尚需核对尾部结果。正式整轮各 0/100',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec25-1038',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 10:38：整队、地图与战斗快捷栏的跨进程回归结果已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 提交 17600d8ab 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 10:38 提交「记录整队、地图与战斗快捷栏的跨进程回归结果」，仅新增该日回归记录。batch6 收尾与 batch8 后六项通过，batch10 全部 8 个进程通过。复核 batch1–14 已结束进程时，audit25.json 记录 131 个通过、10 个旧测试或测试资源释放问题；数量按进程含复验，不是功能数。全量与新档连续通关仍各 0/100。检查时本地分支比远端超前 4 个提交。',
    highlights: [
      '10:38 提交 17600d8ab「记录整队、地图与战斗快捷栏的跨进程回归结果」，仅改 docs/CODEX_2026-12-25.md',
      'batch6 收尾 waveempty24、wavekeep24 通过；batch8 后六项 party140、retry140、sets140、source140、tactics140、victory140 通过',
      'batch10 全部 8 个进程通过，每对均先写后换进程，整队装备、标记追踪、道具 25 选人、艾吉斯雷电选敌成功；batch13 已读快进与冷读也通过，d140spell1 核对合疗 7、净化一人、复苏 394 和施法余量。以上仅算专项',
      'check_batches.py 复核 batch1–14 已结束进程：audit25.json 记录 131 个通过、10 个旧测试或测试资源释放问题，数量按进程含复验，不是功能数',
      'words24 进入地图后回看节点已释放，原成功脚本是停在选档页的 wordsload24，已启动 batch15 复验；全量与新档连续通关仍各 0/100。检查时本地 codex/world-20261215 比远端超前 4 个提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec25-1028',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 10:28：道具、战报和章节提示回归与旧测试修正已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 提交 8d0ce1b90 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 10:28 提交「记录一代道具、战报和章节提示回归与旧测试修正」，仅新增该日回归记录，未改运行代码。batch6 前 37 个脚本直接通过 31 个，其余 6 个查明是旧测试准备或断言过时。近日新增全量回归与新建角色连续通关仍均为 0/100。检查时本地分支比远端超前 3 个提交。',
    highlights: [
      '10:28 提交 8d0ce1b90「记录一代道具、战报和章节提示回归与旧测试修正」，仅改 docs/CODEX_2026-12-25.md',
      '10:28 batch6 前 37 个脚本直接通过 31 个，余 6 个查明是旧测试准备或断言过时；batch7/9 修正后通过两组 F5、无补货缺口订单、战报和行动历史',
      'spellmp24 改 MP 未刷新战斗界面，已由同批通过的 spelllog24 覆盖零 MP 入场、提示不足、恢复并同步后选敌施法',
      'batch8 前 6 组中 cleanup140、gear140、guide140、needs140 通过；events140 在 batch9 复验通过。bonds140、notes140 的旧断言已过时，分别核对 graph275、search275 的同版通过结果，不重复计数',
      '继续查 batch6 尾两组、batch8 后续及 BAD 原始日志；两轮仍 0/100。检查时本地 codex/world-20261215 比远端超前 3 个提交',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec25-1011',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25 10:11：登记回归截止时间，新增 5 组专项通过，累计 50 组',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 提交 b187d19d9 与 docs/CODEX_2026-12-25.md、docs/PROJECT_SCHEDULE.md 整理。12 月 25 日 10:11 提交「登记一代回归截止时间和五组存档战斗复验」，只改这两份文档，未改游戏逻辑。排期写明用户要求定时持续至上海时间当天 17:45，每 10 分钟接续，届时停止。10:11 新增 5 组通过，累计 50 组专项。近日新增全量回归与新建角色连续通关仍均为 0/100。检查时该提交只在本地，本地分支比远端超前 2 个提交。',
    highlights: [
      '10:11 提交 b187d19d9「登记一代回归截止时间和五组存档战斗复验」，改动 docs/CODEX_2026-12-25.md 与 docs/PROJECT_SCHEDULE.md',
      '排期新增 2026-12-25 一代桌面回归续测：定时持续至上海时间当天 17:45，每 10 分钟接续，届时停止；全量回归与新档连续通关各 100 次，专项和分段不折算',
      '10:11 新增 5 组通过，累计 50 组专项：lock24 → unlock24 验证锁档、覆盖和混删保护、备注及重启解锁；care24 野战结算消耗两瓶恢复药，补 100 HP 剩 4 瓶；item24 实按快捷键进入同伴选择；range140 复核选敌条的盾、反伤与伤害范围',
      '下一批在 /tmp/codex-dec25-qa/list6 登记 39 组，已启动串行测试，结果逐行写 batch6；正式全量与连续通关均 0/100，17:45 停止',
      '检查时本地 codex/world-20261215 比远端超前 2 个提交，a63f815a0 与 b187d19d9 尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec25-regression',
    version: 'game-2026-12-25',
    date: '2026-12-25',
    title: '一代 12-25：45 组隔离回归及跨周目读档结果已记录',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🧪',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 提交 a63f815a0 与 docs/CODEX_2026-12-25.md 整理。12 月 25 日 09:57 提交「记录一代桌面45组隔离回归及跨周目读档结果」，仅新增该日回归记录，未改游戏逻辑、正式存档、共享排期或其他分支。运行基线为 12 月 24 日 23:30 的 d59581674。专项复验在隔离副本中以 Godot 4.6.3 无头模式串行运行，45/45 组通过。近日新增全量回归与新建角色连续通关仍均为 0/100，桌面画面与声音人工验收尚未进行。检查时该提交只在本地，尚未推送到远端。',
    highlights: [
      '09:57 提交 a63f815a0「记录一代桌面45组隔离回归及跨周目读档结果」，仅新增 docs/CODEX_2026-12-25.md；分支 codex/world-20261215，运行基线 d59581674',
      '沿用 12 月 24 日清单的候选编号：前两批 76、140 项单列；第三批 50 项中改动 34 项，沿用 16 项',
      '隔离专项复验 45/45 组通过，进程退出码均为 0，无引擎错误或警告；覆盖装备与背包、存档保护、探索手记与营地、战斗、终战及跨周目、联动存档、新档开局、训练显示与地图',
      '首次汇总把 order 输出的 WARNING_TEXT 判为异常；该行是测试主动打印的「重复道具键 5、6」界面文案，ORDER_PASS 与 CLEANUP_PASS 均存在',
      '近日新增全量回归 0/100，前两批 76 和 140 的逐项覆盖尚未核完；新建角色连续通关 0/100，开局第 1 槽与预置终战档来源不同，不得拼接计数',
      '尚未进行桌面画面与声音人工验收；检查时本地 codex/world-20261215 比远端超前 1 个提交，a63f815a0 尚未推送',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec24-morning',
    version: 'game-2026-12-24',
    date: '2026-12-24',
    title: '一代桌面端追加 20 项：上午 10:08 全部完成（存档锁定、战后补血、战斗快捷栏、整队方案等）',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '📗',
    tagType: 'success',
    description:
      '依据 codex/world-20261215 分支提交记录与 docs/CODEX_2026-12-24.md 整理。12-24 用户确认全部开发一代桌面端追加的 20 项，先完成清单再追加有价值的功能，计划上海时间 17:35 结束。09:43–10:08 共 13 次提交，10:08 时清单 20 项全部完成（20/20）。随后 10:09–12:33 又有 50 次提交，完成追加 01–56，并修复追加 18 的一处回归和波间整备回复量误计入上一波行动者战绩的问题：手记显示连胜物种与下次加奖距离、按地图汇总手动标记与方位、跨地图整理标记并隔离竞技场各层、小地图追踪手动标记、放大小地图查看泉水与营地、合并补货与愿望装备的出发预算、道具店补货填单后提示仍缺的物资、手记战前换绑战斗道具快捷键、终战重选档预览战斗补给与快捷道具库存、战后补血预估用药并加入补货目标、战斗记录道具净变化与快捷栏库存、快捷键区分道具缺货和暂时禁用、手记战前按队员搜索并绑定战斗魔法、快捷施法失败时提示实际耗魔与封锁原因、战况页显示本回合魔法快捷键和使用条件、转职后提示本次停用或重新可用的魔法快捷键、存档详情与双档对照按队员展示魔法快捷键、R 键按当前技能页调取剧情特技、背包按 F5 推荐单体用药对象并预告实际效果、背包悬停逐人比较回复效果与剩余异常、修复道具快捷键调取时的数组类型错误、胜败页可翻阅战绩与最近六十条行动、存读档列表支持键盘翻页和首末跳转、存读档快捷搜索并定位首条匹配记录、战斗行动记录支持键盘翻页并恢复原指令焦点、连战波间整备保留药品选择并支持快捷选药和键盘导航、波间用药效果预览与推荐队员、出发前预告下一波与倒地石化名单、按实际恢复和消耗记录波间补给、键盘逐人查看波间补给效果、连战行动标记波次并分波汇总战绩、再战跨波显示到达波次、胜利复盘整页查看奖励和队员成长、结算按实际入账显示金币和掉落容量上限、奖励明细解释地区、强敌、深渊与装备修正、修复波间整备回复量的战绩归属、商店出售按钱包容量全额回收并逐行预览可售数量、按 F9 在其他商品预算内填入本行最大购买或出售数量、按 F10 翻阅本次买卖明细和库存变化、核单时可清空并撤销当前订单填写、按出售记录分件找回并保留最近整笔快捷操作、按 Shift+F7 优先为选中商品分配补货预算、核单逐项列出缺货和限购并计算加购费用、卖空后仍提示下一笔找回内容和缺款缺位、宿屋预览逐人恢复与住宿余额并在结算显示实际治疗总量、露营和回复泉使用休整物资后显示剩余数量并在用尽时提示补货、营地回复泉和宿屋按队员预告将解除与保留的异常、背包与露营菜单悬停预览帐篷和小屋对每位队员的效果、普通全队道具悬停逐人预览并在使用后反馈实际受益人数和余量、统一单体用药预览与倒地规则并在用药后显示实际恢复量和库存。验证以隔离无窗口测试为主；10:35 另在读档后的真实终战中验证按 1 选中火魔法并进入敌方选人。',
    highlights: [
      '09:43 存档支持锁定防误删覆盖，读取距保存满三天的剧情档时先显示前情、去向及备注',
      '09:44 战后按血量阈值自动补给并保留指定数量的恢复药',
      '09:46 战斗道具快捷栏 5–8 支持换绑和库存检查',
      '09:47 近期行动与致倒招式复盘，首次无伤胜利获得纪念章',
      '09:48–09:49 装备愿望单记录缺款报价；新装备入包后提示显著提升',
      '09:53 三槽整队装备方案，支持跨队员换装及缺件保护',
      '09:55 对白完整读完才记为已读，重看自动快进并允许暂停',
      '09:56 探索小地图支持宝箱、暗道、危险、待办四类手动标记',
      '09:58 手记统计跨层迷宫探索进度，并对藏室未开宝箱作近距感应',
      '10:00 片尾五人按本档等级与个人战绩留下归途寄语',
      '10:04 同种讨伐连胜结算额外金币，巡游首领出场前显示预兆',
      '10:08 行进队员提示重伤、附近明怪与缺药，七位居民各追加四段章节闲谈',
      '10:09 旅途手记个人荣誉显示讨伐物种、已连胜场次、下次加奖距离与中断条件',
      '10:10 手记迷宫探索末尾按地图列出手动标记、类别、九宫方位与相对位置',
      '10:13 手记支持跨地图改类与逐个确认移除标记，深渊竞技场入口与各层分开记录',
      '10:15 小地图可追踪一个手动标记，同图以虚线和圆环提示方向并随档恢复',
      '10:17 放大小地图后显示回复泉与营地位置，悬停查看实时库存与恢复规则',
      '10:19 手记随身设置合并补货与愿望装备，按商店单价和上次报价显示出发预算差额',
      '10:20 道具店按 F7 填单后，按实际订单提示仍未满足的补货目标，超过两种列出第一项和总种数',
      '10:23 手记随身设置可在战前换绑战斗道具快捷键 5–8，可恢复默认，库存为零时保留原绑定',
      '10:25 终战前重新选档时显示该档战斗补给与 5–8 键快捷道具库存，双档对照逐项列出差异',
      '10:26 按当前伤势与保留量预估恢复药，可一键加入补货目标，不降低已有目标',
      '10:28 战斗中按 L 的战况列出快捷道具库存，战况与结算显示相对首波的物资净变化',
      '10:29 战斗道具快捷键提示区分已用完、未收录和当前禁止使用，绑定保留',
      '10:35 手记战前按队员配置魔法快捷键 1–4，可搜索名称或类别并查看预计 MP 次数，暂不可用的旧绑定保留',
      '10:37 战斗快捷施法失败时显示禁用原因；MP 不足时列出当前与所需 MP，缺职业或未习得时保留原绑定',
      '10:38 按 L 的战况页按当前行动者显示已绑定的魔法快捷键、即时耗魔、当前 MP 与禁用原因',
      '10:39 转职后提示本次停用或重新可用的魔法快捷键，原绑定不变',
      '10:42 存档详情与双档对照按队员展示魔法快捷键 1–4，名称从静态目录翻译',
      '10:44 按 R 可调取剧情技能，按本轮正式技能页定位，并区分职业不符、道具耗尽、空记录和防御待确认',
      '10:46 背包中按 F5 为单体用药推荐同伴，按 HP/MP 缺口比例、复活资格和可解除异常数选择，只切换所选同伴，不使用道具',
      '10:49 背包悬停单体道具的目标栏时，逐人显示恢复前后、可解除及残留异常，并标出当前选中的同伴',
      '10:55 修复追加 18 的回归：道具快捷键调取时不再给强类型页签赋空数组',
      '10:55 胜利页和战败页按 L 可复盘本场战绩与最近 60 条行动，左右切页，上下和翻页键滚动，Esc 返回原焦点',
      '10:57 读档页和存档列表按 Home / End 定位首末记录，按 PgUp / PgDn 根据可见高度翻页，不改变当前选择',
      '10:58 存读档页按 Ctrl / ⌘ + F 聚焦搜索框，回车定位筛选后的第一条记录，没有匹配时留在输入框',
      '11:00 战斗中按 L 打开行动记录即聚焦正文，支持 PgUp / PgDn、Home / End，Esc 回到原指令，且不会叠开',
      '11:04 连战波间整备使用后保留同一种药和所选队员，耗尽后要求重选；5–8 只选快捷道具，Tab 在整备层内循环，重复继续不会跳波',
      '11:06 波间整备按 F5 推荐单体用药对象，悬停队员栏预览逐人收益与剩余异常；普通治疗不复活倒地者，装备常驻急速不会被净化',
      '11:07 整备的继续按钮预告下一波序号、裂口将姓名及倒地、石化人数，悬停列出队员，换波后旧按钮失效',
      '11:08 波间用药写入战斗记录，附波次、对象或生效人数、恢复总量、解除项数和余量，没有效果时提示未消耗',
      '11:10 波间整备按 F6 / Shift + F6 前后查看逐人用药效果，手动换药或换目标时提示同步刷新，群体道具注明全队',
      '11:13 连战行动记录按波次或形态标记，L 复盘新增分波战绩页，保留每波敌名、胜败和三项合计',
      '11:14 再战时若上次与本次到达的波次不同，显示两次到达的波次及胜败，同一波才比较回合和敌方余血',
      '11:15 胜利复盘新增整页奖励明细，按实际结算展示掉落、待领奖励、青魔法及队员和后备成长',
      '11:17 胜利页与复盘显示金币实际入账数量，并逐条标出因容量上限溢出的掉落',
      '11:19 奖励明细汇总实际结算中的地区倍率、动态强敌最高倍率、深渊及极速经验、猫耳帽加成，只展示不重新发放',
      '11:20 修复波间整备的回复量误计入上一波行动者个人治疗战绩，下一波的治疗仍正常计入',
      '11:24 商店普通、批量与一键出售按货架顺序全额收款，钱包空间不足的物品留包，数量提示与悬停逐行预览可售数量',
      '11:26 商店按 F9 填入当前行可负担的最大购买量或可全额收款的最大出售量，批量时保留其他已填行的预算',
      '11:28 商店按 F10 核对本次购买或出售明细，显示小计、差额、库存变化及受保护和超量件数，Esc 返回货架',
      '11:29 商店 F10 核单内可清空本单填写，关闭前可撤销；数量或库存已变化时不用旧单覆盖后来的填写',
      '11:34 商店 Shift+F8 可从本次到店的卖出记录中挑选任意一笔，按原成交价分件找回，并按余额和背包空间填入最多数量；F8 保留最近整笔找回，离店后记录失效',
      '11:36 道具店买入页按 Shift+F7 保留手填预算，先为当前选中商品、再按货架顺序补货，只填单不自动购买',
      '11:38 道具店 F10 核单逐项列出补货缺口，标明可加购件数与费用、限购后仍缺件数及本店未售物品',
      '11:40 商店货架卖空后仍显示 F8 下一笔找回的商品、数量和退还金币，找回失败时列出背包缺少的空间和金币差额',
      '11:43 宿屋按队员预览复活、HP/MP 增量和异常解除，并预告住宿后余额或差额；结算按实际效果显示恢复人数与总量',
      '11:53 营地、回复泉、背包与露营菜单使用休整物资后显示剩余数量；该物资用尽时提示另一种余量，两种都用尽时提示补充露营用品，没有效果时提示未消耗道具',
      '12:02 营地、回复泉和宿屋的逐人预览列出每名队员将解除和仍保留的异常，某一类超过四种时显示前三种和总数',
      '12:12 背包和露营菜单选中帐篷或小屋后，悬停逐人预览 HP、MP 前后值、复苏与异常变化，并提示是否消耗道具',
      '12:22 背包选中普通全队道具后悬停逐人预览效果和预计生效人数，使用后提示实际受益人数与剩余件数，全队无效果时提示未消耗道具',
      '12:33 单体用药预览按装备结算上限计算，倒地队员仍可被净化和回魔；F5 优先推荐能行动的同伴，用药后显示实际恢复量、净化结果和剩余件数',
      '12:36 计划：用户要求把一代桌面前述 50 + 90 项全部加入，docs/CODEX_140.md 拆分为 140 项实施候选，目前均标记为待核，尚无新提交',
      '12:39 一代 140 项追加清单中 001–006 完成（施放后剩余MP、可支付次数、实际治疗合计、实际净化人数、复苏对象预览、净化对象预览），进度 6/140；经隔离模拟测试，未做窗口或自然流程验收，尚未提交',
      '12:43 一代 140 项清单累计完成 10 项、部分 1 项：014–016、018 换装相关提示完成，017 套装拆散提醒部分完成（战斗套装共鸣待核）；隔离测试 EQUIP140_PASS，未验窗口，尚未提交',
      '12:54 一代 140 项清单累计完成 16 项、部分 1 项：007、009–013 完成，战斗单体选敌时提示蓄力、濒死、反击风险、护盾剩余、吸收与已知弱点；008 伤害区间仍待核；隔离测试 TACTICS_PASS，未做窗口及全怪自然验收，尚未提交',
      '13:04 一代 140 项清单累计完成 24 项、部分 1 项：019–021、024–028 完成，手记列出已探楼层与遗漏宝箱，休整页新增战前检查和物资不足预警，小地图悬停提示最近出口与休息点；022–023 仍待核；隔离测试 EXPLORE_PASS，未做窗口与全图验收，尚未提交',
      '13:14 一代 140 项清单累计完成 30 项、部分 1 项：022–023、029、031–033 完成，手记列出返回大陆参考路线与单向通道提醒，战前整备补充前后排、职业搭配、可用净化药品和装备后元素弱点；030 异常来源未计；隔离测试 EXPLORE_PASS，未做窗口或全程实走，尚未提交',
      '13:20 一代 140 项清单累计完成 31 项、部分 1 项：030 异常来源完成，按 L 打开的战斗记录列出敌方主动行动最近六次异常命中（含已解除）；隔离测试 SOURCES_PASS，未做窗口或自然触发验收，尚未提交',
      '13:24 一代 140 项清单累计完成 35 项、部分 1 项：034–037 商店需求完成，道具店买入页按 F5 按分队即时药效筛选并定位商品，展示目标、净化与残余、缺货及复苏预算；隔离测试 NEEDS_PASS、GAPS_PASS，未验窗口与全商店，尚未提交',
      '13:34 一代 140 项清单累计完成 39 项、部分 1 项：038–041 剧情线索完成，手记新增章节线索页，按已完成的前置剧情列出 17 条有章节归属的可选事件，离章提醒为手记内本章待核数；隔离测试 EVENTS_PASS，未做窗口与全章节自然路线验收，尚未提交',
      '13:35 一代 140 项清单累计完成 40 项、部分 1 项：042 已错过事件标注完成，剧情回忆增加营地夜话进度及两条隐藏物品线索；只对已完成且离开的章节中有记录的未听夜话标注本周目错过，缺少计数的旧存档显示无记录；隔离测试 NOTES_PASS，未验全程或窗口，尚未提交',
      '13:42 一代 140 项清单本轮认领 047–050 背包与快捷键（背包键盘轮选、批量清理预览、末件复苏药防误弃、快捷键冲突提示）；043–046 通关回顾留给并行接续',
      '13:43 一代 140 项清单累计完成 44 项、部分 1 项：047–050 完成，背包按 Q/E 在当前筛选中首尾循环轮选，F6 打开只读批量清理预览，末件单体复苏药不可误弃，手记随身设置提示重复道具键和同一角色的重复魔法键；隔离测试 CLEANUP_PASS，未做窗口验收，尚未提交',
      '13:52 一代 140 项清单接续 043–046 通关回顾（个人战绩、冒险纪念、旅程统计、最险胜利回忆）',
      '13:54 一代 140 项清单累计完成 48 项、部分 1 项：043–046 完成，片尾列出五人胜场累计的输出、治疗、承伤，以及自记录开始的首次战胜首领、胜利场数、首领战胜利场数和胜场总回合；最险胜利按战后补血前的全队剩余 HP 比例保留，不追补旧档；隔离测试 VICTORY140_PASS，未做冷启动存档、窗口或自然全程验收，尚未提交',
      '14:02 一代 140 项清单本轮接续 051–058 同伴羁绊（共同参战、互救记录、搭档里程碑、首次互救对话、共同击败首领、伙伴称号、羁绊查看、羁绊回忆），负责 party_report、战斗确认、存档与手记页；这 8 项仍为待核，清单仍为累计完成 48 项、部分 1 项',
      '14:04 一代 140 项清单累计完成 56 项、部分 1 项：051–058 同伴羁绊新增验证，羁绊按胜场且同波曾站立的队员配对并整场去重，实际 HP 由零转正时按本波行动队员归属互救，波间整备只更新基线；首领、双向次数、首救和回救对白、1/5/15/30 场称号及回忆见手记羁绊页，不影响公会系统；隔离测试 BONDS_PASS，未验窗口、自然全程、冷启动或各复活技的具体行动来源，尚未提交',
      '14:12 一代 140 项清单本轮认领 059–064 营地夜谈（首宿夜谈、山洞夜谈、败后鼓励、首领前夜谈、章节夜谈、营地特殊事件），处理手记、休息交互与战败提示；这 6 项仍为待核，清单仍为累计完成 56 项、部分 1 项',
      '14:14 一代 140 项清单累计完成 62 项、部分 1 项：059–064 营地夜谈新增验证，首宿、洞穴、首领前、复苏添碗与败后再胜的夜话写入休整手记，战败回顾附上鼓励，章节夜谈在原有轮换之外新增已听篇目回看；隔离测试 NIGHT_PASS、RETRY_NIGHT_PASS、VICTORY140_PASS，退出时有 ObjectDB 警告，未验冷启动、窗口和自然全流程，尚未提交',
      '14:23 一代 140 项清单本轮认领 065–072 生态（栖息地索引、出没条件、天敌关系、稀有踪迹、群落遭遇、伏击征兆、季候变体、精英护卫），先查栖息地目录、图鉴与手记；清单仍为累计完成 62 项、部分 1 项',
      '14:27 一代 140 项清单累计完成 68 项、部分 1 项：065、066、068–070、072 生态新增，手记生态页列出入口与等级，向导按搜索定位特殊生物出现的驻点，双蝠与呼群有预警，普通驻点可选同页高阶护卫进行双敌战；静态检查 1984 个驻点均有不同编号的候选，隔离测试 habitat140b.log 核对索引、预览未移动、双蝠预警与水晶谷群落实际入战 enemies=2，无错误警告；067 天敌关系、071 季候变体未做，未验窗口、全驻点战斗和结算，尚未提交',
      '14:37 一代 140 项清单本轮认领 067、071、073–078（天敌关系、季候变体、昼夜切换、天气变化、昼夜遭遇、雨天影响、夜间视野、天气预报），查既有探索气候并补驻点变体；清单仍为累计完成 68 项、部分 1 项',
      '14:39 一代 140 项清单累计新增验证 73 项、已有 3 项、部分 1 项：067、071、075、076、078 新增，073、074、077 沿用既有探索气候记为已有；室外预报显示两段，季候按每轮昼夜轮换，护卫的昼夜与雨天速度变化、天敌减防只影响可选群落；隔离测试 climate140b.log、predator140a.log 均为双敌且无错误警告，未验窗口与自然长时切换，尚未提交',
      '14:42 一代 140 项清单本轮认领 079–083 隐职精通（隐职线索、隐职试炼、精通纪念、精通奖励、跨职业传承），先查职业页、职业规则与实际解锁路径；这 5 项仍为待核，清单仍为累计新增验证 73 项、已有 3 项、部分 1 项',
      '14:44 一代 140 项清单累计新增验证 75 项、已有 6 项、部分 1 项、待核 58 项：079 隐职线索、081 精通纪念新增，个人荣誉增加隐职分段线索、本人精通印记与当前加成；080 沿用沉塔礁试炼，082、083 沿用本人精通属性奖励与自由人、模仿师传承，不另发重复奖励；隔离测试 master140a.log 无错误警告，未验自然航行、练级与窗口，尚未提交',
      '14:52 一代 140 项清单本轮认领 017、084–089 套装（套装拆散提醒、套装识别、两件效果、完整套装效果、组合特性、套装收藏、缺件来源），核实套装数据与当前装备计算；017 仍为部分完成，084–089 仍为待核，清单仍为累计新增验证 75 项、已有 6 项、部分 1 项、待核 58 项',
      '14:54 一代 140 项清单累计新增验证 82 项、已有 6 项、待核 52 项：084–089 套装新增，017 套装拆散提醒补齐，清单不再单列部分完成；宁静村皮具及赛场重装按本人槽位识别，2 件、盾甲组合、3 件分别平加，个人荣誉列出全队现持收藏与缺件来源，赛甲不当作偷盗收集；隔离测试 sets140b.log 输出 EQUIP140_PASS，无错误警告，未验自然获取、窗口与实战平衡，尚未提交',
      '15:14 一代 140 项清单本轮认领 090–097 居民（好感变化、回访事件、居民委托、交付核对、委托奖励、居民近况、特殊谢礼、委托回顾），复用居民任务的正式来源和发奖门禁；这 8 项仍为待核，清单仍为累计新增验证 82 项、已有 6 项、待核 52 项',
      '15:16 一代 140 项清单累计新增验证 87 项、已有 9 项、待核 44 项：090、091、095–097 居民相关新增，092–094 沿用 SQ03/04/06/09 的居民委托、交付核对及报酬记为已有；按接取、完成、首次回访派生三档好感，剧情回忆附上近况、交付提示与回信；隔离测试 letters140a.log、return140a.log 无错误警告，未验自然全支线、窗口、冷启动，尚未提交',
      '15:24 一代 140 项清单本轮认领 098–103 藏宝（残图收集、拼图线索、宝图定位、宝藏挖掘、隐藏宝藏、寻宝手记），查三径寻宝、罗盘后续及挖掘入口；这 6 项仍为待核，清单仍为累计新增验证 87 项、已有 9 项、待核 44 项',
      '15:26 一代 140 项清单累计新增验证 90 项、已有 12 项、待核 38 项：100、102、103 藏宝相关新增，098、099、101 沿用三径寻宝的残图、合图与挖掘记为已有；手记按已开放路线列出世界入口坐标、商路箱方位和逐镇领取记录，领取罗盘后各镇可挖一处暗藏；隔离测试 trails140b.log 无错误警告，未验自然步行、窗口与冷启动，尚未提交',
      '15:34 一代 140 项清单本轮认领 104–109 机关（压板机关、顺序机关、机关重置、密室线索、密室探索、首开记录），核沙脊压板、顺序机关与秘室记录；清单仍为累计新增验证 90 项、已有 12 项、待核 38 项',
      '15:35 一代 140 项清单累计新增验证 94 项、已有 14 项、待核 32 项：105、107–109 机关相关新增（守水人井印顺序、手记线索、碑内密室三处调查及首开时长），104、106 沿用沙脊压板与复位记为已有；隔离测试 keeper140a.log 无错误警告，密室为碑内交互探索，未验窗口、冷启动或连续走图，尚未提交',
      '15:44 一代 140 项清单本轮认领 110–115 挑战（限回合、不用药、零倒地、不使用魔法、低等级挑战、挑战记录），核对战斗事件与战报持久化；清单仍为累计新增验证 94 项、已有 14 项、待核 32 项',
      '15:46 一代 140 项清单累计新增验证 100 项、已有 14 项、待核 26 项：110–115 挑战新增（限回合、不用药、零倒地、不使用魔法、低等级挑战、挑战记录）；首领可选战绩分项累计，原硬限时不变；默认 ≤5 回合、全波最高 ≤20 级、不用背包道具（含整备）、零倒地（含入场）、不施法，恢复中的战斗不授予；隔离测试 trials140a.log、trials_wave140a.log 无错误警告，未验自然击杀、实际波间换人、冷启动与窗口，尚未提交',
      '15:55 一代 140 项清单本轮认领 116–120 合成（稀有材料、配方发现、材料缺口、物品合成、批量制作），审计已有锻造和消耗品合成；这 5 项仍为待核，清单仍为累计新增验证 100 项、已有 14 项、待核 26 项',
      '15:57 一代 140 项清单累计新增验证 104 项、已有 15 项、待核 21 项：116 稀有材料沿用远古晶石等稀有掉落记为已有，117–120 新增（配方发现、材料缺口、物品合成、批量制作）；手记合成页列出 7 张消耗品配方，持有首项材料进入后发现，按掉落表标注来源，扣除保留库存后计算缺口，可选 1、5、10 份；修正首次页签未显示即读取及滚动区域最小尺寸；隔离测试 craft140c.log 无错误警告，仅验证无窗口布局，未验自然掉落和冷启动，尚未提交',
      '16:04 一代 140 项清单本轮认领 121–125 生活（钓点发现、鱼获记录、营地烹饪、食谱解锁、料理增益），查光点来源、鱼获和料理增益接入；这 5 项仍为待核，清单仍为累计新增验证 104 项、已有 15 项、待核 21 项',
      '16:16 一代 140 项清单累计新增验证 109 项、已有 15 项、待核 16 项：121–125 生活新增（钓点发现、鱼获记录、营地烹饪、食谱解锁、料理增益）；晶石洞穴、海角镇、世界树泉边可定时收竿，手记载录累计鱼获及余量，首次钓获解锁营地食谱，烹饪消耗一条鱼且仅强化下场战斗的首波；隔离测试 kitchen140c.log 无错误警告，未验另外两道菜的实战、冷启动与窗口，尚未提交',
      '16:24 一代 140 项清单本轮认领 126–130 烬堡复兴（城镇修复、商店恢复、居民返乡、复兴委托、世界变化回顾），避开白花、烽火和原有居民服务；这 5 项仍为待核，清单仍为累计新增验证 109 项、已有 15 项、待核 16 项',
      '16:27 一代 140 项清单累计新增验证 114 项、已有 15 项、待核 11 项：126–130 复兴新增（城镇修复、商店恢复、居民返乡、复兴委托、世界变化回顾）；烬堡东市在火将战后可交付 2 顶帐篷搭棚、1 间小屋迎回药商青禾，迷宫探索页追加按阶段回顾；隔离测试 market140a.log、marketwalk140b.log 无错误警告，未验窗口、冷启动和自然全剧情，尚未提交',
      '16:34 一代 140 项清单本轮认领 131–135 五人个人事件（星野个人事件、塞拉个人事件、艾吉斯个人事件、索尔个人事件、格雷夫个人事件），营地可选个人事件，区分自动夜话；这 5 项仍为待核，清单仍为累计新增验证 114 项、已有 15 项、待核 11 项',
      '16:35 一代 140 项清单累计新增验证 119 项、已有 15 项、待核 6 项（008 及 136–140）：131–135 专属新增（星野个人事件、塞拉个人事件、艾吉斯个人事件、索尔个人事件、格雷夫个人事件）；「围炉谈心」独立于原有夜话与物资，当前分队中存活的成员可选个人事件，首次选择落档后可从营地或手记回看；隔离测试 conf140a.log 无错误警告，未验冷启动与窗口，尚未提交',
      '16:40 一代 140 项清单本轮认领 136–140 纪念（首通纪念、五人合影、隐藏致谢、彩蛋线索、通关纪念册），衔接通关手记和旧档；这 5 项仍为待核，清单仍为累计新增验证 119 项、已有 15 项、待核 6 项',
      '16:43 一代 140 项清单累计新增验证 124 项、已有 15 项、待核 1 项（008）：136–140 纪念新增（首通纪念、五人合影、隐藏致谢、彩蛋线索、通关纪念册）；隔离测试 album140b.log 模拟终章通关，首次记录 4:27:43 且重复标记不覆盖，END 的五张人物图留言、隐藏致谢、返回 END 和手记入口通过；另修复未访问工坊时的孤立控件，craft140d.log 复测无报错或泄漏提示，尚未提交',
      '16:43 一代 140 项清单续核 008 伤害区间，按现有战斗公式显示基础参考，不调用扣费或随机结算；008 仍为待核',
      '16:45 一代 140 项追加清单 008 伤害区间完成，累计 125 项新增验证、15 项已有、0 项待核（不重复计入此前 76 项）；按现有战斗公式显示单体普攻面板的基础参考，不含排位、元素和特殊武器等最终修正；隔离测试 range140a.log 输出 TACTICS_PASS，未做全流程桌面验收，尚未提交',
      '16:46 一代 136 首通纪念跨周目补验：发现 NG+ 重置整本手记后会丢失首通时长，已改为从所选星标档仅继承该字段；隔离测试 plus140a.log 进入周目 2 后再通关，分别保留 4:27:43 与空记录，无报错，尚未提交',
      '16:49 一代 136–140 纪念联动复核，不增加计数：归属 gdscripts/scene/ui/textScroll/story_roll.gd，关闭纪念册后焦点归还原入口；隔离测试 end140c.log 用第 30 槽终战前旧档实际走图、野战并手动击败混沌言昭，END、五人图及隐藏致谢、返回焦点、满槽覆盖第 30 槽并保留其他 29 槽均通过，输出 WRITE_PASS；endcold140a.log 新进程从标题读回大陆，星标、次数 1、手记首通 4:54:31 一致，输出 COLD_PASS；两次通过日志无错误警告，未做窗口画面或听感验收，尚未提交',
      '16:59 一代开局联动复验，仅追加证据，不新增计数：隔离测试 voyagebellnew140a、voyagebellnames140a 从标题选角确认，默认名和自取名（同名、方括号及第五人晴川）均通过序章上滚、暂停继续、自然结束且只进入一次大陆；开局为 1500 金、恢复药/以太/不死鸟之尾/解毒药/眼药各 5、帐篷 3，五人各 5 件装备逐件卸下重装，四种起始魔法已启用且 MP 足够；扣除 50 金和一瓶药后存档，进出村未重复发放；voyagebellcold140a 误选第 1 槽旧档（500 金、空包），已终止该隔离脚本；voyagebellcoldnames140a 在新进程中读取实际新增的第 2 槽再进村，姓名、1450 金、剩 4 瓶药、装备及魔法正确，输出 COLD_PASS；三次通过日志无错误警告，未实窗，尚未提交',
      '17:07 一代休息点与 Boss 前补给覆盖检查，仅追加证据：隔离测试 restcheck140a.log 逐一加载 18 张地图，检查实际节点、坐标和小地图提示，统计为 17 处泉、16 处营地，输出 ALL_REST 18 0 PASS，无警告错误；交叉核对 json/story/story.json，序章至 12 章均有覆盖，15 个 encounter_id 节拍的同图有补给；这不代表已逐场步行验证可达性或支线覆盖；交接记录写明用户本轮先看候选，只提案、不扩开发范围，尚未提交',
      '17:10 一代回复泉帐篷与小屋实测：隔离测试 spring140tent、spring140cottage、spring140cancel 三次从第 30 槽终战前档步行至非之世界南桥回复泉；分别点击帐篷、小屋，均复苏 3 人、清除 1 项异常，HP +4342、MP +468 至全满，仅扣除对应物资 1 件，金币、另一物资和正式存档不变；Esc 取消未改动队员、金钱、背包、手记，并解除对话锁；无错误警告；候选初筛中 05 战斗反馈调速、28 改键、30 评级已有，06 受击闪烁、10 败因、24 装备预览部分或主要已有，未新增，尚未提交',
      '17:16 一代后续计划更新：用户将后续功能范围封顶为 275 项，完成后先对近日新增内容做 100 轮完整回归，再从新游戏至结局做 100 次全流程，发现问题修复复验；当前两轮正式计数均为 0/100，此前的分段脚本及单点隔离验证不计入；下一步先处理候选 02 配方追踪，尚未完成',
      '17:18 一代候选范围确认：后续候选上限 275 项，含此前提出的 50 项，旧 76 项和 140 项单列，已具备的不重做；275 不是已定稿的条目数，没有新增第 51 项以后的条目；当天仍按时提交推送，未完成部分等用户下次通知；待全部开发后再开始两阶段各 100 次验证，不把旧快照、跳章节或零散单项测试折算成整轮',
      '17:19 一代候选 02 配方追踪完成：修复 JSON 份数浮点与运行期整数匹配；隔离测试 pin275b 中未发现配方禁止追踪、保留库存、缺口、齐料、制作、取消、异常记录过滤均通过；pincold275 新进程从标题读取第 30 槽，分队页显示万灵药×5 缺远古晶石×1，合成页恢复正确配方和份数；仅为隔离验证，不计入两轮 100 次，尚未提交',
      '17:20 一代候选 03 开始核对：按实际大陆已开放地标与当前难度查询材料线索，归属随行工坊 field_workbench.gd；目前仅记录开工，尚无完成或测试通过的记录，尚未提交',
      '17:28 一代275 候选当天范围小结：当天实际新增或完善共 9 项（含候选 02，不把此前的 76 项和 140 项重复计入）；01 商店误售找回已在 33f4d63e6 实现，04、05、10、15、26、28、34 等优先复用已有功能；其余等用户下次通知，正式两轮 100 次尚未开始',
      '17:28 一代候选 03 材料出没地点完成：合成页按难度、可见入口和正式物种池，匹配大陆坐标或地图内部并避开安全区；地标只作方向参考，不保证掉落，也没有自动寻路；routes275e 通过，终章档中级、高级覆盖 9 种材料，初级 7 种，未查到的不编造；未逐个实走刷出',
      '17:28 一代候选 21 休息提醒：按进程开启时长，每小时在行走时提醒，可随队员提醒静音，优先显示伤势、敌人和缺药警告；break275a 模拟到期、静音和防重复通过，未实际等待一小时',
      '17:28 一代候选 22 敌方异常剩余：战斗指令中按本人行动、停止机会、咒术睡眠量表分开呈现；测试 b 在终战模拟异常，混乱 2、停 1 次、睡眠 75%、解除后隐藏等检查通过',
      '17:28 一代候选 25、29 章节完成度与对话搜索：章节线索显示主线百分比，与已开放支线分列；回忆支持对已解锁文本整段查询；final275search275 覆盖 13 章比例、命中、无匹配和清空恢复，检查通过',
      '17:28 一代候选 33 魔法收藏：魔法页可用 F8 将本人当前分类的已学法术收藏置顶；favorite275a 验证顺序、焦点、分人记录、序列化和不耗魔，检查通过',
      '17:28 一代候选 43 目标距离：展开小地图并手动追踪标记时，显示方向及直线距离；distance275a 检查通过，未实现自动寻路',
      '17:28 一代候选 46 换装撤销：装备页可用 F8 撤销本人上次换装或全卸，保留 Ctrl/⌘+Z 整页还原；undo275a 因数值类型比较差异失败，undo275b 改为逐物品核对数量后通过',
      '17:29 一代当天收尾与推送前状态：最终隔离副本与本轮 64 个运行文件（47 个脚本、17 份 JSON）逐字节一致；开局流程、终战前档实战到 END 与纪念册、新进程读档三段分段验证均通过，无错误警告；这不是完整通关轮次，也未做窗口或听感验收，功能回归和完整通关仍均为 0/100；记录计划 17:35 之后提交并推送，写下时尚未提交',
      '17:37 一代跨功能冷读补测：用户将收尾时间由 17:35 改为 17:40；linkedwrite275 在同一存档保存暗道追踪、万灵药×5 配方追踪和塞拉复苏魔法收藏，linkedcold275 新进程读档核对方向距离、材料缺口与出没地点、回忆查询、章节线索和法术置顶均通过；直接退出时的音频等待由测试帧上限参数引起，去除后退出干净，未改动音频或其他生产代码',
      '17:40 一代截止时间再延至 17:50：用户继续延长当天开发，此前 17:35、17:40 的截止时间均作废，剩余候选仍等用户通知；追加核对候选 50 跨周目名人堂',
      '17:40 后 一代候选 50 跨周目名人堂：按同一存档传承，仅记录本周目首次通关的难度、时长、讨伐种数、倒地与逃走；hall275a 模拟新旧星档继承及重复通关均通过，旧档不推算缺失历史',
      '17:40 后 一代候选 37 单次战绩榜：按单目标实际血量变化记录普攻、魔法伤害和治疗，仅胜场更新，允许并列；peak275a、peakcold275a 覆盖野战、终战至 END、纪念册、星档与重启读档，检查通过',
      '17:40 后 一代候选 12 怪物掉落收集进度：只记录正常掉落且实际入包的不同物品，卖掉后仍保留，不从旧档库存推断；drop275a 模拟满包、剧情赠品、重复及售出，real275a 将隔离野战掉落固定为狼皮并正式入包，realcold275a 重启读档后记录仍在',
      '17:40 后 一代候选 49 人物关系图：羁绊页按角色表顺序显示人物关系图；graph275a 覆盖同波胜场、改名、首次救援及互救对白、单向救援、未相遇隐藏，均通过',
      '17:40 后 一代候选 08 背包自定义排序：普通背包可用 F7/F8 交换相邻显示项，整理时恢复默认，重要物品不手排；order275a 验证边界、往返移动与焦点、库存不变、存档数据回读和恢复默认，均通过；以上均为隔离或模拟验证，写入记录时尚未提交',
      '17:49 一代候选累计 14 项与冷读复核：275 候选当天累计实际新增或完善 14 项；last275a 终战战败，未进入存档环节，rested275b 改在隔离档终战前回满队伍后，野战固定掉落、终战、END、纪念册与星档写入通过；lastcold275b 新进程核对背包顺序、掉落、人物关系图、单次榜和名人堂均通过，没有调整正式战斗难度；用户将当天截止时间再延至 18:00，届时停止开发并提交推送，写入时尚未提交',
      '17:56 一代截止时间再延至 18:10，候选累计 20 项：用户将当天统一停止开发和提交推送的时间由 18:00 延至 18:10；275 候选当天累计新增或完善 20 项；候选 18 酒馆情报、30 通关评级、48 增益倒计时已有相应入口，不重复计数',
      '17:56 前后 一代候选 19 纪念品收藏：旅途手记以持有物和交付标记回顾 12 件纪念品，未获得的不揭示名称；souvenir275a 发现 JSON 数值编号与文本编号不一致，修正后 souvenir275b 验证空档、持有、交付、未得隐藏及 5/12 进度，均通过',
      '17:56 前后 一代候选 24 商店试穿：商店装备预览显示换装后的套装变化；try275a 验证切换五名队员、皮夹克激活护身及整套安心，金币、库存和已穿装备均未改变，检查通过',
      '17:56 前后 一代候选 42 暗门提示：队员提示新增暗门线索；door275a 在烬堡及沙月贫民区实际地图中验证，距离远、被遮蔽或未获线索时不提示，走近已解锁的暗门时提示一次，检查通过',
      '17:56 前后 一代候选 35 自动辅助优先级：默认先救低血队员，开启设置后优先解毒；priority275a 用终战模型与设置开关验证缺药回退、还原优先级与序列化，均通过',
      '17:56 前后 一代候选 16 营地赠礼：围炉谈心后可自愿手作赠礼，每人按所选选项留下一种纪念；gifts275a 验证五人各两种选项、重复点击保护、分队回看与不扣库存，均通过',
      '17:56 前后 一代候选 31 弱敌退散：默认关闭，仅对大地图随机战生效，须图鉴已讨伐、队长等级超出地区等级且收益归零才会退散；repel275a 在大地图实测遇敌槽满后清零、未切入战斗、金币不变，首次遭遇、剧情来源和首领战均保留；以上均为开发侧隔离或模拟验证，写入记录时尚未提交',
      '17:56 后 一代候选 07 大字对白：探索对白原字号 28，新增大字 34（回顾 32），长句随内容向上扩展；font275a 发现原字号长句高 160，超过可用的 113，修复后 fit275a 验证普通与大字均能容纳，切回普通正常；战斗对白使用独立布局，此时未更改，测试用超长台词在原战斗框为 120/119，未作真机目视验收',
      '17:56 后 一代候选 14 职业精通头像框：按正式职业精通条件给队伍头像加金框和星标；frame275a 因测试变量重名、frame275b 因沿用刷新前的引用未得到有效结果，frame275c 重取记录后验证白魔 19 级无框、20 级金框、自由职业恢复原框，星标在头像框内且不截获鼠标',
      '17:56 后 一代候选 11 稀有悬赏：每个地区每周目可领取一次 100 G 稀有悬赏；contract275a 在水晶谷第 8 驻点实战双蝠，实收 280 G（含悬赏 100 G），并验证重复提交不加奖、钱包已满时保留资格、移除挑战标记不发奖，手记及序列化均通过',
      '17:56 后 一代候选 40 驱魔香：用 1 枚烟雾弹制作，可抵消 3 次大地图普通暗雷；incense275a 发现剩余次数在读回时丢失，改用字符串键并限制上限，incense275b、incense275c 因测试等待时机未能完成，incense275d 验证物资保留、双击、防重复消耗、弱敌免费退散、次数递减、读回及第 4 次进入战斗，均通过；以上均为开发侧隔离或模拟验证，写入记录时尚未提交',
      '18:05 一代候选 07 补核：战斗对白字号仍为 28，首句开始后按实际边距计算最低高度，长句才扩框；allfit275a 验证战斗长句 120/126、默认 160/166、大字 196/202、切回普通 160/166，均通过，解决此前战斗长句 120/119 的溢出',
      '18:05 后 一代候选 23 掉落折叠与综合冷读：随身设置可折叠已入包过的普通掉落，保留详细收据与悬停清单；fold275a 模拟重复掉落、首次获得、重要物品与满包，结果正确；combined275b 野战通过但终战战败，combined275c 用隔离档固定野战掉落、预置设置，并在终战前回满队伍、补 8 件复活道具后，实战到 END 与通关写档通过；combinedcold275c 独立进程读档核对背包排序、掉落、羁绊、战绩、名人堂、赠礼、悬赏、驱魔香余次及四个开关，均通过；未修改正式战斗数值，写入记录时尚未提交',
      '18:08 一代当天收尾，候选累计 25 项：275 候选当天累计完成或完善 25 项；最终隔离副本与本轮 74 个运行文件（55 个脚本、19 份 JSON）逐字节一致；动态序章、五人开局及返村、纪念品收藏、整点提醒、背包排序及清理、两图暗门和救援顺序分段检查均通过，未见引擎错误或警告；仅为桌面 Godot 无头分段测试，未做窗口、听感及不间断全流程验收，近日新增回归和完整通关仍均为 0/100，未完成部分等用户通知',
      '18:10 一代本批成果已提交并推送：提交 b12b9a74b「完善一代桌面战斗、探索、工坊、旅途手记与通关纪念」，共 77 个文件；连同此前 63 个本地提交一并推送，远端 codex/world-20261215 与本地一致，前述各条「尚未提交」的内容至此均已入库',
      '20:52 一代夜间续开发：用户通知一代继续开发，至上海时间 12 月 25 日 00:00 停止，届时提交并推送本轮自有代码，剩余等用户通知；以 18:10 已推送的 25 项（b12b9a74b）为基线，沿原候选清单去重，275 项封顶，不涉及二代和移动端；先核对候选 47 装备调拨，写入记录时尚无新增完成项',
      '20:59 一代候选 47 装备调拨完成，候选累计 26 项：装备页按 F7 可按当前焦点部位选择同队队友，预览交换结果后确认，支持空位转交；沿用正式职业与副手资格，不经背包中转，双人写齐后只发一次库存通知；exchange275a、exchange275b 隔离实测通过，后者验证键盘切换部位、空位、两件互换、库存不变、每笔只通知一次，以及拒绝旧请求和分队外队员；下一项为候选 39 试接原出口；写入记录时尚未提交',
      '21:03 一代候选 39 固定脱出绳进行中：范围为固定洞穴脱出绳，不扣库存、不提供恢复、不绕过剧情锁；复用原传送回调，深层晶石洞穴营地回山洞，始源神殿泉边回大陆；rope275a 第一段成功，第二段因测试寻找不存在的神殿睡眠营地而失败，已改泉边入口和测试并重跑，写入记录时未计入累计',
      '21:05 一代候选 39 固定脱出绳完成，候选累计 27 项：rope275b 在深层营地和始源神殿泉边实按两次，先回山洞再回大陆，按钮在窗口内、库存无变化，通过且无引擎错误或警告；5 个运行脚本与隔离副本一致；写入记录时尚未提交，按用户指示到 00:00 统一提交推送；近日新增回归和完整通关两轮各 100 次均未开始',
      '21:10 一代候选 17 营地组合对白完成，候选累计 28 项：原有章节夜话与首次互救对白之外，补上五人固定搭档的营地组合对白，共 10 组，沿用羁绊胜场和本周目营地记录；pair275a 隔离实测通过，验证每晚最多一组、泉水不解锁、10 组不重复、存档读回、历史轮替后回看、改名和分队隐藏，无错误或警告；其中羁绊、泉水与后续多晚休整为模拟；候选 32 训练场核对为竞技场接待处已有的训练单挑，复用不计数；写入记录时尚未提交',
      '21:19 一代核对候选 13 专武成长：原有五件个人装备已有绑定、职业与专属战斗效果，本项补本人持装获胜的周目成长，沿用正式授权，训练不参与；写入记录时尚未完成，不计入累计 28 项',
      '21:22 一代候选 13 专武成长完成，候选累计 29 项：统计五件专属装备由本人实际装备并获胜的场次，只计大地图暗雷、场景明怪、剧情战和栖息地的胜利；本周目满 3、10、25 场分别加 1、2、3 点，不叠加，四件武器加攻击或魔攻，神圣神盾加物防；growth275a 隔离实测使用预置五人专属装备和 2 胜的旧档，实战击败狂暴寄居蟹后五件均到 3 胜，存档读回和荣誉页通过，并逐件核对 2、3、10、25 场的实装与预览、卸下后不加成，无引擎错误或警告；未覆盖装备的自然获取；写入记录时尚未提交',
      '21:26 一代核对候选 20 通关后自由探索：free275a 从真实通关档进入大地图，4 个物理帧内的移动未通过“大于 16 像素”的断言；测试已改为每个方向 20 个物理帧并打印位移，排队重跑，写入记录时尚无结果；若确认自由行走与存档可用，则沿用已有功能、不计数，否则继续诊断；累计仍为 29 项，尚未推送',
      '21:30 一代候选 20 通关后自由探索核对完成，属已有功能、不计新增：free275b 冷读真实通关存档进入大地图，实按右移 20 个物理帧，横坐标从 320 移到约 375.4，可正常行走；可存档、星标、通关次数和纪念品均符合预期，无错误或警告；累计仍为 29 项',
      '21:35 一代候选 27 损坏存档导入时另存有效记录完成，候选累计 30 项：读档页导入的 JSON 可解析但部分记录损坏时，仍整份拒绝导入，确认后可把预检通过的非空记录另存到独立目录，下次导入时定位到该副本；限 8 MiB、30 份以内，无法修复被截断的文件；rescue275a 在隔离环境的真实读档页验证 1 份有效加 2 份损坏、取消、确认、原文件与当前存档不变，全坏、全好或空清单不弹窗，以及手动导入副本，无错误或警告；未实测系统原生文件选择器；写入记录时尚未提交',
      '21:35 一代候选 36 末波清场立绘放大进行中：末波清场时立绘短暂放大，已接入战斗反馈脚本，尊重减少闪烁与倍速设置；focus275a 只测第一个敌人，未观察到缩放，已改为逐帧检查全阵型；focus275b 因测试脚本变量重名出错，已修正，待查看 focus275c 结果；写入记录时未计入累计 30 项，午夜前不提交、不推送',
      '21:38 一代候选 36 末波清场立绘放大完成，候选累计 31 项：focus275c 逐帧复核全阵型，实战两只狂暴寄居蟹，终击时可见立绘从原比例放大到 1.32 倍再回到 1.0，专武结算正常，无错误或警告；仅做无头逐帧检查，未做桌面目视验收',
      '21:42 一代六项候选查重，沿用已有功能、不计新增：01 商店一键出售选单、18 晨辉酒馆淡麦酒石径情报及宝箱进度、30 冒险统计评级、41 沼泽三层守箱伏击（箱内守卫，不另设新怪种）、44 铁矿窟一层与三层双向升降机、45 深渊补给层游商与锻造；以上仅为源码核对',
      '21:46 一代候选 38 搭档合击进行中：共同取得 5 胜后，每战首个符合条件的普通单体攻击由搭档同步踏步，威力 125%，不额外消耗行动；tandem275a 用预置羁绊的隔离环境验证 4 胜不触发、5 胜时跳过无法行动者、不可重复领取、人物关系图说明和野战实际触发一次，均通过；随后改为保留原有吸收、反弹等提示，写入记录时待查看 tandem275b 复测结果',
      '21:47 一代候选 38 搭档合击完成，候选累计 32 项：tandem275b 实战中星野与塞拉并肩一击触发一次，原目标、180 伤害和击倒信息保留，终击还原通过，无错误或警告；下一步核对候选 09 战败页返回战前，写入记录时该项尚未改代码；本轮改动未提交、未推送',
      '22:11 一代候选 09 战败页返回战前与候选 48 增益倒计时完成，候选累计 34 项：候选 09 为正式剧情战保留本次进程内的战前快照，bossback275a 从第 30 槽走到混沌言昭，模拟全员倒地和消耗，验证换档后旧按钮被拒、战前金币、背包及五人 HP/MP 恢复、正式存档不变、可再次交战；候选 48 接入 5 种增益的倒计时，buff275a 在实际野战中预置庇护、凯歌、疾影、神盾、要塞，验证状态行和提示从 2 到 1 再到消失；两份日志均无警告或错误；原 50 项候选中 34 项新增或完善、16 项沿用已有功能；两轮正式全量测试均为 0/100',
      '22:16 一代夜间合并复测结束：用预置的终战前存档和补给实战，野战掉落折叠、混沌言昭、字幕、END、通关写档与冷启动读回通过；matrix275a 因临时脚本缺少辅助函数未完成，补齐后 matrix275b 对五人 20 种有向组合完成 100 个断言，均通过，库存不变；另一组选角改名、开场滚动与暂停、发放及消耗后往返通过，其首次冷读因隔离目录设置有误不计入，修正后复读第 2 槽并进入村庄通过；以上均为分段测试，正式新增回归和从头通关仍各为 0/100；下一轮优先交叉复核旧档与换装撤销、调拨，以及营地赠礼与夜话共存；写入记录时改动未提交，午夜前不推送',
      '22:19 一代两项交叉回归通过：undogear275a 实际卸下武器、用 F7 转交唯一的皮夹克后，F8 和 Ctrl+Z 不会复制装备或改动库存，归还后用 ⌘+Z 可恢复整套；pairgift275a 误选了已倒地的塞拉，核对后确认正式界面只允许与存活同伴交谈，pairgift275b 改为先对五人赠礼再模拟倒地，实按帐篷后补足模拟的多夜记录，验证 10 组对白与 5 份赠礼共存、探索快照恢复及分队回看；通过的日志无错误或警告；未新增候选条目，也不计入全量轮次；写入记录时建议下一轮查合击在多波次、受控和减闪下的表现，以及损坏存档副本与锁定存档的互斥',
      '22:29 一代三组隔离检查通过：lockrescue275a 验证首槽锁定时不弹出恢复提示，末槽锁定时不能导入副本，解锁后可以导入，锁定期间正式存档文件不变；control275a 注入混乱、石化、睡眠、停止四种状态，验证受控者不能出手或配合，模拟战报换波后合击次数不重置，减闪设置下实战合击一次，立绘保持 1.0 倍，专武正常结算；guardtimer275a 在野战中调用正式防护结算，预览、未命中和非物理攻击都保留神盾，首次物理命中后图标和文字及时消失，凯歌保留，第二击不再被挡；本次没有实际打多波战斗，也不计入整轮测试，候选累计仍为 34 项；写入记录时建议下一轮检查实际多波战斗、读档重试和训练场奖励隔离',
      '22:39 一代三组隔离测试通过：duowaves275a 将野战遭遇预置为两波，实打两波并按整备继续，合击仅在首波触发一次，终击仅在末波放大至 1.32 倍后复位，五件专武各只增加 1 胜；training275a 直接建立正式训练会话（未经过接待处），纳哈特单挑森林狼获胜后返回竞技场，金币、物品、专武胜数和羁绊均无变化；loadinstead275a 在终战模拟团灭后选档重读，紧接着投递旧的“回到战前”按钮事件，仍正确聚焦第 30 槽并返回大陆，金币、物品、剧情与正式文件一致；本次未新增计数，候选累计仍为 34 项；写入记录时建议下一轮核对失败路径，如恢复副本时遇到文件变动、读档页退场、旧个人装备成长与职业资格',
      '22:48 一代坏档恢复与旧专属装备两组隔离检查通过：stalerescue275a 复核坏档恢复窗口开启后源文件被替换的情况，仅按已预览的记录写入独立副本，新的源文件保留；页面已排队销毁时，迟到的确认不会创建目录，现有存档保持原样；oldjobs275a 在第 30 槽预置 5 件专属装备，核对异常旧字段、超大胜数封顶、串用角色、非法职业与过期预览拒绝、恢复原职业后的加成，以及字符串胜数拒绝；日志无警告或错误；写入记录时建议下一轮交叉核对本批开关、收藏与成长在真实新周目重置和普通读档之间的隔离，并先核对其正式保留规则',
      '22:58 一代新周目与原通关档隔离检查通过：ngcarry275a 使用克隆的通关存档，腾出一个隔离槽并预置专武 25 胜、夜话、收藏与设置，实际按下新周目，先取消再确认，旅途记录只继承源档的 keepsakes，新周目写入第 30 槽；ngback275a 在独立进程中先读第 30 槽确认为周目 2，再注入不同的成长记录后切回第 29 槽原通关档，周目 1、星标、专武 25 胜、夜话、收藏和设置均恢复；日志无警告或错误；候选累计仍为 34 项，两轮正式全量测试均为 0/100；写入记录时建议下一轮检查源档开始新周目时存档槽已满、装备交换弹窗旧请求与换档等实际边界，午夜前不提交推送',
      '23:09 一代修复装备调拨同帧取消仍转交的问题，满槽新周目检查通过：ngfullnight275 在 30 个存档槽真实占满时，从通关档开启新周目，未进入覆盖确认，存档和剧情均不变；stalegear275a 向调拨弹窗在同一帧发送取消和确认按钮信号，复现了取消后皮夹克仍被错误转交的问题，cancelcheck275a 证实取消信号先到、但窗口此时尚未隐藏；equipment_page.gd 现在收到取消信号后立即断开本次确认；stalegear275b 复测换档、换部位、目标装备已变和同帧取消，均未调拨，正常确认仅执行一次；undogear275b 复测 F8 与整页还原通过；通过的日志无警告或错误；候选累计仍为 34 项，写入记录时改动未提交；建议下一轮复核恢复副本的同帧取消、同分队切换及入口关闭后的异步交互',
      '23:21 一代修复隐藏窗口后旧确认仍生效的问题：switchgear275a、hiderescue275a 手动隐藏窗口后在同一帧投递旧的确认信号，复现了装备调拨仍生效、存档恢复仍写出副本的问题；equipment_page.gd 与 load_save_mail_export.gd 改为确认时先核对窗口可见且未排队销毁，再主动关闭；复测换角色、分队、隐藏、取消与连按，交付和写副本均只发生一次或被正确拒绝；3500 帧硬截止的一组日志在测试通过后出现音频释放警告，去除帧截止并沿正式退出流程重跑后，lockrescue、stalerescue、switchgear、stalegear 四组均正常退出且无警告或错误，音频代码未改；候选累计仍为 34 项',
      '23:28 一代收尾时间提前至 23:30，原 50 项去重核对完成：用户将本轮收尾时间从午夜提前至上海时间 12 月 24 日 23:30；原 50 项中，日间完成 25 项，夜间新增或完善候选 09、13、17、27、36、38、39、47、48 共 9 项，沿用已有实现 16 项；275 项为上限，无新增候选；20 个运行文件与隔离副本一致，3 份 JSON 解析正常；两轮正式全量测试仍均为 0/100，尚未完成手动桌面验收；余项等用户通知',
      '23:30 一代夜间成果已提交并推送：提交 d59581674「完善一代桌面剧情战恢复、双人合击、专武成长与营地探索等九项功能」，共 22 个文件（20 个运行文件和 2 份文档）；远端 codex/world-20261215 与本地一致，20:52 以来各条夜间记录中「未提交」的代码改动至此均已入库',
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-game-v1-dec23-night',
    version: 'game-2026-12-23-night',
    date: '2026-12-23',
    title: '一代 12-23 晚间：休整建议、旅途手记、营地夜话、商店保护与战斗辅助等 25 项追加',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🌙',
    tagType: 'info',
    description:
      '依据 codex/world-20261215 分支提交记录与 docs/CODEX_2026-12-23.md 整理。21:03 用户追加休整建议：营地和回复泉按队伍伤势、异常和现有物资提示选择。随后晚间追加一代桌面 25 项（战斗与结局 9 项、探索与手记 10 项、商店与换装 6 项），21:06–21:32 共 5 次提交。另于 20:40 在 antigravity 分支新增 configs/ 完整配置，已在配置文件页展示。晚间增量保留在本地 Codex 分支。',
    highlights: [
      '21:06 营地和回复泉按实际伤势与库存给出休整建议',
      '21:28 串联旅途手记、营地夜话、商店保护、战斗辅助与通关荣誉',
      '21:29 手记按角色核对魔法快捷格，逐项管理补给目标和装备锁',
      '21:31 道具店合并手填补货单，实时显示实付总价与金币缺口',
      '21:32 一键出售前核对可售库存、保护数量和实际入账',
      '20:40 新增 configs/ 完整配置（14 份 JSON + 3 份 MD）'
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' },
      { label: '配置文件', path: '/vble/configs', icon: '🗂️' }
    ]
  },
  {
    id: 'up-game-v1-progress-2026-12-23',
    version: 'game-2026-12-23',
    date: '2026-12-23',
    title: '一代基本完成：主线收尾、桌面端打磨与体验中心 Wave 1–17',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '📗',
    tagType: 'success',
    description:
      '依据游戏仓库提交记录与共享排期整理。今天确定一代在第 30 章最终 Boss 胜利后收尾；混沌言昭终战后播放制作名单和终曲并以 END 收尾，确认五人姓名和外观后播放动态序章。随后补齐通关档只读回看、序章与片尾分段跳转/暂停/倍速记忆、存档筛选、通关纪念卡导出、新游戏补给与开局装备、各章固定营地和回复泉、游戏辅助齿轮，并按章节完善主线引导。体验与辅助中心完成 Wave 1–17，共 67 项新功能/升级与 202 张无损像素配图。二代于当天暂停，完整开发仍暂停。',
    highlights: [
      '09:53 终战后播放制作名单和终曲，以 END 收尾；09:55 新增动态序章',
      '新增通关纪念卡导出（可编辑题词、署名或隐名）',
      '新游戏另赠 1000 G 与五类基础补给各 5 个，五人穿戴通用基础装备并免费学习四种基础魔法',
      '各章及主线 Boss 战前增设固定营地和回复泉',
      '16:19 开发者房间鸣谢碑藏入五人旧约与通关后的二代预告',
      '详细内容见「一代开发进度纪要」独立页面'
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' },
      { label: '二代《星海方舟》', path: '/vble/v2', icon: '🚀' }
    ]
  },
  {
    id: 'up-game-v1-batch-dev-2026-12-21-22',
    version: 'game-2026-12-21~22',
    date: '2026-12-22',
    title: '一代近期：三大模块批量图文开发与世界探索并行（12-21 ～ 12-22）',
    category: 'system',
    categoryName: '一代游戏开发进度',
    icon: '🗓️',
    tagType: 'info',
    description:
      '依据游戏仓库提交记录与共享排期整理。12-21 星辉研习院、冒险者公会、体验与辅助中心完成 47 批定时开发，新增 282 套图文交互功能与 846 张原创像素配图；12-22 继续完成 Batch 48–61 共 14 批，新增 84 套图文功能与 252 张配图。世界分支同期并行开发世界探索玩法，12-22 夜间提前收尾，第 44 至 47 批共 8 项玩法、24 关推送到世界分支。',
    highlights: [
      '12-21：47 批，+282 套图文功能，+846 张配图',
      '12-22：14 批（Batch 48–61），+84 套图文功能，+252 张配图',
      '世界探索：12-22 夜间第 44 至 47 批共 8 项玩法、24 关'
    ],
    relatedLinks: [
      { label: '一代开发进度纪要', path: '/vble/v1-progress', icon: '📗' }
    ]
  },
  {
    id: 'up-portal-section-anchor-cross-volume-2026-12-14',
    version: 'portal-2026-12-14-b',
    date: '2026-12-14',
    title: '门户阅览室：中文序号章节与跨卷 §／附录引用跳转补全',
    category: 'ui',
    categoryName: '门户阅览与交互',
    icon: '🔗',
    tagType: 'success',
    description:
      '补全白皮书阅览室的章节跳转：用「一、」「九、」等中文序号的二级标题现在也生成稳定锚点 wp-sec-N；正文中的「§五」「第五节」「第七节」在对应标题存在时可点击并滚到该节。同一编号同时出现在条目小标题时（如 VOL.22「### 9. 马平瓜里」与「## 九、」），锚点优先落到二级标题和中文序号章节。紧跟跨卷白皮书链接后的「§N」，或写在该链接文字里的「§N」「附录 X」，会打开目标卷并滚到对应节或附录；目标卷没有对应标题时保持原样。另修正带章节锚点的深链偶尔因加载提示消失、页面上移而停在目标节下方的问题。',
    highlights: [
      'VOL.18「九、门户站点对照」等中文序号章节可用 §9 或 #wp-sec-9 直达',
      '「§五」「第五节」「第七节」等写法可点击跳转',
      'VOL.25 → VOL.08 §10、VOL.19 → VOL.18 §9、VOL.02 → VOL.23 附录 D 等跨卷引用落到目标节',
      '同号条目小标题不再占用章节锚点'
    ],
    relatedLinks: [
      { label: 'VOL.18 §9', path: '/vble/docs/18_MULTI_PHASE_BOSS_SKILLS#wp-sec-9', icon: '📖' },
      { label: 'VOL.24 第五节', path: '/vble/docs/24_SCENE_GENERATION#wp-sec-5', icon: '📖' },
      { label: 'VOL.08 §10', path: '/vble/docs/08_SYSTEM_ARCHITECTURE#wp-sec-10', icon: '📖' }
    ]
  },
  {
    id: 'up-portal-section-anchor-2026-12-14',
    version: 'portal-2026-12-14',
    date: '2026-12-14',
    title: '门户阅览室：卷内 §／附录引用可跳到对应标题，锚点按章节号稳定生成',
    category: 'ui',
    categoryName: '门户阅览与交互',
    icon: '🔗',
    tagType: 'success',
    description:
      '对齐《25_MASTER_GAME_DESIGN_DOCUMENT.md》§8 已写明的阅览室限制：原先标题临时标成 wp-heading-N，增删标题后编号会变，点「§」不能指望滚到那一节。现按标题中的章节号／附录字母生成稳定锚点（如 wp-sec-8、wp-appendix-d）；正文里的「§N」「§N.M」「附录 X」在对应标题存在时变为可点击引用，双段哈希 #/vble/docs/{code}#wp-sec-N 刷新后也会尝试落到该节。不改工坊深链与「只看附录」既有行为。',
    highlights: [
      '标题锚点改由章节号／附录字母生成，不再使用会随增删漂移的 wp-heading-N',
      '卷内「§N」「附录 X」在存在对应标题时可点击滚动',
      '支持 #/vble/docs/{code}#wp-sec-N 深链；与工坊第二段 #studio-id 共用哈希槽位、互不改写',
      '紧跟跨卷链接后的 § 引用不误链到本卷同号章节'
    ],
    relatedLinks: [
      { label: 'VOL.25 §8（阅览说明）', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT#wp-sec-8', icon: '📖' },
      { label: 'VOL.23 附录 D', path: '/vble/docs/23_RUIN_METEOR_REEF#wp-appendix-d', icon: '📎' },
      { label: '白皮书目录', path: '/vble/docs', icon: '📚' }
    ]
  },
  {
    id: 'up-portal-studio-scroll-appendix-btn-2026-12-12',
    version: 'portal-2026-12-12',
    date: '2026-12-12',
    title: '门户阅览室：工坊深链自动滚动、只看附录含门户对照，并修复源码页签点击无选中态',
    category: 'ui',
    categoryName: '门户阅览与交互',
    icon: '🧭',
    tagType: 'success',
    description:
      '对齐《25_MASTER_GAME_DESIGN_DOCUMENT.md》§8 已写明的阅览室能力缺口：文档入口链接形如 #/vble/{页}#{studio-id} 时，进入页面后会尝试滚到对应工坊；白皮书「只看附录」过滤现把标题含「门户」的对照节一并保留。另修复战斗页 / 故事页两处 Godot 源码页签把 @click 误写成比较、点击后选中样式不出现的问题；角色页编队备选胶囊补充最近替换高亮与 aria-pressed。',
    highlights: [
      '哈希双段深链：#/vble/celestial#void-castle-23boss-studio 等入口在挂载后滚动到工坊',
      '阅览室「仅看附录/门户对照/验收」可保留「门户站点对照」二级标题',
      '修复 BattleTacticsView 全息 ATB 源码三页签、StoryView 编年史源码三页签点击无选中',
      '角色页编队库点击替换第 4 席时，最近操作角色显示琥珀色 ring'
    ],
    relatedLinks: [
      { label: 'VOL.25 总纲（阅览说明）', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '📖' },
      { label: '虚空 23 首领工坊', path: '/vble/celestial#void-castle-23boss-studio', icon: '🌌' },
      { label: '天空城/NPC 工坊', path: '/vble/scenes#sky-city-npc-studio', icon: '🏙️' },
      { label: '限回合/软泥工坊', path: '/vble/battle-tactics#vol11-vol12-contract-studio', icon: '⏱️' },
      { label: '角色编队与命座', path: '/vble/characters', icon: '👥' }
    ]
  },
  {
    id: 'up-docs-portal-crosswalk-2026-11-18',
    version: 'docs-2026-11-18',
    date: '2026-11-18',
    title: '白皮书补登官网推演对照：记录已上线门户台账，不新增玩法或引擎实现',
    category: 'system',
    categoryName: '白皮书文档更新',
    icon: '📖',
    tagType: 'info',
    description:
      '本条是文档更新，不是新的游戏版本，也不是新的引擎或玩法实装。2026-11-18 已把既有官网推演台的对照说明写入相关白皮书，用来区分已上线门户推演、设计合同与仍待裁定的口径（包括 WLD-C02 命名映射、48 对 21 职业等）。未改业务模拟器，也未把推演台特有算法写成合同。阅览室使用 Hash 路由，章节标题只有页内目录跳转，本条只链到各卷文档页，不造章级锚点。',
    highlights: [
      'VOL.01：新增 WLD-C02 候选命名台账（§9），冲突仍未关闭',
      'VOL.04：§11–§13 记录真双持/转职、融合技与青魔法、回忆士 128 碎片与 Lv>255 推演对照；35/30 预览和 HP×6 只存在于推演台',
      'VOL.05：禁忌调合双源台账；ECO-C03 仍未裁定',
      'VOL.07 / VOL.08：SQ-01 只读资料卡与跳字徽章推演对照',
      'VOL.13 / VOL.15：仅保留指针或附录，分别指向命名台账与门户双持对照（并非把引擎 v1 改写成官网规则）'
    ],
    relatedLinks: [
      { label: '白皮书目录', path: '/vble/docs', icon: '📚' },
      { label: 'VOL.01 世界圣经', path: '/vble/docs/01_WORLD_BIBLE', icon: '📖' },
      { label: 'VOL.04 职业体系', path: '/vble/docs/04_JOB_SYSTEM', icon: '💎' },
      { label: 'VOL.05 神兵与经济', path: '/vble/docs/05_EQUIPMENT_ECONOMY', icon: '🪙' },
      { label: 'VOL.07 支线秘宝', path: '/vble/docs/07_SIDEQUESTS_SECRETS', icon: '🧭' },
      { label: 'VOL.08 系统架构', path: '/vble/docs/08_SYSTEM_ARCHITECTURE', icon: '⚙️' },
      { label: 'VOL.13 英灵圣所', path: '/vble/docs/13_HERO_SANCTUARY', icon: '🏛️' },
      { label: 'VOL.15 忍者秘传', path: '/vble/docs/15_NINJA_TEACHING', icon: '🥷' }
    ]
  },
  {
    id: 'up-armory-vol04-vol15-dualwield-jobswitch-v378-2026-11-07',
    version: 'v2.2.378',
    date: '2026-11-07',
    title: '配装沙盘实装 VOL.04 §8.3/§9 与 VOL.15 §3 真双持首版四武器校验与转职装备自动卸入背包推演台',
    category: 'equipment',
    categoryName: '真双持与转职机制',
    icon: '🗡️',
    tagType: 'warning',
    description:
      '严格对齐《04_JOB_SYSTEM.md》§8.3（二刀流须空置盾槽）、§9（转职不兼容装备自动卸入背包不丢失、HP/MP 按比例换算且向下取整≥1、剧情锁定入口置灰）与《15_NINJA_TEACHING.md》§3（真双持首版仅开放 2003/2004/2005/2053 四 ID，两手独立结算不加总），在配装模拟器（/vble/armory#vol04-vol15-dualwield-jobswitch-studio）新增双持校验与转职装备自动卸入背包推演台。',
    highlights: [
      'VOL.15 §3 真双持首版四武器白名单校验：主副手必须同属 2003/2004/2005/2053，普攻逐手结算不加总',
      'VOL.04 §8.3 盾槽互斥铁律：offhand_weapon 与盾互斥，必须空置盾槽方可装备副手',
      'VOL.04 §9 转职规则推演：非战斗状态切换，不兼容装备（如骑士转黑魔时巨盾）自动退回背包不丢失，HP 比例折算向下取整不回满'
    ],
    relatedLinks: [
      { label: '双持与转职推演台', path: '/vble/armory#vol04-vol15-dualwield-jobswitch-studio', icon: '🗡️' },
      { label: 'VOL.04 职业白皮书', path: '/vble/docs/04_JOB_SYSTEM', icon: '📘' },
      { label: 'VOL.15 忍者奥义白皮书', path: '/vble/docs/15_NINJA_TEACHING', icon: '📗' }
    ]
  },
  {
    id: 'up-summons-vol04-fusion-sq01-v377-2026-11-07',
    version: 'v2.2.377',
    date: '2026-11-07',
    title: '召唤兽页实装 VOL.04 跨职业融合技 6 式觉醒推演台与 SQ-01 西尔多拉支线卡，并按原文校正 v2.2.375 调合/青魔法数据',
    category: 'system',
    categoryName: '融合技与数据校正',
    icon: '🌀',
    tagType: 'info',
    description:
      '依据《04_JOB_SYSTEM.md》§3 与《07_SIDEQUESTS_SECRETS.md》§5，在召唤兽页（/vble/summons#vol04-fusion-sq01-studio）新增 6 式跨职业融合技卡片、前置 A/B + MP/道具消耗觉醒判定，以及魔法剑·核爆乱打 8.0x、龙王破灭击 5.5x 的倍率伤害推演；附 SQ-01 海龙西尔多拉支线数据卡。同时逐条比对 VOL.05 §2 与 VOL.04 §4 原文，校正 v2.2.375 工坊中与原文不符的内容：mixRecipes.ts 实为 6 条且名称素材不同、生命祝福/生铁硬化/黑暗之光效果、移除无出处的 Lv.255 与 19,998 上限、青魔法规则改为「装备学习的队员亲身受击 + 当前行动结算后存活 + 辅助类须魔兽使操纵」，并移除无出处的来源怪物与「吸血」条目。',
    highlights: [
      'VOL.04 §3 融合技 6 式：前置、消耗与效果逐字对齐白皮书表格',
      '仅对白皮书给出倍率的 2 式做伤害推演，其余标注「未给出数值倍率」',
      'v2.2.375 数据校正：调合双源对照改为真实 mixRecipes.ts 条目，青魔法规则与名称对齐 §4.1/§4.2'
    ],
    relatedLinks: [
      { label: '融合技觉醒推演台', path: '/vble/summons#vol04-fusion-sq01-studio', icon: '🌀' },
      { label: '调合与青魔法工坊（已校正）', path: '/vble/items#vol04-vol05-alchemy-bluemagic-studio', icon: '⚗️' },
      { label: 'VOL.04 职业白皮书', path: '/vble/docs/04_JOB_SYSTEM', icon: '📘' }
    ]
  },
  {
    id: 'up-attributes-vol08-damage-badge-contract-v376-2026-11-07',
    version: 'v2.2.376',
    date: '2026-11-07',
    title: '属性计算页实装 VOL.08 跳字徽章首段契约推演台：strict critical 150% 金轮廓、finite WEAK 标签与同根生命周期',
    category: 'ui',
    categoryName: '跳字徽章契约',
    icon: '💥',
    tagType: 'warning',
    description:
      '严格对齐《08_SYSTEM_ARCHITECTURE.md》§1 跳字系统与 §4.3 下 2026-10-22 实装记录，在属性计算页（/vble/attributes#vol08-damage-badge-contract-studio）新增跳字徽章契约推演台：可切换逐 hit / calculated 来源、正负 HP 值、strict critical 与 element_multiplier（有限值 / Infinity / NaN / 缺省），实时预览 150% 放大金轮廓与 WEAK 标签并逐条给出资格判定；同时如实列出零侵入接口、未扩展范围与验证证据（新 4/4、467，邻域 30/31、1026/1027，未进行自然战斗与真人视觉验收）。同步修正 v2.2.375 中 VOL.04 / VOL.05 白皮书跳转链接。',
    highlights: [
      '徽章资格判定：仅逐 hit 正 HP 结果可挂徽章，calculated 显示值与吸收/回复跳字不挂',
      'CRIT 需 strict critical === true，WEAK 需 Number.isFinite(m) && m > 1，Infinity / NaN / 缺省一律不挂',
      '验证证据面板如实展示邻域非全过项与旧吸魔结算 baseline 3/4 同败，不夸大验收结论'
    ],
    relatedLinks: [
      { label: '跳字徽章契约推演台', path: '/vble/attributes#vol08-damage-badge-contract-studio', icon: '💥' },
      { label: 'VOL.08 系统架构白皮书', path: '/vble/docs/08_SYSTEM_ARCHITECTURE', icon: '📖' }
    ]
  },
  {
    id: 'up-items-vol04-vol05-alchemy-bluemagic-v375-2026-11-07',
    version: 'v2.2.375',
    date: '2026-11-07',
    title: '道具炼金工坊实装 VOL.05 药剂师【调合】六大禁忌灵药双源对账台与 VOL.04 青魔法黄金三法则习得推演器',
    category: 'equipment',
    categoryName: '禁忌调合与青魔专卷',
    icon: '⚗️',
    tagType: 'success',
    description:
      '严格对齐《05_EQUIPMENT_ECONOMY.md》§2/§7 ECO-C03 与《04_JOB_SYSTEM.md》§4，在道具与炼金页（/vble/items#vol04-vol05-alchemy-bluemagic-studio）新增药剂师六大战斗内禁忌调合秘方（生体龙之灵药 HP上限+100%、龙之力 Lv+20、生命祝福 Reraise、法力超频 MP上限+100%、生铁硬化 DEF+200%、黑暗之光 80%三封锁）与 mixRecipes.ts 双源对照矩阵、青魔法 30 技黄金三法则 + 训兽师【控制】习得验证器，以及【黑冲击 Lv/2 × 龙之力 +20 → 5级即死】跨等级操控必杀推演器。',
    highlights: [
      'VOL.05 §2 & ECO-C03 禁忌调合双源矩阵：6 大战中突破秘方与门户 MIX-01~15 配方双向映射，支持实时推演 HP 19,998 突破与 Lv.255 调频',
      'VOL.04 §4 青魔法黄金三法则验证器：验证「青魔/学习在场 + 承受怪物实弹命中 + 存活至战斗结算」与训兽师【控制】引导白风/全能防御习得',
      '黑冲击 × 龙之力 → 5级即死必杀推演台：交互调整初始等级、龙之力(+20)投掷次数与黑冲击(÷2)折半次数，实时验证 Lv % 5 === 0 秒杀阈值'
    ],
    relatedLinks: [
      { label: '禁忌调合与青魔法工坊', path: '/vble/items#vol04-vol05-alchemy-bluemagic-studio', icon: '⚗️' },
      { label: 'VOL.05 装备与经济白皮书', path: '/vble/docs/05_EQUIPMENT_ECONOMY', icon: '📖' },
      { label: 'VOL.04 职业与技能白皮书', path: '/vble/docs/04_JOB_SYSTEM', icon: '📘' }
    ]
  },
  {
    id: 'up-characters-wldc02-memorist-post255-v374-2026-11-07',
    version: 'v2.2.374',
    date: '2026-11-07',
    title: '英雄传记工坊实装 WLD-C02 跨卷角色 ID 映射表、纳哈特【回忆士】128 碎片池与 Lv>255 超限成长推演台',
    category: 'system',
    categoryName: '角色ID统一与超限成长',
    icon: '🧬',
    tagType: 'success',
    description: '响应《VOL.01 世界圣经》§7 WLD-C02、《VOL.04 职业体系》§5-§6 及《VOL.13 英灵圣所》§3 工程附录对齐：在英雄传记页面 (/vble/characters) 实装「WLD-C02 主角团跨卷中英 ID 映射台账、纳哈特【回忆士】128 碎片点数池与 Lv>255 超限成长模拟器」。彻底统一 Sol/黎川、Sarah/塞拉/昼隐、Aigis/艾吉斯、Glaive/卫珩、Nacht/纳哈特五大核心角色内部 ID，并提供 128×5=640 点自由属性池与 Stat(L) = Stat(255) + max(1, Δ_last) × (L - 255) 超限线性延伸计算器。',
    highlights: [
      '实装 WLD-C02 主角团跨卷中英 ID 权威映射表（sol / serah / aigis / glaive / nahart），打通 VOL.01、VOL.05 与 VOL.13/16 命名口径',
      '实装 VOL.04 §5 失忆战士纳哈特专属终极职业【回忆士 (Memorist)】128 枚世界记忆碎片（每枚 5 点，满额 640 自由分配点）模拟器',
      '实装 VOL.04 §6 突破 255 级硬上限平滑成长公式 Stat(L) = Stat(255) + max(1, Δ_last) × (L - 255)，废除 9999/65535 强制截断',
      '在英雄传记头部新增一键跳转「WLD-C02 角色ID与Lv>255超限」锚点按钮'
    ],
    relatedLinks: [
      { label: '英雄传记与命座', path: '/vble/characters', icon: '👥' },
      { label: '世界圣经 (VOL.01)', path: '/vble/docs/01_WORLD_BIBLE', icon: '📖' },
      { label: '职业体系 (VOL.04)', path: '/vble/docs/04_JOB_SYSTEM', icon: '💎' }
    ]
  },
  {
    id: 'up-equipment-vol05-relic-contract-v373-2026-11-07',
    version: 'v2.2.373',
    date: '2026-11-07',
    title: '神兵矩阵工坊实装 VOL.05 五大超越神兵、五大主角专属圣器与 T1~T5 商店价格带 / ECO-C01~05 消歧台',
    category: 'equipment',
    categoryName: '超越神兵与主角圣器契约',
    icon: '🗡️',
    tagType: 'success',
    description: '响应《VOL.05 神兵矩阵、炼金调合与宏观经济》§1.1/§1.2/§5/§7 工程附录对齐：在神兵矩阵页面 (/vble/equipment) 实装「VOL.05 终焉超越神兵、五大主角专属传说圣器与 T1~T5 商店价格带 / ECO-C01~05 消歧工坊」。完整收录诸神之黄昏 (ATK+180)、终焉诸神之黄昏·改 (ATK+200)、诸神之杖、诸神之铠与正宗（开局先制特权），对齐黎川/纳哈特/卫珩/昼隐/艾吉斯 (`sol/nahart/glaive/serah/aigis`) 五大主角专属武器，并明确 T1~T5 商店价格带与 ECO-C01~05 跨文档消歧方案。',
    highlights: [
      '实装 VOL.05 §1.1 五大终焉超越神兵参数卡（含正宗 ATB 满格先攻特权与诸神之铠 20% 四元素吸收）',
      '实装 §1.2 五大主角个人专属神兵（晨辉圣剑、终焉诸神之黄昏、泰空神盾、全知贤者之杖、龙王极枪）并映射 WLD-C02 标准角色 ID',
      '实装 §5.1 T1（宁静村）至 T5（幻影之村禁忌黑市）五阶城镇商店武器/防具价格带与消耗品规范表',
      '完整梳理 §7 ECO-C01~ECO-C05 五项跨文档命名、万灵药渠道与调合配方消歧裁定说明'
    ],
    relatedLinks: [
      { label: '神兵矩阵工坊', path: '/vble/equipment', icon: '🗡️' },
      { label: '神兵与经济白皮书 (VOL.05)', path: '/vble/docs/05_EQUIPMENT_ECONOMY', icon: '📖' },
      { label: '宏观经济与贸易', path: '/vble/economy', icon: '🪙' }
    ]
  },
  {
    id: 'up-home-27vol-omni-contract-hub-v372-2026-11-07',
    version: 'v2.2.372',
    date: '2026-11-07',
    title: '门户首页实装全域 27 卷权威白皮书 × 15 大实机契约交互沙盘五层 DAG 双向领航中枢',
    category: 'ui',
    categoryName: '27卷契约全景总成',
    icon: '🏛️',
    tagType: 'success',
    description: '完成《VOL.01》至《VOL.27》全 27 卷白皮书工程附录与全站 15 大核心视图交互契约工坊的终极会师：在门户首页 (/vble) 顶部实装「全域 27 卷权威白皮书 × 15 大实机契约交互沙盘双向领航中枢」。支持按《VOL.25》五层架构依赖有向无环图（L0 顶层总纲、L1 叙事编年、L2 关卡地貌、L3 职业神装、L4 战斗生态）一键筛选，每卷均提供「白皮书原文」与「对应实机契约沙盘」双向直达入口。',
    highlights: [
      '在门户首页 (/vble) 实装 VOL.01~VOL.27 全 27 卷工程契约总览矩阵，实现文档与实机交互沙盘 100% 闭环映射',
      '支持按 VOL.25 五层架构依赖 DAG（L0 顶层总纲 4 卷 / L1 叙事编年 5 卷 / L2 关卡地貌 6 卷 / L3 职业神装 6 卷 / L4 战斗生态 6 卷）分类检阅',
      '每张契约卡片浓缩呈现核心验收编号（如 WLD-AC-01~05、DNG-AC-01~06、BOS-AC-01~06、JOB-AC-01~07、VH-01~06、RMR-T01~T09）',
      '顶部发布广播条同步升级至 v2.2.372 全域 27 卷契约总成版，支持一键平滑滚动定位至 27 卷契约中枢'
    ],
    relatedLinks: [
      { label: '门户首页 (27卷中枢)', path: '/vble', icon: '🏛️' },
      { label: '白皮书大典总览', path: '/vble/docs', icon: '📚' },
      { label: '游戏设计总纲 (VOL.25)', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '📜' }
    ]
  },
  {
    id: 'up-bosses-vol03-contract-studio-v371-2026-11-07',
    version: 'v2.2.371',
    date: '2026-11-07',
    title: '首领攻坚工坊实装 VOL.03 全域首领参数总表、死神判官天平断头台与吉尔伽美什源氏偷盗矩阵',
    category: 'system',
    categoryName: '首领参数与反击熔断契约',
    icon: '🛡️',
    tagType: 'success',
    description: '响应《VOL.03 首领攻坚全书与生态大典》§7-§10 工程附录对齐：在首领战术攻坚库页面 (/vble/boss-tactics) 实装「VOL.03 全域 首领数值总表、死神判官天平裁决 (ΔHP/MP > 30%) 与吉尔伽美什 6 战源氏偷盗矩阵工坊」。完整收录与 bossTactics.ts 严格对齐的 T1~T4 共 16 尊首领参数，并提供深渊死神判官每 5 回合天平断头台触发模拟器、3 层反击熔断堆栈 (counter_depth >= 3) 规范与吉尔伽美什第 1/3/5/6 战源氏四件套偷盗对照。',
    highlights: [
      '实装 VOL.03 §7 全域 首领数值总表（从 T1 翼手龙 250 HP 到 T4 新·艾克斯德斯 220,000 HP 四部位全覆盖）',
      '实装 §8.1 深渊死神判官第 5 回合天平裁决推演器：实时校验 max(ΔHP%, ΔMP%) > 30% 触发【灵魂断头台】阈值',
      '实装 §8.2 反击反应熔断堆栈规则 (counter_depth >= 3 输出 COUNTER_STACK_CAP_REACHED) 与古代始祖龙第 5 亡灵形态无缝切换契约 (BOS-AC-03/04)',
      '实装 BOS-AC-06 吉尔伽美什 6 战演进与第 1/3/5/6 战源氏护手/盔/盾/铠 100% 独立偷盗矩阵'
    ],
    relatedLinks: [
      { label: '首领战术攻坚库', path: '/vble/boss-tactics', icon: '👹' },
      { label: '首领攻坚白皮书 (VOL.03)', path: '/vble/docs/03_BOSS_TACTICS', icon: '📖' }
    ]
  },
  {
    id: 'up-monsters-vol22-amazon-studio-v370-2026-11-07',
    version: 'v2.2.370',
    date: '2026-11-07',
    title: '魔物图鉴工坊实装 VOL.22 亚马逊十大生境生物 (AMZ-01~10)、电影误区辟谣与库鲁皮拉戒律状态机',
    category: 'maps',
    categoryName: '亚马逊生态与戒律状态机',
    icon: '🌴',
    tagType: 'success',
    description: '响应《VOL.22 热带雨林原始生态与远古巨兽》§7-§8 工程附录对齐：在全域魔物图鉴页面 (/vble/monsters) 实装「VOL.22 亚马逊四大雨林生境 10 生物参数表、电影误区辟谣 (AMZ-AC-01) 与库鲁皮拉自然戒律状态机工坊」。完整收录电鳗 (B0102)、红腹食人鱼、巨骨舌鱼、绿森蚺 (B0100)、黑凯门鳄、美洲豹 (B0085)、巨人食鸟蛛、箭毒蛙、马平瓜里 (B0077 原型) 与库鲁皮拉 (AMZ-01~10)，并提供 Eco_Damage 戒律状态机、巨骨舌鱼第 3 回合换气破绽与箭毒蛙接触毒实时推演器。',
    highlights: [
      '实装 VOL.22 §7 四大雨林生境 10 生物参数卡 (AMZ-01~10)，精确映射 VOL.17 跨界编号 B0077 / B0085 / B0100 / B0102',
      '严格落实 AMZ-AC-01 科学事实红线：为全部 10 种生物与传说配备「电影误区 vs 现实事实」对照栏',
      '实装 §8.1 库鲁皮拉 (Curupira) 生态破坏值 (Eco_Damage 0~140) 三阶状态机（Harmony 中立赐福 → Warning 敲树警告 → Curupira_Punish 反向脚印迷踪）',
      '实装 AMZ-AC-02 巨骨舌鱼每 3 回合【浮水换气】0% 减伤破绽窗口与 AMZ-AC-03 箭毒蛙近战接触生物碱反噬校验器'
    ],
    relatedLinks: [
      { label: '全域魔物图鉴库', path: '/vble/monsters', icon: '👾' },
      { label: '亚马逊生态白皮书 (VOL.22)', path: '/vble/docs/22_AMAZON_ECOLOGY', icon: '🌴' },
      { label: '跨界魔物大典 (VOL.27)', path: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC', icon: '🐉' }
    ]
  },
  {
    id: 'up-story-vol01-10-24-studio-v369-2026-11-07',
    version: 'v2.2.369',
    date: '2026-11-07',
    title: '史诗编年史工坊实装 VOL.01/24 三十章↔44节拍映射桥、VOL.10 地月正逆五行乘区与切图色盘状态机',
    category: 'maps',
    categoryName: '主线节拍桥接与五行法则',
    icon: '🧭',
    tagType: 'success',
    description: '响应《VOL.01 世界圣经》§6-§8、《VOL.10 三十章编年史与五大元素》§6 及《VOL.24 全域场景生成与无缝时空流转》§五-§七 工程附录对齐：在史诗编年史页面 (/vble/story) 实装「VOL.01/24 三十章↔实机 44 节拍双向映射桥、场景切图状态机与 VOL.10 地月正逆五行乘区推演工坊」。完整打通 Ch.01~30 光暗编号与 mainStoryBeatsConfig.ts (ch00_king_order ~ ch12_epilogue) 的双向映射，并提供地球正五行 vs 月球逆五行 (1.50x 克制 / 0.75x 相生 / 五行圣所 25% 回血) 交互推演器。',
    highlights: [
      '实装 VOL.01 §6 与 VOL.24 §五「30 章光暗交替编号 ↔ 实机 12 章 44 节拍 (beat_id)」双向映射总表与跨卷门禁注记',
      '实装 VOL.10 §6 地球母界正五行 vs 双月镜像逆五行伤害乘区推演器（1.50x WEAK 克制、0.75x 相生衰减、Ch.30 五行圣所 25% 滋养回血）',
      '实装 VOL.24 §六 场景动态实例化 7 步状态机与 PALETTE_CRYSTAL (Ch.27) / PALETTE_EMPIRE (Ch.28) 补充 CanvasModulate 参数卡',
      '同步验证 WLD-AC-01~05（风祀台门禁、古王陵联动、Safe Landing 平原回弹）与 SCN-AC-01~05（Ch.23 起开放 8 人自由编成）验收标准'
    ],
    relatedLinks: [
      { label: '史诗编年史', path: '/vble/story', icon: '📖' },
      { label: '世界圣经 (VOL.01)', path: '/vble/docs/01_WORLD_BIBLE', icon: '📜' },
      { label: '三十章编年 (VOL.10)', path: '/vble/docs/10_CRYSTALS_ELEMENTS', icon: '💎' },
      { label: '场景生成 (VOL.24)', path: '/vble/docs/24_SCENE_GENERATION', icon: '🎨' }
    ]
  },
  {
    id: 'up-systems-vol08-vol25-studio-v368-2026-11-07',
    version: 'v2.2.368',
    date: '2026-11-07',
    title: '系统架构工坊实装 VOL.08 存档版本迁移链 (v1→v5) / 通关评级计分器与 VOL.25 五层架构裁决总纲',
    category: 'system',
    categoryName: '存档迁移与总纲裁决',
    icon: '🏛️',
    tagType: 'success',
    description: '响应《VOL.08 游戏系统架构与三层持久化》§5-§8 与《VOL.25 游戏设计总纲与三大支柱》§5-§7 工程附录对齐：在核心系统架构页面 (/vble/systems) 实装「VOL.08 存档迁移链 (v1→v5) / 通关 S 级计分器 & VOL.25 五层架构裁决优先级与跨卷一致性总账工坊」。涵盖 schema_version v1→v5 逐级迁移与 SAVE-E01~05 错误码处理、通关 S/A/B/C 评级公式 (30T + 30R_chest + 30R_codex + 10W) 交互推演器，以及 27 卷五层依赖有向无环图 (L0→L4) 与跨卷一致性总账 (WLD-C01~BOS-C03)。',
    highlights: [
      '实装 VOL.08 §5 存档版本逐级迁移链 (v1→v5 含 .bak 备份策略)、Slot 0 自动存档 30s 节流规则与 SAVE-E01~05 错误码字典',
      '实装 §6 通关评级计分器 Score = 30·T + 30·R_chest + 30·R_codex + 10·W，实时验证 S 级（≥90 分解锁幻影之村开发者客房）边界 (SYS-AC-06)',
      '实装 VOL.25 §6 五层架构依赖 DAG (L0 顶层总纲 → L4 战斗数值) 与 P1 专项合同 > P2 实机同源配置 > P3 主干设计三级裁决铁律',
      '完整收录 VOL.25 §7 全域跨卷一致性待裁定总账 (WLD-C01/02、JOB-C01、ECO-C01~05、BOS-C01~03) 与当前生产兜底规则'
    ],
    relatedLinks: [
      { label: '核心系统架构室', path: '/vble/systems', icon: '⚙️' },
      { label: '系统架构白皮书 (VOL.08)', path: '/vble/docs/08_SYSTEM_ARCHITECTURE', icon: '📖' },
      { label: '游戏设计总纲 (VOL.25)', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '🏛️' }
    ]
  },
  {
    id: 'up-sidequests-vol07-contract-studio-v367-2026-11-07',
    version: 'v2.2.367',
    date: '2026-11-07',
    title: '支线考据工坊实装 VOL.07 十大史诗支线总表 (SQ-01~10)、斗技场置换与陆行鸟赛跑赔率推演台',
    category: 'maps',
    categoryName: '支线状态机与博彩契约',
    icon: '🏇',
    tagType: 'success',
    description: '响应《VOL.07 支线秘闻、世界寻宝与娱乐设施》§5-§7 工程附录对齐：在支线全域考据页面 (/vble/sidequests) 实装「VOL.07 十大史诗支线总表 (SQ-01~10)、斗技场下注置换表与陆行鸟赛跑赔率 (0.9 抽水) 验算工坊」。完整收录 SQ-01~SQ-10 开放条件与主奖励，支持拖动主线章节进度实时验证 SQ-04 飞龙孤雏第 18 章截止 (Expired) 状态机，并内置斗技场 AI 1v1 五大置换表与陆行鸟赛跑赔率下限 (≥1.2x) 模拟器。',
    highlights: [
      '实装 VOL.07 §5 十大史诗支线数据总表 (SQ-01~SQ-10) 与 SQ-AC-02 第 18 章截止过期状态实时切换器',
      '实装 §6.1 斗技场 AI 托管 1v1 下注置换表（伪石中剑→圣剑、源氏之盔→终极缎带等）与 ★5 唯一道具禁注规则 (SQ-AC-05)',
      '实装 §6.2 陆行鸟赛跑赔率公式推演器 Power = (0.6S + 0.4E) × C，验证 0.9 抽水系数与 1.2x 最低赔率保底 (SQ-AC-06)',
      '同步梳理 §6.3 赌场代币兑换表（猫耳帽 30,000 代币魔防+500%）及莫古利信件 / 钢琴顺序提升契约'
    ],
    relatedLinks: [
      { label: '支线全域考据', path: '/vble/sidequests', icon: '🗺️' },
      { label: '支线白皮书 (VOL.07)', path: '/vble/docs/07_SIDEQUESTS_SECRETS', icon: '🗝️' }
    ]
  },
  {
    id: 'up-vehicles-vol06-contract-studio-v366-2026-11-07',
    version: 'v2.2.366',
    date: '2026-11-07',
    title: '载具矩阵工坊实装 VOL.06 七大载具参数总表、9×7 地形停靠矩阵与乘降状态机模拟器',
    category: 'maps',
    categoryName: '全地形载具与停靠契约',
    icon: '🧭',
    tagType: 'success',
    description: '响应《VOL.06 大世界航行与全地形载具矩阵》§5-§7 工程附录对齐：在全地形载具矩阵页面 (/vble/vehicles) 实装「VOL.06 七大载具参数总表、9×7 地形停靠判定 (LandingCheck) 与乘降状态机验算工坊」。完整收录徒步、黄陆行鸟、龙首帆船、黑陆行鸟、潜水艇、魔导飞空艇与双月星际飞空艇的速度倍率、遇敌率与舱内存档能力，并提供 9×7 地形通行/停靠矩阵与实时 LandingCheck 状态机推演器。',
    highlights: [
      '实装 VOL.06 §5 七大载具参数总表（1.0x~5.0x 移速、0%/60%/80% 遇敌率及舱内存档权限对照）',
      '实装 §5.1 9 类地形 × 7 类载具通行矩阵（● 可停靠 / ○ 仅穿越 / ✘ 不可通行）全量可视化表格',
      '实装 §6 Boarding -> Riding -> LandingCheck -> Disembark 实时停靠模拟器（含黑陆行鸟仅密林降落与 3s 返巢规则）',
      '完整呈现 §7 VH-01~VH-06 六项载具系统验收标准清单与 vehicle_positions 存档字段契约'
    ],
    relatedLinks: [
      { label: '全地形载具矩阵', path: '/vble/vehicles', icon: '🛸' },
      { label: '载具白皮书 (VOL.06)', path: '/vble/docs/06_TRAVEL_VEHICLES', icon: '📖' }
    ]
  },
  {
    id: 'up-jobs-vol04-contract-studio-v365-2026-11-07',
    version: 'v2.2.365',
    date: '2026-11-07',
    title: '水晶职业工坊实装 VOL.04 四水晶解锁批次 (1+6+5+4+4+1=21)、AP 等级阈值与转职 HP 比例换算验算台',
    category: 'system',
    categoryName: '水晶批次与转职契约',
    icon: '💎',
    tagType: 'success',
    description: '响应《VOL.04 职业体系与转职成长》§7-§10 工程附录对齐：在水晶职业树页面 (/vble/jobs) 实装「VOL.04 四水晶批次 (1+6+5+4+4+1=21)、AP 等级阈值与转职 HP/继承池最大值验算工坊」。支持查阅与 jobsConfig.ts 严格对齐的 21 职业水晶解锁批次、Lv.1~Lv.8 (0/10/30/60/100/160/250/400 AP) 升级阶梯，并提供 JOB-AC-02/03 AP 注入与 K.O. 归零验算、JOB-AC-04 自由人/模仿士继承池 max() 取最大值不叠加、以及 JOB-AC-05/06 转职 HP 等比换算交互沙盒。',
    highlights: [
      '实装 VOL.04 §7 四块水晶解锁批次表（初始 1 + 风 6 + 水 5 + 火 4 + 土 4 + 沉没塔 1 = 21 职业），严格对齐 jobsConfig.ts',
      '实装 §8.2 标准职业 Lv.1~Lv.8 (Master = 400 AP，模仿士 999 AP) 阈值校验器与 JOB-AC-03 K.O. 角色 0 AP 判定开关',
      '实装 §8.3 Master 继承池 max() 取最大值不叠加模拟器（如骑士 STR+42 与狂战士 STR+48 组合取 max = +48）',
      '实装 §9 转职 HP 按新旧上限比例向下取整换算器 (max(1, floor(OldCur/OldMax * NewMax))) 与不兼容装备自动回背包契约说明'
    ],
    relatedLinks: [
      { label: '水晶职业树', path: '/vble/jobs', icon: '💎' },
      { label: '职业体系白皮书 (VOL.04)', path: '/vble/docs/04_JOB_SYSTEM', icon: '📖' }
    ]
  },
  {
    id: 'up-dungeons-vol02-vol23-studio-v364-2026-11-07',
    version: 'v2.2.364',
    date: '2026-11-07',
    title: '迷宫与遗迹工坊实装 VOL.02 五大特殊地宫状态机矩阵与 VOL.23 破灭陨石礁飞空艇登岛沙盒',
    category: 'maps',
    categoryName: '地宫拓扑与登岛契约',
    icon: '☄️',
    tagType: 'success',
    description: '响应《VOL.02 迷宫与远古遗迹》§8-§9 与《VOL.23 破灭陨石礁 (Ruin Meteor Reef)》工程附录对齐：在迷宫与远古遗迹页面 (/vble/dungeons) 实装「VOL.02 五大特殊地宫状态机 & VOL.23 破灭陨石礁登岛契约工坊」。完整收录 Karnak 蒸汽城 600s 自毁逃脱、分叉塔 (Fork Tower) 左右双塔物理/魔法硬隔离、沉没沃尔斯塔 420s 氧气与 Gogo 120s 无为试炼、大海沟熔岩地形 (50 HP/步 vs Float/Light Step) 以及冥界魂火 3 回合死灵再生契约；并内置破灭陨石礁 (104, 152) 飞空艇专属降落校验器与 RMR-T01~T09 九项自动化回归清单。',
    highlights: [
      '实装 VOL.02 五大特殊地宫状态机 (DNG-AC-01~06)：Karnak 600s、Fork Tower 双塔隔离、沉没沃尔斯塔 420s、大海沟熔岩与冥界魂火',
      '实装 VOL.23 破灭陨石礁 (25_ruin_meteor_reef, 104,152) 载具模式 (airship / ship / on_foot) 与队伍等级 (Lv.35 软门槛) 交互验算器',
      '完整呈现 RMR-T01~T09 九项自动化回归用例与星陨残核 (rmr_meteor_core_collected -> Star Metal ×1) 持久化防刷取规约',
      '在迷宫页头部新增一键直达「VOL.02 特种状态机 & VOL.23 陨石礁」锚点按钮与双卷白皮书直链'
    ],
    relatedLinks: [
      { label: '迷宫与远古遗迹', path: '/vble/dungeons', icon: '🏛️' },
      { label: '迷宫白皮书 (VOL.02)', path: '/vble/docs/02_DUNGEON_TOPOLOGY', icon: '📜' },
      { label: '破灭陨石礁 (VOL.23)', path: '/vble/docs/23_RUIN_METEOR_REEF', icon: '☄️' }
    ]
  },
  {
    id: 'up-economy-vol05-vol16-studio-v363-2026-11-07',
    version: 'v2.2.363',
    date: '2026-11-07',
    title: '宏观经济工坊实装 VOL.16 二十九件传奇藏品 v1 进度 Schema 校验器与 VOL.05 武士掷金击推演台',
    category: 'equipment',
    categoryName: '神兵校验与经济公式',
    icon: '🦊',
    tagType: 'success',
    description: '响应《VOL.05 神兵矩阵与宏观经济》及《VOL.16 七色尾巴兑换与神兵认证》工程附录对齐：在宏观经济页面 (/vble/economy) 实装「29 件传奇神兵 v1 进度 Schema 原子校验器 & 武士掷金击 (Gil Toss) 伤害推演工坊」。支持交互切换四块石板 (pyramid / island_shrine / great_trench / istory_falls) 实时验算 3/3/3/2 累计解封额度与 count(unsealed_true) <= earned_credits 强校验，并内置武士掷金击 (GilSpent = Lv×50) 与 50% 商店向下取整回购计算器。',
    highlights: [
      '实装 VOL.16 四石板 3/3/3/2（总 11 点）解封额度与 legendary_acquisition_progress v1 原子校验模拟器',
      '完整梳理 29 件传奇藏品四大批次（旧来源3件 + 封印神兵11件 + 七色尾巴7件 + 终极遗物/主角专属8件）生产边界',
      '实装 VOL.05 武士【掷金击 (Gil Toss)】消耗与多目标分摊伤害计算器（上限 9999，金币不足自动置灰）',
      '内置 ECO-AC-01 商店 50% 向下取整回购折算器与 ECO-AC-02 关键神兵禁售保护规则说明'
    ],
    relatedLinks: [
      { label: '宏观经济与贸易', path: '/vble/economy', icon: '🪙' },
      { label: '七色尾巴合同 (VOL.16)', path: '/vble/docs/16_TAIL_EXCHANGE', icon: '🦊' },
      { label: '神兵与经济 (VOL.05)', path: '/vble/docs/05_EQUIPMENT_ECONOMY', icon: '⚔️' }
    ]
  },
  {
    id: 'up-teachings-vol13-15-contract-v362-2026-11-07',
    version: 'v2.2.362',
    date: '2026-11-07',
    title: '秘传绝技研习院实装 VOL.13~15 三大流派 v1 传授合同与忍者真双持四匕首逐手结算模拟器',
    category: 'system',
    categoryName: '秘传合同与真双持工坊',
    icon: '🥷',
    tagType: 'success',
    description: '响应《VOL.13 勇者圣所》《VOL.14 米西迪亚学院》《VOL.15 东洋忍者秘传》工程附录对齐：在秘传绝技研习院 (/vble/teachings) 实装「三大秘传流派 v1 实机传授合同、共享教材事务与忍者真双持逐手结算工坊」。支持测试真双持首版四匕首白名单 (2003/2004/2005/2053) 的主副手独立投影、波刃匕首 10% 回避去重规则、五门永久忍术 (威力90/18MP) 参数，以及米西迪亚首版四课与勇者圣所圣光斩 1.45x 合同。',
    highlights: [
      '实装 VOL.15 忍者真双持四匕首白名单（秘银/波刃/空气/短剑）逐手独立攻击投影与波刃 10% 回避去重模拟器',
      '完整收录五门永久忍术（火/水/风/土/雷遁术，威力90、18MP、独立于消耗品卷轴 item 31/32）与严格 bool 旗标',
      '实装 VOL.14 米西迪亚首版四课（大回复/神圣/核爆/陨石）SAVEPOINT 全队共享 player_magic 事务规则对照',
      '实装 VOL.13 勇者圣所舍身掩护 (Cover) 与圣光斩 (Holy Slash 1.45x 圣属性不叠武器元素) v1 合同明细'
    ],
    relatedLinks: [
      { label: '秘传绝技研习院', path: '/vble/teachings', icon: '✨' },
      { label: '忍者秘传合同 (VOL.15)', path: '/vble/docs/15_NINJA_TEACHING', icon: '🥷' },
      { label: '米西迪亚合同 (VOL.14)', path: '/vble/docs/14_MYSIDIA_ACADEMY', icon: '🔮' }
    ]
  },
  {
    id: 'up-battle-vol11-vol12-studio-v361-2026-11-07',
    version: 'v2.2.361',
    date: '2026-11-07',
    title: '战斗法则工坊实装 VOL.11 十六首领动态回合上限矩阵与 VOL.12 首发三软泥 320 穿透及双场景猜拳合同',
    category: 'system',
    categoryName: '战斗回合与猜拳合同',
    icon: '⏱️',
    tagType: 'success',
    description: '响应《VOL.11 首领宝箱回合限制》与《VOL.12 即时抉择与剪刀石头布》工程附录对齐：在战斗法则工坊 (/vble/battle-tactics) 实装「首领动态回合上限递减矩阵 & 首发三软泥 320 穿透与双场景猜拳合同工坊」。支持滑动调节开战瞬间队伍平均等级 (Lv.1~150) 实时验算首领的阶梯扣减回合数与 2 回合硬保底线，并内置神龙 20 回合/3 回合双轨切换及三软泥 (ff1_pr_027/029/044) 320 物理穿透判定测试器。',
    highlights: [
      '实装 VOL.11 全域 首领基准回合与越级递减动态计算器（每超 3 级扣 2 回合，硬保底 2 回合）',
      '支持神龙宝箱默认 20 回合超神规则与「真·深渊硬核 3 回合速杀模式」一键切换对比',
      '实装 VOL.12 首发三软泥（绿软泥/灰软泥/黄果冻）有效物理攻击 ≥320 穿透阈值与专属 3.0x 弱点法术测试器',
      '完整呈现古王陵 (old_kingdom_tomb) 与第 28 章神将左右卫 (divine_generals) 突发问答/猜拳获胜与惩罚矩阵'
    ],
    relatedLinks: [
      { label: '战斗法则工坊', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '回合限制白皮书 (VOL.11)', path: '/vble/docs/11_TURN_LIMIT_SPEC', icon: '⏱️' },
      { label: '即时抉择与猜拳 (VOL.12)', path: '/vble/docs/12_BATTLE_EVENTS_RPS', icon: '🎲' }
    ]
  },
  {
    id: 'up-celestial-void23-bosses-v360-2026-11-07',
    version: 'v2.2.360',
    date: '2026-11-07',
    title: '虚空天体星象仪实装 VOL.09 虚空城核心四阶段 首领完整参数总表与日核真终局对账沙盘',
    category: 'system',
    categoryName: '虚空天体与23首领总表',
    icon: '☀️',
    tagType: 'success',
    description: '响应《VOL.09 虚空天体与终焉空间》第 9 章工程附录对齐：在虚空天体页面 (/vble/celestial) 实装「虚空城核心四阶段 首领完整数值总表与日核真终局对账沙盘」。全量收录第一阶段八大水晶、第二阶段五行圣所（金木水火土五灵同台）、第三阶段九大行星守卫（墨丘利至普路托）与第四阶段真终局根源首领「太阳·终焉神威 (boss_sol_invictus, HP 360,000)」SQLite 注册数值与 VOID-C01/C02 跨卷一致性说明。',
    highlights: [
      '实装虚空城核心四阶段 首领（8 水晶 + 5 五行灵神 + 9 行星守卫 + 太阳·终焉神威）HP/ATK/DEF/MDEF/SPD 与奖励检索',
      '支持按四大阶段分类筛选与首领 ID / AI 脚本标识实时关键词过滤',
      '内置 VOID-C01（东方五行 vs 西方四元加虚空）与 VOID-C02（表层终局 Neo Exdeath vs 日核真终局 Sol Invictus）跨卷口径说明',
      '虚空天体顶部补充《VOL.10 三十章水晶与地月正逆五行》白皮书直通胶囊入口'
    ],
    relatedLinks: [
      { label: '虚空天体星象仪', path: '/vble/celestial', icon: '🪐' },
      { label: '虚空城堡白皮书 (VOL.09)', path: '/vble/docs/09_VOID_CASTLE', icon: '🌌' },
      { label: '水晶与正逆五行 (VOL.10)', path: '/vble/docs/10_CRYSTALS_ELEMENTS', icon: '🔮' }
    ]
  },
  {
    id: 'up-roadmap-vol26-15thread-ledger-v359-2026-11-07',
    version: 'v2.2.359',
    date: '2026-11-07',
    title: '架构路线图实装 VOL.26 十五线程 (D01~D13 / T01~T02) 提交审计台账与北窟/风祀台空间门禁合同工作台',
    category: 'system',
    categoryName: '研发规程与提交台账',
    icon: '⚙️',
    tagType: 'success',
    description: '响应《VOL.26 全域研发总规程》附录 A 对齐：在游戏架构路线图 (/vble/roadmap) 实装「D01~D13 / T01~T02 十五线程协同提交审计台账与北窟三层 / 风祀台接线合同」工作台。支持按提交 SHA、模块 Owner、验收指标检索全部 12 组核心合并批次，并直观对比 north_cave (1F~3F) 与 wind_altar_in 的区域等级、Gate 门禁、返场坐标及闭门安全撤离规则。',
    highlights: [
      '实装 D01~D13 开发域与 T01~T02 测试域 12 组关键提交 SHA、交付内容与 exit0 独验记录检索',
      '实装北窟三层 (north_cave ~ north_cave_3) 与风祀台 (wind_altar_in) 空间坐标、门禁与冷读安全合同对照表',
      '路线图顶部新增「全域研发规程 (VOL.26)」白皮书直通按钮与工作台平滑锚点定位',
      '支持按提交哈希、负责模块 (如 D06、T02) 或功能关键词实时过滤审计记录'
    ],
    relatedLinks: [
      { label: '架构演进路线图', path: '/vble/roadmap', icon: '🚀' },
      { label: '全域研发规程 (VOL.26)', path: '/vble/docs/26_LATEST_DEV_SPEC', icon: '⚙️' },
      { label: '白皮书全景目录', path: '/vble/docs', icon: '📚' }
    ]
  },
  {
    id: 'up-scenes-sky15-npc29-studio-v358-2026-11-07',
    version: 'v2.2.358',
    date: '2026-11-07',
    title: '世界场景名录实装 VOL.21 天空之城 15 景交付矩阵与 VOL.20 全域 29 居民双选交互台账工作台',
    category: 'maps',
    categoryName: '天空城拓扑与居民台账',
    icon: '☁️',
    tagType: 'success',
    description: '响应《VOL.20 全域 NPC 深度交互》与《VOL.21 王城建筑群与天空之城》工程附录对齐：在全域世界场景名录 (/vble/scenes) 实装「天空之城 15 景拓扑交付矩阵 & 全域 10 批次 29 居民双选交互台账」双模工作台，支持按场景 ID、身体/路线指标、NPC 批次、宿主场景 (.tscn) 与双选对话文本进行实时检索。',
    highlights: [
      '实装 VOL.21 天空之城 15 景（天空港码头、云上海市四店、中央光之广场至苍穹之巅御座）交付矩阵检索',
      '实装 VOL.20 全域 10 批次 29 位核心居民双选回复台账，完整呈现 npc_id、宿主场景与选项 1/2 文本',
      '世界场景页顶部新增 VOL.20 全域 NPC 双选与 29 居民台账白皮书直通胶囊入口',
      '支持一键切换「天空之城 15 景」与「10 批次 29 居民」视图并实时关键词过滤'
    ],
    relatedLinks: [
      { label: '全域世界场景', path: '/vble/scenes', icon: '🗺️' },
      { label: 'NPC交互白皮书 (VOL.20)', path: '/vble/docs/20_NPC_INTERACTIONS', icon: '🏘️' },
      { label: '天空之城白皮书 (VOL.21)', path: '/vble/docs/21_SKY_CITY_TOWNS', icon: '🏰' }
    ]
  },
  {
    id: 'up-boss-drain-reaper-studio-v357-2026-11-07',
    version: 'v2.2.357',
    date: '2026-11-07',
    title: '首领攻坚库实装 VOL.18【削减】复利衰减与 VOL.19 冥界死神亡语殉爆及三向抉择联合推演工坊',
    category: 'system',
    categoryName: '首领契约与数值沙盘',
    icon: '💀',
    tagType: 'success',
    description: '响应《VOL.18 多阶段首领与剧情连携技》及《VOL.19 冥界骨王与死神》工程附录对齐：在首领攻坚全鉴 (/vble/boss-tactics & /vble/boss-tactics) 实装「剧情技能【削减 (BattleAttributeDrain)】复利衰减与冥界死神亡语殉爆联合推演工坊」。支持 Lv.1~Lv.3 削减比例（普通敌 25%/35%/50%、首领 5%/8%/12%）连续施放复利序列与正值保底 1 实时验算，以及死神 HP<20% 战中三向抉择（和解/死战/封印）的 SPP/AP/EXP/G 奖励倾斜与亡语殉爆承伤公式推演。',
    highlights: [
      '实装 VOL.18 BattleAttributeDrain 复利衰减模拟器，支持 1~10 次连续施放序列推演与正值保底 1 验证',
      '精准呈现 Lv.1(10 SPP) / Lv.2(55 SPP) / Lv.3(160 SPP) 升级消耗及 Lv.3 专属 HP 20% 破甲规则',
      '实装 VOL.19 死神亡语临界殉爆伤害计算器（0.40×Hero.MaxHP + 1.20×Boss.MATK，护盾×0.6、封印×0.5）',
      '支持战中三向抉择（和解/死战/封印）SPP、全队 AP、后备 50% AP 共享及金币经验实时对比'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '👹' },
      { label: '多阶段绝技 (VOL.18)', path: '/vble/docs/18_MULTI_PHASE_BOSS_SKILLS', icon: '⚡' },
      { label: '冥界骨王与死神 (VOL.19)', path: '/vble/docs/19_SKELETON_REAPER_MYTH', icon: '💀' }
    ]
  },
  {
    id: 'up-bestiary-b0650-feather-toc-v356-2026-11-07',
    version: 'v2.2.356',
    date: '2026-11-07',
    title: '全域魔物图鉴实装 B0001~B0650 跨界 14 章总目映射沙盘，修复《裂空之羽》文档目录 Hash 路由冲突',
    category: 'system',
    categoryName: '图鉴总目与阅读器优化',
    icon: '🐉',
    tagType: 'success',
    description: '1. 在全域魔物图鉴 (/vble/monsters) 顶部实装「B0001~B0650 跨界 650 全量魔物 14 主题章总目索引与跨卷映射沙盘」，完整对齐《VOL.17 / VOL.27》附录 D 的 14 大主题章编号区间、代表物种及《VOL.03 / 09 / 10 / 13 / 18 / 19 / 22 / 23》跨卷联动入口；2. 重构《裂空之羽》策划文档阅读器 (/feather/doc) 的目录索引机制，采用平滑锚点滚动替代原生 #hash 链接避免触发 Vue Hash 路由跳出，并新增目录章节实时搜索与移动端折叠目录抽屉。',
    highlights: [
      '魔物图鉴新增 B0001~B0650 十四主题章 650 条目总目检索卡片与跨卷直达按钮',
      '支持按编号区间（如 B0029、B0436）、物种名称或关联白皮书卷号即时过滤 14 大生态章节',
      '修复《裂空之羽》2688 行策划文档点击目录锚点导致 Hash 路由跳转丢失页面的问题',
      '《裂空之羽》文档阅读器新增章节目录关键词过滤框与移动端自适应折叠目录抽屉'
    ],
    relatedLinks: [
      { label: '全域魔物图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '跨界魔物大典 (VOL.27)', path: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC', icon: '🐉' },
      { label: '裂空之羽策划文档', path: '/feather/doc', icon: '🪶' }
    ]
  },
  {
    id: 'up-whitepaper-toc-appendix-v355-2026-11-07',
    version: 'v2.2.355',
    date: '2026-11-07',
    title: '白皮书独立阅览室章节大纲与实机契约附录速查导航上线，27 卷全量参数表与业务工坊双向互通',
    category: 'system',
    categoryName: '阅读器与附录速查',
    icon: '🧭',
    tagType: 'success',
    description: '响应白皮书 27 卷全量参数总表、状态机协议、跨卷映射与验收准则深度扩充（累计新增 1,720+ 行工程附录），独立阅览室 (/vble/docs/:code) 正式实装「卷内章节大纲与实机契约附录速查导航条」：自动提取 Markdown 二三级标题并生成锚点跳转，智能识别参数表/状态机/契约/验收附录支持一键过滤定位；同时全量 27 卷配置双向绑定对应业务交互工坊直通入口，实现从长卷附录速查到实机沙盘演练的毫秒级往返。',
    highlights: [
      '白皮书独立阅览室新增卷内章节大纲 (H2/H3) 自动解析与平滑锚点滚动定位',
      '智能标记「附录/速查/状态机/参数表/验收准则」章节，支持一键过滤仅看核心工程契约附录',
      '27 卷白皮书卡片与独立阅览室顶部全量接入对应业务工坊（剧情/地城/首领/职业/经济/载具等）反向直达入口',
      '同步更新 VOL.01 至 VOL.27 摘要与核心模块标签，对齐 44 节拍矩阵、B0001-B0650 全量魔物索引与 15 线程提交台账'
    ],
    relatedLinks: [
      { label: '白皮书全景目录', path: '/vble/docs', icon: '📚' },
      { label: '游戏设计总纲 (VOL.25)', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '🏛️' },
      { label: '跨界魔物大典 (VOL.27)', path: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC', icon: '🐉' }
    ]
  },
  {
    id: 'up-whitepaper-omni-mesh-v354-2026-10-30',
    version: 'v2.2.354',
    date: '2026-10-30',
    title: '全域 14 大核心系统业务子页面与 27 卷白皮书独立阅览室深度互通直达',
    category: 'system',
    categoryName: '文档生态全域互通',
    icon: '🔗',
    tagType: 'success',
    description: '响应持续深化文档与产品全域互联战略：全站 14 大核心子业务页面（首领攻坚、跨界魔物、系统架构、职业成长、神兵矩阵、七色尾巴、载具飞行、地下城拓扑、史诗编年、虚空天体、战斗法则、秘传绝技、支线寻宝、全域场景）全量接入对应 27 卷白皮书独立阅览室直通胶囊导航！形成“业务页面功能操作 -> 技术白皮书原理研读 -> 独立阅览室高光检索”的完整工程化闭环。',
    highlights: [
      '全站 14 大核心系统子页面顶部全部增设相关权威白皮书直达入口胶囊',
      '跨界首领生态与魔物大典 (VOL.27) 深度对接魔物图鉴与跨界狩猎业务',
      '虚空天体、ATB 时序微秒、四大绝技流派与时空寻宝全面接入专属白皮书直达',
      '打通从业务沙盘试炼到白皮书源码原理研读的双向极速跳转闭环'
    ],
    relatedLinks: [
      { label: '白皮书全景目录', path: '/vble/docs', icon: '📚' },
      { label: '跨界魔物大典', path: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC', icon: '🐉' },
      { label: '战术法则工坊', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-whitepaper-reader-ux-v353-2026-10-30',
    version: 'v2.2.353',
    date: '2026-10-30',
    title: '白皮书独立阅览室深度体验升级：卷内实时全文高亮检索、三档字体排版与五层架构秒级直达',
    category: 'system',
    categoryName: '阅读器体验革新',
    icon: '🔍',
    tagType: 'success',
    description: '响应持续优化阅读与研究体验战略指令：1. 独立白皮书阅览室 (/vble/docs/:code) 正式实装卷内即时搜索过滤栏，支持对数十万字白皮书内的关键词进行实时检索并统计命中匹配数，命中关键词赋予琥珀金高反差高光，大幅提升机制查阅效率；2. 增加紧凑、标准、放大三档专业排版字号与行间距切换按钮，适配不同阅读习惯与长篇研读视力舒适度；3. DocsView 五层架构模型（叙事、关卡、战斗、职业、神兵总纲）每卷右侧新增直接【阅览】跳转按钮，与沙盘推演形成完美双轨协作！',
    highlights: [
      '卷内关键词即时搜索与匹配计数：支持正则转义安全检索，高亮标记所有命中词条',
      '三档字号与排版自适应切换（紧凑 / 标准 / 放大），大幅提升研读舒适度',
      'DocsView 五层架构依赖矩阵全面集成独立阅览室快捷入口，实现沙盘推演与长卷精读双轨协作',
      '白皮书阅读器性能优化，全文渲染毫秒级响应'
    ],
    relatedLinks: [
      { label: '白皮书全景目录', path: '/vble/docs', icon: '📚' },
      { label: '游戏设计总纲', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '🏛️' },
      { label: '全域研发规程', path: '/vble/docs/26_LATEST_DEV_SPEC', icon: '⚙️' }
    ]
  },
  {
    id: 'up-whitepapers-vol27-master-gdd-v352-2026-10-30',
    version: 'v2.2.352',
    date: '2026-10-30',
    title: '全域技术白皮书矩阵重磅升级至 27 卷大典，正式实装游戏设计总纲与研发规程大典',
    category: 'system',
    categoryName: '文档大典升级',
    icon: '📚',
    tagType: 'success',
    description: '持续深化游戏核心文档体系建设：1. 白皮书大典全面升级为 27 卷全域完备矩阵：正式收录 VOL.25《游戏设计总纲与三大支柱》(Master Game Design Document)、VOL.26《全域研发总规程与任务分工矩阵》(Latest Dev Spec) 及 VOL.27《跨界首领生态与全域魔物全景大典》(Cross-World Bosses & Global Bestiary)；2. 全景架构拓扑工坊深度重构，将全量 27 卷白皮书科学划归入叙事编年层、关卡地貌层、战斗数值层、职业导师层与神兵总纲层五大维度，杜绝任何卷册孤立；3. 白皮书独立阅读室 (/vble/docs/:code) 完备支持 VOL.01~VOL.27 的秒级快速检索、连续翻卷与 Markdown 全文极速渲染，增加优雅文件回退容错机制；4. 白皮书索引页与规范契约校验沙盘全面对齐 27 卷大典体系，支持一键导出完整大纲与架构方案书！',
    highlights: [
      '核心白皮书扩容至全域 27 卷：正式编入 VOL.25 设计总纲、VOL.26 研发规程、VOL.27 跨界魔物大典',
      '重构五层架构依赖拓扑模型，27 卷白皮书全部拥有明确架构层级归属与实机映射脚本',
      '白皮书独立全息阅览室完整适配 VOL.01~VOL.27 快捷切卷网格与双向连续翻阅',
      '阅读器内置智能文件名回退解析，确保 Markdown 文档 100% 稳定读取与极速渲染',
      '规范契约强校验沙盘与 API 演练工坊全面升级为 27 卷规范对齐，支持一键导出工业级架构方案书'
    ],
    relatedLinks: [
      { label: '二十七卷白皮书全景目录', path: '/vble/docs', icon: '📚' },
      { label: 'VOL.25 游戏设计总纲', path: '/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT', icon: '🏛️' },
      { label: 'VOL.26 全域研发规程', path: '/vble/docs/26_LATEST_DEV_SPEC', icon: '⚙️' },
      { label: 'VOL.27 跨界魔物大典', path: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC', icon: '🐉' }
    ]
  },
  {
    id: 'up-whitepaper-detail-reader-v351-2026-10-29',
    version: 'v2.2.351',
    date: '2026-10-29',
    title: '全域技术白皮书独立全息阅览室与 Markdown 极速渲染子门户重磅实装',
    category: 'system',
    categoryName: '文档与白皮书',
    icon: '📖',
    tagType: 'success',
    description: '响应深度开发游戏文档战略指令，全面打造独立白皮书阅览子门户 (/vble/docs/:code)：1. 覆盖全域 24 卷十六卷以上技术白皮书与系统设计规范 Markdown 原文（从世界圣经、地貌拓扑、首领攻坚、职业成长到跨界魔物）；2. 顶部集成卷册快速切换网格，支持一键在 VOL.01~VOL.24 之间秒级跳转；3. 深度重构 Markdown 渲染器排版体系，代码高亮、表格边界、引述段落与标题高光均采用高对比度霓虹青白美学，彻底解决看不清隐患；4. 底部支持上一卷/下一卷连续翻阅，并提供一键复制全文 Markdown 与导出 .md 磁盘文件功能；5. 在白皮书索引页全面实装独立阅览直达按钮！',
    highlights: [
      '全新独立页面路由：/docs/:code 技术白皮书独立阅览室',
      '全量支持 VOL.01~VOL.24 二十四卷技术设计白皮书全息 Markdown 渲染',
      '顶部卷册快切导航网格，支持跨卷秒级折跃并自动计算字数与研读耗时',
      '高对比度专业技术文档排版，代码块、表格、引述高亮透亮清晰',
      '底部提供上一卷/下一卷连续翻阅，支持一键复制 Markdown 全文与导出 .md 文件',
      '白皮书列表卡片全面注入【阅读独立全卷 →】直通入口'
    ],
    relatedLinks: [
      { label: '白皮书全景目录', path: '/vble/docs', icon: '📚' },
      { label: '架构白皮书卷一', path: '/vble/docs/01_WORLD_BIBLE', icon: '📖' },
      { label: '首领攻坚白皮书', path: '/vble/docs/03_BOSS_TACTICS', icon: '⚔️' },
      { label: '职业体系白皮书', path: '/vble/docs/04_JOB_SYSTEM', icon: '🌀' }
    ]
  },
  {
    id: 'up-sidequest-teaching-detail-v350-2026-10-29',
    version: 'v2.2.350',
    date: '2026-10-29',
    title: '全域多维独立详情架构终章：全支线任务侦测详单与四大名门绝技秘传独立子门户重磅实装',
    category: 'system',
    categoryName: '独立页面终章',
    icon: '📜',
    tagType: 'success',
    description: '全面实现全域页面全解耦与模块独立化战略愿景：1. 支线任务独立侦测详单 (/vble/sidequests/:id)：深度打通全域支线前置条件、发生区域、专属明怪定位、任务奖励与底层事务隔离校验；2. 绝技秘传独立研习档案 (/vble/teachings/:id)：收录勇者圣所、米西迪亚、东洋五遁与拟态青魔法四大学院导师绝学、实战伤害结算公式、元素克制法则与战术定式；3. 在支线任务列表与秘传绝技列表全面实装一键直达跳转按钮；至此，全站核心业务（英雄、首领、编年史、神装、职业、召唤兽、秘境、支线与秘传）已全部实现高对比度独立子页面化，彻底消除单页性能与排版过载！',
    highlights: [
      '两大全新独立页面路由：/sidequests/:id 与 /teachings/:id',
      '全域核心资产全量实现独立全息子门户跳转体系，杜绝单页长卷过载',
      '支线三阶段闭环推演：前置剧情触发、专属魔物调查交战与一次性交付日志写入',
      '名门绝技公式解算：直观展示真实伤害公式、施法前摇/速度与元素属性克制',
      '全面落地高可读性、高对比度黑金与霓虹青白美学，所有文字与交互按钮无需悬停即可清晰查验',
      '0 TypeScript / Vue 编译错误，保持本地构建轻量化与秒级热重载'
    ],
    relatedLinks: [
      { label: '支线任务列表', path: '/vble/sidequests', icon: '📜' },
      { label: '秘传绝技研习', path: '/vble/teachings', icon: '⚡' },
      { label: '职业体系目录', path: '/vble/jobs', icon: '🌀' },
      { label: '秘境地城总览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-job-summon-dungeon-detail-v349-2026-10-29',
    version: 'v2.2.349',
    date: '2026-10-29',
    title: '全域多维独立详情架构进阶：26职业专精、太古契约巨灵与深渊秘境拓扑独立子门户重磅实装',
    category: 'system',
    categoryName: '独立页面进阶',
    icon: '🔮',
    tagType: 'success',
    description: '持续推进全域页面解耦与独立子页面重构，全面落地三大核心深度系统独立详情门户：1. 职业独立全息档案 (/vble/jobs/:id)：完整收录 26 大经典职业所属水晶系别、固有天赋、ABP 熟练度 1~10 阶成长滑块、六维属性补正与配装模拟联动；2. 契约巨灵独立档案 (/vble/summons/:id)：10+ 传说召唤兽全屏必杀技伤害公式解算、以太共鸣滑块与常驻被动庇护；3. 秘境城镇独立档案 (/vble/dungeons/:id 与 /vble/scenes/:id)：分层地貌拓扑、环境危害侵蚀、遭遇魔物群落与宝箱探索推演；并在职业、召唤兽与秘境列表页全面实装高对比度独立档案跳转入口！',
    highlights: [
      '三大全新独立页面路由：/jobs/:id、/summons/:id 与 /dungeons/:id',
      '26 大经典职业成长树：支持 1~10 阶 ABP 熟练度推演与自由人常驻被动继承验证',
      '太古契约巨灵伤害解算器：可调 100%~300% 以太共鸣深度，计算全屏破韧与神威总伤',
      '秘境地貌分层拓扑检视：模拟 1F~5F 探索遭遇率、机关环境侵蚀危害与宝箱掉落',
      '职业、召唤兽与秘境列表卡片全量注入独立档案跳转按钮，实现全域秒级跨模块折跃',
      '保持全站高对比度深色霓虹美学，文字清晰高亮，杜绝任何需鼠标悬停才显现的低对比排版'
    ],
    relatedLinks: [
      { label: '职业体系目录', path: '/vble/jobs', icon: '🌀' },
      { label: '契约召唤兽', path: '/vble/summons', icon: '🐉' },
      { label: '秘境地城总览', path: '/vble/dungeons', icon: '🏰' },
      { label: '配装模拟工坊', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-multi-detail-subpages-v348-2026-10-29',
    version: 'v2.2.348',
    date: '2026-10-29',
    title: '全域多维独立详情架构：英雄档案、首领拆解、编年史章节与神装全息独立子门户重磅实装',
    category: 'system',
    categoryName: '独立页面架构',
    icon: '🚀',
    tagType: 'success',
    description: '全面响应架构升级指令，彻底解耦单页长卷过载体系，构建四大核心独立全息详情子门户：1. 英雄独立档案 (/vble/characters/:id)：集成六维潜能动态推演、1~99 级实机攻防解算、命之座以太星轨 1~6 阶觉醒详解与终极转职路线；2. 首领攻坚独立战术详单 (/vble/boss-tactics/:id 与 /vble/bosses/:id)：多阶段血量狂暴机制拆解、致命弱点破韧雷达、推荐前排坦克输出阵容与 Godot 4.6 LTS 首领 AI 行为树；3. 纪元剧情独立档案 (/vble/story/:id)：主线 44 节拍演进脉络、守关秘境决战首领、登场核心英雄双向锚定；4. 神装全息独立档案 (/vble/equipment/:id)：+0~+10 极限星纹精炼沙盘、专属极意特效共鸣与锻造素材消耗列表；全面翻新暗部排版对比度，杜绝隐蔽低对比文字，在英雄、首领、编年史、魔物与装备列表均实装醒目折跃按钮！',
    highlights: [
      '四大全新独立页面路由：/characters/:id、/boss-tactics/:id、/story/:id 与 /equipment/:id',
      '高保真高对比度视觉重构：消除低对比隐患，提供清晰透亮的深色黑金/霓虹蓝白排版',
      '全角色六维动态等级解算器：可任意调节 Lv.1~99 动态估算 HP/MP/攻防/速度/暴击实战数值',
      '首领多阶段攻坚机制拆解：常规交战、狂暴转相与终焉灭队倒计时破韧对策全息呈现',
      '主线章节节拍与登场英雄双向索引：深度打通编年史节拍、守关首领与英雄传记跨域折跃',
      '神兵 +1~10 阶精炼沙盘：实时解算星纹精炼属性增幅、专属神器被动词缀与下一阶消耗'
    ],
    relatedLinks: [
      { label: '英雄传记列表', path: '/vble/characters', icon: '👥' },
      { label: '首领攻坚法则', path: '/vble/boss-tactics', icon: '⚔️' },
      { label: '全域世界编年史', path: '/vble/story', icon: '📖' },
      { label: '神装锻造矩阵', path: '/vble/equipment', icon: '🛡️' }
    ]
  },
  {
    id: 'up-gallery-visual-archive-v347-2026-10-29',
    version: 'v2.2.347',
    date: '2026-10-29',
    title: '全域原画全息展馆、太古插画色彩渲染与世界线视觉归档工坊重磅实装',
    category: 'ui',
    categoryName: '视觉与原画',
    icon: '🎨',
    tagType: 'success',
    description: '全面重构升级 GalleryView 实机画廊门户：顶部标章升级为 VBLE Holographic Art Gallery, Primeval Shader & Worldline Visual Archive Studio v2.2.347，新增视觉归档工坊快捷直达；专区重磅实装【全域原画全息展馆、太古插画色彩渲染与世界线视觉归档工坊】（Holographic Matte Painting & Visual Archive Studio）；覆盖四大原画色彩与视觉归档预设（太古创世神殿原画色彩渲染、时空裂隙多维世界线动态立绘、魔导以太光波色彩空间校准、终焉黑洞全息原画防伪与视觉归档）；支持原画色彩饱和度与动态色域 (80%~160%)、高光 HDR 泛光扩散阈值 (0.50~3.00)、纹理超分辨率锐化强度 CAS (0.00~1.00) 与视觉归档历史快照留存深度 (5~50 份) 连续微调；支持开启硬件级 Rec.2020 色调映射、GPU 零拷贝 DMA 纹理流式驻留、太古插画时空水印与防伪验真哈希校验；实时解算渲染色准偏差 (低至 0.28 ΔE)、显存吞吐节省 (高达 68.5%)、HDR 广色域覆盖 (高达 99.8%) 与原画归档验真可信度 (100.0%)；内置五阶段沙盘推演与离线原画世界线归档凭证 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：holographic_matte_painting_shader.gdshader、worldline_visual_archive_manager.gd 与 spatiotemporal_watermark_verifier.gd。',
    highlights: [
      '四大视觉归档预设：太古创世神殿原画、世界线动态立绘、魔导以太光波校准与终焉黑洞全息防伪',
      '四维连续渲染参数：色彩饱和度、高光HDR泛光阈值、CAS锐化强度与快照留存深度',
      '三重高保真渲染策略：Rec.2020色调映射、GPU零拷贝Direct-VRAM驻留与时空隐形防伪水印',
      '动态深层画质指标解算：色准Delta E偏差、显存吞吐节省比、HDR广色域覆盖率与防伪可信度',
      '五阶段视觉流水线推演：色彩空间解码、零拷贝显存驻留、CAS自适应锐化、频域水印嵌入与归档封包',
      'Godot 4.6 LTS 3 Tab 源码展台：开源高维原画着色器、视觉归档管理器与时空水印验真总线'
    ],
    relatedLinks: [
      { label: '实机视觉画廊', path: '/vble/gallery', icon: '🎨' },
      { label: '视觉归档工坊', path: '/vble/gallery#visual-archive-studio', icon: '🌌' },
      { label: '世界线编年史', path: '/vble/story', icon: '📖' }
    ]
  },
  {
    id: 'up-items-adaptive-inventory-v346-2026-10-29',
    version: 'v2.2.346',
    date: '2026-10-29',
    title: '全域道具典籍、药剂炼金合成与背包空间自适应整理工坊重磅实装',
    category: 'equipment',
    categoryName: '道具与背包',
    icon: '🎒',
    tagType: 'success',
    description: '全面重构升级 ItemsView 道具门户：顶部标章升级为 VBLE Item Codex, Alchemy Synthesis & Adaptive Inventory Studio v2.2.346，新增自适应背包整理工坊快捷直达；专区重磅实装【全域道具典籍、药剂炼金合成与背包空间自适应整理工坊】（Adaptive Inventory & Alchemy Studio）；覆盖四大典籍道具与空间整理预设（药剂炼金与消耗品矩阵、传说神兵与附魔材料宝库、任务剧情道具与时空符文石、终极空间背包无损启发式重排）；支持背包格位最大容量 (99~999 格)、炼金暴击加成倍率 (1.00x~5.00x)、背包启发式整理延迟 (1.0~50.0 ms) 与批量丢弃/分解保护阈值 (50%~100% 稀有度) 连续微调；支持开启背包动态启发式压缩 (Heuristic Bin Packing)、稀有炼金催化剂双倍掉落保底 (Catalyst Pity System)、误操作丢弃智能二次拦截校验 (Zero-Loss Interception)；实时解算整理算法吞吐 (高达 999.8 ops/s)、空间利用率 (高达 99.4%)、炼金双倍暴击率 (高达 35.8%) 与误丢弃拦截保护度 (100.0%)；内置五阶段沙盘推演与离线道具空间防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：adaptive_inventory_manager.gd、heuristic_item_sorter.gd 与 batch_alchemy_synthesizer.gd。',
    highlights: [
      '四大道具典籍预设：药剂炼金矩阵、神兵附魔宝库、时空剧情符文石与自适应启发式重排',
      '四维连续空间参数：背包格位容量、炼金暴击倍率、启发式整理延迟与分解保护阈值',
      '三重安全炼金策略：背包启发式动态装箱、炼金催化剂保底机制与误丢弃二次阻断校验',
      '动态深层空间指标解算：整理算法吞吐、空间利用率、炼金双倍暴击率与丢弃拦截保护度',
      '五阶段道具流水线推演：元数据扫描、哈希聚类、装箱重排、炼金催化校验与空间证书封包',
      'Godot 4.6 LTS 3 Tab 源码展台：开源自适应背包空间管理器、启发式排序引擎与批量炼金合成器'
    ],
    relatedLinks: [
      { label: '道具典籍目录', path: '/vble/items', icon: '🎒' },
      { label: '自适应背包工坊', path: '/vble/items#adaptive-inventory-studio', icon: '⚗️' },
      { label: '神装锻造矩阵', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-scenes-world-topology-v345-2026-10-29',
    version: 'v2.2.345',
    date: '2026-10-29',
    title: '全域大地图世界拓扑流、场景碰撞体积热重载与时空传送航标工坊重磅实装',
    category: 'maps',
    categoryName: '大地图拓扑',
    icon: '🗺️',
    tagType: 'success',
    description: '全面重构升级 ScenesView 场景门户：顶部标章升级为 VBLE World Topology Stream, Scene Collision Hot-Reload & Waypoint Warp Studio v2.2.345，新增世界拓扑航标工坊快捷直达；专区重磅实装【全域大地图世界拓扑流、场景碰撞体积热重载与时空传送航标工坊】（World Topology & Waypoint Warp Studio）；覆盖四大世界拓扑与航标预设（三大世界大陆原野、太古遗迹与深渊地宫、深海航道与以太空流、终焉时空裂隙虚空枢纽）；支持分块流式加载视距 (1~8 视距区块)、BVH 包围盒碰撞检测精度 (60~240 Hz)、航标传送折跃吞吐 (500~5000 QPS) 与视锥体遮挡剔除裁剪比 (50%~99%) 连续微调；支持开启零卡顿双缓冲流式装载、服务端/底层连续碰撞强校验 (CCD) 防穿墙、自动化修复异常拓扑传送门死锁；实时解算场景流式平稳度 (高达 99.99%)、碰撞穿透概率 (< 0.0001%)、折跃传送延迟 (低至 0.20 ms) 与遮挡剔除节约算力 (高达 49.5%)；内置五阶段沙盘推演与离线场景拓扑防伪证书 SHA-256 导出；修复商铺装备对比弹窗闭合标签结构；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：world_topology_stream_manager.gd、scene_collision_bvh_engine.gd 与 waypoint_warp_teleport_bus.gd。',
    highlights: [
      '四大世界拓扑预设：大陆原野、深渊地宫、深海以太空流与终焉裂隙虚空枢纽',
      '四维连续流式物理参数：流式加载视距、BVH碰撞精度、航标传送吞吐与遮挡剔除比',
      '三重拓扑容灾策略：零卡顿双缓冲装载、连续碰撞(CCD)强校验与死锁传送门自愈',
      '动态深层场景指标解算：流式平稳度、碰撞穿透概率、折跃传送延迟与遮挡剔除节约率',
      '五阶段拓扑流推演沙盘：拓扑扫描、BVH重构、异步双缓冲预载、传送门握手与证书封包',
      'Godot 4.6 LTS 3 Tab 源码展台：开源世界拓扑流式总监、碰撞BVH引擎与航标折跃总线'
    ],
    relatedLinks: [
      { label: '全域场景生态', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界拓扑航标工坊', path: '/vble/scenes#world-topology-studio', icon: '🌌' },
      { label: '底层系统架构', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-search-semantic-warp-v344-2026-10-29',
    version: 'v2.2.344',
    date: '2026-10-29',
    title: '全域时空裂隙全息全局搜索引擎、高维分词倒排索引与跨模块语义穿梭工坊重磅实装',
    category: 'system',
    categoryName: '全局检索',
    icon: '🔍',
    tagType: 'info',
    description: '全面重构升级 SearchView 全局搜索门户：顶部标章升级为 VBLE Holographic Omni-Search, Cross-Module Inverted Index & Semantic Warp Studio v2.2.344，新增高维语义穿梭工坊快捷直达；专区重磅实装【全域时空裂隙全息全局搜索引擎、高维分词倒排索引与跨模块语义穿梭工坊】（Omni Search & Semantic Warp Router）；覆盖四大高维语义检索预设（实体全息知识图谱穿梭、拼音与编辑距离自愈纠错、BM25与向量混合加权重排、零延迟超空间折跃路由）；支持模糊容错匹配容限 (50%~100%)、N-Gram 切词采样粒度 (2~6 字符)、BM25 与向量重排权重平衡 Alpha (0.00~1.00) 与全局候选召回上限 (10~200 条) 连续微调；支持跨模块知识图谱关联多跳展开、拼音首字母缩写/全拼模糊纠错、零拷贝只读内存哈希索引；实时解算平均检索延迟 (低至 1.8 μs)、倒排索引命中率 (高达 99.99%)、图谱因果关联度 (高达 99.9 Pt) 与语义召回精准率 (高达 99.9%)；内置五阶段沙盘推演与离线高维检索防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：omni_search_vector_indexer.gd、knowledge_graph_traversal_router.gd 与 fuzzy_edit_distance_pinyin_engine.gd。',
    highlights: [
      '四大高维检索预设：实体知识图谱穿梭、拼音编辑距离自愈、BM25向量混合重排与零延迟折跃路由',
      '四维连续倒排索引参数：模糊容错容限、N-Gram切词粒度、BM25-向量加权Alpha与候选召回上限',
      '三重高维加速策略：知识图谱因果多跳展开、拼音全拼缩写自愈纠错与零拷贝哈希索引',
      '动态深层检索指标解算：微秒平均延迟、倒排索引命中率、图谱因果关联度与语义召回精准率',
      '五阶段检索折跃流水线：N-Gram哈希切词、编辑距离拼音展开、图谱多跳关联、混合归一重排与路由证书封包',
      'Godot 4.6 LTS 3 Tab 源码展台：开源多维实体向量索引器、知识图谱路由分发器与拼音纠错引擎'
    ],
    relatedLinks: [
      { label: '全域搜索引擎', path: '/vble/search', icon: '🔍' },
      { label: '语义穿梭工坊', path: '/vble/search#semantic-warp-studio', icon: '🚀' },
      { label: '核心架构白皮书', path: '/vble/docs', icon: '📚' }
    ]
  },
  {
    id: 'up-home-cosmic-navigation-v343-2026-10-29',
    version: 'v2.2.343',
    date: '2026-10-29',
    title: '全域时空裂隙双月宇宙门户总览、世界线态势雷达与全景航行中枢工坊重磅实装',
    category: 'ui',
    categoryName: '宇宙门户',
    icon: '🌌',
    tagType: 'info',
    description: '全面重构升级 HomeView 门户首页：顶部单机发布广播条升级为【v2.2.343 双月宇宙旗舰版】，新增世界线雷达与航行中枢快捷直达；专区重磅实装【全域时空裂隙双月宇宙门户总览、世界线态势雷达与全景航行中枢工坊】（Cosmic Portal Hub & Spatiotemporal Navigation Studio）；覆盖四大宇宙世界线态势预设（Alpha 原初稳态世界线、Beta 时空坍缩分歧世界线、Gamma 星天维度升维世界线、Omega 终焉虚空创世纪世界线）；支持世界线分歧变动率 (0.000%~5.000%)、太古晶石共鸣通量 (50~500 FLX)、跨位面量子纠缠通信频宽 (500~10000 QPS) 与时空折跃航行精度 (90.00%~100.00%) 连续微调；支持锁定原初基准现实锚点、实时逆转熵增平抑力场、自动化位面谐振同步协调；实时解算因果稳态指数 (高达 99.999%)、坍缩预警倒计时 (高达 124,500 纪元秒)、瞬时折跃能级 (高达 8.95 × 10¹⁸ J) 与多元宇宙繁荣评级 (高达 EX·太古永恒秩序)；内置五阶段沙盘推演与离线双月宇宙态势防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：cosmic_worldline_radar_solver.gd、spatiotemporal_navigation_bus.gd 与 entropy_suppression_field_governor.gd。',
    highlights: [
      '四大宇宙世界线态势预设：Alpha 原初稳态、Beta 时空坍缩、Gamma 星天升维与 Omega 创世纪',
      '四维连续多元宇宙调控参数：分歧变动率、晶石共鸣通量、量子纠缠频宽与时空折跃精度',
      '三重因果律保护机制：锁定原初基准现实锚点、实时逆转熵增平抑力场与自动化位面谐振',
      '动态深层宇宙指标解算：因果稳态指数、坍缩预警倒计时、瞬时折跃能级与宇宙繁荣评级',
      '五阶段态势解算折跃流水线：双月宇宙定位、变动率张量求解、平抑力场注入、超空间航道拓扑与证书归档',
      'Godot 4.6 LTS 3 Tab 源码展台：开源世界线态势解算核心、超空间航行路由总线与熵增平抑力场控制器'
    ],
    relatedLinks: [
      { label: '双月宇宙门户首页', path: '/vble', icon: '🌌' },
      { label: '时空航行中枢', path: '/vble#cosmic-navigation-studio', icon: '🧭' },
      { label: '底层系统架构', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-modifier-gm-hotpatch-v342-2026-10-29',
    version: 'v2.2.342',
    date: '2026-10-29',
    title: '全域独立 GM 内存热补丁控制台、属性解限注入沙箱与底层反作弊调试工坊重磅实装',
    category: 'system',
    categoryName: 'GM调试',
    icon: '💾',
    tagType: 'error',
    description: '全面重构升级 ModifierView GM 属性控制台门户：顶部标章升级为 VBLE GM Memory Hot-Patch, Stat Uncap Injection & Anti-Cheat Debugger Studio v2.2.342，新增 GM 内存热补丁工坊快捷直达；专区重磅实装【全域独立 GM 内存热补丁控制台、属性解限注入沙箱与底层反作弊调试工坊】（GM Memory Hot-Patch & Stat Uncap Sandbox）；覆盖四大 GM 调试注入预设（太古创世无敌态、神威解限一击必杀、零延迟时空时停先攻、虚空千倍聚敛宝库）；支持内存热补丁注入深度 (1~10 级虚表寻址)、ATB 频率超频倍率 (100%~5000%)、全局属性倍率扩张 (1~100x) 与调试环境反作弊旁路容限 (50%~100%) 连续微调；支持锁死全队 HP/MP 绝对极值 (99,999,999)、旁路全技能公共冷却与咏唱耗时、开启影子内存差分隔离审计；实时解算瞬时战力峰值 (高达 99,999,999 Pt)、单击极值估算 (高达 99,999,999 Dmg)、内存注入延迟 (低至 1.5 μs) 与沙箱稳态指数 (高达 99.99%)；内置五阶段沙盘推演与离线 GM 调试授权防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：gm_memory_hotpatch_controller.gd、stat_uncap_injection_pipeline.gd 与 shadow_memory_audit_guard.gd。',
    highlights: [
      '四大 GM 调试预设：创世无敌态、神威解限一击必杀、零延迟时空时停与虚空千倍宝库',
      '四维连续注入调试参数：内存热补丁深度、ATB超频倍率、属性倍率扩张与反作弊旁路容限',
      '三重 GM 锁定与审计机制：HP/MP 9999万极值锁定、GCD 强制旁路与双副本影子内存差分',
      '动态深层调试指标解算：瞬时战力峰值、单击极值估算、内存注入微秒延迟与沙箱稳态指数',
      '五阶段内存热重载流水线：内存定位、影子差分基准、字节码热注入、异常溢出隔离与证书封包',
      'Godot 4.6 LTS 3 Tab 源码展台：开源 GM 动态寻址控制器、属性极值解算管线与影子审计器'
    ],
    relatedLinks: [
      { label: 'GM 属性修改器', path: '/vble/modifier', icon: '🛠️' },
      { label: '内存热补丁工坊', path: '/vble/modifier', icon: '💾' },
      { label: '英雄属性总览', path: '/vble/attributes', icon: '📊' }
    ]
  },
  {
    id: 'up-docs-whitepaper-traceability-v341-2026-10-29',
    version: 'v2.2.341',
    date: '2026-10-29',
    title: '全域十六卷技术白皮书语义溯源、规范契约强校验与架构演进工坊重磅实装',
    category: 'system',
    categoryName: '文档架构',
    icon: '📚',
    tagType: 'info',
    description: '全面重构升级 DocsView 技术文档门户：顶部标章升级为 VBLE Whitepaper Semantic Traceability, Contract Validation & Spec Evolution Studio v2.2.341，新增白皮书语义溯源与契约校验工坊快捷直达；专区重磅实装【全域十六卷技术白皮书语义溯源、规范契约强校验与架构演进工坊】（Whitepaper Traceability & Contract Verifier Studio）；覆盖四大核心契约领域（L1 叙事与世界观契约、L2 ATB 回合数值物理法则、L3 底层架构微秒调度契约、L4 时空宏观经济与资产守恒）；支持契约校验严格级别 (70%~100%)、语义溯源穿透深度 (1~10 级)、冗余依赖裁剪比率 (50%~100%) 与跨卷交叉校验吞吐 (100~2000 QPS) 连续微调；支持阻止环形依赖死锁 (Tarjan 强连通分量算法实时熔断)、强制 GDScript 4.6 LTS 强类型契约与自动生成 GUT 单元测试代码；实时解算架构健康度评分 (高达 99.9 Pt)、契约冲突概率 (< 0.0001%)、校验解算延迟 (低至 0.25 ms) 与规范完备度覆盖率 (高达 100.0%)；内置五阶段沙盘推演与离线架构方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：whitepaper_spec_contract_validator.gd、cross_volume_traceability_graph.gd 与 spec_to_gut_test_generator.gd。修复阅读抽屉层级包裹，提升全屏体验。',
    highlights: [
      '四大核心契约域：叙事世界观、ATB回合数值法则、底层微秒调度与时空宏观经济',
      '四维连续静态分析参数：契约校验严格级、语义溯源穿透深度、冗余依赖裁剪比与交叉校验吞吐',
      '三重架构强约束策略：Tarjan 环形死锁熔断、GDScript 4.6 强类型签名强制与 GUT 测试生成',
      '动态深层架构指标解算：健康度评分、契约冲突概率、校验解算延迟与规范完备度覆盖率',
      '五阶段语义溯源流水线：AST 提取、Tarjan 拓扑阻断、强类型静态扫描、极值边界解算与证书归档',
      'Godot 4.6 LTS 3 Tab 源码展台：开源白皮书规范契约校验器、跨卷依赖图与 GUT 测试生成器'
    ],
    relatedLinks: [
      { label: '核心白皮书全鉴', path: '/vble/docs', icon: '📚' },
      { label: '语义溯源工坊', path: '/vble/docs', icon: '🔬' },
      { label: '底层系统架构', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-roadmap-epoch-voting-v340-2026-10-29',
    version: 'v2.2.340',
    date: '2026-10-29',
    title: '纪元演化路线蓝图、全息功能里程碑与玩家共创投票工坊重磅实装',
    category: 'system',
    categoryName: '路线规划',
    icon: '🚀',
    tagType: 'warning',
    description: '全面重构升级 RoadmapView 路线图门户：顶部标章升级为 VBLE Epoch Evolution Roadmap Blueprint, Holographic Milestone & Community Voting Studio v2.2.340，新增纪元演化与共创工坊快捷直达；专区重磅实装【纪元演化路线蓝图、全息功能里程碑与玩家共创投票工坊】（Epoch Evolution & Voting Matrix Studio）；覆盖四大纪元演化原型（第一纪元·晶石共振之初、第二纪元·时空裂隙坍缩、第三纪元·星天维度升维、第四纪元·终焉虚空创世纪）；支持玩家共创投票共识加权比 (50%~100%)、里程碑攻坚迭代冲刺周期 (7~60 天)、功能特性灰度金丝雀分流 (5%~50%) 与路线图准时交付置信度 (60%~99%) 连续微调；支持社区万赞提案直接免审纳入核心主干、灰度异常时毫秒级自动静默无损回滚、跨大纪元存档数据 100% 结构无损升级；实时解算纪元全息推进度 (高达 99.9%)、玩家社区共创共识度 (高达 99.9%)、功能迭代节拍 (低至 1.1 天/项) 与架构总师考评评级 (高达 EX·全域太古星海天象引航官)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：epoch_evolution_roadmap_manager.gd、community_voting_consensus_bus.gd 与 canary_rollout_rollback_guard.gd。',
    highlights: [
      '四大演化纪元原型：晶石共振之初、时空裂隙坍缩、星天维度升维与终焉虚空创世纪',
      '四维连续规划治理参数：投票共识加权比、攻坚冲刺周期、金丝雀分流比与准时置信度',
      '三重架构治理破限特权：万赞提案免审直通、灰度异常毫秒级回滚与跨纪元存档无损迁移',
      '动态深层蓝图指标解算：纪元全息推进度、社区共识度、功能迭代节拍与架构总师评级',
      '五阶段路线推演沙盘：权值聚合、路径敏捷对齐、金丝雀压测、迁移签名对齐与证书封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源纪元演化总监、共创投票总线与金丝雀断路器'
    ],
    relatedLinks: [
      { label: '游戏架构路线图', path: '/vble/roadmap', icon: '🚀' },
      { label: '纪元共创工坊', path: '/vble/roadmap', icon: '🗳️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-systems-micro-loop-v339-2026-10-29',
    version: 'v2.2.339',
    date: '2026-10-29',
    title: '全域底层核心系统架构、微秒级主循环调度与内存稳态工坊重磅实装',
    category: 'system',
    categoryName: '底层系统',
    icon: '⚙️',
    tagType: 'info',
    description: '全面重构升级 SystemsView 核心架构门户：顶部标章升级为 VBLE Core Architecture Systems, Microsecond Main Loop & Memory Steady State Studio v2.2.339，新增微秒主循环与内存稳态工坊快捷直达；专区重磅实装【全域底层核心系统架构、微秒级主循环调度与内存稳态工坊】（Microsecond Main Loop & Memory Steady State Studio）；覆盖四大底层架构原型（微秒光纤纤程调度器·非抢占协作主循环流、SLAB 页式内存对齐池·零碎片堆栈防抖动流、L1/L2 缓存行一致性拓扑·伪共享避免与向量指令流、三重内存镜像容灾断路·硬件异常静默热恢复流）；支持主循环单帧硬预算微秒 (5,000~16,666 µs)、SLAB 专属预分配内存池 (128~1,024 MB)、微秒纤程时间片轮转粒度 (10~200 µs) 与 GC 垃圾回收硬上限微秒 (100~2,000 µs) 连续微调；支持战斗主循环每 Tick 零堆动态分配、全域物理与技能判定强确定性、内存段错误硬件信号热捕捉免崩溃；实时解算主循环微秒级抖动 (低至 0.28 µs)、内存碎片率 (低至 0.01%)、无泄漏稳态运行时间 (99,999+ h) 与架构师考评评级 (高达 EX·全域太古星海天象引航官)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：microsecond_fiber_scheduler.gd、slab_memory_pool_allocator.gd 与 crash_resilient_state_guard.gd。',
    highlights: [
      '四大系统架构原型：微秒光纤纤程调度器、SLAB 页式内存池、L1/L2 缓存一致性与三重内存镜像',
      '四维连续内核物理参数：单帧硬预算微秒、SLAB 预分配池容量、纤程时间片粒度与 GC 延迟上限',
      '三重架构破限特权：每 Tick 零动态分配、全域强确定性定点数与硬件段错误热隔离免崩',
      '动态深层内核指标解算：微秒级主循环抖动、碎片率、无泄漏长效运行期与架构师评级',
      '五阶段内核推演沙盘：缓存行预热、定长分块对齐、无锁队列分发、零分配压测与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源纤程调度器、SLAB 内存池分配器与段错误隔离器'
    ],
    relatedLinks: [
      { label: '底层系统架构', path: '/vble/systems', icon: '⚙️' },
      { label: '微秒主循环工坊', path: '/vble/systems', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-news-operations-calendar-v338-2026-10-29',
    version: 'v2.2.338',
    date: '2026-10-29',
    title: '官方运营快讯发布矩阵、全服活动历法与限时福利兑换工坊重磅实装',
    category: 'ui',
    categoryName: '运营快讯',
    icon: '🎁',
    tagType: 'success',
    description: '全面重构升级 NewsView 资讯中心门户：顶部标章升级为 VBLE Operations Matrix, Event Calendar & Welfare Redemption Studio v2.2.338，新增运营活动与福利工坊快捷直达；专区重磅实装【官方运营快讯发布矩阵、全服活动历法与限时福利兑换工坊】（Operations Matrix & Welfare Calendar Studio）；覆盖四大活动运营原型（周年庆典大狂欢·太古以太结晶千抽与全服神兵狂欢流、虚空裂隙赛季远征·深渊首领天梯竞速与限时称号流、日月食纪元庆典·双月共振全图爆率翻倍与绝版幻化流、跨服公会远征战·巨神兵要塞争夺与全域物价平抑流）；支持限时福利兑换倍率增幅 (1.0x~10.0x)、全服活动历法提前预警时限 (6~72 h)、跨服快讯同步微秒容错延迟 (10~150 ms) 与庆典保底代币返还比率 (10%~50%) 连续微调；支持离线回归玩家一键无损补领全部未领福利、全区全服通用兑换码动态生成校验、全息女巫攻击防脚本作弊拦截守卫；实时解算全服福利总估值 (突破 8,000 万以太以上)、活动参与热度 (高达 99.9%)、快讯广播延迟 (低至 1.2 ms) 与官方运营官考评评级 (高达 EX·全域太古星海天象引航官)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：operations_calendar_manager.gd、welfare_redemption_validator.gd 与 anti_sybil_airdrop_guard.gd。',
    highlights: [
      '四大活动运营原型：周年庆典狂欢、虚空裂隙赛季、日月食纪元与跨服要塞争夺战',
      '四维连续运营排期参数：福利兑换倍率、历法预警时限、跨服容错延迟与保底返还比率',
      '三重运营破限特权：离线回归无损补发、全服通用防伪兑换码与女巫防脚本守卫',
      '动态深层运营指标解算：全服福利总估值、活动参与热度、快讯广播延迟与运营官评级',
      '五阶段运营推演沙盘：历法对齐、抗碰撞哈希计算、女巫特征过滤、礼包空投与签名封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源活动历法调度器、福利兑换校验器与女巫防刷守卫'
    ],
    relatedLinks: [
      { label: '官方资讯中心', path: '/vble/news', icon: '📢' },
      { label: '运营活动福利工坊', path: '/vble/news', icon: '🎁' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-celestial-slingshot-warp-v337-2026-10-29',
    version: 'v2.2.337',
    date: '2026-10-29',
    title: '全域天体星图编年史、黑洞引力弹弓与光阴裂缝折跃工坊重磅实装',
    category: 'system',
    categoryName: '虚空天体',
    icon: '🪐',
    tagType: 'info',
    description: '全面重构升级 CelestialView 虚空天体门户：顶部标章升级为 VBLE Constellation Chronicle, Black Hole Slingshot & Spacetime Rift Warp Studio v2.2.337，新增引力弹弓折跃工坊快捷直达；专区重磅实装【全域天体星图编年史、黑洞引力弹弓与光阴裂缝折跃工坊】（Black Hole Slingshot & Warp Matrix Studio）；覆盖四大天体折跃原型（超大质量黑洞加尔冈天·引力红移视界与光年弹弓流、中子脉冲星灯塔·极端磁星偏振与毫秒级折跃定锚流、时空爱因斯坦-罗森桥·双向虫洞引力坍缩折叠流、太古宇宙弦拓扑·负能量张力切变与光速超越流）；支持引力弹弓曲率加速度 (1.0~50.0 G)、时空裂缝折叠压缩比 (50%~99%)、视界临界安全掠过近心距 (0.1~5.0 AU) 与快子脉冲推进超光速倍率 (2.0x~30.0x) 连续微调；支持能层彭罗斯过程 100% 负能量汲取、柯罗诺斯潮汐阻尼抵消千万重力超载、奇点坍缩时空倒流毫秒级紧急回溯；实时解算折跃折算极速 (突破 60.0c 以上)、引力助推转换能效 (高达 99.9%)、时空曲率稳态率 (高达 99.9%) 与深空航行大师评级 (高达 EX·全域太古星海天象引航官)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：blackhole_slingshot_trajectory_solver.gd、spacetime_rift_warp_manifold.gd 与 penrose_energy_extraction_core.gd。',
    highlights: [
      '四大天体折跃原型：黑洞加尔冈天、中子脉冲星灯塔、爱因斯坦-罗森桥与太古宇宙弦',
      '四维连续相对论物理参数：弹弓曲率加速度、时空折叠压缩比、视界近心距与快子倍率',
      '三重深空折跃特权：能层彭罗斯负能量抽取、柯罗诺斯潮汐阻尼与时空紧急倒流回溯',
      '动态深层航行指标解算：超光速折跃极速、引力助推转换能效、曲率稳态率与引航官评级',
      '五阶段相对论推演沙盘：能层轨道捕获、彭罗斯逆流喷射、四维流形折叠、快子弹射与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源弹弓轨道解算器、时空裂缝折叠流形与能层彭罗斯核心'
    ],
    relatedLinks: [
      { label: '虚空天体与引力', path: '/vble/celestial', icon: '🪐' },
      { label: '引力弹弓折跃工坊', path: '/vble/celestial', icon: '🌀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-teachings-arcana-codex-v336-2026-10-29',
    version: 'v2.2.336',
    date: '2026-10-29',
    title: '太古奥术导师法典、全系元素反应链与法术超载工坊重磅实装',
    category: 'system',
    categoryName: '秘传绝技',
    icon: '✨',
    tagType: 'info',
    description: '全面重构升级 TeachingsView 秘传绝技门户：顶部标章升级为 VBLE Ancient Arcana Codex, Elemental Chain & Spell Overload Studio v2.2.336，新增奥术法典反应工坊快捷直达；专区重磅实装【太古奥术导师法典、全系元素反应链与法术超载工坊】（Ancient Arcana Codex & Elemental Chain Studio）；覆盖四大导师奥术原型（米西迪亚双圣大导师·黑白两极超魔导裂解流、青魔法院院长·百兽形态拟态与生命汲取流、东洋忍宗宗师·五遁秘忍雷火交织流、星界时空大执政官·重力超载与时间停滞回响流）；支持奥术全系共振谐波率 (50%~100%)、元素反应连锁递归深度 (2~8 阶)、法术超载充能涌流比 (100%~400%) 与太古法脉以太能耗减免 (20%~80%) 连续微调；支持元素连锁反应抹除内部冷却、学徒受传瞬间解锁满阶奥义熟练、终极奥术毁灭法术超越 99,999 破限；实时解算元素连锁奥术总爆发 (突破 4,500 万以上)、法术超载矩阵稳态率 (高达 99.9%)、以太法力循环节约率 (高达 99.9%) 与奥术大导师评级 (高达 EX·米西迪亚太古极意法皇)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：ancient_arcana_codex_engine.gd、spell_overload_surge_reactor.gd 与 elemental_reaction_bus.gd。',
    highlights: [
      '四大导师奥术原型：米西迪亚双圣、青魔法院院长、东洋忍宗宗师与星界时空大执政官',
      '四维连续奥术反应参数：全系共振率、连锁递归深度、超载涌流比与以太能耗减免',
      '三重奥术解限特权：元素连锁零冷却、学徒瞬间满阶奥义与终极禁咒破限爆发',
      '动态深层法能指标解算：元素连锁总爆发、超载矩阵稳态率、以太节约率与极意法皇评级',
      '五阶段奥术沙盘推演：法典星盘校准、全相连锁反应、以太超载压缩、禁咒解限轰鸣与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源太古奥术法典、法术超载反应堆与元素反应总线'
    ],
    relatedLinks: [
      { label: '秘传绝技研习院', path: '/vble/teachings', icon: '✨' },
      { label: '奥术法典工坊', path: '/vble/teachings', icon: '📖' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-characters-constellation-orbit-v335-2026-10-29',
    version: 'v2.2.335',
    date: '2026-10-29',
    title: '全域英雄命座星轨、光暗双宿觉醒与羁绊共振工坊重磅实装',
    category: 'npc',
    categoryName: '英雄传记',
    icon: '👥',
    tagType: 'warning',
    description: '全面重构升级 CharactersView 英雄传记门户：顶部标章升级为 VBLE Constellation Orbit, Light & Dark Awakening & Bond Resonance Studio v2.2.335，新增命座星轨羁绊工坊快捷直达；专区重磅实装【全域英雄命座星轨、光暗双宿觉醒与羁绊共振工坊】（Constellation Orbit & Bond Resonance Studio）；覆盖四大命座觉醒原型（晨辉骑士黎川·光之宿命六阶命座与全军圣佑流、疾风剑客卫珩·疾风剑意星轨与十段暴风连斩流、白魔导昼隐·天国圣歌星图与全员免死逆生流、暗之死囚纳哈特·深渊裂隙暗蚀与虚空复仇斩流）；支持命座星轨灵魂同步率 (50%~100%)、光暗双宿羁绊共振度 (100%~300%)、超新星觉醒神威持续时长 (5.0~30.0 s) 与极意奥义连携爆发倍率 (2.0x~10.0x) 连续微调；支持光与暗双宿相生豁免属性互斥、羁绊满溢伙伴毫秒级自动协防反击、觉醒奥义极限伤害超越 9,999,999 破限；实时解算命座觉醒连携爆发 (高达 5,000 万以上)、羁绊双宿共振能效 (高达 99.9%)、全队星辉圣佑稳态率 (高达 99.9%) 与英雄星盘导师考评 (高达 EX·太古光暗双宿星轨统帅)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：hero_constellation_orbit_engine.gd、light_dark_bond_resonance_bus.gd 与 transcendent_awakening_controller.gd。',
    highlights: [
      '四大命座觉醒原型：晨辉骑士黎川、疾风剑客卫珩、白魔导昼隐与暗之死囚纳哈特',
      '四维连续命座星轨参数：灵魂同步率、双宿羁绊共振度、超新星持续时长与奥义爆发倍率',
      '三重双宿相生破限特权：豁免光暗互斥、伙伴毫秒协防反击与觉醒奥义伤害破限',
      '动态深层星轨指标解算：连携爆发总伤、羁绊共振能效、星辉圣佑稳态率与星盘统帅评级',
      '五阶段星盘推演沙盘：经纬度捕获、相位校准、基因锁解除、光环聚能与方案证书封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源命座星轨引擎、光暗羁绊总线与超新星觉醒控制器'
    ],
    relatedLinks: [
      { label: '英雄传记与命座', path: '/vble/characters', icon: '👥' },
      { label: '命座星轨羁绊工坊', path: '/vble/characters', icon: '🌌' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-armory-affix-equilibrium-v334-2026-10-29',
    version: 'v2.2.334',
    date: '2026-10-29',
    title: '全角色配装沙盘模拟器、词缀平衡推演与属性极值工坊重磅实装',
    category: 'equipment',
    categoryName: '配装极值',
    icon: '⚖️',
    tagType: 'warning',
    description: '全面重构升级 ArmorySimulatorView 配装沙盘门户：顶部标章升级为 VBLE Armory Sandbox, Affix Equilibrium & Stat Extremum Studio v2.2.334，新增全角色词缀平衡与属性极值工坊快捷直达；专区重磅实装【全角色配装沙盘模拟器、词缀平衡推演与属性极值工坊】（Affix Equilibrium & Stat Extremum Studio）；覆盖四大配装极值原型（巴兹·太古鸡刀逃跑极速暴击流、蕾娜·太古神盾全域回生壁垒流、加拉夫·王者之剑全抗破邪神威流、法利斯·与一之弓四连乱击破甲流）；支持全装备词缀平衡推演系数 (50%~100%)、属性极值突破硬上限 (255~999 点)、八连乱击多段伤害穿透倍率 (1.0x~8.0x) 与四人战队配装共鸣光环半径 (5.0~30.0 m) 连续微调；支持抹除重型武器行动条惩罚延迟、突破单双持限制全武器二刀流、词缀属性溢出自动转化为真实攻击力；实时解算战队综合伤害秒伤 (突破 5,000 万)、词缀平衡收敛指数 (高达 99.9%)、战队配装免伤稳态率 (高达 99.9%) 与配装神匠评级 (高达 EX·太古神兵八连乱击圣皇)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：affix_equilibrium_engine.gd、rapid_fire_multi_hit_resolver.gd 与 universal_dual_wield_governor.gd。',
    highlights: [
      '四大配装极值原型：巴兹极速鸡刀、蕾娜圣域回生、加拉夫王者破邪与法利斯神射乱击',
      '四维连续配装物理参数：词缀平衡系数、属性极值上限、八连乱击倍率与共鸣光环半径',
      '三重配装解限特权：重型武器零延迟、全武器自由二刀流与词缀溢出真伤动态转化',
      '动态深层配装指标解算：战队综合秒伤、词缀收敛指数、配装免伤稳态率与配装神匠评级',
      '五阶段配装推演沙盘：神兵共振匹配、张量平衡拟合、二刀流乱击解算、极值溢出注入与方案导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源词缀平衡引擎、八连乱击判定总线与全武器二刀流仲裁器'
    ],
    relatedLinks: [
      { label: '角色配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '词缀极值工坊', path: '/vble/armory', icon: '⚖️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-attributes-armor-pen-v333-2026-10-29',
    version: 'v2.2.333',
    date: '2026-10-29',
    title: '角色六维基础属性、防御穿透衰减与战力综合解算工坊重磅实装',
    category: 'system',
    categoryName: '属性战力',
    icon: '🛡️',
    tagType: 'success',
    description: '全面重构升级 AttributesView 属性全典门户：顶部标章升级为 VBLE Hexagon Dimensions, Armor Pen Attenuation & Composite Power Studio v2.2.333，导航栏新增【角色六维基础属性、防御穿透衰减与战力综合解算工坊】（Hexagon Stats & Armor Pen Matrix Studio）；覆盖四大六维战力原型（狂战士·力量主宰与破甲穿透毁灭流、大贤者·智力精神双峰与魔法绝对穿透流、影刃刺客·极速身法与背刺必定真实伤害流、圣殿壁垒·体质耐力超载与伤害绝对衰减流）；支持物理/魔法防御穿透深度 (10%~90%)、护甲减伤非线性衰减指数 (0.50~2.00)、六维基础属性成长增幅倍率 (1.0x~5.0x) 与综合战力归一化加权系数 (100~500) 连续微调；支持豁免目标硬编码护甲硬直上限、启用六维协同二次方伤害增长、穿透溢出时 100% 转化真实创伤；实时解算穿透综合伤害倍率 (高达 +780%)、击穿敌方减伤比 (高达 99.0%)、英雄综合六维战力指数 (突破 600,000 以上) 与属性架构大师评级 (高达 EX·全域六维极值神算尊者)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：armor_penetration_damage_solver.gd、hexagon_stat_growth_tensor.gd 与 true_damage_injection_pipeline.gd。',
    highlights: [
      '四大六维战力原型：狂战士破甲、大贤者魔能贯穿、影刃刺客真伤与圣殿壁垒绝对衰减',
      '四维连续属性力矩参数：防御穿透深度、减伤衰减指数、六维成长倍率与综合战力加权系数',
      '三重属性破限特权：豁免固有减伤壁垒、六维协同二次方增幅与穿透溢出真伤动态注入',
      '动态深层数值指标解算：穿透综合伤害倍率、击穿敌方减伤比、综合战力指数与神算尊者评级',
      '五阶段属性沙盘推演：基准力矩投射、对数曲线拟合、溢出真伤解算、归一化加权与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源防御穿透解算器、六维成长张量与真伤动态注入管道'
    ],
    relatedLinks: [
      { label: '属性计算与成长', path: '/vble/attributes', icon: '📊' },
      { label: '穿透衰减战力工坊', path: '/vble/attributes', icon: '🛡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-jobs-crystal-passive-rebirth-v332-2026-10-29',
    version: 'v2.2.332',
    date: '2026-10-29',
    title: '三十全职业水晶转职树、被动技能融合与奥义转生工坊重磅实装',
    category: 'system',
    categoryName: '职业转职',
    icon: '🔮',
    tagType: 'success',
    description: '全面重构升级 JobsView 职业全典门户：顶部标章升级为 VBLE Crystal Tree, Passive Fusion & Secret Rebirth Studio v2.2.332，导航栏新增【三十全职业水晶转职树、被动融合与奥义转生工坊】（Crystal Tree & Passive Fusion Studio）；覆盖四大水晶转生原型（太古圣骑士·太古庇护与双持神圣双剑流、湮灭黑魔导士·四重元素超魔导核爆崩解流、幻影极意忍者·二刀流双持飞镖绝对暴击流、时空魔导师·全息加速时间静止与重力坍缩流）；支持水晶共振同调谐波率 (50%~100%)、被动技能融合槽位容量 (4~16 槽)、转生全属性继承倍率 (110%~250%) 与奥义冷却极速缩减率 (20%~80%) 连续微调；支持突破职业界限全被动自由融合、ABP 满级溢出自动转生奥义点、奥义转生超越 999,999 伤害破限；实时解算综合转生战力 (突破 90,000 以上)、被动融合效率 (高达 99.8%)、属性转生增益 (高达 +250%) 与水晶先驱评级 (高达 EX·太古水晶全职神圣导师)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：crystal_job_tree_orchestrator.gd、passive_fusion_matrix_engine.gd 与 secret_arts_rebirth_controller.gd。',
    highlights: [
      '四大水晶转生原型：太古圣骑士、湮灭黑魔导士、幻影极意忍者与时空魔导师',
      '四维连续转生物理参数：水晶共振谐波率、被动槽位容量、转生属性继承率与奥义冷却缩减',
      '三重职业解限特权：跨职业被动无限制熔铸、满级 ABP 自动转生点与奥义伤害破限',
      '动态全息转生解算：综合战力评分、被动融合效率、属性转生增益与神圣导师评级',
      '五阶段星盘推演沙盘：四象星位对齐、被动基因熔铸、灵格洗礼注入、奥义伤害解限与证书封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源水晶星盘树、被动融合引擎与奥义转生控制器'
    ],
    relatedLinks: [
      { label: '职业全典与精通', path: '/vble/jobs', icon: '📜' },
      { label: '水晶转职转生工坊', path: '/vble/jobs', icon: '🔮' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-summons-ancient-pact-v331-2026-10-29',
    version: 'v2.2.331',
    date: '2026-10-29',
    title: '幻兽太古契约阵列、高阶召唤兽觉醒与神威协同工坊重磅实装',
    category: 'system',
    categoryName: '幻兽契约',
    icon: '🔮',
    tagType: 'info',
    description: '全面重构升级 SummonsView 幻兽契约门户：顶部标章升级为 VBLE Ancient Pact Array, High Eidolon Awakening & Divine Synergy Studio v2.2.331，新增幻兽太古契约工坊快捷直达；专区重磅实装【幻兽太古契约阵列、高阶召唤兽觉醒与神威协同工坊】（Ancient Pact & Eidolon Awakening Studio）；覆盖四大高阶幻兽觉醒原型（龙王巴哈姆特·亿万核爆天球降临与虚空崩解流、水神利维亚桑·沧海潮汐怒涛与全息绝对净灵流、战神奥丁·限时微秒斩铁剑与一击断罪流、不死火鸟·天国焚寂涅槃与死者生还光环流）；支持幻兽灵魂同调共振率 (50%~100%)、以太逆流汲取宽容度 (10%~80%)、神威降临庇护光环持续时长 (5.0~30.0 s) 与觉醒奥义神威真伤倍率 (2.0x~12.0x) 连续微调；支持太古契约豁免全额召唤 MP 消耗、神明降临免蓄力瞬间破空现世、跨位面双幻兽极意奥义连击；实时解算神威奥义综合伤害 (突破 3,500 万)、以太能耗利用率 (高达 99.9%)、全队庇护稳态率 (高达 99.9%) 与召唤导师评级 (高达 EX·万象太古龙皇神唤使)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：ancient_pact_awakening_array.gd、eidolon_divine_synergy_coordinator.gd 与 aether_overdrive_governor.gd。',
    highlights: [
      '四大高阶幻兽觉醒原型：龙王巴哈姆特、水神利维亚桑、战神奥丁与不死鸟涅槃觉醒态',
      '四维连续契约同调参数：同调共振率、以太汲取宽容度、庇护光环时长与神威奥义倍率',
      '三重太古契约破限特权：全额免 MP 誓约、免蓄力瞬发召来与跨位面双神连击',
      '动态深层神威指标解算：神威奥义真伤、以太能耗利用率、全队庇护稳态率与神唤使认证',
      '五阶段同调召来沙盘：地脉经纬捕获、灵魂相位校准、符文真名解封、全域裂变核爆与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源太古契约阵列、双神连携总线与以太逆流仲裁器'
    ],
    relatedLinks: [
      { label: '幻兽太古契约', path: '/vble/summons', icon: '🐉' },
      { label: '神威契约工坊', path: '/vble/summons', icon: '🔮' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-monsters-weakness-drop-v330-2026-10-29',
    version: 'v2.2.330',
    date: '2026-10-29',
    title: '全域魔物生态全息图鉴、弱点抗性雷达与稀有掉落沙盘工坊重磅实装',
    category: 'npc',
    categoryName: '魔物生态',
    icon: '👾',
    tagType: 'warning',
    description: '全面重构升级 MonstersView 魔物图鉴门户：顶部标章升级为 VBLE Bestiary, Weakness Radar & Rare Drop Studio v2.2.330，新增弱点雷达与稀有掉落工坊快捷直达；专区重磅实装【全域魔物生态全息图鉴、弱点抗性雷达与稀有掉落沙盘工坊】（Weakness Radar & Rare Drop Studio）；覆盖四大魔物生态原型（虚空贝希摩斯·彗星陨石与神圣弱点流、渊铁巨兵·物理装甲与高阶雷霆导电弱点流、冥府死爪·暗黑魔法汲取与天国烈焰弱点流、太古金针仙人掌·万针齐发与极速必定暴击流）；支持全域稀有掉落运气暴击增幅 (1.0x~10.0x)、属性弱点极限穿透深度 (20%~90%)、太古秘宝保底触发阈值 (10~100 击杀) 与生态种群游荡遭遇密度 (50%~200%) 连续微调；支持盗贼大师必定顺手牵羊神兵、弱点属性过载绝对瘫痪麻痹、太古隐藏秘宝无尽保底防非机制；实时解算综合稀有掉率 (高达 85%)、弱点易伤增幅 (高达 +850%)、保底期望击杀频次与猎魔大师评级 (高达 EX·全域太古生态神猎者)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：monster_weakness_radar_resolver.gd、rare_drop_pity_system_engine.gd 与 monster_ecology_spawn_director.gd。',
    highlights: [
      '四大魔物生态原型：虚空贝希摩斯、渊铁巨兵、冥府死爪与太古金针仙人掌',
      '四维连续掉落与生态参数：运气暴击倍率、弱点穿透深度、保底触发阈值与游荡遭遇密度',
      '三重猎魔特权破限机制：盗贼大师 100% 顺手牵羊、弱点过载绝对瘫痪与太古秘宝无尽保底',
      '动态全息生态解算：综合稀有掉率、弱点易伤增幅、期望保底击杀与神猎者认证评级',
      '五阶段猎魔推演沙盘：抗性扫描、属性过载共鸣、神手顺手牵羊、伪随机掷骰与方案封装',
      'Godot 4.6 LTS 3 Tab 源码展台：开源弱点雷达解算器、太古保底掉落引擎与生态繁衍生成总监'
    ],
    relatedLinks: [
      { label: '魔物大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '弱点掉落工坊', path: '/vble/monsters', icon: '🎯' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boss-tactics-dawn-stagger-v329-2026-10-29',
    version: 'v2.2.329',
    date: '2026-10-29',
    title: '全域首领攻坚全鉴、破晓极意破防与机制倒计时工坊重磅实装',
    category: 'system',
    categoryName: '首领攻坚',
    icon: '💥',
    tagType: 'error',
    description: '全面重构升级 BossTacticsView 首领攻坚门户：顶部标章升级为 VBLE World Bosses, Dawn Stagger & Mechanics Countdown Studio v2.2.329，新增破晓极意破防工坊快捷直达；专区重磅实装【全域首领攻坚全鉴、破晓极意破防与机制倒计时工坊】（Dawn Stagger & Countdown Matrix Studio）；覆盖四大首领攻坚战术原型（太古兵器欧米茄·波动炮倒计时与微秒破防流、渊海霸主神龙·潮汐海啸潮涌与绝对护盾击穿流、终焉虚空埃克斯德斯·阿尔法法则崩解与极意连携流、跨维豪杰吉尔伽美什·源氏名刀破招与反击断罪流）；支持破晓极意破防虚弱窗口 (3.0~15.0 s)、首领狂暴倒计时阈值预警 (10~120 s)、多段连携破甲穿透率 (30%~95%) 与全队爆发聚能增幅 (100%~500%) 连续微调；支持首领绝招微秒级打断仲裁、团队名刀死斗免疫符文、破防虚弱真伤解限破千倍；实时解算破防真伤增幅 (高达 +1200% 以上)、狂暴生还稳态率 (高达 99.9%)、微秒判定容错与攻坚统帅评级 (高达 EX·终焉屠龙极意统帅)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：boss_stagger_gauge_controller.gd、boss_mechanics_countdown_timer.gd 与 party_raid_burst_coordinator.gd。',
    highlights: [
      '四大首领攻坚流派原型：太古欧米茄破防、渊海神龙潮汐、终焉埃克斯德斯与跨维吉尔伽美什',
      '四维连续攻坚物理参数：破防虚弱窗口、狂暴倒计时阈值、破甲穿透率与团队聚能爆发增幅',
      '三重攻坚破限核心特权：绝招微秒级打断仲裁、团队名刀死斗免疫与破防真伤倍率破限',
      '动态深层首领指标解算：真伤倍率增幅、狂暴生还稳态率、微秒判定容错与攻坚统帅评级',
      '五阶段首领攻坚沙盘：时序对齐、破盾弱点灌注、破晓极意击穿、十段奥义斩杀与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源韧性槽破防器、机制倒计时打断总线与团队爆发协同裁决器'
    ],
    relatedLinks: [
      { label: '首领攻坚指南', path: '/vble/boss-tactics', icon: '👹' },
      { label: '破晓极意破防工坊', path: '/vble/boss-tactics', icon: '💥' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-tactics-omni-atb-v328-2026-10-29',
    version: 'v2.2.328',
    date: '2026-10-29',
    title: '全息回合制 ATB 动态极意连携、阵形战术与伤害解限工坊重磅实装',
    category: 'system',
    categoryName: '战斗战术',
    icon: '⚔️',
    tagType: 'success',
    description: '全面重构升级 BattleTacticsView 战斗战术门户：顶部标章升级为 VBLE Omni ATB Synergy Matrix, Formation Tactics & Damage Uncap Studio v2.2.328，新增 ATB极意阵形工坊快捷直达；专区重磅实装【全息回合制 ATB 动态极意连携、阵形战术与伤害解限工坊】（Omni ATB Synergy Matrix, Formation Tactics & Unlimited Damage Cap Studio）；覆盖四大极意战斗战术原型（破晓疾风双剑极速连携流、圣堂十字庇护阵列防御流、太古魔导四象元素共鸣爆发流、时空裂隙全员绝灭大连携流）；支持 ATB 动态时间膨胀倍率 (0.5x~3.0x)、四人同时判定容错窗口 (10~100 ms)、前中后排阵形战术光环半径 (5.0~30.0 m) 与极限单发伤害解限上限 (9.99~99.99 百万) 连续微调；支持全员瞬间满 ATB 极意爆发、前排 35% 绝对减伤掩护光环、无限超越 999,999 极限伤害解限；实时解算 ATB 极限充能耗时 (低至 0.85 s)、四人极限连携伤害 (高达 48,000,000)、战术阵形稳态率 (高达 99.9%) 与战术指挥官综合考评评级 (高达 EX·时空全息神算导师)；内置五阶段沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：omni_atb_synergy_matrix.gd、party_formation_tactics_bus.gd 与 unlimited_damage_cap_governor.gd。',
    highlights: [
      '四大极意战斗战术原型：疾风双剑连携、圣堂庇护阵列、四象元素爆发与时空绝灭大连携',
      '四维连续战斗物理参数：时间膨胀倍率、微秒判定容错、阵形光环半径与极限伤害解限上限',
      '三重战斗破限机制：全员满 ATB 极意、前排掩护减伤光环与无限超越 999,999 真实伤害破限',
      '动态战斗数据综合解算：充能极限耗时、四人连携伤害、阵形稳态率与战术神算指挥官评级',
      '五阶段战斗沙盘推演：ATB 晶体充能、四人判定对齐、阵形光环校准、极限伤害突破与方案导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源动态 ATB 矩阵、队伍阵形广播总线与极限伤害解限仲裁器'
    ],
    relatedLinks: [
      { label: '战斗战术指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: 'ATB极意阵形工坊', path: '/vble/battle-tactics', icon: '🛡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vehicles-warp-drive-v327-2026-10-29',
    version: 'v2.2.327',
    date: '2026-10-29',
    title: '全域海陆空载具矩阵、时空跃迁驱动与巡航导航工坊重磅实装',
    category: 'system',
    categoryName: '载具航行',
    icon: '🛸',
    tagType: 'success',
    description: '全面重构升级 VehiclesView 载具矩阵门户：顶部标章升级为 VBLE Vehicles Matrix, Spatiotemporal Warp Drive & Cruise Studio v2.2.327，新增时空跃迁驱动工坊快捷直达；专区重磅实装【全域海陆空载具矩阵、时空跃迁驱动与巡航导航工坊】（Vehicles Matrix, Spatiotemporal Warp Drive & Cruise Navigation Studio）；覆盖四大海陆空折跃载具原型（太古魔导飞空艇无畏号·空天曲速流、星际月之巨鲸终焉方舟·星轨引力泡流、深渊重力潜艇鹦鹉螺号·深渊流体流、黄羽陆行鸟神速突击兽·全地形陆行流）；支持曲率引擎折跃巡航速度 (1.0~50.0 马赫)、以太燃料增压充能比 (50%~100%)、惯性阻尼力场缓冲系数 (0.50~0.99) 与全息自动寻路避障频段 (50~500 Hz) 连续微调；支持虚空穿梭绝对避开遇敌隐形、跨地形任意锚点安全着陆、超音速音爆减震舒适光环；实时解算全域跨大陆航行就绪耗时 (低至 0.8 s)、载具曲率巡航极速 (突破 61,200 km/h)、舰体过载抗震稳态率 (高达 99.9%) 与星舰航行家认证评级 (高达 EX·超光速虚空折跃舰长)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：spatiotemporal_warp_drive_core.gd、inertial_damping_field_controller.gd 与 omni_terrain_stealth_navigator.gd。',
    highlights: [
      '四大海陆空折跃载具原型：魔导飞空艇、月之巨鲸方舟、深渊潜艇与极速神行陆行鸟',
      '四维连续星舰航行参数：曲率折跃速度、燃料增压比、惯性阻尼系数与激光避障频段',
      '三重航行极速特权机制：虚空穿梭绝对零遇敌、全地形随处安全降落与音爆减震光环',
      '动态深空动力指标解算：就绪启航耗时、曲率巡航极速、舰体抗震稳态率与折跃舰长认证',
      '五阶段星舰折跃沙盘：等离子涡轮点火、重力泡包裹、激光雷达避障、暗能量伪装与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源曲率驱动核心、惯性阻尼重力泡与全地形避障导航器'
    ],
    relatedLinks: [
      { label: '载具图鉴与巡航', path: '/vble/vehicles', icon: '🛸' },
      { label: '时空跃迁驱动工坊', path: '/vble/vehicles', icon: '🚀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-economy-global-equilibrium-v326-2026-10-29',
    version: 'v2.2.326',
    date: '2026-10-29',
    title: '太古全域经济平抑、跨界商会流通与物价通胀沙盘工坊重磅实装',
    category: 'system',
    categoryName: '宏观金融',
    icon: '⚖️',
    tagType: 'success',
    description: '全面重构升级 EconomyView 宏观经济门户：顶部标章升级为 VBLE Global Economy Equilibrium, Merchant Guild Trade & Inflation Studio v2.2.326，新增全域经济平抑工坊快捷直达；专区重磅实装【太古全域经济平抑、跨界商会流通与物价通胀沙盘工坊】（Global Economy Equilibrium, Merchant Guild Trade & Inflation Sandbox Studio）；覆盖四大经济平抑原型（全域商会自由贸易联合体·零关税同盟流、太古央行吉尔物价平准基金·金币平准池流、跨界期货对冲与以太期权·期货期权流、黑市地下钱庄洗钱审计盾·反洗钱审计流）；支持全境通胀率调控基准 (-5%~25%)、跨界商会大宗物流周转天数 (1~30 天)、央行平准基金干预资金规模 (10~500 百万Gil) 与期货合约套保覆盖率 (20%~100%) 连续微调；支持商业城邦跨区域贸易关税全免、恶性通胀单日波幅 ±10% 熔断冷冻、隐士洞窟七色尾巴自由汇兑绿通；实时解算全域物价综合稳定指数 (高达 99.9%)、跨界商贸日均周转吞吐量 (突破 98,000,000 G)、市场资本流动性健康度 (高达 99.8%) 与商业帝国金牌认证评级 (高达 EX·全域跨界大商会至尊金冠)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：global_market_equilibrium_engine.gd、merchant_guild_logistics_hub.gd 与 macro_volatility_circuit_breaker.gd。',
    highlights: [
      '四大经济平抑原型：商会自贸联合体、央行金币平准基金、跨界期货期权与黑市洗钱审计盾',
      '四维连续宏观金融参数：通胀基准基点、物流周转天数、平准储备规模与期货套保覆盖率',
      '三重经济平抑特权机制：商业城邦关税全免、单日波幅 ±10% 熔断保护与七色尾巴汇兑绿通',
      '动态宏观经济指标解算：物价稳定指数、商贸日均流速、流动性健康度与大商会金冠认证',
      '五阶段金融平抑沙盘：物价基准锁定、免税大篷车调度、平准基金托底、期货对冲生效与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源物价均衡引擎、商会物流清算中心与极端熔断控制器'
    ],
    relatedLinks: [
      { label: '宏观经济与汇率', path: '/vble/economy', icon: '⚗️' },
      { label: '全域经济平抑工坊', path: '/vble/economy', icon: '⚖️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-story-epic-chronicle-v325-2026-10-29',
    version: 'v2.2.325',
    date: '2026-10-29',
    title: '三十章主线剧情编年史、光与暗交汇与终焉坍缩工坊重磅实装',
    category: 'system',
    categoryName: '主线史诗',
    icon: '📖',
    tagType: 'success',
    description: '全面重构升级 StoryView 主线史诗门户：顶部标章升级为 VBLE Story, Thirty Chapters Epic Chronicle & Spacetime Collapse Studio v2.2.325，新增三十章主线编年史工坊快捷直达；专区重磅实装【三十章主线剧情编年史、光与暗交汇与终焉坍缩工坊】（Thirty Chapters Epic Chronicle, Convergence of Light and Void Studio）；覆盖四大主线史诗纪行原型（始源风之章·风之启示流、水火交融·双界镜像流、暗之晶核·虚无吞噬流、终焉神战·创生圆满流）；支持三十章主线推进节拍 (1~44 节拍)、光暗双线因果交汇契合度 (50%~100%)、虚空引力场坍缩抑制率 (0.30~0.95) 与先烈遗志灵魂誓约深度 (100~1000 点) 连续微调；支持全 30 章节全息 CG 与回忆画卷免锁查阅、晓之四战士先烈英魂守护结界、完美大圆满世界线终局锚定；实时解算宇宙世界线稳态健康度 (高达 99.9%)、英雄意志连携爆发倍率 (高达 +120.0%)、终焉坍缩残余熵增开销 (低至 0.05 S) 与史诗编年史认证评级 (高达 EX·至高宇宙新创世纪之光)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：thirty_chapters_epic_orchestrator.gd、light_dark_convergence_pipeline.gd 与 dawn_warriors_martyr_pact.gd。',
    highlights: [
      '四大主线史诗原型：风之晶石觉醒、双界镜像裂变、暗之虚无吞噬与时空终焉创世纪',
      '四维连续剧情坍缩参数：主线推进节拍、光暗因果契合度、虚空坍缩抑制率与灵魂誓约深度',
      '三重主线史诗特权机制：全章节 CG 回忆画卷免锁、晓之四战士英魂结界与完美大圆满锚定',
      '动态世界线指标解算：宇宙稳态健康度、极意爆发倍率、残余熵增开销与新创世之光认证',
      '五阶段史诗剧情沙盘：历史分歧溯源、英魂守护注入、虚空坍缩遏制、回忆画卷收束与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源主线状态编排器、光暗因果交汇管线与先烈契约控制器'
    ],
    relatedLinks: [
      { label: '史诗编年史主线', path: '/vble/story', icon: '📖' },
      { label: '三十章编年史工坊', path: '/vble/story', icon: '🌀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sidequests-epoch-chain-v324-2026-10-29',
    version: 'v2.2.324',
    date: '2026-10-29',
    title: '跨纪元支线剧情任务链、NPC羁绊交互与遗迹宝箱工坊重磅实装',
    category: 'system',
    categoryName: '支线纪行',
    icon: '📜',
    tagType: 'success',
    description: '全面重构升级 SidequestsView 支线考据门户：顶部标章升级为 VBLE Sidequests, Cross-Epoch Chains & Relic Vault Studio v2.2.324，新增跨纪元支线任务工坊快捷直达；专区重磅实装【跨纪元支线剧情任务链、NPC羁绊交互与遗迹宝箱工坊】（Cross-Epoch Sidequest Chains, NPC Affinity & Relic Vault Studio）；覆盖四大跨纪元支线原型（太古学者千年纪行·纪元石碑流、遗落王女宿命寻踪·王女羁绊流、铁匠世家神兵重铸·神灭重铸流、虚空流浪商人契约·黑市暗拍流）；支持跨纪元剧情任务链深度 (1~7 阶段)、NPC 羁绊交互默契度 (100~1000 点)、遗迹密室宝箱品质因数 (1.0x~5.0x) 与跨时代分支抉择纠缠度 (10%~100%) 连续微调；支持跨时空因果律分支无悔重选、NPC 满羁绊驻留飞空艇工坊、遗迹宝箱 100% 防空箱与双倍掉落；实时解算任务链完成度预期加成 (高达 +85.0%)、NPC 羁绊回馈收益效率 (高达 99.8%)、遗迹稀世珍宝期望估值 (高达 6,500,000 G) 与传奇冒险家认证评级 (高达 EX·跨纪元神话纪行先知)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：cross_epoch_quest_chain_director.gd、npc_affinity_dialogue_tree.gd 与 relic_vault_loot_matrix.gd。',
    highlights: [
      '四大跨纪元支线原型：太古学者千年纪行、遗落王女寻踪、铁匠世家神兵重铸与虚空商人契约',
      '四维连续剧情羁绊参数：任务链流转深度、NPC 好感默契点数、宝箱品质因数与因果纠缠度',
      '三重跨纪元支线机制：因果律分支无悔重选、满好感随舰飞空艇驻留与遗迹宝箱防空保底',
      '动态冒险能效指标解算：探索完成度加成、羁绊收益转换率、珍宝期望估值与纪行先知认证',
      '五阶段剧情羁绊沙盘：纪元锚点捕获、对白分支推进、时间线回溯守护、宝箱防空破译与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源任务链编排器、羁绊决策对白树与遗迹宝箱防空矩阵'
    ],
    relatedLinks: [
      { label: '支线考据与寻宝', path: '/vble/sidequests', icon: '🗺️' },
      { label: '跨纪元任务工坊', path: '/vble/sidequests', icon: '📜' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-scenes-weather-roaming-v323-2026-10-29',
    version: 'v2.2.323',
    date: '2026-10-29',
    title: '九十七张全域场景生态、光影天气系统与世界漫游工坊重磅实装',
    category: 'maps',
    categoryName: '场景生态',
    icon: '🌤️',
    tagType: 'success',
    description: '全面重构升级 ScenesView 场景生态门户：顶部标章升级为 VBLE Scenes Ecological Weather, Dynamic Lighting & World Roaming Studio v2.2.323，新增光影天气与世界漫游工坊快捷直达；专区重磅实装【九十七张全域场景生态、光影天气系统与世界漫游工坊】（Scenes Ecological Weather, Dynamic Lighting & World Roaming Studio）；覆盖四大场景生态气候原型（泰空之城雷暴极光·风雷天象流、荒漠烈日沙暴热浪·烈炎沙尘流、极地霜冻暴风雪·极寒凝霜流、幽夜冥界以太幽雨·冥雨回充流）；支持昼夜循环流逝速度 (0.2x~5.0x)、动态体积天气粒子密度 (200~3000)、环境雾气光线散射吸收系数 (0.10~0.90) 与世界漫游平滑度 (1.0~10.0) 连续微调；支持场景气候与战斗属性动态共振、实时全局光照 (GI) 动态烘焙、九十七张场景无缝热流式预载；实时解算场景环境拟真沉浸度 (高达 99.9%)、动态气候属性协同加成 (高达 +85.0%)、跨场景漫游平滑帧延迟 (低至 2.8 ms) 与世界生态认证评级 (高达 EX·全域九十七张无缝生态神话)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：scenes_weather_cycle_controller.gd、volumetric_weather_particle_system.gd 与 seamless_world_roaming_camera.gd。',
    highlights: [
      '四大场景生态气候原型：泰空雷暴极光、荒漠烈日沙暴、极地霜冻暴雪与幽冥以太细雨',
      '四维连续环境光影参数：昼夜流逝速度、天气粒子密度、瑞利散射吸收与漫游平滑插值',
      '三重生态气候特权机制：战斗属性气候共振、实时 GI 漫反射烘焙与场景无缝流式预载',
      '动态世界生态指标解算：环境拟真沉浸度、战技伤害加成、漫游微秒延迟与无缝生态认证',
      '五阶段生态漫游沙盘：全景坐标扫描、昼夜天穹光影、体积粒子散射、属性共振激活与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源气候光影控制器、天气粒子调度器与无缝漫游摄像机'
    ],
    relatedLinks: [
      { label: '世界场景与城镇', path: '/vble/scenes', icon: '🗺️' },
      { label: '光影天气漫游工坊', path: '/vble/scenes', icon: '🌤️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dungeons-secret-chain-v322-2026-10-29',
    version: 'v2.2.322',
    date: '2026-10-29',
    title: '全域地下城空间拓扑、密室锁链与迷宫机关工坊重磅实装',
    category: 'maps',
    categoryName: '地宫拓扑',
    icon: '⛓️',
    tagType: 'success',
    description: '全面重构升级 DungeonsView 地宫导览门户：顶部标章升级为 VBLE Dungeon Topology, Secret Chain & Labyrinth Studio v2.2.322，新增地宫密室机关工坊快捷直达；专区重磅实装【全域地下城空间拓扑、密室锁链与迷宫机关工坊】（Dungeon Topology, Secret Chain Mechanisms & Labyrinth Puzzle Studio）；覆盖四大地宫拓扑机关原型（太古封印神殿地下密室·符文重力锁流、幽暗熔岩炼狱地牢·热胀浮岛水阀流、天空浮岛以太迷宫·反重力隐形桥流、终焉虚无扭曲回廊·莫比乌斯环流）；支持迷宫拓扑深度层级 (3~18 层)、密室机关解密容错时间 (5s~60s)、陷阱致死率对冲阻尼系数 (0.20~0.95) 与空间隐秘密道侦测灵敏度 (50%~100%) 连续微调；支持盗贼全队陷阱感知与拆除、密室机关时空回溯保护、全息迷宫拓扑无盲区罗盘；实时解算密室通关逃逸成功率 (高达 99.8%)、队伍陷阱致死免除率 (高达 99.9%)、隐秘宝箱完全发掘率 (高达 98.5%) 与探险家认证评级 (高达 EX·太古迷宫神殿掌门人)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：dungeon_topology_chain_solver.gd、secret_door_puzzle_manager.gd 与 trap_disarm_rewind_pipeline.gd。',
    highlights: [
      '四大地宫拓扑机关原型：封印神殿重力锁、熔岩浮岛水阀、天空以太隐形桥与虚无莫比乌斯环',
      '四维连续地宫探险参数：迷宫拓扑深度、解密容错窗口、陷阱对冲阻尼与密道感知灵敏度',
      '三重地下城探险机制：盗贼陷阱感知拆除、机关错误时空回溯与全息透视罗盘',
      '动态探险能效指标解算：通关逃逸成功率、陷阱致死免除率、宝箱发掘率与迷宫掌门人认证',
      '五阶段地宫沙盘推演：拓扑流解构、符文石板联动、陷阱回溯阻尼、透视罗盘勘测与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源拓扑锁链解析器、符文重力石板与时空断路回溯管线'
    ],
    relatedLinks: [
      { label: '地貌拓扑与地宫', path: '/vble/dungeons', icon: '🏛️' },
      { label: '密室锁链机关工坊', path: '/vble/dungeons', icon: '⛓️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-download-multiplatform-v321-2026-10-29',
    version: 'v2.2.321',
    date: '2026-10-29',
    title: '多平台客户端安装分发、校验哈希与补丁下载工坊重磅实装',
    category: 'system',
    categoryName: '多端分发',
    icon: '🚀',
    tagType: 'success',
    description: '全面重构升级 DownloadView 客户端发布门户：顶部标章升级为 v2.2.321 稳定发行版，新增多平台微端分发工坊快捷直达；专区重磅实装【多平台客户端安装分发、校验哈希与补丁下载工坊】（Multiplatform Distribution, Hash Verification & Delta Patching Studio）；覆盖四大微端平台分发原型（Windows 64位绿色极速版、macOS Apple Silicon 原生包、Linux / Steam Deck 掌机版、移动端全息微端 iOS/Android）；支持微端核心包体积压缩率 (60%~95%)、边玩边下流式缓冲切片 (256~4096 KB)、补丁多线程下载并发数 (2~16 线程) 与增量热更差量阈值 (5~50 MB) 连续微调；支持零停机内存热覆写无缝更新、全球多 CDN 智能最优分流、客户端 Merkle 树静默验签；实时解算微端包完整就绪预计耗时 (低至 1.8 s)、首次启动首屏加载延迟 (低至 120 ms)、分发带宽综合节省率 (高达 96.5%) 与官方分发认证评级 (高达 EX·全平台无缝云微端)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：multiplatform_micro_bootloader.gd、cdn_adaptive_router.gd 与 silent_merkle_audit_guard.gd。',
    highlights: [
      '四大微端分发原型：Win64 绿色免安装、macOS 原生包、Steam Deck 掌机版与移动全息微端',
      '四维连续微端分发参数：核心包压缩率、流式缓冲切片、并发下载线程与增量热更阈值',
      '三重微端极速体验机制：零停机内存热覆写、全球多 CDN 智能优选与静默 Merkle 验签',
      '动态网络能效指标解算：就绪预计耗时、首屏冷启延迟、带宽节省率与云微端认证',
      '五阶段微端分发沙盘：微端包头解算、全球 CDN 探测、流式边玩边下、差量热更校验与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源微端启动流式器、多 CDN 优选总线与静默验签审计守卫'
    ],
    relatedLinks: [
      { label: '客户端下载大厅', path: '/vble/download', icon: '📥' },
      { label: '多平台微端工坊', path: '/vble/download', icon: '🚀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-gallery-panoramic-shaders-v320-2026-10-29',
    version: 'v2.2.320',
    date: '2026-10-29',
    title: '全景像素画廊、高维壁纸渲染与动态着色器工坊重磅实装',
    category: 'maps',
    categoryName: '全景视觉',
    icon: '🖼️',
    tagType: 'success',
    description: '全面重构升级 GalleryView 视觉画廊门户：顶部标章升级为 VBLE Panoramic Gallery, Wallpaper Shader & Visual Studio v2.2.320，新增全景壁纸与着色器工坊快捷直达；专区重磅实装【全景像素画廊、高维壁纸渲染与动态着色器工坊】（Panoramic Pixel Gallery, High-Dimensional Wallpaper Rendering & Dynamic Shader Studio）；覆盖四大全景壁纸视觉原型（太古次元裂隙·黑洞吸积盘流、浮空圣城柯朗·白昼黄昏渐变流、库扎封印禁地·幽邃紫暗微光流、次元神龙之巢·终焉星空龙息流）；支持动态着色器帧率预算 (30~144 FPS)、4K 超分抗锯齿倍率 (1.0x~4.0x)、动态色差与以太辉光强度 (0.05~1.00) 与全息像素网格密度 (64~512) 连续微调；支持动态视差鼠标位移追踪、实时屏幕空间反射与折射、无损 4K 动态壁纸一键打包导出；实时解算单帧渲染时间开销 (低至 6.94 ms)、显存带宽占用预估 (安全控制在 1,980 MB)、画面画质综合保真度 (高达 99.9%) 与画廊视觉认证评级 (高达 EX·超次元 4K HDR 原画神殿)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：panoramic_visual_shader.gdshader、wallpaper_viewport_renderer.gd 与 parallax_camera_controller.gd。',
    highlights: [
      '四维全景壁纸视觉原型：次元裂隙吸积盘、浮空圣城日夜渐变、库扎封印微光与神龙终焉星空',
      '四维连续视觉渲染参数：着色器帧率预算、4K 超分采样倍率、动态柯西色散与像素网格密度',
      '三重高维视觉增强机制：鼠标位移平滑视差、屏幕空间反射折射与无损 4K 动态壁纸导出',
      '动态渲染能效指标解算：单帧耗时开销、显存带宽占用、画面综合保真度与原画神殿认证',
      '五阶段画廊渲染沙盘：深度图层烘焙、动态着色器注入、视差矩阵校准、TSR 超分重构与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源动态视界着色器、4K 超分降采样器与视差位移摄像机'
    ],
    relatedLinks: [
      { label: '实机画廊与视觉', path: '/vble/gallery', icon: '🎨' },
      { label: '全景壁纸与着色器', path: '/vble/gallery', icon: '🖼️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-equipment-sealed-relics-v319-2026-10-29',
    version: 'v2.2.319',
    date: '2026-10-29',
    title: '太古封印神兵谱系、套装共鸣与精炼突破工坊重磅实装',
    category: 'equipment',
    categoryName: '神兵破限',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 EquipmentView 神兵矩阵门户：顶部标章升级为 VBLE Mythic Weapons, Sealed Relic Breakthrough & Set Synergy Studio v2.2.319，新增太古神兵破限工坊快捷直达；专区重磅实装【太古封印神兵谱系、套装共鸣与精炼突破工坊】（Sealed Relic Breakthrough, Set Synergy & Refinement Studio）；覆盖四大太古神兵流派原型（太古龙王灭却圣剑·圣裁龙破流、终焉死灵摄魂巨镰·暗蚀摄魄流、创世以太全知魔杖·以太全知流、时空裂隙虚空神弓·空间箭阵流）；支持神兵精炼强化等级 (1~20 阶)、太古封印解锁深度 (10%~100%)、套装羁绊共鸣频段 (100~1000 MHz) 与极意破限附魔纯度 (50%~100%) 连续微调；支持封印神兵真名神圣觉醒 3.5x 真伤倍率、太古四件套跨界共鸣全抗 +50% 光环、二刀流零衰减副手真伤平衡；实时解算神兵真伤爆发估值 (突破 38,000,000 点)、套装共鸣稳态率 (高达 99.9%)、破限突破纯度能效 (高达 99.8%) 与神兵契约认证评级 (高达 EX·太古封印至尊神话)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：sealed_relic_breakthrough_controller.gd、set_synergy_resonance_bus.gd 与 dual_wield_damage_resolver.gd。',
    highlights: [
      '四大太古神兵流派原型：龙王灭却圣剑、死灵摄魂巨镰、创世全知魔杖与时空虚空神弓',
      '四维连续神兵工艺参数：精炼强化等级、太古封印解锁深度、套装共鸣频段与极意附魔纯度',
      '三重神兵破限特权机制：真名神圣觉醒倍率、四件套跨界抗性光环与二刀流副手零衰减结算',
      '动态神兵战力指标解算：真伤爆发估值、套装共鸣稳态率、突破纯度能效与至尊神话认证',
      '五阶段神兵破限沙盘：封印符文解构、以太真火炼化、套装频段对齐、二刀流副手平衡与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源封印突破控制器、套装共鸣总线与二刀流零惩罚解析器'
    ],
    relatedLinks: [
      { label: '神兵图鉴矩阵', path: '/vble/equipment', icon: '🗡️' },
      { label: '太古神兵破限工坊', path: '/vble/equipment', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-items-alchemical-brewing-v318-2026-10-29',
    version: 'v2.2.318',
    date: '2026-10-29',
    title: '太古炼金调合配方、全域道具生态与圣药熔炼工坊重磅实装',
    category: 'equipment',
    categoryName: '太古炼金',
    icon: '🧪',
    tagType: 'success',
    description: '全面重构升级 ItemsView 道具生态门户：顶部标章升级为 VBLE Items, Ancient Alchemical Brewing & Elixir Transmutation Studio v2.2.318，新增太古炼金与圣药工坊快捷直达；专区重磅实装【太古炼金调合配方、全域道具生态与圣药熔炼工坊】（Ancient Alchemical Brewing, Item Ecosystem & Elixir Transmutation Studio）；覆盖四大炼金圣药流派原型（终焉巨人之药·霸体强击流、太古万灵圣药·全域净化流、龙血暴走精油·极意狂暴流、以太永恒灵药·法力无穷流）；支持药材草本萃取纯度 (50%~100%)、坩埚以太受热沸点 (80°C~500°C)、调合催化反应时间 (5s~120s) 与全队药效扩散光环半径 (0m~25m) 连续微调；支持巨人之药暴走霸体免控韧性、太古万灵药全负面状态与禁疗即时净化、全队药效光环无衰减同频共振；实时解算圣药综合效价评级 (突破 9,800 点)、暴击与伤害倍率加成 (高达 +185.0%)、调合稳定性与纯度 (高达 99.8%) 与炼金术士认证评级 (高达 EX·太古禁忌贤者之石)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：alchemical_recipe_engine.gd、elixir_transmutation_reactor.gd 与 party_potion_aura_broadcaster.gd。',
    highlights: [
      '四大炼金圣药流派原型：巨人之药霸体流、太古万灵药净化流、龙血暴走狂暴流与以太永恒灵药流',
      '四维连续炼金工艺参数：药材萃取纯度、坩埚以太沸点、催化反应时间与全队药效扩散半径',
      '三重炼金禁术机制：霸体免控韧性屏障、全负面即时驱散净化与全队药效无衰减同频扩散',
      '动态炼金指标解算：圣药综合效价评级、暴伤爆发倍率、调合稳定性纯度与贤者之石认证',
      '五阶段圣药熔炼沙盘：草药研磨纯化、以太温控沸腾、催化融合对齐、药效光环激活与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源配方匹配引擎、圣药反应堆管线与全队药效扩散广播器'
    ],
    relatedLinks: [
      { label: '道具图鉴与图册', path: '/vble/items', icon: '🧪' },
      { label: '太古炼金工坊', path: '/vble/items', icon: '⚗️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-characters-grand-oath-v317-2026-10-29',
    version: 'v2.2.317',
    date: '2026-10-29',
    title: '二十四大英雄传记、宿命大誓约羁绊与灵魂全息共鸣工坊重磅实装',
    category: 'npc',
    categoryName: '英雄大誓约',
    icon: '👥',
    tagType: 'success',
    description: '全面重构升级 CharactersView 英雄传记门户：顶部标章升级为 VBLE Heroes, Soul Resonant Matrix & Grand Oath Synergy Studio v2.2.317，新增大誓约与羁绊工坊快捷直达；专区重磅实装【二十四大英雄传记、宿命大誓约羁绊与灵魂全息共鸣工坊】（Grand Oath Soul Links, Hero Chronicles & Resonant Synergy Studio）；覆盖四大英雄羁绊流派原型（晨辉四圣骑守护誓约、虚空死囚绝境暗杀誓约、四元素大魔导全系共振、太古光暗双生融合誓约）；支持灵魂羁绊默契值深度 (20~100 点)、连携极意技暴击倍率 (1.5x~6.0x)、命座潜能突破层数 (1~6 阶) 与阵亡遗志以太回充率 (20%~100%) 连续微调；支持队伍阵亡替补瞬时登场契约、双生英雄全技能双倍连击与宿命羁绊伤害天花板突破解除；实时解算战队极意连携爆发伤害 (突破 28,000,000)、灵魂共鸣稳态率 (高达 99.9%)、遗志回充能效 (高达 98.5%) 与英雄羁绊认证评级 (高达 EX·太古光暗双宿命圣殿)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：grand_oath_synergy_bus.gd、hero_soul_resonance_pipeline.gd 与 instant_replacement_pact_system.gd。',
    highlights: [
      '四大英雄羁绊流派原型：四圣骑守护誓约、死囚绝境暗杀、四元素全系共振与太古光暗双生融合',
      '四维连续羁绊参数：灵魂默契深度、极意暴击倍率、命座潜能突破阶数与阵亡遗志回充率',
      '三重宿命战斗协同机制：前排阵亡毫秒替登、双生同屏双倍战技连击与破界千万级真伤解限',
      '动态战力指标解算：战队极意爆发伤害、灵魂共鸣稳态率、遗志回充能效与双宿命圣殿认证',
      '五阶段大誓约沙盘：灵魂默契建立、双生暴击对齐、替补瞬登校验、伤害天花板解限与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源宿命大誓约总线、灵魂共鸣管线与替补瞬登系统'
    ],
    relatedLinks: [
      { label: '英雄传记与宿命', path: '/vble/characters', icon: '👥' },
      { label: '大誓约与羁绊工坊', path: '/vble/characters', icon: '👑' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-celestial-singularity-reactor-v316-2026-10-29',
    version: 'v2.2.316',
    date: '2026-10-29',
    title: '太古天体黑洞奇点、以太引力波共鸣与终焉时空反应堆工坊重磅实装',
    category: 'maps',
    categoryName: '天体虚空',
    icon: '🪐',
    tagType: 'success',
    description: '全面重构升级 CelestialView 虚空天体门户：顶部标章升级为 VBLE Celestial Singularity, Aetheric Gravitational Waves & Black Hole Reactor Studio v2.2.316，新增奇点反应堆工坊快捷直达；专区重磅实装【太古天体黑洞奇点、以太引力波共鸣与终焉时空反应堆工坊】（Black Hole Singularity, Gravitational Waves & Spacetime Reactor Studio）；覆盖四大奇点天体流派原型（终焉黑洞奇点坍缩流、双子星引力波共鸣流、暗物质聚变反应堆流、霍金辐射能量汲取流）；支持引力场扭曲曲率半径 (10~100 AU)、奇点以太密度压缩比 (1,000~50,000 g/cm³)、霍金辐射逆流增益系数 (1.0x~8.0x) 与潮汐锁定同步时钟 (30~360 mHz) 连续微调；支持视界边缘时间膨胀超慢速保护、负能量湮灭排斥对冲圣盾与跨星系零延迟量子纠缠以太中继；实时解算理论输出能量 (突破 98,000,000 MW)、奇点安全控制度 (高达 99.9%)、引力波干涉纯度 (高达 99.5%) 与反应堆评级 (高达 EX·太古戴森奇点)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：singularity_reactor_core.gd、gravitational_wave_detector.gd 与 event_horizon_time_governor.gd。',
    highlights: [
      '四大奇点天体原型：黑洞奇点坍缩、双子星引力波共鸣、暗物质聚变反应堆与霍金辐射汲取',
      '四维连续引力天体参数：曲率扭曲半径、以太压缩密度、霍金辐射增益与潮汐锁定同步时钟',
      '三重相对论安全守卫机制：视界边缘时间膨胀超慢速减速、负能量排斥圣盾与量子纠缠中继',
      '动态星体能效指标解算：理论输出能量、奇点安全控制度、引力波干涉纯度与戴森奇点认证',
      '五阶段奇点沙盘：曲率几何建模、以太压缩中和、霍金辐射汲取、引力波干涉检测与防伪签名',
      'Godot 4.6 LTS 3 Tab 源码展台：开源奇点反应堆核心、引力波干涉检测仪与视界时间膨胀控制器'
    ],
    relatedLinks: [
      { label: '虚空天体与引力工坊', path: '/vble/celestial', icon: '🪐' },
      { label: '奇点反应堆工坊', path: '/vble/celestial', icon: '🌀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-search-omni-recall-v315-2026-10-29',
    version: 'v2.2.315',
    date: '2026-10-29',
    title: '全域时空裂隙智能搜索引擎、分词倒排索引与微秒级高维召回工坊重磅实装',
    category: 'system',
    categoryName: '智能搜索',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 SearchView 全域检索门户：顶部标章升级为 VBLE Search Engine, Token Inverted Index & Microsecond Recall Studio v2.2.315，新增分词索引与微秒召回工坊快捷直达；专区重磅实装【全域时空裂隙智能搜索引擎、分词倒排索引与微秒级高维召回工坊】（Token Inverted Index, Microsecond Recall & Holographic Search Studio）；覆盖四大搜索引擎流派原型（倒排索引与 BM25 权重点积流、N-Gram 模糊拼写容错流、高维语义余弦相似度流、知识图谱三度关联流）；支持倒排索引滑动窗口分词步长 (2~6 Grams)、模糊拼写编辑距离阈值 (0~4 字符)、高维语义向量压缩维度 (64~512 维) 与知识图谱广度优先遍历深度 (1~4 跳) 连续微调；支持跨维度全库瞬时内存预热加载、热词动态权重点积自适应学习与拼写错误自愈与智能纠错建议；实时解算单次召回平均延迟 (低至 0.06 ms)、高维准确率 MRR@10 (高达 99.8%)、倒排索引内存压缩率 (高达 78.5%) 与搜索引擎认证评级 (高达 EX·太古微秒全域召回)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：omni_inverted_ngram_indexer.gd、graph_semantic_reranker.gd 与 microsecond_recall_search_pipeline.gd。',
    highlights: [
      '四大搜索引擎流派原型：倒排索引与 BM25 点积、N-Gram 拼写容错、高维语义余弦与知识图谱遍历',
      '四维连续检索工程参数：N-Gram 分词步长、编辑距离容错阈值、语义向量压缩维度与图谱遍历深度',
      '三重微秒召回加速守卫：全库内存预热加载、热词权重自适应学习与拼写自愈纠错建议',
      '动态检索性能指标解算：单次召回延迟、准确率 MRR@10、内存压缩率与微秒全域召回认证',
      '五阶段召回沙盘：十万词条预热、N-Gram 容错对齐、BM25 重排、多跳图谱遍历与防伪签名',
      'Godot 4.6 LTS 3 Tab 源码展台：开源倒排分词索引器、图谱语义重排器与微秒级召回管线'
    ],
    relatedLinks: [
      { label: '全域智能搜索引擎', path: '/vble/search', icon: '🔍' },
      { label: '微秒召回工坊', path: '/vble/search', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-modifier-affix-alchemy-v314-2026-10-29',
    version: 'v2.2.314',
    date: '2026-10-29',
    title: '装备词缀修改器、全域数值配方推演与安全篡改审计工坊重磅实装',
    category: 'equipment',
    categoryName: '词缀炼金',
    icon: '🛠️',
    tagType: 'success',
    description: '全面重构升级 ModifierView GM 属性修改门户：顶部标章升级为 VBLE GM Modifier, Affix Alchemy & Anti-Cheat Audit Studio v2.2.314，新增词缀炼金与审计工坊快捷直达；专区重磅实装【装备词缀修改器、全域数值配方推演与安全篡改审计工坊】（Affix Alchemy Modifier, Stat Formulation & Anti-Tamper Audit Studio）；覆盖四大修改器流派原型（极限无敌沙盒流、词缀炼金极意流、内存篡改差分审计流、速通辅助穿梭流）；支持装备附加词缀槽位深度 (1~8 槽位)、内存篡改安全防御阈值 (50%~99%)、数值膨胀平抑抑制系数 (0.5x~3.0x) 与 GM 调试控制台时钟频率 (30~240 Hz) 连续微调；支持内存双向镜像热补丁差分校验、词条突破装备品质上限天花板与异常数值溢出自动毫秒级规整保护；实时解算理论峰值伤害 (高达 99,999,999)、防篡改安全评级 (高达 99.9%)、词缀炼金纯度 (高达 99.0%) 与 GM 调试权限评级 (高达 EX·太古造物主调试权)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：affix_alchemy_injector.gd、memory_tamper_audit_guard.gd 与 gm_speedrun_warp_controller.gd。',
    highlights: [
      '四大修改器流派原型：极限无敌沙盒、词缀炼金极意、内存篡改差分审计与速通辅助穿梭',
      '四维连续调试配方参数：词缀槽位深度、安全防御阈值、膨胀抑制系数与控制台时钟频率',
      '三重反作弊安全守卫机制：内存双向镜像校验、词条天花板突破与数值溢出毫秒规整',
      '动态能效指标解算：理论峰值伤害、防篡改安全度、词缀炼金纯度与造物主调试权限认证',
      '五阶段炼金沙盘：双副本内存对齐、8重词缀解限注入、膨胀平抑抑制、时钟调度与防伪签署',
      'Godot 4.6 LTS 3 Tab 源码展台：开源词缀炼金注入器、内存篡改审计守卫与速通场景穿梭控制器'
    ],
    relatedLinks: [
      { label: 'GM全域属性修改器', path: '/vble/modifier', icon: '🛠️' },
      { label: '词缀炼金与审计工坊', path: '/vble/modifier', icon: '⚗️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-news-chronicle-broadcast-v313-2026-10-29',
    version: 'v2.2.313',
    date: '2026-10-29',
    title: '官方情报站时空联播、全服公告与纪元大事件编年史工坊重磅实装',
    category: 'system',
    categoryName: '时空联播',
    icon: '📢',
    tagType: 'success',
    description: '全面重构升级 NewsView 官方情报站门户：顶部标章升级为 VBLE News, World Chronicle, Merkle Dispatch & Spatiotemporal Broadcast Studio v2.2.313，新增时空联播与纪元工坊快捷直达；专区重磅实装【官方情报站时空联播、全服公告与纪元大事件编年史工坊】（Spatiotemporal News Broadcast, Epoch Chronicle & Merkle Dispatch Studio）；覆盖四大广播流派原型（全服紧急维护联播流、纪元大版本全景联播流、公会风土与大事纪档案流、去中心化 Merkle 防伪流）；支持广播发射功率指数 (100~1,000 MW)、时空重叠中继节点密度 (20~200 个节点)、全息信噪比阈值 (10~60 dB) 与多方共识背书签名轮数 (3~15 轮) 连续微调；支持跨维度广播自动漫游中继、零信任 Merkle Root 树状防伪签名与客户端离线缓存断线自动重放同步；实时解算有效覆盖光秒半径 (突破 16,000+ 光秒)、信道数据吞吐速率 (突破 4,800+ Kbps)、共识防伪可信度 (高达 99.9%) 与情报认证评级 (高达 EX·太古全域通报主权)；内置五阶段联播沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：spatiotemporal_news_broadcaster.gd、epoch_merkle_chronicle_verifier.gd 与 offline_cache_resync_manager.gd。',
    highlights: [
      '四大联播流派原型：全服紧急维护、大版本全景联播、公会大事纪档案与 Merkle 去中心化防伪',
      '四维连续射频微调参数：发射功率指数、中继节点密度、全息信噪比阈值与共识签名轮数',
      '三重官方联播安全守卫：跨维度漫游中继、零信任 Merkle 树状防伪与断线自动重放缓存',
      '动态通信指标解算：覆盖光秒半径、信道吞吐速率、共识防伪可信度与太古全域通报主权认证',
      '五阶段联播沙盘：射频功率爬升、中继组网拓扑、Merkle 签名背书、断线缓存对齐与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源时空联播发射机、默克尔树校验器与离线重同步管理器'
    ],
    relatedLinks: [
      { label: '官方资讯中心', path: '/vble/news', icon: '📢' },
      { label: '时空联播工坊', path: '/vble/news', icon: '📡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-teachings-mentorship-v312-2026-10-29',
    version: 'v2.2.312',
    date: '2026-10-29',
    title: '初心导引全息教程、实战进阶与名师指津工坊重磅实装',
    category: 'system',
    categoryName: '初心者导师',
    icon: '✨',
    tagType: 'success',
    description: '全面重构升级 TeachingsView 秘传研习门户：顶部标章升级为 VBLE Teachings, Novice Onboarding & Master Mentorship Studio v2.2.312，新增初心导引与名师工坊快捷直达；专区重磅实装【初心导引全息教程、实战进阶与名师指津工坊】（Novice Onboarding, Combat Mastery & Master Mentorship Studio）；覆盖四大授业流派原型（初心启蒙上手流、极限打断帧微操流、太古青魔法肉身拟态流、太古名师心法极意流）；支持导师授业契合度指数 (20~100 点)、实战打断判定帧窗口 (3~30 帧)、青魔法魔物基因烙印率 (10%~100%) 与弟子奥义觉醒突破倍率 (1.0x~5.0x) 连续微调；支持新手保护期致命伤锁血圣盾、导师全被动失真无损传授契约与首领大招前摇红光全局子弹时间；实时解算综合战斗力加成 (突破 +48,000 CP)、实战打断试炼通过率 (高达 98.8%)、青魔法拟态覆盖率 (高达 98.2%) 与名师传承级别 (高达 EX·太古宗师泰斗)；内置五阶段导引沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：novice_tutorial_director.gd、combat_stagger_frame_evaluator.gd 与 master_inheritance_pact_system.gd。',
    highlights: [
      '四大授业流派原型：初心启蒙上手、极限打断帧微操、青魔法肉身拟态与名师心法极意',
      '四维连续研修微操参数：导师契合度指数、打断判定帧窗口、青魔法基因烙印率与奥义觉醒倍率',
      '三重初心者护佑保底机制：致命伤锁血圣盾、导师全被动无损传授契约与首领蓄力子弹时间',
      '动态实战效能指标解算：综合战力加成、打断试炼通过率、青魔法拟态覆盖率与宗师泰斗认证',
      '五阶段全息导引沙盘：启蒙圣所自检、子弹时间对齐、青魔法免伤传授、名师心法觉醒与防伪签署',
      'Godot 4.6 LTS 3 Tab 源码展台：开源新手引导导演、打断帧硬直判定器与名师传承系统'
    ],
    relatedLinks: [
      { label: '秘传绝技研习院', path: '/vble/teachings', icon: '✨' },
      { label: '初心导引与名师工坊', path: '/vble/teachings', icon: '🎓' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-docs-codex-api-v311-2026-10-29',
    version: 'v2.2.311',
    date: '2026-10-29',
    title: '全域开发者文档全息检索、多维 API 交互演练与架构白皮书工坊重磅实装',
    category: 'system',
    categoryName: '文档典籍',
    icon: '📚',
    tagType: 'success',
    description: '全面重构升级 DocsView 十六卷架构白皮书门户：顶部标章升级为 VBLE Architecture Codex, Omni API Sandbox & Holographic Doc Studio v2.2.311，新增全域 API 演练与典籍工坊快捷直达；专区重磅实装【全域开发者文档全息检索、多维 API 交互演练与架构白皮书工坊】（Holographic Doc Search, Omni API Interactive Sandbox & Whitepaper Studio）；覆盖四大文档工程流派原型（极速开发者接入流、二进制严格契约流、多维交互式沙盒流、典籍语义向量问答流）；支持倒排检索分词深度 (1~8 Grams)、API 交互沙盒超时阈值 (10~500 ms)、白皮书交叉规范校验等级 (60%~100%) 与实机代码双向绑定精度 (70%~99%) 连续微调；支持跨卷交叉依赖死循环拓扑自动熔断、离线 WebAssembly 全文模糊向量检索引擎与实机 Godot 4.6 LTS 代码与规范实时热同步；实时解算单次 API 演练执行延迟 (低至 0.8 ms)、架构规范交叉一致性 (高达 99.4%)、全域代码映射覆盖率 (高达 98.7%) 与典籍认证评级 (高达 EX·太古全域圣典)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：architecture_doc_api_runner.gd、whitepaper_spec_strict_validator.gd 与 codex_vector_search_indexer.gd。',
    highlights: [
      '四大文档工程原型：极速开发者接入、二进制严格契约、多维交互式沙盒与典籍语义向量问答',
      '四维连续文档工程参数：倒排检索分词深度、API 沙盒超时阈值、交叉规范校验等级与代码绑定精度',
      '三重架构规范高可用保障：交叉依赖死循环自动熔断、离线 WASM 向量检索与实机代码实时热同步',
      '动态能效指标解算：单次 API 演练执行延迟、交叉规范一致性、全域代码映射覆盖率与圣典评级',
      '五阶段典籍沙盘：16部白皮书拓扑构建、离线倒排向量分词、API 交互沙盒调用、实机契约热绑定与防伪签名',
      'Godot 4.6 LTS 3 Tab 源码展台：开源 API 交互演练执行器、白皮书严格校验器与典籍向量检索索引器'
    ],
    relatedLinks: [
      { label: '十六卷架构白皮书', path: '/vble/docs', icon: '📚' },
      { label: '全域API演练工坊', path: '/vble/docs', icon: '🧪' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-roadmap-gantt-v310-2026-10-29',
    version: 'v2.2.310',
    date: '2026-10-29',
    title: '跨纪元版本演化沙盘、里程碑甘特拓扑与未来路线图工坊重磅实装',
    category: 'system',
    categoryName: '版本路线',
    icon: '🚀',
    tagType: 'success',
    description: '全面重构升级 RoadmapView 路线图演化门户：顶部标章升级为 VBLE Roadmap, Milestone Gantt & Epoch Sandbox v2.2.310，新增甘特拓扑与路线图工坊快捷直达；专区重磅实装【跨纪元版本演化沙盘、里程碑甘特拓扑与未来路线图工坊】（Milestone Gantt Topology, Epoch Evolution & Release Sandbox Studio）；覆盖四大路线图演化原型（敏捷持续交付流、纪元大版本封板流、社区心愿数据驱动流、企业级 LTS 稳健防御流）；支持研发算力投入指数 (30~150 SP/Sprint)、自动化 CI/CD 门禁测试覆盖率 (50%~99%)、架构重构与技术债预算比 (5%~45%) 与金丝雀灰度放量评估周期 (1~14 天) 连续微调；支持动态关键路径 (Critical Path) 实时拓扑重平衡、跨纪元存档二进制向下无损迁移兼容层与金丝雀灰度异常毫秒级自动熔断回退；实时解算下纪元交付周期 (优化至 1.8 周)、关键路径偏离率 (压降至 1.5%)、发布质量效能 (高达 98.4%) 与演化认证评级 (高达 EX·太古全域掌控)；内置五阶段沙盘推演进度与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：epoch_milestone_gantt_scheduler.gd、canary_release_feature_flag_gate.gd 与 savegame_epoch_lossless_migrator.gd。',
    highlights: [
      '四大路线图演化原型：敏捷持续交付、纪元大版本封板、社区心愿驱动与企业级 LTS 防御',
      '四维连续路线工程参数：研发算力指数、门禁测试覆盖率、技术债预算比与金丝雀放量周期',
      '三重演进高可用保障：关键路径拓扑重平衡、存档二进制向下兼容层与毫秒级灰度熔断器',
      '动态工程效能指标解算：下纪元交付周期、关键路径偏离率、发布质量效能与 EX 级全域掌控评级',
      '五阶段拓扑推演沙盘：DAG 拓扑构建、算力瓶颈压力平衡、CI/CD 门禁校验、无损存档封板与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源甘特关键路径调度器、金丝雀灰度门禁与跨纪元存档无损迁移器'
    ],
    relatedLinks: [
      { label: '未来演化路线图', path: '/vble/roadmap', icon: '🚀' },
      { label: '甘特拓扑与演化沙盘', path: '/vble/roadmap', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-systems-ecs-bus-v309-2026-10-29',
    version: 'v2.2.309',
    date: '2026-10-29',
    title: '全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊重磅实装',
    category: 'system',
    categoryName: '底层架构',
    icon: '⚙️',
    tagType: 'success',
    description: '全面重构升级 SystemsView 核心架构白皮书门户：顶部标章升级为 VBLE System Whitepaper, Micro-ECS & Zero-Copy Bus v2.2.309，新增底层 ECS 与零拷贝总线工坊快捷直达；专区重磅实装【全域游戏架构白皮书、底层 ECS 实体组件与零拷贝总线工坊】（System Whitepaper, Micro-ECS & Zero-Copy Bus Studio）；覆盖四大架构原型（纯血 ECS 高并发无锁流、微内核事件总线解耦流、SIMD 批处理数据驱动流、分布式跨线程任务调度流）；支持活动同屏实体上限容量 (10,000~200,000 entities)、总线事件分发吞吐速率 (100,000~2,000,000 ops/s)、跨系统内存对齐块大小 (64 B~1,024 B) 与系统逻辑时钟更新频率 (60 Hz~360 Hz) 连续微调；支持内存连续布局缓存命中优化（利用 L1/L2 缓存行预取，实现 CPU Cache Miss 率降至 1.2%）、零拷贝环形事件分发总线（无锁 RingBuffer 消除 GC 与内存分配开销）与 Worker 线程池无锁亲和性调度（基于 CPU 核心拓扑绑定计算线程）；实时解算单帧架构开销耗时 (低至 0.08 ms)、物理内存预分配开销 (优化至 18.2 MB)、全域架构高并发纯度与架构评级 (高达 EX·太古创世工业微内核)；内置五阶段架构基准测试沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：micro_ecs_entity_manager.gd、zero_copy_ring_event_bus.gd 与 system_scheduler_thread_pool.gd。',
    highlights: [
      '四大架构技术流派：纯血 ECS 无锁、微内核事件总线、SIMD 批处理驱动与跨线程调度',
      '四维连续系统工程参数：实体上限容量、事件分发吞吐、内存对齐块大小与时钟更新频率',
      '三重系统级架构保障：连续布局缓存预取优化、零拷贝环形分发总线与 Worker 线程池亲和性',
      '动态工程指标解算：单帧架构耗时、预分配内存开销、全域架构高并发纯度与 EX 级微内核认证',
      '五阶段基准测试沙盘：实体预分配、L1 Cache 填充、零拷贝总线广播、线程并发对齐与防伪导出',
      'Godot 4.6 LTS 3 Tab 源码展台：开源微型 ECS 管理器、零拷贝环形事件总线与系统调度线程池'
    ],
    relatedLinks: [
      { label: '系统架构白皮书', path: '/vble/systems', icon: '⚙️' },
      { label: '底层ECS与总线工坊', path: '/vble/systems', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-economy-primal-auction-v308-2026-10-29',
    version: 'v2.2.308',
    date: '2026-10-29',
    title: '跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊重磅实装',
    category: 'system',
    categoryName: '宏观金融',
    icon: '⚗️',
    tagType: 'success',
    description: '全面重构升级 EconomyView 宏观经济门户：顶部标章升级为 VBLE Macro Economy, Circuit Breaker & Primal Auction Studio v2.2.308，新增太古拍卖与金币熔断工坊快捷直达；专区重磅实装【跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊】（Cross-Realm Exchange, Gil Circuit Breaker & Primal Auction Studio）；覆盖四大跨界经济流派原型（跨界时空吉尔对冲流、太古圣遗物暗标拍卖行、虚空走私特种期货池、宏观通胀平抑主权基金）；支持跨界时空汇率对冲比率 (1.0x~5.0x)、吉尔金币熔断触发波动率 (±5%~±50%)、太古暗标竞拍加价杠杆 (1.0x~10.0x) 与黑市税收手续费返还率 (10%~100%) 连续微调；支持时空恶性通胀自动熔断断路器（物价单日波动突破 20% 时全域交易强制冻结并启动央行救市）、跨次元黑市零滑点恒定乘积池（依托太古储备金库保障，全量兑换实现 0 摩擦零滑点）与 999999999 太古金币财富天花板解除（突破传统 99,999,999 吉尔上限，支持亿级太古圣金储存）；实时解算单周期预估宏观总成交额 (突破 15,000万+ Gil)、预期期货对冲净套利额 (突破 3,000万+ Gil)、全域平准稳态系数与商业金融认证评级 (高达 EX·太古创世主权财阀)；内置五阶段宏观金融推演沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：cross_realm_exchange_broker.gd、gil_inflation_circuit_breaker.gd 与 primal_auction_bidding_system.gd。',
    highlights: [
      '四大跨界经济流派：时空吉尔汇兑对冲、圣遗物暗标拍卖、走私特种期货与通胀平抑主权基金',
      '四维连续宏观金融参数：汇率对冲比率、金币熔断波动率、暗标竞拍加价杠杆与手续费返还率',
      '三重宏观调控终极保障：恶性通胀自动熔断器、跨界零滑点恒定乘积池与 999999999 财富解限',
      '动态能效指标解算：预估宏观总成交额、期货对冲净利润、平准基金稳态系数与 EX 级财阀认证',
      '五阶段推演沙盘：城邦物价基差、流动性对冲注入、暗标撮合挂载、财富解限对齐与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源汇率撮合经纪人、金币熔断断路器与暗标竞拍系统'
    ],
    relatedLinks: [
      { label: '宏观经济与黑市期货', path: '/vble/economy', icon: '⚗️' },
      { label: '太古拍卖与金币熔断', path: '/vble/economy', icon: '🪙' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vehicles-mythic-cruise-v307-2026-10-29',
    version: 'v2.2.307',
    date: '2026-10-29',
    title: '全地形神话载具、动力拓扑引擎与空天巡航工坊重磅实装',
    category: 'system',
    categoryName: '载具动力',
    icon: '🛸',
    tagType: 'success',
    description: '全面重构升级 VehiclesView 多维载具探索门户：顶部标章升级为 VBLE Mythic Vehicles, Planetary Cruise & Topology Studio v2.2.307，新增空天动力拓扑工坊快捷直达；专区重磅实装【全地形神话载具、动力拓扑引擎与空天巡航工坊】（Mythic Vehicles, Planetary Cruise & Topology Studio）；覆盖四大神话载具构架（月之巨鲸·红月穿梭次元母舰、诸神黄昏·超魔导歼星空母、太古黄金陆行鸟·次元破障灵骑、鹦鹉螺号·万米深渊暗物质潜艇）；支持推进器磁场约束度 (10%~100%)、亚光速曲率泡膨胀比 (1.0~8.0x)、全地形重力阻尼系数 (0.1~2.0 G) 与舰载护盾能量回充速率 (100~5000 kW) 连续微调；支持虚空引力透镜反重力巡航锁（抵消行星引力场，大气层内外零摩擦极速航行）、暗物质暗流自适应护盾发生器（全域吸收外层空间高能辐射与深渊万米水压，撞击吸收率达 100%）与 999999 马赫时空折跃超光速突破器（解除常规速度物理极限，单次折跃最高瞬达 9,999,999 km/h 超光速极境）；实时解算巡航峰值时速 (突破 1,000,000+ km/h)、行星间穿梭耗时 (低至 0.80 小时直达)、舰体结构抗压硬度与载具工程认证位阶 (高达 EX·太古星海造物主级母舰)；内置五阶段空天巡航推演沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：mythic_vehicle_propulsion_engine.gd、planetary_cruise_topology_navigator.gd 与 tachyon_velocity_cap_breaker.gd。',
    highlights: [
      '四大神话载具：月之巨鲸次元母舰、诸神黄昏歼星空母、太古黄金陆行鸟与鹦鹉螺号潜艇',
      '四维连续巡航动力学：推进磁场约束度、曲率泡膨胀比、全地形重力阻尼与护盾回充速率',
      '三重空天巡航保障：反重力巡航锁、暗物质自适应护盾与 999999 马赫超光速突破器',
      '动态能效指标解算：实际巡航峰值时速、行星间穿梭耗时、舰体抗压硬度与 EX 级母舰认证',
      '五阶段推演沙盘：动力骨架扫描、曲率反重力场、暗物质护盾、超光速突破与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源载具推进引擎、行星际拓扑导航机与超光速突破器'
    ],
    relatedLinks: [
      { label: '多维载具探索法则', path: '/vble/vehicles', icon: '🛸' },
      { label: '空天动力拓扑工坊', path: '/vble/vehicles', icon: '🚀' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-armory-party-synergy-v306-2026-10-29',
    version: 'v2.2.306',
    date: '2026-10-29',
    title: '全域神装配装全息拓扑、四人队伍极意协同与伤害天花板穿透模拟工坊重磅实装',
    category: 'equipment',
    categoryName: '战队配装',
    icon: '🛡️',
    tagType: 'success',
    description: '全面重构升级 ArmorySimulatorView 全员配装门户：顶部标章升级为 VBLE Loadout Synergy, Party Resonance & Cap Breaker Studio v2.2.306，新增四人战队配装协同工坊快捷直达；专区重磅实装【全域神装配装全息拓扑、四人队伍极意协同与伤害天花板穿透模拟工坊】（Party Loadout Synergy & Damage Cap Studio）；覆盖四大战队流派协同构架（光辉神圣暴击连携流、暗夜虚空二刀流神速流、太古元素连珠连续魔流、创世先驱全神话配装极意流）；支持四人队伍共鸣契合度 (10%~100%)、武器灵髓附魔强化阶数 (+1~+15阶)、破限伤害乘数放大率 (1.5x~5.0x) 与防具全抗性硬化覆盖率 (50%~100%) 连续微调；支持跨角色装备槽位自由互换协议（打破职业限制，全员可自由装备任意武器与重甲）、全队生命护盾无损均摊网络（任意角色受创时由全队等额分摊，杜绝单体猝死）与 999999 破限爆发伤害天花板穿透器（击碎伤害天花板，单次暴击斩击最高冲破 9,999,999 极限真伤）；实时解算战队极意单发爆发 (突破 2,500,000+ DMG)、全队综合战力加权值 (突破 220,000+ CP)、等效生存抗性硬度与战队配装认证位阶 (高达 EX·太古创世终极战队)；内置五阶段配装协同推演沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：party_loadout_synergy_matrix.gd、cross_hero_equipment_exchanger.gd 与 damage_cap_governor_breaker.gd。',
    highlights: [
      '四大战队流派：光辉圣剑暴击连携、虚空二刀流神速、太古元素连续魔与创世神装极意',
      '四维连续配装参数：队伍共鸣契合度、武器灵髓强化阶数、破限伤害乘数与防具抗性覆盖率',
      '三重终极配装保障：跨角色槽位互换协议、全员护盾均摊防猝死网络与 999999 天花板穿透',
      '动态能效指标解算：战队极意爆发伤害、全队综合战力加权、等效抗性硬度与 EX 级战队认证',
      '五阶段推演沙盘：32 槽位拓扑、以太催化校准、护盾均摊挂载、伤害管线对齐与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源战队共鸣矩阵、跨角色装备互换器与伤害天花板穿透器'
    ],
    relatedLinks: [
      { label: '全员配装与神装图鉴', path: '/vble/armory', icon: '⚔️' },
      { label: '战队协同配装工坊', path: '/vble/armory', icon: '🛡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-summons-high-dim-v305-2026-10-29',
    version: 'v2.2.305',
    date: '2026-10-29',
    title: '全域太古幻兽高维召唤契约、以太逆流祈愿与神威降临工坊重磅实装',
    category: 'system',
    categoryName: '高维召唤',
    icon: '🐉',
    tagType: 'success',
    description: '全面重构升级 SummonsView 幻兽与召唤神殿门户：顶部标章升级为 VBLE High-Dimensional Summons & Aetheric Prayer v2.2.305，新增高维召唤神威工坊快捷直达；专区重磅实装【全域太古幻兽高维召唤契约、以太逆流祈愿与神威降临工坊】（High-Dimensional Summons & Aetheric Prayer Studio）；覆盖四大高维神威契约原型（终焉巴哈姆特·龙王神圣核爆降临、沧海利维亚桑·万丈海啸绝对冲蚀、真·奥丁斩铁剑·因果律一刀两断、不灭神鸟凤凰·全员涅槃复生余烬）；支持以太逆流注能深度 (10%~100%)、祈愿神威共鸣赫兹 (100~999 Hz)、召唤师魂印调和度 (50%~200%) 与幻兽界域时空穿梭曲率 (1.0~5.0 G) 连续微调；支持 0 MP 极意以太逆流祈愿锁（无需自身 MP，直接抽取环境游离以太）、双重幻兽同契协同共振（允许两柱太古神明同时显圣降临，合力激发复合元素毁天灭地合体技）与 999999 破限爆发神格解放符印（解除伤害天花板，单次神威冲破 9,999,999）；实时解算幻兽神威极限爆发伤害 (突破 900,000+ DMG)、全队涅槃圣盾吸收量 (突破 35,000+ HP)、降临维持时限与召唤神阶契约评级 (高达 EX·太古创世终焉幻兽至尊)；内置五阶段高维召唤推演沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：high_dimensional_summon_contract.gd、aether_backflow_prayer_engine.gd 与 dual_celestial_harmonic_synergy.gd。',
    highlights: [
      '四大神威契约：终焉巴哈姆特核爆、沧海利维亚桑海啸、真奥丁一刀两断与不灭凤凰涅槃',
      '四维连续契约参数：以太逆流注能深度、祈愿共鸣赫兹、召唤师魂印调和度与界域穿梭曲率',
      '三重降临神格保障：0 MP 逆流祈愿锁、双重幻兽同契协同共振与 999999 伤害天花板穿透',
      '动态能效指标解算：神威极限爆发伤害、涅槃圣盾护佑值、降临维持时限与 EX 级契约评级',
      '五阶段推演沙盘：高维法阵测算、灵魂烙印校准、双契协同挂载、神格解放对齐与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源高维契约解算器、以太祈愿引擎与双兽同契共振机'
    ],
    relatedLinks: [
      { label: '幻兽与召唤神殿', path: '/vble/summons', icon: '🐉' },
      { label: '高维召唤神威工坊', path: '/vble/summons', icon: '🌌' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boss-tactics-ai-fsm-v304-2026-10-29',
    version: 'v2.2.304',
    date: '2026-10-29',
    title: '十四柱世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊重磅实装',
    category: 'npc',
    categoryName: '首领转相',
    icon: '👹',
    tagType: 'error',
    description: '全面重构升级 BossTacticsView 首领攻坚全鉴门户：顶部标章升级为 VBLE World Bosses, AI State Machine & Despair Overdrive v2.2.304，新增十四柱首领 AI 工坊快捷直达；专区重磅实装【十四柱世界首领 AI 状态机、多阶段转相机制与狂暴绝境断路工坊】（World Boss AI State Machine & Despair Overdrive Studio）；覆盖十四柱世界首领四大转相代表（太古神龙·万重海啸冰霜转相、欧米茄·波动炮狂暴过载转相、新·艾克斯迪斯·四象虚空转相、终焉虚空君主·因果断裂转相）；支持阶段转相血线阈值 (10%~50%)、狂暴超时倒计时 (60~300秒)、绝境破防易伤乘数 (1.5x~4.5x) 与全屏歼灭技蓄力前摇 (800~4000ms) 连续微调；支持阶段转相无敌膜穿透符印（突破首领多阶段转相绝对无敌免伤盾，真伤穿透 100%）、狂暴灭团绝境防猝死断路器（首领灭团大招判定时强制保留 1 HP 锁血并赠送 3 秒绝境反击无敌）与 999999 破限爆发处决裁决锁（解除伤害天花板，单次处决最高直击 9,999,999 极限真伤）；实时解算首领狂暴有效秒伤 (突破 200,000+ DPS)、阶段转相剩余窗口、破防绝境处决真伤 (突破 1,800,000+ DMG) 与攻坚难度评级 (高达 EX·太古绝境十四柱之巅)；内置五阶段首领 AI 状态推演沙盘与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：world_boss_ai_state_machine.gd、phase_transition_invincible_piercer.gd 与 rage_wipe_circuit_breaker.gd。',
    highlights: [
      '四大转相原型：太古神龙万重海啸、欧米茄波动炮过载、新艾克斯迪斯四象虚空与虚空君主',
      '四维连续阶段参数：转相血线阈值、狂暴超时倒计时、绝境破防易伤乘数与歼灭蓄力前摇',
      '三重攻坚断路保障：转相无敌膜穿透符印、防猝死锁血断路器与 999999 伤害天花板穿透',
      '动态能效指标解算：首领狂暴有效秒伤、转相剩余安全窗口、绝境处决真伤与 EX 级评定',
      '五阶段推演沙盘：AI 决策树扫描、以太血线信号、易伤模型加载、锁血断路对齐与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源状态机转移方程、转相穿透器与防猝死断路器'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '👹' },
      { label: '十四柱首领AI工坊', path: '/vble/boss-tactics', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-tactics-frame-stagger-v303-2026-10-29',
    version: 'v2.2.303',
    date: '2026-10-29',
    title: '全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊重磅实装',
    category: 'system',
    categoryName: '战术破防',
    icon: '⚔️',
    tagType: 'success',
    description: '全面重构升级 BattleTacticsView 战斗法则全鉴门户：顶部标章升级为 VBLE Battle Tactics, Micro-ATB & Stagger Studio v2.2.303，新增 ATB 帧数对齐破防工坊快捷直达；专区重磅实装【全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊】（ATB Flow & Frame Sync Stagger Studio）；覆盖四大战斗时序原型（超光速 ATB 脉冲加速流、跨帧双人连携合击型、极限虚弱破防粉碎型、全域时空停滞主宰型）；支持 ATB 时钟倍频加速比率 (1.0x~5.0x)、连携合击对齐帧宽 (1~12帧)、领主破防易伤增幅 (+50%~+300%) 与连携暴击穿透层数 (1~8层) 连续微调；支持零延迟瞬时输入缓冲断路器（消除输入抖动，战技指令精准锁相于物理帧第 0 纳秒）、完美同帧合体技必定暴击锁（双角色 3 帧内合击 100% 触发真伤暴击）与 999999 破限爆发伤害天花板穿透器（解除 999999 伤害天花板，单次连携最高斩击冲破 9,999,999）；实时解算连携极限爆发伤害 (突破 280,000+ DMG)、ATB 单回合充能周期 (低至 0.40 秒/回合)、领主破防易伤乘数 (高达 3.50x+) 与战术协同评阶 (高达 EX·太古时空战律至高统帅)；内置五阶段战术帧同步沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：atb_dynamic_clock_scheduler.gd、cross_frame_combo_synchronizer.gd 与 boss_stagger_vulnerability_pipeline.gd。',
    highlights: [
      '四大时序原型：超光速 ATB 脉冲加速、跨帧合击对齐、极限虚弱破防与时空停滞神域',
      '四维连续时序参数：时钟倍频加速比、连携合击对齐帧宽、破防易伤增幅与暴击穿透层数',
      '三重实战战术保障：零延迟输入缓冲、完美同帧必定暴击锁与 999999 伤害天花板穿透器',
      '动态能效指标解算：连携极限爆发伤害、充能极速周期、领主破防易伤乘数与 EX 级评阶',
      '五阶段推演沙盘：敏捷时钟初值、前摇合体对齐、霸体韧性消融、破限对齐与证书闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源动态时钟调度机、跨帧连携同步器与领主破防管线'
    ],
    relatedLinks: [
      { label: '战斗法则与微秒ATB', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '帧数对齐破防工坊', path: '/vble/battle-tactics', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-jobs-omni-pioneer-v302-2026-10-29',
    version: 'v2.2.302',
    date: '2026-10-29',
    title: '全域职业双轨觉醒、天梯极意流转与万能先驱者矩阵工坊重磅实装',
    category: 'system',
    categoryName: '职业双轨',
    icon: '🌌',
    tagType: 'success',
    description: '全面重构升级 JobsView 职业全典门户：顶部标章升级为 VBLE Job Dual-Awakening & Omni Pioneer Matrix v2.2.302，新增主视图第 7 Tab【职业双轨觉醒与万能先驱者矩阵工坊】（Omni Pioneer Dual-Awakening Studio）；覆盖四大先驱者双轨构架（辉光圣骑士·神圣裁决与守护双轨、虚空影刃·相位二刀流与暗夜双轨、太古魔导士·四元聚合与时空黑洞双轨、超然先驱自由人·全被动大成与万能先驱双轨）；支持双轨觉醒共鸣度 (10%~100%)、天梯极意流转层数 (1~10层)、ABP 极速注入速率 (100~5000 ABP/s) 与全被动贯通乘数 (1.5x~5.0x) 连续微调；支持自由人全职业被动无损贯通锁（职业所有进阶被动特权 100% 贯通至自由人身，零属性损耗衰减）、天梯极意流转瞬发断路器（技能后摇归零，双轨战技无缝连环触发）与 999999 伤害天花板神力破限器（解除所有单段攻击 999999 伤害限制，真伤斩击突破至 9,999,999）；实时解算先驱者神圣战力 (突破 160,000+ CP)、极意单发破限伤害 (突破 850,000+ DMG)、全职业精通耗时与先驱者认证位阶 (高达 EX·太古万能先驱主宰神座)；内置五阶段双轨觉醒沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：omni_pioneer_dual_awakening.gd、freeman_passive_lossless_bridge.gd 与 secret_arts_flow_controller.gd。',
    highlights: [
      '四大先驱者原型：辉光圣骑士神圣裁决、虚空影刃相位双持、太古魔导四元禁咒与超然自由人',
      '四维连续双轨参数：双轨觉醒共鸣度、天梯极意流转层数、ABP 极速注入速率与全被动贯通乘数',
      '三重先驱终极保障：自由人无损贯通锁、极意流转瞬发断路器与 999999 伤害天花板神力破限',
      '动态能效指标解算：先驱者神圣战力、极意单发破限伤害、精通冲级耗时与 EX 级神座认证',
      '五阶段推演沙盘：水晶烙印解构、光暗双轨拓扑、极意流转挂载、破限对齐与证书生成',
      'Godot 4.6 LTS 3 Tab 源码展台：开源先驱者双轨解算器、自由人贯通中介与极意流转控制器'
    ],
    relatedLinks: [
      { label: '职业全典与精通', path: '/vble/jobs', icon: '📜' },
      { label: '先驱者矩阵工坊', path: '/vble/jobs', icon: '🌌' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-monsters-abyss-mutation-v301-2026-10-29',
    version: 'v2.2.301',
    date: '2026-10-29',
    title: '全域深渊魔物生态变异、词缀遗传谱系与世界首领狂暴推演工坊重磅实装',
    category: 'npc',
    categoryName: '深渊变异',
    icon: '👾',
    tagType: 'warning',
    description: '全面重构升级 MonstersView 全域魔物大图鉴门户：顶部标章升级为 VBLE Bestiary, Affix Lineage & Overdrive Studio v2.2.301，新增深渊变异与狂暴破限工坊快捷跳转；专区重磅实装【全域深渊魔物生态变异、词缀遗传谱系与世界首领狂暴推演工坊】（Abyss Mutation & Affix Studio）；覆盖四大变异原型（虚空水蛭·暗物质吞噬型、炼狱贝希摩斯·熔岩狂暴型、超光速怨灵·相位撕裂型、衔尾蛇巨兽·无限再生型）；支持以太侵蚀深度 (10%~100%)、词缀遗传代数 (1~12代)、狂暴临界血线 (15%~50%) 与狂暴破防易伤率 (1.2x~4.0x) 连续微调；集成深渊突变基因阻断锁（锁定恶性畸变扩散，理智阈值保底 +25%）、远古首领词缀逆转环（逆转敌方狂暴词缀为全队暴击增益）与 999999 破限暴击承伤脱壳（承受单发百万级真伤暴击时强制触发 4.5 秒阶段性硬直脱壳）；实时解算变异魔物总战力 (突破 110,000+ CP)、狂暴极限秒伤 (突破 120,000+ DPS)、词缀遗传纯度与灾厄危险评级 (高达 EX·终焉灭世真神)；内置五阶段深渊变异狂暴沙盘推演与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 实机驱动：abyss_mutation_genetic_pipeline.gd、boss_berserk_overdrive_matrix.gd 与 affix_lineage_inheritance_broker.gd。',
    highlights: [
      '四大变异原型：虚空水蛭吞噬母体、炼狱贝希摩斯、超光速怨灵与衔尾蛇无限巨兽',
      '四维连续变异参数：以太侵蚀深度、词缀遗传代数、狂暴临界血线与破防易伤率全域微调',
      '三重首领脱壳防护：深渊突变阻断锁、首领词缀逆转环与 999999 破限暴击承伤脱壳',
      '多维动态指标解算：变异魔物总战力、狂暴极限秒伤、代际遗传纯度与灾厄评级推演',
      '五阶段沙盘推演终端：侵蚀场扫描、代际杂交分离、狂暴过载校准与证书生成闭环',
      'Godot 4.6 LTS 3 Tab 源码展台：开源突变侵蚀管线、狂暴超频状态机与词缀中介'
    ],
    relatedLinks: [
      { label: '魔物大图鉴与抗性图谱', path: '/vble/monsters', icon: '👾' },
      { label: '首领狂暴推演工坊', path: '/vble/monsters', icon: '⚡' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-home-omni-nexus-v300-2026-10-29',
    version: 'v2.2.300',
    date: '2026-10-29',
    title: '全域时空裂隙核心门户、全息矩阵与太古创世终极枢纽工坊重磅实装',
    category: 'system',
    categoryName: '创世枢纽',
    icon: '🏛️',
    tagType: 'success',
    description: '迎来 300 版本史诗里程碑大典！全面重构升级 HomeView 游戏核心总门户：顶部实时演进标章升级为【v2.2.300 里程碑正式版】，快捷导航条新增【太古创世终极枢纽工坊】直达锚点；专区压轴重磅实装【全域时空裂隙核心门户、全息矩阵与太古创世终极枢纽工坊】（Omni Spacetime Nexus & Primal Creation Studio）；覆盖四大创世枢纽构架（太古星辰太初创世基石、光暗二元世界线收束枢纽、永恒空天浮岛拓扑回廊、虚空深渊全息量子引力中枢）；提供微调四大创世参数：以太能级共振熵 (0.1~5.0 TeV)、因果拓扑维数 (3.0~11.0 D)、跨界带宽吞吐量 (10~500 Gbps) 与全域节点同步率 (10%~100%)；集成全息矩阵量子态锁相环、多维因果回溯绝缘体与零拷贝跨进程微秒级总线三重高能保障；实时解算全域时空稳定性系数、创世矩阵神格共鸣度、跨界穿梭安全裕度与全息枢纽评定等级（高达 EX·太古创世终极主宰神域）；内置五阶段全息创世沙盘推演与离线创世证书导出；源码展台升级 3 Tab，全面开源 Godot 4.6 LTS 核心驱动：omni_spacetime_nexus_kernel.gd、quantum_dimension_synchronizer.gd 与 zero_copy_cross_realm_bus.gd。',
    highlights: [
      '四大创世枢纽构架：太古星辰创世基石、光暗二元收束枢纽、空天浮岛回廊与虚空量子中枢',
      '四维连续创世参数：以太能级共振熵、因果拓扑维数、跨界带宽吞吐量与全域节点同步率微调',
      '三重终极防护机制：全息矩阵量子锁相环、多维因果回溯绝缘体与零拷贝跨进程微秒级总线',
      '动态能效指标解算：全域时空稳定性、矩阵神格共鸣度、跨界穿梭安全裕度与 EX 级评定',
      '五阶段创世推演终端：初始化以太谐振、拓扑因果交织、全息总线挂载与创世闭环认证',
      'Godot 4.6 LTS 3 Tab 源码展台：开源创世核心内核、量子多维同步器与零拷贝跨界总线'
    ],
    relatedLinks: [
      { label: '时空裂隙总门户', path: '/vble', icon: '🏛️' },
      { label: '里程碑创世工坊', path: '/vble', icon: '🌌' },
      { label: '演进里程碑路线图', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-equipment-essence-infusion-2026-10-29',
    version: 'v2.2.299',
    date: '2026-10-29',
    title: '全域太古神兵圣遗物灵髓注能、永恒传世精炼与神格觉醒工坊重磅实装',
    category: 'equipment',
    categoryName: '圣遗物注能',
    icon: '👑',
    tagType: 'success',
    description: '全面重构升级 EquipmentView 神兵图鉴门户：顶部标章升级为 VBLE Mythic Weapons, Essence Infusion & Divine Studio v2.2.299，新增圣遗物灵髓注能工坊快捷直达；专区重磅实装【全域太古神兵圣遗物灵髓注能、永恒传世精炼与神格觉醒工坊】（Ancient Relic Spiritual Essence & Divine Awakening Studio）；覆盖四大圣遗物神格流派（王者誓约·神圣王者之剑、死星暗核·虚空屠龙神枪、太古星宿·创世大贤者神杖、虚空相位·佐助时空绝命刃）；实现灵髓浸润深度 (10%~100%)、神性共鸣赫兹 (100~999 Hz)、高炉淬火极温 (1200~4500 ℃) 与以太压缩比率 (1.0~5.0x) 连续微调；支持晶格过热防碎裂神圣封印（极温超频失败零碎裂降阶，保底返还 90% 灵髓）、神格觉醒极品词缀锁相环（锁定暴击与穿透词缀下限，必出 SSS 级神性特质）与超越 999999 破限真伤之印（解除伤害上限，单次暴击最高可达 9,999,999）；实时解算神圣神兵战力 (突破 75,000+ CP)、单发破限爆发真伤 (突破 950,000+ DMG)、以太浸润纯度与神兵传世认证位阶 (高达 EX·太古创世真神圣遗物)；实装五阶段神格觉醒仿真推演终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 ancient_relic_essence_infusion_engine.gd、godhood_divine_awakening_matrix.gd 与 anti_shatter_divine_seal_guard.gd。',
    highlights: [
      '四大圣遗物神格流派：王者誓约圣剑、死星虚空屠龙枪、创世大贤者神杖与佐助绝命刃',
      '四维连续注能参数：灵髓浸润深度、神性共鸣赫兹、高炉淬火极温与以太压缩比率全域微调',
      '防碎裂神圣封印：极温超频失败零碎裂降阶保障，保底返还 90% 珍稀灵髓残渣',
      '神格词缀锁相环：锁定生成物关键神性词缀下限，定向洗练 SSS 级至高特权词缀',
      '超越 999999 真伤之印：全面解除伤害天花板，单次暴击斩击最高冲破 9,999,999',
      'Godot 4.6 LTS 3 Tab 源码展台：新增灵髓注能引擎、神格觉醒概率矩阵与防碎裂封印'
    ],
    relatedLinks: [
      { label: '神兵图鉴与灵髓注能', path: '/vble/equipment', icon: '👑' },
      { label: '多角色神兵配装模拟', path: '/vble/armory', icon: '⚔️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-gallery-holographic-spectrum-2026-10-29',
    version: 'v2.2.298',
    date: '2026-10-29',
    title: '全域超光速着色器管线、全息折射光栅与全光谱渲染工坊重磅实装',
    category: 'ui',
    categoryName: '全息光栅',
    icon: '🌈',
    tagType: 'success',
    description: '全面重构升级 GalleryView 视觉画廊门户：顶部标章升级为 VBLE Visual, Holographic Shader & Spectrum Studio v2.2.298，新增全息光谱渲染工坊快捷直达；专区重磅实装【全域超光速着色器管线、全息折射光栅与虚空全光谱渲染工坊】（Holographic Refraction & Full-Spectrum Rendering Studio）；覆盖四大光谱着色器流派（全息多层衍射光栅、快子相干柯西色散、虚空黑体热核辐射、两仪双极偏振以太流）；实现全息衍射光栅常数 (100~1200 条/mm)、双折射柯西色散指数 (1.10~2.50)、黑体辐射有效色温 (2000~12000 K) 与光线追踪采样反弹深度 (1~8 次) 连续微调；支持时间序列时空联合降噪 TAA/TSR（多帧历史平滑，极低开销消除杂讯斑点）、光敏性防过曝安全滤镜（限制 HDR 瞬时峰值辉光突变，呵护视力健康）与 VRAM 显存溢出零抖动保护阀（超 4GB 预警阈值时自适应降采样，杜绝掉帧卡顿）；实时解算渲染管线帧延迟 (低至 1.8 ms)、全域光子辐射通量 (突破 850,000+ Lux)、显存 VRAM 能效占用与视觉引擎认证评级 (高达 EX 终极全息天穹级)；实装五阶段光谱渲染仿真推演终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 holographic_grating_spectrum.gdshader、full_spectrum_renderer_pipeline.gd 与 vram_jitter_free_memory_guard.gd。',
    highlights: [
      '四大光谱着色器流派：全息薄膜衍射、快子柯西色散、黑体热核辐射与双极圆偏振流',
      '四维连续光栅渲染参数：光栅密度、色散指数、黑体色温与光追反弹深度全域微调',
      '时间序列联合降噪 (TAA/TSR)：多帧抖动平滑反走样，低性能开销提供纯净电影画面',
      '光敏性防过曝安全滤镜：动态平衡瞬时高动态 HDR 辉光爆发，全面守护视力健康',
      'VRAM 显存零抖动保护阀：智能监测显存压力动态降采样次级缓冲，杜绝微卡顿与溢出',
      'Godot 4.6 LTS 3 Tab 源码展台：新增全息衍射着色器、光谱编排器与显存防溢出控制器'
    ],
    relatedLinks: [
      { label: '视觉画廊与全息着色器', path: '/vble/gallery', icon: '🌈' },
      { label: '神兵多角色全息配装', path: '/vble/armory', icon: '⚔️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dungeons-guardian-breaker-2026-10-29',
    version: 'v2.2.297',
    date: '2026-10-29',
    title: '全域高难地宫迷宫探险、机关陷阱解密与守护领主狂暴破限工坊重磅实装',
    category: 'maps',
    categoryName: '地宫破限',
    icon: '⚔️',
    tagType: 'success',
    description: '全面重构升级 DungeonsView 全域地宫门户：顶部标章升级为 VBLE Dungeon Enigma, Trap Matrix & Guardian Breaker Studio v2.2.297，新增守护领主狂暴破限工坊快捷直达；专区重磅实装【全域高难地宫迷宫探险、机关陷阱解密与守护领主狂暴破限工坊】（Guardian Overdrive Breaker Studio）；覆盖四大地宫守门领主（巴比伦灭世巨神兵、始源海沟利维坦灾厄、虚空回廊奥米加改、死星王座暗黑神官）；实现领主狂暴烈度 (100%~500%)、机关陷阱密度 (10~100 个/层)、晶核以太过载 (1.0~10.0 GW) 与全员破韧削能效率 (50%~250%) 连续微调；支持致死机关时空回溯钟（踩中秒杀机关瞬间时间倒流 3 秒，免于团灭）、狂暴过载安全泄压阀（领主狂暴超频时触发柔性泄流，伤害削减 35%）与全队伤害上限解禁符（解禁 99999 伤害天花板，单次暴击最高达 999,999）；实时解算破限爆发期望伤害 (突破 550,000+ DMG)、领主狂暴瘫痪概率 (高达 98.8%)、机关陷阱解除胜率与地宫征服者认证位阶 (高达 SSS 级太古秘境屠神者)；实装五阶段地宫攻坚推演仿真终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 dungeon_guardian_overdrive_breaker.gd、lethal_trap_temporal_rewind_guard.gd 与 core_stagger_stamina_controller.gd。',
    highlights: [
      '四大地宫守门领主：巨神兵重力践踏、利维坦深海海啸、奥米加波动光束与神官死星陨落',
      '四维连续地宫参数：领主狂暴烈度、陷阱密度、晶核过载与破韧削能效率全域微调',
      '致死机关时空回溯钟：致命陷阱触发即刻逆转时间轴 3 秒，彻底防范全队团灭',
      '狂暴过载安全泄压阀：超频狂暴阶段诱发以太阻尼泄流，大幅弱化守门领主尖峰伤害',
      '全队伤害上限解禁符：解禁 99999 极值天花板，全技能全真伤开放 999,999 神级暴击',
      'Godot 4.6 LTS 3 Tab 源码展台：新增守门狂暴破限器、时空回溯断路器与韧性控制器'
    ],
    relatedLinks: [
      { label: '地宫导览与守护领主', path: '/vble/dungeons', icon: '⚔️' },
      { label: '世界场景与位面拓扑', path: '/vble/scenes', icon: '🌐' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-scenes-planar-warp-2026-10-29',
    version: 'v2.2.296',
    date: '2026-10-29',
    title: '全域大地图时空穿梭拓扑、位面生态雷达与大陆互联工坊重磅实装',
    category: 'maps',
    categoryName: '位面拓扑',
    icon: '🌐',
    tagType: 'success',
    description: '全面重构升级 ScenesView 全域大地图与场景门户：顶部标章升级为 VBLE World Scenes, Warp Topology & Planar Radar Matrix v2.2.296，新增时空位面拓扑工坊快捷直达；专区重磅实装【全域大地图时空穿梭拓扑、位面生态雷达与大陆动态互联工坊】（Planar Warp Topology Studio）；覆盖四大世界位面拓扑（始源第一世界大陆、第二世界以太裂隙、浮空大陆云海空域、时空交汇交错零点）；实现位面跃迁能量 (100~999 MeV)、生态魔物变异熵 (0.1~5.0x)、商会物价平抑指数 (50%~200%) 与穿梭几何曲率 (1.0~10.0 G) 连续微调；支持时空位面防漂移锚桩（场景切换防坐标撕裂失准，跃迁稳态 +20%）、生态变异激增抑制场（抑制周边怪群狂暴化，保全商路与聚落安全）与商会跨界反倾销关税盾（自动抹平两界物价剪刀差，保护商品平价流通）；实时解算位面穿梭稳定性 (高达 99.8%)、生态威胁排斥势 (突破 480,000+ J)、商贸周转能效评级 (突破 140%+) 与位面探险家认证位阶 (高达 EX 始源超维探索神官)；实装五阶段时空穿梭仿真推演终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 world_planar_warp_topology_engine.gd、planar_ecology_radar_scanner.gd 与 cross_realm_trade_equilibrium_broker.gd。',
    highlights: [
      '四大世界位面拓扑：盖亚繁盛大陆、深渊交错裂隙、云端浮空群岛与始源时空奇点全谱系',
      '四维连续拓扑参数：跃迁能量、生态变异熵、物价平抑指数与穿梭几何曲率全域微调',
      '时空防漂移锚桩：杜绝跨场景切图坐标撕裂失准，保障位面穿梭绝对精度与稳态',
      '生态变异抑制场：有效压制地脉异常激波诱发之魔物狂暴化，确保交通要道安全',
      '跨界反倾销关税盾：自适应抹平两界物价剪刀差，杜绝商人恶意囤积投机炒作',
      'Godot 4.6 LTS 3 Tab 源码展台：新增位面跃迁引擎、生态雷达扫描器与商贸经纪人'
    ],
    relatedLinks: [
      { label: '世界场景与位面拓扑', path: '/vble/scenes', icon: '🌐' },
      { label: '全域支线与寻宝工坊', path: '/vble/sidequests', icon: '🗺️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sidequests-bounty-rating-2026-10-29',
    version: 'v2.2.295',
    date: '2026-10-29',
    title: '全域多维度世界探索支线、悬赏委托评级与信赖度演化工坊重磅实装',
    category: 'system',
    categoryName: '悬赏信赖',
    icon: '🎖️',
    tagType: 'success',
    description: '全面重构升级 SidequestsView 支线与寻宝门户：顶部标章升级为 VBLE Sidequests, Bounty Rating & Trust Studio v2.2.295，新增悬赏评级与信赖度工坊快捷直达；专区重磅实装【全域多维度世界探索支线、悬赏委托评级与信赖度演化工坊】（Bounty Rating & Trust Studio）；覆盖四大委托流派（SS 级太古巨龙讨伐令、巴比伦遗迹学者护送、时空裂隙黑市禁运截获、全域居民心愿信赖羁绊）；实现委托难度星级 (1~10 星)、公会信赖声望 (100~5000 Pt)、队伍羁绊共鸣度 (50%~200%) 与探险报酬溢价系数 (1.0~4.0x) 连续微调；支持悬赏全额履约保险契约（任务失败全额保全物资并补偿 60% 基础抚恤金）、极品报酬双倍锁相环（锁定稀有材料掉落率，必定触发隐藏额外宝箱）与超时空紧急呼叫救援信标（战局濒危瞬移脱险，确保队伍零伤亡）；实时解算委托完成期望胜率 (高达 99.8%)、总报酬金币收益 (突破 850,000+ Gil)、公会荣誉功勋积分 (突破 4,000+ Pt) 与冒险家认证位阶 (高达 SSS 级太古神话领主)；实装五阶段委托派遣推演仿真终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 bounty_guild_dispatcher_system.gd、npc_trust_evolution_manager.gd 与 bounty_insurance_risk_guard.gd。',
    highlights: [
      '四大委托公会流派：太古巨龙讨伐、巴比伦学者护送、裂隙黑市截获与居民信赖羁绊',
      '四维连续悬赏参数：委托星级、信赖声望、队伍羁绊与报酬溢价全域微调',
      '全额履约保险契约：战局受挫零碎裂物资全额保全，并赔付 60% 抚恤救济金',
      '极品报酬双倍锁相：锁定高阶战利品掉落率，保底触发隐藏宝箱与神兵材料',
      '超时空紧急救援信标：危机瞬间触发位面跃迁撤离，团队成员零伤亡绝对防护',
      'Godot 4.6 LTS 3 Tab 源码展台：新增公会悬赏调度器、信赖状态机与履约保险守护者'
    ],
    relatedLinks: [
      { label: '支线考据与悬赏工坊', path: '/vble/sidequests', icon: '🎖️' },
      { label: '全域地宫秘境探索', path: '/vble/dungeons', icon: '🏰' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-story-timeline-convergence-2026-10-29',
    version: 'v2.2.294',
    date: '2026-10-29',
    title: '全域平行世界线因果坍缩、量子抉择分歧与时空收束工坊重磅实装',
    category: 'system',
    categoryName: '世界线收束',
    icon: '🌀',
    tagType: 'success',
    description: '全面重构升级 StoryView 史诗编年史门户：顶部标章升级为 VBLE Story, Timelines & Causality Convergence Studio v2.2.294，新增平行世界线收束工坊快捷直达；专区重磅实装【全域平行世界线因果坍缩、量子抉择分歧与时空收束工坊】（Parallel Timelines & Causality Convergence Studio）；覆盖四大平行世界线分支（α 纯白光之创生线、β 混沌暗影虚空线、γ 始源双界融合平衡线、δ 快子逆流神化崩塌线）；实现因果干涉熵值 (0.10~5.00 S/k)、世界线收束吸引子半径 (50~1000 Mpc)、量子抉择相干度 (10%~100%) 与超时间轴回溯深度 (1~10 纪元) 连续微调；支持霍金时序防环护盾（严禁封闭类时曲线 CTC，彻底消除祖父悖论死锁）、世界线观测者锚定仪（主观意志锁定量子波态坍缩，防止世界线震荡漂移）与量子纠缠因果断路器（因果反冲超载瞬间熔断异界扰动，保全主干线）；实时解算时空世界线稳定性 (高达 99.9%)、悖论排斥势垒 (突破 480,000+ J)、收束吸引力强度 (高达 40.0+ G) 与世界线认证位阶 (高达 Ω-0 始源超维创世)；实装五阶段世界线收束仿真推演终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 parallel_timeline_causality_engine.gd、quantum_decision_branch_pruner.gd 与 attractor_convergence_controller.gd。',
    highlights: [
      '四大平行世界线分支：纯白圣光创世、深渊暗影执掌、始源两仪归一与快子超维升格全谱系',
      '四维连续因果参数：因果干涉熵、吸引子半径、量子相干度与时间轴回溯深度全域微调',
      '霍金时序防环护盾：杜绝封闭类时曲线 (CTC)，彻底排除因果闭环与祖父悖论逻辑死锁',
      '世界线观测者锚定仪：主观意志锁相波函数坍缩，防止多维平行分支无序震荡漂移',
      '量子纠缠因果断路器：瞬时熔断异界因果反冲载荷，保全主宇宙时间轴绝对稳固存续',
      'Godot 4.6 LTS 3 Tab 源码展台：新增因果动力学引擎、量子抉择剪枝器与吸引子收束控制器'
    ],
    relatedLinks: [
      { label: '史诗编年史与世界线收束', path: '/vble/story', icon: '🌀' },
      { label: '全域风土与场景矩阵', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-items-relic-reforge-2026-10-29',
    version: 'v2.2.293',
    date: '2026-10-29',
    title: '全域太古神兵碎片重铸、遗迹远古炼金合成与黑市兑换工坊重磅实装',
    category: 'equipment',
    categoryName: '太古重铸',
    icon: '🔮',
    tagType: 'success',
    description: '全面重构升级 ItemsView 道具与法系图鉴门户：顶部标章升级为 VBLE Items, Ancient Relic Reforging & Transmutation Matrix v2.2.293，新增太古重铸与黑市工坊快捷直达；专区重磅实装【全域太古神兵碎片重铸、遗迹远古炼金合成与黑市兑换工坊】（Ancient Relic Shard Reforging & Transmutation Studio）；覆盖四大太古重铸与黑市流派（太古神兵残简熔铸、遗迹远古炼金升华、虚空黑市期货对冲、时空灵魂共鸣淬火）；实现神兵碎片投入量 (1~50 片)、遗迹以太通量纯度 (10%~100%)、远古高炉淬火温度 (800~3600 ℃) 与黑市以太折现汇率 (1.0~5.0x) 连续微调；支持以太残渣无损回收阀（重铸失败返还 85% 核心以太残渣，防碎裂破产）、极品炼金纯度锁相环（锁定属性随机波动下限，保底 90% 极品属性）与虚空黑市隐匿披风（跨维度关税免除 100%，暴击套利几率 +25%）；实时解算神兵重铸综合战力 (突破 45,000+ CP)、炼金升华期望产出 (突破 3.8+ 倍率)、黑市折现套利期望 (突破 600,000+ Gil) 与淬火重铸综合成功率；实装五阶段太古重铸仿真推演终端与离线方案防伪证书 SHA-256 导出；源码展台升级 3 Tab，新增 ancient_relic_shard_reforge_engine.gd、ruin_alchemy_transmutation_pipeline.gd 与 black_market_void_arbitrage_broker.gd。',
    highlights: [
      '四大太古重铸流派：神兵残简熔铸、遗迹炼金升华、黑市期货套利与灵魂共鸣淬火全谱系',
      '四维连续炼金参数：碎片投入量、以太通量纯度、高炉淬火温度与黑市折现汇率连续微调',
      '以太残渣无损回收阀：重铸淬火失败全额返还 85% 核心以太残渣，彻底防范碎裂破产',
      '极品炼金纯度锁相环：锁定生成物随机波动下限，保底产出 90% 以上极品词缀数值',
      '虚空黑市隐匿披风：规避位面执法官关税侦测，实现 100% 免税折现并提升暴击套利率',
      'Godot 4.6 LTS 3 Tab 源码展台：新增太古神兵重铸引擎、远古炼金升华管线与黑市经纪系统'
    ],
    relatedLinks: [
      { label: '道具法系与太古重铸', path: '/vble/items', icon: '🔮' },
      { label: '神兵多角色配装', path: '/vble/armory', icon: '⚔️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-characters-soul-link-2026-10-29',
    version: 'v2.2.292',
    date: '2026-10-29',
    title: '全域光暗双队灵魂共鸣羁绊、阵营合体技与神威协同工坊重磅实装',
    category: 'npc',
    categoryName: '光暗羁绊',
    icon: '👥',
    tagType: 'success',
    description: '全面重构升级 CharactersView 角色档案门户：顶部标章升级为 VBLE Characters Roster & Soul Link Synergy Studio v2.2.292，新增光暗双队灵魂共鸣工坊快捷直达；专区重磅实装【全域光暗双队灵魂共鸣羁绊、阵营合体技与神威协同工坊】（Soul Link Bond & Dual-Faction Synergy Studio）；覆盖四大灵魂共鸣羁绊流派（光芒与暗夜双极共鸣、虚空与以太时空裂隙、纯白神圣极光庇佑、混沌暗影无限爆发）；实现灵魂羁绊同步深度 (10%~100%)、光暗能量失衡容限 (5%~50%)、神威协同合体技槽位 (1~6 槽) 与奥义合击暴击倍率 (1.5~5.0x) 连续微调；支持灵魂锁相防暴走过载阀（能量失衡超限时触发柔性泄流，羁绊共鸣度 +15%）、合体绝技瞬发充能加速（合体技以太消耗 -30% 且起手无前摇）与超越光暗全域双核觉醒（光暗双队全员突破 99999 伤害上限）；实时解算双队灵魂协同综合战力 (突破 45,000+ CP)、阵营合体技爆发期望伤害 (突破 250,000+ DMG)、灵魂共鸣同步率与阵营羁绊认证位阶 (高达 EX 极境)；实装五阶段光暗灵魂共鸣推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 soul_link_bond_synergy_matrix.gd、dual_faction_combo_executor.gd 与 aether_resonance_overdrive_guard.gd。',
    highlights: [
      '四大灵魂共鸣羁绊：双极阴阳流转、时空以太裂隙、纯白极光神盾与混沌暗影终焉裁决',
      '四维连续羁绊参数：灵魂同步深度、能量失衡容限、合体技槽位与合击暴击倍率全域微调',
      '灵魂锁相防暴走阀：自动平衡光暗极性倾轧，杜绝暴走反噬，稳健提升羁绊共鸣率',
      '合体绝技瞬发加速：以太槽消耗降低 30%，光暗双人合体技实现 0 帧瞬间触发',
      '超越光暗双核觉醒：突破传统 99999 伤害上限屏障，全员开启超绝真伤贯穿模式',
      'Godot 4.6 LTS 3 Tab 源码展台：新增灵魂共鸣矩阵、合体技执行器与过载泄流守护控制器'
    ],
    relatedLinks: [
      { label: '角色档案与技能树', path: '/vble/characters', icon: '👥' },
      { label: '多角色配装与神兵', path: '/vble/armory', icon: '⚔️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-celestial-dark-energy-2026-10-29',
    version: 'v2.2.291',
    date: '2026-10-29',
    title: '全域星系暗能量膨胀、快子视界破裂与超弦宇宙共鸣工坊重磅实装',
    category: 'maps',
    categoryName: '虚空星体',
    icon: '🪐',
    tagType: 'success',
    description: '全面重构升级 CelestialView 虚空天体门户：顶部标章升级为 VBLE Void & Dark Energy Expansion Matrix v2.2.291，新增暗能量膨胀工坊快捷直达；专区重磅实装【全域星系暗能量膨胀、快子视界破裂与超弦宇宙共鸣工坊】（Dark Energy Expansion & Tachyon Horizon Studio）；覆盖四大宇宙学演化本征相（暗能量暴胀相、快子超光速视界破裂相、超弦多维共振相、亚稳态伪真空衰变相）；实现宇宙学常数 Λ 相对密度 (0.10~5.00 Λ)、快子标量场势能 (100~999 GeV)、超弦紧致化空间维数 (4~11 维) 与假真空泡形核衰变速率 (0.01~1.00 Γ) 连续微调；支持霍金时序因果律保护场（封闭类时曲线 CTC 防御，彻底消除逻辑死锁）、希格斯亚稳态真空锁相屏障（阻止真真空灾难穿隧，相变安全度 +20%）与卡拉比-丘流形超对称稳定器（锁定 6 维紧致几何拓扑半径）；实时解算全域空间度规膨胀速率 (突破 300+ km/s/Mpc)、快子负能量流密度 (突破 10,000+ J/m³)、量子真空相变安全度 (高达 99.9%) 与因果律时序防死锁状态；实装五阶段星系暗能量膨胀推演终端与离线方案书 SHA-256 证书导出；源码展台升级 4 Tab，新增 dark_energy_tachyon_horizon.gd 核心 RefCounted 实机引擎。',
    highlights: [
      '四大宇宙学演化相：暗能量暴胀平坦化、快子超光速负能量流、11 维超弦共振与亚稳态伪真空衰变',
      '四维连续宇宙度规参数：宇宙常数密度、快子场势能、超弦紧致维数与真空衰变速率全域适配',
      '霍金时序因果保护场：严密防御封闭类时曲线 (CTC)，高并发负质量状态下杜绝因果死锁',
      '希格斯真空锁相屏障：抵御量子穿隧灾难相变，量子真空安全度高达 99.9%',
      '卡拉比-丘超对称稳定：11 维 M 理论膜世界超弦微振动锁定，六维属性全要素重构跃迁',
      'Godot 4.6 LTS 4 Tab 源码展台：新增星系暗能量膨胀与快子视界破裂引擎'
    ],
    relatedLinks: [
      { label: '虚空天体引力矩阵', path: '/vble/celestial', icon: '🪐' },
      { label: '大地图与世界区域', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-armory-rune-reforge-2026-10-29',
    version: 'v2.2.290',
    date: '2026-10-29',
    title: '太古全域神兵附魔符文锻造与词缀洗练工坊重磅实装',
    category: 'equipment',
    categoryName: '神兵附魔',
    icon: '🔮',
    tagType: 'success',
    description: '全面重构升级 ArmorySimulatorView 全员配装门户：顶部标章升级为 VBLE Armory Multi-Hero Loadout & Rune Reforge Studio v2.2.290，新增太古符文锻造工坊快捷直达；专区重磅实装【太古全域神兵附魔符文锻造、词缀洗练与太古共鸣升阶工坊】（Ancient Rune Enchantment & Affix Reforging Studio）；覆盖四大太古神兵附魔流派（烈阳核爆烈焰符文、冰河永冻守护符文、风暴疾电神速符文、虚空湮灭死星符印）；实现神兵符文淬炼阶数 (+1~+15 阶)、词缀共鸣相干度 (50%~200%)、以太淬火纯净度 (10%~100%) 与多角色谐波同步率 (1.0~4.0x) 连续微调；支持防爆锻造永固护身符（冲击高阶淬炼失败零碎裂降阶风险，成功率 +15%）、极品神圣词缀完美锁定（锁定暴击等关键顶尖词缀）与太古极境双词缀解禁（主手神兵允许激活双神圣特权）；实时解算符文附加攻击力 (突破 1,500+ ATK)、暴击破限终极倍率 (+150%~+350%)、次阶淬炼成功概率与神兵符文认证位阶 (高达 EX 极境)；实装五阶段神兵符文锻造推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 ancient_relic_rune_enchantment_engine.gd、affix_reforge_probability_matrix.gd 与 resonance_harmonics_controller.gd。',
    highlights: [
      '四大太古神兵附魔流派：烈阳核爆真炎灼烧、冰河永冻极寒反噬、风暴疾电无视防御与虚空死星破限 99999',
      '四维连续附魔淬炼参数：符文阶数、词缀相干度、以太淬火纯度与多角色谐波同步率全域适配',
      '防爆锻造永固护身符：零碎裂零掉阶安全保障，次阶淬炼成功概率大幅提升',
      '极品词缀锁定洗练：锁定核心峰值伤害词缀，定向优化次级词缀实现完美毕业',
      '太古极境双词缀解禁：突破传统单武器特权限制，主手神兵可同时激活两大神圣词缀',
      'Godot 4.6 LTS 3 Tab 源码展台：新增太古神兵附魔解算器、词缀概率洗练矩阵与谐波控制器'
    ],
    relatedLinks: [
      { label: '神兵矩阵与多角色配装', path: '/vble/armory', icon: '⚔️' },
      { label: '神兵武器图鉴', path: '/vble/equipment', icon: '🛡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vehicles-orbital-warp-2026-10-29',
    version: 'v2.2.289',
    date: '2026-10-29',
    title: '全域星海轨道跃迁、亚光速重力弹弓与虚空引力逃逸工坊重磅实装',
    category: 'system',
    categoryName: '载具星轨',
    icon: '🌌',
    tagType: 'success',
    description: '全面重构升级 VehiclesView 多维载具探索门户：顶部标章升级为 VBLE Exploration Vehicles & Orbital Warp Matrix v2.2.289，新增星轨重力弹弓工坊快捷直达；专区重磅实装【全域星海轨道跃迁、亚光速重力弹弓与虚空黑洞引力逃逸工坊】（Orbital Slingshot & Gravity Escape Studio）；覆盖四大星海轨道机动姿态（近拱点重力弹弓机动、拉格朗日 L1 平衡点驻泊、空心奇点视界规避回环、快子超光速相位跃迁）；实现近拱点轨道高度 (200~50,000 km)、天体引力井常数 (0.5~10.0 G)、重力弹弓加速乘数 (1.0~5.0x) 与相对论进动角偏移 (0~90°) 连续微调；支持潮汐力结构撕裂阻尼器（抵御强引力对月之巨鲸龙骨应力，-35% 应变）、视界逃逸奇点护盾（吸收黑洞强引力红移能量）与暗物质微扰推进注入（弹弓出射末速度额外暴增 +40%）；实时解算双曲出射轨道末速度 (突破 60+ km/s)、引力势能转化动能 (突破 10,000+ GJ)、龙骨潮汐应变率与逃逸弹道综合安全度 (高达 99.9%)；实装五阶段星轨弹弓推演终端与离线方案书 SHA-256 证书导出；源码展台升级 5 Tab，新增 orbital_gravity_slingshot_engine.gd 核心 RefCounted 实机引擎。',
    highlights: [
      '四大星海轨道机动：近拱点无动力加速+120%、拉格朗日零能耗驻泊、奇点吸积盘规避与快子超光速相位跳跃',
      '四维连续天体轨道参数：近拱点高度、引力井常数、弹弓加速乘数与相对论进动角全域适配',
      '潮汐撕裂应力阻尼：有效防御超强引力井对月之巨鲸与飞空艇龙骨的物理剪切破坏',
      '视界逃逸奇点护盾：外缘锚定黑洞吸积盘，弹道安全度高达 99.9%，杜绝坠入引力奇点',
      '暗物质动力极限喷射：近拱点注入暗物质，出射逃逸速度实现 60+ km/s 极限跨星系航行',
      'Godot 4.6 LTS 5 Tab 源码展台：新增星海轨道跃迁与引力弹弓导航解算器'
    ],
    relatedLinks: [
      { label: '多维载具探索矩阵', path: '/vble/vehicles', icon: '🛸' },
      { label: '大地图与世界区域', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-systems-multithread-sandbox-2026-10-29',
    version: 'v2.2.288',
    date: '2026-10-29',
    title: '全域底层引擎拓扑、零拷贝跨线程调度与内存沙盒工坊重磅实装',
    category: 'system',
    categoryName: '引擎架构',
    icon: '⚙️',
    tagType: 'success',
    description: '全面重构升级 SystemsView 底层工程架构门户：顶部标章升级为 VBLE Core Systems & Zero-Copy Multithreading Studio v2.2.288，新增零拷贝跨线程与内存沙盒工坊快捷直达；专区重磅实装【全域底层引擎拓扑、零拷贝跨线程调度与内存防泄漏沙盒工坊】（Zero-Copy Multithreading & Memory Guard Studio）；覆盖四大引擎并发调度拓扑模式（WorkerThreadPool 无锁任务窃取池、RingBuffer 共享内存零拷贝管道、WeakRef 弱引用生命周期守卫、Fiber 纤程微线程协程驱动）；实现并发工作核心数 (2~32 核心)、共享环形内存容量 (16~512 MB)、逻辑主帧预算微秒上限 (4000~16666 μs) 与孤儿垃圾回收周期 (1~30 秒) 连续微调；支持死锁与竞态主动抢占侦测（监控互斥锁有向依赖环路并自动解约）、内存泄漏哨兵探测器（实时扫描未释放 RefCounted 与孤儿 Node）与物理/渲染高优先抢占队列（吞吐量提升 +25% 并压低帧时抖动）；实时解算全域任务并发吞吐量 (突破 1,000,000+ ops/s)、主帧时间抖动均方根 (压至 0.05ms)、内存有效利用率 (高达 99.8%) 与并发调度健康度；实装五阶段跨线程调度推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 zero_copy_ring_buffer_pipe.gd、engine_concurrency_worker_pool.gd 与 memory_leak_sanitizer_guard.gd。',
    highlights: [
      '四大引擎并发调度拓扑：任务窃取池吞吐+70%、环形缓冲区零拷贝、弱引用生命周期守卫与万级实体纤程驱动',
      '四维连续跨线程拓扑参数：并发线程核数、共享环形内存深度、帧预算微秒标界与 GC 回收周期全域适配',
      '死锁有向环路抢占监控：实时追踪多线程资源死锁图，高并发状态下杜绝线程锁死冻结',
      '内存泄漏哨兵自动拦截：WeakRef 跟踪孤儿 Node 节点树，内存空间有效利用率高达 99.8%',
      '物理渲染高优先抢占：零锁步保障 ATB 与画面时钟，帧时抖动降低至 0.05ms 极限微秒级',
      'Godot 4.6 LTS 3 Tab 源码展台：新增零拷贝环形管道、并发任务窃取池与内存泄漏哨兵引擎'
    ],
    relatedLinks: [
      { label: '系统与底层工程架构', path: '/vble/systems', icon: '⚙️' },
      { label: '客户端发布大厅', path: '/vble/download', icon: '📥' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-download-delta-pipeline-2026-10-29',
    version: 'v2.2.287',
    date: '2026-10-29',
    title: '多端引擎构建流水线、离线离散增量补丁工坊重磅实装',
    category: 'system',
    categoryName: '构建流水线',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 DownloadView 客户端发布大厅：顶部标章升级为 v2.2.287 稳定发行版，新增离散增量补丁工坊快捷直达与专属 Tab；专区重磅实装【多端引擎构建流水线、离线离散补丁分发与跨平台迁移工坊】（Multi-Platform Engine Pipeline & Delta Patch Studio）；覆盖四大构建目标平台管线（Windows x64 Vulkan/D3D12、macOS Apple Silicon Metal 3、Linux / Steam Deck Proton、WebAssembly & PWA 离线端）；实现差量切片尺寸 (64~4096 KB)、Zstandard 极限压缩等级 (Lv.1~22)、分发带宽限速 (10~200 MB/s) 与 Merkle 树哈希校验深度 (2~8 层) 连续微调；支持零停机着色器与资源内存热覆写（免重启客户端即刻动态置换 PCK 与 GLSL 着色器字节码）、跨平台云存档二进制无损对齐（消除大小端乱码）与局域网 P2P 差量做种共享（流量节省 85%）；实时解算预测差量补丁包体积 (1.24GB 压制至数十 MB)、差量体积节约率 (高达 98.5%)、补丁应用理论耗时与 Merkle 防篡改可信度；实装五阶段离散差量合成流水线终端与离线方案书 SHA-256 证书导出；源码展台新增 delta_patch_hot_swap_pipeline.gd 核心 RefCounted 实机引擎。',
    highlights: [
      '四大多端构建管线：Windows Vulkan 2.1ms、macOS Metal3 能效+60%、Steam Deck 8W 功耗与 Wasm 秒级拉起',
      '四维连续差量精算参数：切片块大小、Zstd 极限压制等级、分发带宽与 Merkle 树深度全域适配',
      '零停机内存热覆写：游戏运行期间动态加载 PCK 补丁包，免除玩家重新冷启动客户端等待',
      '跨平台存档无损对齐：自动完成 Little-Endian 与 Big-Endian 二进制字节序与文件路径转换',
      '离散差量极限压榨：基准 1.24 GB 安装包经 bsdiff 差量后生成仅数十 MB 增量包，节约率高达 98%+',
      'Godot 4.6 LTS 源码展台：新增多端引擎离线离散增量补丁热覆写引擎'
    ],
    relatedLinks: [
      { label: '客户端发布大厅', path: '/vble/download', icon: '📥' },
      { label: '系统与引擎矩阵', path: '/vble/systems', icon: '⚙️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-teachings-mentor-trial-2026-10-29',
    version: 'v2.2.286',
    date: '2026-10-29',
    title: '太古导师试炼、青魔法基因烙印与技能导师传授工坊重磅实装',
    category: 'system',
    categoryName: '导师传授',
    icon: '🎓',
    tagType: 'success',
    description: '全面重构升级 TeachingsView 秘传绝技研习院：顶部标章升级为 VBLE Teachings & Ancient Mentor Trial Matrix v2.2.286，新增太古导师试炼工坊快捷直达与专属 Tab；专区重磅实装【太古导师试炼、青魔法基因烙印与技能导师传授工坊】（Ancient Mentor Trial & Gene Imprinting Studio）；覆盖四大太古导师宗师门派（米西迪亚大导师·吉多、飞龙之峰忍道首领·半藏、幻兽森林古隐士·沃鲁斯、巴隆圣骑士团长·塞西尔）；实现导师心境契合度 (10%~100%)、试炼秘境位阶难度 (1~10 阶)、基因烙印传承槽位 (1~8 槽) 与太古觉醒共鸣率 (50%~200%) 连续微调；支持青魔法免受击强制基因烙印（免去实战挨打领悟门槛，奥义伤害 +25%）、导师极限突破庇护光环（全额免疫致死反噬重创，通关胜率 +25%）与奥义心法血契（解禁全职业装备限制，战力跃迁 +30%）；实时解算宗师传授心法战力、传承奥义伤害增幅 (+20%~+100%)、试炼极限通关胜率 (15%~99%) 与心法宗师认证位阶；实装五阶段导师试炼推演终端与离线方案书 SHA-256 证书导出；源码展台新增 mentor_trial_inheritance_system.gd 核心 RefCounted 实机引擎。',
    highlights: [
      '四大太古导师门派：吉多魔法减耗 30%、半藏影分身二连击、沃鲁斯青魔威能 +50% 与塞西尔圣盾转移',
      '四维连续传授拓扑参数：心境契合度、秘境难度阶数、传承槽位数与觉醒共鸣率动态适配',
      '强制基因烙印许可：解除青魔传统受击领悟门槛，导师以太直接将魔物基因烙印入灵魂',
      '导师极限庇护光环：试炼秘境内杜绝反噬暴毙，通关通过概率大幅跃升保底',
      '奥义心法血契破限：破除职业秘传限制，综合传授战力指数级跃迁至诸神极意位阶',
      'Godot 4.6 LTS 源码展台：新增太古导师试炼与青魔法基因烙印传授引擎'
    ],
    relatedLinks: [
      { label: '秘传绝技研习院', path: '/vble/teachings', icon: '✨' },
      { label: '职业全典', path: '/vble/jobs', icon: '⚔️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-economy-aether-finance-2026-10-29',
    version: 'v2.2.285',
    date: '2026-10-29',
    title: '全域以太金融汇率、跨界黑市期货结算与反通胀对冲工坊重磅实装',
    category: 'system',
    categoryName: '以太金融',
    icon: '📈',
    tagType: 'success',
    description: '全面重构升级 EconomyView 宏观经济与黑市门户：顶部标章升级为 VBLE Macro Economy, Futures & Exchange Matrix v2.2.285，新增以太金融工坊快捷直达；专区重磅实装【全域以太金融汇率、跨界黑市期货结算与反通胀对冲工坊】（Aether Macro-Finance & Futures Studio）；覆盖四大以太金融衍生模式（原初以太金本位刚性兑付、虚空跨次元期货掉期、默克尔流动性 AMM 做市池、陆行鸟物价对冲基金）；实现以太金基础汇率 (100~5000 Gil/Ether)、宏观物价通胀指数 (0.50~4.00x)、跨界期货杠杆倍数 (1.0~10.0x) 与做市流动性池总深度 (100k~5000k Gil) 连续微调；支持单日汇率波动率熔断机制（阈值 20% 强制平抑价差）、负利率储蓄抗性结界（保底 +2.5% 年化）与跨界套利关税全额返还（手续费返还 +70%）；实时解算以太公允净值、期货预期年化收益、避险对冲效率 (75%~99%) 与风险溢价利差；实装五阶段金融对冲推演终端与离线方案书 SHA-256 证书导出；源码展台扩充 3 组新引擎，新增 aether_macro_finance_engine.gd、spacetime_futures_settlement.gd 与 anti_inflation_liquidity_amm.gd。',
    highlights: [
      '四大以太金融衍生模式：金本位刚性兑付、跨界期货掉期高杠杆、AMM 恒定乘积池与陆行鸟物价对冲',
      '四维连续宏观金融参数：以太基础汇率、通胀指数、期货多空杠杆与做市流动性深度全域适配',
      '波动率单日熔断保护：汇率日波动超 20% 触发熔断保护，彻底平抑恶性穿仓风险',
      '负利率储蓄抗性结界：滞胀环境抵御本金缩水，自动激活 +2.5% 保底安全利率',
      '反通胀避险对冲效率：根据做市池深度与负利率结界动态精算，抗通胀韧性高达 99%',
      'Godot 4.6 LTS 6 Tab 展台：新增以太宏观金融解算器、时空期货结算引擎与恒定乘积 AMM 引擎'
    ],
    relatedLinks: [
      { label: '宏观经济与黑市拍卖', path: '/vble/economy', icon: '⚗️' },
      { label: '道具图鉴与调合配方', path: '/vble/items', icon: '🧪' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-attributes-quantum-tensor-2026-10-29',
    version: 'v2.2.284',
    date: '2026-10-29',
    title: '量子属性张量与多维数值跃迁工坊重磅实装',
    category: 'system',
    categoryName: '量子张量',
    icon: '🌌',
    tagType: 'success',
    description: '全面重构升级 AttributesView 属性与成长门户：顶部标章升级为 VBLE Stat Calculators & Growth Matrix v2.2.284，新增量子张量跃迁工坊快捷直达；专区重磅实装【量子属性张量与多维数值跃迁工坊】（Quantum Tensor & Dilation Studio）；覆盖四大超维量子本征态（量子叠加态、负熵坍缩态、相对论时滞态、以太奇点态）；实现希尔伯特量子能阶/维数 (1~16 维)、时空张量曲率因子 (0.10~5.00 G)、特征本征能级 (100~999 MeV) 与虚数属性投影比率 (50%~250%) 连续微调；支持泡利不相容态破缺（允许同类六维属性堆叠解除上限并二次幂跃迁）、波函数坍缩锚定（锁定全域峰值期望，暴击破限伤害恒定增幅 +50%）与普朗克真伤量子护盾（格挡单次超额真实伤害并强化稳态率 +25%）；实时解算诸神超维量子战力 (突破 2,000,000+ CP)、本征极限破限伤害 (突破 500,000+ HP)、相对论光速敏捷 (突破 900+ AGI) 与张量矩阵稳态率；实装五阶段量子张量推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 quantum_stat_tensor_evaluator.gd、eigen_damage_matrix_resolver.gd 与 planck_imaginary_stat_controller.gd。',
    highlights: [
      '四大超维量子本征态：量子叠加双相穿透、负熵坍缩破甲湮灭、相对论光速时滞闪避与以太奇点全维掌控',
      '四维连续量子拓扑参数：希尔伯特能阶、张量曲率因子、特征本征能级与虚数投影比率动态适配',
      '泡利不相容态破缺：解除六维词条传统堆叠上限，综合量子战力指数级跃迁突破 200 万 CP',
      '波函数坍缩锚定：锁定全域峰值期望概率波峰，本征爆发极限伤害突破 500,000+ 峰值',
      '普朗克量子护盾：高维负熵能量膜吸收致死真伤，曲率抗坍塌稳态率大幅强化',
      'Godot 4.6 LTS 3 Tab 展台：包含量子属性张量解算器、本征伤害解析器与普朗克虚数控制器'
    ],
    relatedLinks: [
      { label: '角色与怪物属性器', path: '/vble/attributes', icon: '📊' },
      { label: '全域 GM 属性修改器', path: '/vble/modifier', icon: '🛠️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boss-void-execution-2026-10-29',
    version: 'v2.2.283',
    date: '2026-10-29',
    title: '终焉深渊虚空首领狂暴破盾与破限处决工坊重磅实装',
    category: 'npc',
    categoryName: '首领处决',
    icon: '⚔️',
    tagType: 'success',
    description: '全面重构升级 BossTacticsView 首领攻坚门户：顶部标章升级为 VBLE Boss & Raid Tactics Matrix v2.2.283，新增虚空破限处决工坊快捷直达；专区重磅实装【终焉深渊虚空首领狂暴破盾与破限处决工坊】（Void Superboss Enrage Shield & Limit Break Execution Studio）；覆盖四大深渊首领破限处决战姿（封印神龙·潮汐核爆处决姿、遗迹欧米茄·波动炮过载处决姿、新埃克斯迪斯·虚无吞噬破灭姿、太古厄诺·原初无序审判姿）；实现首领绝对狂暴护盾值 (50k~500k HP)、狂暴灭团倒计时 (10~120 秒)、弱点暴露击破易伤 (100%~400%) 与处决共鸣能量池 (100~999 EP) 连续微调；支持绝对破限伤害处决解禁（单击突破 99,999 天花板至 500,000）、虚空反击死斗规避光环（彻底免疫首领濒死自爆灭团技）与全队双倍战利品掠夺（双倍获取绝品太古神兵）；实时解算处决爆发理论总伤害 (突破 450,000+ HP)、最少破盾动作数与狂暴前极限击杀率；实装五阶段首领破盾处决演练终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 void_boss_execution_resolver.gd、boss_stagger_stasis_engine.gd 与 counter_suicide_ward_controller.gd。',
    highlights: [
      '四大深渊首领处决战姿：神龙潮汐水吸、欧米茄雷牙熔盾、新埃克斯迪斯四部收束与厄诺圣器共鸣',
      '四维连续狂暴物理动力学：护盾值、狂暴计时、击破易伤与处决能量全域动态适配',
      '绝对破限处决解禁：解除传统 99,999 限制，破限处决伤害爆发直冲 450,000+ 峰值',
      '濒死自爆彻底免疫：虚空反击规避光环生效，杜绝首领 0HP 时触发亡语自爆灭团',
      '离线认证方案书导出：自动生成附带 SHA-256 专属处决指纹的方案书并同步至剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：包含狂暴破盾解算器、弱点硬直时钟引擎与反噬免疫控制器'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '👹' },
      { label: '魔物与首领大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-jobs-hyper-mastery-2026-10-29',
    version: 'v2.2.282',
    date: '2026-10-29',
    title: '太古职业潜能觉醒与极限命座星图工坊重磅实装',
    category: 'system',
    categoryName: '职业命座',
    icon: '✨',
    tagType: 'success',
    description: '全面重构升级 JobsView 职业全典门户：顶部标章升级为 VBLE Job Mastery & Secret Arts Matrix v2.2.282，新增模式切换第 6 页【太古职业潜能觉醒与极限命座星图工坊】（Job Hyper-Mastery & Constellation Studio）；覆盖四大极限命座星图流派（圣剑神圣守卫命座、秘术大魔导命座、幽影暗杀猎手命座、贤者天体共鸣命座）；实现命座星核共鸣能级 (100~999 AU)、职业潜能过载倍率 (1.0~4.0x)、星环节点解锁数 (1~12 节点) 与以太属性转化率 (50%~200%) 连续微调；支持宿命之锁破限解除（突破 255 单项属性天花板至 999 极限）、双持武器双手互搏（+1.0x 最终战技倍率）与星图超载反噬防护盾（免除 10% 自损伤害）；实时解算觉醒终极基础属性总和 (突破 2,500+ 点)、命座战技最终倍率 (突破 5.0x+)、战技极速冷却缩减 (-75% CDR) 与星图综合评阶；实装五阶段命座觉醒推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 job_hyper_mastery_matrix.gd、job_constellation_skill_tree.gd 与 dual_wield_damage_resolver.gd。',
    highlights: [
      '四大极限命座星图：圣剑减伤45%、大魔导双相减耗、暗杀必定暴击偷窃与贤者天体无敌复活',
      '四维连续命座动力学：星能能级、潜能过载倍率、星环节点数与属性转化率全域动态适配',
      '宿命之锁破限解禁：解除传统 255 属性上限，职业觉醒全属性综合突破 2,500+ 极境',
      '双手互搏双刃击发：任意职业允许单手驾驭巨兵神兵，战技最终倍率突破 5.0x 峰值',
      '离线认证方案书导出：自动生成附带 SHA-256 专属星图指纹的方案书并同步至剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：包含命座觉醒解算器、技能树状态机与双手互搏伤害引擎'
    ],
    relatedLinks: [
      { label: '职业全典与转职树', path: '/vble/jobs', icon: '💼' },
      { label: '神兵神装锻造矩阵', path: '/vble/equipment', icon: '🗡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-monsters-gene-studio-2026-10-29',
    version: 'v2.2.281',
    date: '2026-10-29',
    title: '太古魔物生态抗性图谱与弱点基因逆向工程工坊重磅实装',
    category: 'npc',
    categoryName: '魔物基因',
    icon: '🧬',
    tagType: 'success',
    description: '全面重构升级 MonstersView 魔物大图鉴门户：顶部标章升级为 VBLE Bestiary & Ecological Evolution Matrix v2.2.281，新增魔物抗性图谱与基因工坊快捷直达；专区重磅实装【太古魔物生态抗性图谱与弱点基因逆向工程工坊】（Ancient Monster Resistance Spectrum & Vulnerability Gene Reverse Engineering Studio）；覆盖四大基因原型谱系（太古异形古龙种、虚空深渊异形怪、机械魔导巨兵种、不死冥界幽冥种）；实现基因畸变纯度 (50%~100%)、元素抗性硬化度 (10%~90%)、突变活性代谢率 (1.0~5.0x) 与逆向弱点暴露熵 (1.0~10.0) 连续微调；支持逆向基因靶向锁定（100% 弱点暴击）、细胞自愈再生抑制剂（彻底阻断 Boss 每回合隐秘自愈回血）与虚空变异基因解序器（+35% 稀有特异基因材料掉落）；实时解算弱点穿透增伤倍率 (突破 4.5x+)、残留有效防御硬度、弱点打击破防时限与材料掉落率；实装五阶段基因逆向推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 monster_gene_reverse_engineering.gd、monster_taxonomic_affinity_engine.gd 与 cellular_regen_inhibition_controller.gd。',
    highlights: [
      '四大基因原型谱系：古龙种龙鳞硬化、虚空异形物理免疫、魔导机兵全异常免疫与幽冥种属性吸收',
      '四维连续分子动力学：基因纯度、抗性硬化度、代谢率与弱点暴露熵全域动态适配',
      '细胞再生彻底阻断：激活自愈再生抑制剂，杜绝强力首领每回合 5% 隐秘再生回血',
      '靶向弱点暴击锁定：分子级逆向工程精准索敌，弱点穿透增伤突破 4.5x 爆裂峰值',
      '离线认证方案书导出：自动生成附带 SHA-256 专属基因图谱指纹的方案书并同步至剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：包含基因逆向解算器、种族抗性状态机与再生抑制控制器'
    ],
    relatedLinks: [
      { label: '魔物与首领大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '🐲' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-tactics-overdrive-2026-10-29',
    version: 'v2.2.280',
    date: '2026-10-29',
    title: '全域 ATB 时钟频率过载与四相连续魔连携矩阵工坊重磅实装',
    category: 'system',
    categoryName: '战术时钟',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 BattleTacticsView 战斗法则全鉴门户：顶部标章升级为 VBLE Battle Tactics & ATB Matrix v2.2.280，新增四相连续魔连携工坊快捷直达；专区重磅实装【全域 ATB 时钟频率过载与四相连续魔连携矩阵工坊】（ATB Clock Overdrive & Quad-Elemental Dualcast Synergy Studio）；覆盖四相连续魔与时钟过载战姿（迅疾时钟倍频战姿、四重属性连续魔共鸣、极限破限刹那插队、绝对时空停滞领域）；实现 ATB 时钟倍频 (1.0~5.0x)、连续魔共鸣阶数 (2~8 阶)、插队判定敏感度 (10~100 ms) 与属性共振过载比 (50%~200%) 连续微调；支持零咏唱极速击发许可、伤害上限突破许可（解除 99,999 伤害天花板，单轮爆发直冲 380,000+ HP）与敌方反制吸收护盾（受击 30% 转化为 ATB 充能）；实时解算理论连击总伤害、满槽充能耗时、首领打断判定成功率与秒伤增幅比；实装五阶段时钟过载推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 atb_overdrive_engine.gd、quad_dualcast_synergy_resolver.gd 与 chrono_stasis_field_controller.gd。',
    highlights: [
      '四相时钟倍频战姿：迅疾倍频超充、四相属性共鸣、极限破限刹那插队与时空停滞领域',
      '四维连续时序动力学：时钟倍频、连续魔阶数、插队敏感度与属性共振比全域动态调节',
      '伤害上限突破许可：打破 99,999 限制，多阶连续魔连珠爆发突破 380,000+ 巨额真伤',
      '微秒级插队仲裁推演：毫秒级响应首领绝杀读条窗口，零前摇达成 99.5% 强力打断',
      '离线认证方案书导出：自动生成附带 SHA-256 专属时钟指纹的方案书并同步至剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：包含时钟倍频引擎、四相连续魔解算器与时空停滞控制机'
    ],
    relatedLinks: [
      { label: '战斗法则与时序', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '🐲' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dungeons-dimension-rift-2026-10-29',
    version: 'v2.2.279',
    date: '2026-10-29',
    title: '全域多维深渊裂隙迷宫地牢拓扑推演与重力坍缩逃逸工坊重磅实装',
    category: 'maps',
    categoryName: '裂隙拓扑',
    icon: '🌀',
    tagType: 'success',
    description: '全面重构升级 DungeonsView 地宫拓扑门户：顶部标章升级为 VBLE Dungeon & Spatial Topology Matrix v2.2.279，新增裂隙坍缩工坊快捷直达；专区重磅实装【全域多维深渊裂隙迷宫地牢拓扑推演与重力坍缩逃逸工坊】（Multiverse Dimension Rift Topology & Gravitational Collapse Escape Studio）；覆盖四相高维裂隙拓扑形态（莫比乌斯流形裂隙、非欧超立方结界、奇点视界重力陷阱、水晶高塔螺旋迷阵）；实现裂隙探索深度 (1~100 层)、重力异常梯度 (0.1~5.0 G)、空间剪切曲率 (10%~100%) 与逃生路径熵值 (1.0~10.0) 连续微调；支持量子叠加回响门、负能量坍缩偏转盾（吸收 50% 潮汐撕裂）与局域时空回溯回路（+45s 视界时限）；实时解算陷阱瞬时撕裂伤害、奇点逃生综合成功率、空间畸变应力张量 (MPa) 与视界闭合极限生存时限；实装五阶段测地线推演终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 dungeon_topology_resolver.gd、rift_spatial_collapse_engine.gd 与 non_euclidean_spatial_warp.gdshader。',
    highlights: [
      '四相高维裂隙拓扑：莫比乌斯单侧闭环、非欧负曲率结界、施瓦西引力视界与水晶全反射迷阵',
      '四维连续拓扑物理学：深度、重力梯度、空间剪切曲率与逃生熵值全域物理动力学微调',
      '量子偏转与时空回溯：负能偏转盾削减50%潮汐伤害，时空回溯回路突破极限生存时限',
      '测地线逃逸实时推演：毫秒级求解引力极小值安全路径，视界闭合通道状态动态评估',
      '离线认证方案书导出：自动生成附带 SHA-256 专属拓扑指纹的方案书并同步至剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：包含流形求解器、坍缩状态机与非欧空间曲率着色器'
    ],
    relatedLinks: [
      { label: '全域地质地貌拓扑', path: '/vble/dungeons', icon: '🏛️' },
      { label: '世界区域风土', path: '/vble/scenes', icon: '🌍' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-news-broadcast-studio-2026-10-29',
    version: 'v2.2.278',
    date: '2026-10-29',
    title: '全域时空战报广播与去中心化公告签名工坊重磅实装',
    category: 'system',
    categoryName: '战报广播',
    icon: '📡',
    tagType: 'success',
    description: '全面重构升级 NewsView 资讯与编年史门户：顶部标章升级为 VBLE News, World Chronicle & Timeline Matrix v2.2.278，新增时空战报广播工坊快捷直达与全新模式切换页；专区重磅实装【全域时空战报广播与去中心化公告签名工坊】（Spatiotemporal Dispatch Broadcast & Decentralized Bulletin Signature Studio）；覆盖四大时空广播频道（全域以太潮汐警报、深渊次元首领讨伐战报、时空裂隙异常扰动公报、太古圣器觉醒通告）；实现广播发射功率 (50~500 MW)、中继节点密度 (16~256 Peers)、信号信噪比阈值 (12~48 dB) 与签名多重验签轮次 (3~15 轮) 连续微调；支持 Merkle 树根哈希分块验签、跨世界线零时延重投影与断网自组网 Mesh 漫游；实时解算时空辐射覆盖半径 (突破 6,000+ 光秒)、消息传播吞吐 (突破 2,500+ kbps) 与共识核签信任度 (99.8%+)；实装五阶段战报广播日志终端与离线方案书 SHA-256 证书导出；源码展台升级 4 Tab，新增 spatiotemporal_broadcast_engine.gd 纯逻辑引擎。',
    highlights: [
      '四大时空战报频道：以太潮汐警报、次元首领讨伐、时空裂隙公报与太古圣器通告全域广播',
      '四维连续广播动力学：发射功率、中继节点密度、信噪比阈值与多重验签轮次全域动态适配',
      '去中心化 Merkle 验签：分布式抗碰撞签名，彻底防止战报与公告信息遭遇篡改或劫持',
      '离线自愈自组网漫游：支持单机与局域网节点秒级拓扑握手，断网状态仍可接收权威通报',
      '离线认证方案书导出：自动生成附带 Merkle Root 与 SHA-256 专属签名的方案并同步剪贴板',
      'Godot 4.6 LTS 4 Tab 展台：新增 spatiotemporal_broadcast_engine.gd 纯逻辑引擎源码'
    ],
    relatedLinks: [
      { label: '单机档案与资讯中心', path: '/vble/news', icon: '📢' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' },
      { label: '未来版本规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-equipment-rune-infusion-2026-10-29',
    version: 'v2.2.277',
    date: '2026-10-29',
    title: '太古神兵符文熔铸与多维词缀萃取工坊重磅实装',
    category: 'equipment',
    categoryName: '神兵词缀',
    icon: '🔮',
    tagType: 'success',
    description: '全面重构升级 EquipmentView 神兵矩阵门户：顶部标章升级为 VBLE Mythic Weapons & Relic Forge Matrix v2.2.277，新增太古符文熔铸工坊快捷直达与全新模式标签页；专区重磅实装【太古神兵符文熔铸与多维词缀萃取工坊】（Ancient Relic Rune Infusion & Multiverse Affix Extraction Studio）；覆盖四大铭文预设（太阳耀斑创世铭文、虚空暗界奇点铭文、以太晶格超载铭文、瓦尔基里绝灭铭文）；实现符文共鸣能级 (100~999 卢恩)、词缀萃取纯度 (50%~100%)、晶石熔铸温度 (800~2400 °C) 与虚空催化剂注入量 (0.0~10.0 ml) 连续微调；支持原始词缀固化锁、超导以太退火与超限词缀激变；实时解算最终熔铸总攻击力 (突破 480+ Atk)、词缀综合评分 (突破 2000+ 分) 与晶格热应力安全余量；实装五阶段熔铸日志终端与离线方案书 SHA-256 证书导出；源码展台升级 3 Tab，新增 relic_rune_infusion_engine.gd 纯逻辑引擎。',
    highlights: [
      '四大远古卢恩铭文：太阳耀斑创世、虚空暗界奇点、以太晶格超载与瓦尔基里绝灭铭文',
      '四维连续熔铸动力学：符文能级、词缀纯度、熔炉温控与虚空催化剂全域动力学调节',
      '多维词缀萃取突变：超限词缀基因激变突破属性天花板，单件装备直冲 480+ Atk 极境',
      '超导以太退火晶格重构：高温熔炼防崩塌防护，晶格热应力安全余量提升 15%',
      '离线认证方案书导出：自动生成附带 SHA-256 专属数字签名的纯文本方案并同步剪贴板',
      'Godot 4.6 LTS 3 Tab 展台：新增 relic_rune_infusion_engine.gd 纯逻辑引擎源码'
    ],
    relatedLinks: [
      { label: '神兵装备矩阵', path: '/vble/equipment', icon: '🗡️' },
      { label: '配装模拟器', path: '/vble/armory', icon: '🛡️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-summons-transcendence-studio-2026-10-29',
    version: 'v2.2.276',
    date: '2026-10-29',
    title: '太古神魔天体共鸣阵与超绝召来解算工坊重磅实装',
    category: 'system',
    categoryName: '神兽共鸣',
    icon: '🌌',
    tagType: 'success',
    description: '全面重构升级 SummonsView 幻兽与召唤神殿门户：顶部标章升级为 VBLE Celestial Summons Matrix v2.2.276，新增超绝召来共鸣阵快捷直达；专区重磅实装【太古神魔天体共鸣阵与超绝召来解算工坊】（Twelve Primordial Celestial Resonance Matrix & Transcendence Evocation Studio）；覆盖四大天体共鸣阵列（创世全域星辰阵、绝海深渊灭世阵、业火雷霆崩山阵、诸神黄昏断罪阵）；实现以太结界共鸣频度 (100~999 Hz)、超绝召唤过载倍率 (1.0x~4.0x)、召唤师精神统合度 (50%~100%) 与虚空引力透镜偏转角 (0.0°~45.0°) 连续可微调节；支持太古神格上限解限（突破 99,999 伤害封顶）、双连续魔咏唱时钟自锁与以太反向噬魂护盾；实时解算全域真实伤害 (突破 250,000+ 点)、阵列谐振功率 (MW/Aether)、以太反冲负荷率与全队神圣庇护值 (+8300 HP)；实装五阶段召来日志终端与离线方案书 SHA-256 证书导出；源码展台升级 4 Tab，新增 celestial_transcendence_evocation_engine.gd 纯逻辑引擎。',
    highlights: [
      '四大天体共鸣阵列：创世星辰阵、绝海灭世阵、业火崩山阵与诸神黄昏断罪阵全域实装',
      '四维连续共鸣动力学：谐振频度、超绝过载倍率、精神统合度与引力透镜偏转角全域微调',
      '超越 99999 伤害极值：太古神格解限直破伤害封顶，轰出超 250,000+ 点真实穿透创伤',
      '连续魔时钟相位锁死：实现双神魔连携毫秒级自锁混响，杜绝以太失谐反冲与施法断档',
      '离线认证方案书导出：自动生成附带 SHA-256 专属数字签名的纯文本方案并同步剪贴板',
      'Godot 4.6 LTS 4 Tab 展台：新增 celestial_transcendence_evocation_engine.gd 纯逻辑引擎源码'
    ],
    relatedLinks: [
      { label: '幻兽与召唤神殿', path: '/vble/summons', icon: '🐉' },
      { label: '职业体系与转职', path: '/vble/jobs', icon: '🛡️' },
      { label: '最新开发演进日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-gallery-volumetric-studio-2026-10-29',
    version: 'v2.2.275',
    date: '2026-10-29',
    title: '全色调体积雾光影射线与魔导粒子光线步进渲染工坊重磅实装',
    category: 'ui',
    categoryName: '视觉渲染',
    icon: '🌫️',
    tagType: 'success',
    description: '全面重构升级 GalleryView 实机画廊与视觉矩阵门户：顶部标章升级为 VBLE Visual & VFX Matrix v2.2.275，新增体积雾光步进工坊快捷直达；专区重磅实装【全色调体积雾光影射线与魔导粒子光线步进渲染工坊】（Volumetric Raymarching & Particle Post-Processing Studio）；覆盖四大渲染工况（晨曦天顶光束、虚空光子散射、极光电离辉光、散焦虚化景深）；实现雾介质基础密度 (0.01~1.00)、光线步进采样步数 (16~128 Steps)、单次散射反照率 (10%~100%) 与 ACES 电影曝光补偿 (-3.0EV~+3.0EV) 连续光学微调；集成 Henyey-Greenstein 各向异性正向散射 (g=0.76)、时域重投影去噪 (TAA) 与低差异蓝噪点射线抖动；实时解算 Beer-Lambert 消光透射率、介质散射系数 (σs/σa/σt)、GPU 采样时延与 3D Froxel 显存开销；实装五阶段执行日志终端与离线方案书 SHA-256 证书导出；源码展台升级 4 Tab，新增 volumetric_raymarching.gdshader 与 vfx_particle_pipeline_orchestrator.gd。',
    highlights: [
      '四大光学预设 Stances：晨曦天顶光束、虚空暗物质散射、极光电离辉光与弥散圆散焦景深',
      '四维连续光学动力学：雾密度、采样步数、反照率与 ACES 电影曝光补偿连续可微调节',
      '物理光学模型与相函数：基于 Beer-Lambert 消光介质与 Henyey-Greenstein (g=0.76) 各向异性相函数',
      'TAA 与蓝噪点去噪：视锥体深度体素积分，彻底杜绝高光死白与阶梯分层伪影',
      '离线认证方案书导出：自动生成附带 SHA-256 数字签名的纯文本渲染方案并同步剪贴板',
      'Godot 4.6 LTS 4 Tab 展台：新增 volumetric_raymarching.gdshader 与 vfx_particle_pipeline_orchestrator.gd'
    ],
    relatedLinks: [
      { label: '实机画廊与粒子工坊', path: '/vble/gallery', icon: '🎨' },
      { label: '大地图与风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发日志', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vehicles-overdrive-studio-2026-10-28',
    version: 'v2.2.274',
    date: '2026-10-28',
    title: '全域多维载具以太超频过载推进与虚空反冲推演工坊重磅实装',
    category: 'system',
    categoryName: '载具动力',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 VehiclesView 载具矩阵门户：顶部横幅标章升级为 VBLE Exploration Vehicles Matrix v2.2.274，新增以太超频推进工坊一键直达快捷按钮；专区重磅实装【全域多维载具以太超频过载推进与虚空反冲推演工坊】（Aether Overdrive & Void Recoil Propulsion Studio）；覆盖四大运行工况（巡航稳态推进、涡轮喷流超频、虚空引力弹弓跃迁、太古反物质极光湮灭冲刺）；实现推进器以太充盈率 (20%~200%)、导流喷嘴磁约束 (40%~100%)、反重力悬浮补偿 (10%~100%) 与应急惯性阻尼过载阈值 (1.0G~15.0G) 连续动力学调节；支持以太深冷液氮注入开关；实时解算极限航速 (120~2980节 / Mach 0.2~4.5)、虚空反冲加速度与发动机核心热堆稳态率 (20%~100%)；一键生成并导出《全域载具以太超频推进方案书》附带 SHA-256 安全哈希签名；底层源码展台升级 4 Tab 切换，新增 vehicle_hyper_overdrive_engine.gd 纯逻辑超频引擎。',
    highlights: [
      '四大推进超频工况：巡航稳态、涡轮喷流加力、虚空引力弹弓与太古反物质极光湮灭',
      '四维连续推进动力学：充盈率、磁约束率、反重力补偿与惯性阻尼耐压阈值全域演化',
      '极光音爆突破 Mach 4.5：解除安全锁释放正负微以太粒子湮灭爆轰，无视一切地形阻碍',
      '液氮以太深冷热堆保护：有效抵消反冲震颤，发动机核心稳态余量提升 25%',
      '超频方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 vehicle_hyper_overdrive_engine.gd 纯逻辑超频引擎源码展台'
    ],
    relatedLinks: [
      { label: '多维载具矩阵', path: '/vble/vehicles', icon: '🛸' },
      { label: '世界地图场景', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-download-p2p-swarm-2026-10-28',
    version: 'v2.2.273',
    date: '2026-10-28',
    title: '全域客户端 P2P 蜂窝分发、分块哈希签名与多源断点续传工坊重磅实装',
    category: 'system',
    categoryName: '分发展台',
    icon: '🌐',
    tagType: 'success',
    description: '全面重构升级 DownloadView 客户端发布大厅门户：顶部横幅标章升级为 v2.2.273 稳定发行版，新增 P2P 蜂窝分发工坊一键直达快捷按钮；专区重磅实装【全域客户端 P2P 蜂窝分发、分块哈希签名与多源断点续传工坊】（P2P Swarm & Merkle Tree Distribution Studio）；覆盖四大蜂窝拓扑架构（全球超导超级节点群、混合中继 CDN 蜂窝、局域网边缘穿透 Mesh、极端弱网抗审查容错）；实现并发节点数 (8~256 Peers)、分块哈希规格 (64~512 KB)、本地共享上传配额 (10%~100%) 与前向纠错容限 (5%~30%) 连续动力学调节；支持 Merkle 树全量根哈希实时防篡改核验；实时解算综合下行带宽 (45~980 Mbps)、1.28GB 全量包耗时与去中心化蜂窝健康度 (10~100 Pt)；一键生成并导出《全域客户端 P2P 蜂窝分发与分块哈希签名方案书》附带 SHA-256 安全哈希签名；底层源码展台升级三 Tab 切换，新增 p2p_chunk_swarm_engine.gd 纯逻辑蜂窝引擎。',
    highlights: [
      '四大蜂窝集群拓扑架构：全球超导节点群、混合中继 CDN、局域网 Mesh 与弱网抗审查',
      '四维分发动力学解算：并发 Peer、分块哈希大小、本地上传配额与前向纠错冗余比率全域调节',
      'Merkle 树分块哈希验签：5,243 个 256KB 分块并行校验，实现 100% 纯净度与秒级断点自愈',
      '千兆下行满血分发：一键超导节点加速，聚合带宽冲上 980 Mbps，全包仅需数十秒',
      'P2P 分发方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 p2p_chunk_swarm_engine.gd 纯逻辑蜂窝分发引擎源码展台'
    ],
    relatedLinks: [
      { label: '客户端发布大厅', path: '/vble/download', icon: '📥' },
      { label: '系统底层架构总线', path: '/vble/systems', icon: '⚙️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-celestial-tidal-inversion-2026-10-28',
    version: 'v2.2.272',
    date: '2026-10-28',
    title: '全域虚空天体超重力潮汐与奇点坍缩逆转工坊重磅实装',
    category: 'system',
    categoryName: '虚空天象',
    icon: '🌀',
    tagType: 'success',
    description: '全面重构升级 CelestialView 虚空天体引力门户：顶部横幅标章升级为 VBLE Void & Celestial Gravity Matrix v2.2.272，新增超重力潮汐工坊一键直达快捷按钮；专区重磅实装【全域虚空天体超重力潮汐与奇点坍缩逆转工坊】（Void Tidal Dynamics & Gravitational Lensing Studio）；覆盖四大潮汐天象预设（始源视界微澜、引力透镜共振、超弦引力断裂、终焉奇点逆转）；实现引力潮汐振幅 (10%~300%)、史瓦西视界半径 (50~1000 km)、四晶核引力对冲谐振率 (0%~100%) 与以太超导位面阻尼 (20%~100%) 连续动力学调节；支持引力透镜偏折棱镜开关；实时解算空间曲率张量 (0.12~9.99 Gc)、潮汐撕裂秒伤、ATB 时空膨胀因数与奇点逆转成功率 (5%~100%)；一键生成并导出《全域虚空天体超重力潮汐与奇点坍缩逆转方案书》附带 SHA-256 安全哈希签名；底层源码展台升级三 Tab 切换，新增 void_tidal_inversion_engine.gd 纯逻辑潮汐逆转引擎。',
    highlights: [
      '四大潮汐天象预设相：始源视界微澜、引力透镜共振、超弦引力断裂与终焉奇点逆转',
      '四维连续引力动力学：潮汐振幅、史瓦西半径、四晶核引力对冲率与超导位面阻尼全域拟真',
      '引力透镜与时空弯折：实时解算四维曲率张量与 ATB 时间膨胀迟滞/加速因数',
      '终焉奇点白洞喷发：支持一键触发 99,999 创生真实贯穿爆发，白洞耀斑逆转因果',
      '潮汐方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 void_tidal_inversion_engine.gd 纯逻辑潮汐逆转引擎源码展台'
    ],
    relatedLinks: [
      { label: '虚空天体引力矩阵', path: '/vble/celestial', icon: '🪐' },
      { label: '迷宫秘境拓扑', path: '/vble/dungeons', icon: '🏰' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-teachings-mysidia-fusion-2026-10-28',
    version: 'v2.2.271',
    date: '2026-10-28',
    title: '米西迪亚太古白黑双魔禁术极化融合与导师传承工坊重磅实装',
    category: 'system',
    categoryName: '禁术传承',
    icon: '🔮',
    tagType: 'success',
    description: '全面重构升级 TeachingsView 秘传绝技研习院门户：顶部横幅标章升级为 VBLE Teachings & Mysidia Forbidden Arts Matrix v2.2.271，新增太古白黑禁术融合工坊一键直达快捷按钮；主模式切换栏扩展【太古白黑双魔禁术极化融合与导师传承工坊】（Mysidia Forbidden Dualcast & Polarity Studio）；覆盖四大米西迪亚传奇导师位格（贤者泰拉、魔导师帕罗姆、神圣波罗姆、大贤者基多）；实现太古白魔极化率 (0%~100%) 与太古黑魔极化率 (0%~100%) 连续动力学调节；支持导师神化共鸣倍率 (1.0x~3.0x)、施法以太过载率 (50%~200%) 及双重施法以太透镜开关；实时解算两极平衡调和度与反噬风险；动态派生四大禁术（太古创世终焉神星、超新星核爆、绝对神圣救赎壁、双魔螺旋连环爆裂）；一键生成并导出《米西迪亚太古白黑双魔禁术极化融合方案书》附带 SHA-256 安全哈希签名；底层源码展台升级双 Tab 切换，新增 mysidia_dualcast_fusion_engine.gd 纯逻辑两极解算引擎。',
    highlights: [
      '四大米西迪亚传奇导师位格：贤者泰拉、魔导师帕罗姆、白魔神官波罗姆、大贤者基多',
      '两极极化动力学调和：太古白魔与太古黑魔双向连续极化，支持一键 50%:50% 神圣对称平衡',
      '终极以太过载与反噬抗性：200% 极限界超频演练，精准度量导师反噬抗性抵消与伤害迸发',
      '四大神话禁术动态派生：太古创世神星 99,999 真实贯穿、超新星核爆 78,500 暴击与绝对神圣庇护壁',
      '禁术方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 mysidia_dualcast_fusion_engine.gd 纯逻辑解算引擎源码展台'
    ],
    relatedLinks: [
      { label: '秘传绝技研习院', path: '/vble/teachings', icon: '✨' },
      { label: '职业全景', path: '/vble/jobs', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-characters-awakening-studio-2026-10-28',
    version: 'v2.2.270',
    date: '2026-10-28',
    title: '全域八主角以太命之座唤醒与双向奥义矩阵推演工坊重磅实装',
    category: 'system',
    categoryName: '命座奥义',
    icon: '✨',
    tagType: 'success',
    description: '全面重构升级 CharactersView 角色图鉴门户：顶部横幅标章升级为 VBLE Heroes & Limit Break Resonance Matrix v2.2.270，新增主角命之座与双向奥义推演一键直达快捷按钮；专区重磅实装【全域八主角以太命之座唤醒与双向奥义矩阵推演工坊】（Hero Constellation & Limit Resonance Studio）；覆盖八大核心主角（巴兹、蕾娜、法利斯、加拉夫、可露儿、吉尔伽美什、基多、克劳德）；实现 1~6 阶以太命之座星宿连携解锁（从基础宿命共鸣到极境神化降临）；配置物理狂怒与元素天谴双向极限奥义（Limit Break）爆发倍率解算器；支持以太纯度与共鸣超频实时模拟；一键生成并导出《全域八主角以太命之座唤醒与双向奥义矩阵方案书》附带 SHA-256 安全哈希签名；底层源码展台升级双 Tab 切换，新增 hero_constellation_awakening_engine.gd 命座共鸣解算引擎。',
    highlights: [
      '全域八主角以太命座矩阵：巴兹、蕾娜、法利斯、加拉夫、可露儿、吉尔伽美什、基多、克劳德',
      '六阶命之座阶梯觉醒：初阶宿命共鸣、二阶以太回环直至六阶极境神化，属性倍率与奥义全开',
      '双向极限奥义矩阵推演：物理狂怒与元素天谴双向爆发，实时估算 99,999 极限单次伤害',
      '一键极境觉醒与重置：支持一键将当前主角命之座点亮至 6 阶大圆满，或彻底重置',
      '命座方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 hero_constellation_awakening_engine.gd 命座解算引擎源码展台'
    ],
    relatedLinks: [
      { label: '角色全维图鉴', path: '/vble/characters', icon: '👤' },
      { label: '极限战术推演', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-story-multiverse-epilogue-studio-2026-10-28',
    version: 'v2.2.269',
    date: '2026-10-28',
    title: '太古多元宇宙终局史诗回响与创世神纪推演工坊重磅实装',
    category: 'maps',
    categoryName: '创世神纪',
    icon: '🌌',
    tagType: 'success',
    description: '全面重构升级 StoryView 史诗编年史门户：顶部横幅标章升级为 VBLE Story & Chronicle Matrix v2.2.269，新增创世神纪推演一键直达快捷按钮；主模式切换栏扩展第六专区【太古多元宇宙终局史诗回响与创世神纪推演工坊】（Multiverse Creation & Epilogue Studio）；覆盖四大创世神纪分支（水晶始源创世、终焉虚无净化、四光之战士超维封神、无尽时空因果循环）；支持世界创世调和度 (50%~100%)、虚无残留暗质净化率 (70%~100%) 与四主角破限神性指数 (10,000~99,999) 连续动力学调节；四主角封神位格全系对齐（风神剑圣巴兹、水之生机女神蕾娜、修罗战神法利斯、大地圣皇可露儿）；实时解算多元宇宙以太收敛率与稳态纪元寿命；支持一键生成并导出《太古多元宇宙终局史诗回响与创世神纪方案书》附带 SHA-256 安全哈希签名；底层源码展台升级三 Tab 切换，新增 multiverse_epilogue_simulator.gd 创世动力学模拟求解器。',
    highlights: [
      '四大多元创世神纪形态：水晶始源创世、终焉虚无净化、四勇者超维封神、无尽时空轮回',
      '三维创世动力学调节：世界调和度、虚无暗质净化率、四主角破限神性指数全域连续演化',
      '四主角封神位格对齐：风之神剑圣、水之生机女神、修罗火风战神与土之圣皇使者',
      '终极大收敛机制：支持一键触发多元宇宙以太终极跃迁，神性突破 99,999 极限',
      '创世神纪方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 multiverse_epilogue_simulator.gd 创世动力学模拟器源码展台'
    ],
    relatedLinks: [
      { label: '史诗主线编年史', path: '/vble/story', icon: '📖' },
      { label: '单机档案资讯中心', path: '/vble/news', icon: '📢' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-docs-architecture-codex-studio-2026-10-28',
    version: 'v2.2.268',
    date: '2026-10-28',
    title: '全域时空裂隙典籍、跨卷依赖拓扑与设计规范交互推演工坊重磅实装',
    category: 'system',
    categoryName: '典籍架构',
    icon: '📚',
    tagType: 'success',
    description: '全面重构升级 DocsView 十六卷核心架构白皮书门户：顶部横幅标章升级为 VBLE Architecture Codex & Whitepaper Matrix v2.2.268，新增时空典籍架构推演一键直达快捷按钮；专区重磅实装【全域时空裂隙典籍、跨卷依赖拓扑与设计规范交互推演工坊】（Codex & Architecture Topology Studio）；构建四大典籍规范领域（叙事编年与三界始源、战斗指令与动态ATB微秒调度、职业转生与全能力继承、宏观经济与底层系统总线）；支持规范覆盖权重 (60%~100%) 与跨卷交叉依赖完备度 (70%~100%) 双滑块动力学调节；四层依赖穿透流水线精准度量；实时解算全景架构评分 (Codex Score, 85~100 Pt)；支持一键生成并导出《全域时空裂隙典籍、跨卷依赖拓扑与设计规范方案书》附带 SHA-256 安全哈希签名；底层源码展台升级双 Tab 切换，新增 architecture_codex_orchestrator.gd 核心架构依赖拓扑总线。',
    highlights: [
      '四大典籍架构领域覆盖：叙事始源、微秒战斗ATB、职业转生继承、宏观经济系统总线',
      '跨卷交叉依赖流水线：从太古元前置到核心主干、因果终局与实机代码映射全景度量',
      '动态双滑块架构严密度：支持规范覆盖权重与依赖完备度实时调节并动态评分',
      '一键拓扑优化与全卷审计：支持一键消除冗余依赖与自动化无死锁契约核验',
      '典籍架构方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 architecture_codex_orchestrator.gd 架构校验总线源码展台'
    ],
    relatedLinks: [
      { label: '核心架构白皮书文库', path: '/vble/docs', icon: '📚' },
      { label: '系统底层架构总线', path: '/vble/systems', icon: '⚙️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dungeons-secret-puzzle-studio-2026-10-28',
    version: 'v2.2.267',
    date: '2026-10-28',
    title: '全域秘境机关解密、隐秘通道与多维宝箱推演工坊重磅实装',
    category: 'maps',
    categoryName: '秘境解密',
    icon: '🗝️',
    tagType: 'success',
    description: '全面重构升级 DungeonsView 全域地貌拓扑与地宫导览门户：顶部横幅标章升级为 VBLE Dungeon & Spatial Topology Matrix v2.2.267，新增秘境机关解密一键直达快捷按钮；底部重磅实装【全域秘境机关解密、隐秘通道与多维宝箱推演工坊】（Ancient Sanctuary Puzzle & Secret Passage Studio）；覆盖四大太古经典神殿秘境（穆亚大金字塔、封印之城库扎、双子分歧之塔、次元狭缝深渊回廊）；实装盗贼秘宝之眼（全域隐秘暗墙高亮探知穿透）、风水士轻足术（地面落穴、毒蛇与地火陷阱 100% 免疫）；实装四联动机关拉杆动态锁死与匹配解开状态机；实装真伪宝箱与伪装宝箱怪（Mimic）甄别与太古神剑破封；支持一键生成并导出《全域秘境机关解密、隐秘通道与多维宝箱方案书》附带 SHA-256 安全哈希签名；底层源码展台扩展三 Tab 切换，新增 dungeon_secret_puzzle_mechanisms.gd 完整实机机关与暗道解密器。',
    highlights: [
      '四大太古神殿秘境全收录：穆亚金字塔、库扎封印城、双子分歧之塔、次元狭缝深渊回廊',
      '职业暗道特质交互：法利斯盗贼秘宝之眼透视暗墙、可露儿风水士轻足术绝对免陷阱',
      '四联动机关拉杆状态机：精准对齐太古律令序列解锁封印大门，支持单手拨动与逆向回弹',
      '多维宝箱怪甄别与开盖：透视宝箱怪狂暴开箱风险，安全斩获真·诸神黄昏神剑与太古双神魔',
      '秘境解密方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 dungeon_secret_puzzle_mechanisms.gd 机关状态机源码展台'
    ],
    relatedLinks: [
      { label: '地宫导览与拓扑门户', path: '/vble/dungeons', icon: '🏛️' },
      { label: '全域大地图风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-tactics-micro-priority-studio-2026-10-28',
    version: 'v2.2.266',
    date: '2026-10-28',
    title: '全域 ATB 动态时间轴连携与指令优先级微秒解算工坊重磅实装',
    category: 'system',
    categoryName: '战斗微秒',
    icon: '⚡',
    tagType: 'success',
    description: '全面重构升级 BattleTacticsView 战斗法则全鉴门户：顶部横幅标章升级为 VBLE Battle Tactics & ATB Matrix v2.2.266，新增微秒 ATB 优先级推演一键直达快捷按钮；专区重磅实装【全域 ATB 动态时间轴连携与指令优先级微秒解算工坊】（ATB Microsecond Priority & Chain Resolution Studio）；首创 0.01ms 极小步长微秒时间切片解析，完整呈现【充能 ➔ 待命决策 ➔ 技能咏唱 ➔ 执行硬直】四阶管道流转；实装四级指令排队与插队机制（P100 反应插队、P90 濒死锁血响应、P80 魔法剑/召唤、P75 首领灭团绝技、P60 物理常规）；支持四大经典战术情境（极速预输入抢断、魔法剑四重奏时差连携、濒死绝境 15ms 锁血大抬血、全员无缝时序压制推条）；实装神龙 1200ms 大海啸读条预判与 380ms 绝杀打断模拟；支持一键生成并导出《全域 ATB 动态时间轴连携与指令优先级方案书》附带 SHA-256 安全哈希签名；底层源码展台扩展三 Tab 切换，新增 battle_micro_priority_resolver.gd 完整实机微秒级优先级解算器。',
    highlights: [
      '微秒级时钟切片解算：0.01ms 极精时钟步长，彻底杜绝浮点时钟漂移与时滞死锁',
      '四阶状态机流水线：充能、待命决策、技能咏唱与执行硬直全周期微秒度量',
      '四级指令插队机制：P100/P90/P80/P75/P60 抢断判定，支持白魔 15ms 极限救场与神龙大海啸打断',
      '四大战术预设矩阵：极速预输入抢断、魔法剑时差连携、15ms 濒死锁血、全员无缝时序推条',
      '微秒时间轴方案书导出：支持一键生成带有专属编号与 SHA-256 安全哈希签名的离线方案书',
      'Godot 4.6 LTS 底层实机展台：新增 battle_micro_priority_resolver.gd 核心微秒排队与打断引擎源码展台'
    ],
    relatedLinks: [
      { label: '战斗法则全鉴门户', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '首领攻坚全鉴门户', path: '/vble/boss-tactics', icon: '👹' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boss-tactics-dual-raid-studio-2026-10-28',
    version: 'v2.2.265',
    date: '2026-10-28',
    title: '深渊双神 (神龙 & 欧米茄) 极限双核协同试炼与连携破阵工坊重磅实装',
    category: 'system',
    categoryName: '首领深渊',
    icon: '👹',
    tagType: 'success',
    description: '全面重构升级 BossTacticsView 首领攻坚全鉴门户：顶部横幅标章升级为 VBLE Boss & Raid Tactics Matrix v2.2.265，新增深渊双神演练一键直达快捷按钮；专区 6 重磅实装【深渊双神极限双核协同试炼与极限连携推演工坊】（Void Dual Superbosses Raid Studio）；同屏演练神龙 (Shinryu, 55,000 HP) 与古代兵器欧米茄 (Omega, 55,000 HP) 双核同屏狂暴；构建三大致命协同态势（交错狂暴、以太共鸣极光壁、终焉灭世双重唱）；实装四主角防具互锁对抗（珊瑚戒指全员水系吸收抵抗神龙开局大海啸、缎带全异常免疫、魔法剑雷牙八连斩暴击撕裂欧米茄 220 钢铁物防、金币狂掷真伤轰炸）；支持五阶段实机推演与实时战况输出；支持一键生成并导出《深渊双神极限双核协同试炼认证书》附带 SHA-256 安全哈希签名；底层源码展台扩展三 Tab 切换，新增 void_dual_superboss_raid_engine.gd 完整实机双核首领协同引擎架构。',
    highlights: [
      '深渊双神同屏协同试炼：神龙 (大海啸/诸神黄昏守护) 与欧米茄 (波动炮/双防220钢铁巨神) 双核同屏狂暴',
      '三大致命协同态势模拟：交错狂暴、以太共鸣无敌极光壁、终焉灭世虚无双重唱',
      '四人攻坚针对配装互锁：珊瑚戒指水系吸收抗海啸、缎带全免疫、魔法剑雷牙克欧米茄、金币狂掷真伤破盾',
      '五阶段连续实机推演：支持阶段 1 至阶段 5 逐步推进破盾、减血与战况实时播报',
      '协同攻坚认证书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 void_dual_superboss_raid_engine.gd 双核协同狂暴与破盾解算引擎源码展台'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴门户', path: '/vble/boss-tactics', icon: '👹' },
      { label: '战斗与连携指令沙盘', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-news-chronicle-worldline-evolution-studio-2026-10-28',
    version: 'v2.2.264',
    date: '2026-10-28',
    title: '全域世界观编年史与时空世界线演化沙盘重磅实装',
    category: 'maps',
    categoryName: '编年世界',
    icon: '📜',
    tagType: 'success',
    description: '全面重构升级 NewsView 单机档案与资讯中心门户：顶部横幅标章升级为 VBLE News, World Chronicle & Timeline Matrix v2.2.264，新增全域编年史演化沙盘一键直达快捷按钮；扩展顶部视图工作模式，重磅实装【全域编年史与时空世界线演化沙盘】（World Chronicle & Timeline Evolution Studio）；宏观纵览双月宇宙万年历史演变，构建四大时空世界线分支（始源世界线、异界重构线、虚无坍缩线、超越创世线）；支持虚无奇点侵蚀度 (0%~100%)、地脉以太稳定度 (10%~100%) 与跨界时空纪元锚点 (-1000~+1000年) 三维连续动力学调节；实时演算文明存续繁荣指数、次元坍塌风险与破限以太涌流速率；收录太古库扎圣战、水晶崩裂、双界重合、神龙欧米茄降临与终焉超越五大历史里程碑事件并支持时空裂隙宏观扰动随机事件触发；支持一键生成并导出《全域编年史与时空世界线演化方案书》附带 SHA-256 安全哈希签名；底落实机广播源码展台扩展三脚本切换，新增 world_chronicle_evolution_simulator.gd 完整实机演化求解器。',
    highlights: [
      '四大时空世界线分支：始源世界 (秩序稳固)、异界重构 (大陆并合)、虚无坍缩 (深渊降临)、超越创世 (终焉超越)',
      '时空以太动力学调节：支持虚无奇点侵蚀度、地脉以太稳定度与纪元锚点连续调节',
      '文明与坍塌风险实时解算：高精解算文明繁荣指数 (0~100) 与次元坍解风险警报',
      '五大历史里程碑与随机时空扰动：库扎圣战、水晶崩裂等大事件收录，支持一键触发时空异动',
      '编年史演化方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 world_chronicle_evolution_simulator.gd 世界线动力学求解器源码展台'
    ],
    relatedLinks: [
      { label: '单机档案资讯中心', path: '/vble/news', icon: '📢' },
      { label: '全域大地图风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-jobs-transcendence-secret-arts-studio-2026-10-28',
    version: 'v2.2.263',
    date: '2026-10-28',
    title: '全职业进阶转生与太古奥义传承工坊重磅实装',
    category: 'system',
    categoryName: '职业转生',
    icon: '🌟',
    tagType: 'warning',
    description: '深度重构升级 JobsView 职业转职树与能力继承系统：顶部横幅标章升级为 VBLE Job Mastery & Secret Arts Matrix v2.2.263，扩展主视图模式第五核心工坊【全职业进阶转生与太古奥义传承工坊】（Job Transcendence & Secret Arts Studio）；收录四大主角领誓英雄专属转生职业流派（圣殿裁决者、创世大贤者、修罗影剑圣、时空创生天尊）；全面构建四阶以太转生树节点（灵魂洗礼 +25全维、特权贯通双倍极意、限界突破 99999 解锁、太古奥义真髓觉醒）；实装四大终极太古奥义（天界圣剑绝鸣、创世星辰坍缩、修罗十六夜连斩 136,000 真伤、时空重置之律全队满血复活冻结时空）；提供对战虚空狂魔军团、太古神龙与欧米茄巨神的实装斩杀演练沙盘；支持一键生成并导出《全职业进阶转生与太古奥义传承方案书》附带 SHA-256 安全哈希签名；实机源码展台收录 Godot 4.6 LTS job_transcendence_resolver.gd 完整破限求解器。',
    highlights: [
      '四大主角转生职业体系：圣殿裁决者 (守护圣光)、创世大贤者 (全系元素)、修罗影剑圣 (十六夜斩)、时空创生天尊 (因果逆转)',
      '四阶以太转生树逐层觉醒：包含全属性+25、固有特权双倍加持、九万九千破限契印与终极奥义真髓',
      '终极太古奥义实战释放：修罗十六夜连斩打出 136,000 点 16 段暴击破甲真伤，时空重置之律全员满血复活',
      '高精演练靶场沙盘：针对神龙与欧米茄 220 防御解算溢出斩杀率与战术输出战报',
      '转生方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 job_transcendence_resolver.gd 进阶转生破限结算引擎源码展台'
    ],
    relatedLinks: [
      { label: '职业全典与继承', path: '/vble/jobs', icon: '📜' },
      { label: '神装武器装备图鉴', path: '/vble/equipment', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-equipment-twelve-relics-resonance-forge-2026-10-28',
    version: 'v2.2.262',
    date: '2026-10-28',
    title: '太古神兵共鸣羁绊与破限精炼工坊重磅实装',
    category: 'equipment',
    categoryName: '神装精炼',
    icon: '⚔️',
    tagType: 'success',
    description: '全面重构升级 EquipmentView 神兵装备矩阵门户：顶部横幅标章升级为 VBLE Mythic Weapons & Relic Forge Matrix v2.2.262，新增太古神兵共鸣工坊一键直达快捷按钮；标签体系扩展第四核心工坊【太古神兵共鸣与破限精炼工坊】（Ancient Relics Resonance & Overlimit Forge Studio），全息实装库扎封印城太古神兵（王者之剑、神圣之枪、佐助之刀、正宗、符文之斧、贤者之杖、魔道士之杖、暗杀短剑、与一之弓、阿波罗之琴、大地之铃、火焰之鞭）；独创四大至高共鸣羁绊判定模型（光圣双辉、疾风修罗、天地万象、宿命斩灭）与太古传承底蕴；配备 +0~+10 极境破限锻造熔炉、四大太古附魔宝石注入（诸神黄昏碎屑、创世以太晶核、圣灵圣水结晶、虚空湮灭暗核）、暴击倍率加成 (1.5x~3.5x) 与 0%~100% 真实穿甲深度解算；无缝对接次元神龙、欧米茄巨神与新·艾克斯迪斯首领对战斩杀期望推演；支持一键生成并导出《太古神兵共鸣与破限精炼认证方案书》附带 SHA-256 安全数字签名；底落实机源码展台扩展双脚本切换，新增 relic_resonance_forge_engine.gd 实机引擎源码展台。',
    highlights: [
      '库扎太古神兵全域收录：支持王者之剑、神圣之枪、佐助之刀、正宗等太古圣遗物主副手自由契约装配',
      '四大至高共鸣羁绊系统：光圣双辉 (全体神圣+80%圣光审判)、疾风修罗 (暴击100%先制回避)、天地万象 (元素减半破上限)、宿命斩灭 (100%穿甲即死)',
      '+10 破限熔炉与附魔宝石注入：阶位逐级提升攻击倍率，支持注入创世以太与诸神黄昏附魔石',
      '首领对战斩杀沙盘：针对神龙、欧米茄 220 钢铁防御高精演算单轮期望爆发真伤与斩杀回合',
      '精炼认证方案书一键导出：生成带有专属编号与 SHA-256 安全数字防伪签名的实机离线认证报告',
      'Godot 4.6 LTS 底层实机展台：新增 relic_resonance_forge_engine.gd 神兵共鸣与破限熔炼引擎源码展台'
    ],
    relatedLinks: [
      { label: '神装武器装备图鉴', path: '/vble/equipment', icon: '⚔️' },
      { label: '配装模拟器', path: '/vble/armory', icon: '🛡️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-economy-black-market-spacetime-auction-2026-10-28',
    version: 'v2.2.261',
    date: '2026-10-28',
    title: '全域黑市跨次元秘宝拍卖行与动态通胀汇率推演工坊震撼实装',
    category: 'equipment',
    categoryName: '经济拍卖',
    icon: '🏛️',
    tagType: 'warning',
    description: '全面重构升级 EconomyView 宏观经济与调合工坊门户：升级奢华顶部横幅标章至 VBLE Macro Economy & Black Market Auction Matrix v2.2.261，新增专属快捷直达锚点；核心专区重磅实装【全域黑市跨次元秘宝拍卖行与动态通胀汇率推演工坊】（Spacetime Black Market & Inflation Studio），涵盖四大跨次元绝版极罕标的（诸神之黄昏破限附魔石、圣灵药太古配方秘卷、黄金陆行鸟羽毛、创世以太核芯）；集成多轮竞价加价机制（+5,000G / +20,000G / +50,000G）与法槌四阶推进落槌判定（交锋中 / 一槌 / 二槌 / 成交）；引入四大 NPC 豪客个性化实时加价与台词拦截（蜃楼豪商·贾瓦德、虚空秘术师·莫甘娜、跨界海盗·红胡子、帝国国库特使·雷加尔）；实装跨维度四币种动态通胀与外汇矩阵（金币、ABP 代币、星之碎片、虚空以太晶），支持 0.5x~3.0x 裂隙通胀指数实时联动、商会外汇兑换速算（扣除 2% 手续费）与随身金库资产实时折算；提供一键导出《全域黑市跨次元秘宝拍卖行与动态通胀结算凭证》并附带专属唯一档案号与 SHA-256 安全数字哈希防伪；底落实机算法展台升级为三栏切换，新增 black_market_auction_engine.gd 实机引擎源码展台。',
    highlights: [
      '四大跨次元绝版极罕拍卖标的：诸神黄昏破限附魔石 (+99攻破限)、圣灵药太古配方秘卷、黄金陆行鸟羽毛 (先制100%)、创世以太核芯 (MP耗恒定1)',
      '实时多智能体竞标对抗沙盘：支持玩家自由加价举牌，四大个性 NPC 豪客带台词实时反击抢标',
      '法槌四阶段推进落槌判定状态机：完整推演交锋中、一槌、二槌至最终成交，支持拍品斩获珍藏架',
      '多币种动态通胀与外汇汇率矩阵：金币、ABP、星之碎片与虚空以太晶四币种挂钩 0.5x~3.0x 裂隙通胀因子',
      '黑市跨境速兑结算机：支持各通货双向兑换、自动扣除 2% 商会佣金并实时刷新金库折算总净资产',
      'Godot 4.6 LTS 核心实机代码展台：扩展至三脚本矩阵，全新提供 black_market_auction_engine.gd 源码一键复制'
    ],
    relatedLinks: [
      { label: '宏观经济与调合工坊', path: '/vble/economy', icon: '⚗️' },
      { label: '神装武器装备图鉴', path: '/vble/equipment', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-monsters-ecology-evolution-studio-2026-10-28',
    version: 'v2.2.260',
    date: '2026-10-28',
    title: '全域魔物生态食物链与基因变异演化沙盘重磅实装',
    category: 'maps',
    categoryName: '生态演进',
    icon: '👾',
    tagType: 'success',
    description: '深度重构升级 MonstersView 全域魔物与首领大图鉴门户：全新上线奢华生态横幅标章与演化工坊专属快捷锚点；核心专区重磅实装【全域魔物生态食物链与基因变异演化沙盘】（Monster Ecology Studio），覆盖始源温带密林、卡尔纳克熔岩火山、沃尔斯深海海沟与次元裂隙虚无核心四大生态地质圈；支持地脉以太浓度 (10%~100%)、掠食淘汰压强 (1.0~5.0x)、基因突变诱导率 (0%~100%) 以及四大顶级霸主领主生态位选派（太古始祖古龙、深渊贝希摩斯、狂乱奇美拉、古代机动巨神）；实时解算生态系统承载力、种群动态平衡指数、精英突变几率与绝品战利品诱爆率并驱动 5 大演化纪元推进；实装一键导出《全域魔物生态食物链与基因变异演化认证方案书》工坊与 SHA-256 安全哈希防伪；底层实机代码升级为 Godot 4.6 LTS 生态引擎展台，新增 monster_ecology_simulator.gd 源码展台，对齐 VBLE Bestiary & Ecological Evolution Matrix v2.2.260 规范。',
    highlights: [
      '四大生态地质圈食物链模型：覆盖温带密林、熔岩火山、深海极渊与虚无奇点，包含顶层掠食与基底被捕食者群落',
      '环境诱变与霸主统治工况：地脉以太浓度、掠食压强与基因突变诱导率三维参数实时互锁',
      '四大顶级霸主领主生态位：始祖古龙（龙之威压）、贝希摩斯（大地震击）、奇美拉（元素杂交）、机动巨神（能量立场）',
      'Lotka-Volterra 种群动力学解算：高精演算生态承载量、种群平衡指数与绝品神器掉落诱爆概率',
      '生态演化方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机生态认证文档',
      'Godot 4.6 LTS 底层实机展台：新增 monster_ecology_simulator.gd 生态模拟微分求解器源码展台'
    ],
    relatedLinks: [
      { label: '全域魔物大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '全域大地图风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-attributes-transcendence-studio-2026-10-28',
    version: 'v2.2.259',
    date: '2026-10-28',
    title: '满破 255 巅峰神话极境突破与诸神战力评估工坊重磅实装',
    category: 'system',
    categoryName: '数值演进',
    icon: '👑',
    tagType: 'warning',
    description: '深度重构升级 AttributesView 属性与数值成长门户：全新上线奢华极境横幅标章与 255 极境工坊专属快捷导航；核心重磅实装模块六【满破 255 巅峰神话极境突破与诸神战力评估工坊】（Transcendence Studio），覆盖破限神域巴兹、创世炽天蕾娜、渊海支配法丽丝、太古灵尊可露儿与全维自定义极境神体；支持六维极意属性满破加点 (STR/AGI/VIT/MAG/SPR/LCK 99~255) 与一键拉满、三大神话星格回路共鸣（四象水晶本源神格、虚空暗能逆熵共振、创世以太永劫回路）；实时解算巅峰诸神战力 (0~9,999,999 CP)、满破神体生命极值 (突破 350,000 HP)、破限极意普攻秒伤与绝对破防穿透率并驱动神力对决推演；实装一键导出《满破 255 巅峰神话极境突破认证方案书》工坊与 SHA-256 安全哈希防伪；底层实机代码升级为 Godot 4.6 LTS 战力引擎展台，新增 transcendence_growth_evaluator.gd 源码展台，对齐 VBLE Stat Calculators & Growth Matrix v2.2.259 规范。',
    highlights: [
      '满破 255 极意属性与指数级成长曲线：突破传统 99 枷锁，支持六维满破 255 自由微调与一键极境',
      '五大神话极境候选者预设：巴兹（物理真伤）、蕾娜（圣光不灭）、法丽丝（敏捷极意）、可露儿（以太万法）与自定义神体',
      '三大神话血脉星格回路：四象水晶灵核（HP+150,000）、虚空逆熵（穿透+50%）、创世以太（伤害解禁至 999,999）',
      '巅峰诸神战力 (CP) 实时评定：高精解算综合战斗评分 (0~9,999,999 CP) 与神话 EX / 半神 SSS 阶级',
      '满破极境认证方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的极境神体认证文档',
      'Godot 4.6 LTS 底层实机展台：新增 transcendence_growth_evaluator.gd 战力评定引擎源码展台'
    ],
    relatedLinks: [
      { label: '角色与怪物属性推演', path: '/vble/attributes', icon: '👑' },
      { label: '武器装备模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-summons-celestial-astral-descent-studio-2026-10-28',
    version: 'v2.2.258',
    date: '2026-10-28',
    title: '太古神明契约共鸣与全息幻兽降临推演工坊重磅实装',
    category: 'system',
    categoryName: '召唤演进',
    icon: '🐉',
    tagType: 'success',
    description: '深度重构升级 SummonsView 幻兽与召唤神殿导览门户：全新上线奢华苍穹横幅标章与神明降临工坊直达锚点；核心专区重磅实装【太古神明契约共鸣与全息幻兽降临推演工坊】（Astral Descent Studio），全面覆盖巴哈姆特、利维亚桑、奥丁、不死鸟、泰坦、伊芙利特、希瓦、拉姆、巨石魔兵、卡邦库尔、希尔德拉与卡托布雷帕斯太古神明；支持主位神兽与副位连续魔双神共鸣连携、四大召唤使者选派（可露儿、蕾娜、法丽丝、巴兹）、四种神圣圣物镶嵌（贤者法杖、星之圣环、龙皇印绶、以太圣羽）以及四大终局首领受击偏振（虚无埃克斯迪斯、始源神龙、欧米茄、混沌四天王）；实时测算穿透爆发总伤、契约谐振同步率、MP 折损与团队神力结界并驱动 5 阶段降临动画；实装一键导出《太古神明契约共鸣与全息降临认证方案书》工坊与 SHA-256 安全哈希签名；底层实机代码升级为 Godot 4.6 LTS 三架构引擎展台，新增 celestial_descent_engine.gd 源码展台，对齐 VBLE Celestial Summons Matrix v2.2.258 规范。',
    highlights: [
      '远古神明全矩阵契约：收录全属性本源绝技、破坏威力、MP 基准与团队守护结界回响',
      '连续魔双神明连携共鸣模式：可自由搭配主位与副位神明，触发全元素连锁与共鸣双重穿透核爆',
      '四大统御使者与四大圣器神印：可露儿（双召唤+35%）、蕾娜（圣光治愈）、法丽丝（元素狂潮）、巴兹（破甲真伤）',
      '全息降临仪式驱动与动态战报：高精解算目标弱点偏振、同步率倍率、神圣抗性护盾与 MP 净消耗',
      '神明降临方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机降临认证方案文档',
      'Godot 4.6 LTS 三架构引擎展台：集成 summon_system.gd、odin_trial_engine.gd 与 celestial_descent_engine.gd'
    ],
    relatedLinks: [
      { label: '幻兽与召唤神殿导览', path: '/vble/summons', icon: '🐉' },
      { label: '职业体系与技能分支', path: '/vble/jobs', icon: '🛡️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vehicles-hyperdrive-warp-studio-2026-10-28',
    version: 'v2.2.257',
    date: '2026-10-28',
    title: '全地形海陆空多维跃迁与超光速折跃星舰巡航推演工坊重磅实装',
    category: 'system',
    categoryName: '载具演进',
    icon: '🛸',
    tagType: 'warning',
    description: '深度重构升级 VehiclesView 多维载具矩阵与大世界探索门户：全新上线奢华极光横幅标章与折跃工坊直达锚点；核心专区重磅实装【全地形海陆空多维跃迁与超光速折跃星舰巡航推演工坊】（Starship Warp Studio），覆盖红月近地轨道环形空间站、始源行星卡门线对流层、虚空裂隙中继引力透镜与幻影深渊海底暗物质裂谷四大超空间目的地；支持曲率能级 (Warp 1.0~9.9)、防护罩谐振偏振角 (0°~360°)、反物质燃料配比 (10%~100%) 与四大领航专家选派（希德、米德、法丽丝、巴兹）；实时解算主观跃迁耗时、时空稳定性、透镜畸变度与次元风暴率并驱动 5 阶段折跃动画；全新实装一键导出《大世界超光速星舰折跃与跨次元航行认证方案书》工坊与 SHA-256 安全哈希签名；底层实机代码升级为 Godot 4.6 LTS 三架构引擎展台，新增 starship_warp_navigator.gd 超光速曲率导航源码展台，对齐 VBLE Exploration Vehicles Matrix v2.2.257 规范。',
    highlights: [
      '四大超空间折跃坐标矩阵：覆盖红月空间站、卡门线对流层、虚空奇点透镜与深海暗物质海渊',
      '四维曲率动力与力场校准：支持 Warp 1.0~9.9 曲率调节、0°~360° 偏振防蚀力场与反物质配比',
      '四大星舰领航专家选派：希德（稳定+25%）、米德（畸变-40%）、法丽丝（风暴规避+50%）、巴兹（全能平衡）',
      '动态折跃序列动画与遥测控制台：高精解算时空稳定性、透镜畸变度、风暴概率与反物质夸克损耗',
      '折跃方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的实机折跃认证方案文档',
      'Godot 4.6 LTS 三架构引擎展台：集成 vehicle_navigation_system.gd、chocobo_breeding_system.gd 与 starship_warp_navigator.gd'
    ],
    relatedLinks: [
      { label: '多维载具探索矩阵', path: '/vble/vehicles', icon: '🛸' },
      { label: '全域大地图风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dungeon-topology-labyrinth-studio-2026-10-28',
    version: 'v2.2.256',
    date: '2026-10-28',
    title: '全域地貌拓扑四维空间解构与深渊迷宫沙盘重磅升级',
    category: 'maps',
    categoryName: '地貌演进',
    icon: '🏛️',
    tagType: 'success',
    description: '深度重构升级 DungeonsView 全域地貌拓扑与地宫导览门户：全新上线奢华极光横幅与四维空间解构标章；深化实装【多元宇宙深渊迷宫与战争迷雾密室推演工坊】（Dungeon Fog-of-War Studio），支持次元裂隙虚无核心、沉没沃尔斯水塔、分歧之塔与极北玄冰洞窟四大终极秘境的实景走格子探索、战争迷雾动态曼哈顿视距驱散、以太机关与浮空避坑；全新实装一键导出《全域地貌拓扑与深渊迷宫勘探认证方案书》工坊；底层代码升级为 Godot 4.6 LTS 双架构引擎展台，新增 procedural_labyrinth_resolver.gd A* 寻路调度器源码展台，对齐 VBLE Dungeon & Spatial Topology Matrix v2.2.256 规范。',
    highlights: [
      '全域地貌拓扑四维空间解构：全面覆盖苍穹宇宙、地表、深海、地狱冥界与终局虚无层',
      '实景 6x6 动态迷宫走格子沙盘：支持键盘箭头与触屏移动舵，实时曼哈顿半径视野驱散',
      '核心极限制约与地脉环境指标：高精测算虚空重力极化率、水下氧气损耗、两极偏振与永冻度',
      '盗贼鹰眼洞悉与风水师全息浮空：一键洞悉全图隐藏宝箱与机关，身披以太羽翼免除地面陷阱',
      '地质勘探方案书离线导出：生成带有专属编号与 SHA-256 安全哈希签名的地宫认证文档',
      'Godot 4.6 LTS 双架构引擎展台：集成 dungeon_maze_generator.gd 与 procedural_labyrinth_resolver.gd'
    ],
    relatedLinks: [
      { label: '全域地质地貌导览', path: '/vble/dungeons', icon: '🏛️' },
      { label: '支线任务与探索考据', path: '/vble/sidequests', icon: '🗺️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-tactics-elemental-resonance-burst-studio-2026-10-28',
    version: 'v2.2.255',
    date: '2026-10-28',
    title: '全息八元元素连锁共鸣与爆发极意推演沙盘重磅实装',
    category: 'system',
    categoryName: '战术演进',
    icon: '⚔️',
    tagType: 'warning',
    description: '深度重构升级 BattleTacticsView 战斗法则与机制工坊：全新实装核心专区【全息八元元素连锁共鸣与爆发极意推演沙盘】（Elemental Resonance & Burst Chain Studio）。覆盖火、冰、雷、水、风、土、圣、暗八大自然属性连锁共鸣；支持四大英雄连携指令编排（巴兹二刀流乱打、蕾娜连续魔双圣灵、法利斯水遁与金币真伤、可露儿亿万核融），联动首领弱点与连锁增幅层数（最高 4.0x 增伤），实时解算单轮爆发总伤与动态 WEAK/CRIT 跳字徽标；实装一键导出《八元元素连锁共鸣与战术方案书》工坊；底层代码升级为 Godot 4.6 LTS 双架构引擎展台，新增 elemental_combo_chain.gd 元素连锁状态机源码展台，对齐 VBLE Battle Tactics & ATB Matrix v2.2.255 规范。',
    highlights: [
      '八元自然属性相克共鸣：深度推演火冰雷水风土圣暗元素连锁与弱点穿透增幅',
      '四大英雄连携指令编排：自由配置魔法剑乱打、连续魔双圣灵、水遁影分身与巴哈姆特核爆',
      '动态跳字反馈与徽标模拟：实时演算 WEAK 弱点指示、CRIT 暴击金色描边与破限伤害总额',
      '四大经典连携预设一键套用：超导蒸发、激化过载、虚空湮灭与地崩晶化四重绝技',
      '战术连携方案书离线导出：生成包含专属编号与 SHA-256 安全哈希签名的实战方案文档',
      'Godot 4.6 LTS 双架构引擎展台：集成 battle_atb_clock.gd 与 elemental_combo_chain.gd'
    ],
    relatedLinks: [
      { label: '战斗法则与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '首领攻坚全鉴与破阵', path: '/vble/boss-tactics', icon: '👹' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sidequest-world-treasure-hunt-vault-studio-2026-10-28',
    version: 'v2.2.254',
    date: '2026-10-28',
    title: '全域时空寻宝与隐秘藏宝库推演沙盘重磅实装',
    category: 'system',
    categoryName: '探索演进',
    icon: '💎',
    tagType: 'warning',
    description: '深度重构升级 SidequestsView 支线全域考据与探索工坊：全新实装第十四大史诗专区【全域时空寻宝与隐秘藏宝库推演沙盘】（World Treasure Hunt & Secret Vault Excavation Studio）。支持孤岛沉船幽灵宝库、蜃气楼古塔隐秘商铺、龙之颈竞技场地下金库与远古海底沉眠神殿四大隐秘地脉探秘；深度联动四大专家职能加成（盗贼大师、时空魔导士、吟游大诗人、驯兽魔兽使）与四大专属勘探圣器工具；高精模拟五阶段发掘时序（地脉以太定位、封印结界解构、暗刺陷阱回避、密码主锁破解、神兵打包撤离）；实装一键导出《支线时空寻宝与隐秘藏宝库勘探认证凭证》工坊；底层代码升级为 Godot 4.6 LTS 双架构引擎展台，新增 treasure_hunt_excavator.gd 寻宝调度器源码展台，对齐 VBLE Sidequests & Secrets Matrix v2.2.254 规范。',
    highlights: [
      '四大隐秘藏宝秘境发掘：覆盖孤岛幽灵沉船、蜃气楼幻境古塔、龙之颈决斗裂谷与深海神殿',
      '先锋职能与勘探圣器配给：自由指派盗贼大师、时空法师、吟游诗人并装备万能秘钥与以太罗盘',
      '动态五阶段发掘时序引擎：实时演算地脉共鸣、结界破除、守卫策略（潜行/强攻/安抚/收买）与撤离',
      '绝版神兵战利品原子结算：即时掉落诸神之黄昏、星界缎带真品、龙之髭硬鞭与创世神枪瓦尔哈拉',
      '寻宝勘探凭证离线导出：生成带有专属编号与 SHA-256 安全哈希签名的史诗探宝认证文档',
      'Godot 4.6 LTS 双架构引擎展台：集成 rift_expedition_dispatcher.gd 与 treasure_hunt_excavator.gd'
    ],
    relatedLinks: [
      { label: '支线任务与探索考据', path: '/vble/sidequests', icon: '🗺️' },
      { label: '全域地质地貌导览', path: '/vble/dungeons', icon: '🏛️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-story-multi-ending-destiny-matrix-studio-2026-10-28',
    version: 'v2.2.253',
    date: '2026-10-28',
    title: '七大终焉宿命归宿与真结局推演沙盘重磅实装',
    category: 'system',
    categoryName: '剧情演进',
    icon: '👑',
    tagType: 'warning',
    description: '深度重构升级 StoryView 史诗编年史工坊：全新实装第五大核心模式【七大终焉宿命归宿与真结局推演沙盘】（Multi-Ending Destiny Matrix & True Ending Studio）。联动光暗同伴生还率、12太古封印神兵解封数、最终决战虚空奇点稳定度、欧米茄与神龙双神讨伐状态以及始源白皮书真理洞察度，解算七大终焉世界线收敛归宿（真·四灵破晓神话、暗黑虚空永劫封印、飞空艇游历四海、贤者隐世传承、孤星陨落决绝破局、双界分裂寂静长夜、太古逆熵终极超越）；提供六大快速因果预设套用与一键导出《史诗终焉宿命与真结局推演凭证》工坊；底层状态机升级为 Godot 4.6 LTS 双架构展台，新增 ending_destiny_resolver.gd 宿命判定算法源码展台，对齐 VBLE Story & Chronicle Matrix v2.2.253 规范。',
    highlights: [
      '七大终局世界线收敛矩阵：全域推演真结局神话、英雄悲歌牺牲、飞空艇自由探险与太古超脱',
      '五维因果核心调谐控制台：同伴生还率、12神兵封印、奇点稳定性、双神讨伐与学者白皮书矩阵',
      '动态宿命因果评分仪表板：实时测算 0~1000 宿命评分，四维因果流速状态柱与终局达成契合率',
      '六大经典世界线快速预设：一键装载四灵破晓、虚空封印、天际远航、卡纳克法典与弑神逆熵',
      '终焉宿命凭证离线导出：生成带有专属编号与 SHA-256 安全哈希签名的史诗终章认证文档',
      'Godot 4.6 LTS 双架构状态机：集成 story_timeline_manager.gd 与 ending_destiny_resolver.gd'
    ],
    relatedLinks: [
      { label: '史诗编年史与终焉结局', path: '/vble/story', icon: '📖' },
      { label: '首领攻坚全鉴与终焉破阵', path: '/vble/boss-tactics', icon: '👹' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boss-tactics-stagger-enrage-synergy-studio-2026-10-28',
    version: 'v2.2.252',
    date: '2026-10-28',
    title: '全息四阶段狂暴破盾与团队战术连携解算沙盘重磅实装',
    category: 'system',
    categoryName: '战术演进',
    icon: '⚡',
    tagType: 'warning',
    description: '深度重构升级 BossTacticsView 首领攻坚全鉴与终焉破阵工坊：全新实装第五大核心专区【全息四阶段狂暴破盾与团队战术连携解算沙盘】（Boss Enrage Stagger & Tactical Synergy Studio），模拟真龙王神龙、古代兵器欧米茄、终焉新埃克斯迪斯与奥丁进入狂暴读条阶段的绝对护盾机制；支持巴兹、蕾娜、法利斯、可露儿四大契约英雄攻坚指令并发编排（魔法剑雷牙乱打、连续魔双圣灵、金币狂掷真伤与巴哈姆特核爆），动态解算弱点破盾达成率、倒计时阈值耗时与灭团判定，并在破盾后触发 8 秒 200% 易伤虚弱窗口；实装一键导出《史诗首领狂暴破盾与团队战术连携方案书》工坊；底层代码升级双架构视图，新增 boss_stagger_enrage_resolver.gd 破盾状态机源码展台，对齐 VBLE Boss & Raid Tactics Matrix v2.2.252 规范。',
    highlights: [
      '四大终极首领狂暴破盾模拟：覆盖神龙海啸、欧米茄过载自爆、埃克斯迪斯大爆炸与奥丁斩铁剑',
      '四主角战术动作并发编排器：自由组合魔法剑八连击、连续魔加速、金币真伤与巴哈姆特核爆',
      '破盾进度与易伤虚弱动态解算：实时测算单轮总输出、弱点加成、耗时竞速与 8 秒 200% 易伤虚弱态',
      '三大极限绝境破盾战术套用：支持神龙海啸瞬反破盾、欧米茄自爆阻断与虚空大爆炸压制',
      '首领破盾攻坚方案书一键导出：实时生成包含 SHA-256 安全哈希的离线攻坚方案认证文本',
      'Godot 4.6 LTS 双架构引擎展台：集成 boss_tactics_battle.gd 与 boss_stagger_enrage_resolver.gd'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴与机制指南', path: '/vble/boss-tactics', icon: '👹' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-gallery-hdr-color-grading-lut-studio-2026-10-28',
    version: 'v2.2.251',
    date: '2026-10-28',
    title: '全色调 HDR 光影分级与 ACES 电影调色管线沙盘重磅实装',
    category: 'system',
    categoryName: '画廊演进',
    icon: '🎨',
    tagType: 'success',
    description: '深度重构升级 GalleryView 视觉画廊与着色器工坊：全新实装第六大核心专区【全色调 HDR 光影分级与动态调色沙盘】（Cinematic Color Grading & LUT Pipeline Studio），支持曝光度补偿 (Exposure Bias)、白平衡色温 (Kelvin 3200K~7800K)、动态对比度、色彩饱和度与 ACES 电影胶片曲线解算；搭载实时色彩直方图估算波形（高光、中间调、暗部波峰分布）；集成四大官方大师电影级调色预设（太古晨曦暖金、深渊虚空冰蓝冷暗、雷霆炼狱锐利高饱和、静止纪元经典黑白胶片）；实装一键导出《全色调 HDR 光影分级与电影调色配置文件》工坊；底层代码升级双架构视图，新增 color_grading_post_process.gd 后处理着色器控制器源码展台，对齐 VBLE Visual & VFX Matrix v2.2.251 规范。',
    highlights: [
      '后处理全色调光影分级引擎：支持曝光补偿、Kelvin色温、对比度与饱和度无极调优',
      '动态三色直方图波形解算：实时剖析高光、中间调、暗部阴影分布占比与曝光溢出监测',
      '四大电影级 LUT 官方预设：覆盖太古晨曦、深渊虚空、雷霆炼狱与静止纪元经典风格',
      'ACES 电影色调映射与胶片颗粒：还原电影感软滚降低高光过曝，呈现极致层次与细腻质感',
      '调色方案配置文件一键安全导出：实时生成包含 SHA-256 安全哈希的离线调色配置认证文本',
      'Godot 4.6 LTS 双架构引擎展台：集成 vfx_particle_controller.gd 与 color_grading_post_process.gd'
    ],
    relatedLinks: [
      { label: '实机画廊与光影沙盘', path: '/vble/gallery', icon: '🎨' },
      { label: '系统架构与底层调度', path: '/vble/systems', icon: '⚙️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-celestial-singularity-rift-seal-studio-2026-10-28',
    version: 'v2.2.250',
    date: '2026-10-28',
    title: '四阶引力奇点坍缩推演与次元裂隙封印沙盘重磅实装',
    category: 'system',
    categoryName: '天体演进',
    icon: '🪐',
    tagType: 'warning',
    description: '深度重构升级 CelestialView 虚空天体与引力工坊：全新实装第五大核心专区【四阶引力奇点坍缩推演与次元裂隙封印沙盘】（Void Gravitational Singularity & Rift Seal Studio），推演虚空城堡核心终焉奇点的四阶段坍缩进化进程（空间畸变地磁偏转、黑洞吸积盘引力潮汐、事件视界高能粒子喷流、太古奇点绝对坍缩）；支持风、水、火、土四大始源水晶引力对冲锚独立百分比微频调谐，实时解算裂隙封印稳定度、混沌侵蚀暗伤与奇点存续寿命；实装一键导出《四阶引力奇点坍缩推演与次元裂隙封印方案书》工坊；底层代码升级双架构视图，新增 singularity_collapse_resolver.gd 奇点解析引擎源码展台，对齐 VBLE Void & Celestial Matrix v2.2.250 规范。',
    highlights: [
      '四阶引力奇点坍缩全景推演：覆盖空间畸变、黑洞潮汐、事件视界喷流与终焉绝对坍缩',
      '四大始源水晶引力对冲锚调谐：支持风/水/火/土四大晶核阻尼消散率与板块地核对冲调节',
      '次元裂隙封印稳定度动态解算：高精推演受击混沌暗伤衰减、ATB时滞弥补与视界存续寿命',
      '三大极限天象情境一键套用：支持绝对锁闭稳态、三阶粒子喷流抗压演练与四阶终焉崩解危机',
      '奇点封印方案证书一键安全导出：实时生成包含 SHA-256 安全哈希的离线封印演算认证文本',
      'Godot 4.6 LTS 双架构引擎展台：集成 celestial_gravity.gd 与 singularity_collapse_resolver.gd'
    ],
    relatedLinks: [
      { label: '虚空天体与引力沙盘', path: '/vble/celestial', icon: '🪐' },
      { label: '秘境地城与迷宫拓扑', path: '/vble/dungeons', icon: '🏰' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-jobs-freelancer-mastery-abp-farming-matrix-2026-10-28',
    version: 'v2.2.249',
    date: '2026-10-28',
    title: '自由人极意双职业特性继承与ABP挂机推演沙盘重磅实装',
    category: 'system',
    categoryName: '职业极意',
    icon: '💎',
    tagType: 'success',
    description: '深度重构升级 JobsView 职业转职与能力继承工坊：全新实装第四大核心沙盘【自由人极意被动继承与ABP挂机推演沙盘】（Freelancer Mastery & ABP Farm Matrix），全息模拟最终幻想5代自由人(Freelancer)与模仿士(Mime)的核心极意法则；支持巴兹、蕾娜、加拉夫、法利斯、可露儿五大主角初始微差六维与核心水晶职业精通勾选池；自动汇集已精通职业的最高力量、敏捷、体力、魔力峰值加成，并零槽位损耗常驻继承二刀流、白刃抓箭、警戒、反击、调合、连续魔等全系固有特权；实装四大经典挂机刷点（卡纳克地穴、沉没沃鲁斯塔水银软泥怪、次元裂隙瀑布红龙、最终虚无圣殿）与辅助装备加成效率推演；实装一键导出《自由人极意职业精通认证与ABP挂机方案书》工坊；底层代码升级双架构视图，新增 job_system.gd 与 freelancer_passive_resolver.gd 极意解析引擎，对齐 VBLE Job & Inheritance Matrix v2.2.249 规范。',
    highlights: [
      '自由人与模仿士终极素体解算：精准模拟原作最高六维峰值汇聚算法与常驻被动继承',
      '核心水晶职业精通名录：覆盖武僧/忍者/武士/游侠/时魔等全职业 ABP 与四维加成',
      '四大预设大师流派一键套用：支持全职大满贯、物理破限宗师、至高魔导天尊与疾风神偷',
      '四大经典挂机刷点实测推演：推演卡纳克/沉没沃鲁斯塔水银软泥怪/次元瀑布挂机耗时与收益',
      '职业极意认证令一键安全导出：实时生成包含 SHA-256 安全哈希的离线极意方案认证文本',
      'Godot 4.6 LTS 双架构引擎展台：集成 job_system.gd 与 freelancer_passive_resolver.gd 源码'
    ],
    relatedLinks: [
      { label: '职业转职与能力继承', path: '/vble/jobs', icon: '💎' },
      { label: '神装锻造与远古神兵', path: '/vble/equipment', icon: '🗡️' },
      { label: '单机档案与版本资讯', path: '/vble/news', icon: '📢' }
    ]
  },
  {
    id: 'up-news-patch-manifest-save-migration-lab-2026-10-28',
    version: 'v2.2.248',
    date: '2026-10-28',
    title: '单机资讯中心第五模式升级、版本热更清单与离线单机存档无损迁徙沙盘实装',
    category: 'system',
    categoryName: '架构演进',
    icon: '📦',
    tagType: 'success',
    description: '深度重构升级 NewsView 资讯中心：重磅实装第五大核心交互模式【版本热更补丁清单与单机存档无损迁徙沙盘】（Patch & Savefile Migration Lab），系统化追踪从 v1.0.0 到 v2.2.248 全生命周期架构二进制增量补丁包与全量 SHA-256 哈希完整性；支持旧版单机存档向前兼容结构升级、字段自动补全与无损升阶验签，提供 100% 幂等修复保障（绝不损坏既有等级与金币）；新增一键导出《版本热更补丁与单机存档迁徙审计证书》工坊；底层代码升级双架构视图，新增 save_migration_patch_resolver.gd 单机存档向前兼容解析引擎，对齐 VBLE Bulletin & Save Migration Matrix v2.2.248 规范。',
    highlights: [
      '全生命周期二进制差量补丁清单：全景追踪核心系统增量包体大小与 SHA-256 安全哈希',
      '旧版单机存档向前无损迁徙机：高精模拟从 v1.0.0/v2.0.120/v2.2.210 升阶至最新 v2.2.248',
      '结构字段幂等自动注入补齐：安全补齐库扎神兵、八色彩尾、马厩血统与奥丁试炼旗标',
      '存档迁徙安全审计证书一键导出：实时生成包含 SHA-256 安全哈希的离线迁徙审计凭证文本',
      'Godot 4.6 LTS 双架构引擎实装：新增 save_migration_patch_resolver.gd 存档校验引擎源码展台'
    ],
    relatedLinks: [
      { label: '单机档案与版本资讯', path: '/vble/news', icon: '📢' },
      { label: '宏观经济与调合工坊', path: '/vble/economy', icon: '⚗️' },
      { label: '最新开发演进记录', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-summons-covenant-odin-trial-expansion-2026-10-28',
    version: 'v2.2.247',
    date: '2026-10-28',
    title: '神兽契约大典升级、奥丁60秒斩铁限时试炼双战术拓展与契约凭证导出实装',
    category: 'system',
    categoryName: '幻兽演进',
    icon: '🐉',
    tagType: 'warning',
    description: '深度重构升级 SummonsView 幻兽与召唤神殿工坊：奥丁 60 秒限时斩铁试炼沙盘全面扩容，除二刀流乱打、魔法剑核爆与巴哈姆特亿万核爆外，全新实装【时魔道士·连续魔双重星陨狂轰】（Dual Meteor）与【游侠·与一神弓圣光穿甲射击】（Yoichi Shot）两大禁术输出链路；全新实装一键导出《神兽全契约认证与奥丁斩铁试炼通关凭证》工坊；底层代码升级双架构视图，新增 odin_trial_engine.gd 倒计时与斩铁全灭判定引擎，对齐 VBLE Summoning & Resonance Matrix v2.2.247 规范。',
    highlights: [
      '奥丁 60 秒限时斩铁试炼双禁术实装：新增时魔道士连续魔陨石与游侠与一神弓穿甲箭',
      '神兽契约认证与通关凭证一键导出：实时生成包含 SHA-256 安全哈希的全套神明凭证文本',
      '神印共鸣属性上限超维破界：深度推演 3 柱神印组合，突破 99999 极限伤害壁垒',
      'Godot 4.6 LTS 双架构引擎实装：新增 odin_trial_engine.gd 60秒倒计时与斩铁剑灭团算法展台'
    ],
    relatedLinks: [
      { label: '幻兽与召唤神殿', path: '/vble/summons', icon: '🐉' },
      { label: '职业水晶矩阵', path: '/vble/jobs', icon: '🔮' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-vehicles-chocobo-genetics-breeding-lab-2026-10-28',
    version: 'v2.2.246',
    date: '2026-10-28',
    title: '多维载具矩阵升级、陆行鸟全色谱基因杂交育种工坊与谱系凭证导出重磅实装',
    category: 'system',
    categoryName: '载具演进',
    icon: '🐣',
    tagType: 'success',
    description: '深度重构升级 VehiclesView 多维载具工坊：全面实装【陆行鸟全色谱基因杂交与血统育成工坊】（Chocobo Genetics & Breeding Lab），全量收录黄、蓝、黑、红、白、金全系六大陆行鸟血统基因图谱；支持父代（Sire ♂）与母代（Dam ♀）自由染色体配对，实装基萨尔野菜、希鲁奇斯圣果、卡拉卡坚果与芝奥坚果四大太古催化补剂；高精解算黑陆行鸟与特等红陆行鸟结合下高达 85% 概率破卵诞生海陆空星全地形【黄金陆行鸟 (Gold Chocobo)】神话质变，巡航极速飙升至 180 km/h，绝对穿透深海浅滩、绝壁雪山与熔岩毒沼；实装一键导出《陆行鸟血统基因谱系契约书》；引擎代码升级双架构视图，实装 chocobo_breeding_system.gd 基因变异算法，对齐 VBLE Navigation & Breeding Matrix v2.2.246 规范。',
    highlights: [
      '全色谱六大陆行鸟血统基因图谱：黄、蓝、黑、红、白与黄金陆行鸟全属性收录与马厩储量管理',
      '四维太古坚果营养催化矩阵：实装基萨尔草、卡拉卡坚果、希鲁奇斯圣果与芝奥坚果突变加成',
      '子代杂交表型实机推演沙盘：高精预测黄金突变率、巡航极速、地形通行权限与全员常驻极意天赋',
      '陆行鸟血统基因谱系契约书导出：实时生成包含 SHA-256 安全哈希的全套马厩谱系加密证书',
      'Godot 4.6 LTS 双架构引擎实装：新增 chocobo_breeding_system.gd 变异判定与孵化算法展台'
    ],
    relatedLinks: [
      { label: '多维载具矩阵与航行探索', path: '/vble/vehicles', icon: '🛸' },
      { label: '大地图与世界风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '宏观经济与调合工坊', path: '/vble/economy', icon: '⚗️' }
    ]
  },
  {
    id: 'up-economy-hermit-cave-tail-awakening-studio-2026-10-28',
    version: 'v2.2.245',
    date: '2026-10-28',
    title: '宏观经济调合工坊全面升级、隐士洞窟八彩尾巴实机契约觉醒沙盘与凭证导出重磅实装',
    category: 'system',
    categoryName: '经济调合',
    icon: '🦊',
    tagType: 'warning',
    description: '深度重构升级 EconomyView 宏观经济与药剂师工坊：全面实装【七色尾巴隐士洞窟兑换与太古觉醒推演沙盘】（Hermit Cave Tail Awakening & Trade Studio），全息支持粉色尾巴、红色尾巴、金色尾巴、蓝色尾巴、黄色尾巴、绿色尾巴、灰色尾巴与黑色尾巴八大极罕素材随身仓储模拟；首创伪随机实机掉落演算机，支持月面地下溪谷布丁公主 1/64 极罕掉落单抽与十连刷模拟；全量实装始祖契约、灵魂共鸣与太古超越 MAX 三阶神兵觉醒突破，动态解算各阶阿克塞尔匕首、瓦尔哈拉圣剑、嗜血长枪与究极之刃综合战力评级与专属神技；新增一键导出《隐士洞窟太古尾巴契约兑换凭证》工坊；底层代码升级双架构视图，新增 tail_exchange_system.gd 核心掉落与觉醒引擎，对齐 VBLE Economy Matrix v2.2.245 规范。',
    highlights: [
      '隐士洞窟八大极罕彩尾全域仓储模拟：支持粉、红、金、蓝、黄、绿、灰、黑八大尾巴自由调配',
      '首创魔物伪随机掉落演算机：高精模拟布丁公主 1/64 极罕爆率，支持单次与十连连刷掷骰',
      '三阶契约神兵太古觉醒大典：始祖契约、灵魂共鸣与太古超越 MAX 阶梯式解锁暴击与时空极意',
      '太古尾巴契约凭证一键导出：实时生成包含 SHA-256 安全哈希的全套神兵契约结存加密文本',
      'Godot 4.6 LTS 双架构引擎实装：新增 tail_exchange_system.gd 掉落校验与契约换算源码展台'
    ],
    relatedLinks: [
      { label: '宏观经济与调合工坊', path: '/vble/economy', icon: '⚗️' },
      { label: '神装锻造与远古神兵', path: '/vble/equipment', icon: '🗡️' },
      { label: '全域跨维度检索', path: '/vble/search', icon: '🔍' }
    ]
  },
  {
    id: 'up-equipment-kuzar-12-weapons-rapid-fire-combo-2026-10-28',
    version: 'v2.2.244',
    date: '2026-10-28',
    title: '库扎封印城太古神兵全域收录、二刀流魔法剑8连击实装与多首领伤害推演工坊重磅实装',
    category: 'system',
    categoryName: '装备演进',
    icon: '🗡️',
    tagType: 'warning',
    description: '深度重构升级 EquipmentView 神兵矩阵与二刀流推演工坊：全量补齐封印之城库扎全部 12 柄太古圣兵（王者之剑、正宗、神圣之枪、贤者法杖、佐助之刀、与一之弓、符文破坏之斧、大地共鸣之铃、炎狱魔兽之鞭、阿波罗竖琴、贤者生息圣杖、刺客暗影短剑），并完备三阶孔位开光与七色尾巴觉醒神技；二刀流双持与魔法剑乱打工坊全新实装力量属性滑块（STR 10~120）与四大靶标受击首领切换（原野木桩、机械欧米茄、深渊神龙、虚空艾克斯迪斯），动态适配弱点属性倍率与防御穿透；实装【8连击乱打实机时钟出招流动态模拟器】与【二刀流伤害推演报告一键导出工坊】；同步对齐 equipment_stats_resolver.gd 伤害结算引擎。',
    highlights: [
      '库扎封印城太古神兵全量收录：补齐符文斧、大地铃、炎狱鞭、阿波罗琴、贤者圣杖与刺客刃',
      '七色尾巴三阶孔位开光觉醒大典：每把圣兵均赋予对应稀有彩尾第二专属被动特技与属性加持',
      '二刀流双持多首领实战靶标模拟：支持木桩、欧米茄、神龙与艾克斯迪斯弱点属性与双防自动推演',
      '8连击极意乱打出招流动态模拟：高精模拟主副手交替出招时序、25%暴击判定与实时总输出结算',
      '伤害推演报告一键全量导出：支持一键复制武器搭配、附魔、STR面板、护甲与终极爆发伤害报告'
    ],
    relatedLinks: [
      { label: '神装锻造与远古神兵', path: '/vble/equipment', icon: '🗡️' },
      { label: '配装模拟器工坊', path: '/vble/armory', icon: '🛡️' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-search-omni-inverted-index-hyper-graph-2026-10-28',
    version: 'v2.2.243',
    date: '2026-10-28',
    title: '全域数据库索引超维拓展、白皮书与载具全量倒排索引及跨系统深度关联图谱重磅实装',
    category: 'system',
    categoryName: '检索演进',
    icon: '🔍',
    tagType: 'success',
    description: '深度重构升级 SearchView 全域跨维度检索工坊：索引范围全面升阶扩容，除魔物首领、秘境地城、神兵装备、职业矩阵、英雄传记、幻兽契约、调合药剂与史诗支线外，全新将【多维载具矩阵】（陆行鸟/蒸汽火力船/黑隼飞空艇/月之巨鲸）、【十七卷核心架构白皮书】与【魔法秘术】全字段完整纳入倒排索引缓存，实现全站 12 大系统超 350+ 条目毫秒级毫发无遗模糊检索；全域词条三维深度关联图谱演练沙盘全新扩充宝箱真龙王·神龙（大海啸与珊瑚戒指对策）、虚空邪树·艾克斯迪斯（大十字与连续魔陨石）与至高超越神兵【诸神之黄昏】（面板攻击+180与圣光核爆追加）三大核心拓扑网状节点树；同步对齐 omni_database_search.gd 索引算法规范版本至 v2.2.243。',
    highlights: [
      '子系统全域倒排索引覆蔽：首度纳入载具矩阵、十七卷白皮书与魔法秘术全字段毫秒检索',
      '三维深度关联图谱沙盘实体扩充：新增真龙王神龙、虚空邪树艾克斯迪斯与诸神之黄昏三大核心拓扑',
      '全系统词条关联度评分与因果链：清晰推演神兵解封来源、狂暴机制防御对策与职业终极配置解',
      '热门检索推荐词自适应扩容：新增诸神黄昏、白皮书与飞空艇热搜词，一键直通焦点关联图谱',
      '检索内核版本全量对齐：SearchView 全面升阶至 VBLE Search Engine v2.2.243 官方正式稳定版'
    ],
    relatedLinks: [
      { label: '全域数据库检索工坊', path: '/vble/search', icon: '🔍' },
      { label: '核心架构白皮书文库', path: '/vble/docs', icon: '📚' },
      { label: '多维载具与巡航沙盘', path: '/vble/vehicles', icon: '🛸' }
    ]
  },
  {
    id: 'up-docs-layered-spec-matrix-architecture-catalog-2026-10-28',
    version: 'v2.2.242',
    date: '2026-10-28',
    title: '十七卷架构白皮书五层依赖拓扑模型与规范全景大纲导出工坊重磅实装',
    category: 'system',
    categoryName: '文档架构',
    icon: '📚',
    tagType: 'info',
    description: '深度重构升级 DocsView 十七卷架构白皮书大典：全新实装【十七卷架构五层依赖模型与实机导航】（Layered Spec Matrix），结构化拆解叙事编年层、关卡地貌层、战斗数值层、职业导师层与神兵底层五大层级，提供各白皮书与前端互动沙盘的双向拓扑映射；全面升级架构依赖拓扑沙盘算法，支持世界圣经、地下城拓扑、神兵经济、多维载具、底层系统架构与虚空天体深度多维上下游依赖链推演；实装【十七卷白皮书架构全景大纲一键导出工坊】，支持一键生成全量技术规范标准目录；同步修正文档阅读器与底层注册引擎规范版本号至 v2.2.242。',
    highlights: [
      '五层架构依赖模型微卡片网格：全景俯瞰叙事、关卡、战斗、成长与底层 17 卷技术规范分布',
      '全景多维拓扑链条演算升级：全面覆盖世界圣经、地下城、神兵经济、载具矩阵与系统架构总线',
      '十七卷白皮书架构大纲一键导出：一键复制全量卷册编号、分类、概述与核心模块标准清单',
      '动态类别过滤器自适应扩容：基于 17 卷白皮书自动衍生 12 大技术领域，精准检索架构条目',
      '规范引擎版本全量同步对齐：DocsView 全面升阶至 vble spec v2.2.242 官方正式稳定版'
    ],
    relatedLinks: [
      { label: '核心架构白皮书文库', path: '/vble/docs', icon: '📚' },
      { label: '系统架构与底层调度', path: '/vble/systems', icon: '⚙️' },
      { label: '全域数据库检索工坊', path: '/vble/search', icon: '🔍' }
    ]
  },
  {
    id: 'up-download-mirror-benchmark-sha256-receipt-2026-10-28',
    version: 'v2.2.241',
    date: '2026-10-28',
    title: '网盘分流实时测速、最优链路优选沙盘与 SHA-256 安全验证证书工坊重磅实装',
    category: 'system',
    categoryName: '客户端演进',
    icon: '⚡',
    tagType: 'warning',
    description: '深度重构升级 DownloadView 客户端下载与环境诊断中心：全面同步最新 v2.2.241 官方稳定发行版包体 Manifest。全新实装【网盘分流实时测速与最优链路推荐沙盘】（CDN & Mirror Health Matrix），支持一键并发模拟探测 123云盘、阿里云盘、夸克网盘与百度网盘四大渠道节点直连延迟 (Ping)、满速下载带宽预估与网络稳定性，智能标记最优通道；实装【官方 SHA-256 安全验证证书导出工坊】，支持一键生成并导出全平台加密审计报告；引擎源码专区扩展双架构视图，除原生 ClientBootloader 启动器外，新增 sha256_verifier_utility.gd 离线包体流式哈希验签与断点校验修复脚本；同步修正 HomeView 主门户全量广播标识。',
    highlights: [
      '四大网盘直连测速沙盘：并发测试 123云盘/阿里云/夸克/百度节点延迟、带宽预估与网络稳定性',
      '智能最优分流通道决策：动态标识平均延迟 18ms 的免客户端免登录极速通道，助力极速开玩',
      '官方 SHA-256 安全验证证书导出：一键生成全平台标准指纹认证报告，零广告零后门单机保障',
      '双引擎源码规范全景覆盖：集成 client_bootloader.gd 启动内核与 sha256_verifier_utility.gd 验签脚本',
      '主门户与全平台版本号全量同步：HomeView、DownloadView 全面升阶至 v2.2.241 官方正式稳定版'
    ],
    relatedLinks: [
      { label: '客户端下载与环境诊断', path: '/vble/download', icon: '📥' },
      { label: '最新更新日志全景', path: '/vble/updates', icon: '🔄' },
      { label: '系统架构与底层调度', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-systems-godot-architecture-dsp-profiler-2026-10-28',
    version: 'v2.2.240',
    date: '2026-10-28',
    title: 'Godot 4.6 LTS 引擎子系统拓扑、帧预算剖析与音频 DSP 工坊重磅实装',
    category: 'system',
    categoryName: '架构演进',
    icon: '⚙️',
    tagType: 'info',
    description: '深度重构升级 SystemsView 引擎底层架构全景：全新实装【Godot 4.6 LTS 引擎子系统拓扑、帧预算剖析与音频 DSP 工坊】（Engine Architecture Studio）。高精推演 Godot 引擎主循环时钟时序：实时剖析 60 FPS (16.6ms) 帧预算在游戏逻辑与魔物 AI (2.1ms)、A*寻路与物理碰撞 (1.4ms)、Shader/TileMap 渲染与 DrawCalls (4.8ms)、音频 DSP 与混响 (0.6ms) 四大阶段的分帧调度模型；支持一键开启百人同屏核爆高压极限压力测试；实装 5 路音频总线 DSP 滤波器矩阵，支持菜单暂停 800Hz 低通滤波、沉没塔深海卷积混响与战前等功率淡化无极调谐；严谨对齐 Godot 4.6 LTS engine_subsystem_orchestrator.gd 与 audio_dsp_bus_matrix.gd 底层架构。',
    highlights: [
      '60FPS 帧预算彩条与动态诊断：实时剖析逻辑、物理、渲染、音频四阶段耗时与 VSync 闲置余量',
      '极限高压负载演练切换：一键注入 100 敌方同屏与全屏粒子核爆，检验分帧削峰器 (TimeSlicer)',
      '5 路音频总线 DSP 低通调谐：支持 Master/BGM 增益无极调节与 400Hz~20000Hz 截止频率滑块',
      '经典声学情境一键切换：菜单暂停 800Hz 闷音阻隔、洞窟湿音卷积混响与战前等功率交叉淡化',
      'Godot 4.6 底层架构契约对齐：无缝衔接 engine_subsystem_orchestrator.gd 与 audio_dsp_bus_matrix.gd'
    ],
    relatedLinks: [
      { label: '引擎架构与系统解析', path: '/vble/systems', icon: '⚙️' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '复古着色器与画廊滤镜', path: '/vble/gallery', icon: '🖼️' }
    ]
  },
  {
    id: 'up-battle-tactics-atb-clock-combo-studio-2026-10-28',
    version: 'v2.2.239',
    date: '2026-10-28',
    title: '实机 ATB 动态时钟、加速缓慢时滞与多段连招连锁推演工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚡',
    tagType: 'success',
    description: '深度重构升级 BattleTacticsView 战斗法则与机制全书：全新实装【实机 ATB 动态时钟、加速缓慢时滞与多段连招连锁推演工坊】（ATB & Combo Reaction Studio）。高精度推演 Godot 引擎战斗时序驱动：模拟队伍 4 大英雄与虚空首领敏捷速度与蓄力槽，支持一键切换【急速 (Haste 1.5x)】、【迟缓 (Slow 0.5x)】与【停滞 (Stop 0x)】时滞状态，实时响应 100% 待命就绪与指令结算；内置二刀流魔法剑核爆乱打（8段无视防御）、连续魔陨石轰顶、龙骑跳跃避险圣枪贯穿等经典神级连招伤害公式推演；严谨对齐 Godot 4.6 LTS battle_atb_clock.gd、battle_timeline.gd 与 battle_combo_resolver.gd 战斗时序内核。',
    highlights: [
      '五体动态行动轴时钟推演：黎川、卫珩、茜罗、昼隐与虚空审判者时序实时蓄力与出栈',
      '加速缓慢与停滞时滞倍率引擎：支持一键加持 Haste 1.5x / Slow 0.5x 动态影响蓄力速率',
      '待命就绪青白呼吸光环与结算：满格自动触发脉冲呼吸，支持一键出栈执行指令重置',
      '经典四大神级连招试算器：实装魔法剑核爆乱打、连续魔双重陨石与+99攻战歌爆发计算',
      'Godot 4.6 底层战斗时钟契约对齐：无缝衔接 battle_atb_clock.gd 与 battle_timeline.gd'
    ],
    relatedLinks: [
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '职业大师与双职构筑', path: '/vble/jobs', icon: '🛡️' },
      { label: '魔物全典与战术图鉴', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-sidequests-rift-expedition-legendary-armory-2026-10-28',
    version: 'v2.2.238',
    date: '2026-10-28',
    title: '世界时空裂隙委托派遣与远古神兵封印解禁工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🌌',
    tagType: 'warning',
    description: '深度重构升级 SidequestsView 支线任务与探索全书：全新实装【世界时空裂隙委托派遣与远古神兵封印解禁工坊】（Rift Expedition & Legendary Armory Studio）。支持玩家调度队伍深入蜃气楼沙漠流沙塔、幻影森林秘境、机械废都欧米茄兵工厂与虚无核心裂隙中枢 4 大裂隙层级；动态指派圣骑士、盗贼、黑魔道士、召唤士队长职能与探宝罗盘、时空帐篷、圣灵药水探索物资，实时推演探索深潜度与战利品结算；同步实装孤岛金字塔圣兵解禁殿堂，基于四大远古石板收集数量（每块赋予 3 点额度）交互式解禁王者之剑、正宗、佐助之刀、神圣之枪、毁灭之斧等传奇神兵；严谨对齐 Godot 4.6 LTS rift_expedition_dispatcher.gd 与 legendary_seal_breaker.gd 状态机。',
    highlights: [
      '四大时空裂隙层级探险队列：支持沙漠塔、幻影森林、机械废都与虚无中枢阶梯式探索派遣',
      '队长职能与物资战略配给：圣骑士生还、盗贼摸金加权、法师破障与探宝罗盘速度倍增联动',
      '远古圣兵封印金字塔殿堂：王者之剑、正宗、佐助之刀、圣枪等神器交互式逐阶解封',
      '石板额度动态约束计算器：严密遵循每块远古石板解禁 3 件武器契约法则，支持一键配满额度',
      'Godot 4.6 底层跨维派遣契约对齐：无缝衔接 rift_expedition_dispatcher.gd 与 legendary_seal_breaker.gd'
    ],
    relatedLinks: [
      { label: '支线任务与探索全书', path: '/vble/sidequests', icon: '📜' },
      { label: '神装锻造与远古神兵', path: '/vble/equipment', icon: '⚔️' },
      { label: '地下迷宫与深渊裂隙', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-monsters-ai-decision-tree-drop-radar-lab-2026-10-28',
    version: 'v2.2.237',
    date: '2026-10-28',
    title: '魔物全息 AI 仇恨行动树、弱点抗性雷达与战利品概率工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👾',
    tagType: 'error',
    description: '深度重构升级 MonstersView 深渊魔物全典：全新实装【魔物全息 AI 仇恨行动树、弱点抗性雷达与掉落物概率工坊】（Monster AI & Drop Probability Studio）。内置虚空邪树·艾克斯迪斯、宝箱神龙·真龙王、古代灭绝兵器·欧米茄、多头灾厄龙·提亚马特与极荒兽王·贝希摩斯 5 大代表性首领与霸主魔物标本；深度揭示魔物血线阶段转换（100%~1% 四阶段绝灭）与仇恨模式（最高DPS、最虚弱残血、施法治疗压制、混沌随机）；实装八元属性偏振雷达（弱点2.0x/吸收/无效/反射/半减）与黄金战术指南；集成盗贼偷盗（盗贼护腕加权）与 10 连战刷取掉落模拟器；并严谨对齐 Godot 4.6 LTS monster_ai_combat_resolver.gd 战斗决策状态机。',
    highlights: [
      '五大终极首领标本预设：艾克斯迪斯、真神龙、古代机甲欧米茄、多头龙与兽王贝希摩斯',
      '血线阶梯与仇恨决策树：根据 HP% 实时推演三阶段法术崩解、死前陨石天谴与超新星龙息',
      '八元属性克制与反射雷达：直观标定火冰雷水风地圣暗抗性分布，提供魔法剑与召唤兽对策',
      '盗贼偷盗与10连战掉落沙盘：模拟盗贼护腕 1.5x 加权盗取绝版神器源氏之铠与欧米茄装甲徽记',
      'Godot 4.6 底层 AI 决策契约对齐：无缝衔接 monster_ai_combat_resolver.gd 仇恨轮询与反击树'
    ],
    relatedLinks: [
      { label: '魔物全典与战术图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '神兵锻造与战利品工坊', path: '/vble/equipment', icon: '🗡️' }
    ]
  },
  {
    id: 'up-characters-destiny-resonance-limit-break-lab-2026-10-28',
    version: 'v2.2.236',
    date: '2026-10-28',
    title: '宿命星盘共鸣与极限突破神威联携演练工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🌟',
    tagType: 'info',
    description: '深度重构升级 CharactersView 英雄传记与宿命大殿：全新实装【宿命星盘共鸣与极限突破神威联携演练工坊】（Destiny Resonance & Limit Break Studio）。支持在光之战士黎川、卫珩、茜罗、昼隐与暗之战士纳哈特、澄月、刃歌、夜织等核心主角间自由调整出战 4 人战术小队；动态探测小队内部的【晨辉战誓】、【光暗双子星】、【血脉誓约】、【双生秘法】与【龙裔古契】等多维羁绊网络并评定 Lv.1~5 共振等级；实时演算光系暴击、暗系以太抗性与连击触发加权；并支持一键激发【神威四重奏】四段式终极极限技连锁与 99,999 破限爆发回放；严谨对齐 Godot 4.6 LTS destiny_bond_chain_resolver.gd 战斗连携内核。',
    highlights: [
      '自由编排 4 人出战小队：黎川、卫珩、茜罗、昼隐等 8 位光暗英雄支持战位无缝循环替换',
      '小队羁绊共振矩阵计算器：实时探测双子星宿命组合，动态激活 Lv.1~5 小队增益法则',
      '四阶极限突破神威连携推演：破甲斩击、圣盾力场、以太颂歌与虚空千刃杀四阶段时序爆发',
      '全屏破限必杀回响：实时演算 99,999 极限暴击创伤与全屏粒子视效触发回响',
      'Godot 4.6 底层连携内核对齐：无缝衔接 destiny_bond_chain_resolver.gd 战斗羁绊状态机'
    ],
    relatedLinks: [
      { label: '英雄传记与潜能沙盘', path: '/vble/characters', icon: '👥' },
      { label: '职业大师与双职构筑', path: '/vble/jobs', icon: '🛡️' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-teachings-blue-magic-learning-lab-2026-10-28',
    version: 'v2.2.235',
    date: '2026-10-28',
    title: '青魔法实战受击领悟与魔兽使操纵推演工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🎯',
    tagType: 'success',
    description: '深度重构升级 TeachingsView 秘传绝技研习院：全新实装【青魔法实战受击领悟与魔兽使操纵推演工坊】（Blue Magic Learning & Beast Control Studio）。高精推演青魔道士核心拟态法则：白风（需魔兽使操纵鸟妖反施）、强力守护（需控制坚甲海龟）、等级5即死（角色等级需为5的整数倍）、赤红自爆（肉身硬抗且HP>0存活）、哥布林重拳与微型导弹等经典技能；支持动态配置受测者等级（Lv.1~99）、HP健康度与【学习】被动状态；实装一键受击判读、生还条件裁决与青魔法魔导全典激活机制；并严谨对齐 Godot 4.6 LTS blue_magic_learning_system.gd 受击捕获内核。',
    highlights: [
      '四大经典拟态机制高精推演：肉身受击生还（HP>0）、魔兽使【操纵】强控、等级倍数命中与自爆硬抗',
      '六大代表性野外魔物实机沙盘：狂风鸟妖、坚甲巨海龟、古代死灵法师、赤红爆弹怪、机械火枪与哥布林拳师',
      '等级倍数命中与免疫判定：模拟 Lv.5 即死命中 Lv.25 / Lv.30 及非 5 倍数判定 MISS 机制',
      '青魔法魔导全典刻录回响：战斗中实时判读技能习得状态，即时入库青魔魔法名录',
      'Godot 4.6 底层拟态捕获内核对齐：无缝衔接 blue_magic_learning_system.gd 事件监听与 VFX 触发'
    ],
    relatedLinks: [
      { label: '秘传绝技与青魔法', path: '/vble/teachings', icon: '✨' },
      { label: '魔物与高阶悬赏', path: '/vble/monsters', icon: '👾' },
      { label: '职业大师与双职构筑', path: '/vble/jobs', icon: '🛡️' }
    ]
  },
  {
    id: 'up-jobs-dual-class-synergy-studio-2026-10-28',
    version: 'v2.2.234',
    date: '2026-10-28',
    title: '双职业构筑搭配与技能连锁共鸣工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🔮',
    tagType: 'info',
    description: '深度重构升级 JobsView 职业转职与特技谱系：全新实装【双职业构筑搭配与技能连锁共鸣工坊】（Dual-Class Synergy Studio）。支持自由组合主修职业（Primary Job，决定体质基底与装备范畴）、副修战斗指令槽（!Command Slot，装备忍者二刀流、魔剑附魔、猎人乱打、赤魔连续魔、药剂师调合、龙骑高空跳跃、侍金钱镖等已精通神技）与被动共鸣特性槽（武僧反击、骑士守护、双手持、盗贼警惕等）；实时解算一回合爆发峰值倍率（Burst Multiplier 2.5x ~ 10.0x）、ATB 充能加速度补正与综合生存评级；提供四大官方大师巅峰流派一键套用与一键单回合连招实机推演；并严谨对齐 Godot 4.6 LTS dual_class_synergy_resolver.gd 双职业指令分发内核。',
    highlights: [
      '主副双职业三柱石构筑矩阵：主修基础 + 副修 !Command 指令 + 被动共鸣特性槽自由搭配',
      '四大官方巅峰大师流派一键导入：神速附魔二刀流、灭世双重召唤、乱打破防四连斩与不灭调合龙骑',
      '战斗效能综合动态算力屏：实时推演一回合爆发倍率、ATB 充能加速度、生存评级与 MP 循环续航',
      '实机单回合连招推演回放：一键触发技能连锁打击，模拟 99999 伤害峰值与状态判定',
      'Godot 4.6 底层指令分发内核对齐：无缝衔接 dual_class_synergy_resolver.gd 战斗指令映射'
    ],
    relatedLinks: [
      { label: '职业大师与双职构筑', path: '/vble/jobs', icon: '🛡️' },
      { label: '战斗战术与机制指南', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '数值修正与实机推演', path: '/vble/modifier', icon: '⚙️' }
    ]
  },
  {
    id: 'up-gallery-retro-pixel-crt-shader-studio-2026-10-28',
    version: 'v2.2.233',
    date: '2026-10-28',
    title: '复古像素 CRT 显像管与色差滤镜仿真实验室重磅实装',
    category: 'ui',
    categoryName: '实机演进',
    icon: '📺',
    tagType: 'warning',
    description: '深度重构升级 GalleryView 美术画廊与视听大殿：全新实装【复古像素 CRT 显像管与色差滤镜仿真实验室】（Retro CRT Shader Studio）。高精仿真 90 年代黄金像素时代的索尼特丽珑 PVM 监视器、街机大屁股机台、便携液晶 Game Boy DMG 掌机与 4K 纯净原画 4 大经典滤镜预设；开放扫描线密度（Scanlines 0~100%）、RGB 棱镜色差分离（Chromatic Aberration 0~12px）、边缘暗角深度（Vignette 0~100%）、荧光粉泛光辉光（Phosphor Glow Bloom）与球面桶形几何失真（Barrel Distortion）等 6 维着色器 Uniforms 无极调谐；支持游戏实机场景高清样张即时切换比对；并严谨对齐 Godot 4.6 LTS crt_retro_shader.gdshader 后处理着色器内核。',
    highlights: [
      '四大黄金复古滤镜预设：索尼特丽珑 PVM、街机机台、便携液晶掌机与现代 4K 纯净原画',
      '六大着色器参数无极调优：高频动态扫描线、RGB 棱镜分离、暗角深度、荧光粉余辉与桶形失真',
      '实机像素画面即时比对：内置回合制战斗、世界大地图与飞空艇巡航样张一键套用比对',
      '沉浸式复古机壳视窗：经典 CRT 工业设计外壳、指示灯与操作旋钮设计，视效与怀旧感拉满',
      'Godot 4.6 底层后处理内核对齐：无缝衔接 crt_retro_shader.gdshader 极低算力开销管线'
    ],
    relatedLinks: [
      { label: '美术画廊与视效沙盘', path: '/vble/gallery', icon: '🎨' },
      { label: '系统架构与渲染管线', path: '/vble/systems', icon: '⚡' },
      { label: '世界场景与城镇名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-scenes-settlement-dialogue-studio-2026-10-28',
    version: 'v2.2.232',
    date: '2026-10-28',
    title: '世界城镇全景漫游与分支剧情对白派遣工坊重磅实装',
    category: 'npc',
    categoryName: '实机演进',
    icon: '🏛️',
    tagType: 'success',
    description: '深度重构升级 ScenesView 全域世界场景与城镇名录：全新实装【世界城镇全景漫游与分支剧情对白派遣工坊】（Settlement Dialogue Studio）。集成城镇五大核心设施交互沙盘（喧嚣酒馆古典钢琴试炼、旅馆投宿夜宿长谈回忆、商会军械库神装检视、陆行鸟厩舍黄/黑陆行鸟大地图无遇敌高速巡航、王座大殿呈报水晶异常与申领藏宝阁通行批文）；全方位模拟古典钢琴大师晋级之路与终极乐章【英雄之歌 (Hero Song)】领悟机制；实装具有声望成长（Reputation）与分支奖励回响的多分支 NPC 对白决策模型；并严谨对齐 Godot 4.6 LTS settlement_dialogue_dispatcher.gd 城镇对白与任务状态机内核。',
    highlights: [
      '五大核心设施交互沙盘：酒馆抚琴、旅馆长夜眠息、商会检视、陆行鸟双骑与王殿呈递报告',
      '古典钢琴大师晋级之路：逐级弹奏图尔村、卡纳克港口至终焉幻影小镇，领悟究极神曲【英雄之歌】',
      '声望驱动多分支 NPC 对白系统：与学者、吟游诗人、城防卫队长对话博弈，触发不同态度与奖励回响',
      '陆行鸟巡航体验：支持普通黄陆行鸟与飞翔黑陆行鸟自由调遣，大地图探索免除魔物袭扰',
      'Godot 4.6 底层对白内核对齐：无缝衔接 settlement_dialogue_dispatcher.gd 对白树与事件分发'
    ],
    relatedLinks: [
      { label: '世界场景与城镇名录', path: '/vble/scenes', icon: '🏘️' },
      { label: '全域地貌与迷宫工坊', path: '/vble/dungeons', icon: '🏰' },
      { label: '主线剧情 44 节拍雷达', path: '/vble/story', icon: '🧭' }
    ]
  },
  {
    id: 'up-dungeons-multiverse-rift-fog-navigator-studio-2026-10-28',
    version: 'v2.2.231',
    date: '2026-10-28',
    title: '多元宇宙裂隙深渊迷宫与战争迷雾密室推演工坊重磅实装',
    category: 'maps',
    categoryName: '实机演进',
    icon: '🌌',
    tagType: 'info',
    description: '深度重构升级 DungeonsView 全域地貌拓扑大典：全新实装【多元宇宙裂隙深渊迷宫与战争迷雾密室推演工坊】（Dungeon Fog-of-War Studio）。支持在次元裂隙·虚无之城核心、沉没的沃尔斯水之塔、双生分歧之塔与极北玄冰洞窟 4 大特色地宫之间自由跃迁；深度仿真 6×6 战争迷雾 (Fog of War) 曼哈顿视野动态驱散；实装键盘光标与虚拟方向舵自由步进、落穴/毒沼/深渊恶魔动态陷阱损伤、盗贼【敏锐破妄鹰眼】全息显影、风水师【全息浮空术】免疫落穴机制，以及沃尔斯塔 420s 水下氧气竞速压制与终焉传送门解除封印时序；并严谨对齐 Godot 4.6 LTS dungeon_maze_generator.gd 迷宫拓扑与 TileMapLayer 烘焙内核。',
    highlights: [
      '四大终极地宫实机沙盘：自由跃迁虚无之城、沉没水塔、双生分歧之塔与极北玄冰洞窟',
      '动态战争迷雾 (Fog of War) 系统：以玩家为中心实时曼哈顿半径视野驱散与探索度百分比演算',
      '特技战术互动机制：支持盗贼敏锐鹰眼全图探宝、风水师全息浮空免疫陷阱与落穴伤害',
      '极限环境压力实时演算：沉没沃尔斯塔 420 秒动态水下氧气损耗、窒息扣血与以太晶核解禁门禁',
      'Godot 4.6 底层拓扑内核对齐：无缝衔接 dungeon_maze_generator.gd TileMapLayer 与 A* 路径架构'
    ],
    relatedLinks: [
      { label: '全域地貌与迷宫工坊', path: '/vble/dungeons', icon: '🏰' },
      { label: '世界场景与城镇 NPC', path: '/vble/scenes', icon: '🏘️' },
      { label: '首领战术与机制指南', path: '/vble/boss-tactics', icon: '🛡️' }
    ]
  },
  {
    id: 'up-economy-mirage-auction-zeninage-studio-2026-10-28',
    version: 'v2.2.230',
    date: '2026-10-28',
    title: '蜃楼黑市秘密拍卖行与武士金钱镖(Zeninage)破甲算力工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚗️',
    tagType: 'warning',
    description: '深度重构升级 EconomyView 宏观经济与调合工坊：全新实装【蜃楼小镇秘密拍卖行】（Mirage Auction House），上线洋葱头盔、王者之剑锻造圣典、星际飞空艇龙骨图与精金黑铁原矿等 4 大绝版神器标的，提供实时加价、NPC 举牌博弈与落槌竞拍交互；全新打造【武士金钱镖 (Zeninage) 伤害算力工坊】，基于角色等级与抛洒金币额度精确解算破甲真实伤害与斩杀轮次，直观呈现每 100 Gil 转化真实伤害系数；并严谨对齐 Godot 4.6 LTS alchemist_mix_system.gd 经济结算内核。',
    highlights: [
      '蜃楼黑市秘密拍卖行：实时竞拍洋葱头盔与飞空艇龙骨图纸，体验与黑市贵族博弈与一锤定音',
      '武士金钱镖真实伤害解算器：无视一切物防与魔抗，输入等级与金币额度即时计算单体与群怪真实创伤',
      '金币伤害转化效率方程：详细拆解 (Lv+10)*(Gil/100)*1.5 数值公式，速通终极首领必备策略',
      'Godot 4.6 底层经济内核对齐：无缝匹配 alchemist_mix_system.gd 调合与金币结算机制'
    ],
    relatedLinks: [
      { label: '宏观经济与黑市拍卖', path: '/vble/economy', icon: '⚗️' },
      { label: '道具大典与调合', path: '/vble/items', icon: '🧪' },
      { label: '职业大师谱系', path: '/vble/jobs', icon: '🛡️' }
    ]
  },
  {
    id: 'up-celestial-dual-moon-convergence-studio-2026-10-28',
    version: 'v2.2.229',
    date: '2026-10-28',
    title: '双月潮汐引力汇聚、红月狂战/青月圣辉相位推演工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🪐',
    tagType: 'info',
    description: '深度重构升级 CelestialView 虚空天体大殿：全新实装【双月潮汐引力汇聚与红月/青之月相位推演工坊】（Dual-Moon Convergence Studio），高精复刻赤红血月（露纳利安狂怒暴击法则）与蔚蓝圣月（始源晶石慈悲结界）的天体动力学轨道；支持 0°~360° 双月会合相位角无极拖拽与公转动画演示，快捷载入【红月近地点 (暴击+50%/流血破防)】、【青之月满月 (神愈翻倍/MP消耗减半)】与【双月大日食奇点湮灭 (无视防御全屏99999破限)】三大天象预设；实时演算潮汐引力 G 值、以太通量极化与全球战场环境法则覆写；并严谨对齐 Godot 4.6 LTS celestial_gravity.gd 引力场物理内核。',
    highlights: [
      '双月相位角天体动力学推演器：支持 0°~360° 自由调节，实时计算重力加速度 G 值（0.65G ~ 2.50G）与空间潮汐流速',
      '三大史诗宏观天象预设：一键载入赤红血月狂怒极化、青之月满月圣辉结界与双月大日蚀奇点湮灭',
      '全球战场法则动态覆写：模拟天幕变化对物理暴击率、火/暗属性强化、圣灵恢复量与以太风暴的全面加权',
      'Godot 4.6 底层天象内核对齐：无缝衔接 celestial_gravity.gd 潮汐阻尼与奇点坍缩机制'
    ],
    relatedLinks: [
      { label: '虚空天体与双月工坊', path: '/vble/celestial', icon: '🪐' },
      { label: '大世界全域场景', path: '/vble/scenes', icon: '🗺️' },
      { label: '首领攻坚战术', path: '/vble/boss-tactics', icon: '👹' }
    ]
  },
  {
    id: 'up-boss-tactics-timeline-enrage-studio-2026-10-28',
    version: 'v2.2.228',
    date: '2026-10-28',
    title: '首领多阶段机制伤害轴、狂暴倒计时推演沙盘与大桥死斗全景实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👹',
    tagType: 'error',
    description: '深度重构升级 BossTacticsView 首领攻坚全鉴：全新实装【首领多阶段机制轴与狂暴倒计时推演工坊】（Boss Timeline Studio），支持高精度复盘新·埃克斯迪斯、神龙、古代兵器欧米茄与大桥死斗吉尔伽美什的秒级出招时序轴；实机演练 0 秒抢手大海啸珊瑚戒指吸收帧、宇宙大爆炸全异常缎带规避判定帧、欧米茄雷剑乱打反制规避、以及狂暴硬灭团倒计时应对对策；支持 0~80s 无级时间轴拖拽与一键播放，并严谨对齐 Godot 4.6 LTS boss_tactics_battle.gd 机制判定树。',
    highlights: [
      '四大史诗首领秒级机制时间轴：可视化呈现新·埃克斯迪斯、神龙、欧米茄与吉尔伽美什的关键出招节点',
      '黄金反制窗口与灭团预警：智能标记宇宙大爆炸、开局大海啸、自毁过载与伪·Excalipoor拔刀滑稽时刻',
      '时间轴动态推演播放器：支持 0.5s 步进高精播放与节点快速跳转，实时解算当前时刻危险等级与战术对策',
      'Godot 4.6 底层首领攻坚内核对齐：无缝衔接 boss_tactics_battle.gd 阶段转换与全灭机制信号'
    ],
    relatedLinks: [
      { label: '首领攻坚与机制轴', path: '/vble/boss-tactics', icon: '👹' },
      { label: '战斗战术推演', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '魔物全谱系图鉴', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-vehicles-modular-airship-warp-studio-2026-10-28',
    version: 'v2.2.227',
    date: '2026-10-28',
    title: '魔导飞空艇模块化动力改装与折跃航线自动巡航推演工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🛸',
    tagType: 'success',
    description: '深度重构升级 VehiclesView 载具矩阵大殿：全新实装【魔导飞空艇模块化动力改装与折跃巡航工坊】（Airship Warp Studio），支持自由选配以太涡轮/反引力核心/虚无次元折跃核等 4 阶动力引擎、深海声呐/以太波雷达、以及精金防冲板/宇宙加压生命维持舱；打造【全域航线自动巡航推演器】，支持在泰空王国、卡尔纳克港、沉没沃鲁斯塔、次元裂隙与双月停泊台之间规划航路，实时测算航程物理距离、极速耗时与 100% 绝对免遇敌隐匿状态；并严谨对齐 Godot 4.6 LTS vehicle_navigation_system.gd 航行碰撞与空间维度内核。',
    highlights: [
      '魔导飞空艇模块化改装：自由搭载以太涡轮、反重力悬停核心与虚无次元折跃核，极速提升至最高 6.0x 音速巡航',
      '全域航线航路规划推演器：支持地表海陆、深海海沟与双月宇宙星际跨维度选港，自动计算距离与飞抵耗时',
      '高保真自动巡航动画与日志：可视化巡航进度百分比，实时广播点火、提速、避障与反引力锚定全流程',
      'Godot 4.6 底层航行内核对齐：无缝匹配 vehicle_navigation_system.gd 遇敌屏蔽与全地形降落安全窗算法'
    ],
    relatedLinks: [
      { label: '载具矩阵与折跃工坊', path: '/vble/vehicles', icon: '🛸' },
      { label: '大世界全域场景', path: '/vble/scenes', icon: '🗺️' },
      { label: '首领战术推演', path: '/vble/boss-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-summons-covenant-resonance-odin-60s-trial-2026-10-28',
    version: 'v2.2.226',
    date: '2026-10-28',
    title: '神印契约觉醒共鸣工坊与奥丁60秒限时斩铁试炼推演沙盘重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🐉',
    tagType: 'info',
    description: '深度重构升级 SummonsView 幻兽与召唤神殿：全新实装【神印契约觉醒与多重共鸣工坊】（Covenant Resonance Studio），支持自由镶嵌巴哈姆特核爆、奥丁天威、不死鸟金羽、利维亚桑沧海等 12 柱专属神印（Signet Crests），模拟四阶太古觉醒、伤害上限突破 99999、全元素伤害加成与终极奥义合成；全新打造【奥丁 60 秒限时斩铁试炼推演沙盘】（Odin 60s DPS Check），高精度重现 60 秒生死倒计时、二刀流乱打与魔法剑核爆实时爆发斩杀、以及超时被 99999 斩铁剑全灭的真实机制。',
    highlights: [
      '神印契约觉醒工坊：支持自由镶嵌 3 柱神印本源印绶，解锁伤害上限突破至 99999 与全队复活预言',
      '太古四阶觉醒阶位解算：初醒、通神、极意与太古归一，实时计算战力评分、元素加成与行动流速',
      '奥丁 60 秒限时试炼推演沙盘：高保真实装 60s 倒计时、17,000 HP 斩杀判定与 99999 斩铁剑灭队机制',
      'Godot 4.6 底层召唤内核对齐：无缝衔接 summon_system.gd 真实物理真实法术伤害公式'
    ],
    relatedLinks: [
      { label: '召唤神殿与神印工坊', path: '/vble/summons', icon: '🐉' },
      { label: '首领机制指南', path: '/vble/boss-tactics', icon: '⚔️' },
      { label: '职业大师矩阵', path: '/vble/jobs', icon: '🛡️' }
    ]
  },
  {
    id: 'up-items-chemist-mix-alchemy-studio-2026-10-28',
    version: 'v2.2.225',
    date: '2026-10-28',
    title: '药剂师即时调合反应炉、太古神方秘典与炼成工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚗️',
    tagType: 'success',
    description: '深度重构升级 ItemsView 道具大典：全新实装第四维核心标签【药剂师调合与秘药炼成工坊】（Chemist Mix Studio）；打造交互式【即时调合反应炉】（Live Potion Synthesis Reactor），支持恢复药、以太药、圣灵药、凤凰尾羽、圣水、龙之牙与暗之物质等核心耗材双向无缝组合；全量收录太古神方秘典（巨人之药、龙之力量、祝福之吻、暗黑吐息 9999 固定核爆、暗黑灵药 1HP 抽离等）；支持分类筛选、一键载入反应炉并在队伍中实机演练；并严谨对齐 Godot 4.6 LTS item_mix_alchemy_system.gd 调合内核源码。',
    highlights: [
      '药剂师即时调合反应炉：任意选取双元基础原料，实时计算破限增益、毁灭伤害与战术定位',
      '经典调合神方秘典：全景归纳巨人之药 (最大 HP 翻倍突破 9999)、龙之力量 (实时等级 +20)、祝福之吻与暗黑吐息',
      '战术分类检索与一键载入：支持按破限增益、神圣净化、毁灭打击与逆转控制快捷过滤并载入反应炉',
      'Godot 4.6 底层调合内核对齐：内置 item_mix_alchemy_system.gd 源码并支持一键查阅'
    ],
    relatedLinks: [
      { label: '道具大典与调合工坊', path: '/vble/items', icon: '⚗️' },
      { label: '职业大师谱系', path: '/vble/jobs', icon: '🛡️' },
      { label: '战斗战术推演', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-attributes-atb-flow-stat-softcap-studio-2026-10-28',
    version: 'v2.2.224',
    date: '2026-10-28',
    title: '实机实时 ATB 行动条推演工坊与六维属性软上限断点矩阵重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⏱️',
    tagType: 'info',
    description: '深度重构升级 AttributesView 属性量化大典：全新实装【实机实时 ATB 行动条推演工坊】（Real-Time ATB Gauge Simulator），模拟圣骑士、白魔导士、狂战士、暗影忍者与自定义参战位在 1~255 敏捷下的行动充能流转，支持时空加速(Haste 2.0x)、时空减速(Slow 0.5x)与多倍速自由调节；全新收录【六维属性软上限与边际收益递减断点大典】（Stat Caps & Breakpoints Matrix），明晰力量、敏捷、体力、魔力、精神、幸运突破 99/160/255 极限后的真实数值衰减与破限算法；并完整对齐 Godot 4.6 LTS atb_gauge_resolver.gd 战斗量表解算内核源码。',
    highlights: [
      '实机实时 ATB 行动条模拟演练：可视化 50ms 高频驱动动态量表，直观对比不同敏捷与加速减速状态下的出手顺序',
      '六维属性软上限断点矩阵：详细披露 99/160/255 阶梯衰减法则、免伤阶梯与禁咒核爆法术穿透算法',
      '自定义参战位敏捷无极滑块：支持 1~255 敏捷实时拖拽测试，满槽耗时精确计算至 0.01 秒',
      'Godot 4.6 底层战斗内核对齐：内置 atb_gauge_resolver.gd 源码并支持一键查阅'
    ],
    relatedLinks: [
      { label: '属性器与ATB工坊', path: '/vble/attributes', icon: '⏱️' },
      { label: '战斗战术推演', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: 'GM修改器沙盒', path: '/vble/modifier', icon: '🛠️' }
    ]
  },
  {
    id: 'up-download-webcrypto-hash-verifier-diagnostic-2026-10-28',
    version: 'v2.2.223',
    date: '2026-10-28',
    title: '全平台客户端发布、Web Crypto 安全哈希校验与硬件诊断工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🛡️',
    tagType: 'success',
    description: '深度重构升级 DownloadView 客户端发布大厅：全景集成 Windows 64位纯净版、macOS Apple Silicon 原生包、Linux / Steam Deck 专版及 Android 触控版离线包规格清单；全新实装基于浏览器端 Web Crypto 原生 API 的【SHA-256 离线安全哈希校验器】（Package Integrity Studio），支持文件拖拽零上传秒级计算哈希指纹，并与官方发布基准清单双向比对防篡改；全新实装【设备软硬件环境探测与兼容度评估】（Hardware Diagnostic），实时检测 GPU 渲染器、屏幕高刷 DPI 与 Gamepad 手柄接入状态；并深度对齐 Godot 4.6 LTS client_bootloader.gd 离线启动加载与多平台自适应调度内核源码。',
    highlights: [
      '浏览器端 Web Crypto SHA-256 校验器：利用原生硬件加速在浏览器内存中直接计算文件指纹，零数据上传，安全防篡改',
      '官方多平台发布清单与哈希公示：Windows / macOS / Linux / Steam Deck 独立运行包 SHA-256 指纹一键复制比对',
      '设备软硬件实时诊断：自适应探测操作系统、屏幕分辨率高刷比、WebGL 2.0 / GPU 渲染架构与 Gamepad 热插拔',
      'Godot 4.6 离线单机启动内核：实装 client_bootloader.gd 架构规范，自适应调度 DirectX 12 / Metal 3 / Vulkan 渲染后端'
    ],
    relatedLinks: [
      { label: '客户端发布与哈希校验', path: '/vble/download', icon: '📥' },
      { label: '系统架构白皮书', path: '/vble/docs', icon: '📜' },
      { label: '最新功能路线图', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-news-event-radar-community-qa-2026-10-28',
    version: 'v2.2.222',
    date: '2026-10-28',
    title: '单机档案资讯中心、离线周期活动雷达与问答交流所重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '📢',
    tagType: 'info',
    description: '深度重构升级 NewsView 资讯中心门户：全景收录官方单机档案与全分类攻略指南；全新实装离线单机周期活动与版本发布雷达（Event Radar Studio），模拟深渊竞技场狂欢周、次元裂隙尾巴寻宝热潮与米西迪亚双倍以太研修节；开放官方架构答疑与单机探索留言板（Community Q&A），支持玩家本地提交心得、点赞与导出问答；并实装 Godot 4.x game_event_bulletin_manager.gd 离线日历事件广播管理器。',
    highlights: [
      '离线单机周期活动雷达：基于本地系统时钟智能判定周末深渊狂欢、月初尾巴热潮与双倍以太研修节',
      '官方问答与探索留言板：针对神龙海啸珊瑚戒指、欧米茄乱打雷剑、巨人之药调合公式等高频难点提供权威解答',
      '全分类单机档案文献：涵盖版本、攻略、世界风土、单机特权、更新公告与路线规划，支持分页与关键词检索',
      'Godot 4.x 核心引擎代码对齐：内置 game_event_bulletin_manager.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '资讯与活动雷达', path: '/vble/news', icon: '📢' },
      { label: '首领机制指南', path: '/vble/boss-tactics', icon: '⚔️' },
      { label: '功能规划路线图', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-home-twenty-subsystems-matrix-2026-10-28',
    version: 'v2.2.221',
    date: '2026-10-28',
    title: '官方门户首页全新升级与核心子系统全域矩阵导航重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🏛️',
    tagType: 'info',
    description: '深度重构升级 HomeView 官方主门户：同步最新 v2.2.221 正式版发布广播与离线桌面端版本号；全面实装【游戏机制沙盘与子系统全矩阵导航】（Core Subsystems Matrix），覆盖白皮书、全地形载具、召唤兽、世界首领、虚空引力、宏观经济、着色画廊、英雄成长、全域索引、四大纪元、史诗编年、秘传青魔、GM修改器、神兵二刀流、配装模拟、底层系统、全域场景、地下城、魔物图鉴与28职业矩阵，一键无缝直通各核心工坊。',
    highlights: [
      '核心子系统全矩阵导航：聚合官方全部 机制沙盘与工坊，提供结构化标签与直达跳转',
      '主门户广播与版本号全量同步：对齐最新 v2.2.221 离线桌面端规范，全面展示四大纪元演进成果',
      '跨系统联动枢纽打通：支持从首页直达白皮书文库、双持二刀流工坊、GM修改器与青魔法拟态图鉴',
      '全设备端响应式视觉优化：PC/平板/移动端均保持高对比度与无抖动丝滑体验'
    ],
    relatedLinks: [
      { label: '门户首页矩阵', path: '/vble', icon: '🏛️' },
      { label: '架构白皮书文库', path: '/vble/docs', icon: '📜' },
      { label: '功能规划路线图', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-equipment-dual-wield-awakening-studio-2026-10-28',
    version: 'v2.2.220',
    date: '2026-10-28',
    title: '至高神兵矩阵、二刀流伤害工坊与太古开光系统重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🗡️',
    tagType: 'info',
    description: '深度重构升级 EquipmentView 神兵矩阵门户：全面呈现至高超越神兵【诸神之黄昏 (Ragnarok)】与封印之城太古圣器；全新实装二刀流主副手双持伤害工坊（Dual-Wield Simulator），模拟主副武器面板合成、魔法剑附魔（核爆/闪雷/神圣/吸血）与 8 连击乱打总爆发；拓展封印神兵太古开光与稀有尾巴符文孔位镶嵌；并实装 Godot 4.x equipment_stats_resolver.gd 属性守恒解析引擎。',
    highlights: [
      '至高超越神兵展台：详述诸神之黄昏斩杀机制、神龙守护宝箱解封与纳哈特始源进化【终焉诸神之黄昏·改】',
      '二刀流双持与魔法剑乱打工坊：自由配置主副手武器、魔法剑附魔与敌方护甲，动态推演右手、左手单发与 8 连击总爆发',
      '太古封印神兵二次开光：收录艾斯卡利巴、正宗、圣枪、佐助之刀等，展示镶嵌七色尾巴激活的二阶觉醒被动特技',
      '装备加算守恒规范实现：对齐 EQUIPMENT_STAT_BONUS.md，实现 max_hp 与 max_mp 穿脱无损还原机制',
      'Godot 4.x 核心引擎代码对齐：内置 equipment_stats_resolver.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '神兵与二刀流', path: '/vble/equipment', icon: '🗡️' },
      { label: '配装模拟器', path: '/vble/armory', icon: '🛡️' },
      { label: '宏观经济与尾巴', path: '/vble/economy', icon: '🦚' }
    ]
  },
  {
    id: 'up-gm-modifier-memory-patch-studio-2026-10-28',
    version: 'v2.2.219',
    date: '2026-10-28',
    title: '全域属性修改器与GM内存补丁控制台沙盘重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🛠️',
    tagType: 'info',
    description: '深度重构升级 ModifierView GM 属性修改器门户：全域支持角色 1~255 级完全无上限成长曲线与初始六维点数直接编辑；全新实装 GM 内存锁定补丁沙盘（Memory Patch & God Mode Sandbox），支持模拟生命/法力锁死、一击必杀 99999、幽灵穿墙与十六进制 RAM 快照实时监视；内置 Action Replay 金手指与 Godot CLI 作弊代码生成器；并实装 Godot 4.x gm_debugger_console.gd 波浪键控制台单例。',
    highlights: [
      '1~255级全域无上限数值修改：自由微调初始点数与每级成长步进，输入期望血量/力量即可逆向解算目标等级',
      'GM 内存锁定补丁沙盘：涵盖无限生命 (NOP)、无限魔力、一击必杀 99999、穿墙模式与 16 倍经验狂飙',
      '十六进制 RAM 快照仿真监视器：动态映射当前等级、HP/MP 与六维属性在底层内存结构体中的 Byte 序列',
      'Action Replay 金手指生成器：一键生成全员锁死代码、稀有尾巴 99 个全填装指令与场景秒传 CLI',
      'Godot 4.x 核心引擎代码对齐：内置 gm_debugger_console.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: 'GM 属性修改器', path: '/vble/modifier', icon: '🛠️' },
      { label: '英雄传记图鉴', path: '/vble/characters', icon: '👥' },
      { label: '配装模拟工坊', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-teachings-bluemagic-matrix-studio-2026-10-28',
    version: 'v2.2.218',
    date: '2026-10-28',
    title: '四大流派秘传研习院与青魔法拟态捕获全图鉴沙盘重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '✨',
    tagType: 'info',
    description: '深度重构升级 TeachingsView 秘传绝技研习院：全面打通勇者圣所舍身庇护法、米西迪亚高级时空禁术、东洋忍者五遁奥义与青魔法学院魔物拟态四大流派；全景实装 经典青魔法魔物捕获与拟态图鉴沙盘（Blue Magic Learning Matrix），覆盖白风、强力守护、5级致死、千针刺、水之吐息等来源魔物、出没地与肉身硬抗/操纵习得条件；并实装底层 Godot 4.x blue_magic_learning_system.gd 技能监听单例。',
    highlights: [
      '四大流派秘传绝技全典：收纳 16 部绝技卷册，展示传授导师、MP/TP消耗、施法充能速度与数值算法公式',
      '青魔法拟态捕获全图鉴沙盘：系统化解析 经典青魔法，囊括来源魔物、出没场景、魔兽使操纵要求与战术评级',
      '伤害与实战演练研习所：支持自由设定等级、攻魔敏精与目标类型（不死/机械/沙漠/Boss），实时结算伤害与结算剖析',
      '肉身受击拟态核心机制：还原经典 FF 系列【受击生还】硬核法则，只有在遭受技能命中且存活时才可领悟',
      'Godot 4.x 核心引擎代码对齐：内置 blue_magic_learning_system.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '秘传与青魔法', path: '/vble/teachings', icon: '✨' },
      { label: '职业矩阵', path: '/vble/jobs', icon: '⚔️' },
      { label: '魔物与游荡首领', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-story-causality-branching-studio-2026-10-28',
    version: 'v2.2.217',
    date: '2026-10-28',
    title: '光暗双线三十章节时空因果沙盘与44节拍雷达系统重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '📖',
    tagType: 'info',
    description: '深度重构升级 StoryView 史诗编年史门户：横跨光之队与暗之队 30 章节宏大叙事与 44 节拍实装全域雷达导航；全新实装时空因果分支推演沙盘（Timeline Causality & Branching Studio），支持模拟修女/学者营救、血誓/共鸣契约、神兵开光次序与光暗双核同调四大抉择，动态推演正统真结局、极性破晓与永夜混沌三大终局与隐藏第 31 章开启度；并实装 Godot 4.x story_timeline_manager.gd 状态机单例。',
    highlights: [
      '时空裂隙因果律推演沙盘：交互式调节四大关键剧情分支，实时预测三大终局概率走向、羁绊信任度与隐藏第31章虚空前置',
      '三十章节编年史全景呈现：涵盖始源破裂至终焉深渊，按光之队、暗之队与双界交汇分类速览首领、地城与通关奖励',
      '44 节拍主线全域雷达导航：联动 ResidentSourceRegistry 弱引用标记登记，支持现场实体坐标雷达与对白门禁状态过滤',
      '因果链条解锁成果量化：推演【创世之光·湮灭暗夜】合体极意、星海飞空艇与深渊 100 层绝境挑战前置条件',
      'Godot 4.x 核心引擎代码对齐：内置 story_timeline_manager.gd 剧情节拍与因果分支持久化源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '史诗编年与因果', path: '/vble/story', icon: '📖' },
      { label: '97处全域场景', path: '/vble/scenes', icon: '🗺️' },
      { label: '架构白皮书文库', path: '/vble/docs', icon: '📚' }
    ]
  },
  {
    id: 'up-roadmap-evolution-studio-2026-10-28',
    version: 'v2.2.216',
    date: '2026-10-28',
    title: '四大演进纪元里程碑推进轴与排期推演沙盘工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🚀',
    tagType: 'info',
    description: '深度重构升级 RoadmapView 未来功能规划门户：全景拆解从单机奠基（v1.0）至多端开放模组生态（v2.5+）的四大演进纪元；实装动态团队算力与排期推演沙盘（Sprint Velocity & Rollout Simulator），支持按周点数、重构比例与测试覆盖度推演交付周期与稳定性；开放社区 RFC 提案与心愿提交工坊，支持在线表决与 JSON 导出；并实装底层 Godot 4.x feature_pipeline_manager.gd 特性分发管线。',
    highlights: [
      '四大演进纪元全景推进轴：覆盖创世奠基、十六卷数值革新、虚空深渊视听演进与多端云生态四大阶段',
      '动态排期沙盘模拟器：交互式调节团队每周算力 (30~120 pts)、重构占比与测试覆盖，动态推演交付日期与线上崩溃风险',
      '社区 RFC 提案与心愿工坊：支持玩家与架构师在线提交架构构想，实时点赞表决并一键导出所有提案 JSON',
      '核心功能规划库全面升级：涵盖战术 Cut-in 演出、双端云存档防坏档、神兵符文附魔与 100 层深渊地狱等规划',
      'Godot 4.x 核心引擎代码对齐：内置 feature_pipeline_manager.gd 特性开关与灰度分发源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '功能规划与沙盘', path: '/vble/roadmap', icon: '🚀' },
      { label: '架构白皮书文库', path: '/vble/docs', icon: '📚' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-whitepapers-topology-studio-2026-10-28',
    version: 'v2.2.215',
    date: '2026-10-28',
    title: '十六卷核心架构白皮书规范文库与依赖拓扑沙盘工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '📚',
    tagType: 'info',
    description: '深度重构升级 DocsView 十六卷核心白皮书文库：全景展出叙事圣经、地貌拓扑、首领攻坚、职业体系、装备经济、载具矩阵与底层引擎等 16 部核心架构白皮书；构建对齐 Godot 4.x whitepaper_registry.gd 的上下游依赖拓扑与规范校验沙盘，推演各卷册规范前置母法则、下游受控模块与实机 GDScript 脚本双向绑定，并支持全本 Markdown 抽屉阅读与原始规范下载。',
    highlights: [
      '十六卷核心架构白皮书文库：覆盖 Vol.01 世界圣经至 Vol.16 调合工坊，完备收录核心设计模块与技术要点',
      '规范交叉依赖拓扑沙盘：自由选择白皮书卷册，全息推演上游前置、当前核心、下游受控模块与实机引擎代码映射',
      'GDScript 双向接口一致性审计：动态核验各卷册与 job_system.gd、atb_engine.gd、boss_tactics_battle.gd 等脚本的契合度',
      '全本 Markdown 抽屉阅读器：集成 marked 高性能渲染引擎，支持正文阅读、原始 .md 规范一键下载与社交分享',
      'Godot 4.x 核心引擎代码对齐：内置 whitepaper_registry.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '架构白皮书文库', path: '/vble/docs', icon: '📚' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-omni-search-relation-studio-2026-10-28',
    version: 'v2.2.214',
    date: '2026-10-28',
    title: '全域跨系统全字段模糊索引引擎与三维关联图谱沙盘重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🔍',
    tagType: 'info',
    description: '深度重构升级 SearchView 全域数据库检索系统：将索引范围扩充至魔物首领、秘境地宫、神兵装备、全职业矩阵、英雄传记、幻兽契约、载具、支线任务与调合药剂 子系统核心条目；构建对齐 Godot 4.x omni_database_search.gd 的倒排索引与三维深度关联图谱沙盘，支持热门推荐一键填入与跨系统关联跳转。',
    highlights: [
      '十大子系统全域倒排索引：全字段模糊匹配怪物技能、装备面板、职业被动、调合公式与支线触发地',
      '三维深度关联图谱沙盘：推演单核心词汇（如奥丁、欧米茄、巨人之药）跨越地宫、绝技、职业与机制的三维网状节点树',
      '热门高频检索词推荐：一键即搜巴哈姆特、神龙、欧米茄、斩铁剑、巨人之药、粉色尾巴等顶级热词',
      '分类多维统计标签过滤器：支持按全部、魔物、神兵、职业、英雄、地城、幻兽、调合药剂精准过滤',
      'Godot 4.x 核心引擎代码对齐：内置 omni_database_search.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '全域数据库检索', path: '/vble/search', icon: '🔍' },
      { label: '魔物与游荡首领', path: '/vble/monsters', icon: '👾' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-character-growth-studio-2026-10-28',
    version: 'v2.2.213',
    date: '2026-10-28',
    title: '英雄传记光暗宿命誓约与六维潜能转职契合度沙盘工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👥',
    tagType: 'success',
    description: '深度重构升级 CharactersView 英雄传记：全景展出晨辉光之战士（黎川、卫珩、茜罗、昼隐）与永曜暗之战士（纳哈特、澄月、夜织等）的史诗生平、名台词、极意绝技与宿命终局；构建对齐 Godot 4.x hero_stat_growth.gd 的六维潜能成长沙盘，推演角色随等级提升的 STR/AGI/VIT/MAG/SPR/LUCK 增长曲线、职业加权加乘、绝技伤害爆发与职业契合度评分，并解构光暗双子宿命羁绊图谱。',
    highlights: [
      '光暗双子英雄矩阵全景展台：收录全部英雄角色详细立绘配装、称号、宿命终局与章节登场记录',
      '六维潜能成长与转职契合度沙盘：自由配置等级 (1~99)、晶石洗练阶数、英雄之徽与濒死绝境觉醒，全息测算 HP/MP 与攻防极值',
      '极意绝技破限爆发推演：支持模拟黎川天翔闪光斩、茜罗极光敕令等专属终极杀招伤害',
      '光暗双子宿命羁绊图谱 (Dual Moon Destiny Bonds)：解构黎川与纳哈特光暗之核、卫珩与澄月血脉誓言、昼隐与夜织双生共鸣',
      'Godot 4.x 核心引擎代码对齐：内置 hero_stat_growth.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '英雄传记全鉴', path: '/vble/characters', icon: '👥' },
      { label: '全职业矩阵总览', path: '/vble/jobs', icon: '🛡️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-gallery-vfx-shader-studio-2026-10-28',
    version: 'v2.2.212',
    date: '2026-10-28',
    title: '实机画廊视觉精选与魔导粒子着色器动态调优沙盘重磅实装',
    category: 'ui',
    categoryName: '基建演进',
    icon: '🎨',
    tagType: 'info',
    description: '深度重构升级 GalleryView 实机画廊：精选展出回合制 ATB 战斗全景、广袤地貌航图、城邦商会交易、队伍属性整备与虚空空间扭曲等高清视觉切片；构建对齐 Godot 4.x vfx_particle_controller.gd 的魔导粒子着色器调优沙盘，推演粒子发射密度、HDR 辉光 Bloom、屏幕折射扭曲与显卡渲染帧率负载，并解构三大渲染管线架构图谱。',
    highlights: [
      '实机视觉资产精选展台：涵盖战斗实机、世界地貌、界面UI与魔导粒子，支持灯箱大图高清检视',
      '魔导粒子着色器调优沙盘：自由配置电弧脉冲、虚空黑洞、钻石星尘极光、业火流星等管线，动态调节发射密度与 Bloom 绽放',
      '全终端实时渲染性能推演：对齐桌面 PC、Steam Deck 掌机、移动端与 Web 浏览器，实时估算渲染帧率 FPS 与显存带宽占用',
      '三大渲染管线架构对比图谱 (3-Tier Pipeline Matrix)：解构 Forward+、Mobile 与 Compatibility 现代图形后端特性',
      'Godot 4.x 核心引擎代码对齐：内置 vfx_particle_controller.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '实机画廊与特效', path: '/vble/gallery', icon: '🎨' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-economy-alchemy-mix-studio-2026-10-28',
    version: 'v2.2.211',
    date: '2026-10-28',
    title: '宏观经济物价指数与药剂师质变调合演算沙盘工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚗️',
    tagType: 'warning',
    description: '深度重构升级 EconomyView 宏观经济与调合工坊：全景展出七色尾巴神器传承矩阵（阿克塞尔匕首、瓦尔哈拉圣剑、嗜血长枪、究极之刃等）；构建对齐 Godot 4.x alchemist_mix_system.gd 的药剂师两两调合质变沙盘，全息演算巨人之药生命翻倍、诸神护佑全员无敌护盾、圣水炸弹 9999 破邪真伤，并提炼全境五大商业城邦物价指数与蜃楼黑市行情。',
    highlights: [
      '七色尾巴神器传承矩阵：收录粉、灰、红、金、蓝、黄、绿七色尾巴兑换专属神兵，详述适用职业与独特被动',
      '药剂师两两调合全息沙盘：自由配置主辅双原料与调合专精，支持【药效加倍】技能结算巨人之药 HP 翻倍突破',
      '传奇神级调合配方预设速查：收录诸神护佑药剂、圣水炸弹、龙之吐息、生命灵药与暗影死神毒雾等核心公式',
      '全境五大商业城邦行情：详尽收录泰空王都、图尔港口、卡尔纳克军工与蜃楼小镇黑市的物价指数与特产流通',
      'Godot 4.x 核心引擎代码对齐：内置 alchemist_mix_system.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '宏观经济与调合', path: '/vble/economy', icon: '⚗️' },
      { label: '道具与战备总览', path: '/vble/items', icon: '🧪' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-celestial-gravity-studio-2026-10-28',
    version: 'v2.2.210',
    date: '2026-10-28',
    title: '虚空天体次元之隙四阶与九大星体引力修正沙盘重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🪐',
    tagType: 'info',
    description: '深度重构升级 CelestialView 虚空天体：全景展出次元之隙四大阶层湮灭空间（荒芜流沙砂漠、静止幻影蜃楼、机械齿轮遗迹、终焉虚无核心）；解构风、水、火、土、虚五大始源水晶元素共鸣；构建对齐 Godot 4.x celestial_gravity.gd 的九大行星引力场演算沙盘，推演 ATB 时间流速阻尼、元素环境增益与奇点坍缩反噬危险度。',
    highlights: [
      '次元之隙四阶湮灭空间：完整收录各层领域意境、盘踞霸主与空间机制，支持自由选定演算阶层',
      '九大行星引力修正沙盘：自主配置水星极寒、火星熔岩、木星风暴、土星时滞、海王星潮汐与冥王星冥界等行星投影',
      '引力稳定锚与虚空晶石共鸣：实装【星体引力稳定锚】化解 15% 行动时滞，【虚空晶石共鸣】压制奇点坍缩危险度',
      '五大始源水晶共鸣矩阵：展现风、水、火、土、虚五重秩序基石，支持一键切换并激活队伍元素亲和',
      'Godot 4.x 核心引擎代码对齐：内置 celestial_gravity.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '虚空天体探索', path: '/vble/celestial', icon: '🪐' },
      { label: '迷宫秘境总览', path: '/vble/dungeons', icon: '🏰' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-boss-tactics-raid-studio-2026-10-28',
    version: 'v2.2.209',
    date: '2026-10-28',
    title: '首领攻坚全鉴多阶段机制与终焉破阵演练工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👹',
    tagType: 'error',
    description: '深度重构升级 BossTacticsView 首领攻坚全鉴：全景收录全游戏 14 大核心史诗首领（翼手龙、塞壬、液态火焰、吉尔伽美什、奥丁、欧米茄、神龙、新·埃克斯迪斯等）；构建对齐 Godot 4.x boss_tactics_battle.gd 的多阶段血量衰减、灭团杀招预警与配装针对克制沙盘，并提炼神装绝对克制矩阵。',
    highlights: [
      '史诗首领攻坚全鉴：覆盖 T1 至 T4 虚空深渊以及王城高阶绝密悬赏，收录详细机制破绽与击破战利品',
      '实机攻坚伤害轴演练沙盘：支持调节首领血量百分比、狂暴状态、奥丁斩铁倒计时、全员珊瑚戒指、缎带与魔法反射壁',
      '灭团杀招硬核对策判定：动态判定神龙开局大海啸反弹回春、欧米茄魔法剑雷牙乱打速杀、新埃克斯迪斯缎带免死等关键战局',
      '绝对神装克制法则 (Hard Counter Matrix)：解构神龙海啸/珊瑚戒指、欧米茄极光波/魔法剑、新埃克斯迪斯大爆炸/缎带',
      'Godot 4.x 核心引擎代码对齐：内置 boss_tactics_battle.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '首领攻坚全鉴', path: '/vble/boss-tactics', icon: '👹' },
      { label: '魔物与游荡首领大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-vehicle-navigation-studio-2026-10-28',
    version: 'v2.2.208',
    date: '2026-10-28',
    title: '多维载具矩阵大世界全域航行与动力推演工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🛸',
    tagType: 'success',
    description: '深度重构升级 VehiclesView 载具矩阵：完整收录海陆空星 10 项传奇载具（徒步、黄/白/黑/胖陆行鸟族群、龙首帆船、蒸汽火力船、深海潜水艇、魔导飞空艇、双月星际改造舰）；构建对齐 Godot 4.x vehicle_navigation_system.gd 的巡航极速动力、地形阻隔与降落安全工坊，并解构地表、深海海沟与双月月轨三大空间探索维度。',
    highlights: [
      '全维度十大陆海空星载具：覆盖 1.0x 基础步速至瞬发跃迁，详尽收录通航特权、边界法则与背景典故',
      '大世界巡航动力沙盘：支持调节巡航推进输出、以太燃料储备、反引力共振仪与基萨尔野菜，全息推演实际极速与遇敌率',
      '严苛地形通行与着陆判定：精准对齐黑陆行鸟仅限密林着陆、飞空艇平原着陆、潜艇海沟深潜等机制',
      '三大空间维度图谱 (3-Tier Dimension Matrix)：解构海拔 0~500m 地表大洋、-300m~-1000m 深海沉船与卡门线外双月星空',
      'Godot 4.x 核心引擎代码对齐：内置 vehicle_navigation_system.gd 源码并支持一键复制'
    ],
    relatedLinks: [
      { label: '多维载具探索法则', path: '/vble/vehicles', icon: '🛸' },
      { label: '世界地貌与风土', path: '/vble/scenes', icon: '🗺️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-summons-simulation-studio-2026-10-28',
    version: 'v2.2.207',
    date: '2026-10-28',
    title: '幻兽神殿全息契约 & 实机战斗召唤沙盘演练工坊重磅实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🐉',
    tagType: 'warning',
    description: '深度重构升级 SummonsView 幻兽与召唤神殿：全景收录晶石纪元太古神兽（巴哈姆特、利维亚桑、奥丁、不死鸟、希瓦、伊芙利特等）详细属性、必杀技、常驻庇佑与秘境试炼；全息构建对齐 Godot 4.x 引擎 summon_system.gd 的战斗伤害与机制结算沙盘，并实装龙王破灭击、三元混沌炼狱等 4 大跨职业隐藏融合奥义。',
    highlights: [
      '太古神明矩阵：覆盖无、水、火、冰、雷、地、圣 7 大元素体系，提供品阶分类与瞬时全文字段过滤',
      '实机战斗推演沙盘：可自主调节施术角色魔力资质、MP 储备、召唤师纹章与白魔同行羁绊，动态推演单体/全体期望伤害',
      '极效特殊机制结算：支持巴哈姆特真实穿透核爆、奥丁首领 9999 破界转换/杂兵 100% 斩断、利维亚桑 40% 咏唱打断、不死鸟全员复活等全息判定',
      '跨职业隐藏融合奥义 (Fusion Artes)：收录【龙王破灭击】、【三元混沌炼狱】、【涅槃再生神愈】与【万钧飞羽泰山重压】',
      'Godot 4.x 核心引擎代码对齐：内置 summon_system.gd 源码查看与一键复制功能'
    ],
    relatedLinks: [
      { label: '幻兽神殿', path: '/vble/summons', icon: '🐉' },
      { label: '全职业矩阵总览', path: '/vble/jobs', icon: '🛡️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-version-polling-enhancement-2026-10-28',
    version: 'v2.2.206',
    date: '2026-10-28',
    title: '版本轮询引擎精确 URL 寻址、焦点唤醒与一键模拟演练实装',
    category: 'ui',
    categoryName: '基建演进',
    icon: '⚡',
    tagType: 'success',
    description: '针对 GitHub Pages 静态站点子目录与 CDN 缓存特性深度优化 version-polling 运作架构：显式注入 index.html 绝对寻址彻底消除 301 重定向风险；新增窗口获得焦点 (focus) 即时探测机制；提供全局控制台调试钩子与更新日志页面一键测试按钮，让新版本无缝升级可测可感。',
    highlights: [
      '精确绝对路径规避 301：根据 location.origin 与 pathname 动态拼合 index.html，彻底解决子目录无斜杠跳转导致抓取失败的问题',
      '焦点即时唤醒探测：绑定 eventTriggerList: ["focus"]，用户在后台挂机切换回标签页时立即触发 Worker 检测',
      '一键交互演练支持：页面增设【⚡ 测试更新弹窗】按钮与 window.__simulateVersionUpdate() 接口，可随时直观体验刷新提示',
      '高性能 30s 轮询：后台独立 Web Worker 静默周期缩减至 30 秒，确保远端发布后极速触达在线玩家'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-version-polling-integration-2026-10-28',
    version: 'v2.2.205',
    date: '2026-10-28',
    title: '集成 version-polling Web Worker 实时版本轮询与无缝更新提示',
    category: 'ui',
    categoryName: '基建演进',
    icon: '⚡',
    tagType: 'info',
    description: '成功接入 version-polling 开源库（https://github.com/JoeshuTT/version-polling），基于 Web Worker 后台独立线程与 chunkHash 机制定时轮询检查 index.html 编译哈希，在 GitHub Pages 静态站点发布新版本后毫秒级感知，并弹出 Naive UI 提示引导玩家一键刷新体验最新文档与系统。',
    highlights: [
      '高性能 Web Worker 轮询：在浏览器后台 Worker 线程中定时探测 index.html chunk hash，丝毫不占用主 UI 渲染线程',
      '精确匹配构建哈希：采用 vcType: "chunkHash" 自动提取 index-[hash].js 变更，适配 Vite 现代化静态资源生产打包',
      '优雅交互弹窗：基于 Naive UI useDialog 提供柔和非阻塞更新弹窗，支持【立即刷新】与【稍后提醒】机制',
      '开发环境静默安全：配置 silent: import.meta.env.DEV，本地热重载调试时静默，生产环境自动激活 60 秒轮询与页面切回即时检测'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-tavern-bounty-s-save-studio-2026-10-27',
    version: 'v2.2.204',
    date: '2026-10-27',
    title: '酒馆 S 级【死亡之眼】绝密悬赏令与前置契约工坊全息实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👁️',
    tagType: 'error',
    description: '对齐 Godot 引擎 tavern_bounty_s_save.gd 最新实机架构：全息实装 S 级绝密首领【死亡之眼】前置悬赏全达成契约 (D/C/B/A 四阶接讨领/送旗标严格无缺)、clear_star 通关星标与通关次数真实性守卫，以及“接取 ➔ 讨伐 ➔ 交付”不可逆三阶段推进安全门禁。',
    highlights: [
      '前置全真契约 (PREREQUISITES)：D级杀手蜂(3阶)、C级沙漠巨蝎(3阶)、B级僵尸恶龙(3阶)、A级奇美拉兽王(3阶) 严格全部达成，缺少任意一项直接驳回',
      '通关星标准入守卫 (Clear Star Guard)：本轮必须持有 clear_star == true 且 clear_count >= 1，严防未通关档伪造 S 级旗标导致存档损坏',
      '三阶段不可逆状态机：bounty_s_death_eye_accepted (揭榜) ➔ bounty_s_death_eye_defeated (斩杀) ➔ bounty_s_death_eye_delivered (结清)，严禁跨步跳跃',
      '存档防伪与纯净保护：valid() 方法执行严格类型核验，杜绝非布尔值污染与非法通关数据伪造',
      '实装交互推演工坊：通关星标开关、12前置一键达成/清空控制、S级死亡之眼接取/讨伐/交付试炼与审计追踪',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '支线与委托清单', path: '/vble/sidequests', icon: '📜' },
      { label: '魔物与游荡首领大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-new-game-plus-transition-studio-2026-10-27',
    version: 'v2.2.203',
    date: '2026-10-27',
    title: 'NG+ 多周目跃迁架构与通关继承预算推演台全息实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🔄',
    tagType: 'success',
    description: '对齐 Godot 引擎 new_game_plus.gd 最新实机架构：全息实装双星准入认证 (clear_star + ng_plus_eligible)、SAVEPOINT 事务安全回滚守卫、Lv.1 属性基线重置与英雄专属身手速度、职业熟练度与已学魔法库全量保留结转，以及梦魇模式 (Nightmare Mode) 挑战。',
    highlights: [
      '双星准入认证 (new_game_plus.gd)：必须持有 clear_star 与 ng_plus_eligible 双重合法凭证，通关次数 >= 1，周目严格增量跃迁 cycle_index = cycle + 1',
      '基准属性重置与英雄专属速度：全员等级归零至 Lv.1 (41HP/15MP)，按 HERO_SPEEDS 赋予差异化初始身手：纳哈特 12, 塞拉 10, 埃癸斯 9, 格雷夫 8, 索尔 7',
      '职业历史与魔法购买全量传承：保留全角色职业熟练度 (JLV/JP/AP)，保留已购魔法 (magic_purchase_progress)，剧情实物道具 (101~162) 清除注销，力量护腕 (2125) 沿装备库继承',
      '货币平滑跃迁与梦魇模式：金币与赌场代币按 CURRENCY 规则折算结转，支持自选开启梦魇模式 (nightmare_mode = true) 获取高难挑战',
      '实装交互推演工坊：通关星标开关、周目次数微调、金币代币设置、梦魇难度选择与跃迁后全员四维看板呈现',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '英雄图鉴与宿命', path: '/vble/characters', icon: '🛡️' },
      { label: '属性成长模型', path: '/vble/attributes', icon: '📊' }
    ]
  },
  {
    id: 'up-job-technique-resolver-studio-2026-10-27',
    version: 'v2.2.202',
    date: '2026-10-27',
    title: '八大职业战时特技裁决与战术辅助工坊全息实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚔️',
    tagType: 'info',
    description: '对齐 Godot 引擎 job_technique_resolver.gd 最新实机架构：全息实装盗贼防虚报真金白银偷盗 (STEAL_GOLD = 20G / 恢复药)、学者大解析全体破甲 (DEF -6)、猎人捕兽夹减速破甲 (SPD -3, DEF -2)、猎人标记猎物 (DEF -4)、舞者迷目全体混乱 (confuse)、诗人静音独立 25% 沉默 (silence) 与魔剑士双重附魔 (+2 元素输出)。',
    highlights: [
      '盗贼真金白银偷盗守卫 (steal)：actual_gold = GameState.gold - gold_before，精准防御 MAX_GOLD 溢出虚报，恢复药 (Item 1) 背包满仓安全捕获',
      '学者与猎人精准破甲战术：学者大解析 (grand_analysis) 全体物理防御崩解 defense_penalty += 6，猎人捕兽夹 (snare) speed_penalty += 3 & defense_penalty += 2，猎人标记 (mark_prey) defense_penalty += 4',
      '舞者与诗人战时状态扰动：舞者迷目乱舞 (dazzle) 全体敌方混乱判定，吟游诗人静音之符 (quiet_note) 每名存活敌人独立 25% 概率陷入沉默 (silence)',
      '武僧反击与魔剑附魔：武僧受击架势 (counter_ready = true) 受击自动徒手反击，魔剑士双重附魔 (twin_enspell) element_bonus += 2 战时元素威力激增',
      '实装交互推演工坊：特技切换、施法者反击/元素看板、敌方三小队状态/破甲/减速实时监测与战术审计追踪',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '职业转职与精通', path: '/vble/jobs', icon: '📜' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-ancient-tablets-unseal-tail-trade-2026-10-27',
    version: 'v2.2.201',
    date: '2026-10-27',
    title: '四大远古石板解封额度与七色彩尾兑换工坊全息实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '🏛️',
    tagType: 'success',
    description: '对齐 Godot 引擎 legendary_acquisition_transaction.gd、legendary_acquisition_registry.gd 与 progress.gd 最新实机架构：全息实装四大远古石板 11 点解封额度核算模型 (3+3+3+2)、七色彩尾 1:1 终极武器兑换配方、签发来源票与节点退场即刻失效的内存事务安全守卫。',
    highlights: [
      '四大远古石板额度规约 (legendary_acquisition_registry.gd)：金字塔(+3)、孤岛神殿(+3)、大壕沟(+3)、瀑布(+2) 合计严格产出 11 点解封额度，精准匹配 11 件法定封印武器',
      '七色彩尾 1:1 兑换配方：粉尾(147)➔阿克塞尔(2113)、灰尾(148)➔瓦尔哈拉(2114)、红尾(149)➔鲜血长枪(2115)、金尾(150)➔创世之刃(2116)、蓝尾(151)➔人鱼竖琴(2117)、黄尾(152)➔火箭重锤(2118)、绿尾(153)➔自动连弩(2119)，各限换 1 次防重复',
      '来源票内存事务 (legendary_acquisition_transaction.gd)：issue_ticket() 强绑定现场宿主与 NPC 引用，发生节点退场 (tree_exiting) 即刻触发票据作废，杜绝重放刷取',
      '单票即焚防重发：事务处理 (transact) 先 erase(ticket) 后执行背包与进度试算，确保并发或崩溃零坏档',
      '实装交互推演工坊：四大石板获取勾选、11件神兵额度解封选择、七色彩尾背包增补与 1:1 交易试炼、事务审计追踪',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '支线与委托清单', path: '/vble/sidequests', icon: '📜' },
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '装备与工坊图鉴', path: '/vble/equipment', icon: '🛡️' }
    ]
  },
  {
    id: 'up-personal-equipment-rules-projection-2026-10-27',
    version: 'v2.2.200',
    date: '2026-10-27',
    title: '五大主角本命神兵契约与角色专属验算工坊全息实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '👑',
    tagType: 'warning',
    description: '对齐 Godot 引擎 personal_equipment_rules.gd 与 personal_equipment_projection.gd 最新实机架构：全息实装纳哈特(诸神黄昏2120)、塞拉(涅槃之杖2121)、埃癸斯(埃癸斯神盾2122)、格雷夫(飞龙魔爪2123)、索尔(终焉法球2124) 五大主角本命神兵，严密强身份字符核验、跨角色严禁装备、埃癸斯专属盾位独占与双手武器排他准则、战时动态差额重算与入档元标记纯净剔除。',
    highlights: [
      '五大主角本命白名单 (personal_equipment_rules.gd)：诸神黄昏(2120·纳哈特)、涅槃之杖(2121·塞拉)、埃癸斯神盾(2122·埃癸斯)、飞龙魔爪(2123·格雷夫)、终焉法球(2124·索尔) 独占专属权 (OWNERS)',
      '跨角色严格禁装：RULES.allowed() 强校验 OWNERS[item] == character_id，任何角色尝试冒领他人专属神兵即刻判定非法驳回',
      '埃癸斯专属盾位与双手武器互斥：埃癸斯神盾 (2122) 专属装配于副手 shield 槽位，若主手持用双手武器 (2105与一之弓/2119自动连弩) 自动熔断神盾效果',
      '副手双武零容忍：本命专属神兵严格遵循单武器法则，offhand_weapon != "" 时整套神兵特权全额封存',
      '战时无缝换装动态重算 (personal_equipment_projection.gd)：仅置换装备属性份额 (clampi 0~9999)，保留既有状态、抗性与伤势，personal_runtime_owner 强校验防跨档污染',
      '纯净存档保全：入档校验 (valid_payload) 自动拦截并清空瞬时元标记 (personal_runtime_owner, personal_touched 等)，严防脏数据存入数据库',
      '实装交互推演工坊：5大主角切换、5大神兵选择、副手双武与双手武器排他开关、共鸣状态判别与属性Delta看板',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '英雄图鉴与宿命', path: '/vble/characters', icon: '🛡️' },
      { label: '职业转职与精通', path: '/vble/jobs', icon: '📜' }
    ]
  },
  {
    id: 'up-tail-weapon-rules-projection-studio-2026-10-27',
    version: 'v2.2.199',
    date: '2026-10-27',
    title: '七色彩虹尾巴终极神兵契约与换装动态投影工坊全息实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '🌈',
    tagType: 'success',
    description: '对齐 Godot 引擎 tail_weapon_rules.gd 与 tail_weapon_projection.gd 最新实机架构：全息实装七大终极彩尾武器白名单 (2113~2119)、副手双武绝对排他性、自动连弩双手排盾门禁、战中换装动态重算属性差额不冲刷现有状态，以及瓦尔哈拉圣剑圣暗承伤减半 50% 与创世之刃满血 1.5 倍终极爆发。',
    highlights: [
      '七大彩尾神兵白名单 (tail_weapon_rules.gd)：阿克塞尔之旋(2113)、瓦尔哈拉圣剑(2114)、鲜血之枪(2115)、创世之刃(2116)、人鱼竖琴(2117)、火箭重锤(2118)、自动连弩(2119) 独占专属数字空间',
      '副手排他与双手连弩禁盾：彩尾武器严禁双持 (offhand_weapon != "")，自动连弩必须腾空副手盾牌槽位 (weapon == "2119" && shield != "")，违规即刻驳回',
      '战时无缝换装动态重算 (tail_weapon_projection.gd)：仅置换装备份额，保留战斗中既有 Buff/Debuff 与伤势，精算抗性乘区差额，杜绝跨存档幽灵继承 (tail_runtime_owner 强校验)',
      '瓦尔哈拉圣剑常驻减伤：element_multipliers[holy/dark] * 0.5 严密覆盖圣与暗属性 50% 伤害减免',
      '创世之刃满血极意爆发：HP == MaxHP (3200/3200) 时物理与技能总伤害爆发提升 1.5 倍',
      '鲜血之枪即时汲取：普攻造成的 30% 伤害即时转化为施法者生命回复',
      '实装交互推演工坊：神兵切换、副手双武/盾牌互斥开关、满血/残血滑块调节、战中换装执行与吸血/抗性审计追踪',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '装备与工坊图鉴', path: '/vble/equipment', icon: '🛡️' },
      { label: '职业转职与精通', path: '/vble/jobs', icon: '📜' }
    ]
  },
  {
    id: 'up-mysidia-magic-effects-personal-cost-2026-10-27',
    version: 'v2.2.198',
    date: '2026-10-27',
    title: '米西迪亚五大秘术与白魔专属魔导消耗折减架构全息实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🔮',
    tagType: 'info',
    description: '对齐 Godot 引擎 mysidia_magic_effects.gd 与 personal_magic_cost.gd 最新实机架构：全息实装米西迪亚全复活、爆炎、爆雪、全域强加速与重力术五大课业规约，白魔专属圣物 (Item 2121) 友方治疗/复活 50% MP 折减算法，以及非 Boss 战时重力术削减 25% 当前生命的严谨安全门禁。',
    highlights: [
      '米西迪亚五大秘术规约 (mysidia_magic_effects.gd)：全复活(mysidia_arise, MP 60, 满血复生)、爆炎(mysidia_firaga, MP 40, 威力240)、爆雪(mysidia_blizzaga, MP 40, 威力240)、全域强加速(mysidia_hastega, MP 30, 全友ATB+50%)、重力术(mysidia_gravity, MP 24, 25%削血)',
      '白魔专属折减算法 (personal_magic_cost.gd)：佩戴白魔专属圣物 (Item 2121) 时，对友方释放 cure, cura, curaga, life, mysidia_arise 自动享受 50% MP 折扣 (maxi(1, ceili(cost * 0.5)))',
      '重力术防 Boss 穿透门禁：严苛检查 is_boss 与 boss_phases 遭遇环境，遭遇 Boss 或状态免疫时伤害强制归零，非 Boss 目标以 mini(target.hp - 1, floor(target.hp * 0.25)) 钳制',
      '零持久化污染：战时折减与伤害计算即时生成，绝不写入数据库底层魔法条目，确保读档与转职安全',
      '实装交互推演台：秘术类型切换、友方/敌方阵营选择、Boss遭遇开关、Item 2121 佩戴开关与实时 MP 折减演算展示',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '属性成长模型', path: '/vble/attributes', icon: '📊' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-sealed-weapons-rules-chase-studio-2026-10-27',
    version: 'v2.2.197',
    date: '2026-10-27',
    title: '十一大法定封印神兵解封契约与战时概率追击工坊全息实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '🏛️',
    tagType: 'warning',
    description: '对齐 Godot 引擎 sealed_weapon_rules.gd 与 sealed_weapon_battle.gd 最新实机架构：全息实装十一件法定封印神兵白名单 (2100~2110)、副手双武/双手弓禁盾严格互斥准则、0 MP 战时概率法术追击与即死斩杀机制、单次即时凭据安全消费防重放设计。',
    highlights: [
      '法定神兵白名单 (sealed_weapon_rules.gd)：石板圣剑(2100)、贤者之杖(2101)、源氏铠盾(2102/2103)、神圣飞枪(2104)、与一之弓(2105)、烈焰魔剑(2106)、封印魔导书(2107)、阿波罗竖琴(2108)、大地之锤(2109)、刺客短刃(2110) 独占数字身份',
      '严密排他互斥：封印神兵绝不进入二刀流白名单，配副手武器立即驳回；与一之弓双手持用严格禁配盾牌 (two_hand_conflict)',
      '战时概率追加追击 (sealed_weapon_battle.gd)：烈焰魔剑普攻33%追加【米西迪亚爆炎】(威力240)、神圣飞枪跳跃落地33%追加【圣光奇迹】(威力240)、大地之锤普攻25%追加【全域地震AOE】(威力180)、刺客短刃普攻25%触发【斩杀即死】(直接收割非免疫目标)',
      '沉默与禁魔铁律守卫：追击法术虽消耗 0 MP，但严格遵守沉默状态 (has_status("silence")) 与战场禁魔 (magic_locked)，状态异常时绝不放行',
      '事件单次凭据消费防重放：battle 内部 _events.erase(event) 先撤销再执行判定，彻底根除跨回合与跨读档重放漏洞',
      '实装交互推演工坊：神兵切换、动作模式(普攻/跳跃)选择、副手互斥开关、沉默/禁魔模拟与单次追击 Roll 判定呈现',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '职业转职与精通', path: '/vble/jobs', icon: '📜' }
    ]
  },
  {
    id: 'up-battle-rps-duel-singing-system-2026-10-27',
    version: 'v2.2.196',
    date: '2026-10-27',
    title: '猜拳决斗先得2分状态机与吟游诗人持续歌唱脉冲体系实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚔️',
    tagType: 'info',
    description: '对齐 Godot 引擎 battle_rps_duel.gd 与 battle_singing_system.gd 最新实机架构：全息实装纯猜拳决斗局（先得2分终局/平局无硬上限加赛/快照冻结只读/显式重开）与吟游诗人双曲目战时时钟脉冲（力量之歌上限99攻、英雄之歌上限20级、指挥棒1.5s加速及异常状态强制打断机制）。',
    highlights: [
      '决斗猜拳状态机 (battle_rps_duel.gd)：严格先得 2 分终局 (POINTS_TO_WIN = 2)，平局 (Draw) 计为有效轮次但不产生积分且不设硬轮次截止，snapshot() 强制 make_read_only() 冻结',
      '力量之歌持续脉冲 (POWER_SONG)：时钟每推进一个周期为全体存活同伴追加 +3 物理攻击力，上限 +99 差额钳制 (POWER_ATTACK_CAP = 99)',
      '英雄之歌临时等级跃迁 (HERO_SONG)：每脉冲推进全员临时有效等级 +1 级 (上限 +20 级)，基于职业成长曲线动态拉升攻防四维，战斗结束自动还原零存档污染',
      '大师指挥棒节拍提速 (maestro_baton)：装备指挥棒时脉冲周期由 2.0 秒无缝缩短至 1.5 秒，极大加速战时队伍质变效率',
      '异常状态强制打断守卫：受到沉默、睡眠、停止、石化、混乱或阵亡时瞬时触发 caster.stop_singing() 并中断旋律',
      '实装双交互推演台：猜拳 BO3 实时对决台与吟游诗人歌唱脉冲全队增益推演台',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '魔物与游荡首领大图鉴', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-job-mastery-peak-stats-studio-2026-10-27',
    version: 'v2.2.195',
    date: '2026-10-27',
    title: '自由人/模仿士全精通属性汇聚与被动继承工作台实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👑',
    tagType: 'success',
    description: '对齐 Godot 引擎 job_mastery_rules.gd 与 job_mastery_projection.gd 最新实机架构：全息实装 JLV 20/20 极意精通判定、自由人与模仿士独占全职峰值汇聚算法 (peak_bonus)、浮点尾差机器精度保护及三大被动特权传承。',
    highlights: [
      '极意精通判定准则 (job_mastery_rules.gd)：单职必须精确满足 level == 20 且 max == 20，自由人本身不设 JLV 且不自精通',
      '独占全维峰值汇聚 (peak_bonus)：仅自由人 (freelancer) 与模仿士 (mime) 享有跨职峰值汇聚特权，八维各自提取已精通职业中的最大值 (maxi(current, floor(peak)))',
      '被动特权免装继承：精通忍者免源氏护手享「二刀流」、精通骑士享「守护/双手持」、精通盗贼享「警戒/冲刺」、精通武僧享「徒手格斗」',
      '常规职业独立隔离守卫：就任骑士或黑魔等常规职业时，跨职汇聚与被动自动隔离抑制，严守职业纯正度',
      '实装交互式「自由人与模仿士极意精通属性汇聚与被动继承工作台」：英雄切换、精通勾选、八维对比矩阵与被动特性即时看板',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '职业转职与精通', path: '/vble/jobs', icon: '📜' },
      { label: '属性成长模型', path: '/vble/attributes', icon: '📊' },
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-dual-wield-rules-genji-studio-2026-10-27',
    version: 'v2.2.194',
    date: '2026-10-27',
    title: '二刀流双持双武法则与源氏护手验算工坊全息实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '⚔️',
    tagType: 'warning',
    description: '对齐 Godot 引擎 dual_wield_rules.gd 最新实机架构：全息实装四大神兵白名单 (2003/2004/2005/2053)、三大资格独立获取通道、双手武器与盾牌严格互斥法则及副手原槽封存不退包安全底线。',
    highlights: [
      '四大白名单神兵 (WEAPONS)：2003 (符文之刃)、2004 (佐助之刃)、2005 (正宗)、2053 (菊一文字)，仅当主副手均为白名单武器时激活双挥',
      '三大独立资格通道：满足「ninja_teaching_v1_dual_wield」教学旗、忍者职业精通被动继承、或饰品槽佩戴「源氏护手」(2101) 其一即享双持',
      '严格互斥与冲突守卫：持盾 (shield != "") 或使用双手弓 (2105 与一之弓) 即刻判定 two_hand_conflict 拦截，彻底禁用副手武器',
      '副手原槽封存安全守卫：资格失效或脱下源氏护手时，副手武器在槽位内安全封存置灰，攻击归零，绝不偷偷退回背包造成丢装坏档',
      '实装交互式「二刀流装配与独立双挥推演台」：主副手/盾牌实时组合验算、双列物理攻击矩阵与生命周期合法性日志',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '属性成长模型', path: '/vble/attributes', icon: '📊' }
    ]
  },
  {
    id: 'up-vein-cave-tide-cave-routes-2026-10-27',
    version: 'v2.2.193',
    date: '2026-10-27',
    title: '石纹窟与海潮洞窟双三层可选参观支路拓扑大典实装',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⛏️',
    tagType: 'info',
    description: '对齐 Godot 引擎 vein_cave_route.gd / vein_cave_sites.gd 与 tide_cave_route.gd / tide_cave_sites.gd 最新实机架构：全息实装石纹窟（石纹窟口/骨廊/牙厅）与海潮洞窟（潮窟口/海贼藏/潮闸厅）双三层拓扑、前置节拍门禁、西侧陆地安全返程与 safe_zone 免遇敌准则。',
    highlights: [
      '石纹窟三层拓扑 (vein_cave_route.gd)：假王阿斯托斯击破节拍 (ch03_false_king) 准入，入口 (2040, 1240)，西移返程点 (1952, 1240) 避开内湾与普拉博卡碰撞，贯通窟口、骨廊与牙厅',
      '海潮洞窟三层拓扑 (tide_cave_route.gd)：航路重开节拍 (ch04_sea_route) 准入，入口 (300, 1180)，直通西岸平整陆地，贯通潮窟口、海贼藏与潮闸厅',
      '传送门 32px 避让机制：层间落点精准置于门圈外，杜绝进出循环回弹，且牙厅不装空目标推进门',
      '安全探索准则 (safe_zone = true)：全层纯静态石质与珊瑚礁布景，不承接主线任务责任，零怪物刷新扰动',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '迷宫与深渊斗技场', path: '/vble/dungeons', icon: '🏰' },
      { label: '主线剧情 44 节拍', path: '/vble/story', icon: '🧭' },
      { label: '全域地貌与风土志', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-sq02-temple-manuscript-cura-2026-10-27',
    version: 'v2.2.192',
    date: '2026-10-27',
    title: 'SQ-02 始源神殿晶石残页典籍与中回复传承推演台实装',
    category: 'system',
    categoryName: '支线与探索',
    icon: '📜',
    tagType: 'success',
    description: '对齐 Godot 引擎 temple_manuscript_quest.gd 与 temple_manuscript_field.gd 最新实机架构：全息实装神殿三大地脉残卷坐标、侍童甲 (npc_t_acolyte_1) 任务流、白魔法中回复 (Cura) 数据库原子入库与 NG+ 周目继承守卫。',
    highlights: [
      '三大地脉残页精确分布 (POINTS)：西石柱旁 (360, 560, Item 155)、东石柱旁 (920, 560, Item 156)、中央石路旁 (640, 560, Item 157)，Rect2(-44, -64, 88, 88) 平整地脉光标',
      '中回复 (Cura) 原子入库 (deliver)：满足 ready_to_deliver() 后事务写入全队共享 player_magic 表 (magic_id=\'cura\', purchased=1)，同帧扣除 3 页残卷并立项 sq02_manuscript_delivered',
      'NG+ 周目继承守卫：严密核验 cycle <= clears + 1 通关凭证，设置 sq02_cura_inherited = true；普通新局自动彻底洗净 Cura 残留防注入',
      '实装交互式「始源神殿三页残卷采集与中回复交付推演台」：3 处地脉调查拾取、交付判定、NG+ 继承推演与生命周期事务日志',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '支线任务与全域巡礼', path: '/vble/sidequests', icon: '📜' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '迷宫与深渊斗技场', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-tavern-buzz-state-engine-2026-10-27',
    version: 'v2.2.191',
    date: '2026-10-27',
    title: '酒馆微醺状态机与 30 步醒酒引擎全息演练台实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '🍺',
    tagType: 'warning',
    description: '对齐 Godot 引擎 tavern_buzz_drink.gd、tavern_buzz_effect.gd 与 tavern_buzz_state.gd 最新实机架构：全息实装酒馆 10G 再来一杯交易链、清醒/微醺/大醉/醒酒四阶状态机、28px 步距累加醒酒与 LeaderSprite 精灵交替晃动算法。',
    highlights: [
      '四阶状态机演化 (tavern_buzz_state.gd)：清醒 (Sober, 0杯) -> 微醺 (LightBuzz, 1~2杯) -> 酩酊大醉 (Drunk, 3+杯) -> 平滑醒酒 (Sobering, 满30步840px过渡消退)',
      '步态摆动数学 (sway_pixels)：沿用 28px/步物理移动判定，步数>=3 且处于 Drunk 阶段时，每 3 步交替 ±4px 精灵横向偏移 (offset.x)，并由 strength 权重阻尼',
      '径向色散 Shader 模拟：FILTER_SHADER 径向位移屏幕像素 R/B 频段，对白与静止避让保护',
      '零污染安全退役守卫：切图或换档触发 _retire() 瞬时销毁，非持久化状态绝不污染存档与战斗数据',
      '实装交互式「酒馆买酒微醺与步距醒酒全息演练台」：支持买酒、步数位移推演、实时精灵摆动与生命周期审计追踪',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '全域地貌与城镇', path: '/vble/scenes', icon: '🗺️' },
      { label: '支线任务与全域巡礼', path: '/vble/sidequests', icon: '📜' }
    ]
  },
  {
    id: 'up-chocobo-circuit-mirage-vest-2026-10-27',
    version: 'v2.2.190',
    date: '2026-10-27',
    title: 'SQ-11 陆行鸟大陆 16 环全域巡礼与幻象背心全息推演台实装',
    category: 'system',
    categoryName: '支线与探索',
    icon: '🐤',
    tagType: 'success',
    description: '对齐 Godot 引擎 chocobo_circuit_route.gd、chocobo_circuit_progress.gd 与 chocobo_circuit_reward.gd 最新实机架构：全息实装大陆 16 环巡礼打卡路线、半径 24px 传感器检测与终极神装【幻象背心】(ID: 2095) 结算体系。',
    highlights: [
      '16 环连续巡礼打卡链路：从后山西林 (920, 760) 启程，途经神殿北坡、边陲丘陵、织造城西郊、东岸栈道等 16 处打卡点，严格单调递增打卡验证',
      '精确传感器半径 (radius = 24.0px)：采用双向欧氏距离容差判断，支持黑陆行鸟林地跨山飞行特权',
      '终极巡礼奖励【幻象背心】(Item 2095)：物理防御+38、全域闪避+20%、内置战斗分身幻象，严密防重复领取保护',
      '实装交互式「陆行鸟 16 环全域巡礼打卡推演台」：滑块模拟打卡进度、实时呈现当前地标与结算状态',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '支线任务与全域巡礼', path: '/vble/sidequests', icon: '📜' },
      { label: '全域地貌与风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-equipment-comparison-rejection-2026-10-27',
    version: 'v2.2.189',
    date: '2026-10-27',
    title: '装备方案只读前后对比与十大结构化拒绝原因转译器实装',
    category: 'equipment',
    categoryName: '实机演进',
    icon: '🛡️',
    tagType: 'warning',
    description: '对齐 Godot 引擎 D04 / D12 研发团队最新实机规范：实装 equipment_comparison.gd 十大结构化拒绝原因字典、只读受阻警告告示与安全回退防御。',
    highlights: [
      '十大结构化拒绝字典 (REASON_TEXT)：权威收录 job_restricted (职业防具受限)、two_hand_conflict (双手武器冲突盾牌)、personal_requirements (专属装备归属)、relic_requirements (遗物槽位限制)、offhand_conflict (副手冲突) 等 10 大拒绝代码',
      '受阻警报断路机制 (unavailable)：装配条件不满足时即刻切换为只读受阻卡片，清晰呈现结构化错误原因，杜绝强行推算伪造数值',
      '就绪投影即时对比 (ready)：当装配合法时实时推演前后物理/魔法攻防、战力评级，以及两个独立百分比物理/近战回避率双列矩阵',
      '安全回退守卫：未知 status 或 key 错配时严格静默安全回退，绝不回显任意脏字串',
      '全线高频实时开发持续至午夜 0 点，保持全量零报错构建与自动化部署'
    ],
    relatedLinks: [
      { label: '神兵军械库推演', path: '/vble/armory', icon: '⚔️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '属性成长模型', path: '/vble/attributes', icon: '📊' }
    ]
  },
  {
    id: 'up-monster-known-moves-resistance-2026-10-27',
    version: 'v2.2.188',
    date: '2026-10-27',
    title: '图鉴已知基础招式独立全息面板与常驻物理抗性/状态免疫星号转译实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '👾',
    tagType: 'info',
    description: '对齐 Godot 引擎 D03 百科研发团队最新实机规范：实装 MonsterKnownMovesView 独立只读招式面板、常驻物理承伤倍率投影与状态免疫星号战斗转译器。',
    highlights: [
      '基础招式独立只读模态 (MonsterKnownMovesView / monster_known_moves_view.gd)：实机暗金面板与权威收录准则，支持物理/魔法/MP吸收/状态 4 类白名单过滤与参数特征展示，搭载 ui_cancel 焦点恢复断路器',
      '无条件基础项白名单 (every == 1)：严格只收录每次行动必选基础招式，绝对过滤阶段转换与复杂条件 AI，杜绝未来敌方意图泄露',
      '常驻物理承伤解析器 (monster_physical_resistance.gd)：格式化为「常驻物理承伤 ×%s（不含临时防御）」，负倍率自动钳至 0，缺项标定为「未记载」',
      '全状态免疫星号转译 (monster_known_affinity.gd)：内部 status_immunities: ["*"] 权威转译为「免疫：全部状态」，绝不将内部星号抛给玩家',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '魔物与游荡首领大图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' }
    ]
  },
  {
    id: 'up-adventure-intel-session-2026-10-27',
    version: 'v2.2.187',
    date: '2026-10-27',
    title: '冒险情报手册全息系统与酒馆情报购阅会话架构实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '📖',
    tagType: 'success',
    description: '对齐 Godot 引擎 D07 研发团队实机最新规范：主菜单底栏装配【冒险情报】指令按钮，全息实装只读会话缓存记忆机制与酒馆情报聚合模型，同步上线交互演练阅读台。',
    highlights: [
      '底栏命令扩展 (adventure_intel_menu.gd)：于 MenuStage/BottomBar (544, 6) 位置实装 340×72 规格「冒险情报」入口，复用现有留白，与信箱/返回指令零冲突',
      '酒馆首购收据拆页与指引 (tavern_ale/stout_order.gd)：购买麦酒获取「始源神殿石径路线」、购买黑啤获取「绿色粘液怪弱点」，拆分为双事件对白防御 113px 视口裁切',
      '会话记忆与强类型失效机制 (adventure_intel_session.gd)：记录 _owner、_cycle 与 _flags 强引用，换档或周目跃迁瞬时触发 forget() 遗忘，严防 A 档阅读位置污染 B 档',
      '动态地点与分章节合法裁决 (adventure_intel_read_model.gd)：仅聚合已购条目所属地防剧透泄露，黑啤情报支持弱点/减伤/AI 分段，全流程只读不产生持久化脏字段',
      '持续高频实时开发至午夜 0 点，保持全量零报错构建与自动化部署'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '支线与委托清单', path: '/vble/sidequests', icon: '📜' },
      { label: '魔物图鉴与情报', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-north-cave-roaming-boss-2026-10-27',
    version: 'v2.2.186',
    date: '2026-10-27',
    title: '北窟三层纯净安全探索大典与游荡首领全域遭遇强度缩放工作台实装',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚡',
    tagType: 'warning',
    description: '对齐 Godot 引擎 2026-10 最新实机规范：完成北溟之巅北之洞窟 (North Cave 1~3F) 纯净安全科考大典实装，并上线首领全域游荡遭遇与强度缩放工作台 (Roaming Boss Scaling Studio)。',
    highlights: [
      '北窟三层安全探索路线大典 (north_cave_route.gd / sites.gd / visit.gd)：挂载龙骑士节拍门禁 ch02_restore_trust，世界入口 (1200,180) 与南侧安全返场 (1232,268，东移 32px 避门碰撞)；涵盖风口、回廊、晶腔三层门禁拓扑与风口岩台/回廊岩体/晶腔蓝晶簇三大景物调查点',
      '纯净安全探索保障：HUD 明确标定“安全探索 · 无战斗”，严格零遭遇战、零陷阱惩罚；离场原路撤离特权保护',
      '游荡首领遭遇与缩放工作台 (roaming_boss_rules.json)：实装阿斯托斯、加兰多、远古魔偶、吸血鬼、利奇、提亚马特等候选项，支持最低区域等级与 3~5 级浮动加成计算',
      '非递推幂律守恒测算：每 640px 触发 25% 概率检定，HP 与奖励按 S^1.3 幂律增长、速度按 S^0.35 增长、AP 按 S^0.5 增长，严格遵守“始终由 DataLoader 原模板单向缩放、绝不叠乘旧实例”的设计铁律',
      '持续高频实时开发至午夜 0 点，持续全量构建与自动化部署'
    ],
    relatedLinks: [
      { label: '魔物与游荡首领测算', path: '/vble/monsters', icon: '👾' },
      { label: '地宫与秘境导览', path: '/vble/dungeons', icon: '🏰' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-puzzle-participant-decrypt-2026-10-27',
    version: 'v2.2.185',
    date: '2026-10-27',
    title: '机关解谜参与者锁定、单人遇袭破阵与现场两大实体题库架构全览',
    category: 'system',
    categoryName: '实机演进',
    icon: '🧩',
    tagType: 'info',
    description: '深度复核 Godot 研发团队 D02 机关系统解谜参与者与明怪遇袭最新实机规范：实装队首锁定、禁换位安全防御、山洞第四门单人入战资源同步与王宫/龙巢两大现场实体题库。',
    highlights: [
      '队首锁定与禁换位防御 (decrypt_module.gd / game_state_party.gd)：开启解谜瞬时绑定队首，解题期间强行拒绝 swap 换位作弊，石化/睡眠/倒地者无法代派',
      '明怪单人入战与战后资源守恒：山洞第四门遇袭标记 source="puzzle"，单人单枪匹马出战，战斗胜出或逃跑后 HP/MP/异常状态无损同步回大地图',
      '现场两大实体剧情题与 38 题库：晨辉王宫 (320,480) 档案柜密码锁与龙栖之巢 (400,400) 远古铭文石板，搭载 100px 避敌光环与安全断点恢复',
      '全线高频实时开发不间断推进：持续全量构建与自动化部署至午夜 0 点'
    ],
    relatedLinks: [
      { label: '系统架构总览', path: '/vble/systems', icon: '⚙️' },
      { label: '地宫与机关导览', path: '/vble/dungeons', icon: '🏰' },
      { label: '战斗法则与试炼', path: '/vble/battle-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-prediction-lv3-sq10-ribbon-2026-10-27',
    version: 'v2.2.184',
    date: '2026-10-27',
    title: '预判Lv3意图承诺与1.25x爆发倍率推演所、SQ-10星界缎带传承全域上线',
    category: 'system',
    categoryName: '实机演进',
    icon: '👁️',
    tagType: 'warning',
    description: '深度接入 Godot 研发团队 D01 预判行动承诺 4c91c67d5 认证接线与 D06 SQ-10 缎带任务定向审计：实装非模态意图卡快照与 1.25x 爆发倍率推演所，并图解观星台问答取得与九项异常免疫底线。',
    highlights: [
      '剧情技能【预判 Lv3】意图快照读取与 1.25x 爆发倍率推演所：非模态意图卡捕获下一轮敌方行动，职业物理技能与伤害魔法精准触发 1.25x 暴击率与 1.25x 主伤乘区',
      '预判单调 Nonce 与生命令牌防重放：规范排除普攻、治疗与持续伤害，单场单调递增，杜绝跨波与跨档状态残留',
      'SQ-10 星界缎带传承物语 (relic_ribbon_v1)：双世界合流后米西迪亚观星台 trial_2111 记忆问答唯一正统来源，九大异常免疫且明确不免疫即死',
      '守护巨像 (ancient_golem) 终局魔兽标定：Lv.45 常规机械物种，0.8x 常驻物理减伤与风雷 2.0x 暴击弱点',
      '持续开发不间断推进：持续实时开发编译并自动推送部署至午夜 0 点'
    ],
    relatedLinks: [
      { label: '预判爆发推演所', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: 'SQ-10 缎带物语', path: '/vble/sidequests', icon: '🎀' },
      { label: '职业特技推演工作台', path: '/vble/jobs', icon: '🛡️' }
    ]
  },
  {
    id: 'up-teachings-target-switch-wind-altar-2026-10-27',
    version: 'v2.2.183',
    date: '2026-10-27',
    title: '秘传绝技推演工坊、显式目标背包切换与风祀台路线全域合龙',
    category: 'system',
    categoryName: '实机演进',
    icon: '⚡',
    tagType: 'success',
    description: '全面集成 Godot 研发团队 D03/D08/D09/D13 最新成果：上线秘传绝技伤害模拟工坊、随身背包显式目标切换系统、飞空艇前置机动道具库以及风祀台古代遗迹环境声学路线。',
    highlights: [
      '秘传绝技伤害模拟研习所：收录 16 卷圣所庇护、米西迪亚时空禁咒、东洋五遁忍法与青魔法拟态，搭载实战双防特攻推演引擎',
      '随身背包显式目标切换工作台 (D09 item_page_target_switch)：支持页内目标同伴快捷循环切换、药剂实伤治疗与负面状态净化',
      '飞空艇前置机动道具全典 (PRE_AIRSHIP_ITEMS)：回地图卷轴(301)、传送羽毛(302)、职业探索卷轴(303) 与 airship_obtained 动态守卫',
      '风祀台古代神殿秘境 (wind_altar_route.gd)：世界入口 (720,200) 与安全返场 (800,180) 闭环，搭载 draft1.ogg 环境声学与无战斗安全探索',
      '魔物图鉴已知常驻物理减伤与全状态免疫 (D03)：支持 0.8x 机械物理减伤与 status_immunities=["*"] 自动转译为「免疫：全部状态」'
    ],
    relatedLinks: [
      { label: '秘传绝技推演工坊', path: '/vble/teachings', icon: '⚡' },
      { label: '全域道具与背包模拟', path: '/vble/items', icon: '🧪' },
      { label: '地宫与风祀台导览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-godot-architecture-sprint-2026-10-27',
    version: 'v2.2.182',
    date: '2026-10-27',
    title: '2026-10-27 架构迭代实况：13研发矩阵并行与24卷白皮书全景上线',
    category: 'system',
    categoryName: '架构演进',
    icon: '⚡',
    tagType: 'info',
    description: 'Godot 2D Turn-Based 研发团队 13 开发 (D01-D13) 与 2 测试 (T01-T02) 架构矩阵全面展开，Web 门户同步扩充至 24 卷白皮书大典，涵盖跨界首领、多阶段机制、天空之城与远古雨林生态。',
    highlights: [
      '13 大开发专属矩阵开工：主线雷达标记(D01)、机关练习模式(D02)、怪物百科(D03)、装备预设(D04)、原子读写备份(D05)、任务悬赏(D06)等',
      '白皮书大典扩充至 24 卷：VOL.17 跨界首领、VOL.18 多阶段必杀、VOL.19 冥府骨王、VOL.20 NPC深度交互、VOL.21 天空之城等全卷开放',
      '新增 130KB 跨次元首领与全域物种生态大典，完整披露弱点、异常抗性与稀有素材掉率',
      '多阶段 Boss 战役机制：血条锁死转阶段、肢体部位破坏、全屏极限技 QTE 判定与剧情合体共鸣',
      '全站分享矩阵升级：全面支持 11 大主流平台一键分享与高精度微信二维码浮层'
    ],
    relatedLinks: [
      { label: '24 卷白皮书大典', path: '/vble/docs', icon: '📖' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '首领攻略攻坚全书', path: '/vble/boss-tactics', icon: '⚔️' }
    ]
  },
  {
    id: 'up-crown-quest-dialogue-generation-lock',
    version: 'v2.2.181',
    date: '2026-10-27',
    title: '王冠之托对白代次锁与接取许可防篡改安全收尾',
    category: 'npc',
    categoryName: '任务与支线',
    icon: '👑',
    tagType: 'warning',
    description: '实机任务逻辑（ff1_crown_quest.gd）完成王冠之托接取许可收尾修复，引入 _open_generation + 1 异步代次校验、_exchange_host_live 宿主生命周期审查与多重身份防篡改门禁。',
    highlights: [
      '支线大典（SidequestsView）上线【史诗任务特别呈现：西方王城王冠之托与四阶实物交换链条】专题指南',
      '对白代次严格匹配：对话结束时必须精确满足 _open_generation == request.generation + 1，防重复重入',
      '节点存活性审查（_exchange_host_live）：递归校验宿主及祖先未排队销毁，彻底阻断旧回调向新场景补写任务旗',
      '原档身份多维校验：冻结 party owner、cycle、Story flags 与 current_scene，同值新容器一律拒收',
      '底层架构大典（SystemsView）同步收录对白代次锁与宿主排队删除拦截规范'
    ],
    relatedLinks: [
      { label: '支线任务与探索资料', path: '/vble/sidequests', icon: '📜' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-ff1-crown-chain-and-lifecycle-contract',
    version: 'v2.2.180',
    date: '2026-10-27',
    title: '西方王城王冠之托史诗任务链与会话生命周期核验大典',
    category: 'npc',
    categoryName: '任务与支线',
    icon: '👑',
    tagType: 'success',
    description: '支线大典与底层架构收录西方王城「王冠之托与神秘钥匙」史诗任务链（ff1_crown_chain），全面梳理四阶实物交换闭环与异步对白生命周期安全守卫。',
    highlights: [
      '支线资料大典（SidequestsView）收录【史诗支线 · 西方王城王冠之托与神秘钥匙】，贯穿沼泽洞窟、玛托雅洞窟与精灵城堡八大经典场景',
      '四阶实物闭环交换：111 王冠 ➔ 112 水晶眼 ➔ 113 苏醒药 ➔ 114 神秘钥匙（ff1_mystic_key），全大陆封闭藏宝库解锁',
      '对白异步结束票据安全断路器（_finish_request）：对话前冻结原 party owner、cycle、tree、current_scene 与 Story 来源',
      '跨档与换人防篡改：核验宿主与祖先节点未处于 is_queued_for_deletion，彻底阻断向新周目/新队伍补接取委托的漏洞',
      '底层架构大典（SystemsView）同步收录四阶闭环交换与对白生命周期票据安全契约'
    ],
    relatedLinks: [
      { label: '支线任务与探索资料', path: '/vble/sidequests', icon: '📜' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-monster-known-moves-modal-view-and-button',
    version: 'v2.2.179',
    date: '2026-10-27',
    title: '魔物图鉴基础招式独立全息面板与模态焦点隔离系统',
    category: 'npc',
    categoryName: 'NPC与图鉴',
    icon: '📖',
    tagType: 'warning',
    description: '魔物百科（settings_encyclopedia.gd）正式接入 KnownMovesButton（基础招式记载）与全屏模态 MonsterKnownMovesView 视窗，实现无条件基础招式独立滚动展现、底层遮罩与焦点断路器。',
    highlights: [
      '魔物大图鉴（MonstersView）详情弹窗升级：新增【实机图鉴「基础招式记载」全息面板】架构展示与操作向导',
      '独占全屏模态遮罩：展开时自动隐藏 DetailCard、DetailNav 与 BottomBar，阻断旧列表与导航穿透',
      '全屏暗金边框与滚动交互：MovesScroll 支持滚轮与手柄上下键（48px 步长）顺滑滚动，展示「招式名 · 类别」条目',
      '焦点恢复与安全回退断路器：主动关闭（返回按钮或 ui_cancel）时核验来源票据归还原焦点；遇换档换周目平滑回退列表',
      '底层架构大典（SystemsView）同步收录模态遮罩、弱引用票据与焦点防泄漏规范'
    ],
    relatedLinks: [
      { label: '魔物与高阶悬赏图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '首领攻坚战术指南', path: '/vble/boss-tactics', icon: '🛡️' }
    ]
  },
  {
    id: 'up-north-cave-visit-transition-transaction',
    version: 'v2.2.178',
    date: '2026-10-27',
    title: '北窟门户安全会话守卫与切图异常事务回滚系统',
    category: 'maps',
    categoryName: '地图与转场',
    icon: '🌀',
    tagType: 'info',
    description: '大地图与北窟三层之间引入 NorthCaveVisit 专属门户安全会话节点，具备物理碰撞体指纹校验、递增序号防重放令牌与切图加载失败自动事务回滚能力。',
    highlights: [
      '碰撞体指纹审查：必须具备激活的 CircleShape2D 形状（严格 32px 半径）并附带 click_move_portal 标志，杜绝空门误触',
      '防重放单次消费令牌（capture/consume）：递增 _serial 生成专属令牌，使用即销毁，阻断重放转场请求',
      '切图失败事务回滚（begin_transfer/rollback）：遇加载失败平滑恢复四项关键位置（世界/地宫/剧情/返回路径）并重置过渡锁',
      '全域地貌拓扑导览（DungeonsView）同步标注转场事务守卫与安全回滚机制',
      '底层架构大典（SystemsView）收录会话节点弱引用生命周期与多事件退役规范'
    ],
    relatedLinks: [
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-bounty-equipment-compare-replacement-and-reason',
    version: 'v2.2.177',
    date: '2026-10-27',
    title: '悬赏奖励装备替换对象透视与结构化拒绝原因解析大典',
    category: 'equipment',
    categoryName: '装备与配装',
    icon: '⚖️',
    tagType: 'warning',
    description: '酒馆悬赏奖励装备对比模块接入 replacement_text 槽位对象透视与 COMPARE.REASON_TEXT 结构化拒绝原因权威映射，提供单件替换前后直观对比、空槽同件识别与只读安全保障。',
    highlights: [
      '配装模拟器（ArmorySimulatorView）上线【酒馆悬赏奖励装备假设替换与拒绝原因透视】专题指南',
      '槽位替换对象透视（replacement_text）：精准读取当前槽位装备，生成「当前 [槽位]：[装备A] ➔ 假设替换为：[奖励B]」',
      '空槽与同件感知：当前槽位未穿戴时提示「空槽」；已装备同件时注明「当前已装备同件；本次假设不额外叠加」',
      '结构化拒绝原因转译：当 status 为 unavailable 时，根据 REASON_TEXT 确切提示冲突（如双手武器与副手盾冲突、职业不可穿戴等）',
      '底层架构大典（SystemsView）同步收录只读守卫、副手逐手结算与弱引用快照票据防御规范'
    ],
    relatedLinks: [
      { label: '神兵矩阵与配装模拟', path: '/vble/armory', icon: '⚔️' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '悬赏与探索资料', path: '/vble/sidequests', icon: '📜' }
    ]
  },
  {
    id: 'up-north-cave-save-and-catalog-integration',
    version: 'v2.2.176',
    date: '2026-10-27',
    title: '北窟三层正式收录剧情地图目录与24图全域持久化扩展',
    category: 'maps',
    categoryName: '地图与存储',
    icon: '💾',
    tagType: 'success',
    description: '北窟三层正式入驻剧情地图全量目录（StoryMapCatalog），加入极北高阶区域等级名录（Lv.45~60），持久化引擎全面扩展 24 处正式可选地宫的现场断点恢复与安全存档准入体系。',
    highlights: [
      '剧情地图目录（StoryMapCatalog）正式挂载 north_cave_route 三层配置，统一纳入 optional_route_is_open 门禁管理',
      '区域等级归属（area_levels.json）：北窟三层正式定级极北深渊 Lv.45~60，全域地貌大典同步更新探索推荐',
      '现场进度存档（GameStateSave.can_save_progress）：24 处可选地宫支持在场保存与脚点复原（_uses_saved_cave_position）',
      '读档格式安全校验（_valid_optional_map_payload）：严格审查有限坐标与步进模式，拒绝非法脏档回填',
      '宿主弱引用生命周期观察器（StoryMapScene）：多事件退役机制防跨周目与换档悬挂回调，保障单机长周期游玩稳定性'
    ],
    relatedLinks: [
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' },
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-northern-route-query-model-and-topology',
    version: 'v2.2.175',
    date: '2026-10-27',
    title: '大陆北境通路查询模型与九大连通秘境全域拓扑体系',
    category: 'maps',
    categoryName: '地图与追踪',
    icon: '🌐',
    tagType: 'info',
    description: '接入 NorthernRouteQueryModel 大陆北境通路有向图谱查询模型，基于白名单身份 IDS、四大大陆根入口（ROOTS）与队伍等级准入策略，向玩家动态呈现北境地下秘境的层间连通与返场来源向导。',
    highlights: [
      '全域场景名录（ScenesView）上线【大陆·北境通路九图互联拓扑指南】，系统梳理冰河洞窟、山脊坑道、北脊关与北窟四大根入口',
      '九大白名单地图（IDS）：严格限定 glacial_cave 1~3、ridge_tunnel 1~2、north_pass 与 north_cave 1~3，杜绝非白名单房间泄露',
      '队伍等级准入审查：提取前五人等级矩阵（party_projection）结合 POLICY.evaluate 评测，未达开放资格的通路静默隐藏',
      '现场物理 Area 监测：大陆入口必须匹配可见且启用的物理碰撞体，山脊坑道东口严格验证同一 RidgeTunnelSites 实例',
      '底层架构大典（SystemsView）同步收录弱引用票据自毁（WeakRef & revoked）与零超游零传送的只读工程规范'
    ],
    relatedLinks: [
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-north-cave-route-and-sites-system',
    version: 'v2.2.174',
    date: '2026-10-27',
    title: '北窟三层路线双向门禁与地下景物调查系统大典',
    category: 'maps',
    categoryName: '地图与追踪',
    icon: '🏔️',
    tagType: 'success',
    description: '全域地貌拓扑导览与底层架构大典实装北溟南岸北窟三层地下路线（NorthCaveRoute）双向门禁、龙骑士第2章解禁节拍（ch02_restore_trust）与原场景景物调查（NorthCaveSites）纯读核验体系。',
    highlights: [
      '地貌拓扑大典（DungeonsView）新增【北溟南岸·北窟三层地下秘境路线指南】，收录一层风口、二层回廊与三层晶腔全部出生基准与双向门禁坐标',
      '主线节拍 GATE_BEAT (ch02_restore_trust)：严格要求完成龙骑士第2章【重拾信任】任务，未达成时世界入口安全锁定',
      '大地图自动门几何避让：大地图返场落脚点 (1200, 268) 严格校验，精确避让旧北脊关 (loc_north_pass) 32px 自动门重叠触发圆',
      '原场景景物纯读交互（NorthCaveSites）：风口石刻、回廊铭文与晶腔核心交互严格核验 host、story_map、active_party 与周目，零数据库副作用',
      '底层架构大典（SystemsView）同步收录 NorthCaveRoute 与 NorthCaveSites 底层相邻跃迁控制与纯读隔离规范'
    ],
    relatedLinks: [
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域场景名录', path: '/vble/scenes', icon: '🏘️' }
    ]
  },
  {
    id: 'up-item-target-switch-and-north-cave-route',
    version: 'v2.2.173',
    date: '2026-10-27',
    title: '道具菜单同伴目标快捷轮转与北窟三层路线拓扑系统',
    category: 'ui',
    categoryName: '界面与体验',
    icon: '🔄',
    tagType: 'success',
    description: '道具菜单接入 ItemUITargetSwitch 快捷目标轮换控制器（上一位/下一位同伴循环），并实装北窟三层路线环境（NorthCaveRouteTopology）与安全落脚点（safe_foot）防穿墙机制。',
    highlights: [
      '道具全谱系大典（ItemsView）接入使用对象与许可提示，明确重要道具保护、营地帐篷范围与单体/全体指向',
      'ItemUITargetSwitch：在标题栏接入同伴快捷切换按钮，修订版本戳（Revision Stamp）失效旧回调，杜绝错选',
      '北窟三层路线拓扑（north_cave / corridor / crystal）：自动隐藏旧未接文字，坐标校验 safe_foot 防止玩家穿墙落空',
      '底层架构大典（SystemsView）同步收录两项组件的零持久化安全原则与三层地下拓扑连贯性规范'
    ],
    relatedLinks: [
      { label: '道具与消耗品大典', path: '/vble/items', icon: '🎒' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-monster-known-moves-whitelist-system',
    version: 'v2.2.172',
    date: '2026-10-27',
    title: '魔物已击败快照已知招式白名单解析与四维分类体系',
    category: 'npc',
    categoryName: 'NPC与悬赏',
    icon: '👾',
    tagType: 'info',
    description: '接入 MonsterKnownMoves 已击败魔物快照已知基础招式白名单服务，支持物理招式、魔法招式、MP吸收与状态招式四维精细化分类呈现，杜绝参数泄露与虚构预测。',
    highlights: [
      '魔物大图鉴（MonstersView）详情弹窗升级：特技序列新增已知基础招式类别徽章（物理/魔法/MP吸收/状态）',
      '直接解析已击败快照：仅呈现已收录快照中的直接基础招式，旧档缺 AI 不推定普攻或补写数据',
      '严格参数白名单过滤：屏蔽内部 AI 判定条件、出招概率、执行间隔与资源路径，同名同型智能去重',
      '权威纯读安全守卫：不执行怪物 AI 步进推算下一招，底层架构大典（SystemsView）同步收录解析规范'
    ],
    relatedLinks: [
      { label: '魔物与高阶悬赏图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '首领攻坚战术指南', path: '/vble/boss-tactics', icon: '🛡️' }
    ]
  },
  {
    id: 'up-encyclopedia-region-view-topology',
    version: 'v2.2.171',
    date: '2026-10-27',
    title: '大地图区域百科风土拓扑与双界调色板视图架构',
    category: 'maps',
    categoryName: '地图与追踪',
    icon: '🗺️',
    tagType: 'info',
    description: '接入 EncyclopediaRegionView 独立区域风土拓扑预览系统，支持精确海岸线水域多边形、山脉丛林古道矢量渲染、光暗双界调色板与多入口巡回漫游导航。',
    highlights: [
      '全域场景名录（ScenesView）接入大地图百科区域风土拓扑标识，呈现海岸多边形、山脉、森林与古道网络',
      '纯画布轻量变换：绝不创建探索场景、主相机或玩家物理实体，实现零损耗纯读预览',
      '光暗双界调色板（MAP.get_palette）：根据 is_dark 自动流转明亮光之界与逆转暗之界色彩基底',
      '多入口巡回居中对焦：支持前一个/后一个入口一键漫游对齐，手势拖拽作用域安全隔离',
      '底层架构大典（SystemsView）收录该视图的架构边界与只读守卫规范'
    ],
    relatedLinks: [
      { label: '全域场景与城镇生态', path: '/vble/scenes', icon: '🏘️' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-job-skill-eligibility-and-item-use-summary',
    version: 'v2.2.170',
    date: '2026-10-27',
    title: '职业特技战斗入列资格判读与道具使用智能摘要体系',
    category: 'ui',
    categoryName: '界面与体验',
    icon: '📜',
    tagType: 'success',
    description: '接入 JobSkillDescriptionEligibility 职业特技全息解锁与入列三要素审查架构（当前任职、JLV阶梯、剧情传承），并实装 ItemUIUseSummary 道具菜单使用合同动态摘要系统。',
    highlights: [
      '职业转职树（JobsView）全面补充战斗特技入列与资格判读守卫说明，严格审查当前任职、JLV 与剧情旗标',
      '无资格技能清晰反馈：未就任标明“当前未任此职业”，JLV不足标明“尚需 JLV X”，剧情断点标明“尚缺额外剧情传承”',
      'ItemUIUseSummary 动态摘要：精准识别重要道具（不可直接使用或丢弃）、休息道具宿营许可（使用对象：当前全队）、菜单可用性与单体指向目标',
      '底层架构大典（SystemsView）同步收录两项只读提示组件的无损阅读契约与纯读守卫规范'
    ],
    relatedLinks: [
      { label: '职业转职与特技树', path: '/vble/jobs', icon: '🎭' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '道具大典与商铺道具', path: '/vble/items', icon: '🎒' }
    ]
  },
  {
    id: 'up-equipment-presets-and-magic-learning-source',
    version: 'v2.2.169',
    date: '2026-10-27',
    title: '全员装备三预设快照管理与魔法教材来源双轨溯源系统',
    category: 'equipment',
    categoryName: '装备与强化',
    icon: '🎽',
    tagType: 'info',
    description: '实机正式接通 EquipmentPresets 多套配装方案管理（每角色 3 份独立快照）与 MagicUILearningSource 魔法教材来源双轨透视，支持装备快照捕获、差值演算与共享/个人教材精准溯源。',
    highlights: [
      '配装模拟器（ArmorySimulatorView）接入三套预设方案切换控制栏，支持对每位角色独立进行方案保存与一键应用',
      '六大合法槽位契约（weapon, offhand, shield, head, armor, accessory）完整校验，兼顾忍者天然二刀流与缺件容错',
      'MagicUILearningSource：在魔法详情中精确区分【队伍共享教材】与【本人专属教材】，结合当前职业输出动态施法资格解释',
      '底层架构大典（SystemsView）新增两项核心组件的纯读门禁、差值演算与无状态泄漏安全规范'
    ],
    relatedLinks: [
      { label: '神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '魔法与技能图鉴', path: '/vble/teachings', icon: '✨' }
    ]
  },
  {
    id: 'up-save-inspection-and-bounty-equipment-compare',
    version: 'v2.2.168',
    date: '2026-10-27',
    title: '外部存档备份完整性预检与悬赏神装瞬时假设对照系统',
    category: 'equipment',
    categoryName: '装备与强化',
    icon: '🛡️',
    tagType: 'warning',
    description: '新增 SaveBackupInspection 外部存档完整性与字段安全预检体系，支持 8 MiB 限制保护、双哈希前后比对与五记录分页无损投影；领赏前同步接入 BountyRewardEquipmentCompare 瞬时假设对照服务，实现零入包零修改的换装属性穿透预测。',
    highlights: [
      'SaveBackupInspection 存档自检防线：导入前对比前后字节哈希防篡改，8 MiB 保护，整单整份严格把关，纯读无副作用不写活跃档',
      '五份记录分页投影：支持多页结构化查看备份条目的角色配置、物语章节与时间戳，容量超限显式提示',
      'BountyRewardEquipmentCompare 瞬时假设对照：借正式 Offer 假设替换右手与防具，不初始化实体、不写入背包、不触碰 GameState',
      '在编在控与双持基底严密适配：精确过滤在控角色与忍者双持底座，杜绝假模型与空集穿透',
      '系统架构体系（SystemsView）与神兵模拟器（ArmorySimulatorView）全面上线对应架构卡片与技术要点'
    ],
    relatedLinks: [
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '魔物与高阶悬赏图鉴', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-bounty-hud-and-tavern-intel-system',
    version: 'v2.2.167',
    date: '2026-10-27',
    title: '大地图实时悬赏巡航 HUD 与酒馆微醺情报点单体系',
    category: 'maps',
    categoryName: '地图与追踪',
    icon: '🧭',
    tagType: 'success',
    description: '实装大地图独立悬赏巡航图层 BountyTrackingHUD 与动态巡航标记 Marker，支持 Rank D～S 全五阶悬赏的行进引导与领赏交接自动切换；同时接入王城酒馆淡麦酒醒酒步距仿真与矮人黑啤怪物属性情报浏览器。',
    highlights: [
      'BountyTrackingHUD：CanvasLayer 5 独立非侵入式悬赏巡航层，未破时指示神殿目标点位，击破后自动导向晨辉酒馆领赏员',
      '三旗强校验与幂等安装：读取 accept/victory/complete 真实布尔，遇换档或退图彻底退役旧实例，无残留幽灵标记',
      '酒馆淡麦酒 (10G) 微醺物理仿真：1～2杯微醺、3杯起醉酒，每次饮酒后需在当前酒馆实际走动 30 步醒酒，静止与撞墙不计步，离馆即清醒',
      '矮人黑啤 (50G) 属性情报点单：购买解锁沼泽洞窟绿色粘液怪元素弱点与全倍率，常驻 tavern_monster_intel_browser 永久免费回看',
      '支线探索大典（SidequestsView）与底层架构体系（SystemsView）同步收录两项新系统的运行机制与只读守卫原则'
    ],
    relatedLinks: [
      { label: '系统底层架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '支线任务与探索资料', path: '/vble/sidequests', icon: '📜' },
      { label: '魔物与高阶悬赏图鉴', path: '/vble/monsters', icon: '👾' }
    ]
  },
  {
    id: 'up-bestiary-physical-multiplier-bounty-index',
    version: 'v2.2.166',
    date: '2026-10-27',
    title: '魔物图鉴常驻物理承伤透视与酒馆高阶悬赏联查系统',
    category: 'npc',
    categoryName: 'NPC与悬赏',
    icon: '👾',
    tagType: 'info',
    description: '魔物图鉴全面打通酒馆高阶悬赏联查链路与常驻物理承伤因子（Physical Multiplier）透视，支持全状态免疫穿透标记、元素弱点克制、酒馆通缉令专属入口与全域地貌拓扑多向深链。',
    highlights: [
      '魔物大图鉴新增【酒馆悬赏猎物】专属分类页签与高辨识度悬赏等级勋章（Rank A 强化奇美拉、Rank S 死神之眼、Rank B 僵尸龙等）',
      '接入常驻物理承伤因子模型：依据正式击败快照展示基准承伤倍率（不含临时防御与最终公式浮动），杜绝假推定与数值幻觉',
      '全状态免疫与异常穿透提示：区分首领/高阶悬赏强免疫机制与常规原野怪异常附着特性',
      '酒馆悬赏令直通车：魔物详情中提供前往【BOSS 战术攻坚指南】与【酒馆悬赏委托】的一键跳转，实现图鉴、战术、任务三端互联',
      '全域地貌拓扑导览页（DungeonsView）新增主线 44 节拍雷达、首领战术指南与全域魔物图鉴的四维快速导航矩阵'
    ],
    relatedLinks: [
      { label: '魔物与悬赏图鉴', path: '/vble/monsters', icon: '👾' },
      { label: '首领攻坚战术指南', path: '/vble/boss-tactics', icon: '🛡️' },
      { label: '全域地貌拓扑导览', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-main-story-resident-marker-registry',
    version: 'v2.2.165',
    date: '2026-10-27',
    title: '主线目标地图追踪与真实居民来源登记系统',
    category: 'maps',
    categoryName: '地图与追踪',
    icon: '🧭',
    tagType: 'success',
    description: '全面接入主线全部44个节拍目标与当前地图雷达联动，并建立单宿主弱引用真实居民来源登记器 ResidentSourceRegistry，实现居民实体的动态定位、只读门禁与安全退役机制。',
    highlights: [
      '主线全章节（ch01～ch12 全部44个节拍任务）公开方位支持HUD雷达与大地图Marker精准联动，严格保持只读八字段数据结构，不改变原任务流程',
      '引入 ResidentSourceRegistry：每个正式地图Scene独立挂载唯一临时登记器节点，采用弱引用隔离，无全局静态强引用泄漏风险',
      '完善的纯读查询门禁（Lookup）：在发生转场、过场剧情、对白锁定、菜单打开或神殿机关覆盖时自动拒绝授标，阻断临时异常，解除锁定后无缝自动恢复',
      '探索安装器挂钩（Hook）：ExplorationResidents 在NPC实体创建并装配完外观后安全登记，三段主线 provider 分别沿精确任务ID分派真实活实体',
      '所有查询纯读无副作用，不擅自修改 GameState 或 NPC 状态，生命周期随地图切换或周目变更彻底退役'
    ],
    relatedLinks: [
      { label: '主线剧情与世界地图', path: '/vble/story', icon: '📖' },
      { label: '功能路线图与实装规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-rank-a-s-high-tier-bounties',
    version: 'v2.2.164',
    date: '2026-10-26',
    title: 'Rank A 强化奇美拉与周目通关专属 Rank S 死神之眼高阶悬赏',
    category: 'npc',
    categoryName: 'NPC与悬赏',
    icon: '⚔️',
    tagType: 'warning',
    description: '晨辉王城酒馆看板高阶悬赏全面解禁：完成D/C/B级后开放Rank A强化奇美拉，完成A级且周目通关后开放终极Rank S死神之眼讨伐，击破可领取丰厚神装奖励。',
    highlights: [
      'Rank A 强化奇美拉：位于混沌神殿南侧中央通道专属点位，Lv5普通完整模板，击破后领赏耐火斗篷（火伤×0.5）×1、护盾指环×1与35000G',
      'Rank S 死神之眼：周目通关专属高阶悬赏，不死系首领模板，击破后领赏钻石胸甲（雷伤×0.5）×1、盗贼小手（速度+4）×1与100000G',
      '严格前置门禁与周目清理：新周目清理当轮悬赏进度，必须重新通关与前置领赏，继承装备不代替本轮资格',
      '三项奖励均具有背包容量后一次性发放，容量不足保留待领，杜绝重复领奖漏洞'
    ],
    relatedLinks: [
      { label: '悬赏与探索资料', path: '/vble/sidequests', icon: '📜' },
      { label: '战术配置与BOSS攻坚', path: '/vble/boss-tactics', icon: '🛡️' }
    ]
  },
  {
    id: 'up-rank-b-zombie-dragon-quick-menu',
    version: 'v2.2.163',
    date: '2026-10-25',
    title: 'Rank B 僵尸龙讨伐与战斗快捷菜单入屏改善',
    category: 'ui',
    categoryName: '界面与体验',
    icon: '📜',
    tagType: 'info',
    description: '本周目D级、C级均完成并领赏后，晨辉酒馆看板开放B级僵尸龙讨伐。混沌神殿专属目标击破后可领取秘银盾×1、圣水×10与15000G。战斗快捷菜单及开关改善屏幕边缘定位与开合焦点。',
    highlights: [
      'B级目标位于混沌神殿南侧中央通道，依据原僵尸龙出现位置资料适配专属来源，使用原Lv5普通模板、75%可逃；保留原章节与队伍等级门禁，普通同种击杀不算悬赏完成',
      '一次领赏：秘银盾（防御8、魔防2、物理回避12%，无职业限制）×1、圣水（对不死系造成100伤害）×10、15000G；容量不足可稍后领取，重复领奖不再发放',
      '新周目清本轮D/C/B进度，合法既有奖励按原规则继承；继承物不能替代本轮前置或完成。混沌神殿原普通生态与加兰德保持原样，本次适配不含金字塔、骨龙Boss、龙骨重盾或Lv28～38挑战',
      '战斗快捷菜单：展开时菜单、逃跑按钮与开关完整入屏，收起后开关仍可见；关闭恢复开关焦点，收起后Tab跳过隐藏动作。原有暂停、逃跑许可与提示保持一致',
      '快捷菜单已核中英日显示及一个同比缩窗代表；B级沿准确合成胜利的隔离证据，尚无自然战斗或完整跨图验收，不宣称全场景、全分辨率或全平台覆盖'
    ],
    relatedLinks: [
      { label: 'B级悬赏与探索资料', path: '/vble/sidequests', icon: '📝' }
    ]
  },
  {
    id: 'up-rank-c-marsh-scorpion-bounty',
    version: 'v2.2.162',
    date: '2026-10-25',
    title: 'Rank C 沼泽毒蝎讨伐：本周目D级领赏后开放',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '📜',
    tagType: 'info',
    description: '原晨辉酒馆看板新增C级悬赏，完成本周目D级领赏后可明确接取。前往原沼泽洞窟地下一层西廊的专属毒蝎，击破后返回原领赏员领取秘银匕首×1、万能药×3和5000G。',
    highlights: [
      '原毒蝎为Lv5普通模板，可以逃跑重试；普通同种击杀不算专属目标，保留原章节与队伍等级入场门禁',
      '奖励一次发放：秘银匕首（2003，物攻10，无附带技能）×1、万能药（12，解除多种异常）×3、5000G；容量不足可稍后重领，重复领奖不再发放',
      '新周目清本轮D/C进度，合法既有奖励按原规则继承；继承物不能替代本轮D领赏或C完成',
      '这是原沼泽B1西廊与现有毒蝎的适配，不含原稿曼陀罗、浮岛、施毒被动或Lv15～25挑战；既有隔离验证使用准确合成胜利，不代表自然战斗、完整跨图或真人游玩验收'
    ],
    relatedLinks: [
      { label: 'C级悬赏与探索资料', path: '/vble/sidequests', icon: '📝' }
    ]
  },
  {
    id: 'up-tavern-buzz-geography-display-languages',
    version: 'v2.2.161',
    date: '2026-10-25',
    title: '显示语言设置、晨辉微醺与已购路线回看',
    category: 'ui',
    categoryName: '界面与体验',
    icon: '🍺',
    tagType: 'info',
    description: '原设定“声音与显示”新增中文 / English / 日本語选项，保存为系统偏好并即时更新已支持文字。晨辉淡麦酒新增本次访问的微醺与醒酒，已购路线可在地理卷酒馆详情回看；其余未翻译文字仍为中文。',
    highlights: [
      '显示语言：原设定第一页“声音与显示”内选择中文 / English / 日本語，沿原系统偏好保存，独立于游戏存档和新周目；默认及无效配置回中文，恢复默认也回中文',
      '首购10G记一杯；已购免费重读不计杯，明确选择“再来一杯 10G”才续杯。1～2杯微醺，3杯起醉酒；30实际移动步后逐渐清醒，离馆立即清醒，酒量不存档',
      '醉酒时仅晨辉独立淡麦酒侍者在原报价前多说一句；醉步、色散与摇镜遵循原屏幕震动设置，关闭时抑制动效，不改变身体、碰撞、速度或战斗',
      '原地理卷晨辉酒馆详情：已访问、本档已购且当前路线可核实时追加“已购情报”；换档按本档资格显示，不新增传闻页或购买费用',
      '局部中英日范围：原五个战斗按钮、敌人先攻击与战斗胜利两条提示、原职业页战士与龙骑士名称。缺键回退中文；剧情、物品说明与其它职业维持原文'
    ],
    relatedLinks: [
      { label: '酒馆探索情报', path: '/vble/sidequests', icon: '📝' }
    ]
  },
  {
    id: 'up-ale-route-command-languages-sq05-reward',
    version: 'v2.2.160',
    date: '2026-10-25',
    title: '淡麦酒首档路线情报、五个战斗按钮语言显示与远洋硬木说明',
    category: 'ui',
    categoryName: '界面与体验',
    icon: '🍺',
    tagType: 'info',
    description: '晨辉清冽淡麦酒首购10G提供现有石径通往始源神殿的路线，已购可免费重读。战斗菜单五个按钮支持中英日显示及中文回退。SQ-05仍奖励远洋硬木×1与800G，持有硬木让帆船普通巡航达到原冲刺速度，冲刺速度不变。',
    highlights: [
      '淡麦酒：沿晨辉郊外中央石径向北进入始源神殿；查看、取消与金币不足不扣钱，已购后同处免费重读；本档不包含北林暗道、宝箱计数或微醺效果',
      '五个战斗按钮：攻击 / Attack / たたかう、魔法 / Magic / まほう、特技 / Ability / アビリティ、防御 / Defend / ぼうぎょ、逃跑 / Flee / にげる；缺少译文或不支持的语言回退中文',
      '语言显示范围仅限这五个按钮及其完整提示；尚无语言设置入口，不代表物品、剧情或全游戏三语完成',
      '远洋硬木保留重要物品身份与原奖励；仅作用于帆船巡航。新周目保留硬木，航路与帆船仍须重新取得，旧物不能代替本轮接取或领奖'
    ],
    relatedLinks: [
      { label: '支线任务与探索资料', path: '/vble/sidequests', icon: '📝' }
    ]
  },
  {
    id: 'up-sq-all-chains-and-tavern-bounty-system',
    version: 'v2.2.159',
    date: '2026-10-24 23:30',
    title: '全域支线 SQ-01~09 链条接通、酒馆首个 Rank D 悬赏闭环、战斗意图预告与 Metal 保存/渲染核验全面落地',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⚔️',
    tagType: 'success',
    description: '全域探索支线 SQ-01 至 SQ-09（包括家传项链、神殿残卷解锁 Cura、飞龙草药与大地图皮靴、迷雾笛音与防混乱胸针、海怪清剿令与远洋硬木航速提升、烬堡遗物箱与火属性烬卫之剑、丢失发条与护盾指环兑换、绿洲甘泉与舞者发带、老骑士断剑与圣殿骑士盾）全量接通并完成严格存档/周目来源校验；首个晨辉酒馆 Rank D 悬赏「杀人毒蜂讨伐」闭环落地（看板揭单、郊外专属遭遇、领赏员判定、银手镯/特级以太/1500G 原子发奖防刷）；战斗系统新增认证预告施法、意图卡片及多目标/同名敌人序号排版；完成 Metal 真实渲染下的多槽位存档/读档标题修复与任务页面长文本阅读检验；大地图飞空艇 BGM 动态潜压与战后原曲平滑恢复已就绪。',
    highlights: [
      'SQ-01~09 全链条支线闭环：涵盖项链、残卷、飞龙靴、精灵胸针、硬木帆船加速、烬卫火剑、发条核心、舞者发带与圣殿骑士盾，全部接通任务日志与周目继承校验',
      '首个酒馆 D 级悬赏看板（Rank D·杀人毒蜂讨伐）：看板接取、郊外专属追猎遭遇、领赏员一次性交付、银手镯+特级以太+1500G 防刷原子发奖',
      '战斗系统进阶：已学会技能意图卡预告施法、同名怪实例序列排版与 tooltip 完整描述保护',
      'Metal 真实渲染与系统体验：修复存档页槽位真实标题展示、长文本任务页视口阅读、莫古网信件回读与大地图飞空艇音量动态潜压'
    ],
    relatedLinks: [
      { label: '支线任务与探索资料', path: '/vble/sidequests', icon: '📝' },
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-batch-summary-scenes-npc-ui-quota-zero-upload',
    version: 'v2.2.158',
    date: '2026-10-24 00:15',
    title: '阶段汇总：20 项独立场景布景、既有居民可选回复与个人闲谈续作、29 项键盘焦点/读取/存档校验修复，并已上传 Codeup',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '📦',
    tagType: 'info',
    description: 'v2.2.157 之后至 50bcd4acc 的本地仓库提交汇总（共 92 条非门户提交：37 feat、29 fix、26 docs）。场景方面新增 20 项隔离或原创布景提交，包括沃水母镇与静态水闸棚、帝都西南门静态庭院、织造城西门、露莎港口街、纱塔层与镜廊、克尔卜村、柔窝小屋、烛灯与自然教村落基座、富加演出台、利恩与宫北门、北关山廊、叶庭与法尔加巴德、卡波渔村南码头、伊斯托里镜村与摩尔村、利克斯三屋村、沉船浅滩甲板、蒸汽驳船内舱以及竞技场门厅与坑厅等。NPC 方面继续在既有居民与固定反馈中追加个人闲谈及可选回复（宁静村家人、驿道信使、宫廷居民、伤兵/档案官/难民、海角工头与老水手、信号兵/市民/船匠、洞窟侍从、帝都平民、工厂与古王遗都居民及遗物注记等），不新增人物与剧情事实。系统方面修复多处键盘焦点与可读性（职业页滚动、结局长文本键盘阅读、战斗奖励回执、升级详情、商店/魔法/能力说明、邮件表单焦点包含、存档确认与列表重建后选中项可见、标题菜单续玩入口留在视口内等）、存档与设置的类型化读取与非法数值拒绝，以及单目标敌方指令锁定消费。网页门户侧补齐 Node 类型声明并隔离生成的 Vite 配置；本次最终提交已含 Codeup 额度归零上传记录（50bcd4acc），远端 origin 与本地分支一致。',
    highlights: [
      '92 条非门户提交汇总：37 项功能、29 项修复、26 项文档/验证记录，工作区干净且已与 origin/codex/minimal-2d-scene-foundation 一致',
      '20 项场景布景提交：沃水母镇、帝都西南门、织造城西门、露莎港口街、纱塔、克尔卜/柔窝/烛灯/自然教等村落与竞技场门厅坑厅等，均为隔离静态布景，未改变既有地图注册',
      '居民个人闲谈与可选回复持续追加，并以固定反馈 5 句收尾；不新增人物、任务、奖励或剧情事实',
      '键盘焦点、长文本读取、存档与设置读取校验、单目标敌方指令锁定等 29 项修复已提交',
      '后续同步以实际提交为准：本条为汇总，未逐条列出每次 QA 的断言数；不代表真人视觉验收'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-archive-west-static-76-puzzle-retry-focus-job-initial-focus',
    version: 'v2.2.157',
    date: '2026-10-23 20:20',
    title: '古卷西翼静态组件实装（累计达 76 景）、职业页首次进入当前职业卡焦点授予 & 高级机关冷却期间焦点保护',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '📚',
    tagType: 'success',
    description: '独立静态场景组件新增【古卷西翼独立静态 (archive_west / archive_west_static_environment.gd)】（32959e0b6）：palace 主题，复用王宫地砖/地毯、两根原 52×28 宫柱（offset [-48,-90]）与秘法书库四座原 152×72 书架（128PNG 2倍缩放、offset [-64,-123]）加四道完整墙与四边界共 14 处碰撞实体；验证书架前景遮挡（z=2 / alpha=0.42）与离开复原（z=0 / alpha=1.0）、152×72 完整脚底全程阻挡及 16 条公开精确路径（3/3 用例零诊断），全域独立静态场景组件原型累计达 76 处！同时队伍菜单职业页（job_page.gd，f174fc2a1）在 _ready() 完成初始化后将键盘焦点自动授予当前职业卡（JobCell_%s），若缺卡或不可用则安全回退至底部返回按钮（BackButton），通过 8/8 用例 813 断言零诊断；机关解谜面板（decrypt_module.gd，7f8fe2bfe）扩展 _refresh_view() 焦点恢复条件，当高级机关进入重试冷却（_waiting_for_retry）导致确认键禁用且原焦点在确认键时，优先聚焦仍可用的提示按钮（_hint_button），否则回退至题目选择框或返回按钮（14 项检查零诊断）。',
    highlights: [
      '古卷西翼（archive_west）14 实体（含四座 152×72 秘法书架与两根 52×28 宫柱）、前景遮挡半透明（0.42/1.0）与 16 条公开精确路径验证通过（3/3 零诊断），全域独立静态组件达 76 处',
      '职业页首次进入焦点授予（job_page.gd）：换场进入职业页后在 _ready() 自动聚焦当前选中职业卡（JobCell_%s），缺卡回退 BackButton（8/8 用例 813 断言零诊断）',
      '高级机关重试冷却焦点保护（decrypt_module.gd）：_waiting_for_retry 期间确认键禁用时，自动将焦点转交可用提示按钮（_hint_button）或选择框/返回键（14 项检查零诊断）'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-personal9-gift-npc-dialogue',
    version: 'v2.2.156',
    date: '2026-10-23 18:25',
    title: '第十二批 9 位赠礼与重要对白人物个人闲谈扩充（累计达 155 条新尾句）',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🎁',
    tagType: 'success',
    description: '第十二批既有赠礼与重要对白人物在 exploration_residents.json 正式补入宁静村埃尔文、王宫侍女春晖、世界树精灵女王希尔菲、人鱼湾海底老巫母、焦土烬堡小琳、织造城良心工匠哈兰、黄昏界营地炊事员、帝都近卫（叛军暗哨 npc_em_rebel）及复苏世界赠礼居民共 9 处节点、9 条个人习惯与情绪尾句（b096da36f，连续十二批累计达 117 个地图节点声明 / 155 条新尾句，连同宁静村首批共 121 处 / 159 条，personal9-static-proof.json）。所有 gift 服务原已领/失败分支与老巫母补领消费者保持不变。',
    highlights: [
      '宫廷与海岸 5 条尾句：埃尔文（放慢呼吸）、春晖（盼曲奇出炉）、希尔菲（当面微笑道谢）、老巫母（放柔目光）、小琳（轻步守望石缝白花）',
      '照料与暗哨 4 条尾句：哈兰（停活让人喘气）、营地炊事员（闻汤气才觉饥肠）、帝都近卫（自问服从本能）、复苏世界赠礼居民（盼人心里暖一点）',
      '连续十二批累计达 117 个地图节点声明 / 155 条新尾句（总计 121 处 / 159 条），完整逆变换与两份独立审阅（personal-court-coast5 / personal-care4）全通过'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-town-service-static-75-puzzle-solved-focus',
    version: 'v2.2.155',
    date: '2026-10-23 18:24',
    title: '原城镇旅店与商铺 5 处静态组件实装（累计达 75 景）& 机关解谜已解题状态操作按钮焦点归还',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏪',
    tagType: 'success',
    description: '独立静态场景组件新增【原城镇旅店与商铺 5 景 (harmonia_inn / harmonia_shop / rusalka_inn / walz_shop / karnak_shop / town_service_static_environment.gd)】（49710b70c）：复用原村屋床铺 84×126 与桌柜 160×64 完整脚底（世界偏移 [-96,-180]）；谐律旅店与露莎旅店各配两床一桌+四墙+四边界共 11 处碰撞实体，谐律商店、沃水商店与火矶商店各配两柜+四墙+四边界共 10 处碰撞实体（谐律/露莎/沃水复用木板木墙与宫式地毯，火矶商店复用石地石墙）；每室各通过 16 条公开精确路径验证（共 80 条路径、10/10 用例 9043 断言零诊断），全域独立静态场景组件原型累计达 75 处！同时机关解谜面板（decrypt_module.gd，f3acc5b39）在 _refresh_view() 的 await _puzzles.send_query 返回后记录当前焦点是否位于 _submit_button 或 _hint_button，当题目变为已解开（solved）且这两枚操作按钮被禁用时，将焦点平滑移交可见可用的题目选择框（_choice）或现场返回按钮（_back_button），14 项检查零诊断。',
    highlights: [
      '原城镇旅店与商铺 5 景（harmonia_inn / harmonia_shop / rusalka_inn / walz_shop / karnak_shop）两旅店各 11 实体、三商铺各 10 实体，共 80 条公开精确路径验证通过（10/10 用例 9043 断言零诊断），全域独立静态组件达 75 处',
      '机关解谜已解题焦点保护（decrypt_module.gd）：_refresh_view() 在确认/提示按钮因已解题禁用时，自动将焦点转交题目选择框（_choice）或返回按钮（_back_button），14 项检查零诊断'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-story-kingdom-travel14-npc-dialogue',
    version: 'v2.2.154',
    date: '2026-10-23 18:22',
    title: '第十一批古王与旅途人物 9 处节点 14 条阶段对白扩充（累计达 146 条新尾句）',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '👑',
    tagType: 'success',
    description: '第十一批古王遗都与旅途人物对白在 exploration_residents.json 正式补入旧酒馆戈闻（初始+王陵指引 2 条）、遗都主街重披战铠戈闻（初始+骑士归来 2 条）、古王陵茜罗（初始+家名承接+修墙展望 3 条）、飞空艇甲板言昭（1 条）、沙月剧场舞台摩陀雅（1 条）、剧场阿扎尔（1 条）、影乡影枫（1 条）、秘法都索菲（初始+贤者传承 2 条）及世界裂口索菲（1 条）共 9 处地图节点、14 个阶段对白数组的个人情绪与习惯尾句（6449a1250，连续十一批累计达 108 个地图节点声明 / 146 条新尾句，连同宁静村首批共 112 处 / 150 条，story-kingdom-travel14-static-proof.json）。保留全部 after_beat / until_beat 条件与传承奖励契约不变。',
    highlights: [
      '古王遗都与王陵 7 条尾句：戈闻旧酒馆双阶段（2）+ 遗都重披战铠双阶段（2）+ 古王陵茜罗三阶段（3），细腻刻画愧疚、自省与家名担当',
      '旅途与前哨 7 条尾句：飞空艇言昭（1）、沙月剧场摩陀雅（1）与阿扎尔（1）、影乡影枫（1）、秘法都索菲双阶段（2）与世界裂口索菲（1）',
      '连续十一批累计达 108 个地图节点声明 / 146 条新尾句（总计 112 处 / 150 条），完整逆变换与两份独立审阅（story-kingdom7 / story-travel7）全通过'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-story-road-sand16-npc-magic-tab-focus',
    version: 'v2.2.153',
    date: '2026-10-23 18:20',
    title: '第十批村长/旅途/沙月 8 处节点 16 条阶段对白扩充（累计达 132 条新尾句）& 战斗 ItemDialog 全禁用魔法页签焦点保护',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🏜️',
    tagType: 'success',
    description: '第十批主线与旅途人物对白在 exploration_residents.json 正式补入宁静村村长阿鲁诺（1 条）、海角镇海盗首领博卡（初始+航路开放 2 条）、焦土烬堡拾荒者独眼（初始+火将战后 2 条）、织造城劳工（初始+松门闩+核心停机 3 条）、沙月城情报掮客（初始+屠戮后+反攻后 3 条）、摩陀雅（返城反攻前/后 2 条 + 贫民区 1 条）及贫民区幸存者（初始+屠戮后 2 条）共 8 处地图节点、阶段对白数组的个人情绪与习惯尾句（6c1d020dd，连续十批累计达 99 个地图节点 / 132 条新尾句，连同宁静村首批共 103 处 / 136 条，story-road-sand16-static-proof.json）；同时战斗条目弹窗（item_dialog_entries.gd，d9c322e78）在 _on_tab_pressed(tab_index) 重建页签与条目后，将直接调用 _selected_button.grab_focus() 改为 call_deferred("_focus_selected_button")，当所选魔法页签因 MP 不足导致条目全禁用或为空时自动回退至返回按钮并保留关闭后焦点守卫（10 项检查零诊断）。',
    highlights: [
      '第十批村长与旅途 8 条尾句：村长阿鲁诺（1）、海盗首领博卡（2）、烬堡独眼（2）、织造城劳工（3），保留全部主线节拍、船只开放与门闩逻辑',
      '沙月主线 8 条尾句：情报掮客（3）、摩陀雅（返城 2 + 贫民区 1，跳过被 until_beat 隐藏的数组）、贫民区幸存者（2），连续十批达 99 处节点 / 132 条新尾句（总计 103 处 / 136 条）',
      '全禁用魔法页签焦点保护（item_dialog_entries.gd）：_on_tab_pressed 改用 call_deferred("_focus_selected_button")，MP 不足全禁用时安全回退焦点至返回按钮（10 项检查零诊断）'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-karnak-keep-static-70-encyclopedia-gallery-focus',
    version: 'v2.2.152',
    date: '2026-10-23 18:18',
    title: '火矶城两层室内静态组件实装（累计达 70 景）& 百科卷画廊资格撤销返回焦点保护',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔥',
    tagType: 'success',
    description: '独立静态场景组件新增【火矶城两层室内 (karnak_keep_1 / karnak_keep_2 / karnak_keep_static_environment.gd)】（c919c8794）：keep 主题（塔改室内，不加火矶塔旗）；复用石地/铺路/墙、两根 56×28 立柱、两座暮色 80×28 静态篝火（64PNG 2倍缩放、offset [-32,-61]，无热伤害）与原 96×96 楼梯图标（首层 1080/360 上二层、二层 200/520 回一层，方向字牌与楼梯矩形完全分离）；首层六墙+四陈设+四边界共 14 处碰撞实体，二层内厅五墙+四陈设+四边界共 13 处实体，每层各通过 16 条公开精确路径验证（共 32 条，4/4 用例零诊断），全域独立静态场景组件原型累计突破 70 处！同时队伍菜单百科卷（encyclopedia_volume_view.gd，1054bbfc6）在 _close_extension 的 previous == "gallery" 分支检查 _gallery_button.disabled，当画廊资格被撤销且按钮禁用而关闭扩展时，改为调用 _focus_list_entry() 将焦点交还当前可读条目或百科返回键（6 项隔离检查零诊断）。',
    highlights: [
      '火矶城两层室内（karnak_keep_1 / karnak_keep_2）首层 14 实体、二层内厅 13 实体（含 80×28 静态篝火与 96×96 楼梯图标），共 32 条公开精确路径验证通过（4/4 零诊断），全域独立静态组件达 70 处',
      '百科卷画廊关闭焦点保护（encyclopedia_volume_view.gd）：画廊资格撤销导致 _gallery_button.disabled 时，_close_extension 自动回退至 _focus_list_entry() 聚焦可读条目或返回按钮'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-gardenia-static-68-story18-npc-legacy-inventory-settings-doc',
    version: 'v2.2.151',
    date: '2026-10-23 18:15',
    title: '园月馆舞台厅静态组件实装（累计达 68 景）、第九批 6 位主线角色 18 条个人闲谈扩充、遗留地图组件 GameState 背包修复 & 改键说明同步',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🎭',
    tagType: 'success',
    description: '独立静态场景组件新增【园月馆独立静态布景 (gardenia_in / gardenia_static_environment.gd)】（8f6f4bc50）：stage 主题，与沙月剧场分开；复用 sand_moon_stage 52×28 舞台柱与 120×60 桌台合同，配置四道完整墙、两根舞台柱、两座桌台及四边界共 12 处碰撞实体与三条王宫地毯条带，通过 16 条公开精确路径验证（2/2 用例零诊断），全域独立静态场景组件原型累计达 68 处！同时第九批主线人物个人闲谈在 exploration_residents.json 正式补入晨辉国王达里安、言昭（王宫/林道）、神殿祭司长、神殿守卫队长、苍岚与忆纱（龙栖岭/工坊/秘法都支援）共 6 位既有剧情人物、9 处地图节点、18 个阶段对白数组的个人情绪与习惯尾句（00a4baa98，连续九批累计达 91 个地图节点 / 116 条新尾句，连同宁静村首批共 95 处 / 120 条，story18-static-proof.json）；遗留地图组件（destructible_prop.gd 与 locked_door.gd，6dc9ad535）将不存在的 GameStateInventory 单例调用统一修正为现有 GameState 自动加载单例（add_gold/add_item/get_item_count/remove_item）；设置说明文档（game/settings/README.md，c0284b4f5）同步操作页实时键位速查、修改操作按键面板与 user://keybindings.cfg 独立持久化说明。',
    highlights: [
      '园月馆独立静态布景（gardenia_in）12 处实体（四墙+两 52×28 舞台柱+两 120×60 桌台+四边界）、16 条公开精确路径验证通过（2/2 零诊断），全域独立静态组件达 68 处',
      '第九批 6 位主线角色 9 处节点共 18 条尾句入库：达里安（2）、言昭（王宫 1 + 林道 2）、神殿祭司长（3）、神殿守卫队长（2）、苍岚（龙栖岭 3 + 秘法都 1）、忆纱（工坊 3 + 秘法都 1），连续九批达 91 节点 / 116 条',
      '遗留地图组件背包引用修复（destructible_prop.gd / locked_door.gd）：改用现有 GameState 单例调用金币与道具增删查接口，通过全脚本编译校验',
      '设置键位文档同步（game/settings/README.md）：完整描述修改操作按键面板、冲突/保留键拦截、确认/取消共用规则与 user://keybindings.cfg 持久化机制'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-palace-surgate-static-67-sentry6-npc-autosave-focus',
    version: 'v2.2.150',
    date: '2026-10-23 18:10',
    title: '巴勒城厅/伯特城厅/萨给特议事厅 3 处静态组件实装（累计达 67 景）、第八批林卫 6 条阶段对白扩充 & 首页自动档到期焦点保护',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏛️',
    tagType: 'success',
    description: '独立静态场景组件新增【巴勒城厅与伯特城厅 2 景 (bal_hall / burt_hall / palace_hall_static_environment.gd)】（f42879eca，复用沃水外坛王宫 floor-1/carpet-1/原 52×28 宫柱与始源石墙，每厅 14 处碰撞实体与 16 条公开精确路径共 32 条，4/4 用例零诊断）与【萨给特议事厅 1 景 (surgate_hall / surgate_hall_static_environment.gd)】（33f0fb5df，keep 主题一层议事厅，四墙四根 56×28 立柱加原村屋 160×64 议事桌台与四边界共 13 处实体，16 条公开精确路径验证 2/2 零诊断），全域独立静态场景组件原型累计达 67 处！同时第八批常驻守卫对白在 exploration_residents.json 正式补入迷雾深林森林哨戒队长（npc_w_sentinel）4 个阶段数组与世界树守树人（npc_w_tree_guard）2 个阶段数组共 6 条个人值守习惯尾句（c4c8b9625，连续八批累计达 82 人 / 98 条尾句，连同宁静村首批共 86 人 / 102 条，sentry6-static-proof.json；同时明确普通商贩欢迎栏 1100×30 / 22px 无滚动容量边界，不追加商贩欢迎语）；首页菜单（main_menu.gd，01b5ee5f0）在 _refresh_scene_autosave_button 中记录隐藏前焦点，当自动档到期隐藏该按钮且首页有效时，将键盘焦点平滑交还给可见可用的开始按钮（MainAction0），保留其它按钮与确认弹层焦点不变（13 项检查零诊断）。',
    highlights: [
      '巴勒城厅（bal_hall）与伯特城厅（burt_hall）双宫殿大厅各 14 实体、各 16 条共 32 条公开精确路径验证通过（4/4 用例零诊断）',
      '萨给特议事厅（surgate_hall）13 实体（含原村屋 160×64 桌台与 56×28 四石柱）、16 条公开精确路径验证通过（2/2 用例零诊断），全域独立静态组件达 67 处',
      '第八批林卫 6 条尾句入库：迷雾深林哨戒队长（初始+海难/枯枝信物/伪王退去 4 数组）与世界树守树人（初始+女王归位 2 数组），连续八批达 82 人 / 98 条（总计 86 人 / 102 条）',
      '首页自动档到期焦点保护（main_menu.gd）：自动档按钮因到期隐藏且原持有焦点时，安全回退焦点至开始按钮（MainAction0），13 项检查零诊断'
    ],
    relatedLinks: [
      { label: '探索世界地图名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '查看未来功能规划', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-isle-shrine-static-64-watch-npc-92-item-focus-dataloader-cycle',
    version: 'v2.2.149',
    date: '2026-10-23 18:05',
    title: '孤屿神殿外殿静态组件实装（累计达 64 景）、第七批 9 居民 11 条警戒/职场对白扩充、道具页焦点归还 & DataLoader 别名循环检测',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⛩️',
    tagType: 'success',
    description: '独立静态场景组件新增【孤屿神殿第一层·孤屿外殿 (isle_shrine / isle_shrine_static_environment.gd)】（fe3e97351）：配置四段铺路、六道完整墙、四根原 56×28 立柱加四边界共 14 处碰撞实体；保留原落点（640/780）、回大陆文字地标（640/880）、室名（640/256）及内殿方向原 96×96 楼梯图标（1080/360，z-1 贴地、字牌上移 -96 分离），通过 16 条公开精确路径验证（2/2 用例零诊断），全域独立静态场景组件原型累计达 64 处！同时第七批 9 位警戒与职场常驻居民在 exploration_residents.json 正式追加 11 条日常尾句（bbbc7fba1，连续七批累计达 80 人 / 92 条尾句，连同宁静村首批共 84 人 / 96 条，watch-workplace11-static-proof.json）；队伍菜单道具页（item_page.gd，e25d8d4e1）修复耗尽恢复药后自动选中不可在此露营的帐篷导致 UseButton 禁用丢焦点的问题（自动回退至 _focus_initial_item()）；DataLoader（data_loader.gd，0b8305a0d）在 _load_dict_resolved 与 load_array 入口执行 path.simplify_path()，拦截通过 ./ 与 ../ 相对路径别名绕过的 JSON 模板循环继承。',
    highlights: [
      '孤屿神殿外殿（isle_shrine）六墙四柱共 14 实体、16 条公开精确路径验证通过（2/2 用例零诊断），全域独立静态组件达 64 处',
      '第七批 9 位警戒与职场居民（码头吊机领班/战舰监控研究员/船坞技师/裂口哨兵双阶段/裂口归来者/晶石观测员/卸甲卫兵/宫门传令员/断后斥候双阶段）共 11 条日常尾句入库',
      '道具页（item_page.gd）在 UseButton 持焦点因剩余道具不可用而转为 disabled 时自动归还列表初始焦点，不抢夺搜索框或底栏焦点（e25d8d4e1）',
      'DataLoader（data_loader.gd）统一使用 path.simplify_path() 规范化递归栈身份，阻断 ./ 与 ../ 路径别名循环继承（0b8305a0d）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-ember-spire-3f-static-63-and-8-ship-crew-dialogues',
    version: 'v2.2.148',
    date: '2026-10-23 18:00',
    title: '再生塔三层内室静态组件齐备（累计达 63 景）& 第六批 4 位船长/随舰船员双阶段 8 条日常心声扩充',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔥',
    tagType: 'success',
    description: '独立静态场景组件新增【再生塔三层内室：一层 (ember_spire)、中层 (ember_spire_2)、顶层 (ember_spire_3)】（ember_spire_static_environment.gd，70c2e0901）：复用始源石地、铺路、完整墙体、原 56×28 立柱、暮色原 80×28 静态篝火（2倍缩放、偏移 [-32,-61]，完整脚底碰撞）与原 96×96 楼梯图标；一层与顶层各设六墙 + 两柱 + 两篝火 + 四边界共 14 处碰撞实体，中层设五墙 + 四柱 + 两篝火 + 四边界共 15 处碰撞实体；方向字牌与楼梯图标完全分离，每层通过 16 条（三层合计 48 条）公开精确路径验证（6/6 用例零诊断），全域独立静态场景组件原型累计达 63 处！同时第六批 4 位航海与飞空艇船员（远洋船长 Captain、随舰轮机员 DeckEngineer、撤离瞭望员 Lookout、撤离补给员 ShipQuartermaster）在 exploration_residents.json 的前后双阶段（lines / lines_after）各追加 1 句共 8 条日常心声尾句（71aefbd4e，连续六批累计达 71 人 / 81 条尾句，eighty-one-static-proof.json）。',
    highlights: [
      '再生塔三层（ember_spire / ember_spire_2 / ember_spire_3）14/15/14 处碰撞实体与合计 48 条公开精确路径验证通过（6/6 用例零诊断），全域独立静态组件达 63 处',
      '第六批 4 位船长与飞空艇船员（远洋船长/随舰轮机员/撤离瞭望员/撤离补给员）前后阶段共 8 条日常心声入库，连续六批累计完成 71 人 / 81 条尾句（连同宁静村首批共 75 人 / 85 条）',
      '诚实边界：63 处静态组件均为独立 Node2D 几何/寻路原型，再生塔暂不触发热伤害、凤凰剧情事件、火防具/尾羽奖励，未注册 StoryMapCatalog 正式入口'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-element-altars-static-60-job-popup-focus-and-18-phase-dialogues',
    version: 'v2.2.147',
    date: '2026-10-23 17:56',
    title: '四元素祀台内室静态组件实装（累计突破 60 景）、第五批 12 居民 18 条阶段/警讯对白扩充 & 职业操作焦点归还修复',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔮',
    tagType: 'success',
    description: '独立静态场景组件新增【四元素祀台内室：风之祀台 (wind_altar_in)、水之祀台 (water_altar_in)、火之祀台 (fire_altar_in)、地之祀台 (earth_altar_in)】（element_altar_static_environment.gd，354364542）：四室复用始源石地、三段铺路、四道完整外墙、四根原 56×28 立柱与中央 96×76 蓝晶石加四边界共 13 处碰撞实体，保留原落点（640/780）与回大陆文字地标（640/880），每室通过 16 条（四室合计 64 条）公开精确路径验证（8/8 用例零诊断），全域独立静态场景组件原型突破 60 处！同时第五批 12 位常驻居民（6 位警讯照料居民 + 6 位带 lines_after/lines_after_flag 双阶段回应的居民，共 18 条尾句）在 exploration_residents.json 入库并完成连续五批 67 人 / 73 条尾句静态校对（seventy-three-static-proof.json，5230a6252）；队伍菜单职业页（job_page.gd，44f3afee9）在 _refresh() 中记录操作浮层（_action_popup）焦点并在重建网格后将焦点归还至当前职业卡（JobCell_%s，11/11 检查零诊断）。',
    highlights: [
      '四元素祀台内室（wind/water/fire/earth_altar_in）各 13 实体、合计 64 条公开精确路径验证通过（8/8 用例零诊断），全域独立静态组件突破 60 处',
      '第五批 12 位居民（远征伤兵/报信修道士/守石侍童甲乙/侍药人/照看岩屋学徒 + 工时记录员/旧酒馆主人/摆渡人/煮茶人/遗迹记录员/普拉博卡逃亡市民前后阶段共 18 条尾句）同步入网',
      '职业页（job_page.gd）修复职业操作成功后 _action_popup 隐藏并重建网格导致的键盘焦点丢失，精准归还焦点至当前 JobCell 且不抢夺底栏焦点（11/11 检查零诊断）',
      '诚实边界：60 处静态组件均为独立 Node2D 几何/寻路原型，四祀台暂不播放晶石异响、不解锁职业、未注册 StoryMapCatalog 正式入口'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-spire-middle-tomb-static-56-and-abyss-refine-focus',
    version: 'v2.2.146',
    date: '2026-10-23 17:50',
    title: '沙脊金字塔第三/四景·中宫与墓室静态组件合拢（沙脊四景齐备，累计达 56 景）& 深渊强化确认键焦点归还修复',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⚱️',
    tagType: 'success',
    description: '独立静态场景组件新增【沙脊金字塔第三景·中宫 (sand_spire_2)】与【第四景·墓室 (sand_spire_3)】（9c136ec28）：沿同表（sand_spire_static_visual.json）追加两室且保留沙脊一层与东阶配置 SHA 不变；中宫配置五道完整墙、两根原 56×28 立柱加四边界共 11 处碰撞实体，回一层（200/520）与王陵方向（1080/280，仅原稿方向文字、未绑骑士王陵）复用 96×96 楼梯图标且字牌分离（2/2 用例 2,310 断言零诊断）；墓室配置四外墙、一具原 208×76 石棺与两根原 56×28 立柱加四边界共 11 处碰撞实体（2/2 用例 2,235 断言零诊断），两室各通过 16 条公开精确路径验证。至此沙脊金字塔四景（沙脊入口/东阶/中宫/墓室，共 72 条公开精确路径）全数合拢，全域独立静态场景组件原型累计达 56 处！同时深渊交易面板（gdscripts/scene/ui/coliseum/abyss_trade_panel.gd，8f8f09ed2）在 _refresh 中记录 _confirm.has_focus()，当强化成功使确认键转为 disabled 时自动将键盘焦点归还至当前选中装备卡（_cards[_selected].grab_focus()，89/89 检查零诊断）。',
    highlights: [
      '沙脊金字塔中宫（sand_spire_2，11 实体 16 路）与墓室（sand_spire_3，208×76 石棺 + 双柱共 11 实体 16 路）验证通过，沙脊四景全数合拢，全域独立静态组件达 56 处',
      '深渊交易面板（abyss_trade_panel.gd）修复装备强化成功后 ConfirmTrade 按钮禁用导致的键盘焦点丢失，精准归还焦点至当前装备卡且不抢夺其他控件焦点（89/89 检查零诊断）',
      '诚实边界：56 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、层间互传或主线推进'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-npc-11-traveler-voices-55-batch-and-keybindings-typed-fields',
    version: 'v2.2.145',
    date: '2026-10-23 17:45',
    title: '第四批 11 位行旅与守望居民对白收官（连续四批 55 人静态校对闭环）& 键位配置强类型字段读取加固',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '📜',
    tagType: 'success',
    description: '第四批 11 位行旅、信差与守望常驻居民在 exploration_residents.json 正式追加日常习惯尾句（ed9979a0b）：涵盖米西迪亚书库管理员（npc_m_archivist）、黄昏界跨界信使（npc_tw_courier）、寻亲人（npc_tw_searcher）、时空裂口测绘信使（npc_wr_survey_courier）、新晶石两界旅人（npc_nc_pilgrim）、永曜帝都停钟看守（npc_em_clockkeeper）、复苏世界修墙工人（npc_rw_builder）、归乡村民（npc_rw_villager）、报平安信使（npc_rw_courier）及艾尔芙城门引路人、沼泽路口歇脚旅人；至此连续四批共 55 位（连同宁静村首批 4 人合计 59 位）常驻居民日常对白扩充完成全表静态还原校对闭环（fifty-five-static-proof.json）。同时系统键位配置（gdscripts/core/input/key_bindings.gd，4032f4323）在 _valid_data 与 _event 中接入 SAVED_FIELDS.read_fields(raw) 与 .get(...) 读取，消除 Dictionary[int, Variant] / Dictionary[NodePath, Variant] 强类型字段报错（12/12 用例 2,035 断言零诊断）。',
    highlights: [
      '第四批 11 位行旅与守望居民（书库管理员/跨界信使/寻亲人/测绘信使/两界旅人/停钟看守/修墙工人/归乡村民/报平安信使/艾尔芙城门与沼泽旅人）日常对白入库',
      '连续四批 55 位（累计 59 位）常驻居民日常对白扩充通过 fifty-five-static-proof.json 全目录基线一致性校对，前端 NPC 名录同步更新',
      'key_bindings.gd 接入 SAVED_FIELDS.read_fields(raw) 与 .get("code"/"ctrl"/"alt"/"shift"/"meta")，覆盖强类型键位配置安全回退与加载（12/12 用例 2,035 断言零诊断）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-spire-east-static-54-and-10-shelter-care-dialogues',
    version: 'v2.2.144',
    date: '2026-10-23 17:41',
    title: '沙脊金字塔第二景·东阶侧室静态组件实装（累计达 54 景）、10 位避难照料岗位居民日常对白扩充 & 王冠回归工具前置检查',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏺',
    tagType: 'success',
    description: '独立静态场景组件新增【沙脊金字塔第二景·东阶侧室 (sand_spire_east / sand_spire_static_environment.gd)】（f880c0460）：沿同表（sand_spire_static_visual.json）追加东阶侧室且完整保留沙脊一层（sand_spire）配置 SHA 与三来源 24 路回归不变；配置沙地、三段铺路、五道完整墙（含短内墙 672/384/192/64）、两根原 56×28 立柱（352/352、928/672）加四边界共 11 处碰撞实体；回一层地标（200/520）复用原 96×96 楼梯图标且字牌上移 -96 分离，东阶内侧（960/280）仅保留室名，通过入口内侧（272/520）与室内站位（928/360）共 16 条公开精确路径验证（新 2/2 用例 2,189 断言 + 一层回归 2/2 用例 2,723 断言零诊断），全域独立静态场景组件原型累计达 54 处！同时第三批 10 位避难与照料岗位常驻居民在 exploration_residents.json 正式追加日常心声尾句（3bbb5499e，累计本轮已扩充 38 位常驻居民对白），且王冠跨进程验证脚本（tools/run_crown_restart_regression.py，3ce10177a）新增缺失测试夹具前置校验（退出码 2 阻断无效复制）。',
    highlights: [
      '沙脊金字塔东阶侧室（sand_spire_east）五墙双柱共 11 实体、16 条公开精确路径验证通过，沙脊金字塔前两景累计 40 路，全域独立静态组件达 54 处',
      '第三批 10 位避难与照料岗位居民（营地避难旅人/黄昏界姓名登记员/补毯人/补给搬运员/疲惫的避难者/裂口营地修补匠/研究助手/帝都疏散书记/分粮人/水道维护员）日常对白入库',
      'tools/run_crown_restart_regression.py 新增 tests/integration/ 依赖脚本前置检查，在复制项目或启动 Godot 前直接以退出码 2 报明外部验证交接依赖',
      '诚实边界：沙脊中宫（sand_spire_2）与墓室（sand_spire_3）尚未搭建，54 处静态组件尚未注册 StoryMapCatalog 正式入口或互传'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-spire-1f-static-53-and-21-workday-resident-dialogues',
    version: 'v2.2.143',
    date: '2026-10-23 17:35',
    title: '沙脊金字塔第一层·三向沙脊入口静态组件实装（累计达 53 景）& 全域 21 位工坊/手艺/学城居民日常对白扩充',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏜️',
    tagType: 'success',
    description: '独立静态场景组件新增【沙脊金字塔第一层·沙脊入口 (sand_spire / sand_spire_static_environment.gd)】（fdf033c6e）：与古王陵（old_kingdom_tomb）保持身份分离，复用沙月城沙地材质（mermaid-bay/terrain/sand-1.png）与石质静态架构，配置四周完整外墙与两段错位内墙（352/384/192/64、768/576/192/64）、两根原 56×28 立柱（256/320、1024/352）加四边界共 12 处碰撞实体与四段铺路；回大陆地标（640/880）仅保留文字，中宫（640/200）与东阶（1080/520）复用原 96×96 楼梯图标（北侧字牌置下方 offset +56、东侧字牌上移 -96 分离），完成三来源（640/800、640/272、1008/520）至八固定目标共 24 条公开精确路径验证（2/2 用例 2,723 断言零诊断），全域独立静态场景组件原型累计达 53 处！同时第二批 21 位工坊市井与手艺学城常驻居民在 exploration_residents.json 正式追加劳作日常对白尾句（86e654369），并全量同步至前端各城镇 NPC 名录。',
    highlights: [
      '沙脊金字塔一层（sand_spire）复用沙地材质、六墙双柱共 12 实体与三来源 24 条公开精确路径验证通过（2/2 用例 2,723 断言零诊断），全域独立静态组件达 53 处',
      '工坊与荒漠遗都 10 位居民（货运工/包扎中的劳工/下夜班守门人/绿洲送水人/驼队护卫/街头鼓手/商队账房/补墙石匠/失钟的守钟人/归乡旅人）日常劳作尾句入库',
      '手艺与学城 11 位居民（竹林哨兵/竹编匠/影乡学徒/云桥守望者/书卷搬运工/低年级学生/镜片保管员/校对学徒/王宫泥板抄录员/精灵舞者/花坛园丁）日常劳作尾句入库',
      '诚实边界：沙脊东阶（sand_spire_east）、中宫（sand_spire_2）与墓室（sand_spire_3）尚未搭建，53 处静态组件尚未注册 StoryMapCatalog 正式入口或互传'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-npc-13-daily-voices-status-title-fit-save-tooltip',
    version: 'v2.2.142',
    date: '2026-10-23 17:32',
    title: '全域 13 位常驻居民日常心声台词扩充、参数页姓名异常防遮盖个人称号 & 存档行完整摘要悬停提示',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '💬',
    tagType: 'success',
    description: '第一批全域 13 位常驻居民在 exploration_residents.json 正式追加日常心声尾句（50bd82b7e）：涵盖宁静村小皮（npc_v_boy）、晨辉王宫大臣谢礼（npc_minister）、神官莫远（npc_p_priest）、近卫骑士长（npc_p_knight_c）、皇家图书编纂官（npc_p_archivist）、晨辉郊外牧羊人（npc_r_shepherd）、迷雾深林流亡难民阿肯（npc_w_refugee）、海角酒馆老板查理（npc_charles_tavern）、醉倒的老水手（npc_c_bard_fan）、灯塔守夜老人、飞空艇甲板信号兵、永曜帝都迷茫公民（npc_em_citizen）与普拉博卡船匠（npc_pravoka_shipwright）。同时 UI 完成两项精细加固：① 参数页（status_page.gd，957c030f2）NameLabel（220px 栏宽）启用逐号缩字（30→22 号）+ OVERRUN_TRIM_ELLIPSIS 省略号与 MOUSE_FILTER_PASS 悬停完整原文提示（如“星河远行甲乙 [中毒 黑暗 沉默]”），消除六字长名加异常标签越界遮盖右侧 540px 起「琴圣」个人称号（PianoTitleLabel）的问题（6/6 用例 545 断言零诊断）；② 存档页（save_page.gd，fe78c9e59）槽位按钮新增 button.tooltip_text = button.text，在保持行内裁切布局的同时支持悬停查看完整旧档摘要。',
    highlights: [
      '全域 13 位常驻居民（小皮/谢礼/莫远/骑士长/编纂官/牧羊人/阿肯/查理/老水手/灯塔老人/信号兵/帝国公民/船匠）日常心声尾句入库并同步至前端 NPC 名录',
      '参数页（status_page.gd）NameLabel 动态缩字（30→22）+ 省略号 + 原文 Tooltip，防止六字姓名加异常标签遮挡右侧「琴圣」个人称号（6/6 用例 545 断言零诊断）',
      '存档页（save_page.gd）_make_slot_button 挂载完整摘要悬停提示（tooltip_text），兼顾单行固定布局与长摘要完整可追溯性'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fork-peak-static-52-village-npc-dialogue-character-pick-fit',
    version: 'v2.2.141',
    date: '2026-10-23 17:25',
    title: '双叉塔第四景·共享双顶静态组件合拢（双叉塔四景齐备，累计达 52 景）、阿梅与李伯日常对白追加 & 选人卡六字姓名防叠字',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⛰️',
    tagType: 'success',
    description: '独立静态场景组件新增【双叉塔第四景·共享双顶 (fork_spire_peak / fork_spire_static_environment.gd)】（14ace1bf7）：左右支塔归于单一共享双顶 map_id，保留双叉塔庭与左右支塔三项配置序列化 SHA 不变；配置五道完整墙（含短内墙 512/320/256/64）、四根原 56×28 立柱（352/320、928/320、352/704、928/704）加四边界共 13 处碰撞实体与四段铺路；左右返回地标（200/520、1080/520）复用原 96×96 楼梯图标且字牌分离，通过 16 条公开精确路径验证（新 2/2 用例 2,300 断言 + 前三景回归 6/6 用例 7,094 断言零诊断），至此双叉塔四景（双叉塔庭/左叉/右叉/共享双顶）全数合拢，全域独立静态场景组件原型累计达 52 处！同时宁静村村妇阿梅（npc_v_mother）与老农李伯（npc_v_farmer）在 exploration_residents.json 正式追加第 3 句日常对白（92daf296d）；共享选人卡片（character_pick.gd，303f39a96）针对姓名栏（x=148）与职业栏（x=310）净空预留 8px 间隔，对六字长名逐号缩字（六汉字缩至 25 号/150px、六大写 W 缩至 27 号/153px，短名保持 30 号，5/5 用例 456 断言零诊断）。',
    highlights: [
      '双叉塔共享双顶（fork_spire_peak）五墙四柱共 13 实体、16 条公开精确路径验证通过，双叉塔四景合拢（累计 72 条公开精确路径），全域独立静态组件达 52 处',
      '宁静村阿梅追加“孩子听见门外的脚步就抬头，我也总忍不住跟着望一眼。”、李伯追加“土再硬，也得先把田埂修好，不能让这一季的种子白费。”（92daf296d）',
      '共享选人卡（character_pick.gd）覆盖职业/装备选人与场外魔法（如 curaga）目标选择，确保六字姓名与职业栏保持 ≥8px 净空不重叠（303f39a96）',
      '诚实边界：52 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、层间互传或双叉塔顶指定战'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fork-branches-static-51-guard-dialogue-party-name-fit',
    version: 'v2.2.140',
    date: '2026-10-23 17:20',
    title: '双叉塔左叉/右叉镜像支塔静态组件实装（累计达 51 景）、宁静村双守卫日常对白追加 & 队伍菜单六字姓名自适应缩字',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏰',
    tagType: 'success',
    description: '独立静态场景组件新增【双叉塔左叉 (fork_spire_left)】与【双叉塔右叉 (fork_spire_right)】（ccbd017ef）：沿同表（fork_spire_static_visual.json）追加左右镜像支塔且保留双叉塔庭（fork_spire）序列化 SHA 不变；每支各设六道完整墙（南墙分两段留 192px 缺口 + 镜像错位内壁）、两根原 56×28 立柱加四边界共 12 处碰撞实体与三段铺路；回庭（640/880）与登顶（640/200）复用原 96×96 楼梯图标（登顶字牌改置 offset +56 图像下方避开北墙，回庭字牌 -96 置上方），左右支塔各通过 16 条（合计 32 条）公开精确路径验证（4/4 用例 4,181 断言 + 塔庭回归 2/2 用例 2,915 断言零诊断），全域独立静态场景组件原型累计达 51 处！同时宁静村大门守卫雷恩（npc_v_guard_gate）与城墙守卫老齐（npc_v_guard_wall）在 exploration_residents.json 正式追加获批第 3 句日常对白（03f6bbd60）；队伍菜单（party_menu.gd，37026c225）为 140px 姓名栏接入超宽逐号缩字（最低至 22 号，六汉字缩至 23 号/138px、六大写 W 缩至 24 号/136px，短名保持 30 号，4/4 用例 379 断言零诊断）。',
    highlights: [
      '双叉塔左叉（fork_spire_left）与右叉（fork_spire_right）镜像支塔各 12 实体、合 32 条公开精确路径验证通过，全域独立静态组件原型突破 51 处',
      '宁静村守卫雷恩追加“出门前看看同伴的状态，别等到了山洞里才发现药袋空了。”、老齐追加“守门的人盼的不是立功，是出去的人都能平安回来。”（03f6bbd60）',
      '队伍菜单（party_menu.gd）_make_party_row 针对 MAX_NAME_LENGTH=6 超宽姓名逐号缩字适配 140px 栏宽，防止第 6 字被 clip_text 截断（37026c225）',
      '诚实边界：双叉塔双顶（fork_spire_peak）尚未搭建，51 处静态组件尚未注册 StoryMapCatalog 正式入口、层间互传或指定战'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fork-spire-courtyard-static-49',
    version: 'v2.2.139',
    date: '2026-10-23 17:09',
    title: '双叉塔第一层·双叉塔庭三向分叉庭静态组件实装（全域独立静态组件累计达 49 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔱',
    tagType: 'info',
    description: '独立静态场景组件新增【双叉塔第一层·双叉塔庭 (fork_spire / fork_spire_static_environment.gd)】：继承已验证的石质静态架构与楼梯地标约定（独立配置表 fork_spire_static_visual.json），配置四周完整外墙与两道对称内壁（448/256/64/384 与 768/256/64/384）、两根原 56×28 立柱（256/352、1024/352）加四边界共 12 处碰撞实体与四段铺路；左叉（200/520）与右叉（1080/520）双方向地标复用高风塔原 96×96 楼梯图标（z-1 贴地、字牌上移 96 像素零交叠），回大陆地标（640/880）仅保留文字；针对三向分叉结构完成三来源（640/800、272/520、1008/520）至八固定目标共 24 条公开精确路径验证（2/2 用例 2,915 断言零诊断，fb0c39c8f）。至此全域独立静态场景组件原型累计达 49 处。',
    highlights: [
      '双叉塔庭（fork_spire）六道完整墙与双 56×28 立柱共 12 实体、四段铺路及左叉（200/520）/右叉（1080/520）双楼梯地标落成',
      '全覆盖三向分叉寻路：三处来源（640/800、272/520、1008/520）分别至八固定目标共 24 条公开精确路径验证通过（2/2 用例 2,915 断言零诊断）',
      '全域独立静态场景组件原型累计达 49 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3 + 露莎下水道 3 + 铁矿窟 3 + 石纹窟 3 + 沃水塔地上 3 + 双叉塔 1）',
      '诚实边界：左叉（fork_spire_left）、右叉（fork_spire_right）与双顶（fork_spire_peak）尚未搭建，未注册 StoryMapCatalog 正式入口、大陆双旗、层间互传或指定战'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-walz-tower-3f-court-static-48',
    version: 'v2.2.138',
    date: '2026-10-23 17:04',
    title: '沃水塔地上第三层·塔顶水晶外坛静态组件合拢（沃水塔地上三层齐备，累计达 48 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '👑',
    tagType: 'info',
    description: '独立静态场景组件新增【沃水塔地上第三层·塔顶水晶外坛 (walz_tower_3 / walz_court_static_environment.gd)】：以独立子类继承本塔构造，仅将本层地面与铺路替换为晨辉王宫地砖（floor-1.png）与四段王宫地毯（carpet-1.png），完整保留前两层（walz_tower / walz_tower_2）配置序列化 SHA 不变；配置五道完整墙（含短内墙 512/576/256/64）、四根原 52×28 王宫立柱（352/352、928/352、352/704、928/704）与中央 96×76 蓝晶（640/384）加四边界共 14 处碰撞实体；下楼地标（640/848）复用原 96×96 楼梯图标且避开南墙、字牌上移分离，通过 16 条公开精确路径与中央蓝晶遮挡 alpha 0.42 恢复验证（新 3/3 用例 2,640 断言 + 前两层回归 4/4 用例 4,626 断言零诊断，4295f4be8）。至此沃水塔地上三层（地面入口 / 中层晶簇厅 / 塔顶水晶外坛）独立静态组件全数合拢，全域独立静态场景组件原型累计达 48 处。',
    highlights: [
      '沃水塔地上 3F·塔顶水晶外坛（walz_tower_3）复用王宫地砖/地毯、四根 52×28 王宫柱与中央 96×76 蓝晶共 14 实体，16 条公开精确路径与蓝晶遮挡 alpha 0.42 恢复通过',
      '下楼 96×96 楼梯图标（640/848，完整矩形 592/800/96/96）不触碰南墙且与字牌分离，前两层配置 SHA 守恒并通过 4/4 回归（4,626 断言零诊断）',
      '沃水塔地上三层（walz_tower / walz_tower_2 / walz_tower_3）独立静态组件全数齐备，全域独立静态场景组件原型累计达 48 处',
      '诚实边界：48 处静态组件均为独立 Node2D 几何/寻路原型，与海底沉塔内廊（sunken_spire_in）保持独立，尚未注册 StoryMapCatalog 正式入口、层间互传、职业晶石解锁或骚动剧情'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-settings-controls-reference-autowrap',
    version: 'v2.2.137',
    date: '2026-10-23 17:00',
    title: '设置页第 3 页操作速查长组合键智能换行防撑宽修复（ControlsReference WORD_SMART）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '⌨️',
    tagType: 'success',
    description: '针对队伍菜单设置页（gdscripts/scene/ui/partyMenu/settings_page.gd）第 3 页「操作速查」标签（ControlsReference）在绑定合法长组合键（如四方向绑定 Ctrl+Alt+Shift+Meta+PageUp/PageDown/Home/End）时最小宽度撑至 1693px、右界 1857px 超出设置面板右界（1204px）的几何溢出问题，为 ControlsReference 启用 TextServer.AUTOWRAP_WORD_SMART 智能分词换行（34b9fb250）：默认键位下几何尺寸（[P: (164, 204), S: (966, 172)]）与恢复默认按钮位置（[P: (164, 660), S: (966, 72)]）100% 保持不变；长组合键改键或从 EditButton 返回刷新后列宽稳定锁定在 966px（高度自适应为 207px/241px），恢复默认按钮下移至 Y=695/729 仍完整处于 1160×780 面板内（3 文件 8/8 用例、1,738 断言零诊断通过）。',
    highlights: [
      'ControlsReference 启用 TextServer.AUTOWRAP_WORD_SMART，防止长组合键（如四修饰键组合）将整列设置控件撑出 1160×780 面板右界',
      '默认键位几何尺寸（966×172）、22 号字号、节点路径与文本内容完全守恒，长组合键下宽度恒定 966px 且恢复按钮保持在页内',
      '覆盖重新打开设置页、真实 EditButton 关闭信号动态刷新、九动作长组合键与默认键位恢复（8/8 用例 1,738 断言零诊断）'
    ],
    relatedLinks: [
      { label: '核心系统与菜单架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-walz-tower-2f-crystal-static-47',
    version: 'v2.2.136',
    date: '2026-10-23 16:55',
    title: '沃水塔地上第二层·中层晶簇厅静态组件实装（全域独立静态组件累计达 47 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '💎',
    tagType: 'info',
    description: '独立静态场景组件新增【沃水塔地上第二层·中层晶簇厅 (walz_tower_2 / walz_tower_static_environment.gd)】：沿同表（walz_tower_static_visual.json）追加二层配置且完整保留一层（walz_tower）序列化 SHA 不变；二层配置五道完整墙（含中央短墙 544/448/192/64）、两簇原 96×76 晶簇（400/384、880/640，2倍缩放、偏移 -64/-123）加四边界共 11 处碰撞实体与三段铺路；下楼（200/520）与上楼（1080/280）双方向地标复用高风塔原 96×96 楼梯图标（z-1 贴地，字牌上移 96 像素零交叠），通过 16 条公开精确路径与晶簇遮挡 alpha 0.42 恢复校验（新 3/3 用例 2,737 断言 + 一层回归 2/2 用例 2,330 断言零诊断，b121d1744）。至此全域独立静态场景组件原型累计达 47 处。',
    highlights: [
      '沃水塔地上 2F·中层晶簇厅（walz_tower_2）五道墙与双 96×76 晶簇共 11 实体、16 条公开精确路径及遮挡 alpha 0.42 恢复验证通过（3/3 用例 2,737 断言零诊断）',
      '上下楼双方向地标（200/520 与 1080/280）复用高风塔 96×96 楼梯图标且字牌上移 96 像素零交叠，原 1F（walz_tower）配置序列化 SHA 守恒并通过 2/2 回归',
      '全域独立静态场景组件原型累计达 47 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3 + 露莎下水道 3 + 铁矿窟 3 + 石纹窟 3 + 沃水塔地上 2）',
      '诚实边界：沃水塔三层（walz_tower_3 水晶骚动外坛）尚未搭建，未注册 StoryMapCatalog 正式入口、层间互传、职业晶石解锁或主线剧情'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-walz-tower-1f-static-46',
    version: 'v2.2.135',
    date: '2026-10-23 16:50',
    title: '沃水塔地上第一层·地面入口静态组件与楼梯地标复用实装（全域独立静态组件累计达 46 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🗼',
    tagType: 'info',
    description: '独立静态场景组件新增【沃水塔地上第一层·地面入口 (walz_tower / walz_tower_static_environment.gd)】：与海底沉塔内廊（sunken_spire_in）保持独立身份，配置三段铺路、四周完整外墙与两道内壁（352/320/128/320 与 800/192/128/320）、两根原 56×28 立柱（256/704、1024/704）加四边界共 12 处碰撞实体；二层方向地标（1080/360）复用高风塔原 96×96 楼梯图标（res://assets/maps/cape-town/stairs/single-1.png，1倍缩放、偏移 -48/-48、贴地 z-1），方向文字上移 96 像素与楼梯图像互不交叠，且通过 16 条公开精确路径验证（2/2 用例 2,330 断言零诊断，3a6c5cb5b）。至此全域独立静态场景组件原型累计达 46 处。',
    highlights: [
      '沃水塔地上 1F（walz_tower）六道完整墙与双立柱共 12 实体、16 条公开精确路径验证通过（2/2 用例 2,330 断言零诊断）',
      '二层方向地标（1080/360）复用高风塔 96×96 楼梯图标（z-1 贴地），文字上移 96 像素与图标矩形零交叠（仅静态图标，无 Area/传送）',
      '全域独立静态场景组件原型累计达 46 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3 + 露莎下水道 3 + 铁矿窟 3 + 石纹窟 3 + 沃水塔地上 1）',
      '诚实边界：沃水塔二层（walz_tower_2）与三层（walz_tower_3）尚未搭建，未注册 StoryMapCatalog 正式入口、不新增第二面陆地旗，无职业晶石或主线剧情推进'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vein-fang-static-45-and-npc-roster-count-audit',
    version: 'v2.2.134',
    date: '2026-10-23 16:45',
    title: '石纹窟第三层·牙厅静态组件合拢（石纹窟三层齐备，累计达 45 景）& 全域常驻 NPC 声明台账口径对齐',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🦷',
    tagType: 'info',
    description: '独立静态场景组件新增【石纹窟第三层·牙厅 (vein_cave_3 / vein_fang_static_environment.gd)】：配置五道完整墙（含前庭短内墙 480/192/320/64）与六根原 56×28 立柱（320/320、960/320、320/512、960/512、320/704、960/704）加四边界共 15 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例 2,043 断言零诊断，9ea9c34a6）。至此石纹窟三层（石纹窟口 / 骨廊 / 牙厅）独立静态组件全数齐备，全域独立静态场景组件原型累计达 45 处。同时《NPC 与交互密度规范》（NPC_INTERACTION_DENSITY_CONTRACT_2026-10-18.md）补充当前台账核查备注（c804a29fc），明确 json/maps/exploration_residents.json 现含 93 个 maps 键（241 条常驻人物声明）与 22 个 interactables 键（45 条交互物声明）共 286 条声明（含 51 条 patrol 巡逻与 38 条 lines_after 首访变体），与历史基准口径清晰区分。',
    highlights: [
      '石纹窟第三层·牙厅（vein_cave_3）前庭短内墙与六根立柱对称柱阵共 15 实体、16 条公开精确路径验证通过（2/2 用例 2,043 断言零诊断）',
      '石纹窟三层（石纹窟口 / 骨廊 / 牙厅）独立静态组件全数合拢，全域独立静态场景组件原型累计达 45 处',
      'NPC 声明台账口径对齐：exploration_residents.json 现含 93 个 maps 键（241 条人物）+ 22 个 interactables 键（45 条交互物）= 286 条声明（含 51 条 patrol、38 条 lines_after）',
      '诚实边界：45 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、大陆插旗、深渊祭坛事件或明怪战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vein-cave-and-bone-gallery-static-44',
    version: 'v2.2.133',
    date: '2026-10-23 16:40',
    title: '石纹窟第一层·石纹窟口与第二层·骨廊静态组件实装（全域独立静态组件累计达 44 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🪨',
    tagType: 'info',
    description: '独立静态场景组件新增【石纹窟第一层·石纹窟口 (vein_cave / vein_cave_static_environment.gd)】与【第二层·骨廊 (vein_cave_2 / vein_bone_static_environment.gd)】：石纹窟口配置四周外墙、三段错位内墙（352/288/128/64、800/480/128/64、448/704/160/64）与两根原 56×28 立柱（288/576、992/320）加四边界共 13 处碰撞实体（2/2 用例 2,206 断言零诊断）；骨廊配置五道完整墙（含中央短墙 544/320/192/64）、两具原 208×76 石棺（352/416、928/672）与两根原 56×28 立柱（288/704、992/448）加四边界共 13 处碰撞实体（3/3 用例 2,803 断言零诊断，含石棺背后 alpha 0.42 遮挡恢复校验），两层均通过 16 条公开精确路径验证。至此全域独立静态场景组件原型累计达 44 处。',
    highlights: [
      '石纹窟第一层·石纹窟口（vein_cave）三段内墙与双立柱共 13 实体、16 条公开精确路径及 alpha≥128 零交叠验证通过',
      '石纹窟第二层·骨廊（vein_cave_2）双 208×76 石棺与双立柱共 13 实体、16 条公开精确路径及石棺遮挡 alpha 0.42 恢复校验通过',
      '全域独立静态场景组件原型累计达 44 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3 + 露莎下水道 3 + 铁矿窟 3 + 石纹窟 2）',
      '诚实边界：石纹窟口与骨廊为独立静态组件原型（第三层牙厅未建），尚未注册 StoryMapCatalog 正式入口、大陆插旗或考古调查事件'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-iron-vein-hammer-and-furnace-static-42',
    version: 'v2.2.132',
    date: '2026-10-23 16:30',
    title: '铁矿窟第二层·锤厅与第三层·炉心静态组件合拢（铁矿窟三层齐备，累计达 42 景）& 怪物图鉴强类型行更新加固',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔥',
    tagType: 'info',
    description: '独立静态场景组件新增【铁矿窟第二层·锤厅 (iron_vein_2 / iron_hammer_static_environment.gd)】与【第三层·炉心 (iron_vein_3 / iron_furnace_static_environment.gd)】：锤厅配置四外墙、上方短内墙（544/256/192/64）与四根原 56×28 立柱（352/352、928/352、352/688、928/688）加四边界共 13 处碰撞实体（2/2 用例 2,347 断言零诊断）；炉心配置五道完整墙（含南侧短墙 512/640/256/64）、中央 144×76 机械装置（640/448）与双 120×64 设备柜（352/640、928/640）加四边界共 12 处碰撞实体（3/3 用例 2,493 断言零诊断，含机械背后 alpha 0.42 遮挡恢复校验），两层均通过 16 条公开精确路径验证。至此铁矿窟三层（铁矿窟口/锤厅/炉心）独立静态组件全数齐备，全域独立静态场景组件原型累计达 42 处；同时完成存档恢复后强类型怪物图鉴行的读取与更新加固（750f70956）。',
    highlights: [
      '铁矿锤厅（iron_vein_2）上方短内墙与四立柱共 13 实体、16 条公开精确路径验证通过',
      '铁矿炉心（iron_vein_3）中央 144×76 机械与双设备柜共 12 实体、16 条公开精确路径及背后遮挡 alpha 0.42 校验通过',
      '铁矿窟三层（铁矿窟口 / 锤厅 / 炉心）独立静态组件全数合拢，全域独立静态场景组件原型累计达 42 处',
      '诚实边界：42 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、层间互传、锻造温度机制或明怪战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-iron-vein-static-40-and-sky-city-save-interop-26',
    version: 'v2.2.131',
    date: '2026-10-23 16:24',
    title: '铁矿窟第一层·铁矿窟口静态组件实装（累计 40 景）& 天空之城 15 景私保存恢复回港互操作 26/26 验证归档',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⛏️',
    tagType: 'info',
    description: '独立静态场景组件新增【铁矿窟第一层·铁矿窟口 (iron_vein / iron_vein_static_environment.gd)】：复用工坊石地/墙体架构（新增可选 visual_layout_path 参数，保持默认 factory_visual.json 不变），配置四周外墙、两道错位内壁（384/256/64/320 与 768/448/64/320）、机械机组（256/352，144×76）与货箱（1024/720，144×76）加四边界共 12 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例 2,181 断言零诊断，全域独立静态场景组件原型累计达 40 处）。同时《天空之城正式接入方案》（SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md）完成仓库外 15 景私保存与全城互连回港互操作验证归档（17 默认 + 9 全城共 26/26 用例、20,036 断言零诊断，覆盖 15 景逐一新根恢复后沿真实门累计 43 次跨门回港，4fa5efeb7）。',
    highlights: [
      '铁矿窟第一层·铁矿窟口（iron_vein）错位双内壁、机械机组与货箱共 12 实体、16 条公开精确路径及 alpha≥128 零交叠验证通过',
      '全域独立静态场景组件原型累计突破 40 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3 + 露莎下水道 3 + 铁矿窟口 1）',
      '天空之城 15 景私保存恢复与全城互连通过 26/26 用例（20,036 断言），验证 15 景逐图恢复后累计 43 次跨门回港、非默认保存点正控及重入守卫',
      '诚实边界：铁矿窟口为独立静态组件（锤厅/炉心未建），天空之城全城保存互操作为仓库外私原型归档，正式世界入口与生产保存字段均尚未开放'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-rusalka-sewer-trench-and-pump-static-39',
    version: 'v2.2.130',
    date: '2026-10-23 14:46',
    title: '露莎下水道第二层·潮沟与第三层·泵房静态组件合拢（露莎下水道三层齐备，累计达 39 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🚰',
    tagType: 'info',
    description: '独立静态场景组件新增【露莎下水道第二层·潮沟 (rusalka_sewer / rusalka_sewer_static_environment.gd)】与【第三层·泵房 (rusalka_pump / rusalka_pump_static_environment.gd)】：潮沟复用海下静态基底（四周石壁、两道内壁 480/288/64/384 与 800/192/64/352、双 56×28 珊瑚共 12 实体，2/2 用例 2,256 断言零诊断通过）；泵房复用石质机械基底（五道完整石墙、双 144×76 机械导管与一 120×64 设备柜共 12 实体，2/2 用例 2,062 断言及雷鸣窟三层 6/6 回归零诊断通过），两层均通过 16 条公开精确路径验证。至此露莎下水道三层（下水道口/潮沟/泵房）独立静态组件全数齐备，全域独立静态场景组件原型累计达 39 处；同时完成空强类型怪物快照重用加固（3151e5d92）。',
    highlights: [
      '露莎潮沟（rusalka_sewer）水下双内壁绕行与双珊瑚共 12 实体、16 条公开精确路径验证通过',
      '露莎泵房（rusalka_pump）双机械导管与设备柜共 12 实体、16 条公开精确路径及雷鸣窟三层 6/6 回归验证通过',
      '露莎下水道三层（下水道口 / 潮沟 / 泵房）静态组件全数合拢，全域独立静态场景组件原型累计达 39 处',
      '诚实边界：39 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、排水/浮出人鱼湾互连或明怪战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-doom-immunity-tick-and-sewer-mouth-37',
    version: 'v2.2.129',
    date: '2026-10-23 14:40',
    title: '战斗死之宣告到期免疫收据银白 IMMUNE 飘字实装 & 露莎下水道第一层·下水道口静态组件落成（累计 37 景）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🛡️',
    tagType: 'success',
    description: '战斗周期状态反馈管线（battle_scene_feedback.gd）在 _play_status_tick_feedback 中新增死之宣告（doom）到期免疫收据飘字识别（_is_doom_immunity_tick）：当正式收据显式携带 status == "doom"、team == "party"、原生布尔 immune == true、remaining == 0 且 damage == 0 时，直接复用 _show_instant_death_immune 在目标头顶生成银白“IMMUNE”飘字，且不倒查同次行动末可能被后续毒伤改变的实时生命状态、不重查已解除的 doom 状态。同时独立静态场景组件新增【露莎下水道第一层·下水道口 (sewer_mouth / sewer_mouth_static_environment.gd)】沙岸深水池（480/256/320/320 共 100 水格）与六座完整岸体静态布局（11 实体、16 条公开精确路径外部验证通过，全域独立静态场景组件原型累计达 37 处），并完成存档恢复后队伍角色名称可读可写加固（6054890f6）及预判接线源码锚点同步（ddc1fd71c）。',
    highlights: [
      '_is_doom_immunity_tick 严格校验 doom 到期免疫正式收据（immune=true、remaining=0、damage=0），不倒查当前 HP 以免被同回合后续毒伤掩盖',
      '露莎下水道第一层·下水道口（sewer_mouth）中央 320×320 深水池与六座岸体共 11 实体、16 条公开精确路径通过 9,577 断言零诊断验证',
      '全域独立静态场景组件原型累计达 37 处，存档恢复后队伍角色名称（6054890f6）保持强类型安全可读可写',
      '诚实边界：下水道口为独立静态组件原型（潮沟/泵房未建），尚未注册 StoryMapCatalog 正式入口、露莎镇连接或水位排水玩法'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-battle-instant-death-immune-receipt-and-sky-private-save',
    version: 'v2.2.128',
    date: '2026-10-23 14:25',
    title: '战斗即死免疫收据头顶银白 IMMUNE 飘字实装 & 天空之城仓库外私自动档/中断档原型 17/17 验证归档',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🛡️',
    tagType: 'success',
    description: '战斗反馈管线（battle_scene_feedback.gd）在敌方反击/即死技结算中新增正式即死免疫收据飘字表现（_is_instant_death_immune_hit / _show_instant_death_immune）：仅当正式收据显式携带原生布尔 instant_death == true、outcome == "immune"、damage == 0 且目标为我方存活角色时，在 EffectLayer 头顶（y=-48）生成银白色（#e0e5ed 配 #171322 描边）“IMMUNE”飘字，复用原飘字倍速 Tween 与 wave_feedback 清波生命周期，不凭空 status_added 猜测免疫、不重查有投影副作用的免疫 getter，也不触发受击动作或 0 伤数字。同时《天空之城正式接入方案》（SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md）完成仓库外私自动档/中断档来源恢复原型 17/17 验证归档（3,423 断言零诊断，1178a98e5），并加固存档还原后强类型背包字典的可写性（4b7979c3b）。',
    highlights: [
      '严格只认正式即死免疫收据（instant_death=true、outcome="immune"、damage=0），杜绝将普通概率未命中或护符混同为即死免疫',
      'EffectLayer 独立银白 IMMUNE 飘字复用倍速自适应漂浮淡出与清波回收，零伤害信号、零受击动画与零装备投影重刷副作用',
      '天空之城仓库外私自动档（5 分钟边界）与中断档（局部落脚确认后消费及 SHA+id 核对）通过 17/17 用例验证归档',
      '存档恢复后背包字典（4b7979c3b）保持普通可写状态，消除强类型只读或类型锁定导致的后续写入报错'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-massive-abyss-platform-static-36',
    version: 'v2.2.127',
    date: '2026-10-23 14:20',
    title: '巨窟第三层·深渊台虚空石台静态组件合拢（巨窟三层齐备，全域独立静态组件累计达 36 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🌌',
    tagType: 'info',
    description: '独立静态场景组件新增【巨窟第三层·深渊台 (massive_cave_3 / massive_echo_static_environment.gd)】：复用无之世界局部虚空暗紫色调（sky/floor/path），五座 32 格对齐石台构成 408 可走格、其余 792 虚空格合并为 55 段完整阻挡矩形，配中央 96×76 蓝晶簇（640/416）与双 56×28 立柱（416/576、864/576）加四边界共 62 处碰撞实体，通过 16 条公开精确路径与晶簇背后遮挡（alpha 0.42）外部验证（3/3 用例、8,158 断言零诊断，回声厅原 entry 字节保持无损）。至此巨窟三层（巨窟风门/回声厅/深渊台）独立静态组件全数齐备，全项目独立静态场景组件原型累计达 36 处。',
    highlights: [
      '巨窟第三层·深渊台（massive_cave_3）408 可走格与 792 虚空格（55 段矩形）互补、一晶簇双柱共 62 实体及 16 条公开精确路径通过验证',
      '巨窟三层（巨窟风门岩台 / 回声厅裂隙石台 / 深渊台虚空晶簇）独立静态组件全数合拢',
      '全域独立静态场景组件原型累计达 36 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3 + 雷鸣窟 3 + 巨窟 3）',
      '诚实边界：36 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、层间互传、暗物质事件或明怪战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-party-core-status-badges',
    version: 'v2.2.126',
    date: '2026-10-23 14:15',
    title: '战斗我方头顶四项核心负面状态 12×12 像素点阵角标实装（battle_status_badges.gd）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '👾',
    tagType: 'success',
    description: '战斗角色视觉管线（battle_scene_visuals.gd）挂载我方四项核心负面状态角标组件（battle_status_badges.gd）：按固定优先级 ["doom", "petrify", "sleep", "poison"] 在存活且未起跳的我方角色头顶（默认居中 y=-62，多状态以 15px 步进横排；若与顶排自动战斗按钮相交则自动抬升至 y=-104）纯程序化绘制 12×12 像素点阵图标——死之宣告（#f87171 鲜红骷髅，要求 doom_actions_remaining > 0）、石化（#b9b9c6 灰银棱石）、睡眠（#83ceff 天蓝 Z 字）与中毒（#c18ce5 紫晶毒滴）。完全零外部图集与字体字形依赖，仅在状态或避让坐标改变（geometry != _last_geometry）时按需触发 queue_redraw()，不创建循环动画计时器、不推进异常持续时间。',
    highlights: [
      '纯程序化 12×12 像素点阵矩阵（PIXELS）绘制 doom / petrify / sleep / poison 四类核心负面状态角标，零图集与字体依赖',
      '默认居中横排于角色头顶 y=-62（间距 15px），与顶排自动按钮矩形相交时自动抬高至 y=-104，绝不移动角色或其它状态节点',
      '通过 _last_geometry 缓存比对实现事件级按需重绘，无常驻循环重绘开销，WeakRef 与会话/周目守卫严防跨场残留',
      '纯只读消费现有演员状态与 doom_actions_remaining，不修改异常持续时间、属性投影或战斗随机源'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-massive-echo-hall-static-35-and-typed-credit-query',
    version: 'v2.2.125',
    date: '2026-10-23 14:05',
    title: '巨窟第二层·回声厅裂隙石台静态组件实装（累计 35 景）& 存档点数查询强类型根字典校验加固',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🕳️',
    tagType: 'info',
    description: '独立静态场景组件新增【巨窟第二层·回声厅 (massive_cave_2 / massive_echo_static_environment.gd)】：复用终章虚空边界与双立柱（480/576、800/576，原 2 倍 56×28 完整实体），四块 32 格对齐石台构成 378 可走格、其余 822 虚空格合并为 59 段完整阻挡矩形，加双柱与四边界共 65 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例、6,570 断言零诊断，全域独立静态场景组件原型累计达 35 处）。同时完成存档点数查询入口对 Godot 4.3 强类型根字典的前置拦截校验加固（c0475e510）。',
    highlights: [
      '巨窟第二层·回声厅（massive_cave_2）378 可走格与 822 虚空格（59 段矩形）互补、双柱共 65 实体及 16 条公开精确路径验证通过',
      '局部暗紫狭缝色调（sky/floor/path）与双柱对 59 段虚空 alpha≥128 零交叠核验通过，全域独立静态场景组件原型累计达 35 处',
      '存档点数查询根字典（c0475e510）在字段查找前执行强类型 Dictionary 守卫，消除原生类型不匹配报错',
      '诚实边界：回声厅为独立静态组件原型（第三层深渊台未建），尚未注册 StoryMapCatalog 正式入口、层间互传或暗物质剧情'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-timeline-haste-charge-and-sky-loading-adapter',
    version: 'v2.2.124',
    date: '2026-10-23 13:59',
    title: '战斗行动轴【加速 (haste)】快照读取与 0.4s 金色脉冲充能标记实装 & 天空之城私加载异常恢复适配器 12/12 验证归档',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '⚡',
    tagType: 'success',
    description: '战斗行动轴（battle_timeline.gd）新增纯只读加速快照判定函数 display_has_haste(actor) 并扩展 charge_marker_color(actor, seconds)：直接从已投影快照读取 statuses.has("haste")、course_haste_active 及我方 monster_data.status.equipment_effects 中的 auto_haste（绝不调用会触发个人装备重刷写入的 has_status("haste")），为存活且加速的敌我单位渲染 0.4 秒周期的金色脉冲充能圆点与连接线（Color("f2ce69")，透明度 0.85±0.15*sin，复用局部 UI _ready_pulse_elapsed）。同时《天空之城正式接入方案》（SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md）完成独立私加载与换根后异常恢复适配器 12/12 验证归档（2,248 断言零诊断，31cc02702）。',
    highlights: [
      'display_has_haste(actor) 纯只读消费已投影状态、课程加速与装备 auto_haste 快照，零装备重刷与属性投影写入副作用',
      '加速单位行动轴充能点与连接线呈现 0.4s 周期 #f2ce69 金色脉冲，缓慢（slow #6d7f9b）优先级高于加速，与头像边框规则保持解耦',
      '天空之城独立私加载与异常恢复适配器通过 12/12 用例（2,248 断言），覆盖前置拒绝、换根后阻挡/脚点漂移恢复、owner/cycle/root 失效及退树清理',
      '诚实边界：天空之城私加载适配器为验证归档（未改生产加载器或保存字段），正式世界入口与暴风绝壁映射仍保持未开放'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-battle-timeline-slow-charge-marker',
    version: 'v2.2.123',
    date: '2026-10-23 13:50',
    title: '战斗行动轴【缓慢 (slow)】状态充能节点与连线灰蓝区分实装 & 魔法购买存档强类型字段加固',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🐢',
    tagType: 'success',
    description: '战斗行动轴（battle_timeline.gd）新增充能标记颜色判定函数 charge_marker_color(actor)：当存活的我方或敌方角色处于【缓慢 (slow)】状态时，其在行动量表上的进度圆点与头像连接线（0.32 透明度）切换为沉稳灰蓝色（#6d7f9b），与我方常态蓝（#83ceff）、敌方常态橙（#ff9c83）及阵亡灰（#989898）形成直观视觉区分；同时保持头像边框颜色规则（portrait_border_color）独立，并刻意规避可能触发装备属性投影写入的 has_status("haste") 调用，零速度重算与状态副作用。此外完成存档恢复时魔法购买记录（magic purchase fields）的 Godot 4.3 强类型字典字段保留加固（81b05a9f2）。',
    highlights: [
      'charge_marker_color(actor) 为存活且携带 slow 状态的敌我单位渲染 #6d7f9b 灰蓝充能点与连接线，一眼洞悉减速效果',
      '头像边框颜色（金框/满格青白脉冲/阵营原色）与量表充能点颜色职责解耦，互不覆盖',
      '严格只读 has_status("slow")，不触碰具有潜在装备投影副作用的 haste 查询，不刷新角色速度或消耗 RNG',
      '魔法购买记录恢复管线（81b05a9f2）完成强类型 Dictionary 键（StringName / NodePath）兼容加固'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-result-ineligible-notice-and-massive-cave-34',
    version: 'v2.2.122',
    date: '2026-10-23 13:45',
    title: '战后结算成长表格无奖励资格显式说明实装 & 巨窟第一层·巨窟风门静态组件落成（累计 34 景）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '📜',
    tagType: 'success',
    description: '战后结算界面（battle_result.gd）成长表格新增无奖励资格成员显式说明：仅当正式结算收据携带原生布尔 reward_eligible == false 时，在首列角色名下方追加暗红提示“无法获得奖励”（#a22631）并将 EXP/AP 数值置为灰褐色（#716b65），字段缺失或普通 0 奖励绝不误判。同时独立静态场景组件新增【巨窟第一层·巨窟风门 (massive_cave / massive_wind_static_environment.gd)】：五座完整岩台（含中央 544/448/192/128 绕行岩体）加四边界共 9 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例、9,138 断言零诊断，全域独立静态场景组件原型累计达 34 处），并完成直接进度恢复管线的强类型根字典处理加固（7e5a4218e）。',
    highlights: [
      '严格校验 eligible is bool and not eligible，为无资格成员追加暗红 (#a22631)“无法获得奖励”换行提示并灰化 (#716b65) 经验与 AP 列',
      '巨窟第一层·巨窟风门（massive_cave）五岩台绕行布局共 9 实体、16 条公开精确路径及 1,200 瓦片材料验证通过',
      '全域独立静态场景组件原型累计达 34 处，直接进度恢复管线支持 Godot 4.3 强类型根字典安全读取',
      '诚实边界：巨窟风门为独立静态组件原型（回声厅/深渊台未建），尚未注册 StoryMapCatalog 正式入口、大陆插旗或风力/暗物质玩法'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-battle-blind-fog-and-fulmination-core-33',
    version: 'v2.2.121',
    date: '2026-10-23 13:40',
    title: '战斗失明状态面部黑雾与死之宣告倒数表现实装 & 雷鸣窟第三层·雷核合拢（累计 33 景）/ 天空城返航契约私原型验证',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🌫️',
    tagType: 'success',
    description: '战斗角色视觉管线（battle_scene_visuals.gd）挂载失明状态头部黑雾（battle_blind_indicator.gd）与死之宣告行动剩余数（battle_doom_indicator.gd）纯表现组件：失明存活角色面部（y=-25）绘制 5 团 2.4s 周期环绕的半透明黑灰雾球，避开头顶音符、伤害跳字与顶排自动按钮，不改角色材质或命中率；死之宣告只读投影 doom_actions_remaining（>1 亮金 #ffe591、=1 鲜红 #f87171，与自动按钮相交时自动换侧）。同时独立静态场景组件新增【雷鸣窟第三层·雷核 (fulmination_3 / fulmination_static_environment.gd)】中央 96×76 蓝晶簇与双立柱陈设（11 实体、16 条公开精确路径与遮挡 alpha 0.42 验证通过，雷鸣窟三层齐备，全域独立静态场景组件原型累计达 33 处），并完成天空之城 B 策略返航来源契约 6/6 私原型验证（04f001dfb）及独立存档组件强类型根字典查询加固（30f4d061e）。',
    highlights: [
      '失明面部（y=-25）绘制 5 团环绕黑雾、死之宣告头顶（36,-76）显示行动倒数并自动避让顶排自动按钮，零命中率/计数/RNG 副作用',
      '雷鸣窟第三层·雷核（fulmination_3）蓝晶簇与双立柱共 11 实体、16 条公开精确路径及背后遮挡 alpha 0.42 验证通过，雷鸣窟三层静态齐备',
      '天空之城 B 策略返航来源契约（候选七字段与内存票据）通过 6/6 私原型测试（1,182 断言零诊断），独立存档读取器支持强类型根字典查询',
      '诚实边界：33 处静态组件与天空之城返航来源契约均为独立私原型，尚未注册 StoryMapCatalog 正式世界入口、存档新字段或雷核激活剧情'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-battle-poisoned-party-sprite-tint',
    version: 'v2.2.120',
    date: '2026-10-23 13:34',
    title: '战斗我方中毒状态角色序列帧着色同步实装（battle_status_tint.gd）& 存档根字典强类型读取加固',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '☠️',
    tagType: 'success',
    description: '战斗角色表现与 UI 同步管线（battle_scene_feedback.gd / battle_scene_ui_sync.gd / battle_scene_visuals.gd）新增纯表现中毒着色同步组件（battle_status_tint.gd）：当存活且未石化的我方角色处于【中毒 (poison)】状态时，精准向角色绿幕着色器（green_key.gdshader）同步 poisoned = true 参数，并在 _prepare_party_visual 阶段统一对 ShaderMaterial 执行单次 duplicate() 隔离各槽位材质实例。只同步材质参数而不重播动作帧、不改动透明度/纹理或战斗数值。同时完成存档根字典校验与恢复前的 Godot 4.3 强类型 Dictionary 根字段安全读取加固（2725026ae）。',
    highlights: [
      '严格校验 green_key.gdshader 路径并按 is_alive() && has_status("poison") && !has_status("petrify") 同步 poisoned 着色参数',
      '在 _refresh_party_battle_pose 与 _sync_player_health_bar 双入口同步材质，颜色切换绝不打断或重播角色当前动画姿势',
      '_prepare_party_visual 统一对 ShaderMaterial 单次 duplicate()，确保无独立帧的模板槽位也隔离中毒参数、杜绝跨槽串色',
      '存档校验与恢复管线（game_state_save.gd）支持强类型根字典字段（StringName / NodePath）无原生报错读取'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fulmination-chamber-static-32-and-sealed-typed-reads',
    version: 'v2.2.119',
    date: '2026-10-23 13:30',
    title: '雷鸣窟第二层·鸣室导管橱柜静态组件实装（累计 32 景）& 封印神兵投影/陆行鸟巡游强类型字段读取加固',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🔬',
    tagType: 'info',
    description: '独立静态场景组件新增【雷鸣窟第二层·鸣室 (fulmination_2 / fulmination_static_environment.gd)】：复用工厂魔道导管（352/416、928/704，原 2 倍 144×76 完整实体）与实验橱柜（800/352，原 2 倍 120×64 完整实体），配四周墙、中央低挡墙（480/576/192/64）及四边界共 12 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例、2,256 断言零诊断，原雷鸣窟口字节保持无损，全域独立静态场景组件原型累计达 32 处）。同时完成封印武器属性投影（f758a8831）与陆行鸟大陆巡游进度状态（5c5807e57）的 Godot 4.3 强类型 Dictionary 字段安全读取加固。',
    highlights: [
      '雷鸣窟第二层·鸣室（fulmination_2）双导管一橱柜与中央低挡墙共 12 实体、16 条公开精确路径及 alpha≥128 零交叠验证通过',
      '原雷鸣窟口（fulmination）entry 序列化字节保持一致，全域独立静态场景组件原型累计达 32 处',
      '封印武器属性投影与陆行鸟巡游状态构建支持强类型 Dictionary 字段（StringName / NodePath）安全读取',
      '诚实边界：鸣室为独立静态陈设组件（第三层雷核未建），尚未注册 StoryMapCatalog 正式入口、记忆舱科研事件或机关战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fulmination-ruin-static-and-sky-city-entry-plan',
    version: 'v2.2.118',
    date: '2026-10-23 13:25',
    title: '雷鸣窟第一层·雷鸣窟口独立静态组件实装（累计 31 景）& 天空之城正式准入与返航保存提案确立',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '⚡',
    tagType: 'info',
    description: '独立静态场景组件新增【雷鸣窟第一层·雷鸣窟口 (fulmination / fulmination_static_environment.gd)】：复用古王国石地/石径/石墙与两根原 2 倍 56×28 立柱（448/320、832/320），四周墙与左右短挡墙加四边界共 12 处碰撞实体，通过 16 条公开精确路径验证（2/2 用例、2,162 断言零诊断，累计达 31 处独立静态场景组件原型）。同时完成《天空之城正式接入方案》（SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md）：明确正式准入须分离飞空艇真实拥有权（has_airship）、实际飞行态与暴风绝壁里程碑，推荐保存策略 B（正式槽位仍限大陆，港内支持带来源上下文校验的 5 分钟自动档与中断档恢复；纯设计提案，尚未开放世界入口），并加固装备属性投影与存档 NodePath 强类型字典读取（bc82b4bbd / 5a8a93c51）。',
    highlights: [
      '雷鸣窟第一层·雷鸣窟口（fulmination）12 实体、16 条公开精确路径及两柱六墙 alpha≥128 零交叠验证通过，累计达 31 处静态组件原型',
      '确立天空之城正式准入与返航保存提案：分离准入校验与原路返航上下文（含世界路径/相位/脚点/载具/路线/周目），杜绝覆盖大陆默认艇坪',
      '装备属性投影（5a8a93c51）与存档字典 NodePath 字段查找（bc82b4bbd）完成 Godot 4.3 强类型 Dictionary 兼容加固',
      '诚实边界：雷鸣窟口为独立静态组件（鸣室/雷核未建），天空之城正式接入方案仅为设计文档，世界入口与存档新字段均尚未开启'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-tide-lock-hall-static-scene-30',
    version: 'v2.2.117',
    date: '2026-10-23 13:20',
    title: '潮窟第三层·潮闸厅水下静态组件合拢（潮窟三层齐备，全域独立静态组件累计达 30 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🌊',
    tagType: 'info',
    description: '独立静态场景组件新增【潮窟第三层·潮闸厅 (tide_cave_lock / tide_lock_static_environment.gd)】：复用海下神殿水下局部冷色石面、四根原 2 倍 56×28 石柱（448/400、832/400、448/720、832/720）与双原 56×28 珊瑚（240/640、1040/640），共 14 处碰撞实体与 16 条公开精确路径（2/2 用例、1,870 断言零诊断通过）。至此潮窟三层（潮窟口/海贼藏/潮闸厅）独立静态组件全部齐备，全项目独立静态场景组件原型累计达 30 处。',
    highlights: [
      '潮闸厅（tide_cave_lock）水下四柱双珊瑚共 14 实体、16 条公开精确路径及六陈设 15 对 alpha≥128 零交叠验证通过',
      '潮窟三层（潮窟口沙岸礁岩 / 海贼藏木廊货箱 / 潮闸厅水下柱廊）独立静态组件全数合拢',
      '全域独立静态场景组件原型累计达 30 处（天空之城 15 + 海下/沉塔 4 + 通岭洞 2 + 冰棱窟 3 + 北窟 3 + 潮窟 3）',
      '诚实边界：30 处静态组件均为独立 Node2D 几何/寻路原型，尚未注册 StoryMapCatalog 正式入口、层间互传、船钥匙机关或明怪战斗'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-auto-battle-depleted-item-notice-and-tide-hideout',
    version: 'v2.2.116',
    date: '2026-10-23 13:15',
    title: '自动战斗道具耗尽回退普攻即时提示实装 & 潮窟第二层·海贼藏静态组件落成（累计 29 景）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🔄',
    tagType: 'success',
    description: '战斗界面（battle_scene.gd / battle_scene_actions.gd）新增自动战斗道具耗尽回退提示组件（auto_resource_notice.gd）：当自动战斗记忆的战斗消耗品因零库存回退为普通攻击且实际启动结算时，在行动轴上方（y=60，高 28px）呈现 1.0 秒非模态明黄提示“道具已耗尽，切换为普通攻击”。派发前先行冻结库存快照（防止本次普攻偷盗补入同道具掩盖回退），关闭自动、换波或离场即刻清空。同时独立静态场景组件新增【潮窟第二层·海贼藏 (tide_cave_hide / tide_hideout_static_environment.gd)】木板横纵廊、两处深水池与双 144×68 货箱组合陈设（12 实体、16 条公开精确路径验证通过，累计达 29 处独立静态场景组件原型）。',
    highlights: [
      '派发前冻结 GameState.inventory.duplicate() 快照并校验 !was_resolving && _is_resolving_action，精准识别真实启动的零库存回退普攻',
      '定位于 y=60、高度 28px（止于 y=88 行动轴上方且不侵入右侧自动开关），显示 1.0s 后自动隐退，换波/关闭自动即时清除',
      '潮窟第二层·海贼藏（tide_cave_hide）木廊与双货箱静态组件通过 2,138 断言及 4 项跨图回归验证',
      '诚实边界：海贼藏同属独立静态组件原型，尚未注册 StoryMapCatalog 正式入口、海贼 NPC 或船钥匙事件'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-sky-city-interconnect-prototype-and-tide-cave',
    version: 'v2.2.115',
    date: '2026-10-23 13:08',
    title: '天空之城 15 景私宿主 14 边互连与失败回滚原型验证 & 潮窟口沙岸礁岩静态组件实装（累计 28 景）',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🌩️',
    tagType: 'info',
    description: '天空之城 15 处静态场景组件完成私宿主局部互连与异常回滚原型验证（sky_city_interconnection_host.gd / sky_city_interconnection_topology.json）：在 x 偏移 4096 处预构造目标房间并核验真实碰撞与非目标门隔离后才切换原点，8/8 生命周期与故障回滚用例（35,118 断言）及 1/1 十四条双向边同会话往返专项（8,765 断言）全绿通过，覆盖 28 个有向出口触发、64 条全门公开路径零误入、取消锁直至真实 body_exited 解除及中段离树安全清理。同时新增【潮窟第一层·潮窟口 (tide_cave / tide_cave_static_environment.gd)】沙岸深水与礁岩珊瑚独立静态组件（12 实体、16 条公开精确路径验证通过，累计达 28 处独立静态场景组件原型）。',
    highlights: [
      '天空之城 15 景 14 条双向边在私宿主完成 28 方向真实 Area 触发、64 条公开路径非目标门零误入及 A→B→A 往返落脚无反弹验证',
      '目标房间先于 x+4096 预构造校验，构造/落脚失败或取消/切档/离树时完整保留原安全场景与站位，取消后须真实 body_exited 方可重开',
      '新增潮窟第一层·潮窟口（tide_cave）沙岸水纹、四礁体与双珊瑚静态组件（9,261 断言零诊断通过）',
      '诚实边界：天空之城互连原型仅限私夹具验证，潮窟口为独立静态组件，均尚未注册 StoryMapCatalog 正式世界入口、飞空艇暴风准入或海贼船钥匙剧情'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-bard-singing-indicator-and-north-cave-3layers',
    version: 'v2.2.114',
    date: '2026-10-23 13:00',
    title: '吟游诗人持续歌唱五线谱光环与跃动音符实装 & 北窟回廊/晶腔静态组件合拢（累计 27 景）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '🎵',
    tagType: 'success',
    description: '战斗角色视觉管线（battle_scene_visuals.gd）挂载纯表现歌唱指示器（battle_singing_indicator.gd）：当角色持续吟唱【力量之歌 (song_powers_song)】或【英雄之歌 (song_heros_song)】时，脚底绘制 5 圈金蓝相间（#e5c158 / #83ceff）椭圆五线谱光环与环绕光点，头顶呈现 3 枚纯几何绘制的起伏八分音符（display_geometry()，无字体符号依赖），阵亡、起跳或陷入沉默/睡眠/停止/石化/混乱时即时隐藏，零战斗状态与 RNG 副作用。同时独立静态场景组件新增【北窟第二层·北窟回廊 (north_cave_2)】与【北窟第三层·北窟晶腔 (north_cave_3)】，北窟三层静态组件齐备（累计达 27 处独立静态场景组件原型，均未注册正式世界入口），并完成剧情默认状态跨外层强类型字典存档还原加固（5f616bfed）。',
    highlights: [
      '脚底 5 圈金蓝五线谱光环 + 环绕光点与头顶 3 枚纯几何八分音符（4s 周期独立计时），异常/起跳即时隐藏不越权调用 stop_singing',
      'WeakRef 弱引用与完整祖先链 is_queued_for_deletion() 守卫，模板重建自动卸载旧实例，零 ATB/RNG 干扰',
      '北窟回廊（五岩台绕行）与北窟晶腔（蓝晶簇与遮挡 alpha 0.42 校验）独立静态组件通过 16 条公开精确路径验证，北窟三层静态齐备',
      '诚实边界：北窟三层同属独立静态组件原型，尚未注册 StoryMapCatalog 正式入口、大陆插旗或晶石推进；外层强类型字典剧情存档回归全绿'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-battle-timeline-ready-pulse-and-north-cave',
    version: 'v2.2.113',
    date: '2026-10-23 12:49',
    title: '战斗行动轴我方满格待命头像青白脉冲提示实装 & 静冰湖岸/北窟风口静态组件扩展（累计 25 景）',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '⏱️',
    tagType: 'success',
    description: '战斗行动轴（battle_timeline.gd）与 ATB 时钟（battle_atb_clock.gd）新增纯只读显示快照 display_ready_actors() 与头像边框脉冲函数 portrait_border_color()：当前行动者保持 #ffe591 亮金框，其它已满格且可正常输入的我方待命角色呈现 1.2 秒周期的柔和青白呼吸边框（Color(0.82, 1.0, 1.0, 0.9±0.1*sin)），绝不调用会刷新先手或撤销 Quick 的生产仲裁函数；同时独立静态场景组件扩展【冰棱窟第三层·静冰湖岸 (glacial_cave_3)】与【北窟第一层·北窟风口 (north_cave / north_wind_static_environment.gd)】（累计达 25 处独立静态场景组件原型，均未注册正式世界入口），并完成职业熟练度强类型字典存档只读查询加固（f2be49123）。',
    highlights: [
      '行动轴每次绘制仅读取无排序只读快照 display_ready_actors()，零副作用保护开场先手与 Quick 连动状态',
      '可输入我方满格待命角色呈现 1.2s 柔和青白脉冲提示，由 UI 局部 _ready_pulse_elapsed 独立计时，零 ATB/RNG 干扰',
      '冰棱窟三层静态组件（窟口/冰柱廊/静冰湖岸）齐备，新增北窟风口岩地静态组件（16 条公开精确路径与物理寻路验证通过）',
      '诚实边界：静冰湖岸与北窟风口同属独立静态组件原型，尚未注册 StoryMapCatalog 正式入口、滑冰/晶石推进或明怪战斗'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-static-scene-components-23',
    version: 'v2.2.112',
    date: '2026-10-23 12:38',
    title: '23 处独立静态场景组件原型合组验证（天空之城 15 景 / 海下神殿与沉塔 4 景 / 通岭洞 2 景 / 冰棱窟 2 景）与强类型字典存档加固',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '☁️',
    tagType: 'info',
    description: '独立静态场景组件管线完成大规模原型验证与互连设计：【天空之城 15 景（sky_city_static_environment.gd / sky_city_static_visual.json）】自天空港码头、中央光之广场、云上海市、云霄民居街、天空圣殿前厅/大祭坛、星辰观测台、齿轮动力坞、以太动力核心、暴风回廊、云端浮空花园、飞龙栖息圣所、天界失落大图书馆、长老议事厅至苍穹之巅御座实现同进程 30/30 合组验证（110,923 断言），并拟定 14 条双向边互连与返回站位提案；同时完成【海下神殿外廊/潮柱厅/沉晶坛 + 沃水塔沉塔内廊 4 景】、【通岭洞西口与通岭中腹 2 景】及【冰棱窟口与冰柱廊 2 景】独立静态组件及 Circle16 连续物理寻路验证（均未注册 StoryMapCatalog 正式入口，不虚增正式开放地图数）。此外，存档层（game_state_save.gd、bestiary_manager.gd、equipment_refinement_system.gd 等）完成 Godot 4.3 强类型 Dictionary 局部视图与还原守卫加固。',
    highlights: [
      '天空之城 15 处独立静态组件同进程 30/30 合组通过（110,923 断言），配套 14 条双向边与每端返回站位互连文档提案',
      '海下神殿三层（外廊/潮柱厅/沉晶坛）与沃水塔沉塔内廊 4 处水下静态组件通过 16 条公开精确路径与遮挡/碰撞校验',
      '通岭洞西口与通岭中腹（空巢岩廊）2 处岩地静态组件、冰棱窟口与冰柱廊 2 处冷色晶簇静态组件全部通过独立物理寻路验证',
      '诚实边界：23 处静态组件均为独立 Node2D 几何/碰撞原型，尚未注册世界入口、NPC、明怪或剧情；强类型字典存档读取与恢复回归全绿'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-battle-prediction-foundation',
    version: 'v2.2.111',
    date: '2026-10-23 12:35',
    title: '剧情技能【预判 (prediction)】B路线“完整行动承诺” 7 层独立基础与原子批量事务原型实装',
    category: 'ui',
    categoryName: '战斗与机制',
    icon: '👁️',
    tagType: 'warning',
    description: '针对剧情技能【预判（prediction）】，正式确立 B 路线“完整行动承诺”架构，落地 7 个零副作用独立基础模块并完成真实执行接线边界复核（PREDICTION_INTEGRATION_PLAN_2026-10-23.md）：包含纯决策读取层（enemy_decision_reader.gd）、只读战斗快照（enemy_decision_snapshot.gd）、行动承诺容器（enemy_action_commitment_store.gd）、只读目标候选快照（enemy_target_snapshot.gd）、单体与确定范围承诺准备器（enemy_commitment_preparer.gd 含 prepare_batch 原子批量事务）以及施术者有效指令冷却记录（prediction_cooldown.gd）。58/58 承诺链路测试（6,409 断言）与 8/8 冷却记录测试（806 断言）全绿通过，暂不开放状态页 SPP 升级或战斗指令入口。',
    highlights: [
      '纯值快照推导敌方下一本人行动号（count+1）、低血量有效阶段与 19 类招式范围，零副作用不污染 pending/once/生产 RNG',
      '支持普通单体/混乱一次 RNG 抽样（重复查看零抽样）与自身/全体地面/全体存活敌军/召唤 5 类确定范围零 RNG 准备',
      'prepare_batch 针对 Lv.2/3 当前可行动敌群执行全组预检与原子批量提交，任一不支持则整批拒绝、杜绝部分扣费',
      '落实开场 HUD 第 5/4/3 轮门槛与施术者后续有效完成指令 CD 4/3/3（同角色三级共享、跨波保留）；待目标失效与 Lv.3 奖励细则敲定后开放 UI'
    ],
    relatedLinks: [
      { label: '战斗法则与战术模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-story-role-portraits',
    version: 'v2.2.110',
    date: '2026-10-23 11:25',
    title: '主线节拍索菲、言昭分阶段（旅行者/皇帝）、晨辉王与纳哈特正式身份肖像实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '👑',
    tagType: 'success',
    description: '主线对白只读肖像来源层（dialogue_story_portrait_data.gd）新增 BEAT_RESIDENT_IDENTITIES 分阶段映射与正式角色扩展：【索菲 (npc_my_sophie)】接入兜帽长老肖像；【言昭】按 beat|phase 精确区分旅行者阶段（ch00_meet_prophet|intro / ch01_temple_clash|intro / ch05_prophet_missing|complete）与皇帝阶段（ch12_emperor_yan_zhao|intro），不全局同名混用；【晨辉王】仅在 ch00_king_order|intro 校验正式 King 的 story service.beat_id 吻合后局部适配，不改全局 NPC 别名；【纳哈特 (nahart)】复用五人正式稿（nahart-neutral.png），即使可玩槽位改名后原主线正式名仍显示本人肖像，而普通无源旧名保持无脸。至此主线 20 位有效说话者中已有 16 位具备明确肖像来源。',
    highlights: [
      '言昭按节拍与阶段（beat|phase）严格区分旅行者稿与皇帝稿，旅者地图不能冒领完整皇帝文本',
      '晨辉王仅在 ch00_king_order|intro 核对正式 King 的 service.beat_id 后局部适配，索菲复用 npc_my_sophie 肖像',
      '纳哈特绑定正式身份 nahart-neutral.png，改名后主线正式名仍显示本人肖像，普通旧名不新增全局别名',
      '11 项主线场景测试全绿通过（未新增图片、未推进剧情或开启战斗，静态索引不代表 67 条事件全部运行验收）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-story-resident-portraits',
    version: 'v2.2.109',
    date: '2026-10-23 11:15',
    title: '主线节拍九名正式 NPC 肖像白名单复用实装（刃无/半面/影枫/忆纱/摩陀雅/瓦达/博卡/苍岚/阿扎尔）',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🎭',
    tagType: 'success',
    description: '主线对白只读肖像来源层（dialogue_story_portrait_data.gd）新增 RESIDENT_IDENTITIES 显式白名单，正式绑定【刃无 (npc_i_gekkoh)】、【半面 (npc_lu_half)】、【影枫 (npc_i_rival)】、【忆纱 (npc_f_sophia)】、【摩陀雅 (npc_s_matoya)】、【瓦达 (npc_tw_vata)】、【博卡 (npc_c_pirate)】、【苍岚 (npc_l_canglan)】与【阿扎尔 (npc_s_azar)】九名主线说话者各自已核准的原 NPC 肖像。在校验当前宿主、地图、节拍阶段与完整正文后，进一步核对原 NPC 肖像声明的 speakers 及原目录 ID、node、name 与 texture 四重一致，不把整份居民目录自动映入主线；生前瓦达严格使用原生前稿而非回声色调，普通无来源同名及改名主角保持无脸。',
    highlights: [
      '显式白名单绑定刃无、半面、影枫、忆纱、摩陀雅、瓦达、博卡、苍岚、阿扎尔九位原 NPC ID 肖像',
      '先核主线宿主/地图/节拍阶段/完整正文，再核原目录 ID、节点、姓名、立绘四重一致，拒绝整份目录自动映射',
      '生前瓦达使用原生前肖像（非终章回声色调），多说话者完成提示（如阿扎尔 → 旁白无脸 → 夜织 → 摩陀雅）逐页精准切换',
      '8 项主线场景测试全绿通过（未新增图片、未推进剧情或开启战斗，图稿仍为草稿未获真人视觉批准）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-story-portraits',
    version: 'v2.2.108',
    date: '2026-10-23 11:10',
    title: '主线节拍对白三人中性肖像实装（茜罗 / 昼隐 / 夜织）& 只读来源层多重校验',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🌟',
    tagType: 'success',
    description: '主线节拍对白（village_scene.gd / cave_scene.gd / story_map_scene.gd / battle_scene.gd）新增只读肖像来源层（dialogue_story_portrait_data.gd），正式为【茜罗 (qian_luo)】、【昼隐 (zhou_yin)】与【夜织 (ye_zhi)】三位主线角色接入官方 64×64 最近邻中性肖像：茜罗与昼隐分别复用古王墓（qianluo-neutral.png）与秘法档案室（zhouyin-neutral.png）同外观稿，夜织依终章 ch12_twins_saved 正式立绘新增短蓝发与黑紫金边披肩中性稿（ye-zhi-neutral.png）。窗口严格校验当前宿主、地图、节拍阶段（intro / complete）与完整原正文，普通同名或改名主角不认领剧情脸，不改变原对白、推进、奖励或存档格式。',
    highlights: [
      '新增夜织官方 64×64 中性肖像（ye-zhi-neutral.png），茜罗与昼隐复用同外观正式肖像',
      '只读来源层（dialogue_story_portrait_data.gd）严核实际宿主、地图、节拍状态与完整正文，结束或退出即清理上下文',
      '身份表与正式地图外观双重吻合才出脸，普通同名句或改名主角不借用主线肖像',
      '6 项实际场景测试全绿通过（未推进剧情或开启战斗，新增图稿为草稿，未获真人视觉批准）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-piano-reward-receipts',
    version: 'v2.2.107',
    date: '2026-10-23 10:50',
    title: '八琴试炼琴圣领奖回执四段解耦 & 导师祝贺与系统奖励收据肖像隔离',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🎹',
    tagType: 'success',
    description: '针对幻影酒馆地窖【漂泊琴师 (WanderingPianist)】与弦月岛【老琴师诗人 (PianoMasterPoet)】双入口的八琴试炼领奖交互（exploration_residents.gd / piano_master），正式将领奖成功反馈按既有换行拆分为四阶段独立对白事件：首阶段导师本人祝贺回话（保留漂泊琴师/老诗人各自称呼替换）全景展现 npc_p_priest-neutral.png 中性肖像，后续习得两首乐曲、获得三件物品（2077/2078/143 各 1）与 50 成就点数三页系统回执严格按无 speaker 规范清空头像。原奖励发放、容量校验、重入守卫与重复交互不二领规则保持不变。',
    highlights: [
      '领奖反馈按换行 \\n 拆分为四阶段独立事件：人物祝贺 → 习得乐曲回执 → 物品取得回执 → 成就点数回执',
      '双导师称呼替换在拆分前生效，首段本人祝贺展现肖像，后续三页系统回执精准清脸',
      '三件奖励物品（2077/2078/143）、四项奖励标记、50 成就点与背包容量/重入守卫保持原样',
      '新旧 6 项测试全绿通过（含受控私奖励事务后夹具恢复，未弹琴或自然推进，复用稿仍为草稿未获真人视觉批准）'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-current-sprite-portraits',
    version: 'v2.2.106',
    date: '2026-10-23 10:45',
    title: '报信修道士与卸甲卫兵按当前地图立绘接入中性肖像',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🎭',
    tagType: 'success',
    description: '针对文档与实际立绘冲突的两位居民，按“以当前地图立绘接入肖像，保留现有正文和角色设定”的决定接入复用中性稿：晨辉郊外的报信修道士（TempleMessenger / npc_r_monk）复用神官中性肖像，永曜帝都的卸甲卫兵（DisarmedGuard）复用研究员中性肖像。两者按身份与别名分别守卫，不把卫兵改成研究员，也不改年龄、文案或剧情；修道士第二句无说话者提示保持无脸。仅在肖像目录新增两条，原居民行、巡游、正文与服务均不改，未生成新图。',
    highlights: [
      '报信修道士（晨辉郊外 528, 448）复用神官中性肖像，卸甲卫兵（永曜帝都 832, 704）复用研究员中性肖像',
      '原声明的名称、立绘与 ID 三项任一不符即拒绝出脸，无 ID 者添加伪 ID 也拒绝',
      '同名英雄本人优先，跨别名与无来源不借脸',
      '目录升至 152 项声明 / 74 位 NPC 稿；复用稿仍为草稿，未获真人视觉批准'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-final-echo-portraits',
    version: 'v2.2.105',
    date: '2026-10-23 10:30',
    title: '黑晶王座终章英灵回声中性肖像实装 & 色调双重校验',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '👻',
    tagType: 'success',
    description: '黑晶王座深空宫殿（nil_palace）的瓦达的回声（VataSpirit / npc_em_spirit）与半面的回声（HalfSpirit）接入官方幽蓝半透明中性肖像（vata-echo-neutral.png、half-echo-neutral.png）。回声与生前共用立绘，因此肖像绑定要求原目录声明色调与实际着色同时等于 (0.62, 0.88, 1.0, 0.7)，任一不一致即不出脸；英灵祝福已领取后的重复回话与领取反馈均携带本人来源。祝福旗标、对言昭两场终战的直接伤害减免与资格门禁保持不变，不新增剧情或奖励。',
    highlights: [
      '瓦达与半面两位回声各自专属幽蓝半透明肖像，与生前形象的立绘共用但肖像分离',
      '声明色调与实际着色双重一致才绑定，防止生前立绘借用回声肖像',
      '英灵祝福重复回话全景出脸，未满足门禁的提示保持无脸',
      '对白肖像沿原地图 0.7 透明度显示；普通居民、主角与无来源对白保持完全不透明，每句先复原透明度，回声透明度不会带给旁白或下一句',
      '祝福旗标、终战减伤与出现/离场门禁均保持原样；图稿为草稿，未获真人视觉批准'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-menu-ability-name-search',
    version: 'v2.2.104',
    date: '2026-10-23 10:25',
    title: '队伍菜单能力页名称搜索上线 & 上方职业技摘要保持不变',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '📜',
    tagType: 'success',
    description: '队伍菜单能力页新增能力名称搜索（ability_name_search.gd / ability_page.gd）：只筛当前角色下方原有可见能力列表，沿原目录来源（职业等级/旗标、共享教学、本人精通与原魔法）并复用同一次构建的缓存，不重读角色、资格或 SQL。清空即恢复，换人自动清空，排序保留查询；Enter 仅把焦点移到结果查看原说明，Esc 清空。仅查看，不增加装备、遗忘、施放或新持久化。',
    highlights: [
      '只筛下方能力列表，上方职业技摘要与原说明焦点入口保持',
      '沿原目录缓存筛选，不重读角色/资格/SQL，不换用魔法页教材资格',
      '清空恢复、换人清查询、排序保留查询；零匹配与原空目录各有独立提示',
      '输入绑定页面身份，旧按钮不能回填正文，退场后不能复活输入'
    ],
    relatedLinks: [
      { label: '系统机制档案', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-rift-supply-barrel-sign',
    version: 'v2.2.103',
    date: '2026-10-23 10:15',
    title: '时空狭缝补给点静态木桶与第 30 处“道具店”用途牌',
    category: 'maps',
    categoryName: '地图与场景',
    icon: '🛢️',
    tagType: 'success',
    description: '时空狭缝原通路补给员（336, 576）身旁复用既有中性木桶图补静态物资，并挂载全域第 30 处原生“道具店”用途牌（桶脚 400, 576）。补给员仍提供原五货（2/5/7/12/33，价格 150/400/500/300/80G），无新增 NPC、房屋、门、商品、剧情或许可证规则；桶按原 1 倍 28×22 同比例放大为 56×44 碰撞，牌右侧 24px 越出浮台属于非物理 UI。仅 FinaleVisual 与 FinaleEnvironment 九行局部显示接线。',
    highlights: [
      '全域第 30 处原生“道具店”商业用途牌挂载于狭缝补给点',
      '静态木桶复用既有素材，碰撞 56×44，不改变玩家可行走路线',
      '补给员原五货与价格、旧浮台/人/门/主线全部保持不变',
      '验证为组件宿主级，未执行完整进图、交易或自然剧情，非用户视觉批准'
    ],
    relatedLinks: [
      { label: '世界地图与场景名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-menu-equipment-name-search',
    version: 'v2.2.102',
    date: '2026-10-23 10:05',
    title: '队伍菜单装备候选名称搜索上线 & 换装事务守卫保持不变',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🛡️',
    tagType: 'success',
    description: '队伍菜单装备页新增装备名称搜索（equipment_name_search.gd / equipment_page.gd）：仅在当前部位已持有且当前角色可装备的候选中按名称检索，空查询保持原灰项显示，换人或换部位自动清空，Enter 将焦点移到首个可装备结果，零匹配显示“未找到可装备的名称”。资格判断与实际换装共用 can_equip_party_equipment，最强装备选择继续直接调用原 _equip，搜索只缩小列表、不改换装事务。',
    highlights: [
      '仅检索当前部位已持有且可装备的候选，不扩目录、不泄露未持有装备',
      '换人/换部位自动清空查询；Enter 聚焦首个可装备结果，卸下入口不作零匹配默认确认',
      '资格判断与换装事务共用，界面不解锁职业、不卸下旧档已穿装备',
      '官网系统档案（SystemsView.vue）与编年史同步收录'
    ],
    relatedLinks: [
      { label: '系统机制档案', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-xiaolin-portrait',
    version: 'v2.2.101',
    date: '2026-10-22 23:15',
    title: '焦土烬堡废墟孤女小琳官方中性肖像实装 & 枯井白花对白全景出脸',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🌸',
    tagType: 'success',
    description: '焦土烬堡废墟暗队篇章迎来官方对白肖像细致补完！针对焦土烬堡废墟枯井旁默默守望的孤女小琳（XiaoLin / npc_a_survivor），依据 residents-4 原版棕发/棕衣/红领巾立绘生成官方 64×64 最近邻中性肖像（xiaolin-neutral.png）。对话管线全面绑定原版两句温润台词（“大家说这口井干了。我每天还是会来看看。” / “石缝里开了一朵白花。明年，也许会再多一朵。”），全景真实交互稳定展现肖像；同名重命名不借脸、错误来源与无来源精准清空，3 强私用例与全套测试 100% 绿灯全通，属性状态与背包容量严格守恒！',
    highlights: [
      '孤女小琳官方专属肖像实装（npc_a_survivor）：根据棕发红领巾立绘接入官方 64×64 中性肖像 (xiaolin-neutral.png)',
      '原版两句守望台词全景出脸：枯井巡视与石缝白花对白逐页重复交互均稳定出脸，维持童心温润氛围',
      '严密身份与说话别名隔离：同名英雄小琳重命名不借脸，错误斥候来源与无来源提示精准清脸',
      '全状态无事务严格守恒：全属性数值、金币、背包物品与主线标记 100% 守恒无变动',
      '官网场景名录与编年史（scenesConfig.ts, UpdatesView.vue）全面收录焦土孤女小琳肖像档案'
    ],
    relatedLinks: [
      { label: '古王遗都与焦土烬堡名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-hollow-legacy-receipts',
    version: 'v2.2.100',
    date: '2026-10-22 23:10',
    title: '焦土烬堡烬卫遗物交付回执三段解耦 & 格寒台词与剑甲取得收据肖像隔离',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '⚔️',
    tagType: 'success',
    description: '焦土烬堡废墟暗队篇章迎来重大交互细节升级与第 100 次更新里程碑！针对烬卫空甲·格寒（Hollow / GeHan / npc_a_ghost）交付烬卫双遗物交互（ash_residents.gd），正式将换行回执拆分为三阶段独立对白事件；首句格寒本人回话（“格寒：这柄剑和这副甲，是烬卫留下的。守护不是替帝国守夜，是让下一盏灯还能够亮起。”）全景展现 hollow-neutral.png 官方 64×64 中性肖像，后续获得烬卫遗剑与烬卫旧甲系统取得提示严格按无 speaker 规范清空头像，19 项全套强私用例 100% 绿灯全通！',
    highlights: [
      '遗物交付三段式分页解耦（ash_residents.gd）：按换行 \\n 严格拆分为三阶段事件，彻底隔离人物台词与系统回执',
      '格寒本人台词全景出脸：承继烬卫灯火意念之台词，精准绑定官方 64×64 中性肖像 (hollow-neutral.png)',
      '双遗物取得提示精准清脸：烬卫遗剑与烬卫旧甲发放通知为无发言者系统收据，严格不借用人物头像',
      '两件遗物事务原子守恒：背包容量校验、双件遗物原子发放与 LEGACY_FLAG 标记写入严格保持一致',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录格寒遗物交付分相机制'
    ],
    relatedLinks: [
      { label: '古王遗都与焦土烬堡名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-mermaid-delivery-receipts',
    version: 'v2.2.99',
    date: '2026-10-22 23:05',
    title: '人鱼海湾信物转交回执三段解耦 & 流歌感言与深海珍珠系统收据肖像隔离',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🐚',
    tagType: 'success',
    description: '海角镇与人鱼海湾信物交互迎来对话管线精度升级！针对吟游诗人·流歌（LiuGe / npc_m_bard）转交人鱼公主艾莉娜鳞片信物交互（mermaid_residents.gd），正式将换行回执拆分为三段独立对白事件；首句流歌真挚感言（“流歌：是她的鳞……它仍带着海的温度。我会珍藏。”）全景展现 liuge-neutral.png 官方专属肖像，后续两句转交回执（“已将人鱼鳞片信物交给流歌。”）与奖励收据（“已从流歌处获得 3 个深海珍珠。”）严格按无 speaker 规范清空头像，9 项强私用例全绿通过！',
    highlights: [
      '信物转交反馈三段式解耦（mermaid_residents.gd）：按换行 \\n 严格拆分为三阶段事件，彻底隔离人物台词与系统回执',
      '流歌本人台词全景出脸：接收信物感慨带着海的温度，精准绑定官方 64×64 中性肖像 (liuge-neutral.png)',
      '系统信物转交与珍珠收据精准清脸：交付鳞片与获得 3 枚深海珍珠为无发言者系统提示，严格不借用人物头像',
      '重要道具与珍珠事务守恒：1 枚人鱼鳞片扣减、3 枚深海珍珠发放与 DELIVERED_FLAG 标记写入严格保持原子提交',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录流歌信物转交分相机制'
    ],
    relatedLinks: [
      { label: '海角港口与人鱼圣域名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-scene-rifts-relief-pharmacy',
    version: 'v2.2.98',
    date: '2026-10-22 23:00',
    title: '时空裂口救济药棚 115 处室内落成 & 第 29 处商牌 & 特级圣水与救济物资补给实装',
    category: 'npc',
    categoryName: '场景与室内',
    icon: '⛺',
    tagType: 'success',
    description: '时空交汇裂口营地迎来重大后勤补给升级！【世界裂口·救济药棚 (RiftsReliefPharmacy / scene/map/RiftsReliefPharmacy.tscn)】全域第 115 处独立安全室内正式落成！采用紧凑三实体救济供给帐篷门面（world_rifts 496, 680），门楣挂载全域第 29 处统一规范“道具店”矢量招牌 (shop_sign: item，偏移 -72, -160)；救济药剂员入驻室内前台柜台 (640, 400)，平价供应特级圣水 (80G)、高级恢复药 (150G)、以太 (400G) 与凤凰尾羽 (500G)，自动进门与南门平滑返回营地，36 项商户邻居强私与专项用例 100% 绿灯全通！',
    highlights: [
      '全域第 115 处独立安全室内（scene/map/RiftsReliefPharmacy.tscn）：时空裂口营地南侧紧凑救济药棚落成，独立室内避难场景',
      '全域第 29 处统一规范商业招牌（shop_sign: item）：门楣正中挂载原生矢量招牌，统一偏移 [-72, -160]',
      '救济药剂员乔迁室内前台柜台（WaterVendor）：入驻 640, 400，平价供应 4 款救急药品（含解除多重异常的特级圣水 80G）',
      '三实体紧凑供给帐篷立面：微调营地石路与篝火布局，完美保持与随军修女、瓦达及索菲长老原有剧情与空间距离',
      '官网场景风土录与更新历史（scenesConfig.ts, UpdatesView.vue）全面同步收录 115 处安全室内与 29 处矢量标牌里程碑'
    ],
    relatedLinks: [
      { label: '幻影之村与黄昏庇护所名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-beggar-receipt-separation',
    version: 'v2.2.97',
    date: '2026-10-22 22:55',
    title: '砂之月都老乞丐施舍收据分相解耦 & 系统扣款与正式对白肖像隔离',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '💰',
    tagType: 'success',
    description: '砂之月都贫民窟隐藏暗室线索迎来对话视窗分相与肖像门禁精度升级！针对老乞丐（Beggar / npc_s_beggar）确认施舍 100 G 交互（sand_donation.gd），正式将换行反馈拆分为两阶段独立对白事件；首句系统付款收据（“已施舍 100 G。”）严格无脸展示，防范系统旁白借用 NPC 头像，次句老乞丐正式指引（“眼睛不方便，有时才看得见真东西。西南墙根的暗门通向帝国旧军火藏室…”）全景出脸展示 beggar-neutral.png 专属肖像，11 项强私与全套用例 100% 绿灯全通！',
    highlights: [
      '施舍反馈换行两段式解耦（sand_donation.gd）：按换行 \\n 独立拆分两阶段对白，彻底隔离付款收据与人物台词',
      '收据旁白严格无脸模式：付款收据（“已施舍 100 G。”）作为系统收据无发言者，杜绝错误绑定乞丐肖像',
      '正式线索全景展现专属头像：老乞丐指引暗室与护盾指环台词携带本人来源，精准呈现 beggar-neutral.png',
      '金币事务与暗室旗标守恒：100 G 施舍扣减、旧军火藏室暗门开放与重复交谈资格严格按原有业务契约运行',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录老乞丐对话分相机制'
    ],
    relatedLinks: [
      { label: '砂之月都与沙漠名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-party-magic-name-search',
    version: 'v2.2.96',
    date: '2026-10-22 22:45',
    title: '队伍菜单已学魔法名称实时搜索过滤系统实装 & 职业施法授权严密保护',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🔮',
    tagType: 'success',
    description: '海量魔法检索与法系职业操作迎来全新体验升级！队伍菜单魔法专页（magic_page.gd）标题行右侧空位全新引入【魔法名称搜索】组件（MagicNameSearch / magic_name_search.gd）；严格在 JobMagicAccess 已拥有且当前施法者职业合法的当前分类法术中进行实时检索，支持 Enter 下沉焦点与 Esc/X 清空还原，跨分类保留查询词、切人自动清空；选目标期间禁用搜索输入以保护施法授权，3列 84px 行高与原生双行属性标签（magic_element_label.gd）100% 保持，28 项强私用例全绿通过！',
    highlights: [
      '魔法专页标题空位新增搜索框（MagicNameSearch）：占位提示“搜索当前分类已学魔法”，64 字符模糊检索',
      '职业资格与分类双重过滤：严格限制在当前施法者合法且已学的法术集合内搜索，不泄露未学技能',
      '跨分类保持与切施法者重置：在白/黑/时/召唤等标签间切换保留查询词，切换施法者自动清空查询防断流',
      '目标选择与施法授权安全门禁：唤起施法目标选单时搜索框自动禁用隐藏，施法完成或取消后完整恢复状态与焦点',
      '官网底层架构与系统大典（SystemsView.vue, UpdatesView.vue）全面收录魔法搜索过滤架构'
    ],
    relatedLinks: [
      { label: '深渊系统与底层工程架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-chocobo-keeper',
    version: 'v2.2.95',
    date: '2026-10-22 22:42',
    title: '幻影后山黑陆行鸟饲养员肖像实装 & 骑行大师对白全景绑定',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🐥',
    tagType: 'success',
    description: '幻影之村黑陆行鸟生态与赛道篇章迎来官方对白肖像精准实装！【幻影之村·陆行鸟后山清泉 (phantom_chocobo_grove / BlackChocoboKeeper)】黑陆行鸟饲养员（npc_mv_chocobo）正式接入官方 64×64 中性肖像（npc_p_archivist-neutral.png）；对白管线全面绑定骑行大师训鸟导引与黑陆行鸟穿山越岭能力讲解，严密支持“饲养员”、“骑行大师”与“黑陆行鸟饲养员”三类别名透传，16 项强私用例与测试 100% 绿灯全通！',
    highlights: [
      '黑陆行鸟饲养员官方专属肖像实装（BlackChocoboKeeper）：接入 npc_p_archivist-neutral.png，talk_chocobo 来源透传',
      '三类别名说话者全景出脸：严格支持“饲养员”、“骑行大师”与“黑陆行鸟饲养员”别名对白出脸',
      '陆行鸟赛道与清泉业务守恒：后山清泉交互、陆行鸟赛道判定与黑陆行鸟穿林机制 100% 守恒',
      '地貌与酒馆后门平滑接线：幻影旧酒馆后门连通后山清泉地貌完好无损',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录黑陆行鸟饲养员对白肖像机制'
    ],
    relatedLinks: [
      { label: '幻影之村与黄昏庇护所名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-scene-road-pavilion-shop-sign',
    version: 'v2.2.94',
    date: '2026-10-22 22:40',
    title: '晨辉郊外驿道凉亭商业标牌实装 & 全域第 28 处“道具店”原生矢量招牌落成',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🛖',
    tagType: 'success',
    description: '原初大陆平原驿道迎来了官方标准化商业标识升级！【晨辉郊外·路旁商亭 (chen_hui_road / pavilion)】顶部正式挂载全域第 28 处统一规范“道具店”原生矢量招牌 (shop_sign: "item"，偏移 -72, -168)；流浪商人胡老板（HuMerchant）的草丘茶摊服务完全守恒，保持 1.25 倍原价持续稳定供应金针与不死鸟之尾等荒野救急物资，36 项商户邻居强私与回归用例 100% 绿灯全通！',
    highlights: [
      '全域第 28 处统一规范商业招牌（shop_sign: item）：挂载于晨辉郊外驿道草丘凉亭顶部，统一偏移 [-72, -168]',
      '流浪商人胡老板茶摊标识标准化：荒野补给点视觉辨识度大幅提升，明确用途指引避免迷航',
      '服务与商业合同 100% 守恒：保持金针 (200G) 与不死鸟之尾 (500G) 1.25 倍荒野加价率，买卖逻辑保持原样',
      '地貌与剧情阻挡零变动：凉亭碰撞体、修道士传信与旅行者言昭同行剧情链路完全无损',
      '官网场景风土录与更新历史（scenesConfig.ts, UpdatesView.vue）全面收录第 28 处商业标牌里程碑'
    ],
    relatedLinks: [
      { label: '晨辉王国与郊外驿道名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-hollow-armor',
    version: 'v2.2.93',
    date: '2026-10-22 22:35',
    title: '焦土烬堡烬卫空甲格寒肖像实装 & 遗物交付与双名说话者全景绑定',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🛡️',
    tagType: 'success',
    description: '焦土烬堡废墟暗队篇章迎来官方对白肖像精准实装！【古王遗都·焦土烬堡 (ash_keep / Hollow)】烬卫空甲·格寒（npc_a_ghost）正式实装斑驳残甲幽蓝眼眸官方 64×64 中性肖像（hollow-neutral.png）；对白管线全面绑定未解脱还债独白（“这副甲是烬卫的。我只是还没把债还完…”）、火将击退后交付遗物（烬卫遗剑 2032、烬卫旧甲 2033）与已领取重访全景出脸，且严密支持“格寒”与“空甲”双说话者别名透传，17 项强私用例与全套测试 100% 绿灯全通！',
    highlights: [
      '空甲格寒官方专属肖像实装（Hollow）：新增 hollow-neutral-v1/hollow-neutral.png，talk_armor 来源透传',
      '双说话者别名严密支持：无论是主线剧情中的“格寒”还是战后遗物交付后的“空甲”，均能精准呈现专属官方头像',
      '遗物交付与背包安全检查守恒：一次性检验背包容量与双件遗物（烬卫遗剑、烬卫旧甲）发放，满容量时保留重访资格',
      '还债独白与旧人寻踪指引：未退火将前引导玩家前往坍塌马厩寻找拾荒者独眼，暗队剧情节拍严守既有契约',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录烬卫空甲对白肖像机制'
    ],
    relatedLinks: [
      { label: '古王遗都与焦土烬堡名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-story-skill-drain-description',
    version: 'v2.2.92',
    date: '2026-10-22 22:25',
    title: '剧情技能属性削减等级说明与下级预览机制实装 & 战斗复利衰减体系上线',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🔮',
    tagType: 'success',
    description: '队伍角色状态参数页（status_page.gd）剧情技能养成专区迎来重磅说明与预览功能升级！针对当前唯一实装战斗效果的剧情技能【属性削减 (attr_drain)】正式接入专属等级说明格式器（story_drain_description.gd）；直接复用底层战斗削减常量（BattleAttributeDrain），精准呈现 Lv.1 随机单项(普通20%/Boss10%)、Lv.2 指定单项(普通30%/Boss15%)、Lv.3 指定单项(普通40%/Boss20% + 指定HP附加物防降30%持续2次行动)及下一级（未取得）预览；严守正值至少保留1底线，说明区动态扩展至 230px 保证排版换行，22 项全套强私用例 100% 绿灯全通！',
    highlights: [
      '属性削减专属等级格式器实装（story_drain_description.gd）：直接复用 BattleAttributeDrain 常量，统一战斗与界面数值契约',
      '三阶效果阶梯与下级预览机制：Lv.1 随机、Lv.2/Lv.3 指定，下级明确标注“预览（未取得）”，满级优雅展示“已满级”',
      'Lv.3 专属指定 HP 破甲附加说明：明确阐述“仅指定 HP 时，物防另降 30%，持续目标 2 次有效行动”',
      '排版自适应与未开放技能隔离：状态页为该技能自适应扩充说明高度至 230px，其余 5 项未开放技能严格保持 148px 默认排版',
      '官网战斗战术大典与编年史（BattleTacticsView.vue, UpdatesView.vue）全面收录剧情技能削减等级体系'
    ],
    relatedLinks: [
      { label: '战斗法则与动态战斗战术', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-royal-spirit',
    version: 'v2.2.91',
    date: '2026-10-22 22:20',
    title: '古王陵远古英雄英灵肖像实装 & 守护之道传授与徽章继承对白全景绑定',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '👻',
    tagType: 'success',
    description: '皇家圣陵圣骑士传承与英灵授业迎来官方专属对白肖像实装！【古王遗都·古王陵皇家圣陵 (old_kingdom / AncientSpirit)】远古英雄英灵（npc_o_ghost_hero）正式接入幽蓝微光头盔与远古守护甲胄官方 64×64 中性肖像（ancient-spirit-neutral.png）；全面绑定戈闻未复职前守护训诫、守护换位与圣光斩传授完成致意及守护者徽章继承三阶段对白，背包已满提示严格按无 speaker 规范清空头像，14 项强私用例与肖像门禁 100% 绿灯全通！',
    highlights: [
      '远古英灵官方专属肖像实装（AncientSpirit）：新增 royal-spirit-neutral-v1/ancient-spirit-neutral.png，talk_spirit 来源透传',
      '三阶段对白全景出脸：未达前置训诫（“先让戈闻重新站到需要保护的人身前…”）、技能传授完毕（“守护换位与圣光斩已经传给你们…”）与徽章继承均全景展现肖像',
      '无发言者失败提示精准清脸：背包满容量无 speaker 提示（“这件物品已达到持有上限，请整理背包后再来。”）严格不借用头像',
      '圣骑士技能与徽章事务守恒：守护换位、圣光斩技能习得与守护者徽章发放业务合同 100% 守恒',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录远古英灵对白肖像机制'
    ],
    relatedLinks: [
      { label: '古王遗都与圣陵名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-party-status-protection-details',
    version: 'v2.2.90',
    date: '2026-10-22 22:15',
    title: '角色状态参数页当前防护详情只读系统实装 & 八大元素抗性与明确异常免疫全景解析',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🛡️',
    tagType: 'success',
    description: '队伍角色状态参数页（status_page.gd）底栏原空位迎来重磅防护视窗扩展！正式接入【防护详情】（ProtectionButton / status_protection_view.gd / status_protection_data.gd）；直接复用参数页刷新时已投影完成的当前角色数据，以 1160×780 暗金边框全景解析火/冰/雷/水/土/风/光/暗八大元素四象防护（弱点/抗性/普通/免疫/吸收）与明确异常免疫（支持全状态免疫及即死、减速、急速等中文标准词条）；严守纯只读与零二次计算，不新增队伍 getter 或重复 apply 装备，换人/切档/剧情变更即刻失效快照，14 项强私用例与测试 100% 绿灯全通！',
    highlights: [
      '参数页底栏新增【防护详情】入口（ProtectionButton）：底栏 x:488 原空位挂载，按键焦点与原参数/剧情技能无缝隔离',
      '八大元素四象防护标准映射（status_protection_data.gd）：严格按火/冰/雷/水/土/风/光/暗顺序输出弱点(>1)、抗性(<1)、普通(=1)、免疫(=0)、吸收(<0)',
      '明确异常免疫中文白名单解析：支持 * 全状态免疫，合并战斗常量白名单与即死/减速/急速官方词条，顿号分隔与无状态脱敏呈现',
      '纯只读与严格生命周期隔离：面板底端标明“菜单基础与已穿装备防护，不包含战斗临时屏障、反射或闪避”，换人、切周目、场景销毁与事件变更即刻失效快照',
      '官网底层架构与系统大典（SystemsView.vue, UpdatesView.vue）全面收录状态防护详情只读架构'
    ],
    relatedLinks: [
      { label: '深渊系统与底层工程架构体系', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-scene-ningjing-apothecary-court',
    version: 'v2.2.89',
    date: '2026-10-22 22:05',
    title: '宁静村韩伯道具铺独立东院落成 & 全域第 114 处安全室内与第 27 处商业矢量标牌实装',
    category: 'npc',
    categoryName: '场景与室内',
    icon: '💊',
    tagType: 'success',
    description: '原初大陆光之战士起程圣地迎来全新空间开拓与商贸升级！宁静村（chen_hui_gate）向东延展至 1728×960 规格并开辟专用东院，落成全域第 114 处独立安全室内【宁静村·韩伯道具铺 (NingjingApothecary)】；门楣正中挂载全域第 27 处原生“道具店”矢量招牌 (shop_sign: item，偏移 -72, -168)。行商韩伯迁入室内专属商贸柜台桌前 (640, 400)，平价供应恢复药 (50G)、解毒草 (30G)、眼药 (80G) 与野营帐篷 (150G)，自动进门与南门平滑返回东院，36 项商户邻居强私与专项用例 100% 绿灯全通！',
    highlights: [
      '全域第 114 处独立安全室内（NingjingApothecary）：宁静村东侧东院独立药铺，专属室内场景与自动进门碰撞',
      '全域第 27 处统一规范商业招牌：门楣挂载 shop_sign: "item"，矢量统一偏移 [-72, -168]',
      '行商韩伯乔迁室内专职柜台：由原村落广场 (448, 640) 迁至室内专属服务台 (640, 400)，提供 4 款核心开荒消耗品',
      '村内地貌平滑拓宽延伸：宁静村由 1280 扩展为 1728×960，东侧城墙开拓通道连通独立尽端东院，原有 3 处民居与伤兵侧室原位守恒',
      '官网场景风土录与更新历史（scenesConfig.ts, UpdatesView.vue）全面同步收录 114 处安全室内与 27 处矢量标牌里程碑'
    ],
    relatedLinks: [
      { label: '宁静村与晨辉场景配置', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-elf-prince',
    version: 'v2.2.88',
    date: '2026-10-22 21:50',
    title: '精灵城王子苏醒态肖像精准绑定 & 沉睡旁白与苏醒致意分相判定实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '👑',
    tagType: 'success',
    description: '经典主线救治篇章迎来精准的动态分相对白视效提升！【精灵城·王室病室 (ff1_elf_castle)】精灵王子（ElfPrince）正式实装金发金饰尖耳绿肩官方 64×64 中性肖像（elf-prince-neutral.png）；对白管线接入 opened_state 状态守卫逻辑：在王子沉睡阶段严格保持旁白无脸模式，在服下苏醒之药且贴图切换为 awake.png 后，清醒致意对白（“精灵王子：感谢你们救醒了我。”）全景展现王子立绘，8 项强私与全套用例 100% 绿灯全通！',
    highlights: [
      '王子专属清醒肖像实装（ElfPrince）：新增 elf-prince-neutral-v1/elf-prince-neutral.png，talk_prince 来源透传',
      'opened_state 动态分相门禁（dialogue_npc_portrait_data.gd）：严格核验神秘钥匙服务标记 (ff1_mystic_key)、awake 清醒声明与当前实际 Sprite 贴图',
      '沉睡阶段严守旁白无脸模式：未救醒前提示“王子仍在沉睡，无法回应。”不借用清醒头像，杜绝剧情穿帮',
      '解咒换药与王室钥匙链路守恒：玛托雅苏醒药、医生救醒动画与神秘钥匙入库任务链路 100% 守恒',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录王子苏醒动态肖像机制'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-party-item-name-search',
    version: 'v2.2.87',
    date: '2026-10-22 21:42',
    title: '队伍背包已持有道具名称实时搜索系统实装 & 键盘焦点流转与全态安全隔离',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🎒',
    tagType: 'success',
    description: '海量道具整理与探索行囊检索迎来重大交互体验提升！【队伍背包界面 (item_page.gd)】标题行右侧正式接入专属道具名称搜索栏（ItemNameSearch / item_name_search.gd）；严格在当前所选分类（消耗品/装备/重要道具）中对正持有道具进行实时名称检索，支持 Enter 快捷下沉焦点与 Esc/清空还原，零结果呈现独立空态提示，露营专页保持纯净，35 项强私与全套回归测试 100% 绿灯全通！',
    highlights: [
      '当前分类正持有道具实时搜索（item_name_search.gd）：复用百科搜索栏规范，仅对当前分类下库存 > 0 的已持有道具名称进行 64 字实时检索，不搜索未持有物',
      'Enter 与 Esc 键盘流转支持：检索有结果时按 Enter 直接下沉焦点至道具网格首项，无结果时保持输入状态；Esc 或点击右侧 X 即刻清空查询还原列表',
      '零结果空态与操作禁用：当搜索无匹配道具时，网格优雅显示“未找到已持有道具”并自动禁用【使用】与【丢弃】按钮，杜绝空指针与误操作',
      '露营子页与整理合同保持：露营专页（camp_page.gd）显式不挂载搜索栏；道具整理（Sort）保留查询文本并即时重排，Use 与 Discard 契约完全守恒',
      '官网系统大典与编年史（SystemsView.vue, UpdatesView.vue）全面收录背包实时搜索架构'
    ],
    relatedLinks: [
      { label: '核心系统与特色机制', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-withered',
    version: 'v2.2.86',
    date: '2026-10-22 21:38',
    title: '迷雾林神射手枯枝专属肖像实装 & 女王信物与乱打神技传承出脸上线',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🏹',
    tagType: 'success',
    description: '妖精密林深处探索剧情沉浸感再度细化！【迷雾林·枯枝树屋 (WitheredTreehouse)】失明的传奇老猎人、乱打宗师【枯枝 (Withered / npc_w_withered)】正式实装银白发眼部覆布绿披肩官方 64×64 中性肖像（withered-neutral.png）；树屋控制器接入 _show_resident_lines 来源透传管线，入口哨兵提示、女王叶纹信物交付以及伪王破除后的乱打宗师传道对白全景出脸，6 项强私用例与全套回归测试 100% 绿灯全通！',
    highlights: [
      '枯枝专属老猎人肖像实装（Withered / npc_w_withered）：新增 withered-neutral-v1/withered-neutral.png，talk_withered 完整透传 resident 来源',
      '树屋对白管线无缝拓展（withered_treehouse.gd）：新增 _show_resident_lines 方法，复用 ExplorationResidents 对白控制器与输入锁',
      '三阶段对白全景出脸：入口哨兵警示、女王叶纹信物交付、击败伪王后关于“乱打与动物呼唤仍要随职业成长学习”的传道对白全面出脸',
      '任务推进与信物数量严格守恒：女王信物交付标记、迷雾林世界树通行权限与传承逻辑完全不变',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录枯枝专属肖像实装'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '二十六职业体系', path: '/vble/jobs', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-party-magic-elements-automaton-portrait',
    version: 'v2.2.85',
    date: '2026-10-22 21:28',
    title: '队伍魔法菜单属性标签全量上线 & 古魔道遗迹维护机械人专属肖像实装',
    category: 'ui',
    categoryName: '界面与NPC',
    icon: '✨',
    tagType: 'success',
    description: '全域魔法视觉体系与超古代遗迹探索迎来双重精致升级！【队伍菜单·魔法页 (magic_page.gd)】无缝接入 magic_element_label.gd 官方属性解析器，与战斗法术选择窗口实现统一规范：首行保持法术名与 MP 消耗（或仅战斗可用状态），次行呈现八大元素（火/冰/雷/水/土/风/光/暗）或无属性高对比度标签，MP 不足同步置灰；同时【古魔道遗迹 (lufenia_ruins)】自律保洁机械人（Automaton / npc_lu_automaton）正式实装金铜机壳蓝光眼窗官方 64×64 中性对白肖像（automaton-neutral.png），免费充能复苏全景出脸，两项机制回归测试 100% 绿灯全通！',
    highlights: [
      '队伍魔法菜单属性标签全量接入（magic_page.gd）：复用 magic_element_label.gd，三列布局与 84px 行高保持不变，两场景法术属性展示 100% 规范统一',
      '法力不足与可用性联动置灰：法术不可用或 MP 耗尽时，属性标签与首行文字完全同步应用 DISABLED_ENTRY_FONT_COLOR 置灰态',
      '古魔道维护机械人专属肖像实装（Automaton / npc_lu_automaton）：新增 automaton-neutral-v1/automaton-neutral.png，lufenia_recharge 来源透传',
      '免费全状态充能休整全景出脸：免费全队复活、HP/MP 与所有异常状态全满恢复，健康时与充能后对白全景出脸',
      '官网系统大典、场景名录与编年史（SystemsView.vue, scenesConfig.ts, UpdatesView.vue）全面收录'
    ],
    relatedLinks: [
      { label: '核心系统与特色机制', path: '/vble/systems', icon: '⚙️' },
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portraits-mermaid-service',
    version: 'v2.2.84',
    date: '2026-10-22 21:20',
    title: '人鱼海湾流歌与艾莉娜公主专属肖像接入 & 夜歌传唱与人鱼鳞片赠礼出脸实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🧜‍♀️',
    tagType: 'success',
    description: '苍澜洋人鱼海湾与深海圣域迎来动人叙事视效飞跃！【人鱼湾月牙岸 (mermaid_bay)】吟游诗人流歌（LiuGe / npc_m_bard）正式实装紫发蓝绿围领赭衣官方 64×64 中性肖像（liuge-neutral.png）；【海底人鱼聚居地 (mermaid_undersea)】人鱼公主艾莉娜（PrincessElina / npc_m_mermaid）实装海绿色长发金冠蓝宝原贝壳上衣官方 64×64 中性肖像（elina-neutral.png）；夜歌事件推进、深海人鱼鳞片赠礼与潮汐思念对白全景出脸，8 项强私用例与 6 项回归用例 100% 绿灯全通！',
    highlights: [
      '流歌专属夜歌诗人肖像实装（LiuGe / npc_m_bard）：新增 mermaid-service-neutral-v1/liuge-neutral.png，talk_bard 透传 resident 来源，海潮夜歌与琴音对白出脸',
      '艾莉娜人鱼公主肖像实装（PrincessElina / npc_m_mermaid）：新增 mermaid-service-neutral-v1/elina-neutral.png，talk_princess 透传 resident 来源，赠鳞与潮汐各分支全面出脸',
      '角色身份与未命名居民隔离：严格基于本人已安装声明与 ENTRIES 字典绑定，旧单参无来源调用完全保留，旁白与其它说话者绝不借用肖像',
      '剧情支线与信物交付绝对守恒：人鱼之鳞赠送标记、夜歌事件推进与潮汐归位任务链路 100% 守恒',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录人鱼双角色肖像实装'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-piano-record-list-achievements',
    version: 'v2.2.83',
    date: '2026-10-22 21:20',
    title: '队伍图鉴成就页八琴已演奏地点回顾清单实装 & 防剧透脱敏与纯只读投影架构',
    category: 'ui',
    categoryName: '界面与系统',
    icon: '🎹',
    tagType: 'success',
    description: '队伍百科成就系统迎来贴心的人性化体验飞跃！设置图鉴成就页（settings_encyclopedia.gd）正式升级为左右双列布局：左列保持原八琴演奏总数、琴圣称号与英雄之歌奖励说明，右列重磅上线【钢琴演奏记录】专属滚动回顾清单（PianoRecords / piano_record_list.gd）；复用当前存档的 8 位 visited_mask 掩码，按 1~8 号琴位列出已弹奏地点名称，未走访项严格脱敏显示“未发现钢琴”且底层不留真名与 tooltip 杜绝剧透，9 项强私与全套回归测试 100% 绿灯全通！',
    highlights: [
      '双列成就界面布局重构（settings_encyclopedia.gd）：左列自适应 480px 展示成就详情与琴圣称号，右列 470px 新增 PianoRecords 专属滚动清单',
      '八琴已演奏地点只读清单（piano_record_list.gd / piano_record_data.gd）：严格按 1~8 号钢琴一一投影，已弹奏项显示正式地图名并高亮，未弹奏项显示未发现占位',
      '严密防剧透脱敏设计：未演奏项在底层数据结构中不携带真名、地图 ID 或 tooltip，杜绝悬浮提示或数据层提前泄露秘密地点',
      '纯只读与严密生命周期管理：浏览纯只读，绝不误触演奏推进、到访写入或奖励下发；隐藏立即抹除文本，换档/周目/切场景永久撤权杜绝脏数据',
      '官网系统大典与编年史（SystemsView.vue, UpdatesView.vue）全面收录八琴演奏记录架构'
    ],
    relatedLinks: [
      { label: '核心系统与特色机制', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portrait-matoya',
    version: 'v2.2.82',
    date: '2026-10-22 21:15',
    title: '盲眼魔女玛托雅专属肖像接入 & 水晶眼寻回与苏醒之药对白出脸实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🧙‍♀️',
    tagType: 'success',
    description: '经典剧情支线与魔女隐所沉浸感深度跃升！【玛托雅洞窟 (ff1_matoya_cave)】盲眼魔女玛托雅（Matoya）正式实装全新红帽银带暗发遮面红袍官方 64×64 中性对白肖像（matoya-neutral.png），水晶眼失落哀叹、物物调配苏醒之药及王子唤醒后续致意等三阶段对白全景出脸；严格区分洞穴玛托雅与沙月摩陀雅独立绑定，5 项强私用例与 4 项回归用例 100% 绿灯全通！',
    highlights: [
      '洞穴魔女专属肖像实装（Matoya）：新增 cave-matoya-neutral-v1/matoya-neutral.png，talk_matoya 完整透传本人 resident 来源',
      '三阶段对白全景出脸：失落水晶眼哀叹、归还水晶眼调配苏醒之药、王子苏醒后续回访对白皆完整展现魔女肖像',
      '地点独立绑定严防混淆：严格限定 ff1_matoya_cave 安装点，绝不与沙月摩陀雅等同音角色或其它旁白混淆借用',
      '任务交换与道具容量逻辑守恒：持有满容量安全回退（不扣眼）、王子解咒与神秘钥匙主线链路 100% 守恒',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录玛托雅洞窟风土志与魔女肖像'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portraits-ash-scout-western-king',
    version: 'v2.2.81',
    date: '2026-10-22 21:10',
    title: '焦土老斥候与西城国王专属肖像接入 & 地窖烈火盾与王冠委托出脸实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🎭',
    tagType: 'success',
    description: '全域探索叙事与要塞遗迹沉浸感再度飞跃！【焦土烬堡废墟 (ash_keep)】老斥候（OldScout / npc_a_veteran）正式接入全新制作的沧桑灰袍白发官方 64×64 中性肖像（old-scout-neutral.png），废墟旧石路烈火盾地窖线索对白全景出脸；同时【西城荒废城堡 (ff1_western_keep)】西城国王（WesternKing）绑定王都君王官方 64×64 中性肖像（king-neutral.png），沼泽王冠委托交互全景出脸，两项机制回归与私有测试 100% 绿灯全通！',
    highlights: [
      '焦土废墟老兵专属肖像实装（OldScout / npc_a_veteran）：新增 ash-scout-neutral-v1/old-scout-neutral.png，talk_scout 完整透传 resident 来源，烈火盾地窖开启对白出脸',
      '西城国王委托肖像实装（WesternKing）：ff1_western_keep 绑定官方 king-neutral.png，沼泽洞窟王冠寻回委托全景呈现帝王肖像',
      '角色身份与未命名居民隔离：严格基于独立安装地点（LOCATION_ENTRIES）与本人声明匹配，旧单参回调无缝向下兼容，旁白与其它说话者绝不借用肖像',
      '任务流程与宝箱状态严格守恒：老斥候地窖开启标记 (CELLAR_FLAG) 与王冠战役触发规则完全不变，剧情状态与战斗链路 100% 守恒',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录两处剧情 NPC 肖像与地貌更新'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-dialogue-portraits-elf-doctor-renwu',
    version: 'v2.2.80',
    date: '2026-10-22 21:00',
    title: '精灵城王室医生肖像接入 & 刃无忍术授课反馈全景出脸实装',
    category: 'npc',
    categoryName: 'NPC与对白',
    icon: '🎭',
    tagType: 'success',
    description: '世界探索剧情沉浸感与角色微交互表现迎来双重细化！【精灵城·王室病室 (ff1_elf_castle)】王室主治医生（ElfDoctor）正式接入王都大臣官方 64×64 中性对白肖像（npc_p_minister-neutral.png），探视沉睡王子、解咒药方探讨与王室钥匙转交对白全景出脸；同时影之孤岛守护忍者【刃无 (RenWu)】在《忍者教习选择 (ninja_teaching_choice.gd)》已学授课结算反馈分支接入 ShadowResidents 透传管线，已学提醒全景展现官方中性头像（renwu-neutral.png），两项功能回归与强私用例 100% 绿灯全通！',
    highlights: [
      '精灵城医生专属肖像实装（ElfDoctor）：在 ff1_elf_castle 原安装点绑定王都大臣专属中性肖像，沉睡王子救治与玛托雅水晶眼对白出脸',
      '刃无忍术授课已学反馈出脸（ninja_teaching_choice.gd）：在玩家重复选择六旗忍术特技学习时，通过 _show_shadow_lines 透传完整 resident 来源，已学提示精准展现刃无肖像',
      '角色身份与未命名居民隔离：严格基于独立安装地点、节点名与声明匹配，不向原数据库注入冗余虚假 ID，旁白与其它说话者绝不借用角色肖像',
      '对白状态与任务链路绝对守恒：精灵城王子醒来动画、解咒换物链路及影之孤岛六旗忍术教学机制与价格完全不变',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录两处 NPC 肖像扩展'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-archive-facade-scout-weakness',
    version: 'v2.2.79',
    date: '2026-10-22 20:45',
    title: '秘法都抄写楼统一象牙立面收口 & 盗贼弱点侦察情报卡最小披露机制实装',
    category: 'maps',
    categoryName: '场景与战术',
    icon: '📜',
    tagType: 'success',
    description: '城镇建筑风格统一收口与战斗战术情报体系迎来全新协同升级！米西迪亚古都【抄写室 (ArchiveBuilding)】告别原巨大天文望远镜外观，正式换装为与白魔讲堂、黑魔回廊统一的白蓝金象牙石学术小楼（classroom-facade/single-1.png），保持原 ToArchive 门拓扑与书卷搬运工、校对学徒及昼隐手稿服务；同时战斗情报悬浮卡（AnalysisInfoCard）正式接入盗贼 JLV 14 特技【弱点侦察 (tech_thief_scout_weakness)】，标题呈现“侦察时情报”，独立格式化沿八大元素标准顺序揭示首个有限弱点，严守最小披露原则不泄露生命值与全套抗性，26 项邻居与强私回归测试 100% 绿灯通过！',
    highlights: [
      '抄写楼学术立面收口（ArchiveBuilding）：由原观星台巨大望远镜外观收口切换为白蓝金象牙石 128×128 独栋学术小楼，碰撞盒精准调整为 176×50，保持 ToArchive [200, 608] 入口与原坐标完全吻合',
      '盗贼弱点侦察情报卡接入（tech_thief_scout_weakness）：命中敌方目标时触发非模态悬浮卡，标题显示为【侦察时情报】，单页 206px 独立展示首个元素弱点',
      '八元素固定顺序最小披露（analysis_snapshot_text.gd scout）：严格沿火/冰/雷/水/土/风/光/暗顺序检索首个有限倍率 > 1 的元素；未探明时标明“未发现元素弱点”，绝不泄露敌方 HP 或其它抗性',
      '严格原子替换与会话保护：仅认敌方活目标单 hit scout 效果；被击倒、换波次或切场景时自动清理，鼠标点击右上角关闭，完全不抢占战斗菜单键盘焦点',
      '官网场景大典、战斗战术与职业体系（scenesConfig.ts, BattleTacticsView.vue, JobsView.vue, UpdatesView.vue）全面收录'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '战斗战术与跳字机制', path: '/vble/battle-tactics', icon: '💥' },
      { label: '二十六职业体系', path: '/vble/jobs', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-classroom-facades-signs',
    version: 'v2.2.78',
    date: '2026-10-22 20:30',
    title: '米西迪亚白黑魔讲堂实体立面升级 & 全域第 25 与 26 处用途招牌实装',
    category: 'maps',
    categoryName: '场景与地图',
    icon: '🏛️',
    tagType: 'success',
    description: '魔导学术圣殿地貌与城镇探索迎来精致具象化跃迁！米西迪亚古都原【白魔讲堂 (ToWhiteHall)】与【黑魔回廊 (ToBlackCorridor)】告别地表路碑容器，全面实装 128×128 白蓝金象牙石魔导独栋小立面（classroom-facade/single-1.png）；两座立面门楣分别挂载全域第 25 处（白光十字 shop_sign: white_magic）与第 26 处（紫晶符文 shop_sign: black_magic）原生商业与学术矢量标牌！环境系统（mysidia_environment.gd）自动隐藏旧传送路碑并设定 z_index=3 确保文字不被原立柱截断，原大导师白眉与黑袍导师五货架授课票据与主线完全守恒，新旧三组 12 项回归测试 100% 绿灯通过！',
    highlights: [
      '双学术实体立面落成（WhiteHallFacade / BlackCorridorFacade）：分别落位于 [384, 176] 与 [864, 176]，各拥有 176×50 实体阻挡墙，与北墙平滑契合',
      '全域第 25 与 26 处统一商业矢量看板：白魔讲堂门楣挂载“白魔法”白光十字看板 (shop_sign: white_magic, 偏移 -72, -140)，黑魔回廊挂载“黑魔法”紫晶看板 (shop_sign: black_magic, 偏移 -72, -140)',
      '标牌前景层级防截断（mysidia_environment.gd）：布景链自动隐藏旧 PortalPad 路碑贴图，将用途标牌 z_index 提升至 3，使副行文字完全避开既有立柱遮蔽',
      '教学法术货架与剧情拓扑绝对守恒：门点 [384, 208] 与 [864, 208] 及室内返点 [384, 288] 与 [864, 288] 坐标不变，两导师各 5 项高阶教材票据机制完好',
      '官网场景大典与编年史（scenesConfig.ts, UpdatesView.vue）全面收录第 25、26 处标牌与实体建筑立面'
    ],
    relatedLinks: [
      { label: '全域场景与风土名录', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-grand-analysis-paging-snapshots',
    version: 'v2.2.77',
    date: '2026-10-22 20:05',
    title: '学者大解析群体快照翻阅体系实装 & 首尾智能禁用与原子替换保护',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📖',
    tagType: 'success',
    description: '学者极意战术解析能力迎来完整闭环！情报悬浮卡（AnalysisInfoCard）正式拓展支持学者 JLV 20 极意特技【大解析 (tech_scholar_grand_analysis)】；命中全体敌方目标时标题自动切换为“大解析时情报”，底部激活【上一项】与【下一项】翻页控件与页码指示，严格按命中顺序独立保存各敌方快照，翻页不重读当前 HP，首尾页智能禁用，坏项整包拒绝，23 项高强度回归测试全绿通过！',
    highlights: [
      '大解析群体快照翻阅（analysis_info_card.gd）：支持 tech_scholar_grand_analysis 多命中目标，卡片尺寸维持 360×270，正文自适应调整为 166px',
      '上一项与下一项自适应翻页按键：底部展示 Previous 与 Next 按键，首页自动禁用 Previous，末页自动禁用 Next，居中显示 %d / %d 页码计数器',
      '纯鼠标响应与焦点零干扰：翻页按键设为 FOCUS_NONE 且仅响应自身鼠标点击，绝不抢占玩家行动指令菜单输入与全局取消键',
      '候选组原子替换与整包校验：逐项验证原生整数索引、活目标与 effect=analyze，遇到坏项或重复项整包拒绝，确保合法旧页不被脏数据清空',
      '官网战斗战术大典（BattleTacticsView.vue）全面收录学者大解析多目标快照翻阅体系'
    ],
    relatedLinks: [
      { label: '战斗战术与跳字机制', path: '/vble/battle-tactics', icon: '💥' },
      { label: '二十六职业体系', path: '/vble/jobs', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-loot-row-highlight-soft-gold',
    version: 'v2.2.76',
    date: '2026-10-22 19:56',
    title: '战后结算掉落行柔金渐隐高亮体系实装 & 单次去重与焦点零干扰',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎁',
    tagType: 'success',
    description: '战斗终局战利品结算表现迎来精致微交互提升！结算界面（battle_result.gd）接入专属掉落行动画组件（LootRowHighlight / loot_row_highlight.gd）；掉落条目入列时自适应呈现 0.8 秒柔金色 (Color(1.0, 0.96, 0.72)) 线性回落渐隐，利用 WeakRef 严格单次去重记录，纯视觉动画绝不干预确认键导航或掉落入库，暂停或切场景即时终止还原，11 项回归与动效测试 100% 绿灯通过！',
    highlights: [
      '0.8s 柔金线性回落动画（loot_row_highlight.gd）：掉落物品登场时自基础字体色插值至亮金色 (1.0, 0.96, 0.72)，在 0.8s 内平滑回落至基础字体色',
      'WeakRef 弱引用严格去重：每个战利品条目仅高亮一次，重复刷新与回退绝不重复触发闪烁',
      '键盘导航与焦点流动绝对守恒：动画组件完全独立，不干涉战利品结算逻辑，不影响确认键与手柄焦点流转',
      '暂停与换档会话即时恢复：当遭遇暂停、换档、周目轮回或切场景时，立即终止动画并重置基础色，杜绝跨会话残留',
      '官网战斗战术大典（BattleTacticsView.vue）全面收录战后结算掉落行柔金高亮回落体系'
    ],
    relatedLinks: [
      { label: '战斗战术与跳字机制', path: '/vble/battle-tactics', icon: '💥' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-medic-house-and-scholar-analysis-card',
    version: 'v2.2.75',
    date: '2026-10-22 19:52',
    title: '秘法都学城药铺 113 处室内落成 & 第 24 处商牌 & 学者魔物解析非模态情报卡',
    category: 'maps',
    categoryName: '场景与系统',
    icon: '🔮',
    tagType: 'success',
    description: '学术魔导圣殿与战斗战术解析迎来重磅双线突破！【秘法都·学城药铺 (MysidiaMedicHouse)】全域第 113 处独立安全室内正式落成，挂载第 24 处原生“道具店”商业矢量标牌 (shop_sign: item)，学城药剂师迁入室内柜台前调配以太、特级以太、万灵药与万能药；同时战斗系统上线学者特技【单目标解析 (tech_scholar_analyze)】非模态悬浮情报卡（AnalysisInfoCard / analysis_snapshot_text.gd），360×270 暗金面板非模态置于右上角，标明“解析时情报”并快照记录魔物 HP 与八大元素（火/冰/雷/水/土/风/光/暗）弱点、免疫、吸收与抗性四象归类，45 项回归与几何测试全绿通过！',
    highlights: [
      '全域第 113 处独立安全室内（scene/map/MysidiaMedicHouse.tscn）：秘法都东院北侧独立石台白蓝金中性商楼落成，学城药剂师迁入柜台 (640, 400) 供应以太、特级以太、万灵药与万能药',
      '全域第 24 处统一商业矢量看板：门楣挂载原生“道具店”专属矢量招牌 (shop_sign: item, 偏移 -72, -160)，实际 224×64 正墙稳定出入',
      '学者单目标解析情报卡（analysis_info_card.gd）：右上角 (900, 220) 呈现 360×270 暗金暗色面板，标明“解析时情报”，严禁随魔物后续受击递归重算',
      '八大元素四象快照归类（analysis_snapshot_text.gd）：倍率 > 1 为弱点、0 为免疫、< 0 为吸收、< 1 为抗性，无属性或无项目显式呈现“—”，拒绝未知字段臆测',
      '非模态零干扰交互架构：组件与正文开启 MOUSE_FILTER_IGNORE，绝不抢占行动菜单焦点，不暂停 ATB 行动条，右上角独立按钮支持鼠标主动关闭',
      '官网场景与战斗战术大典（scenesConfig.ts, BattleTacticsView.vue）全面收录第 113 处场景与解析情报卡机制'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '战斗战术与跳字机制', path: '/vble/battle-tactics', icon: '💥' },
      { label: '二十六职业体系', path: '/vble/jobs', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-magic-element-label-column',
    version: 'v2.2.74',
    date: '2026-10-22 19:35',
    title: '法术列表重构双行属性标签架构 & 八大元素中文权威解析上线',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '✨',
    tagType: 'success',
    description: '法术选择与战术研判体验迎来细节革新！魔法选择框（item_dialog_entries.gd）在魔法模式下重构名称列为垂直双行容器（MagicNameColumn），正式接入官方属性标签解析管线（magic_element_label.gd）；八大元素（火/冰/雷/水/土/风/光/暗）与无属性清晰呈现于法术名称正下方，保持单行文本平滑裁剪与右侧 MP 费用列原生对齐，法力不足同步置灰，5 项回归与几何测试 100% 绿灯通过！',
    highlights: [
      '垂直双行名称容器重构（item_dialog_entries.gd）：魔法模式下引入 MagicNameColumn (VBoxContainer)，上行法术名称保持 OVERRUN_TRIM_ELLIPSIS，下行呈现 20px 属性标签 (ElementLabel)',
      '八大元素官方权威映射（magic_element_label.gd）：火、冰、雷、水、土、风、光、暗严格只读原生 element 字段，空/none 明确为“无属性”，未知属性绝不随意臆测',
      '原有几何与信号绝对守恒：右侧 MP 费用列几何位置不动，所有文本/容器开启 MOUSE_FILTER_IGNORE，不污染选中索引与回传 payload 字典',
      '不可用状态同步置灰：角色 MP 不足或未解锁时，属性标签与法术名称同步应用 DISABLED_ENTRY_FONT_COLOR 优雅变灰',
      '官网底层架构手册（SystemsView.vue）全面收录法术列表双行属性标签设计规范与实装细节'
    ],
    relatedLinks: [
      { label: '底层引擎架构手册', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-moon-spice-house-shadow-portraits-and-weapon-steal',
    version: 'v2.2.73',
    date: '2026-10-22 19:20',
    title: '沙月城驼队香料铺 112 处室内落成 & 第 23 处商牌 & 影乡双立绘与偷盗跳字',
    category: 'maps',
    categoryName: '场景与系统',
    icon: '🏺',
    tagType: 'success',
    description: '沙月绿洲东院特色商铺与影中村落迎来重磅双线突破！【沙月城·驼队香料铺 (SandMoonSpiceHouse)】全域第 112 处独立安全室内正式落成，门楣悬挂第 23 处原生“道具店”商业矢量标牌 (shop_sign: item)，西域香料商人迁入室内柜台前调配沙月香料、万能药与特级以太；影中村落【病重的老族长 (Patriarch)】与【刃无 (RenWu)】接入官方 64×64 高精中性立绘与对白出脸管线；战斗系统实装【武器偷盗漂浮收据 (steal_receipt_text.gd)】错行动画与背包门禁；同时官方职业技能目录 (JobSkillDescription) 严格剧情防剧透门禁全线就绪！',
    highlights: [
      '全域第 112 处独立安全室内（scene/map/SandMoonSpiceHouse.tscn）：沙月绿洲东院独立落成驼队香料铺，西域香料商人迁入柜台 (640, 400) 供应沙月香料、万能药与特级以太',
      '全域第 23 处统一商业矢量看板：门楣挂载原生“道具店”专属矢量招牌 (shop_sign: item, 偏移 -72, -184)，与护具铺对称辉映',
      '影乡核心双立绘入库实装（assets/portraits/shadow-service-neutral-v1/）：病重的老族长 (patriarch-neutral.png) 与刃无 (renwu-neutral.png) 官方中性原件全量就绪，宗族往事对白出脸',
      '战斗武器偷盗即时漂浮收据（steal_receipt_text.gd）：按真实结算敌人坐标生成向上漂浮收据，严格显示金币掠夺、正式道具品名与金币/背包满载警示',
      '职业百科技能目录与防剧透门禁（job_skill_description.gd）：规范声明目录记载权威只读，针对 hidden_until_story 隐藏技能严格要求存档布尔旗标，返回与跨会话自动重置清空',
      '官网场景、职业与战斗战术大典（scenesConfig.ts, JobsView.vue, BattleTacticsView.vue）全面收录第 112 处场景与最新机制'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '二十六职业体系', path: '/vble/jobs', icon: '⚔️' },
      { label: '战斗战术与跳字机制', path: '/vble/battle-tactics', icon: '💥' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-moon-beggar-clue-portrait',
    version: 'v2.2.72',
    date: '2026-10-22 17:10',
    title: '沙月城沙漠乞丐官方专属中性肖像生成入库 & 黑市线索对白全景出脸',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📜',
    tagType: 'success',
    description: '沙月绿洲市井暗流对白沉浸感再获飞跃！沙月城街头【沙漠乞丐 (Beggar)】官方 64×64 高精中性立绘 (beggar-neutral.png) 正式生成并导入入库；施舍金币与地下黑市线索对白回调完整传入 resident 来源，次句无 speaker 提示与未知名旁白严格自动清脸，86 项回归测试全绿通过！',
    highlights: [
      '专属中性立绘全新入库（assets/portraits/beggar-neutral-v1/）：沙漠乞丐 (beggar-neutral.png) 棕褐风帽糙衣官方 64×64 高精原件全量就绪',
      '黑市线索对白管线打通（sand_residents.gd）：talk_beggar 回调正式携带 resident 来源节点，施舍与黑市指引对白精准展现立绘',
      '未施舍旁白与容量提示严格清脸：仅本人有效对白出脸，次句无 speaker 旁白与离开反馈 100% 自动卸除立绘框',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录沙漠乞丐档案与立绘实装表现'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sand-moon-armor-house-and-keeper-dancer-portraits',
    version: 'v2.2.71',
    date: '2026-10-22 17:05',
    title: '沙月驼队护具铺 111 处室内落成 & 第 22 处防具商牌 & 守墓人伴舞立绘实装',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🛡️',
    tagType: 'success',
    description: '沙月绿洲东院重磅落成与古陵剧场线索立绘双线飞跃！沙月城东路新辟 96 宽短桥与独立尽端东院（母图维持 1728×960），驼队商铺新立面接入【沙月城·驼队护具铺 (SandMoonArmorHouse)】全域第 111 处安全室内，门上挂载全域第 22 处统一定制标牌（首处专属“防具店”shop_sign: armor 标牌），驼队护具商入驻柜台提供 5 款沙漠防护具；同时古王陵【古陵守墓人 (TombKeeper)】与大剧场【剧场伴舞 (StageDancer)】接入专属中性肖像，线索对白全景出脸，28 项高强度回归测试全绿通过！',
    highlights: [
      '全域第 111 处独立安全室内（scene/map/SandMoonArmorHouse.tscn）：【沙月城·驼队护具铺】复用沙漠特色驼队商铺立面与石质地表，驼队护具商 (CaravanArmorer) 迁入室内 (640, 400) 调配皮胸甲、锁子甲、皮帽、圆盾与防沙长袍',
      '全域第 22 处统一商业矢量看板：门楣挂载全域首处原生“防具店”专属矢量招牌 (shop_sign: armor, 偏移 -72, -184)，楼体 224×96 严格保留中央门洞出入通道',
      '守墓人与剧场伴舞双立绘入库实装（assets/portraits/keeper-dancer-neutral-v1/）：古王陵白发奉祀官守墓人 (tomb-keeper-neutral.png) 与沙月大剧场台柱伴舞 (stage-dancer-neutral.png) 官方高精原件全量就绪',
      '线索服务回调精准出脸：古王陵地下暗道守墓线索与剧场后台休息室指引对话完整传入 resident 来源，次句无 speaker 提示与容量反馈严密清脸',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 111 处场景【沙月城·驼队护具铺】与第 110 篇风土志档案'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-camp-menu-shortcut-and-zhouyin-portrait',
    version: 'v2.2.70',
    date: '2026-10-22 16:55',
    title: '探索菜单重磅上线独立露营快捷专页 & 天象学徒昼隐专属立绘入库实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '⛺',
    tagType: 'success',
    description: '探索菜单第 12 核心指令正式填补双列第 6 行空位上线【露营】快捷专页（CampPage）！搭载独立露营许可判据（CampAccess），仅在世界大地图与鬼子岛法定光点激活，专精野营帐篷与小屋的即时预览与快速休整；同时米西迪亚天象学徒【昼隐 (ZhouYin)】接入深蓝短发蓝金法袍官方专属中性立绘 (zhouyin-neutral.png)，手稿赠礼全景出脸，23 项核心菜单回归与 15 项对白测试 100% 绿灯通过！',
    highlights: [
      '探索菜单第 12 项指令实装（scene/ui/partyMenu/camp_page.tscn）：对称填补双列第 6 行右侧槽位，完全保持主菜单原生面板尺寸，零库存支持优雅空态与返回焦点保持',
      '集中式法定露营许可判据（CampAccess）：仅在原野大地图 (world) 与鬼子岛法定光点激活，地下城与城镇自动禁用防误操作',
      '野营道具专精与原子休整：专精野营帐篷 (ID: 11) 与野营小屋 (ID: 21)，支持即时效果预览，队伍全满血全健康时拒绝使用且不扣减，0.16 秒自然淡入淡出',
      '天象学徒昼隐专属立绘入库（assets/portraits/zhouyin-neutral-v1/）：深蓝短发蓝金法袍官方 64×64 高精中性立绘 (zhouyin-neutral.png) 正式就绪',
      '手稿赠礼对白全景出脸：昼隐手稿赠礼回调完整携带 resident 来源节点，次句满容量提示与无 speaker 旁白精准自动卸除肖像框',
      '官网底层架构手册与场景大典（SystemsView.vue, scenesConfig.ts）全面收录露营快捷管线与昼隐人物档案'
    ],
    relatedLinks: [
      { label: '深渊系统与底层工程架构', path: '/vble/systems', icon: '⚙️' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-chunhui-sylphie-harlan-gift-portraits',
    version: 'v2.2.69',
    date: '2026-10-22 16:45',
    title: '春晖、希尔菲与哈兰 3 位专属赠礼剧情 NPC 原创新立绘入库实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '✨',
    tagType: 'success',
    description: '三大关键剧情支线核心赠礼 NPC 官方专属高精中性肖像正式生成入库！晨辉王宫【王宫侍女·春晖 (ChunHui)】棕发白头饰与橄榄裙、世界树王廷【树之女王·希尔菲 (Sylphie)】浅绿长发金饰青乳白袍，以及织造机械城【良心工匠·哈兰 (Harlan)】橙色额镜工作帽工装全面就绪；首句赠礼对话精准出脸，第二句领件提示与满容量反馈严密清脸，全链路 24 项回归断言全绿通过！',
    highlights: [
      '3 款专属中性立绘全新入库（assets/portraits/unique-gift-neutral-v1/）：春晖 (chunhui-neutral.png)、希尔菲女王 (sylphie-neutral.png) 与良心工匠哈兰 (harlan-neutral.png) 官方高精原件全量就绪',
      '全局条目精准绑定（ENTRIES）：npc_p_maid 绑定春晖、npc_w_queen 绑定希尔菲女王、npc_f_conscience 绑定工匠哈兰，严密维持各剧情节拍独立安装与离场守恒',
      '严格剧情门禁与清脸规则：希尔菲女王严格受世界树解救主线门槛保护；侍女与工匠赠物后次句无 speaker 提示与满容量反馈 100% 自动卸除立绘框',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步三位专属角色的立绘状态与人物背景'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-four-gift-residents-portraits',
    version: 'v2.2.68',
    date: '2026-10-22 16:40',
    title: '退隐武僧、叛军暗哨与营地炊事员等 4 名赠礼居民肖像实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎁',
    tagType: 'success',
    description: '全境赠礼支线与常驻居民对白沉浸感全面提升！【退隐武僧 (RetiredMonk)】接入神官僧侣中性肖像、【叛军暗哨 (RebelGuard)】接入帝国重铠守军肖像，裂口营地与复苏世界的【营地炊事员 (CampCook)】与【归乡炊事员 (RestoredCook)】双双接入织补物资妇中性肖像；对白与赠礼提示清脸逻辑严密保持，3 项高强度用例回归全绿通过！',
    highlights: [
      '四大赠礼常驻居民肖像全覆盖：退隐武僧 (RetiredMonk) 接入僧侣神官中性立绘、叛军暗哨 (RebelGuard) 接入重铠守军立绘，两地炊事员接入织补妇中性立绘',
      '赠礼与满容量清脸逻辑守恒：首句对白精准显现 64×64 中性立绘，次句无 speaker 赠物提示与 9999 满持有提示精准卸除肖像框，杜绝留存冒用',
      '同源外观身份严密隔离：炊事员外观虽与补毯人同源，但严格维持专属称谓与全名声明，未声明来源的同名旁白坚决拒绝借脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录 4 位常驻赠礼 NPC 档案与立绘实装表现'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-capital-medic-house-and-crit-damage-badges',
    version: 'v2.2.67',
    date: '2026-10-22 16:35',
    title: '帝都街角药铺第 110 处室内落成 & 第 21 处商业标牌 & 暴击弱点跳字管线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '💥',
    tagType: 'success',
    description: '帝都东院空间拓建与战斗跳字打击感双线飞跃！永曜帝都东路新辟 96 宽短桥与尽端东院（母图维持 1728×960），工坊风格侧楼接入【帝都·街角药铺 (CapitalMedicHouse)】全域第 110 处安全室内，门上挂载全域第 21 处“道具店”商业标牌，帝都药师入驻室内柜台平价供应 5 款常备药；同时战斗界面正式实装暴击（150% 字号 + 金黄轮廓）与弱点（WEAK 徽标联动淡出）动态装饰管线，漂泊琴师与老诗人服务肖像同步接入，39 项高强度回归测试全绿通过！',
    highlights: [
      '全域第 110 处独立安全室内（scene/map/CapitalMedicHouse.tscn）：【帝都·街角药铺】复用工坊楼体与石质地表，帝都药师 (ImperialMedic) 迁入室内 (640, 400) 提供金针、以太、万灵药、万能药与凤凰尾 5 款常备药',
      '全域第 21 处统一商业矢量看板：门楣挂载原生“道具店”矢量招牌 (shop_sign: item, 偏移 -72, -176)，身体 188×84 严格保留 84 宽平滑门洞',
      '暴击与弱点动态跳字管线（damage_number_badges.gd）：暴击触发 150% 放大字号与高对比金黄亮丽描边 (#ffd700)，弱点命中附加 WEAK 徽标子控件同步旋转浮动淡出',
      '严格实伤结算约束保底：仅对真实结算的正 HP 实伤生效，0 伤、吸蓝、格挡落空不误装饰，清波与换控制器子控件自毁无残留',
      '琴师名师双态服务肖像接入：漂泊琴师 (WanderingPianist) 与老琴师诗人 (PianoMasterPoet) 正式接入神官中性立绘 (npc_p_priest-neutral.png)，八琴试炼奖励对话全景出脸',
      '官网场景、商铺、风土志与战斗法则（scenesConfig.ts, BattleTacticsView.vue）全面同步第 110 处场景与跳字管线'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '战斗法则与数值模拟', path: '/vble/battle-tactics', icon: '⚔️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-matoya-reward-feedback-portrait',
    version: 'v2.2.66',
    date: '2026-10-22 16:28',
    title: '沙月舞娘摩陀雅反攻胜利奖励补领对白肖像全链路打通',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '💃',
    tagType: 'success',
    description: '沙月城反攻主线对白沉浸感再获细节补全！沙月城舞娘首领【摩陀雅 (MotoyaReturn)】在沙城反攻决战告捷后的【沙漠之核】特殊补领分支中，正式携带 resident 来源节点，打通官方中性肖像 (motoya-neutral.png)；对白完成后次句无 speaker 奖励提示精准自动清脸，老旧宿主平滑兼容，高强度用例回归全绿通过！',
    highlights: [
      '摩陀雅特殊补领分支打通（_show_lines）：反攻决战后补领“沙漠之核”支线对话正式传入 resident 来源，匹配官方中性肖像 (motoya-neutral.png)',
      '旁白与领件提示精准清脸：第一句台词精准出脸，第二句无 speaker 领取物品提示与满容量反馈自动卸除立绘框，杜绝留存错位',
      '双节点声明与主线守恒：沙月城普通态 (Motoya) 与反攻归来态 (MotoyaReturn) 统一受 node_variants 保护，不改任何奖励数值与主线状态',
      '官网场景与风土志（scenesConfig.ts）全面对齐摩陀雅反攻剧情分支与立绘表现'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-old-kingdom-aid-room-and-cleric-portrait',
    version: 'v2.2.65',
    date: '2026-10-22 16:25',
    title: '古王遗都互助药室 109 处室内落成 & 第 20 处商业标牌 & 四处修女肖像实装',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '💊',
    tagType: 'success',
    description: '古王遗都东区与黄昏界圣职对白双重升级！古王遗都东侧新拓 96 宽短桥与独立尽端院（母图维持 1728×960），白金侧拱门接入【古王遗都·互助药室 (OldKingdomAidRoom)】全域第 109 处安全室内，门上挂载全域第 20 处“道具店”商业标牌，遗都医者入驻柜台提供 4 款常备平价药；同时四处营地与集落【避难修女 (CampSister)】全面接入白金轻纱淡发官方 64×64 中性肖像 (cleric-neutral.png)，净化服务回调精准出脸！',
    highlights: [
      '全域第 109 处独立安全室内（scene/map/OldKingdomAidRoom.tscn）：【古王遗都·互助药室】复用白金残殿侧拱门与石壁地质，遗都医者 (ReliefMedic) 迁入室内 (640, 400) 调配金针、以太、万灵药与万能药',
      '全域第 20 处统一商业矢量看板：拱门门楣挂载原生“道具店”矢量招牌 (shop_sign: item, 偏移 -72, -168)，两侧石柱立柱碰撞留空中央 84 宽真实出入步道',
      '尽端院空间独立拓建：东路接 96 宽短桥连通尽端院，母图坐标维持 1728×960，酒馆、军械库残殿、王陵门与主线剧情人物原位守恒',
      '四处修女净化肖像入库实装（assets/portraits/twilight-cleric-neutral-v1/）：避难修女、裂口集落修女等 4 处净化服务 NPC 接入白金轻纱青蓝袖官方 64×64 中性肖像 (cleric-neutral.png)',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 109 处场景【古王遗都·互助药室】与第 108 篇风土志档案'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-joint-scientist-portrait-and-key-reset-feedback',
    version: 'v2.2.64',
    date: '2026-10-22 16:20',
    title: '避难学者联队肖像管线实装 & 设置系统键位恢复默认异常透明重试',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📜',
    tagType: 'success',
    description: '黄昏界符文研究对话与系统偏好健壮性双线升级！【避难光暗学者联队 (JointScientist)】（含“研究组长”/“联合研究组”别名）正式打通 resident 来源与官方学者中性肖像 (observer-neutral.png)；同时系统设置页第三页彻底修复“恢复默认”吞错误缺陷，若遇到配置阻写或环境异常，自动展开键位编辑器精准提示错误原因并提供原位重试机制，全链路 40 项高强度回归测试全绿通过！',
    highlights: [
      '避难光暗学者联队肖像接入（npc_tw_scientist）：黄昏界营地符文研究组长对话、领符文及情报回调正式携带 resident 来源，匹配学者中性肖像 (observer-neutral.png)',
      '多别名严密声明守恒：支持“研究组长”、“联合研究组”与全名统一绑定本人中性肖像，无来源同名或未声明节点严密防冒充',
      '系统恢复默认键位错误透明化：彻底告别静默吞写配置失败，当 KeyBindings.reset() 返回写入异常时，自动弹窗展示真实错误信息',
      '原位重试与焦点防护：错误面板提供原位重试入口，操作失败保留原按键配置不损坏，成功恢复则优雅聚焦原按钮',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录光暗学者联队档案与肖像实装状态'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '深渊系统与底层工程架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vata-service-portrait',
    version: 'v2.2.63',
    date: '2026-10-22 16:10',
    title: '营地瓦达情报服务对白肖像管线打通 & 节点双态立绘全景覆盖',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '⚔️',
    tagType: 'success',
    description: '继狭缝开路对白实装肖像后，时空裂口营地【瓦达 (Vata)】特殊情报与地图交互对白正式打通现有肖像管线！支持 node_variants 包含的原 Vata 营地节点，彻底消除特殊回调对白无来源丢失立绘的问题；继承 64×64 银青战甲配披肩官方中性肖像 (vata-neutral.png)，4 项高强度集成测试与 9 项基础对白测试全绿通过！',
    highlights: [
      '营地瓦达情报回调肖像打通：修复营地特殊情报服务对白无来源导致立绘丢失的问题，将 resident 来源完整传入 WorldExploration 管线',
      '节点变体双态覆盖（ENTRIES）：npc_tw_vata 正式接入 node_variants: ["Vata"]，狭缝开路战士态 (VataLast) 与营地特殊情报态 (Vata) 同步展现官方立绘',
      '同源 64×64 高精立绘继承：稳定显现银青战甲配披肩官方中性肖像 (vata-neutral.png)，非法复制节点与非关联节点严密拒绝借脸',
      '旧版与自定义宿主平滑兼容：保持单参数 _show_lines 与多参数 play_resident_lines 双向兼容，老旧控制器安全降级',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步瓦达营地情报服务与双节点立绘状态'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-encyclopedia-discovered-search',
    version: 'v2.2.62',
    date: '2026-10-22 16:10',
    title: '全景百科系统上线已收录条目实时名称检索与防剧透隔离',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📖',
    tagType: 'success',
    description: '探索菜单百科全书四大卷（怪物名册、职业谱系、特产风物、地理图鉴）全面实装名称检索栏！支持至多 64 字不区分大小写的平滑子串过滤；严格遵循防剧透与沉浸感原则，仅对已收录/已发现（known == true）条目进行匹配，未遭遇图鉴保持问号脱敏；搭载独立筛选索引、原生 120 条分页守恒、换档/跨周目即时清空与 Esc 智能撤销，29 项高强度回归测试全绿通过！',
    highlights: [
      '四大百科分卷共用搜索栏（encyclopedia_search_bar.gd）：怪物卷、职业卷、名产卷与地理卷统一挂载标准搜索栏，最高支持 64 字符自动去首尾空格不分大小写即时匹配',
      '严格已收录门禁与防剧透保护：必须 known 判定为真且具备有效标题方参与检索，绝不提前剧透未发现魔物或隐藏职业名称，空查询完美沿用原生未知占位',
      '筛选索引与目录身份精准解耦：检索过滤后的卡片保持原条目 ID / index 唯一绑定，避免条目点击详情时产生身份错位',
      '键盘与焦点智能调度：输入框内按 Esc 优先清空搜索词，再次按 Esc 或点空处优雅释放焦点；Enter 键平滑将焦点递交给首个检索结果，默认 cancel=X 不冲突原生按键',
      '周目/存档与生命周期守恒：换周目、读档或切换分类时自动清理旧查询关键词，不持久化无意义历史缓存，内存与容器身份严密守恒'
    ],
    relatedLinks: [
      { label: '全域检索中心', path: '/vble/search', icon: '🔍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-shadow-herb-house-connected',
    version: 'v2.2.61',
    date: '2026-10-22 16:05',
    title: '海外影乡竹叶药屋独立东院落成接线 & 全域第 108 处安全室内正式上线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🌿',
    tagType: 'success',
    description: '海外影之孤岛迎来全新空间拓建！横路东侧新辟 96 宽短桥连通独立尽端东院，母图规范维持 1728×960；【影乡·竹叶药屋 (ShadowHerbHouse)】作为全域第 108 处独立安全室内正式接线开放！采药人 (Herbalist) 唯一乔迁室内柜台桌前，门楣原生挂载第 19 处“道具店”商业标牌，常备供应金针、以太、万灵药与万能药 4 款特色药剂；剧情前后居民显隐与多段路线连续通行 100% 绿灯回归！',
    highlights: [
      '全域第 108 处独立安全室内（scene/map/ShadowHerbHouse.tscn）：【影乡·竹叶药屋】复用 clan-house 和风木质建筑，内设和风桌与地铺，采药人唯一迁入室内 (640, 400) 提供 4 款高效常备药剂',
      '全域第 19 处统一商业矢量看板：药屋正门挂载原生“道具店”矢量招牌 (shop_sign: item, 偏移 -72, -192)，保持与门洞合理净空与真实交互范围',
      '东院尽端独立连通：母场景横路东接 96 宽短桥直达东院，母图坐标维持 1728×960；原两楼九竹、三旧门与忍具看板全量守恒',
      '主线与居民严格守恒：母图原 8 行居民随剧情推进，告别前母 7+室内 1，告别后母 5+室内 1，刃无与影枫剧情节拍完全兼容',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 108 处场景【影乡·竹叶药屋】档案与药房货架详情'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-keyboard-rebinding-settings',
    version: 'v2.2.60',
    date: '2026-10-22 15:55',
    title: '设置系统全新支持键盘操作按键持久化改绑与原子容灾保护',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '⌨️',
    tagType: 'success',
    description: '系统设置页第三页重磅上线键盘按键改绑支持！玩家可自由定义上下左右四向移动、奔跑、交谈/调查、确认、取消与探索菜单等 9 大核心主键；采用完全独立于游戏进度存档的 user://keybindings.cfg 单机偏好持久化机制，搭载原子写入校验、损坏整包回退、方向键及 Enter/Esc 永久兜底、ui_accept 同步与按键冲突保护，7 组新测试与 23 项前置回归 100% 绿灯通过！',
    highlights: [
      '9 大核心动作改绑支持：上下左右移动 (move_up/down/left/right)、奔跑 (run)、交谈/调查 (interact)、确认 (confirm)、取消 (cancel) 与菜单 (menu) 全面开放自定义绑定',
      '独立单机偏好存储（user://keybindings.cfg）：采用严密 version=1 校验，系统键位与 RPG 存档完全解耦，更换存档、开启二周目或跨场景绝不污染游戏数据',
      '原子写入与全包容灾回退：配置经由临时文件 flush、长度与五字段校验、原子 rename 成功后方发布至 InputMap；遇损坏文件整包退回默认且保留坏文件便于用户恢复',
      '输入保护与原生 GUI 深度协同：方向键、Enter/Space/Esc 永久作为兜底事件常驻防死锁；确认/取消同步发布 ui_accept/ui_cancel 驱动原生控件；禁用 Tab 防止破坏焦点导航',
      '按键冲突排查与修饰键判定：跨动作同基键冲突严密排查；修饰键 (Shift/Ctrl/Alt/Meta) 仅奔跑动作允许单独使用，松开按键后原子提交',
      '底层系统架构手册（SystemsView.vue）同步收录键位自定义机制，全站响应式纯 UnoCSS 驱动'
    ],
    relatedLinks: [
      { label: '深渊系统与底层工程架构', path: '/vble/systems', icon: '⚙️' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-kageki-half-emperor-portraits',
    version: 'v2.2.59',
    date: '2026-10-22 15:50',
    title: '影枫、遗迹半面与终局皇帝言昭 3 位假面与皇权剧情 NPC 肖像实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎭',
    tagType: 'success',
    description: '三大命运剧情篇章核心角色官方 64×64 高精中性立绘正式入库！海外影乡宿敌【影枫 (Kageki)】遮面忍者额带、超古代鲁菲尼亚失落遗迹【半面 (HalfMask)】神秘半面具，以及终焉始源神殿【皇帝·言昭 (Emperor)】帝冠与华贵龙袍全面接入，与前期林道言昭依节点衣装精准隔离，剧情高潮对白沉浸感再获飞跃！',
    highlights: [
      '三位核心角色中性立绘入库（assets/portraits/kageki-half-emperor-neutral-v1/）：影枫遮面忍者风貌 (kageki-neutral.png)、鲁菲尼亚使者半面具 (half-mask-neutral.png) 与终局皇帝帝冠华袍 (emperor-neutral.png) 官方高精原件全量就绪',
      '全局条目精准绑定（ENTRIES）：npc_i_rival 绑定影枫、npc_lu_half 绑定半面、npc_em_yan_zhao 绑定终局皇帝言昭，严密维持各剧情节拍独立安装与离场守恒',
      '同名角色衣装与节点严格隔离：皇帝言昭与林道言昭同 speaker 分别按本人原节点/原衣装出脸，主角改名言昭或跨来源借脸 100% 拒绝出脸',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步三位核心角色肖像实装状态与风土背景',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-factory-aid-pharmacy-connected',
    version: 'v2.2.58',
    date: '2026-10-22 15:45',
    title: '织造城劳工救济药房独立北院落成接线 & 全域第 107 处安全室内正式上线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '💊',
    tagType: 'success',
    description: '织造机械城东侧装配街区迎来二期重磅拓建！在已落成的齿轮工坊前场北侧新辟 96 宽支路与独立北院，母场景维持 1728×960；【织造城·劳工救济药房 (FactoryAidPharmacy)】作为全域第 107 处独立安全室内正式接线开放！救济药师唯一乔迁室内柜台，门上原生挂载第 18 处“道具店”商业标牌，提供 3 款平价常备药水；同时修复存档导入失败后保留勾选槽位标识，4 大场景 23 项断言全绿通过！',
    highlights: [
      '全域第 107 处独立安全室内（scene/map/FactoryAidPharmacy.tscn）：【织造城·劳工救济药房】内设接待柜台与休息桌，救济药师 (FactoryMedic) 唯一迁入室内 (640, 400) 提供 3 款工矿常备药品服务',
      '工坊北侧支路与北院接线（json/maps/factory_visual.json）：在东侧齿轮工坊院北开辟支路连通独立北院，新门定位于 (1504, 320)，返回点 (1504, 400)，最窄通路保持 88 净宽无碰撞阻塞',
      '第 18 处统一商业标牌：新药房门上原生挂设“道具店 (item)”矢量标牌，使全域统一商业视觉导引体系拓展至 18 处',
      '存档导入失败身份保留（tests/unit/test_save_import_page_lifecycle.gd）：导入失败后保留已选记录标识，操作状态与视图渲染完全守恒',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 107 处场景【织造城·劳工救济药房】档案与药房货架详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-graham-portraits-battle-auto-start',
    version: 'v2.2.57',
    date: '2026-10-22 15:32',
    title: '骑士统领戈闻双形态地点肖像实装 & 战斗开战自动行动首选项上线',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛡️',
    tagType: 'success',
    description: '古王都主线剧情沉浸感与战斗操作便利性迎来双向飞跃！昔日王都首席圣骑士【骑士统领·戈闻 (Gowen/Graham)】正式实装官方 64×64 双形态中性肖像，分别匹配旧酒馆买醉态 (graham-tavern-neutral.png) 与废墟街区重披战铠誓师态 (graham-armor-neutral.png)；同时游戏系统设置正式加入“战斗自动开始 (battle_auto_start)”首选项，进入遭遇战即可直入首轮指令攻势，设置跨周目持久化守恒！',
    highlights: [
      '戈闻双形态中性立绘全量入库（assets/portraits/graham-neutral-v1/）：买醉沉沦酒客态 (graham-tavern-neutral.png) 与圣骑士重铠战袍态 (graham-armor-neutral.png) 官方高精原件全量就绪',
      '全局条目与地点变体动态映射（location_variants）：同一全局 ID npc_o_graham 依安装地点自动匹配对应原版衣装贴图，显式防范挪用到其他地图，主角借名 100% 拒绝出脸',
      '战斗自动开始首选项（gdscripts/core/ui/battle_auto_start.gd）：设置页新增战斗自动行动勾选框，遇敌载入后无需额外操作自动开启首轮战斗指令流，降低高频刷怪操作成本',
      '全态守恒与回归验证（test_dialogue_graham_location_portraits.gd / test_auto_start_preference.gd）：两阶段剧情回话正确出脸，设置切档与重置严格守恒',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步戈闻双形态档案与背景故事',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-cape-fish-shop-connected',
    version: 'v2.2.56',
    date: '2026-10-22 15:28',
    title: '海角港阿海鱼铺独立北院落成接线 & 全域第 106 处安全室内正式上线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🐟',
    tagType: 'success',
    description: '托尔纳海角商业街区版图再获大拓宽！海角港北岸开辟 192×96 短石桥连通 384×416 独立尽端北院，母地图扩至 1728×960；【海角港·阿海鱼铺 (CapeFishShop)】作为全域第 106 处独立安全室内正式接线开放！生鲜鱼贩阿海乔迁室内柜台，门上原生挂设第 17 处“道具店”商业标牌，4 大场景 16 脚本 64272 项断言全绿通过！',
    highlights: [
      '全域第 106 处独立安全室内（scene/map/CapeFishShop.tscn）：【海角港·阿海鱼铺】内设接待柜台与休息桌，生鲜鱼贩阿海 (Fishmonger, npc_c_fishmonger) 唯一迁入室内 (640, 400) 提供 4 款生鲜海产补给',
      '北岸短石桥与尽端北院接线（json/maps/cape_town_visual.json）：海角港母场景边界拓至 1728×960，北岸开辟桥口并接入独立尽端北院，入口门定位于 (1504, 352)，返回点 (1504, 432)',
      '第 17 处统一商业标牌：新鱼铺门上原生挂设“道具店 (item)”矢量标牌，使全域统一商业视觉导引体系拓展至 17 处',
      '无缝安全返回与双向避让（tests/unit/test_cape_fish_shop.gd）：E 键商店交互取消回同屋站位、南门返回北院原位、M 键离屋全态守恒，移动寻路系统将新自动门纳入动态避让',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 106 处场景【海角港·阿海鱼铺】档案与鱼铺货架详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-job-personal-progress-encyclopedia',
    version: 'v2.2.55',
    date: '2026-10-22 15:15',
    title: '队伍百科本人职业学习进度上线 & AP差额只读核算机制实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📊',
    tagType: 'success',
    description: '队伍菜单百科（settings_encyclopedia.gd）只读信息流进一步完善！新增队员本人职业学习进度控制器（job_personal_progress.gd 与 job_personal_progress_view.gd），严格基于队员实际 jobs 履历与共用 AP 池核算当前 JLV、上限与升阶所需 AP；区分 5/5 等阶段上限与 20/20 极意精通，官网职业大典同步上线“本人学习进度看板”！',
    highlights: [
      '本人职业学习进度解析（gdscripts/scene/ui/partyMenu/job_personal_progress.gd）：只读解析受控队员当前职业 JLV、履历上限与共用 AP，准确提示升至下一阶所需 AP 及差额缺口',
      '严密区分阶段上限与极意精通：旧履历 5/5 等低上限明确提示“已达当前上限”，绝不伪造成 20/20 终极精通；坏费用或无履历安全回退',
      '百科视图动态联动（job_personal_progress_view.gd）：跨帧 SubViewport、光暗分队变化与换档重锁均清空旧 Label，全态守恒 14 项断言全绿通过',
      '官网职业大典（JobsView.vue）全面上线“📊 本人学习进度与当前履历 (JobPersonalProgress)”看板',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '二十六职业体系与转职树', path: '/vble/jobs', icon: '⚔️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-job-magic-reference-encyclopedia',
    version: 'v2.2.54',
    date: '2026-10-22 15:05',
    title: '职业普通魔法教材使用范围实装 & 百科全技能解锁范围规范上线',
    category: 'equipment',
    categoryName: '神装与数值',
    icon: '📜',
    tagType: 'success',
    description: '队伍菜单百科全技能解锁规范迎来关键拼图！新增职业魔法教材范围判据控制器（job_magic_reference.gd 与 job_magic_reference_view.gd），严格基于纯目录判据（job_magic_access.catalog_allows）为各职业明确普通白/黑/时空/召唤教材使用边界；时空魔道士精准放行 Quick 例外，官网职业大典同步上线普通教材使用看板！',
    highlights: [
      '普通魔法教材范围解析控制器（gdscripts/scene/ui/partyMenu/job_magic_reference.gd）：白/黑/时空/召唤四大普通教材严格区分“不限于低阶”与“1～3阶”限制，Quick 教材作为时空职业例外精确放行',
      '百科界面动态接入（settings_encyclopedia.gd）：在职业详情页滚动末尾增设专属标签，锁定职业、切档换场景均清空旧 Label 并维持全态守恒',
      '邻域回归验证（tests/unit/test_job_magic_reference.gd）：15 项断言全绿通过，四职业卡说明/技能/AP 曲线与滚动返回完美兼容，零引擎诊断',
      '官网职业大典（JobsView.vue）全面上线“📖 普通教材使用范围 (JobMagicReference)”看板，与引擎纯目录判据逐字对齐',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '二十六职业体系与转职树', path: '/vble/jobs', icon: '⚔️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-boka-elf-qianluo-portraits',
    version: 'v2.2.53',
    date: '2026-10-22 15:00',
    title: '海盗首领博卡、伪精灵王与真皇王女茜罗 3 位核心剧情 NPC 肖像实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🏴‍☠️',
    tagType: 'success',
    description: '航海海盗、迷雾妖精与失落王陵三大核心篇章 NPC 官方 64×64 高精中性立绘同步实装！普拉博卡港【海盗首领·博卡 (Boka)】三角帽船长服、迷雾世界树【自称精灵王的人 (FalseElfKing)】狂妄王冠与暗林披风，以及古王陵【真皇王女·茜罗 (QianLuo)】赤褐发与蓝白王室披肩全面接入，航海启程、质问伪王与重披战铠等主线节拍沉浸感再获飞跃！',
    highlights: [
      '三位核心角色中性立绘入库（assets/portraits/boka-elf-qianluo-neutral-v1/）：海盗船长三角帽 (boka-neutral.png)、伪精灵王树纹王冠 (false-elf-king-neutral.png) 与古王朝真血披风 (qianluo-neutral.png) 官方高精原件全量就绪',
      '全局条目与地下王陵弱绑定双轨就绪：ENTRIES 绑定 Boka 与 FalseElfKing 全局 ID，LOCATION_ENTRIES 精准绑定古王陵 old_kingdom_tomb 茜罗 QianLuo 节点',
      '对白回话与全态守恒验证（tests/unit/test_dialogue_boka_elf_qianluo_portraits.gd）：非活动节拍日常回话正确显现 64×64 肖像，博卡两段出海对白连续出脸，主角改名借名 100% 拒绝出脸',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步三位核心角色肖像实装状态与风土背景',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-restored-apothecary-connected',
    version: 'v2.2.52',
    date: '2026-10-22 14:55',
    title: '复苏世界归乡药铺原位接线落成 & 全域第 105 处安全室内正式上线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🌿',
    tagType: 'success',
    description: '终焉复苏版图迎来里程碑式安全室内补齐！伴随移动寻路系统（ClickMovePortalGraph）精准避让非目标传送圈与自动门，复苏世界东侧原位建筑正式连通独立安全室内【复苏世界·归乡药铺 (RestoredApothecary)】，成为全域第 105 处独立室内场景！归乡药师乔迁室内柜台，门上原生挂设第 16 处“道具杂货”商业标牌，提供 6 款原价常备药品，4 大测试套件 16 项断言全绿通过！',
    highlights: [
      '全域第 105 处独立安全室内（scene/map/RestoredApothecary.tscn）：【复苏世界·归乡药铺】内设接待柜台与休息桌，归乡药师 (RestoredHerbalist) 唯一迁入室内 (640, 400) 提供 6 款基础恢复药品服务',
      '原位建筑重验与安全接线（json/maps/village_interiors.json）：复苏世界东侧 EastHome 原位 (976, 448) 绑定新入口门，返回坐标定位于 (976, 528)，经实机几何探针验证避让推进圈安全距离 108 > 48',
      '第 16 处统一商业标牌：新药铺门上原生挂设“道具店 (item)”矢量标牌，使全域统一商业视觉导引体系拓展至 16 处',
      '全态守恒与双向避让（tests/unit/test_restored_apothecary.gd）：E 键打开商店取消回原位、南门返回街道、M 键离屋三元组全态守恒，不提前触发尾声结局',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 105 处场景【复苏世界·归乡药铺】的档案、道具货架与导航详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-king-scout-scavenger-portraits',
    version: 'v2.2.51',
    date: '2026-10-22 14:45',
    title: '晨辉国王达里安、猎龙侦察兵与烬堡独眼/据点幸存者 4 位 NPC 中性肖像实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '👑',
    tagType: 'success',
    description: '王城核心领袖与天险/荒原居民肖像大典再迎重磅补齐！【晨辉国王达里安 (King)】王冠与深红王袍、龙栖岭【帝国猎龙侦察兵 (Scout)】轻装风帽、焦土烬堡【独眼 (OneEye)】眼罩拾荒客，以及沙月贫民窟【据点幸存者 (Survivor)】4 位角色全面接入官方 64×64 高精中性肖像，对白沉浸感全线拉满！',
    highlights: [
      '四位角色中性立绘全量入库（assets/portraits/king-scout-scavenger-neutral-v1/）：王权金冠与华贵长袍 (king-neutral.png)、侦察风帽与观测护目 (scout-neutral.png)、眼罩与粗布褐衣 (scavenger-neutral.png) 官方高精原件全量就绪',
      '全局条目与地点弱绑定双轨支持：ENTRIES 精准绑定 King/Scout/OneEye，LOCATION_ENTRIES 绑定沙月贫民窟据点幸存者 Survivor 节点，共用拾荒者模型贴图但保持身份独立',
      '对白回话与全态守恒验证（tests/unit/test_dialogue_king_scout_portraits.gd）：非活动节拍日常回话正确显现 64×64 肖像，独眼绝不跨场景认领幸存者，主角改名借名 100% 拒绝出脸',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步四位角色肖像实装状态与风土背景',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-vata-neutral-portrait',
    version: 'v2.2.50',
    date: '2026-10-22 14:40',
    title: '时空狭缝瓦达战甲肖像实装 & 存档记录删除失败清晰反馈修复',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛡️',
    tagType: 'success',
    description: '终局狭缝剧情对白与存档安全机制迎来双重升格！时空狭缝（rift）核心剧情开路战士【瓦达 (VataLast)】官方 64×64 银青战甲中性立绘正式入库并完成节点对白绑定；同时修复存档列表删除异常控制器（save_record_list.gd），遇到空目录或 I/O 阻塞失败时不再报出混淆的“无可删除记录”，而是精准呈现真实失败原因并不留残存错误码！',
    highlights: [
      '瓦达银青战甲中性立绘入库（assets/portraits/vata-neutral-v1/）：银青战甲、覆面头盔与深色战袍披肩 (vata-neutral.png) 64×64 高精头像全量就绪',
      '时空狭缝节点精准绑定（ENTRIES）：npc_tw_vata 绑定狭缝 VataLast 节点与“帝国毁掉过我的村子。今天这条路，我来打开。”原版开路誓言台词',
      '离场守恒与未授权保护（tests/unit/test_dialogue_vata_last_portrait.gd）：ch12_vata_path 节拍完成后瓦达依法离场，营地同名节点未经授权 100% 拒绝借脸',
      '存档删除失败精准反馈（tests/unit/test_save_delete_failure_feedback.gd）：删除开始前清零错误码，遇到真实 I/O 异常准确汇报失败，空选择保持“无可删除记录”不借用历史错误',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步瓦达战甲对白与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-factory-gear-workshop-court-connected',
    version: 'v2.2.49',
    date: '2026-10-22 14:32',
    title: '织造城齿轮工坊独立前场落成接线 & 全域第 104 处安全室内正式上线',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '⚙️',
    tagType: 'success',
    description: '工业重镇迎来核心版图拓展！织造城东侧短支路桥接 (Rect 1152,720,192,96) 与独立接待装配前场 (Rect 1312,576,384,320) 正式落成接线，母场景扩边至 1728×960；【织造城·齿轮工坊 (FactoryGearWorkshop)】作为全域第 104 处独立安全室内正式开放！齿轮装备改装商与动力铠装配员唯一迁入室内，门上增添原生“武器防具”商业标牌使统一定制标牌达到 15 处，5 大测试套件 22 项断言全绿通过！',
    highlights: [
      '全域第 104 处独立安全室内（scene/map/FactoryGearWorkshop.tscn）：【织造城·齿轮工坊】内设锻炉、安全地毯与原样桌台，齿轮装备改装商 (GearMerchant) 与动力铠装配员 (ArmorFitter) 唯一迁入室内 (496, 552 / 784, 552) 分别提供 3 款军械与 1 款动力铠服务',
      '短支路桥与单口前场接线（json/maps/factory_visual.json）：城东开辟 96 高短支路口，接入单口尽端接待装配前场，母场景边界同步拓宽为 1728×960，旧六位居民与四旧门保持原样',
      '第 15 处统一商业标牌：新工坊门上原生挂设“武器防具 (armory)”招牌，进一步完善城镇商业视觉导引体系',
      '无缝安全返回与双向避让（tests/unit/test_factory_gear_workshop.gd）：E 键商店交互取消回同屋站位、南门返回前场原位、M 键离屋全态守恒，移动寻路系统将新自动门纳入动态避让',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 104 处场景【织造城·齿轮工坊】的档案、军械价目与导航详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-matoya-node-variants-portraits',
    version: 'v2.2.48',
    date: '2026-10-22 14:25',
    title: '舞娘首领摩陀雅大舞台与反攻返城多形态肖像实装 & 多节点显式目录支持',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '💃',
    tagType: 'success',
    description: '绿洲明珠全流程剧情肖像正式齐备！对话肖像系统正式支持同一全局 ID 的显式多节点变体（node_variants）；舞娘首领摩陀雅在【沙月大剧场舞台后台 (Motoya)】与【反攻后返城集市 (MotoyaReturn)】两大核心原节点的非活动节拍日常回话全量接入官方中性肖像，严密维持各剧情节点独立安装与离场守恒！',
    highlights: [
      '显式多节点变体机制（gdscripts/scene/world/dialogue_npc_portrait_data.gd）：全局 ID npc_s_matoya 显式注册 node_variants: ["MotoyaReturn"]，各节点仍严格校验 node_name/name/texture 逐字一致',
      '两大原剧情节点全量实装：沙月大舞台后台更衣室 (Motoya，ch07_stage_leader) 与反攻集市入口 (MotoyaReturn，ch07_counterattack) 均正确显现 64×64 肖像',
      '离场与错误声明严格排斥（tests/unit/test_dialogue_matoya_node_portraits.gd）：屠戮事件后舞台 Motoya 保持离场绝不重新安装，贴图或节点名不匹配 100% 拒绝出脸',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步摩陀雅全形态立绘详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-sea-mother-neutral-portrait',
    version: 'v2.2.47',
    date: '2026-10-22 14:20',
    title: '人鱼族老巫母肖像实装 & 水之宝珠重访对白与领件回执对齐',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🧜‍♀️',
    tagType: 'success',
    description: '托尔纳海湾与深海圣域对白细节沉浸感再获提升！人鱼湾海底长者【人鱼族老巫母 (SeaMother)】官方 64×64 深海巫母中性肖像入库实装；同步对齐水之宝珠（ch04_tragic_tide）已领取重访反馈，两句巫母台词完整显现肖像，次句领件回执自动清空，剧情对白与深海存档数据严格守恒！',
    highlights: [
      '深海巫母原生中性立绘入库（assets/portraits/sea-mother-neutral-v1/）：深蓝发饰与深海珊瑚配饰 (sea-mother-neutral.png) 64×64 高精头像全量就绪',
      '全局条目精准绑定（ENTRIES）：人鱼族老巫母 (npc_m_elder) 严格绑定海底聚居地节点 (SeaMother) 与原版三句对白',
      '任务重访与领件回执对齐（test_dialogue_sea_mother_portrait.gd）：首句与次句巫母台词连续显现专属中性肖像，追加的系统领件回执无 speaker 自动清空，自定义主角姓名或无来源借名 100% 拒绝借脸',
      '官网场景、NPC 大典与风土志（scenesConfig.ts）全面同步深海巫母对白与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-claimed-reward-portraits-preservation',
    version: 'v2.2.46',
    date: '2026-10-22 14:15',
    title: '守树人与隐者老雷奖励重访肖像对齐 & 对话系统元数据透传修复',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎖️',
    tagType: 'success',
    description: '任务领取与剧情奖励重访细节体验升格！修复探索居民系统（exploration_residents.gd）在处理任务已领取反馈时丢失人物上下文的隐患；世界树守树人（ElfGuard，土之护符）与龙栖岭驯龙隐者（DragonHermit，猎龙队徽章）在玩家重访时，首句 NPC 角色台词完整展现 64×64 中性肖像，并在次句物品已领取提示中自动清空肖像，对话与奖励全态严格守恒！',
    highlights: [
      '任务重访元数据透传修复（gdscripts/scene/world/exploration_residents.gd）：_show_lines 正式传入 resident 字典，确保对话控制器能识别说话人身份与头像资源',
      '角色台词与领件回执隔离（tests/unit/test_dialogue_claimed_reward_portraits.gd）：守树人与老雷首句台词显现专属中性肖像，追加的系统领件回执无 speaker 自动清空肖像，改名或跨角色借名 100% 拒绝出脸',
      '游戏数据与存档状态严格守恒：测试仅输入私有完成状态与已领取标记，不重复发放装备物品，不经历自然战斗或剧情推进',
      '官网大典（scenesConfig.ts）与更新编年史全面同步这一对白细节优化',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-guest-inn-courtyard-connected',
    version: 'v2.2.45',
    date: '2026-10-22 14:12',
    title: '米西迪亚东侧独立院落与访学馆正式接线实装 & 全域第 103 处安全室内上线',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏨',
    tagType: 'success',
    description: '学城版图迎来里程碑式拓展！米西迪亚天穹城东侧短支路石桥 (Rect 1152,720,192,96) 与独立东院 (Rect 1312,576,384,320) 正式接线落成，母场景扩边至 1728×960；【秘法都·访学馆 (MysidiaGuestInn)】作为全域第 103 处独立安全室内正式开放，访学馆主乔迁室内前台提供 100 G 平价休整，双向通行、E 键取消、M 键离屋与全态守恒 19 项全量回归全绿通过！',
    highlights: [
      '独立东院与石桥无冲突接线（json/maps/mysidia_visual.json）：保留原 32~36 地区及所有原有门户/居民/主线坐标，仅在右侧空域开启对应桥口与独立院落，正式石墙精准碰撞 (1408,646,192,42)',
      '全域第 103 处独立安全室内（scene/map/MysidiaGuestInn.tscn）：【秘法都·访学馆】配置双床铺与休息木桌，访学馆主 (GuestHost) 唯一迁入室内 (640, 400) 提供 100 G 深度休息宿屋服务',
      '严密寻路避让与几何回归全绿（tests/unit/test_mysidia_guest_inn.gd）：5 组测试 19/19 强项全绿，两段历史与四原真实来源连续 click_path 净空验证，与新入库的逐边图寻路完美协作，绝对避让非目标门圈',
      '官网场景、商铺与风土志（scenesConfig.ts）全面收录第 103 处场景【秘法都·访学馆】的档案、宿屋价目与导航详情',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-elder-revisit-portrait-and-narrow-route',
    version: 'v2.2.44',
    date: '2026-10-22 14:06',
    title: '村长重访日常对白肖像实装 & 寻路逐边图狭窄通道通行恢复',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '👴',
    tagType: 'success',
    description: '宁静村长者与高密度地图寻路体验全面完善！宁静村村长阿鲁诺在完成序章主线后的重访日常回话正式接入官方中性肖像；同时，引擎寻路系统上线全新的 ClickMovePortalGraph 逐边图子系统，在整格余量导致狭长走道断路时自动恢复逐边合法路径，彻底解决米西迪亚洞阶返点至世界出口等复杂通道寻路断联！',
    highlights: [
      '村长阿鲁诺重访肖像实装（test_dialogue_elder_revisit_portrait.gd）：村长 (npc_v_elder) 完成 ch00_homecoming 后的重访回话正确显现 64×64 中性肖像 (npc_p_archivist-neutral.png)，次句旁白严格不借脸出图',
      '逐边图窄路自动恢复系统（gdscripts/scene/world/click_move_portal_graph.gd）：针对传送门与关卡高密度场景，当 AStarGrid2D 保守余量导致窄道误判为障碍时，控制器通过逐边图建立无干涉线段，精准恢复通行能力',
      '核心场景狭窄通路全绿通过（test_click_move_portal_narrow_route.gd）：测试涵盖米西迪亚秘法洞阶返点至世界出口等核心窄道，保证路线连通的同时绝对避让旧门触发圈',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步村长重访立绘状态与寻路算法升级',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-inactive-story-npc-portraits',
    version: 'v2.2.43',
    date: '2026-10-22 14:02',
    title: '十一大主线剧情人物非活动节拍肖像全量绑定 & 始源神殿与各城日常回话实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📜',
    tagType: 'success',
    description: '全域核心主线人物非推进日常对话体验圆满落定！神殿祭司长、神殿守卫队长、林道言昭、龙骑士苍岚、森林哨戒队长、飞空艇言昭、工坊劳工、实验厅忆纱、沙月掮客、学都索菲长老与两界村民共 11 位剧情 NPC 官方中性肖像正式绑定；严格见证原 StoryMapScene 非活动节拍回话机制，不推进主线或领取奖励，守护对话全态守恒！',
    highlights: [
      '十大全局剧情 ID 肖像入库绑定（ENTRIES）：旅行者言昭 (npc_r_prophet, npc_airship_prophet)、神殿祭司长 (npc_t_high_priest)、神殿守卫队长 (npc_t_captain)、龙骑士苍岚 (npc_l_canglan)、森林哨戒队长 (npc_w_sentinel)、工坊劳工 (npc_f_laborer)、实验厅忆纱 (npc_f_sophia)、索菲长老 (npc_my_sophie)、两界村民 (npc_tw_refugee_a)',
      '砂之月都情报掮客正式实装（LOCATION_ENTRIES）：沙月集市掮客 (Broker) 弱绑定接入军需官中性肖像',
      '非活动节拍严格隔离测试（test_dialogue_inactive_story_portraits.gd）：私 host 安装 StoryMapScene 见证 active beat 不同、advance_resident_story 拒绝推进，只保留普通回话并正确显现 64×64 肖像，主角改名或跨角色借名 100% 拒绝出脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步始源神殿、晨曦大道与沙月集市等 11 位剧情人物的日常回话与肖像状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-phase-identity-canglan-motoya-portraits',
    version: 'v2.2.42',
    date: '2026-10-22 13:56',
    title: '战役阶段人物苍岚与摩陀雅肖像实装 & 剧情门槛与离场状态守恒',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🐉',
    tagType: 'success',
    description: '主线关键阶段对白呈现全面升格！战舰核心战役后空域制空掩护的【龙骑士苍岚】（米西迪亚）与剧场领袖事件后救助难民的【摩陀雅】（沙月贫民区）2 位特定剧情阶段人物中性肖像正式实装上线；严守 after_beat 与 until_beat 出现与离场门槛，保证未触发不提前出脸、离场后绝不借名假借！',
    highlights: [
      '两套阶段中性肖像入库（assets/portraits/phase-identity-neutral-v1/）：龙骑士苍岚 (canglan-neutral) 与舞娘领袖摩陀雅 (motoya-neutral) 64×64 高精头像全量就绪',
      '阶段剧情居民全量绑定（LOCATION_ENTRIES）：龙骑士苍岚 (CangLanSupport, ch06_warship_core后米西迪亚) 与摩陀雅 (MotoyaAtSlum, ch07_stage_leader至ch07_massacre沙月贫民区)',
      '严密剧情门槛与离场守恒（test_dialogue_phase_identity_portraits.gd）：阶段未完成前人物绝不安装、肖像绝不提前显现；离场后彻底清空，主角同名或无来源借名 100% 拒绝借脸出图',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步砂之月都与米西迪亚 2 位阶段人物的对白、位置与实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-resident-portraits',
    version: 'v2.2.41',
    date: '2026-10-22 13:52',
    title: '米西迪亚与时空裂口四大居民肖像实装 & 守望者与保管员风貌入库',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🔮',
    tagType: 'success',
    description: '魔法学都与次元断层常驻人物肖像圆满实装！米西迪亚天穹城云桥守望者、观星台镜片保管员、大书库管理员与时空裂口前哨索菲长老 4 位常驻角色官方 64×64 中性肖像正式入库上线；守望者蓝袍兜帽、学都保管员白领蓝袍与索菲长老白发兜帽 3 套立绘模型精准匹配，严格维持场景地点弱绑定与全态守恒！',
    highlights: [
      '三套学都原生中性立绘入库（assets/portraits/mysidia-resident-neutral-v1/）：云桥守望者 (hooded-sentry-neutral)、学都保管员 (custodian-neutral) 与索菲长老 (hooded-elder-neutral) 64×64 头像全量就绪',
      '四大常驻学术与前哨角色全量实装（LOCATION_ENTRIES）：云桥守望者 (CloudSentry)、镜片保管员 (LensKeeper)、书库管理员 (Archivist) 与时空裂口索菲长老 (SophieEnvoy)',
      '保管员与管理员共享模型身份严密隔离（test_dialogue_mysidia_resident_portraits.gd）：书库管理员与镜片保管员虽共享外观，但说话人身份严格互斥，自定义主角姓名或无来源借名 100% 拒绝出脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步米西迪亚天穹城、观星台、大书库与时空裂口 4 位角色的对白、位置与实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-civic-resident-portraits-portal-avoidance',
    version: 'v2.2.40',
    date: '2026-10-22 13:48',
    title: '织造城与永曜帝都四大民政居民肖像实装 & 洞窟关卡与自动传送门网格避让',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🏛️',
    tagType: 'success',
    description: '工业心脏与帝国皇都民生对白沉浸感全面升级！织造城工坊伤工、永曜帝都宫门传令员、广场疏散书记与救济分粮人 4 位常驻民政角色官方 64×64 中性肖像入库实装；同步升级移动寻路系统，将非目标自动门 (Area2D)、剧情推进圈与原场景洞窟关卡全量纳入网格障碍避让算法，根绝跑图误碰传送！',
    highlights: [
      '三套民政原生中性立绘入库（assets/portraits/civic-resident-neutral-v1/）：工坊包扎劳工 (worker-neutral)、避难书记 (clerk-neutral) 与配给分粮人 (cook-neutral) 64×64 原生头像全量就绪',
      '四大常驻民政角色全量实装（LOCATION_ENTRIES）：包扎中的劳工 (InjuredWorker)、宫门传令员 (PalaceMessenger)、疏散书记 (EvacuationClerk) 与分粮人 (BreadDistributor)',
      '共享外观身份严密防假借（test_dialogue_civic_resident_portraits.gd）：传令员与伤工同外观但身份各自独立，主角重名或无来源借名 100% 拒绝出脸；保持全部对话内容与全态守恒',
      '寻路网格避让关卡与自动门（test_click_move_portal_contract.gd）：ClickMoveController._build_grid 将 Area2D 自动门与洞窟关卡纳入障碍避让，杜绝 AStar 线路切角误触发场景跳转',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步织造城与永曜帝都 4 位角色的对白、位置与实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-shadow-isle-resident-portraits',
    version: 'v2.2.39',
    date: '2026-10-22 13:36',
    title: '影之孤岛与忍者世家六大居民肖像入库 & 迷雾渡口与茶寮风土实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🥷',
    tagType: 'success',
    description: '海外隐世忍者圣地对白沉浸感全面升格！影之孤岛山谷竹林哨兵、迷雾摆渡人、竹编匠、入门学徒、茶寮煮茶人与族长内堂侍药人 6 位常驻居民官方 64×64 中性肖像入库实装；精准保留竹林、迷雾渡口与茶寮经典剧情对白，严格断言各场景身份弱绑定与称呼防假借！',
    highlights: [
      '三套影乡原生中性立绘入库（assets/portraits/shadow-resident-neutral-v1/）：紫头巾匠人 (weaver-neutral)、蓝兜帽蒙面住民 (masked-resident-neutral) 与采药侍茶侍者 (tea-attendant-neutral) 64×64 头像全量就绪',
      '影乡六大常驻角色全量实装（LOCATION_ENTRIES）：竹林哨兵 (BambooSentry)、摆渡人 (Ferryman)、竹编匠 (BambooWeaver)、影乡学徒 (WatchApprentice)、煮茶人 (TeaKeeper) 与侍药人 (ClanAttendant)',
      '同称呼跨场景严格隔离（test_dialogue_shadow_resident_portraits.gd）：影乡学徒与龙栖岭岩屋学徒虽同称“学徒”，但各取专属模型；自定义主角姓名与无来源借名 100% 拒绝出脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录影之孤岛 6 位角色的档案、对白与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-twilight-resident-neutral-portraits',
    version: 'v2.2.38',
    date: '2026-10-22 13:25',
    title: '黄昏界/新晶石/避难所九大常驻角色立绘实装 & 难民与观测者风貌入网',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🌌',
    tagType: 'success',
    description: '末世避难与光复之野市井众生肖像圆满落定！引擎正式实装三组全新中性立绘模型（避难旅人、晶石观测者、营地修补匠），覆盖黄昏界断层、避难宿舍、时空裂口营地、新晶石祭坛与始源复苏世界的 9 位常驻角色，守护两界交汇处的人文温度与身份纯粹！',
    highlights: [
      '三套黄昏避难中性立绘入库（assets/portraits/twilight-resident-neutral-v1/）：常驻旅人 (traveler-neutral)、观测登记官 (observer-neutral) 与修补工匠 (mender-neutral) 64×64 高精像素材全量就绪',
      '九大末世与复苏角色全量实装（LOCATION_ENTRIES）：寻亲人 (MissingSearcher)、姓名登记员 (RecordKeeper)、补毯人 (BlanketMender)、疲惫避难者 (ShelterPatient)、裂口归来者 (RiftSurvivor)、营地修补匠 (ToolRepairer)、晶石观测员 (CrystalObserver)、两界旅人 (MemoryPilgrim) 与复苏归乡村民 (RestoredVillager)',
      '跨区域同外观称呼隔离（test_dialogue_twilight_resident_portraits.gd）：同一原贴图的登记员绝不能授给观测员称呼，修补匠与补毯人严格区分，无来源借名 100% 拒绝出脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步黄昏断层、时空裂口与复苏世界 9 位角色的战术对白与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-fifteen-scholars-clerks-couriers-portraits',
    version: 'v2.2.37',
    date: '2026-10-22 13:10',
    title: '十五位学者/文书/信使常驻居民立绘入库 & 三大经典风貌实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📜',
    tagType: 'success',
    description: '全域大地图风土与常驻市井 NPC 肖像覆盖率实现决定性跨越！引擎正式接入三套全新经典中性肖像资产（差旅文书、年轻学徒紫兜帽、紫风帽信使），覆盖涵盖工坊街、沙月集市、古王陵、米西迪亚、龙栖岭与时空裂口等全域 15 位重要常驻居民，对话临场感与沉浸体验全面升格！',
    highlights: [
      '三套经典中性立绘入库（assets/portraits/scholar-courier-neutral-v1/）：工坊差旅文书 (factory-traveler-neutral)、学徒紫兜帽 (mysidia-student-neutral) 与紫风帽信使 (twilight-courier-neutral) 原版 64×64 头像全量就绪',
      '跨域十五位重要 NPC 全量实装（LOCATION_ENTRIES）：工时记录员、商队账房、归乡旅人、书卷搬运工、低年级学生、校对学徒、遗迹记录员、岩屋学徒、报平安信使、跨界信使、补给搬运员、裂口哨兵、测绘信使、研究助手与断后斥候',
      '同名防串脸与多来源隔离（test_dialogue_scholar_courier_portraits.gd）：织造城与鲁菲尼亚两名同称“记录员”的 NPC 严密隔离各自模型，错身份或无来源借名 100% 拒绝出脸',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录六大城邦与次元裂隙 15 位角色的档案、对白与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-phase-gated-support-npcs-portraits',
    version: 'v2.2.36',
    date: '2026-10-22 13:00',
    title: '战后与阶段支援 NPC 肖像接入 & 剧情状态守恒断言落地',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛠️',
    tagType: 'success',
    description: '核心主线节点推进与阶段性支援角色肖像全量接入！针对战舰停机后出现的船坞技师、米西迪亚战役支援忆纱与光复战后世界的修墙工人三大角色，严格按剧情门槛 (after_beat) 隔离安装，弱绑定随舰轮机员与帝国公民中性立绘，杜绝任何提前渲染与状态污染！',
    highlights: [
      '三大阶段性支援角色肖像入库（LOCATION_ENTRIES）：战舰核心船坞技师 (CoreTechnician)、米西迪亚观星台协助形态忆纱 (YiShaSupport) 与复苏世界修墙工人 (RestoredBuilder) 肖像接入',
      '剧情门槛严格隔离（test_dialogue_phase_location_portraits.gd）：未达成 ch06_warship_core 前置节拍时，技师与支援忆纱绝不安设进场；达成后方可触发正确 64×64 中性对白头像',
      '称呼防盗用与状态守恒断言：无来源以“技师”、“忆纱”或“工人”发话时 100% 拒绝出脸，严守各场景节点生命周期隔离',
      '官网场景大典（scenesConfig.ts）全面收录织造城战舰、米西迪亚学术圣都与复苏之野三处阶段角色的战术对白与肖像状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-nine-town-location-residents-portraits',
    version: 'v2.2.35',
    date: '2026-10-22 12:55',
    title: '五大城镇九大市井角色肖像全量接入 & 地点弱绑定矩阵扩展',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '👥',
    tagType: 'success',
    description: '全域城镇市井沉浸对白迎来里程碑式突破！涵盖织造机械城、砂之月都、古王都废墟、永曜帝都等 5 大区域的 9 位原常驻普通居民对白肖像全量接入；基于地点声明弱绑定机制，复用船工、灯塔守望老人、老水手、军需补给员与大臣等经典中性立绘，原居民台词、巡游与状态 100% 严密守恒！',
    highlights: [
      '跨城九大市井角色全面实装（LOCATION_ENTRIES）：织造城货运工 (Porter)、下夜班守门人 (GateWatcher)、月都绿洲送水人 (WaterCarrier)、驼队护卫 (CaravanGuard)、街头鼓手 (StreetMusician)、旧酒馆主人 (TavernHost)、废墟补墙石匠 (Mason)、失钟守钟人 (BellKeeper) 与帝都停钟看守 (Clockkeeper) 头像全量接入',
      '地点弱绑定矩阵扩展（dialogue_town_location_portraits.gd）：5 地点 9 角色声明严格匹配原生贴图与节点名，跨场景同外观绝不串脸，无来源借名 100% 拒脸',
      '全场景居民巡游与对白时序守恒：老酒馆店主杯中酒台词、石匠每日十块石、送水人舍不得洒一滴等经典剧情对白原汁原味呈现',
      '官网场景与 NPC 大典（scenesConfig.ts）全面同步 3 大城邦 9 位角色的战术见闻档案与肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-location-bound-portraits-copyist-traveler-drain-worker',
    version: 'v2.2.34',
    date: '2026-10-22 12:48',
    title: '地点绑定肖像机制落地 & 泥板抄录员/避难旅人/水道工头像接入',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📍',
    tagType: 'success',
    description: '非编号常驻居民对话沉浸感重大飞跃！引擎创新实装基于安装地点与原节点声明的专属肖像绑定机制（LOCATION_ENTRIES）；王宫侧殿泥板抄录员、和声营地避难旅人与帝都地下水道维护员对白中性头像正式接入，坚决不向目录捏造全局 ID，守护原生数据纯粹性！',
    highlights: [
      '地点绑定肖像架构创新（dialogue_npc_portrait_data.gd）：针对原目录无全局 ID 居民，按安装地点 (resident_location_key) + 节点名 + 原全名 + 声明贴图四重校验解析肖像，未知 ID 绝不降级，严防身份穿透',
      '三大地点非编号角色全量接入（LOCATION_ENTRIES）：王宫侧殿抄录室泥板抄录员 (PalaceCopyist)、和声营地避难旅人 (CampTraveler) 与帝国地下水道维护员 (DrainWorker) 头像完美显示',
      '六类异常身份全面防御拒入（test_dialogue_location_portraits.gd）：地点缺失、错误地点、伪造 ID、改名与篡改贴图等 6 种异常情形 100% 拒绝出脸，守护角色归属权',
      '同名防假借与主角撞名保护：主角姓名若改为“泥板抄录员”或“避难旅人”，严格回退纯文本排版，只有真实场景交谈实体才能触发肖像',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录泥板抄录员、避难旅人与水道维护员三大角色的档案、对白与肖像状态'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-village-guards-and-knight-captain-portraits',
    version: 'v2.2.33',
    date: '2026-10-22 12:40',
    title: '王都近卫骑士长与宁静村双守卫肖像入网 & 老兵岁月细节实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛡️',
    tagType: 'success',
    description: '原初大陆要地守卫与近卫统领全面实现对话中性立绘接入！晨辉王宫近卫骑士长、宁静村大门值守雷恩与城垛巡逻老兵老齐官方 64×64 中性肖像入库；老兵独有岁月细节刻画，巡逻暂停复位交谈机制及同装居民别称防假借全面通过引擎严密断言！',
    highlights: [
      '三大城防/近卫角色立绘入网（assets/portraits/guard-neutral-v1/）：近卫骑士长 (KnightCaptain)、守卫雷恩 (Guard) 与守卫老齐 (OldGuard) 对白肖像接入，雷恩与骑士长共享经典银盔蓝金甲中性立绘',
      '退伍老兵专属年龄细节实装（old-qi-neutral.png）：结合“二十年前签停战书”经典台词，由原铠甲同源派生眼角与面部岁月沉淀，保持中性坚毅神情与纯银盔甲一致性',
      '巡逻恢复站姿交谈机制（test_dialogue_guard_portraits.gd）：针对老齐固定路线巡逻，解决接近暂停与恢复原站姿状态后展开对话的时序断言，严防贴图与动作状态错乱',
      '同装防借脸与别称隔离防御：同套银甲的两名守卫互换名字或无来源借名均无法调取肖像，严格捍卫角色身份所有权',
      '官网场景与 NPC 大典（scenesConfig.ts）全面收录雷恩、老齐与近卫骑士长三位重要角色的立绘状态与战术对白'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '全域更新记录与编年史', path: '/vble/updates', icon: '🔄' }
    ]
  },
  {
    id: 'up-mysidia-guest-court-layout-and-navigation-qa',
    version: 'v2.2.32',
    date: '2026-10-22 12:35',
    title: '米西迪亚访学馆独立院落草稿归档 & 导航避碰几何探针矩阵验证',
    category: 'maps',
    categoryName: '场景与地标',
    icon: '🏛️',
    tagType: 'info',
    description: '米西迪亚学术圣都外院规划迈入严谨验证阶段！官方访学馆 (MysidiaGuestInn) 独立外院布局草稿 (courtyard-draft.json & courtyard-review.html) 正式立项归档；全面完成 7 组几何探针共 14 项路径安全测试，严守原路进洞与剧情推进避碰红线！',
    highlights: [
      '访学馆独立院落规划立项（docs/verification/mysidia-guest-court-20261022/）：保持原 mysidia 地图身份与原 32~36 级区间，规划东侧连桥 Rect(1152, 720, 192, 96) 与外院 Rect(1312, 576, 384, 320)，地图边界拓展至 1728×960',
      '可审阅布局说明图（courtyard-review.html）：自包含四层显示开关（网格/建筑碰撞/规划路径/门圈），楼体地基 (1504, 688)、自动门 (1504, 720) 与返回点 (1504, 800) 精确标注',
      '7 轮几何探针矩阵严格诊断（probes/README_PROBES.md）：揭示白魔讲堂与黑魔回廊返程至新门 AStar 线路距旧 ToCave 仅 45.25 < 48 像素，断然否决未达标拓扑，坚决不以单 case 假冒安全',
      '导航避碰责任边界隔离：证实 ClickMoveController._build_grid 仅避 StaticBody2D 而未避 Area2D 非目标门圈，已将几何重叠证据移交 bug 专线协同推进',
      '官网场景大典（scenesConfig.ts）同步将米西迪亚古都更新为“访学馆外院规划中”严谨状态'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '世界地图与大荒原', path: '/vble/dungeons', icon: '🌍' },
      { label: '未来功能规划与蓝图', path: '/vble/roadmap', icon: '🚀' }
    ]
  },
  {
    id: 'up-tree-guard-azar-citizen-portraits-and-mysidia-court-qa',
    version: 'v2.2.31',
    date: '2026-10-22 12:25',
    title: '世界树守卫/沙月学者/帝都公民肖像入网 & 秘法都院落探针归档',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🏛️',
    tagType: 'success',
    description: '核心城邦多区域角色肖像全量落地！世界树古木守卫、沙月大剧场学者阿扎尔与永曜帝都迷茫公民官方中性头像正式入库实装；秘法都访学馆院落 4 组几何探针与排除证据严谨归档！',
    highlights: [
      '三大城邦核心角色立绘接入（assets/portraits/tree-azar-citizen-neutral-v1/）：世界树守卫 (ElfGuard)、沙月大剧场学者阿扎尔 (ScholarAzar) 与帝都留守公民 (LostCitizen) 64×64 头像全量实装入网',
      '剧情阶段演进与离场保护（test_dialogue_tree_azar_citizen_portraits.gd）：阿扎尔于剧场风波离场后旧残留节点不借脸，各场景角色身份与生命周期严密隔离',
      '秘法都访学馆院落几何探针归档（docs/verification/mysidia-guest-court-20261022/probes/）：保存 4 组未达标候选探针证据，严守原路净距 > 48 像素与无 Advance 交叉红线',
      '官网场景大典（scenesConfig.ts）全面收录世界树守卫、学者阿扎尔与迷茫公民的肖像实装状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-ship-lab-portraits-and-resident-alias-collision-guard',
    version: 'v2.2.30',
    date: '2026-10-22 12:20',
    title: '帝国飞空艇与织造实验厅角色肖像实装 & 居民别称碰撞防御防护',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🚢',
    tagType: 'success',
    description: '工业与重装战舰角色沉浸体验全面升格！织造工坊首席研究员忆纱、帝国飞空艇随舰轮机员与撤离补给员官方对白中性头像正式入库实装；严格实现居民别称防假借防御与自毁/撤离剧情阶段隔离！',
    highlights: [
      '飞空艇与实验厅核心角色立绘接入（assets/portraits/ship-lab-neutral-v1/）：首席研究员忆纱 (ChiefScientist)、随舰轮机员 (DeckEngineer) 与撤离补给员 (ShipQuartermaster) 64×64 头像全量实装入网',
      '剧情阶段演化立绘保持（test_dialogue_ship_lab_portraits.gd）：战舰阶段推进后船员对白保持正确中性肖像，不推进未触发的自毁或撤离操作',
      '居民别称碰撞防御防护验证（test_dialogue_portrait_resident_alias_collision.gd）：当玩家角色自定义姓名撞车居民别称时，严格回退纯文本排版，杜绝任何肖像盗用与身份混淆',
      '官网场景大典（scenesConfig.ts）与风土志全面同步更新 3 位核心科研/舰勤角色档案与实验厅风土描述',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-shared-model-five-npc-portraits-and-temple-airship',
    version: 'v2.2.29',
    date: '2026-10-22 12:15',
    title: '始源神殿双侍童与飞空艇瞭望员等五大 NPC 肖像精确绑定',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🏛️',
    tagType: 'success',
    description: '视觉资源严谨复用重大进展！始源神殿双侍童、帝国旗舰撤离瞭望员、普拉博卡逃亡市民与造船船坞大师共五大经典 NPC 正式接入高精度官方中性头像；严密实现同外观不同身份独立校验！',
    highlights: [
      '五大经典 NPC 对白头像精确绑定（dialogue_npc_portrait_data.gd）：始源神殿守石侍童甲 (WestAcolyte) 与乙 (EastAcolyte)、旗舰撤离瞭望员 (DeckLookout)、普拉博卡逃亡市民 (PravokaRefugee) 与船坞大师 (PravokaShipwright) 全量入网',
      '同系外观独立身份校验（test_dialogue_shared_model_portraits.gd）：双侍童外观相同但严格互不借名，更不得借用宁静村小皮身份，确保各场景角色血肉丰满',
      '连句与叙述智能切换：船坞大师两句对白持续说话时立绘保持不灭；侍童次句纯叙述时平滑收回头像恢复全宽文本',
      '官网场景大典（scenesConfig.ts）与风土志全面升级 5 位 NPC 肖像状态与始源神殿/帝国飞空艇甲板描述',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-refugee-tavern-deckhand-portraits-and-factory-geometry-qa',
    version: 'v2.2.28',
    date: '2026-10-22 12:10',
    title: '酒馆水手与密林难民肖像入网 & 织造工坊几何排除验证归档',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '⚓',
    tagType: 'success',
    description: '港口酒馆与远洋航路角色视觉大丰收！海角酒馆老板查理、醉酒老水手、码头领班、远洋船长与密林流亡难民阿肯官方中性对白肖像全量实装入网；织造城工坊排除冲突门点几何证据正式归档！',
    highlights: [
      '难民与酒馆人物立绘接入（assets/portraits/refugee-tavern-neutral-v1/）：迷雾深林阿肯 (Aken)、海角酒吧老板查理 (Charlie) 与醉倒老水手 (OldSeaman) 64×64 头像全量实装入网',
      '码头水手与远洋航标肖像接入（assets/portraits/deckhand-neutral-v1/）：码头吊机领班 (DockForeman)、远洋船长 (Captain) 与旗舰甲板信号兵 (DeckSignalman) 头像就绪',
      '严格见证测试验证（test_dialogue_refugee_tavern_portraits.gd & test_dialogue_deckhand_portraits.gd）：酒馆同室人物严格防借脸，原船长航海推进后保持同像',
      '织造工坊门点几何排除证据归档（docs/verification/factory-workshop-candidate-20261022/）：拒绝穿路冲突候选，严守母城原路与居民拓扑无损原则',
      '官网场景大典（scenesConfig.ts）全面收录 6 位新登场及升级肖像的居民档案',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-hermit-shepherd-portraits-and-factory-gear-workshop',
    version: 'v2.2.27',
    date: '2026-10-22 12:00',
    title: '龙栖隐者与平原牧羊人肖像接入 & 织造城齿轮工坊商人乔迁',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🐉',
    tagType: 'success',
    description: '野外与工业重镇双重进展！晨辉郊外忧愁的牧羊人与龙栖岭驯龙隐者老雷官方对白中性头像正式入库实装；织造机械城齿轮装备改装商与动力铠装配员正式乔迁独立安全室内工坊！',
    highlights: [
      '郊外与天险人物对白肖像接入（assets/portraits/hermit-neutral-v1/）：牧羊人 (Shepherd) 接入老农中性立绘，驯龙隐者老雷 (DragonHermit) 专属 64×64 隐修头像全量实装入网',
      '跨身份别名防假借保护（test_dialogue_road_hermit_portraits.gd）：初见交谈首句展像、次句叙述收回；非绑定别名绝不借脸',
      '织造城齿轮工坊独立室内场景（FactoryGearWorkshop.tscn & test_factory_gear_workshop.gd）：齿轮改装商与动力铠装配员乔迁室内安全区，全城八大常驻居民与武器/重铠货单完好无损',
      '官网场景大典（scenesConfig.ts）全面同步收录牧羊人、驯龙隐者对白立绘及织造工坊室内重构',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-house-portraits-and-lighthouse-dialogue',
    version: 'v2.2.26',
    date: '2026-10-22 11:55',
    title: '三大地标侧室居民对白肖像接入 & 灯塔守望老人连句立绘保持',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🏠',
    tagType: 'success',
    description: '城镇侧室室内沉浸感再突破！宁静村伤兵侧房、晨辉王宫抄录室与海角灯塔顶层三大常驻人物官方对白中性头像正式入库实装；守灯老人连续对话立绘保持与伤兵/编纂官旁白平滑收回！',
    highlights: [
      '三大地标侧室人物对白头像接入（assets/portraits/house-neutral-v1/）：玛莎宿屋伤兵 (InjuredSoldier)、王宫抄录室图书编纂官 (RoyalArchivist) 与海角灯塔守望老人 (LighthouseKeeper) 64×64 头像全量实装入网',
      '智能连句与旁白判定（test_dialogue_house_portraits.gd）：守灯老人第二句“老人：大断崖下还有海路...”说话人一致保持头像不灭；伤兵与编纂官第二句为纯叙述时自动收回立绘恢复全宽文本',
      '物理距离与交互避让：王宫侧厅从北侧净空交谈，智能规避南侧抄录员遮挡，保障交互触发率 100%',
      '官网场景大典（scenesConfig.ts）全面同步收录灯塔守望老人、远征伤兵与图书编纂官对白肖像状态',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-palace-portraits-and-departed-guard',
    version: 'v2.2.25',
    date: '2026-10-22 11:50',
    title: '晨辉王宫三大核心人物对话肖像接入 & 离场宿主权限隔离',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '👑',
    tagType: 'success',
    description: '王都殿堂沉浸度跃升！晨辉王宫三大常驻核心人物（宫廷大臣谢礼、神官莫远、旅行者言昭）官方对白中性头像正式入库实装；严格实现离场人物与旧会话宿主节点权限彻底隔离！',
    highlights: [
      '晨辉王宫三大核心对白肖像接入（assets/portraits/palace-neutral-v1/）：大臣谢礼 (Minister)、神官莫远 (RoyalPriest) 与旅行者言昭 (PalaceProphet) 64×64 头像全量实装入网',
      '发言人与旁白精准判定：首句发言时自动展示已核验中性立绘并文本右移，次句叙述或旁白时瞬时收回肖像恢复全宽排版',
      '离场宿主权限彻底隔离（test_dialogue_palace_portraits.gd）：言昭于序章离场（until_beat: "ch00_meet_prophet"）后，旧会话残留引用无法越权授予新对话肖像，绝不诈尸冒领',
      '官网场景大典（scenesConfig.ts）与晨辉王城居民名录同步升级王宫三位核心角色对白肖像档案',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-twilight-shelter-inn-sign-and-road-env-refactor',
    version: 'v2.2.24',
    date: '2026-10-22 11:45',
    title: '黄昏界·避难宿舍宿屋看板接入 & 全域世界布景通用看板架构重构',
    category: 'maps',
    categoryName: '核心系统与场景',
    icon: '⛺',
    tagType: 'success',
    description: '两界裂隙避难版图补全！黄昏界（twilight_world）西侧避难宿舍帐篷正式挂载“休息睡眠”宿屋用途牌，提供 60 G 简易床位与热水休整；road_environment.gd 架构重构，实现全域场景通用看板声明即装即用！',
    highlights: [
      '黄昏界避难宿舍宿屋看板实装（twilight_visual.json）：西侧避难帐篷（ToShelter 门点坐标 200, 600）门楣挂载“休息睡眠”宿屋矢量标识，避难宿舍管理员（ShelterHost）提供 60 G 休整恢复',
      '全域布景通用看板安装架构重构（road_environment.gd）：在 dress_interactives 阶段统一解析 props 中的 shop_sign 配置，彻底移除个别地图脚本的冗余覆盖，提升渲染健壮性',
      '经 test_shelter_inn_shop_sign.gd 见证测试严格断言，母地图与室内四门拓扑完好无损',
      '官网场景大典（scenesConfig.ts）与终焉庇护所特性全面同步收录避难宿舍宿屋服务及风土志',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-shadow-ninja-shop-sign',
    version: 'v2.2.23',
    date: '2026-10-22 11:40',
    title: '影之孤岛·忍具隐屋矢量看板实装 & 动态遮挡机制扩展',
    category: 'maps',
    categoryName: '核心系统与场景',
    icon: '🥷',
    tagType: 'success',
    description: '海外隐世探索强化！影之孤岛（shadow_isle）西侧忍具隐屋门楣正式挂载原生“忍具店”矢量牌，走近时平滑过渡至 0.42 透明度半透明遮挡；忍具匠与走私商专设货单完备！',
    highlights: [
      '影之孤岛忍具隐屋矢量看板接入（regional_shop_sign.gd）：西侧隐屋（shadow_hideout，门点坐标 200, 600）门楣绘制专属“忍具店”标识牌',
      '物理与交互安全隔离：招牌节点为纯 CanvasItem 控件，无 PhysicsBody2D 或 Area2D 干扰，杜绝行走阻挡与多余交互提示',
      '高空房檐动态遮挡：角色经过屋后或门前时，招牌平滑褪至 0.42 极淡透明度，保证主角与同伴视野开阔',
      '官网场景风土志（scenesConfig.ts）与终焉庇护所特性全面同步收录',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-npc-portraits-and-elfheim-magic-signs',
    version: 'v2.2.22',
    date: '2026-10-22 11:30',
    title: '宁静村常驻居民对白中性肖像接入 & 艾尔芙双魔法树屋矢量牌实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🧑‍🌾',
    tagType: 'success',
    description: '世界沉浸感再升级！宁静村三大常驻居民（村妇阿梅、老农李伯、小皮）官方对白中性头像正式入库接入；艾尔芙精灵之里白魔与黑魔树屋门楣安装原生矢量用途牌与动态遮挡！',
    highlights: [
      '宁静村居民对话头像正式接入（dialogue_npc_portrait_data.gd & assets/portraits/npc-neutral-v1/）：村妇阿梅 (VillageMother)、老农李伯 (Farmer) 与顽童小皮 (VillageBoy) 64×64 头像就绪，由实体弱引用与节点配置多重核验，杜绝冒认与幽灵图像',
      '艾尔芙魔法树屋矢量看板实装（regional_shop_sign.gd）：白魔树屋与黑魔树屋门楣挂载原生绘制“白魔法”与“黑魔法”看板，走近时平滑过渡至 0.42 透明度遮挡',
      '无肖像与旁白严格回退全宽纯文本，杜绝非授权别名越权使用肖像',
      '官网城镇大典（scenesConfig.ts）与场景目录同步收录宁静村三位新居民肖像档案及艾尔芙魔法看板特性',
      '全站响应式纯 UnoCSS 架构与列表通用分页器稳定运行，TypeScript 0 编译报错'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-portrait-story-collision-guard',
    version: 'v2.2.21',
    date: '2026-10-22 11:25',
    title: '主角肖像剧情姓名撞名防冒认机制实装 & 运行态会话隔离',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛡️',
    tagType: 'success',
    description: '对话立绘渲染鲁棒性重大跃升！dialogue_neutral_portrait.gd 正式引入全域权威身份索引，当自定义改名撞车剧情 NPC 或大典角色时智能降级为纯文本，杜绝 NPC 冒用主角脸；跨场景与存档会话生命周期严格隔离！',
    highlights: [
      '全域权威剧情/居民姓名索引缓存（_reserved_speaker_identities）：覆盖 story_dialogue_data.gd、Story.json 与 exploration_residents.json，智能规避同名歧义',
      '撞名安全降级：自定义改名若与剧情角色或居民名称冲突，自动放弃肖像渲染并保持标准纯文本排版，严防身份穿帮',
      '运行态会话与周目隔离（_context_current）：跨场景切换、新周目流转或存档重载时即刻撤销原肖像权限，杜绝旧时间轴图像泄漏',
      '经 test_dialogue_portrait_story_name_collision.gd 严格测试（docs/verification/portrait-story-collision-20261022/），全量断言通过',
      '官网英雄传记（CharactersView.vue）五大主角状态同步升格为【🎭 对话立绘已实装】'
    ],
    relatedLinks: [
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-capital-relief-house-online-cape-fish-qa',
    version: 'v2.2.20',
    date: '2026-10-22 11:20',
    title: '永曜帝都·救济所正式实装入网 & 救济管事迁居与海角几何论证',
    category: 'maps',
    categoryName: '核心系统与场景',
    icon: '🏛️',
    tagType: 'success',
    description: '帝都后勤版图补全！永曜帝都·救济所（CapitalReliefHouse）独立安全区实装，原广场 100 G 救济所管事正式迁入室内，提供全队伤员床位休整与基础餐食补给；五轮严格几何探针与实墙碰撞证明全量过审！',
    highlights: [
      '永曜帝都·救济所独立场景实装（CapitalReliefHouse.tscn）：门点坐标 (240, 880)，返回坐标 (384, 880)，内部布置独立床榻与议事长桌，安全区结界覆盖无随机遇敌',
      '救济所管事（ReliefHost）正式乔迁室内（640, 400）：提供 100 G 全状态恢复宿屋服务，同步保持母地图原路、空座与四门布景无损',
      '完整五轮几何探针（v1~v5）与实墙碰撞证明（docs/verification/capital-relief-house-20261022/）：经 test_capital_relief_house.gd 全量断言，新旧门避让间距均 > 40~48 像素安全标准',
      '海角镇鱼铺单候选方案论证排查（docs/verification/cape-fish-shop-candidate-20261022/）：拒绝穿门冲突候选，严守既有原路与居民拓扑无损原则',
      '官网城镇大典（scenesConfig.ts）与场景目录同步收录救济所建筑、NPC 居民与 100 G 宿屋服务清单'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-dialogue-portraits-capital-relief-art',
    version: 'v2.2.19',
    date: '2026-10-22 11:10',
    title: '五大主角对话半身立绘正式接入剧情系统 & 帝都救济所素材落地',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎭',
    tagType: 'success',
    description: '单机物语沉浸感飞跃！classic_dialogue_layout.gd 与 dialogue_neutral_portrait.gd 深度协同，正式将五大主角（纳哈特、塞拉、艾吉斯、格雷夫、索尔）64×64 像素头像接入全场景与战斗对白；帝都救济所（CapitalReliefHouse）美术图幅与室内安全区全面推进！',
    highlights: [
      '剧情对话头像系统正式实装（dialogue_neutral_portrait.gd）：主角发言时对话框左侧自动呈现 64×64 最近邻采样半身像，正文文本平滑右移；旁白与无肖像 NPC 说话时自动收回立绘并恢复全宽排版',
      '跨周目与单名校验：严格限定当前上阵角色的唯一有效显示名，杜绝改名混淆与旧时间轴残留',
      '帝都救济所美术实机素材就绪（assets/maps/empire-capital/relief-house/raw-sheet.png）',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与列表通用分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-portraits-draft-characters-pagination',
    version: 'v2.2.18',
    date: '2026-10-22 11:05',
    title: '五大主角经典对话半身立绘正式立项 & 英雄传记响应式分页全量覆盖',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎨',
    tagType: 'success',
    description: '核心英雄视觉迎来里程碑进展！纳哈特、塞拉、索尔、埃癸斯与格雷夫五大主角官方常态对话立绘（assets/portraits/dialogue-neutral-v1/）母版与 64×64 像素渲染资产全数就绪；官网英雄传记（CharactersView.vue）同步升级为响应式通用分页器与高对比度阵营检索！',
    highlights: [
      '五大英雄官方立绘草稿立项（assets/portraits/dialogue-neutral-v1/）：纳哈特（暗之死囚）、塞拉（白魔导士）、索尔（晨辉剑士）、埃癸斯（铁壁圣骑）与格雷夫（苍蓝龙骑）1254×1254 高清母版与 64×64 游戏实机贴图就绪，建立严密 manifest.json 与 SHA 验真',
      '英雄传记通用分页全量覆盖：CharactersView.vue 全面接入 usePagination 响应式引擎，支持手机端极简自适应与每页尺寸灵活调节',
      '帝都救济所（CapitalReliefHouse 前瞻）安全区内室与 100 G 宿屋服务推进中',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构稳固运行'
    ],
    relatedLinks: [
      { label: '英雄传记与光暗誓约', path: '/vble/characters', icon: '👥' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-capital-relief-house-ap-curve',
    version: 'v2.2.17',
    date: '2026-10-22 11:00',
    title: '帝都救济所室内安全区前瞻推进 & 职业大典 AP 升级曲线合入引擎基准',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏛️',
    tagType: 'info',
    description: '帝国首都（empire_capital）独立安全区「帝都救济所 (CapitalReliefHouse)」架构规范就绪（test_capital_relief_house.gd），原户外 100 G 救济所管事规划迁入室内专属吧台；同时职业大典原生 AP 成本折线图（eb6fcbf7）全量合入引擎基线！',
    highlights: [
      '帝都救济所（CapitalReliefHouse 前瞻）：规划独立室内场景 CapitalReliefHouse.tscn，配置床铺与药材补给，100 G 救济所管事搬迁与母地图 capital_visual 全文原字节保护通过',
      '职业大典 JLV 升级 AP 成本折线图（eb6fcbf7）全量通过 18 项单元测试并合入引擎基线',
      '米西迪亚·客房旅舍（Mysidia Guest Inn）落点与回城路线验证持续推进中',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与列表通用分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-job-ap-curve-visualization',
    version: 'v2.2.16',
    date: '2026-10-22 10:55',
    title: '职业大典 JLV 升级 AP 成本折线图实装 & 阶梯成长体系可视',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📈',
    tagType: 'success',
    description: '大典职业卷迎来全新矢量图表可视化升级（job_ap_curve_view.gd）！直接在职业详情内绘制 JLV 1~19 升阶每级单阶 AP 成本走势折线图，直观展示低阶快速入门与高阶极意突破的阶梯曲线；Web 职业大典全量同步！',
    highlights: [
      'JLV 升级成本折线图（job_ap_curve_view.gd）：基于 CanvasItem 原生矢量绘制，纵轴动态对齐 0~最大AP，横轴映射当前JLV，点线平滑对齐且自适应高分屏',
      '无侵入安全架构：作为纯只读渲染视图挂载于 JobApGrowth 之上，不捕获鼠标输入或影响阅读导航链路',
      '职业大典（JobsView.vue）同步标注文档与阶梯 AP 曲线特性',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与列表分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' }
    ]
  },
  {
    id: 'up-shop-preview-evasion-alignment',
    version: 'v2.2.15',
    date: '2026-10-22 10:45',
    title: '商店货架装备对比面板正式支持双回避率推演 & 几何布局优化',
    category: 'equipment',
    categoryName: '神兵与装备',
    icon: '🛒',
    tagType: 'success',
    description: '商店货架对比面板（shop_equipment_preview.gd）完成算法与视觉全面升级！窗体布局扩展至 920×700 宽屏，八大维度与物理回避/近战附加独立百分点计算实装；契约免责说明完备，与官网神兵配装模拟器达成 100% 算法一致！',
    highlights: [
      '商店货架装备对比双回避列（shop_equipment_preview.gd）：货架商品对比弹窗正式支持「物理回避」与「近战附加」双分项推演，采用 _evasion_value 与 _percent_number 精确换算百分点差值',
      '窗体几何布局优化：Frame 面板微调至 (180, 190) - (920, 700)，买装按钮与返回商店按键整齐下移，严密杜绝文本与控件裁切溢出',
      '官网配装模拟器（ArmorySimulatorView.vue）算法与引擎商店对比界面达成 100% 格式与数值逻辑对齐',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与列表分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' }
    ]
  },
  {
    id: 'up-left-slot-member-switch-shop-evasion',
    version: 'v2.2.14',
    date: '2026-10-22 10:40',
    title: '队伍装备左手槽位智能对齐 & 商店对比双回避推演与米西迪亚旅店筹划',
    category: 'equipment',
    categoryName: '神兵与装备',
    icon: '🛡️',
    tagType: 'info',
    description: '装备系统迎来多同伴切换时的槽位自适应重构（equipment_page.gd）！换人时左手区域自动按新同伴当前装配映射为盾槽或二刀流副手武器槽；商店装备对比（test_shop_evasion_comparison.gd）全面接入回避率双列推演；米西迪亚客房旅店启动筹备！',
    highlights: [
      '左手槽位智能对齐（equipment_page.gd）：在队伍装备界面切换同伴时，系统自动核验新角色状态，若持有副手武器则切至 offhand_weapon，若持有盾牌或空手则切至 shield，杜绝卸下空槽异常',
      '商店装备面板回避率对比（test_shop_evasion_comparison.gd）：商店货架对比弹窗同步接入物理回避与近战附加双分项百分点推演',
      '米西迪亚·客房旅店（Mysidia Guest Inn）美术与室内安全区架构筹备正式启动',
      'TypeScript 严格模式 0 报错，全站纯 UnoCSS 与列表通用分页稳固运行'
    ],
    relatedLinks: [
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' }
    ]
  },
  {
    id: 'up-job-mastery-peak-preview',
    version: 'v2.2.13',
    date: '2026-10-22 10:35',
    title: '职业大典精通后目录预览机制实装 & 峰值继承推演系统升级',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🔮',
    tagType: 'success',
    description: '大典职业卷（job_mastery_peak_info.gd）正式引入前瞻性「精通后目录预览」功能！针对尚未达成 JLV 20/20 的职业卡片，支持实时预览该单来源一旦精通后可为自由人／模仿士赋予的八维峰值修正，并严格保持与真实接收汇总的隔离！',
    highlights: [
      '未精通前瞻目录预览（job_mastery_peak_info.gd）：即便未练满 JLV 20，亦可直接查阅各职业满级后的全八维（HP/MP/物攻/物防/魔攻/魔防/速度/精神）峰值继承贡献',
      '沙盒隔离防污染机制：预览计算仅在临时深拷贝上进行，真实自由人／模仿士的峰值汇总永远只包含当前已精通的有效来源',
      '职业大典视图（JobsView.vue）全面上线精通后目录预览看板',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与列表分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-knight-shield-recommendation',
    version: 'v2.2.12',
    date: '2026-10-22 10:30',
    title: '骑士兼修继承双重机制明确：持盾格挡与主动守护换位规范上线',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🛡️',
    tagType: 'success',
    description: '大典职业卷（job_inheritance_recommendation.gd）关于骑士（Knight）路线的兼修继承规则迎来权威完善！明确区分了「持盾格挡」与「主动守护换位」双重消费者边界；Web 职业大典与转职指南全量同步更新！',
    highlights: [
      '骑士双重继承规则明确（job_inheritance_recommendation.gd）：持合法盾牌时，有机会挡下敌方单体物理行动首个正伤害命中（每次敌方行动限检一次；不适用于魔法、群体或固定伤害）；主动守护换位仍需手动指定存活同伴',
      '职业详情面板全矩阵同步：职业转职树与兼修指南即时反映骑士持盾格挡与主动援护规则',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与通用分页引擎稳定运行'
    ],
    relatedLinks: [
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-target-side-switch-controls',
    version: 'v2.2.11',
    date: '2026-10-22 10:25',
    title: '战斗敌我目标横向换焦算法升级 & 官网键位中心战斗快捷规范上线',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎯',
    tagType: 'info',
    description: '针对战斗中左右方向键在敌我双方目标之间切换阵营的操作链路迎来重大优化！battle_command_actions.gd 正式引入 _handle_target_side_switch_input 平滑换焦，彻底解决旧目标行按键残留与失焦；官网下载中心全面实装战斗指令快捷操作指南！',
    highlights: [
      '战斗目标横向左右换焦（battle_command_actions.gd）：支持 ← / → 方向键在敌我双方目标行无缝切换，释放旧目标行焦点并精确唤醒新目标行',
      '目标防呆与场景守恒：换场景、取消操作或主动移焦时严格拦截旧按键侵入，保障指令输入确定性',
      '官网下载中心实装【战斗指令与目标选定快捷规范】（←/→ 换边、↑/↓ 寻敌、Enter 锁定）',
      '全站 100% 纯 UnoCSS 架构与列表分页引擎稳定运行，vue-tsc 编译 0 报错'
    ],
    relatedLinks: [
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' },
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' }
    ]
  },
  {
    id: 'up-eight-relics-sign-occlusion',
    version: 'v2.2.10',
    date: '2026-10-22 10:20',
    title: '八大剧情关键遗物典籍收录完毕 & 商业门牌动态半透明透视遮挡实装',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏰',
    tagType: 'info',
    description: '大典第 7 卷关键遗物再度深层拓充，正式补全全部 8 款剧情遗物背景（新增女王信物、双月手稿、八裂口图与皇宫钥匙卡）；城镇探索（regional_shop_sign.gd）实现动态透视遮挡算法，人物穿行门牌后方自动半透明；战斗横向切换目标键盘体验完备！',
    highlights: [
      '八大剧情遗物志全景收录（encyclopedia_relic_background.gd）：增补精灵女王叶纹信物 (105)、双月结界手稿 (108)、八裂口分布图 (109) 与皇宫内廷钥匙卡 (110) 深度风土说明',
      '商业招牌动态遮挡透视（regional_shop_sign.gd update_building_occlusion）：当玩家身形移动至海角镇或宁静村门牌后方时，招牌实时平滑淡化至 0.42 透明度，彻底杜绝角色被门头遮挡',
      '战斗目标横向左右切换键盘连续性校验通过（test_battle_target_side_keyboard.gd）',
      '全站 100% 纯 UnoCSS 架构与列表分页引擎稳定运行中'
    ],
    relatedLinks: [
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-source-reference-items-pagination',
    version: 'v2.2.9',
    date: '2026-10-22 10:15',
    title: '秘宝大典原典考据系统实装 & 全域道具图鉴响应式分页覆盖',
    category: 'equipment',
    categoryName: '神兵与装备',
    icon: '🏛️',
    tagType: 'success',
    description: '大典第 7 卷迎来跨版本原典考据系统（_append_source_references）！为全部 14 款经典剧情遗物与神装赋予权威来源溯源；同时 Web 门户道具、防具与魔法大典（ItemsView.vue）完成响应式分页器与原典考据卡片全量覆盖！',
    highlights: [
      '秘宝原典考据系统（encyclopedia_volume_data.gd）：针对 14 款经典遗物与防具追加「作品：FF1 / 版本：Pixel Remaster」权威出处考据，去伪存真展现单机 JRPG 传承脉络',
      '道具魔法大典响应式分页：全站三大分类（消耗品、防具、魔法）全量引入通用 usePagination 引擎，支持手机端极简分页与动态尺寸调节',
      'TypeScript 严格编译 0 报错，全站纯 UnoCSS 架构与 0 <style scoped> 稳固运行'
    ],
    relatedLinks: [
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' }
    ]
  },
  {
    id: 'up-relics-flute-scale-target-focus',
    version: 'v2.2.8',
    date: '2026-10-22 10:10',
    title: '四大剧情关键遗物典籍齐备 & 战斗目标选择失焦自动恢复实装',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '📜',
    tagType: 'success',
    description: '大典第 7 卷关键遗物再度深层拓充，正式补齐「飞龙之笛 (104)」与「人鱼鳞片信物 (106)」深度物语背景；同时战斗底层目标控制器（battle_command_target.gd）实装 _restore_missing_target_focus 机制，彻底消除弹窗切换时的焦点断裂！',
    highlights: [
      '四大剧情遗物志全景收录（encyclopedia_relic_background.gd）：增补飞龙之笛（治愈幼龙之证）与人鱼鳞片信物（回应陆地流歌之约），与水晶眼、神秘钥匙共同组成四大关键遗物谱系',
      '战斗目标焦点防丢失保护（battle_command_target.gd）：当弹窗、列表隐藏或 Tween 动画造成短暂失焦时，自动侦测并精确唤醒当前选中的敌方/友方目标行按键焦点',
      'Web 数据库全量同步四大剧情遗物词条与背景说明',
      'TypeScript 严格模式全域 0 报错，全站纯 UnoCSS 架构与列表分页平稳运行'
    ],
    relatedLinks: [
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-relic-lore-cure-focus',
    version: 'v2.2.7',
    date: '2026-10-22 10:05',
    title: '剧情关键遗物典籍实装 & 战斗魔法选人键盘焦点顺滑下放',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🔮',
    tagType: 'success',
    description: '大典第 7 卷关键遗物迎来深层史诗背景收录（encyclopedia_relic_background.gd，实装玛托雅之水晶眼与精灵王子神秘钥匙剧情说明）；战斗系统（test_item_dialog_target_keyboard_focus.gd）在通过 ItemDialog 选用治疗等友方魔法后，键盘焦点实现瞬时丝滑移交！',
    highlights: [
      '遗物风土大典（encyclopedia_relic_background.gd）：针对水晶眼（112）与神秘钥匙（114）注入正式剧情背景志，阐述洞穴寻光与破除沉睡魔咒之渊源',
      '魔法教材选人焦点链路（test_item_dialog_target_keyboard_focus.gd）：在 ItemDialog 确认使用治疗魔法（Cure）后，焦点无缝流转至存活友方同伴栏，纯手柄体验再跃升',
      'Web 数据库同步收录「水晶眼」与「神秘钥匙」剧情遗物词条',
      '全站 100% 纯 UnoCSS 架构与响应式分页稳定运行，vue-tsc 保持 0 错误'
    ],
    relatedLinks: [
      { label: '重要道具与魔法大典', path: '/vble/items', icon: '🧪' },
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-shop-signs-riding-hud',
    version: 'v2.2.6',
    date: '2026-10-22 10:00',
    title: '城镇商业门牌系统全面铺设 & 探索 HUD 陆行鸟与黑鸟骑乘按键指引实装',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏛️',
    tagType: 'info',
    description: '城镇沉浸感与探索引导双重突破！商业建筑门头正式挂载独立只读招牌（regional_shop_sign.gd，支持普拉博卡、艾尔芙城与复苏世界的宿屋与药铺标识）；大地图探索 HUD（exploration_controls_reference.gd）同步实装陆行鸟与黑鸟飞行骑乘快捷按键说明！',
    highlights: [
      '城镇商业门头告示牌（regional_shop_sign.gd）：普拉博卡旅舍、艾尔芙林间客栈、复苏世界宿屋与药铺挂载专属 StyleBox 门头牌，金色边框与非物理层无干扰浏览',
      '探索 HUD 骑乘按键集成（exploration_controls_reference.gd）：常态化展示 E 键骑黑鸟/林间下骑、G 键地行骑乘/林间飞行切换指令',
      '官网下载中心键位指南扩充为 6 列矩阵，正式收录鸟类载具专用按键',
      'TypeScript 严格模式全域 0 报错，全站纯 UnoCSS 架构与列表分页稳定运行'
    ],
    relatedLinks: [
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' },
      { label: '城镇场景与商铺大典', path: '/vble/scenes', icon: '🗺️' },
      { label: '神兵配装与双回避模拟', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-evasion-comparison',
    version: 'v2.2.5',
    date: '2026-10-22 09:55',
    title: '装备对比系统重磅升级：物理回避与近战附加双分项推演实装',
    category: 'equipment',
    categoryName: '神兵与装备',
    icon: '🛡️',
    tagType: 'success',
    description: 'Godot 4.3 引擎装备对比（equipment_comparison.gd 与 equipment_page.gd）完成算法革新！正式引入【物理回避】与【近战附加回避】双列独立对比机制，百分点精准换算且零浮点漂移；战斗键盘目标选择（test_battle_attack_keyboard_target.gd）与沙月月影客栈（Moon Inn）双重验证通过！',
    highlights: [
      '装备对比双回避列（equipment_comparison.gd）：支持 physical 物理回避与 melee 近战附加独立投影，两列各自保持比例、互不相加',
      '百分点精度规范（equipment_page.gd）：数值差值严格以百分点（pp）显示，snappedf(0.01) 与 is_zero_approx 杜绝微小尾差虚假箭头',
      '战斗指令键盘寻敌校验（test_battle_attack_keyboard_target.gd）：BattleCommand 键盘 Enter 默认锁定首位敌方实体并单次回车确认',
      '沙月月影客栈（Moon Inn）室内安全区场景与 80G 宿屋服务通过完整生命周期回归测试'
    ],
    relatedLinks: [
      { label: '多角色神兵配装模拟器', path: '/vble/armory', icon: '⚔️' },
      { label: '全域场景与月影客栈', path: '/vble/scenes', icon: '🗺️' },
      { label: '职业转职与属性继承', path: '/vble/jobs', icon: '👑' }
    ]
  },
  {
    id: 'up-keyboard-focus-moon-inn',
    version: 'v2.2.4',
    date: '2026-10-22 09:45',
    title: '手柄与纯键盘交互强化：商店 Tab 焦点追踪、职业弹窗焦点回弹 & 砂之月都·月影客栈前瞻',
    category: 'ui',
    categoryName: '界面与交互',
    icon: '🎮',
    tagType: 'info',
    description: '针对手柄和纯键盘玩家的交互体验迎来重大改进！商店商品与数量选框全面支持 Tab 焦点自动追踪滚动；职业界面取消行动弹出窗时自动回弹选中原职业卡片。同时砂之月都（sand_moon）独立安全区「月影客栈」（Moon Inn）建筑外观草稿与室内 80G 宿屋服务进入联调！',
    highlights: [
      '商店键盘焦点追踪（shop_page.gd）：ScrollContainer 开启 follow_focus，Tab 键浏览商品与数量框时自动平滑滚动可视区，杜绝视窗遮挡',
      '职业详情面板焦点回弹（job_page.gd）：ESC / 取消快捷键关闭 ActionPopup 后，焦点精确恢复至原选中的 JobCell 按钮，键盘导航无缝衔接',
      '砂之月都·月影客栈（Moon Inn 前瞻）：独立室内场景 MoonInn.tscn 结构与 128x128 像素外观素材实装，原户外 80G 月影客栈主人规划迁入室内专属吧台',
      '全站 UnoCSS 纯净架构与全列表响应式分页平稳运行中'
    ],
    relatedLinks: [
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '全域场景与风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '游戏下载与键位设置', path: '/vble/download', icon: '💾' }
    ]
  },
  {
    id: 'up-101-scenes',
    version: 'v2.2.3',
    date: '2026-10-21 22:00',
    title: '全域场景破百达成 (102处) & 屏幕震动系统与四系兼修继承实装',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🚀',
    tagType: 'success',
    description: 'Godot 4.3 引擎迎来重大突破！全域收录场景破百达到 102 处，新增「秘法洞·禁书腔」与「织造暗矿·吊笼间」独立安全参观区；系统设置实装三档「屏幕震动反馈」；大典职业详情正式上线全系四路兼修推荐（忍者/骑士/武僧/猎人）！',
    highlights: [
      '秘法洞·禁书腔（mysidia_cave_3）：全域第 102 处场景，卷轴库东北深入，铺设虚无之石与虚空晶簇',
      '织造暗矿·吊笼间（factory_mine）：全域第 101 处场景，配置绞盘机与矿石货柜，连接矿脉岔西翼',
      '系统设置新增【屏幕震动反馈】（关闭/弱/强 三档切换，0.24s 平滑震幅且命令与状态栏保持稳定）',
      '商店单件买装原子事务（shop_equipment_transaction.gd）：支持在商品对比弹窗直接一键选人购买并穿戴',
      '大典职业兼修推荐（JobRecommendation）：全面实装忍者/骑士/武僧/猎人四大合法精通路线',
      'Web 客户端 OFFICIAL_GEOGRAPHY_NOTES 典籍规模正式达到 101 篇',
      'Web 前端已全面完成纯 UnoCSS 架构重构，全量移除 <style scoped>'
    ],
    relatedLinks: [
      { label: '查看全域 101 处场景风土', path: '/vble/scenes', icon: '🗺️' },
      { label: '职业转职树', path: '/vble/jobs', icon: '👑' },
      { label: '神装配装模拟器', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-69-notes',
    version: 'v2.2.2',
    date: '2026-10-21 21:00',
    title: '官方核心风土志增补至 69 篇！全域权威版图完备',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🗺️',
    tagType: 'success',
    description: '根据 Godot 引擎最新 test_starting_geography_notes.gd 与 story_map_catalog.gd 规范，六十九处真实核心区域风土说明全额竣工！本批实装裂口联合研究帐篷、沙月旧军火藏室、沙月贫民区石路、帝国飞空艇甲板、飞空艇医务船舱以及始源神殿石质正殿。',
    highlights: [
      '织造暗矿·矿脉岔（factory_mine_2）：全域第 99 处场景，T形横廊连通西矿引擎与东晶石矿脉',
      '裂口联合研究帐篷：学者联队与助手分析桌全景空间',
      '砂之月都旧军火藏室与贫民区石路：地下黑市走廊与剧场通路',
      '帝国飞空艇甲板与医务补给船舱：动力引擎、甲板跳板与随舰医务舱',
      '永曜飞空艇（Harmonia Airship）1280x960 实机甲板布景与督战官NPC渲染支持',
      '始源神殿石质正殿：中央石路、横向通道、祭司与守石侍童守卫大典',
      'Web OFFICIAL_GEOGRAPHY_NOTES 典籍规模正式达到 69 篇'
    ],
    relatedLinks: [
      { label: '查看全域 69 篇风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '单机资讯与档案中心', path: '/vble/news', icon: '📢' }
    ]
  },
  {
    id: 'up-63-notes',
    version: 'v2.2.1',
    date: '2026-10-21 20:55',
    title: '官方核心风土志增补至 63 篇 & 复苏世界归乡药铺实装',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '✨',
    tagType: 'success',
    description: 'Godot 底层 story_map_catalog.gd 最新增补 6 篇区域风土志：米西迪亚卷轴库、白魔讲堂、黑魔回廊、艾尔芙黑白双树屋与黄昏避难宿舍！同时在复苏世界新增「归乡药铺」侧室室内场景与归乡药师居民。',
    highlights: [
      '米西迪亚秘法洞卷轴库、白魔讲堂（大导师白眉）与黑魔回廊（黑袍大魔道士）全貌录入',
      '艾尔芙精灵之里西侧白魔树屋与东侧黑魔树屋入驻学者教材商铺',
      '黄昏界避难宿舍收录管理员与避难者常驻互动',
      '复苏世界·归乡药铺（RestoredApothecary）侧室与归乡药师就绪',
      'Web 数据库 OFFICIAL_GEOGRAPHY_NOTES 全量扩展至 63 篇官方权威风土志'
    ],
    relatedLinks: [
      { label: '查看全域 63 篇风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '单机资讯与档案中心', path: '/vble/news', icon: '📢' }
    ]
  },
  {
    id: 'up-57-notes',
    version: 'v2.2.0',
    date: '2026-10-21 20:30',
    title: '官方全域核心风土志扩充至 57 篇全景收录',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '📜',
    tagType: 'success',
    description: '官方风土志体系（StoryMapCatalog.GEOGRAPHY_NOTES）持续深化，正式新增高风塔三层风道、未完工战舰龙骨舱、古王陵下宫与藏室、飞龙巢内巢、世界树树根空腔、人鱼湾潮沟、魔道核、秘法洞阶与烬堡地窖共 12 篇核心区域风土说明，总篇数达到 57 篇。',
    highlights: [
      '高风塔门厅、中层风道与顶层巢台：完整记载飞龙蛋窝与高空天险气流分布',
      '龙骨舱与皇家藏室：详细呈现战舰重工机械环境与王陵地下石棺厅空间',
      '世界树根系与人鱼潮沟：深入古木粗根核心与粉蓝发光珊瑚礁深海通道',
      'Web 前端 scenesConfig.ts 核心名录已完成 100% 词条与拓扑对齐'
    ],
    relatedLinks: [
      { label: '场景城镇与风土志', path: '/vble/scenes', icon: '🗺️' },
      { label: '秘境地城拓扑', path: '/vble/dungeons', icon: '🏰' }
    ]
  },
  {
    id: 'up-inn-buildings',
    version: 'v2.2.0',
    date: '2026-10-21 20:15',
    title: '普拉博卡与艾尔芙独立旅店建筑实装',
    category: 'npc',
    categoryName: 'NPC与室内',
    icon: '🏨',
    tagType: 'info',
    description: '城镇场景进一步丰富，滨海港口镇普拉博卡与精灵之里·艾尔芙城各自独立实装了专用旅舍建筑场景（PravokaInn.tscn 与 ElfheimInn.tscn），内室常驻掌柜与对应服务。',
    highlights: [
      '普拉博卡·港口旅店（50G）：掌柜 PravokaInnkeeper 负责水手与冒险者体力魔力完全休整',
      '艾尔芙·林间宿屋（40G）：掌柜 ElfInnkeeper 提供绿意安息，恢复全员异常状态与生命',
      '港口居民网络：造船船坞大师讲解暗礁航行须知，逃亡市民暂避港区旅店',
      '精灵城花间舞者与精灵草药商：花间漫步忘忧，提供野外常用战备药材'
    ],
    relatedLinks: [
      { label: '城镇场景与商铺', path: '/vble/scenes', icon: '🗺️' }
    ]
  },
  {
    id: 'up-sealed-weapons',
    version: 'v2.2.0',
    date: '2026-10-21 19:50',
    title: '太古封印十一神兵与彩尾神装只读对比体系落定',
    category: 'equipment',
    categoryName: '神装与数值',
    icon: '🗡️',
    tagType: 'warning',
    description: '装备对比与数值推算管线（equipment_stats_resolver.gd）全面扩展，正式实装太古封印十一神兵（2100~2110）与彩尾七神兵（2113~2119）的只读面板对比与双手互斥严格计算。',
    highlights: [
      '太古封印神兵：王者之剑(+115)、名刀正宗(+106)、佐助之刀(+99/速度+6)、封印圣枪(+109)等全额平加推算',
      '与一之弓与彩尾自动重弩：严密遵守双手持握规则，佩戴时强制互斥任何盾牌',
      '解耦实机装备与候选对比：戴/卸神兵时仅在内存副本中重算，严禁产生临时写入真实队伍副作用',
      'Web 数据库完整录入封印武器与彩尾专属特性，支持一键检索与查看'
    ],
    relatedLinks: [
      { label: '神兵矩阵数据库', path: '/vble/equipment', icon: '🗡️' },
      { label: '配装模拟器', path: '/vble/armory', icon: '⚔️' }
    ]
  },
  {
    id: 'up-personal-relics',
    version: 'v2.1.8',
    date: '2026-10-21 19:15',
    title: '五大核心主角专属限定神器与二刀流遗物实装',
    category: 'equipment',
    categoryName: '神装与数值',
    icon: '👑',
    tagType: 'warning',
    description: '确立五位核心主角（纳哈特、塞拉、埃癸斯、格雷夫、索尔）的专属记忆试炼神装，以及丝带（Ribbon）与源氏之护手（Genji Glove）的二刀流特殊效果判定。',
    highlights: [
      '纳哈特·终焉诸神之黄昏(+120)：暗技增幅40%，普攻回蓝',
      '塞拉·圣洁涅槃(+50/魔攻+30/精神+10)：治疗半费，濒死25%自动复活',
      '埃癸斯·神圣神盾(物防+40/魔防+20)：免物理暴击，单场一次舍身替队友承伤',
      '格雷夫·龙王破邪枪(+118)：跳跃技能即时着地；索尔·极光创世剑(+120)：依HP正相关增伤',
      '源氏护手：激活副手武器普攻（二刀流）；丝带：全异常绝对免疫'
    ],
    relatedLinks: [
      { label: '英雄图鉴与专属神装', path: '/vble/characters', icon: '👥' },
      { label: '神兵矩阵', path: '/vble/equipment', icon: '🗡️' }
    ]
  },
  {
    id: 'up-menu-fades',
    version: 'v2.1.5',
    date: '2026-10-21 18:40',
    title: '菜单系统 0.16s 跨场渐隐动效全域贯通',
    category: 'ui',
    categoryName: '交互与动效',
    icon: '✨',
    tagType: 'info',
    description: '通过 menu_scene_fade.gd 与 App.vue，为队伍菜单、角色选择、状态、职业、技能、装备、道具、魔法、存档以及任务日志页构建了统一的 0.16s 优雅渐隐过渡。',
    highlights: [
      '0.16s ease-out 渐隐平滑曲线，初始透明度 0.35，彻底杜绝换场闪白与卡顿',
      '焦点与输入无阻塞：业务逻辑即刻就绪，键盘导航与视口滚动位置完全保全',
      '技能升级确认弹窗：在弹出升级确认框时自动锁定背景键盘输入，防止误触穿透',
      'Web 门户端与游戏引擎保持毫秒级过渡一致性'
    ],
    relatedLinks: [
      { label: '交互设计规范', path: '/vble/docs', icon: '📜' }
    ]
  },
  {
    id: 'up-mysidia-halls',
    version: 'v2.1.0',
    date: '2026-10-21 18:00',
    title: '米西迪亚双大导师独立讲堂与艾尔芙魔法树屋',
    category: 'maps',
    categoryName: '地貌与风土',
    icon: '🏛️',
    tagType: 'success',
    description: '学术圣地米西迪亚与艾尔芙城魔法讲堂深度扩展，全域探索场景达到 97 处。',
    highlights: [
      '米西迪亚·白魔讲堂与黑魔回廊：大导师白眉与黑袍大魔道士正式迁入专属课室授业',
      '共享教材开放：大回复、完全复活（Arise）、神圣术（Holy）、大暴雪与核爆禁咒（Flare）',
      '艾尔芙双树屋：白魔法树屋与黑魔法树屋向冒险者提供进阶法术教材',
      '晨辉王宫侧殿·抄录室：皇家图书编纂官老张常驻整理千年前古泥板历史'
    ],
    relatedLinks: [
      { label: '场景城镇名录', path: '/vble/scenes', icon: '🗺️' }
    ]
  }
]

const filteredUpdates = computed(() => {
  if (activeCategory.value === 'all') return updateList
  return updateList.filter(item => item.category === activeCategory.value)
})

const getCategoryCount = (key: string) => {
  if (key === 'all') return updateList.length
  return updateList.filter(item => item.category === key).length
}

const { width: windowWidth } = useWindowSize()
const isMobile = computed(() => windowWidth.value < 640)

const {
  currentPage,
  pageSize,
  paginatedList: paginatedUpdates,
  resetPage,
  handlePageChange,
  handlePageSizeChange
} = usePagination(filteredUpdates, { pageSize: 4, scrollTarget: '.updates-view' })

const handleCategoryChange = (key: string) => {
  activeCategory.value = key
  resetPage()
}
</script>
