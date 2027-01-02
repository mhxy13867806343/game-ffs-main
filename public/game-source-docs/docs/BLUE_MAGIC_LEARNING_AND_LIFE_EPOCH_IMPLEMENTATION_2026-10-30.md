# 蓝魔法受击领悟与施放 V1、连续存档链、生命代数守卫与水母涅槃接续实现规范（2026-10-30）

> 2026-12-12 更新。新档完成骑士剧情只授骑士，触碰骑士晶石另授青魔道士，旧版骑士档按版本迁移。吸血由影乡原战或晶石研习战习得。实测覆盖战斗、菜单、飘字与三类存读，详见[青魔研习记录](verification/blue_magic_learning-20261212/README.md)。其余法术未加入学习目录。

> **关联文档**：  
> - 青魔法领悟与魔兽特技系统规范：[game/world/BLUE_MAGIC_LEARNING_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/BLUE_MAGIC_LEARNING_SPEC.md)  
> - 青魔法受击交互与学习管线规范：[game/battle/BLUE_MAGIC_INTERACTION_AND_LEARNING_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/battle/BLUE_MAGIC_INTERACTION_AND_LEARNING_SPEC.md)  
> - 青魔法 30 门全书规范：[game/battle/BLUE_MAGIC_FULL_SPELLBOOK_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/battle/BLUE_MAGIC_FULL_SPELLBOOK_SPEC.md)  
> - 存读档与三通道持久化规范：[game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md)  
> - D10 研发与验证交接记录：[docs/verification/restart-20261027-D10/HANDOFF.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/verification/restart-20261027-D10/HANDOFF.md)  
> - 待办与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与 V1 架构定位

在《最终幻想 5》（FF5）与《最终幻想：维度》（FF Dimensions）中，**青魔法（Blue Magic / ラーニング）**要求我方青魔道士亲身承受特定魔物招式并生还，在战斗胜利或成功逃跑后永久录入全队共享的「青魔法全书」。本项目在 **2026-10-30（随 `274dfc0ed` 42 源联合快照及后续生命代数/水母涅槃接续增量）** 落地了 **蓝魔法受击领悟与施放 V1** 的完整闭环：

1. **V1 唯一获批招式与精确指纹绑定（`shadow_parasite_fragment` → `blue_vampire`）**：
   - 不凭技能同名模糊匹配，严格绑定第 21 章影乡寄生体 Boss 战（`shadow_isle_parasite`）召唤小体 **`shadow_parasite_fragment`（影之寄生体分裂体）** 的第 `0` 号目录动作 `{"kind": "physical", "name": "寄生吸血", "target": "single_party", "lifesteal_percent": 50, "every": 4}`；
   - 我方现职 `blue_mage`（青魔道士）受该招式造成实际正伤害（`actual_damage > 0`）且**当招未死（`death_epoch` 未递增）并存活**，在战斗胜利或成功逃跑后永久解锁全队共享蓝魔法 **`blue_vampire`（吸血）**。
2. **蓝魔法「吸血（`blue_vampire`）」独立施放公式**：
   - 区别于敌方按伤害 50% 吸血，我方施放 `blue_vampire` 消耗 **`2 MP`**，对敌方单体造成**目标缺失生命值一半（`floor((target.max_hp - target.hp) / 2.0)`）**的基础伤害，并将经模型伤害守卫结算后的实际伤害量等额吸回给施术者。
3. **跨岗位真实连续存档链（`P25 -> D03 B1 -> D10 B2 -> T02`）**：
   - 实现 `GameState.blue_magic_unlocked` 在正式存档（`save_records.json`）、场内中断档（`interrupt.cfg`）、场景自动档（`SceneAutosave`）与新周目（`new_game_plus.gd`）中的严格预检与继承，并通过 `D03 捕狼存档 B1 -> D10 受击习得并施放吸血存档 B2 -> T02 新进程冷读与 NG+ 进 cycle 3` 30/30 验证闭环。
4. **同场施术者死亡自动复活生命代数（`actor_epoch`）守卫与水母涅槃接续修复**：
   - 当青魔道士施放 `blue_vampire` 击杀带有死亡自爆/放电反噬的敌人（如伏特水母）并触发个人装备 `2121` 自动复活（使 `actor.death_epoch` 从 `0` 升至 `1`）时，`blue_magic_learning_runtime.gd` 立即中止旧生命的吸血回血并标记 `context_retired = true`；
   - `battle_scene_actions.gd` 随后精确撤除旧生命的预测指令票据（`complete_prediction_command(prediction_command, false)`）并调用 `_finish_action_resolution()` 释放行动锁，确保复活后的新生命（`epoch 1`）在同一场战斗中能够继续正常接收下一条 GUI 战斗指令。

---

## 2. 核心模块与职责矩阵

| 层级 | 模块路径 | 核心职责 |
| :--- | :--- | :--- |
| **蓝魔目录与动作指纹层** | [blue_magic_learning_catalog.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/blue_magic_learning_catalog.gd) | 定义 V1 唯一获批蓝魔 `ID = "blue_vampire"`、来源物种 `SOURCE_ID = "shadow_parasite_fragment"`、第 0 动作完整字典 `SOURCE_ACTION`、匹配函数 `learned_from()` 及法术面板条目 `entry()`。 |
| **共享书库纯校验层** | [blue_magic_learning_library.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/blue_magic_learning_library.gd) | 提供无副作用的载荷校验 `read_payload()` 与合并函数 `merged_payload()`：兼容旧档缺键为空数组 `[]`，严格拒绝非数组、空串、未知 ID 或重复 ID。 |
| **单场战斗受击会话层** | [blue_magic_learning_session.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/blue_magic_learning_session.gd) | 维护单场战斗的受击候选队列 `_pending`：提供 `begin()`、`observe_action()`、`observe_hit()`、`pending_ids()`、`resolve()`、`retire()`，核验当招存活与 `death_epoch_before == target.death_epoch`。 |
| **运行投影与施法结算层** | [blue_magic_learning_runtime.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/blue_magic_learning_runtime.gd) | 核验 `blue_mage` 双重职业身份 `qualified()`、投影法术列表 `entries()`、执行 `blue_vampire` 扣 MP/扣血/吸血及 `actor_epoch` 三阶段守卫 `cast()`、结算终局合并书库 `finish()`。 |
| **战斗模型与系统接线层** | [battle_model.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/models/battle_model.gd)<br/>[battle_combat_system.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/battle_combat_system.gd)<br/>[job_magic_access.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/job_magic_access.gd) | 在 `BattleModel.load_battle_data()` 首入口提前绑定 `blue_learning.begin()`；在敌方物理攻击结算后反击前调用 `observe_action()`；在 `job_magic_access.gd::tabs_for_character()` 投影「青魔法」标签页；在 `player_cast_magic()` 分流 `blue_vampire`。 |
| **战斗场景终局与涅槃接续层** | [battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd)<br/>[battle_scene_actions.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_actions.gd) | 在战斗胜败（`battle_scene.gd`）与成功逃跑（`battle_scene_actions.gd`）时调用 `finish()` 更新 `GameState.blue_magic_unlocked`；在 `_resolve_player_magic()` 中处理同场复活后的旧票据撤销与行动锁释放。 |
| **中央状态、三通道存档与 NG+ 层** | [game_state_var.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/gdvar/autoload/game_state_var.gd)<br/>[game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd)<br/>[new_game_plus.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) | 维护 `GameState.blue_magic_unlocked: Array[String]`，在三通道存读档出入站与 `NewGamePlus.preview()` / `begin()` 中执行 `blue_magic_learning_library.gd` 严格预检与跨周目保留。 |

---

## 3. 受击领悟判定链与提前会话绑定 (`blue_magic_learning_catalog.gd` & `blue_magic_learning_session.gd`)

### 3.1 唯一获批招式指纹 (`blue_magic_learning_catalog.gd`)

```gdscript
const ID := "blue_vampire"
const SOURCE_ID := "shadow_parasite_fragment"
const SOURCE_ACTION := {"kind":"physical", "name":"寄生吸血", "target":"single_party", "lifesteal_percent":50, "every":4}

static func learned_from(species: String, action_index: int, action: Dictionary) -> String:
	return ID if species == SOURCE_ID and action_index == 0 and action == SOURCE_ACTION else ""
```

- 在 [battle_combat_system.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/battle_combat_system.gd#L1635-L1639) 敌方物理招式结算完成、我方反击触发之前，系统复制一份 `blue_action` 并擦除运行期临时注入的 `_mastery_single_action` 与 `_mastery_guard_checked` 标记，随后调用：
  ```gdscript
  model.blue_learning.observe_action(enemy, target, 0, blue_action, {
      "hit": actual_damage > 0,
      "effective": actual_damage > 0,
      "death_epoch_before": receiver_epoch
  })
  ```

### 3.2 六重受击领悟门禁 (`blue_magic_learning_session.gd::observe_hit()`)

我方角色受击后加入本场待习得候选列表 `_pending`，必须同时通过以下六项校验（第 38–51 行）：
1. **会话有效与未重复**：`current() == true`（`_model` 有效、`is_same(_owner, GameState.party_runtime)`、`_cycle == GameState.cycle_index`）、`spell_id in _allowed` 且 `not _pending.has(spell_id)`；
2. **真实场上演员身份**：`model.get_enemy(source.instance_index) == source` 且 `model.get_party_actor(target.instance_index) == target`；
3. **真实正伤害命中**：`receipt.get("hit") === true` 且 `receipt.get("effective") === true`（严格 `bool` 类型；闪避、护盾格挡归零或 `0` 伤害不触发领悟）；
4. **当招未死且未触发死后复活（核心规则）**：`receipt.get("death_epoch_before") is int and receipt.death_epoch_before == target.death_epoch`。若角色在承受该招式时 HP 归零（导致 `battle_actor_stats.gd::apply_damage()` 将 `target.death_epoch += 1`），**即便随后立刻被自动复活饰品（如 `2121`）救起，其 `target.death_epoch` 也已大于 `death_epoch_before`，严格拒绝领悟**；
5. **结算后生还且无致命异常**：`target.hp > 0`、`target.is_alive() == true`，且未处于 `"petrify"`（石化）、`"death"`（即死）或 `"banish"`（放逐）状态；
6. **双重 `blue_mage` 现职校验**：`GameState.party_runtime[target.id].get("job_id") == "blue_mage"` 且 `target.monster_data.get("job", {}).get("current_job") == "blue_mage"`。

### 3.3 `BattleModel.load_battle_data()` 首入口提前绑定守卫

在早期的静态候选中，若 `blue_learning.begin()` 仅在首次受击时懒初始化，当第一次受击伤害触发的 `actor_changed` 信号回调在同步通知中将 `GameState.party_runtime` 替换为新存档 B（且恰好对象引用被复用或晚绑定）时，晚执行的 `begin()` 会错误地把旧 A 档的受击回执绑定到新 B 档名下。

为此，在 [battle_model.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/models/battle_model.gd#L107) 的 `load_battle_data()` 入口处提前执行：

```gdscript
blue_learning.begin(self, preload("res://gdscripts/data/blue_magic_learning_catalog.gd").ids())
```

由于 `begin()` 规定 `if _model != null or _retired or model == null: return`（单次不可重绑），一旦在首次受击的 `actor_changed` 回调中发生换档，`observe_hit()` 内部的 `current()` 检查会立即发现 `not is_same(_owner, GameState.party_runtime)` 并调用 `retire()` 永久作废该会话，彻底杜绝跨档串入候选。

### 3.4 战斗终局结算分流 (`resolve()` & `finish()`)

- **胜利或成功逃跑入库**：
  - 战斗胜利时（[battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd#L186-L187)）传入 `"victory"`；
  - 战斗成功逃跑时（[battle_scene_actions.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_actions.gd#L216-L217)）传入 `"escaped"`（注：影之寄生体分裂体所在的 Boss 战本身配置了 `can_escape = false`，若逃跑被拒则不调用 `finish()`，`_pending` 候选继续保留在本场会话中等待最终胜利）；
  - `blue_magic_learning_runtime.gd::finish()` 先校验当前 `GameState.blue_magic_unlocked` 合法，再将 `session.resolve(outcome)` 合并入库并强制调用 `session.retire()`。
- **战败或异常退场丢弃**：当 `outcome == "defeat"` 时，`session.resolve("defeat")` 返回空数组 `[]` 并退役会话，本场未结算的候选全部丢弃。

---

## 4. 蓝魔法投影、施放公式与生命代数（`actor_epoch`）守卫

### 4.1 菜单与战斗魔法栏投影 (`job_magic_access.gd` & `blue_magic_learning_runtime.gd`)

在 [job_magic_access.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/job_magic_access.gd#L64-L71) 的 `tabs_for_character(character_id, current_job_id)` 中，当角色当前职业 `job_id == "blue_mage"` 时：
1. 构造临时 `BattleActorStats` 并调用 `blue_magic_learning_runtime.gd::entries(actor, GameState.blue_magic_unlocked)`；
2. 若 `GameState.blue_magic_unlocked` 合法且包含 `"blue_vampire"`，返回单独的分类标签页 `[{"name": "青魔法", "entries": [CATALOG.entry()]}]`；
3. 若尚未习得任何青魔法，返回空列表 `[]`（不显示未习得的占位项）；非 `blue_mage` 职业亦不投影青魔法标签。

### 4.2 `blue_vampire` 施放结算与三阶段 `_current()` 生命代数守卫 (`blue_magic_learning_runtime.gd::cast()`)

```mermaid
sequenceDiagram
    participant Actions as BattleSceneActions
    participant Combat as BattleCombatSystem
    participant Runtime as BlueMagicLearningRuntime
    participant Model as BattleModel / Actor

    Actions->>Combat: player_cast_magic(entry="blue_vampire", target_index, "enemy", party_index)
    Combat->>Runtime: cast(model, party_index, enemy_index, "blue_vampire", blue_magic_unlocked)
    Runtime->>Runtime: 校验 qualified(actor)、target.is_alive()、!magic_locked、!silence、mp >= 2
    Runtime->>Runtime: 冻结 owner, cycle, actor_epoch = actor.death_epoch
    Runtime->>Runtime: 计算 raw = floor(max(0, target.max_hp - target.hp) / 2.0)
    Runtime->>Model: actor.mp -= 2; model.actor_changed.emit(actor)
    Runtime->>Runtime: 守卫 1: _current(model, actor, target, owner, cycle, actor_epoch)?
    alt 扣 MP 回调中换档或施术者阵亡复活 (actor.death_epoch != actor_epoch)
        Runtime-->>Combat: {"applied": true, "context_retired": true, "hits": []}
    else 守卫 1 通过
        Runtime->>Model: damage = model.apply_damage_to_enemy(enemy_index, raw)
        Runtime->>Runtime: 守卫 2: _current(model, actor, target, owner, cycle, actor_epoch)?
        alt 敌方受击反噬/死亡放电致施术者阵亡或自动复活 (actor.death_epoch != actor_epoch)
            Runtime-->>Combat: {"applied": true, "context_retired": true, "hits": []} (不向新生命吸回血)
        else 守卫 2 通过 (即便目标敌已死亡仍允许吸回已造成伤害)
            Runtime->>Model: heal = model.apply_heal_to_party(actor_index, damage)
            Runtime->>Runtime: 守卫 3: _current(model, actor, target, owner, cycle, actor_epoch)?
            alt 治疗回调中换档或施术者生命代数变化
                Runtime-->>Combat: {"applied": true, "context_retired": true, "hits": []} (抑制旧终局广播)
            else 守卫 3 通过
                Runtime-->>Combat: {"applied": true, "party_index": actor_index, "magic_name": "吸血", "hits": [{"enemy_index": enemy_index, "damage": damage, "self_heal": heal}], "blue_magic": true}
            end
        end
    end
```

- **核心守卫逻辑（[`blue_magic_learning_runtime.gd::_current()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/blue_magic_learning_runtime.gd#L48-L49)）**：
  ```gdscript
  static func _current(model: BattleModel, actor: BattleActorStats, target: BattleActorStats, owner: Dictionary, cycle: int, actor_epoch: int) -> bool:
      return actor.death_epoch == actor_epoch and is_same(owner, GameState.party_runtime) and cycle == GameState.cycle_index and model.get_party_actor(actor.instance_index) == actor and model.get_enemy(target.instance_index) == target and qualified(actor)
  ```
- **为什么必须核对 `actor.death_epoch == actor_epoch`**：
  - 在 `actor.mp -= 2` 发出 `model.actor_changed` 信号时，或 `model.apply_damage_to_enemy(enemy_index, raw)` 击杀带有死亡反噬（如伏特水母死亡放电）的敌人时，施术者可能在同一调用栈内承受反噬致死（`death_epoch` 从 `0` 变为 `1`）并触发个人装备 `2121` 自动复活（恢复少量 HP）；
  - 若不校验 `actor.death_epoch == actor_epoch`，属于**上一条生命（`epoch 0`）**的付费施法会继续向**复活后的新生命（`epoch 1`）**注入 `apply_heal_to_party(actor_index, damage)`，甚至在换档回调后错误发出旧战斗的 `battle_finished` 胜利信号并污染新档 SQLite。

---

## 5. 水母涅槃（死亡放电 + 自动复活）同场下一指令接续修复 (`battle_scene_actions.gd`)

### 5.1 缺陷成因（水母涅槃自然接续 RED）

当塞拉（`sera`，现职 `blue_mage`，穿戴 `2121` 具备一次自动复活）在场上存在多名敌人（如残血伏特水母 + 森林狼）时施放 `blue_vampire` 击杀伏特水母：
1. 伏特水母触发死亡放电将塞拉击倒（`death_epoch: 0 -> 1`），塞拉立即被 `2121` 自动复活（`HP = 10`），场上森林狼仍存活，战斗并未结束；
2. `blue_magic_learning_runtime.gd::cast()` 在守卫 2 检测到 `actor.death_epoch != actor_epoch`，正确返回 `{"applied": true, "context_retired": true, "hits": []}`；
3. **接续阻断问题**：在修复前，`BattleSceneActions._resolve_player_magic()` 遇到 `context_retired == true` 时直接裸 `return`，导致施法前开启的 `_is_resolving_action = true` 布尔锁、命令面板禁用状态以及 `_combat_system.begin_prediction_command()` 签发的旧生命 `prediction_command` 票据一直悬空未释放。当时间轴继续推进、复活后的塞拉（`epoch 1`）再次满 ATB 尝试点击「防御」或下一条指令时，全被残留的 `_is_resolving_action` 与旧预测票据拦截。

### 5.2 同场新生命精准撤票与解锁协议 (`battle_scene_actions.gd` 第 553–596 行)

在正式收录的 [battle_scene_actions.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_actions.gd#L553-L596)（SHA `7caa719cf4a...`）中，仅针对**同一场战斗、同一场景、同一存档 Owner、同一波次、同一施术者因 `death_epoch` 递增而触发的 `blue_vampire` 退休**，执行严格的双阶段撤票与解锁：

1. **调用前完整上下文快照（第 554–565 行）**：
   - 捕获 `blue_model`、`blue_core`、`blue_command`（`UI/BattleCommand` 实例）、`blue_actor`、`blue_target`、`blue_owner`（`GameState.party_runtime`）、`blue_cycle`、`blue_encounter`、`blue_epoch`（`blue_actor.death_epoch`）、`blue_prediction`（`blue_core._prediction_commands`）、`blue_wave` 与 `blue_book`。
2. **阶段一：核验同场复活并撤销旧生命预测票据（第 568–584 行）**：
   - 当 `result.get("context_retired", false) == true` 时，逐一核对：
     - 请求确为 `entry.get("magic_id") == "blue_vampire"`、`target_side == "enemy"`、`prediction_command > 0`；
     - 当前场景、`blue_model`、`blue_core`、`blue_command` 均在树内、未排队销毁且未发生替换；
     - 未安排战斗结束（`not _battle_end_scheduled`）、未跨波次（`not _advancing_wave`）、`_is_resolving_action == true`；
     - `is_same(blue_owner, GameState.party_runtime)`、`cycle_index == blue_cycle`、`encounter == blue_encounter`、`blue_prediction` 与 `_wave` 未变；
     - `blue_actor` 与 `blue_target` 实例未变，**且 `blue_actor.death_epoch != blue_epoch`（确认发生了同场死亡/复活代数变化）**，同时复活后的 `blue_actor` 仍具备 `blue_mage` 资格、未沉默/封魔、书库未变；
   - 满足上述全部条件后，记录 `revived_epoch = blue_actor.death_epoch`，并调用：
     ```gdscript
     var cancelled: Dictionary = blue_core.complete_prediction_command(prediction_command, false)
     if cancelled.get("status") != "ignored" or cancelled.get("reason") != "not_accepted": return
     ```
     **仅当返回 `{status: "ignored", reason: "not_accepted"}` 时**，证明刚刚撤除的确实是本条未完成的旧生命票据（若通知期间已被外部提前撤票并签发了新票 `nonce 2`，此处会返回 `rejected / no_command` 并立即中止，绝不误清新票）。
3. **阶段二：清理目标光标并重核 UI 信号后释放行动锁（第 585–596 行）**：
   - 调用 `_clear_battle_command_target_selection()` 清理目标选择态；
   - 由于清理目标会同步发射 `enemy_target_selected(-1, "", false)` 信号，若信号回调中发生了换档、替换了 `UI/BattleCommand` 实例、改变了 `revived_epoch` 或签发了新预测票据（`blue_prediction._nonce != prediction_command or not blue_prediction._pending.is_empty()`），立即中止返回，保留后继锁；
   - 若信号后全部上下文仍恒定不变，调用 `_finish_action_resolution()` 释放 `_is_resolving_action` 锁并刷新输入，使复活后的新生命（`epoch 1`）在下一回合能够顺畅执行防御、白魔法或青魔法指令。

---

## 6. 连续存档链（`B1 -> B2 -> T02`）、三通道预检与 NG+ 跨周目继承

### 6.1 三通道存读档预检 (`game_state_save.gd` & `blue_magic_learning_library.gd`)

1. **状态字段与导出**：
   - `GameState.blue_magic_unlocked: Array[String] = []`（定义于 [game_state_var.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/gdvar/autoload/game_state_var.gd#L30)）；
   - 随 `export_clear_progress()`（[game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd#L139)）导出 `"blue_magic_unlocked": blue_magic_unlocked.duplicate()`。
2. **入站与出站全通道强校验**：
   - 入站：`restore_clear_progress()`、`_valid_saved_clear_progress()` 与 `_valid_save_record_fields()` 均调用 `blue_magic_learning_library.gd::read_payload(payload, CATALOG.ids())`。旧版本存档若不含 `"blue_magic_unlocked"` 键，默认视作合法空数组 `[]`；若字段类型非 `Array`、含空字符串、含未批准 ID（非 `"blue_vampire"`）或存在重复项，返回 `{"valid": false}`，在修改任何运行态或 SQLite 表之前**整份拒绝恢复**；
   - 出站：`mark_save_record_available()`（第 110 行）、`mark_interrupt_record_available()`（第 251 行）、`capture_exploration_snapshot()`（第 273 行）、`build_save_record()`（第 1420 行）与 `save_current_to_slot()`（第 1489 行）均在写盘前核验当前 `blue_magic_unlocked` 合法，杜绝写出损坏存档。

### 6.2 新周目（NG+）跨周目书库继承 (`new_game_plus.gd`)

依据《新周目与通关后规范》（`NEW_GAME_PLUS_AND_POSTGAME_SPEC.md` 第 8/70/131 行）关于「继承已研习青魔法」的正式规定，在 [new_game_plus.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) 中：
1. `preview(record)`（第 18–20、45 行）先对所选通关档 B 调用 `read_payload(record, CATALOG.ids())`，若所选档 B 的蓝魔书库损坏则直接返回 `{}` 拒绝开启新周目；校验通过后将 `blue_book.ids.duplicate()` 写入继承预算 `result["blue_magic_unlocked"]`；
2. `begin(record, nightmare_choice)`（第 90 行）在 `GameState.reset_runtime_state()` 重置主线与角色等级至 Lv.1 后，通过 `GameState.restore_clear_progress({..., "blue_magic_unlocked": budget.blue_magic_unlocked})` 将所选通关档 B 已习得的 `["blue_vampire"]` 完整携入新周目（不读取当前运行态 A 档书库）。

### 6.3 42 源跨岗位真实连续存档链（`P25 -> D03 B1 -> D10 B2 -> T02`）

在 2026-10-30 的 `battle42` 联合验收中，严禁手动拼装 JSON 字段，全程通过真实游戏系统完成三代跨进程连续存读档接力：

```mermaid
flowchart LR
    P25["1. D08 记忆家存档 P25\n(index 0 | 含忆纱收据 & STR+1)"] --> D03["2. D03 驯兽师 NG+ 与捕狼\n开启 cycle 2 -> 捕获 forest_wolf\nSavePage 新增 B1 (index 1)\nSHA: 0739db50..."]
    D03 --> D10["3. D10 蓝魔法受击领悟与施放\nLoadSave 读 B1 -> 承受寄生吸血生还\n胜战入库 blue_vampire -> 下一战施放吸血\nSavePage 新增 B2 (index 2)\nSHA: df44d2ab..."]
    D10 --> T02["4. T02 独立新进程冷读与 NG+\n新 PID LoadSave 冷读 B2 (30/30 通过)\n生成通关档 B' -> 开启 NG+ 进入 cycle 3\n全继承 MEM + 捕兽槽 + blue_vampire"]
```

---

## 7. 验证证据与 V2 扩展边界

### 7.1 分相验证闭环记录

| 验证阶段 | 证据路径 (`docs/verification/restart-20261027-*`) | 通过指标 | 覆盖重点 |
| :--- | :--- | :--- | :--- |
| **D10 组件、集成、Save/Cold、禁逃与 NG+ 作者相** | `D10/blue-learning-20261030/formal-release/`<br/>`D10/blue-learning-20261030/save-author/`<br/>`D10/blue-learning-20261030/escape-author/`<br/>`D10/blue-learning-20261030/ng-author/` | 组件 `8/8` + 集成 `5/5` & `5/5` + Save/Cold `7/7` & `4/4` + 禁逃 `8/8` + NG+ `11/11` (`exit 0`) | 精确动作指纹、当招死后复活不误学、Boss 战逃跑被拒保留 `pending`、SavePage 保存与新进程冷读恢复、NG+ 选 B 档继承。 |
| **D10 & T02 `B1 -> B2 -> T02` 连续存档链** | `D10/blue-learning-20261030/root-v4-continuous-producer/`<br/>`T02/battle42-chain-persistence-20261030/` | D10 Producer `29/29` (`exit 0`)<br/>T02 Consumer `30/30` (`exit 0`，零诊断) | 真实消费 D03 `B1` (`0739db50...`) → 受击习得并施放 `blue_vampire` → 产出 `B2` (`df44d2ab...`) → T02 冷读恢复、三类坏载荷拒写、旧档 P25 兼容及 NG+ 进入 `cycle 3`。 |
| **D10 首击换档、治疗换档与 `actor_epoch` 生命代数守卫** | `D10/blue-learning-20261030/first-hit-owner-guard/`<br/>`D10/blue-learning-20261030/heal-return-owner-guard/`<br/>`D10/blue-learning-20261030/actor-life-static-20261030/`<br/>`D10/blue-learning-20261030/actor-life-ui-703-20261030/` | 首击换档 `5/5` & `4/4` + 治疗换档 `5/5` & `3/3` + 生命代数 Core `4/4` & `3/3` + 原 UI `10/10` & `8/8` (`exit 0`) | `load_battle_data` 提前 `begin()`、治疗返回同 `_current` 守卫、扣 MP 或受击反噬触发自动复活（`death_epoch + 1`）时中止旧生命吸血与终局广播。 |
| **D10 & D02 水母涅槃同场下一指令接续修复** | `D10/blue-learning-20261030/jellyfish-nirvana-private-fix-20261030/HANDOFF.md`<br/>`D01/service-restart-20261030/blue-life-continuation-install.json` | 六相：`natural 15/15`、`owner 12/12`、`nonce 13/13`、`command 12/12`、`normalBlue 10/10`、`whiteCure 10/10` (`exit 0`) | 蓝魔击杀水母 → 死亡放电致塞拉阵亡并由 `2121` 自动复活（`epoch 0->1`） → 精确撤旧票并释放锁 → 新生命下一回合原 GUI 防御指令（`nonce 2 / life 1`）正常完成；清目标同步替换 `BattleCommand` 负例不误放后继锁。 |

中央安装提交为 `92d09438c0`。可用 Git 读取该提交中的 `docs/verification/restart-20261027-D01/service-restart-20261030/blue-life-checkpoint.json`，其中记录 T01 在同一受审源上的同场接续 17/17、同步换档 14/14，均退出 0、零诊断。旧索引所列 `e6b0ac5a` 为早期候选。

### 11 月 26 日原战斗命令复核

提交 `b52ed2b9a` 的隔离运行从塞拉的原魔法按钮进入「青魔法」，选择「吸血」和水母目标。吸血消耗 2 MP，击倒原目录水母并触发死亡放电。塞拉由装备 2121 涅槃复活，上一生命的治疗和预测票据均未转入新生命。森林狼仍存活，同一塞拉的下一条原防御指令正常完成。18/18，退出 0，无引擎诊断，私有 SQLite 完整性通过。六张现用放电帧均为 128×128 并含透明通道。

预置纯隔离的已学书库、装备取得、敌组、低血量和首个行动准备，使用原控件信号执行命令。前两次尝试的驱动脚本位于被替换的场景根下，随场景退出，保留日志并修正私有驱动结构。有效日志为 `/private/tmp/codex-d04-cold.uiC8H1/blue3-natural.log`。本次覆盖同场接续，历史换档对照仍以 T01 原证据为准。

### 7.2 V2 待扩展边界（未实现项说明）

根据 [BLUE_MAGIC_LEARNING_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/BLUE_MAGIC_LEARNING_SPEC.md) 与 [docs/verification/restart-20261027-D10/HANDOFF.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/verification/restart-20261027-D10/HANDOFF.md) 第 134–136 行说明，以下原稿规划特性不在 V1 实现范围内，留待后续版本裁定具体数据合同后扩展：

1. **其余 29 门青魔法目录与魔物招式映射**：
   - `BLUE_MAGIC_LEARNING_SPEC.md` 第 3 节与 `BLUE_MAGIC_FULL_SPELLBOOK_SPEC.md` 规划的其余 29 门青魔法（如哥布林飞踢、白之风、迈蒂亚护盾、针千本、5 级即死、臭气等）因多份规范在招式名单、数值公式与魔物 ID 上存在差异，当前 `blue_magic_learning_catalog.gd` 仅批准 `blue_vampire`（1 门）。
2. **被动技能「学习（Learning / ラーニング）」跨职业装备**：
   - 当前 `json/job/jobs.json` 尚未定义正式的「学习」被动能力 ID，因此 V1 仅允许当前职业为 `blue_mage` 的角色在受击生还时领悟青魔法，其他职业暂不支持通过穿戴被动槽习得。
3. **魔兽使「操纵（Control）」协同强制施法**：
   - 驯兽师（`beastmaster`）当前 V1 仅实现了「捕获（Capture）」与「放生（Release）」（见 [BEASTMASTER_CAPTURE_AND_RELEASE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/BEASTMASTER_CAPTURE_AND_RELEASE_SPEC.md)），尚未实现「操纵」敌方魔物向我方青魔道士释放增益型青魔法（如白之风、迈蒂亚护盾）的指令。
4. **即时习得动效与全目录图鉴**：
   - `4ca850330` 已接百科「青魔法卷轴」的当前开放目录，从正式书库读取 0/1 或 1/1。旧独立窗口相为 22/23，单项失败是已隐藏的旧按钮资格。原入口和卷册退回另有窄相记录，见该提交内的 `docs/verification/restart-20261106-T01/blue-scroll-independent-handoff.json`。
   - 受击生还先记录本场 `blue_learning` 候选，战后确认后写入 `GameState.blue_magic_unlocked` 并在结算页提示。头顶金色灯泡 `【LEARNED!】` 和 30 门完整目录面板仍待实现。
