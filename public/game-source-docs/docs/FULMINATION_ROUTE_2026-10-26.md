# 雷鸣窟三层可选探索接入

## 当前状态：正式接入及存读返源已验证（2026-10-26）

已消费中央明确释放提交 `2cb69766da3f714e23e88d007ec28e340eac883f` 的正式原码，无中央或保存接点overlay。雷鸣窟原World入口、三层调查与双向门户、原SavePage三槽写盘完成64/64；各槽分别由独立新OS进程经原LoadSave冷读、调查并实走返源，分别23/23、25/25、27/27，返回大陆 `1700,308`。有效业务轮均exit0、零ERROR/WARNING，实际私库open/query/API close及进程/profile清理有原件。

按最终原地区policy，在进入World前准备最低私等级32并核原数据库/runtime一致；明确准备对应已完成主线条件，潮窟另准备原has_ship，不代表自然主线、获取船或自然通关。本轮未修改生产运行源，未验证Metal截图或真人视觉。详见[三组正式存读与返源证据](verification/three-routes-formal-save-cold-20261026/README.md)。

下文保留早期候选阶段的授权和验证记录；其中“中央待接”“尚未扩正式保存/冷读”描述的是当时状态，已由本次明确授权的正式验证更新。旧异常原件及未知音频问题仍保留，不据本轮私收尾结果宣称生产修复。

依据2026-10-26根明确新增范围，复用 `FULMINATION_STATIC_SCENES_2026-10-23.md` 的窟口/鸣室/雷核三层。新增独立 `fulmination_route.gd`（目录bundle、原环境工厂、开放条件）与 `fulmination_sites.gd`（三现景物只读调查）。不改潮窟/石纹已释放bundle；中央目录/原世界/原地图/保存/地区均由36ba串行。

## 范围与选择

- 原大陆 `loc_fulmination (1700,220)`；原名雷鸣窟口/鸣室/雷核，主题ruins/lab/crystal。原稿没有精确开放beat，本次根明确选实际 `ch10_twilight_reunion == STATUS_COMPLETED`（第23–25章重逢后）为后期可选参观适配；不是原稿已有硬门，不代过主线或增加等级数值。
- 首层南640880返北溟南岸、东北1080360下鸣室；鸣室西200520返口、东北1080280下雷核；雷核南640880返鸣室。原方向、32半径门位保留，反向安全落点依次272520/1008280、1008360、640780。雷核640500只有景物调查，不创建“推进”/空目标门。
- 三处现陈设：窟口640640石柱横廊；鸣室352480导管前方（原WestConduit实际Artwork命中范围）；雷核640500晶簇石台（原ThunderCoreCrystal实际Artwork范围）。E/点击沿原最近来源/84px/LOS，只有重复对白，不改图片/完整物件碰撞，不增加陈设或数据奖。
- 全层safe，无雷核激活、雷抗、科研电力、机关、明怪/战斗、奖励、剧情推进、新图音或数值。原静态JSON与构造/遮挡保持逐字，不复跑其三组静态矩阵。真实宿主接管后仅撤静态DirectionLabel“未接”文字，由原门户/调查文字接管。
- 来源绑定原根/原Player/party_runtime引用/周目/活动分队；换档/离场旧来源永久失效。本区不会自行恢复主线、船艇或访问资格。

## 世界入口及返场

入口1700220不移位。南退88候选1700308须核实际完整Player.shape、原地形/完整身体净空和全部实际门户圈，不能只凭center或假设默认值可走。独立bundle显式写 `world_exit_position=1700308`，若真实查询/实走不成立先保失败及具体障碍，再仅调整本区合法候选，不改原世界水山或旧门半径。另读全部已登记潜在world_position核48合并半径，避免只因旧地点当前隐藏就误报净空。

## 中央接点（本人只交清单）

1. `story_map_catalog.all_entries` 仅一次append_array(route.entries())。
2. `story_map_data.is_world_location_unlocked` 新world_unlock=fulmination_route，仅首层id且route.is_open；`enter_map` 三目标ID再次核严格完成。`map_world._on_location_entered` 对首层在请求捕获/改字段前同核，保原SceneLoader owner/current请求约束，不让旧排队事件越门禁。
3. `story_map_scene._build_environment` 三ID用route.make_environment，命名FulminationEnvironment、add_child/build原config后return；`_ready`原环境/Player/HUD完成后route.install；`_current_hint` 对formal_fulmination返回config.exploration_hint，避免大陆主线或不存在的NPC交谈提示。
4. 原地区按北溟南岸/古魔道废墟相应已有区域登记三个实际map_id、计数/当前地景描述；原统一地区policy的等级/奖励保持。候选未登记时空range不冒最终地区门槛通过，不为通行抬生产队伍/改旧数值。
5. 首层明确1700308返场（须必要私证据）；原location_exit_position已消费world_exit_position，不新开loader/传送服务。内层只相邻门，不各插世界旗。

本次新增不另扩正式SavePage/UI或save schema；若原自动/中断坐标需要中央同源适配，由中央按实际contract串行处理/验证。潮窟已备正式SavePage三槽+3新PID LoadSave冷读以及已释放石纹正式源消费者仍优先，不能被雷鸣窟候选运行替代。

## 必要验证

仅新入口/三层连接/三处当前景物调查/来源返回与门禁，执行在外置 `/tmp/codex-fulmination-route-4741`：明确稳定提交冻结运行源，加本人两新模块和逐项可审查的QA中央接点；原SceneLoader/InputMap/Player/完整环境与门户不换，唯大陆私继承禁随机遇敌计步。原serial锁、专属profile/SQLite实际开query/API闭、owned PID回收与源/seed核对。正式中央未安装前仅称独立bundle候选，不声称根正式已可玩、自然完成后期主线、正式冷读或Metal/真人视觉；未运行前不声称通过。

实际独立候选消费者PID68351 headless27/27 exit0、零ERROR/WARNING/SCRIPT ERROR/ObjectDB，1575原输入物理帧完整三层双向/三E-Z调查/返回1700308；实际全身体无阻/16当前门与41潜在原门户净空，南返许可真、自身104px/最近潜在古魔道废墟96.82975px。100G/空包/完整队伍守恒，Story仅三百科到访旗，原地区未接空range/五人仍Lv1，不冒后期原policy实测。真DB开query关、PID/profile/QA清、源seed同锁留；正式中央仍待接，非正式保存/冷读或鼠标/Metal验收。见[新链原件](verification/fulmination-route-20261026/README.md)。
