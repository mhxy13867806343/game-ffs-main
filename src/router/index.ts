import { createRouter, createWebHashHistory, type RouteRecordRaw } from 'vue-router'
import HomeView from '@/views/HomeView.vue'
import VbleLayout from '@/vble/VbleLayout.vue'
import FeatherLayout from '@/feather/FeatherLayout.vue'
import { extractStudioAnchorFromHash, scrollToStudioAnchor, stripStudioAnchorFromPath } from '../vble/utils/studioAnchor'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'home',
    component: HomeView,
    meta: { title: '罪终幻想之太阳的毁灭 - 游戏首页' }
  },
  {
    path: '/vble',
    component: VbleLayout,
    children: [
      {
        path: '',
        name: 'VbleHome',
        component: () => import('@/vble/views/HomeView.vue'),
        meta: { title: '罪终幻想之太阳的毁灭 - 官方门户' }
      },
      {
        path: 'manual',
        name: 'VbleAdventureManual',
        component: () => import('@/vble/views/AdventureManualView.vue'),
        meta: { title: '冒险手册 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'docs',
        name: 'VbleDocs',
        component: () => import('@/vble/views/DocsView.vue'),
        meta: { title: '白皮书 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'docs/:code',
        name: 'VbleWhitepaperDetail',
        component: () => import('@/vble/views/WhitepaperDetailView.vue'),
        meta: { title: '白皮书独立阅览室 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'story',
        name: 'VbleStory',
        component: () => import('@/vble/views/StoryView.vue'),
        meta: { title: '编年史 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'story/:id',
        name: 'VbleStoryDetail',
        component: () => import('@/vble/views/StoryDetailView.vue'),
        meta: { title: '纪元剧情档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'characters',
        name: 'VbleCharacters',
        component: () => import('@/vble/views/CharactersView.vue'),
        meta: { title: '英雄 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'characters/:id',
        name: 'VbleCharacterDetail',
        component: () => import('@/vble/views/CharacterDetailView.vue'),
        meta: { title: '英雄独立档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'monsters',
        name: 'VbleMonsters',
        component: () => import('@/vble/views/MonstersView.vue'),
        meta: { title: '魔物图鉴 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'attributes',
        name: 'VbleAttributes',
        component: () => import('@/vble/views/AttributesView.vue'),
        meta: { title: '属性器 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'modifier',
        name: 'VbleModifier',
        component: () => import('@/vble/views/ModifierView.vue'),
        meta: { title: '属性修改器 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'local-tools',
        name: 'VbleLocalTools',
        component: () => import('@/vble/views/LocalToolsBuildView.vue'),
        meta: { title: '本地修改器源码与编译指南 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'local-tools/:slug',
        name: 'VbleLocalToolDetail',
        component: () => import('@/vble/views/LocalToolsDetailView.vue'),
        meta: { title: '本地修改器详情与编译指南 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'jobs',
        name: 'VbleJobs',
        component: () => import('@/vble/views/JobsView.vue'),
        meta: { title: '职业 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'jobs/:id',
        name: 'VbleJobDetail',
        component: () => import('@/vble/views/JobDetailView.vue'),
        meta: { title: '职业档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'dungeons',
        name: 'VbleDungeons',
        component: () => import('@/vble/views/DungeonsView.vue'),
        meta: { title: '秘境地城 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'dungeons/:id',
        name: 'VbleDungeonDetail',
        component: () => import('@/vble/views/DungeonDetailView.vue'),
        meta: { title: '秘境档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'scenes',
        name: 'VbleScenes',
        component: () => import('@/vble/views/ScenesView.vue'),
        meta: { title: '场景城镇 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'scenes/:id',
        name: 'VbleSceneDetail',
        component: () => import('@/vble/views/SceneDetailView.vue'),
        meta: { title: '场景档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'godot-notices/:id',
        name: 'VbleGodotNoticeDetail',
        component: () => import('@/vble/views/GodotNoticeDetailView.vue'),
        meta: { title: 'Godot开发通知详单 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'vehicles',
        name: 'VbleVehicles',
        component: () => import('@/vble/views/VehiclesView.vue'),
        meta: { title: '载具 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'vehicles/:id',
        name: 'VbleVehicleDetail',
        component: () => import('@/vble/views/VehicleDetailView.vue'),
        meta: { title: '载具档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'sidequests',
        name: 'VbleSidequests',
        component: () => import('@/vble/views/SidequestsView.vue'),
        meta: { title: '支线 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'sidequests/:id',
        name: 'VbleSidequestDetail',
        component: () => import('@/vble/views/SidequestDetailView.vue'),
        meta: { title: '支线详单 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'battle-tactics',
        name: 'VbleBattleTactics',
        component: () => import('@/vble/views/BattleTacticsView.vue'),
        meta: { title: '战斗法则 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'boss-tactics',
        name: 'VbleBossTactics',
        component: () => import('@/vble/views/BossTacticsView.vue'),
        meta: { title: '首领攻坚 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'boss-tactics/:id',
        name: 'VbleBossTacticsDetail',
        component: () => import('@/vble/views/BossDetailView.vue'),
        meta: { title: '首领战术详单 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'bosses',
        redirect: '/vble/boss-tactics'
      },
      {
        path: 'bosses/:id',
        name: 'VbleBossDetail',
        component: () => import('@/vble/views/BossDetailView.vue'),
        meta: { title: '首领档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'armory-simulator',
        redirect: '/vble/armory'
      },
      {
        path: 'celestial',
        name: 'VbleCelestial',
        component: () => import('@/vble/views/CelestialView.vue'),
        meta: { title: '虚空天体 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'economy',
        name: 'VbleEconomy',
        component: () => import('@/vble/views/EconomyView.vue'),
        meta: { title: '经济调合 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'teachings',
        name: 'VbleTeachings',
        component: () => import('@/vble/views/TeachingsView.vue'),
        meta: { title: '秘传绝技 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'teachings/:id',
        name: 'VbleTeachingDetail',
        component: () => import('@/vble/views/TeachingDetailView.vue'),
        meta: { title: '秘传档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'summons',
        name: 'VbleSummons',
        component: () => import('@/vble/views/SummonsView.vue'),
        meta: { title: '召唤兽 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'summons/:id',
        name: 'VbleSummonDetail',
        component: () => import('@/vble/views/SummonDetailView.vue'),
        meta: { title: '巨灵档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'equipment',
        name: 'VbleEquipment',
        component: () => import('@/vble/views/EquipmentView.vue'),
        meta: { title: '神兵矩阵 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'equipment/:id',
        name: 'VbleEquipmentDetail',
        component: () => import('@/vble/views/EquipmentDetailView.vue'),
        meta: { title: '神装全息档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'armory',
        name: 'VbleArmory',
        component: () => import('@/vble/views/ArmorySimulatorView.vue'),
        meta: { title: '配装模拟 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'items',
        name: 'VbleItems',
        component: () => import('@/vble/views/ItemsView.vue'),
        meta: { title: '道具防具 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'items/:id',
        name: 'VbleItemDetail',
        component: () => import('@/vble/views/ItemDetailView.vue'),
        meta: { title: '道具独立档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'armors/:id',
        name: 'VbleArmorDetail',
        component: () => import('@/vble/views/ArmorDetailView.vue'),
        meta: { title: '防具独立档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'magic/:id',
        name: 'VbleMagicDetail',
        component: () => import('@/vble/views/MagicDetailView.vue'),
        meta: { title: '魔法独立档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'systems',
        name: 'VbleSystems',
        component: () => import('@/vble/views/SystemsView.vue'),
        meta: { title: '深渊系统 - 罪终幻想之太阳的毁灭' }
      },

      {
        path: 'gallery',
        name: 'VbleGallery',
        component: () => import('@/vble/views/GalleryView.vue'),
        meta: { title: '实机画廊 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'search',
        name: 'VbleSearch',
        component: () => import('@/vble/views/SearchView.vue'),
        meta: { title: '全景搜索 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'updates',
        name: 'VbleUpdates',
        component: () => import('@/vble/views/UpdatesView.vue'),
        meta: { title: '更新日志 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'roadmap',
        name: 'VbleRoadmap',
        component: () => import('@/vble/views/RoadmapView.vue'),
        meta: { title: '功能规划 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'news',
        name: 'VbleNews',
        component: () => import('@/vble/views/NewsView.vue'),
        meta: { title: '资讯中心 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'news/:id',
        name: 'VbleNewsDetail',
        component: () => import('@/vble/views/NewsView.vue'),
        meta: { title: '单机档案 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'download',
        name: 'VbleDownload',
        component: () => import('@/vble/views/DownloadView.vue'),
        meta: { title: '游戏下载 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'v1-progress',
        name: 'VbleV1Progress',
        component: () => import('@/vble/views/V1ProgressView.vue'),
        meta: { title: '一代开发进度纪要 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'v2',
        name: 'VbleV2Preview',
        component: () => import('@/vble/views/V2PreviewView.vue'),
        meta: { title: '二代《星海方舟》 - 预告' }
      },
      {
        path: 'source-docs',
        name: 'VbleSourceDocs',
        component: () => import('@/vble/views/SourceDocsView.vue'),
        meta: { title: '源文档库 · Codex 与 Antigravity 开发文档 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'configs',
        name: 'VbleConfigs',
        component: () => import('@/vble/views/ConfigsView.vue'),
        meta: { title: '游戏配置文件 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'api-hub',
        name: 'VbleApiHub',
        component: () => import('@/vble/views/ApiHubView.vue'),
        meta: { title: '天气 · 音乐 · 实用接口中心 - 罪终幻想之太阳的毁灭' }
      },
      {
        path: 'feedback',
        name: 'VbleFeedback',
        component: () => import('@/vble/views/FeedbackView.vue'),
        meta: { title: '问题反馈 - 罪终幻想之太阳的毁灭' }
      }
    ]
  },
  {
    path: '/feather',
    component: FeatherLayout,
    children: [
      {
        path: '',
        name: 'FeatherHome',
        component: () => import('@/feather/views/HomeView.vue'),
        meta: { title: '《裂空之羽》官方站点 · 2D 横版卷轴飞行射击' }
      },
      {
        path: 'play',
        name: 'FeatherPlay',
        component: () => import('@/feather/views/GamePlayView.vue'),
        meta: { title: '在线试玩作战 · 《裂空之羽》' }
      },
      {
        path: 'stages',
        name: 'FeatherStages',
        component: () => import('@/feather/views/StagesView.vue'),
        meta: { title: '全 8 章 48 关战役图谱 · 《裂空之羽》' }
      },
      {
        path: 'characters',
        name: 'FeatherCharacters',
        component: () => import('@/feather/views/CharactersView.vue'),
        meta: { title: '机体职业与工坊装备 · 《裂空之羽》' }
      },
      {
        path: 'doc',
        name: 'FeatherDoc',
        component: () => import('@/feather/views/DocView.vue'),
        meta: { title: '策划设计文档 v1.3 · 《裂空之羽》' }
      }
    ]
  },
  // 裂空之羽别名快捷路由
  { path: '/play', redirect: '/feather/play' },
  { path: '/stages', redirect: '/feather/stages' },
  // 兼容老路径直接重定向到 /vble/*
  { path: '/docs', redirect: '/vble/docs' },
  { path: '/docs/:code', redirect: to => `/vble/docs/${to.params.code}` },
  { path: '/story', redirect: '/vble/story' },
  { path: '/characters', redirect: '/vble/characters' },
  { path: '/monsters', redirect: '/vble/monsters' },
  { path: '/attributes', redirect: '/vble/attributes' },
  { path: '/modifier', redirect: '/vble/modifier' },
  { path: '/jobs', redirect: '/vble/jobs' },
  { path: '/dungeons', redirect: '/vble/dungeons' },
  { path: '/scenes', redirect: '/vble/scenes' },
  { path: '/vehicles', redirect: '/vble/vehicles' },
  { path: '/sidequests', redirect: '/vble/sidequests' },
  { path: '/battle-tactics', redirect: '/vble/battle-tactics' },
  { path: '/boss-tactics', redirect: '/vble/boss-tactics' },
  { path: '/celestial', redirect: '/vble/celestial' },
  { path: '/economy', redirect: '/vble/economy' },
  { path: '/teachings', redirect: '/vble/teachings' },
  { path: '/summons', redirect: '/vble/summons' },
  { path: '/equipment', redirect: '/vble/equipment' },
  { path: '/armory', redirect: '/vble/armory' },
  { path: '/armory-simulator', redirect: '/vble/armory' },
  { path: '/items', redirect: '/vble/items' },
  { path: '/items/:id', redirect: to => `/vble/items/${to.params.id}` },
  { path: '/magic/:id', redirect: to => `/vble/magic/${to.params.id}` },

  { path: '/armors/:id', redirect: to => `/vble/armors/${to.params.id}` },

  { path: '/systems', redirect: '/vble/systems' },

  { path: '/gallery', redirect: '/vble/gallery' },
  { path: '/search', redirect: '/vble/search' },
  { path: '/updates', redirect: '/vble/updates' },
  { path: '/roadmap', redirect: '/vble/roadmap' },
  { path: '/news', redirect: '/vble/news' },
  { path: '/news/:id', redirect: to => `/vble/news/${to.params.id}` },
  { path: '/godot-notices/:id', redirect: to => `/vble/godot-notices/${to.params.id}` },
  { path: '/manual', redirect: '/vble/manual' },
  { path: '/download', redirect: '/vble/download' },
  { path: '/configs', redirect: '/vble/configs' },
  { path: '/api-hub', redirect: '/vble/api-hub' },
  { path: '/music-hub', redirect: '/vble/api-hub' },
  { path: '/music', redirect: '/vble/api-hub' },
  { path: '/v1-progress', redirect: '/vble/v1-progress' },
  { path: '/v2', redirect: '/vble/v2' },
  { path: '/characters/:id', redirect: to => `/vble/characters/${to.params.id}` },
  { path: '/jobs/:id', redirect: to => `/vble/jobs/${to.params.id}` },
  { path: '/dungeons/:id', redirect: to => `/vble/dungeons/${to.params.id}` },
  { path: '/scenes/:id', redirect: to => `/vble/scenes/${to.params.id}` },
  { path: '/vehicles/:id', redirect: to => `/vble/vehicles/${to.params.id}` },
  { path: '/sidequests/:id', redirect: to => `/vble/sidequests/${to.params.id}` },
  { path: '/teachings/:id', redirect: to => `/vble/teachings/${to.params.id}` },
  { path: '/summons/:id', redirect: to => `/vble/summons/${to.params.id}` },
  { path: '/equipment/:id', redirect: to => `/vble/equipment/${to.params.id}` },
  { path: '/story/:id', redirect: to => `/vble/story/${to.params.id}` },
  { path: '/boss-tactics/:id', redirect: to => `/vble/boss-tactics/${to.params.id}` },
  { path: '/:pathMatch(.*)*', redirect: '/' }
]

const router = createRouter({
  // Hash 模式（URL 带 #），适配 GitHub Pages 静态部署
  history: createWebHashHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    // Chapter links within the manual control their own scrolling.
    if (to.name === 'VbleAdventureManual' && from.name === 'VbleAdventureManual' && !savedPosition) {
      return false
    }
    // Doc / updates links use "#/vble/…#studio-id". Prefer that studio over top-of-page.
    const studio = extractStudioAnchorFromHash() || (to.hash ? to.hash.slice(1) : null)
    if (studio) {
      return false
    }
    if (savedPosition) {
      return savedPosition
    }
    return { top: 0, behavior: 'smooth' }
  }
})

// Dual-hash deep links can leak "#studio-id" into the matched path on some
// browsers; normalize before the route table rejects the navigation.
router.beforeEach((to) => {
  if (!to.path.includes('#')) return true
  const { path, anchor } = stripStudioAnchorFromPath(to.path)
  if (!anchor || path === to.path) return true
  return {
    path,
    query: to.query,
    hash: '#' + anchor,
    replace: true
  }
})

router.afterEach((to) => {
  if (to.meta.title) {
    document.title = to.meta.title as string
  }
  const studio = extractStudioAnchorFromHash() || (to.hash ? to.hash.replace(/^#/, '') : null)
  if (studio) {
    // Defer until the destination view mounts its studio section.
    window.setTimeout(() => scrollToStudioAnchor(studio), 0)
  }
})

export default router
