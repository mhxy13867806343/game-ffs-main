# 支线任务追踪注册表与四大新增只读 Provider 实现规范（2026-10-30）

> **关联文档**：  
> - 任务、悬赏与单目标追踪系统总览：[game/quest/README.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/quest/README.md)  
> - 支线任务与酒馆悬赏策划规范：[game/world/SIDE_QUESTS_AND_BOUNTY_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SIDE_QUESTS_AND_BOUNTY_SPEC.md)  
> - 居民与服务 NPC 安装规范：[game/world/npc/README.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/npc/README.md)  
> - 存读档与三通道持久化规范：[game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/SAVE_LOAD_AND_PERSISTENCE_SPEC.md)  
> - 待办功能与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与支线追踪覆盖全景

在项目的「单目标方位追踪系统」（`bounty_tracking_state.gd` / `bounty_tracking_model.gd` / `bounty_tracking_hud.gd` / `bounty_tracking_marker.gd`）中，探索目标按**「1. 酒馆 D～S 级悬赏（5 项） → 2. 登记支线 Provider（13 项） → 3. 非开场主线节拍（44 项）」**三域严格依次分派。

针对 `json/story/exploration_objectives.json` 定义的全部 22 个局部支线与区域事件（其中 5 项酒馆悬赏归入悬赏域，4 项直领奖单步事件 `ONE_STEP_REWARD_TASK_IDS` 按合同不进入进行中任务日志），除了早期已接入的 `sq01`～`sq09` 九条标准支线外，项目在 **2026-10-28（提交 `b8fed705c`、`44b4d405f`、`115e7a57c`、`466bca5f5`）** 完成了剩余 **4 条非 `sq0*` 命名支线**的只读追踪 Provider 落地与中央注册表合入，使全部 18 条可进入「进行中」日志的支线/悬赏实现 **100% 追踪覆盖**：

1. **`mermaid_scale_delivery`（隔海的信物）**：[sidequest_tracking_mermaid_scale.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_mermaid_scale.gd)（提交 `b8fed705c`）
2. **`sand_armory_supplies`（墙后的旧军火藏室）**：[sidequest_tracking_sand_armory.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_sand_armory.gd)（提交 `44b4d405f`）
3. **`royal_armor`（王族留下的守护）**：[sidequest_tracking_royal_armor.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_royal_armor.gd)（提交 `115e7a57c`）
4. **`ff1_crown_chain`（王冠之托 · 五阶段链）**：[sidequest_tracking_ff1_crown.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_ff1_crown.gd)（提交 `466bca5f5`）

---

## 2. 支线追踪注册表与 13 Provider 总表（`sidequest_tracking_registry.gd`）

### 2.1 注册表纯路由契约

[`sidequest_tracking_registry.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_registry.gd) 维护 `PROVIDERS` 静态常量字典，对外仅暴露两个纯只读静态入口：
- `static func target(id: String) -> Dictionary`：查找 `PROVIDERS.get(id)` 并委托其 `target(id)` 返回包含 `{"id", "title", "map_id", "point", "location", "returning", "detail", "action"}` 的目标字典；无资格或未知 ID 返回 `{}`。
- `static func live_source(host: Node2D, id: String) -> Node2D`：查找 `PROVIDERS.get(id)` 并委托其 `live_source(host, id)` 返回当前探索地图上经正式登记且可见的真实目标实体（供 `BountyTrackingMarker` 绘制 `64 × 72` 金色四角折线框）；跨图、失权或未登记节点一律返回 `null`。
- **域隔离守卫（[`bounty_tracking_model.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/bounty_tracking_model.gd#L19-L21)）**：只要 `SIDEQUEST.PROVIDERS.has(id)` 为真，即使该支线当前未接取或已完成导致 `SIDEQUEST.target(id)` 返回 `{}`，路由器也立即返回 `{}`，绝不穿透落入 `MAIN.target(id)` 主线域。

### 2.2 已注册 13 条支线追踪 Provider 全景对照表

| 任务 ID (`PROVIDERS` 键) | 任务标题 | 对应 Provider 脚本 | 底层任务 / 服务脚本 | 现场实体授权来源 (`live_source`) |
| :--- | :--- | :--- | :--- | :--- |
| `sq01_lost_necklace` | 失落的家传项链 | [sidequest_tracking_necklace.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_necklace.gd) | `lost_necklace_quest.gd` / `lost_necklace_encounter.gd` | 讨伐期：`LostNecklaceEncounter` 的 `LostNecklaceWolf`；拾回/交回期：`null`（仅方位提示） |
| `sq02_temple_manuscript` | 神殿的残卷 | [sidequest_tracking_manuscript.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_manuscript.gd) | `temple_manuscript_quest.gd` / `temple_manuscript_field.gd` | 寻页期：`TempleManuscriptField` 的 `TempleManuscriptPage1..3`；交回期：`null` |
| `sq03_dragon_herb` | 飞龙的草药 | [sidequest_tracking_dragon_herb.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_dragon_herb.gd) | `dragon_herb_quest.gd` / `dragon_herb_field.gd` | 采药期：`DragonHerbField` 的 `DragonSalivaHerb`；交回期：`ResidentSourceRegistry` 的 `WoundedWyvern` |
| `sq04_mist_flute` | 迷雾深处的笛音 | [sidequest_tracking_mist_flute.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_mist_flute.gd) | `mist_flute_quest.gd` / `mist_flute_field.gd` | 救援期：`MistFluteField` 的 `TrappedElfBoy`；报平安期：`ResidentSourceRegistry` 的 `Aken` (`npc_f_hunter`) |
| `sq05_sea_bounty` | 海怪清剿令 | [sidequest_tracking_sea_bounty.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_sea_bounty.gd) | `sea_bounty_quest.gd` / `sea_bounty_field.gd` | 讨伐期：`SeaBountyField` 的 `SeaBountyCrab`；领赏期：`ResidentSourceRegistry` 的 `Boka` (`npc_c_captain`) |
| `sq06_ash_roster` | 烬堡的遗物箱 | [sidequest_tracking_ash_roster.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_ash_roster.gd) | `ash_roster_quest.gd` / `ash_roster_field.gd` | 开锁期：`AshRosterField` 的 `AshRelicChest`；交还期：`ResidentSourceRegistry` 的 `OldScout` (`npc_a_scout`) |
| `sq07_clockwork` | 丢失的发条 | [sidequest_tracking_clockwork.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_clockwork.gd) | `clockwork_quest.gd` / `clockwork_field.gd` | 回收期：`ClockworkField` 的 5 处发条节点；交还期：`ResidentSourceRegistry` 的 `GearApprentice` (`npc_fc_apprentice`) |
| `sq08_oasis_spring` | 绿洲甘泉 | [sidequest_tracking_oasis_spring.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_oasis_spring.gd) | `oasis_spring_quest.gd` / `oasis_spring_field.gd` | 疏通期：`OasisSpringField` 的 `OasisSpringInlet`；复命期：`ResidentSourceRegistry` 的 `ThirstyChild` (`npc_s_child`) |
| `sq09_old_knight_sword` | 老骑士的佩剑 | [sidequest_tracking_old_knight.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_old_knight.gd) | `old_knight_sword_quest.gd` / `old_knight_sword_field.gd` | 清怪/放剑期：`OldKnightSwordField` 的骷髅/灵位；复命期：`ResidentSourceRegistry` 的 `Gravekeeper` (`npc_o_keeper`) |
| **`mermaid_scale_delivery`** | **隔海的信物** | [sidequest_tracking_mermaid_scale.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_mermaid_scale.gd) | `mermaid_residents.gd` | `ResidentSourceRegistry.lookup(host, "mermaid_bay", "LiuGe", "npc_m_bard")` |
| **`sand_armory_supplies`** | **墙后的旧军火藏室** | [sidequest_tracking_sand_armory.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_sand_armory.gd) | `sand_residents.gd` | `ResidentSourceRegistry.lookup(host, "sand_moon_armory", "ArmoryChest")`（无 `npc_id` 精确登记） |
| **`royal_armor`** | **王族留下的守护** | [sidequest_tracking_royal_armor.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_royal_armor.gd) | `old_kingdom_residents.gd` | `ResidentSourceRegistry.lookup(host, "old_kingdom_vault", "RoyalArmorChest")`（无 `npc_id` 精确登记） |
| **`ff1_crown_chain`** | **王冠之托** | [sidequest_tracking_ff1_crown.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_ff1_crown.gd) | `ff1_crown_quest.gd` | `ResidentSourceRegistry.lookup(host, stage.map_id, stage.node)`（4 处无 `npc_id` 精确登记） |

---

## 3. 无 `npc_id` 交互节点的精确来源授权机制（`resident_source_registry.gd`）

在 `json/maps/exploration_residents.json` 中，标准城镇居民通常配置在 `"maps"` 分区并带有全局 `"npc_id"`（如流歌 `"npc_m_bard"`）；而部分室内宝箱、祭坛与 FF1 经典迷宫 NPC（如 `ArmoryChest`、`RoyalArmorChest`、`MarshRoom10Crown`、`WesternKing`、`Matoya`、`ElfDoctor`）配置在 `"interactables"` 或 `"maps"` 分区中，**仅具有地图内唯一的 `"node_name"`，未设置 `"npc_id"`（默认为空字符串 `""`）**。

为在不修改 `exploration_residents.json` 数据结构、不伪造全局 `npc_id` 的前提下安全支持这类节点的四角高亮标记，[`resident_source_registry.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/resident_source_registry.gd) 与 [`main_story_tracking_context.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/main_story_tracking_context.gd) 实施了**「目录唯一性 + 现场安装实例票据」双重防伪授权**：

```mermaid
flowchart TD
    Install["ExplorationResidents.install(host, location_key)"] --> Merge["合并 exploration_residents.json 的\nmaps[location_key] 与 interactables[location_key]"]
    Merge --> Spawn["实例化 exploration_npc.gd 节点\n设置 npc.name = entry.node_name 并 add_child(npc)"]
    Spawn --> Reg["ResidentSourceRegistry.register_source(host, location_key, entry, npc)"]
    Reg --> Ticket["在 host/ResidentSourceRegistry._entries[node_name]\n记录 {source: weakref(npc), npc_id: String(entry.get('npc_id','')), retired: false}\n(同 node_name 二次注册立即触发 retired = true 墓碑)"]

    Lookup["Provider 调用\nregistry.lookup(host, map_id, node_name, npc_id = '')"] --> CheckHost{"1. host 为当前 current_scene 且脚本为 story_map_scene.gd?\n2. get_map_id() == map_id & Mode.WORLD?\n3. is_same(_owner, party_runtime) & _cycle == cycle_index?\n4. 无转场/加载/对话/机关覆盖层锁?"}
    CheckHost -- 否 --> RetNull["返回 null (不画四角框)"]
    CheckHost -- 是 --> CheckEntry{"5. _entries.has(node_name) 且 not ticket.retired?\n6. npc_id 非空时 ticket.npc_id == npc_id?\n7. source 弱引用存活、可见、脚本为 exploration_npc.gd、\nparent == host 且 host.get_node_or_null(node_name) == source?"}
    CheckEntry -- 否 (同名替身/已退树/伪造 metadata) --> RetNull
    CheckEntry -- 是 --> RetNode["返回真实 source 节点\n由 BountyTrackingMarker 绘制 64x72 金色四角框"]
```

1. **目录坐标唯一性校验（[`main_story_tracking_context.gd::resident_point(location_key, node_name, npc_id = "")`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/main_story_tracking_context.gd#L34-L58)）**：
   - 同时扫描 `exploration_residents.json` 的 `"maps"` 与 `"interactables"` 分区下属的 `location_key` 数组；
   - 匹配 `row.get("node_name") == node_name`（且在传入非空 `npc_id` 时额外要求 `row.get("npc_id") == npc_id`）；
   - **唯一性硬约束**：若同一 `location_key` 下出现两个同名 `node_name`（`found != null`），或者坐标非有限二维数值，`resident_point()` 立即返回 `null`，拒绝产生歧义方位。
2. **现场无 `npc_id` 节点的严格身份边界（[`resident_source_registry.gd::_lookup()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/resident_source_registry.gd#L107-L122)）**：
   - 传入默认 `npc_id = ""` 绝不意味着退化为简单的 `host.get_node_or_null(node_name)`；
   - 目标节点必须在 `ExplorationResidents.install()` 阶段由官方安装器亲手调用 `register_source()` 写入 `_entries[node_name]`，且满足弱引用相等、父节点为当前 `story_map_scene.gd` 根节点、脚本严格为 `exploration_npc.gd`、未曾退树（`source.tree_exiting` 会将对应 `_entries[node_name].retired` 置为 `true` 永久墓碑化）。外部在测试或运行期手动 `add_child` 的同名节点、替身节点（如用同室 `RoyalAltar` 或 `ElfPrince` 冒充）一律被拒绝。

---

## 4. 四大新增支线只读 Provider 详细规格

### 4.1 隔海的信物（`mermaid_scale_delivery` · `sidequest_tracking_mermaid_scale.gd`）

- **底层业务脚本**：[mermaid_residents.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/mermaid_residents.gd)（常量 `SCALE_ID = "106"`、`PEARL_ID = "107"`、`SCALE_GIFT.flag = "npc_m_scale_received"`、`DELIVERED_FLAG = "npc_m_scale_delivered"`）。
- **`target("mermaid_scale_delivery")` 准入条件**：
  1. `StoryManager.get_flag("npc_m_scale_received")` 与 `StoryManager.get_flag("npc_m_scale_delivered")` 必须**严格为 `bool` 类型**（非布尔坏档立即返回 `{}`）；
  2. 主线节拍 `StoryManager.get_beat_status("ch04_night_song") == StoryManager.STATUS_COMPLETED`；
  3. 已在珊瑚海底从艾莉娜公主处领受鳞片（`npc_m_scale_received == true`）且尚未转交（`npc_m_scale_delivered == false`）；
  4. **实物在包硬校验**：`CONTEXT.item_count_at_least("106", 1) == true`（若信物 `"106"` 数量为 `0` 或库存记录损坏，由于原任务 `talk_princess` 不会二次补发信物，Provider 严格返回 `{}`，绝不误导玩家再去寻找艾莉娜或空手找流歌；而奖励品深海珍珠 `"107"` 是否超过 `9996` 不改变追踪目标，仍指向流歌并在交互时由原服务提示整理背包）。
- **返回视图与现场源**：
  - `map_id`: `"mermaid_bay"`，`point`: `Vector2(544, 520)`（由 `CONTEXT.resident_point("mermaid_bay", "LiuGe", "npc_m_bard")` 读取），`location`: `"人鱼湾·流歌"`，`returning`: `true`，`action`: `"转交信物"`；
  - `live_source`: 调用 `registry.lookup(host, "mermaid_bay", "LiuGe", "npc_m_bard")`。

### 4.2 墙后的旧军火藏室（`sand_armory_supplies` · `sidequest_tracking_sand_armory.gd`）

- **底层业务脚本**：[sand_residents.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sand_residents.gd)（常量 `SECRET_FLAG = "npc_s_armory_revealed"`，完成旗 `COMPLETE_FLAG = "npc_s_armory_chest_received"`）。
- **`target("sand_armory_supplies")` 准入条件**：
  1. `StoryManager.get_flag("npc_s_armory_revealed")` 与 `StoryManager.get_flag("npc_s_armory_chest_received")` 严格为 `bool`；
  2. 已在沙月贫民区向盲眼老乞丐施舍 `100 G` 获知西南墙根暗门线索（`npc_s_armory_revealed == true`），且尚未开启旧军火藏室宝箱（`npc_s_armory_chest_received == false`）；
  3. 不设额外主线节拍门槛，也不因玩家当前是否持有护盾指环 `"2040"` 而提前判定完成。
- **返回视图与现场源**：
  - `map_id`: `"sand_moon_armory"`，`point`: `Vector2(640, 420)`（由 `CONTEXT.resident_point("sand_moon_armory", "ArmoryChest")` 从 `interactables.sand_moon_armory` 读取），`location`: `"沙月旧军火藏室·军火藏箱"`，`returning`: `false`，`action`: `"调查藏箱"`；
  - `live_source`: 调用无 `npc_id` 的精确登记查询 `registry.lookup(host, "sand_moon_armory", "ArmoryChest")`。

### 4.3 王族留下的守护（`royal_armor` · `sidequest_tracking_royal_armor.gd`）

- **底层业务脚本**：[old_kingdom_residents.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/old_kingdom_residents.gd)（常量 `LINEAGE_BEAT = "ch08_qianluo_lineage"`、`VAULT_FLAG = "npc_o_royal_vault_revealed"`，完成旗 `COMPLETE_FLAG = "npc_o_royal_armor_received"`）。
- **`target("royal_armor")` 准入条件**：
  1. `StoryManager.get_flag("npc_o_royal_vault_revealed")` 与 `StoryManager.get_flag("npc_o_royal_armor_received")` 严格为 `bool`；
  2. 茜罗身世主线节拍已完成：`StoryManager.get_beat_status("ch08_qianluo_lineage") == StoryManager.STATUS_COMPLETED`；
  3. 已在古王陵上层与守墓人交谈开启东侧石门（`npc_o_royal_vault_revealed == true`）且尚未从皇家武器藏室取走钻石胸甲（`npc_o_royal_armor_received == false`）。
- **返回视图与现场源**：
  - `map_id`: `"old_kingdom_vault"`，`point`: `Vector2(640, 420)`（由 `CONTEXT.resident_point("old_kingdom_vault", "RoyalArmorChest")` 读取），`location`: `"古王陵·皇家武器藏室"`（取自 `TASKS.local_task_view("royal_armor").location`），`returning`: `false`，`action`: `"调查军械箱"`；
  - `live_source`: 调用 `registry.lookup(host, "old_kingdom_vault", "RoyalArmorChest")`（同室的 `RoyalAltar` 皇家祭坛节点绝不会被误授标记）。

### 4.4 王冠之托 · 五阶段链（`ff1_crown_chain` · `sidequest_tracking_ff1_crown.gd`）

- **底层业务脚本**：[ff1_crown_quest.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/ff1_crown_quest.gd)（四件关键道具：`CROWN = "111"` 王冠、`EYE = "112"` 水晶眼、`TONIC = "113"` 苏醒药、`KEY = "114"` 神秘钥匙；五枚旗标：`ACCEPT_FLAG = "ff1_crown_accepted"`、`VICTORY_FLAG = "ff1_astos_defeated"`、`EYE_FLAG = "ff1_crystal_eye_received"`、`TONIC_FLAG = "ff1_jolt_tonic_received"`、`KEY_FLAG = "ff1_mystic_key"`；王冠守箱开箱旗：`CHEST_FLAG = "chest_ff1_MarshRoom10Crown"`）。
- **严格资格与 Legacy 接取兼容（[`_stage("ff1_crown_chain")`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/sidequest_tracking_ff1_crown.gd#L37-L61)）**：
  1. **完成态最高优先终止**：首先核验 `StoryManager.get_flag("ff1_mystic_key")` 严格为 `bool`；若为 `true`，无论背包中是否仍持有 `"114"` 神秘钥匙或残留旧道具，立即返回 `{}` 终止追踪；
  2. **四枚进行中旗标严格布尔与 Legacy 兼容**：依次校验 `ff1_crown_accepted`、`ff1_astos_defeated`、`ff1_crystal_eye_received`、`ff1_jolt_tonic_received` 全部严格为 `bool`，且至少有一枚为 `true`（兼容早期未写 `ff1_crown_accepted` 但已击败阿斯托斯或取得水晶眼/苏醒药的 Legacy 存档；仅背包有王冠而四旗全 `false` 时不视为已接取）；
  3. **四件关键道具库存合法性校验**：对 `["111", "112", "113", "114"]` 逐一执行 `CONTEXT.item_count_at_least(item, 0)`，确保四项库存均为 `0..9999` 的合法整数（或 JSON 整值 `float`）。
- **五阶段逆序优先级状态机**：
  通过资格核验后，`_stage()` 按**从晚到早的严格优先级**匹配当前唯一目标阶段（高阶段旗标一旦置位，即使对应交换物在背包中被异常清空，也保持指向当前阶段 NPC 由原 `exchange()` 提示，绝不倒退回早期地图；且当奖励物品达 `9999` 上限时，`TASKS.local_task_view` 自动切换为容量整理提示，目标点保持不变）：

  | 优先级 | 阶段判定条件 | 目标地图 (`map_id`) | 登记节点 (`node`) | 坐标 (`point`) | `returning` | 阶段动词 (`action`) |
  | :---: | :--- | :--- | :--- | :--- | :---: | :--- |
  | **1 (最高)** | `TONIC_FLAG` (`ff1_jolt_tonic_received == true`) | `ff1_elf_castle` | `ElfDoctor` | `(520, 420)` | `true` | `"与医生交谈"` |
  | **2** | `EYE_FLAG` (`ff1_crystal_eye_received == true`) | `ff1_matoya_cave` | `Matoya` | `(640, 420)` | `true` | `"归还水晶眼"` |
  | **3** | `VICTORY_FLAG` (`ff1_astos_defeated == true` 且尚未领眼) | `ff1_western_keep` | `WesternKing` | `(640, 360)` | `true` | `"取回水晶眼"` |
  | **4** | `GameState.get_item_count("111") >= 1`（持有王冠） | `ff1_western_keep` | `WesternKing` | `(640, 360)` | `true` | `"交还王冠"` |
  | **5 (初始)** | 未持王冠 **且** `chest_ff1_MarshRoom10Crown == false`（严格 `bool`） | `ff1_marsh_b3` | `MarshRoom10Crown` | `(496, 568)` | `false` | `"寻找王冠"` |
  | **空箱边界** | 未持王冠、无后续阶段旗，但 `chest_ff1_MarshRoom10Crown == true` | — | — | — | — | 返回 `{}`（已开空箱无补领源，拒绝虚构目标） |

- **现场源退场同步**：在西城（`ff1_western_keep`）击败阿斯托斯并成功领取水晶眼（`ff1_crystal_eye_received = true`）后，[`ff1_crown_quest.gd::settle_return()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/ff1_crown_quest.gd#L185-L186) 会将 `WesternKing` 节点 `queue_free()`，此时 `ResidentSourceRegistry` 立即将其墓碑化，同时 `_stage()` 自动推进至优先级 2（指向 `ff1_matoya_cave` 的 `Matoya`）。

---

## 5. 追踪选择持久化、恢复时序与保存地点边界

### 5.1 存档字段与恢复顺序守卫
1. **单一字符串字段持久化**：
   - 正式菜单存档（`save_from_menu` / `generate_save_records`）与探索快照（`capture_exploration_snapshot`）均通过 `bounty_tracking_id = BountyTrackingState.service().export_selection()` 保存当前选中的唯一任务 ID 字符串。
2. **先恢复依赖状态、最后重验追踪资格**：
   - 在正式读档（`LoadSave._load_record`）与快照恢复（`GameState.restore_exploration_snapshot`）中，系统严格按照以下顺序执行：
     $$\text{restore\_clear\_progress (含 cycle\_index)} \longrightarrow \text{StoryManager.apply\_progress (含 flags / beat\_status)} \longrightarrow \text{恢复 party\_runtime / inventory} \longrightarrow \text{restore\_saved\_bounty\_tracking}$$
   - 在 `StoryManager.apply_progress()` 发出 `story_changed` 信号瞬间，新档的 `inventory` 尚未写入，此时 `BountyTrackingState._sync()` 可能会因 `mermaid_scale_delivery` 暂时查不到 `"106"` 鳞片而先清空旧选择；紧接着在 `inventory` 恢复完毕后，末尾调用的 `restore_saved_bounty_tracking()` -> `state.restore_selection(saved_id)` 会在**新档全部依赖（`flags` + `beat_status` + `inventory` + `party_runtime` + `cycle_index`）齐备后**重新调用 `MODEL.target(saved_id)`，从而100% 准确恢复 `"mermaid_scale_delivery"` 等依赖背包物品的支线追踪选择。

### 5.2 保存地点门禁与验证闭环记录

- **保存地点门禁**：根据 `GameState.can_save_progress()`，人鱼湾（`mermaid_bay`）、沙月旧军火藏室（`sand_moon_armory`）、皇家武器藏室（`old_kingdom_vault`）及 FF1 四处室内/洞窟均不在普通菜单正式保存白名单内（玩家需返回大世界 `res://scene/map_world.tscn` 进行正式槽位保存；而在大世界跨图状态下，`provider.target(id)` 正常返回目标方位，`provider.live_source(host, id)` 正常返回 `null`）。

| 验证模块 | 证据路径 (`docs/verification/restart-20261027-*`) | 结果指标 | 覆盖重点与边界说明 |
| :--- | :--- | :--- | :--- |
| **`mermaid_scale_delivery` 作者与 T01 独验** | `D06/mermaid-tracking-candidate-20261028/`<br/>`D01/mermaid-tracking/`<br/>`T01/mermaid-tracking-20261028/`<br/>`T01/mermaid-tracking-metal-20261028/` | 作者组件 `20/20` + T01 独验 `15/15` & Metal `12/12` (`exit 0`) | 严格布尔旗、`ch04_night_song` 完成、鳞片 `"106"` 在包核验、珍珠 `"107"` 容量满不丢目标、`LiuGe` 四角框高亮与交付后自动清退。 |
| **`sand_armory_supplies` 作者与 T01 独验** | `D06/sand-armory-tracking-candidate-20261028/`<br/>`D01/sand-armory-tracking/`<br/>`T01/sand-armory-tracking-20261028/`<br/>`T01/sand-armory-tracking-metal-20261028/` | 作者组件 `18/18` + T01 独验 `15/15` & Metal `12/12` (`exit 0`) | `npc_s_armory_revealed` 接取、`ArmoryChest` 无 `npc_id` 精确登记高亮、开箱后自动终止追踪。 |
| **`royal_armor` 作者与 T01 独验** | `D06/royal-armor-tracking-candidate-20261028/`<br/>`D01/royal-armor-tracking/`<br/>`T01/royal-crown-tracking-20261028/`<br/>`T01/royal-armor-tracking-metal-20261028/` | 作者组件 `19/19` + T01 独验 `16/16` & Metal `12/12` (`exit 0`) | `ch08_qianluo_lineage` 前置、`RoyalArmorChest` 无 `npc_id` 精确登记（排除同室 `RoyalAltar` 替身）、领甲后自动终止。 |
| **`ff1_crown_chain` 五阶段链作者与 T01 独验** | `D12/ff1-crown-tracking-contract-20261028/`<br/>`D06/ff1-crown-tracking-20261028/`<br/>`D01/ff1-crown-tracking/`<br/>`T01/crown-tracking-metal-20261028/` | 作者组件 `28/28` + T01 Metal 独验 `14/14` (`exit 0`) | 5 阶段逆序优先级、3 枚 Legacy 独立旗兼容、已开空箱无冠返回 `{}`、4 处无 `npc_id` 实体高亮（排除 `ElfPrince` 替身）。 |
| **支线追踪跨进程冷读持久化（T02）** | `D12/tracking-persistence-contract/`<br/>`T02/tracking-persistence-20261028/` | 双槽 Producer `19/19` + 军火 Cold `20/20` (`exit 0`)；人鱼 Cold 恢复顺序通过（注：`encyclopedia_item_106` 到访采样差分已归因记录） | 验证大世界 `(400, 1408)` 双槽正式保存后，新进程冷启动在恢复 `Story` 与 `inventory` 后准确还原 `mermaid_scale_delivery` 与 `sand_armory_supplies` 追踪选择；`royal_armor` 与 `ff1_crown_chain` 共用同一套字符串保存/恢复通道，未单独重复开新进程冷读相。 |
