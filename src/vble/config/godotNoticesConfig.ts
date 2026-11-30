/**
 * Godot 开发通知说明条目（网页已有原文归档）
 * 仅收录仓库已展示的说明，不推断坐标/奖励/解锁/出口等未提供细节。
 */

export type GodotNoticeCategory = 'scene-route' | 'scene-minigame' | 'interaction'

export interface GodotNoticeItem {
  id: string
  title: string
  icon: string
  titleClass: string
  /** 列表与详情共用的原文说明 */
  summary: string
  category: GodotNoticeCategory
  listPath: string
  listLabel: string
  /** 独立回归时点（若有） */
  regressionCount?: number
  sourceCommit?: string
}

export const GODOT_NOTICES: GodotNoticeItem[] = [
  // —— Scenes：Antigravity 支路卡片 ——
  {
    id: 'arena-heart',
    title: '斗技场心支路',
    icon: '🏟️',
    titleClass: 'text-amber-300',
    summary: '开发通知报告从世界地图进入，场内可见冠军桂冠战旗界桩，从西口退出回安全落点',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'steam-engine-room',
    title: '蒸汽机舱支路',
    icon: '⚙️',
    titleClass: 'text-cyan-300',
    summary: '开发通知报告从世界地图进入，上方检修长廊有黄铜压力检修界标，从西口回安全落点',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'cape-bay-clearance',
    title: '海角湾清剿场景',
    icon: '⚓',
    titleClass: 'text-blue-300',
    summary: '开发通知报告在船上按E开始清剿后，缺少探索快照时显示专属甲板背景；覆盖登船、战后回原船位、胜利清除标记和旧档重新开战',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'abyss-arena-training',
    title: '深渊竞技场训练',
    icon: '⚔️',
    titleClass: 'text-purple-300',
    summary: '开发通知报告接待处发起训练单挑时，缺少探索快照时显示封闭石厅；退出和胜利均回到接待点，训练保持无奖励',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'steam-power-core',
    title: '蒸汽动力核心支路',
    icon: '🔥',
    titleClass: 'text-orange-300',
    summary: '开发通知报告已接入世界地图入口和安全返回，新增重型蒸汽动力熔炉界标桩',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'woshui-tower',
    title: '沃水之塔支路',
    icon: '🌊',
    titleClass: 'text-emerald-300',
    summary: '开发通知报告已接入世界地图进出和安全返回，新增碧海潮泉界标桩',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'sunken-ship-plank-return',
    title: '沉舟滩南跳板返船',
    icon: '⚓',
    titleClass: 'text-amber-300',
    summary: '开发通知报告南跳板现显示返船木标，沿原路线按E仍返回同一船位',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'veil-tower',
    title: '面纱之塔支路',
    icon: '🌫️',
    titleClass: 'text-indigo-300',
    summary: '开发通知报告已接通世界地图入口和安全返回，新增幻影障光秘银界标桩',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'undersea-temple',
    title: '海底神殿支路',
    icon: '🏛️',
    titleClass: 'text-cyan-300',
    summary: '开发通知报告已接入世界地图进出与安全返回，新增深海潮汐神殿界标桩',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页',
    regressionCount: 32,
    sourceCommit: 'e0c8bdb30'
  },
  {
    id: 'lusha-outlet',
    title: '露莎排洪口支路',
    icon: '🌊',
    titleClass: 'text-teal-300',
    summary: '开发通知报告已接通世界地图出入与安全返回，新增潮位水文标尺桩',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页',
    regressionCount: 33,
    sourceCommit: '71be8e046'
  },
  {
    id: 'taikun-meteor',
    title: '泰昆陨石支路',
    icon: '☄️',
    titleClass: 'text-rose-300',
    summary: '开发通知报告已接入世界地图进出和安全返回，并新增原创界标石碑',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页',
    regressionCount: 34,
    sourceCommit: '44faebba4'
  },
  {
    id: 'woshui-meteor',
    title: '沃水陨石支路',
    icon: '💧',
    titleClass: 'text-sky-300',
    summary: '开发通知报告已接通世界地图进出和安全返回，并新增水镜石碑',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页',
    regressionCount: 35,
    sourceCommit: '31edb1e4d'
  },
  {
    id: 'lusha-tide-gully',
    title: '露莎地下潮沟支路',
    icon: '🌀',
    titleClass: 'text-blue-300',
    summary: '开发通知报告已接通露莎排洪口一侧的路线和安全返回，新增潮位导流阀水标',
    category: 'scene-route',
    listPath: '/vble/scenes',
    listLabel: '返回场景页',
    regressionCount: 36,
    sourceCommit: '8d59d4d1d'
  },

  // —— Scenes：小游戏与场景确认 ——
  {
    id: 'goldtooth-rps-cancel',
    title: '金牙猜拳收手确认',
    icon: '🎲',
    titleClass: 'text-yellow-300',
    summary: '开发通知报告支持项目取消键和手柄B',
    category: 'scene-minigame',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'storm-cliff-sky-confirm',
    title: '暴风绝壁校准和天空接驳确认',
    icon: '🎲',
    titleClass: 'text-cyan-300',
    summary: '开发通知报告支持项目取消键和手柄B',
    category: 'scene-minigame',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'goldtooth-dice-ante-edit',
    title: '金牙双骰底注编辑',
    icon: '🎲',
    titleClass: 'text-orange-300',
    summary: '开发通知报告保留改绑为取消的数字',
    category: 'scene-minigame',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },
  {
    id: 'goldtooth-rps-ante',
    title: '金牙猜拳底注',
    icon: '🎲',
    titleClass: 'text-pink-300',
    summary: '开发通知报告同样保留数字',
    category: 'scene-minigame',
    listPath: '/vble/scenes',
    listLabel: '返回场景页'
  },

  // —— Jobs ——
  {
    id: 'gunner-reload-focus',
    title: '炮手装填窗口',
    icon: '⌨️',
    titleClass: 'text-amber-300',
    summary: '开发通知报告方向键焦点保持在装填选项内，不跳转至背后技能说明面板',
    category: 'interaction',
    listPath: '/vble/jobs',
    listLabel: '返回职业页'
  },
  {
    id: 'ninja-throw-review',
    title: '忍者投掷复核',
    icon: '⌨️',
    titleClass: 'text-purple-300',
    summary: '开发通知报告方向键留在当前选择层',
    category: 'interaction',
    listPath: '/vble/jobs',
    listLabel: '返回职业页'
  },
  {
    id: 'job-action-layer',
    title: '职业操作层',
    icon: '⌨️',
    titleClass: 'text-teal-300',
    summary: '开发通知报告上下键仅切换当前职业的操作选项；装备复核取消后先返回操作层，再次取消才恢复原职业卡片焦点',
    category: 'interaction',
    listPath: '/vble/jobs',
    listLabel: '返回职业页'
  },
  {
    id: 'no-escape-quick-menu',
    title: '禁逃战快捷菜单',
    icon: '⌨️',
    titleClass: 'text-rose-300',
    summary: '开发通知报告跳过禁用逃跑键，普通可逃战仍可用',
    category: 'interaction',
    listPath: '/vble/jobs',
    listLabel: '返回职业页'
  },
  {
    id: 'memory-point-arrows',
    title: '回忆点分配方向键',
    icon: '⌨️',
    titleClass: 'text-blue-300',
    summary: '开发通知报告留在当前可用控件不跳露营页',
    category: 'interaction',
    listPath: '/vble/jobs',
    listLabel: '返回职业页'
  },

  // —— Systems ——
  {
    id: 'save-rename',
    title: '存档重命名',
    icon: '⌨️',
    titleClass: 'text-amber-300',
    summary: '开发通知报告保留改绑为取消的可打印字符',
    category: 'interaction',
    listPath: '/vble/systems',
    listLabel: '返回系统页'
  },
  {
    id: 'title-export-email',
    title: '标题读档导出邮箱框',
    icon: '⌨️',
    titleClass: 'text-blue-300',
    summary: '开发通知报告保留可打印的取消改绑键',
    category: 'interaction',
    listPath: '/vble/systems',
    listLabel: '返回系统页'
  },
  {
    id: 'title-save-search',
    title: '标题读档和大陆保存搜索框',
    icon: '⌨️',
    titleClass: 'text-purple-300',
    summary: '开发通知报告保留可打印取消改绑键',
    category: 'interaction',
    listPath: '/vble/systems',
    listLabel: '返回系统页'
  },
  {
    id: 'device-practice-search',
    title: '机关记录和练习选择器搜索',
    icon: '⌨️',
    titleClass: 'text-emerald-300',
    summary: '开发通知报告保留可打印取消改绑键',
    category: 'interaction',
    listPath: '/vble/systems',
    listLabel: '返回系统页'
  },
  {
    id: 'title-interrupt-save-confirm',
    title: '标题中断存档确认窗',
    icon: '⌨️',
    titleClass: 'text-pink-300',
    summary: '开发通知报告将焦点留在当前两个按钮',
    category: 'interaction',
    listPath: '/vble/systems',
    listLabel: '返回系统页'
  },

  // —— Items ——
  {
    id: 'alchemy-recipe-focus',
    title: '调合配方窗口',
    icon: '⌨️',
    titleClass: 'text-cyan-300',
    summary: '开发通知报告左右方向键焦点保持在当前配方选项窗口内移动，不跳转至背后战斗菜单；配方阅读与战斗调合取消操作焦点守卫通过',
    category: 'interaction',
    listPath: '/vble/items',
    listLabel: '返回道具页'
  },
  {
    id: 'shop-qty-edit',
    title: '商店数量编辑',
    icon: '⌨️',
    titleClass: 'text-amber-300',
    summary: '开发通知报告保留改绑为取消的数字，编辑框外仍可取消',
    category: 'interaction',
    listPath: '/vble/items',
    listLabel: '返回道具页'
  },
  {
    id: 'cloud-city-equip-compare',
    title: '云上海市装备对比',
    icon: '⌨️',
    titleClass: 'text-purple-300',
    summary: '开发通知报告跳过禁用购买和切换队员按钮',
    category: 'interaction',
    listPath: '/vble/items',
    listLabel: '返回道具页'
  },

  // —— Characters ——
  {
    id: 'aruno-revisit-portrait',
    title: '阿鲁诺复谈肖像',
    icon: '💬',
    titleClass: 'text-cyan-300',
    summary: '阿鲁诺在原村庄复谈时显示专属肖像；开发通知报告复谈与序章原首谈回归通过',
    category: 'interaction',
    listPath: '/vble/characters',
    listLabel: '返回角色页'
  },
  {
    id: 'evac-clerk-stance',
    title: '疏散书记站姿',
    icon: '💬',
    titleClass: 'text-cyan-300',
    summary: '疏散书记使用新生成的专属透明站姿，保留原肖像；开发通知报告42项检查覆盖原入口进城、两次选答和排水道回城，画面待人工确认',
    category: 'interaction',
    listPath: '/vble/characters',
    listLabel: '返回角色页'
  },

  // —— Monsters / Equipment（整块一条） ——
  {
    id: 'bestiary-cancel-focus',
    title: '怪物图鉴取消键焦点',
    icon: '⌨️',
    titleClass: 'text-amber-300',
    summary: '怪物图鉴详情窗口按取消键（尊重用户改绑）时，先返回图鉴列表并恢复原怪物卡片焦点，再次按取消键才退出图鉴；开发通知报告800×900窗口及F6改绑检查通过',
    category: 'interaction',
    listPath: '/vble/monsters',
    listLabel: '返回魔物页'
  },
  {
    id: 'empty-equip-scheme-tab',
    title: '空装备方案Tab守卫',
    icon: '⌨️',
    titleClass: 'text-amber-300',
    summary: '空装备方案Tab跳过禁用操作，回已保存方案恢复编辑入口；开发通知报告焦点守卫与方案切换通过',
    category: 'interaction',
    listPath: '/vble/equipment',
    listLabel: '返回装备页'
  }
]

export function getGodotNoticeById(id: string): GodotNoticeItem | undefined {
  return GODOT_NOTICES.find((n) => n.id === id)
}

export function getGodotNoticesByCategory(category: GodotNoticeCategory): GodotNoticeItem[] {
  return GODOT_NOTICES.filter((n) => n.category === category)
}

export function getGodotNoticesByListPath(listPath: string): GodotNoticeItem[] {
  return GODOT_NOTICES.filter((n) => n.listPath === listPath)
}

/** 场景页支路卡片脚注（保留独立时点，不合成单一总数） */
export const SCENE_ROUTE_REGRESSION_FOOTNOTE =
  '注：开发通知先后报告海底神殿时点32条（e0c8bdb30）、露莎排洪口时点33条（71be8e046）、泰昆陨石时点34条（44faebba4）、沃水陨石时点35条（31edb1e4d）、露莎地下潮沟时点36条（8d59d4d1d）支路无头集成回归测试通过；具体坐标、解锁条件、敌人配置等细节以游戏实际实装为准'
