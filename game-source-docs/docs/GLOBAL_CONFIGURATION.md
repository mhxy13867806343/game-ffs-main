# Global Configuration

项目基础全局配置集中在 `project.godot`、`autoload/`、`addons/` 和 `tools/configure_project_defaults.gd`。

## Plugins

- `@icons`: 位于 `res://addons/at-icons/`，已在项目设置中启用。
- `Dialogic`: 位于 `res://addons/dialogic/`，已在项目设置中启用。
- `Godot SQLite`: 位于 `res://addons/godot-sqlite/`，已在项目设置中启用。
- `Gut`: 位于 `res://addons/gut/`，已在项目设置中启用。
- `qframework`: 位于 `res://addons/qframework/framework/`，已在项目设置中启用。
- `RPG Foundation`: 位于 `res://addons/rpg_foundation/`，已在项目设置中启用。
- `Camera Preview`: 位于 `res://addons/anthonyec.camera_preview/`，已在项目设置中启用。
- `Better Terrain`: 位于 `res://addons/better-terrain/`，已在项目设置中启用。
- `Project Time Tracker`: 位于 `res://addons/project-time-tracker/`，已在项目设置中启用。

## Autoload

- `GameEvents`: `res://gdscripts/autoload/game_events.gd` — 全局信号总线。
- `GameState`: `res://gdscripts/autoload/game_state.gd` — 游戏状态、队伍数据和暂停控制。
- `SceneLoader`: `res://gdscripts/autoload/scene_loader.gd` — 场景切换服务。
- `AudioManager`: `res://gdscripts/autoload/audio_manager.gd` — 音频播放服务。
- `BetterTerrain`: `res://addons/better-terrain/BetterTerrain.gd` — 地形瓦片生成与图层管理。
- `Dialogic`: `*uid://ds2q0uclmolvu` — 对话系统入口。
- `DatabaseManager`: `res://gdscripts/autoload/database_manager.gd` — SQLite 数据库查询与管理。

## Display & Resolution

- 视口尺寸：1280 × 1080
- 缩放模式：`canvas_items`
- 主入口场景：`res://scene/ui/mainMenu/main_menu.tscn`

## Input Actions

- `move_up`: W / Up
- `move_down`: S / Down
- `move_left`: A / Left
- `move_right`: D / Right
- `confirm`: Z / Enter / Space
- `cancel`: X / Escape
- `menu`: Tab / I
- `interact`: E
- `run`: Shift
- `debug_toggle`: F3
- `dialogic_default_action`: Enter / Space / X / 鼠标左键

## Defaults Script

需要重写默认输入和窗口设置时运行：

```bash
/Applications/Godot.app/Contents/MacOS/Godot --headless --path . --script res://tools/configure_project_defaults.gd
```
