# 寻宝罗盘（藏宝雷达 V1）、盗贼陷阱感知与沼泽守箱敌先手实现规范（2026-10-30）

> **关联文档**：  
> - 全域隐秘宝箱雷达、勘探者罗盘与探索率规范：[game/world/TREASURE_RADAR_AND_COMPASS_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/TREASURE_RADAR_AND_COMPASS_SPEC.md)  
> - 地宫陷阱、环境危害与浮空轻步免疫规范：[game/world/DUNGEON_TRAPS_AND_ENVIRONMENTAL_HAZARDS_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/DUNGEON_TRAPS_AND_ENVIRONMENTAL_HAZARDS_SPEC.md)  
> - 盗贼偷窃、开锁与场外感知规范：[game/world/THIEF_STEAL_AND_LOOT_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/THIEF_STEAL_AND_LOOT_SPEC.md)  
> - 隐藏密道与探索规范：[game/world/HIDDEN_PASSAGES_AND_EXPLORATION_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/HIDDEN_PASSAGES_AND_EXPLORATION_SPEC.md)  
> - 待办与系统状态总索引：[docs/PENDING_FEATURES_INDEX_2026-10-30.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/docs/PENDING_FEATURES_INDEX_2026-10-30.md)

---

## 1. 背景与 V1 架构定位

在《最终幻想 5》（FF5）与《最终幻想：维度》（FF Dimensions）的地宫探索体系中，「勘探者罗盘」的声学距离脉冲、「盗贼陷阱感知」的危险宝箱高亮预警以及「箱中魔物（Monster-in-a-Box）」的敌方先手伏击共同构成了高张力的寻宝闭环。本项目在 **2026-10-24 至 2026-10-30（提交 `15711c179`、`33a3634ff`、`3136a57ef`、`ef360f766`）** 分阶段落地了以下四大探索子系统：

1. **当前地图公开宝箱计数 HUD V1（2026-10-24 已落地基线）**：
   - 当前地图公开宝箱常驻可见，HUD 实时展示当前地图已安装且可见的公开宝箱 `已开启 / 总数`，仅依据原开箱 `flag` 判定，不要求盗贼感知，也不替代含隐藏密室的全域 100% 完成率印章。
2. **勘探者罗盘（ID `2131`）与动态声学雷达 V1（提交 `33a3634ff`）**：
   - 在 `json/equipment/equipment.json` 新增正式饰品 `2131`（`source_id = "treasure_explorer_compass"`，名称 `"勘探者罗盘"`），上架宁静村防具店（`house:House2` · `Armorer` 皮具婆婆，售价 `1200G` / 回收价 `600G`）。
   - 当当前受控队伍中有成员**实际穿戴**该饰品时（仅放在背包不生效），在 `256.0 px`（8 格）半径内对最近一个已安装、可见且未开启的公开宝箱输出顶部罗盘指针偏转、屏幕边缘金光脉冲与音调/频率随距离连续变化的 `geo_radar_ping.mp3` 声学提示。
3. **盗贼陷阱感知 V1（`trap_sense.gd` · 提交 `3136a57ef`）**：
   - 当当前受控队伍中存在已解锁且 `JLV >= 1` 的现职盗贼（`job_id == "thief"`）时，在沼泽洞窟地下三层（`ff1_marsh_b3`）无需消耗 MP 或穿戴罗盘，自动对 `160.0 px`（`5 × 32 px`）半径内未击败守卫且未开启的四座魔物守卫宝箱叠加半透明黄色呼吸高亮着色器（`TrapSenseGlow`）。
4. **沼泽四守箱敌方先手伏击（`trap_chest_ambush.gd` · 提交 `15711c179`）与 `ExplorationLoading` 模态撤显守卫（提交 `ef360f766`）**：
   - 为 `ff1_marsh_b3` 四处 `marsh_guarded_chest` 遭遇精确注入 `opening_side = "enemy"` 与 `cannot_escape = true`；
   - 在 `SceneLoader` 挂载 `ExplorationLoading` 探索加载模态时，同步触发 `TreasureRadar` 与 `TrapSense` 立即撤除 HUD 指针、停止雷达蜂鸣并清理箱体呼吸高亮。

---

## 2. 核心模块与代码职责矩阵

| 子系统 | 模块路径 | 核心职责 |
| :--- | :--- | :--- |
| **装备与商店目录** | [equipment.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/equipment/equipment.json) (`id: 2131`)<br/>[exploration_residents.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/maps/exploration_residents.json) (`house:House2` / `ff1_marsh_b3`) | 定义饰品 `2131`「勘探者罗盘」（买 `1200G` / 卖 `600G`），配置宁静村 `Armorer` 货架及 `ff1_marsh_b3` 四处 `marsh_guarded_chest` 守卫宝箱。 |
| **寻宝罗盘数据算子** | [treasure_radar_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/treasure_radar_data.gd) | 校验目录合法性与受控队员饰品穿戴状态 `equipped()`、计算 `256.0 px` 连续距离/角度/蜂鸣间隔/音高 `parameters()`、扫描最近未开公开宝箱 `nearest()` 及祖先存活判定 `live()`。 |
| **寻宝罗盘 HUD 与声源** | [treasure_radar.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/treasure_radar.gd) | 在探索 HUD 安装 `TreasureRadar` 控件、绘制顶部金色罗盘圆环与旋转指针、屏幕边缘脉冲框、驱动 `RadarPing` (`geo_radar_ping.mp3`) 音效及全模态/迷雾/离树撤显守卫。 |
| **盗贼陷阱感知数据算子** | [trap_sense_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/trap_sense_data.gd) | 核验受控队伍现职 `thief`（已解锁且 `JLV 1..20`）资格 `eligible()`、提取 `ff1_marsh_b3` 四处守箱白名单 `entries()`、筛选 `<= 160.0 px` 未胜且未领奖箱体 `targets()`。 |
| **盗贼陷阱感知渲染器** | [trap_sense.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/trap_sense.gd) | 在 `ff1_marsh_b3` 宿主挂载 `TrapSense` 节点，为目标宝箱的 `NpcArtwork` 动态添加挂载 `GLOW_SHADER` 的子 `Sprite2D` (`TrapSenseGlow`)，并在模态/转场/换档时即时清理。 |
| **沼泽守箱战与敌先手** | [marsh_treasure.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/marsh_treasure.gd)<br/>[trap_chest_ambush.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/trap_chest_ambush.gd) | 构造沼泽四守箱固定遭遇、核对神秘钥匙与守卫目录后通过 `trap_chest_ambush.gd::apply()` 注入 `opening_side = "enemy"`，并在战胜返回后执行同源安全领奖。 |
| **世界 HUD 统一挂载口** | [world_exploration.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/world_exploration.gd) | 在探索 HUD 与 `MiniMap` 创建完毕后（第 366–367 行），统一调用 `treasure_radar.gd::install()` 与 `trap_sense.gd::install()`。 |

---

## 3. 勘探者罗盘（ID `2131`）与动态声学雷达 V1 实现规格

### 3.1 饰品数据定义与商店投放 (`equipment.json` & `exploration_residents.json`)

1. **正式饰品条目（[equipment.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/equipment/equipment.json) 第 3360–3379 行）**：
   - `id`: `2131`（兼容 JSON 数值 `2131` 与 `2131.0`）
   - `source_id`: `"treasure_explorer_compass"`
   - `name`: `"勘探者罗盘"`
   - `equip_type`: `"accessory"`（饰品槽，无额外攻防数值加成，全职业/全角色皆可穿戴）
   - `price`: `1200` / `sell_price`: `600`
2. **商店获取路径（[exploration_residents.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/maps/exploration_residents.json) 第 535–555 行）**：
   - 挂载于宁静村防具屋 `house:House2` 的防具商 `Armorer`（「皮具婆婆」，`npc_id = "npc_v_armorer"`，坐标 `(784, 552)`），`service.stock` 列表为 `["2015", "2016", "2017", "2018", "2131"]`。
3. **穿戴激活校验（[`treasure_radar_data.gd::equipped()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/treasure_radar_data.gd#L10-L18)）**：
   - 首先校验 `equipment.json` 目录中存在 `id in [2131, 2131.0]`、`name == "勘探者罗盘"`、`source_id == "treasure_explorer_compass"` 且 `equip_type == "accessory"` 的合法注册项；
   - 随后遍历 `GameState.get_party_view()` 返回的当前受控队员视图，仅当存在 `member.get("accessory") == "2131"` 时返回 `true`。**仅购买放在背包中而未穿戴在受控队员饰品栏时，雷达严格不启动**。

### 3.2 公开宝箱扫描过滤与连续声学数学模型 (`treasure_radar_data.gd`)

#### 3.2.1 目标扫描与收据去重 (`nearest(host, player_position, read_flag)`)

`nearest()` 遍历当前地图宿主 `host.get_children()`，候选节点必须同时满足以下全部条件：
1. **存活与可见性**：节点为 `Node2D`、`live(child) == true`（自身及所有祖先均在场景树内且未 `is_queued_for_deletion()`）且 `child.is_visible_in_tree() == true`；
2. **宝箱元数据特征**：`child.get_meta("resident_config", {})` 为 `Dictionary`，包含非空字符串 `name`、`texture`、`opened_texture`，且满足 `title.contains("宝箱") or texture.contains("chest")`；
3. **服务类型白名单**：`service.get("kind") in ["gift", "marsh_guarded_chest"]`（**排除珍珠贝、NPC 赠礼或未安装的暗道对象**）；
4. **收据去重与严格布尔未开判定**：`service.get("flag")` 为非空字符串且在本次扫描中未重复出现（`receipts` 字典去重）；调用 `StoryManager.get_flag(flag, false)` 返回值必须**严格为 `bool` 类型且值为 `false`**（若旗标损坏为非布尔值，绝不误判为未开宝箱）；
5. **最近欧氏距离筛选**：在所有满足 `distance <= 256.0`（含 `256.0` 边界）的未开公开宝箱中，选出欧氏距离 `distance` 最小的一座。

#### 3.2.2 连续声学与指针参数公式 (`parameters(origin, target)`)

当 `distance = (target - origin).length() <= 256.0` 时，不分档位阶跃，严格按 [TREASURE_RADAR_AND_COMPASS_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/TREASURE_RADAR_AND_COMPASS_SPEC.md) 第 3.1 节连续线性公式计算：

$$\theta = \operatorname{atan2}(target.y - origin.y,\; target.x - origin.x)$$

$$\text{interval} = 0.3 + \frac{\text{distance}}{256.0} \times 0.9 \in [0.3\text{ s},\; 1.2\text{ s}]$$

$$\text{pitch} = 1.8 - \frac{\text{distance}}{256.0} \times 0.8 \in [1.0,\; 1.8]$$

### 3.3 HUD 渲染、声源控制与气候迷雾守卫 (`treasure_radar.gd`)

1. **HUD 视觉呈现（[`_draw()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/treasure_radar.gd#L128-L138) & `CompassCaption`）**：
   - 顶栏罗盘圆心位于 `Vector2(viewport_width / 2.0, 108.0)`，以金色 `Color("e8d79e")` 绘制半径 `16.0 px` 的圆环与指向 `angle` 方向的三角形磁针；
   - 圆环下方 `(viewport_width / 2.0 - 128.0, 126.0)` 处居中显示文字标签 `CompassCaption`：`"勘探者罗盘 · %d px" % roundi(distance)`；
   - 每次触发蜂鸣时将 `_pulse` 置为 `1.0`（以 `2.0 / s` 衰减），在视口四周绘制内缩 `3 px`、线宽 `4.0 px`、透明度 `alpha = _pulse * 0.35` 的金色屏幕边缘脉冲框；
   - 全组件设置 `mouse_filter = Control.MOUSE_FILTER_IGNORE`，绝不拦截鼠标点击或挤压原有 HUD 布局。
2. **洞窟与真实气候雾精准区分（[`_weather_fogged(host)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/treasure_radar.gd#L109-L111)）**：
   - 当地图设置了 `host.get_meta("navigation_obscured", false) == true`（如迷雾森林等常驻迷雾图）时，雷达静默失效；
   - 对于动态天气迷雾，**仅当宿主实际挂载了脚本为 `exploration_climate.gd` 的 `ExplorationClimate` 子节点**，且 `CLIMATE.state_at(float(GameState.play_seconds)).weather == "fog"` 时才判定为起雾失效；无气候节点的室内或地下洞窟绝不会仅因全局游戏时钟落入起雾时段而误关雷达。

---

## 4. 沼泽四守箱敌先手伏击与盗贼陷阱感知 V1 实现规格

### 4.1 沼泽洞窟 B3 四处守卫宝箱数据表 (`ff1_marsh_b3`)

在 [exploration_residents.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/maps/exploration_residents.json)（第 5707–5849 行）中，`ff1_marsh_b3` 共配置 11 座宝箱，其中 **4 座为魔物守卫宝箱（`kind == "marsh_guarded_chest"`）**，其余 7 座为普通 `gift` 宝箱：

| 节点名 (`node_name`) | 地图坐标 (`position`) | 守卫魔物 (`guard_id` × `guard_count`) | 守卫击败旗 (`guard_flag`) | 神秘钥匙门槛 (`required_flags`) | 开箱领奖旗 (`flag`) | 战利品 (`item_id` / `gold`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`MarshRoom10Crown`** | `(496, 568)` | `ff1_pr_032`（夺灵魔 Piscodemon）× `4` | `ff1_marsh_guard_Room10Crown` | 无需神秘钥匙 | `chest_ff1_MarshRoom10Crown` | 物品 `111`（王冠 ×1） |
| **`MarshRoom13`** | `(208, 776)` | `ff1_pr_036`（巨蟒 Anaconda）× `6` | `ff1_marsh_guard_Room13` | 需 `ff1_mystic_key` | `chest_ff1_MarshRoom13` | 装备 `2056`（秘银手镯 ×1） |
| **`MarshRoom14`** | `(496, 776)` | `ff1_pr_032`（夺灵魔 Piscodemon）× `4` | `ff1_marsh_guard_Room14` | 需 `ff1_mystic_key` | `chest_ff1_MarshRoom14` | 物品 `9`（凤凰尾羽 ×1） |
| **`MarshRoom16`** | `(1072, 776)` | `ff1_pr_032`（夺灵魔 Piscodemon）× `4` | `ff1_marsh_guard_Room16` | 需 `ff1_mystic_key` | `chest_ff1_MarshRoom16` | 金币 `1020 G` |

### 4.2 守箱战敌方先手注入与领奖守卫 (`marsh_treasure.gd` & `trap_chest_ambush.gd`)

1. **敌方先手伏击（[`trap_chest_ambush.gd::apply(encounter)`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/trap_chest_ambush.gd#L10-L27)）**：
   - `marsh_treasure.gd::encounter_for(node_name)` 在构造守箱遭遇后，必须通过 `trap_chest_ambush.gd::apply(encounter)` 进行深拷贝校验与增补；
   - `apply()` 严格核对 `source == "series_dungeon"`、`zone == "ff1_marsh_b3"`、`encounter_id == "ff1_marsh_chest_" + entry.node_name`、敌人阵容 `[guard]`、数量 `guard.count`、`escape == {"can_escape": false, "rate": 0}` 及 `is_chest_monster == true`；
   - 校验通过后返回独立副本并注入 **`result.opening_side = "enemy"`**，交由 `BattleScene` 与 `BattleTimelineController` 在开局直接启动敌方先攻回合（界面提示「敌人先攻击」且禁用逃跑）。
2. **战后返回与同源领奖守卫（[`marsh_treasure.gd::claim()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/marsh_treasure.gd#L62-L75) & [`settle_return()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/marsh_treasure.gd#L88-L99)）**：
   - 战胜全部守卫后，`record_victory()` 置位对应的 `guard_flag = true`；
   - 返回地图触发 `settle_return(host)` 时，优先匹配刚刚击败的 `current_id` 宝箱调用 `claim(host, pending)`；若当时背包已满导致未能领奖，`guard_flag` 保持 `true` 且 `flag` 保持 `false`，玩家整理背包后重新调查箱体即可直接补领，无需重打守卫；
   - `claim()` 在调用 `SERVICES.claim_gift()` 前后严格校验 `is_same(owner, GameState.party_runtime)`、`_claim_host_live(host)` 与 `_claim_host_live(chest)`，防止同步通知期间换档或切场篡改旧箱开箱动画。

### 4.3 盗贼陷阱感知资格、范围与呼吸着色器 (`trap_sense_data.gd` & `trap_sense.gd`)

```mermaid
flowchart TD
    Frame[TrapSense 每帧 _process / Story 变更 / Loader 信号] --> CheckCtx{宿主为 ff1_marsh_b3 且未离树/未换档/非模态?}
    CheckCtx -- 否 --> ClearAll[立即销毁全部 TrapSenseGlow 覆盖节点]
    CheckCtx -- 是 --> CheckThief{受控队伍存在已解锁且 JLV 1..20 的现职 thief?}
    CheckThief -- 否 --> ClearAll
    CheckThief -- 是 --> ScanFour[遍历 SOURCE_NAMES 四个正式守箱节点]
    ScanFour --> FilterBox{节点存活可见 & resident_config 匹配 & 距离 <= 160px & guard_flag==false & flag==false?}
    FilterBox -- 匹配 --> MountGlow[在 NpcArtwork 下挂载 TrapSenseGlow 子 Sprite2D\n应用黄色半透明边缘呼吸 Shader]
    FilterBox -- 不匹配/已胜/超距 --> RemoveGlow[移除该箱对应的 TrapSenseGlow 子节点]
```

1. **双重盗贼资格校验（[`trap_sense_data.gd::eligible()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/trap_sense_data.gd#L12-L23)）**：
   - 遍历 `GameState.get_party_view()`（仅限当前受控分队成员），要求 `member.get("job_id") == "thief"`；
   - 同时回查 `StoryManager.get_unlocked_jobs()` 确认 `JOB_RULES.allowed(actor, "thief", unlocked)`，并核对同档 `GameState.party_runtime[actor]` 的真实 `job_id == "thief"` 及 `jobs["thief"].level` 落在整数 `[1, 20]` 范围内。
2. **四箱精确白名单与 `160.0 px` 半径判定（[`trap_sense_data.gd::targets()`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/data/trap_sense_data.gd#L32-L49)）**：
   - 白名单固定为 `SOURCE_NAMES = ["MarshRoom10Crown", "MarshRoom13", "MarshRoom14", "MarshRoom16"]`，`ff1_marsh_b3` 其余 7 座普通宝箱绝不触发陷阱高亮；
   - 要求节点 `source.get_meta("resident_config", {}) == entry`、`origin.distance_to(source.global_position) <= 160.0`（5 格 × 32px，含 `160.0` 边界）；
   - `guard_flag` 与 `flag` 读取值必须**严格为 `bool` 且均为 `false`**（一旦守卫已被击败 `won == true` 或宝箱已领奖 `claimed == true`，高亮立即撤除）。
3. **非侵入式黄色呼吸覆盖层（[`trap_sense.gd`](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/trap_sense.gd#L4-L13)）**：
   - 不替换原宝箱 `NpcArtwork` 的 `texture`、`material` 或物理碰撞体，而是实例化名为 `"TrapSenseGlow"` 的子 `Sprite2D` 挂入 `art` 节点下，完整同步 `texture`/`centered`/`offset`/`hframes`/`vframes`/`frame`/`flip_h`/`flip_v`；
   - `GLOW_SHADER` 采用 `render_mode unshaded`，通过四邻域像素 Alpha 差提取边缘轮廓并叠加正弦呼吸：
     $$\text{breath} = 0.65 + 0.35 \sin(4.0 \times \text{TIME})$$
     $$\text{COLOR} = \operatorname{vec4}\bigl(1.0,\; 0.86,\; 0.08,\; (0.20a + 0.75\max(0.0, \text{edge} - a)) \times \text{breath}\bigr)$$

---

## 5. `ExplorationLoading` 模态与生命周期撤显守卫

在探索转场过程中，`SceneLoader` 会先将 `ExplorationLoading` 模态节点挂入场景树并暂停原地图，随后再切换 `current_scene`。若不监听 `SceneLoader` 子节点挂载事件，原地图被暂停期间旧的 `TreasureRadar` 指针/蜂鸣或 `TrapSense` 黄色覆盖层会残留在加载界面底下。

为此，[treasure_radar.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/treasure_radar.gd#L55-L106) 与 [trap_sense.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/trap_sense.gd#L46-L91) 均实现了统一的**加载模态同步撤显守卫（提交 `ef360f766`）**：

1. **信号监听与即时清理**：
   - 在 `_ready()` 中连接 `SceneLoader.child_entered_tree.connect(_on_loader_child_entered)`，并在 `_exit_tree()` 中安全断开；
   - 当 `_on_loader_child_entered` 检测到 `SceneLoader.is_loading_exploration() == true` 时，立即同步调用 `refresh()`，在 `SceneLoader` 暂停原场景树之前执行 `_clear()`（停止 `RadarPing` 音频、隐藏罗盘指针、销毁全部 `TrapSenseGlow` 节点）。
2. **取消加载恢复 vs 正式切场永久退役**：
   - 在 `refresh()` 中，`SceneLoader.is_loading_exploration()`、非 `Mode.WORLD`、`Dialogic.current_timeline != null`、`exploration_dialogue_active == true` 等临时模态仅执行 `_clear()` 而不置 `_retired = true`；若加载被取消且仍留在同一原场景，下一帧自动恢复探测与高亮；
   - 一旦检测到 `not is_same(_owner, GameState.party_runtime)`、`_cycle != GameState.cycle_index`、`host != get_tree().current_scene`（且 `_initialized == true`）或 `Player` 节点被替换/离树，立即将 `_retired = true` 并 `set_process(false)`，永久退役旧控制器，绝不跨档或跨场复活。

---

## 6. 验证闭环记录与待裁扩展边界

### 6.1 作者与独立验证闭环记录

| 验证模块 | 证据路径 (`docs/verification/restart-20261027-*`) | 通过指标 | 覆盖重点 |
| :--- | :--- | :--- | :--- |
| **寻宝罗盘获取、探测与存读档** | `D01/treasure-radar-central-20261030/`<br/>`D07/treasure-radar-20261030/`<br/>`T01/treasure-radar-ui-metal-20261030/` | 作者组件 `26/26` + 气候雾 `6/6` + 获取全链 Metal `23/23` + Save/Cold `17/17` & `14/14` + T01 独验 `19/20` + 卸装信号 `6/6` (`exit 0`) | 宁静村 `House2` 1200G 购买 `2131` → 穿戴 → 256px 距离/音高/间隔连续计算 → 洞窟无气候不误判雾 → 开箱/卸装即停声撤标 → 跨进程存读档恢复。 |
| **沼泽四守箱敌先手伏击** | `D01/trap-chest-central-20261030/`<br/>`D06/trap-chest-20261030/`<br/>`T01/trap-chest-ui-metal-20261030/` | 作者组件 `22/22` + 开局链 `12/12` + T01 视口独验 `14/14` (`exit 0`，零诊断) | `ff1_marsh_b3` 四处 `marsh_guarded_chest` 触发 `opening_side = "enemy"` 与禁逃，视口实拍确认「敌人先攻击」。 |
| **盗贼陷阱感知 V1** | `D01/trap-sense-central-20261030/`<br/>`D07/trap-sense-20261030/`<br/>`T01/trap-sense-ui-metal-20261030/` | 作者源级尾段 `12/12` + T01 原地图 Metal `12/12` (`exit 0`，零诊断) | 現职 `thief`（`JLV >= 1`）靠近沼泽四守箱 `<= 160px` 显示黄色半透明呼吸覆盖，7 座普通箱不误标，原贴图/材质/碰撞/SQL 全守恒。 |
| **`ExplorationLoading` 模态撤显守卫** | `D07/radar-loading-restore-20261030/`<br/>`D07/trap-loading-restore-20261030/`<br/>`T01/radar-loading-ui-headless-20261030/`<br/>`T01/trap-loading-ui-20261030/` | 作者 Radar `14/14` + 作者 TrapSense `14/14` + T01 独验通过 (`exit 0`) | `SceneLoader` 挂载 `ExplorationLoading` 暂停原图前同步清空罗盘指针/音效与 `TrapSenseGlow` 覆盖，取消加载可恢复、正式切图不残留。 |

### 6.2 密道透视与全域全收集待裁边界（未实现项说明）

根据 [TREASURE_RADAR_AND_COMPASS_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/TREASURE_RADAR_AND_COMPASS_SPEC.md)、[THIEF_STEAL_AND_LOOT_SPEC.md](file:///Users/hooksvue/Desktop/godot-2d-turn-based/game/world/THIEF_STEAL_AND_LOOT_SPEC.md) 及 `docs/verification/restart-20261027-D07/RESUME_2026-10-30_DOMAIN_BACKLOG.json` 的排查结论，以下规划特性因规范冲突或缺少地图底层数据合同而暂缓实施：

1. **盗贼密道透视（Find Passages）与场外疾走/警戒冲突**：
   - **技能表冲突**：`THIEF_STEAL_AND_LOOT_SPEC.md` 规划的「JLV1 疾走、JLV3 警戒、JLV5 密道透视、JLV8 必逃」与正式运行目录 `json/job/jobs.json` 中的盗贼技能树（JLV1 偷窃、JLV4 `tech_thief_quick_escape` 战斗逃跑率提升、JLV8 抢夺等）不一致；
   - **缺少假墙与暗道几何数据**：当前 `ff1_marsh_b3`、`chaos_shrine` 等地图 JSON 中的墙体均为实心物理碰撞墙或已注册的 `locked_doors`（需神秘钥匙开启的正式门），尚无任何获批的「可穿行假墙遮罩矩形（Alpha 0.35）」与暗道通行目标坐标，严禁将正式上锁门篡改为暗道。
2. **地面落穴（Pitfalls）、尖刺机关与学者食人箱冷汗预警**：
   - `DUNGEON_TRAPS_AND_ENVIRONMENTAL_HAZARDS_SPEC.md` 规划的落穴跨层跌落、尖刺击退、毒气箱以及拟态食人箱（`mob_mimic_standard` / `boss_grand_mimic`）尚无对应的地图图层元数据与怪物目录条目；当前 `TrapSense` 仅精确感知 `ff1_marsh_b3` 四处 `marsh_guarded_chest`。
3. **全域 100% 宝箱全收集黄金印章与 +100 AP 奖励**：
   - 当前公开宝箱计数 V1 与勘探者罗盘 V1 均为只读辅助工具，不发放区域全收集 `+100 AP`、`acc_thief_king_gloves`（盗贼王手套）或加盖 `【★AREA MASTERED】` 印章；全域 248 宝箱分母统计待隐藏密室合同落地后统一接入。

### 2026-12-12 地形脉动、勘探者罗盘和陷阱感知

- verify_treasure_radar.gd 在隔离环境预置钥匙、角色进度、脚点和战果。原防具店购入后只有穿戴才生效，第二位塞拉佩戴时 257/256 px、非队首盗贼 161/160 px 边界通过。四只守箱配置、普通箱、模拟加载遮挡与恢复均通过。
- 守箱 16 战果完整后撤高亮但余箱仍 11，交互实领 1020 G 后降至 10。未实打该守卫。图标、居民贴图、蜂鸣资源与 41 箱目录通过，无窗口未做人眼或听感验收。
