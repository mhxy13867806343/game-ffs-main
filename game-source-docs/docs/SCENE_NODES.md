# Scene Nodes

项目主要场景及其节点层级结构说明。

## 主入口与基础场景

### `scene/ui/mainMenu/main_menu.tscn`
- `MainMenu` (`Control`): 主菜单根节点。
- `Background` (`TextureRect`): 标题背景图。
- `MenuOptions` (`VBoxContainer`): 菜单按钮组（开始新游戏、继续游戏、设置、退出）。

---

### `scene/ui/partySetup/party_setup.tscn`
- `PartySetup` (`Control`): 初始队伍角色命名与创建界面。
  - `TitleLabel` (`Label`): 页面标题。
  - `CharacterList`: 角色命名与职业配置列表。
  - `ConfirmButton`: 确认并开始冒险，联动 `MenuConfirmPopup` 弹出确认弹窗。

### `scene/ui/partyMenu/party_menu.tscn`
- `PartyMenu` (`Control`): 队伍全功能主菜单。
  - `MenuStage` (`Control`): 菜单内容主体舞台。
    - `PartyPanel` (`Panel`): 左/中部队伍角色信息面板（5 个队员槽位，展示立绘、名字、职业、等级、HP/MP 槽、异常状态）。
    - `CommandPanel` (`Panel`): 右侧主指令菜单（道具 Item、魔法 Magic、装备 Equip、职业 Job、队列 Order、储存 Save/Load 等）。
    - `InfoPanel` (`Panel`): 底部/右下信息面板（地点/世界名称、游玩时间 TIME、持有金币 Gold、操作提示 Hint）。
    - `BottomBar` (`Control`): 底部操作栏（替换按钮 ReplaceButton、返回按钮 BackButton）。
    - `SubPage` (`Panel`): 子功能全屏/弹窗覆盖页（标题 SubPageTitle、滚动列表 SubPageScroll、详细说明 SubPageDetailPanel、返回按钮 SubPageBack）。
    - 各独立子页面支持：`ability_page.tscn`、`equipment_page.tscn`、`item_page.tscn`、`job_page.tscn`、`magic_page.tscn`、`save_page.tscn`、`settings_page.tscn`、`status_page.tscn`、`character_pick.tscn`。
    - `ConfirmPanel` (`Panel`): 确认对话框（如中断游戏、替换确认）。
    - `Toast` (`Panel`): 浮动消息提示条（如“该功能暂不可用”、“没有效果”等）。

### `scene/ui/loadSave/load_save.tscn`
- `MenuStage/HeaderPanel`：页眉加高，全选/取消选择贴在金色边框内侧。
  - `MenuStage/SlotPanel/SlotScroll/SlotList`：存档行使用列表样式，勾选时左侧 `SelectBox`。
  - `MenuStage/BottomBar/DeleteButton`、`ExportMailButton`、`ImportButton`、`BackButton`：删除、导出到邮箱、导入、返回。
  - 存档上限 30 条。

### `scene/ui/shop/shop_menu.tscn` & `shop_page.tscn`
- `ShopMenu` / `ShopPage` (`Control`): 统一横向 FF 风格商店界面（支持武器店、防具店、道具店、白魔法店、黑魔法店及旅馆）。
  - `CategoryTabs`: 模式切换（购买 Buy、出售 Sell、退出 Exit）。
  - `GoodsList`: 商品列表展示与数量增减。
  - `CartSummary`: 本次交易清单及总额汇总。
  - `PlayerInventory`: 出售页展示玩家全局背包。

---

## 地图场景

### `scene/mapWorld/map_world.tscn` / `scene/map_world.tscn`
- `World` (`Node2D` / `MapWorldScene`): 可走世界地图。运行时生成草地、石径、密林、海水/山脉碰撞体、地点传送阵和休息林地。
- `Player` (`CharacterBody2D`): 菜单队伍第一人，带 `PartyLeaderVisual` 与跟随镜头。
- `FollowCamera` (`Camera2D`): 限制在 2560×1920 地图范围内。
- `WorldHUD`: 金色顶栏，显示晨辉大陆或永夜大陆。
- `loc_rest` (`RestPoint`): 白色休息光点，走进后可使用帐篷或小屋恢复全队。

---

## 战斗场景

### `scene/battle/battleScene/battle_scene.tscn`
- `BattleScene` (`Node2D`): 回合制战斗主场景。
  - `Background` (`TextureRect` / `Sprite2D`): 战斗背景底图。
  - `FormationPoints` (`Node2D`): 我方角色与敌方怪物的站位锚点。
  - `CharacterLayer` (`Node2D`): 我方与敌方战斗立绘/精灵容器。
  - `EffectLayer` (`Node2D`): 伤害飘字、攻击特效、治疗光效层。
  - `Managers`:
    - `BattleManager` (`Node`): 战斗生命周期与调度协调。
    - `FormationManager` (`Node`): 队伍站位生成与坐标同步。
    - `TurnManager` (`Node`): 回合与行动序列维护。
    - `TargetManager` (`Node`): 目标选择光标与多目标判定。
  - `UI` (`CanvasLayer`):
    - `BattleCommand` (`Control`): 底部状态栏（怪物列表、主角状态槽）与右侧指令按钮（攻击、魔法、特技、物品、防御）以及快捷栏（自动、暂停、逃跑）。
    - `TipBar` (`PanelContainer`): 顶部战斗提示条。
    - `ItemDialog` (`Control`): 道具/魔法/技能呼出选择弹窗。
    - `BattleResult` (`Control`): 战斗胜利结算面板。
    - `BattleDefeat` (`Control`): 战斗失败结算面板。
