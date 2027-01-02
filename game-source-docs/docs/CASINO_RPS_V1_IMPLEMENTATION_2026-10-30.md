# NPC莫古猜拳连胜 V1（根明确适配合同）

根于2026-10-30选定此完整NPC玩法并授权四新源及金牙精确分支；本合同记录其最终选择，替代D13候选中旧“session pot仅收手落账”的提议。依据 `game/world/CASINO_AND_GAMBLING_SPEC.md:62–68`：底注10–100、三手势、平局重猜、胜翻倍/继续或收手、输清当前pot、最多8胜256倍。

## 入口与范围

正式 `sand_moon_stage/Goldtooth/npc_s_casino_boss`，原位置352640。原NPC追加“买武器 / 连胜猜拳 / 暂时离开”，武器2038/1400G服务与原回图路径保留。只用现 `casino_tokens` 与现严格整型上界；不动Gold、兑换余数、story_special_coin、NG+、商品、VIP、战斗猜拳、地图或居民JSON，不新增莫古世界NPC/立绘。

唯一写域：四新 `gdscripts/scene/world/casino_rps_{rules,session,panel,offer}.gd`，及 `exploration_residents.gd` 中精确金牙分支。根未授权其它中央运行源。

## 根最终钱包与退出规则

每手完成立即到账：初bet须wallet>=bet，开窗/开始/出拳前不预扣；win令wallet+=pot、pot*=2；loss令wallet-=pot、pot=0并结束；draw均不变。继续只赌当前pot。收手不再加钱，8胜自动结束。例余额100、底注10，胜110/pot20，再胜130/pot40，再输90；收手时不会二次加40。

每手先检查来源仍是原host/真实NPC/Player/owner/cycle/serial、expected wallet仍相同，以及wallet>=pot和若赢空间；所有拒绝在开奖/写前，不clamp、不部分扣付。观察到外部余额或来源失效永久撤本局权限；不能把旧pot扣到新余额。无未决押金字段、赌场DB、反S-L或每手覆盖正式存档；余额沿后续原三通道保存。

开始前取消不扣；进行中的关闭/Esc弹“收手离开 / 继续挑战”，收手保已完成手余额，继续只回原阶段，不暗赌下一把。modal仅归自己实例ID，撤旧窗口不能解新窗口锁；每个动作使用本局serial、终局一次性结算。失owner/cycle/scene退役旧会话，不写B。

## 接口与验收

rules负责纯输入/9拳与单手增量；session负责真实来源、serial/expected wallet及一次原余额写入；panel负责原生文字手势、下注/回执/关闭选择和原modal；offer负责精确NPC选择与原open_shop委托。runtime互调load避免循环preload。

先保私真实旧源码RED，再实现并用同probe验证原NPC交互出现新选择；扩展最小作者相覆盖平/胜/继续/输/收手/8胜、余额边界、重复/旧serial/外部变币/owner及cycle失效、原商店入口和原币保存恢复。原battle_rps_duel先得2分规则保持，不冒此桌新功能已存在。原SavePage/newPID与Metal按根独验队列分列，不以纯规则或私下注当自然/真人验证。所有engine/import原串行锁、完整私工程/cache/真实私DB/profile，保actual exit/diagnostics/SQL允许差异、seed/source/owned清退。不commit/push。

当前：五源已实施并交根冻结；入口同probe8/2RED→8/8GREEN、原V1完整作者70/70，随后来源退树窄RED11/1→final11/11。各sourceSHA/实际退出码/原夹具与编译红/MP3警告/SQL范围/cleanup分相见 `docs/verification/restart-20261027-D13/casino-rps-20261030/HANDOFF.md` 和 `release.json`，不合成单相全绿、不把70换绑来源窄修后的版本。实际原viewport与原存读新PID仍待独验；无commit/push。
