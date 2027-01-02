# 游戏特效与动画素材选型及接入指南

本文档针对用户提供的 7 个特效/动画资源站点与工具，结合本项目（Godot 4 2D 回合制像素 RPG）的实际需求，提供**素材过滤准则**与**落地保存方案**。

---

## 一、资源库适用性与过滤评估

本项目为 **2D 经典像素风格回合制 RPG**，战斗表现以 128×128 像素序列帧（`SpriteFrames`）、2D 粒子系统与轻量着色器为主。因此素材**严禁盲目全量下载**，必须严格按需筛选。

| 序号 | 资源名称 / 链接 | 类型 | 本项目适用性 | 处理策略 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **[0everey 动作工作台](https://0everey.github.io/motion-room/workbench.html)** | 3D 骨骼动作库（FBX） | ❌ **不适合直接导入** | **坚决不下载**。项目为纯 2D 像素，FBX 骨骼无法直接用于 2D Sprite，且文件体积巨大。仅可在离线阶段借助 Blender 烘焙成 2D 像素序列帧后再引入。 |
| 2 | **[TextureCreate](https://gameanimation.info/texture-create/)** | 网页程序化贴图生成器 | ⚠️ **按需导出贴图** | 用于生成战斗消散、传送门旋涡、受击扭曲的 Noise/Dissolve 贴图，保存至 `assets/shaders/textures/`，供 Shader 采样。 |
| 3 | **[Jeff-FX-forge](https://github.com/Smidle/Jeff-FX-forge)** | Godot 像素特效预设库 | ⚠️ **参考与单体提取** | 只按需提取单个具体的 `.tscn` 粒子或 `.gdshader`，不要全量克隆进仓库。 |
| 4 | **[haowg/GODOT-VFX-LIBRARY](https://github.com/haowg/GODOT-VFX-LIBRARY)** | Godot 4 2D 粒子与 Shader 库 | ✅ **强烈推荐（底层系统）** | 提取其通用的战斗状态 Shader（如受击闪白 `hit_flash`、冰冻 `frozen`、中毒 `poison`），作为项目的全局战斗表现基础。 |
| 5 & 6 | **[patch-gg/pixelfx](https://github.com/patch-gg/pixelfx)** | 244+ 代码驱动像素特效库 | ✅ **核心契合（魔法技能）** | **最契合当前项目**。目前项目中高级魔法（如大暴雪、重力术、神圣、核爆）缺少动画，可直接渲染导出透明 Sprite Sheet 并接入。 |
| 7 | **[FrameRonin](https://frameronin.com/)** | 网页端 AI 像素特效库 | ✅ **核心契合（序列帧补充）** | 图库中的冰霜、爪击、地裂、水纹特效规格标明为 64/128/256px，可直接下载透明序列帧/GIF，放入项目魔法目录。 |

---

## 二、素材保存与落地的标准化流程

### 1. 魔法技能特效（来自 pixelfx / FrameRonin）
遵循项目已有的 `magic-vfx-generation.mdc` 规范：
- **尺寸规格**：128×128，透明背景 PNG。
- **帧数**：标准 6 帧（不循环，约 12 FPS）。
- **目录约定**：`assets/material/magic/<spell_id>/`
- **生成资源**：`<spell_id>_animation.tres`（`SpriteFrames` 资源）

#### 快捷导入工具
已为项目提供专用导入工具 `tools/import_vfx_spritesheet.py`：
```bash
# 示例：将下载的图集一键切片为 6 帧 128x128 透明 PNG 并自动生成 SpriteFrames .tres
python3 tools/import_vfx_spritesheet.py <spritesheet_path.png> <spell_id> --cols 6 --frames 6
```

#### 数据挂载
生成的动画资源路径需写入：
1. `json/magic/*.json` 中的对应魔法词条 `"animation": "res://assets/material/magic/<spell_id>/<spell_id>_animation.tres"`。
2. SQLite 数据库 `db/database/game.db` 的 `magic` 表中。

---

### 2. 状态异常与受击特效（来自 GODOT-VFX-LIBRARY）
- **路径**：`assets/shaders/vfx/`
- **用法**：
  - 提取 `hit_flash.gdshader`（受击瞬时闪白）
  - 提取 `freeze.gdshader` / `poison.gdshader`（冰冻覆霜、中毒变绿色阶）
  - 在战斗战斗角色节点（`BattleActor`）受击或获得异常状态时，动态给 SpriteMaterial 赋予对应 Shader。

---

### 3. 程序化噪波与遮罩（来自 TextureCreate）
- **导出格式**：灰度 PNG，尺寸 128×128 或 256×256。
- **保存路径**：`assets/shaders/textures/`
- **命名规范**：`noise_perlin_128.png`, `dissolve_mask_radial.png`。
