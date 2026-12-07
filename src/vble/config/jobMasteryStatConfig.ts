/**
 * JobsView 三套互不混绑的属性名录。
 * 件数分别以对应数组 .length 为准：
 * - masteryPeakStatDefs：目录卡与精通工坊的战斗峰值（HP/MP/物攻/物防/魔攻/魔防/速度/精神）
 * - d08JobStatDefs：D08 转职推演结算（HP/MP/STR/AGI/VIT/MAG）
 * - freelancerPeakStatDefs：自由人/模仿士沙盘基础继承维（STR/AGI/STA/MAG）
 * 勿把这三份名录绑到同一长度，也不要绑到 jobsList 或其他目录。
 */

export const masteryPeakStatDefs = [
  { key: 'max_hp', label: '生命最大值 (HP)' },
  { key: 'max_mp', label: '魔力最大值 (MP)' },
  { key: 'attack', label: '物理攻击 (ATK)' },
  { key: 'defense', label: '物理防御 (DEF)' },
  { key: 'magic_attack', label: '魔法威力 (MATK)' },
  { key: 'magic_defense', label: '魔法防御 (MDEF)' },
  { key: 'speed', label: '行动先攻 (SPD)' },
  { key: 'spirit', label: '精神抗性 (SPI)' }
] as const

export type MasteryPeakStatKey = typeof masteryPeakStatDefs[number]['key']

export const d08JobStatDefs = [
  { key: 'hp', modifierKey: 'hpPct', kind: 'percent' as const, label: '生命 HP', valueClass: 'text-emerald-400', deltaClass: 'text-emerald-300' },
  { key: 'mp', modifierKey: 'mpPct', kind: 'percent' as const, label: '魔力 MP', valueClass: 'text-cyan-400', deltaClass: 'text-cyan-300' },
  { key: 'str', modifierKey: 'str', kind: 'flat' as const, label: '力量 STR', valueClass: 'text-amber-400', deltaClass: 'text-amber-300' },
  { key: 'agi', modifierKey: 'agi', kind: 'flat' as const, label: '敏捷 AGI', valueClass: 'text-sky-400', deltaClass: 'text-sky-300' },
  { key: 'vit', modifierKey: 'vit', kind: 'flat' as const, label: '体质 VIT', valueClass: 'text-blue-400', deltaClass: 'text-blue-300' },
  { key: 'mag', modifierKey: 'mag', kind: 'flat' as const, label: '魔力 MAG', valueClass: 'text-purple-400', deltaClass: 'text-purple-300' }
] as const

export type D08JobStatKey = typeof d08JobStatDefs[number]['key']
export type D08JobModifierKey = typeof d08JobStatDefs[number]['modifierKey']

export const freelancerPeakStatDefs = [
  { key: 'str', label: '力量', abbr: 'STR', short: '力', certLabel: '最终力量 (STR)', nameClass: 'text-red-400', valueClass: 'text-red-300' },
  { key: 'agi', label: '敏捷', abbr: 'AGI', short: '敏', certLabel: '最终敏捷 (AGI)', nameClass: 'text-cyan-400', valueClass: 'text-cyan-300' },
  { key: 'sta', label: '体力', abbr: 'STA', short: '体', certLabel: '最终体力 (STA)', nameClass: 'text-amber-400', valueClass: 'text-amber-300' },
  { key: 'mag', label: '魔力', abbr: 'MAG', short: '魔', certLabel: '最终魔力 (MAG)', nameClass: 'text-purple-400', valueClass: 'text-purple-300' }
] as const

export type FreelancerPeakStatKey = typeof freelancerPeakStatDefs[number]['key']
