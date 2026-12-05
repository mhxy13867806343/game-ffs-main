/**
 * VOL.20 全域核心居民双选回复台账。
 * 居民件数以 resident29Ledger.length 为准。
 * 「10 批次」为官方卷题表述，予以保留，不改绑到批次标签去重结果。
 */

export interface ResidentLedgerEntry {
  batch: string
  name: string
  npcId: string
  location: string
  host: string
  opt1: string
  opt2: string
}

export const resident29Ledger: ResidentLedgerEntry[] = [
  { batch: '第1批', name: '守卫雷恩', npcId: 'npc_v_guard_gate', location: 'chen_hui_gate / Guard', host: 'village_scene.tscn', opt1: '我会先看看同伴的状态。', opt2: '你守门时也多保重。' },
  { batch: '第1批', name: '守卫老齐', npcId: 'npc_v_guard_wall', location: 'chen_hui_gate / OldGuard', host: 'village_scene.tscn', opt1: '您最盼望什么？', opt2: '我会记得平安回来。' },
  { batch: '第1批', name: '老农李伯', npcId: 'npc_v_farmer', location: 'chen_hui_gate / Farmer', host: 'village_scene.tscn', opt1: '土这么硬，您还要忙吗？', opt2: '您也歇一会儿吧。' },
  { batch: '第2批', name: '牧羊人', npcId: 'npc_r_shepherd', location: 'chen_hui_road / Shepherd', host: 'story_map.tscn', opt1: '我会放轻脚步。', opt2: '我也慢慢说。' },
  { batch: '第2批', name: '酒保查理', npcId: 'npc_c_tavern_b', location: 'house:CapeTavern / Charlie', host: 'CapeTavern.tscn', opt1: '店里收拾得真整齐。', opt2: '你也坐一会儿吧。' },
  { batch: '第2批', name: '灯塔老人', npcId: 'npc_c_lighthouse', location: 'house:CapeLighthouseTop / LighthouseKeeper', host: 'CapeLighthouseTop.tscn', opt1: '天天照看灯，很费心吧。', opt2: '我会记得这盏灯。' },
  { batch: '第3批', name: '村民阿梅', npcId: 'npc_v_mother', location: 'chen_hui_gate / VillageMother', host: 'village_scene.tscn', opt1: '愿他们都平安。', opt2: '你也要照顾好自己。' },
  { batch: '第3批', name: '孩童小皮', npcId: 'npc_v_boy', location: 'chen_hui_gate / VillageBoy', host: 'village_scene.tscn', opt1: '你真爱四处张望。', opt2: '鞋底都磨破了？' },
  { batch: '第3批', name: '报信修道士', npcId: 'npc_r_monk', location: 'chen_hui_road / TempleMessenger', host: 'story_map.tscn', opt1: '你先缓口气。', opt2: '你已经把话说清楚了。' },
  { batch: '第4批', name: '码头吊机领班', npcId: 'npc_c_dockworker', location: 'cape_town / DockForeman', host: 'story_map.tscn', opt1: '喊号子也讲节奏？', opt2: '你也别急坏了。' },
  { batch: '第4批', name: '醉倒的老水手', npcId: 'npc_c_bard_fan', location: 'house:CapeTavern / OldSeaman', host: 'CapeTavern.tscn', opt1: '只记得半句，也还想唱？', opt2: '你先歇口气。' },
  { batch: '第5批', name: '远征伤兵', npcId: 'npc_v_injured', location: 'house:House1Sickroom / InjuredSoldier', host: 'House1Sickroom.tscn', opt1: '你躺着就好，别勉强。', opt2: '你还是挂念着外头。' },
  { batch: '第5批', name: '皇家图书编纂官', npcId: 'npc_p_archivist', location: 'house:PalaceSideHall / RoyalArchivist', host: 'PalaceSideHall.tscn', opt1: '看不清的地方就留白？', opt2: '你对字句真仔细。' },
  { batch: '第5批', name: '流亡难民·阿肯', npcId: 'npc_w_refugee', location: 'maze_wood / Aken', host: 'story_map.tscn', opt1: '家人的手让你安心？', opt2: '愿这片树荫能安宁些。' },
  { batch: '第6批', name: '宫廷大臣谢礼', npcId: 'npc_p_minister', location: 'chen_hui_palace / Minister', host: 'story_map.tscn', opt1: '你很在意城外的人。', opt2: '这份担子不好放下。' },
  { batch: '第6批', name: '神官莫远', npcId: 'npc_p_priest', location: 'chen_hui_palace / RoyalPriest', host: 'story_map.tscn', opt1: '你也会害怕吗？', opt2: '你也该让自己缓一缓。' },
  { batch: '第6批', name: '近卫骑士长', npcId: 'npc_p_knight_c', location: 'chen_hui_palace / KnightCaptain', host: 'story_map.tscn', opt1: '你很看重同伴。', opt2: '你自己也这样操练？' },
  { batch: '第7批', name: '甲板信号兵', npcId: 'npc_airship_decksignalman', location: 'empire_airship / DeckSignalman', host: 'story_map.tscn', opt1: '举旗时也会紧张？', opt2: '辛苦了，还要守着这里。' },
  { batch: '第7批', name: '迷茫的帝国公民', npcId: 'npc_em_citizen', location: 'empire_capital / LostCitizen', host: 'story_map.tscn', opt1: '你不用急着开口。', opt2: '心里还是很乱？' },
  { batch: '第7批', name: '造船船坞大师', npcId: 'ff1_pravoka_shipwright', location: 'ff1_pravoka / PravokaShipwright', host: 'story_map.tscn', opt1: '板缝值得再看一遍？', opt2: '你对手上的活很认真。' },
  { batch: '第8批', name: '守石侍童甲', npcId: 'npc_t_acolyte_1', location: 'origin_temple / WestAcolyte', host: 'origin_temple (Cave)', opt1: '我听着，慢慢说。', opt2: '你很惦记外面的田野。' },
  { batch: '第8批', name: '守石侍童乙', npcId: 'npc_t_acolyte_2', location: 'origin_temple / EastAcolyte', host: 'origin_temple (Cave)', opt1: '我在听你说。', opt2: '不用勉强自己装镇定。' },
  { batch: '第9批', name: '疏散书记', npcId: 'LOCAL', location: 'empire_capital / EvacuationClerk', host: 'story_map.tscn', opt1: '问名字时，你很耐心。', opt2: '你把人放在财产前头。' },
  { batch: '第9批', name: '停钟看守', npcId: 'LOCAL', location: 'empire_capital / Clockkeeper', host: 'story_map.tscn', opt1: '钟停着，你还这么仔细。', opt2: '你很惦记这口钟。' },
  { batch: '第9批', name: '泥板抄录员', npcId: 'LOCAL', location: 'house:PalaceSideHall / PalaceCopyist', host: 'PalaceSideHall.tscn', opt1: '肩膀僵了就歇一歇。', opt2: '字写到末尾也不能含糊。' },
  { batch: '第10批', name: '卸甲卫兵', npcId: 'LOCAL', location: 'empire_capital / DisarmedGuard', host: 'story_map.tscn', opt1: '手还不习惯空着？', opt2: '不用急着逼自己适应。' },
  { batch: '第10批', name: '分粮人', npcId: 'LOCAL', location: 'empire_capital / BreadDistributor', host: 'story_map.tscn', opt1: '你总先顾着别人。', opt2: '你自己也别忘了歇口气。' },
  { batch: '第10批', name: '宫门传令员', npcId: 'LOCAL', location: 'empire_capital / PalaceMessenger', host: 'story_map.tscn', opt1: '你不用一口气说完。', opt2: '把话记牢，很费心吧。' },
  { batch: '第4批补', name: '海角老船匠', npcId: 'npc_c_shipwright', location: 'cape_town / OldShipwright', host: 'story_map.tscn', opt1: '木料闻着还有海风味。', opt2: '这艘船一定很结实。' }
]
