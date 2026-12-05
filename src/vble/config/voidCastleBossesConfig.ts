/**
 * VOL.09 虚空城四阶段首领参数台账（CelestialView 工坊已收录名录）。
 * 首领件数以 voidCastleBossesList.length 为准。
 * 不要改绑到 celestialConfig 的 voidStages / solarPlanets / fiveElements：
 * 那些是裂隙阶层、行星战场环境与西方四元加虚空，不是这份首领名录。
 */

export type VoidCastleBossStage = 'crystals' | 'elements' | 'planets' | 'sol'

export interface VoidCastleBoss {
  stage: VoidCastleBossStage
  stageName: string
  id: string
  name: string
  hp: number
  atk: number
  def: number
  mdef: number
  spd: number
  rewards: string
  ai: string
}

export const voidCastleBossesList: VoidCastleBoss[] = [
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_water', name: '水之水晶', hp: 72000, atk: 160, def: 65, mdef: 80, spd: 55, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_fire', name: '火之水晶', hp: 75000, atk: 175, def: 60, mdef: 75, spd: 58, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_earth', name: '土之水晶', hp: 88000, atk: 190, def: 90, mdef: 60, spd: 42, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_wood', name: '木之水晶', hp: 70000, atk: 150, def: 55, mdef: 85, spd: 50, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_light', name: '光明水晶', hp: 80000, atk: 165, def: 75, mdef: 95, spd: 60, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_dark', name: '黑暗水晶', hp: 82000, atk: 185, def: 70, mdef: 70, spd: 62, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_wind', name: '风之水晶', hp: 68000, atk: 155, def: 50, mdef: 65, spd: 75, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'crystals', stageName: '第一阶段：已收录水晶', id: 'crystal_thunder', name: '雷之水晶', hp: 76000, atk: 180, def: 62, mdef: 70, spd: 65, rewards: '5,000 / 8,000 / 30', ai: 'ai_crystal_omni' },
  { stage: 'elements', stageName: '第二阶段：五行圣所', id: 'element_metal', name: '金行灵神', hp: 95000, atk: 200, def: 120, mdef: 60, spd: 48, rewards: '6,000 / 10,000 / 35', ai: 'ai_element_metal' },
  { stage: 'elements', stageName: '第二阶段：五行圣所', id: 'element_wood', name: '木行灵神', hp: 85000, atk: 150, def: 70, mdef: 110, spd: 52, rewards: '6,000 / 10,000 / 35', ai: 'ai_element_wood' },
  { stage: 'elements', stageName: '第二阶段：五行圣所', id: 'element_water', name: '水行灵神', hp: 90000, atk: 165, def: 80, mdef: 100, spd: 56, rewards: '6,000 / 10,000 / 35', ai: 'ai_element_water' },
  { stage: 'elements', stageName: '第二阶段：五行圣所', id: 'element_fire', name: '火行灵神', hp: 92000, atk: 220, def: 75, mdef: 75, spd: 64, rewards: '6,000 / 10,000 / 35', ai: 'ai_element_fire' },
  { stage: 'elements', stageName: '第二阶段：五行圣所', id: 'element_earth', name: '土行灵神', hp: 105000, atk: 210, def: 110, mdef: 70, spd: 40, rewards: '6,000 / 10,000 / 35', ai: 'ai_element_earth' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_mercury', name: '水星守卫·墨丘利', hp: 95000, atk: 205, def: 75, mdef: 85, spd: 95, rewards: '12,000 / 15,000 / 50', ai: 'ai_planet_mercury' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_venus', name: '金星守卫·维纳斯', hp: 102000, atk: 185, def: 80, mdef: 110, spd: 72, rewards: '12,000 / 15,000 / 50', ai: 'ai_planet_venus' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_earth', name: '地球守卫·盖亚', hp: 120000, atk: 215, def: 115, mdef: 95, spd: 60, rewards: '12,000 / 15,000 / 50', ai: 'ai_planet_earth' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_mars', name: '火星守卫·阿瑞斯', hp: 115000, atk: 245, def: 85, mdef: 70, spd: 78, rewards: '12,000 / 15,000 / 50', ai: 'ai_planet_mars' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_jupiter', name: '木星守卫·朱庇特', hp: 135000, atk: 225, def: 95, mdef: 115, spd: 68, rewards: '15,000 / 20,000 / 60', ai: 'ai_planet_jupiter' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_saturn', name: '土星守卫·萨图恩', hp: 128000, atk: 210, def: 125, mdef: 100, spd: 55, rewards: '15,000 / 20,000 / 60', ai: 'ai_planet_saturn' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_uranus', name: '天王星守卫·乌拉诺斯', hp: 122000, atk: 195, def: 90, mdef: 120, spd: 74, rewards: '15,000 / 20,000 / 60', ai: 'ai_planet_uranus' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_neptune', name: '海王星守卫·涅普顿', hp: 130000, atk: 200, def: 95, mdef: 125, spd: 76, rewards: '15,000 / 20,000 / 60', ai: 'ai_planet_neptune' },
  { stage: 'planets', stageName: '第三阶段：已收录行星', id: 'planet_pluto', name: '冥王星守卫·普路托', hp: 140000, atk: 230, def: 105, mdef: 130, spd: 70, rewards: '18,000 / 25,000 / 75', ai: 'ai_planet_pluto' },
  { stage: 'sol', stageName: '第四阶段：终焉日核', id: 'boss_sol_invictus', name: '太阳·终焉神威', hp: 360000, atk: 260, def: 130, mdef: 130, spd: 88, rewards: '50,000 / 99,999 / 100', ai: 'ai_sol_invictus' }
]

export const voidCastleBossStageCount = (stage: VoidCastleBossStage) =>
  voidCastleBossesList.filter((boss) => boss.stage === stage).length

export const voidCastleSolBoss = voidCastleBossesList.find((boss) => boss.stage === 'sol')
