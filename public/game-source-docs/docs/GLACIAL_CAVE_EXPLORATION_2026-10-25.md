# 冰棱窟三层可选探索

2026-10-25，功能 owner 01a17221-06d4-7992-afa5-525785749dfb。截至2026-10-26，中央2cb69766d已正式接入；原菜单保存/独立新PID冷读与返程消费者已完成，退出音频警告另列，未做真人视觉验收。

沿 `world_map_indoor_gazetteer.md` 原身份：冰棱窟口 `glacial_cave`、冰柱廊 `glacial_cave_2`、静冰湖 `glacial_cave_3`。世界门位固定 `(1320,220)`，退场 `(1320,308)` 沿原 +88 合同；层间门保原 `(1080,360)` / `(200,520)` / `(1080,280)` / `(640,880)`，反向出生退离门圈。仅窟口有世界旗，子层不重复插旗。

原 beat hooks 未列冰棱窟专项。根已明确裁定采用的可逆运行适配：同北溟北窟第4章建议、沿现高风塔映射使用 `ch02_restore_trust` 完成后开放；这是本次选择，不能称原稿已明确。根已通过原消息桥确认本方案；子聊天出向工具 Transport closed 不代表根桥不可达。不得自动新增节拍或推进已有剧情。

复用原三层静态 JSON、石质与蓝晶簇/水纹 PNG；新环境子类只去掉旧“未接”文字，并将非法出生点退至本层入口。每层一个 E/点击调查源，只描述眼前的蓝晶簇、石廊、两湖与石岸，可重复、不写调查旗。三层均 safe_zone，无明怪/暗雷、Boss、晶石事件、奖励或滑冰规则。

## 中央唯一 owner 36ba 安装清单

- `story_map_catalog.all_entries()` 追加 `preload("res://gdscripts/scene/world/glacial_cave_route.gd").entries()`。不要复制/重写模块数据；原 JSON 不改。
- `StoryMapData.is_world_location_unlocked` 对 `world_unlock == "glacial_cave"` 返回 route.is_unlocked()。普通世界地图消费该目录自动装唯一入口；不另造第二 portal。
- `StoryMapScene._build_environment` 在通用分支前对 route.supports_map(_map_id) 创建 `glacial_cave_environment.gd`，add_child 后 build，return。
- `_current_hint()` 对 route.supports_map(_map_id) 直接返回 route.navigation_hint(_map_id)，让原顶栏消费本层往返方向；不要另装Label或覆盖其它主线提示。
- 原 `_ready` 建玩家后调用 `glacial_cave_sites.gd.install(self)`；不创建推进点（原三层无对应 Story beat）。原 portal callback 与原 StoryMapData/SceneLoader 承担换图与 owner guard。
- 保存沿既有 `current_story_map_id`、`cave_player_position`、`world_player_position`、Story 与 menu_return_scene_path，不增加 schema/Story 字段。`_uses_saved_cave_position` 为三个正式 ID 返回 true，且原 `_valid_interrupt_snapshot` 在 SQL/状态恢复前调用 route.valid_snapshot(payload) 拒坏点；原 `_valid_save_record_fields` 调用 route.valid_record(record)，同时核原 scene_path/双数数组格式；scene 必须是原 story_map，world_travel_mode 为 foot。
- 正式保存例外只放行三 ID + 原 story_map + foot + route.safe_foot + 原 current_mode/转场锁；不开放其它城镇。原 SceneAutosave/保存 pending 必须继续遵守 SceneLoader 当前请求，不把中间目标当已到达。
- regions_v1 与 encyclopedia_region_data 的目录总量/条目由中央统一同步三 ID；只描述已经实现的景物和通道。

独立模块不抢写上述中央文件。未中央安装前，独立私 QA 的候选安装 overlay 必须标明，不能写成当前工作树正式链已通过。必要验证应覆盖新入口、双向三层、调查无副作用、真实保存/冷读后返回；不用旧静态矩阵/B/S战斗替代。私 profile、SQLite 实开查闭、owned PID、引擎串行锁与原红 phase 均留证。没有真人视觉验收。

## 独立模块候选安装实跑

[原件](verification/glacial-cave-route-20261025/README.md)：headless PID9352，35/35、exit0；原世界入口→窟口→廊→湖→同进程磁盘快照重开/新根恢复→廊→口→原大陆全链执行。原调查source.try_interact()与真实ExplorationDialogue三层各一次，持久队伍/钱包/库存/Story未变。门测试将私身体放原门户位置后发原body_entered，不是自然完整行走或视觉验收。

冻结正式HEAD 6f843b54d017efac3b3baba4441d6d1c920214ac + 本人3新模块WIP + manifest明确记录的4个中央候选文件补丁；这4个补丁仅存在已清理私工程，工作树中央仍由36ba安装。当前证明独立模块可消费原链，不证明当前正式中央已接入。保存只执行原capture→私CFG落盘/重开→原restore/new root，同进程；尚未正式save_from_menu、第二进程冷读或新坏档事务验收。

运行实际SQLite开/query/显式close，PID回收且OS不存在、profile/qa删、root种子SHA不变。零SCRIPT ERROR/ERROR；退出保留ObjectDB WARNING，四个泄漏实例为两AudioStreamPlaybackMP3与两AudioStreamMP3，BGM孤儿StringName1。未定位归因，不称音频已修。没有新增图片、敌人、奖励、主线推进或真实档。

新增保存附加合同已独立验证：[save-contract](verification/glacial-cave-route-20261025/save-contract/README.md)，PID13171 47/47、exit0零诊断。最新route提供valid_snapshot/valid_record，供中央恢复/正式槽位校验前直接调用；三层合法原格式及NodePath字段兼容、坏类型/湖墙门/NaN拒绝，且不改变其它旧地图校验责任。只纯适配测试，不等于首35现场音频警告已修，也未替代原正式保存和第二进程冷读。

## 2026-10-26 本层通路说明

根明确采用同探索功能增量：`navigation_hint(map_id)` 统一供原顶栏与原调查对白消费。窟口提示南口返大陆/东侧往冰柱廊；冰柱廊提示西侧返窟口/东北往静冰湖；静冰湖提示沿中央石径南返冰柱廊。三处既有景物调查在原事实文字后追加本层方向，不创建第二交互源、NPC、路标或新旗。`entries().exploration_hint` 与同层调查后缀同源，中央只需在原 `_current_hint` 对三个ID返回该函数；其它原门、出生、保存位置校验不变。正式中央未释放前只验证本增量消费，不重跑昨天候选35。

本次增量验证：逐项对照原门户坐标与实际目标；检查原create_top_hud/HintLabel及原ExplorationDialogue文本消费；git diff --check通过。仅文字与纯提示选择，未为文本映射新增镜像测试或重跑候选35；新正式顶栏/对白运行验证并入中央正式SHA的必要消费者，当前不称已在正式地图显示。

## 2026-10-26 安全探索显示

根批准新增纯投影 `hud_status(map_id)->String`：仅本区三 ID 返回“安全探索 · 无战斗”，其它为空。原 `exploration_area_level.gd` 对三图因没有等级配置而显示“地区等级：待配置/暂按100%奖励”，这不是本区已定义的安全探索状态。中央唯一writer在该控件refresh中，于通用地区解析前核原story_map场景、host实际map_id等于当前GS身份、host原exploration_safe_zone为true且route.hud_status非空，再把原等级Label文字改成该状态、tooltip使用同层navigation_hint并return。方向HintLabel继续单独调用navigation_hint，不额外新建显示节点；其它地图仍原逻辑。

本函数不读取或写入等级、倍率、收益表，不参与场景进入/遇敌/战斗判据，不扩大安全区。共享exploration_area_level仍本人只读；实际显示核验并入中央正式消费者，不为两行文字造旧矩阵或音频回归。

## 2026-10-26 正式保存与独立PID消费

[最终原件](verification/optional-regions-original-save-cold-20261026/README.md)：严格冻结中央2cb69766da3f714e23e88d007ec28e340eac883f/1391源，零生产overlay；同阶段不同PID的writer58062 **21/21 exit0零诊断**、reader58325 **24/24 exit0**。原map菜单→PartyMenu save→原SavePage新增槽真实JSON，第二OS进程原LoadSave真实行恢复静冰湖640,592/完整party-wallet-inventory-Story相同，再原南链湖→廊→口→大陆1320,308/真实世界入口再入640,800。原方向/调查文本与本图safe HUD、原文字高度均实核。

现正式三个ID绑定原7–10区间；明示私初始化前五Lv7/EXP0/next_exp原公式370、原ensure派生基础属性及合法伤势，不是默认Lv1自然通行或途中抬级，不改生产数值/SQL等级。先行20/24私输入漏同步next_exp20缓存，完整保为legacy-cache接口证据；审计后仅修私前置再验上述21/24，不覆盖/合算。写/读JSON逐字相同。

reader有4个MP3相关ObjectDB泄漏/BGM孤儿1，完整原件/IDs已交管理，不称零诊断或音频修复。业务headless/原按钮与Area信号，不是Metal或真人视觉。全部owned PID/私DB APIclose/profileqa清、seed与源SHA同/原锁留。当前根SavePage/LoadSave有同行后续差异，本证据只绑定2cb，不冒最新HEAD。旧候选35/47及原警告保持各自边界。
