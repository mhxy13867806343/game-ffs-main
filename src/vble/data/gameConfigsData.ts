// 一代桌面端 configs/ 目录原始文件（逐字收录，来源：本地游戏仓库 godot-2d-turn-based/configs）
import readme from '../../../public/game-configs/README.md?raw'
import engineAndBuild from '../../../public/game-configs/engine_and_build.json?raw'
import osEnvironment from '../../../public/game-configs/os_environment.json?raw'
import sessionHistory from '../../../public/game-configs/session_history.json?raw'
import userProfile from '../../../public/game-configs/user_profile.json?raw'
import officialDocsActions from '../../../public/game-configs/official_docs_actions.json?raw'
import inputBindings from '../../../public/game-configs/input_bindings.json?raw'
import privacyAndDiagnostics from '../../../public/game-configs/privacy_and_diagnostics.json?raw'
import gameHistory from '../../../public/game-configs/game_history.json?raw'
import pluginsComponentsUi from '../../../public/game-configs/plugins_components_ui.json?raw'
import openSourceLicenses from '../../../public/game-configs/open_source_licenses.json?raw'
import openSourceEcosystemRefs from '../../../public/game-configs/open_source_ecosystem_refs.json?raw'
import assetSourcesAndCredits from '../../../public/game-configs/asset_sources_and_credits.json?raw'
import assetSourcesMd from '../../../public/game-configs/ASSET_SOURCES.md?raw'
import projectDevelopmentProfile from '../../../public/game-configs/project_development_profile.json?raw'
import projectOverviewMd from '../../../public/game-configs/PROJECT_OVERVIEW.md?raw'
import exportManifest from '../../../public/game-configs/export_manifest.json?raw'

export interface GameConfigFile {
  name: string
  purpose: string
  format: 'json' | 'md'
  content: string
}

// 用途说明逐字取自 configs/README.md 的文件用途表
export const gameConfigFiles: GameConfigFile[] = [
  { name: 'README.md', purpose: 'configs/ 配置文件说明：目录用途、文件清单与打包注意', format: 'md', content: readme },
  { name: 'engine_and_build.json', purpose: 'Godot 4.6.3 引擎版本、config_version、渲染器、Autoload 与桌面端构建信息', format: 'json', content: engineAndBuild },
  { name: 'os_environment.json', purpose: '用户的操作系统、CPU/GPU、屏幕分辨率、DPI 与运行时环境快照', format: 'json', content: osEnvironment },
  { name: 'session_history.json', purpose: '应用首次/最近打开时间、开始游戏/读档时间、退出时间、累计时长与最近会话记录', format: 'json', content: sessionHistory },
  { name: 'user_profile.json', purpose: '用户个人偏好配置（昵称、语言、画面分辨率/全屏、音量、战斗倍速、护眼无障碍）', format: 'json', content: userProfile },
  { name: 'official_docs_actions.json', purpose: '官网/在线文档/更新日志/反馈链接配置，以及打开外链时的行为（暂停/静音/弹窗确认）与打开历史', format: 'json', content: officialDocsActions },
  { name: 'input_bindings.json', purpose: '桌面端键盘、鼠标与手柄键位映射及死区偏好', format: 'json', content: inputBindings },
  { name: 'privacy_and_diagnostics.json', purpose: '离线策略、隐私授权状态、本地诊断日志保留天数与更新检查渠道设置', format: 'json', content: privacyAndDiagnostics },
  { name: 'game_history.json', purpose: '游戏版本更新历史、通关周目记录、章节里程碑、首领击破与存档操作日志', format: 'json', content: gameHistory },
  { name: 'plugins_components_ui.json', purpose: '全部已启用 Godot 插件（8 个）、核心 Autoload/系统组件、UI 主题与界面模块清单', format: 'json', content: pluginsComponentsUi },
  { name: 'open_source_licenses.json', purpose: '已集成开源引擎（Godot 4.6.3）与第三方插件的真实 MIT/公有领域开源许可归属（打包合规必含）', format: 'json', content: openSourceLicenses },
  { name: 'open_source_ecosystem_refs.json', purpose: '网上精选 Godot 4 商业友好（MIT）RPG 开源组件参考（Phantom Camera / LimboAI / Sound Manager / GUT）', format: 'json', content: openSourceEcosystemRefs },
  { name: 'asset_sources_and_credits.json', purpose: '音效、BGM、像素图、特效、UI 与开源字体站点总录（机读版）及项目 assets/ 目录映射', format: 'json', content: assetSourcesAndCredits },
  { name: 'ASSET_SOURCES.md', purpose: '音效/BGM/像素图/特效/字体资源站点速查手册（人读 Markdown 版，附协议与商用说明）', format: 'md', content: assetSourcesMd },
  { name: 'project_development_profile.json', purpose: '项目开发周期、立项时间、AI 开发工具（Antigravity/Codex/Cursor）与核心技术栈（机读版）', format: 'json', content: projectDevelopmentProfile },
  { name: 'PROJECT_OVERVIEW.md', purpose: '项目开发档案总览（人读 Markdown 版：立项时间、开发历时、AI 工具分工与技术栈）', format: 'md', content: projectOverviewMd },
  { name: 'export_manifest.json', purpose: 'Godot 打包导出清单（include_filter 与必须随包发布的全部 res://configs/*.json）', format: 'json', content: exportManifest }
]
