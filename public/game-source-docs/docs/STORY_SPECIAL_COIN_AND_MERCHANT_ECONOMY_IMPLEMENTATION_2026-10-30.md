# 剧情特种金币（`story_special_coin`）资产账户、三通道存读档、NG+ 保留与神秘商人经济边界实现规范（2026-10-30）

> **关联文档**：  
> - 水晶宫秘境、特种代币经济、地狱篇战役与八岛水晶迷宫规范：[docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md)  
> - 存读档与三通道持久化规范：[game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md)  
> - 图鉴与系统设置页规范：[game/world/ENCYCLOPEDIA_AND_SETTINGS_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/ENCYCLOPEDIA_AND_SETTINGS_SPEC.md)  
> - 经济系统与掉落率规范：[game/world/ECONOMIC_SYSTEM_AND_DROP_RATES_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/ECONOMIC_SYSTEM_AND_DROP_RATES_SPEC.md)  
> - 待办功能与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与一期交付范围定位

根据 [docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md) 第三章（阶段二 P0「专属特种金币代币系统与神秘商人阶梯售价经济模型」），「剧情特种金币（`story_special_coin`）」是与常规金币（`gold`）和娱乐城筹码（`casino_tokens`）完全物理隔离的绑定专属货币。

在 **2026-10-29（提交 `ba1702176`）**，项目完成了该系统的**一期底层账户、三通道存读档预检、设置页只读视图与二周目（NG+）跨周目保留实现**；而涉及下游消费与产出的「神秘商人具体商品 ID、三次世界契机对应的运行时事件旗、双倍代币戒指 ID 及各场景掉率权重」则因需真人产品裁定，严格保持在**待决合同边界（未实现）**，不伪造占位道具或暗中产出货币。

---

## 2. 核心模块与代码职责矩阵

| 模块分层 | 脚本路径 | 唯一职责与边界 |
| :--- | :--- | :--- |
| **纯保存校验与读取合同** | [story_special_coin_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/story_special_coin_save.gd) | 定义字段名 `FIELD = "story_special_coin"` 与技术上界 `MAX_VALUE = 9007199254740991`（$2^{53}-1$）；提供无副作用的 `valid_payload(payload)` 与 `read_amount(payload)`。 |
| **运行时状态与只读 Getter** | [game_state_var.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/gdvar/autoload/game_state_var.gd) (`L27`)<br/>[game_state.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state.gd) (`L10-L11`) | 声明 `var story_special_coin: int = 0`；提供 `GameState.get_story_special_coin() -> int`（内部复用 `StorySpecialCoinSaveScript.read_amount`，坏运行值返回 `-1` 供 UI 拒显，不改写内存）。 |
| **三通道存档导出与双向预检** | [game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd) | 在 `export_clear_progress()` 统一导出 `story_special_coin`；在消费者入口（`_valid_saved_clear_progress` / `restore_clear_progress`）与生产者入口（`capture_exploration_snapshot` / `save_from_menu` / `generate_save_records`）执行严格写前/读前预检。 |
| **二周目（NG+）跨周目保留** | [new_game_plus.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) (`L4, L21, L43, L90`) | 在 `preview(record)` 预检源存档特种币合法性并提取 `result["story_special_coin"]`，在 `begin(record, nightmare_choice)` 重置运行态后原样恢复所选通关档的特种币余额，不参与金币/筹码折算。 |
| **设置第三页只读余额视图** | [story_special_coin_balance_view.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/story_special_coin_balance_view.gd)<br/>[settings_page.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/settings_page.gd) (`L12, L30-L32, L332`) | 在 `SettingsPage` 第 3 页（「操作说明与系统」）挂载只读标签 `StorySpecialCoinBalance`，绑定当次 `party_runtime` 与 `cycle_index` 身份，换档或离树立即永久退役（`_retire()`）。 |

---

## 3. 资产账户数值域与纯保存合同（`story_special_coin_save.gd`）

### 3.1 数值边界与类型契约
- **字段键名**：`FIELD = "story_special_coin"`
- **合法闭区间**：`[0, 9007199254740991]`（即 $0 \le x \le 2^{53}-1$，与 `MAX_STORY_SKILL_POINTS` 及 `CURRENCY.MAX_TOKENS` 一致，对应 IEEE 754 双精度浮点数在 JSON 序列化/反序列化中可精确无损表示的最大安全整数，而非借用常规金币上限 `MAX_GOLD = 99,999,999`）。
- **类型准入规则（[`read_amount(payload)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/story_special_coin_save.gd#L15-L22)）**：
  1. 先通过 `SAVED_FIELDS.read_fields(payload)` 解除外层 typed `Dictionary`（如 `Dictionary[NodePath, Variant]` 或 `Dictionary[StringName, Variant]`）的键类型约束，建立安全只读视图；
  2. **缺键兼容**：当 `payload` 不含 `"story_special_coin"` 键时，`payload.get(FIELD, 0)` 取默认整值 `0`，返回 `0`（保证历史旧存档与新局重置 `restore_clear_progress({})` 自然归零，且绝不继承当前内存档 A 的残余正值）；
  3. **存在键严格校验**：仅接受原生 `int` 或满足 `is_finite(amount) and floorf(amount) == amount` 的有限整值 `float`（兼容 `JSON.parse` 解析出的双精度数值），且数值必须落在 `0..9007199254740991` 之间；
  4. **拒绝静默截断（No-Clamp）**：一旦传入 `bool`（如 `true`/`false`）、`String`（如 `"100"`）、负数（`-1`）、带小数的浮点数（`1.5`）、`NaN`/`Inf` 或超出 `MAX_VALUE`（如 `9007199254740992`），`read_amount()` 统一返回 **`-1`**，`valid_payload()` 返回 **`false`**，由上层调用方整份拒绝，绝不将其截断或吞成 `0`。

---

## 4. 三通道存读档双向预检与恢复顺序（`game_state_save.gd`）

`story_special_coin` 通过 `GameState.export_clear_progress()` 统一并入项目全部三条持久化通道，并在**生产者（写出前）**与**消费者（读入前）**两端实施对称守卫：

```mermaid
flowchart LR
    subgraph 生产者写出守卫 (Producer Guards)
        P1["正式菜单保存\nsave_from_menu / generate_save_records"] --> CheckP{"valid_payload(export_clear_progress())?"}
        P2["探索中断存档\nmark_interrupt_record_available\n-> user://interrupt.cfg"] --> Capture["capture_exploration_snapshot"]
        P3["场景切图自动快照\nSceneAutosave.save_current_scene\n-> user://autosave.cfg"] --> Capture
        Capture --> CheckP
        CheckP -- false (内存余额被污染) --> AbortWrite["中止导出与落盘\n保护磁盘既有完好档案"]
        CheckP -- true --> WriteDisk["合并 export_clear_progress()\n原子写入 JSON / CFG"]
    end

    subgraph 消费者读入守卫 (Consumer Guards)
        C1["正式档读取\nLoadSave._load_record\n-> _valid_save_record_fields"] --> CheckC{"_valid_saved_clear_progress(payload)\n含 story_special_coin_save.valid_payload?"}
        C2["中断/自动快照恢复\nrestore_exploration_snapshot\n-> _valid_interrupt_snapshot"] --> CheckC
        C3["直接调用\nrestore_clear_progress(payload)"] --> CheckC
        CheckC -- false (坏字段类型/越界) --> AbortLoad["在清空任何 clear/钱包/Story/SQL 前\n整份拒绝恢复"]
        CheckC -- true --> ApplyLoad["story_special_coin = read_amount(payload)\n(旧档缺键主动置 0，不串当前 A 档)"]
    end
```

### 4.1 关键时序与防半份污染保证
1. **读入前先验拦截（[`restore_clear_progress()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd#L186-L225)）**：
   - `restore_clear_progress(payload)` 在第 204–209 行会将 `clear_star`、`clear_count`、`cycle_index` 等通关状态清零后再赋新值；
   - 因此，`story_special_coin_save.gd::valid_payload(payload)` 必须在**第 195 行（任何状态清零、钱包赋值或 `DatabaseManager` 魔法购买进度 SQL 事务之前）**先行调用。若目标存档 B 的 `story_special_coin` 损坏，当前内存档 A 的所有字段与 SQLite 数据库保持 100% 零改动。
2. **新游戏重置与缺键旧档隔离**：
   - `GameState.reset_runtime_state()`（[game_state.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state.gd#L59)）调用 `restore_clear_progress({})`，因空字典缺键，按合同将 `story_special_coin` 显式归零；
   - 当内存档 A 持有正数特种币（如 `23`），此时加载不含 `story_special_coin` 键的历史旧档 B（如黎恩关旧档），`read_amount(payload)` 返回 `0` 并覆盖 `story_special_coin = 0`，绝不将 A 档余额串入 B 档。
3. **生产者防污染拦截（[`capture_exploration_snapshot()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd#L283)、[`save_from_menu()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd#L1434)、[`generate_save_records()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd#L1503)）**：
   - 在生成探索快照或正式保存记录前，先对 `export_clear_progress()` 执行 `valid_payload()` 校验；若运行时 `GameState.story_special_coin` 被非法篡改为负数、超界值或非整数，拒绝生成将来无法读回的损坏存档。

---

## 5. 设置第三页只读视图与二周目（NG+）跨周目保留

### 5.1 设置第三页只读余额行（`story_special_coin_balance_view.gd` & `settings_page.gd`）

1. **挂载位置与视觉规格**：
   - 在 [`settings_page.gd::_ready()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/settings_page.gd#L30-L32) 中实例化 `story_special_coin_balance_view.gd` 并调用 `bind_page(self)` 一次性绑定当前 `SettingsPage`、`GameState.party_runtime` 引用（`_owner`）与 `GameState.cycle_index`（`_cycle`）；
   - 在 [`_build_working_settings()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/settings_page.gd#L332) 构建第 3 页（`index == 2`，标题 `"操作说明与系统"`）时，于系统说明标签 `help` 下方、`ResetDefaultsButton`（「恢复默认设置」）上方调用 `_story_coin_balance.add_balance_row(body)`；
   - 生成的 `Label` 节点名为 `"StorySpecialCoinBalance"`，字号 `24`，开启 `AUTOWRAP_WORD_SMART`，`mouse_filter = MOUSE_FILTER_PASS`、`focus_mode = FOCUS_NONE`（纯只读文本，不改变原有按键焦点环，也不写入 `GameSettings`）。
2. **显示文案与恢复默认重建保护**：
   - 每一帧 `_process` 与初始化时调用 `_refresh_balance()`：先核验 `_source_current()`，再读取 `amount = GameState.get_story_special_coin()`，随后二次复核 `_source_current()`；
   - 当 `amount >= 0` 时显示完整不省略数字 `"剧情特种金币：%d" % amount`（连同 `tooltip_text` 同步设置，支持 `0` 至 `9007199254740991` 完整呈现）；当 `amount < 0`（异常运行态）时显示 `"剧情特种金币：未记录"`；
   - 点击「恢复默认设置」触发 `_build_working_settings()` 重建正文时，控制器复用最初绑定的 `_owner` 与 `_cycle` 重新挂载新 `Label`；一旦期间发生换档（`not is_same(_owner, GameState.party_runtime)`）、换周目或页面离树，`_retire()` 立即清空文字并永久停止读取（`A -> B -> A` 亦不复活旧视图）。

### 5.2 二周目（NG+）跨周目全额保留（`new_game_plus.gd`）

经真人产品决策明确选择**「跨新周目保留 `story_special_coin` 余额」**策略后，[`new_game_plus.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) 落地了以下精确继承链路：
1. **预算预览校验（[`preview(record)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd#L13-L48)）**：
   - 在执行任何金币/筹码折算前，第 21 行调用 `if not STORY_SPECIAL_COIN.valid_payload(record): return {}`，若所选源通关档 B 的 `story_special_coin` 损坏，直接返回空预算 `{}` 拒绝启动 NG+；
   - 第 40 行调用 `CURRENCY.transition(record.get("gold", 0), record.get("casino_tokens", 0), record.get("casino_token_remainder", 0))` 仅处理常规金币溢出 `1,000,000 G` 折算娱乐城筹码；
   - 第 43 行独立写入 `result["story_special_coin"] = STORY_SPECIAL_COIN.read_amount(record)`（仅从所选通关档 B 读取，缺键旧通关档为 `0`，绝不读取当前内存档 A 的特种币余额，也不与金币或筹码发生任何汇率兑换）。
2. **新周目事务恢复（[`begin(record, nightmare_choice)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd#L51-L123)）**：
   - 在 `SAVEPOINT new_game_plus_start` 完成角色基础等级重置与魔法购买进度恢复、且调用 `GameState.reset_runtime_state()` 清空旧运行态之后，第 90 行通过 `GameState.restore_clear_progress({..., "story_special_coin": budget.story_special_coin, ...})` 将所选通关档的特种币余额精确恢复至新周目（`cycle_index = cycle + 1`）。

---

## 6. 验证闭环记录与神秘商人下游待决合同说明

### 6.1 已完成验证闭环记录

| 验证阶段 | 证据路径 (`docs/verification/restart-20261027-*`) | 结果指标 | 覆盖重点 |
| :--- | :--- | :--- | :--- |
| **纯合同、保存接线与 UI 作者验证** | `D03/story-special-coin-native-20261029/`<br/>`D01/story-special-coin/`<br/>`D09/special-coin-balance-20261029/` | 作者测试全绿 (`exit 0`) | `0..9007199254740991` 边界、typed 字典读取、坏类型/越界返回 `-1`、三通道保存导出与设置第 3 页只读展示。 |
| **设置第 3 页 Metal 视口独验** | `T01/story-special-coin-ui-metal-20261029/result.json`<br/>`T01/story-special-coin-ui-continuation-metal-20261029/` | T01 视口独验全绿 (`exit 0`，零诊断) | 实拍 `story-coin-original-tab3-max.png` 确认 `0`、正值与最大值 `9007199254740991` 不省略显示，恢复默认按钮与焦点环完好。 |
| **三通道普通存读与旧档兼容独验** | `T02/story-special-coin-20261029/SUMMARY.json` | Producer `13/13` + Cold `35/35` (`exit 0`，零诊断) | 正式 `save_records.json`、原生 `snapshot`、`user://interrupt.cfg`、`user://autosave.cfg` 四入口恢复；黎恩关真实旧档缺键读回 `0`；坏值写前/读前全状态与 SQLite 28 表零改动。 |
| **NG+ 跨周目保留策略作者与独验** | `D07/story-special-coin-ngplus-20261029/`<br/>`T02/story-special-coin-ngplus-retain-20261029/SUMMARY.json` | D07 作者 `70/70` + T02 公开 UI 独验 `34/34` (`exit 0`，零诊断) | 通过 `ng_plus_page.tscn` 公开入口验证缺键槽（`-> 0`）、正值槽（`17 -> 17`）、最大值槽（`MAX -> MAX`）跨周目保留，且不串 A 档余额 `23`，坏槽在 SQL 事务前整份拒绝。 |

### 6.2 神秘商人商品、三次世界契机与产出闭环待决合同说明（规划 / 未实现）

尽管 [docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md) 第 3.2～3.5 节已规划了神秘商人的 **7 阶累进单价**（`[150000, 300000, 450000, 600000, 750000, 900000, 1000000]` 特种金币）、**全程 3 次邂逅上限**、**多场景产出优先级**与**唯一双倍代币戒指**，但以下关键运行时数据契约尚未由真人产品最终指定，因此**当前代码库中尚未实现任何特种金币的自然产出、扣除、双倍戒指或神秘商人实体**：

| 待裁定维度 | 规划文档描述 (`CRYSTAL_PALACE_HELL_ISLANDS_ECONOMY_SPEC.md`) | 当前代码库缺失的具体运行时契约 | 解除阻塞所需最小真人决策 |
| :--- | :--- | :--- | :--- |
| **1. 神秘商人 7 阶商品清单** | 专营终极顶阶道具，按购买次数第 1～7 个依次收费 `15万 / 30万 / 45万 / 60万 / 75万 / 90万 / 100万` 特种金币。 | `json/item/item.json` 与 `json/equipment/equipment.json` 中尚未指定哪 7 件（或哪组可候选的）正式 `item_id` / `equipment_id` 属于神秘商人货架，亦未定义单次邂逅可买件数上限与库存满时的交互。 | 提供神秘商人出售的正式商品名称、ID、属性规格及 7 阶购买进度存档字段名。 |
| **2. 三次邂逅的运行时触发条件与地图池** | 第 1 次「中局阶段」、第 2 次「角色/队伍达到 50 级」、第 3 次「世界毁灭重大事件后的第一次探索」，在全域随机场景刷新。 | 13 章 `json/story/story.json` 中哪一个具体 `beat_id` 代表「中局阶段」、哪一个 `beat_id`（如 `ch11_world_breach` 或 `ch10_twilight_merge`）代表「世界毁灭事件」、队伍 50 级按最高等级还是全员平均等级判定，以及候选 `map_id` 坐标白名单均未定义。 | 明确三次契机精确绑定的 `beat_id` / 等级判定式、候选 `map_id` 与节点坐标列表，以及「进入场景即消耗机会」还是「对话关闭才消耗机会」。 |
| **3. 全服唯一双倍代币戒指** | 唯一 1 枚饰品，佩戴参与战斗或开箱时获得的特种金币翻倍（`×200%`）。 | `json/equipment/equipment.json` 尚无该戒指的正式 `id`、名称与获取途径（哪座宝箱或哪场 Boss 掉落）。 | 指定双倍戒指在 `equipment.json` 中的正式 `id`、名称、获取来源及多人分队下的判定口径。 |
| **4. 竞技场与各场景特种币产出数值表** | 产出效率：$\text{竞技场} > \text{最终Boss} > \text{常规Boss} > \text{虚空城/资源城} > \text{自层探索} > \text{军工城}$，且「最终模式」0 产出。 | 各场景/Boss 的具体基础掉落数量区间、触发概率，以及 `GameState.current_difficulty` / `nightmare_mode` 中哪个枚举值对应「最终模式（Final Mode）」尚未量化。 | 给出竞技场、各級 Boss 与特定地图的精确特种币掉落数值/概率表，并明确「最终模式」对应的运行时状态字段。 |

### 2026-12-12 钱包与七档价格复核

verify_special_coin 默认核对旧档缺键、畸形数值、设置页余额和换档撤权。独立空目录 write 和跨进程 read 分别核对正式档 9,007,199,254,740,991、中断档 150,000、自动档 975,001；NG+ 使用选中正式槽的完整余额。前置通关旗与金额由测试提供。SpecialCoinMerchantShop 与目录七档相符，其单价函数第八件后仍为 100 万。独立商人模型存在第八件拒售规则，未据此开放交易或编造商品来源。
