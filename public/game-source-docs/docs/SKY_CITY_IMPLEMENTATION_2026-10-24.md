# 天空城正式入口实施计划

目标：按已批准接驳方案实现非战斗校准、十五景安全往返、来源恢复与天空期间换队限制。
依据：SKY_CITY_FORMAL_ENTRY_PLAN_2026-10-23.md末尾整包；真人已选择“采用整包并开始实施”。不再重复索取同一范围许可。

## 共同合同

- 东曜岭世界点(2140,320)，真实拥有且当前驾驶airship；同档同周目一次严格bool气流校准，三次独立确认可取消，无消耗/奖励/战斗。
- 正式天空15景、既定14双向边，门半径24，原静态布局/资产保持。港入点(640,768)、北口(640,304)、城内回港(640,400)、返艇口(640,848)。
- 入城前最多5位各Lv32，少于5人沿原规则，空队拒绝。天空15景沿原终盘32–55区间。返航不检查等级。
- 原世界路径/相位/脚点、route、cycle、source_party持久化；owner/弱宿主/正在加载票据只内存。加载失败保现场，换根后到达失败保来源并恢复安全根，迟到回调不写后来档。
- 正式槽仍大陆；天空auto/interrupt全快照校验先于SQL/钱包；到达实际脚点确认后才消费原中断文件。旧普通档缺来源清空，NG+清来源与校准。
- 天空停留期间禁光暗换队，原队编队/装备可用。所有变更中文注释，保留其它聊天修改，不push，不恢复根tests/GUT。

## 写入分工与步骤

- [x] 1. 纯来源/存档合同。`sky_city_rules.gd`定义固定ID/route/flag及严格来源、快照校验；`game_state_var.gd/game_state.gd/game_state_save.gd/load_save.gd`接字段、清旧来源、校验。仓库外测试先证缺功能/坏来源，再核合法及坏版本/坐标/同队/周目/旧档；不运行DB的纯验证由root串行执行。
- [x] 2. 十五景注册。`sky_city_catalog.gd`、正式routes JSON、`story_map_catalog.gd`追加、`story_map_scene.gd`天空环境分派、`area_levels.json`登记。复用原两环境，只调整正式路标，不新资产；验证15唯一ID/28门/落点/安全区及静态真实身体路线。
- [x] 3. 真实接驳。root新增`sky_city_travel.gd`及小型校准界面，`map_world.gd`安装专用标记，天空门户/返艇与`StoryMapData`仅天空分支调用同一事务；`party_menu.gd`禁光暗切换。加载器本体属他聊，复用其公开接口不编辑。先最小纯/控件反例，再真实私world→港→内城→港→world及取消/失败/owner/cycle/同名玩家失效。
- [x] 4. 到达与保存闭环。root接`scene_autosave.gd`和天空中断到达确认；串行当前源私DB/新profile验证auto与interrupt保存/恢复、坏来源拒绝前后状态守恒、失效回调和普通旧档邻域；核actual DB/PID/profile与源种子不变。完整源码审阅、修正新增失败、按自有路径本地提交并更新此计划和主方案。

## 公共接口

`sky_city_rules.gd`: 常量MAP_IDS/WORLD_SCENES/SCENE/PORT/ANCHOR/ROUTE_ID/CALIBRATION_FLAG；`is_sky_map(map_id:String)->bool`、`valid_source(value:Variant,story:Dictionary,cycle:int)->bool`、`valid_snapshot(payload:Dictionary)->bool`。来源八字段version/world_scene/phase/world_foot(Vector2)/travel_mode/route_id/cycle/source_party；CFG保持Vector2，不在正式JSON储天空来源。

`sky_city_travel.gd`: 主代理统一定义、持有转场事务，地图与菜单不各自复制来源状态机。新GameState字段sky_city_source={}；内存meta sky_city_transfer_pending期间禁止捕获天空快照。城内门不改变来源。

## 验证与审阅关注

重用现有私QA快照但每轮同步/核当前源；引擎只由root串行启动，子代理不运行。纯测试不宣称DB/自然玩法，私全场景不宣称真人视觉。关注迟到旧回调、加载前/后失败、不同光暗队与united同相位、同路径新中断文件、旧普通档缺字段；必须有明确拒绝/回滚/不误删证据。测试源码只仓库外，证据与SHA可归档。


## 完成记录

四项已实施并经独立只读审查。最终八组513项检查通过：纯来源50、净空205、实际接驳31、故障18、旧token21、保存27、新进程恢复24、全城137。全城实际覆盖15根和28方向门户。详见[验证记录](verification/sky-city-formal-entry-20261024/README.md)，包含修复前反例、无效夹具与缺缓存诊断，不将其计入最终绿测。

原DB种子SHA保持，私DB正常开闭、引擎退出、私profile清理；未触真人存档。当前分支`codex/minimal-2d-scene-foundation`，本轮按明确路径作本地提交，未push；共享其它改动保留。后续功能/视觉验收不得重复索要已批准整包权限；可直接从真实反馈及新增回归续接。真人视觉验收和自然飞行完整流程仍未执行。


本地功能提交`7ea243143`后，继续补实际Metal渲染31/31及校准窗/港/广场PNG；这是开发者视口核对，不是真人视觉批准。见同份证据末节。其余聊天已可基于该依赖继续地区百科和泰昆入口，本聊天释放天空接点认领。未push。


最后补原完整菜单往返40/40零诊断：天空按钮禁换队、本队队列保留、正式保存门禁、返回同房同脚点/来源、实际到达后放行快照、回大陆按钮恢复。当前批准的首版安全参观入口范围闭合。原规范下一阶段云上海市四类商店没有确定货架/解锁条件，已提出真人方向问题；未添加商店、NPC、奖励或战斗，不以持续开发为由擅定新经济内容。待答复后从此继续，不重刷已闭验证。
