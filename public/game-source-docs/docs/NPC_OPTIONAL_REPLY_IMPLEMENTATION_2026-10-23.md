# 宁静村三位NPC可选回应实施计划

最新真人答复“按候选稿实施这三位NPC的可选回应”覆盖此前只设计答复。使用writing-plans整理有界步骤，root串行实现，代理只读审阅；不再重复索取同一实施许可。设计依据：NPC_OPTIONAL_INTERACTION_DESIGN_2026-10-23.md。

目标：三精确身份保原对白，正常结束后出现两回应和默认告辞，六反馈只选一次、无玩法效果。现有Godot/CanvasLayer/Dialogic，保所有生产数据、原接口及peer修改，无push。

1. 在仓库外新私工程/全新profile建立最小真实村庄显示检查。只私设已过开场条件避免自然剧情，原入口调用Guard交谈并自然读完，断言应出现三按钮回应窗。先记录有效失败（缺新功能，而非parse或素材失败）。根tests/GUT保持删除。
2. 新增npc_optional_reply_data.gd保存三身份/六回应；新增npc_optional_reply_session.gd管理真实来源、原文自然结束→输入释放→选择→反馈→退休。普通exploration_residents末尾仅三身份分流。匹配候选但已失效视为已处理，不能fallback打开旧对白。锁在同步finished中交接，旧窗不得释放新锁；输入在两次交接均等旧按压释放。反馈不再接可选菜单。
3. 私档真实节点验证六选项、默认告辞、四处取消、长按/双击、重访、owner/cycle/节点替换/退树及锁交接，核原lines/其他居民无菜单和业务状态守恒。必要原生六反馈/菜单截图单列，真实私DB开闭/PID/profile/来源SHA证据归档；独审修复后再一次最终核验。仅相关本地提交。

重点风险：默认OK误选、同一输入穿透反馈、原finished已清timeline导致错误判断、旧回调清新锁、切档失效后fallback打开旧对白。验证不冒自然主线/奖励/真人档或整客户端验收。

完成记录：上述三步已交付。有效RED16649；修复两独审回归后NATIVE_FINAL21361 19组119断言、ENTRY_LIFECYCLE_FINAL24588独立3组16断言均零诊断；详verification/npc-optional-reply-20261023。共用控制器补可选锁token为必要小接点，居民JSON不改，私完整工程/profile已删除。

## 连续第二批：牧羊人、查理、灯塔老人

真人已明确持续逐批设计并实施普通无服务NPC，覆盖下一批的旧待答限制；仍排除剧情/补领/教学/代码特殊入口。六句文案与三宿主差异已在设计文档独审，原正文/服务/位置/资产保持。

1. 新仓库外coast私宿主加载原story_map、CapeTavern、CapeLighthouseTop，在当前旧名单上验证三位原文结束后尚无选择窗，记录有效RED；不把解析/缺素材当RED。
2. 只扩DATA六条文案与显式location→source描述，把Session现有严格村庄准入替换成三种明确宿主policy。原村庄仍同原scene/script/map；story须get_map_id与完整_map_config，室内须house_id与完整_config，均由正式目录冻结而非传入来源。原NPC/canonical/owner/cycle/root与锁流程不变，不改房门/楼梯/原mapid/室内ready。
3. 验三新人物六回应，海角同mapid不同房间/灯塔底顶拒绝、配置/地图漂移退休；必要回归旧三位严格来源与锁争用。私实际DB/状态/文件、源hash与native截图分别归档，独审闭合后local commit，无push；再续已拟的普通候选。

第二批已完成：RED37604缺3菜单→GREEN_ENTRY39644→新13组70/NATIVE43607全过零diag；来源policy变更所需旧村庄回归42523独立17组110全过零diag。九PNG已看，状态/私DB/profile/PID闭合，证据verification/npc-optional-reply-coast-20261023。当前6人12回应；下一批三位已独审的阿梅、小皮、报信修道士仅需沿已核村庄/郊外policy加数据，不再扩宿主。

## 连续第三批实施步骤

沿两现成来源policy，仅DATA追加阿梅/小皮/报信修道士三行共六回应。先在当前6人名单上跑三原入口缺新菜单的RED，再加数据；核6精确反馈、原三句/取消默认告辞/3身份/源SHA、逐宿主GS与SQL/Story/文件守恒及私native截图。核心policy和锁代码不变，避免重复已闭17组生命周期；保旧6条字节内容与居民JSON不变，独审文字已闭。

第三批已完成：FAMILY_RED46397缺3菜单→GREEN48614→NATIVE_FINAL49582新9组72全过零diag。9PNG逐看、3肖像源root=actual、2049冻结源/4关注源等；DATA逆变换回旧6完整字节，core/policy未改。证据verification/npc-optional-reply-family-20261023，当前9人18回应。下一海角吊机领班/老水手四句已独立交叉审无阻断，领班原奖励仅独立货箱消费，绝不从新回应授予；需显式加cape_town story来源而非泛放其它地图。

## 连续第四批：码头领班、老水手

持续授权内新增两位四反馈；先私宿主记录原入口缺菜单RED，再仅DATA追加两记录及cape_town显式story来源。保领班原4句与老水手原3句；不调用独立船坞绞盘/货箱，不授予原文提及的药品。既有story来源守卫不变。核精确文案、默认告辞、身份/地图/房间拒绝、GS/SQL/Story/文件守恒，私原生显示后归档local提交并继续下批。

第四批已完成：CAPE_RED58189两缺菜单；GREEN58619与NATIVE_FINAL59031分别8组52全过零diag，六PNG逐看。保领班4句/老水手3句及全GS/8SQL/Story/10files，2049源manifest/四focus/两portrait/双seed核；详verification/npc-optional-reply-cape-20261023。仅DATA两行与精确cape_town来源，旧9/会话核心不变。当前11人22回应。下一伤兵/编纂官/阿肯初审稿已就绪，待独立交叉审与新来源私检查。

## 连续第五批步骤

先以现11人DATA验证三新入口缺菜单RED，后仅追加三人六回应+House1Sickroom/PalaceSideHall/maze_wood三个精确来源。原文各三句完整先播，六反馈/身份不匹配/错误宿主上下文/配置漂移退休有界检查，私持久化禁用条件下GS/8SQL/Story/10files守恒；原生9PNG，源manifest/portrait/DB/profile闭合后local归档继续。会话guard与控制器不改，不操作救治、谜题或主线。

第五批完成：CARE_RED61355缺3菜单；GREEN61820/NATIVE61895分别15组87全过零diag，9PNG已逐看。原三句/六反馈、身份/错来源拒绝/配置漂移退休、隔离条件全GS/8SQL/Story/10files守恒；2049源/4focus/3portrait/私DB/PID/profile/双seed闭。详verification/npc-optional-reply-care-20261023。当前14位28反馈，core不改；下一稳定ID普通候选继续资格审阅。

## 连续第六批步骤

先旧14人名单核三原入口缺菜单RED，再仅加谢礼/莫远/骑士长三记录六回应与chen_hui_palace精确story来源。核原三句、六反馈/身份与错地图拒绝/配置漂移退休、私禁持久化下GS8SQLStory10files守恒；原生9PNG、actual源与DB/profile核后本地提交并继续。core不改，不政策/教学/剧情/奖励。

第六批完成：PALACE_RED63261缺3菜单，GREEN64115/NATIVE65033分别15组87全过零diag，9PNG逐看。仅三记录+chen_hui_palace来源，旧14/核心不变；原三句与隔离GS8SQLStory10files守恒、身份/地图拒绝/配置漂移退休、2049源/4focus/3portrait/私DBprofile/双seed闭。证据verification/npc-optional-reply-palace-20261023。当前17位34反馈，下一信号兵/帝都公民/船匠稿正交叉审，仍不逐批问许可。

## 连续第七批步骤

旧17名单三缺菜单RED后，仅加信号兵/公民/船匠三记录六反馈及empire_airship/empire_capital/ff1_pravoka精确story来源。原文2/2/3句，核六反馈/身份/错地图拒绝/配置漂移退休与隔离状态守恒。普拉博卡ready前断言私档无九海贼胜果，ready后授船两flag不变，避免原自动授船消费者干扰；不调用比凯或自然战。原生9PNG与manifest/DBprofile闭合后本地提交继续，core不改。

第七批完成：EMPIRE_RED67546缺3菜单；GREEN68843/NATIVE70493分别15组84全过零diag，9PNG逐看。原2/2/3句、六反馈/身份/错图拒绝/配置漂移退休、隔离GS8SQLStory10files保。普拉博卡入树前无九海贼胜果、ready后两授船flag不变；未比凯/战斗/授船。2049源/4focus/三人两portraitPNG/私DBprofile/双seed闭，证据verification/npc-optional-reply-empire-port-20261023。当前20位40反馈，下一神殿两侍童四文案及明确cave来源设计交叉审闭，未实施。

## 连续第八批步骤

先正式私cave ready同步物理冻结的两缺菜单RED，再DATA两记录+单一cave来源；在旧core上核snapshot owner/cycle/Player/puzzle拒绝的有效RED，后加明确cave分支及未知kind拒绝。最小新guard不动旧分支与锁：正四反馈/原三句、五种失效来源/等待owner漂移退休、隔离GS8SQLStory10files守恒与native6PNG；另核旧story/interior/village准入必要回归。actual源/DBprofile闭后local提交继续。

第八批完成：ENTRY_RED71919两缺菜单；GUARD_RED72458旧core对两人owner/cycle/Player/overlay8预期失败，均零diag。明确cave分支后GREEN72629/NATIVE74555分别18组96零diag；旧三kind和story借cave拒绝的LEGACY73229独立4组16零diag。6PNG逐看；原3句/四反馈/五来源拒绝/等候owner失效退休与隔离GS8SQLStory10files保。私真实ready首physics前同步冻结，无intro/puzzle，不冒自然走图；2049源/4focus/原共用portrait/私DBprofile/双seed闭。详verification/npc-optional-reply-acolyte-20261023。当前22人44反馈。下一三位无全局ID普通NPC：显式location+node内部索引，保原JSON/全局ID/存档不变，候选失效禁止旧对白fallback的技术方案与六文案已交叉审闭，待RED→实施。

## 连续第九批步骤

旧22稳定ID名单跑三原入口缺菜单RED，后只DATA/Session内部加显式local索引与严格解析；旧稳定API和数据不改、来源表不扩。固定location+唯一canonical，候选失败不fallback，入口与_live同解析；全无ID字段/metadata要求、服务阶段物件排除。核6反馈/原2句、错/缺location、空metadata ID/未知或空字段ID/物件拒绝、菜单和反馈阶段location漂移退休，以及隔离GS8SQLStory10files。再核旧source/锁必要回归、native9PNG/实际源/DBprofile，local提交持续下一普通批。

第九批完成：ENTRY_RED77206缺3菜单；首79391功能30/105但3diag非绿。TOKEN_RED80273三孤锁失败+8diag→修精确自有退休与has_meta→TOKEN_GREEN80540独立5/16零diag。GREEN2 81925/NATIVE82950新32/115零diag，9PNG逐看；旧kind82120独立4/16、cave82391独立18/96零diag。原2句/六反馈、错/缺location/空未知ID/物件/重复canonical拒绝、两等待阶段漂移退休与隔离GS8SQLStory10files保；2049源/4focus/三人两portrait/私DBprofile/双seed闭，rootJSON字节保。证据verification/npc-optional-reply-local-identity-20261023。当前22稳定ID+3local=25人50回应。下一帝都三local候选独审闭，只加DATA三项；本轮未列入对照DisarmedGuard后续合法纳入后不得原样重跑。无自然任务/交易/剧情/奖励/真人档，无push。

## 连续第十批步骤

先旧名单三缺菜单RED，后仅local帝都表增卸甲卫兵/分粮人/传令员三记录六反馈。核原2句/六反馈、原六类身份拒绝与两等待阶段location漂移退休、隔离GS8SQLStory10files，native9PNG/源hash/DBprofile后local归档继续。旧guard/helpers/SOURCES全字节保，不重复已闭32/18/5；原未列入DisarmedGuard对照因本批合法支持已过时。

第十批完成：CAPITAL_RED90457缺3菜单；GREEN99643/NATIVE_FINAL2 PID2718分别30/105零diag，9PNG逐看；初native guard因peer有引擎拒绝，无PID/0case非QA，未杀peer。原2句/六反馈与身份/两等待location退休、隔离GS8SQLStory10files保；2050源/4focus/3portrait/私DBprofile/双seed闭。仅DATA三记录，原25完整字节保，core不改。证据verification/npc-optional-reply-capital-local-20261023。当前28人56回应，下一factory_city三普通候选资格/六文案/source交叉审闭，新增精确来源后仍只local数据，不造剧情/治疗/搬货/开门。
