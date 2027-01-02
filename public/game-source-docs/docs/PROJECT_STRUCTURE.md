# Project Structure

当前分支在最小 2D 骨架上继续加探索、战斗和数据，不是空项目。

```text
res://
├── addons/          # Godot 插件
├── assets/          # 美术、音频、字体（含 maps/ 探索瓦片、monsters/ 立绘、audio/ 环境声）
├── db/              # SQLite 数据库
├── docs/            # 项目文档
├── game/            # 玩法说明（world/battle 规范，运行时对照副本）
├── gdscripts/       # 项目脚本（autoload、core、scene、systems、gdconst、gdvar）
├── json/            # JSON 配置（含 maps/ 场景布局、monsters/ 普通怪目录、story/、puzzle/）
├── data/            # 中间数据和资源清单
├── localization/    # 多语言文本
├── news-world/      # 设计原文、导航白皮书、落地计划与来源索引
├── scene/           # 场景 .tscn
├── tests/           # 测试
├── tools/           # 项目工具脚本
└── project.godot
```

设计入口：`news-world/README.md`。落地进度：`news-world/IMPLEMENTATION_PLAN.md`。
30章节与场景生成规则：`docs/CHAPTER_AND_SCENE_GENERATION_SPEC.md`。

## GDScript 分层

```text
gdscripts/
├── autoload/        # Godot 全局单例入口，只承载跨场景状态和服务入口
├── core/            # 跨玩法、跨场景复用的基础能力，例如 UI 工具、数学、节点和场景工具
├── data/            # 运行时数据结构与配置数据适配
├── models/          # QFramework 模型层，保存领域状态
├── systems/         # QFramework 系统层，处理战斗、状态、解密等领域规则
├── commands/        # QFramework 命令层，封装一次性业务动作
├── queries/         # QFramework 查询层，封装只读状态查询
├── scene/           # 具体场景脚本，只组织节点、输入和页面展示
├── theme/           # 特定主题或可复用主题控件脚本
├── gdconst/         # companion 常量脚本，保存函数外 const 和 enum
└── gdvar/           # companion 变量脚本，保存函数外 var、@export、@onready
```

`gdscripts/core/ui/` 用于放跨多个界面复用的 UI 基础工具，例如 `RpgUiTheme`。具体页面脚本仍保留在 `gdscripts/scene/...`，避免场景层反向承载全项目共享能力。
