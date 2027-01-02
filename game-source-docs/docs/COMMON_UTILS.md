# Common Utils

共用方法放在 `res://gdscripts/core/utils/`，保持无状态、低耦合，优先使用静态方法。

## 使用方式

```gdscript
var value: int = RpgDictionaryUtil.get_int(data, "level", 1)
var world_position: Vector2 = RpgMathUtil.grid_to_world(Vector2i(4, 2), Vector2i(16, 16))
```

## 约定

- 工具类使用 `class_name` 暴露。
- 不在工具类里保存游戏状态。
- 不在工具类里直接依赖具体场景。
- 字典读取必须带默认值。
- 场景路径统一支持 `res://` 和相对项目路径。
- 魔法效果解析使用 `MagicEffectResolver`，不要在战斗系统和菜单页各自复制回复/解毒规则。
- 睡觉、地图休息点和帐篷/小屋使用 `RestEffectResolver`，不要在各个休息入口各自写回满 HP/MP。
