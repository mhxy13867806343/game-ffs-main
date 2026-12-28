# 项目开发档案（开发历程 · AI 工具 · 技术栈）

> 机读版本：`configs/project_development_profile.json`

## 一、什么时候开发 & 开发了多久
- **立项 / 首次提交**：`2026-07-25`（`a1d274bbe`）
- **当前主要开发里程碑**：`2026-12-23`（已持续迭代 **151 天 / 约 5 个月**，当前分支累计 **5,450 次提交**）
- **后续排期**：`2027-03-01` 完成正式开发交付验收；`2027-03-02` 至 `2027-07-06` 开展多轮测试与三次线上测试调优。

---

## 二、使用了哪些 AI 开发工具
本项目采用 **人机协同 + 多 AI 双轨并行** 的现代开发工作流：

1. **Antigravity（Google DeepMind）**
   - 负责多智能体（Swarm）并行研发、星辉研习院、冒险者公会、体验与辅助中心（分类搜索 + 60+ 策略工具/图鉴/休闲小游戏）、原创 16-bit 像素配图与无损压缩、Pixelfx 特效接入，以及 **17 项全仓发布前静态总检管线**。
2. **OpenAI Codex**
   - 双分支隔离并行开发，负责 30 章主线剧情、世界地图与地城、动态序章、最终战与片尾 END、存读档增强、游戏辅助齿轮、以及 GDScript 静态数据外置至 `json/static/`。
3. **Cursor**
   - 维护项目级规范规则（`.cursor/rules/`，如战斗魔法 VFX 尺寸与帧数规范）及日常代码编辑辅助。

---

## 三、核心技术栈一览
- **游戏引擎**：Godot Engine `4.6.3.stable.official.7d41c59c4`（`Forward Plus` 渲染器，`config_version=5`）
- **编程语言**：
  - **GDScript**：游戏逻辑、ATB 战斗、剧情与 UI（4,185+ 脚本）
  - **Python 3 + Pillow**：素材批处理、无损 PNG 压缩、精灵表切图与 17 项自动化发布体检
  - **GDShader**：2D 像素滤镜与画面效果
- **数据与多语**：
  - **SQLite**（`godot-sqlite 4.7` 驱动 `db/database/game.db`）
  - **JSON 数据驱动**（3,304+ 份怪物/职业/装备/魔法/地图/剧情表）
  - **GNU gettext `.po`**（中 / 英 / 日三语本地化对齐）
- **核心插件与中间件**：`Dialogic 2`、`BetterTerrain`、`Godot SQLite 4.7`、`QFramework`、`RPG Foundation`、`Little Camera Preview`、`@icons`、`Project Time Tracker`（详见 `configs/plugins_components_ui.json` 与 `configs/open_source_licenses.json`）
- **版本协作**：Git 双分支隔离开发 + 阿里云 Codeup 托管

---

## 四、官网与文档链接地址
> 以下正式地址已同步配置于 `configs/official_docs_actions.json`：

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


