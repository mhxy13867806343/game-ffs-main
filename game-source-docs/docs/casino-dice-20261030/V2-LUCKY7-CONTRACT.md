# 双骰后继V2：Lucky7 / D13与D09 API

这是ROOT在真人恢复开发授权下采纳规范§2.4后作的可逆实施决定，非真人逐项指定赔率或产品验收，不回绑V1成绩。保留大小旧结果与只一窗一手，只增加独立Lucky7下注；不做Double12x、币源/换币/购买、奖品、新NPC。

Lucky7：两独立1..6总和恰7，5x含本金，赢净+4bet，否则-bet。底注严格int10..100，仅既有casino_tokens；抽前同时wallet>=bet且wallet<=MAX_TOKENS-4bet，拒绝零RNG/零变更，不按开奖结果选择拒绝或clamp。Big8..12/Small2..6仍2x含本金，净+bet/输-bet，7两边均输。

## 唯一写域

D13仅casino_dice_rules.gd/session.gd及本人docs。D09仅casino_dice_panel.gd：先完成并清退原生独验再改，不跨写。原NPC/offer/residents/menu若需变更仅root精确patch；本V2沿既有“双骰大小”路由，不新增入口/API/provider/钱包框架。旧根停止已被新授权覆盖，禁止Git写/新chat/agent/automation/付费。

## Rules API：新签名冻结供D09

- `CHOICES=["big","small","lucky7"]`，Lucky7准确key为小写`lucky7`。
- `preflight(wallet:Variant,bet:Variant,side:Variant="big")->String`：旧两参数保持BigSmall净1倍容量语义；**新UI必须传当前side为第三参**，否则Lucky7显示门槛错误。side空或未知返回invalid_choice，已知side再沿原invalid_bet/invalid_balance/insufficient_balance/balance_limit原因；成功空字符串。Lucky7容量净4倍，大小净1倍。
- `win_profit_multiplier(side:Variant)->int`：BigSmall=1、Lucky7=4，未知=0，只是净收益倍率，不是返回本金倍率。
- `outcome(side,die1,die2)->String`：Lucky7恰7返回win，其它loss；大小保持，Double等未知invalid_choice，严格骰int1..6。

## Session API：保持

`create(host)/claim_lock(instance_id)/current/snapshot/roll(side,bet,serial)/retire/host`不变。roll固定`{accepted,reason,dice,sum,win,delta,state}`不增schema；成功Lucky7 delta=+4bet或-bet，大小保持。phase=ready/settled/retired，旧serial、owner/flags/cycle、原source/Player/visit/expectedwallet/modal、出树撤权与取消保护全部保留。唯一代码差分是side-aware抽前preflight和成功净收益按Rules倍率，不改抽骰/发布顺序或保存。

## D09 UI接点

保留BigSmall，新增独立“幸运7（恰7）”单选与“5倍含本金，命中净+4倍底注”说明；不沿旧side==big?big:small二元label给第三边错误标签。仍只显式“押注并掷骰”调用原roll；选择/编辑/关闭零支付零抽骰。容量提示必须`RULES.preflight(view.wallet,int(_bet.value),_side)`。快点击绑定side/bet/serial/revision规则保持；同窗仅一手、结算后禁下注。三个选项布局由D09实际控件验证，不给未运行UI改绑旧22/16。

## 证据与后继

完整私工程/cache/真实私SQLite/profile/原公锁；先原NPC旧桌缺Lucky7/旧会话拒Lucky7实际RED，再D13仅新Lucky7规则36组合（6赢30输）、实际原源+40/-10、抽前容量/精确MAX和旧serial必要窄代表。原V1全部矩阵不重刷。D13两源release后D09 final UI才能原NPC组合作者，旧UI不得因枚举扩大而冒新可玩。原红包/失败原件/actual退出/诊断/SQL与清退保留。
