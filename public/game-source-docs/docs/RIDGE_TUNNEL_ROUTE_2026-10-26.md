# 通岭洞两层探索与穿山通行

状态：独立生产bundle及必要候选新链已完成，中央2cb69766d已正式注册/保存接入；原菜单/独立PID冷读与东侧固定返场消费者已完成，退出资源ERROR另列。owner 01a17221-06d4-7992-afa5-525785749dfb。

原册 `ridge_tunnel` 通岭洞西口 / `ridge_tunnel_2` 通岭中腹；世界西口 `(280,660)`。西口南 `(640,880)` 返大陆、东 `(1080,520)` 进中腹；中腹西 `(200,520)` 返西口、东 `(1080,520)` 出龙栖岭附近 `(560,920)`。原门位不变。龙栖岭原门户恰在560,920，东侧实际入口/返场冻结为原南88脚点 `(560,1008)`，已实测完整身体与原门户净空。仅西口保原世界旗，东侧用主动近身交互，不占用原龙栖岭入口、不自动回弹。

管理明确裁定：两侧任何新进入都要求 `ch02_restore_trust == STATUS_COMPLETED`，对应原章节3–4的龙骑士段，现 `ch02_dragoon`；不是 `ch03_ranger`。这是避免提前穿山的运行适配，不新增节拍/旗。地图内部每条边只接受当前真实host/原Player/近门位置及本次存档来源，继续调用原scene_entry_policy，不由调用者传任意world落点。

只复用两个原静态组件/岩地及空巢图；每层一处可重复景物调查。无新怪、战斗、奖、晶石、图、主线旗或区域等级/倍率。存档仍原scene/current_story_map_id/坐标/Story字段，不新增schema；中央目录、地图host、GS/save、regions由36ba串行写。

## 实施计划

1. 读取原静态/父环境/世界真实门户与旅行碰撞合同；在原世界私profile核西入/返及东候选完整Circle16+offset16净空，碰撞与现门户都保留。
2. 独立route定义两张正式地图、固定双向边、门禁与真实来源检查；sites安装两景物与东侧主动来源；环境子类只去旧“未接”文字并保合法保存脚点，坏点退本层安全出生。
3. 给中央明确bundle安装、两侧进入门禁、原HUD与保存前置验证合同。所有新进入仍原policy；不会把未知area配置补成新等级值。
4. 必要新链私QA：实际双向出入/调查/来源与政策拒绝、完整身体/门户避让；中央未接前明示独立消费者边界，不用旧静态矩阵冒正式集成。冰棱正式SHA一旦释放优先其正式保存/第二PID冷读。
5. 记录原红/警告，真SQLite开/query/显式close、owned PID/profile清理；只提交本人范围，不push/fetch、不收他人dirty/index。中央正式安装后的保存/冷读另据准确SHA验收。

## 原世界返场净空核定

唯一私headless PID19070，正式6ce06bb536959067f2f5dfc5e2a75785e582b8c1，无生产overlay，8/8 exit0。明示私前置将原chapter0–2及其现有beats标完成，不自然跑剧情/战斗。原loc_longqi_ridge已实际安装；原完整Circle16/offset16，物理shape同时查bodies/areas并排除本人RID：560,920命中原门户；560,1008、280,660、280,748无hit且64圆周原地形均可步行。原sanitize在选定点也保持原点。

额外候选640,1008/648,1008的“原sanitize回弹728,956”发生在Player已建立后，原sanitize内部不排除该Player，不能据此声称那两点真实地形受阻或原出生算法坏了；真正入场的原sanitize发生于创建Player之前。本次明确选560,1008，不以追加绿测洗掉探索采样。退出保留两音频ObjectDB实例/孤儿BGM，零ERROR/SCRIPT ERROR；不定位归因或泛改音频。首setup仅系统Python3.9不支持tar filter、无engine/profile，改用经签名核对的pyenv Python3.11.9；所有原件保留。

## 中央接入合同（独立模块稳定，消费本人正式提交）

- catalog追加route.entries()；world_unlock == ridge_tunnel 时调用route.is_open()，仅原西口一面世界旗。
- 原MapWorld入口在覆盖GS前，对route目标调用route.can_enter(host,map_id,spawn_in_target)；其它旧入口原样。两侧门禁相同，不因东侧主动源绕开beat或原policy。
- 原StoryMapData.enter_map在写GS前对route目标调用route.can_enter(host,map_id,spawn)，通过后仍原allow_transition/SceneLoader；不复制另一套Loader。原StoryMapScene的本区门户先核_body == 原_player，再继续原捕获请求/延迟调用。can_enter只接受本层原门附近的实际相邻边或两侧固定世界来源。
- 原return_to_world对当前本区先核route.can_return(host)，目标坐标取route.world_return(current_story_map_id)，随后保原policy和原loader，但实际 `GameState.world_player_position` 必须写已经核过的 `destination`，不能在下一行又调用 `location_exit_position(exit_id)` 覆盖为西口。不能按loc_ridge_tunnel把中腹东口错送回西岸。退出不要求补剧情状态；允许合法旧在场记录回到大陆。
- `_build_environment` 在创建Player前使用route.make_environment(map_id)，add_child/build；`_ready`玩家后sites.install(host,false)。世界ready玩家后sites.install(host,true)，只建东侧近身主动来源，不建第二面大陆旗/自动入口。既有龙栖岭门户原位保留。
- `_current_hint` 本区读route.navigation_hint。两层safe_zone原metadata禁止自然遇敌，不新增等级/倍率配置。
- 保存仍原字段：原 `_uses_saved_cave_position` 接本区；snapshot/正式record校验在恢复SQL/状态之前调用route.valid_snapshot / valid_record；正式保存例外须是本区原story_map+foot+实际合法safe_foot且不在转场。原菜单/自动档/中断档不可采半次加载目标，沿原loader/实际host身份。
- regions/总量及实际普通LoadSave恢复均由中央串行，不让本owner并写。原正式保存/第二PID冷读待最终已释放SHA后验证；独立候选不冒正式集成。

首候选消费者PID38556为19项/3红/exit1零诊断，原件保留：私overlay已计算东侧destination并过原policy，却漏改后续原 `GameState.world_player_position = location_exit_position(exit_id)`，实际写回西侧。因此东返与后续东主动源3项串联失败；这是本人候选接线遗漏，不是已正式安装功能的回归。生产route/原门/安全脚点不改，只更正中央合同及私overlay实际写入目标，之后重验相关新链；不改绿断言/洗原红。

## 候选实际新链验证

[全部原件](verification/ridge-tunnel-route-20261026/README.md)：首PID38556 **19/3红/exit1**，漏实际destination写入的候选安装phase保留；更正私接线后PID39850 **23/23 exit0零诊断**。后轮输入正式ef9f5e5f9cb37a7c17039819c0bf19156df09c32 + 本人4模块WIP + manifest明示4文件中央候选overlay，共1364源；根中央文件未由本人改写，不是正式集成验收。

实际原世界西口→原两层与两调查→原区域policy先以私默认Lv1拒东返→明示私前五level仅投影至原policy最低7（不发EXP/奖励、不写生产值/DB等级，不自然战斗）→实际东返560,1008→原主动东入口→中腹→西口→实际西返280,748；闭合两向穿山。东返站在主动来源不自动弹回；远程东调用/两侧未完成beat均拒，未发生额外持久变化。调查2次原try_interact/原ExplorationDialogue close，party/gold/inventory/Story严格不变。门测试放私身体后发原body_entered，并非自然全程键盘行走/Metal/真人视觉。

功能轮实际SQLite开/query/显式close、ownedPID wait且OS无、profileqa全删、rootseed同/原串行锁留。原世界survey的2音频泄漏警告保持原件；功能轮零诊断不能当该警告已修。普通保存/第二PID冷读、正式地区/目录安装仍交36ba按最终SHA验证，不能用23候选代替。

## 2026-10-26 正式原菜单/新PID冷读

[原件](verification/optional-regions-original-save-cold-20261026/README.md)：零overlay冻结2cb69766da3f714e23e88d007ec28e340eac883f/1391源，writer93005 **20/20 exit0**，独立reader93297 **15/15 exit0**。真实原SavePage单槽JSON→新进程原LoadSave行→精确中腹640,592/完整party-wallet-inventory-Story相同→原东门真实写回560,1008→原东主动来源再入1000,520。未把候选23当正式全路线重测；本轮专补普通保存/冷读及关键东返/来源。写读JSON逐字同，初始私前五按原7–10门槛Lv7/EXP0/原公式next_exp370/ensure属性合法伤势，不自然练级/不SQL改级或改生产值。

两进程保Audio泄漏；reader还明确ERROR资源仍用 `res://assets/audio/ambience/loops/draft1.ogg::OggPacketSequence_m8kyo`，相关6对象IDs与SFX/BGM孤儿在README/原日志。业务断言过不等于退出干净；已交管理/中央转既有诊断owner，不归因、不泛改音频或洗日志。均实际DB开query/APIclose/owned wait OS无/profileqa删、rootseed与冻结源同，headless无Metal/真人视觉。当前页源有同行后续差异，只证明2cb运行输入。
