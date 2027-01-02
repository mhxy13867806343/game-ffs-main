# 炼金调合 V1 实现与 V2 路线图规范（2026-10-30）

> 2026-12-12 复验。当前战斗使用 `alchemy_mix_data.gd` 的 12 组配方，材料为 1、2、6、7、8、9、10、12。通过 `tools/verify_alchemy_keyboard.gd` 验证内嵌子窗取消与 2+1 确认结算。旧版清单仅供追溯，完整矩阵仍是规划。

> **关联文档**：  
> - V1 实施计划与分相交接：[docs/ALCHEMY_MIX_V1_IMPLEMENTATION_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/ALCHEMY_MIX_V1_IMPLEMENTATION_2026-10-30.md)  
> - 药师与道具调合总规范：[game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md)  
> - 高阶全配方与生体突破规范（V2 规划）：[game/battle/CHEMIST_MIX_FORMULA_MATRIX_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/battle/CHEMIST_MIX_FORMULA_MATRIX_SPEC.md)  
> - 待办与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与 V1 定位

在《最终幻想：维度》（FF Dimensions）与《FF5》体系中，「双材料战斗调合（Mix）」是炼金/药学系职业的核心战术机制。本项目在 **2026-10-30（提交 `a486a8b38`）** 完成了 **战斗双材料调合 V1** 的生产闭环：

1. **职业与入口绑定**：复用现有已解锁的正式职业 **炼金术士（`alchemist`）** 及其 JLV 1 特技 **`tech_alchemist_mix_potion`（调合药剂）**。不新增第六战斗主命令、不覆盖药师（`apothecary`）既有特技、不新建场外炼金台。
2. **双材料选择与单友方目标闭环**：在战斗特技列表中确认 `tech_alchemist_mix_potion` 时，拦截常规单体直接施放流程，在 `ItemDialog` 内挂载双材料选择器（`BattleMixPicker`），校验库存并预览配方后，复用原有 `BattleCommand.begin_action_target_selection("skill", request)` 进入友方单目标确认与结算。
3. **跨档与 JSON 冷读安全加固**：针对正式 `save_records.json` 冷读产生的 `TYPE_FLOAT` 整值库存（如 `2.0`）实施只读兼容，并在 `BattleAlchemyMix` 与 `BattleScene._resolve_player_job_support` 两层建立同步换档/退场守卫，防止 `GameState.inventory_changed` 信号回调切档后发生半扣料、跨档写回或旧场景续跑。

---

## 2. 核心模块与职责划分

> **命名对照说明**：早期任务索引（`PENDING_FEATURES_INDEX_2026-10-30.md`）中曾将结算器与选择器泛称为 `alchemy_mix_resolver.gd` / `alchemy_mix_picker.gd`；生产代码中的真实脚本路径如下表所示。

| 模块路径 | 概念角色 | 核心职责 |
| :--- | :--- | :--- |
| [alchemy_mix_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/alchemy_mix_data.gd) | 纯函数配方表 (`RefCounted`) | 定义 `TECHNIQUE_ID = "tech_alchemist_mix_potion"`，提供 `is_mix()`、`recipes()`、`resolve()` 与兼容 JSON 整值 `float` 的 `available()`，无副作用、不读写存档。 |
| [battle_alchemy_mix.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/battle_alchemy_mix.gd) | 战斗调合事务结算器 (`RefCounted`，对应概念 `alchemy_mix_resolver.gd`) | 绑定单场 `BattleModel` 与 `GameState.party_runtime` 身份，复核 `alchemist` 实时解锁/JLV/存活状态，原子执行两份材料扣减、HP 回复与 `stamina` 累加，随后发出 `inventory_changed` 通知。 |
| [job_skill_resolver.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/job_skill_resolver.gd) | 技能目录投影层 | 将 `tech_alchemist_mix_potion` 的战斗菜单目标范围统一投影为 `"single_friend"`，保持其余炼金/药师特技投影不变。 |
| [battle_mix_picker.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/theme/ui/ItemDialog/battle_mix_picker.gd) | 战斗双材料选择面板 (`Control`，对应概念 `alchemy_mix_picker.gd`) | 覆盖于 `ItemDialog` 之上（`z_index = 70`），提供两个 `OptionButton` 材料槽位、同料预留计数 `_remaining()`、实时配方预览与封闭键盘焦点环，仅输出 `Array[String]` 材料对，不扣减库存。 |
| [item_dialog.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/theme/ui/ItemDialog/item_dialog.gd) | 特技弹窗宿主接点 | 通过 `_mix_canonical_entry()` 与 `_mix_source_current()` 校验施术者资格，拦截 `tech_alchemist_mix_potion` 打开 `_mix_picker`，并在收到 `submitted` 后附带 `mix_material_ids` 进入友方目标选择。 |
| [battle_combat_system.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/battle_combat_system.gd) | 战斗核心分发层 | 管理 `_alchemy_mix` 的 `bind()`、`advance_wave()`、`retire()`、`end_action()` 生命周期，并在 `player_use_job_skill()` 通用 MP 扣费前优先分流至 `_alchemy_mix.execute()`。 |
| [battle_scene_actions.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_actions.gd) | 战斗场景动作演出与换档守卫 | 在 `_resolve_player_job_support()` 中构造 `mix_source_is_current` 闭包，拦截 `player_use_job_skill()` 期间因同步库存通知引发的换档/离树，阻止旧场景继续记忆动作或推进时间轴。 |

---

## 3. V1 纯表配方与 JSON `float` 库存冷读兼容 (`alchemy_mix_data.gd`)

### 3.1 V1 公开基础配方表

[alchemy_mix_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/alchemy_mix_data.gd) 的 `recipes()` 每次返回全新深拷贝数组，防止 UI 层预览篡改污染后续正式结算。V1 固定开放两条基于现有 `json/item/item.json` 正式道具 ID 的恢复配方（遵循交换律 $\text{Mix}(A, B) \equiv \text{Mix}(B, A)$）：

| 配方 ID (`id`) | 产物名称 (`name`) | 材料组合 (`material_ids`) | 合并需求 (`requirements`) | 回复效果 (`heal_hp` / `full_heal`) | 目标 (`target`) | 说明 (`description`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `mix_potion_plus` | **超级回复剂** | `["1", "1"]`（恢复药 ×2） | `{"1": 2}` | `heal_hp: 200`, `full_heal: false` | `single_friend` | 消耗两份恢复药，为一名存活同伴回复 200 点 HP。 |
| `mix_x_potion` | **绝品回复剂** | `["1", "2"]`（恢复药 + 高级恢复药，顺序无关） | `{"1": 1, "2": 1}` | `heal_hp: 0`, `full_heal: true` | `single_friend` | 消耗恢复药和高级恢复药，为一名存活同伴回满 HP。 |

- **严格输入契约 (`resolve(material_ids)`)**：
  - `material_ids` 必须为 `Array` 且长度严格等于 `2`；
  - 数组内每个元素必须为 `String`（拒绝数值 `1`、`2` 或未知 ID），且取值属于 `["1", "2"]`；
  - 内部复制并调用 `ordered.sort()` 后匹配 `recipe.material_ids`；不匹配或入参非法一律返回空字典 `{}`。
- **技能识别契约 (`is_mix(entry)`)**：
  - 接纳 `String` 与 `StringName` 两种类型的 `entry.get("technique_id", "")`，只要等于 `"tech_alchemist_mix_potion"` 即判定为调合请求，防止 `StringName` 绕过双材料事务退回免费通用回复。

### 3.2 正式 JSON 冷读 `float` 库存兼容 (`available(material_ids, inventory)`)

当玩家通过 `GameState.persist_save_records()` 将存档写入 `save_records.json`，并在新进程或 `LoadSave._load_record()` 中通过 `JSON.parse` 恢复时，`GameState.inventory` 中的数量字段在 GDScript 运行时会被解析为 `TYPE_FLOAT`（例如 `2.0`、`3.0`）。

为保证真实读档后无需额外转换即可直接调合，同时拒绝损坏数据，[alchemy_mix_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/alchemy_mix_data.gd) 第 31–39 行实现了以下只读校验规则：

```gdscript
static func available(material_ids: Variant, inventory: Dictionary) -> bool:
	var recipe := resolve(material_ids)
	if recipe.is_empty(): return false
	for id: String in recipe.requirements:
		var count: Variant = inventory.get(id, 0)
		# 正式JSON冷读保留整值float；不钳制、不强转坏值或重写未消费键。
		if not (count is int or count is float): return false
		if not is_finite(float(count)) or count > 9999 or count < int(recipe.requirements[id]) or floorf(float(count)) != float(count): return false
	return true
```

1. **合法接受范围**：`count` 为 `int` 或 `float`，满足 `is_finite(float(count))`、整数性 `floorf(float(count)) == float(count)`，且处于 `[recipe.requirements[id], 9999]` 闭区间内（支持 `int` 与整值 `float` 混合持有）。
2. **拒绝范围**：布尔值、字符串、负数、非整数小数（如 `2.5`）、`NaN`/`Inf` 以及超过库存上限 `9999` 的异常值一律返回 `false`。
3. **未消费键原类型保持**：`available()` 完全只读；在 `battle_alchemy_mix.gd` 实际扣料时，仅对本次消耗的 `id` 将剩余量写回 `int`（若归零则 `erase(id)`），未参与本次配方的其余库存键保持原有的 `float` 或 `int` 类型不变。

---

## 4. 战斗 UI 选材与原子事务结算

### 4.1 双材料选择器 (`battle_mix_picker.gd` & `item_dialog.gd`)

```mermaid
sequenceDiagram
    participant Player as 玩家输入
    participant Dialog as ItemDialog
    participant Picker as BattleMixPicker
    participant Cmd as BattleCommand
    participant Scene as BattleScene / BattleCombatSystem

    Player->>Dialog: 在特技页确认 tech_alchemist_mix_potion
    Dialog->>Dialog: _mix_canonical_entry() 复核 alchemist 解锁与 JLV>=1
    Dialog->>Picker: _open_mix_picker() 挂载 BattleMixPicker(z_index=70)
    Picker->>Picker: 首展自动预选有货材料，实时计算 _remaining(id, slot)
    Player->>Picker: 调整材料1/材料2，点击「选择同伴」(_on_accept)
    Picker->>Dialog: submitted.emit(["1", "2"])
    Dialog->>Dialog: 校验 _mix_source_current() 与 MIX_DATA.available()
    Dialog->>Cmd: begin_action_target_selection("skill", request + mix_material_ids)
    Player->>Scene: 选择存活友方目标并确认
    Scene->>Scene: _resolve_player_job_support() -> _alchemy_mix.execute()
```

1. **同料占用预留 (`_remaining(id, slot)`)**：
   - 在 [battle_mix_picker.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/theme/ui/ItemDialog/battle_mix_picker.gd) 第 128–129 行：
     `GameState.get_item_count(id) - (1 if _selected_ids[1 - slot] == id else 0)`
   - 当背包仅有 1 份恢复药（ID `"1"`）且槽位 1 已选中 `"1"` 时，槽位 2 中恢复药的「此格可用」实时显示为 `0` 并置为 `disabled`，从 UI 源头阻止拿 1 份同 ID 材料充当 2 份提交。
2. **两阶段取消 (`handle_cancel_input`)**：
   - 若任一 `OptionButton` 的原生下拉弹窗（`get_popup().visible`）正处于展开状态，首次按 `Esc`/右键仅关闭下拉弹窗并将焦点归还该 `OptionButton`；
   - 当下拉弹窗均关闭时，按取消才退出选材层，回到特技列表的「调合药剂」条目并恢复焦点。
3. **零信任载荷传递**：
   - UI 提交仅在正規技能条目副本上附带 `request["mix_material_ids"] = material_ids.duplicate()`；不携带任何客户端计算的回复量、MP 消耗或目标范围。

### 4.2 结算资格复核与先扣料后通知顺序 (`battle_alchemy_mix.gd`)

在 [battle_alchemy_mix.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/battle_alchemy_mix.gd) 的 `execute()`（第 43–81 行）中，结算严格遵循以下步骤：

1. **来源与行动锁校验**：
   - 校验 `not _executing` 且 `_current(model)` 为真（核对 `_model` 弱引用、`is_same(_owner, GameState.party_runtime)`、`_cycle == GameState.cycle_index`、`_encounter` 与 `_party` 身份）；
   - 校验施术者 `actor.can_take_action()`、未处于 `"confuse"`（混乱）、目标 `target.is_alive()` 且未处于龙骑士跳跃离场状态（`target.pending_jump.is_empty()`）；
   - 校验单次行动防重入锁 `not _used.has(actor.get_instance_id())`（该锁直到时间轴收尾调用 `end_action(actor)` 时才释放）。
2. **双重实时职业资格校验**：
   - 不仅检查战斗快照 `actor.monster_data.get("job", {}).get("current_job", "") == "alchemist"`，还同步核对运行态 `GameState.party_runtime[actor.id].get("job_id", "") == "alchemist"`；
   - 调用 `job_mastery_rules.gd` 的 `allowed(actor.id, "alchemist", StoryManager.get_unlocked_jobs())` 核对剧情解锁，并通过 `Eligibility.integer(..., 1, 20)` 同时校验运行态当前 `job_level`、`jobs.alchemist.level` 与战斗快照 `job_level` 均为 `[1, 20]` 合法整数。
3. **满血与无效治疗拦截**：
   - 计算实际可回复量 `heal = mini(target.max_hp - target.hp, target.max_hp if recipe.full_heal else int(recipe.heal_hp))`；
   - 若 `heal <= 0`（目标已满血），立即返回 `_reject("目标无需回复HP")`（`invalid_job_skill: true, applied: false`），**不扣除材料、不消耗行动轮、不扣 MP**。
4. **原子状态落定与尾置信号通知**：
   - 在发出任何信号之前，同步完成：
     1. 置 `_executing = true` 与 `_used[actor.get_instance_id()] = true`；
     2. 扣减 `GameState.inventory` 中的两份材料（归零则删除键）；
     3. 增加 `target.hp += heal` 与 `actor.add_stamina(stamina_gain)`；
   - 所有数值落定后，才触发 `GameState.inventory_changed.emit()`，并在每次调用 `model.notify_actor_changed()` 前再次检查 `_current(model)`。

---

## 5. 场景切档守卫 (`battle_scene_actions.gd`)

由于 `GameState.inventory_changed` 是全局信号，外部监听者在收到该信号时可能同步触发读档、切换周目或销毁当前战斗场景。若不加拦截，`BattleScene._resolve_player_job_support()` 在 `player_use_job_skill()` 返回后会继续向已失效的旧场景写入自动战斗记忆（`_remember_action`）、播放治疗反馈并推进旧时间轴。

为此，[battle_scene_actions.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_actions.gd) 第 433–458 行专门针对 `TECHNIQUE_ID`（`"tech_alchemist_mix_potion"`）构建了 11 维度的 `mix_source_is_current` 闭包守卫：

- **捕获快照**：在发起动作前冻结 `source_owner = GameState.party_runtime`、`source_cycle`、`source_encounter`、`source_model`、`source_combat`、`source_scene`、`source_index`、`source_actor` 与生命代数 `source_epoch = source_actor.death_epoch`。
- **双重拦截点**：
  1. 在 `_set_command_input_enabled(false)` 之后、`player_use_job_skill()` 之前核对一次；
  2. 在 `player_use_job_skill()` 返回后、`complete_prediction_command()` 与 `_remember_action()` 之前立即再次核对 `mix_source_is_current.call()`。
- **效果**：一旦库存信号回调期间发生了换档（`not is_same(source_owner, GameState.party_runtime)`）、切周目、换场景或施术者死亡代数变化，A 档的材料扣减与 HP 回复已在核心层原子完成，而旧场景立即静默 `return` 中止后续收尾，绝不污染新档 B 的状态或时间轴。

---

## 6. V2 配方矩阵路线图与药师 `apothecary` 药效倍率待裁边界

### 6.1 V1 已实现与 V2 规划配方矩阵边界对照

根据 [game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md) 与 [game/battle/CHEMIST_MIX_FORMULA_MATRIX_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/battle/CHEMIST_MIX_FORMULA_MATRIX_SPEC.md)，调合系统的完整设计包含高阶恢复、状态净化、生体突破（等级超频/HP 翻倍）与暗黑物质进攻四大类。当前代码与后续 V2 扩展的边界如下：

| 维度 | V1 已上线状态（`a486a8b38`） | V2 路线图规划（未实现 / 待合同） |
| :--- | :--- | :--- |
| **承载职业与入口** | 炼金术士 `alchemist` JLV1 特技 `tech_alchemist_mix_potion` | 待裁定是否向药师 `apothecary` 开放或升级为独立战斗指令 |
| **可用材料池** | 正式物品 ID `"1"`（恢复药）、`"2"`（高级恢复药） | 扩展以太、圣灵药、不死鸟之尾（`"7"`）、解毒药（`"4"`）、金针（`"6"`）及待新增目录的龙之牙、暗黑物质、龟壳 |
| **有效配方数** | 2 条：`mix_potion_plus`（`1+1` → +200 HP）、`mix_x_potion`（`1+2` → 满 HP） | 15～64 格完整矩阵（复生灵药、万能灵药、巨人之药、龙之力量、暗黑耀斑等） |
| **目标范围支持** | 仅存活友方单体（`single_friend`） | 扩展倒地友方单体（复活类）、友方全体（`all_friends`）、敌方单体/全体（进攻投掷类） |
| **生体突破与 Buff** | 不涉及属性上限或临时等级修改 | 需在 `BattleActorStats` 扩展战斗内临时等级加成（`+20 Lv`）与战斗内 `max_hp` 翻倍乘区 |
| **百科与未知配方** | 面板底部直接明文列出 2 条配方说明 | 首次合成前显示 `???`，合成成功后写入调合百科持久化记录 |

### 6.2 药师 `apothecary` 战斗药效倍率待裁定阻塞说明

根据 [docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md) 第五节，与调合紧密相关的 **药师战斗道具药效被动（`battle_pharmacology` / 药理学）** 当前处于 **「规则/数据冲突 · 阻塞待裁」** 状态，严禁在未获真人裁定前私自编码：

1. **倍率数值冲突**：
   - `game/battle/PHARMACY_DRINK_AND_AUTO_POTION_SPEC.md` 与 `game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md` 规定药理学使恢复类道具效果提升 **100%（即 `×2.0`）**；
   - `game/battle/JOB_RULES_48.md` 则规定药师（`apothecary`）本职药效倍率为 **`×1.5`**、职业精通继承倍率为 **`×1.25`**。
2. **职业解锁来源缺失**：
   - 在当前 `json/job/jobs.json`、初始晶石、各章节晶石及 `json/story/story.json` 中，均**未配置 `apothecary` 的正式剧情/晶石解锁来源**（仅 `alchemist` 拥有正式解锁入口）。
3. **V1 隔离原则**：
   - 在 V1 中，`tech_alchemist_mix_potion` 的恢复量严格取 `alchemy_mix_data.gd` 中的固定规范值（`200` 或 `target.max_hp`），不叠加任何药理学倍率乘区；`BattleCombatSystem.player_use_battle_item` 普通道具链路亦保持原状，待真人裁定 `apothecary` 的唯一解锁节拍与药效倍率（`×1.5` 或 `×2.0`）后再接入 V2。

---

## 7. 验证证据与已知限制

### 7.1 分相验证闭环记录

| 验证阶段 | 证据路径 (`docs/verification/restart-20261027-*`) | 通过指标 | 覆盖重点 |
| :--- | :--- | :--- | :--- |
| **D02 核心与生命周期** | `D02/alchemy-mix-v1-20261030/HANDOFF.md` | Headless `49/49` (`exit 0`，零诊断，SQL 守恒) | 无序配方、同料数量、坏形状/越界库存、200HP 截断、满血/倒地/跳跃拒绝、0MP、防重入、转职/低 JLV 撤权、换波保留、同步换档守卫。 |
| **D02 场景切档守卫** | `D02/alchemy-mix-scene-guard-20261030/` | Headless `6/6` + `7/7` (`exit 0`，零诊断) | `battle_scene_actions.gd` 库存通知同步换 B 档后阻止旧场景 `_remember_action` 与时间轴收尾，`StringName` 规范识别。 |
| **D02 JSON `float` 冷读** | `D02/alchemy-mix-json-cold-20261030/HANDOFF.md` | Headless `21/21` (`exit 0`，零诊断) | 真实 `persist_save_records()` → `_read_save_records_json()` → `LoadSave._load_record()` 冷读恢复 `float(2.0)` 库存后的调合可用性与未消费键原类型保持。 |
| **D09 选材面板 UI** | `D09/alchemy-mix-v1-20261030/` | `25/25` (`exit 0`，零诊断) | `BattleMixPicker` 打开、同料可用量预留、预览更新、两段式取消、失源自动关闭。 |
| **T01 原生视口与鼠标选材** | `T01/alchemy-mix-native-json-v2-metal-20261030` | Metal V2 `7/7` (`exit 0`，零诊断) | 真实视口渲染、原生鼠标下拉选材与 JSON `float` 库存端到端施放（注：旧源键盘合成事件注入原生 `PopupMenu` 第二项 `15/16` 保留原红记录）。 |
| **T02 战果同步与新进程冷读** | `T02/alchemy-mix-v1-20261030` | Producer `51/51` + Cold `12/12` (`exit 0`，零诊断) | 完整七源下 UI 选材→战斗结算→战果同步→SavePage 正式写盘→新 PID 冷读恢复全链路验证。 |

### 7.2 已知限制

1. **原生 `OptionButton` 跨窗口键盘合成事件限制**：Godot 原生 `OptionButton` 内部 `PopupMenu` 为独立子窗口，在自动化测试中通过鼠标选择与信号回调已完整验证通过，但跨子窗口合成键盘 `Down`/`Enter` 选择第二项未作自动化通过声明。
2. **配方范围**：V1 仅包含恢复药（`"1"`）与高级恢复药（`"2"`）构成的 2 条单体恢复配方；攻击性调合、复活调合、群体调合及场外铁匠重铸均属后续版本范畴。
