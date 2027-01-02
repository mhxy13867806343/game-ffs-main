# 北脊关单层可选参观

中央2cb69766d已正式接入，普通保存/独立PID冷读及同侧返场/再入已消费；owner01a17221。本功能仍只有原同侧南返，不新增大陆穿山或北门剧情。

管理采用原地名册loc_north_pass `(1160,300)` 与原 `north_pass_static_environment`，现 `ch02_restore_trust` 严格完成后开放。只从同侧合法草地近身进入、原南口 `(640,880)` 返回同一东口附近，候选返场 `(1160,388)` 沿原+88；必须先核完整身体/原门户和真实公开寻路。若原点不能从合法近侧接触，先回报管理具体主动接驳点，不改世界地形。禁止新增北向世界出口、穿山口、守卫、北门事件、战斗奖图/新主线旗/区域数值。

复用原四完整岩台/边界和图集，单图仅两处可重复只读景物。原北向静态“北岸条（未接）”不能误标成已开放出口，正式顶栏/调查明确只南返同侧；不会把通岭洞或原龙栖岭身份借给此图。

## 实施顺序与边界

1. 原世界私profile实际检查候选入/返的Circle16+offset16、全地形/门户净空；用原ClickMoveController.request_move从东草地请求精确路线并按完整身体采样连续段，不以中心点可走代替身体通行。
2. 新route集中登记单图/开放/合法脚点/两景物/南返回向，独立environment沿原static只去过期“未接”方向文字，不改父类/JSON/图。sites仍原E/点击交互与来源身份。
3. 中央唯一36ba消费目录/世界开放/场景/原HUD/保存/regions合同；独立owner不写共享文件，不添加存档schema或原剧情旗。
4. 新功能必要候选链与来源/保存合同留原件；当前冰棱正式提交一旦释放优先其正式原菜单/第二PID冷读。非正式候选不能冒中央已集成/真人视觉，原静态矩阵不复刷。

## 原世界入口可达结果

最终survey PID67717，正式4776e2adbf417216ecef73b100986e98e2c4f363、零生产overlay，12/12 exit0零诊断。原Matoya门户真实已装；原Circle16+offset16，入口1160,300/返回1160,388/东草地1280,512均地形+body+原自动门户净空。实际原world._click_controller公共request_move从1280,512精确到1160,300，49个连续采样；从1160,388返回1280,512，40采样。每段不超过8px/完整真实圆/64圆周passable/原门户均无阻。原坐标可沿既有东草地到达，无需主动接驳或改山脉。

首PID59956私probe误按不存在的ClickMoveController节点名获取原控制器；前置6PASS后Node not found/null call，timeout124，无RESULT或显式close；owned PID已wait OS无、profile删，数据库由OS关闭，不能写成API显式关。原件保留。修正仅外probe读取原成员控制器引用，再跑上述必要公开路径，生产零修复/原静态矩阵未复刷。最终轮真私SQLite开/query/显式close与profile/PID清理将留证。

## 中央安装清单（独立模块稳定，消费本人提交）

- catalog追加north_pass_route.entries()，world_unlock == north_pass 时读is_open()，仅原loc_north_pass一面世界旗。
- 原MapWorld入口和原StoryMapData.enter_map在写GS前，对本区目标调用can_enter(host,map_id,spawn)，仍保原scene_entry_policy/SceneLoader/原来源请求守卫。不能借未开放章、飞行/船或远距调用入关。
- 本区原门户核body为原Player；return前调can_return(host)，目的仍由world_exit_position=1160,388/原loc解析，实际world_player_position写已经核过的destination。原北侧不安装任何Area/传送或推进点。
- 原StoryMapScene._build_environment创建Player前make_environment并build；玩家后north_pass_sites.install(host)。当前真实根接管后只装两原景物调查，不补守卫/NPC服务/奖旗。
- 原_current_hint本区navigation_hint；原地区Label可在实际本区+safe_zone时消费hud_status显示安全参观，不能配置新等级或奖励值。
- 原保存坐标合同/_uses_saved_cave_position、valid_snapshot/valid_record前置、正式保存例外与SceneLoader/实际host转场锁由中央串行接入；不加schema/Story字段。regions条目/总量与LoadSave恢复同中央队列。
- 正式SHA释放后才称正式可达/普通保存冷读通过；独立候选/私公开路径采样不是自然整程行走或真人视觉验收。

## 新候选实际消费

[全部原件](verification/north-pass-route-20261026/README.md)：headless PID81515 **22/22 exit0零诊断**，正式1a65ab8fe9aabb99bd21b9cd7640db32dc0a338d + 本人3模块WIP + 四中央文件显式私overlay，1385源；本人未改根中央，不称正式目录已安装。原世界入口→原StoryMap/本环境→两原调查+Dialogue/close→北侧无出口及远程return前置拒→原南口→实返1160,388，无自动弹回。两调查完整party/gold/inventory/Story均不变，private默认等级未改；原beat不完新入场前置拒，独立合法脚点/原岩台坏点/bool坐标合同通过。顶栏实际原Label文字与高度已核；纯hud_status中央显示尚未执行，不冒已显示。

公开寻路survey12/12与本22独立，不相加作单一端到端；两条路线是原request_move的精确路径+89个连续完整身体采样，不是自然完整键盘行走/Metal或真人视觉。功能门户测试私放身体后发原body_entered。普通SavePage/LoadSave第二PID冷读仍等中央最终正式SHA，不用候选替代。

三ownedPID均wait/OS无、各profileqa已删，root种子同/原串行锁保留。最终survey与功能轮实际SQLite开/query/显式close；失败首survey仅启动query成功后probe错误、timeout124/OS关闭，不冒API显式close。无新图/守卫/北向通路/战斗奖励/主线旗/值修改，冰棱正式SHA到仍优先其真实保存冷读。

## 2026-10-26 正式原保存/新PID消费者

[原件](verification/optional-regions-original-save-cold-20261026/README.md)：零overlay冻结2cb69766da3f714e23e88d007ec28e340eac883f/1391源，writer8193 **21/21 exit0**（2个MP3 ObjectDB泄漏/BGM孤儿1），独立reader8447 **15/15 exit0零诊断**。原map菜单→PartyMenu save→原SavePage真实单槽JSON，新进程原LoadSave实际行恢复北脊640,432/完整party-wallet-inventory-Story相同，再原南口实际返1160,388/实际世界口再入640,800。两个实际JSON逐字相同，原方向/safe HUD文字及高度核验。正式当前图沿原7–10组，明示私初始化Lv7/EXP0/原公式next_exp370/原ensure基础属性与合法伤势，不冒默认Lv1自然通行/不改生产或SQL等级。

writer警告保持，不把reader零诊断说旧音频已修；DB实开/query/APIclose、两ownedPID wait OS无/profileqa删、rootseed与冻结源同/原锁留。headless原按钮/Area输入，不是Metal或真人视觉，候选22/公开路径12不合算当前相位。当前SavePage/LoadSave有同行后续源差异，本轮只绑定2cb。
