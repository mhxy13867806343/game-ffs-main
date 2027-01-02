# 沙月剧场金牙莫古双骰大小 V1 与幸运七 V2 实现规范（2026-10-30）

> 2026-12-12 复验。现行金牙已开放任意对子、每枚 10 G 购币和九项兑奖。测试与现行范围见 [验收清单](../game/world/CASINO_AND_GAMBLING_SPEC.md#6-验收清单-acceptance-checklist)。

> **关联文档**：  
> - 娱乐城博彩系统、代币经济与限定秘宝兑换规范：[game/world/CASINO_AND_GAMBLING_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/CASINO_AND_GAMBLING_SPEC.md)  
> - 双骰大小 V1 冻结接口契约：[docs/casino-dice-20261030/CONTRACT.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/casino-dice-20261030/CONTRACT.md)  
> - 双骰后继 V2（幸运 7）接口契约：[docs/casino-dice-20261030/V2-LUCKY7-CONTRACT.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/casino-dice-20261030/V2-LUCKY7-CONTRACT.md)  
> - 存读档与三通道持久化规范：[game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md)  
> - 待办功能与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与 V1 / V2 架构定位

在沙月城剧场（`sand_moon_stage`）的赌场大亨·金牙（`Goldtooth` / `npc_s_casino_boss`）服务体系中，继莫古连胜猜拳 V1（提交 `9d0103cab`）之后，项目于 **2026-10-30（提交 `3a28d5ef1`、`92d73c37a`）** 分两阶段落地了「双骰大小 V1」与「幸运 7（Lucky 7）V2」：

1. **双骰大小 V1（提交 `3a28d5ef1`）**：
   - 在原金牙确认弹窗 [casino_rps_offer.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_rps_offer.gd) 追加第 3 个自定义服务分支 `"dice"`（「双骰大小」），保留原武器商店（出售 `2038` 沙漠弯刀，售价 `1400 G`）与「连胜猜拳」入口不变。
   - 建立纯规则模块 `casino_dice_rules.gd`、单手会话模块 `casino_dice_session.gd` 与 CanvasLayer 面板 `casino_dice_panel.gd`，开放押大（`"big"`，合计 `8..12`）与押小（`"small"`，合计 `2..6`），含本金 `2x` 赔率（赢净 `+1 × bet`、输 `-1 × bet`，点数和 `7` 两边皆输），底注严格限定整数 `10..100` 枚 `GameState.casino_tokens`，每窗仅结算一手。
2. **双骰幸运 7 V2（提交 `92d73c37a`）**：
   - 在不新增入口、不改变单窗单注与会话返回 Schema 的前提下，扩展 `CHOICES = ["big", "small", "lucky7"]`，新增独立 `"lucky7"`（「幸运7（合计7）」）押注边：当两颗六面骰点数之和恰为 `7` 时命中，含本金 `5x` 赔率（赢净 **`+4 × bet`**，未命中 `-1 × bet`）。
   - 将抽前容量预检升级为边感知（side-aware）的 `RULES.preflight(wallet, bet, side)`，按 `win_profit_multiplier(side)`（大小 `1`、幸运 7 为 `4`）严格核验 `wallet <= MAX_TOKENS - bet * multiplier`，杜绝在接近 `MAX_TOKENS` 上界时因固定按 `1x` 预检而导致开奖后溢出或截断（clamp）。

---

## 2. 核心模块与代码职责矩阵

| 模块分层 | 脚本 / 数据路径 | 唯一职责与边界 |
| :--- | :--- | :--- |
| **金牙服务分发弹窗** | [casino_rps_offer.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_rps_offer.gd)<br/>[exploration_residents.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/maps/exploration_residents.json) (`sand_moon_stage`) | 拦截 `sand_moon_stage` 地图 `(352, 640)` 处的真实 `Goldtooth`（`npc_s_casino_boss`）交互，提供「买武器 (`shop`) / 连胜猜拳 (`rps`) / 双骰大小 (`dice`) / 暂时离开」四分支；释放自身实例锁并经 `handoff_current()` 校验后动态调用 `casino_dice_panel.gd::open(host)`。 |
| **真实居民源防伪登记** | [resident_source_registry.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/resident_source_registry.gd) | 在正式地图 `res://scene/map/story_map.tscn` 初始化时登记真实 NPC 弱引用、`npc_id`、`party_runtime` 引用与 `cycle_index`；退树或切档即刻置 `retired = true` 墓碑。 |
| **双骰纯规则与容量预检** | [casino_dice_rules.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_rules.gd) | 定义 `MIN_BET = 10`、`MAX_BET = 100`、`CHOICES = ["big", "small", "lucky7"]`；提供 `valid_wallet()`、`valid_bet()`、`win_profit_multiplier(side)`、`preflight(wallet, bet, side)` 与 `outcome(side, first, second)` 纯函数。 |
| **单手访问会话与原子结算** | [casino_dice_session.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_session.gd) | 绑定本次 `Goldtooth` 访问上下文、代次 `casino_dice_visit_epoch`、实例锁 `_lock_id` 与预期钱包 `_expected_wallet`；执行单手 `roll(side, bet, serial)` 抽前核验、双骰独立抽取与 `GameState.casino_tokens` 一次性同步更新。 |
| **双骰桌面 UI 与矢量骰面** | [casino_dice_panel.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_panel.gd) | 挂载 `CanvasLayer`（`layer = 120`）模态桌面，内置代码绘制的 `DiceFace` 矢量 1～6 点控件、6 节点闭环焦点链、四元组（`side, bet, serial, revision`）延迟按钮绑定与 `Esc` 消费守卫。 |
| **筹码上界与三通道持久化** | [new_game_plus_currency.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/new_game_plus_currency.gd)<br/>[game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd) | 维护 `MAX_TOKENS = 9007199254740991`（$2^{53}-1$），在正式菜单存档、探索中断档与场景自动快照中统一导出与预检 `casino_tokens`。 |

---

## 3. 赔率矩阵、抽前预检与容量上限守卫（`casino_dice_rules.gd`）

### 3.1 押注选项、36 组合概率与净收益倍率

两颗六面骰分别通过 `_rng.randi_range(1, 6)` 独立抽取，样本空间共 $6 \times 6 = 36$ 种等概率有序对 $(d_1, d_2)$，合计点数 $S = d_1 + d_2 \in [2, 12]$：

| 选项键 (`side`) | UI 按钮文案 (`CHOICE_BUTTONS`) | 命中条件 (`outcome == "win"`) | 命中组合数 / 概率 | 展示赔率（含本金） | 净收益倍率 (`win_profit_multiplier`) | 命中净变动 (`_delta`) | 未命中净变动 (`_delta`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`"big"`** | `押大（8–12）` | $8 \le d_1 + d_2 \le 12$ | $15 / 36 \approx 41.67\%$ | `2x` | `1` | `+1 × bet` | `-1 × bet` |
| **`"small"`** | `押小（2–6）` | $2 \le d_1 + d_2 \le 6$ | $15 / 36 \approx 41.67\%$ | `2x` | `1` | `+1 × bet` | `-1 × bet` |
| **`"lucky7"`** | `幸运7（合计7）` | $d_1 + d_2 == 7$ | $6 / 36 \approx 16.67\%$ | `5x` | `4` | **`+4 × bet`** | `-1 × bet` |
| 其它 / `"double"` | *未开放（规划 12x）* | 返回 `"invalid_choice"` | — | — | `0` | `0`（抽前拒受） | `0`（抽前拒受） |

- **点数和 `7` 的庄家通杀与独立命中**：当 $d_1 + d_2 = 7$（即 `(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)` 共 6 种组合）时，押 `"big"` 与 `"small"` 均判定为 `"loss"`；唯独显式选择 `"lucky7"` 时判定为 `"win"`。
- **同点（对子）结算边界**：当 $d_1 = d_2$（如 `1+1=2` 或 `6+6=12`）时，严格按当前所选的 `"big"` / `"small"` / `"lucky7"` 结算，不派发规划中的双豹子 `12x` 奖金。

### 3.2 边感知抽前预检 (`preflight(wallet, bet, side = "big")`)

在 [`casino_dice_rules.gd::preflight()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_rules.gd#L26-L33) 中，系统在触碰 RNG 之前按固定优先级依次核验以下 5 道门槛：

```mermaid
flowchart TD
    Call["RULES.preflight(wallet, bet, side)"] --> C1{"win_profit_multiplier(side) == 0?\n(side 非 String 或不在 big/small/lucky7)"}
    C1 -- 是 --> R1["返回 'invalid_choice'"]
    C1 -- 否 --> C2{"not valid_bet(bet)?\n(非严格 TYPE_INT 或不在 10..100)"}
    C2 -- 是 --> R2["返回 'invalid_bet'"]
    C2 -- 否 --> C3{"not valid_wallet(wallet)?\n(非严格 TYPE_INT 或不在 0..MAX_TOKENS)"}
    C3 -- 是 --> R3["返回 'invalid_balance'"]
    C3 -- 否 --> C4{"wallet < bet?\n(余额不足以支付输局底注)"}
    C4 -- 是 --> R4["返回 'insufficient_balance'"]
    C4 -- 否 --> C5{"wallet > MAX_TOKENS - bet * multiplier?\n(赢局净收益将突破 9007199254740991)"}
    C5 -- 是 --> R5["返回 'balance_limit'"]
    C5 -- 否 --> OK["返回 '' (预检通过，允许抽骰)"]
```

- **容量上限守卫数学不等式**：
  $$\text{wallet} \le \text{MAX\_TOKENS} - \text{bet} \times \operatorname{win\_profit\_multiplier}(\text{side})$$
  例如当 `wallet = MAX_TOKENS - 39`、`bet = 10` 时：
  - 选择 `"big"` 或 `"small"`（`multiplier = 1`，需净空间 `10`）：$\text{MAX\_TOKENS} - 39 \le \text{MAX\_TOKENS} - 10$ 成立，**允许下注**；
  - 选择 `"lucky7"`（`multiplier = 4`，需净空间 `40`）：$\text{MAX\_TOKENS} - 39 > \text{MAX\_TOKENS} - 40$ 触发 `"balance_limit"`，**抽前禁用并拒绝下注**，零 RNG 消耗、零余额变动。

---

## 4. 单手会话生命周期与反作弊守卫（`casino_dice_session.gd`）

### 4.1 真实金牙源绑定与 `_raw_current()` 12 重实时校验

[`casino_dice_session.gd::create(host)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_session.gd#L45-L72) 与 [`_raw_current(with_lock)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_session.gd#L98-L117) 强制执行以下现场完整性约束：
1. **宿主与场景树校验**：`host`、`source`（`Goldtooth`）、`player`（`Player`）及各自整条祖先链均满足 `live()`（在树内且未 `is_queued_for_deletion()`），`host == _tree.current_scene`、`host.get_parent() == _tree.root`、`host.scene_file_path == "res://scene/map/story_map.tscn"` 且脚本为 `story_map_scene.gd`。
2. **地图与模式校验**：`host.get_map_id() == "sand_moon_stage"`、`GameState.current_story_map_id == "sand_moon_stage"` 且 `GameState.current_mode == GameState.Mode.WORLD`。
3. **档案与周目身份绑定**：`is_same(_owner, GameState.party_runtime)`、`is_same(_flags, StoryManager.get("_flags"))` 且 `_cycle == GameState.cycle_index`（换档或开启新周目即刻失效）。
4. **访问代次与转场互斥**：`host.get_meta("casino_dice_visit_epoch", -1) == _epoch`，且 `host.get("_is_transitioning") == false`、`not SceneLoader.is_loading_exploration()`、`Dialogic.current_timeline == null`、无活动 `BattleEntryTransition`。
5. **金牙物理状态与交互半径**：`source` 由 `ResidentSourceRegistry.lookup(host, "sand_moon_stage", "Goldtooth", "npc_s_casino_boss")` 查得，`position == Vector2(352, 640)`、`scale == Vector2.ONE`、`rotation == 0`、树内可见，且 `source.can_interact_from(player.global_position, player) == true`。
6. **外部钱包篡改拦截（老千检测）**：`typeof(GameState.casino_tokens) == typeof(_expected_wallet) and GameState.casino_tokens == _expected_wallet`。一旦外部在局中偷改 `GameState.casino_tokens`，`current()` 立即调用 `retire()` **永久废除本会话**（即使再改回原值也绝不恢复）。

### 4.2 单窗单注原子结算 (`roll(side, bet, serial)`)

- 每个会话初始 `_phase = "ready"`、`_serial = 0`，不预扣押金、不维护跨局未决账本。
- 调用 [`roll(side, bet, serial)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_session.gd#L121-L139) 时：
  1. 若 `not current() or _phase != "ready" or serial != _serial`，立即返回 `{"accepted": false, "reason": "stale_action", "dice": [], "sum": 0, "win": false, "delta": 0, "state": snapshot()}`；
  2. 核验 `side in RULES.CHOICES` 与 `RULES.preflight(_expected_wallet, bet, side)`，未通过则原样返回失败原因，不调用 `_rng`；
  3. 连续调用两次 `_rng.randi_range(1, 6)` 得到 `first`、`second`，计算 `_win = RULES.outcome(side, first, second) == "win"` 与 `_delta = bet * RULES.win_profit_multiplier(side) if _win else -bet`；
  4. 先将 `_phase = "settled"`、`_serial += 1`、`_expected_wallet += _delta` 落定，最后执行唯一一次 `GameState.casino_tokens = _expected_wallet` 同步赋值并返回结果字典。

---

## 5. 桌面 UI、矢量骰面与原生桌面合成输入边界（`casino_dice_panel.gd`）

### 5.1 控件布局与代码绘点 `DiceFace`
- `CasinoDicePanel`（`CanvasLayer`，`layer = 120`）挂载深紫金边面板 `Table`（最大 `840 × 940`），内含：
  - 顶栏标题 `"金牙 · 双骰大小"`、余额标签 `Wallet`、三行赔率说明标签；
  - 底注微调框 `BetAmount`（`SpinBox`，范围 `10..100`，步长 `1`，初值 `10`）；
  - 互斥单选按钮组（`ButtonGroup`）：`ChooseBig`（「押大（8–12）」）、`ChooseSmall`（「押小（2–6）」）、`ChooseLucky7`（「幸运7（合计7）」）；
  - 两列 `144 × 144` 的矢量骰面控件 `Die1`、`Die2`（内部类 [`DiceFace`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/casino_dice_panel.gd#L13-L37)，`_face == 0` 时绘制斜线占位，结算后按 `PIPS[1..6]` 归一化坐标实时绘制圆点，零外部贴图依赖）及点数标签、`DiceSum` 合计标签、`Message` 反馈区；
  - 底部操作按钮 `Roll`（「押注并掷骰」/「本注已结算」）与 `Leave`（「离开」）。
- **闭环焦点链**：`[ChooseBig, ChooseSmall, ChooseLucky7, BetAmount.get_line_edit(), Roll, Leave]` 首尾显式绑定 `focus_next` 与 `focus_previous`，打开面板与结算完成后默认聚焦 `Leave`，防止按 `Enter` 误触隐式下注或焦点逃逸至底层地图。
- **四元组延迟绑定防重入**：`_refresh()` 每次递增 `_revision`，并通过 `_wire_roll(_roll.bind(_side, int(_bet.value), int(view.serial), _revision))` 以 `CONNECT_DEFERRED` 绑定当次快照参数；切换选项或修改底注立即刷新 `_revision`，使同帧排队的旧点击失效。

### 5.2 原生桌面合成输入与跨地图正式存读档契约

1. **原生窗口/视口合成输入边界**：
   - 在作者与 T01 独立 UI 验证中，完整走通「原地图靠近 `Goldtooth` 按 `KEY_E` → 原生 `ConfirmationDialog`（`CasinoRpsOffer`）`Tab`/`Enter` 选择 `双骰大小` → `CasinoDicePanel` 视口 `InputEventMouseButton` 选择 `ChooseLucky7` 与点击 `Roll` → `KEY_ESCAPE` 关闭面板」全链路，实拍截屏确认 `lucky7-selected.png` 与 `lucky7-win.png`。
   - **限制说明**：由于 macOS 宿主锁屏状态下无法注入物理硬件 HID 键鼠事件，上述验证采用引擎窗口/视口级合成 `InputEvent`（不直接调用业务回调或信号），不等同于真人物理外设验收。
2. **场内正式保存禁令与跨地图正式存读档闭环**：
   - 根据 `GameState.can_save_progress()` 合同，沙月剧场室内（`sand_moon_stage`）属于禁止直接写入正式菜单存档槽的室内副图（仅允许合法探索中断快照）。
   - 因此，金牙双骰 V1 与幸运 7 V2 的正式存档持久化（T02 `casino-double-dice-persistence-20261030` 与 `casino-lucky7-persistence-20261030`）严格遵循**跨地图真实撤离存读链路**：
     1. 生产进程（Producer）自既有存档加载后进入 `sand_moon_stage`，在金牙处完成真实双骰/幸运 7 结算（如初始 `100` 枚筹码，底注 `10` 押 `"lucky7"` 掷出 `3 + 4 = 7`，净赢 `+40` 枚，`GameState.casino_tokens` 变为 `140`）；
     2. 玩家经由剧场出口 `BackTown` 返回沙月城 `sand_moon`，再经城门 `WorldExit` 回到大世界 `res://scene/map_world.tscn` 合法陆地脚点 `(400, 1408)`；
     3. 在大世界打开正式存档页 `SavePage` 写入新存档槽（落盘 `user://save_records.json`）；
     4. 启动全新操作系统进程（Cold PID）与独立 Profile，通过 `LoadSave` 冷启动读取该存档槽，验证 `GameState.casino_tokens == 140` 以及金币、特种币、队伍、库存、Story 旗标与 SQLite 28 张表完整无损恢复。

---

## 6. 验证闭环记录与未纳入边界

| 验证阶段 | 证据路径 (`docs/verification/restart-20261027-*`) | 结果指标 | 覆盖重点与遗留边界 |
| :--- | :--- | :--- | :--- |
| **双骰大小 V1 作者与中央合入** | `D13/casino-dice-20261030/`<br/>`D09/casino-dice-ui-20261030/`<br/>`D01/casino-dice-central-20261030/root-final-review.json` | D13 规则/会话 `42/42` + NPC `20/20`、D09 面板 `22/22` (`exit 0`) | 36 组合 × 大/小赔率、`7` 两边皆输、对子仅按大小 `2x` 结算、抽前容量拒绝、并发连点/换档/外改钱包立即 `retire()`。 |
| **双骰大小 V1 跨地图存读档独验** | `T02/casino-double-dice-persistence-20261030/SUMMARY.json` | Producer `21/21` + Cold 新进程 `7/7` (`exit 0`，零诊断) | `sand_moon_stage` 赢局后返回 `map_world` 正式存盘，新进程冷读恢复完整筹码与全部附属状态。 |
| **幸运 7 V2 作者与 T01 独立 UI 验收** | `D13/casino-lucky7-v2-20261030/`<br/>`D09/lucky7-ui-v2-20261030/`<br/>`T01/lucky7-v2-ui-20261030/result-summary.json` | D13 `21/21`、D09 `17/17`、T01 独验 `16/16` (`exit 0`，零诊断) | `lucky7` 36 组合（6 赢 30 输）、`100 -> 140`（`+40`）与 `-10`、容量 `MAX_TOKENS - 39` 时禁用 `lucky7` 但允许 `big`、实拍 `lucky7-selected.png` / `lucky7-win.png`。 |
| **幸运 7 V2 跨地图存读档独验** | `T02/casino-lucky7-persistence-20261030/SUMMARY.json`<br/>`D01/service-restart-20261030/lucky7-checkpoint.json` | Producer `25/25` + Cold 新进程 `7/7` (`exit 0`，零诊断) | 继承前置蓝魔法/记忆家非空存档链，完成金牙 `lucky7` 结算（`100 -> 140`）并退回大世界正式存盘与跨进程冷读恢复。 |

> **2026-10-30 当期未纳入的内容（历史）**：
> - [game/world/CASINO_AND_GAMBLING_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/CASINO_AND_GAMBLING_SPEC.md) 中规划的**双骰指定对子/双豹子（`"double"`，`12x` 赔率）**、**金币买币柜台（`20 Gil = 1 枚`）**、**每日破产保底赠币**、**三卷轴老虎机 / 21 点 / 赛鸟竞猜**以及**娱乐城秘宝兑换货架（猫耳帽、金发饰、源氏之盾、神秘骰子等）**均未在本期 V1/V2 开放，严禁在未获新合同前私自扩写。
