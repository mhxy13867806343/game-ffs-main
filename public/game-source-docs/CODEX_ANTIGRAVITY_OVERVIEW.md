# Codex 与 Google Antigravity 开发文档总览（截至 2027-01-02 23:08 上海时间）

本页根据用户 Mac 上的游戏仓库 `godot-2d-turn-based` 只读核对整理。所有分支名、提交号、文件名与数字均取自该仓库的 git 记录和文档原文；本页不补充原文没有的数值。原仓库未被修改。

配套入口：网站「源文档库」页面 `#/vble/source-docs` 收录了游戏仓库 `docs/` 下全部 Markdown 文档、`docs/diagrams/` 图示以及根目录 `AGENTS.md`，内容与原文件逐字一致。

## 一、双方分工（摘自 docs/PROJECT_SCHEDULE.md「分工与 2026-12-15 交接」）

- **Codex** 重点负责世界探索、城镇与洞窟玩法、角色及敌人表现、相关资源接入。分支 `codex/world-20261215`，检查点 `736e74cee`。分批验证见该分支 `docs/CODEX_2026-12-15.md`。
- **Antigravity** 重点负责研习院、公会、体验辅助系统、场景与环境音。分支 `antigravity/starlight-academy-20261215`。
- **共同工作**：先认领功能和文件，核对另一边的最新提交及未提交改动。公共菜单、存档、战斗和音频入口由一方改动，另一方核对接口。
- **AGENTS.md** 规定：开工前先读 `docs/PROJECT_SCHEDULE.md`，用户要求的新增与改期追加到该页；要求提交时指本地提交，只有用户明确要求时才推送到获授权的非 Gitee 远端。

## 二、Codex 最新进展：独立三地探索试炼（2027-01-02）

| 项目 | 记录 |
|---|---|
| 分支 | `codex/exploration-20270102`（独立工作树 `~/.codex/worktrees/explore-0102/godot-2d-turn-based`） |
| 最新提交 | `d60486f7f`，2027-01-02 23:04:51 +0800，「让键鼠打开手札练习后的首次 Tab 进入操作区」 |
| 基线 | `cab28a514`（桌面当前分支 `antigravity/starlight-academy-20261215` 的顶端） |
| 改动文件 | 新增 `docs/EXPLORATION_0102.md`、`tools/exploration_0102/challenge.gd`、`tools/exploration_0102/run.sh`、`tools/exploration_0102/site_map.gd`、`tools/exploration_0102/kiln_check.gd`、`tools/exploration_0102/survey_check.gd`、`tools/exploration_0102/water_check.gd`、`tools/exploration_0102/water_hint.gd`、`tools/exploration_0102/barge_rehearsal.gd`、`tools/exploration_0102/seam_practice.gd`、`tools/exploration_0102/glass_practice.gd`、`tools/exploration_0102/frame_practice.gd`、`tools/exploration_0102/foal_practice.gd`、`tools/exploration_0102/umbrella_practice.gd`、`tools/exploration_0102/spotlight_practice.gd`、`tools/exploration_0102/boulder_practice.gd`、`tools/exploration_0102/token_practice.gd`、`tools/exploration_0102/gesture_practice.gd`、`tools/exploration_0102/slide_practice.gd`、`tools/exploration_0102/seed_practice.gd`、`tools/exploration_0102/fold_practice.gd`、`tools/exploration_0102/word_practice.gd`、`tools/exploration_0102/balance_practice.gd`、`tools/exploration_0102/print_practice.gd`、`tools/exploration_0102/dew_practice.gd`、`tools/exploration_0102/acorn_practice.gd`、`tools/exploration_0102/check_routes.py`、`tools/exploration_0102/chapter_index.gd`；`docs/PROJECT_SCHEDULE.md` 末尾追加 1 行 |
| 约束 | 原文：「仅在 codex/exploration-20270102 工作，不合并、不推送。」「单线程每 3 分钟更新，上海时间 01-03 00:00 停止。」 |

本分支 2027-01-02 晚间提交：

| 提交 | 时间（上海时间） | 说明 |
|---|---|---|
| `3f8f5d521` | 20:55:36 | 新增独立三地探索试炼与九关回归检查 |
| `10d14c433` | 20:58:18 | 支持三地试炼键盘解题、通关复练和小窗口布局检查 |
| `2873a5aa1` | 21:01:35 | 保留选中旗名并按三地试炼实际偏差给出提示 |
| `4386517da` | 21:04:38 | 在三地试炼中显示主线条件和入口并同步键鼠焦点 |
| `852637a49` | 21:07:25 | 补全三地试炼现场与返程指引并验证翻页保留试算 |
| `6f75b2307` | 21:10:33 | 为三地试炼增加可切换的现场方位图和点位查询 |
| `c3bd599bc` | 21:13:20 | 为灰釉窑练习计算最少撤回步数并覆盖全部合法调火序列 |
| `e40af5fdf` | 21:16:27 | 在潮田练习提交后预览相邻两畦水量并验证全部分水组合 |
| `8102747c3` | 21:19:14 | 按两旗距离修正雪尺坪方向提示并逐格验证读数 |
| `da94734d5` | 21:22:28 | 允许在首关独立查阅三地现场方位和往返路线 |
| `7e4e184cc` | 21:25:36 | 为独立方位图增加按需开启的六条支线回访预览 |
| `97af9e699` | 21:28:31 | 让回访预览支持长文滚动并隔离缺失的分支内容 |
| `4672a1899` | 21:31:58 | 在独立手札接入四处街巷支线的路线与回访查询 |
| `8aa46d864` | 21:34:37 | 在七地方位图标注支线起点并区分不同交谈条件 |
| `5a1b9a95a` | 21:38:03 | 在独立手札收录五处见闻并支持平底船坞多人回访 |
| `801147fc8` | 21:40:43 | 在独立手札加入平底船坞船期协商预演和改选验证 |
| `ac15121ea` | 21:43:51 | 在补翼棚独立练习中复用正式缝补画布并验证针孔命中 |
| `05728a680` | 21:46:41 | 在存色室增加独立比色练习并验证全部样片排列 |
| `ece3c0eef` | 21:49:45 | 为芦影汀增加独立取景练习并验证镜框像素边界 |
| `531984106` | 21:52:58 | 在独立手札加入西风围场赶驹练习并验证围栏和进圈判定 |
| `e21ccaa7e` | 21:55:51 | 在补伞院加入独立分伞练习并核验全部领伞排列 |
| `bfadae214` | 21:59:03 | 为影偶台加入三幕走灯练习及连续逐格时序验证 |
| `e5562ce64` | 22:02:04 | 在独立手札加入涌泉坳推石练习和泉眼地形回退验证 |
| `f60d2ab1a` | 22:04:48 | 加入轮休室取筹练习与双方记录并验证39条终局路径 |
| `ebe45aaee` | 22:07:42 | 将手札地图按四组导航并收录五处四季见闻路线与回访 |
| `a986b26aa` | 22:12:04 | 在听风棚加入两套手势试飞练习与纠错验证 |
| `55007da25` | 22:14:02 | 在独立手札复用斜舱坪滑轨盘并验证收钉和交车 |
| `3abf23286` | 22:17:08 | 加入种灯坡三段风轨接种练习并验证落地边界 |
| `f8cbd1b1e` | 22:19:57 | 在独立手札加入秤心铺称糖练习并验证六种封包 |
| `f34bedf31` | 22:23:08 | 在独立手札加入拓叶庭红叶试印并验证行列纠错 |
| `38d14d7b4` | 22:26:21 | 在独立手札加入林间四事路线与双结局回访 |
| `4012f804b` | 22:29:01 | 在独立手札加入收露台弹叶架练习与在途取消检查 |
| `72d628c5e` | 22:31:58 | 在独立手札加入藏栎坡播果练习并验证整手撤回 |
| `8ed4549ed` | 22:35:27 | 在独立手札加入叠蜡间试折与错折展开检查 |
| `0729d7b13` | 22:38:17 | 在独立手札加入接字巷双路线练习和七处回访 |
| `bb24f4dd7` | 22:41:15 | 核对独立手札全表路线与接取点并补充操作说明 |
| `8f2b4f1a8` | 22:44:14 | 在独立手札标出支线进场位置和各点相对方位 |
| `eeb8f698d` | 22:47:35 | 按正式剧情顺序在独立手札中跨组查找探索地点 |
| `026f1feb7` | 22:49:47 | 为独立手札章节目录加入键鼠翻章和边界检查 |
| `9221561a4` | 22:53:03 | 保留独立手札回访与练习返回时的路线页和点位焦点 |
| `975a0af43` | 22:55:41 | 让章节目录的确认键响应当前焦点按钮 |
| `e7fed396e` | 23:00:06 | 区分三处练习的画板与按钮确认并恢复右键标记焦点 |
| `fd550d5b8` | 23:02:19 | 让独立手札键盘导航跳过禁用按钮并验证十八处练习 |
| `d60486f7f` | 23:04:51 | 让键鼠打开手札练习后的首次 Tab 进入操作区 |

`docs/EXPLORATION_0102.md` 各轮记录摘要（原文见源文档库）：

- **20:55** 雪尺坪、灰釉窑、潮田各三关。从可行操作生成新目标，通过正式规则判定。正式游戏没有新增入口。`tools/exploration_0102/run.sh --check` 在 Godot 4.6.3 无头通过九关、九次误提交、六次撤回、九次重试和最终结算。
- **20:58** 方向键选雪格，1–3 调火或拨闸，E 提交，Z 撤回，R 重试。九关完成后点数字或 Shift 加 1–9 复练。结算后锁定当前操作，重试或换关可继续。无头输入回归通过；面板尺寸在 480×520 内。
- **21:01** 三类试炼采用蓝底金色标题和等宽操作区。选到旗位保留旗名。未解题提交时按实际距离、轮数、收火、累计受热或缺水量反馈。Godot 4.6.3 默认 Metal 窗口 480×520 复核第 1、5、9 关，中文与按钮完整。
- **21:04** 修复坐标点击东旗后切到方向键时焦点停留旧格的问题。H 或「路线」可切换主线开放条件、大陆地点坐标和当地支线入口，仅展示，不读取存档。
- **21:07** H 或按钮依次切换入口、现场、返程和操作。现场按委托人、搭档、操作台、回访排列。返程区分支线南口、原地点落脚点与返回大陆的位置。翻页保留试算读数与历史。临时副本模拟支线错配、缺失 WORLD_RETURN、坐标非数字，三项均报出对应地图并以 1 退出。下一步：增加可切换的现场方位图。
- **21:10** M 或「地图」查看三地现场方位。按 1–4 或点击查看委托人、搭档、操作台、南口的名称、位置与用途。M、Esc 或返回按钮关闭，恢复原焦点和试算。按坐标等比缩放，示意图不代表通行路径。Godot 无头和 480×520 Metal 窗口通过三图 12 个点位、键鼠开关、试算隔离及九关回归，逐张核对三图渲染无重叠。
- **21:13** 灰釉窑在无法同时满足收火与累计受热时立即提示最少撤回步数，只在副本上用正式规则试算，允许继续操作，恢复可行后清除提示，越界和满轮达标分别提示。独立枚举每关 243 种五步组合（三关分别有 2、1、2 种解），Godot 对照检查共 333 条合法操作序列，无头与 Metal 480×520 回归通过。下一步：检查潮田相邻水闸的联动提示。
- **21:16** 潮田未达标提交后显示第一处偏差、对应闸门及下一拨两畦的实际水量变化（满闸提示下次全给右畦），用试算副本预览不自动操作，拨闸或撤回后旧提示清除。三关共 192 个分水局面逐个检查，按提示均能在 9 拨以内达标，无头与 Metal 480×520 窗口回归通过。下一步：核对雪尺坪方向提示。
- **21:19** 雪尺坪改按两旗距离差与和选一步（旧提示只看西旗，三关候选方向中有 12 个越界、28 个使目标更远），提交未命中才提示方向和下一格两旗读数。以出题格为独立参照，从 75 个起点按界面文字用方向键共走 240 步，每步到目标距离减一且读数与预报一致；九关无头与 Metal 窗口通过（可用 `tools/exploration_0102/run.sh --check-window` 复现 480×520 窗口回归）。
- **21:22** 从首关按 M 即可查阅全部三地，点地点标签或按左右方括号切换，H 查看所选地点的入口、现场与返程，再按一次回到点位；切换只替换地图，关卡及复练权限保持原样。无头与 Metal 480×520 通过首关查三地、九页路线、首尾循环、鼠标返回点位、焦点与关卡恢复及九关回归。
- **21:25** 地图按 V 打开结局预览，按 1 或 2 查看对应的回访提示、两位人物及操作台变化（对照正式面板 `choices[0]` 对应 `first`、`choices[1]` 对应 `second`），分支标题独立于焦点，Esc/V 回地图、切换地点自动隐藏、M 返回练习，未调用剧情或存档系统。无头与 Metal 小窗口覆盖六条分支、18 段内容、关闭隐藏和九关回归。下一步：处理可选回访信息缺项或过长时的局部降级显示。
- **21:28** 可选回访提示或对白缺失时仅标注缺段，缺选项名显示分支编号；超长标题在正文完整展示，正文支持滚轮、Page Up / Down、Home / End，切换分支回到顶部、底部按钮固定。用内存副本模拟缺项、24 行标题和 900 字正文，无头与 Metal 480×520 窗口通过末段完整显示、切换复位、另一分支可读及九关回归。正式数据未修改。下一步：核对补伞院、影偶台、涌泉坳、轮休室在独立手札的路线查询缺口。
- **21:31** 独立手札 M 地图补齐补伞院、影偶台、涌泉坳、轮休室，按各自原地图 GATE、坐标和事件表显示入口、交谈与收尾顺序、返程，按 decision 目标区分两种回访，四处仅供查询、保留原三地九关。核对四处实际脚本与 `docs/WAYSIDE_STORIES.md`，无头和 Metal 480×520 通过七地 28 点位命中及不重叠、21 页路线、14 个结局、42 段回访与原九关回归。下一步：解决七地地图中编号被误读成强制顺序的问题。
- **21:34** 七地地图用金色及起点键列表区分九个可接取点，1–4 为选点快捷键；按原事件表确定初始焦点，轮休室直接定位铜勺七号，补伞院提示两份记录，影偶台提示任选接戏，涌泉坳标明先借撬棍。无头及 Metal 小窗口通过起点、焦点、七地查询和九关回归，正式入口和存档未改。下一步：查看 `docs/WAYSIDE_JOURNEYS.md` 和正式见闻配置，核对尚未覆盖的探索路线。
- **21:38** 独立手札补齐西风围场、芦影汀、补翼棚、平底船坞、存色室的路线与回访，按见闻 pages 中实际选项定位起点与两种结局；平底船坞单列竹跷和船牌，5 键选南口，原九关不变。核对五处 GATE 和地图条目，无头及 Metal 480×520 通过十二地 15 个接取点、49 个点位、36 页路线、24 个结局、74 段回访与九关回归。下一步：核对平底船坞多轮商量路线，按已有 pages 生成只读分步预演。
- **21:40** 平底船坞地图按 B 打开船期协商预演，沿用正式 pages 的选项与目标（新增 `tools/exploration_0102/barge_rehearsal.gd`）：1 / 2 提议，出现换人按钮时按 3 可回船主处或返回对方，挂牌前可改选，两种收尾可重演，B / Esc 返回地图、M 回原练习，不写存档、不触发正式剧情。无头及 Metal 480×520 通过 22 次键盘操作和 4 次按钮坐标点击，覆盖被拒、换人、回退、改选、两种挂牌与重新开始，十二地与九关回归通过。下一步：核对补翼棚缝补规则及独立练习缺口。
- **21:44** 补翼棚地图按 B 打开缝补练习（新增 `tools/exploration_0102/seam_practice.gd`）：原样复制正式 `wayside_board.gd`、`wayside_folio.gd` 到临时项目，用同一画布、针孔与判定，1–6 或点击穿针、Z 退针、R 重来、B / Esc 回地图，死端提示剩余破口，完成仅在练习中反馈。无头及 Metal 480×520 验证 6 孔 8 边、反向重复、断边、死端、撤回、重来、完成后退针再缝，以及距孔中心 23 与 29 个画布单位内外命中；实窗死端长提示换成两行，船期、十二地与九关回归通过，未改正式脚本。下一步：核对存色室比色玩法。
- **21:46** 存色室地图按 B 进入比色练习（新增 `tools/exploration_0102/glass_practice.gd`）：点击或 1–4 换片、5 / E 比色、R 重来，复用正式画册判定与记录，临时项目直接读取四张原始 PNG 并配上形状与颜色名称，保留最近四次结果、不写正式存档。独立按形状数量交集校验 256 种排列，检查重复样片、第五次比色淘汰顺序、鼠标完成、完成锁定与重置，无头及 Metal 480×520 回归通过，正式脚本与图片未改。下一步：核对芦影汀取景玩法。
- **21:49** 芦影汀按 B 打开取景练习（新增 `tools/exploration_0102/frame_practice.gd`）：正式画册与原有猫、兔、狗、木桩 PNG 在临时项目显示，方向键或按钮平移、5 变焦、6 / E 落笔、R 重来，画面等比缩放、判定沿用原尺寸，完成不触发剧情。无头与 Metal 480×520 验证三档四向停边、木桩相切与侵入一像素、猫脸和兔脸边缘、键鼠混合落笔、完成锁定与重置，十二地及九关回归通过。下一步：对照西风围场正式赶驹规则与资源。
- **21:53** 西风围场按 B 练习赶驹（新增 `tools/exploration_0102/foal_practice.gd`）：方向键或点击草地移动、R 重来、B / Esc 退出，沿用原翼驹 PNG、距离、速度、围栏与东圈判定；练习独立模拟、青点代表玩家、步速自定为 168，进圈不写档。无头与 Metal 480×520 验证按住方向、远离停步、恰好触发距离、重合、角落绕行、点击赶驹、进圈与复位，十二地与九关回归通过，五处见闻练习已全部覆盖。下一步：对照四处街巷的 `wayside_games.gd` 核对补伞院分伞规则。
- **21:56** 补伞院地图按 B 练习分伞（新增 `tools/exploration_0102/umbrella_practice.gd`）：显示纸檐、葵帽的两份记录和四张领伞条，按 1–4 或点原图挑伞、E 核对、Z 从末尾取下、R 重来；复用正式 `wayside_games.gd` 的 `mismatch` 和 `undo`，首个错配的条子与伞同时标亮，不触发剧情。按两份记录独立核对 24 种排列仅 1 种全对；无头及 Metal 480×520 通过首次错配、重复挂伞、提前核对、鼠标撤回和完成锁定，十二地与九关回归通过。下一步：核对影偶台正式走灯节奏、逐格操作与三幕定影判定。
- **21:59** 影偶台地图按 B 打开走灯练习（新增 `tools/exploration_0102/spotlight_practice.gd`）：1 / E 定影、2 切连续与逐格、3 前进、R 重来；使用原小鼠、纸狗贴图与正式 `tick` / `advance_lamp`，照空保留已演幕次、末幕停灯，不接正式剧情。无头与 Metal 480×520 验证三幕 0.46 / 0.37 / 0.31 秒间隔、折返、手动暂停、落空、末幕锁定、重来与大帧只进一格，实测真实帧自动走灯且返回地图后 0.55 秒灯位不变，十二地及九关回归通过。下一步：核对涌泉坳推石玩法。
- **22:02** 涌泉坳按 B 进入推石练习（新增 `tools/exploration_0102/boulder_practice.gd`）：使用正式棋面与 `walk`、`covered`、`undo`，方向键或按钮移动、Z 退一步、R 重来；区分岩壁与连推阻挡，涉水、压稳分别标记，完成仍可撤回。无头与 Metal 480×520 通过墙面阻挡、禁止连推、石头移开后涉水与恢复泉眼、双泉覆盖、完成锁定与撤回，键鼠混合走通 11 步再逐步还原初始棋面，十二地及九关回归通过。下一步：核对轮休室取筹玩法。
- **22:05** 轮休室按 B 练习取筹（新增 `tools/exploration_0102/token_practice.gd`）：数字 1–4 或点按钮取左一、左二、右一、右二，R 重新交班；直接复用正式 `take` 和 `remaining`，两盘显示筹数，逐回合列出双方拿法与剩余数量，玩家取末筹时明确标出铜勺未取。从左四右五独立枚举铜勺策略下的 39 条终局路径（3 条玩家胜、36 条负），无头和 Metal 480×520 对照验证路径数、非法取筹、应手数量、双方终局、重来和鼠标完成，十二地与九关回归通过，四处街巷练习已全部覆盖。下一步：对照 `docs/WAYSIDE_SEASONS.md` 和实际配置核对四季见闻五处路线及独立手札分组导航。
- **22:08** 独立手札新增四季见闻的听风棚、斜舱坪、种灯坡、秤心铺、拓叶庭，按正式 `GATE` 和 `pages` 核对入口与回访；地图上排选工坊、街巷、见闻、四季，下排选地点，左右方括号仍跨组循环，听风棚另列棚口，拓叶庭从旧版台开始，新增五地目前只开放查询和回访预览。无头与 Metal 480×520 通过四组 17 地、22 个接取点、70 个点位、51 页路线、34 个结局、106 段回访及原有练习，逐张检查五处新增地点截图，未修改正式地图或触发剧情。下一步：核对听风棚的两套起飞和回巢约定、试飞出错后的可恢复阶段，复用正式 `pages` 做独立手势练习。

运行方式（原文）：在独立工作树根目录运行 `tools/exploration_0102/run.sh`，可通过 GODOT 指定 Godot 4.6.3。启动时临时复制正式试算规则和工作坊配置，退出后移除临时项目。鼠标点选，按各关目标提交。练习不读取存档，不发放正式奖励。

- **22:12** 提交 `a986b26aa`「在听风棚加入两套手势试飞练习与纠错验证」。文档记录：四季地图选听风棚按 B 练习，按 1、2 或点击约定两种手势，起飞出错回蒲扣处核对，回巢出错重新试飞。R 重置，沿用正式对白与肖像，独立运行。无头和 Metal 480×520 检查通过两套约定、两类纠错、两个结局与重置，核对起始与回巢截图。三地试炼 9/9。下一步：核对斜舱坪正式滑轨盘的操作和复位条件。
- **22:14** 提交 `55007da25`「在独立手札复用斜舱坪滑轨盘并验证收钉和交车」。文档记录：四季地图选斜舱坪按 B，用方向键或点击推车，Z 撤回，R 重置。复用正式滑轨盘与车图，提前到站显示缺少的铁钉数，收齐后停在双框才完成练习。无头和 Metal 480×520 通过撞墙不计步、空车靠岸、撤回还钉、九步交车和重置，核对五步时画面，三地试炼 9/9。下一步：核对种灯坡三处落点、风向与错过接种后的重试条件。
- **22:17** 提交 `3abf23286`「加入种灯坡三段风轨接种练习并验证落地边界」。文档记录：四季地图选种灯坡按 B，方向键或点击移动青点，R 重来。按正式配置模拟三段风轨、缩圈和落地判定，漏接在原处重试。练习用独立脚点，不连接剧情旗与存档。无头与 Metal 480×520 验证 74 单位边界成功、75 单位漏接、原地重试、键鼠移动、三次定时落地和重置，核对第二颗起飞截图，三地试炼 9/9。下一步写明核对秤心铺配重规则和可撤回操作。
- 截至 22:17 核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍是 `cab28a514`。已跟踪的未提交改动为 90 个文件（757 行新增、45 行删除），另有未跟踪的 `tools/audit_gen1_readiness.py`。此前 22:08 的记录写明已跟踪未提交改动为 81 个文件。相对那 81 个文件，22:14:14 新增 `earth_altar_visit.gd` 与 `isle_shrine_route.gd`，22:17:00 新增 `capital_sw_gate_visit.gd`、`capo_fisher_visit.gd`、`ember_spire_visit.gd`、`factory_west_gate_visit.gd`、`fuga_stage_visit.gd`、`gardenia_visit.gd` 与 `liene_gate_visit.gd`。这 9 个世界脚本都在 `_exit_tree()` 中断开已连接的 `StoryManager.story_changed`、`GameState.inventory_changed`、`GameState.mode_changed`、`SceneLoader.change_failed` 和场景树 `scene_changed`。81 个文件当时已包含 `fusion_awakening_flash.gd`、`battle_result.gd`、`battle_scene.gd`、`forgotten_epilogue.gd` 与 `wildway_hunt.gd`：合体觉醒闪光在减少闪烁开启时直接返回，其余四处在退出时断开各自登记的视口尺寸信号。这些改动尚未提交。

- **22:20** 提交 `f8cbd1b1e`「在独立手札加入秤心铺称糖练习并验证六种封包」，新增 `tools/exploration_0102/balance_practice.gd`。文档记录：四季地图选秤心铺按 B，点击或按 1–6 轮换左右盘和桌面，7 称量。复用正式天平，保留两张秤单，证据唯一时才能选包。R 重新随机封包，不能撤销已记下的称量。无头和 Metal 480×520 逐一验证六个铜模位置、空秤不记单、证据不足、误选锁定、重新封包与鼠标点击。核对双秤单画面，三地试炼 9/9。下一步写明核对拓叶庭的版面、用色与落印判定。
- 22:19:49 桌面又修改 `deist_village_route.gd` 与 `tide_lamp_route.gd`，同样在 `_exit_tree()` 中断开上述已连接信号。此时已跟踪的未提交改动为 92 个文件（781 行新增、45 行删除）。
- **22:23** 提交 `f34bedf31`「在独立手札加入拓叶庭红叶试印并验证行列纠错」，新增 `tools/exploration_0102/print_practice.gd`。文档记录：四季地图选拓叶庭按 B，方向键选格，E 或左键刻墨，6 或右键打叉，7 试印，Z 撤回。复用正式画板，独立副本将 JSON 墨段数字转为整数，避免误判。四季五处均可练习。无头和 Metal 480×520 验证空行、行对列错、撤回还原光标与叉号、25 格成图、成功锁定和重置，核对红叶截图，三地试炼 9/9。下一步核对《林间四事》的收露台、藏栎坡、叠蜡间和接字巷入口、接取与回访数据。
- **22:26** 提交 `38d14d7b4`「在独立手札加入林间四事路线与双结局回访」。文档记录：新增林间分组，开放收露台、藏栎坡、叠蜡间、接字巷的点位、路线和结局预览。按正式 GATE 与 pages 标记接取，叠蜡间只有弥蜡的 start 有接取选项，和说明文档不同。接字巷八个点位支持 1–8，窄按钮避免木轮铺和灯架重叠。无头和 Metal 480×520 验证五组 21 地、27 个接取点、90 个点位、63 页路线、42 条结局、138 段回访及三地试炼 9/9。核对四张新地图截图。下一步核对收露台弹叶架的风向、角度和浇花判定，加入独立练习。
- **22:29** 提交 `4012f804b`「在独立手札加入收露台弹叶架练习与在途取消检查」，新增 `tools/exploration_0102/dew_practice.gd`。文档记录：林间地图选收露台按 B，左右调力、上下调角，E 弹出，R 重来。复用正式弹叶架、三张花图和风势配置。飞行中锁定参数，离场或重来取消在途露珠。无头和 Metal 480×520 验证近远偏差、三种风势命中、飞行锁定、跨帧落地和取消，核对顺风飞行截图，三地试炼 9/9。下一步核对藏栎坡五窝木槽的播种方向、入仓和重试规则。
- **22:32** 提交 `72d628c5e`「在独立手札加入藏栎坡播果练习并验证整手撤回」，新增 `tools/exploration_0102/acorn_practice.gd`。文档记录：林间地图选藏栎坡按 B，点木窝或按 1–5 向右播果，Z 撤回整手，R 重来。复用正式播棋盘，标明窝号、颗数、上次取空与过满的木窝。无头和 Metal 480×520 验证颗数不符不记手、第五窝过满、撤回还原仓数和上次标记、十一手入仓与重置，核对过满截图，三地试炼 9/9。下一步核对叠蜡间样板、试折方向及撤回判定。
- 截至 22:31 核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍是 `cab28a514`，已跟踪未提交改动增至 138 个文件（902 行新增、45 行删除），另有未跟踪的 `tools/audit_gen1_readiness.py`（合计 139 项）。相对 22:20 的 92 个已跟踪文件，22:22:52 新增 18 个世界脚本（`airship_autopilot.gd`、`ash_roster_field.gd`、`bounty_tracking_hud.gd`、`cave_overview_page.gd`、`chapter_tablet.gd`、`clockwork_exchange.gd`、`clockwork_field.gd`、`dragon_herb_field.gd`、`fulmination_sites.gd`、`karnak_coast_connections_view.gd`、`lix_wayfinder.gd`、`lost_necklace_encounter.gd`、`northern_route_query_view.gd`、`oasis_spring_field.gd`、`old_knight_sword_field.gd`、`outer_sea_beacons.gd`、`resident_source_registry.gd`、`sea_bounty_field.gd`），22:25:55 新增 22 个世界脚本（`sq10_ancient_terminal_service.gd`、`temple_manuscript_field.gd`、`wreck_shoal_sites.gd` 与 19 个 `tavern_*.gd`），22:28:52 新增 6 个界面脚本（`shop/shop_page.gd`、`shop/shop_menu.gd`、`rift_supply_budget.gd`、`partyMenu/puzzle_history_page.gd`、`partyMenu/equipment_preset_panel.gd`、`partyMenu/equipment_preset_compare.gd`），均在 `_exit_tree()` 中补充全局信号（`StoryManager.story_changed`、`GameState.inventory_changed` / `mode_changed` / `gold_changed`）断开清理。这些改动尚未提交。

- 截至 22:34 核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍是 `cab28a514`。已跟踪的未提交改动为 150 个文件（958 行新增、48 行删除），另有未跟踪的 `tools/audit_gen1_readiness.py`。相对 22:30 记录的 138 个文件，22:32:00 新增 `forgotten_archive.gd`、`forgotten_garden.gd`、`forgotten_harbor.gd`、`forgotten_mirror_slice.gd`、`forgotten_old_town.gd`、`forgotten_outer_gate.gd`、`istory_grove_weather.gd`、`story_map_scene.gd`、`equipment_page.gd`、`item_page.gd` 与 `party_menu.gd`；22:32:42 又新增 `twilight_environment.gd`。这些脚本在退出时断开已连接的剧情、背包或金币信号。`twilight_environment.gd` 把原先的局部刷新回调保存下来，退出时再断开。这些改动尚未提交。

- **22:35** 提交 `8ed4549e`「在独立手札加入叠蜡间试折与错折展开检查」，新增 `tools/exploration_0102/fold_practice.gd`。文档记录：林间地图选叠蜡间按 B，方向键或点击选外边往里折，Z 展开，E 试合，R 重来。沿用正式折布规则，练习副本将蜡点转为整数，避免小数挤出圆点。无头和 Metal 480×520 验证横纵禁折、尺寸相同但点数不符、展开纠错、六折试合与重置。复核四格整数样板截图，三地试炼 9/9。下一步写明核对接字巷两条接字路径和中途换路条件。
- 22:34:56 桌面修订了未提交的 `docs/PROJECT_SCHEDULE.md`：2027-01-02 Antigravity 批量开发一行由 Batch 1–11 改为 Batch 1–32，并补记商店、亡灵之城、见闻面板音效，以及 `story_map_scene`、`party_menu` 等信号清理和 `tools/audit_gen1_readiness.py`。该文件校验和由 `284e1b2a95582b8d7d3ccce63635fdaa0f58bf34330a9133615ba31faaac70c1` 变为 `a27e0cc7ebe46453c0fa9f5100ba94e6d205de5f931e374de370aba96f1be35f`。此时已跟踪的未提交改动仍为 150 个文件（958 行新增、48 行删除）。

- **22:38** 提交 `0729d7b1`「在独立手札加入接字巷双路线练习和七处回访」，新增 `tools/exploration_0102/word_practice.gd`。文档记录：林间地图选接字巷按 B，按 1–7 或点选人物与招牌，E 确认，R 重来。沿用正式事件页，展示接词记录，途中可找雨禾换路。两条路线均能选两种结局并查看七处回访。无头与 Metal 480×520 验证提前到灯架、四处换路、四种路线与结局组合、七处回访和重置。核对起始、接到灯、花灯回访截图。三地试炼 9/9。文档写明五份 wayside 数据合计 21 处已覆盖。下一步写明核对全表的入口、返程及接取提示与源数据是否一致，补齐独立手札的使用说明。
- 22:38:02 桌面又修改 `gdscripts/systems/sq10_ancient_seal_service.gd`，在结束会话时断开已连接的剧情、模式和退出信号。此时已跟踪的未提交改动为 151 个文件（972 行新增、48 行删除），另有未跟踪的 `tools/audit_gen1_readiness.py`。

- **22:41** 提交 `bb24f4dd7`「核对独立手札全表路线与接取点并补充操作说明」，新增只读校验脚本 `tools/exploration_0102/check_routes.py`，核对五份数据与 21 处正式地图的门槛、地点配对、坐标格式、90 个点位与 27 个接取点，全表通过并以内存替换模拟错误门槛与错误接取点均被拦截。`docs/EXPLORATION_0102.md` 开头补充「第一次使用」5 步操作说明、进场与返程坐标及「验证」命令说明。未改游戏及手札运行代码。
- 截至 22:41 核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍是 `cab28a514`，已跟踪未提交改动增至 151 个文件（972 行新增、48 行删除），加上未跟踪的 `tools/audit_gen1_readiness.py` 合计 152 项。相对 22:31 的 138 个已跟踪文件，22:32:00 新增 11 处地图与队伍菜单脚本（`forgotten_archive.gd`、`forgotten_garden.gd`、`forgotten_harbor.gd`、`forgotten_mirror_slice.gd`、`forgotten_old_town.gd`、`forgotten_outer_gate.gd`、`istory_grove_weather.gd`、`story_map_scene.gd` 及 `partyMenu/` 下 `equipment_page.gd`、`item_page.gd`、`party_menu.gd`），22:32:42 新增 `twilight_environment.gd`，22:38:02 新增 `gdscripts/systems/sq10_ancient_seal_service.gd`（补充 `_disconnect_globals()` 清理全局信号）；同时 `docs/PROJECT_SCHEDULE.md` 于 22:34:56 更新 Antigravity 批量开发排期行至 Batch 1–32（本源文档库已同步该文件原文）。
- **22:44** 提交 `8f2b4f1a8`「在独立手札标出支线进场位置和各点相对方位」。从正式 spawn 读取脚点，按相同比例绘制青色进场标记，90 个点位详情补充相对进场处的坐标差，保留原编号与焦点。路线对照、无头及 Metal 480×520 通过，21 张图逐一检查进场标记间距与南口方位，核对接字巷、听风棚、平底船坞截图，三地试炼 9/9。
- **22:47** 提交 `eeb8f698d`「按正式剧情顺序在独立手札中跨组查找探索地点」，新增 `tools/exploration_0102/chapter_index.gd`。地图按 C 按正式剧情表中的章节与任务顺序查找 21 处支线，同一任务下沿用地图顺序，支持滚动、上下键、Home、End 和点击跳转，Esc 恢复原路线页；只展示开放条件，不读取存档。全表对照、无头与 Metal 480×520 通过，验证跨组跳转、首尾可见、原页恢复与三地试炼 9/9。
- **22:49** 提交 `026f1feb7`「为独立手札章节目录加入键鼠翻章和边界检查」。目录增加选中章节名、上一章和下一章按钮，支持 Page Up、Page Down，相邻章节按剧情表中有支线的章节分组（同章多个开放任务只占一组）。无头与 Metal 480×520 逐一检查 11 组章标题和首个地点均在可视区，验证同章第二节点往返、首尾禁用、原页恢复与三地试炼 9/9，核对序章、第 3–4 章和第 26–28 章截图。截至 22:50 核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍为 `cab28a514`，未提交改动仍为 152 项，`docs/PROJECT_SCHEDULE.md` 无新增变动。
- **22:53** 提交 `9221561a4`「保留独立手札回访与练习返回时的路线页和点位焦点」。文档记录：复现接字巷从入口页查看回访后退回点位页。区分焦点恢复与主动选点，章节、回访和练习返回时保留原路线页、按钮文字和点位。主动点击或按数字键仍可查看该点。无头与 Metal 480×520 通过 21 地回访、18 处练习各三页共 117 次键盘返回，另测接字巷鼠标往返与再次点击原点位。章节目录和三地试炼 9/9 通过。
- **22:55** 提交 `975a0af43`「让章节目录的确认键响应当前焦点按钮」。文档记录：复现 Shift+Tab 移到下一章后按回车误跳地点。移除目录对回车和空格的统一拦截，改由当前焦点按钮响应，保留方向键选行与翻章快捷键。无头与 Metal 480×520 通过完整按下和松开事件，覆盖 Shift+Tab 翻章、Tab 后空格返回地图、回车返回试炼与选中地点。原有章节跳转、三地试炼 9/9 通过。下一步写明检查拓叶庭、收露台、叠蜡间在操作按钮获得焦点后，确认键会否误触刻墨、发射或试合，保留 E 的玩法快捷键。
- **23:00** 提交 `e7fed396e`「区分三处练习的画板与按钮确认并恢复右键标记焦点」。文档记录：复现聚焦试印后回车误刻墨。拓叶庭、收露台和叠蜡间的回车、空格现按当前焦点确认，方向键与 E 可切回画板。拓叶庭还会跳过禁用的撤回按钮，右键打叉后恢复画板焦点。无头和 Metal 480×520 验证 Tab 选择试印、减力、折上边及按键松开，右键标记和原画板操作均通过，三地试炼 9/9。下一步写明核对独立手札其余练习中禁用控件的 Tab 焦点，避免误停和重复操作。
- **23:02** 提交 `fd550d5b8`「让独立手札键盘导航跳过禁用按钮并验证十八处练习」。文档记录：复现补伞院无记录时 Tab 仍会选中取下。按 Tab 或 Shift+Tab 时跳过连续禁用按钮，撤回或重置后按当前可用状态导航。无头和 Metal 480×520 通过全部 18 处练习的可见按钮双向循环、分伞撤回前后顺序、章节目录确认与三地试炼 9/9。下一步写明核对刚进入练习时首个 Tab 是否能直接到达练习操作区。
- **23:05** 提交 `d60486f7f`「让键鼠打开手札练习后的首次 Tab 进入操作区」（2027-01-02 23:04:51 +0800）。文档 23:05 记录：复现接字巷按 B 进入后首次 Tab 落到地图导航。现在从练习区开始导航，保留船坞默认提议和三处画板的原始焦点。无头和 Metal 480×520 验证 18 处练习经 B 键和鼠标两种入口共 36 次首次 Tab，双向循环、确认键与三地试炼 9/9 均通过。下一步写明核对 18 处独立练习各自的成功条件，解决跨地点查看时分不清本次已练完哪些地点的问题。只在手札进程内标记，不写存档。
- **23:08** 桌面 `antigravity/starlight-academy-20261215` 提交 `a7a364c62`「feat(gen1): complete 2027-01-02 audio/skin/reduce_flash polish, fix necropolis P0 parse error, eliminate 100+ signal leaks, and add readiness gate」（2027-01-02 23:08:45 +0800）。相对 `cab28a514` 共 182 个文件，1648 行新增、53 行删除，其中 28 个是新增的战斗或魔法 MP3 `.import`，并新增 `tools/audit_gen1_readiness.py`。`docs/PROJECT_SCHEDULE.md` 把原先 Batch 1–32 的排期行改为 Batch 1–43，校验和现为 `560fab9e99ec00794d8864fe660f2cbeb47984f1fdb55503dac9ab930726c77b`。提交之后仍有 `json/equipment/equipment.json` 与 `json/item/item.json` 未提交，只是部分行首空格改成制表符，解析后语义相同。`configs/` 与 `player_manual.json` 无变化。
- 截至本次核对，桌面 `antigravity/starlight-academy-20261215` 的 HEAD 仍是 `cab28a514`。已跟踪未提交改动为 153 个文件（23:01 北京时间核对：979 行新增、53 行删除），加上未跟踪的 `tools/audit_gen1_readiness.py` 合计 154 项。相对此前 151 个已跟踪文件，新增 `gdscripts/core/ui/classic_window.gd`：非中性样式的上下渐变色和银边改为通过 `SKIN.resolve_color` 读取 `BG_PANEL_SELECTED`、`BG_PANEL_DARK` 与 `BORDER_GOLD`，并保留原来的默认色。随后 22:58:48 又修改 `gdscripts/scene/ui/mainMenu/main_menu_panels.gd`：退出确认卡片的底色和描边改为通过皮肤系统读取 `BG_PANEL_DARK` 与 `BORDER_GOLD`，并保留原来的默认色。`docs/PROJECT_SCHEDULE.md` 校验和仍为 `a27e0cc7ebe46453c0fa9f5100ba94e6d205de5f931e374de370aba96f1be35f`。`configs/` 与 `json/static/scene/ui/player_manual.json` 无变化。






## 三、Antigravity 最新进展

- 桌面当前分支 `antigravity/starlight-academy-20261215`，顶端 `cab28a514`（2026-12-31 09:22:37 +0800）：「chore(sync): integrate 2026-12-30 Gen-1 code, Codex 00-32 fixes, QoL/i18n/UI polish, and docs (exclude heavy PNG blobs & test scripts)」。
- 2026-12-30 的整合波次记录在 `docs/ANTIGRAVITY_TO_CODEX_HANDOFF_2026-12-30.md`：上午 Waves 1–16（UI 皮肤、F9/F12 改键、退出泄漏清理、三语对齐、无损 PNG 优化等），下午段 Waves 17–25（AF1–AF10，分支 `antigravity/afternoon-20261230`，工具单测、皮肤/防闪烁/信号清理）。交接台账记载下午段无损 PNG 压缩 62,103,085 字节（约 62.10 MB），全天累计 90,660,866 字节（约 90.66 MB）。
- 截至 21:29 核对，桌面工作区共有 57 个尚未提交的改动文件（515 行新增、40 行删除），包括 27 个 `gdscripts/scene/ui/**/*.gd` 界面脚本（前 9 个接入 UI 皮肤配色、菜单音效与防闪烁，后续 13 个补充 `_exit_tree()` 信号断开清理，`mini_bgm_capsule.gd` 改为复制音频副本启用循环并将音量对齐至 `-7.0 dB`）、23 个 `gdscripts/scene/world/*.gd` 世界探索脚本（新增 `_exit_tree()` 断开 `StoryManager.story_changed` 等信号清理）、2 个战斗脚本（`djinn_battle.gd` 与 `battle_scene_actions.gd`，补充合体领悟升级音效及炼金调合音效）、`gdscripts/autoload/audio_manager.gd`（补充 `mix_`/`fusion_`/`tech_`/`blue_` 前缀魔法音效分发）、`json/maps/exploration_audio.json`（探索音频映射补充，+45 行）以及 `docs/PROJECT_SCHEDULE.md` 追加的 2027-01-02 Codex 世界探索独立开发一行。`docs/EXPLORATION_0102.md` 写明 cave_station_panel、djinn_panel、dungeon_step_panel 是「桌面正在改」的文件，Codex 侧避开它们。 21:26 又改了 abyss_trade_style.gd，默认金色描边、正文色和面板底色、边框色改为读取皮肤色。21:29 又改了 field_workbench.gd 与 save_diagnostics_panel.gd：工作台补制作相关音效并在退出时断开库存变化信号；存档诊断面板增加探索音频覆盖检查。这些改动尚未提交，因此没有提交号。

- 21:13 之后桌面又有未提交改动。`gdscripts/autoload/audio_manager.gd`（21:17:09）为 `mix_`、`fusion_`、`tech_`、`blue_` 前缀分别分发炼金调合、合体技、职业特技和青魔法音效。`gdscripts/scene/battle/battleScene/battle_scene_actions.gd`（21:17:09）在合体领悟闪光时，非无头且存在 `play_level_up` 时播放升级音效；炼金调合成功且非无头时播放 `bubble_replenish.mp3`。`gdscripts/scene/ui/mini_bgm_capsule.gd`（21:20:38）复制独立音频副本后，对 MP3 或 Ogg 启用循环，播放音量由 -2.0 改为 -7.0，注释写明不改动导入共享资源，音量与探索 BGM 基准对齐。21:23:07 又改了 academy_ui_theme.gd、soundtrack_jukebox_panel.gd、qol_v1_fireworks_festival_panel.gd 和 qol_v1_soundtrack_mood_panel.gd：播放前复制独立音频副本，并对 MP3 或 Ogg 启用循环。21:26:08 又改了 abyss_trade_style.gd：金色描边、正文色，以及默认面板底色和边框色改为通过 UiSkinThemeSystem.resolve_color 读取皮肤色。21:29:06 又改了 field_workbench.gd 与 save_diagnostics_panel.gd：工作台补制作相关音效并在退出时断开库存变化信号；存档诊断面板增加探索音频覆盖检查。这些改动尚未提交，也没有附带验证记录。

- 21:32 桌面 docs/PROJECT_SCHEDULE.md 新增未提交排期行「一 · 批量开发（01-02～01-04 视听接入与 01-05～01-08 功能收口）」，负责人为 Antigravity。

- 截至 21:33 核对，桌面工作区共有 57 个尚未提交的改动文件（516 行新增、40 行删除），涵盖：28 个 `gdscripts/scene/ui/**/*.gd` 界面脚本（皮肤配色、菜单音效、防闪烁、`_exit_tree()` 信号清理、5 处 BGM 复制独立音频副本并启用 `.loop = true`，以及 `save_diagnostics_panel.gd` 新增 `exploration_audio.json` 探针校验方案/专属地图/地貌覆盖数）、23 个 `gdscripts/scene/world/*.gd` 世界探索脚本（退出信号断开清理）、2 个战斗脚本（`djinn_battle.gd` 与 `battle_scene_actions.gd`）、`gdscripts/autoload/audio_manager.gd`（`mix_`/`fusion_`/`tech_`/`blue_` 前缀魔法音效分发）、`json/maps/exploration_audio.json`（新增 40 张专属地图与 `forest`/`house`/`stone` 3 类地貌）以及 `docs/PROJECT_SCHEDULE.md`。
- 截至 21:42 核对，桌面工作区未提交改动增至 61 个文件（539 行新增、41 行删除，HEAD 仍为 `cab28a514`）：在 21:33 记录的 57 个文件基础上，21:34–21:38 新增 4 个界面脚本改动——`gdscripts/scene/ui/shop/sale_recovery.gd`（报价过期或兑换失败播不可用音效、赎回成功播存档点音效）、`gdscripts/scene/ui/shop/shop_order_review.gd`（清单失效播不可用音效、清空/撤销切换播确认音效）、`gdscripts/scene/ui/necropolis_camp.gd`（调排/选道具/恢复操作补确认、恢复或不可用音效）与 `gdscripts/scene/ui/necropolis_watch.gd`（`EFFECTS` 由 `const` 改为静态属性读取 `Undead.EFFECTS`）；此时 `gdscripts/scene/ui/**/*.gd` 合计 33 个、`gdscripts/scene/world/*.gd` 23 个、`gdscripts/scene/battle/**/*.gd` 2 个，其余 3 个为 `audio_manager.gd`、`exploration_audio.json` 与 `docs/PROJECT_SCHEDULE.md`。上述改动仍未提交。
- 截至 21:53 核对，桌面工作区未提交改动增至 69 个文件（590 行新增、43 行删除），在 21:42 的 61 个文件基础上新增 8 个界面脚本的音效接入：`gdscripts/scene/ui/carwen_lantern_panel.gd`、`gdscripts/scene/ui/fengdu_panel.gd`、`gdscripts/scene/ui/necropolis_remedies.gd`、`gdscripts/scene/ui/necropolis_riddle.gd`、`gdscripts/scene/ui/surgate_voice_case.gd`、`gdscripts/scene/ui/wayside_journeys_panel.gd`、`gdscripts/scene/ui/wayside_stories_panel.gd` 与 `gdscripts/scene/ui/wayside_workshop_panel.gd`（非无头环境按成败、进战、净化、翻页/解谜补齐 `AudioManager` 音效）；`docs/PROJECT_SCHEDULE.md` 内容与 21:32 保持一致，上述桌面改动均尚未提交。
- `docs/PROJECT_SCHEDULE.md` 末尾已新增 2027-01-02 Antigravity 批量开发（Batch 1–11）与 Codex 世界探索独立开发两行排期记录。Antigravity 排期行记录已通过 `audit_exploration_audio_coverage.py`（`profiles=22 map_profiles=113 theme_profiles=47 loudness=219 errors=0`）、`audit_title_and_release_gates.gd`（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、全仓静态总检（634 `FLAG_KEY` 0 冲突、3,799 JSON 0 错、17,575 `res://` 0 游戏断链、三语 374/374/374 对齐）及多轮 Godot 4.6.3 无头编译验证；桌面改动尚未提交，待真机窗口试听与后续定时收尾。`docs/EXPLORATION_0102.md` 写明 `cave_station_panel`、`djinn_panel`、`dungeon_step_panel` 是「桌面正在改」的文件，Codex 侧避开它们。

- 源文档 `docs/EXPLORATION_0102.md` 在上次收录时已包含 21:44 补翼棚缝补练习记录。对应提交是 `ac15121ea`（21:43:51）。其后提交 `05728a680`（21:46）在存色室增加独立比色练习，提交 `ece3c0eef`（21:49）为芦影汀增加独立取景练习，提交 `531984106`（21:52:58）在独立手札加入西风围场赶驹练习。芦影汀按 B 打开取景练习，方向键或按钮平移，5 变焦，6 / E 落笔，R 重来。练习完成不触发剧情。文档记录无头和 Metal 480×520 验证三档四向停边、木桩相切与侵入一个像素。十二地及九关回归通过。
- 提交 `e21ccaa7e`（21:55:51）在补伞院加入独立分伞练习。文档 21:56 记录：补伞院地图按 B 练习分伞，显示纸檐、葵帽的两份记录和四张领伞条。按 1–4 或点原图挑伞，E 核对，Z 从末尾取下，R 重来。用正式 `wayside_games.gd` 的 mismatch 和 undo，首个错配的条子与伞同时标亮，不触发剧情。按两份记录独立核对 24 种排列，只有一种完全正确。无头及 Metal 480×520 通过首次错配、重复挂伞、提前核对、鼠标撤回和完成锁定。十二地与九关回归通过。
- 提交 `bfadae214`（21:59:03）为影偶台加入三幕走灯练习。文档 21:59 记录：影偶台地图按 B 打开走灯练习。1 / E 定影，2 切连续与逐格，3 前进，R 重来。使用原小鼠、纸狗贴图和正式 tick / advance_lamp；照空保留已演幕次，末幕停灯，不接正式剧情。无头与 Metal 480×520 验证三幕 0.46 / 0.37 / 0.31 秒间隔、折返、手动暂停、落空、末幕锁定、重来、大帧只进一格。十二地及九关回归通过。下一步写明核对涌泉坳推石玩法。
- 提交 `e5562ce64`（22:02:04）在独立手札加入涌泉坳推石练习。文档 22:02 记录：涌泉坳按 B 进入推石练习，使用正式棋面与 walk、covered、undo。方向键或按钮移动，Z 退一步，R 重来。区分岩壁与连推阻挡，涉水、压稳分别标记，完成仍可撤回。无头与 Metal 480×520 通过墙面阻挡、禁止连推、石头移开后涉水与恢复泉眼、双泉覆盖、完成锁定与撤回。键鼠混合走通 11 步再逐步还原初始棋面。十二地及九关回归通过。下一步写明核对轮休室取筹玩法。
- 提交 `f60d2ab1a`（22:04:48）加入轮休室取筹练习。文档 22:05 记录：轮休室按 B 练习取筹。数字 1–4 或点按钮取左一、左二、右一、右二；R 重新交班。直接复用正式 take 和 remaining。两盘显示筹数，逐回合列出双方拿法与剩余数量，玩家取末筹时明确标出铜勺未取。从左四右五独立枚举铜勺策略下的 39 条终局路径，3 条玩家胜、36 条负。无头和 Metal 480×520 对照验证路径数、非法取筹、应手数量、双方终局、重来和鼠标完成。文档写明四处街巷练习已覆盖。
- 桌面另有未跟踪文件 `tools/audit_gen1_readiness.py`（22:05:03），说明为一键静态门禁，会调用探索音频覆盖检查并核对 FLAG_KEY 唯一性等。该文件尚未提交，也没有附带运行结果。
- 截至本次核对，桌面工作区未提交改动增至 76 个文件（621 行新增、44 行删除），HEAD 仍是 `cab28a514`。相对 74 个文件，新增 `settings_frame_rate.gd` 与 `wild_journal.gd`。前者在退出时断开帧率范围变化信号，后者在答对时播放增益音效、答错时播放不可用音效、练习完成时播放升级音效。这些改动尚未提交。
- 截至本次核对，桌面工作区未提交改动增至 74 个文件（608 行新增、43 行删除），HEAD 仍是 `cab28a514`。相对上次记录的 69 个文件，新增 `map_pin_editor.gd`、`memorist_allocation_page.gd`、`fat_chocobo_vault_page.gd`、`achievement_shelf.gd` 与 `travel_journal_settings.gd`，为地图标记、记忆点分配、陆行鸟仓库、成就架和旅途手记设置补了确认、取消、存档点、增益或菜单点击音效。这些改动尚未提交。
- 截至 21:53 核对，桌面工作区未提交改动为 69 个文件（590 行新增、43 行删除），HEAD 仍是 `cab28a514`。相对 21:42 记录的 61 个文件，新增 `carwen_lantern_panel.gd`、`necropolis_remedies.gd`、`necropolis_riddle.gd`、`fengdu_panel.gd`、`surgate_voice_case.gd`、`wayside_journeys_panel.gd`、`wayside_stories_panel.gd` 与 `wayside_workshop_panel.gd`。
- 截至 22:05 核对，桌面工作区已跟踪未提交改动增至 76 个文件（621 行新增、44 行删除，HEAD 仍为 `cab28a514`），另新增 1 个未跟踪静态门禁脚本 `tools/audit_gen1_readiness.py`（4,004 字节）。相对 21:53 的 69 个文件，21:56–22:01 新增 7 个队伍菜单脚本改动：`gdscripts/scene/ui/partyMenu/map_pin_editor.gd`（标记追踪切换与增删补确认/取消/存档点音效）、`gdscripts/scene/ui/partyMenu/memorist_allocation_page.gd`（重置与应用点数补取消/增益音效）、`gdscripts/scene/ui/partyMenu/fat_chocobo_vault_page.gd`（存量变动/容量不足与存取成功补不可用/存档点音效）、`gdscripts/scene/ui/partyMenu/achievement_shelf.gd`（切页补菜单点击音效）、`gdscripts/scene/ui/partyMenu/travel_journal_settings.gd`（法术绑定变更与战后补给规划补存档点/确认音效）、`gdscripts/scene/ui/partyMenu/settings_frame_rate.gd`（新增 `_exit_tree()` 断开 `frame_rate_display.range_changed` 信号）与 `gdscripts/scene/ui/partyMenu/wild_journal.gd`（五境辨影答题正误及通关补增益/不可用/升级音效）。上述桌面改动均尚未提交。

- 截至 22:19 核对，桌面工作区已跟踪未提交改动增至 92 个文件（781 行新增、45 行删除，HEAD 仍为 `cab28a514`），加上未跟踪的 `tools/audit_gen1_readiness.py` 合计 93 项。近 15 分钟新增改动集中在 `gdscripts/scene/map/` 2 处（`forgotten_epilogue.gd`、`wildway_hunt.gd`）与 `gdscripts/scene/world/` 11 处（`capital_sw_gate_visit.gd`、`capo_fisher_visit.gd`、`deist_village_route.gd`、`earth_altar_visit.gd`、`ember_spire_visit.gd`、`factory_west_gate_visit.gd`、`fuga_stage_visit.gd`、`gardenia_visit.gd`、`isle_shrine_route.gd`、`liene_gate_visit.gd`、`tide_lamp_route.gd`），主要在 `_exit_tree()` 中断开视口尺寸、故事或场景变化等全局信号；`docs/PROJECT_SCHEDULE.md` 内容与此前一致，上述改动均尚未提交。

## 四、此前网站尚未收录的 Codex / Antigravity 文档

核对方法：在网站仓库 `origin/main`（`f5044e390`）的 `public/`、`src/`、`tools/` 中查找每个源文档的文件名。网站的「最新更新」和「一代进度」页面曾引用部分文件名作为依据，但源文档全文此前没有在网站上提供阅览。本次已将下列文档全文收录进源文档库：

| 源文档 | 内容 | 此前网站是否出现过文件名 |
|---|---|---|
| `docs/DEVELOPMENT_2026-12-14.md` | 12 月 14 日游戏开发；11:12 起按用户要求与 Antigravity 分工 | 否 |
| `docs/CODEX_2026-12-15.md` | Codex 12 月 15 日开发记录（世界探索、城镇与洞窟分批） | 否 |
| `docs/CODEX_2026-12-16.md` | Codex 12 月 16 日基础版开发 | 否 |
| `docs/NECROPOLIS_2026-12-16.md` | 亡灵之城开发记录（分支 `codex/necropolis-20261216`） | 否 |
| `docs/PLAYTHROUGH_2026-12-13.md` | 12 月 13 日可玩路线与验收记录 | 否 |
| `docs/EXPLORATION_0102.md` | 旅途手札 · 三地试炼（2027-01-02 Codex） | 否 |
| `docs/ANTIGRAVITY_TO_CODEX_HANDOFF_2026-12-30.md` | Antigravity → Codex 交接台账（2026-12-30） | 是（仅引用） |
| `docs/GEN1_1231_PROGRESS.md` | 一代1231 分组核对与接续 | 是（仅引用） |
| `docs/PROJECT_SCHEDULE.md` | 游戏开发总排期与需求记录（Codex 与 Antigravity 共用） | 是（仅引用） |
| `docs/V1_TO_V2_SCOPE_CUT_AND_HANDOFF_2026-12-23.md` | 一代转二代范围裁剪与交接 | 是（仅引用） |
| `docs/PLAYER_EXPERIENCE_AUDIT_2026-12-27.md` | 玩家体验排查 | 是（仅引用） |
| `AGENTS.md` | 项目约束、共享排期与 git 发布规则 | 是（仅开发数据工坊工具引用） |

## 五、docs/ 其余历史文档

游戏仓库 `docs/` 下共 162 份 Markdown（含 2027-01-02 新增的 `docs/EXPLORATION_0102.md`），另有根目录 `AGENTS.md`。按文件名核对，其中多数此前未在网站出现。本次全部按原文收录到源文档库，包括静态场景说明、路线说明、支线实现记录、功能分配记录、遗忘篇三卷等。每份文档在源文档库列表中标注「此前网站未引用」或「此前网站已引用文件名」。

说明：源文档中指向游戏仓库其他目录（如 `../gdscripts/`、`../news-world/`、`verification/`）的相对链接，目标文件不在本次收录范围内，页面上保留文字但不跳转；`docs/` 内部的 Markdown 互链和 `diagrams/` 图示可以正常打开。
