import{d as J,j as q,G as z,b as d,l as n,aj as Y,a2 as m,a1 as a,a0 as P,_ as l,$ as u,J as X,I as Q,ai as W,a3 as H,a4 as b,r as v,k as _,R as K,av as $,Z,aB as ee,at as ne,o as p,am as te,ao as se,az as oe,ax as ae,a5 as ie}from"./index-CNrNFqhQ.js";import{u as re}from"./use-message-Bxz1m1vj.js";import{m as ce}from"./marked.esm-CH_fM974.js";import{v as le}from"./controlId-CfzeKGxY.js";/* empty css                          */const de="# `configs/` 配置文件说明\n\n本目录存放一代桌面端（Godot `4.6.3.stable.official.7d41c59c4`）的标准配置文件模板。打包导出时应将本目录完整打入发行包（见 `export_manifest.json`），运行后客户端将默认模板同步至用户可写目录 `user://configs/` 进行持久化读写。\n\n| 文件 | 用途 |\n| :--- | :--- |\n| `engine_and_build.json` | Godot 4.6.3 引擎版本、`config_version`、渲染器、Autoload 与桌面端构建信息 |\n| `os_environment.json` | 用户的操作系统、CPU/GPU、屏幕分辨率、DPI 与运行时环境快照 |\n| `session_history.json` | 应用首次/最近打开时间、开始游戏/读档时间、退出时间、累计时长与最近会话记录 |\n| `user_profile.json` | 用户个人偏好配置（昵称、语言、画面分辨率/全屏、音量、战斗倍速、护眼无障碍） |\n| `official_docs_actions.json` | 官网/在线文档/更新日志/反馈链接配置，以及打开外链时的行为（暂停/静音/弹窗确认）与打开历史 |\n| `input_bindings.json` | 桌面端键盘、鼠标与手柄键位映射及死区偏好 |\n| `privacy_and_diagnostics.json` | 离线策略、隐私授权状态、本地诊断日志保留天数与更新检查渠道设置 |\n| `game_history.json` | 游戏版本更新历史、通关周目记录、章节里程碑、首领击破与存档操作日志 |\n| `plugins_components_ui.json` | 全部已启用 Godot 插件（8 个）、核心 Autoload/系统组件、UI 主题与界面模块清单 |\n| `open_source_licenses.json` | 已集成开源引擎（Godot 4.6.3）与第三方插件的真实 MIT/公有领域开源许可归属（打包合规必含） |\n| `open_source_ecosystem_refs.json` | 网上精选 Godot 4 商业友好（MIT）RPG 开源组件参考（Phantom Camera / LimboAI / Sound Manager / GUT） |\n| `asset_sources_and_credits.json` | 音效、BGM、像素图、特效、UI 与开源字体站点总录（机读版）及项目 `assets/` 目录映射 |\n| `ASSET_SOURCES.md` | 音效/BGM/像素图/特效/字体资源站点速查手册（人读 Markdown 版，附协议与商用说明） |\n| `project_development_profile.json` | 项目开发周期、立项时间、AI 开发工具（Antigravity/Codex/Cursor）与核心技术栈（机读版） |\n| `PROJECT_OVERVIEW.md` | 项目开发档案总览（人读 Markdown 版：立项时间、开发历时、AI 工具分工与技术栈） |\n| `export_manifest.json` | Godot 打包导出清单（`include_filter` 与必须随包发布的全部 `res://configs/*.json`） |\n\n## 打包注意\n- 在 Godot 导出预设（`export_presets.cfg`）的 **Resources → Filters to export non-resource files/folders** 中加入：`configs/*.json, configs/*.md`，即可保证打包时完整带入。\n- 所有 JSON 均包含 `schema_version`，方便后续版本平滑迁移。\n",me=`{
  "schema_version": 1,
  "description": "Godot 引擎版本、项目工程配置与桌面端构建发行信息",
  "project": {
    "name": "godot-2d-turn-based",
    "display_name": "星辉研习院 · 一代桌面版",
    "game_version": "1.0.0",
    "edition": "v1-desktop",
    "main_scene": "res://scene/ui/mainMenu/main_menu.tscn",
    "icon": "res://icon.svg"
  },
  "godot": {
    "config_version": 5,
    "engine_major_minor": "4.6",
    "engine_full_version": "4.6.3.stable.official.7d41c59c4",
    "features": [
      "4.6",
      "Forward Plus"
    ],
    "rendering_method": "forward_plus",
    "autoloads": [
      "GameEvents",
      "GameState",
      "SceneLoader",
      "AudioManager",
      "BetterTerrain",
      "Dialogic",
      "DatabaseManager",
      "StoryManager",
      "GameSettings"
    ]
  },
  "target_platforms": {
    "desktop_only": true,
    "supported_os": [
      "macOS",
      "Windows"
    ],
    "mobile_enabled": false
  },
  "build": {
    "channel": "stable",
    "built_at": "",
    "git_branch": "antigravity/starlight-academy-20261215",
    "git_commit": ""
  }
}
`,ue=`{
  "schema_version": 1,
  "description": "用户操作系统与桌面硬件运行环境快照（运行时自动采集并更新）",
  "os": {
    "name": "",
    "distribution": "",
    "version": "",
    "architecture": "",
    "locale": "zh_CN",
    "timezone": "Asia/Shanghai"
  },
  "hardware": {
    "cpu_model": "",
    "processor_count": 0,
    "gpu_vendor": "",
    "gpu_name": "",
    "rendering_driver": "forward_plus"
  },
  "display": {
    "screen_count": 1,
    "primary_resolution": {
      "width": 1920,
      "height": 1080
    },
    "window_resolution": {
      "width": 1280,
      "height": 720
    },
    "dpi_scale": 1.0,
    "refresh_rate_hz": 60
  },
  "runtime": {
    "engine": "Godot",
    "engine_major_minor": "4.6",
    "engine_version": "4.6.3.stable.official.7d41c59c4",
    "features": ["4.6", "Forward Plus"],
    "app_version": "1.0.0",
    "is_debug_build": false,
    "last_detected_at": ""
  }
}
`,pe=`{
  "schema_version": 1,
  "description": "客户端打开时间、开始游戏时间与会话生命周期记录",
  "timestamps": {
    "first_launched_at": "",
    "last_opened_at": "",
    "last_game_started_at": "",
    "last_new_game_at": "",
    "last_continue_save_at": "",
    "last_closed_at": ""
  },
  "counters": {
    "total_app_launches": 0,
    "total_game_starts": 0,
    "total_play_seconds": 0,
    "consecutive_days_played": 0
  },
  "current_session": {
    "session_id": "",
    "opened_at": "",
    "game_started_at": "",
    "entry_mode": "none",
    "active_save_slot": -1,
    "current_chapter": 0
  },
  "recent_sessions": []
}
`,_e=`{
  "schema_version": 1,
  "description": "用户个人配置文件（语言、视听、画面、无障碍与玩法偏好）",
  "profile": {
    "player_name": "星辉旅人",
    "preferred_locale": "zh",
    "auto_save_enabled": true,
    "auto_save_interval_minutes": 10,
    "confirm_before_quit": true
  },
  "video": {
    "window_mode": "windowed",
    "resolution": {
      "width": 1280,
      "height": 720
    },
    "vsync": true,
    "max_fps": 60,
    "pixel_snap": true,
    "ui_scale": 1.0
  },
  "audio": {
    "master_volume": 0.85,
    "bgm_volume": 0.75,
    "sfx_volume": 0.85,
    "ambience_volume": 0.65,
    "mute_when_unfocused": true
  },
  "gameplay": {
    "battle_speed_multiplier": 1,
    "dialogue_text_speed": "normal",
    "remember_battle_cursor": true,
    "v1_focus_mode": true
  },
  "accessibility": {
    "reduce_flash": false,
    "screen_shake_enabled": true,
    "high_contrast_ui": false,
    "large_font_mode": false
  }
}
`,ge=`{
  "schema_version": 1,
  "description": "打开游戏官网门户、二十七卷技术白皮书、子游戏页面与开源仓库时的行为配置与操作记录",
  "links": {
    "portal_repository": "https://github.com/mhxy13867806343/game-ffs-main",
    "official_website": "https://mhxy13867806343.github.io/game-ffs-main/#/",
    "vble_home": "https://mhxy13867806343.github.io/game-ffs-main/#/vble",
    "online_docs": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs",
    "doc_vol25_master_gdd": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT",
    "doc_vol26_dev_spec": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/26_LATEST_DEV_SPEC",
    "doc_vol27_monsters_spec": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC",
    "core_systems": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/systems",
    "patch_notes": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/updates",
    "feather_home": "https://mhxy13867806343.github.io/game-ffs-main/#/feather",
    "feather_play": "https://mhxy13867806343.github.io/game-ffs-main/#/feather/play",
    "feather_stages": "https://mhxy13867806343.github.io/game-ffs-main/#/feather/stages",
    "feather_doc": "https://mhxy13867806343.github.io/game-ffs-main/#/feather/doc",
    "ai_h5_games": "https://mhxy13867806343.github.io/ai-h5-games/"
  },
  "behavior": {
    "open_method": "system_browser",
    "confirm_external_link": true,
    "pause_game_on_open": true,
    "mute_audio_on_open": true,
    "copy_url_on_failure": true,
    "show_toast_feedback": true
  },
  "history": {
    "total_opens": 0,
    "last_opened_key": "",
    "last_opened_url": "",
    "last_opened_at": "",
    "recent_actions": []
  }
}
`,he=`{
  "schema_version": 1,
  "description": "桌面端键盘、鼠标与手柄键位偏好配置",
  "keyboard": {
    "move_up": ["W", "Up"],
    "move_down": ["S", "Down"],
    "move_left": ["A", "Left"],
    "move_right": ["D", "Right"],
    "confirm": ["Enter", "Space", "Z"],
    "cancel": ["Escape", "X", "Backspace"],
    "open_menu": ["Tab", "M", "Escape"],
    "dash": ["Shift"],
    "quick_save": ["F5"],
    "toggle_fullscreen": ["F11"]
  },
  "gamepad": {
    "enabled": true,
    "deadzone": 0.2,
    "vibration_enabled": true,
    "button_layout": "xbox"
  },
  "mouse": {
    "click_to_interact": true,
    "right_click_cancel": true,
    "scroll_wheel_sensitivity": 1.0
  }
}
`,fe=`{
  "schema_version": 1,
  "description": "本地诊断日志、隐私合规、离线策略与版本检查配置",
  "privacy": {
    "offline_only_mode": true,
    "allow_anonymous_telemetry": false,
    "allow_crash_report_upload": false,
    "eula_accepted": false,
    "eula_accepted_at": ""
  },
  "diagnostics": {
    "log_level": "info",
    "enable_file_logging": true,
    "max_log_files": 5,
    "retention_days": 14,
    "record_fps_spikes": false
  },
  "updates": {
    "check_updates_on_launch": false,
    "release_channel": "stable",
    "last_checked_at": "",
    "ignored_version": ""
  }
}
`,be=`{
  "schema_version": 1,
  "description": "游戏版本演进历史、玩家通关周目记录、章节足迹与关键事件日志",
  "release_changelog": [
    {
      "version": "1.0.0",
      "date": "2026-12-23",
      "engine": "Godot 4.6.3.stable.official.7d41c59c4",
      "summary": "一代桌面端完整版：30章主线至终局混沌、49职业、体验与辅助中心分类搜索、策略工具与休闲小游戏全收录"
    }
  ],
  "playthrough_summary": {
    "clear_count": 0,
    "highest_chapter_reached": 0,
    "first_cleared_at": "",
    "last_cleared_at": "",
    "fastest_clear_seconds": 0,
    "unlocked_endings": []
  },
  "chapter_milestones": [],
  "boss_defeat_history": [],
  "save_activity_log": [],
  "important_events": []
}
`,ve=`{
  "schema_version": 1,
  "description": "项目所用的全部 Godot 插件、核心功能组件、数据/音频中间件与 UI 体系清单",
  "plugins": [
    {
      "id": "anthonyec.camera_preview",
      "name": "Little Camera Preview",
      "version": "1.3",
      "author": "Anthony Cossins",
      "enabled": true,
      "scope": "editor",
      "config_path": "res://addons/anthonyec.camera_preview/plugin.cfg",
      "purpose": "编辑器内 2D/3D 相机画中画实时预览"
    },
    {
      "id": "at-icons",
      "name": "@icons",
      "version": "1.4.0",
      "author": "Voxy & SuperDuperSword",
      "enabled": true,
      "scope": "editor",
      "config_path": "res://addons/at-icons/plugin.cfg",
      "purpose": "自定义节点开源图标与选择器"
    },
    {
      "id": "better-terrain",
      "name": "BetterTerrain",
      "version": "4.x",
      "author": "Portponky",
      "enabled": true,
      "scope": "editor_and_runtime",
      "config_path": "res://addons/better-terrain/plugin.cfg",
      "purpose": "TileMap/TileSet 增强型自动地形拼接"
    },
    {
      "id": "dialogic",
      "name": "Dialogic",
      "version": "2.0-Alpha-21 WIP (Godot 4.5+)",
      "author": "Jowan, Emi, Cake, Zak et al.",
      "enabled": true,
      "scope": "editor_and_runtime",
      "config_path": "res://addons/dialogic/plugin.cfg",
      "purpose": "剧情对话、角色立绘与时间线演出框架"
    },
    {
      "id": "godot-sqlite",
      "name": "Godot SQLite",
      "version": "4.7",
      "author": "Piet Bronders & Jeroen De Geeter",
      "enabled": true,
      "scope": "runtime",
      "config_path": "res://addons/godot-sqlite/plugin.cfg",
      "purpose": "本地 SQLite 数据库引擎封装（支撑 db/database/game.db）"
    },
    {
      "id": "project-time-tracker",
      "name": "Project Time Tracker",
      "version": "2.0.8",
      "author": "Fifut",
      "enabled": true,
      "scope": "editor",
      "config_path": "res://addons/project-time-tracker/plugin.cfg",
      "purpose": "编辑器开发工时统计"
    },
    {
      "id": "qframework",
      "name": "QFramework",
      "version": "custom",
      "author": "QFramework",
      "enabled": true,
      "scope": "runtime",
      "config_path": "res://addons/qframework/framework/plugin.cfg",
      "purpose": "模块化架构与事件解耦基础框架"
    },
    {
      "id": "rpg_foundation",
      "name": "RPG Foundation",
      "version": "0.1.0",
      "author": "Project Team",
      "enabled": true,
      "scope": "editor_and_runtime",
      "config_path": "res://addons/rpg_foundation/plugin.cfg",
      "purpose": "2D 回合制 RPG 项目基础辅助工具集"
    }
  ],
  "core_components": {
    "autoload_singletons": [
      { "name": "GameEvents", "path": "res://gdscripts/autoload/game_events.gd", "role": "全局事件总线" },
      { "name": "GameState", "path": "res://gdscripts/autoload/game_state.gd", "role": "全局状态、金币、队伍与 FLAG 存档读写" },
      { "name": "SceneLoader", "path": "res://gdscripts/autoload/scene_loader.gd", "role": "场景切换与转场加载器" },
      { "name": "AudioManager", "path": "res://gdscripts/autoload/audio_manager.gd", "role": "BGM/SFX/环境声景播放与资源缓存释放" },
      { "name": "BetterTerrain", "path": "res://addons/better-terrain/BetterTerrain.gd", "role": "运行期地形查询与拼接" },
      { "name": "Dialogic", "path": "uid://ds2q0uclmolvu", "role": "剧情对话与立绘演出引擎" },
      { "name": "DatabaseManager", "path": "res://gdscripts/autoload/database_manager.gd", "role": "SQLite 本地数据库访问层" },
      { "name": "StoryManager", "path": "res://gdscripts/autoload/story_manager.gd", "role": "主线章节推进与剧情状态机" },
      { "name": "GameSettings", "path": "res://gdscripts/autoload/game_settings.gd", "role": "玩家设置与桌面偏好管理" }
    ],
    "gameplay_subsystems": [
      "ATB/回合制战斗引擎（含 49 职业、黑白时召法术、30 青魔法、50 炼金配方、50 驭兽与 9 合体技）",
      "Pixelfx 85 组特效词典与 308 组 SpriteFrames 技能动画管线",
      "三语本地化系统（localization/*.po，支持 zh / en / ja）",
      "无障碍与护眼系统（AccessibilitySystem：防闪烁、高对比度、桌面预设）",
      "一代精简聚焦模式（V1FocusModeSystem）与飞空艇 12 据点快捷传送",
      "静态数据外置加载（DataLoader + json/static/）与 SQLite 持久化（db/database/game.db）"
    ],
    "script_inventory_snapshot": {
      "autoload_scripts": 17,
      "system_scripts": 1354,
      "ui_scripts": 871
    }
  },
  "ui_architecture": {
    "themes_and_chrome": [
      { "name": "RPGUITheme", "path": "res://gdscripts/core/ui/rpg_ui_theme.gd", "role": "全局复古 JRPG 主题样式" },
      { "name": "AcademyUITheme", "path": "res://gdscripts/scene/ui/academy_ui_theme.gd", "role": "研习院与体验中心面板皮肤、按钮与 Pixelfx 容器" },
      { "name": "GuildUITheme", "path": "res://gdscripts/scene/ui/guild_ui_theme.gd", "role": "冒险者公会面板皮肤与特效容器" },
      { "name": "PartyMenuChrome", "path": "res://gdscripts/scene/ui/partyMenu/party_menu_chrome.gd", "role": "队伍主菜单顶栏与统一按钮镀铬样式" }
    ],
    "scene_ui_modules": [
      { "id": "mainMenu", "path": "res://scene/ui/mainMenu/main_menu.tscn", "role": "标题主菜单" },
      { "id": "partySetup", "path": "res://scene/ui/partySetup/", "role": "新游戏五人建队与初始补给界面" },
      { "id": "hud", "path": "res://scene/ui/hud/", "role": "大地图与地城探索 HUD（含小地图与辅助齿轮）" },
      { "id": "partyMenu", "path": "res://scene/ui/partyMenu/", "role": "队伍菜单、装备/职业/魔法与三大功能大厅入口" },
      { "id": "shop", "path": "res://scene/ui/shop/", "role": "道具与装备商店界面" },
      { "id": "loadSave", "path": "res://scene/ui/loadSave/", "role": "多槽位存读档、筛选排序与通关档回看" },
      { "id": "taskModule", "path": "res://scene/ui/taskModule/", "role": "任务与支线追踪模块" },
      { "id": "decryptModule", "path": "res://scene/ui/decryptModule/", "role": "古代遗迹与机关解谜界面" },
      { "id": "textScroll", "path": "res://scene/ui/textScroll/", "role": "动态序章与滚动叙事界面" },
      { "id": "ending", "path": "res://scene/ui/ending/", "role": "片尾制作组字幕、通关纪念卡与 END 界面" },
      { "id": "ng_plus", "path": "res://scene/ui/ng_plus_page.tscn", "role": "多周目继承界面" },
      { "id": "fork_tower", "path": "res://scene/ui/fork_tower_split_dialog.tscn", "role": "分队塔分组界面" },
      { "id": "chocobo_race", "path": "res://scene/ui/chocobo_race_hud.tscn", "role": "竞速 HUD 界面" }
    ],
    "major_feature_hubs": [
      {
        "id": "academy_hub",
        "name": "星辉研习院",
        "entry": "res://gdscripts/scene/ui/partyMenu/academy_hub_menu.gd",
        "supports_v1_focus_mode": true
      },
      {
        "id": "guild_hub",
        "name": "冒险者公会",
        "entry": "res://gdscripts/scene/ui/partyMenu/guild_hub_menu.gd",
        "supports_v1_focus_mode": true
      },
      {
        "id": "qol_experience_hub",
        "name": "体验与辅助中心",
        "entry": "res://gdscripts/scene/ui/partyMenu/qol_experience_hub_menu.gd",
        "features": [
          "5 大分类标签页（主线指南 / 配装数值 / 图鉴速查 / 休闲游乐 / 创意桌面）",
          "关键词实时搜索框",
          "⭐ 常用置顶收藏夹（持久化存档）",
          "内置 62 项一代桌面端攻略、数值工具、图鉴与经典 JRPG 小游戏"
        ]
      }
    ]
  }
}
`,ye=`{
  "schema_version": 1,
  "description": "本项目实际集成的开源引擎与第三方开源插件许可证与归属清单（发行打包必含，可用于游戏内“开源许可与致谢”页面）",
  "engine": {
    "name": "Godot Engine",
    "version": "4.6.3.stable.official.7d41c59c4",
    "license": "MIT",
    "homepage": "https://godotengine.org/",
    "repository": "https://github.com/godotengine/godot",
    "copyright": "Copyright (c) 2014-present Godot Engine contributors. Copyright (c) 2007-2014 Juan Linietsky, Ariel Manzur."
  },
  "integrated_open_source_packages": [
    {
      "name": "Dialogic",
      "version": "2.0-Alpha-21 WIP (Godot 4.5+)",
      "license": "MIT",
      "repository": "https://github.com/dialogic-godot/dialogic",
      "authors": "Jowan, Emi, Cake, Zak and contributors",
      "usage": "剧情对话、角色立绘与时间线演出"
    },
    {
      "name": "Godot SQLite",
      "version": "4.7",
      "license": "MIT",
      "repository": "https://github.com/2shady4u/godot-sqlite",
      "authors": "Piet Bronders & Jeroen De Geeter",
      "usage": "本地 SQLite 数据库 GDExtension 封装"
    },
    {
      "name": "SQLite",
      "version": "3.x",
      "license": "Public Domain",
      "homepage": "https://www.sqlite.org/copyright.html",
      "authors": "D. Richard Hipp and SQLite contributors",
      "usage": "嵌入式本地关系型数据库"
    },
    {
      "name": "BetterTerrain",
      "version": "Godot 4.x",
      "license": "The Unlicense (Public Domain)",
      "repository": "https://github.com/Portponky/better-terrain",
      "authors": "Portponky",
      "usage": "TileMap/TileSet 增强型自动地形拼接"
    },
    {
      "name": "Little Camera Preview",
      "version": "1.3",
      "license": "MIT",
      "authors": "Anthony Cossins",
      "usage": "编辑器内 2D/3D 相机画中画预览（仅编辑器）"
    },
    {
      "name": "@icons",
      "version": "1.4.0",
      "license": "MIT",
      "authors": "Voxy & SuperDuperSword",
      "usage": "编辑器自定义节点开源图标集（仅编辑器）"
    },
    {
      "name": "Project Time Tracker",
      "version": "2.0.8",
      "license": "MIT",
      "authors": "Fifut",
      "usage": "编辑器开发工时统计（仅编辑器）"
    }
  ],
  "distribution_notes": [
    "发行桌面端安装包时，应保留本清单及 Godot/MIT 协议文本。",
    "所有已集成开源依赖均采用 MIT、The Unlicense 或 Public Domain 等商业友好协议。"
  ]
}
`,xe=`{
  "schema_version": 1,
  "description": "精选 Godot 4 商业友好（MIT）开源 RPG 生态组件参考库（供后续迭代或二代选型参考）",
  "curated_at": "2026-12-23",
  "recommended_addons": [
    {
      "name": "Phantom Camera",
      "category": "camera",
      "license": "MIT",
      "repository": "https://github.com/ramokz/phantom-camera",
      "docs": "https://phantom-camera.dev/",
      "use_case": "类似 Cinemachine 的 2D/3D 平滑运镜、区域边界限制、过场镜头切换与震屏"
    },
    {
      "name": "LimboAI",
      "category": "ai",
      "license": "MIT",
      "repository": "https://github.com/limbonaut/limboai",
      "use_case": "可视化行为树（Behavior Tree）与分层状态机，适合复杂首领 AI 与 NPC 日程"
    },
    {
      "name": "Godot Sound Manager",
      "category": "audio",
      "license": "MIT",
      "repository": "https://github.com/nathanhoad/godot_sound_manager",
      "use_case": "全局音频与 BGM 淡入淡出管理设计参考"
    },
    {
      "name": "GUT (Godot Unit Test)",
      "category": "testing",
      "license": "MIT",
      "repository": "https://github.com/bitwes/Gut",
      "use_case": "GDScript 自动化单元测试框架，适合伤害公式、背包与存档回归测试及 CI 集成"
    }
  ]
}
`,Ce=`{
  "schema_version": 1,
  "description": "开源与免费游戏素材站点总录（音效、BGM、像素精灵、地图瓦片、VFX 特效、字体）及本项目 assets/ 目录说明，方便团队与社区直接查阅",
  "audio_sfx_sources": [
    {
      "name": "Freesound",
      "url": "https://freesound.org/",
      "license": "Mixed (推荐筛选 Creative Commons 0 / CC0)",
      "commercial_use": true,
      "notes": "全球最大的音效与环境白噪音社区库，搜索时勾选 CC0 即可免署名商用"
    },
    {
      "name": "Kenney Audio",
      "url": "https://kenney.nl/assets?q=audio",
      "license": "CC0 1.0 (Public Domain)",
      "commercial_use": true,
      "notes": "100% CC0 商用免署名，含 UI 点击、RPG 战斗、脚步与科幻音效包"
    },
    {
      "name": "OpenGameArt Sound Effects",
      "url": "https://opengameart.org/art-search-advanced?field_art_type_tid%5B%5D=13",
      "license": "CC0 / CC-BY / GPL (按单个条目查看)",
      "commercial_use": true,
      "notes": "老牌开源游戏音效库，建议勾选 CC0 或 CC-BY 过滤"
    },
    {
      "name": "jsfxr (复古像素音效在线生成器)",
      "url": "https://sfxr.me/",
      "license": "MIT / Public Domain (生成音频归创作者所有)",
      "commercial_use": true,
      "notes": "浏览器一键生成 8-bit/16-bit 跳跃、受击、金币、升级、魔法等复古 WAV 音效"
    },
    {
      "name": "Pixabay Sound Effects",
      "url": "https://pixabay.com/sound-effects/",
      "license": "Pixabay Content License (免费可商用)",
      "commercial_use": true,
      "notes": "海量免费环境音、金属碰撞、自然风声与 UI 提示音"
    }
  ],
  "audio_bgm_sources": [
    {
      "name": "FreePD",
      "url": "https://freepd.com/",
      "license": "CC0 1.0 (Public Domain)",
      "commercial_use": true,
      "notes": "100% 公有领域免费背景音乐，按情绪/流派分类，商用无需署名"
    },
    {
      "name": "OpenGameArt Music",
      "url": "https://opengameart.org/art-search-advanced?field_art_type_tid%5B%5D=12",
      "license": "CC0 / CC-BY (按单个条目查看)",
      "commercial_use": true,
      "notes": "大量 JRPG 城镇、战斗、Boss 战循环 Chiptune 与交响风 BGM"
    },
    {
      "name": "Incompetech (Kevin MacLeod)",
      "url": "https://incompetech.com/music/royalty-free/music.html",
      "license": "CC-BY 4.0 (需在制作人员名单署名)",
      "commercial_use": true,
      "notes": "经典免版税游戏配乐库，按情绪与节奏筛选"
    },
    {
      "name": "Free Music Archive (FMA)",
      "url": "https://freemusicarchive.org/",
      "license": "CC-BY / CC0 (需筛选商业许可)",
      "commercial_use": true,
      "notes": "独立音乐人配乐归档，下载前请确认单个曲目的 CC 授权条款"
    },
    {
      "name": "itch.io Free Game Music",
      "url": "https://itch.io/game-assets/free/tag-music",
      "license": "Varies (CC0 / CC-BY / Custom)",
      "commercial_use": true,
      "notes": "大量 JRPG/像素风免费原声包，使用前请核对各自页面许可"
    }
  ],
  "pixel_art_and_sprite_sources": [
    {
      "name": "Kenney.nl",
      "url": "https://kenney.nl/assets",
      "license": "CC0 1.0 (Public Domain)",
      "commercial_use": true,
      "notes": "100% CC0，包含海量 2D 像素图、RPG 地图瓦片、UI 框体、图标与键鼠手柄按键图"
    },
    {
      "name": "OpenGameArt.org",
      "url": "https://opengameart.org/",
      "license": "CC0 / CC-BY / GPL (按单个条目查看)",
      "commercial_use": true,
      "notes": "最全的开源 2D RPG 角色精灵、怪物立绘、道具图标与瓦片集仓库"
    },
    {
      "name": "Liberated Pixel Cup (LPC) Generator",
      "url": "https://opengameart.org/content/liberated-pixel-cup-lpc-base-assets-sprites-map-tiles",
      "license": "CC-BY-SA 3.0 / GPL 3.0",
      "commercial_use": true,
      "notes": "统一画风的 2D RPG 人物行走图、换装部件与地图瓦片开源合集"
    },
    {
      "name": "itch.io Free Pixel Art (CC0)",
      "url": "https://itch.io/game-assets/free/tag-pixel-art/tag-cc0",
      "license": "CC0 / 详见各素材包说明",
      "commercial_use": true,
      "notes": "现代高质量 16-bit 像素地牢、城镇、图标与战斗特效包聚集地"
    },
    {
      "name": "0x72 Dungeon Tileset",
      "url": "https://0x72.itch.io/dungeontileset-ii",
      "license": "CC0 1.0 (Public Domain)",
      "commercial_use": true,
      "notes": "极受欢迎的 16×16 清晰像素地牢瓦片与角色怪物精灵"
    },
    {
      "name": "Lospec (像素调色板与规范参考)",
      "url": "https://lospec.com/palette-list",
      "license": "Free / Community",
      "commercial_use": true,
      "notes": "复古 8-bit/16-bit 像素调色板权威库，便于统一全游戏色彩风格"
    }
  ],
  "vfx_and_ui_sources": [
    {
      "name": "itch.io Free Pixel VFX Sprite Sheets",
      "url": "https://itch.io/game-assets/free/tag-vfx/tag-pixel-art",
      "license": "Varies (CC0 / CC-BY)",
      "commercial_use": true,
      "notes": "外部 Pixelfx 精灵表可配合本项目 tools/import_vfx_spritesheet.py 一键转为 128×128 透明帧与 SpriteFrames (.tres)"
    },
    {
      "name": "Kenney UI & Input Prompts",
      "url": "https://kenney.nl/assets/input-prompts",
      "license": "CC0 1.0 (Public Domain)",
      "commercial_use": true,
      "notes": "桌面端键盘/鼠标/Xbox/PlayStation/Switch 按键提示图标全集"
    }
  ],
  "font_sources": [
    {
      "name": "Fusion Pixel Font (缝合像素字体)",
      "url": "https://github.com/TakWolf/fusion-pixel-font",
      "license": "SIL OFL 1.1",
      "commercial_use": true,
      "notes": "极佳的开源多语像素字体（完整覆盖简体中文、日文与英文，适配 16-bit JRPG）"
    },
    {
      "name": "Google Fonts / Noto Sans CJK",
      "url": "https://fonts.google.com/noto",
      "license": "SIL OFL 1.1",
      "commercial_use": true,
      "notes": "高质量免费开源中日英无衬线字体，适合长文本、图鉴与桌面高分屏清晰阅读"
    }
  ],
  "project_local_assets_map": {
    "assets/audio/": "项目 BGM、战斗/UI 音效与环境声景及响度配置",
    "assets/ui/": "体验中心、图标、横幅与桌面端原创 16-bit 像素配图",
    "assets/academy/": "星辉研习院专属横幅与像素插图",
    "assets/guild/": "冒险者公会专属横幅与像素插图",
    "assets/effects/": "Pixelfx 粒子/光效精灵帧与动画资源",
    "assets/material/": "魔法、青魔法与技能 128×128 帧动画 SpriteFrames (.tres)",
    "assets/characters/": "五主角与 NPC 行走图/战斗精灵图",
    "assets/portraits/": "角色立绘与表情肖像",
    "assets/monsters/": "一代普通怪、精英怪与首领战斗像素图",
    "assets/tiles/": "城镇、世界大地图与地城瓦片集",
    "assets/fonts/": "游戏内嵌多语与像素字体",
    "assets/shaders/": "像素着色器与滤镜"
  }
}
`,we=`# 游戏素材与开源资源站点速查手册

本手册整理了制作与扩展本 2D 像素回合制 RPG 所需的**免费 / 开源 / 商用友好**音效、音乐、像素图、特效、UI 与字体网站，供团队成员或二次开发直接查阅（机读版本见 \`configs/asset_sources_and_credits.json\`）。

> **商用合规小贴士**：优先选用 **CC0**（公有领域，免费商用且免署名）或 **SIL OFL / MIT**；使用 **CC-BY** 素材时，请务必在游戏片尾制作人员名单及 \`configs/open_source_licenses.json\` 中保留原作者署名。

---

## 一、音效与环境声（SFX / Ambience）
| 站点 / 工具 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **Freesound** | https://freesound.org/ | 混合（请勾选 **CC0**） | 全球最大音效/环境声库，搜索筛选 CC0 即可免费商用 |
| **Kenney Audio** | https://kenney.nl/assets?q=audio | **CC0 1.0** | 100% 免署名商用，含 UI、RPG、脚步、战斗音效包 |
| **OpenGameArt SFX** | https://opengameart.org/ | CC0 / CC-BY | 老牌开源游戏音效库，按协议筛选 |
| **jsfxr** | https://sfxr.me/ | MIT / 开源工具 | 浏览器一键生成 8/16-bit 复古金币、受击、升级 WAV 音效 |
| **Pixabay Audio** | https://pixabay.com/sound-effects/ | Pixabay 免费商用 | 免费环境声、金属打击与界面提示音 |

## 二、背景音乐（BGM）
| 站点 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **FreePD** | https://freepd.com/ | **CC0 1.0** | 100% 公有领域背景音乐，按情绪分类，免署名商用 |
| **OpenGameArt Music** | https://opengameart.org/ | CC0 / CC-BY | 大量 JRPG 城镇、迷宫、Boss 战循环原声 |
| **Incompetech** | https://incompetech.com/music/royalty-free/music.html | CC-BY 4.0（需署名） | 经典免版税游戏配乐库，按情绪与节奏筛选 |
| **Free Music Archive** | https://freemusicarchive.org/ | CC0 / CC-BY | 独立音乐人免费配乐，下载前核对单曲协议 |
| **itch.io Free Music** | https://itch.io/game-assets/free/tag-music | 见各页面 | 丰富像素风 / 复古 JRPG 免费音乐包 |

## 三、像素图片、精灵与地图瓦片（Sprites & Tilesets）
| 站点 | 网址 | 常见协议 | 特点与用途 |
| :--- | :--- | :--- | :--- |
| **Kenney.nl** | https://kenney.nl/assets | **CC0 1.0** | 100% 免署名商用，RPG 瓦片、图标、UI、键位提示风格极统一 |
| **OpenGameArt.org** | https://opengameart.org/ | CC0 / CC-BY | 海量开源 2D RPG 角色、怪物、道具图标与地图瓦片 |
| **Liberated Pixel Cup (LPC)** | https://opengameart.org/content/liberated-pixel-cup-lpc-base-assets-sprites-map-tiles | CC-BY-SA / GPL | 统一画风的 2D RPG 角色换装行走图与地图瓦片 |
| **itch.io Free Pixel Art** | https://itch.io/game-assets/free/tag-pixel-art/tag-cc0 | CC0 / 见各包 | 现代 16-bit 精品地牢、城镇、道具与战斗精灵表 |
| **0x72 Dungeon Tileset** | https://0x72.itch.io/dungeontileset-ii | **CC0 1.0** | 经典 16×16 清晰像素地牢瓦片与怪物精灵 |
| **Lospec Palette List** | https://lospec.com/palette-list | 免费社区 | 复古 8/16-bit 像素调色板参考，统一美术色系 |

## 四、技能特效（VFX）与键鼠 UI 图标
- **patch-gg/pixelfx（本项目核心像素特效源）**：https://github.com/patch-gg/pixelfx （244+ 代码驱动像素特效，配合 \`tools/import_vfx_spritesheet.py\` 转为 128×128 \`SpriteFrames .tres\`）
- **FrameRonin**：https://frameronin.com/ （64/128/256px 透明像素特效序列帧补充）
- **haowg/GODOT-VFX-LIBRARY**：https://github.com/haowg/GODOT-VFX-LIBRARY （Godot 4 2D 粒子与战斗状态 Shader 库）
- **Jeff-FX-forge**：https://github.com/Smidle/Jeff-FX-forge （Godot 像素特效预设参考）
- **TextureCreate**：https://gameanimation.info/texture-create/ （程序化 Noise/Dissolve 贴图生成）
- **itch.io Free Pixel VFX**：https://itch.io/game-assets/free/tag-vfx/tag-pixel-art
- **Kenney Input Prompts（CC0）**：https://kenney.nl/assets/input-prompts （键盘、鼠标、Xbox/PS/Switch 全套按键图标）

## 附：本项目常用中文免费音效补充站（见仓库 \`README.md\`）
- **小森平免费音效**：https://taira-komori.net/freesoundtw.html
- **耳聆网**：https://www.ear0.com/
- **爱给网音效**：https://www.aigei.com/sound/class/

## 五、开源字体（Fonts）
- **Fusion Pixel Font（缝合像素字体，SIL OFL 1.1）**：https://github.com/TakWolf/fusion-pixel-font （完美支持中日英三语像素字）
- **Google Fonts / Noto Sans CJK（SIL OFL 1.1）**：https://fonts.google.com/noto （免费开源高清晰度中日英字体）
`,Se=`{
  "schema_version": 1,
  "description": "项目开发档案：立项与开发周期、所用 AI 开发工具与协作分工、核心技术栈与自动化工程管线",
  "project_identity": {
    "name": "godot-2d-turn-based",
    "display_name": "罪终幻想之太阳的毁灭 · 2D 像素回合制 JRPG（一代桌面版）",
    "genre": "2D 像素回合制角色扮演游戏（经典 JRPG）",
    "target_platform": "Desktop (macOS / Windows)",
    "portal_url": "https://mhxy13867806343.github.io/game-ffs-main/#/",
    "vble_url": "https://mhxy13867806343.github.io/game-ffs-main/#/vble",
    "docs_url": "https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs",
    "portal_repository": "https://github.com/mhxy13867806343/game-ffs-main"
  },
  "development_timeline": {
    "started_at": "2026-07-25",
    "first_commit_timestamp": "2026-07-25 22:04:49 +0800",
    "first_commit_hash": "a1d274bbe",
    "latest_milestone_date": "2026-12-23",
    "elapsed_days_to_date": 151,
    "elapsed_summary": "约 5 个月持续迭代（2026-07-25 至 2026-12-23）",
    "planned_delivery_date": "2027-03-01",
    "planned_post_delivery_testing": "2027-03-02 至 2027-07-06（多轮测试与三次线上测试调优）",
    "git_commits_snapshot": 5450
  },
  "ai_development_tools": [
    {
      "name": "Antigravity (Google DeepMind)",
      "role": "多智能体（Swarm）协同开发、UI/玩法工坊与发布质量守卫",
      "responsibilities": [
        "星辉研习院、冒险者公会与体验与辅助中心三大桌面端模块",
        "一代桌面端实用策略工具、全图鉴速查、经典 JRPG 休闲小游戏与大厅分类搜索重构",
        "17 项发布前全仓静态总检管线（tools/audit_release_readiness.py）",
        "原创 16-bit 像素配图生成、Pillow 无损压缩与 Pixelfx VFX 接入"
      ]
    },
    {
      "name": "OpenAI Codex",
      "role": "主线世界、剧情演出、战斗与底层数据架构并行开发",
      "responsibilities": [
        "30 章主线剧情、城镇/地城/支线与终战/片尾/END 流程",
        "动态序章、存读档筛选排序、通关纪念卡与游戏辅助齿轮",
        "GDScript 静态数据外置至 json/static/ 体系与无窗口隔离验证"
      ]
    },
    {
      "name": "Cursor",
      "role": "项目开发规则约束与辅助编辑（.cursor/rules/）",
      "responsibilities": [
        "战斗魔法 VFX 规范约束（magic-vfx-generation.mdc）与日常代码编辑辅助"
      ]
    }
  ],
  "technology_stack": {
    "game_engine": "Godot Engine 4.6.3.stable.official.7d41c59c4 (Forward Plus)",
    "languages": [
      "GDScript（游戏主逻辑、战斗、剧情、UI，4,185+ 份脚本）",
      "Python 3（资产切图、无损 PNG 压缩、17 项发布前静态审计工具链）",
      "GLSL / GDShader（像素视觉着色器）"
    ],
    "data_and_storage": [
      "SQLite（通过 godot-sqlite 4.7 读写 db/database/game.db）",
      "JSON 静态数据表（3,304+ 份配置，涵盖怪物、装备、职业、魔法、地图、剧情等）",
      "GNU gettext .po（zh / en / ja 三语国际化和词条对齐校验）"
    ],
    "frameworks_and_addons": [
      "Dialogic 2（对话与角色演出）",
      "BetterTerrain（TileMap 自动地形）",
      "QFramework（架构解耦）",
      "Pixelfx SpriteFrames（85 组词典 / 308 组战斗与 UI 帧动画）",
      "Pillow (PIL)（16-bit 像素素材处理与无损 PNG 压缩）"
    ],
    "engineering_and_devops": [
      "Git 双分支隔离协作（antigravity/* 与 codex/*）",
      "阿里云 Codeup 远程代码托管",
      "17 项全仓发布前静态自动化体检（地图门洞、动画、JSON、FLAG 唯一性、多语对齐、存档兼容、资源完整性、冲突标记等）"
    ]
  }
}
`,Ge=`# 项目开发档案（开发历程 · AI 工具 · 技术栈）

> 机读版本：\`configs/project_development_profile.json\`

## 一、什么时候开发 & 开发了多久
- **立项 / 首次提交**：\`2026-07-25\`（\`a1d274bbe\`）
- **当前主要开发里程碑**：\`2026-12-23\`（已持续迭代 **151 天 / 约 5 个月**，当前分支累计 **5,450 次提交**）
- **后续排期**：\`2027-03-01\` 完成正式开发交付验收；\`2027-03-02\` 至 \`2027-07-06\` 开展多轮测试与三次线上测试调优。

---

## 二、使用了哪些 AI 开发工具
本项目采用 **人机协同 + 多 AI 双轨并行** 的现代开发工作流：

1. **Antigravity（Google DeepMind）**
   - 负责多智能体（Swarm）并行研发、星辉研习院、冒险者公会、体验与辅助中心（分类搜索 + 60+ 策略工具/图鉴/休闲小游戏）、原创 16-bit 像素配图与无损压缩、Pixelfx 特效接入，以及 **17 项全仓发布前静态总检管线**。
2. **OpenAI Codex**
   - 双分支隔离并行开发，负责 30 章主线剧情、世界地图与地城、动态序章、最终战与片尾 END、存读档增强、游戏辅助齿轮、以及 GDScript 静态数据外置至 \`json/static/\`。
3. **Cursor**
   - 维护项目级规范规则（\`.cursor/rules/\`，如战斗魔法 VFX 尺寸与帧数规范）及日常代码编辑辅助。

---

## 三、核心技术栈一览
- **游戏引擎**：Godot Engine \`4.6.3.stable.official.7d41c59c4\`（\`Forward Plus\` 渲染器，\`config_version=5\`）
- **编程语言**：
  - **GDScript**：游戏逻辑、ATB 战斗、剧情与 UI（4,185+ 脚本）
  - **Python 3 + Pillow**：素材批处理、无损 PNG 压缩、精灵表切图与 17 项自动化发布体检
  - **GDShader**：2D 像素滤镜与画面效果
- **数据与多语**：
  - **SQLite**（\`godot-sqlite 4.7\` 驱动 \`db/database/game.db\`）
  - **JSON 数据驱动**（3,304+ 份怪物/职业/装备/魔法/地图/剧情表）
  - **GNU gettext \`.po\`**（中 / 英 / 日三语本地化对齐）
- **核心插件与中间件**：\`Dialogic 2\`、\`BetterTerrain\`、\`Godot SQLite 4.7\`、\`QFramework\`、\`RPG Foundation\`、\`Little Camera Preview\`、\`@icons\`、\`Project Time Tracker\`（详见 \`configs/plugins_components_ui.json\` 与 \`configs/open_source_licenses.json\`）
- **版本协作**：Git 双分支隔离开发 + 阿里云 Codeup 托管

---

## 四、官网与文档链接地址
> 以下正式地址已同步配置于 \`configs/official_docs_actions.json\`：

- **游戏首页门户仓库（GitHub）**：https://github.com/mhxy13867806343/game-ffs-main
- **在线预览体验（首页门户）**：https://mhxy13867806343.github.io/game-ffs-main/#/

### 《罪终幻想之太阳的毁灭》专区与技术文档
- **罪终幻想之太阳的毁灭（子页面）**：https://mhxy13867806343.github.io/game-ffs-main/#/vble
- **二十七卷技术白皮书大典**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs
- **游戏设计总纲大纲（VOL.25）**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/25_MASTER_GAME_DESIGN_DOCUMENT
- **全域研发规程规范（VOL.26）**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/26_LATEST_DEV_SPEC
- **跨界魔物全景大典（VOL.27）**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/docs/27_CROSS_WORLD_BOSSES_AND_MONSTERS_SPEC
- **核心架构与系统机制**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/systems
- **更新演进与时间线**：https://mhxy13867806343.github.io/game-ffs-main/#/vble/updates

### 同门户其他作品与合集
- **《裂空之羽》（子页面）**：https://mhxy13867806343.github.io/game-ffs-main/#/feather
- **《裂空之羽》试玩作战**：https://mhxy13867806343.github.io/game-ffs-main/#/feather/play
- **《裂空之羽》8 章 48 关战役**：https://mhxy13867806343.github.io/game-ffs-main/#/feather/stages
- **《裂空之羽》策划设计文档**：https://mhxy13867806343.github.io/game-ffs-main/#/feather/doc
- **AI H5 游戏合集**：https://mhxy13867806343.github.io/ai-h5-games/


`,Pe=`{
  "schema_version": 1,
  "description": "打包导出清单：确保 Godot 导出桌面版时将 configs/ 及核心配置文件一并打入发行包",
  "export_rules": {
    "godot_version": "4.6.3.stable.official.7d41c59c4",
    "include_filter": "configs/*.json, configs/*.md, json/**/*.json, localization/*.po, db/database/*.db",
    "pack_configs_into_pck": true,
    "copy_editable_defaults_to_user_dir": true,
    "user_writable_dir": "user://configs/"
  },
  "required_config_files": [
    "res://configs/engine_and_build.json",
    "res://configs/os_environment.json",
    "res://configs/session_history.json",
    "res://configs/user_profile.json",
    "res://configs/official_docs_actions.json",
    "res://configs/input_bindings.json",
    "res://configs/privacy_and_diagnostics.json",
    "res://configs/game_history.json",
    "res://configs/plugins_components_ui.json",
    "res://configs/open_source_licenses.json",
    "res://configs/open_source_ecosystem_refs.json",
    "res://configs/asset_sources_and_credits.json",
    "res://configs/project_development_profile.json",
    "res://configs/export_manifest.json"
  ]
}
`,c=[{name:"README.md",purpose:"configs/ 配置文件说明：目录用途、文件清单与打包注意",format:"md",content:de},{name:"engine_and_build.json",purpose:"Godot 4.6.3 引擎版本、config_version、渲染器、Autoload 与桌面端构建信息",format:"json",content:me},{name:"os_environment.json",purpose:"用户的操作系统、CPU/GPU、屏幕分辨率、DPI 与运行时环境快照",format:"json",content:ue},{name:"session_history.json",purpose:"应用首次/最近打开时间、开始游戏/读档时间、退出时间、累计时长与最近会话记录",format:"json",content:pe},{name:"user_profile.json",purpose:"用户个人偏好配置（昵称、语言、画面分辨率/全屏、音量、战斗倍速、护眼无障碍）",format:"json",content:_e},{name:"official_docs_actions.json",purpose:"官网/在线文档/更新日志/反馈链接配置，以及打开外链时的行为（暂停/静音/弹窗确认）与打开历史",format:"json",content:ge},{name:"input_bindings.json",purpose:"桌面端键盘、鼠标与手柄键位映射及死区偏好",format:"json",content:he},{name:"privacy_and_diagnostics.json",purpose:"离线策略、隐私授权状态、本地诊断日志保留天数与更新检查渠道设置",format:"json",content:fe},{name:"game_history.json",purpose:"游戏版本更新历史、通关周目记录、章节里程碑、首领击破与存档操作日志",format:"json",content:be},{name:"plugins_components_ui.json",purpose:"全部已启用 Godot 插件（8 个）、核心 Autoload/系统组件、UI 主题与界面模块清单",format:"json",content:ve},{name:"open_source_licenses.json",purpose:"已集成开源引擎（Godot 4.6.3）与第三方插件的真实 MIT/公有领域开源许可归属（打包合规必含）",format:"json",content:ye},{name:"open_source_ecosystem_refs.json",purpose:"网上精选 Godot 4 商业友好（MIT）RPG 开源组件参考（Phantom Camera / LimboAI / Sound Manager / GUT）",format:"json",content:xe},{name:"asset_sources_and_credits.json",purpose:"音效、BGM、像素图、特效、UI 与开源字体站点总录（机读版）及项目 assets/ 目录映射",format:"json",content:Ce},{name:"ASSET_SOURCES.md",purpose:"音效/BGM/像素图/特效/字体资源站点速查手册（人读 Markdown 版，附协议与商用说明）",format:"md",content:we},{name:"project_development_profile.json",purpose:"项目开发周期、立项时间、AI 开发工具（Antigravity/Codex/Cursor）与核心技术栈（机读版）",format:"json",content:Se},{name:"PROJECT_OVERVIEW.md",purpose:"项目开发档案总览（人读 Markdown 版：立项时间、开发历时、AI 工具分工与技术栈）",format:"md",content:Ge},{name:"export_manifest.json",purpose:"Godot 打包导出清单（include_filter 与必须随包发布的全部 res://configs/*.json）",format:"json",content:Pe}],ke={class:"configs-view max-w-7xl mx-auto space-y-6 px-3 sm:px-6 py-4"},je={class:"header-card p-5 sm:p-8 rounded-2xl bg-gradient-to-r from-blue-950/60 via-slate-900/80 to-cyan-950/60 border border-cyan-500/30 shadow-[0_0_30px_rgba(6,182,212,0.15)] relative overflow-hidden"},Me={class:"relative z-10 flex flex-col xl:flex-row xl:items-center justify-between gap-4"},Te={class:"min-w-0 flex-1"},De={class:"text-xs sm:text-sm text-gray-300 mt-2 max-w-3xl leading-relaxed"},Ie={class:"flex flex-wrap items-center gap-2 self-start xl:self-auto xl:max-w-[460px] xl:justify-end"},Ae={class:"grid grid-cols-1 lg:grid-cols-12 gap-4 items-start"},Fe={"aria-label":"配置文件列表",class:"lg:col-span-4 xl:col-span-3 space-y-2 lg:sticky lg:top-4 min-w-0"},Le={class:"text-[11px] text-gray-400 px-1","aria-live":"polite"},Re={tabindex:"0",role:"region","aria-label":"配置文件列表滚动区域",class:"configs-file-list space-y-1.5 max-h-[45vh] lg:max-h-[70vh] overflow-y-auto pr-1 rounded-xl"},Be={class:"flex items-center gap-2 p-2.5"},Ee=["aria-current","onClick"],Oe={class:"flex items-center gap-1.5"},Ue={class:"text-sm shrink-0","aria-hidden":"true"},Ne={class:"text-[10px] text-gray-400 mt-0.5 line-clamp-2 leading-snug"},Ve=["aria-label","onClick"],Je={key:0,class:"text-xs text-gray-400 p-3 text-center space-y-2",role:"status"},qe=["aria-label"],ze={class:"flex flex-col sm:flex-row sm:items-center justify-between gap-3 p-4 border-b border-slate-800/80"},Ye={class:"min-w-0"},Xe={class:"flex items-center gap-2 flex-wrap"},Qe={class:"font-mono text-sm sm:text-base font-bold text-white break-all"},We={class:"text-xs text-gray-400 mt-1"},He={class:"text-[11px] text-gray-400 mt-0.5 font-mono"},Ke={class:"flex flex-wrap items-center gap-2 shrink-0"},$e={role:"group","aria-label":"文件内容视图模式",class:"configs-mode-group inline-flex rounded-lg border border-slate-700 overflow-hidden text-xs"},Ze=["aria-pressed"],en=["aria-pressed"],nn={key:0,class:"p-3 sm:p-4"},tn=["aria-label"],sn={key:1,class:"p-3 sm:p-4"},on=["aria-label"],an=["aria-label"],rn=["innerHTML"],cn=J({__name:"ConfigsView",setup(ln){const k=oe(),D=se(),y=re(),j=v(null),x=v(""),r=v("formatted"),g=v(""),C=v(!1);let h,f;q(()=>{h&&clearTimeout(h),f&&clearTimeout(f)});const w=_(()=>{const t=k.query.file,e=Array.isArray(t)?t[0]:t;return c.some(i=>i.name===e)?e:c[0].name}),s=_(()=>c.find(t=>t.name===w.value)),I=_(()=>s.value.content.replace(/\n$/,"").split(`
`).length),S=_(()=>{const t=x.value.trim().toLowerCase();return t?c.filter(e=>e.name.toLowerCase().includes(t)||e.purpose.toLowerCase().includes(t)||e.content.toLowerCase().includes(t)):c});function A(t){t!==w.value&&D.replace({query:{...k.query,file:t}})}function F(){x.value="",K(()=>{var t,e;(e=(t=j.value)==null?void 0:t.focus)==null||e.call(t)})}z(w,()=>{r.value="formatted"});const L=_(()=>{if(s.value.format!=="json")return s.value.content;try{return JSON.stringify(JSON.parse(s.value.content),null,2)}catch{return s.value.content}}),R=_(()=>s.value.format!=="md"?"":ce.parse(s.value.content,{async:!1}));function B(t){return"./game-configs/"+encodeURIComponent(t.name)}async function M(t){try{if(navigator.clipboard&&window.isSecureContext)return await navigator.clipboard.writeText(t),!0}catch{}try{const e=document.createElement("textarea");e.value=t,e.setAttribute("readonly",""),e.style.position="fixed",e.style.opacity="0",document.body.appendChild(e),e.select();const i=document.execCommand("copy");return document.body.removeChild(e),i}catch{return!1}}async function T(t){await M(t.content)?(g.value=t.name,y.success("已复制 "+t.name+" 的内容到剪贴板"),h&&clearTimeout(h),h=setTimeout(()=>{g.value=""},2e3)):(y.error("复制失败，请切换到「原文」后手动选择复制"),r.value="raw")}async function E(){const t=c.map(i=>"===== configs/"+i.name+` =====
`+i.content.replace(/\n$/,"")).join(`

`);await M(t)?(C.value=!0,y.success("已复制全部 "+c.length+" 个配置文件的内容"),f&&clearTimeout(f),f=setTimeout(()=>{C.value=!1},2e3)):y.error("复制失败，请逐个文件复制")}return(t,e)=>{const i=$,O=Z("router-link"),U=ee,N=ne;return p(),d("div",ke,[n("div",je,[e[9]||(e[9]=n("div",{class:"absolute -right-12 -top-12 w-48 h-48 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none","aria-hidden":"true"},null,-1)),n("div",Me,[n("div",Te,[e[6]||(e[6]=Y('<div class="flex flex-wrap items-center gap-2 mb-2" data-v-108ebf2b><span class="px-2.5 py-0.5 rounded-full bg-cyan-500/20 text-cyan-300 font-mono font-bold text-xs border border-cyan-500/30 max-w-full break-words leading-snug" data-v-108ebf2b> GAME CONFIGS · configs/ </span><span class="text-xs text-gray-400 leading-snug" data-v-108ebf2b>一代桌面端标准配置文件</span></div><h1 class="text-2xl sm:text-3xl font-extrabold text-white tracking-tight flex items-start gap-2 leading-snug" data-v-108ebf2b><span class="shrink-0" aria-hidden="true" data-v-108ebf2b>🗂️</span><span class="min-w-0" data-v-108ebf2b>游戏配置文件</span></h1>',2)),n("p",De,[e[4]||(e[4]=m(" 展示游戏仓库 ",-1)),e[5]||(e[5]=n("code",{class:"configs-inline-code"},"configs/",-1)),m(" 目录下的全部 "+a(P(c).length)+" 个文件，内容与原文件逐字一致。每个文件都可以一键复制原文或下载原文件；页面底部分享栏可分享本页。 ",1)])]),n("div",Ie,[l(i,{type:"info",size:"medium",round:"",secondary:"",class:"shadow-md",onClick:E},{icon:u(()=>[...e[7]||(e[7]=[n("span",{"aria-hidden":"true"},"📋",-1)])]),default:u(()=>[m(" "+a(C.value?"已复制全部！":"复制全部文件"),1)]),_:1}),l(O,{custom:"",to:"/vble"},{default:u(({href:o,navigate:G,isExactActive:V})=>[l(i,{tag:"a",href:o,onClick:G,"aria-current":V?"page":void 0,size:"medium",round:"",tertiary:"",class:"vble-nav-link"},{default:u(()=>[...e[8]||(e[8]=[m("返回首页",-1)])]),_:1},8,["href","onClick","aria-current"])]),_:1})])])]),n("div",Ae,[n("aside",Fe,[X(l(U,{ref_key:"searchInputRef",ref:j,id:"configs-search-keyword",name:"configs-search-keyword","input-props":{id:"configs-search-keyword",name:"configs-search-keyword","aria-label":"搜索配置文件名称、用途或内容"},value:x.value,"onUpdate:value":e[0]||(e[0]=o=>x.value=o),clearable:"",placeholder:"搜索文件名、用途或内容…",size:"small"},null,8,["value"]),[[P(le)]]),n("div",Le,"共 "+a(S.value.length)+" / "+a(P(c).length)+" 个文件",1),n("div",Re,[(p(!0),d(Q,null,W(S.value,o=>(p(),d("div",{key:o.name,class:b(["configs-file-item rounded-xl border transition-all",o.name===s.value.name?"configs-file-item--active bg-cyan-500/15 border-cyan-400/70":"bg-slate-900/70 border-slate-800 hover:border-slate-600"])},[n("div",Be,[n("button",{type:"button",class:"configs-file-select flex-1 min-w-0 text-left cursor-pointer bg-transparent border-0 p-0 rounded-md","aria-current":o.name===s.value.name?"true":void 0,onClick:G=>A(o.name)},[n("div",Oe,[n("span",Ue,a(o.format==="json"?"🧾":"📄"),1),n("span",{class:b(["font-mono text-xs font-bold truncate",o.name===s.value.name?"text-cyan-200":"text-gray-200"])},a(o.name),3)]),n("div",Ne,a(o.purpose),1)],8,Ee),n("button",{type:"button",class:b(["configs-copy-btn shrink-0 px-2 py-1 rounded-md text-[10px] font-bold border cursor-pointer transition-colors",g.value===o.name?"configs-copy-btn--copied bg-emerald-500/20 border-emerald-400 text-emerald-300":"bg-slate-800 border-slate-700 text-cyan-300 hover:border-cyan-400"]),"aria-label":"复制 "+o.name,onClick:te(G=>T(o),["stop"])},a(g.value===o.name?"已复制":"复制"),11,Ve)])],2))),128)),S.value.length?H("",!0):(p(),d("div",Je,[e[10]||(e[10]=n("div",null,"没有匹配的文件",-1)),n("button",{type:"button",class:"configs-reset-search px-2.5 py-1 rounded-md text-[11px] font-bold border border-slate-700 bg-slate-800 text-cyan-300 hover:border-cyan-400 cursor-pointer",onClick:F},"清空搜索")]))])]),n("section",{"aria-label":"文件内容：configs/"+s.value.name,class:"configs-content-card lg:col-span-8 xl:col-span-9 min-w-0 rounded-2xl bg-[#111628]/90 border border-slate-800/80 shadow-lg overflow-hidden"},[n("div",ze,[n("div",Ye,[n("div",Xe,[n("span",Qe,"configs/"+a(s.value.name),1),l(N,{size:"small",type:s.value.format==="json"?"info":"success",round:""},{default:u(()=>[m(a(s.value.format.toUpperCase()),1)]),_:1},8,["type"])]),n("div",We,a(s.value.purpose),1),n("div",He,a(s.value.content.length)+" 字符 · "+a(I.value)+" 行",1)]),n("div",Ke,[n("div",$e,[n("button",{type:"button",class:b(["configs-mode-btn px-2.5 py-1 cursor-pointer border-0 transition-colors",r.value==="formatted"?"configs-mode-btn--active bg-cyan-500 text-slate-950 font-bold":"bg-slate-800 text-gray-300 hover:text-white"]),"aria-pressed":r.value==="formatted",onClick:e[1]||(e[1]=o=>r.value="formatted")},a(s.value.format==="json"?"格式化":"渲染"),11,Ze),n("button",{type:"button",class:b(["configs-mode-btn px-2.5 py-1 cursor-pointer border-0 transition-colors",r.value==="raw"?"configs-mode-btn--active bg-cyan-500 text-slate-950 font-bold":"bg-slate-800 text-gray-300 hover:text-white"]),"aria-pressed":r.value==="raw",onClick:e[2]||(e[2]=o=>r.value="raw")},"原文",10,en)]),l(i,{size:"small",type:"primary",round:"",onClick:e[3]||(e[3]=o=>T(s.value))},{default:u(()=>[m(a(g.value===s.value.name?"✅ 已复制":"📋 复制内容"),1)]),_:1}),l(i,{tag:"a",href:B(s.value),download:s.value.name,size:"small",secondary:"",round:"",class:"no-underline vble-nav-link"},{default:u(()=>[...e[11]||(e[11]=[m("⬇️ 下载原文件",-1)])]),_:1},8,["href","download"])])]),r.value==="raw"?(p(),d("div",nn,[n("pre",{tabindex:"0",role:"region","aria-label":"原文内容：configs/"+s.value.name,class:"config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]"},[n("code",null,a(s.value.content),1)],8,tn)])):s.value.format==="json"?(p(),d("div",sn,[n("pre",{tabindex:"0",role:"region","aria-label":"格式化 JSON 内容：configs/"+s.value.name,class:"config-pre m-0 p-2 rounded-lg text-[11px] sm:text-xs leading-relaxed font-mono text-gray-200 whitespace-pre overflow-auto max-h-[75vh]"},[n("code",null,a(L.value),1)],8,on)])):(p(),d("div",{key:2,tabindex:"0",role:"region","aria-label":"渲染文档内容：configs/"+s.value.name,class:"p-4 sm:p-6 overflow-auto max-h-[75vh]"},[n("div",{class:"config-markdown text-xs sm:text-sm text-gray-300 leading-relaxed",innerHTML:R.value},null,8,rn)],8,an))],8,qe)]),l(ae,{mode:"banner"})])}}}),gn=ie(cn,[["__scopeId","data-v-108ebf2b"]]);export{gn as default};
