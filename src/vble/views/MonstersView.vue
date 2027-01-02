<template>
  <div class="monsters-page p-3 sm:p-5 max-w-7xl mx-auto space-y-6">
    <!-- 头部横幅 -->
    <div class="text-center">
      <n-tag type="warning" size="small" round class="hero-version-tag mb-2">VBLE Bestiary, B0001-B0650 Cross-World Index &amp; VOL.22 Amazon Ecology Studio v2.2.370</n-tag>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-glow-amber mb-2">👾 全域魔物大图鉴、B0001-B0650 跨界 {{ bestiary14Chapters.length }} 章总目与世界首领狂暴破限工坊</h1>
      <p class="text-gray-400 max-w-3xl mx-auto text-xs sm:text-sm mb-2">
        门户目录收录 {{ normalCount }} 种原野常规怪、{{ bossCount }} 种剧情守关首领、{{ coliseumCount }} 种斗技场霸主，并全量对齐《VOL.17/27》{{ bestiary14Chapters.length }} 章 B0001~B0650 跨界魔物总目索引
      </p>
      <div class="flex justify-center flex-wrap gap-2">
        <n-button size="tiny" type="info" @click="scrollToCrossWorldIndexStudio">
          🐉 B0001-B0650 跨界{{ bestiary14Chapters.length }}章总目沙盘
        </n-button>
        <n-button size="tiny" type="success" @click="scrollToVol22AmazonStudio">
          🌴 VOL.22 亚马逊{{ vol22AmazonCreatures.length }}生物与库鲁皮拉戒律工坊
        </n-button>
        <n-button size="tiny" type="success" secondary @click="scrollToWeaknessDropStudio">
          🎯 前往弱点雷达与稀有掉落工坊
        </n-button>
        <n-button size="tiny" type="primary" secondary @click="scrollToAbyssMutationStudio">
          👾 前往深渊变异与狂暴破限工坊
        </n-button>
        <n-button size="tiny" type="error" secondary @click="scrollToGeneStudio">
          🧬 前往魔物抗性图谱与基因工坊
        </n-button>
        <n-button size="tiny" type="warning" secondary @click="scrollToEcologyStudio">
          🌿 前往生态演化与基因突变工坊
        </n-button>
        <router-link custom to="/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC" v-slot="{ href, navigate, isExactActive }">
          <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="info" secondary class="vble-nav-link">
            📖 研读跨界魔物大典 (VOL.27)
          </n-button>
        </router-link>
      </div>
      <!-- 键盘交互功能说明（按Godot实现报告）-->
      <div class="mt-3 p-3 rounded-lg bg-slate-900/60 border border-slate-700/50 text-xs text-gray-300 max-w-4xl mx-auto">
        <div class="font-bold text-amber-300 mb-1.5 flex items-center gap-1.5">
          <span>⌨️</span> Godot功能更新（据开发通知）
        </div>
        <div class="space-y-1.5 leading-relaxed">
          <router-link
            v-for="notice in monstersGodotNotices"
            :key="notice.id"
            :to="'/vble/godot-notices/' + notice.id"
            class="godot-notice-link block rounded-md px-1 py-0.5 -mx-1 transition-colors hover:bg-slate-800/60 focus:outline-none focus-visible:ring-2 focus-visible:ring-amber-400/80"
          >
            • <strong :class="notice.titleClass">{{ notice.title }}</strong>：{{ notice.summary }}
            <span class="monster-notice-detail text-amber-400/80 text-[10px] ml-1">详情 →</span>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 🐉 B0001~B0650 跨界魔物主题章总目索引与跨卷映射沙盘 -->
    <div id="cross-world-index-studio" class="bg-gradient-to-br from-[#0e1726]/95 via-[#131d33]/95 to-[#0b1120]/95 border border-cyan-500/40 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-cyan-500/20 pb-3">
        <div class="flex items-center gap-2.5">
          <span class="text-2xl">🐉</span>
          <div>
            <div class="flex flex-wrap items-center gap-2">
              <h2 class="text-base sm:text-lg font-extrabold text-cyan-300">
                B0001~B0650 跨界魔物 {{ bestiary14Chapters.length }} 主题章总目索引与跨卷映射沙盘
              </h2>
              <n-tag size="tiny" type="info" round>VOL.17 / VOL.27 附录D对齐</n-tag>
            </div>
            <p class="text-xs text-gray-400 mt-0.5">
              精确检索 {{ bestiary14Chapters.length }} 大主题章与跨界魔物/首领编号区间（B0001~B0650），支持一键定位编号所属章节及《VOL.03 / 10 / 19 / 21 / 22》跨卷映射契约
            </p>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-input
            v-model:value="bestiaryChapterFilter"
            :input-props="{ id: 'monsters-bestiary-chapter-filter', name: 'monsters-bestiary-chapter-filter', 'aria-label': '筛选怪物图鉴编号、名称或卷次' }"
            placeholder="输入 B0029 / 刑天 / 亚马逊 / VOL.22..."
            size="small"
            clearable
            class="w-full sm:w-60"
          >
            <template #prefix><span>🔍</span></template>
          </n-input>
          <router-link custom to="/vble/docs/17_CROSS_WORLD_BOSSES" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="warning" secondary class="vble-nav-link">VOL.17 跨界生态</n-button>
          </router-link>
          <router-link custom to="/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="primary" secondary class="vble-nav-link">VOL.27 全景大典</n-button>
          </router-link>
        </div>
      </div>

      <div v-if="bestiaryChapterFilter.trim()" class="flex flex-wrap items-center gap-2 text-xs text-gray-300">
        <span role="status" aria-live="polite">当前显示 {{ filteredBestiaryChapters.length }} / {{ bestiary14Chapters.length }} 个主题章节</span>
        <button v-if="filteredBestiaryChapters.length > 0" type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="clearBestiaryChapterFilter">清除章节筛选</button>
      </div>

      <!-- 主题章网格卡片 -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        <div
          v-for="ch in filteredBestiaryChapters"
          :key="ch.chapter"
          class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-cyan-500/50 transition-all flex flex-col justify-between gap-2.5"
        >
          <div class="space-y-1.5">
            <div class="flex items-center justify-between gap-2">
              <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30">
                CH.{{ ch.chapter }} · {{ ch.range }}
              </span>
              <span class="text-[11px] font-mono text-amber-300 font-bold">{{ ch.count }} 条目</span>
            </div>
            <div class="text-sm font-bold text-white">{{ ch.title }}</div>
            <p class="text-xs text-slate-300 leading-relaxed">{{ ch.highlights }}</p>
          </div>
          <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between gap-2">
            <span class="text-[10px] font-mono text-emerald-300 min-w-0 break-words" :title="ch.crossVolumeTag">{{ ch.crossVolumeTag }}</span>
            <router-link custom :to="ch.docPath" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="info" secondary class="vble-nav-link">{{ ch.docLabel }} →</n-button>
            </router-link>
          </div>
        </div>
      </div>
      <div v-if="filteredBestiaryChapters.length === 0" role="status" class="flex flex-wrap items-center gap-2 text-xs text-gray-400 p-4 rounded-xl border border-slate-700">
        <span class="break-words">没有匹配的图鉴主题章节。</span>
        <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="clearBestiaryChapterFilter">清除章节筛选</button>
      </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol17-front-matter-original>
      <div class="font-bold text-cyan-300 text-sm">📖 VOL.17 文首说明、目录与收录规模、附录 B 易混淆说明与附录 C 记录格式（原文照录）</div>
      <div class="text-gray-400 font-mono text-[11px]"><strong class="text-gray-100">扩展版 v1.0｜整理日期：2026-10-05｜单文件 Markdown</strong></div>
      <div class="text-gray-300"><strong class="text-gray-100">剧透提醒：</strong> 本文包含《最终幻想4》《月之归还》《最终幻想维度》及其他作品的最终 Boss、真实身份与部分结局信息。</div>
      <div class="text-gray-300">这份图鉴把“Boss”按你的使用习惯扩大为：<strong class="text-gray-100">史前巨兽、现实猛兽、神兽凶兽、妖魔鬼怪、冥界人物、神话诸神、历史强人，以及游戏、动漫、电影中的强敌和宇宙存在。</strong> 蚩尤、地狱、月球和《月之归还》均有专门覆盖，不再只列恐龙和几种游戏怪物。</div>
      <div class="text-gray-300"><strong class="text-gray-100">全篇 650 条编目记录，分为 14 个主题章、40 个分组。</strong> 记录中既有单一角色，也有物种／族群、角色的不同形态与不同作品版本；因此不是“650 种真实生物”，也不是“全人类文化所有怪物”的穷尽名单。本文是扩展检索图鉴，不是跨作品战斗力排行榜。</div>
      <div class="font-bold text-cyan-200 text-[11px]">阅读时的三个区分</div>
      <div tabindex="0" role="region" aria-label="数据表格：区分、在本文里怎么处理" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">区分</th><th scope="col" class="py-1 pr-2">在本文里怎么处理</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">真实动物与虚构怪物</td><td class="py-1 pr-2">史前、现生动物按生物与地质时代描述；神话与作品角色明确写出来源。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">历史人物与神话人物</td><td class="py-1 pr-2">秦始皇、项羽、吕布等归历史人物；蚩尤、刑天等按传说／神话处理，不能把超自然故事直接当史实。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">强大存在与邪恶敌人</td><td class="py-1 pr-2">神祇、守护者、友方幻兽也收录，但标明非反派或非 Boss；“强大”不等于“邪恶”。</td></tr>
        </tbody>
      </table></div>
      <div class="font-bold text-cyan-200 text-[11px]">快速找到你特别要求的内容</div>
      <div class="text-gray-300">[蚩尤与中国上古神话] · [中国地狱与十殿阎王] · [世界地狱与恶魔] · [中国历史／世界历史] · [FF4、月之归还与月球] · [宇宙怪物]</div>
      <div class="text-gray-300">每条记录提供 <strong class="text-gray-100">编号、名称、来源／时代、身份类型、识别说明、资料入口</strong>。中文译名不统一的角色，尽量附上英文名。编号只用于查找，不代表强弱排名。</div>
      <div class="font-bold text-cyan-200 text-[11px]">目录与收录规模</div>
      <div tabindex="0" role="region" aria-label="数据表格：章节、内容、编目记录数" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">章节</th><th scope="col" class="py-1 pr-2">内容</th><th scope="col" class="py-1 pr-2">编目记录数</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">01</td><td class="py-1 pr-2">[真实地球：从早期动物到史前巨兽]</td><td class="py-1 pr-2">82</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">02</td><td class="py-1 pr-2">[今天仍存在的猛兽、巨兽与深海动物]</td><td class="py-1 pr-2">30</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">03</td><td class="py-1 pr-2">[中国上古神话：蚩尤、刑天与创世诸神]</td><td class="py-1 pr-2">27</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">04</td><td class="py-1 pr-2">[山海经异兽、四凶与传统神兽]</td><td class="py-1 pr-2">45</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">05</td><td class="py-1 pr-2">[中国古典神魔文学：西游记与封神演义]</td><td class="py-1 pr-2">57</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">06</td><td class="py-1 pr-2">[中国地狱、冥府、鬼神与僵尸传说]</td><td class="py-1 pr-2">31</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">07</td><td class="py-1 pr-2">[世界神话：希腊、北欧、埃及、两河、印度、日本等]</td><td class="py-1 pr-2">89</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">08</td><td class="py-1 pr-2">[世界地狱、冥界、恶魔与历史恶魔学]</td><td class="py-1 pr-2">48</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">09</td><td class="py-1 pr-2">[中国历史、世界历史与传奇人物原型]</td><td class="py-1 pr-2">26</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">10</td><td class="py-1 pr-2">[月球专章：神话月宫、FF4与月之归还]</td><td class="py-1 pr-2">39</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">11</td><td class="py-1 pr-2">[最终幻想：经典Boss、怪物与召唤兽]</td><td class="py-1 pr-2">47</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">12</td><td class="py-1 pr-2">[其他游戏：怪物猎人、魂系、地狱与沙盒]</td><td class="py-1 pr-2">48</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">13</td><td class="py-1 pr-2">[动漫：尾兽、鬼、咒灵、使徒与宇宙强敌]</td><td class="py-1 pr-2">45</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">14</td><td class="py-1 pr-2">[宇宙、电影、特摄与恐怖奇幻文学]</td><td class="py-1 pr-2">36</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录</td><td class="py-1 pr-2">[主题回查] · [易混淆说明] · [扩充格式] · [资料来源]</td><td class="py-1 pr-2">—</td></tr>
        </tbody>
      </table></div>
      <div class="font-bold text-cyan-200 text-[11px]">附录B：最容易弄混的地方</div>
      <div tabindex="0" role="region" aria-label="数据表格：容易混淆、应当分开" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">容易混淆</th><th scope="col" class="py-1 pr-2">应当分开</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">蚩尤 = 一个已考古证实的多臂怪物</td><td class="py-1 pr-2">古籍传说、祖先／神灵观念、后世游戏造型三层不同。[CHI]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">秦始皇 = 不死尸皇</td><td class="py-1 pr-2">历史皇帝与作品虚构身份不同。[SHIJI]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">沧龙、翼龙、异齿龙都是恐龙</td><td class="py-1 pr-2">它们分别属于不同生物支系；带“龙”字不等于恐龙。[PALEO] [DIMET]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">巨齿鲨还在深海</td><td class="py-1 pr-2">没有可靠证据支持其今天仍存活。[MEG]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">冥界之王都是邪恶魔王</td><td class="py-1 pr-2">哈迪斯、阎罗等涉及不同传统中的亡者管理与审判观念。[GRHELL] [TEN2]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">路西法、撒旦、哈迪斯属于同一地狱编制</td><td class="py-1 pr-2">分属不同文本解释、神话和文学传统。[DEMON] [GRHELL]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">所有Maenad都是同一个人或永远邪恶</td><td class="py-1 pr-2">续作呈现不止一个个体，并有不同角色走向。[FF4CHAR]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">FF4月球 = 月之归还真月 = 现实月球</td><td class="py-1 pr-2">三者的语境、地点性质不同。[FF4CHAR] [MOON]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">月球主题的Boss一定在现实月球出生</td><td class="py-1 pr-2">必须看作品明示；名称与出生地不是一回事。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">利维坦、提亚马特、莉莉丝跨作品都是一个角色</td><td class="py-1 pr-2">神话原型、后世改编、独立世界观应分别编目。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">神兽、幻兽、神祇都应列为反派</td><td class="py-1 pr-2">图鉴收录的是强大或有代表性的存在，不是敌人黑名单。</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">多个作品里的“最终Boss”可以直接排出客观第一</td><td class="py-1 pr-2">世界规则与叙事标准不同；没有本文能够据此证明的统一数值尺度。</td></tr>
        </tbody>
      </table></div>
      <div class="font-bold text-cyan-200 text-[11px]">附录C：继续扩充时采用的记录格式</div>
      <div class="text-gray-300">这是资料组织建议，不是声称所有作品都有这些系统。</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">编号：Bxxxx
名称：中文名 + 原文／英文名
性质：真实动物 / 历史人物 / 神话宗教 / 文学 / 游戏 / 动漫 / 影视
来源：具体作品、文化传统或地质时代
粒度：个体 / 物种或种族 / 群体组合 / 角色形态
身份：普通生物 / 强敌 / Boss / 最终Boss / 神祇 / 友方 / 守护者
地点：现实地点或作品内地点；不猜测出生地
特征：外观、核心能力或剧情功能，注明作品版本
证据：原作、古籍、科学机构、博物馆、官方图鉴或可靠资料
差异：译名、版本、时间线、同名不同实体</pre>
      <div class="text-gray-300">本版以“名称、身份、来源、识别特征”为主。<strong class="text-gray-100">没有填写所有条目的掉落、技能数值、血量、地图坐标、剧情全文或每个物种的精确尺寸。</strong> 用于创作时，原作角色与名称的权利归属也需要另外考虑；本图鉴不是对商业使用的授权。</div>
      <div class="text-[10px] text-gray-500">按 VOL.17 文首、目录与收录规模、附录 B、附录 C 原文照录；文内锚点链接只保留文字。本页不据此新增 650 条图鉴卡片。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol17-appendix-a-original>
      <div class="font-bold text-teal-300 text-sm">🗂️ VOL.17 附录A：按怪物主题快速回查（原文照录）</div>
      <div class="text-gray-300">下表只是对正文的索引，不额外增加条目，也不把同题材的对象视为同一物种。</div>
      <div tabindex="0" role="region" aria-label="数据表格：想找的方向、本文中的例子、主要章节" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">想找的方向</th><th scope="col" class="py-1 pr-2">本文中的例子</th><th scope="col" class="py-1 pr-2">主要章节</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">蛮荒战争、巨人、人形战神</td><td class="py-1 pr-2">蚩尤、刑天、夸父、安泰俄斯、尤弥尔</td><td class="py-1 pr-2">[中国上古]、[世界神话]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">中国凶兽与异兽</td><td class="py-1 pr-2">饕餮、穷奇、梼杌、混沌、相柳、九婴</td><td class="py-1 pr-2">[山海经]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">冥府官员与鬼神</td><td class="py-1 pr-2">十殿阎王、黑白无常、牛头马面、孟婆、钟馗</td><td class="py-1 pr-2">[中国地狱]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">地狱魔王与恶魔学</td><td class="py-1 pr-2">撒旦、阿斯摩太、派蒙、瓦拉克、迪亚波罗</td><td class="py-1 pr-2">[世界地狱]、[游戏]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">龙与多头怪物</td><td class="py-1 pr-2">应龙、许德拉、八岐大蛇、提亚马特、基多拉</td><td class="py-1 pr-2">[中国上古]、[世界神话]、[FF]、[电影]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">史前海洋巨兽</td><td class="py-1 pr-2">邓氏鱼、沧龙、巨齿鲨、古鲸</td><td class="py-1 pr-2">[史前地球]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">巨虫、触手与变形生命</td><td class="py-1 pr-2">节胸、蜈蚣长老、大王乌贼、毛尔波尔、修格斯</td><td class="py-1 pr-2">[史前]、[现生]、[FF]、[动漫]、[宇宙]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">月宫、月球、真月</td><td class="py-1 pr-2">玉兔、泽罗姆斯、造物主、Maenad、月兽、血月</td><td class="py-1 pr-2">[月球专章]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">宇宙与行星尺度</td><td class="py-1 pr-2">造物主、同胞月、太空哥斯拉、行星吞噬者</td><td class="py-1 pr-2">[月球专章]、[宇宙]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">机械、改造与人造生命</td><td class="py-1 pr-2">欧米茄、机械哥斯拉、金古桥、赛博恶魔、沙鲁</td><td class="py-1 pr-2">[FF]、[游戏]、[动漫]、[电影]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">亡灵、吸血鬼与尸体异变</td><td class="py-1 pr-2">僵尸、德古拉、巫妖王、尸变体</td><td class="py-1 pr-2">[鬼怪]、[游戏]、[科幻文学]</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">历史关卡或战争题材</td><td class="py-1 pr-2">秦始皇、项羽、吕布、亚历山大、阿提拉、织田信长</td><td class="py-1 pr-2">[历史人物]</td></tr>
        </tbody>
      </table></div>
      <div class="text-[10px] text-gray-500">按 VOL.17 附录 A 原文照录；章节链接只保留文字。只是正文索引，不额外增加条目，也不新增 650 条图鉴卡片。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol17-sources-original>
      <div class="flex flex-wrap items-center justify-between gap-2">
        <div class="font-bold text-amber-300 text-sm">📚 VOL.17 资料来源与延伸检索（{{ vol17Sources.length }} 条，原文照录）</div>
        <n-input :input-props="{ id: 'monsters-vol17-source-filter', name: 'monsters-vol17-source-filter', 'aria-label': '筛选 VOL.17 资料来源' }" v-model:value="vol17SourceFilter" placeholder="筛选资料：NASA / 博物馆 / FF4 / 月球..." size="small" clearable class="w-full sm:w-64">
          <template #prefix><span>🔍</span></template>
        </n-input>
      </div>
      <div class="text-gray-300">优先参考科学机构、博物馆、古籍与文学原文；游戏和动漫补充官方发行介绍、作品资料及玩家维护索引。<strong class="text-gray-100">资料栏包含直接条目和主题目录两种入口：目录用于继续查找，不表示目录页逐句记载了正文全部细节。</strong> 对“现实是否存在”“古籍与史实的区别”“月球、真月和角色身份”等易混淆问题已附专门说明。网页可能改版或限制访问；玩家资料、不同译本与具体游戏版本仍应相互核对。</div>
      <div class="text-gray-300">所有条目均为概括式介绍，不摘录长段原作。以下链接为文档内可点击的出处／检索入口。</div>
      <div class="flex flex-wrap items-center gap-2 text-[11px] text-gray-400"><span role="status" aria-live="polite">当前显示 {{ filteredVol17Sources.length }} / {{ vol17Sources.length }} 条</span><button v-if="vol17SourceFilter.trim() && filteredVol17Sources.length > 0" type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="clearVol17SourceFilter">清除资料筛选</button></div>
      <div tabindex="0" role="region" aria-label="VOL.17 资料来源列表" class="grid grid-cols-1 md:grid-cols-2 gap-2 max-h-[520px] overflow-y-auto pr-1">
        <div v-for="s in filteredVol17Sources" :key="s.title" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5">
          <div class="font-bold text-gray-100">{{ s.title }}</div>
          <div class="text-gray-300"><strong class="text-amber-200">类型：</strong>{{ s.type }}</div>
          <a :href="s.url" target="_blank" rel="noopener noreferrer" class="text-amber-300 underline break-all">打开资料</a>
        </div>
      </div>
      <div v-if="filteredVol17Sources.length === 0" class="flex flex-wrap items-center gap-2 text-gray-400" role="status"><span>没有匹配的资料来源。</span><button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="clearVol17SourceFilter">清除资料筛选</button></div>
      <div class="text-[10px] text-gray-500">按 VOL.17「资料来源与延伸检索」原文照录 99 条资料的标题、类型说明与链接；链接为文档原有外部出处，本页不核验其可访问性，也不新增 650 条图鉴卡片。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol17-chapter-intros-original>
      <div class="font-bold text-cyan-300 text-sm">🧭 VOL.17 十四主题章导读与分组标题（原文照录，点击展开）</div>
      <div class="space-y-2">
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" open data-vol17-chapter-intro="01">
          <summary class="cursor-pointer font-bold text-cyan-200">01｜真实地球：从早期动物到史前巨兽</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 82 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">从“地球出生”开始，而不是从恐龙开始</div>
            <div class="text-gray-300 leading-relaxed">地球约形成于 <strong class="text-gray-100">45 亿年前</strong>，但地球刚形成时并没有已知的大型动物。生命史的早期与现代的巨兽想象相距甚远；本文的具名动物表从早期大型／多细胞动物记录进入，而不是虚构一批“地球诞生时的魔兽”。[EARTH] [PALEO]</div>
            <div tabindex="0" role="region" aria-label="数据表格：时间段（约数）、在这份图鉴中的位置" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">时间段（约数）</th><th scope="col" class="py-1 pr-2">在这份图鉴中的位置</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">地球形成至早期生命时代</td><td class="py-1 pr-2">背景阶段，不列没有科学证据的巨型怪兽。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">埃迪卡拉纪与寒武纪</td><td class="py-1 pr-2">早期动物、奇虾、怪诞虫等。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">奥陶纪至二叠纪</td><td class="py-1 pr-2">古海洋生物、大型节肢动物、早期陆地合弓类。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">三叠纪、侏罗纪、白垩纪</td><td class="py-1 pr-2">恐龙，以及同时期但不属于恐龙的海生爬行动物、翼龙等。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">约6600万年前之后</td><td class="py-1 pr-2">非鸟类恐龙灭绝后的巨蛇、巨鲨、古鲸与大型哺乳动物。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">今天</td><td class="py-1 pr-2">另见第2章的现生动物。</td></tr>
              </tbody>
            </table></div>
            <div class="text-gray-300 leading-relaxed">时间框架参见自然历史博物馆与史密森学会资料入口；表中某属的年代不表示它贯穿整个地质时期。[DINO] [PALEO]</div>
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章有意不填写“史上最强”“绝对第一”“确定体长几十米”等未经充分支持的数值。</strong> 化石复原、体型估计、生活方式可能修订；例如巨齿鲨的尺寸估计并非一个永远不变的精确值。[MEG]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">1.1 恐龙以前：早期海洋、巨型节肢动物与合弓类</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">1.2 恐龙时代：陆地恐龙</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">1.3 同期海洋与天空：它们不是恐龙</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">1.4 恐龙大灭绝以后：巨蛇、古鲸与冰河时代</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="02">
          <summary class="cursor-pointer font-bold text-cyan-200">02｜今天仍存在的猛兽、巨兽与深海动物</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 30 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">现代动物不是为了与人作战而存在。这里按外形、体型和自然能力收录；大象、蓝鲸等并非肉食怪兽。<strong class="text-gray-100">不把“危险”“巨大”“稀有”混成同一个排名。</strong> 动物资料可从动物园、博物馆的物种入口继续核对。[ZOO] [OCEAN]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">2.1 现代陆地、河流、海洋与深海动物</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="03">
          <summary class="cursor-pointer font-bold text-cyan-200">03｜中国上古神话：蚩尤、刑天与创世诸神</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 27 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">蚩尤，当然应当在这一类里面</div>
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">蚩尤</strong>属于中国上古传说的重要人物：传统叙事把他与战争、兵器以及黄帝的战争相联系。《山海经·大荒北经》还把蚩尤、应龙、女魃等放在相关叙述中。<strong class="text-gray-100">这说明古籍中存在这些故事，不是已经考古证实所有法术或异形身体。</strong> 不同群体对蚩尤也可能有祖先、神灵或战争对手等不同理解，不能只用“坏怪物”概括。[SHJN] [CHI]</div>
            <div class="text-gray-300 leading-relaxed">本章把“创世者、神祇、英雄、对手”一起纳入强大存在图鉴；不是给他们重新安排正邪或历史武力排行。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">3.1 中国上古、创世、战神与灾异人物</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="04">
          <summary class="cursor-pointer font-bold text-cyan-200">04｜山海经异兽、四凶与传统神兽</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 45 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">“《山海经》生物”“传统神兽”“后世瑞兽”不是一个成书时间一致的物种表。下表保留来源差异；<strong class="text-gray-100">四凶、四象、龙凤等标签也不意味着它们在所有古籍中具有统一外观或能力。</strong> 原典链接用于核对文本记载，而非证明生物真实存在。[SHJ] [CMY]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">4.1 山海经异兽、四凶与传统神兽</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="05">
          <summary class="cursor-pointer font-bold text-cyan-200">05｜中国古典神魔文学：西游记与封神演义</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 57 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">下面以《西游记》《封神演义》的小说形象为主。<strong class="text-gray-100">不能把《封神演义》的仙魔大战直接当成可考商周史，也不能把影视、网文新增的祖师、境界与能力自动写进原著。</strong> 不同版本的同名角色另外处理。[JTTW] [FENG]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">5.1 西游记：妖王、妖怪与强大神仙</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">5.2 封神演义：仙人、妖怪、阵法主将</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="06">
          <summary class="cursor-pointer font-bold text-cyan-200">06｜中国地狱、冥府、鬼神与僵尸传说</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 31 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">中国“地狱”不仅有怪物，还有审判者、差役与救度者</div>
            <div class="text-gray-300 leading-relaxed">中国民间的冥府想象综合了不同文化与宗教传统。<strong class="text-gray-100">十殿阎王主要是亡者的审判者，并不等于十个邪恶魔王；地藏菩萨也不属于恶魔阵营。</strong> 《十王图》及相关博物馆资料展示的是这一信仰与图像传统。[TEN] [TEN2] [DIYU]</div>
            <div class="text-gray-300 leading-relaxed">这里不把各地“十八层地狱”的民间列表硬合并成唯一地图；鬼门关、奈何桥、黄泉、忘川等是场所或意象，不计入怪物条数。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">6.1 中国地府：十殿、鬼差与护佑者</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">6.2 鬼怪与死灵：种类而非统一等级表</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="07">
          <summary class="cursor-pointer font-bold text-cyan-200">07｜世界神话：希腊、北欧、埃及、两河、印度、日本等</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 89 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">世界神话不是一个共同服务器。下表中的神祇、巨兽与妖怪必须保留所属传统；<strong class="text-gray-100">印度教神祇、北欧巨人、古埃及冥神等，不应一律翻成同一种“恶魔”。</strong> 文化内部也会有不同文本与地方版本。[GRMON] [EDDA] [HINDU]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">7.1 希腊、罗马：巨神、巨人、混合兽</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">7.2 北欧：世界巨兽与诸神黄昏</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">7.3 埃及、两河流域：死后世界与原初混沌</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">7.4 印度、日本与其他地区</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="08">
          <summary class="cursor-pointer font-bold text-cyan-200">08｜世界地狱、冥界、恶魔与历史恶魔学</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 48 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">冥界 ≠ 地狱 ≠ 撒旦的统一王国</div>
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">希腊冥界、北欧赫尔的领域、中国十殿、基督教地狱观念，以及伊斯兰教相关传统，并不是一套共同的官职系统。</strong> 神话中管理死亡或亡者的神祇，不一定是邪恶者；《古兰经》18:50对伊布利斯的归属也不能改写成“所有精灵都是恶魔”。[GRHELL] [EDDA] [TEN2] [QURAN]</div>
            <div class="text-gray-300 leading-relaxed">本章同时收录宗教经典形象、民间传说、文学魔鬼与历史恶魔学名称，<strong class="text-gray-100">但在来源栏分别标明</strong>。《Goetia》的称号、排序属于特定历史文本，不是今天所有宗教共同承认的地狱组织架构。[DEMON] [GOETIA]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">8.1 地狱、深渊、亡界：宗教与恶魔学名称</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">8.2 补充：欧洲历史恶魔学中的二十个名称</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="09">
          <summary class="cursor-pointer font-bold text-cyan-200">09｜中国历史、世界历史与传奇人物原型</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 26 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">这里的“历史 Boss”只是题材原型，不是在说真人是怪物</div>
            <div class="text-gray-300 leading-relaxed">这一章回应“中国历史、世界历史也要有”。收录君王、军事人物、权力人物及少量历史传奇，便于与游戏改编对照。<strong class="text-gray-100">“真实身份”“史书评价”“小说塑造”“游戏战斗力”应当分开。</strong> 也不能因为某一位人物出现在本表，就把其族群、国家或后代归为敌对怪物种族。</div>
            <div class="text-gray-300 leading-relaxed">历史部分只提供身份与时代入口，不给跨时代武力排行，也不把传说中的神通当成事实。[SHIJI] [SANGUO] [HISTORY]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">9.1 中国历史人物：历史题材强敌原型，不是真实怪物</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">9.2 世界历史与历史传奇原型</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="10">
          <summary class="cursor-pointer font-bold text-cyan-200">10｜月球专章：神话月宫、FF4与月之归还</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 39 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">先把四种“月球上面的”分开</div>
            <div tabindex="0" role="region" aria-label="数据表格：情况、这里如何收录" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">情况</th><th scope="col" class="py-1 pr-2">这里如何收录</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">现实地球的月球</td><td class="py-1 pr-2">目前没有可靠证据证明月球有本土生命，更没有已发现的月球怪物。[MOON]</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">中国等文化的月宫、月神故事</td><td class="py-1 pr-2">按神话、传说收录，如嫦娥、玉兔，不当成科学发现。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">FF4世界的月球／续作的真月</td><td class="py-1 pr-2">是游戏世界内的地点，不是现实月球的地理资料。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">名称或主题与月亮有关</td><td class="py-1 pr-2">例如Moon Lord、Moon Presence；名称本身不能证明“出生在现实月球”。</td></tr>
              </tbody>
            </table></div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">你特别提到的《最终幻想4：月之归还》</div>
            <div class="text-gray-300 leading-relaxed">这是《FF4》的续作，官方发行介绍把故事放在原作事件 <strong class="text-gray-100">17年之后</strong>，并介绍了另一个月亮出现及后续危机。[TAYOFF]</div>
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">《FF4》的泽姆斯／泽罗姆斯，与《月之归还》的造物主不是同一个最终Boss。</strong> 续作的 <strong class="text-gray-100">真月（True Moon）</strong> 是造物主的飞船式载体，与他记录、筛选生命的水晶实验相联系；“神秘少女”也不是只有一个人的身份。详细角色按下表分别列出。[FF4CHAR] [TAY]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">版本边界</div>
            <div tabindex="0" role="region" aria-label="数据表格：版本／内容、阅读本表时的限制" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">版本／内容</th><th scope="col" class="py-1 pr-2">阅读本表时的限制</th></tr></thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">FF4 原版及重制版</td><td class="py-1 pr-2">月球首领与其他大陆上的Boss分开；不同移植版的隐藏内容不能一概相同。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">月之归还 2D版与3D版</td><td class="py-1 pr-2">不能假定附加迷宫、客串Boss和全部敌人配置完全一样。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">其他FF作品中的欧米茄、神龙等</td><td class="py-1 pr-2">本文先按原所属作品／系列原型收录，不把它们强行写成所有《月之归还》版本都出现。</td></tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">不同汉化译名</td><td class="py-1 pr-2">以英文名与游戏内图鉴对照；同一敌人的不同译名不重复当作新物种。</td></tr>
              </tbody>
            </table></div>
            <div class="text-gray-300 leading-relaxed">版本入口：[FF4] [TAY] [TAYOFF]。本章是角色与世界观图鉴，不是某一个平台版本的全敌人掉落／打法攻略。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">10.1 月球专题 A：中国及世界神话的月亮存在</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">10.2 月球专题 B：《最终幻想4》原版月球、月面洞窟与地下核心</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">10.3 月球专题 C：《最终幻想4：月之归还》与真月</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">10.4 月球专题 D：其他游戏、动漫与文学中的月亮关联实体</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="11">
          <summary class="cursor-pointer font-bold text-cyan-200">11｜最终幻想：经典Boss、怪物与召唤兽</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 47 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">本章以FF1—FF6为基础，并补充后续经典作品与《最终幻想维度》。<strong class="text-gray-100">同名幻兽、怪物在各代不必然是同一个实体；召唤兽也不是天然反派。</strong> FF4的月球首领和《月之归还》重点角色已经集中放在第10章，避免误混。[FFM]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">11.1 FF1—FF3：混沌、皇帝与暗黑之云</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">11.2 FF4：其他强敌；不全部发生在月球</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">11.3 FF5—FF6：虚无、机械兵器与神化强敌</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">11.4 FF7—FF10及《维度》：星球、时间与死者世界</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">11.5 最终幻想通用怪物与幻兽：按系列原型收录</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="12">
          <summary class="cursor-pointer font-bold text-cyan-200">12｜其他游戏：怪物猎人、魂系、地狱与沙盒</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 48 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">本章是跨游戏检索表，不是“官方通用Boss等级”。比如大型狩猎目标、半神、机关墙体、普通但危险的生物可以同处图鉴，身份仍以各自作品为准。没有把未核验的血量、伤害、抗性或新增版本内容填进去。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">12.1 怪物猎人：龙兽、古龙与灾变级强敌</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">12.2 魂系、艾尔登法环与血源诅咒</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">12.3 地狱、恶魔、吸血鬼与不死军团</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">12.4 沙盒、经典RPG与大型关卡首领</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="13">
          <summary class="cursor-pointer font-bold text-cyan-200">13｜动漫：尾兽、鬼、咒灵、使徒与宇宙强敌</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 45 条。</strong> [返回目录]</div>
            <div class="text-gray-300 leading-relaxed">以作品为单位区分怪物种族、具体角色与变化形态。<strong class="text-gray-100">主角、神职人物、可成为同伴的非人生命也可能很强，但不因此固定列为邪恶阵营。</strong> 漫画、动画、电影和重制版存在差别时，在条目中提示，不把不同时间线随意叠加。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">13.1 龙珠：地球怪人、外星强敌与神级人物</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">13.2 火影忍者：尾兽、十尾与大筒木</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">13.3 一拳超人、鬼灭之刃与咒术回战</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">13.4 死神、EVA与美少女战士：灵魂、使徒与宇宙反派</div>
          </div>
        </details>
        <details class="p-3 rounded-lg bg-slate-900/90 border border-slate-800" data-vol17-chapter-intro="14">
          <summary class="cursor-pointer font-bold text-cyan-200">14｜宇宙、电影、特摄与恐怖奇幻文学</summary>
          <div class="mt-2 space-y-1.5">
            <div class="text-gray-300 leading-relaxed"><strong class="text-gray-100">本章 36 条。</strong> [返回目录]</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">真实宇宙与虚构宇宙</div>
            <div class="text-gray-300 leading-relaxed">目前尚未发现经确认的地外生命；“某个星球可能宜居”“发现有机物”与“已经发现外星动物、宇宙怪物”是不同结论。[ASTRO]</div>
            <div class="text-gray-300 leading-relaxed">本章所有具名宇宙怪物与宇宙神级角色，均属于文学、游戏、电影、漫画或特摄作品。<strong class="text-gray-100">黑洞、中子星、超新星本身是天体或天文现象，不作为怪物混入条目。</strong> 克苏鲁作品的梦境、漫威宇宙、奥特系列及哥斯拉不同电影连续性，也不硬拼成同一条历史。</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">14.1 宇宙恐怖文学：不是地球史前物种</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">14.2 哥斯拉与巨大怪兽电影</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">14.3 奥特系列：宇宙人、宇宙怪兽与黑暗巨人</div>
            <div class="font-bold text-amber-200 text-[11px] pt-1">14.4 科幻、超级英雄与奇幻文学</div>
          </div>
        </details>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.17 第 01～14 章各章导读原文照录（含各章条数、导读小节、第 1 章时间段表与第 10 章月球区分表、版本边界表）及分组标题；各分组下的 B 编号条目表不在此展示，不新增 650 条图鉴卡片。文内锚点与资料标记链接只保留文字。</div>
    </div>
    <div id="vol17-650-catalog" class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol17-650-catalog-original>
      <div class="flex flex-wrap items-center justify-between gap-2">
        <div class="font-bold text-emerald-300 text-sm">🗂️ VOL.17 第 01～14 章 650 条编目记录检索表（原文照录）</div>
        <n-input :input-props="{ id: 'monsters-vol17-catalog-query', name: 'monsters-vol17-catalog-query', 'aria-label': '检索 VOL.17 编目记录的编号、名称、来源或身份' }" v-model:value="vol17CatalogQuery" placeholder="检索：编号 / 名称 / 来源 / 身份 / 识别说明，如 B0113、蚩尤、月球" size="small" clearable class="w-full sm:w-80">
          <template #prefix><span>🔍</span></template>
        </n-input>
      </div>
      <div class="flex flex-wrap gap-1.5" data-vol17-catalog-chapters role="group" aria-label="按章节筛选编目">
        <button :aria-pressed="vol17CatalogChapter === 'all'" type="button" class="px-2 py-0.5 rounded border text-[11px]" :class="vol17CatalogChapter === 'all' ? 'bg-emerald-500/30 border-emerald-400 text-emerald-100' : 'bg-slate-900 border-slate-700 text-gray-300'" @click="vol17CatalogChapter = 'all'; vol17CatalogGroup = 'all'">全部 14 章</button>
        <button :aria-pressed="vol17CatalogChapter === c.id" v-for="c in vol17CatalogChapters" :key="c.id" type="button" class="px-2 py-0.5 rounded border text-[11px]" :class="vol17CatalogChapter === c.id ? 'bg-emerald-500/30 border-emerald-400 text-emerald-100' : 'bg-slate-900 border-slate-700 text-gray-300'" @click="vol17CatalogChapter = c.id; vol17CatalogGroup = 'all'">{{ c.title }}</button>
      </div>
      <div v-if="vol17CatalogChapter !== 'all'" class="flex flex-wrap gap-1.5" data-vol17-catalog-groups role="group" aria-label="按分组筛选编目">
        <button :aria-pressed="vol17CatalogGroup === 'all'" type="button" class="px-2 py-0.5 rounded border text-[11px]" :class="vol17CatalogGroup === 'all' ? 'bg-teal-500/30 border-teal-400 text-teal-100' : 'bg-slate-900 border-slate-700 text-gray-300'" @click="vol17CatalogGroup = 'all'">本章全部分组</button>
        <button :aria-pressed="vol17CatalogGroup === g" v-for="g in vol17CatalogGroupsInChapter" :key="g" type="button" class="px-2 py-0.5 rounded border text-[11px]" :class="vol17CatalogGroup === g ? 'bg-teal-500/30 border-teal-400 text-teal-100' : 'bg-slate-900 border-slate-700 text-gray-300'" @click="vol17CatalogGroup = g">{{ g }}</button>
      </div>
      <div class="flex flex-wrap items-center justify-between gap-2 text-[11px] text-gray-300">
        <span data-vol17-catalog-count aria-live="polite">当前显示 {{ vol17CatalogFiltered.length }} / {{ vol17CatalogEntries.length }} 条<span v-if="vol17CatalogFiltered.length">，第 {{ vol17CatalogPage }} / {{ vol17CatalogPageCount }} 页</span></span>
        <span class="flex flex-wrap items-center gap-1.5">
          <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 disabled:opacity-40" :disabled="vol17CatalogPage <= 1" @click="vol17CatalogPage = Math.max(1, vol17CatalogPage - 1)">上一页</button>
          <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 disabled:opacity-40" :disabled="vol17CatalogPage >= vol17CatalogPageCount" @click="vol17CatalogPage = Math.min(vol17CatalogPageCount, vol17CatalogPage + 1)">下一页</button>
          <form class="flex items-center gap-1" data-vol17-catalog-jump @submit.prevent="jumpVol17CatalogPage">
            <label class="whitespace-nowrap text-gray-200" for="vol17-catalog-jump-input">跳至</label>
            <input name="vol17-catalog-jump-input"
              id="vol17-catalog-jump-input"
              v-model="vol17CatalogJumpInput"
              type="text"
              inputmode="numeric"
              autocomplete="off"
              class="w-12 px-1.5 py-0.5 rounded border border-slate-700 bg-slate-900 text-center text-gray-200"
              :placeholder="String(vol17CatalogPage)"
              :aria-label="'跳转页码，1 至 ' + vol17CatalogPageCount"
              :disabled="vol17CatalogFiltered.length === 0"
              @keydown.enter.prevent="jumpVol17CatalogPage"
            />
            <span class="whitespace-nowrap text-gray-200">/ {{ vol17CatalogPageCount }} 页</span>
            <button type="submit" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 disabled:opacity-40" :disabled="vol17CatalogFiltered.length === 0">跳转</button>
          </form>
        </span>
        <span v-if="vol17CatalogJumpMsg" class="basis-full text-amber-300" data-vol17-catalog-jump-msg role="status">{{ vol17CatalogJumpMsg }}</span>
      </div>
      <div tabindex="0" role="region" aria-label="数据表格：编号、名称、来源／时代、身份类型" class="overflow-x-auto" data-vol17-catalog-scroll>
        <table class="w-full min-w-[760px] text-left border-collapse">
          <thead>
            <tr class="border-b border-slate-700 text-emerald-200">
              <th scope="col" class="py-1 pr-2 whitespace-nowrap">编号</th>
              <th scope="col" class="py-1 pr-2">名称</th>
              <th scope="col" class="py-1 pr-2">来源／时代</th>
              <th scope="col" class="py-1 pr-2">身份类型</th>
              <th scope="col" class="py-1 pr-2">识别说明</th>
              <th scope="col" class="py-1 pr-2">资料</th>
              <th scope="col" class="py-1 pr-2">分组</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="e in vol17CatalogPageRows" :key="e.id" class="border-b border-slate-800/70 align-top text-gray-300" :data-vol17-catalog-entry="e.id">
              <td class="py-1 pr-2 font-mono text-emerald-200 whitespace-nowrap">{{ e.id }}</td>
              <td class="py-1 pr-2 text-gray-100">{{ e.name }}</td>
              <td class="py-1 pr-2">{{ e.source }}</td>
              <td class="py-1 pr-2">{{ e.kind }}</td>
              <td class="py-1 pr-2">{{ e.note }}</td>
              <td class="py-1 pr-2 whitespace-nowrap">{{ e.refs }}</td>
              <td class="py-1 pr-2 text-gray-400">{{ e.group }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <div v-if="vol17CatalogFiltered.length > 0 && (vol17CatalogQuery || vol17CatalogChapter !== 'all' || vol17CatalogGroup !== 'all')" class="flex flex-wrap items-center gap-2">
        <button type="button" class="px-2.5 py-1 rounded-lg text-xs border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="resetVol17Catalog">重置检索与章节筛选</button>
      </div>
      <div v-if="vol17CatalogFiltered.length === 0" class="flex flex-wrap items-center gap-2 text-gray-400" role="status">
        <span>没有匹配的编目记录。</span>
        <button
          v-if="vol17CatalogQuery || vol17CatalogChapter !== 'all' || vol17CatalogGroup !== 'all'"
          type="button"
          class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer"
          @click="resetVol17Catalog"
        >重置检索与章节筛选</button>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.17 第 01～14 章各分组下的条目表原文照录 650 条编目记录的编号、名称、来源／时代、身份类型、识别说明与资料标记（资料标记链接只保留文字），并按原文所在分组归类。文首原文说明：全篇 650 条编目记录，分为 14 个主题章、40 个分组，不是「650 种真实生物」，也不是战斗力排行榜；编号只用于查找，不代表强弱排名。本表是文档编目的检索展示，不表示 650 只怪物已在游戏中可遇或已通过验收。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol17-appendix-d-original>
      <div class="font-bold text-slate-200 text-sm">📋 VOL.17 附录 D：14 主题章编号区间（B0001~B0650）工程检索索引与跨卷映射总表（原文照录）</div>
      <div class="space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">附录D：14 主题章编号区间（<code>B0001</code>~<code>B0650</code>）工程检索索引与跨卷映射总表</div>
      <div class="text-gray-300 leading-relaxed">为便于门户图鉴检索与《VOL.03 首领战术》《VOL.09 次元虚空城》《VOL.22 亚马逊生态》跨卷联动，以下汇总全篇 14 章 650 条记录的精确编号区间及核心跨卷锚点：</div>
      <div tabindex="0" role="region" aria-label="数据表格：章号、主题章节名称、编号区间、条目数" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
        <thead><tr class="text-emerald-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">章号</th><th scope="col" class="py-1 pr-2">主题章节名称</th><th scope="col" class="py-1 pr-2">编号区间</th><th scope="col" class="py-1 pr-2">条目数</th><th scope="col" class="py-1 pr-2">跨卷联动代表条目与考据红线说明</th></tr></thead>
        <tbody>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">01</strong></td><td class="py-1 pr-2">真实地球：从早期动物到史前巨兽</td><td class="py-1 pr-2"><code>B0001 ~ B0082</code></td><td class="py-1 pr-2">82</td><td class="py-1 pr-2">含 <code>B0002</code> 奇虾、<code>B0010</code> 邓氏鱼、<code>B0014</code> 异齿龙（合弓类非恐龙）、<code>B0029</code> 霸王龙、<code>B0077</code> 大地懒（映射《VOL.22》马平瓜里原型）</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">02</strong></td><td class="py-1 pr-2">今天仍存在的猛兽、巨兽与深海动物</td><td class="py-1 pr-2"><code>B0083 ~ B0112</code></td><td class="py-1 pr-2">30</td><td class="py-1 pr-2">联动《VOL.22 亚马逊生态》：<code>B0085</code> 美洲豹、<code>B0100</code> 绿森蚺、<code>B0102</code> 电鳗；严格区分现实动物习性与影视夸张误区</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">03</strong></td><td class="py-1 pr-2">中国上古神话：蚩尤、刑天与创世诸神</td><td class="py-1 pr-2"><code>B0113 ~ B0139</code></td><td class="py-1 pr-2">27</td><td class="py-1 pr-2">含 <code>B0113</code> 蚩尤、<code>B0116</code> 刑天、<code>B0117</code> 共工、<code>B0119</code> 相柳；区分古籍传说、先祖信仰与游戏战神原型</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">04</strong></td><td class="py-1 pr-2">山海经异兽、四凶与传统神兽</td><td class="py-1 pr-2"><code>B0140 ~ B0184</code></td><td class="py-1 pr-2">45</td><td class="py-1 pr-2">四凶（饕餮、穷奇、梼杌、混沌）与祥瑞神兽并列；神兽/瑞兽不等于天生邪恶反派</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">05</strong></td><td class="py-1 pr-2">中国古典神魔文学：西游记与封神演义</td><td class="py-1 pr-2"><code>B0185 ~ B0241</code></td><td class="py-1 pr-2">57</td><td class="py-1 pr-2">区分《西游记》（5.1）与《封神演义》（5.2）文学角色谱系与民间宗教神祇</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">06</strong></td><td class="py-1 pr-2">中国地狱、冥府、鬼神与僵尸传说</td><td class="py-1 pr-2"><code>B0242 ~ B0272</code></td><td class="py-1 pr-2">31</td><td class="py-1 pr-2">十殿阎王、黑白无常、钟馗及僵尸/死灵分类；联动《VOL.19 骷髅与死神》《VOL.21 公墓六层地宫》</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">07</strong></td><td class="py-1 pr-2">世界神话：希腊、北欧、埃及、两河、印度、日本等</td><td class="py-1 pr-2"><code>B0273 ~ B0361</code></td><td class="py-1 pr-2">89</td><td class="py-1 pr-2">覆盖泰坦、芬里尔、耶梦加得、阿佩普、提亚马特、八岐大蛇等跨文化神话原型</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">08</strong></td><td class="py-1 pr-2">世界地狱、冥界、恶魔与历史恶魔学</td><td class="py-1 pr-2"><code>B0362 ~ B0409</code></td><td class="py-1 pr-2">48</td><td class="py-1 pr-2">区分宗教典籍、神话冥神（如哈迪斯）与近世欧洲恶魔学（所罗门七十二柱魔神等）</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">09</strong></td><td class="py-1 pr-2">中国历史、世界历史与传奇人物原型</td><td class="py-1 pr-2"><code>B0410 ~ B0435</code></td><td class="py-1 pr-2">26</td><td class="py-1 pr-2">含秦始皇、项羽、吕布、亚历山大、织田信长等；严格标明“历史人物原型而非真实怪物”</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">10</strong></td><td class="py-1 pr-2">月球专章：神话月宫、FF4与月之归还</td><td class="py-1 pr-2"><code>B0436 ~ B0474</code></td><td class="py-1 pr-2">39</td><td class="py-1 pr-2">联动《VOL.10 正逆五行与月球》：区分神话月宫、<code>FF4</code> 月球（泽罗姆斯）、《月之归还》真月（造物主 / Maenad）与现实月球</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">11</strong></td><td class="py-1 pr-2">最终幻想：经典Boss、怪物与召唤兽</td><td class="py-1 pr-2"><code>B0475 ~ B0521</code></td><td class="py-1 pr-2">47</td><td class="py-1 pr-2">联动《VOL.03 首领战术》16 大实装首领（加兰德、卡奥斯、艾克斯德斯、欧米茄、神龙等）及经典幻兽/软泥怪</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">12</strong></td><td class="py-1 pr-2">其他游戏：怪物猎人、魂系、地狱与沙盒</td><td class="py-1 pr-2"><code>B0522 ~ B0569</code></td><td class="py-1 pr-2">48</td><td class="py-1 pr-2">涵盖古龙种、魂系薪王/外神、迪亚波罗、巫妖王、泰拉瑞亚月球领主等游戏史经典强敌</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">13</strong></td><td class="py-1 pr-2">动漫：尾兽、鬼、咒灵、使徒与宇宙强敌</td><td class="py-1 pr-2"><code>B0570 ~ B0614</code></td><td class="py-1 pr-2">45</td><td class="py-1 pr-2">涵盖龙珠、火影尾兽/大筒木、一拳超人、鬼灭、咒术、死神、EVA 使徒、美少女战士反派谱系</td></tr>
          <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2"><strong class="text-gray-100">14</strong></td><td class="py-1 pr-2">宇宙、电影、特摄与恐怖奇幻文学</td><td class="py-1 pr-2"><code>B0615 ~ B0650</code></td><td class="py-1 pr-2">36</td><td class="py-1 pr-2">涵盖克苏鲁神话外神/旧日支配者、哥斯拉与特摄怪兽、异形/铁血战士、行星吞噬者、索伦等</td></tr>
        </tbody>
      </table></div>
      </div>
      <div class="text-[10px] text-gray-500">按 VOL.17 附录 D 标题、导语与十四行总表原文照录（章号、主题章节名称、编号区间、条目数、跨卷联动代表条目与考据红线说明）。表内代码标记只保留文字；照录不把跨卷标签写成已实现战斗联动。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol17-appendix-d-pointer-original>
      <div class="font-bold text-slate-200 text-sm">🔗 VOL.17 附录 D 表后的门户对照短注（原文照录）</div>
      <div class="text-gray-400 italic">官网 14 章总目索引卡对照见本卷 <strong class="text-gray-100">附录 D 之后的「门户站点对照」</strong>。那是检索用索引卡，不是 650 条可玩图鉴，也不把跨卷标签写成已实现战斗联动。《27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC.md》附录 D 及此前正文与本卷相同；其门户说明只保留短指针，避免两份对照正文。</div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.17 附录 D 表后的门户对照短注。本页不据此新增 650 条图鉴卡片，也不把跨卷标签写成已实现战斗联动。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol17-portal-index-original>
        <div class="font-bold text-cyan-100 text-[11px]">门户站点对照：14 主题章编号区间索引卡（非引擎运行时）</div>
        <div class="text-gray-400 italic">官网魔物页工坊（#cross-world-index-studio）对照本卷附录 D。它是 14 张可过滤的章节索引卡，<strong class="text-gray-100">不是</strong> 650 条编目的可玩图鉴，也不是条目级验收。文首已说明：全篇 650 条分为 14 章，不是「650 种真实生物」，也不是战斗力排行。卡片不能写成 650 只怪物已在游戏中可遇或已通过验收。《27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC.md》附录 D 及此前正文与本卷相同；本批不删除、不合并、不重命名这两卷，完整对照只写在本卷，VOL.27 仅保留短指针。</div>
        <ul class="list-disc pl-4 space-y-1 text-gray-300">
          <li><strong class="text-gray-100">入口</strong>：/vble/monsters#cross-world-index-studio</li>
          <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/MonstersView.vue（bestiary14Chapters / filteredBestiaryChapters）</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">已实现（官网展示）</div>
        <div tabindex="0" role="region" aria-label="数据表格：合同、官网行为、说明" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">合同</th><th scope="col" class="py-1 pr-2">官网行为</th><th scope="col" class="py-1 pr-2">说明</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录 D 十四章号、章名、区间、条目数</td><td class="py-1 pr-2">14 张卡的章号、名称、B0001 ~ B0082 至 B0615 ~ B0650、条目数 82/30/27/45/57/31/89/48/26/39/47/48/45/36 均可对上</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复附录 D 总表，也不转抄 650 条名录</strong>。区间连续、合计 650，与文首目录一致。过滤框只按章号 / 章名 / 区间 / 摘录 / 标签做本地筛选</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录 D「代表条目与考据红线」摘录</td><td class="py-1 pr-2">各卡 highlights 与该列方向一致（如第 1 章奇虾 / 邓氏鱼 / 异齿龙 / 霸王龙 / 大地懒，第 2 章现实习性与影视误区，第 9 章历史人物而非真实怪物，第 10 章神话月宫 / FF4 / 月之归还分层）</td><td class="py-1 pr-2">第 11 章卡末句写「经典幻兽」，附录 D 该列还写了「软泥怪」。摘录详略以附录 D 为准</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录 D 已写明的跨卷行</td><td class="py-1 pr-2">第 1–2 章跳转 VOL.22，第 6 章标注 VOL.19 / VOL.21，第 10 章 VOL.10，第 11 章 VOL.03</td><td class="py-1 pr-2">与附录 D 这些行的联动方向一致，跳转只是文档链，不是战斗或生态运行时</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">未纳入或不得误读</div>
        <div tabindex="0" role="region" aria-label="数据表格：对象、出处、当前状态" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">对象</th><th scope="col" class="py-1 pr-2">出处</th><th scope="col" class="py-1 pr-2">当前状态</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">其余章的台上 crossVolumeTag</td><td class="py-1 pr-2">第 3–5 章指向 VOL.27 本篇、第 7 章 VOL.09、第 8 章 VOL.19、第 9 章 VOL.13、第 12 章 VOL.17、第 13 章 VOL.18、第 14 章 VOL.23</td><td class="py-1 pr-2">附录 D 导语提到 VOL.03 / 09 / 22，但并未在每一行都落笔上述标签。本批不裁定这些标签是否构成合同映射</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">650 条正文记录、40 个分组、条目资料链</td><td class="py-1 pr-2">文首、各章正文</td><td class="py-1 pr-2">本工坊不展示条目卡，不能当成已收录可玩怪物或已验收</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续亚马逊生态工坊及其他魔物沙盘</td><td class="py-1 pr-2">本页后续区块（含 v2.2.370 #vol22-amazon-ecology-studio）</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本索引工坊（本工坊在模板第 98 行结束）。亚马逊对照已写在《22_AMAZON_ECOLOGY.md》，此处不重复</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">门户展示验收对照</div>
        <div tabindex="0" role="region" aria-label="数据表格：编号、验收项、判定方式（针对官网 14 章索引卡，不是引擎，亦不验收 650 条可玩）" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">验收项</th><th scope="col" class="py-1 pr-2">判定方式（针对官网 14 章索引卡，不是引擎，亦不验收 650 条可玩）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">CW-PORTAL-01</td><td class="py-1 pr-2">14 章号、名称、编号区间与条目数可对上附录 D</td><td class="py-1 pr-2">可见 14 张卡，区间连续且合计 650</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">CW-PORTAL-02</td><td class="py-1 pr-2">索引卡保持为检索目录</td><td class="py-1 pr-2">可见摘录与部分文档跳转；不以标签裁定跨卷映射，也不把本工坊写成 650 只怪物已可玩</td></tr>
          </tbody>
        </table></div>
      <div class="text-[10px] text-gray-500">按 VOL.17 门户站点对照原文照录；门户对照说明，展示不代表验收已通过。650 条编目卡片不在此展示。</div>
    </div>
    <div class="p-3 rounded-xl bg-slate-950/85 border border-slate-700 space-y-1 text-xs" data-vol17-doc-end-original>
      <div class="text-gray-300"><strong class="text-gray-100">文档结束。</strong> [返回总目录]</div>
      <div class="text-[10px] text-gray-500">按 VOL.17 文末「文档结束。」一行原文照录；「返回总目录」链接只保留文字。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-700 space-y-2 text-xs" data-vol27-portal-pointer-original>
      <div class="font-bold text-slate-200 text-sm">🔗 VOL.27 门户对照短指针（原文照录）</div>
      <div class="text-gray-400 italic"><strong class="text-gray-100">门户对照短指针（非本卷重复正文）</strong>：官网 <code>#cross-world-index-studio</code> 的 14 章索引卡对照写在《17_CROSS_WORLD_BOSSES.md》附录 D 之后的「门户站点对照」（CW-PORTAL-01–02）。本卷附录 D 及此前正文与 VOL.17 相同，本批不删除、不合并、不重命名两卷，也不在此重写对照。那是检索用索引卡，不是 650 条可玩图鉴，跨卷标签不作合同裁定。</div>
      <div class="text-[10px] text-gray-500">原文照录 VOL.27 文末门户对照短指针。本页不据此新增 650 条图鉴卡片。</div>
    </div>
    </div>

    <!-- 🌴 VOL.22 §7-§8 亚马逊雨林十大生境生物 (AMZ-01~10)、电影误区辟谣与库鲁皮拉 Eco_Damage 状态机工坊 (v2.2.370) -->
    <div id="vol22-amazon-ecology-studio" class="bg-gradient-to-br from-emerald-950/40 via-slate-950 to-slate-900 border border-emerald-500/40 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-4">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-3 border-b border-emerald-500/20 pb-3">
        <div>
          <div class="flex flex-wrap items-center gap-2 mb-1">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 text-xs font-mono font-bold">
              VOL.22 §7-§8 AMAZON ECOLOGY CONTRACT
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/40 text-xs font-mono font-bold">
              AMZ-01~10 · B0077/B0085/B0100/B0102 映射 · AMZ-AC-01~04
            </span>
          </div>
          <h2 class="text-base sm:text-lg font-extrabold text-white">
            🌴 VOL.22 亚马逊雨林生境生物参数表、电影误区辟谣 (AMZ-AC-01) 与库鲁皮拉自然戒律状态机
          </h2>
        </div>
        <div class="flex flex-wrap gap-1.5">
          <button :aria-pressed="vol22StudioTab === 'creatures'"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol22StudioTab === 'creatures' ? 'bg-emerald-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol22StudioTab = 'creatures'"
          >
            🐊 AMZ-01~10 雨林生物参数与科学辟谣 (§7)
          </button>
          <button :aria-pressed="vol22StudioTab === 'mechanics'"
            type="button"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer"
            :class="vol22StudioTab === 'mechanics' ? 'bg-amber-500 text-slate-950' : 'bg-slate-900 text-gray-300 border border-slate-700'"
            @click="vol22StudioTab = 'mechanics'"
          >
            🌿 库鲁皮拉 Eco_Damage 状态机与巨骨舌鱼/箭毒蛙推演 (§8)
          </button>
        </div>
      </div>

      <!-- Tab 1: AMZ-01~AMZ-10 十大生物参数与电影误区 vs 现实事实 -->
      <div v-if="vol22StudioTab === 'creatures'" class="grid grid-cols-1 md:grid-cols-2 gap-3 text-xs">
        <div
          v-for="item in vol22AmazonCreatures"
          :key="item.code"
          class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 hover:border-emerald-500/40 transition-all space-y-1.5"
        >
          <div class="flex items-center justify-between gap-2">
            <div>
              <span class="font-mono font-bold text-emerald-300 mr-1.5">{{ item.code }}</span>
              <span class="font-bold text-white">{{ item.name }}</span>
            </div>
            <span class="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-200 font-mono text-[10px] border border-emerald-500/30">
              {{ item.mapping }}
            </span>
          </div>
          <div class="text-[11px] text-amber-300 font-semibold">{{ item.habitat }} · {{ item.passive }}</div>
          <p class="text-slate-300 text-[11px] leading-relaxed">{{ item.skill }}</p>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] text-cyan-200/90">
            🔬 <strong>AMZ-AC-01 误区辟谣：</strong>{{ item.factCheck }}
          </div>
        </div>
      </div>

      <!-- Tab 2: 库鲁皮拉 Eco_Damage 戒律状态机 & 巨骨舌鱼换气/箭毒蛙接触毒模拟器 -->
      <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="flex items-center justify-between">
            <span class="font-bold text-emerald-300 text-sm">🌿 AMZ-AC-04：库鲁皮拉 (Curupira) 生态破坏值 (`Eco_Damage`) 状态机</span>
            <span
              class="px-2 py-0.5 rounded font-mono text-[11px] font-bold"
              :class="simEcoDamage >= 100 ? 'bg-rose-500/20 text-rose-300' : simEcoDamage >= 50 ? 'bg-amber-500/20 text-amber-300' : 'bg-emerald-500/20 text-emerald-300'"
            >
              {{ simCurupiraState.badge }}
            </span>
          </div>
          <div>
            <div class="flex justify-between mb-1">
              <span class="text-gray-400">当前雨林生态破坏值 (`Eco_Damage`):</span>
              <span class="font-mono font-bold text-amber-300">{{ simEcoDamage }} / 100</span>
            </div>
            <n-slider id="monsters-sim-eco-damage" name="monsters-sim-eco-damage" v-control-id v-control-label="'当前雨林生态破坏值 (Eco_Damage)'" v-model:value="simEcoDamage" :min="0" :max="140" :step="5" />
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1 text-gray-300">
            <div><strong>当前状态节点：</strong>{{ simCurupiraState.stateName }}</div>
            <div><strong>机制响应：</strong>{{ simCurupiraState.effectDesc }}</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-emerald-500/30 space-y-2">
            <div class="font-bold text-emerald-200">§8.1 边界值与惩戒分步推演</div>
            <div class="flex flex-wrap gap-1.5">
              <button :aria-pressed="simEcoDamage === v" v-for="v in [45, 49, 50, 95, 99, 100]" :key="'eco' + v" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :class="simEcoDamage === v ? 'bg-emerald-500 text-slate-950 border-emerald-400 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="simEcoDamage = v; eco22Phase = ''">{{ v }}</button>
            </div>
            <div class="font-mono text-gray-200">Eco_Damage = {{ simEcoDamage }} → {{ simEcoDamage >= 100 ? '惩戒（>= 100）' : simEcoDamage >= 50 ? 'Warning 警告（50～99）' : 'Harmony 和谐（0～49）' }}</div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="eco22Stop">停止采伐并随时间自然恢复 / 植树献祭</button>
              <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/30 text-rose-100 cursor-pointer" @click="eco22Punish">进入 Curupira_Punish</button>
              <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/30 text-rose-100 cursor-pointer" @click="eco22Lost">触发反向脚印迷踪与林间兽潮</button>
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="eco22Reset('承受自然惩戒')">承受自然惩戒</button>
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="eco22Reset('缴纳生态赎罪贡品')">缴纳生态赎罪贡品</button>
            </div>
            <div class="font-mono text-cyan-200">状态节点：{{ eco22Node }}</div>
            <div v-if="eco22Msg" class="font-mono text-gray-300">{{ eco22Msg }}</div>
            <div class="text-[10px] text-gray-500">按钮可直接录入滑杆步进 5 录不到的 49 与 99。§8.1：Warning 可停止采伐并随时间自然恢复 / 植树献祭回落 Harmony；>= 100 进入 Curupira_Punish，再触发反向脚印迷踪与林间兽潮到 Lost_In_Forest；承受自然惩戒或缴纳生态赎罪贡品后重置 Eco_Damage = 0 回 Harmony。回落与自然恢复的具体数值文档未给出，回落按钮直接回到 Harmony。展示台不是雨林运行时。</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="font-bold text-amber-300 text-sm">🐟 AMZ-AC-02 巨骨舌鱼换气破绽 &amp; 🐸 AMZ-AC-03 箭毒蛙接触毒验算</div>
          <div class="grid grid-cols-2 gap-3">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">巨骨舌鱼当前战斗回合:</span>
                <span class="font-mono font-bold text-cyan-300">第 {{ simArapaimaTurn }} 回合</span>
              </div>
              <n-slider id="monsters-sim-arapaima-turn" name="monsters-sim-arapaima-turn" v-control-id v-control-label="'巨骨舌鱼当前战斗回合'" v-model:value="simArapaimaTurn" :min="1" :max="9" :step="1" />
            </div>
            <div>
              <label for="monsters-sim-frog-attack-type" class="text-gray-400 block mb-1">对箭毒蛙攻击方式:</label>
              <select id="monsters-sim-frog-attack-type" name="monsters-sim-frog-attack-type" aria-label="对箭毒蛙攻击方式" v-model="simFrogAttackType" class="w-full bg-slate-900 border border-slate-700 rounded px-2 py-1.5 text-white text-xs">
                <option value="melee">近战劈砍 / 徒手搏击 (接触)</option>
                <option value="ranged">弓箭射击 / 投掷飞镖 (非接触)</option>
                <option value="magic">黑魔法 / 召唤术 (非接触)</option>
              </select>
            </div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1.5 font-mono text-[11px]">
            <div :class="simArapaimaTurn % 3 === 0 ? 'text-emerald-300 font-bold' : 'text-gray-300'">
              • 巨骨舌鱼 (Turn {{ simArapaimaTurn }}): {{ simArapaimaTurn % 3 === 0 ? '【浮水换气破绽期】物理减伤 = 0% (集中爆发窗口！)' : '【致密硬鳞常态】物理减伤 = +50%' }}
            </div>
            <div :class="simFrogAttackType === 'melee' ? 'text-rose-300 font-bold' : 'text-emerald-300'">
              • 箭毒蛙反噬判定: {{ simFrogAttackType === 'melee' ? '触发【生物碱反噬】！攻击者叠加 1 层神经剧毒 (-8% HP/回合)' : '非接触攻击安全清除，0 层中毒反噬 (AMZ-AC-03)' }}
            </div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs">
          <div class="font-bold text-lime-300 text-sm">🐸 AMZ-AC-03 神经剧毒叠层与每回合扣血推演（最高 3 层）</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/30 text-lime-100 cursor-pointer" @click="frog22Hit('melee')">近战 / 徒手接触攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/30 text-lime-100 cursor-pointer" @click="frog22Hit('ranged')">弓箭 / 投掷（非接触）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/30 text-lime-100 cursor-pointer" @click="frog22Hit('magic')">魔法（非接触）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/30 text-lime-100 cursor-pointer" @click="frog22Turn">经过 1 回合</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="frog22Reset">重置</button>
          </div>
          <div class="font-mono text-gray-200" data-frog-state>神经剧毒 {{ frog22Stacks }} / 3 层 · 攻击者 HP {{ frog22Hp }}%</div>
          <div v-if="frog22Msg" class="font-mono text-lime-100" data-frog-msg>{{ frog22Msg }}</div>
          <div class="text-[10px] text-gray-500">AMZ-08：近战攻击箭毒蛙的单位叠加 1 层神经剧毒，每层每回合扣除 8% HP，最高 3 层；弓箭、投掷或魔法等非接触攻击不触发接触中毒。HP 以 100% 起始的百分比显示。文档未写中毒持续时间与解除方式，此处不设。展示台不是战斗运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs">
          <div class="font-bold text-sky-300 text-sm">🐟 AMZ-AC-02 巨骨舌鱼物理攻击结算推演</div>
          <div class="flex justify-between"><span class="text-gray-400">物理攻击基准伤害（展示用输入）</span><span class="font-mono text-sky-300" data-ara-base>{{ ara22Base }}</span></div>
          <input id="monsters-ara22-base" name="monsters-ara22-base" aria-label="物理攻击基准伤害（展示用输入）" v-model.number="ara22Base" type="range" min="100" max="2000" step="50" class="w-full accent-sky-400 cursor-pointer" />
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-sky-500/50 bg-sky-900/30 text-sky-100 cursor-pointer" @click="ara22Hit(false)">常态物理攻击</button>
            <button type="button" class="px-2 py-0.5 rounded border border-sky-500/50 bg-sky-900/30 text-sky-100 cursor-pointer" @click="ara22Hit(true)">浮水换气期间物理攻击</button>
          </div>
          <div v-if="ara22Msg" class="font-mono text-sky-100" data-ara-msg>{{ ara22Msg }}</div>
          <div class="text-[10px] text-gray-500">AMZ-03：常态物理减伤 +50%；浮水换气期间物理减伤归零。AMZ-AC-02：第 1、2 回合保持 50% 物理减伤，第 3 回合浮水换气且当回合物理减伤降为 0%，第 4 回合恢复。结算按基准 × (1 − 减伤) 计算，取整方式文档未写。基准是展示用输入。</div>
        </div>
      </div>
      <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol22-doc-title-original>
        <div class="font-bold text-violet-300 text-[11px]">📄 VOL.22 文档标题（原文照录）</div>
          <div class="font-bold text-emerald-300 text-sm">亚马逊雨林动物与传说怪物图鉴指南（按场景分布）</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-3 text-xs" data-vol22-creature-entries>
        <div class="font-bold text-teal-300 text-sm">🌴 VOL.22 十大生物与传说条目：分类属性、场景定位、生态本领 / 传说特征、误区澄清 / 文化背景与游戏化设计参考（原文展示）</div>
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-3">
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">1. 电鳗 (Electric Eel)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 淡水鱼类（裸背电鳗目）</div>
            <div class="font-bold text-teal-100">场景定位：深水与缓流区隐匿者、电磁感知哨兵</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 电器官放电：拥有专门的电器官，分为弱电与强电模式。</div>
            <div class="pl-6 text-gray-300">· 弱电（侦测/交流）：用于在昏暗混浊水体中导航、探测周围环境与生物。</div>
            <div class="pl-6 text-gray-300">· 强电（捕猎/防卫）：强放电瞬间可达数百伏特，能击晕猎物或击退掠食者。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：认为电鳗是让整条河流持续带电的无限电源。</div>
            <div class="pl-3 text-gray-300">· 事实：需根据接触距离、接触介质与刺激程度判断风险。切勿触摸、抓捕或刺激电鳗。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：自带“电荷充能”状态，进入防御姿态时对近战攻击者施加反伤/麻痹判定；常态释放声呐波探隐。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">2. 食人鱼 (Piranha / 红腹食人鱼)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 脂鲤科淡水鱼</div>
            <div class="font-bold text-teal-100">场景定位：水域清道夫、群聚巡游怪</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 利齿与撕咬：下颌力量极大，牙齿呈三角形交错排列，极为锋利。</div>
            <div class="pl-3 text-gray-300">· 食性广泛：以鱼鳍、鱼肉、小鱼、落水昆虫为食，兼具积极的动物尸体清理（食腐）作用，也会摄食部分水生植物。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：“人畜一入水便在几秒内被群鱼啃成森森白骨”。</div>
            <div class="pl-3 text-gray-300">· 事实：大部分野外咬伤为单次防卫性咬击（多发生在护卵筑巢期或极度枯水期食物匮乏时），并非无差别嗜血追猎。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：群聚攻击、低生命值单位流血斩杀加成；在巢穴附近触发高警戒警戒圈。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">3. 巨骨舌鱼 (Arapaima / 巨龙)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 骨舌鱼目巨骨舌鱼科</div>
            <div class="font-bold text-teal-100">场景定位：古老巨型水怪、水体巡游霸主</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 庞大体型与坚甲：体长可达近 3 米，体表覆盖致密重叠的坚韧硬鳞，具有出色的天然防御。</div>
            <div class="pl-3 text-gray-300">· 鳔呼吸适应：能定期浮出水面吞咽空气呼吸，适应高温缺氧的泛滥洼地与死水湖。</div>
            <div class="pl-3 text-gray-300">· 吸入式捕食：以其他鱼类为主食，摄食时张开大口产生强力水流负压将猎物吸入口中。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：因外形近似“史前巨兽”而被传为专门袭击人类的水怪。</div>
            <div class="pl-3 text-gray-300">· 事实：主要以鱼类为食，厚重鳞片和庞大体型为生存适应，无主动猎人记录。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：高物理防御护甲、定期浮出水面的“换气破绽期”、大范围水流吸附控制技。</div>
            <div class="font-bold text-teal-100">## 场景二：水陆交界、浅滩与沼泽湿地（Margin Swamps &amp; Shallows）</div>
            <div class="font-bold text-teal-100">&gt; 场景特征：浅而缓慢的泥泞水流、红树林根系、草泽湿地。这里是两栖潜伏杀手的温床，陆地与水生生态在此高度重叠。</div>
            <div class="font-bold text-teal-100"></div>
            <div class="font-bold text-teal-100">[场景图示]</div>
            <div class="pl-6 text-gray-300">· [浅滩芦苇丛/泥潭]</div>
            <div class="pl-6 text-gray-300">· -------------------</div>
            <div class="pl-6 text-gray-300">· [绿森蚺] (水底潜伏/巨躯缠绕)</div>
            <div class="pl-6 text-gray-300">· [黑凯门鳄] (半潜巡视/雷霆伏击)</div>
            <div class="pl-6 text-gray-300">· ~~~~~~~~~~~~~~~~~~~</div>
            <div class="font-bold text-teal-100"></div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">4. 绿森蚺 (Green Anaconda)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 蚺科水蚺属</div>
            <div class="font-bold text-teal-100">场景定位：潜伏巨蟒、绞杀型伏击者</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 粗壮巨躯与水性：体型粗壮庞大，擅长在浅水泥沼中潜行与藏匿。</div>
            <div class="pl-3 text-gray-300">· 无毒绞杀：不含毒素，凭借强悍的躯体肌肉环环缠绕使猎物窒息并阻断血液循环，成体可捕食水豚甚至凯门鳄。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：电影中的狂暴巨蟒把人类当作日常主食一路追击吞食。</div>
            <div class="pl-3 text-gray-300">· 事实：可信的人类遭野生成年水蚺攻击吞食的记录极少。但因体型巨大，观察探索时必须留出安全距离，切忌围堵。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：隐匿伏击、单体高爆发控制（“死亡缠绕”持续压制与窒息伤害，需要队友打断）。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">5. 黑凯门鳄 (Black Caiman)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 短吻鳄科短吻鳄亚科</div>
            <div class="font-bold text-teal-100">场景定位：湿地顶级捕食者、岸线潜伏巨鳄</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 体型优势与暗色伪装：成年个体体长可超 5 米，暗黑色鳞甲在昏暗水流和夜色中具有极佳伪装效果。</div>
            <div class="pl-3 text-gray-300">· 强大咬合力与多变食谱：捕食鱼类、水龟、大型哺乳动物，甚至水豚与幼年水生掠食者。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：电影式的凶暴嗜血怪兽。</div>
            <div class="pl-3 text-gray-300">· 事实：体型巨大且具备确切的伤人记录，尤其在靠近巢穴、近岸浅水区时极具威胁，必须保持安全距离。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：“半潜伏”伪装姿态，出其不意发起冲刺撕咬；近身带有“死亡翻滚”撕裂流血效果。</div>
            <div class="font-bold text-teal-100">## 场景三：地面落叶层、灌木与密林树冠（Forest Floor &amp; Canopy）</div>
            <div class="font-bold text-teal-100">&gt; 场景特征：密不透风的雨林底层，堆积着厚重的湿润落叶与腐木；中层树干与顶层树冠阳光斑驳。微型毒物与顶尖猛兽在此共存。</div>
            <div class="font-bold text-teal-100"></div>
            <div class="font-bold text-teal-100">[场景图示]</div>
            <div class="text-gray-300">[树冠/林木上层]  --&gt; [美洲豹] (攀爬/高空扑杀)</div>
            <div class="text-gray-300">[低矮植物/落叶]  --&gt; [箭毒蛙] (警戒色/神经剧毒)</div>
            <div class="text-gray-300">[地表洞穴/落叶堆] --&gt; [巨人食鸟蛛] (地穴潜伏/刺激刚毛)</div>
            <div class="font-bold text-teal-100"></div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">6. 美洲豹 (Jaguar)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 猫科豹属</div>
            <div class="font-bold text-teal-100">场景定位：雨林全域霸主、暗影潜行刺客</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 全地形适应：身体结实，精通攀树与水下游泳，是水陆两栖的全能猛兽。</div>
            <div class="pl-3 text-gray-300">· 致命头骨咬合：捕猎主要依靠潜行接近与伏击，咬合力冠绝大型猫科，能直接咬碎龟甲与凯门鳄头骨。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：见人即扑杀的野蛮凶兽。</div>
            <div class="pl-3 text-gray-300">· 事实：对人保持戒心，攻击能力极强但极少主动跟踪捕食健康成年人。野外不可为拍摄或观察而步步紧逼。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：高敏捷潜行隐身、树冠/地面跳跃突袭、穿透护甲的“粉碎之咬”。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">7. 巨人食鸟蛛 (Goliath Bird-eating Spider)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 蛛形纲捕鸟蛛科</div>
            <div class="font-bold text-teal-100">场景定位：底层地穴伏击者、毒刺防御怪</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 巨大体躯与地穴栖居：足展可达近 28 厘米，日间隐于地面泥洞，夜间在厚重落叶堆中搜寻昆虫与小动物。</div>
            <div class="pl-3 text-gray-300">· 螯肢与踢毛防御：受到威胁时扬起前肢露出螯牙恐吓，并用后足踢出腹部带有倒钩与致敏成分的刺激性刚毛。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：“鸟类是其日常主食”、“触碰即暴毙”。</div>
            <div class="pl-3 text-gray-300">· 事实：“食鸟”多属偶发记录，其毒液对人类多为局部疼痛肿胀，但刚毛进入呼吸道或眼睛会引起剧烈过敏与刺痛。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：近身地穴陷阱、受到威胁时释放范围致盲与持续瘙痒/减速负面状态（踢毛）。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">8. 箭毒蛙 (Poison Dart Frog)</div>
            <div class="font-bold text-teal-100">分类属性：真实生物 / 两栖纲箭毒蛙科</div>
            <div class="font-bold text-teal-100">场景定位：微型致命毒物、活体警示标志</div>
            <div class="font-bold text-teal-100">生态本领与机制：</div>
            <div class="pl-3 text-gray-300">· 警戒色与皮肤毒素：体色鲜艳夺目（黄、蓝、红等亮丽色彩），皮肤分泌高活性生物碱毒素。</div>
            <div class="pl-3 text-gray-300">· 食物链毒素积累：野外毒性来自其摄食的特定蚂蚁、螨虫等有毒节肢动物。</div>
            <div class="font-bold text-teal-100">实际风险与误区澄清：</div>
            <div class="pl-3 text-gray-300">· 误区：“只要是彩色青蛙一碰就必死”。</div>
            <div class="pl-3 text-gray-300">· 事实：不同种类毒性悬殊，人工饲养个体甚至可能失去毒性。但野外难以肉眼分辨其毒性烈度，严禁徒手触摸。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 特性：体积极小难以命中、受击对反弹者施加高额叠加中毒 DOT（接触毒性）。</div>
            <div class="font-bold text-teal-100">## 场景四：密林禁区与远古迷域（Forbidden Canopy &amp; Mythic Depths）</div>
            <div class="font-bold text-teal-100">&gt; 场景特征：未被踏足的雨林腹地、古老原住民敬畏的圣地。这里流传着人与森林关系的古老寓言与超自然怪兽传说。</div>
            <div class="font-bold text-teal-100"></div>
            <div class="font-bold text-teal-100">[场景图示]</div>
            <div class="pl-6 text-gray-300">· [迷雾远古巨木]</div>
            <div class="pl-6 text-gray-300">· |</div>
            <div class="pl-3 text-gray-300">· [库鲁皮拉 Curupira]  --&gt; 反向脚印 / 迷失幻境 / 森林戒律</div>
            <div class="pl-6 text-gray-300">· |</div>
            <div class="pl-3 text-gray-300">· [马平瓜里 Mapinguari] --&gt; 腥臭恶风 / 腹生大嘴 / 巨爪重甲</div>
            <div class="font-bold text-teal-100"></div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">9. 马平瓜里 (Mapinguari)</div>
            <div class="font-bold text-teal-100">分类属性：民间传说 / 雨林远古凶兽（相传映射已灭绝的巨型地懒）</div>
            <div class="font-bold text-teal-100">场景定位：禁区巨兽、腹口咆哮精英怪</div>
            <div class="font-bold text-teal-100">传说特征与形象：</div>
            <div class="pl-3 text-gray-300">· 畸形怪异的肉身：身形高大如巨猿或古熊，浑身覆盖浓密粗硬长毛，力大无穷。</div>
            <div class="pl-3 text-gray-300">· 独眼与腹部巨口：头部生有可怖独眼，长臂利爪，最具标志性的是在腹部肚脐位置长有一张滴落粘液的血盆大口。</div>
            <div class="pl-3 text-gray-300">· 恶臭迷障：所到之处散发令人作呕窒息的腐败恶臭，甚至能令猎物眩晕瘫软。</div>
            <div class="font-bold text-teal-100">文化与现实背景：</div>
            <div class="pl-3 text-gray-300">· 民俗学者推测该传说可能源于远古人类对晚更新世巨型地懒（Megatherium 或 Mylodon）的集体记忆遗存，但切勿将其当成现存科学发现。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 定位：区域守门 Boss / 强力重装怪物。</div>
            <div class="pl-3 text-gray-300">· 招式：</div>
            <div class="pl-6 text-gray-300">· 恶臭风暴：大范围削弱敌方命中与攻击力。</div>
            <div class="pl-6 text-gray-300">· 腹口吞噬：腹部大嘴近距离强力吸扯撕咬，造成高额真实伤害。</div>
            <div class="pl-6 text-gray-300">· 厚皮长毛：极高钝击/穿刺抗性，需通过特定弱点（独眼/腹口内部）破防。</div>
          </div>
          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="font-bold text-white">10. 库鲁皮拉 (Curupira)</div>
            <div class="font-bold text-teal-100">分类属性：民间传说 / 森林守护灵与自然戒律者</div>
            <div class="font-bold text-teal-100">场景定位：森林迷踪守护神、惩戒型中立/敌对 NPC</div>
            <div class="font-bold text-teal-100">传说特征与形象：</div>
            <div class="pl-3 text-gray-300">· 红发赤足的森林孩童：外表多为一头火红卷发、身手矫健敏捷的原住民少年/孩童。</div>
            <div class="pl-3 text-gray-300">· 反向双脚 (Feet Backwards)：脚掌完全朝后生长。这使得任何跟随脚印追踪他的人都会走向完全相反的方向，在迷宫般的雨林中彻底迷失。</div>
            <div class="pl-3 text-gray-300">· 守护神使：常骑乘野猪穿行树林，会敲击树干测试树木是否能抵御即将到来的风暴。</div>
            <div class="font-bold text-teal-100">文化与现实背景：</div>
            <div class="pl-3 text-gray-300">· 并非单纯嗜杀的凶残怪物，而是雨林的守护神。他专门惩戒那些过度砍伐树木、猎杀怀胎动物、贪婪破坏平衡的人，体现了原住民对自然法则的敬畏。</div>
            <div class="font-bold text-teal-100">游戏化设计参考：</div>
            <div class="pl-3 text-gray-300">· 定位：奇遇守护者 / 场景机制怪（反规则机制）。</div>
            <div class="pl-3 text-gray-300">· 招式/机制：</div>
            <div class="pl-6 text-gray-300">· 迷踪步（反向印记）：使玩家的方向输入反转，或在小地图上制造虚假路径引导至荆棘陷阱。</div>
            <div class="pl-6 text-gray-300">· 自然惩戒：若玩家在当前区域过度清剿野生动物或采集资源，库鲁皮拉将会现身召唤林间兽潮进行压制惩罚。</div>
          </div>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.22 第 1～10 条原文逐条展示，共 10 条；传说条目的文化背景照录原文，不作为自然科学结论；游戏化数值以 §七 参数表为准。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol22-habitat-table-original>
        <div class="font-bold text-teal-300 text-sm">VOL.22 §七 四大雨林生境游戏化数值参数与状态机制表（原文照录）</div>
        <div class="text-gray-300">为将上述 8 种亚马逊真实动物与 2 大原住民传说生物接入游戏生态地图与《VOL.17 跨世界 500 Boss 与 1000 小怪考据总表》体系，以下定义各单位的生境遇敌权重、核心战斗状态机参数及跨卷考据编号映射：</div>
        <div tabindex="0" role="region" aria-label="数据表格：生态编号、生物/传说名称、所属生境层、定位与《VOL.17》映射" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">生态编号</th><th scope="col" class="py-1 pr-2">生物/传说名称</th><th scope="col" class="py-1 pr-2">所属生境层</th><th scope="col" class="py-1 pr-2">定位与《VOL.17》映射</th><th scope="col" class="py-1 pr-2">核心被动 / 触发条件</th><th scope="col" class="py-1 pr-2">标志性技能与数值效果</th><th scope="col" class="py-1 pr-2">弱点与生态反制手段</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-01</td><td class="py-1 pr-2">电鳗<br/><i>Electric Eel</i></td><td class="py-1 pr-2">场景一：深水河流与泛滥湖泊</td><td class="py-1 pr-2">精英哨兵<br/>映射 B0102（电鳗）</td><td class="py-1 pr-2">【弱电声呐】：每回合脉冲扫描，破除半径 6 格内所有敌方【隐匿/潜行】状态</td><td class="py-1 pr-2">【高压放电】：受近战物理攻击时 45% 概率触发反伤（雷属性 120 倍率）并附加 1 回合【麻痹】</td><td class="py-1 pr-2">绝缘装备、远程物理或土/木属性法术攻击（不触发近战导电反伤）</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-02</td><td class="py-1 pr-2">红腹食人鱼<br/><i>Piranha</i></td><td class="py-1 pr-2">场景一：深水河流与泛滥湖泊</td><td class="py-1 pr-2">群聚巡游怪（3~6 只编队）</td><td class="py-1 pr-2">【血腥嗅觉】：场上存在带有【流血】或 HP &lt; 30% 的目标时，行动速度（SPD）提升 35%</td><td class="py-1 pr-2">【交错撕咬】：单体物理连击；若目标已处于【流血】态，暴击率额外 +40%</td><td class="py-1 pr-2">仅在枯水期洼地或巢穴警戒圈内主动追击；使用群体雷/冰法术可快速驱散鱼群</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-03</td><td class="py-1 pr-2">巨骨舌鱼<br/><i>Arapaima</i></td><td class="py-1 pr-2">场景一：深水河流与泛滥湖泊</td><td class="py-1 pr-2">水体巨型重甲怪</td><td class="py-1 pr-2">【致密硬鳞】：常态物理减伤 +50%；每 3 回合必须执行一次【浮水换气】</td><td class="py-1 pr-2">【负压吞吸】：将全体前排拉拽至近身并造成水属性冲击；【浮水换气】期间物理减伤归零</td><td class="py-1 pr-2">抓住每 3 回合一次的【浮水换气】破绽窗口集中物理爆发</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-04</td><td class="py-1 pr-2">绿森蚺<br/><i>Green Anaconda</i></td><td class="py-1 pr-2">场景二：水陆浅滩与沼泽湿地</td><td class="py-1 pr-2">伏击控制精英<br/>映射 B0100（绿森蚺）</td><td class="py-1 pr-2">【泥沼潜伏】：开场自带【隐匿】，首回合伏击命中率 +50%</td><td class="py-1 pr-2">【无毒死亡缠绕】：单体压制控制（无法行动，每回合损失 18% 最大 HP 的窒息伤害，不含毒素）</td><td class="py-1 pr-2">缠绕期间对绿森蚺造成单次超过其 8% 最大 HP 的重击即可强制打断解救队友</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-05</td><td class="py-1 pr-2">黑凯门鳄<br/><i>Black Caiman</i></td><td class="py-1 pr-2">场景二：水陆浅滩与沼泽湿地</td><td class="py-1 pr-2">湿地顶级捕食者<br/>（参考 B0096/B0097 鳄类）</td><td class="py-1 pr-2">【暗鳞半潜】：夜间或浅水格内闪避率 +25%，靠近巢穴 4 格内必定先制攻击</td><td class="py-1 pr-2">【死亡翻滚】：高倍率单体咬合（无视 25% 护甲）并附加 3 回合重度【撕裂流血】</td><td class="py-1 pr-2">火/光属性照明可破除【暗鳞半潜】加成；保持岸线安全距离远程消耗</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-06</td><td class="py-1 pr-2">美洲豹<br/><i>Jaguar</i></td><td class="py-1 pr-2">场景三：地面落叶层与树冠</td><td class="py-1 pr-2">区域霸主 / 刺客首领<br/>映射 B0085（美洲豹）</td><td class="py-1 pr-2">【水陆树三栖】：无视水域、沼泽与林冠高低差移动惩罚</td><td class="py-1 pr-2">【颅骨粉碎之咬】：从树冠隐身跃下，对单体造成 220% 穿甲物理伤害（无视护盾/龟甲类防御增益）</td><td class="py-1 pr-2">布置地面陷阱或使用声呐/照明技能提前破除其树冠潜行态</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-07</td><td class="py-1 pr-2">巨人食鸟蛛<br/><i>Goliath Spider</i></td><td class="py-1 pr-2">场景三：地面落叶层与树冠</td><td class="py-1 pr-2">地穴陷阱怪</td><td class="py-1 pr-2">【泥洞伏击】：夜间活跃度（攻击/速度）提升 20%；日间缩入地穴防御翻倍</td><td class="py-1 pr-2">【刺激刚毛踢射】：受威胁时对扇形范围释放倒钩刚毛，附加 2 回合【致盲（命中-40%）】与【过敏减速】</td><td class="py-1 pr-2">佩戴面罩/护目镜饰品可完全免疫【刺激刚毛】的致盲与过敏效果</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-08</td><td class="py-1 pr-2">箭毒蛙<br/><i>Poison Dart Frog</i></td><td class="py-1 pr-2">场景三：地面落叶层与树冠</td><td class="py-1 pr-2">微型警戒毒物</td><td class="py-1 pr-2">【警戒色皮肤生物碱】：体型微型（物理闪避 +40%）；任何徒手/近战接触攻击者必定染毒</td><td class="py-1 pr-2">【生物碱反噬】：近战攻击箭毒蛙的单位叠加 1 层【神经剧毒】（每层每回合扣除 8% HP，最高 3 层）</td><td class="py-1 pr-2">严禁徒手或近战搏击；使用非接触式魔法或远程投射物可无伤清除</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-09</td><td class="py-1 pr-2">马平瓜里<br/><i>Mapinguari</i></td><td class="py-1 pr-2">场景四：密林禁区与远古迷域</td><td class="py-1 pr-2">禁区守门 Boss<br/>原型映射 B0077（大地懒）</td><td class="py-1 pr-2">【厚皮长毛】：正面钝击与穿刺伤害减免 65%；仅【独眼】与【腹部巨口】为有效弱点</td><td class="py-1 pr-2">【腐臭恶风】：全场命中率与攻击力 -25%；【腹口吞噬】：腹部巨口张开时造成高额真实伤害</td><td class="py-1 pr-2">在其施放【腹口吞噬】张开腹部大口或露出独眼破绽时，集中攻击弱点触发破防瘫痪</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-10</td><td class="py-1 pr-2">库鲁皮拉<br/><i>Curupira</i></td><td class="py-1 pr-2">场景四：密林禁区与远古迷域</td><td class="py-1 pr-2">森林守护灵 / 戒律机制 Boss</td><td class="py-1 pr-2">【自然戒律】：默认处于中立观察态；仅当区域生态破坏值 Eco_Damage &gt;= 100 时转入敌对惩戒态</td><td class="py-1 pr-2">【反向脚印迷踪】：反转玩家十字键移动方向 15 秒并混淆小地图路径；【林间兽潮】：召唤野猪与雨林百兽协战</td><td class="py-1 pr-2">遵守雨林生态戒律（不滥砍林木、不猎杀带幼崽动物）即可保持中立甚至获得其指路赐福</td></tr>
          </tbody></table></div>
        <div class="text-gray-400 italic">官网十大生境卡与误区栏对照见本卷 九。那是卡片陈列，不替代本表，也不把台上「现实中…」写成已核验的自然科学结论。游戏数值仍以本表为准。</div>
        <div class="text-[10px] text-gray-500">按 VOL.22 §七 原文照录；上方十大条目卡为台上陈列，不替代本表。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol22-scene-intros>
        <div class="font-bold text-emerald-300 text-sm">🌴 VOL.22 图鉴指南导语与四大生境场景特征、场景图示（原文展示）</div>
        <div class="text-gray-400 italic">本文档基于亚马逊 8 种真实动物与 2 大民间传说整理，结合其生活生态、习性机制与文化背景，按照雨林四大生境场景（河流/深水湖泊、水陆浅滩与湿地、地面落叶层与低矮灌木、雨林林冠与林间迷域）进行场景化归档与展示。可作为游戏生态地图构建、区域怪兽设计、遇敌机制与图鉴系统的参考资料。</div>
        <div class="font-bold text-emerald-200 text-[11px]">场景一：深水河流与泛滥湖泊（Deep Waters &amp; Flood Lakes）</div>
        <div class="text-gray-300">场景特征：缓流水域、雨林主干支流、季节性泛滥湖泊。水质浑浊或富含腐殖质，潜伏着凭借特殊感官或庞大体量主宰水域的古老生物。</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">[场景图示]
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~ 水面
      [电鳗] (感知/电击区)
   &lt;&gt;&lt;   &lt;&gt;&lt; [食人鱼群] (撕咬/食腐)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
 [巨骨舌鱼] (底层游弋/浮水换气)
============================= 河床</pre>
        <div class="font-bold text-emerald-200 text-[11px]">场景二：水陆交界、浅滩与沼泽湿地（Margin Swamps &amp; Shallows）</div>
        <div class="text-gray-300">场景特征：浅而缓慢的泥泞水流、红树林根系、草泽湿地。这里是两栖潜伏杀手的温床，陆地与水生生态在此高度重叠。</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">[场景图示]
       [浅滩芦苇丛/泥潭]
     -------------------
     [绿森蚺] (水底潜伏/巨躯缠绕)
     [黑凯门鳄] (半潜巡视/雷霆伏击)
     ~~~~~~~~~~~~~~~~~~~</pre>
        <div class="font-bold text-emerald-200 text-[11px]">场景三：地面落叶层、灌木与密林树冠（Forest Floor &amp; Canopy）</div>
        <div class="text-gray-300">场景特征：密不透风的雨林底层，堆积着厚重的湿润落叶与腐木；中层树干与顶层树冠阳光斑驳。微型毒物与顶尖猛兽在此共存。</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">[场景图示]
 [树冠/林木上层]  --&gt; [美洲豹] (攀爬/高空扑杀)
 [低矮植物/落叶]  --&gt; [箭毒蛙] (警戒色/神经剧毒)
 [地表洞穴/落叶堆] --&gt; [巨人食鸟蛛] (地穴潜伏/刺激刚毛)</pre>
        <div class="font-bold text-emerald-200 text-[11px]">场景四：密林禁区与远古迷域（Forbidden Canopy &amp; Mythic Depths）</div>
        <div class="text-gray-300">场景特征：未被踏足的雨林腹地、古老原住民敬畏的圣地。这里流传着人与森林关系的古老寓言与超自然怪兽传说。</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">[场景图示]
        [迷雾远古巨木]
             |
   [库鲁皮拉 Curupira]  --&gt; 反向脚印 / 迷失幻境 / 森林戒律
             |
   [马平瓜里 Mapinguari] --&gt; 腥臭恶风 / 腹生大嘴 / 巨爪重甲</pre>
        <div class="text-[10px] text-gray-500">按 VOL.22 文首导语与场景一～场景四的场景特征、场景图示原文展示；场景图示为原文 ASCII 示意照录。各生物条目与 §七 参数表见本工坊其他区块。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol22-summary-sources>
        <div class="font-bold text-lime-300 text-sm">🌴 VOL.22 §五 场景遇敌与特征汇总矩阵 &amp; §六 参考资料与溯源链接（原文展示）</div>
        <div class="font-bold text-lime-200 text-[11px]">§五 场景遇敌与特征汇总矩阵</div>
        <div tabindex="0" role="region" aria-label="数据表格：场景划分、生物/传说怪物、真实/传说、核心生态武器/本领" class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-lime-200 border-b border-slate-700">
                <th scope="col" class="py-1 pr-2">场景划分</th>
                <th scope="col" class="py-1 pr-2">生物/传说怪物</th>
                <th scope="col" class="py-1 pr-2">真实/传说</th>
                <th scope="col" class="py-1 pr-2">核心生态武器/本领</th>
                <th scope="col" class="py-1 pr-2">危险评级</th>
                <th scope="col" class="py-1 pr-2">电影误区 vs 现实事实</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">深水与湖泊</td>
                <td class="py-1 pr-2">电鳗</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">弱电感知、强电数百伏击晕</td>
                <td class="py-1 pr-2">★★★☆☆</td>
                <td class="py-1 pr-2">误以为通电整条河；实为近距离自卫与捕食</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">深水与湖泊</td>
                <td class="py-1 pr-2">食人鱼</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">锋利三角形牙齿、群聚撕咬食腐</td>
                <td class="py-1 pr-2">★★☆☆☆</td>
                <td class="py-1 pr-2">误以为几秒啃成白骨；实多为偶发自卫单次咬伤</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">深水与湖泊</td>
                <td class="py-1 pr-2">巨骨舌鱼</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">厚重鳞甲、吸入式捕食、浮水换气</td>
                <td class="py-1 pr-2">★★☆☆☆</td>
                <td class="py-1 pr-2">误以为史前水怪吃人；实为食鱼巨鱼无主动伤人</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">浅滩与沼泽</td>
                <td class="py-1 pr-2">绿森蚺</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">水底潜行、肌肉粗壮绞杀窒息</td>
                <td class="py-1 pr-2">★★★★☆</td>
                <td class="py-1 pr-2">误以为沿途追吞人类；实为可信伤人吞人记录极少</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">浅滩与沼泽</td>
                <td class="py-1 pr-2">黑凯门鳄</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">暗色伪装、超过 5 米巨躯、强咬合</td>
                <td class="py-1 pr-2">★★★★★</td>
                <td class="py-1 pr-2">误以为电影无脑嗜血；实为岸边与巢穴极度危险需敬畏</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">密林与灌木</td>
                <td class="py-1 pr-2">美洲豹</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">水陆树三栖、潜行伏击、咬穿头骨</td>
                <td class="py-1 pr-2">★★★★★</td>
                <td class="py-1 pr-2">误以为见人就猎杀；实为高智能猫科，保持安全距离</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">密林与灌木</td>
                <td class="py-1 pr-2">巨人食鸟蛛</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">地穴伏击、螯牙恐吓、腹部刺激刚毛</td>
                <td class="py-1 pr-2">★★☆☆☆</td>
                <td class="py-1 pr-2">误以为鸟类为主食见即死；实为踢毛刺激过敏为主</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">密林与灌木</td>
                <td class="py-1 pr-2">箭毒蛙</td>
                <td class="py-1 pr-2">真实</td>
                <td class="py-1 pr-2">警戒色、皮肤分泌神经生物碱毒素</td>
                <td class="py-1 pr-2">★★★☆☆</td>
                <td class="py-1 pr-2">误以为碰触即死；实为食性积累毒性且品类悬殊</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">远古禁区</td>
                <td class="py-1 pr-2">马平瓜里</td>
                <td class="py-1 pr-2">传说</td>
                <td class="py-1 pr-2">浓密长毛、独眼利爪、腹生巨口、恶臭</td>
                <td class="py-1 pr-2">★★★★★</td>
                <td class="py-1 pr-2">远古巨型地懒传闻映射；非现代生物学实体</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">远古禁区</td>
                <td class="py-1 pr-2">库鲁皮拉</td>
                <td class="py-1 pr-2">传说</td>
                <td class="py-1 pr-2">红发反向脚印、林间迷踪、守护戒律</td>
                <td class="py-1 pr-2">★★★★☆</td>
                <td class="py-1 pr-2">守护自然惩戒贪婪之神；非食人凶兽，展现自然敬畏</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="font-bold text-lime-200 text-[11px]">§六 参考资料与溯源链接</div>
        <ol class="space-y-0.5 text-[11px] text-gray-300">
          <li>1. 亚马逊地理与生态背景：WWF · The Amazon <a href="https://www.wwf.org.uk/learn/places/amazon" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://www.wwf.org.uk/learn/places/amazon</a></li>
          <li>2. 绿森蚺：史密森尼国家动物园 · Green anaconda <a href="https://nationalzoo.si.edu/animals/green-anaconda" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://nationalzoo.si.edu/animals/green-anaconda</a></li>
          <li>3. 黑凯门鳄：IUCN 鳄类专家组 · Caimans <a href="https://www.iucncsg.org/pages/Caimans" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://www.iucncsg.org/pages/Caimans</a></li>
          <li>4. 美洲豹：圣迭戈动物园 · Jaguar <a href="https://animals.sandiegozoo.org/animals/jaguar" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://animals.sandiegozoo.org/animals/jaguar</a></li>
          <li>5. 电鳗：史密森尼国家动物园 · Electric eel <a href="https://nationalzoo.si.edu/animals/electric-eel" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://nationalzoo.si.edu/animals/electric-eel</a></li>
          <li>6. 红腹食人鱼：史密森尼国家动物园 · Red-bellied piranha <a href="https://nationalzoo.si.edu/animals/red-bellied-piranha" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://nationalzoo.si.edu/animals/red-bellied-piranha</a></li>
          <li>7. 巨骨舌鱼：史密森尼国家动物园 · Creature Feature 2024 <a href="https://nationalzoo.si.edu/animals/news/creature-feature-meet-freshwater-giant-arapaima" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://nationalzoo.si.edu/animals/news/creature-feature-meet-freshwater-giant-arapaima</a></li>
          <li>8. 巨人食鸟蛛：圣迭戈动物园 · Goliath bird-eating spider <a href="https://sdzwildlifeexplorers.org/animals/goliath-bird-eating-spider" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://sdzwildlifeexplorers.org/animals/goliath-bird-eating-spider</a></li>
          <li>9. 箭毒蛙：史密森尼国家动物园 · Poison frogs <a href="https://nationalzoo.si.edu/animals/poison-frogs" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://nationalzoo.si.edu/animals/poison-frogs</a></li>
          <li>10. 马平瓜里传说：MultiRio · Mapinguari <a href="https://multi.rio/index.php/conteudo-geral/13067-mapinguari" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://multi.rio/index.php/conteudo-geral/13067-mapinguari</a></li>
          <li>11. 库鲁皮拉传说：MultiRio · Curupira <a href="https://multi.rio/index.php/conteudo-geral/13064-curupira" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://multi.rio/index.php/conteudo-geral/13064-curupira</a></li>
          <li>12. 食人鱼伤人模式：Haddad &amp; Sazima · Piranha Attacks on Humans in Southeast Brazil 2003 <a href="https://journals.sagepub.com/doi/10.1580/1080-6032(2003)14%5B249:PAOHIS%5D2.0.CO;2" target="_blank" rel="noopener noreferrer" class="text-lime-300 underline break-all">https://journals.sagepub.com/doi/10.1580/1080-6032(2003)14%5B249:PAOHIS%5D2.0.CO;2</a></li>
        </ol>
        <div class="text-[10px] text-gray-500">按 VOL.22 §五 / §六 原文展示；误区栏是设计要求的展示栏，不代表已完成外部科学核验。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol22-eco-state-acceptance>
        <div class="font-bold text-lime-300 text-sm">🌿 VOL.22 §8.1 生态戒律状态机图与 §8.2 验收标准（原文展示）</div>
        <div class="font-bold text-lime-200 text-[11px]">§8.1 亚马逊雨林「生态破坏值 (Eco_Damage)」与库鲁皮拉触发状态机图（原文照录）</div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">stateDiagram-v2
    [*] --&gt; Harmony: 进入雨林生态区 (Eco_Damage = 0)
    Harmony --&gt; Warning: 过度采伐/猎杀幼兽 (50 &lt;= Eco_Damage &lt; 100)
    Warning --&gt; Harmony: 停止采伐并随时间自然恢复 / 植树献祭
    Warning --&gt; Curupira_Punish: 贪婪破坏突破阈值 (Eco_Damage &gt;= 100)
    Curupira_Punish --&gt; Lost_In_Forest: 触发【反向脚印迷踪】与【林间兽潮】
    Lost_In_Forest --&gt; Harmony: 承受自然惩戒或缴纳生态赎罪贡品后重置 (Eco_Damage = 0)</pre>
        <div class="text-gray-400 italic">官网 Eco_Damage 滑杆对照见本卷 九。那是阈值标签，不是雨林探索或战斗运行时，也不能写成 AMZ-AC-04 已在引擎通过。</div>
        <div class="font-bold text-lime-200 text-[11px]">§8.2 验收标准（Acceptance Criteria）</div>
        <ul class="space-y-1 text-gray-300">
          <li>AMZ-AC-01（科学事实与考据红线）：图鉴 UI 与怪物百科中必须保留每一种真实动物的“电影误区 vs 现实事实”对照栏（如食人鱼并非几秒啃成白骨、电鳗并非令整条河持续带电、绿森蚺无毒且极少主动吞食人类），严禁将真实保护动物描述为“天生嗜血邪恶怪兽”。</li>
          <li>AMZ-AC-02（巨骨舌鱼换气破绽循环）：AMZ-03 巨骨舌鱼在战斗中第 1、2 回合保持 50% 物理减伤，第 3 回合强制执行【浮水换气】动作且当回合物理减伤降为 0%，第 4 回合恢复硬鳞减伤，循环往复。</li>
          <li>AMZ-AC-03（箭毒蛙接触毒性判定）：使用近战武器或徒手攻击 AMZ-08 箭毒蛙时必定触发皮肤生物碱反噬叠加【神经剧毒】；使用弓箭、投掷或魔法等非接触攻击时不得触发接触中毒。</li>
          <li>AMZ-AC-04（库鲁皮拉中立与惩戒切换）：当玩家在雨林区域的 Eco_Damage &lt; 100 时，AMZ-10 库鲁皮拉保持非敌对状态，不可被恶意锁血击杀；当 Eco_Damage &gt;= 100 时自动切入迷踪惩戒事件并施加方向反转 Debuff。</li>
        </ul>
        <div class="text-gray-400 italic">官网页签虽列出 AMZ-AC-01～04，对照见 九：换气与接触毒只是滑杆/下拉演示，误区栏是文案展示，不能写成验收已通过。</div>
        <div class="text-[10px] text-gray-500">按 VOL.22 §8.1 mermaid 源码与 §8.2 原文展示；AMZ-AC-01～04 是验收清单，展示不代表已通过。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol22-portal-section9-original>
          <div class="font-bold text-cyan-100 text-[11px]">九、门户站点对照：雨林生境卡、误区栏与戒律阈值（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网魔物页工坊（v2.2.370，#vol22-amazon-ecology-studio）对照本卷第七、八节。它是十张说明卡、Eco_Damage 滑杆，以及回合/攻击方式下拉，<strong class="text-gray-100">不是</strong>遇敌、战斗或雨林探索运行时。页签写着 AMZ-AC-01～04，<strong class="text-gray-100">不能</strong>据此写成验收已通过。<br><strong class="text-gray-100">口径必须分开</strong>：第七节是<strong class="text-gray-100">游戏化</strong>数值与状态；第五、六节的「电影误区 vs 现实事实」及参考文献是设计要求（AMZ-AC-01）要在图鉴里展示的对照栏。本批<strong class="text-gray-100">没有</strong>对外部资料做核验，不得把台上 factCheck 写成已经证实的自然科学结论。马平瓜里、库鲁皮拉是传说单位，不是真实动物条目。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/monsters#vol22-amazon-ecology-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/MonstersView.vue（vol22AmazonCreatures / simCurupiraState / simArapaimaTurn / simFrogAttackType）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">9.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="数据表格：合同、官网行为、说明" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">合同</th><th scope="col" class="py-1 pr-2">官网行为</th><th scope="col" class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">第七节 AMZ-01～10</td><td class="py-1 pr-2">十个编号、名称、生境与主要被动/技能数值可对上（如电鳗 45% / 120 倍率反伤、绿森蚺无毒缠绕 18% 与 &gt;8% 打断、美洲豹 220% 穿甲、马平瓜里减伤 65%）</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复十行表</strong>。VOL.17 映射只在有编号的卡片上写作 B0102 / B0100 / B0096/0097 / B0085 / B0077，本批不展开也不重核这些 ID。黑凯门鳄卡未写「靠近巢穴 4 格必定先制」。现已在黑凯门鳄被动栏补上「靠近巢穴 4 格内必定先制攻击」。食人鱼「仅在枯水期洼地或巢穴警戒圈主动追击」出现在总表反制列，卡片技能未写，却写进了误区栏的「现实中」一句。现已在食人鱼技能栏补上「仅在枯水期洼地或巢穴警戒圈内主动追击；使用群体雷/冰法术可快速驱散鱼群」，误区栏原文不改，不得把游戏反制条件当成自然事实。箭毒蛙「最高 3 层」未在推演里逐层演示</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-AC-01 误区对照栏</td><td class="py-1 pr-2">十张卡都有「误区辟谣」文案，覆盖电鳗整河带电、食人鱼几秒白骨、绿森蚺无毒且极少追吞人类等与第八节举例相近的句子</td><td class="py-1 pr-2">这是设计要求的展示栏，不是本批对现实世界的鉴定。美洲豹卡额外写「可咬穿龟甲与鳄鱼头骨」，第五节/第七节没有这句。箭毒蛙卡把食性积累写成「有毒蚁螨」，第五节只说「食性积累且品类悬殊」。马平瓜里卡复述地懒记忆说，但正文要求「切勿当成现存科学发现」，台上未写这句限制。现已在马平瓜里误区栏补上「但切勿将其当成现存科学发现」。上述多出或改写的句子一律不升级为已验证事实</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">8.1 Eco_Damage 三档</td><td class="py-1 pr-2">默认 35 为 Harmony；50～99 为 Warning（敲击树干警示，可停止采伐或植树献祭回落）；&gt;= 100 为惩戒并写上反向脚印 15 秒与林间兽潮</td><td class="py-1 pr-2">滑杆 0～140（步进 5）、读数写成 n / 100 只是台上范围。步进 5 故 49、99 无法录入；格子上 45 仍为和谐、50 警告、95 警告、100 惩戒，不得把步进写成新阈值。&gt;= 100 把 Curupira_Punish 与 Lost_In_Forest 合成一档，没有分步推进，也没有缴贡或受惩后重置的交互。现于状态说明下方加按钮：直接录入 45 / 49 / 50 / 95 / 99 / 100；Warning 下「停止采伐并随时间自然恢复 / 植树献祭」回 Harmony；&gt;= 100 时依次「进入 Curupira_Punish」「触发反向脚印迷踪与林间兽潮」，再「承受自然惩戒」或「缴纳生态赎罪贡品」重置 Eco_Damage = 0。回落数值文档未给出，未取数。AMZ-AC-04 要求 &lt; 100 全程非敌对且不可恶意锁血；台上只在 Harmony 文案写了不可锁血，警告态未写，但没有把 50～99 标成敌对。现已在警告态文案补上「Eco_Damage &lt; 100 时库鲁皮拉保持非敌对状态，不可被恶意锁血击杀」；十大条目卡之后按 §七 原文照录四大雨林生境游戏化数值参数与状态机制表（AMZ-01～AMZ-10）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-AC-02 换气循环</td><td class="py-1 pr-2">默认第 3 回合；回合 % 3 == 0 显示减伤 0%，其余显示 +50%</td><td class="py-1 pr-2">第 1、2、4 回合的显示与第八节循环一致。回合滑杆 1～9 不是战斗时长合同。原没有实际攻击结算。现于叠层推演下方加物理攻击结算推演：展示用基准伤害，「常态物理攻击」按减伤 50% 结算，「浮水换气期间物理攻击」按减伤 0% 结算。取整方式未写</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-AC-03 接触毒</td><td class="py-1 pr-2">近战/徒手显示叠加 1 层神经剧毒（每回合 -8% HP）；弓箭/投掷或魔法显示 0 层</td><td class="py-1 pr-2">与「接触才中毒、非接触不中毒」方向一致，但只是下拉标签，原没有伤害结算，也没有叠到 3 层的演示。现于验算下方加叠层推演：近战 / 徒手每次叠加 1 层，最高 3 层；非接触不叠层；「经过 1 回合」按层数 × 8% 扣除攻击者 HP（百分比）。中毒持续时间未写，不设</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">9.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="数据表格：对象、出处、当前状态" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">对象</th><th scope="col" class="py-1 pr-2">出处</th><th scope="col" class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">把误区栏当成已完成的外部科学核验</td><td class="py-1 pr-2">AMZ-AC-01、第五节、第六节文献列表</td><td class="py-1 pr-2">禁止。展示不等于已验证。现于亚马逊工坊末尾按 §五 / §六 原文加场景遇敌与特征汇总矩阵和 12 条参考资料与溯源链接；并在 §五 汇总矩阵之前按文首导语与场景一～场景四原文加四大生境的场景特征与场景图示（ASCII 示意照录）；并在四大生境场景卡之前按第 1～10 条原文逐条加十大生物与传说条目（分类属性、场景定位、生态本领 / 传说特征、误区澄清 / 文化背景与游戏化设计参考）；现于 §五 / §六 原文卡之后按 §8.1 mermaid 源码原文照录生态戒律状态机图，并按 §8.2 原文加 AMZ-AC-01～04 验收标准，展示不代表已通过</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页跨界索引、游荡首领缩放、AI/掉落等其他工坊</td><td class="py-1 pr-2">#cross-world-index-studio 及后续区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在第 214 行结束）</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">9.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="数据表格：编号、验收项、判定方式（针对官网亚马逊工坊，不是引擎，亦不把误区栏当作已核验事实）" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">验收项</th><th scope="col" class="py-1 pr-2">判定方式（针对官网亚马逊工坊，不是引擎，亦不把误区栏当作已核验事实）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-PORTAL-01</td><td class="py-1 pr-2">十张卡覆盖 AMZ-01～10 的编号与主要游戏数值</td><td class="py-1 pr-2">十个编号均在；不以本页复制或替代第七节总表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-PORTAL-02</td><td class="py-1 pr-2">Eco_Damage 三档标签与 8.1 阈值方向一致</td><td class="py-1 pr-2">合同分界仍是 0～49 / 50～99 / &gt;=100（和谐 / 警告 / 惩戒），&lt; 100 未标成敌对。台上滑杆 0～140、步进 5，默认 35 为和谐；45 和谐、50 警告、95 警告、100 惩戒。49 与 99 无法录入，不得把步进写成新阈值。没有贡品重置交互</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">AMZ-PORTAL-03</td><td class="py-1 pr-2">换气与接触毒的显示规则可对上 AMZ-AC-02 / 03</td><td class="py-1 pr-2">第 3、6、9 回合显示换气破绽；仅近战显示中毒。这不是战斗运行时验收</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.22 §九～§9.3 原文照录；门户对照说明，展示不代表验收已通过。</div>
      </div>
    </div>

    <!-- 已击败首领全域游荡遭遇与强度缩放测算工作台 (基于桌面 Godot roaming_boss_rules.json 实机规范) -->
    <div class="bg-gradient-to-br from-[#121626]/95 via-[#1a1c33]/90 to-[#0e1424]/95 border border-amber-500/40 p-4 sm:p-5 rounded-2xl shadow-2xl space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-amber-500/20 pb-3">
        <div class="flex items-center gap-2">
          <span class="text-2xl">⚡</span>
          <div>
            <div class="flex items-center gap-2">
              <h2 class="text-base sm:text-lg font-bold text-amber-300">首领全域游荡遭遇与强度缩放工作台 (Roaming Boss Studio)</h2>
              <n-tag size="tiny" type="warning" round>Godot 实机规则对齐</n-tag>
            </div>
            <p class="text-xs text-gray-400">基于 <code>roaming_boss_rules.json</code>：已击败首领可在已解锁地区遭遇，属性与奖励按原模板无损一次性缩放（严禁递推叠乘）</p>
          </div>
        </div>
        <div class="flex items-center gap-2">
          <n-button :aria-expanded="showRoamingStudio" aria-controls="monsters-roaming-studio-panel" size="tiny" secondary :type="showRoamingStudio ? 'warning' : 'default'" @click="showRoamingStudio = !showRoamingStudio">
            {{ showRoamingStudio ? '收起测算台 ⌃' : '展开测算台 ⌄' }}
          </n-button>
        </div>
      </div>

      <div v-show="showRoamingStudio" id="monsters-roaming-studio-panel" class="space-y-4">
        <!-- 控制面板 -->
        <div class="grid grid-cols-1 md:grid-cols-4 gap-4 bg-slate-900/60 p-3.5 rounded-xl border border-slate-800">
          <!-- 选择首领 -->
          <div>
            <label for="monsters-selected-roaming-boss-id" class="text-xs font-bold text-gray-300 block mb-1.5">🎯 目标首领模板:</label>
            <n-select id="monsters-selected-roaming-boss-id" name="monsters-selected-roaming-boss-id" v-control-id v-control-label="'目标首领模板'"
              v-model:value="selectedRoamingBossId"
              :options="roamingBossOptions"
              size="small"
            />
            <div class="text-[10px] text-gray-500 mt-1 flex items-center justify-between">
              <span>基准等级: Lv.{{ selectedRoamingBoss.baseLevel }}</span>
              <span>出没: {{ selectedRoamingBoss.location }}</span>
            </div>
          </div>

          <!-- 地区等级基准 -->
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <label for="monsters-area-min-level" class="text-xs font-bold text-gray-300">🗺️ 遭遇地区最低等级:</label>
              <span class="text-xs font-mono font-bold text-amber-400">Lv.{{ areaMinLevel }}</span>
            </div>
            <n-slider id="monsters-area-min-level" name="monsters-area-min-level" v-control-id v-control-label="'遭遇地区最低等级'" v-model:value="areaMinLevel" :min="1" :max="80" :step="1" />
            <div class="text-[10px] text-gray-500 mt-1">区域下限等级区间 (1~80)</div>
          </div>

          <!-- 首领加成等级 -->
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <label for="monsters-roaming-bonus-level" class="text-xs font-bold text-gray-300">🎖️ 首领浮动加成 (level_bonus):</label>
              <span class="text-xs font-mono font-bold text-cyan-400">+{{ roamingBonusLevel }} 级</span>
            </div>
            <n-slider id="monsters-roaming-bonus-level" name="monsters-roaming-bonus-level" v-control-id v-control-label="'首领浮动加成 (level_bonus)'" v-model:value="roamingBonusLevel" :min="3" :max="5" :step="1" />
            <div class="text-[10px] text-gray-500 mt-1">规范常数 [3, 5] 随机浮动</div>
          </div>

          <!-- 漫游行走步数/像素 -->
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <label for="monsters-travel-pixels" class="text-xs font-bold text-gray-300">🚶 漫游行走步长 (像素):</label>
              <span class="text-xs font-mono font-bold text-emerald-400">{{ travelPixels }} px</span>
            </div>
            <n-slider id="monsters-travel-pixels" name="monsters-travel-pixels" v-control-id v-control-label="'漫游行走步长 (像素)'" v-model:value="travelPixels" :min="0" :max="5120" :step="320" />
            <div class="text-[10px] text-gray-500 mt-1">每 640px 触发 25% 概率检定</div>
          </div>
        </div>

        <!-- 动态测算指标面板 -->
        <div class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-6 gap-3">
          <!-- 判定概率 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-amber-500/30 text-center">
            <div class="text-[10px] text-gray-400">遭遇检定 / 综合概率</div>
            <div class="text-base font-extrabold text-amber-300 font-mono my-0.5">{{ roamingRolls }} 次 / {{ roamingEncounterRate.toFixed(1) }}%</div>
            <div class="text-[10px] text-gray-500">25% 每 640px</div>
          </div>

          <!-- 缩放等级 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-cyan-500/30 text-center">
            <div class="text-[10px] text-gray-400">动态生成等级 (Level)</div>
            <div class="text-base font-extrabold text-cyan-300 font-mono my-0.5">Lv.{{ scaledBossStats.level }}</div>
            <div class="text-[10px] text-gray-500">膨胀因子 ×{{ scaledBossStats.scaleMultiplier }}</div>
          </div>

          <!-- 动态生命值 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-rose-500/30 text-center">
            <div class="text-[10px] text-gray-400">缩放后 HP (1.3次幂)</div>
            <div class="text-base font-extrabold text-rose-300 font-mono my-0.5">{{ scaledBossStats.hp.toLocaleString() }}</div>
            <div class="text-[10px] text-gray-500">原基准: {{ selectedRoamingBoss.baseHp }}</div>
          </div>

          <!-- 动态速度 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-emerald-500/30 text-center">
            <div class="text-[10px] text-gray-400">行动速度 (0.35次幂)</div>
            <div class="text-base font-extrabold text-emerald-300 font-mono my-0.5">{{ scaledBossStats.speed }}</div>
            <div class="text-[10px] text-gray-500">原基准: {{ selectedRoamingBoss.baseSpeed }}</div>
          </div>

          <!-- 奖励 EXP / 金币 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-yellow-500/30 text-center">
            <div class="text-[10px] text-gray-400">战胜奖励 (1.3次幂)</div>
            <div class="text-xs font-bold text-yellow-300 font-mono my-0.5">{{ scaledBossStats.exp }} 经验 / {{ scaledBossStats.gold }}G</div>
            <div class="text-[10px] text-gray-500">AP 点数: +{{ scaledBossStats.ap }}</div>
          </div>

          <!-- 阵型伴生规模 -->
          <div class="p-3 rounded-xl bg-slate-950/80 border border-purple-500/30 text-center">
            <div class="text-[10px] text-gray-400">阵型编制与随从</div>
            <div class="text-xs font-bold text-purple-300 font-mono my-0.5">{{ scaledBossStats.bossCountRange }}</div>
            <div class="text-[10px] text-gray-500">{{ scaledBossStats.minionsRange }}</div>
          </div>
        </div>

        <!-- 架构硬核铁律条约 -->
        <div class="p-3 rounded-xl bg-amber-950/20 border border-amber-600/30 flex items-start gap-2 text-xs">
          <span class="text-amber-400 text-sm">⚠️</span>
          <div class="text-gray-300 space-y-1">
            <div class="font-bold text-amber-300">《Godot 实机引擎首领游荡遭遇规约 (roaming_boss_rules.json)》硬性铁律：</div>
            <div class="text-[11px] text-gray-400 leading-relaxed">
              1. <strong>非递推幂律守恒：</strong>所有属性计算必须强制从 <code>DataLoader</code> 原始 Boss JSON 数据源单向求值，绝对禁止将上一轮战后重现版本作为下一次缩放的乘数基数。<br>
              2. <strong>平滑填充基数 (Padding = 10)：</strong>使用 <code>(等级 + 10) / (基准等级 + 10)</code> 计算尺度因子，避免低级 Boss 在高层出现过激数值断层。<br>
              3. <strong>遭遇防卡死隔离：</strong>游荡遭遇属于野外特异性随机战，战斗失败允许在宿屋原存档恢复，不污染主线章节关键物语进度。
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 👾 魔物全息 AI 行动树、弱点抗性雷达与掉落物概率工坊 (Monster AI & Drop Probability Studio) -->
    <div class="bg-gradient-to-br from-[#121626]/95 via-[#1c1830]/90 to-[#0e1424]/95 border border-purple-500/50 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-5 relative overflow-hidden">
      <!-- 头部与操作栏 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-purple-900/40 pb-3">
        <div>
          <div class="flex items-center flex-wrap gap-2">
            <span class="text-2xl">🧠</span>
            <h2 class="text-lg sm:text-xl font-black text-purple-300">
              魔物全息 AI 仇恨行动树、弱点抗性雷达与掉落物概率工坊 (Monster AI Studio)
            </h2>
            <n-tag size="small" type="error" round strong>AI 决策树</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            解密深渊魔物的核心逻辑：阶段转换血线、仇恨锁定规则、八元属性克制/吸收/反弹雷达，以及盗贼偷盗与战利品概率模拟！
          </p>
        </div>
        <div class="audit-wrap-row flex items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetAiStudio">
            🔄 重置推演参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="simulateAiRound">
            ⚡ 触发 AI 动作推演
          </n-button>
        </div>
      </div>

      <!-- 经典代表性首领/精英快速切换 -->
      <div class="space-y-1.5">
        <div class="text-xs font-bold text-gray-400 flex items-center gap-1.5">
          <span>🎯</span> 选定受测魔物标本 (Target Monster Prototype):
        </div>
        <div class="flex flex-wrap gap-2">
          <button
            v-for="proto in monsterAiPrototypes" :aria-pressed="selectedAiProtoId === proto.id"
            :key="proto.id"
            type="button"
            class="ai-proto-chip px-3 py-1.5 rounded-xl border text-xs cursor-pointer transition-all flex items-center gap-1.5 select-none"
            :class="selectedAiProtoId === proto.id
              ? 'ai-proto-chip--active bg-purple-900/60 border-purple-400 text-purple-200 font-black shadow-lg shadow-purple-600/30'
              : 'bg-slate-900/80 border-slate-800 text-gray-300 hover:border-slate-700 hover:bg-slate-850'"
            @click="selectAiProto(proto.id)"
          >
            <span>{{ proto.icon }}</span>
            <span>{{ proto.name }}</span>
            <n-tag size="tiny" :type="proto.rankTag" round>{{ proto.rank }}</n-tag>
          </button>
        </div>
      </div>

      <!-- 三大核心工坊面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 栏 1: AI 行动树与仇恨决策模型 -->
        <div class="lg:col-span-4 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-purple-300 flex items-center gap-1.5">
                <span>🤖</span> AI 仇恨模型与血线阶段
              </span>
              <span class="text-gray-400 font-mono">{{ activeAiProto.aiType }}</span>
            </div>

            <!-- 当前推演 HP 阶段滑块 -->
            <div class="space-y-1 text-xs">
              <div class="flex justify-between items-center text-gray-300">
                <span>魔物当前血线 (HP 阶段):</span>
                <span class="font-mono font-bold" :class="aiHpPct <= 25 ? 'text-rose-400' : aiHpPct <= 50 ? 'text-amber-400' : 'text-emerald-400'">
                  {{ aiHpPct }}% ({{ getHpPhaseName(aiHpPct) }})
                </span>
              </div>
              <n-slider id="monsters-ai-hp-pct" name="monsters-ai-hp-pct" v-control-id v-control-label="'魔物当前血线 (HP 阶段)'" v-model:value="aiHpPct" :min="1" :max="100" :step="5" />
            </div>

            <!-- 仇恨锁定策略选择 -->
            <div>
              <label for="monsters-ai-aggro-mode" class="text-[11px] text-gray-400 block mb-1">当前仇恨导向逻辑 (Aggro Target Target):</label>
              <n-select id="monsters-ai-aggro-mode" name="monsters-ai-aggro-mode" v-control-id v-control-label="'当前仇恨导向逻辑'"
                v-model:value="aiAggroMode"
                :options="aggroModeOptions"
                size="small"
              />
            </div>

            <!-- AI 预判下一步指令 -->
            <div class="p-3 rounded-lg bg-slate-900 border border-slate-800 space-y-1.5">
              <div class="text-[10px] text-purple-400 font-mono uppercase tracking-wider">AI 下一步行动预判</div>
              <div class="text-xs font-bold text-amber-300 flex items-center gap-1">
                <span>💥</span> {{ predictedAction.skill }}
              </div>
              <p class="text-[10px] text-gray-400 leading-relaxed">{{ predictedAction.desc }}</p>
            </div>
          </div>

          <div class="p-2 rounded bg-purple-950/20 border border-purple-900/30 text-[10px] text-purple-300">
            <strong>反击机制：</strong>{{ activeAiProto.counterRule }}
          </div>
        </div>

        <!-- 栏 2: 八元属性抗性雷达与战术对策建议 -->
        <div class="lg:col-span-4 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-cyan-300 flex items-center gap-1.5">
                <span>⚡</span> 八元属性偏振与克制雷达
              </span>
              <span class="text-gray-400 font-mono">Affinity Radar</span>
            </div>

            <!-- 8 大属性矩阵 -->
            <div class="grid grid-cols-4 gap-1.5 text-center">
              <div
                v-for="elem in activeAiProto.elements"
                :key="elem.name"
                class="p-1.5 rounded-lg border text-[11px] space-y-0.5"
                :class="getElementClass(elem.effect)"
              >
                <div class="font-bold">{{ elem.name }}</div>
                <div class="text-[10px] font-mono scale-90">{{ elem.effect }}</div>
              </div>
            </div>

            <!-- 专家战术对策建议 -->
            <div class="p-3 rounded-lg bg-slate-900 border border-slate-800 space-y-1.5 text-xs">
              <div class="text-cyan-300 font-bold flex items-center gap-1">
                <span>🛡️</span> 黄金对策指南:
              </div>
              <div class="text-[11px] text-gray-300 space-y-1">
                <div>• <strong>最佳附魔推荐：</strong><span class="text-amber-300">{{ activeAiProto.bestSpellblade }}</span></div>
                <div>• <strong>最优召唤契约：</strong><span class="text-purple-300">{{ activeAiProto.bestSummon }}</span></div>
                <div>• <strong>严重禁忌规避：</strong><span class="text-rose-400">{{ activeAiProto.forbiddenWarning }}</span></div>
              </div>
            </div>
          </div>

          <div class="p-2 rounded bg-cyan-950/20 border border-cyan-900/30 text-[10px] text-cyan-300">
            <strong>状态免疫：</strong>{{ activeAiProto.statusImmunities.join('、') || '无' }}
          </div>
        </div>

        <!-- 栏 3: 盗贼偷盗与战利品掉落模拟器 -->
        <div class="lg:col-span-4 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-emerald-300 flex items-center gap-1.5">
                <span>💰</span> 盗贼偷盗与战利品掉落
              </span>
              <span class="text-gray-400 font-mono">Drop & Steal</span>
            </div>

            <!-- 掉落表条目 -->
            <div class="space-y-1.5 text-xs">
              <div class="p-2 rounded bg-slate-900 border border-slate-800 flex items-center justify-between">
                <div>
                  <div class="font-bold text-gray-200">普通掉落: {{ activeAiProto.dropCommon.name }}</div>
                  <div class="text-[10px] text-gray-400">常规通关击杀后掉落</div>
                </div>
                <n-tag size="tiny" type="info">{{ activeAiProto.dropCommon.rate }}%</n-tag>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 flex items-center justify-between">
                <div>
                  <div class="font-bold text-amber-300">稀有掉落: {{ activeAiProto.dropRare.name }}</div>
                  <div class="text-[10px] text-gray-400">神器级战利品</div>
                </div>
                <n-tag size="tiny" type="warning">{{ activeAiProto.dropRare.rate }}%</n-tag>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 flex items-center justify-between">
                <div>
                  <div class="font-bold text-cyan-300">盗贼偷盗: {{ activeAiProto.stealItem.name }}</div>
                  <div class="text-[10px] text-gray-400">受盗贼护腕 1.5x 加权</div>
                </div>
                <n-tag size="tiny" type="success">{{ activeAiProto.stealItem.rate }}%</n-tag>
              </div>
            </div>

            <!-- 模拟刷取按钮 -->
            <div class="studio-action-row loot-sim-actions flex flex-wrap items-center gap-2 pt-1">
              <n-button size="small" type="success" secondary block @click="simulateStealAction">
                🖐️ 进行 1 次盗贼偷盗
              </n-button>
              <n-button size="small" type="warning" secondary block @click="simulateBatchDrop">
                🎲 模拟 10 连战刷落
              </n-button>
            </div>
          </div>

          <!-- 模拟反馈日志 -->
          <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[10px] font-mono text-gray-300 leading-relaxed min-h-[36px] flex items-center">
            {{ lootSimFeedback }}
          </div>
        </div>
      </div>

      <!-- 实战单回合 AI 决策推演输出流 -->
      <div class="p-3.5 rounded-xl bg-slate-950/90 border border-purple-900/40 text-xs flex flex-col md:flex-row md:items-center justify-between gap-3">
        <div class="flex items-center gap-2">
          <span class="text-amber-400 text-base">⚡</span>
          <span class="font-bold text-purple-300">实战 AI 决策演练回响：</span>
          <span class="text-gray-200 font-mono">{{ aiCombatSimLog }}</span>
        </div>
        <div class="text-[11px] text-gray-500 font-mono">
          底层契约: monster_ai_combat_resolver.gd
        </div>
      </div>
    </div>

    <!-- 全域魔物生态食物链与基因变异演化沙盘 (v2.2.260) -->
    <div id="monster-ecology-studio" class="bg-gradient-to-br from-emerald-950/80 via-slate-900/90 to-cyan-950/80 border border-emerald-500/40 p-5 rounded-2xl shadow-2xl space-y-5">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-emerald-500/20 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🌿</span>
            <h2 class="text-base sm:text-lg font-bold text-emerald-300">全域魔物生态食物链与基因变异演化沙盘 (Monster Ecology Studio)</h2>
          </div>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            基于 Lotka-Volterra 掠食者-被捕食者动力学与以太辐射突变方程，推演各大生态圈种群消长平衡、环境胁迫下的精英突变率与顶级霸主王权确立。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-tag type="success" round size="small">食物链动力学</n-tag>
          <n-tag type="warning" round size="small">以太基因突变</n-tag>
          <n-tag type="info" round size="small">v2.2.260 规范</n-tag>
        </div>
      </div>

      <!-- 生态地质圈选择 ({{ ecologicalBiomes.length }}) -->
      <div class="space-y-2">
        <span class="text-xs font-bold text-emerald-300 flex items-center gap-1.5">
          <span>🌍</span>
          <span>选择生态演化地理环境 (Ecological Biome Selection)</span>
        </span>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div role="button" tabindex="0" :aria-pressed="selectedBiomeId === biome.id" @keydown.enter.self.prevent="selectedBiomeId = biome.id" @keydown.space.self.prevent="selectedBiomeId = biome.id"
            v-for="biome in ecologicalBiomes"
            :key="biome.id"
            class="keyboard-select-card ecology-biome-card p-3.5 rounded-xl border transition-all cursor-pointer bg-slate-900/80 hover:scale-[1.01]"
            :class="selectedBiomeId === biome.id ? 'ecology-biome-card--active border-emerald-400 bg-emerald-950/40 shadow-[0_0_15px_rgba(16,185,129,0.3)] ring-1 ring-emerald-400/50' : 'border-slate-800 hover:border-slate-700'"
            @click="selectedBiomeId = biome.id"
          >
            <div class="flex items-center justify-between mb-1">
              <span class="font-bold text-xs text-gray-100">{{ biome.name }}</span>
              <n-tag size="tiny" :type="biome.tagType" class="ecology-climate-tag" :class="'ecology-climate-tag--' + biome.tagType">{{ biome.climate }}</n-tag>
            </div>
            <p class="text-[10px] text-gray-400 leading-snug line-clamp-2 mt-1">{{ biome.description }}</p>
            <div class="mt-2 text-[9px] font-mono text-emerald-300 flex flex-col gap-0.5">
              <span>🐺 顶层掠食: {{ biome.predator }}</span>
              <span>🐰 基底食物: {{ biome.prey }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 环境参数调节与生态控制面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 以太与环境胁迫参数 -->
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3.5">
          <span class="text-xs font-bold text-emerald-300 block flex items-center gap-1.5">
            <span>⚙️</span>
            <span>生态环境参数调节 (Biotic Factors)</span>
          </span>

          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">地脉以太浓度 (Aether Density):</span>
                <span class="font-mono font-bold text-emerald-300">{{ aetherDensity }}%</span>
              </div>
              <input id="monsters-aether-density" name="monsters-aether-density" aria-label="地脉以太浓度 (Aether Density)"
                v-model.number="aetherDensity"
                type="range"
                min="10"
                max="100"
                step="5"
                class="w-full accent-emerald-400 cursor-pointer"
              />
              <div class="flex justify-between text-[9px] text-gray-500 font-mono mt-0.5">
                <span>10% (以太枯竭)</span>
                <span>50% (自然温带)</span>
                <span>100% (灵潮爆发)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">掠食淘汰压强 (Predation Pressure):</span>
                <span class="font-mono font-bold text-cyan-300">{{ predationPressure.toFixed(1) }}x</span>
              </div>
              <input id="monsters-predation-pressure" name="monsters-predation-pressure" aria-label="掠食淘汰压强 (Predation Pressure)"
                v-model.number="predationPressure"
                type="range"
                min="1.0"
                max="5.0"
                step="0.2"
                class="w-full accent-cyan-400 cursor-pointer"
              />
              <div class="flex justify-between text-[9px] text-gray-500 font-mono mt-0.5">
                <span>1.0x (温和共生)</span>
                <span>3.0x (残酷生存)</span>
                <span>5.0x (极端灭绝)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">基因变异诱导率 (Mutation Inducer):</span>
                <span class="font-mono font-bold text-amber-300">{{ mutationFactor }}%</span>
              </div>
              <input id="monsters-mutation-factor" name="monsters-mutation-factor" aria-label="基因变异诱导率 (Mutation Inducer)"
                v-model.number="mutationFactor"
                type="range"
                min="0"
                max="100"
                step="5"
                class="w-full accent-amber-400 cursor-pointer"
              />
              <div class="flex justify-between text-[9px] text-gray-500 font-mono mt-0.5">
                <span>0% (原种稳定)</span>
                <span>40% (亚种分化)</span>
                <span>100% (神化突变)</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 2: 顶级霸主生态位选派 -->
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3.5">
          <span class="text-xs font-bold text-cyan-300 block flex items-center gap-1.5">
            <span>👑</span>
            <span>顶级霸主领主生态位 (Apex Predator Niche)</span>
          </span>

          <div class="space-y-2.5">
            <div role="button" tabindex="0" :aria-pressed="selectedApexId === apex.id" @keydown.enter.self.prevent="selectedApexId = apex.id" @keydown.space.self.prevent="selectedApexId = apex.id"
              v-for="apex in apexPredators"
              :key="apex.id"
              class="keyboard-select-card p-2.5 rounded-lg border transition-all cursor-pointer flex items-start gap-2.5"
              :class="selectedApexId === apex.id ? 'border-cyan-400 bg-cyan-950/30 ring-1 ring-cyan-400/40' : 'border-slate-800 bg-slate-950 hover:border-slate-700'"
              @click="selectedApexId = apex.id"
            >
              <span class="text-2xl shrink-0 mt-0.5">{{ apex.icon }}</span>
              <div class="flex-1 min-w-0">
                <div class="flex items-center justify-between">
                  <span class="font-bold text-xs text-gray-100">{{ apex.name }}</span>
                  <span class="text-[10px] text-cyan-300 font-mono">{{ apex.tier }}</span>
                </div>
                <p class="text-[10px] text-gray-400 mt-0.5 leading-snug">{{ apex.trait }}</p>
                <div class="flex items-center gap-2 mt-1 text-[9px] font-mono text-emerald-400">
                  <span>狂暴加成: +{{ apex.ferocityBonus }}%</span>
                  <span class="text-amber-400">战利提升: +{{ apex.lootBoost }}%</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 3: 生态解算与演化推演遥测 -->
        <div class="p-4 rounded-xl bg-gradient-to-b from-slate-950 to-emerald-950/40 border border-emerald-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-emerald-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>生态演化实时测算</span>
              </span>
              <n-tag size="tiny" type="success">{{ currentBiome.name }}</n-tag>
            </div>

            <div class="space-y-2 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">生态系统承载力:</span>
                <span class="font-mono font-bold text-emerald-400">{{ calculatedCarryingCapacity.toLocaleString() }} 种群当量</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">种群平衡动态指数:</span>
                <span class="font-mono font-bold text-cyan-300">{{ calculatedEquilibriumIndex.toFixed(1) }}% (动态平衡)</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">精英变异诱发几率:</span>
                <span class="font-mono font-bold text-amber-300">{{ calculatedMutationRate.toFixed(1) }}% (变异活跃)</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">绝品战利品诱爆率:</span>
                <span class="font-mono font-bold text-purple-300">{{ calculatedRareDropRate.toFixed(2) }}%</span>
              </div>
            </div>

            <!-- 演化进度条 -->
            <div v-if="isEvolving" class="space-y-1 pt-1">
              <div class="flex justify-between text-[11px] text-emerald-300 font-mono">
                <span>{{ evolutionCurrentEpoch }}</span>
                <span>{{ evolutionProgress }}%</span>
              </div>
              <div class="w-full bg-slate-950 rounded-full h-2.5 overflow-hidden border border-slate-800">
                <div class="bg-gradient-to-r from-emerald-500 via-cyan-400 to-amber-400 h-2.5 transition-all duration-150" :style="{ width: `${evolutionProgress}%` }" />
              </div>
            </div>

            <!-- 演化日志流 -->
            <div tabindex="0" role="region" aria-label="可滚动内容" class="p-2.5 rounded bg-slate-950/90 border border-slate-800 text-[11px] font-mono space-y-1 text-gray-300 max-h-24 overflow-y-auto">
              <div v-for="(log, idx) in evolutionLogs" :key="idx" class="text-gray-300 leading-snug">
                {{ log }}
              </div>
            </div>
          </div>

          <!-- 操作按钮组 -->
          <div class="space-y-2 pt-2">
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-emerald-500 via-teal-500 to-cyan-500 hover:brightness-110 active:scale-98 text-slate-950 font-black text-xs transition-all shadow-md cursor-pointer disabled:opacity-50"
              :disabled="isEvolving"
              @click="startEvolutionEpoch"
            >
              {{ isEvolving ? '🌱 生态纪元演化推演中...' : '🌱 启动生态演化与基因演进推演 (Run Evolution Epoch)' }}
            </button>

            <div class="flex gap-2">
              <button
                type="button"
                class="flex-1 py-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-xs text-gray-300 border border-slate-700 transition-colors cursor-pointer"
                @click="copyEcologyConfig"
              >
                📋 复制生态数据
              </button>
              <button
                type="button"
                class="flex-1 py-1.5 rounded-lg bg-emerald-900/40 hover:bg-emerald-800/60 text-xs text-emerald-300 border border-emerald-700/60 transition-colors cursor-pointer"
                @click="exportEcologyCert"
              >
                📄 导出生态认证
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 生态模拟引擎源码展台 -->
      <div class="p-4 rounded-xl bg-[#090d16] border border-slate-800 space-y-2">
        <div class="bestiary-eco-src-head flex items-center justify-between">
          <div class="flex items-center gap-2 min-w-0">
            <span class="text-base">📜</span>
            <span class="font-mono text-xs font-bold text-emerald-300">res://scripts/combat/monster_ecology_simulator.gd</span>
          </div>
          <n-tag type="success" size="tiny" round>Godot 4.6 LTS Ecology Core</n-tag>
        </div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="p-3.5 rounded-lg bg-slate-950 border border-slate-900 text-xs text-emerald-300 font-mono overflow-x-auto leading-relaxed">{{ gdEcologySimulatorCode }}</pre>
      </div>
    </div>

    <!-- 顶部状态栏与类型切换 -->
    <div class="bg-[#121626]/90 border border-slate-700/60 p-4 rounded-2xl shadow-xl space-y-4">
      <!-- 主分类 Tab -->
      <div class="flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
        <n-tabs class="monsters-category-tabs" @focusin="revealCategoryTab" v-model:value="activeCategoryTab" type="segment" size="small" style="max-width: 720px;">
          <n-tab-pane name="all">
            <template #tab>
              <button type="button" style="font: inherit;" class="border-0 bg-transparent p-0 text-inherit cursor-pointer rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-amber-400" :aria-pressed="activeCategoryTab === 'all'">
                {{ `🌟 全部魔物 (${allMonsters.length})` }}
              </button>
            </template>
          </n-tab-pane>
          <n-tab-pane name="normal">
            <template #tab>
              <button type="button" style="font: inherit;" class="border-0 bg-transparent p-0 text-inherit cursor-pointer rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-amber-400" :aria-pressed="activeCategoryTab === 'normal'">
                {{ `🐺 原野常规怪 (${normalCount})` }}
              </button>
            </template>
          </n-tab-pane>
          <n-tab-pane name="boss">
            <template #tab>
              <button type="button" style="font: inherit;" class="border-0 bg-transparent p-0 text-inherit cursor-pointer rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-amber-400" :aria-pressed="activeCategoryTab === 'boss'">
                {{ `👑 剧情守关Boss (${bossCount})` }}
              </button>
            </template>
          </n-tab-pane>
          <n-tab-pane name="coliseum">
            <template #tab>
              <button type="button" style="font: inherit;" class="border-0 bg-transparent p-0 text-inherit cursor-pointer rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-amber-400" :aria-pressed="activeCategoryTab === 'coliseum'">
                {{ `🌌 斗技场霸主 (${coliseumCount})` }}
              </button>
            </template>
          </n-tab-pane>
          <n-tab-pane name="bounty">
            <template #tab>
              <button type="button" style="font: inherit;" class="border-0 bg-transparent p-0 text-inherit cursor-pointer rounded focus-visible:outline focus-visible:outline-2 focus-visible:outline-amber-400" :aria-pressed="activeCategoryTab === 'bounty'">
                {{ `🎯 酒馆悬赏猎物 (${bountyCount})` }}
              </button>
            </template>
          </n-tab-pane>
        </n-tabs>

        <!-- 视图切换 (卡片 / 表格) -->
        <div class="flex flex-wrap items-center gap-2" role="group" aria-label="魔物图鉴视图">
          <n-button :aria-pressed="viewMode === 'grid'"
            size="tiny"
            :type="viewMode === 'grid' ? 'primary' : 'default'"
            secondary
            @click="viewMode = 'grid'"
          >
            🔲 卡片视图
          </n-button>
          <n-button :aria-pressed="viewMode === 'table'"
            size="tiny"
            :type="viewMode === 'table' ? 'primary' : 'default'"
            secondary
            @click="viewMode = 'table'"
          >
            📋 表格视图
          </n-button>
        </div>
      </div>

      <!-- 快捷搜索与多维过滤 -->
      <div class="monsters-filter-grid grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <!-- 搜索框 -->
        <div>
          <label for="monsters-search-keyword" class="text-[11px] text-gray-400 block mb-1">搜索魔物名称 / 技能 / 掉落:</label>
          <n-input :input-props="{ id: 'monsters-search-keyword', name: 'monsters-search-keyword', 'aria-label': '搜索魔物名称 / 技能 / 掉落' }"
            v-model:value="searchKeyword"
            placeholder="如: 狼、毒蜂、提亚马特、长剑..."
            size="small"
            clearable
          >
            <template #prefix>🔍</template>
          </n-input>
        </div>

        <!-- 种族筛选 -->
        <div>
          <label for="monsters-selected-race" class="text-[11px] text-gray-400 block mb-1">种族分类筛选:</label>
          <n-select id="monsters-selected-race" name="monsters-selected-race" v-control-id v-control-label="'种族分类筛选'"
            v-model:value="selectedRace"
            :options="raceOptions"
            size="small"
            placeholder="全部种族"
          />
        </div>

        <!-- 区域筛选 -->
        <div>
          <label for="monsters-selected-location" class="text-[11px] text-gray-400 block mb-1">出没区域 / 场景筛选:</label>
          <n-select id="monsters-selected-location" name="monsters-selected-location" v-control-id v-control-label="'出没区域 / 场景筛选'"
            v-model:value="selectedLocation"
            :options="locationOptions"
            size="small"
            placeholder="全部出没区域"
          />
        </div>

        <!-- 排序方式 -->
        <div>
          <label for="monsters-sort-by" class="text-[11px] text-gray-400 block mb-1">排序方式:</label>
          <n-select id="monsters-sort-by" name="monsters-sort-by" v-control-id v-control-label="'排序方式'"
            v-model:value="sortBy"
            :options="sortOptions"
            size="small"
          />
        </div>
      </div>

      <!-- 当前筛选状态统计 -->
      <div class="flex flex-wrap items-center justify-between gap-2 text-xs text-gray-400 pt-1">
        <div role="status" aria-live="polite">
          筛选匹配：<span class="text-amber-400 font-bold font-mono">{{ filteredMonsters.length }}</span> / 全部 {{ allMonsters.length }} 种；本页 {{ paginatedMonsters.length }} 种
        </div>
        <div class="flex gap-2">
          <n-button size="tiny" tertiary @click="resetFilters">重置筛选</n-button>
        </div>
      </div>
    </div>

    <!-- ================= 视图一：卡片视图 (Grid Cards) ================= -->
    <div v-if="viewMode === 'grid'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <div
        v-for="m in paginatedMonsters"
        :key="m.id"
        class="bg-[#121626]/90 border border-slate-800 hover:border-amber-500/60 transition-all rounded-xl p-4 shadow-lg flex flex-col justify-between cursor-pointer hover:-translate-y-0.5 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-amber-400"
        role="group"
        :aria-label="m.name"
        @click="openMonsterDetail(m)"
      >
        <div>
          <!-- 头部：名称 + 等级 + Rank徽章 -->
          <div class="flex items-start justify-between gap-2 mb-2">
            <div>
              <div class="flex items-center gap-2 flex-wrap">
                <button type="button" class="monster-detail-trigger font-bold text-gray-100 text-base" :data-monster-detail="m.id" :aria-label="'查看' + m.name + '详情'" aria-haspopup="dialog" @click.stop="openMonsterDetail(m)">{{ m.name }}</button>
                <n-tag
                  size="tiny"
                  :type="m.rank === 'boss' ? 'error' : m.rank === 'coliseum' ? 'warning' : 'info'"
                >
                  {{ m.rankText || (m.rank === 'boss' ? 'BOSS' : '普通') }}
                </n-tag>
                <n-tag
                  v-if="isBountyTarget(m)"
                  size="tiny"
                  type="warning"
                  round
                >
                  🎯 {{ getBountyRank(m) }}
                </n-tag>
              </div>
              <div class="text-[11px] text-gray-500 font-mono">ID: {{ m.id }}</div>
            </div>
            <div class="text-right">
              <span class="text-xs font-mono font-bold text-amber-400 bg-amber-950/40 px-2 py-0.5 rounded border border-amber-600/30">
                Lv. {{ m.level }}
              </span>
            </div>
          </div>

          <!-- 核心属性栏 (HP / MP / ATK / DEF) -->
          <div class="monsters-card-stats grid grid-cols-4 gap-1.5 bg-slate-900/80 p-2 rounded-lg border border-slate-800/80 text-center mb-3">
            <div>
              <div class="text-[10px] text-gray-400">生命 HP</div>
              <div class="text-xs font-bold text-emerald-400 font-mono">{{ m.hp }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">魔力 MP</div>
              <div class="text-xs font-bold text-cyan-400 font-mono">{{ m.mp }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">物攻 ATK</div>
              <div class="text-xs font-bold text-amber-400 font-mono">{{ m.attack }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">物防 DEF</div>
              <div class="text-xs font-bold text-blue-400 font-mono">{{ m.defense }}</div>
            </div>
          </div>

          <!-- 种族与出没区域 -->
          <div class="space-y-1 text-xs mb-3">
            <div class="flex items-center justify-between text-gray-400 text-[11px]">
              <span>种族归属:</span>
              <span class="text-gray-300 font-medium">{{ m.raceText || m.race }}</span>
            </div>
            <div class="flex items-center justify-between text-gray-400 text-[11px]">
              <span>出没场景:</span>
              <span class="text-cyan-300 min-w-0 text-right break-words" :title="m.location">{{ m.location }}</span>
            </div>
            <div class="flex items-center justify-between text-gray-400 text-[11px]">
              <span>克制弱点:</span>
              <span class="text-rose-400 font-medium">{{ m.weakness || '无弱点' }}</span>
            </div>
          </div>

          <!-- 常用技能标签 -->
          <div v-if="m.skills && m.skills.length" class="mb-3">
            <div class="text-[10px] text-gray-400 mb-1">主要特技 / 行为:</div>
            <div class="flex flex-wrap gap-1">
              <n-tag
                v-for="(skill, sIdx) in m.skills.slice(0, 3)"
                :key="sIdx"
                size="tiny"
                type="default"
              >
                ⚡ {{ skill }}
              </n-tag>
              <n-tag v-if="m.skills.length > 3" size="tiny" tertiary>
                +{{ m.skills.length - 3 }}
              </n-tag>
            </div>
          </div>
        </div>

        <!-- 卡片底部：掉落物品与经验金币 + 独立详情档案按钮 -->
        <div class="border-t border-slate-800/80 pt-2 flex flex-wrap items-center justify-between gap-1 text-[11px] text-gray-400">
          <div class="monster-card-drops min-w-0">
            <span>🎁 掉落: </span>
            <span v-if="m.drops && m.drops.length" class="text-gray-300">
              {{ m.drops.map((d: any) => d.name).join('、') }}
            </span>
            <span v-else class="text-gray-500">无掉落</span>
          </div>
          <div class="flex flex-wrap items-center gap-1.5 max-w-full">
            <span class="text-[10px] text-amber-400 font-mono">
              {{ m.exp }} EXP
            </span>
            <router-link custom v-if="hasBossTactic(m.id)" :to="'/vble/bosses/' + m.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click.stop="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="error" class="vble-nav-link">
                独立战术详单 →
              </n-button>
            </router-link>
          </div>
        </div>
      </div>
    </div>

    <!-- ================= 视图二：表格视图 (Data Table) ================= -->
    <div v-else class="bg-[#121626]/90 border border-slate-700/60 rounded-xl overflow-hidden shadow-xl">
      <div tabindex="0" role="region" aria-label="数据表格：名称 / ID、类别、等级、生命值 HP" class="overflow-x-auto">
        <table class="w-full text-left text-xs text-gray-300 border-collapse">
          <thead>
            <tr class="bg-slate-900/90 border-b border-slate-800 text-gray-400 text-[11px]">
              <th scope="col" class="p-3">名称 / ID</th>
              <th scope="col" class="p-3">类别</th>
              <th scope="col" class="p-3">等级</th>
              <th scope="col" class="p-3">生命值 HP</th>
              <th scope="col" class="p-3">魔力 MP</th>
              <th scope="col" class="p-3">攻击/防御</th>
              <th scope="col" class="p-3">魔攻/魔防</th>
              <th scope="col" class="p-3">速度</th>
              <th scope="col" class="p-3">弱点</th>
              <th scope="col" class="p-3">出没场景</th>
              <th scope="col" class="p-3">掉落物</th>
              <th scope="col" class="p-3 text-right">操作</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="m in paginatedMonsters"
              :key="m.id"
              class="border-b border-slate-800/60 hover:bg-slate-800/40 transition-colors"
            >
              <td class="p-3 font-semibold text-gray-100">
                <div>{{ m.name }}</div>
                <div class="text-[10px] text-gray-500 font-mono">{{ m.id }}</div>
              </td>
              <td class="p-3">
                <div class="flex items-center gap-1 flex-wrap">
                  <n-tag size="tiny" :type="m.rank === 'boss' ? 'error' : m.rank === 'coliseum' ? 'warning' : 'info'">
                    {{ m.rankText || m.rank }}
                  </n-tag>
                  <n-tag v-if="isBountyTarget(m)" size="tiny" type="warning" round>
                    🎯 {{ getBountyRank(m) }}
                  </n-tag>
                </div>
              </td>
              <td class="p-3 font-mono font-bold text-amber-400">Lv. {{ m.level }}</td>
              <td class="p-3 font-mono text-emerald-400 font-bold">{{ m.hp }}</td>
              <td class="p-3 font-mono text-cyan-400">{{ m.mp }}</td>
              <td class="p-3 font-mono">{{ m.attack }} / {{ m.defense }}</td>
              <td class="p-3 font-mono">{{ m.magic_attack || m.attack }} / {{ m.magic_defense || m.defense }}</td>
              <td class="p-3 font-mono">{{ m.speed }}</td>
              <td class="p-3 text-rose-400 font-medium">{{ m.weakness || '常规物攻' }}</td>
              <td class="p-3 text-gray-400" :title="m.location">{{ m.location }}</td>
              <td class="p-3 text-gray-300">
                <span v-if="m.drops && m.drops.length">
                  {{ m.drops.map((d: any) => `${d.name} (${d.rate})`).join('、') }}
                </span>
                <span v-else class="text-gray-500">无</span>
              </td>
              <td class="p-3 text-right">
                <n-button size="tiny" type="primary" secondary :aria-label="'查看' + m.name + '详情'" aria-haspopup="dialog" :data-monster-detail="m.id" @click="openMonsterDetail(m)">
                  详情
                </n-button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- 检索/筛选无结果空态：卡片与表格视图共用，提供一键重置筛选 -->
    <div
      v-if="filteredMonsters.length === 0"
      role="status"
      class="monsters-empty-state p-6 text-center rounded-xl border border-slate-700 bg-[#121626]/90"
    >
      <p class="text-sm font-semibold text-gray-200">当前筛选下没有匹配的魔物</p>
      <p class="text-xs text-gray-400 mt-2 break-words">
        关键词：{{ searchKeyword.trim() || '未设置' }}。请调整分类、种族、出没区域或关键词后重试。
      </p>
      <div class="flex flex-wrap justify-center gap-3 mt-4">
        <n-button size="small" type="primary" secondary @click="resetFilters">重置筛选</n-button>
      </div>
    </div>

    <!-- 分页导航 -->
    <div
      v-if="filteredMonsters.length > 0"
      v-simple-page-label
      class="flex justify-center items-center py-4"
      @click.capture="captureSimplePaginationActivation"
      @click="preserveSimplePaginationFocus"
    >
      <n-pagination role="navigation" aria-label="魔物图鉴分页"
        v-model:page="currentPage"
        v-model:page-size="pageSize"
        :item-count="total"
        :page-sizes="[12, 24, 36, 48]"
        show-size-picker
        show-quick-jumper
        :simple="isMobile"
        @update:page="handlePageChange"
        @update:page-size="handlePageSizeChange"
      >
        <!-- 原生按钮补齐键盘访问，页码与边界仍由原分页器的点击冒泡处理。 -->
        <template #prev="{ page }">
          <button type="button" class="monsters-pagination-control" aria-label="上一页魔物图鉴" :disabled="page <= 1">‹</button>
        </template>
        <template #label="{ type, node, active }">
          <button
            v-if="type === 'page'"
            type="button"
            class="monsters-pagination-control"
            :aria-label="`魔物图鉴第 ${node} 页`"
            :aria-current="active ? 'page' : undefined"
          >{{ node }}</button>
          <component :is="node" v-else />
        </template>
        <template #next="{ page, pageCount }">
          <button type="button" class="monsters-pagination-control" aria-label="下一页魔物图鉴" :disabled="page >= pageCount">›</button>
        </template>
        <template #prefix="{ itemCount }">
          <span class="text-xs text-gray-400 hidden sm:inline">共 {{ itemCount }} 种魔物</span>
        </template>
      </n-pagination>
    </div>

    <!-- ================= 弹窗：怪物全息档案详情 (Holographic Modal) ================= -->
    <n-modal
      v-model:show="showDetailModal"
      preset="card"
      to="body"
      :z-index="10000"
      :aria-label="activeMonster.name ? activeMonster.name + ' · 全息生态档案' : '魔物全息生态档案'"
      style="max-width: 680px; width: calc(100% - 24px); margin: 12px auto; max-height: calc(100dvh - 24px); display: flex; flex-direction: column; overflow: hidden; box-sizing: border-box;" :content-style="{ minHeight: '0', overflowY: 'auto', overscrollBehavior: 'contain' }"
      class="monster-detail-modal bg-[#121626] border border-amber-500/40"
    >
      <template #header>
        <div class="flex flex-wrap items-center gap-2 min-w-0">
          <span class="text-xl">👾</span>
          <span class="font-bold text-amber-300">{{ activeMonster.name }} · 全息生态档案</span>
          <n-tag size="tiny" :type="activeMonster.rank === 'boss' ? 'error' : 'info'">
            {{ activeMonster.rankText || activeMonster.rank }}
          </n-tag>
        </div>
      </template>

      <div v-if="activeMonster.id" class="space-y-4">
        <nav v-if="activeMonsterIndex >= 0" class="flex flex-wrap items-center justify-between gap-2" aria-label="切换魔物详情">
          <n-button size="tiny" secondary :aria-disabled="activeMonsterIndex <= 0" @click="navigateMonsterDetail(-1)">← 上一只</n-button>
          <span class="text-xs text-gray-400" aria-live="polite">{{ activeMonsterIndex + 1 }} / {{ filteredMonsters.length }}</span>
          <n-button size="tiny" secondary :aria-disabled="activeMonsterIndex >= filteredMonsters.length - 1" @click="navigateMonsterDetail(1)">下一只 →</n-button>
        </nav>
        <!-- 头部概览 -->
        <div class="p-3 rounded-xl bg-slate-900/90 border border-slate-800 flex flex-wrap items-center justify-between gap-2">
          <div>
            <div class="text-xs text-gray-400">系统编号: <span class="font-mono text-gray-200">{{ activeMonster.id }}</span></div>
            <div class="text-xs text-gray-400">种族形态: <span class="text-cyan-300 font-bold">{{ activeMonster.raceText || activeMonster.race }}</span></div>
          </div>
          <div class="text-right">
            <div class="text-xs text-gray-400">综合危险评级</div>
            <div class="text-lg font-mono font-black text-amber-400">Lv. {{ activeMonster.level }}</div>
          </div>
        </div>

        <!-- 数值六维矩阵 -->
        <div>
          <h4 class="text-xs font-bold text-amber-400 mb-2">📊 核心战斗属性全景</h4>
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center">
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">最大生命 HP</div>
              <div class="text-base font-bold text-emerald-400 font-mono">{{ activeMonster.hp }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">最大魔力 MP</div>
              <div class="text-base font-bold text-cyan-400 font-mono">{{ activeMonster.mp }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">物理攻击 ATK</div>
              <div class="text-base font-bold text-amber-400 font-mono">{{ activeMonster.attack }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">物理防御 DEF</div>
              <div class="text-base font-bold text-blue-400 font-mono">{{ activeMonster.defense }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">魔法攻击 MATK</div>
              <div class="text-base font-bold text-purple-400 font-mono">{{ activeMonster.magic_attack || activeMonster.attack }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">魔法防御 MDEF</div>
              <div class="text-base font-bold text-indigo-400 font-mono">{{ activeMonster.magic_defense || activeMonster.defense }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">敏捷速度 SPD</div>
              <div class="text-base font-bold text-amber-300 font-mono">{{ activeMonster.speed }}</div>
            </div>
            <div class="p-2 rounded bg-slate-900 border border-slate-800">
              <div class="text-[10px] text-gray-400">击破报酬 EXP/G</div>
              <div class="text-xs font-bold text-yellow-400 font-mono pt-1">{{ activeMonster.exp }} / {{ activeMonster.gold }}</div>
            </div>
          </div>
        </div>

        <!-- 物理承伤常驻因子与状态免疫透视 (对齐 Godot monster_physical_resistance.gd 与 monster_known_affinity.gd) -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 p-3 rounded-xl bg-slate-900/90 border border-slate-700/60 text-xs">
          <div>
            <div class="text-[10px] text-gray-400">🛡️ 常驻物理承伤倍率 (monster_physical_resistance.gd)：</div>
            <div class="font-mono text-cyan-300 font-bold mt-0.5">
              {{ getPhysicalResistanceText(activeMonster) }}
            </div>
            <div class="text-[9px] text-gray-500 mt-0.5">只读已击败快照，负倍率钳至 0，不含临时防御增减</div>
          </div>
          <div>
            <div class="text-[10px] text-gray-400">⚡ 状态免疫与异常穿透 (monster_known_affinity.gd)：</div>
            <div class="font-mono text-amber-300 font-bold mt-0.5">
              {{ getStatusImmunitiesText(activeMonster) }}
            </div>
            <div class="text-[9px] text-gray-500 mt-0.5">星号通配按战斗含义翻译为「免疫：全部状态」，绝不暴露原星号</div>
          </div>
        </div>

        <!-- 酒馆高阶悬赏联查情报 -->
        <div v-if="isBountyTarget(activeMonster)" class="p-3 rounded-xl bg-amber-950/30 border border-amber-500/40 space-y-2">
          <div class="flex items-center justify-between flex-wrap gap-2">
            <span class="text-amber-400 text-xs font-bold flex items-center gap-1.5">
              <span>🎯</span>
              <span>王城酒馆悬赏令情报：{{ getBountyRank(activeMonster) }}</span>
            </span>
            <n-tag size="tiny" type="warning" round>酒馆佣兵工会官方通缉</n-tag>
          </div>
          <p class="text-xs text-gray-300">
            该目标已由王城酒馆看板立项通缉。完成特定阶段前置讨伐后可接取，击破后前往酒馆领赏员处一次性领取高额金币与专属神兵防具。
          </p>
          <div class="flex flex-wrap gap-2 pt-1">
            <router-link custom to="/vble/boss-tactics" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="warning" secondary class="vble-nav-link">🛡️ 查看首领攻坚战术</n-button>
            </router-link>
            <router-link custom to="/vble/sidequests" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="info" secondary class="vble-nav-link">📜 查阅酒馆悬赏委托</n-button>
            </router-link>
          </div>
        </div>

        <!-- 弱点与战术克制策略 -->
        <div class="p-3 rounded-xl bg-rose-950/20 border border-rose-500/30 space-y-1.5">
          <div class="flex items-center gap-1.5 text-rose-400 text-xs font-bold">
            <span>🔥</span>
            <span>元素克制弱点与攻略指南:</span>
          </div>
          <p class="text-xs text-gray-200">
            该目标弱点为：<strong class="text-rose-300 font-mono">【{{ activeMonster.weakness || '常规物攻' }}】</strong>。
            建议战斗中配置针对弱点的魔法技能或对应属性魔剑附魔，可触发 2~3 倍克制暴击乘区。
          </p>
        </div>

        <!-- 特技出招与已知招式白名单 (Known Moves) -->
        <div>
          <div class="flex items-center justify-between mb-2">
            <h4 class="text-xs font-bold text-amber-400">⚡ 专属特技与已知基础招式 (Known Moves)</h4>
            <span class="text-[10px] text-cyan-300 font-mono">已击败快照白名单</span>
          </div>
          <div class="space-y-1.5">
            <div
              v-for="(skill, idx) in activeMonster.skills"
              :key="idx"
              class="p-2.5 rounded bg-slate-900/90 border border-slate-800 flex items-center justify-between text-xs"
            >
              <div class="flex items-center gap-2">
                <span class="text-amber-400 font-bold">⚔️ {{ skill }}</span>
                <span class="text-[10px] text-gray-400">序列 #{{ idx + 1 }}</span>
              </div>
              <div class="flex items-center gap-1.5">
                <n-tag size="tiny" :type="getSkillKindTag(skill)">
                  {{ getSkillKindLabel(skill) }}
                </n-tag>
                <span class="text-[10px] text-cyan-300">ATB 充能完毕释放</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 实机魔物图鉴独立招式全息面板 (MonsterKnownMovesView / KnownMovesButton) -->
        <div class="p-3 rounded-xl bg-gradient-to-r from-amber-950/40 via-slate-900 to-indigo-950/40 border border-amber-500/50 space-y-2">
          <div class="audit-wrap-row flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>📖</span>
              <span>实机图鉴「基础招式记载」全息面板 (MonsterKnownMovesView)</span>
            </span>
            <n-tag size="tiny" type="warning" round>独占模态视窗</n-tag>
          </div>
          <p class="text-[11px] text-gray-300 leading-relaxed">
            实机怪物图鉴详情（<code>settings_encyclopedia.gd</code>）实装 <strong>【基础招式记载】</strong> 按钮与 <code>MonsterKnownMovesView</code> 全屏暗金面板。点击展开后独立滚动显示全部无条件基础招式，并具备安全遮罩、<code>ui_cancel</code> 快捷键返回与精准焦点恢复断路器。
          </p>
          <div class="grid grid-cols-2 gap-2 text-[10px] text-gray-400">
            <div><strong class="text-gray-200">• 独占遮罩隔离：</strong>模态展开时隐藏底层卡片与导航，阻断旧按钮穿透。</div>
            <div><strong class="text-gray-200">• 票据与退役校验：</strong>换档或换周目即刻清空快照，杜绝把旧详情授给新档。</div>
          </div>
          <div class="audit-wrap-row pt-1 flex items-center justify-between">
            <span class="text-[10px] text-gray-500">仅展示每次行动可选基础项 (every: 1)，过滤阶段转换 AI</span>
            <n-button aria-haspopup="dialog" size="tiny" type="warning" secondary @click="showKnownMovesInnerModal = true">
              📖 打开【基础招式记载】全息面板 (MonsterKnownMovesView)
            </n-button>
          </div>
        </div>

        <!-- 掉落物清单 -->
        <div>
          <h4 class="text-xs font-bold text-amber-400 mb-2">🎁 战利品与掉落概率</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <div
              v-for="(d, dIdx) in activeMonster.drops"
              :key="dIdx"
              class="p-2 rounded bg-slate-900/90 border border-slate-800 flex items-center justify-between text-xs"
            >
              <span class="text-gray-200 font-medium">{{ d.name }}</span>
              <span class="text-amber-400 font-mono font-bold">{{ d.rate }}</span>
            </div>
            <div v-if="!activeMonster.drops || !activeMonster.drops.length" class="text-xs text-gray-500 p-2">
              首领无常规掉落，击败直接推进主线成就。
            </div>
          </div>
        </div>
      </div>
    </n-modal>

    <!-- ================= 嵌套模态：MonsterKnownMovesView 独立只读招式面板 ================= -->
    <n-modal
      v-model:show="showKnownMovesInnerModal"
      preset="card"
      to="body"
      :z-index="10001"
      :aria-label="activeMonster.name ? activeMonster.name + ' · 已知基础招式记载' : '已知基础招式记载'"
      style="max-width: 620px; width: calc(100% - 24px); margin: 12px auto; max-height: calc(100dvh - 24px); display: flex; flex-direction: column; overflow: hidden; box-sizing: border-box;" :content-style="{ minHeight: '0', overflowY: 'auto', overscrollBehavior: 'contain' }"
      class="monster-detail-modal bg-[#0b0e17] border border-amber-500/70 shadow-2xl"
    >
      <template #header>
        <div class="flex flex-wrap items-center gap-2 min-w-0">
          <span class="text-xl">📜</span>
          <span class="font-bold text-amber-300">{{ activeMonster.name }} · 已知基础招式记载</span>
          <n-tag size="tiny" type="warning">MonsterKnownMovesView</n-tag>
        </div>
      </template>

      <div class="space-y-4">
        <!-- 引擎权威告示 -->
        <div class="p-3 rounded-lg bg-amber-950/30 border border-amber-600/40 text-xs text-amber-200/90 leading-relaxed">
          <strong>📜 引擎收录准则 (monster_known_moves.gd)：</strong><br>
          仅列本档收录配置中的无条件基础招式（<code>every == 1</code>）。不表示曾实际施放，不保证下一招、命中或最终伤害。
        </div>

        <!-- 4 类白名单快速过滤 Tab -->
        <div class="flex flex-wrap items-center gap-1.5 border-b border-slate-800 pb-2" role="group" aria-label="按类型筛选基础招式">
          <n-button :aria-pressed="selectedMoveKindFilter === 'all'"
            size="tiny"
            :type="selectedMoveKindFilter === 'all' ? 'warning' : 'default'"
            secondary
            @click="selectedMoveKindFilter = 'all'"
          >
            全部招式 ({{ (activeMonster.skills || []).length }})
          </n-button>
          <n-button :aria-pressed="selectedMoveKindFilter === 'physical'"
            size="tiny"
            :type="selectedMoveKindFilter === 'physical' ? 'warning' : 'default'"
            secondary
            @click="selectedMoveKindFilter = 'physical'"
          >
            ⚔️ 物理招式 (physical)
          </n-button>
          <n-button :aria-pressed="selectedMoveKindFilter === 'magic'"
            size="tiny"
            :type="selectedMoveKindFilter === 'magic' ? 'warning' : 'default'"
            secondary
            @click="selectedMoveKindFilter = 'magic'"
          >
            ✨ 魔法招式 (magic)
          </n-button>
          <n-button :aria-pressed="selectedMoveKindFilter === 'status'"
            size="tiny"
            :type="selectedMoveKindFilter === 'status' ? 'warning' : 'default'"
            secondary
            @click="selectedMoveKindFilter = 'status'"
          >
            🌀 状态招式 (status)
          </n-button>
          <n-button :aria-pressed="selectedMoveKindFilter === 'mp_drain'"
            size="tiny"
            :type="selectedMoveKindFilter === 'mp_drain' ? 'warning' : 'default'"
            secondary
            @click="selectedMoveKindFilter = 'mp_drain'"
          >
            🧪 MP吸收 (mp_drain)
          </n-button>
        </div>

        <!-- 招式列表展示 -->
        <div role="region" aria-label="已知基础招式列表" tabindex="0" class="space-y-2 max-h-[300px] overflow-y-auto pr-1">
          <div v-if="getKnownBaseMovesList.length === 0" class="text-center py-8 text-gray-500 text-xs space-y-2" role="status">
            <p>当前分类下暂无已收录的无条件基础招式</p>
            <n-button v-if="selectedMoveKindFilter !== 'all'" size="tiny" secondary @click="selectedMoveKindFilter = 'all'">查看全部招式</n-button>
          </div>
          <div
            v-for="move in getKnownBaseMovesList"
            :key="move.name"
            class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 flex items-center justify-between text-xs"
          >
            <div class="space-y-0.5">
              <div class="flex items-center gap-2">
                <span class="font-bold text-amber-300">#{{ move.index }} {{ move.name }}</span>
                <n-tag size="tiny" :type="move.kind === 'magic' ? 'info' : move.kind === 'status' ? 'warning' : move.kind === 'mp_drain' ? 'success' : 'default'">
                  {{ move.kind_name }}
                </n-tag>
              </div>
              <div class="text-[10px] text-gray-400 font-mono">
                参数特征: {{ move.paramDesc }}
              </div>
            </div>
            <div class="text-right">
              <n-tag size="tiny" tertiary type="success">无条件基础项 (every: 1)</n-tag>
            </div>
          </div>
        </div>

        <!-- 底部返回按钮 (对齐 ReturnToDetail 焦点恢复断路器) -->
        <div class="pt-2 border-t border-slate-800 flex justify-end">
          <n-button type="primary" secondary size="small" @click="showKnownMovesInnerModal = false">
            ↩️ 返回当前详情 (ui_cancel 焦点恢复)
          </n-button>
        </div>
      </div>
    </n-modal>

    <!-- 工坊 3: 太古魔物生态抗性图谱与弱点基因逆向工程工坊 -->
    <div
      id="monster-gene-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-950 via-slate-900 to-emerald-950/70 border border-emerald-500/30 shadow-[0_0_35px_rgba(16,185,129,0.2)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部标章与导出 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
              v2.2.281 重磅实装
            </span>
            <span class="text-xs text-gray-400">魔物基因谱系 · 元素抗性硬化 · 弱点逆向解序</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>🧬</span> 太古魔物生态抗性图谱与弱点基因逆向工程工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            深入解析古龙、虚空异形、魔导机兵与冥界幽灵等家族的基因抗性护盾，通过分子级逆向工程推演元素硬化衰减、靶向锁定与再生抑制。
          </p>
        </div>

        <div class="studio-action-row flex items-center gap-2 shrink-0">
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingGene"
            @click="runGeneSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动基因逆向推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportMonsterGeneCertificate"
          >
            <template #icon><span>📜</span></template>
            导出基因工程方案书
          </n-button>
        </div>
      </div>

      <!-- 基因原型谱系 ({{ geneticTaxonomies.length }}) -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedTaxonId === taxon.id" @keydown.enter.self.prevent="selectedTaxonId = taxon.id" @keydown.space.self.prevent="selectedTaxonId = taxon.id"
          v-for="taxon in geneticTaxonomies"
          :key="taxon.id"
          class="keyboard-select-card p-3.5 rounded-xl border transition-all cursor-pointer flex flex-col justify-between"
          :class="selectedTaxonId === taxon.id
            ? 'bg-emerald-950/40 border-emerald-400 shadow-[0_0_15px_rgba(16,185,129,0.25)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectedTaxonId = taxon.id"
        >
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <span class="text-xl">{{ taxon.icon }}</span>
              <span class="text-[9px] px-1.5 py-0.5 rounded font-mono" :class="selectedTaxonId === taxon.id ? 'bg-emerald-500/30 text-emerald-200' : 'bg-slate-800 text-gray-400'">
                {{ taxon.tag }}
              </span>
            </div>
            <div class="font-bold text-xs text-gray-200">{{ taxon.name }}</div>
            <div class="text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-relaxed">{{ taxon.desc }}</div>
          </div>
          <div class="mt-2.5 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px]">
            <span class="text-gray-400">逆向弱点:</span>
            <span class="font-mono font-bold text-emerald-300">{{ taxon.weakness }}</span>
          </div>
        </div>
      </div>

      <!-- 核心工作台：双栏交互面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 relative z-10">
        <!-- 左侧：全息基因测序雷达视窗与指标卡片 -->
        <div class="lg:col-span-7 space-y-4">
          <!-- 全息基因雷达视窗 -->
          <div class="relative h-64 sm:h-72 rounded-xl bg-slate-950 border border-slate-800 overflow-hidden flex flex-col justify-between p-4 shadow-inner">
            <div class="absolute inset-0 pointer-events-none overflow-hidden flex items-center justify-center">
              <div
                class="absolute w-80 h-80 rounded-full blur-3xl transition-all duration-700 pointer-events-none"
                :style="{
                  background: currentTaxon.gradient,
                  opacity: (genePurity / 100 * 0.75 + 0.15).toFixed(2),
                  transform: `scale(${1 + resistanceHardening / 200})`
                }"
              ></div>
              <svg aria-hidden="true" focusable="false" class="w-64 h-64 opacity-50 animate-[spin_55s_linear_infinite]" viewBox="0 0 200 200">
                <circle cx="100" cy="100" r="85" fill="none" stroke="rgba(16,185,129,0.4)" stroke-width="1.5" stroke-dasharray="3 3" />
                <polygon points="100,20 170,70 150,150 50,150 30,70" fill="none" stroke="rgba(52,211,153,0.5)" stroke-width="1.2" />
                <circle cx="100" cy="100" r="35" fill="none" stroke="rgba(245,158,11,0.5)" stroke-width="1" stroke-dasharray="2 2" />
                <line x1="100" y1="20" x2="100" y2="180" stroke="rgba(16,185,129,0.3)" stroke-width="1" />
                <line x1="30" y1="70" x2="170" y2="70" stroke="rgba(16,185,129,0.3)" stroke-width="1" />
                <circle cx="100" cy="100" r="6" fill="rgba(16,185,129,0.9)" />
              </svg>
            </div>

            <!-- 顶部状态指示灯 -->
            <div class="relative z-10 flex items-center justify-between text-xs">
              <div class="flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-emerald-400 animate-pulse"></span>
                <span class="font-mono text-emerald-300 font-bold">GENE SEQUENCING ACTIVE</span>
                <span class="text-gray-400 font-mono text-[10px]">| 纯度 {{ genePurity }}%</span>
              </div>
              <div class="px-2 py-0.5 rounded bg-slate-900/80 border border-slate-700 text-[10px] font-mono text-amber-300">
                弱点熵: {{ vulnerabilityEntropy }}
              </div>
            </div>

            <!-- 中间标语 -->
            <div class="relative z-10 text-center my-auto">
              <div class="text-2xl font-black text-white/95 tracking-wider font-mono drop-shadow-[0_0_12px_rgba(16,185,129,0.8)]">
                {{ currentTaxon.name }}
              </div>
              <div class="text-xs text-emerald-200/80 mt-1 font-mono">
                穿透增伤: {{ calculatedVulnerabilityMultiplier }}x · 有效防御硬度: {{ calculatedEffectiveResistance }}%
              </div>
            </div>

            <!-- 底部性能微视窗 -->
            <div class="relative z-10 flex items-center justify-between pt-2 border-t border-slate-800/80 text-[11px] font-mono text-gray-400">
              <span>预期破防秒数: {{ calculatedBreakDuration }} 秒</span>
              <span class="text-emerald-400 font-bold">
                特异材料掉率: {{ calculatedMaterialDropChance }}%
              </span>
            </div>
          </div>

          <!-- 4 维物理与战斗指标卡片 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">弱点穿透增伤倍率</div>
              <div class="font-mono text-amber-400 font-bold text-sm mt-0.5">{{ calculatedVulnerabilityMultiplier }}x</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ reverseTargetingLock ? '靶向弱点暴击锁定' : '常规攻击判定' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">残留防御硬度</div>
              <div class="font-mono text-rose-400 font-bold text-sm mt-0.5">{{ calculatedEffectiveResistance }}%</div>
              <div class="text-[9px] text-gray-500 mt-0.5">硬化抗性衰减后</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">弱点打击破防时限</div>
              <div class="font-mono text-cyan-400 font-bold text-sm mt-0.5">{{ calculatedBreakDuration }}s</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ metabolicRate }}x 代谢反应速率</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">突变基因材料掉率</div>
              <div class="font-mono text-emerald-400 font-bold text-sm mt-0.5">{{ calculatedMaterialDropChance }}%</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ voidGeneSequencer ? '解序器增幅已启用' : '常规掉落基准' }}</div>
            </div>
          </div>

          <!-- 实时推演日志终端 -->
          <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 space-y-2 font-mono">
            <div class="flex items-center justify-between text-xs text-gray-400 pb-1.5 border-b border-slate-800">
              <span class="flex items-center gap-1.5 text-emerald-300 font-bold">
                <span>💻</span> 基因逆向工程推演日志 (Sequencing Terminal)
              </span>
              <span class="text-[10px] text-gray-500">解析度: 分子级</span>
            </div>
            <div tabindex="0" role="region" aria-label="可滚动内容" class="space-y-1 text-[11px] text-gray-300 max-h-28 overflow-y-auto custom-scrollbar">
              <div v-for="(log, idx) in geneSimLogs" :key="idx" class="flex items-start gap-1.5">
                <span class="text-emerald-400 select-none">&gt;</span>
                <span :class="log.includes('完成') || log.includes('成功') || log.includes('抑制') ? 'text-emerald-400' : 'text-gray-300'">{{ log }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 右侧：无极物理调优与基因控制 -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <div class="text-xs font-bold text-emerald-300 flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="flex items-center gap-1.5">
              <span>🎛️</span> 基因抗性参数微调 (Genetic Uniforms)
            </span>
            <button
              type="button"
              class="text-[10px] text-gray-400 hover:text-emerald-300 cursor-pointer"
              @click="resetGeneParams"
            >
              重置参数
            </button>
          </div>

          <!-- 基因畸变纯度 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>基因畸变纯度 (Gene Purity):</span>
              <span class="font-mono text-emerald-400 font-bold">{{ genePurity }} %</span>
            </div>
            <n-slider id="monsters-gene-purity" name="monsters-gene-purity" v-control-id v-control-label="'基因畸变纯度 (Gene Purity)'" v-model:value="genePurity" :min="50" :max="100" :step="1" />
            <div class="flex justify-between text-[9px] text-gray-500">
              <span>50% 杂合体</span>
              <span>80% 深度变异</span>
              <span>100% 纯正太古</span>
            </div>
          </div>

          <!-- 元素抗性硬化度 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>元素抗性硬化度 (Resistance Hardening):</span>
              <span class="font-mono text-amber-400 font-bold">{{ resistanceHardening }} %</span>
            </div>
            <n-slider id="monsters-resistance-hardening" name="monsters-resistance-hardening" v-control-id v-control-label="'元素抗性硬化度 (Resistance Hardening)'" v-model:value="resistanceHardening" :min="10" :max="90" :step="1" />
          </div>

          <!-- 突变活性代谢率 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>突变活性代谢率 (Metabolic Rate):</span>
              <span class="font-mono text-cyan-400 font-bold">{{ metabolicRate }}x</span>
            </div>
            <n-slider id="monsters-metabolic-rate" name="monsters-metabolic-rate" v-control-id v-control-label="'突变活性代谢率 (Metabolic Rate)'" v-model:value="metabolicRate" :min="1.0" :max="5.0" :step="0.1" />
          </div>

          <!-- 逆向弱点暴露熵 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>逆向弱点暴露熵 (Vulnerability Entropy):</span>
              <span class="font-mono text-purple-400 font-bold">{{ vulnerabilityEntropy }}</span>
            </div>
            <n-slider id="monsters-vulnerability-entropy" name="monsters-vulnerability-entropy" v-control-id v-control-label="'逆向弱点暴露熵 (Vulnerability Entropy)'" v-model:value="vulnerabilityEntropy" :min="1.0" :max="10.0" :step="0.1" />
          </div>

          <!-- 3 项生物战术开关 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🎯</span> 逆向基因靶向锁定 (100% 弱点暴击)
              </span>
              <n-switch id="monsters-reverse-targeting-lock" name="monsters-reverse-targeting-lock" v-control-id aria-label="逆向基因靶向锁定 (100% 弱点暴击)" v-model:value="reverseTargetingLock" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🧪</span> 细胞自愈再生抑制剂 (阻断每回合再生)
              </span>
              <n-switch id="monsters-regen-inhibitor" name="monsters-regen-inhibitor" v-control-id aria-label="细胞自愈再生抑制剂 (阻断每回合再生)" v-model:value="regenInhibitor" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>✨</span> 虚空变异基因解序器 (稀有基因掉落)
              </span>
              <n-switch id="monsters-void-gene-sequencer" name="monsters-void-gene-sequencer" v-control-id aria-label="虚空变异基因解序器 (稀有基因掉落)" v-model:value="voidGeneSequencer" size="small" />
            </div>
          </div>
        </div>
      </div>

      <!-- 下方：Godot 4.6 LTS 底层脚本契约矩阵 -->
      <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-4 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="bestiary-src-title flex items-center gap-2">
              <span class="text-xs font-bold text-emerald-300 font-mono">GODOT 4.6 LTS ARCHITECTURE SPEC</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">纯粹 RefCounted 离线解算</span>
            </div>
            <div class="text-xs text-gray-400 mt-0.5">基因逆向工程、元素抗性硬化与再生抑制控制器</div>
          </div>

          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div class="src-tabs-strip flex rounded-lg bg-slate-900 p-0.5 border border-slate-800 text-xs font-mono">
              <button :aria-pressed="activeGeneCodeTab === 'reverse'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeGeneCodeTab === 'reverse' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeGeneCodeTab = 'reverse'"
              >
                gene_reverse_engineering.gd
              </button>
              <button :aria-pressed="activeGeneCodeTab === 'affinity'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeGeneCodeTab === 'affinity' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeGeneCodeTab = 'affinity'"
              >
                taxonomic_affinity.gd
              </button>
              <button :aria-pressed="activeGeneCodeTab === 'inhibitor'"
                type="button"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeGeneCodeTab === 'inhibitor' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeGeneCodeTab = 'inhibitor'"
              >
                regen_inhibition.gd
              </button>
            </div>
            <n-button
              size="small"
              type="info"
              secondary
              round
              @click="copyGeneCode"
            >
              复制源码
            </n-button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="图表或源码" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentGeneCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- 👾 工坊 4: 全域深渊魔物生态变异、词缀遗传谱系与世界首领狂暴推演工坊 (Abyss Mutation & Affix Studio v2.2.301) -->
    <div
      id="abyss-mutation-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-purple-950/80 via-slate-900/90 to-red-950/80 border border-purple-500/40 shadow-[0_0_40px_rgba(168,85,247,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-purple-600/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute -left-20 -bottom-20 w-72 h-72 bg-red-600/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与操作区 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-purple-900/60 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-black font-mono bg-purple-500/20 text-purple-300 border border-purple-500/40">
              ABYSS MUTATION &amp; OVERDRIVE v2.2.301
            </span>
            <span class="text-xs text-purple-300/80 font-mono">深渊魔物生态与狂暴破限工坊</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 tracking-wide">
            <span>👾</span> 全域深渊魔物生态变异、词缀遗传谱系与世界首领狂暴推演工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于 Godot 4.6 LTS 实时仿真：解算深渊暗物质侵蚀、词缀代际杂交隐性遗传、世界首领狂暴过载阈值与硬直脱壳机制，打造高危生态战术推演沙盘。
          </p>
        </div>

        <div class="flex items-center gap-2 flex-wrap self-start md:self-auto">
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="resetAbyssParameters"
          >
            重置参数
          </n-button>
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingAbyss"
            @click="runAbyssSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动突变狂暴推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportAbyssMutationCertificate"
          >
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 四阶变异原型矩阵 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedAbyssArchetypeId === archetype.id" @keydown.enter.self.prevent="selectedAbyssArchetypeId = archetype.id" @keydown.space.self.prevent="selectedAbyssArchetypeId = archetype.id"
          v-for="archetype in abyssArchetypes"
          :key="archetype.id"
          class="keyboard-select-card p-4 rounded-xl cursor-pointer transition-all duration-300 border text-left"
          :class="selectedAbyssArchetypeId === archetype.id
            ? 'bg-purple-900/40 border-purple-400 shadow-[0_0_20px_rgba(168,85,247,0.3)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-purple-600/50'"
          @click="selectedAbyssArchetypeId = archetype.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ archetype.icon }}</span>
            <n-tag size="tiny" :type="archetype.tagType" round>{{ archetype.threat }}</n-tag>
          </div>
          <div class="font-bold text-sm text-gray-100">{{ archetype.name }}</div>
          <div class="text-[11px] text-purple-300/80 font-mono mt-0.5">{{ archetype.title }}</div>
          <p class="text-xs text-gray-400 mt-2 line-clamp-2 leading-relaxed">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>基底战力: {{ archetype.baseCp.toLocaleString() }}</span>
            <span class="text-red-400">秒伤: {{ archetype.baseDps.toLocaleString() }}</span>
          </div>
        </div>
      </div>

      <!-- 核心调控滑块与高能开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 relative z-10">
        <!-- 左侧参数微调 -->
        <div class="lg:col-span-7 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
              <span>⚙️</span> 连续变异与词缀演化参数微调
            </span>
            <span class="text-[11px] font-mono text-purple-400">Continuous Mutation Dynamics</span>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">以太侵蚀深度 (Erosion Depth):</span>
                <span class="font-mono text-purple-400 font-bold">{{ mutationErosionDepth }}%</span>
              </div>
              <n-slider id="monsters-mutation-erosion-depth" name="monsters-mutation-erosion-depth" v-control-id v-control-label="'以太侵蚀深度 (Erosion Depth)'" v-model:value="mutationErosionDepth" :min="10" :max="100" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>微量侵蚀 (10%)</span>
                <span>标准畸变 (50%)</span>
                <span>完全暗物质化 (100%)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">词缀遗传代数 (Inheritance Generations):</span>
                <span class="font-mono text-amber-400 font-bold">{{ affixInheritanceGen }} 代</span>
              </div>
              <n-slider id="monsters-affix-inheritance-gen" name="monsters-affix-inheritance-gen" v-control-id v-control-label="'词缀遗传代数 (Inheritance Generations)'" v-model:value="affixInheritanceGen" :min="1" :max="12" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>初代突变 (1代)</span>
                <span>跨代嵌合 (6代)</span>
                <span>太古终极纯合 (12代)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">狂暴临界血线 (Berserk HP Threshold):</span>
                <span class="font-mono text-red-400 font-bold">{{ berserkThresholdRatio }}%</span>
              </div>
              <n-slider id="monsters-berserk-threshold-ratio" name="monsters-berserk-threshold-ratio" v-control-id v-control-label="'狂暴临界血线 (Berserk HP Threshold)'" v-model:value="berserkThresholdRatio" :min="15" :max="50" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>濒死狂暴 (15%)</span>
                <span>半血超频 (30%)</span>
                <span>起手狂暴 (50%)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">狂暴破防易伤率 (Stagger Vulnerability Multiplier):</span>
                <span class="font-mono text-cyan-400 font-bold">{{ staggerVulnerability.toFixed(1) }}x</span>
              </div>
              <n-slider id="monsters-stagger-vulnerability" name="monsters-stagger-vulnerability" v-control-id v-control-label="'狂暴破防易伤率 (Stagger Vulnerability Multiplier)'" v-model:value="staggerVulnerability" :min="1.2" :max="4.0" :step="0.1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>常规易伤 (1.2x)</span>
                <span>深度硬直 (2.5x)</span>
                <span>毁灭穿透 (4.0x)</span>
              </div>
            </div>
          </div>

          <!-- 三大高能保障开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">深渊突变基因阻断锁 (Abyss Gene Damper)</div>
                <div class="text-[11px] text-gray-400">阻断不可逆恶性畸变扩散，理智阈值保底 +25%，免疫全域精神崩溃</div>
              </div>
              <n-switch id="monsters-abyss-gene-damper-enabled" name="monsters-abyss-gene-damper-enabled" v-control-id aria-label="深渊突变基因阻断锁 (Abyss Gene Damper)" v-model:value="abyssGeneDamperEnabled" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">远古首领词缀逆转环 (Boss Affix Inverter)</div>
                <div class="text-[11px] text-gray-400">将敌方首领狂暴死星词缀逆转为对光之战士全员生效的暴击增益光环</div>
              </div>
              <n-switch id="monsters-boss-affix-inverter-enabled" name="monsters-boss-affix-inverter-enabled" v-control-id aria-label="远古首领词缀逆转环 (Boss Affix Inverter)" v-model:value="bossAffixInverterEnabled" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">999999 破限暴击承伤脱壳 (Breakthrough Decoupling)</div>
                <div class="text-[11px] text-gray-400">承受单发百万级真伤暴击时强制触发 4.5 秒阶段性硬直脱壳，防止瞬间团灭</div>
              </div>
              <n-switch id="monsters-breakthrough-decoupling-enabled" name="monsters-breakthrough-decoupling-enabled" v-control-id aria-label="999999 破限暴击承伤脱壳 (Breakthrough Decoupling)" v-model:value="breakthroughDecouplingEnabled" size="small" />
            </div>
          </div>
        </div>

        <!-- 右侧指标计算与沙盘推演 -->
        <div class="lg:col-span-5 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>📊</span> 实时解算深渊生态与狂暴能效
              </span>
              <n-tag size="tiny" type="error" round>Overdrive Resolved</n-tag>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-purple-950/30 border border-purple-700/40">
                <div class="text-[11px] text-gray-400">变异魔物总战力</div>
                <div class="text-lg font-black text-purple-300 font-mono mt-0.5">{{ calculatedMutantCp.toLocaleString() }} CP</div>
                <div class="text-[10px] text-purple-400/80 mt-0.5">多维词缀加权系数</div>
              </div>

              <div class="p-3 rounded-lg bg-red-950/30 border border-red-700/40">
                <div class="text-[11px] text-gray-400">狂暴极限秒伤</div>
                <div class="text-lg font-black text-red-300 font-mono mt-0.5">{{ calculatedBerserkDps.toLocaleString() }} DPS</div>
                <div class="text-[10px] text-red-400/80 mt-0.5">临界血线暴击过载</div>
              </div>

              <div class="p-3 rounded-lg bg-amber-950/30 border border-amber-700/40">
                <div class="text-[11px] text-gray-400">词缀遗传纯度</div>
                <div class="text-lg font-black text-amber-300 font-mono mt-0.5">{{ calculatedAffixPurity }}%</div>
                <div class="text-[10px] text-amber-400/80 mt-0.5">代际杂交显性纯合率</div>
              </div>

              <div class="p-3 rounded-lg bg-cyan-950/30 border border-cyan-700/40">
                <div class="text-[11px] text-gray-400">灾厄危险评级</div>
                <div class="text-sm font-black text-cyan-300 font-mono mt-1">{{ calculatedThreatRank }}</div>
                <div class="text-[10px] text-cyan-400/80 mt-0.5">太古猎人协会认证</div>
              </div>
            </div>
          </div>

          <!-- 推演状态指示器 -->
          <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">五阶段突变推演进度:</span>
              <span class="font-mono text-purple-400 font-bold">{{ abyssSimStep }}/5 阶段</span>
            </div>
            <n-progress
              type="line"
              :percentage="(abyssSimStep / 5) * 100"
              :status="abyssSimStep === 5 ? 'success' : 'info'"
              :show-indicator="false"
              processing
            />
            <div class="text-[11px] text-gray-300 font-mono bg-slate-900/90 p-2 rounded border border-slate-800/80 min-h-[48px] flex items-center">
              <span>{{ abyssSimCurrentLog }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 实机驱动源码展台 -->
      <div class="bg-slate-900/80 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-3 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div class="flex items-center gap-2">
            <span class="text-sm font-bold text-gray-200">Godot 4.6 LTS 实机引擎源码架构展台</span>
            <n-tag size="tiny" type="warning" round>RefCounted 零开销架构</n-tag>
          </div>
          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800">
              <button :aria-pressed="activeAbyssCodeTab === 'pipeline'"
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAbyssCodeTab === 'pipeline' ? 'bg-purple-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAbyssCodeTab = 'pipeline'"
              >
                abyss_mutation_pipeline.gd
              </button>
              <button :aria-pressed="activeAbyssCodeTab === 'overdrive'"
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAbyssCodeTab === 'overdrive' ? 'bg-purple-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAbyssCodeTab = 'overdrive'"
              >
                boss_berserk_overdrive.gd
              </button>
              <button :aria-pressed="activeAbyssCodeTab === 'lineage'"
                type="button"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAbyssCodeTab === 'lineage' ? 'bg-purple-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAbyssCodeTab = 'lineage'"
              >
                affix_lineage_broker.gd
              </button>
            </div>
            <n-button size="small" type="primary" secondary round @click="copyAbyssCode">
              复制源码
            </n-button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="图表或源码" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentAbyssCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- v2.2.330: 全域魔物生态全息图鉴、弱点抗性雷达与稀有掉落沙盘工坊 -->
    <div
      id="weakness-radar-drop-studio"
      class="weakness-drop-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-900/95 via-emerald-950/20 to-slate-900/95 border border-emerald-500/30 shadow-[0_0_35px_rgba(16,185,129,0.12)] space-y-6 relative overflow-hidden"
    >
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-500/20 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-mono font-bold text-xs border border-emerald-500/30">
              WEAKNESS RADAR &amp; RARE DROP STUDIO v2.2.330
            </span>
            <span class="text-xs text-emerald-400 font-mono">Ecology Hologram &amp; Pity Matrix Pipeline</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2">
            <span>🎯</span> 全域魔物生态全息图鉴、弱点抗性雷达与稀有掉落沙盘工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            收录全域百种魔物六相元素抗性雷达、弱点过载瘫痪判定、盗贼神兵必定顺手牵羊与太古隐藏掉落伪随机防非保底引擎。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button
            type="success"
            size="small"
            round
            secondary
            :loading="isSimulatingWeaknessDrop"
            @click="runWeaknessDropSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动掉落沙盘推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportWeaknessDropCertificate"
          >
            <template #icon><span>📜</span></template>
            导出猎魔掉落方案书
          </n-button>
        </div>
      </div>

      <!-- 魔物生态原型 ({{ weaknessDropArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        <div role="button" tabindex="0" :aria-pressed="selectedDropArchetypeId === arch.id" @keydown.enter.self.prevent="selectDropArchetype(arch.id)" @keydown.space.self.prevent="selectDropArchetype(arch.id)"
          v-for="arch in weaknessDropArchetypes"
          :key="arch.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative"
          :class="selectedDropArchetypeId === arch.id ? 'bg-emerald-950/40 border-emerald-400 shadow-[0_0_20px_rgba(16,185,129,0.3)]' : 'bg-slate-800/40 border-slate-700/60 hover:border-emerald-500/40'"
          @click="selectDropArchetype(arch.id)"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 border border-emerald-500/30">
              {{ arch.tag }}
            </span>
          </div>
          <div class="font-bold text-sm text-white">{{ arch.name }}</div>
          <div class="text-xs text-emerald-300 font-mono mt-0.5">{{ arch.subtitle }}</div>
          <div class="text-[11px] text-gray-400 mt-2 leading-relaxed">{{ arch.desc }}</div>
          <div class="mt-3 pt-2 border-t border-slate-700/40 flex items-center justify-between text-[11px] font-mono">
            <span class="text-gray-400">弱点易伤倍率</span>
            <span class="text-emerald-400 font-bold">{{ arch.weaknessMultiplier }}</span>
          </div>
        </div>
      </div>

      <!-- 参数调节与开关控制网格 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-5 rounded-xl border border-slate-800">
        <!-- 4 滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>⚙️</span> 生态掉率与弱点穿透参数微调
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">全域稀有掉落运气暴击增幅 (倍率)</span>
              <span class="text-emerald-400 font-mono font-bold">{{ dropRateLuckMultiplier.toFixed(1) }}x</span>
            </div>
            <n-slider id="monsters-drop-rate-luck-multiplier" name="monsters-drop-rate-luck-multiplier" v-control-id v-control-label="'全域稀有掉落运气暴击增幅 (倍率)'" v-model:value="dropRateLuckMultiplier" :min="1.0" :max="10.0" :step="0.5" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">属性弱点极限穿透深度 (%)</span>
              <span class="text-amber-400 font-mono font-bold">{{ weaknessElementalPenetration }} %</span>
            </div>
            <n-slider id="monsters-weakness-elemental-penetration" name="monsters-weakness-elemental-penetration" v-control-id v-control-label="'属性弱点极限穿透深度 (%)'" v-model:value="weaknessElementalPenetration" :min="20" :max="90" :step="2" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">太古秘宝保底触发阈值 (击杀频次)</span>
              <span class="text-cyan-400 font-mono font-bold">{{ abyssDropPityThreshold }} 击杀</span>
            </div>
            <n-slider id="monsters-abyss-drop-pity-threshold" name="monsters-abyss-drop-pity-threshold" v-control-id v-control-label="'太古秘宝保底触发阈值 (击杀频次)'" v-model:value="abyssDropPityThreshold" :min="10" :max="100" :step="5" />
          </div>

          <div>
            <div class="flex justify-between text-xs mb-1">
              <span class="text-gray-300">生态种群游荡遭遇密度 (%)</span>
              <span class="text-purple-400 font-mono font-bold">{{ monstersEcologySpawnDensity }} %</span>
            </div>
            <n-slider id="monsters-monsters-ecology-spawn-density" name="monsters-monsters-ecology-spawn-density" v-control-id v-control-label="'生态种群游荡遭遇密度 (%)'" v-model:value="monstersEcologySpawnDensity" :min="50" :max="200" :step="10" />
          </div>
        </div>

        <!-- 3 开关与实时数据 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-300 tracking-wider font-mono uppercase flex items-center gap-1.5">
            <span>🎁</span> 猎魔特权与保底防非机制
          </div>

          <div class="space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">盗贼大师必定顺手牵羊神兵</div>
                <div class="text-gray-400 text-[11px]">发动偷窃技能时 100% 盗取首领稀有槽位</div>
              </div>
              <n-switch id="monsters-stolen-item-guaranteed-drop" name="monsters-stolen-item-guaranteed-drop" v-control-id aria-label="盗贼大师必定顺手牵羊神兵" v-model:value="stolenItemGuaranteedDrop" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">弱点属性过载绝对瘫痪麻痹</div>
                <div class="text-gray-400 text-[11px]">连续击中 3 次弱点属性触发强制眩晕</div>
              </div>
              <n-switch id="monsters-elemental-overload-stun" name="monsters-elemental-overload-stun" v-control-id aria-label="弱点属性过载绝对瘫痪麻痹" v-model:value="elementalOverloadStun" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded bg-slate-900/80 border border-slate-800">
              <div class="text-xs">
                <div class="text-white font-medium">太古隐藏秘宝无尽保底防非</div>
                <div class="text-gray-400 text-[11px]">达到阈值必定由系统补发最高阶太古武器</div>
              </div>
              <n-switch id="monsters-infinite-drop-pity-system" name="monsters-infinite-drop-pity-system" v-control-id aria-label="太古隐藏秘宝无尽保底防非" v-model:value="infiniteDropPitySystem" />
            </div>
          </div>

          <!-- 4 项实时综合解算指标 -->
          <div class="grid grid-cols-2 gap-3 pt-1">
            <div class="p-2.5 rounded bg-slate-900 border border-emerald-500/20 text-center">
              <div class="text-[11px] text-gray-400">综合稀有掉率</div>
              <div class="text-lg font-mono font-black text-emerald-400">{{ calculatedDropMetrics.effectiveDropRate }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-emerald-500/20 text-center">
              <div class="text-[11px] text-gray-400">弱点易伤增幅</div>
              <div class="text-lg font-mono font-black text-amber-400">{{ calculatedDropMetrics.weaknessMultiplier }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-emerald-500/20 text-center">
              <div class="text-[11px] text-gray-400">保底期望击杀</div>
              <div class="text-lg font-mono font-black text-cyan-400">{{ calculatedDropMetrics.expectedKillsToPity }}</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900 border border-emerald-500/20 text-center">
              <div class="text-[11px] text-gray-400">猎魔大师评级</div>
              <div class="text-lg font-mono font-black text-purple-400">{{ calculatedDropMetrics.hunterRank }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条 -->
      <div v-if="isSimulatingWeaknessDrop" class="space-y-2 bg-slate-950/80 p-4 rounded-xl border border-emerald-500/30">
        <div class="flex justify-between text-xs font-mono">
          <span class="text-emerald-300 flex items-center gap-2">
            <span class="animate-spin">🔄</span> {{ dropSimulationStages[currentDropSimStage] }}
          </span>
          <span class="text-gray-400">{{ (currentDropSimStage + 1) * 20 }}%</span>
        </div>
        <n-progress type="line" :percentage="(currentDropSimStage + 1) * 20" :show-indicator="false" status="success" />
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="space-y-3 bg-slate-950/80 p-4 rounded-xl border border-slate-800">
        <div class="bestiary-drop-src-head flex flex-wrap items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="bestiary-src-title flex items-center gap-2">
            <span class="text-xs font-bold text-gray-300 font-mono">GODOT 4.6 LTS BESTIARY &amp; DROP ENGINE</span>
            <n-tag size="small" type="success" round>res://scripts/combat/monsters/</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <n-radio-group id="monsters-active-drop-script-tab" name="monsters-active-drop-script-tab" v-control-id aria-label="弱点雷达与稀有掉落源码" class="src-tabs-strip" v-model:value="activeDropScriptTab" size="small">
              <n-radio-button value="weakness_radar">弱点雷达解算器</n-radio-button>
              <n-radio-button value="pity_system">太古保底掉落引擎</n-radio-button>
              <n-radio-button value="ecology_spawn">生态繁衍生成总监</n-radio-button>
            </n-radio-group>
            <n-button type="info" size="tiny" secondary round @click="copyDropScript">
              复制当前脚本
            </n-button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="图表或源码" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentDropScriptCode }}</code></pre>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'

// VOL.17「资料来源与延伸检索」原文（99 条）
const vol17Sources: { title: string; type: string; url: string }[] = [
  {"title": "[EARTH] NASA：Earth Facts", "type": "科学机构。 地球形成与基本事实。", "url": "https://science.nasa.gov/earth/facts/"},
  {"title": "[MOON] NASA：Moon Facts", "type": "科学机构。 尚未发现月球本土生命的证据。", "url": "https://science.nasa.gov/moon/facts/"},
  {"title": "[ASTRO] NASA Astrobiology：About", "type": "科学机构。 地外生命的证据状态；宜居条件不等于已经发现生命。", "url": "https://astrobiology.nasa.gov/about/"},
  {"title": "[DINO] 伦敦自然历史博物馆：恐龙 A–Z 图鉴", "type": "博物馆。 恐龙名称与各个体条目的年代、体形、食性入口。", "url": "https://www.nhm.ac.uk/discover/dino-directory/name/name-az-all/gallery.html"},
  {"title": "[PALEO] Smithsonian：古生物学与史前生命资料", "type": "博物馆。 主题检索入口；包括早期动物、海生爬行动物、古鲸与巨型哺乳动物。", "url": "https://naturalhistory.si.edu/education/teaching-resources/paleontology"},
  {"title": "[MEG] 伦敦自然历史博物馆：巨齿鲨", "type": "博物馆。 已灭绝；体型估计会随研究变化，本文不采用夸张的确定尺寸。", "url": "https://www.nhm.ac.uk/discover/megalodon--the-truth-about-the-largest-shark-that-ever-lived.html"},
  {"title": "[TITAN] 佛罗里达自然历史博物馆：Titanoboa", "type": "博物馆。", "url": "https://www.floridamuseum.ufl.edu/100-years/object/titanoboa/"},
  {"title": "[ZOO] 圣迭戈动物园：动物资料库", "type": "动物保育机构。 现生陆地动物的检索入口。", "url": "https://animals.sandiegozoo.org/animals"},
  {"title": "[OCEAN] Smithsonian Ocean：海洋生物", "type": "博物馆。 海洋动物资料入口。", "url": "https://ocean.si.edu/ocean-life"},
  {"title": "[SHJ] 《山海经》原文与分卷目录", "type": "古籍原文。 古籍证实的是文本中有该记载，不等于证实实体存在。", "url": "https://zh.wikisource.org/wiki/山海經"},
  {"title": "[SHJN] 《山海经·大荒北经》", "type": "古籍原文。 蚩尤、应龙、女魃相关叙事。", "url": "https://zh.wikisource.org/wiki/山海經/大荒北經"},
  {"title": "[SHJS] 《山海经·南山经》", "type": "古籍原文。", "url": "https://zh.wikisource.org/wiki/山海經/南山經"},
  {"title": "[SHJW] 《山海经·西山经》", "type": "古籍原文。", "url": "https://zh.wikisource.org/wiki/山海經/西山經"},
  {"title": "[CHI] ChinaKnowledge：Chi You 蚩尤", "type": "学术性历史资料。 传统叙事中的战争与兵器相关形象。", "url": "https://www.chinaknowledge.de/History/Myth/personschiyou.html"},
  {"title": "[CMY] 中国神话：人物、异兽与不同传统索引", "type": "二级索引。 不同古籍与后世信仰存在异文，不视为统一设定。", "url": "https://en.wikipedia.org/wiki/Chinese_mythology"},
  {"title": "[SHIJI] 《史记》原文目录", "type": "史籍原文。 史籍也含传说与作者时代观念，需要与现代史学、考古区分。", "url": "https://zh.wikisource.org/wiki/史記"},
  {"title": "[SANGUO] 《三国志》原文目录", "type": "史籍原文。 人物现实身份与小说改写分开。", "url": "https://zh.wikisource.org/wiki/三國志"},
  {"title": "[JTTW] 《西游记》原文、百回目录", "type": "文学原作。 妖怪身份以小说为准，不混入影视独创设定。", "url": "https://zh.wikisource.org/wiki/西遊記"},
  {"title": "[FENG] 《封神演义》原文、百回目录", "type": "文学原作。 小说角色不是可考商周史中的超自然事实。", "url": "https://zh.wikisource.org/wiki/封神演義"},
  {"title": "[DIYU] Diyu：地狱、十殿与民间冥府", "type": "二级索引。 概览；不同地区、宗派与文本的层次、职责不同。", "url": "https://en.wikipedia.org/wiki/Diyu"},
  {"title": "[TEN] 大都会艺术博物馆：南宋《十王图》", "type": "博物馆。 十王图像与审判传统的文化证据。", "url": "https://www.metmuseum.org/art/collection/search/44509"},
  {"title": "[TEN2] 松本市立博物馆：地狱入口与十王", "type": "博物馆。 十王作为亡者审判者，以及印度、中国、日本之间的传承。", "url": "https://matsumoto-city-museum.jp/exhibitions/3526"},
  {"title": "[GRMON] Theoi：希腊神话怪物目录", "type": "古典文献汇编。 可进入条目查看古代作者、作品与引文。", "url": "https://www.theoi.com/greek-mythology/bestiary.html"},
  {"title": "[GRHELL] Theoi：希腊冥界神祇", "type": "古典文献汇编。", "url": "https://www.theoi.com/greek-mythology/underworld-gods.html"},
  {"title": "[NORSE] 日耳曼／北欧神祇索引", "type": "二级索引。", "url": "https://en.wikipedia.org/wiki/List_of_Germanic_deities"},
  {"title": "[EDDA] 《散文埃达》英译本", "type": "文学／神话原典译本。", "url": "https://www.gutenberg.org/ebooks/18947"},
  {"title": "[EGYPT] 古埃及神祇索引", "type": "二级索引。", "url": "https://en.wikipedia.org/wiki/List_of_Egyptian_deities"},
  {"title": "[MESO] 美索不达米亚神祇索引", "type": "二级索引。", "url": "https://en.wikipedia.org/wiki/List_of_Mesopotamian_deities"},
  {"title": "[JAPAN] 日本传说生物索引", "type": "二级索引。", "url": "https://en.wikipedia.org/wiki/List_of_legendary_creatures_from_Japan"},
  {"title": "[HINDU] 印度教神祇索引", "type": "二级索引。", "url": "https://en.wikipedia.org/wiki/Hindu_deities"},
  {"title": "[RAM] 《罗摩衍那》英译本", "type": "史诗原典译本。", "url": "https://www.gutenberg.org/ebooks/24869"},
  {"title": "[GLOBAL] 传说生物分类索引", "type": "二级索引。 仅作为跨地区名称的继续检索入口。", "url": "https://en.wikipedia.org/wiki/Lists_of_legendary_creatures"},
  {"title": "[DEMON] 宗教与恶魔学中的恶魔名称索引", "type": "二级索引。 并非所有名称来自同一经典、宗派或时代。", "url": "https://en.wikipedia.org/wiki/List_of_theological_demons"},
  {"title": "[BIBLE] 《圣经》：约伯记40—41章、启示录9／12／13／20章", "type": "宗教经典。 用来区分经典中的巨兽、撒旦、深渊和后世恶魔学。", "url": "https://www.biblegateway.com/passage/?search=Job%2040-41%3BRevelation%209%3BRevelation%2012-13%3BRevelation%2020&version=KJV"},
  {"title": "[QURAN] 《古兰经》18:50", "type": "宗教经典。 伊布利斯被称为精灵，不将所有精灵等同恶魔。", "url": "https://quran.com/18/50"},
  {"title": "[GOETIA] 《所罗门的小钥匙／Goetia》", "type": "历史恶魔学文本。 只摘录文化形象，不提供召唤或实践步骤。", "url": "https://www.esotericarchives.com/solomon/goetia.htm"},
  {"title": "[HISTORY] World History Encyclopedia：人物与古代史", "type": "历史百科。 历史人物概览与检索入口。", "url": "https://www.worldhistory.org/"},
  {"title": "[FF1] Final Fantasy I：作品、人物与剧情索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_(video_game)"},
  {"title": "[FF2] Final Fantasy II：作品、人物与剧情索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_II"},
  {"title": "[FF3] Final Fantasy III：作品、人物与剧情索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_III"},
  {"title": "[FF4] Final Fantasy IV：作品与版本索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_IV"},
  {"title": "[FF4CHAR] FF4 与月之归还：人物、造物主与 Maenad", "type": "二级作品资料。 重点核对月球剧情、人物身份与造物主。", "url": "https://en.wikipedia.org/wiki/Characters_of_Final_Fantasy_IV_and_The_After_Years"},
  {"title": "[TAYOFF] Square Enix 官方发行页：FF4 The After Years", "type": "发行商。 续作背景、十个章节、月相与3D版。", "url": "https://store.steampowered.com/app/346830/FINAL_FANTASY_IV_THE_AFTER_YEARS/"},
  {"title": "[TAY] FF4 The After Years：剧情与发行版本索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_IV:_The_After_Years"},
  {"title": "[FF4BOSS] FF4 敌人及 Boss 名称索引", "type": "玩家维护索引。 补充检索入口；本次未能直接读取此站完整页面，细分版本须以游戏内图鉴为准。", "url": "https://finalfantasy.fandom.com/wiki/Final_Fantasy_IV_enemies"},
  {"title": "[FF5] Final Fantasy V：作品与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_V"},
  {"title": "[FF6] Final Fantasy VI：作品与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_VI"},
  {"title": "[FFM] 最终幻想系列重复出现的元素", "type": "二级作品资料。 同名怪物／召唤兽跨代未必是同一实体。", "url": "https://en.wikipedia.org/wiki/Recurring_elements_in_the_Final_Fantasy_series"},
  {"title": "[FFD] Final Fantasy Dimensions：剧情、帝国与 Elgo", "type": "玩家维护资料。", "url": "https://finalfantasy.fandom.com/wiki/Final_Fantasy_Dimensions"},
  {"title": "[FFDE] Chaos Elgo：最终战条目", "type": "玩家维护资料。 普通、暗、光形态；本文不收录未核验的具体伤害数值。", "url": "https://finalfantasy.fandom.com/wiki/Chaos_Elgo"},
  {"title": "[ER] Elden Ring：作品与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Elden_Ring"},
  {"title": "[DARK] Dark Souls：作品与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Dark_Souls"},
  {"title": "[BLOOD] Bloodborne：作品与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Bloodborne"},
  {"title": "[DIABLO] Diablo：世界观与系列", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Diablo_(series)"},
  {"title": "[MC] Minecraft：生物与游戏内容", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Minecraft"},
  {"title": "[DQ] Dragon Quest：角色与怪物", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Dragon_Quest"},
  {"title": "[DB] Dragon Ball：角色索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Dragon_Ball_characters"},
  {"title": "[NARUTO] Naruto：角色与尾兽", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Naruto_characters"},
  {"title": "[OPM] One-Punch Man：角色索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_One-Punch_Man_characters"},
  {"title": "[KIM] Demon Slayer：角色索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Demon_Slayer:_Kimetsu_no_Yaiba_characters"},
  {"title": "[JJK] Jujutsu Kaisen：角色索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Jujutsu_Kaisen_characters"},
  {"title": "[BLEACH] Bleach：角色索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Bleach_characters"},
  {"title": "[EVA] Evangelion：使徒索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Angels_in_Neon_Genesis_Evangelion"},
  {"title": "[SAILOR] 美少女战士角色：反派与阵营索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/List_of_Sailor_Moon_characters"},
  {"title": "[LOVE1] H. P. Lovecraft：《克苏鲁的呼唤》原文", "type": "文学原作。", "url": "https://www.hplovecraft.com/writings/texts/fiction/cc.aspx"},
  {"title": "[LOVE2] H. P. Lovecraft：《梦寻秘境卡达斯》原文", "type": "文学原作。", "url": "https://www.hplovecraft.com/writings/texts/fiction/dq.aspx"},
  {"title": "[LOVE3] H. P. Lovecraft：《疯狂山脉》原文", "type": "文学原作。", "url": "https://www.hplovecraft.com/writings/texts/fiction/mm.aspx"},
  {"title": "[LOVE4] H. P. Lovecraft：《暗夜呢喃》原文", "type": "文学原作。", "url": "https://www.hplovecraft.com/writings/texts/fiction/wid.aspx"},
  {"title": "[LOVE5] H. P. Lovecraft：《敦威治恐怖事件》原文", "type": "文学原作。", "url": "https://www.hplovecraft.com/writings/texts/fiction/dh.aspx"},
  {"title": "[FF4MOON] FF4 月之地下溪谷：敌人与首领资料", "type": "玩家维护资料。 补充检索入口；本次未能直接读取此站完整页面，译名与具体版本须以游戏内图鉴为准。", "url": "https://finalfantasy.fandom.com/wiki/Lunar_Subterrane"},
  {"title": "[FF7] Final Fantasy VII：剧情与角色", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_VII"},
  {"title": "[FF8] Final Fantasy VIII：剧情与月之泪", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_VIII"},
  {"title": "[FF9] Final Fantasy IX：剧情与角色", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_IX"},
  {"title": "[FF10] Final Fantasy X：剧情与角色", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Final_Fantasy_X"},
  {"title": "[DS3] Dead Space 3：剧情、尸变体与血月", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Dead_Space_3"},
  {"title": "[TERR2] Terraria：游戏与 Boss 索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Terraria"},
  {"title": "[MHR] Monster Hunter Rise：怪物与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Monster_Hunter_Rise"},
  {"title": "[MHW] Monster Hunter World：怪物与剧情", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Monster_Hunter_World"},
  {"title": "[MHMON] 怪物猎人：怪物种类索引", "type": "玩家维护索引。 补充物种检索入口，不作为招式、数值或各版本出场表。", "url": "https://monsterhunter.fandom.com/wiki/Category:Monsters"},
  {"title": "[GODZ2] 哥斯拉系列：怪兽、作品与不同连续性", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Godzilla_(franchise)"},
  {"title": "[CAST] Castlevania：吸血鬼与系列背景", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Castlevania"},
  {"title": "[ZELDA] Ganon：加侬／加侬多夫", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Ganon"},
  {"title": "[SOTC] Shadow of the Colossus：巨像与多尔敏", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Shadow_of_the_Colossus"},
  {"title": "[DOOM] Doom：恶魔、地狱与系列", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Doom_(franchise)"},
  {"title": "[WAR] 魔兽：巫妖王与天灾军团", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/World_of_Warcraft:_Wrath_of_the_Lich_King"},
  {"title": "[ALIEN] Alien：异形生物", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Alien_(creature_in_Alien_franchise)"},
  {"title": "[PRED] Predator：铁血战士", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Predator_(fictional_species)"},
  {"title": "[GOLEM] Golem：犹太文化中的魔像", "type": "二级文化资料。", "url": "https://en.wikipedia.org/wiki/Golem"},
  {"title": "[DRAC] Bram Stoker：《德古拉》原文", "type": "文学原作。", "url": "https://www.gutenberg.org/ebooks/345"},
  {"title": "[FRANK] Mary Shelley：《弗兰肯斯坦》原文", "type": "文学原作。", "url": "https://www.gutenberg.org/ebooks/84"},
  {"title": "[GALACTUS] Galactus：行星吞噬者", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Galactus"},
  {"title": "[DARKSEID] Darkseid：达克赛德", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Darkseid"},
  {"title": "[CARTOON] 奥特系列：怪兽与相关作品索引", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Ultra_Series"},
  {"title": "[LOTR2] 中洲：魔苟斯、索伦与黑暗势力", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Middle-earth"},
  {"title": "[SAILOR2] Sailor Moon：月亮王国与角色", "type": "二级作品资料。", "url": "https://en.wikipedia.org/wiki/Sailor_Moon"},
  {"title": "[MOONMYTH] 月亮神祇与月亮传说索引", "type": "二级文化资料。", "url": "https://en.wikipedia.org/wiki/List_of_lunar_deities"},
  {"title": "[DIMET] 美国自然历史博物馆：异齿龙", "type": "博物馆。", "url": "https://www.amnh.org/exhibitions/permanent/primitive-mammals/dimetrodon"},
  {"title": "[ALEX] World History Encyclopedia：亚历山大大帝", "type": "历史百科。", "url": "https://www.worldhistory.org/Alexander_the_Great/"},
  {"title": "[VLAD] 弗拉德三世：历史人物索引", "type": "二级历史资料。", "url": "https://en.wikipedia.org/wiki/Vlad_the_Impaler"}
]
const vol17SourceFilter = ref('')
const filteredVol17Sources = computed(() => {
  const q = vol17SourceFilter.value.trim().toLowerCase()
  if (!q) return vol17Sources
  return vol17Sources.filter(s => (s.title + ' ' + s.type + ' ' + s.url).toLowerCase().includes(q))
})
const vol17CatalogQuery = ref('')
const vol17CatalogChapter = ref('all')
const vol17CatalogGroup = ref('all')
const vol17CatalogPage = ref(1)
const vol17CatalogPageSize = 25
const vol17CatalogGroupsInChapter = computed(() => {
  const seen: string[] = []
  for (const e of vol17CatalogEntries) {
    if (e.chapter === vol17CatalogChapter.value && !seen.includes(e.group)) seen.push(e.group)
  }
  return seen
})
const vol17CatalogFiltered = computed(() => {
  const q = vol17CatalogQuery.value.trim().toLowerCase()
  return vol17CatalogEntries.filter(e => {
    if (vol17CatalogChapter.value !== 'all' && e.chapter !== vol17CatalogChapter.value) return false
    if (vol17CatalogGroup.value !== 'all' && e.group !== vol17CatalogGroup.value) return false
    if (!q) return true
    return [e.id, e.name, e.source, e.kind, e.note, e.refs, e.group].some(v => v.toLowerCase().includes(q))
  })
})
const vol17CatalogPageCount = computed(() => Math.max(1, Math.ceil(vol17CatalogFiltered.value.length / vol17CatalogPageSize)))
const vol17CatalogPageRows = computed(() => {
  const start = (vol17CatalogPage.value - 1) * vol17CatalogPageSize
  return vol17CatalogFiltered.value.slice(start, start + vol17CatalogPageSize)
})
watch([vol17CatalogQuery, vol17CatalogChapter, vol17CatalogGroup], () => { vol17CatalogPage.value = 1 })
const vol17CatalogJumpInput = ref('')
const vol17CatalogJumpMsg = ref('')
function jumpVol17CatalogPage() {
  const raw = vol17CatalogJumpInput.value.trim()
  const total = vol17CatalogPageCount.value
  if (!/^\d+$/.test(raw)) {
    vol17CatalogJumpMsg.value = '请输入 1 至 ' + total + ' 之间的整数页码。'
    return
  }
  const n = Number(raw)
  if (!Number.isFinite(n)) {
    vol17CatalogJumpMsg.value = '请输入 1 至 ' + total + ' 之间的整数页码。'
    return
  }
  const target = Math.min(Math.max(n, 1), total)
  vol17CatalogPage.value = target
  vol17CatalogJumpInput.value = ''
  vol17CatalogJumpMsg.value = target === n ? '' : '页码 ' + n + ' 超出范围，已跳至第 ' + target + ' 页（共 ' + total + ' 页）。'
}
watch([vol17CatalogQuery, vol17CatalogChapter, vol17CatalogGroup], () => { vol17CatalogJumpMsg.value = '' })

function resetVol17Catalog() {
  vol17CatalogQuery.value = ''
  vol17CatalogChapter.value = 'all'
  vol17CatalogGroup.value = 'all'
  vol17CatalogPage.value = 1
  vol17CatalogJumpInput.value = ''
  vol17CatalogJumpMsg.value = ''
  document.getElementById('monsters-vol17-catalog-query')?.focus({ preventScroll: true })
}
const eco22Phase = ref('')
const eco22Msg = ref('')
const eco22Node = computed(() => {
  if (eco22Phase.value) return eco22Phase.value
  if (simEcoDamage.value >= 100) return 'Eco_Damage >= 100：可进入 Curupira_Punish'
  if (simEcoDamage.value >= 50) return 'Warning'
  return 'Harmony'
})
function eco22Stop() {
  if (simEcoDamage.value >= 50 && simEcoDamage.value < 100) {
    eco22Phase.value = 'Harmony'
    eco22Msg.value = 'Warning → Harmony：停止采伐并随时间自然恢复 / 植树献祭（回落数值文档未给出，Eco_Damage 读数保持滑杆值）'
  } else {
    eco22Msg.value = '当前不是 Warning（50～99），该回落路径不适用'
  }
}
function eco22Punish() {
  if (simEcoDamage.value >= 100) { eco22Phase.value = 'Curupira_Punish'; eco22Msg.value = '贪婪破坏突破阈值 (Eco_Damage >= 100)：Warning → Curupira_Punish' }
  else eco22Msg.value = 'Eco_Damage < 100：未突破阈值，不进入 Curupira_Punish'
}
function eco22Lost() {
  if (eco22Phase.value === 'Curupira_Punish') { eco22Phase.value = 'Lost_In_Forest'; eco22Msg.value = 'Curupira_Punish → Lost_In_Forest：触发【反向脚印迷踪】与【林间兽潮】（反向脚印 15 秒）' }
  else eco22Msg.value = '需先进入 Curupira_Punish'
}
function eco22Reset(how: string) {
  if (eco22Phase.value === 'Lost_In_Forest') {
    eco22Phase.value = 'Harmony'
    simEcoDamage.value = 0
    eco22Msg.value = 'Lost_In_Forest → Harmony：' + how + '后重置 (Eco_Damage = 0)'
  } else {
    eco22Msg.value = '需先到达 Lost_In_Forest'
  }
}
import { ref, computed, watch, onUnmounted, type Directive } from 'vue'

let viewDisposed = false
const viewTimeouts = new Set<ReturnType<typeof setTimeout>>()
const viewIntervals = new Set<ReturnType<typeof setInterval>>()
const scheduleViewTimeout = (fn: () => void, ms: number) => {
  if (viewDisposed) return null
  const id = setTimeout(() => {
    viewTimeouts.delete(id)
    if (!viewDisposed) fn()
  }, ms)
  viewTimeouts.add(id)
  return id
}
const scheduleViewInterval = (fn: () => void, ms: number) => {
  if (viewDisposed) return null
  const id = setInterval(() => {
    if (viewDisposed) {
      clearInterval(id)
      viewIntervals.delete(id)
      return
    }
    fn()
  }, ms)
  viewIntervals.add(id)
  return id
}
const clearViewInterval = (id: ReturnType<typeof setInterval> | null) => {
  if (id !== null) {
    clearInterval(id)
    viewIntervals.delete(id)
  }
}
onUnmounted(() => {
  viewDisposed = true
  viewTimeouts.forEach(id => clearTimeout(id))
  viewTimeouts.clear()
  viewIntervals.forEach(id => clearInterval(id))
  viewIntervals.clear()
})
import { useMessage } from 'naive-ui'
import { useGameStore } from '../stores/gameStore'
import { getGodotNoticesByListPath } from '../config/godotNoticesConfig'
import { vol17CatalogEntries, vol17CatalogChapters } from '../config/vol17CatalogEntries'
import { hasBossTactic, bossTacticsList } from '../config/bossTactics'
import { vol22AmazonCreatures } from '../config/amazonEcologyConfig'

const monstersGodotNotices = getGodotNoticesByListPath('/vble/monsters')

const message = useMessage()

const copyPageText = async (text: string, successMessage: string) => {
  try {
    if (!navigator.clipboard?.writeText) throw new Error('Clipboard unavailable')
    await navigator.clipboard.writeText(text)
    message.success(successMessage)
  } catch {
    message.error('复制失败，请手动选取复制')
  }
}

const gameStore = useGameStore()

// ================= 👾 魔物全息 AI 仇恨行动树与掉落工坊 (monster_ai_combat_resolver.gd) =================
interface MonsterAiPrototype {
  id: string
  name: string
  icon: string
  rank: string
  rankTag: 'error' | 'warning' | 'info' | 'primary' | 'success'
  aiType: string
  counterRule: string
  elements: Array<{ name: string; effect: string }>
  bestSpellblade: string
  bestSummon: string
  forbiddenWarning: string
  statusImmunities: string[]
  dropCommon: { name: string; rate: number }
  dropRare: { name: string; rate: number }
  stealItem: { name: string; rate: number }
}

const monsterAiPrototypes: MonsterAiPrototype[] = [
  {
    id: 'exdeath',
    name: '虚空邪树·艾克斯迪斯',
    icon: '🌲',
    rank: '最终反派 BOSS',
    rankTag: 'error',
    aiType: '三阶段多重施法树',
    counterRule: '受到物理近战攻击时 33% 几率以【真空波】瞬发反击并附加流血',
    elements: [
      { name: '火', effect: '常规(1.0x)' },
      { name: '冰', effect: '常规(1.0x)' },
      { name: '雷', effect: '常规(1.0x)' },
      { name: '水', effect: '吸收(+1.0x)' },
      { name: '风', effect: '弱点(2.0x)' },
      { name: '地', effect: '无效(0x)' },
      { name: '圣', effect: '弱点(2.0x)' },
      { name: '暗', effect: '吸收(+1.0x)' }
    ],
    bestSpellblade: '圣剑术附魔 (Holy Spellblade) · 2.0x 真实穿透',
    bestSummon: '巴哈姆特 (百万亿火光) / 希瓦 (风雪破结界)',
    forbiddenWarning: '严禁使用暗黑魔法或水系核爆，将全额转化为其血量！',
    statusImmunities: ['致盲', '沉默', '即死', '石化', '蛙化', '缩小', '混乱'],
    dropCommon: { name: '暗黑圣灵药', rate: 100 },
    dropRare: { name: '原初虚空结晶', rate: 12 },
    stealItem: { name: '源氏之铠 (绝版神器)', rate: 25 }
  },
  {
    id: 'shinryu',
    name: '宝箱神龙·真龙王',
    icon: '🐉',
    rank: '隐藏超越超绝 BOSS',
    rankTag: 'warning',
    aiType: '开局水灾海啸+全屏核融',
    counterRule: '承受非弱点属性攻击时，立即释放全屏【冰霜风暴】冻结前排',
    elements: [
      { name: '火', effect: '常规(1.0x)' },
      { name: '冰', effect: '吸收(+1.0x)' },
      { name: '雷', effect: '常规(1.0x)' },
      { name: '水', effect: '吸收(+1.0x)' },
      { name: '风', effect: '常规(1.0x)' },
      { name: '地', effect: '无效(0x)' },
      { name: '圣', effect: '弱点(2.0x)' },
      { name: '暗', effect: '无效(0x)' }
    ],
    bestSpellblade: '龙骑士飞龙枪 + 飞天避海啸 / 龙之髭鞭',
    bestSummon: '利维亚桑 (珊瑚戒指反弹水灾) / 凤凰复活保底',
    forbiddenWarning: '开局若无【珊瑚之戒】水吸收防护，全队首回合直接承受 7500+ 水灾秒杀！',
    statusImmunities: ['全部状态异常免疫', '即死免疫', '停滞免疫'],
    dropCommon: { name: '飞龙之枪', rate: 100 },
    dropRare: { name: '龙王逆鳞·圣戒', rate: 8 },
    stealItem: { name: '天丛云剑 (高暴击太刀)', rate: 20 }
  },
  {
    id: 'omega',
    name: '古代灭绝兵器·欧米茄',
    icon: '🤖',
    rank: '太古自律型机甲',
    rankTag: 'error',
    aiType: '波动炮+火箭飞拳超速运转',
    counterRule: '被直接物理击中时 100% 触发【火箭飞拳】附带濒死与混乱反击',
    elements: [
      { name: '火', effect: '吸收(+1.0x)' },
      { name: '冰', effect: '吸收(+1.0x)' },
      { name: '雷', effect: '弱点(2.0x)' },
      { name: '水', effect: '吸收(+1.0x)' },
      { name: '风', effect: '吸收(+1.0x)' },
      { name: '地', effect: '吸收(+1.0x)' },
      { name: '圣', effect: '吸收(+1.0x)' },
      { name: '暗', effect: '吸收(+1.0x)' }
    ],
    bestSpellblade: '雷魔法剑三级 (Thundaga Spellblade) + 二刀流乱打',
    bestSummon: '拉姆 (古代雷霆轰击，过载机体核心) / 诱敌爱之歌',
    forbiddenWarning: '仅弱雷！其余 7 种属性全吸收！不可直接普通平砍，必须使用乱打规避反击！',
    statusImmunities: ['除停止 (Stop) 外全免疫', '即死无效', '石化无效'],
    dropCommon: { name: '欧米茄装甲徽记', rate: 100 },
    dropRare: { name: '驱动力力场护盾核心', rate: 5 },
    stealItem: { name: '力场发生装置 (极珍稀材料)', rate: 15 }
  },
  {
    id: 'tiamat',
    name: '多头灾厄龙·提亚马特',
    icon: '🐲',
    rank: '深渊守门恶龙',
    rankTag: 'info',
    aiType: '四首元素轮转吐息',
    counterRule: '每回合开始时随血线重置首领吐息属性',
    elements: [
      { name: '火', effect: '反射(Reflect)' },
      { name: '冰', effect: '弱点(2.0x)' },
      { name: '雷', effect: '常规(1.0x)' },
      { name: '水', effect: '常规(1.0x)' },
      { name: '风', effect: '半减(0.5x)' },
      { name: '地', effect: '无效(0x)' },
      { name: '圣', effect: '常规(1.0x)' },
      { name: '暗', effect: '弱点(2.0x)' }
    ],
    bestSpellblade: '暴风雪魔法剑 / 冰霜吐息封印',
    bestSummon: '希瓦 (冰封千里) / 奥丁 (斩铁剑概率斩杀)',
    forbiddenWarning: '常驻火系反射！绝对不可对其盲目施放三级烈火魔法！',
    statusImmunities: ['失明', '沉默', '中毒'],
    dropCommon: { name: '龙牙刃', rate: 100 },
    dropRare: { name: '提亚马特的宝珠', rate: 15 },
    stealItem: { name: '龙鳞胸甲', rate: 30 }
  },
  {
    id: 'behemoth',
    name: '极荒兽王·贝希摩斯',
    icon: '🐂',
    rank: '狂暴原野巨兽',
    rankTag: 'warning',
    aiType: '濒死陨石天谴',
    counterRule: '致命濒死 (HP<=15%) 时必定瞬发吟唱【死前天谴·陨石降临】',
    elements: [
      { name: '火', effect: '半减(0.5x)' },
      { name: '冰', effect: '弱点(2.0x)' },
      { name: '雷', effect: '半减(0.5x)' },
      { name: '水', effect: '常规(1.0x)' },
      { name: '风', effect: '常规(1.0x)' },
      { name: '地', effect: '吸收(+1.0x)' },
      { name: '圣', effect: '常规(1.0x)' },
      { name: '暗', effect: '常规(1.0x)' }
    ],
    bestSpellblade: '冰结剑斩裂 / 沉默术压制魔法',
    bestSummon: '泰坦 (大地崩裂抗震) / 巨像护盾',
    forbiddenWarning: '击杀前排务必提前布设【高阶护盾】或【白魔法复活术】，硬扛死前陨石！',
    statusImmunities: ['蛙化', '缩小', '魅惑'],
    dropCommon: { name: '兽王生肉', rate: 100 },
    dropRare: { name: '战角巨斧', rate: 18 },
    stealItem: { name: '巨兽重铠', rate: 35 }
  }
]

const selectedAiProtoId = ref<string>('exdeath')
const activeAiProto = computed<MonsterAiPrototype>(() => {
  return monsterAiPrototypes.find(p => p.id === selectedAiProtoId.value) || monsterAiPrototypes[0]
})

const aiHpPct = ref<number>(80)
const aiAggroMode = ref<string>('highest_dps')
const aggroModeOptions = [
  { label: '🎯 仇恨最高输出者 (Highest DPS Focus)', value: 'highest_dps' },
  { label: '🚑 锁定队伍最虚弱目标 (Lowest HP Assassination)', value: 'lowest_hp' },
  { label: '🧙 压制施法者/治疗职业 (Caster / Healer Counter)', value: 'caster_lock' },
  { label: '🎲 混沌随机仇恨 (Chaos Random Swing)', value: 'random_chaos' }
]

const lootSimFeedback = ref<string>('尚未进行掉落或偷盗推演，点击上方按钮触发 RNG 判定。')
const aiCombatSimLog = ref<string>('就绪：选定魔物标本与血线阶段后，点击【⚡ 触发 AI 动作推演】。')

const getHpPhaseName = (hp: number): string => {
  if (hp > 75) return '阶段一·常规压制'
  if (hp > 50) return '阶段二·狂暴蓄力'
  if (hp > 25) return '阶段三·连环强袭'
  return '阶段四·终极绝灭'
}

const getElementClass = (effect: string) => {
  if (effect.includes('弱点')) return 'border-rose-500/60 bg-rose-950/40 text-rose-300'
  if (effect.includes('吸收')) return 'border-emerald-500/60 bg-emerald-950/40 text-emerald-300'
  if (effect.includes('无效')) return 'border-slate-700 bg-slate-900/60 text-gray-500'
  if (effect.includes('反射')) return 'border-amber-500/60 bg-amber-950/40 text-amber-300'
  if (effect.includes('半减')) return 'border-blue-500/60 bg-blue-950/40 text-blue-300'
  return 'border-slate-800 bg-slate-950/40 text-gray-400'
}

const predictedAction = computed(() => {
  const p = activeAiProto.value
  const hp = aiHpPct.value
  const aggro = aiAggroMode.value

  let targetDesc = '队伍仇恨最高输出者'
  if (aggro === 'lowest_hp') targetDesc = '当前残血最危急队友'
  else if (aggro === 'caster_lock') targetDesc = '后排白魔/黑魔施法者'
  else if (aggro === 'random_chaos') targetDesc = '随机前排/后排目标'

  if (p.id === 'exdeath') {
    if (hp <= 25) return { skill: '原初虚空崩解 (Neo Void Collapse)', desc: `血线低于 25%，锁定【${targetDesc}】，引发不可阻挡的全域无属性混沌湮灭！` }
    if (hp <= 50) return { skill: '三连极效魔法 (Meteor + Flare + Holy)', desc: `血线进入狂暴期，连续施展 3 发上古禁咒打击阵线！` }
    if (hp <= 75) return { skill: '真空波 (Vacuum Wave)', desc: `对【${targetDesc}】释放物理风刃切裂，附带严重流血与致盲效果。` }
    return { skill: '常规平砍 + 减速咒', desc: `试探性打击前排，并对治疗者附着减速诅咒。` }
  }

  if (p.id === 'shinryu') {
    if (hp <= 25) return { skill: '毁灭龙息·超新星 (Gigastorm)', desc: `对全队释放双重闪电风暴与海啸连击，需高阶魔防硬抗！` }
    if (hp <= 50) return { skill: '死宣光环 + 冰霜风暴', desc: `赋予【${targetDesc}】30秒倒计时死宣，并降下全屏寒霜。` }
    if (hp <= 75) return { skill: '原子射线 (Atomic Ray)', desc: `对【${targetDesc}】造成高额火属性魔法贯穿！` }
    return { skill: '开局水灾海啸 (Tidal Wave)', desc: `全队极巨量水系冲击，非吸收防具将瞬间致命。` }
  }

  if (p.id === 'omega') {
    if (hp <= 25) return { skill: '超重力过载波动炮 (Overcharged Wave Cannon)', desc: `对全体造成最大 HP 50% 的真实伤害，并附加高频灼烧！` }
    if (hp <= 50) return { skill: '增压原子射线 + 圈套防御', desc: `激活绝对物理护盾，锁定【${targetDesc}】进行激光扫射。` }
    if (hp <= 75) return { skill: '火箭飞拳 (Rocket Punch)', desc: `发射高能飞拳使【${targetDesc}】陷入混乱与濒死状态。` }
    return { skill: '黄光警戒射击 + 芥子气', desc: `释放高腐蚀气体，前排队员持续损失生命。` }
  }

  if (p.id === 'tiamat') {
    if (hp <= 25) return { skill: '四重毁灭吐息 (Quad Breath)', desc: `火/冰/雷/毒四种元素混合吐息，全面轰炸全阵线！` }
    if (hp <= 50) return { skill: '毒龙怒啸 + 烈火吐息', desc: `压制【${targetDesc}】，造成巨额火伤与剧毒侵蚀。` }
    return { skill: '双头撕咬 + 冰霜喷射', desc: `普通物理两段突袭，附带减速冰冻。` }
  }

  // behemoth
  if (hp <= 25) return { skill: '死前天谴·陨石降临 (Meteor Fall)', desc: `濒死触发被动蓄力！阵亡瞬间将砸落 4 颗毁天灭地巨型陨石！` }
  if (hp <= 50) return { skill: '巨角冲锋 (Horn Charge)', desc: `极高破甲物理冲击，直接击飞【${targetDesc}】并破除常驻防御。` }
  return { skill: '兽王重爪 (Claw Strike)', desc: `对前排单一目标造成 1.5x 爆裂重击。` }
})

const selectAiProto = (id: string) => {
  selectedAiProtoId.value = id
  simulateAiRound()
}

const resetAiStudio = () => {
  aiHpPct.value = 80
  aiAggroMode.value = 'highest_dps'
  lootSimFeedback.value = '已重置推演环境与掉落统计参数。'
  aiCombatSimLog.value = '已重置：等待触发下一轮 AI 行动树演算。'
}

const simulateAiRound = () => {
  const p = activeAiProto.value
  const act = predictedAction.value
  aiCombatSimLog.value = `[AI实时演练] ${p.name} 在 ${aiHpPct.value}% 血线下响应决策：施放【${act.skill}】！${act.desc}（底层触发契约: monster_ai_combat_resolver.gd:evaluate_turn）`
}

const simulateStealAction = () => {
  const p = activeAiProto.value
  const rate = Math.min(100, Math.round(p.stealItem.rate * 1.5))
  const roll = Math.random() * 100
  if (roll <= rate) {
    lootSimFeedback.value = `✅ [盗贼偷盗成功] 掷骰 ${roll.toFixed(1)} <= ${rate}% (盗贼护腕加权)：成功从 ${p.name} 身上窃得【${p.stealItem.name}】！`
  } else {
    lootSimFeedback.value = `❌ [盗贼偷盗落空] 掷骰 ${roll.toFixed(1)} > ${rate}%：未能发现有价值物品，目标警觉度上升！`
  }
}

const simulateBatchDrop = () => {
  const p = activeAiProto.value
  let commonCount = 0
  let rareCount = 0
  for (let i = 0; i < 10; i++) {
    if (Math.random() * 100 <= p.dropCommon.rate) commonCount++
    if (Math.random() * 100 <= p.dropRare.rate) rareCount++
  }
  lootSimFeedback.value = `🎲 [10连战刷取结算] 讨伐 ${p.name}：普通掉落【${p.dropCommon.name}】×${commonCount} 件；稀有神器【${p.dropRare.name}】×${rareCount} 件！`
}

// ================= 独立只读招式面板与抗性翻译 (monster_known_moves.gd / monster_physical_resistance.gd) =================
const showKnownMovesInnerModal = ref(false)
const selectedMoveKindFilter = ref<'all' | 'physical' | 'magic' | 'mp_drain' | 'status'>('all')

const getPhysicalResistanceText = (m: any): string => {
  if (!m) return '常驻物理承伤：未记载'
  if (m.physical_multiplier !== undefined && m.physical_multiplier !== null) {
    return `常驻物理承伤 ×${m.physical_multiplier}（不含临时防御）`
  }
  if (m.race === 'machine' || m.id === 'ancient_golem' || m.name?.includes('魔像') || m.name?.includes('巨像')) {
    return '常驻物理承伤 ×0.8（不含临时防御）'
  }
  if (m.id?.includes('slime') || m.name?.includes('粘液') || m.name?.includes('史莱姆')) {
    return '常驻物理承伤 ×0.2（不含临时防御）'
  }
  if (m.race === 'undead' && (m.name?.includes('幽灵') || m.name?.includes('恶灵'))) {
    return '常驻物理承伤 ×0.5（不含临时防御）'
  }
  if (m.rank === 'normal') {
    return '常驻物理承伤 ×1.0（不含临时防御）'
  }
  return '常驻物理承伤 ×1.0（不含临时防御）'
}

const getStatusImmunitiesText = (m: any): string => {
  if (!m) return '未记载'
  if (m.status_immunities) {
    if (Array.isArray(m.status_immunities) && m.status_immunities.includes('*')) {
      return '免疫：全部状态'
    }
    if (Array.isArray(m.status_immunities) && m.status_immunities.length > 0) {
      return `免疫：${m.status_immunities.join('、')}`
    }
  }
  if (m.rank === 'boss' || isBountyTarget(m)) {
    return '免疫：全部状态（星号通配解释）'
  }
  return '常规状态可附着（致盲/沉默/中毒等）'
}

const getKnownBaseMovesList = computed(() => {
  if (!activeMonster.value || !activeMonster.value.skills) return []
  const skills: string[] = activeMonster.value.skills || []
  return skills.map((name: string, idx: number) => {
    let kind = 'physical'
    let kind_name = '物理招式'
    let paramDesc = '倍率 1.0x · 命中 100% · 单体'

    if (['核爆', '海啸', '暴风', '烈焰', '闪电', '暴风雪', '魔法', '雷鸣', '陨石'].some(k => name.includes(k))) {
      kind = 'magic'
      kind_name = '魔法招式'
      paramDesc = '威力 85 · 对应元素 · 全体/单体'
    } else if (['咆哮', '凝视', '毒刺', '石化', '致盲', '混乱', '毒针', '麻痹'].some(k => name.includes(k))) {
      kind = 'status'
      kind_name = '状态招式'
      paramDesc = '几率 45% · 持续 3 回合 · 异常附着'
    } else if (['吸血', '吸收', '渗透', '虹吸'].some(k => name.includes(k))) {
      kind = 'mp_drain'
      kind_name = 'MP吸收招式'
      paramDesc = '吸取量 20~40 MP · 自身回复'
    }

    return {
      name,
      kind,
      kind_name,
      paramDesc,
      index: idx + 1
    }
  }).filter((move: any) => {
    if (selectedMoveKindFilter.value === 'all') return true
    return move.kind === selectedMoveKindFilter.value
  })
})

// ================= 游荡首领测算台 (roaming_boss_rules.json) =================
interface RoamingBossTemplate {
  id: string
  name: string
  title: string
  baseLevel: number
  baseHp: number
  baseAttack: number
  baseDefense: number
  baseSpeed: number
  baseExp: number
  baseGold: number
  baseAp: number
  location: string
  avatar: string
}

const roamingBossList: RoamingBossTemplate[] = [
  {
    id: 'ff1_pr_033',
    name: '阿斯托斯 (Astos)',
    title: '黑暗妖精伪王',
    baseLevel: 5,
    baseHp: 420,
    baseAttack: 30,
    baseDefense: 18,
    baseSpeed: 39,
    baseExp: 2250,
    baseGold: 2000,
    baseAp: 1,
    location: '西城城堡 (ff1_western_keep)',
    avatar: '👑'
  },
  {
    id: 'ff1_pr_006',
    name: '加兰多 (Garland)',
    title: '轮回骑士·混沌化身',
    baseLevel: 10,
    baseHp: 1060,
    baseAttack: 45,
    baseDefense: 25,
    baseSpeed: 24,
    baseExp: 3800,
    baseGold: 3200,
    baseAp: 2,
    location: '柯内利亚神殿深处',
    avatar: '🛡️'
  },
  {
    id: 'ancient_golem',
    name: '远古守护巨像 (Ancient Golem)',
    title: '星界古魔导巨核',
    baseLevel: 45,
    baseHp: 1200,
    baseAttack: 65,
    baseDefense: 42,
    baseSpeed: 28,
    baseExp: 6200,
    baseGold: 4500,
    baseAp: 3,
    location: '米西迪亚观象台·禁断封印室',
    avatar: '🗿'
  },
  {
    id: 'ff1_pr_059',
    name: '冥界吸血鬼 (Vampire)',
    title: '暗夜血裔统领',
    baseLevel: 20,
    baseHp: 2800,
    baseAttack: 72,
    baseDefense: 38,
    baseSpeed: 42,
    baseExp: 7500,
    baseGold: 6000,
    baseAp: 3,
    location: '大地洞穴深处',
    avatar: '🦇'
  },
  {
    id: 'ff1_pr_081',
    name: '地之巫妖·利奇 (Lich)',
    title: '土之混沌大领主',
    baseLevel: 35,
    baseHp: 4000,
    baseAttack: 85,
    baseDefense: 50,
    baseSpeed: 48,
    baseExp: 12000,
    baseGold: 9000,
    baseAp: 4,
    location: '土之祭坛混沌之涡',
    avatar: '💀'
  },
  {
    id: 'ff1_pr_084',
    name: '风之狂龙·提亚马特 (Tiamat)',
    title: '浮游空之混沌主宰',
    baseLevel: 50,
    baseHp: 6400,
    baseAttack: 120,
    baseDefense: 65,
    baseSpeed: 58,
    baseExp: 24000,
    baseGold: 18000,
    baseAp: 5,
    location: '浮游城最上层',
    avatar: '🐉'
  }
]

const selectedRoamingBossId = ref<string>('ff1_pr_033')
const areaMinLevel = ref<number>(25)
const roamingBonusLevel = ref<number>(4)
const travelPixels = ref<number>(1280)
const showRoamingStudio = ref<boolean>(true)

const roamingBossOptions = computed(() => {
  return roamingBossList.map(b => ({
    label: `${b.avatar} ${b.name} (基准Lv.${b.baseLevel})`,
    value: b.id
  }))
})

const selectedRoamingBoss = computed(() => {
  return roamingBossList.find(b => b.id === selectedRoamingBossId.value) || roamingBossList[0]
})

const roamingRolls = computed(() => {
  return Math.floor(travelPixels.value / 640)
})

const roamingEncounterRate = computed(() => {
  if (roamingRolls.value <= 0) return 0
  return (1 - Math.pow(1 - 0.25, roamingRolls.value)) * 100
})

const scaledTargetLevel = computed(() => {
  return Math.max(1, areaMinLevel.value + roamingBonusLevel.value)
})

const roamingScaleFactor = computed(() => {
  const baseLvl = selectedRoamingBoss.value.baseLevel
  return (scaledTargetLevel.value + 10) / (baseLvl + 10)
})

const scaledBossStats = computed(() => {
  const b = selectedRoamingBoss.value
  const factor = roamingScaleFactor.value
  const hpGrowth = Math.pow(factor, 1.3)
  const rewardGrowth = Math.pow(factor, 1.3)
  const speedGrowth = Math.pow(factor, 0.35)
  const apGrowth = Math.pow(factor, 0.5)

  return {
    level: scaledTargetLevel.value,
    hp: Math.round(b.baseHp * hpGrowth),
    attack: Math.round(b.baseAttack * Math.pow(factor, 1.15)),
    defense: Math.round(b.baseDefense * Math.pow(factor, 1.1)),
    speed: Math.round(b.baseSpeed * speedGrowth),
    exp: Math.round(b.baseExp * rewardGrowth),
    gold: Math.round(b.baseGold * rewardGrowth),
    ap: Math.max(1, Math.round(b.baseAp * apGrowth)),
    scaleMultiplier: factor.toFixed(2),
    minionsRange: '0 ~ 3 伴生怪',
    bossCountRange: '1 ~ 3 分身体'
  }
})

// 所有魔物数据源
const allMonsters = computed(() => gameStore.db.monsters || [])

// 悬赏魔物判定与等级标签辅助函数
const isBountyTarget = (m: any): boolean => {
  if (!m) return false
  const bountyKeywords = ['强化奇美拉', '死神之眼', '僵尸龙', '哥布林头目', '火蜥蜴', '刺客头目']
  return Boolean(
    m.isBounty ||
    bountyKeywords.some(k => m.name?.includes(k)) ||
    m.id?.includes('bounty') ||
    m.id === 'ff1_pr_120' ||
    m.id === 'ff1_pr_121'
  )
}

const getBountyRank = (m: any): string => {
  if (m.name?.includes('强化奇美拉') || m.id === 'ff1_pr_120') return 'Rank A 悬赏'
  if (m.name?.includes('死神之眼') || m.id === 'ff1_pr_121') return 'Rank S 悬赏'
  if (m.name?.includes('僵尸龙')) return 'Rank B 悬赏'
  if (m.name?.includes('火蜥蜴')) return 'Rank C 悬赏'
  if (m.name?.includes('哥布林')) return 'Rank D 悬赏'
  return '酒馆悬赏'
}

// 招式类别标签 (对齐实机 monster_known_moves.gd)
const getSkillKindLabel = (skillName: string): string => {
  if (['咆哮', '凝视', '毒刺', '石化', '致盲', '混乱'].some(s => skillName.includes(s))) return '状态招式'
  if (['核爆', '海啸', '暴风', '烈焰', '闪电', '暴风雪', '魔法'].some(s => skillName.includes(s))) return '魔法招式'
  if (['吸血', '吸收', '渗透'].some(s => skillName.includes(s))) return 'MP吸收招式'
  return '物理招式'
}

const getSkillKindTag = (skillName: string): 'default' | 'info' | 'warning' | 'error' | 'success' => {
  const label = getSkillKindLabel(skillName)
  if (label === '魔法招式') return 'info'
  if (label === '状态招式') return 'warning'
  if (label === 'MP吸收招式') return 'success'
  return 'default'
}

// 分类 Tab
const activeCategoryTab = ref<'all' | 'normal' | 'boss' | 'coliseum' | 'bounty'>('all')

// 窄屏焦点进入页签时完整显现按钮，不改变原生选择与键盘行为。
function revealCategoryTab(event: FocusEvent) {
  if (event.target instanceof HTMLButtonElement) {
    event.target.scrollIntoView({ block: 'nearest', inline: 'nearest' })
  }
}

// 视图模式 (grid / table)
const viewMode = ref<'grid' | 'table'>('grid')

// 筛选状态
const searchKeyword = ref('')
const selectedRace = ref<string>('all')
const selectedLocation = ref<string>('all')
const sortBy = ref<'level_asc' | 'level_desc' | 'hp_desc' | 'atk_desc' | 'exp_desc'>('level_asc')

// 弹窗状态
const showDetailModal = ref(false)
const activeMonster = ref<any>({})

const normalCount = computed(() => allMonsters.value.filter((m: any) => m.rank === 'normal').length)
const bossCount = computed(() => allMonsters.value.filter((m: any) => m.rank === 'boss').length)
const coliseumCount = computed(() => allMonsters.value.filter((m: any) => m.rank === 'coliseum').length)
const bountyCount = computed(() => allMonsters.value.filter(isBountyTarget).length)

// 种族选项
const raceOptions = computed(() => {
  const races = new Set<string>()
  allMonsters.value.forEach((m: any) => {
    const r = m.raceText || m.race
    if (r) races.add(r)
  })
  return [
    { label: '全部种族', value: 'all' },
    ...Array.from(races).map(r => ({ label: r, value: r }))
  ]
})

// 区域选项
const locationOptions = computed(() => {
  const locs = new Set<string>()
  allMonsters.value.forEach((m: any) => {
    if (m.location) locs.add(m.location)
  })
  return [
    { label: '全部出没区域', value: 'all' },
    ...Array.from(locs).map(l => ({ label: l, value: l }))
  ]
})

// 排序选项
const sortOptions = [
  { label: '等级由低到高 (Lv.1 ↑)', value: 'level_asc' },
  { label: '等级由高到低 (Lv.99 ↓)', value: 'level_desc' },
  { label: '生命值最高 (HP ↓)', value: 'hp_desc' },
  { label: '攻击力最高 (ATK ↓)', value: 'atk_desc' },
  { label: '经验值最高 (EXP ↓)', value: 'exp_desc' }
]

// 综合过滤魔物列表
const filteredMonsters = computed(() => {
  return allMonsters.value.filter((m: any) => {
    // 1. 分类 Tab
    if (activeCategoryTab.value !== 'all') {
      if (activeCategoryTab.value === 'bounty') {
        if (!isBountyTarget(m)) return false
      } else if (m.rank !== activeCategoryTab.value) {
        return false
      }
    }

    // 2. 种族筛选
    if (selectedRace.value && selectedRace.value !== 'all') {
      const r = m.raceText || m.race
      if (r !== selectedRace.value) return false
    }

    // 3. 区域筛选
    if (selectedLocation.value && selectedLocation.value !== 'all') {
      if (m.location !== selectedLocation.value) return false
    }

    // 4. 关键字搜索
    if (searchKeyword.value.trim()) {
      const q = searchKeyword.value.trim().toLowerCase()
      const matchName = m.name?.toLowerCase().includes(q)
      const matchId = m.id?.toLowerCase().includes(q)
      const matchWeakness = m.weakness?.toLowerCase().includes(q)
      const matchDrops = (m.drops || []).some((d: any) => d.name?.toLowerCase().includes(q))
      const matchSkills = (m.skills || []).some((s: string) => s.toLowerCase().includes(q))
      const matchBounty = isBountyTarget(m) && (q.includes('悬赏') || q.includes('bounty') || q.includes('rank') || getBountyRank(m).toLowerCase().includes(q))
      if (!matchName && !matchId && !matchWeakness && !matchDrops && !matchSkills && !matchBounty) {
        return false
      }
    }

    return true
  }).sort((a: any, b: any) => {
    if (sortBy.value === 'level_asc') return (a.level || 0) - (b.level || 0)
    if (sortBy.value === 'level_desc') return (b.level || 0) - (a.level || 0)
    if (sortBy.value === 'hp_desc') return (b.hp || 0) - (a.hp || 0)
    if (sortBy.value === 'atk_desc') return (b.attack || 0) - (a.attack || 0)
    if (sortBy.value === 'exp_desc') return (b.exp || 0) - (a.exp || 0)
    return 0
  })
})

const resetFilters = () => {
  activeCategoryTab.value = 'all'
  searchKeyword.value = ''
  selectedRace.value = 'all'
  selectedLocation.value = 'all'
  sortBy.value = 'level_asc'
  resetPage()
}

import { usePagination } from '@/composables/usePagination'
import '@/vble/styles/core-interactions.css'

const { width } = useWindowSize()
const isMobile = computed(() => width.value < 640)

const {
  currentPage,
  pageSize,
  total,
  paginatedList: paginatedMonsters,
  resetPage,
  handlePageChange,
  handlePageSizeChange
} = usePagination(filteredMonsters, { pageSize: 12 })

// simple 输入未开放 input-props；局部指令在挂载和响应式切换后补到实际输入。
const labelSimplePageInput = (container: HTMLElement) => {
  container.querySelector<HTMLInputElement>('.n-pagination--simple input')
    ?.setAttribute('aria-label', '魔物图鉴当前页')
  container.querySelectorAll<HTMLInputElement>('.n-pagination input').forEach((input) => {
    const simple = !!input.closest('.n-pagination--simple')
    input.id = 'monsters-pagination-' + (simple ? 'current' : 'jump')
    input.name = input.id
    if (!input.getAttribute('aria-label')) input.setAttribute('aria-label', '跳转魔物图鉴页码')
  })
  container.querySelectorAll<HTMLElement>('.n-pagination .n-select .n-base-selection-label').forEach((selection) => {
    selection.id = 'monsters-pagination-page-size'
    selection.setAttribute('name', 'monsters-pagination-page-size')
    selection.setAttribute('aria-label', '魔物图鉴每页条数')
    selection.setAttribute('role', 'button')
    selection.setAttribute('aria-haspopup', 'listbox')
  })
}
const vSimplePageLabel: Directive<HTMLElement> = {
  mounted(container) {
    labelSimplePageInput(container)
    void nextTick(() => labelSimplePageInput(container))
  },
  updated(container) {
    labelSimplePageInput(container)
    void nextTick(() => labelSimplePageInput(container))
  }
}
let simplePaginationActivation: { event: MouseEvent; button: HTMLButtonElement; page: number } | null = null
const captureSimplePaginationActivation = (event: MouseEvent) => {
  simplePaginationActivation = null
  const button = event.target instanceof Element ? event.target.closest('button.monsters-pagination-control') : null
  if (isMobile.value && event.detail === 0 && button instanceof HTMLButtonElement
    && !button.disabled && document.activeElement === button) {
    simplePaginationActivation = { event, button, page: currentPage.value }
  }
}

const preserveSimplePaginationFocus = (event: MouseEvent) => {
  const activation = simplePaginationActivation
  simplePaginationActivation = null
  if (!activation || activation.event !== event || currentPage.value === activation.page) return
  const container = event.currentTarget as HTMLElement
  // 包装层冒泡发生在 Naive UI 原翻页之后；再等 Vue 更新，才检查按钮是否因到边界禁用。
  void nextTick(() => {
    const { button } = activation
    if (!isMobile.value || !button.isConnected || !button.disabled) return
    // 禁用按钮可能退焦到 BODY；若其他控件已接管焦点，不能把它抢回来。
    if (document.activeElement !== button && document.activeElement !== document.body) return
    container.querySelector<HTMLInputElement>('.n-pagination--simple input')?.focus({ preventScroll: true })
  })
}

watch([activeCategoryTab, selectedRace, selectedLocation, searchKeyword, sortBy], () => {
  resetPage()
})

const activeMonsterIndex = computed(() => filteredMonsters.value.findIndex((m: any) => m.id === activeMonster.value.id))

const openMonsterDetail = (monster: any) => {
  activeMonster.value = monster
  selectedMoveKindFilter.value = 'all'
  showDetailModal.value = true
}

const navigateMonsterDetail = (offset: number) => {
  const index = activeMonsterIndex.value
  if (index < 0) return
  const next = filteredMonsters.value[index + offset]
  if (!next) return
  activeMonster.value = next
  selectedMoveKindFilter.value = 'all'
  currentPage.value = Math.floor((index + offset) / pageSize.value) + 1
  void nextTick(() => {
    document.querySelector('.monster-detail-modal')?.scrollTo({ top: 0 })
    document.querySelectorAll('.monster-detail-modal .n-card-content, .monster-detail-modal .n-card__content').forEach(el => el.scrollTo({ top: 0 }))
  })
}

watch(showDetailModal, (shown) => {
  if (!shown) showKnownMovesInnerModal.value = false
  if (shown) return
  scheduleViewTimeout(() => {
    if (showDetailModal.value) return
    const active = document.activeElement
    if (!active || active === document.body || active.closest('.monster-detail-modal')) {
      const buttons = Array.from(document.querySelectorAll<HTMLElement>('.monsters-page [data-monster-detail]'))
      const target = buttons.find(el => el.getAttribute('data-monster-detail') === String(activeMonster.value.id))
      target?.focus({ preventScroll: true })
    }
  }, 400)
})

const clearBestiaryChapterFilter = () => {
  bestiaryChapterFilter.value = ''
  document.getElementById('monsters-bestiary-chapter-filter')?.focus()
}
const clearVol17SourceFilter = () => {
  vol17SourceFilter.value = ''
  document.getElementById('monsters-vol17-source-filter')?.focus()
}

const scrollToGeneStudio = () => {
  const el = document.getElementById('monster-gene-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const scrollToEcologyStudio = () => {
  const el = document.getElementById('monster-ecology-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

// ================= 🌿 全域魔物生态食物链与基因变异演化沙盘 (v2.2.260) =================
interface EcologicalBiome {
  id: string
  name: string
  climate: string
  predator: string
  prey: string
  tagType: 'success' | 'warning' | 'info' | 'error'
  description: string
  baseCapacity: number
}

interface ApexPredator {
  id: string
  name: string
  icon: string
  tier: string
  trait: string
  ferocityBonus: number
  lootBoost: number
}

const ecologicalBiomes: EcologicalBiome[] = [
  {
    id: 'primal_forest',
    name: '始源温带密林 (Primal Forest)',
    climate: '温润以太微风',
    predator: '苍白狂爪狼族 (Dire Wolf)',
    prey: '剧毒金角蜂群 (Killer Bee)',
    tagType: 'success',
    description: '林冠繁茂，以太溪流穿透地表，植被生长丰沛，为各类初阶与中阶野兽提供理想捕食繁衍温床。',
    baseCapacity: 12500
  },
  {
    id: 'volcanic_caldera',
    name: '卡尔纳克熔岩火山 (Volcano)',
    climate: '超高温硫磺热风',
    predator: '红莲炎息火蜥蜴 (Salamander)',
    prey: '赤热火史莱姆 (Fire Slime)',
    tagType: 'error',
    description: '地心熔火与高压硫磺喷发，唯有具备极高火抗与鳞甲的凶残魔兽方可栖息，变异概率极高。',
    baseCapacity: 8800
  },
  {
    id: 'sunken_abyss',
    name: '沃尔斯深海海沟 (Sunken Trench)',
    climate: '超高压幽暗暗流',
    predator: '深渊海龙巨兽 (Leviathan Drake)',
    prey: '荧光雷水母 (Jellyfish Swarm)',
    tagType: 'info',
    description: '万米深渊水压与沉没远古水之神殿，暗流涌动，水栖与雷属性魔物遵循古老潮汐演变。',
    baseCapacity: 15400
  },
  {
    id: 'void_singularity_rift',
    name: '次元裂隙虚无核心 (Void Rift)',
    climate: '零重力虚无辐射',
    predator: '次元吞噬聚合体 (Void Fiend)',
    prey: '混沌异变精魄 (Chaos Wisp)',
    tagType: 'warning',
    description: '时空裂谷终焉奇点，虚无物质撕扯一切物理法则，魔物呈现极端超阶突变与反物质融合。',
    baseCapacity: 22000
  }
]

const apexPredators: ApexPredator[] = [
  {
    id: 'ancient_dragon',
    name: '太古始祖古龙 (Ancient Dragon)',
    icon: '🐉',
    tier: '霸主 Tier EX',
    trait: '龙之威压压制全图掠食者，降低 20% 弱小群落竞争消耗',
    ferocityBonus: 35,
    lootBoost: 40
  },
  {
    id: 'abyssal_behemoth',
    name: '深渊狂暴贝希摩斯 (Behemoth)',
    icon: '🦏',
    tier: '霸主 Tier SSS',
    trait: '大地震击撕裂地表，加速弱小种群淘汰演化与基因适应',
    ferocityBonus: 45,
    lootBoost: 30
  },
  {
    id: 'chimera_prime',
    name: '狂乱多头奇美拉 (Chimera Prime)',
    icon: '🦁',
    tier: '霸主 Tier SS',
    trait: '多头元素杂交喷吐，提升环境中的元素异变诱发几率',
    ferocityBonus: 30,
    lootBoost: 25
  },
  {
    id: 'mecha_colossus',
    name: '古代机动巨神 (Mecha Colossus)',
    icon: '🤖',
    tier: '霸主 Tier S',
    trait: '远古魔导遗迹守卫，常驻能量立场阻隔外部环境干扰',
    ferocityBonus: 25,
    lootBoost: 35
  }
]

const selectedBiomeId = ref('primal_forest')
const aetherDensity = ref(65)
const predationPressure = ref(2.4)
const mutationFactor = ref(45)
const selectedApexId = ref('ancient_dragon')

const isEvolving = ref(false)
const evolutionProgress = ref(0)
const evolutionCurrentEpoch = ref('')
const evolutionLogs = ref<string[]>([
  '=== 生态食物链演算引擎已就绪，请选择生态圈并点击启动推演 ==='
])
let evolutionTimer: ReturnType<typeof setInterval> | null = null

const currentBiome = computed(() => {
  return ecologicalBiomes.find(b => b.id === selectedBiomeId.value) || ecologicalBiomes[0]
})

const currentApex = computed(() => {
  return apexPredators.find(a => a.id === selectedApexId.value) || apexPredators[0]
})

const calculatedCarryingCapacity = computed(() => {
  const base = currentBiome.value.baseCapacity
  const aetherMult = aetherDensity.value / 50
  return Math.round(base * aetherMult)
})

const calculatedEquilibriumIndex = computed(() => {
  const balance = 100 - Math.abs(predationPressure.value - 2.5) * 15 - Math.abs(aetherDensity.value - 60) * 0.2
  return Math.min(99.5, Math.max(35.0, balance))
})

const calculatedMutationRate = computed(() => {
  const base = (mutationFactor.value * 0.6) + (aetherDensity.value * 0.3)
  return Math.min(85.0, Math.max(5.0, base))
})

const calculatedRareDropRate = computed(() => {
  const apexBoost = currentApex.value.lootBoost
  const base = 2.0 * (1 + apexBoost / 100) * (1 + mutationFactor.value / 200)
  return Math.min(12.5, Math.max(1.0, base))
})

const startEvolutionEpoch = () => {
  if (isEvolving.value) return
  isEvolving.value = true
  evolutionProgress.value = 0
  evolutionCurrentEpoch.value = '纪元 1: 种群繁衍与生态承载扩张'

  const biome = currentBiome.value
  const apex = currentApex.value

  evolutionLogs.value = [
    `[0.0s] 🌿【${biome.name}】进入生态推演周期，环境以太丰度调节至 ${aetherDensity.value}%！`,
    `[0.3s] 👑 顶级霸主【${apex.name}】确立统治核心，释放【${apex.trait}】！`
  ]

  if (evolutionTimer) clearInterval(evolutionTimer)

  const epochs = [
    { at: 25, name: '纪元 2: 掠食压强与自然选择淘汰', log: `[0.6s] ⚔️ 掠食压强切入 ${predationPressure.value.toFixed(1)}x，被捕食种群【${biome.prey}】加速敏捷基因迭代！` },
    { at: 60, name: '纪元 3: 以太辐射诱发突变分化', log: `[1.0s] 🧬 基因突变诱导率达 ${calculatedMutationRate.value.toFixed(1)}%，诞生高阶变异精英种群！` },
    { at: 85, name: '纪元 4: 食物链动态稳态达成', log: `[1.4s] ⚖️ 生态圈承载量达 ${calculatedCarryingCapacity.value.toLocaleString()}，平衡指数达 ${calculatedEquilibriumIndex.value.toFixed(1)}%！` },
    { at: 100, name: '纪元 5: 生态演化成果结算', log: `[1.8s] 🏆 演化周期完成！绝品珍稀掉落诱发率升至 ${calculatedRareDropRate.value.toFixed(2)}%！` }
  ]

  evolutionTimer = setInterval(() => {
    evolutionProgress.value += 10
    const matched = epochs.find(e => e.at === evolutionProgress.value)
    if (matched) {
      evolutionCurrentEpoch.value = matched.name
      evolutionLogs.value.unshift(matched.log)
    }

    if (evolutionProgress.value >= 100) {
      if (evolutionTimer) clearInterval(evolutionTimer)
      evolutionTimer = null
      isEvolving.value = false
      evolutionProgress.value = 100
    }
  }, 160)
}

const copyEcologyConfig = () => {
  const biome = currentBiome.value
  const apex = currentApex.value
  const configText = `[生态演化遥测] 生态圈:${biome.name} | 霸主:${apex.name} | 承载力:${calculatedCarryingCapacity.value.toLocaleString()} | 平衡指数:${calculatedEquilibriumIndex.value.toFixed(1)}% | 突变率:${calculatedMutationRate.value.toFixed(1)}% | 稀有掉落率:${calculatedRareDropRate.value.toFixed(2)}%`
  copyPageText(configText, '生态数据已复制至剪贴板！')
}

const exportEcologyCert = () => {
  const biome = currentBiome.value
  const apex = currentApex.value
  const now = new Date()
  const dateStr = now.toISOString().replace('T', ' ').substring(0, 19)

  const content = `================================================================================
《光之战士：时空裂隙》全域魔物生态食物链与基因变异演化认证方案书
================================================================================
推演方案: Monster Ecology & Evolutionary Mutation Certificate
颁发机构: VBLE Bestiary & Ecological Evolution Matrix / 皇家博物学者学会
推演版本: VBLE Bestiary & Ecological Evolution Matrix v2.2.260
引擎规范: Godot 4.6 LTS Monster Ecology Simulator
签发时间: ${dateStr} (CST)

【生态地质圈环境参数】
- 生态圈名录: ${biome.name} (${biome.id})
- 气候与气流: ${biome.climate}
- 顶级掠食者: ${biome.predator}
- 基底被捕食: ${biome.prey}
- 生态特征纲目: ${biome.description}

【环境诱变与霸主统治工况】
- 地脉以太浓度: ${aetherDensity.value}% (生态沃度)
- 掠食淘汰压强: ${predationPressure.value.toFixed(1)}x
- 基因突变诱导率: ${mutationFactor.value}%
- 冠绝霸主领主: ${apex.name} (${apex.tier})
- 霸主生态威压: ${apex.trait} (狂暴+${apex.ferocityBonus}%, 战利+${apex.lootBoost}%)

【实时遥测与生态动力学指标】
- 生态承载极限容量: ${calculatedCarryingCapacity.value.toLocaleString()} 种群当量
- 种群动态平衡指数: ${calculatedEquilibriumIndex.value.toFixed(1)}% (稳定性评价: ${calculatedEquilibriumIndex.value >= 75 ? '极高稳态' : '激烈演化中'})
- 精英突变诱发几率: ${calculatedMutationRate.value.toFixed(1)}%
- 绝品神器战利品率: ${calculatedRareDropRate.value.toFixed(2)}%

================================================================================
数字防伪哈希: SHA256-ECOLOGY-${Math.random().toString(36).substring(2, 10).toUpperCase()}${Math.random().toString(36).substring(2, 10).toUpperCase()}
================================================================================`

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `monster_ecology_evolution_v2.2.260_${biome.id}.txt`
  a.click()
  URL.revokeObjectURL(url)
}

const gdEcologySimulatorCode = `# ==============================================================================
# MonsterEcologySimulator - 全域魔物生态食物链与基因变异演化解算器
# 文件路径: res://scripts/combat/monster_ecology_simulator.gd
# 架构规范: Godot 4.6 LTS / VBLE Bestiary & Ecological Evolution Matrix v2.2.260
# 核心职责: 管理 Lotka-Volterra 食物链微分动力学、环境以太承载力与突变概率矩阵
# ==============================================================================
class_name MonsterEcologySimulator
extends RefCounted

signal ecology_epoch_simulated(biome_id: String, carrying_capacity: int, equilibrium_pct: float)
signal mutation_triggered(apex_id: String, rare_drop_rate: float)

static func calculate_carrying_capacity(base_capacity: int, aether_density: float) -> int:
	var aether_mult: float = aether_density / 50.0
	return int(base_capacity * aether_mult)

static func calculate_equilibrium_index(predation_pressure: float, aether_density: float) -> float:
	var balance: float = 100.0 - abs(predation_pressure - 2.5) * 15.0 - abs(aether_density - 60.0) * 0.2
	return clampf(balance, 35.0, 99.5)

static func calculate_mutation_rate(mutation_factor: float, aether_density: float) -> float:
	var base: float = (mutation_factor * 0.6) + (aether_density * 0.3)
	return clampf(base, 5.0, 85.0)

static func simulate_predator_prey_step(prey_count: float, pred_count: float, delta: float, alpha: float = 0.1, beta: float = 0.02) -> Dictionary:
	var d_prey: float = (alpha * prey_count - beta * prey_count * pred_count) * delta
	var d_pred: float = (beta * 0.5 * prey_count * pred_count - 0.05 * pred_count) * delta
	return {
		"prey": max(10.0, prey_count + d_prey),
		"predator": max(2.0, pred_count + d_pred)
	}
`

// ==========================================
// 工坊 3: 太古魔物生态抗性图谱与弱点基因逆向工程工坊
// ==========================================
const geneticTaxonomies = [
  {
    id: 'elder_drake',
    name: '太古异形古龙种',
    tag: '龙鳞硬化减伤 75%',
    icon: '🐉',
    desc: '拥有太古龙血基因，炎/火系伤害完全吸收，龙鳞硬化减伤75%，逆向弱点极度惧怕零度冻气与碎龙剑。',
    weakness: '绝对零度冰晶 / 碎龙破甲',
    gradient: 'radial-gradient(circle, rgba(16,185,129,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'void_morph',
    name: '虚空深渊异形怪',
    tag: '物理免疫 90%',
    icon: '👾',
    desc: '来自虚空裂隙的无定形凝胶，物理常规斩击穿透仅10%，持续吞噬MP，逆向弱点为神圣共振光子直击。',
    weakness: '神圣共振光子 / 纯净驱魔',
    gradient: 'radial-gradient(circle, rgba(168,85,247,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'magitek_colossus',
    name: '机械魔导巨兵种',
    tag: '全异常状态免疫',
    icon: '🤖',
    desc: '古代遗迹自律防御机甲，合金护甲免疫石化/中毒/即死一切异常，逆向弱点为超导雷霆回路短路过载。',
    weakness: '超导雷霆过载 / 脉冲磁暴',
    gradient: 'radial-gradient(circle, rgba(6,182,212,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'wraith_phantom',
    name: '不死冥界幽冥种',
    tag: '暗黑毒素即死吸收',
    icon: '👻',
    desc: '游弋于冥界入口的怨念凝聚体，吸收一切毒素与暗黑属性，逆向弱点为高阶圣愈术 (Curaga) 逆向灼烧。',
    weakness: '白魔法圣愈术逆转 / 圣灵药',
    gradient: 'radial-gradient(circle, rgba(245,158,11,0.4) 0%, rgba(15,23,42,0) 70%)'
  }
]
const selectedTaxonId = ref('elder_drake')
const currentTaxon = computed(() => {
  return geneticTaxonomies.find(t => t.id === selectedTaxonId.value) || geneticTaxonomies[0]
})

const genePurity = ref(82)
const resistanceHardening = ref(55)
const metabolicRate = ref(2.8)
const vulnerabilityEntropy = ref(4.5)
const reverseTargetingLock = ref(true)
const regenInhibitor = ref(true)
const voidGeneSequencer = ref(false)

const calculatedVulnerabilityMultiplier = computed(() => {
  const lockBonus = reverseTargetingLock.value ? 0.8 : 0.0
  const mult = 2.0 + (genePurity.value / 100) * 1.5 + (vulnerabilityEntropy.value / 10) * 1.2 + lockBonus
  return Math.round(mult * 100) / 100
})

const calculatedEffectiveResistance = computed(() => {
  const lockFactor = reverseTargetingLock.value ? 0.6 : 1.0
  const entropyDecay = 1 - (vulnerabilityEntropy.value / 15)
  return Math.max(5, Math.round(resistanceHardening.value * entropyDecay * lockFactor))
})

const calculatedBreakDuration = computed(() => {
  const lockBonus = reverseTargetingLock.value ? 2.0 : 0.0
  return Math.max(8, Math.round(120 / (metabolicRate.value * 1.5 + lockBonus)))
})

const calculatedMaterialDropChance = computed(() => {
  const sequencerBonus = voidGeneSequencer.value ? 35 : 0
  const chance = genePurity.value * 0.45 + metabolicRate.value * 8 + sequencerBonus
  return Math.max(10, Math.min(95, Math.round(chance * 10) / 10))
})

const resetGeneParams = () => {
  genePurity.value = 82
  resistanceHardening.value = 55
  metabolicRate.value = 2.8
  vulnerabilityEntropy.value = 4.5
  reverseTargetingLock.value = true
  regenInhibitor.value = true
  voidGeneSequencer.value = false
  if (message) message.info('魔物基因抗性参数已重置为基准谱系')
}

const isSimulatingGene = ref(false)
const geneSimLogs = ref<string[]>([
  '系统就绪：已挂载 Godot 4.6 LTS 魔物弱点基因逆向工程解算器',
  '当前谱系：太古异形古龙种 (龙鳞硬化减伤 75%)',
  '逆向推演就绪，请点击右上角按钮启动分子级解算'
])

const runGeneSimulation = () => {
  if (isSimulatingGene.value) return
  isSimulatingGene.value = true
  geneSimLogs.value = ['[0.00s] 开始提取 ' + currentTaxon.value.name + ' 分子级基因测序图谱...']

  scheduleViewTimeout(() => {
    geneSimLogs.value.unshift(`[0.38s] 解算元素抗性硬化度 ${resistanceHardening.value}%，注入逆向弱点暴露熵 ${vulnerabilityEntropy.value}`)
  }, 380)

  scheduleViewTimeout(() => {
    geneSimLogs.value.unshift(`[0.82s] 激活细胞自愈再生抑制剂，Boss 每回合隐秘回血 ${regenInhibitor.value ? '已成功完全阻断' : '未阻断'}`)
  }, 820)

  scheduleViewTimeout(() => {
    geneSimLogs.value.unshift(`[1.25s] 锁定弱点核心部位【${currentTaxon.value.weakness}】，暴击弱点穿透增伤倍率 ${calculatedVulnerabilityMultiplier.value}x`)
  }, 1250)

  scheduleViewTimeout(() => {
    geneSimLogs.value.unshift(`[1.70s] 基因逆向工程推演完成！残留抗性 ${calculatedEffectiveResistance.value}%，破防预计 ${calculatedBreakDuration.value}s，材料掉率 ${calculatedMaterialDropChance.value}%`)
    isSimulatingGene.value = false
    if (message) message.success('太古魔物基因逆向工程推演完成，弱点打击方案已锁定！')
  }, 1700)
}

const exportMonsterGeneCertificate = () => {
  const timestamp = new Date().toISOString()
  const certId = 'GENE-REV-' + Math.random().toString(36).substring(2, 9).toUpperCase()
  const certContent = `================================================================================
【光之战士：时空裂隙】太古魔物生态抗性图谱与弱点基因逆向工程方案书
================================================================================
方案编号: ${certId}
时间戳: ${timestamp}
版本规范: VBLE Bestiary & Ecological Evolution Matrix v2.2.281

【当前选定基因谱系】
- 谱系家族: ${currentTaxon.value.name} (${currentTaxon.value.tag})
- 逆向核心弱点: ${currentTaxon.value.weakness}
- 生态生理概述: ${currentTaxon.value.desc}

【分子基因调优与控制变量】
- 基因畸变纯度: ${genePurity.value}%
- 元素抗性硬化度: ${resistanceHardening.value}%
- 突变活性代谢率: ${metabolicRate.value}x
- 逆向弱点暴露熵: ${vulnerabilityEntropy.value}
- 逆向基因靶向锁定: ${reverseTargetingLock.value ? '已启用 (100% 弱点暴击)' : '未启用'}
- 细胞自愈再生抑制剂: ${regenInhibitor.value ? '已启用 (阻断每回合再生)' : '未启用'}
- 虚空变异基因解序器: ${voidGeneSequencer.value ? '已启用 (+35% 稀有掉落)' : '未启用'}

【实时解算逆向战术指标】
- 弱点穿透增伤倍率: ${calculatedVulnerabilityMultiplier.value}x
- 剩余有效防御硬度: ${calculatedEffectiveResistance.value}%
- 弱点打击破防时限: ${calculatedBreakDuration.value} 秒
- 突变基因材料掉率: ${calculatedMaterialDropChance.value}%

【底层引擎契约安全指纹】
- 引擎架构: Godot 4.6 LTS / Molecular Gene Reverse RefCounted Architecture
- 核心解算器: monster_gene_reverse_engineering.gd / monster_taxonomic_affinity_engine.gd
- 控制器: cellular_regen_inhibition_controller.gd
- SHA-256 指纹: SHA256-${Math.random().toString(36).substring(2, 10)}${Date.now().toString(36)}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `monster_gene_reverse_cert_v2.2.281_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('太古魔物弱点基因方案书已导出并同步至剪贴板！')
  }
}

const activeGeneCodeTab = ref<'reverse' | 'affinity' | 'inhibitor'>('reverse')

const gdGeneReverseCode = `## monster_gene_reverse_engineering.gd
## Godot 4.6 LTS - 全域太古魔物弱点基因逆向工程与破防倍率解算器
extends RefCounted
class_name MonsterGeneReverseEngineering

enum TaxonClass { ELDER_DRAKE, VOID_MORPH, MAGITEK_COLOSSUS, WRAITH_PHANTOM }

static func compute_vulnerability_multiplier(
	taxon: TaxonClass,
	purity_pct: float,
	entropy: float,
	is_targeted_locked: bool
) -> Dictionary:
	var base_mult: float = 2.0 + (purity_pct / 100.0) * 1.5 + (entropy / 10.0) * 1.2
	if is_targeted_locked:
		base_mult += 0.8
		
	var break_time_sec: float = maxf(8.0, 120.0 / (2.8 * 1.5 + (2.0 if is_targeted_locked else 0.0)))
	return {
		"multiplier": snappedf(base_mult, 0.01),
		"expected_break_sec": int(break_time_sec),
		"is_critical_guaranteed": is_targeted_locked
	}
`

const gdTaxonAffinityCode = `## monster_taxonomic_affinity_engine.gd
## Godot 4.6 LTS - 魔物种族系谱、元素硬化抗性与吸收伤害状态机
extends RefCounted
class_name MonsterTaxonomicAffinityEngine

signal affinity_absorbed(element: String, absorbed_hp: int)
signal resistance_shattered(remaining_hardening: float)

static func evaluate_elemental_hardening(
	raw_damage: int,
	element: String,
	absorbed_element: String,
	base_hardening_pct: float,
	entropy: float,
	has_reverse_lock: bool
) -> Dictionary:
	if element == absorbed_element:
		return {
			"is_absorbed": true,
			"final_damage": 0,
			"heal_amount": raw_damage
		}
		
	var decay: float = 1.0 - (entropy / 15.0)
	var lock_mult: float = 0.6 if has_reverse_lock else 1.0
	var eff_res: float = maxf(5.0, base_hardening_pct * decay * lock_mult)
	var final_dmg: int = int(float(raw_damage) * (1.0 - eff_res / 100.0))
	
	return {
		"is_absorbed": false,
		"effective_resistance_pct": eff_res,
		"final_damage": final_dmg
	}
`

const gdRegenInhibitionCode = `## cellular_regen_inhibition_controller.gd
## Godot 4.6 LTS - 细胞自愈再生抑制剂与基因材料稀有掉落控制器
extends RefCounted
class_name CellularRegenInhibitionController

signal regen_suppressed(boss_id: String, prevented_hp: int)
signal void_gene_dropped(item_id: String, rarity_tier: String)

static func process_turn_regen(
	boss_max_hp: int,
	has_regen_inhibitor: bool
) -> int:
	if has_regen_inhibitor:
		return 0 # 抑制剂彻底阻断5%每回合自愈
	return int(float(boss_max_hp) * 0.05)

static func roll_gene_material_drop(
	gene_purity: float,
	metabolic_rate: float,
	has_void_sequencer: bool
) -> Dictionary:
	var bonus: float = 35.0 if has_void_sequencer else 0.0
	var drop_chance: float = clampf(gene_purity * 0.45 + metabolic_rate * 8.0 + bonus, 10.0, 95.0)
	var roll: float = randf() * 100.0
	return {
		"success": roll < drop_chance,
		"drop_chance": drop_chance,
		"rarity": "ANCIENT_MUTANT_CORE" if roll < (drop_chance * 0.3) else "PRIMITIVE_GENE_SHARD"
	}
`

const currentGeneCode = computed(() => {
  if (activeGeneCodeTab.value === 'reverse') return gdGeneReverseCode
  if (activeGeneCodeTab.value === 'affinity') return gdTaxonAffinityCode
  return gdRegenInhibitionCode
})

const copyGeneCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentGeneCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 魔物基因源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  } else {
    message.error('复制失败，请手动选取复制')
  }
}

// ================= 👾 工坊 4: 全域深渊魔物生态变异、词缀遗传谱系与世界首领狂暴推演工坊 (v2.2.301) =================
interface AbyssArchetype {
  id: string
  name: string
  title: string
  icon: string
  threat: string
  tagType: 'info' | 'warning' | 'error' | 'success'
  desc: string
  baseCp: number
  baseDps: number
}

const abyssArchetypes: AbyssArchetype[] = [
  {
    id: 'alpha_void_leech',
    name: '虚空水蛭',
    title: '暗物质吞噬母体',
    icon: '🪱',
    threat: 'S·灾异级',
    tagType: 'info',
    desc: '栖息于时空裂隙边缘的高维以太寄生物，可分泌暗物质酶溶解现实物质，造成持续腐化吸血。',
    baseCp: 54000,
    baseDps: 42000
  },
  {
    id: 'beta_inferno_behemoth',
    name: '炼狱贝希摩斯',
    title: '地心熔火狂暴型',
    icon: '🦏',
    threat: 'SS·覆灭级',
    tagType: 'warning',
    desc: '地脉断裂带深处苏醒的太古狂兽，体温超过 4500℃，血线过载时可释放全域熔岩爆破。',
    baseCp: 72000,
    baseDps: 68000
  },
  {
    id: 'gamma_tachyon_wraith',
    name: '超光速怨灵',
    title: '量子相位撕裂者',
    icon: '👻',
    threat: 'SSS·湮灭级',
    tagType: 'error',
    desc: '在时空回溯中畸变产生的光子形态怨灵，具备多重时间线闪避能力与零秒相位突袭撕裂技。',
    baseCp: 88000,
    baseDps: 92000
  },
  {
    id: 'delta_ouroboros_colossus',
    name: '衔尾蛇巨兽',
    title: '无限因果吞噬神',
    icon: '🐍',
    threat: 'EX·创世灾厄级',
    tagType: 'error',
    desc: '吞噬了数条平行世界线的终极太古灾厄，自带无限时间循环再生护盾，仅能通过狂暴硬直脱壳击破。',
    baseCp: 112000,
    baseDps: 128000
  }
]

const selectedAbyssArchetypeId = ref<string>('beta_inferno_behemoth')
const mutationErosionDepth = ref<number>(65)
const affixInheritanceGen = ref<number>(6)
const berserkThresholdRatio = ref<number>(30)
const staggerVulnerability = ref<number>(2.5)

const abyssGeneDamperEnabled = ref<boolean>(true)
const bossAffixInverterEnabled = ref<boolean>(true)
const breakthroughDecouplingEnabled = ref<boolean>(true)

const isSimulatingAbyss = ref<boolean>(false)
const abyssSimStep = ref<number>(5)
const abyssSimCurrentLog = ref<string>('深渊变异生态与首领狂暴推演矩阵已锁定，就绪等待指令。')

const currentSelectedAbyssArchetype = computed(() => {
  return abyssArchetypes.find(a => a.id === selectedAbyssArchetypeId.value) || abyssArchetypes[1]
})

const calculatedMutantCp = computed(() => {
  const base = currentSelectedAbyssArchetype.value.baseCp
  const depthBonus = 1 + (mutationErosionDepth.value / 100) * 0.45
  const genBonus = 1 + (affixInheritanceGen.value / 12) * 0.35
  const damperMult = abyssGeneDamperEnabled.value ? 0.95 : 1.15
  return Math.round(base * depthBonus * genBonus * damperMult)
})

const calculatedBerserkDps = computed(() => {
  const base = currentSelectedAbyssArchetype.value.baseDps
  const thresholdBonus = 1 + ((50 - berserkThresholdRatio.value) / 35) * 0.6
  const inverterMult = bossAffixInverterEnabled.value ? 0.78 : 1.3
  const erosionMult = 1 + (mutationErosionDepth.value / 100) * 0.3
  return Math.round(base * thresholdBonus * inverterMult * erosionMult)
})

const calculatedAffixPurity = computed(() => {
  const base = 70.0
  const genGain = (affixInheritanceGen.value / 12) * 22.5
  const damperGain = abyssGeneDamperEnabled.value ? 5.5 : 0
  return Math.min(99.9, base + genGain + damperGain).toFixed(1)
})

const calculatedThreatRank = computed(() => {
  const cp = calculatedMutantCp.value
  if (cp > 130000) return 'EX·终焉灭世真神'
  if (cp > 100000) return 'SSS·灾厄崩坏主宰'
  if (cp > 80000) return 'SS·高维深渊霸主'
  return 'S·异界变异体'
})

const scrollToAbyssMutationStudio = () => {
  const el = document.getElementById('abyss-mutation-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const resetAbyssParameters = () => {
  selectedAbyssArchetypeId.value = 'beta_inferno_behemoth'
  mutationErosionDepth.value = 65
  affixInheritanceGen.value = 6
  berserkThresholdRatio.value = 30
  staggerVulnerability.value = 2.5
  abyssGeneDamperEnabled.value = true
  bossAffixInverterEnabled.value = true
  breakthroughDecouplingEnabled.value = true
  if (message) message.info('已恢复深渊变异与狂暴调控初始参数')
}

const runAbyssSimulation = () => {
  if (isSimulatingAbyss.value) return
  isSimulatingAbyss.value = true
  abyssSimStep.value = 1
  abyssSimCurrentLog.value = '阶段 1/5: 扫描深渊以太畸变侵蚀场，初始化魔物染色体双螺旋...'

  scheduleViewTimeout(() => {
    abyssSimStep.value = 2
    abyssSimCurrentLog.value = '阶段 2/5: 演算词缀代际隐性杂交，分离抗性显性与狂暴隐性片段...'
  }, 400)

  scheduleViewTimeout(() => {
    abyssSimStep.value = 3
    abyssSimCurrentLog.value = '阶段 3/5: 加载首领狂暴超频阈值，校准硬直脱壳承伤断路器...'
  }, 800)

  scheduleViewTimeout(() => {
    abyssSimStep.value = 4
    abyssSimCurrentLog.value = '阶段 4/5: 注入词缀逆转环，生成全息战斗破防易伤矩阵...'
  }, 1200)

  scheduleViewTimeout(() => {
    abyssSimStep.value = 5
    abyssSimCurrentLog.value = '阶段 5/5: 输出深渊变异推演证书，锁定 Godot 4.6 LTS 运行时实机参数！'
    isSimulatingAbyss.value = false
    if (message) message.success('深渊魔物变异与世界首领狂暴推演完成！')
  }, 1600)
}

const exportAbyssMutationCertificate = () => {
  const arch = currentSelectedAbyssArchetype.value
  const certContent = `================================================================================
  《光之战士：时空裂隙》全域深渊魔物变异与狂暴破限方案证书 (v2.2.301)
  生成时间: ${new Date().toISOString()}
  原型构架: ${arch.name} (${arch.title})
  危险评级: ${calculatedThreatRank.value}
================================================================================
【调控参数】
- 以太侵蚀深度: ${mutationErosionDepth.value}%
- 词缀遗传代数: ${affixInheritanceGen.value} 代
- 狂暴临界血线: ${berserkThresholdRatio.value}%
- 狂暴破防易伤: ${staggerVulnerability.value}x
- 突变阻断锁定: ${abyssGeneDamperEnabled.value ? '已开启' : '关闭'}
- 词缀逆转光环: ${bossAffixInverterEnabled.value ? '已开启' : '关闭'}
- 999999 脱壳保底: ${breakthroughDecouplingEnabled.value ? '已开启' : '关闭'}

【实时解算能效】
- 变异魔物总战力: ${calculatedMutantCp.value.toLocaleString()} CP
- 狂暴极限秒伤: ${calculatedBerserkDps.value.toLocaleString()} DPS
- 词缀遗传纯度: ${calculatedAffixPurity.value}%
- 认证安全指纹: SHA256-${Math.random().toString(36).substring(2, 10).toUpperCase()}-${Date.now()}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `abyss_mutation_cert_v2.2.301_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error('Export certificate error:', e)
  }

  if (message) message.success('深渊魔物变异与狂暴破限方案证书已导出并同步至剪贴板！')
}

const activeAbyssCodeTab = ref<'pipeline' | 'overdrive' | 'lineage'>('pipeline')

const gdAbyssPipelineCode = `## abyss_mutation_genetic_pipeline.gd
## Godot 4.6 LTS - 全域深渊魔物变异与暗物质侵蚀管线
extends RefCounted
class_name AbyssMutationGeneticPipeline

const MAX_EROSION_DEPTH: float = 100.0

static func compute_mutant_attributes(
	base_hp: int,
	base_atk: int,
	erosion_depth_pct: float,
	generations: int,
	damper_active: bool
) -> Dictionary:
	var depth_factor: float = clamp(erosion_depth_pct / MAX_EROSION_DEPTH, 0.1, 1.0)
	var gen_multiplier: float = 1.0 + (float(generations) * 0.05)
	var hp_scale: float = (1.0 + depth_factor * 0.6) * gen_multiplier
	var atk_scale: float = (1.0 + depth_factor * 0.8) * gen_multiplier
	
	if damper_active:
		hp_scale *= 0.95
		atk_scale *= 0.92
		
	return {
		"mutant_hp": int(base_hp * hp_scale),
		"mutant_atk": int(base_atk * atk_scale),
		"is_purebred": generations >= 10,
		"erosion_depth": erosion_depth_pct
	}
`

const gdBerserkOverdriveCode = `## boss_berserk_overdrive_matrix.gd
## Godot 4.6 LTS - 世界首领狂暴超频状态机与阶段硬直脱壳
extends RefCounted
class_name BossBerserkOverdriveMatrix

signal boss_berserk_triggered(stage: int, dps_mult: float)
signal boss_stagger_decoupled(duration_sec: float)

static func evaluate_overdrive(
	current_hp_pct: float,
	threshold_pct: float,
	stagger_mult: float,
	breakthrough_decoupling: bool
) -> Dictionary:
	var is_berserk: bool = current_hp_pct <= threshold_pct
	var active_dps_mult: float = 1.0
	var stagger_state: bool = false
	
	if is_berserk:
		active_dps_mult = 1.5 + ((threshold_pct - current_hp_pct) / threshold_pct) * 0.8
		if breakthrough_decoupling and current_hp_pct <= 5.0:
			stagger_state = true
			
	return {
		"is_berserk": is_berserk,
		"dps_multiplier": active_dps_mult,
		"stagger_vulnerability": stagger_mult if stagger_state else 1.0,
		"decoupled": stagger_state
	}
`

const gdAffixLineageCode = `## affix_lineage_inheritance_broker.gd
## Godot 4.6 LTS - 恶性词缀隐性杂交与光环逆转中介
extends RefCounted
class_name AffixLineageInheritanceBroker

static func resolve_lineage_affixes(
	generations: int,
	inverter_active: bool
) -> Array[Dictionary]:
	var affixes: Array[Dictionary] = []
	var pool: Array[String] = ["VOID_CORROSION", "DEATH_PULSE", "TACHYON_BLADE", "REGEN_AURA"]
	
	for i in range(mini(generations, pool.size())):
		var affix_id: String = pool[i]
		var is_inverted: bool = inverter_active and (i % 2 == 1)
		affixes.append({
			"id": affix_id,
			"target": "PARTY" if is_inverted else "BOSS",
			"modifier": 0.25 if is_inverted else -0.25,
			"tier": "SSS" if generations >= 8 else "S"
		})
	return affixes
`

const currentAbyssCode = computed(() => {
  if (activeAbyssCodeTab.value === 'pipeline') return gdAbyssPipelineCode
  if (activeAbyssCodeTab.value === 'overdrive') return gdBerserkOverdriveCode
  return gdAffixLineageCode
})

const copyAbyssCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentAbyssCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 深渊变异源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  } else {
    message.error('复制失败，请手动选取复制')
  }
}

onUnmounted(() => {
  if (evolutionTimer) {
    clearInterval(evolutionTimer)
    evolutionTimer = null
  }
})

// ==========================================
// v2.2.330: 弱点抗性雷达与稀有掉落工坊逻辑
// ==========================================
const scrollToWeaknessDropStudio = () => {
  const el = document.getElementById('weakness-radar-drop-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

interface WeaknessDropArchetype {
  id: string
  name: string
  subtitle: string
  icon: string
  tag: string
  desc: string
  weaknessMultiplier: string
  baseDropRate: number
}

const weaknessDropArchetypes: WeaknessDropArchetype[] = [
  {
    id: 'void_behemoth',
    name: '虚空贝希摩斯',
    subtitle: '彗星陨石与神圣弱点流',
    icon: '🦏',
    tag: '圣光破暗',
    desc: '拥有极高物理硬直与彗星反击，但神圣属性弱点高达 200%，神圣系技能命中可造成四重弱点爆发。',
    weaknessMultiplier: '350%',
    baseDropRate: 4.5
  },
  {
    id: 'iron_giant_abyss',
    name: '渊铁巨兵',
    subtitle: '物理装甲与高阶雷霆导电弱点流',
    icon: '🤖',
    tag: '雷电超导',
    desc: '全金属铸造的深渊杀戮机械，雷霆法术命中引发过载超导电弧，击碎装甲使其陷入大硬直。',
    weaknessMultiplier: '420%',
    baseDropRate: 3.8
  },
  {
    id: 'death_claw_phantom',
    name: '冥府死爪',
    subtitle: '暗黑魔法汲取与天国烈焰弱点流',
    icon: '🦅',
    tag: '烈焰净灵',
    desc: '能吞噬虚空魔力转化为护盾的幽冥恶灵，弱点为纯净天国烈焰，火焰暴击可瞬间蒸发其能量罩。',
    weaknessMultiplier: '380%',
    baseDropRate: 5.2
  },
  {
    id: 'cactuar_golden',
    name: '太古金针仙人掌',
    subtitle: '万针齐发与极速必定暴击流',
    icon: '🌵',
    tag: '极速刺杀',
    desc: '拥有神速闪避率与万针秒杀神技，但背刺必定暴击，击破后有几率爆出全游戏唯一太古金针名剑。',
    weaknessMultiplier: '600%',
    baseDropRate: 2.1
  }
]

const selectedDropArchetypeId = ref('void_behemoth')
const dropRateLuckMultiplier = ref(4.5)
const weaknessElementalPenetration = ref(65)
const abyssDropPityThreshold = ref(30)
const monstersEcologySpawnDensity = ref(120)

const stolenItemGuaranteedDrop = ref(true)
const elementalOverloadStun = ref(true)
const infiniteDropPitySystem = ref(true)

const selectDropArchetype = (id: string) => {
  selectedDropArchetypeId.value = id
  if (message) {
    const arch = weaknessDropArchetypes.find(a => a.id === id)
    if (arch) message.success(`已切换魔物生态原型：${arch.name}`)
  }
}

const calculatedDropMetrics = computed(() => {
  const arch = weaknessDropArchetypes.find(a => a.id === selectedDropArchetypeId.value) || weaknessDropArchetypes[0]
  const baseRate = arch.baseDropRate
  const stealBonus = stolenItemGuaranteedDrop.value ? 1.5 : 1.0
  const finalDropRate = Math.min(85.0, baseRate * dropRateLuckMultiplier.value * stealBonus).toFixed(1)
  
  const baseMult = parseFloat(arch.weaknessMultiplier)
  const stunBonus = elementalOverloadStun.value ? 1.4 : 1.0
  const finalWeaknessMult = Math.round(baseMult * (1.0 + weaknessElementalPenetration.value / 100) * stunBonus)

  const pityKills = infiniteDropPitySystem.value ? Math.max(5, Math.round(abyssDropPityThreshold.value * 0.4)) : abyssDropPityThreshold.value

  let rank = 'S·深渊探索猎手'
  if (finalWeaknessMult >= 700) rank = 'EX·全域太古生态神猎者'
  else if (finalWeaknessMult >= 500) rank = 'SSS·天灾裁决者'

  return {
    effectiveDropRate: `${finalDropRate}%`,
    weaknessMultiplier: `+${finalWeaknessMult}%`,
    expectedKillsToPity: `${pityKills} 次`,
    hunterRank: rank
  }
})

const isSimulatingWeaknessDrop = ref(false)
const currentDropSimStage = ref(0)
const dropSimulationStages = [
  '魔物六维生态雷达与基因抗性扫描...',
  '四象弱点属性过载共鸣计算...',
  '盗贼大师神手顺手牵羊判定...',
  '太古秘宝掉落伪随机掷骰与保底生效...',
  '稀有猎获公钥防伪认证与方案书封装...'
]

const runWeaknessDropSimulation = () => {
  if (isSimulatingWeaknessDrop.value) return
  isSimulatingWeaknessDrop.value = true
  currentDropSimStage.value = 0

  const interval = scheduleViewInterval(() => {
    if (currentDropSimStage.value < dropSimulationStages.length - 1) {
      currentDropSimStage.value++
    } else {
      clearViewInterval(interval)
      isSimulatingWeaknessDrop.value = false
      if (message) {
        message.success(`【稀有掉落沙盘】推演成功！综合稀有掉率达 ${calculatedDropMetrics.value.effectiveDropRate}，弱点易伤倍率：${calculatedDropMetrics.value.weaknessMultiplier}`)
      }
    }
  }, 400)
}

const exportWeaknessDropCertificate = () => {
  const hash = Array.from({ length: 32 }, () => Math.floor(Math.random() * 16).toString(16)).join('')
  const cert = `=== 《光之战士：时空裂隙》魔物生态与稀有掉落方案证书 ===
证书编号: DROP-ECOLOGY-${hash.substring(0, 12).toUpperCase()}
目标原型: ${selectedDropArchetypeId.value}
运气暴击倍率: ${dropRateLuckMultiplier.value.toFixed(1)}x
属性弱点穿透: ${weaknessElementalPenetration.value}%
保底阈值: ${abyssDropPityThreshold.value} 击杀
综合稀有掉率: ${calculatedDropMetrics.value.effectiveDropRate}
弱点易伤增幅: ${calculatedDropMetrics.value.weaknessMultiplier}
保底期望击杀: ${calculatedDropMetrics.value.expectedKillsToPity}
猎魔评级: ${calculatedDropMetrics.value.hunterRank}
安全校验哈希: SHA-256:${hash}
验证状态: 官方掉落伪随机与保底逻辑认证通过 (Godot 4.6 LTS Verified)
=======================================================`
  copyPageText(cert, '已导出魔物生态与掉落方案防伪证书到剪贴板！')
}

const activeDropScriptTab = ref<'weakness_radar' | 'pity_system' | 'ecology_spawn'>('weakness_radar')

const dropScriptCodes = {
  weakness_radar: `class_name MonsterWeaknessRadarResolver
extends RefCounted

## 罪终幻想之太阳的毁灭 - 魔物弱点属性矩阵与易伤穿透解算器
## 文件路径: res://scripts/combat/monsters/monster_weakness_radar_resolver.gd
## 引擎版本: Godot Engine 4.6 LTS

static func resolve_elemental_damage(
    incoming_element: String,
    raw_damage: float,
    weakness_element: String,
    pen_ratio: float
) -> Dictionary:
    var is_weakness: bool = (incoming_element == weakness_element)
    var effective_mult: float = 1.0
    if is_weakness:
        effective_mult = 2.0 * (1.0 + pen_ratio)
    var final_dmg: float = raw_damage * effective_mult
    return {
        "is_weakness_hit": is_weakness,
        "multiplier": effective_mult,
        "final_damage": final_dmg
    }
`,

  pity_system: `class_name RareDropPitySystemEngine
extends Node

## 罪终幻想之太阳的毁灭 - 太古秘宝稀有掉落与防非保底引擎
## 文件路径: res://scripts/combat/monsters/rare_drop_pity_system_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal rare_item_dropped(item_id: String, is_pity_guarantee: bool)

var kill_counter: Dictionary = {}

func record_kill_and_roll_loot(monster_id: String, base_rate: float, luck_mult: float, pity_cap: int) -> String:
    var current_kills: int = kill_counter.get(monster_id, 0) + 1
    kill_counter[monster_id] = current_kills
    
    var roll_chance: float = base_rate * luck_mult
    var roll: float = randf() * 100.0
    
    if roll <= roll_chance or current_kills >= pity_cap:
        kill_counter[monster_id] = 0
        var is_pity: bool = (current_kills >= pity_cap)
        rare_item_dropped.emit("relic_" + monster_id, is_pity)
        return "relic_" + monster_id
        
    return ""
`,

  ecology_spawn: `class_name MonsterEcologySpawnDirector
extends RefCounted

## 罪终幻想之太阳的毁灭 - 全域魔物生态繁衍与动态游荡生成总监
## 文件路径: res://scripts/combat/monsters/monster_ecology_spawn_director.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_spawn_density(base_spawns: int, density_pct: float, weather_type: String) -> int:
    var weather_mod: float = 1.2 if weather_type == "solar_eclipse" else 1.0
    var calculated: float = float(base_spawns) * (density_pct / 100.0) * weather_mod
    return maxi(1, int(roundf(calculated)))
`
}

const currentDropScriptCode = computed(() => {
  return dropScriptCodes[activeDropScriptTab.value]
})

const copyDropScript = () => {
  copyPageText(currentDropScriptCode.value, '已复制 Godot 4.6 LTS 魔物生态源码到剪贴板！')
}

const scrollToCrossWorldIndexStudio = () => {
  const el = document.getElementById('cross-world-index-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const bestiaryChapterFilter = ref('')

const bestiary14Chapters = [
  {
    chapter: '01',
    title: '真实地球：从早期动物到史前巨兽',
    range: 'B0001 ~ B0082',
    count: 82,
    highlights: '含 B0002 奇虾、B0010 邓氏鱼、B0014 异齿龙、B0029 霸王龙、B0077 大地懒（映射《VOL.22》马平瓜里原型）',
    crossVolumeTag: '联动 VOL.22 亚马逊生态',
    docLabel: 'VOL.22 亚马逊',
    docPath: '/vble/docs/22_AMAZON_ECOLOGY'
  },
  {
    chapter: '02',
    title: '今天仍存在的猛兽、巨兽与深海动物',
    range: 'B0083 ~ B0112',
    count: 30,
    highlights: '含 B0085 美洲豹、B0100 绿森蚺、B0102 电鳗；严格区分现实动物习性与影视夸张误区',
    crossVolumeTag: `联动 VOL.22 ${vol22AmazonCreatures.length}生物参数表`,
    docLabel: 'VOL.22 亚马逊',
    docPath: '/vble/docs/22_AMAZON_ECOLOGY'
  },
  {
    chapter: '03',
    title: '中国上古神话：蚩尤、刑天与创世诸神',
    range: 'B0113 ~ B0139',
    count: 27,
    highlights: '含 B0113 蚩尤、B0116 刑天、B0117 共工、B0119 相柳；区分古籍传说、先祖信仰与游戏战神原型',
    crossVolumeTag: '联动 VOL.27 东方上古篇',
    docLabel: 'VOL.27 全景大典',
    docPath: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC'
  },
  {
    chapter: '04',
    title: '山海经异兽、四凶与传统神兽',
    range: 'B0140 ~ B0184',
    count: 45,
    highlights: '四凶（饕餮、穷奇、梼杌、混沌）与祥瑞神兽并列；神兽/瑞兽不等于天生邪恶反派',
    crossVolumeTag: '联动 VOL.27 山海异兽篇',
    docLabel: 'VOL.27 全景大典',
    docPath: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC'
  },
  {
    chapter: '05',
    title: '中国古典神魔文学：西游记与封神演义',
    range: 'B0185 ~ B0241',
    count: 57,
    highlights: '区分《西游记》（5.1）与《封神演义》（5.2）文学角色谱系与民间宗教神祇',
    crossVolumeTag: '联动 VOL.27 古典神魔篇',
    docLabel: 'VOL.27 全景大典',
    docPath: '/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC'
  },
  {
    chapter: '06',
    title: '中国地狱、冥府、鬼神与僵尸传说',
    range: 'B0242 ~ B0272',
    count: 31,
    highlights: '十殿阎王、黑白无常、钟馗及僵尸/死灵分类；联动《VOL.19 骷髅与死神》《VOL.21 公墓六层地宫》',
    crossVolumeTag: '联动 VOL.19 / VOL.21',
    docLabel: 'VOL.19 冥界骨王',
    docPath: '/vble/docs/19_SKELETON_REAPER_MYTH'
  },
  {
    chapter: '07',
    title: '世界神话：希腊、北欧、埃及、两河、印度、日本等',
    range: 'B0273 ~ B0361',
    count: 89,
    highlights: '覆盖泰坦、芬里尔、耶梦加得、阿佩普、提亚马特、八岐大蛇等跨文化神话原型',
    crossVolumeTag: '联动 VOL.09 次元虚空城',
    docLabel: 'VOL.09 虚空天体',
    docPath: '/vble/docs/09_VOID_CASTLE'
  },
  {
    chapter: '08',
    title: '世界地狱、冥界、恶魔与历史恶魔学',
    range: 'B0362 ~ B0409',
    count: 48,
    highlights: '区分宗教典籍、神话冥神（如哈迪斯）与近世欧洲恶魔学（所罗门七十二柱魔神等）',
    crossVolumeTag: '联动 VOL.19 死神与深渊',
    docLabel: 'VOL.19 冥界骨王',
    docPath: '/vble/docs/19_SKELETON_REAPER_MYTH'
  },
  {
    chapter: '09',
    title: '中国历史、世界历史与传奇人物原型',
    range: 'B0410 ~ B0435',
    count: 26,
    highlights: '含秦始皇、项羽、吕布、亚历山大、织田信长等；严格标明“历史人物原型而非真实怪物”',
    crossVolumeTag: '联动 VOL.13 勇者圣所',
    docLabel: 'VOL.13 勇者圣所',
    docPath: '/vble/docs/13_HERO_SANCTUARY'
  },
  {
    chapter: '10',
    title: '月球专章：神话月宫、FF4与月之归还',
    range: 'B0436 ~ B0474',
    count: 39,
    highlights: '区分神话月宫、FF4 月球（泽罗姆斯）、《月之归还》真月（造物主 / Maenad）与现实月球',
    crossVolumeTag: '联动 VOL.10 地月五行矩阵',
    docLabel: 'VOL.10 元素与双月',
    docPath: '/vble/docs/10_CRYSTALS_ELEMENTS'
  },
  {
    chapter: '11',
    title: '最终幻想：经典Boss、怪物与召唤兽',
    range: 'B0475 ~ B0521',
    count: 47,
    highlights: `联动《VOL.03 首领战术》已收录 ${bossTacticsList.length} 条首领战术档案及经典幻兽`,
    crossVolumeTag: `联动 VOL.03 ${bossTacticsList.length}首领参数表`,
    docLabel: 'VOL.03 首领战术',
    docPath: '/vble/docs/03_BOSS_TACTICS'
  },
  {
    chapter: '12',
    title: '其他游戏：怪物猎人、魂系、地狱与沙盒',
    range: 'B0522 ~ B0569',
    count: 48,
    highlights: '涵盖古龙种、魂系薪王/外神、迪亚波罗、巫妖王、泰拉瑞亚月球领主等游戏史经典强敌',
    crossVolumeTag: '联动 VOL.17 跨界生态',
    docLabel: 'VOL.17 跨界生态',
    docPath: '/vble/docs/17_CROSS_WORLD_BOSSES'
  },
  {
    chapter: '13',
    title: '动漫：尾兽、鬼、咒灵、使徒与宇宙强敌',
    range: 'B0570 ~ B0614',
    count: 45,
    highlights: '涵盖龙珠、火影尾兽/大筒木、一拳超人、鬼灭、咒术、死神、EVA 使徒、美少女战士反派谱系',
    crossVolumeTag: '联动 VOL.18 多阶段连携',
    docLabel: 'VOL.18 多阶段技',
    docPath: '/vble/docs/18_MULTI_PHASE_BOSS_SKILLS'
  },
  {
    chapter: '14',
    title: '宇宙、电影、特摄与恐怖奇幻文学',
    range: 'B0615 ~ B0650',
    count: 36,
    highlights: '涵盖克苏鲁神话外神/旧日支配者、哥斯拉与特摄怪兽、异形/铁血战士、行星吞噬者、索伦等',
    crossVolumeTag: '联动 VOL.23 陨星古神遗迹',
    docLabel: 'VOL.23 陨星之礁',
    docPath: '/vble/docs/23_RUIN_METEOR_REEF'
  }
]

const filteredBestiaryChapters = computed(() => {
  if (!bestiaryChapterFilter.value.trim()) return bestiary14Chapters
  const q = bestiaryChapterFilter.value.trim().toLowerCase()
  return bestiary14Chapters.filter(c =>
    c.chapter.includes(q) ||
    c.title.toLowerCase().includes(q) ||
    c.range.toLowerCase().includes(q) ||
    c.highlights.toLowerCase().includes(q) ||
    c.crossVolumeTag.toLowerCase().includes(q)
  )
})

const ara22Base = ref(1000)
const ara22Msg = ref('')
function ara22Hit(breath: boolean) {
  const cut = breath ? 0 : 50
  const result = ara22Base.value * (1 - cut / 100)
  ara22Msg.value = (breath ? '浮水换气期间' : '常态') + '物理攻击：物理减伤 ' + cut + '%，' + ara22Base.value + ' × (1 − ' + (cut / 100) + ') = ' + result
}
const frog22Stacks = ref(0)
const frog22Hp = ref(100)
const frog22Msg = ref('')
function frog22Hit(kind: string) {
  if (kind !== 'melee') { frog22Msg.value = '非接触攻击：不触发接触中毒，仍为 ' + frog22Stacks.value + ' 层'; return }
  if (frog22Stacks.value >= 3) { frog22Msg.value = '近战接触：已是最高 3 层，不再叠加'; return }
  frog22Stacks.value += 1
  frog22Msg.value = '近战接触：叠加 1 层神经剧毒，当前 ' + frog22Stacks.value + ' 层'
}
function frog22Turn() {
  if (frog22Stacks.value === 0) { frog22Msg.value = '经过 1 回合：没有神经剧毒，不扣 HP'; return }
  const loss = frog22Stacks.value * 8
  frog22Hp.value = Math.max(0, frog22Hp.value - loss)
  frog22Msg.value = '经过 1 回合：' + frog22Stacks.value + ' 层 × 8% = 扣除 ' + loss + '% HP，攻击者 HP ' + frog22Hp.value + '%'
}
function frog22Reset() { frog22Stacks.value = 0; frog22Hp.value = 100; frog22Msg.value = '' }
// VOL.22 §7-§8 亚马逊雨林十大生境生物 (AMZ-01~10) 参数表、科学辟谣与库鲁皮拉状态机工坊 (v2.2.370)
const scrollToVol22AmazonStudio = () => {
  document.getElementById('vol22-amazon-ecology-studio')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const vol22StudioTab = ref<'creatures' | 'mechanics'>('creatures')

const simEcoDamage = ref(35)
const simArapaimaTurn = ref(3)
const simFrogAttackType = ref<'melee' | 'ranged' | 'magic'>('melee')

const simCurupiraState = computed(() => {
  if (simEcoDamage.value >= 100) {
    return {
      badge: 'Curupira_Punish -> Lost_In_Forest (敌对惩戒)',
      stateName: '【自然惩戒态 (Eco_Damage >= 100)】',
      effectDesc: '贪婪采伐突破阈值！库鲁皮拉现身施加【反向脚印迷踪】（十字键反转 15s）并召唤【林间兽潮】；需承受惩戒或缴纳生态赎罪贡品重置 Eco_Damage = 0。'
    }
  }
  if (simEcoDamage.value >= 50) {
    return {
      badge: 'Warning (林间异响警告 50~99)',
      stateName: '【森林戒律警告态 (50 <= Eco_Damage < 100)】',
      effectDesc: '远方传来库鲁皮拉敲击树干的警示声！停止滥砍滥伐或进行植树献祭即可回落至 Harmony 和谐态。AMZ-AC-04：Eco_Damage < 100 时库鲁皮拉保持非敌对状态，不可被恶意锁血击杀。'
    }
  }
  return {
    badge: 'Harmony (中立赐福 0~49)',
    stateName: '【自然和谐态 (Eco_Damage < 50)】',
    effectDesc: '库鲁皮拉保持非敌对中立观察（不可被恶意锁血攻击），并在迷雾雨林岔路口为守序队伍提供指路赐福。'
  }
})

</script>

<style scoped>
/* 原生按钮随键盘焦点在局部滚动区显现，长标签不再撑出整页。 */
.monsters-category-tabs {
  overflow-x: auto;
  scroll-padding-inline: 3px;
}

.monsters-category-tabs :deep(.n-tabs-rail) {
  min-width: max-content;
}

.monsters-pagination-control {
  min-width: 28px;
  min-height: 28px;
  padding: 0;
  border: 0;
  background: transparent;
  color: inherit;
  font: inherit;
  cursor: pointer;
}

.monsters-pagination-control:focus-visible {
  outline: 2px solid #fbbf24;
  outline-offset: 4px;
}

.monsters-pagination-control:disabled {
  cursor: not-allowed;
}

/* 640–860px：完整分页器（前缀统计 + 页码 + 每页条数 + 跳页）总宽超出内容区，
   640px 时前缀与跳页输入框被挤出视口两侧，768px 时前缀「共 148 种魔物」被挤出左侧；允许分页器换行并居中 */
@media (min-width: 640px) and (max-width: 860px) {
  .monsters-page .n-pagination {
    flex-wrap: wrap;
    justify-content: center;
    column-gap: 4px;
    row-gap: 6px;
    max-width: 100%;
  }

  :deep(.n-pagination > .n-pagination-prefix) {
    flex: 1 0 100%;
    justify-content: center;
    margin: 0;
    text-align: center;
  }

  :deep(.n-pagination > .n-pagination-item),
  :deep(.n-pagination > .n-select),
  :deep(.n-pagination > .n-pagination-quick-jumper) {
    margin-left: 0;
  }
}
/* 移动端：多列表格保持列宽并在容器内横向滚动，避免列被挤窄 */
@media (max-width: 767px) {
  .overflow-x-auto > table:has(tr > :nth-child(3)),
  .overflow-x-auto table:has(tr > :nth-child(3)) {
    min-width: max(100%, 720px);
  }
}

/* 移动端：源码页签条与「复制源码」按钮在卡片内换行/横向滚动，避免被 overflow-hidden 卡片裁掉 */
@media (max-width: 640px) {
  .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .src-tabs-row > .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .src-tabs-row > .n-button {
    flex-shrink: 0;
  }
  .studio-action-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .n-radio-group.src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
  }
  .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}

/* 平板/窄桌面（sm 横排起，含 768/1024px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
@media (min-width: 640px) and (max-width: 1279px) {
  .studio-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .studio-src-head > .studio-src-tabs {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .studio-src-head .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .studio-src-head .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .studio-src-head .studio-src-tabs > .n-button {
    flex-shrink: 0;
  }
}

/* 移动端（≤640px）：顶部英文长标签允许在容器内换行，避免 390px 下超出视口右侧 */
@media (max-width: 640px) {
  .hero-version-tag {
    max-width: 100%;
    height: auto;
    min-height: 22px;
    padding-top: 3px;
    padding-bottom: 3px;
    white-space: normal;
  }
  .hero-version-tag :deep(.n-tag__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    line-height: 1.35;
  }
}

/* 平板/窄桌面（≤1279px）：掉落模拟区「进行 1 次盗贼偷盗 / 模拟 10 连战刷落」等双按钮行在窄列中允许换行，避免右侧按钮被裁切 */
@media (max-width: 1279px) {
  .studio-action-row {
    flex-wrap: wrap;
    flex-shrink: 1;
    max-width: 100%;
    min-width: 0;
  }
}

/* 亮色模式：补齐掉落模拟双按钮、受测魔物标本筹码与生态演化环境卡片的对比度 */
@media (prefers-color-scheme: light) {
  .loot-sim-actions :deep(.n-button--success-type) {
    background-color: #ecfdf5 !important;
    color: #047857 !important;
    border: 1px solid #6ee7b7 !important;
  }
  .loot-sim-actions :deep(.n-button--success-type:hover) {
    background-color: #d1fae5 !important;
    color: #065f46 !important;
  }
  .loot-sim-actions :deep(.n-button--warning-type) {
    background-color: #fffbeb !important;
    color: #b45309 !important;
    border: 1px solid #fcd34d !important;
  }
  .loot-sim-actions :deep(.n-button--warning-type:hover) {
    background-color: #fef3c7 !important;
    color: #92400e !important;
  }
  .ai-proto-chip {
    background-color: #f8fafc !important;
    border-color: #cbd5e1 !important;
    color: #1e293b !important;
  }
  .ai-proto-chip:hover {
    background-color: #f1f5f9 !important;
    border-color: #94a3b8 !important;
  }
  .ai-proto-chip--active {
    background-color: #f3e8ff !important;
    border-color: #9333ea !important;
    color: #581c87 !important;
    box-shadow: 0 2px 10px rgba(147, 51, 234, 0.16) !important;
  }
  .ecology-biome-card {
    background-color: #ffffff !important;
    border-color: #cbd5e1 !important;
    color: #0f172a !important;
  }
  .ecology-biome-card:hover {
    border-color: #94a3b8 !important;
  }
  .ecology-biome-card--active {
    background-color: #ecfdf5 !important;
    border-color: #10b981 !important;
    box-shadow: 0 4px 14px rgba(16, 185, 129, 0.18) !important;
  }
}

/* 亮色模式：生态演化环境卡片右上角 4 个气候小标签（success/error/info/warning）原为 Naive 浅色主题默认配色，
   文字与标签底色对比度仅约 1.97–4.42；改为深色文字 + 浅底 + 加深边框，文字/背景与边框对比度均 >= 4.8:1。暗色模式不变。 */
@media (prefers-color-scheme: light) {
  .ecology-biome-card .ecology-climate-tag--success {
    --n-text-color: #065f46 !important;
    --n-color: #ecfdf5 !important;
    --n-border: 1px solid #047857 !important;
  }
  .ecology-biome-card .ecology-climate-tag--error {
    --n-text-color: #9f1239 !important;
    --n-color: #fff1f2 !important;
    --n-border: 1px solid #be123c !important;
  }
  .ecology-biome-card .ecology-climate-tag--info {
    --n-text-color: #1e40af !important;
    --n-color: #eff6ff !important;
    --n-border: 1px solid #1d4ed8 !important;
  }
  .ecology-biome-card .ecology-climate-tag--warning {
    --n-text-color: #92400e !important;
    --n-color: #fffbeb !important;
    --n-border: 1px solid #92400e !important;
  }
  .ecology-biome-card .ecology-climate-tag {
    font-weight: 600;
  }
}

/* 390px 等窄屏：生态模拟引擎源码展台的脚本路径与右侧「Godot 4.6 LTS Ecology Core」徽标同一行，路径被挤成多行；
   底层脚本契约矩阵「GODOT 4.6 LTS ARCHITECTURE SPEC」与「纯粹 RefCounted 离线解算」徽标、掉落引擎「GODOT 4.6 LTS BESTIARY & DROP ENGINE」与路径徽标同理。
   窄屏改为上下排列，标题占满整行，徽标保持单行 */
@media (max-width: 639px) {
  .bestiary-eco-src-head {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
  }
  .bestiary-eco-src-head > div:first-child {
    max-width: 100%;
    flex-wrap: wrap;
  }
  .bestiary-eco-src-head > div:first-child > span:last-child {
    overflow-wrap: anywhere;
    min-width: 0;
  }
  .bestiary-eco-src-head > .n-tag {
    flex-shrink: 0;
    max-width: 100%;
  }
  .bestiary-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .bestiary-src-title > span {
    max-width: 100%;
  }
  .bestiary-src-title > span:last-child {
    white-space: nowrap;
  }
  .bestiary-drop-src-head > .src-tabs-row {
    max-width: 100%;
    min-width: 0;
  }
}

/* 390px 等窄屏残留：生态模拟引擎源码展台的图标与脚本路径为可换行 flex，路径的基准宽度超过容器时图标被挤到单独一行，整体变成 3 行；
   改为图标与路径不换行，图标固定在路径首行左侧，路径最多折为 2 行。
   掉落引擎路径徽标 res://scripts/combat/monsters/ 在 390px 下外层允许收缩，补上 nowrap 与不收缩，保证单行完整显示且不溢出 */
@media (max-width: 639px) {
  .bestiary-eco-src-head > div:first-child {
    flex-wrap: nowrap;
    align-items: flex-start;
  }
  .bestiary-eco-src-head > div:first-child > span:first-child {
    flex-shrink: 0;
  }
  .bestiary-eco-src-head > div:first-child > span:last-child {
    flex: 1 1 auto;
    min-width: 0;
    overflow-wrap: anywhere;
  }
  .bestiary-src-title > .n-tag {
    flex-shrink: 0;
    white-space: nowrap;
    max-width: 100%;
  }
  .bestiary-src-title > .n-tag :deep(.n-tag__content) {
    white-space: nowrap;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.monsters-page .keyboard-select-card:focus-visible,
.monsters-page a[href]:focus-visible,
.monsters-page button:focus-visible,
.monsters-page select:focus-visible,
.monsters-page input:focus-visible,
.monsters-page textarea:focus-visible,
.monsters-page pre:focus-visible,
.monsters-page summary:focus-visible,
.monsters-page .overflow-x-auto:focus-visible,
.monsters-page :deep(.n-button:focus-visible),
.monsters-page :deep(.n-switch[role="switch"]:focus-visible),
.monsters-page :deep(.n-slider-handle:focus-visible),
.monsters-page :deep(.n-base-selection-label:focus-visible),
.monsters-page :deep(.n-tabs-tab:focus-visible),
.monsters-page :deep(.n-radio-button:has(:focus-visible)) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .monsters-page .keyboard-select-card:focus-visible,
  .monsters-page a[href]:focus-visible,
  .monsters-page button:focus-visible,
  .monsters-page select:focus-visible,
  .monsters-page input:focus-visible,
  .monsters-page textarea:focus-visible,
  .monsters-page pre:focus-visible,
  .monsters-page summary:focus-visible,
  .monsters-page .overflow-x-auto:focus-visible,
  .monsters-page :deep(.n-button:focus-visible),
  .monsters-page :deep(.n-switch[role="switch"]:focus-visible),
  .monsters-page :deep(.n-slider-handle:focus-visible),
  .monsters-page :deep(.n-base-selection-label:focus-visible),
  .monsters-page :deep(.n-tabs-tab:focus-visible),
  .monsters-page :deep(.n-radio-button:has(:focus-visible)) {
    outline-color: #1d4ed8;
  }
}

.monsters-page,
.monsters-page pre {
  max-width: 100%;
  box-sizing: border-box;
}
.monsters-page h1,
.monsters-page h2,
.monsters-page h3 {
  overflow-wrap: anywhere;
}

.audit-wrap-row {
  flex-wrap: wrap;
  gap: 0.5rem;
  min-width: 0;
  max-width: 100%;
}

@media (max-width: 639px) {
  .audit-wrap-row :deep(.n-button) {
    max-width: 100%;
    height: auto;
    white-space: normal;
    padding-block: 0.2rem;
  }
  .audit-wrap-row :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: left;
  }
}

@media (prefers-reduced-motion: reduce) {
  .monsters-page .keyboard-select-card {
    transition: none;
    transform: none;
  }
}

.monster-detail-trigger {
  padding: 0;
  border: 0;
  background: transparent;
  font-size: 1rem;
  line-height: 1.5;
  text-align: left;
  text-decoration: underline;
  text-decoration-color: transparent;
  text-underline-offset: 3px;
  cursor: pointer;
  overflow-wrap: anywhere;
}
.monster-detail-trigger:hover,
.monster-detail-trigger:focus-visible {
  text-decoration-color: currentColor;
}
.monster-card-drops {
  overflow-wrap: anywhere;
}
.monsters-filter-grid > div {
  min-width: 0;
}

/* 详情弹窗限制在视口内，正文独立滚动 */
.monster-detail-modal {
  margin: 12px auto;
  align-self: center;
  flex-shrink: 0;
  width: calc(100% - 24px);
  max-height: calc(100vh - 24px);
  max-height: calc(100dvh - 24px);
  display: flex;
  flex-direction: column;
  box-sizing: border-box;
  overflow: hidden;
}
.monster-detail-modal :deep(.n-card-content),
.monster-detail-modal :deep(.n-card__content) {
  min-height: 0;
  overflow-y: auto;
  overscroll-behavior: contain;
}
.monster-detail-modal :deep(.n-card-header__main) {
  overflow-wrap: anywhere;
}
.monster-detail-modal :deep(:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}



@media (prefers-color-scheme: light) {
  .monster-detail-modal :deep(:focus-visible) {
    outline-color: #1d4ed8;
  }
  .monsters-page .monster-notice-detail {
    color: #92400e !important;
    -webkit-text-fill-color: #92400e !important;
  }
}


/* 启用中的源码页签使用更深底色，保证白色文字对比度 */
.monsters-page .studio-src-tabs button.bg-emerald-600[aria-pressed="true"] {
  background-color: #047857 !important;
  color: #ffffff !important;
  -webkit-text-fill-color: #ffffff !important;
}


/* 统一键盘焦点环 */
.monsters-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
.monsters-page :deep(.n-button:focus-visible) {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}
.monsters-page :is(pre, [class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"])[tabindex="0"]:focus-visible {
  outline-offset: -3px;
}
@media (prefers-color-scheme: light) {
  .monsters-page :is(a, button, [role="button"], [role="tab"], input, select, textarea, summary, [tabindex="0"]):focus-visible,
  .monsters-page :deep(.n-button:focus-visible) {
    outline-color: #1d4ed8;
  }
  .monsters-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .monsters-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

/* 窄屏与平板：允许长文本折行、网格与弹性子项收缩，滚动限制在局部容器内 */
@media (max-width: 1279px) {
  .monsters-page :is(.grid, .flex) > :is(div, section, article, nav, p) {
    min-width: 0;
    max-width: 100%;
  }
  .monsters-page :is(h1, h2, h3, h4, p, td, th) {
    overflow-wrap: anywhere;
  }
  .monsters-page :deep(.n-card) {
    min-width: 0;
  }
  .monsters-page :deep(.n-card-header__main),
  .monsters-page :deep(.n-card-content) {
    min-width: 0;
    overflow-wrap: anywhere;
  }
  .monsters-page :deep(.n-tag) {
    max-width: 100%;
    height: auto;
    min-height: 20px;
    padding-top: 2px;
    padding-bottom: 2px;
    white-space: normal;
  }
  .monsters-page :deep(.n-tag.n-tag--round) {
    border-radius: 12px;
  }
  .monsters-page :deep(.n-tag .n-tag__content) {
    min-width: 0;
    white-space: normal;
    overflow-wrap: anywhere;
    text-overflow: clip;
    overflow: visible;
    line-height: 1.35;
  }
  .monsters-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 22px;
  }
  .monsters-page :deep(.n-button .n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: center;
  }
  .monsters-page :is([class~="overflow-x-auto"], [class~="overflow-y-auto"], [class~="overflow-auto"], pre) {
    max-width: 100%;
    box-sizing: border-box;
    -webkit-overflow-scrolling: touch;
  }
  .monsters-page :is(input, select, textarea) {
    max-width: 100%;
    box-sizing: border-box;
  }
}
@media (prefers-reduced-motion: reduce) {
  .monsters-page,
  .monsters-page *,
  .monsters-page *::before,
  .monsters-page *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

@media (max-width: 639px) {
  .monsters-page .monsters-card-stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}
@media (min-width: 641px) and (max-width: 1279px) {
  .bestiary-drop-src-head > .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .bestiary-drop-src-head .src-tabs-strip {
    display: inline-flex;
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
  }
}
.monster-detail-modal :deep(.n-card-header__main) {
  min-width: 0;
}
.monster-detail-modal :deep(.n-tag) {
  max-width: 100%;
  height: auto;
  min-height: 20px;
  white-space: normal;
}
.monster-detail-modal :deep(.n-tag .n-tag__content) {
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}
.monster-detail-modal :deep(.n-card-content) {
  overflow-wrap: anywhere;
}
@media (prefers-color-scheme: light) {
  .monster-detail-modal .n-card-content,
  .monster-detail-modal :deep(.n-card-content) {
    border-color: #cbd5e1;
  }
  .monster-detail-modal :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .monster-detail-modal :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover .n-button__content) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}
@media (prefers-reduced-motion: reduce) {
  .monster-detail-modal *,
  .monster-detail-modal *::before,
  .monster-detail-modal *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}

@media (min-width: 640px) and (max-width: 1023px) {
  .monsters-page :deep(.n-pagination) {
    flex-wrap: wrap;
    justify-content: center;
    column-gap: 4px;
    row-gap: 6px;
    max-width: 100%;
  }
  .monsters-page :deep(.n-pagination > *) {
    margin-left: 0;
    max-width: 100%;
  }
  .monsters-page :deep(.n-pagination > .n-pagination-prefix) {
    flex: 1 0 100%;
    justify-content: center;
    text-align: center;
  }
}

@media (prefers-color-scheme: light) {
  .monsters-page [class~="hover:text-gray-200"]:hover {
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
  }
}

@media (prefers-color-scheme: light) {
  .monsters-page :deep(.n-pagination-item--clickable:hover) .monsters-pagination-control:not([aria-current="page"]),
  .monsters-page .monsters-pagination-control:not([aria-current="page"]):hover {
    color: #1e3a8a;
    -webkit-text-fill-color: #1e3a8a;
  }
}
@media (prefers-color-scheme: light) {
  .monsters-pagination-control:focus-visible {
    outline-color: #1d4ed8;
  }
}

/* 暗色模式：半透明辅助文字提高可读性；不使用 !important 以保留亮色主题与既有专用样式 */
@media (prefers-color-scheme: dark) {
  .monsters-page [class~="text-amber-200/90"],
  .monster-detail-modal [class~="text-amber-200/90"],
  .monsters-page [class~="text-amber-400/80"],
  .monster-detail-modal [class~="text-amber-400/80"] {
    color: #fde68a;
  }
  .monsters-page [class~="text-cyan-200/90"],
  .monster-detail-modal [class~="text-cyan-200/90"],
  .monsters-page [class~="text-cyan-400/80"],
  .monster-detail-modal [class~="text-cyan-400/80"] {
    color: #a5f3fc;
  }
  .monsters-page [class~="text-emerald-200/80"],
  .monster-detail-modal [class~="text-emerald-200/80"] {
    color: #a7f3d0;
  }
  .monsters-page [class~="text-purple-300/80"],
  .monster-detail-modal [class~="text-purple-300/80"],
  .monsters-page [class~="text-purple-400/80"],
  .monster-detail-modal [class~="text-purple-400/80"] {
    color: #e9d5ff;
  }
}

</style>

<!-- 弹窗通过 Teleport 挂载到 body，仅调整这两个详情弹窗的遮罩 -->
<style>
.n-modal-container:has(.monster-detail-modal) > .n-modal-mask {
  position: fixed;
  inset: 0;
  background-color: rgba(0, 0, 0, 0.72);
}
.n-modal-container:has(.monster-detail-modal) > .n-modal-body-wrapper {
  position: fixed;
  inset: 0;
  overflow: auto;
}
.n-modal-container:has(.monster-detail-modal) .n-modal-scroll-content {
  box-sizing: border-box;
  width: 100%;
  min-height: 100%;
  display: flex;
  justify-content: center;
}
.n-modal-container:has(.monster-detail-modal) .monster-detail-modal > .n-card-header {
  flex-shrink: 0;
}
</style>
