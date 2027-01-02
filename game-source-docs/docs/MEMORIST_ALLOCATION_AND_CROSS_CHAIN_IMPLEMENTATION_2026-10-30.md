# 记忆家（学者）记忆点分配、忆纱领取与跨周目继承实现规范（2026-10-30）

> **关联文档**：  
> - 回忆士系统与 V1 实施范围总览：[game/world/MEMORIST_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/MEMORIST_SPEC.md)  
> - 存读档与三通道持久化规范：[game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md)  
> - 属性点分配设计参考：[docs/ATTRIBUTE_POINT_ALLOCATION.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/ATTRIBUTE_POINT_ALLOCATION.md)  
> - 待办与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与 V1 架构定位

在《最终幻想：维度》（FF Dimensions）设定中，回忆士（Memorist）通过收集旅途中的记忆碎片，在休息处自由分配五维属性并在不同周目间传承。本项目在 **2026-10-30（提交 `dd0519158`）** 完成了 **记忆家（学者 `scholar`）共享记忆点分配与跨周目继承 V1** 的 18 源完整闭环：

1. **正式职业复用（`scholar`）**：不新建独立职业 ID，直接将记忆点属性投影绑定至第 14 章「织造篇」战舰核心解锁的正式职业 **学者（`scholar`）**，完整保留 `scholar` 原有的 AP 成长、JLV 1～20 技能树（如「解析」、「大解析」）与装备权限。
2. **去重共享账本（`memorist_state`）**：全队共享同一份记忆点池（`earned_sources` 去重列表，上限 99），五名主角（`nahart`、`sera`、`aegis`、`grave`、`sol`）各自拥有独立的五维分配字典（`allocations`），全员已分配点数总和严格不得超过 `earned_sources.size()`。
3. **核心与发条两项来源（织造城工坊 · 忆纱 `YiSha`）**：在主线节拍 `ch06_warship_core` 完成后，玩家可在 `factory_lab` 与忆纱（节点名 `YiSha`，`npc_id = "npc_f_sophia"`）交互，通过 `MemoristMemoryOffer` 一次性领取 `core_memory_yisha_v1`（+1 共享记忆点），保留原剧情交谈。完成 SQ07 接取、五处回收与交付后可另领 1 点发条记忆，两项可按任意顺序领取，NG+ 重做任务不重发。
4. **营地权限下五维分配与无损重置**：在合法露营场景（`camp_access.allowed()`）的 `camp_page.tscn` 底栏新增「回忆点分配」入口，支持草稿加减预览、应用提交、单角色无损重置退回共享池，以及在仅当角色当前职业为 `scholar` 时生效的装备前五维属性投影。
5. **三通道存档、Typed 字典兼容、雷达并发守恒与 NG+ 继承**：覆盖正式 JSON 存档、场内中断快照（`interrupt.cfg`）、场景自动存档（`SceneAutosave`）与新周目（`new_game_plus.gd`）继承，确保跨周目保留已领收据与分配方案，不因主线重置而重复刷点。

---

## 2. 核心模块与 18 源职责矩阵

| 层级 | 模块路径 | 核心职责 |
| :--- | :--- | :--- |
| **数据与纯算子层** | [memorist_sources.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/memorist_sources.gd) | 定义 V1 唯一批准来源 `CORE = "core_memory_yisha_v1"`、来源元数据 `SOURCES`、五名主角列表 `ACTORS` 及五维到运行态字段映射表 `FIELDS`。 |
| **数据与纯算子层** | [memorist_allocation.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_allocation.gd) | 单角色五维（`STR`/`AGI`/`VIT`/`INT`/`MND`）纯重配算子 `create()`、`assign()`、`reset()`，校验 `[0, 99]` 有限整数与预算上限。 |
| **数据与纯算子层** | [memorist_ledger.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_ledger.gd) | 共享账本校验与纯状态转换：`empty()`、`valid()`、`claim()`、`assign()`、`reset()`、`remaining()`，防多角色超支同一枚共享点。 |
| **数据与纯算子层** | [memorist_projection.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_projection.gd) | 装备前五维属性投影算子 `apply()`：先撤除旧 `_memorist_bonus` 防叠加，仅在 `job_id == "scholar"` 时注入五维加成并记录 `_memorist_bonus`。 |
| **事务票据与 Provider 层** | [memorist_core_memory.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_core_memory.gd) | 忆纱一次性领取事务票据（`inspect()` 只读查询 / `request()` 单次消费退役），严格核对 `factory_lab`、`YiSha` 实体、交互距离与 `ch06_warship_core` 完成态。 |
| **事务票据与 Provider 层** | [memorist_memory_provider.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_memory_provider.gd) | 忆纱弹窗 UI 适配器：提供 `read()` 与 `claim()`，仅通过中央 `GameState.commit_memorist_core(ticket)` 提交。 |
| **事务票据与 Provider 层** | [memorist_camp_transaction.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_camp_transaction.gd) | 营地分配单次提交票据：捕获 `_owner`、`_ledger`、`_cycle`、`_scene`、`_actor`、`_path`、`_map`、`_point` 与 `camp_access.allowed()`，生成 `assign()` / `reset()` 候选。 |
| **事务票据与 Provider 层** | [memorist_provider.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_provider.gd) | 营地分配 UI 唯一 Provider：提供 `open()`、`view()`、`preview()`、`apply()`、`reset()`，封装装备前贡献快照并交由 `GameState.commit_memorist_camp()` 提交。 |
| **世界交互与 UI 层** | [resident_source_registry.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/resident_source_registry.gd) / [exploration_residents.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/exploration_residents.gd) | 在正式故事地图安装居民时登记真实 `ExplorationNpc` 节点身份，并在与忆纱交互时优先分流至 `MemoristMemoryOffer.try_start()`。 |
| **世界交互与 UI 层** | [memorist_memory_offer.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/memorist_memory_offer.gd) | 忆纱核心记忆确认弹窗（`ConfirmationDialog`）：提供「交谈」、「领取核心记忆」、「暂时离开」三路分支及 `exploration_dialogue_active` 实例锁管理。 |
| **世界交互与 UI 层** | [camp_page.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/camp_page.gd) / [memorist_allocation_page.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/memorist_allocation_page.gd) / [memorist_allocation_view.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/memorist_allocation_view.gd) | 在 `camp_page.tscn` 底栏安装 `MemoristAllocationButton`，挂载全屏覆盖的 `MemoristAllocationPage`（`z_index = 80`）控制器与纯展示视图。 |
| **中央状态与持久化层** | [memorist_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_save.gd) / [saved_dictionary_fields.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/saved_dictionary_fields.gd) | 借助 `SAVED_FIELDS.read_fields(payload)` 只读外层视图校验 `valid_payload()` 与提取 `extract()`，兼容旧档 Typed Dictionary 未知键且不就地转换原字典。 |
| **中央状态与持久化层** | [game_state.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state.gd) / [game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd) / [equipment_stats_resolver.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/equipment_stats_resolver.gd) / [new_game_plus.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) | 维护 `GameState.memorist_state`、两个中央原子提交入口（`commit_memorist_core` / `commit_memorist_camp`）、装备前属性管线挂载、三通道存读档预检与 NG+ 跨周目继承。 |

---

## 3. 共享记忆账本数据结构与预算不变量

### 3.1 账本结构 (`memorist_ledger.gd` & `memorist_sources.gd`)

`GameState.memorist_state` 的标准结构固定为仅含两个顶级键的 `Dictionary`：

```json
{
  "earned_sources": ["core_memory_yisha_v1"],
  "allocations": {
    "nahart": {"STR": 1, "AGI": 0, "VIT": 0, "INT": 0, "MND": 0}
  }
}
```

- **合法角色集合 (`DATA.ACTORS`)**：`["nahart", "sera", "aegis", "grave", "sol"]`。
- **合法来源表 (`DATA.SOURCES`)**：
  - `core_memory_yisha_v1` 和 `clockwork_memory_yisha_v1` 均由 `factory_lab` 的 `YiSha` 发放，各 1 点，共用 `ch06_warship_core` 前置。
  - 后者另核 SQ07 接取、五处回收和 `sq07_clockwork_delivered`。已兑换机械核心不影响领取。详见[两种顺序与存读验证](verification/memorist-20261212/README.md)。
- **严格校验不变量 (`memorist_ledger.gd::valid(value)`)**：
  1. `value` 必须为 `Dictionary`，`value.size() == 2`，且同时包含 `"earned_sources"`（`Array`，长度 `<= 99`）与 `"allocations"`（`Dictionary`）；
  2. `earned_sources` 中每项必须为 `String`、存在于 `DATA.SOURCES` 中且**无重复项**（`source not in seen`）；
  3. `allocations` 中每个键必须属于 `DATA.ACTORS`，对应值必须为恰好包含 `["STR", "AGI", "VIT", "INT", "MND"]` 五个键的 `Dictionary`，每个属性值为 `[0, 99]` 范围内的有限整数（兼容整值 `float`）；
  4. **全局共享预算守恒**：所有角色已分配的五维点数总和 `used` 必须满足 `used <= sources.size()`，杜绝多个角色重复消费同一枚共享记忆点。

---

## 4. 织造城工坊忆纱（`YiSha`）一次性领取流程

### 4.1 交互入口与真实实体核验 (`exploration_residents.gd` & `resident_source_registry.gd`)

1. 在 `story_map_scene.gd` 加载 `factory_lab`（织造城工坊）并由 `exploration_residents.gd` 创建居民节点时，`ResidentSourceRegistry.register_source()` 将真实 `YiSha` 节点（`npc_id = "npc_f_sophia"`，坐标 `Vector2(640, 400)`）注册到当前地图的临时控制器中。
2. 当玩家在 `factory_lab` 按交互键触发 `exploration_residents.gd`（第 407 行）时：
   ```gdscript
   if preload("res://gdscripts/scene/world/memorist_memory_offer.gd").try_start(host, resident, _show_lines.bind(host, lines, resident)): return
   ```
3. **前置门禁**：若 `StoryManager.get_beat_status("ch06_warship_core") != StoryManager.STATUS_COMPLETED`，`try_start()` 直接返回 `false`，完全走原有主线/支线对白，不提前暴露核心记忆弹窗。

### 4.2 领取弹窗与同引用原子提交 (`memorist_memory_offer.gd` & `memorist_core_memory.gd`)

```mermaid
sequenceDiagram
    participant Player as 玩家 (factory_lab)
    participant Offer as MemoristMemoryOffer
    participant Prov as MemoristMemoryProvider
    participant Ticket as MemoristCoreMemory
    participant GS as GameState

    Player->>Offer: 与 YiSha (npc_f_sophia) 交互 (ch06_warship_core 已完成)
    Offer->>Prov: provider.read() -> ticket.inspect(memorist_state)
    Offer->>Offer: 锁定 exploration_dialogue_active = get_instance_id()，弹出窗口
    alt 点击「领取核心记忆」(action == &"claim")
        Offer->>Prov: provider.claim()
        Prov->>GS: commit_memorist_core(_ticket)
        GS->>Ticket: _ticket.request(before_ledger)
        Ticket-->>GS: {"ok": true, "state": next_ledger} (_ticket._retired = true)
        GS->>GS: 复核 is_same(owner, party_runtime) & is_same(before, memorist_state) 后替换 memorist_state
        Offer->>Offer: _render() 禁用领取按钮，显示「已领取核心记忆：获得1点共享记忆点」
    else 点击「交谈」(action == &"talk")
        Offer->>Offer: _dismiss() 释放实例锁并复核 _same_origin()
        Offer->>Player: 调用 original_talk 显示忆纱原有对白
    end
```

- **已领重访保护**：若当前存档 `earned_sources` 已包含 `"core_memory_yisha_v1"`，`inspect()` 返回 `{"ok": true, "eligible": false, "claimed": true}`。弹窗虽可打开，但「领取核心记忆」按钮直接置为 `disabled`，文案显示 `已领取过忆纱的核心记忆。这份记忆不会重复赠予；仍可与忆纱交谈。`，点击「交谈」仍可正常阅读原台词。
- **离树与换档即时撤权**：`MemoristMemoryOffer` 监听 `npc.tree_exiting` 与 `player.tree_exiting`，且每帧 `_process()` 复核 `_current()`（含 `is_same(_owner, GameState.party_runtime)`、`is_same(_flags, StoryManager._flags)`、`cycle_index` 与 `exploration_dialogue_active == get_instance_id()`）。一旦发生换档或离场，立即静默关闭并仅归还属于自己 `get_instance_id()` 的对话锁。

---

## 5. 营地五维分配 UI 与装备前属性投影

### 5.1 营地入口与草稿交互 (`camp_page.gd` & `memorist_allocation_page.gd`)

1. **合法露营门禁 (`camp_page.gd`)**：
   - `CampPage._install_memorist_entry()` 在 `MenuStage/BottomBar` 安装按钮 `MemoristAllocationButton`（文案 `"回忆点分配"`，尺寸 `360×72`）。
   - 按钮仅在 `_item_use_context_valid() and CAMP_ACCESS.allowed()`（即世界大地图或已批准的迷宫保存/露营光点）时启用；城镇、普通室内或战斗中严禁打开。
2. **本地草稿预览与双确认闭环 (`memorist_allocation_page.gd` & `memorist_allocation_view.gd`)**：
   - 打开页面时，绑定当前 `GameState.menu_selected_character_id` 创建 `MemoristProvider` 并获取初始快照 `_actual`。
   - **左侧「同伴分配记录」栏**：仅对当前选中角色标记 `▶ 当前查看`，其余四名同伴显示正式角色名与 `返回选人查看`（UI 绝不直接读取底层账本自算其他同伴分配，也不在子页面内直接篡改 `menu_selected_character_id`）。
   - **右侧五维调整行（`STR` / `AGI` / `VIT` / `INT` / `MND`）**：点击 `−` 或 `+` 仅修改本地 `_draft` 并调用 `_provider.preview(plan)` 校验共享余额，显示格式为 `"%d → %d"`（现值 → 预览值），顶栏实时显示 `"共享已获得 %d 点　当前剩余 %d 点　应用后剩余 %d 点"`。
   - **重置预览（`_reset`）**：点击「重置本角色（预览）」仅将本地五维草稿归零并刷新预览，尚未改动真实账本；玩家必须再点击「应用分配」（`_apply`）才会真正调用 `_provider.reset()` 将该角色点数退回共享池。点击「取消并返回」或按 `Esc`/右键直接丢弃草稿。
3. **中央原子提交 (`GameState.commit_memorist_camp`)**：
   - 在 [game_state.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state.gd) 第 341–354 行，核验 `ticket` 为 `memorist_camp_transaction.gd` 实例，执行 `ticket.reset(before)` 或 `ticket.assign(before, allocation)` 后，再次比对 `owner`、`cycle`、`scene`、`actor` 与 `is_same(before, memorist_state)`，随后替换 `memorist_state` 并调用 `ensure_party_runtime()` 刷新全队运行态面板。

### 5.2 五维属性投影与「寻宝罗盘」并发守恒 (`memorist_projection.gd` & `equipment_stats_resolver.gd`)

#### 5.2.1 汇率、封顶与职业激活规则

在 [equipment_stats_resolver.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/equipment_stats_resolver.gd) 的 `_apply()`（第 60–61 行）中，记忆点投影紧随职业精通投影之后、位于**所有装备平加与百分比倍率之前**：

```gdscript
var result := preload("res://gdscripts/systems/job_mastery_projection.gd").apply(base, character_id)
result = preload("res://gdscripts/systems/memorist_projection.gd").apply(result, equipped, character_id, GameState.memorist_state)
```

| 记忆五维 (`stat`) | 中文名 | 映射运行态字段 (`DATA.FIELDS[stat]`) | 每 1 点加成 | 属性封顶上限 (`cap`) | 特殊边界规则 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`STR`** | 力量 | `attack`（物理攻击） | `+1` | `9999` | 仅当 `member.get("job_id") == "scholar"` 时生效 |
| **`AGI`** | 敏捷 | `speed`（行动速度） | `+1` | `9999` | 仅当 `member.get("job_id") == "scholar"` 时生效 |
| **`VIT`** | 体力 | `max_hp`（最大生命值） | `+1` | `65535` | **仅提升 `max_hp` 上限，绝不自动回复当前 `hp`** |
| **`INT`** | 智力 | `magic_attack`（魔法攻击） | `+1` | `9999` | 仅当 `member.get("job_id") == "scholar"` 时生效 |
| **`MND`** | 精神 | `spirit`（精神力） | `+1` | `9999` | 仅当 `member.get("job_id") == "scholar"` 时生效 |

- **离职保留与重转职防叠**：当角色从 `scholar` 转职为其他职业（如 `freelancer`、`warrior`）时，`memorist_state.allocations[actor_id]` 中的分配点数**完整保留**，但 `memorist_projection.gd` 先擦除上次记录的 `_memorist_bonus` 并因 `job_id != "scholar"` 直接返回未加成属性，从而立即撤回五维贡献；再次转回 `scholar` 时重新投影一次。

#### 5.2.2 与寻宝罗盘（`TreasureRadar`）逐帧刷新的并发守恒

在世界探索中，`TreasureRadar`（`gdscripts/scene/world/treasure_radar.gd`）每帧 `_process` 在检查穿戴状态前会调用 `GameState.get_party_view()` / `ensure_party_runtime()`，从而高频触发 `equipment_stats_resolver.gd` 与 `memorist_projection.gd`。

为防止高频读取导致属性无限叠加或意外回满受损 HP，[memorist_projection.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_projection.gd) 第 10–14 行实施了**幂等重入先撤机制**：

```gdscript
# 重入先撤上次本组件增量，避免菜单重复读取叠加；不撤其它来源。
var previous: Variant = result.get("_memorist_bonus", {})
if previous is Dictionary:
	for field: String in DATA.FIELDS.values():
		if previous.has(field): result[field] = int(result.get(field, 0)) - int(previous[field])
result.erase("_memorist_bonus")
```

- 在 `D08/memorist-radar-smoke-20261030` 专项组合测试中，当 `nahart`（`scholar`，已领 1 点并分配 `STR: 1`，当前 `HP 41 / MaxHP 243`）与 `TreasureRadar` 连续运行 40 个真实调度帧及 40 轮 `get_party_view()` 时，`_memorist_bonus.attack` 严格恒定为 `1`，面板攻击力不叠加、账本不丢失、受损 `HP 41` 不发生任何非预期回复。

---

## 6. 三通道存读档、Typed 字典兼容与 NG+ 跨周目继承

### 6.1 三通道存档出站预检与 `capture_exploration_snapshot` 守卫 (`game_state_save.gd`)

1. **导出与恢复（`export_clear_progress` / `restore_clear_progress`）**：
   - `memorist_state` 随 `export_clear_progress()` 一并写入正式存档（`save_records.json`）、场内中断档（`user://interrupt.cfg`）与场景切换自动档（`SceneAutosave`）。
   - 在 `restore_clear_progress(payload)` 与 `_valid_saved_clear_progress(payload)` 入口第一行，优先调用 `MEMORIST_SAVE.valid_payload(payload)`；若账本格式损坏或超预算，在清空任何通关状态、金币、筹码或特种币之前**整份拒绝恢复**。
2. **三处出站写入预检**：
   - 在 `mark_save_record_available()`（第 111 行）、`mark_interrupt_record_available()`（第 252 行）以及底层共用的 **`capture_exploration_snapshot()`（第 274 行）** 入口均强制执行：
     `if not preload("res://gdscripts/systems/memorist_ledger.gd").valid(memorist_state): return ...`
   - **关键修复**：通过在 `capture_exploration_snapshot()` 头部加入该预检，确保即使在战斗结束返回地图触发 `SceneAutosave` 时，一旦运行态 `memorist_state` 非法，立即返回空快照 `{}`，绝不向磁盘写出日后无法读取的损坏自动档或中断档。

### 6.2 旧档 Typed Dictionary 未知键只读视图兼容 (`memorist_save.gd` & `saved_dictionary_fields.gd`)

当外部传入的旧存档字典带有 Godot 4 强类型键约束（如 `Dictionary[int, Variant]`）且不含 `"memorist_state"` 字符串键时，直接在该强类型字典上调用 `.has("memorist_state")` 会触发引擎运行时类型错误（`ERROR: Attempted to Check if key of type "String" exists in a dictionary of type "Dictionary[int, Variant]"`）。

为此，[memorist_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/memorist_save.gd) 统一先通过 [saved_dictionary_fields.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/core/utils/saved_dictionary_fields.gd) 的 `SAVED_FIELDS.read_fields(payload)` 构造无键类型约束的浅层读取视图：

- 若外层不含 `"memorist_state"`（新局或旧版本存档），`valid_payload()` 返回 `true`，`extract()` 返回合法空账本 `LEDGER.empty()`（`{"earned_sources": [], "allocations": {}}`）；
- 若外层包含 `"memorist_state"`，则递归校验 `LEDGER.valid(fields[KEY])`，既消除了引擎 Typed Dictionary 报错，又保证不就地篡改原输入字典或将损坏账本静默吞成零。

### 6.3 NG+ 跨周目继承与防重领机制 (`new_game_plus.gd`)

在 [new_game_plus.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/systems/new_game_plus.gd) 中：

1. **预览与预算提取 (`preview(record)`)**：
   - 第 17 行调用 `GameState._valid_save_record_fields(record)` 预检所选通关档 B 的 `memorist_state`；若所选档 B 账本损坏，直接返回 `{}` 拒绝开启新周目，绝不借用当前运行态 A 档的账本兜底。
   - 第 44 行通过 `result["memorist_state"] = preload("res://gdscripts/systems/memorist_save.gd").extract(record)` 提取所选通关档 B 的账本深拷贝。
2. **新周目恢复与属性重投影 (`begin(record, nightmare_choice)`)**：
   - 第 90 行在 `GameState.reset_runtime_state()` 之后，通过 `GameState.restore_clear_progress({..., "memorist_state": budget.memorist_state, ...})` 完整恢复所选通关档 B 的 `earned_sources` 与 `allocations`。
   - 第 113 行调用 `GameState.ensure_party_runtime()`，在 Lv.1 新周目基线属性之上立即按继承的 `memorist_state` 重新计算 `scholar` 装备前五维加成。
3. **跨周目防重复领点**：
   - 尽管开启 NG+ 后主线剧情节拍（含 `ch06_warship_core`）被重置为未完成，但当玩家在二周目再次推进完成 `ch06_warship_core` 并前往 `factory_lab` 找忆纱时，由于继承自一周目的 `earned_sources` 中已永久保有 `"core_memory_yisha_v1"` 收据，`LEDGER.claim()` 会返回 `"already_claimed"`，弹窗「领取核心记忆」按钮保持禁用，严格保证同一来源跨周目不重复刷点。

---

## 7. 验证证据与 V2 扩展边界

### 7.1 分相验证闭环记录

| 验证阶段 | 证据路径 (`docs/verification/restart-20261027-*`) | 通过指标 | 覆盖重点 |
| :--- | :--- | :--- | :--- |
| **D08 核心组件与 Provider** | `D08/memorist-allocation-20261030/` | Headless `20/20` + `40/40` + `18/18` (`exit 0`，零诊断) | 纯重配算子、去重账本、全员共享预算守恒、`scholar` 五维投影与离职撤回、忆纱与营地 Provider 事务票据。 |
| **D09 营地分配页面 UI** | `D09/memorist-allocation-20261030/HANDOFF.md` | Metal `32/32` (`exit 0`，零诊断，含视口实拍图) | `camp_page.tscn` 挂载、五维加减草稿预览、应用与重置、跨角色切换撤权、SQLite 全表守恒。 |
| **D13 跨组件完整实机链** | `D13/memorist-cross-chain-20261030/HANDOFF.md` | Headless `30/30` (`exit 0`) | `factory_lab` 忆纱交互领取 → 返回 `factory_city` → 返回世界大地图 → 露营菜单分配 `STR+1` → 转职 `scholar` 实测 `attack` 49→50 全链路。 |
| **D08 & T02 三存、Typed 与 Capture 守卫** | `D08/memorist-persistence-20261030/`<br/>`D08/memorist-channels-20261030/`<br/>`D08/memorist-typed-save-fix-20261030/`<br/>`T02/memorist-chain-persistence-20261030/` | Producer `25/25` + Cold/NG+ `18/18` + Typed `12/12` + Capture `14/14` (`exit 0`，零诊断) | 正式存档、中断档、`SceneAutosave` 自动档坏账本拒写、`Dictionary[int, Variant]` 旧档兼容、新进程冷读与 NG+ 选 B 档继承。 |
| **D08 雷达并发守恒** | `D08/memorist-radar-smoke-20261030/REVIEW.md` | Headless `11/11` (`exit 0`，零诊断) | `TreasureRadar` 连续 40 调度帧 + 40 轮 `get_party_view()` 下 `_memorist_bonus` 幂等不叠、受损 HP 不误回。 |

### 7.2 V2 待扩展边界（未实现项说明）

根据 [game/world/MEMORIST_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/MEMORIST_SPEC.md) 第 6 节，以下原稿规划特性不在 V1 实现范围内，留待后续版本裁定具体数据合同后扩展：

1. **后续记忆点来源**：已登记核心和发条两项，账本上限 99。其他来源的坐标与角色、宝箱或首领绑定尚未确定。
2. **战斗「追忆（Recall）」随机战技池**：`MEMORIST_SPEC.md` 第 3 节规划的 0 MP 随机技能池（常规池 70% / 濒死逆转池 25% / 失忆抓头 5%）尚未接入战斗指令。
3. **五芒星雷达动画与跨职业融合技**：营地分配 UI 当前采用清晰的五维双栏加减列表（`memorist_allocation_view.gd`），未制作五芒星顶点动画；100 枚碎片全局共鸣与连续魔追忆融合技仍属远期规划。
