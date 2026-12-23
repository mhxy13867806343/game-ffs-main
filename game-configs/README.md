# `configs/` 配置文件说明

本目录存放一代桌面端（Godot `4.6.3.stable.official.7d41c59c4`）的标准配置文件模板。打包导出时应将本目录完整打入发行包（见 `export_manifest.json`），运行后客户端将默认模板同步至用户可写目录 `user://configs/` 进行持久化读写。

| 文件 | 用途 |
| :--- | :--- |
| `engine_and_build.json` | Godot 4.6.3 引擎版本、`config_version`、渲染器、Autoload 与桌面端构建信息 |
| `os_environment.json` | 用户的操作系统、CPU/GPU、屏幕分辨率、DPI 与运行时环境快照 |
| `session_history.json` | 应用首次/最近打开时间、开始游戏/读档时间、退出时间、累计时长与最近会话记录 |
| `user_profile.json` | 用户个人偏好配置（昵称、语言、画面分辨率/全屏、音量、战斗倍速、护眼无障碍） |
| `official_docs_actions.json` | 官网/在线文档/更新日志/反馈链接配置，以及打开外链时的行为（暂停/静音/弹窗确认）与打开历史 |
| `input_bindings.json` | 桌面端键盘、鼠标与手柄键位映射及死区偏好 |
| `privacy_and_diagnostics.json` | 离线策略、隐私授权状态、本地诊断日志保留天数与更新检查渠道设置 |
| `game_history.json` | 游戏版本更新历史、通关周目记录、章节里程碑、首领击破与存档操作日志 |
| `plugins_components_ui.json` | 全部已启用 Godot 插件（8 个）、核心 Autoload/系统组件、UI 主题与界面模块清单 |
| `open_source_licenses.json` | 已集成开源引擎（Godot 4.6.3）与第三方插件的真实 MIT/公有领域开源许可归属（打包合规必含） |
| `open_source_ecosystem_refs.json` | 网上精选 Godot 4 商业友好（MIT）RPG 开源组件参考（Phantom Camera / LimboAI / Sound Manager / GUT） |
| `asset_sources_and_credits.json` | 音效、BGM、像素图、特效、UI 与开源字体站点总录（机读版）及项目 `assets/` 目录映射 |
| `ASSET_SOURCES.md` | 音效/BGM/像素图/特效/字体资源站点速查手册（人读 Markdown 版，附协议与商用说明） |
| `project_development_profile.json` | 项目开发周期、立项时间、AI 开发工具（Antigravity/Codex/Cursor）与核心技术栈（机读版） |
| `PROJECT_OVERVIEW.md` | 项目开发档案总览（人读 Markdown 版：立项时间、开发历时、AI 工具分工与技术栈） |
| `export_manifest.json` | Godot 打包导出清单（`include_filter` 与必须随包发布的全部 `res://configs/*.json`） |

## 打包注意
- 在 Godot 导出预设（`export_presets.cfg`）的 **Resources → Filters to export non-resource files/folders** 中加入：`configs/*.json, configs/*.md`，即可保证打包时完整带入。
- 所有 JSON 均包含 `schema_version`，方便后续版本平滑迁移。
