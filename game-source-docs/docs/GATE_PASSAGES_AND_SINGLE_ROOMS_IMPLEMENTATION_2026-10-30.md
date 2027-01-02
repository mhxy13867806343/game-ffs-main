# 门道通行点、单层遗迹与可选探索室实现规范（2026-10-30）

## 1. 背景与范围

本规范汇总 2026-10-28 至 2026-10-30 期间接入大陆路由与单场景探索框架的 **10 组（共 12 张 `map_id`）** 门道通行点、单层遗迹与多室可选探索场景的完整实现契约，同时明确 `archive_west`（古书馆西门）与 `palace_north`（王宫北门）两处静态门道的暂缓边界。

### 1.1 覆盖地图范围

| 分类 | `map_id` | 中文名称 | 大陆锚点 ID (`world_id`) | 章节门禁 (`GATE_BEAT` / 条件) | 区域推荐等级 (`area_levels.json`) | 图鉴地理 `REGISTERED_PATHS` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 单层祭坛遗迹 | `wind_altar_in` | 风祀台 | `loc_wind_altar` `(720, 200)` | `ch00_arrive_temple` | `[3, 5]` (`early_altar_group`) | `["wind_altar_in"]` |
| 单层祭坛遗迹 | `earth_altar_in` | 土祀台 | `loc_earth_altar` `(400, 340)` | `ch00_arrive_temple` | `[3, 5]` (`early_altar_group`) | `["earth_altar_in"]` |
| 单层剧情馆舍 | `gardenia_in` | 园月馆 | `loc_gardenia_hall` `(320, 1460)` | `ch07_sand_moon` | `[22, 25]` (`gardenia_hall_group`) | `["gardenia_in"]` |
| 单层庆典舞台 | `fuga_stage` | 风歌台 | `loc_fuga_stage` `(1440, 1400)` | `ch03_false_king` | `[10, 13]` (`fuga_stage_group`) | `["fuga_stage"]` |
| 海湾单层聚落 | `capo_fisher` | 卡波渔村 | `loc_capo_fisher` `(1660, 1520)` | `ch04_sea_route` | `[13, 16]` (`capo_fisher_group`) | `["capo_fisher"]` |
| 门道通行点 | `factory_west_gate` | 织造西门 | `loc_factory_west_gate` `(1920, 400)` | `ch06_factory_city` | `[19, 22]` (`factory_west_gate_group`) | `["factory_west_gate"]` |
| 门道通行点 | `capital_sw_gate` | 帝都西南门 | `loc_capital_sw_gate` `(2300, 1340)` | `ch11_new_crystal` | `[40, 44]` (`capital_sw_gate_group`) | `["capital_sw_gate"]` |
| 门道通行点 | `liene_gate` | 黎恩关 | `loc_liene_gate` `(1840, 540)` | `always`（常驻开放） | `[0, 5]` (`liene_gate_group`) | `["liene_gate"]` |
| 海上单室探索 | `wreck_shoal` | 沉舟滩 | `loc_wreck_shoal` `(80, 1240)` | `WorldTravelData.has_ship()` 且 `world_travel_mode == "ship"` | `[13, 16]` (`wreck_shoal_group`) | 未列入（仅显式单向/双向登滩） |
| 三层塔式遗迹 | `ember_spire` / `ember_spire_2` / `ember_spire_3` | 再生塔 / 再生塔二层 / 再生塔三层 | `loc_ember_spire` `(2300, 800)` | `ch05_fire_general` | `[16, 19]` (`ember_spire_group`) | `["ember_spire"]` 等 3 条 |

---

## 2. 模块化分层架构与中央接入点

所有门道与单室/多室遗迹均采用统一的四层解耦模式（`wreck_shoal` 因主动登滩与船只模式附加 `travel` / `loading` 控制层），避免在 `map_world.gd` 或 `story_map_scene.gd` 堆叠散乱硬编码：

1. **静态路由与契约层 (`gdscripts/scene/world/*_route.gd`)**
   - 定义地图常量（`MAP_ID`、`WORLD_ID`、`WORLD_POSITION`、`WORLD_RETURN`、`SPAWN`、`GATE_BEAT` 等）。
   - 提供 `supports_map(map_id)`、`is_open()`、`entries()`、`navigation_hint()`、`hud_status()`、`investigations(map_id)`。
   - 提供出生点与几何合法性纯函数：`safe_foot(point)` / `safe_foot_for(map_id, point)`、`valid_record(record)`、`valid_snapshot(data)`。
   - 提供门禁判定：`can_enter()`、`can_return(host, target, point)` 或 `can_enter_room(host, target, point)`。
2. **环境构建与碰撞补丁层 (`gdscripts/scene/map/*_route_environment.gd`)**
   - 继承对应静态环境脚本（如 `wind_altar_in_environment.gd`、`gate_passage_environment.gd`、`capo_fisher_environment.gd`、`ember_spire_environment.gd`）。
   - 在 `build(root)` 中隐藏占位静态文案或按门户注册结果由 `confirm_registered_portal(portal_id, area)` 动态隐藏已激活方向的占位标签（例如 `factory_west_gate` 隐藏 `GateTitle` 与 `EastPalace`，保留未接通的 `WestRoad`）。
   - 在 `resolve_spawn(raw)` 中调用 `Route.safe_foot(raw)`，非法或穿墙坐标统一回退至正式 `SPAWN`。
3. **局内调查与音效控制层 (`gdscripts/scene/world/*_sites.gd`)**
   - 管理房内水晶/碑文/舞台/甲板调查点及一次性音效生命周期（如风祀台、土祀台 2 秒 `draft1.ogg` 单调时钟截断）。
   - 在 `wreck_shoal` 中管理主动式 NPC 交互节点（`WreckShoalLanding`、`WreckDeckSurvey`、`WreckShoalReturn`）。
4. **访问凭据与异步回滚账本层 (`gdscripts/scene/world/*_visit.gd`)**
   - 挂载为 `StoryMapScene` 子节点（如 `WindAltarVisit`、`FactoryWestGateVisit`、`LieneGateVisit`），绑定当前 `party_runtime` 引用（`is_same`）、`cycle_index` 与队伍快照。
   - 负责门户身份核验、切场前状态快照捕获、切场失败或重入时的精确回滚，以及低等级/未解锁状态下的合法读档安全退场。

### 2.1 七处中央集成入口

| 中央文件 | 职责说明 |
| :--- | :--- |
| [story_map_catalog.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/story_map_catalog.gd) | 在 `all_entries()` 中合并各 `*Route.entries()`，并在 `visible_entries()` 中过滤 `show_on_world == true` 的大陆锚点。 |
| [story_map_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/story_map_data.gd) | 在 `get_environment_script()`、`get_navigation_hint()`、`get_hud_status_text()`、`get_investigations()` 中分发至对应 `*Route`。 |
| [scene_entry_policy.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/scene_entry_policy.gd) | 在 `can_enter_scene(host, target_scene_path)` 中执行大陆入场门禁、房内门户白名单、消费凭据核验（`consumed_source`）及低等级闭门退场放行。 |
| [map_world.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/map_world.gd) | 处理大陆入口交互、锁定提示（如 `风祀台（主线抵达神殿后开放）`）、`wreck_shoal` 泊位交互以及从房内返回大陆时的落点恢复。 |
| [story_map_scene.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/story_map_scene.gd) | 在场景初始化与门户触发时挂载 `*_visit.gd` / `*_sites.gd`，调用 `capture -> consume -> SceneLoader.request_MapChange` 并在失败或延迟回调中执行 `owns_ticket` 校验与回滚。 |
| [game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd) | 在 `validate_save_story_map_state()` 与 `_is_valid_story_map_snapshot()` 中调用各 `*Route.valid_record()` 与 `valid_snapshot()`，拒绝越界、穿墙或非法类型存档。 |
| [area_levels.json](file:///Users/hooksvue/Desktop/godot-2d-turn-based/json/maps/area_levels.json) / [encyclopedia_region_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/encyclopedia_region_data.gd) | 配置区域推荐等级区间与 `REGISTERED_PATHS` 地理图鉴白名单。 |

---

## 3. 各场景详细契约与技术要点

### 3.1 单层祭坛与剧情馆台（`wind_altar_in`、`earth_altar_in`、`gardenia_in`、`fuga_stage`）

| 属性 | `wind_altar_in`（风祀台） | `earth_altar_in`（土祀台） | `gardenia_in`（园月馆） | `fuga_stage`（风歌台） |
| :--- | :--- | :--- | :--- | :--- |
| 路由脚本 | [wind_altar_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wind_altar_route.gd) | [earth_altar_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/earth_altar_route.gd) | [gardenia_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/gardenia_route.gd) | [fuga_stage_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/fuga_stage_route.gd) |
| 大陆坐标 `WORLD_POSITION` | `(720, 200)` | `(400, 340)` | `(320, 1460)` | `(1440, 1400)` |
| 大陆回城点 `WORLD_RETURN` | `(800, 180)` | `(400, 252)` | `(320, 1372)` | `(1440, 1488)` |
| 房内出生点 `SPAWN` | `(640, 780)` | `(640, 780)` | `(640, 780)` | `(640, 780)` |
| 出口门户 `WorldExit` | `(640, 880)` -> `world` | `(640, 880)` -> `world` | `(640, 880)` -> `world` | `(640, 880)` -> `world` |
| 调查点 ID 与坐标 | `WindAltarCrystalSurvey` `(640, 512)` | `EarthAltarCrystalSurvey` `(640, 512)` | `GardeniaHallSurvey` `(640, 512)` | `FugaStageSurvey` `(640, 512)` |
| 调查音效 | `draft1.ogg`（2 秒截断） | `draft1.ogg`（2 秒截断） | 无特殊环境音效 | 无特殊环境音效 |

- **土祀台大陆回城点几何裕度**：`loc_earth_altar` `(400, 340)` 北侧紧邻山地碰撞框，若按常规偏北 `80px` 会贴边；`WORLD_RETURN` 定为 `(400, 252)`，与北侧山地保留 `4px` 净距。
- **风/土祀台 2 秒音效契约（`wind_altar_sites.gd` / `earth_altar_sites.gd`）**：
  - 调查祭坛中央时在当前场景创建 `AudioStreamPlayer`（`bus = "SFX"`、`volume_db = -20.0`、`loop = false`、`process_mode = Node.PROCESS_MODE_ALWAYS`）。
  - 记录 `_stop_usec = Time.get_ticks_usec() + 2000000`，在 `_process` 中使用单调时钟判满 2 秒立即停止并销毁播放器；即使弹出暂停菜单或对话框导致场景树 `paused`，音效也不会超时挂起；离开房间（`_exit_tree`）或切场时立即清理。
- **园月馆大陆别名路径兼容**：在接入 `gardenia_in` 时，[scene_entry_policy.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/scene_entry_policy.gd) 扩展了大陆源场景判定，同时认可 `WorldMapData.MAP_WORLD_SCENE_PATH`（`res://scene/world/map_world.tscn`）与 `WorldMapData.MAP_WORLD_ALIAS_SCENE_PATH`（`res://scene/mapWorld/map_world.tscn`），确保从任一大陆场景路径进入单室均不会因源路径别名被误拒。

### 3.2 卡波渔村（`capo_fisher`）

- **路由与门户**：由 [capo_fisher_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/capo_fisher_route.gd) 定义，大陆锚点 `loc_capo_fisher` `(1660, 1520)`，回城点 `WORLD_RETURN = Vector2(1660, 1608)`，房内出生点 `SPAWN = Vector2(640, 780)`，南侧出口 `WorldExit` `(640, 880)`，解锁条件为 `StoryManager.has_seen_beat("ch04_sea_route")`，推荐等级 `[13, 16]`。
- **海湾阻挡补丁与栈桥通行**：
  - 静态环境 [capo_fisher_environment.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/capo_fisher_environment.gd) 除了四周边界墙（`walls`）外，通过 `boundary_blocks()` 增补左海湾 `Rect2(64, 592, 504, 156)`、右海湾 `Rect2(712, 592, 504, 156)` 及左右两座渔屋碰撞体，将中央栈桥 `x ∈ [568, 712]` 留作可步行通道。
  - 因此 `CapoFisherRoute.safe_foot(point)` 同时遍历 `ENVIRONMENT.walls()` 与 `ENVIRONMENT.boundary_blocks()`，防止存档坐标落在海面或渔屋内部。
- **南码头只读边界**：栈桥尽头 `CapoPierSurvey` `(640, 640)` 标题为 `南码头·仅供查看`，调查仅展示风味对白，不触发乘船出海、商店或海湾副本地图切换。

### 3.3 三处门道通行点（`factory_west_gate`、`capital_sw_gate`、`liene_gate`）

三处门道共用静态底板 [gate_passage_environment.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/map/gate_passage_environment.gd)（1280×960 门道布局，含左路锚点 `WestRoad (200, 512)`、右城锚点 `EastPalace (1080, 512)`、中下标题位 `GateTitle (640, 700)` 与 `SPAWN (640, 780)`），但按各自地理拓扑映射完全不同的门户连接：

| 门道 `map_id` | 大陆入口与回城点 | 解锁门禁与推荐等级 | 门户 1 | 门户 2 | 未接通方向处理 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `factory_west_gate`（织造西门） | `loc_factory_west_gate` `(1920, 400)` / 回城 `(1920, 488)` | `ch06_factory_city` / `[19, 22]` | `WorldReturn` `(640, 700)` -> `world` `(1920, 488)` | `EastPalace` `(1080, 512)` -> `factory_city` `(640, 780)`（单向入城） | `WestRoad (200, 512)` 保持静态占位提示（`古魔道方向未接`），不生成 Area2D 门户 |
| `capital_sw_gate`（帝都西南门） | `loc_capital_sw_gate` `(2300, 1340)` / 回城 `(2320, 1428)` | `ch11_new_crystal` / `[40, 44]` | `WorldReturn` `(200, 512)` -> `world` `(2320, 1428)` | `EastPalace` `(1080, 512)` -> `empire_capital` `(640, 780)`（单向入城） | `GateTitle (640, 700)` 保留为房间标题，不挂门户 |
| `liene_gate`（黎恩关） | `loc_liene_gate` `(1840, 540)` / 从大陆进入落 `(640, 780)` | `always`（常驻开放） / `[0, 5]` | `WestRoad` `(200, 512)` -> `chen_hui_road` `(640, 780)` | `EastPalace` `(1080, 512)` -> `chen_hui_palace` `(640, 780)` | **无直接回大地图门户**；必须经东西两侧邻接场景通行 |

- **帝都西南门回城点陆地校准**：若直接取锚点正南 `(2300, 1428)`，其所在大陆网格 `(71, 44)` 中心 `(2288, 1424)` 落在水域格上，会被陆地可通行校验拒绝；因此 `CapitalSwGateRoute.WORLD_RETURN` 向东校准至 `(2320, 1428)`（对应陆地格 `(72, 44)`）。
- **织造西门与帝都西南门单向入城**：从门道东侧 `EastPalace` 进入 `factory_city` 或 `empire_capital` 后，主城内部不反向改写原有出城门户，保持主城既有出口回大地图。
- **黎恩关双向室内枢纽契约**：
  - `chen_hui_road`（晨辉路）与 `chen_hui_palace`（晨辉王城）的既有大陆门户保持不变；玩家从大地图 `loc_liene_gate` 进入黎恩关后，可向西进入 `chen_hui_road` 或向东进入 `chen_hui_palace`。
  - [scene_entry_policy.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/scene_entry_policy.gd) 第 71–73 行显式规定：当 `current == "res://scene/map/story_map_scene.tscn"` 且 `GameState.current_story_map_id == "liene_gate"` 时，若请求切往 `map_world.tscn`，直接返回 `false`。
- **占位标签确认隐藏机制（`confirm_registered_portal`）**：
  - 在 `factory_west_gate_route_environment.gd`、`capital_sw_gate_route_environment.gd` 与 `liene_gate_route_environment.gd` 中，`build()` 阶段不盲目删掉方向标签，而是仅当 `*_visit.gd` 的 `register_portal(portal_id, area)` 校验通过并成功接管该门户时，才调用 `environment.confirm_registered_portal(portal_id, area)` 将对应静态占位 Label 设为 `visible = false`。

### 3.4 沉舟滩（`wreck_shoal`）

- **路由与船只前提**：
  - 由 [wreck_shoal_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_route.gd)、[wreck_shoal_travel.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_travel.gd)、[wreck_shoal_loading.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_loading.gd) 与 [wreck_shoal_sites.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_sites.gd) 协同实现。
  - 大陆锚点 `loc_wreck_shoal` `(80, 1240)`（`click_move_portal = false`，禁止鼠标远距点击自动寻路直入），校准后海上泊位 `BERTH = Vector2(112, 1232)`，房内出生点 `SPAWN = Vector2(640, 780)`，房内登船返航点 `EXIT = Vector2(640, 880)`，推荐等级 `[13, 16]`。
  - 准入条件：`WorldTravelData.has_ship() == true` 且 `GameState.world_travel_mode == "ship"`，同时在 [wreck_shoal_travel.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_travel.gd) 的 `_passable_ship(world, point)` 中对玩家脚底半径 `12px` 圆周做 **64 点采样**，确认全部位于合法海面且不入陆地阻挡。
- **持久航行模式守恒与室内步行外观分离**：
  - 进入 `wreck_shoal` 前后，玩家持久状态中的 6 个航行字段（`world_travel_mode = "ship"`、`world_ship_position = BERTH` 等）全程保持 `"ship"`，不因进入室内而清零船只状态。
  - 室内场景就绪后，通过 `WorldTravelData.apply_visual(player, "foot")` 仅将室内角色精灵外观切换为步行姿态，确保滩涂甲板内表现为徒步探索而存档仍携带合法海船状态。
- **主动交互与两帧物理落位校验（`wreck_shoal_loading.gd`）**：
  - 不使用被动踩线 Area2D 门户，而是通过 [wreck_shoal_sites.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/wreck_shoal_sites.gd) 挂载三处主动交互点：大地图泊位 `WreckShoalLanding`、滩内残骸 `WreckDeckSurvey (640, 400)`、滩内返航点 `WreckShoalReturn (640, 880)`。
  - 发起切场时在 `GameState` 设置 `PENDING = "wreck_shoal_transfer_pending"` 事务元数据并挂载 `WreckShoalLoading` 监控节点；目标场景加载后连续观测 **2 个物理帧（`_stable_frames >= 2`）**，核对场景树、玩家脚底坐标、碰撞体无重叠及航行快照一致后才提交完成（`_complete()`），否则触发 `_recover()` / `_terminal_failure()` 完整回滚原场景与原船位。
- **地理图鉴边界**：`wreck_shoal` 当前未列入 [encyclopedia_region_data.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/ui/partyMenu/encyclopedia_region_data.gd) 的 `REGISTERED_PATHS`，不计入已批准地区图鉴分母。

### 3.5 再生塔三层探索链（`ember_spire` / `ember_spire_2` / `ember_spire_3`）

- **路由与层级拓扑**：由 [ember_spire_route.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/ember_spire_route.gd) 与 [ember_spire_visit.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/ember_spire_visit.gd) 定义，解锁门禁为 `ch05_fire_general`，三层共享区域推荐等级 `[16, 19]`（`ember_spire_group`）：

| 层级 `map_id` | 标题 | 默认出生点 `spawn` | 门户列表 (`id`: `pos` -> `target` @ `target_spawn`) | 室内调查点 |
| :--- | :--- | :--- | :--- | :--- |
| `ember_spire` | 再生塔 | `(640, 780)` | `WorldExit`: `(640, 880)` -> `world` @ `(2300, 888)`<br>`ToEmber2`: `(1080, 360)` -> `ember_spire_2` @ `(272, 520)` | `EmberHallSurvey` `(640, 624)`（一层中庭） |
| `ember_spire_2` | 再生塔二层 | `(272, 520)` | `BackEmber1`: `(200, 520)` -> `ember_spire` @ `(1008, 360)`<br>`ToEmber3`: `(1080, 280)` -> `ember_spire_3` @ `(640, 780)` | `EmberCorridorSurvey` `(640, 640)`（二层回廊） |
| `ember_spire_3` | 再生塔三层 | `(640, 780)` | `BackEmber2`: `(640, 880)` -> `ember_spire_2` @ `(1008, 280)` | `EmberRoofSurvey` `(640, 500)`（三层塔顶） |

- **闭门单向撤退机制**：
  - 在 `EmberSpireRoute.can_enter_room(host, map_id, point)`（第 73–86 行）中，若主线门禁 `is_open()` 为 `false`（例如调试或旧档位于塔内），禁止从一层上二层或从二层上三层，但当 `MAP_IDS.find(map_id) < MAP_IDS.find(String(room.id))` 时显式放行向下撤退（`ember_spire_3 -> ember_spire_2 -> ember_spire`），并允许从 `ember_spire` 经 `WorldExit` 返回大地图 `(2300, 888)`，杜绝玩家因门禁关闭被困在高层。

---

## 4. 访问凭据生命周期（`*_visit.gd`）与安全退场契约

为防止异步切场期间发生换档（`party_runtime` 替换）、周目变更（`cycle_index` 变化）、同帧连踩两个不同门户、或延迟回调取消新请求，门道与单室/多室的 `*_visit.gd`（以 [factory_west_gate_visit.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/factory_west_gate_visit.gd)、[capo_fisher_visit.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/capo_fisher_visit.gd)、[capital_sw_gate_visit.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/capital_sw_gate_visit.gd)、[liene_gate_visit.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/scene/world/liene_gate_visit.gd) 为代表）实现了四阶段严格凭据状态机：

```mermaid
sequenceDiagram
    participant Scene as StoryMapScene
    participant Visit as *Visit (*_visit.gd)
    participant Policy as SceneEntryPolicy
    participant Loader as SceneLoader

    Scene->>Visit: 1. capture(portal_id, area)
    Note over Visit: 核对 _ready_ok / is_same(_owner, GameState.party_runtime) / _Portals<br/>生成递增 _serial 与绑定 target+spawn 的 _ticket_key
    Scene->>Visit: 2. consume(ticket)
    Note over Visit: 写入 _consumed_serial = _serial, _consumed_key = _ticket_key<br/>记录切场前快照 before 与目标快照 after（含 world_return 标记）
    Scene->>Loader: 3. request_MapChange(target_scene)
    Loader->>Policy: can_enter_scene(host, target_scene)
    Policy->>Visit: 4. consumed_source(host, target, spawn) / can_use_world_return(host, point)
    Note over Visit: 精确比对 _consumed_serial == _serial 且 _consumed_key 匹配目标与落点
    alt 切场被拒或异步中断
        Scene->>Visit: owns_ticket(host, ticket) 核对通过后 cancel_transition / rollback
    end
```

### 4.1 关键防护不变量

1. **门户树生命周期绑定（`register_portal` & `_on_portal_tree_exiting`）**：
   - 每个 `Area2D` 门户注册时连接 `area.tree_exiting` 信号，并在 `Visit._exit_tree()` 中显式断开连接；门户一旦退树立即从 `_portals` 字典移除，杜绝悬垂引用伪造门户触发。
2. **目标与落点绑定键（`consumed_source(host, target, spawn)`）**：
   - `_ticket_key` 由 `"%s:%s:%s:%s"`（`portal_id`、`area.get_instance_id()`、`target`、`spawn`）拼接而成。
   - `SceneEntryPolicy` 在放行目标场景前调用 `Visit.consumed_source(host, target, spawn)`，必须同时满足 `_consumed_serial == _serial` 且 `_consumed_key` 的目标与落点与当前请求完全一致——**东侧入城票（如 `EastPalace -> factory_city`）绝不可能冒充回城票（`WorldReturn -> world`）或反向串用**。
3. **同主体的新旧序号隔离（`owns_ticket(host, ticket)`）**：
   - 当切场请求因故推迟或失败需要清理时，调用方先以 `Visit.owns_ticket(host, ticket)` 核对 `ticket.serial == visit._serial` 且 `ticket.key == visit._ticket_key`。
   - 若同一存档（相同 `_owner`）已发起更新序号的合法切场，旧请求的延迟回调因 `serial` 不匹配被直接忽略，绝不会回滚或取消新请求。
4. **低等级或闭门合法存档的安全退场（`can_use_world_return`）**：
   - 正常从大地图进入高级区域需通过 `SceneEntryPolicy` 的区域推荐等级与章节门禁检查；但若玩家读取了一个合法保存在房间内部（如 Lv.1 保存在 `factory_west_gate`、`capo_fisher` 或 `capital_sw_gate`）的存档，必须允许其通过 `WorldReturn` / `WorldExit` 返回大地图，而不是把玩家锁死在房间内。
   - `Visit.can_use_world_return(host, point)` 与 `SceneEntryPolicy.can_enter_scene()` 协同工作：无论在 `StoryMapScene` 改写 `GameState.current_story_map_id` **之前**（当前 `current_story_map_id == MAP_ID`）还是 **之后**（通过 `_transfer.world_return == true`、`_transfer.serial == _consumed_serial` 且 `_transfer.after == _snapshot()` 验证），只要目标为 `map_world.tscn` 且落点精确等于该房间的 `WORLD_RETURN`，即绕过外部门禁放行回城。

---

## 5. 存档恢复与快照校验（`game_state_save.gd`）

在 [game_state_save.gd](file:///Users/hooksvue/Desktop/godot-2d-turn-based/gdscripts/autoload/game_state_save.gd) 中，所有新增房间均接入两级校验：

1. **当前激活地图快照校验 (`_is_valid_story_map_snapshot`)**：
   - 核对 `current_story_map_id` 属于已注册 `map_id`，`story_map_player_position` 为有限数值且通过对应 `Route.safe_foot(pos)`（处于行走边界内且不与任何墙体、`boundary_blocks` 或家具碰撞框相交）。
   - 核对 `story_map_return_world_position`：
     - 普通单室/门道必须精确等于各自的 `WORLD_RETURN`（如 `wind_altar_in` 为 `(800, 180)`，`earth_altar_in` 为 `(400, 252)`，`capital_sw_gate` 为 `(2320, 1428)`）。
     - `liene_gate` 允许 `(0, 0)`（从邻接室内进入）或精确等于 `WORLD_POSITION (1840, 540)`（从大陆直接进入）。
     - `wreck_shoal` 除校验室内脚底位置外，还校验 6 项船只航行字段与 `BERTH (112, 1232)` 完全一致。
2. **历史访问记录表校验 (`validate_save_story_map_state`)**：
   - 遍历 `story_map_state` 字典中属于上述 `map_id` 的条目，调用各 `Route.valid_record(record)`，拒绝包含非布尔 `visited`/`completed`、非字典 `flags` 或非法坐标的损坏记录。

---

## 6. 暂缓边界（`archive_west` 与 `palace_north`）

根据 `docs/PENDING_FEATURES_INDEX_2026-10-30.md` 与 `docs/FEATURE_DEVELOPMENT_ASSIGNMENTS_2026-10-28_RESTART.md`，以下两处门道仅保留静态场景资产，**暂不接入运行时路由或图鉴白名单**：

1. **`archive_west`（古书馆西门）与 `loc_archive`（古代图书馆）**：
   - **现状**：静态场景 `res://scene/map/archive_west.tscn` 及其 14 个碰撞体（含左右书架）已完成静态搭景（参见 `docs/ARCHIVE_WEST_STATIC_SCENE_2026-10-23.md`）；大陆锚点 `loc_archive (1860, 820)` 仍位于 `world_map_data.gd` 的未實装挂起列表中。
   - **暂缓原因**：用户明确决定等待后续「古代图书馆（`loc_archive`）」主场景正式开工时，再将 `archive_west` 与主馆一并串联接入，当前严禁提前把 `loc_archive` 绑死到单间门道。
2. **`palace_north`（王宫北门）与 `loc_palace_north`**：
   - **现状**：静态场景 `res://scene/map/palace_north.tscn`（9 个碰撞体 / 10 个矩形框，参见 `docs/PALACE_GATE_STATIC_SCENES_2026-10-23.md`）已就绪。
   - **暂缓原因**：北向目标场景契约、解锁章节以及大陆北侧返场净空坐标尚未最终敲定，保持静态资产挂起状态。

---

## 7. 自动化回归测试与验证矩阵

上述 10 组场景的路由、门禁、调查音效、船只守恒、凭据防串用与坏档拦截均由 `test/unit/scene_world_Flow_test.gd` 覆盖，可通过以下命令独立执行验证：

```bash
godot --headless -s addons/gdUnit4/bin/GdUnitCmdTool.gd -a test/unit/scene_world_flow_test.gd -c --ignoreHeadlessMode
```
