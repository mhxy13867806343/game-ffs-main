/**
 * VOL.15 忍者真双持工坊已收录合同名录（TeachingsView 与 HomeView 门户摘要共用）。
 * 匕首白名单与永久忍术件数分别以 ninjaAllowedDaggers.length、ninjaFivePermanentArts.length 为准。
 * 勿与 teachingsList 中东洋忍术词条（卷轴消耗技等）混绑。
 */

export const ninjaAllowedDaggers = [
  { id: '2003', name: '秘银匕首', atk: 10, elem: '无属性', evasion: 0 },
  { id: '2004', name: '波刃匕首', atk: 24, elem: '水属性', evasion: 10 },
  { id: '2005', name: '空气匕首', atk: 26, elem: '风属性', evasion: 0 },
  { id: '2053', name: '短剑', atk: 7, elem: '无属性', evasion: 0 }
]

export const ninjaFivePermanentArts = [
  { id: 'tech_ninja_fire_art', name: '火遁术', element: 'fire', flag: 'ninja_teaching_v1_fire' },
  { id: 'tech_ninja_water_art', name: '水遁术', element: 'water', flag: 'ninja_teaching_v1_water' },
  { id: 'tech_ninja_wind_art', name: '风遁术', element: 'wind', flag: 'ninja_teaching_v1_wind' },
  { id: 'tech_ninja_earth_art', name: '土遁术', element: 'earth', flag: 'ninja_teaching_v1_earth' },
  { id: 'tech_ninja_thunder_art', name: '雷遁术', element: 'thunder', flag: 'ninja_teaching_v1_thunder' }
]
