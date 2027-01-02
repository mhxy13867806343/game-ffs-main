# Antigravity → Codex 交接台账（2026-12-30）

> 分支：`antigravity/starlight-academy-20261215`（本地提交，未推送远端）
> 范围：一代桌面版（Gen-1 Desktop）12-30 整合波次，无 V2/移动端改动。

## 汇总表

| Wave | Task | Commit | 功能摘要 | 改动/新增文件 | 存档/数据契约 | 验证证据 | 待 Codex 事项 |
|---|---|---|---|---|---|---|---|
| Wave 1 | A4 · P2 | `3c035c71a` (源 `6b8c228f8`) | 修复开发期 `quick_assist` 齿轮按钮在世界探索右上角与 `MenuButton`/`HelpButton` 重叠（U19），保留 `ExplorationCornerButtons._gear_shift` 避让与标题页默认偏移，并在 `party_hub_entry.gd` `_on_ready` 补齐场景树/进程守卫 | `gdscripts/scene/ui/quick_assist_panel.gd`, `gdscripts/scene/ui/partyMenu/party_hub_entry.gd` | 无新增/变更存档键；保留 `quick_assist` dev-only 门禁 | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_a4.gd` 在 `1280x1080` 与 `960x810` 均 PASS（10px 间距、零重叠） | 合并/复核时保留右上角 HUD 避让逻辑即可，无额外阻塞 |
| Wave 2 | B2 · P1 | `6e608db3f` + `5b6d45efc` (源 `d9a9c570d` + `62480c4aa`) | `InputRebindingSystem` 新增 `qol_toggle_mini_bgm`（默认 `F9`）与 `qol_quick_screenshot`（默认 `F12`）改键、冲突互换与 `is_capturing_rebind` 捕获守卫；`QoLRuntimeController` 改用重映射动作与动态提示文案；`GamepadHintSystem.get_prompt()` 支持动态反射重映射键位并保留 `PROMPT_MAP` 回退与 `REBIND.ensure_initialized()` | `gdscripts/systems/input_rebinding_system.gd`, `gdscripts/scene/ui/input_rebinding_panel.gd`, `gdscripts/systems/gamepad_hint_system.gd`, `gdscripts/systems/qol_runtime_controller.gd` | 向后兼容 `user://input_bindings.cfg`（12 项动作目录，保留 F9/F12 默认值） | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_b2.gd` PASS（12 动作目录、F9/F12 冲突互换、`GamepadHintSystem.get_prompt()` 动态同步与回退、`is_capturing_rebind` 捕获守卫、`reset_all` 还原） | 合并/复核时保留 `is_capturing_rebind` 守卫与 `user://input_bindings.cfg` 兼容 |
| Wave 3 | B1 · P1 | `3529542a8` (源 `7f2048e12`) | `TitleGrandAtlasPanel` 全量接入 `UiSkinThemeSystem` 动态皮肤样式（按钮四态、背景、舞台与信息/VFX/魔物卡片及 `_refresh_skin_styles` 安全回退）；`DialogueBlipSystem` 新增 `CHARACTER_VOICE_MAP` 与 `infer_profile_for_character()` 将全部 34 名一代角色精准映射至 15 套声线配置，资料馆 `_infer_char_voice()` 统一委托调用 | `gdscripts/scene/ui/mainMenu/title_grand_atlas_panel.gd`, `gdscripts/systems/dialogue_blip_system.gd` | 保留既有 15 套 `VOICE_PROFILES` ID 与全部公开 API，无新增存档键 | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_b1.gd` PASS（34 名角色 100% 覆盖 15/15 声线、关键字回退与皮肤切换动态刷新均通过） | 合并/复核时保留 `CHARACTER_VOICE_MAP` 与 `UiSkinThemeSystem` 刷新逻辑 |
| Wave 3 | B3 · P2 | `e8dea07b5` (源 `725b901fe`) | `MiniBgmCapsule` 与 `RuntimeInspectorHud` 接入 `UiSkinThemeSystem` 动态面板/边框/文本/按钮/帧率折线配色（保留默认回退与实时切肤同步），并为 `MiniBgmCapsule` 胶囊按钮补齐 `AudioManager` 确认与悬停 UI SFX | `gdscripts/scene/ui/mini_bgm_capsule.gd`, `gdscripts/scene/ui/runtime_inspector_hud.gd` | 无新增/变更存档键；保留既有截图隐藏恢复与偏好行为 | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_b3.gd` PASS（切肤动态刷新、回退默认色与无头安全 UI SFX 校验通过） | 合并/复核时保留浮窗皮肤监听与无头 SFX 守卫 |
| Wave 3 | B4 · P2 | `f5dadde41` (源 `5fdfd3d3f`) | 整合发行门禁与 QoL/存档体检工具链：`audit_title_and_release_gates.gd` 新增 7 个新世代 QoL/资料馆/皮肤/改键/截图/随身听/监视浮标面板加载与语法检查；新增 `tools/audit_qol_and_save_gates.py` 整合全仓 `FLAG_KEY` 唯一性、三语 PO 键对齐、JSON 语法与 `res://` 引用核验 | `tools/audit_title_and_release_gates.gd`, `tools/audit_qol_and_save_gates.py` | 只读审计工具，零游戏代码与存档改动 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=262 json_files=3799 res_refs=17321 errors=0`）；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`） | Codex 合并后可直接运行 `python3 tools/audit_qol_and_save_gates.py` 作为常规门禁 |
| Wave 4 | A3 · P1 | `804767dbd` (源 `a49182d4c`) | 为 `map_world.gd`（终止 `_tip_tween`、断开 `StoryManager.story_changed`/`_meteor_story_callable`/`GameState.inventory_changed`、回收北境查询与 `_circuit_observer`）和 `necropolis_caravan.gd`（断开 `StoryManager.story_changed`/`GameState.mode_changed`/`_host.child_entered_tree`）补齐 `_exit_tree()` 清理，消除长程切图退出 `ObjectDB` 泄漏 | `gdscripts/scene/world/map_world.gd`, `gdscripts/scene/world/necropolis_caravan.gd` | 保留全部地图/门位 ID、亡灵之城入口返程与存档旗标；`necropolis_retreat.gd`/`necropolis_encounter.gd` 为纯 `RefCounted` 辅助类无需改动 | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_a3.gd` PASS（4 份脚本加载、挂载/卸载零悬挂信号与零 `ObjectDB` 退出泄漏） | 合并/复核时保留 `_exit_tree()` 信号断开逻辑 |
| Wave 4 | A5 · P1 | `b87db27d8` (源 `9d3e973c7`) | 对齐 `guild_hub_esc.gd` 与 `academy_hub_esc.gd`（新增 `is_queued_for_deletion()` 守卫与动态顶层 `qol_modal_shell` 判定，保留 `unhandled_input_rows` 回退）；并在 `guild_hub_menu.gd` / `academy_hub_menu.gd` 补齐进/返弹窗守卫与子面板/大厅退出焦点恢复 | `gdscripts/scene/ui/partyMenu/guild_hub_esc.gd`, `gdscripts/scene/ui/partyMenu/guild_hub_menu.gd`, `gdscripts/scene/ui/partyMenu/academy_hub_menu.gd` | 无新增/变更存档键；保留既有快捷键与 UI 音效 | `audit_exploration_audio_coverage.py` PASS；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_a5_b6.gd` PASS（`qol_modal_shell` 存在时拦截 ESC、待销毁后正常关闭大厅） | 合并/复核时保留 `qol_modal_shell` 栈判定与焦点恢复 |
| Wave 4 | B6 · P2 | `8f92609d4` (源 `5555463c4`) | `UiSkinThemePanel._refresh_ui()` 支持选肤后实时刷新自身 `_backdrop`/`_card`/`_title_lbl`/`_close_btn`/`_preview_card` 与标签配色；`localization/ui_systems.{zh,en,ja}.po` 新增 17 条三语词条（`UI_SKIN_*`、`UI_SHOT_*`，对齐至 279/279/279）并接入 `UiSkinThemePanel` 与 `QuickScreenshotPanel` 的 `UI.t()` | `gdscripts/scene/ui/ui_skin_theme_panel.gd`, `gdscripts/scene/ui/quick_screenshot_panel.gd`, `localization/ui_systems.{zh,en,ja}.po` | 三语 `.po` 279 键全量对齐，保留中文回退，无存档结构变更 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`po_keys=279`）；`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）；`smoke_a5_b6.gd` PASS（实时自刷新与面板加载均通过） | 合并/复核时保留三语 `.po` 279 键对齐 |
| Wave 5 | A1-defensive · P1 | `44386fd61` (源 `8dd613654`) | 在 `story_special_coin_economy_system.gd` 的 `valid_payload()` / `read_amount()` 补齐 `SAVED_FIELDS.read_fields(payload)` 归一化（兼容包裹结构/NG+ 存档），刻意保留 `story_merchant_income.gd` 原样以维护 Codex 第 30 组收据与阶梯定价契约 | `gdscripts/systems/story_special_coin_economy_system.gd` | 保留全部 `TIER_PRICES`、物品 ID、账本与单周目限购规则 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；无头载荷归一化实测 PASS | **待 Codex 确认**：自然周目 Visit-3 特殊币预算相对 4,150,000 阶梯存在缺口（已观测到），`story_merchant_income.gd` 未改，由 Codex 决定第 30 组数值平衡 |
| Wave 5 | B5 · P1 | `70b9c641a` + `c13b1973a` (源 `7d028e25c` + `f7553400d`) | `SaveDiagnosticsPanel` 新增 `_append_qol_subsystem_lines()`，为 6 项一代新 QoL 子系统提供只读完整性探针并同步至诊断报告与剪贴板导出（同时去除与 `UI.create_modal_shell` 重复的 `animate_modal_open` 调用） | `gdscripts/scene/ui/save_diagnostics_panel.gd` | 只读诊断探针，不修改任何存档或偏好键 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_b5_b7.gd` PASS（6 项探针全通） | 合并/复核时保留只读探针与 `create_modal_shell` 单次动效约定 |
| Wave 5 | B7 · P2 | `2a0b6d6ee` + `c13b1973a` (源 `0b957b72c` + `f7553400d`) | `SfxSoundboardPanel` 与 `JukeboxPanel` 接入 `UiSkinThemeSystem` 动态边框配色（保留 `eclipse_gold` 默认 `BORDER_CYAN`/`BORDER_VIOLET` 回退），并清理与 `UI.create_modal_shell` 重复的 `animate_modal_open` 调用 | `gdscripts/scene/ui/sfx_soundboard_panel.gd`, `gdscripts/scene/ui/jukebox_panel.gd` | 无新增/变更存档键；保留既有试听与播放逻辑 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_b5_b7.gd` PASS（双面板均正常开启与切肤） | 合并/复核时保留皮肤边框回退与音频试听逻辑 |
| Wave 7 | T1 · P1 | `b51acefeb` + `ab21ff98d` (源 `15afeec23` + `598f2a0c1`) | 新增 12-30 里程碑无头集成冒烟脚本 `tools/audit_1230_integration_smoke.gd`，验证世界/亡灵之城挂载退出与存档恢复、研习院/公会 ESC 栈守卫一致性、特殊币存档载荷归一化与退出零 `ObjectDB` 泄漏 | `tools/audit_1230_integration_smoke.gd` | 只读/内存级无头验证脚本，隔离 `HOME` 运行 | `audit_1230_integration_smoke.gd` PASS（`INTEGRATION_1230_SMOKE_PASSED: world_necropolis=OK hub_esc_stack=OK save_qol=OK leaks=0`） | 合并后可直接运行该脚本验收 12-30 整合路径 |
| Wave 7 | T2 · P1 | `1fa9296ed` (源 `56f42595d`) | 为 `exploration_ambient_vfx.gd`、`battle_hd2d_feel_fx.gd`、`sky_weather_overlay.gd`（叠加一次性精灵 `CONNECT_ONE_SHOT`）与 `qol_battle_bridge.gd`（断开 5 路模型/宿主信号并清理追踪字典）补齐 `_exit_tree()` 资源与信号清理 | `gdscripts/scene/world/exploration_ambient_vfx.gd`, `gdscripts/core/ui/battle_hd2d_feel_fx.gd`, `gdscripts/scene/world/sky_weather_overlay.gd`, `gdscripts/core/ui/qol_battle_bridge.gd` | 保留全部视效表现、`reduce_flash` 与无头守卫，无存档改动 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_t2.gd` PASS（零运行时错与零 `ObjectDB` 泄漏） | 合并/复核时保留 4 处 `_exit_tree()` 清理逻辑 |
| Wave 8 | T3 · P1 | `9e14303b6` (源 `7f2938a6d`) | 为 `InputRebindingPanel`、`VisualAtmospherePresetPanel`、`MiniBgmCapsule` 与 `RuntimeInspectorHud` 接入 `UI.t()`（保留中文安全回退），并在 `localization/ui_systems.{zh,en,ja}.po` 新增 35 条三语对齐词条（`UI_REBIND_*`、`UI_ATMOS_*`、`UI_BGM_CAP_*`、`UI_INSP_*`，总计 314 键） | `gdscripts/scene/ui/input_rebinding_panel.gd`, `gdscripts/scene/ui/visual_atmosphere_preset_panel.gd`, `gdscripts/scene/ui/mini_bgm_capsule.gd`, `gdscripts/scene/ui/runtime_inspector_hud.gd`, `localization/ui_systems.{zh,en,ja}.po` | 三语 `.po` 314 键 100% 对齐、零空译文与格式占位符错配 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`po_keys=314 errors=0`）；`audit_title_and_release_gates.gd` PASS；`smoke_t3.gd` PASS | 合并/复核时保留三语 `.po` 314 键对齐 |
| Wave 8 | T4 · P2 | `0125ddebe` (源 `ff078eb93`) | 将 `adventure_progress_panel.gd`、`character_portrait_gallery_panel.gd`、`candidate_worlds_preview_panel.gd`、`job_guide_panel.gd`、`monster_bestiary_panel.gd` 中硬编码深蓝底色替换为 `academy_ui_theme.gd` 皮肤动态属性（`UI.BG_PANEL_CARD`/`UI.BG_PANEL_SELECTED`/`UI.BG_HEADER`），支持全局换肤联动 | `gdscripts/scene/ui/adventure_progress_panel.gd`, `gdscripts/scene/ui/character_portrait_gallery_panel.gd`, `gdscripts/scene/ui/candidate_worlds_preview_panel.gd`, `gdscripts/scene/ui/job_guide_panel.gd`, `gdscripts/scene/ui/monster_bestiary_panel.gd` | 无存档改动，保留既定布局与安全回退色 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_t4.gd` PASS（`eclipse_gold` 与 `parchment_retro` 双皮肤开启无错、零泄漏） | 合并/复核时保留 `UI.BG_PANEL_*` 动态配色引用 |
| Wave 9 | T5 · P2 | `b840e1356` (源 `0d18cb1a3`) | 新增 `tools/optimize_ui_pngs.py` 无损重压缩 `assets/ui/` 下 >500 KB PNG（逐像素 RGBA 比特级校验一致后仅保留更小文件，实减 1,143,236 字节 / 10 张图） | `tools/optimize_ui_pngs.py`, `assets/ui/abyss-forge/2070..2076.png`, `assets/ui/maple-cup/{maple-garden,sunflower-ranch}.png`, `assets/ui/title/parchment-world.png` | 无代码与存档改动，10/10 图 RGBA 像素零差异 | Pillow 独立 RGBA 校验 PASS（`pngs=10 pixel_diffs=0 saved_bytes=1143236`）；`audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS | 合并后可直接运行 `python3 tools/optimize_ui_pngs.py` |
| Wave 9 | W2 · P1 | `24e4b7279` (源 `ceef7c5ec`) | 将 `json/encyclopedia/cross_world_650_catalog.json`（650 条跨世界图鉴）同步接入 `tools/export_offline_encyclopedia_html.py` 可检索分页，并补充 `--out` 参数别名 | `tools/export_offline_encyclopedia_html.py` | 只读离线导出工具，零游戏代码改动 | `export_offline_encyclopedia_html.py` PASS（`OFFLINE_ENCYCLOPEDIA_OK monsters=229 jobs=49 heroes=34 gear=753 magic=24 cross_world=650`）；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS | 合并后可导出完整离线 HTML 百科 |
| Wave 10 | W1 · P1 | `236608fb7` (源 `a2fe48ceb`) | `TitleMonsterListPanel` 全面接入 `UiSkinThemeSystem` 动态配色（`_backdrop`/`_card`/`_title_label`/搜索框/滚动条/属性格/筛选按钮/对比弹窗/虚拟列表槽位），新增 `refresh_skin_styles()` 实时换肤并保留 `eclipse_gold` 回退 | `gdscripts/scene/ui/mainMenu/title_monster_list_panel.gd` | 保留虚拟滚动、收藏与原有快捷键，无存档改动 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_w1.gd` PASS（双皮肤动态刷新、零 `ObjectDB` 泄漏） | 合并/复核时保留 `refresh_skin_styles()` 与虚拟滚动逻辑 |
| Wave 10 | W3 · P2 | `cb2206a4e` + `d363b9025` (源 `d67731f76` + `fcd813dc9`) | `HubRecentBar` 与 `MenuChrome` 硬编码 `StyleBoxFlat` 改为 `UiSkinThemeSystem.resolve_color()` 动态皮肤配色；`QoLExperienceHubMenu` 新增 `V1_UI_SKIN` 实时切肤刷新回调与子面板/大厅退出焦点恢复 | `gdscripts/scene/ui/partyMenu/hub_recent_bar.gd`, `gdscripts/scene/ui/partyMenu/menu_chrome.gd`, `gdscripts/scene/ui/partyMenu/qol_experience_hub_menu.gd` | 无存档改动，保留既定回退默认色 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`smoke_w3.gd` PASS（双皮肤与焦点恢复均通过、零泄漏） | 合并/复核时保留 `open_ui_skin` 回调与焦点恢复 |
| Wave 10 | W5 · P2 | `57b17d9f7` + `9b163d1c3` (源 `4b6889990` + `6ec3cc243`) | 公会勋位（`guild_rank_panel.gd`）、公会悬赏（`guild_bounty_panel.gd`）与研习院编年史（`academy_epoch_chronicle_panel.gd`）三大旗舰面板接入三语 `AUI.t()`/`UI.t()`（保留中文回退），`ui_systems.{zh,en,ja}.po` 新增 26 条词条并对齐至 340/340/340 | `gdscripts/scene/ui/guild_rank_panel.gd`, `gdscripts/scene/ui/guild_bounty_panel.gd`, `gdscripts/scene/ui/academy_epoch_chronicle_panel.gd`, `localization/ui_systems.{zh,en,ja}.po` | 保留 `captured: String` 与既有 SFX/悬赏/编年史逻辑；三语 `.po` 340 键 100% 对齐 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`po_keys=340`）；`audit_title_and_release_gates.gd` PASS；`smoke_w5.gd` PASS | 合并/复核时保留 `AUI.t()` 调用与 340 键 `.po` 对齐 |
| Wave 11 | W4 · P2 | `1f7a89fc9` (源 `31e583530`) | 为 `main_menu_panels.gd`（终止 `_toast_tween`、清理按钮状态字典与 `_exit_confirm_panel`）、`text_scroll.gd`（递增 `_finish_revision`、断开 `_scroll_view` 信号）与 `title_update_overlay.gd`（扩展 `_exit_tree()` 数组/字典清理并接入 `UiSkinThemeSystem` 卡片与进度条配色）补齐退出清理与皮肤对齐 | `gdscripts/scene/ui/mainMenu/title_update_overlay.gd`, `gdscripts/scene/ui/mainMenu/main_menu_panels.gd`, `gdscripts/scene/ui/textScroll/text_scroll.gd` | 无存档改动，保留既定标题/更新/致谢行为 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS；`smoke_w4_x1.gd` PASS | 合并/复核时保留 `_exit_tree()` 清理逻辑 |
| Wave 11 | X1 · P1 | `0b4518c53` (源 `40de3fc67`) | 为 `exploration_task_tracker.gd`、`exploration_area_level.gd`、`bounty_tracking_state.gd`、`homecoming_guide.gd` 4 份世界追踪/引导脚本补齐 `_exit_tree()`，断开 `StoryManager.story_changed`、`GameState.inventory_changed` 与视口 `size_changed` 信号并清理宿主/主角/标题引用 | `gdscripts/scene/world/exploration_task_tracker.gd`, `gdscripts/scene/world/exploration_area_level.gd`, `gdscripts/scene/world/bounty_tracking_state.gd`, `gdscripts/scene/world/homecoming_guide.gd` | 无存档改动，保留全部世界追踪与引导行为 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS；`smoke_w4_x1.gd` PASS（零悬挂 `StoryManager` 信号与零泄漏） | 合并/复核时保留 4 处 `_exit_tree()` 信号断开 |
| Wave 12 | X2 · P2 | `cbcaff22c` (源 `d7b59be0f`) | 为 `tavern_intel_receipt_notice.gd`（断开宿主/`StoryManager`/`GameState`/`scene_changed` 信号并清理 `_tween`）、`ash_rebuilding.gd` 与 `iron_workshop.gd`（断开 `StoryManager.story_changed` 并清理引用）补齐 `_exit_tree()` 清理；核验 `tavern_ale_intel.gd`/`tavern_stout_intel.gd` 已在 `purchase()` 内同步断开临时监听 | `gdscripts/scene/world/tavern_intel_receipt_notice.gd`, `gdscripts/scene/world/ash_rebuilding.gd`, `gdscripts/scene/world/iron_workshop.gd` | 无存档改动，保留全部酒馆/工坊玩法与奖励 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS；`smoke_x2_x3.gd` PASS | 合并/复核时保留 3 处 `_exit_tree()` 信号清理 |
| Wave 12 | X3 · P1 | `9c2e00b0f` (源 `f3bb133f1`) | 为 `skill_grimoire_panel.gd`、`battle_simulator_panel.gd`、`element_codex_panel.gd` 的 `AnimatedSprite2D` 特效/状态舞台补齐 `AccessibilitySystem.is_reduce_flash()` 首帧静态预览守卫；并为 `skill_grimoire_panel.gd` 接入 8 条三语 `UI.t()` 词条（`UI_GRIMOIRE_*`，`ui_systems.{zh,en,ja}.po` 对齐至 348/348/348） | `gdscripts/scene/ui/skill_grimoire_panel.gd`, `gdscripts/scene/ui/battle_simulator_panel.gd`, `gdscripts/scene/ui/element_codex_panel.gd`, `localization/ui_systems.{zh,en,ja}.po` | 三语 `.po` 348 键 100% 对齐，保留中文回退 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`po_keys=348`）；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS；`smoke_x2_x3.gd` PASS | 合并/复核时保留 `reduce_flash` 静态守卫与 348 键 `.po` 对齐 |
| Wave 13 | X4 · P2 | `343fcd84a` (源 `d7e748644`) | 为 `tools/optimize_ui_pngs.py` 新增 `--min-kb` 参数（默认 500）并以 `--min-kb 200` 扫描 `assets/ui/`（`checked=20 optimized=1`），无损优化 `item_dialog_preview_equip.png`（实减 4,090 字节，RGBA 逐像素零差异） | `tools/optimize_ui_pngs.py`, `assets/ui/generated/item_dialog_preview_equip.png` | 无代码与存档改动，RGBA 像素零差异 | Pillow 独立 RGBA 校验与幂等性 PASS（`saved=4090 pixel_diffs=0`）；4 项常规门禁全 PASS | 合并后可直接用 `--min-kb` 复检新增 UI 大图 |
| Wave 13 | X5 · P2 | `f059ccf1b` (源 `f92914d56`) | `party_loadout_panel.gd`、`boss_strategy_guide_panel.gd`、`expedition_readiness_panel.gd` 接入 `UiSkinThemeSystem` 边框配色与 `UI.BG_PANEL_*` 动态卡片配色（保留默认青/珊瑚/翡翠回退），并补齐打开聚焦与关闭焦点恢复 | `gdscripts/scene/ui/party_loadout_panel.gd`, `gdscripts/scene/ui/boss_strategy_guide_panel.gd`, `gdscripts/scene/ui/expedition_readiness_panel.gd` | 无存档改动，保留既定配装/攻略/整备逻辑 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS；`smoke_x5.gd` PASS | 合并/复核时保留皮肤配色与焦点恢复 |
| Wave 14 | Y1 · P1 | `4d5c9c62e` (源 `48ed8b927`) | 扩展 `audit_1230_integration_smoke.gd` 增测 `InputRebindingSystem`（F9/F12 默认键）、`QuickScreenshotSystem`、`DialogueBlipSystem`（15 声线+34 角色）与 `TitleGrandAtlasPanel`/`TitleMonsterListPanel`（8,400+ 魔物与 `refresh_skin_styles()`）；扩展 `audit_qol_and_save_gates.py` 新增 `exploration_audio.json` 交叉校验 | `tools/audit_1230_integration_smoke.gd`, `tools/audit_qol_and_save_gates.py` | 只读审计与无头冒烟工具，零游戏代码改动 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`audio_refs=117 errors=0`）；`audit_1230_integration_smoke.gd` PASS（`atlas_monsters=OK leaks=0`）；`audit_title_and_release_gates.gd` PASS | 合并后可直接运行两项扩展门禁 |
| Wave 15 | Y2 · P2 | `8c1b20af2` (源 `6f19d2620`) | 为 `tools/optimize_ui_pngs.py` 新增 `--dir` 参数（默认 `assets/ui`，自动跳过 `source/` 与 `art-review/`），在 `assets/maps/` 下以 `--min-kb 500` 无损压缩 353 张大图（`checked=414 optimized=353 saved_bytes=27410455`，约省 27.4 MB，RGBA 逐像素零差异） | `tools/optimize_ui_pngs.py`, `assets/maps/**/*.png`（353 张 >500 KB 地图 PNG） | 无代码与存档改动，353 张图 RGBA 逐像素零差异 | Pillow 独立 RGBA 比特级校验 PASS（`pngs=353 pixel_diffs=0 saved_bytes=27410455`）；4 项常规门禁全 PASS | 合并后可按需用 `--dir` 复检新增大图 |
| Wave 16 | Z1 · P1 | `e1715a97f` (源 `ab71bb991`) | 为 `TitleGrandAtlasPanel` 与 `TitleMonsterListPanel` 接入三语 `UI.t()`（保留中文回退），覆盖主标题/分页/按钮/筛选标签，并在 `localization/ui_systems.{zh,en,ja}.po` 新增 26 条词条（`UI_ATLAS_*`、`UI_MLIST_*`，总计 374/374/374 对齐） | `gdscripts/scene/ui/mainMenu/title_grand_atlas_panel.gd`, `gdscripts/scene/ui/mainMenu/title_monster_list_panel.gd`, `localization/ui_systems.{zh,en,ja}.po` | 三语 `.po` 374 键 100% 对齐，零空译文与格式占位符错配 | `audit_exploration_audio_coverage.py` PASS；`audit_qol_and_save_gates.py` PASS（`po_keys=374 errors=0`）；`audit_title_and_release_gates.gd` PASS；`audit_1230_integration_smoke.gd` PASS（`leaks=0`） | 合并/复核时保留 374 键 `.po` 对齐 |

## 详细记录

### Wave 1 — Task A4 · P2：开发期 `quick_assist` 齿轮重叠修复（U19）
- **落地提交**：`3c035c71afb50cdc5c40800b5a019c576e4d09bd`（cherry-pick 自 `swarm-builder-a-520e52af` `6b8c228f81d0598c4beefea42f134eb8e3902d01`）
- **改动文件**：
  - `gdscripts/scene/ui/quick_assist_panel.gd`：在世界探索态下将 `quick_assist` 齿轮动态置于右上角 `MenuButton`/`HelpButton` 左侧 10px 处，避免与角落 HUD 重叠，同时保持 `ExplorationCornerButtons._gear_shift` 队长避让与标题页默认偏移。
  - `gdscripts/scene/ui/partyMenu/party_hub_entry.gd`：在 `_on_ready` 增加场景树/进程守卫，避免非运行态或无有效树节点时触发异常。
- **存档与数据契约**：无改动；继续沿用既有 `quick_assist` 仅开发期启用策略与原有偏好设置。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0`）。
  - 无头专项冒烟 `smoke_a4.gd`（verifier #10）：`1280x1080` 与 `960x810` 分辨率下均 PASS。
- **待 Codex 跟进**：无阻断；真机窗口顺带目视确认即可。

### Wave 2 — Task B2 · P1：`InputRebindingSystem` + `GamepadHintSystem` 动态提示同步与 `F9`/`F12` 改键
- **落地提交**：`6e608db3f` + `5b6d45efc`（按序 cherry-pick 自 `swarm-builder-a-520e52af` `d9a9c570deed5d7c084b7c5112117434018c7ff1` + `62480c4aa6a6fe08ba00d2aef32f684d9a5c4098`）
- **改动文件**：
  - `gdscripts/systems/input_rebinding_system.gd`：将 `qol_toggle_mini_bgm`（默认 `F9`）与 `qol_quick_screenshot`（默认 `F12`）纳入 12 项动作目录，支持冲突互换与 `is_capturing_rebind` 捕获状态标记。
  - `gdscripts/scene/ui/input_rebinding_panel.gd`：在开始改键、取消（Esc）、重置与 `_exit_tree()` 时正确维护 `is_capturing_rebind`。
  - `gdscripts/systems/qol_runtime_controller.gd`：移除硬编码 `KEY_F9`/`KEY_F12`，改为监听重映射动作并在捕获改键期间跳过触发，提示文案动态显示当前绑定键位。
  - `gdscripts/systems/gamepad_hint_system.gd`：`get_prompt()` 调用 `REBIND.ensure_initialized()` 后动态读取当前键盘绑定键名，保留 `PROMPT_MAP` 回退。
- **存档与数据契约**：向后兼容既有 `user://input_bindings.cfg`，未修改任何游戏存档键。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0`）。
  - 无头专项冒烟 `smoke_b2.gd`（verifier #18）：PASS（12 动作目录、F9/F12 冲突互换、动态提示与回退、`is_capturing_rebind` 守卫、`reset_all` 还原）。
- **待 Codex 跟进**：无阻断；真机窗口可顺带手测改键后 `F9`/`F12` 触发与提示刷新。

### Wave 3 — Task B1 · P1：`TitleGrandAtlasPanel` 全量 UI 皮肤接入与 15 套声线映射
- **落地提交**：`3529542a8`（cherry-pick 自 `swarm-builder-b-15df62da` `7f2048e123d41392064bc277c4c5db46588b48bd`）
- **改动文件**：
  - `gdscripts/scene/ui/mainMenu/title_grand_atlas_panel.gd`：移除 `_make_btn()` 等处硬编码深蓝底色，全面接入 `UiSkinThemeSystem`（按钮正常/悬停/按下/焦点四态、`_backdrop`、`_stage_box`、信息/VFX/魔物卡片与 `_refresh_skin_styles` 动态刷新，保留回退默认色）；`_infer_char_voice()` 统一委托给 `DialogueBlipSystem`。
  - `gdscripts/systems/dialogue_blip_system.gd`：新增 `CHARACTER_VOICE_MAP` 与 `infer_profile_for_character()`，将 34 名一代角色精准映射至全部 15 套 `VOICE_PROFILES`（保留原有声线 ID 与 API）。
- **存档与数据契约**：无改动；保留既有声线 ID 与 `UiSkinThemeSystem` 皮肤持久化。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0`）。
  - 无头专项冒烟 `smoke_b1.gd`（verifier #27）：PASS（34 名资料馆角色 100% 映射至 15/15 声线、关键字回退、皮肤切换动态刷新均通过）。
- **待 Codex 跟进**：无阻断；真机窗口可顺带确认资料馆切肤视觉与角色试听音色。

### Wave 3 — Task B3 · P2：`MiniBgmCapsule` 与 `RuntimeInspectorHud` UI 皮肤与音效打磨
- **落地提交**：`e8dea07b5`（cherry-pick 自 `swarm-builder-a-520e52af` `725b901fe67eb5554a6ae9ac92e317171fdb6231`）
- **改动文件**：
  - `gdscripts/scene/ui/mini_bgm_capsule.gd`：将硬编码 `StyleBoxFlat` 颜色替换为 `UiSkinThemeSystem` 动态配色（含回退默认色与实时切肤同步），并为胶囊按钮接入 `AudioManager` `_play_confirm_sfx` / `_play_hover_sfx`（含无头守卫）。
  - `gdscripts/scene/ui/runtime_inspector_hud.gd`：接入 `UiSkinThemeSystem` 动态面板、边框、文本与帧率折线配色，保留截图隐藏/恢复层兼容。
- **存档与数据契约**：无改动；保留既有偏好与截图隐藏恢复逻辑。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0`）。
  - 无头专项冒烟 `smoke_b3.gd`（verifier #32）：PASS（切肤动态刷新、回退默认色、按钮 UI SFX 接线均通过）。
- **待 Codex 跟进**：无阻断；真机窗口可顺带确认随身听与监视浮标切肤视觉及按钮点击音效。

### Wave 3 — Task B4 · P2：发行门禁与存档兼容性审计工具整合
- **落地提交**：`f5dadde41`（cherry-pick 自 `swarm-builder-b-15df62da` `5fdfd3d3fdc4d7a21dee557b3fceb2a34c994348`）
- **改动文件**：
  - `tools/audit_title_and_release_gates.gd`：新增 7 个一代新 QoL/资料馆/皮肤/改键/截图/随身听/监视浮标面板的加载与语法校验（输出 `qol_panels=7/7`）。
  - `tools/audit_qol_and_save_gates.py`（新增）：整合 `gdscripts/` 全量 `FLAG_KEY` 唯一性扫描（638 键）、`localization/ui_systems.{zh,en,ja}.po` 三语词条对齐（262 键）、`json/**/*.json` 语法校验（3,799 份）与全仓 `res://` 引用校验（17,321 处）。
- **存档与数据契约**：只读审计脚本，不改动任何游戏代码或存档格式。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `python3 tools/audit_qol_and_save_gates.py`：PASS（`flag_keys=638 po_keys=262 json_files=3799 res_refs=17321 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）。
- **待 Codex 跟进**：无阻断；后续合并分支时可直接执行 `python3 tools/audit_qol_and_save_gates.py` 做快速全量静态门禁。

### Wave 4 — Task A3 · P1：世界地图与亡灵之城入口返程及长程 `ObjectDB` 退出泄漏清理
- **落地提交**：`804767dbd`（cherry-pick 自 `swarm-builder-a-520e52af` `a49182d4cf1d05e9525870c25b25b62dd9317b9b`）
- **改动文件**：
  - `gdscripts/scene/world/map_world.gd`：补齐 `_exit_tree()`，终止 `_tip_tween`、断开 `StoryManager.story_changed`（含 `_meteor_story_callable`）与 `GameState.inventory_changed`，回收北境查询节点并清理 `_circuit_observer`。
  - `gdscripts/scene/world/necropolis_caravan.gd`：补齐 `_exit_tree()`，断开 `StoryManager.story_changed`、`GameState.mode_changed` 与 `_host.child_entered_tree`。
  - `gdscripts/scene/world/necropolis_retreat.gd` / `necropolis_encounter.gd`：经核对为纯 `RefCounted` 辅助类，无长生命周期外部信号或节点泄漏，保持既有入口返程与存档契约不变。
- **存档与数据契约**：无改动；完整保留既有世界/亡灵之城门位 ID、返程入口与存档旗标。
- **验证证据**：
  - `python3 tools/audit_exploration_audio_coverage.py`：PASS（`profiles=22 map_profiles=73 theme_profiles=44 loudness_entries=219 errors=0`）。
  - `Godot --headless --script tools/audit_title_and_release_gates.gd`（隔离 `HOME`）：PASS（`monsters=8433 missing_tex=0 missing_loc=0`）。
  - 无头专项冒烟 `smoke_a3.gd`（verifier #47）：PASS（4 份脚本加载、`necropolis_caravan` 挂载/卸载零悬挂信号与零 `ObjectDB` 退出泄漏）。
- **待 Codex 跟进**：无阻断；后续做长程酒馆/世界地图连续切图回归时可复核退出日志。

### Wave 4 — Task A5 · P1：公会大厅 ESC 栈与研习院/公会入口返程弹窗守卫对齐
- **落地提交**：`b87db27d8`（cherry-pick 自 `swarm-builder-a-520e52af` `9d3e973c7579d73bd36019c9bbf9c818be3a68cd`）
- **改动文件**：
  - `gdscripts/scene/ui/partyMenu/guild_hub_esc.gd`：与 `academy_hub_esc.gd` 对齐，增加 `is_queued_for_deletion()` 守卫与动态顶层 `qol_modal_shell` 元数据判定，保留旧版 `unhandled_input_rows` 回退，防止新版公会子面板按 ESC 误关底层大厅。
  - `gdscripts/scene/ui/partyMenu/guild_hub_menu.gd`、`gdscripts/scene/ui/partyMenu/academy_hub_menu.gd`：补齐进/返弹窗守卫与子面板/大厅退出时的焦点捕获与恢复。
- **存档与数据契约**：无改动；保留既有快捷键与音效逻辑。
- **验证证据**：`smoke_a5_b6.gd`（verifier #57）PASS，`guild_hub_esc` 在 `qol_modal_shell` 子面板活跃时正确拦截 ESC、子面板进入待销毁后正常关闭大厅。

### Wave 4 — Task B6 · P2：`UiSkinThemePanel` 实时自刷新与 `QuickScreenshotPanel` 三语本地化
- **落地提交**：`8f92609d4`（cherry-pick 自 `swarm-builder-a-520e52af` `5555463c4292c0804cc40347a2a167569d679ee4`）
- **改动文件**：
  - `gdscripts/scene/ui/ui_skin_theme_panel.gd`：`UiSkinThemePanel._refresh_ui()` 在选肤后即时刷新自身 `_backdrop`、`_card`、`_title_lbl`、`_close_btn`、`_preview_card` 与标签配色，并接入 `UI.t()`。
  - `gdscripts/scene/ui/quick_screenshot_panel.gd`：标题与按钮文案全部接入 `UI.t()`（保留中文安全回退）。
  - `localization/ui_systems.{zh,en,ja}.po`：新增 17 条三语词条（`UI_SKIN_*`、`UI_SHOT_*`），三语总词条对齐至 279/279/279，零空译文。
- **存档与数据契约**：无改动；三语词条完全对齐。
- **验证证据**：`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS（`po_keys=279 errors=0`）、`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0`）、`smoke_a5_b6.gd` PASS。

### Wave 5 — Task A1-defensive · P1：特殊币经济存档载荷归一化防御守卫
- **落地提交**：`44386fd61`（cherry-pick 自 `a1-defensive-only` `8dd61365481923cc50d060e65bdf3918939c4aea`）
- **改动文件**：
  - `gdscripts/systems/story_special_coin_economy_system.gd`：在 `valid_payload()` 与 `read_amount()` 补齐 `SAVED_FIELDS.read_fields(payload)` 归一化处理，提升包裹载荷与 NG+ 存档兼容性。
- **待 Codex 确认（重要）**：
  - 排查中已观测到自然周目在 Visit-3 阶段相对于 7 件阶梯商品总额（`4,150,000`）存在特殊币预算缺口；但为严格保留 Codex 第 30 组既定收据与价格契约（如 `45000`/`90000`），本次刻意**未修改** `gdscripts/systems/story_merchant_income.gd`，请 Codex 侧确认并决定后续第 30 组自然周目经济平衡方案。
- **验证证据**：`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS、无头载荷归一化测试 PASS。

### Wave 5 — Task B5 · P1 & Task B7 · P2：诊断面板 QoL 探针与音频试听面板皮肤对齐
- **落地提交**：`70b9c641a`（B5）、`2a0b6d6ee`（B7）、`c13b1973a`（B5/B7 去除重复 `animate_modal_open` 修复）
- **改动文件**：
  - `gdscripts/scene/ui/save_diagnostics_panel.gd`：新增 `_append_qol_subsystem_lines()`，提供 `InputRebindingSystem`、`UiSkinThemeSystem`、`QuickScreenshotSystem`、`VisualAtmosphereSystem`、`MiniBgmCapsule`、`RuntimeInspectorHud` 共 6 项只读探针并同步至诊断报告与剪贴板导出。
  - `gdscripts/scene/ui/sfx_soundboard_panel.gd`、`gdscripts/scene/ui/jukebox_panel.gd`：接入 `UiSkinThemeSystem` 边框配色解析（保留 `eclipse_gold` 默认青/紫回退），并在三份脚本中移除与 `UI.create_modal_shell` 重复的 `animate_modal_open` 调用（`create_modal_shell` 内部已统一执行 `Hd2dPanelMotion` 与 `reduce_flash`/无头守卫）。
- **验证证据**：`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS、`smoke_b5_b7.gd` PASS（6 项 QoL 探针与双面板开启/切肤均通过）。

### Wave 7 — Task T1 · P1 & Task T2 · P1：12-30 里程碑无头集成冒烟与世界/战斗特效退出清理
- **落地提交**：`b51acefeb` + `ab21ff98d`（T1：`tools/audit_1230_integration_smoke.gd`）、`1fa9296ed`（T2：世界与战斗 FX `_exit_tree()` 清理）
- **改动/新增文件**：
  - `tools/audit_1230_integration_smoke.gd`（新增）：在隔离 `HOME` 下无头串联验证（1）世界地图与亡灵之城加载、`_exit_tree()` 清理及存档恢复契约；（2）研习院/公会 ESC 栈 `qol_modal_shell` 守卫一致性；（3）`StorySpecialCoinEconomySystem` 载荷归一化与一代 QoL 契约；（4）退出零 `ObjectDB` 泄漏。
  - `gdscripts/scene/world/exploration_ambient_vfx.gd`、`gdscripts/core/ui/battle_hd2d_feel_fx.gd`、`gdscripts/scene/world/sky_weather_overlay.gd`、`gdscripts/core/ui/qol_battle_bridge.gd`：补齐 `_exit_tree()` 粒子/节点清理、`CONNECT_ONE_SHOT` 一次性精灵绑定与 5 路模型/宿主信号断开。
- **验证证据**：
  - `audit_exploration_audio_coverage.py` PASS（`errors=0`）、`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=279 json_files=3799 res_refs=17332 errors=0`）、`audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）。
  - `audit_1230_integration_smoke.gd` PASS（`INTEGRATION_1230_SMOKE_PASSED: world_necropolis=OK hub_esc_stack=OK save_qol=OK leaks=0`）。

### Wave 8 — Task T3 · P1 & Task T4 · P2：新 QoL 面板三语化与 5 大参考面板皮肤统一
- **落地提交**：`9e14303b6`（T3：4 面板 `UI.t()` 与 35 条三语词条）、`0125ddebe`（T4：5 大参考面板接入 `UI.BG_PANEL_*` 动态皮肤配色）
- **改动文件**：
  - `gdscripts/scene/ui/input_rebinding_panel.gd`、`gdscripts/scene/ui/visual_atmosphere_preset_panel.gd`、`gdscripts/scene/ui/mini_bgm_capsule.gd`、`gdscripts/scene/ui/runtime_inspector_hud.gd`、`localization/ui_systems.{zh,en,ja}.po`：补齐 35 条三语词条（`UI_REBIND_*`、`UI_ATMOS_*`、`UI_BGM_CAP_*`、`UI_INSP_*`），`ui_systems.{zh,en,ja}.po` 对齐至 314 键。
  - `gdscripts/scene/ui/adventure_progress_panel.gd`、`gdscripts/scene/ui/character_portrait_gallery_panel.gd`、`gdscripts/scene/ui/candidate_worlds_preview_panel.gd`、`gdscripts/scene/ui/job_guide_panel.gd`、`gdscripts/scene/ui/monster_bestiary_panel.gd`：统一使用 `academy_ui_theme.gd` 的 `UI.BG_PANEL_CARD` / `UI.BG_PANEL_SELECTED` / `UI.BG_HEADER` 替代硬编码深蓝 `StyleBoxFlat`。
- **验证证据**：
  - `audit_exploration_audio_coverage.py` PASS（`errors=0`）、`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=314 json_files=3799 res_refs=17336 errors=0`）。
  - `audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）。

### Wave 9 — Task T5 · P2 & Task W2 · P1：`assets/ui/` 无损 PNG 压缩与离线 HTML 百科同步
- **落地提交**：`b840e1356`（T5：`tools/optimize_ui_pngs.py` 与 10 张无损 PNG）、`24e4b7279`（W2：`tools/export_offline_encyclopedia_html.py`）
- **改动/新增文件**：
  - `tools/optimize_ui_pngs.py`（新增）+ `assets/ui/` 下 10 张 >500 KB PNG（`abyss-forge/2070..2076.png`、`maple-cup/{maple-garden,sunflower-ranch}.png`、`title/parchment-world.png`）：经 Pillow `optimize=True` 无损重压并做逐像素 RGBA 校验，共节省 `1,143,236` 字节（`pixel_diffs=0`）。
  - `tools/export_offline_encyclopedia_html.py`：同步纳入 `json/encyclopedia/cross_world_650_catalog.json`（650 条跨世界图鉴）作为可检索分页并支持 `--out`。
- **验证证据**：
  - Pillow RGBA 像素一致校验 PASS（`pngs=10 pixel_diffs=0 saved_bytes=1143236`）。
  - `export_offline_encyclopedia_html.py` PASS（`OFFLINE_ENCYCLOPEDIA_OK monsters=229 jobs=49 heroes=34 gear=753 magic=24 cross_world=650`）。
  - `audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS。

### Wave 10 — Task W1 · P1、Task W3 · P2 & Task W5 · P2：全怪物图鉴/体验中心皮肤统一与旗舰大厅面板三语化
- **落地提交**：`236608fb7`（W1：`title_monster_list_panel.gd`）、`cb2206a4e` + `d363b9025`（W3：`hub_recent_bar.gd` / `menu_chrome.gd` / `qol_experience_hub_menu.gd`）、`57b17d9f7` + `9b163d1c3`（W5：`guild_rank_panel.gd` / `guild_bounty_panel.gd` / `academy_epoch_chronicle_panel.gd` + `ui_systems.{zh,en,ja}.po`）
- **改动摘要**：
  - `TitleMonsterListPanel` 全面接入 `UiSkinThemeSystem` 动态皮肤与 `refresh_skin_styles()` 实时换肤（含搜索框、滚动条、虚拟列表槽位与对比弹窗）。
  - `HubRecentBar`、`MenuChrome` 与 `QoLExperienceHubMenu` 接入 `UiSkinThemeSystem.resolve_color()`，并补齐 `V1_UI_SKIN` 实时切肤刷新回调与子面板/大厅退出焦点恢复。
  - `guild_rank_panel.gd`、`guild_bounty_panel.gd`（通过 `AUI.t()`）与 `academy_epoch_chronicle_panel.gd` 接入三语词条，`localization/ui_systems.{zh,en,ja}.po` 新增 26 条并对齐至 340/340/340（保留 `captured: String` 与原有业务/音效逻辑）。
- **验证证据**：
  - `audit_exploration_audio_coverage.py` PASS（`errors=0`）、`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=340 json_files=3799 res_refs=17336 errors=0`）。
  - `audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）。

### Wave 11 — Task W4 · P2 & Task X1 · P1：标题/致谢界面与核心世界追踪器 `_exit_tree()` 清理
- **落地提交**：`1f7a89fc9`（W4：`title_update_overlay.gd` / `main_menu_panels.gd` / `text_scroll.gd`）、`0b4518c53`（X1：`exploration_task_tracker.gd` / `exploration_area_level.gd` / `bounty_tracking_state.gd` / `homecoming_guide.gd`）
- **改动摘要**：
  - `main_menu_panels.gd`、`text_scroll.gd` 与 `title_update_overlay.gd` 补齐 `_exit_tree()` 补间/信号/字典清理，并为热更覆盖卡片与进度条接入 `UiSkinThemeSystem` 配色。
  - 4 份世界追踪/引导脚本补齐 `_exit_tree()` 断开 `StoryManager.story_changed`、`GameState.inventory_changed` 与视口 `size_changed` 信号，清理宿主/主角/标题引用。
- **验证证据**：
  - `audit_exploration_audio_coverage.py` PASS（`errors=0`）、`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=340 json_files=3799 res_refs=17339 errors=0`）。
  - `audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）、`smoke_w4_x1.gd` PASS。

### Wave 12 — Task X2 · P2 & Task X3 · P1：酒馆/工坊退出清理与三大特效面板 `reduce_flash`/三语对齐
- **落地提交**：`cbcaff22c`（X2：`tavern_intel_receipt_notice.gd` / `ash_rebuilding.gd` / `iron_workshop.gd`）、`9c2e00b0f`（X3：`skill_grimoire_panel.gd` / `battle_simulator_panel.gd` / `element_codex_panel.gd` + `ui_systems.{zh,en,ja}.po`）
- **改动摘要**：
  - 3 份酒馆/工坊脚本补齐 `_exit_tree()` 信号与补间清理；`tavern_ale_intel.gd`/`tavern_stout_intel.gd` 已确认在 `purchase()` 内同步断开临时监听。
  - `SkillGrimoirePanel`、`BattleSimulatorPanel` 与 `ElementCodexPanel` 的 `AnimatedSprite2D` 舞台接入 `AccessibilitySystem.is_reduce_flash()` 静态首帧预览守卫，并为魔导书接入 8 条三语 `UI.t()` 词条（`ui_systems.{zh,en,ja}.po` 对齐至 348/348/348）。
- **验证证据**：
  - `audit_exploration_audio_coverage.py` PASS（`errors=0`）、`audit_qol_and_save_gates.py` PASS（`flag_keys=638 po_keys=348 json_files=3799 res_refs=17343 errors=0`）。
  - `audit_title_and_release_gates.gd` PASS（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）、`smoke_x2_x3.gd` PASS。

### Wave 13 — Task X4 · P2 & Task X5 · P2：`assets/ui/` >200 KB PNG 无损优化与配装/攻略/整备面板皮肤与焦点打磨
- **落地提交**：`343fcd84a`（X4：`tools/optimize_ui_pngs.py` 与 `item_dialog_preview_equip.png`）、`f059ccf1b`（X5：`party_loadout_panel.gd` / `boss_strategy_guide_panel.gd` / `expedition_readiness_panel.gd`）
- **改动摘要**：
  - `tools/optimize_ui_pngs.py` 新增 `--min-kb` 参数并在 `--min-kb 200` 下无损优化 `assets/ui/generated/item_dialog_preview_equip.png`（实减 4,090 字节，RGBA 逐像素零差异）。
  - `PartyLoadoutPanel`、`BossStrategyGuidePanel` 与 `ExpeditionReadinessPanel` 接入 `UiSkinThemeSystem` 动态边框与 `UI.BG_PANEL_*` 配色，并补齐打开聚焦与关闭焦点恢复。
- **验证证据**：
  - Pillow 独立 RGBA 校验与幂等性 PASS（`saved=4090 pixel_diffs=0`）、`smoke_x5.gd` PASS。
  - `audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）。

### Wave 14 — Task Y1 · P1：12-30 集成冒烟与探索音频交叉门禁扩展
- **落地提交**：`4d5c9c62e`（cherry-pick 自 `wave14-y1` `48ed8b92718f1243d96af8f2e093a0e484cd63b6`）
- **改动文件**：
  - `tools/audit_1230_integration_smoke.gd`：新增 `InputRebindingSystem`（F9/F12 默认键）、`QuickScreenshotSystem.get_state()/FRAME_STYLES`、`DialogueBlipSystem`（15 声线+34 角色）+ `TitleGrandAtlasPanel._infer_char_voice()` 以及 `TitleMonsterListPanel`（8,400+ 魔物、`refresh_skin_styles()` 与安全 `queue_free`）冒烟校验。
  - `tools/audit_qol_and_save_gates.py`：新增 `check_exploration_audio_refs()`，交叉核验 `json/maps/exploration_audio.json` 中全部地貌/地图/主题配置与 `res://` 路径（`audio_refs=117 errors=0`）。
- **验证证据**：`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS、`audit_1230_integration_smoke.gd` PASS（`atlas_monsters=OK leaks=0`）。

### Wave 15 — Task Y2 · P2：`assets/maps/` >500 KB PNG 无损体积优化
- **落地提交**：`8c1b20af2`（cherry-pick 自 `wave15-y2` `6f19d2620f920e78043d1b08acf4270e9fb1c547`）
- **改动文件**：
  - `tools/optimize_ui_pngs.py`：新增 `--dir` CLI 参数（默认 `assets/ui`）并自动跳过 `source/`、`art-review/` 目录。
  - `assets/maps/` 下 353 张 >500 KB 地图 PNG：经 Pillow `optimize=True` 无损重压并通过逐像素 RGBA 比特级校验（`checked=414 optimized=353 saved_bytes=27410455`，约节省 27.4 MB，`pixel_diffs=0`）。
- **验证证据**：Pillow 独立 RGBA 校验 PASS（`pngs=353 pixel_diffs=0 saved_bytes=27410455`）、`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS、`audit_title_and_release_gates.gd` PASS、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）。

### Wave 16 — Task Z1 · P1：`TitleGrandAtlasPanel` 与 `TitleMonsterListPanel` 三语对齐
- **落地提交**：`e1715a97f`（cherry-pick 自 `wave16-z1` `ab71bb991b484f367f6c8399a20b035c98599ec7`）
- **改动文件**：
  - `gdscripts/scene/ui/mainMenu/title_grand_atlas_panel.gd`、`gdscripts/scene/ui/mainMenu/title_monster_list_panel.gd`：主标题、分页、按钮与筛选标签接入 `UI.t()`（保留中文安全回退）。
  - `localization/ui_systems.{zh,en,ja}.po`：新增 26 条三语词条（`UI_ATLAS_*`、`UI_MLIST_*`），对齐至 374/374/374。
- **验证证据**：`audit_exploration_audio_coverage.py` PASS、`audit_qol_and_save_gates.py` PASS（`po_keys=374 errors=0`）、`audit_title_and_release_gates.gd` PASS、`audit_1230_integration_smoke.gd` PASS（`leaks=0`）。

---

## 下午段增量交付账本（Waves 17–25 · 分支 `antigravity/afternoon-20261230`）

> **分支基线与合并指引**：本批次全部改动基于 `f32128cf4`（Wave 16 后 `antigravity/starlight-academy-20261215` HEAD）构建于独立分支 `antigravity/afternoon-20261230`，与 Codex 侧 24 份未提交修改及 `snap.py` **零文件冲突**。待主仓工作区干净后，若尚未合入 `antigravity/starlight-academy-20261215`，可执行：
> ```bash
> git cherry-pick f32128cf4..antigravity/afternoon-20261230
> ```

### Wave 17 — Task AF1 · P1：`tools/audit_qol_and_save_gates.py` 三语占位符、响度路径与 QoL 静态契约深化
- **分支提交**：`d91e8948e2e1887c8719c551df756c543b46beee`
- **改动文件**：`tools/audit_qol_and_save_gates.py`
- **改动摘要**：深化 `check_trilingual_po()`（非空 `msgstr` 与 `%s`/`%d`/`%f`/`{n}` 占位符三语一致性校验），新增 `check_sfx_loudness_profile()`（校验 `assets/audio/sfx_loudness_profile.json` 全部 219 处音频路径）及 `check_qol_static_contracts()`（校验 `InputRebindingSystem.REBINDABLE_ACTIONS` >= 12 且无重名、`DialogueBlipSystem.CHARACTER_VOICE_MAP` 34 角色均映射至有效 `VOICE_PROFILES`）。

### Wave 18 — Task AF2 · P1：`tools/optimize_ui_pngs.py --dry-run` 与 `assets/ui/` >= 100 KB 无损优化
- **分支提交**：`07f4516df11f73d8f04cfc9f29b419c4a87e5146`
- **改动文件**：`tools/optimize_ui_pngs.py`、9 张 `assets/ui/**/*.png`（`treasure-atlas.png`、7 张 `generated/*_preview.png`、`moon-symbols.png`）
- **改动摘要**：新增 `--dry-run` 预演统计模式（不写盘）；在 `assets/ui/` `--min-kb 100` 下无损重压 9 张 PNG，实减 **55,013 字节**（RGBA 逐像素零差异；复跑 `--dry-run` 确认 `saved_bytes=0`）。

### Wave 19 — Task AF4 · P2：5 套独立 QoL 面板 `UiSkinThemeSystem` 与 `reduce_flash` 打磨
- **分支提交**：`851c5f0f05aa3fc9c914574bf3512aba035c199e`
- **改动文件**：`gdscripts/scene/ui/tactical_formation_panel.gd`、`gdscripts/scene/ui/chapter_roadmap_panel.gd`、`gdscripts/scene/ui/cross_world_encyclopedia_panel.gd`、`gdscripts/scene/ui/ledger_panel.gd`、`gdscripts/scene/ui/achievement_hall_panel.gd`
- **改动摘要**：替换硬编码深蓝卡片背景为 `UI.BG_PANEL_CARD` / `UI.BG_PANEL_SELECTED`，补齐 `UiSkinThemeSystem` 边框解析与初始焦点，为 `AchievementHallPanel.play_ach_vfx` 接入 `AccessibilitySystem.is_reduce_flash()` 与无头守卫（不改动 `.po`）。

### Wave 20 — Task AF5 · P1：`assets/monsters/` >500 KB PNG 无损体积优化
- **分支提交**：`583520d5e168a7acdc7e9442091d645271d2c57a`
- **改动文件**：373 张 `assets/monsters/**/*.png`
- **改动摘要**：对 `assets/monsters/` 下 373 张 >500 KB PNG 执行无损 RGBA 重压，实减 **51,664,839 字节**（~51.66 MB，RGBA 逐像素零差异；复跑 `--dry-run` 确认 `saved_bytes=0`）。

### Wave 21 — Task AF6 · P1：QA 与资源工具单元测试套件 `tools/test_qol_and_asset_tools.py`
- **分支提交**：`268d8df8aec10e6007e5cbe3f06260033c25eb30`
- **改动文件**：`tools/test_qol_and_asset_tools.py`（新增）、`tools/optimize_ui_pngs.py`（修复外部目录 `--dir` 打印 `relative_to`）
- **改动摘要**：新增 7 项 `tempfile` 隔离 `unittest` 用例（覆盖 4 个工具脚本 `py_compile`、`--dry-run`/RGBA 恒等/`SKIP_DIRS`/`--min-kb`、`audit_qol_and_save_gates` 实仓+合成 PO 测试、`audit_exploration_audio_coverage` 及 `export_offline_encyclopedia_html` 临时导出）。

### Wave 22 — Task AF7 · P1：`SkyWeatherObservatoryPanel` 打磨与 `audit_1230_integration_smoke.gd` 扩展
- **分支提交**：`251bbd677abfdd8b5d0c83de16bebafcd14ccf3e` + `4552443fc401533da0b181c87495db370e87c5b3`
- **改动文件**：`gdscripts/scene/ui/sky_weather_observatory_panel.gd`、`tools/audit_1230_integration_smoke.gd`
- **改动摘要**：为 `SkyWeatherObservatoryPanel` 补齐 `AccessibilitySystem.is_reduce_flash()` 首帧静态预览守卫、`UI.BG_PANEL_CARD` 舞台配色、初始焦点与 `UI.t()` 词条（复用 `UI_BACK` + 安全回退，不改 `.po`）；`audit_1230_integration_smoke.gd` 新增 `_test_af4_panels()` 覆盖全部 6 个面板在 `eclipse_gold`/`parchment_retro`/`reduce_flash=true` 下的挂载释放零泄漏。

### Wave 23 — Task AF8 · P1：`assets/maps/` >200 KB PNG 无损体积优化
- **分支提交**：`d4ab0bf3c5a72a84e63dd0e06de51181930fdc12`
- **改动文件**：431 张 `assets/maps/**/*.png`
- **改动摘要**：对 `assets/maps/` 下 431 张 >200 KB PNG 执行无损 RGBA 重压，实减 **8,845,509 字节**（~8.85 MB，RGBA 逐像素零差异；复跑 `--dry-run` 确认 `saved_bytes=0`）。

### Wave 24 — Task AF9 · P1：`SaveDiagnosticsPanel` 卸载防护、`GuildSparringPanel` 防闪烁与 AF9 冒烟
- **分支提交**：`ecee9341dd41cb073e9ce2281f2262bdfc36ce4d`
- **改动文件**：`gdscripts/scene/ui/save_diagnostics_panel.gd`、`gdscripts/scene/ui/guild_sparring_panel.gd`、`tools/audit_1230_integration_smoke.gd`
- **改动摘要**：加固 `save_diagnostics_panel.gd` 的 `is_instance_valid(StoryManager)` 监听与 `tree_exiting` 断开；为 `guild_sparring_panel.gd` 演武特效补齐 `AccessibilitySystem.is_reduce_flash()` 与无头首帧静态守卫；`audit_1230_integration_smoke.gd` 新增 `_test_af9_panels()`。

### Wave 25 — Task AF10 · P2：`assets/monsters/` >= 200 KB PNG 无损体积优化收官
- **分支提交**：`a4e5e241047bece4eb6d02c855155dadd8a6817e`
- **改动文件**：45 张 `assets/monsters/**/*.png`
- **改动摘要**：对 `assets/monsters/` 下 45 张 >= 200 KB PNG 执行无损 RGBA 重压，实减 **1,537,724 字节**（~1.54 MB，RGBA 逐像素零差异；`assets/ui --min-kb 20` 因预估 <100 KB 按规范跳过）。

### 下午段与全天累计汇总指标
- **下午段无损 PNG 压缩小计**：AF2（55,013 B）+ AF5（51,664,839 B）+ AF8（8,845,509 B）+ AF10（1,537,724 B）= **62,103,085 字节（约 62.10 MB）**，全部经 Pillow RGBA 比特级零差异校验。
- **全天累计无损 PNG 压缩总计（含上午 T5/X4/Y2）**：**90,660,866 字节（约 90.66 MB）**。
- **全量门禁验证结果（隔离 `HOME`）**：
  - `python3 -m unittest discover -s tools -p "test_*.py" -v` -> **PASS**（7/7 tests OK）
  - `python3 tools/audit_exploration_audio_coverage.py` -> **PASS**（`errors=0`）
  - `python3 tools/audit_qol_and_save_gates.py` -> **PASS**（`flag_keys=638 po_keys=374 json_files=3799 res_refs=17355 audio_refs=117 loudness=219 rebind_actions=12 blip_chars=34 errors=0`）
  - `audit_title_and_release_gates.gd` -> **PASS**（`monsters=8433 missing_tex=0 missing_loc=0 qol_panels=7/7`）
  - `audit_1230_integration_smoke.gd` -> **PASS**（`world_necropolis=OK hub_esc_stack=OK save_qol=OK atlas_monsters=OK af4_panels=OK af9_panels=OK leaks=0`）
