# 潮窟三层可选探索接入

## 当前状态：正式接入及存读返源已验证（2026-10-26）

已消费中央明确释放提交 `2cb69766da3f714e23e88d007ec28e340eac883f` 的正式原码，无中央或保存接点overlay。潮窟原World入口、三层调查与双向门户、原SavePage三槽写盘完成64/64；各槽分别由独立新OS进程经原LoadSave冷读、调查并实走返源，分别23/23、25/25、27/27，返回大陆 `300,1268`。有效业务轮均exit0、零ERROR/WARNING，实际私库open/query/API close及进程/profile清理有原件。

按最终原地区policy，在进入World前准备最低私等级13并核原数据库/runtime一致；明确准备对应已完成主线条件，潮窟另准备原has_ship，不代表自然主线、获取船或自然通关。本轮未修改生产运行源，未验证Metal截图或真人视觉。详见[三组正式存读与返源证据](verification/three-routes-formal-save-cold-20261026/README.md)。

下文保留早期候选阶段的授权和验证记录；其中“中央待接”“尚未扩正式保存/冷读”描述的是当时状态，已由本次明确授权的正式验证更新。旧异常原件及未知音频问题仍保留，不据本轮私收尾结果宣称生产修复。

依据 `FEATURE_DEVELOPMENT_ASSIGNMENTS_2026-10-25.md` 的当前授权，复用三层静态环境。现新增独立生产模块 `tide_cave_route.gd`（目录bundle/原环境工厂/开放条件）与 `tide_cave_sites.gd`（每层一处原E/点击调查），中央仍由36ba唯一writer串行安装。未正式安装之前，不将独立模块或私接线验证称为根项目已可玩。

## 行为与边界

- `ch04_sea_route` 原beat状态为 completed 后，首层在原大陆 `(300,1180)` 显示一个入口。不是给船钥匙的新主线，不从本区补船、物品或故事旗。
- 原通用32半径门户沿地名册原位：首层南 `(640,880)` 返回西岸，东北 `(1080,360)` 下海贼藏；海贼藏西 `(200,520)` 返口、东 `(1080,520)` 下潮闸厅；潮闸厅南 `(640,880)` 返藏。对应新落点首层回程 `(1008,360)`、第二层入 `(272,520)`/回 `(1008,520)`、第三层入 `(640,780)`，均距返门至少72px，不改变门户尺寸。
- 全层safe_zone，没有海贼居民、普通/明怪、Boss、奖励、晶石、船钥匙、潮闸机关。第三层 `(640,500)` 仅调查当前石柱/通路，未装原“可给船钥匙”建议剧情。
- 调查点：沙岸 `(640,520)`、普通货物前 `(400,720)`、潮闸厅 `(640,500)`。使用既有最近来源/84px/LOS与原对白，复用无碰撞调查标记，不增加艺术资源。当前宿主、原Player、party_runtime引用、周目、活动分队均绑定；同值恢复也永久退休旧回调。
- 原静态组件/JSON/碰撞完全保留。只在正式宿主中隐藏静态 `DirectionLabel`（其文字仍有“未接”），由原正式门户标签接管；独立静态预览不变。

## 交中央36ba的精确安装bundle

本人不写下列共用文件。全部位置沿当前已有原方法，不引入新save schema：

1. `story_map_catalog.gd::all_entries` 在返回前 `entries.append_array(preload("res://gdscripts/scene/world/tide_cave_route.gd").entries())` 一次。
2. `story_map_data.gd::is_world_location_unlocked` 增 `unlock == "tide_route"`：只限id tide_cave且route.is_open；原其它unlock分支保留。`enter_map` 目标为三ID时实际再核is_open，避免外部调用绕隐藏入口；`map_world.gd::_on_location_entered` 对tide_cave在已有请求捕获/写字段前同核is_open，旧排队回调不能在门禁变化后入场。内层原portal调用仍由原SceneLoader capture/current约束，不另开loading事务。
3. `story_map_scene.gd::_build_environment` 最早增加三ID分支：`_themed_environment = route.make_environment(_map_id)`，命名 `TideCaveEnvironment`，add_child/build原config后return。原 `_ready` 的 `_build_hud()` 后 `route.install(self)`；现其它图调用自动无操作。返回点、target_spawn、菜单记录由现有原通用链消费。
4. 保存：`game_state_save.gd::_uses_saved_cave_position` 仅story_map路径+三ID认定true（合法有限坐标原验）；`can_save_progress` 按本次保存恢复范围放行时只story_map+三ID+route.is_open，原currentmode/锁限制保留。现自动档/中断档已写实际map_id/cave_player_position，三层无需新增字段；`scene_autosave` 不新增flag/资源。冷读与实际恢复仍须验证原API，不以字典可写替代恢复。
5. 地区目录：三ID入现有第4章航路区域，真实地名/描述来自route.entries；计数与白名单由中央一次调整，三张图都无战斗level/奖励参数。按原地区入口政策，若附着原区域产生既有最小等级则原样保留并记录实际解析值，不抬队伍或改等级凑通行。
6. 首层默认世界返场点沿原location_exit_position得到 `(300,1268)`；须以当前原大陆地形和真实完整Player身体验证入口/返场，不另设未批准世界门。私QA将核原出生/行走，若真实不可达先报告具体障碍，不改原地形。

## 独立模块必要验证

外置 `/tmp/codex-tide-route-4741` 冻结正式 `6f843b54d017efac3b3baba4441d6d1c920214ac` 的1323运行源，加本次两独立模块；中央bundle只在QA副本接入，**不消费中央共享WIP，不冒正式集成**。唯大陆随机遇敌由私world继承禁计步，其余Player/原门/SceneLoader保持。原串行锁、专属profile/真实SQLite开查闭与自有PID清理。

首轮PID7511在业务前外置探针误用不存在的 `STATUS_UNAVAILABLE`，已精准TERM并wait回收，原日志/exit−15保留，profile实删；DB已实际open/query，但该异常轮没有探针显式API close，只由进程退出关闭。仅修探针为原 `STATUS_NOT_STARTED`，不改生产门禁。当前尚未据此声称新链通过。后续有效轮结论/清理见独立验证原件；旧三层静态矩阵不重测。

第二轮PID10328完成门禁与唯一入口检查，首次私world经loader换图时探针作为current_scene被释放，观察后续中断；精准TERM/wait/profile删、exit−15原件保留，零引擎诊断，该异常轮同样无显式API闭库。只把初始world按原私重建方式挂根/current_scene，后续层间仍原SceneLoader；不把夹具失败说成生产缺陷。第三轮待原串行锁。

有效私接线PID11211已完成28/28、exit0：原大陆入口→三层调查与双向返回→实际自动档落盘/读回/同层恢复→大陆原3001268，只有三到访百科旗变化；业务原SQLite显式close=true。退出有探针闭库后原world物理帧SQL错误及未知音频ObjectDB/BGM警告，原日志全部保留，不称零诊断/未改生产或重跑求绿。Metal/正式槽UI跨进程冷读未验，中央未正式安装。详见[新链原件](verification/tide-cave-route-consumer-20261025/README.md)。

## 2026-10-26 正式接入续做

已核干净645a95dd1，独立模块在HEAD但中央接点仍未安装。36ba已成功收到6接点并确认在其当前中央原子任务后串行接入；本人仍不写中央。新增formal_tide_cave=true目录标记，请中央在_current_hint最前与其它独立参观层同样返回config.exploration_hint，避免潮窟HUD显示不相关大陆主线/“与居民交谈”。

本模块补货物实际点击命中：海贼藏调查源仍400720/原84距离和LOS，只把原TideCaveEnvironment/WestCargo/Artwork的实际get_rect与global_transform换算成调查源的interaction_click_rect，不改原货物纹理/缩放/完整碰撞，也不凭空加箱子或奖励。无贴图尺寸硬编码。待正式源消费者核真实点击/寻路/调查，不以静态读取冒通过。昨日28只覆盖原E，不含此新增货物点击接线；昨日退出红和原证明不改。

货物新增点击消费者有效PID12186 headless9/9 exit0、零ERROR/WARNING/SCRIPT ERROR/ObjectDB，实DB开query关/owned与QA清理；原Viewport本地mouse→原ClickMove实际从640780走近→原调查→Z结束、全状态同。前两轮8/2是外置push_input默认窗口坐标再拉伸错误，精确输入追踪及原红保留，生产三轮同。仅一层private ready，未冒中央正式ready/冷读；见[货物点击原件](verification/tide-cargo-click-20261026/README.md)。
