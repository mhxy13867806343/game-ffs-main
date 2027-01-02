# 斗技场单挑战与深渊斗技场训练挑战 V1 实现规范（2026-10-30）

## 1. 背景与定位

在主线第 10 章深渊斗技场（`res://scene/map/coliseum_abyss.tscn`）原有 **49 层深渊连战（`ColiseumAbyssManager`）** 基础上，V1 新增 **「训练单挑（无奖励）」** 模式。该模式允许玩家在看守人（`Keeper`）入口处任选当前队伍（含出战与后备）中的 **1 名存活且未石化成员**，与固定训练对手 **1 级森林狼（`forest_wolf`）** 进行 1v1 实战演练，用于测试职业特技、魔法连携、装备词条与状态结算，同时严格保证 **零奖励、零掉落、零图鉴污染、零捕获与单参战者状态写回**。

---

## 2. 核心模块与职责划分

| 模块路径 | 类/脚本定位 | 核心职责 |
| :--- | :--- | :--- |
| [coliseum_duel_rules.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/coliseum_duel_rules.gd) | 静态规则与纯函数层 | 定义 `SOURCE = "coliseum_training_duel"`、固定对手 `forest_wolf`（Lv.1 / HP 28 / 攻击 10）、参战资格筛选 `eligible_members()`、单人投影 `project_party()` 与零奖励遭遇生成 `build_encounter()`。 |
| [coliseum_duel_session.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/coliseum_duel_session.gd) | 内存会话令牌层 (`RefCounted`) | 存储在 `GameState` 临时元数据 `coliseum_duel_session` 中（绝不落盘至 SQL/JSON/Story 存档），绑定 `_owner`（`is_same`）、`_cycle`、`_serial` 与 `duel_session_id = get_instance_id()`，校验并裁剪战果写回。 |
| [coliseum_duel_modal.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/coliseum_duel_modal.gd) | 模态窗口生命周期守卫 (`Node`) | 挂载于深渊斗技场入口确认框与选人弹窗下，维护 `coliseum_duel_modal_id` 槽位与 `_modal_open` 布尔锁，在换档、周目切换或场景退树时自动静默退休且不误解新弹窗的锁。 |
| [coliseum_abyss_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/coliseum_abyss_scene.gd) | 斗技场场景交互层 | 在看守人 `_offer_entry()` 弹窗增设 `训练单挑（无奖励）` 按钮，串接 `_offer_training_duel()` 选人下拉框、加载器预留（`SceneLoader.enter_battle`）与战斗切场。 |
| [battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd) / [battle_scene_input.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_input.gd) | 战斗入场与三路终局路由 | 入场时通过 `_resolve_encounter_party_members()` 投影 1 名参战者；胜利、战败、逃跑三路统一汇聚至 `_finish_training_duel()`，仅写回该参战者的 HP/MP/异常状态并直接返回 `coliseum_abyss.tscn`。 |
| [beast_capture_runtime.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/beast_capture_runtime.gd) / [job_technique_resolver.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/job_technique_resolver.gd) | 战斗内经济与捕获守卫 | 拦截训练单挑中的猎人「捕获」（提示 `训练单挑不能捕获魔物`），并将盗贼/武器「偷盗」收益强制置零（`gold: 0, item_id: ""`）。 |

---

## 3. 参战资格筛选、模态锁与会话启动流程

### 3.1 候选人与单人投影规则 (`coliseum_duel_rules.gd`)

1. **候选人合并与去重**：
   - 在 [coliseum_abyss_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/coliseum_abyss_scene.gd) 的 `_training_candidates()`（第 220–229 行）中，依次遍历 `GameState.get_battle_party_members()`（当前出战编队）与 `GameState.get_reserve_party_members()`（后备编队），按角色 `id` 去重后交由 `ColiseumDuelRules.eligible_members()` 过滤。
   - **结果**：玩家不仅可以选择当前前排队员，也可以直接挑选后备成员上场单挑，且单挑不会篡改 `StoryManager` 的主线出战/后备编队顺序。
2. **合格参战条件 (`_valid_member`)**：
   - `id` 与 `name` 均为非空字符串；
   - `hp` 为有限数值且 `int(hp) > 0`（阵亡成员不可选）；
   - `statuses` 为数组且**不包含 `"petrify"`**（石化成员不可选）；
   - 若输入列表中出现重复 `id`，`project_party(members, actor_id)` 视为污染数据直接返回空数组 `[]`，拒绝开战。
3. **固定训练遭遇数据 (`build_encounter`)**：
   - `source`: `"coliseum_training_duel"`
   - `duel_actor_id`: 选定角色 ID，`duel_serial`: 会话递增序号
   - `enemies`: `[{"id": "forest_wolf", "name": "森林狼", "level": 1, "hp": 28, "max_hp": 28, "attack": 10, ...}]`
   - `reward`: `{"exp": 0, "gold": 0, "ap": 0}`，`drops`: `[]`
   - `magic_locked`: `false`，`is_boss`: `false`，`is_random`: `false`，`is_melee`: `false`，`pending_respawn`: `false`

### 3.2 双阶段模态窗口与槽位防冲突 (`coliseum_duel_modal.gd`)

深渊斗技场看守人交互包含两级模态窗：
- **第一级（看守人入口窗 `_offer_entry`）**：不占用 `_modal_open` 布尔锁（`owns_boolean_lock = false`），除原有的「进入挑战」（开启 49 层深渊连战）与「取消」外，通过 `dialog.add_button("训练单挑（无奖励）", false, "training_duel")` 注册训练分支。
- **第二级（单挑选人窗 `_offer_training_duel`）**：占用 `_modal_open = true`（`owns_boolean_lock = true`），内含 `OptionButton`（节点名 `"TrainingActorSelect"`），列出所有合格成员（格式：`"%s  Lv.%d  HP %d/%d"`）。
- **槽位与换档守卫**：
  - `ColiseumDuelModal.attach()` 将当前窗口实例 ID 写入宿主元数据 `host.set_meta("coliseum_duel_modal_id", _window_id)`。
  - `_process()` 每帧检查 `_identity_current()`（宿主在树且为当前场景、`is_same(_owner, GameState.party_runtime)`、`cycle_index` 未变）。一旦外部读档或切场，旧弹窗立即调用 `_retire()` 静默隐藏并销毁，且仅当 `_owns_slot()` 为真且无其他可见模态窗时才将 `host._modal_open` 置回 `false`，绝不把新存档刚打开的窗口解锁。

### 3.3 先预留加载器、后发布会话的原子启动顺序

在 [coliseum_abyss_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/coliseum_abyss_scene.gd) 第 194–211 行中，玩家点击「开始单挑」后严格按以下顺序执行：

```mermaid
sequenceDiagram
    participant UI as ColiseumAbyssScene
    participant Duel as ColiseumDuelSession
    participant Loader as SceneLoader
    participant GS as GameState

    UI->>UI: 重验 modal_guard.is_current(true) 与参战者实时存活/未石化
    UI->>Duel: encounter = duel.begin(actor_id, party_runtime, cycle_index, _player.position)
    UI->>Loader: SceneLoader.enter_battle("res://scene/battle/battle_scene.tscn", "进入训练单挑...")
    alt 加载器忙或转场预留失败
        Loader-->>UI: false
        UI->>Duel: duel.cancel()（不污染 GameState）
    else 转场预留成功
        Loader-->>UI: true
        UI->>GS: set_meta("coliseum_duel_session", duel)
        UI->>GS: start_battle_from_world(SCENE_PATH, _player.position, encounter)
    end
```

---

## 4. 战斗内投影、三路终局与零奖励守恒

### 4.1 战斗入场单人投影与失配熔断 (`battle_scene.gd`)

- 在 [battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd) 的 `_resolve_encounter_party_members()`（第 229–245 行）中：
  - 当 `encounter.get("source", "") == "coliseum_training_duel"` 时，不走常规出战队伍，而是读取 `GameState.get_meta("coliseum_duel_session")` 并调用 `duel.project_party(encounter, GameState.party_runtime, GameState.cycle_index, candidates)`。
  - `duel.matches()` 同时核对 6 项指纹：`_active == true`、`is_same(owner, _owner)`、`cycle == _cycle`、`encounter.source == "coliseum_training_duel"`、`encounter.duel_actor_id == _actor_id`、`encounter.duel_serial == _serial`、`encounter.duel_session_id == get_instance_id()`。
  - **熔断保护**：若因异常切场或会话失效导致投影返回空数组，[battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd) 第 95–98 行立即执行 `_reject_invalid_puzzle_encounter()`，直接退回 `res://scene/map/coliseum_abyss.tscn` 并清理波次，绝不降级成常规 4 人全队战斗。

### 4.2 胜利、战败、逃跑三路合一 (`_finish_training_duel`)

训练单挑在以下全部三个终局出口均被提前拦截，转入 `BattleScene._finish_training_duel()`（[battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd) 第 691–711 行）：

1. **胜利出口 (`_on_battle_finished(true)`)**：
   - 在 [battle_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene.gd) 第 299–303 行，位于 `DatabaseManager.record_bestiary_victory()`、`BattleRewardHelper` 经验/金币/AP/掉落计算以及跳转 `battle_result_scene.tscn` **之前**拦截。
   - **效果**：不计入怪物图鉴击杀数、不发放任何 EXP/Gold/AP/掉落物、不进入胜利结算页。
2. **战败出口 (`_on_battle_finished(false)`)**：
   - 同样在第 299–303 行，位于 `coliseum_run.record_defeat()` 与跳转 `DEFEAT_SCENE_PATH`（`battle_defeat_scene.tscn` Game Over 页）**之前**拦截。
   - **效果**：单挑落败**不会触发 Game Over**，也不会把当前 49 层深渊斗技场连战判负，而是保留参战者战败后的 `0 HP`（或濒死/倒地）状态直接返回深渊斗技场大厅。
3. **逃跑出口 (`_flee_from_battle()`)**：
   - 在 [battle_scene_input.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/battle/battleScene/battle_scene_input.gd) 第 456–458 行，当玩家通过「逃跑」指令或逃跑道具（如烟玉）触发 `_flee_from_battle()` 时，识别 `source == "coliseum_training_duel"` 后直接调用 `_finish_training_duel()`，不创建明怪逃跑重入窗口（` visible_escape_reentry_window.gd`）。

### 4.3 单参战者状态写回与未参战队友隔离

在 `ColiseumDuelSession.finish(encounter, owner, cycle, party)`（[coliseum_duel_session.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/coliseum_duel_session.gd) 第 47–55 行）与 `BattleScene._finish_training_duel()` 中：
- 核对 `party.size() == 1` 且 `party[0].id == _actor_id` 后，将 `_active` 置为 `false`（单次幂等消费），返回 `actors: [actor]`。
- 调用 `GameState.sync_battle_party_to_runtime(result.actors)`：**仅将该 1 名参战角色的最新 HP、MP 与持久化异常状态写回 `party_runtime[_actor_id]`**；其余未参战的前排或后备队友的 HP/MP/状态 100% 保持原样。
- 等待 `BATTLE_RESULT_DELAY` 期间，保留 `coliseum_duel_session` 元数据令牌直至真实调用 `change_scene_to_file("res://scene/map/coliseum_abyss.tscn")` 前一刻才移除，并在延迟前后三次重验 `is_same(owner, GameState.party_runtime)` 与 `GameState.get_meta("coliseum_duel_session") == duel`，防止延迟等待期间若发生换档被旧协程带走。

---

## 5. 战斗内捕获与偷盗守卫

为确保无限次免费入场的训练单挑不会成为刷取魔物库存、金币或恢复药的漏洞，战斗系统在两处结算入口实施了源标识拦截：

1. **猎人「捕获 / 放生」守卫 ([beast_capture_runtime.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/beast_capture_runtime.gd))**：
   - 定义常量 `TRAINING_SOURCE := "coliseum_training_duel"`（第 9 行）。
   - 在 `execute(id, actor, target)`（第 73–75 行）中：当 `id == CAPTURE_ID`（`"beast_capture"`）且 `String(_encounter.get("source", "")) == TRAINING_SOURCE` 时，直接调用 `_reject("训练单挑不能捕获魔物")`，返回 `{"invalid_job_skill": true, "message": "训练单挑不能捕获魔物"}`，不消耗行动量表、不改写 `GameState.captured_beasts`。
   - **放生仍然允许**：若玩家此前在野外已捕获魔物，在训练单挑中使用 `RELEASE_ID`（`"beast_release"`）测试放生技能伤害或效果仍正常结算并消费该库存魔物。
2. **盗贼「偷盗」与武器免费偷盗守卫 ([job_technique_resolver.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/job_technique_resolver.gd))**：
   - 在 `_steal_from_enemies(model, enemy_indices, rng)`（第 201–204 行）中：当 `String(GameState.get_battle_encounter_data().get("source", "")) == "coliseum_training_duel"` 时，不调用 `GameState.add_gold()` 或 `GameState.add_item()`，直接返回零收益收据 `{"enemy_index": ..., "effect": "steal", "gold": 0, "item_id": "", "damage": 0, "heal": 0}`。
   - 普通盗贼偷盗、掠夺突袭（`apply_steal_on_hit`）与带偷盗词条武器的附带偷盗（`apply_weapon_steal`）底层均汇聚于 `_steal_from_enemies()`，因此在训练单挑中全部严格零产出。

---

## 6. 与 49 层深渊连战的隔离及 V2 阶梯扩展边界

### 6.1 与 49 层深渊连战（`ColiseumAbyssManager`）完全隔离

- 训练单挑完全不读写 `ColiseumAbyssManager`（`gdscripts/scene/world/coliseum_abyss_manager.gd`）的层数（`current_floor`）、连胜状态、49 层首通奖励或禁魔规则（训练单挑固定 `magic_locked = false`）。
- 玩家在训练单挑中消耗的 MP、道具或损失的 HP 会真实保留在该参战角色身上；返回 `coliseum_abyss.tscn` 后，看守人旁的休息长椅（`Bench`）仍按原有规则（仅在 49 层正式挑战进行中可用，平时提示 `休息区仅在挑战中开放`）运作。

### 6.2 V2 正式阶梯赛与多档对手扩展边界

根据 `docs/PENDING_FEATURES_INDEX_2026-10-30.md`，当前实现为 **V1 单挑训练闭环**，以下特性明确归属后续 **V2 斗技场阶梯扩展**，不在 V1 范围内：
1. **多档位对手与阶梯名册**：当前 `ColiseumDuelRules` 仅固定生成 Lv.1 `forest_wolf`；后续 V2 可在 `coliseum_duel_rules.gd` 扩展按章节或段位解锁的对手列表与入场券机制。
2. **正式单挑锦标赛奖品池**：当前 `finish()` 与 `build_encounter()` 强制 `exp/gold/ap = 0` 且 `drops = []`；后续 V2 若引入有奖单挑段位，应使用独立的 `source` 标识或显式段位配置表，保持 `"coliseum_training_duel"` 永久作为无奖励自由训练通道。

---

## 7. 自动化回归测试与验证命令

训练单挑的候选筛选、模态锁生命周期、单人投影、胜负逃三路回场、零奖励守恒、禁捕获与禁刷钱均由 `test/unit/coliseum_abyss_test.gd` 覆盖，可通过以下命令独立运行验证：

```bash
godot --headless -s addons/gdUnit4/bin/GdUnitCmdTool.gd -a test/unit/coliseum_abyss_test.gd -c --ignoreHeadlessMode
```
