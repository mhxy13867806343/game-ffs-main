# 全 30 章节架构与场景生成规则规范 (Chapter & Scene Generation Spec)

> **设计定位与核心法则**：  
> 本规范统摄游戏全 30 章节的宏观大篇章划分、微观章节光暗交替流转逻辑，以及基于此规则驱动的地图场景动态生成与渲染规范。  
> 游戏主线承载核心灵魂：光与暗双线视点交错并进、黄昏合流、终焉决战。

---

## 一、宏观三大阶段划分 (Macro Progression Eras)

整个游戏主线严格规划为 **全 30 章节**，划分为三大宏观篇章阶段：

```mermaid
graph LR
    P1["【第一阶段：光明篇】<br/>第 1 ～ 10 章<br/>光之纪元 · 永昼秩序与裂解之兆"] --> P2["【第二阶段：黑暗篇】<br/>第 11 ～ 20 章<br/>暗之纪元 · 永夜侵蚀与深渊试炼"]
    P2 --> P3["【第三阶段：综合结局篇】<br/>第 21 ～ 30 章<br/>合流纪元 · 双界拼贴与终焉湮灭"]
```

| 阶段 | 章节区间 | 篇章名称 | 世界舞台 | 核心叙事主题与世界状态 |
| :--- | :--- | :--- | :--- | :--- |
| **阶段一** | **第 1 ～ 10 章** | **光明篇** (Light Era) | 第一世界<br/>（永昼大陆） | 晨辉王命、神殿异变、世界一分为二。光之战士启程，暗之战士突围；初探龙栖岭、迷雾林、海角港口与烬堡废墟，秩序开始摇摇欲坠。 |
| **阶段二** | **第 11 ～ 20 章** | **黑暗篇** (Dark Era) | 第二世界<br/>（永夜大陆） | 帝国黑甲兵团压境、言昭表面牺牲、织造城工坊人体核心试验、沙月城游击与地下剧场、古王国遗迹挖掘与影乡寄生。暗之深渊与背叛交织。 |
| **阶段三** | **第 21 ～ 30 章** | **综合结局篇** (Merged & Finale Era) | 第三世界<br/>（融合世界 / 虚无裂隙） | 浮空秘法都米希迪亚、半面真相昭示、黄昏重逢（八人正式合流）；双界地貌拼贴、收集暗物质、铸造新原初晶石、突入永曜空甲帝都，终决战直面真凶言昭与虚无混沌。 |

---

## 二、微观章节交替与场景生成规则 (Micro Interleaved Generation Rules)

为避免单一阵营叙事的审美疲劳，并在关卡与地图生成中呈现强烈的视听对比，游戏在推进中遵循固定的**光暗场景交替生成算法**：

### 2.1 轮替法则公式

$$\mathbf{Pattern:}\quad [1 \text{ 光明}] \;\longrightarrow\; [2 \text{ 黑暗}] \;\longrightarrow\; [2 \text{ 光明}] \;\longrightarrow\; [2 \text{ 黑暗}] \;\longrightarrow\; \cdots$$

- **起点**：第 1 章为 **光明篇** 场景（1 章）。
- **后续周期**：以 **2 章黑暗 $\longleftrightarrow$ 2 章光明** 循环轮替驱动场景生成。
- **转折与终章**：进入第 21 章起，正式步入 **综合结局篇**，场景由单一的“纯光”或“纯暗”演化为**双界融合、黄昏合流与虚无裂隙**复合场景。

### 2.2 全 30 章节光暗属性与场景生成映射总表

| 章号 | 宏观篇章 | 交替轮次 | 章节篇章属性 | 队伍视点 | 场景环境与地貌类型 | 渲染色盘规范 | 核心地图 ID 范例 |
| :---: | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **01** | 光明篇 | 轮次 1 (光 1) | **光明篇** | 光之队 | 晨辉王都、神殿原野、启程通路 | 永昼暖金调 (`PALETTE_LIGHT`) | `chen_hui_palace`, `origin_temple` |
| **02** | 光明篇 | 轮次 1 (暗 2) | **黑暗篇** | 暗之队 | 谐律囚牢、外城废墟、帝国边境哨站 | 永夜幽紫调 (`PALETTE_DARK`) | `harmonia`, `harmonia_camp` |
| **03** | 光明篇 | 轮次 1 (暗 2) | **黑暗篇** | 暗之队 | 潜行荒原、帝国飞空艇甲板渗透 | 永夜幽紫调 (`PALETTE_DARK`) | `harmonia_airship` |
| **04** | 光明篇 | 轮次 2 (光 2) | **光明篇** | 光之队 | 龙栖险岭、苍茫山道、飞龙巢穴 | 永昼暖金调 (`PALETTE_LIGHT`) | `longqi_ridge`, `longqi_nest` |
| **05** | 光明篇 | 轮次 2 (光 2) | **光明篇** | 光之队 | 高风之塔、北脊天险、晨曦哨所 | 永昼暖金调 (`PALETTE_LIGHT`) | `gaofeng_tower`, `north_ridge` |
| **06** | 光明篇 | 轮次 2 (暗 2) | **黑暗篇** | 暗之队 | 迷雾幽林、永夜世界树根须通路 | 永夜幽紫调 (`PALETTE_DARK`) | `maze_wood`, `yggdrasil` |
| **07** | 光明篇 | 轮次 2 (暗 2) | **黑暗篇** | 暗之队 | 枯枝密营、仙林西径、隐秘树窟 | 永夜幽紫调 (`PALETTE_DARK`) | `yggdrasil_roots`, `withered_camp` |
| **08** | 光明篇 | 轮次 3 (光 2) | **光明篇** | 光之队 | 海角港镇、远洋码头、阳光海岸 | 永昼暖金调 (`PALETTE_LIGHT`) | `cape_town` |
| **09** | 光明篇 | 轮次 3 (光 2) | **光明篇** | 光之队 | 人鱼之湾、南湾船闸、蔚蓝浅海 | 永昼暖金调 (`PALETTE_LIGHT`) | `mermaid_bay`, `mermaid_undersea` |
| **10** | 光明篇 | 轮次 3 (暗 2) | **黑暗篇** | 暗之队 | 焦黑残骸、烬堡废墟、焦土前哨 | 永夜幽紫调 (`PALETTE_DARK`) | `ash_keep` |
| **11** | 黑暗篇 | 轮次 3 (暗 2) | **黑暗篇** | 暗之队 | 火矶城外围、黑甲军阵、熔岩暗室 | 永夜幽紫调 (`PALETTE_DARK`) | `ash_keep_inner`, `fire_rock_city` |
| **12** | 黑暗篇 | 轮次 4 (光 2) | **光明篇** | 光之队 | 帝国飞空艇夹层、浮云甲板（表面牺牲）| 永昼暖金调 (`PALETTE_LIGHT`) | `empire_airship`, `airship_deck` |
| **13** | 黑暗篇 | 轮次 4 (光 2) | **光明篇** | 光之队 | 织造城西门、魔导轻工外围、斗技场 | 永昼暖金调 (`PALETTE_LIGHT`) | `factory_city`, `factory_gate` |
| **14** | 黑暗篇 | 轮次 4 (暗 2) | **黑暗篇** | 暗之队 | 织造机密工坊、人体记忆回廊、深层冷库 | 永夜幽紫调 (`PALETTE_DARK`) | `factory_lab`, `memory_hall` |
| **15** | 黑暗篇 | 轮次 4 (暗 2) | **黑暗篇** | 暗之队 | 巨型战舰核心动力室、舰底管道 | 永夜幽紫调 (`PALETTE_DARK`) | `heliogabalus` |
| **16** | 黑暗篇 | 轮次 5 (光 2) | **光明篇** | 光之队 | 沙漠绿洲外围、治外法权都市外街 | 永昼暖金调 (`PALETTE_LIGHT`) | `sand_moon_gate`, `sand_moon_outer` |
| **17** | 黑暗篇 | 轮次 5 (光 2) | **光明篇** | 光之队 | 喧闹市集、沙月华丽舞厅与舞台 | 永昼暖金调 (`PALETTE_LIGHT`) | `sand_moon_stage` |
| **18** | 黑暗篇 | 轮次 5 (暗 2) | **黑暗篇** | 暗之队 | 沙月贫民黑街、地下赌场下水道 | 永夜幽紫调 (`PALETTE_DARK`) | `sand_moon_slum`, `sand_moon_drain` |
| **19** | 黑暗篇 | 轮次 5 (暗 2) | **黑暗篇** | 暗之队 | 古王国废都边陲、风化石林 | 永夜幽紫调 (`PALETTE_DARK`) | `old_kingdom` |
| **20** | 黑暗篇 | 阶段过渡收束 | **黑暗篇** | 暗之队 | 古王陵寝深处、圣堂占领军据点 | 永夜幽紫调 (`PALETTE_DARK`) | `old_kingdom_tomb` |
| **21** | 综合结局篇 | 终局合流篇 | **综合篇** (暗启) | 暗之队 | 影之孤岛、静谧渔村、黑水浅滩 | 永夜幽紫调 (`PALETTE_DARK`) | `shadow_isle` |
| **22** | 综合结局篇 | 终局合流篇 | **综合篇** (暗终) | 暗之队 | 影乡禁地深渊、寄生寄宿石窟 | 幽暗裂变调 (`PALETTE_DARK`) | `shadow_isle_cave` |
| **23** | 综合结局篇 | 终局合流篇 | **综合篇** (合流) | 全队合流 | 浮空秘法都米希迪亚、古代星台 | 黄昏融合调 (`PALETTE_TWILIGHT`) | `mysidia` |
| **24** | 综合结局篇 | 终局合流篇 | **综合篇** (合流) | 全队合流 | 鲁菲尼亚浮岛遗迹、半面镜殿 | 黄昏融合调 (`PALETTE_TWILIGHT`) | `lufenia_ruins` |
| **25** | 综合结局篇 | 终局合流篇 | **综合篇** (合流) | 全队合流 | 黄昏之界断裂带、双界交界原野 | 黄昏融合调 (`PALETTE_TWILIGHT`) | `twilight_world` |
| **26** | 综合结局篇 | 终局决战篇 | **综合篇** (决战) | 自由组队 | 世界八大裂口、撕裂虚空地带 | 裂隙混沌调 (`PALETTE_VOID`) | `world_rifts` |
| **27** | 综合结局篇 | 终局决战篇 | **综合篇** (决战) | 自由组队 | 原初祭坛、新晶石重铸神域 | 超然圣辉调 (`PALETTE_CRYSTAL`) | `new_crystal` |
| **28** | 综合结局篇 | 终局决战篇 | **综合篇** (决战) | 自由组队 | 永曜空甲帝都、魔导主炮核心防线 | 钢铁焦土调 (`PALETTE_EMPIRE`) | `empire_capital` |
| **29** | 综合结局篇 | 终局决战篇 | **综合篇** (决战) | 自由组队 | 次元之隙裂隙海、非之神殿王座 | 虚无深渊调 (`PALETTE_VOID`) | `rift`, `nil_palace` |
| **30** | 综合结局篇 | 终局决战篇 | **综合篇** (决战) | 自由组队 | 终焉虚无核心 $\longrightarrow$ 恢复的始源世界 | 虚无 $\to$ 晨辉重生 | `nil_world` $\to$ `restored_world` |

---

## 三、场景生成与渲染技术标准 (Scene Generation Technical Specs)

根据章节所赋予的属性（`LIGHT` / `DARK` / `MERGED` / `VOID`），场景加载与生成器严格按以下规则对地图实例（如 `story_map.tscn`）应用环境策略：

### 3.1 环境色盘与光影参数 (Visual Palettes)

```gdscript
# 场景生成器色彩调制定义 (CanvasModulate & Lighting)
const PALETTE_CONFIGS := {
    "LIGHT": {
        "modulate": Color(1.05, 1.02, 0.95, 1.0),    # 永昼暖金调，明亮清澈
        "shadow_color": Color(0.18, 0.16, 0.25, 0.45),
        "ambient_light": 1.1,
        "vignette": false,
        "bgm": "res://assets/audio/bgm/world_map_light.mp3",
        "hud_theme": "gold_classic"
    },
    "DARK": {
        "modulate": Color(0.70, 0.68, 0.88, 1.0),    # 永夜幽紫调，神秘幽冷
        "shadow_color": Color(0.08, 0.06, 0.18, 0.70),
        "ambient_light": 0.8,
        "vignette": true,
        "bgm": "res://assets/audio/bgm/world_map_dark.mp3",
        "hud_theme": "dark_runic"
    },
    "TWILIGHT": {
        "modulate": Color(0.95, 0.82, 0.86, 1.0),    # 黄昏重逢调，双界渐变金紫
        "shadow_color": Color(0.14, 0.10, 0.22, 0.55),
        "ambient_light": 0.95,
        "vignette": false,
        "bgm": "res://assets/audio/bgm/twilight_theme.mp3",
        "hud_theme": "twilight_merged"
    },
    "VOID": {
        "modulate": Color(0.55, 0.50, 0.75, 1.0),    # 次元裂隙与虚无终局调
        "shadow_color": Color(0.02, 0.01, 0.08, 0.85),
        "ambient_light": 0.65,
        "vignette": true,
        "bgm": "res://assets/audio/bgm/final_battle_void.mp3",
        "hud_theme": "chaos_abyss"
    }
}
```

### 3.2 场景生成器挂载与执行逻辑

1. **地图根场景承载**：
   - 除专属根场景（宁静村、始源神殿、大地图世界）外，所有章节地图均由 `scene/map/story_map.tscn` 统一动态生成与复用。
2. **章节驱动的自动换肤机制**：
   - 当地图加载时，查询当前章节号对应的 `chapter_type`：
     - 若为 `LIGHT`：自动载入草地绿、暖白石板瓦片贴图，启用朝阳方向光；
     - 若为 `DARK`：自动载入冷紫地衣、深黑玄武岩瓦片贴图，开启夜光薄雾与暗角着色器；
     - 若为 `MERGED`（综合结局篇）：开启拼贴碰撞层，生成浮空断崖与交错陆桥。
3. **队伍视点与控制权切换**：
   - 光明章节：激活 **光之队** 成员与前排模型；
   - 黑暗章节：激活 **暗之队** 成员与前排模型；
   - 综合结局篇（第 21~30 章）：解除队伍锁定，开放 8 人全阵容自由组合。
4. **剧情战役不可逃跑约束**：
   - 任何章节中的剧情 Boss 战役（标有 `encounter_id`），严格锁定不可逃跑（`can_escape = false`），并赋予剧情 Boss 专属光环与高亮血条。

---

## 四、文档与代码对应关系

| 规范项目 | 落地文件 / 配置路径 | 说明 |
| :--- | :--- | :--- |
| **章节与地图总表** | `game/world/STORY_PROGRESSION_AND_MAP_CATALOG.md` | 30 章主线节拍、Boss 与地图定义对照 |
| **运行时剧情与地图** | `gdscripts/scene/world/story_map_data.gd` | 负责根据章号与节拍解析地图入口与状态 |
| **地图配置目录** | `gdscripts/scene/world/story_map_catalog.gd` | 提供每张地图的具体 NPC、传送光圈与地貌类型 |
| **色盘与大地图渲染** | `gdscripts/scene/world/world_map_data.gd` | `get_palette` 负责永昼与永夜色盘切换 |
| **章节与剧情数据** | `json/story/story.json` | 承载各章节主线任务、支线与对话节拍 |
| **自动化章节生成脚本** | `tools/generate_story_chapters.py` | 批量生成/维护 30 章节 JSON 结构的工具 |


---

## 五、30 章节与实机 12 章 44 节拍追踪器映射总表

> **双向桥接说明**：本卷与 VOL.10 采用「全 30 章光暗交替编号（Ch.01~30）」，而实机目标追踪脚本（`main_story_tracking_early/middle/late.gd`）与 `mainStoryBeatsConfig.ts` 采用「序章 + 12 章共 44 节拍（`ch00`~`ch12`）」。下表给出两套编号在相同 `map_id` 上的精确映射关系：

| 30 章编号 | 篇章属性 | 实机追踪章节 (`act`) | 对应实机节拍 ID (`beat_id`) | 核心共享地图 ID |
| :---: | :---: | :--- | :--- | :--- |
| Ch.01 | 光明 (1) | 序章 ~ 第一章 | `ch00_king_order` ~ `ch01_basic_jobs` | `chen_hui_palace`, `origin_temple` |
| Ch.02 ~ 03 | 黑暗 (2) | 第一章延伸（暗线） | `ch01_harmonia_prison`（暗线分支） | `harmonia`, `harmonia_airship` |
| Ch.04 ~ 05 | 光明 (2) | 第二章·天降残骸 | `ch02_crash_deist` ~ `ch02_restore_trust` | `longqi_ridge`, `longqi_nest`, `gaofeng_tower` |
| Ch.06 ~ 07 | 黑暗 (2) | 第三章·迷雾哨兵 | `ch03_shipwreck` ~ `ch03_false_king` | `maze_wood`, `yggdrasil` |
| Ch.08 ~ 09 | 光明 (2) | 第四章·破浪出航 | `ch04_sea_route` ~ `ch04_tragic_tide` | `cape_town`, `mermaid_bay`, `mermaid_undersea` |
| Ch.10 ~ 11 | 黑暗 (2) | 第五章·要塞拾荒 | `ch05_ash_keep` ~ `ch05_fire_general` | `ash_keep`, `ash_keep_inner` |
| Ch.12 | 光明 (2) | 第五章·战舰谜影 | `ch05_prophet_missing` | `empire_airship` |
| Ch.13 ~ 15 | 光/暗交替 | 第六章·齿轮巨城 | `ch06_factory_city` ~ `ch06_warship_core` | `factory_city`, `factory_lab`, `heliogabalus` |
| Ch.16 ~ 18 | 光/暗交替 | 第七章·沙海暗巷 | `ch07_sand_moon` ~ `ch07_counterattack` | `sand_moon`, `sand_moon_stage`, `sand_moon_slum` |
| Ch.19 ~ 20 | 黑暗 (2) | 第八章·故国废墟 | `ch08_ruined_kingdom` ~ `ch08_knight_returns` | `old_kingdom`, `old_kingdom_tomb` |
| Ch.21 ~ 22 | 综合（暗收束） | 第九章·孤岛暗影 | `ch09_shadow_isle` ~ `ch09_leave_unconfirmed` | `shadow_isle`, `shadow_hall` |
| Ch.23 ~ 25 | 综合（合流） | 第十章·秘法之都 | `ch10_mysidia` ~ `ch10_twilight_reunion` | `mysidia`, `lufenia_ruins`, `twilight_world` |
| Ch.26 ~ 27 | 综合（决战） | 第十一章·八重裂隙 | `ch11_eight_rifts` ~ `ch11_empty_armor` | `void_rift`, `new_crystal`, `void_gate` |
| Ch.28 ~ 30 | 综合（终焉） | 第十二章·终焉神道 | `ch12_vata_path` ~ `ch12_epilogue` | `void_core`, `void_throne`, `world_rebirth` |

> 官网三十章↔44 节拍映射桥对照见本卷 **八**。那是压缩后的静态表，**不**替代本表，也不关闭《01_WORLD_BIBLE.md》WLD-C01。WLD-C02 命名台账仍见该卷 §9，此处不涉及。

---

## 六、场景动态实例化与切图状态机

```mermaid
stateDiagram-v2
    [*] --> RequestTransition: 触发传送门 / 剧情跳章 (target_map_id, spawn_pos)
    RequestTransition --> ValidateGate: 校验章节门禁与载具资格 (can_enter_scene)
    ValidateGate --> Rejected: 门禁未满足 (保留原场景与输入)
    ValidateGate --> UnloadPrevious: 门禁通过 (锁定输入, 0.3s 黑幕淡出)
    UnloadPrevious --> InstantiateMap: 释放旧节点池, 载入 story_map.tscn 或专属根场景
    InstantiateMap --> ApplyPalette: 按章节属性注入 PALETTE_CONFIGS & HUD 主题
    ApplyPalette --> SpawnEntities: 生成 NPC / 宝箱 / 传送点 + 执行 resolve_spawn()
    SpawnEntities --> CrossfadeAudio: BGM 0.8s 交叉淡入 + 0.3s 画面淡入
    CrossfadeAudio --> Ready: 解锁输入, 触发 Autosave Slot 0 (若满足节流间隔)
```

### 6.1 补充色盘参数（`CRYSTAL` 与 `EMPIRE`）

§2.2 表格第 27、28 章引用了 `PALETTE_CRYSTAL` 与 `PALETTE_EMPIRE`，在此补齐其 `CanvasModulate` 标准值：

| 色盘键名 | 适用章节 | `modulate` (RGBA) | `shadow_color` (RGBA) | `ambient_light` | `vignette` | `hud_theme` |
| :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| `PALETTE_CRYSTAL` | Ch.27 新晶重铸 | `(1.12, 1.10, 1.18, 1.0)` | `(0.12, 0.18, 0.30, 0.35)` | `1.20` | `false` | `crystal_radiant` |
| `PALETTE_EMPIRE` | Ch.28 空甲帝都 | `(0.85, 0.62, 0.55, 1.0)` | `(0.15, 0.05, 0.05, 0.75)` | `0.75` | `true` | `empire_iron` |

> 官网补充色盘与切图步骤条文对照见本卷 **八**。展示不等于切图或色盘运行时，也不能写成 SCN-AC-01～05 已通过。

---

## 七、验收标准 (Acceptance Criteria)

| 编号 | 验收项 | 判定方式 |
| :--- | :--- | :--- |
| SCN-AC-01 | 1~20 章严格按 `[1光 -> 2暗 -> 2光 -> 2暗...]` 规律切换色盘与队伍视点 | 遍历 Ch.01~20，核对 `PALETTE_CONFIGS` 与激活队伍（光之队 / 暗之队）100% 匹配 §2.2 |
| SCN-AC-02 | 第 23 章（`ch10_mysidia`）起解除单队锁定，开放 8 人自由编成 | 进入 `mysidia` 后打开编队菜单，光暗 8 名角色均可自由调入前排 4 人出战槽 |
| SCN-AC-03 | 剧情 Boss 遭遇战（带 `encounter_id`）100% 禁止逃跑 | 在任意剧情首领战尝试执行逃跑指令或烟雾弹，返回「无法逃离」提示 |
| SCN-AC-04 | 场景切换黑幕过渡与音频交叉淡入无泄漏、无残留旧图触发器 | 连续切换 `story_map.tscn` 50 次，节点树中无孤儿触发器，内存占用稳定 |
| SCN-AC-05 | 30 章编号与 44 节拍追踪 ID 按 §五 映射一致 | 任意节拍推进时，世界地图 HUD 显示的篇章色盘与目标地图完全吻合 |

> 官网页签虽列出 SCN-AC-01 / 02 / 05 与 WLD-AC，对照见 **八**：映射被合并成 10 行，色盘与切图只是卡片和条文，不能写成验收已通过。


---

## 八、门户站点对照：三十章↔44 节拍桥与补充色盘（非引擎运行时）

> 官网剧情页工坊（v2.2.369，`#vol01-10-24-story-contract-studio`）对照本卷第五～七节。映射页签是静态表，色盘是两张参数卡，切图状态机只是条文，**不是**节拍推进、切图或渲染运行时。页签上的 WLD-AC / SCN-AC 编号**不能**写成已通过。地月五行乘区推演见《10_CRYSTALS_ELEMENTS.md》**§8**。主角命名 WLD-C02 仍以《01_WORLD_BIBLE.md》**§9** 为准，本工坊不涉及，此处不重复。

- **入口**：[`/vble/story#vol01-10-24-story-contract-studio`](https://mhxy13867806343.github.io/game-ffs-main/#/vble/story#vol01-10-24-story-contract-studio)
- **实现位置**：`src/vble/views/StoryView.vue`（`vol24ChapterBeatBridge` / `vol24ExtraPalettes`）

### 8.1 已实现（官网展示）

| 合同 | 官网行为 | 说明 |
| :--- | :--- | :--- |
| 第五节 30 章↔44 节拍映射 | 可见 Ch.01 至 Ch.30 的分组、部分 `act` / `beat_id` 起讫与若干共享 `map_id` | **不在此重复本表**。台上把第五节的 14 行压成 10 行：Ch.10～11 与 Ch.12 合成「DARK/LIGHT」；Ch.13～15 与 16～18、Ch.21～22 与 23～25、Ch.26～27 与 28～30 同样被合并。权威分组、色盘属性与地图仍以本节为准。现已把桥表按本节恢复为 14 行，分组、篇章属性、实机追踪章节、节拍 ID 与地图 ID 照录本表，并去掉「N拍」括注 |
| 未写入本表的台上增补 | 部分行加了「N拍」和「跨卷门禁绑定」 | 拍数括注不是对本表的重新计数（Ch.01 写成 7 拍，若把区间当闭区间会与下一行单独列出的 `ch01_harmonia_prison` 重叠，第五节本身也是「区间 + 暗线分支」并列）。门禁句如「`has_ship()` 联动 VOL.23」、风祀台 / 古王陵 / 8 人编队等只是标注，不能当成新的门禁合同，也不能写成 WLD-AC-02 / 03 或 SCN-AC-02 已通过 |
| 地图 ID 缩写或更名 | 部分合并行少列或改写了地图 | 例如 Ch.04～05 未列 `gaofeng_tower`；Ch.10～12 未列 `ash_keep_inner`；Ch.13～18 未列 `factory_lab`、`sand_moon_stage`、`sand_moon_slum`；Ch.21～25 写成 `mysidia_city` / `mysidia_tower`，本表是 `mysidia`、`lufenia_ruins`、`twilight_world`，且未列 `shadow_hall`；Ch.26～30 未列 `new_crystal`、`void_gate`、`void_throne`。一律以本节原文为准。恢复为 14 行后，这些地图 ID 已按本表列出，`mysidia_city` / `mysidia_tower` 已改回本表的 `mysidia`、`lufenia_ruins`、`twilight_world` |
| 6.1 补充色盘 | `PALETTE_CRYSTAL` / `PALETTE_EMPIRE` 的章节、`modulate`、`ambient_light`、`vignette`、`hud_theme` 与本表一致 | 卡片原没有列出 `shadow_color`。现于两张补充色盘卡补上 §6.1 的 shadow_color：PALETTE_CRYSTAL (0.12, 0.18, 0.30, 0.35)，PALETTE_EMPIRE (0.15, 0.05, 0.05, 0.75)。这不是 §2.2 全 30 章 `PALETTE_CONFIGS` 巡检，不能写成 SCN-AC-01 已通过 |
| 第六节切图状态机 | 文案列出 RequestTransition 至 Ready（含 0.3s 卸图、0.8s 交叉淡入、Autosave Slot 0） | 没有可跑的状态机。省略了 Rejected 分支、0.3s 画面淡入，以及存档节流。SCN-AC-03 / 04 没有对应交互。现于条文下方加逐步推演：「触发传送门 / 剧情跳章」进入 RequestTransition，「下一步」按第六节推进；ValidateGate 按「章节门禁与载具资格满足」勾选进入 UnloadPrevious 或 Rejected（保留原场景与输入）；CrossfadeAudio 写明 BGM 0.8s 交叉淡入 + 0.3s 画面淡入；Ready 按「满足存档节流间隔」勾选决定是否触发 Autosave Slot 0（间隔秒数本卷未给出）。另加 SCN-AC-03：带 encounter_id 时逃跑指令 / 烟雾弹返回「无法逃离」。SCN-AC-04 仍无交互。现于 SCN-AC-03 下方加 SCN-AC-04 计数推演：「切换一次 story_map.tscn」逐次计数，「连续切换至 50 次」直接到 50；达到 50 次时显示节点树中孤儿触发器 0（按 SCN-AC-04 期望：无残留旧图触发器）。内存占用稳定无法在展示台测量，不给内存数值；并在色盘/状态机页签末尾按 §一 / §2.1 原文加宏观三大阶段表与轮替法则，按 §3.1 原文加 LIGHT / DARK / TWILIGHT / VOID 四组 PALETTE_CONFIGS 参数，按 §3.2 / §四 原文加生成器挂载与执行逻辑、文档与代码对应表（§3.1 只是参数展示，不改变本站配色）；现于 §3.2 / §四 卡之后按文首设计定位、§2.2 原文加全 30 章节光暗属性与场景生成映射总表（30 行），并按 §七 原文加 SCN-AC-01～05 验收标准表；现于 SCN-AC 原文卡之后按 §一 与第六节 mermaid 源码原文照录三大阶段划分图与切图状态机图 |

### 8.2 未纳入或不得误读

| 对象 | 出处 | 当前状态 |
| :--- | :--- | :--- |
| 96 节拍概念大纲 vs 44 节拍实机稿 | 《01_WORLD_BIBLE.md》WLD-C01 | 工坊按 44 节拍陈列，冲突未关闭；§2 灵感稿仍保留 |
| WLD-C02 主角命名 | 《01_WORLD_BIBLE.md》§9 | 本工坊不涉及，不重复台账 |
| 同页 44 节拍雷达等其他模式 | `activeMode === 'radar'` 等 | **不属于**本契约工坊 |

### 8.3 门户展示验收对照

| 编号 | 验收项 | 判定方式（针对官网剧情工坊映射/色盘页签，不是引擎，亦不替代第五节） |
| :--- | :--- | :--- |
| SCN-PORTAL-01 | 映射桥覆盖 Ch.01～30 与 44 节拍起讫的大段对应 | 可见 10 行分组；核对细节必须回到第五节 14 行原文，不得以合并行或门禁括注改写合同 |
| SCN-PORTAL-02 | 两张补充色盘的已列参数与 6.1 一致 | 可见 CRYSTAL / EMPIRE 的 modulate、环境光、vignette 与 HUD 键；缺 `shadow_color` 不以卡片为准 |
