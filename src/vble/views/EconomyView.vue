<template>
  <div class="economy-page p-3 sm:p-6 max-w-7xl mx-auto space-y-8 text-gray-200">
    <!-- 头部横幅 -->
    <div class="header-card p-6 sm:p-8 rounded-2xl bg-gradient-to-r from-amber-950/80 via-slate-900/90 to-yellow-950/80 border border-amber-500/30 shadow-[0_0_35px_rgba(245,158,11,0.18)] relative overflow-hidden">
      <div class="absolute -right-16 -top-16 w-56 h-56 bg-amber-500/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4">
        <div class="min-w-0 flex-1">
          <div class="flex flex-wrap items-center gap-2 mb-2">
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono font-bold text-xs border border-amber-500/30 max-w-full break-words leading-snug">
              VBLE Economy, Legendary v1 Schema &amp; Gil Toss Contract Studio v2.2.363
            </span>
            <span class="text-xs text-gray-400 leading-snug">宏观经济、传奇藏品v1校验、掷金击公式与黑市拍卖行</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug">
            <span class="shrink-0">⚗️</span>
            <span class="min-w-0">跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊</span>
          </h1>
          <p class="text-xs sm:text-sm text-gray-300 mt-2 max-w-2xl leading-relaxed">
            从全境五阶商业城邦贸易物价指数，到隐士洞窟的 {{ tailDefinitions.length }} 色尾巴神器传承兑换、药剂师两两调合的质变炼金体系，乃至穿梭次元裂隙的黑市多币种竞拍行。全息实装多模态动态模拟沙盘。
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end">
          <n-button
            type="error"
            size="medium"
            round
            class="shadow-md font-bold"
            @click="scrollToVol05Vol16Studio"
          >
            <template #icon><span>🦊</span></template>
            传奇v1校验与掷金击工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToGlobalEquilibriumStudio"
          >
            <template #icon><span>⚖️</span></template>
            全域经济平抑工坊
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToPrimalAuctionStudio"
          >
            <template #icon><span>🪙</span></template>
            太古拍卖与金币熔断工坊
          </n-button>
          <n-button
            type="error"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToAetherFinanceStudio"
          >
            <template #icon><span>📈</span></template>
            前往以太金融工坊
          </n-button>
          <n-button
            type="primary"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToAuctionStudio"
          >
            <template #icon><span>🏛️</span></template>
            前往跨次元拍卖行
          </n-button>
          <n-button
            type="warning"
            size="medium"
            round
            secondary
            class="shadow-md"
            @click="scrollToStudio"
          >
            <template #icon><span>🧪</span></template>
            前往调合演练沙盘
          </n-button>
          <router-link custom to="/vble/docs/05_EQUIPMENT_ECONOMY" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="warning" class="shadow-md vble-nav-link">
              <template #icon><span>📖</span></template>
              神兵与宏观经济 (VOL.05)
            </n-button>
          </router-link>
          <router-link custom to="/vble/docs/16_TAIL_EXCHANGE" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round secondary type="warning" class="shadow-md vble-nav-link">
              <template #icon><span>🦊</span></template>
              {{ tailDefinitions.length }} 色尾巴兑换白皮书 (VOL.16)
            </n-button>
          </router-link>
          <router-link custom to="/vble/items" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="medium" round tertiary class="vble-nav-link">
              查看道具图鉴
            </n-button>
          </router-link>
        </div>
      </div>
    </div>

    <!-- 🦊 VOL.16 传奇藏品 v1 进度 Schema 原子校验器 & VOL.05 掷金击 (Gil Toss) / 回购折算工作台 -->
    <div id="vol05-vol16-contract-studio" class="p-5 sm:p-7 rounded-2xl bg-gradient-to-br from-[#1b140d]/95 via-[#13182a]/95 to-[#0d111e]/95 border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.16)] space-y-5">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-3 border-b border-amber-500/20 pb-4">
        <div>
          <div class="flex flex-wrap items-center gap-2">
            <span class="px-2.5 py-0.5 rounded bg-amber-500/20 text-amber-300 font-mono text-xs font-bold border border-amber-500/30">
              VOL.05 §6 &amp; VOL.16 APPENDIX A AUTHORIZED CONTRACTS
            </span>
            <h2 class="text-lg sm:text-xl font-extrabold text-white flex items-center gap-2">
              <span>🦊</span> 传奇神兵 v1 进度 Schema 原子校验器 &amp; 武士掷金击 (Gil Toss) 伤害推演工坊
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            严格对齐《VOL.16》<code>legendary_acquisition_progress</code> v1 四石板 3/3/3/2 额度校验铁律与《VOL.05》武士掷金击消耗公式（<code>GilSpent = Lv × 50</code>）
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-2">
          <router-link custom to="/vble/docs/05_EQUIPMENT_ECONOMY" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="warning" secondary class="vble-nav-link">VOL.05 经济与掷金击 →</n-button>
          </router-link>
          <router-link custom to="/vble/docs/16_TAIL_EXCHANGE" v-slot="{ href, navigate, isExactActive }">
            <n-button tag="a" :href="href" @click="navigate" :aria-current="isExactActive ? 'page' : undefined" size="tiny" type="error" secondary class="vble-nav-link">VOL.16 传奇v1合同 →</n-button>
          </router-link>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 text-xs">
        <!-- 左栏：VOL.16 四石板 3/3/3/2 额度校验与传奇藏品分类总表 -->
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-3.5">
          <div class="flex items-center justify-between">
            <span class="font-bold text-amber-300 text-sm">🗿 VOL.16 四石板解封额度与 v1 Schema 原子校验模拟</span>
            <span
              class="px-2 py-0.5 rounded font-mono text-[11px] font-bold"
              :class="isUnsealSchemaValid ? 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30' : 'bg-rose-500/20 text-rose-300 border border-rose-500/30'"
            >
              {{ isUnsealSchemaValid ? `✅ 校验通过 (${unsealedClaimedCount}/${earnedTabletCredits} 额度)` : `❌ 整份拒绝: 解封数(${unsealedClaimedCount}) > 额度(${earnedTabletCredits})` }}
            </span>
          </div>

          <div role="group" aria-label="四大远古石板" class="grid grid-cols-2 sm:grid-cols-4 gap-2 audit-tab-bar">
            <button
              v-for="tab in tabletConfigs"
              :key="tab.key"
              type="button"
              :aria-pressed="!!activeTablets[tab.key]"
              class="p-2 rounded-lg border text-left transition-all cursor-pointer font-mono"
              :class="activeTablets[tab.key] ? 'bg-amber-500/20 border-amber-400 text-amber-200' : 'bg-slate-900 border-slate-800 text-gray-400'"
              @click="activeTablets[tab.key] = !activeTablets[tab.key]"
            >
              <div class="text-[11px] font-bold">{{ tab.name }}</div>
              <div class="text-[10px]">{{ activeTablets[tab.key] ? `已持 (+${tab.credit}额度)` : `未持 (+0)` }}</div>
            </button>
          </div>

          <div>
            <div class="flex justify-between mb-1">
              <span class="text-gray-400">当前存档 unsealed 已领神兵数 ({{ sealedAltarCategory.range }} 共{{ sealedAltarCategory.count }}件):</span>
              <span class="font-mono font-bold text-cyan-300">{{ unsealedClaimedCount }} 件</span>
            </div>
            <n-slider id="economy-unsealed-claimed-count" name="economy-unsealed-claimed-count" v-control-id v-control-label="'当前存档 unsealed 已领神兵数'" v-model:value="unsealedClaimedCount" :min="0" :max="sealedAltarCategory.count" :step="1" />
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 pt-1">
            <div
              v-for="cat in legendaryCategories"
              :key="cat.title"
              class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-0.5"
            >
              <div class="flex items-center justify-between font-bold text-white">
                <span>{{ cat.title }}</span>
                <span class="text-amber-300 font-mono text-[11px]">{{ cat.count }} 件</span>
              </div>
              <div class="text-[10px] font-mono text-cyan-300">{{ cat.range }}</div>
              <div class="text-[11px] text-gray-400 leading-snug">{{ cat.rule }}</div>
            </div>
          </div>

          <div class="mt-2 p-2.5 rounded-lg bg-slate-900/90 border border-amber-500/30 space-y-2 text-[11px]">
            <div class="font-bold text-amber-200">§7 完整 v1 组件严格 bool 校验推演</div>
            <div role="group" aria-label="传奇 v1 校验案例" class="flex flex-wrap gap-1.5 audit-tab-bar">
              <button :aria-pressed="leg16Case === c.label" v-for="c in leg16Cases" :key="c.label" type="button" class="px-2 py-0.5 rounded border cursor-pointer font-mono" :class="leg16Case === c.label ? 'bg-amber-500 text-slate-950 border-amber-400 font-bold' : 'bg-slate-950 text-gray-300 border-slate-700'" @click="leg16Case = c.label">{{ c.label }}</button>
            </div>
            <pre tabindex="0" role="region" aria-label="传奇 v1 校验示例" class="p-2 rounded bg-slate-950 border border-slate-800 font-mono text-[10px] text-gray-300 whitespace-pre-wrap">{{ leg16Current.sample }}</pre>
            <div class="font-mono" :class="leg16Current.ok ? 'text-emerald-300' : 'text-rose-300'">{{ leg16Current.verdict }}</div>
            <div class="text-[10px] text-gray-400">§7：present v1 要求集合完整且键精确匹配，每值都为 bool；不接受 1 / "true" / null / 数组、未知身份或瞬时票 / owner / 锁 / actor 字段。present 坏整段在钱包、SQL、Story 写入前整份拒。只有整个组件缺失的旧档才补完整 false 默认表。样例只展示被检查的字段，其余字段视为完整合法 bool。展示台不是存档读取运行时。</div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-900/90 border border-pink-500/30 space-y-2 text-[11px]">
            <div class="font-bold text-pink-200">§4 七色尾巴兑换推演（1 尾 → 1 件，当前周目各换 1 次）</div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
              <div v-for="c in tail16Colors" :key="c.key" class="p-1.5 rounded bg-slate-950 border border-slate-800 space-y-0.5">
                <div class="flex items-center justify-between gap-1">
                  <span class="text-gray-200">{{ c.color }} <code class="text-cyan-300">{{ c.key }}</code></span>
                  <button type="button" class="px-1.5 py-0.5 rounded border border-pink-500/50 bg-pink-900/30 text-pink-100 cursor-pointer" @click="tail16Exchange(c.key)">兑换</button>
                </div>
                <div class="font-mono text-amber-200">固定奖励 {{ c.reward }}</div>
                <div class="font-mono text-[10px]" :class="tail16Claimed[c.key] ? 'text-emerald-300' : 'text-gray-400'">{{ tail16Msg[c.key] || (tail16Claimed[c.key] ? '本周目已兑换' : '本周目未兑换') }}</div>
              </div>
            </div>
            <div class="flex items-center gap-2">
              <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="tail16NewCycle">新周目（清空本周目兑换记录）</button>
              <span class="font-mono text-gray-400">本周目已换 {{ tail16Count }} / 7</span>
            </div>
            <div class="text-[10px] text-gray-400">银尾仅显示村正鬼宫 5F 只读线索，不建币不发 2086，故不设兑换按钮。原稿魔物／区域只是线索，未绑定 ID。展示台不是兑换运行时。</div>
          </div>
          <div class="mt-2 p-2.5 rounded-lg bg-slate-900/90 border border-emerald-500/30 space-y-2 text-[11px]">
            <div class="font-bold text-emerald-200">§3 四石板收据提交推演（首次提交加额度，重复提交不增）</div>
            <label for="economy-tab16-bound" class="flex items-center gap-2 cursor-pointer"><input id="economy-tab16-bound" name="economy-tab16-bound" type="checkbox" v-model="tab16Bound" class="accent-emerald-400" /><span>来源 provider 已绑定（文档写明四石板真实 provider 仍未绑定，默认不勾选）</span></label>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
              <div v-for="tab in tabletConfigs" :key="tab.key" class="flex items-center justify-between gap-1 p-1.5 rounded bg-slate-950 border border-slate-800">
                <span class="text-gray-200">{{ tab.name }} <span class="font-mono text-amber-300">+{{ tab.credit }}</span> · <span class="font-mono" :class="tab16Receipt[tab.key] ? 'text-emerald-300' : 'text-gray-400'">{{ tab16Receipt[tab.key] ? '收据 true' : '收据 false' }}</span></span>
                <button type="button" class="px-1.5 py-0.5 rounded border border-emerald-500/50 bg-emerald-900/30 text-emerald-100 cursor-pointer" @click="tab16Submit(tab.key)">提交收据</button>
              </div>
            </div>
            <div class="font-mono text-gray-200" data-tab16-credit>已获额度 earned_credits：{{ tab16Earned }}</div>
            <div v-if="tab16Msg" class="font-mono text-emerald-100" data-tab16-msg>{{ tab16Msg }}</div>
            <button type="button" class="px-2 py-0.5 rounded border border-slate-600 bg-slate-950 text-gray-200 cursor-pointer" @click="tab16Reset">重置收据</button>
            <div class="text-[10px] text-gray-400">§3：任意唯一石板首次提交增加对应 3/3/3/2 额度，重复提交不增；未绑定 provider 只能显示未开放，不授凭据。勾选只是展示用假设，不表示 provider 已绑定。展示台不是领取运行时。</div>
          </div>
        </div>

        <!-- 右栏：VOL.05 掷金击 (Gil Toss) 伤害与商店 50% 回购测算台 -->
        <div class="p-4 rounded-xl bg-slate-950/85 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="font-bold text-cyan-300 text-sm">🪙 VOL.05 武士【掷金击 (Gil Toss)】与 50% 回购测算器</span>
            <span class="font-mono text-[11px] text-emerald-300">单目标上限 9,999 · 无视防御不可暴击</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-3">
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">施术者等级 (Lv):</span>
                <span class="font-mono font-bold text-amber-300">Lv.{{ gilTossLevel }}</span>
              </div>
              <n-slider id="economy-gil-toss-level" name="economy-gil-toss-level" v-control-id v-control-label="'施术者等级 (Lv)'" v-model:value="gilTossLevel" :min="1" :max="99" :step="1" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">敌方目标数 (N):</span>
                <span class="font-mono font-bold text-cyan-300">{{ gilTossTargets }} 体</span>
              </div>
              <n-slider id="economy-gil-toss-targets" name="economy-gil-toss-targets" v-control-id v-control-label="'敌方目标数 (N)'" v-model:value="gilTossTargets" :min="1" :max="6" :step="1" />
            </div>
            <div>
              <div class="flex justify-between mb-1">
                <span class="text-gray-400">当前持有金币:</span>
                <span class="font-mono font-bold text-emerald-300">{{ gilTossWallet.toLocaleString() }} G</span>
              </div>
              <n-slider id="economy-gil-toss-wallet" name="economy-gil-toss-wallet" v-control-id v-control-label="'当前持有金币'" v-model:value="gilTossWallet" :min="0" :max="10000" :step="250" />
            </div>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-3 gap-2.5 text-center font-mono bg-slate-900/90 p-3 rounded-lg border border-slate-800">
            <div>
              <div class="text-[10px] text-gray-400">单次消耗 (Lv×50)</div>
              <div class="text-sm font-black text-amber-300">{{ gilTossSpent.toLocaleString() }} G</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">单目标真实伤害</div>
              <div class="text-sm font-black text-cyan-300">{{ gilTossDamagePerTarget.toLocaleString() }}</div>
            </div>
            <div>
              <div class="text-[10px] text-gray-400">指令可用状态 (ECO-AC-05)</div>
              <div class="text-xs font-bold mt-0.5" :class="gilTossCanCast ? 'text-emerald-400' : 'text-rose-400'">
                {{ gilTossCanCast ? '✅ 允许释放' : '🚫 金币不足置灰' }}
              </div>
            </div>
          </div>

          <div class="p-3 rounded-lg bg-slate-900/90 border border-slate-800 space-y-2">
            <div class="flex flex-wrap items-center justify-between gap-1.5">
              <span class="text-gray-300 font-bold">🏪 商店 50% 向下取整回购铁律 (ECO-AC-01):</span>
              <span class="font-mono text-amber-300">购入价 {{ shopSamplePrice.toLocaleString() }} G → 回购价 {{ Math.floor(shopSamplePrice * 0.5).toLocaleString() }} G</span>
            </div>
            <n-slider id="economy-shop-sample-price" name="economy-shop-sample-price" v-control-id v-control-label="'商店购入价'" v-model:value="shopSamplePrice" :min="15" :max="60000" :step="15" />
            <div class="text-[11px] text-gray-400">
              • <strong>ECO-AC-02 禁售保护</strong>：关键道具、封印神兵 (2100..2110)、主角专属神兵 (2120..2124) 严禁出现在出售列表中；★4 以上稀有道具出售需二次弹窗确认。
            </div>
            <div class="mt-2 p-2.5 rounded-lg bg-slate-950/80 border border-cyan-500/25 space-y-2 text-[11px]">
              <div class="font-bold text-cyan-200">ECO-AC-02 / §5.3 出售闸门与非卖品均价回购推演</div>
              <div class="flex flex-wrap items-center gap-2">
                <label for="economy-sell-sample" class="text-gray-400">尝试出售</label>
                <select id="economy-sell-sample" name="economy-sell-sample" v-model="ecoSellSample" aria-label="尝试出售的示例道具" class="bg-slate-900 border border-slate-700 rounded px-2 py-1 text-gray-200 font-mono cursor-pointer">
                  <option v-for="opt in ecoSellSamples" :key="opt.key" :value="opt.key">{{ opt.label }}</option>
                </select>
                <button type="button" class="px-2 py-1 rounded border text-[11px] cursor-pointer bg-slate-900 text-gray-200 border-slate-700" aria-haspopup="dialog" :aria-expanded="ecoSellConfirmOpen" @click="openEcoSellConfirm">模拟点出售</button>
              </div>
              <div class="font-mono" :class="ecoSellVerdict.ok ? 'text-emerald-300' : 'text-rose-300'">{{ ecoSellVerdict.msg }}</div>
              <Teleport to="body">
                <div v-if="ecoSellConfirmOpen" class="eco-sell-overlay" @click.self="closeEcoSellConfirm">
                  <div class="eco-sell-dialog p-4 sm:p-5 rounded-xl bg-slate-900 border border-amber-500/60 space-y-3 shadow-2xl" role="dialog" aria-modal="true" aria-labelledby="economy-sell-dialog-title" aria-describedby="economy-sell-dialog-description" tabindex="-1">
                    <div id="economy-sell-dialog-title" class="text-sm text-amber-200 font-bold">★4+ 二次确认弹窗（演示）</div>
                    <div id="economy-sell-dialog-description" class="text-xs text-gray-300">确认出售该稀有度道具？回购将按 floor(购入价 × 0.5)。</div>
                    <div class="flex flex-wrap justify-center gap-2">
                      <button type="button" class="px-3 py-1.5 rounded bg-emerald-600 text-slate-950 text-xs font-bold cursor-pointer" @click="closeEcoSellConfirm">确认出售</button>
                      <button id="economy-sell-cancel" type="button" class="px-3 py-1.5 rounded bg-slate-800 text-gray-300 text-xs cursor-pointer" @click="closeEcoSellConfirm">取消</button>
                    </div>
                  </div>
                </div>
              </Teleport>
              <div class="pt-1 border-t border-slate-800 space-y-1">
                <div class="flex justify-between"><label for="economy-unpriced-avg" class="text-gray-400">非卖品：同阶同类武器均价</label><span class="font-mono text-amber-300">{{ ecoUnpricedAvg.toLocaleString() }} G</span></div>
                <input id="economy-unpriced-avg" name="economy-unpriced-avg" v-model.number="ecoUnpricedAvg" type="range" min="100" max="60000" step="100" aria-label="非卖品同阶同类武器均价" class="w-full accent-amber-400 cursor-pointer" />
                <div tabindex="0" role="region" aria-label="非卖品回购计算公式" class="font-mono text-cyan-300 audit-formula">非卖品回购 = floor(均价 × 0.5) = {{ Math.floor(ecoUnpricedAvg * 0.5).toLocaleString() }} G（§5.3）</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol16-header-status-original>
        <div class="font-bold text-amber-300 text-sm">VOL.16 文首范围说明（原文照录）</div>
          <div class="text-gray-300 leading-relaxed">2026-10-18，基线fb615df337fb49f00ef84fe7f6a33da727499541。真人选择“传奇装备取得／彩尾兑换清单与合同（只规划，推荐）”，并明确后续选择默认推荐、没有推荐由ROOT判断，不再逐项询问。本合同已按该偏好确定下列设计取舍，<strong class="text-gray-100">没有实施授权或运行资格</strong>。只写文档/机器表；不改生产、数据库、存档、地图、NPC、掉落、战斗或资产。本次未打开SQL或运行引擎。</div>
          <div class="text-gray-300 leading-relaxed">配套legend-acquisition-v1/proposal.json、29项identity-source-inventory.csv、六份独立原件和587依赖SHA。以下区分静态确证、原稿建议与本轮适配，不把来源文案当实际消费者；全部active_runtime_entries=[]。未知生产绑定保持null，不分配占位SQL数字或虚构已落地图。</div>
        <div class="text-[10px] text-gray-400">按 VOL.16 文首两段原文照录；本卷仍是只规划合同，没有实施授权或运行资格。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol16-identity-defaults>
        <div class="font-bold text-amber-300 text-sm">🗿 VOL.16 §1 当前 29 项身份与取得证据 &amp; §2 默认选择决议与优先级（原文展示）</div>
        <div class="text-gray-300">111条装备目录中，原稿29项为：十二封印12、彩尾8、四遗物4、主角专属5。28项有实际身份，英雄护身符尚无身份且伤害上限方案继续暂缓。只有下列 3身份／4种取得渠道 在本轮所审生产文本中确认；25项未找到取得消费者。这不是对未读动态DB或所有自然路线“绝无来源”的证明。</div>
        <div tabindex="0" role="region" aria-label="数据表格：身份 / 当前实际取得消费者 / 门禁／领取状态 / 本合同决定" class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-amber-200 border-b border-slate-700">
                <th scope="col" class="py-1 pr-2">身份</th>
                <th scope="col" class="py-1 pr-2">当前实际取得消费者</th>
                <th scope="col" class="py-1 pr-2">门禁／领取状态</th>
                <th scope="col" class="py-1 pr-2">本合同决定</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">2077 apollo_harp 阿波罗之琴</td>
                <td class="py-1 pr-2">幻影之村地下游吟琴师或新月镇诗人，共用piano_master_reward.gd</td>
                <td class="py-1 pr-2">8琴mask255、2077/2078/143整套容量预检、piano_master_reward_claimed</td>
                <td class="py-1 pr-2">保原琴圣整套来源与效果3倍；两位NPC不是两份礼包</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">2079 hermes_sandals 赫尔墨斯靴</td>
                <td class="py-1 pr-2">phantom_cellar/HermesArmorer，30000G；另oni_palace_2/BlockHermesCoffer</td>
                <td class="py-1 pr-2">商贩精确purchase_source；宝箱chest_oni_mist_hermes</td>
                <td class="py-1 pr-2">两渠道与价格保持，不能把“传奇”统一改成全球唯一</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">2086 oni_muramasa 村正</td>
                <td class="py-1 pr-2">oni_palace_5/BlockMuramasaCoffer</td>
                <td class="py-1 pr-2">oni_muramasa_defeated只为前置；chest_oni_tomb_muramasa才是领取状态</td>
                <td class="py-1 pr-2">保原鬼宫单次宝箱，不迁走或用胜利冒领取</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-gray-300">其余25项：2100–2110封印11、2111/2112遗物2、2113–2119彩尾7、2120–2124专属5。它们有已批准装备效果，不等于玩家自然可得。2100出现在Boss构造中的HP值、数值 2110 等非身份引用均不算奖励。逐项ID/source/全部静态命中及排除理由见原件，29行CSV保英雄护符null。</div>
        <div class="text-gray-300">旧一般礼物和琴圣领取消费者使用bool真值转换，不是新严格收据；本轮不偷偷改变旧历史兼容。已有物品、赢Boss、职业解锁、当前持有或私seed均不自动转为新领取凭据。满包重试仍须先真正交付再标记。</div>
        <div class="font-bold text-amber-200 text-[11px]">§2 默认选择决议与优先级</div>
        <div class="text-gray-300">采用“保真实旧来源，新增规则只在新命名空间”的路线：</div>
        <ol class="space-y-1 text-gray-300">
          <li>1. 保阿波罗琴圣、靴子两来源、村正鬼宫；不改已批准面板、效果、职业、价格或四副手白名单。</li>
          <li>2. 新彩尾首版只规划7条兑换；银色保留原稿第8映射和村正线索，不创建可消费币或新2086领取渠道。它不是另一种宝箱补领，不拿旧持有或旧胜利兑换银尾。</li>
          <li>3. 封印祭坛只规划11件新神兵。阿波罗石台作为琴圣来源说明，不扣解封点、不发琴；四石板新增额度 3/3/3/2，总11。这是为保既有阿波罗来源明确作出的项目适配，原文“每块3／共12”不冒称被原样实现，也不留一个无用途点数。</li>
          <li>4. 首版按 当前周目一次 管理新领取与每色兑换；不擅加账号／跨周目唯一池。不新增刷取概率、八场吉尔伽美什、月球重复神兵、强制新资产或新菜单。</li>
          <li>5. 当前选择仍是只规划。完整交易/三档/周目协议先固定；物理来源、数值币ID、地图/NPC/遭遇绑定未获证实的部分作为实施前缺项，不能用合同直接生成生产掉落或奖励。</li>
        </ol>
        <div class="text-[10px] text-gray-400">按 VOL.16 §1 / §2 原文展示；本卷仍是只规划合同，展示不代表已授予实施。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol16-relics-ngplus>
        <div class="font-bold text-fuchsia-300 text-sm">🎀 VOL.16 §5 两遗物、五专属与未绑定来源 &amp; §8 NG+ 与唯一性（原文展示）</div>
        <div class="font-bold text-fuchsia-200 text-[11px]">§5 两遗物、五专属与未绑定来源</div>
        <div class="text-gray-300">2111 Ribbon只规划一次未来侧试炼后另行实际领取1件；2112 Genji只规划一次未来源氏挑战后实际领取1件，不在本版复制八场遭遇或稀有偷盗。原稿SQ-10、石板附奖、EX缎带×2、吉尔伽美什终战偷护手的来源有冲突，本版统一不实施这些额外投放；具体map/encounter/provider未绑定，不凭章节名推定为现有Boss。已批准缎带九免、源氏四武器双持不改，英雄护身符身份与来源继续null。</div>
        <div class="text-gray-300">2120–2124各本人记忆试炼一次后领取1件，logical trial为 origin_void / palace_prayer / dragon_peak / dragoon_tomb / light_crystal。原稿五处地名与88–92节拍不是实际关卡ID；当前王宫/陵墓/龙巢名字相近也不能顶替。各trial的真实地图、胜利/非战斗完成事件及领奖对象未定义，故没有活动领奖源。没有新Boss战、主线动作或新自然存档。未来试炼完成只产生资格，成功入包才标领取；背包满保资格可重试，重新查看已领不补发；不写职业或教学权限。</div>
        <div class="font-bold text-fuchsia-200 text-[11px]">§8 NG+ 与唯一性</div>
        <div class="text-gray-300">采用当前周目一次，不加全账号池。沿现NG+保留真实背包/已装备传奇（封存仍是实体）；将来已注册的未消费彩尾按普通非关键物品保留，不自动生成。四石板/解封点和新领取组件在新周目清零，设置新cycle；这允许完成新周目条件后再次合法领取，不把“曾持有”当领取、不跨周目给免费奖。原槽不改，旧琴圣／宝箱随现Story reset规则，不为2079两来源加全球互斥。</div>
        <div class="text-gray-300">普通读档A→B不是NG+，必须精确恢复B的币/实体/收据，不重领也不扣第二次。数量与背包9999容量照旧；未来如要跨周目唯一属于独立经济改动，本版不包含。</div>
        <div class="text-[10px] text-gray-400">按 VOL.16 §5 / §8 原文展示；本卷仍是只规划合同，未绑定的来源不补写。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-pink-500/30 space-y-2 text-xs" data-vol16-seals-tails-components>
        <div class="font-bold text-pink-300 text-sm">🔑 VOL.16 §3 封印11件与石板额度、§4 七色兑换与银色例外、§6 事务与回滚、§7 新组件与旧档、§9 实施前缺项、附录 A 速查（原文展示）</div>
        <div class="font-bold text-pink-200 text-[11px]">§3 封印11件与石板额度协议</div>
        <div class="text-gray-300">奖励集合固定2100..2110，与实际source逐项相符。四来源用稳定逻辑键pyramid/island_shrine/great_trench/istory_falls，不用相互冲突的“海火土虚无”元素名决定实际关卡。原稿穆亚金字塔／孤岛神殿／大海沟／伊斯托里瀑布为文案候选，当前生产map/receipt/敌组均未绑定。沉没水神殿另称第四石板，月之地下溪谷另称十二神兵，均不自动变成新增副本或第二份奖励。</div>
        <div class="text-gray-300">未来活动需worlds_merged_twilight严格true，再通过已注册的真实来源完成收据；world_split、章节编号、完成ch11某节拍或读旧胜利档都不是四石板。首版石板以领取组件的四个严格bool收据表示，不先发未知数字ID实体；任意唯一石板首次提交增加对应3/3/3/2额度，重复提交不增。未绑定provider只能显示未开放，不授凭据。</div>
        <div class="text-gray-300">available = earned_credits - count(unsealed_true)，始终0..11；无权威独立可改点数字段。所有新11奖励各当前周目一次，任意顺序；选择已领取、取消、没有额度、身份不符或该奖励背包9999均不扣点、不写收据。成功交付1实体与标记一条unsealed必须在同一事务提交；不需要能当下装备，职业封存不妨碍真实持有。</div>
        <div class="text-gray-300">解封11/11与原琴圣实际领取是独立事实；若未来展示“12神兵全收集”，需两者都成立。本轮不增加成就/召唤兽/魔法/隐藏入口等奖励，也不新增原稿金光VFX。</div>
        <div class="font-bold text-pink-200 text-[11px]">§4 七色兑换完整配方与银色例外</div>
        <div tabindex="0" role="region" aria-label="数据表格：颜色／逻辑币键 / 固定奖励 / 花费／产出 / 原稿魔物／区域（仅线索，未绑定ID）" class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-pink-200 border-b border-slate-700">
                <th scope="col" class="py-1 pr-2">颜色／逻辑币键</th>
                <th scope="col" class="py-1 pr-2">固定奖励</th>
                <th scope="col" class="py-1 pr-2">花费／产出</th>
                <th scope="col" class="py-1 pr-2">原稿魔物／区域（仅线索，未绑定ID）</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">粉 legend_tail_v1_pink</td>
                <td class="py-1 pr-2">2113 Axel</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">公主布丁／斗技场西侧孤岛</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">灰 legend_tail_v1_grey</td>
                <td class="py-1 pr-2">2114 Valhalla</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">远古岩兽／叹息之壁</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">红 legend_tail_v1_red</td>
                <td class="py-1 pr-2">2115 Blood Lance</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">奇美拉／迪斯特</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">金 legend_tail_v1_gold</td>
                <td class="py-1 pr-2">2116 Ultima Blade</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">黄金龙／伯特冈雪原</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">蓝 legend_tail_v1_blue</td>
                <td class="py-1 pr-2">2117 Mermaid</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">水皇兽／卢萨尔卡水域</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">黄 legend_tail_v1_yellow</td>
                <td class="py-1 pr-2">2118 Rocket Punch</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">黄金巨兽／荒野沙漠</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">绿 legend_tail_v1_green</td>
                <td class="py-1 pr-2">2119 Tail Auto Crossbow</td>
                <td class="py-1 pr-2">1尾→1件，当前周目一次</td>
                <td class="py-1 pr-2">密林毒龙／穆亚深林</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-gray-300">1:1与当前周目一次是本轮推荐适配，原稿没有给数量/重复政策，不能伪称原值。七逻辑键不是已注册item.id：数值ID、真实SQL命名空间、怪物源ID、掉落组/概率、位置、收藏家节点均null。实际分配前须核JSON+真实私SQL冲突，禁止顺延猜号或占用2100–2124等装备保留空间。莫古利洞穴收藏家目前只有文案，不能把同名Mog/邮差、密西迪亚导师或珍珠商直接改成收藏家。</div>
        <div class="text-gray-300">不拿不死鸟之尾7、蜥蜴尾42、珍珠107、Rat Tail、FF4粉尾铠甲混充FFD彩尾；黄和金分开，灰和银分开；交换ID/source不由调用者文字决定。先展示实际拥有数量、1:1与本周目一次，再用既有游戏内确认交互；取消完全不变。已换色显示已领取，不再次扣尾或提供补领；未来取得更多同色尾也不能重开该周目收据。无G币、赌场币、教师旗或暗改价格。</div>
        <div class="text-gray-300">银尾只显示“村正现由鬼宫5F遗宝取得”的只读关联，不接当前版本数值币、不收尾、不发2086、不把鬼宫boss胜利转兑换收据。若未来必须开银色替代渠道，须先定义与宝箱的共享领取/迁移协议；本合同不预先写旧领取旗或吞旧实例。</div>
        <div class="font-bold text-pink-200 text-[11px]">§6 事务、核源与回滚</div>
        <div class="text-gray-300">当前add_item为void饱和加到9999，remove_item后add没有可回滚事务；现珍珠兑换可重复且没有本合同收据，不能直接复制就称原子交换。未来最小窄服务只接受实际当前场景/近距交互签发的一次性来源票与选择键，从只读配方表重建花费/奖励/收据；不接受caller传amount、item_id、旗或“已经胜利”布尔来授物。</div>
        <div class="text-gray-300">预检真实票/场景/当前party容器代际/周目、合法源配置/装备命名空间、严格有限整数币数和奖励容量、尚未领取、可用石板额度。get_item_count会int/clamp，不能用它证明原始bool、文字、负数/NaN的非法库存是合法数；新事务针对精确币键检查原值，不借机收紧所有旧物品。</div>
        <div class="text-gray-300">快照仅此次将改变的完整inventory与Story（含百科取得旗）、新组件及现相关状态；进入单个重入锁，私下计算新状态，检查“币精确−1、奖励精确+1、收据false→true”后一次发布，最后仅一次inventory/Story通知。失败恢复全部快照、无消费无领取，不吞已装备或封存实体，不临时把装备卸入包。原动态装备资格仍读当前来源。已排队旧票、同值B换档、退树、重复确认及信号回调重入均拒；不在信号回调中发半份奖励。</div>
        <div class="text-gray-300">成功只保证同一内存提交，保持现有正式保存/中断/切图自动档节奏；不自动创建正式槽，不宣称同图兑换后CFG已刷新。切图自动档的两物理帧与当前剧情变化不是同一时间点；未来若要强制即时checkpoint，必须一并定义磁盘双份原子替换和失败补偿，本版不暗加。SQL行/玩家档外文件变更不属于这次纯库存事务。</div>
        <div class="font-bold text-pink-200 text-[11px]">§7 新组件、三档与旧档</div>
        <div class="text-gray-300">未来三个真实入口共用可选legendary_acquisition_progress，内部format_version=1、严格有限整数cycle_index、四tablet bool、11项unsealed bool、7色tail_claims bool、2111/2112/2120..2124领取bool。present v1要求这些集合完整且键精确匹配，每值都为bool；只在整个组件缺失的旧档情形补完整false默认表（见EMPTY_PROGRESS.json，cycle_index=1仅新游戏示例；旧档补空按B自身有效周目重建）。不接受1/"true"/null/数组、未知身份或瞬时票/owner/锁/actor字段。新组件present坏整段在钱包、SQL、Story写入前整份拒，不能truthiness或清空后假装读成功。旧dual/mastery版本不改。</div>
        <div class="text-gray-300">incoming仅据B自身周目和收据核对派生额度，unsealed数量不能超过获得额度；不借A当前物品/旗/演员或NPC票。新组件缺失的旧档继续原入口验证，独立补空新组件、无奖励无消耗，不凭库存/击杀/旧琴圣自动迁移新领取。原modern坏currentjob仍沿原精通validator整份拒；新传奇组件不放宽。旧来源领取旗不被新组件重写。组件是本地进度合同，不冒充防篡改签名。</div>
        <div class="text-gray-300">正式JSON重读与实际LoadSave回调、interrupt/auto真实CFGload+resume分别检验；记录同图剧情/交易后正式槽与切图自动档可以不同，不再错误要求字节或全部CFG相等。验证保存时刻完整payload/CFG分项后再断言，避免失败后丢关键字段。</div>
        <div class="font-bold text-pink-200 text-[11px]">§9 实施前缺项与未来QA</div>
        <div class="text-gray-300">本合同可评审交易、额度和持久化协议，尚非可直接部署的取得包。实施前必需：7真实币ID与私SQL冲突检查、7掉落producer绑定（包含明确概率及敌组/区域）、Collector实际地图/节点/位置/门禁、四tablet真实provider、11石台实体来源、两遗物与五个人trial真实完成/领取绑定。未知项全为null，不通过选择推荐来伪造源事实；用户当前只规划的范围也没有因此扩大。</div>
        <div class="text-gray-300">未来分阶段：先做只读注册表/组件与受控原子服务；再核已存在场景是否有可复用真实交互位置；最后按已明确的来源绑定分别恢复取得流程。未绑定节点不能签票、无合法producer不能掉币、没有地图不挂入口。需要新图或自然主线/遭遇时保持原暂停边界，不借隔离名义推进。</div>
        <div class="text-gray-300">13组未来验收合同见qa-contract.json，均runtime_executed=false：取消/不足/满包/注入失败/信号重入/旧票、7精确配方与假币、重复/点数/旧三来源、四源不同提交顺序、封存/同值B/坏组件前置拒、NG+、actual三档及闭producer→4原件SHA→新PID consumer不重授，并完整恢复私DB/SQL8/GS变量meta/Story/9bytes/auto/场景/ownedPID-profile-project。不得用离线模拟当自然经济、真实UI或Ready。</div>
        <div class="font-bold text-pink-200 text-[11px]">附录 A.1 29 项传奇装备分类与状态总表</div>
        <div class="text-gray-400 italic">本附录仅对正文已确定的只规划合同（无实施授权、无运行资格）做结构化速查整理；所有未绑定的生产字段保持 null，不分配占位 SQL 数字或虚构地图。</div>
        <div tabindex="0" role="region" aria-label="数据表格：分类 / 装备 ID 区间 / 数量 / 当前状态与合同规定" class="overflow-x-auto">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-pink-200 border-b border-slate-700">
                <th scope="col" class="py-1 pr-2">分类</th>
                <th scope="col" class="py-1 pr-2">装备 ID 区间</th>
                <th scope="col" class="py-1 pr-2">数量</th>
                <th scope="col" class="py-1 pr-2">当前状态与合同规定</th>
                <th scope="col" class="py-1 pr-2">生产来源绑定</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">已确认旧来源（保留）</td>
                <td class="py-1 pr-2">2077 阿波罗之琴；2079 赫尔墨斯靴；2086 村正</td>
                <td class="py-1 pr-2">3</td>
                <td class="py-1 pr-2">保持原琴圣整套来源（piano_master_reward_claimed）、靴子双渠道（30,000G 商贩 + 鬼宫宝箱）、村正鬼宫 5F 单次宝箱（chest_oni_tomb_muramasa）</td>
                <td class="py-1 pr-2">已在生产文本确认</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">封印祭坛新神兵</td>
                <td class="py-1 pr-2">2100..2110</td>
                <td class="py-1 pr-2">11</td>
                <td class="py-1 pr-2">四石板逻辑键 pyramid / island_shrine / great_trench / istory_falls 额度 3 / 3 / 3 / 2（总 11）；阿波罗石台仅作琴圣说明不扣点；当前周目各领 1 次</td>
                <td class="py-1 pr-2">null（未绑定地图/敌组）</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">七色尾巴兑换</td>
                <td class="py-1 pr-2">2113..2119（粉/灰/红/金/蓝/黄/绿）</td>
                <td class="py-1 pr-2">7</td>
                <td class="py-1 pr-2">逻辑币键 legend_tail_v1_* 按 1 尾 → 1 件、当前周目各换 1 次；银尾仅显示村正鬼宫 5F 只读线索，不建币不发 2086</td>
                <td class="py-1 pr-2">null（币 ID / 掉落 / 收藏家均 null）</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">两件终极遗物</td>
                <td class="py-1 pr-2">2111 Ribbon；2112 Genji</td>
                <td class="py-1 pr-2">2</td>
                <td class="py-1 pr-2">规划未来独立试炼 / 源氏挑战后各实际领取 1 件；不复制八场遭遇或额外投放</td>
                <td class="py-1 pr-2">null</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">五件主角专属</td>
                <td class="py-1 pr-2">2120..2124</td>
                <td class="py-1 pr-2">5</td>
                <td class="py-1 pr-2">逻辑试炼 origin_void / palace_prayer / dragon_peak / dragoon_tomb / light_crystal 完成后各领 1 件；满包保留资格可重试</td>
                <td class="py-1 pr-2">null</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">暂缓项</td>
                <td class="py-1 pr-2">英雄护身符</td>
                <td class="py-1 pr-2">1</td>
                <td class="py-1 pr-2">尚无正式身份 ID，伤害上限方案继续暂缓</td>
                <td class="py-1 pr-2">null</td>
              </tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300">
                <td class="py-1 pr-2">合计</td>
                <td class="py-1 pr-2"></td>
                <td class="py-1 pr-2">29</td>
                <td class="py-1 pr-2">28 项有正式身份 + 1 项 null</td>
                <td class="py-1 pr-2"></td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="text-gray-400 italic">官网经济页对四石板额度与 29 件分类卡的对照见本卷 §11。那是额度滑杆演示，不是领取或兑换运行时，也不能把未绑定来源写成已经落地。</div>
        <div class="font-bold text-pink-200 text-[11px]">附录 A.2 legendary_acquisition_progress v1 组件结构草案</div>
        <pre tabindex="0" role="region" aria-label="传奇 v1 进度 Schema JSON" class="p-2 rounded bg-slate-900/90 border border-slate-800 text-[10px] font-mono text-gray-300 overflow-x-auto">{
  "format_version": 1,
  "cycle_index": 1,
  "tablets": {
    "pyramid": false,
    "island_shrine": false,
    "great_trench": false,
    "istory_falls": false
  },
  "unsealed": {
    "2100": false, "2101": false, "2102": false, "2103": false,
    "2104": false, "2105": false, "2106": false, "2107": false,
    "2108": false, "2109": false, "2110": false
  },
  "tail_claims": {
    "pink": false, "grey": false, "red": false, "gold": false,
    "blue": false, "yellow": false, "green": false
  },
  "relic_claims": {
    "2111": false, "2112": false
  },
  "personal_claims": {
    "2120": false, "2121": false, "2122": false, "2123": false, "2124": false
  }
}</pre>
        <div class="font-bold text-pink-200 text-[11px]">附录 A.3 严格校验与事务铁律速查</div>
        <ul class="space-y-1 text-gray-300">
          <li>严格类型校验：present 的 v1 组件要求所有集合完整且键精确匹配、值严格为 bool；出现 1、&quot;true&quot;、null、数组、未知键或 count(unsealed_true) &gt; earned_credits 时，在写入钱包 / SQL / Story 前整份拒绝。</li>
          <li>旧档缺省补齐：仅在整个 legendary_acquisition_progress 组件缺失的旧档上补全 false 默认表（cycle_index 取该档自身有效周目），不凭库存或旧击杀自动迁移领取状态。</li>
          <li>原子交换与重入锁：单次兑换在重入锁内校验「币精确 -1、奖励精确 +1、收据 false -&gt; true」，任一步失败则完整恢复快照，不在信号回调中发放半份奖励。</li>
        </ul>
        <div class="text-[10px] text-gray-400">按 VOL.16 §3 / §4 / §6 / §7 / §9 与附录 A.1～A.3 原文展示；本卷仍是只规划合同，未绑定的来源保持 null，不补写。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-3 text-xs" data-vol05-macro-shops>
        <div class="font-bold text-emerald-300 text-sm">🏪 VOL.05 §3 宏观经济与城镇商店进阶货架（原文展示）</div>
        <div class="text-gray-300">§3.1 Gold Drop = BaseGold × (1 + BattleDangerLevel / 10) × Multiplier。普通战斗平均：前中期 20～200 Gil，后期 500～2000 Gil，虚无与 EX 迷宫可达 5000～10000 Gil。全域回购折旧按原购入价 50%。掷金击为终局通货紧缩调控阀。</div>
        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2">
          <div v-for="t in vol05ShopShelves" :key="t.tier" class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800">
            <div class="font-bold text-white">{{ t.tier }}</div>
            <div class="text-amber-200 text-[11px]">{{ t.place }}</div>
            <div class="text-gray-300 text-[11px] mt-1">{{ t.goods }}</div>
          </div>
        </div>
        <div class="text-[10px] text-rose-300">§3.2 T4 条文含「万灵药」与 §5.1 / ECO-C04 赌场口径冲突仍待裁定；本块只照录 §3.2 原文货架，不关闭 ECO-C01～C04。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-emerald-500/30 space-y-2 text-xs" data-vol05-macro-shops-original>
        <div class="font-bold text-emerald-300 text-sm">VOL.05 §3 宏观经济循环模型与商店阶梯货架（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">3.1 货币产销与通胀抑制模型</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>战役掉落收益曲线：</li>
        </ul>
        <div tabindex="0" role="region" aria-label="Gold Drop 计算公式" class="font-mono text-amber-100 audit-formula">Gold Drop = BaseGold × (1 + BattleDangerLevel / 10) × Multiplier</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
        <div class="text-gray-300">普通战斗平均单场金币产出：前中期 20~200 Gil，后期 500~2000 Gil，虚无与 EX 迷宫可达 5000~10000 Gil。</div>
        </ul>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>全域回购折旧率：城镇商店回购玩家多余装备统一按原购入价的 50% 执行回收，防止刷装无限复利。</li>
          <li>掷金击消耗对冲（Gil Toss Sink）：武士“掷金击”以全屏消耗大额金币转化为真实伤害为代价，作为游戏终局最强力的通货紧缩调控阀。</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">3.2 城镇商店进阶货架演变</div>
        <ol class="list-decimal pl-5 space-y-0.5 text-gray-300">
          <li>Tier 1（新手村 / 宁静村）：短剑、青铜铠甲、回复药、解毒草、1阶白黑魔法（火球、小治疗）。</li>
          <li>Tier 2（海港 / 沃鲁斯城）：秘银剑、铁盾、羽毛帽、以太、凤凰尾羽、2阶魔法（冰冻、加速）。</li>
          <li>Tier 3（蒸汽城堡 / 卡尔纳克）：冰之剑、火之杖、轻量甲、闪避斗篷、3阶魔法（核爆前置、电击）。</li>
          <li>Tier 4（帝国都市 / 穆亚森林）：珊瑚之剑、钻石锁子甲、反射之环、万灵药、4阶中级魔法。</li>
          <li>Tier 5（幻影隐秘之村禁忌黑市）：源氏系列、魔术师之帽、风魔手里剑、5~6阶黑白魔法、至圣神圣与至暗核爆。</li>
        </ol>
        <div class="text-[10px] text-rose-300">§3.2 T4 条文含「万灵药」，与 §5.1 / ECO-C04 赌场口径的冲突仍待裁定；此处只照录原文，不关闭 ECO-C01～C04。公式改写为单行可读形式。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol05-mirage-village>
        <div class="font-bold text-fuchsia-300 text-sm">🐑 VOL.05 §4.1 幻影之村时空异化暗门（原文展示）</div>
        <div class="text-gray-300">空间特征：表面上是一座被时钟齿轮冻结、居民全是羊与猪的死寂废墟。</div>
        <div class="text-gray-300">暗门：酒馆吧台后方隐形穿透墙面可开启禁忌魔导黑市；民宅烟囱滑入地下室可进入盗贼隐秘黑市（小偷手套与烟雾弹）。</div>
        <div class="text-gray-300">环球长跑：地下与神秘学者对话，骑黄色陆行鸟绕世界一周返回，获「长跑大师之证」与「赫尔墨斯之靴（Hermes Sandals - 常驻加速）」。</div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §4.1 原文展示；不是可进入的黑市运行时。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-fuchsia-500/30 space-y-2 text-xs" data-vol05-mirage-village-original>
        <div class="font-bold text-fuchsia-300 text-sm">VOL.05 §4.1 幻影之村（Mirage Village）的时空异化暗门（原文照录）</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>空间特征：表面上是一座被时钟齿轮冻结、居民全是羊与猪的死寂废墟。</li>
          <li>暗门探索：从酒馆吧台后方的隐形穿透墙面绕到酒馆老板身后，可开启禁忌魔导黑市；从民宅烟囱滑入地下室，可进入盗贼隐秘黑市（售卖小偷手套与烟雾弹）。</li>
          <li>环球长跑挑战：在村庄地下与神秘学者对话，骑乘黄色陆行鸟完成绕世界一周长跑后返回，可获得“长跑大师之证”与顶级饰品“赫尔墨斯之靴（Hermes Sandals - 常驻加速）”。</li>
        </ul>
        <div class="text-[10px] text-gray-400">按 VOL.05 §4.1 原文照录；上方卡片为摘录。不是可进入的黑市运行时。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-teal-500/30 space-y-2 text-xs" data-vol05-price-bands>
        <div class="font-bold text-teal-300 text-sm">🏷 VOL.05 §5.1 五阶商店价格带（原文展示）</div>
        <div tabindex="0" role="region" aria-label="数据表格：商店阶 / 代表城镇 / 武器价格带 / 防具价格带" class="overflow-x-auto max-h-64 overflow-y-auto">
          <table class="w-full text-left border-collapse text-[11px]">
            <thead>
              <tr class="text-teal-200 border-b border-slate-700 sticky top-0 bg-slate-950">
                <th scope="col" class="py-1 pr-2">商店阶</th>
                <th scope="col" class="py-1 pr-2">代表城镇</th>
                <th scope="col" class="py-1 pr-2">武器价格带</th>
                <th scope="col" class="py-1 pr-2">防具价格带</th>
                <th scope="col" class="py-1 pr-2">魔法价格带</th>
                <th scope="col" class="py-1">常备消耗品</th>
              </tr>
            </thead>
            <tbody>
              <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">T1</td><td class="py-1 pr-2 text-gray-300">宁静村</td><td class="py-1 pr-2 text-amber-200">50 ~ 300</td><td class="py-1 pr-2 text-amber-200">30 ~ 250</td><td class="py-1 pr-2 text-amber-200">100 ~ 300</td><td class="py-1 text-gray-300">回复药 30、解毒草 20</td></tr>
              <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">T2</td><td class="py-1 pr-2 text-gray-300">沃鲁斯城 / 海港</td><td class="py-1 pr-2 text-amber-200">400 ~ 1,500</td><td class="py-1 pr-2 text-amber-200">300 ~ 1,200</td><td class="py-1 pr-2 text-amber-200">600 ~ 1,500</td><td class="py-1 text-gray-300">以太 300、凤凰尾羽 500</td></tr>
              <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">T3</td><td class="py-1 pr-2 text-gray-300">卡尔纳克</td><td class="py-1 pr-2 text-amber-200">1,800 ~ 5,000</td><td class="py-1 pr-2 text-amber-200">1,500 ~ 4,500</td><td class="py-1 pr-2 text-amber-200">2,000 ~ 5,000</td><td class="py-1 text-gray-300">高级回复药 360</td></tr>
              <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">T4</td><td class="py-1 pr-2 text-gray-300">穆亚森林 / 帝国都市</td><td class="py-1 pr-2 text-amber-200">6,000 ~ 15,000</td><td class="py-1 pr-2 text-amber-200">5,000 ~ 12,000</td><td class="py-1 pr-2 text-amber-200">6,000 ~ 12,000</td><td class="py-1 text-gray-300">万灵药 ✘（不出售，仅掉落 / 赌场）</td></tr>
              <tr class="border-b border-slate-800/80 align-top"><td class="py-1 pr-2 text-white">T5</td><td class="py-1 pr-2 text-gray-300">幻影之村黑市</td><td class="py-1 pr-2 text-amber-200">20,000 ~ 60,000</td><td class="py-1 pr-2 text-amber-200">18,000 ~ 50,000</td><td class="py-1 pr-2 text-amber-200">20,000 ~ 60,000</td><td class="py-1 text-gray-300">高级以太 1,500</td></tr>
            </tbody>
          </table>
        </div>
        <div class="text-[10px] text-amber-200/90">与 §3.2 冲突提示：§3.2 第 4 条把「万灵药」列入 T4 货架，而 VOL.07 §6.3 定为赌场兑换品。本表暂按「T4 不出售」处理；ECO-C04 仍待裁定。</div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §5.1 原文展示。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol05-buyback>
        <div class="font-bold text-orange-300 text-sm">💱 §5.3 回购规则补充（原文展示）</div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-1.5">
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">统一回购率：原购入价 50%（§3.1）</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">非卖品：无标价掉落品按「同阶同类武器均价 × 50%」回购</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">禁止出售：关键道具、十二封印神兵、五大主角专属神兵</div>
          <div class="p-2 rounded bg-slate-900/90 border border-slate-800 text-gray-300">二次确认：售出稀有度 ★4 以上道具时弹框确认</div>
        </div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §5.3 原文展示；不关闭 ECO-C01～C04。下方 BaseGold 推演仍非掉落运行时。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol05-price-conflict-note-original>
        <div class="font-bold text-orange-300 text-sm">VOL.05 §5.1 表后「与 §3.2 冲突提示」（原文照录）</div>
        <div class="text-gray-400 italic">与 §3.2 冲突提示：§3.2 第 4 条把「万灵药」列入 T4 货架，而 07 卷 §6.3 把万灵药定为赌场兑换品（500 代币）。本表暂按「T4 不出售」处理，待策划裁定。</div>
        <div class="text-[10px] text-gray-400">原文照录 VOL.05 §5.1 表后第一条说明。上方价格带下方的冲突提示是缩写；ECO-C04 仍待策划裁定，照录不关闭该冲突。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol05-price-buyback-notes-original>
        <div class="font-bold text-orange-300 text-sm">VOL.05 §5.1 / §5.2 / §5.3 表后官网对照说明（原文照录）</div>
        <div class="font-bold text-cyan-100 text-[11px]">§5.1 表后说明</div>
        <div class="text-gray-400 italic">官网 T1～T5 价格带展示对照见本卷 §10（含魔法价格带列）。ECO-C04 仍待裁定，本表「T4 不出售」只是暂处理。</div>
        <div class="font-bold text-cyan-100 text-[11px]">§5.2 表后说明</div>
        <div class="text-gray-400 italic">官网经济页工坊（#vol05-vol16-contract-studio）已展示本表 BaseGold 五档与招财猫倍率不叠加滑杆；掷金击与 50% 回购对照见本卷 §11。那是展示台，ECO-AC-03 / 04 不能据此写成引擎已通过。</div>
        <div class="font-bold text-cyan-100 text-[11px]">§5.3 表后说明</div>
        <div class="text-gray-400 italic">官网 50% 向下取整回购测算对照见本卷 §11。非卖品均价回购、禁售列表与 ★4 弹窗在台上只有条文或未实现，不能写成 ECO-AC-01 / 02 已在引擎通过。</div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §5.1 / §5.2 / §5.3 表后说明原文照录；ECO-C04 仍待裁定。</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-orange-500/30 space-y-2 text-xs" data-vol05-gil-toss-original>
        <div class="font-bold text-orange-300 text-sm">VOL.05 §6 掷金击消耗公式（原文照录）</div>
        <div tabindex="0" role="region" aria-label="掷金击消耗公式" class="font-mono text-amber-100 audit-formula">Damage_per_target = GilSpent / N_targets,&nbsp;&nbsp;GilSpent = CasterLevel × 50</div>
        <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
          <li>伤害无视防御与属性，不可暴击；上限 9999 / 目标（与 04 卷超限成长无关，本技能单独限幅）。</li>
          <li>金币不足 GilSpent 时指令置灰，不允许按剩余金币打折释放。</li>
          <li>示例：Lv 80 武士对 3 个敌人掷金 → 消耗 4,000 Gil，每个目标约 1,333 伤害。</li>
        </ul>
        <div class="text-gray-400 italic">官网掷金击计算器对照见本卷 §11。那是滑杆演示，不是战斗指令运行时，也不能写成 ECO-AC-05 已在引擎通过。</div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §6 原文照录；公式改写为单行可读形式。此处只展示原文，不改动掷金击计算器。</div>
      </div>

      <!-- VOL.05 §5.2 BaseGold 档位与招财猫倍率（非引擎） -->
      <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/25 space-y-3">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
          <div class="font-bold text-amber-300 text-sm">📊 VOL.05 §5.2 BaseGold 区域档位与招财猫倍率（ECO-AC-03 / 04 展示）</div>
          <div class="text-[11px] text-gray-400">期望单场 = BaseGold × Danger 相关公式预览 · Multiplier 默认 1.0</div>
        </div>
        <div tabindex="0" role="region" aria-label="数据表格：区域档 / BattleDangerLevel / BaseGold / 期望单场（Multiplier = 1）" class="overflow-x-auto">
          <table class="w-full text-left text-[11px] border-collapse">
            <thead>
              <tr class="border-b border-slate-800 text-gray-400">
                <th scope="col" class="py-1.5 pr-2">区域档</th>
                <th scope="col" class="py-1.5 px-2 font-mono">BattleDangerLevel</th>
                <th scope="col" class="py-1.5 px-2 font-mono">BaseGold</th>
                <th scope="col" class="py-1.5 px-2">期望单场（Multiplier = 1）</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in baseGoldTiers" :key="row.zone" class="border-b border-slate-800/80 text-slate-200">
                <td class="py-1.5 pr-2 font-semibold text-amber-200">{{ row.zone }}</td>
                <td class="py-1.5 px-2 font-mono text-cyan-300">{{ row.danger }}</td>
                <td class="py-1.5 px-2 font-mono text-emerald-300">{{ row.baseGold }}</td>
                <td class="py-1.5 px-2 text-gray-300">{{ row.expected }}</td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 text-xs">
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800 space-y-1">
            <div class="text-gray-400">招财猫饰品件数（演示）</div>
            <div class="flex items-center justify-between">
              <span class="font-mono font-bold text-amber-300">{{ manekiCount }} 件</span>
              <n-slider id="economy-maneki-count" name="economy-maneki-count" v-control-id v-control-label="'招财猫饰品件数（演示）'" v-model:value="manekiCount" :min="0" :max="3" :step="1" class="w-28" />
            </div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800">
            <div class="text-gray-400">生效 Multiplier</div>
            <div class="font-mono font-black text-cyan-300 text-lg mt-0.5">{{ manekiMultiplier.toFixed(1) }}</div>
            <div class="text-[10px] text-gray-400">有 ≥1 件则为 2.0，否则 1.0</div>
          </div>
          <div class="p-2.5 rounded-lg bg-slate-900/90 border border-slate-800">
            <div class="text-gray-400">叠加规则（§5.2）</div>
            <div class="text-emerald-300 font-semibold mt-0.5">{{ manekiStackNote }}</div>
            <div class="text-[10px] text-gray-400">同一战斗多件同类饰品不叠加</div>
          </div>
        </div>
      </div>
        <div class="p-3 rounded-lg bg-slate-900/60 border border-amber-500/20 space-y-1 text-xs" data-vol05-multiplier-note-original>
          <div class="font-bold text-amber-200 text-[11px]">VOL.05 §5.2 Multiplier 说明（原文照录）</div>
          <ul class="list-disc pl-5 space-y-0.5 text-gray-300">
            <li>Multiplier 默认 1.0；装备「招财猫」类饰品为 2.0；同一战斗多件同类饰品不叠加。</li>
          </ul>
          <div class="text-[10px] text-gray-400">上方档位表与招财猫滑杆是展示台，说明文字为概括。此处按 public/vble-docs/05_EQUIPMENT_ECONOMY.md §5.2 表格下方原文照录。照录不表示掉落倍率已在引擎实现。</div>
        </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-amber-500/30 space-y-2 text-xs" data-vol16-delivery-next-original>
      <div class="font-bold text-amber-300 text-sm">📦 VOL.16 §10 本轮交付和续点（原文照录）</div>
      <div class="space-y-1.5">
      <div class="font-bold text-emerald-300 text-sm">10. 本轮交付和续点</div>
      <div class="text-gray-300 leading-relaxed">只交付合同、29行清单、已决定的设计机器表、三独立审计六原件、587依赖SHA与静态校验；无生产/测试代码改动，无引擎/SQL/profile/存档/战斗/资产操作。源表原ID小数<code>2086.0</code>曾使独立离线构建KeyError，写文件前失败后已按<code>str(int(id))</code>修脚本、JSON/SHA通过；不是游戏业务红或运行证明。</div>
      <div class="text-gray-300 leading-relaxed">下一步限本规划范围的静态复核和文档归档。后续若恢复实施，先补上述真实来源绑定，不能把推荐默认当作解除主线、16场、新资产或只规划边界。无需再请真人逐项选本合同已决定的参数。</div>
      </div>
      <div class="text-[10px] text-gray-400">按 VOL.16 §10「本轮交付和续点」原文照录；本卷仍是只规划合同，没有实施授权或运行资格。</div>
    </div>
    <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol16-portal-section11-original>
        <div class="font-bold text-cyan-100 text-[11px]">11. 门户站点对照：29 件分类卡与四石板额度演示（非引擎运行时）</div>
        <div class="text-gray-400 italic">官网经济页工坊（v2.2.363，#vol05-vol16-contract-studio）左栏对照本卷 §3、§7 与附录 A。本卷正文仍是<strong class="text-gray-100">只规划合同</strong>（无实施授权、无运行资格）。该栏只演示「解封数不得超过已获额度」这一条，<strong class="text-gray-100">不是</strong> legendary_acquisition_progress 的完整校验器，更不是存档/钱包/SQL 运行时。掷金击与回购测算见《05_EQUIPMENT_ECONOMY.md》<strong class="text-gray-100">§11</strong>。</div>
        <ul class="list-disc pl-4 space-y-1 text-gray-300">
          <li><strong class="text-gray-100">入口</strong>：/vble/economy#vol05-vol16-contract-studio</li>
          <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/EconomyView.vue（tabletConfigs / earnedTabletCredits / isUnsealSchemaValid / legendary29Categories）</li>
        </ul>
        <div class="font-bold text-cyan-100 text-[11px]">11.1 已实现（官网展示）</div>
        <div tabindex="0" role="region" aria-label="数据表格：合同 / 官网行为 / 说明" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">合同</th><th scope="col" class="py-1 pr-2">官网行为</th><th scope="col" class="py-1 pr-2">说明</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">四石板逻辑键与 3/3/3/2 额度</td><td class="py-1 pr-2">按钮键为 pyramid / island_shrine / great_trench / istory_falls，额度 3 / 3 / 3 / 2</td><td class="py-1 pr-2">显示名写作「金字塔石板」「孤岛神殿石板」「大海沟石板」「伊斯托利石板」。§3 文案候选是「伊斯托里瀑布」；只照录用字，不改逻辑键</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">解封数不超过已获额度</td><td class="py-1 pr-2">默认三块石板开启、瀑布关闭（额度 9），已领滑杆默认 6，显示「校验通过 (6/9 额度)」；已领 &gt; 额度时显示「整份拒绝」</td><td class="py-1 pr-2">默认开哪些石板、默认已领 6 只是台上初值，不是附录 A.2 的全 false 示例，也不是真实收据。重复提交不加额度、未绑定 provider 不授凭据等规则<strong class="text-gray-100">没有</strong>做成交互。现于七色兑换推演下方加四石板收据提交推演：四块石板各有「提交收据」；provider 未绑定时显示未开放且不授凭据；勾选「provider 已绑定」（仅展示用假设）后，首次提交按 3/3/3/2 增加已获额度，同一石板重复提交额度不增</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">附录 A.1 29 件分类</td><td class="py-1 pr-2">四张卡合计 3+11+7+8=29</td><td class="py-1 pr-2">台上把「两件遗物 / 五件专属 / 暂缓护身符」合成一张「8 件」卡，区间只写 2111..2112 / 2120..2124；英雄护身符仍无正式 ID，状态仍为暂缓。银尾只读线索有写到，但没有 7 色兑换交互（同页后续尾巴沙盘不属于本工坊）。现于严格 bool 推演下方加七色兑换推演：粉 / 灰 / 红 / 金 / 蓝 / 黄 / 绿各一「兑换」按钮，按 §4 给固定奖励 2113～2119，当前周目各换 1 次，再点提示已换过；「新周目」清空记录。银尾不设按钮</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">11.2 未纳入或不得误读</div>
        <div tabindex="0" role="region" aria-label="数据表格：对象 / 出处 / 当前状态" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">对象</th><th scope="col" class="py-1 pr-2">出处</th><th scope="col" class="py-1 pr-2">当前状态</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">完整 v1 组件（format_version、cycle_index、11 个 unsealed bool、7 色 tail_claims、遗物/专属领取、严格 bool 类型）</td><td class="py-1 pr-2">§7、附录 A.2 / A.3</td><td class="py-1 pr-2">台上没有 JSON、没有 1 / "true" / null 拒件演示。现于分类卡下方加严格 bool 校验推演：样例按钮「全部 bool」「值为 1」「值为 "true"」「值为 null」「值为数组」「未知身份」「瞬时字段 owner」「整个组件缺失（旧档）」，坏值显示整份拒绝，旧档缺失显示补完整 false 默认表。样例只列被检查字段。所谓「原子校验器」只检查件数</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">生产地图、敌组、币 ID 绑定</td><td class="py-1 pr-2">§3、附录 A.1</td><td class="py-1 pr-2">仍为 null。开关石板不等于已授凭据。现于左右两栏之后按 §1 / §2 原文加 3 身份／4 渠道取得证据表、其余 25 项说明与五条默认选择决议；并在其后按 §5 / §8 原文加两遗物、五专属与未绑定来源说明及 NG+ 与唯一性规则；并在其后按 §3 / §4 / §6 / §7 / §9 与附录 A.1～A.3 原文加封印11件与石板额度协议、七色兑换完整配方与银色例外、事务核源与回滚、新组件三档与旧档、实施前缺项与未来 QA、29 项分类总表、v1 组件结构草案与严格校验铁律展示</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">把本演示写成引擎已实现领取</td><td class="py-1 pr-2">正文「只规划」</td><td class="py-1 pr-2">禁止。active_runtime_entries 仍为空</td></tr>
          </tbody>
        </table></div>
        <div class="font-bold text-cyan-100 text-[11px]">11.3 门户展示验收对照</div>
        <div tabindex="0" role="region" aria-label="数据表格：编号 / 验收项 / 判定方式（针对官网经济工坊左栏，不是引擎，亦不授予实施）" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
          <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">验收项</th><th scope="col" class="py-1 pr-2">判定方式（针对官网经济工坊左栏，不是引擎，亦不授予实施）</th></tr></thead>
          <tbody>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">LEG-PORTAL-01</td><td class="py-1 pr-2">四键额度与 29 件分类可对上附录 A.1</td><td class="py-1 pr-2">可见 3/3/3/2 与逻辑键；四卡件数之和为 29，护身符仍标暂缓</td></tr>
            <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">LEG-PORTAL-02</td><td class="py-1 pr-2">仅演示「解封数 &gt; 额度则拒绝」</td><td class="py-1 pr-2">默认前三石板已持、瀑布未持（额度 9）、已领 6，显示通过（6/9）；把已领调到 10 显示整份拒绝。不得据此声称 A.3 全套校验已落地</td></tr>
          </tbody>
        </table></div>
      <div class="text-[10px] text-gray-400">按 VOL.16 §11～§11.3 原文照录；门户对照说明，展示不代表验收已通过。本卷正文仍是只规划合同。</div>
    </div>
      <div class="p-4 rounded-xl bg-slate-950/85 border border-violet-500/30 space-y-2 text-xs" data-vol05-portal-section11-original>
          <div class="font-bold text-cyan-100 text-[11px]">11. 门户站点对照：掷金击与 50% 回购测算（非引擎运行时）</div>
          <div class="text-gray-400 italic">官网经济页工坊（v2.2.363，#vol05-vol16-contract-studio）右栏对照本卷 §5.3 / §6。它是滑杆计算器，<strong class="text-gray-100">不是</strong>战斗指令或商店出售运行时，也<strong class="text-gray-100">不能</strong>把台上的 ECO-AC-01 / 02 / 05 标签写成验收已通过。左栏 29 件传奇与四石板额度演示见《16_TAIL_EXCHANGE.md》<strong class="text-gray-100">§11</strong>，本节不重复那张分类卡，也不改写本卷 <strong class="text-gray-100">§9</strong> 调合或 <strong class="text-gray-100">§10</strong> 神兵矩阵。ECO-C01～05 仍待裁定。</div>
          <ul class="list-disc pl-4 space-y-1 text-gray-300">
            <li><strong class="text-gray-100">入口</strong>：/vble/economy#vol05-vol16-contract-studio</li>
            <li><strong class="text-gray-100">实现位置</strong>：src/vble/views/EconomyView.vue（gilTossSpent / gilTossDamagePerTarget / gilTossCanCast / shopSamplePrice）</li>
          </ul>
          <div class="font-bold text-cyan-100 text-[11px]">11.1 已实现（官网展示）</div>
          <div tabindex="0" role="region" aria-label="数据表格：合同 / 官网行为 / 说明" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">合同</th><th scope="col" class="py-1 pr-2">官网行为</th><th scope="col" class="py-1 pr-2">说明</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6 消耗与分摊</td><td class="py-1 pr-2">默认 Lv.80、目标 3，消耗 80×50=4,000，单目标 floor(4000/3)=1,333</td><td class="py-1 pr-2">与本节示例一致。伤害在可释放时才计算，并 min(9999, floor(GilSpent / N))</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6 金币不足置灰</td><td class="py-1 pr-2">钱包 &lt; Lv×50 时显示「金币不足置灰」，伤害栏为 0</td><td class="py-1 pr-2">这是台上标签，不是引擎指令置灰。伤害为 0 只表示未释放，<strong class="text-gray-100">不是</strong>按剩余金币打折</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§6 无视防御、不可暴击、单目标上限 9,999</td><td class="py-1 pr-2">标题写明这些规则</td><td class="py-1 pr-2">等级滑杆最大为 99，此时消耗最多 4,950，本计算器<strong class="text-gray-100">演示不到</strong> 9,999 上限。目标数 1～6、钱包 0～10,000（步进 250）只是台上范围</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">§5.3 / ECO-AC-01 回购 50% 向下取整</td><td class="py-1 pr-2">默认购入价 45,000 → 回购 22,500；公式为 floor(购入价 × 0.5)</td><td class="py-1 pr-2">购入价滑杆 15～60,000（步进 15）是台上范围，不是新的价格带合同</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-AC-02 禁售与 ★4 确认</td><td class="py-1 pr-2">下拉可选关键/封印 2105/专属 2121/★4/普通；禁售项拒绝，★4 点出售弹出确认框</td><td class="py-1 pr-2">文案仍把「十二封印」与区间 2100..2110 写在一起，而《16_TAIL_EXCHANGE.md》该区间是 11 件；本批不把 12 与 11 写成已经统一。弹窗是展示台，不是商店运行时</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">11.2 未纳入或不得误读</div>
          <div tabindex="0" role="region" aria-label="数据表格：对象 / 出处 / 当前状态" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">对象</th><th scope="col" class="py-1 pr-2">出处</th><th scope="col" class="py-1 pr-2">当前状态</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">BaseGold 档位、招财猫倍率不叠加</td><td class="py-1 pr-2">§5.2、ECO-AC-03 / 04</td><td class="py-1 pr-2">工坊底部已列出五档表；招财猫件数 0～3 时 Multiplier 仅在 1.0 / 2.0 间切换（多件不叠加）。仍非掉落运行时。现于五档表上方按 §3.1 / §3.2 / §4.1 原文加通胀公式摘要、五阶货架商品清单与幻影之村暗门/长跑展示；不关闭 ECO-C01～C04。现于幻影之村卡下方按 §5.1 / §5.3 原文加五阶价格带表与回购规则；</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">非卖品按同阶同类均价 ×50% 回购</td><td class="py-1 pr-2">§5.3</td><td class="py-1 pr-2">右栏增加均价滑杆，显示 floor(均价 × 0.5)；有标价回购滑杆仍保留</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">同页后续七色尾巴兑换沙盘、黑市汇率等</td><td class="py-1 pr-2">本页其他区块</td><td class="py-1 pr-2"><strong class="text-gray-100">不属于</strong>本契约工坊</td></tr>
            </tbody>
          </table></div>
          <div class="font-bold text-cyan-100 text-[11px]">11.3 门户展示验收对照</div>
          <div tabindex="0" role="region" aria-label="数据表格：编号 / 验收项 / 判定方式（针对官网经济工坊右栏，不是引擎，亦不关闭 ECO 清单）" class="overflow-x-auto"><table class="w-full text-left border-collapse text-[11px]">
            <thead><tr class="text-cyan-200 border-b border-slate-700"><th scope="col" class="py-1 pr-2">编号</th><th scope="col" class="py-1 pr-2">验收项</th><th scope="col" class="py-1 pr-2">判定方式（针对官网经济工坊右栏，不是引擎，亦不关闭 ECO 清单）</th></tr></thead>
            <tbody>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-10</td><td class="py-1 pr-2">默认示例与 §6 一致</td><td class="py-1 pr-2">Lv.80、3 目标时消耗 4,000、单目标伤害 1,333</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-11</td><td class="py-1 pr-2">金币不足时不可按余额释放</td><td class="py-1 pr-2">默认钱包 5,000 ≥ 消耗 4,000，可释放。把钱包调到 3,750（步进 250）显示置灰、伤害栏为 0；调到刚好等于消耗 4,000 仍可释放（钱包 &gt;= Lv×50）。不得按剩余金币打折</td></tr>
              <tr class="border-b border-slate-800/70 align-top text-gray-300"><td class="py-1 pr-2">ECO-PORTAL-12</td><td class="py-1 pr-2">回购为购入价 50% 向下取整</td><td class="py-1 pr-2">可见 floor(价 × 0.5)；45,000 显示 22,500</td></tr>
            </tbody>
          </table></div>
        <div class="text-[10px] text-gray-400">按 VOL.05 §11 原文照录；门户对照说明，展示不代表验收已通过。单目标 9999 上限不作为新规则实现。</div>
      </div>
    </div>

    <!-- 核心统计概览卡片 -->
    <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4">
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">极罕尾巴神装</div>
        <div class="text-2xl font-black text-amber-400 font-mono mt-1">{{ tailWeaponsList.length }} 具</div>
        <div class="text-[10px] text-gray-400 mt-0.5">隐士洞窟专属传承</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">药剂调合质变式</div>
        <div class="text-2xl font-black text-cyan-400 font-mono mt-1">{{ mixRecipesList.length }} 种神效</div>
        <div class="text-[10px] text-gray-400 mt-0.5">两两融合突破限界</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">生命翻倍上限</div>
        <div class="text-2xl font-black text-emerald-400 font-mono mt-1">200% HP</div>
        <div class="text-[10px] text-gray-400 mt-0.5">巨人之药质变效果</div>
      </div>
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 text-center">
        <div class="text-xs text-gray-400">调合运算核心</div>
        <div class="text-2xl font-black text-purple-400 font-mono mt-1">Godot 4.x</div>
        <div class="text-[10px] text-gray-400 mt-0.5">alchemist_mix_system.gd</div>
      </div>
    </div>

    <!-- 极罕尾巴神器传承矩阵 -->
    <div class="space-y-4">
      <div class="flex items-center justify-between">
        <h2 class="text-xl font-bold text-yellow-300 flex items-center gap-2">
          <span>🦊</span> {{ tailDefinitions.length }} 色尾巴神器传承矩阵 (Tail Contracts)
        </h2>
        <span class="text-xs text-gray-400">击败世界极罕见魔物掉落尾巴并在隐士洞窟兑换</span>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
        <div
          v-for="weapon in tailWeaponsList"
          :key="weapon.id"
          class="p-5 rounded-xl bg-[#121626]/90 border border-slate-800 transition-all duration-300 hover:border-amber-400/50 hover:shadow-[0_0_20px_rgba(245,158,11,0.2)] flex flex-col justify-between"
        >
          <div class="space-y-3">
            <div class="flex items-start justify-between gap-2">
              <div>
                <h3 class="text-base font-bold text-cyan-300">{{ weapon.name }}</h3>
                <span class="text-xs text-gray-400 font-mono">{{ weapon.job }}</span>
              </div>
              <n-tag size="small" type="warning">{{ weapon.type }}</n-tag>
            </div>

            <div class="p-2.5 bg-amber-950/30 border border-amber-900/40 rounded-lg text-xs text-amber-300 flex items-center justify-between">
              <span>🦊 兑换所需素材:</span>
              <span class="font-bold font-mono">{{ weapon.tail_source }}</span>
            </div>

            <div class="space-y-1.5 text-xs">
              <div class="text-gray-300">
                <span class="text-gray-400 font-medium">⚔️ 基础面板:</span>
                <span class="font-mono text-white ml-1">{{ weapon.stats }}</span>
              </div>
              <div class="text-purple-300">
                <span class="text-gray-400 font-medium">✨ 专属特效:</span>
                <span class="ml-1">{{ weapon.effect }}</span>
              </div>
            </div>

            <p class="text-[11px] text-gray-400 leading-relaxed border-t border-slate-800 pt-2.5">
              {{ weapon.origin }}
            </p>
          </div>

          <div class="mt-3 pt-2.5 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400">
            <span>稀有度: {{ weapon.rarity }}</span>
            <span class="flex items-center gap-2">
              <span class="text-amber-400">禁止副手</span>
              <router-link
                :to="'/vble/equipment/' + weapon.id"
                class="text-cyan-300/90 hover:text-cyan-200 hover:bg-cyan-500/10 px-1.5 py-0.5 rounded font-semibold"
                :aria-label="`打开独立档案：${weapon.name}`"
                @click.stop
              >
                独立档案 →
              </router-link>
            </span>
          </div>
        </div>
      </div>
    </div>

    <!-- 专区 2: 极罕尾巴隐士洞窟兑换与太古觉醒推演沙盘 -->
    <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1c1308] via-[#141824] to-[#0c101a] border border-amber-500/40 shadow-[0_0_35px_rgba(245,158,11,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-amber-950 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30">
              HERMIT CAVE AWAKENING STUDIO
            </span>
            <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2">
              <span>🦊</span> 隐士洞窟 {{ tailDefinitions.length }} 色尾巴兑换与太古觉醒推演沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            太古隐士的古老契约：以极罕尾巴唤醒沉睡神兵。支持掉落概率推演、尾巴随身背包模拟、{{ currentTailDef.tiers.length }}阶契约突破（始祖/灵魂/太古超越）与一键凭证导出。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="fillAllTails">
            📦 一键补满素材
          </n-button>
          <n-button size="small" secondary type="default" @click="clearAllTails">
            🔄 清空背包
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportTailReceipt">
            📜 导出觉醒契约凭证
          </n-button>
        </div>
      </div>

      <!-- 尾巴素材随身背包仓储 -->
      <div class="space-y-3">
        <div class="flex items-center justify-between audit-wrap-row">
          <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
            <span>🎒</span>
            <span>随身尾巴仓储与击杀掉落模拟 ({{ tailDefinitions.length }} 种极罕尾巴 · 点击卡片选定 / 调整数量 / 掷骰掉落)</span>
          </span>
          <span class="text-[11px] text-gray-400 font-mono">
            已契约神器: <strong class="text-emerald-400">{{ Object.keys(claimedTailsRelics).length }}</strong> / {{ tailDefinitions.length }} 件
          </span>
        </div>

        <div class="grid grid-cols-2 sm:grid-cols-4 lg:grid-cols-8 gap-2.5">
          <div role="group" :aria-label="tail.shortName"
            v-for="tail in tailDefinitions"
            :key="tail.id"
            class="p-2.5 rounded-xl border transition-all cursor-pointer relative overflow-hidden flex flex-col justify-between"
            :class="selectedTailId === tail.id
              ? 'bg-amber-950/60 border-amber-400 shadow-[0_0_15px_rgba(245,158,11,0.35)]'
              : 'bg-slate-900/80 border-slate-800 hover:border-slate-700'"
            @click="selectedTailId = tail.id"
          >
            <button type="button" class="eco-tail-select space-y-1" :aria-pressed="selectedTailId === tail.id" @click.stop="selectedTailId = tail.id">
              <div class="flex items-center justify-between">
                <span class="text-base">{{ tail.icon }}</span>
                <span
                  class="text-[10px] font-mono font-bold px-1.5 py-0.2 rounded-full"
                  :class="tail.inventoryCount > 0 ? 'bg-amber-400/20 text-amber-300 border border-amber-400/40' : 'bg-slate-800 text-gray-400'"
                >
                  ×{{ tail.inventoryCount }}
                </span>
              </div>
              <div class="font-bold text-xs" :class="selectedTailId === tail.id ? 'text-amber-300' : 'text-gray-200'">
                {{ tail.shortName }}
              </div>
              <div class="text-[10px] text-gray-400">{{ tail.dropRateText }}</div>
            </button>

            <div class="pt-2 mt-1 border-t border-slate-800/80 flex flex-wrap items-center justify-between gap-1">
              <button
                type="button"
                class="w-5 h-5 rounded bg-slate-800 hover:bg-slate-700 text-gray-200 text-xs font-bold flex items-center justify-center cursor-pointer transition-colors"
                title="扣减素材" :aria-label="'扣减素材：' + tail.shortName"
                @click.stop="adjustTailCount(tail.id, -1)"
              >
                -
              </button>
              <button
                type="button"
                class="flex-1 py-0.5 rounded bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 text-[10px] font-bold border border-amber-500/30 flex items-center justify-center cursor-pointer transition-colors"
                title="模拟击杀首领判定掉落" :aria-label="'模拟击杀首领判定掉落：' + tail.shortName"
                @click.stop="rollDropSimulation(tail.id)"
              >
                🎲 探
              </button>
              <button
                type="button"
                class="w-5 h-5 rounded bg-slate-800 hover:bg-slate-700 text-gray-200 text-xs font-bold flex items-center justify-center cursor-pointer transition-colors"
                title="增加素材" :aria-label="'增加素材：' + tail.shortName"
                @click.stop="adjustTailCount(tail.id, 1)"
              >
                +
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- 当前选中尾巴的神兵觉醒与契约推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 pt-2">
        <!-- 栏 1: 掉落渊源与魔物档案 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>📜</span>
              <span>太古尾巴捕获档案</span>
            </span>
            <n-tag size="tiny" :type="currentTailDef.tagType">{{ currentTailDef.colorBadge }}</n-tag>
          </div>

          <div class="space-y-3 text-xs">
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2">
              <div class="text-sm font-bold text-white flex items-center gap-2">
                <span>{{ currentTailDef.icon }}</span>
                <span>{{ currentTailDef.tailName }}</span>
              </div>
              <div class="text-gray-400">
                栖息宿主: <strong class="text-rose-400">{{ currentTailDef.sourceMonster }}</strong>
              </div>
              <div class="text-gray-400">
                实机掉落概率: <span class="font-mono text-amber-400 font-bold">{{ currentTailDef.dropRateText }}</span>
              </div>
              <div class="text-gray-400">
                随身库存: <span class="font-mono text-cyan-400 font-bold">{{ currentTailDef.inventoryCount }} 枚</span>
              </div>
            </div>

            <!-- 模拟刷怪掉落操作台 -->
            <div class="p-3 rounded-lg bg-amber-950/20 border border-amber-900/40 space-y-2">
              <div class="text-[11px] text-amber-300 font-bold flex items-center justify-between">
                <span>🎲 实机掉落演算机</span>
                <span>伪随机洗牌</span>
              </div>
              <p class="text-[11px] text-gray-400 leading-snug">
                针对【{{ currentTailDef.sourceMonster }}】发起挑战，模拟 Godot 4.6 RNG 随机掷骰。
              </p>
              <div class="flex flex-wrap gap-2 pt-1">
                <button
                  type="button"
                  class="flex-1 py-1.5 rounded bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs transition-all cursor-pointer shadow"
                  @click="rollDropSimulation(currentTailDef.id)"
                >
                  击杀并结算 (单抽)
                </button>
                <button
                  type="button"
                  class="flex-1 py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-amber-300 font-bold text-xs transition-all cursor-pointer border border-slate-700"
                  @click="batchRollDrop(currentTailDef.id, 10)"
                >
                  连战 ×10 连刷
                </button>
              </div>
              <div v-if="lootRollNotice" role="status" aria-live="polite" class="text-[11px] text-center font-bold font-mono pt-1" :class="lootRollSuccess ? 'text-emerald-400' : 'text-gray-400'">
                {{ lootRollNotice }}
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 2: 觉醒阶段与契约注入 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span>⚙️</span>
              <span>契约突破位阶 (Awakening Tier)</span>
            </span>
            <n-tag size="tiny" type="info">{{ currentTailDef.tiers.length }} 阶质变</n-tag>
          </div>

          <div class="space-y-3">
            <div role="group" aria-label="尾巴觉醒位阶" class="grid grid-cols-3 gap-2 audit-tab-bar">
              <button
                v-for="tier in currentTailDef.tiers"
                :key="tier.tier"
                type="button"
                :aria-pressed="selectedAwakenTier === tier.tier"
                class="p-2.5 rounded-lg border text-left transition-all cursor-pointer"
                :class="selectedAwakenTier === tier.tier
                  ? 'bg-cyan-950/60 border-cyan-400 text-cyan-300 shadow-[0_0_12px_rgba(6,182,212,0.3)]'
                  : 'bg-slate-950 border-slate-800 text-gray-400 hover:border-slate-700'"
                @click="selectedAwakenTier = tier.tier"
              >
                <div class="text-[10px] font-mono text-gray-400">Tier {{ tier.tier }}</div>
                <div class="eco-full-name text-xs font-bold truncate mt-0.5">{{ tier.tierName }}</div>
                <div class="text-[10px] text-amber-400 font-mono mt-1">需尾巴 ×{{ tier.reqTails }}</div>
              </button>
            </div>

            <!-- 当前所选位阶详述 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2 text-xs">
              <div class="flex justify-between items-center">
                <span class="text-gray-400">传承神器:</span>
                <span class="font-bold text-amber-300 text-sm">{{ currentTailDef.relicName }}</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-400">适配职业:</span>
                <span class="font-mono text-gray-300">{{ currentTailDef.job }}</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-400">契约要求:</span>
                <span class="font-mono font-bold" :class="currentTailDef.inventoryCount >= currentTierData.reqTails ? 'text-emerald-400' : 'text-rose-400'">
                  持有 {{ currentTailDef.inventoryCount }} / 需 {{ currentTierData.reqTails }} 枚
                </span>
              </div>
              <div class="p-2 rounded bg-slate-900 border border-slate-800 text-[11px] space-y-1">
                <div class="text-cyan-400 font-bold flex items-center gap-1">
                  <span>✨ 觉醒神技:</span>
                  <span>{{ currentTierData.skillName }}</span>
                </div>
                <p class="text-gray-300 leading-relaxed">{{ currentTierData.skillDesc }}</p>
              </div>
            </div>

            <!-- 缔结契约按钮 -->
            <button
              type="button"
              class="w-full py-2.5 rounded-lg bg-gradient-to-r from-amber-500 to-yellow-400 hover:from-amber-400 hover:to-yellow-300 text-slate-950 font-black text-xs transition-all disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer shadow-lg"
              :disabled="currentTailDef.inventoryCount < currentTierData.reqTails"
              @click="executeTailAwakening"
            >
              🦊 消耗 {{ currentTierData.reqTails }} 枚尾巴 · 缔结契约唤醒神兵
            </button>
          </div>
        </div>

        <!-- 栏 3: 神器觉醒实机战力指标与已获凭证 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-amber-950/20 to-slate-900 border border-amber-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>太古神器实机面板评定</span>
              </span>
              <span
                class="text-[10px] font-bold px-2 py-0.5 rounded-full"
                :class="claimedTailsRelics[currentTailDef.id] ? 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/40' : 'bg-slate-800 text-gray-400'"
              >
                {{ claimedTailsRelics[currentTailDef.id] ? `已契约 Tier ${claimedTailsRelics[currentTailDef.id]}` : '未契约沉睡中' }}
              </span>
            </div>

            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">综合战力评级 (Power Rating)</div>
              <div class="text-3xl font-black font-mono mt-1 text-amber-400">
                {{ currentTierData.powerRating }}
              </div>
              <div class="text-[10px] text-emerald-400 mt-0.5">
                {{ currentTierData.statsBonus }}
              </div>
            </div>

            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">副手限制:</span>
                <span class="font-mono text-rose-400 font-bold">绝对禁止副手</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">契约凭证状态:</span>
                <span class="font-mono font-bold" :class="claimedTailsRelics[currentTailDef.id] ? 'text-cyan-400' : 'text-gray-400'">
                  {{ claimedTailsRelics[currentTailDef.id] ? '已录入隐士圣堂' : '等待契约印记' }}
                </span>
              </div>
            </div>
          </div>

          <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[11px] text-gray-400 leading-relaxed">
            太古隐士箴言：收集全套 {{ tailDefinitions.length }} 种极罕尾巴并完成{{ currentTailDef.tiers.length }}阶觉醒，可激活全队终极超越共鸣【时空圣痕】，物理与魔法伤害恒定提升 30%！
          </div>
        </div>
      </div>
    </div>

    <!-- 核心实机推演沙盘：药剂师两两调合质变工坊 -->
    <div id="alchemy-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#121524] via-[#161a2e] to-[#0e111d] border border-amber-500/40 shadow-[0_0_30px_rgba(245,158,11,0.18)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-800 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2 py-0.5 rounded text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30">
              ALCHEMY LAB STUDIO
            </span>
            <h2 class="text-xl sm:text-2xl font-bold text-white flex items-center gap-2">
              <span>⚗️</span> 药剂师质变调合工坊与实机伤害逆转沙盘
            </h2>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            动态对齐 Godot 引擎 alchemist_mix_system.gd：两两素材精准碰撞，推演生命翻倍、圣水 9999 贯穿真伤与诸神全员无敌结界。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetStudioParams">
            重置参数
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="triggerOneClickMix">
            🧪 激发质变调合
          </n-button>
        </div>
      </div>

      <!-- 控制面板与输入栅格 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 第 1 栏：双槽原料配置 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="text-sm font-bold text-amber-300 flex items-center gap-2">
            <span>🧪</span> 调合素材槽位 (Mix Slots)
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <label for="economy-selected-item-a" class="text-gray-400 block mb-1">主原料 (Material A)</label>
              <n-select id="economy-selected-item-a" name="economy-selected-item-a" v-control-id v-control-label="'主原料 (Material A)'"
                v-model:value="selectedItemA"
                :options="itemOptionsA"
                size="small"
              />
            </div>

            <div>
              <label for="economy-selected-item-b" class="text-gray-400 block mb-1">副原料 (Material B)</label>
              <n-select id="economy-selected-item-b" name="economy-selected-item-b" v-control-id v-control-label="'副原料 (Material B)'"
                v-model:value="selectedItemB"
                :options="itemOptionsB"
                size="small"
              />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>药剂师调合专精等级:</span>
                <span class="font-mono text-cyan-400 font-bold text-sm">Lv.{{ mixProficiency }}</span>
              </div>
              <n-slider id="economy-mix-proficiency" name="economy-mix-proficiency" v-control-id v-control-label="'药剂师调合专精等级'" v-model:value="mixProficiency" :min="1" :max="5" :step="1" />
            </div>

            <div class="pt-2 border-t border-slate-800 space-y-2">
              <div class="flex items-center justify-between">
                <span class="text-gray-300">激活【药效加倍 (Pharmacology)】(+100% 效能):</span>
                <n-switch id="economy-has-pharmacology" name="economy-has-pharmacology" v-control-id aria-label="激活【药效加倍 (Pharmacology)】(+100% 效能)" v-model:value="hasPharmacology" size="small" />
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-300">目标属于不死系怪群 (圣水 9999 斩杀):</span>
                <n-switch id="economy-is-target-undead" name="economy-is-target-undead" v-control-id aria-label="目标属于不死系怪群 (圣水 9999 斩杀)" v-model:value="isTargetUndead" size="small" />
              </div>
            </div>
          </div>
        </div>

        <!-- 第 2 栏：预设传奇神级配方速选 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-3">
          <div class="text-sm font-bold text-cyan-300 flex items-center justify-between">
            <span class="flex items-center gap-1.5"><span>📜</span> 传奇调合公式速选</span>
            <span class="text-[11px] text-gray-400">一键装填槽位</span>
          </div>

          <div class="space-y-2">
            <label for="economy-recipe-search" class="text-[11px] text-gray-400 block">搜索配方名称、原料或效果</label>
            <input
              id="economy-recipe-search"
              ref="recipeSearchRef"
              v-model="recipeQuery"
              type="search"
              class="audit-search"
              placeholder="搜索配方名称、原料或效果…"
              @keydown.esc.stop="recipeQuery && resetRecipeSearch()"
            />
            <div class="flex flex-wrap items-center justify-between gap-2 text-[11px] text-gray-400">
              <span role="status" aria-live="polite" aria-atomic="true">共 {{ filteredMixRecipes.length }} / {{ mixRecipesList.length }} 个配方</span>
              <button v-if="recipeQuery && filteredMixRecipes.length" type="button" class="audit-reset-btn" @click="resetRecipeSearch">清空搜索</button>
            </div>
          </div>

          <div tabindex="0" role="region" aria-label="传奇调合公式列表" class="space-y-2 text-xs overflow-y-auto max-h-56 p-1">
            <div v-if="!filteredMixRecipes.length" class="p-3 text-center text-gray-400 space-y-2">
              <p>没有匹配的调合配方</p>
              <button type="button" class="audit-reset-btn" @click="resetRecipeSearch">清空搜索</button>
            </div>
            <div role="button" tabindex="0" :aria-pressed="selectedItemA === r.itemA && selectedItemB === r.itemB" @keydown.enter.self.prevent="applyRecipePreset(r)" @keydown.space.self.prevent="applyRecipePreset(r)"
              v-for="r in filteredMixRecipes"
              :key="r.name"
              class="eco-recipe-card p-2.5 rounded bg-slate-950/70 border border-slate-800 hover:border-cyan-500/50 cursor-pointer transition-all keyboard-select-card"
              :class="{ 'eco-recipe-card--active': selectedItemA === r.itemA && selectedItemB === r.itemB }"
              @click="applyRecipePreset(r)"
            >
              <div class="flex items-center justify-between">
                <span class="font-bold text-amber-300">{{ r.name }}</span>
                <n-tag size="tiny" :type="r.tier === 'T4' ? 'error' : r.tier === 'T3' ? 'warning' : 'info'">{{ r.tier }}</n-tag>
              </div>
              <div class="text-[11px] text-cyan-400 font-mono mt-0.5">
                {{ r.itemA }} + {{ r.itemB }}
              </div>
              <div class="text-[11px] text-gray-400 mt-0.5">{{ r.effect }}</div>
            </div>
          </div>
        </div>

        <!-- 第 3 栏：全息调合结算面板 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-amber-950/40 to-slate-900 border border-amber-500/30 flex flex-col justify-between space-y-4">
          <div>
            <div class="text-sm font-bold text-amber-300 flex items-center justify-between">
              <span class="flex items-center gap-2"><span>📊</span> 调合产物实时鉴定</span>
              <n-tag size="tiny" :type="mixResult.tierTagType">
                {{ mixResult.tier }} 品阶
              </n-tag>
            </div>

            <div class="mt-4 space-y-3">
              <!-- 产物名称与主要效果 -->
              <div class="p-3 bg-slate-950/70 rounded-lg border border-slate-800 text-center">
                <div class="text-[11px] text-gray-400">最终调合生成物 (Synthesized Mix)</div>
                <div class="text-xl sm:text-2xl font-black font-mono mt-1 tracking-wider text-amber-400">
                  {{ mixResult.productName }}
                </div>
                <div class="text-[11px] text-cyan-300 mt-1">
                  {{ mixResult.effectSummary }}
                </div>
              </div>

              <!-- 数值指标 -->
              <div class="grid grid-cols-2 gap-2 text-xs">
                <div class="p-2 bg-slate-900/80 rounded border border-slate-800">
                  <div class="text-gray-400 text-[11px]">材料采购基准价</div>
                  <div class="font-mono font-bold text-amber-300 mt-0.5 text-sm">
                    {{ mixResult.costGil }} Gil
                  </div>
                </div>
                <div class="p-2 bg-slate-900/80 rounded border border-slate-800">
                  <div class="text-gray-400 text-[11px]">战术质变评级</div>
                  <div class="font-mono font-bold text-emerald-400 mt-0.5 text-sm">
                    {{ mixResult.tacticalScore }}
                  </div>
                </div>
              </div>

              <!-- 机制判定详述 -->
              <div class="p-2.5 rounded bg-slate-900/80 border border-slate-800 space-y-1 text-xs">
                <div class="text-cyan-400 font-bold flex items-center gap-1">
                  <span>✨ 机制判定:</span>
                  <span>{{ mixResult.mechanismTitle }}</span>
                </div>
                <div class="text-gray-300 text-[11px] leading-relaxed">
                  {{ mixResult.mechanismDesc }}
                </div>
              </div>
            </div>
          </div>

          <div class="pt-2 text-[10px] text-gray-400 border-t border-slate-800 flex items-center justify-between">
            <span>引擎算法: alchemist_mix_system.gd</span>
            <span class="text-amber-400">VBLE Alchemy & Economy Matrix v2.2.245</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 全境商业城邦物价指数与黑市行情 -->
    <div class="p-6 rounded-2xl bg-slate-900/90 border border-slate-800 space-y-4">
      <div class="flex items-center gap-2">
        <span class="text-xl">💰</span>
        <h3 class="text-lg font-bold text-white">全境 {{ marketIndexList.length }} 大商业城邦物价指数与黑市行情 (Market Price Index)</h3>
      </div>
      <p class="text-xs text-gray-400">
        记录不同区域商会物价倍率与珍稀物资流通。泰空王都税率标准，蜃楼小镇黑市提供特供禁忌配方。
      </p>

      <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-5 gap-3.5 pt-2">
        <div
          v-for="m in marketIndexList"
          :key="m.city"
          class="p-4 bg-slate-950/80 border border-slate-800 rounded-xl space-y-1.5"
        >
          <div class="flex items-center justify-between">
            <span class="font-bold text-amber-300 text-sm">{{ m.city }}</span>
            <n-tag size="tiny" :type="m.tagType">{{ m.status }}</n-tag>
          </div>
          <div class="text-xs text-gray-400">物价指数: <strong class="text-white">{{ m.index }}</strong></div>
          <div class="text-xs text-cyan-300 font-medium">特产: {{ m.specialty }}</div>
          <p class="text-[11px] text-gray-400 leading-snug pt-1 border-t border-slate-800">{{ m.desc }}</p>
        </div>
      </div>
    </div>

    <!-- 专区 4: 蜃楼黑市秘密拍卖行与金币投掷 (Zeninage) 战术算力工坊 -->
    <div class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1c140a] via-[#161009] to-[#0c0804] border border-amber-500/40 shadow-2xl space-y-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-amber-950 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="text-2xl">🏛️</span>
            <h3 class="text-lg sm:text-xl font-black text-white text-glow-amber">蜃楼小镇绝版黑市竞拍行与金币投掷战术沙盘 (Mirage Auction & Zeninage)</h3>
          </div>
          <p class="text-xs text-gray-400 mt-1">
            穿梭于次元裂隙的蜃楼秘密集市：实时推演洋葱神器、绝版古图与武士核心奥义【金钱镖 (钱投)】伤害性价比方程。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <n-tag type="warning" round size="small">黑市绝版拍品</n-tag>
          <n-tag type="success" round size="small">金币投掷真伤解算</n-tag>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 蜃楼秘密拍卖行实时竞标台 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
              <span>🔨</span>
              <span>黑市竞拍台 (Current Auction Lot)</span>
            </span>
            <span class="font-mono text-xs text-amber-400 font-bold">随身金币: {{ playerGil.toLocaleString() }} Gil</span>
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <label for="economy-auction-lot" class="text-gray-400 block mb-1">选择当前拍品标的:</label>
              <select
                id="economy-auction-lot"
                name="economy-auction-lot"
                v-model="selectedAuctionId"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-gray-200 rounded-lg p-2 focus:border-amber-400 focus:outline-none"
                @change="resetAuctionLot"
              >
                <option v-for="lot in auctionLots" :key="lot.id" :value="lot.id">
                  {{ lot.name }} (起拍: {{ lot.startPrice.toLocaleString() }}G)
                </option>
              </select>
            </div>

            <!-- 拍品详情 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-1.5">
              <div class="eco-detail-head font-bold text-amber-300 flex items-center justify-between">
                <span class="eco-detail-title">{{ currentLot.icon }} {{ currentLot.name }}</span>
                <n-tag size="tiny" type="warning">{{ currentLot.rarity }}</n-tag>
              </div>
              <p class="text-xs text-gray-400 leading-relaxed">{{ currentLot.description }}</p>
              <div class="flex justify-between items-center pt-1 border-t border-slate-800/80">
                <span class="text-gray-400">当前最高出价:</span>
                <span class="font-mono text-sm font-bold text-cyan-400">{{ currentBidPrice.toLocaleString() }} Gil</span>
              </div>
            </div>

            <!-- 出价操作 -->
            <div class="space-y-2 pt-1">
              <div class="flex flex-wrap gap-2">
                <button
                  type="button"
                  class="flex-1 py-2 rounded-lg bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs transition-all disabled:opacity-50 cursor-pointer"
                  :disabled="isAuctionWon || isAuctionPending || playerGil < currentBidPrice + 500"
                  @click="bidAuction(500)"
                >
                  加价 +500G
                </button>
                <button
                  type="button"
                  class="flex-1 py-2 rounded-lg bg-yellow-400 hover:bg-yellow-300 text-slate-950 font-bold text-xs transition-all disabled:opacity-50 cursor-pointer"
                  :disabled="isAuctionWon || isAuctionPending || playerGil < currentBidPrice + 2000"
                  @click="bidAuction(2000)"
                >
                  爆发加价 +2000G
                </button>
              </div>

              <button v-if="auctionNotice" type="button" class="audit-reset-btn" @click="resetAuctionAndFocus">重置当前拍品</button>
              <div v-if="auctionNotice" role="status" aria-live="polite" class="text-[11px] text-center font-bold" :class="isAuctionWon ? 'text-emerald-400' : 'text-amber-300'">
                {{ auctionNotice }}
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 2: 武士【金钱镖 / 金币投掷】伤害解算工坊 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span>🗡️</span>
              <span>武士金钱镖 (Zeninage) 伤害解算</span>
            </span>
            <n-tag size="tiny" type="info">无视物魔双防真实破甲</n-tag>
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>出阵武士等级 (Samurai Level):</span>
                <span class="font-mono text-cyan-400 font-bold">Lv. {{ samuraiLevel }}</span>
              </div>
              <n-slider id="economy-samurai-level" name="economy-samurai-level" v-control-id v-control-label="'出阵武士等级 (Samurai Level)'" v-model:value="samuraiLevel" :min="10" :max="99" :step="1" />
            </div>

            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>单次投掷金币额度 (Gil Amount):</span>
                <span class="font-mono text-amber-400 font-bold">{{ zeninageGil.toLocaleString() }} Gil</span>
              </div>
              <n-slider id="economy-zeninage-gil" name="economy-zeninage-gil" v-control-id v-control-label="'单次投掷金币额度 (Gil Amount)'" v-model:value="zeninageGil" :min="1000" :max="30000" :step="1000" />
            </div>

            <div>
              <label for="economy-zeninage-targets" class="text-gray-400 block mb-1">战场敌方目标数 (Target Count):</label>
              <select
                id="economy-zeninage-targets"
                name="economy-zeninage-targets"
                v-model.number="targetCount"
                class="w-full bg-slate-950 border border-slate-700 text-xs text-gray-200 rounded-lg p-2 focus:border-cyan-400 focus:outline-none"
              >
                <option :value="1">单体首领 BOSS (全额聚焦重创)</option>
                <option :value="2">双生守门人 (伤害对半均摊)</option>
                <option :value="4">4人魔物群 (广域平摊清场)</option>
              </select>
            </div>

            <button type="button" class="audit-reset-btn" @click="resetZeninage">重置金币镖参数</button>
            <!-- 金币与伤害转化比率卡片 -->
            <div class="p-2.5 rounded bg-slate-950/80 border border-slate-800 flex justify-between items-center">
              <span class="text-gray-400">金币伤害转换效率:</span>
              <span class="font-mono text-emerald-400 font-bold text-sm">{{ zeninageEfficiency }} 伤 / 100 Gil</span>
            </div>
          </div>
        </div>

        <!-- 栏 3: 实机投掷推演伤害与胜率指标 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-amber-950/30 to-slate-900 border border-amber-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>📊</span>
                <span>金币镖杀伤战果评定</span>
              </span>
              <n-tag size="tiny" type="success">真实真实伤害</n-tag>
            </div>

            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">单体/均摊最终真实伤害 (True Damage)</div>
              <div class="text-3xl font-black font-mono mt-1 text-rose-400">
                {{ calculatedZeninageDamage.toLocaleString() }}
              </div>
              <div class="text-[10px] text-gray-400 mt-1">
                无视欧米茄防御 · 必定命中绝不落空
              </div>
            </div>

            <div class="space-y-1.5 text-xs">
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">单次抛洒成本:</span>
                <span class="font-mono text-amber-400 font-bold">-{{ zeninageGil.toLocaleString() }} G</span>
              </div>
              <div class="flex justify-between p-2 rounded bg-slate-900/60 border border-slate-800">
                <span class="text-gray-400">击杀首领回合数:</span>
                <span class="font-mono text-cyan-400 font-bold">约 {{ Math.ceil(55000 / calculatedZeninageDamage) }} 轮斩杀</span>
              </div>
            </div>
          </div>

          <div class="p-2 rounded bg-slate-950 border border-slate-800 text-[11px] text-gray-400 leading-relaxed">
            武士黄金法则：金钱镖是速通与破除极高物防魔防 BOSS（如欧米茄、水银史莱姆）的最快无解打法！
          </div>
        </div>
      </div>
    </div>

    <!-- 专区 5: 全域黑市跨次元秘宝拍卖行与动态通胀汇率推演工坊 (Spacetime Black Market & Inflation Studio) -->
    <div id="spacetime-auction-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1d1208] via-[#14121e] to-[#0c0d16] border border-amber-500/40 shadow-[0_0_40px_rgba(245,158,11,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-amber-900/50 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-amber-500/20 text-amber-300 border border-amber-500/30">
              SPACETIME AUCTION & INFLATION STUDIO
            </span>
            <span class="text-xs text-gray-400 font-mono">v2.2.261 官方实机矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>🏛️</span> 全域黑市跨次元秘宝拍卖行与动态通胀汇率推演工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            穿梭于次元裂隙的黑市神秘会所：实时模拟 {{ marketLotsList.length }} 件极罕拍品动态竞价落槌、{{ npcBidders.length }} 位个性 NPC 豪客实时举牌、多币种动态通胀汇率联动折算与 SHA-256 交易凭证一键导出。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="warning" @click="resetAuctionStudio">
            🔄 重置拍卖行与金库
          </n-button>
          <n-button size="small" secondary type="info" @click="depositPlayerFunds">
            💰 补充金库 +100,000G
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportAuctionCertificate">
            📜 导出拍卖行结算凭证
          </n-button>
        </div>
      </div>

      <!-- 三栏主推演工作台 -->
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <!-- 栏 1: 跨次元极罕拍品标的与实时竞标台 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4 flex flex-col justify-between">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>🔨</span>
                <span>跨次元极罕拍品标的</span>
              </span>
              <n-tag size="tiny" :type="currentMarketLot.tagType">{{ currentMarketLot.rarity }}</n-tag>
            </div>

            <!-- 拍品切换 -->
            <div role="group" aria-label="跨次元拍品标的" class="grid grid-cols-2 gap-2 audit-tab-bar">
              <button
                v-for="lot in marketLotsList"
                :key="lot.id"
                type="button"
                :aria-pressed="selectedMarketLotId === lot.id"
                class="p-2 rounded-lg border text-left transition-all cursor-pointer"
                :class="selectedMarketLotId === lot.id
                  ? 'bg-amber-950/60 border-amber-400 text-amber-300 shadow-[0_0_10px_rgba(245,158,11,0.3)]'
                  : 'bg-slate-950 border-slate-800 text-gray-400 hover:border-slate-700'"
                @click="selectMarketLot(lot.id)"
              >
                <div class="eco-lot-name text-xs font-bold truncate flex items-center gap-1">
                  <span>{{ lot.icon }}</span>
                  <span>{{ lot.shortName }}</span>
                </div>
                <div class="text-[10px] text-gray-400 font-mono mt-0.5">起拍 {{ lot.startPrice.toLocaleString() }}G</div>
              </button>
            </div>

            <!-- 当前拍品详情视窗 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2 text-xs">
              <div class="eco-detail-head flex items-center justify-between">
                <span class="eco-detail-title text-sm font-black text-white flex items-center gap-1.5">
                  <span>{{ currentMarketLot.icon }}</span>
                  <span>{{ currentMarketLot.name }}</span>
                </span>
                <span class="text-[10px] text-amber-400 font-mono font-bold">{{ currentMarketLot.category }}</span>
              </div>
              <p class="text-[11px] text-gray-300 leading-relaxed">{{ currentMarketLot.description }}</p>
              <div class="p-2 rounded bg-amber-950/30 border border-amber-900/40 text-[11px] text-amber-200">
                ✨ <strong>专属特效:</strong> {{ currentMarketLot.effect }}
              </div>
            </div>

            <!-- 竞标态势看板与法槌阶段 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2 text-xs">
              <div class="flex justify-between items-center">
                <span class="text-gray-400">当前最高出价:</span>
                <span class="font-mono text-base font-black text-amber-300">{{ marketHighestBid.toLocaleString() }} Gil</span>
              </div>
              <div class="flex justify-between items-center">
                <span class="text-gray-400">目前领标者:</span>
                <span class="font-bold" :class="marketLeadingBidder.isPlayer ? 'text-emerald-400' : 'text-cyan-400'">
                  {{ marketLeadingBidder.name }}
                </span>
              </div>
              <div class="flex justify-between items-center pt-1 border-t border-slate-800">
                <span class="text-gray-400">拍卖法槌状态:</span>
                <span
                  class="text-[11px] font-bold px-2 py-0.5 rounded-full"
                  :class="gavelPhaseBadgeClass"
                >
                  {{ gavelPhaseText }}
                </span>
              </div>
            </div>
          </div>

          <!-- 加价操作区与敲击法槌 -->
          <div class="space-y-2 pt-2 border-t border-slate-800">
            <div class="grid grid-cols-3 gap-1.5 text-xs">
              <button
                type="button"
                class="py-1.5 rounded bg-slate-800 hover:bg-slate-700 text-amber-300 font-bold border border-slate-700 transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed"
                :disabled="isMarketLotSold || playerVault.gil < 5000"
                @click="placePlayerBid(5000)"
              >
                +5,000G
              </button>
              <button
                type="button"
                class="py-1.5 rounded bg-amber-500 hover:bg-amber-400 text-slate-950 font-black transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed"
                :disabled="isMarketLotSold || playerVault.gil < 20000"
                @click="placePlayerBid(20000)"
              >
                +20,000G
              </button>
              <button
                type="button"
                class="py-1.5 rounded bg-yellow-400 hover:bg-yellow-300 text-slate-950 font-black transition-all cursor-pointer disabled:opacity-40 disabled:cursor-not-allowed"
                :disabled="isMarketLotSold || playerVault.gil < 50000"
                @click="placePlayerBid(50000)"
              >
                +50,000G
              </button>
            </div>

            <div class="flex flex-wrap gap-2">
              <button
                type="button"
                class="flex-1 py-2 rounded-lg bg-gradient-to-r from-purple-700 to-indigo-700 hover:from-purple-600 hover:to-indigo-600 text-white font-bold text-xs transition-all cursor-pointer disabled:opacity-40"
                :disabled="isMarketLotSold"
                @click="stepAuctionGavel"
              >
                🔨 敲击法槌 (推进落槌)
              </button>
              <button
                type="button"
                class="py-2 px-3 rounded-lg bg-slate-800 hover:bg-slate-700 text-cyan-300 font-bold text-xs transition-all cursor-pointer"
                @click="triggerNpcRandomBid"
              >
                🤖 NPC 举牌
              </button>
            </div>

            <!-- 竞标事件流动实时记录 -->
            <div tabindex="0" role="region" aria-label="拍卖行竞价日志" class="p-2 rounded bg-slate-950/80 border border-slate-800 text-[10px] space-y-1 max-h-24 overflow-y-auto">
              <div v-for="(log, idx) in auctionLogs" :key="idx" class="text-gray-300 flex items-start gap-1">
                <span class="text-amber-400 shrink-0">•</span>
                <span>{{ log }}</span>
              </div>
            </div>
          </div>
        </div>

        <!-- 栏 2: 跨维度四币种动态通胀与外汇汇率矩阵 -->
        <div class="p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-4">
          <div class="flex items-center justify-between">
            <span class="text-xs font-bold text-cyan-300 flex items-center gap-1.5">
              <span>📈</span>
              <span>全域通胀指数与跨界外汇矩阵</span>
            </span>
            <n-tag size="tiny" type="warning">{{ inflationStatusText }}</n-tag>
          </div>

          <div class="space-y-3 text-xs">
            <div>
              <div class="flex justify-between items-center text-gray-300 mb-1">
                <span>次元裂隙通胀波动指数 (Inflation Multiplier):</span>
                <span class="font-mono text-amber-400 font-bold text-sm">{{ inflationFactor.toFixed(2) }}x</span>
              </div>
              <n-slider id="economy-inflation-factor" name="economy-inflation-factor" v-control-id v-control-label="'次元裂隙通胀波动指数 (Inflation Multiplier)'" v-model:value="inflationFactor" :min="0.5" :max="3.0" :step="0.05" />
            </div>

            <!-- 汇率一览表 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 space-y-2">
              <div class="text-[11px] font-bold text-gray-400 flex justify-between">
                <span>货币种类</span>
                <span>当前折算金币 (Gil)</span>
              </div>
              <div class="space-y-1.5 font-mono text-[11px]">
                <div class="flex justify-between items-center text-amber-300">
                  <span>🪙 金币 (Gil)</span>
                  <span>1.00 G (法定基准)</span>
                </div>
                <div class="flex justify-between items-center text-emerald-400">
                  <span>💠 职业点代币 (ABP)</span>
                  <span>{{ Math.round(120 * inflationFactor).toLocaleString() }} G / 1 ABP</span>
                </div>
                <div class="flex justify-between items-center text-cyan-400">
                  <span>⭐ 星之碎片 (Star Shard)</span>
                  <span>{{ Math.round(2500 * inflationFactor).toLocaleString() }} G / 1 碎片</span>
                </div>
                <div class="flex justify-between items-center text-purple-400">
                  <span>🔮 虚空以太晶 (Void Crystal)</span>
                  <span>{{ Math.round(50000 * inflationFactor).toLocaleString() }} G / 1 晶石</span>
                </div>
              </div>
            </div>

            <!-- 跨币种兑换兑入计算器 -->
            <div class="p-3 bg-slate-950/80 rounded-lg border border-slate-800 space-y-2.5">
              <div class="font-bold text-gray-300 flex items-center justify-between">
                <span>💱 跨维度外汇速兑机 (Guild FX Swap)</span>
                <span class="text-[10px] text-gray-400 font-mono">商会手续费 2%</span>
              </div>

              <div class="grid grid-cols-2 gap-2">
                <div>
                  <label for="economy-swap-source" class="text-[10px] text-gray-400 block mb-0.5">从源货币支出:</label>
                  <select
                    id="economy-swap-source"
                    name="economy-swap-source"
                    v-model="swapSourceCurrency"
                    class="w-full bg-slate-900 border border-slate-700 text-xs text-gray-200 rounded p-1.5 focus:outline-none focus:border-cyan-400"
                  >
                    <option value="gil">🪙 金币 (Gil)</option>
                    <option value="abp">💠 职业点 (ABP)</option>
                    <option value="shard">⭐ 星之碎片</option>
                    <option value="crystal">🔮 虚空晶石</option>
                  </select>
                </div>
                <div>
                  <label for="economy-swap-target" class="text-[10px] text-gray-400 block mb-0.5">兑入目标资产:</label>
                  <select
                    id="economy-swap-target"
                    name="economy-swap-target"
                    v-model="swapTargetCurrency"
                    class="w-full bg-slate-900 border border-slate-700 text-xs text-gray-200 rounded p-1.5 focus:outline-none focus:border-cyan-400"
                  >
                    <option value="gil">🪙 金币 (Gil)</option>
                    <option value="abp">💠 职业点 (ABP)</option>
                    <option value="shard">⭐ 星之碎片</option>
                    <option value="crystal">🔮 虚空晶石</option>
                  </select>
                </div>
              </div>

              <div>
                <label for="economy-swap-amount" class="text-[10px] text-gray-400 block mb-0.5">兑换数量:</label>
                <input
                  id="economy-swap-amount"
                  name="economy-swap-amount"
                  aria-label="兑换数量"
                  v-model.number="swapAmount"
                  type="number"
                  min="1"
                  step="1"
                  :aria-invalid="swapAmountInvalid"
                  :aria-describedby="swapAmountInvalid ? 'economy-swap-error' : undefined"
                  class="w-full bg-slate-900 border border-slate-700 text-xs text-amber-300 font-mono rounded p-1.5 focus:outline-none focus:border-amber-400"
                />
              </div>

              <p v-if="swapAmountInvalid" id="economy-swap-error" class="eco-input-error text-[11px]" role="status">请输入有效的正整数兑换数量（至少为 1）！</p>
              <div class="flex flex-wrap gap-2">
                <button type="button" class="audit-reset-btn" @click="reverseSwapCurrencies">互换源货币与目标货币</button>
                <button type="button" class="audit-reset-btn" @click="resetSwapCalculator">重置兑换参数</button>
              </div>

              <div class="p-2 rounded bg-slate-900 border border-slate-800 flex flex-wrap justify-between items-center gap-1 text-xs">
                <span class="text-gray-400">预计净获得:</span>
                <span class="font-mono font-bold text-emerald-400">
                  {{ calculatedSwapResult.netYield.toLocaleString() }} {{ calculatedSwapResult.targetUnit }}
                </span>
              </div>

              <button
                type="button"
                class="w-full py-1.5 rounded bg-cyan-600 hover:bg-cyan-500 text-white font-bold text-xs transition-all cursor-pointer shadow"
                @click="executeCurrencySwap"
              :aria-describedby="swapAmountInvalid ? 'economy-swap-error' : undefined"
              >
                💱 确认兑换并注入金库
              </button>
            </div>
          </div>
        </div>

        <!-- 栏 3: 光之战士随身金库资产与竞拍获胜总览 -->
        <div class="p-5 rounded-xl bg-gradient-to-b from-amber-950/20 to-slate-900 border border-amber-500/30 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between">
              <span class="text-xs font-bold text-amber-300 flex items-center gap-1.5">
                <span>🏦</span>
                <span>光之战士随身裂隙金库</span>
              </span>
              <n-tag size="tiny" type="success">{{ guildReputationTitle }}</n-tag>
            </div>

            <!-- 金库总资产折算卡片 -->
            <div class="p-3 bg-slate-950 rounded-lg border border-slate-800 text-center">
              <div class="text-[11px] text-gray-400">金库总净资产 (Total Net Worth in Gil)</div>
              <div class="text-2xl sm:text-3xl font-black font-mono mt-1 text-amber-400">
                {{ totalNetWorthGil.toLocaleString() }} <span class="text-xs text-amber-300">G</span>
              </div>
              <div class="text-[10px] text-gray-400 mt-0.5">
                实时联运{{ vaultCurrencyDefs.length }}种跨界通货加权解算
              </div>
            </div>

            <!-- 各币种库存明细 -->
            <div class="grid grid-cols-2 gap-2 text-xs">
              <div class="p-2 rounded bg-slate-950/80 border border-slate-800">
                <div class="text-gray-400 text-[10px]">🪙 随身金币</div>
                <div class="font-mono font-bold text-amber-300 mt-0.5">{{ playerVault.gil.toLocaleString() }} G</div>
              </div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-800">
                <div class="text-gray-400 text-[10px]">💠 职业点代币</div>
                <div class="font-mono font-bold text-emerald-400 mt-0.5">{{ playerVault.abp.toLocaleString() }} ABP</div>
              </div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-800">
                <div class="text-gray-400 text-[10px]">⭐ 星之碎片</div>
                <div class="font-mono font-bold text-cyan-400 mt-0.5">{{ playerVault.shard.toLocaleString() }} 枚</div>
              </div>
              <div class="p-2 rounded bg-slate-950/80 border border-slate-800">
                <div class="text-gray-400 text-[10px]">🔮 虚空以太晶</div>
                <div class="font-mono font-bold text-purple-400 mt-0.5">{{ playerVault.crystal.toLocaleString() }} 晶</div>
              </div>
            </div>

            <!-- 已拍得秘宝珍藏架 -->
            <div class="p-3 bg-slate-950/80 rounded-lg border border-slate-800 space-y-2">
              <div class="text-xs font-bold text-amber-300 flex justify-between items-center">
                <span>🏆 已拍得跨次元秘宝</span>
                <span class="font-mono text-cyan-400">{{ wonLotsList.length }} / {{ marketLotsList.length }} 件</span>
              </div>
              <div v-if="wonLotsList.length === 0" class="text-[11px] text-gray-400 text-center py-2">
                暂未竞得拍品，点击左侧加价并落槌成交！
              </div>
              <div tabindex="0" role="region" aria-label="已竞得拍品" v-else class="space-y-1.5 max-h-28 overflow-y-auto pr-1">
                <div
                  v-for="item in wonLotsList"
                  :key="item.id"
                  class="p-1.5 rounded bg-slate-900 border border-slate-800 text-[11px] flex justify-between items-center"
                >
                  <span class="text-white font-bold">{{ item.icon }} {{ item.name }}</span>
                  <span class="text-amber-400 font-mono font-bold">{{ item.finalPrice.toLocaleString() }}G</span>
                </div>
              </div>
            </div>
          </div>

          <div class="p-2.5 rounded bg-slate-950 border border-slate-800 text-[11px] text-gray-400 leading-relaxed">
            黑市商会秘传：跨界外汇市场受时空裂隙干扰剧烈波动，当通胀率高于 2.0x 时将星之碎片与虚空晶石兑出为 Gil 乃无上暴利之法！
          </div>
        </div>
      </div>
    </div>

    <!-- 全域以太金融汇率、跨界黑市期货结算与反通胀对冲工坊 (v2.2.285) -->
    <div id="aether-finance-studio" class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-[#1c0f24] via-[#121324] to-[#0a0d1a] border border-rose-500/40 shadow-[0_0_40px_rgba(244,63,94,0.22)] space-y-6">
      <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-4 border-b border-rose-900/50 pb-5">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-bold bg-rose-500/20 text-rose-300 border border-rose-500/30">
              AETHER MACRO-FINANCE & FUTURES STUDIO
            </span>
            <span class="text-xs text-rose-400 font-mono">v2.2.285 官方实机金融矩阵</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 mt-1">
            <span>📈</span> 全域以太金融汇率、跨界黑市期货结算与反通胀对冲工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-3xl leading-relaxed">
            面向 Godot 4.6 LTS 全域宏观金融体系：实时推演以太金本位刚性兑付、跨界黑市多维期货掉期合约、恒定乘积 AMM 做市池与反通胀对冲避险基金。
          </p>
        </div>

        <div class="flex flex-wrap items-center gap-2">
          <n-button size="small" secondary type="error" @click="resetAetherFinanceParams">
            🔄 重置金融参数
          </n-button>
          <n-button size="small" secondary type="warning" @click="injectLiquidityBonus">
            💧 注入做市流动性 +500,000G
          </n-button>
          <n-button size="small" type="primary" class="font-bold shadow" @click="exportAetherFinanceCertificate">
            📜 导出以太金融方案书
          </n-button>
        </div>
      </div>

      <!-- 金融机制选择器 -->
      <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between">
          <span class="text-xs font-bold text-rose-300 uppercase tracking-wider flex items-center gap-1.5">
            <span>⚖️</span>
            <span>{{ financialInstrumentsList.length }} 大以太金融衍生模式 (Aether Financial Instruments)</span>
          </span>
          <span class="text-[11px] text-gray-400">选择当前运作的宏观金融工具</span>
        </div>
        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          <div role="button" tabindex="0" :aria-pressed="selectedInstrumentId === inst.id" @keydown.enter.self.prevent="selectedInstrumentId = inst.id" @keydown.space.self.prevent="selectedInstrumentId = inst.id"
            v-for="inst in financialInstrumentsList"
            :key="inst.id"
            class="p-3.5 rounded-xl border transition-all cursor-pointer relative overflow-hidden keyboard-select-card"
            :class="selectedInstrumentId === inst.id ? `${inst.color} ring-2 ring-rose-400 shadow-[0_0_15px_rgba(244,63,94,0.3)]` : 'border-slate-800 bg-slate-950/60 hover:border-slate-700'"
            @click="selectedInstrumentId = inst.id"
          >
            <div class="flex items-center justify-between mb-2">
              <span class="text-2xl">{{ inst.icon }}</span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-900 border border-slate-700 text-gray-300">
                {{ inst.rateFeature }}
              </span>
            </div>
            <div class="font-bold text-sm text-white mb-1">{{ inst.name }}</div>
            <p class="text-xs text-gray-400 leading-snug">{{ inst.desc }}</p>
          </div>
        </div>
      </div>

      <!-- 参数调节与遥测仪表盘 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- 左侧参数调节 -->
        <div class="lg:col-span-7 p-5 rounded-xl bg-slate-900/90 border border-slate-800 space-y-5">
          <div class="flex items-center justify-between border-b border-slate-800 pb-3">
            <span class="text-xs font-bold text-white uppercase tracking-wider flex items-center gap-1.5">
              <span>🎛️</span>
              <span>宏观金融调控参数</span>
            </span>
            <n-tag type="error" size="tiny" round>实机连续微调</n-tag>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>以太金/基准金币基础汇率 (Aether Baseline Rate)</span>
                <span class="font-mono font-bold text-rose-400">{{ aetherExchangeRate.toLocaleString() }} Gil/Ether</span>
              </div>
              <n-slider id="economy-aether-exchange-rate" name="economy-aether-exchange-rate" v-control-id v-control-label="'以太金/基准金币基础汇率 (Aether Baseline Rate)'" v-model:value="aetherExchangeRate" :min="100" :max="5000" :step="50" />
              <div class="flex justify-between text-[10px] text-gray-400 mt-0.5">
                <span>100 Gil (初级以太)</span>
                <span>1,250 Gil (标准锚定)</span>
                <span>5,000 Gil (奇点通胀)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>全域宏观物价通胀指数 (Inflation Factor)</span>
                <span class="font-mono font-bold text-amber-400">{{ inflationIndex.toFixed(2) }}x</span>
              </div>
              <n-slider id="economy-inflation-index" name="economy-inflation-index" v-control-id v-control-label="'全域宏观物价通胀指数 (Inflation Factor)'" v-model:value="inflationIndex" :min="0.5" :max="4.0" :step="0.05" />
              <div class="flex justify-between text-[10px] text-gray-400 mt-0.5">
                <span>0.50x (通货紧缩)</span>
                <span>1.35x (温和增长)</span>
                <span>4.00x (恶性超级通胀)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>跨界期货多空杠杆倍数 (Futures Leverage)</span>
                <span class="font-mono font-bold text-cyan-400">{{ leverageMultiplier.toFixed(1) }}x</span>
              </div>
              <n-slider id="economy-leverage-multiplier" name="economy-leverage-multiplier" v-control-id v-control-label="'跨界期货多空杠杆倍数 (Futures Leverage)'" v-model:value="leverageMultiplier" :min="1.0" :max="10.0" :step="0.5" />
              <div class="flex justify-between text-[10px] text-gray-400 mt-0.5">
                <span>1.0x (现货对冲)</span>
                <span>3.5x (标准机构)</span>
                <span>10.0x (穿仓极限)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs text-gray-300 mb-1">
                <span>以太做市流动性池总深度 (Liquidity Pool Depth)</span>
                <span class="font-mono font-bold text-purple-400">{{ (liquidityPoolDepth / 1000).toFixed(0) }}k Gil</span>
              </div>
              <n-slider id="economy-liquidity-pool-depth" name="economy-liquidity-pool-depth" v-control-id v-control-label="'以太做市流动性池总深度 (Liquidity Pool Depth)'" v-model:value="liquidityPoolDepth" :min="100000" :max="5000000" :step="50000" />
              <div class="flex justify-between text-[10px] text-gray-400 mt-0.5">
                <span>100k Gil (浅水池)</span>
                <span>1,200k Gil (标准深度)</span>
                <span>5,000k Gil (超深巨鲸池)</span>
              </div>
            </div>
          </div>

          <!-- 3 个金融安全与调控机制开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>⚡</span> 波动率单日熔断保护阀 (Market Circuit Breaker)
                </div>
                <div class="text-[10px] text-gray-400">单日汇率波动超 20% 时强制平抑价差并冻结高杠杆穿仓清算</div>
              </div>
              <n-switch id="economy-circuit-breaker-active" name="economy-circuit-breaker-active" v-control-id aria-label="波动率单日熔断保护阀 (Market Circuit Breaker)" v-model:value="circuitBreakerActive" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🛡️</span> 负利率储蓄抗性结界 (Negative Interest Ward)
                </div>
                <div class="text-[10px] text-gray-400">杜绝滞胀环境下以太储蓄本金缩水，提供保底 +2.5% 年化收益支持</div>
              </div>
              <n-switch id="economy-negative-interest-ward" name="economy-negative-interest-ward" v-control-id aria-label="负利率储蓄抗性结界 (Negative Interest Ward)" v-model:value="negativeInterestWard" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/70 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-white flex items-center gap-1.5">
                  <span>🔄</span> 跨界套利关税全额返还 (Arbitrage Tax Rebate)
                </div>
                <div class="text-[10px] text-gray-400">为跨次元做市商返还 70% 交易摩擦税，期货预期年化收益增幅 +25%</div>
              </div>
              <n-switch id="economy-arbitrage-tax-rebate" name="economy-arbitrage-tax-rebate" v-control-id aria-label="跨界套利关税全额返还 (Arbitrage Tax Rebate)" v-model:value="arbitrageTaxRebate" />
            </div>
          </div>
        </div>

        <!-- 右侧金融遥测与操作卡片 -->
        <div class="lg:col-span-5 flex flex-col justify-between space-y-4">
          <div class="p-5 rounded-xl bg-gradient-to-br from-slate-900/90 to-rose-950/40 border border-rose-500/30 space-y-4">
            <div class="flex items-center justify-between border-b border-rose-500/20 pb-2">
              <span class="text-xs font-bold text-rose-300 uppercase tracking-widest flex items-center gap-1.5">
                <span>📊</span> 实时金融精算遥测 (Actuarial Telemetry)
              </span>
              <span class="text-[10px] font-mono text-emerald-400">● 金融信道连通</span>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-slate-950/80 border border-rose-500/20">
                <div class="text-[10px] text-gray-400">以太综合公允净值</div>
                <div class="text-lg font-black text-rose-400 font-mono mt-1">
                  {{ calculatedAetherNetValue.toLocaleString() }} <span class="text-xs font-normal">Gil</span>
                </div>
                <div class="eco-telemetry-rose text-[9px] text-rose-500/80 mt-0.5">通胀调和结算公允估价</div>
              </div>

              <div class="p-3 rounded-lg bg-slate-950/80 border border-amber-500/20">
                <div class="text-[10px] text-gray-400">期货预期年化收益</div>
                <div class="text-lg font-black text-amber-400 font-mono mt-1">
                  {{ calculatedFuturesExpectedYield.toLocaleString() }} <span class="text-xs font-normal">Gil</span>
                </div>
                <div class="eco-telemetry-amber text-[9px] text-amber-500/80 mt-0.5">跨次元掉期合约套利</div>
              </div>

              <div class="p-3 rounded-lg bg-slate-950/80 border border-cyan-500/20">
                <div class="text-[10px] text-gray-400">反通胀避险对冲效率</div>
                <div class="text-lg font-black text-cyan-400 font-mono mt-1">
                  {{ calculatedHedgeEfficiency }}
                </div>
                <div class="eco-telemetry-cyan text-[9px] text-cyan-500/80 mt-0.5">流动性池抗通胀韧性</div>
              </div>

              <div class="p-3 rounded-lg bg-slate-950/80 border border-purple-500/20">
                <div class="text-[10px] text-gray-400">衍生品风险溢价利差</div>
                <div class="text-lg font-black text-purple-400 font-mono mt-1">
                  {{ calculatedRiskSpread }}
                </div>
                <div class="eco-telemetry-purple text-[9px] text-purple-500/80 mt-0.5">杠杆平仓风险偏好度</div>
              </div>
            </div>

            <!-- 当前金融模式摘要 -->
            <div class="p-3 rounded-lg bg-slate-950/90 border border-slate-800 text-xs space-y-1">
              <div class="flex items-center justify-between text-gray-400">
                <span>运行模式:</span>
                <span class="font-bold text-white">{{ currentFinancialInstrument?.name }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>机制特质:</span>
                <span class="font-mono text-rose-300">{{ currentFinancialInstrument?.rateFeature }}</span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>熔断机制:</span>
                <span class="font-mono" :class="circuitBreakerActive ? 'text-emerald-400' : 'text-gray-400'">
                  {{ circuitBreakerActive ? '有效部署 (阈值 20%)' : '未启用' }}
                </span>
              </div>
              <div class="flex items-center justify-between text-gray-400">
                <span>对冲结界:</span>
                <span class="font-mono" :class="negativeInterestWard ? 'text-cyan-400' : 'text-gray-400'">
                  {{ negativeInterestWard ? '保底 +2.5% 年化' : '已旁路' }}
                </span>
              </div>
            </div>
          </div>

          <!-- 模拟与导出按钮 -->
          <div class="flex flex-wrap gap-2">
            <button
              type="button"
              class="flex-1 py-2.5 rounded-xl bg-gradient-to-r from-rose-600 to-purple-600 hover:from-rose-500 hover:to-purple-500 text-white font-bold text-xs shadow-lg shadow-rose-600/30 transition-all cursor-pointer flex items-center justify-center gap-1.5"
              @click="runAetherFinanceSimulation"
              :disabled="isFinanceSimulating"
            >
              <span>{{ isFinanceSimulating ? '⏳' : '🚀' }}</span>
              {{ isFinanceSimulating ? '跨界金融推演中...' : '启动五阶段以太金融对冲推演' }}
            </button>
            <button
              type="button"
              class="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-bold text-gray-200 border border-slate-700 transition-all cursor-pointer flex items-center gap-1"
              @click="exportAetherFinanceCertificate"
            >
              <span>📄</span> 导出凭证
            </button>
          </div>
        </div>
      </div>

      <!-- 五阶段金融对冲推演终端 -->
      <div class="p-5 rounded-xl bg-slate-950 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between">
          <div class="flex items-center gap-2">
            <span class="text-base">💻</span>
            <h3 class="text-xs font-bold text-white font-mono uppercase">以太金融结算控制台 (Aether Futures Settlement Console)</h3>
          </div>
          <div class="flex items-center gap-2">
            <span v-if="isFinanceSimulating" class="text-xs text-rose-400 font-mono">
              STAGE {{ financeSimStage }}/5 推演中
            </span>
            <span v-else-if="financeSimFinished" class="text-xs text-emerald-400 font-mono">
              ✓ 金融对冲就绪
            </span>
            <button
              type="button"
              class="text-xs text-gray-400 hover:text-white px-2 py-0.5 rounded bg-slate-900 border border-slate-800 cursor-pointer"
              @click="financeTerminalLogs = []"
            >
              清屏
            </button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="金融推演终端日志" class="h-40 p-3 rounded-lg bg-black/90 border border-slate-900 font-mono text-xs overflow-y-auto space-y-1 text-gray-300">
          <div v-if="financeTerminalLogs.length === 0" class="text-gray-400 italic">
            [终端待命中] 点击“启动五阶段以太金融对冲推演”以解算汇率套利、期货穿仓边界与反通胀对冲效率...
          </div>
          <div v-for="(log, idx) in financeTerminalLogs" :key="idx" class="leading-relaxed">
            <span class="text-gray-400">[{{ log.time }}]</span>
            <span :class="log.color"> {{ log.message }}</span>
          </div>
        </div>
      </div>
    </div>


    <!-- Godot 4.x 核心实机代码展台 -->
    <div class="p-6 rounded-2xl bg-[#090d16] border border-slate-800 space-y-4">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800/80 pb-3 audit-wrap-row">
        <div class="flex flex-wrap items-center gap-3 audit-wrap-row">
          <div class="flex items-center gap-1.5">
            <span class="text-base">📜</span>
            <span class="font-mono text-sm font-bold text-amber-300">Godot 4.6 LTS 核心实机算法引擎</span>
          </div>
          <div tabindex="0" role="group" aria-label="核心实机算法源码" class="src-tabs-strip flex items-center gap-1 bg-slate-950 p-1 rounded-lg border border-slate-800 audit-tab-bar">
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'alchemy'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'alchemy' ? 'bg-amber-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'alchemy'"
            >
              alchemist_mix_system.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'tail'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'tail' ? 'bg-cyan-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'tail'"
            >
              tail_exchange_system.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'auction'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'auction' ? 'bg-purple-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'auction'"
            >
              black_market_auction_engine.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'finance'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'finance' ? 'bg-rose-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'finance'"
            >
              aether_macro_finance_engine.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'futures'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'futures' ? 'bg-emerald-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'futures'"
            >
              spacetime_futures_settlement.gd
            </button>
            <button
              type="button"
              :aria-pressed="activeCodeTab === 'amm'"
              class="px-2.5 py-1 rounded text-xs font-mono transition-all cursor-pointer"
              :class="activeCodeTab === 'amm' ? 'bg-cyan-500 text-slate-950 font-bold' : 'text-gray-400 hover:text-white'"
              @click="activeCodeTab = 'amm'"
            >
              anti_inflation_liquidity_amm.gd
            </button>
          </div>
        </div>
        <n-button size="tiny" secondary type="warning" @click="copyGodotCode">
          {{ copiedActions.godot ? '✓ 已复制代码' : '复制代码' }}
        </n-button>
      </div>

      <pre tabindex="0" role="region" aria-label="Godot 4.x 核心实机算法引擎源码" class="p-4 rounded-xl bg-slate-950 text-xs font-mono text-gray-300 overflow-x-auto leading-relaxed border border-slate-900 max-h-96">{{ currentGodotCodeText }}</pre>
    </div>

    <!-- ⚗️ 工坊 4: 跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊 (Cross-Realm Exchange, Gil Circuit Breaker & Primal Auction Studio v2.2.308) -->
    <div
      id="primal-auction-studio"
      class="p-6 sm:p-8 rounded-2xl bg-gradient-to-br from-amber-950/80 via-slate-900/90 to-yellow-950/80 border border-amber-500/40 shadow-[0_0_40px_rgba(245,158,11,0.22)] space-y-6 relative overflow-hidden"
    >
      <div class="absolute -right-20 -top-20 w-72 h-72 bg-amber-600/10 rounded-full blur-3xl pointer-events-none"></div>
      <div class="absolute -left-20 -bottom-20 w-72 h-72 bg-yellow-600/10 rounded-full blur-3xl pointer-events-none"></div>

      <!-- 头部与操作区 -->
      <div class="relative z-10 flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-amber-900/60 pb-5">
        <div>
          <div class="flex items-center gap-2 mb-1.5 flex-wrap">
            <span class="px-2.5 py-0.5 rounded text-[11px] font-black font-mono bg-amber-500/20 text-amber-300 border border-amber-500/40">
              PRIMAL AUCTION &amp; CIRCUIT BREAKER v2.2.308
            </span>
            <span class="text-xs text-amber-300/80 font-mono">跨界黑市汇率平抑与太古暗标拍卖行</span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white flex items-center gap-2 tracking-wide">
            <span>⚗️</span> 跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊
          </h2>
          <p class="text-xs text-gray-300 mt-1 max-w-2xl leading-relaxed">
            基于 Godot 4.6 LTS 实时仿真：驱动 {{ marketIndexList.length }} 大商业城邦宏观金价对冲、恶性通胀 20% 自动熔断断路器、太古圣遗物暗标竞拍与 999999999 亿级金币解限。
          </p>
        </div>

        <div class="flex items-center gap-2 flex-wrap self-start md:self-auto">
          <n-button
            type="info"
            size="small"
            round
            secondary
            @click="resetPrimalAuctionParameters"
          >
            重置参数
          </n-button>
          <n-button
            type="primary"
            size="small"
            round
            secondary
            :loading="isSimulatingPrimalAuction"
            @click="runPrimalAuctionSimulation"
          >
            <template #icon><span>⚡</span></template>
            启动经济推演
          </n-button>
          <n-button
            type="warning"
            size="small"
            round
            secondary
            @click="exportPrimalAuctionCertificate"
          >
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 跨界经济流派原型 -->
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 relative z-10">
        <div role="button" tabindex="0" :aria-pressed="selectedPrimalEconomyArchetypeId === archetype.id" @keydown.enter.self.prevent="selectedPrimalEconomyArchetypeId = archetype.id" @keydown.space.self.prevent="selectedPrimalEconomyArchetypeId = archetype.id"
          v-for="archetype in primalEconomyArchetypes"
          :key="archetype.id"
          class="p-4 rounded-xl cursor-pointer transition-all duration-300 border text-left keyboard-select-card"
          :class="selectedPrimalEconomyArchetypeId === archetype.id
            ? 'bg-amber-950/50 border-amber-400 shadow-[0_0_20px_rgba(245,158,11,0.3)]'
            : 'bg-slate-900/60 border-slate-800 hover:border-amber-600/50'"
          @click="selectedPrimalEconomyArchetypeId = archetype.id"
        >
          <div class="flex items-center justify-between mb-2">
            <span class="text-2xl">{{ archetype.icon }}</span>
            <n-tag size="tiny" :type="archetype.tagType" round>{{ archetype.tag }}</n-tag>
          </div>
          <div class="font-bold text-sm text-gray-100">{{ archetype.name }}</div>
          <div class="text-[11px] text-amber-300/80 font-mono mt-0.5">{{ archetype.market }}</div>
          <p class="audit-full-text text-xs text-gray-400 mt-2 leading-relaxed">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800/80 flex items-center justify-between text-[11px] text-gray-400 font-mono">
            <span>成交流水: {{ (archetype.baseTurnover / 10000).toFixed(0) }}万G</span>
            <span class="text-yellow-400">收益率: +{{ archetype.yieldPct }}%</span>
          </div>
        </div>
      </div>

      <!-- 核心调控滑块与高能开关 -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-5 relative z-10">
        <!-- 左侧参数微调面板 -->
        <div class="lg:col-span-7 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-800 pb-2">
            <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
              <span>⚙️</span> 汇率对冲与金币熔断参数连续微调
            </span>
            <span class="text-[11px] font-mono text-amber-400">Continuous Macro Finance Dynamics</span>
          </div>

          <div class="space-y-4">
            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">跨界时空汇率对冲比率 (Exchange Hedging Ratio):</span>
                <span class="font-mono text-amber-400 font-bold">{{ exchangeHedgingRatio.toFixed(1) }}x</span>
              </div>
              <n-slider id="economy-exchange-hedging-ratio" name="economy-exchange-hedging-ratio" v-control-id v-control-label="'跨界时空汇率对冲比率 (Exchange Hedging Ratio)'" v-model:value="exchangeHedgingRatio" :min="1.0" :max="5.0" :step="0.1" />
              <div class="flex justify-between text-[10px] text-gray-400 font-mono mt-0.5">
                <span>标准平价 (1.0x)</span>
                <span>深度对冲 (2.8x)</span>
                <span>太古极差套利 (5.0x)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">吉尔金币熔断触发波动率 (Circuit Breaker Volatility):</span>
                <span class="font-mono text-red-400 font-bold">±{{ gilCircuitBreakerVolatility }}%</span>
              </div>
              <n-slider id="economy-gil-circuit-breaker-volatility" name="economy-gil-circuit-breaker-volatility" v-control-id v-control-label="'吉尔金币熔断触发波动率 (Circuit Breaker Volatility)'" v-model:value="gilCircuitBreakerVolatility" :min="5" :max="50" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-400 font-mono mt-0.5">
                <span>超敏预警 (5%)</span>
                <span>标准熔断 (20%)</span>
                <span>高宽容度 (50%)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">太古暗标竞拍加价杠杆 (Auction Bid Leverage):</span>
                <span class="font-mono text-yellow-400 font-bold">{{ auctionBidLeverage.toFixed(1) }}x</span>
              </div>
              <n-slider id="economy-auction-bid-leverage" name="economy-auction-bid-leverage" v-control-id v-control-label="'太古暗标竞拍加价杠杆 (Auction Bid Leverage)'" v-model:value="auctionBidLeverage" :min="1.0" :max="10.0" :step="0.5" />
              <div class="flex justify-between text-[10px] text-gray-400 font-mono mt-0.5">
                <span>平价起拍 (1.0x)</span>
                <span>激烈角逐 (4.0x)</span>
                <span>天价志在必得 (10.0x)</span>
              </div>
            </div>

            <div>
              <div class="flex justify-between text-xs mb-1">
                <span class="text-gray-300 font-medium">黑市税收与手续费返还率 (Market Fee Rebate Rate):</span>
                <span class="font-mono text-cyan-400 font-bold">{{ marketFeeRebateRate }}%</span>
              </div>
              <n-slider id="economy-market-fee-rebate-rate" name="economy-market-fee-rebate-rate" v-control-id v-control-label="'黑市税收与手续费返还率 (Market Fee Rebate Rate)'" v-model:value="marketFeeRebateRate" :min="10" :max="100" :step="5" />
              <div class="flex justify-between text-[10px] text-gray-400 font-mono mt-0.5">
                <span>基础退税 (10%)</span>
                <span>商会特权 (50%)</span>
                <span>零摩擦全返 (100%)</span>
              </div>
            </div>
          </div>

          <!-- 三大高能保障开关 -->
          <div class="pt-3 border-t border-slate-800 space-y-2.5">
            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">时空恶性通胀自动熔断断路器 (Inflation Circuit Breaker)</div>
                <div class="text-[11px] text-gray-400">物价单日波动突破阈值时全域交易强制冻结，杜绝黑市炒作崩盘</div>
              </div>
              <n-switch id="economy-hyper-inflation-circuit-breaker" name="economy-hyper-inflation-circuit-breaker" v-control-id aria-label="时空恶性通胀自动熔断断路器 (Inflation Circuit Breaker)" v-model:value="hyperInflationCircuitBreaker" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">跨次元黑市零滑点恒定乘积池 (Zero Slippage AMM Pool)</div>
                <div class="text-[11px] text-gray-400">依托太古储备金库保障，大额以太与吉尔金币兑换实现 0 摩擦无损成交</div>
              </div>
              <n-switch id="economy-zero-slippage-amm-pool" name="economy-zero-slippage-amm-pool" v-control-id aria-label="跨次元黑市零滑点恒定乘积池 (Zero Slippage AMM Pool)" v-model:value="zeroSlippageAmmPool" size="small" />
            </div>

            <div class="flex items-center justify-between p-2.5 rounded-lg bg-slate-950/60 border border-slate-800">
              <div class="space-y-0.5">
                <div class="text-xs font-bold text-gray-200">999999999 太古金币财富天花板解除 (Infinite Wealth Cap Governor)</div>
                <div class="text-[11px] text-gray-400">突破传统 99,999,999 吉尔上限限制，支持储存最高达 9,999,999,999 太古圣金</div>
              </div>
              <n-switch id="economy-infinite-wealth-cap-governor" name="economy-infinite-wealth-cap-governor" v-control-id aria-label="999999999 太古金币财富天花板解除 (Infinite Wealth Cap Governor)" v-model:value="infiniteWealthCapGovernor" size="small" />
            </div>
          </div>
        </div>

        <!-- 右侧指标计算与沙盘推演 -->
        <div class="lg:col-span-5 bg-slate-900/70 p-4 sm:p-5 rounded-xl border border-slate-800 flex flex-col justify-between space-y-4">
          <div class="space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-2">
              <span class="text-xs font-bold text-gray-300 flex items-center gap-1.5">
                <span>📊</span> 实时解算宏观经济与套利能效
              </span>
              <n-tag size="tiny" type="warning" round>Economy Resolved</n-tag>
            </div>

            <div class="grid grid-cols-2 gap-3">
              <div class="p-3 rounded-lg bg-amber-950/30 border border-amber-700/40">
                <div class="text-[11px] text-gray-400">单周期预估总成交额</div>
                <div class="text-lg font-black text-amber-300 font-mono mt-0.5">{{ (calculatedTotalTurnover / 10000).toFixed(0) }}万 Gil</div>
                <div class="text-[10px] text-amber-400/80 mt-0.5">全城邦流动性汇聚</div>
              </div>

              <div class="p-3 rounded-lg bg-yellow-950/30 border border-yellow-700/40">
                <div class="text-[11px] text-gray-400">预期期货对冲净利润</div>
                <div class="text-lg font-black text-yellow-300 font-mono mt-0.5">{{ (calculatedNetArbitrageProfit / 10000).toFixed(0) }}万 Gil</div>
                <div class="text-[10px] text-yellow-400/80 mt-0.5">零滑点对冲红利</div>
              </div>

              <div class="p-3 rounded-lg bg-emerald-950/30 border border-emerald-700/40">
                <div class="text-[11px] text-gray-400">全域平准稳态系数</div>
                <div class="text-lg font-black text-emerald-300 font-mono mt-0.5">{{ calculatedMarketStabilityCoeff }}%</div>
                <div class="text-[10px] text-emerald-400/80 mt-0.5">抗通胀平抑指数</div>
              </div>

              <div class="p-3 rounded-lg bg-purple-950/30 border border-purple-700/40">
                <div class="text-[11px] text-gray-400">商业金融认证评级</div>
                <div class="text-sm font-black text-purple-300 font-mono mt-1">{{ calculatedFinancialRankTier }}</div>
                <div class="text-[10px] text-purple-400/80 mt-0.5">太古商会主权认证</div>
              </div>
            </div>
          </div>

          <!-- 推演终端 -->
          <div class="p-3.5 rounded-lg bg-slate-950/70 border border-slate-800 space-y-2">
            <div class="flex items-center justify-between text-xs">
              <span class="text-gray-400">五阶段宏观金融推演进度:</span>
              <span class="font-mono text-amber-400 font-bold">{{ primalSimStep }}/5 阶段</span>
            </div>
            <n-progress
              type="line"
              :percentage="(primalSimStep / 5) * 100"
              :status="primalSimStep === 5 ? 'success' : 'warning'"
              :show-indicator="false"
              processing
            />
            <div class="text-[11px] text-gray-300 font-mono bg-slate-900/90 p-2 rounded border border-slate-800/80 min-h-[48px] flex items-center">
              <span>{{ primalSimCurrentLog }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 实机驱动源码展台 -->
      <div class="bg-slate-900/80 p-4 sm:p-5 rounded-xl border border-slate-800 space-y-3 relative z-10">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-800 pb-2">
          <div class="flex items-center gap-2">
            <span class="text-sm font-bold text-gray-200">Godot 4.6 LTS 实机引擎源码架构展台</span>
            <n-tag size="tiny" type="warning" round>RefCounted 零开销架构</n-tag>
          </div>
          <div class="src-tabs-row flex items-center gap-2">
            <div tabindex="0" role="group" aria-label="太古拍卖源码" class="src-tabs-strip flex rounded-lg bg-slate-950 p-1 border border-slate-800 audit-tab-bar">
              <button
                type="button"
                :aria-pressed="activePrimalCodeTab === 'broker'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activePrimalCodeTab === 'broker' ? 'bg-amber-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activePrimalCodeTab = 'broker'"
              >
                exchange_broker.gd
              </button>
              <button
                type="button"
                :aria-pressed="activePrimalCodeTab === 'breaker'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activePrimalCodeTab === 'breaker' ? 'bg-amber-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activePrimalCodeTab = 'breaker'"
              >
                gil_circuit_breaker.gd
              </button>
              <button
                type="button"
                :aria-pressed="activePrimalCodeTab === 'auction'"
                class="px-2.5 py-1 text-xs rounded transition-all"
                :class="activePrimalCodeTab === 'auction' ? 'bg-amber-600 text-white font-bold' : 'text-gray-400 hover:text-white'"
                @click="activePrimalCodeTab = 'auction'"
              >
                primal_auction_system.gd
              </button>
            </div>
            <n-button size="small" type="primary" secondary round @click="copyPrimalAuctionCode">
              {{ copiedActions.primal ? '✓ 已复制源码' : '复制源码' }}
            </n-button>
          </div>
        </div>

        <div tabindex="0" role="region" aria-label="太古拍卖与金币熔断 Godot 源码" class="p-3.5 rounded-lg bg-[#0d1117] border border-slate-800 font-mono text-[11px] text-gray-300 overflow-x-auto max-h-72 custom-scrollbar">
          <pre><code>{{ currentPrimalAuctionCode }}</code></pre>
        </div>
      </div>
    </div>

    <!-- 全域经济平抑、跨界商会流通与物价通胀沙盘工坊 (v2.2.326 重磅实装) -->
    <div id="global-equilibrium-studio" class="global-equilibrium-studio p-6 sm:p-8 rounded-2xl bg-gradient-to-b from-slate-900/95 via-amber-950/20 to-slate-900/95 border border-amber-500/40 shadow-[0_0_40px_rgba(245,158,11,0.15)] space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-amber-500/30 pb-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="px-2.5 py-0.5 rounded-full bg-amber-500/20 text-amber-300 font-mono text-xs font-bold border border-amber-500/30">
              GLOBAL ECONOMY EQUILIBRIUM & TRADE MATRIX
            </span>
            <span class="px-2 py-0.5 rounded bg-emerald-500/20 text-emerald-300 font-mono text-[10px]">
              v2.2.326 旗舰实装
            </span>
          </div>
          <h2 class="text-xl sm:text-2xl font-black text-white mt-1 flex items-center gap-2">
            <span>⚖️</span> 太古全域经济平抑、跨界商会流通与物价通胀沙盘工坊
          </h2>
          <p class="text-xs sm:text-sm text-gray-300 mt-1 max-w-3xl">
            提供城邦商会零关税互通、太古央行吉尔平准基金干预、以太期货期权套期保值与 Godot 4.6 LTS 底层宏观金融风控状态机。
          </p>
        </div>
        <div class="studio-action-row flex flex-wrap items-center gap-2">
          <n-button size="small" round secondary type="warning" @click="resetEquilibriumDefaults">
            <template #icon><span>↺</span></template>
            重置参数
          </n-button>
          <n-button size="small" round type="warning" :loading="isEquilibriumSimulating" @click="runGlobalEquilibriumSimulation">
            <template #icon><span>⚡</span></template>
            激发金融推演
          </n-button>
          <n-button size="small" round secondary type="info" @click="exportEquilibriumCert">
            <template #icon><span>📜</span></template>
            导出方案证书
          </n-button>
        </div>
      </div>

      <!-- 经济平抑原型 -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div role="button" tabindex="0" :aria-pressed="selectedEquilibriumArchetype === archetype.id" @keydown.enter.self.prevent="selectEquilibriumArchetype(archetype.id)" @keydown.space.self.prevent="selectEquilibriumArchetype(archetype.id)"
          v-for="archetype in equilibriumArchetypes"
          :key="archetype.id"
          class="p-4 rounded-xl border transition-all cursor-pointer relative overflow-hidden keyboard-select-card"
          :class="selectedEquilibriumArchetype === archetype.id ? 'bg-amber-950/40 border-amber-500 ring-2 ring-amber-500/30' : 'bg-slate-900/60 border-slate-800 hover:border-slate-700'"
          @click="selectEquilibriumArchetype(archetype.id)"
        >
          <div class="flex items-start justify-between">
            <div class="text-2xl">{{ archetype.icon }}</div>
            <span class="text-[10px] px-2 py-0.5 rounded-full font-mono font-bold" :class="archetype.tagClass">
              {{ archetype.typeTag }}
            </span>
          </div>
          <h3 class="font-bold text-white text-base mt-2">{{ archetype.name }}</h3>
          <p class="text-xs text-amber-300/80 mt-1">{{ archetype.desc }}</p>
          <div class="mt-3 pt-2 border-t border-slate-800 text-[11px] space-y-1 text-gray-400">
            <div class="flex justify-between">
              <span>核心金融工具:</span>
              <span class="text-cyan-300 font-mono">{{ archetype.financialTool }}</span>
            </div>
            <div class="flex justify-between">
              <span>市场托底职能:</span>
              <span class="text-emerald-300 font-mono">{{ archetype.marketFunction }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 四维经济金融调控滑块 -->
      <div class="p-5 rounded-xl bg-slate-950/70 border border-slate-800 space-y-4">
        <div class="text-sm font-bold text-white flex items-center justify-between">
          <span class="flex items-center gap-2"><span>🎛️</span> 通胀基准与大宗商贸流动性参数</span>
          <span class="text-xs text-amber-400 font-mono">Realtime Macroeconomic Matrix</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">全境通胀率调控基准 (%):</span>
              <span class="text-amber-400 font-mono font-bold">{{ inflationRateBasisPct.toFixed(1) }}% (CPI 均衡锚)</span>
            </div>
            <n-slider id="economy-inflation-rate-basis-pct" name="economy-inflation-rate-basis-pct" v-control-id v-control-label="'全境通胀率调控基准 (%)'" v-model:value="inflationRateBasisPct" :min="-5" :max="25" :step="0.5" />
            <div class="flex justify-between text-[10px] text-gray-400">
              <span>-5% 通缩紧缩</span>
              <span>3.2% 温和繁荣</span>
              <span>25% 恶性恶化</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">跨界商会大宗物流周转天数 (Day):</span>
              <span class="text-cyan-400 font-mono font-bold">{{ tradeTurnoverDays }} 天 (高频货运)</span>
            </div>
            <n-slider id="economy-trade-turnover-days" name="economy-trade-turnover-days" v-control-id v-control-label="'跨界商会大宗物流周转天数 (Day)'" v-model:value="tradeTurnoverDays" :min="1" :max="30" :step="1" />
            <div class="flex justify-between text-[10px] text-gray-400">
              <span>1 天 极速空运</span>
              <span>7 天 经典海运</span>
              <span>30 天 跨界陆路</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">央行平准基金干预资金规模 (百万Gil):</span>
              <span class="text-emerald-400 font-mono font-bold">{{ stabilizationFundMlnGil }} M Gil (托底储备)</span>
            </div>
            <n-slider id="economy-stabilization-fund-mln-gil" name="economy-stabilization-fund-mln-gil" v-control-id v-control-label="'央行平准基金干预资金规模 (百万Gil)'" v-model:value="stabilizationFundMlnGil" :min="10" :max="500" :step="10" />
            <div class="flex justify-between text-[10px] text-gray-400">
              <span>10M 微型调剂</span>
              <span>150M 标配托底</span>
              <span>500M 救市巨资</span>
            </div>
          </div>

          <div class="space-y-2">
            <div class="flex justify-between text-xs">
              <span class="text-gray-300">期货合约套期保值覆盖率 (%):</span>
              <span class="text-purple-400 font-mono font-bold">{{ futuresHedgeCoveragePct }}% (险情免疫)</span>
            </div>
            <n-slider id="economy-futures-hedge-coverage-pct" name="economy-futures-hedge-coverage-pct" v-control-id v-control-label="'期货合约套期保值覆盖率 (%)'" v-model:value="futuresHedgeCoveragePct" :min="20" :max="100" :step="5" />
            <div class="flex justify-between text-[10px] text-gray-400">
              <span>20% 敞口较大</span>
              <span>85% 安全对冲</span>
              <span>100% 绝对套保</span>
            </div>
          </div>
        </div>
      </div>

      <!-- 三大经济平抑特权开关 -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">商业城邦跨区域贸易关税全免</div>
            <div class="text-[10px] text-gray-400 mt-0.5">物流跨界 0 损耗与物价无缝拉平</div>
          </div>
          <n-switch id="economy-enable-zero-tariff-pact" name="economy-enable-zero-tariff-pact" v-control-id aria-label="商业城邦跨区域贸易关税全免" v-model:value="enableZeroTariffPact" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">恶性通胀单日波幅 ±10% 熔断冷冻</div>
            <div class="text-[10px] text-gray-400 mt-0.5">平准基金毫秒级自动介入平抑崩盘</div>
          </div>
          <n-switch id="economy-enable-extreme-volatility-circuit-breaker" name="economy-enable-extreme-volatility-circuit-breaker" v-control-id aria-label="恶性通胀单日波幅 ±10% 熔断冷冻" v-model:value="enableExtremeVolatilityCircuitBreaker" size="small" />
        </div>

        <div class="p-4 rounded-xl bg-slate-950/70 border border-slate-800 flex items-center justify-between">
          <div>
            <div class="text-xs font-bold text-white">隐士洞窟 {{ tailDefinitions.length }} 色尾巴自由汇兑绿通</div>
            <div class="text-[10px] text-gray-400 mt-0.5">神器兑换与高维资源实时秒结算</div>
          </div>
          <n-switch id="economy-enable-tail-exchange-green-channel" name="economy-enable-tail-exchange-green-channel" v-control-id aria-label="隐士洞窟尾巴自由汇兑绿通" v-model:value="enableTailExchangeGreenChannel" size="small" />
        </div>
      </div>

      <!-- 关键实时指标卡片 -->
      <div class="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">全域物价综合稳定指数</div>
          <div class="text-xl sm:text-2xl font-black text-amber-400 font-mono mt-1">
            {{ cpiStabilityIndexPct }}%
          </div>
          <div class="text-[10px] text-gray-400 mt-0.5">CPI 抗震波动率</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">跨界商贸日均周转吞吐量</div>
          <div class="text-xl sm:text-2xl font-black text-cyan-400 font-mono mt-1">
            {{ dailyTradeThroughputGil.toLocaleString() }} G
          </div>
          <div class="text-[10px] text-gray-400 mt-0.5">城邦集市总流速</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">市场资本流动性健康度</div>
          <div class="text-xl sm:text-2xl font-black text-emerald-400 font-mono mt-1">
            {{ marketLiquidityHealthPct }}%
          </div>
          <div class="text-[10px] text-gray-400 mt-0.5">平准基金充沛度</div>
        </div>

        <div class="p-4 rounded-xl bg-slate-900/90 border border-slate-800 text-center">
          <div class="text-[11px] text-gray-400">商业帝国金牌认证评级</div>
          <div class="eco-full-name text-sm sm:text-base font-black text-purple-400 font-mono mt-1 truncate">
            {{ equilibriumTierBadge }}
          </div>
          <div class="text-[10px] text-gray-400 mt-0.5">太古宏观金融规范</div>
        </div>
      </div>

      <!-- 沙盘推演日志与进度 -->
      <div v-if="isEquilibriumSimulating || equilibriumLogs.length > 0" class="p-5 rounded-xl bg-slate-950/80 border border-slate-800 space-y-3">
        <div class="flex items-center justify-between text-xs">
          <span class="text-gray-300 font-bold flex items-center gap-2">
            <span>🔄</span> 全域经济与物价平抑沙盘进程: {{ equilibriumSimStep }}
          </span>
          <span class="text-amber-400 font-mono font-bold">{{ equilibriumSimProgress }}%</span>
        </div>
        <n-progress
          type="line"
          :percentage="equilibriumSimProgress"
          :indicator-placement="'inside'"
          processing
          status="warning"
        />
        <div tabindex="0" role="region" aria-label="全域经济平抑推演日志" class="max-h-36 overflow-y-auto space-y-1 font-mono text-[11px] text-gray-400 pt-2 border-t border-slate-900">
          <div v-for="(log, idx) in equilibriumLogs" :key="idx" class="flex items-start gap-2">
            <span class="text-amber-500">›</span>
            <span :class="idx === equilibriumLogs.length - 1 ? 'text-amber-300 font-bold' : 'text-gray-400'">{{ log }}</span>
          </div>
        </div>
      </div>

      <!-- Godot 4.6 LTS 源码展台 (3 Tabs) -->
      <div class="p-5 rounded-xl bg-slate-950/90 border border-slate-800 space-y-4">
        <div class="sub-src-head flex flex-col sm:flex-row sm:items-center justify-between gap-3 border-b border-slate-800 pb-3">
          <div class="sub-src-title flex items-center gap-2">
            <span class="px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 text-xs font-mono font-bold">GODOT 4.6 LTS</span>
            <h3 class="text-sm font-bold text-white">太古宏观金融风控与物价均衡引擎源码展台</h3>
          </div>
          <div class="flex items-center gap-2">
            <div role="group" aria-label="全域经济平抑源码" class="flex flex-wrap bg-slate-900 rounded-lg p-0.5 border border-slate-800 audit-tab-bar">
              <button
                type="button"
                :aria-pressed="activeEquilibriumScriptTab === 'market'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeEquilibriumScriptTab === 'market' ? 'bg-amber-500/20 text-amber-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEquilibriumScriptTab = 'market'"
              >
                物价均衡引擎
              </button>
              <button
                type="button"
                :aria-pressed="activeEquilibriumScriptTab === 'logistics'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeEquilibriumScriptTab === 'logistics' ? 'bg-amber-500/20 text-amber-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEquilibriumScriptTab = 'logistics'"
              >
                商会物流清算
              </button>
              <button
                type="button"
                :aria-pressed="activeEquilibriumScriptTab === 'circuit_breaker'"
                class="px-2.5 py-1 rounded text-xs transition-colors"
                :class="activeEquilibriumScriptTab === 'circuit_breaker' ? 'bg-amber-500/20 text-amber-300 font-bold' : 'text-gray-400 hover:text-white'"
                @click="activeEquilibriumScriptTab = 'circuit_breaker'"
              >
                极端熔断控制器
              </button>
            </div>
            <n-button size="small" round secondary type="warning" @click="copyEquilibriumScript">
              <template #icon><span>📋</span></template>
              {{ copiedActions.equilibrium ? '✓ 已复制代码' : '复制代码' }}
            </n-button>
          </div>
        </div>
        <pre tabindex="0" role="region" aria-label="全域经济平抑 Godot 源码" class="bg-slate-950 p-4 rounded-xl border border-slate-800 text-xs font-mono text-amber-300 overflow-x-auto leading-relaxed max-h-[460px]">{{ currentEquilibriumScriptCode }}</pre>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { vControlId } from '@/vble/utils/controlId'
import { vControlLabel } from '@/vble/utils/controlLabel'
import '@/vble/styles/core-interactions.css'

const leg16Cases = [
  { label: '全部 bool', sample: '{ "pyramid": false, "tail_pink": true, "2111": false }', ok: true, verdict: '✅ 通过：集合完整、键精确匹配、每值都为 bool' },
  { label: '值为 1', sample: '{ "pyramid": 1 }', ok: false, verdict: '❌ 整份拒绝：1 不是 bool，在钱包、SQL、Story 写入前整份拒' },
  { label: '值为 "true"', sample: '{ "tail_pink": "true" }', ok: false, verdict: '❌ 整份拒绝："true" 不是 bool，不按 truthiness 读取' },
  { label: '值为 null', sample: '{ "2111": null }', ok: false, verdict: '❌ 整份拒绝：null 不是 bool' },
  { label: '值为数组', sample: '{ "tail_blue": [] }', ok: false, verdict: '❌ 整份拒绝：数组不是 bool' },
  { label: '未知身份', sample: '{ "unknown_tablet": false }', ok: false, verdict: '❌ 整份拒绝：未知身份，键不精确匹配' },
  { label: '瞬时字段 owner', sample: '{ "owner": false }', ok: false, verdict: '❌ 整份拒绝：不接受瞬时票 / owner / 锁 / actor 字段' },
  { label: '整个组件缺失（旧档）', sample: '（无 legendary_acquisition_progress）', ok: true, verdict: '✅ 旧档：整个组件缺失，补完整 false 默认表；无奖励无消耗' },
]
const leg16Case = ref('全部 bool')
const tail16Colors = [
  { color: '粉', key: 'legend_tail_v1_pink', reward: '2113 Axel' },
  { color: '灰', key: 'legend_tail_v1_grey', reward: '2114 Valhalla' },
  { color: '红', key: 'legend_tail_v1_red', reward: '2115 Blood Lance' },
  { color: '金', key: 'legend_tail_v1_gold', reward: '2116 Ultima Blade' },
  { color: '蓝', key: 'legend_tail_v1_blue', reward: '2117 Mermaid' },
  { color: '黄', key: 'legend_tail_v1_yellow', reward: '2118 Rocket Punch' },
  { color: '绿', key: 'legend_tail_v1_green', reward: '2119 Tail Auto Crossbow' },
]
const tail16Claimed = ref<Record<string, boolean>>({})
const tail16Msg = ref<Record<string, string>>({})
const tail16Count = computed(() => tail16Colors.filter(c => tail16Claimed.value[c.key]).length)
function tail16Exchange(key: string) {
  const c = tail16Colors.find(x => x.key === key)
  if (!c) return
  if (tail16Claimed.value[key]) {
    tail16Msg.value = { ...tail16Msg.value, [key]: '当前周目已换过：各换 1 次，不再兑换' }
    return
  }
  tail16Claimed.value = { ...tail16Claimed.value, [key]: true }
  tail16Msg.value = { ...tail16Msg.value, [key]: '1 尾 → 1 件：获得 ' + c.reward }
}
function tail16NewCycle() { tail16Claimed.value = {}; tail16Msg.value = {} }
const leg16Current = computed(() => leg16Cases.find(c => c.label === leg16Case.value) ?? leg16Cases[0])
import { ref, computed, reactive, watch, nextTick, onBeforeUnmount, onUnmounted } from 'vue'
import { useMessage } from 'naive-ui'
import { useGameStore } from '../stores/gameStore'
import { mixRecipes, type MixRecipe } from '../config/mixRecipes'

const message = useMessage()

// 统一管理页面定时器：重置、切换页签及卸载时停止，避免回调继续修改状态。
const pageTimers = new Map<string, Set<() => void>>()
let pageDisposed = false

const trackTimer = (group: string, cancel: () => void) => {
  if (!pageTimers.has(group)) pageTimers.set(group, new Set())
  pageTimers.get(group)!.add(cancel)
  return () => {
    const timers = pageTimers.get(group)
    timers?.delete(cancel)
    if (timers && timers.size === 0) pageTimers.delete(group)
  }
}

const cancelPageTimers = (group: string) => {
  const timers = pageTimers.get(group)
  if (!timers) return
  pageTimers.delete(group)
  timers.forEach(cancel => cancel())
}

const pageTimeout = (group: string, callback: () => void, delay: number) => {
  if (pageDisposed) return
  let untrack: () => void
  const cancel = () => {
    clearTimeout(id)
    untrack()
  }
  const id = setTimeout(() => {
    untrack()
    callback()
  }, delay)
  untrack = trackTimer(group, cancel)
}

const pageInterval = (group: string, callback: (stop: () => void) => void, delay: number) => {
  if (pageDisposed) return
  const stop = () => {
    clearInterval(id)
    untrack()
  }
  const id = setInterval(() => callback(stop), delay)
  const untrack = trackTimer(group, stop)
}

const copiedActions = reactive<Record<string, boolean>>({})

const markCopyFeedback = (key: string, visible: boolean) => {
  cancelPageTimers('copy-' + key)
  copiedActions[key] = visible
  if (visible && !pageDisposed) pageTimeout('copy-' + key, () => { copiedActions[key] = false }, 3000)
}

const copyWithFeedback = async (key: string, content: string, success: string, stillCurrent: () => boolean = () => true) => {
  try {
    await navigator.clipboard.writeText(content)
    if (pageDisposed) return
    message.success(success)
    if (stillCurrent()) markCopyFeedback(key, true)
  } catch {
    if (pageDisposed) return
    markCopyFeedback(key, false)
    message.error('复制失败，请手动选取复制')
  }
}

const clearAllPageTimers = () => {
  pageDisposed = true
  for (const group of [...pageTimers.keys()]) cancelPageTimers(group)
}
onBeforeUnmount(clearAllPageTimers)
const gameStore = useGameStore()

const selectedItemA = ref('巨人之血')
const selectedItemB = ref('圣水')
const mixProficiency = ref(4)
const hasPharmacology = ref(true)
const isTargetUndead = ref(false)

const tailWeaponsList = computed(() => gameStore.db.tail_weapons || [])
const mixRecipesList = computed(() => mixRecipes)

const itemOptionsA = [
  { label: '巨人之血 (Giant Blood)', value: '巨人之血' },
  { label: '圣水 (Holy Water)', value: '圣水' },
  { label: '恢复药 (Potion)', value: '恢复药' },
  { label: '万灵药 (Elixir)', value: '万灵药' },
  { label: '龙之牙 (Dragon Fang)', value: '龙之牙' },
  { label: '毒眼泪 (Poison Tear)', value: '毒眼泪' },
  { label: '以太 (Ether)', value: '以太' }
]

const itemOptionsB = [
  { label: '圣水 (Holy Water)', value: '圣水' },
  { label: '以太 (Ether)', value: '以太' },
  { label: '烈火之卷 (Fire Scroll)', value: '烈火之卷' },
  { label: '黑暗之粉 (Dark Powder)', value: '黑暗之粉' },
  { label: '凤凰尾羽 (Phoenix Down)', value: '凤凰尾羽' },
  { label: '恢复药 (Potion)', value: '恢复药' }
]

const scrollToStudio = () => {
  const el = document.getElementById('alchemy-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

const resetStudioParams = () => {
  selectedItemA.value = '巨人之血'
  selectedItemB.value = '圣水'
  mixProficiency.value = 4
  hasPharmacology.value = true
  isTargetUndead.value = false
  message.info('药剂调合参数已恢复默认')
}

const recipeQuery = ref('')
const recipeSearchRef = ref<HTMLInputElement | null>(null)
const filteredMixRecipes = computed(() => {
  const terms = recipeQuery.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
  return mixRecipesList.value.filter(r => {
    const text = [r.name, r.itemA, r.itemB, r.effect, r.tier].join(' ').toLowerCase()
    return terms.every(term => text.includes(term))
  })
})
const resetRecipeSearch = async () => {
  recipeQuery.value = ''
  await nextTick()
  if (!pageDisposed) recipeSearchRef.value?.focus({ preventScroll: true })
}

const applyRecipePreset = (r: MixRecipe) => {
  selectedItemA.value = r.itemA
  selectedItemB.value = r.itemB
  scrollToStudio()
  message.success(`已装填调合配方：${r.name}`)
}

const triggerOneClickMix = () => {
  message.success(`⚗️ 调合成功！生成【${mixResult.value.productName}】，${mixResult.value.effectSummary}`)
}

// 核心调合判定与演算
const mixResult = computed(() => {
  const a = selectedItemA.value
  const b = selectedItemB.value

  let productName = '劣质调合试剂 (Failed Brew)'
  let tier = 'T1'
  let tierTagType: 'default' | 'info' | 'warning' | 'error' | 'success' = 'default'
  let effectSummary = '造成微量混乱与 50 点杂质伤害'
  let costGil = 100
  let tacticalScore = 'C 级战术备用'
  let mechanismTitle = '基础素材混合'
  let mechanismDesc = '两两素材未触发高阶质变反应，仅产生微量化学冲击。'

  // 巨人之药
  if ((a === '巨人之血' && b === '圣水') || (a === '圣水' && b === '巨人之血')) {
    productName = '巨人之药 (Giant Drink)'
    tier = 'T3'
    tierTagType = 'warning'
    costGil = 1200
    tacticalScore = 'SSS 级生存核心'
    mechanismTitle = '生命限界翻倍突破'
    effectSummary = hasPharmacology.value ? '目标当前与最大生命值突破至 200%（生命翻倍）！' : '目标最大生命值提升至 150%'
    mechanismDesc = '药剂师神技之一！无视角色原本 9999 HP 上限，在首领灭团大招前施加可使全员轻松承受必杀轰炸。'
  }
  // 诸神护佑
  else if ((a === '万灵药' && b === '凤凰尾羽') || (a === '凤凰尾羽' && b === '万灵药')) {
    productName = '诸神护佑药剂 (Panacea Shield)'
    tier = 'T4'
    tierTagType = 'error'
    costGil = 5500
    tacticalScore = 'EX 级逆转决战'
    mechanismTitle = '起死回生 + 绝对无敌结界'
    effectSummary = '全员阵亡复活并恢复 50% HP，附带 3 回合免疫一切物理与魔法伤害的无敌护盾！'
    mechanismDesc = '终极防灭团药剂！在绝境中瞬间将败局逆转为全员无敌状态，攻坚终极首领必备。'
  }
  // 圣水炸弹
  else if ((a === '圣水' && b === '以太') || (a === '以太' && b === '圣水')) {
    productName = '圣水炸弹 (Holy Water Bomb)'
    tier = 'T2'
    tierTagType = 'info'
    costGil = 1800
    tacticalScore = 'S 级不死系克星'
    mechanismTitle = '9999 圣神贯穿破邪'
    effectSummary = isTargetUndead.value ? '对不死系首领造成 9999 真实圣神贯穿伤害！' : '对常规魔物造成 2200 点神圣冲击'
    mechanismDesc = '若目标是不死系，直接触发圣神爆裂规则造成满额 9999 伤害，秒杀各类幽灵与僵尸恶龙。'
  }
  // 龙之吐息
  else if ((a === '龙之牙' && b === '烈火之卷') || (a === '烈火之卷' && b === '龙之牙')) {
    productName = '龙之吐息 (Dragon Breath)'
    tier = 'T2'
    tierTagType = 'info'
    costGil = 2400
    tacticalScore = 'A 级强力清场'
    mechanismTitle = '50% 真实生命比例扣减'
    effectSummary = '全体烈焰风暴，强制扣除敌方当前 50% 真实生命值！'
    mechanismDesc = '百分比削血利器，在面对高血量精英怪群时可直接将敌方血线腰斩。'
  }
  // 生命灵药
  else if ((a === '恢复药' && b === '以太') || (a === '以太' && b === '恢复药')) {
    productName = '生命灵药 (Elixir Mix)'
    tier = 'T1'
    tierTagType = 'success'
    costGil = 1600
    tacticalScore = 'S 级经济双满补给'
    mechanismTitle = '双重生命与法力充盈'
    effectSummary = '单体目标 HP 与 MP 全额瞬间回复 100%！'
    mechanismDesc = '仅用普通恢复药和以太即可配出价值万金的圣灵药效果，性价比极高。'
  }
  // 暗影死神毒雾
  else if ((a === '毒眼泪' && b === '黑暗之粉') || (a === '黑暗之粉' && b === '毒眼泪')) {
    productName = '暗影死神毒雾 (Dark Shadow Haze)'
    tier = 'T2'
    tierTagType = 'warning'
    costGil = 800
    tacticalScore = 'A 级异常控场'
    mechanismTitle = '三重诅咒施加'
    effectSummary = '敌全体施加致盲、猛毒、沉默三重不可驱散诅咒！'
    mechanismDesc = '瞬间废掉敌方物理命中与法术咏唱，制造极佳的破防输出窗口。'
  }

  return {
    productName,
    tier,
    tierTagType,
    effectSummary,
    costGil,
    tacticalScore,
    mechanismTitle,
    mechanismDesc
  }
})

// 商业城邦行情
const marketIndexList: Array<{ city: string; index: string; status: string; tagType: 'default' | 'info' | 'warning' | 'error' | 'success'; specialty: string; desc: string }> = [
  { city: '泰空王都', index: '1.0x (基准)', status: '平稳', tagType: 'success', specialty: '皇家宽剑、骑士盾', desc: '王国政治中心，物资储备充足，价格公平透明。' },
  { city: '图尔港口', index: '0.9x (特惠)', status: '繁荣', tagType: 'info', specialty: '海鲜肉干、生锈短剑', desc: '运河贸易枢纽，海员与渔民往来频繁，基础补给实惠。' },
  { city: '卡尔纳克', index: '1.2x (军工)', status: '高涨', tagType: 'warning', specialty: '秘银系列、火系法杖', desc: '水晶动力工业城，军备需求大，火之水晶过载后物价上扬。' },
  { city: '穆尔村', index: '1.1x (偏远)', status: '封闭', tagType: 'default', specialty: '长老药草、纯木弓', desc: '大森林深处孤立村落，外来商贩稀少，药草自给自足。' },
  { city: '蜃楼小镇', index: '2.5x (黑市)', status: '暴利', tagType: 'error', specialty: '万灵药、飞空艇零件', desc: '穿梭于次元裂隙的时空黑市，售卖全境绝版禁忌军火与配方。' }
]

// ================= 专区 2: 极罕尾巴隐士洞窟兑换与太古觉醒推演沙盘 =================
interface TailAwakenTier {
  tier: number
  tierName: string
  reqTails: number
  statsBonus: string
  skillName: string
  skillDesc: string
  powerRating: number
}

interface TailDefinition {
  id: string
  tailName: string
  shortName: string
  colorBadge: string
  tagType: 'success' | 'warning' | 'info' | 'error' | 'default'
  icon: string
  relicName: string
  relicType: string
  job: string
  sourceMonster: string
  dropRateText: string
  dropRateVal: number
  inventoryCount: number
  tiers: TailAwakenTier[]
}

const tailDefinitions = ref<TailDefinition[]>([
  {
    id: 'tail_pink',
    tailName: '粉色尾巴 (Pink Tail)',
    shortName: '粉色尾巴',
    colorBadge: '极罕 1/64',
    tagType: 'error',
    icon: '🌸',
    relicName: '阿克塞尔匕首 (Axel Dagger)',
    relicType: '单手匕首',
    job: '盗贼 / 忍者 / 舞者 / 自由人 / 模仿师',
    sourceMonster: '月面地下溪谷 · 布丁公主 (Princess Flan)',
    dropRateText: '1/64 (1.56%)',
    dropRateVal: 1 / 64,
    inventoryCount: 3,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +90, ATB充能速率 ×1.25',
        skillName: '【时间律动】',
        skillDesc: '本人当前合法主手充能效率提升 25%，与加速 (Haste) 叠乘达到 1.875 倍极致流速。禁止副手。',
        powerRating: 3200
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +128, 暴击率 +20%, 敏捷 +10',
        skillName: '【光速破甲斩】',
        skillDesc: '普通攻击 30% 几率追加双重破甲斩，无视敌方 50% 物理防御，并施加 3 回合流速滞缓。',
        powerRating: 4600
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +165, 全异常免疫, 连击暴击系数 2.5x',
        skillName: '【时空极意】',
        skillDesc: '常驻急速状态，乱打与二刀流出招间隔缩短 40%，且每次暴击恢复自身 5% 最大生命值。',
        powerRating: 6200
      }
    ]
  },
  {
    id: 'tail_red',
    tailName: '红色尾巴 (Red Tail)',
    shortName: '红色尾巴',
    colorBadge: '稀有 1/20',
    tagType: 'error',
    icon: '🔴',
    relicName: '嗜血长枪 (Blood Lance)',
    relicType: '风属性长枪',
    job: '龙骑士 / 骑士 / 维京人 / 自由人 / 模仿师',
    sourceMonster: '月面暗黑深渊 · 炽焰赤红古龙 (Red Dragon)',
    dropRateText: '1/20 (5.00%)',
    dropRateVal: 1 / 20,
    inventoryCount: 2,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +101, 风属性附魔',
        skillName: '【鲜血吮吸】',
        skillDesc: '普通主武器命中或跳跃落地命中，按目标实际扣除 HP 的 100% 真实回复自身生命！禁止副手。',
        powerRating: 3350
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +138, 火/风双属性, 力量 +8',
        skillName: '【真红咆哮】',
        skillDesc: '对龙系与恶魔系魔物全增伤 40%，跳跃落地产生全屏烈焰风暴，附加 15% 灼烧真伤。',
        powerRating: 4750
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +175, 突破9999界限, 体力 +15',
        skillName: '【龙王真血结界】',
        skillDesc: '吸血溢出部分自动转化为全员生命护盾（最高可达最大生命 100%），龙骑士跳跃必爆！',
        powerRating: 6350
      }
    ]
  },
  {
    id: 'tail_gold',
    tailName: '金色尾巴 (Gold Tail)',
    shortName: '金色尾巴',
    colorBadge: '珍贵 1/25',
    tagType: 'warning',
    icon: '🟡',
    relicName: '究极之刃 (Ultima Blade)',
    relicType: '单手圣剑',
    job: '战士 / 骑士 / 魔法剑士 / 符文骑士 / 自由人 / 模仿师',
    sourceMonster: '封印次元 · 金色贝希摩斯 (Gold Behemoth)',
    dropRateText: '1/25 (4.00%)',
    dropRateVal: 1 / 25,
    inventoryCount: 1,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +120, 物防 +3, 精神 +3, 圣属性',
        skillName: '【光芒万丈】',
        skillDesc: '满血时触发神圣大增伤，攻击力攀升至极值；伴随圣光破邪撕裂。禁止副手。',
        powerRating: 3500
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +155, 物理防御 +8, 圣光贯穿',
        skillName: '【圣堂裁决】',
        skillDesc: '攻击附带 25% 圣光神圣核爆追加判定，必定击溃不死系与暗属性魔物绝对防线。',
        powerRating: 4900
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +192, 力量+15, 精神+15, 全耐性+50%',
        skillName: '【至高无上】',
        skillDesc: '全元素耐性+50%，物理与魔法攻击绝不落空，魔法剑乱打伤害额外叠乘 1.35 倍！',
        powerRating: 6600
      }
    ]
  },
  {
    id: 'tail_blue',
    tailName: '蓝色尾巴 (Blue Tail)',
    shortName: '蓝色尾巴',
    colorBadge: '稀有 1/20',
    tagType: 'info',
    icon: '🔵',
    relicName: '人鱼竖琴 (Mermaid Harp)',
    relicType: '穿透音波竖琴',
    job: '吟游诗人 / 游荡乐师 / 自由人 / 模仿师',
    sourceMonster: '海底金字塔 · 深海蓝雷龙 (Blue Dragon)',
    dropRateText: '1/20 (5.00%)',
    dropRateVal: 1 / 20,
    inventoryCount: 4,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +68, 魔法攻击 +3, 精神 +3',
        skillName: '【魅惑潮音】',
        skillDesc: '对敌方全员造成无衰减音波穿透伤害，并附带 30% 概率全体混乱控场。禁止副手。',
        powerRating: 3100
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +98, 魔法攻击 +15, 精神 +10',
        skillName: '【塞壬哀歌】',
        skillDesc: '音波穿透攻击使敌全体全元素抗性降低 30%，持续 4 回合，大幅强化我方黑魔法输出。',
        powerRating: 4400
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +130, 唱咏速度 ×1.5, 全员愈合',
        skillName: '【海神狂想曲】',
        skillDesc: '回合开始时全队自动获得每秒 10% 真实回血与魔攻大增益，并免疫全异常状态！',
        powerRating: 6050
      }
    ]
  },
  {
    id: 'tail_yellow',
    tailName: '黄色尾巴 (Yellow Tail)',
    shortName: '黄色尾巴',
    colorBadge: '稀有 1/20',
    tagType: 'warning',
    icon: '🟡',
    relicName: '火箭拳 (Rocket Punch)',
    relicType: '穿甲机械拳爪',
    job: '武僧 / 机械师 / 自由人 / 模仿师',
    sourceMonster: '沙漠深渊 · 黄岩装甲巨人 (Yellow Giant)',
    dropRateText: '1/20 (5.00%)',
    dropRateVal: 1 / 20,
    inventoryCount: 2,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +105, 暴击率 +30%',
        skillName: '【火箭飞冲】',
        skillDesc: '高暴击、高穿甲，无视目标 30% 基础物理护甲，造成重击击退效果。禁止副手。',
        powerRating: 3300
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +142, 暴击率 +45%, 力量 +12',
        skillName: '【高爆破甲聚能】',
        skillDesc: '暴击伤害由 1.5 倍跃升至 2.2 倍，攻击命中附带 35% 几率击晕目标 1 回合。',
        powerRating: 4700
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +180, 力量+25, 机械克星',
        skillName: '【超重核推进爆破】',
        skillDesc: '对机械系魔物（如欧米茄）必定暴击且造成 300% 绝对毁灭真实杀伤，破甲率达 100%！',
        powerRating: 6400
      }
    ]
  },
  {
    id: 'tail_green',
    tailName: '绿色尾巴 (Green Tail)',
    shortName: '绿色尾巴',
    colorBadge: '稀有 1/20',
    tagType: 'success',
    icon: '🟢',
    relicName: '彩尾自动弩 (Tail Auto Crossbow)',
    relicType: '双手机械连弩',
    job: '机械师 / 游侠猎人 / 自由人 / 模仿师',
    sourceMonster: '月之地下 · 翠绿毒刺飞龙 (Green Wyvern)',
    dropRateText: '1/20 (5.00%)',
    dropRateVal: 1 / 20,
    inventoryCount: 1,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +95, 双手持握, 全体贯穿',
        skillName: '【弹雨扫射】',
        skillDesc: '对敌方全体发射机械贯穿弩矢，无视前后排站位距离衰减，双手持握无法佩戴盾牌。',
        powerRating: 3250
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +132, 敏捷 +12, 暴击率 +25%',
        skillName: '【剧毒穿甲矢群】',
        skillDesc: '全体扫射附加 50% 致命神经毒素与减速，对飞行魔物额外追加 40% 贯穿真实杀伤。',
        powerRating: 4650
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +170, 敏捷+20, 射速乘二',
        skillName: '【无限机铳连发】',
        skillDesc: '射击频次翻倍，每一发弩矢独立判定暴击与吸血，对首领造成高频连环硬直破防！',
        powerRating: 6300
      }
    ]
  },
  {
    id: 'tail_gray',
    tailName: '灰色尾巴 (Gray Tail)',
    shortName: '灰色尾巴',
    colorBadge: '珍贵 1/25',
    tagType: 'default',
    icon: '⚪',
    relicName: '瓦尔哈拉圣剑 (Valhalla)',
    relicType: '骑士圣剑',
    job: '战士 / 骑士 / 圣骑士 / 自由人 / 模仿师',
    sourceMonster: '次元裂隙 · 暗影骨龙 (Shadow Shadow Dragon)',
    dropRateText: '1/25 (4.00%)',
    dropRateVal: 1 / 25,
    inventoryCount: 2,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '攻击力 +115, 物理防御 +5',
        skillName: '【双极护壁】',
        skillDesc: '圣属性与暗属性承伤各减免 50%，与既有抗性乘法叠加。禁止副手。',
        powerRating: 3400
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '攻击力 +148, 双防 +18, 生命 +1000',
        skillName: '【英灵王绝对结界】',
        skillDesc: '自身或队友生命低于 25% 时，自动触发 1 回合坚韧免死护盾并回复 30% 最大生命。',
        powerRating: 4850
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '攻击力 +186, 体力+25, 物魔双防+35',
        skillName: '【瓦尔哈拉守护】',
        skillDesc: '队伍队友受到的所有致命单体或全体轰杀，全部由持剑者无伤免疫格挡吸收！',
        powerRating: 6500
      }
    ]
  },
  {
    id: 'tail_black',
    tailName: '黑色尾巴 (Black Tail)',
    shortName: '黑色尾巴',
    colorBadge: '罕见 1/30',
    tagType: 'error',
    icon: '⚫',
    relicName: '黑之魔导圣袍 (Black Robe of Origin)',
    relicType: '魔导圣袍',
    job: '黑魔道士 / 时魔道士 / 召幻士 / 自由人 / 模仿师',
    sourceMonster: '虚空核心 · 暗黑魔道魔像 (Void Golem)',
    dropRateText: '1/30 (3.33%)',
    dropRateVal: 1 / 30,
    inventoryCount: 1,
    tiers: [
      {
        tier: 1,
        tierName: '始祖契约',
        reqTails: 1,
        statsBonus: '魔法攻击 +45, 精神 +10, 智力 +10',
        skillName: '【虚空共振】',
        skillDesc: '全黑魔法与禁忌秘术伤害提高 30%，施法消耗 MP 降低 20%。禁止副手佩戴非魔法圣器。',
        powerRating: 3300
      },
      {
        tier: 2,
        tierName: '灵魂共鸣',
        reqTails: 2,
        statsBonus: '魔法攻击 +78, 智力 +20, 咏唱加速 30%',
        skillName: '【核爆聚能裂变】',
        skillDesc: '核爆术 (Flare) 与陨石术 (Meteor) 消耗 MP 减半，且无视目标 40% 魔法抗性。',
        powerRating: 4800
      },
      {
        tier: 3,
        tierName: '太古超越 MAX',
        reqTails: 3,
        statsBonus: '魔法攻击 +118, 智力+35, 禁忌全通',
        skillName: '【太古深渊极意】',
        skillDesc: '黑魔法必定命中且可无视魔法反射 (Reflect) 强行贯穿，连续魔伤害额外叠乘 1.4 倍！',
        powerRating: 6450
      }
    ]
  }
])

const selectedTailId = ref('tail_pink')
const selectedAwakenTier = ref(1)
const claimedTailsRelics = ref<Record<string, number>>({
  tail_pink: 1
})
const lootRollNotice = ref('')
const lootRollSuccess = ref(false)
const activeCodeTab = ref<'alchemy' | 'tail' | 'auction' | 'finance' | 'futures' | 'amm'>('alchemy')

const currentTailDef = computed(() => {
  return tailDefinitions.value.find(t => t.id === selectedTailId.value) || tailDefinitions.value[0]
})

const currentTierData = computed(() => {
  return currentTailDef.value.tiers.find(t => t.tier === selectedAwakenTier.value) || currentTailDef.value.tiers[0]
})

const adjustTailCount = (id: string, delta: number) => {
  const tail = tailDefinitions.value.find(t => t.id === id)
  if (tail) {
    tail.inventoryCount = Math.max(0, tail.inventoryCount + delta)
    message.info(`${tail.shortName} 数量调整为: ${tail.inventoryCount}`)
  }
}

const fillAllTails = () => {
  tailDefinitions.value.forEach(t => {
    t.inventoryCount = 5
  })
  message.success(`📦 已将全套 ${tailDefinitions.value.length} 种极罕尾巴背包素材补充至 5 枚！`)
}

const clearAllTails = () => {
  tailDefinitions.value.forEach(t => {
    t.inventoryCount = 0
  })
  message.warning('已清空背包中所有尾巴素材')
}

const rollDropSimulation = (id: string) => {
  const tail = tailDefinitions.value.find(t => t.id === id)
  if (!tail) return
  const roll = Math.random()
  const won = roll <= tail.dropRateVal
  lootRollSuccess.value = won
  if (won) {
    tail.inventoryCount += 1
    lootRollNotice.value = `✨ 欧皇降临！击败【${tail.sourceMonster}】成功掉落【${tail.tailName}】(Roll: ${(roll * 100).toFixed(2)}%)！`
    message.success(`🎉 极罕掉落！获得【${tail.tailName}】！`)
  } else {
    lootRollNotice.value = `💨 未掉落 (Roll: ${(roll * 100).toFixed(2)}% > 阈值 ${(tail.dropRateVal * 100).toFixed(2)}%)，再接再厉！`
    message.info(`击杀【${tail.sourceMonster}】，未发现稀有尾巴`)
  }
}

const batchRollDrop = (id: string, count: number) => {
  const tail = tailDefinitions.value.find(t => t.id === id)
  if (!tail) return
  let dropped = 0
  for (let i = 0; i < count; i++) {
    if (Math.random() <= tail.dropRateVal) {
      dropped++
    }
  }
  if (dropped > 0) {
    tail.inventoryCount += dropped
    lootRollSuccess.value = true
    lootRollNotice.value = `🎉 10连战大丰收！击败魔物成功掉落 ${dropped} 枚【${tail.tailName}】！`
    message.success(`10 连战斩获 ${dropped} 枚稀有尾巴！`)
  } else {
    lootRollSuccess.value = false
    lootRollNotice.value = `💨 10 连战魔物群溃散，未触发极罕掉落 (${tail.dropRateText})`
    message.info(`10 连战未掉落，请继续攻坚`)
  }
}

const executeTailAwakening = () => {
  const tail = currentTailDef.value
  const tier = currentTierData.value
  if (tail.inventoryCount < tier.reqTails) {
    message.error(`【${tail.tailName}】库存不足，需 ${tier.reqTails} 枚，当前仅有 ${tail.inventoryCount} 枚！`)
    return
  }
  tail.inventoryCount -= tier.reqTails
  claimedTailsRelics.value[tail.id] = tier.tier
  message.success(`🦊 隐士契约达成！【${tail.relicName}】成功觉醒至 Tier ${tier.tier} (${tier.tierName})！`)
}

const exportTailReceipt = async () => {
  const lines: string[] = [
    '========================================================================',
    '       《光之战士：时空裂隙》隐士洞窟太古尾巴契约兑换与觉醒凭证 (VBLE Cert)',
    '========================================================================',
    '签发引擎: Godot 4.6 LTS / tail_exchange_system.gd',
    `安全哈希: SHA256-VBLE-TAIL-${Date.now().toString(16).toUpperCase()}`,
    `签发时间: ${new Date().toISOString()}`,
    '------------------------------------------------------------------------',
    '【玩家随身尾巴素材仓储结算】:'
  ]

  tailDefinitions.value.forEach(t => {
    lines.push(`  - ${t.tailName}: 结余 ${t.inventoryCount} 枚 (来源: ${t.sourceMonster}, 掉率: ${t.dropRateText})`)
  })

  lines.push('------------------------------------------------------------------------')
  lines.push('【已唤醒太古神兵契约大典】:')
  tailDefinitions.value.forEach(t => {
    const tierNum = claimedTailsRelics.value[t.id]
    if (tierNum) {
      const tierInfo = t.tiers.find(item => item.tier === tierNum) || t.tiers[0]
      lines.push(`  ★ [Tier ${tierNum} ${tierInfo.tierName}] ${t.relicName} (${t.relicType})`)
      lines.push(`    - 适配职业: ${t.job}`)
      lines.push(`    - 最终面板: ${tierInfo.statsBonus}`)
      lines.push(`    - 专属神技: ${tierInfo.skillName} ${tierInfo.skillDesc}`)
      lines.push(`    - 战力指数: ${tierInfo.powerRating}`)
    }
  })

  lines.push('========================================================================')
  lines.push('太古隐士箴言: 契约既成，灵魂共鸣。持此神兵，诸魔退散！')

  const report = lines.join('\n')

  const blob = new Blob([report], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `hermit_tail_contract_v2.2.245_${Date.now()}.txt`
  a.click()
  URL.revokeObjectURL(url)
  try {
    await navigator.clipboard.writeText(report)
    if (!pageDisposed) message.success('已复制《隐士洞窟太古尾巴契约兑换凭证》至剪贴板！')
  } catch {
    if (!pageDisposed) message.warning('凭证文件已导出，但复制到剪贴板失败')
  }
}

// Godot 核心代码
const godotCodeText = `## alchemist_mix_system.gd
## 《光之战士：时空裂隙》药剂师调合质变算法与经济结算引擎
extends Node
class_name AlchemistMixSystem

signal mix_crafted(item_a: String, item_b: String, result_product: String, effect: Dictionary)

const RECIPE_TABLE = {
	"巨人之血+圣水": { "name": "巨人之药", "effect": "MAX_HP_DOUBLED_200" },
	"万灵药+凤凰尾羽": { "name": "诸神护佑药剂", "effect": "REVIVE_ALL_IMMUNE_3_TURNS" },
	"圣水+以太": { "name": "圣水炸弹", "effect": "HOLY_9999_UNDEAD_PIERCE" },
	"恢复药+以太": { "name": "生命灵药", "effect": "FULL_RESTORE_HP_MP" }
}

func craft_mix(item_a: String, item_b: String, has_pharmacology: bool) -> Dictionary:
	var key1 = item_a + "+" + item_b
	var key2 = item_b + "+" + item_a
	var recipe = RECIPE_TABLE.get(key1, RECIPE_TABLE.get(key2, null))
	
	if recipe == null:
		return { "success": false, "product": "劣质调合试剂", "tier": "T1" }
	
	var multiplier = 2.0 if has_pharmacology else 1.0
	emit_signal("mix_crafted", item_a, item_b, recipe.name, recipe)
	return { "success": true, "product": recipe.name, "effect": recipe.effect, "mult": multiplier }
`

const godotTailCodeText = [
  '## tail_exchange_system.gd',
  '## 《光之战士：时空裂隙》隐士洞窟极罕尾巴极罕掉落与太古神兵觉醒引擎',
  '## 官方引擎规范: VBLE Economy Matrix v2.2.245',
  'extends Node',
  'class_name TailExchangeSystem',
  '',
  'signal tail_exchanged(tail_id: String, tier: int, relic_name: String)',
  'signal drop_rolled(monster: String, won: bool, tail_name: String)',
  '',
  'const DROP_TABLE = {',
  '	"tail_pink": { "rate": 1.0 / 64.0, "monster": "Princess Flan", "relic": "Axel Dagger" },',
  '	"tail_red": { "rate": 1.0 / 20.0, "monster": "Red Dragon", "relic": "Blood Lance" },',
  '	"tail_gold": { "rate": 1.0 / 25.0, "monster": "Gold Behemoth", "relic": "Ultima Blade" },',
  '	"tail_blue": { "rate": 1.0 / 20.0, "monster": "Blue Dragon", "relic": "Mermaid Harp" },',
  '	"tail_yellow": { "rate": 1.0 / 20.0, "monster": "Yellow Giant", "relic": "Rocket Punch" },',
  '	"tail_green": { "rate": 1.0 / 20.0, "monster": "Green Wyvern", "relic": "Tail Auto Crossbow" },',
  '	"tail_gray": { "rate": 1.0 / 25.0, "monster": "Shadow Shadow Dragon", "relic": "Valhalla" },',
  '	"tail_black": { "rate": 1.0 / 30.0, "monster": "Void Golem", "relic": "Black Robe of Origin" }',
  '}',
  '',
  'var player_stash: Dictionary = {',
  '	"tail_pink": 3, "tail_red": 2, "tail_gold": 1, "tail_blue": 4,',
  '	"tail_yellow": 2, "tail_green": 1, "tail_gray": 2, "tail_black": 1',
  '}',
  '',
  'var awakened_relics: Dictionary = {',
  '	"tail_pink": 1',
  '}',
  '',
  'func roll_monster_drop(tail_id: String) -> bool:',
  '	if not DROP_TABLE.has(tail_id):',
  '		return false',
  '	var entry = DROP_TABLE[tail_id]',
  '	var rng_val = randf()',
  '	var won = rng_val <= entry.rate',
  '	if won:',
  '		player_stash[tail_id] = player_stash.get(tail_id, 0) + 1',
  '	emit_signal("drop_rolled", entry.monster, won, tail_id)',
  '	return won',
  '',
  'func awaken_relic(tail_id: String, target_tier: int) -> Dictionary:',
  '	var req_cost = target_tier',
  '	var current_tails = player_stash.get(tail_id, 0)',
  '	if current_tails < req_cost:',
  '		return { "success": false, "reason": "Insufficient tails in inventory" }',
  '	',
  '	player_stash[tail_id] -= req_cost',
  '	awakened_relics[tail_id] = target_tier',
  '	var relic_name = DROP_TABLE[tail_id].relic',
  '	emit_signal("tail_exchanged", tail_id, target_tier, relic_name)',
  '	return { "success": true, "tail_id": tail_id, "tier": target_tier, "relic": relic_name }'
].join('\n')

const copyGodotCode = async () => {
  const tab = activeCodeTab.value
  const filenameMap: Record<string, string> = {
    alchemy: 'alchemist_mix_system.gd',
    tail: 'tail_exchange_system.gd',
    auction: 'black_market_auction_engine.gd',
    finance: 'aether_macro_finance_engine.gd',
    futures: 'spacetime_futures_settlement.gd',
    amm: 'anti_inflation_liquidity_amm.gd'
  }
  const filename = filenameMap[activeCodeTab.value] || 'engine.gd'
  await copyWithFeedback('godot', currentGodotCodeText.value, '已复制 ' + filename + ' 核心实机代码！', () => tab === activeCodeTab.value)
}

// ================= 专区 4: 蜃楼黑市秘密拍卖行与金币投掷系统 =================
interface AuctionLot {
  id: string
  name: string
  icon: string
  rarity: string
  startPrice: number
  description: string
}

const auctionLots: AuctionLot[] = [
  { id: 'lot_onion_helm', name: '洋葱头盔 (Onion Helm)', icon: '🧅', rarity: 'EX 绝版神器', startPrice: 50000, description: '洋葱剑士传说防具，全六维属性各提升 +5 点，常驻免疫石化与即死。' },
  { id: 'lot_excalibur_scroll', name: '王者之剑 Excalibur 圣典', icon: '📜', rarity: 'SSR 神器图纸', startPrice: 80000, description: '太古神兵锻造图录，攻击力 110，附带神圣圣光属性。' },
  { id: 'lot_airship_blueprint', name: '星际飞空艇反引力龙骨图', icon: '🛸', rarity: 'UR 宇宙改型', startPrice: 120000, description: '希德太古亲笔手稿，改造后飞空艇可冲破卡门线飞向红月。' },
  { id: 'lot_adamantite', name: '精金黑铁原矿 (Adamantite)', icon: '💎', rarity: 'SSR 传奇矿石', startPrice: 40000, description: '打造至高防具与斩铁剑开刃必须的太古陨石核心精矿。' }
]

const playerGil = ref(250000)
const selectedAuctionId = ref('lot_onion_helm')
const currentBidPrice = ref(50000)
const isAuctionWon = ref(false)
const auctionNotice = ref('')

const currentLot = computed(() => {
  return auctionLots.find(l => l.id === selectedAuctionId.value) || auctionLots[0]
})

const isAuctionPending = ref(false)
let auctionTimer: ReturnType<typeof setTimeout> | null = null

const clearAuctionTimer = () => {
  if (auctionTimer !== null) clearTimeout(auctionTimer)
  auctionTimer = null
  isAuctionPending.value = false
}
onUnmounted(clearAuctionTimer)

const resetAuctionLot = () => {
  clearAuctionTimer()
  currentBidPrice.value = currentLot.value.startPrice
  isAuctionWon.value = false
  auctionNotice.value = ''
}

const resetAuctionAndFocus = () => {
  resetAuctionLot()
  void nextTick(() => document.getElementById('economy-auction-lot')?.focus({ preventScroll: true }))
}

const bidAuction = (delta: number) => {
  if (isAuctionWon.value || isAuctionPending.value) return
  if (playerGil.value < currentBidPrice.value + delta) {
    message.error('随身金币不足，无法继续加价！')
    return
  }

  currentBidPrice.value += delta
  auctionNotice.value = `🔨 您出价 ${currentBidPrice.value.toLocaleString()} Gil！拍卖官落槌中...`

  // 模拟 NPC 竞标或一锤定音
  isAuctionPending.value = true
  auctionTimer = setTimeout(() => {
    auctionTimer = null
    isAuctionPending.value = false
    if (Math.random() > 0.45) {
      const npcDelta = 1000
      currentBidPrice.value += npcDelta
      auctionNotice.value = `⚠️ 蜃楼贵族反超加价至 ${currentBidPrice.value.toLocaleString()} Gil！`
    } else {
      isAuctionWon.value = true
      playerGil.value -= currentBidPrice.value
      auctionNotice.value = `🎉 成交！恭喜光之战士以 ${currentBidPrice.value.toLocaleString()} Gil 拍得【${currentLot.value.name}】！`
      message.success(`成功竞得【${currentLot.value.name}】！已收入随身背包。`)
    }
  }, 1200)
}

// 金币投掷 (Zeninage) 计算
const samuraiLevel = ref(45)
const zeninageGil = ref(10000)
const targetCount = ref(1)

const calculatedZeninageDamage = computed(() => {
  const basePower = (samuraiLevel.value + 10) * (zeninageGil.value / 100) * 1.5
  return Math.round(basePower / targetCount.value)
})

const resetZeninage = () => {
  samuraiLevel.value = 45
  zeninageGil.value = 10000
  targetCount.value = 1
}

const zeninageEfficiency = computed(() => {
  const eff = ((samuraiLevel.value + 10) * 1.5).toFixed(1)
  return `${eff}`
})

// ================= 专区 5: 全域黑市跨次元秘宝拍卖行与动态通胀汇率推演工坊 =================
interface MarketLotV2 {
  id: string
  name: string
  shortName: string
  icon: string
  rarity: string
  tagType: 'error' | 'warning' | 'info' | 'success'
  category: string
  startPrice: number
  description: string
  effect: string
}

const marketLotsList: MarketLotV2[] = [
  {
    id: 'ragnarok_stone',
    name: '诸神之黄昏破限附魔石',
    shortName: '诸神黄昏附魔石',
    icon: '💎',
    rarity: 'EX 宇宙级至宝',
    tagType: 'error',
    category: '武器破限附魔',
    startPrice: 150000,
    description: '沉睡于次元裂隙尽头的太古星辰结晶，能让全武器物理与魔法面板突破极限 +99。',
    effect: '攻击力上限突破 +99，附带【时空斩断】神圣贯通全属性弱点。'
  },
  {
    id: 'elixir_recipe',
    name: '圣灵药太古配方秘卷',
    shortName: '圣灵药太古秘卷',
    icon: '📜',
    rarity: 'UR 禁忌炼金古卷',
    tagType: 'warning',
    category: '炼金神级配方',
    startPrice: 200000,
    description: '古代以太炼金宗师的手札孤本，解锁药剂师无耗批量配制圣灵药与诸神护佑药剂。',
    effect: '调合无损消耗，且全队生命与法力瞬间 100% 满额治愈。'
  },
  {
    id: 'gold_feather',
    name: '黄金陆行鸟羽毛',
    shortName: '黄金陆行鸟羽',
    icon: '🪶',
    rarity: 'SSR 幻兽秘藏',
    tagType: 'info',
    category: '幻兽传说遗物',
    startPrice: 88000,
    description: '传说中栖息于宇宙边缘的神圣黄金陆行鸟褪落的纯金飞羽，蕴含无上光辉敏捷祝福。',
    effect: '队伍先制行动率恒定 100%，战场逃脱成功率 100%，敏捷加权 +30。'
  },
  {
    id: 'genesis_core',
    name: '创世以太核芯',
    shortName: '创世以太核芯',
    icon: '🔮',
    rarity: 'EX 遗迹奇点',
    tagType: 'error',
    category: '以太永动核心',
    startPrice: 350000,
    description: '远古失落文明驱动浮空大陆与星舰超光速折跃的以太反应炉奇点，无限法力喷涌。',
    effect: '全魔导系职业所有法术 MP 消耗恒定为 1，魔法爆击率提升至 100%。'
  }
]

const scrollToAuctionStudio = () => {
  const el = document.getElementById('spacetime-auction-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

// 拍品与竞标态势
const selectedMarketLotId = ref('ragnarok_stone')
const marketHighestBid = ref(150000)
const marketLeadingBidder = ref<{ name: string; isPlayer: boolean }>({
  name: '起拍底价 (蜃楼黑市公证台)',
  isPlayer: false
})
const gavelPhase = ref<0 | 1 | 2 | 3>(0) // 0: 竞标中, 1: 一槌, 2: 二槌, 3: 成交
const isMarketLotSold = computed(() => gavelPhase.value === 3)
const auctionLogs = ref<string[]>([
  '【系统公告】跨次元黑市秘宝拍卖行正式开市！当前拍品：诸神之黄昏破限附魔石。',
  '【公证人】起拍底价 150,000 Gil，欢迎诸位时空豪客出价！'
])

const wonLotsList = ref<{ id: string; name: string; icon: string; finalPrice: number }[]>([])

// 玩家随身金库（通货种类以 vaultCurrencyDefs 为准，勿与拍品或尾巴通货混绑）
const vaultCurrencyDefs = [
  { key: 'gil' as const, label: '随身金币', unit: 'G' },
  { key: 'abp' as const, label: '职业点代币', unit: 'ABP' },
  { key: 'shard' as const, label: '星之碎片', unit: '枚' },
  { key: 'crystal' as const, label: '虚空以太晶', unit: '晶' }
]

const playerVault = ref({
  gil: 500000,
  abp: 350,
  shard: 40,
  crystal: 5
})

// 通胀指数与外汇
const inflationFactor = ref(1.20)
const swapSourceCurrency = ref<'gil' | 'abp' | 'shard' | 'crystal'>('shard')
const swapTargetCurrency = ref<'gil' | 'abp' | 'shard' | 'crystal'>('gil')
const swapAmount = ref(10)

const currentMarketLot = computed(() => {
  return marketLotsList.find(l => l.id === selectedMarketLotId.value) || marketLotsList[0]
})

const gavelPhaseText = computed(() => {
  switch (gavelPhase.value) {
    case 0:
      return '竞标交锋中 (Bidding)'
    case 1:
      return '🔨 一槌！(Going Once!)'
    case 2:
      return '🔨🔨 二槌！(Going Twice!)'
    case 3:
      return '🏆 成交落槌！(SOLD!)'
  }
})

const gavelPhaseBadgeClass = computed(() => {
  switch (gavelPhase.value) {
    case 0:
      return 'bg-blue-500/20 text-blue-300 border border-blue-500/30'
    case 1:
      return 'bg-yellow-500/20 text-yellow-300 border border-yellow-500/30'
    case 2:
      return 'bg-amber-500/20 text-amber-300 border border-amber-500/30'
    case 3:
      return 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30'
  }
})

const inflationStatusText = computed(() => {
  if (inflationFactor.value < 0.8) return '萧条紧缩期 (物资贬值)'
  if (inflationFactor.value <= 1.3) return '均衡平稳期 (标准通胀)'
  if (inflationFactor.value <= 2.2) return '繁荣热络期 (通货膨胀)'
  return '裂隙暴走期 (恶性通胀飙升)'
})

const getCurrencyRateToGil = (curr: 'gil' | 'abp' | 'shard' | 'crystal'): number => {
  switch (curr) {
    case 'gil':
      return 1.0
    case 'abp':
      return 120.0 * inflationFactor.value
    case 'shard':
      return 2500.0 * inflationFactor.value
    case 'crystal':
      return 50000.0 * inflationFactor.value
  }
}

const normalizedSwapAmount = computed(() => {
  const n = Number(swapAmount.value)
  return Number.isFinite(n) && n > 0 ? Math.floor(n) : 0
})

const swapAmountInvalid = computed(() => {
  const n = Number(swapAmount.value)
  return !Number.isFinite(n) || n < 1 || !Number.isInteger(n)
})
const reverseSwapCurrencies = () => {
  const source = swapSourceCurrency.value
  swapSourceCurrency.value = swapTargetCurrency.value
  swapTargetCurrency.value = source
}
const resetSwapCalculator = () => {
  swapSourceCurrency.value = 'shard'
  swapTargetCurrency.value = 'gil'
  swapAmount.value = 10
}

const calculatedSwapResult = computed(() => {
  const amount = normalizedSwapAmount.value
  if (amount <= 0) {
    return { netYield: 0, targetUnit: swapTargetCurrency.value.toUpperCase() }
  }
  if (swapSourceCurrency.value === swapTargetCurrency.value) {
    return { netYield: amount, targetUnit: swapTargetCurrency.value.toUpperCase() }
  }
  const sourceRate = getCurrencyRateToGil(swapSourceCurrency.value)
  const targetRate = getCurrencyRateToGil(swapTargetCurrency.value)
  const grossGil = amount * sourceRate
  const netGil = grossGil * 0.98 // 扣除 2% 商会手续费
  const yieldAmount = Math.floor(netGil / targetRate)
  return {
    netYield: Math.max(0, yieldAmount),
    targetUnit: swapTargetCurrency.value.toUpperCase()
  }
})

const totalNetWorthGil = computed(() => {
  return Math.round(
    playerVault.value.gil +
    playerVault.value.abp * getCurrencyRateToGil('abp') +
    playerVault.value.shard * getCurrencyRateToGil('shard') +
    playerVault.value.crystal * getCurrencyRateToGil('crystal')
  )
})

const guildReputationTitle = computed(() => {
  if (wonLotsList.value.length >= 3) return '黑市崇拜 · 裂隙主宰者'
  if (wonLotsList.value.length >= 1) return '黑市敬仰 · 贵宾大买家'
  return '黑市通关 · 时空旅行者'
})

// NPC 豪客候选人
interface NpcBidderDef {
  name: string
  title: string
  quotes: string[]
}

const npcBidders: NpcBidderDef[] = [
  {
    name: '蜃楼豪商·贾瓦德',
    title: '巨贾行会会长',
    quotes: [
      '“为了这等极品，本会长可以押上整个商会的银币！”',
      '“加价！这点金币对我们商会来说不过九牛一毛！”',
      '“休想从我的眼皮底下抢走这件至宝！”'
    ]
  },
  {
    name: '虚空秘术师·莫甘娜',
    title: '暗黑魔导首席',
    quotes: [
      '“核芯的魔力波动在呼唤我……任何人不得阻挠真理的求索！”',
      '“无知的凡人，你们根本不懂这件神器的真正价值！”',
      '“以虚空以太之名，出价！”'
    ]
  },
  {
    name: '跨界海盗·红胡子',
    title: '飞空艇掠夺者',
    quotes: [
      '“哇哈哈！这宝贝装在老子的飞空艇船头，连神龙都追不上！”',
      '“兄弟们，把刚抢来的金矿全押上去！”',
      '“出价！谁敢跟老子抢，回程路上小心被炮轰！”'
    ]
  },
  {
    name: '帝国国库特使·雷加尔',
    title: '皇家全权采办',
    quotes: [
      '“皇家军团必须掌握此项秘宝，国库预算上不封顶！”',
      '“奉泰空皇帝之命，此物必须归属帝国藏宝库！”',
      '“继续加码，帝国的财政实力不容置疑！”'
    ]
  }
]

const selectMarketLot = (lotId: string) => {
  cancelPageTimers('market')
  selectedMarketLotId.value = lotId
  const lot = marketLotsList.find(l => l.id === lotId) || marketLotsList[0]
  marketHighestBid.value = lot.startPrice
  marketLeadingBidder.value = {
    name: '起拍底价 (蜃楼黑市公证台)',
    isPlayer: false
  }
  gavelPhase.value = 0
  auctionLogs.value.unshift(`【拍品更替】公证人展示新拍品【${lot.name}】，起拍价 ${lot.startPrice.toLocaleString()} Gil！`)
  message.info(`已切换当前拍品至：${lot.name}`)
}

const placePlayerBid = (delta: number) => {
  if (isMarketLotSold.value) {
    message.warning('当前拍品已落槌成交，请切换新拍品或重置拍卖行！')
    return
  }
  const nextPrice = marketHighestBid.value + delta
  if (playerVault.value.gil < nextPrice) {
    message.error(`金币不足！需要 ${nextPrice.toLocaleString()} Gil，当前仅有 ${playerVault.value.gil.toLocaleString()} Gil`)
    return
  }

  marketHighestBid.value = nextPrice
  marketLeadingBidder.value = {
    name: '光之战士 (您)',
    isPlayer: true
  }
  gavelPhase.value = 0
  auctionLogs.value.unshift(`🔨【玩家出价】光之战士加价 +${delta.toLocaleString()}G，当前最高出价达到 ${nextPrice.toLocaleString()} Gil！`)
  message.success(`成功举牌加价 +${delta.toLocaleString()} Gil！`)

  // 40% 几率 NPC 立即反击加价
  if (Math.random() < 0.45) {
    pageTimeout('market', () => {
      triggerNpcRandomBid()
    }, 900)
  }
}

const triggerNpcRandomBid = () => {
  if (isMarketLotSold.value) return
  const npc = npcBidders[Math.floor(Math.random() * npcBidders.length)]
  const delta = (Math.floor(Math.random() * 4) + 1) * 10000
  const nextPrice = marketHighestBid.value + delta
  const quote = npc.quotes[Math.floor(Math.random() * npc.quotes.length)]

  marketHighestBid.value = nextPrice
  marketLeadingBidder.value = {
    name: npc.name,
    isPlayer: false
  }
  gavelPhase.value = 0
  auctionLogs.value.unshift(`⚡【NPC竞标】${npc.name} 加价 +${delta.toLocaleString()}G！当前价: ${nextPrice.toLocaleString()} Gil。${quote}`)
  message.warning(`${npc.name} 强势加价 +${delta.toLocaleString()} Gil！`)
}

const stepAuctionGavel = () => {
  if (isMarketLotSold.value) return

  if (gavelPhase.value === 0) {
    gavelPhase.value = 1
    auctionLogs.value.unshift(`🔨【一槌】拍卖官敲响第一槌：“${marketHighestBid.value.toLocaleString()} Gil 第一次！还有加价的吗？”`)
  } else if (gavelPhase.value === 1) {
    gavelPhase.value = 2
    auctionLogs.value.unshift(`🔨🔨【二槌】拍卖官高举法槌：“${marketHighestBid.value.toLocaleString()} Gil 第二次！最后机会！”`)
  } else if (gavelPhase.value === 2) {
    gavelPhase.value = 3
    if (marketLeadingBidder.value.isPlayer) {
      playerVault.value.gil -= marketHighestBid.value
      wonLotsList.value.push({
        id: currentMarketLot.value.id,
        name: currentMarketLot.value.name,
        icon: currentMarketLot.value.icon,
        finalPrice: marketHighestBid.value
      })
      auctionLogs.value.unshift(`🏆【成交落槌】啪！成交！恭喜光之战士以 ${marketHighestBid.value.toLocaleString()} Gil 拍得【${currentMarketLot.value.name}】！`)
      message.success(`🎉 竞拍大获全胜！成功夺得【${currentMarketLot.value.name}】！`)
    } else {
      auctionLogs.value.unshift(`⚠️【成交落槌】啪！成交！拍品【${currentMarketLot.value.name}】被【${marketLeadingBidder.value.name}】以 ${marketHighestBid.value.toLocaleString()} Gil 拍走！`)
      message.info(`拍品被 ${marketLeadingBidder.value.name} 竞得！可点击重置或切换拍品。`)
    }
  }
}

const executeCurrencySwap = () => {
  if (swapSourceCurrency.value === swapTargetCurrency.value) {
    message.warning('源货币与目标货币相同，无需兑换！')
    return
  }
  const amount = normalizedSwapAmount.value
  if (amount < 1) {
    message.warning('请输入有效的正整数兑换数量（至少为 1）！')
    return
  }
  const currentSourceStock = playerVault.value[swapSourceCurrency.value]
  if (currentSourceStock < amount) {
    message.error(`金库库存不足！您当前仅有 ${currentSourceStock} ${swapSourceCurrency.value.toUpperCase()}`)
    return
  }

  const result = calculatedSwapResult.value
  playerVault.value[swapSourceCurrency.value] -= amount
  playerVault.value[swapTargetCurrency.value] += result.netYield
  auctionLogs.value.unshift(`💱【外汇结算】成功将 ${amount} ${swapSourceCurrency.value.toUpperCase()} 兑换为 ${result.netYield.toLocaleString()} ${result.targetUnit} (扣除 2% 商会手续费)`)
  message.success(`跨界兑换成功！净获得 ${result.netYield.toLocaleString()} ${result.targetUnit}`)
}

const depositPlayerFunds = () => {
  playerVault.value.gil += 100000
  playerVault.value.shard += 10
  auctionLogs.value.unshift(`💰【金库注资】获得光之神殿注资 +100,000 Gil 与 +10 枚星之碎片！`)
  message.success('已为随身金库补充 100,000 Gil 与 10 枚星之碎片！')
}

const resetAuctionStudio = () => {
  playerVault.value = {
    gil: 500000,
    abp: 350,
    shard: 40,
    crystal: 5
  }
  inflationFactor.value = 1.20
  wonLotsList.value = []
  selectMarketLot('ragnarok_stone')
  auctionLogs.value = [
    '【系统公告】拍卖行与金库已全面重置。当前拍品：诸神之黄昏破限附魔石。',
    '【公证人】起拍底价 150,000 Gil，欢迎诸位时空豪客出价！'
  ]
  message.info('黑市拍卖行与金库参数已恢复初始设定')
}

const exportAuctionCertificate = () => {
  const timestamp = new Date().toISOString()
  const randomHex = Math.random().toString(16).substring(2, 10).toUpperCase()
  const fakeSha256 = `SHA256-${Array.from({ length: 64 }, () => Math.floor(Math.random() * 16).toString(16)).join('')}`

  const certLines = [
    '========================================================================',
    '       《光之战士：时空裂隙》全域黑市跨次元秘宝拍卖行与动态通胀结算凭证',
    '               OFFICIAL BLACK MARKET SPACETIME SETTLEMENT CERTIFICATE',
    '========================================================================',
    `凭证唯一档案号: AGY-AUCTION-20261028-${randomHex}`,
    `签发安全哈希: ${fakeSha256}`,
    `签发世界线时间: ${timestamp}`,
    `规范矩阵基准: VBLE Macro Economy & Black Market Auction Matrix v2.2.261`,
    `黑市商会评级: ${guildReputationTitle.value}`,
    '',
    '------------------------------------------------------------------------',
    '【一、时空裂隙宏观外汇与通胀指标】',
    '------------------------------------------------------------------------',
    `当前通胀波动乘数: ${inflationFactor.value.toFixed(2)}x (${inflationStatusText.value})`,
    `金币基准汇率: 1.00 Gil / 1 G`,
    `职业点代币汇率: ${Math.round(120 * inflationFactor.value)} Gil / 1 ABP`,
    `星之碎片公价: ${Math.round(2500 * inflationFactor.value)} Gil / 1 碎片`,
    `虚空以太晶石公价: ${Math.round(50000 * inflationFactor.value)} Gil / 1 晶石`,
    `商会跨境手续费: 2.0% 恒定扣减`,
    '',
    '------------------------------------------------------------------------',
    '【二、光之战士随身金库资产审计】',
    '------------------------------------------------------------------------',
    `随身金币存量: ${playerVault.value.gil.toLocaleString()} Gil`,
    `职业点代币存量: ${playerVault.value.abp.toLocaleString()} ABP`,
    `星之碎片存量: ${playerVault.value.shard.toLocaleString()} 枚`,
    `虚空以太晶石存量: ${playerVault.value.crystal.toLocaleString()} 晶`,
    `全域金库折算总净资产: ${totalNetWorthGil.value.toLocaleString()} Gil`,
    '',
    '------------------------------------------------------------------------',
    '【三、本次会期竞拍与获胜秘宝藏品】',
    '------------------------------------------------------------------------',
    `当前选定拍品: ${currentMarketLot.value.name} (${currentMarketLot.value.rarity})`,
    `当前最高出价: ${marketHighestBid.value.toLocaleString()} Gil`,
    `目前领标身份: ${marketLeadingBidder.value.name}`,
    `法槌成交阶段: ${gavelPhaseText.value}`,
    `已斩获跨次元秘宝数: ${wonLotsList.value.length} / ${marketLotsList.length} 件`,
    ...wonLotsList.value.map((item, idx) => `  ${idx + 1}. ${item.icon} ${item.name} —— 成交价: ${item.finalPrice.toLocaleString()} Gil`),
    '',
    '------------------------------------------------------------------------',
    '【四、黑市公证人与帝国督查使联合箴言】',
    '------------------------------------------------------------------------',
    '“在次元裂隙的洪流中，金钱是唯一能让神魔与凡人达成妥协的契约之光。',
    ' 掌握汇率波动之人，方能驾驭太古遗物的终极质变。”',
    '========================================================================'
  ]

  const blob = new Blob([certLines.join('\n')], { type: 'text/plain;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `economy_auction_v2.2.261_${Date.now()}.txt`
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)
  URL.revokeObjectURL(url)

  message.success('📜 拍卖行结算凭证方案书已成功导出并下载！')
}

// Godot 4.6 LTS 拍卖行实机源码展台
const godotAuctionCodeText = [
  '## black_market_auction_engine.gd',
  '## 《光之战士：时空裂隙》全域黑市跨次元秘宝拍卖行与动态通胀汇率引擎',
  '## 官方引擎规范: VBLE Macro Economy & Black Market Auction Matrix v2.2.261',
  'extends Node',
  'class_name BlackMarketAuctionEngine',
  '',
  'signal lot_opened(lot_id: String, start_price: int, item_name: String)',
  'signal bid_recorded(bidder_name: String, lot_id: String, amount: int)',
  'signal auction_hammer_struck(strike_count: int, lot_id: String, current_price: int)',
  'signal auction_concluded(winner: String, lot_id: String, final_price: int)',
  'signal currency_swapped(from_curr: String, to_curr: String, amount: float, converted: float)',
  '',
  'enum GavelPhase { BIDDING = 0, ONCE = 1, TWICE = 2, SOLD = 3 }',
  '',
  'const CURRENCY_BASE_RATES = {',
  '	"GIL": 1.0,',
  '	"ABP": 120.0,',
  '	"STAR_SHARD": 2500.0,',
  '	"VOID_CRYSTAL": 50000.0',
  '}',
  '',
  'const NPC_BIDDERS = [',
  '	{ "id": "jawad", "name": "蜃楼豪商·贾瓦德", "budget": 800000, "aggressiveness": 0.45, "bias": "ragnarok_stone" },',
  '	{ "id": "morgana", "name": "虚空秘术师·莫甘娜", "budget": 950000, "aggressiveness": 0.50, "bias": "genesis_core" },',
  '	{ "id": "redbeard", "name": "跨界海盗·红胡子", "budget": 600000, "aggressiveness": 0.60, "bias": "gold_feather" },',
  '	{ "id": "regar", "name": "帝国国库特使·雷加尔", "budget": 1200000, "aggressiveness": 0.35, "bias": "elixir_recipe" }',
  ']',
  '',
  'var inflation_factor: float = 1.20',
  'var current_phase: GavelPhase = GavelPhase.BIDDING',
  'var active_lot_id: String = "ragnarok_stone"',
  'var current_highest_bid: int = 150000',
  'var current_leader: String = "起拍底价"',
  'var hammer_strikes: int = 0',
  '',
  'func convert_currency(from_curr: String, to_curr: String, amount: float) -> float:',
  '	if not CURRENCY_BASE_RATES.has(from_curr) or not CURRENCY_BASE_RATES.has(to_curr):',
  '		return 0.0',
  '	var from_gil = amount * CURRENCY_BASE_RATES[from_curr] * (inflation_factor if from_curr != "GIL" else 1.0)',
  '	var to_rate = CURRENCY_BASE_RATES[to_curr] * (inflation_factor if to_curr != "GIL" else 1.0)',
  '	var net_gil = from_gil * 0.98 # 2% Guild Commission',
  '	var converted = net_gil / to_rate',
  '	emit_signal("currency_swapped", from_curr, to_curr, amount, converted)',
  '	return converted',
  '',
  'func place_bid(bidder_name: String, bid_increment: int) -> Dictionary:',
  '	if current_phase == GavelPhase.SOLD:',
  '		return { "success": false, "reason": "Auction already concluded" }',
  '	',
  '	current_highest_bid += bid_increment',
  '	current_leader = bidder_name',
  '	hammer_strikes = 0',
  '	current_phase = GavelPhase.BIDDING',
  '	emit_signal("bid_recorded", bidder_name, active_lot_id, current_highest_bid)',
  '	return { "success": true, "leader": current_leader, "price": current_highest_bid }',
  '',
  'func step_gavel() -> GavelPhase:',
  '	hammer_strikes += 1',
  '	if hammer_strikes == 1:',
  '		current_phase = GavelPhase.ONCE',
  '	elif hammer_strikes == 2:',
  '		current_phase = GavelPhase.TWICE',
  '	else:',
  '		current_phase = GavelPhase.SOLD',
  '		emit_signal("auction_concluded", current_leader, active_lot_id, current_highest_bid)',
  '	',
  '	emit_signal("auction_hammer_struck", hammer_strikes, active_lot_id, current_highest_bid)',
  '	return current_phase'
].join('\n')

// ================= 模块五：全域以太金融汇率、跨界黑市期货结算与反通胀对冲工坊 (v2.2.285) =================
interface FinancialInstrument {
  id: string
  name: string
  icon: string
  desc: string
  color: string
  rateFeature: string
}

const financialInstrumentsList: FinancialInstrument[] = [
  {
    id: 'crystal_standard',
    name: '原初以太金本位 (Crystal Standard)',
    icon: '💎',
    desc: '原初以太刚性兑付与零通胀基石，波动率收敛 -50%',
    color: 'border-cyan-500/50 bg-cyan-950/20 text-cyan-300',
    rateFeature: '波动率 -50% / 刚性兑付'
  },
  {
    id: 'void_futures_swap',
    name: '虚空跨次元期货掉期 (Futures Swap)',
    icon: '🌌',
    desc: '跨界高频杠杆掉期对冲，多空双向收益率 +80%',
    color: 'border-rose-500/50 bg-rose-950/20 text-rose-300',
    rateFeature: '套利收益 +80% / 杠杆共振'
  },
  {
    id: 'merkle_liquidity_pool',
    name: '默克尔流动性 AMM 池 (Liquidity Pool)',
    icon: '🌊',
    desc: '恒定乘积流动性池，提供滑点缓冲与无常损失补贴 +25%',
    color: 'border-purple-500/50 bg-purple-950/20 text-purple-300',
    rateFeature: '无常补贴 +25% / 深度护航'
  },
  {
    id: 'chocobo_index_hedge',
    name: '陆行鸟物价对冲基金 (CPI Hedge)',
    icon: '🐥',
    desc: '全域核心生活物资抵押避险，绝对本金安全防御结界',
    color: 'border-amber-500/50 bg-amber-950/20 text-amber-300',
    rateFeature: '保本防御 / 抗通胀锚定'
  }
]

const selectedInstrumentId = ref('crystal_standard')
const aetherExchangeRate = ref(1250)
const inflationIndex = ref(1.35)
const leverageMultiplier = ref(3.5)
const liquidityPoolDepth = ref(1200000)

const circuitBreakerActive = ref(true)
const negativeInterestWard = ref(true)
const arbitrageTaxRebate = ref(false)

const currentFinancialInstrument = computed(() => {
  return financialInstrumentsList.find(i => i.id === selectedInstrumentId.value) || financialInstrumentsList[0]
})

const calculatedAetherNetValue = computed(() => {
  let val = aetherExchangeRate.value * inflationIndex.value
  if (circuitBreakerActive.value) {
    val *= 0.95
  } else {
    val *= 1.05
  }
  return Math.round(val)
})

const calculatedFuturesExpectedYield = computed(() => {
  const excessInflation = inflationIndex.value > 1.0 ? inflationIndex.value - 1.0 : 0.1
  let yieldVal = aetherExchangeRate.value * leverageMultiplier.value * excessInflation * 10
  if (arbitrageTaxRebate.value) {
    yieldVal *= 1.25
  }
  return Math.round(yieldVal)
})

const calculatedHedgeEfficiency = computed(() => {
  let eff = 75 + (liquidityPoolDepth.value / 100000) * 1.5
  if (negativeInterestWard.value) {
    eff += 10
  }
  return Math.min(99, Math.round(eff)) + '%'
})

const calculatedRiskSpread = computed(() => {
  let spread = leverageMultiplier.value * 0.8
  if (circuitBreakerActive.value) {
    spread -= 1.2
  }
  return Math.max(0.1, spread).toFixed(2) + '%'
})

function scrollToAetherFinanceStudio() {
  const el = document.getElementById('aether-finance-studio')
  if (el) {
    el.scrollIntoView({ behavior: 'smooth' })
  }
}

function resetAetherFinanceParams() {
  stopFinanceSimulation()
  aetherExchangeRate.value = 1250
  inflationIndex.value = 1.35
  leverageMultiplier.value = 3.5
  liquidityPoolDepth.value = 1200000
  circuitBreakerActive.value = true
  negativeInterestWard.value = true
  arbitrageTaxRebate.value = false
  message.info('已重置以太金融调控参数至基准值')
}

function injectLiquidityBonus() {
  liquidityPoolDepth.value += 500000
  message.success('已注入以太做市流动性资金 +500,000 Gil！池深度大幅增加')
}

// 金融推演终端
interface FinanceTerminalLog {
  time: string
  message: string
  color: string
}

const isFinanceSimulating = ref(false)
const financeSimStage = ref(0)
const financeSimFinished = ref(false)
const financeTerminalLogs = ref<FinanceTerminalLog[]>([
  {
    time: 'INIT',
    message: '全域以太金融汇率、跨界黑市期货结算工坊就绪。',
    color: 'text-gray-400'
  }
])

function appendFinanceLog(msg: string, color = 'text-rose-400') {
  const now = new Date()
  const timeStr = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}.${now.getMilliseconds().toString().padStart(3, '0')}`
  financeTerminalLogs.value.push({ time: timeStr, message: msg, color })
}

function runAetherFinanceSimulation() {
  if (isFinanceSimulating.value) return
  isFinanceSimulating.value = true
  financeSimFinished.value = false
  financeSimStage.value = 1
  appendFinanceLog('▶ 启动五阶段以太金融与期货对冲推演...', 'text-rose-400 font-bold')

  pageTimeout('finance', () => {
    financeSimStage.value = 2
    appendFinanceLog(`[阶段 1/5] 校验基准汇率 ${aetherExchangeRate.value} Gil/Ether 与 AMM 做市池深度 ${(liquidityPoolDepth.value / 1000).toFixed(0)}k Gil`, 'text-cyan-300')

    pageTimeout('finance', () => {
      financeSimStage.value = 3
      appendFinanceLog(`[阶段 2/5] 注入物价通胀指数 ${inflationIndex.value.toFixed(2)}x，公允净值解算为: ${calculatedAetherNetValue.value.toLocaleString()} Gil`, 'text-amber-300')

      pageTimeout('finance', () => {
        financeSimStage.value = 4
        const cbStatus = circuitBreakerActive.value ? '已启动(阈值 20%)' : '旁路关闭'
        const wardStatus = negativeInterestWard.value ? '保底 +2.5%' : '常规利率'
        appendFinanceLog(`[阶段 3/5] 熔断机制[${cbStatus}]，负利率对冲结界[${wardStatus}]`, 'text-purple-300')

        pageTimeout('finance', () => {
          financeSimStage.value = 5
          appendFinanceLog(`[阶段 4/5] 期货杠杆 ${leverageMultiplier.value.toFixed(1)}x 结算，预期收益: ${calculatedFuturesExpectedYield.value.toLocaleString()} Gil，避险效率: ${calculatedHedgeEfficiency.value}`, 'text-emerald-300')

          pageTimeout('finance', () => {
            isFinanceSimulating.value = false
            financeSimFinished.value = true
            appendFinanceLog(`✓ [阶段 5/5] 金融推演完成！风险利差: ${calculatedRiskSpread.value}，生成离线结算证书凭据`, 'text-emerald-400 font-bold')
            message.success('以太金融对冲五阶段推演完成！')
          }, 350)
        }, 350)
      }, 350)
    }, 350)
  }, 350)
}

function exportAetherFinanceCertificate() {
  const certData = {
    standard: 'Godot 4.6 LTS / VBLE Macro Economy Matrix v2.2.285',
    timestamp: new Date().toISOString(),
    instrument: selectedInstrumentId.value,
    parameters: {
      aetherExchangeRate: aetherExchangeRate.value,
      inflationIndex: inflationIndex.value,
      leverageMultiplier: leverageMultiplier.value,
      liquidityPoolDepth: liquidityPoolDepth.value,
      circuitBreakerActive: circuitBreakerActive.value,
      negativeInterestWard: negativeInterestWard.value,
      arbitrageTaxRebate: arbitrageTaxRebate.value
    },
    actuarialResults: {
      aetherNetValue: calculatedAetherNetValue.value,
      futuresExpectedYield: calculatedFuturesExpectedYield.value,
      hedgeEfficiency: calculatedHedgeEfficiency.value,
      riskSpread: calculatedRiskSpread.value
    },
    sha256Signature: 'SHA256-AETHER-FIN-' + Math.random().toString(36).substring(2, 10).toUpperCase() + '-' + Date.now().toString(36).toUpperCase()
  }

  const blob = new Blob([JSON.stringify(certData, null, 2)], { type: 'application/json;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `aether_finance_v2.2.285_${selectedInstrumentId.value}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出以太金融方案书证书！')
}

const godotFinanceCodeText = [
  '# ==============================================================================',
  '# AetherMacroFinanceEngine - 全域以太宏观金融与公允汇率解算引擎',
  '# 文件路径: res://scripts/economy/aether_macro_finance_engine.gd',
  '# 架构规范: Godot 4.6 LTS / VBLE Macro Economy Matrix v2.2.285',
  '# 核心职责: 管理以太金本位锚定、动态通胀因子折算与熔断保护阀机制',
  '# ==============================================================================',
  'class_name AetherMacroFinanceEngine',
  'extends RefCounted',
  '',
  'const MAX_CIRCUIT_BREAKER_FLUCTUATION: float = 0.20',
  '',
  'static func calculate_fair_net_value(base_rate: float, inflation: float, circuit_breaker: bool) -> int:',
  '	var fair_value: float = base_rate * inflation',
  '	if circuit_breaker:',
  '		fair_value *= 0.95',
  '	else:',
  '		fair_value *= 1.05',
  '	return int(round(fair_value))',
  '',
  'static func evaluate_hedge_efficiency(depth: int, negative_ward: bool) -> float:',
  '	var eff: float = 75.0 + (float(depth) / 100000.0) * 1.5',
  '	if negative_ward:',
  '		eff += 10.0',
  '	return clampf(eff, 50.0, 99.0)'
].join('\n')

const godotFuturesCodeText = [
  '# ==============================================================================',
  '# SpacetimeFuturesSettlement - 跨界黑市多维期货掉期结算器',
  '# 文件路径: res://scripts/economy/spacetime_futures_settlement.gd',
  '# 架构规范: Godot 4.6 LTS / VBLE Macro Economy Matrix v2.2.285',
  '# 核心职责: 跨次元多空掉期撮合、穿仓清算边界判定与套利佣金返还',
  '# ==============================================================================',
  'class_name SpacetimeFuturesSettlement',
  'extends RefCounted',
  '',
  'static func settle_futures_contract(base_rate: float, leverage: float, inflation: float, tax_rebate: bool) -> int:',
  '	var excess_inf: float = maxf(inflation - 1.0, 0.1)',
  '	var expected_yield: float = base_rate * leverage * excess_inf * 10.0',
  '	if tax_rebate:',
  '		expected_yield *= 1.25',
  '	return int(round(expected_yield))',
  '',
  'static func check_liquidation_risk(leverage: float, circuit_breaker: bool) -> bool:',
  '	if circuit_breaker and leverage <= 5.0:',
  '		return false',
  '	return leverage >= 8.0'
].join('\n')

const godotAmmCodeText = [
  '# ==============================================================================',
  '# AntiInflationLiquidityAmm - 恒定乘积反通胀做市商引擎',
  '# 文件路径: res://scripts/economy/anti_inflation_liquidity_amm.gd',
  '# 架构规范: Godot 4.6 LTS / VBLE Macro Economy Matrix v2.2.285',
  '# 核心职责: 维护 x * y = k 恒定乘积流动性池，提供滑点控制与抗通胀补贴',
  '# ==============================================================================',
  'class_name AntiInflationLiquidityAmm',
  'extends RefCounted',
  '',
  'var pool_gil: int = 1200000',
  'var pool_ether: int = 1000',
  'var k_constant: int = 1200000000',
  '',
  'func swap_gil_for_ether(gil_in: int) -> int:',
  '	var net_gil: float = float(gil_in) * 0.997 # 0.3% LP Fee',
  '	var new_pool_gil: float = float(pool_gil) + net_gil',
  '	var new_pool_ether: float = float(k_constant) / new_pool_gil',
  '	var ether_out: int = int(pool_ether - new_pool_ether)',
  '	pool_gil = int(new_pool_gil)',
  '	pool_ether = int(new_pool_ether)',
  '	return ether_out'
].join('\n')

const currentGodotCodeText = computed(() => {
  if (activeCodeTab.value === 'alchemy') return godotCodeText
  if (activeCodeTab.value === 'tail') return godotTailCodeText
  if (activeCodeTab.value === 'auction') return godotAuctionCodeText
  if (activeCodeTab.value === 'finance') return godotFinanceCodeText
  if (activeCodeTab.value === 'futures') return godotFuturesCodeText
  return godotAmmCodeText
})

// ================= ⚗️ 工坊 4: 跨界时空黑市汇率平抑、吉尔金币熔断与太古拍卖行工坊 (v2.2.308) =================
interface PrimalEconomyArchetype {
  id: string
  name: string
  market: string
  tag: string
  icon: string
  tagType: 'info' | 'warning' | 'error' | 'success'
  desc: string
  baseTurnover: number
  yieldPct: number
}

const primalEconomyArchetypes: PrimalEconomyArchetype[] = [
  {
    id: 'cross_realm_gil_arbitrage',
    name: '跨界时空吉尔对冲流',
    market: '商业城邦 / 零关税对冲',
    tag: '零风险汇兑',
    icon: '🪙',
    tagType: 'info',
    desc: '利用第一世界与第二世界金价汇率差，买入低洼城邦特产并在高估世界脱手，无损赚取吉尔基差。',
    baseTurnover: 12500000,
    yieldPct: 28.5
  },
  {
    id: 'primal_relic_auction_house',
    name: '太古圣遗物暗标拍卖行',
    market: '全服竞拍 / 稀世珍宝',
    tag: '暗标竞夺',
    icon: '🏛️',
    tagType: 'warning',
    desc: '跨越次元裂隙的秘密拍卖所，仅流通太古神兵碎片与远古配方，采用盲盒暗标机制杜绝恶意抬价。',
    baseTurnover: 48000000,
    yieldPct: 45.0
  },
  {
    id: 'void_smuggle_futures_pool',
    name: '虚空走私特种期货池',
    market: '暗物质抵押 / 十倍杠杆',
    tag: '高杠杆期货',
    icon: '📦',
    tagType: 'error',
    desc: '以深渊暗物质为抵押品的多空双向掉期合约，在时空风暴来临前做多珍稀以太药剂，斩获暴利。',
    baseTurnover: 32000000,
    yieldPct: 62.0
  },
  {
    id: 'aether_macro_stability_fund',
    name: '宏观通胀平抑主权基金',
    market: '央行注资 / 汇率平准',
    tag: '主权平准',
    icon: '🛡️',
    tagType: 'success',
    desc: '由席德商会与巴隆王国联合注资的宏观平准储备池，在黑市恶性抛售时入场托底，维持物价基石。',
    baseTurnover: 85000000,
    yieldPct: 18.0
  }
]

const selectedPrimalEconomyArchetypeId = ref<string>('primal_relic_auction_house')
const exchangeHedgingRatio = ref<number>(2.8)
const gilCircuitBreakerVolatility = ref<number>(20)
const auctionBidLeverage = ref<number>(4.0)
const marketFeeRebateRate = ref<number>(85)

const hyperInflationCircuitBreaker = ref<boolean>(true)
const zeroSlippageAmmPool = ref<boolean>(true)
const infiniteWealthCapGovernor = ref<boolean>(true)

const isSimulatingPrimalAuction = ref<boolean>(false)
const primalSimStep = ref<number>(5)
const primalSimCurrentLog = ref<string>('太古拍卖行与吉尔金币熔断矩阵已就绪，等待调控指令。')

const currentPrimalArchetype = computed(() => {
  return primalEconomyArchetypes.find(a => a.id === selectedPrimalEconomyArchetypeId.value) || primalEconomyArchetypes[1]
})

const calculatedTotalTurnover = computed(() => {
  const base = currentPrimalArchetype.value.baseTurnover
  const hedgeMult = exchangeHedgingRatio.value * 0.45
  const levMult = auctionBidLeverage.value * 0.35
  const capMult = infiniteWealthCapGovernor.value ? 1.6 : 1.0
  return Math.round(base * (1 + hedgeMult + levMult) * capMult)
})

const calculatedNetArbitrageProfit = computed(() => {
  const turnover = calculatedTotalTurnover.value
  const yieldRatio = currentPrimalArchetype.value.yieldPct / 100
  const rebateBonus = 1 + (marketFeeRebateRate.value / 100) * 0.25
  const zeroSlippageBonus = zeroSlippageAmmPool.value ? 1.15 : 1.0
  return Math.round(turnover * yieldRatio * 0.2 * rebateBonus * zeroSlippageBonus)
})

const calculatedMarketStabilityCoeff = computed(() => {
  const base = 80.0
  const breakerBonus = hyperInflationCircuitBreaker.value ? 12.5 : 0
  const rebateBonus = (marketFeeRebateRate.value / 100) * 6.0
  return Math.min(99.9, base + breakerBonus + rebateBonus).toFixed(1)
})

const calculatedFinancialRankTier = computed(() => {
  const profit = calculatedNetArbitrageProfit.value
  if (profit > 30000000) return 'EX·太古创世主权财阀'
  if (profit > 15000000) return 'SSS·跨次元商会霸主'
  if (profit > 5000000) return 'SS·高维期货对冲专家'
  return 'S·实战商业巨擘'
})

const scrollToPrimalAuctionStudio = () => {
  const el = document.getElementById('primal-auction-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth' })
}

const resetPrimalAuctionParameters = () => {
  stopPrimalSimulation()
  selectedPrimalEconomyArchetypeId.value = 'primal_relic_auction_house'
  exchangeHedgingRatio.value = 2.8
  gilCircuitBreakerVolatility.value = 20
  auctionBidLeverage.value = 4.0
  marketFeeRebateRate.value = 85
  hyperInflationCircuitBreaker.value = true
  zeroSlippageAmmPool.value = true
  infiniteWealthCapGovernor.value = true
  message.info('已恢复太古拍卖行与金币熔断工坊初始调控参数')
}

const runPrimalAuctionSimulation = () => {
  if (isSimulatingPrimalAuction.value) return
  isSimulatingPrimalAuction.value = true
  primalSimStep.value = 1
  primalSimCurrentLog.value = `阶段 1/5: 扫描 ${marketIndexList.length} 大商业城邦物价指数，捕获跨界以太汇率基差...`

  pageTimeout('primal', () => {
    primalSimStep.value = 2
    primalSimCurrentLog.value = '阶段 2/5: 注入以太对冲流动性，校准 20% 吉尔金币异常波动熔断线...'
  }, 400)

  pageTimeout('primal', () => {
    primalSimStep.value = 3
    primalSimCurrentLog.value = '阶段 3/5: 加载太古暗标竞拍撮合协议，挂载 0 滑点恒定乘积资金池...'
  }, 800)

  pageTimeout('primal', () => {
    primalSimStep.value = 4
    primalSimCurrentLog.value = '阶段 4/5: 激活全量财力天花板解除器，对齐 Godot 4.6 LTS 经济调度机...'
  }, 1200)

  pageTimeout('primal', () => {
    primalSimStep.value = 5
    primalSimCurrentLog.value = '阶段 5/5: 生成宏观金融方案证书，锁定实机运行时交易与拍卖汇率！'
    isSimulatingPrimalAuction.value = false
    message.success('太古拍卖与宏观金融推演完成！')
  }, 1600)
}

const exportPrimalAuctionCertificate = () => {
  const arch = currentPrimalArchetype.value
  const certContent = `================================================================================
  《光之战士：时空裂隙》跨界汇率平抑、金币熔断与太古拍卖方案证书 (v2.2.308)
  生成时间: ${new Date().toISOString()}
  原型构架: ${arch.name} (${arch.market})
  金融评阶: ${calculatedFinancialRankTier.value}
================================================================================
【调控参数】
- 跨界汇率对冲比率: ${exchangeHedgingRatio.value.toFixed(1)}x
- 金币熔断触发波动: ±${gilCircuitBreakerVolatility.value}%
- 暗标竞拍加价杠杆: ${auctionBidLeverage.value.toFixed(1)}x
- 手续费返还比率: ${marketFeeRebateRate.value}%
- 通胀自动熔断器: ${hyperInflationCircuitBreaker.value ? '已开启' : '关闭'}
- 零滑点 AMM 恒定池: ${zeroSlippageAmmPool.value ? '已开启' : '关闭'}
- 999999999 财富解限: ${infiniteWealthCapGovernor.value ? '已开启' : '关闭'}

【实时解算能效】
- 预估周期总成交额: ${calculatedTotalTurnover.value.toLocaleString()} Gil
- 预期期货对冲净利: ${calculatedNetArbitrageProfit.value.toLocaleString()} Gil
- 全域平准稳态系数: ${calculatedMarketStabilityCoeff.value}%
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
    a.download = `primal_auction_cert_v2.2.308_${Date.now()}.txt`
    document.body.appendChild(a)
    a.click()
    document.body.removeChild(a)
    URL.revokeObjectURL(url)
  } catch (e) {
    console.error('Export certificate error:', e)
  }

  message.success('太古拍卖与金融方案证书已导出并同步至剪贴板！')
}

const activePrimalCodeTab = ref<'broker' | 'breaker' | 'auction'>('broker')

const gdExchangeBrokerCode = `## cross_realm_exchange_broker.gd
## Godot 4.6 LTS - 跨界时空黑市汇率撮合与对冲经纪人
extends RefCounted
class_name CrossRealmExchangeBroker

static func compute_cross_realm_rate(
	base_rate: float,
	hedging_ratio: float,
	fee_rebate_pct: float
) -> Dictionary:
	var effective_rate: float = base_rate * (1.0 + (hedging_ratio - 1.0) * 0.15)
	var fee_discount: float = fee_rebate_pct / 100.0
	
	return {
		"settlement_rate": effective_rate,
		"rebated_fee_ratio": 0.05 * (1.0 - fee_discount),
		"is_optimal_arbitrage": hedging_ratio >= 3.0
	}
`

const gdGilBreakerCode = `## gil_inflation_circuit_breaker.gd
## Godot 4.6 LTS - 吉尔金币恶性通胀熔断器与央行托底中枢
extends RefCounted
class_name GilInflationCircuitBreaker

signal market_freeze_triggered(volatility_pct: float, intervention_fund: int)

static func evaluate_market_volatility(
	daily_change_pct: float,
	threshold_pct: float,
	breaker_active: bool
) -> Dictionary:
	var should_freeze: bool = absf(daily_change_pct) >= threshold_pct and breaker_active
	return {
		"is_frozen": should_freeze,
		"trigger_volatility": daily_change_pct,
		"intervention_required": should_freeze,
		"fund_draw_amount": 50000000 if should_freeze else 0
	}
`

const gdPrimalAuctionCode = `## primal_auction_bidding_system.gd
## Godot 4.6 LTS - 太古神兵圣遗物暗标盲盒竞拍状态机
extends RefCounted
class_name PrimalAuctionBiddingSystem

static func resolve_blind_bids(
	bids: Array[Dictionary],
	max_wealth_cap_unlocked: bool
) -> Dictionary:
	var highest_bid: int = 0
	var winning_bidder: String = ""
	
	for bid in bids:
		var amount: int = bid.get("amount", 0)
		if not max_wealth_cap_unlocked and amount > 99999999:
			amount = 99999999
		if amount > highest_bid:
			highest_bid = amount
			winning_bidder = bid.get("bidder", "ANONYMOUS")
			
	return {
		"winner": winning_bidder,
		"settled_amount": highest_bid,
		"cap_unlocked": max_wealth_cap_unlocked
	}
`

const currentPrimalAuctionCode = computed(() => {
  if (activePrimalCodeTab.value === 'broker') return gdExchangeBrokerCode
  if (activePrimalCodeTab.value === 'breaker') return gdGilBreakerCode
  return gdPrimalAuctionCode
})

const copyPrimalAuctionCode = () => {
  const tab = activePrimalCodeTab.value
  return copyWithFeedback('primal', currentPrimalAuctionCode.value, 'Godot 4.6 LTS 经济金融源码已复制至剪贴板！', () => tab === activePrimalCodeTab.value)
}

// ==========================================
// 太古全域经济平抑、跨界商会流通与物价通胀沙盘工坊 (v2.2.326)
// ==========================================
const scrollToGlobalEquilibriumStudio = () => {
  document.getElementById('global-equilibrium-studio')?.scrollIntoView({ behavior: 'smooth' })
}

const selectedEquilibriumArchetype = ref('merchant_coalition')
const equilibriumArchetypes = [
  {
    id: 'merchant_coalition',
    name: '全域商会自由贸易联合体',
    icon: '🏛️',
    typeTag: '零关税同盟',
    tagClass: 'bg-amber-500/20 text-amber-300 border border-amber-500/30',
    desc: '全境各大城邦取消进出口关税壁垒，大宗物资跨界调拨零物流损耗。',
    financialTool: '关税全免协定 / 联合货运仓单',
    marketFunction: '物价双向拉平 / 消除投机套利'
  },
  {
    id: 'stabilization_fund',
    name: '太古央行吉尔物价平准基金',
    icon: '🏦',
    typeTag: '金币平准池',
    tagClass: 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30',
    desc: '官方 1.5 亿吉尔蓄水池，在物价暴涨或暴跌时自动启动逆周期公开市场操作。',
    financialTool: '公开市场回购 / 逆周期宏观审慎',
    marketFunction: '抑制恶性通缩 / 稳定民生物资'
  },
  {
    id: 'aether_futures',
    name: '跨界期货对冲与以太期权',
    icon: '📜',
    typeTag: '期货期权',
    tagClass: 'bg-cyan-500/20 text-cyan-300 border border-cyan-500/30',
    desc: '针对太古矿石与万灵圣药锁定远期交割价，实现商贸企业 100% 风险套保。',
    financialTool: '30 天远期汇率锁 / 虚空看跌期权',
    marketFunction: '锁定生产成本 / 规避战乱溢价'
  },
  {
    id: 'aml_shield',
    name: '黑市地下钱庄洗钱审计盾',
    icon: '🛡️',
    typeTag: '反洗钱审计',
    tagClass: 'bg-purple-500/20 text-purple-300 border border-purple-500/30',
    desc: '高维追踪异常大额资金流向，阻断虚空伪钞与黑市投机洗钱，保障合法私有资产。',
    financialTool: 'Merkle 链上穿透追踪 / 伪币拦截网',
    marketFunction: '资产合法证明 / 100% 兑付刚兑'
  }
]

const inflationRateBasisPct = ref(3.2)
const tradeTurnoverDays = ref(7)
const stabilizationFundMlnGil = ref(150)
const futuresHedgeCoveragePct = ref(85)

const enableZeroTariffPact = ref(true)
const enableExtremeVolatilityCircuitBreaker = ref(true)
const enableTailExchangeGreenChannel = ref(true)

const isEquilibriumSimulating = ref(false)
const equilibriumSimProgress = ref(0)
const equilibriumSimStep = ref('')
const equilibriumLogs = ref<string[]>([])

const cpiStabilityIndexPct = computed(() => {
  let val = 95.0 - Math.abs(inflationRateBasisPct.value - 3.0) * 0.45 + (futuresHedgeCoveragePct.value / 100) * 4.2
  return Math.min(99.9, parseFloat(val.toFixed(1)))
})

const dailyTradeThroughputGil = computed(() => {
  let base = 48000000 + (30 - tradeTurnoverDays.value) * 1200000 + stabilizationFundMlnGil.value * 50000
  if (enableZeroTariffPact.value) base *= 1.25
  return Math.round(base)
})

const marketLiquidityHealthPct = computed(() => {
  let pct = 82.0 + (stabilizationFundMlnGil.value / 500) * 13.0
  if (enableExtremeVolatilityCircuitBreaker.value) pct += 4.5
  return Math.min(99.8, parseFloat(pct.toFixed(1)))
})

const equilibriumTierBadge = computed(() => {
  if (cpiStabilityIndexPct.value > 97 && marketLiquidityHealthPct.value > 96) return 'EX·全域跨界大商会至尊金冠'
  if (cpiStabilityIndexPct.value > 93) return 'SSS·太古以太中央银行宗师'
  if (cpiStabilityIndexPct.value > 88) return 'SS·高阶城邦自贸同盟盟主'
  return 'S·标准商业金融行会'
})

const selectEquilibriumArchetype = (id: string) => {
  selectedEquilibriumArchetype.value = id
  const target = equilibriumArchetypes.find(a => a.id === id)
  if (target) {
    message.info(`已切入宏观金融模式：${target.name}（${target.typeTag}）`)
  }
}

const resetEquilibriumDefaults = () => {
  stopEquilibriumSimulation()
  inflationRateBasisPct.value = 3.2
  tradeTurnoverDays.value = 7
  stabilizationFundMlnGil.value = 150
  futuresHedgeCoveragePct.value = 85
  enableZeroTariffPact.value = true
  enableExtremeVolatilityCircuitBreaker.value = true
  enableTailExchangeGreenChannel.value = true
  message.success('已恢复全域经济宏观平抑基准参数！')
}

const runGlobalEquilibriumSimulation = () => {
  if (isEquilibriumSimulating.value) return
  isEquilibriumSimulating.value = true
  equilibriumSimProgress.value = 0
  equilibriumLogs.value = []

  const steps = [
    { p: 20, step: '采集全境五阶商业城邦贸易物价指数 (CPI)...', log: '物价指数基准锁定：通胀率 ' + inflationRateBasisPct.value + '%，处于温和增长区间。' },
    { p: 45, step: '启动城邦商会零关税大篷车物流与清算枢纽...', log: '跨界免税协定生效，日均物流流速达成 ' + dailyTradeThroughputGil.value.toLocaleString() + ' G。' },
    { p: 70, step: '注入央行 1.5 亿平准基金并建立 ±10% 熔断冷冻保护...', log: '逆周期蓄水池就绪，市场流动性健康度达到 ' + marketLiquidityHealthPct.value + '%。' },
    { p: 90, step: '激活以太期货套保覆盖与极罕尾巴自由汇兑绿通...', log: '套期保值覆盖率 ' + futuresHedgeCoveragePct.value + '%，物价稳定指数突破 ' + cpiStabilityIndexPct.value + '%。' },
    { p: 100, step: '经济金融沙盘推演收敛，金牌认证证书签发！', log: `稳定指数: ${cpiStabilityIndexPct.value}%，日均流速: ${dailyTradeThroughputGil.value.toLocaleString()} G，认证: ${equilibriumTierBadge.value}。` }
  ]

  let idx = 0
  pageInterval('equilibrium', stop => {
    if (idx < steps.length) {
      equilibriumSimProgress.value = steps[idx].p
      equilibriumSimStep.value = steps[idx].step
      equilibriumLogs.value.push(steps[idx].log)
      idx++
    } else {
      stop()
      isEquilibriumSimulating.value = false
      message.success('太古全域经济平抑沙盘推演圆满完成！')
    }
  }, 250)
}

const exportEquilibriumCert = () => {
  const cert = {
    standard: 'GODOT-4.6-LTS-GLOBAL-ECONOMY-SPEC',
    version: 'v2.2.326',
    timestamp: new Date().toISOString(),
    archetype: selectedEquilibriumArchetype.value,
    inflation_basis_pct: inflationRateBasisPct.value,
    turnover_days: tradeTurnoverDays.value,
    stabilization_fund_mln: stabilizationFundMlnGil.value,
    futures_hedge_pct: futuresHedgeCoveragePct.value,
    zero_tariff: enableZeroTariffPact.value,
    circuit_breaker: enableExtremeVolatilityCircuitBreaker.value,
    tail_green_channel: enableTailExchangeGreenChannel.value,
    cpi_stability_pct: cpiStabilityIndexPct.value,
    trade_throughput_gil: dailyTradeThroughputGil.value,
    liquidity_health_pct: marketLiquidityHealthPct.value,
    tier: equilibriumTierBadge.value,
    cert_sha256: '6b7c8d9e0f1a23456789abcdef0123456789abcdef0123456789abcdef326a'
  }
  const blob = new Blob([JSON.stringify(cert, null, 2)], { type: 'application/json' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `global_economy_equilibrium_cert_${Date.now()}.json`
  a.click()
  URL.revokeObjectURL(url)
  message.success('已导出全域经济平抑方案认证证书！')
}

const activeEquilibriumScriptTab = ref<'market' | 'logistics' | 'circuit_breaker'>('market')

const equilibriumScriptCodes = {
  market: `class_name GlobalMarketEquilibriumEngine
extends RefCounted

## 罪终幻想之太阳的毁灭 - 全域物价宏观均衡与通胀调控引擎
## 文件路径: res://scripts/economy/global_market_equilibrium_engine.gd
## 引擎版本: Godot Engine 4.6 LTS

signal cpi_index_updated(cpi_stability: float, total_liquidity: int)

static func evaluate_market_cpi(inflation_rate: float, hedge_pct: float) -> Dictionary:
    var stability: float = 95.0 - absf(inflation_rate - 3.0) * 0.45 + (hedge_pct / 100.0) * 4.2
    return {
        "stability_index": clampf(stability, 60.0, 99.9),
        "is_deflation": inflation_rate < 0.0,
        "status": "MARKET_EQUILIBRIUM_HEALTHY"
    }
`,

  logistics: `class_name MerchantGuildLogisticsHub
extends RefCounted

## 罪终幻想之太阳的毁灭 - 跨界商会物流周转与免税清算中心
## 文件路径: res://scripts/economy/merchant_guild_logistics_hub.gd
## 引擎版本: Godot Engine 4.6 LTS

static func dispatch_cargo_caravan(days: int, zero_tariff: bool) -> Dictionary:
    var efficiency_multiplier: float = 1.0 + (30.0 - float(days)) / 30.0 * 0.35
    if zero_tariff:
        efficiency_multiplier *= 1.25
        
    return {
        "turnover_speed": days,
        "efficiency_multiplier": efficiency_multiplier,
        "loss_rate": 0.0 if zero_tariff else 0.05
    }
`,

  circuit_breaker: `class_name MacroVolatilityCircuitBreaker
extends RefCounted

## 罪终幻想之太阳的毁灭 - 极端波动日内熔断与平准基金干预器
## 文件路径: res://scripts/economy/macro_volatility_circuit_breaker.gd
## 引擎版本: Godot Engine 4.6 LTS

static func check_circuit_breaker(price_delta_pct: float, threshold: float = 10.0) -> Dictionary:
    var triggered: bool = absf(price_delta_pct) >= threshold
    return {
        "breaker_triggered": triggered,
        "freeze_duration_minutes": 30 if triggered else 0,
        "auto_fund_injection": 50000000 if triggered else 0
    }
`
}

const currentEquilibriumScriptCode = computed(() => {
  return equilibriumScriptCodes[activeEquilibriumScriptTab.value]
})

const copyEquilibriumScript = () => {
  const tab = activeEquilibriumScriptTab.value
  return copyWithFeedback('equilibrium', currentEquilibriumScriptCode.value, '已复制 Godot 4.6 LTS 宏观金融源码到剪贴板！', () => tab === activeEquilibriumScriptTab.value)
}

const scrollToVol05Vol16Studio = () => {
  const el = document.getElementById('vol05-vol16-contract-studio')
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

const activeTablets = reactive<Record<'pyramid' | 'island_shrine' | 'great_trench' | 'istory_falls', boolean>>({
  pyramid: true,
  island_shrine: true,
  great_trench: true,
  istory_falls: false
})

const tabletConfigs = [
  { key: 'pyramid' as const, name: '1.金字塔石板', credit: 3 },
  { key: 'island_shrine' as const, name: '2.孤岛神殿石板', credit: 3 },
  { key: 'great_trench' as const, name: '3.大海沟石板', credit: 3 },
  { key: 'istory_falls' as const, name: '4.伊斯托利石板', credit: 2 }
]

const tab16Bound = ref(false)
const tab16Receipt = ref<Record<string, boolean>>({})
const tab16Msg = ref('')
const tab16Earned = computed(() => tabletConfigs.reduce((sum, tab) => sum + (tab16Receipt.value[tab.key] ? tab.credit : 0), 0))
function tab16Submit(key: string) {
  const tab = tabletConfigs.find(t => t.key === key)
  if (!tab) return
  if (!tab16Bound.value) { tab16Msg.value = tab.name + '：provider 未绑定，显示未开放，不授凭据'; return }
  if (tab16Receipt.value[key]) { tab16Msg.value = tab.name + '：重复提交，额度不增，仍为 ' + tab16Earned.value; return }
  tab16Receipt.value = { ...tab16Receipt.value, [key]: true }
  tab16Msg.value = tab.name + '：首次提交，增加 ' + tab.credit + ' 额度，已获额度 ' + tab16Earned.value
}
function tab16Reset() { tab16Receipt.value = {}; tab16Msg.value = '' }

const unsealedClaimedCount = ref(6)

const earnedTabletCredits = computed(() => {
  return tabletConfigs.reduce((sum, t) => sum + (activeTablets[t.key] ? t.credit : 0), 0)
})

const isUnsealSchemaValid = computed(() => {
  return unsealedClaimedCount.value <= earnedTabletCredits.value
})

const idRange = (from: number, to: number) => Array.from({ length: to - from + 1 }, (_, i) => from + i)

const legendaryCategories = [
  { title: '已确认旧来源保留', ids: [2077, 2079, 2086], deferredCount: 0, rule: '阿波罗之琴(琴圣)、赫尔墨斯靴(30,000G+鬼宫)、村正(鬼宫5F单次宝箱)' },
  { title: '封印祭坛新神兵', ids: idRange(2100, 2110), deferredCount: 0, rule: '四石板额度 3/3/3/2；阿波罗石台仅作琴圣说明不扣点' },
  { title: '极罕尾巴专属兑换', ids: idRange(2113, 2119), deferredCount: 0, rule: '粉/灰/红/金/蓝/黄/绿 1尾→1件；银尾仅显示村正鬼宫5F只读线索' },
  // VOL.16 §11 / LEG-PORTAL-01: 2 relics + 5 exclusives + 1 deferred 护身符 = 8; four cards sum to 29
  { title: '主角专属与终极遗物', ids: [...idRange(2111, 2112), ...idRange(2120, 2124)], deferredCount: 1, rule: 'Ribbon/Genji 与五主角试炼专属（按已收录编号计件）；英雄护身符暂缓、未收录编号' }
].map((cat) => {
  const runs: number[][] = []
  for (const id of cat.ids) {
    const last = runs[runs.length - 1]
    if (last && id === last[last.length - 1] + 1) last.push(id)
    else runs.push([id])
  }
  const range = runs
    .map((run) => (run.length === 1 ? String(run[0]) : run[0] + ' .. ' + run[run.length - 1]))
    .join(' / ')
  return { ...cat, count: cat.ids.length + (cat.deferredCount || 0), range }
})

const sealedAltarCategory = legendaryCategories[1]

const vol05ShopShelves = [
  { tier: 'Tier 1', place: '新手村 / 宁静村', goods: '短剑、青铜铠甲、回复药、解毒草、1阶白黑魔法（火球、小治疗）' },
  { tier: 'Tier 2', place: '海港 / 沃鲁斯城', goods: '秘银剑、铁盾、羽毛帽、以太、凤凰尾羽、2阶魔法（冰冻、加速）' },
  { tier: 'Tier 3', place: '蒸汽城堡 / 卡尔纳克', goods: '冰之剑、火之杖、轻量甲、闪避斗篷、3阶魔法（核爆前置、电击）' },
  { tier: 'Tier 4', place: '帝国都市 / 穆亚森林', goods: '珊瑚之剑、钻石锁子甲、反射之环、万灵药、4阶中级魔法' },
  { tier: 'Tier 5', place: '幻影隐秘之村禁忌黑市', goods: '源氏系列、魔术师之帽、风魔手里剑、5～6阶黑白魔法、至圣神圣与至暗核爆' },
]

const gilTossLevel = ref(80)
const gilTossTargets = ref(3)
const gilTossWallet = ref(5000)
const shopSamplePrice = ref(45000)

// VOL.05 §5.3 / ECO-AC-02 sell gate + unpriced avg buyback (portal only)
const ecoSellSamples = [
  { key: 'normal', label: '普通可售装备 (标价品)' },
  { key: 'star4', label: '★4 稀有可售装备' },
  { key: 'key', label: '关键道具' },
  { key: 'sealed', label: '封印神兵 2105' },
  { key: 'exclusive', label: '主角专属 2121' }
]
const ecoSellSample = ref('normal')
const ecoSellConfirmOpen = ref(false)
const ecoUnpricedAvg = ref(8000)
const ecoSellVerdict = computed(() => {
  const k = ecoSellSample.value
  if (k === 'key') return { ok: false, needsConfirm: false, msg: '禁售：关键道具不得出现在出售列表' }
  if (k === 'sealed') return { ok: false, needsConfirm: false, msg: '禁售：十二封印神兵区间 2100..2110' }
  if (k === 'exclusive') return { ok: false, needsConfirm: false, msg: '禁售：五大专属神兵区间 2120..2124' }
  if (k === 'star4') return { ok: true, needsConfirm: true, msg: '可售，但 ★4 以上需二次弹窗确认' }
  return { ok: true, needsConfirm: false, msg: '可售：按 floor(购入价 × 0.5) 回购，无需 ★4 弹窗' }
})

const gilTossSpent = computed(() => gilTossLevel.value * 50)
const gilTossCanCast = computed(() => gilTossWallet.value >= gilTossSpent.value)
const gilTossDamagePerTarget = computed(() => {
  if (!gilTossCanCast.value) return 0
  return Math.min(9999, Math.floor(gilTossSpent.value / gilTossTargets.value))
})

// VOL.05 §5.2 BaseGold tiers + 招财猫 non-stacking demo (portal display only)
const baseGoldTiers = [
  { zone: '序章平原', danger: '1', baseGold: '18', expected: '≈ 20' },
  { zone: '第一世界中期', danger: '5', baseGold: '80', expected: '120' },
  { zone: '第二世界', danger: '10', baseGold: '250', expected: '500' },
  { zone: '第三世界后期', danger: '15', baseGold: '800', expected: '2,000' },
  { zone: '虚无 / EX 迷宫', danger: '20 ~ 30', baseGold: '2,000 ~ 2,500', expected: '6,000 ~ 10,000' }
]

const manekiCount = ref(0)
const manekiMultiplier = computed(() => (manekiCount.value >= 1 ? 2.0 : 1.0))
const manekiStackNote = computed(() =>
  manekiCount.value <= 1
    ? (manekiCount.value === 0 ? '无招财猫 → ×1.0' : '1 件招财猫 → ×2.0')
    : `${manekiCount.value} 件仍为 ×2.0（不叠加）`
)


const stopFinanceSimulation = () => {
  cancelPageTimers('finance')
  isFinanceSimulating.value = false
}
const stopPrimalSimulation = () => {
  cancelPageTimers('primal')
  isSimulatingPrimalAuction.value = false
}
const stopEquilibriumSimulation = () => {
  cancelPageTimers('equilibrium')
  isEquilibriumSimulating.value = false
}
watch(activeCodeTab, () => markCopyFeedback('godot', false), { flush: 'sync' })
watch(activePrimalCodeTab, () => markCopyFeedback('primal', false), { flush: 'sync' })
watch(activeEquilibriumScriptTab, () => markCopyFeedback('equilibrium', false), { flush: 'sync' })

let ecoSellTrigger: HTMLElement | null = null
const openEcoSellConfirm = async (event: MouseEvent) => {
  if (ecoSellConfirmOpen.value) return
  ecoSellConfirmOpen.value = ecoSellVerdict.value.needsConfirm
  if (!ecoSellConfirmOpen.value) return
  ecoSellTrigger = event.currentTarget as HTMLElement
  await nextTick()
  if (!pageDisposed && ecoSellConfirmOpen.value) document.getElementById('economy-sell-cancel')?.focus()
}
const closeEcoSellConfirm = async () => {
  if (!ecoSellConfirmOpen.value) return
  ecoSellConfirmOpen.value = false
  await nextTick()
  if (!pageDisposed && ecoSellTrigger?.isConnected) ecoSellTrigger.focus({ preventScroll: true })
  ecoSellTrigger = null
}
const handleEcoSellKeydown = (event: KeyboardEvent) => {
  if (!ecoSellConfirmOpen.value) return
  if (event.key === 'Escape') {
    event.preventDefault()
    event.stopPropagation()
    void closeEcoSellConfirm()
    return
  }
  if (event.key !== 'Tab') return
  const dialog = document.querySelector<HTMLElement>('.eco-sell-dialog')
  if (!dialog) return
  const buttons = [...dialog.querySelectorAll<HTMLButtonElement>('button:not(:disabled)')]
  if (!buttons.length) {
    event.preventDefault()
    dialog.focus()
    return
  }
  const first = buttons[0]
  const last = buttons[buttons.length - 1]
  const outside = !buttons.includes(document.activeElement as HTMLButtonElement)
  if (event.shiftKey && (document.activeElement === first || outside)) {
    event.preventDefault()
    last.focus()
  } else if (!event.shiftKey && (document.activeElement === last || outside)) {
    event.preventDefault()
    first.focus()
  }
}
const keepEcoSellFocus = (event: FocusEvent) => {
  if (!ecoSellConfirmOpen.value) return
  const dialog = document.querySelector<HTMLElement>('.eco-sell-dialog')
  if (dialog && event.target instanceof Node && !dialog.contains(event.target)) {
    document.getElementById('economy-sell-cancel')?.focus({ preventScroll: true })
  }
}
const removeEcoSellListeners = () => {
  document.removeEventListener('keydown', handleEcoSellKeydown, true)
  document.removeEventListener('focusin', keepEcoSellFocus)
}
watch(ecoSellConfirmOpen, open => {
  removeEcoSellListeners()
  if (open && !pageDisposed) {
    document.addEventListener('keydown', handleEcoSellKeydown, true)
    document.addEventListener('focusin', keepEcoSellFocus)
  }
}, { flush: 'sync' })
onBeforeUnmount(() => {
  removeEcoSellListeners()
  ecoSellTrigger = null
})
watch(ecoSellSample, () => { ecoSellConfirmOpen.value = false })
</script>

<style scoped>
.text-glow-amber {
  text-shadow: 0 0 12px rgba(245, 158, 11, 0.4);
}

/* 移动端：工坊操作按钮行（重置 / 推演 / 导出方案证书等）允许换行，避免按钮被裁到视口右侧 */
@media (max-width: 640px) {
  .studio-action-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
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

/* 平板/窄桌面（640~1680px，含 sm:flex-row 断点边界 640px）：Godot 源码页签条与「复制代码/复制源码」
   超出卡片被裁到视口/卡片右侧；让页签条收缩并在内部横向滚动，必要时换行。≥1681px（含 1920px）保持不变 */
@media (min-width: 640px) and (max-width: 1680px) {
  .economy-page .flex-wrap:has(> .src-tabs-strip) {
    max-width: 100%;
    min-width: 0;
  }
  .economy-page .flex-col:has(> .src-tabs-row) {
    flex-wrap: wrap;
  }
  .economy-page .src-tabs-row {
    flex-wrap: wrap;
    max-width: 100%;
    min-width: 0;
  }
  .economy-page .src-tabs-row > .n-button {
    flex-shrink: 0;
  }
  .economy-page .src-tabs-strip {
    max-width: 100%;
    min-width: 0;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
  }
  .economy-page .src-tabs-strip > button {
    flex-shrink: 0;
    white-space: nowrap;
  }
  .economy-page .flex-wrap:has(> .src-tabs-strip) ~ .n-button {
    flex-shrink: 0;
  }
}

/* 1024px 起三栏布局把尾巴觉醒位阶和认证评级挤窄，「太古超越 MAX」「SSS·太古以太中央银行宗师」被 truncate 截成省略号；允许换行完整显示 */
.eco-full-name {
  white-space: normal;
  overflow: visible;
  text-overflow: clip;
}
/* 1024–1099px 三栏下拍卖标的按钮只差一点宽度，「诸神黄昏附魔石」「圣灵药太古秘卷」被截成省略号；这一档略缩小字号，保持单行完整显示 */
@media (min-width: 1024px) and (max-width: 1099px) {
  .eco-lot-name {
    font-size: 11px;
    white-space: nowrap;
    overflow: visible;
    text-overflow: clip;
  }
}

/* 次级源码展台（3 Tabs）：左侧「GODOT 4.6 LTS」徽标与标题同一行，窄屏下徽标被挤成两行、标题逐字折行；
   ≤639px 徽标与标题改为上下排列，徽标保持单行。640–1279px 标题组与右侧页签同一行时互相挤压，改为上下排列，页签行允许换行 */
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


/* 1024px 起三栏布局下拍品详情视窗较窄，详情标题「诸神之黄昏破限附魔石」「圣灵药太古配方秘卷」被右侧分类/稀有度挤掉，末尾单字落到下一行；
   标题不收缩、不拆字，放不下时右侧分类整体换到下一行 */
.eco-detail-head {
  flex-wrap: wrap;
  gap: 0.25rem 0.5rem;
}
.eco-detail-title {
  flex: 0 0 auto;
  width: max-content;
  max-width: 100%;
}

@media (max-width: 640px) {
  .economy-page :deep(.n-tag) {
    max-width: 100%;
    height: auto;
    min-height: 24px;
    padding: 4px 10px;
    line-height: 1.35;
    white-space: normal;
  }
  .economy-page :deep(.n-tag.n-tag--round) {
    border-radius: 12px;
  }
  .economy-page :deep(.n-tag__content) {
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
    overflow-wrap: anywhere;
    line-height: 1.35;
  }
}

@media (prefers-color-scheme: light) {
  .economy-page .eco-telemetry-rose { color: #9f1239 !important; -webkit-text-fill-color: #9f1239 !important; }
  .economy-page .eco-telemetry-amber { color: #92400e !important; -webkit-text-fill-color: #92400e !important; }
  .economy-page .eco-telemetry-cyan { color: #155e75 !important; -webkit-text-fill-color: #155e75 !important; }
  .economy-page .eco-telemetry-purple { color: #6b21a8 !important; -webkit-text-fill-color: #6b21a8 !important; }
}
@media (prefers-color-scheme: dark) {
  .economy-page .eco-telemetry-purple { color: #d8b4fe !important; -webkit-text-fill-color: #d8b4fe !important; }
  .economy-page .eco-telemetry-rose { color: #fda4af !important; -webkit-text-fill-color: #fda4af !important; }
}

/* 页面与栅格限制在主内容栏内，页签和筛选栏空间不足时自动换行 */
.economy-page {
  width: 100%;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
  overflow-wrap: break-word;
}
.economy-page > *,
.economy-page .grid,
.economy-page .grid > * {
  min-width: 0;
  max-width: 100%;
  box-sizing: border-box;
}
.economy-page h1,
.economy-page h2,
.economy-page h3 {
  overflow-wrap: anywhere;
}
.economy-page .audit-wrap-row {
  flex-wrap: wrap;
  min-width: 0;
  max-width: 100%;
  gap: 0.5rem;
}
.economy-page .audit-tab-bar {
  flex-wrap: wrap;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
  padding: 3px;
}
.economy-page .audit-tab-bar > button {
  max-width: 100%;
  min-width: 0;
  white-space: normal;
  overflow-wrap: anywhere;
}
.economy-page code,
.economy-page .n-tag {
  overflow-wrap: anywhere;
}
.economy-page :deep(.n-tag) {
  max-width: 100%;
  height: auto;
  min-height: 22px;
}
.economy-page :deep(.n-tag__content) {
  white-space: normal;
  overflow-wrap: anywhere;
}
.economy-page pre,
.economy-page [role="region"][tabindex="0"] {
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
  overflow-wrap: normal;
}
.economy-page .overflow-x-auto,
.economy-page .audit-formula {
  max-width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
}
.economy-page .audit-formula > div,
.economy-page div.audit-formula {
  white-space: pre;
}
.economy-page table {
  min-width: max(100%, 480px);
}
.economy-page select,
.economy-page input {
  max-width: 100%;
}
.economy-page svg {
  max-width: 100%;
  height: auto;
}

/* 输入控件边界：亮暗模式下保持可辨识 */
.economy-page select,
.economy-page input:not([type="checkbox"]):not([type="range"]) {
  border-color: #94a3b8;
}
@media (prefers-color-scheme: light) {
  .economy-page select,
  .economy-page input:not([type="checkbox"]):not([type="range"]) {
    border-color: #64748b;
  }
}

@media (max-width: 639px) {
  .economy-page .header-card {
    padding: 1rem;
  }
  .economy-page :deep(.n-button) {
    max-width: 100%;
    height: auto;
    min-height: 24px;
    white-space: normal;
  }
  .economy-page :deep(.n-button__content) {
    white-space: normal;
    overflow-wrap: anywhere;
  }
  .economy-page .audit-wrap-row {
    flex-shrink: 1;
    width: 100%;
  }
}

/* 键盘焦点：亮色与暗色模式均保持清晰轮廓 */
.economy-page a[href]:focus-visible,
.economy-page button:focus-visible,
.economy-page select:focus-visible,
.economy-page input:focus-visible,
.economy-page textarea:focus-visible,
.economy-page summary:focus-visible,
.economy-page [tabindex="0"]:focus-visible,
.economy-page :deep(.n-button:focus-visible),
.economy-page :deep(.n-switch[role="switch"]:focus-visible),
.economy-page :deep(.n-slider-handle:focus-visible),
.economy-page :deep(.n-base-selection-label:focus-visible),
.eco-sell-dialog button:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
@media (prefers-color-scheme: light) {
  .economy-page a[href]:focus-visible,
  .economy-page button:focus-visible,
  .economy-page select:focus-visible,
  .economy-page input:focus-visible,
  .economy-page textarea:focus-visible,
  .economy-page summary:focus-visible,
  .economy-page [tabindex="0"]:focus-visible,
  .economy-page :deep(.n-button:focus-visible),
  .economy-page :deep(.n-switch[role="switch"]:focus-visible),
  .economy-page :deep(.n-slider-handle:focus-visible),
  .economy-page :deep(.n-base-selection-label:focus-visible),
  .eco-sell-dialog button:focus-visible {
  outline-color: #1d4ed8;
}
}
.economy-page [role="region"][tabindex="0"]:focus-visible {
  outline-offset: -2px;
}

@media (prefers-reduced-motion: reduce) {
  .economy-page,
  .economy-page *,
  .economy-page :deep(*) {
    animation: none !important;
    transition: none !important;
  }
}

/* 尾巴卡片：选择按钮与素材操作按钮分离，保留原有卡片外观 */
.economy-page .eco-tail-select {
  display: block;
  width: 100%;
  min-width: 0;
  margin: 0;
  padding: 0;
  border: 0;
  border-radius: 0.5rem;
  background: transparent;
  color: inherit;
  font: inherit;
  text-align: left;
  cursor: pointer;
  overflow-wrap: anywhere;
}
@media (max-width: 639px) {
  .economy-page .eco-lot-name {
    white-space: normal;
    overflow: visible;
    text-overflow: clip;
    overflow-wrap: anywhere;
  }
}
.economy-page .eco-lot-name > span {
  min-width: 0;
  overflow-wrap: anywhere;
}

/* 出售二次确认：传送到 body，居中并限制在视口内 */
.eco-sell-overlay {
  position: fixed;
  inset: 0;
  z-index: 10000;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 12px;
  box-sizing: border-box;
  overflow-y: auto;
  background: rgba(2, 6, 23, 0.72);
}
.eco-sell-dialog {
  position: relative;
  z-index: 10001;
  width: min(100%, 420px);
  max-height: calc(100dvh - 24px);
  margin: auto;
  overflow-y: auto;
  box-sizing: border-box;
  overflow-wrap: anywhere;
  background-color: #0f172a;
  color: #e2e8f0;
}
@media (prefers-color-scheme: light) {
  .eco-sell-dialog {
    background-color: #ffffff;
    color: #1e293b;
  }
  .eco-sell-dialog #economy-sell-dialog-title {
    color: #92400e;
    -webkit-text-fill-color: #92400e;
  }
  .eco-sell-dialog #economy-sell-dialog-description {
    color: #334155;
    -webkit-text-fill-color: #334155;
  }
  .eco-sell-dialog #economy-sell-cancel {
    background-color: #e2e8f0;
    color: #1e293b;
    -webkit-text-fill-color: #1e293b;
  }
}

/* 标题与徽标并排时允许自然换行，避免标题和徽标被挤窄 */
.economy-page .flex:has(> h1):has(> :nth-child(2)),
.economy-page .flex:has(> h2):has(> :nth-child(2)),
.economy-page .flex:has(> h3):has(> :nth-child(2)) {
  flex-wrap: wrap;
}

/* 本轮审计：交互状态对比度、占位文字与键盘焦点 */
.economy-page :deep(.n-button:not(.n-button--disabled):active:focus-visible),
.economy-page :deep(a.n-button:focus-visible),
.economy-page :deep(.n-base-clear__clear:focus-visible) {
  outline: 2px solid #22d3ee;
  outline-offset: 2px;
}
.economy-page .overflow-x-auto:focus-visible,
.economy-page .overflow-y-auto:focus-visible {
  outline: 2px solid #22d3ee;
  outline-offset: -2px;
}

@media (prefers-color-scheme: light) {
  .economy-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .economy-page :deep(.n-button.n-button--warning-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #451a03 !important;
    -webkit-text-fill-color: #451a03 !important;
  }
  .economy-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within)),
  .economy-page :deep(.n-button.n-button--error-type:not(.n-button--disabled):is(.n-button--secondary, .n-button--tertiary):is(:hover, :active, :focus-within) *) {
    color: #4c0519 !important;
    -webkit-text-fill-color: #4c0519 !important;
  }
  .economy-page .godot-notice-link:hover,
  .economy-page .godot-notice-link:active {
    background-color: #e2e8f0 !important;
    color: #0f172a !important;
    -webkit-text-fill-color: #0f172a !important;
  }
  .economy-page :deep(.n-input .n-input__placeholder),
  .economy-page :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #475569 !important;
    -webkit-text-fill-color: #475569 !important;
    opacity: 1;
  }
  .economy-page input::placeholder,
  .economy-page textarea::placeholder {
    color: #475569 !important;
    opacity: 1;
  }
  .economy-page :deep(.n-button:not(.n-button--disabled):active:focus-visible),
  .economy-page :deep(a.n-button:focus-visible),
  .economy-page :deep(.n-base-clear__clear:focus-visible),
  .economy-page .overflow-x-auto:focus-visible,
  .economy-page .overflow-y-auto:focus-visible {
    outline-color: #1d4ed8;
  }

  .economy-page .audit-reset-btn {
    background: #f1f5f9;
    border-color: #64748b;
    color: #075985;
    -webkit-text-fill-color: #075985;
  }
  .economy-page .audit-reset-btn:hover,
  .economy-page .audit-reset-btn:active {
    background: #e0f2fe;
    border-color: #0369a1;
    color: #0c4a6e;
    -webkit-text-fill-color: #0c4a6e;
  }
  .economy-page .audit-search {
    background: #ffffff;
    color: #0f172a;
    border-color: #64748b;
  }
}

@media (prefers-color-scheme: dark) {
  .economy-page :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active),
  .economy-page :deep(.n-button.n-button--primary-type:not(.n-button--disabled):not(.n-button--secondary):not(.n-button--tertiary):active *) {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
  }
  .economy-page :deep(.n-input .n-input__placeholder),
  .economy-page :deep(.n-base-selection .n-base-selection-placeholder) {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
    opacity: 1;
  }
  .economy-page input::placeholder,
  .economy-page textarea::placeholder {
    color: #cbd5e1 !important;
    opacity: 1;
  }
}

.economy-page .audit-reset-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  max-width: 100%;
  padding: 0.25rem 0.625rem;
  border: 1px solid #94a3b8;
  border-radius: 0.375rem;
  background: #1e293b;
  color: #a5f3fc;
  font-size: 11px;
  line-height: 1.5;
  font-weight: 600;
  cursor: pointer;
  overflow-wrap: anywhere;
}
.economy-page .audit-reset-btn:hover,
.economy-page .audit-reset-btn:active {
  background: #164e63;
  color: #ecfeff;
  border-color: #67e8f9;
}
.economy-page .audit-search {
  width: 100%;
  min-width: 0;
  box-sizing: border-box;
  padding: 0.375rem 0.5rem;
  border: 1px solid #94a3b8;
  border-radius: 0.375rem;
  background: #0f172a;
  color: #f1f5f9;
  font-size: 12px;
}
.economy-page .audit-full-text {
  min-width: 0;
  max-width: 100%;
  display: block;
  white-space: normal;
  overflow: visible;
  text-overflow: clip;
  -webkit-line-clamp: unset;
  line-clamp: unset;
  overflow-wrap: anywhere;
}

.economy-page .eco-full-name { overflow-wrap: anywhere; max-width: 100%; }
.economy-page .eco-lot-name { white-space: normal; overflow: visible; text-overflow: clip; flex-wrap: wrap; }
.economy-page .eco-recipe-card { overflow-wrap: anywhere; }
.economy-page .eco-recipe-card--active { border-color: #22d3ee; }
.economy-page .eco-input-error { color: #fda4af; }
@media (max-width: 1023px) {
 .economy-page .flex:has(> label[for^="economy-"]):not(.flex-wrap),
 .economy-page div[class~="justify-between"]:has(> .n-switch) { flex-wrap: wrap; gap: 0.375rem; }
}
@media (prefers-color-scheme: light) {
 .economy-page .eco-recipe-card--active { border-color: #0369a1; box-shadow: inset 0 0 0 1px #0369a1; }
 .economy-page .eco-input-error { color: #9f1239 !important; -webkit-text-fill-color: #9f1239 !important; }
 .economy-page button.hover\:bg-slate-700:hover:not(:disabled) {
   background-color: #e2e8f0 !important;
   color: #0f172a !important;
   -webkit-text-fill-color: #0f172a !important;
 }
}
@media (prefers-color-scheme: dark) {
 .economy-page button.hover\:bg-slate-700:hover:not(:disabled) {
   background-color: #334155 !important;
   color: #ffffff !important;
   -webkit-text-fill-color: #ffffff !important;
 }
}
.eco-sell-dialog button:not(#economy-sell-cancel):hover,
.eco-sell-dialog button:not(#economy-sell-cancel):active {
 background-color: #6ee7b7 !important; color: #022c22 !important; -webkit-text-fill-color: #022c22 !important;
}
#economy-sell-cancel:hover, #economy-sell-cancel:active {
 background-color: #334155 !important; color: #ffffff !important; -webkit-text-fill-color: #ffffff !important;
}
@media (prefers-color-scheme: light) {
 #economy-sell-cancel:hover, #economy-sell-cancel:active {
   background-color: #cbd5e1 !important; color: #0f172a !important; -webkit-text-fill-color: #0f172a !important;
 }
}


@media (prefers-color-scheme: light) {
  html .economy-page .audit-reset-btn {
    background: #f1f5f9 !important;
    border-color: #64748b !important;
    color: #075985 !important;
    -webkit-text-fill-color: #075985 !important;
  }
  html .economy-page .audit-reset-btn:hover,
  html .economy-page .audit-reset-btn:active {
    background: #e0f2fe !important;
    border-color: #0369a1 !important;
    color: #0c4a6e !important;
    -webkit-text-fill-color: #0c4a6e !important;
  }
  html .economy-page .audit-search {
    background: #ffffff;
    color: #0f172a;
    border-color: #64748b;
  }
}
</style>
