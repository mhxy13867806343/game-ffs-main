# 主线对白中性肖像显示接入

真人授权：仅补主线对白显示，剧情推进仍暂停。延续 continuous-development；本轮紧耦合入口/生命周期内联完成，保留共享工作区，不推送。

既有合同：复用 Dialogic、64×64/nearest 与现 NPC/五人肖像。茜罗与昼隐复用既有稿，夜织由正式 finale sprite 生成单张中性稿（草稿）。不将五可玩人物映射到剧情八人，不新增剧情/表情/玩法。

1. 先建立私实际原 StoryMap 开场 RED：茜罗、昼隐原正文，真实 Space 切换；普通同名台词仍无来源。补完成对白、错误节拍/地点/文本与会话撤权测试。
2. 新只读 story portrait data，入口显式携 beat/phase；核原宿主、原节拍地图/状态、完整权威 intro/complete 文本含原下一处。窗口仅保本次上下文，结束/空输入/退树清理，沿原 owner/cycle/currentScene 守卫。
3. 原 StoryMap/Village/Cave 与战斗开场调用仅传显示来源；完成入口仅使用原 result.beat_id，原业务结算/推进/战斗条件不变。夜织 PNG 保原始 alpha 与来源/提示/摘要。
4. 全局 Godot 串行，私 QA/profile 实际私 DB；禁止自然推进或战斗。私预置阶段后只播放原对白，核全运行变量/元数据/Story/SQL/文件不变。回归既有 NPC/五人窗口。记录实际 RED/GREEN、资产导入/限制；只相关本地提交。

验证命令沿 /tmp/codex-yggdrasil-herb-20261021/runner-resumed.py；遇其它聊天引擎占用不启动第二个。测试阶段状态来自私夹具 apply_progress，不调用完成/advance/begin battle。真实引擎战斗行为、自然主线、视觉验收不在本轮证据内。

续轮（同一显示授权）：28452ae6三人完成后，核出九名原主线说话者的既有NPC身份/原speakers/正式外观与既有中性稿。只显式列刃无、半面、影枫、忆纱、摩陀雅、瓦达、博卡、苍岚、阿扎尔的原NPC ID；不自动把全居民目录投射进主线，不新建稿。先原开场/原只读完成显示RED，再在同一来源层复用NPC肖像声明，实际目录ID/node/name/texture仍须吻合。覆盖原Space分页及同窗口后续generic同名无来源，全部私阶段不推进；回归首轮六例时完成对白原摩陀雅/阿扎尔现在按新授权显示本人稿，按每句身份校验不再预期空。

续轮二：7d11a78a九NPC闭合后，索菲原speakers明确且同稿，补原intro/complete。言昭依据原ch00_meet_prophet/ch01_temple_clash/ch05_prophet_missing旅行者与ch12_emperor_yan_zhao皇帝分别显式选原NPC ID，不能按同名全局选一个脸。晨辉王原ch00_king_order与正式King原service.beat_id精确一致，允许只在这一节拍绑定原国王稿，不改原NPC全局speakers。无新图或形态，先原显示RED，私阶段后只读开场/完成/换页及无源同名/跨地图拒绝，回归九NPC与三人合同。

补充实际证据：story.characters的nahart/纳哈特与DEFAULT_PARTY_HEROES及既有资产manifest.actor_id完全同ID同正式名，可以复用该既有稿；这不是把其余四槽映射到故事八人。私改名后原主线仍写正式名，应由本次canonical来源显示该本人脸；普通无来源旧名仍不新增别名，当前改名主角普通对白保持原规则。另加强显示测试，不触改名存档或剧情。
