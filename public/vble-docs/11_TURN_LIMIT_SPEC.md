# 11. 剧情首领战限回合决算、等级动态压制惩罚与宝箱怪三回合绝杀白皮书
# (Story Boss Turn Limit, Dynamic Overlevel Penalty & Chest Monster Three-Turn Execution Master Spec)

> **版本**：v1.0.0  
> **所属架构**：新世界规范矩阵 (`news-world/new-world/`)  
> **设计依据**：剧情 Boss 战强制回合限制体系、等级过高逆向回合递减算法（最低默认为 2 次，最高上限为 9999 次）、超时直接 Game Over 败北裁决，以及全域宝箱怪物统一定格 3 回合生死限时战工业级战斗规范。

---

## 1. 核心设计哲学与机制意图 (Design Philosophy)

为了彻底根除传统回合制 JRPG 中依靠全辅助套盾、极度苟活拖延回合、毫无操作张力的无脑磨血战术，本规范正式引入**“硬限回合生存与歼灭决算体系”**：

```mermaid
flowchart TD
    Encounter["切入战斗 (Encounter Start)"] --> CheckType{"遭遇战类型判定"}
    
    CheckType -->|剧情 Boss 战| StoryBoss["读取 Boss 基准推荐等级与基准回合数<br/>(最低保底 2 次，最多封顶 9999 次)"]
    StoryBoss --> CheckLevel{"玩家队伍平均等级 > 推荐等级?"}
    CheckLevel -->|是 (等级过高)| CalcReduction["应用逆向削减算法：<br/>回合上限 = max(2, 基准回合 - 等级差惩罚)"]
    CheckLevel -->|否 (平级/越级挑战)| KeepBase["保持完整基准回合数"]
    
    CheckType -->|宝箱怪物 (Chest Monster)| ChestMonster["无视等级差异：<br/>严格统一定格为 3 回合 (Exact 3 Turns)"]
    
    CalcReduction --> BattleLoop["进入战斗循环 (每回合末判定)"]
    KeepBase --> BattleLoop
    ChestMonster --> BattleLoop
    
    BattleLoop --> CheckVictory{"限制回合内全歼目标?"}
    CheckVictory -->|是| Victory["战斗胜利！获取战利品与剧情推进"]
    CheckVictory -->|否| TurnOver{"达到指定上限回合仍未击杀?"}
    TurnOver -->|是| DirectGameOver["【触发绝对败北裁决】<br/>首领狂暴清屏 / 宝箱放逐吞噬<br/>游戏直接失败结束 (Game Over)"]
```

---

## 2. 剧情 Boss 战限回合系统与等级压制削减算法 (Story Boss Turn Limits)

### 2.1 回合参数边界与保底约束
所有被标记为 `is_story_boss: true` 的遭遇战，系统强制赋予全局回合上限参数 $T_{\text{limit}}$：
- **绝对保底下限**：**最低默认为 2 回合**（$T_{\text{limit}} \ge 2$）。即无论等级高出多少，系统决不缩减至低于 2 次回合，保证玩家具备至少 1 轮整备与 1 轮爆发的操作空间。
- **绝对最高上限**：**最高封顶为 9999 回合**（$T_{\text{limit}} \le 9999$）。用于特定史诗持久战或漫长连战的大型首领设定。

### 2.2 等级过高逆向削减计算公式 (Overlevel Penalty Formula)

系统通过对比我方参战队伍的等级与当前剧情 Boss 的设计基准等级，动态修正可用回合数：

$$\Delta \text{Lv} = \max\left(0, \text{Party.AvgLevel} - \text{Boss.RecommendedLevel}\right)$$

$$T_{\text{limit}} = \operatorname{clamp}\left( T_{\text{base}} - \left\lfloor \frac{\Delta \text{Lv}}{k_{\text{step}}} \right\rfloor \times C_{\text{reduce}},\; 2,\; 9999 \right)$$

- **参数定义**：
  - $T_{\text{base}}$：Boss 的初始设计基准回合数（常规主线 Boss 基准范围通常为 $10 \sim 30$ 回合，极限制约战为 $5 \sim 8$ 回合）。
  - $\Delta \text{Lv}$：玩家队伍超出基准的等级差额。
  - $k_{\text{step}}$：等级梯度步长（默认设定为每超出 $3$ 级判定一个惩罚阶梯）。
  - $C_{\text{reduce}}$：每阶梯扣减回合数（默认每超出 1 个梯度扣减 $1 \sim 2$ 回合）。
  - $\operatorname{clamp}(\cdot, 2, 9999)$：硬性双端截断，确保**最低决不低于 2 次，最高决不超过 9999 次**。

#### 等级削减实例速查表（以某基准 Lv.20、初始 15 回合的 Boss 为例）：

| 玩家队伍平均等级 | 等级差 $\Delta \text{Lv}$ | 惩罚阶梯数 | 扣减回合 | 实际允许挑战回合 | 难度体验评估 |
|---|---|---|---|---|---|
| **Lv. 15 ~ 20** | 0 级（未超标） | 0 | 0 回合 | **15 回合** | 标准开荒，宽裕战术容错 |
| **Lv. 23** | +3 级 | 1 阶 | -2 回合 | **13 回合** | 适度压迫，要求提高输出效率 |
| **Lv. 29** | +9 级 | 3 阶 | -6 回合 | **9 回合** | 严重压迫，必须熟练运用属性弱点 |
| **Lv. 35** | +15 级 | 5 阶 | -10 回合 | **5 回合** | 极限速杀，严苛爆发检验 |
| **Lv. 50+ (极端碾压)**| +30 级及以上 | 10 阶+ | -20 回合 | **2 回合（触发硬保底）** | **绝对极限制约：最低保底 2 回合必须斩杀！** |

---

## 3. 全域宝箱怪物三回合绝杀规则 (Chest Monster 3-Turn Rule)

在全游戏所有迷宫、地穴与隐藏藏宝点中，所有通过打开宝箱所触发的怪物遭遇（包括但不限于：魔术宝箱怪 Mimic、潘多拉魔盒、封印宝箱守护巨兽等）：

### 3.1 统一固定 3 回合原则
- **无视等级修正**：宝箱怪物**不适用**等级递减公式，全域严格锁定**限制回合为 3 次**（$T_{\text{chest}} = 3$）。

> 官网限回合工坊对照见本卷 **§10**。普通迷宫宝箱怪的 3 回合锁没有单独推演，只有神龙硬核开关演示 §8.1 的强制 3 回合；二者不得混同。
- **设计初衷**：宝箱怪物是地下城探险中的突发高风险/高收益事件。开启宝箱代表玩家贪婪的博弈，必须在 3 回合内集中最强火力（二刀流、魔法剑爆发、风魔手里剑投掷、神圣核爆）完成速杀。

### 3.2 超时即死败北演出
- 如果战斗进入到第 4 回合初，场上仍有宝箱怪存活：
  1. 宝箱怪触发无法打断的优先行动：**【宝箱合拢·时空吞噬 (Chest Devour)】**。
  2. 宝箱大口张开释放黑暗漩涡，将全队瞬间吸入并彻底粉碎。
  3. **战斗系统立即跳过普通濒死与结算，游戏直接失败结束（Direct Game Over）**！

---

## 4. 超时判定与游戏失败裁决流程 (Timeout Game Over Resolution)

当剧情 Boss 战或宝箱怪战的回合计数递增超过限制上限时，触发系统终极制裁：

```mermaid
sequenceDiagram
    autonumber
    participant TM as TurnManager / Bars
    participant BS as BattleSceneRuntime
    participant BM as BattleModel
    participant UI as BattleUI / DefeatLayer

    Note over TM: 战斗回合结束结算 (_advance_round)
    TM->>BS: 回合数递增: current_round > max_allowed_turns
    alt 敌方仍有目标存活 (enemies_alive > 0)
        BS->>BS: 拦截常规指令输入 (_set_command_input_enabled(false))
        BS->>UI: 播放 Boss 狂暴清屏大招 / 宝箱吞噬全屏黑幕特写
        BS->>BM: 强制触发全队阵亡裁决 (force_party_wipe)
        BS->>UI: 弹出【全军覆没 / 任务失败】结算面板 (Game Over)
        UI->>BS: 终止战斗，返回主标题或读取最近存档
    else 敌方已全灭
        BS->>BS: 判定玩家在最后回合完成极限斩杀，正常进入胜利结算
    end
```

### 4.1 核心裁决铁律
1. **极限同局判定**：若在最后一回合（例如第 2 回合或第 3 回合）的最后一动中，玩家成功将 Boss/宝箱怪击杀，**判定为玩家压哨胜利**，正常获得全部经验与稀有掉落。
2. **绝对不可逃避性**：在限回合剧情 Boss 战与宝箱怪战斗中，全员指令菜单中的“逃跑”（Escape）指令被全局灰色禁用（Disabled），无法逃避时限惩罚。
3. **无免死护盾豁免**：超时触发的 Game Over 是剧情法则级别的败北，不被任何装备被动（如“天使之羽”免死一次）或白魔法“预言复活”（Reraise）抵消，全队强制判负。

---

## 5. UI/UX 视觉与警示规范 (Battle HUD & Presentation)

为了给玩家提供清晰的战场时间压力反馈，战斗界面必须实时呈现倒计时状态：

```
┌─────────────────────────────────────────────────────────────┐
│  [战斗主视口]                                               │
│                                                             │
│  ┌──────────────────────────────┐                           │
│  │ ⚡ 剧情首领决战             │                           │
│  │ 剩余回合：[ 02 / 05 ] (紧迫) │ <── 动态红金警示面板     │
│  └──────────────────────────────┘                           │
│                                                             │
│                                           [首领 Boss]       │
│                                                             │
│  [我方队员 1]  [我方队员 2]  [我方队员 3]  [我方队员 4]     │
└─────────────────────────────────────────────────────────────┘
```

1. **左上角回合指示器 (Round Indicator)**：
   - 常规战斗显示：“第 X 回合”。
   - 剧情 Boss 战显示：“决战剩余：`X` 回合 / 限制：`Y` 回合”。
   - 宝箱怪战显示：“宝箱吞噬倒计时：`X / 3` 回合”。
2. **临界色调渐变与警报**：
   - 剩余回合 $> 3$：字体为标准淡金黄色 (`#FFEAA0`)。
   - 剩余回合 $= 2$：字体变为橙红色发光 (`#FF7043`)，面板边框轻微脉冲缩放。
   - 剩余回合 $= 1$（最后一回合）：字体变为赤红色急促闪烁 (`#FF1744`)，伴随急促的心跳重音警报音效 (`sfx_heartbeat_alarm`)。
3. **入场开战横幅 (Encounter Banner)**：
   - 若检测到我方等级过高触发削减，战斗开场时弹出持续 2.5 秒的半透明暗红警告条：
     > ⚠️ **【战意压迫】队伍等级过高，首领警惕度提升！决战回合削减至 $T$ 回合！**

---

## 6. 系统架构伪代码设计参考 (Architecture Reference)

> *注：本节仅作为技术设计说明，供后续引擎接入参考，不直接修改现有工程脚本。*

```gdscript
# 战斗限回合决算器 (BattleTurnLimitResolver)
class_name BattleTurnLimitResolver
extends RefCounted

const CHEST_MONSTER_MAX_TURNS: int = 3
const STORY_BOSS_MIN_TURNS: int = 2
const STORY_BOSS_MAX_TURNS: int = 9999

# 计算当前遭遇战允许的最大回合数
static func calculate_max_turns(encounter_data: Dictionary, party_avg_level: int) -> int:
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
static func check_turn_limit_exceeded(current_round: int, max_turns: int, has_alive_enemies: bool) -> bool:
	if max_turns <= 0:
		return false
	# 当前回合已超出允许上限且敌方仍有存活
	return (current_round > max_turns) and has_alive_enemies
```

---

## 7. 验收测试用例矩阵 (QA Acceptance Criteria)

| 编号 | 测试场景 | 前置条件 | 预期决算结果 |
|---|---|---|---|
| **TC-01** | 标准平级剧情 Boss 战 | 队伍 Lv.20，Boss 推荐 Lv.20，基准 15 回合 | 允许挑战回合为 15 回合，界面正确显示剩余计数 |
| **TC-02** | 高等级压制剧情 Boss 战 | 队伍 Lv.35，Boss 推荐 Lv.20，基准 15 回合 | 触发等级惩罚（超 15 级扣 10 回合），实战限制为 5 回合 |
| **TC-03** | 极端超高等级保底测试 | 队伍 Lv.99，Boss 推荐 Lv.10，基准 15 回合 | 削减触发硬性保底，实际限制严格定格为 **2 回合** |
| **TC-04** | 剧情 Boss 超时判负测试 | 达到最大回合数后敌方 HP > 0 | 第 X+1 回合初直接判定败北，触发 Game Over 结算 |
| **TC-05** | 剧情 Boss 压哨绝杀测试 | 在最后回合的最后一动击杀 Boss | 判定玩家正常获胜，不触发 Game Over |
| **TC-06** | 全域宝箱怪物战测试 | 任意等级打开宝箱触发遭遇 | 限制回合严格显示为 3 回合，3 回合未击杀直接全队败北 |


---

## 8. 全域首领基准回合与推荐等级配置表（联动 VOL.03）

> 对齐 VOL.03 §7 与 `src/vble/config/bossTactics.ts` 的首领，下表规定各场首领战的推荐等级 $\text{RecommendedLevel}$、初始基准回合 $T_{\text{base}}$、阶梯步长 $k_{\text{step}}=3$ 与每阶扣减 $C_{\text{reduce}}=2$：

| 站点 ID | 首领名称 | 战斗类别 | 推荐等级 | 基准回合 $T_{\text{base}}$ | 触发 2 回合硬保底的队伍均等 | 特殊规则备注 |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `wing-raptor` | 翼手龙 | 剧情 Boss | 4 | 12 | Lv. 19+ | 闭翼回合同样计入总回合 |
| `siren` | 塞壬 | 剧情 Boss | 8 | 14 | Lv. 26+ | 生死形态切换不重置回合 |
| `magissa-forza` | 玛吉莎 & 弗鲁扎 | 剧情 Boss | 11 | 15 | Lv. 32+ | 弗鲁扎召唤入场共享同一回合池 |
| `liquid-flame` | 液态火焰 | 剧情 Boss | 18 | 15 | Lv. 39+ | 同时受卡尔纳克 10 分钟实表倒计时约束 |
| `archaeoavis` | 古代始祖龙 | 剧情 Boss | 28 | 22 | Lv. 58+ | 5 形态（含复活形态）共享 22 回合总池 |
| `amazon-leviathan-drake` | 远古翠绿羽蛇神 | 区域首领 | 34 | 18 | Lv. 58+ | 高空盘旋回合正常计次 |
| `gilgamesh` | 吉尔伽美什（6 战） | 剧情 Boss | 22 ~ 65 | 12 ~ 20 | 动态 +27 级 | 偷取源氏装备需在限回合内完成 |
| `bounty-a-king-chimera` | 强化奇美拉 | 酒馆悬赏 A | 45 | 16 | Lv. 66+ | 悬赏首领沿用剧情 Boss 递减公式 |
| `exdeath` | 艾克斯德斯 | 剧情 Boss | 42 | 24 | Lv. 75+ | 二阶段切换不重置回合 |
| `abyssal-kraken-cthulhu` | 深渊海怪·克拉肯 | 区域首领（远期） | 50 | 20 | Lv. 77+ | 清触手与本体共享回合池 |
| `cross-world-skeleton-king`| 冥界骨王·奥尔克斯 | 跨界首领 | 58 | 24 | Lv. 91+ | 三波骷髅近卫计入总回合 |
| `bounty-s-death-eye` | 死神之眼 | 酒馆悬赏 S | 62 | 18 | Lv. 86+ | 二周目限定 |
| `shinryu` | 神龙 (Shinryu) | **封印宝箱超神** | 75 | **3（宝箱怪规则） / 20（超神规则）** | — | **见 §8.1 裁定说明** |
| `omega` | 欧米茄 (Omega) | 隐藏超神 | 80 | 25 | Lv. 116+ | 巡逻遇敌，标记 `is_story_boss: true` |
| `cross-world-reaper-judge` | 深渊死神判官 | 跨界神级 | 85 | 30 | Lv. 127+ | 每 5 回合触发一次【天平倾斜】判定 |
| `neo-exdeath` | 新·艾克斯德斯 | 终焉主线 Boss | 90 | 40 | Lv. 147+ | 四部位全灭前共用 40 回合上限 |

### 8.1 特殊边界裁定：神龙（Shinryu）与卡尔纳克宝箱怪

1. **次元之隙「神龙」宝箱（`shinryu`）**：
   - 神龙虽盘踞于次元之隙宝箱中（HP 55,500），但属于 `T4 隐藏超越神级首领` 而非普通迷宫宝箱怪。
   - **区分配置**：普通迷宫宝箱怪标记 `is_chest_monster: true`（严格锁 3 回合）；神龙遭遇战标记 `is_story_boss: true, is_chest_monster: false`，适用基准 20 回合的超越首领规则（若开启「真·深渊硬核模式」可勾选强制 3 回合神龙速杀挑战）。
2. **卡尔纳克逃生战中的 15 处宝箱怪**：
   - 同时受 **3 回合宝箱吞噬上限** 与 **卡尔纳克 10 分钟全局倒计时（VOL.02 §2.2）** 双重约束，任一归零即刻触发 Game Over。

> 官网首领回合测算对照见本卷 **§10**。那是平均等级滑杆上的静态公式预览，不是战斗回合运行时，也不能写成 §7 用例已通过。

---

## 9. 回合计数定义与特殊技能边界规则 (Edge Cases)

| 边界场景 | 计数规则 |
| :--- | :--- |
| **队伍平均等级 `Party.AvgLevel` 计算** | 仅统计开战瞬间编入出战槽（最多 4 人）的所有成员（含开战即 K.O. 者），取算术平均后**向下取整**（`floor`）；战斗中饮用「龙之力」（临时 +20 级）或受到「黑之冲击」（等级减半）**不重新计算** $T_{\text{limit}}$ |
| **ATB 模式下的「1 回合」定义** | 以战场全局基准时钟走完 1 个标准周期（或所有存活参战单位完成 1 轮基准行动）触发一次 `_advance_round`；时魔「加速 (Haste)」提升个人行动频率，不加速全局回合上限流逝 |
| **连续魔 / 模仿 / 时空停止 (`Quick`)** | 赤魔「连续魔」算作同一次行动内的 2 次施法；模仿士「模仿」消耗本人 1 次行动；时魔「Quick」赋予的额外 2 次自由行动冻结全局回合推进，**不额外扣除**剩余回合数 |
| **龙骑士「跳跃」滞空跨回合** | 若龙骑士在第 $T_{\text{limit}}$ 回合跃起滞空，且回合末场上无其他动作击杀首领，则进入第 $T_{\text{limit}}+1$ 回合初时**先触发超时 Game Over**，滞空下坠不再结算 |


---

## 10. 门户站点对照：首领回合递减与神龙硬核 3 回合（非引擎运行时）

> 官网战斗页工坊（v2.2.361，`#vol11-vol12-contract-studio`）VOL.11 页签对照本卷 §2 / §3 / §8。它是队伍平均等级滑杆、首领回合预览卡，以及 §4 / §5 超时裁决与 HUD 色阶展示台，**不是**限回合战斗运行时。§7 用例不能据此写成已通过。软泥与猜拳对照见《12_BATTLE_EVENTS_RPS.md》**§10**。

- **入口**：[`/vble/battle-tactics#vol11-vol12-contract-studio`](https://mhxy13867806343.github.io/game-ffs-main/#/vble/battle-tactics#vol11-vol12-contract-studio)
- **实现位置**：`src/vble/views/BattleTacticsView.vue`（`boss16BaseTable` / `computedBoss16Turns` / `shinryuHardcore3Turn`）

### 10.1 已实现（官网展示）

| 合同 | 官网行为 | 说明 |
| :--- | :--- | :--- |
| §8 十六首领 $k=3$、$C=2$ 公式 | 默认平均等级 35；`T_limit = max(2, T_base - floor(max(0, AvgLv - RecLv) / 3) * 2)` | 与本节规定的步长 3、每阶扣 2 及硬保底 2 一致，可对上 §2.2 速查表示例（如推荐 20 / 基准 15、队伍 35 时为 5 回合）。默认未开硬核时，可用非吉尔伽美什卡复核同一公式：远古翠绿羽蛇神（推荐 34 / 基准 18）显示 18（越级 1，不足一阶）；古代始祖龙（28 / 22）显示 18；液态火焰（18 / 15）显示 5；翼手龙触到保底 2。滑杆 1～150 是台上范围，且直接当作已向下取整的平均等级，没有 4 人出战槽计算。现于滑杆下方加 4 个出战槽输入（是否编入、等级、开战即 K.O.），「按开战瞬间计算平均等级」只统计编入者（含开战即 K.O.），向下取整后代入滑杆并锁定各首领 T_limit。「龙之力 / 黑之冲击不重算、Quick 不扣回合」只写在公式旁，没有对应推演。现于同一推演加按钮：战斗中饮用「龙之力」（临时 +20 级）或受到「黑之冲击」（等级减半）后，T_limit 仍为开战锁定值；「Quick」额外 2 次自由行动不增加已推进回合数。黑之冲击减半后的取整方式 §9 未写，只显示减半、不取整。公式未写出 9999 上限；在本节基准下也演示不到该上限。吉尔伽美什仍以本节区间为准，不以台上单值改写 |
| §8 十六行基准 | 16 个站点 ID、多数推荐等级与基准回合可对上 | **不在此重复总表**。吉尔伽美什被写成单一推荐 22、基准 14；本节是推荐 22～65、基准 12～20、硬保底「动态 +27 级」。本批不把 22 / 14 写成已统一口径 |
| §8.1 神龙双轨 | 默认按超神规则以基准 20 回合参与递减；打开「神龙宝箱硬核 3 回合速杀挑战」后锁定 3 回合 | 与「默认 `is_chest_monster: false`、硬核模式可强制 3 回合」一致。硬核开启时卡片也套用保底高亮，只是台上样式，不要与 2 回合硬保底混淆 |
| 卡尔纳克液态火焰备注 | 卡片写「受卡尔纳克 10 分钟实表双重约束」 | 10 分钟约束有写到；§8.1 的 15 处宝箱怪「3 回合 + 10 分钟」双重锁没有单独推演。现于普通宝箱怪推演下方加双重锁推演：宝箱怪回合从第 1 回合起，「进入下一回合」到第 4 回合初仍存活即 3 回合上限归零 Game Over；「倒计时经过 10 秒」「倒计时走完剩余秒数」从 600 秒递减，归零即刻 Game Over，即使宝箱怪回合未到上限；「本回合击杀宝箱怪」在两项都未归零时结束本场。倒计时手动推进，不是真实时钟 |

### 10.2 未纳入或不得误读

| 对象 | 出处 | 当前状态 |
| :--- | :--- | :--- |
| 普通迷宫宝箱怪全域锁 3 回合、第 4 回合初吞噬 | §3、TC-06 | 本工坊没有独立的宝箱怪计算器，不得用神龙硬核 3 回合替代。现于超时裁决推演下方加独立宝箱怪推演：举例三类宝箱怪按钮；队伍平均等级滑杆不改变限制回合，恒为 3；「本回合击杀宝箱怪」在第 3 回合判压哨胜利；「进入下一回合」到第 4 回合初仍存活则触发【宝箱合拢·时空吞噬】直接 Game Over；「逃跑指令」显示全局禁用 |
| 超时败北、压哨击杀、逃跑禁用、HUD 色阶 | §4 / §5、TC-04 / 05 | VOL.11 页签下方有剩余回合色阶与三种裁决场景按钮；仍是展示台，不是战斗运行时 |
| §2.2 把每阶扣减写成「1～2 回合」 | §2.2 参数说明 vs §8 的 $C=2$ | 台上跟随 §8 的 2。两处口径未在此抹平 |
| 同页后续 ATB 工坊、另处猜拳实机卡 | 本页其他区块 | **不属于**本契约工坊（本工坊在模板第 253 行结束） |

### 10.3 门户展示验收对照

| 编号 | 验收项 | 判定方式（针对官网限回合页签，不是引擎，亦不改写吉尔伽美什区间） |
| :--- | :--- | :--- |
| TL-PORTAL-01 | 各 ID 的推荐等级 / 基准回合多数可对上 §8 | 预览卡均在；吉尔伽美什仍以本节区间为准，不以台上单值替代 |
| TL-PORTAL-02 | 递减公式与神龙硬核开关可演示 | 默认平均等级 35、硬核关闭：远古翠绿羽蛇神（推荐 34 / 基准 18）显示 18；古代始祖龙（28 / 22）显示 18；液态火焰（18 / 15）显示 5；翼手龙为保底 2。神龙默认仍为 20（推荐 75，不递减）；打开硬核后仅神龙改为 3。不以本式改写吉尔伽美什区间。这不是战斗回合验收 |
