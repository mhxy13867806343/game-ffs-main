# 双骰大小 V1：D13 core / D09 panel 冻结接口

根批准源：CASINO_AND_GAMBLING_SPEC §2.4，仅 Big 大8..12、Small 小2..6；7未中即输。2x含本金＝赢净+bet、输-bet；两骰相同也只按大小本注结算。Lucky7 5x / Double12x是原稿后续，本V1不显示或结算，不改原赔率。底注严格int10..100为ROOT可逆适配。只现casino_tokens及原MAX_TOKENS；无新币/换币/购币/物品/AP/免费额度，无新音频/AI素材。

## Owned 与接入

D13唯一casino_dice_rules.gd / casino_dice_session.gd、金牙入口docs精确patch、本人docs。D09唯一casino_dice_panel.gd与本人docs。D13尚未写panel，不存在待覆盖草稿。原RPS四核心/offer五源、忆纱全冻，任何共享入口只有root安装；禁止第二provider或借RPS私状态当通用钱包。

D09 public：`casino_dice_panel.gd`提供`static open(host:Node2D)->void`，原host下节点名`CasinoDicePanel`。原CasinoRpsOffer仅追加custom_action `dice`、按钮“双骰大小”；既有原shop/RPS选择不变。选项层仍沿既有session.current→dismiss→handoff_current后动态load新Panel.open；新桌独立创建DiceSession，不复用原RPS会话。该接点仅D13 docs patch给根，不直接改shared offer。

## D13 session API（本版冻结；实现后精确SHA另给release）

`const SESSION=preload("res://gdscripts/scene/world/casino_dice_session.gd")`

- `static create(host:Node2D)->RefCounted`：只认原sand_moon_stage/Goldtooth/npc_s_casino_boss (352,640)、ResidentSourceRegistry原登记、原Player近身及当前World/scene/owner/cycle/flags；已有modal拒绝。返回null或本次独立会话；无押注/结果/扣钱。
- `claim_lock(instance_id:int)->bool`：原来源仍当前且无modal，领取且只归还本窗instanceID锁；panel负责在dismiss/exit只清自己的锁，再retire。不得清后来B锁。
- `current()->bool`：包括原host/NPC/Player与weak生命周期、owner/cycle/flags、scene/mode/transition、expected wallet与本窗modal。观察失效永久retire，不能恢复后重绑。NPC/Player出树当帧撤票。
- `snapshot()->Dictionary`：新深副本`{phase:"ready"|"settled"|"retired",serial:int,wallet:int,dice:Array[int],sum:int,win:bool,delta:int}`。初始dice=[]/sum0/win=false/delta0；不暴露原账本/NPC配置或RNG给产品UI。
- `roll(side:Variant,bet:Variant,serial:int)->Dictionary`：side严格String `"big"`/`"small"`，bet严格int10..100，serial必须与当前snapshot.serial一致，phase必须ready。先验当前授权、side/bet、wallet>=bet且wallet<=MAX_TOKENS-bet，才两次独立`randi_range(1,6)`；同步原子写净delta，无await/经济通知/保存钩子。成功phase=settled、serial+1；同窗一次结算，旧双点击不再下注。
- `retire()->void`：幂等永久撤票/serial+1，只断自己两条弱退出观察，不清别人锁、不写钱。
- `host()->Node2D`：原弱host或null，仅供释放自己的实例modal。

所有roll返回**固定键**`{accepted:bool,reason:String,dice:Array[int],sum:int,win:bool,delta:int,state:Dictionary}`。成功reason=`"win"`或`"loss"`；失败reason=`"stale_action"`/`"invalid_choice"`/`"invalid_bet"`/`"invalid_balance"`/`"insufficient_balance"`/`"balance_limit"`，失败顶层dice=[]/sum0/win=false/delta0（不伪造已投或新结算）；state仍是当时会话snapshot。拒绝不抽骰、不扣币/夹币；phase=ready的余额/底注拒绝可调整后再按明确按钮，stale_action旧票不得自动重绑。

一个桌窗一手，无隐含连押/自动重掷；结果保持显示，再离开/重进即可新手。UI选择/底注/打开/取消/Esc均不扣、不抽骰。只有明确“押注并掷骰”触发roll；roll按钮绑定当次显示serial，不在回调里取最新serial让排队双点偷渡。成功后禁用押注/选择/底注；不需另造new_round方法或新provider。窗口退出只丢未押草稿，不撤已同步结果，不额外派奖。

## D13 rules API

`CHOICES=["big","small"]`, `MIN_BET=10`, `MAX_BET=100`，沿CURRENCY.MAX_TOKENS。
`valid_wallet(value:Variant)->bool`；`valid_bet(value:Variant)->bool`；`preflight(wallet:Variant,bet:Variant)->String`返回空或上述balance/bet原因；`outcome(side:Variant,first:Variant,second:Variant)->String`返回win/loss或invalid_choice/invalid_dice。严格骰值int1..6，总和7在两边均loss，无Lucky7/Double独立倍率。

## 验证与边界

原NPC旧offer缺dice路由的实际RED先留；D13验证36组合×两选项的规则与实际原NPC来源会话的净胜/净负/7/双点只2x、cap抽前拒绝、快点/owner/外钱包/出树必要窄代表。D09验证最终UI；root合并两final后原NPC→dice实际跨链及独验，不把未接core称可玩、不重旧RPS矩阵。私完整runtime/cache/真实私SQLite/profile、全局非阻塞锁+peer检查、原日志/实际退出码/SQL差异/全清退。原SavePage/cold由后继明确安排。
