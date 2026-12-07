/**
 * VOL.03 吉尔伽美什工坊已收录遭遇与源氏偷盗名录（BossTacticsView 与 HomeView 门户摘要共用）。
 * 「N 战」只绑 vol03GilgameshBattles.length；「源氏 N 件套」只绑 vol03GenjiSetItems.length。
 * 二者不可混绑，也不可绑到 bossTacticsList。
 * SystemsView 已记录「8 战 vs 6 战」文档差异，不以本工坊名录裁定另一口径。
 * 「3 层反击熔断」是 counter_depth 上限，不是列表长度，不要绑到本文件。
 */

export interface Vol03GilgameshBattle {
  battle: string
  place: string
  hp: string
  steal: string
}

export const vol03GilgameshBattles: Vol03GilgameshBattle[] = [
  { battle: '第 1 战', place: '艾克斯德斯城地牢', hp: '2,000 HP', steal: '★ 源氏护手 (Genji Gloves)' },
  { battle: '第 2 战', place: '大桥死斗 (Big Bridge)', hp: '6,500 HP', steal: '英雄药 (Hero Drink)' },
  { battle: '第 3 战', place: '泽扎船队甲板 (与恩奇都)', hp: '12,000 HP', steal: '★ 源氏之盔 (Genji Helm)' },
  { battle: '第 4 战', place: '艾克斯德斯要塞顶层', hp: '24,000 HP', steal: '伪石中剑 (Excalipoor)' },
  { battle: '第 5 战', place: '次元之隙·幻影回廊', hp: '38,000 HP', steal: '★ 源氏之盾 (Genji Shield)' },
  { battle: '第 6 战', place: '次元之隙·死灵法师战协战', hp: '55,000 HP', steal: '★ 源氏之铠 (Genji Armor)' }
]

/** 本工坊偷盗矩阵里标明「源氏」的防具，与 6 战遭遇名录分开计件。 */
export const vol03GenjiSetItems = vol03GilgameshBattles.filter((encounter) => encounter.steal.includes('源氏'))
