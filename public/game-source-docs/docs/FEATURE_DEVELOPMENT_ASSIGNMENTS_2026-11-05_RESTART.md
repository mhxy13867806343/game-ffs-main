# 2026-11-05 游戏持续开发分工

用户本轮授权新建15个工作聊天：13开发+2测试；原“查看项目总体进度”只读，单独保留。不恢复其它旧开发聊天，防止旧owner并发。本轮覆盖历史日期截止和低额度停工规则：额度非零且平台可执行则持续，不因一轮完成结束；真实平台阻断、用户停止、必要产品决定、无法安全继续时保存续点。不得买额度或付费绕过。

启动基线HEAD ff7f6b51f，工作区干净。最新提交Phase867–872不能当全游戏完成。先读当前源码/规范/消费者；已有实现先测试，再补真实缺口，不重复新建同功能系统，不发明任意数值/产品功能。

## 并发与证据

- 下列路径为独占写域；其它源只读。D01是唯一中央共享源writer，按当前源审查最小patch后串行接入。每岗只写 docs/verification/restart-20261105-岗位/ 自有证据和OWNERSHIP.md；本分工由根维护，避免共享COORDINATION争写。
- 工作聊天禁止Git写操作、创建额外聊天/子代理/自动化。根统一审查提交，未获本轮明确push授权，不push/Gitee/部署。保全部同行dirty/index。
- 任何Godot/导入/运行验证必须使用同一OS排他锁 /tmp/codex-godot-engine-serial.lock（Python fcntl.flock，进程持有直至子进程结束），使用仓库外完整私工程、私SQLite和私profile。不能仅检查锁文件是否存在；不能锁超时后绕锁。纯静态读检查可并行。只清理本人资源，不碰真人档/共享缓存。
- 不恢复已删除tests/或addons/gut/，不将大量测试代码堆入仓库。遵循tools/README.md和当前可用验证机制。测试证据绑定最终受测源SHA，作者验/中央接线/独验/自然游玩/真人验收分列，不能用组件单测宣称全游戏绿色。
- 图片按用户要求image2.6。当前image_gen接口无可指定或确认model字段，未证实型号前不能声称image2.6、不能擅自换型号或调用付费替代。可先完成代码和资产规格；确需图片时记具体阻塞。
- 额度百分比未知时写未知，不猜0或剩余值；禁止仅因低于1%主动停工。正常执行持续处理本域真实待办，完成一个任务即继续下一真实缺口；无本域合法项或需中央释放时清晰记录，不busy-loop/空等凑活跃。

## 岗位合同

### D01 中央集成与游戏主流程

独占中央共享接线：GameState/保存核心、地图catalog/map_world/story_map_scene、battle核心、project.godot。先核ff7f6b51f与当前待办/消费者，处理有确切合同的未接入功能和跨模块阻塞；其它owner仅交你最小patch，逐项串行接入。不得编造产品规则。

聊天ID：01a1aa52-5aac-7792-84b0-b5c6e5e2f242。

### D02 对白演出与分层立绘

独占gdscripts/systems/dialogue_cutscene_script_runner_system.gd、story_dialogue_cutscene_director_system.gd及gdscripts/scene/world/dialogue_*、classic_dialogue_layout.gd；先检查Phase867–872真实消费者与已有回归，补齐有规范支持的对白/立绘演出缺口。不得改音频系统或中央。

聊天ID：01a1aa52-64f3-78b0-b746-4bb4f010f8a1。

### D03 怪物百科与收集导航

独占gdscripts/scene/ui/partyMenu/settings_encyclopedia.gd、monster_portrait_view.gd和其独立百科helper；核已有发现遮蔽、排序/搜索/详情返回功能，已实现先最小验证，再补有证据的缺口。settings_page/中央hook只交D01。

聊天ID：01a1aa52-7133-7b90-bec0-cf984b2c815e。

### D04 装备方案与属性比较

独占gdscripts/scene/ui/partyMenu/equipment_page.gd、对应const/var及gdscripts/systems/equipment_presets.gd；核方案覆盖确认、失败定位、实际穿脱/属性比较，既有先测再补缺；装备数据库/共享resolver改动交D01。

聊天ID：01a1aa52-806d-7ea3-9e8e-ac49d022ac60。

### D05 存读档界面与失败反馈

独占gdscripts/scene/ui/partyMenu/save_page.gd、对应save_page_var及gdscripts/scene/ui/loadSave/内实际现有脚本（先确认路径）；完善有合同的存读档UI失败反馈/槽位流程。GameState保存核心/迁移不写，交D01。与T02区别：你开发UI，T02独验持久化。

聊天ID：01a1aa52-8bbb-7cd2-8e68-51ea031915d1。

### D06 任务悬赏与追踪界面

独占gdscripts/scene/ui/partyMenu/task_page.gd及gdscripts/systems/side_quests_and_bounty_board_system.gd、side_quests_and_bounty_tracker_system.gd、sidequest_tracking_providers_extension_system.gd；按现有任务数据核追踪/领取条件与显示，先测已实现再补真实缺失，不新编奖励和剧情。

聊天ID：01a1aa52-96c6-7150-9447-e58ce1c84a1c。

### D07 冒险情报与已知内容关联

独占gdscripts/scene/ui/partyMenu/adventure_intel_*.gd及gdscripts/scene/world/adventure_intel_read_model.gd、gdscripts/systems/adventure_intel_handbook_expansion_system.gd；核正式已购与同档已发现双资格、阅读位置/返回和原稿待办，已有先测。共享百科broker接点提案给D01/D03，不并写。

聊天ID：01a1aa52-a720-7ba1-9153-c8c50b9da4d9。

### D08 职业技能菜单与成长展示

独占gdscripts/scene/ui/partyMenu/job_page.gd、ability_page相关现有脚本及对应const/var；从现有职业数据和规范补齐玩家可见成长/技能资格说明，已有先测。不得改战斗系统、职业数据库或GameState共享；仅提交接入提案。

聊天ID：01a1aa52-c1de-70a3-bc40-da145b865f51。

### D09 道具营地与重要物说明

独占gdscripts/scene/ui/partyMenu/item_page.gd、camp_page相关现有脚本及对应const/var；核恢复药、休息、重要物使用资格与真实效果说明，已有先测再补缺。保现有ID/效果，不改背包核心或数据库。

聊天ID：01a1aa52-ce0e-7693-8a19-c509f2a4cdab。

### D10 魔法菜单与施法反馈

独占gdscripts/scene/ui/partyMenu/magic_page.gd及对应const/var、其独立详情helper；核不可用原因、详情连续阅读、目标/MP说明，已有先测再补现有规范缺失。战斗施法核心和魔法数据由D01串行，不与D11并写。

聊天ID：01a1aa52-e104-7d63-9b3b-6275dcac05fa。

### D11 战斗扩展功能与规则落地

先只读选一个现有gdscripts/systems/battle_*功能：对照现行规范和真实BattleScene消费者，优先补有合同但未落地的一项职业/战斗能力。你只拥有选定的独立battle_*扩展文件；开工前在本岗OWNERSHIP.md写精确路径，禁止改任何battle核心/运行时/shared/数据。跨域patch交D01。已实现则测真实消费者，不堆空壳系统。

聊天ID：01a1aa52-f54d-7c60-a0ee-b4d78b04a432。

### D12 地图探索与场景可玩内容

先只读核既有地图合同/入口/调查/返回，选一个当前未闭合且规则完整的地图局部功能；只能写尚无其他owner的独立route/environment/sites局部文件，开工前本岗OWNERSHIP.md列精确路径。禁止中央接线/世界地图/catalog/主线数据/碰撞全图改动；接线交D01。已存在先测，不凭空建新地图。

聊天ID：01a1aa53-0906-75b1-b3d5-6f0aeea4c609。

### D13 动态音频与场景反馈

独占gdscripts/systems/dynamic_audio_fanfare_system.gd和battle_audio_adaptive_music_soundtrack_system.gd；检查已有音频反馈真实接线/播放/停止/换场生命周期，对照现有规范补真实缺口。不得写D02对白文件、全局音频单例或中央；hook交D01。素材先复用，图片仅确有需求且可确认image2.6时生成。

聊天ID：01a1aa53-172e-7213-a239-b83c8c383ec5。

### T01 游戏测试：交互与运行回归

只做独立游戏测试，不开发新功能、不写生产源。按当前代码与D01/各D最新release优先验证真实入口、菜单、战斗和地图交互/生命周期；记录受测SHA、原失败、退出诊断、截图/限制。已有代码先验当前实现；不得反复刷旧绿。缺陷交本岗报告供开发修。

聊天ID：01a1aa53-42c9-7721-8516-eaad8fb4c895。

### T02 游戏测试：持久化与跨进程

只做独立游戏测试，不开发新功能、不写生产源。负责原SavePage producer→独立新PID原LoadSave冷读、换档/NG+、事务/数据守恒；以当前源和具体release验证，不能拼造producer冒自然获得。保真实私DB/profile流程，记录SHA/原红/退出/清理，缺陷交报告。

聊天ID：01a1aa53-79e5-7482-a80a-bc868c4c8814。

## 实际回执

## 真人纠正后恢复当前轮持续协调

真人明确不能停止。根上一轮结束协调后15岗均完成回idle/notLoaded，多个在等跨域释放；不是额度实际阻断。现在根继续当前轮读回、续派、串行审查与解除依赖，不以一次报告/派发结束。

追加独占写域：D01 wreck_shoal_travel.gd（已验travel-reset两源候选正式应用）；D09 camp_access.gd（正式地图露营入口修复）；D02 exploration_dialogue.gd实际控制器；D13 AudioManager实际源和必要局部生命周期helper。实际路径由owner定向定位后先记录OWNERSHIP，其他owner禁止并写。其它岗位按本轮具体续派核新缺口/原合同，不新编产品规则。T01续独验D03/D04/D06/D08及后续Camp，T02消费最终travel release做跨进程增量。

D04/D09首次私profile键写错打开默认DB的事故保原；不得擅自回滚默认DB。后续runner启动前必须强断言正确custom_user_dir_name与期望私路径。历史12个Godot进程由根核身份处理，不能由工作岗杀他人进程。

创建与运行状态随后依据官方工具实测补充；分工不是功能完成证明。

2026-11-05 官方create_thread已逐个成功创建D01–D13、T01–T02，wait_threads首轮逐项核为active、latestTurn inProgress且无turn error。此为瞬时启动核验，不保证所有聊天永久同时active；引擎锁等待或真实依赖须如实分列。

原只读“查看项目总体进度”聊天01a16de4-b59a-70b0-81ca-64a7743dfe0a最初发送因archived失败，随后经set_thread_archived(false)成功恢复，再次派发成功，wait_threads核active。没有新增第16个工作岗位；只读进度独立于15岗。额度接口未提供权威余额，不报告猜测数字；本轮未创建开发恢复自动化。

D01已收到继续承担现有15岗中央依赖协调的指令，持续读取本岗STATUS/OWNERSHIP和最小patch，串行接入真实已批准合同，不等全体idle才处理。根未执行任何Git提交/push/部署。当前源码检查发现部分Phase工厂仅包装未被真实场景调用，各作者按真实消费者验证，不将系统文件数量或最新提交标题当游戏进度。


### 持续协调增量

根已确认12个历史headless测试均运行超过一天、cwd本仓库、父shell为孤儿，SIGTERM后全部退出，证据restart-20261105-root/historical-engine-*.json。D07已实际恢复阅读刷新验证并交final43，后继转系统设置页已有规范功能核验：追加settings_page.gd及局部独立helper写域，保D03基类与D13音频源不动。D04追加equipment_preset_panel.gd用于旧行跨档回调；D08追加job_skill_description_entry.gd用于弹层隐藏同步重选回调。D09 camp_access作者18已释放给T01，item8行仍冻结；D01旅行两源已正式应用，T02独验进行。各新增相不得挪用旧受测SHA或改写原失败。

本地收录 `de30268ba`：仅乐谱原生bool资格源与作者原红/44、T01独验47证据，实际8依赖SHA核准、暂存检查通过。原patch文件因diff上下文空格告警未入本提交，工作树原件保留。没有push/fetch/部署，同行dirty/index未收取；不是整组完成。当前根继续监听和后继收录。

### 后继功能与验收队列

D02原预言者镜头PROPHET_CAMERA_CONTRACT已经根审查准许实施：仅canonical ch00_meet_prophet/chen_hui_road、原两句/原npc/原RoadCamera/原平滑参数，取消撤权归还镜头，无新图片/剧情副作用。D01获准审接D11不降低超上限属性consumer两行及D02战斗caller guard真实复现；D05追加NG+页面局部UI写域，核心仍D01；D06做原悬赏领取→击破→奖励→SavePage真实producer链；D10做原敌招真实学习→胜利→SavePage producer交T02冷读；D12准备一个已正式地图的安全风土正文具体合同，不扩世界/碰撞/新地图；D13接T02具体退出诊断因果调查，不反复刷31。D04/D08/D11分别承担不重叠的独立只读源审查，报告真功能问题，不刷风格。T01继续各菜单/地图最终差分独验，T02已续D05最新确认三源跨PID增量。根保持当前轮继续。

本地收录怪物百科两源：搜索同帧换档与详情整卡撤权、统计布局，commit `d4439bde8`（仅本地，未push）；原作者38（RGB8转换warning保留）和T01独立23/exit0零诊断分相，root实看统计及撤权两图。首次T01 typed-array探针错误原相也收录，不冒首次干净；仅本两源及指定证据，不含后继compare工作。D12通岭中腹安全风土拟文已获准，唯一追加ridge_tunnel_route.gd的ridge_tunnel_2.description，不改其hint/路由/世界/居民/保存。

D07设置页final25冻结交T01，后继追加status_page.gd局部UI写域核已有SPP/状态消费者；D08 CROSS_REVIEW真实暂停loader→reset遗留禁用原根的5项2红已由D01再次复现，优先修并交T02新相，不挪原旅行成绩。批准D08现JobPage所看职业本人AP缺口只读说明，复用正式费用与合法AP，余额不足明确差额，坏值不承诺、不改升级/按钮资格/数值。

本地收录 `647207e37`：D04方案拒绝槽/物品定位与灰项比较原因两源；作者19与T01独立19均exit0，root实看两图；D04首次默认profile事故原log/result/源SHA及INCIDENT同收，不因后续私测抹去未知损失。没有收后继panel或元素加成WIP，没有push。D04后继转真实装备元素/队伍魔法加成，D11转真实反射模块；各自先登记独立域，核心仍D01。

### 真人已裁定的音频与歌曲规则

本根收到真人问答：低血量心跳按HP严格低于20%触发；生命之歌每次有效脉冲回复最大HP5%，不提高最大HP。此两项覆盖旧规范冲突。D13追加唯一battle_scene_bars.gd及必要独立battle_low_hp_*表现helper，复用现mp3、0.8秒、活跃/暂停/结束/场景与档案身份票；D01不得并写bars，所需其它核心hook仍由D01串行。全局BGM低通/衰减必须先核原API与归还合同，不能臆造缺失资源。D11同步生命歌规范并核实际5%消费者；取得/JLV/provider未齐不能凭私注入说自然已开放。其它歌幅度/号角素材/情报价格/不可踏湖仍不在本答复授权范围。

本地收录 `86ca9bafa`：原AbilityPage只读来源说明，复制正式条目后附职业/JLV、英灵/忍者传承与个人骑士精通来源，不授技能/改数据。作者16与T01独立22按各自输入分相，实际私库日志及目标SHA核过，root实看一张来源图；旧夹具装树错误原件同保。未收新JobPage AP说明或阅读helper，不push。

续派范围：D10唯一blue_magic_learning_session.gd做已学去重，核心/结果页临时反馈D01串行；D01追加EncyclopediaRecords处理真实首次到图登记换旗误撤开场。D12可按既有标准再补最多3处确证缺风土的正式route.description并逐项登记，不动几何/隐藏内容。D08原JobPage AP gap final731cb14交T01；D05续rename/details局部UI；D09续Camp记忆分配局部UI；D07续mainMenu恢复入口局部UI；D03续名产卷局部view/model；D06续S级领取失败/补领原事务代表；D04独立审arrival/心跳合同。T02蓝魔cold/衍生清关fixture/V2/NG页/D级真实producer按来源分队，不拼文件；T01各新final按队列窄独验。根持续处理回执与本地收录，无push。

本地收录 `9fcf3b5fb`：D05保存/读取确认三源，覆盖和删除绑定原party/cycle/current scene，坏快照/教材事务失败明确提示。作者最终72与T02真实producer7/独立新PID70分相均exit0零诊断，4关注源SHA复核；初轮81原红与清理90/原warning边界保原。未收后继NG+42或重命名WIP，不改保存核心、不push，index收录后空。

D13严格20心跳真实Bars/helper已作者46释放，当前四源冻结给T01独验；后续BGM低通与0.5s恢复先核实际BGM总线/私有effect所有权合同和API，未获根审前不写全局混音。D05重命名/详情UI后继52已交，原三源仍已本地9fcf3b5fb；D10取得反馈真实3红分解为D10session已学去重和D01核心/UI临时通知。所有后继源只按实际release独验，不把原测试成绩挪新SHA。

D13 BGM低HP私effects合同与本机API31已根审批准：追加battle_low_hp_bgm_mix及必要私lease helper，AudioManager登记/真实音乐接管前同步释放；Bars安装一行，唯一writer D13。用既有900/20000Hz/-10dB与0.5秒参数，仅操作私有LowPass/Amplify资源身份，不回写玩家bus音量/静音/原effects/地图票。新联合final必须绑定原pulse+混音后继源；T01未freeze旧相则等新final，已freeze则保旧输入图，不挪旧46。D04独立读接管/同流/外部effect释放差分。

本地收录 `535021df4`：D06 TaskPage V2同步普通追踪按钮文案并绑定原当前行WeakRef，重绘/切页后的旧pressed不得复活。作者原19/后继12及旧19回归分相，T01独立17/exit0零诊断，最终e3d22f源SHA核准。未收S级/真实悬赏producer后继，不push。

本地收录 `d1081b37a`：D04 equipment_preset_panel两处旧回调先验来源，旧行不得改拒绝详情、旧库存/剧情信号不得锁新人物焦点。最终fa289e源SHA核作者12/15与T01独立18，各相保原红；仅局部源码及证据，无push。

本地收录 `dfc1f7158`：CampAccess复用WorldMapData正式场景与既有别名，修复原错误路径导致世界露营入口不可用。最终5d4688源SHA匹配作者18/T01独立16，均私profile真实日志；只收入口helper及该相原红/结果，未并入Item/CampPage其它dirty。

继续派发：D02下一现有台本演出、D03实际已知条目导航缺项、D06任务目标/进度/领赏地点展示、D07原标题已有存档信息、D09原记忆分配信息、D05原记录元信息；先凭现行合同和真实consumer证明缺项再最小改，不发明产品规则。D12下一不超过3地理正文先提小合同；D11暂不开放生命歌取得，等待真人入口/JLV裁决，继续核规则明确的现有战斗缺项。T02转rename/details原产档/新PID改名，已完成NG34/blue20/衍生NG/旅行23/悬赏32不重复。D08 native-reader-release新entry4d2d0100交T01独立原生Enter复验，原GUI红关闭前仍pending。

本地收录 `cfaf70f1b`：JobPage只读所看职业下一费与本人AP缺口tooltip，731cb源匹配作者14/T01独立8；根实看图为骑士104、AP75、缺29，当前战士72不混价；AP/历史不写。`c4438f84a`：Settings924/Status002bd旧控件和SPP确认永久退役，作者25/26与T01独立16/21分相，旧红/夹具错误保留；均不push。

本地收录 `267e85732`：原晨辉预言者开场镜头借还、对白会话/锁撤权，以及EncyclopediaRecords同档登记保原_flags引用。三源ae414/359769/90bdb精确绑定，镜头作者13/50/图形13与T01独立9分相；中央登记作者15、D02真实新局首次producer25与真同值新flags撤权17分别保原结果/诊断，根实看镜头截图。首次到图不再伪装换档；真实apply/reset替换仍撤旧对白。不冒物理/完整自然主线/真人验收。

新增明确合同开发：D11圣骑士正式tech_paladin_sanctuary JLV14全队本场物防20%同技不叠，原真实支援8项3红。独占battle_paladin_system.gd leaf，JobSkillResolver/Core/Actor临时投影唯一D01；先对齐接口再patch，不改永久源/技能数据/取得/其它增益。已有blue-reflect当前精确source ZIP先封存给D10，后继Core测试新相不改绑旧结果。D13混音89后公开API登记重入静态边界由作者小负控确认，未称自然生产事故，后继单列。

本地收录 `62dd4ee50`：旅行V2先取消真实loader再清资格，修新局reset暂停窗口，源码110ada/10f2a匹配作者28/19与T02独立23；V1旧6/37不改绑。`12b72aaa7`：NG+预算绑定party/cycle/current页，rename/details旧宿主页退场拒写/夺焦，三源8e54/000f/01c5；作者42/52与T02 NG34、固定9fc父writer79/新PID13分相，未收后继SavePage fe830。

本地收录 `c1ad6b3b2`：青魔原生书库菜单资格/说明、actor正确路径与施法拒绝真实原因；四源a9cea/6c881/552661/6ac933按作者menu13/guards14/callback20、原Scene拒绝22，T02真实producer新PID20保原冻结图。未收Core/Actions学习反馈或反射后继。保初次夹具资源泄漏原日志，该raw Node path尾空格使cached diff --check有一条文档原日志whitespace提示，生产四源diff检查通过；不篡改原诊断。当前source不是全游戏/最新音频联合验收，无push。D10空书库原指向教材的10项2红私候选已准许最小生产文案后继，需新相绑定。

续派D04现有shop_equipment_preview/transaction独占，D07仅sleep_shop独占；D09先只读现炼金配方/真实入口小合同；D06追加既有奖励预览及其装备比较UI独占。三者不共享写shop主脚本/交易核心，中央接点仍D01。D12 ember三风土provider35/UI38已释放，下一最多3份先合同。D03名产六装备已知购入来源data941/helper262已释放，下一职业卷来源先合同。D08 JobPage名称后继58e1（49中37原显示ID）作者11/61/图形11分相，T01只窄名称增量，阅读新entry4d2d仍独立复验。

真人新裁决已收到：补宁静村音乐家教学，持续生命歌song_lifes_song要求吟游诗人JLV8，保留原tech_bard_life_song三次行动regen。D12优先提NingjingMusicianHouse独立东侧故居原素材复用/安全几何，新增村庄visual/interiors JSON及独立scene前先合同；Karnak三正文合同暂缓不丢弃。D02唯一新life_song_teaching_access/data helper及教学对白；D11同步两规范并给持续歌canonical目录patch；D01唯一居民目录/派发/谱native bool记录、jobs/必要战斗消费。现缺具体位置/身份只是工程对齐，不再把JLV/是否教学称待决；不新造收费/其它门槛或偷换现三次regen。新谱普通保存和NG行为沿既有教学策略由D05只读核，T02正式producer新PID另验。D13只读协同实际pulse音频，不为歌曲造新音乐。

本地收录 `f461e9ed5`：手册正文同档重绘/返回保原待排版落点，fbf842源匹配作者43与T01真实非零滚动15；早期零滚动夹具失败保留，不挪成绩。`794d486e2`：通岭中腹、北窟三层、再生塔三层现有地貌description；各route4504/e585/4342 exact，作者provider/UI按各相21/24、35/38、35/38；ridge T01封存UI10独立，North/Ember独验增量仍队列，非全联合验收。无地图几何/剧情/奖励变化、不push。

D04商店装备预览7c69三显示项作者16/图形6交T01；D07宿屋727b新增常驻效果说明作者20交T01；D13新AudioManager7ae208登记重入作者17窄相交T01，旧六源89仍旧版本。D09已获1+7复生配方精确扩展授权（UI picker唯一D09，数据/target/core/item_dialog接点唯一D01），自然alchemist解锁无producer明确列未闭合，不造新取得。

## 19:00 真人硬截止与远程交付（2026-11-05）

真人明确19:00关闭全部开发/测试及只读进度聊天，并提交相关代码到远程，覆盖此前额度未耗尽不停规则。18:55已向15工作聊天及独立进度聊天广播收尾；18:58停止生产写入/回收私PID，19:00根归档。root独占Git，远程origin已核Codeup非Gitee，目标codex/minimal-2d-scene-foundation，禁止force。真实运行结果按各release分相；新故居作者headless31、原生额外旧院长回路33中1失败仍留原，不能称自然全链验收。教学/新来源登记如未跑完，仅明确续点，不杜撰GREEN。原始带尾空格补丁/日志副本保留本地，运行源码/规范/清洁证据按审核路径提交；没有删除默认DB或用户改动。

炼金术士职业来源真人已批准：织造城旁原学者晶石同时授予alchemist，保留scholar与原位置。若硬截止前尚未完成安全落源/验证，此决定是明确下一续点，不以旧fixture宣称自然取得已开放。现复生调合作者27/图形8（纹理警告保留）与T01独立38、圣域独立14、错误存档提示独立37、商店预览18、宿屋16、魔法新中文14、怪物对照16/卷来源22各有实际原JSON，彼此不相加/不挪SHA。
