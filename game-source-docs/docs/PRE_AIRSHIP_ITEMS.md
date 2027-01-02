# 飞空庭前置道具设计文档

> 版本：v1.0  
> 状态：待上线反馈后实现（Post-Launch）  
> 关联模块：道具系统（`item.json`）、世界地图、剧情标记（StoryManager flag）

---

## 一、概述

本文档描述一类**仅在获得飞空庭之前可用**的特殊道具，用于在早期游戏阶段提供有限的移动辅助。  
一旦玩家获得飞空庭（`airship_obtained` flag = true），此类道具自动进入**禁用状态**，不可使用、不可出售（仍保留在背包中作为收藏品或剧情见证）。

> ⚠️ **实现时机**：上线后收集玩家反馈，确认需求后再动代码。当前文档仅为设计规范。

---

## 二、禁用触发条件

| 条件 | 说明 |
|---|---|
| 剧情标记 `airship_obtained` = `true` | 飞空庭获取事件触发后写入此 flag |
| 道具 `usable` 字段动态降级 | 不修改 JSON，由道具使用入口（`_on_use_pressed`）运行时检查 flag |
| 菜单提示 | 禁用状态下点击使用，显示 Toast：「已获得飞空庭，此道具已失效」 |
| 图标状态 | 道具名旁追加灰色「✗ 已失效」角标（UI 层处理） |

---

## 三、道具列表（3 种）

### 3.1 回地图卷轴（返回世界地图）

| 字段 | 值 |
|---|---|
| **名称** | 回地图卷轴 |
| **描述** | 使用后立刻返回世界地图当前所在大陆的入口。获得飞空庭后失效。 |
| **效果类型** | `return_to_world_map` |
| **使用场景** | 仅限非战斗菜单（`field_use: true`，`battle_use: false`） |
| **目标** | `self`（作用于队伍整体，无需选择角色） |
| **消耗** | 使用后 count -1 |
| **来源建议** | 商店购买（早期城镇）/ 宝箱 |
| **禁用后** | 仍在背包，使用提示「已获得飞空庭，此道具已失效」 |

```jsonc
{
  "id": 301,
  "name": "回地图卷轴",
  "desc": "使用后立刻返回世界地图。获得飞空庭后失效。",
  "price": 300,
  "sell_price": 0,
  "category": "normal",
  "field_use": true,
  "battle_use": false,
  "usable": true,
  "target": "self",
  "effect": [
    { "type": "return_to_world_map" }
  ],
  "status_effect": [],
  "element": "none",
  "icon": "scroll",
  "airship_disabled": true
}
```

---

### 3.2 传送羽毛（飞往已去过的城市 / 村庄）

| 字段 | 值 |
|---|---|
| **名称** | 传送羽毛 |
| **描述** | 使用后弹出已访问地点列表，选择后瞬间传送过去。获得飞空庭后失效。 |
| **效果类型** | `teleport_to_visited_location` |
| **使用场景** | 仅限非战斗菜单（`field_use: true`，`battle_use: false`） |
| **目标** | `self` |
| **消耗** | 使用后 count -1（弹出选择列表 → 确认地点后才扣除） |
| **来源建议** | 商店购买（中期城镇）/ 任务奖励 |
| **禁用后** | 同上 |

**交互流程**：
1. 点击使用 → 弹出「已访问地点」列表（读取 `visited_locations` flag 列表）
2. 玩家选择目的地 → 弹出确认：「前往 [地名]，是否确认？」
3. 确认 → 扣除 1 个，执行场景传送
4. 取消 → 回到道具页，不消耗道具

```jsonc
{
  "id": 302,
  "name": "传送羽毛",
  "desc": "使用后可瞬间飞往已到访过的城市或村庄。获得飞空庭后失效。",
  "price": 800,
  "sell_price": 0,
  "category": "normal",
  "field_use": true,
  "battle_use": false,
  "usable": true,
  "target": "self",
  "effect": [
    { "type": "teleport_to_visited_location" }
  ],
  "status_effect": [],
  "element": "none",
  "icon": "scroll",
  "airship_disabled": true
}
```

---

### 3.3 职业卷轴（允许指定职业使用）

| 字段 | 值 |
|---|---|
| **名称** | 职业卷轴 |
| **描述** | 特定职业专属的一次性技能卷轴，使用后发动该职业的固有技能效果。获得飞空庭后失效。 |
| **效果类型** | `job_skill_scroll` |
| **使用场景** | 仅限非战斗菜单（`field_use: true`，`battle_use: false`） |
| **目标** | 根据技能类型决定（`single_friend` / `self` / `all_friend`） |
| **消耗** | 使用后 count -1 |
| **来源建议** | 特定职业 NPC 赠予 / 隐藏宝箱 |
| **禁用后** | 同上 |
| **职业限制** | `job_limit` 字段指定，只有对应职业的角色才能使用 |

**具体子类型示例**（每种职业对应一款卷轴）：

| 卷轴名 | 限定职业 | 效果描述 |
|---|---|---|
| 战士卷轴 | `warrior` / `knight` | 使用后为队伍全员施加「激励」状态（提升一回合物攻） |
| 魔法师卷轴 | `black_mage` | 使用后对指定敌方释放菲拉级火焰（菜单外不可战斗，此道具作探索用） |
| 白魔法师卷轴 | `white_mage` | 使用后为全队恢复中量 HP |
| 盗贼卷轴 | `thief` | 使用后短暂提升全队速度 |

```jsonc
{
  "id": 303,
  "name": "战士卷轴",
  "desc": "战士/骑士专属卷轴，使用后为全队发动激励效果。获得飞空庭后失效。",
  "price": 500,
  "sell_price": 0,
  "category": "normal",
  "field_use": true,
  "battle_use": false,
  "usable": true,
  "target": "all_friend",
  "job_limit": ["warrior", "knight"],
  "effect": [
    { "type": "job_skill_scroll", "skill_id": "inspire" }
  ],
  "status_effect": [],
  "element": "none",
  "icon": "scroll",
  "airship_disabled": true
}
```

---

## 四、`airship_disabled` 字段约定

| 字段名 | 类型 | 说明 |
|---|---|---|
| `airship_disabled` | `bool` | `true` 表示该道具在 `airship_obtained` flag 为 true 后进入禁用状态 |

运行时检查逻辑（实现参考，不动代码阶段仅供记录）：

```
使用入口判断顺序：
1. 检查 item.airship_disabled == true
2. AND StoryManager.get_flag("airship_obtained") == true
→ 则拒绝使用，Toast 提示「已获得飞空庭，此道具已失效」
→ 否则正常走使用流程
```

---

## 五、开放问题（待决策）

- [ ] 飞空庭获得时，是否在画面上统一弹出提示「XX 道具已失效」？还是静默处理、玩家下次使用时才感知？
- [ ] `传送羽毛` 的已访问地点列表来源：读取 StoryManager flag 中的 `visited_locations` 数组，还是单独维护一张地图白名单？
- [ ] `职业卷轴` 是否需要为每个职业都设计一款，还是只为主要职业（战/魔/白/盗）做 4 款？
- [ ] 禁用道具是否仍然允许出售给商店？（建议：`sellable: false`，作为纪念品保留）
