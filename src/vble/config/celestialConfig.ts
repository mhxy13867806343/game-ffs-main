/**
 * 虚空天体与终焉决战体系配置
 * 维护次元之隙区域、行星投影、始源元素与终焉虚无核心。
 */

export interface VoidStage {
  id: string
  name: string
  theme: string
  zoneType: string
  boss: string
  desc: string
}

export const voidStages: VoidStage[] = [
  // Aligned to VOL.09 §9.1 (portal display source)
  {
    id: 'stage-1',
    name: '第 1 阶：荒芜流沙砂漠 (Desert of Desolation)',
    theme: '地表遗失文明流沙',
    zoneType: '流沙迷宫',
    boss: '流砂遗迹蠕虫',
    desc: '被虚无吞噬的古代沙漠残迹，流沙单向传送且伴随窒息沉沦状态'
  },
  {
    id: 'stage-2',
    name: '第 2 阶：静止幻影蜃楼 (Phantom Mirage Town)',
    theme: '错位时空小镇',
    zoneType: '空间折叠',
    boss: '伪形幻影多佩尔冈格',
    desc: '凝聚人类回忆的幻影街市，商店 NPC 皆为虚无生成的时停幻象'
  },
  {
    id: 'stage-3',
    name: '第 3 阶：机械齿轮遗迹 (Clockwork Machine Waterfall)',
    theme: '上古科技终末工坊',
    zoneType: '齿轮浮岛',
    boss: '毁灭兵器 欧米茄（巡逻）',
    desc: '悬浮于次元深渊的重金属机械带，失控的古代兵器在此终年游荡'
  },
  {
    id: 'stage-4',
    name: '第 4 阶：终焉虚无核心 (Singularity Void Core)',
    theme: '全维度湮灭奇点',
    zoneType: '奇点决战',
    boss: '新·艾克斯德斯 (Neo Exdeath) / 太阳·终焉神威',
    desc: '所有时空与概念的尽头，承接虚空城八大水晶、五行圣所、九大行星与日核天座决战'
  }
]

export const solarPlanets = [
  // Aligned to VOL.10 §6.2 / CEL-AC-04 (portal display source)
  { name: '水星 (Mercury)', element: '极寒冰霜 / 水银双动', effect: '冰属性抗性 +50%，受到火属性伤害 +25%' },
  { name: '金星 (Venus)', element: '酸蚀剧毒', effect: '每回合末扣除最大 HP 的 5%（最低保底 1 HP），附加物理破防' },
  { name: '地球 (Earth)', element: '大地重力', effect: '全员免疫地震伤害，浮空（Float）状态被重力强制压制失效' },
  { name: '火星 (Mars)', element: '烈焰熔岩', effect: '火属性伤害提升 +30%，火系命中附带灼烧持续扣血' },
  { name: '木星 (Jupiter)', element: '风暴雷霆', effect: '雷属性技能暴击率 +25%' },
  { name: '土星 (Saturn)', element: '石化时滞', effect: '全场单位 ATB 行动速度降低 15%，免疫物理击退' },
  { name: '天王星 (Uranus)', element: '青色真空', effect: '全场青魔法（Blue Magic）伤害与治疗效能提升 +40%' },
  { name: '海王星 (Neptune)', element: '深蓝潮汐', effect: '水属性法术与特技 MP 消耗减半（向上取整）' },
  { name: '冥王星 (Pluto)', element: '终末冥界', effect: '不死系生物全属性强化 +50%，死之宣告初始倒计时缩短 30%' }
]

export const fiveElements = [
  { name: '风 (Wind)', symbol: '🌪️', color: 'text-green-400', desc: '自由之息，赋能速度与回避，克制大地' },
  { name: '水 (Water)', symbol: '💧', color: 'text-cyan-400', desc: '生命滋养与波涛净化，克制烈焰' },
  { name: '火 (Fire)', symbol: '🔥', color: 'text-red-400', desc: '文明热能与毁灭暴击，克制极冰' },
  { name: '土 (Earth)', symbol: '⛰️', color: 'text-amber-400', desc: '坚韧承载与重力磁场，克制雷电' },
  { name: '虚 (Void)', symbol: '🌌', color: 'text-purple-400', desc: '吞噬一切维度的源初奇点，超越全属性' }
]
