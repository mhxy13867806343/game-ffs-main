# 战斗双材料调合 V1 实施计划

目标：补上当前没有的两材料选择、扣料、配方效果与真实战斗闭环。来源为 `game/world/ITEM_CRAFTING_AND_ALCHEMY_SPEC.md` 第三节前两配方；当前 `json/job/jobs.json` 的 alchemist / tech_alchemist_mix_potion 只是普通回复特技，不能等同双材料调合。真人要求持续开发真正缺失功能、避免重复，根据已授权范围作下列可逆最小实现决定，并非真人逐项选择参数。

## 方案与范围

沿现炼金术士的“调合药剂”特技接两材料面板及原同伴目标选择；不增加第六主命令、不覆盖药师职业、不新建场外炼金台。替代方案新主命令会扩大公共UI，纯配方清单不能形成玩法，故不采用。其余炼金技/药师/背包普通道具原样。

V1仅两个公开基础配方：现目录恢复药ID1+ID1→超级回复剂/己方单个存活目标固定回复200HP；ID1+高级恢复药ID2（顺序无关）→绝品回复剂/己方单个存活目标回满HP。不复活、不加MP/清状态、无对敌/群体模式、不新造库存成品ID、药理学不额外倍乘调合值。原稿回复剂/高级回复剂映射现目录恢复药/高级恢复药，产品HP取原配方。两基础配方直接显示，未知配方发现/百科持久化/其余配方属于后续范围，不声称完整调合系统。

使用当前真实已解锁炼金术士与原JLV1调合技资格；其它职业不因持药获得命令。无额外MP（原MIX规范），成功占本人原一次行动，取消/无材料/坏来源/坏目标不扣材料、不扣MP或结束行动。同ID需2份，不能拿一份重复选。实际提交重新取规范配方，忽略UI注入的效果、费用和目标范围；两份扣减/HP结果在任何外部通知前落定，防同步通知换档或重复确认造成半扣/跨档写。运行来源依原party owner、cycle、当前model/actor身份与场景；旧面板不能跨档/换角色/死亡/离树复活。不动Gold、casino、story_special_coin、Story或SQL schema；库存和HP沿已有战斗存读同步。

## 唯一writer与接口

- D02：新增 `gdscripts/data/alchemy_mix_data.gd`、`gdscripts/systems/battle_alchemy_mix.gd`；唯一改 `gdscripts/systems/battle_combat_system.gd`、`gdscripts/core/utils/job_skill_resolver.gd`。只实现规范表和结算接点，不改UI。
- D09：唯一改 `gdscripts/theme/ui/ItemDialog/item_dialog.gd`，新增同目录 `battle_mix_picker.gd`；必要最小UI展示接点先报准确路径，不跨写D02源。原特技确认拦截 tech_alchemist_mix_potion，面板只读选材，不调用结算或扣库存；结果仍以skill模式送原目标流程。
- 联合固定：`technique_id = tech_alchemist_mix_potion`；用户所选请求仅含 `mix_material_ids:Array` 恰好2个现有String ID。D02在根文档追加纯表签名后D09消费；不得在UI另抄配方或造成两个writer。
- T01：作者整合源冻结后真实战斗原UI操作/键盘取消/一图与撤权窄独验。
- T02：作者整合源冻结后库存/HP/单次动作/坏参数与换档拒写窄独验，保全状态、SQL及清理记录。
- 根：接口收敛、审阅、规范和去重进度更新、精确local commit。共享工程不直接跑Godot，engine/import统一私完整工程/cache/SQLite/profile及 `/tmp/codex-godot-engine-serial.lock`。不新增tests/GUT、不push、无付费绕限。

## 执行顺序与验收

- [ ] D02写私最小回归并见真实缺能力失败，完成规范表/原入口结算；接口确定即释放给D09。
- [ ] D09完成选材→预览→原目标→确认流程，取消与无库存提示，原风格和焦点；不提前扣料。
- [ ] 同批作者整合验证两配方、反序、同料数量、零MP、原行动只一次、满HP/倒地/越界/材料不足/坏形状/失源拒写、取消及重复确认。
- [ ] T01/T02按准确源做独立窄验；不复刷此前钱包/地图/整套战斗矩阵，不抹probe与生产错误。
- [ ] 根核diff/原件与受测SHA、资产与原DB未变，更新实际功能范围与限制，提交连贯源码及必要证据，保同行工作。

后续候选由D13有界调查另给，不自动扩成商人/新地图：NG+保留余额已完成；古卷西翼等主馆；商人商品/不明确触发不编造。用户要求的记忆说明已写入允许的memory扩展note。

## D02 纯表API（2026-10-30，供D09接入）

脚本 `res://gdscripts/data/alchemy_mix_data.gd`，不依赖UI/数据库/库存写：

| 签名 | 返回约定 |
| --- | --- |
| `static func is_mix(entry: Dictionary) -> bool` | technique_id严格等于tech_alchemist_mix_potion |
| `static func recipes() -> Array[Dictionary]` | 两条独立深拷贝规范配方 |
| `static func resolve(material_ids: Variant) -> Dictionary` | 非Array/非恰好2个String/非1或2/未知对返回{}；已知对返回规范配方 |
| `static func available(material_ids: Variant, inventory: Dictionary) -> bool` | 已知配方且合并需求足够；只读 |

规范配方字段：`id:String`（mix_potion_plus或mix_x_potion）、`name:String`、`material_ids:Array[String]`（规范排序）、`requirements:Dictionary`（String ID→int数量）、`heal_hp:int`（固定配方200，满血配方0）、`full_heal:bool`、`target:String=single_friend`、`description:String`。

UI仍发原skill entry，仅添加`mix_material_ids:Array`恰好两个String；目标取原battle command流程，不把纯表字段当可信结算载荷。正式结算重新resolve，不相信客户端heal/MP/scope字段。

### D02核心作者交接（待UI整合/独验）

四源已实现并冻结，Data API可用；StringName同ID不会落回免费通用回复。最终作者私完整工程headless49/49、exit0、零诊断；材料与HP在任何通知前落定，当前解锁/JLV/owner/model/cycle复核，正常换波保留。源码SHA、原RED与错误轮、SQLite摘要、cleanup见`docs/verification/restart-20261027-D02/alchemy-mix-v1-20261030/HANDOFF.md`。未改UI/自动层/场外菜单；这些受影响行为由根与D09/T01/T02完成整合验收，不把本49称全场景通过。无提交/推送。

### D02场景delta可供T02独验

`battle_scene_actions.gd::_resolve_player_job_support`新增18行仅Mix来源守卫，修复库存通知同步换B来源后仍remember/finish的真实续跑。合格RED6项2失败→换源GREEN6/6，正常来源对照6/6；均原场景/原方法，GREEN零诊断与SQL守恒。原49四源SHA不变，场景delta另封`docs/verification/restart-20261027-D02/alchemy-mix-scene-guard-20261030/source-delta-sha256.json`；未证明B污染、非物理UI或真实load-save验收。

场景final后继：D02按根要求仅一行显式canonical识别，StringName代表修改前后均7/7（原Data已接受StringName，非新漏洞RED），最后7/7零诊断/SQL守恒。最新场景SHA见`docs/verification/restart-20261027-D02/alchemy-mix-scene-guard-20261030/stringname-canonical-delta/scene-final-sha256.json`。原49四源及旧String/normal各6不改绑。

### 根优先冷读兼容delta最终Data

原正式JSON文件读取及真实LoadSave恢复inventory保float2.0，旧int-only Data真实RED21/3；仅Data.available窄修有限整值float后21/21、exit0、零诊断、恢复后MIX阶段SQL守恒。新Data SHA a5ac9f4979946f6abfb0ba783655c54d97fa7e51f3d043f8d3bd506fe29f9bc1；其它3core不变，原49/scene6/7/UI25旧成绩不改绑、不重刷。完整真实冷读/私原件与边界：docs/verification/restart-20261027-D02/alchemy-mix-json-cold-20261030/HANDOFF.md。
