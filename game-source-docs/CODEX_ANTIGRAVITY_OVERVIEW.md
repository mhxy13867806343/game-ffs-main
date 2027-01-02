# Codex 与 Google Antigravity 开发文档总览（截至 2027-01-02 21:33 上海时间）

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
| 最新提交 | `4672a1899`，2027-01-02 21:31:58 +0800，「在独立手札接入四处街巷支线的路线与回访查询」 |
| 基线 | `cab28a514`（桌面当前分支 `antigravity/starlight-academy-20261215` 的顶端） |
| 改动文件 | 新增 `docs/EXPLORATION_0102.md`、`tools/exploration_0102/challenge.gd`、`tools/exploration_0102/run.sh`、`tools/exploration_0102/site_map.gd`、`tools/exploration_0102/kiln_check.gd`、`tools/exploration_0102/survey_check.gd`、`tools/exploration_0102/water_check.gd`、`tools/exploration_0102/water_hint.gd`；`docs/PROJECT_SCHEDULE.md` 末尾追加 1 行 |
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

运行方式（原文）：在独立工作树根目录运行 `tools/exploration_0102/run.sh`，可通过 GODOT 指定 Godot 4.6.3。启动时临时复制正式试算规则和工作坊配置，退出后移除临时项目。鼠标点选，按各关目标提交。练习不读取存档，不发放正式奖励。

## 三、Antigravity 最新进展

- 桌面当前分支 `antigravity/starlight-academy-20261215`，顶端 `cab28a514`（2026-12-31 09:22:37 +0800）：「chore(sync): integrate 2026-12-30 Gen-1 code, Codex 00-32 fixes, QoL/i18n/UI polish, and docs (exclude heavy PNG blobs & test scripts)」。
- 2026-12-30 的整合波次记录在 `docs/ANTIGRAVITY_TO_CODEX_HANDOFF_2026-12-30.md`：上午 Waves 1–16（UI 皮肤、F9/F12 改键、退出泄漏清理、三语对齐、无损 PNG 优化等），下午段 Waves 17–25（AF1–AF10，分支 `antigravity/afternoon-20261230`，工具单测、皮肤/防闪烁/信号清理）。交接台账记载下午段无损 PNG 压缩 62,103,085 字节（约 62.10 MB），全天累计 90,660,866 字节（约 90.66 MB）。
- 截至 21:29 核对，桌面工作区共有 57 个尚未提交的改动文件（515 行新增、40 行删除），包括 27 个 `gdscripts/scene/ui/**/*.gd` 界面脚本（前 9 个接入 UI 皮肤配色、菜单音效与防闪烁，后续 13 个补充 `_exit_tree()` 信号断开清理，`mini_bgm_capsule.gd` 改为复制音频副本启用循环并将音量对齐至 `-7.0 dB`）、23 个 `gdscripts/scene/world/*.gd` 世界探索脚本（新增 `_exit_tree()` 断开 `StoryManager.story_changed` 等信号清理）、2 个战斗脚本（`djinn_battle.gd` 与 `battle_scene_actions.gd`，补充合体领悟升级音效及炼金调合音效）、`gdscripts/autoload/audio_manager.gd`（补充 `mix_`/`fusion_`/`tech_`/`blue_` 前缀魔法音效分发）、`json/maps/exploration_audio.json`（探索音频映射补充，+45 行）以及 `docs/PROJECT_SCHEDULE.md` 追加的 2027-01-02 Codex 世界探索独立开发一行。`docs/EXPLORATION_0102.md` 写明 cave_station_panel、djinn_panel、dungeon_step_panel 是「桌面正在改」的文件，Codex 侧避开它们。 21:26 又改了 abyss_trade_style.gd，默认金色描边、正文色和面板底色、边框色改为读取皮肤色。21:29 又改了 field_workbench.gd 与 save_diagnostics_panel.gd：工作台补制作相关音效并在退出时断开库存变化信号；存档诊断面板增加探索音频覆盖检查。这些改动尚未提交，因此没有提交号。

- 21:13 之后桌面又有未提交改动。`gdscripts/autoload/audio_manager.gd`（21:17:09）为 `mix_`、`fusion_`、`tech_`、`blue_` 前缀分别分发炼金调合、合体技、职业特技和青魔法音效。`gdscripts/scene/battle/battleScene/battle_scene_actions.gd`（21:17:09）在合体领悟闪光时，非无头且存在 `play_level_up` 时播放升级音效；炼金调合成功且非无头时播放 `bubble_replenish.mp3`。`gdscripts/scene/ui/mini_bgm_capsule.gd`（21:20:38）复制独立音频副本后，对 MP3 或 Ogg 启用循环，播放音量由 -2.0 改为 -7.0，注释写明不改动导入共享资源，音量与探索 BGM 基准对齐。21:23:07 又改了 academy_ui_theme.gd、soundtrack_jukebox_panel.gd、qol_v1_fireworks_festival_panel.gd 和 qol_v1_soundtrack_mood_panel.gd：播放前复制独立音频副本，并对 MP3 或 Ogg 启用循环。21:26:08 又改了 abyss_trade_style.gd：金色描边、正文色，以及默认面板底色和边框色改为通过 UiSkinThemeSystem.resolve_color 读取皮肤色。21:29:06 又改了 field_workbench.gd 与 save_diagnostics_panel.gd：工作台补制作相关音效并在退出时断开库存变化信号；存档诊断面板增加探索音频覆盖检查。这些改动尚未提交，也没有附带验证记录。

- 21:32 桌面 docs/PROJECT_SCHEDULE.md 新增未提交排期行「一 · 批量开发（01-02～01-04 视听接入与 01-05～01-08 功能收口）」，负责人为 Antigravity。

- 截至 21:33 核对，桌面工作区共有 57 个尚未提交的改动文件（516 行新增、40 行删除），涵盖：28 个 `gdscripts/scene/ui/**/*.gd` 界面脚本（皮肤配色、菜单音效、防闪烁、`_exit_tree()` 信号清理、5 处 BGM 复制独立音频副本并启用 `.loop = true`，以及 `save_diagnostics_panel.gd` 新增 `exploration_audio.json` 探针校验方案/专属地图/地貌覆盖数）、23 个 `gdscripts/scene/world/*.gd` 世界探索脚本（退出信号断开清理）、2 个战斗脚本（`djinn_battle.gd` 与 `battle_scene_actions.gd`）、`gdscripts/autoload/audio_manager.gd`（`mix_`/`fusion_`/`tech_`/`blue_` 前缀魔法音效分发）、`json/maps/exploration_audio.json`（新增 40 张专属地图与 `forest`/`house`/`stone` 3 类地貌）以及 `docs/PROJECT_SCHEDULE.md`。
- `docs/PROJECT_SCHEDULE.md` 末尾已新增 2027-01-02 Antigravity 批量开发（Batch 1–11）与 Codex 世界探索独立开发两行排期记录。Antigravity 排期行记录已通过 `audit_exploration_audio_coverage.py`（`profiles=22 map_profiles=113 theme_profiles=47 loudness=219 errors=0`）、`audit_title_and_release_gates.gd`（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、全仓静态总检（634 `FLAG_KEY` 0 冲突、3,799 JSON 0 错、17,575 `res://` 0 游戏断链、三语 374/374/374 对齐）及多轮 Godot 4.6.3 无头编译验证；桌面改动尚未提交，待真机窗口试听与后续定时收尾。`docs/EXPLORATION_0102.md` 写明 `cave_station_panel`、`djinn_panel`、`dungeon_step_panel` 是「桌面正在改」的文件，Codex 侧避开它们。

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
