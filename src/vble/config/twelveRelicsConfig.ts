/**
 * 库扎封印城太古神兵名录（EquipmentView 工坊与 StoryView 终焉推演共用）。
 * 神兵件数以 twelveRelicsList.length 为准。
 */

export interface AncientRelicDef {
  id: string
  name: string
  icon: string
  atk: number
  job: string
}

export const twelveRelicsList: AncientRelicDef[] = [
  { id: 'excalibur', name: '王者之剑 (Excalibur)', icon: '⚔️', atk: 160, job: '圣骑士 / 战士 / 自由人' },
  { id: 'holy_lance', name: '神圣之枪 (Holy Lance)', icon: '🔱', atk: 155, job: '龙骑士 / 自由人' },
  { id: 'sasuke_katana', name: '佐助之刀 (Sasuke\'s Katana)', icon: '🗡️', atk: 145, job: '忍者 / 自由人' },
  { id: 'masamune', name: '正宗 (Masamune)', icon: '🗡️', atk: 150, job: '武士 / 自由人' },
  { id: 'rune_axe', name: '符文之斧 (Rune Axe)', icon: '🪓', atk: 148, job: '狂战士 / 自由人' },
  { id: 'sage_staff', name: '贤者之杖 (Sage Staff)', icon: '🦯', atk: 120, job: '白魔导士 / 药剂师 / 自由人' },
  { id: 'magus_rod', name: '魔道士之杖 (Magus Rod)', icon: '🪄', atk: 125, job: '黑魔导士 / 时魔导士 / 召唤士' },
  { id: 'assassin_dagger', name: '暗杀短剑 (Assassin Dagger)', icon: '🗡️', atk: 138, job: '盗贼 / 忍者 / 自由人' },
  { id: 'yoichi_bow', name: '与一之弓 (Yoichi\'s Bow)', icon: '🏹', atk: 142, job: '猎人 / 自由人' },
  { id: 'apollo_harp', name: '阿波罗之琴 (Apollo\'s Harp)', icon: '🪕', atk: 110, job: '吟游诗人 / 自由人' },
  { id: 'gaia_bell', name: '大地之铃 (Gaia Bell)', icon: '🔔', atk: 115, job: '风水士 / 自由人' },
  { id: 'firebute', name: '火焰之鞭 (Flame Whip)', icon: '🪢', atk: 130, job: '魔兽使 / 自由人' }
]
