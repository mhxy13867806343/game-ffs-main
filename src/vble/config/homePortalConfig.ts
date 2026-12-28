/**
 * 官网首页门户配置中心 (单机 JRPG 官方网站标准架构)
 * 包含：焦点轮播图、新闻公告中心、单机游玩模式、游戏特色、英雄展台、藏经阁攻略
 * 所有数据均支持通过配置在此自由维护与扩充！
 */

import { OFFICIAL_GEOGRAPHY_NOTES, WORLD_SCENES } from './scenesConfig'
import { GAME_DATABASE } from '../data/gameDatabase'
import { jobsList } from './jobsConfig'
import { bossTacticsList } from './bossTactics'
import { vol03GilgameshBattles } from './vol03GilgameshContractConfig'

export interface CarouselBanner {
  id: string
  title: string
  tag: string
  image: string
  link: string
  desc: string
}

export const homeCarouselBanners: CarouselBanner[] = [
  {
    id: 'b-1',
    title: '全新史诗篇章：双月宇宙与光暗主线单机全剧情开放！',
    tag: '版本巨献',
    image: './images/title-banner.png',
    link: '/vble/story',
    desc: '历经始源神殿裂变，光之战士与暗之死囚双线并行，迎战终焉虚无核心！'
  },
  {
    id: 'b-2',
    title: '49层倒序无限深渊竞技场：单机全域Roguelike攀登挑战！',
    tag: '极限爬塔',
    image: './images/battle-preview.png',
    link: '/vble/systems',
    desc: '遭遇每5层首领守关，收集深渊黑金代币，解锁诸神之黄昏·改！'
  },
  {
    id: 'b-3',
    title: `全域地貌拓扑大典：${(GAME_DATABASE.maps || []).length}处已收录秘境与深海海沟空间展开！`,
    tag: '秘境探索',
    image: './images/world-map.png',
    link: '/vble/dungeons',
    desc: '纵贯苍穹浮空遗迹、沉没沃鲁斯塔、卡尔纳克10分钟逃生倒计时！'
  },
  {
    id: 'b-4',
    title: '封印神兵解封与极罕尾巴兑换商：远古神器全矩阵登场！',
    tag: '神兵现世',
    image: './images/shop-preview.png',
    link: '/vble/economy',
    desc: '收集世界各地极罕尾巴，于隐士洞窟兑换烈火圣剑与苍蓝龙枪！'
  }
]

export interface NewsArticle {
  id: string
  type: 'notice' | 'news' | 'act' | 'strategy'
  category: 'version' | 'strategy' | 'world' | 'privilege' | 'update' | 'roadmap'
  typeLabel: string
  tagType: 'error' | 'info' | 'warning' | 'success'
  title: string
  date: string
  author: string
  readTime: string
  views: number
  link: string
  summary: string
  content: string
  isHot?: boolean
}

export const homeNewsList: NewsArticle[] = [
  {
    id: 'n-0-0r',
    type: 'notice',
    category: 'update',
    typeLabel: '安全',
    tagType: 'warning',
    title: '【任务安全】西方王城王冠之托对白代次锁与防篡改闭环实装！',
    date: '10-27',
    author: '双月任务架构组与安全审计司',
    readTime: '3 分钟',
    views: 9780,
    link: '/vble/news/n-0-0r',
    isHot: true,
    summary: '王冠之托任务逻辑全面完成安全收尾，实装对白异步代次锁（_open_generation + 1）与宿主祖先排队删除校验，杜绝任何任务状态非法漂移！',
    content: `
### 🛡️ 西方王城王冠之托对白代次锁与防篡改闭环实装

任务状态机的异步安全性迎来关键技术收尾：

1. **异步对白代次严格锁定 (_open_generation)**：
   - 对话开启时记录当前代次，自然播完时必须精确满足 _open_generation == request.generation + 1。
   - 彻底阻断因快速连击、模态重开或异步并发导致的重复立项漏洞。

2. **宿主生命周期与节点递归审查 (_exchange_host_live)**：
   - 严格审查宿主与所有祖先节点未排队删除（is_queued_for_deletion）。
   - 切图、换周目或换档时旧对话残留回调一律自动作废，杜绝脏状态污染新档。
`
  },
  {
    id: 'n-0-0q',
    type: 'notice',
    category: 'world',
    typeLabel: '支线',
    tagType: 'success',
    title: '【史诗收录】西方王城王冠之托任务链与神秘钥匙物语全息图录上线！',
    date: '10-27',
    author: '双月地理学会与皇家史官室',
    readTime: '3 分钟',
    views: 9940,
    link: '/vble/news/n-0-0q',
    isHot: true,
    summary: '经典史诗支线「西方王城王冠之托与神秘钥匙」全息图录上线，贯穿八张地图的四阶实物交换链条与对白生命周期安全守卫全面解析！',
    content: `
### 👑 西方王城王冠之托与神秘钥匙史诗任务链上线

经典物品交换物语与探索宝库大门全面向冒险者敞开：

1. **四阶实物交换闭环 (ff1_crown_chain)**：
   - 111 王冠（沼泽地宫夺回）➔ 112 水晶眼（归还女巫）➔ 113 苏醒药（唤醒精灵王子）➔ 114 神秘钥匙（ff1_mystic_key）。
   - 获得神秘钥匙后可开启全大陆各处受封印的皇家密室，解锁丰富神兵遗宝。

2. **异步对白生命周期安全票据**：
   - 国王对话开启前冻结会话身份与宿主节点，对话自然完成时核验节点未处于排队删除状态。
   - 阻断跨档、换周目或换人时的 stale 对话回调，确保任务进度纯净无污染。
`
  },
  {
    id: 'n-0-0p',
    type: 'notice',
    category: 'strategy',
    typeLabel: '图鉴',
    tagType: 'warning',
    title: '【图鉴大典】魔物图鉴基础招式全息面板上线，支持独立滚动与模态查阅！',
    date: '10-27',
    author: '双月魔物研究所与百科编纂司',
    readTime: '3 分钟',
    views: 9620,
    link: '/vble/news/n-0-0p',
    isHot: true,
    summary: '怪物百科新增「基础招式记载」入口与全屏暗金模态面板 MonsterKnownMovesView，支持无条件基础招式滚动查阅与全套输入/焦点安全隔离！',
    content: `
### 📖 魔物图鉴基础招式独立全息面板上线

图鉴情报查阅深度与界面交互安全性实现突破升级：

1. **基础招式记载独立视窗 (MonsterKnownMovesView)**：
   - 详情卡片中新增「基础招式记载」操作入口，点击唤起全屏暗金边框视窗。
   - 纵向无级顺滑滚动：仅记载已收录正式配置的无条件基础招式，区隔物理、魔法、MP吸收与状态异能。

2. **严密模态隔离与焦点恢复机制**：
   - 唤起时自动隐藏底层卡片与导航栏，彻底消除旧输入穿透风险。
   - 接入弱引用票据防御：支持返回按钮或快捷键优雅退出并精准归还原焦点，遇换周目或换档平滑回退，零脏状态。
`
  },
  {
    id: 'n-0-0o',
    type: 'notice',
    category: 'world',
    typeLabel: '架构',
    tagType: 'info',
    title: '【底层保障】北窟门户安全会话守卫与转场事务回滚系统实装！',
    date: '10-27',
    author: '双月地下城巡察司与转场工程部',
    readTime: '3 分钟',
    views: 9380,
    link: '/vble/news/n-0-0o',
    isHot: true,
    summary: '大地图与北窟三层之间接入 NorthCaveVisit 专属门户安全会话节点，具备 32px 物理指纹校验、递增序号防重放令牌与加载失败安全回滚机制！',
    content: `
### 🌀 北窟门户安全会话守卫与转场事务回滚系统实装

复杂地下城跨场景转场迎来严格的事务安全体系保障：

1. **强指纹物理门禁校验 (NorthCaveVisit)**：
   - 必须具备 32px 半径的 CircleShape2D 启用碰撞体并标记 click_move_portal，阻断空门与伪造请求。
   - 递增单次消费序号令牌：使用后即时注销，杜绝转场请求重放漏洞。

2. **转场异常安全事务回滚 (begin_transfer/rollback)**：
   - 转场前自动镜像快照关键位置与路径字段。
   - 遇到切图异常或加载中断时，精确回滚在场坐标并平滑解除 _is_transitioning 锁，保障游玩零卡死。
`
  },
  {
    id: 'n-0-0n',
    type: 'notice',
    category: 'strategy',
    typeLabel: '配装',
    tagType: 'warning',
    title: '【配装透视】酒馆悬赏奖励替换对象透视与结构化拒绝原因上线！',
    date: '10-27',
    author: '双月军械所与悬赏公会',
    readTime: '3 分钟',
    views: 9140,
    link: '/vble/news/n-0-0n',
    isHot: true,
    summary: '酒馆高阶悬赏奖励预览接入单件假设替换透视与结构化拒绝原因转译器，支持空槽感知、同件不叠加提示与双手武器副手冲突解析！',
    content: `
### ⚖️ 酒馆悬赏奖励替换对象透视与结构化拒绝原因上线

领赏配装决策迎来高透明度体验升级：

1. **单件假设替换槽位透视 (replacement_text)**：
   - 清晰提示当前同伴槽位原装备与假设替换后的装备对照。
   - 智能识别「空槽」与「当前已装备同件；本次假设不额外叠加」，杜绝误判。

2. **结构化拒绝原因确切提示 (REASON_TEXT)**：
   - 彻底告别模糊报错，精准提示受阻缘由（如双手武器装备时副手盾冲突、职业装备穿戴限制等）。
   - 纯投影只读安全：所有推算严格标明「未领取、未穿戴」，不触发背囊初始化与装备穿脱。
`
  },
  {
    id: 'n-0-0m',
    type: 'notice',
    category: 'update',
    typeLabel: '架构',
    tagType: 'success',
    title: '【核心接入】北窟三层正式收录剧情地图目录，支持现场安全存档！',
    date: '10-27',
    author: '双月持久化引擎室与地宫总务局',
    readTime: '3 分钟',
    views: 9820,
    link: '/vble/news/n-0-0m',
    isHot: true,
    summary: '北窟三层已正式并入剧情地图目录（StoryMapCatalog）与 24 图现场存档矩阵，全面开放探索断点保存与安全脚点恢复！',
    content: `
### 💾 北窟三层正式收录剧情地图目录，支持现场安全存档

底层持久化引擎与剧情地图目录迎来重要收录升级：

1. **24 处正式可选地宫现场存档支持 (GameStateSave)**：
   - 北窟三层（风口、回廊、晶腔）与冰河洞窟、山脊坑道、雷鸣深渊等共计 24 处地图全面支持在场进度保存。
   - 现场坐标恢复算法自动比对 safe_foot，读档精准复原至安全落脚点，杜绝穿墙死档。

2. **宿主弱引用生命周期观察器 (StoryMapScene)**：
   - 场景宿主全面装配弱引用实体监听机制，周目更替、换档、切图时即刻退役回调，杜绝悬挂内存泄漏。
   - 极北深渊区域等级正式定级 Lv.45~60，为玩家提供清晰的难度导引。
`
  },
  {
    id: 'n-0-0l',
    type: 'notice',
    category: 'world',
    typeLabel: '拓扑',
    tagType: 'info',
    title: '【通路图谱】大陆北境通路查询模型上线与连通秘境全域公开！',
    date: '10-27',
    author: '双月地理学会与世界地图测绘总署',
    readTime: '3 分钟',
    views: 9450,
    link: '/vble/news/n-0-0l',
    isHot: true,
    summary: '大地图全新实装 NorthernRouteQueryModel 北境通路拓扑查询架构，动态审查队伍等级与现场物理 Area，向玩家呈现开放地宫的连通脉络与安全返回向导！',
    content: `
### 🌐 大陆北境通路查询模型与连通秘境全域公开

极北大地的复杂地宫群落迎来规范化、安全的动态查询网络：

1. **白名单地图与大陆根入口**：
   - 涵盖冰河洞窟三层、山脊坑道双孔通道、北脊关前哨与北窟三层极寒秘境。
   - 严格沿大陆真实物理入口（冰河洞窟、山脊西口、北脊关自动门、北溟南岸北窟）有向展开，未开放层级严密隐藏。

2. **动态票据与多重安全断路器 (Ticket Life-Cycle)**：
   - 采用弱引用 (WeakRef) 绑定宿主与玩家，切图、转场、战斗或剧情对话时自毁旧票据，确保数据始终严谨新鲜。
   - 纯投影只读安全：不写数据库、不改存档、不超游传送，全心守护单机 JRPG 的沉浸式探索乐趣。
`
  },
  {
    id: 'n-0-0k',
    type: 'notice',
    category: 'world',
    typeLabel: '秘境',
    tagType: 'success',
    title: '【秘境解禁】北溟南岸北窟三层路线大典与地下景物调查系统上线！',
    date: '10-27',
    author: '双月地理学会与极北探险司',
    readTime: '3 分钟',
    views: 8960,
    link: '/vble/news/n-0-0k',
    isHot: true,
    summary: '极北秘境北窟三层地下路线（NorthCaveRoute）与景物调查系统（NorthCaveSites）全面开放，完成龙骑士第2章主线即刻解禁探索！',
    content: `
### 🏔️ 北溟南岸北窟三层路线大典与地下景物调查系统上线

极北风雪中的远古秘境揭开神秘面纱，三层地下城网络全面接通：

1. **三层受控地下门禁网络 (NorthCaveRoute)**：
   - 纵贯一层北窟风口、二层北窟回廊与三层北窟晶腔，支持相邻门禁双向受控跃迁。
   - 解禁节拍锁定主线任务【重拾信任】(ch02_restore_trust)，完成龙骑士第二章后方可进入。
   - 大地图安全返场点 (1200, 268) 严格调校，避让旧北脊关 (loc_north_pass) 自动门 32px 触发圆。

2. **原场景景物调查多重校验 (NorthCaveSites)**：
   - 收录冰裂风口石刻、回廊断壁铭文与极地晶腔核心三处地脉古迹。
   - 纯读状态机校验：严格核验宿主、剧情图、队伍与周目，零数据库写入，提供沉浸式风土品读。
`
  },
  {
    id: 'n-0-0j',
    type: 'notice',
    category: 'update',
    typeLabel: '交互',
    tagType: 'success',
    title: '【交互升级】道具菜单同伴快捷轮换与北窟三层地下路线环境实装！',
    date: '10-27',
    author: '双月界面体验组与地下城巡察司',
    readTime: '3 分钟',
    views: 7390,
    link: '/vble/news/n-0-0j',
    isHot: true,
    summary: '道具菜单全新上线 ItemUITargetSwitch 快捷同伴轮换控制器，单体道具一键切换受药对象；北窟三层路线环境（NorthCaveRouteTopology）全面竣工！',
    content: `
### 🔄 道具目标快捷轮换与北窟三层路线环境实装

探险补给效率与地下城探索体验迎来双重飞跃：

1. **道具菜单同伴目标快速切换 (ItemUITargetSwitch)**：
   - 标题栏右侧接入「上一位 / 下一位」对称控制键，实现受药目标快速循环。
   - 具备修订版本戳 (Revision Stamp) 机制：物品、队列或人员变动时即时重签回调，防错选防漂移。

2. **北窟三层路线环境拓扑 (NorthCaveRouteTopology)**：
   - 覆盖北窟风口、回廊暗道与晶腔祭坛三层完整地下空间。
   - 搭载 safe_foot 安全落脚点审查算法：遇异常坐标自动平滑回退本层基准点，彻底杜绝穿墙空跌。
`
  },
  {
    id: 'n-0-0i',
    type: 'notice',
    category: 'update',
    typeLabel: '图鉴',
    tagType: 'info',
    title: '【图鉴透视】魔物已击败快照已知招式白名单解析与分类系统实装！',
    date: '10-27',
    author: '双月魔物研究所与战术参谋部',
    readTime: '3 分钟',
    views: 8150,
    link: '/vble/news/n-0-0i',
    isHot: true,
    summary: '魔物大图鉴实装 MonsterKnownMoves 招式白名单系统，物理、魔法、MP吸收与状态招式四维精细化分类呈现，权威杜绝参数泄露！',
    content: `
### 👾 魔物已击败快照已知招式白名单解析系统

为了保障魔物图鉴情报的严谨性与安全性，图鉴系统全面接通已知招式白名单解析架构：

1. **四维基础招式精细分类 (MonsterKnownMoves)**：
   - 细致区隔物理招式、魔法招式、MP吸收招式与状态招式，卡片与详情弹窗同步展示高辨识度徽章。
   - 严格参数白名单过滤：同名同型智能去重，杜绝出招概率、伤害浮动或未触发状态的误导。

2. **权威纯读与已击败快照校验**：
   - 仅解析已收录正式击败快照，不推测下一招行为，不泄露底层 AI 变量与私有资源路径。
`
  },
  {
    id: 'n-0-0h',
    type: 'notice',
    category: 'world',
    typeLabel: '风土',
    tagType: 'info',
    title: '【风土大典】大地图区域百科风土拓扑与双界调色板视图上线！',
    date: '10-27',
    author: '双月地理学会与大地图测绘总署',
    readTime: '3 分钟',
    views: 9280,
    link: '/vble/news/n-0-0h',
    isHot: true,
    summary: '大地图百科上线非侵入式区域风土多边形预览画布 EncyclopediaRegionView，支持海岸水域多边形、山脉丛林古道与光暗双界调色板！',
    content: `
### 🗺️ 大地图区域百科风土拓扑与双界调色板视图

世界场景与风土系统迎来全新的轻量化高精度预览模块：

1. **精确海岸水域与多边形地形要素 (EncyclopediaRegionView)**：
   - 严格读取世界地图多边形 JSON 规范，渲染海岸线、连绵山脉、郁郁丛林与古道主干。
   - 纯画布轻量变换：不创建任何探索场景节点与玩家物理实体，零性能开销。

2. **光暗双界逆转调色板 (Dual Palettes)**：
   - 随光之界与暗之界时空转换自适应调整色基，呈现鲜明的世界线风貌。
   - 支持多场景入口一键漫游对齐与手势拖拽安全隔离。
`
  },
  {
    id: 'n-0-0g',
    type: 'notice',
    category: 'strategy',
    typeLabel: '交互',
    tagType: 'success',
    title: '【体验革新】职业特技战斗入列资格判读与道具使用智能摘要上线！',
    date: '10-27',
    author: '战斗系统工程部与界面体验研习社',
    readTime: '3 分钟',
    views: 10450,
    link: '/vble/news/n-0-0g',
    isHot: true,
    summary: '特技入列三要素审查系统 JobSkillDescriptionEligibility 权威上线，实时解析任职、JLV与传承缺口；道具菜单接入 ItemUIUseSummary 智能目标与环境许可提示！',
    content: `
### 📜 职业特技战斗入列资格判读与道具使用智能摘要系统

本次更新聚焦于菜单信息的权威性与直观性，杜绝玩家在技能配置与道具使用时的信息误导：

1. **职业特技全息解锁与入列三要素审查 (JobSkillDescriptionEligibility)**：
   - 严格审查队员当前任职、JLV 阶梯与剧情旗标传承。
   - 未任职者提示“当前未任此职业”，等级不足者提示“尚需 JLV X”，缺传承者提示“尚缺额外剧情传承”。
   - 明确过滤主动战斗特技与常驻被动能力，确保战斗快捷队列清晰准确。

2. **道具使用合同智能动态摘要 (ItemUIUseSummary)**：
   - 重要道具明确标注“重要道具 · 不能直接使用或丢弃”。
   - 休息道具（帐篷/小屋）精准区分“使用对象：当前全队”与“休息道具 · 无法在此使用”。
   - 菜单使用权限与单体/群体指向目标智能回退高亮。
`
  },
  {
    id: 'n-0-0f',
    type: 'notice',
    category: 'update',
    typeLabel: '配装',
    tagType: 'info',
    title: '【配装进化】角色三套方案预设快照管理与魔法教材双轨溯源上线！',
    date: '10-27',
    author: '神兵工坊与皇家魔导院',
    readTime: '3 分钟',
    views: 11840,
    link: '/vble/news/n-0-0f',
    isHot: true,
    summary: '神兵配装模拟器全面支持每位角色 3 份独立预设方案快照保存与一键应用；魔法大典接入 MagicUILearningSource 双轨教材溯源！',
    content: `
### 🎽 全员装备三套方案预设与魔法教材双轨溯源系统

本次更新为各位光暗战士带来更灵活的配装流派管理与魔法学习溯源体验：

1. **每角色 3 份配装预设方案快照 (EquipmentPresets)**：
   - 在配装模拟器中支持对当前选中角色切换方案 1 / 方案 2 / 方案 3。
   - 提供「💾 保存为方案」与「⚡ 应用方案」一键流转，六槽完整契约校验，天然二刀流与副手盾牌互斥守恒。

2. **魔法教材来源双轨透视 (MagicUILearningSource)**：
   - 区分【队伍共享教材】与【本人专属教材】，精准溯源技能习得来源。
   - 动态解析角色当前职业施法权，为转职策略提供权威参考。
`
  },
  {
    id: 'n-0-0e',
    type: 'notice',
    category: 'privilege',
    typeLabel: '安全',
    tagType: 'warning',
    title: '【底层加固】外部存档字段安全预检体系与悬赏神装瞬时假设对照系统上线！',
    date: '10-27',
    author: '双月数据安全组与配装研习社',
    readTime: '3 分钟',
    views: 13210,
    link: '/vble/news/n-0-0e',
    isHot: true,
    summary: '推出 SaveBackupInspection 备份多槽位完整性字段自检，具备 8 MiB 保护与双哈希对比防篡改；领赏前同步实装 BountyRewardEquipmentCompare 瞬时换装对照！',
    content: `
### 🛡️ 存档安全自检防线与悬赏神装瞬时假设对照

客户端迎来两大底层高可靠性支持组件：

1. **外部存档完整性安全自检防线 (SaveBackupInspection)**：
   - 8 MiB 文件体积上限保护与前后哈希比对，防止超大异常文件或并发篡改。
   - 分页无损投影：每页 5 条记录呈现角色、等级与章节节拍，支持纯读预检，零污染零写入。
   - 严格的整单整份拒收原则，杜绝损坏槽位残存。

2. **悬赏神装瞬时假设对照服务 (BountyRewardEquipmentCompare)**：
   - 领赏前借正式 Offer 假设替换当前在控队员装备，即刻预览攻击、防御、魔防与速度差异。
   - 零初始化实体、不入包、不修改游戏状态，支持双持基底无损换算。
`
  },
  {
    id: 'n-0-0d',
    type: 'notice',
    category: 'update',
    typeLabel: '系统',
    tagType: 'success',
    title: '【实战辅助】大地图悬赏实时巡航 HUD 与王城酒馆微醺情报点单上线！',
    date: '10-27',
    author: '大地图导航司与王城酒馆公会',
    readTime: '3 分钟',
    views: 15420,
    link: '/vble/news/n-0-0d',
    isHot: true,
    summary: '全域大地图新增 BountyTrackingHUD 巡航雷达与动态标记 Marker，击破前后自动流转交还；王城酒馆实装淡麦酒醒酒步距仿真与矮人黑啤怪物属性情报浏览器！',
    content: `
### 🧭 大地图悬赏巡航 HUD 与酒馆微醺情报点单系统实装

冒险者在大地图与王城酒馆中的探索体验迎来多维优化：

1. **大地图独立悬赏巡航 HUD (BountyTrackingHUD)**：
   - 挂载于 CanvasLayer 5，针对 Rank D～S 全阶悬赏实时指示目标方位与场景信息。
   - 击破目标后，HUD 自动无缝流转为【晨辉王城酒馆·悬赏领赏员】交还导向，支持展开查看详细提示。
   - 具备严格的幂等安全安装，对话锁定与菜单展开时自动休眠。

2. **王城酒馆微醺步距物理仿真**：
   - 清冽淡麦酒 (10G)：饮酒后需在酒馆实际移动 30 步醒酒，醉酒时侍者将提供专属生动醉话。
   - 离开酒馆瞬时清醒，醉意不计入存档，动效遵从全局震动开关。

3. **矮人黑啤与常驻属性情报浏览器**：
   - 矮人黑啤 (50G)：购买解锁沼泽洞窟绿色粘液怪弱点与元素承伤倍率，常驻浏览器永久免费重读。
`
  },
  {
    id: 'n-0-0c',
    type: 'notice',
    category: 'update',
    typeLabel: '图鉴',
    tagType: 'info',
    title: '【图鉴升级】魔物全息图鉴常驻物理承伤透视与高阶悬赏联查系统实装！',
    date: '10-27',
    author: '双月魔物研究所与战术参谋部',
    readTime: '3 分钟',
    views: 18920,
    link: '/vble/news/n-0-0c',
    isHot: true,
    summary: '全域魔物图鉴迎来重大升级！新增酒馆高阶悬赏专属分类、常驻物理承伤因子（Physical Multiplier）透视与首领战术多向深度链接。',
    content: `
### 👾 全域魔物图鉴深度升级与高阶悬赏联查系统

为了给各位冒险者提供更加精准的战场情报，魔物大图鉴系统现已全面接入最新底层战斗模型：

1. **酒馆高阶悬赏专属分类与标识**：
   - 快速聚合王城酒馆通缉的 Rank A 强化奇美拉、Rank S 死神之眼、Rank B 僵尸龙等稀有悬赏首领。
   - 卡片与表格双重视图均标有高对比度通缉勋章，点击可直接查阅酒馆悬赏契约与首领攻坚战术。

2. **常驻物理承伤因子 (Physical Multiplier) 透视**：
   - 严格依据实机正式击败快照呈现目标常驻物理承伤基准，杜绝未记载情况下的虚构推测。
   - 标注全状态免疫与破韧机制，为战前阵容配置与弱点打击提供第一手科学依据。

3. **四维空间与地貌拓扑多向深链**：
   - 地貌拓扑与地下城导览页打通主线 44 节拍雷达、战术攻坚指南与魔物图鉴，实现全景式信息闭环。
`
  },
  {
    id: 'n-0-0',
    type: 'notice',
    category: 'update',
    typeLabel: '更新',
    tagType: 'success',
    title: '【重磅实装】主线全域目标追踪与真实居民雷达标记系统上线！',
    date: '10-27',
    author: '双月世界架构与导航引擎组',
    readTime: '3 分钟',
    views: 31250,
    link: '/vble/news/n-0-0',
    isHot: true,
    summary: '主线 ch01～ch12 全 44 个节拍方位导航正式接通！搭载单宿主弱引用真实居民来源登记器，实现实体级地图 Marker 纯读安全投影。',
    content: `
### 🧭 主线目标全域追踪与居民标记系统正式交付

冒险者们无需再为迷失主线路线或错失剧情 NPC 而困惑！最新客户端版本已正式接通主线目标全域导航体系与居民来源登记架构：

1. **44 个主线节拍全域雷达联动**：
   - 从早期树屋、始源神殿到中段沙月贫民区、晚期旧酒馆，全 44 个剧情节拍方位现已实现地图雷达 HUD 的即时联动。
   - 保持严格的只读八字段目标结构，不修改既有剧情逻辑或游戏全局状态。

2. **单宿主真实居民登记器 (ResidentSourceRegistry)**：
   - 独立生命周期管理：仅在正式场景挂载弱引用子节点，避免静态全局强引用泄漏。
   - 严苛的纯读查询门禁：在发生转场过渡、剧情对话、菜单操作或神殿机关遮罩时自动阻断授标，同访问模式解锁后瞬时恢复。
   - 探索安装器挂钩 (Hook)：在 NPC 实体创建与外观配置完成后自动登记有效票据，杜绝未登记替身或跨图伪冒。

3. **任务导航与体验优化**：
   - 地图 Marker 与实体坐标保持像素级一致，支持动态退树墓碑判定，确保体验平滑稳定。
`
  },
  {
    id: 'n-0-0b',
    type: 'notice',
    category: 'version',
    typeLabel: '版本',
    tagType: 'warning',
    title: '【悬赏解禁】王城酒馆高阶看板开放：Rank A 奇美拉王与通关专属 Rank S 死神之眼参战！',
    date: '10-26',
    author: '酒馆佣兵工会与悬赏司',
    readTime: '4 分钟',
    views: 28410,
    link: '/vble/news/n-0-0b',
    isHot: true,
    summary: '王城酒馆悬赏看板全面升级！D/C/B 领赏后开放 Rank A 强化奇美拉，通关后开放终极 Rank S 死神之眼，耐火斗篷与钻石胸甲等神装静待勇者！',
    content: `
### ⚔️ 晨辉王城酒馆高阶悬赏全面解禁

王城佣兵工会正式发布高危目标通缉令！完成前期悬赏考验的冒险者将迎来更高层级的讨伐契约：

1. **Rank A·强化奇美拉讨伐**：
   - **接取前置**：本周目完成并领取 Rank D、C、B 级悬赏。
   - **出现区域**：混沌神殿南侧中央通道专属出现点位（Lv5 普通完整模板，可逃跑重试）。
   - **契约报酬**：耐火斗篷（火伤减半）×1、护盾指环（开场赐予护盾）×1 与 35,000G 一次性发放。

2. **Rank S·死神之眼讨伐（周目通关限定）**：
   - **接取前置**：本周目完成并领取 D/C/B/A 级悬赏，且**本周目已达成通关**。
   - **出现区域**：混沌神殿专属死神之眼，具备极高生命值与不死系特性。
   - **契约报酬**：钻石胸甲（雷伤减半）×1、盗贼小手（极速+4）×1 与 100,000G 丰厚巨款！

3. **领赏与周目继承规范**：
   - 三项奖励均拥有背包空间后方可领取，空间不足可保留待领；新周目重置悬赏进度，继承装备不折抵当轮资格。
`
  },
  {
    id: 'n-0-1',
    type: 'notice',
    category: 'update',
    typeLabel: '更新',
    tagType: 'success',
    title: '【更新回顾】区域风土志、探索地图与主角专属神装资料整理',
    date: '10-21',
    author: '罪终幻想之太阳的毁灭研发与编年组',
    readTime: '3 分钟',
    views: 19820,
    link: '/vble/news/n-0-1',
    isHot: true,
    summary: '回顾 10-21 门户资料整理：区域风土志、探索地图与主角专属神装介绍，收录范围以各资料页为准。',
    content: `
### 📜 核心更新综述
本篇记录 10-21 的门户资料整理内容。门户资料由配置手工维护，收录范围以各资料页为准；本文不作为客户端当前地图总数或功能状态的统计。

1. **区域风土志资料整理**：
   - 包含从「始源之森·初诞之地」到「虚无界·始源裂隙」的完整地理背景、生态气候与晶石脉络。
   - 新增米西迪亚遗迹、精灵之泉、卡尔纳克陨石坑周边生态的地质科考附录。

2. **探索大地图与地下城场景资料**：
   - 全面囊括主线 30 章节所有地城、隐秘洞窟、避难所与深海海沟。
   - 「米西迪亚·秘法卷轴库」录入图鉴，拥有独立的古魔法典籍借阅机制。

3. **主角专属本命神装**：
   - **李川**：始源圣剑·创世纪（物攻+280，全属性抗性+20%）
   - **林月**：苍穹月轮杖·辉夜（魔攻+310，咏唱时间缩短30%）
   - **风清扬**：疾风迅雷弓·破空（暴击率+35%，速度+45）
   - **白玲**：虚空圣典·终焉（魔法伤害+25%，全屏复活）
`
  },
  {
    id: 'n-0-2',
    type: 'act',
    category: 'roadmap',
    typeLabel: '规划',
    tagType: 'warning',
    title: '【未来前瞻】大招 Cut-in 演出、云端存档同步与神兵炼金附魔规划路线图公布！',
    date: '10-21',
    author: '战斗系统主策团队',
    readTime: '4 分钟',
    views: 15430,
    link: '/vble/news/n-0-2',
    isHot: true,
    summary: '次世代 JRPG 特色演化白皮书公开！涵盖角色必杀奥义 Cut-in 立绘特写、多端云存档互通与自由度极高的神兵炼金附魔系统。',
    content: `
### 🚀 下阶段重大研发里程碑

研发团队正紧锣密鼓地推进后续版本的功能规划，以下模块已进入原型验证与开发攻坚阶段：

#### 1. 必杀技 2D+Spine 动态特写 Cut-in
- 在角色施放极限奥义（如李川「极·天霸断空斩」）时，触发全屏动态立绘切镜与震动反馈。
- 采用像素粒子混合次世代光效，复现经典黄金时代街机与主机的震撼视觉。

#### 2. 本地与云端存档双向镜像
- 在现有的本地 JSON + 内存双重防坏档基础上，接入加密跨端云存档同步。
- 支持 PC、Mac、移动端设备即时无缝切换进度。

#### 3. 神兵炼金附魔实验室
- 开放自由打孔与符文石镶嵌机制，玩家可将火之水晶碎片融汇入武器，赋予普通攻击「流火裂地」等质变词条。
- 200+ 种词缀随心组合，打造属于每个勇者的唯一圣物。

#### 4. 倒序深渊 100 层超限界挑战
- 突破现有 49 层限制，开启后半段「虚空裂隙」高维挑战。
- 引入 BOSS 动态词缀随机组合系统，每次爬塔都是全新博弈。
`
  },
  {
    id: 'n-1',
    type: 'notice',
    category: 'version',
    typeLabel: '版本',
    tagType: 'error',
    title: '【单机重磅】罪终幻想之太阳的毁灭 V2.2 正式完整版发布，离线全战役畅玩！',
    date: '10-21',
    author: 'Godot 引擎集成组',
    readTime: '5 分钟',
    views: 26800,
    link: '/vble/news/n-1',
    isHot: false,
    summary: '双月宇宙单机版迎来 V2.2 核心大版本！全 30 章史诗主线剧情完整解禁，本地防坏档双重持久化驱动，CRT 复古扫描线视效全端实装。',
    content: `
### ⚔️ V2.2 完整版重大更新说明

《罪终幻想之太阳的毁灭》V2.2 离线单机正式版本现已全面开放！玩家无需连接任何网络服务器，即可在单机环境中畅享纯正的黄金时代 JRPG 沉浸体验。

#### 🎯 核心特性清单
1. **主线战役完整开放**：
   - 始源神殿的裂变，双月宇宙的光暗双线纠葛，向虚无核心进军的终极决战。
   - 所有剧情节点、支线谜题、迷宫机关均实现纯单机无障碍运行。

2. **已收录经典职业水晶系统**：
   - 战士、黑魔法师、白魔法师、青魔法师、龙骑士、侍、药师等 ${jobsList.length} 个已收录职业全面就绪。
   - 彻底自由的技能继承树与双职业混搭组合。

3. **三重防坏档数据保障引擎**：
   - 内存热快照、本地 JSON 持久化与二进制签名双重对齐，断电、卡退自动瞬时恢复。
   - 支持多存档位独立管理与一键备份导入导出。

4. **CRT 复古显像管滤镜模式**：
   - 完美适配 4K 与 Retina 视网膜屏，精准模拟 90 年代街机显像管微扫描线与色彩溢出氛围。
`
  },
  {
    id: 'n-2',
    type: 'act',
    category: 'privilege',
    typeLabel: '特权',
    tagType: 'warning',
    title: '【开荒福利】通关序章直接激活「莫古利信物」与初始四神职业特权能力盘',
    date: '10-21',
    author: '特权与福利发放中心',
    readTime: '2 分钟',
    views: 19800,
    link: '/vble/news/n-2',
    isHot: true,
    summary: '单机新手专属特权加护！通关序章主线「始源之光」后，全队即刻激活莫古利信物，享经验/金币 20% 加成及初始神职特权能力盘！',
    content: `
### 🎁 单机新手拓荒特权指南

为了让初踏双月大陆的冒险者能更平滑地体验游戏丰富的职业策略与战斗深度，单机版本特别设立了开荒守护特权：

#### 🌟 特权权益详情
1. **「莫古利守护信物」挂饰**：
   - 获取条件：完成序章「始源神殿的裂变」剧情对话。
   - 特权效果：战斗结算获得的职业技能点（ABP）提升 **+20%**，金币获取量提升 **+25%**。

2. **初始四神职业特权能力盘解锁**：
   - 骑士能力盘：初始免费激活「坚韧壁垒（受暴击率-15%）」。
   - 白魔能力盘：初始免费激活「慈爱心流（全体生命回复量+10%）」。
   - 黑魔能力盘：初始免费激活「元素共鸣（法力消耗-10%）」。
   - 武僧能力盘：初始免费激活「寸劲蓄力（空手普攻几率二连击）」。

3. **便携式宿屋结晶**：
   - 允许在迷宫任意存盘点直接使用，瞬间恢复全队 HP/MP 并清除所有负面状态。
`
  },
  {
    id: 'n-3',
    type: 'strategy',
    category: 'strategy',
    typeLabel: '攻略',
    tagType: 'success',
    title: '【大神秘籍】欧米茄与神龙全灭逃课指南：火焰珊瑚戒指双抗配装解析',
    date: '10-20',
    author: '深渊高难特攻组',
    readTime: '6 分钟',
    views: 34120,
    link: '/vble/news/n-3',
    isHot: false,
    summary: '面对两大终极隐世古神欧米茄与真神龙毫无招架之力？核心关键在于「珊瑚戒指」与「火焰盾」的双吸收免疫链，手把手教你零死逃课击破！',
    content: `
### 🐉 终极双神逃课克制方案

欧米茄（Omega）与神龙（Shinryu）作为双月大陆两大极限隐藏 BOSS，拥有瞬秒全队的暴击 AOE 技能。掌握机制与特定饰品，即可化暴虐为生命甘霖！

#### 🛡️ 神龙：潮汐与原子射线防御链
1. **起手必杀技应对**：
   - 神龙开局必定释放全屏水系大招「大海啸（Tidal Wave）」，造成 8000+ 超界伤害。
   - **破法对策**：全员 4 人必须装备 **【珊瑚戒指 (Coral Ring)】**，水属性伤害将 100% 转化为生命吸收，直接化杀招为全员满血！

2. **原子射线与核爆**：
   - 副手佩戴 **【烈火之盾】** 抵消火属性暴击，利用侍职业的「白刃取」抵消神龙物理二连爪击。
   - 龙骑士佩戴「飞龙之枪」连续使用「起跳（Jump）」回避神龙地面大招并造成 9999 破防贯穿暴击。

#### 🤖 欧米茄：波动炮与混乱反射
1. **波动炮抗性**：
   - 欧米茄每 3 回合施放「波动炮」，附带百分比扣血与极度盲目。
   - 配装白魔职业「全域护壁」+ 药师调合「巨人之药（HP上限翻倍）」。
2. **弱点雷属性突贯**：
   - 魔法剑士副职附魔「雷牙魔法剑 LV6」，配合忍者双持「佐助之刀」，一回合可打出 8 段 9999 致命输出！
`
  },
  {
    id: 'n-4',
    type: 'news',
    category: 'world',
    typeLabel: '世界',
    tagType: 'info',
    title: '【大桥死斗】剑豪吉尔伽美什六战全套源氏神装偷窃机制与掉落表公布',
    date: '10-19',
    author: '双月机密探勘学会',
    readTime: '4 分钟',
    views: 22100,
    link: '/vble/news/n-4',
    isHot: false,
    summary: '游荡于裂隙与大桥之上的传奇剑豪吉尔伽美什，其随身所穿的「源氏四件套」是单机版本的终极毕业轻重铠防具！六次遭遇战全偷窃时机详解。',
    content: `
### ⚔️ 剑豪吉尔伽美什源氏套偷窃时间表

吉尔伽美什是大桥死斗的主角，在整个单机战役中会与主角团交锋六次。只有在特定形态转换后，盗贼的「神偷（Steal）」技能才能窃取其传世神装！

#### 📦 源氏神装掉落与盗取节点
1. **第二战：卡尔纳克城大桥退却战**：
   - 目标道具：**源氏之护手（Genji Glove）**（效果：允许双持单手武器且不减攻击力）。
   - 盗取时机：将其生命值压低至 50% 以下，触发其自言自语并强化「加速+护盾」的瞬间，立即偷取！

2. **第四战：艾克斯迪斯城堡顶层**：
   - 目标道具：**源氏之盔（Genji Helm）**（防御+15，魔防+5，免疫混乱与睡眠）。
   - 盗取时机：恩奇都（Enkidu）登场并被消灭后，吉尔伽美什变身八臂形态时偷取。

3. **第五战：次元夹缝孤岛**：
   - 目标道具：**源氏之盾（Genji Shield）**（物理回避率高达 50% 的顶级神盾）。
   - 盗取时机：战斗开局第一回合即可尝试盗取，成功率约 33%。

4. **第六战：次元神殿终曲**：
   - 目标道具：**源氏之铠（Genji Armor）**（重甲之王，物防+22，免疫剧毒与即死）。
   - 盗取时机：其施展「王者之剑·伪」自爆牺牲助战前偷取。
`
  },
  {
    id: 'n-5',
    type: 'strategy',
    category: 'strategy',
    typeLabel: '攻略',
    tagType: 'success',
    title: '【药师秘传】生体质变调合实验室：两两融合超强神药配方全览',
    date: '10-18',
    author: '皇家炼金学者协会',
    readTime: '5 分钟',
    views: 17650,
    link: '/vble/news/n-5',
    isHot: false,
    summary: '药师职业的专属绝技「调合（Mix）」能将背包中的两件普通素材催化为逆天神药！无论是全员霸体、龙族增伤还是瞬间复活，尽在本篇秘传。',
    content: `
### 🧪 药师绝技：核心神药调合配方

药师职业在单机高难挑战中是绝对的核心辅助，调合出的神药不消耗 MP，且拥有无法被 BOSS 驱散的独立增益效果！

| 素材 A | 素材 B | 合成药剂名称 | 战斗实效 |
| :--- | :--- | :--- | :--- |
| **龙之牙** | **圣水** | **龙之力 (Dragon Power)** | 目标当前等级+20，物攻/魔攻/防御同步暴涨，持续至战斗结束 |
| **龙之牙** | **以太** | **龙息喷射 (Dragon Breath)** | 扣除当前目标现有生命值的一半（上限9999）无视防御 |
| **暗黑物质**| **不死鸟之尾** | **暗之挽歌 (Shadow Flare)** | 对全体敌方造成暗黑重力冲击与持续剧毒 |
| **圣水** | **高级回复药** | **起死回生 (Resurrect)** | 复活一名阵亡同伴，HP 与 MP 同步补满 100% |
| **海龟壳** | **以太** | **急速回天 (Haste Drink)** | 赋予目标永久性急速状态，ATB 充能速度加快 50% |
`
  },
  {
    id: 'n-6',
    type: 'notice',
    category: 'version',
    typeLabel: '版本',
    tagType: 'error',
    title: '【引擎补丁】Godot 4.6 本地多槽位存档快照与 Xbox/PS 手柄震动适配更新',
    date: '10-17',
    author: '底层架构与适配工坊',
    readTime: '3 分钟',
    views: 14200,
    link: '/vble/news/n-6',
    isHot: false,
    summary: 'Godot 4.6 专用单机优化补丁发布！引入 10 个独立本地快照存档槽位，全面兼容 Xbox Series 与 PS5 DualSense 原生自适应扳机与震动反馈。',
    content: `
### 🎮 引擎底层优化说明

本次补丁针对 PC/Mac 本地运行环境进行了深度底盘打磨，极大提升了单机离线运行的操作手感与数据安全性：

1. **十槽位独立存档快照体系**：
   - 彻底废除单一覆盖机制，玩家可在任意城镇宿屋与大地图设立多分支独立存档。
   - 新增「自动保存（Auto-Save）」专属槽位，每次切换场景自动静默备份。

2. **手柄原生震动反馈适配**：
   - 完美适配 Xbox Wireless Controller、PlayStation 5 DualSense 及 Switch Pro 手柄。
   - 释放召唤兽奥义、受到致命一击以及钓鱼/开宝箱时提供细腻的触觉震颤。

3. **高帧率与宽屏自适应**：
   - 完美解除 60Hz 帧率限制，支持 120Hz/144Hz 电竞高刷屏流畅渲染。
   - 动态调整 UI 比例，21:9 超宽带鱼屏两侧自动拓展精致像素环境边饰。
`
  },
  {
    id: 'n-7',
    type: 'act',
    category: 'privilege',
    typeLabel: '特权',
    tagType: 'warning',
    title: '【极限挑战】通关49层倒序深渊即赠「龙王契约证」与唯一神器诸神之黄昏',
    date: '10-16',
    author: '倒序深渊裁判所',
    readTime: '4 分钟',
    views: 25300,
    link: '/vble/news/n-7',
    isHot: false,
    summary: '49层倒序无限深渊挑战现已全线解禁！通关者可获得最高无上荣誉奖励：龙王巴哈姆特永恒契约证与唯一全属性神剑「诸神之黄昏·真」。',
    content: `
### 🏛️ 倒序深渊 49 层登顶特权大奖

深渊竞技场是单机后期的终极 Roguelike 攀登挑战，每 5 层设立一道守关首领，禁止携带外界消耗品，考验纯粹的队伍构筑与技能循环。

#### 🏆 终极登顶通关奖励
1. **「诸神之黄昏·真 (Ragnarok True)」**：
   - 攻击力高达 **+255**，普通攻击必定触发「圣光爆裂（Holy）」追加魔法伤害。
   - 佩戴者全属性（力、敏、体、智、精）全额 +15。

2. **龙王巴哈姆特「终焉契约证」**：
   - 召唤耗蓝减半，龙王大招「亿万百万核爆（Megaflare）」解除伤害上限，允许打出单发 99,999 破界伤害！

3. **深渊征服者独家称号**：
   - 主菜单与角色面板点亮暗金专属桂冠徽章，解锁二周目噩梦模式直通车。
`
  },
  {
    id: 'n-8',
    type: 'news',
    category: 'world',
    typeLabel: '世界',
    tagType: 'info',
    title: `【双月地理】从沉没沃鲁斯塔到卡尔纳克陨石坑：${OFFICIAL_GEOGRAPHY_NOTES.length}处地貌生态考察笔记`,
    date: '10-15',
    author: '双月地理勘查学会',
    readTime: '5 分钟',
    views: 18700,
    link: '/vble/news/n-8',
    isHot: false,
    summary: `双月大陆已收录 ${WORLD_SCENES.length} 处场景与 ${OFFICIAL_GEOGRAPHY_NOTES.length} 处官方风土节点。从沉入水下百米的古文明沃鲁斯塔，到燃烧着地脉火晶石的卡尔纳克陨石坑，全景人文图卷展开。`,
    content: `
### 🌍 双月大陆生态与地貌考察报告

大陆历经千年变迁，水、火、风、土等始源水晶构成了世界稳定的基石。本篇考察笔记汇集了地理学家们数十年的实地探勘手记：

#### 🌊 水之遗迹：沉没的沃鲁斯塔
- 曾是水之水晶的供奉圣殿，在水晶破碎后轰然坍塌落入深海。
- 只有获取潜水艇并装备「潜水服（Gills）」的勇者才能进入探索。塔内水压会对角色施加 10% 减速 Debuff，但蕴藏着上古青魔法卷轴。

#### ☄️ 火之烈焰：卡尔纳克陨石坑
- 远古天外星辰坠落砸穿了地壳火脉，周围长年弥漫着高温蒸汽与熔岩史莱姆。
- 陨石核心深处隐藏着古代星际跳跃装置的残骸，也是后续前往苍穹浮空城的能量充能基站。
`
  },
  {
    id: 'n-9',
    type: 'strategy',
    category: 'strategy',
    typeLabel: '攻略',
    tagType: 'success',
    title: '【隐藏商旅】神秘隐士洞窟极罕尾巴兑换商刷新机制与终极神装指南',
    date: '10-14',
    author: '黑市与奇货行商工会',
    readTime: '4 分钟',
    views: 21900,
    link: '/vble/news/n-9',
    isHot: false,
    summary: '在世界各大极隐秘角落击败稀有怪物，有极小概率掉落极罕彩色尾巴。隐士洞窟的老行商究竟收藏了哪些稀世珍宝？',
    content: `
### 🌈 极罕尾巴收集与神级兑换清单

极罕尾巴是单机收集党最高价值的战利品！集齐对应颜色的尾巴后，可在位于瀑布后方的「隐士洞窟」寻找收藏家进行 1:1 终极兑换：

1. **粉红之尾 (Pink Tail)**：
   - 刷怪点：月之地下溪谷稀有遭遇「粉红布丁（Flan Princess）」。
   - 兑换圣物：**洋葱铠甲 (Onion Armor)** —— 随着角色等级提升无限增幅全防御的终极神铠！

2. **赤红之尾 (Red Tail)**：
   - 刷怪点：熔岩洞窟底层「红龙（Red Dragon）」。
   - 兑换圣物：**洋葱剑 (Onion Sword)** —— 物理命中率 100%，无视目标护甲的传世神剑。

3. **苍蓝之尾 (Blue Tail)**：
   - 刷怪点：深海海沟「雷霆雷龙（Thunder Dragon）」。
   - 兑换圣物：**洋葱盾 (Onion Shield)** —— 免疫所有全属性负面状态与即死攻击。
`
  },
  {
    id: 'n-10',
    type: 'act',
    category: 'privilege',
    typeLabel: '特权',
    tagType: 'warning',
    title: '【单机特典】全主角二周目继承特权与全召唤兽契约结印详解',
    date: '10-13',
    author: '二周目评测办公室',
    readTime: '4 分钟',
    views: 16800,
    link: '/vble/news/n-10',
    isHot: false,
    summary: '通关单机一周目最终虚无核心后，将解锁二周目（New Game+）继承系统！金币、全套装备、职业熟练度与全召唤兽契约印记皆可完整继承。',
    content: `
### 🔁 二周目（New Game+）继承规则说明

《罪终幻想之太阳的毁灭》单机版拥有丰富的多周目重复游玩价值。击败最终 BOSS 并完成片尾制作人员名单后，系统会自动生成带有「★星之印」的通关存档：

#### 💎 允许完全继承的内容
- **角色职业等级与技能树**：所有练满的职业 AP 与已学会的主动/被动技能全额保留。
- **神兵装备与道具仓库**：除剧情任务关键钥匙外，所有的源氏神装、洋葱套、封印神兵与万灵药均可在开局直接装备。
- **神兽契约结印**：伊芙利特、希瓦、拉姆、利维亚桑、巴哈姆特等召唤兽契约无需重复挑战，序章即可随心召唤！

#### ⚡ 二周目新增专属内容
- 城镇开启「噩梦挑战柱」，允许随时将怪物等级调整为玩家当前等级 +10 的动态狂暴模式。
- 开放二周目真结局分支：在第 28 章选择解救始源双月，解锁隐世神殿终焉剧情。
`
  }
]

export interface GameModeInfo {
  name: string
  category: string
  tagType: 'success' | 'warning' | 'error' | 'info'
  statusText: string
  desc: string
}

export const homeGameModes: GameModeInfo[] = [
  {
    name: '经典主线剧情模式 (Story Mode)',
    category: '单机离线',
    tagType: 'success',
    statusText: '推荐首发',
    desc: '光暗双线史诗，体验始源神殿裂变与双月融合'
  },
  {
    name: '49层倒序深渊竞技场 (Abyss Trial)',
    category: '高难爬塔',
    tagType: 'warning',
    statusText: '硬核肉鸽',
    desc: '每5层首领关卡，收集黑金代币挑战混沌虚无化身'
  },
  {
    name: '二周目噩梦极意 (NG+ Nightmare)',
    category: '真·深渊',
    tagType: 'error',
    statusText: '超神挑战',
    desc: '全BOSS狂暴数值强化，迎战超越神欧米茄与真神龙'
  },
  {
    name: '本地三重防崩快照 (Persistence)',
    category: '数据架构',
    tagType: 'info',
    statusText: '安全存档',
    desc: 'JSON + 内存镜像 + 二进制双重持久化，免联网防坏档'
  }
]

export interface HeroShowcase {
  id: string
  name: string
  title: string
  party: string
  job: string
  quote: string
  weapon: string
  skill: string
  desc: string
  image: string
}

export const homeHeroShowcase: HeroShowcase[] = [
  {
    id: 'li_chuan',
    name: '黎川',
    title: '晨辉之剑 · 原初命运之子',
    party: '光之阵营',
    job: '魔法剑士 / 自由战士',
    quote: '“只要黎明尚未到来，手中的剑就绝不能放下！”',
    weapon: '单手圣剑 · 晨辉天翔',
    skill: '天翔闪光斩 (三连斩破甲物理极意)',
    desc: '生于晨辉王都的孤毅少年，接受边境守护导师卫珩严格淬炼。晶石撕裂后被推选为光之战士领袖，背负双月众生记忆与宿命。',
    image: './images/battle-preview.png'
  },
  {
    id: 'wei_heng',
    name: '卫珩',
    title: '坚壁圣骑 · 晨辉禁卫骑士长',
    party: '光之阵营',
    job: '圣骑士 / 龙骑士',
    quote: '“我所立足之处，即为同伴绝不陷落之要塞。”',
    weapon: '巨神之盾 · 泰空壁垒',
    skill: '圣盾庇佑 (全队分摊承伤与50%减伤光环)',
    desc: '沉着老练的晨辉禁卫队长，以身化盾守护年轻一代光之战士，是全队不可逾越的绝对防御中流砥柱。',
    image: './images/party-menu.png'
  },
  {
    id: 'nahart',
    name: '纳哈特',
    title: '深渊黑刃 · 暗月破誓死囚',
    party: '暗之阵营',
    job: '暗黑骑士 / 二刀流忍者',
    quote: '“锁链可以囚禁肉躯，但斩断虚伪命运的利刃永不钝折。”',
    weapon: '双持太刀 · 鬼彻与村雨',
    skill: '暗黑灭却斩 (牺牲血量换取无视防御必暴)',
    desc: '永曜帝国重刑死囚，身负奴役铭文被迫执行夺石指令。在晶石碎裂世界两极分化后，率领暗之队探索背叛真相。',
    image: './images/cave-explore.png'
  },
  {
    id: 'zhou_yin',
    name: '昼隐',
    title: '秘法神官 · 晨星祈愿司',
    party: '光之阵营',
    job: '白魔导士 / 时空魔导士',
    quote: '“光芒若能愈合伤痛，我愿将灵魂燃作不熄星灯。”',
    weapon: '治愈之杖 · 始源水晶核',
    skill: '奇迹圣咏 (全员起死回生与异常全净化)',
    desc: '秘法都最高神官，掌握远古失传的白魔法与时空加速禁术，在乱世中抚平大地创伤与同伴心灵。',
    image: './images/vfx-magitek.png'
  }
]

export const homeGuideShortcuts = [
  { title: '场景城镇与商铺', tag: '生态', desc: '全域王国都城、常驻NPC名录、商铺所售道具装备与栖息魔物', link: '/vble/scenes' },
  { title: '全域魔物图鉴', tag: '图鉴', desc: `${(GAME_DATABASE.monsters || []).length}种已收录野外魔物、神殿守关Boss与斗技场霸主弱点掉落全览`, link: '/vble/monsters' },
  { title: '萌新启航指南', tag: '入门', desc: '1~30级快速升级路线与主线开荒队伍编成推荐', link: '/vble/story' },
  { title: '全职业精通树', tag: '核心', desc: `${jobsList.length}个已收录职业被动继承规则与连续魔/二刀流搭配`, link: '/vble/jobs' },
  { title: '首领机制逃课', tag: '高难', desc: `${bossTacticsList.length}份已收录首领战术破阵法则，吉尔伽美什${vol03GilgameshBattles.length}战与欧米茄攻略`, link: '/vble/boss-tactics' },
  { title: '药剂师调合录', tag: '秘技', desc: '两两融合超强神药配方全览，9999贯穿圣水炸弹', link: '/vble/economy' },
  { title: '太古神兵解封', tag: '装备', desc: '封印之城库扎太古救世神器与极罕尾巴交换', link: '/vble/equipment' },
  { title: '全域载具全谱', tag: '探索', desc: '陆行鸟生态、跨海蒸汽船、深海潜水艇与月之巨鲸', link: '/vble/vehicles' }
]
