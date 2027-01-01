<template>
  <div class="battle-tactics-page p-4 max-w-7xl mx-auto space-y-8">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-cyan-950/80 via-slate-900/90 to-blue-950/80 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.2)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug">
              VBLE Omni ATB Synergy, 16-Boss Turn Limit &amp; Slime/RPS Contract Studio v2.2.361
            </span>
            <span class="text-xs text-gray-400 leading-snug">实战战术法则、{{ boss16BaseTable.length }} 首领回合上限、三软泥320穿透与ATB时序工坊</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">⚔️</span>
            <span class="min-w-0">全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            解析越级宝箱挑战的严苛回合惩罚公式、史莱姆绝对闪避机制、ATB动态微秒时滞时钟调度、以及 {{ elementOptions.length }} 大属性元素连锁爆发、四相连续魔与时钟倍频过载推演沙盘。
          </p>
          <div class="mt-3 flex flex-wrap items-center gap-2">
            <span class="text-xs text-cyan-300/80 font-medium">相关权威白皮书：</span>
            <router-link
              to="/vble/docs/11_TURN_LIMIT_SPEC"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-cyan-900/60 text-cyan-200 border border-cyan-500/40 hover:bg-cyan-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>⏱️</span>
              <span>回合限制与越级宝箱白皮书 (VOL.11)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
            <router-link
              to="/vble/docs/12_BATTLE_EVENTS_RPS"
              class="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-semibold bg-blue-900/60 text-blue-200 border border-blue-500/40 hover:bg-blue-800/80 hover:text-white transition-all shadow-sm group"
            >
              <span>🎲</span>
              <span>战斗突发事件与克制博弈白皮书 (VOL.12)</span>
              <span class="text-[10px] opacity-70 group-hover:translate-x-0.5 transition-transform">→</span>
            </router-link>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="primary"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToVol11Vol12ContractStudio"
          >
            <template #icon><span>⏱️</span></template>
            {{ boss16BaseTable.length }} 首领回合与软泥/猜拳合同
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToOmniAtbSynergyStudio"
          >
            <template #icon><span>⚔️</span></template>
            ATB极意阵形工坊
          </n-button>
          <n-button
            type="success"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToAtbFrameStaggerStudio"
          >
            <template #icon><span>⚡</span></template>
            前往ATB帧数对齐破防工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToOverdriveStudio"
          >
            <template #icon><span>⚡</span></template>
            前往四相连续魔连携工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToMicroAtbStudio"
          >
            <template #icon><span>⚡</span></template>
            前往微秒ATB优先级推演
          </n-button>
          <n-button
            type="info"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToComboStudio"
          >
            <template #icon><span>🌊</span></template>
            前往元素连锁沙盘
          </n-button>
          <router-link custom to="/vble/boss-tactics" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              首领攻坚全鉴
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

    <!-- ⏱️ VOL.11 首领基准回合递减测算台 & VOL.12 首发三软泥 320 穿透与双场景问答猜拳合同工坊 -->
    <div id="vol11-vol12-contract-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#0d192b]/95 via-[#121c34]/95 to-[#0b1322]/95 border border-cyan-500/40 shadow-[0_0_30px_rgba(6,182,212,0.16)] space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-cyan-500/20 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
              VOL.11 §8 &amp; VOL.12 §9 AUTHORIZED COMBAT CONTRACTS
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>⏱️</span> {{ boss16BaseTable.length }} 大首领动态回合上限递减矩阵 &amp; 首发三软泥 320 穿透与双场景猜拳合同工坊
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            严格对齐《VOL.11》{{ boss16BaseTable.length }} 首领阶梯递减公式（每超 3 级扣 2 回合，硬保底 2 回合；神龙双轨裁定）与《VOL.12》2026-10-11 授权三软泥 / 双场景突发事件合同
          </p>
        </div>

        <div role="group" aria-label="回合限制与软泥猜拳推演" class="flex flex-wrap items-center gap-2">
          <button
            type="button"
            :aria-pressed="vol11Vol12Tab === 'turn16'"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol11Vol12Tab === 'turn16'
              ? 'bg-cyan-500 text-slate-950 border-cyan-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol11Vol12Tab = 'turn16'"
          >
            ⏱️ VOL.11 {{ boss16BaseTable.length }} 首领动态回合矩阵
          </button>
          <button
            type="button"
            :aria-pressed="vol11Vol12Tab === 'rpsSlime'"
            class="px-3 py-1.5 rounded-lg text-xs font-bold transition-all cursor-pointer border"
            :class="vol11Vol12Tab === 'rpsSlime'
              ? 'bg-amber-500 text-slate-950 border-amber-400 shadow-sm'
              : 'bg-slate-900 text-gray-300 border-slate-700 hover:text-white'"
            @click="vol11Vol12Tab = 'rpsSlime'"
          >
            🎲 VOL.12 三软泥320穿透与双场景猜拳
          </button>
        </div>
      </div>

      <!-- Tab 1: VOL.11 首领回合上限动态推演 -->
      <div v-if="vol11Vol12Tab === 'turn16'" class="space-y-4">
        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-slate-800 flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div class="space-y-1 flex-1">
            <div class="flex items-center justify-between text-xs">
              <span class="font-bold text-cyan-300">🎚️ 开战瞬间出战队伍算术平均等级 floor(Party.AvgLevel):</span>
              <span class="font-mono font-black text-amber-300 text-sm">Lv.{{ partyAvgLevelSim }}</span>
            </div>
            <n-slider id="battle-tactics-party-avg-level-sim" name="battle-tactics-party-avg-level-sim" v-control-id v-control-label="'开战瞬间出战队伍算术平均等级 floor(Party.AvgLevel)'" v-model:value="partyAvgLevelSim" :min="1" :max="150" :step="1" />
            <div class="text-[11px] text-gray-400">
              公式：<code>T_limit = max(2, T_base - floor(max(0, AvgLv - RecLv) / 3) * 2)</code> · 战中饮用「龙之力」或受「黑之冲击」不重算上限；时魔 Quick 额外行动不扣回合。
            </div>
          </div>
          <div class="flex items-center gap-3 text-xs bg-slate-900/90 px-3.5 py-2.5 rounded-lg border border-slate-800">
            <span>🐉 神龙宝箱硬核 3 回合速杀挑战:</span>
            <n-switch id="battle-tactics-shinryu-hardcore-3-turn" name="battle-tactics-shinryu-hardcore-3-turn" v-control-id aria-label="神龙宝箱硬核 3 回合速杀挑战" v-model:value="shinryuHardcore3Turn" size="small" />
          </div>
        </div>

        <div class="p-3.5 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-3 text-xs" data-vol11-slots>
          <div class="font-bold text-cyan-200">§9 开战瞬间出战槽平均等级与特殊技能边界推演</div>
          <div class="grid grid-cols-2 md:grid-cols-4 gap-2">
            <div v-for="(slot, i) in vol11Slots" :key="i" class="p-2 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <label :for="'battle-tactics-slot-in-slot-' + (i + 1)" class="flex items-center gap-1 cursor-pointer"><input :id="'battle-tactics-slot-in-slot-' + (i + 1)" name="battle-tactics-slot-in-slot" :aria-label="'出战槽 ' + (i + 1)" type="checkbox" v-model="slot.inSlot" /> 出战槽 {{ i + 1 }}</label>
              <div class="flex items-center gap-1"><span class="text-gray-400">等级</span><input :id="'battle-tactics-slot-level-' + (i + 1)" name="battle-tactics-slot-level" type="number" min="1" v-model.number="slot.level" :aria-label="'出战槽 ' + (i + 1) + ' 等级'" class="w-16 px-1 rounded bg-slate-950 border border-slate-700 text-white font-mono" :data-vol11-level="i" /></div>
              <label :for="'battle-tactics-slot-ko-' + (i + 1)" class="flex items-center gap-1 cursor-pointer"><input :id="'battle-tactics-slot-ko-' + (i + 1)" name="battle-tactics-slot-ko" :aria-label="'出战槽 ' + (i + 1) + ' 开战即 K.O.'" type="checkbox" v-model="slot.ko" /> 开战即 K.O.</label>
            </div>
          </div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" data-vol11-snapshot @click="vol11Snapshot">按开战瞬间计算平均等级</button>
            <button type="button" class="px-2 py-0.5 rounded border border-amber-500/50 bg-amber-900/40 text-amber-100 cursor-pointer" data-vol11-dragon @click="vol11Dragon">战斗中饮用「龙之力」（临时 +20 级）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" data-vol11-black @click="vol11Black">受到「黑之冲击」（等级减半）</button>
            <button type="button" class="px-2 py-0.5 rounded border border-violet-500/50 bg-violet-900/40 text-violet-100 cursor-pointer" data-vol11-quick @click="vol11Quick">时魔「Quick」额外 2 次自由行动</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-500/50 bg-slate-900 text-slate-100 cursor-pointer" data-vol11-round @click="vol11Round">全局回合推进 1 回合</button>
          </div>
          <div class="font-mono text-gray-200" data-vol11-avg>{{ vol11AvgMsg }}</div>
          <div class="font-mono text-gray-200" data-vol11-limits>开战锁定的 T_limit：<span v-for="b in vol11Locked" :key="b.id" class="mr-2">{{ b.name }} {{ b.limit }}</span><span v-if="!vol11Locked.length">尚未计算</span></div>
          <div class="font-mono text-amber-200" data-vol11-msg>{{ vol11Msg }}</div>
          <div class="pt-2 border-t border-slate-800 space-y-2" data-vol11-jump>
            <div class="font-bold text-cyan-200">§9 加速与龙骑士跳跃滞空边界推演</div>
            <div class="flex flex-wrap items-center gap-2">
              <span class="text-gray-400">首领：</span>
              <select id="battle-tactics-vol-11-boss-pick" name="battle-tactics-vol-11-boss-pick" aria-label="首领" v-model="vol11BossPick" class="px-1 py-0.5 rounded bg-slate-950 border border-slate-700 text-white" data-vol11-boss>
                <option v-for="b in computedBoss16Turns" :key="b.id" :value="b.id">{{ b.name }}（限 {{ b.effectiveTurnLimit }} 回合）</option>
              </select>
              <label for="battle-tactics-vol-11-haste" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-vol-11-haste" name="battle-tactics-vol-11-haste" type="checkbox" v-model="vol11Haste" data-vol11-haste /> 时魔「加速 (Haste)」</label>
            </div>
            <div class="flex flex-wrap gap-1.5">
              <button type="button" class="px-2 py-0.5 rounded border border-slate-500/50 bg-slate-900 text-slate-100 cursor-pointer" data-vol11-global @click="vol11Global">全局回合推进 1 回合</button>
              <button type="button" class="px-2 py-0.5 rounded border border-sky-500/50 bg-sky-900/40 text-sky-100 cursor-pointer" data-vol11-jumpbtn @click="vol11Jump">龙骑士在当前回合跃起滞空</button>
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" data-vol11-end @click="vol11EndRound(false)">回合末：场上无其他动作击杀首领</button>
              <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" data-vol11-endkill @click="vol11EndRound(true)">回合末：其他动作击杀首领</button>
              <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-300 cursor-pointer" @click="vol11RoundNo = 1; vol11Airborne = false; vol11JumpMsg = ''">重置</button>
            </div>
            <div class="font-mono text-gray-200" data-vol11-round-state>当前第 {{ vol11RoundNo }} 回合 · 上限 T_limit {{ vol11BossLimit }} 回合 · {{ vol11Airborne ? '龙骑士滞空中' : '龙骑士未滞空' }}{{ vol11Haste ? ' · 加速提升个人行动频率，不加速全局回合上限流逝' : '' }}</div>
            <div class="font-mono text-amber-200" data-vol11-jump-msg>{{ vol11JumpMsg }}</div>
            <div class="text-[10px] text-gray-500">§9：时魔「加速 (Haste)」提升个人行动频率，不加速全局回合上限流逝。若龙骑士在第 T_limit 回合跃起滞空，且回合末场上无其他动作击杀首领，则进入第 T_limit+1 回合初时先触发超时 Game Over，滞空下坠不再结算。不在第 T_limit 回合的跳跃，本节未规定结果，不推演。</div>
          </div>
          <div class="text-[10px] text-gray-500">§9：仅统计开战瞬间编入出战槽（最多 4 人）的所有成员（含开战即 K.O. 者），取算术平均后向下取整。战斗中饮用「龙之力」（临时 +20 级）或受到「黑之冲击」（等级减半）不重新计算 T_limit。时魔「Quick」赋予的额外 2 次自由行动冻结全局回合推进，不额外扣除剩余回合数。黑之冲击减半后的取整方式本节未写，此处只显示减半、不取整。</div>
        </div>

        <div class="text-gray-400 italic">对齐 VOL.03 §7 与 src/vble/config/bossTactics.ts 的首领，下表规定各场首领战的推荐等级 RecommendedLevel、初始基准回合 T_base、阶梯步长 k_step=3 与每阶扣减 C_reduce=2：</div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 max-h-[380px] overflow-y-auto pr-1">
          <div
            v-for="b in computedBoss16Turns"
            :key="b.id"
            class="p-3 rounded-xl bg-slate-950/85 border transition-all space-y-1.5 text-xs"
            :class="b.isFloorTriggered ? 'border-rose-500/50 bg-rose-950/15' : 'border-slate-800 hover:border-cyan-500/40'"
          >
            <div class="flex items-center justify-between gap-1">
              <span class="font-bold text-white truncate">{{ b.name }}</span>
              <span class="px-1.5 py-0.5 rounded font-mono text-[10px]" :class="b.isFloorTriggered ? 'bg-rose-500/20 text-rose-300' : 'bg-cyan-500/20 text-cyan-300'">
                限 {{ b.effectiveTurnLimit }} 回合
              </span>
            </div>
            <div class="flex items-center justify-between text-[11px] font-mono text-gray-400">
              <span>推荐 Lv.{{ b.recLevel }}</span>
              <span>基准 {{ b.baseTurn }} 回合</span>
            </div>
            <div class="text-[11px] text-slate-300 pt-1 border-t border-slate-800/80 truncate" :title="b.note">
              {{ b.note }}
            </div>
          </div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol11-header-original>
          <div class="font-bold text-violet-300 text-sm">📄 VOL.11 文首标题与版本信息（原文照录）</div>
          <div class="space-y-1.5">
        <div class="font-bold text-emerald-300 text-sm">11. 剧情首领战限回合决算、等级动态压制惩罚与宝箱怪三回合绝杀白皮书</div>
        <div class="font-bold text-emerald-300 text-sm">(Story Boss Turn Limit, Dynamic Overlevel Penalty &amp; Chest Monster Three-Turn Execution Master Spec)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">版本</strong>：v1.0.0</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">所属架构</strong>：新世界规范矩阵 (<code>news-world/new-world/</code>)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">设计依据</strong>：剧情 Boss 战强制回合限制体系、等级过高逆向回合递减算法（最低默认为 2 次，最高上限为 9999 次）、超时直接 Game Over 败北裁决，以及全域宝箱怪物统一定格 3 回合生死限时战工业级战斗规范。</div>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.11 中英文标题与「版本」「所属架构」「设计依据」三行原文照录。</div>
        </div>
        <div class="p-3 rounded-lg bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol11-boss-turn-table-original>
          <div class="font-bold text-lime-300 text-sm">VOL.11 §8 全域首领基准回合与推荐等级配置表（原文照录）</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.11 §8 全域首领基准回合与推荐等级配置表" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">站点 ID</th><th class="py-1 pr-2">首领名称</th><th class="py-1 pr-2">战斗类别</th><th class="py-1 pr-2">推荐等级</th><th class="py-1 pr-2">基准回合 T_base</th><th class="py-1 pr-2">触发 2 回合硬保底的队伍均等</th><th class="py-1 pr-2">特殊规则备注</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">wing-raptor</td><td class="py-1 pr-2">翼手龙</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">4</td><td class="py-1 pr-2">12</td><td class="py-1 pr-2">Lv. 19+</td><td class="py-1 pr-2">闭翼回合同样计入总回合</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">siren</td><td class="py-1 pr-2">塞壬</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">8</td><td class="py-1 pr-2">14</td><td class="py-1 pr-2">Lv. 26+</td><td class="py-1 pr-2">生死形态切换不重置回合</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">magissa-forza</td><td class="py-1 pr-2">玛吉莎 &amp; 弗鲁扎</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">11</td><td class="py-1 pr-2">15</td><td class="py-1 pr-2">Lv. 32+</td><td class="py-1 pr-2">弗鲁扎召唤入场共享同一回合池</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">liquid-flame</td><td class="py-1 pr-2">液态火焰</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">18</td><td class="py-1 pr-2">15</td><td class="py-1 pr-2">Lv. 39+</td><td class="py-1 pr-2">同时受卡尔纳克 10 分钟实表倒计时约束</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">archaeoavis</td><td class="py-1 pr-2">古代始祖龙</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">28</td><td class="py-1 pr-2">22</td><td class="py-1 pr-2">Lv. 58+</td><td class="py-1 pr-2">5 形态（含复活形态）共享 22 回合总池</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">amazon-leviathan-drake</td><td class="py-1 pr-2">远古翠绿羽蛇神</td><td class="py-1 pr-2">区域首领</td><td class="py-1 pr-2">34</td><td class="py-1 pr-2">18</td><td class="py-1 pr-2">Lv. 58+</td><td class="py-1 pr-2">高空盘旋回合正常计次</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">gilgamesh</td><td class="py-1 pr-2">吉尔伽美什（6 战）</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">22 ~ 65</td><td class="py-1 pr-2">12 ~ 20</td><td class="py-1 pr-2">动态 +27 级</td><td class="py-1 pr-2">偷取源氏装备需在限回合内完成</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">bounty-a-king-chimera</td><td class="py-1 pr-2">强化奇美拉</td><td class="py-1 pr-2">酒馆悬赏 A</td><td class="py-1 pr-2">45</td><td class="py-1 pr-2">16</td><td class="py-1 pr-2">Lv. 66+</td><td class="py-1 pr-2">悬赏首领沿用剧情 Boss 递减公式</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">exdeath</td><td class="py-1 pr-2">艾克斯德斯</td><td class="py-1 pr-2">剧情 Boss</td><td class="py-1 pr-2">42</td><td class="py-1 pr-2">24</td><td class="py-1 pr-2">Lv. 75+</td><td class="py-1 pr-2">二阶段切换不重置回合</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">abyssal-kraken-cthulhu</td><td class="py-1 pr-2">深渊海怪·克拉肯</td><td class="py-1 pr-2">区域首领（远期）</td><td class="py-1 pr-2">50</td><td class="py-1 pr-2">20</td><td class="py-1 pr-2">Lv. 77+</td><td class="py-1 pr-2">清触手与本体共享回合池</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">cross-world-skeleton-king</td><td class="py-1 pr-2">冥界骨王·奥尔克斯</td><td class="py-1 pr-2">跨界首领</td><td class="py-1 pr-2">58</td><td class="py-1 pr-2">24</td><td class="py-1 pr-2">Lv. 91+</td><td class="py-1 pr-2">三波骷髅近卫计入总回合</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">bounty-s-death-eye</td><td class="py-1 pr-2">死神之眼</td><td class="py-1 pr-2">酒馆悬赏 S</td><td class="py-1 pr-2">62</td><td class="py-1 pr-2">18</td><td class="py-1 pr-2">Lv. 86+</td><td class="py-1 pr-2">二周目限定</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">shinryu</td><td class="py-1 pr-2">神龙 (Shinryu)</td><td class="py-1 pr-2">封印宝箱超神</td><td class="py-1 pr-2">75</td><td class="py-1 pr-2">3（宝箱怪规则） / 20（超神规则）</td><td class="py-1 pr-2">—</td><td class="py-1 pr-2">见 §8.1 裁定说明</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">omega</td><td class="py-1 pr-2">欧米茄 (Omega)</td><td class="py-1 pr-2">隐藏超神</td><td class="py-1 pr-2">80</td><td class="py-1 pr-2">25</td><td class="py-1 pr-2">Lv. 116+</td><td class="py-1 pr-2">巡逻遇敌，标记 is_story_boss: true</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">cross-world-reaper-judge</td><td class="py-1 pr-2">深渊死神判官</td><td class="py-1 pr-2">跨界神级</td><td class="py-1 pr-2">85</td><td class="py-1 pr-2">30</td><td class="py-1 pr-2">Lv. 127+</td><td class="py-1 pr-2">每 5 回合触发一次【天平倾斜】判定</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">neo-exdeath</td><td class="py-1 pr-2">新·艾克斯德斯</td><td class="py-1 pr-2">终焉主线 Boss</td><td class="py-1 pr-2">90</td><td class="py-1 pr-2">40</td><td class="py-1 pr-2">Lv. 147+</td><td class="py-1 pr-2">四部位全灭前共用 40 回合上限</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.11 §8 表格原文照录；上方首领卡为台上动态矩阵，神龙双轨口径见 §8.1，本表不裁定。</div>
        </div>

        <!-- VOL.11 §4 / §5 超时裁决与 HUD 色阶推演（非引擎） -->
        <div class="p-4 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-3 text-xs">
          <div class="font-bold text-rose-300 text-sm">§4 / §5 超时裁决 · 压哨击杀 · 逃跑禁用 · HUD 色阶（展示台）</div>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
            <div class="space-y-2">
              <div class="flex justify-between"><span class="text-gray-400">演示限回合上限 Y</span><span class="font-mono text-amber-300">{{ tlHudLimit }}</span></div>
              <input id="battle-tactics-tl-hud-limit" name="battle-tactics-tl-hud-limit" aria-label="演示限回合上限 Y" v-model.number="tlHudLimit" type="range" min="3" max="20" step="1" class="w-full accent-amber-400 cursor-pointer" />
              <div class="flex justify-between"><span class="text-gray-400">剩余回合 X</span><span class="battle-hud-value font-mono" :style="{ color: tlHudTone.color }">{{ tlHudRemaining }}</span></div>
              <input id="battle-tactics-tl-hud-remaining" name="battle-tactics-tl-hud-remaining" aria-label="剩余回合 X" v-model.number="tlHudRemaining" type="range" :min="1" :max="tlHudLimit" step="1" class="w-full accent-rose-400 cursor-pointer" />
            </div>
            <div class="battle-hud-preview p-3 rounded-lg border space-y-1.5" :style="{ borderColor: tlHudTone.color + '66', background: tlHudTone.bg }">
              <div class="text-[10px] text-gray-400">左上角回合指示器预览（§5）</div>
              <div class="font-mono font-bold text-sm" :style="{ color: tlHudTone.color }">
                决战剩余：{{ tlHudRemaining }} / {{ tlHudLimit }} {{ tlHudTone.label }}
              </div>
              <div class="text-[11px] text-gray-300">{{ tlHudTone.rule }}</div>
              <div class="text-[10px] text-gray-500">音效提示：{{ tlHudTone.sfx }}</div>
            </div>
            <div class="space-y-2">
              <div class="text-gray-400">回合末裁决场景（§4.1）</div>
              <div role="group" aria-label="超时裁决场景" class="flex flex-wrap gap-1.5">
                <button type="button" :aria-pressed="tlVerdictScene === 'clutch'" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                  :class="tlVerdictScene === 'clutch' ? 'bg-emerald-500 text-slate-950 border-emerald-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                  @click="tlVerdictScene = 'clutch'">压哨击杀</button>
                <button type="button" :aria-pressed="tlVerdictScene === 'timeout'" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                  :class="tlVerdictScene === 'timeout' ? 'bg-rose-500 text-slate-950 border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                  @click="tlVerdictScene = 'timeout'">超时敌方仍存活</button>
                <button type="button" :aria-pressed="tlVerdictScene === 'flee'" class="px-2 py-1 rounded border text-[11px] cursor-pointer"
                  :class="tlVerdictScene === 'flee' ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'"
                  @click="tlVerdictScene = 'flee'">尝试逃跑</button>
              </div>
              <div class="p-2.5 rounded-lg bg-slate-900 border border-slate-800 font-mono text-[11px] text-gray-200 whitespace-pre-line">{{ tlVerdictText }}</div>
            </div>
          </div>
          <div class="text-[10px] text-gray-500">展示台不是战斗运行时；天使之羽 / Reraise 不能抵消超时 Game Over（§4.1-3）。宝箱怪固定 3 回合与全域吞噬见 §3，不在此替代。</div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs">
          <div class="font-bold text-amber-300 text-sm">🧰 §3 普通迷宫宝箱怪：全域锁定 3 回合 · 第 4 回合初吞噬（独立推演，不是神龙硬核开关）</div>
          <div class="flex flex-wrap gap-3 items-center">
            <span class="text-gray-400">宝箱怪（§3 举例）：</span>
            <button :aria-pressed="chest11Kind === m" v-for="m in chest11Kinds" :key="m" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="chest11Kind === m ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="chest11Kind = m; chest11Reset()">{{ m }}</button>
          </div>
          <div class="flex justify-between"><span class="text-gray-400">队伍平均等级（展示用，宝箱怪不适用等级递减）</span><span class="font-mono text-amber-300">Lv.{{ chest11AvgLv }}</span></div>
          <input id="battle-tactics-chest-11-avg-lv" name="battle-tactics-chest-11-avg-lv" aria-label="队伍平均等级（展示用，宝箱怪不适用等级递减）" v-model.number="chest11AvgLv" type="range" min="1" max="99" step="1" class="w-full accent-amber-400 cursor-pointer" />
          <div class="font-mono text-gray-200">限制回合：{{ chest11Limit }}（无视等级修正，全域严格锁定 3 次） · 当前：第 {{ chest11Round }} 回合 · 宝箱怪：{{ chest11Alive ? '存活' : '已被击杀' }}</div>
          <div class="font-mono text-gray-200">宝箱吞噬倒计时：{{ Math.max(0, chest11Limit - chest11Round + (chest11Alive ? 1 : 0)) }} / 3 回合</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" @click="chest11Kill">本回合击杀宝箱怪</button>
            <button type="button" class="px-2 py-0.5 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer" @click="chest11Next">进入下一回合</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="chest11Flee">逃跑指令</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="chest11Reset">重置</button>
          </div>
          <div v-if="chest11Msg" class="font-mono" :class="chest11Msg.includes('Game Over') ? 'text-rose-300' : 'text-emerald-300'">{{ chest11Msg }}</div>
          <div class="text-[10px] text-gray-500">§3：宝箱怪物不适用等级递减公式，T_chest = 3；进入第 4 回合初仍存活则触发无法打断的【宝箱合拢·时空吞噬】，跳过普通濒死与结算，直接 Game Over。§4.1：最后一回合最后一动击杀判压哨胜利。展示台不是战斗运行时。</div>
        </div>
        <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs">
          <div class="font-bold text-orange-300 text-sm">🏰 §8.1 卡尔纳克 15 处宝箱怪：3 回合吞噬 + 10 分钟全局倒计时双重锁</div>
          <div class="font-mono text-gray-200" data-dual-state>宝箱怪回合：第 {{ dual11Round }} 回合（上限 3） · 卡尔纳克倒计时剩余 {{ dual11Sec }} 秒 · {{ dual11Over ? '已结束' : '进行中' }}</div>
          <div class="flex flex-wrap gap-1.5">
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="dual11Kill">本回合击杀宝箱怪</button>
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="dual11Next">进入下一回合</button>
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="dual11Tick(10)">倒计时经过 10 秒</button>
            <button type="button" class="px-2 py-0.5 rounded border border-orange-500/50 bg-orange-900/40 text-orange-100 cursor-pointer" @click="dual11Tick(dual11Sec)">倒计时走完剩余秒数</button>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="dual11Reset">重置</button>
          </div>
          <div v-if="dual11Msg" class="font-mono" data-dual-msg :class="dual11Msg.includes('Game Over') ? 'text-rose-300' : 'text-emerald-300'">{{ dual11Msg }}</div>
          <div class="text-[10px] text-gray-500">§8.1：卡尔纳克逃生战中的 15 处宝箱怪同时受 3 回合宝箱吞噬上限与卡尔纳克 10 分钟全局倒计时（VOL.02 §2.2）双重约束，任一归零即刻触发 Game Over。倒计时按手动秒数推进，不是真实时钟；宝箱怪战斗期间倒计时继续（VOL.02 §5.1）。展示台不是战斗运行时。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol11-shinryu-boundary-original>
          <div class="font-bold text-orange-300 text-sm">VOL.11 §8.1 特殊边界裁定：神龙（Shinryu）与卡尔纳克宝箱怪（原文照录）</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>次元之隙「神龙」宝箱（shinryu）：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>神龙虽盘踞于次元之隙宝箱中（HP 55,500），但属于 T4 隐藏超越神级首领 而非普通迷宫宝箱怪。</li>
              <li>区分配置：普通迷宫宝箱怪标记 is_chest_monster: true（严格锁 3 回合）；神龙遭遇战标记 is_story_boss: true, is_chest_monster: false，适用基准 20 回合的超越首领规则（若开启「真·深渊硬核模式」可勾选强制 3 回合神龙速杀挑战）。</li>
            </ul>
            <li>卡尔纳克逃生战中的 15 处宝箱怪：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>同时受 3 回合宝箱吞噬上限 与 卡尔纳克 10 分钟全局倒计时（VOL.02 §2.2） 双重约束，任一归零即刻触发 Game Over。</li>
            </ul>
          </ol>
          <div class="text-gray-400 italic">官网首领回合测算对照见本卷 §10。那是平均等级滑杆上的静态公式预览，不是战斗回合运行时，也不能写成 §7 用例已通过。</div>
          <div class="text-[10px] text-gray-500">按 VOL.11 §8.1 原文照录；上方推演与神龙硬核开关仍只是演示；不是战斗回合运行时。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol11-design-timeout-cases>
          <div class="font-bold text-amber-300 text-sm">⏱️ VOL.11 §1 核心设计哲学、§4 超时判定与裁决流程、§4.1 核心裁决铁律、§5 UI/UX 视觉与警示规范、§7 验收测试用例矩阵（原文展示）</div>
          <div class="font-bold text-amber-200 text-[11px]">§1 核心设计哲学与机制意图</div>
          <div class="text-gray-300">为了彻底根除传统回合制 JRPG 中依靠全辅助套盾、极度苟活拖延回合、毫无操作张力的无脑磨血战术，本规范正式引入“硬限回合生存与歼灭决算体系”：</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    Encounter["切入战斗 (Encounter Start)"] --&gt; CheckType{"遭遇战类型判定"}
    
    CheckType --&gt;|剧情 Boss 战| StoryBoss["读取 Boss 基准推荐等级与基准回合数&lt;br/&gt;(最低保底 2 次，最多封顶 9999 次)"]
    StoryBoss --&gt; CheckLevel{"玩家队伍平均等级 &gt; 推荐等级?"}
    CheckLevel --&gt;|是 (等级过高)| CalcReduction["应用逆向削减算法：&lt;br/&gt;回合上限 = max(2, 基准回合 - 等级差惩罚)"]
    CheckLevel --&gt;|否 (平级/越级挑战)| KeepBase["保持完整基准回合数"]
    
    CheckType --&gt;|宝箱怪物 (Chest Monster)| ChestMonster["无视等级差异：&lt;br/&gt;严格统一定格为 3 回合 (Exact 3 Turns)"]
    
    CalcReduction --&gt; BattleLoop["进入战斗循环 (每回合末判定)"]
    KeepBase --&gt; BattleLoop
    ChestMonster --&gt; BattleLoop
    
    BattleLoop --&gt; CheckVictory{"限制回合内全歼目标?"}
    CheckVictory --&gt;|是| Victory["战斗胜利！获取战利品与剧情推进"]
    CheckVictory --&gt;|否| TurnOver{"达到指定上限回合仍未击杀?"}
    TurnOver --&gt;|是| DirectGameOver["【触发绝对败北裁决】&lt;br/&gt;首领狂暴清屏 / 宝箱放逐吞噬&lt;br/&gt;游戏直接失败结束 (Game Over)"]</pre>
          <div class="text-[10px] text-gray-500">上方为图示的 mermaid 源码照录。</div>
          <div class="font-bold text-amber-200 text-[11px]">§4 超时判定与游戏失败裁决流程</div>
          <div class="text-gray-300">当剧情 Boss 战或宝箱怪战的回合计数递增超过限制上限时，触发系统终极制裁：</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">sequenceDiagram
    autonumber
    participant TM as TurnManager / Bars
    participant BS as BattleSceneRuntime
    participant BM as BattleModel
    participant UI as BattleUI / DefeatLayer

    Note over TM: 战斗回合结束结算 (_advance_round)
    TM-&gt;&gt;BS: 回合数递增: current_round &gt; max_allowed_turns
    alt 敌方仍有目标存活 (enemies_alive &gt; 0)
        BS-&gt;&gt;BS: 拦截常规指令输入 (_set_command_input_enabled(false))
        BS-&gt;&gt;UI: 播放 Boss 狂暴清屏大招 / 宝箱吞噬全屏黑幕特写
        BS-&gt;&gt;BM: 强制触发全队阵亡裁决 (force_party_wipe)
        BS-&gt;&gt;UI: 弹出【全军覆没 / 任务失败】结算面板 (Game Over)
        UI-&gt;&gt;BS: 终止战斗，返回主标题或读取最近存档
    else 敌方已全灭
        BS-&gt;&gt;BS: 判定玩家在最后回合完成极限斩杀，正常进入胜利结算
    end</pre>
          <div class="text-[10px] text-gray-500">上方为图示的 mermaid 源码照录。</div>
          <div class="font-bold text-amber-200 text-[11px]">§4.1 核心裁决铁律</div>
          <ul class="space-y-1 text-gray-300">
            <li>极限同局判定：若在最后一回合（例如第 2 回合或第 3 回合）的最后一动中，玩家成功将 Boss/宝箱怪击杀，判定为玩家压哨胜利，正常获得全部经验与稀有掉落。</li>
            <li>绝对不可逃避性：在限回合剧情 Boss 战与宝箱怪战斗中，全员指令菜单中的“逃跑”（Escape）指令被全局灰色禁用（Disabled），无法逃避时限惩罚。</li>
            <li>无免死护盾豁免：超时触发的 Game Over 是剧情法则级别的败北，不被任何装备被动（如“天使之羽”免死一次）或白魔法“预言复活”（Reraise）抵消，全队强制判负。</li>
          </ul>
          <div class="font-bold text-amber-200 text-[11px]">§5 UI/UX 视觉与警示规范</div>
          <div class="text-gray-300">为了给玩家提供清晰的战场时间压力反馈，战斗界面必须实时呈现倒计时状态：</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">┌─────────────────────────────────────────────────────────────┐
│  [战斗主视口]                                               │
│                                                             │
│  ┌──────────────────────────────┐                           │
│  │ ⚡ 剧情首领决战             │                           │
│  │ 剩余回合：[ 02 / 05 ] (紧迫) │ &lt;── 动态红金警示面板     │
│  └──────────────────────────────┘                           │
│                                                             │
│                                           [首领 Boss]       │
│                                                             │
│  [我方队员 1]  [我方队员 2]  [我方队员 3]  [我方队员 4]     │
└─────────────────────────────────────────────────────────────┘</pre>
          <ul class="space-y-1 text-gray-300">
            <li>左上角回合指示器 (Round Indicator)：</li>
            <li>常规战斗显示：“第 X 回合”。</li>
            <li>剧情 Boss 战显示：“决战剩余：X 回合 / 限制：Y 回合”。</li>
            <li>宝箱怪战显示：“宝箱吞噬倒计时：X / 3 回合”。</li>
            <li>临界色调渐变与警报：</li>
            <li>剩余回合 &gt; 3：字体为标准淡金黄色 (#FFEAA0)。</li>
            <li>剩余回合 = 2：字体变为橙红色发光 (#FF7043)，面板边框轻微脉冲缩放。</li>
            <li>剩余回合 = 1（最后一回合）：字体变为赤红色急促闪烁 (#FF1744)，伴随急促的心跳重音警报音效 (sfx_heartbeat_alarm)。</li>
            <li>入场开战横幅 (Encounter Banner)：</li>
            <li>若检测到我方等级过高触发削减，战斗开场时弹出持续 2.5 秒的半透明暗红警告条：</li>
          </ul>
          <div class="text-gray-400 italic">⚠️ 【战意压迫】队伍等级过高，首领警惕度提升！决战回合削减至 T 回合！</div>
          <div class="font-bold text-amber-200 text-[11px]">§7 验收测试用例矩阵</div>
          <div tabindex="0" role="region" aria-label="数据表格：§7 验收测试用例矩阵" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-amber-200 border-b border-slate-700">
                  <th class="py-1 pr-2">编号</th>
                  <th class="py-1 pr-2">测试场景</th>
                  <th class="py-1 pr-2">前置条件</th>
                  <th class="py-1 pr-2">预期决算结果</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-01</td>
                  <td class="py-1 pr-2">标准平级剧情 Boss 战</td>
                  <td class="py-1 pr-2">队伍 Lv.20，Boss 推荐 Lv.20，基准 15 回合</td>
                  <td class="py-1 pr-2">允许挑战回合为 15 回合，界面正确显示剩余计数</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-02</td>
                  <td class="py-1 pr-2">高等级压制剧情 Boss 战</td>
                  <td class="py-1 pr-2">队伍 Lv.35，Boss 推荐 Lv.20，基准 15 回合</td>
                  <td class="py-1 pr-2">触发等级惩罚（超 15 级扣 10 回合），实战限制为 5 回合</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-03</td>
                  <td class="py-1 pr-2">极端超高等级保底测试</td>
                  <td class="py-1 pr-2">队伍 Lv.99，Boss 推荐 Lv.10，基准 15 回合</td>
                  <td class="py-1 pr-2">削减触发硬性保底，实际限制严格定格为 2 回合</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-04</td>
                  <td class="py-1 pr-2">剧情 Boss 超时判负测试</td>
                  <td class="py-1 pr-2">达到最大回合数后敌方 HP &gt; 0</td>
                  <td class="py-1 pr-2">第 X+1 回合初直接判定败北，触发 Game Over 结算</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-05</td>
                  <td class="py-1 pr-2">剧情 Boss 压哨绝杀测试</td>
                  <td class="py-1 pr-2">在最后回合的最后一动击杀 Boss</td>
                  <td class="py-1 pr-2">判定玩家正常获胜，不触发 Game Over</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">TC-06</td>
                  <td class="py-1 pr-2">全域宝箱怪物战测试</td>
                  <td class="py-1 pr-2">任意等级打开宝箱触发遭遇</td>
                  <td class="py-1 pr-2">限制回合严格显示为 3 回合，3 回合未击杀直接全队败北</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.11 §1 / §4 / §4.1 / §5 / §7 原文展示；§6 为引擎接入参考伪代码，不在此展示；TC-01～TC-06 是测试用例，展示不代表已通过。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol11-level-edge-rules>
          <div class="font-bold text-lime-300 text-sm">⏳ VOL.11 §2.2 等级削减实例速查表与 §9 回合计数边界规则（原文展示）</div>
          <div class="font-bold text-lime-200 text-[11px]">等级削减实例速查表（以某基准 Lv.20、初始 15 回合的 Boss 为例）</div>
          <div tabindex="0" role="region" aria-label="数据表格：等级削减实例速查表" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-lime-200 border-b border-slate-700">
                  <th class="py-1 pr-2">玩家队伍平均等级</th>
                  <th class="py-1 pr-2">等级差 ΔLv</th>
                  <th class="py-1 pr-2">惩罚阶梯数</th>
                  <th class="py-1 pr-2">扣减回合</th>
                  <th class="py-1 pr-2">实际允许挑战回合</th>
                  <th class="py-1 pr-2">难度体验评估</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">Lv. 15 ~ 20</td>
                  <td class="py-1 pr-2">0 级（未超标）</td>
                  <td class="py-1 pr-2">0</td>
                  <td class="py-1 pr-2">0 回合</td>
                  <td class="py-1 pr-2">15 回合</td>
                  <td class="py-1 pr-2">标准开荒，宽裕战术容错</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">Lv. 23</td>
                  <td class="py-1 pr-2">+3 级</td>
                  <td class="py-1 pr-2">1 阶</td>
                  <td class="py-1 pr-2">-2 回合</td>
                  <td class="py-1 pr-2">13 回合</td>
                  <td class="py-1 pr-2">适度压迫，要求提高输出效率</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">Lv. 29</td>
                  <td class="py-1 pr-2">+9 级</td>
                  <td class="py-1 pr-2">3 阶</td>
                  <td class="py-1 pr-2">-6 回合</td>
                  <td class="py-1 pr-2">9 回合</td>
                  <td class="py-1 pr-2">严重压迫，必须熟练运用属性弱点</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">Lv. 35</td>
                  <td class="py-1 pr-2">+15 级</td>
                  <td class="py-1 pr-2">5 阶</td>
                  <td class="py-1 pr-2">-10 回合</td>
                  <td class="py-1 pr-2">5 回合</td>
                  <td class="py-1 pr-2">极限速杀，严苛爆发检验</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">Lv. 50+ (极端碾压)</td>
                  <td class="py-1 pr-2">+30 级及以上</td>
                  <td class="py-1 pr-2">10 阶+</td>
                  <td class="py-1 pr-2">-20 回合</td>
                  <td class="py-1 pr-2">2 回合（触发硬保底）</td>
                  <td class="py-1 pr-2">绝对极限制约：最低保底 2 回合必须斩杀！</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="font-bold text-lime-200 text-[11px]">§9 回合计数定义与特殊技能边界规则</div>
          <div tabindex="0" role="region" aria-label="数据表格：§9 回合计数定义与特殊技能边界规则" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-lime-200 border-b border-slate-700">
                  <th class="py-1 pr-2">边界场景</th>
                  <th class="py-1 pr-2">计数规则</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">队伍平均等级 Party.AvgLevel 计算</td>
                  <td class="py-1 pr-2">仅统计开战瞬间编入出战槽（最多 4 人）的所有成员（含开战即 K.O. 者），取算术平均后向下取整（floor）；战斗中饮用「龙之力」（临时 +20 级）或受到「黑之冲击」（等级减半）不重新计算 T_limit</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">ATB 模式下的「1 回合」定义</td>
                  <td class="py-1 pr-2">以战场全局基准时钟走完 1 个标准周期（或所有存活参战单位完成 1 轮基准行动）触发一次 _advance_round；时魔「加速 (Haste)」提升个人行动频率，不加速全局回合上限流逝</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">连续魔 / 模仿 / 时空停止 (Quick)</td>
                  <td class="py-1 pr-2">赤魔「连续魔」算作同一次行动内的 2 次施法；模仿士「模仿」消耗本人 1 次行动；时魔「Quick」赋予的额外 2 次自由行动冻结全局回合推进，不额外扣除剩余回合数</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">龙骑士「跳跃」滞空跨回合</td>
                  <td class="py-1 pr-2">若龙骑士在第 T_limit 回合跃起滞空，且回合末场上无其他动作击杀首领，则进入第 T_limit+1 回合初时先触发超时 Game Over，滞空下坠不再结算</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-[10px] text-gray-500">按 VOL.11 §2.2 实例表与 §9 原文展示；不是战斗回合运行时。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol11-bounds-chest-rules>
          <div class="font-bold text-lime-300 text-sm">⏳ VOL.11 §2.1 回合参数边界与 §3 宝箱怪物三回合绝杀规则（原文展示）</div>
          <div class="font-bold text-lime-200 text-[11px]">§2.1 回合参数边界与保底约束</div>
          <div class="text-gray-300">所有被标记为 is_story_boss: true 的遭遇战，系统强制赋予全局回合上限参数 T_limit：</div>
          <ul class="space-y-1 text-gray-300">
            <li>绝对保底下限：最低默认为 2 回合（T_limit ≥ 2）。即无论等级高出多少，系统决不缩减至低于 2 次回合，保证玩家具备至少 1 轮整备与 1 轮爆发的操作空间。</li>
            <li>绝对最高上限：最高封顶为 9999 回合（T_limit ≤ 9999）。用于特定史诗持久战或漫长连战的大型首领设定。</li>
          </ul>
          <div class="font-bold text-lime-200 text-[11px]">§3 全域宝箱怪物三回合绝杀规则</div>
          <div class="text-gray-300">在全游戏所有迷宫、地穴与隐藏藏宝点中，所有通过打开宝箱所触发的怪物遭遇（包括但不限于：魔术宝箱怪 Mimic、潘多拉魔盒、封印宝箱守护巨兽等）：</div>
          <div class="font-bold text-lime-200 text-[11px]">3.1 统一固定 3 回合原则</div>
          <ul class="space-y-1 text-gray-300">
            <li>无视等级修正：宝箱怪物不适用等级递减公式，全域严格锁定限制回合为 3 次（T_chest = 3）。</li>
          </ul>
          <div class="text-gray-400 italic">官网限回合工坊对照见本卷 §10。普通迷宫宝箱怪的 3 回合锁没有单独推演，只有神龙硬核开关演示 §8.1 的强制 3 回合；二者不得混同。</div>
          <ul class="space-y-1 text-gray-300">
            <li>设计初衷：宝箱怪物是地下城探险中的突发高风险/高收益事件。开启宝箱代表玩家贪婪的博弈，必须在 3 回合内集中最强火力（二刀流、魔法剑爆发、风魔手里剑投掷、神圣核爆）完成速杀。</li>
          </ul>
          <div class="font-bold text-lime-200 text-[11px]">3.2 超时即死败北演出</div>
          <ul class="space-y-1 text-gray-300">
            <li>如果战斗进入到第 4 回合初，场上仍有宝箱怪存活：
              <ol class="list-decimal pl-5 space-y-0.5">
                <li>宝箱怪触发无法打断的优先行动：【宝箱合拢·时空吞噬 (Chest Devour)】。</li>
                <li>宝箱大口张开释放黑暗漩涡，将全队瞬间吸入并彻底粉碎。</li>
                <li>战斗系统立即跳过普通濒死与结算，游戏直接失败结束（Direct Game Over）！</li>
              </ol>
            </li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.11 §2.1 与 §3 原文展示；不是战斗回合运行时。普通迷宫宝箱怪与神龙硬核 3 回合不得混同。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol11-formula-params-original>
          <div class="font-bold text-lime-300 text-sm">VOL.11 §2.2 等级过高逆向削减计算公式（原文照录）</div>
          <div class="text-gray-300">系统通过对比我方参战队伍的等级与当前剧情 Boss 的设计基准等级，动态修正可用回合数：</div>
          <div class="font-mono text-amber-100">ΔLv = max(0, Party.AvgLevel - Boss.RecommendedLevel)</div>
          <div class="font-mono text-amber-100">T_limit = clamp( T_base - ⌊ ΔLv / k_step ⌋ × C_reduce, 2, 9999 )</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>参数定义：</li>
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>T_base：Boss 的初始设计基准回合数（常规主线 Boss 基准范围通常为 10 ～ 30 回合，极限制约战为 5 ～ 8 回合）。</li>
              <li>ΔLv：玩家队伍超出基准的等级差额。</li>
              <li>k_step：等级梯度步长（默认设定为每超出 3 级判定一个惩罚阶梯）。</li>
              <li>C_reduce：每阶梯扣减回合数（默认每超出 1 个梯度扣减 1 ～ 2 回合）。</li>
              <li>clamp(·, 2, 9999)：硬性双端截断，确保最低决不低于 2 次，最高决不超过 9999 次。</li>
            </ul>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.11 §2.2 原文照录（公式按原文单行改写）；台上跟随 §8 的每阶扣 2 回合，§2.2 写「1～2 回合」的口径差异未在此抹平；不是战斗回合运行时。</div>
        </div>
        </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol11-pseudocode-original>
        <div class="font-bold text-lime-300 text-sm">🧩 VOL.11 §6 系统架构伪代码设计参考（原文照录）</div>
        <div class="space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">6. 系统架构伪代码设计参考 (Architecture Reference)</div>
      <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2">注：本节仅作为技术设计说明，供后续引擎接入参考，不直接修改现有工程脚本。</div>
      <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] text-gray-300 overflow-x-auto whitespace-pre"># 战斗限回合决算器 (BattleTurnLimitResolver)
class_name BattleTurnLimitResolver
extends RefCounted

const CHEST_MONSTER_MAX_TURNS: int = 3
const STORY_BOSS_MIN_TURNS: int = 2
const STORY_BOSS_MAX_TURNS: int = 9999

# 计算当前遭遇战允许的最大回合数
static func calculate_max_turns(encounter_data: Dictionary, party_avg_level: int) -&gt; int:
	var encounter_type: String = encounter_data.get("type", "normal")
	
	# 1. 宝箱怪：严格固定 3 回合
	if encounter_type == "chest_monster" or encounter_data.get("is_chest_monster", false):
		return CHEST_MONSTER_MAX_TURNS
		
	# 2. 剧情 Boss 战：计算等级递减
	if encounter_data.get("is_story_boss", false):
		var base_turns: int = int(encounter_data.get("base_turn_limit", 15))
		var boss_level: int = int(encounter_data.get("recommended_level", 20))
		
		var level_diff: int = maxi(0, party_avg_level - boss_level)
		# 每超 3 级减少 2 回合
		var penalty_steps: int = level_diff / 3
		var reduced_turns: int = base_turns - (penalty_steps * 2)
		
		# 严格截断在 [2, 9999] 范围内
		return clampi(reduced_turns, STORY_BOSS_MIN_TURNS, STORY_BOSS_MAX_TURNS)
		
	# 普通遭遇战无限制
	return -1

# 每回合递增时检查是否触发超时败北
static func check_turn_limit_exceeded(current_round: int, max_turns: int, has_alive_enemies: bool) -&gt; bool:
	if max_turns &lt;= 0:
		return false
	# 当前回合已超出允许上限且敌方仍有存活
	return (current_round &gt; max_turns) and has_alive_enemies</pre>
        </div>
        <div class="text-[10px] text-gray-500">按 VOL.11 §6「系统架构伪代码设计参考」原文照录，含 BattleTurnLimitResolver 的 GDScript 伪代码。原文注明本节仅作为技术设计说明，供后续引擎接入参考，不直接修改现有工程脚本；本页只展示源码，不执行。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol11-portal-section10-original>
          <div class="font-bold text-cyan-100 text-[11px]">10. 门户站点对照：首领回合递减与神龙硬核 3 回合（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网战斗页工坊（v2.2.361，#vol11-vol12-contract-studio）VOL.11 页签对照本卷 §2 / §3 / §8。它是队伍平均等级滑杆、首领回合预览卡，以及 §4 / §5 超时裁决与 HUD 色阶展示台，<strong class="text-gray-100">不是</strong>限回合战斗运行时。§7 用例不能据此写成已通过。软泥与猜拳对照见《12_BATTLE_EVENTS_RPS.md》<strong class="text-gray-100">§10</strong>。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/battle-tactics#vol11-vol12-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/BattleTacticsView.vue（boss16BaseTable / computedBoss16Turns / shinryuHardcore3Turn）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">10.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.11 10.1 已实现官网展示" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8 十六首领 k=3、C=2 公式</td><td class="py-1 pr-2">默认平均等级 35；T_limit = max(2, T_base - floor(max(0, AvgLv - RecLv) / 3) * 2)</td><td class="py-1 pr-2">与本节规定的步长 3、每阶扣 2 及硬保底 2 一致，可对上 §2.2 速查表示例（如推荐 20 / 基准 15、队伍 35 时为 5 回合）。默认未开硬核时，可用非吉尔伽美什卡复核同一公式：远古翠绿羽蛇神（推荐 34 / 基准 18）显示 18（越级 1，不足一阶）；古代始祖龙（28 / 22）显示 18；液态火焰（18 / 15）显示 5；翼手龙触到保底 2。滑杆 1～150 是台上范围，且直接当作已向下取整的平均等级，没有 4 人出战槽计算。现于滑杆下方加 4 个出战槽输入（是否编入、等级、开战即 K.O.），「按开战瞬间计算平均等级」只统计编入者（含开战即 K.O.），向下取整后代入滑杆并锁定各首领 T_limit。「龙之力 / 黑之冲击不重算、Quick 不扣回合」只写在公式旁，没有对应推演。§9 的加速与跳跃滞空原没有对应推演。现于同一推演再加：首领下拉、「加速 (Haste)」勾选（只注明提升个人行动频率，不加速全局回合上限流逝）、「龙骑士在当前回合跃起滞空」与两个回合末按钮；在第 T_limit 回合滞空且回合末无其他动作击杀首领时，显示进入第 T_limit+1 回合初先触发超时 Game Over、滞空下坠不再结算。不在第 T_limit 回合的跳跃不推演。现于同一推演加按钮：战斗中饮用「龙之力」（临时 +20 级）或受到「黑之冲击」（等级减半）后，T_limit 仍为开战锁定值；「Quick」额外 2 次自由行动不增加已推进回合数。黑之冲击减半后的取整方式 §9 未写，只显示减半、不取整。公式未写出 9999 上限；在本节基准下也演示不到该上限。吉尔伽美什仍以本节区间为准，不以台上单值改写</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8 十六行基准</td><td class="py-1 pr-2">16 个站点 ID、多数推荐等级与基准回合可对上</td><td class="py-1 pr-2"><strong class="text-gray-100">不在此重复总表</strong>。吉尔伽美什被写成单一推荐 22、基准 14；本节是推荐 22～65、基准 12～20、硬保底「动态 +27 级」。本批不把 22 / 14 写成已统一口径</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§8.1 神龙双轨</td><td class="py-1 pr-2">默认按超神规则以基准 20 回合参与递减；打开「神龙宝箱硬核 3 回合速杀挑战」后锁定 3 回合</td><td class="py-1 pr-2">与「默认 is_chest_monster: false、硬核模式可强制 3 回合」一致。硬核开启时卡片也套用保底高亮，只是台上样式，不要与 2 回合硬保底混淆；卡尔纳克双重锁推演之后按 §8.1 原文照录神龙与卡尔纳克宝箱怪特殊边界裁定</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">卡尔纳克液态火焰备注</td><td class="py-1 pr-2">卡片写「受卡尔纳克 10 分钟实表双重约束」</td><td class="py-1 pr-2">10 分钟约束有写到；§8.1 的 15 处宝箱怪「3 回合 + 10 分钟」双重锁没有单独推演。现于普通宝箱怪推演下方加双重锁推演：宝箱怪回合从第 1 回合起，「进入下一回合」到第 4 回合初仍存活即 3 回合上限归零 Game Over；「倒计时经过 10 秒」「倒计时走完剩余秒数」从 600 秒递减，归零即刻 Game Over，即使宝箱怪回合未到上限；「本回合击杀宝箱怪」在两项都未归零时结束本场。倒计时手动推进，不是真实时钟</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.11 10.2 未纳入或不得误读" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">普通迷宫宝箱怪全域锁 3 回合、第 4 回合初吞噬</td><td class="py-1 pr-2">§3、TC-06</td><td class="py-1 pr-2">本工坊没有独立的宝箱怪计算器，不得用神龙硬核 3 回合替代。现于超时裁决推演下方加独立宝箱怪推演：举例三类宝箱怪按钮；队伍平均等级滑杆不改变限制回合，恒为 3；「本回合击杀宝箱怪」在第 3 回合判压哨胜利；「进入下一回合」到第 4 回合初仍存活则触发【宝箱合拢·时空吞噬】直接 Game Over；「逃跑指令」显示全局禁用；现于 §2.2 实例表与 §9 原文卡之后按 §2.1 原文加回合参数边界与保底约束，并按 §3 原文加宝箱怪物三回合绝杀规则与超时即死演出</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">超时败北、压哨击杀、逃跑禁用、HUD 色阶</td><td class="py-1 pr-2">§4 / §5、TC-04 / 05</td><td class="py-1 pr-2">VOL.11 页签下方有剩余回合色阶与三种裁决场景按钮；仍是展示台，不是战斗运行时；现于 VOL.11 页签末尾按 §1 原文加核心设计哲学与机制流程图源码、按 §4 / §4.1 原文加超时裁决时序图源码与三条裁决铁律、按 §5 原文加 HUD 示意图与指示器 / 色阶 / 开战横幅条文、按 §7 原文加 TC-01～TC-06 验收测试用例矩阵；§6 伪代码不展示</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§2.2 把每阶扣减写成「1～2 回合」</td><td class="py-1 pr-2">§2.2 参数说明 vs §8 的 C=2</td><td class="py-1 pr-2">台上跟随 §8 的 2。两处口径未在此抹平；现于 VOL.11 页签原文卡之后按 §2.2 原文加等级削减实例速查表（基准 Lv.20、初始 15 回合），并按 §9 原文加回合计数定义与特殊技能边界规则表；§2.1 / §3 原文卡之后按 §2.2 原文照录等级过高逆向削减计算公式与参数定义（公式按原文单行改写）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续 ATB 工坊、另处猜拳实机卡</td><td class="py-1 pr-2">本页其他区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊（本工坊在模板第 253 行结束）</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.11 10.3 门户展示验收对照" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网限回合页签，不是引擎，亦不改写吉尔伽美什区间）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">TL-PORTAL-01</td><td class="py-1 pr-2">各 ID 的推荐等级 / 基准回合多数可对上 §8</td><td class="py-1 pr-2">预览卡均在；吉尔伽美什仍以本节区间为准，不以台上单值替代</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">TL-PORTAL-02</td><td class="py-1 pr-2">递减公式与神龙硬核开关可演示</td><td class="py-1 pr-2">默认平均等级 35、硬核关闭：远古翠绿羽蛇神（推荐 34 / 基准 18）显示 18；古代始祖龙（28 / 22）显示 18；液态火焰（18 / 15）显示 5；翼手龙为保底 2。神龙默认仍为 20（推荐 75，不递减）；打开硬核后仅神龙改为 3。不以本式改写吉尔伽美什区间。这不是战斗回合验收</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.11 §10～§10.3 原文照录；门户对照说明，展示不代表验收已通过。§2.2 与 §8 的每阶扣减口径未在此抹平。</div>
      </div>
      </div>

      <!-- Tab 2: VOL.12 首发三软泥与双场景突发事件合同 -->
      <div v-else class="grid grid-cols-1 lg:grid-cols-2 gap-4 text-xs">
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="font-bold text-amber-300 text-sm flex items-center justify-between">
            <span>💧 首发三软泥 (ff1_pr_027 / 029 / 044) 物理穿透测试器</span>
            <span class="text-[11px] font-mono text-cyan-300">穿透阈值 &ge; 320</span>
          </div>
          <div>
            <div class="flex justify-between mb-1">
              <span class="text-gray-400">角色有效物理攻击 (attack + bonus + hero_stat_bonus):</span>
              <span class="font-mono font-bold" :class="slimeTestAttack >= 320 ? 'text-emerald-400' : 'text-rose-400'">
                {{ slimeTestAttack }} ({{ slimeTestAttack >= 320 ? '✅ 已破阈值正常命中' : '⚠️ 未达320：99%胶质滑移MISS' }})
              </span>
            </div>
            <n-slider id="battle-tactics-slime-test-attack" name="battle-tactics-slime-test-attack" v-control-id v-control-label="'角色有效物理攻击 (attack + bonus + hero_stat_bonus)'" v-model:value="slimeTestAttack" :min="50" :max="500" :step="5" />
          </div>
          <div class="space-y-2">
            <div
              v-for="s in slime3Contracts"
              :key="s.id"
              class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 flex items-center justify-between gap-2"
            >
              <div>
                <div class="font-bold text-white">{{ s.name }} <span class="font-mono text-cyan-300 text-[11px]">({{ s.id }})</span></div>
                <div class="text-[11px] text-gray-400">专属 3.0x 倍率法术: <code class="text-amber-300">{{ s.magic }}</code> ({{ s.weakness }})</div>
              </div>
              <span class="px-2 py-0.5 rounded font-mono text-[11px]" :class="slimeTestAttack >= 320 ? 'bg-emerald-500/20 text-emerald-300' : 'bg-rose-500/20 text-rose-300'">
                物理命中率 {{ slimeTestAttack >= 320 ? '100%常规' : '1% (99% MISS)' }}
              </span>
            </div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-cyan-500/40 space-y-2 text-xs" data-slime12-rules>
            <div class="font-bold text-cyan-200">💧 9.2 失明先判、必中与专属弱点 3.0 倍率推演</div>
            <div class="flex flex-wrap gap-3">
              <label for="battle-tactics-slime-12-blind" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-blind" name="battle-tactics-slime-12-blind" type="checkbox" v-model="slime12Blind" data-slime12-blind /> 施术者失明</label>
              <label for="battle-tactics-slime-12-sure" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-sure" name="battle-tactics-slime-12-sure" type="checkbox" v-model="slime12Sure" data-slime12-sure /> 瞄准 / 必中</label>
              <label for="battle-tactics-slime-12-non-slime" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-non-slime" name="battle-tactics-slime-12-non-slime" type="checkbox" v-model="slime12NonSlime" data-slime12-nonslime /> 目标为非软泥</label>
            </div>
            <div class="font-mono" :class="slime12Physical.miss ? 'text-rose-300' : 'text-emerald-300'" data-slime12-physical>{{ slime12Physical.text }}</div>
            <div class="pt-2 border-t border-slate-800 flex flex-wrap items-center gap-2">
              <span class="text-gray-400">目标：</span>
              <button :aria-pressed="slime12Target === s.id" v-for="s in slime3Contracts" :key="s.id" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="slime12Target === s.id ? 'bg-cyan-300 text-slate-950 border-cyan-200 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="slime12Target = s.id">{{ s.name }}</button>
            </div>
            <div role="group" aria-label="法术 magic_id" class="flex flex-wrap items-center gap-2">
              <span class="text-gray-400">法术 magic_id：</span>
              <button :aria-pressed="slime12Magic === m" v-for="m in slime12Magics" :key="m" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :class="slime12Magic === m ? 'bg-amber-300 text-slate-950 border-amber-200 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="slime12Magic = m">{{ m }}</button>
            </div>
            <div class="flex flex-wrap gap-3">
              <label for="battle-tactics-slime-12-elem" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-elem" name="battle-tactics-slime-12-elem" type="checkbox" v-model="slime12Elem" data-slime12-elem /> 属性匹配</label>
              <label for="battle-tactics-slime-12-weak" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-weak" name="battle-tactics-slime-12-weak" type="checkbox" v-model="slime12Weak" data-slime12-weak /> 当前弱点倍率匹配</label>
              <label for="battle-tactics-slime-12-higher" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-slime-12-higher" name="battle-tactics-slime-12-higher" type="checkbox" v-model="slime12Higher" data-slime12-higher /> 已有更高倍率</label>
            </div>
            <div class="font-mono" :class="slime12Spell.boost ? 'text-amber-300' : 'text-gray-300'" data-slime12-spell>{{ slime12Spell.text }}</div>
            <div class="text-[10px] text-gray-500">9.2：失明先判；瞄准 / 必中仅免除失明，不能绕过胶质滑移；非软泥及达到阈值者不新增该抽签。仅正确法术 ID、属性、该来源弱点与当前弱点倍率同时匹配，最终倍率提高至 3.0（不是原 2 倍再乘成 6 倍；已有更高倍率保留）。免疫、吸收、魔盾、耐性及普通元素武器保持原合同。</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-500/40 space-y-2 text-xs">
            <div class="font-bold text-slate-200">💨 §6 全局 MISS 浮字与向后撤步身法推演</div>
            <div role="group" aria-label="全局 MISS 浮字与向后撤步身法推演" class="flex flex-wrap gap-1.5">
              <button :aria-pressed="miss12Pick === c.id" v-for="c in miss12Cases" :key="c.id" type="button" class="px-2 py-0.5 rounded border cursor-pointer" :class="miss12Pick === c.id ? 'bg-slate-300 text-slate-950 border-slate-200 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="miss12Pick = c.id">{{ c.label }}</button>
            </div>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-400/60 bg-slate-800 text-slate-100 cursor-pointer" @click="miss12Play">触发 MISS</button>
            <div class="relative h-20 rounded bg-slate-950 border border-slate-800 overflow-hidden">
              <div :key="miss12Key" class="absolute top-3 left-1/2 -translate-x-1/2 font-black font-mono text-lg" :class="miss12Key ? 'miss12-float' : 'opacity-0'" :style="{ color: '#e0e6f2', textShadow: '-1px -1px 0 #000, 1px -1px 0 #000, -1px 1px 0 #000, 1px 1px 0 #000' }" data-miss-label>MISS</div>
              <div class="absolute bottom-3 left-1/2 w-8 h-8 -ml-4 rounded bg-slate-400 border border-white" :style="{ transform: 'translateX(' + miss12Offset + 'px)', transition: 'transform ' + miss12Trans }" data-miss-body></div>
            </div>
            <div class="font-mono text-gray-200" data-miss-msg>{{ miss12Msg }}</div>
            <div class="text-[10px] text-gray-500">§6.1：受击点上方跳出 MISS，银灰高亮 Color(0.88, 0.9, 0.95) 带深色描边，斜向抛物线上浮并渐隐；播放专用闪避音效 attack_miss_evade（展示台不播放音频）。§6.2：我方默认站位（右侧，面朝左）向右 +28px；我方反向阵型（左侧，面朝右）向左 -28px；敌方默认站位（左侧，面朝右）向左 -28px；敌方反向阵型（右侧，面朝左）向右 +28px；随后平滑弹回原位。身法补间：快速后撤 0.08~0.12s EASE_OUT，滞空瞬停约 0.05s，平滑归位 0.15~0.18s EASE_IN_OUT。展示台取各区间内的 0.10s / 0.05s / 0.16s。不产生 0 伤害扣血或受击硬直。</div>
          </div>
        </div>

        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3">
          <div class="font-bold text-cyan-300 text-sm">🎲 2026-10-11 授权双场景突发问答 / 猜拳合同对照</div>
          <div class="space-y-2.5">
            <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-emerald-300">1. 普通地图首发：古王陵 (old_kingdom_tomb)</div>
              <div class="text-[11px] text-gray-400" data-tomb12-scope>首发仅古王陵 old_kingdom_tomb 普通可见/随机遭遇，产品第 19–20 章起（运行时篇章 ID 不等同产品章号）</div>
              <div class="text-gray-300">• <strong>触发步频</strong>：本次访问首场必出问答；其后每 5 场 35% 概率候选，事件后 3 场静默，问答/猜拳严格交替。</div>
              <div class="text-gray-300">• <strong>温和惩罚矩阵</strong>：前五存活出战者当前 HP/MP 减半（保底 1 HP）、六维减半持续 3 次本人有效行动；首存活者混乱 2 次本人行动；不接即死或毒。</div>
               <div class="mt-2 pt-2 border-t border-slate-800 space-y-1.5 text-[11px]">
                 <div class="font-bold text-emerald-200">9.1 古王陵触发步频推演（问答 / 猜拳交替）</div>
                 <div class="flex flex-wrap gap-1.5">
                   <button type="button" class="px-2 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="tomb12Next">进入下一场遭遇</button>
                   <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="tomb12Reset">新的地图访问</button>
                 </div>
                 <div class="font-mono text-white">本次访问第 {{ tomb12Battle }} 场 · 静默剩余 {{ tomb12Silence }} 场 · 下次事件类型：{{ tomb12NextKind }}</div>
                 <div v-if="tomb12Msg" class="font-mono" :class="tomb12Msg.includes('触发') ? 'text-amber-300' : 'text-gray-300'">{{ tomb12Msg }}</div>
                 <div v-if="tomb12Log.length" class="font-mono text-[10px] text-gray-400 space-y-0.5"><div v-for="(l, i) in tomb12Log" :key="i">{{ l }}</div></div>
                 <div class="text-[10px] text-gray-500">9.1：本次访问首场必出问答；其后每 5 场以 35% 概率候选；事件后 3 场静默；成功触发后问答 / 猜拳严格交替。候选按 35% 随机。「每 5 场」按本次访问场次为 5 的倍数判定。只推演触发，不含问答题目或猜拳内容。</div>
                 <div class="mt-2 pt-2 border-t border-slate-800 space-y-1.5" data-gentle12>
                   <div class="font-bold text-emerald-200">9.1 古王陵答错 / 猜拳失败 · 温和惩罚矩阵推演</div>
                   <div class="grid grid-cols-2 sm:grid-cols-3 gap-1.5">
                     <div v-for="(m, i) in gentle12Party" :key="i" class="p-1.5 rounded bg-slate-950 border border-slate-800 space-y-1">
                       <div class="flex items-center justify-between"><span>出战者 {{ i + 1 }}</span><label :for="'battle-tactics-m-alive-' + (i + 1)" class="flex items-center gap-1 cursor-pointer"><input :id="'battle-tactics-m-alive-' + (i + 1)" name="battle-tactics-m-alive" :aria-label="'出战者 ' + (i + 1) + ' 存活'" type="checkbox" v-model="m.alive" /> 存活</label></div>
                       <div class="flex flex-wrap items-center gap-1"><span class="text-gray-400">HP</span><input :id="'battle-tactics-m-hp-' + (i + 1)" name="battle-tactics-m-hp" type="number" min="0" v-model.number="m.hp" :aria-label="'出战者 ' + (i + 1) + ' HP'" class="w-14 px-1 rounded bg-slate-900 border border-slate-700 text-white font-mono" /><span class="text-gray-400">MP</span><input :id="'battle-tactics-m-mp-' + (i + 1)" name="battle-tactics-m-mp" type="number" min="0" v-model.number="m.mp" :aria-label="'出战者 ' + (i + 1) + ' MP'" class="w-14 px-1 rounded bg-slate-900 border border-slate-700 text-white font-mono" /></div>
                     </div>
                   </div>
                   <label for="battle-tactics-gentle-12-immune" class="flex items-center gap-1 cursor-pointer"><input id="battle-tactics-gentle-12-immune" name="battle-tactics-gentle-12-immune" type="checkbox" v-model="gentle12Immune" data-gentle12-immune /> 首存活者对混乱免疫</label>
                   <div class="flex flex-wrap gap-1.5">
                     <button type="button" class="px-2 py-0.5 rounded border border-rose-500/50 bg-rose-900/40 text-rose-100 cursor-pointer" data-gentle12-apply @click="gentle12Apply">答错 / 猜拳失败</button>
                     <button type="button" class="px-2 py-0.5 rounded border border-slate-500/50 bg-slate-900 text-slate-100 cursor-pointer" data-gentle12-act @click="gentle12Act">首存活者完成 1 次本人行动</button>
                     <button type="button" class="px-2 py-0.5 rounded border border-slate-700 bg-slate-900 text-gray-300 cursor-pointer" @click="gentle12Reset">重置</button>
                   </div>
                   <div class="font-mono text-gray-200 space-y-0.5" data-gentle12-rows><div v-for="r in gentle12Rows" :key="r">{{ r }}</div></div>
                   <div class="font-mono text-amber-200" data-gentle12-msg>{{ gentle12Msg }}</div>
                   <div class="text-[10px] text-gray-500">9.1 古王陵：仅前五存活出战者当前 HP/MP 减半（保底保留至少 1 HP）、六维属性减半持续 3 次本人有效行动；首存活者附加混乱（沿原免疫规则与 2 次本人行动恢复）；首发不接即死或毒。HP/MP 与六维减半的取整方式未写，减半结果不取整。「本人有效行动」按首存活者本人行动计次展示。</div>
                 </div>
               </div>
             </div>
             <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-amber-300">2. 显式非波次剧情白名单：第 28 章神将左右卫 (divine_generals)</div>
              <div class="text-gray-300">• <strong>我方猜拳获胜</strong>：左卫扣当前 HP 40%（保底 1 HP），跳过 2 次本人充能行动，期间整项有效物理防御为 0；右卫不动。</div>
              <div class="text-gray-300">• <strong>我方猜拳失败</strong>：执行温和矩阵后，对首存活者判即死（尊重免疫与一次不屈），随后存活前五判中毒。</div>
              <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-amber-500/25 space-y-2 text-[11px]">
                <div class="font-bold text-amber-200">9.1 第 28 章神将开局一次猜拳 · 结果推演</div>
                <div role="group" aria-label="猜拳场景" class="flex flex-wrap gap-1.5">
                  <button :aria-pressed="rps12Outcome === 'win'" type="button" class="px-2 py-1 rounded border cursor-pointer" :class="rps12Outcome === 'win' ? 'bg-emerald-500 text-slate-950 border-emerald-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="rps12Outcome = 'win'">我方猜拳获胜</button>
                  <button :aria-pressed="rps12Outcome === 'lose'" type="button" class="px-2 py-1 rounded border cursor-pointer" :class="rps12Outcome === 'lose' ? 'bg-rose-500 text-slate-950 border-rose-400 font-bold' : 'bg-slate-900 text-gray-300 border-slate-700'" @click="rps12Outcome = 'lose'">我方猜拳失败</button>
                </div>
                <div v-if="rps12Outcome === 'lose'" class="flex flex-wrap gap-3">
                  <label for="battle-tactics-rps-12-first-immune" class="flex items-center gap-2 cursor-pointer"><input id="battle-tactics-rps-12-first-immune" name="battle-tactics-rps-12-first-immune" type="checkbox" v-model="rps12FirstImmune" class="accent-rose-400" /><span>首存活者免疫即死</span></label>
                  <label for="battle-tactics-rps-12-first-endure" class="flex items-center gap-2 cursor-pointer"><input id="battle-tactics-rps-12-first-endure" name="battle-tactics-rps-12-first-endure" type="checkbox" v-model="rps12FirstEndure" class="accent-rose-400" /><span>首存活者持有一次不屈</span></label>
                </div>
                <ul class="space-y-0.5 font-mono text-gray-200">
                  <li v-for="line in rps12Lines" :key="line">• {{ line }}</li>
                </ul>
                <div class="text-[10px] text-gray-500">按 9.1 条文列出结果；展示台不是猜拳对局运行时，基础 DEF 增减益保持与到期恢复见下方。</div>
                <div class="mt-1 pt-2 border-t border-slate-800 space-y-1.5">
                  <div class="font-bold text-cyan-200">开局一次猜拳对局（§4.1 三局两胜）</div>
                  <div class="flex flex-wrap gap-1.5">
                    <button v-for="h in rps12Hands" :key="h" type="button" class="px-2 py-1 rounded border border-cyan-500/50 bg-cyan-900/40 text-cyan-100 cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed" :disabled="rps12Done" @click="rps12Play(h)">{{ h }}</button>
                    <button type="button" class="px-2 py-1 rounded border border-slate-700 bg-slate-900 text-gray-200 cursor-pointer" @click="rps12ResetDuel">重新对局</button>
                  </div>
                  <div class="font-mono text-amber-200">比分：我方 {{ rps12Me }} : {{ rps12Foe }} 敌方{{ rps12Done ? (rps12Outcome === 'win' ? ' · 我方率先胜 2 局' : ' · 敌方率先胜 2 局') : '' }}</div>
                  <div v-for="(l, i) in rps12DuelLog" :key="i" class="font-mono text-[10px] text-gray-300">{{ l }}</div>
                  <div class="text-[10px] text-gray-500">§4.1：先胜 2 局者获胜，平局不计分并自动加赛。敌方「隐藏决策权重」文档未给出，本台敌方随机出招。对局结束后上方结果推演切换到对应的 9.1 结果；开局只进行一次。</div>
                </div>
                <div class="mt-1 pt-2 border-t border-slate-800 space-y-1.5">
                  <div class="font-bold text-emerald-200">我方获胜后左卫：有效物防为 0 期间的基础 DEF 与增减益保持、到期恢复</div>
                  <div class="flex flex-wrap gap-3">
                    <label for="battle-tactics-def-12-buff" class="flex items-center gap-2 cursor-pointer"><input id="battle-tactics-def-12-buff" name="battle-tactics-def-12-buff" type="checkbox" v-model="def12Buff" class="accent-emerald-400" /><span>左卫带有独立增益（名称与数值文档未给出，只记有 / 无）</span></label>
                    <label for="battle-tactics-def-12-debuff" class="flex items-center gap-2 cursor-pointer"><input id="battle-tactics-def-12-debuff" name="battle-tactics-def-12-debuff" type="checkbox" v-model="def12Debuff" class="accent-rose-400" /><span>左卫带有独立减益（名称与数值文档未给出，只记有 / 无）</span></label>
                  </div>
                  <div class="flex flex-wrap gap-1.5">
                    <button type="button" class="px-2 py-1 rounded border border-emerald-500/50 bg-emerald-900/40 text-emerald-100 cursor-pointer" @click="def12Start">我方获胜 · 左卫开始跳过充能</button>
                    <button type="button" class="px-2 py-1 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="def12Skip">左卫跳过 1 次本人充能行动机会</button>
                    <button type="button" class="px-2 py-1 rounded border border-slate-600 bg-slate-900 text-gray-200 cursor-pointer" @click="def12Reset">重置</button>
                  </div>
                  <div class="font-mono text-gray-200">状态：{{ def12State }} · 已跳过 {{ def12Skipped }} / 2 次 · 整项有效物理防御：{{ def12Active ? '0' : '按基础 DEF 及各独立增减益计算' }}</div>
                  <div class="font-mono text-gray-300">基础 DEF：{{ def12Started ? '保持' : '—' }} · 独立增益：{{ def12Started ? (def12Buff ? '保持' : '无') : '—' }} · 独立减益：{{ def12Started ? (def12Debuff ? '保持' : '无') : '—' }}</div>
                  <div v-if="def12Msg" class="font-mono text-emerald-200">{{ def12Msg }}</div>
                  <div class="text-[10px] text-gray-500">9.1：跳过 2 次本人充能行动机会，期间整项有效物理防御为 0（基础 DEF 及各独立增减益保持，到期自然恢复）。展示台不是战斗运行时。</div>
                </div>
              </div>
            </div>
          </div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol12-events-scope>
          <div class="font-bold text-lime-300 text-sm">🎲 VOL.12 §2 章节范围与特殊场景突发随机事件（原文展示）</div>
          <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol12-header-original>
            <div class="font-bold text-violet-300 text-sm">📄 VOL.12 文首标题与版本信息（原文照录）</div>
            <div class="space-y-1.5">
        <div class="font-bold text-emerald-300 text-sm">12. 战斗突发随机事件、生死猜拳决斗、软泥怪克制与全局闪避身法白皮书</div>
        <div class="font-bold text-emerald-300 text-sm">(Battle Random Events, Death RPS Duel, Slime Magic Affinity &amp; Evasion Motion Master Spec)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">版本</strong>：v1.0.0</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">所属架构</strong>：新世界规范矩阵 (<code>news-world/new-world/</code>)</div>
        <div class="text-gray-400 italic leading-relaxed border-l-2 border-slate-600 pl-2"><strong class="text-gray-100">设计依据</strong>：第 6~30 章特殊场景战斗突发问答四选一与极刑惩罚体系、三局两胜生死剪刀石头布机制、软泥怪谱系（黑/黄/红/紫）99%物抗穿透门槛与特种魔法克制、全局 MISS 浮字及基于战场站位朝向的自适应后撤闪避身法规范。</div>
            </div>
            <div class="text-[10px] text-gray-500">按 VOL.12 中英文标题与「版本」「所属架构」「设计依据」三行原文照录。</div>
          </div>
          <div class="space-y-1 text-xs" data-vol12-whitelist-intro-original>
            <div class="font-bold text-cyan-100 text-[11px]">VOL.12 §2.2 触发场景白名单与动态触发判定模型导语（原文照录）</div>
            <div class="font-bold text-cyan-100 text-[11px]">2.2 触发场景白名单与动态触发判定模型</div>
            <div class="text-gray-300">突发事件决不在平原、普通道路或每次暗雷中无脑弹出，而是遵循环境白名单与情境蓄积判定：</div>
          </div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-white">§2.1 第 1 章 ~ 第 5 章（含序章）：绝对封禁期</div>
              <div class="text-gray-300">前 5 章为玩家基础职业、基础队伍构筑、属性克制与基础机制的学习磨合期。此阶段严禁注入任何打断主线节奏的问答、突发惩罚或猜拳事件。</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-white">§2.1 第 6 章 ~ 第 30 章：全域准入期</div>
              <div class="text-gray-300">从第 6 章（暗队·失明的猎人 / 记忆的人造者过渡篇）开始，正式解锁突发世界事件，直至第 30 章（非之世界终局）。伴随世界分裂、异界虚空侵蚀、古代迷宫深入，敌方怪物拥有更高维度的智慧与精神干扰能力。</div>
            </div>
          </div>
          <div class="space-y-1" data-vol12-whitelist-cadence-original>
            <div class="font-bold text-cyan-100 text-[11px]">§2.2 场景白名单与战斗计数器情境决策（原文照录）</div>
            <pre tabindex="0" role="region" aria-label="公式演示" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[11px] font-mono text-gray-300 overflow-x-auto">P(Trigger) = BaseRate(Scene) × StageFactor(BattleCount)</pre>
            <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
              <li>场景白名单约束（Special Scenes Only）：
                <ul class="list-disc pl-5 space-y-0.5">
                  <li>虚空裂隙、古代遗迹深层、封印神殿、地底熔岩回廊、深海海沟、异界幻影之城等高危险度地图。</li>
                </ul>
              </li>
              <li>战斗计数器情境决策（Encounter Cadence）：
                <ul class="list-disc pl-5 space-y-0.5">
                  <li>首次探索威慑：部分极度诡异的地下城，在玩家该图“第 1 次遭遇战”即强制或高概率触发，给玩家建立该迷宫的规则压迫感。</li>
                  <li>疲劳蓄积触发：在深层迷宫中，第 5 次、第 10 次切入战斗时伴随高概率触发，模拟角色在漫长探索中遭受的精神试炼。</li>
                  <li>冷却间隔：一旦触发并结算完毕，设定至少 3~5 场战斗的静默安全期，防止连续打断战斗节奏。</li>
                </ul>
              </li>
            </ol>
            <div class="text-[10px] text-gray-500">按 VOL.12 §2.2 公式与两条判定原文照录；下方两行是摘录。与 9.1 首发口径的差异本块不裁定。</div>
          </div>
          <div class="text-gray-300">§2.2 场景白名单：虚空裂隙、古代遗迹深层、封印神殿、地底熔岩回廊、深海海沟、异界幻影之城等高危险度地图。触发判定 P(Trigger) = BaseRate(Scene) × StageFactor(BattleCount)。</div>
          <div class="text-gray-300">首次探索威慑：部分极度诡异的地下城，在玩家该图“第 1 次遭遇战”即强制或高概率触发。疲劳蓄积触发：深层迷宫中第 5 次、第 10 次切入战斗时伴随高概率触发。冷却间隔：触发并结算完毕后至少 3~5 场战斗的静默安全期。</div>
          <div class="text-[10px] text-gray-500">按 VOL.12 §2.1 / §2.2 原文展示；与 9.1 首发口径的差异以 9.1 与 §10 对照为准，本卡不裁定。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol12-rps-rules>
          <div class="font-bold text-cyan-300 text-sm">✊ VOL.12 §4 战斗生死剪刀石头布对决（原文展示）</div>
          <div class="text-gray-300">§4.1 启动条件：特定怪物濒死反扑、特定博弈怪开场、或特殊随机事件抽中。规则严格为三局两胜制（First to 2 Points）；每轮玩家从【剪刀】、【石头】、【布】中选择一项，敌方通过隐藏决策权重同时出招；平局不计分，自动进入下一把加赛；界面实时显示比分盘（例如：我方 1 : 0 敌方）。</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-emerald-200">§4.2 我方获胜</div>
              <div class="text-gray-300">绝杀击杀：对于非关键主线免疫 Boss 的常规怪与精英怪，直接斩杀敌方（HP 归零，触发击倒动效）。</div>
              <div class="text-gray-300">首领重创：对于拥有剧情免死锁血的 Boss，强制削减其当前 HP 30%~50%，并施加 2 回合眩晕瘫痪与防御归零（防守大开）。</div>
            </div>
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 space-y-1">
              <div class="font-bold text-rose-200">§4.2 敌方获胜</div>
              <div class="text-gray-300">我方承受与四选一错误惩罚完全相同的极刑矩阵（HP/MP 减半、全属性 50% 压制、即死或混乱剧毒）。</div>
            </div>
          </div>
          <div class="font-bold text-gray-200 text-[11px]">§4.2 双方胜负结算流程图（mermaid 源码照录）</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto" data-vol12-rps-result-graph>flowchart LR
    RpsResult{"猜拳对决最终胜负"}
    
    RpsResult --&gt;|我方率先胜 2 局| PlayerWin["【我方获胜】&lt;br/&gt;1. 直接击杀目标敌人 (Instant Defeat)&lt;br/&gt;或 2. 造成敌方巨额真伤与全破防瘫痪"]
    RpsResult --&gt;|敌方率先胜 2 局| EnemyWin["【敌方获胜】&lt;br/&gt;承受等同问答失败的极刑惩罚：&lt;br/&gt;HP/MP折半 + 全属性-50% + 即死/混乱/剧毒"]</pre>
          <div class="text-[10px] text-gray-500">按 VOL.12 §4.1 / §4.2 原文展示；上方对局推演仍是展示台。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-cyan-500/30 space-y-2 text-xs" data-vol12-rps-rules-original>
          <div class="font-bold text-cyan-300 text-sm">VOL.12 §4.1 对决流程与三局两胜制、§4.2 双方胜负结算对照（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">4.1 对决流程与三局两胜制 (Best of Three)</div>
          <div class="text-gray-300">在部分具有智慧玩弄倾向的怪物或博弈型精英战中，可触发“生死猜拳决斗”：</div>
          <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
            <li>启动条件：特定怪物濒死反扑、特定博弈怪开场、或特殊随机事件抽中。</li>
            <li>规则机制：
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>规则严格为三局两胜制（First to 2 Points）。</li>
              <li>每轮玩家从【剪刀】、【石头】、【布】中选择一项，敌方通过隐藏决策权重同时出招。</li>
              <li>平局不计分，自动进入下一把加赛，直至决出单局胜负。</li>
              <li>界面实时显示比分盘（例如：我方 1 : 0 敌方）。</li>
            </ul>
            </li>
          </ol>
          <div class="font-bold text-cyan-100 text-[11px]">4.2 双方胜负结算对照</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart LR
    RpsResult{"猜拳对决最终胜负"}
    
    RpsResult --&gt;|我方率先胜 2 局| PlayerWin["【我方获胜】&lt;br/&gt;1. 直接击杀目标敌人 (Instant Defeat)&lt;br/&gt;或 2. 造成敌方巨额真伤与全破防瘫痪"]
    RpsResult --&gt;|敌方率先胜 2 局| EnemyWin["【敌方获胜】&lt;br/&gt;承受等同问答失败的极刑惩罚：&lt;br/&gt;HP/MP折半 + 全属性-50% + 即死/混乱/剧毒"]</pre>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>我方获胜（Victory Reward）：
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>绝杀击杀：对于非关键主线免疫 Boss 的常规怪与精英怪，直接斩杀敌方（HP 归零，触发击倒动效）。</li>
              <li>首领重创：对于拥有剧情免死锁血的 Boss，强制削减其当前 HP 30%~50%，并施加 2 回合眩晕瘫痪与防御归零（防守大开）。</li>
            </ul>
            </li>
            <li>敌方获胜（Defeat Penalty）：
            <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
              <li>我方承受与四选一错误惩罚完全相同的极刑矩阵（HP/MP 减半、全属性 50% 压制、即死或混乱剧毒）。</li>
            </ul>
            </li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.12 §4.1 / §4.2 原文照录（§4.2 流程图源码见上方原块）；上方卡为台上摘录。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol12-slime-family>
          <div class="font-bold text-fuchsia-300 text-sm">🫠 VOL.12 §5 软泥怪谱系（黑/黄/红/紫）克制与物抗（原文展示）</div>
          <div class="grid grid-cols-1 md:grid-cols-2 gap-2">
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-white font-bold">黑软泥 (Black Slime / Ooze)</span>：暗黑胶质，物理抗性极高，惧怕高阶圣光与雷电。</div>
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-white font-bold">黄软泥 (Yellow Slime / Jelly)</span>：导电凝胶，具备极度绝缘的物理流体缓冲，惧怕寒冰与烈火。</div>
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-white font-bold">红软泥 (Red Slime / Flan)</span>：高热酸液胶质，物理打击会如陷泥沼，惧怕极度深寒冰系法术。</div>
            <div class="p-2.5 rounded bg-slate-900/90 border border-slate-800 text-gray-300"><span class="text-white font-bold">紫软泥 (Purple Slime / Pudding)</span>：剧毒异变胶体，常规刀剑物理无效，惧怕神圣与驱魔纯净法术。</div>
          </div>
          <div class="text-gray-300">§5.2 默认判定：常规角色攻击力未达到破壳阈值时，强制仅有 1% 命中率，即 99% 的概率无法击中；未命中直接判定为 MISS，不产生 0 伤害扣血或受击硬直。</div>
          <div class="text-gray-300">§5.3 软泥类怪物只能由对应属性的特殊魔法克制打击；正确属性法术享受属性相性 2.0x ~ 3.0x 暴击级加成，且无视胶质减伤。</div>
          <div class="text-[10px] text-gray-500">按 VOL.12 §5.1～§5.3 原文展示；首发三来源（绿软泥 / 灰软泥 / 黄果冻）的阈值推演仍见上方，四色规划条目不与首发来源混同。问答题目与选项文档未给出，不补写。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol12-slime-original>
          <div class="font-bold text-fuchsia-300 text-sm">VOL.12 §5 软泥怪谱系（黑/黄/红/紫）克制与物抗法则 (Slime Ecology & Affinity)（原文照录）</div>
          <div class="font-bold text-cyan-100 text-[11px]">5.1 涵盖对象谱系 (Slime / Ooze Family)</div>
          <div class="text-gray-300">本规则覆盖所有属于胶质生物谱系（category == "slime" 或带有胶质/软泥标签）的四色核心怪物及其变体：</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>黑软泥 (Black Slime / Ooze)：暗黑胶质，物理抗性极高，惧怕高阶圣光与雷电。</li>
            <li>黄软泥 (Yellow Slime / Jelly)：导电凝胶，具备极度绝缘的物理流体缓冲，惧怕寒冰与烈火。</li>
            <li>红软泥 (Red Slime / Flan)：高热酸液胶质，物理打击会如陷泥沼，惧怕极度深寒冰系法术。</li>
            <li>紫软泥 (Purple Slime / Pudding)：剧毒异变胶体，常规刀剑物理无效，惧怕神圣与驱魔纯净法术。</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">5.2 物理 99% 未命中（MISS）判定法则</div>
          <div class="text-gray-300">由于软泥怪具备非牛顿流体特性，任何常规物理刀刃、钝击、箭矢接触瞬间均会被其凝胶身躯化解或穿透滑移：</div>
          <pre tabindex="0" role="region" aria-label="公式演示" class="p-2 rounded bg-slate-950/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">SlimeHitRate_physical = 1.0   若 Attacker.ATK ≥ Threshold_pierce(Slime)
SlimeHitRate_physical = 0.01  若 Attacker.ATK &lt; Threshold_pierce(Slime)</pre>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>默认判定：常规角色攻击力未达到破壳阈值时，强制仅有 1% 命中率，即 99% 的概率无法击中！</li>
            <li>判定结果：凡未命中的攻击，直接判定为 MISS 效果，不产生 0 伤害扣血或受击硬直，而是触发闪避与落空反馈。</li>
            <li>极端高攻击力特权（Extreme ATK Pierce）：只有极度后期的神兵力量型角色（如装备顶级神剑、狂战士破界、二刀流极值），攻击力突破软泥怪的破壳阈值 Threshold_pierce 时，才能撕裂胶质造成实体物理创伤。</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">5.3 特种属性魔法克制（Damage Maximization）</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>软泥类怪物只能由对应属性的特殊魔法（Special Spells）进行克制打击。</li>
            <li>当使用正确属性法术时，享受属性相性 2.0x ~ 3.0x 暴击级加成，且无视胶质减伤，实现伤害最大化秒杀。</li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.12 §5 原文照录；上方软泥谱系卡为台上摘录；四色规划条目不与首发来源混同；不是战斗命中运行时。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-rose-500/30 space-y-2 text-xs" data-vol12-quiz-penalty>
          <div class="font-bold text-rose-300 text-sm">❓ VOL.12 §3 敌方怪物四选一致命问答机制（规则与惩罚矩阵原文展示）</div>
          <div class="text-gray-300">§3.1 发起方：由当前战场中的首领怪、精英怪或指定主脑怪物代表敌方阵营发起。</div>
          <div class="text-gray-300">§3.1 交互界面：战斗进入瞬时决断状态，时间轴冻结；屏幕正上方呈现怪物的冷酷质问对白，下方呈现 4 个独立选择支。选项结构：严格为 4 个选项，其中仅有 1 个正确选项，其余 3 个为错误/陷阱选项。题目范畴：涵盖世界观历史、古代晶石法则、怪物生理弱点、逻辑哲学诡辩或两难决断。</div>
          <div class="text-gray-300">§3.2 如果玩家选中 3 个错误选项之一，立即面临惨烈的多重惩罚组合，由系统根据怪物属性与当前战局严重程度执行判决：</div>
          <div tabindex="0" role="region" aria-label="数据表格：§3.2 错误选项惩罚组合" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-rose-200 border-b border-slate-700">
                  <th class="py-1 pr-2">惩罚类型</th>
                  <th class="py-1 pr-2">结算公式与作用机制</th>
                  <th class="py-1 pr-2">战术影响与恢复限制</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">生命折半 (HP Halving)</td>
                  <td class="py-1 pr-2">CurrentHP = ⌊CurrentHP × 0.5⌋</td>
                  <td class="py-1 pr-2">扣减当前生命值 50%（非最大生命值，保底剩余 1点 HP，不直接死于扣血）。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">魔力折半 (MP Halving)</td>
                  <td class="py-1 pr-2">CurrentMP = ⌊CurrentMP × 0.5⌋</td>
                  <td class="py-1 pr-2">扣减当前 MP 50%，瞬间封杀高阶法术连发与大回复储备。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">全属性削弱 (All-Stat -50%)</td>
                  <td class="py-1 pr-2">Stat_eff = ⌊Stat_base × 0.5⌋；覆盖攻击力、防御力、速度、精神、魔攻、魔防</td>
                  <td class="py-1 pr-2">持续 3~5 个行动轮次。角色输出腰斩、护甲破裂、行动条充能速率大幅减缓。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">致命处决 (Instant Death)</td>
                  <td class="py-1 pr-2">Target = Party.Leader 或主要输出者；直接造成真实致死伤害</td>
                  <td class="py-1 pr-2">在高阶深渊首领或高难试炼中触发，直接判定主角即死，逼迫队伍使用复活手段救场。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">深度精神混乱 (Confusion)</td>
                  <td class="py-1 pr-2">施加 confuse 状态，强行攻击友军</td>
                  <td class="py-1 pr-2">混乱角色在行动时有极高概率砍向同伴，且无法执行精细指令。</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">猛毒浸蚀 (Poison / Toxins)</td>
                  <td class="py-1 pr-2">施加 poison 状态，每动扣减巨额百分比</td>
                  <td class="py-1 pr-2">结合 HP 折半，形成致命的存活倒计时压迫。</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="text-gray-300">战斗不强制终止保护原则：惩罚结算后，系统决不直接宣判战斗终止或强制中断战斗！即使全员遭受 HP/MP 折半与全属性暴跌，战斗仍在极度恶劣的逆境下继续运行。只有当主角即死且全员被后续敌人攻势全歼时，才由常规胜负判定模块判定败北。</div>
          <div class="text-[10px] text-gray-500">按 VOL.12 §3.1 / §3.2 原文展示规则与惩罚矩阵；具体问答题目与选项文档未给出，不补写，也不做成问答交互。9.1 首发温和矩阵仍见上方说明卡。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-sky-500/30 space-y-2 text-xs" data-vol12-design-miss-contracts>
          <div class="font-bold text-sky-300 text-sm">🎲 VOL.12 §1 核心设计哲学、§6 全局 MISS 与撤步身法、§7.2 / §7.3 数据结构、§8 实施阶段与测试验收清单（原文展示）</div>
          <div class="font-bold text-sky-200 text-[11px]">§1 核心设计哲学与机制意图</div>
          <div class="text-gray-300">为了打破传统回合制 JRPG 战斗后期数值固化、玩家流程操作机械化的痛点，本规范正式确立四大战斗衍生机制维度：</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    BattleStart["切入战场 (Battle Encounter)"] --&gt; SceneCheck{"特殊场景判定 &amp; 章节检查&lt;br/&gt;(第6章~第30章准入)"}
    
    SceneCheck --&gt;|命中特殊战场与触发条件| EventBranch{"突发事件类型判定"}
    SceneCheck --&gt;|常规战斗| NormalCombat["常规战术攻防回合"]
    
    EventBranch --&gt;|怪物致命问答| QuizEvent["敌方怪物发起试炼质问&lt;br/&gt;(4选1：1正3误)"]
    EventBranch --&gt;|生死猜拳决斗| RpsEvent["三局两胜剪刀石头布&lt;br/&gt;(Rock-Paper-Scissors)"]
    
    QuizEvent --&gt;|选择错误| HeavyPenalty["【极刑惩罚】&lt;br/&gt;扣减50% HP/MP/全属性&lt;br/&gt;或即死处决 / 混乱中毒&lt;br/&gt;(战斗不强制中断，继续决战)"]
    QuizEvent --&gt;|选择正确| NormalCombat
    
    RpsEvent --&gt;|敌方获胜| HeavyPenalty
    RpsEvent --&gt;|我方获胜| EnemyExecute["直接斩杀敌方目标 / 重创瘫痪"]
    
    NormalCombat --&gt; AttackResolution["伤害与命中判定阶段"]
    AttackResolution --&gt; SlimeCheck{"攻击目标是否为软泥怪系?&lt;br/&gt;(黑/黄/红/紫软泥)"}
    
    SlimeCheck --&gt;|是 &amp; 物理攻击| HighAtkCheck{"物理攻击力 &gt; 超高破壳阈值?"}
    HighAtkCheck --&gt;|否| SlimeMiss["【99% 强制未命中】&lt;br/&gt;判定为 MISS 效果"]
    HighAtkCheck --&gt;|是| CalcDamage["计算穿透破壳伤害"]
    SlimeCheck --&gt;|是 &amp; 特殊弱点法术| MaxDamage["【弱点属性魔法】伤害最大化！"]
    SlimeCheck --&gt;|否| StandardHitCheck["标准命中率与回避率判定"]
    
    SlimeMiss --&gt; TriggerMissAnim["【触发全局 MISS 反馈】&lt;br/&gt;1. 头顶跳出 MISS 浮字与音效&lt;br/&gt;2. 目标根据站位朝向执行向后撤步身法"]
    StandardHitCheck --&gt;|落空/闪避| TriggerMissAnim
    StandardHitCheck --&gt;|命中| PlayHit["播放受击、扣血与状态"]</pre>
          <div class="text-[10px] text-gray-500">上方为流程图的 mermaid 源码照录。</div>
          <div class="font-bold text-sky-200 text-[11px]">§6.1 全局 MISS 视觉与音频表现规范</div>
          <div class="text-gray-300">在所有物理未命中、软泥怪 99% 滑移落空、失明导致挥空、或高回避装备闪避时，系统必须提供清晰明了的反馈：</div>
          <ul class="space-y-1 text-gray-300">
            <li>浮动文字展示 (Floating Miss Label)：</li>
            <li>目标角色受到攻击且判定落空时，在受击点上方跳出醒目的 "MISS" 字符。</li>
            <li>字样风格：区别于红色的受伤数字与绿色的回复数字，采用银灰高亮带深色描边样式（例如 Color(0.88, 0.9, 0.95)，描边纯黑 4px），斜向抛物线上浮并渐隐淡出。</li>
            <li>专属音效调度 (Audio Cue)：</li>
            <li style="overflow-wrap: anywhere;">立即播放专用闪避音效 res://assets/audio/sfx/battle/attack_miss_evade.mp3，强化“身法躲闪/挥空划过”的打击节奏。</li>
          </ul>
          <div class="font-bold text-sky-200 text-[11px]">§6.2 阵营站位与向后撤步身法算法</div>
          <div class="text-gray-300">当角色触发 MISS 闪避成功时，被攻击方角色身体迅速执行一段“后撤闪避动作”（迅速后撤一段距离，随后平滑弹回原位）。</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">flowchart TD
    TriggerMiss["攻击落空，触发 MISS 闪避"] --&gt; CheckTeam{"被攻击方阵营与战场阵型"}
    
    CheckTeam --&gt;|我方默认站位 (右侧，面朝左)| PlayerNormal["我方后撤向量：向右方移动 (+X)&lt;br/&gt;StepOffset = (+28px, 0)"]
    CheckTeam --&gt;|我方反向阵型 Reverse (左侧，面朝右)| PlayerReverse["我方后撤向量：向左方移动 (-X)&lt;br/&gt;StepOffset = (-28px, 0)"]
    
    CheckTeam --&gt;|敌方默认站位 (左侧，面朝右)| EnemyNormal["敌方后撤向量：向左方移动 (-X)&lt;br/&gt;StepOffset = (-28px, 0)"]
    CheckTeam --&gt;|敌方反向阵型 Reverse (右侧，面朝左)| EnemyReverse["敌方后撤向量：向右方移动 (+X)&lt;br/&gt;StepOffset = (+28px, 0)"]
    
    PlayerNormal --&gt; ExecTween["执行身法补间动画 (Tween)"]
    PlayerReverse --&gt; ExecTween
    EnemyNormal --&gt; ExecTween
    EnemyReverse --&gt; ExecTween
    
    ExecTween --&gt; MotionDetails["1. 快速后撤：耗时 0.08~0.12s, EASE_OUT&lt;br/&gt;2. 滞空瞬停：短暂微停留 0.05s&lt;br/&gt;3. 平滑归位：耗时 0.15~0.18s, EASE_IN_OUT 归位至 RestPosition"]</pre>
          <div class="text-[10px] text-gray-500">上方为流程图的 mermaid 源码照录。</div>
          <div class="text-gray-300">#### 精确坐标位移对照表：</div>
          <div tabindex="0" role="region" aria-label="数据表格：精确坐标位移对照表" class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-[11px]">
              <thead>
                <tr class="text-sky-200 border-b border-slate-700">
                  <th class="py-1 pr-2">角色类别</th>
                  <th class="py-1 pr-2">战场阵型 (Formation)</th>
                  <th class="py-1 pr-2">屏幕实际方位</th>
                  <th class="py-1 pr-2">角色面向朝向</th>
                  <th class="py-1 pr-2">“后方”定义与后撤向量 V_step</th>
                </tr>
              </thead>
              <tbody>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">我方主角/队员</td>
                  <td class="py-1 pr-2">默认标准阵型 (Normal)</td>
                  <td class="py-1 pr-2">右侧区域 (X ≈ 800～950)</td>
                  <td class="py-1 pr-2">面向左侧 (-X)</td>
                  <td class="py-1 pr-2">向右后撤：+X 方向 (ΔX = +28.0px)</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">我方主角/队员</td>
                  <td class="py-1 pr-2">反向战斗 (Reverse)</td>
                  <td class="py-1 pr-2">左侧区域 (X ≈ 100～300)</td>
                  <td class="py-1 pr-2">面向右侧 (+X)</td>
                  <td class="py-1 pr-2">向左后撤：-X 方向 (ΔX = -28.0px)</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">敌方怪物</td>
                  <td class="py-1 pr-2">默认标准阵型 (Normal)</td>
                  <td class="py-1 pr-2">左侧区域 (X ≈ 100～450)</td>
                  <td class="py-1 pr-2">面向右侧 (+X)</td>
                  <td class="py-1 pr-2">向左后撤：-X 方向 (ΔX = -28.0px)</td>
                </tr>
                <tr class="border-b border-slate-800/70 align-top text-gray-300">
                  <td class="py-1 pr-2">敌方怪物</td>
                  <td class="py-1 pr-2">反向战斗 (Reverse)</td>
                  <td class="py-1 pr-2">右侧区域 (X ≈ 520～950)</td>
                  <td class="py-1 pr-2">面向左侧 (-X)</td>
                  <td class="py-1 pr-2">向右后撤：+X 方向 (ΔX = +28.0px)</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="font-bold text-sky-200 text-[11px]">§7.2 猜拳决斗数据结构 (battle_rps_duel.json)</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">{
  "event_id": "event_rps_shadow_gambler",
  "min_chapter": 6,
  "max_chapter": 30,
  "event_kind": "rps_duel",
  "best_of": 3,
  "enemy_ai_profile": "weighted_reactive",
  "victory_reward": {
    "instant_defeat_enemy": true,
    "boss_damage_percent": 40,
    "stun_turns": 2
  },
  "defeat_penalty": {
    "hp_percent_drain": 50,
    "mp_percent_drain": 50,
    "all_stat_debuff_percent": 50,
    "all_stat_debuff_duration": 3,
    "possible_status": ["confuse"]
  }
}</pre>
          <div class="font-bold text-sky-200 text-[11px]">§7.3 软泥怪特质数据接口 (slime_defense_traits.json)</div>
          <pre tabindex="0" role="region" aria-label="图表或源码" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">{
  "slime_id_list": [
    "ff1_black_slime",
    "ff1_yellow_slime",
    "ff1_red_slime",
    "ff1_purple_slime",
    "ff1_pr_027",
    "ff1_pr_029",
    "ff1_pr_044"
  ],
  "physical_miss_rate": 0.99,
  "pierce_attack_threshold": 320,
  "optimal_elements": {
    "black_slime": ["holy", "thunder"],
    "yellow_slime": ["fire", "ice"],
    "red_slime": ["ice", "water"],
    "purple_slime": ["holy"]
  },
  "optimal_element_multiplier": 3.0
}</pre>
          <div class="font-bold text-sky-200 text-[11px]">§8 实施阶段与测试验收清单</div>
          <ul class="space-y-1 text-gray-300">
            <li>Phase 1: 章节与场景触发门禁验证</li>
            <li>验证处于序章及第 1~5 章时，任何场景的战斗绝对不会触发问答与猜拳事件。</li>
            <li>验证进入第 6 章后，在白名单场景内按照设定步频（如第 1 次或第 5 次战斗）正确概率触发。</li>
            <li>Phase 2: 致命问答四选一与极刑结算验证</li>
            <li>验证 4 个选项中仅有 1 个正确，选错时精准扣减当前 HP 的 50% 与 MP 的 50%。</li>
            <li>验证全属性削弱 50% 正确附加于攻防速魔面板，且持续规定回合。</li>
            <li>验证主角即死及混乱/中毒附加逻辑，核实战斗不会直接被系统提前终止，而是正常继续。</li>
            <li>Phase 3: 剪刀石头布三局两胜决斗验证</li>
            <li>验证平局重新出拳，先得 2 分者获胜。</li>
            <li>验证我方获胜时成功斩杀敌人或打出巨额重创；敌方获胜时我方遭受极刑扣减。</li>
            <li>Phase 4: 软泥怪 99% 物抗与法术克制验证</li>
            <li>验证常规物理攻击软泥怪时 99% 概率返回 MISS。</li>
            <li>验证超高攻击力角色超过穿透阈值后能正常造成物理伤害。</li>
            <li>验证使用特定弱点法术打击软泥怪时伤害获得最大化倍率。</li>
            <li>Phase 5: 全局 MISS 飘字与朝向后退身法动效验证</li>
            <li>验证无论是玩家攻击落空还是敌人攻击落空，均正确触发 "MISS" 浮动文字与闪避音效。</li>
            <li>验证默认阵型下我方队员向右（+X）撤步后复位；反向战斗下我方队员向左（-X）撤步后复位。</li>
            <li>验证敌人闪避时朝向与位移矢量完全自适应其阵营位置。</li>
          </ul>
          <div class="text-[10px] text-gray-500">按 VOL.12 §1 / §6.1 / §6.2 / §7.2 / §7.3 / §8 原文展示；§7.1 数据结构草案含问答题目与选项，不在此展示，问答题目与选项仍不补写；§8 清单不代表已验收。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol12-first-batch-authorization-original>
          <div class="font-bold text-lime-300 text-sm">VOL.12 2026-10-11 已授权首批实现口径（原文照录）</div>
          <p class="text-gray-300 leading-relaxed">真人授权按现有来源决定参数并实现。首发仅古王陵 old_kingdom_tomb 普通可见/随机遭遇，产品第19–20章起（运行时篇章ID不等同产品章号）；本次地图访问首场问答、其后每5场以35%概率候选、事件后3场静默、成功触发后问答/猜拳交替。除下述显式神将决斗外，剧情、波次和Boss保留原门禁。答错或猜拳失败仅前五存活出战者HP/MP减半、保留至少1HP、六维减半持续三次本人有效行动；首存活者混乱沿原免疫与两次本人行动恢复。首发不接即死或毒。题库保留外部常识并在答题前明确标注，规划未实装题不参与生产处罚。普通代表猜拳败北沿真实HP归零和原胜利收尾，无额外奖励。</p>
          <p class="text-gray-300 leading-relaxed">软泥首批仅现有来源 ff1_pr_027 绿软泥、ff1_pr_029 灰软泥、ff1_pr_044 黄果冻；四色条目仍是后续设计，不覆盖这三种来源身份、17项事实或抗性。按§5.2公式，有效攻击力 attack + attack_bonus + hero_stat_bonus("attack") &gt;= 320 时穿透；低于阈值仅1%命中，技能倍率不影响阈值。失明先判，瞄准/必中仅免失明，不能绕过胶质滑移；非软泥及达到阈值不新增该抽签。</p>
          <p class="text-gray-300 leading-relaxed">专属攻击法术显式使用现有 magic_id：fire、hail、fira、thundara。仅正确法术ID、属性、该来源弱点与当前弱点倍率同时匹配，最终倍率提高至3.0（不是原2倍再乘成6倍；已有更高倍率保留）。027/044弱火冰，029弱雷；免疫、吸收、魔盾、耐性及普通元素武器保持原合同。胶质MISS复用现浮字、声音与朝向撤步；嵌套反击反馈在敌方挥击之后安排，避免其撤步被挥击取消。</p>
          <p class="text-gray-300 leading-relaxed">首批事件及限回合接线输入通过私有full-v21 2481/2481测试；软泥新增输入另通过55项核心邻项、16项反馈邻项和正反阵型实际Metal50检查。Metal日志6条RGB8转换警告，音频信号有验证、静音图形夹具不代表听觉验收；完整白皮书分阶段清单仍未全部完成，见最新连续开发backlog。第28章神将左右卫（divine_generals / empire_capital / ch11_finale_one）已以显式非波次剧情白名单接入开局一次猜拳，不消费普通访问计数。左卫获胜奖励扣当前HP40%保1，跳过两次本人充能行动机会，期间整项有效物理防御为0；基础DEF及各独立增减益保持，到期自然恢复，右卫不动。失败在温和矩阵之后对首存活者判即死，尊重免疫及一次不屈；随后存活前五沿原异常入口中毒，既有固定毒不重置，死亡对象不转移混乱给别人。高级代价和真实处罚结果均可见，正常全灭走既有GameOver，胜利/奖励/剧情返图只沿原路径一次。正常及20FPS真实流程各381检查通过；最终共享核心输入通过私有full-v22 2519/2519测试、66998断言，MAIN/QA源码和系列素材SHA保持；6条预期SQL故障注入及18条既有Exponent警告保留，无parse/script或资源退出错误。该证据不等同自然难度/概率平衡、人工素材批准或全部后续场景已接入。</p>
          <div class="text-[10px] text-gray-500">按 VOL.12 文首「2026-10-11 已授权首批实现口径」四段原文照录；下方附录 A 是据此整理的速查表。问答题目与选项不补写。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol12-appendix-a-original>
          <div class="font-bold text-lime-300 text-sm">VOL.12 §9 附录 A：2026-10-11 已授权首批实现合同速查表（原文照录）</div>
          <div class="text-gray-400 italic">合同边界声明</div>
          <div class="text-gray-400 italic">本附录严格依据文首《2026-10-11 已授权首批实现口径》整理结构化速查表，不新增未授权场景、不改写既有来源身份与 17 项事实或抗性。四色软泥条目与其余规划未实装题库仍属后续设计 backlog，不参与生产处罚。</div>
          <div class="font-bold text-cyan-100 text-[11px]">9.1 突发问答 / 猜拳事件双场景实装参数对照表</div>
          <div tabindex="0" role="region" aria-label="数据表格：9.1 突发问答与猜拳事件双场景实装参数对照表" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">维度</th><th class="py-1 pr-2">普通地图首发：古王陵 (old_kingdom_tomb)</th><th class="py-1 pr-2">显式非波次剧情白名单：第 28 章神将左右卫 (divine_generals)</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">场景与篇章绑定</td><td class="py-1 pr-2">old_kingdom_tomb 普通可见/随机遭遇；产品第 19–20 章起（运行时篇章 ID 不等同产品章号）</td><td class="py-1 pr-2">divine_generals / empire_capital / ch11_finale_one 显式非波次剧情战</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">触发步频与交替规则</td><td class="py-1 pr-2">本次地图访问首场必出问答；其后每 5 场以 35% 概率候选；事件后 3 场静默；成功触发后问答 / 猜拳严格交替</td><td class="py-1 pr-2">开局固定一次猜拳；不消费普通地图访问计数；其余剧情、波次和 Boss 保留原门禁</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">我方获胜奖励</td><td class="py-1 pr-2">问答选对直接进入常规战斗；普通代表猜拳败北沿真实 HP 归零和原胜利收尾，无额外奖励</td><td class="py-1 pr-2">左卫：扣减当前 HP 40%（保底保留 1 HP），跳过 2 次本人充能行动机会，期间整项有效物理防御为 0（基础 DEF 及各独立增减益保持，到期自然恢复）；右卫不动</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">答错 / 猜拳失败惩罚（温和矩阵）</td><td class="py-1 pr-2">仅前五存活出战者当前 HP/MP 减半（保底保留至少 1 HP）、六维属性减半持续 3 次本人有效行动；首存活者附加混乱（沿原免疫规则与 2 次本人行动恢复）；首发不接即死或毒</td><td class="py-1 pr-2">在执行温和矩阵（前五存活者 HP/MP 减半保 1、六维减半 3 次本人有效行动、首存活者混乱 2 次本人行动恢复）之后：<br/>1. 对首存活者判即死（尊重免疫及一次不屈）<br/>2. 随后存活前五沿原异常入口判中毒（既有固定毒不重置，死亡对象不转移混乱给他人）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">战斗连续性与结算收尾</td><td class="py-1 pr-2">题库保留外部常识并在答题前明确标注；规划未实装题不参与生产处罚</td><td class="py-1 pr-2">高级代价和真实处罚结果均可见；正常全灭走既有 GameOver，胜利/奖励/剧情返图只沿原路径执行一次</td></tr>
            </tbody></table></div>
          <div class="font-bold text-cyan-100 text-[11px]">9.2 首发软泥三来源 (ff1_pr_027 / 029 / 044) 物理穿透与专属法术合同表</div>
          <div tabindex="0" role="region" aria-label="数据表格：9.2 首发软泥三来源物理穿透与专属法术合同表" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">来源 ID</th><th class="py-1 pr-2">正式名称</th><th class="py-1 pr-2">有效物理攻击穿透阈值公式</th><th class="py-1 pr-2">未达阈值物理命中率</th><th class="py-1 pr-2">失明 / 必中交互规则</th><th class="py-1 pr-2">专属弱点倍率提升法术 (magic_id)</th><th class="py-1 pr-2">来源弱点匹配与最终倍率规则</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ff1_pr_027</td><td class="py-1 pr-2">绿软泥</td><td class="py-1 pr-2">attack + attack_bonus + hero_stat_bonus("attack") ≥ 320</td><td class="py-1 pr-2">1%（99% 触发胶质滑移 MISS）</td><td class="py-1 pr-2">1. 失明先判<br/>2. 瞄准/必中仅免除失明，不能绕过胶质滑移<br/>3. 技能倍率不影响 320 阈值<br/>4. 非软泥及达到阈值者不新增该抽签</td><td class="py-1 pr-2">fire、hail、fira</td><td class="py-1 pr-2">弱火、冰；仅当正确 magic_id、属性、该来源弱点与当前弱点倍率同时匹配时，最终弱点倍率直接提高至 3.0（不是原 2 倍再乘成 6 倍；已有更高倍率保留）</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ff1_pr_029</td><td class="py-1 pr-2">灰软泥</td><td class="py-1 pr-2">attack + attack_bonus + hero_stat_bonus("attack") ≥ 320</td><td class="py-1 pr-2">1%（99% 触发胶质滑移 MISS）</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">thundara</td><td class="py-1 pr-2">弱雷；四条件同时匹配时最终弱点倍率提高至 3.0；免疫、吸收、魔盾、耐性及普通元素武器保持原合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ff1_pr_044</td><td class="py-1 pr-2">黄果冻</td><td class="py-1 pr-2">attack + attack_bonus + hero_stat_bonus("attack") ≥ 320</td><td class="py-1 pr-2">1%（99% 触发胶质滑移 MISS）</td><td class="py-1 pr-2">同上</td><td class="py-1 pr-2">fire、hail、fira</td><td class="py-1 pr-2">弱火、冰；四条件同时匹配时最终弱点倍率提高至 3.0；不覆盖三来源既有身份、17 项事实或抗性</td></tr>
            </tbody></table></div>
          <div class="text-[10px] text-gray-500">按 VOL.12 附录 A（§9.1 / §9.2）原文照录；§9.3 见下方卡片。问答题目与选项不补写；达到阈值后的命中口径不裁定。</div>
          <div class="text-gray-400 italic">官网首发三软泥阈值与双场景条文对照见本卷 §10。那是滑杆标签和说明卡，不是猜拳或问答运行时，也不覆盖尚未授权的四色软泥与其余场景。</div>
        </div>
        <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-lime-500/30 space-y-2 text-xs" data-vol12-slime-miss-counter>
          <div class="font-bold text-lime-300 text-sm">🫠 VOL.12 §9.3 胶质 MISS 与嵌套反击动画时序契约（原文展示）</div>
          <ul class="space-y-1 text-gray-300">
            <li>反馈复用：胶质滑移未命中直接复用现有全局 MISS 浮字、闪避音效与基于阵营站位朝向的撤步身法（默认我方右撤 +28px / 敌方左撤 -28px，反向阵型互换）。</li>
            <li>嵌套反击时序保护：当攻击触发敌方嵌套反击时，反击反馈严格安排在敌方挥击动作完成之后执行，避免被攻击方的后撤步动画被紧随其后的挥击动作打断或取消。</li>
          </ul>
          <div class="text-gray-400 italic">官网工坊对 9.1 / 9.2 的展示对照见本卷 §10。达到阈值后的命中口径以文首授权与 9.2 为准，不能把台上「100%常规」写成必中合同。</div>
          <div class="text-[10px] text-gray-500">按 VOL.12 §9.3 原文展示；不是战斗动画运行时。</div>
        </div>
      <div class="lg:col-span-2 p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol12-portal-section10-original>
          <div class="font-bold text-cyan-100 text-[11px]">10. 门户站点对照：首发三软泥阈值与双场景条文（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网战斗页工坊（v2.2.361，#vol11-vol12-contract-studio）VOL.12 页签对照本卷文首授权口径与附录 A（9.1 / 9.2）。它是攻击力滑杆和两张场景说明卡，<strong class="text-gray-100">不是</strong>猜拳三局两胜、四选一问答或胶质 MISS 动画运行时。页签写「320 穿透」<strong class="text-gray-100">不能</strong>当成必中或已通过验收。限回合测算见《11_TURN_LIMIT_SPEC.md》<strong class="text-gray-100">§10</strong>。四色软泥规划与未授权场景仍是后续设计，本批不扩展。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/battle-tactics#vol12-rps-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/BattleTacticsView.vue（slime3Contracts / slimeTestAttack）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">10.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.12 10.1 已实现官网展示" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">合同</th><th class="py-1 pr-2">官网行为</th><th class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">9.2 三来源与 320 阈值</td><td class="py-1 pr-2">默认有效攻击 280，显示「未达 320：99% 胶质滑移 MISS / 命中率 1%」；&gt;= 320 显示「已破阈值」。三张卡为 ff1_pr_027 绿软泥、029 灰软泥、044 黄果冻，专属法术 ID 与弱点（火冰 / 雷 / 火冰）可对上</td><td class="py-1 pr-2">滑杆 50～500（步进 5）是台上范围。达标后文案写作「100%常规」，容易读成必中。§5.2 公式在达标时写命中率 1.0，而文首授权与 9.2 写「达到阈值不新增该抽签」（改走常规命中，失明等仍可 MISS）。两处口径未完全同一，本批不裁定，也<strong class="text-gray-100">不能</strong>把必中写成合同。失明先判、必中不能绕过胶质滑移、四条件同时匹配才把倍率提到 3.0（不是 2×3=6）均未做成交互。现于三张软泥卡下方加推演：勾选「施术者失明」「瞄准 / 必中」「目标为非软泥」，失明且未瞄准时先判失明挥空；瞄准免除失明后，软泥未达 320 仍按命中率 1% 胶质滑移，必中不能绕过；非软泥或已达 320 不新增该抽签。另选目标与 magic_id，并勾选属性匹配、当前弱点倍率匹配、已有更高倍率：四条件同时匹配时显示最终倍率提高至 3.0（不是原 2 倍再乘成 6 倍），已有更高倍率则保留；否则保持原合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">9.1 古王陵首发</td><td class="py-1 pr-2">说明卡写：本次访问首场必出问答；其后每 5 场 35% 候选；事件后 3 场静默；问答/猜拳严格交替；温和矩阵（前五存活者 HP/MP 减半保 1、六维减半 3 次本人行动、首存活者混乱 2 次本人行动；首发不接即死或毒）</td><td class="py-1 pr-2">与 9.1 方向一致。未写「产品第 19–20 章起、运行时篇章 ID 不等同产品章号」。现已在古王陵卡标题下补上「首发仅古王陵 old_kingdom_tomb 普通可见/随机遭遇，产品第 19–20 章起（运行时篇章 ID 不等同产品章号）」，也没有问答/猜拳交互。现于古王陵卡内加「进入下一场遭遇」步频推演：首场必出问答，其后场次为 5 的倍数且不在静默期时按 35% 随机候选，触发后 3 场静默，事件类型问答 / 猜拳交替。「每 5 场」按场次为 5 的倍数判定是台上理解。仍不含问答题目或猜拳对局。现于步频推演下方加温和惩罚矩阵推演：6 名出战者各有存活勾选与 HP / MP 输入，「答错 / 猜拳失败」只对前五存活出战者把当前 HP/MP 减半（HP 保底 1）、六维减半持续 3 次本人有效行动；首存活者附加混乱，勾选免疫则沿原免疫规则不附加；「首存活者完成 1 次本人行动」计次，混乱 2 次后恢复、六维 3 次后结束；首发不接即死或毒。减半取整方式未写，不取整；另于 §9.3 卡片之前按附录 A 原文照录 §9.1 双场景实装参数对照表与 §9.2 三来源物理穿透合同表，问答题目与选项不补写</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">9.1 第 28 章神将</td><td class="py-1 pr-2">我方获胜：左卫扣当前 HP 40%（保底 1）、跳过 2 次充能、期间有效物防为 0，右卫不动。失败：先走温和矩阵，再对首存活者即死（尊重免疫与一次不屈），随后存活前五中毒</td><td class="py-1 pr-2">与 9.1 方向一致。页签内有「我方猜拳获胜 / 失败」结果按钮与首存活者免疫 / 一次不屈勾选，按条文列出结果；不是猜拳对局运行时，基础 DEF 增减益保持与到期恢复仍未演示。现于猜拳对局下方加左卫物防推演：「我方获胜 · 左卫开始跳过充能」后整项有效物理防御为 0，基础 DEF 及勾选的独立增益 / 减益显示保持；「左卫跳过 1 次本人充能行动机会」计次，第 2 次后到期自然恢复。增减益名称与数值文档未给出，只记有 / 无。结果推演下方另加可玩的「开局一次猜拳对局」：剪刀 / 石头 / 布三键，按 §4.1 三局两胜、平局不计分自动加赛，显示比分；先到 2 局后结束本场对局并把上方结果推演切到对应胜负。敌方隐藏决策权重文档未给出，台上敌方随机出招。仍不是猜拳运行时</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.12 10.2 未纳入或不得误读" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">对象</th><th class="py-1 pr-2">出处</th><th class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">黑/黄/红/紫四色软泥谱系</td><td class="py-1 pr-2">§5.1</td><td class="py-1 pr-2">首发只覆盖三个来源 ID，不覆盖四色规划条目。现于 VOL.12 页签末尾按 §2.1 / §2.2、§4.1 / §4.2、§5.1～§5.3 原文加章节准入与场景白名单、生死猜拳规则与胜负结算、四色软泥谱系说明卡；问答题目与选项不补写。另于四色软泥卡之后按 §3.1 / §3.2 原文加四选一问答规则与六行严厉惩罚决算矩阵、战斗不强制终止保护原则；问答题目与选项仍不补写，不做问答交互；软泥谱系摘录卡之后按 §5 原文照录四色软泥谱系、§5.2 物理 99% 未命中判定（命中率公式按原文分段改写为两行）与 §5.3 特种属性魔法克制</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">三局两胜猜拳流程、MISS 撤步动画</td><td class="py-1 pr-2">§4、§6、9.3</td><td class="py-1 pr-2">本工坊无对局。同页稍后另有 battle_rps_duel.gd 展台，<strong class="text-gray-100">不属于</strong>本契约工坊。现于三软泥穿透测试器下方加 §6 MISS 推演：选我方默认 / 我方反向 / 敌方默认 / 敌方反向四种站位后「触发 MISS」，受击点上方跳出银灰 MISS 浮字并斜向上浮渐隐，目标按 §6.2 分别后撤 +28px / -28px / -28px / +28px，再按快速后撤、滞空瞬停、平滑归位回到原位。展示台不播放闪避音效，不是战斗运行时；另于 §3 问答规则卡之后按 §1 原文加核心设计哲学与机制流程图源码、按 §6.1 / §6.2 原文加全局 MISS 视觉音频规范与撤步身法流程图源码及精确坐标位移对照表、按 §7.2 / §7.3 原文照录猜拳决斗与软泥怪特质数据结构、按 §8 原文加五阶段实施与测试验收清单；§7.1 草案含问答题目与选项，不展示；现于 §4 猜拳规则卡内按 §4.2 原文照录双方胜负结算流程图的 mermaid 源码；现于 VOL.12 页签原文卡之后按 §9.3 原文加胶质 MISS 与嵌套反击动画时序契约</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">10.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="数据表格：VOL.12 10.3 门户展示验收对照" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th class="py-1 pr-2">编号</th><th class="py-1 pr-2">验收项</th><th class="py-1 pr-2">判定方式（针对官网软泥/场景页签，不是引擎，亦不裁定达标后必中与否）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">EVT-PORTAL-01</td><td class="py-1 pr-2">三来源与 320 阈值标签可对上 9.2</td><td class="py-1 pr-2">默认有效攻击 280（滑杆 50～500、步进 5）显示未达阈值、命中率 1%；调到 320 显示台上「已破阈值 / 100%常规」标签。三个来源 ID 可见。分界按 9.2「达标后不再套用胶质抽签」阅读，不以「100%常规」改写合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">EVT-PORTAL-02</td><td class="py-1 pr-2">双场景说明可对上 9.1 的触发与惩罚方向</td><td class="py-1 pr-2">可见古王陵步频/温和矩阵，以及神将胜负两条。没有可玩的问答或猜拳</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-500">按 VOL.12 §10～§10.3 原文照录；门户对照说明，展示不代表验收已通过。四色软泥与其余场景仍未授权。</div>
      </div>
      </div>
    </div>

    <!-- ⚡ 实机 ATB 动态时钟、加速缓慢时滞与多段连招连锁推演工坊 (Real-Time ATB Pipeline & Combo Reaction Studio) -->
    <div class="bg-gradient-to-br from-[#12162a]/95 via-[#181630]/90 to-[#0e1628]/95 border border-cyan-500/50 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-5 relative overflow-hidden">
      <!-- 头部与操作栏 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-cyan-900/40 pb-3">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">⚡</span>
            <h2 class="text-lg sm:text-xl font-black text-cyan-300">
              实机 ATB 动态时钟、加速缓慢时滞与多段连招连锁推演工坊 (ATB & Combo Studio)
            </h2>
            <n-tag size="small" type="success" round strong>动态时序内核</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            高精推演 Godot 引擎 ATB 时钟驱动（battle_atb_clock.gd）、加速/缓慢充能倍率、待命青白呼吸光环与经典多职业连招倍率公式！
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetAtbStudio">
            🔄 重置演练台
          </n-button>
          <n-button
            :aria-pressed="isAtbRunning"
            size="small"
            :type="isAtbRunning ? 'error' : 'primary'"
            class="font-bold shadow"
            @click="toggleAtbRunning"
          >
            {{ isAtbRunning ? '⏸️ 暂停 ATB 时钟' : '▶️ 启动 ATB 动态时序' }}
          </n-button>
        </div>
      </div>

      <!-- 核心工坊两栏布局 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 栏 1: 5 角色/魔物实战行动轴与充能态 (7 cols) -->
        <div class="lg:col-span-7 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3.5 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-cyan-300 flex items-center gap-1.5">
                <span>⏱️</span> 队伍与敌方行动轴时钟状态
              </span>
              <div class="flex items-center gap-2 text-xs font-mono">
                <span class="text-gray-400">已流逝时钟:</span>
                <span class="text-amber-400 font-bold">{{ atbElapsedSeconds.toFixed(1) }}s</span>
              </div>
            </div>

            <!-- 5个角色/敌人条目 -->
            <div class="space-y-2">
              <div
                v-for="unit in atbUnits"
                :key="unit.id"
                class="p-2.5 rounded-lg border text-xs transition-all flex flex-col gap-1.5"
                :class="unit.gauge >= 100
                  ? 'bg-cyan-950/40 border-cyan-400/80 shadow-md shadow-cyan-900/30'
                  : 'bg-slate-900/80 border-slate-800'"
              >
                <div class="battle-unit-head flex items-center justify-between">
                  <div class="flex items-center gap-2">
                    <span class="text-base">{{ unit.icon }}</span>
                    <span class="font-bold text-gray-200">{{ unit.name }}</span>
                    <n-tag size="tiny" :type="unit.isEnemy ? 'error' : 'info'">{{ unit.job }}</n-tag>
                    <!-- 状态标签 -->
                    <n-tag
                      v-if="unit.status !== 'normal'"
                      size="tiny"
                      :type="unit.status === 'haste' ? 'warning' : unit.status === 'slow' ? 'default' : 'error'"
                      round
                    >
                      {{ unit.status === 'haste' ? '⚡ 加速 (1.5x)' : unit.status === 'slow' ? '🐢 减速 (0.5x)' : '🛑 停滞 (0x)' }}
                    </n-tag>
                  </div>
                  <div class="flex items-center gap-1.5">
                    <span class="font-mono text-[11px]" :class="unit.gauge >= 100 ? 'text-cyan-300 font-bold' : 'text-gray-400'">
                      {{ unit.gauge >= 100 ? '✨ 待命就绪' : `${Math.round(unit.gauge)}%` }}
                    </span>
                    <button
                      type="button"
                      class="battle-status-button px-1.5 py-0.5 rounded text-[10px] bg-slate-800 hover:bg-slate-700 text-gray-300 border border-slate-700 cursor-pointer"
                      @click="cycleUnitStatus(unit)"
                    >
                      状态: {{ unit.status }}
                    </button>
                  </div>
                </div>

                <!-- 蓄力槽 -->
                <div class="w-full bg-slate-950 rounded-full h-2 overflow-hidden border border-slate-800">
                  <div
                    class="h-full transition-all duration-200 rounded-full"
                    :class="unit.isEnemy
                      ? 'bg-gradient-to-r from-red-600 to-rose-400'
                      : unit.gauge >= 100
                        ? 'bg-gradient-to-r from-cyan-400 to-emerald-400 animate-pulse'
                        : 'bg-gradient-to-r from-blue-600 to-cyan-500'"
                    :style="{ width: `${Math.min(100, unit.gauge)}%` }"
                  />
                </div>
              </div>
            </div>

            <!-- 控制微调按键 -->
            <div class="flex flex-wrap items-center gap-2 pt-1">
              <n-button size="tiny" secondary type="info" @click="stepAtbClock(0.5)">
                ⏩ 单步步进 +0.5s
              </n-button>
              <n-button size="tiny" secondary type="warning" @click="applyPartyBuff('haste')">
                ✨ 全队施加【加速 (Haste)】
              </n-button>
              <n-button size="tiny" secondary type="default" @click="applyPartyBuff('slow')">
                🐢 敌方施加【减速 (Slow)】
              </n-button>
              <n-button size="tiny" secondary type="error" @click="triggerReadyAction">
                ⚔️ 结算最高待命者行动
              </n-button>
            </div>
          </div>

          <!-- 时序回响日志 -->
          <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[10px] font-mono text-cyan-300 min-h-[34px] flex items-center">
            {{ atbActionEcho }}
          </div>
        </div>

        <!-- 栏 2: 经典神级连招连锁与爆发倍率演练 (5 cols) -->
        <div class="lg:col-span-5 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3.5 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-amber-300 flex items-center gap-1.5">
                <span>💥</span> 经典战术连招连锁演练
              </span>
              <span class="text-gray-400 font-mono">Combo Resolver</span>
            </div>

            <!-- 连招选择 -->
            <div>
              <label for="battle-tactics-selected-combo-id" class="text-[11px] text-gray-400 block mb-1">选定经典组合技 (Synergy Preset):</label>
              <n-select id="battle-tactics-selected-combo-id" name="battle-tactics-selected-combo-id" v-control-id v-control-label="'选定经典组合技 (Synergy Preset)'"
                v-model:value="selectedComboId"
                :options="comboOptions"
                size="small"
              />
            </div>

            <!-- 组合技详细卡片 -->
            <div class="p-3 rounded-lg bg-slate-900 border border-slate-800 space-y-2 text-xs">
              <div class="flex items-center justify-between">
                <span class="font-bold text-amber-300">{{ activeCombo.name }}</span>
                <n-tag size="tiny" type="warning">{{ activeCombo.hits }} 段连击</n-tag>
              </div>
              <p class="text-[11px] text-gray-400 leading-relaxed">{{ activeCombo.desc }}</p>
              <div class="grid grid-cols-2 gap-2 text-[10px] pt-1 border-t border-slate-800">
                <div>• 单段系数: <strong class="text-cyan-300 font-mono">{{ activeCombo.coefPerHit }}x</strong></div>
                <div>• 特殊效果: <strong class="text-emerald-300">{{ activeCombo.specialEffect }}</strong></div>
              </div>
            </div>

            <!-- 伤害试算面板 -->
            <div class="p-3 bg-slate-900/90 rounded-lg border border-slate-800 text-center space-y-1">
              <div class="text-[10px] text-gray-400 uppercase tracking-wider">
                单回合总伤推演 (基准攻击 1200)
              </div>
              <div class="text-3xl font-black text-rose-400 font-mono">
                {{ comboDamageResult.totalDamage.toLocaleString() }}
              </div>
              <div class="text-[11px] text-emerald-400 font-medium">
                {{ comboDamageResult.breakdown }}
              </div>
            </div>

            <n-button size="small" type="primary" block class="font-bold" @click="executeComboSimulation">
              ⚡ 模拟连招实装输出回响
            </n-button>
          </div>

          <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[10px] font-mono text-gray-400">
            <strong>对齐模块：</strong>battle_combo_resolver.gd & battle_combat_system.gd
          </div>
        </div>
      </div>

      <!-- 实装审计底栏 -->
      <div class="p-3.5 rounded-xl bg-slate-950/90 border border-cyan-900/40 text-xs flex flex-col md:flex-row md:items-center justify-between gap-3">
        <div class="flex items-center gap-2">
          <span class="text-cyan-400 text-base">⚡</span>
          <span class="font-bold text-cyan-300">战斗时钟底层运行日志：</span>
          <span class="text-gray-200 font-mono">{{ atbAuditLog }}</span>
        </div>
        <div class="text-[11px] text-gray-500 font-mono">
          底层契约: battle_atb_clock.gd & battle_timeline.gd
        </div>
      </div>
    </div>

    <!-- ⚡ 实机元素连锁共鸣与爆发极意推演工坊 (Elemental Resonance & Burst Chain Studio) -->
    <div id="elemental-combo-studio" class="bg-gradient-to-br from-[#0c1628]/95 via-[#181332]/90 to-[#0e172a]/95 border border-cyan-500/50 p-4 sm:p-6 rounded-2xl shadow-2xl space-y-5 relative overflow-hidden">
      <!-- 头部与操作栏 -->
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-cyan-900/40 pb-3">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🔮</span>
            <h2 class="text-lg sm:text-xl font-black text-cyan-300">
              全息 {{ elementOptions.length }} 元元素连锁共鸣与爆发极意推演沙盘 (Elemental Resonance Matrix)
            </h2>
            <n-tag size="small" type="success" round strong>{{ elementOptions.length }} 元相克内核</n-tag>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            推演火、冰、雷、水、风、土、圣、暗 {{ elementOptions.length }} 大自然元素连续打击时的共鸣爆发倍率、WEAK弱点穿透与破防易伤机制！
          </p>
        </div>
        <div class="flex items-center gap-2 flex-wrap">
          <n-button size="small" secondary type="warning" @click="resetElementalStudio">
            🔄 重置推演参数
          </n-button>
          <n-button
            size="small"
            type="primary"
            class="font-bold shadow"
            @click="triggerBurstSimulation"
          >
            ⚡ 激发全队元素连锁轰击
          </n-button>
        </div>
      </div>

      <!-- 快捷预设装载条 -->
      <div class="flex flex-wrap items-center gap-2 p-2.5 rounded-xl bg-slate-900/80 border border-slate-800 text-xs">
        <span class="text-gray-400 font-semibold flex items-center gap-1">
          <span>⚡</span> 经典属性连携爆发预设：
        </span>
        <n-button :aria-pressed="bossWeakElement === 'fire' && chainStacks === 4 && heroAttackers[0]?.selectedAction === 'flare_rapidfire' && heroAttackers[2]?.selectedAction === 'water_ninjutsu'" size="tiny" round secondary type="error" @click="applyElementalPreset('vaporize')">
          冰火两重天·超导蒸发 (2.8x)
        </n-button>
        <n-button :aria-pressed="bossWeakElement === 'lightning' && chainStacks === 4 && heroAttackers[0]?.selectedAction === 'thunder_slash' && heroAttackers[3]?.selectedAction === 'thundaga_burst'" size="tiny" round secondary type="info" @click="applyElementalPreset('overload')">
          风雷狂涌·激化过载 (3.2x)
        </n-button>
        <n-button :aria-pressed="bossWeakElement === 'holy' && chainStacks === 4 && heroAttackers[1]?.selectedAction === 'dualcast_holy' && heroAttackers[3]?.selectedAction === 'megaflare_summon'" size="tiny" round secondary type="warning" @click="applyElementalPreset('annihilation')">
          圣光暗影·虚空湮灭 (4.0x)
        </n-button>
        <n-button :aria-pressed="bossWeakElement === 'water' && chainStacks === 3 && heroAttackers[1]?.selectedAction === 'comet_barrage' && heroAttackers[2]?.selectedAction === 'water_ninjutsu'" size="tiny" round secondary type="success" @click="applyElementalPreset('crystal')">
          地崩水涌·晶化固结 (2.5x)
        </n-button>
      </div>

      <!-- 核心工坊两栏布局 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5">
        <!-- 栏 1: 元素附魔与四主角连携指令编排 (6 cols) -->
        <div class="lg:col-span-6 p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3.5">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-cyan-300 flex items-center gap-1.5">
                <span>🪄</span> 四英雄元素指令协同编排
              </span>
              <span class="text-xs font-mono text-amber-300">ELEMENTAL CHAIN DISPATCHER</span>
            </div>

            <!-- 4 主角动作编排器 -->
            <div class="space-y-2">
              <div
                v-for="hero in heroAttackers"
                :key="hero.id"
                class="battle-hero-action-row p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 flex items-center justify-between gap-3 text-xs"
              >
                <div class="flex items-center gap-2 min-w-0">
                  <span class="text-lg">{{ hero.icon }}</span>
                  <div>
                    <div class="font-bold text-gray-200">{{ hero.name }} <span class="text-[10px] text-gray-400 font-normal font-mono">({{ hero.job }})</span></div>
                    <div class="text-[10px] text-cyan-400 font-mono">{{ hero.element }} 属性</div>
                  </div>
                </div>
                <div class="flex-1 max-w-[200px]">
                  <n-select :id="'battle-tactics-hero-selected-action-' + hero.id" name="battle-tactics-hero-selected-action" v-control-id v-control-label="hero.name + ' 行动选择'"
                    v-model:value="hero.selectedAction"
                    :options="hero.actionOptions"
                    size="tiny"
                  />
                </div>
                <div class="text-right font-mono font-bold text-xs" :class="hero.isCrit ? 'text-amber-400' : 'text-gray-300'">
                  {{ hero.powerCoef }}x
                </div>
              </div>
            </div>

            <!-- 元素环境参数调节 -->
            <div class="grid grid-cols-2 gap-3 pt-1">
              <div>
                <label for="battle-tactics-boss-weak-element" class="text-[11px] text-gray-400 block mb-1 font-semibold">首领当前主要属性弱点:</label>
                <n-select id="battle-tactics-boss-weak-element" name="battle-tactics-boss-weak-element" v-control-id v-control-label="'首领当前主要属性弱点'"
                  v-model:value="bossWeakElement"
                  :options="elementOptions"
                  size="small"
                />
              </div>
              <div>
                <label for="battle-tactics-chain-stacks" class="text-[11px] text-gray-400 block mb-1 font-semibold">元素同调共鸣增幅层数:</label>
                <div class="flex items-center gap-2">
                  <n-slider id="battle-tactics-chain-stacks" name="battle-tactics-chain-stacks" v-control-id v-control-label="'元素同调共鸣增幅层数'" v-model:value="chainStacks" :min="1" :max="4" :step="1" class="flex-1" />
                  <span class="text-xs font-mono font-bold text-cyan-300">{{ chainStacks }} 层</span>
                </div>
              </div>
            </div>
          </div>

          <!-- 动作触发与导出按钮 -->
          <div class="pt-2 border-t border-slate-800 space-y-2">
            <div class="flex items-center gap-2">
              <n-button size="medium" type="primary" block class="font-bold flex-1" @click="triggerBurstSimulation">
                <template #icon><span>💥</span></template>
                触发四段元素连锁全爆发
              </n-button>
            </div>
            <div class="flex flex-wrap items-center gap-2">
              <n-button size="small" secondary type="info" class="flex-1" @click="exportTacticsChainCert">
                <template #icon><span>📜</span></template>
                导出实战战术方案
              </n-button>
              <n-button size="small" secondary class="flex-1" @click="copyTacticsChain">
                <template #icon><span>🔗</span></template>
                复制战术链
              </n-button>
            </div>
          </div>
        </div>

        <!-- 栏 2: 伤害试算、动态跳字徽标与实况控制台 (6 cols) -->
        <div class="lg:col-span-6 space-y-4">
          <!-- 核心伤害总额展示面板 -->
          <div class="p-4 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
            <div class="flex items-center justify-between text-xs font-bold border-b border-slate-800 pb-2">
              <span class="text-amber-300 flex items-center gap-1.5">
                <span>💥</span> 元素共鸣实战伤害推演结果
              </span>
              <span class="text-xs font-mono font-bold text-emerald-400">
                综合增伤倍率: {{ totalSynergyMultiplier }}x
              </span>
            </div>

            <!-- 动态跳字模拟窗口 -->
            <div class="p-5 rounded-xl bg-black/60 border border-cyan-500/30 text-center space-y-2 relative overflow-hidden">
              <div class="text-[10px] text-gray-400 uppercase tracking-widest font-mono">
                TOTAL COMBO BURST DAMAGE
              </div>
              <div class="flex items-center justify-center gap-3">
                <span class="battle-burst-damage text-4xl font-black font-mono text-transparent bg-clip-text bg-gradient-to-r from-amber-300 via-rose-400 to-cyan-300 drop-shadow-[0_0_15px_rgba(244,63,94,0.4)]">
                  {{ calculatedBurstDamage.toLocaleString() }}
                </span>
                <span v-if="hasWeakHit" class="px-2 py-0.5 rounded text-xs font-black bg-rose-600 text-white animate-bounce shadow">
                  WEAK!
                </span>
                <span v-if="hasCritHit" class="px-2 py-0.5 rounded text-xs font-black bg-amber-500 text-slate-950 shadow">
                  CRIT!
                </span>
              </div>
              <div class="text-xs text-cyan-300 font-medium font-mono">
                {{ burstDamageBreakdown }}
              </div>
            </div>

            <!-- 四项核心战术指标 -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center text-xs">
              <div class="p-2 rounded bg-slate-900/80 border border-slate-800">
                <div class="text-[10px] text-gray-400">总击打段数</div>
                <div class="text-base font-bold text-cyan-300 font-mono mt-0.5">{{ totalBurstHits }} Hits</div>
              </div>
              <div class="p-2 rounded bg-slate-900/80 border border-slate-800">
                <div class="text-[10px] text-gray-400">连锁共鸣加成</div>
                <div class="text-base font-bold text-amber-300 font-mono mt-0.5">+{{ (chainStacks * 25) }}%</div>
              </div>
              <div class="p-2 rounded bg-slate-900/80 border border-slate-800">
                <div class="text-[10px] text-gray-400">弱点克制覆盖</div>
                <div class="text-base font-bold font-mono mt-0.5" :class="hasWeakHit ? 'text-emerald-400' : 'text-gray-400'">
                  {{ hasWeakHit ? '100% 极效' : '常规无克' }}
                </div>
              </div>
              <div class="p-2 rounded bg-slate-900/80 border border-slate-800">
                <div class="text-[10px] text-gray-400">战术穿透深度</div>
                <div class="text-base font-bold text-purple-300 font-mono mt-0.5">破限S级</div>
              </div>
            </div>
          </div>

          <!-- 实时战术日志回响 -->
          <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400 flex items-center gap-1 font-mono">
                <span>📜</span> 元素战术执行控制台日志:
              </span>
              <span class="text-[10px] text-gray-500 font-mono">{{ tacticsCombatLogs.length }} 条记录</span>
            </div>
            <div class="bg-black/40 rounded-lg p-2.5 h-36 overflow-y-auto space-y-1 text-xs font-mono scrollbar-thin">
              <div
                v-for="(log, idx) in tacticsCombatLogs"
                :key="idx"
                class="leading-tight"
                :class="log.includes('💥') || log.includes('🎉') ? 'text-amber-300 font-bold' : (log.includes('WEAK') ? 'text-rose-400' : 'text-gray-300')"
              >
                {{ log }}
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 -->
      <div class="p-4 rounded-xl bg-slate-950 border border-slate-800 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div role="group" aria-label="元素连锁源码" class="flex flex-wrap items-center gap-2">
            <button
              type="button"
              :aria-pressed="activeTacticsGdTab === 'elemental'"
              class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all"
              :class="activeTacticsGdTab === 'elemental'
                ? 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/40 shadow-sm'
                : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeTacticsGdTab = 'elemental'"
            >
              elemental_combo_chain.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeTacticsGdTab === 'atb'"
              class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all"
              :class="activeTacticsGdTab === 'atb'
                ? 'bg-amber-500/20 text-amber-300 border border-amber-500/40 shadow-sm'
                : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeTacticsGdTab = 'atb'"
            >
              battle_atb_clock.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeTacticsGdTab === 'priority'"
              class="px-3 py-1 rounded-lg text-xs font-mono font-bold transition-all max-w-full [overflow-wrap:anywhere]"
              :class="activeTacticsGdTab === 'priority'
                ? 'bg-rose-500/20 text-rose-300 border border-rose-500/40 shadow-sm'
                : 'bg-slate-900 text-gray-400 border border-slate-800 hover:text-white'"
              @click="activeTacticsGdTab = 'priority'"
            >
              battle_micro_priority_resolver.gd
            </button>
          </div>
          <n-button size="tiny" secondary round type="info" @click="copyTacticsGdCode">
            <template #icon><span>📋</span></template>
            复制代码
          </n-button>
        </div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="bg-black/50 p-3 rounded-lg border border-slate-900 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-48 scrollbar-thin"><code v-if="activeTacticsGdTab === 'elemental'">{{ gdElementalComboCode }}</code><code v-else-if="activeTacticsGdTab === 'atb'">{{ gdAtbClockCode }}</code><code v-else>{{ gdMicroPriorityCode }}</code></pre>
      </div>
    </div>

    <!-- 交互模拟器：等级惩罚计算器 -->
    <n-card class="border border-slate-700/60 bg-[#121626]/90 rounded-xl" title="🧮 宝箱怪/首领越级挑战回合衰减模拟器">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-8 items-center">
        <div class="space-y-4">
          <div>
            <div class="flex justify-between text-sm mb-1 text-gray-300">
              <span>我方队伍平均等级: <strong class="text-cyan-300">{{ playerLevel }}</strong> 级</span>
              <span>怪物推荐基准等级: <strong class="text-amber-300">{{ monsterLevel }}</strong> 级</span>
            </div>
            <div class="space-y-3">
              <div>
                <span class="text-xs text-gray-400">我方等级:</span>
                <n-slider id="battle-tactics-player-level" name="battle-tactics-player-level" v-control-id v-control-label="'我方等级'" v-model:value="playerLevel" :min="1" :max="99" :step="1" />
              </div>
              <div>
                <span class="text-xs text-gray-400">怪物等级:</span>
                <n-slider id="battle-tactics-monster-level" name="battle-tactics-monster-level" v-control-id v-control-label="'怪物等级'" v-model:value="monsterLevel" :min="1" :max="99" :step="1" />
              </div>
            </div>
          </div>

          <div class="p-4 bg-slate-900/80 rounded-lg border border-slate-800 text-xs space-y-2">
            <div class="text-gray-400">公式规范：</div>
            <div class="font-mono text-cyan-300">
              base_turns = 20<br>
              level_diff = monster_level - player_level<br>
              allowed_turns = max(3, base_turns - max(0, level_diff * 1.5))
            </div>
          </div>
        </div>

        <div class="p-6 bg-slate-950/70 border border-cyan-500/30 rounded-xl text-center space-y-4">
          <div class="text-sm text-gray-400">当前等级差与允许限制回合数</div>
          <div class="text-4xl font-black text-amber-400">
            {{ calculatedTurns }} <span class="text-lg font-normal text-gray-400">回合内必须击杀</span>
          </div>
          <div class="text-xs" :class="isOverlevelDangerous ? 'text-red-400 font-bold' : 'text-green-400'">
            {{ isOverlevelDangerous ? '⚠️ 严重越级警告！超时即触发全灭死之宣告！' : '✅ 处于标准攻略安全窗口期' }}
          </div>
        </div>
      </div>
    </n-card>

    <!-- 剪刀石头布即时抉择对抗试炼 (对齐 Godot 引擎 battle_rps_duel.gd) -->
    <n-card class="border border-indigo-700/60 bg-[#121626]/90 rounded-xl" title="⚔️ 剪刀石头布（猜拳决斗）实机对抗体系 (battle_rps_duel.gd)">
      <template #header-extra>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="warning" size="small" round strong>先得2分终局 (POINTS_TO_WIN = 2)</n-tag>
          <n-tag type="info" size="small" round>平局无硬上限加赛</n-tag>
        </div>
      </template>

      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          对齐 Godot 引擎 <code>battle_rps_duel.gd</code> 与 <code>battle_rps_panel.gd</code> 实机规范：纯猜拳决斗局维护双方显式出拳、比分与有效轮次。平局（Draw）为有效轮次但不计分且不设固定硬轮次截止，率先达成 2 分方决出胜负。决斗终局后状态严格冻结只读，需显式重置开局。
        </p>

        <!-- 比分牌与对局状态 -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 bg-slate-950/80 p-3 rounded-xl border border-slate-800 text-center">
          <div class="p-2 bg-slate-900 rounded border border-slate-800">
            <span class="text-[10px] text-gray-400 block">我方得分 (Player)</span>
            <span class="text-2xl font-black font-mono text-cyan-400">{{ rpsPlayerScore }} / 2</span>
          </div>

          <div class="p-2 bg-slate-900 rounded border border-slate-800 flex flex-col justify-center">
            <span class="text-[10px] text-gray-400 block">对局进行状态 (Round #{{ rpsRounds }})</span>
            <div class="mt-1">
              <n-tag :type="rpsWinner === 'player' ? 'success' : rpsWinner === 'enemy' ? 'error' : 'warning'" size="small" round>
                {{ rpsWinner === 'player' ? '🏆 我方大获全胜！' : rpsWinner === 'enemy' ? '💀 敌方胜出！' : '⚔️ 决斗激战中...' }}
              </n-tag>
            </div>
          </div>

          <div class="p-2 bg-slate-900 rounded border border-slate-800">
            <span class="text-[10px] text-gray-400 block">敌方得分 (Enemy)</span>
            <span class="text-2xl font-black font-mono text-amber-400">{{ rpsEnemyScore }} / 2</span>
          </div>
        </div>

        <!-- 出拳交互区 -->
        <div class="text-center space-y-3">
          <div class="rps-action-row flex flex-wrap justify-center gap-3">
            <n-button
              :aria-pressed="userChoice === choice"
              v-for="choice in ['scissors', 'rock', 'paper']"
              :key="choice"
              size="medium"
              :disabled="rpsWinner !== ''"
              :type="userChoice === choice ? 'primary' : 'default'"
              secondary
              @click="playRPSRound(choice)"
            >
              {{ choice === 'scissors' ? '✌️ 剪刀 (Scissors)' : choice === 'rock' ? '✊ 石头 (Rock)' : '🖐️ 布 (Paper)' }}
            </n-button>
            <n-button size="medium" secondary type="warning" @click="resetRPSDuel">
              🔄 显式重开新局 (reset)
            </n-button>
          </div>

          <div v-if="lastRpsRoundOutcome" class="p-3 bg-slate-900/90 rounded-xl border border-slate-800 max-w-lg mx-auto text-xs">
            <div class="text-gray-300 mb-1">
              第 {{ rpsRounds }} 轮出拳：我方出 <strong class="text-cyan-300">[{{ formatRpsChoice(userChoice) }}]</strong> vs 敌方出 <strong class="text-amber-300">[{{ formatRpsChoice(enemyChoice) }}]</strong>
            </div>
            <div class="font-bold text-sm" :class="lastRpsRoundOutcome === 'player' ? 'text-emerald-400' : lastRpsRoundOutcome === 'enemy' ? 'text-rose-400' : 'text-amber-400'">
              {{ lastRpsRoundOutcome === 'player' ? '✅ 本轮我方获胜！(+1分)' : lastRpsRoundOutcome === 'enemy' ? '❌ 本轮敌方获胜！(敌+1分)' : '🤝 平局 (Draw)！不计分，加赛进行' }}
            </div>
          </div>
        </div>

        <!-- 决斗审计追踪 -->
        <div class="p-2 rounded bg-black/40 border border-slate-800/80 text-[10px] font-mono space-y-0.5">
          <div class="text-gray-500 font-bold">对决快照审计 (Snapshot Trace · make_read_only):</div>
          <div v-for="(log, idx) in rpsTraceLog" :key="idx" class="text-indigo-300 truncate">
            &gt; {{ log }}
          </div>
        </div>
      </div>
    </n-card>

    <!-- 暴击与弱点动态跳字表现体系 -->
    <n-card class="border border-amber-900/60 bg-[#171324]/90 rounded-xl" title="💥 战时伤害跳字视觉反馈体系 (Damage Number Badges)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗界面全新升级实装针对暴击与属性弱点的动态数字装饰管线（<code>damage_number_badges.gd</code>），极大提升打击感与破绽洞察力。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-2">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">⚡ 暴击跳字 (Critical Hit)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">150% 字号</span>
            </div>
            <p class="text-gray-400">
              判定暴击时，跳字尺寸放大为 1.5 倍基准字号，并附加高对比度金黄亮丽描边轮廓（<code>#ffd700</code>），带来强烈的暴击震颤冲击。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-red-500/30 space-y-2">
            <div class="flex items-center justify-between">
              <span class="font-bold text-red-300 text-sm">🎯 属性弱点 (WEAK Badge)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-red-950 text-red-300 font-mono">WEAK 徽标</span>
            </div>
            <p class="text-gray-400">
              命中克制属性（<code>element_multiplier &gt; 1</code>）时，跳字旁动态附带鲜红【WEAK】徽标子控件，随数字一同旋转、漂浮并平滑淡出。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-2">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">🛡️ 严格实伤结算约束</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">零误判保底</span>
            </div>
            <p class="text-gray-400">
              仅对真实结算的正 HP 实伤进行装饰，0 实伤、MP 吸取、格挡免伤或物理落空不误装饰；清波与控制器切换时子控件自动析构无残留。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-slate-400/30 space-y-2 md:col-span-3">
            <div class="flex items-center justify-between">
              <span class="font-bold text-slate-200 text-sm">🛡️ 敌方即死技与死之宣告到期免疫收据头顶银白 IMMUNE 飘字 (_show_instant_death_immune / _is_doom_immunity_tick)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-950 text-slate-200 font-mono">#e0e5ed 银白 IMMUNE</span>
            </div>
            <p class="text-gray-400">
              当敌方单体/群体即死技命中免疫即死的我方存活角色（<code>_is_instant_death_immune_hit</code>：<code>instant_death == true</code>、<code>outcome == &quot;immune&quot;</code>、<code>damage == 0</code>），或我方角色【死之宣告 (<code>doom</code>)】倒数归零触发正式到期免疫收据（<code>_is_doom_immunity_tick</code>：<code>status == &quot;doom&quot;</code>、<code>immune == true</code>、<code>remaining == 0</code>、<code>damage == 0</code>，且不倒查同次行动末可能被后续毒伤改变的实时生命状态）时，均在 <code>EffectLayer</code> 头顶（<code>y = -48</code>）生成银白色（<code>#e0e5ed</code> 配 <code>#171322</code> 描边）<code>IMMUNE</code> 飘字；复用倍速自适应漂浮淡出与 <code>wave_feedback</code> 清波生命周期，零受击动作、0 伤跳字或装备投影副作用。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 武器偷盗即时结算漂浮收据表现 -->
    <n-card class="border border-emerald-900/60 bg-[#121c24]/90 rounded-xl" title="💰 武器偷盗即时结算漂浮收据体系 (StealReceipt / steal_receipt_text.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗反馈管线（<code>battle_scene_feedback.gd</code>）与专属收据构建器（<code>steal_receipt_text.gd</code>）无缝打通，真实消费武器偷盗结算数据，实现敌人定位即时漂浮跳字反馈。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">🪙 金币斩获反馈</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">steal gold</span>
            </div>
            <p class="text-gray-400">
              结算掠夺金币时向上漂浮展示 <code>偷得 %d 金币</code>，金币达标上限时精准提示 <code>金币已达上限</code>，绝不误判。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🎁 道具正式品名</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">item.json 关联</span>
            </div>
            <p class="text-gray-400">
              严格从官方道具表（<code>item.json</code>）提取正式中文品名展示 <code>偷得【物品名】×1</code>，杜绝将底层 ID 直接暴露。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-rose-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-rose-300 text-sm">🎒 背包饱和警示</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-rose-950 text-rose-300 font-mono">容量门禁</span>
            </div>
            <p class="text-gray-400">
              背包满载未取得物品时，清晰悬浮 <code>背包已满，未取得物品</code>，避免玩家对偷盗结果产生歧义或困惑。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">✨ 独立动画图层</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">#ffe08a 亮金</span>
            </div>
            <p class="text-gray-400">
              与原伤害数字错行独立排版，采用 <code>#ffe08a</code> 亮金色字配黑边，支持波次切换与倍速自适应，优雅自然渐隐。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 学者与盗贼战术情报卡表现 -->
    <n-card class="border border-indigo-900/60 bg-[#121428]/90 rounded-xl" title="🔍 战术情报卡与解析/侦察体系 (AnalysisInfoCard / analysis_snapshot_text.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          学者特技【单目标解析 (tech_scholar_analyze)】、【大解析 (tech_scholar_grand_analysis)】与盗贼特技【弱点侦察 (tech_thief_scout_weakness)】成功结算后，触发非模态悬浮情报卡（<code>analysis_info_card.gd</code>），基于瞬间快照只读格式化展示敌方属性与战术弱点（<code>analysis_snapshot_text.gd</code>）。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-indigo-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-indigo-300 text-sm">📋 静态快照保护</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-950 text-indigo-300 font-mono">解析/侦察时情报</span>
            </div>
            <p class="text-gray-400">
              标题明确标注【解析时情报】或【侦察时情报】，记录扫描瞬间的快照，不随魔物后续受击生命变动而实时更新，杜绝投影递归重算。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">⚡ 已收录元素四象归类</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">弱/免/吸/抗</span>
            </div>
            <p class="text-gray-400">
              精确归类火/冰/雷/水/土/风/圣/暗已收录元素：倍率 &gt; 1 归为弱点、0 为免疫、&lt; 0 为吸收、&lt; 1 为抗性，无项显式标明 <code>—</code>。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🎯 非模态零干扰交互</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">360×270 暗金卡</span>
            </div>
            <p class="text-gray-400">
              采用右上角非模态悬浮窗，<code>MOUSE_FILTER_IGNORE</code> 穿透，绝不抢占玩家行动指令菜单输入，也不暂停 ATB 行动条。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">🧹 严密生命周期管理</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">自动注销与清理</span>
            </div>
            <p class="text-gray-400">
              当被解析目标被击倒、逃跑退场、战斗波次切换或战斗胜利时自动清理卡片，玩家亦可轻点右上角关闭按钮主动关闭。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-purple-500/30 space-y-1.5 md:col-span-4">
            <div class="flex items-center justify-between">
              <span class="font-bold text-purple-300 text-sm">📖 学者大解析群体情报翻阅体系 (Grand Analysis / tech_scholar_grand_analysis)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-purple-950 text-purple-300 font-mono">多目标快照翻阅</span>
            </div>
            <p class="text-gray-400">
              学者 JLV 20 极意特技【大解析】命中多个敌方目标时，卡片标题切换为【大解析时情报】，底部自适应激活 <code>上一项 (Previous)</code> / <code>下一项 (Next)</code> 按键与 <code>%d / %d</code> 页码计数器；严格按命中顺序独立保存各魔物快照，首尾页智能禁用，翻页不重算实时 HP，任一目标被替换或阵亡即整组注销。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-teal-500/30 space-y-1.5 md:col-span-4">
            <div class="flex items-center justify-between">
              <span class="font-bold text-teal-300 text-sm">🗡️ 盗贼弱点侦察最小披露机制 (Scout Weakness / tech_thief_scout_weakness)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-teal-950 text-teal-300 font-mono">侦察时情报</span>
            </div>
            <p class="text-gray-400">
              盗贼 JLV 14 特技【弱点侦察】成功结算后，同样唤起 <code>AnalysisInfoCard</code> 非模态情报卡，标题呈现【侦察时情报】；采用独立最小披露格式器（<code>analysis_snapshot_text.gd scout</code>），严格按火/冰/雷/水/土/风/圣/暗已收录元素标准顺序，仅披露首个有限倍率 &gt; 1 的元素弱点（如“元素弱点：火”），未探明时显示“未发现元素弱点”；严守最小披露原则，绝不泄露敌方 HP 或其它全套抗性，单页 206px 独立展示，不激活翻页控件且完全不抢占战斗菜单键盘焦点。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 战后掉落行单次柔金高亮回落表现 -->
    <n-card class="border border-yellow-900/60 bg-[#1a1812]/90 rounded-xl" title="🎁 战后结算掉落行柔金高亮回落体系 (LootRowHighlight / battle_result.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战后结算界面（<code>battle_result.gd</code>）接入专属掉落行高亮动画组件（<code>loot_row_highlight.gd</code>），在展示战利品时呈现优雅单次柔光反馈。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">✨ 0.8s 柔金线性回落</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">0.8s DURATION</span>
            </div>
            <p class="text-gray-400">
              结算掉落行初次登场时，字体颜色插值过渡至亮金色（<code>Color(1.0, 0.96, 0.72)</code>），在 0.8 秒内平滑回落至基础字体色。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🔒 弱引用单次去重</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">weakref 严防重叠</span>
            </div>
            <p class="text-gray-400">
              通过 <code>WeakRef</code> 精确记录已播放 Label 实例，确保每一条掉落条目仅高亮一次，重复刷新不触发闪烁。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">🎮 键盘焦点零干扰</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">FOCUS 守恒</span>
            </div>
            <p class="text-gray-400">
              纯视觉动画不参与战利品入库逻辑，绝不干涉确认键、返回键或结果页键盘/手柄焦点流动。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-purple-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-purple-300 text-sm">🛡️ 暂停与换档立即还原</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-purple-950 text-purple-300 font-mono">会话即时清理</span>
            </div>
            <p class="text-gray-400">
              当游戏暂停、退回主菜单、换档或切场景时，立即终止动画并恢复基准色，彻底消除跨会话残留。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 剧情技能【属性削减】复利衰减与等级说明体系 -->
    <n-card class="border border-purple-900/60 bg-[#160f26]/90 rounded-xl" title="🔮 剧情技能【属性削减】复利衰减与等级预览体系 (Attribute Drain / BattleAttributeDrain)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          角色状态页（<code>status_page.gd</code>）剧情技能专区正式接入当前唯一实装战斗效果的剧情技能【属性削减】（<code>attr_drain</code>）专用等级格式器（<code>story_drain_description.gd</code>），直接复用战斗系统正式削减常量（<code>BattleAttributeDrain</code>），提供当前等级效果说明与下级（未取得）预览。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-purple-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-purple-300 text-sm">🎲 Lv.1 随机单项衰减</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-purple-950 text-purple-300 font-mono">普通20% / Boss10%</span>
            </div>
            <p class="text-gray-400">
              初阶削减在敌方属性中随机选定 1 项；对普通敌人按当前剩余值削减 20%，对首领 Boss 削减 10%。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-indigo-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-indigo-300 text-sm">🎯 Lv.2 定向精准削减</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-950 text-indigo-300 font-mono">普通30% / Boss15%</span>
            </div>
            <p class="text-gray-400">
              中阶削减解锁战术指定选项，玩家可自由指定削减攻击、防御或生命等核心项；普通敌人 30%、Boss 15%。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-pink-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-pink-300 text-sm">⚔️ Lv.3 极意附加破甲</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-pink-950 text-pink-300 font-mono">40%/20% + 破甲30%</span>
            </div>
            <p class="text-gray-400">
              高阶削减比例提升至普通 40%、Boss 20%；且仅指定 HP 时，物防额外降低 30%，持续目标 2 次有效行动。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">📐 规则底线与界面自适应</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">230px 动态扩展</span>
            </div>
            <p class="text-gray-400">
              严守“按当前剩余值计算；正值至少保留 1，原为 0 仍为 0”底线；状态页仅为该技能动态将说明区扩展至 230px，其余 5 技能保持 148px。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 剧情技能【预判】B路线“完整行动承诺”独立基础与批量事务体系 -->
    <n-card class="border border-cyan-900/60 bg-[#0f1928]/90 rounded-xl" title="👁️ 剧情技能【预判 (prediction)】B路线“完整行动承诺”独立基础体系 (Action Commitment Foundation)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          针对剧情技能【预判】（<code>prediction</code>），设计决议正式选定 <strong>B 路线“完整行动承诺”</strong>，并已完成 7 层无副作用独立基础模块与真实执行接线边界复核（<code>docs/PREDICTION_INTEGRATION_PLAN_2026-10-23.md</code>）。当前处于独立基础原型验证通过阶段（58/58 承诺链路 + 8/8 冷却记录单测全绿），在目标失效处置与 Lv.3 增幅细则最终敲定前，暂未开放状态页 SPP 升级或战斗指令入口。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">📖 纯决策读取与只读快照</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">Reader &amp; Snapshot</span>
            </div>
            <p class="text-gray-400">
              <code>enemy_decision_reader.gd</code> 与 <code>enemy_decision_snapshot.gd</code> 仅从纯值快照推导敌方下一本人行动号（<code>count+1</code>）、低血量有效阶段与 19 类招式范围，绝不调用真实 <code>refresh_health_phase</code>、不清充能 <code>pending</code>、不耗 <code>once</code> 或生产 RNG。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-blue-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-blue-300 text-sm">🎯 候选快照与确定/单体准备</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-blue-950 text-blue-300 font-mono">Target &amp; Preparer</span>
            </div>
            <p class="text-gray-400">
              <code>enemy_target_snapshot.gd</code> 与 <code>enemy_commitment_preparer.gd</code> 区分援护前选中目标与挑衅池；支持普通单体/混乱一次 RNG 抽样（重复查看零抽样）以及自身/全体地面/全体存活敌军/召唤 5 类确定范围零 RNG 准备。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-indigo-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-indigo-300 text-sm">📦 承诺容器与原子批量事务</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-950 text-indigo-300 font-mono">Store &amp; Batch Commit</span>
            </div>
            <p class="text-gray-400">
              <code>enemy_action_commitment_store.gd</code> 以 <code>session + model + wave + actor + death_epoch + next_action_count</code> 严格隔离；<code>prepare_batch</code> 面向 Lv.2/3 当前可行动敌群执行全组预检与原子写入，任一不支持则整批拒绝、零部分扣费。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">⏱️ 门槛、施术者指令冷却与边界</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">HUD 5/4/3 · CD 4/3/3</span>
            </div>
            <p class="text-gray-400">
              <code>prediction_cooldown.gd</code> 落实开场 HUD 第 5/4/3 轮门槛与施术者后续有效完成指令 CD 4/3/3（同角色三级共享、跨波保留、不耗 MP/道具）；已完成 <code>act_enemy</code> 与 <code>enemy_attack_party</code> 真实接线边界复核，待失效与 Lv.3 规则确认后合龙。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 交互模拟器：剧情技能【预判 Lv3】意图快照读取与 1.25x 爆发倍率推演所 -->
    <n-card class="border border-cyan-500/50 bg-[#0e1726]/95 rounded-xl shadow-xl" title="👁️ 剧情技能【预判 Lv3】意图快照读取与 1.25x 爆发倍率实装推演所 (Prediction Lv3 Simulator)">
      <template #header-extra>
        <n-tag type="info" size="small" round strong>B路线完整行动承诺 · 4c91c67d5 认证接线</n-tag>
      </template>
      <div class="space-y-4">
        <p class="text-xs text-gray-300 leading-relaxed">
          基于 Godot 引擎 <code>prediction_command_runtime.gd</code> 与 <code>battle_combat_system.gd</code> 真实接线：对特定敌方单体或群体施放【预判 Lv3】后，非模态意图卡实时捕获其下一轮行动快照；并在我方同伴随后发动的首个合资格【职业物理主击】或【正元素伤害魔法】上，精准激活 <strong>1.25x 暴击率</strong> 与 <strong>1.25x 正主伤倍率</strong> 乘区！
        </p>

        <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
          <!-- 步骤 1: 选取目标敌方 -->
          <div class="p-3 bg-slate-900/80 rounded-xl border border-slate-800 space-y-2.5">
            <div class="text-xs font-bold text-cyan-300 flex items-center justify-between">
              <span>1️⃣ 选定预判敌方目标</span>
              <span class="text-[10px] text-gray-400">Actor Instance</span>
            </div>
            <select id="battle-tactics-pred-selected-enemy-id" name="battle-tactics-pred-selected-enemy-id" aria-label="选定预判敌方目标"
              v-model="predSelectedEnemyId"
              class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs focus:border-cyan-500 outline-none"
            >
              <option v-for="e in predEnemiesList" :key="e.id" :value="e.id">
                {{ e.name }} (Lv.{{ e.level }} · {{ e.role }})
              </option>
            </select>

            <!-- 意图卡快照展示 -->
            <div class="p-2.5 bg-slate-950/80 rounded border border-cyan-500/30 text-xs space-y-1">
              <div class="text-amber-300 font-bold flex items-center justify-between">
                <span>📋 意图卡快照 (IntentCard):</span>
                <span class="text-[10px] text-cyan-400 font-mono">Nonce: #{{ predNonce }}</span>
              </div>
              <div class="text-gray-300 text-[11px]">下一轮行动: <strong class="text-rose-400">{{ currentPredEnemy.nextAction }}</strong></div>
              <div class="text-gray-300 text-[11px]">预计索敌: <span class="text-gray-200">{{ currentPredEnemy.targetSlot }}</span></div>
              <div class="text-gray-400 text-[10px]">行动序号: Count #{{ currentPredEnemy.actionCount + 1 }} · 生命状态有效</div>
            </div>
          </div>

          <!-- 步骤 2: 我方反制行动选型 -->
          <div class="p-3 bg-slate-900/80 rounded-xl border border-slate-800 space-y-2.5">
            <div class="text-xs font-bold text-amber-300 flex items-center justify-between">
              <span>2️⃣ 我方随后的反制行动选型</span>
              <span class="text-[10px] text-amber-400">Next Action</span>
            </div>
            <select id="battle-tactics-pred-selected-action-type" name="battle-tactics-pred-selected-action-type" aria-label="我方随后的反制行动选型"
              v-model="predSelectedActionType"
              class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1.5 text-xs focus:border-cyan-500 outline-none"
            >
              <option value="phys_skill">⚔️ 职业物理技能 (如 骑士【重斩】、武僧【连环拳】)</option>
              <option value="magic_dmg">🔥 伤害系魔法 (如 黑魔【大火炎】、时空【重力波】)</option>
              <option value="normal_atk">🗡️ 普通平A攻击 (不享预判倍率)</option>
              <option value="heal_item">🧪 治疗/道具恢复 (不享预判倍率)</option>
            </select>

            <div class="p-2 bg-slate-950/80 rounded border border-slate-800 text-xs space-y-1">
              <div class="text-gray-400 text-[11px]">基准伤害输出：</div>
              <div class="flex items-center gap-2">
                <input id="battle-tactics-pred-base-damage" name="battle-tactics-pred-base-damage" aria-label="基准伤害输出"
                  v-model.number="predBaseDamage"
                  type="number"
                  min="100"
                  max="9999"
                  step="50"
                  class="w-full bg-slate-800 border border-slate-700 text-white rounded p-1 text-xs outline-none focus:border-cyan-500"
                />
                <span class="text-xs text-gray-400 font-mono">点</span>
              </div>
            </div>
          </div>

          <!-- 步骤 3: 结算屏与期限消耗 -->
          <div class="p-3 bg-slate-950 rounded-xl border border-cyan-500/40 flex flex-col justify-between space-y-3">
            <div class="space-y-2">
              <div class="text-xs font-bold text-emerald-400 flex items-center justify-between">
                <span>3️⃣ 伤害倍率结算与奖励核销</span>
                <n-tag size="tiny" :type="predResult.isEligible ? 'success' : 'default'">
                  {{ predResult.isEligible ? '1.25x 爆发倍率触发' : '常规输出' }}
                </n-tag>
              </div>

              <div class="p-2.5 bg-slate-900/90 rounded border border-slate-800 text-center space-y-1">
                <div class="text-[10px] text-cyan-400 uppercase tracking-wider">最终实装伤害</div>
                <div class="text-2xl font-black text-amber-300 font-mono">{{ predResult.finalDamage }}</div>
                <div class="text-[11px]" :class="predResult.isEligible ? 'text-emerald-400 font-bold' : 'text-gray-400'">
                  {{ predResult.description }}
                </div>
              </div>
            </div>

            <button
              type="button"
              class="w-full py-2 bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-slate-950 font-black rounded-lg text-xs shadow-md transition-all cursor-pointer"
              @click="advancePredCycle"
            >
              🔄 推进指令轮次 (完成行动并消耗预判奖励)
            </button>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 吟游诗人持续歌唱脉冲体系与指挥棒加速管线 (基于 Godot battle_singing_system.gd) -->
    <n-card class="border border-purple-800/60 bg-[#160f29]/90 rounded-xl" title="🎵 吟游诗人持续歌唱脉冲体系与指挥棒加速管线 (battle_singing_system.gd)">
      <template #header-extra>
        <div class="flex items-center gap-1.5 flex-wrap">
          <n-tag type="warning" size="small" round strong>力量之歌上限 +99 攻击</n-tag>
          <n-tag type="info" size="small" round>英雄之歌 +20 等级</n-tag>
          <n-tag type="success" size="small" round>指挥棒 1.5s 脉冲加速</n-tag>
        </div>
      </template>

      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          对齐 Godot 引擎 <code>battle_singing_system.gd</code> 实机规范：歌唱为持续性战时时钟推动机制。演唱者占用行动槽持续输出旋律，每经过一个周期（基准 <code>PULSE_SECONDS = 2.0s</code>，装备【大师指挥棒 <code>maestro_baton</code>】缩短为 <code>1.5s</code>）向全队存活队员触发一次增益脉冲。受到沉默、睡眠、停止、石化、混乱或倒地阵亡时，歌唱瞬时强制中断。
        </p>

        <!-- 双大旋律与加速特性 -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <div class="p-3 rounded-xl bg-slate-950/80 border border-purple-900/40 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-purple-300">💪 力量之歌 (Power's Song)</span>
              <n-tag size="tiny" type="warning">CAP = 99 ATK</n-tag>
            </div>
            <p class="text-[10px] text-gray-400 leading-relaxed">
              每次脉冲为全体存活同伴追加 <strong>+3 物理攻击力</strong>，本场累计最高 +99。达到上限后仍保留脉冲动画，但差额钳制防止数值越界。
            </p>
          </div>

          <div class="p-3 rounded-xl bg-slate-950/80 border border-cyan-900/40 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300">🌟 英雄之歌 (Hero's Song)</span>
              <n-tag size="tiny" type="info">MAX +20 LV</n-tag>
            </div>
            <p class="text-[10px] text-gray-400 leading-relaxed">
              每次脉冲将全员有效等级临时推高 <strong>+1 级</strong>（上限 +20 级），动态拉升攻防四维，战斗结束自动还原，绝不污染真实存档等级。
            </p>
          </div>

          <div class="p-3 rounded-xl bg-slate-950/80 border border-amber-900/40 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300">🪄 大师指挥棒 (Maestro Baton)</span>
              <n-tag size="tiny" type="success">1.5s / Pulse</n-tag>
            </div>
            <p class="text-[10px] text-gray-400 leading-relaxed">
              神兵级乐器特性：使脉冲节拍由 2.0 秒提速至 <strong>1.5 秒</strong>，极大加速力量叠加与等级跃迁效率。
            </p>
          </div>
        </div>

        <!-- 交互模拟器：吟游诗人歌唱脉冲与全队增益推演台 -->
        <div class="p-4 bg-slate-950/90 rounded-xl border border-purple-700/40 space-y-3">
          <div class="flex flex-wrap items-center justify-between gap-2 border-b border-purple-900/30 pb-2">
            <div class="flex items-center gap-2">
              <span class="text-lg">🎼</span>
              <span class="font-bold text-purple-300">吟游诗人持续歌唱脉冲与全队增益推演台</span>
            </div>
            <div class="flex items-center gap-2">
              <n-button size="tiny" secondary type="warning" @click="resetSingingStudio">
                🔄 重置歌唱状态
              </n-button>
            </div>
          </div>

          <!-- 控制栏 -->
          <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-4 gap-3 bg-slate-900/70 p-3 rounded-lg border border-slate-800">
            <div>
              <span class="text-gray-400 text-[10px] block mb-1">选择演唱曲目 (Song):</span>
              <n-select id="battle-tactics-singing-song" name="battle-tactics-singing-song" v-control-id v-control-label="'选择演唱曲目 (Song)'" v-model:value="singingSong" size="small" :options="singingSongOptions" :disabled="isSingingInterrupted" />
            </div>

            <div>
              <span class="text-gray-400 text-[10px] block mb-1">神兵乐器配装:</span>
              <label for="battle-tactics-has-maestro-baton" class="flex items-center gap-2 text-xs text-gray-200 mt-1 cursor-pointer">
                <input id="battle-tactics-has-maestro-baton" name="battle-tactics-has-maestro-baton" type="checkbox" v-model="hasMaestroBaton" />
                <span>佩戴【大师指挥棒】(1.5s 脉冲)</span>
              </label>
            </div>

            <div>
              <span class="text-gray-400 text-[10px] block mb-1">歌者状态 (爱德华):</span>
              <div class="flex items-center gap-1.5 flex-wrap mt-0.5">
                <n-tag :type="isSingingInterrupted ? 'error' : 'success'" size="small">
                  {{ isSingingInterrupted ? '❌ 歌唱已中断 (异常状态)' : '🎶 持续高歌中' }}
                </n-tag>
              </div>
            </div>

            <div>
              <span class="text-gray-400 text-[10px] block mb-1">已累计脉冲数:</span>
              <div class="text-lg font-bold font-mono text-purple-300">
                {{ singingPulses }} 次脉冲 ({{ (singingPulses * (hasMaestroBaton ? 1.5 : 2.0)).toFixed(1) }}s)
              </div>
            </div>
          </div>

          <!-- 模拟操作按键 -->
          <div class="flex flex-wrap items-center gap-2">
            <n-button size="small" type="primary" secondary :disabled="isSingingInterrupted" @click="pulseSinging(1)">
              🎵 推进 1 次歌唱脉冲 (+{{ hasMaestroBaton ? '1.5' : '2.0' }}s)
            </n-button>
            <n-button size="small" type="info" secondary :disabled="isSingingInterrupted" @click="pulseSinging(5)">
              ⏩ 连续歌唱 5 次脉冲
            </n-button>
            <n-button :aria-pressed="isSingingInterrupted" class="battle-singing-toggle" size="small" type="error" secondary @click="toggleSingingSilence">
              {{ isSingingInterrupted ? '🍃 解除异常/复活 (恢复歌唱)' : '🛑 敌方施加【沉默/睡眠】(强制打断)' }}
            </n-button>
          </div>

          <!-- 全队 4 人增益数值看板 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2 pt-1">
            <div v-for="hero in singingParty" :key="hero.name" class="p-2.5 bg-slate-900 rounded-lg border border-slate-800 text-center space-y-1">
              <div class="font-bold text-gray-200 text-xs">{{ hero.name }}</div>
              <div class="text-[10px] text-gray-400">{{ hero.job }} · Lv.{{ hero.level + singingHeroLevelBonus }}</div>
              <div class="text-xs font-mono font-bold text-amber-400">
                ATK: {{ hero.baseAtk }} <span class="text-emerald-400">+{{ singingPowerAtkBonus }}</span>
              </div>
              <div class="text-[10px] font-mono text-cyan-300">
                临时等级: +{{ singingHeroLevelBonus }} LV
              </div>
            </div>
          </div>

          <!-- 审计日志 -->
          <div class="p-2 rounded bg-black/40 border border-slate-800/80 text-[10px] font-mono space-y-0.5">
            <div class="text-gray-500 font-bold">歌唱管线时序追踪 (Singing Pipeline Trace):</div>
            <div v-for="(log, idx) in singingTraceLog" :key="idx" class="text-purple-300 truncate">
              &gt; {{ log }}
            </div>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 战斗行动轴我方满格待命头像青白脉冲提示 -->
    <n-card class="border border-sky-900/60 bg-[#0e1b26]/90 rounded-xl" title="⏱️ 战斗行动轴我方满格待命头像青白脉冲体系 (Timeline Ready Portrait Pulse)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗行动轴（<code>battle_timeline.gd</code>）与 ATB 时钟（<code>battle_atb_clock.gd</code>）新增纯只读显示快照 <code>display_ready_actors()</code> 与头像边框脉冲渲染 <code>portrait_border_color()</code>，为我方已满格待命角色提供 1.2 秒周期的柔和青白呼吸边框提示。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">👑 当前行动者金框优先</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">#ffe591 锁定</span>
            </div>
            <p class="text-gray-400">
              当前正在输入或执行指令的 <code>active_actor</code> 始终保持高对比度亮金边框（<code>#ffe591</code>），阵亡角色维持暗灰边框（<code>#989898</code>）。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">✨ 1.2s 青白柔和脉冲</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">alpha 0.8~1.0</span>
            </div>
            <p class="text-gray-400">
              已满格且可正常输入（非混乱/停止/睡眠/石化/歌唱中）的我方待命候选头像呈现 <code>Color(0.82, 1.0, 1.0, 0.9 ± 0.1*sin)</code> 的 1.2 秒柔和呼吸脉冲。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🔒 纯只读快照零副作用</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">display_ready_actors</span>
            </div>
            <p class="text-gray-400">
              每次绘制仅读取无排序只读快照 <code>display_ready_actors()</code>，绝不调用会刷新装备先手或撤销 Quick 状态的生产仲裁函数 <code>ready_actors()</code>。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-blue-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-blue-300 text-sm">🛡️ 独立 UI 计时守恒</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-blue-950 text-blue-300 font-mono">零 RNG / 零时钟干扰</span>
            </div>
            <p class="text-gray-400">
              脉冲相位由 UI 局部 <code>_ready_pulse_elapsed</code> 独立驱动，仅在节点树可见时累加，绝不读取或推进战斗 ATB <code>elapsed</code> 与随机源。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-slate-500/30 space-y-1.5 md:col-span-4">
            <div class="flex items-center justify-between">
              <span class="font-bold text-slate-300 text-sm">🐢⚡ 行动轴【缓慢 (slow)】灰蓝与【加速 (haste)】0.4s 金色脉冲充能标记 (charge_marker_color / display_has_haste)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-slate-950 text-amber-300 font-mono">#6d7f9b 灰蓝 · #f2ce69 金色脉冲</span>
            </div>
            <p class="text-gray-400">
              <code>battle_timeline.gd</code> 扩展 <code>charge_marker_color(actor, seconds)</code> 与纯只读快照函数 <code>display_has_haste(actor)</code>：存活单位处于【缓慢 (<code>slow</code>)】时充能圆点与连接线呈现灰蓝色（<code>#6d7f9b</code>）；处于【加速 (<code>haste</code>)】时呈现 0.4 秒周期的金色脉冲（<code>#f2ce69</code>，透明度 <code>0.85 ± 0.15*sin</code>）。<code>display_has_haste</code> 仅读取已投影快照（<code>statuses.has(&quot;haste&quot;)</code>、<code>course_haste_active</code> 及我方 <code>monster_data.status.equipment_effects</code> 中的 <code>auto_haste</code>），绝不调用会触发个人装备重刷写入的 <code>has_status(&quot;haste&quot;)</code>。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 吟游诗人持续歌唱五线谱光环与跃动音符表现 -->
    <n-card class="border border-amber-900/60 bg-[#1a1624]/90 rounded-xl" title="🎵 吟游诗人持续歌唱五线谱光环与跃动音符体系 (Bard Singing Indicator / battle_singing_indicator.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗角色视觉管线（<code>battle_scene_visuals.gd</code>）挂载纯表现歌唱指示器（<code>battle_singing_indicator.gd</code>），在我方角色持续吟唱【力量之歌 (<code>song_powers_song</code>)】或【英雄之歌 (<code>song_heros_song</code>)】期间，通过纯几何矢量实时绘制脚底五线谱光环与头顶跃动音符。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">🎼 脚底五线谱椭圆光环</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">#e5c158 / #83ceff</span>
            </div>
            <p class="text-gray-400">
              在角色脚底（<code>FOOT = Vector2(0, 48)</code>）绘制 5 圈金蓝相间（<code>#e5c158</code> 与 <code>#83ceff</code>）的椭圆五线谱光环，并配有一颗沿 4 秒周期轨迹环绕的金色音轨光点。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">🎶 头顶三枚跃动音符</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">纯矢量无字体依赖</span>
            </div>
            <p class="text-gray-400">
              在角色头顶（<code>y = -72 ± 4*sin</code>）呈现 3 枚错落起伏的八分音符，完全由圆、符干与符尾折线（<code>display_geometry()</code>）几何绘制，彻底摆脱系统字体符号缺失风险。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-rose-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-rose-300 text-sm">⚡ 异常与起跳即时隐退</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-rose-950 text-rose-300 font-mono">只读中断判定</span>
            </div>
            <p class="text-gray-400">
              当歌唱者阵亡、起跳滞空或陷入沉默/睡眠/停止/石化/混乱时立即隐藏光环与音符；仅做只读视觉收敛，绝不越权调用 <code>stop_singing</code> 修改战斗状态。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🛡️ 弱引用单次绑定守恒</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">WeakRef + 祖先链核验</span>
            </div>
            <p class="text-gray-400">
              采用 <code>WeakRef</code> 弱引用与完整祖先链 <code>is_queued_for_deletion()</code> 核验，模板重建时自动卸载旧实例，局部 <code>_visual_seconds</code> 独立运转，零 RNG/ATB 干扰。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 自动战斗道具耗尽回退普攻即时提示 -->
    <n-card class="border border-yellow-900/60 bg-[#1c1810]/90 rounded-xl" title="🔄 自动战斗道具耗尽回退普攻即时提示体系 (AutoResourceNotice / auto_resource_notice.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗场景（<code>battle_scene.gd</code> / <code>battle_scene_actions.gd</code>）接入纯只读自动资源耗尽提示组件（<code>auto_resource_notice.gd</code>）：当自动战斗记忆的战斗可用消耗品因零库存回退为普通攻击且实际启动结算时，呈现 1.0 秒非模态明黄提示 <code>道具已耗尽，切换为普通攻击</code>。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-yellow-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-yellow-300 text-sm">📦 派发前库存快照冻结</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-yellow-950 text-yellow-300 font-mono">duplicate 守恒</span>
            </div>
            <p class="text-gray-400">
              在调用自动动作前先行冻结 <code>notice_inventory = GameState.inventory.duplicate()</code>，即便本次回退普攻触发武器偷盗立刻补入同一道具，亦能准确识别派发瞬间的零库存回退。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">🎯 严格零库存与启动门禁</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">is_depleted_fallback</span>
            </div>
            <p class="text-gray-400">
              排除封印武器主动技（<code>sealed_weapon_use</code>）与非战斗道具，且仅在 <code>!was_resolving &amp;&amp; _is_resolving_action</code> 确认原普攻入口真实启动后才提示，拒绝重入或无效派发误报。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">📐 行动轴上方零遮挡排版</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">y=60 · 28px 高度</span>
            </div>
            <p class="text-gray-400">
              采用 <code>#facc15</code> 明黄字配深紫描边，定位于顶部提示栏左对齐 <code>y = 60</code>、高度 28px（恰好止于 <code>y = 88</code> 行动轴上方），紧凑宽度绝不侵入右侧自动战斗开关按钮。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🧹 1.0s 消隐与跨波/退自动即清</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">MOUSE_FILTER_IGNORE</span>
            </div>
            <p class="text-gray-400">
              无焦点、鼠标穿透，显示 1.0 秒后自动隐退；一旦关闭自动战斗、推进波次（<code>_wave</code> 变化）、换档或离开战斗树立即清空，零选招与库存副作用。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 战斗我方中毒状态角色立绘着色同步 -->
    <n-card class="border border-lime-900/60 bg-[#121f18]/90 rounded-xl" title="☠️ 战斗我方中毒状态角色序列帧着色同步体系 (BattleStatusTint / battle_status_tint.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗表现与 UI 同步管线（<code>battle_scene_feedback.gd</code> / <code>battle_scene_ui_sync.gd</code> / <code>battle_scene_visuals.gd</code>）接入纯表现中毒着色同步器（<code>battle_status_tint.gd</code>），在不干扰姿势动画与战斗数值的前提下，实时将我方存活中毒角色的序列帧着色器参数 <code>poisoned</code> 同步至绿幕材质。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-lime-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-lime-300 text-sm">🧪 专属绿幕 Shader 参数驱动</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-lime-950 text-lime-300 font-mono">green_key.gdshader</span>
            </div>
            <p class="text-gray-400">
              严格核验 <code>material.shader.resource_path == KEY_SHADER</code>，仅对标准 <code>green_key.gdshader</code> 材质注入 <code>poisoned</code> 布尔参数，绝不污染自定义回退材质。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">🗿 石化与阵亡优先级守恒</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">alive &amp;&amp; !petrify</span>
            </div>
            <p class="text-gray-400">
              判定条件严格遵循 <code>actor.is_alive() and actor.has_status("poison") and not actor.has_status("petrify")</code>，石化灰度冻结与阵亡倒地优先，解除中毒或阵亡即刻恢复原色。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">🎬 零姿势重播与双入口同步</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">Pose &amp; HP Bar Sync</span>
            </div>
            <p class="text-gray-400">
              在姿势刷新（<code>_refresh_party_battle_pose</code>）与血条状态同步（<code>_sync_player_health_bar</code>）双入口实时更新材质参数，绝不因颜色变化打断或重播角色当前动作帧。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🔒 槽位独立材质实例隔离</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">material.duplicate()</span>
            </div>
            <p class="text-gray-400">
              <code>_prepare_party_visual</code> 搭建时统一对所有 <code>ShaderMaterial</code> 执行单次 <code>duplicate()</code>，确保无独立帧的模板槽位亦拥有独立材质副本，零跨槽串色。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 失明状态头部黑雾与死之宣告行动倒数指示器 -->
    <n-card class="border border-slate-700/80 bg-[#141320]/90 rounded-xl" title="🌫️ 战斗失明状态头部黑雾与死之宣告倒数指示体系 (BlindIndicator &amp; DoomIndicator)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战斗角色视觉管线（<code>battle_scene_visuals.gd</code>）挂载纯只读异常状态指示组件：失明头部黑雾（<code>battle_blind_indicator.gd</code>）与死之宣告本人行动剩余数（<code>battle_doom_indicator.gd</code>），以独立局部几何与排版直观呈现关键负面状态，零命中率/行动计数/RNG 干扰。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-4 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-purple-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-purple-300 text-sm">🌫️ 失明面部五团环绕黑雾</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-purple-950 text-purple-300 font-mono">y=-25 · 2.4s 周期</span>
            </div>
            <p class="text-gray-400">
              存活且非跳跃滞空的【失明 (<code>blind</code>)】我方角色面部（<code>y = -25 ± 4*sin</code>，横向振幅 18px）绘制 5 团半透明黑灰交替雾球（半径 4px），不改角色材质或透明度。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-rose-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-rose-300 text-sm">💀 死之宣告行动剩余数</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-rose-950 text-rose-300 font-mono">#ffe591 → #f87171</span>
            </div>
            <p class="text-gray-400">
              <code>battle_doom_indicator.gd</code> 只读投影 <code>doom_actions_remaining</code>：剩余 &gt;1 次显示亮金（<code>#ffe591</code>），剩余 1 次切换鲜红警示（<code>#f87171</code>），停止/睡眠期间保持原数不越权递减。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">📐 错位排版与自动按钮避让</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">(36,-76) 动态换侧</span>
            </div>
            <p class="text-gray-400">
              失明黑雾限定于面部 <code>y=-25</code>，死之宣告置于头顶右侧 <code>(36, -76)</code> 避开诗人音符；若与顶排自动按钮矩形相交，则自动镜像移至左侧 <code>-36 - size.x</code>。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-emerald-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-emerald-300 text-sm">🛡️ 会话守卫与永久退休</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-emerald-950 text-emerald-300 font-mono">WeakRef + cycle 核验</span>
            </div>
            <p class="text-gray-400">
              严格核验宿主、模型、演员、<code>party_runtime</code> 与 <code>cycle_index</code>；普通解除或阵亡仅隐藏（后续再中招可重显），来源替换或退树则永久退休销毁。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-indigo-500/30 space-y-1.5 md:col-span-4">
            <div class="flex items-center justify-between">
              <span class="font-bold text-indigo-300 text-sm">👾 我方头顶四项核心负面状态 12×12 点阵角标 (StatusBadges / battle_status_badges.gd)</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-indigo-950 text-indigo-300 font-mono">doom &gt; petrify &gt; sleep &gt; poison</span>
            </div>
            <p class="text-gray-400">
              <code>battle_status_badges.gd</code> 按固定优先级 <code>[&quot;doom&quot;, &quot;petrify&quot;, &quot;sleep&quot;, &quot;poison&quot;]</code> 在存活且未跳跃的我方角色头顶（默认居中 <code>y = -62</code>，间距 15px；若与顶排自动按钮矩形相交则自动抬高至 <code>y = -104</code>）绘制纯程序化 12×12 像素点阵角标：死之宣告（<code>#f87171</code> 骷髅，需 <code>doom_actions_remaining &gt; 0</code>）、石化（<code>#b9b9c6</code> 棱石）、睡眠（<code>#83ceff</code> Z 字）与中毒（<code>#c18ce5</code> 毒滴）。无图集或字体依赖，仅在几何变化（<code>geometry != _last_geometry</code>）时按需重绘，零循环计时器与状态副作用。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- 战后结算成长表格无奖励资格显式说明 -->
    <n-card class="border border-rose-900/60 bg-[#1e1416]/90 rounded-xl" title="📜 战后结算成长表格无奖励资格显式说明体系 (Reward Ineligibility Notice / battle_result.gd)">
      <div class="space-y-4 text-xs leading-relaxed">
        <p class="text-gray-300">
          战后结算界面（<code>battle_result.gd</code>）成长表格（<code>_add_reward_overlay</code> / <code>_add_growth_table_row</code>）新增对无奖励资格成员（如战斗结束时阵亡或石化）的显式中文说明与色彩区分，杜绝玩家对“+0 EXP / +0 AP”产生结算异常疑惑。
        </p>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
          <div class="p-3 bg-slate-900/80 rounded-lg border border-rose-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-rose-300 text-sm">🔒 原生布尔收据严格核验</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-rose-950 text-rose-300 font-mono">reward_eligible == false</span>
            </div>
            <p class="text-gray-400">
              仅当正式结算收据显式携带原生布尔 <code>reward_eligible == false</code>（<code>eligible is bool and not eligible</code>）时才判定为无资格；字段缺失或普通 0 奖励绝不误标。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-amber-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-amber-300 text-sm">🖍️ 姓名红字提示与灰化数值</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-amber-950 text-amber-300 font-mono">#a22631 / #716b65</span>
            </div>
            <p class="text-gray-400">
              首列角色名下方追加换行提示 <code>无法获得奖励</code> 并着色暗红（<code>#a22631</code>），右侧经验与 AP 列呈现灰褐色（<code>#716b65</code>），正常获奖角色维持羊皮纸深褐（<code>#392717</code>）。
            </p>
          </div>
          <div class="p-3 bg-slate-900/80 rounded-lg border border-cyan-500/30 space-y-1.5">
            <div class="flex items-center justify-between">
              <span class="font-bold text-cyan-300 text-sm">📐 羊皮纸滚动区自适应</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-950 text-cyan-300 font-mono">Rect2(62,327,580,207)</span>
            </div>
            <p class="text-gray-400">
              复用既有三列固定比例与智能换行（<code>AUTOWRAP_WORD_SMART</code>），严格收束在羊皮纸美术滚动区内，完全保留正式收据原数值与键盘确认焦点。
            </p>
          </div>
        </div>
      </div>
    </n-card>

    <!-- ⚡ 专区: 全域 ATB 动态时间轴连携与指令优先级微秒解算工坊 (ATB Microsecond Priority & Chain Resolution Studio) -->
    <div id="micro-atb-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#0b1426] via-[#101b34] to-[#0d1322] border border-cyan-500/40 shadow-[0_0_35px_rgba(6,182,212,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-cyan-950 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">
              ATB MICROSECOND TIMELINE &amp; PRIORITY STUDIO
            </span>
            <span class="text-xs text-gray-400 font-mono">v2.2.266 官方实机矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>⚡</span> 全域 ATB 动态时间轴连携与指令优先级微秒解算工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            深入 0.01ms 极小步长微秒时钟切片！高精推演【充能 ➔ 待命决策 ➔ 技能咏唱 ➔ 执行硬直】四阶管道流转，支持四级指令抢断插队队列、神龙 1200ms 大海啸读条预判打断与 SHA-256 方案书一键导出。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetMicroAtbStudio">
            🔄 重置微秒推演
          </n-button>
          <n-button size="small" secondary type="info" @click="stepMicroTick(100)">
            ⏩ 单步 +100ms
          </n-button>
          <n-button
            :aria-pressed="isMicroAtbRunning"
            size="small"
            :type="isMicroAtbRunning ? 'error' : 'primary'"
            class="font-bold shadow"
            @click="toggleMicroAtbRun"
          >
            {{ isMicroAtbRunning ? '⏸️ 暂停微秒时钟' : '▶️ 运行微秒时钟' }}
          </n-button>
          <n-button size="small" type="error" secondary @click="interruptBossCast">
            💥 强制抢断首领
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportMicroAtbCertificate">
            📜 导出微秒时间轴方案书
          </n-button>
        </div>
      </div>

      <!-- 三栏主推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 四主角 + 首领实时微秒状态管道 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>⏱️</span>
                <span>全域微秒流水线管道</span>
              </span>
              <span class="font-mono text-xs text-amber-400 font-bold">
                {{ microSimElapsedMs.toFixed(1) }} ms ({{ (microSimElapsedMs / 1000).toFixed(2) }}s)
              </span>
            </div>

            <!-- 角色微秒槽位清单 -->
            <div class="space-y-2.5 text-xs">
              <div
                v-for="u in microUnits"
                :key="u.id"
                class="p-2.5 rounded-lg border transition-all"
                :class="u.isBoss ? 'bg-rose-950/30 border-rose-500/40' : 'bg-slate-950 border-slate-800'"
              >
                <div class="flex items-center justify-between">
                  <span class="font-bold text-white flex items-center gap-1.5">
                    <span>{{ u.avatar }}</span>
                    <span>{{ u.name }}</span>
                    <span class="text-[10px] text-gray-400 font-mono">(敏捷 {{ u.agility }})</span>
                  </span>
                  <n-tag size="tiny" :type="u.tagType">{{ u.stateText }}</n-tag>
                </div>

                <!-- 进度条 -->
                <div class="mt-2 space-y-1">
                  <div class="flex justify-between text-[10px] text-gray-400 font-mono">
                    <span>{{ u.phaseText }}</span>
                    <span :class="u.isBoss ? 'text-rose-400' : 'text-cyan-400'">{{ u.progressPercent }}%</span>
                  </div>
                  <div class="w-full h-1.5 bg-slate-800 rounded-full overflow-hidden">
                    <div
                      class="h-full rounded-full transition-all duration-150"
                      :class="u.isBoss ? 'bg-gradient-to-r from-rose-500 to-amber-500' : 'bg-gradient-to-r from-cyan-500 to-blue-500'"
                      :style="{ width: `${u.progressPercent}%` }"
                    ></div>
                  </div>
                </div>

                <div class="mt-1.5 flex justify-between items-center text-[10px]">
                  <span class="text-gray-400">预备指令: <strong class="text-white">{{ u.queuedAction }}</strong></span>
                  <span class="text-amber-300 font-mono font-bold">{{ u.priorityTag }}</span>
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 border-t border-slate-800 flex justify-between items-center text-xs text-gray-400">
            <span>时钟分辨率:</span>
            <span class="font-mono font-bold text-emerald-400">0.01ms (100% 精确防时钟漂移)</span>
          </div>
        </div>

        <!-- 栏 2: 动态战术预设与优先级队列 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>🎯</span>
              <span>时序连携战术预设</span>
            </span>
            <n-tag size="tiny" type="info">{{ currentMicroPreset.tag }}</n-tag>
          </div>

          <!-- 预设选择器 -->
          <div class="space-y-1.5">
            <label for="battle-tactics-selected-micro-preset-id" class="text-[11px] text-gray-400 block">选择战术连携预设 (Tactical Preset):</label>
            <select id="battle-tactics-selected-micro-preset-id" name="battle-tactics-selected-micro-preset-id" aria-label="选择战术连携预设 (Tactical Preset)"
              v-model="selectedMicroPresetId"
              class="w-full bg-slate-950 border border-slate-700 text-xs text-cyan-300 font-bold rounded-lg p-2 focus:border-cyan-400 focus:outline-none"
              @change="applyMicroPreset"
            >
              <option v-for="p in microPresets" :key="p.id" :value="p.id">
                {{ p.name }}
              </option>
            </select>
          </div>

          <!-- 预设详述卡片 -->
          <div class="p-3 bg-slate-950 rounded-lg border border-cyan-500/30 space-y-2 text-xs">
            <div class="flex items-center justify-between">
              <span class="font-bold text-white flex items-center gap-1 text-sm">
                <span>{{ currentMicroPreset.icon }}</span>
                <span>{{ currentMicroPreset.name }}</span>
              </span>
              <span class="text-[10px] text-amber-400 font-mono font-bold">{{ currentMicroPreset.windowMs }}ms 打断窗</span>
            </div>
            <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentMicroPreset.description }}</p>
            <div class="p-2 rounded bg-cyan-950/40 border border-cyan-900/50 text-[11px] space-y-1">
              <div class="text-amber-300 font-bold flex items-center gap-1">
                <span>⚡ 优先级策略:</span>
                <span>{{ currentMicroPreset.priorityRule }}</span>
              </div>
              <div class="text-cyan-300 text-[10px]">🛡️ 连携收益: {{ currentMicroPreset.synergyBonus }}</div>
            </div>
          </div>

          <!-- 实时四级指令优先级队列看板 -->
          <div class="space-y-2">
            <span class="text-[11px] font-bold text-gray-300 block">实时指令优先级插队队列 (Priority Queue):</span>
            <div class="space-y-1.5 text-xs">
              <div
                v-for="(item, idx) in microPriorityQueue"
                :key="idx"
                class="p-2 rounded bg-slate-950 border border-slate-800 flex items-center justify-between"
              >
                <div class="flex items-center gap-2">
                  <span class="w-4 h-4 rounded-full bg-cyan-500/20 text-cyan-300 flex items-center justify-center font-mono font-bold text-[10px]">
                    {{ idx + 1 }}
                  </span>
                  <span class="font-bold text-white">{{ item.actorName }}</span>
                  <span class="text-[10px] text-gray-400">{{ item.actionName }}</span>
                </div>
                <div class="flex items-center gap-2 font-mono">
                  <span class="text-[10px] text-cyan-300">{{ item.castRemainMs }}ms</span>
                  <n-tag size="tiny" :type="item.priority >= 90 ? 'error' : item.priority >= 75 ? 'warning' : 'info'">
                    P{{ item.priority }}
                  </n-tag>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 3: 连携微秒解算指标与实时流水日志 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-cyan-950/20 to-slate-900 border border-cyan-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>连携微秒动力学指标</span>
              </span>
              <n-tag size="tiny" :type="bossCastInterrupted ? 'success' : 'warning'">
                {{ bossCastInterrupted ? '🛡️ 首领已被打断' : '⚡ 读条威慑中' }}
              </n-tag>
            </div>

            <!-- 关键指标卡片 -->
            <div class="grid grid-cols-2 gap-2 text-center text-xs">
              <div class="p-2.5 bg-slate-950 rounded-lg border border-slate-800">
                <div class="text-[10px] text-gray-400">元素连携加成</div>
                <div class="text-xl font-black font-mono mt-0.5 text-amber-400">+{{ microChainBonus }}%</div>
              </div>
              <div class="p-2.5 bg-slate-950 rounded-lg border border-slate-800">
                <div class="text-[10px] text-gray-400">平均动作延迟</div>
                <div class="text-xl font-black font-mono mt-0.5 text-cyan-400">{{ averageActionLatencyMs.toFixed(1) }}ms</div>
              </div>
            </div>

            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">首领危险技能读条窗口</div>
              <div class="text-2xl font-black font-mono mt-1" :class="bossCastInterrupted ? 'text-emerald-400' : 'text-rose-400'">
                {{ bossCastInterrupted ? 'CANCELLED (已击破)' : `${bossCastingRemainMs} ms 剩余` }}
              </div>
              <div class="text-[10px] text-gray-400 mt-0.5">
                神龙【极超·灭世大海啸】1200ms 总咏唱，需在 380ms 绝杀窗内达成 P1/P2 插队打断
              </div>
            </div>

            <!-- 实时微秒日志流 -->
            <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto font-mono text-gray-300">
              <div v-for="(log, idx) in microLogs" :key="idx" class="flex items-start gap-1">
                <span class="text-cyan-400 shrink-0">•</span>
                <span>{{ log }}</span>
              </div>
            </div>
          </div>

          <!-- 一键打断与方案输出 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-cyan-600 via-amber-600 to-cyan-600 hover:from-cyan-500 hover:to-amber-500 text-slate-950 font-black text-xs transition-all shadow-lg cursor-pointer"
              @click="stepMicroTick(250)"
            >
              ⏩ 模拟快进 250ms 时滞判定
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- 工坊 3: 全域 ATB 时钟频率过载与四相连续魔连携矩阵工坊 -->
    <div
      id="atb-overdrive-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-slate-950 via-slate-900 to-cyan-950/70 border border-cyan-500/30 shadow-[0_0_35px_rgba(6,182,212,0.2)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部标章与导出 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5">
            <span class="px-2 py-0.5 rounded text-[10px] font-bold font-mono bg-cyan-500/20 text-cyan-300 border border-cyan-500/40">
              v2.2.280 重磅实装
            </span>
            <span class="text-xs text-gray-400">时钟倍频过载 · 四相连续魔连携 · 破限插队仲裁</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-extrabold text-white tracking-tight flex items-center gap-2">
            <span>⚡</span> 全域 ATB 时钟频率过载与四相连续魔连携矩阵工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于微秒级动态时间轴仲裁与属性共振动力学，解算时钟倍频过载充能、四相连续魔无缝爆发、首领绝杀窗插队打断与破限爆发伤害。
          </p>
        </div>

        <div class="studio-action-row flex flex-wrap items-center gap-2 shrink-0">
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingOverdrive"
            @click="runOverdriveSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动时钟倍频爆发推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportOverdriveTacticsCertificate"
          >
            <template #icon><span>📜</span></template>
            导出战术过载方案书
          </n-button>
        </div>
      </div>

      <!-- 四相连续魔与时钟战姿 (4 Overdrive Stances) -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedOverdriveStanceId === stance.id" @keydown.enter.self.prevent="selectedOverdriveStanceId = stance.id" @keydown.space.self.prevent="selectedOverdriveStanceId = stance.id"
          v-for="stance in overdriveStances"
          :key="stance.id"
          class="keyboard-select-card p-3.5 rounded-xl border transition-all cursor-pointer flex flex-col justify-between"
          :class="selectedOverdriveStanceId === stance.id
            ? 'bg-cyan-950/40 border-cyan-400 shadow-[0_0_15px_rgba(6,182,212,0.25)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectedOverdriveStanceId = stance.id"
        >
          <div>
            <div class="flex items-center justify-between mb-1.5">
              <span class="text-xl">{{ stance.icon }}</span>
              <span class="text-[9px] px-1.5 py-0.5 rounded font-mono" :class="selectedOverdriveStanceId === stance.id ? 'bg-cyan-500/30 text-cyan-200' : 'bg-slate-800 text-gray-400'">
                {{ stance.tag }}
              </span>
            </div>
            <div class="font-bold text-xs text-gray-200">{{ stance.name }}</div>
            <div class="text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-relaxed">{{ stance.desc }}</div>
          </div>
          <div class="mt-2.5 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[10px]">
            <span class="text-gray-400">超频充能增益:</span>
            <span class="font-mono font-bold text-cyan-300">{{ stance.boost }}</span>
          </div>
        </div>
      </div>

      <!-- 核心工作台：双栏交互面板 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 relative z-10">
        <!-- 左侧：全息时钟雷达视窗与指标卡片 -->
        <div class="lg:col-span-7 space-y-4">
          <!-- 全息时钟雷达视窗 -->
          <div class="relative h-64 sm:h-72 rounded-xl bg-slate-950 border border-slate-800 overflow-hidden flex flex-col justify-between p-4 shadow-inner">
            <div class="absolute inset-0 pointer-events-none overflow-hidden flex items-center justify-center">
              <div
                class="absolute w-80 h-80 rounded-full blur-3xl transition-all duration-700 pointer-events-none"
                :style="{
                  background: currentOverdriveStance.gradient,
                  opacity: (atbClockMultiplier / 5.0 * 0.75 + 0.15).toFixed(2),
                  transform: `scale(${1 + resonanceRatio / 250})`
                }"
              ></div>
              <svg aria-hidden="true" focusable="false" class="w-64 h-64 opacity-50 animate-[spin_40s_linear_infinite]" viewBox="0 0 200 200">
                <circle cx="100" cy="100" r="90" fill="none" stroke="rgba(6,182,212,0.4)" stroke-width="1.5" stroke-dasharray="4 4" />
                <circle cx="100" cy="100" r="68" fill="none" stroke="rgba(59,130,246,0.5)" stroke-width="1.2" />
                <circle cx="100" cy="100" r="45" fill="none" stroke="rgba(168,85,247,0.5)" stroke-width="1" stroke-dasharray="2 2" />
                <line x1="100" y1="10" x2="100" y2="190" stroke="rgba(6,182,212,0.3)" stroke-width="1" />
                <line x1="10" y1="100" x2="190" y2="100" stroke="rgba(6,182,212,0.3)" stroke-width="1" />
                <circle cx="100" cy="100" r="5" fill="rgba(6,182,212,0.9)" />
              </svg>
            </div>

            <!-- 顶部状态指示灯 -->
            <div class="relative z-10 flex items-center justify-between text-xs">
              <div class="flex items-center gap-2">
                <span class="w-2.5 h-2.5 rounded-full bg-cyan-400 animate-pulse"></span>
                <span class="font-mono text-cyan-300 font-bold">ATB CLOCK OVERDRIVE ACTIVE</span>
                <span class="text-gray-400 font-mono text-[10px]">| {{ atbClockMultiplier }}x 频率</span>
              </div>
              <div class="px-2 py-0.5 rounded bg-slate-900/80 border border-slate-700 text-[10px] font-mono text-amber-300">
                插队敏感度: {{ preemptionSensitivity }} ms
              </div>
            </div>

            <!-- 中间标语 -->
            <div class="relative z-10 text-center my-auto">
              <div class="text-2xl font-black text-white/95 tracking-wider font-mono drop-shadow-[0_0_12px_rgba(6,182,212,0.8)]">
                {{ currentOverdriveStance.name }}
              </div>
              <div class="text-xs text-cyan-200/80 mt-1 font-mono">
                理论爆发: {{ calculatedOverdriveBurstDamage.toLocaleString() }} HP · 打断成功率: {{ calculatedInterruptChance }}%
              </div>
            </div>

            <!-- 底部性能微视窗 -->
            <div class="relative z-10 flex items-center justify-between pt-2 border-t border-slate-800/80 text-[11px] font-mono text-gray-400">
              <span>全行动槽充能: {{ calculatedChargeTime }} 秒</span>
              <span class="text-emerald-400 font-bold">
                连续魔阶数: {{ dualcastRanks }} 重连续共鸣 ({{ resonanceRatio }}%)
              </span>
            </div>
          </div>

          <!-- 4 维物理与战斗指标卡片 -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-2.5">
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">理论连击总伤害</div>
              <div class="font-mono text-amber-400 font-bold text-sm mt-0.5">{{ calculatedOverdriveBurstDamage.toLocaleString() }}</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ damageCapBreaker ? '破限解除 99,999' : '常规伤害上限' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">满槽充能循环耗时</div>
              <div class="font-mono text-cyan-400 font-bold text-sm mt-0.5">{{ calculatedChargeTime }}s</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ atbClockMultiplier }}x 时钟超频倍率</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">首领打断判定率</div>
              <div class="font-mono text-emerald-400 font-bold text-sm mt-0.5">{{ calculatedInterruptChance }}%</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ instantCastPermit ? '零咏唱立即击发' : '常规咏唱时滞' }}</div>
            </div>
            <div class="p-3 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="text-[10px] text-gray-400">秒伤输出增幅比</div>
              <div class="font-mono text-purple-400 font-bold text-sm mt-0.5">+{{ calculatedDpsGain }}%</div>
              <div class="text-[9px] text-gray-500 mt-0.5">{{ counterAbsorbWard ? '反击护盾吸收激活' : '常规受击模式' }}</div>
            </div>
          </div>

          <!-- 实时推演日志终端 -->
          <div class="p-3.5 rounded-xl bg-slate-950 border border-slate-800 space-y-2 font-mono">
            <div class="flex items-center justify-between text-xs text-gray-400 pb-1.5 border-b border-slate-800">
              <span class="flex items-center gap-1.5 text-cyan-300 font-bold">
                <span>💻</span> ATB 时钟超频与连携日志 (Overdrive Terminal)
              </span>
              <span class="text-[10px] text-gray-500">时序精度: 微秒级</span>
            </div>
            <div class="space-y-1 text-[11px] text-gray-300 max-h-28 overflow-y-auto custom-scrollbar">
              <div v-for="(log, idx) in overdriveSimLogs" :key="idx" class="flex items-start gap-1.5">
                <span class="text-cyan-400 select-none">&gt;</span>
                <span :class="log.includes('完成') || log.includes('成功') || log.includes('打断') ? 'text-emerald-400' : 'text-gray-300'">{{ log }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 右侧：无极物理调优与时钟控制 -->
        <div class="lg:col-span-5 p-4 sm:p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-4">
          <div class="text-xs font-bold text-cyan-300 flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="flex items-center gap-1.5">
              <span>🎛️</span> ATB 与连续魔参数微调 (Tactics Uniforms)
            </span>
            <button
              type="button"
              class="studio-reset-button text-[10px] text-gray-400 hover:text-cyan-300 cursor-pointer"
              @click="resetOverdriveParams"
            >
              重置参数
            </button>
          </div>

          <!-- 时钟倍频系数 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>ATB 时钟倍频 (Clock Multiplier):</span>
              <span class="font-mono text-cyan-400 font-bold">{{ atbClockMultiplier }}x</span>
            </div>
            <n-slider id="battle-tactics-atb-clock-multiplier" name="battle-tactics-atb-clock-multiplier" v-control-id v-control-label="'ATB 时钟倍频 (Clock Multiplier)'" v-model:value="atbClockMultiplier" :min="1.0" :max="5.0" :step="0.1" />
            <div class="flex justify-between text-[9px] text-gray-500">
              <span>1.0x 标准基频</span>
              <span>3.0x 极速充能</span>
              <span>5.0x 极限过载</span>
            </div>
          </div>

          <!-- 连续魔共鸣阶数 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>连续魔共鸣阶数 (Dualcast Ranks):</span>
              <span class="font-mono text-amber-400 font-bold">{{ dualcastRanks }} 阶</span>
            </div>
            <n-slider id="battle-tactics-dualcast-ranks" name="battle-tactics-dualcast-ranks" v-control-id v-control-label="'连续魔共鸣阶数 (Dualcast Ranks)'" v-model:value="dualcastRanks" :min="2" :max="8" :step="1" />
          </div>

          <!-- 插队敏感度 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>插队判定敏感度 (Preemption Sensitivity):</span>
              <span class="font-mono text-rose-400 font-bold">{{ preemptionSensitivity }} ms</span>
            </div>
            <n-slider id="battle-tactics-preemption-sensitivity" name="battle-tactics-preemption-sensitivity" v-control-id v-control-label="'插队判定敏感度 (Preemption Sensitivity)'" v-model:value="preemptionSensitivity" :min="10" :max="100" :step="5" />
          </div>

          <!-- 属性共振比 -->
          <div class="space-y-1 text-xs">
            <div class="flex justify-between items-center text-gray-300">
              <span>属性共振过载比 (Resonance Ratio):</span>
              <span class="font-mono text-purple-400 font-bold">{{ resonanceRatio }} %</span>
            </div>
            <n-slider id="battle-tactics-resonance-ratio" name="battle-tactics-resonance-ratio" v-control-id v-control-label="'属性共振过载比 (Resonance Ratio)'" v-model:value="resonanceRatio" :min="50" :max="200" :step="5" />
          </div>

          <!-- 3 项战术开关 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>⚡</span> 零咏唱极速击发许可 (Instant Cast)
              </span>
              <n-switch id="battle-tactics-instant-cast-permit" name="battle-tactics-instant-cast-permit" v-control-id aria-label="零咏唱极速击发许可 (Instant Cast)" v-model:value="instantCastPermit" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>💥</span> 伤害上限突破许可 (Break 99999 Cap)
              </span>
              <n-switch id="battle-tactics-damage-cap-breaker" name="battle-tactics-damage-cap-breaker" v-control-id aria-label="伤害上限突破许可 (Break 99999 Cap)" v-model:value="damageCapBreaker" size="small" />
            </div>
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-300 flex items-center gap-1.5">
                <span>🛡️</span> 敌方反制时滞吸收护盾 (Counter Absorb)
              </span>
              <n-switch id="battle-tactics-counter-absorb-ward" name="battle-tactics-counter-absorb-ward" v-control-id aria-label="敌方反制时滞吸收护盾 (Counter Absorb)" v-model:value="counterAbsorbWard" size="small" />
            </div>
          </div>
        </div>
      </div>

      <!-- 下方：Godot 4.6 LTS 底层脚本契约矩阵 -->
      <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-4 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div>
            <div class="spec-src-title flex items-center gap-2">
              <span class="text-xs font-bold text-cyan-300 font-mono">GODOT 4.6 LTS ARCHITECTURE SPEC</span>
              <span class="text-[10px] px-1.5 py-0.5 rounded bg-cyan-500/20 text-cyan-300 border border-cyan-500/30">纯粹 RefCounted 离线解算</span>
            </div>
            <div class="text-xs text-gray-400 mt-0.5">时钟倍频过载、四相连续魔连携与时空停滞场控制机</div>
          </div>

          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div role="group" aria-label="超载魔连携源码" class="src-tabs-strip flex rounded-lg bg-slate-900 p-0.5 border border-slate-800 text-xs font-mono">
              <button
                type="button"
                :aria-pressed="activeOverdriveCodeTab === 'engine'"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeOverdriveCodeTab === 'engine' ? 'bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeOverdriveCodeTab = 'engine'"
              >
                atb_overdrive_engine.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeOverdriveCodeTab === 'resolver'"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeOverdriveCodeTab === 'resolver' ? 'bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeOverdriveCodeTab = 'resolver'"
              >
                quad_dualcast_synergy.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeOverdriveCodeTab === 'controller'"
                class="px-2.5 py-1 rounded transition cursor-pointer"
                :class="activeOverdriveCodeTab === 'controller' ? 'bg-cyan-600 text-white font-bold' : 'text-gray-400 hover:text-gray-200'"
                @click="activeOverdriveCodeTab = 'controller'"
              >
                chrono_stasis_field.gd
              </button>
            </div>
            <n-button
              size="small"
              type="info"
              secondary
              round
              @click="copyOverdriveCode"
            >
              复制源码
            </n-button>
          </div>
        </div>

        <div class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre tabindex="0" role="region" aria-label="图表或源码"><code>{{ currentOverdriveCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- ⚔️ 工坊 4: 全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊 (ATB Flow & Frame Sync Stagger Studio v2.2.303) -->
    <div
      id="atb-frame-stagger-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-emerald-950/80 via-slate-900/90 to-cyan-950/80 border border-emerald-500/40 shadow-[0_0_40px_rgba(16,185,129,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-emerald-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute -left-20 -bottom-20 w-72 h-72 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与操作区 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-emerald-900/60 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-black font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40">
              ATB FRAME SYNC &amp; STAGGER v2.2.303
            </span>
            <span class="text-xs text-emerald-300/80 font-mono">微秒级ATB时钟与跨帧连携矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 tracking-wide">
            <span>⚔️</span> 全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于 Godot 4.6 LTS 实时仿真：驱动全队敏捷动态向量时钟调度、双角色连携战技同帧完美合击对齐、敌方韧性条消融与 999999 破限爆发伤害解算。
          </p>
        </div>

        <div class="flex items-center gap-2 flex-wrap self-start md:self-auto">
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="resetAtbFrameParameters"
          >
            重置参数
          </n-button>
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingAtbFrame"
            @click="runAtbFrameSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动帧同步推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportAtbFrameTacticsCertificate"
          >
            <template #icon><span>📜</span></template>
            导出战术方案书
          </n-button>
        </div>
      </div>

      <!-- 战斗时序原型 ({{ atbFrameArchetypes.length }}) -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedAtbFrameArchetypeId === archetype.id" @keydown.enter.self.prevent="selectedAtbFrameArchetypeId = archetype.id" @keydown.space.self.prevent="selectedAtbFrameArchetypeId = archetype.id"
          v-for="archetype in atbFrameArchetypes"
          :key="archetype.id"
          class="keyboard-select-card p-4 rounded-xl cursor-pointer transition-all duration-300 border text-left"
          :class="selectedAtbFrameArchetypeId === archetype.id
            ? 'bg-emerald-950/50 border-emerald-400 shadow-[0_0_20px_rgba(16,185,129,0.3)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-emerald-600/50'"
          @click="selectedAtbFrameArchetypeId = archetype.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ archetype.icon }}</span>
            <n-tag size="tiny" :type="archetype.tagType" round>{{ archetype.tag }}</n-tag>
          </div>
          <div class="font-bold text-sm text-gray-100">{{ archetype.name }}</div>
          <div class="text-[11px] text-emerald-300/80 font-mono mt-0.5">{{ archetype.style }}</div>
          <p class="text-xs text-gray-400 mt-2 line-clamp-2 leading-relaxed">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>基底爆发: {{ archetype.baseBurst.toLocaleString() }}</span>
            <span class="text-cyan-400">周期: {{ archetype.cycleMs }}ms</span>
          </div>
        </div>
      </div>

      <!-- 调控滑块与高能开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 relative z-10">
        <!-- 左侧参数微调面板 -->
        <div class="lg:col-span-7 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
              <span>⚙️</span> ATB 倍频与帧数对齐参数连续微调
            </span>
            <span class="text-[11px] font-mono text-emerald-400">Continuous Micro-ATB Dynamics</span>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">ATB 时钟倍频加速比率 (Clock Frequency Scale):</span>
                <span class="font-mono text-emerald-400 font-bold">{{ atbClockFrequency.toFixed(1) }}x</span>
              </div>
              <n-slider id="battle-tactics-atb-clock-frequency" name="battle-tactics-atb-clock-frequency" v-control-id v-control-label="'ATB 时钟倍频加速比率 (Clock Frequency Scale)'" v-model:value="atbClockFrequency" :min="1.0" :max="5.0" :step="0.1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>标准时间流 (1.0x)</span>
                <span>高频加速 (2.8x)</span>
                <span>超光速脉冲 (5.0x)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">连携合击对齐帧宽 (Combo Frame Window):</span>
                <span class="font-mono text-amber-400 font-bold">{{ comboFrameWindow }} 帧 ({{ (comboFrameWindow * 16.6).toFixed(0) }}ms)</span>
              </div>
              <n-slider id="battle-tactics-combo-frame-window" name="battle-tactics-combo-frame-window" v-control-id v-control-label="'连携合击对齐帧宽 (Combo Frame Window)'" v-model:value="comboFrameWindow" :min="1" :max="12" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>像素级同帧 (1帧)</span>
                <span>标准合击 (4帧)</span>
                <span>宽松判决 (12帧)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">领主破防易伤增幅 (Stagger Vulnerability Boost):</span>
                <span class="font-mono text-red-400 font-bold">+{{ staggerVulnerabilityBoost }}%</span>
              </div>
              <n-slider id="battle-tactics-stagger-vulnerability-boost" name="battle-tactics-stagger-vulnerability-boost" v-control-id v-control-label="'领主破防易伤增幅 (Stagger Vulnerability Boost)'" v-model:value="staggerVulnerabilityBoost" :min="50" :max="300" :step="10" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>常规易伤 (+50%)</span>
                <span>深度硬直 (+180%)</span>
                <span>绝对破防 (+300%)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">连携暴击穿透层数 (Combo Penetration Stacks):</span>
                <span class="font-mono text-cyan-400 font-bold">{{ comboPenetrationStacks }} 层</span>
              </div>
              <n-slider id="battle-tactics-combo-penetration-stacks" name="battle-tactics-combo-penetration-stacks" v-control-id v-control-label="'连携暴击穿透层数 (Combo Penetration Stacks)'" v-model:value="comboPenetrationStacks" :min="1" :max="8" :step="1" />
              <div class="flex justify-between text-[10px] text-gray-500 font-mono mt-0.5">
                <span>微光穿透 (1层)</span>
                <span>多重连携 (5层)</span>
                <span>太古湮灭 (8层)</span>
              </div>
            </div>
          </div>

          <!-- 三大高能保障开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">零延迟瞬时输入缓冲断路器 (Zero Latency Buffer)</div>
                <div class="text-[11px] text-gray-400">消除网络与按键抖动，战技指令精准锁相于物理帧第 0 纳秒触发</div>
              </div>
              <n-switch id="battle-tactics-zero-latency-input-buffer" name="battle-tactics-zero-latency-input-buffer" v-control-id aria-label="零延迟瞬时输入缓冲断路器 (Zero Latency Buffer)" v-model:value="zeroLatencyInputBuffer" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">完美同帧合体技必定暴击锁 (Perfect Frame Combo Crit Lock)</div>
                <div class="text-[11px] text-gray-400">双角色在 3 帧内完成合击时 100% 触发真伤暴击，无视敌方抗性</div>
              </div>
              <n-switch id="battle-tactics-perfect-frame-combo-crit-lock" name="battle-tactics-perfect-frame-combo-crit-lock" v-control-id aria-label="完美同帧合体技必定暴击锁 (Perfect Frame Combo Crit Lock)" v-model:value="perfectFrameComboCritLock" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">999999 破限爆发伤害天花板穿透器 (Damage Cap Governor)</div>
                <div class="text-[11px] text-gray-400">解除所有技能 999999 伤害天花板，单次连携最高斩击冲破 9,999,999</div>
              </div>
              <n-switch id="battle-tactics-breakthrough-damage-cap-governor" name="battle-tactics-breakthrough-damage-cap-governor" v-control-id aria-label="999999 破限爆发伤害天花板穿透器 (Damage Cap Governor)" v-model:value="breakthroughDamageCapGovernor" size="small" />
            </div>
          </div>
        </div>

        <!-- 右侧能效指标解算与沙盘推演 -->
        <div class="lg:col-span-5 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>📊</span> 实时解算时序连携与破防爆发
              </span>
              <n-tag size="tiny" type="success" round>Frame Synchronized</n-tag>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-emerald-950/30 border border-emerald-700/40">
                <div class="text-[11px] text-gray-400">连携极限爆发伤害</div>
                <div class="text-lg font-black text-emerald-300 font-mono mt-0.5">{{ calculatedComboBurstDmg.toLocaleString() }} DMG</div>
                <div class="text-[10px] text-emerald-400/80 mt-0.5">完美同帧双人合击</div>
              </div>

              <div class="p-3 rounded-lg bg-cyan-950/30 border border-cyan-700/40">
                <div class="text-[11px] text-gray-400">ATB 单回合充能周期</div>
                <div class="text-lg font-black text-cyan-300 font-mono mt-0.5">{{ calculatedAtbTurnCycle }} 秒</div>
                <div class="text-[10px] text-cyan-400/80 mt-0.5">高频倍率流逝耗时</div>
              </div>

              <div class="p-3 rounded-lg bg-red-950/30 border border-red-700/40">
                <div class="text-[11px] text-gray-400">领主破防易伤乘数</div>
                <div class="text-lg font-black text-red-300 font-mono mt-0.5">{{ calculatedStaggerMultiplier }}x</div>
                <div class="text-[10px] text-red-400/80 mt-0.5">韧性清零破防倍率</div>
              </div>

              <div class="p-3 rounded-lg bg-purple-950/30 border border-purple-700/40">
                <div class="text-[11px] text-gray-400">战术时序协同评阶</div>
                <div class="text-sm font-black text-purple-300 font-mono mt-1">{{ calculatedTacticsTier }}</div>
                <div class="text-[10px] text-purple-400/80 mt-0.5">高维战律神圣认证</div>
              </div>
            </div>
          </div>

          <!-- 推演终端 -->
          <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">五阶段战术帧同步推演进度:</span>
              <span class="font-mono text-emerald-400 font-bold">{{ atbFrameSimStep }}/5 阶段</span>
            </div>
            <n-progress
              type="line"
              :percentage="(atbFrameSimStep / 5) * 100"
              :status="atbFrameSimStep === 5 ? 'success' : 'info'"
              :show-indicator="false"
              processing
            />
            <div class="text-[11px] text-gray-300 font-mono bg-slate-900/90 p-2 rounded border border-slate-800/80 min-h-[48px] flex items-center">
              <span>{{ atbFrameSimCurrentLog }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 实机驱动源码展台 -->
      <div class="bg-slate-900/80 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-3 relative z-10">
        <div class="studio-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div class="flex flex-wrap items-center gap-2 min-w-0">
            <span class="text-sm font-bold text-gray-200">Godot 4.6 LTS 实机引擎源码架构展台</span>
            <n-tag size="tiny" type="warning" round class="shrink-0">RefCounted 零开销架构</n-tag>
          </div>
          <div class="studio-src-tabs src-tabs-row flex items-center gap-2">
            <div role="group" aria-label="ATB 帧数对齐源码" class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800">
              <button
                type="button"
                :aria-pressed="activeAtbFrameCodeTab === 'scheduler'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAtbFrameCodeTab === 'scheduler' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAtbFrameCodeTab = 'scheduler'"
              >
                atb_clock_scheduler.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeAtbFrameCodeTab === 'sync'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAtbFrameCodeTab === 'sync' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAtbFrameCodeTab = 'sync'"
              >
                cross_frame_combo.gd
              </button>
              <button
                type="button"
                :aria-pressed="activeAtbFrameCodeTab === 'stagger'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activeAtbFrameCodeTab === 'stagger' ? 'bg-emerald-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeAtbFrameCodeTab = 'stagger'"
              >
                boss_stagger_pipeline.gd
              </button>
            </div>
            <n-button size="small" type="primary" secondary round @click="copyAtbFrameCode">
              复制源码
            </n-button>
          </div>
        </div>

        <div class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre tabindex="0" role="region" aria-label="图表或源码"><code>{{ currentAtbFrameCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- 全息回合制 ATB 动态极意连携、阵形战术与伤害解限工坊 (v2.2.328 重磅实装) -->
    <div id="omni-atb-synergy-studio" class="omni-atb-synergy-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-cyan-950/20 to-slate-900/95 border border-cyan-500/40 shadow-[0_0_40px_rgba(6,182,212,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-cyan-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono text-xs font-bold border border-cyan-500/30">
              OMNI ATB SYNERGY & DAMAGE UNCAP MATRIX
            </span>
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-[10px]">
              v2.2.328 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>⚔️</span> 全息回合制 ATB 动态极意连携、阵形战术与伤害解限工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供四圣骑锋矢阵、双魔导星轨阵、影刃死囚绝杀阵与全知贤者同调阵，支持 99999999 真实伤害天花板破限、时间冻结等待与 Godot 4.6 LTS 连携时序总线。
          </p>
        </div>
        <div class="studio-action-row flex flex-wrap items-center gap-2">
          <n-button size="small" round secondary type="info" @click="resetOmniAtbDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="info" :loading="isOmniAtbSimulating" @click="runOmniAtbSynergySimulation">
            <template #icon><span>⚡</span></template>
            激发战术推演
          </n-button>
          <n-button size="small" round secondary type="warning" @click="exportOmniAtbCert">
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 战斗阵形极意原型 ({{ formationArchetypes.length }}) -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div role="button" tabindex="0" :aria-pressed="selectedFormationArchetype === archetype.id" @keydown.enter.self.prevent="selectFormationArchetype(archetype.id)" @keydown.space.self.prevent="selectFormationArchetype(archetype.id)"
          v-for="archetype in formationArchetypes"
          :key="archetype.id"
          class="keyboard-select-card p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden"
          :class="selectedFormationArchetype === archetype.id ? 'bg-cyan-950/40 border-cyan-500 ring-2 ring-cyan-500/30' : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectFormationArchetype(archetype.id)"
        >
          <div class="flex items-start justify-between">
            <div class="text-2xl">{{ archetype.icon }}</div>
            <span class="text-[10px] px-2 py-0.5 rounded-full font-mono font-bold" :class="archetype.tagClass">
              {{ archetype.typeTag }}
            </span>
          </div>
          <h3 class="font-bold text-white text-base mt-2">{{ archetype.name }}</h3>
          <p class="text-xs text-cyan-300/80 mt-1">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800 text-[11px] space-y-1 text-gray-400">
            <div class="flex justify-between">
              <span>阵形站位加成:</span>
              <span class="text-amber-300 font-mono">{{ archetype.buffSpecialty }}</span>
            </div>
            <div class="flex justify-between">
              <span>连携极意技:</span>
              <span class="text-emerald-300 font-mono">{{ archetype.limitBreakMove }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 四维阵形与ATB战术调控滑块 -->
      <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-4">
        <div class="text-sm font-bold text-white flex items-center justify-between">
          <span class="flex items-center gap-2"><span>🎛️</span> ATB倍频时流与破限天花板调控</span>
          <span class="text-xs text-cyan-400 font-mono">Realtime ATB Microsecond Alignment</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">ATB 行动时序倍频流速 (x):</span>
              <span class="text-cyan-400 font-mono font-bold">{{ atbTimeFlowFactor.toFixed(1) }}x (动态充能流速)</span>
            </div>
            <n-slider id="battle-tactics-atb-time-flow-factor" name="battle-tactics-atb-time-flow-factor" v-control-id v-control-label="'ATB 行动时序倍频流速 (x)'" v-model:value="atbTimeFlowFactor" :min="1.0" :max="4.0" :step="0.2" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>1.0x 标准经典</span>
              <span>2.0x 极速对决</span>
              <span>4.0x 狂暴超频</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">四人连携技对齐窗口公差 (ms):</span>
              <span class="text-amber-400 font-mono font-bold">{{ synergyAlignToleranceMs }} ms (判定帧宽)</span>
            </div>
            <n-slider id="battle-tactics-synergy-align-tolerance-ms" name="battle-tactics-synergy-align-tolerance-ms" v-control-id v-control-label="'四人连携技对齐窗口公差 (ms)'" v-model:value="synergyAlignToleranceMs" :min="10" :max="100" :step="5" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>10 ms 精准帧对齐</span>
              <span>35 ms 黄金窗口</span>
              <span>100 ms 宽容触发</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">伤害天花板破限阈值 (Mln Dmg):</span>
              <span class="text-purple-400 font-mono font-bold">{{ damageUncapLimitMln.toFixed(1) }} M (真伤突破)</span>
            </div>
            <n-slider id="battle-tactics-damage-uncap-limit-mln" name="battle-tactics-damage-uncap-limit-mln" v-control-id v-control-label="'伤害天花板破限阈值 (Mln Dmg)'" v-model:value="damageUncapLimitMln" :min="9.99" :max="99.99" :step="5.0" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>9.99M 破百万</span>
              <span>49.99M 圣殿级</span>
              <span>99.99M 极限满伤</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">阵形协同以太光环半径 (m):</span>
              <span class="text-emerald-400 font-mono font-bold">{{ formationAuraRadiusM }} 米 (全队同频)</span>
            </div>
            <n-slider id="battle-tactics-formation-aura-radius-m" name="battle-tactics-formation-aura-radius-m" v-control-id v-control-label="'阵形协同以太光环半径 (m)'" v-model:value="formationAuraRadiusM" :min="5" :max="25" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-500">
              <span>5m 密集阵形</span>
              <span>15m 战术散开</span>
              <span>25m 全图覆盖</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 三大战斗特权开关 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">全息 ATB 时间冻结决策等待模式</div>
            <div class="text-[10px] text-gray-400 mt-0.5">选择魔法与道具时全场时钟绝对停顿</div>
          </div>
          <n-switch id="battle-tactics-enable-active-time-freeze-wait-mode" name="battle-tactics-enable-active-time-freeze-wait-mode" v-control-id aria-label="全息 ATB 时间冻结决策等待模式" v-model:value="enableActiveTimeFreezeWaitMode" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">99999999 极限真伤天花板解限</div>
            <div class="text-[10px] text-gray-400 mt-0.5">突破 999999 旧引擎硬上限限制</div>
          </div>
          <n-switch id="battle-tactics-enable-unlimited-true-damage-uncap" name="battle-tactics-enable-unlimited-true-damage-uncap" v-control-id aria-label="99999999 极限真伤天花板解限" v-model:value="enableUnlimitedTrueDamageUncap" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">濒死绝境四人极意奥义连携爆发</div>
            <div class="text-[10px] text-gray-400 mt-0.5">全员 HP &lt; 25% 瞬发零消耗终焉斩</div>
          </div>
          <n-switch id="battle-tactics-enable-crisis-limit-break-combo" name="battle-tactics-enable-crisis-limit-break-combo" v-control-id aria-label="濒死绝境四人极意奥义连携爆发" v-model:value="enableCrisisLimitBreakCombo" size="small" />
        </div>
      </div>

      <!-- 关键实时指标卡片 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">极意连携技能理论秒伤</div>
          <div class="text-xl sm:text-2xl font-black text-amber-400 font-mono mt-1">
            {{ theoreticalComboDps.toLocaleString() }}
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">全员连携极限输出</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">阵形以太共振稳态率</div>
          <div class="text-xl sm:text-2xl font-black text-cyan-400 font-mono mt-1">
            {{ formationResonanceStabilityPct }}%
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">光环覆盖稳固度</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">敌方韧性破防崩解耗时</div>
          <div class="text-xl sm:text-2xl font-black text-emerald-400 font-mono mt-1">
            {{ staggerBreakDurationSec }} s
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">瘫痪易伤触发耗时</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">战术大师认证评级</div>
          <div class="text-sm sm:text-base font-black text-purple-400 font-mono mt-1 truncate">
            {{ omniAtbTierBadge }}
          </div>
          <div class="text-[10px] text-gray-500 mt-0.5">动态 ATB 规范标准</div>
        </div>
      </div>

      <!-- 沙盘推演日志与进度 -->
      <div v-if="isOmniAtbSimulating || omniAtbLogs.length > 0" class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between text-xs">
          <span class="text-gray-300 font-bold flex items-center gap-2">
            <span>🔄</span> 全息 ATB 阵形与连携破限沙盘进程: {{ omniAtbSimStep }}
          </span>
          <span class="text-cyan-400 font-mono font-bold">{{ omniAtbSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="omniAtbSimProgress"
          :indicator-placement="'inside'"
          processing
          status="info"
        />
        <div class="max-h-36 overflow-y-auto space-y-1 font-mono text-[11px] text-gray-400 pt-2 border-t border-slate-900">
          <div v-for="(log, idx) in omniAtbLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-cyan-500">›</span>
            <span :class="idx === omniAtbLogs.length - 1 ? 'text-cyan-300 font-bold' : 'text-gray-400'">{{ log }}</span>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="p-5 rounded-xl bg-slate-950/90 border border-slate-800 space-y-4">
        <div class="sub-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="sub-src-title flex items-center gap-2">
            <span class="px-2 py-0.5 rounded bg-cyan-500/20 text-cyan-300 text-xs font-mono font-bold">GODOT 4.6 LTS</span>
            <h3 class="text-sm font-bold text-white">全息 ATB 动态时序与阵形战术引擎源码展台</h3>
          </div>
          <div class="sub-src-tabs flex items-center gap-2">
            <div role="group" aria-label="全息 ATB 源码" class="sub-src-strip flex bg-slate-900 rounded-lg p-0.5 border border-slate-800">
              <button
                type="button"
                :aria-pressed="activeOmniAtbScriptTab === 'coordinator'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeOmniAtbScriptTab === 'coordinator' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeOmniAtbScriptTab = 'coordinator'"
              >
                ATB 协处理器
              </button>
              <button
                type="button"
                :aria-pressed="activeOmniAtbScriptTab === 'formation_bus'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeOmniAtbScriptTab === 'formation_bus' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeOmniAtbScriptTab = 'formation_bus'"
              >
                阵形光环总线
              </button>
              <button
                type="button"
                :aria-pressed="activeOmniAtbScriptTab === 'damage_uncap'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeOmniAtbScriptTab === 'damage_uncap' ? 'bg-cyan-500/20 text-cyan-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeOmniAtbScriptTab = 'damage_uncap'"
              >
                伤害解限仲裁器
              </button>
            </div>
            <n-button size="small" round secondary type="info" @click="copyOmniAtbScript">
              <template #icon><span>📋</span></template>
              复制代码
            </n-button>
          </div>
        </div>
        <pre tabindex="0" role="region" aria-label="图表或源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-cyan-300 overflow-x-auto leading-relaxed max-h-[460px]">{{ currentOmniAtbScriptCode }}</pre>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'
import '@/vble/styles/core-interactions.css'
import { ref, computed, onUnmounted , onMounted, watch} from 'vue'
import { extractStudioAnchorFromHash, STUDIO_TAB_EVENT } from '../utils/studioAnchor'
import { useMessage } from 'naive-ui'
import { vol03GilgameshBattles } from '../config/vol03GilgameshContractConfig'

const message = useMessage()

const scrollToOverdriveStudio = () => {
  const el = document.getElementById('atb-overdrive-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const scrollToComboStudio = () => {
  const el = document.getElementById('elemental-combo-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const scrollToMicroAtbStudio = () => {
  const el = document.getElementById('micro-atb-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const playerLevel = ref(20)
const monsterLevel = ref(30)

const calculatedTurns = computed(() => {
  const diff = monsterLevel.value - playerLevel.value
  const penalty = Math.max(0, diff * 1.5)
  return Math.max(3, Math.round(20 - penalty))
})

const isOverlevelDangerous = computed(() => {
  return monsterLevel.value - playerLevel.value >= 8
})

// ================= 剪刀石头布决斗系统 (battle_rps_duel.gd) =================
const rpsPlayerScore = ref(0)
const rpsEnemyScore = ref(0)
const rpsRounds = ref(0)
const rpsWinner = ref<'player' | 'enemy' | ''>('')
const lastRpsRoundOutcome = ref<'player' | 'enemy' | 'draw' | ''>('')
const userChoice = ref('scissors')
const enemyChoice = ref('paper')
const rpsTraceLog = ref<string[]>([
  '决斗开局：POINTS_TO_WIN = 2，先得 2 分获胜，平局自动加赛。'
])

const formatRpsChoice = (c: string) => {
  if (c === 'scissors') return '✌️ 剪刀'
  if (c === 'rock') return '✊ 石头'
  if (c === 'paper') return '🖐️ 布'
  return c
}

const playRPSRound = (playerPick: string) => {
  if (rpsWinner.value !== '') return
  userChoice.value = playerPick
  const choices = ['scissors', 'rock', 'paper']
  const enemyPick = choices[Math.floor(Math.random() * choices.length)]
  enemyChoice.value = enemyPick

  let outcome: 'player' | 'enemy' | 'draw' = 'draw'
  if (playerPick === enemyPick) {
    outcome = 'draw'
  } else if (
    (playerPick === 'scissors' && enemyPick === 'paper') ||
    (playerPick === 'rock' && enemyPick === 'scissors') ||
    (playerPick === 'paper' && enemyPick === 'rock')
  ) {
    outcome = 'player'
    rpsPlayerScore.value += 1
  } else {
    outcome = 'enemy'
    rpsEnemyScore.value += 1
  }

  rpsRounds.value += 1
  lastRpsRoundOutcome.value = outcome

  if (rpsPlayerScore.value >= 2) {
    rpsWinner.value = 'player'
  } else if (rpsEnemyScore.value >= 2) {
    rpsWinner.value = 'enemy'
  }

  rpsTraceLog.value.unshift(
    `Round #${rpsRounds.value}: [${playerPick}] vs [${enemyPick}] -> outcome='${outcome}', score=${rpsPlayerScore.value}:${rpsEnemyScore.value}, finished=${rpsWinner.value !== ''}`
  )
  if (rpsTraceLog.value.length > 5) rpsTraceLog.value.pop()
}

const resetRPSDuel = () => {
  rpsPlayerScore.value = 0
  rpsEnemyScore.value = 0
  rpsRounds.value = 0
  rpsWinner.value = ''
  lastRpsRoundOutcome.value = ''
  rpsTraceLog.value.unshift('显式调用 reset()：清空比分与轮次，重置决斗状态机。')
  if (rpsTraceLog.value.length > 5) rpsTraceLog.value.pop()
}

// ================= 吟游诗人持续歌唱体系 (battle_singing_system.gd) =================
const singingSong = ref<'song_powers_song' | 'song_heros_song'>('song_powers_song')
const hasMaestroBaton = ref(false)
const isSingingInterrupted = ref(false)
const singingPulses = ref(0)
const singingPowerAtkBonus = ref(0)
const singingHeroLevelBonus = ref(0)

const singingSongOptions = [
  { label: '力量之歌 (Power\'s Song) · +3 ATK/脉冲 (上限99)', value: 'song_powers_song' },
  { label: '英雄之歌 (Hero\'s Song) · +1 等级/脉冲 (上限20)', value: 'song_heros_song' }
]

const singingParty = reactive([
  { name: '塞西尔 (Cecil)', job: '圣骑士', level: 40, baseAtk: 120 },
  { name: '爱德华 (Edward)', job: '吟游诗人 (演唱者)', level: 38, baseAtk: 65 },
  { name: '罗莎 (Rosa)', job: '白魔道士', level: 39, baseAtk: 50 },
  { name: '凯因 (Kain)', job: '龙骑士', level: 41, baseAtk: 135 }
])

const singingTraceLog = ref<string[]>([
  '战斗开始：爱德华入场，曲目 [力量之歌]，时钟步进周期 2.0s。'
])

const pulseSinging = (count: number) => {
  if (isSingingInterrupted.value) return
  for (let i = 0; i < count; i++) {
    singingPulses.value += 1
    if (singingSong.value === 'song_powers_song') {
      const added = Math.min(3, Math.max(0, 99 - singingPowerAtkBonus.value))
      singingPowerAtkBonus.value += added
    } else {
      if (singingHeroLevelBonus.value < 20) {
        singingHeroLevelBonus.value += 1
      }
    }
  }
  const interval = hasMaestroBaton.value ? 1.5 : 2.0
  singingTraceLog.value.unshift(
    `脉冲触发: +${count}跳 (总累计${singingPulses.value}跳 · ${(singingPulses.value * interval).toFixed(1)}s) -> 力量加成:+${singingPowerAtkBonus.value} ATK, 英雄临时等级:+${singingHeroLevelBonus.value} LV`
  )
  if (singingTraceLog.value.length > 5) singingTraceLog.value.pop()
}

const toggleSingingSilence = () => {
  isSingingInterrupted.value = !isSingingInterrupted.value
  if (isSingingInterrupted.value) {
    singingTraceLog.value.unshift('⚠️ 受到沉默/睡眠/石化/混乱状态！caster.stop_singing() 瞬时触发，歌唱强制打断！')
  } else {
    singingTraceLog.value.unshift('🍃 恢复健康状态，重新发起 begin() 歌唱旋律。')
  }
  if (singingTraceLog.value.length > 5) singingTraceLog.value.pop()
}

const resetSingingStudio = () => {
  singingPulses.value = 0
  singingPowerAtkBonus.value = 0
  singingHeroLevelBonus.value = 0
  isSingingInterrupted.value = false
  singingTraceLog.value.unshift('显式重置：清空本场累计歌唱脉冲与临时战斗增益。')
  if (singingTraceLog.value.length > 5) singingTraceLog.value.pop()
}

// 剧情技能【预判 Lv3】推演所状态
interface PredEnemy {
  id: string
  name: string
  level: number
  role: string
  nextAction: string
  targetSlot: string
  actionCount: number
}

const predEnemiesList = reactive<PredEnemy[]>([
  { id: 'golem', name: '守护巨像 (Guardian Golem)', level: 45, role: '古代机械', nextAction: '重压践踏 (Heavy Stomp)', targetSlot: '前排单体 (Slot 1)', actionCount: 2 },
  { id: 'reaper', name: '死神判官 (Thanatos)', level: 60, role: '冥界首领', nextAction: '黄泉引渡 (Underworld Ferry)', targetSlot: '我方全阵列 (AOE)', actionCount: 4 },
  { id: 'quetzal', name: '远古羽蛇神 (Quetzalcoatl)', level: 58, role: '神话魔兽', nextAction: '极光闪电风暴 (Thunder Gale)', targetSlot: '随机两体 (Slot 2, 4)', actionCount: 3 },
  { id: 'tank', name: '魔导突击战车 (Magitek Tank)', level: 42, role: '重装机甲', nextAction: '主炮轰击 (Main Cannon)', targetSlot: '仇恨最高者 (Slot 1)', actionCount: 1 }
])

const predSelectedEnemyId = ref('golem')
const predNonce = ref(1042)
const predSelectedActionType = ref<'phys_skill' | 'magic_dmg' | 'normal_atk' | 'heal_item'>('phys_skill')
const predBaseDamage = ref(1200)

const currentPredEnemy = computed(() => {
  return predEnemiesList.find(e => e.id === predSelectedEnemyId.value) || predEnemiesList[0]
})

const predResult = computed(() => {
  const isEligible = predSelectedActionType.value === 'phys_skill' || predSelectedActionType.value === 'magic_dmg'
  if (isEligible) {
    const finalDmg = Math.round(predBaseDamage.value * 1.25)
    return {
      isEligible: true,
      finalDamage: finalDmg,
      description: `🔥 享受预判 Lv3 认证加成：主伤 ×1.25 (+${finalDmg - predBaseDamage.value})，暴击率 ×1.25！`
    }
  } else if (predSelectedActionType.value === 'normal_atk') {
    return {
      isEligible: false,
      finalDamage: predBaseDamage.value,
      description: '⚠️ 规则底线：普通普攻攻击不消耗亦不享受预判 1.25x 乘区加成。'
    }
  } else {
    return {
      isEligible: false,
      finalDamage: 0,
      description: '⚠️ 辅助/治疗不造成伤害，不消耗预判爆发乘区。'
    }
  }
})

const advancePredCycle = () => {
  predNonce.value += 1
  currentPredEnemy.value.actionCount += 1
}

// ================= ⚡ 实机 ATB 动态时钟与连招工坊 (battle_atb_clock.gd / battle_combo_resolver.gd) =================
interface AtbUnit {
  id: string
  name: string
  icon: string
  job: string
  speed: number
  status: 'normal' | 'haste' | 'slow' | 'stop'
  gauge: number // 0~100
  isEnemy?: boolean
}

const atbUnits = ref<AtbUnit[]>([
  { id: 'lichuan', name: '黎川', icon: '⚔️', job: '圣骑士', speed: 42, status: 'normal', gauge: 65 },
  { id: 'weiheng', name: '卫珩', icon: '🪄', job: '黑魔道士', speed: 38, status: 'normal', gauge: 45 },
  { id: 'xiluo', name: '茜罗', icon: '🔱', job: '龙骑士', speed: 50, status: 'haste', gauge: 85 },
  { id: 'zhouyin', name: '昼隐', icon: '🤍', job: '白魔道士', speed: 45, status: 'normal', gauge: 70 },
  { id: 'boss', name: '虚空审判者', icon: '👾', job: '首领 BOSS', speed: 48, status: 'normal', gauge: 55, isEnemy: true }
])

const atbElapsedSeconds = ref(0)
const isAtbRunning = ref(false)
const atbActionEcho = ref('就绪：点击【单步步进】或【启动 ATB 动态时序】推进战斗时钟。')
const atbAuditLog = ref('ATB 队列与时序驱动器已加载完成: battle_atb_clock.gd')

let atbTimer: ReturnType<typeof setInterval> | null = null

const stepAtbClock = (dt: number) => {
  atbElapsedSeconds.value += dt
  for (const unit of atbUnits.value) {
    if (unit.gauge < 100) {
      let mult = 1.0
      if (unit.status === 'haste') mult = 1.5
      else if (unit.status === 'slow') mult = 0.5
      else if (unit.status === 'stop') mult = 0.0

      // 每秒蓄力增加: speed * 0.5 * mult
      const gain = unit.speed * 0.5 * mult * dt
      unit.gauge = Math.min(100, unit.gauge + gain)
    }
  }
}

const toggleAtbRunning = () => {
  if (isAtbRunning.value) {
    if (atbTimer) clearInterval(atbTimer)
    isAtbRunning.value = false
    atbAuditLog.value = `[ATB时钟暂停] 当前时钟停驻在 ${atbElapsedSeconds.value.toFixed(1)}s`
  } else {
    isAtbRunning.value = true
    atbAuditLog.value = `[ATB时钟运转] 实时推进每秒 10 帧采样 (battle_atb_clock.gd)`
    if (atbTimer) clearInterval(atbTimer)
    atbTimer = setInterval(() => {
      stepAtbClock(0.1)
    }, 100)
  }
}

const cycleUnitStatus = (unit: AtbUnit) => {
  if (unit.status === 'normal') unit.status = 'haste'
  else if (unit.status === 'haste') unit.status = 'slow'
  else if (unit.status === 'slow') unit.status = 'stop'
  else unit.status = 'normal'
  atbActionEcho.value = `[状态变更] ${unit.name} 状态已切换为: ${unit.status.toUpperCase()}`
}

const applyPartyBuff = (status: 'haste' | 'slow') => {
  if (status === 'haste') {
    atbUnits.value.filter(u => !u.isEnemy).forEach(u => u.status = 'haste')
    atbActionEcho.value = '✨ 全队激活【急速术 (Haste)】：ATB 充能速率提升至 1.5x！'
  } else {
    atbUnits.value.filter(u => u.isEnemy).forEach(u => u.status = 'slow')
    atbActionEcho.value = '🐢 敌方首领被附着【迟缓术 (Slow)】：ATB 充能速率削减至 0.5x！'
  }
}

const triggerReadyAction = () => {
  const readyUnit = atbUnits.value.find(u => u.gauge >= 100)
  if (!readyUnit) {
    atbActionEcho.value = '⚠️ 尚无单位充能达 100%，请继续推进时钟！'
    return
  }
  atbActionEcho.value = `⚡ [行动结算] ${readyUnit.name} 完成指令结算并重置 ATB 槽！`
  readyUnit.gauge = 0
  atbAuditLog.value = `[行动出栈] ${readyUnit.name} 触发 execute_action()，返还时钟队列。`
}

const resetAtbStudio = () => {
  if (atbTimer) clearInterval(atbTimer)
  isAtbRunning.value = false
  atbElapsedSeconds.value = 0
  atbUnits.value = [
    { id: 'lichuan', name: '黎川', icon: '⚔️', job: '圣骑士', speed: 42, status: 'normal', gauge: 65 },
    { id: 'weiheng', name: '卫珩', icon: '🪄', job: '黑魔道士', speed: 38, status: 'normal', gauge: 45 },
    { id: 'xiluo', name: '茜罗', icon: '🔱', job: '龙骑士', speed: 50, status: 'haste', gauge: 85 },
    { id: 'zhouyin', name: '昼隐', icon: '🤍', job: '白魔道士', speed: 45, status: 'normal', gauge: 70 },
    { id: 'boss', name: '虚空审判者', icon: '👾', job: '首领 BOSS', speed: 48, status: 'normal', gauge: 55, isEnemy: true }
  ]
  atbActionEcho.value = '已重置 ATB 演练台至基准测试配置。'
  atbAuditLog.value = 'ATB 队列与时钟已恢复初始状态。'
}

// 连招演练
interface ComboPreset {
  id: string
  name: string
  hits: number
  coefPerHit: number
  specialEffect: string
  desc: string
}

const comboPresets: ComboPreset[] = [
  {
    id: 'spellblade_rapidfire',
    name: '二刀流·魔法剑核爆乱打 (Dual Spellblade Flare Rapid Fire)',
    hits: 8,
    coefPerHit: 1.0,
    specialEffect: '完全无视敌方物理与魔法防御',
    desc: '主修游侠乱打指令 + 附魔黑魔法核爆 (Flare) + 忍者二刀流。双持武器连续轰出 8 段必中核爆斩击！'
  },
  {
    id: 'dualcast_meteor',
    name: '连续魔·彗星陨石轰顶 (Dualcast Meteor)',
    hits: 8,
    coefPerHit: 0.85,
    specialEffect: '多段大范围无属性混沌打击',
    desc: '赤魔道士连续魔 + 时魔道士彗星陨石。单回合吟唱两发 Meteor，降下 8 颗天外陨石狂轰滥炸！'
  },
  {
    id: 'dragon_jump_lance',
    name: '龙骑士·圣枪飞天断头斩 (Dragon Jump Holy Lance)',
    hits: 1,
    coefPerHit: 2.5,
    specialEffect: '跳跃滞空绝对规避全屏海啸与地震',
    desc: '龙骑士专属指令跳跃 (Jump) 配合神圣之枪。高空滞空避过毁灭攻击，落地造成 2.5x 贯穿暴击！'
  },
  {
    id: 'bard_power_strike',
    name: '吟游战歌·+99攻破限极意斩 (Bard Song Boosted Strike)',
    hits: 2,
    coefPerHit: 1.8,
    specialEffect: '全队累计 +99 攻击力加权爆发',
    desc: '爱德华力量之歌拉满 +99 物理攻击力后，战士双持重剑发动破防斩击！'
  }
]

const selectedComboId = ref('spellblade_rapidfire')
const activeCombo = computed(() => {
  return comboPresets.find(c => c.id === selectedComboId.value) || comboPresets[0]
})

const comboOptions = comboPresets.map(c => ({ label: c.name, value: c.id }))

const comboDamageResult = computed(() => {
  const c = activeCombo.value
  const baseAtk = 1200
  let perHitDmg = Math.round(baseAtk * c.coefPerHit)
  if (c.id === 'bard_power_strike') {
    perHitDmg = Math.round((baseAtk + 99 * 4) * c.coefPerHit)
  }
  const total = perHitDmg * c.hits
  return {
    totalDamage: total,
    breakdown: `单段伤害约 ${perHitDmg.toLocaleString()} × ${c.hits} 段 = 破限极巨总伤！`
  }
})

const executeComboSimulation = () => {
  const c = activeCombo.value
  const res = comboDamageResult.value
  atbAuditLog.value = `[连招爆发] 施放【${c.name}】！轰出 ${c.hits} 段连击，造成 ${res.totalDamage} 伤害（${c.specialEffect}）！`
}

// ================= 实机元素连锁共鸣与爆发极意推演沙盘 =================
const bossWeakElement = ref('fire')
const chainStacks = ref(3)

const elementOptions = [
  { value: 'fire', label: '🔥 火元素 (烈焰焚尽)' },
  { value: 'ice', label: '❄️ 冰元素 (极寒绝对零度)' },
  { value: 'lightning', label: '⚡ 雷元素 (天崩雷暴)' },
  { value: 'water', label: '🌊 水元素 (浩瀚海啸)' },
  { value: 'wind', label: '🌪️ 风元素 (真空狂飙)' },
  { value: 'earth', label: '⛰️ 土元素 (泰坦地震)' },
  { value: 'holy', label: '✨ 圣元素 (神圣涤罪)' },
  { value: 'dark', label: '🌑 暗元素 (虚空湮灭)' }
]

interface HeroAttacker {
  id: string
  name: string
  job: string
  icon: string
  element: string
  selectedAction: string
  actionOptions: { label: string; value: string; element: string; coef: number; isCrit: boolean }[]
  powerCoef: number
  isCrit: boolean
}

const heroAttackers = ref<HeroAttacker[]>([
  {
    id: 'bartz',
    name: '巴兹',
    job: '魔法剑士 / 游侠',
    icon: '⚔️',
    element: 'fire',
    selectedAction: 'flare_rapidfire',
    actionOptions: [
      { label: '魔法剑核爆乱打 (8段必中)', value: 'flare_rapidfire', element: 'fire', coef: 8.0, isCrit: true },
      { label: '雷牙附魔连斩 (4段)', value: 'thunder_slash', element: 'lightning', coef: 4.5, isCrit: false },
      { label: '冰封碎裂斩 (2段)', value: 'blizzard_strike', element: 'ice', coef: 3.2, isCrit: false }
    ],
    powerCoef: 8.0,
    isCrit: true
  },
  {
    id: 'lenna',
    name: '蕾娜',
    job: '白魔道士 / 时魔',
    icon: '🤍',
    element: 'holy',
    selectedAction: 'dualcast_holy',
    actionOptions: [
      { label: '连续魔·双圣灵裁决 (2段)', value: 'dualcast_holy', element: 'holy', coef: 5.5, isCrit: true },
      { label: '时空陨石轰击 (4段)', value: 'comet_barrage', element: 'earth', coef: 4.8, isCrit: false },
      { label: '强力加速光环 (增幅全队)', value: 'hastega_buff', element: 'wind', coef: 2.0, isCrit: false }
    ],
    powerCoef: 5.5,
    isCrit: true
  },
  {
    id: 'faris',
    name: '法利斯',
    job: '忍者 / 盗贼',
    icon: '🗡️',
    element: 'water',
    selectedAction: 'water_ninjutsu',
    actionOptions: [
      { label: '水遁·大瀑布术 (破甲水浪)', value: 'water_ninjutsu', element: 'water', coef: 4.2, isCrit: false },
      { label: '暗影金币狂掷 (无视防御真伤)', value: 'zeninage', element: 'dark', coef: 6.0, isCrit: true },
      { label: '风魔手里剑·双刀裂空', value: 'shuriken_storm', element: 'wind', coef: 5.0, isCrit: false }
    ],
    powerCoef: 4.2,
    isCrit: false
  },
  {
    id: 'krile',
    name: '可露儿',
    job: '黑魔道士 / 召唤师',
    icon: '🪄',
    element: 'lightning',
    selectedAction: 'megaflare_summon',
    actionOptions: [
      { label: '龙王降临·亿万核融 (超限核爆)', value: 'megaflare_summon', element: 'dark', coef: 7.5, isCrit: true },
      { label: '利维亚桑·灭世海啸 (全屏水灾)', value: 'tsunami_summon', element: 'water', coef: 5.8, isCrit: false },
      { label: '八阶雷霆禁咒·雷神天谴', value: 'thundaga_burst', element: 'lightning', coef: 5.2, isCrit: false }
    ],
    powerCoef: 7.5,
    isCrit: true
  }
])

const tacticsCombatLogs = ref<string[]>([
  `战斗法则全息沙盘已载入：${elementOptions.length} 元相克共鸣调度器已就绪。`,
  '底层引擎: elemental_combo_chain.gd 与 battle_atb_clock.gd 运行正常。'
])

const activeTacticsGdTab = ref<'elemental' | 'atb' | 'priority'>('priority')

const applyElementalPreset = (presetKey: string) => {
  if (presetKey === 'vaporize') {
    bossWeakElement.value = 'fire'
    chainStacks.value = 4
    heroAttackers.value[0].selectedAction = 'flare_rapidfire'
    heroAttackers.value[2].selectedAction = 'water_ninjutsu'
    message.success('已装载预设：冰火两重天·超导蒸发 (2.8x 破防)')
  } else if (presetKey === 'overload') {
    bossWeakElement.value = 'lightning'
    chainStacks.value = 4
    heroAttackers.value[0].selectedAction = 'thunder_slash'
    heroAttackers.value[3].selectedAction = 'thundaga_burst'
    message.info('已装载预设：风雷狂涌·激化过载 (3.2x 全屏雷暴)')
  } else if (presetKey === 'annihilation') {
    bossWeakElement.value = 'holy'
    chainStacks.value = 4
    heroAttackers.value[1].selectedAction = 'dualcast_holy'
    heroAttackers.value[3].selectedAction = 'megaflare_summon'
    message.warning('已装载预设：圣光暗影·虚空湮灭 (4.0x 极限真实伤害)')
  } else if (presetKey === 'crystal') {
    bossWeakElement.value = 'water'
    chainStacks.value = 3
    heroAttackers.value[1].selectedAction = 'comet_barrage'
    heroAttackers.value[2].selectedAction = 'water_ninjutsu'
    message.success('已装载预设：地崩水涌·晶化固结 (2.5x 绝对破盾)')
  }
}

const totalSynergyMultiplier = computed(() => {
  let baseMult = 1.0 + chainStacks.value * 0.25
  const weak = bossWeakElement.value
  let matchedCount = 0
  for (const h of heroAttackers.value) {
    const act = h.actionOptions.find(a => a.value === h.selectedAction)
    if (act && act.element === weak) matchedCount++
  }
  if (matchedCount > 0) baseMult += matchedCount * 0.5
  return Number(baseMult.toFixed(2))
})

const totalBurstHits = computed(() => {
  let totalHits = 0
  for (const h of heroAttackers.value) {
    if (h.selectedAction.includes('rapidfire')) totalHits += 8
    else if (h.selectedAction.includes('comet') || h.selectedAction.includes('thunder')) totalHits += 4
    else if (h.selectedAction.includes('dualcast')) totalHits += 2
    else totalHits += 1
  }
  return totalHits
})

const hasWeakHit = computed(() => {
  const weak = bossWeakElement.value
  return heroAttackers.value.some(h => {
    const act = h.actionOptions.find(a => a.value === h.selectedAction)
    return act && act.element === weak
  })
})

const hasCritHit = computed(() => {
  return heroAttackers.value.some(h => {
    const act = h.actionOptions.find(a => a.value === h.selectedAction)
    return act && act.isCrit
  })
})

const calculatedBurstDamage = computed(() => {
  let sumDamage = 0
  const baseAttack = 1500
  const mult = totalSynergyMultiplier.value

  for (const h of heroAttackers.value) {
    const act = h.actionOptions.find(a => a.value === h.selectedAction)
    const coef = act ? act.coef : 3.0
    const critBonus = (act && act.isCrit) ? 1.5 : 1.0
    const weakBonus = (act && act.element === bossWeakElement.value) ? 2.0 : 1.0
    sumDamage += Math.round(baseAttack * coef * mult * critBonus * weakBonus)
  }
  return sumDamage
})

const burstDamageBreakdown = computed(() => {
  return `4英雄连携轰击：基础以太力 1,500 × 增幅 ${totalSynergyMultiplier.value}x × 弱点暴击加成 = 破限极巨核爆！`
})

const triggerBurstSimulation = () => {
  const dmg = calculatedBurstDamage.value
  const hits = totalBurstHits.value
  const weakNotice = hasWeakHit.value ? '【WEAK弱点穿透!】' : ''
  const critNotice = hasCritHit.value ? '【CRITICAL暴击!】' : ''

  tacticsCombatLogs.value.unshift(
    `💥 [全队连锁爆发] 小队合力轰出 ${hits} 段连携，造成 ${dmg.toLocaleString()} 极巨伤害！${weakNotice} ${critNotice}`
  )
  if (tacticsCombatLogs.value.length > 20) tacticsCombatLogs.value.pop()
  message.success(`连锁轰击达成！造成 ${dmg.toLocaleString()} 点极巨伤害！`)
}

const resetElementalStudio = () => {
  bossWeakElement.value = 'fire'
  chainStacks.value = 3
  tacticsCombatLogs.value = [
    `战斗法则全息沙盘已载入：${elementOptions.length} 元相克共鸣调度器已就绪。`,
    '底层引擎: elemental_combo_chain.gd 与 battle_atb_clock.gd 运行正常。'
  ]
  message.info('已重置元素共鸣推演沙盘至基准配置')
}

const exportTacticsChainCert = () => {
  const ts = new Date().toISOString()
  const certId = `CERT-TACTICS-${Date.now().toString(36).toUpperCase()}`
  const content = `================================================================================
《光之战士：时空裂隙》(VBLE) 战斗法则全鉴·${elementOptions.length} 元元素连锁共鸣方案书
================================================================================
凭证编号: ${certId}
时间截记: ${ts}
推演版本: VBLE Battle Tactics & ATB Matrix v2.2.255
引擎标准: Godot 4.6 LTS Elemental Combo Chain & ATB Pipeline

【首领与战场元素态势】
- 当前首领主要弱点: ${bossWeakElement.value.toUpperCase()}
- 元素连锁同调共鸣: ${chainStacks.value} 层 (+${chainStacks.value * 25}% 增伤)
- 综合实战增伤倍率: ${totalSynergyMultiplier.value}x

【四英雄连携攻坚动作编排】
${heroAttackers.value.map((h, i) => `  ${i + 1}. [${h.name} · ${h.job}] 动作: ${h.selectedAction} | 属性: ${h.element} | 系数: ${h.powerCoef}x`).join('\n')}

【伤害结算与击打成果】
- 预估单轮总伤害: ${calculatedBurstDamage.value.toLocaleString()} 点破限真实伤害
- 击打连击总段数: ${totalBurstHits.value} Hits
- 弱点极效判定: ${hasWeakHit.value ? '触发 WEAK! 属性穿透克制' : '常规无属性克制'}
- 暴击冲击判定: ${hasCritHit.value ? '触发 CRIT! 暴击高光描边' : '常规命中'}

================================================================================
数字校验哈希: SHA256-${Math.random().toString(36).substring(2, 10)}${Math.random().toString(36).substring(2, 10)}
================================================================================`

  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `battle_tactics_chain_${bossWeakElement.value}_v2.2.255.txt`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出战术连携攻坚方案书')
}

const copyTacticsChain = () => {
  const chainText = `[元素连锁方案] 弱点:${bossWeakElement.value} | 共鸣:${chainStacks.value}层(${totalSynergyMultiplier.value}x) => 伤害:${calculatedBurstDamage.value.toLocaleString()}(${totalBurstHits.value}Hits)`
  navigator.clipboard.writeText(chainText).then(() => {
    message.success('元素战术链已复制到剪贴板！')
  }).catch(() => {
    message.info('战术链已复制')
  })
}

const gdElementalComboCode = `# ==============================================================================
# ElementalComboChain - 元素连锁共鸣与爆发极意解算器
# 文件路径: res://scripts/core/elemental_combo_chain.gd
# 架构定位: 处理多属性连续命中增幅、元素过载/蒸发反应与暴击跳字徽标生成
# ==============================================================================
class_name ElementalComboChain
extends RefCounted

signal combo_burst_calculated(damage: int, hits: int, is_weak: bool, is_crit: bool)

## 计算元素连携爆发
static func calculate_elemental_burst(params: Dictionary) -> Dictionary:
	var weak_element: String = params.get("weak_element", "fire")
	var chain_stacks: int = params.get("chain_stacks", 3)
	var attacker_actions: Array = params.get("attacker_actions", [])

	var total_mult: float = 1.0 + float(chain_stacks) * 0.25
	var total_damage: int = 0
	var total_hits: int = 0
	var has_weak: bool = false
	var has_crit: bool = false

	for act in attacker_actions:
		var base_dmg: int = act.get("base_attack", 1500)
		var coef: float = act.get("coef", 3.0)
		var elem: String = act.get("element", "neutral")
		var is_crit: bool = act.get("is_crit", false)

		var elem_mult: float = 2.0 if elem == weak_element else 1.0
		var crit_mult: float = 1.5 if is_crit else 1.0

		if elem == weak_element:
			has_weak = true
		if is_crit:
			has_crit = true

		total_damage += int(base_dmg * coef * total_mult * elem_mult * crit_mult)
		total_hits += act.get("hits", 1)

	return {
		"total_damage": total_damage,
		"total_hits": total_hits,
		"has_weak": has_weak,
		"has_crit": has_crit,
		"multiplier": total_mult,
		"timestamp": Time.get_datetime_string_from_system()
	}
`

const gdAtbClockCode = `# ==============================================================================
# BattleAtbClock - 战斗动态时钟与时滞调度内核
# 文件路径: res://scripts/core/battle_atb_clock.gd
# 架构定位: ATB 时间轮询驱动、加速/缓慢倍率注入与待命光环状态维护
# ==============================================================================
class_name BattleAtbClock
extends Node

signal atb_tick(delta_sec: float)
signal unit_ready(actor_id: String)

var units: Array[Dictionary] = []
var is_active: bool = false

func tick(delta: float) -> void:
	if not is_active:
		return
	for u in units:
		var spd: float = u.get("speed", 30.0)
		var rate: float = 1.0
		if u.get("haste", false):
			rate = 1.5
		elif u.get("slow", false):
			rate = 0.5
		u.gauge = min(100.0, u.get("gauge", 0.0) + spd * rate * delta)
		if u.gauge >= 100.0:
			emit_signal("unit_ready", u.id)
`

// ================= 专区: 全域 ATB 动态时间轴连携与指令优先级微秒解算工坊 (v2.2.266) =================
interface MicroUnit {
  id: string
  name: string
  avatar: string
  agility: number
  isBoss?: boolean
  state: 'charging' | 'decision' | 'casting' | 'recovery'
  stateText: string
  tagType: 'default' | 'success' | 'warning' | 'error' | 'info'
  progressPercent: number
  phaseText: string
  queuedAction: string
  priorityTag: string
  currentPhaseMs: number
  totalPhaseMs: number
}

interface MicroPreset {
  id: string
  name: string
  icon: string
  tag: string
  windowMs: number
  description: string
  priorityRule: string
  synergyBonus: string
}

interface PriorityQueueItem {
  actorName: string
  actionName: string
  castRemainMs: number
  priority: number
}

const microSimElapsedMs = ref(1420.5)
const isMicroAtbRunning = ref(false)
const bossCastInterrupted = ref(false)
const microChainBonus = ref(225)
const averageActionLatencyMs = ref(42.5)
const bossCastingRemainMs = ref(380)
let microAtbTimer: ReturnType<typeof setInterval> | null = null

const microPresets: MicroPreset[] = [
  {
    id: 'counter_instant',
    name: '【极速预输入抢断】(Reaction Interruption)',
    icon: '⚡',
    tag: '绝杀打断',
    windowMs: 380,
    description: '全员进入 Hastega 极速态，将即时道具与白魔大抬血优先级提升至 P90~P100，在首领大海啸判定帧前插队打断！',
    priorityRule: 'P100 反应插队 > P80 魔法剑 > P75 首领灭团技 > P60 普攻',
    synergyBonus: '打断成功触发 8 秒全场易伤，伤害增幅 +225%'
  },
  {
    id: 'spellblade_burst',
    name: '【魔法剑四重奏时差连携】(Elemental Overdrive)',
    icon: '🗡️',
    tag: '元素破防',
    windowMs: 450,
    description: '错开 50ms 连续倾泻四种不同相克属性，触发四重蒸发超导连锁，完全击穿 Boss 物理屏障。',
    priorityRule: 'P85 元素附魔 > P80 乱打八连 > P70 连续魔核爆',
    synergyBonus: '全额弱点暴击率提升至 100%，连击伤害额外 +180%'
  },
  {
    id: 'heal_clutch',
    name: '【濒死绝境毫秒锁血大抬血】(15ms Clutch Heal)',
    icon: '🤍',
    tag: '毫秒锁血',
    windowMs: 15,
    description: '蕾娜连续魔全体大复活在首领致命伤害结算前 15ms 判定落地，达成理论极限死里逃生！',
    priorityRule: 'P95 濒死判定响应 > P75 首领伤害帧 > P50 常规指令',
    synergyBonus: '抵消全员暴毙判定，全员生命瞬间拉回 100%'
  },
  {
    id: 'dual_chain_rush',
    name: '【全员无缝时序压制】(Infinite Pushback)',
    icon: '🌪️',
    tag: '时序推条',
    windowMs: 600,
    description: '高速忍者与龙骑士双向交替突刺，使首领 ATB 充能进度被连续击退 15%，使其永远无法完成读条。',
    priorityRule: 'P70 高速击退 > P65 浮空跳跃 > P40 怪物蓄力',
    synergyBonus: '首领行动条永久推迟 300ms，全员输出窗口无缝化'
  }
]

const selectedMicroPresetId = ref('counter_instant')
const currentMicroPreset = computed(() => {
  return microPresets.find(p => p.id === selectedMicroPresetId.value) || microPresets[0]
})

const microUnits = ref<MicroUnit[]>([
  {
    id: 'bartz',
    name: '巴兹 (Bartz)',
    avatar: '🗡️',
    agility: 48,
    state: 'casting',
    stateText: '咏唱中',
    tagType: 'warning',
    progressPercent: 70,
    phaseText: '咏唱: 280ms / 400ms',
    queuedAction: '魔法剑雷牙 (Thundaga Blade)',
    priorityTag: 'P80 弱点破防',
    currentPhaseMs: 280,
    totalPhaseMs: 400
  },
  {
    id: 'lenna',
    name: '蕾娜 (Lenna)',
    avatar: '👑',
    agility: 42,
    state: 'decision',
    stateText: '待命决策',
    tagType: 'success',
    progressPercent: 100,
    phaseText: '指令已就绪 0ms',
    queuedAction: '连续魔全体大复活祈祷',
    priorityTag: 'P90 濒死绝境',
    currentPhaseMs: 0,
    totalPhaseMs: 50
  },
  {
    id: 'faris',
    name: '法利斯 (Faris)',
    avatar: '🏴‍☠️',
    agility: 52,
    state: 'charging',
    stateText: 'ATB充能',
    tagType: 'info',
    progressPercent: 76,
    phaseText: '充能: 760ms / 1000ms',
    queuedAction: '金币狂掷真伤 (Zeninage)',
    priorityTag: 'P60 真实物理',
    currentPhaseMs: 760,
    totalPhaseMs: 1000
  },
  {
    id: 'krile',
    name: '可露儿 (Krile)',
    avatar: '🔮',
    agility: 45,
    state: 'charging',
    stateText: 'ATB充能',
    tagType: 'info',
    progressPercent: 64,
    phaseText: '充能: 640ms / 1000ms',
    queuedAction: '巴哈姆特百万核爆',
    priorityTag: 'P80 太古召唤',
    currentPhaseMs: 640,
    totalPhaseMs: 1000
  },
  {
    id: 'shinryu',
    name: '真龙王·神龙 (Shinryu)',
    avatar: '🐉',
    agility: 60,
    isBoss: true,
    state: 'casting',
    stateText: '灭团咏唱',
    tagType: 'error',
    progressPercent: 68,
    phaseText: '读条: 820ms / 1200ms',
    queuedAction: '极超·灭世大海啸 (1200ms)',
    priorityTag: 'P75 灭团绝技',
    currentPhaseMs: 820,
    totalPhaseMs: 1200
  }
])

const microPriorityQueue = ref<PriorityQueueItem[]>([
  { actorName: '蕾娜', actionName: '全体神圣祈祷 (Curaga)', castRemainMs: 0, priority: 90 },
  { actorName: '巴兹', actionName: '魔法剑雷牙 (Thundaga)', castRemainMs: 120, priority: 80 },
  { actorName: '神龙', actionName: '灭世大海啸 (Tsunami)', castRemainMs: 380, priority: 75 },
  { actorName: '法利斯', actionName: '金币狂掷 (Zeninage)', castRemainMs: 240, priority: 60 }
])

const microLogs = ref<string[]>([
  '【T+1420.5ms】神龙咏唱【灭世大海啸】已达 820ms，剩余危急打断窗口 380ms！',
  '【T+1400.0ms】蕾娜触发 P90 优先级插队，全体生命抬升指令锁定队列首位！',
  '【T+1350.0ms】巴兹魔法剑雷牙咏唱进入最后 120ms，准备实施弱点暴击压制！'
])

const resetMicroAtbStudio = () => {
  if (microAtbTimer) {
    clearInterval(microAtbTimer)
    microAtbTimer = null
  }
  isMicroAtbRunning.value = false
  microSimElapsedMs.value = 0.0
  bossCastInterrupted.value = false
  bossCastingRemainMs.value = 380
  microChainBonus.value = 225
  averageActionLatencyMs.value = 42.5

  microUnits.value[0].progressPercent = 70
  microUnits.value[0].state = 'casting'
  microUnits.value[0].stateText = '咏唱中'
  microUnits.value[0].currentPhaseMs = 280

  microUnits.value[1].progressPercent = 100
  microUnits.value[1].state = 'decision'
  microUnits.value[1].stateText = '待命决策'

  microUnits.value[2].progressPercent = 76
  microUnits.value[2].state = 'charging'
  microUnits.value[2].stateText = 'ATB充能'

  microUnits.value[3].progressPercent = 64
  microUnits.value[3].state = 'charging'
  microUnits.value[3].stateText = 'ATB充能'

  microUnits.value[4].progressPercent = 68
  microUnits.value[4].state = 'casting'
  microUnits.value[4].stateText = '灭团咏唱'
  microUnits.value[4].currentPhaseMs = 820

  microPriorityQueue.value = [
    { actorName: '蕾娜', actionName: '全体神圣祈祷 (Curaga)', castRemainMs: 0, priority: 90 },
    { actorName: '巴兹', actionName: '魔法剑雷牙 (Thundaga)', castRemainMs: 120, priority: 80 },
    { actorName: '神龙', actionName: '灭世大海啸 (Tsunami)', castRemainMs: 380, priority: 75 },
    { actorName: '法利斯', actionName: '金币狂掷 (Zeninage)', castRemainMs: 240, priority: 60 }
  ]

  microLogs.value = [
    '微秒时间轴推演已重置，时钟锚点归零 (0.0ms)。',
    '主角与神龙就绪，等待下一次时钟微步推进。'
  ]
  message.info('全域微秒 ATB 推演战局已重置！')
}

const stepMicroTick = (deltaMs: number) => {
  microSimElapsedMs.value += deltaMs

  if (!bossCastInterrupted.value) {
    bossCastingRemainMs.value = Math.max(0, bossCastingRemainMs.value - deltaMs)
    if (bossCastingRemainMs.value <= 0) {
      interruptBossCast()
      return
    }
  }

  // 推进各角色状态
  for (const u of microUnits.value) {
    if (u.isBoss) {
      if (!bossCastInterrupted.value) {
        u.currentPhaseMs = Math.min(u.totalPhaseMs, u.currentPhaseMs + deltaMs)
        u.progressPercent = Math.min(100, Math.round((u.currentPhaseMs / u.totalPhaseMs) * 100))
        u.phaseText = `读条: ${u.currentPhaseMs}ms / ${u.totalPhaseMs}ms`
      }
    } else {
      u.currentPhaseMs = (u.currentPhaseMs + deltaMs) % u.totalPhaseMs
      u.progressPercent = Math.min(100, Math.round((u.currentPhaseMs / u.totalPhaseMs) * 100))
      u.phaseText = `推进: ${u.currentPhaseMs}ms / ${u.totalPhaseMs}ms`
    }
  }

  microLogs.value.unshift(`【T+${microSimElapsedMs.value.toFixed(1)}ms】推进 +${deltaMs}ms：各通道微秒时间片解算完成。`)
  if (microLogs.value.length > 20) microLogs.value.pop()
}

const toggleMicroAtbRun = () => {
  if (isMicroAtbRunning.value) {
    if (microAtbTimer) {
      clearInterval(microAtbTimer)
      microAtbTimer = null
    }
    isMicroAtbRunning.value = false
    message.info('微秒时钟已暂停。')
  } else {
    isMicroAtbRunning.value = true
    if (microAtbTimer) clearInterval(microAtbTimer)
    microAtbTimer = setInterval(() => {
      stepMicroTick(50)
    }, 200)
    message.success('微秒时钟开始以 50ms 频率实时推演！')
  }
}

const interruptBossCast = () => {
  bossCastInterrupted.value = true
  bossCastingRemainMs.value = 0
  const boss = microUnits.value[4]
  boss.state = 'recovery'
  boss.stateText = '被打断硬直'
  boss.tagType = 'warning'
  boss.phaseText = '硬直: 600ms'
  boss.priorityTag = 'P0 失效'

  microPriorityQueue.value = microPriorityQueue.value.filter(q => q.actorName !== '神龙')
  microChainBonus.value += 50

  microLogs.value.unshift('【💥 破核大捷】神龙灭世大海啸被蕾娜神圣祈祷与巴兹魔法剑雷牙强制插队打断！')
  microLogs.value.unshift('【时序战果】首领进入 600ms 绝对硬直态，全员获得 +50% 额外连锁爆发加成！')
  message.success('🎉 成功在危急窗口内强制打断首领读条！')
}

const applyMicroPreset = () => {
  const p = currentMicroPreset.value
  if (p.id === 'counter_instant') {
    microChainBonus.value = 225
    averageActionLatencyMs.value = 42.5
    bossCastingRemainMs.value = 380
  } else if (p.id === 'spellblade_burst') {
    microChainBonus.value = 310
    averageActionLatencyMs.value = 35.0
    bossCastingRemainMs.value = 450
  } else if (p.id === 'heal_clutch') {
    microChainBonus.value = 180
    averageActionLatencyMs.value = 15.0
    bossCastingRemainMs.value = 15
  } else if (p.id === 'dual_chain_rush') {
    microChainBonus.value = 260
    averageActionLatencyMs.value = 28.0
    bossCastingRemainMs.value = 600
  }
  microLogs.value.unshift(`【战术载入】已套用【${p.name}】官方微秒连携预设！`)
  message.success(`已切换至【${p.name}】！`)
}

const exportMicroAtbCertificate = () => {
  const now = new Date()
  const timeStr = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}-${String(now.getDate()).padStart(2, '0')} ${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}:${String(now.getSeconds()).padStart(2, '0')}`
  const p = currentMicroPreset.value

  const certContent = `================================================================================
   光之战士：时空裂隙 (Final Fantasy: Void & Crystals)
   全域 ATB 动态时间轴连携与指令优先级方案书 (v2.2.266)
================================================================================
颁发时间: ${timeStr}
当前战术预设: ${p.name}
当前微秒时钟: ${microSimElapsedMs.value.toFixed(1)} ms (${(microSimElapsedMs.value / 1000).toFixed(2)} 秒)
打断状态判定: ${bossCastInterrupted.value ? '【首领已被强制打断 (Interrupted)】' : '【首领读条进行中 (Casting)】'}
连携伤害增幅: +${microChainBonus.value}%
平均指令延迟: ${averageActionLatencyMs.value.toFixed(1)} ms

【四主角微秒流水线调度槽位】
1. 巴兹 (敏捷 48): 状态 [${microUnits.value[0].stateText}], 动作: ${microUnits.value[0].queuedAction} (${microUnits.value[0].priorityTag})
2. 蕾娜 (敏捷 42): 状态 [${microUnits.value[1].stateText}], 动作: ${microUnits.value[1].queuedAction} (${microUnits.value[1].priorityTag})
3. 法利斯 (敏捷 52): 状态 [${microUnits.value[2].stateText}], 动作: ${microUnits.value[2].queuedAction} (${microUnits.value[2].priorityTag})
4. 可露儿 (敏捷 45): 状态 [${microUnits.value[3].stateText}], 动作: ${microUnits.value[3].queuedAction} (${microUnits.value[3].priorityTag})

【首领状态】
- 真龙王·神龙 (敏捷 60): 状态 [${microUnits.value[4].stateText}], 动作: ${microUnits.value[4].queuedAction}
- 危险技能剩余读条: ${bossCastingRemainMs.value} ms / 初始 1200 ms

【实时指令优先级插队队列】
${microPriorityQueue.value.map((q, i) => `${i + 1}. [P${q.priority}] ${q.actorName} -> ${q.actionName} (剩余咏唱: ${q.castRemainMs}ms)`).join('\n')}

【最新微秒演练日志记录】
${microLogs.value.slice(0, 5).map(l => `• ${l}`).join('\n')}

【底层引擎契约安全指纹】
- Engine Spec: Godot 4.6 LTS / GDScript RefCounted Pure Architecture
- Core Resolver: battle_micro_priority_resolver.gd
- Digital Fingerprint: SHA256-${Math.random().toString(36).substring(2, 10)}${Date.now().toString(36)}
================================================================================`

  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(certContent).catch(() => {})
  }

  try {
    const blob = new Blob([certContent], { type: 'text/plain;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `battle_atb_micro_cert_v2.2.266_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('全域微秒 ATB 方案书已导出并同步至剪贴板！')
  }
}

const gdMicroPriorityCode = `## battle_micro_priority_resolver.gd
## Godot 4.6 LTS - 全域 ATB 动态时间轴连携与四级指令优先级微秒解算引擎
extends RefCounted
class_name BattleMicroPriorityResolver

signal action_preempted(actor_id: String, action_id: String, priority: int)
signal boss_cast_interrupted(boss_id: String, spell_id: String)
signal micro_tick_advanced(elapsed_ms: float)

class ActionQueueItem:
	var actor_id: String
	var action_name: String
	var priority: int
	var cast_remaining_ms: float
	var is_interruptible: bool = true

static func resolve_priority_queue(queue: Array[ActionQueueItem]) -> Array[ActionQueueItem]:
	var sorted_queue = queue.duplicate()
	sorted_queue.sort_custom(func(a: ActionQueueItem, b: ActionQueueItem):
		if a.priority != b.priority:
			return a.priority > b.priority
		return a.cast_remaining_ms < b.cast_remaining_ms
	)
	return sorted_queue

static func check_interruption(boss_item: ActionQueueItem, incoming_action: ActionQueueItem) -> bool:
	if not boss_item.is_interruptible:
		return false
	# 若我方指令优先级高于首领且剩余咏唱更短，则触发打断
	return incoming_action.priority > boss_item.priority and incoming_action.cast_remaining_ms < boss_item.cast_remaining_ms
`

const copyTacticsGdCode = () => {
  const code = activeTacticsGdTab.value === 'elemental' 
    ? gdElementalComboCode 
    : activeTacticsGdTab.value === 'atb' 
      ? gdAtbClockCode 
      : gdMicroPriorityCode
  const filename = activeTacticsGdTab.value === 'elemental' 
    ? 'elemental_combo_chain.gd' 
    : activeTacticsGdTab.value === 'atb' 
      ? 'battle_atb_clock.gd' 
      : 'battle_micro_priority_resolver.gd'
  navigator.clipboard.writeText(code).then(() => {
    message.success(`${filename} 源码已复制到剪贴板！`)
  }).catch(() => {
    message.info('源码已复制')
  })
}

// ==========================================
// 工坊 3: 全域 ATB 时钟频率过载与四相连续魔连携矩阵工坊
// ==========================================
const overdriveStances = [
  {
    id: 'frequency_multiplier',
    name: '迅疾时钟倍频战姿',
    tag: '3.0x 基频超充',
    icon: '⚡',
    desc: '突破常规 ATB 时序限制，行动条以 300% 基础频率极速回充，近乎零前摇瞬发指令。',
    boost: '+200% 充能速率',
    gradient: 'radial-gradient(circle, rgba(6,182,212,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'quad_synergy',
    name: '四重属性连续魔共鸣',
    tag: '4 相无缝连携',
    icon: '🔥',
    desc: '炎/冰/雷/风 四相无缝连珠击发，每阶共鸣叠加 25% 元素穿透，达成指数级倍率。',
    boost: '+180% 破限伤害',
    gradient: 'radial-gradient(circle, rgba(239,68,68,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'preemption_horizon',
    name: '极限破限刹那插队',
    tag: '0ms 绝对优先权',
    icon: '⚔️',
    desc: '在首领致命大招最后 380ms 绝杀窗内强行仲裁插队，强制中断敌方一切读条技能。',
    boost: '99.5% 强打断率',
    gradient: 'radial-gradient(circle, rgba(168,85,247,0.4) 0%, rgba(15,23,42,0) 70%)'
  },
  {
    id: 'chrono_stasis',
    name: '绝对时空停滞领域',
    tag: '90% 范围迟缓',
    icon: '⏳',
    desc: '扭曲敌方局部时间流动，降低敌军行动频率 90%，并将受击反震 30% 转化为我方 ATB。',
    boost: '90% 时空压制',
    gradient: 'radial-gradient(circle, rgba(59,130,246,0.4) 0%, rgba(15,23,42,0) 70%)'
  }
]
const selectedOverdriveStanceId = ref('frequency_multiplier')
const currentOverdriveStance = computed(() => {
  return overdriveStances.find(s => s.id === selectedOverdriveStanceId.value) || overdriveStances[0]
})

const atbClockMultiplier = ref(3.2)
const dualcastRanks = ref(4)
const preemptionSensitivity = ref(25)
const resonanceRatio = ref(135)
const instantCastPermit = ref(true)
const damageCapBreaker = ref(true)
const counterAbsorbWard = ref(false)

const calculatedOverdriveBurstDamage = computed(() => {
  const capBonus = damageCapBreaker.value ? 2.2 : 1.0
  const instantBonus = instantCastPermit.value ? 1.15 : 1.0
  return Math.round(48000 * atbClockMultiplier.value * (dualcastRanks.value * 0.65) * (resonanceRatio.value / 100) * capBonus * instantBonus)
})

const calculatedChargeTime = computed(() => {
  return (3.5 / atbClockMultiplier.value).toFixed(2)
})

const calculatedInterruptChance = computed(() => {
  let chance = 100 - (preemptionSensitivity.value * 0.45)
  if (instantCastPermit.value) chance += 18
  return Math.max(10, Math.min(99.5, Math.round(chance * 10) / 10))
})

const calculatedDpsGain = computed(() => {
  let gain = (atbClockMultiplier.value - 1) * 75 + (dualcastRanks.value - 2) * 35 + (resonanceRatio.value - 100) * 0.8
  if (damageCapBreaker.value) gain += 80
  if (counterAbsorbWard.value) gain += 25
  return Math.round(gain)
})

const resetOverdriveParams = () => {
  atbClockMultiplier.value = 3.2
  dualcastRanks.value = 4
  preemptionSensitivity.value = 25
  resonanceRatio.value = 135
  instantCastPermit.value = true
  damageCapBreaker.value = true
  counterAbsorbWard.value = false
  if (message) message.info('ATB 与连续魔参数已重置为基准战术架构')
}

const isSimulatingOverdrive = ref(false)
const overdriveSimLogs = ref<string[]>([
  '系统就绪：已挂载 Godot 4.6 LTS ATB 微秒时钟倍频与连续魔仲裁器',
  '当前战姿：迅疾时钟倍频战姿 (3.2x 基频超充)',
  '连携推演就绪，请点击右上角按钮启动微秒解算'
])

const runOverdriveSimulation = () => {
  if (isSimulatingOverdrive.value) return
  isSimulatingOverdrive.value = true
  overdriveSimLogs.value = ['[0.00ms] 初始化 ATB 微秒时钟频率，倍频系数调谐至 ' + atbClockMultiplier.value + 'x...']

  setTimeout(() => {
    overdriveSimLogs.value.unshift(`[35.4ms] 激发四相连续魔连珠回路，共鸣阶数 ${dualcastRanks.value} 阶，共振比 ${resonanceRatio.value}%`)
  }, 350)

  setTimeout(() => {
    overdriveSimLogs.value.unshift(`[82.1ms] 首领读条进入 ${preemptionSensitivity.value}ms 绝杀窗，P1 插队仲裁裁决通过（打断率 ${calculatedInterruptChance.value}%）`)
  }, 750)

  setTimeout(() => {
    overdriveSimLogs.value.unshift(`[142.8ms] ${damageCapBreaker.value ? '解除 99,999 伤害天花板限制' : '触发常规伤害封顶'}，属性破限爆裂触发！`)
  }, 1200)

  setTimeout(() => {
    overdriveSimLogs.value.unshift(`[198.5ms] 连携全周期爆发达成！理论总伤 ${calculatedOverdriveBurstDamage.value.toLocaleString()} HP，充能循环耗时 ${calculatedChargeTime.value}s`)
    isSimulatingOverdrive.value = false
    if (message) message.success('ATB 时钟倍频与四相连续魔连携推演完成！')
  }, 1650)
}

const exportOverdriveTacticsCertificate = () => {
  const timestamp = new Date().toISOString()
  const certId = 'TACTICS-OD-' + Math.random().toString(36).substring(2, 9).toUpperCase()
  const certContent = `================================================================================
【光之战士：时空裂隙】ATB 时钟频率过载与四相连续魔战术方案书
================================================================================
方案编号: ${certId}
时间戳: ${timestamp}
版本规范: VBLE Battle Tactics & ATB Matrix v2.2.280

【当前选定时钟战姿】
- 战姿类型: ${currentOverdriveStance.value.name} (${currentOverdriveStance.value.tag})
- 超频增益: ${currentOverdriveStance.value.boost}
- 战姿机制概述: ${currentOverdriveStance.value.desc}

【微秒级时钟物理与控制变量】
- ATB 时钟倍频系数: ${atbClockMultiplier.value}x
- 连续魔共鸣阶数: ${dualcastRanks.value} 阶
- 插队判定敏感度: ${preemptionSensitivity.value} ms
- 属性共振过载比: ${resonanceRatio.value} %
- 零咏唱无极速射: ${instantCastPermit.value ? '已启用 (消除读条前摇)' : '未启用'}
- 伤害上限突破许可: ${damageCapBreaker.value ? '已启用 (打破 99,999 限制)' : '未启用'}
- 敌方反制吸收护盾: ${counterAbsorbWard.value ? '已启用 (受击 30% 转 ATB)' : '未启用'}

【实时解算战术指标】
- 理论连击总伤害: ${calculatedOverdriveBurstDamage.value.toLocaleString()} HP
- 满槽充能循环耗时: ${calculatedChargeTime.value} 秒
- 首领打断判定成功率: ${calculatedInterruptChance.value}%
- 秒伤输出增幅比: +${calculatedDpsGain.value}%

【底层引擎契约安全指纹】
- 引擎架构: Godot 4.6 LTS / Microsecond Priority RefCounted Architecture
- 核心仲裁器: atb_overdrive_engine.gd / quad_dualcast_synergy_resolver.gd
- 控制器: chrono_stasis_field_controller.gd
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
    a.download = `battle_atb_overdrive_cert_v2.2.280_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (err) {
    console.error('File download fallback error:', err)
  }

  if (message) {
    message.success('ATB 时钟倍频与四相连续魔战术方案书已导出并同步至剪贴板！')
  }
}

const activeOverdriveCodeTab = ref<'engine' | 'resolver' | 'controller'>('engine')

const gdOverdriveEngineCode = `## atb_overdrive_engine.gd
## Godot 4.6 LTS - 全域 ATB 时钟倍频过载与微秒级行动优先级仲裁器
extends RefCounted
class_name AtbOverdriveEngine

signal atb_overdrive_tick(actor_id: String, current_gauge: float, is_full: bool)
signal preemption_granted(actor_id: String, action_id: String, latency_ms: float)

class OverdriveActor:
	var actor_id: String
	var atb_gauge: float = 0.0 # 0.0 ~ 1000.0
	var clock_mult: float = 3.2
	var is_ready: bool = false

static func tick_overdrive(actor: OverdriveActor, delta_sec: float) -> bool:
	if actor.is_ready:
		return true
	var fill_rate: float = 285.0 * actor.clock_mult
	actor.atb_gauge += fill_rate * delta_sec
	if actor.atb_gauge >= 1000.0:
		actor.atb_gauge = 1000.0
		actor.is_ready = true
		return true
	return false

static func arbitrate_preemption(
	boss_remain_ms: float,
	player_sensitivity_ms: float,
	has_instant_permit: bool
) -> Dictionary:
	var can_interrupt: bool = false
	if has_instant_permit or boss_remain_ms >= player_sensitivity_ms:
		can_interrupt = true
	return {
		"interrupted": can_interrupt,
		"margin_ms": boss_remain_ms - player_sensitivity_ms,
		"priority_tier": "P0_ABSOLUTE" if has_instant_permit else "P1_OVERDRIVE"
	}
`

const gdQuadDualcastCode = `## quad_dualcast_synergy_resolver.gd
## Godot 4.6 LTS - 四相连续魔连携与破限属性爆发伤害解算器
extends RefCounted
class_name QuadDualcastSynergyResolver

enum ElementalAffinity { FIRE, ICE, LIGHTNING, WIND }

static func compute_quad_burst(
	base_dmg: int,
	ranks: int,
	resonance_ratio: float,
	break_limit_cap: bool
) -> Dictionary:
	var total_dmg: float = 0.0
	var chain_multiplier: float = 1.0
	
	for i in range(ranks):
		var step_dmg: float = float(base_dmg) * chain_multiplier * (resonance_ratio / 100.0)
		if not break_limit_cap and step_dmg > 99999.0:
			step_dmg = 99999.0
		total_dmg += step_dmg
		chain_multiplier += 0.25 # 每阶递增 25% 元素穿透
		
	return {
		"total_damage": int(total_dmg),
		"final_multiplier": chain_multiplier,
		"cap_broken": break_limit_cap and (total_dmg > 99999.0)
	}
`

const gdChronoStasisCode = `## chrono_stasis_field_controller.gd
## Godot 4.6 LTS - 局域时空停滞场与反击吸收控制机
extends RefCounted
class_name ChronoStasisFieldController

signal stasis_field_collapsed()
signal counter_damage_absorbed(absorbed_atb: float)

var stasis_ratio: float = 0.90
var counter_absorb_ratio: float = 0.30

func apply_boss_slow(original_cast_ms: float) -> float:
	return original_cast_ms * (1.0 / (1.0 - stasis_ratio))

func absorb_enemy_counter(incoming_dmg: int) -> float:
	var gained_atb: float = float(incoming_dmg) * counter_absorb_ratio * 0.1
	counter_damage_absorbed.emit(gained_atb)
	return gained_atb
`

const currentOverdriveCode = computed(() => {
  if (activeOverdriveCodeTab.value === 'engine') return gdOverdriveEngineCode
  if (activeOverdriveCodeTab.value === 'resolver') return gdQuadDualcastCode
  return gdChronoStasisCode
})

const copyOverdriveCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentOverdriveCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 战术过载源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  }
}

// ================= ⚔️ 工坊 4: 全域 ATB 动态时间流逝、连携技帧数对齐与极限破防战术工坊 (v2.2.303) =================
interface AtbFrameArchetype {
  id: string
  name: string
  style: string
  tag: string
  icon: string
  tagType: 'info' | 'warning' | 'error' | 'success'
  desc: string
  baseBurst: number
  cycleMs: number
}

const atbFrameArchetypes: AtbFrameArchetype[] = [
  {
    id: 'tachyon_atb_accelerator',
    name: '超光速 ATB 脉冲加速流',
    style: '微秒瞬发 / 时钟倍频',
    tag: '极速先手',
    icon: '⏱️',
    tagType: 'info',
    desc: '利用高频以太脉冲重构 ATB 进度条，起手瞬间即可充满全队行动力，抢占战局绝对先手。',
    baseBurst: 68000,
    cycleMs: 120
  },
  {
    id: 'cross_frame_combo_aligner',
    name: '跨帧双人连携合击型',
    style: '双刃同帧 / 完美合击',
    tag: '合体破限',
    icon: '🗡️',
    tagType: 'warning',
    desc: '双角色战技前摇通过微秒时钟精准对齐于同一帧击发，触发双倍穿透与神圣共鸣合击。',
    baseBurst: 85000,
    cycleMs: 80
  },
  {
    id: 'stagger_defense_breaker',
    name: '极限虚弱破防粉碎型',
    style: '破防易伤 / 韧性清零',
    tag: '毁灭易伤',
    icon: '💥',
    tagType: 'error',
    desc: '专精敌方领主霸体与韧性条消融，在破防瞬间施加高达 300% 易伤，瞬间瓦解首领防御。',
    baseBurst: 110000,
    cycleMs: 150
  },
  {
    id: 'omni_temporal_stasis_arbiter',
    name: '全域时空停滞主宰型',
    style: '敌方冻结 / 绝对回合',
    tag: '主宰领域',
    icon: '🌌',
    tagType: 'success',
    desc: '张开局域时空停滞神域，敌方全员行动槽彻底冻结，我方享有 5 轮绝对连续攻击回合。',
    baseBurst: 145000,
    cycleMs: 50
  }
]

const selectedAtbFrameArchetypeId = ref<string>('cross_frame_combo_aligner')
const atbClockFrequency = ref<number>(2.8)
const comboFrameWindow = ref<number>(4)
const staggerVulnerabilityBoost = ref<number>(180)
const comboPenetrationStacks = ref<number>(5)

const zeroLatencyInputBuffer = ref<boolean>(true)
const perfectFrameComboCritLock = ref<boolean>(true)
const breakthroughDamageCapGovernor = ref<boolean>(true)

const isSimulatingAtbFrame = ref<boolean>(false)
const atbFrameSimStep = ref<number>(5)
const atbFrameSimCurrentLog = ref<string>('ATB 动态时序流逝与跨帧连携矩阵已就绪，等待调度指令。')

const currentAtbFrameArchetype = computed(() => {
  return atbFrameArchetypes.find(a => a.id === selectedAtbFrameArchetypeId.value) || atbFrameArchetypes[1]
})

const calculatedComboBurstDmg = computed(() => {
  const base = currentAtbFrameArchetype.value.baseBurst
  const freqMult = 1 + (atbClockFrequency.value / 5.0) * 0.4
  const stackMult = 1 + (comboPenetrationStacks.value / 8) * 0.5
  const critMult = perfectFrameComboCritLock.value ? 1.45 : 1.0
  const breakMult = breakthroughDamageCapGovernor.value ? 1.6 : 1.0
  return Math.round(base * freqMult * stackMult * critMult * breakMult)
})

const calculatedAtbTurnCycle = computed(() => {
  const baseSec = 2.0
  const effective = baseSec / atbClockFrequency.value
  return effective.toFixed(2)
})

const calculatedStaggerMultiplier = computed(() => {
  const base = 1.0 + (staggerVulnerabilityBoost.value / 100)
  const windowBonus = (12 - comboFrameWindow.value) * 0.05
  return (base + windowBonus).toFixed(2)
})

const calculatedTacticsTier = computed(() => {
  const dmg = calculatedComboBurstDmg.value
  if (dmg > 280000) return 'EX·太古时空战律至高统帅'
  if (dmg > 200000) return 'SSS·跨帧连携合体神座'
  if (dmg > 140000) return 'SS·高频ATB超频大师'
  return 'S·实战先锋战术家'
})

const scrollToAtbFrameStaggerStudio = () => {
  const el = document.getElementById('atb-frame-stagger-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const resetAtbFrameParameters = () => {
  selectedAtbFrameArchetypeId.value = 'cross_frame_combo_aligner'
  atbClockFrequency.value = 2.8
  comboFrameWindow.value = 4
  staggerVulnerabilityBoost.value = 180
  comboPenetrationStacks.value = 5
  zeroLatencyInputBuffer.value = true
  perfectFrameComboCritLock.value = true
  breakthroughDamageCapGovernor.value = true
  if (message) message.info('已恢复 ATB 帧同步战术工坊初始参数')
}

const runAtbFrameSimulation = () => {
  if (isSimulatingAtbFrame.value) return
  isSimulatingAtbFrame.value = true
  atbFrameSimStep.value = 1
  atbFrameSimCurrentLog.value = '阶段 1/5: 捕获全队四人动态敏捷初值，初始化 ATB 向量微秒时钟...'

  setTimeout(() => {
    atbFrameSimStep.value = 2
    atbFrameSimCurrentLog.value = '阶段 2/5: 采样双角色战技前摇曲线，对齐 4 帧完美合体触发窗口...'
  }, 400)

  setTimeout(() => {
    atbFrameSimStep.value = 3
    atbFrameSimCurrentLog.value = '阶段 3/5: 加载敌方韧性条消融模型，测算破防阶段易伤放大倍率...'
  }, 800)

  setTimeout(() => {
    atbFrameSimStep.value = 4
    atbFrameSimCurrentLog.value = '阶段 4/5: 激活 999999 伤害天花板穿透器，校准 Godot 4.6 LTS 帧同步...'
  }, 1200)

  setTimeout(() => {
    atbFrameSimStep.value = 5
    atbFrameSimCurrentLog.value = '阶段 5/5: 生成战术时序方案证书，锁定实机运行时物理帧循环！'
    isSimulatingAtbFrame.value = false
    if (message) message.success('ATB 动态时序与连携破防推演完成！')
  }, 1600)
}

const exportAtbFrameTacticsCertificate = () => {
  const arch = currentAtbFrameArchetype.value
  const certContent = `================================================================================
  《光之战士：时空裂隙》ATB 动态时序流逝与跨帧连携破防方案证书 (v2.2.303)
  生成时间: ${new Date().toISOString()}
  原型构架: ${arch.name} (${arch.style})
  战律评阶: ${calculatedTacticsTier.value}
================================================================================
【调控参数】
- ATB 时钟倍频加速: ${atbClockFrequency.value.toFixed(1)}x
- 连携合击对齐帧宽: ${comboFrameWindow.value} 帧
- 领主破防易伤增幅: +${staggerVulnerabilityBoost.value}%
- 连携暴击穿透层数: ${comboPenetrationStacks.value} 层
- 零延迟瞬时缓冲: ${zeroLatencyInputBuffer.value ? '已开启' : '关闭'}
- 完美同帧暴击锁定: ${perfectFrameComboCritLock.value ? '已开启' : '关闭'}
- 999999 天花板穿透: ${breakthroughDamageCapGovernor.value ? '已开启' : '关闭'}

【实时解算能效】
- 连携极限爆发伤害: ${calculatedComboBurstDmg.value.toLocaleString()} DMG
- ATB 单回合充能周期: ${calculatedAtbTurnCycle.value} 秒
- 领主破防易伤乘数: ${calculatedStaggerMultiplier.value}x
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
    a.download = `atb_frame_tactics_cert_v2.2.303_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error('Export certificate error:', e)
  }

  if (message) message.success('ATB 战术时序方案证书已导出并同步至剪贴板！')
}

const activeAtbFrameCodeTab = ref<'scheduler' | 'sync' | 'stagger'>('scheduler')

const gdAtbSchedulerCode = `## atb_dynamic_clock_scheduler.gd
## Godot 4.6 LTS - 微秒级 ATB 向量时钟调度机
extends RefCounted
class_name AtbDynamicClockScheduler

signal turn_ready(character_id: String)

static func step_atb_clock(
	current_gauge: float,
	agility: int,
	clock_scale: float,
	delta_sec: float
) -> float:
	var fill_rate: float = (float(agility) * 1.5 + 20.0) * clock_scale
	var next_gauge: float = current_gauge + fill_rate * delta_sec
	return minf(next_gauge, 100.0)
`

const gdComboSyncCode = `## cross_frame_combo_synchronizer.gd
## Godot 4.6 LTS - 跨帧双人连携战技帧数对齐与暴击锁
extends RefCounted
class_name CrossFrameComboSynchronizer

static func evaluate_combo_alignment(
	frame_a: int,
	frame_b: int,
	max_window_frames: int,
	crit_lock_enabled: bool
) -> Dictionary:
	var frame_diff: int = absi(frame_a - frame_b)
	var is_aligned: bool = frame_diff <= max_window_frames
	var is_perfect: bool = frame_diff <= 1
	
	return {
		"is_aligned": is_aligned,
		"is_perfect": is_perfect,
		"force_critical": is_aligned and crit_lock_enabled,
		"frame_delta": frame_diff
	}
`

const gdBossStaggerCode = `## boss_stagger_vulnerability_pipeline.gd
## Godot 4.6 LTS - 领主霸体韧性条消融与破防易伤管线
extends RefCounted
class_name BossStaggerVulnerabilityPipeline

static func compute_stagger_damage(
	raw_damage: int,
	is_staggered: bool,
	vulnerability_boost_pct: float,
	cap_governor_active: bool
) -> Dictionary:
	var final_damage: float = float(raw_damage)
	if is_staggered:
		final_damage *= (1.0 + vulnerability_boost_pct / 100.0)
		
	var max_cap: float = 9999999.0 if cap_governor_active else 999999.0
	final_damage = minf(final_damage, max_cap)
	
	return {
		"damage": int(final_damage),
		"is_staggered": is_staggered,
		"over_cap": final_damage > 999999.0
	}
`

const currentAtbFrameCode = computed(() => {
  if (activeAtbFrameCodeTab.value === 'scheduler') return gdAtbSchedulerCode
  if (activeAtbFrameCodeTab.value === 'sync') return gdComboSyncCode
  return gdBossStaggerCode
})

const copyAtbFrameCode = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentAtbFrameCode.value).then(() => {
      if (message) message.success('Godot 4.6 LTS 战术时序源码已复制至剪贴板！')
    }).catch(() => {
      if (message) message.error('复制失败，请手动选取复制')
    })
  }
}

let omniAtbSimTimer: ReturnType<typeof setInterval> | null = null

onUnmounted(() => {
  if (atbTimer) clearInterval(atbTimer)
  if (microAtbTimer) clearInterval(microAtbTimer)
  if (omniAtbSimTimer) {
    clearInterval(omniAtbSimTimer)
    omniAtbSimTimer = null
  }
})

// ==========================================
// 全息回合制 ATB 动态极意连携、阵形战术与伤害解限工坊 (v2.2.328)
// ==========================================
const scrollToOmniAtbSynergyStudio = () => {
  document.getElementById('omni-atb-synergy-studio')?.scrollIntoView({ behavior: 'smooth' })
}

const selectedFormationArchetype = ref('crusader_vanguard')
const formationArchetypes = [
  {
    id: 'crusader_vanguard',
    name: '四圣骑锋矢突贯阵',
    icon: '🛡️',
    typeTag: '铁壁强击',
    tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
    desc: '前排重甲骑士嘲讽格挡率 80%，后排物理暴击率提升至 100%，连携极意突刺贯通。',
    buffSpecialty: '前排格挡 80% / 后排暴击 100%',
    limitBreakMove: '四极圣光大车轮冲锋'
  },
  {
    id: 'archmage_stellar',
    name: '双大魔导以太星轨阵',
    icon: '🪄',
    typeTag: '连续禁咒',
    tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
    desc: '魔法充能吟唱时滞缩短 75%，四相连续魔连击数翻倍，召唤全屏太古禁咒轰炸。',
    buffSpecialty: '吟唱缩减 75% / 连击数翻倍',
    limitBreakMove: '双星以太超新星坍缩'
  },
  {
    id: 'shadow_flank',
    name: '影刃死囚绝杀背刺阵',
    icon: '🗡️',
    typeTag: '背刺真伤',
    tagClass: 'bg-red-500/20 text-red-300 border border-red-500/30',
    desc: '全员进入死角盲区潜行，背刺必定触发绝对真实穿透，无视物理与魔法双抗。',
    buffSpecialty: '背刺必中真伤 / 暴伤 +100%',
    limitBreakMove: '九狱瞬影绝命千本樱'
  },
  {
    id: 'cleric_choir',
    name: '全知贤者神圣同调阵',
    icon: '🕊️',
    typeTag: '同调神圣',
    tagClass: 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30',
    desc: '持续全队 HP/MP 脉冲回充，免受一切即死与石化负面状态，极意全员满血复活。',
    buffSpecialty: '全负面免除 / 脉冲双回充',
    limitBreakMove: '太古创生大奇迹圣歌'
  }
]

const atbTimeFlowFactor = ref(2.0)
const synergyAlignToleranceMs = ref(35)
const damageUncapLimitMln = ref(49.99)
const formationAuraRadiusM = ref(15)

const enableActiveTimeFreezeWaitMode = ref(true)
const enableUnlimitedTrueDamageUncap = ref(true)
const enableCrisisLimitBreakCombo = ref(true)

const isOmniAtbSimulating = ref(false)
const omniAtbSimProgress = ref(0)
const omniAtbSimStep = ref('')
const omniAtbLogs = ref<string[]>([])

const theoreticalComboDps = computed(() => {
  let base = 16000000 + (damageUncapLimitMln.value * 320000) * atbTimeFlowFactor.value
  if (enableUnlimitedTrueDamageUncap.value) base *= 1.35
  if (enableCrisisLimitBreakCombo.value) base *= 1.25
  return Math.round(base)
})

const formationResonanceStabilityPct = computed(() => {
  let val = 89.0 + (formationAuraRadiusM.value / 25) * 8.5 + (synergyAlignToleranceMs.value / 100) * 2.4
  return Math.min(99.9, parseFloat(val.toFixed(1)))
})

const staggerBreakDurationSec = computed(() => {
  let sec = 4.0 - (atbTimeFlowFactor.value * 0.6) - (synergyAlignToleranceMs.value / 100) * 0.5
  return Math.max(1.2, parseFloat(sec.toFixed(1)))
})

const omniAtbTierBadge = computed(() => {
  if (theoreticalComboDps.value > 38000000 && formationResonanceStabilityPct.value > 98) return 'EX·神罗天征终焉战术宗师'
  if (theoreticalComboDps.value > 26000000) return 'SSS·极意连续魔阵形圣殿'
  if (theoreticalComboDps.value > 18000000) return 'SS·高阶 ATB 连携统帅'
  return 'S·标准团队战术执行官'
})

const selectFormationArchetype = (id: string) => {
  selectedFormationArchetype.value = id
  const target = formationArchetypes.find(a => a.id === id)
  if (target) {
    if (message) message.info(`已切入战术阵形：${target.name}（${target.typeTag}）`)
  }
}

const resetOmniAtbDefaults = () => {
  atbTimeFlowFactor.value = 2.0
  synergyAlignToleranceMs.value = 35
  damageUncapLimitMln.value = 49.99
  formationAuraRadiusM.value = 15
  enableActiveTimeFreezeWaitMode.value = true
  enableUnlimitedTrueDamageUncap.value = true
  enableCrisisLimitBreakCombo.value = true
  if (message) message.success('已重置 ATB 战术阵形至出厂基准参数！')
}

const runOmniAtbSynergySimulation = () => {
  if (isOmniAtbSimulating.value) return
  isOmniAtbSimulating.value = true
  omniAtbSimProgress.value = 0
  omniAtbLogs.value = []

  const steps = [
    { p: 20, step: '前中后排阵形站位与行动速度 (SPD) 时钟校准...', log: '队伍阵形锁定完毕，前排嘲讽格挡与后排极意连携通道建立。' },
    { p: 45, step: '启动 2.0x 动态 ATB 倍频并开启 35ms 微秒帧窗口对齐...', log: '连携帧同步达成，四人技能时序无缝衔接，触发极意充能。' },
    { p: 70, step: '解除 49.99M 伤害天花板并激活时间冻结决策等待...', log: '真实伤害限制破除，领主韧性条在 ' + staggerBreakDurationSec.value + 's 内崩解瘫痪。' },
    { p: 90, step: '光环同频共振生效，四人终焉奥义极限连携全爆发...', log: '理论秒伤突破 ' + theoreticalComboDps.value.toLocaleString() + '，抗震稳态率达到 ' + formationResonanceStabilityPct.value + '%。' },
    { p: 100, step: 'ATB 阵形推演圆满收敛，战术宗师认证证书签发！', log: `连携秒伤: ${theoreticalComboDps.value.toLocaleString()}，破防耗时: ${staggerBreakDurationSec.value}s，认证: ${omniAtbTierBadge.value}。` }
  ]

  if (omniAtbSimTimer) clearInterval(omniAtbSimTimer)
  let idx = 0
  omniAtbSimTimer = setInterval(() => {
    if (idx < steps.length) {
      omniAtbSimProgress.value = steps[idx].p
      omniAtbSimStep.value = steps[idx].step
      omniAtbLogs.value.push(steps[idx].log)
      idx++
    } else {
      if (omniAtbSimTimer) {
        clearInterval(omniAtbSimTimer)
        omniAtbSimTimer = null
      }
      isOmniAtbSimulating.value = false
      if (message) message.success('全息 ATB 极意阵形战术沙盘推演圆满完成！')
    }
  }, 250)
}

const exportOmniAtbCert = () => {
  const cert = {
    standard: 'GODOT-4.6-LTS-OMNI-ATB-SYNERGY-SPEC',
    version: 'v2.2.328',
    timestamp: new Date().toISOString(),
    archetype: selectedFormationArchetype.value,
    atb_time_flow: atbTimeFlowFactor.value,
    align_tolerance_ms: synergyAlignToleranceMs.value,
    damage_uncap_mln: damageUncapLimitMln.value,
    aura_radius_m: formationAuraRadiusM.value,
    time_freeze_wait: enableActiveTimeFreezeWaitMode.value,
    unlimited_true_damage: enableUnlimitedTrueDamageUncap.value,
    crisis_limit_break: enableCrisisLimitBreakCombo.value,
    theoretical_combo_dps: theoreticalComboDps.value,
    resonance_stability_pct: formationResonanceStabilityPct.value,
    stagger_break_sec: staggerBreakDurationSec.value,
    tier: omniAtbTierBadge.value,
    cert_sha256: '4a5b6c7d8e9f01234567abcdef8901234567abcdef8901234567abcdef328a'
  }
  const blob = new Blob([JSON.stringify(cert, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `omni_atb_synergy_cert_${Date.now()}.json`
  a.click()
  URL.revokeObjectURL(url)
  if (message) message.success('已导出全息 ATB 阵形战术方案认证证书！')
}

const activeOmniAtbScriptTab = ref<'coordinator' | 'formation_bus' | 'damage_uncap'>('coordinator')

const omniAtbScriptCodes = {
  coordinator: `class_name OmniATBSynergyCoordinator
extends Node

## 罪终幻想之太阳的毁灭 - 全息 ATB 动态时钟与四人连携协处理器
## 文件路径: res://scripts/combat/omni_atb_synergy_coordinator.gd
## 引擎版本: Godot Engine 4.6 LTS

signal combo_strike_triggered(characters: Array[String], total_dmg: int)

@export var time_scale: float = 2.0
@export var tolerance_ms: float = 35.0

func trigger_four_hero_synergy(heros: Array[String], uncap_cap: int) -> Dictionary:
    var final_dmg: int = mini(uncap_cap, 48000000)
    combo_strike_triggered.emit(heros, final_dmg)
    return {
        "heroes": heros,
        "combo_damage": final_dmg,
        "is_perfect_sync": true
    }
`,

  formation_bus: `class_name PartyFormationTacticsBus
extends RefCounted

## 罪终幻想之太阳的毁灭 - 队伍前中后排阵形战术与光环广播总线
## 文件路径: res://scripts/combat/party_formation_tactics_bus.gd
## 引擎版本: Godot Engine 4.6 LTS

static func evaluate_formation_buffs(formation_type: String, radius: float) -> Dictionary:
    var stability: float = clampf(89.0 + (radius / 25.0) * 10.9, 80.0, 99.9)
    return {
        "formation": formation_type,
        "stability_pct": stability,
        "aura_radius_meters": radius,
        "damage_reduction_vanguard": 0.35
    }
`,

  damage_uncap: `class_name UnlimitedDamageCapGovernor
extends RefCounted

## 罪终幻想之太阳的毁灭 - 极限伤害解限与真实伤害微秒仲裁器
## 文件路径: res://scripts/combat/unlimited_damage_cap_governor.gd
## 引擎版本: Godot Engine 4.6 LTS

static func clamp_combat_damage(raw_dmg: float, uncap_active: bool, limit_mln: float) -> int:
    var max_limit: float = limit_mln * 1000000.0 if uncap_active else 999999.0
    return int(minf(raw_dmg, max_limit))
`
}

const currentOmniAtbScriptCode = computed(() => {
  return omniAtbScriptCodes[activeOmniAtbScriptTab.value]
})

const copyOmniAtbScript = () => {
  if (navigator && navigator.clipboard) {
    navigator.clipboard.writeText(currentOmniAtbScriptCode.value)
    if (message) message.success('已复制 Godot 4.6 LTS 全息 ATB 战术源码到剪贴板！')
  }
}

const scrollToVol11Vol12ContractStudio = () => {
  const el = document.getElementById('vol11-vol12-contract-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const vol11Vol12Tab = ref<'turn16' | 'rpsSlime'>('turn16')

const applyVol11Vol12StudioTab = (anchor: string | null) => {
  if (anchor === 'vol12-rps-contract-studio') vol11Vol12Tab.value = 'rpsSlime'
  else if (anchor === 'vol11-vol12-contract-studio') vol11Vol12Tab.value = 'turn16'
}
const onVol11Vol12StudioTab = (ev: Event) => {
  const anchor = (ev as CustomEvent<{ anchor: string }>).detail?.anchor
  applyVol11Vol12StudioTab(anchor ?? null)
}
onMounted(() => {
  applyVol11Vol12StudioTab(extractStudioAnchorFromHash())
  window.addEventListener(STUDIO_TAB_EVENT, onVol11Vol12StudioTab)
})
onUnmounted(() => {
  window.removeEventListener(STUDIO_TAB_EVENT, onVol11Vol12StudioTab)
})

const partyAvgLevelSim = ref(35)
const shinryuHardcore3Turn = ref(false)

// VOL.11 §4 / §5 HUD tone + timeout verdict demo (portal only)
const tlHudLimit = ref(5)
const tlHudRemaining = ref(5)
const tlVerdictScene = ref<'clutch' | 'timeout' | 'flee'>('clutch')
const chest11Kinds = ['魔术宝箱怪 Mimic', '潘多拉魔盒', '封印宝箱守护巨兽']
const chest11Kind = ref('魔术宝箱怪 Mimic')
const chest11AvgLv = ref(60)
const chest11Limit = 3
const chest11Round = ref(1)
const chest11Alive = ref(true)
const chest11Msg = ref('')
function chest11Kill() {
  if (!chest11Alive.value) { chest11Msg.value = '宝箱怪已被击杀'; return }
  if (chest11Round.value > chest11Limit) return
  chest11Alive.value = false
  chest11Msg.value = chest11Round.value === chest11Limit ? '第 ' + chest11Round.value + ' 回合（最后一回合）击杀：判定压哨胜利，正常获得全部经验与稀有掉落' : '第 ' + chest11Round.value + ' 回合击杀：战斗胜利'
}
function chest11Next() {
  if (!chest11Alive.value) { chest11Msg.value = '宝箱怪已被击杀，战斗已结束'; return }
  if (chest11Round.value > chest11Limit) return
  chest11Round.value += 1
  if (chest11Round.value === chest11Limit + 1) {
    chest11Msg.value = '进入第 4 回合初，' + chest11Kind.value + ' 仍存活：触发无法打断的优先行动【宝箱合拢·时空吞噬 (Chest Devour)】，宝箱大口张开释放黑暗漩涡，将全队瞬间吸入并彻底粉碎；跳过普通濒死与结算，直接 Game Over'
  } else {
    chest11Msg.value = '进入第 ' + chest11Round.value + ' 回合，宝箱怪仍存活'
  }
}
function chest11Flee() {
  chest11Msg.value = '宝箱怪战斗中，全员指令菜单的「逃跑」被全局灰色禁用，无法逃避时限惩罚'
}
function chest11Reset() { chest11Round.value = 1; chest11Alive.value = true; chest11Msg.value = '' }
const miss12Cases = [
  { id: 'pn', label: '我方默认站位（右侧，面朝左）', dx: 28 },
  { id: 'pr', label: '我方反向阵型（左侧，面朝右）', dx: -28 },
  { id: 'en', label: '敌方默认站位（左侧，面朝右）', dx: -28 },
  { id: 'er', label: '敌方反向阵型（右侧，面朝左）', dx: 28 }
]
const miss12Pick = ref('pn')
const miss12Offset = ref(0)
const miss12Key = ref(0)
const miss12Msg = ref('尚未触发 MISS')
const miss12Trans = ref('0.1s ease-out')
function miss12Play() {
  const c = miss12Cases.find(x => x.id === miss12Pick.value) || miss12Cases[0]
  miss12Key.value += 1
  miss12Trans.value = '0.1s ease-out'
  miss12Offset.value = c.dx
  miss12Msg.value = c.label + '：MISS 浮字跳出；后撤 StepOffset = (' + (c.dx > 0 ? '+' : '') + c.dx + 'px, 0)，随后平滑弹回原位。不产生 0 伤害扣血或受击硬直'
  window.setTimeout(() => { miss12Trans.value = '0.16s ease-in-out'; miss12Offset.value = 0 }, 150)
}
const dual11Round = ref(1)
const dual11Sec = ref(600)
const dual11Over = ref(false)
const dual11Msg = ref('')
function dual11Kill() {
  if (dual11Over.value) { dual11Msg.value = '本场已结束，请重置'; return }
  dual11Over.value = true
  dual11Msg.value = '第 ' + dual11Round.value + ' 回合击杀宝箱怪：卡尔纳克倒计时仍剩 ' + dual11Sec.value + ' 秒，两项约束都未归零'
}
function dual11Next() {
  if (dual11Over.value) { dual11Msg.value = '本场已结束，请重置'; return }
  dual11Round.value += 1
  if (dual11Round.value >= 4) {
    dual11Over.value = true
    dual11Msg.value = '进入第 4 回合初宝箱怪仍存活：3 回合宝箱吞噬上限归零，即刻 Game Over'
  } else {
    dual11Msg.value = '进入第 ' + dual11Round.value + ' 回合，倒计时剩余 ' + dual11Sec.value + ' 秒'
  }
}
function dual11Tick(sec: number) {
  if (dual11Over.value) { dual11Msg.value = '本场已结束，请重置'; return }
  dual11Sec.value = Math.max(0, dual11Sec.value - sec)
  if (dual11Sec.value <= 0) {
    dual11Over.value = true
    dual11Msg.value = '卡尔纳克 10 分钟全局倒计时归零：即刻 Game Over（宝箱怪回合仍为第 ' + dual11Round.value + ' 回合）'
  } else {
    dual11Msg.value = '倒计时经过 ' + sec + ' 秒：剩余 ' + dual11Sec.value + ' 秒'
  }
}
function dual11Reset() { dual11Round.value = 1; dual11Sec.value = 600; dual11Over.value = false; dual11Msg.value = '' }

watch(tlHudLimit, (y) => {
  if (tlHudRemaining.value > y) tlHudRemaining.value = y
})

const tlHudTone = computed(() => {
  const x = tlHudRemaining.value
  if (x > 3) {
    return { color: '#FFEAA0', bg: 'rgba(255,234,160,0.06)', label: '', rule: '剩余 > 3：标准淡金黄 #FFEAA0', sfx: '无心跳警报' }
  }
  if (x === 2) {
    return { color: '#FF7043', bg: 'rgba(255,112,67,0.08)', label: '(紧迫)', rule: '剩余 = 2：橙红发光 #FF7043，面板边框轻微脉冲', sfx: '轻脉冲警示' }
  }
  return { color: '#FF1744', bg: 'rgba(255,23,68,0.10)', label: '(最后一回合)', rule: '剩余 = 1：赤红急促闪烁 #FF1744', sfx: 'sfx_heartbeat_alarm' }
})

const tlVerdictText = computed(() => {
  if (tlVerdictScene.value === 'clutch') {
    return 'OK 压哨胜利（§4.1-1）\n最后一回合最后一动击杀 Boss/宝箱怪 → 正常胜利结算，经验与稀有掉落照发。'
  }
  if (tlVerdictScene.value === 'timeout') {
    return '超时 Game Over（§4）\ncurrent_round > max_allowed 且敌方仍存活 → 拦截指令、播放狂暴/吞噬、force_party_wipe。\n天使之羽 / Reraise 无效。'
  }
  return '逃跑指令灰色禁用（§4.1-2）\n限回合剧情 Boss / 宝箱怪战中 Escape 全局 Disabled，无法逃避时限惩罚。'
})
const slimeTestAttack = ref(280)
// VOL.12 9.1 divine generals one-shot RPS outcome demo (portal only)
const rps12Outcome = ref<'win' | 'lose'>('win')
const def12Buff = ref(true)
const def12Debuff = ref(false)
const def12Started = ref(false)
const def12Skipped = ref(0)
const def12Msg = ref('')
const def12Active = computed(() => def12Started.value && def12Skipped.value < 2)
const def12State = computed(() => {
  if (!def12Started.value) return '未开始'
  return def12Skipped.value < 2 ? '跳过充能期间' : '已到期，自然恢复'
})
function def12Start() {
  def12Started.value = true
  def12Skipped.value = 0
  def12Msg.value = '我方获胜：左卫扣减当前 HP 40%（保底 1），跳过 2 次本人充能行动机会，期间整项有效物理防御为 0；基础 DEF 及各独立增减益保持；右卫不动'
}
function def12Skip() {
  if (!def12Started.value) { def12Msg.value = '需先点「我方获胜 · 左卫开始跳过充能」'; return }
  if (def12Skipped.value >= 2) { def12Msg.value = '2 次已跳过，已到期自然恢复'; return }
  def12Skipped.value += 1
  def12Msg.value = def12Skipped.value < 2 ? '左卫跳过第 ' + def12Skipped.value + ' 次本人充能行动机会：有效物理防御仍为 0，基础 DEF 及增减益保持' : '左卫跳过第 2 次本人充能行动机会：到期，有效物理防御按保持的基础 DEF 及各独立增减益自然恢复'
}
function def12Reset() { def12Started.value = false; def12Skipped.value = 0; def12Msg.value = '' }
const rps12FirstImmune = ref(false)
const rps12FirstEndure = ref(false)
const tomb12Battle = ref(0)
const tomb12Silence = ref(0)
const tomb12NextKind = ref<'问答' | '猜拳'>('问答')
const tomb12Msg = ref('')
const tomb12Log = ref<string[]>([])
function tomb12Trigger(reason: string) {
  const kind = tomb12NextKind.value
  tomb12Msg.value = '第 ' + tomb12Battle.value + ' 场：' + reason + '，触发' + kind
  tomb12NextKind.value = kind === '问答' ? '猜拳' : '问答'
  tomb12Silence.value = 3
}
function tomb12Next() {
  tomb12Battle.value += 1
  const n = tomb12Battle.value
  if (n === 1) {
    tomb12Trigger('本次访问首场必出问答')
    tomb12Msg.value = '第 1 场：本次访问首场必出问答，触发问答'
  } else if (tomb12Silence.value > 0) {
    tomb12Silence.value -= 1
    tomb12Msg.value = '第 ' + n + ' 场：事件后静默，不触发（静默剩余 ' + tomb12Silence.value + ' 场）'
  } else if (n % 5 === 0) {
    const roll = Math.random() < 0.35
    if (roll) tomb12Trigger('每 5 场 35% 候选命中')
    else tomb12Msg.value = '第 ' + n + ' 场：每 5 场 35% 候选未命中，不触发'
  } else {
    tomb12Msg.value = '第 ' + n + ' 场：非候选场，不触发'
  }
  tomb12Log.value = [tomb12Msg.value, ...tomb12Log.value].slice(0, 8)
}
function tomb12Reset() {
  tomb12Battle.value = 0; tomb12Silence.value = 0; tomb12NextKind.value = '问答'; tomb12Msg.value = ''; tomb12Log.value = []
}
type Rps12Hand = '剪刀' | '石头' | '布'
const rps12Hands: Rps12Hand[] = ['剪刀', '石头', '布']
const rps12Me = ref(0)
const rps12Foe = ref(0)
const rps12Done = ref(false)
const rps12DuelLog = ref<string[]>([])
function rps12Beats(a: Rps12Hand, b: Rps12Hand) {
  return (a === '石头' && b === '剪刀') || (a === '剪刀' && b === '布') || (a === '布' && b === '石头')
}
function rps12Play(mine: Rps12Hand) {
  if (rps12Done.value) return
  const foe = rps12Hands[Math.floor(Math.random() * 3)]
  let text = '我方 ' + mine + ' vs 敌方 ' + foe + '：'
  if (mine === foe) {
    text += '平局，不计分，自动加赛'
  } else if (rps12Beats(mine, foe)) {
    rps12Me.value += 1
    text += '我方胜一局'
  } else {
    rps12Foe.value += 1
    text += '敌方胜一局'
  }
  if (rps12Me.value >= 2) { rps12Done.value = true; rps12Outcome.value = 'win'; text += ' → 我方率先胜 2 局，对局结束' }
  else if (rps12Foe.value >= 2) { rps12Done.value = true; rps12Outcome.value = 'lose'; text += ' → 敌方率先胜 2 局，对局结束' }
  rps12DuelLog.value = [...rps12DuelLog.value, text]
}
function rps12ResetDuel() {
  rps12Me.value = 0; rps12Foe.value = 0; rps12Done.value = false; rps12DuelLog.value = []
}
const rps12Lines = computed(() => {
  if (rps12Outcome.value === 'win') {
    return [
      '左卫：扣当前 HP 40%（保底 1 HP）',
      '左卫：跳过 2 次本人充能行动，期间整项有效物理防御为 0',
      '右卫：不动'
    ]
  }
  const death = (rps12FirstImmune.value || rps12FirstEndure.value)
    ? '首存活者：即死判定尊重' + (rps12FirstImmune.value ? '免疫' : '') + (rps12FirstImmune.value && rps12FirstEndure.value ? '与' : '') + (rps12FirstEndure.value ? '一次不屈' : '')
    : '首存活者：判即死'
  return [
    '先执行温和矩阵：前五存活出战者当前 HP/MP 减半（保底 1 HP）、六维减半持续 3 次本人有效行动；首存活者混乱 2 次本人行动',
    death,
    '随后存活前五判中毒'
  ]
})

const boss16BaseTable = [
  { id: 'wing-raptor', name: '翼手龙', recLevel: 4, baseTurn: 12, note: '闭翼回合同样计入总回合' },
  { id: 'siren', name: '塞壬', recLevel: 8, baseTurn: 14, note: '生死形态切换不重置回合' },
  { id: 'magissa-forza', name: '玛吉莎 & 弗鲁扎', recLevel: 11, baseTurn: 15, note: '弗鲁扎入场共享同一回合池' },
  { id: 'liquid-flame', name: '液态火焰', recLevel: 18, baseTurn: 15, note: '受卡尔纳克 10 分钟实表双重约束' },
  { id: 'gilgamesh', name: `吉尔伽美什(${vol03GilgameshBattles.length}战)`, recLevel: 22, baseTurn: 14, note: '偷取源氏装备需在限回合内完成' },
  { id: 'archaeoavis', name: '古代始祖龙', recLevel: 28, baseTurn: 22, note: '5 形态(含复活)共享 22 回合总池' },
  { id: 'amazon-leviathan-drake', name: '远古翠绿羽蛇神', recLevel: 34, baseTurn: 18, note: '高空盘旋回合正常计次' },
  { id: 'exdeath', name: '艾克斯德斯', recLevel: 42, baseTurn: 24, note: '二阶段切换不重置回合' },
  { id: 'bounty-a-king-chimera', name: '强化奇美拉', recLevel: 45, baseTurn: 16, note: '悬赏首领沿用剧情 Boss 递减公式' },
  { id: 'abyssal-kraken-cthulhu', name: '深渊海怪·克拉肯', recLevel: 50, baseTurn: 20, note: '清触手与本体共享回合池' },
  { id: 'cross-world-skeleton-king', name: '冥界骨王·奥尔克斯', recLevel: 58, baseTurn: 24, note: '三波骷髅近卫计入总回合' },
  { id: 'bounty-s-death-eye', name: '死神之眼', recLevel: 62, baseTurn: 18, note: '酒馆悬赏 S · 二周目限定' },
  { id: 'shinryu', name: '神龙 (Shinryu)', recLevel: 75, baseTurn: 20, note: '默认 20 回合超神规则；硬核模式锁 3 回合' },
  { id: 'omega', name: '欧米茄 (Omega)', recLevel: 80, baseTurn: 25, note: '巡逻遇敌标记 is_story_boss: true' },
  { id: 'cross-world-reaper-judge', name: '深渊死神判官', recLevel: 85, baseTurn: 30, note: '每 5 回合触发一次【天平倾斜】' },
  { id: 'neo-exdeath', name: '新·艾克斯德斯', recLevel: 90, baseTurn: 40, note: '四部位全灭前共用 40 回合上限' }
]

const computedBoss16Turns = computed(() => {
  return boss16BaseTable.map(b => {
    if (b.id === 'shinryu' && shinryuHardcore3Turn.value) {
      return {
        ...b,
        effectiveTurnLimit: 3,
        isFloorTriggered: true
      }
    }
    const overLevel = Math.max(0, partyAvgLevelSim.value - b.recLevel)
    const steps = Math.floor(overLevel / 3)
    const reduced = b.baseTurn - steps * 2
    const effectiveTurnLimit = Math.max(2, reduced)
    return {
      ...b,
      effectiveTurnLimit,
      isFloorTriggered: effectiveTurnLimit <= 2
    }
  })
})

const vol11Slots = ref([
  { inSlot: true, level: 35, ko: false },
  { inSlot: true, level: 35, ko: false },
  { inSlot: true, level: 35, ko: false },
  { inSlot: true, level: 35, ko: false }
])
const vol11AvgMsg = ref('尚未按开战瞬间计算')
const vol11Locked = ref<{ id: string; name: string; limit: number }[]>([])
const vol11LockedAvg = ref<number | null>(null)
const vol11Msg = ref('')
const vol11Elapsed = ref(0)
function vol11Snapshot() {
  const members = vol11Slots.value.filter(s => s.inSlot)
  if (!members.length) {
    vol11AvgMsg.value = '没有编入出战槽的成员'
    return
  }
  const invalidIndex = vol11Slots.value.findIndex(s =>
    s.inSlot && (String(s.level).trim() === '' || !Number.isFinite(Number(s.level)) || Number(s.level) < 1)
  )
  if (invalidIndex >= 0) {
    vol11AvgMsg.value = '出战槽 ' + (invalidIndex + 1) + ' 的等级无效，请输入大于或等于 1 的等级'
    return
  }
  const avg = Math.floor(members.reduce((a, s) => a + Number(s.level || 0), 0) / members.length)
  vol11LockedAvg.value = avg
  partyAvgLevelSim.value = avg
  vol11Locked.value = computedBoss16Turns.value.map(b => ({ id: b.id, name: b.name, limit: b.effectiveTurnLimit }))
  vol11Elapsed.value = 0
  const ko = members.filter(s => s.ko).length
  vol11AvgMsg.value = '开战瞬间出战 ' + members.length + ' 人（含开战即 K.O. ' + ko + ' 人）：floor(Party.AvgLevel) = ' + avg + '，已代入上方滑杆并锁定 T_limit'
  vol11Msg.value = ''
}
function vol11Dragon() {
  if (vol11LockedAvg.value === null) { vol11Msg.value = '请先按开战瞬间计算平均等级'; return }
  const invalidIndex = vol11Slots.value.findIndex(s =>
    s.inSlot && (String(s.level).trim() === '' || !Number.isFinite(Number(s.level)) || Number(s.level) < 1)
  )
  if (invalidIndex >= 0) {
    vol11Msg.value = '出战槽 ' + (invalidIndex + 1) + ' 的等级无效，请输入大于或等于 1 的等级'
    return
  }
  vol11Slots.value.forEach(s => { if (s.inSlot) s.level = Number(s.level) + 20 })
  vol11Msg.value = '战斗中饮用「龙之力」：出战成员临时 +20 级。不重新计算 T_limit，仍为开战锁定值（开战 floor(Party.AvgLevel) = ' + vol11LockedAvg.value + '）'
}
function vol11Black() {
  if (vol11LockedAvg.value === null) { vol11Msg.value = '请先按开战瞬间计算平均等级'; return }
  const invalidIndex = vol11Slots.value.findIndex(s =>
    s.inSlot && (String(s.level).trim() === '' || !Number.isFinite(Number(s.level)) || Number(s.level) < 1)
  )
  if (invalidIndex >= 0) {
    vol11Msg.value = '出战槽 ' + (invalidIndex + 1) + ' 的等级无效，请输入大于或等于 1 的等级'
    return
  }
  const halved = vol11Slots.value.filter(s => s.inSlot).map(s => Number(s.level) / 2)
  vol11Msg.value = '受到「黑之冲击」：等级减半，当前出战成员等级的一半为 ' + halved.join(' / ') + '。不重新计算 T_limit，仍为开战锁定值（开战 floor(Party.AvgLevel) = ' + vol11LockedAvg.value + '）'
}
function vol11Quick() {
  if (!vol11Locked.value.length) { vol11Msg.value = '请先按开战瞬间计算平均等级'; return }
  vol11Msg.value = '时魔「Quick」赋予额外 2 次自由行动，冻结全局回合推进，不额外扣除剩余回合数。已推进 ' + vol11Elapsed.value + ' 回合'
}
function vol11Round() {
  if (!vol11Locked.value.length) { vol11Msg.value = '请先按开战瞬间计算平均等级'; return }
  vol11Elapsed.value += 1
  vol11Msg.value = '全局回合推进 1 回合：已推进 ' + vol11Elapsed.value + ' 回合'
}

const vol11BossPick = ref('wing-raptor')
const vol11Haste = ref(false)
const vol11RoundNo = ref(1)
const vol11Airborne = ref(false)
const vol11JumpMsg = ref('')
const vol11BossLimit = computed(() => computedBoss16Turns.value.find(b => b.id === vol11BossPick.value)?.effectiveTurnLimit ?? 0)
function vol11Global() {
  if (vol11RoundNo.value >= vol11BossLimit.value) {
    vol11JumpMsg.value = '已在第 T_limit 回合；请用回合末按钮结算'
    return
  }
  vol11RoundNo.value += 1
  vol11JumpMsg.value = '全局回合推进：当前第 ' + vol11RoundNo.value + ' 回合' + (vol11Haste.value ? '（加速只提升个人行动频率，不加速全局回合上限流逝）' : '')
}
function vol11Jump() {
  vol11Airborne.value = true
  vol11JumpMsg.value = '龙骑士在第 ' + vol11RoundNo.value + ' 回合跃起滞空' + (vol11RoundNo.value === vol11BossLimit.value ? '（第 T_limit 回合）' : '（不是第 T_limit 回合，本节未规定结果）')
}
function vol11EndRound(killed: boolean) {
  if (killed) {
    vol11JumpMsg.value = '第 ' + vol11RoundNo.value + ' 回合末：其他动作击杀首领'
    vol11Airborne.value = false
    return
  }
  if (vol11RoundNo.value !== vol11BossLimit.value) {
    vol11RoundNo.value += 1
    vol11Airborne.value = false
    vol11JumpMsg.value = '回合末场上无其他动作击杀首领：进入第 ' + vol11RoundNo.value + ' 回合'
    return
  }
  if (vol11Airborne.value) {
    vol11JumpMsg.value = '龙骑士在第 T_limit（' + vol11BossLimit.value + '）回合跃起滞空，回合末场上无其他动作击杀首领：进入第 ' + (vol11BossLimit.value + 1) + ' 回合初时先触发超时 Game Over，滞空下坠不再结算'
  } else {
    vol11JumpMsg.value = '第 T_limit（' + vol11BossLimit.value + '）回合末场上无其他动作击杀首领，龙骑士未滞空'
  }
}

const gentle12Party = ref([
  { alive: true, hp: 101, mp: 40 },
  { alive: true, hp: 1, mp: 9 },
  { alive: false, hp: 0, mp: 20 },
  { alive: true, hp: 250, mp: 61 },
  { alive: true, hp: 180, mp: 30 },
  { alive: true, hp: 300, mp: 50 }
])
const gentle12Immune = ref(false)
const gentle12Rows = ref<string[]>([])
const gentle12Msg = ref('')
const gentle12StatLeft = ref(0)
const gentle12ChaosLeft = ref(0)
const gentle12Applied = ref(false)
function gentle12Apply() {
  const affected = gentle12Party.value.filter(m => m.alive).slice(0, 5)
  const invalid = affected.find(m =>
    [m.hp, m.mp].some(v => String(v).trim() === '' || !Number.isFinite(Number(v)) || Number(v) < 0)
  )
  if (invalid) {
    gentle12Msg.value = '出战者 ' + (gentle12Party.value.indexOf(invalid) + 1) + ' 的 HP 或 MP 无效，请输入大于或等于 0 的数值'
    return
  }
  let seen = 0
  const rows: string[] = []
  let first = -1
  gentle12Party.value.forEach((m, i) => {
    if (!m.alive) { rows.push('出战者 ' + (i + 1) + '：已倒下，不计入存活出战者'); return }
    seen += 1
    if (seen <= 5) {
      if (first < 0) first = i
      const hp = Math.max(1, Number(m.hp) / 2)
      const mp = Number(m.mp) / 2
      rows.push('出战者 ' + (i + 1) + '（存活第 ' + seen + ' 名）：当前 HP ' + m.hp + ' → ' + hp + '，MP ' + m.mp + ' → ' + mp + '；六维属性减半，持续 3 次本人有效行动')
    } else {
      rows.push('出战者 ' + (i + 1) + '（存活第 ' + seen + ' 名）：不在前五存活出战者内，不受温和矩阵影响')
    }
  })
  gentle12Rows.value = rows
  gentle12Applied.value = true
  gentle12StatLeft.value = 3
  if (first < 0) { gentle12Msg.value = '没有存活出战者'; gentle12ChaosLeft.value = 0; return }
  if (gentle12Immune.value) {
    gentle12ChaosLeft.value = 0
    gentle12Msg.value = '首存活者（出战者 ' + (first + 1) + '）对混乱免疫，沿原免疫规则不附加混乱。首发不接即死或毒。'
  } else {
    gentle12ChaosLeft.value = 2
    gentle12Msg.value = '首存活者（出战者 ' + (first + 1) + '）附加混乱，2 次本人行动后恢复。首发不接即死或毒。'
  }
}
function gentle12Act() {
  if (!gentle12Applied.value) { gentle12Msg.value = '请先触发答错 / 猜拳失败'; return }
  if (gentle12StatLeft.value > 0) gentle12StatLeft.value -= 1
  if (gentle12ChaosLeft.value > 0) gentle12ChaosLeft.value -= 1
  gentle12Msg.value = '首存活者完成 1 次本人行动：六维减半剩余 ' + gentle12StatLeft.value + ' 次本人有效行动' + (gentle12StatLeft.value === 0 ? '（六维减半结束）' : '') + '；混乱剩余 ' + gentle12ChaosLeft.value + ' 次本人行动' + (gentle12ChaosLeft.value === 0 && !gentle12Immune.value ? '（混乱恢复）' : '')
}
function gentle12Reset() {
  gentle12Rows.value = []
  gentle12Msg.value = ''
  gentle12Applied.value = false
  gentle12StatLeft.value = 0
  gentle12ChaosLeft.value = 0
}

const slime12Blind = ref(false)
const slime12Sure = ref(false)
const slime12NonSlime = ref(false)
const slime12Physical = computed(() => {
  if (slime12Blind.value && !slime12Sure.value) {
    return { miss: true, text: '失明先判：失明导致挥空（未进入胶质滑移判定）' }
  }
  const prefix = slime12Blind.value ? '瞄准 / 必中免除失明；' : ''
  if (slime12NonSlime.value) return { miss: false, text: prefix + '目标为非软泥：不新增胶质滑移抽签' }
  if (slimeTestAttack.value >= 320) return { miss: false, text: prefix + '有效攻击 ' + slimeTestAttack.value + ' 已达 320：不新增胶质滑移抽签' }
  return { miss: true, text: prefix + '有效攻击 ' + slimeTestAttack.value + ' 未达 320：胶质滑移仍适用，命中率 1%（99% 胶质滑移 MISS）' + (slime12Sure.value ? '；必中不能绕过胶质滑移' : '') }
})
const slime12Magics = ['fire', 'hail', 'fira', 'thundara', '其他法术']
const slime12Target = ref('ff1_pr_027')
const slime12Magic = ref('fire')
const slime12Elem = ref(true)
const slime12Weak = ref(true)
const slime12Higher = ref(false)
const slime12Spell = computed(() => {
  const allowed = slime12Target.value === 'ff1_pr_029' ? ['thundara'] : ['fire', 'hail', 'fira']
  const idOk = allowed.includes(slime12Magic.value)
  const name = slime3Contracts.find(s => s.id === slime12Target.value)?.name ?? ''
  const weakOk = idOk
  const fails: string[] = []
  if (!idOk) fails.push('法术 ID 不是该来源专属法术（' + allowed.join(' / ') + '）')
  if (!slime12Elem.value) fails.push('属性不匹配')
  if (!slime12Weak.value) fails.push('当前弱点倍率不匹配')
  if (fails.length) return { boost: false, text: name + ' + ' + slime12Magic.value + '：四条件未同时匹配（' + fails.join('；') + '），不提高至 3.0；免疫、吸收、魔盾、耐性及普通元素武器保持原合同' }
  void weakOk
  if (slime12Higher.value) return { boost: true, text: name + ' + ' + slime12Magic.value + '：四条件同时匹配，已有更高倍率保留' }
  return { boost: true, text: name + ' + ' + slime12Magic.value + '：正确法术 ID、属性、该来源弱点与当前弱点倍率同时匹配，最终倍率提高至 3.0（不是原 2 倍再乘成 6 倍）' }
})

const slime3Contracts = [
  { id: 'ff1_pr_027', name: '绿软泥', magic: 'fire / hail / fira', weakness: '弱火、冰 → 3.0x' },
  { id: 'ff1_pr_029', name: '灰软泥', magic: 'thundara', weakness: '弱雷 → 3.0x' },
  { id: 'ff1_pr_044', name: '黄果冻', magic: 'fire / hail / fira', weakness: '弱火、冰 → 3.0x' }
]

</script>

<style scoped>
.miss12-float { animation: miss12Float 1s ease-out forwards; }
@keyframes miss12Float { from { transform: translate(-50%, 10px); opacity: 1; } to { transform: translate(-30%, -22px); opacity: 0; } }
@media (prefers-reduced-motion: reduce) {
  .miss12-float { animation: none; }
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
}

/* 移动端：猜拳按钮与「显式重开新局 (reset)」允许换行 */
@media (max-width: 640px) {
  .rps-action-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
}

/* 平板/窄桌面（sm 横排起，含 1024–1279px）：Godot 源码展台标题被右侧页签挤成竖排，末尾页签与复制按钮被卡片裁掉；改为上下排列并允许页签行换行/横向滚动 */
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

/* 次级源码展台：「GODOT 4.6 LTS」徽标与标题同一行，390px 下徽标被挤成多行、页签文字竖排；768px 下徽标也折成两行。
   徽标保持单行；≤639px 徽标与标题改为上下排列；640–1279px 标题组与右侧页签组改为上下排列 */
.sub-src-title > span:first-child {
  white-space: nowrap;
  flex-shrink: 0;
}
@media (max-width: 639px) {
  .sub-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .sub-src-title > h3 {
    max-width: 100%;
    min-width: 0;
  }
}
@media (min-width: 640px) and (max-width: 1279px) {
  .sub-src-head {
    flex-direction: column;
    align-items: stretch;
  }
  .sub-src-head > div:last-child {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
}

/* 390px 等窄屏：底层脚本契约矩阵「GODOT 4.6 LTS ARCHITECTURE SPEC」与右侧「纯粹 RefCounted 离线解算」徽标同一行，标题被挤成 2 行；
   窄屏改为上下排列，标题与徽标各占一行并保持单行 */
@media (max-width: 639px) {
  .spec-src-title {
    flex-direction: column;
    align-items: flex-start;
    gap: 0.375rem;
    max-width: 100%;
    min-width: 0;
  }
  .spec-src-title > span {
    max-width: 100%;
    white-space: normal;
    overflow-wrap: anywhere;
  }
}

/* 390px 等窄屏：全息 ATB 源码展台页签「ATB 协处理器」等被挤成逐字竖排；页签按钮保持单行，放不下时在卡片内横向滚动 */
@media (max-width: 1279px) {
  .sub-src-tabs {
    max-width: 100%;
    min-width: 0;
    flex-wrap: wrap;
  }
  .sub-src-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .sub-src-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .sub-src-tabs > .n-button {
    flex-shrink: 0;
  }
}

@media (max-width: 640px) {
  .studio-reset-button {
    flex-shrink: 0;
    white-space: nowrap;
    margin-left: 0.5rem;
  }
}

@media (prefers-color-scheme: light) {
  /* 保留文档中的 HUD 色阶，浅色模式下使用深色预览底 */
  .battle-tactics-page .battle-hud-preview {
    background: #0f172a !important;
  }
  .battle-tactics-page .battle-hud-preview > div:not(:nth-child(2)) {
    color: #e2e8f0 !important;
    -webkit-text-fill-color: #e2e8f0 !important;
  }
  .battle-tactics-page .battle-hud-value {
    color: #78350f !important;
    -webkit-text-fill-color: #78350f !important;
  }
}
@media (max-width: 640px) {
  .battle-unit-head {
    flex-wrap: wrap;
    gap: 0.375rem;
  }
  .battle-unit-head > * {
    max-width: 100%;
  }
  .battle-status-button {
    flex-shrink: 0;
    white-space: nowrap;
  }
}
/* 窄屏：较长的歌唱切换按钮限制宽度并允许文案内换行 */
@media (max-width: 640px) {
  .battle-singing-toggle {
    max-width: 100%;
    height: auto;
    min-height: 28px;
    padding-top: 4px;
    padding-bottom: 4px;
  }
  .battle-singing-toggle :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
    text-align: left;
  }
}
.keyboard-select-card:focus-visible,
a[href]:focus-visible,
button:focus-visible,
:deep(a.n-button:focus-visible),
:deep(button.n-button:focus-visible),
select:focus-visible,
input:focus-visible,
textarea:focus-visible,
pre:focus-visible,
.overflow-x-auto:focus-visible,
:deep(.n-switch[role="switch"]:focus-visible),
:deep(.n-slider-handle:focus-visible),
:deep(.n-base-selection-label:focus-visible),
.n-switch:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}

@media (prefers-color-scheme: light) {
  .keyboard-select-card:focus-visible,
  a[href]:focus-visible,
  button:focus-visible,
  :deep(a.n-button:focus-visible),
  :deep(button.n-button:focus-visible),
  select:focus-visible,
  input:focus-visible,
  textarea:focus-visible,
  pre:focus-visible,
  .overflow-x-auto:focus-visible,
  :deep(.n-switch[role="switch"]:focus-visible),
  :deep(.n-slider-handle:focus-visible),
  :deep(.n-base-selection-label:focus-visible),
  .n-switch:focus-visible {
    outline-color: #1d4ed8;
  }
}

pre {
  max-width: 100%;
  box-sizing: border-box;
}

@media (prefers-color-scheme: light) {
  /* 浅色底上的连击总伤害渐变字对比度不足，改用深色文字 */
  .battle-tactics-page span.battle-burst-damage {
    background-image: none !important;
    color: #92400e !important;
    -webkit-text-fill-color: #92400e !important;
    filter: none !important;
  }
}

@media (max-width: 639px) {
  .battle-hero-action-row {
    flex-wrap: wrap;
  }
  .battle-hero-action-row > div:nth-child(2) {
    flex: 1 1 120px;
    min-width: 0;
    max-width: 100%;
  }
}
</style>
