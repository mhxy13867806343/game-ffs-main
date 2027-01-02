# 2026-10-26 新建15聊天持续开发

真人本次明确恢复并要求新建15个聊天：13开发、2测试；另保留原总体进度聊天，只查询。本文件覆盖历史17:50停止及旧15总量限制，仅对本次重新授权生效。旧开发聊天保持归档，不复活重叠writer。根负责协调与收录，所有新聊天从当前059c87c4b检查点检查实际源码后接续。

当前额度used49%、remaining51%，ordinaryUsageAllowed=true。继续真实可执行工作，不在1%停，不将未知额度当0；实际平台拒绝、真人停止、必要产品决定或安全阻塞仍优先。不购买、启用付费、使用重置或换付费来源。仅本地工作，不继承旧一次性发布授权；禁止push/Gitee/部署。

## 本批功能设计与边界

沿上次明确选定的机关挑战方向，增加独立瞬时练习：仅正式已完成题目可选，复用原题库及答案判定，不调用会写主线会话的start/submit/hint命令，不改原机关记录、冷却、奖励、库存、剧情或存档。练习可重试、逐条主动看提示、看本轮结果；关闭即清空。旧记录回顾入口仍只展示旧已揭示提示。新增练习须显式进入后才展示该练习题提示。无新图片/音频/战斗数值或地图。

采用独立catalog/session/UI组件复用原只读资格和PuzzleUtility，避免改旧正式谜题系统；中央唯一安装既有历史页入口。此为根依真人恢复授权作出的可逆实施决定，不冒称每项细节均为真人逐项指定。

| 编号 | 职责 | 唯一可写生产范围 | 首项验收 |
|---|---|---|---|
| D01 | 机关练习正式入口与集成 | puzzle_history_page.gd、新puzzle_practice_host.gd | 真实书册入口、返回/换档撤权、集成已释放组件 |
| D02 | 练习可用题目录 | 新gdscripts/puzzle/puzzle_practice_catalog.gd | 仅合法完成题、坏记录拒绝、展示不泄答案 |
| D03 | 独立练习状态机 | 新gdscripts/puzzle/puzzle_practice_session.gd | 判题/提示/重试全为内存、原正式状态守恒 |
| D04 | 练习主页面 | 新partyMenu/puzzle_practice_page.gd | 选题、作答、取消、依赖未到先完成布局及接口 |
| D05 | 本轮练习结果组件 | 新partyMenu/puzzle_practice_result.gd | 结果与本轮次数、重试/返回信号，不展示答案 |
| D06 | 练习提示组件 | 新partyMenu/puzzle_practice_hints.gd | 显式逐条提示、未点不泄露、键盘焦点 |
| D07 | 已知元素防御性质筛选 | monster_compare_weakness*.gd、monster_compare_view.gd及独立新helper | 已记录吸收/免疫/减伤过滤，保未知遮蔽/基准 |
| D08 | 备份选择全选/清空 | save_backup_export_ui.gd及独立新helper | 当前可见记录准确选择，源变化撤旧票，不覆盖 |
| D09 | 装备方案对照差异阅读 | equipment_preset_compare.gd及独立新helper | 全部/仅差异阅读，真实resolver，零穿戴/库存变化 |
| D10 | 悬赏地点筛选可见统计 | task_page.gd及独立新helper | 只已知有资格本标签地点计数，搜索交集，不泄未来 |
| D11 | 手册已购结果阅读定位 | adventure_intel_page.gd、adventure_intel_session.gd及独立新helper | 已购筛选结果计数/定位，空集可清筛选，撤权清旧 |
| D12 | 领赏空间无法核实原因 | bounty_reward_preview.gd及独立新helper | 沿现规则区分金币/所需物品/其它库存原因，不改交易 |
| D13 | 机关历史列表检索 | 新puzzle_history_filter.gd、新puzzle_history_filter_bar.gd | 仅已完成历史标题/难度过滤；原页安装交D01，不并写 |
| T01 | 练习功能与隔离测试 | 自有verification/私QA，仅报告生产缺陷给owner | 正式入口/判题/提示/重试/关闭、旧状态守恒 |
| T02 | 其它新功能及生命周期测试 | 自有verification/私QA，仅报告生产缺陷给owner | 选择/过滤/换档/退出真实增量，不复刷旧矩阵 |

路径未写目录的原文件先rg定位；partyMenu统一为gdscripts/scene/ui/partyMenu。D01不改手册page；D11不改history页。D13不改D02资格目录。D01只消费已明确释放的最终组件。其他共享catalog/map_world/GameState/save/schema默认只读，必须确有接入需要再由根指派唯一writer。

## 机关组件固定合同

- D02 static entries(records: Variant) -> Array[Dictionary]：按history.entries原资格返回id/title/level。static definition(records: Variant, id: String) -> Dictionary：资格重核后仅内部判题使用，返回既有完整定义副本；UI不得显示answer/aliases。UI展示由session.view提供。
- D03 RefCounted：start(records: Variant,id: String,level: int) -> bool；submit(value: Variant) -> Dictionary；reveal_hint() -> Dictionary；retry() -> bool；view() -> Dictionary；clear() -> void。依D02获取定义，复用PuzzleUtility.matches/encode_display。view白名单id/title/level/prompt/display/attempts/completed/revealed_hints/hints_remaining/feedback；submit返回同view附correct布尔。任何记录资格/来源owner变化由host撤权，session操作仍重核records资格，不存答案于view。只选原合法难度，不改规则。
- D04 Control：configure(records: Variant) -> void；signal closed；页面持D03并组合D05/D06。返回关闭由host处理，不触正式地图旅行。
- D05 Control：signal retry_requested；signal back_requested；render(view: Dictionary) -> void。
- D06 Control：signal hint_requested；render(view: Dictionary) -> void；组件只展示session已揭示文本，不自行拿完整定义。
- D13 static filter_entries(rows: Array[Dictionary], query: String, level: int = -1) -> Array[Dictionary]；bar signal filter_changed(query: String,level: int)，不缓存资格/答案。D01安装独立bar且每次重新获取history.entries再过滤。

若实际源码导致合同不适配，先给根精确差异，不单方改合同导致同行失配。依赖等待时完成本人独立组件及必要检查，不创建空壳冒称交付。

## 执行与验证

所有引擎运行共用/tmp/codex-godot-engine-serial.lock，沿既有私副本/私SQLite/profile模式，不对共享真实数据启动QA，不并发启动engine/import；检查并尊重已有实例。运行者负责owned PID/DB开查关/profile清理，原红/警告保留。测试聊天仅新增证据，不抢修功能owner源。开发owner可做自身必要窄验证，不因此改派为测试。中文GDScript注释遵既有约定。

每个owner仅写自有docs/verification/restart-20261026-Dxx或Txx及自有交接；不要并写本文件、旧COORDINATION、共享规格、Git index。根统一审阅并串行本地提交，owner不得commit/add/push/fetch。以明确源hash+实际检查结果释放模块；独立验证不冒正式集成。完成一项继续本人范围内已核实缺口，不用空等/旧绿测或任意功能凑进度；新跨域范围交根分配。

## 实际创建回执

15个新聊天均已由create_thread返回真实threadId，绑定本项目本地checkout。随后两批wait_threads(timeoutMs=0)已核实15/15 active，均有实际接单/源码调查消息；当前功能尚在实现，不声称已验证交付。

| 编号 | 聊天ID |
|---|---|
| D01 | 01a17821-7717-70e1-8304-4771317d6278 |
| D02 | 01a17821-8885-7803-9885-40afb6be59f1 |
| D03 | 01a17821-90b1-7a03-97fd-7183d98c55c4 |
| D04 | 01a17821-9889-7712-a988-8386fde668d5 |
| D05 | 01a17821-a292-75d3-ae3b-240dd0d88d77 |
| D06 | 01a17821-ad5b-74e3-8645-cf7649551de2 |
| D07 | 01a17821-b7ee-7110-a3ec-e51a23907781 |
| D08 | 01a17821-c187-72f1-8caa-7ff1be8681b3 |
| D09 | 01a17821-d0dc-7f71-8830-18d182405483 |
| D10 | 01a17821-dafb-7461-8595-99acb6d8cf09 |
| D11 | 01a17821-ef33-79d3-8a44-6025cb1287ff |
| D12 | 01a17821-fa15-7b12-be8a-4797f49cd132 |
| D13 | 01a17822-05bb-71e2-9b16-2e62ee9f3e5e |
| T01 | 01a17822-0fb7-7222-a411-d05a6943041a |
| T02 | 01a17822-1dda-79b0-a5ad-6feed41bf724 |

根聊天01a1781e-09c4-7fc1-8511-499f7bfb1921负责协调；原总体进度聊天01a16de4-b59a-70b0-81ca-64a7743dfe0a只查询，不计入新建15个。旧开发聊天保持归档。

## 首个功能闭环：机关练习与历史筛选

D01–D06/D13首项已释放。T01在私完整工程验证session增量86/86；正式书册→历史→练习、Enter/Escape、五类owner同帧撤权80/80，均exit0零诊断，独立SQLite全表前后相同。首次Metal发现选题压左框与禁用按钮贴顶，D04/D06仅修局部样式；最终九源对应layout-metal-delta18/18，三张Metal原图由T01及根实际查看，几何/关闭清空/SQLite守恒通过。原80项绑定样式前源码，未冒称样式后全量复跑。最终准确hash见T01/final-source-check.json，原失败/夹具/视觉FAIL原件保留。

本闭环只证明上述私工程及注入输入范围，不等于物理键盘/真人视觉验收、自然主线解题、真实存档或全游戏通过。未push/部署，其它D07–D12独立增量继续验证，不能将本项完成作为全批完成或停止理由。

### D04下一实际增量

首批本地2ab99ca00收录后，D01只读核实练习选题无检索、原题库38题；根正式续派D04仅page复用D13原filter/bar增加标题/难度/M/N及空集清除。bar在滚动区外，入题隐藏、返回保条件、关闭重开清空；完整资格_entries与可见投影分离，任何旧行按最新可见ID/难度及资格重核。其余八源、正式记录与规则不改。T01仅准备新delta，待D04最终hash释放再验证，不复刷首批矩阵。

该增量已由D04释放page f1039221…，作者Metal30/30（夹具首红保留）；T01从正式书册链独立Metal筛选delta38/38、exit0零诊断，当前九源等受测且只有page变化。独立SQLite全表前后相同，三张最终匹配/空态/入题隐藏图已由T01及根实际查看。证据T01/filter-formal-metal及filter-final-source-check.json；不是旧80/86/18重跑或真人输入验收。

## D07–D12首项独立验证

六项生产增量均已由owner释放，T02按最终源独立验证73/73：元素防御筛选11、备份批选13、方案差异12、任务地点计数12、手册定位12、奖励容量说明13。全部headless exit0、成功相位零诊断；真实私SQLite APIclose、外RO28表/integrity与owned进程/profile清理均记录。16份生产/只读依赖绑定见T02/final-source-hashes.json，六组明细和准确限制见verified-summary.json；两次私夹具红保留，未发现生产缺陷。

D08作者另有headless30与Metal双入口36（保SavePage既有RGB8警告），D11作者headless16与Metal布局3，不能与T02合并当同一全量验收。备份writer、存档/交易/真实主线未改；不冒原生保存、硬件、自然游戏或整个产品通过。当前实读额度used54%、剩46%，仍可正常执行，继续开发；未push远程。

## 下一轮：已解机关连续练习

根在真人持续新功能授权及已选机关练习方向内作出可逆续项裁定：从当前已解题选择一组，依当前已解目录稳定顺序逐题作答；答对后由玩家主动进入下一题，失败/次数耗尽可重试当前题，允许中途结束看已完成汇总。仅瞬时状态，无计时、排行、奖励、新题、持久字段或主线写入。复用已发布单题session判题规则。单题练习原入口保留，不修改其已闭业务。

新增源均加batch前缀，避免与冻结单题文件并写。D01唯一在history/host接连续练习入口，其余owner不得并写；D01待组件正式释放后安装。

| owner | 唯一生产范围 | 下一任务 |
|---|---|---|
| D01 | 原history页、新puzzle_practice_batch_host.gd | 连续练习正式入口/即时owner票据/关闭清状态 |
| D02 | 新gdscripts/puzzle/puzzle_practice_batch_selection.gd | 原顺序去重资格选择、源变化拒绝，不读取答案 |
| D03 | 新gdscripts/puzzle/puzzle_practice_batch_session.gd | 顺序session，主动next、retry、结束汇总与撤权 |
| D04 | 新partyMenu/puzzle_practice_batch_page.gd | 选择、逐题作答、退出汇总，组合固定组件 |
| D05 | 新partyMenu/puzzle_practice_batch_summary.gd | 本次完成题/次数/提示汇总，只消费白名单 |
| D06 | 新partyMenu/puzzle_practice_batch_progress.gd | 第几题/总数与下一题/结束动作，答对前禁next |
| D13 | 新partyMenu/puzzle_practice_batch_picker.gd | 原已解题多选与筛选；全选仅当前可见，当前选择数 |

### 连续练习合同

D02 static resolve(records: Variant, ids: Array[String]) -> Array[Dictionary]：非空且每个ID属于当前合法难度已解目录才成功；任一未知/坏难度整次返回[]，重复去重，按CATALOG.entries原顺序（当前为存档sessions迭代顺序，不额外按JSON或点击排序）返回id/title/level白名单。static available(records: Variant) -> Array[Dictionary]只列合法难度已解行。

D03 RefCounted：start(records: Variant, ids: Array[String])->bool；view()->Dictionary；submit(value: Variant)->Dictionary；reveal_hint()->Dictionary；retry()->bool；next()->bool；finish()->Dictionary；clear()->void。每次操作重核原完整组资格，记录数组/sessions被替换亦拒绝，host另核owner。view字段active/finished/index(1起)/total/completed_count/can_next/current(单题session白名单)/results(本轮已答对题的id/title/attempts/hints_used)，不得泄answer/aliases。已答对不自动下一；next仅当前完成且尚有下一；最后题答对后显式finish。retry只重当前、已完成前题保留；完成后不能复活。finish允许中止，返回最终白名单视图，未完成当前不计完成。clear清所有来源与状态。results在next/finish时最多记录当前一次。返回视图深复制。

D04 Control configure(records: Variant)与signal closed，_live每操作调用父host._live；选择开始后构造D03，逐题沿单题答案/提示组件可复用，不修改单题page；取消当前答题先显式“结束本组/继续”确认且默认继续，选择页取消closed，汇总返回选择清本组。离树同步clear。

D05 Control render(view:Dictionary)，signal restart_requested、back_requested；仅汇总白名单results与completed_count/total，不根据当前GameState补值；中止明确已完成K/N，零完成显示无已完成题；重试本组由page重新重核原选择才能start。

D06 Control render(view:Dictionary)，signal next_requested、finish_requested；can_next且当前完成才启next，最后题完成按钮用结束本组，未完成也可结束但父page确认，组件不改session、不处理取消键。

D13 Control configure(records:Variant)，selection()->Array[String]，signal start_requested(ids:Array[String])，signal cancel_requested；复用D02 available与D13原FILTER/BAR，列表以ID绑定；非空选择才允许开始，点击时当前资格/同源重核，选中顺序交D02规范化，来源/资格变化撤旧选择，filtered不覆盖完整资格基准。只持题目ID不缓存完整定义。D04组合picker与session，并作即时host门禁。

每个owner新证据放自有batch子目录并冻结hash；T01只新增组序/中止/重试/撤权/汇总/正式入口增量，旧矩阵封存。T02已完成首轮范围，可备连续练习选择器键盘/来源替换独立增量；避免T01同案重刷。D07–D12本轮先各自只读核一项实际未完成可见功能提案，给出证据/范围/验收，不凭空开始跨域改动，根裁定后再实施。

### 已采纳的其它模块下一功能

- D07：仅monster_compare_view及新monster_compare_rewards/model面板，已收录快照的exp/gold/ap与drops双栏阅读。原data/helper/目录/交易/战斗只读，缺项未记载，基础概率不冒实际收益；保基准/筛选/正式ID与来源撤权。证据reward-comparison。
- D08：仅save_backup_export_ui，明确原writer目标已存在安全拒绝且当前票据仍有效时，保原固定payload/选择供玩家主动换名重试或取消。不得自动循环/recapture/select_records，未知/timeout沿旧关闭；若现返回合同不能可靠识别EEXIST，先给根精确建议，不改writer。每FileDialog独立代次，旧回调/源变化拒绝；不重启native失败循环。证据collision-retry。
  经根实读现合同确认文案无法可靠区分，现明确赋D08唯一writer范围：save_backup_export.gd仅新增last_failure元数据及write_new入口other/成功空/两个发布前占用分支target_exists_before_publish赋值；其余发布失败或timeout保持other。bool/文案/票据/_publish/排他发布语义不改，UI不能凭exists或退出码猜分类。
- D11：仅adventure_intel_page，本次打开标准23/大字28阅读，详情导航栏合理留白；保条目/章节/筛选/列表落点，正文按可滚比例恢复且延后回调绑epoch/id/owner。返回列表再入同页保字号，离场丢弃；无session/settings/存档字段。证据reading-size。
- D12：仅bounty_reward_preview及新bounty_reward_equipment_compare，领取前按当前可控制队员、单件本单装备调用原build_offer做六项/回避分项假设对照。须核纯依赖无ensure或全局选人写入；S两件分开、道具不比较，原非法/双持限制照旧。只读，不授予/穿戴；来源/库存/穿戴/资格变化撤旧。证据equipment-offer。
- D09：仅equipment_preset_compare及新只读helper，复用真实resolver补两套元素承伤倍率/异常免疫对照，与全部/仅差异兼容；例如2127混乱免疫取舍。原model/panel/战斗只读，缺项明确不可核实、不混条件效果与最终战斗收益。证据defense-comparison。
- D10：仅task_page及新task_collection_progress，当前有效进行中SQ07显示原已公开五处SOURCE_FLAGS回收清单X/5，持有数与原ready_to_deliver分列。坏型不能冒完成，库存不替代来源；原quest/JSON/交易/奖励/保存只读，无坐标或未来提示。证据collection-progress。

以上是根依源码缺口自主裁定的可逆增量，尚未声明实现/验收；owner先实作必要窄验，再释放给T02独立delta，不复刷首轮73或旧矩阵。

## 第二轮实际收录检查点

连续练习八源已正式释放。T01分相验证组会话25、正式入口Metal19、正式动作补段20，全部exit0零诊断、独立SQLite前后守恒；T02选择器键盘/held旧信号20项独立通过。根实核八源hash、冻结单题三源未变，实际查看正式答题图及作者选择/确认/部分和完整汇总四图。各相位不合并冒全产品通过，保私已解fixture与注入输入限界。最终绑定T01/batch/final-source-check.json。

战利品双栏对照T02独立11、精确重名恢复T02独立12，均headless正常退出零诊断，与作者Metal分相记录。根已审源码/实际查看战利品两图与重名恢复图；失败分类只在发布前明确占用提供恢复，真实timeout/native窗口仍未验。手册字号已本地d1f9bce7d，作者Metal20及T02键盘12分列。

本次心跳实读used59%、剩41%、ordinaryUsageAllowed。D10曾遇Selected model is at capacity，根已原模型定向恢复并wait核active；属于容量错误而非整体额度归零。SQ07清单仍在窄验，未宣称交付。D09防御对照已释放排T02，D12假设装备独验进行中，其他WIP不混入已验证收录。无push/付费/额度重置。

## 后继：已接支线地图追踪

真人后续选择回复已明确确认“支线任务地图追踪（推荐）”，本轮优先方向现为直接确认，不再仅为根的默认推荐。

按持续新功能授权，根以已询问的推荐方向作可逆默认：复用原单目标追踪条，为原已接支线提供当前阶段方位/交回地点及真实来源标识，不加自动寻路/传送/新门禁/任务写入/奖励/自然战斗或新资产。继续复用原bounty_tracking_id字符串字段，不新增存档字段；旧D～S悬赏行为保持，选择不并存，不自动选下一任务。若后续真人选择其它方向，先在安全原子边界调整，不丢既有工作。

| owner | 唯一新范围 | 实际目标 |
|---|---|---|
| D01 | bounty_tracking_model.gd及新sidequest_tracking_registry.gd | 唯一中央路由，原悬赏逻辑原样保留，按正式ID转只读provider；无须改save/state时不得扩写 |
| D02 | 新sidequest_tracking_necklace.gd | SQ01项链当前狼/拾回/交还阶段 |
| D03 | 新sidequest_tracking_manuscript.gd | SQ02残卷原顺序首个尚缺来源，齐页交回 |
| D05 | 新sidequest_tracking_dragon_herb.gd | 既有飞龙草药任务当前原来源/交回阶段 |
| D06 | 新sidequest_tracking_old_knight.gd | 既有老骑士剑任务当前原来源/交回阶段 |
| D13 | 新sidequest_tracking_sea_bounty.gd | SQ05海怪原海域/原交回阶段 |
| D04 | bounty_tracking_hud.gd | 展示当前阶段action而非把所有交回称领赏；展开/停止/真实marker沿旧合同，不改provider/地图 |
| D10 | 本轮SQ07独验闭合后仅task_page.gd | 已接支线提供原select/cancel按钮、仅看当前追踪兼容，不改provider或旗 |

各provider先rg核原任务正式ID/quest/field和当前公开任务文案，禁止猜ID、坐标/新接取条件；若原现场没有可靠当前实体或存在需根裁定的阶段，给精确证据，不造常量空点标识。不得改原quest/field/TaskData/JSON。其它模块owner冻结本人待验源，不抢上述范围。

### 追踪provider固定合同

RefCounted；const ID为json/story/exploration_objectives.json现正式ID；static target(id:String)->Dictionary、static live_source(host:Node2D,id:String)->Node2D。target仅当前严格bool已接、未交且原前置有效；坏阶段/坏物品记录拒绝，不读未来或未接正文。shape沿原id/title/map_id/point(Vector2)/location/returning(bool)/detail，新增action仅描述本阶段（如寻找/回收/交回），由当前公开日志与原现场常量取值。缺物但来源旗已全取不能冒可交回，应明确缺物不确定，无法给合法行动目标时{}并给根证据。不增加第二套剧情阶段或库存规则；多来源选择原声明顺序首个尚缺，不猜最近路径。

live_source只返回当前正确host/map/scene/owner/cycle、正式原controller脚本、正式登记_sources或现等价身份、可见且当前阶段有效的真实Node2D；同名假节点/离树/撤权/对白锁/切场均null。坐标提示允许沿原公开目标常量，但marker绝不画空点，不修改目标颜色/碰撞/交互。provider仅读，不install/accept/pickup/deliver/claim/ensure/写数据。所有源替换与资格重核沿现source合同，不自创新来源注册。

D01 registry只收明确释放的provider，target/live_source先exact ID分派；原hint默认文案维持，只有明确action覆盖才采用。D04若只靠view.action就可显示，不复制provider条件。D10只有registry target合法才提供追踪按钮，原奖励按钮仍仅悬赏，Task过滤不泄未接支线。provider独立HASH/私验证先做，D01串行安装，T01负责新provider目标/真实来源及正式地图HUD增量，T02负责TaskPage选择/停止/换档/已有字段存读新ID最小增量，避免旧D～S矩阵重刷。

各自新证据放sidequest-tracking子目录，先接口与源码调查再实作；无确切可安全实现目标就回根，不发明支线或为了填并行数凑任务。

### 源码调查后的明确边界

SQ01胜利后的拾回由原控制器自动执行，无拾回实体；阿梅、SQ03龙幼体及SQ09守墓人均是原居民安装、缺独立owner/cycle来源登记。根接受这些阶段沿公开位置/任务文案给target方位但live_source=null，不为marker改原居民/地图，不接受同名+metadata假源。SQ01任务狼、SQ03草药、SQ09骷髅/灵位仅沿各原FIELD正式登记与即时票据返回真实来源；会写epoch的capture不供只读追踪调用。已取来源但实物缺失不冒可交回。

中央实核state/select/export/restore已通用按MODEL.target验证字符串，因此本轮不需改state/save。D04只将详情身份key纳入action/map/point/location/detail，阶段改变收起旧展开；MODEL.hint为动作/方位唯一formatter，有非空String action才覆盖，旧悬赏默认文字保留。

### 最新本地收录与续点

- 连续练习70d01a476；战利品双栏22bf8ad70（T02独验11）；精确重名恢复740937b92（T02独验12）；奖励单件假设d0804c7ac（T02独验11）；方案防御5ae9f449b（T02独验11）；SQ07清单455e52669（T02独验11及独立键盘补段5）。作者Metal和独立headless边界分开，根已实际看相应最终图；均本地提交，无push。
- D10容量失败已安全恢复并完成旧SQ07收录，task_page写锁现只交其新支线追踪接点。D01中央路由基础22项通过但registry尚待provider释放；不称支线已正式可用。T01/T02只备新增量，旧矩阵不复刷。
- 草药及老骑士provider释放前补核Dialogic真实时间线锁、正式host脚本/场景身份，同名假host不能只凭map_id及原field脚本成为来源。只改新provider，不补原field/capture或改真实任务。
- 追踪target扩域会使原奖励preview的IDS.find返回-1借S项，根已唯一赋D12 bounty_reward_preview_model.gd最小guard：先原悬赏IDS白名单拒绝index<0，再原target资格；数量/目录/事务不改。D10按钮仍仅悬赏，T02须验新合法支线target非空而preview为空。中央正式扩域交付前必须消费该guard，不能仅靠UI隐藏。
- T01与根实读神殿缺正式追踪HUD安装，现只赋D01 cave_scene.gd在_build_hud后最小install(self)，不动地图/战斗/门禁。MapWorld/CaveScene又均无get_map_id，故D04唯一HUD按正式脚本+scene路径识别map_world/origin_temple，已有get_map_id行为保持；加CaveHUD及神殿对白/解谜覆盖门禁。未知host仍fallback，不增加地图公共API。最终正式地图验证必须消费两owner最新hash，旧HUD722dc独立28相位不能冒兼容版本通过。


### 14:19 UTC心跳续审：只读屏障与最后存读增量

D01中央三源、五provider、最终HUD及奖励guard已释放；T01在原最终10源上独立Metal78/78、exit0零诊断，原SQLite及冻结输入守恒，根已实际查看神殿/草药/海域三张正式地图图像。该78属于SQ01旧a5db源，不能挪作后续修正版的全矩阵成绩。

根进一步实读发现SQ01 provider调用原_context_current，失效会_retire/_release_marker，违反追踪只读合同。仅D02新provider替换为等价只读身份检查；原field不改。D02新释放92f29ac924104c81fd86effa5b3e8d54bd475f336993c2e0193746f7211ab0dd，私原地图真狼及Player替换/owner/tree/cycle失效15/15、exit0零诊断，拒绝后retired/process/marker/节点关系/游戏快照不变。T01仅补该真实来源及失效只读delta；D01待该独验补最终binding，不重写旧78原件。SQ03 capture已实读为纯字典读取，不因方法名猜其写epoch，不改原quest。

D10再次Selected model is at capacity，根在原模型精确续作后已实核active；作者报告TaskPage Metal26项通过，待最终HANDOFF释放。T02纯domain5已证合法SQ01 target非空且奖励preview为空；TaskPage原按钮/保存及独立冷LoadSave仍待新最终hash后执行，不能用domain5替代正式存读。两测试聊天分工不变，无新聊天、无push/部署/付费/额度重置。


### 已授权优先方向内的下一批四条既有支线

源码与正式exploration_objectives表确有其余SQ04/SQ06/SQ07/SQ08。沿相同provider合同扩展现已接任务，不造新支线；先各自新源，中央registry仍冻结首批，待首批提交后再串行接入。不得提前改变T01/T02当前受测集合。

- D03唯一新sidequest_tracking_mist_flute.gd：SQ04迷雾笛音，根须救少年→向阿肯报平安；核原field/capture是否纯读，居民未注册不得marker。
- D05唯一新sidequest_tracking_ash_roster.gd：SQ06遗物箱/名册→向老斥候交还；真实库存与原解锁旗共同成立才能交回，原谜题不启动。
- D06唯一新sidequest_tracking_clockwork.gd：SQ07按原SOURCE_FLAGS/POINTS声明顺序首个尚缺来源→原ready_to_deliver交回小匠；五来源旗与五实物缺一不能冒完成，无合法当前来源时{}并说明。
- D13唯一新sidequest_tracking_oasis_spring.gd：SQ08源井疏通→向贫民孩童确认供水；来源和交回均只认原OasisSpringField._sources登记，原井/孩童/剧情不改。

证据各owner sidequest-tracking-next；原已释放首批provider不改。严格bool/坏数量/假host/源身份及撤权/对白/只读守恒继续沿合同；先必要作者窄验及源hash释放，测试聊天之后仅新增四条独立delta，不复刷首批。若原源码不能安全投影精确阶段，给根具体缺口裁定，不写猜测位置或强造marker。禁止改原field/quest/JSON/存档/注册表/其它owner，保持Git index无写入。


继续实读callee后追加真实只读屏障：SceneLoader.is_battle_entry_active会retire_if_owner_changed，修改过期transition的retired/name/visible/input；SQ01与SQ09经原_locked间接调用，SQ03/SQ05直接调用。唯一四provider owner仅替换为读取现存BattleEntryTransition.is_request_owner_current（该谓词实读纯）和其余原锁条件，不改SceneLoader/原field。另SQ05 field._current调用quest.session_epoch，会首次连接信号并_observe写静态票据；根纠正先前认为它纯读的判断，D13同一修正直接核既有_epoch/owner/cycle/field票据与原身份条件，不再调用_current/session_epoch。T01将四新源统一补实际转场stale/current同帧守恒及SQ05静态票据/信号守恒，旧78及SQ01新14原件保留，不重刷。四源新hash及此delta前，不按此前integration-readonly-final-source宣布最终整包收录。

D10最终TaskPage0c86a78e已README正式释放、绑定SQ01 92f29版本最终Metal26通过，根实际看sidequest-selected图。T02已通知按该冻结继续真实producer/coldconsumer；后续四provider修正仅live_source，不重刷不调用live_source的保存链，证据需精确写冻结边界。下一四条provider先各自开发，不进当前registry。实时额度used67%，ordinaryUsageAllowed=true，余额credits=0不是套餐额度耗尽；未触额度重置或付费。


### 首批五条的实际最终新增量

T01转场/海域仅读增量43/43，exit0零诊断；根已直接核result/observations与最新10源sha逐项相等，SQLite独立dump守恒、冻结源不变、owned PID70169回收/profile与私工程清退。该段只补4provider的转场及SQ05缓存/连接守恒，不将旧78/14换成新hash全包复刷。最终四源为SQ01 b410bc16、SQ03 a86675ef、SQ09 a06a80d9、SQ05 0d2b417e；SQ02及中央/HUD/guard不变。

T02原保存producer12/12与独立冷LoadSave consumer7/7均exit0，新ID真实私存档原字节sha25f111d14d4bd9770aa969310467b86183ee9a8cba3876b4dc78d31a3e6391a3。consumer退出有ObjectDB音频MP3/BGM警告，保原件，不算零诊断也不为此改生产音频。冻结版本为SQ01 92f29等15源，后续4provider修改target原文均未变；原世界自动HUD确有live_source调用链，但SQ01在非story_map早退，早于改动锁分支。正交来源修正由T01最终43独立覆盖，不声称冷存读已重刷于新4源。待各owner最终交接/清理全落盘后根串行本地收录，禁push。

下一四provider已各自作者释放，D01在首批收录前仅只读审查，不改registry。SQ04旧转场存在即锁会保守遮合法来源，根裁定与其它provider统一纯当前票据，D03仅补helper/静态新hash，不重刷86；新四正式地图增量之后一次验证。


首批五条生产与已释放地图/页面证据已本地提交fcd5f89a8；T02最终保存链证据随后单独收录，12/7断言与consumer退出音频警告分列，原私档sha及冻结tar/SHA256SUMS已根实核。现赋D01仅registry追加SQ04/SQ06/SQ07/SQ08，四provider正式释放hash见其next/ready-source-hashes.json；新registry最终smoke/RELEASED前T01只备新四正式现场增量，TaskPage/单字段不改，不重复冷存读。分支codex/minimal-2d-scene-foundation，无push或远端同步声明。


### 主线追踪后继只读准备（不阻断当前四支线）

根已询问可选优先级：九条支线完成后主线地图追踪/地图探索/装备战斗，未把预选当真人回复。当前仍完成SQ04/06/07/08正式接入。为避免等待空转，先D02只读查ch00–03、D03查ch04–07、D05查ch08–12的现有主线目标与地图/NPC/交互来源，证据各自main-tracking/README.md。无生产写锁、无新剧情/数值/资产/新保存字段，先证据与可安全投影范围，不凭公开文本猜坐标；开场无requires不自动追踪。根调查后再裁定最小后继具体文件，用户后续选择优先。D01仅当前四支线路由，T01仅四正式地图增量，T02保存链已收录060cdbd94不重复。实读额度used70%、ordinaryUsageAllowed=true，继续正常开发，不用credits余额0当套餐额度耗尽。


D01四新路由已最终释放，registry28bbafeb（仅四行追加），原五provider/路由方法保持；中央私smoke18/18、exit0零诊断，私SQLite开查关及owned73386/profile/工程清理。14源完整绑定D01/sidequest-tracking-next/integration-final-source.json，四新172a/a030/04ca/5b00，原27前置hash明列。根已核result及绑定当前源，已交T01冻结四原正式现场新增量；未宣称正式地图已验，未重刷首批或冷存读。


### 九条既有支线地图追踪收口

新增四条T01原地图Metal58/58、exit0零诊断；根已直接核result/observations/最终14源SHA，实际查看小匠、源井、孩童三图。SQ07首缺0→1真实换源，五旗五实物交回原登记小匠，缺一物拒；SQ08水源→原登记孩童；SQ04当前/过期转场纯读及阿肯交回方向/null均通过。SQLite独立dump守恒、冻结源不变、owned74891/profile/工程清理，原quest/field/HUD/state/JSON未改。源井在原镜头左缘部分裁切为已记录旧地图展示限制，不为追踪另改地图。正式已接SQ01–SQ09均有当前阶段追踪，仍沿旧单目标/旧保存字段；新四ID不冒各自冷存读实跑，已有泛化保存链SQ01实际12/7证据与退出音频警告见060cdbd94。当前四新增5源与本目录证据由根串行本地收录；无push/远端发布或真人自然玩法/视觉批准声明。


### 后继最小主线方向追踪：实现合同与计划

九条支线已本地e21e3fd0c；真人下一类偏好未回复，根按原持续新功能授权与推荐方向作可逆默认，后续真人选择优先。本合同沿brainstorming/writing-plans的调查和接口划分，复用本既有分工文档，不另建重复计划/强制审批流程（遵项目约束模板仅建议）。首版主线给当前公开目标的地图方位，全部live_source=null：原居民/通用门户缺owner/cycle来源登记，不改原NPC/地图为其造marker。不自动寻路、传送、推进、发物或战斗，不新增存档字段或剧情/数值。

| owner | 唯一生产范围 | 接口与职责 |
|---|---|---|
| D06 | 新world/main_story_tracking_context.gd | static current_view(id:String)->Dictionary，static resident_point(location_key:String,node_name:String,npc_id:String="")->Variant，static item_count_at_least(item_id:String,minimum:int)->bool |
| D02 | 新world/main_story_tracking_early.gd | ch00–03原正式ID常量IDS和static target(id:String)->Dictionary，调用CONTEXT.current_view，沿本调查已证原点位/门禁 |
| D03 | 新world/main_story_tracking_middle.gd | ch04–07原14 ID，同合同及沙月暗道先问路分支 |
| D05 | 新world/main_story_tracking_late.gd | ch08–12原17 ID，同合同及已有旗的真实顺序 |
| D01 | 待三个provider/context释放后新world/main_story_tracking_model.gd及bounty_tracking_model.gd最小fallback | 原悬赏与SQ先优先，未知再精确路由MAIN；原live_source未知/主线仍null。当前主线MODEL.target合法即沿TaskPage原按钮工作，奖励白名单guard维持 |

world路径均为gdscripts/scene/world/；证据各owner main-tracking/。D04/HUD、D10/TaskPage、state/save、JSON、原quest/field/StoryManager本批无写锁。禁止Git操作/新聊天/子代理/付费/原自然任务运行，沿原QA锁和私DB/profile。

1. 先D06冻结共同资格与接口：id exact=current；原beat存在、requires非空且逐项完成；原StoryManager._beat_status当前/全部requires值先拒bool/text/null/坏容器/非有限/非整数，再确认current=原IN_PROGRESS、requires=原COMPLETED。JSON整值float可接受，不能只用会int强转的getter。只读不apply/reset/ensure。通过资格后才读main_steps[id]，不能使用含未来结果的summary/get_quest_log整章。current_view返回id/title/location/detail/returning=false的新Dictionary；detail取当前公开main_steps，缺正文拒绝，不补未来。resident_point从原居民目录exact location/node/可选npc核唯一行、坐标数组2有限数，坏/重复返回null；不当来源登记。item_count_at_least只读原库存合法整数0..9999及原getter，坏记录拒绝，不造库存规则。
2. 三provider const IDS精确列表，先共同资格再读本ID目的地。补map_id/point(Vector2)/action/location于新view，shape完整沿原8字段；unknown/未接/前置坏/已完成/非current返回{}。不改共同helper，依赖未释放先实现/静态，运行必须准确最终hash，必要窄验只该段新增行为。不得调用advance/talk/claim/encounter等推状态方法，也不用会retire的SceneLoader query。
3. 已调查特例根裁定：ch00_homecoming不支持；ch01_harmonia_prison用原advance_position；crystal_shatter用原880,280推进点，非装饰glow；basic_jobs用原world loc_crystal的(1280,720)、坐标域map_world，无新晶石。withered_branch始终目标为maze_wood原树屋室外入口，不在室外放室内坐标；本批不装室内HUD，目标为入屋第一步。false_king只在原may_enter_tree纯条件及信物有效时投影，缺信物{}不自造补领。
4. ch07_massacre现原STAGE_FLAG严格bool：false时目标sand_moon_stage原侧室入口，action询问暗道，用前已公开“向伴舞问暗道”的当前必要第一步；true才指原slum Survivor；本批不假室内map_id或装室内HUD。ch08_ruined_kingdom指原old_kingdom旧酒馆外门；根实读正式old_kingdom_tavern子类已有advance_resident_story，D05原只看base的疑点已撤销，不派修或重测原业务。ch11_new_crystal必须原144>=8，缺物{}，不造八个裂口点。ch09_two_stories、ch10_mysidia/half_mask、ch11_eight_rifts/empty_armor仅按原严格bool旗和原前置顺序指公开目标，不新增手稿108/钥匙110库存门槛；八裂口是原战斗序列不造散点。
5. D01仅所有明确release后串行fallback，最小中央exact域/优先级/未知/资格纯读smoke；T01再做代表性原地图HUD方向、旧目标在beat变后撤权和已有阶段切点增量，不重刷九支线。T02仅真实TaskPage主线选择/停止、奖励域负例与一个新main ID原保存+独立冷LoadSave；不重刷SQ01或全主线矩阵。作者/独验/原始警告分列，全部释放后根审diff/hash/图并本地提交，不push。


主线共同context最终ffdd75a已RELEASED：基础83绑定50690，最终typed键增量9绑定ffdd，均exit0零诊断，分相不冒全矩阵。根已读源并核原callee/hash与cleanup，纯提取读取夹具无完整game/DB/Metal声明。D02早段13 exact ID最终c47715f绑定ffdd、作者私99/99 exit0零诊断/私SQLite开查关及owned清理；全部点与原当前公开文案、新view隔离及缺信物拒绝通过。根静态三段13+14+17=44 canonical/main_steps全匹配，唯一排开场homecoming。早段和context仅作为已释放独立组件收录，中央仍未接MAIN，不能称主线正式可选；D03/05作者窄验待释放、D01等齐后再串行接入。


主线context及早段独立组件已本地5866833c1（未中央接入）。D03中段最终8fa17f70、D05晚段de89ee93均绑定共同最终ffdd后正式释放，作者中段160/晚段116各自新增量exit0零诊断，私夹具/正式HUD/保存边界分列，原输入/私库守恒及owned清理已落盘。晚段每个分支location取当前目标原地图地点，避免原beat地点掩盖跨图；原寺庙/世界/室外入口坐标域沿合同。四组件现已齐，下一由D01只改目标fallback与新精确MAIN路由，T01/T02须等最终路由smoke/hash后才能实跑独验。全部主线null marker、现有44 exact ID（不含开场）并非44自然流程或各ID冷存读已验声明。


中央主线运行检查期间重建真实backlog：D07只读查已收录百科原规范未消费信息，D08查原存读/备份规范既有字段UI缺口，D09查原装备/方案规范既有可见缺项；证据各自backlog-next/README.md。不重复已交付筛选/对照/备份功能、不发明忙碌开关，无准确既有文档+代码缺口则明确无；不生产写/engine/Git。根审具体证据再决定范围，两测试仍只当前主线增量。新功能优先级真人后续回复仍优先。最新实读used73%、ordinaryUsageAllowed=true，无实际额度阻断，不触付费或重置。


D08 backlog-next已收口：原存读/备份明确字段已消费，无确切新增候选；旧3槽与新30条冲突不当待办，金钱/职业无详情承诺，不发明UI。D11另只读核具体既有火矶堡两层静态场景与当前Karnak海岸路由/GDD，先确认真实未接与可执行合同，不凭旧未勾复活已完成地图；仅backlog-next证据，无注册/入口重组/门禁/数值/剧情/保存或资产写锁。主线当前两QA源码冻结，任何新地图中央工作必须另裁且不混当前受测集合。


### 主线方向追踪实际收口

D01中央两源3ae38b11/101fd51a已最终释放，原D主体、SQ优先及旧hint/live_source保持，中央私19/19 exit0零诊断，SQLite开查关和owned82970/profile/工程清理。根逐方法/实际diff审查，19集成与32前置绑定保存；没有44/九SQ旧矩阵重刷。

T01原地图Metal52/52 exit0零诊断，34去重源运行前后SHA同，晶石map_world与massacre舞台入口→原贫民区幸存者方向/当前正文/阶段收起/仅current替换及完成撤权/未来拒绝通过，全部main来源/marker为null。根已实际view三图，不混原地图门户图标为追踪marker；独立SQLite dump守恒、owned87384/profile/私工程清退。只两个main ID三个原现场，不冒44自然流程或真人批准。

T02主线新域TaskPage/原字段真实保存producer11/11与独立原LoadSave冷consumer13/13，均exit0；35唯一最终源当前=冻结，原私档字节f2d0f4e72f5e71ed99c67da53b5a8d661515e73268732b4eb3ffa257008519e8。consumer退出仍有MP3/PlaybackMP3/BGM ObjectDB WARNING，完整原件保留，不算零诊断、不归因或泛修。冷恢复后current/status/requires变化清选择已逐项验，未手造slot/换存档schema。35源tar/SHA256SUMS及源/DB/seed守恒、owned87554/87668和私profile/工程清理根已核；首次/tmp别名清理guard仅停止封装，随后canonical guard正确清理，无engine重跑。当前两中央源及T01/T02证据串行本地收录，原已提交四组件5866833c1/bfd39aabf不改；无push/付费/额度重置。


### 连续后继：主线真实居民marker（方向已交付后的明确增量）

当前主线已根本地f7d6ee603完成方向/选择/保存；此前“全部null、不得为marker改安装器”是首版范围限制，现本段明确扩大为仅原安装器新增登记和主线source接线，不追认旧方向QA已经验新marker。继续原任务地图追踪目标，不发明新筛选/奖励或新业务。D07/D08/D09限定模块无确切可执行只读承诺缺口；D11已证火矶堡两层其实早由coast路由注册，不重复接图。HP/MP装备、3D预览/收集奖励分母、旧火矶倒计时涉及未决设计，不擅改。

目标：仅给由原ExplorationResidents.install实际创建且当前访问仍有效的主线NPC画原追踪marker，继续原方向。原世界晶石/AdvanceStoryPortal/室外房门未登记仍null；不改原NPC行为/地图/碰撞/JSON/数值/任务/保存，不制造同名+metadata授权。

| owner | 唯一生产范围 | 责任 |
|---|---|---|
| D13 | 新gdscripts/scene/world/resident_source_registry.gd | 原Node子controller模式，每正式宿主一份，仅临时owner/cycle/Player/scene及创建实例弱引用；提供static register_source(host:Node2D,location_key:String,entry:Dictionary,source:Node2D)->void和static lookup(host:Node2D,location_key:String,node_name:String,npc_id:String="")->Node2D |
| D02/D03/D05 | 各自已交付main_story_tracking_early/middle/late.gd | 只新增static live_source(host:Node2D,id:String)->Node2D，先原target(id)合法，再用当前目的地的原location/node/npc调用registry.lookup。early仅RESIDENTS原NPC，world/portal/树屋门null；middle问暗道侧室门null，真实slum等居民可授标；late只_resident目的地，旧酒馆门null。可在内部destination带node/npc供source用，target显式八字段输出必须逐值不变，不加第二套阶段规则 |
| D01 | exploration_residents.gd最小register_source一行，main_story_tracking_model.gd及bounty_tracking_model.gd最小source分派 | 依赖明确释放后才接。安装器只在原每个npc实际创建后登记，返回installed名称/metadata/服务/像素/物理完全保持；MAIN按精确provider调live_source，原D优先/SQ精确优先，旧D/SQ source正文不改 |

共同registry合同：只支持exact原story_map脚本+scene及原cave脚本+scene；未知宿主/house不登记。原host._player与原Player同一有效CharacterBody2D，注册只保存该实际对象的弱引用。必须是原ExplorationNPC脚本且source实际父host、原node_name索引同一对象。登记只在新增register调用写本人controller；lookup绝不create/connect/observe/retire/修改GameState/原NPC。禁止SceneLoader.is_battle_entry_active、会签票的session_epoch/可写_context_current；加载/进战锁用原纯is_request_owner_current和纯is_loading_exploration，另外WORLD/current_scene/map、Dialogic/meta、正式宿主对白/神殿机关覆盖/transition锁拒。scene脚本用路径/运行load防预加载环。

登记snapshot用原party_runtime对象身份、cycle、Player对象、host及地点key、source弱引用+原node/npc字符串。按已有field模式监听owner/cycle及scene/tree/source退出并使本controller/entry永久退役，A→B→A不能复活旧访问。初次_ready current_scene可能尚未赋新host，须_initialized后才把离场判退，不误退刚创建登记。_observe仅维护本人临时凭据，不能清/删/改原NPC；tree_exiting仅撤本人entry。lookup纯读且同名换源/退树再挂/Player替换/queued祖先/旧owner/cycle/重复活键等均拒；同一真实访问发生普通对白或暂时模式锁可读拒绝后恢复，不擅自把原NPC永久撤销。若原安装器重复同host同key有冲突，拒授标，不删除/改名任何原节点。Node controller无碰撞/输入/奖励或持久字段，禁止静态全局强引用泄漏。

实施顺序：D13先按固定接口最小作者验证与源hash释放，三provider先代码/静态（仅新source接线，原target函数体/实际八字段保持）；不各自重复registry引擎矩阵。D01完整依赖释放后安装hook与分派、必要窄smoke，原NPC业务/GD画面与GameState保持，释放完整hash。T01只新的原NPC真实登记正例+原marker、同名同脚本未登记替身/Player替换/旧owner/cycle/退树与对白锁纯读，覆盖early一个NPC+middle阶段门null→居民正例+late一个原居民即可，旧九SQ/44/方向矩阵不重刷。T02只静态核target/原UI/save完全同语义，不重复producer/cold；如发现实际target或保存接点改变才回根裁具体增量。所有源/原警告/私DB/锁/profile/cleanup照旧，明确早版52和11/13属于null marker，不冒新source通过，根最终串行本地收录，无push/付费/重置。


真人后续偏好回复现已明确选择“主线目标地图追踪（推荐）”，覆盖先前仅推荐默认的状态；当前主线真实居民marker增量继续按本合同执行，方向f7d6ee603/新source WIP边界不混。不存在真人停止/暂停指令，不暂停godot-15。


### 真人零点停止与归档指令（最新优先）

北京时间2026-10-27 00:00（UTC 2026-10-26 16:00）正式停止本项目所有聊天工作并归档：本批15个开发/测试聊天、总体进度聊天及根协调聊天。该指令覆盖此前额度非零持续开发，届时不得新开发、QA、续作或自动重启。到点立即安全停止本人私进程、保留未提交代码/原始证据并记录准确HANDOFF，根核实际状态后归档，最后暂停godot-15并归档根；不动其他项目聊天、不删除文件或工作树、不push。截止前只做能安全收尾的当前范围，不以完成新功能为停止前提。心跳已改为零点执行停止归档，后续必须PAUSED。

零点前续点：最新本地提交bdfeef0e5，分支codex/minimal-2d-scene-foundation，未push。主线方向追踪及实际私保存/冷读已在f7d6ee603收录；居民marker尚未中央接入，不能称已正式可用。D13 registry最终d06fd4a作者私替身49/49已释放（原install未跑）；D02/D03/D05仅新live_source静态释放；D01只读接线计划，T01准备原场景独验、T02准备静态语义核，均未对新marker实际独验。生产WIP为三个provider与新registry；根文档及各marker证据未提交，全部保留。明确后续重启才可让D01安装最小hook/source分派并窄验，随后两QA按现合同新增量，禁止把旧方向52和保存11/13冒为marker结果。所有聊天已收到同一零点截止与不续开指令。

零点执行结果：2026-10-27 00:00:11北京时间实读15个开发/测试聊天和总体进度聊天全部idle，OS无Godot可执行进程；随后16个聊天set_thread_archived均返回archived=true，godot-15已由官方工具更新PAUSED。根协调聊天最后归档。无新生产接线/引擎/提交/push；上述未提交工作与续点保留，只有真人明确重启才能恢复。


### 真人更新与提交指令（2026-10-27 00:00:30 最新生效）

真人明确指令：“代码帮我更新一下 代码帮我更新一下文档 更新一下 代码提交到远程”。

1. 生产代码更新：
   - `gdscripts/scene/world/resident_source_registry.gd`：新增临时来源登记器（单host唯一节点、弱引用管理、无全局强引用、lookup纯读、生命周期与模式门禁）。
   - `gdscripts/scene/world/main_story_tracking_early.gd`：新增 `live_source`，重核原target后仅对八位正式居民调用registry.lookup。
   - `gdscripts/scene/world/main_story_tracking_middle.gd`：新增 `live_source`，重核原target并维持暗道门null，仅正式目的地居民调用registry.lookup。
   - `gdscripts/scene/world/main_story_tracking_late.gd`：新增 `live_source`，重核原target且旧酒馆门null，仅正式居民目的地调用registry.lookup。
   - `gdscripts/scene/world/exploration_residents.gd`：在NPC完成节点挂载与外观配置后新增一行 `REGISTRY.register_source(host, location_key, entry, npc)`。
   - `gdscripts/scene/world/main_story_tracking_model.gd`：实现 `live_source` 精确按provider IDS分派。
   - `gdscripts/scene/world/bounty_tracking_model.gd`：总路由 `live_source` 在非悬赏/非支线ID时转交 `MAIN.live_source`。

2. 审查与交接证据归档：
   - 归档 D01、D02、D03、D05、D13、T01、T02 各组件的 marker 阶段交接说明、静态校验报告及基线。

3. 提交与推送：
   - 本地完整收录代码与文档更新，并推送到远程 codeup 分支 `codex/minimal-2d-scene-foundation`。
