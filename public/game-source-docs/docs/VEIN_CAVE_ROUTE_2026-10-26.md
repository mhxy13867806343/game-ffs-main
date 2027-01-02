# 石纹窟三层可选探索接入

## 当前状态：正式接入及存读返源已验证（2026-10-26）

已消费中央明确释放提交 `2cb69766da3f714e23e88d007ec28e340eac883f` 的正式原码，无中央或保存接点overlay。石纹窟原World入口、三层调查与双向门户、原SavePage三槽写盘完成64/64；各槽分别由独立新OS进程经原LoadSave冷读、调查并实走返源，分别23/23、25/25、27/27，返回大陆 `1952,1240`。有效业务轮均exit0、零ERROR/WARNING，实际私库open/query/API close及进程/profile清理有原件。

按最终原地区policy，在进入World前准备最低私等级8并核原数据库/runtime一致；明确准备对应已完成主线条件，潮窟另准备原has_ship，不代表自然主线、获取船或自然通关。本轮未修改生产运行源，未验证Metal截图或真人视觉。详见[三组正式存读与返源证据](verification/three-routes-formal-save-cold-20261026/README.md)。

下文保留早期候选阶段的授权和验证记录；其中“中央待接”“尚未扩正式保存/冷读”描述的是当时状态，已由本次明确授权的正式验证更新。旧异常原件及未知音频问题仍保留，不据本轮私收尾结果宣称生产修复。

依据2026-10-26根明确新增范围，复用 `VEIN_CAVE_STATIC_SCENES_2026-10-23.md` 已完成窟口/骨廊/牙厅。独立生产 `vein_cave_route.gd` 提供目录bundle/原环境工厂/开放条件，`vein_cave_sites.gd` 提供三处当前景物重复调查；正式中央仍36ba唯一writer，本人不改目录、原世界、通用场景或保存/地区文件。

## 本次选择及实际功能

- 原大陆 `loc_vein_cave (2040,1240)`，三层原名 `石纹窟口/骨廊/牙厅` 和 `ruins/tomb/keep`。仅首层世界旗。严格要求原 `ch03_false_king == STATUS_COMPLETED`，此为本次可选安全探索适配选择，不冒原稿已有硬门；不代完成假王或改变统一地区等级policy。
- 原静态门位/通用32px半径：窟口南640880返大陆、东北1080360下骨廊；骨廊西200520返口、东北1080280下牙厅；牙厅南640880返骨廊。相邻落点骨廊272520/1008280、窟口1008360、牙厅640780。牙厅前庭640400只读调查，不装“推进”门/空目标/新剧情。
- 只三处现陈设：窟口640640残墙石路；骨廊352480石棺外侧；牙厅640400六柱前庭。原E/点击/最近来源/84px/LOS和原对白；骨廊点击范围按原WestStoneCoffin/Artwork实际rect/transform得到，停靠与完整208×76石棺碰撞不改。
- 全层safe_zone；不增加怪物、战斗、奖励、采集/考古、陷阱、晶石、主线、图音或数值。旧静态环境/JSON/完整陈设身体保持逐字。只正式宿主接管时撤静态“未接”DirectionLabel，以真实门户标签替代。
- 调查来源绑定当前根/原Player/party_runtime引用/周目/活动分队；换档或离场永久退役，不借同值字典重新获得来源。

## 世界返场与原门避让

新入口保原20401240。默认南退88得到20401328，在原内湾水域范围；北退20401152与现有始终可见普拉博卡20401160门户只有8px（原玩家中心还有+16偏移）。所以本支路显式 `world_exit_position=(1952,1240)`，从西侧陆地退出，距自身门户88px，同时避开普拉博卡。静态判断不代替实际完整身体/地形查询，必要私消费者将核原Player实际shape无阻挡、原入口/返脚点不被sanitize移动、所有可见旧门圈净空、原InputMap身体进入与三层反向返场。旧门位置/半径和大陆碰撞不动。

## 交36ba中央的精确安装

1. `story_map_catalog.all_entries()` 只追加一次 `preload("res://gdscripts/scene/world/vein_cave_route.gd").entries()`。
2. `story_map_data.is_world_location_unlocked` 新 `world_unlock == "vein_route"` 限首层id+route.is_open；`enter_map` 目标三ID实际再核严格完成。`map_world._on_location_entered` 申请/写字段前对首层同核，不能借旧排队事件绕过门禁；原SceneLoader request owner/current guard保留。
3. `story_map_scene._build_environment` 三ID使用route.make_environment，命名 `VeinCaveEnvironment`、add_child/build原config后return；`_ready` HUD装好后route.install；`_current_hint` 对formal_vein_cave读本层exploration_hint，不显示别处主线/无居民交谈提示。
4. 地区目录按原5–6猎人/西径地图册选择现有对应区域，仅列三实际map_id与上述当前地景描述/计数；统一policy现有level/奖励不改。私验证没有地区安装时解析空range，不能冒中央最终等级实测或借升队伍凑门。
5. 首层保显式西返 `world_exit_position=19521240`；原通用location_exit_position已消费该字段，内层不独立往大陆/多插旗。原双向target_spawn由原enter_map/loader消费，不开独立loader事务。

本次新增范围未扩正式保存UI/新字段；现自动/中断系统及后续有限坐标适配如中央认为必要，另由其同源接点处理并明确验证，不先冒正式存档/冷读交付。潮窟已备三层正式保存/3独立PID冷读是另一已授权优先项，不被本石纹窟候选验证替代。

## 必要私验证边界

只验证本次新bundle互连/三调查/实际西侧来源返回及准确门禁，不重跑原3组静态16路径/瓦片/贴图/遮挡矩阵。外置 `/tmp/codex-vein-route-4741` 从明确稳定提交冻结运行源码，加本人两新模块及可逐项审查的QA中央接点；原SceneLoader/InputMap/Player/碰撞/门户保持，只大陆继承禁随机遇敌。此阶段是独立bundle候选接线，**不称正式中央已安装**。原串行锁、专属profile/SQLite实际开查闭/owned PID清理、根seed和冻结源SHA及原红保持；未运行前不声称通过。

实际独立bundle消费者PID50334 headless27/27 exit0、零ERROR/WARNING/SCRIPT ERROR/ObjectDB：原完整身体西侧进入→三层各E/Z调查→五门双向→大陆19521240，实际全可见门净空与南北候选反例已核；100G/空库存/完整队伍守恒，Story仅三百科到访旗。实SQLite open/query/close=true、owned/profile/QA清，1361源/seed同。此为显式QA中央接点的候选运行，正式中央仍待接；未冒正式保存/cold读、石棺鼠标或Metal。见[新探索原件](verification/vein-cave-route-20261026/README.md)。
