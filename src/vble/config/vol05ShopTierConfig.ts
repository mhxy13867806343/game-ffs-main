/**
 * VOL.05 §5.1 城镇商店价格带（EquipmentView 工坊、HomeView 门户、docsConfig / DocsView 共用）。
 * 阶数以 vol05ShopTiers.length 为准；勿把「五大城邦」或官方区间 T1~T5 误当成另一张城邦清单。
 * 部分阶位行会并列两处地点（如 T2 沃鲁斯城 / 海港），不能按城镇个数与行数混绑。
 * 魔法价格带列与 §5.1「魔法价格带 (Gil)」一致。
 */

export interface Vol05ShopTier {
  tier: string
  town: string
  weaponRange: string
  armorRange: string
  magicRange: string
  consumables: string
}

export const vol05ShopTiers: Vol05ShopTier[] = [
  { tier: 'T1', town: '宁静村 (新手村)', weaponRange: '50 ~ 300 Gil', armorRange: '30 ~ 250 Gil', magicRange: '100 ~ 300 Gil', consumables: '回复药 30G · 解毒草 20G' },
  { tier: 'T2', town: '沃鲁斯城 / 海港', weaponRange: '400 ~ 1,500 Gil', armorRange: '300 ~ 1,200 Gil', magicRange: '600 ~ 1,500 Gil', consumables: '以太 300G · 凤凰尾羽 500G' },
  { tier: 'T3', town: '卡尔纳克 (蒸汽城)', weaponRange: '1,800 ~ 5,000 Gil', armorRange: '1,500 ~ 4,500 Gil', magicRange: '2,000 ~ 5,000 Gil', consumables: '高级回复药 360G · 3阶魔法' },
  { tier: 'T4', town: '穆亚森林 / 帝国都市', weaponRange: '6,000 ~ 15,000 Gil', armorRange: '5,000 ~ 12,000 Gil', magicRange: '6,000 ~ 12,000 Gil', consumables: '万灵药 ✘ (不售卖，仅掉落/赌场 500代币)' },
  { tier: 'T5', town: '幻影之村禁忌黑市', weaponRange: '20,000 ~ 60,000 Gil', armorRange: '18,000 ~ 50,000 Gil', magicRange: '20,000 ~ 60,000 Gil', consumables: '高级以太 1,500G · 5~6阶至高黑白魔法' }
]
