# 装备属性加成扩展设计文档

> 版本：v1.0  
> 状态：待实现  
> 关联模块：装备系统（`equipment_stats_resolver.gd`）、装备数据（`equipment.json`）

---

## 一、现状说明

[`equipment_stats_resolver.gd`](../gdscripts/systems/equipment_stats_resolver.gd) 中，装备可叠加的属性列表（`STATS`）目前为：

```
attack / defense / speed / spirit / magic_attack / magic_defense
```

**`max_hp` 和 `max_mp` 不在该列表中**，因此：

- 装备 JSON 中即使写了 `"max_hp": N`，也不会被读取和叠加。
- 穿戴任何装备均无法提升角色的 HP 上限或 MP 上限。

---

## 二、目标

将 `max_hp` 和 `max_mp` 纳入装备属性加成体系，使特定防具、饰品可以提升角色的 HP / MP 上限。

---

## 三、设计规则

### 3.1 加成性质

| 加成属性 | 性质 | 说明 |
|---|---|---|
| `max_hp` | **装备加成（临时叠加）** | 穿戴时生效，卸装后还原；不永久写入基础成长值 |
| `max_mp` | **装备加成（临时叠加）** | 同上 |

> 与种子道具（`perm_stat_up`）的**永久加属性**严格区分：  
> 装备加成只在穿戴期间有效，存入战斗快照但不修改角色原始面板。

### 3.2 叠加规则

- 多件装备的 `max_hp` / `max_mp` 加成**加算叠加**（与 `attack` 等属性相同逻辑）。
- 上限参考：单件装备的 `max_hp` 加成建议不超过 500，`max_mp` 不超过 100（平衡待定）。
- 加成后的 HP / MP 上限不得低于角色当前 HP / MP（防止装备卸除后出现溢出）。

### 3.3 影响范围

穿戴含 `max_hp` / `max_mp` 加成的装备后，以下地方需同步显示变化：

| 位置 | 表现 |
|---|---|
| 队伍菜单 → 状态页 | HP上限 / MP上限 显示装备加成后的值 |
| 战斗快照（`BattleActorStats`）| `max_hp` / `max_mp` 从合并后面板读取 |
| 装备页对比面板 | 装备前后 HP上限 / MP上限 的差值对比 |

---

## 四、数据格式

### 4.1 装备 JSON（`equipment.json`）

在 `status` 字段中直接添加 `max_hp` / `max_mp`，与现有 `attack` / `defense` 写法一致：

```jsonc
// 示例：生命之环（饰品）
{
  "id": 3101,
  "name": "生命之环",
  "desc": "穿戴后提升最大HP 80。",
  "price": 1200,
  "sell_price": 600,
  "type": 2,
  "count": 1,
  "equip_type": "accessory",
  "rarity": "normal",
  "status": {
    "max_hp": 80
  },
  "element": {},
  "resistance": {},
  "skills": [],
  "job_limit": [],
  "character_limit": [],
  "icon": "equipment"
}
```

```jsonc
// 示例：魔力腰带（护甲）
{
  "id": 3201,
  "name": "魔力腰带",
  "desc": "穿戴后提升最大MP 30。",
  "price": 900,
  "sell_price": 450,
  "type": 2,
  "count": 1,
  "equip_type": "armor",
  "rarity": "normal",
  "status": {
    "defense": 8,
    "max_mp": 30
  },
  "element": {},
  "resistance": {},
  "skills": [],
  "job_limit": [],
  "character_limit": [],
  "icon": "equipment"
}
```

```jsonc
// 示例：圣骑士铠甲（防具，HP + 防御双加）
{
  "id": 3202,
  "name": "圣骑士铠甲",
  "desc": "坚固的重甲，防御与生命俱佳。",
  "price": 3500,
  "sell_price": 1750,
  "type": 2,
  "count": 1,
  "equip_type": "armor",
  "rarity": "rare",
  "status": {
    "defense": 28,
    "max_hp": 120
  },
  "element": {},
  "resistance": {},
  "skills": [],
  "job_limit": ["knight", "paladin"],
  "character_limit": [],
  "icon": "equipment"
}
```

---

## 五、实现要点（供开发参考，不动代码阶段仅供记录）

### 5.1 需要修改的地方

| 文件 | 修改内容 |
|---|---|
| `equipment_stats_resolver.gd` | `STATS` 常量中追加 `"max_hp"` 和 `"max_mp"` |
| `equipment.json` | 为对应装备的 `status` 字段添加 `max_hp` / `max_mp` 值 |

> `STATS` 列表只需加这两个 key，叠加逻辑（第 78~79 行的 for 循环）完全复用，**无需新增逻辑分支**。

### 5.2 卸装后 HP / MP 处理

当角色卸下含 `max_hp` 加成的装备时：
- 若当前 HP > 新的 `max_hp`，将当前 HP 钳制到新上限（不允许溢出）。
- MP 同理。
- 此行为与 FF 系列惯例一致，需在卸装入口处理。

### 5.3 战斗同步

`BattleActorStats.from_dict` 读取的 `max_hp` / `max_mp` 来自已合并装备加成的 `PlayerData` 快照，无需单独处理。

---

## 六、规划中的装备列表（参考）

### 6.1 饰品类（加 HP）

| 装备名 | 槽位 | `max_hp` 加成 | 其他属性 | 备注 |
|---|---|---|---|---|
| 生命之环 | accessory | +80 | — | 通用 |
| 战士护符 | accessory | +150 | attack +5 | 战士/骑士限定 |
| 守护宝石 | accessory | +200 | defense +5 | 后期道具 |

### 6.2 饰品类（加 MP）

| 装备名 | 槽位 | `max_mp` 加成 | 其他属性 | 备注 |
|---|---|---|---|---|
| 魔力腰带 | armor | +30 | defense +8 | 法职通用 |
| 魔导士戒指 | accessory | +50 | spirit +5 | 法师/白魔法师 |
| 贤者之石 | accessory | +80 | magic_attack +8 | 稀有，后期掉落 |

### 6.3 防具类（HP + 防御复合）

| 装备名 | 槽位 | `max_hp` 加成 | 防御加成 | 备注 |
|---|---|---|---|---|
| 生命铠甲 | armor | +100 | defense +18 | 战士系专用 |
| 圣骑士铠甲 | armor | +120 | defense +28 | knight / paladin |
| 巨人之甲 | armor | +200 | defense +22 | 后期稀有 |

---

## 七、开放问题（待决策）

- [ ] `max_hp` / `max_mp` 加成是否在装备页的对比面板中专门高亮显示（区别于攻防数值）？
- [ ] 卸装导致 HP 上限下降时，是否弹出提示："HP 上限降低，当前 HP 已被调整"？
- [ ] 是否允许同一角色叠加多件含 `max_hp` 加成的装备（如护甲 + 饰品）？（当前设计为可以，总加算）
- [ ] `max_hp` 加成上限单件是否需要配置化，还是由策划直接控制 JSON 数值？
