/**
 * 配装方案预设槽位编号。
 * ArmorySimulatorView 方案按钮由此列表 v-for 渲染；
 * 同页「每角色 N 份独立预设」与 SystemsView 装备预设方案说明中的份数绑定本列表长度。
 * 门户新闻与 UpdatesView 历史记录不在此改写。
 */
export const equipmentPresetSlots = [1, 2, 3] as const
