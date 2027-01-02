<template>
  <div class="items-page p-4 max-w-7xl mx-auto space-y-6">
    <!-- 头部横幅 -->
    <div class="text-center">
      <div class="flex items-center justify-center gap-2 mb-2 flex-wrap">
        <n-tag type="info" size="small" round class="hero-version-tag shadow-sm">VBLE Item Codex, Alchemy Synthesis & Adaptive Inventory Studio v2.2.346</n-tag>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-teal-500/20 text-teal-300 border border-teal-500/40 hover:bg-teal-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToAdaptiveInventoryStudio"
        >
          🎒 背包自适应整理工坊直达
        </button>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 hover:bg-emerald-500/30 transition-all cursor-pointer shadow-sm"
          @click="scrollToAlchemicalBrewingStudio"
        >
          🧪 太古炼金与圣药工坊直达
        </button>
        <button
          type="button"
          class="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/40 hover:bg-amber-500/30 transition-all cursor-pointer shadow-sm"
          @click="activeTab = 'reforge'"
        >
          🔮 太古重铸与黑市工坊直达
        </button>
      </div>
      <h1 class="text-2xl sm:text-3xl font-extrabold text-glow-cyan mb-2">全域道具、防具与魔法图鉴</h1>
      <p class="text-gray-400 max-w-3xl mx-auto text-xs sm:text-sm">
        系统归纳探险补给、稀有防具头盔、白魔法、黑魔法、时空魔法与青魔法全谱系；集成太古神兵残简重铸、遗迹远古炼金合成与时空黑市汇率对冲工坊
      </p>
      <!-- 键盘交互功能说明（按Godot实现报告）-->
      <div class="mt-3 p-3 rounded-lg bg-slate-900/60 border border-slate-700/50 text-xs text-gray-300 max-w-4xl mx-auto">
        <div class="font-bold text-emerald-300 mb-2 flex items-center gap-1.5">
          <span>⌨️</span> Godot功能更新（据开发通知）
        </div>
        <div class="space-y-1.5 leading-relaxed">
          <router-link
            v-for="notice in itemsGodotNotices"
            :key="notice.id"
            :to="'/vble/godot-notices/' + notice.id"
            class="godot-notice-link block rounded-md px-1 py-0.5 -mx-1 transition-colors hover:bg-slate-800/60 focus:outline-none focus-visible:ring-2 focus-visible:ring-emerald-400/80"
          >
            • <strong :class="notice.titleClass">{{ notice.title }}</strong>：{{ notice.summary }}
            <span class="text-emerald-400/80 text-[10px] ml-1">详情 →</span>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 顶部分类标签切换 (夜间高对比度) -->
    <div class="flex justify-center flex-wrap gap-2">
      <div role="group" aria-label="图鉴分类" class="inline-flex p-1 rounded-xl bg-slate-900 border border-slate-800 gap-1 flex-wrap justify-center">
        <button
          v-for="tab in tabOptions"
          :key="tab.id"
          type="button"
          :aria-pressed="activeTab === tab.id"
          class="px-3.5 py-1.5 rounded-lg text-xs sm:text-sm font-semibold transition-all cursor-pointer border select-none flex items-center gap-1.5"
          :class="activeTab === tab.id
            ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold shadow-md shadow-cyan-500/20'
            : 'bg-transparent text-gray-300 border-transparent hover:(text-white bg-slate-800)'"
          @click="activeTab = tab.id"
        >
          <span>{{ tab.icon }}</span>
          <span>{{ tab.name }}</span>
          <span class="text-[10px] font-mono px-1.5 py-0.2 rounded-full" :class="activeTab === tab.id ? 'bg-cyan-900/40 text-slate-950 font-bold' : 'bg-slate-800 text-cyan-300'">
            {{ tab.count }}
          </span>
        </button>
      </div>
    </div>

    <!-- 专区 1: 交互式背包与页内显式目标切换工作台 (对齐 Godot 4.3 D09 item_page_target_switch 规范) -->
    <n-card
      v-if="activeTab === 'items'"
      class="target-switch-card border border-cyan-500/40 bg-gradient-to-r from-slate-950 via-[#12162a] to-slate-950 rounded-xl shadow-xl"
      title="🧪 随身背包道具使用与显式目标切换模拟器 (In-Place Target Switch Studio)"
    >
      <template #header-extra>
        <n-tag size="tiny" type="info" round>Godot D09 真实交互机制</n-tag>
      </template>
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-5">
        <!-- 步骤 1: 选定道具 -->
        <div class="p-3.5 bg-slate-900/80 rounded-xl border border-slate-800 space-y-3">
          <div class="text-xs font-bold text-amber-300 flex items-center justify-between">
            <span>1️⃣ 选择可用消耗品</span>
            <span class="text-[10px] text-gray-400">背包持有量</span>
          </div>
          <div class="space-y-1.5">
            <button :aria-pressed="selectedSimItem.id === item.id"
              v-for="item in inventorySimList"
              :key="item.id"
              type="button"
              class="w-full text-left p-2 rounded-lg border text-xs transition-all flex items-center justify-between cursor-pointer"
              :class="selectedSimItem.id === item.id ? 'bg-cyan-950/70 border-cyan-400 text-white shadow' : 'bg-slate-950/60 border-slate-800 text-gray-300 hover:border-slate-700'"
              @click="selectedSimItem = item"
            >
              <div>
                <span class="font-bold text-cyan-300">{{ item.name }}</span>
                <span class="text-[10px] text-gray-400 ml-1.5">({{ item.effect }})</span>
              </div>
              <n-tag size="tiny" :type="item.count > 0 ? 'success' : 'error'">×{{ item.count }}</n-tag>
            </button>
          </div>
        </div>

        <!-- 步骤 2: 目标同伴选择与状态监视 -->
        <div class="p-3.5 bg-slate-900/80 rounded-xl border border-slate-800 space-y-3">
          <div class="text-xs font-bold text-cyan-300 flex items-center justify-between">
            <span>2️⃣ 显式目标切换 (Party Member)</span>
            <span class="text-[10px] text-cyan-400">支持单体/全队</span>
          </div>
          <div class="space-y-2">
            <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedTargetMember = char" @keydown.space.self.prevent="selectedTargetMember = char" :aria-pressed="selectedTargetMember.id === char.id"
              v-for="char in partyMembers"
              :key="char.id"
              class="keyboard-select-card p-2.5 rounded-lg border text-xs transition-all cursor-pointer"
              :class="selectedTargetMember.id === char.id ? 'bg-indigo-950/70 border-indigo-400 text-white ring-1 ring-indigo-500' : 'bg-slate-950/60 border-slate-800 text-gray-300 hover:border-slate-700'"
              @click="selectedTargetMember = char"
            >
              <div class="flex items-center justify-between mb-1">
                <span class="font-bold text-gray-100">{{ char.name }}</span>
                <span class="text-[10px] text-gray-400">Lv. {{ char.level }} · {{ char.job }}</span>
              </div>
              <div class="grid grid-cols-2 gap-2 text-[10px] font-mono">
                <div>
                  <span class="text-gray-400">HP: </span>
                  <span :class="char.currentHp < char.maxHp * 0.3 ? 'text-red-400 font-bold' : 'text-emerald-400'">
                    {{ char.currentHp }} / {{ char.maxHp }}
                  </span>
                </div>
                <div>
                  <span class="text-gray-400">MP: </span>
                  <span class="text-cyan-400">{{ char.currentMp }} / {{ char.maxMp }}</span>
                </div>
              </div>
              <div v-if="char.status !== '正常'" class="mt-1 text-[10px] text-amber-400 flex items-center gap-1">
                <span>⚠️ 负面异常:</span>
                <span class="px-1 py-0.2 rounded bg-amber-950 border border-amber-800">{{ char.status }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 步骤 3: 触发执行与收据反馈 -->
        <div class="p-4 bg-slate-950 rounded-xl border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="text-xs font-bold text-emerald-400 flex items-center gap-1">
              <span>3️⃣ 动作触发与事务结算</span>
            </div>
            <div class="p-3 bg-slate-900/90 rounded border border-slate-800 text-xs space-y-1.5">
              <div class="text-gray-400">预选道具: <strong class="text-cyan-300">{{ selectedSimItem.name }}</strong></div>
              <div class="text-gray-400">目标同伴: <strong class="text-amber-300">{{ selectedSimItem.targetAll ? '全体队员' : selectedTargetMember.name }}</strong></div>
              <div class="text-gray-400">库存变化: <span class="text-rose-400">消耗 1 个</span> (当前剩余: {{ selectedSimItem.count }})</div>
            </div>

            <!-- 执行操作反馈提示 -->
            <div v-if="usageNotice" class="p-2.5 rounded bg-emerald-950/60 border border-emerald-500/50 text-emerald-300 text-xs text-center font-bold">
              {{ usageNotice }}
            </div>
          </div>

          <div class="space-y-2">
            <button
              type="button"
              class="w-full py-2.5 bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-black rounded-lg text-xs shadow-lg transition-all cursor-pointer disabled:opacity-50 disabled:cursor-not-allowed"
              :disabled="selectedSimItem.count <= 0"
              @click="applySimItemUse"
            >
              {{ selectedSimItem.count > 0 ? `🚀 确认使用【${selectedSimItem.name}】` : '❌ 道具库存已耗尽' }}
            </button>
            <button
              type="button"
              class="w-full py-1.5 bg-slate-800 hover:bg-slate-700 text-gray-300 text-[11px] rounded transition-all cursor-pointer"
              @click="resetPartyState"
            >
              🔄 重置模拟器状态与背包
            </button>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 专区 2: 飞空艇前置机动道具与传奇王冠四连环专区 (PRE_AIRSHIP_ITEMS.md & FF1 Crown Quests) -->
    <div v-if="activeTab === 'items'" class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <!-- 飞空艇前置机动道具 -->
      <n-card class="border border-sky-800/60 bg-[#12192c]/90 rounded-xl" title="🛸 飞空艇前置机动道具体系 (Pre-Airship Mobility)">
        <template #header-extra>
          <n-tag size="tiny" type="info">airship_obtained 动态守卫</n-tag>
        </template>
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            在获得飞空艇（<code>airship_obtained = true</code>）之前，世界探索广阔而步履艰难。游戏系统专门实装 3 款前置专属机动道具，在早期提供关键传送与移动辅助，获得飞空艇后自动进入失效保护：
          </p>
          <div class="space-y-2">
            <div class="p-2.5 bg-slate-900/90 rounded border border-slate-800 flex items-start justify-between">
              <div>
                <div class="font-bold text-sky-300">📜 回地图卷轴 (ID: 301)</div>
                <div class="text-[11px] text-gray-400">使用后立刻安全返回当前所在大陆的世界地图入口，免去深层折返跋涉。</div>
              </div>
              <n-tag size="tiny" type="info">300G</n-tag>
            </div>
            <div class="p-2.5 bg-slate-900/90 rounded border border-slate-800 flex items-start justify-between">
              <div>
                <div class="font-bold text-amber-300">🪶 传送羽毛 (ID: 302)</div>
                <div class="text-[11px] text-gray-400">弹出已访问地名录（<code>visited_locations</code>），确认后瞬间传送抵达指定城镇。</div>
              </div>
              <n-tag size="tiny" type="warning">800G</n-tag>
            </div>
            <div class="p-2.5 bg-slate-900/90 rounded border border-slate-800 flex items-start justify-between">
              <div>
                <div class="font-bold text-purple-300">✨ 职业卷轴 (ID: 303)</div>
                <div class="text-[11px] text-gray-400">战士激励战歌、法师菲拉烈焰、白魔全队祈祷等指定职业一次性探索技能卷轴。</div>
              </div>
              <n-tag size="tiny" type="error">限定职业</n-tag>
            </div>
          </div>
        </div>
      </n-card>

      <!-- 传奇王冠四连环关键道具 (SQ01~SQ07 & FF1 Crown Quest) -->
      <n-card class="border border-amber-800/60 bg-[#1e1712]/90 rounded-xl" title="👑 传奇王冠四连环剧情道具大典 (Items 111~114)">
        <template #header-extra>
          <n-tag size="tiny" type="warning">西方王阿斯托斯连锁</n-tag>
        </template>
        <div class="space-y-3 text-xs leading-relaxed">
          <p class="text-gray-300">
            源自经典始源 FF1 史诗委托链（<code>ff1_crown_quest.gd</code>），核心道具层层递进，贯穿沼泽洞窟、玛托雅洞窟与精灵城堡：
          </p>
          <div class="space-y-2">
            <div class="p-2 bg-slate-900/90 rounded border border-slate-800 flex items-center justify-between">
              <div>
                <span class="font-bold text-amber-400">👑 [111] 王冠 (Crown)</span>
                <span class="text-[10px] text-gray-400 ml-2">沼泽洞窟取得，西方王阿斯托斯的虚伪指引</span>
              </div>
              <n-tag size="tiny" type="warning">关键物品</n-tag>
            </div>
            <div class="p-2 bg-slate-900/90 rounded border border-slate-800 flex items-center justify-between">
              <div>
                <span class="font-bold text-cyan-400">🔮 [112] 水晶眼 (Crystal Eye)</span>
                <span class="text-[10px] text-gray-400 ml-2">击破黑暗骑士阿斯托斯夺回，交还盲女玛托雅</span>
              </div>
              <n-tag size="tiny" type="info">关键物品</n-tag>
            </div>
            <div class="p-2 bg-slate-900/90 rounded border border-slate-800 flex items-center justify-between">
              <div>
                <span class="font-bold text-emerald-400">🧪 [113] 提神药 (Jolt Tonic)</span>
                <span class="text-[10px] text-gray-400 ml-2">玛托雅重见光明后秘制，唤醒沉睡千年的精灵王子</span>
              </div>
              <n-tag size="tiny" type="success">关键物品</n-tag>
            </div>
            <div class="p-2 bg-slate-900/90 rounded border border-slate-800 flex items-center justify-between">
              <div>
                <span class="font-bold text-purple-400">🗝️ [114] 神秘钥匙 (Mystic Key)</span>
                <span class="text-[10px] text-gray-400 ml-2">精灵王国的报恩：开启全大陆封印密门与传说宝箱</span>
              </div>
              <n-tag size="tiny" type="error">全域解锁</n-tag>
            </div>
          </div>
        </div>
      </n-card>
    </div>

    <!-- 道具与消耗品卡片网格 -->
    <div v-if="activeTab === 'items'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <n-card
        v-for="item in paginatedList"
        :key="item.id"
        hoverable
        class="border border-slate-700/60 bg-[#121626]/90 rounded-xl"
      >
        <template #header>
          <div class="flex items-center justify-between">
            <span class="text-base font-bold text-cyan-300">{{ item.name }}</span>
            <n-tag size="tiny" :type="item.category === 'key' ? 'warning' : 'info'">{{ item.type }}</n-tag>
          </div>
        </template>
        <div class="space-y-2 text-xs">
          <p class="text-gray-300 leading-relaxed">{{ item.effect || item.desc }}</p>
          <div v-if="item.price" class="text-amber-400 font-mono">
            💰 市价: {{ item.price }} {{ item.price.includes('G') ? '' : 'Gil' }}
          </div>

          <!-- 目标对象与使用许可 (对齐 ItemUIUseSummary 与 ItemUITargetSwitch) -->
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] flex items-center justify-between">
            <span class="text-gray-400">🎯 使用对象：</span>
            <span class="text-cyan-300 font-medium">
              {{ item.category === 'key' ? '重要道具（剧情持有）' : item.name.includes('帐篷') || item.name.includes('小屋') ? '当前全队（限营地/大地图）' : item.name.includes('万灵') || item.name.includes('圣灵') ? '选定同伴（支持上一位/下一位循环）' : '单体同伴（支持快捷切换）' }}
            </span>
          </div>

          <!-- 原典考据 (对齐 Godot 4.3 encyclopedia_volume_data.gd _append_source_references) -->
          <div
            v-if="['104', '105', '106', '108', '109', '110', '111', '112', '113', '114'].includes(item.id)"
            class="p-2 bg-amber-950/30 border border-amber-500/40 rounded text-amber-200 space-y-0.5"
          >
            <div class="text-[10px] text-amber-400 font-bold flex items-center gap-1">
              <span>📜</span>
              <span>原典考据 (Source Identity):</span>
            </div>
            <div class="text-[10px] text-gray-300 leading-relaxed">
              作品：FF1 / 时空物语 · 版本：Pixel Remaster · 原典名称：{{ item.name.split(' ')[0] }}
            </div>
          </div>

          <div class="pt-2 mt-1 border-t border-slate-800/80 flex justify-end">
            <router-link custom :to="'/vble/items/' + item.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="info" class="vble-nav-link">
                独立档案 →
              </n-button>
            </router-link>
          </div>
        </div>
      </n-card>
    </div>

    <!-- 防具与头饰卡片网格 -->
    <div v-if="activeTab === 'armors'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <n-card
        v-for="armor in paginatedList"
        :key="armor.id"
        hoverable
        class="border border-slate-700/60 bg-[#121626]/90 rounded-xl"
      >
        <template #header>
          <div class="flex items-center justify-between">
            <span class="text-base font-bold text-amber-300">{{ armor.name }}</span>
            <n-tag size="tiny" type="warning">{{ armor.type }}</n-tag>
          </div>
        </template>
        <div class="space-y-2 text-xs">
          <div class="text-red-400 font-semibold">{{ armor.stats }}</div>
          <p class="text-gray-300 leading-relaxed">{{ armor.effect }}</p>
          <div v-if="armor.job" class="text-gray-400">适配: {{ armor.job }}</div>

          <!-- 秘宝溯源与考据 -->
          <div
            v-if="armor.origin"
            class="p-2 bg-slate-900/90 border border-slate-800 rounded space-y-0.5"
          >
            <div class="text-[10px] text-cyan-400 font-bold flex items-center gap-1">
              <span>🏰</span>
              <span>秘宝出处与溯源:</span>
            </div>
            <div class="text-[10px] text-gray-300">{{ armor.origin }}</div>
          </div>

          <div class="pt-2 mt-1 border-t border-slate-800/80 flex justify-end">
            <router-link custom :to="'/vble/armors/' + armor.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="warning" class="vble-nav-link">
                独立档案 →
              </n-button>
            </router-link>
          </div>
        </div>
      </n-card>
    </div>

    <!-- 魔法与咒术卡片网格 -->
    <div v-if="activeTab === 'magic'" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <n-card
        v-for="m in paginatedList"
        :key="m.id"
        hoverable
        class="border border-slate-700/60 bg-[#121626]/90 rounded-xl"
      >
        <template #header>
          <div class="flex items-center justify-between">
            <span class="text-base font-bold text-purple-300">{{ m.name }}</span>
            <n-tag size="tiny" type="error">{{ m.type }}</n-tag>
          </div>
        </template>
        <div class="space-y-2 text-xs">
          <div class="flex justify-between text-gray-400">
            <span>消耗: <strong class="text-cyan-300">{{ m.cost }}</strong></span>
            <span>目标: {{ m.target }}</span>
          </div>
          <p class="text-gray-300 leading-relaxed">{{ m.effect }}</p>

          <div class="pt-2 mt-1 border-t border-slate-800/80 flex justify-end">
            <router-link custom :to="'/vble/magic/' + m.id" v-slot="{ href, navigate, isExactActive }">
              <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" round secondary type="error" class="vble-nav-link">
                独立档案 →
              </n-button>
            </router-link>
          </div>
        </div>
      </n-card>
    </div>

    <!-- 专区 3: 药剂师调合与秘药炼成工坊 (Chemist Mix & Potion Alchemy Studio) -->
    <div v-if="activeTab === 'alchemy'" class="space-y-6">
      <!-- 调合实验室横幅 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-emerald-950/50 via-slate-900/90 to-cyan-950/50 border border-emerald-500/40 shadow-xl space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div class="flex items-center gap-3">
            <span class="text-3xl">⚗️</span>
            <div>
              <h2 class="text-lg sm:text-xl font-black text-white text-glow-emerald">药剂师调合大典与秘药炼成实验室 (Chemist Mix Studio)</h2>
              <p class="text-xs text-gray-300 mt-0.5">
                双月宇宙传承自药剂师（Chemist）的奥义技能【调合 (Mix)】：将任意两种基础耗材在战局中即时融合，诱发突破上限的强力增益、绝对庇护或暗黑毁灭。
              </p>
            </div>
          </div>
          <n-tag type="success" size="small" round strong>已收录 {{ alchemyRecipes.length }} 种调合配方</n-tag>
        </div>
      </div>

      <!-- 实时调合推演器 (Interactive Synthesizer) -->
      <n-card class="border border-emerald-500/40 bg-[#121626]/90 rounded-2xl shadow-xl" size="small">
        <template #header>
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-2">
              <span class="text-lg">🧪</span>
              <span class="font-bold text-white text-sm sm:text-base">即时调合反应炉 (Live Potion Synthesis Reactor)</span>
            </div>
            <span class="text-xs text-amber-300 font-mono">战时即刻生效 · 无需咏唱</span>
          </div>
        </template>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-5 items-center">
          <!-- 槽位 1 选材 -->
          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2.5">
            <label class="text-xs font-bold text-cyan-300 flex items-center justify-between">
              <span>基底素材 A (Ingredient A):</span>
              <span class="text-[10px] text-gray-400">第一原料</span>
            </label>
            <div class="grid grid-cols-2 gap-2">
              <button
                v-for="ing in alchemyIngredients"
                :key="'a-' + ing.id"
                type="button"
                :aria-pressed="selectedIngA.id === ing.id"
                class="p-2 rounded-lg border text-xs text-left transition-all cursor-pointer flex items-center gap-1.5"
                :class="selectedIngA.id === ing.id ? 'bg-cyan-950/80 border-cyan-400 text-white font-bold shadow-[0_0_10px_rgba(6,182,212,0.3)]' : 'bg-slate-950/60 border-slate-800 text-gray-300 hover:border-slate-700'"
                @click="selectedIngA = ing"
              >
                <span>{{ ing.icon }}</span>
                <span class="truncate">{{ ing.name }}</span>
              </button>
            </div>
          </div>

          <!-- 槽位 2 选材 -->
          <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-2.5">
            <label class="text-xs font-bold text-amber-300 flex items-center justify-between">
              <span>催化素材 B (Ingredient B):</span>
              <span class="text-[10px] text-gray-400">第二原料</span>
            </label>
            <div class="grid grid-cols-2 gap-2">
              <button
                v-for="ing in alchemyIngredients"
                :key="'b-' + ing.id"
                type="button"
                :aria-pressed="selectedIngB.id === ing.id"
                class="p-2 rounded-lg border text-xs text-left transition-all cursor-pointer flex items-center gap-1.5"
                :class="selectedIngB.id === ing.id ? 'bg-amber-950/80 border-amber-400 text-white font-bold shadow-[0_0_10px_rgba(245,158,11,0.3)]' : 'bg-slate-950/60 border-slate-800 text-gray-300 hover:border-slate-700'"
                @click="selectedIngB = ing"
              >
                <span>{{ ing.icon }}</span>
                <span class="truncate">{{ ing.name }}</span>
              </button>
            </div>
          </div>

          <!-- 融合结算与产物展示 -->
          <div class="p-4 rounded-xl bg-gradient-to-b from-slate-950 to-slate-900 border border-emerald-500/40 space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-emerald-400">✨ 炼成产物推演结果:</span>
              <n-tag size="tiny" :type="synthesisResult.tagType">{{ synthesisResult.category }}</n-tag>
            </div>

            <div class="p-3 rounded-lg bg-slate-950/80 border border-slate-800/80 space-y-1.5">
              <div class="text-sm font-black text-amber-300 flex items-center gap-1.5">
                <span>{{ synthesisResult.icon }}</span>
                <span>{{ synthesisResult.name }}</span>
              </div>
              <p class="text-xs text-gray-300 leading-relaxed">
                {{ synthesisResult.effect }}
              </p>
              <div class="text-[11px] text-cyan-400 font-mono">
                战术定位: {{ synthesisResult.tactics }}
              </div>
            </div>

            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-emerald-500 to-cyan-500 hover:brightness-110 active:scale-98 text-slate-950 font-black text-xs transition-all shadow-md cursor-pointer"
              @click="triggerAlchemyMix"
            >
              🧪 执行炼成并在战局演练
            </button>
            <div v-if="mixNotice" class="text-center text-[11px] text-emerald-300 font-bold animate-pulse">
              {{ mixNotice }}
            </div>
          </div>
        </div>
      </n-card>

      <!-- 调合全谱系秘典对照表 -->
      <div class="p-5 rounded-2xl bg-[#121626]/90 border border-slate-800 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xl">📜</span>
            <h3 class="text-base font-bold text-white">药剂师调合全谱系秘典清单 (Chemist Alchemy Codex)</h3>
          </div>
          <!-- 分类筛选器 -->
          <div class="flex flex-wrap items-center gap-1 text-xs">
            <button
              v-for="cat in ['全部', '破限增益', '神圣净化', '毁灭打击', '逆转控制']"
              :key="cat"
              type="button"
              :aria-pressed="recipeFilter === cat"
              class="px-2 py-0.5 rounded text-[11px] transition-all"
              :class="recipeFilter === cat ? 'bg-emerald-500 text-slate-950 font-bold' : 'bg-slate-900 text-gray-400 hover:text-white border border-slate-800'"
              @click="recipeFilter = cat"
            >
              {{ cat }}
            </button>
          </div>
        </div>

        <div tabindex="0" class="overflow-x-auto rounded-xl border border-slate-800">
          <table class="w-full min-w-[640px] text-xs text-left">
            <thead class="bg-slate-900/90 text-gray-400 font-mono uppercase border-b border-slate-800">
              <tr>
                <th class="py-2.5 px-3">产物名称</th>
                <th class="py-2.5 px-3">原料组合</th>
                <th class="py-2.5 px-3">分类</th>
                <th class="py-2.5 px-4">战术效果与实战意义</th>
                <th class="py-2.5 px-3 text-right">快捷试验</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-slate-800/60 bg-slate-950/40">
              <tr v-for="r in filteredRecipes" :key="r.name" class="hover:bg-slate-900/50 transition-colors">
                <td class="py-2.5 px-3 font-bold text-amber-300 whitespace-nowrap">
                  <span>{{ r.icon }}</span> {{ r.name }}
                </td>
                <td class="py-2.5 px-3 text-cyan-300 font-mono whitespace-nowrap">
                  {{ r.ingA }} + {{ r.ingB }}
                </td>
                <td class="py-2.5 px-3">
                  <n-tag size="tiny" :type="r.tagType">{{ r.category }}</n-tag>
                </td>
                <td class="py-2.5 px-4 text-gray-300 leading-relaxed">
                  {{ r.effect }}
                </td>
                <td class="py-2.5 px-3 text-right whitespace-nowrap">
                  <n-button size="tiny" secondary type="success" round @click="loadRecipeToReactor(r)">
                    载入反应炉
                  </n-button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- Godot 引擎底层调合系统源码 (item_mix_alchemy_system.gd) -->
      <div class="p-5 rounded-2xl bg-[#121626]/90 border border-slate-800 space-y-3">
        <div class="gd-src-head flex flex-wrap items-center justify-between gap-2">
          <div class="gd-src-title flex items-center gap-2 min-w-0 max-w-full">
            <span class="text-xl">⚙️</span>
            <h3 class="text-base font-bold text-white font-mono min-w-0 break-all sm:break-words">res://scripts/items/item_mix_alchemy_system.gd</h3>
          </div>
          <n-tag class="shrink-0 max-w-full" type="info" size="tiny" round>Godot 4.6 LTS Chemist Core</n-tag>
        </div>
        <p class="text-xs text-gray-400">
          战斗背包调合扩展内核源码，负责双元材料哈希索引、合法性校验、状态倍率覆写与战斗飘字广播：
        </p>
        <pre tabindex="0" class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed">{{ alchemyScriptCode }}</pre>
      </div>
    </div>

    <!-- 专区 4: 太古神兵碎片重铸、遗迹远古炼金合成与黑市兑换工坊 (Ancient Relic Shard Reforging & Transmutation Studio) -->
    <div v-if="activeTab === 'reforge'" id="reforge-studio" class="space-y-6">
      <!-- 横幅标头 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-gradient-to-r from-amber-950/60 via-slate-900/95 to-purple-950/60 border border-amber-500/40 shadow-2xl space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div class="flex items-center gap-3">
            <span class="text-3xl p-2 rounded-xl bg-amber-500/20 border border-amber-500/40 shadow-inner">🔮</span>
            <div>
              <div class="flex items-center gap-2 flex-wrap">
                <h2 class="text-lg sm:text-xl font-black text-white text-glow-amber">
                  太古神兵碎片重铸、遗迹远古炼金合成与黑市兑换工坊
                </h2>
                <n-tag type="warning" size="tiny" round strong>Godot 4.6 LTS 架构标准</n-tag>
              </div>
              <p class="text-xs text-gray-300 mt-0.5">
                深度解密上古圣战散落之神兵残片与巴比伦遗迹微粒；支持四维连续重铸微调、神圣催化保护阀、{{ reforgeStages.length }} 阶段重铸仿真推演与防伪方案书导出
              </p>
            </div>
          </div>
          <div class="flex items-center gap-2 self-start sm:self-auto">
            <n-tag type="info" size="small" round>{{ reforgeArchetypes.length }} 大重铸流派</n-tag>
            <n-tag type="success" size="small" round>零碎裂安全保底</n-tag>
          </div>
        </div>
      </div>

      <!-- 重铸流派选择卡 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedArchetypeId = arch.id" @keydown.space.self.prevent="selectedArchetypeId = arch.id" :aria-pressed="selectedArchetypeId === arch.id"
          v-for="arch in reforgeArchetypes"
          :key="arch.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedArchetypeId === arch.id
            ? 'bg-amber-950/40 border-amber-400/80 shadow-[0_0_15px_rgba(245,158,11,0.25)] ring-1 ring-amber-400/50'
            : 'bg-slate-900/80 border-slate-800 hover:border-slate-700 hover:bg-slate-800/60'"
          @click="selectedArchetypeId = arch.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ arch.icon }}</span>
            <n-tag :type="selectedArchetypeId === arch.id ? 'warning' : 'default'" size="tiny" round>
              {{ arch.tag }}
            </n-tag>
          </div>
          <div class="text-sm font-bold text-white mb-1">{{ arch.name }}</div>
          <div class="text-[11px] text-gray-400 leading-relaxed mb-3">{{ arch.desc }}</div>
          <div class="pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px]">
            <span class="text-gray-400">核心优势</span>
            <span class="text-amber-300 font-semibold">{{ arch.perk }}</span>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与神圣催化保护阀 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 左侧: 4维连续参数调节 (7 cols) -->
        <div class="lg:col-span-7 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center justify-between pb-3 border-b border-slate-800">
            <div class="flex items-center gap-2">
              <span class="text-amber-400 font-bold text-sm">🎛️ 炼金重铸连续参数调控矩阵</span>
              <span class="text-[11px] text-gray-400 font-mono">4-Axis Continuous Tuning</span>
            </div>
            <button
              type="button"
              class="text-[11px] text-cyan-400 hover:text-cyan-300 transition-colors"
              @click="resetReforgeParameters"
            >
              重置参数
            </button>
          </div>

          <!-- 滑块 1: 神兵碎片投入量 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🧩</span> 神兵碎片投入量 (Shard Quota)
              </span>
              <span class="font-mono text-amber-400 font-bold">{{ shardCount }} 片</span>
            </div>
            <n-slider v-control-label="'神兵碎片投入量 (Shard Quota)'"
              v-model:value="shardCount"
              :min="1"
              :max="50"
              :step="1"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>1 片 (基础试铸)</span>
              <span>25 片 (黄金平衡)</span>
              <span>50 片 (神兵极境)</span>
            </div>
          </div>

          <!-- 滑块 2: 遗迹以太通量纯度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>💧</span> 遗迹以太通量纯度 (Aether Purity)
              </span>
              <span class="font-mono text-cyan-400 font-bold">{{ aetherFluxPurity }}%</span>
            </div>
            <n-slider v-control-label="'遗迹以太通量纯度 (Aether Purity)'"
              v-model:value="aetherFluxPurity"
              :min="10"
              :max="100"
              :step="5"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>10% (杂质以太)</span>
              <span>60% (高纯遗迹液)</span>
              <span>100% (始源纯粹核)</span>
            </div>
          </div>

          <!-- 滑块 3: 远古高炉淬火温度 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>🔥</span> 远古高炉淬火温度 (Quenching Temp)
              </span>
              <span class="font-mono text-rose-400 font-bold">{{ catalystTemp }} ℃</span>
            </div>
            <n-slider v-control-label="'远古高炉淬火温度 (Quenching Temp)'"
              v-model:value="catalystTemp"
              :min="800"
              :max="3600"
              :step="100"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>800 ℃ (初火)</span>
              <span>2200 ℃ (星核熔断)</span>
              <span>3600 ℃ (超新星炽炎)</span>
            </div>
          </div>

          <!-- 滑块 4: 黑市以太折现汇率 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center text-xs">
              <span class="text-gray-300 font-medium flex items-center gap-1.5">
                <span>⚖️</span> 黑市以太折现汇率 (Black Market Rate)
              </span>
              <span class="font-mono text-emerald-400 font-bold">{{ blackMarketRate.toFixed(2) }}x</span>
            </div>
            <n-slider v-control-label="'黑市以太折现汇率 (Black Market Rate)'"
              v-model:value="blackMarketRate"
              :min="1.0"
              :max="5.0"
              :step="0.1"
              :tooltip="false"
            />
            <div class="flex justify-between text-[10px] text-gray-300 font-mono">
              <span>1.0x (官方平价)</span>
              <span>3.0x (黑市溢价对冲)</span>
              <span>5.0x (虚空套利极境)</span>
            </div>
          </div>
        </div>

        <!-- 右侧: 催化保护开关与动态状态 (5 cols) -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-2xl bg-[#111628]/90 border border-slate-800 shadow-xl space-y-4">
          <div class="flex items-center gap-2 pb-3 border-b border-slate-800">
            <span class="text-purple-400 font-bold text-sm">🛡️ 神圣催化保护阀与安全锁</span>
            <n-tag type="info" size="tiny" round>主动安全机制</n-tag>
          </div>

          <div class="space-y-3">
            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>♻️</span> 以太残渣无损回收阀
                </div>
                <div class="text-[11px] text-gray-400">重铸失败返还 85% 核心以太残渣，防碎裂破产</div>
              </div>
              <n-switch aria-label="以太残渣无损回收阀" v-model:value="aetherResidueRecovery" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🔒</span> 极品炼金纯度锁相环
                </div>
                <div class="text-[11px] text-gray-400">锁定属性随机波动下限，保底 90% 极品属性</div>
              </div>
              <n-switch aria-label="极品炼金纯度锁相环" v-model:value="transmutationPurityLock" size="small" />
            </div>

            <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 flex items-center justify-between gap-3">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🕶️</span> 虚空黑市隐匿披风
                </div>
                <div class="text-[11px] text-gray-400">跨维度关税免除 100%，暴击套利几率 +25%</div>
              </div>
              <n-switch aria-label="虚空黑市隐匿披风" v-model:value="voidStealthVeil" size="small" />
            </div>
          </div>

          <!-- 综合能效雷达摘要 -->
          <div class="p-3 rounded-xl bg-gradient-to-br from-slate-950 to-slate-900 border border-slate-800/80 space-y-2">
            <div class="text-xs font-bold text-cyan-300 flex items-center justify-between">
              <span>太古淬火安全指数</span>
              <span class="font-mono text-emerald-400 font-bold">{{ (reforgeSuccessRate).toFixed(1) }}%</span>
            </div>
            <div class="w-full bg-slate-800 rounded-full h-1.5 overflow-hidden">
              <div
                class="bg-gradient-to-r from-emerald-500 to-cyan-400 h-1.5 rounded-full transition-all duration-300"
                :style="{ width: Math.min(reforgeSuccessRate, 100) + '%' }"
              ></div>
            </div>
            <div class="text-[10px] text-gray-400 flex justify-between">
              <span>容限阈值: 60.0%</span>
              <span class="text-amber-400">熔铸稳定性: {{ reforgeSuccessRate > 90 ? '极佳' : '良好' }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 实时解算数值仪表盘 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-amber-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">神兵重铸战力 (CP)</div>
          <div class="text-2xl font-black text-amber-400 font-mono mt-1">+{{ calculatedReforgeCP.toLocaleString() }}</div>
          <div class="text-[10px] text-amber-300/80 mt-0.5">附带真伤与贯穿效果</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-cyan-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">炼金升华期望产出</div>
          <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ calculatedTransmutationYield.toFixed(2) }}x</div>
          <div class="text-[10px] text-cyan-300/80 mt-0.5">极品奇迹结晶倍率</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-emerald-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">黑市折现套利期望</div>
          <div class="text-2xl font-black text-emerald-400 font-mono mt-1">{{ calculatedArbitrageProfit.toLocaleString() }} G</div>
          <div class="text-[10px] text-emerald-300/80 mt-0.5">免税全额到手金币</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-purple-500/30 text-center shadow-lg">
          <div class="text-[11px] text-gray-400">太古工坊认证位阶</div>
          <div class="text-2xl font-black text-purple-400 font-mono mt-1">{{ reforgeCertificationTier }}</div>
          <div class="text-[10px] text-purple-300/80 mt-0.5">时空神祇最高许可</div>
        </div>
      </div>

      <!-- 五阶段重铸推演仿真终端 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-amber-500/30 shadow-2xl space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-amber-400 font-bold text-sm">⚡ 太古重铸与炼金合成 {{ reforgeStages.length }} 阶段推演终端</span>
            <n-tag type="warning" size="tiny" round>Live Simulation Pipeline</n-tag>
          </div>
          <div class="flex items-center gap-2">
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer bg-gradient-to-r from-amber-500 to-yellow-600 hover:from-amber-400 hover:to-yellow-500 text-slate-950 shadow-md disabled:opacity-50"
              :disabled="isSimulatingReforge"
              @click="runReforgeSimulation"
            >
              {{ isSimulatingReforge ? '正在推演熔铸中...' : '▶ 启动全流程重铸推演' }}
            </button>
            <button
              type="button"
              class="px-3 py-1.5 rounded-lg text-xs font-semibold bg-slate-800 hover:bg-slate-700 text-gray-300 border border-slate-700 transition-all cursor-pointer"
              @click="exportReforgeCertificate"
            >
              📜 导出防伪方案书
            </button>
          </div>
        </div>

        <!-- 5 阶段步进进度 -->
        <div class="grid grid-cols-1 sm:grid-cols-5 gap-2">
          <div
            v-for="(stage, idx) in reforgeStages"
            :key="stage.id"
            class="p-2.5 rounded-lg border text-xs transition-all flex flex-col justify-between"
            :class="currentSimulationStep >= idx + 1
              ? 'bg-amber-950/40 border-amber-500/60 text-amber-300'
              : 'bg-slate-900/60 border-slate-800/80 text-gray-300'"
          >
            <div class="font-bold mb-1 flex items-center gap-1">
              <span>{{ currentSimulationStep >= idx + 1 ? '✅' : '⏳' }}</span>
              <span>第 {{ idx + 1 }} 阶: {{ stage.title }}</span>
            </div>
            <div class="text-[10px] leading-tight opacity-80">{{ stage.desc }}</div>
          </div>
        </div>

        <!-- 推演日志输出视窗 -->
        <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 font-mono text-xs text-gray-300 max-h-48 overflow-y-auto space-y-1">
          <div v-for="(log, idx) in reforgeLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-amber-500 select-none">›</span>
            <span :class="log.color || 'text-gray-300'">{{ log.text }}</span>
          </div>
          <div v-if="reforgeLogs.length === 0" class="text-gray-300 italic">
            等待启动推演... 点击上方【启动全流程重铸推演】按键开始推演。
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 3 Tab 源码展台 -->
      <div class="p-5 sm:p-6 rounded-2xl bg-[#0f1422] border border-slate-800 shadow-xl space-y-4">
        <div class="src-tabs-head flex items-center justify-between pb-3 border-b border-slate-800">
          <div class="flex items-center gap-2">
            <span class="text-cyan-400 font-bold text-sm">💻 Godot 4.6 LTS 太古重铸与黑市架构实机脚本</span>
            <n-tag type="info" size="tiny" round>RefCounted 核心系统</n-tag>
          </div>
          <div class="src-tabs-strip flex gap-2">
            <button
              v-for="st in scriptTabs"
              :key="st.key"
              type="button"
              :aria-pressed="activeScriptTab === st.key"
              class="px-2.5 py-1 rounded-md text-xs font-semibold transition-all cursor-pointer border"
              :class="activeScriptTab === st.key
                ? 'bg-cyan-500 text-slate-950 border-cyan-400 font-bold'
                : 'bg-slate-900 text-gray-400 border-slate-800 hover:text-white'"
              @click="activeScriptTab = st.key"
            >
              {{ st.name }}
            </button>
          </div>
        </div>

        <div class="relative">
          <pre tabindex="0" class="p-4 rounded-xl bg-slate-950 border border-slate-800 text-xs text-cyan-300 font-mono overflow-x-auto leading-relaxed max-h-96">{{ currentReforgeScriptCode }}</pre>
          <button
            type="button"
            class="absolute top-3 right-3 px-2.5 py-1 rounded bg-slate-800/80 hover:bg-slate-700 text-[11px] text-gray-300 border border-slate-700 cursor-pointer transition-colors"
            @click="copyCurrentScript"
          >
            📋 复制代码
          </button>
        </div>
      </div>
    </div>

    <!-- 响应式列表分页器 -->
    <div
      v-if="activeTab !== 'alchemy' && activeTab !== 'reforge' && currentList.length > pageSize"
      v-simple-page-label
      class="flex justify-center items-center py-4 border-t border-slate-800/80"
      @click.capture="captureSimplePaginationActivation"
      @click="preserveSimplePaginationFocus"
    >
      <n-pagination
        v-model:page="currentPage"
        v-model:page-size="pageSize"
        :item-count="currentList.length"
        :page-sizes="[9, 18, 27]"
        :simple="isMobile"
        show-size-picker
        show-quick-jumper
        @update:page="handlePageChange"
        @update:page-size="handlePageSizeChange"
      >
        <!-- 原生按钮提供键盘激活，点击冒泡仍交由分页器维护页码与边界。 -->
        <template #prev="{ page }">
          <button type="button" class="items-pagination-control" aria-label="上一页图鉴" :disabled="page <= 1">‹</button>
        </template>
        <template #label="{ type, node, active }">
          <button
            v-if="type === 'page'"
            type="button"
            class="items-pagination-control"
            :aria-label="`图鉴第 ${node} 页`"
            :aria-current="active ? 'page' : undefined"
          >{{ node }}</button>
          <component :is="node" v-else />
        </template>
        <template #next="{ page, pageCount }">
          <button type="button" class="items-pagination-control" aria-label="下一页图鉴" :disabled="page >= pageCount">›</button>
        </template>
        <template #prefix="{ itemCount }">
          <span class="text-xs text-gray-400 mr-2">共 {{ itemCount }} 项</span>
        </template>
      </n-pagination>
    </div>

    <!-- 太古炼金调合配方、全域道具生态与圣药熔炼工坊 (v2.2.318 重磅实装) -->
    <div id="alchemical-brewing-studio" class="alchemical-brewing-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-emerald-950/20 to-slate-900/95 border border-emerald-500/40 shadow-[0_0_40px_rgba(16,185,129,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 font-mono text-xs font-bold border border-emerald-500/30">
              ANCIENT ALCHEMY & ELIXIR TRANSMUTATION
            </span>
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-[10px]">
              v2.2.318 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>🧪</span> 太古炼金调合配方、全域道具生态与圣药熔炼工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            系统支持巨人之药与龙血暴走调合、太古万灵药全状态净化、全队药效扩散光环与 Godot 4.6 LTS 底层药剂熔炼反应堆深度融合。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetBrewingDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isBrewingSimulating" @click="runBrewingSimulation">
            <template #icon><span>⚡</span></template>
            启动圣药熔炼推演
          </n-button>
        </div>
      </div>

      <!-- 炼金流派原型卡 ({{ brewingArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectBrewingArchetype(archetype)" @keydown.space.self.prevent="selectBrewingArchetype(archetype)" :aria-pressed="selectedBrewingArchetype.id === archetype.id" class="keyboard-select-card"
          v-for="archetype in brewingArchetypes"
          :key="archetype.id"
          @click="selectBrewingArchetype(archetype)"
          :class="[
            'p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden',
            selectedBrewingArchetype.id === archetype.id
              ? 'bg-emerald-950/40 border-emerald-500 shadow-[0_0_20px_rgba(16,185,129,0.25)]'
              : 'bg-slate-900/70 border-slate-800 hover:border-slate-700'
          ]"
        >
          <div class="flex items-center justify-between">
            <span class="text-xl">{{ archetype.icon }}</span>
            <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-emerald-300">{{ archetype.badge }}</span>
          </div>
          <div class="font-bold text-white text-sm mt-2">{{ archetype.name }}</div>
          <div class="text-xs text-gray-400 mt-1 leading-relaxed">{{ archetype.desc }}</div>
          <div class="mt-3 text-[11px] font-mono text-emerald-400/90 flex justify-between">
            <span>回复上限: {{ archetype.restore }}</span>
            <span>成功率: {{ archetype.success }}</span>
          </div>
        </div>
      </div>

      <!-- 核心微调滑块与调控开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 bg-slate-950/60 p-4 sm:p-5 rounded-xl border border-slate-800">
        <!-- 4 维连续滑块 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-emerald-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>⚙️</span> 炉温与药剂配比参数微调
          </div>
          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>炼金炉温控以太烈度 (Cauldron Heat)</span>
                <span class="font-mono text-emerald-400 font-bold">{{ cauldronHeat }} °C</span>
              </div>
              <n-slider v-control-label="'炼金炉温控以太烈度 (Cauldron Heat)'" v-model:value="cauldronHeat" :min="500" :max="3000" :step="50" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>药剂催化反应时间 (Reaction Time)</span>
                <span class="font-mono text-cyan-400 font-bold">{{ reactionTime }} 秒</span>
              </div>
              <n-slider v-control-label="'药剂催化反应时间 (Reaction Time)'" v-model:value="reactionTime" :min="5" :max="60" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>药草素材配比纯度 (Reagent Purity)</span>
                <span class="font-mono text-amber-400 font-bold">{{ reagentPurity }} %</span>
              </div>
              <n-slider v-control-label="'药草素材配比纯度 (Reagent Purity)'" v-model:value="reagentPurity" :min="50" :max="99" :step="1" />
            </div>
            <div>
              <div class="flex justify-between text-gray-300 mb-1">
                <span>圣水调和稀释倍率 (Dilution Factor)</span>
                <span class="font-mono text-purple-400 font-bold">{{ dilutionFactor.toFixed(1) }} x</span>
              </div>
              <n-slider v-control-label="'圣水调和稀释倍率 (Dilution Factor)'" v-model:value="dilutionFactor" :min="1.0" :max="5.0" :step="0.1" />
            </div>
          </div>
        </div>

        <!-- 3 维调控开关与动态指标 -->
        <div class="space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center gap-1.5 border-b border-slate-800 pb-2">
            <span>🛡️</span> 药效守卫与全队扩散保护
          </div>
          <div class="space-y-2.5 text-xs">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">炼金失败自动安全泄压与素材防碎保底</div>
                <div class="text-[10px] text-gray-400">发生过热炸炉时自动开启旁路冷却阀，100% 返还核心稀有主材</div>
              </div>
              <n-switch aria-label="炼金失败自动安全泄压与素材防碎保底" v-model:value="enableMaterialSalvage" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">药效全队范围以太扩散光环</div>
                <div class="text-[10px] text-gray-400">单体圣药使用时，队伍中其他三位英雄享受 75% 满额治愈效果</div>
              </div>
              <n-switch aria-label="药效全队范围以太扩散光环" v-model:value="enableTeamDiffusionAura" />
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900/80 border border-slate-800/80">
              <div>
                <div class="text-gray-200 font-semibold">突破 9999 HP/MP 药物回复天花板</div>
                <div class="text-[10px] text-gray-400">解禁传统单局 9,999 治愈限制，支持直达 99,999 极限血蓝双满</div>
              </div>
              <n-switch aria-label="突破 9999 HP/MP 药物回复天花板" v-model:value="enableBreakRestorationCap" />
            </div>
          </div>

          <!-- 4 维解算核心指标 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">单剂理论回复量</div>
              <div class="text-base font-black font-mono text-emerald-400 mt-0.5">{{ calculatedRestoreCap }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">熔炼成功率</div>
              <div class="text-base font-black font-mono text-cyan-400 mt-0.5">{{ calculatedSuccessRate }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">扩散光环加成</div>
              <div class="text-base font-black font-mono text-amber-400 mt-0.5">+{{ calculatedDiffusionBoost }} %</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">炼金大师认证</div>
              <div class="text-xs font-black font-mono text-purple-400 mt-1">{{ calculatedAlchemistCert }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 五阶段沙盘推演进度条与终端控制台 -->
      <div class="space-y-3 bg-slate-950 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex items-center justify-between text-xs">
          <div class="flex items-center gap-2">
            <span class="text-emerald-400 font-mono font-bold">STAGE {{ brewSimStage }}/5</span>
            <span class="text-gray-300">{{ brewSimStageName }}</span>
          </div>
          <span class="font-mono text-cyan-400">{{ brewSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="brewSimProgress"
          :color="'#10b981'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in brewLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-300 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪校验凭证: </span>
            <span class="text-emerald-400 font-bold">{{ brewCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportBrewCert">
            <template #icon><span>📜</span></template>
            导出太古炼金熔炼报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-mono bg-emerald-500/20 text-emerald-300 px-2 py-0.5 rounded border border-emerald-500/30">
                GODOT 4.6 LTS ALCHEMY KERNEL
              </span>
              <span class="text-sm font-bold text-white">太古炼金调合与全队药效扩散驱动</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级炼金调合酿造器、圣药熔炼矩阵与全队药效扩散控制器实机代码。
            </p>
          </div>
          <div class="src-tabs-row src-btn-tabs flex items-center gap-2">
            <n-button
              v-for="codeTab in brewCodeTabs"
              :key="codeTab.id"
              :aria-pressed="activeBrewCodeTab === codeTab.id"
              size="tiny"
              round
              :type="activeBrewCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeBrewCodeTab !== codeTab.id"
              @click="activeBrewCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button class="items-copy-brew" size="tiny" round secondary type="info" @click="copyActiveBrewCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-emerald-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentBrewCode }}</pre>
      </div>
    </div>

    <!-- 全域道具典籍、药剂炼金合成与背包空间自适应整理工坊 (v2.2.346 重磅实装) -->
    <div id="adaptive-inventory-studio" class="adaptive-inventory-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-teal-950/20 to-slate-900/95 border border-teal-500/40 shadow-[0_0_40px_rgba(20,184,166,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-teal-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-teal-500/20 text-teal-300 font-mono text-xs font-bold border border-teal-500/30">
              ADAPTIVE INVENTORY & ALCHEMY SYNTHESIS
            </span>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px]">
              v2.2.346 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white tracking-wide mt-2 flex items-center gap-2">
            <span>🎒</span> 全域道具典籍、药剂炼金合成与背包空间自适应整理工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl leading-relaxed">
            支持 64~512 格背包栏位解限扩容与 9999 堆叠上限。集成启发式多维字典排序、战斗瞬态置顶袋、掉落自动整理与批量炼金自循环调合，附带 SHA-256 背包稳态证书签发。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetInventoryStudio">
            <template #icon><span>🔄</span></template>
            重置参数
          </n-button>
          <n-button
            size="small"
            round
            type="primary"
            class="bg-gradient-to-r from-teal-500 to-cyan-500 font-bold text-white shadow-lg shadow-teal-500/20"
            :loading="simulatingInventory"
            @click="runSimulatedInventory"
          >
            <template #icon><span>⚡</span></template>
            执行背包整理与批量炼金
          </n-button>
        </div>
      </div>

      <!-- 4 维背包流与炼金预设卡片 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 sm:gap-4">
        <div role="button" tabindex="0" @keydown.enter.self.prevent="selectedInventoryArchetype = arch.id" @keydown.space.self.prevent="selectedInventoryArchetype = arch.id" :aria-pressed="selectedInventoryArchetype === arch.id"
          v-for="arch in inventoryArchetypes"
          :key="arch.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all duration-300 cursor-pointer relative overflow-hidden flex flex-col justify-between"
          :class="selectedInventoryArchetype === arch.id
            ? 'bg-teal-950/40 border-teal-500 shadow-[0_0_20px_rgba(20,184,166,0.3)] ring-1 ring-teal-400'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700 hover:bg-slate-900/90'"
          @click="selectedInventoryArchetype = arch.id"
        >
          <div class="space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-teal-300 border border-teal-500/20">
                {{ arch.badge }}
              </span>
              <span class="text-xs text-gray-400 font-mono">{{ arch.slotType }}</span>
            </div>
            <div class="text-sm font-bold text-white flex items-center gap-1.5 pt-1">
              <span>{{ arch.icon }}</span>
              <span>{{ arch.name }}</span>
            </div>
            <p class="text-xs text-gray-400 leading-relaxed">{{ arch.desc }}</p>
          </div>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>{{ arch.coreMetricLabel }}</span>
            <span class="text-teal-400 font-bold">{{ arch.coreMetricVal }}</span>
          </div>
        </div>
      </div>

      <!-- 参数微调滑块与逻辑开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 bg-slate-950/60 p-4 sm:p-6 rounded-xl border border-slate-800/80">
        <!-- 4 滑块 -->
        <div class="lg:col-span-7 space-y-4">
          <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
            <span>⚙️</span> 背包扩容与启发式排序解算参数
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">背包栏位解限容量 (Inventory Capacity):</span>
              <span class="font-mono text-teal-400 font-bold">{{ inventoryCapacityUncap }} 格槽位</span>
            </div>
            <n-slider v-control-label="'背包栏位解限容量 (Inventory Capacity)'" v-model:value="inventoryCapacityUncap" :min="64" :max="512" :step="16" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>64 格 (标准单机)</span>
              <span>256 格 (扩容稳态)</span>
              <span>512 格 (海量仓储大世界)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">同类道具堆叠上限 (Item Stack Limit):</span>
              <span class="font-mono text-teal-400 font-bold">{{ itemStackLimitUncap }} 个/格</span>
            </div>
            <n-slider v-control-label="'同类道具堆叠上限 (Item Stack Limit)'" v-model:value="itemStackLimitUncap" :min="99" :max="9999" :step="100" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>99 个 (复古限制)</span>
              <span>999 个 (现代标准)</span>
              <span>9999 个 (绝对无上限)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">启发式排序解算节拍 (Sort Latency Target):</span>
              <span class="font-mono text-teal-400 font-bold">{{ sortingAlgorithmLatency.toFixed(2) }} ms</span>
            </div>
            <n-slider v-control-label="'启发式排序解算节拍 (Sort Latency Target)'" v-model:value="sortingAlgorithmLatency" :min="0.1" :max="2.0" :step="0.05" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>0.10 ms (微秒级零卡顿)</span>
              <span>0.35 ms (多线程平衡)</span>
              <span>2.00 ms (深度聚类分析)</span>
            </div>
          </div>

          <div class="space-y-1">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">自动无损分解粗糙品阶阈值 (Deconstruct Tier):</span>
              <span class="font-mono text-teal-400 font-bold">Tier-{{ autoDeconstructThreshold }} ({{ autoDeconstructThreshold === 0 ? '不分解' : '分解劣质白装' }})</span>
            </div>
            <n-slider v-control-label="'自动无损分解粗糙品阶阈值 (Deconstruct Tier)'" v-model:value="autoDeconstructThreshold" :min="0" :max="5" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-300">
              <span>Tier-0 保留全部</span>
              <span>Tier-2 自动融炼灰白</span>
              <span>Tier-5 高阶精炼转化</span>
            </div>
          </div>
        </div>

        <!-- 3 开关与实时演算看板 -->
        <div class="lg:col-span-5 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-2">
              <span>🛡️</span> 背包安全与自动整理策略
            </div>
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">拾取掉落物时自动整理</div>
                <div class="text-[10px] text-gray-300">后台零感知合并零碎堆叠与同类插槽</div>
              </div>
              <n-switch aria-label="拾取掉落物时自动整理" v-model:value="autoSortOnLoot" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">关键剧情信物绝对锁定</div>
                <div class="text-[10px] text-gray-300">防止误售或丢弃主线水晶残简</div>
              </div>
              <n-switch aria-label="关键剧情信物绝对锁定" v-model:value="preventKeyItemDrop" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-900 border border-slate-800">
              <div>
                <div class="text-xs font-bold text-gray-200">炼金配方批量一键自循环合成</div>
                <div class="text-[10px] text-gray-300">自动消耗低级素材批量制备特级圣药</div>
              </div>
              <n-switch aria-label="炼金配方批量一键自循环合成" v-model:value="batchBrewOneClick" size="small" />
            </div>
          </div>

          <!-- 4 项实时数学衍生指标 -->
          <div class="grid grid-cols-2 gap-2 pt-2 border-t border-slate-800">
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">背包利用率</div>
              <div class="text-base font-black text-teal-400 font-mono mt-0.5">{{ inventoryEfficiencyRate }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">空间压缩节省</div>
              <div class="text-base font-black text-emerald-400 font-mono mt-0.5">{{ volumeCompressionRatio }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">排序执行耗时</div>
              <div class="text-base font-black text-cyan-400 font-mono mt-0.5">{{ sortExecutionTimeUs }}</div>
            </div>
            <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 text-center">
              <div class="text-[10px] text-gray-400">炼金暴击双倍率</div>
              <div class="text-base font-black text-amber-400 font-mono mt-0.5">{{ alchemyCritBonusRate }}</div>
            </div>
          </div>
        </div>
      </div>

      <!-- 5 阶段流水线演练进度与实时推演控制台 -->
      <div class="p-4 sm:p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="flex items-center gap-2">
            <span class="text-xs font-bold text-teal-400 uppercase tracking-wider flex items-center gap-1.5">
              <span>📊</span> 背包自适应规整五阶段推演流水线
            </span>
            <span v-if="simulatingInventory" class="text-[10px] font-mono text-cyan-400 animate-pulse">
              [INVENTORY PIPELINE STAGE {{ inventoryStep }}/5]
            </span>
          </div>
          <div class="text-xs text-gray-400 font-mono">
            当前预设: <span class="text-teal-300 font-bold">{{ activeInventoryArchetypeObj?.name }}</span>
          </div>
        </div>

        <n-progress
          type="line"
          :percentage="simulatingInventory ? inventoryStep * 20 : 100"
          :status="simulatingInventory ? 'info' : 'success'"
          :color="'#14b8a6'"
          :rail-color="'#1e293b'"
          :height="8"
          :show-indicator="false"
          border-radius="4px"
        />

        <div class="h-32 bg-slate-900/90 rounded-lg p-3 font-mono text-xs overflow-y-auto space-y-1 text-gray-300 border border-slate-800/80">
          <div v-for="(log, idx) in inventoryLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-gray-300 shrink-0">[{{ log.time }}]</span>
            <span :class="log.color">{{ log.text }}</span>
          </div>
        </div>

        <div class="flex flex-wrap items-center justify-between gap-2 pt-2 border-t border-slate-800/80 text-xs">
          <div class="text-gray-400 font-mono">
            <span>防伪背包稳态凭证: </span>
            <span class="text-teal-400 font-bold">{{ inventoryCertHash }}</span>
          </div>
          <n-button size="tiny" secondary type="info" round @click="exportInventoryCert">
            <template #icon><span>📜</span></template>
            导出全景背包整理与炼金报告 (SHA-256)
          </n-button>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="space-y-3 bg-slate-950/70 p-4 sm:p-5 rounded-xl border border-slate-800">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="flex items-center gap-2">
              <span class="text-[10px] font-mono bg-teal-500/20 text-teal-300 px-2 py-0.5 rounded border border-teal-500/30">
                GODOT 4.6 LTS INVENTORY CORE
              </span>
              <span class="text-sm font-bold text-white">自适应背包与批量炼金实机源码</span>
            </div>
            <p class="text-xs text-gray-400 mt-1">
              提供生产级自适应动态扩容背包总监、启发式多维字典排序重排器与批量炼金调合控制器。
            </p>
          </div>
          <div class="studio-src-tabs src-tabs-row src-btn-tabs flex items-center gap-2">
            <n-button :aria-pressed="activeInventoryCodeTab === codeTab.id"
              v-for="codeTab in inventoryCodeTabs"
              :key="codeTab.id"
              size="tiny"
              round
              :type="activeInventoryCodeTab === codeTab.id ? 'info' : 'default'"
              :secondary="activeInventoryCodeTab !== codeTab.id"
              @click="activeInventoryCodeTab = codeTab.id"
            >
              {{ codeTab.name }}
            </n-button>
            <n-button class="items-copy-inventory" size="tiny" round secondary type="info" @click="copyActiveInventoryCode">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-teal-300 overflow-x-auto leading-relaxed max-h-[420px]">{{ currentInventoryCode }}</pre>
      </div>
    </div>

    <!-- VOL.05 §2 & §7 ECO-C03 药剂师调合双源矩阵 & VOL.04 §4 青魔法 30 技黄金三法则推演工坊 (v2.2.375) -->
    <div id="vol04-vol05-alchemy-bluemagic-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-emerald-950/55 via-slate-900/95 to-cyan-950/50 border border-emerald-500/40 shadow-[0_0_35px_rgba(16,185,129,0.14)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-emerald-500/25 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-emerald-500/20 text-emerald-300 border border-emerald-500/40 text-xs font-mono font-bold">
              VOL.05 §2 / ECO-C03 × VOL.04 §4 ALCHEMY &amp; BLUE MAGIC STUDIO
            </span>
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 text-xs font-mono font-bold">
              6 FORBIDDEN MIXES · 5 BLUE SPELLS · 3 LEARNING RULES
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>⚗️</span> 药师【调合】{{ vol05ForbiddenMixes.length }} 条禁忌配方双源对照与青魔法研习规则工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 leading-relaxed">
            严格对齐 <code class="text-emerald-300 font-mono">05_EQUIPMENT_ECONOMY.md (§2 / §7 ECO-C03)</code> 与 <code class="text-cyan-300 font-mono">04_JOB_SYSTEM.md (§4)</code>：收录白皮书 §2 的 {{ vol05ForbiddenMixes.length }} 条禁忌调合配方及其与 <code class="text-amber-300 font-mono">mixRecipes.ts</code> 的对照、§4.1 青魔法研习三条规则验证器，以及【黑之冲击 → 等级5即死】推演器。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <router-link custom to="/vble/docs/05_EQUIPMENT_ECONOMY" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="success" secondary round class="vble-nav-link">📖 VOL.05 调合白皮书</n-button>
          </router-link>
          <router-link custom to="/vble/docs/04_JOB_SYSTEM" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="small" type="info" secondary round class="vble-nav-link">📘 VOL.04 青魔法专卷</n-button>
          </router-link>
        </div>
      </div>

      <!-- 1. VOL.05 §2 & §7 ECO-C03 药剂师禁忌调合秘方双源对账矩阵 -->
      <div class="p-4 sm:p-5 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div>
            <h3 class="text-sm sm:text-base font-bold text-emerald-300 flex items-center gap-2">
              <span>🧪</span> VOL.05 §2 药剂师【调合 (Mix)】{{ vol05ForbiddenMixes.length }} 大禁忌秘方与 ECO-C03 双源消歧账本
            </h3>
            <p class="text-xs text-gray-400 mt-0.5">
              白皮书 §2 收录的 {{ vol05ForbiddenMixes.length }} 条战斗内调合配方，并标注与站点 mixRecipes.ts 的对应关系；点击秘方可推演战中数值变化。
            </p>
          </div>
          <span class="px-2.5 py-1 rounded bg-emerald-500/15 border border-emerald-500/30 text-[11px] font-mono text-emerald-300">
            ECO-C03 · 白皮书 §2 共 {{ vol05ForbiddenMixes.length }} 条 ⇄ mixRecipes.ts 共 {{ mixRecipes.length }} 条（名称与素材不同，待合并）
          </span>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          <button :aria-pressed="selectedForbiddenMixId === mix.id"
            v-for="mix in vol05ForbiddenMixes"
            :key="mix.id"
            type="button"
            class="text-left p-3.5 rounded-xl border transition-all"
            :class="selectedForbiddenMixId === mix.id
              ? 'bg-emerald-950/60 border-emerald-400 shadow-[0_0_18px_rgba(16,185,129,0.2)]'
              : 'bg-slate-900/80 border-slate-800 hover:border-emerald-500/40'"
            @click="selectedForbiddenMixId = mix.id"
          >
            <div class="flex items-center justify-between gap-2 mb-1.5">
              <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-[10px] font-bold">{{ mix.id }}</span>
              <span class="text-[10px] font-mono text-amber-300">{{ mix.tag }}</span>
            </div>
            <div class="text-xs font-bold text-white">{{ mix.product }}</div>
            <div class="text-[11px] font-mono text-cyan-300 mt-1">{{ mix.matA }} + {{ mix.matB }}</div>
            <p class="text-[11px] text-gray-300 mt-1.5 leading-relaxed">{{ mix.effect }}</p>
            <div class="mt-2 pt-2 border-t border-slate-800/80 text-[10px] font-mono text-gray-400 flex items-center justify-between">
              <span>mixRecipes.ts 对应:</span>
              <span class="text-emerald-300">{{ mix.portalMirror }}</span>
            </div>
          </button>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-mix-reverse>
          <div class="font-bold text-amber-200 text-sm">📜 mixRecipes.ts 仅有、§2 未收录的 3 条反向映射</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-2">
            <div v-for="r in mixRecipesOnlyThree" :key="r.name" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-white">{{ r.name }}</div>
              <div class="font-mono text-cyan-300">{{ r.itemA }} + {{ r.itemB }}</div>
              <div class="text-gray-300">{{ r.effect }}</div>
              <div class="font-mono text-[10px] text-amber-300">tier {{ r.tier }} · §2 无同名同素材条目</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-300">9.2：这三条来自 mixRecipes.ts，推演台以前只从 §2 卡片做单向对照。本卡只做反向展示，不把它们写成 §2 别名，也不在裁定前删除或改写任一侧。「恢复药」与本卷「回复药」用字是否同一道具仍未裁定，本对照按原文照录。</div>
        </div>

        <!-- 选中禁忌秘方实时战斗突破模拟器 -->
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 grid grid-cols-1 lg:grid-cols-3 gap-4 items-center">
          <div class="space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">受调合目标基础等级 (Lv)</span>
              <span class="font-mono font-bold text-amber-300">Lv.{{ mixSimBaseLv }}</span>
            </div>
            <input aria-label="受调合目标基础等级 (Lv)" id="items-mixSimBaseLv" name="items-mixSimBaseLv" v-model.number="mixSimBaseLv" type="range" min="1" max="99" step="1" class="w-full accent-emerald-400 cursor-pointer" />
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">基础最大 HP / MP</span>
              <span class="font-mono text-cyan-300">{{ mixSimBaseHp }} HP / {{ mixSimBaseMp }} MP</span>
            </div>
            <input aria-label="基础最大 HP / MP" id="items-mixSimBaseHp" name="items-mixSimBaseHp" v-model.number="mixSimBaseHp" type="range" min="1000" max="9999" step="250" class="w-full accent-cyan-400 cursor-pointer" />
          </div>

          <div class="lg:col-span-2 p-3.5 rounded-xl bg-slate-950/90 border border-emerald-500/30 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
            <div class="space-y-1">
              <div class="text-xs font-mono text-emerald-300 font-bold">
                当前激活秘方：{{ currentForbiddenMix.product }} ({{ currentForbiddenMix.matA }} + {{ currentForbiddenMix.matB }})
              </div>
              <div class="text-xs text-gray-300">{{ currentForbiddenMix.simSummary }}</div>
              <div class="text-[11px] font-mono text-amber-300">{{ currentForbiddenMix.ecoNote }}</div>
            </div>
            <div class="grid grid-cols-3 gap-2 shrink-0 text-center">
              <div class="p-2 rounded-lg bg-slate-900 border border-slate-800">
                <div class="text-[10px] text-gray-400">战中生效 Lv</div>
                <div class="text-sm font-black font-mono text-amber-300">Lv.{{ mixSimResult.effectiveLv }}</div>
              </div>
              <div class="p-2 rounded-lg bg-slate-900 border border-slate-800">
                <div class="text-[10px] text-gray-400">战中 HP 上限</div>
                <div class="text-sm font-black font-mono text-emerald-400">{{ mixSimResult.effectiveHp }}</div>
              </div>
              <div class="p-2 rounded-lg bg-slate-900 border border-slate-800">
                <div class="text-[10px] text-gray-400">战中 DEF 倍率</div>
                <div class="text-sm font-black font-mono text-cyan-300">{{ mixSimResult.defMultiplier }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
        <div class="p-3 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-1 text-xs" data-vol05-doc-title-original>
          <div class="font-bold text-violet-300 text-[11px]">📄 VOL.05 文档标题（原文照录）</div>
            <div class="font-bold text-emerald-300 text-sm">05. 神兵矩阵、炼金调合与宏观经济白皮书 (Equipment Matrix, Alchemy &amp; Macro Economy Master Spec)</div>
        </div>
        <div class="p-3 rounded-lg bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol05-mix-notes-original>
          <div class="font-bold text-emerald-300 text-sm">VOL.05 §2 调合引言与表后官网对照说明（原文照录）</div>
          <div class="text-gray-300">药师通过“调合（Mix）”指令，可在战斗中将两件普通道具瞬时融合为逆转战局的生体灵药：</div>
          <div class="space-y-1" data-vol05-mix-table-original>
            <div class="font-bold text-emerald-200 text-[11px]">§2 药师禁忌调合配方矩阵（原文照录）</div>
            <div tabindex="0" class="overflow-x-auto"><table class="m-scroll-table w-full text-left border-collapse text-[11px]">
              <thead><tr class="text-emerald-200 border-b border-slate-700"><th class="py-1 pr-2">调合素材 A</th><th class="py-1 pr-2">调合素材 B</th><th class="py-1 pr-2">产出终极灵药</th><th class="py-1 pr-2">功效与战斗判定机制</th></tr></thead>
              <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">回复药 (Potion)</td><td class="py-1 pr-2">龙之牙 (Dragon Fang)</td><td class="py-1 pr-2">生体龙之灵药</td><td class="py-1 pr-2">单体 HP 上限提升 100%，并瞬时补满全部 HP</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">圣水 (Holy Water)</td><td class="py-1 pr-2">龙之牙 (Dragon Fang)</td><td class="py-1 pr-2">龙之力 (Dragon Power)</td><td class="py-1 pr-2">使目标在战斗中当前等级临时提升 20 级（突破攻防极限）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">凤凰尾羽 (Phoenix Down)</td><td class="py-1 pr-2">圣水 (Holy Water)</td><td class="py-1 pr-2">生命祝福 (Life Shield)</td><td class="py-1 pr-2">复活倒地队员，并赋予“自动复活（Reraise）”状态</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">以太 (Ether)</td><td class="py-1 pr-2">龙之牙 (Dragon Fang)</td><td class="py-1 pr-2">法力超频 (Dragon MP)</td><td class="py-1 pr-2">MP 上限提升 100%，法术 MP 消耗减半，持续整场</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">毒消 (Antidote)</td><td class="py-1 pr-2">龟壳 (Turtle Shell)</td><td class="py-1 pr-2">生铁硬化 (Iron Wall)</td><td class="py-1 pr-2">物理防御力提升 200%，免疫击飞与打退硬直</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">眼药 (Eyedrop)</td><td class="py-1 pr-2">龙之牙 (Dragon Fang)</td><td class="py-1 pr-2">黑暗之光 (Dark Mist)</td><td class="py-1 pr-2">敌全场 80% 概率赋予盲目、沉默与减速三重压制</td></tr>
              </tbody></table></div>
            <div class="text-[10px] text-gray-300">按 VOL.05 §2 配方表原文照录；上方秘方卡与双源对账不改写本表。ECO-C03 仍待策划裁定。</div>
          </div>
          <div class="text-gray-400 italic">官网推演台对照（非引擎运行时、亦不关闭 §7 ECO-C03）见本卷 §9。本节 6 条仍是白皮书配方原文；与 mixRecipes.ts 名称、素材均不同的冲突仍待策划裁定，不得把任一表单方面写成已经统一。</div>
          <div class="text-[10px] text-gray-300">按 VOL.05 §2 表前引言与表后说明原文照录；ECO-C03 仍待策划裁定。</div>
        </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs">
        <div class="font-bold text-lime-300 text-sm">🧪 MIX-F01 / F03 / F04 / F05 / F06 独立效果窗（不改写上方三个数字栏）</div>
        <div class="font-mono text-gray-200">当前激活秘方：{{ currentForbiddenMix.id }} {{ currentForbiddenMix.product }}</div>
        <div v-if="currentForbiddenMix.id === 'MIX-F03'" class="space-y-2">
          <label class="flex items-center gap-2 cursor-pointer"><input id="items-mixFxDown" name="items-mixFxDown" type="checkbox" v-model="mixFxDown" class="accent-lime-400" /><span>目标队员已倒地</span></label>
          <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="mixFxUse">对目标使用</button>
          <div class="font-mono text-gray-200">目标状态：{{ mixFxDown ? '倒地' : '未倒地' }} · 自动复活（Reraise）：{{ mixFxReraise ? '已挂上' : '未挂上' }}</div>
        </div>
        <div v-else-if="currentForbiddenMix.id === 'MIX-F04'" class="space-y-2">
          <div class="flex justify-between"><span class="text-gray-400">示例法术 MP 消耗（展示用输入）</span><span class="font-mono text-cyan-300">{{ mixFxSpellMp }}</span></div>
          <input aria-label="示例法术 MP 消耗（展示用输入）" id="items-mixFxSpellMp" name="items-mixFxSpellMp" v-model.number="mixFxSpellMp" type="range" min="2" max="99" step="1" class="w-full accent-cyan-400 cursor-pointer" />
          <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="mixFxUse">使用法力超频</button>
          <div class="font-mono text-gray-200">MP 上限：{{ mixFxMpOn ? '基础最大 MP ' + mixSimBaseMp + ' 的 2 倍 = ' + (mixSimBaseMp * 2) : mixSimBaseMp }} · 法术 MP 消耗：{{ mixFxMpOn ? mixFxSpellMp + ' 减半 = ' + (mixFxSpellMp / 2) + (mixFxSpellMp % 2 ? '（减半取整方式文档未给出）' : '') : mixFxSpellMp }} · 持续：{{ mixFxMpOn ? '整场' : '未使用' }}</div>
        </div>
        <div v-else-if="currentForbiddenMix.id === 'MIX-F06'" class="space-y-2">
          <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="mixFxUse">对敌全场使用</button>
          <div class="font-mono text-gray-200">{{ mixFxMist ? '对敌全场以 80% 概率附加盲目 + 沉默 + 减速（概率判定，本台不掷随机）' : '尚未使用' }}</div>
        </div>
        <div v-else-if="currentForbiddenMix.id === 'MIX-F01'" class="space-y-2">
          <div class="flex justify-between"><span class="text-gray-400">当前 HP（展示用输入，不超过基础最大 HP）</span><span class="font-mono text-cyan-300">{{ mixFxCurHp }}</span></div>
          <input aria-label="当前 HP（展示用输入，不超过基础最大 HP）" id="items-mixFxCurHp" name="items-mixFxCurHp" v-model.number="mixFxCurHp" type="range" min="1" :max="mixSimBaseHp" step="1" class="w-full accent-cyan-400 cursor-pointer" />
          <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="mixFxUse">使用生体龙之灵药</button>
          <div class="font-mono text-gray-200" data-mix-f01>{{ mixFxF01 ? '单体 HP 上限提升 100%：' + mixSimBaseHp + ' × 2 = ' + (mixSimBaseHp * 2) + '；瞬时补满全部 HP：当前 HP ' + mixFxCurHp + ' → ' + (mixSimBaseHp * 2) : '尚未使用。当前 HP ' + mixFxCurHp + ' / 基础最大 HP ' + mixSimBaseHp }}</div>
        </div>
        <div v-else-if="currentForbiddenMix.id === 'MIX-F05'" class="space-y-2">
          <button type="button" class="px-2 py-0.5 rounded border border-lime-500/50 bg-lime-900/40 text-lime-100 cursor-pointer" @click="mixFxUse">使用生铁硬化</button>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="mixFxKnock('击飞')">受到击飞</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="mixFxKnock('打退硬直')">受到打退硬直</button>
          </div>
          <div class="font-mono text-gray-200" data-mix-f05>{{ mixFxF05Msg || (mixFxF05 ? '生铁硬化生效：物理防御力提升 200%，免疫击飞与打退硬直' : '尚未使用') }}</div>
        </div>
        <div v-else class="text-gray-400">请在上方选择 MIX-F01、MIX-F03、MIX-F04、MIX-F05 或 MIX-F06。F02 仍由三个数字栏显示。</div>
        <div v-if="mixFxMsg" class="font-mono text-lime-200">{{ mixFxMsg }}</div>
        <div class="text-[10px] text-gray-300">效果文字取自 §2 与本页 simSummary。基础最大 MP 沿用上方只读换算，该换算只存在于推演台。展示台不是调合运行时。</div>
      </div>

      <!-- 2. VOL.04 §4 青魔道士 30 大青魔法黄金三法则习得验证器 & 黑冲击 Lv/2 -> 5级即死连携台 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
        <div class="p-4 sm:p-5 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-4">
          <div class="flex items-center justify-between gap-2">
            <div>
              <h3 class="text-sm sm:text-base font-bold text-cyan-300 flex items-center gap-2">
                <span>📘</span> VOL.04 §4.1 青魔法研习三大金科玉律验证器（§4.2 精选 {{ blueMagicCoreSpells.length }} 门）
              </h3>
              <p class="text-xs text-gray-400 mt-0.5">
                验证「装备学习的队员亲身受击 + 当前行动结算后存活 + 辅助类须魔兽使【操纵】诱导」三条规则。
              </p>
            </div>
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-[10px] font-bold">
              BLUE MAGIC 3-RULE GATE
            </span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2">
            <button :aria-pressed="selectedBlueSpellId === spell.id"
              v-for="spell in blueMagicCoreSpells"
              :key="spell.id"
              type="button"
              class="text-left p-2.5 rounded-lg border transition-all"
              :class="selectedBlueSpellId === spell.id
                ? 'bg-cyan-950/60 border-cyan-400 text-white'
                : 'bg-slate-900/75 border-slate-800 text-gray-300 hover:border-cyan-500/40'"
              @click="selectedBlueSpellId = spell.id"
            >
              <div class="flex items-center justify-between text-[11px] font-mono">
                <span class="text-cyan-300 font-bold">{{ spell.id }} · {{ spell.name }}</span>
                <span :class="spell.requiresControl ? 'text-amber-300' : 'text-emerald-300'">
                  {{ spell.requiresControl ? '需【操纵】诱导' : '常规受击习得' }}
                </span>
              </div>
              <div class="text-[11px] text-gray-400 mt-1">类别：{{ spell.monsterSource }}</div>
              <div class="text-[11px] text-gray-200 mt-0.5">{{ spell.effect }}</div>
            </button>
          </div>

          <!-- 三黄金法则开关验证 -->
          <div class="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-2.5">
            <div class="text-xs font-bold text-white">研习条件开关：</div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
              <label class="flex items-center gap-2 p-2 rounded bg-slate-950 border border-slate-800 cursor-pointer">
                <input id="items-blueRuleEquipped" name="items-blueRuleEquipped" v-model="blueRuleEquipped" type="checkbox" class="accent-cyan-400" />
                <span>① 受击队员装备【学习】</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded bg-slate-950 border border-slate-800 cursor-pointer">
                <input id="items-blueRuleHitBySkill" name="items-blueRuleHitBySkill" v-model="blueRuleHitBySkill" type="checkbox" class="accent-cyan-400" />
                <span>② 被该法术亲身命中</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded bg-slate-950 border border-slate-800 cursor-pointer">
                <input id="items-blueRuleSurvived" name="items-blueRuleSurvived" v-model="blueRuleSurvived" type="checkbox" class="accent-cyan-400" />
                <span>③ 当前行动结算后存活</span>
              </label>
              <label class="flex items-center gap-2 p-2 rounded bg-slate-950 border border-slate-800 cursor-pointer">
                <input id="items-blueRuleBeastControl" name="items-blueRuleBeastControl" v-model="blueRuleBeastControl" type="checkbox" class="accent-amber-400" />
                <span>④ 魔兽使【操纵】诱导施放</span>
              </label>
            </div>
            <div
              class="p-2.5 rounded-lg border text-xs font-mono"
              :class="blueLearnValidation.ok
                ? 'bg-emerald-950/50 border-emerald-500/40 text-emerald-300'
                : 'bg-rose-950/50 border-rose-500/40 text-rose-300'"
            >
              {{ blueLearnValidation.message }}
            </div>
          </div>
        </div>

        <!-- 黑冲击 Lv/2 -> 5级即死 跨职业逃课连携推演器 -->
        <div class="p-4 sm:p-5 rounded-xl bg-slate-950/85 border border-purple-500/30 space-y-4">
          <div class="flex items-center justify-between gap-2">
            <div>
              <h3 class="text-sm sm:text-base font-bold text-purple-300 flex items-center gap-2">
                <span>💀</span> VOL.04 §4.2 等级操控：【黑之冲击 → 等级5即死】推演器
              </h3>
              <p class="text-xs text-gray-400 mt-0.5">
                模拟【黑之冲击】将目标等级减半（推演中向下取整）、药师【龙之力】使等级 +20 后，是否踏入 <code class="text-purple-300">Lv % 5 === 0</code> 必死阈值。
              </p>
            </div>
            <span class="px-2 py-0.5 rounded bg-purple-500/20 text-purple-300 font-mono text-[10px] font-bold">
              LV MANIPULATION COMBO
            </span>
          </div>

          <div class="space-y-3 p-3.5 rounded-xl bg-slate-900/90 border border-slate-800">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300">敌方 Boss / 精英怪初始等级 (Initial Lv)</span>
              <span class="font-mono font-bold text-purple-300">Lv.{{ blueComboEnemyLv }}</span>
            </div>
            <input aria-label="敌方 Boss / 精英怪初始等级 (Initial Lv)" id="items-blueComboEnemyLv" name="items-blueComboEnemyLv" v-model.number="blueComboEnemyLv" type="range" min="10" max="99" step="1" class="w-full accent-purple-400 cursor-pointer" />

            <div class="grid grid-cols-2 gap-2">
              <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-[11px] text-gray-400 mb-1">【黑之冲击】减半次数 (0~3次)</div>
                <div class="flex items-center gap-1.5">
                  <button :aria-pressed="blueComboBlackShockCount === cnt"
                    v-for="cnt in [0, 1, 2, 3]"
                    :key="cnt"
                    type="button"
                    class="px-2.5 py-1 rounded text-xs font-mono border"
                    :class="blueComboBlackShockCount === cnt
                      ? 'bg-purple-500/25 border-purple-400 text-purple-200 font-bold'
                      : 'bg-slate-900 border-slate-800 text-gray-400'"
                    @click="blueComboBlackShockCount = cnt"
                  >
                    {{ cnt }}次
                  </button>
                </div>
              </div>
              <div class="p-2.5 rounded-lg bg-slate-950 border border-slate-800">
                <div class="text-[11px] text-gray-400 mb-1">药师【龙之力】(+20 Lv/次)</div>
                <div class="flex items-center gap-1.5">
                  <button :aria-pressed="blueComboDragonPowerCount === cnt"
                    v-for="cnt in [0, 1, 2]"
                    :key="cnt"
                    type="button"
                    class="px-2.5 py-1 rounded text-xs font-mono border"
                    :class="blueComboDragonPowerCount === cnt
                      ? 'bg-emerald-500/25 border-emerald-400 text-emerald-200 font-bold'
                      : 'bg-slate-900 border-slate-800 text-gray-400'"
                    @click="blueComboDragonPowerCount = cnt"
                  >
                    +{{ cnt * 20 }} Lv
                  </button>
                </div>
              </div>
            </div>

            <div class="p-3.5 rounded-xl bg-slate-950 border border-purple-500/30 space-y-2">
              <div class="flex items-center justify-between text-xs font-mono">
                <span class="text-gray-400">等级演变轨迹：</span>
                <span class="text-cyan-300 font-bold">{{ blueComboResult.chainText }}</span>
              </div>
              <div class="flex items-center justify-between text-xs font-mono">
                <span class="text-gray-400">最终判定等级：</span>
                <span class="text-base font-black text-white">Lv.{{ blueComboResult.finalLv }} (Lv mod 5 = {{ blueComboResult.finalLv % 5 }})</span>
              </div>
              <div
                class="p-2.5 rounded-lg border text-xs font-mono font-bold"
                :class="blueComboResult.level5DeathHit
                  ? 'bg-emerald-950/60 border-emerald-500/40 text-emerald-300'
                  : 'bg-amber-950/50 border-amber-500/40 text-amber-300'"
              >
                {{ blueComboResult.verdict }}
              </div>
            </div>
          </div>
        </div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol05-portal-section9-original>
          <div class="font-bold text-cyan-100 text-[11px]">9. 门户站点对照：禁忌调合双源账本与战中推演台（非引擎运行时）</div>
          <div class="text-gray-400 italic"><strong class="text-gray-100">口径必须分开</strong>：本节只记录官网文档站已交付的<strong class="text-gray-100">规则对照与数值推演台</strong>，用于展示本卷 §2 六条禁忌调合、以及它们与站点数据源 src/vble/config/mixRecipes.ts 的差异。它<strong class="text-gray-100">不是</strong>战斗引擎中的调合运行时，也<strong class="text-gray-100">不得</strong>被读成已经关闭 §7 <strong class="text-gray-100">ECO-C03</strong>（该冲突仍待策划裁定「合并为一张权威配方表」）。</div>
          <div class="text-gray-300 leading-relaxed">同页另有更早的「药剂师调合大典 / 即时调合反应炉」等工坊，其配方与个别「Lv.255」等表述<strong class="text-gray-100">不属于</strong>本条 §2 合同对照；读者应以锚点 vol04-vol05-alchemy-bluemagic-studio 为准，勿与那些旧工坊混读。</div>
          <div class="font-bold text-cyan-100 text-[11px]">9.1 已实现（官网推演台，v2.2.375，并经 v2.2.377 按原文校正）</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：道具与炼金页 /vble/items#vol04-vol05-alchemy-bluemagic-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/ItemsView.vue（常量 vol05ForbiddenMixes / mixSimResult）</li>
            <li><strong class="text-gray-100">站点对照源</strong>：src/vble/config/mixRecipes.ts（6 条，与 §2 名称、素材均不同，见 ECO-C03）</li>
            <li><strong class="text-gray-100">发布记录</strong>：站点更新日志 v2.2.375（2026-11-07）首次交付；v2.2.377 按本卷 §2 原文校正效果文案，并去掉无出处的 Lv.255、19,998 上限等表述</li>
          </ul>
          <div class="text-gray-300 leading-relaxed">推演台以白皮书 §2 为卡片主数据，逐条标注与 mixRecipes.ts 的关系，<strong class="text-gray-100">不擅自合并两表</strong>：</div>
          <div tabindex="0" class="overflow-x-auto"><table class="m-scroll-table w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">推演台编号</th><th class="py-1 pr-2">白皮书 §2 产出</th><th class="py-1 pr-2">素材 A + B（与 §2 一致）</th><th class="py-1 pr-2">官网对站点源的标注</th><th class="py-1 pr-2">点击后实际改写的数字</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F01</td><td class="py-1 pr-2">生体龙之灵药</td><td class="py-1 pr-2">回复药 + 龙之牙</td><td class="py-1 pr-2">近似：巨人之药（巨人之血 + 圣水）；效果相近，名称与素材不同，待合并</td><td class="py-1 pr-2">战中 HP 上限 = 基础最大 HP × 2</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F02</td><td class="py-1 pr-2">龙之力 (Dragon Power)</td><td class="py-1 pr-2">圣水 + 龙之牙</td><td class="py-1 pr-2">站点无对应条目</td><td class="py-1 pr-2">战中生效 Lv = 基础等级 + 20</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F03</td><td class="py-1 pr-2">生命祝福 (Life Shield)</td><td class="py-1 pr-2">凤凰尾羽 + 圣水</td><td class="py-1 pr-2">近似：诸神护佑药剂（万灵药 + 凤凰尾羽）；同为复活系，但效果与素材不同</td><td class="py-1 pr-2">三个数字栏不改写，只保留文案：「复活倒地队员并挂上自动复活」</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F04</td><td class="py-1 pr-2">法力超频 (Dragon MP)</td><td class="py-1 pr-2">以太 + 龙之牙</td><td class="py-1 pr-2">站点无对应条目</td><td class="py-1 pr-2">三个数字栏不改写，只保留文案：「MP 上限翻倍、法术 MP 消耗减半，持续整场」</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F05</td><td class="py-1 pr-2">生铁硬化 (Iron Wall)</td><td class="py-1 pr-2">毒消 + 龟壳</td><td class="py-1 pr-2">站点无对应条目</td><td class="py-1 pr-2">战中 DEF 倍率显示为 3.00x (+200%)</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">MIX-F06</td><td class="py-1 pr-2">黑暗之光 (Dark Mist)</td><td class="py-1 pr-2">眼药 + 龙之牙</td><td class="py-1 pr-2">近似：暗影死神毒雾（毒眼泪 + 黑暗之粉；致盲 / 猛毒 / 沉默，与本条不同）</td><td class="py-1 pr-2">三个数字栏不改写，只保留文案：敌全场 80% 盲目 + 沉默 + 减速</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">滑动控件与显示范围（以校正后源码为准，不是白皮书公式）：</div>
          <div tabindex="0" class="overflow-x-auto"><table class="m-scroll-table m-scroll-controls w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">控件 / 显示</th><th class="py-1 pr-2">源码行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">受调合目标基础等级</td><td class="py-1 pr-2">滑杆 1～99，默认 52</td><td class="py-1 pr-2">仅 MIX-F02 在显示上 +20；<strong class="text-gray-100">没有</strong> Lv.255 上限</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">基础最大 HP</td><td class="py-1 pr-2">滑杆 min=1,000、属性 max=9,999、步进 250，默认 6,500</td><td class="py-1 pr-2">仅 MIX-F01 在显示上 ×2。步进格子最右为 9,750（翻倍显示 19,500）。9,999 不在 1,000+250n 格子上，因而 19,998 不是默认可复现输入；即便个别浏览器把端点拖到 9,999，也只是「当前值×2」的显示，<strong class="text-gray-100">不是</strong>白皮书规定的 HP 上限。滑杆不能低于 1,000</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">基础最大 MP</td><td class="py-1 pr-2">Math.round(基础最大 HP × 0.14)，只读</td><td class="py-1 pr-2">该 0.14 换算只存在于推演台，本卷未给出此公式，不得写成合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">三个结果栏</td><td class="py-1 pr-2">战中生效 Lv、战中 HP 上限、战中 DEF 倍率</td><td class="py-1 pr-2">只对 F01 / F02 / F05 改数字；F03 / F04 / F06 的复活、MP 减半、80% 三重压制等效果目前只有文案，没有独立数值窗。现于模拟器下方加独立效果窗：「对目标使用」在目标倒地时复活并挂上自动复活；F04 显示 MP 上限为基础最大 MP 的 2 倍、示例法术消耗减半、持续整场（奇数减半的取整方式不裁定）；F06 显示对敌全场 80% 概率附加盲目 + 沉默 + 减速，不掷随机。上方三个数字栏不改写</td></tr>
            </tbody>
          </table></div>
          <div class="text-gray-300 leading-relaxed">同页该工坊后半还有 VOL.04 §4 青魔法研习验证器与「黑之冲击 ÷2 × 龙之力 +20 → 等级5即死」推演，合同正文在《04_JOB_SYSTEM.md》，不在本卷展开，以免两卷重复维护。</div>
          <div class="font-bold text-cyan-100 text-[11px]">9.2 未纳入本推演台或仍待裁定（勿当成官网已可玩或已经统一口径）</div>
          <div tabindex="0" class="overflow-x-auto"><table class="m-scroll-table w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">条款或对象</th><th class="py-1 pr-2">权威出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">将 §2 与 mixRecipes.ts 合并为一张权威配方表</td><td class="py-1 pr-2">§7 ECO-C03</td><td class="py-1 pr-2"><strong class="text-gray-100">仍待策划裁定</strong>。推演台只展示差异，不关闭清单；ECO-AC-06 仍要求全部冲突关闭前不发布经济数值版本</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">站点源其余 3 条：圣水炸弹（圣水 + 以太）、龙之吐息（龙之牙 + 烈火之卷）、生命灵药（恢复药 + 以太）</td><td class="py-1 pr-2">mixRecipes.ts</td><td class="py-1 pr-2">推演台卡片未做反向映射；不得把它们写成 §2 的别名，也不得在裁定前删除或改写任一侧。现于 §2 六卡矩阵下方加反向映射三卡：名称、素材、效果与 tier 按 mixRecipes.ts 原文照录，并标注 §2 无同名同素材条目</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">「恢复药」与本卷「回复药」用字是否同一道具</td><td class="py-1 pr-2">站点生命灵药 vs §2 回复药</td><td class="py-1 pr-2">未裁定，本对照只按原文照录</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">生体龙之灵药「瞬时补满全部 HP」、生命祝福的复活 / Reraise、法力超频的 MP 上限与消耗减半、黑暗之光 80% 判定、生铁硬化的免疫击飞 / 打退硬直</td><td class="py-1 pr-2">§2 功效栏</td><td class="py-1 pr-2">官网目前主要是文案对照；数字栏只覆盖 HP 上限翻倍、等级 +20、物防 3.00x。现于独立效果窗补上 MIX-F01：当前 HP 滑杆 +「使用生体龙之灵药」后显示上限翻倍并瞬时补满；MIX-F05：「使用生铁硬化」后「受到击飞 / 打退硬直」显示免疫。F03 / F04 / F06 已有独立效果窗。展示台不改写上方三个数字栏</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">战斗中实际消耗两件素材、成功率、持续回合、能否对敌人施放等战斗时序</td><td class="py-1 pr-2">本卷未另给引擎合同；§2 只写「战斗中将两件普通道具瞬时融合」</td><td class="py-1 pr-2">官网推演台无背包扣减与战斗时序</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页更早调合工坊中的 Lv.255、其他配方名与「即时反应炉」演示</td><td class="py-1 pr-2">ItemsView.vue 其他区块</td><td class="py-1 pr-2">不属于本条 §2 对照，不在此追认或改写</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">9.3 门户推演验收对照</div>
          <div tabindex="0" class="overflow-x-auto"><table class="m-scroll-table w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网推演台，而非引擎，亦不视为关闭 ECO-C03）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-01</td><td class="py-1 pr-2">六条 §2 配方名称、素材、效果与白皮书一致</td><td class="py-1 pr-2">六张卡片分别显示生体龙之灵药、龙之力、生命祝福、法力超频、生铁硬化、黑暗之光，素材与功效可对上 §2 表</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-02</td><td class="py-1 pr-2">双源差异被显式标出且保持「待合并」</td><td class="py-1 pr-2">横幅写明两边各 6 条、名称与素材不同、待合并；F02 / F04 / F05 标注站点无对应；F01 / F03 / F06 标注近似但素材或效果不同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-03</td><td class="py-1 pr-2">生体龙之灵药只把 HP 上限翻倍显示</td><td class="py-1 pr-2">默认基础 6,500 时，战中 HP 上限显示 13,000；切换到其他秘方后回到 6,500</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-04</td><td class="py-1 pr-2">龙之力只把战中等级 +20</td><td class="py-1 pr-2">默认基础 Lv.52 时，生效等级为 72；不是 255，也没有截断到 99</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-05</td><td class="py-1 pr-2">生铁硬化显示 3.00x（+200%）</td><td class="py-1 pr-2">选中 MIX-F05 时 DEF 栏为 3.00x (+200%)，其余秘方为 1.00x (基准)</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-06</td><td class="py-1 pr-2">无出处上限不得作为合同出现</td><td class="py-1 pr-2">等级滑杆 1～99。HP 滑杆 min=1,000、步进 250，默认 6,500（F01 显示 13,000）；步进最右为 9,750（翻倍 19,500）。属性虽写 max=9,999，但该值不在格子上，不得把 9,999 或 19,998 写成可稳定复现的输入，更不能当成白皮书上限</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-300">按 VOL.05 §9 原文照录；门户对照说明，展示不代表验收已通过。ECO-C01～C04 仍待裁定。</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { vControlLabel } from '@/vble/utils/controlLabel'
import type { Directive } from 'vue'
import { onUnmounted } from 'vue'

let isItemsUnmounted = false
const pendingTimeouts = new Set<ReturnType<typeof setTimeout>>()
const scheduleTimeout = (fn: () => void, ms: number) => {
  const id = setTimeout(() => {
    pendingTimeouts.delete(id)
    if (!isItemsUnmounted) fn()
  }, ms)
  pendingTimeouts.add(id)
  return id
}
const waitMs = (ms: number) => new Promise<boolean>((resolve) => {
  const id = setTimeout(() => {
    pendingTimeouts.delete(id)
    resolve(!isItemsUnmounted)
  }, ms)
  pendingTimeouts.add(id)
})
onUnmounted(() => {
  isItemsUnmounted = true
  pendingTimeouts.forEach(id => clearTimeout(id))
  pendingTimeouts.clear()
})

import { useGameStore } from '../stores/gameStore'
import { usePagination } from '@/composables/usePagination'
import { getGodotNoticesByListPath } from '../config/godotNoticesConfig'
import { mixRecipes } from '../config/mixRecipes'
const mixRecipesOnlyThree = mixRecipes.filter(r => ['圣水炸弹 (Holy Water Bomb)', '龙之吐息 (Dragon Breath)', '生命灵药 (Elixir Mix)'].includes(r.name))

import { useMessage } from 'naive-ui'
import '@/vble/styles/core-interactions.css'

const itemsGodotNotices = getGodotNoticesByListPath('/vble/items')
const message = useMessage()

const gameStore = useGameStore()
const activeTab = ref<'items' | 'armors' | 'magic' | 'alchemy' | 'reforge'>('items')

const { width: windowWidth } = useWindowSize()
const isMobile = computed(() => windowWidth.value < 640)

const items = computed(() => gameStore.db.items || [])
const armors = computed(() => gameStore.db.armors || [])
const magics = computed(() => gameStore.db.magic || [])

const tabOptions = computed(() => [
  { id: 'items' as const, name: '道具与消耗品', icon: '🧪', count: items.value.length },
  { id: 'armors' as const, name: '防具与头饰', icon: '🛡️', count: armors.value.length },
  { id: 'magic' as const, name: '魔法与咒术', icon: '✨', count: magics.value.length },
  { id: 'alchemy' as const, name: '药剂调合与秘药炼成', icon: '⚗️', count: alchemyRecipes.length },
  { id: 'reforge' as const, name: '太古神兵碎片重铸与黑市', icon: '🔮', count: 12 }
])

// 模拟队伍状态与显式目标切换 (对齐 D09 item_page_target_switch)
interface SimPartyMember {
  id: string
  name: string
  job: string
  level: number
  currentHp: number
  maxHp: number
  currentMp: number
  maxMp: number
  status: string
}

const partyMembers = ref<SimPartyMember[]>([
  { id: 'bartz', name: '巴兹 (Bartz)', job: '骑士', level: 38, currentHp: 650, maxHp: 1800, currentMp: 90, maxMp: 120, status: '正常' },
  { id: 'lenna', name: '蕾娜 (Lenna)', job: '白魔道士', level: 38, currentHp: 420, maxHp: 1350, currentMp: 35, maxMp: 280, status: '沉默' },
  { id: 'galuf', name: '加拉夫 (Galuf)', job: '武僧', level: 38, currentHp: 1200, maxHp: 2100, currentMp: 60, maxMp: 80, status: '正常' },
  { id: 'faris', name: '法里斯 (Faris)', job: '忍者', level: 38, currentHp: 310, maxHp: 1520, currentMp: 110, maxMp: 160, status: '中毒' },
  { id: 'sarah', name: '塞拉 (Sarah)', job: '公主/学者', level: 38, currentHp: 280, maxHp: 1200, currentMp: 200, maxMp: 250, status: '正常' }
])

const selectedTargetMember = ref<SimPartyMember>(partyMembers.value[0])

interface SimInventoryItem {
  id: number
  name: string
  effect: string
  count: number
  healHp?: number
  healMp?: number
  cureStatus?: string
  targetAll?: boolean
}

const inventorySimList = ref<SimInventoryItem[]>([
  { id: 1, name: '恢复药 (Potion)', effect: '恢复单体 500 HP', count: 9, healHp: 500 },
  { id: 2, name: '高級恢复药 (Hi-Potion)', effect: '恢复单体 1500 HP', count: 4, healHp: 1500 },
  { id: 3, name: '圣灵药 (Elixir)', effect: '恢复单体全满 HP 与 MP', count: 2, healHp: 9999, healMp: 9999 },
  { id: 4, name: '以太药 (Ether)', effect: '恢复单体 100 MP', count: 5, healMp: 100 },
  { id: 5, name: '解毒剂 (Antidote)', effect: '解除单体中毒异常', count: 6, cureStatus: '中毒' },
  { id: 6, name: '回音草 (Echo Herbs)', effect: '解除单体沉默异常', count: 3, cureStatus: '沉默' },
  { id: 7, name: '万能药 (Remedy)', effect: '解除单体全部负面状态', count: 3, cureStatus: 'ALL' },
  { id: 8, name: '野营帐篷 (Tent)', effect: '大地图全队回复 1000 HP & 100 MP', count: 2, healHp: 1000, healMp: 100, targetAll: true }
])

const selectedSimItem = ref<SimInventoryItem>(inventorySimList.value[0])
const usageNotice = ref('')

const applySimItemUse = () => {
  const item = selectedSimItem.value
  if (item.count <= 0) return

  item.count -= 1

  if (item.targetAll) {
    // 全体生效
    partyMembers.value.forEach(m => {
      if (item.healHp) m.currentHp = Math.min(m.maxHp, m.currentHp + item.healHp)
      if (item.healMp) m.currentMp = Math.min(m.maxMp, m.currentMp + item.healMp)
    })
    usageNotice.value = `✅ 对全队使用了【${item.name}】，全员恢复生命与魔力！`
  } else {
    // 显式目标生效
    const target = selectedTargetMember.value
    let detail = ''
    if (item.healHp) {
      const prev = target.currentHp
      target.currentHp = Math.min(target.maxHp, target.currentHp + item.healHp)
      detail += `+${target.currentHp - prev} HP `
    }
    if (item.healMp) {
      const prev = target.currentMp
      target.currentMp = Math.min(target.maxMp, target.currentMp + item.healMp)
      detail += `+${target.currentMp - prev} MP `
    }
    if (item.cureStatus) {
      if (item.cureStatus === 'ALL' || item.cureStatus === target.status) {
        target.status = '正常'
        detail += '净化异常状态 '
      }
    }
    usageNotice.value = `✅ 对【${target.name}】使用了【${item.name}】（扣除1个）：${detail}`
  }

  scheduleTimeout(() => {
    usageNotice.value = ''
  }, 4000)
}

const resetPartyState = () => {
  partyMembers.value = [
    { id: 'bartz', name: '巴兹 (Bartz)', job: '骑士', level: 38, currentHp: 650, maxHp: 1800, currentMp: 90, maxMp: 120, status: '正常' },
    { id: 'lenna', name: '蕾娜 (Lenna)', job: '白魔道士', level: 38, currentHp: 420, maxHp: 1350, currentMp: 35, maxMp: 280, status: '沉默' },
    { id: 'galuf', name: '加拉夫 (Galuf)', job: '武僧', level: 38, currentHp: 1200, maxHp: 2100, currentMp: 60, maxMp: 80, status: '正常' },
    { id: 'faris', name: '法里斯 (Faris)', job: '忍者', level: 38, currentHp: 310, maxHp: 1520, currentMp: 110, maxMp: 160, status: '中毒' },
    { id: 'sarah', name: '塞拉 (Sarah)', job: '公主/学者', level: 38, currentHp: 280, maxHp: 1200, currentMp: 200, maxMp: 250, status: '正常' }
  ]
  inventorySimList.value = [
    { id: 1, name: '恢复药 (Potion)', effect: '恢复单体 500 HP', count: 9, healHp: 500 },
    { id: 2, name: '高級恢复药 (Hi-Potion)', effect: '恢复单体 1500 HP', count: 4, healHp: 1500 },
    { id: 3, name: '圣灵药 (Elixir)', effect: '恢复单体全满 HP 与 MP', count: 2, healHp: 9999, healMp: 9999 },
    { id: 4, name: '以太药 (Ether)', effect: '恢复单体 100 MP', count: 5, healMp: 100 },
    { id: 5, name: '解毒剂 (Antidote)', effect: '解除单体中毒异常', count: 6, cureStatus: '中毒' },
    { id: 6, name: '回音草 (Echo Herbs)', effect: '解除单体沉默异常', count: 3, cureStatus: '沉默' },
    { id: 7, name: '万能药 (Remedy)', effect: '解除单体全部负面状态', count: 3, cureStatus: 'ALL' },
    { id: 8, name: '野营帐篷 (Tent)', effect: '大地图全队回复 1000 HP & 100 MP', count: 2, healHp: 1000, healMp: 100, targetAll: true }
  ]
  selectedSimItem.value = inventorySimList.value[0]
  selectedTargetMember.value = partyMembers.value[0]
  usageNotice.value = '已重置队伍生命值、负面异常与随身背包道具库存。'
}

const currentList = computed<Record<string, any>[]>(() => {
  if (activeTab.value === 'items') return items.value
  if (activeTab.value === 'armors') return armors.value
  return magics.value
})

const {
  currentPage,
  pageSize,
  paginatedList,
  resetPage,
  handlePageChange,
  handlePageSizeChange
} = usePagination<Record<string, any>>(currentList, { pageSize: 9 })

// simple 输入未开放 input-props；局部指令在挂载和响应式切换后补到实际输入。
const labelSimplePageInput = (container: HTMLElement) => {
  container.querySelector<HTMLInputElement>('.n-pagination--simple input')
    ?.setAttribute('aria-label', '道具目录当前页')
}
const vSimplePageLabel: Directive<HTMLElement> = {
  mounted: labelSimplePageInput,
  updated: labelSimplePageInput
}

// 只记录同一次键盘原生点击；鼠标与普通页码更新继续使用原焦点行为。
let simplePaginationActivation: { event: MouseEvent; button: HTMLButtonElement; page: number } | null = null
const captureSimplePaginationActivation = (event: MouseEvent) => {
  simplePaginationActivation = null
  const button = event.target instanceof Element ? event.target.closest('button.items-pagination-control') : null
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
  // Naive 完成翻页且 Vue 更新禁用状态后，仅补救边界按钮失焦到 BODY 的情况。
  void nextTick(() => {
    const { button } = activation
    if (!isMobile.value || !button.isConnected || !button.disabled) return
    if (document.activeElement !== button && document.activeElement !== document.body) return
    container.querySelector<HTMLInputElement>('.n-pagination--simple input')?.focus({ preventScroll: true })
  })
}

watch(activeTab, () => {
  resetPage()
})

// ================= 药剂师调合与秘药炼成系统 (Chemist Mix Studio) =================
interface AlchemyIngredient {
  id: string
  name: string
  icon: string
  desc: string
}

interface AlchemyRecipe {
  name: string
  icon: string
  ingA: string
  ingB: string
  category: '破限增益' | '神圣净化' | '毁灭打击' | '逆转控制'
  tagType: 'success' | 'warning' | 'error' | 'info'
  effect: string
  tactics: string
}

const alchemyIngredients: AlchemyIngredient[] = [
  { id: 'potion', name: '恢复药', icon: '🧪', desc: '基础伤口愈合药液' },
  { id: 'hi_potion', name: '高级恢复药', icon: '⚗️', desc: '精炼高浓度生命原液' },
  { id: 'ether', name: '以太药', icon: '💧', desc: '提纯精神魔力萃取物' },
  { id: 'elixir', name: '圣灵药', icon: '🌟', desc: '神圣全满完全复原灵液' },
  { id: 'phoenix_down', name: '凤凰尾羽', icon: '🪶', desc: '不死鸟之翼，复活之源' },
  { id: 'holy_water', name: '圣水', icon: '✝️', desc: '祝圣圣光净水，破除尸鬼' },
  { id: 'dragon_fang', name: '龙之牙', icon: '🐲', desc: '太古真龙锐齿，蕴含龙血狂力' },
  { id: 'dark_matter', name: '暗之物质', icon: '🌑', desc: '次元裂隙虚无凝结暗核' }
]

const selectedIngA = ref<AlchemyIngredient>(alchemyIngredients[6]) // 龙之牙
const selectedIngB = ref<AlchemyIngredient>(alchemyIngredients[3]) // 圣灵药
const mixNotice = ref('')
const recipeFilter = ref('全部')

const alchemyRecipes: AlchemyRecipe[] = [
  {
    name: '巨人之药 (Giant\'s Drink)',
    icon: '🍷',
    ingA: '圣灵药',
    ingB: '龙之牙',
    category: '破限增益',
    tagType: 'success',
    effect: '战斗内目标最大生命上限立即翻倍 (2.0x)，最高可突破至 9999 HP 并补满生命。',
    tactics: '挑战欧米茄与神龙波动炮必用！使脆皮法系角色也能承受全屏万额毁灭打击。'
  },
  {
    name: '龙之力量 (Dragon Power)',
    icon: '🐉',
    ingA: '圣水',
    ingB: '龙之牙',
    category: '破限增益',
    tagType: 'success',
    effect: '目标战斗内实时等级瞬间提升 +20 级，无上限叠加上限至 Lv.255。',
    tactics: '极大提升物理倍率与魔法防御，使 5 级即死与各种等级魔法判定产生战术位移。'
  },
  {
    name: '祝福之吻 (Blessed Kiss)',
    icon: '💋',
    ingA: '圣水',
    ingB: '圣水',
    category: '破限增益',
    tagType: 'warning',
    effect: '赋予目标【狂暴 (Berserk)】+【加速 (Haste)】+【分身 (Image)】，攻击力暴增 150%。',
    tactics: '二刀流狂战士极致输出神药；若对首领投掷可强行覆写其 AI 为纯平 A。'
  },
  {
    name: '暗黑吐息 (Shadow Flare)',
    icon: '🌑',
    ingA: '暗之物质',
    ingB: '暗之物质',
    category: '毁灭打击',
    tagType: 'error',
    effect: '凝聚虚无核心暗核，对敌方全体造成无视物理与魔法防御的 9999 点固定暗黑创伤。',
    tactics: '清场杂兵群与破除高抗性盾甲敌人的终极核爆手段。'
  },
  {
    name: '暗黑灵药 (Dark Elixir)',
    icon: '☠️',
    ingA: '暗之物质',
    ingB: '凤凰尾羽',
    category: '逆转控制',
    tagType: 'error',
    effect: '目标生命值与魔法值瞬间被虚无抽离，强制降至 1 HP / 1 MP。',
    tactics: '若对某些无不死属性的强韧怪使用，可一击使其濒临死亡直接补刀斩杀。'
  },
  {
    name: '复生圣泉 (Resurrection)',
    icon: '🕊️',
    ingA: '凤凰尾羽',
    ingB: '恢复药',
    category: '神圣净化',
    tagType: 'info',
    effect: '复活阵亡目标，并立即恢复 100% 最大生命值与全部负面状态净化。',
    tactics: '完美替代白魔法复活术，且不需要消耗任何 MP，由药剂师极速出手。'
  },
  {
    name: '龙之防御 (Dragon Armor)',
    icon: '🛡️',
    ingA: '以太药',
    ingB: '龙之牙',
    category: '破限增益',
    tagType: 'success',
    effect: '赋予目标火、冰、雷全元素属性 50% 伤害抗性，并附加物防 +20。',
    tactics: '针对三龙群与元素吐息类首领的坚实屏障。'
  },
  {
    name: '生机药饮 (Life Water)',
    icon: '💧',
    ingA: '高级恢复药',
    ingB: '圣水',
    category: '神圣净化',
    tagType: 'info',
    effect: '恢复目标 1000 HP，并赋予【持续缓回 (Regen)】与石化/毒素免疫。',
    tactics: '持久消耗战中维持前排肉盾血线健康的低耗稳健良方。'
  },
  {
    name: '破甲腐蚀液 (Acid Tonic)',
    icon: '🧪',
    ingA: '暗之物质',
    ingB: '恢复药',
    category: '毁灭打击',
    tagType: 'error',
    effect: '对敌单体造成腐蚀，永久削减其 50% 物理护甲与魔法防御，附带猛毒。',
    tactics: '破防金刚龟与高甲机械守卫的特效开场手段。'
  },
  {
    name: '圣灵甘露 (Panacea Elixir)',
    icon: '✨',
    ingA: '圣灵药',
    ingB: '高级恢复药',
    category: '神圣净化',
    tagType: 'info',
    effect: '恢复单体 9999 HP 并解除除战斗不能外的一切负面异常。',
    tactics: '单体绝境完全挽回王牌。'
  },
  {
    name: '龙之吐息 (Dragon Breath)',
    icon: '🔥',
    ingA: '高级恢复药',
    ingB: '龙之牙',
    category: '毁灭打击',
    tagType: 'error',
    effect: '喷射龙炎，对敌方全体造成当前生命值等额的火+无属性真实穿透创伤。',
    tactics: '肉盾血量越厚伤害越高，配合巨人之药可打出破限全屏爆发。'
  },
  {
    name: '以太爆发 (Ether Storm)',
    icon: '⚡',
    ingA: '以太药',
    ingB: '圣灵药',
    category: '破限增益',
    tagType: 'success',
    effect: '瞬间为全队同伴恢复 250 点 MP，无溢出浪费。',
    tactics: '法系狂轰连发后的全队充能法宝。'
  }
]

const filteredRecipes = computed(() => {
  if (recipeFilter.value === '全部') return alchemyRecipes
  return alchemyRecipes.filter(r => r.category === recipeFilter.value)
})

// 根据两个原料计算实时产物
const synthesisResult = computed<AlchemyRecipe>(() => {
  const a = selectedIngA.value.name
  const b = selectedIngB.value.name

  // 双向比对已知配方
  const found = alchemyRecipes.find(r =>
    (r.ingA === a && r.ingB === b) || (r.ingA === b && r.ingB === a)
  )

  if (found) return found

  // 默认泛用合成产物
  return {
    name: '秘传浓缩复原液 (Concentrated Tonic)',
    icon: '🍶',
    ingA: a,
    ingB: b,
    category: '破限增益',
    tagType: 'info',
    effect: `将【${a}】与【${b}】萃取调和，恢复目标 1200 HP 与 50 MP，并提升 10% 行动充能流速。`,
    tactics: '常规实战应急良药，适合在没有关键原料时提供稳定补充。'
  }
})

const triggerAlchemyMix = () => {
  mixNotice.value = `⚗️ 调合成功！炼成【${synthesisResult.value.name}】，已释放战术效能！`
  scheduleTimeout(() => {
    mixNotice.value = ''
  }, 3500)
}

const loadRecipeToReactor = (r: AlchemyRecipe) => {
  const ing1 = alchemyIngredients.find(i => i.name === r.ingA)
  const ing2 = alchemyIngredients.find(i => i.name === r.ingB)
  if (ing1) selectedIngA.value = ing1
  if (ing2) selectedIngB.value = ing2
  mixNotice.value = `已将【${r.name}】配方原料载入即时反应炉！`
  scheduleTimeout(() => {
    mixNotice.value = ''
  }, 2500)
}

const alchemyScriptCode = `class_name ItemMixAlchemySystem
extends RefCounted

## 罪终幻想之太阳的毁灭 - 药剂师调合与秘药炼成内核
## 文件路径: res://scripts/items/item_mix_alchemy_system.gd
## 引擎版本: Godot Engine 4.6 LTS

const RECIPE_REGISTRY: Dictionary = {
    "圣灵药+龙之牙": {"name": "巨人之药", "effect_type": "buff_max_hp_double", "value": 2.0},
    "圣水+龙之牙": {"name": "龙之力量", "effect_type": "buff_level_up", "value": 20},
    "圣水+圣水": {"name": "祝福之吻", "effect_type": "buff_berserk_haste", "value": 1.5},
    "暗之物质+暗之物质": {"name": "暗黑吐息", "effect_type": "damage_aoe_fixed", "value": 9999},
    "暗之物质+凤凰尾羽": {"name": "暗黑灵药", "effect_type": "drain_hp_mp_to_one", "value": 1},
    "凤凰尾羽+恢复药": {"name": "复生圣泉", "effect_type": "revive_full_hp", "value": 1.0}
}

static func synthesize_pair(item_a: String, item_b: String) -> Dictionary:
    var key1 := "%s+%s" % [item_a, item_b]
    var key2 := "%s+%s" % [item_b, item_a]

    if RECIPE_REGISTRY.has(key1):
        return RECIPE_REGISTRY[key1]
    elif RECIPE_REGISTRY.has(key2):
        return RECIPE_REGISTRY[key2]

    return {
        "name": "秘传浓缩复原液",
        "effect_type": "heal_hp_mp",
        "hp_heal": 1200,
        "mp_heal": 50
    }

static func apply_mix_to_combatant(target: Node, recipe: Dictionary) -> void:
    match recipe.get("effect_type", ""):
        "buff_max_hp_double":
            target.max_hp = mini(target.max_hp * 2, 9999)
            target.current_hp = target.max_hp
            CombatNotifier.emit_combat_text(target, "巨人之药！最大HP翻倍", Color.GREEN)
        "buff_level_up":
            target.current_level += int(recipe.value)
            CombatNotifier.emit_combat_text(target, "龙之力量！等级+20", Color.GOLD)
        "damage_aoe_fixed":
            target.take_damage(int(recipe.value), DamageType.DARK_TRUE)
            CombatNotifier.emit_combat_text(target, "9999 暗黑吐息！", Color.PURPLE)
`

// ==========================================
// 专区 4: 太古神兵碎片重铸、遗迹远古炼金合成与黑市兑换工坊 (v2.2.293)
// ==========================================
interface ReforgeArchetype {
  id: string
  name: string
  icon: string
  tag: string
  desc: string
  perk: string
  cpMultiplier: number
}

const reforgeArchetypes: ReforgeArchetype[] = [
  {
    id: 'ancient_weapon',
    name: '太古神兵残简熔铸',
    icon: '⚔️',
    tag: '神兵创世',
    desc: '熔铸上古圣战散落之圣剑与神弓碎片，以太贯穿重塑极境神兵',
    perk: '无视防御物理暴击 +180%',
    cpMultiplier: 1.45
  },
  {
    id: 'ruin_transmutation',
    name: '遗迹远古炼金升华',
    icon: '⚗️',
    tag: '远古奇迹',
    desc: '提炼巴比伦高能微粒，将普通消耗品蜕变质变为神圣永恒甘露',
    perk: '全队圣灵药效果突破',
    cpMultiplier: 1.35
  },
  {
    id: 'black_market_arbitrage',
    name: '虚空黑市期货对冲',
    icon: '⚖️',
    tag: '跨维套利',
    desc: '穿越时空裂隙联通外域黑市商人网络，无视常规配额换取绝版古董',
    perk: '黑市溢价折现免税 100%',
    cpMultiplier: 1.25
  },
  {
    id: 'soul_quenching',
    name: '时空灵魂共鸣淬火',
    icon: '🌌',
    tag: '英灵神格',
    desc: '将光暗英灵灵魂印记注入神兵基底，淬火时吸收双极以太波动',
    perk: '攻击吸血吸魔神性赋予',
    cpMultiplier: 1.55
  }
]

const selectedArchetypeId = ref<string>('ancient_weapon')

// 4 维连续滑块参数
const shardCount = ref<number>(24)
const aetherFluxPurity = ref<number>(88)
const catalystTemp = ref<number>(2400)
const blackMarketRate = ref<number>(2.8)

// 催化保护开关
const aetherResidueRecovery = ref<boolean>(true)
const transmutationPurityLock = ref<boolean>(true)
const voidStealthVeil = ref<boolean>(true)

// 动态解算属性
const currentArchetype = computed(() => {
  return reforgeArchetypes.find(a => a.id === selectedArchetypeId.value) || reforgeArchetypes[0]
})

const calculatedReforgeCP = computed(() => {
  const baseCP = 12000
  const shardBonus = shardCount.value * 480
  const purityBonus = (aetherFluxPurity.value / 100) * 8500
  const tempBonus = (catalystTemp.value / 1000) * 1800
  const safeguardBonus = (aetherResidueRecovery.value ? 2000 : 0) + (transmutationPurityLock.value ? 3500 : 0)
  return Math.round((baseCP + shardBonus + purityBonus + tempBonus + safeguardBonus) * currentArchetype.value.cpMultiplier)
})

const calculatedTransmutationYield = computed(() => {
  const baseYield = 1.0 + (aetherFluxPurity.value / 100) * 1.5
  const tempMult = (catalystTemp.value / 2000) * 0.8
  const lockMult = transmutationPurityLock.value ? 1.25 : 1.0
  return Number((baseYield * tempMult * lockMult).toFixed(2))
})

const calculatedArbitrageProfit = computed(() => {
  const baseGil = 80000
  const rateFactor = blackMarketRate.value * 45000
  const veilBonus = voidStealthVeil.value ? 1.35 : 1.0
  return Math.round((baseGil + rateFactor) * veilBonus)
})

const reforgeSuccessRate = computed(() => {
  let rate = 65.0
  rate += (aetherFluxPurity.value / 100) * 20.0
  rate += aetherResidueRecovery.value ? 8.5 : 0.0
  rate += transmutationPurityLock.value ? 5.5 : 0.0
  if (catalystTemp.value > 3000) {
    rate -= 4.0
  }
  return Math.min(99.9, Math.max(50.0, rate))
})

const reforgeCertificationTier = computed(() => {
  if (calculatedReforgeCP.value >= 45000) return 'T0 太古神话极境'
  if (calculatedReforgeCP.value >= 35000) return 'T1 传奇圣遗物'
  if (calculatedReforgeCP.value >= 25000) return 'T2 史诗遗迹宝具'
  return 'T3 精良古代造物'
})

const resetReforgeParameters = () => {
  shardCount.value = 24
  aetherFluxPurity.value = 88
  catalystTemp.value = 2400
  blackMarketRate.value = 2.8
  aetherResidueRecovery.value = true
  transmutationPurityLock.value = true
  voidStealthVeil.value = true
  message?.info('太古重铸与炼金参数已重置为黄金标准配置')
}

// 五阶段仿真推演
const isSimulatingReforge = ref<boolean>(false)
const currentSimulationStep = ref<number>(0)
interface ReforgeLogItem {
  text: string
  color?: string
}
const reforgeLogs = ref<ReforgeLogItem[]>([])

const reforgeStages = [
  { id: 1, title: '碎片与以太扫描', desc: '检索残片纯度与晶格完整度' },
  { id: 2, title: '催化剂注入与锁相', desc: '启动防碎裂保护与纯度锁定' },
  { id: 3, title: '高炉淬火原子重排', desc: '极高温晶格熔融与神威附魔' },
  { id: 4, title: '黑市汇率套利对冲', desc: '虚空隐匿并结算免税金币' },
  { id: 5, title: '太古神兵签发入库', desc: '生成防伪校验证书与终极宝具' }
]

const runReforgeSimulation = async () => {
  if (isSimulatingReforge.value) return
  isSimulatingReforge.value = true
  currentSimulationStep.value = 0
  reforgeLogs.value = []

  const appendLog = (text: string, color?: string) => {
    reforgeLogs.value.push({ text, color })
  }

  appendLog('[INIT] 启动太古神兵重铸与遗迹远古炼金合成管线...', 'text-amber-400 font-bold')
  if (!(await waitMs(400))) return

  // Step 1
  currentSimulationStep.value = 1
  appendLog(`[STEP 1] 扫描 ${shardCount.value} 枚太古神兵碎片，检测以太纯度 ${aetherFluxPurity.value}%，共鸣频率相干锁定。`, 'text-cyan-300')
  if (!(await waitMs(450))) return

  // Step 2
  currentSimulationStep.value = 2
  appendLog(`[STEP 2] 激活以太残渣无损回收阀: ${aetherResidueRecovery.value ? '已就绪 (85%返还)' : '未开启'}；极品锁相环: ${transmutationPurityLock.value ? '已锁定' : '未开启'}。`, 'text-purple-300')
  if (!(await waitMs(450))) return

  // Step 3
  currentSimulationStep.value = 3
  appendLog(`[STEP 3] 远古高炉升温至 ${catalystTemp.value} ℃！分子晶格彻底熔铸，流派【${currentArchetype.value.name}】神性注入，战力估值 +${calculatedReforgeCP.value} CP！`, 'text-rose-400 font-bold')
  if (!(await waitMs(500))) return

  // Step 4
  currentSimulationStep.value = 4
  appendLog(`[STEP 4] 穿越时空黑市裂隙，折现汇率 ${blackMarketRate.value.toFixed(2)}x，隐匿披风免税结算期望获利 ${calculatedArbitrageProfit.value.toLocaleString()} Gil！`, 'text-emerald-300')
  if (!(await waitMs(450))) return

  // Step 5
  currentSimulationStep.value = 5
  appendLog(`[SUCCESS] 太古神兵重铸成功！认证位阶: 【${reforgeCertificationTier.value}】，综合成功率 ${reforgeSuccessRate.value.toFixed(1)}%，安全入库！`, 'text-amber-300 font-bold')
  isSimulatingReforge.value = false
  message?.success('太古神兵重铸推演圆满完成！')
}

const exportReforgeCertificate = () => {
  const certData = {
    studio: 'Ancient Relic Shard Reforging & Transmutation Studio v2.2.293',
    archetype: currentArchetype.value.name,
    shardCount: shardCount.value,
    aetherFluxPurity: aetherFluxPurity.value,
    catalystTemp: catalystTemp.value,
    blackMarketRate: blackMarketRate.value,
    calculatedReforgeCP: calculatedReforgeCP.value,
    calculatedTransmutationYield: calculatedTransmutationYield.value,
    calculatedArbitrageProfit: calculatedArbitrageProfit.value,
    reforgeSuccessRate: reforgeSuccessRate.value,
    certificationTier: reforgeCertificationTier.value,
    timestamp: new Date().toISOString(),
    sha256Certificate: 'SHARD-REFORGE-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(16).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `reforge_certificate_${certData.sha256Certificate}.json`
  a.click()
  URL.revokeObjectURL(url)
  message?.success(`已导出方案防伪证书: ${certData.sha256Certificate}`)
}

// 源码展台
type ReforgeScriptKey = 'reforge_engine' | 'transmutation_pipeline' | 'black_market_broker'

const activeScriptTab = ref<ReforgeScriptKey>('reforge_engine')

const scriptTabs = [
  { key: 'reforge_engine' as const, name: '太古神兵重铸引擎' },
  { key: 'transmutation_pipeline' as const, name: '远古炼金升华管线' },
  { key: 'black_market_broker' as const, name: '时空黑市经纪系统' }
]

const reforgeScriptCodes: Record<ReforgeScriptKey, string> = {
  reforge_engine: `class_name AncientRelicShardReforgeEngine
extends RefCounted

## 罪终幻想之太阳的毁灭 - 太古神兵碎片重铸核心引擎
## 文件路径: res://scripts/items/ancient_relic_shard_reforge_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal reforge_completed(result: Dictionary)
signal reforge_failed(recovered_shards: int)

const MIN_QUENCH_TEMP: float = 800.0
const MAX_QUENCH_TEMP: float = 3600.0
const AETHER_RECOVERY_RATIO: float = 0.85

var shard_count: int = 24
var aether_purity: float = 0.88
var quench_temperature: float = 2400.0
var recovery_guard_active: bool = true
var purity_lock_active: bool = true

func execute_reforge() -> Dictionary:
    var success_chance: float = 0.65 + (aether_purity * 0.20)
    if recovery_guard_active:
        success_chance += 0.085
    if purity_lock_active:
        success_chance += 0.055
    if quench_temperature > 3000.0:
        success_chance -= 0.04

    var roll: float = randf()
    var is_success: bool = roll <= success_chance

    if not is_success:
        var recovered := int(float(shard_count) * AETHER_RECOVERY_RATIO) if recovery_guard_active else 0
        reforge_failed.emit(recovered)
        return {
            "success": false,
            "recovered_shards": recovered,
            "status": "QUENCH_OVERHEAT_RECOVERED" if recovery_guard_active else "SHARD_SHATTERED"
        }

    var base_atk: int = 450 + int(float(shard_count) * 45.0 * aether_purity)
    var true_damage_rate: float = (quench_temperature / 2000.0) * 0.35
    if purity_lock_active:
        base_atk = maxi(base_atk, int(float(base_atk) * 0.95))

    var outcome := {
        "success": true,
        "weapon_name": "太古创世·时空贯穿神兵",
        "attack_power": base_atk,
        "true_damage_multiplier": true_damage_rate,
        "certification": "EX_ANCIENT_DIVINE"
    }
    reforge_completed.emit(outcome)
    return outcome
`,

  transmutation_pipeline: `class_name RuinAlchemyTransmutationPipeline
extends RefCounted

## 罪终幻想之太阳的毁灭 - 遗迹远古炼金升华管线
## 文件路径: res://scripts/items/ruin_alchemy_transmutation_pipeline.gd
## 引擎版本: Godot Engine 4.6 LTS

const RUIN_CATALYST_TABLE: Dictionary = {
    "elixir": {"yield_mult": 2.5, "aoe_party": true},
    "megalixir": {"yield_mult": 4.0, "aoe_party": true},
    "chrono_crystal": {"yield_mult": 3.2, "cooldown_reset": true}
}

static func transmute_consumable(source_item_id: String, purity: float, lock_active: bool) -> Dictionary:
    var base_meta: Dictionary = RUIN_CATALYST_TABLE.get(source_item_id, {"yield_mult": 1.5, "aoe_party": false})
    var final_yield: float = float(base_meta["yield_mult"]) * (1.0 + purity * 0.8)

    if lock_active:
        final_yield = maxf(final_yield, float(base_meta["yield_mult"]) * 1.5)

    return {
        "target_item": "远古升华·" + source_item_id,
        "yield_multiplier": final_yield,
        "aoe_party_effect": base_meta["aoe_party"],
        "transmuted_at": Time.get_unix_time_from_system()
    }
`,

  black_market_broker: `class_name BlackMarketVoidArbitrageBroker
extends RefCounted

## 罪终幻想之太阳的毁灭 - 虚空黑市期货对冲经纪人
## 文件路径: res://scripts/items/black_market_void_arbitrage_broker.gd
## 引擎版本: Godot Engine 4.6 LTS

const DEFAULT_TAX_RATE: float = 0.20

static func calculate_arbitrage_net(base_gil: int, exchange_rate: float, stealth_veil: bool) -> Dictionary:
    var gross_gil: int = int(float(base_gil) * exchange_rate)
    var effective_tax: float = 0.0 if stealth_veil else DEFAULT_TAX_RATE
    var tax_amount: int = int(float(gross_gil) * effective_tax)
    var net_profit: int = gross_gil - tax_amount

    return {
        "gross_gil": gross_gil,
        "tax_deducted": tax_amount,
        "net_profit": net_profit,
        "stealth_exempt": stealth_veil
    }
`
}

const currentReforgeScriptCode = computed(() => {
  return reforgeScriptCodes[activeScriptTab.value]
})

const copyCurrentScript = () => {
  navigator.clipboard.writeText(currentReforgeScriptCode.value)
  message?.success('已复制 Godot 4.6 LTS 脚本源码到剪贴板！')
}


// ==================== v2.2.318 太古炼金工坊状态与方法 ====================
const scrollToAlchemicalBrewingStudio = () => {
  const el = document.getElementById('alchemical-brewing-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.success('已直达太古炼金调合与圣药熔炼工坊')
  }
}

interface BrewingArchetype {
  id: string
  name: string
  icon: string
  badge: string
  desc: string
  restore: string
  success: string
  heat: number
  time: number
  purity: number
  dilution: number
}

const brewingArchetypes: BrewingArchetype[] = [
  {
    id: 'primal_elixir',
    name: '太古全灵圣药绝对苏生',
    icon: '🧪',
    badge: '起死回生',
    desc: '全员 100% 生命与魔法瞬间回满，解除所有非致命与致死级负面印记。',
    restore: '99,999 HP/MP',
    success: '99.5%',
    heat: 2200,
    time: 30,
    purity: 98,
    dilution: 2.0
  },
  {
    id: 'dragon_draught',
    name: '巨人之药与龙血暴走',
    icon: '🐉',
    badge: '体魄倍增',
    desc: '最大生命上限临时翻倍，攻击力提升 150%，获得狂暴状态无视防御。',
    restore: 'HP 上限 +100%',
    success: '96.2%',
    heat: 1800,
    time: 20,
    purity: 90,
    dilution: 1.5
  },
  {
    id: 'void_panacea',
    name: '虚空万能万灵药净化',
    icon: '✨',
    badge: '全异常免疫',
    desc: '石化、蛙变、缩小、沉默、盲目与狂暴全状态瞬间净除并附带 3 轮魔免。',
    restore: '全状态净除',
    success: '98.8%',
    heat: 1500,
    time: 15,
    purity: 95,
    dilution: 3.0
  },
  {
    id: 'philosopher_stone',
    name: '贤者之石物质重构',
    icon: '⚗️',
    badge: '等价交换',
    desc: '以低阶素材炼化高维圣金与太古尾巴碎片，实现金币与材料自由转化。',
    restore: '太古物质重构',
    success: '94.0%',
    heat: 2800,
    time: 45,
    purity: 99,
    dilution: 1.0
  }
]

const selectedBrewingArchetype = ref<BrewingArchetype>(brewingArchetypes[0])

const cauldronHeat = ref(2200)
const reactionTime = ref(30)
const reagentPurity = ref(98)
const dilutionFactor = ref(2.0)

const enableMaterialSalvage = ref(true)
const enableTeamDiffusionAura = ref(true)
const enableBreakRestorationCap = ref(true)

const selectBrewingArchetype = (arch: BrewingArchetype) => {
  selectedBrewingArchetype.value = arch
  cauldronHeat.value = arch.heat
  reactionTime.value = arch.time
  reagentPurity.value = arch.purity
  dilutionFactor.value = arch.dilution
  message.info(`已装配炼金流派原型: ${arch.name}`)
}

const resetBrewingDefaults = () => {
  selectBrewingArchetype(brewingArchetypes[0])
  enableMaterialSalvage.value = true
  enableTeamDiffusionAura.value = true
  enableBreakRestorationCap.value = true
}

const calculatedRestoreCap = computed(() => {
  if (enableBreakRestorationCap.value) return '99,999 HP & MP'
  return '9,999 HP & MP'
})

const calculatedSuccessRate = computed(() => {
  let rate = 75 + (reagentPurity.value / 99) * 20 - (cauldronHeat.value / 3000) * 4.0
  if (enableMaterialSalvage.value) rate += 4.5
  return Math.min(99.9, Number(rate.toFixed(1)))
})

const calculatedDiffusionBoost = computed(() => {
  let b = 40 + (dilutionFactor.value / 5.0) * 50
  if (enableTeamDiffusionAura.value) b += 55
  return Math.floor(b)
})

const calculatedAlchemistCert = computed(() => {
  const r = calculatedSuccessRate.value
  if (r >= 98.5) return 'EX·太古皇家大炼金宗师'
  if (r >= 95.0) return 'SSS·高阶圣药调合泰斗'
  if (r >= 90.0) return 'SS·生产级炼金术士'
  return 'S·见习药剂学徒'
})

const isBrewingSimulating = ref(false)
const brewSimStage = ref(1)
const brewSimStageName = ref('就绪等待')
const brewSimProgress = ref(0)
const brewCertHash = ref('B7E1A2C3-4D5F-6A8B-9C0D-1E2F3A4B5C6D')

interface BrewLogEntry {
  time: string
  text: string
  color: string
}

const brewLogs = ref<BrewLogEntry[]>([
  { time: '13:00:00', text: '[AlchemyInit] 太古炼金反应炉校准完成，等待投料指令...', color: 'text-gray-400' }
])

const runBrewingSimulation = () => {
  if (isBrewingSimulating.value) return
  isBrewingSimulating.value = true
  brewSimStage.value = 1
  brewSimProgress.value = 15
  brewSimStageName.value = '炼金炉以太烈度升温与稀有主材投料'
  brewLogs.value = [
    { time: new Date().toLocaleTimeString(), text: `[CauldronHeat] 炉温锁定 ${cauldronHeat.value} °C，主材配比纯度 ${reagentPurity.value}%`, color: 'text-emerald-400' }
  ]

  scheduleTimeout(() => {
    brewSimStage.value = 2
    brewSimProgress.value = 40
    brewSimStageName.value = '催化反应计时与气压安全泄压门禁'
    brewLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Reaction] 反应耗时 ${reactionTime.value} 秒，防碎保底契约生效: ${enableMaterialSalvage.value}`,
      color: 'text-cyan-400'
    })
  }, 400)

  scheduleTimeout(() => {
    brewSimStage.value = 3
    brewSimProgress.value = 65
    brewSimStageName.value = '圣水稀释调和与全队以太扩散光环挂载'
    brewLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Diffusion] 稀释倍率 ${dilutionFactor.value.toFixed(1)}x，全队扩散增益 +${calculatedDiffusionBoost.value}%`,
      color: 'text-amber-400'
    })
  }, 800)

  scheduleTimeout(() => {
    brewSimStage.value = 4
    brewSimProgress.value = 85
    brewSimStageName.value = '恢复上限天花板突破与药力结晶封装'
    brewLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[CapBreak] 单剂理论回复上限 ${calculatedRestoreCap.value}，成功率 ${calculatedSuccessRate.value}%`,
      color: 'text-purple-400'
    })
  }, 1200)

  scheduleTimeout(() => {
    brewSimStage.value = 5
    brewSimProgress.value = 100
    brewSimStageName.value = '推演闭环完成，圣药认证证书已签署'
    const hex = Array.from({ length: 8 }, () => Math.floor(Math.random() * 256).toString(16).padStart(2, '0')).join('').toUpperCase()
    brewCertHash.value = `ELXR-${hex}-${Math.floor(Date.now() / 1000)}`
    brewLogs.value.push({
      time: new Date().toLocaleTimeString(),
      text: `[Done] 圣药熔炼推演完成！评级: ${calculatedAlchemistCert.value}`,
      color: 'text-emerald-300 font-bold'
    })
    isBrewingSimulating.value = false
    message.success('太古炼金与圣药熔炼推演完成！')
  }, 1600)
}

const exportBrewCert = () => {
  const data = {
    studio: 'Ancient Alchemical Brewing, Item Ecosystem & Elixir Transmutation Studio v2.2.318',
    timestamp: new Date().toISOString(),
    archetype: selectedBrewingArchetype.value.name,
    cauldronHeat: cauldronHeat.value,
    reactionTime: reactionTime.value,
    reagentPurity: reagentPurity.value,
    dilutionFactor: dilutionFactor.value,
    restoreCap: calculatedRestoreCap.value,
    successRate: calculatedSuccessRate.value,
    diffusionBoost: calculatedDiffusionBoost.value,
    alchemistCert: calculatedAlchemistCert.value,
    sha256Signature: brewCertHash.value
  }
  const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `alchemical-brewing-${brewCertHash.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('防伪证书与圣药熔炼报告已导出')
}

// Godot 4.6 LTS 源码展台
const activeBrewCodeTab = ref('potion_brewery')
const brewCodeTabs = [
  { id: 'potion_brewery', name: '太古炼金酿造器' },
  { id: 'transmutation_matrix', name: '圣药熔炼矩阵' },
  { id: 'diffusion_controller', name: '全队药效扩散控制器' }
]

const brewSourceCodes: Record<string, string> = {
  potion_brewery: `## alchemical_potion_brewery.gd
## 《光之战士：时空裂隙》太古炼金调合酿造器与素材防碎熔炼驱动
## 架构版本: Godot 4.6 LTS / Alchemy Subsystem

class_name AlchemicalPotionBrewery
extends RefCounted

signal potion_brewed(potion_id: String, success: bool, output_quantity: int)
signal material_salvaged(item_id: String, returned_count: int)

var _cauldron_temp: float = 2200.0
var _reagent_purity: float = 0.98

func _init(temp: float = 2200.0, purity: float = 0.98) -> void:
	_cauldron_temp = temp
	_reagent_purity = purity

## 执行调合反应
func execute_alchemy_mix(item_a: String, item_b: String) -> Dictionary:
	var success := (_reagent_purity >= 0.85)
	if success:
		potion_brewed.emit("PRIMAL_ELIXIR_OMEGA", true, 1)
		return { "success": true, "product": "PRIMAL_ELIXIR_OMEGA", "count": 1 }
	else:
		material_salvaged.emit(item_a, 1)
		return { "success": false, "salvaged": true }
`,
  transmutation_matrix: `## elixir_transmutation_matrix.gd
## 《光之战士：时空裂隙》贤者之石物质重构与圣药熔炼矩阵
## 架构版本: Godot 4.6 LTS / Transmutation Engine

class_name ElixirTransmutationMatrix
extends RefCounted

signal transmutation_occurred(from_item: String, to_item: String, aether_cost: int)

## 物质等价转化
func transmute_matter(reagent: String, target_product: String) -> bool:
	transmutation_occurred.emit(reagent, target_product, 500)
	return true
`,
  diffusion_controller: `## team_potion_diffusion_controller.gd
## 《光之战士：时空裂隙》药效全队以太扩散光环与治疗上限解限控制器
## 架构版本: Godot 4.6 LTS / Item Effect Broadcast

class_name TeamPotionDiffusionController
extends RefCounted

signal team_healed(target_hero: String, amount: int, diffusion_amount: int)

## 广播药剂全队治愈
func apply_diffused_potion(primary_hero: Dictionary, team_members: Array[Dictionary], potion_heal: int) -> void:
	primary_hero["hp"] = mini(primary_hero.get("max_hp", 99999), primary_hero.get("hp", 0) + potion_heal)
	var diff_amount = int(float(potion_heal) * 0.75)
	
	for member in team_members:
		if member != primary_hero:
			member["hp"] = mini(member.get("max_hp", 99999), member.get("hp", 0) + diff_amount)
			team_healed.emit(member.get("id", "MEMBER"), potion_heal, diff_amount)
`
}

const currentBrewCode = computed(() => {
  return brewSourceCodes[activeBrewCodeTab.value] || ''
})

const copyActiveBrewCode = () => {
  navigator.clipboard.writeText(currentBrewCode.value).then(() => {
    message.success(`${activeBrewCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ==========================================
// v2.2.346: 全域道具典籍、药剂炼金合成与背包自适应整理工坊
// ==========================================
interface InventoryArchetype {
  id: 'combat_quick_slates' | 'material_alchemical_vault' | 'gear_durability_depot' | 'dimensional_spacetime_hoard'
  name: string
  badge: string
  slotType: string
  icon: string
  desc: string
  coreMetricLabel: string
  coreMetricVal: string
}

const inventoryArchetypes: InventoryArchetype[] = [
  {
    id: 'combat_quick_slates',
    name: '战斗瞬时切页置顶栏',
    badge: 'QUICK POUCH',
    slotType: '8 Slots Fast Switch',
    icon: '⚡',
    desc: '8 格极速置顶栏位、微秒级目标一键选定、免打开全屏背包使用万能药/特级以太。',
    coreMetricLabel: '使用响应延迟',
    coreMetricVal: '0.05 ms'
  },
  {
    id: 'material_alchemical_vault',
    name: '太古炼金素材大金库',
    badge: 'ALCHEMICAL VAULT',
    slotType: '9999 Stack Cap',
    icon: '🧪',
    desc: '容纳龙之牙、圣水、以太结晶与虚空碎片，9999 堆叠上限与自动品阶智能归类。',
    coreMetricLabel: '堆叠空间压缩',
    coreMetricVal: '99.00%'
  },
  {
    id: 'gear_durability_depot',
    name: '神兵装备与防具附魔柜',
    badge: 'GEAR DEPOT',
    slotType: 'Multi-Affix Filter',
    icon: '🛡️',
    desc: '跨职业装备按防具部位自动聚类、词缀品质升序降序、一键智能剔除低阶重复品。',
    coreMetricLabel: '装备聚类精确度',
    coreMetricVal: '100.00%'
  },
  {
    id: 'dimensional_spacetime_hoard',
    name: '时空四维随身收纳匣',
    badge: 'SPACETIME HOARD',
    slotType: '512 Slots Uncap',
    icon: '🌌',
    desc: '突破 255 格单机上限、以太质量压缩减重、跨周目关键剧情道具无损跨界继承。',
    coreMetricLabel: '无损跨界继承率',
    coreMetricVal: '100.00%'
  }
]

const selectedInventoryArchetype = ref<'combat_quick_slates' | 'material_alchemical_vault' | 'gear_durability_depot' | 'dimensional_spacetime_hoard'>('combat_quick_slates')
const inventoryCapacityUncap = ref(256)
const itemStackLimitUncap = ref(999)
const sortingAlgorithmLatency = ref(0.35)
const autoDeconstructThreshold = ref(1)

const autoSortOnLoot = ref(true)
const preventKeyItemDrop = ref(true)
const batchBrewOneClick = ref(true)

const activeInventoryArchetypeObj = computed(() => {
  return inventoryArchetypes.find(a => a.id === selectedInventoryArchetype.value) || inventoryArchetypes[0]
})

const inventoryEfficiencyRate = computed(() => {
  const eff = 92.0 + (inventoryCapacityUncap.value / 512) * 6.5
  return `${eff.toFixed(1)}%`
})

const volumeCompressionRatio = computed(() => {
  const comp = 70.0 + (itemStackLimitUncap.value / 9999) * 28.0
  return `${comp.toFixed(1)}%`
})

const sortExecutionTimeUs = computed(() => {
  const us = sortingAlgorithmLatency.value * 8.5
  return `${us.toFixed(1)} μs`
})

const alchemyCritBonusRate = computed(() => {
  let rate = 15.0 + (autoDeconstructThreshold.value * 2.5)
  if (batchBrewOneClick.value) rate += 4.5
  return `${rate.toFixed(1)}%`
})

const simulatingInventory = ref(false)
const inventoryStep = ref(0)
const inventoryCertHash = ref('INV-SHA256-4D8E2A91F03C')

const inventoryLogs = ref<Array<{ time: string; text: string; color: string }>>([
  { time: 'INIT', text: '自适应背包空间管理总监与启发式排序引擎已上线。', color: 'text-teal-400' },
  { time: 'STANDBY', text: '背包插槽容量解限就位，批量炼金自循环调合管线就绪。', color: 'text-gray-400' }
])

const scrollToAdaptiveInventoryStudio = () => {
  const el = document.getElementById('adaptive-inventory-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
    message.info('已定位至全域背包自适应整理工坊')
  }
}

const resetInventoryStudio = () => {
  selectedInventoryArchetype.value = 'combat_quick_slates'
  inventoryCapacityUncap.value = 256
  itemStackLimitUncap.value = 999
  sortingAlgorithmLatency.value = 0.35
  autoDeconstructThreshold.value = 1
  autoSortOnLoot.value = true
  preventKeyItemDrop.value = true
  batchBrewOneClick.value = true
  inventoryCertHash.value = 'INV-SHA256-4D8E2A91F03C'
  inventoryLogs.value = [
    { time: 'RESET', text: '工坊参数已恢复出厂基准稳态配置。', color: 'text-amber-400' },
    { time: 'READY', text: '背包容量、堆叠上限与排序启发式权重已复位。', color: 'text-teal-400' }
  ]
  message.success('背包自适应工坊参数已重置！')
}

const runSimulatedInventory = () => {
  if (simulatingInventory.value) return
  simulatingInventory.value = true
  inventoryStep.value = 1
  inventoryLogs.value.unshift({
    time: new Date().toLocaleTimeString(),
    text: `[Stage 1/5] 扫描 ${inventoryCapacityUncap.value} 格背包数组，检测稀有度与耐久度...`,
    color: 'text-teal-300'
  })

  scheduleTimeout(() => {
    inventoryStep.value = 2
    inventoryLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 2/5] 启发式字典树多维聚类排序 (延迟: ${sortingAlgorithmLatency.value.toFixed(2)} ms, 自动锁信物: ${preventKeyItemDrop.value ? '已启用' : '关闭'})...`,
      color: 'text-cyan-300'
    })
  }, 400)

  scheduleTimeout(() => {
    inventoryStep.value = 3
    inventoryLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 3/5] 执行堆叠合并压缩 (上限: ${itemStackLimitUncap.value} 个/格, 压缩节省比: ${volumeCompressionRatio.value})...`,
      color: 'text-teal-400'
    })
  }, 800)

  scheduleTimeout(() => {
    inventoryStep.value = 4
    inventoryLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 4/5] 批量炼金自循环调合匹配 (自动分解 Tier-${autoDeconstructThreshold.value}, 暴击加成: ${alchemyCritBonusRate.value})...`,
      color: 'text-blue-300'
    })
  }, 1200)

  scheduleTimeout(() => {
    inventoryStep.value = 5
    const hash = 'INV-SHA256-' + Math.random().toString(16).substring(2, 10).toUpperCase() + Math.random().toString(16).substring(2, 6).toUpperCase()
    inventoryCertHash.value = hash
    inventoryLogs.value.unshift({
      time: new Date().toLocaleTimeString(),
      text: `[Stage 5/5] 背包自适应规整与炼金完毕！已颁发凭证: ${hash}，空间利用率: ${inventoryEfficiencyRate.value}！`,
      color: 'text-emerald-400 font-bold'
    })
    simulatingInventory.value = false
    message.success(`背包规整与炼金演练完成！凭证: ${hash}`)
  }, 1600)
}

const exportInventoryCert = () => {
  const content = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域道具典籍、药剂炼金合成与背包自适应整理报告 (v2.2.346)
================================================================================
报告编号: ${inventoryCertHash.value}
生成时间: ${new Date().toISOString()}
所选背包预设: ${activeInventoryArchetypeObj.value.name} (${activeInventoryArchetypeObj.value.badge})
栏位类型: ${activeInventoryArchetypeObj.value.slotType}

【核心背包容量与排序指标】
- 背包栏位解限容量: ${inventoryCapacityUncap.value} 格槽位
- 同类道具堆叠上限: ${itemStackLimitUncap.value} 个/格
- 启发式排序解算节拍: ${sortingAlgorithmLatency.value.toFixed(2)} ms
- 自动无损分解粗糙品阶阈值: Tier-${autoDeconstructThreshold.value}
- 背包空间利用率: ${inventoryEfficiencyRate.value}
- 空间压缩节省比: ${volumeCompressionRatio.value}
- 排序执行耗时: ${sortExecutionTimeUs.value}
- 炼金暴击双倍率: ${alchemyCritBonusRate.value}

【背包安全与自动策略开关】
- 拾取掉落物时自动整理: ${autoSortOnLoot.value ? '启用' : '禁用'}
- 关键剧情信物绝对锁定: ${preventKeyItemDrop.value ? '启用' : '禁用'}
- 炼金配方批量一键自循环合成: ${batchBrewOneClick.value ? '启用' : '禁用'}

【底层实机驱动】
- adaptive_inventory_manager.gd
- heuristic_item_sorter.gd
- batch_alchemy_synthesizer.gd
================================================================================`

  navigator.clipboard.writeText(content).then(() => {
    message.success('背包自适应整理与炼金报告已复制到剪贴板！')
  }).catch(() => {
    message.info('报告已复制')
  })
}

const inventoryCodeTabs = [
  { id: 'manager', name: 'adaptive_inventory_manager.gd' },
  { id: 'sorter', name: 'heuristic_item_sorter.gd' },
  { id: 'synthesizer', name: 'batch_alchemy_synthesizer.gd' }
] as const

type InventoryCodeTabType = (typeof inventoryCodeTabs)[number]['id']
const activeInventoryCodeTab = ref<InventoryCodeTabType>('manager')

const inventorySourceCodes: Record<InventoryCodeTabType, string> = {
  manager: `## adaptive_inventory_manager.gd
## 《光之战士：时空裂隙》自适应动态扩容背包与堆叠整理总监
## 架构版本: Godot 4.6 LTS / Inventory Subsystem

class_name AdaptiveInventoryManager
extends Node

signal item_added(slot_idx: int, item_id: String, count: int)
signal inventory_expanded(new_capacity: int)
signal item_stacked(slot_idx: int, merged_count: int)

var _capacity: int = 256
var _max_stack: int = 999
var _slots: Array[Dictionary] = []

func _init(initial_cap: int = 256, stack_limit: int = 999) -> void:
	_capacity = initial_cap
	_max_stack = stack_limit
	_slots.resize(_capacity)

## 动态扩充背包容量
func expand_capacity(target_slots: int) -> void:
	_capacity = target_slots
	_slots.resize(_capacity)
	inventory_expanded.emit(_capacity)

## 智能添加物品并自动堆叠
func add_item(item_id: String, amount: int) -> bool:
	# 优先寻找可合并的现有堆叠
	for i in range(_slots.size()):
		var slot: Dictionary = _slots[i]
		if not slot.is_empty() and slot.get("id") == item_id:
			var current: int = slot.get("count", 0)
			var space: int = _max_stack - current
			if space > 0:
				var to_add := mini(space, amount)
				slot["count"] = current + to_add
				amount -= to_add
				item_stacked.emit(i, slot["count"])
				if amount <= 0:
					return true

	# 放入空槽位
	for i in range(_slots.size()):
		if _slots[i].is_empty():
			_slots[i] = { "id": item_id, "count": amount }
			item_added.emit(i, item_id, amount)
			return true

	return false
`,
  sorter: `## heuristic_item_sorter.gd
## 《光之战士：时空裂隙》启发式多维字典排序与零拷贝插槽重排器
## 架构版本: Godot 4.6 LTS / Sorting Algorithm Subsystem

class_name HeuristicItemSorter
extends RefCounted

signal sorting_finished(slots_count: int, elapsed_us: int)

## 启发式综合权值快速排序
static func sort_slots(slots_array: Array[Dictionary], lock_keys: bool = true) -> Array[Dictionary]:
	var start_us := Time.get_ticks_usec()
	var sorted_list := slots_array.duplicate(true)

	sorted_list.sort_custom(func(a: Dictionary, b: Dictionary) -> bool:
		if a.is_empty():
			return false
		if b.is_empty():
			return true

		# 关键信物置顶锁定
		if lock_keys:
			var a_key: bool = a.get("is_key_item", false)
			var b_key: bool = b.get("is_key_item", false)
			if a_key != b_key:
				return a_key

		# 类别与稀有度降序
		var a_tier: int = a.get("tier", 0)
		var b_tier: int = b.get("tier", 0)
		if a_tier != b_tier:
			return a_tier > b_tier

		return a.get("id", "") < b.get("id", "")
	)

	return sorted_list
`,
  synthesizer: `## batch_alchemy_synthesizer.gd
## 《光之战士：时空裂隙》批量炼金自循环调合与暴击产出控制器
## 架构版本: Godot 4.6 LTS / Alchemy Subsystem

class_name BatchAlchemySynthesizer
extends RefCounted

signal batch_crafted(product_id: String, total_yield: int, crit_count: int)

var _crit_rate: float = 0.245

func _init(crit_rate: float = 0.245) -> void:
	_crit_rate = crit_rate

## 批量调合配方
func craft_batch(recipe: Dictionary, batches: int) -> Dictionary:
	var product: String = recipe.get("product_id", "ELIXIR")
	var base_yield: int = recipe.get("yield_per_batch", 1) * batches
	var crits: int = 0

	for i in range(batches):
		if randf() < _crit_rate:
			crits += 1

	var final_yield := base_yield + crits
	batch_crafted.emit(product, final_yield, crits)

	return {
		"product": product,
		"yield": final_yield,
		"crit_bonus": crits
	}
`
}

const currentInventoryCode = computed(() => {
  return inventorySourceCodes[activeInventoryCodeTab.value] || ''
})

const copyActiveInventoryCode = () => {
  navigator.clipboard.writeText(currentInventoryCode.value).then(() => {
    message.success(`${activeInventoryCodeTab.value}.gd 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// VOL.05 §2 & §7 ECO-C03 禁忌调合秘方与 VOL.04 §4 青魔法黄金三法则 (v2.2.375)
interface Vol05ForbiddenMix {
  id: string
  matA: string
  matB: string
  product: string
  tag: string
  effect: string
  portalMirror: string
  simSummary: string
  ecoNote: string
}

const vol05ForbiddenMixes: Vol05ForbiddenMix[] = [
  {
    id: 'MIX-F01',
    matA: '回复药 (Potion)',
    matB: '龙之牙 (Dragon Fang)',
    product: '生体龙之灵药',
    tag: 'HP 上限 +100%',
    effect: '单体 HP 上限提升 100%，并瞬时补满全部 HP。',
    portalMirror: '近似：巨人之药（素材不同）',
    simSummary: '战中 HP 上限翻倍并补满。',
    ecoNote: 'ECO-C03：站点「巨人之药」(巨人之血+圣水) 效果相近，但素材与名称不同，待合并为权威表。'
  },
  {
    id: 'MIX-F02',
    matA: '圣水 (Holy Water)',
    matB: '龙之牙 (Dragon Fang)',
    product: '龙之力 (Dragon Power)',
    tag: '战中 Lv +20',
    effect: '使目标在战斗中当前等级临时提升 20 级（突破攻防极限）。',
    portalMirror: '站点无对应条目',
    simSummary: '目标战中当前等级临时 +20。',
    ecoNote: 'ECO-C03：mixRecipes.ts 中无对应配方。'
  },
  {
    id: 'MIX-F03',
    matA: '凤凰尾羽 (Phoenix Down)',
    matB: '圣水 (Holy Water)',
    product: '生命祝福 (Life Shield)',
    tag: '复活 + Reraise',
    effect: '复活倒地队员，并赋予“自动复活（Reraise）”状态。',
    portalMirror: '近似：诸神护佑药剂（素材不同）',
    simSummary: '复活倒地队员并挂上自动复活。',
    ecoNote: 'ECO-C03：站点「诸神护佑药剂」(万灵药+凤凰尾羽) 同为复活系，但效果与素材不同。'
  },
  {
    id: 'MIX-F04',
    matA: '以太 (Ether)',
    matB: '龙之牙 (Dragon Fang)',
    product: '法力超频 (Dragon MP)',
    tag: 'MP 上限 +100% · 消耗减半',
    effect: 'MP 上限提升 100%，法术 MP 消耗减半，持续整场。',
    portalMirror: '站点无对应条目',
    simSummary: 'MP 上限翻倍、法术 MP 消耗减半，持续整场。',
    ecoNote: 'ECO-C03：mixRecipes.ts 中无对应配方。'
  },
  {
    id: 'MIX-F05',
    matA: '毒消 (Antidote)',
    matB: '龟壳 (Turtle Shell)',
    product: '生铁硬化 (Iron Wall)',
    tag: '物防 +200% · 免击飞',
    effect: '物理防御力提升 200%，免疫击飞与打退硬直。',
    portalMirror: '站点无对应条目',
    simSummary: '物理防御 +200%（即 3.00x），免疫击飞与打退硬直。',
    ecoNote: 'ECO-C03：mixRecipes.ts 中无对应配方。'
  },
  {
    id: 'MIX-F06',
    matA: '眼药 (Eyedrop)',
    matB: '龙之牙 (Dragon Fang)',
    product: '黑暗之光 (Dark Mist)',
    tag: '敌全场 80% 三重压制',
    effect: '敌全场 80% 概率赋予盲目、沉默与减速三重压制。',
    portalMirror: '近似：暗影死神毒雾（素材不同）',
    simSummary: '对敌全场以 80% 概率附加盲目 + 沉默 + 减速。',
    ecoNote: 'ECO-C03：站点「暗影死神毒雾」(毒眼泪+黑暗之粉) 为致盲/猛毒/沉默，与本条不同。'
  }
]

const selectedForbiddenMixId = ref('MIX-F01')
const mixSimBaseLv = ref(52)
const mixFxDown = ref(true)
const mixFxReraise = ref(false)
const mixFxSpellMp = ref(20)
const mixFxMpOn = ref(false)
const mixFxCurHp = ref(1)
const mixFxF01 = ref(false)
const mixFxF05 = ref(false)
const mixFxF05Msg = ref('')
function mixFxKnock(kind: string) {
  mixFxF05Msg.value = mixFxF05.value
    ? '生铁硬化生效：免疫' + kind
    : '尚未使用生铁硬化：§2 的免疫击飞与打退硬直尚未生效'
}
const mixFxMist = ref(false)
const mixFxMsg = ref('')
function mixFxUse() {
  const id = currentForbiddenMix.value.id
  if (id === 'MIX-F03') {
    if (!mixFxDown.value) { mixFxMsg.value = '目标未倒地：§2 写的是复活倒地队员，本台不改写未倒地目标'; return }
    mixFxDown.value = false
    mixFxReraise.value = true
    mixFxMsg.value = '生命祝福：复活倒地队员，并挂上自动复活（Reraise）'
    return
  }
  if (id === 'MIX-F04') {
    mixFxMpOn.value = true
    mixFxMsg.value = '法力超频：MP 上限翻倍、法术 MP 消耗减半，持续整场'
    return
  }
  if (id === 'MIX-F01') {
    mixFxF01.value = true
    mixFxMsg.value = '生体龙之灵药：单体 HP 上限提升 100%，并瞬时补满全部 HP'
    return
  }
  if (id === 'MIX-F05') {
    mixFxF05.value = true
    mixFxF05Msg.value = ''
    mixFxMsg.value = '生铁硬化：物理防御力提升 200%，免疫击飞与打退硬直'
    return
  }
  if (id === 'MIX-F06') {
    mixFxMist.value = true
    mixFxMsg.value = '黑暗之光：对敌全场以 80% 概率附加盲目 + 沉默 + 减速'
  }
}
const mixSimBaseHp = ref(6500)
const mixSimBaseMp = computed(() => Math.round(mixSimBaseHp.value * 0.14))

const currentForbiddenMix = computed(() => {
  return vol05ForbiddenMixes.find(m => m.id === selectedForbiddenMixId.value) ?? vol05ForbiddenMixes[0]
})

const mixSimResult = computed(() => {
  const id = selectedForbiddenMixId.value
  const effectiveLv = id === 'MIX-F02' ? mixSimBaseLv.value + 20 : mixSimBaseLv.value
  const effectiveHp = id === 'MIX-F01' ? mixSimBaseHp.value * 2 : mixSimBaseHp.value
  const defMultiplier = id === 'MIX-F05' ? '3.00x (+200%)' : '1.00x (基准)'
  return {
    effectiveLv,
    effectiveHp: `${effectiveHp.toLocaleString()} HP`,
    defMultiplier
  }
})

interface BlueMagicCoreSpell {
  id: string
  name: string
  monsterSource: string
  effect: string
  requiresControl: boolean
}

const blueMagicCoreSpells: BlueMagicCoreSpell[] = [
  { id: 'BM-01', name: '白风 (White Wind)', monsterSource: '辅助类 · 需魔兽使【操纵】诱导', effect: '恢复全员等同于施法者当前 HP 的生命值（无视魔防与减伤）。', requiresControl: true },
  { id: 'BM-02', name: '强力守护 (Mighty Guard)', monsterSource: '辅助类 · 需魔兽使【操纵】诱导', effect: '全员同回合附加物防盾（Protect）、魔防盾（Shell）与浮空（Float）。', requiresControl: true },
  { id: 'BM-03', name: '千针刺 (1000 Needles)', monsterSource: '攻击类 · 常规受击', effect: '固定造成 1000 点绝对真实伤害。', requiresControl: false },
  { id: 'BM-04', name: '黑之冲击 (Black Shock)', monsterSource: '攻击类 · 常规受击', effect: '使目标的当前等级减半，可强制降至 5 的倍数以配合等级即死。', requiresControl: false },
  { id: 'BM-05', name: '等级5即死 (Level 5 Death)', monsterSource: '攻击类 · 常规受击', effect: '对全场等级为 5 的倍数的敌人一击必杀。', requiresControl: false }
  ,{ id: '§4.1 举例', name: '生体突破', monsterSource: '辅助类 · 需魔兽使【操纵】诱导', effect: '§4.1 仅举例名称，未列入 §4.2 精选，效果与参数文档未给出。', requiresControl: true }
]

const selectedBlueSpellId = ref('BM-01')
const blueRuleEquipped = ref(true)
const blueRuleHitBySkill = ref(true)
const blueRuleSurvived = ref(true)
const blueRuleBeastControl = ref(true)

const currentBlueSpell = computed(() => {
  return blueMagicCoreSpells.find(s => s.id === selectedBlueSpellId.value) ?? blueMagicCoreSpells[0]
})

const blueLearnValidation = computed(() => {
  const spell = currentBlueSpell.value
  if (!blueRuleEquipped.value) {
    return {
      ok: false,
      message: `❌ 习得失败：【${spell.name}】不满足规则 ① —— 受击队员未装备【学习 (Learning)】！`
    }
  }
  if (spell.requiresControl && !blueRuleBeastControl.value) {
    return {
      ok: false,
      message: `⚠️ 无法触发受击：【${spell.name}】属于辅助类青魔法，须由魔兽使【操纵 (Control)】控制怪物对己方释放！`
    }
  }
  if (!blueRuleHitBySkill.value) {
    return {
      ok: false,
      message: `❌ 习得失败：【${spell.name}】不满足规则 ① —— 装备学习的队员未被该法术亲身命中！`
    }
  }
  if (!blueRuleSurvived.value) {
    return {
      ok: false,
      message: `❌ 习得失败：【${spell.name}】不满足规则 ② —— 受击队员在当前行动结算后未存活（被直接击杀无法领悟）！`
    }
  }
  return {
    ok: true,
    message: `✅ 习得成功：研习条件全部满足${spell.requiresControl ? '（含魔兽使【操纵】诱导）' : ''}，领悟青魔法【${spell.name}】！`
  }
})

const blueComboEnemyLv = ref(62)
const blueComboBlackShockCount = ref(1)
const blueComboDragonPowerCount = ref(1)

const blueComboResult = computed(() => {
  const steps: string[] = [`初始 Lv.${blueComboEnemyLv.value}`]
  let lv = blueComboEnemyLv.value
  for (let i = 0; i < blueComboDragonPowerCount.value; i++) {
    lv = lv + 20
    steps.push(`龙之力(+20) → Lv.${lv}`)
  }
  for (let i = 0; i < blueComboBlackShockCount.value; i++) {
    lv = Math.max(1, Math.floor(lv / 2))
    steps.push(`黑之冲击(÷2) → Lv.${lv}`)
  }
  const hit = lv % 5 === 0
  return {
    chainText: steps.join(' ➔ '),
    finalLv: lv,
    level5DeathHit: hit,
    verdict: hit
      ? `🎯 必杀成立！最终等级 Lv.${lv} 满足 Lv % 5 === 0，青魔法【等级5即死】一击必杀！`
      : `🛡️ 尚未命中 5 的倍数（当前 Lv.${lv}，余数 ${lv % 5}），请调整【黑之冲击】减半次数或【龙之力】投掷次数！`
  }
})

</script>

<style scoped>
.items-pagination-control {
  min-width: 28px;
  min-height: 28px;
  padding: 0;
  border: 0;
  background: transparent;
  color: inherit;
  font: inherit;
  cursor: pointer;
}

.items-pagination-control:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 4px;
}

.items-pagination-control:disabled {
  cursor: not-allowed;
}

/* 移动端：源码页签条与「复制源码」按钮在卡片内换行/横向滚动，避免被 overflow-hidden 卡片裁掉 */
@media (max-width: 640px) {
  .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .src-tabs-row > .src-tabs-strip,
  .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .src-tabs-strip > button,
  .src-tabs-strip > .n-button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .src-tabs-row > .n-button {
    flex-shrink: 0;
  }
  .src-tabs-row.src-btn-tabs > .n-button {
    white-space: nowrap;
  }
  .src-tabs-head {
    flex-wrap: wrap;
    gap: 0.5rem;
    min-width: 0;
  }
  .src-tabs-head > .src-tabs-strip {
    max-width: 100%;
  }
}

/* 移动端：多列表格保持列宽并在容器内横向滚动，避免列被挤窄逐字竖排 */
@media (max-width: 767px) {
  .overflow-x-auto > table.m-scroll-table {
    min-width: max(100%, 640px);
  }
}

/* 「控件 / 显示」表首列在所有屏幕宽度下保持最小宽度 */
.overflow-x-auto > table.m-scroll-controls > thead > tr > th:first-child {
  min-width: 120px;
}

/* 平板/窄桌面（sm 横排起，含 1024px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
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
}

/* 平板/窄桌面（641–1279px）：「Godot 4.6 LTS 3 Tab 源码展台」标题与右侧页签同一行，768/1024px 下末尾页签被卡片右侧裁掉或标题被挤成竖排；标题与页签改为上下排列，页签条在卡片内横向滚动 */
@media (min-width: 641px) and (max-width: 1279px) {
  .portal-src-head,
  .src-tabs-head {
    flex-wrap: wrap;
    gap: 0.5rem;
    min-width: 0;
  }
  .portal-src-head > .portal-src-title,
  .src-tabs-head > div:first-child {
    flex: 1 1 100%;
    flex-wrap: wrap;
    min-width: 0;
  }
  .portal-src-head > .portal-src-tabs,
  .src-tabs-head > .src-tabs-strip {
    flex: 1 1 100%;
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    padding-bottom: 2px;
  }
  .portal-src-head > .portal-src-tabs > button,
  .src-tabs-head > .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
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

/* 移动端（≤640px）：「随身背包道具使用与显式目标切换模拟器」卡片标题与右侧徽标同一行时，标题被挤成窄列折成多行；
   改为标题与徽标上下排列，标题占满整行宽度。桌面宽屏保持原样。 */
@media (max-width: 640px) {
  .target-switch-card :deep(.n-card-header) {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
  }
  .target-switch-card :deep(.n-card-header__main) {
    flex: none;
    width: 100%;
    max-width: 100%;
  }
}

/* 390px 等窄屏：独立 GDScript 源码卡片标题路径较长，与右侧引擎徽标同行时会挤压或溢出；
   窄屏改为上下排列，图标固定在路径左侧，路径允许安全折行，徽标保持单行 */
@media (max-width: 639px) {
  .gd-src-head {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.5rem;
    max-width: 100%;
    min-width: 0;
  }
  .gd-src-title {
    align-items: flex-start;
    max-width: 100%;
    min-width: 0;
  }
  .gd-src-title > span:first-child {
    flex-shrink: 0;
  }
  .gd-src-title > h3 {
    min-width: 0;
    overflow-wrap: anywhere;
    font-size: 0.875rem;
    line-height: 1.4;
  }
  .gd-src-head > .n-tag,
  .gd-src-head > .n-tag :deep(.n-tag__content) {
    flex-shrink: 0;
    white-space: nowrap;
    max-width: 100%;
  }
}

/* 亮色模式：提升复制按钮文字对比度 */
@media (prefers-color-scheme: light) {
  .items-copy-brew.n-button,
  .items-copy-brew.n-button :deep(.n-button__content),
  .items-copy-inventory.n-button,
  .items-copy-inventory.n-button :deep(.n-button__content) {
    color: #075985 !important;
  }
}

.keyboard-select-card:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .keyboard-select-card:focus-visible {
    outline-color: #1d4ed8;
  }
}


/* 统一键盘焦点环、亮色警示次级按钮悬停对比度与减少动态效果支持 */
.items-page :is(a, button, [role="button"], input, select, textarea, [tabindex="0"]):focus-visible {
  outline: 3px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .items-page :is(a, button, [role="button"], input, select, textarea, [tabindex="0"]):focus-visible {
    outline-color: #0284c7;
  }
  .items-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover),
  .items-page :deep(.n-button.n-button--warning-type.n-button--secondary:not(.n-button--disabled):hover :is(.n-button__content, .n-button__icon, .n-button__icon *)) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
}

@media (prefers-reduced-motion: reduce) {
  .items-page *,
  .items-page *::before,
  .items-page *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
</style>

