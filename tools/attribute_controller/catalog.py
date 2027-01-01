"""Build-time extraction only. Never open a player database or a user save."""
import csv
import json
import re
import sqlite3
import sys
from itertools import chain
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1] / "json"


def read(path):
    return json.loads((ROOT / (path + ".json")).read_text(encoding="utf-8"))


def enemies(value):
    if isinstance(value, dict):
        if isinstance(value.get("base"), dict) and value["base"].get("id") and (
                "hp" in value or "hp" in value.get("status", {})):
            yield value
        for nested in value.values():
            yield from enemies(nested)
    elif isinstance(value, list):
        for row in value:
            yield from enemies(row)


def script_identity(src, key):
    """读取场景组装身份用的常量。来源改名时停止提取，避免静默沿用旧 ID。"""
    script = (ROOT.parent / "gdscripts" / (src + ".gd")).read_text(encoding="utf-8")
    match = re.search(r'^const\s+' + re.escape(key) + r'\s*:=\s*"(\w+)"', script, re.M)
    if not match:
        raise ValueError(f"未找到身份常量 {src} / {key}")
    return match[1]


def opening_equipment():
    """按选角身份展开套装。编号来自每套的首件和实际槽位顺序，与名册排序无关。"""
    src = "static/systems/opening_gear"
    if not (ROOT / (src + ".json")).exists():
        return
    data = read(src)
    roster = read("static/systems/character_appearance_selection_system")["APPEARANCE_CATALOG"]
    # 预备套装没有选角身份，只做目录预览。移入 sets 后同一编号自动采用穿戴规则。
    for group in ("sets", "pending_sets"):
        pending = group == "pending_sets"
        for choice, kit in data.get(group, {}).items():
            owner = "待绑定" if pending else roster[choice]["name"] + "专属"
            profile = data["profiles"][kit["profile"]]
            if len(profile) != len(kit["pieces"]) or len(profile) != len(data["slots"]):
                raise ValueError(f"开局套装与槽位不符 {choice}")
            for index, slot in enumerate(data["slots"]):
                row = dict(id=kit["first"] + index, name=kit["pieces"][index], equip_type=slot,
                           status=profile[index], desc=f'{owner} · {kit["name"]}套装（{kit["profile"]}）')
                if not pending:
                    row["appearance_owner"] = choice
                yield (src + "#pending_sets" if pending else src), row


def temple_rewards():
    """试炼奖励沿用背包身份，同名设计键只用来核对出处。"""
    table = read("static/data/sealed_temple_ex_dungeon_data")
    for _, trial in table["CLOISTER_CONFIGS"]["$pairs"]:
        for key in trial["rewards"]:
            entry = table["REWARD_CATALOG"][key]
            kind = "item" if entry.get("kind") == "item" else "gear"
            yield (kind, entry["id"]), (trial["name"], entry.get("source_id", key))


def habitat_enemies():
    """按驻点实际索引读取可战斗记录，跳过向导和无战斗层级的景观。"""
    curve = read("static/scene/world/habitat_encounter")["growth"]
    ranks = [n["$float"] if isinstance(n, dict) else n for n in curve["hp_rank"]]
    for area, route in read("maps/habitats/routes").items():
        src = "maps/habitats/" + area
        for page, camp in enumerate(read(src)["pages"], 1):
            for unit in [*camp["enemies"], camp.get("special", {})]:
                rank = unit.get("tier", -1)
                if rank < 0:
                    continue
                # 与 HabitatEncounter.build 的基础曲线一致，显示难度调整前的数值。
                level = unit["level"]
                hp = curve["hp_base"] + level * curve["hp_linear"] + level * level * curve["hp_quadratic"]
                armor = level // curve["armor_divisor"] if unit["model"] == "iron_crab" else 0
                swift = curve["swift"] if unit["model"] == "killer_bee" else 0
                attack = curve["attack"] + level * curve["attack_step"]
                status = dict(level=level, max_hp=int(hp * ranks[rank] + 0.5), max_mp=level * curve["mp"],
                              attack=attack + rank, magic_attack=attack, defense=curve["defense"] + level + armor,
                              magic_defense=curve["defense"] + level, spirit=curve["spirit"] + level,
                              speed=curve["speed"] + level // curve["speed_divisor"] + swift)
                reward = dict(exp=curve["exp"] + level * (curve["exp_step"] + rank),
                              gold=curve["gold"] + level * curve["gold_step"],
                              ap=curve["boss_ap"] if rank >= 3 else curve["ap"])
                uid = "habitat_" + unit["id"].replace("/", "_")
                yield src, "栖息地 · " + route["title"], dict(id=uid, name=unit["name"], status=status,
                    reward=reward, desc=f'{route["title"]} · 驻点 {page} · 难度调整前')


def field_enemies(schema):
    """地图另有独立身份的敌人。只列已知原值，不拿借用立绘的怪物面板补缺。"""
    world = "static/scene/world/"
    profiles = read("static/data/world_map_encounter_gazetteer_data")["MONSTER_PROFILES"]
    for table, area in (("steam_encounters", "火力船"), ("trench_encounters", "大海沟")):
        src = world + table
        data = read(src)
        for uid, spec in data["SPECIES"].items():
            status = dict(data.get("shared_status", {}), level=spec[2], max_hp=spec[3],
                          attack=spec[4], magic_attack=spec[4])
            if table == "steam_encounters":
                status.update(defense=spec[5], magic_defense=spec[5])
            yield src, area, dict(id=uid, name=spec[1], status=status,
                desc="潮泥分裂时出场。" if uid == "trench_bud" else area)
    for src, area, names in ((world + "trench_wardens", "大海沟", "NAMES"), (world + "outwork_triad", "帝国外垒", "TITLES"),
                             ("static/systems/sand_moon_hunt", "沙月狩猎", "NAMES")):
        data = read(src)
        for uid, name in zip(data["IDS"], data[names]):
            yield src, area, dict(id=uid, name=name, status=data.get("build_status", {}),
                                  desc="基础面板随遭遇或任务进度变化。")
    src = world + "factory_mine_encounters"
    for uid, guard in read(src)["guards"].items():
        yield src, "工厂矿井", dict(id=uid, name=profiles[uid]["name"], status=guard["status"])
    for table, key, title in (("leaf_sage_encounter", "GUARD", "name"), ("crystal_trench_encounter", "GUARD", "name"),
                              ("torna_basin", "ID", "NAME"), ("kiln_heart", "ID", "NAMES")):
        src = world + table
        data = read(src)
        name = data[title]
        yield src, "地图守卫", dict(id=script_identity("scene/world/" + table, key),
            name=name[0] if isinstance(name, list) else name, status=data.get("build_status", {}))
    # 两个场景直接在 build 函数内赋值，核对接收端使用的对应 ID。
    for table, uid in schema["scene_enemy_ids"].items():
        src = world + table
        script = (ROOT.parent / "gdscripts/scene/world" / (table + ".gd")).read_text(encoding="utf-8")
        if not re.search(r'enemy\.id\s*=\s*"' + re.escape(uid) + '"', script):
            raise ValueError(f"守卫编号变化 {src} / {uid}")
        data = read(src)
        name = profiles[uid]["name"] if uid in profiles else data["TITLES"][0]
        yield src, "地图守卫", dict(id=uid, name=name, status=data.get("build_status", {}))
    deck = "scene/world/steam_deck_guard"
    script = (ROOT.parent / "gdscripts" / (deck + ".gd")).read_text(encoding="utf-8")
    for key, name in re.findall(r'_unit\("[^"]+",\s*(\w+),\s*"([^"]+)"', script):
        yield "static/" + deck, "火力船", dict(id=script_identity(deck, key), name=name)
    brood = "scene/world/habitat_brood"
    script = (ROOT.parent / "gdscripts" / (brood + ".gd")).read_text(encoding="utf-8")
    yield "static/" + brood, "栖息地 · 援军", dict(id=script_identity(brood, "LARVA"),
        name=re.search(r'larva\.name\s*=\s*"([^"]+)"', script)[1], reward_excluded=True)

    # 葬甲虫与莲华圣甲共用 base.id，只有两者需要把实际出场来源一并写入选择键。
    stairs = read(world + "necropolis_undead")
    hall = read(world + "necropolis_encounter")
    guards = read(world + "necropolis_seasons")["GUARDIANS"]
    undead = {"necropolis_" + k: v for k, v in stairs["NAMES"].items()}
    collisions = undead.keys() & set(hall["IDS"])
    for table, entries in (("necropolis_undead", undead.items()), ("necropolis_encounter", zip(hall["IDS"], guards))):
        source = script_identity("scene/world/" + table, "SOURCE")
        for uid, name in entries:
            key = source + "/" + uid if uid in collisions else uid
            yield world + table, "亡灵之城", dict(id=key, name=name, desc="出场数值随楼层或挑战顺序变化。")
    boss = script_identity("scene/world/necropolis_judgement", "BOSS")
    entry = read("static/systems/cross_world_bosses_encyclopedia_system")["CATALOG_DATABASE"][boss]
    yield world + "necropolis_judgement", "亡灵之城", dict(id=boss, name=entry["name"])

    src = "static/data/coliseum_league_roster"
    league = read(src)
    for tier, rounds in league["STAGES"].items():
        for index, lineup in enumerate(rounds):
            for slot, key in enumerate(lineup):
                unit = league["UNITS"][key]
                uid = f"bronze_champion_{index}" if tier == "bronze" else f"league_{tier}_{index}_{slot}"
                hp = int(unit[2] * 1.5 + 0.5) if tier == "champion" and key != "eclipse" else unit[2]
                yield src, "斗技场 · " + league["NAMES"][tier], dict(id=uid, name=unit[1], max_hp=hp,
                    desc=f"第 {index + 1} 轮 · 第 {slot + 1} 位。赛制奖励独立结算。")
    src = "static/systems/coliseum_gold_flan"
    matrix = read("static/data/ancient_coliseum_ladder_data")["WAGER_MATRIX"]
    for offer, row in read(src)["OFFERS"].items():
        yield src, "斗技场 · 置换赛", dict(id=matrix[offer]["opponent_id"], name=row["enemy"],
            max_hp=row["hp"], desc="只改变对手出场数值，置换奖品沿用赛制。")


def special_enemies():
    """按各遭遇实际传给 MonsterData 的身份构建条目，不把母版 ID 当作试炼 ID。"""
    src = "static/scene/world/genji_echo"
    echo = read(src)
    stage = dict(read("static/data/gilgamesh_encounters_and_genji_data")["ENCOUNTERS_CONFIG"]["$pairs"])[4]
    yield src, echo["site"]["name"], dict(id=echo["id"], name=stage["boss_name"],
        status=dict(echo["enemy"]["status"], level=stage["level"], max_hp=stage["max_hp"]),
        reward=echo["enemy"]["reward"], desc="第四战残影。四臂变身与源氏之盔的偷取仍按剧情规则处理。")

    src = "static/scene/world/fengdu_battle"
    case = read(src)
    prefix = script_identity("scene/world/fengdu_battle", "SOURCE")
    starters = {key for fight in case["fights"].values() for key in fight["units"]}
    helpers = {key for action in case["actions"].values() for key in action.get("allies", [])}
    if starters | helpers != set(case["units"]):
        raise ValueError("请核对酆都首发阵容、援军与单位表")
    for key, unit in case["units"].items():
        # 同一物种的不同位置共用 base.id，不能用贴图来源或含站位的 instance_id。
        aid_only = key not in starters
        section = "援军" if aid_only else "首领" if unit["boss"] else "普通怪物"
        yield src, "酆都 · " + section, dict(unit, id=f"{prefix}_{key}", reward_excluded=aid_only,
            desc="仅作为召唤援军出现，出场属性可调，不另计奖励。" if aid_only else "酆都冥案")

    src = "static/scene/world/surgate_voice_duel"
    for boss in read(src)["bosses"]:
        yield src, "白契案", dict(boss, desc=boss["chapter"])

    src = "static/scene/world/chrono_city"
    city = read(src)
    for room in city["rooms"].values():
        for guard in room.get("guards", []):
            # 显示尚未打赢本区守卫时的模板值。实际遭遇由游戏按本区战果加成。
            status = dict(room["status"], level=room["level"], max_hp=room["hp"], max_mp=city["mp"])
            yield src, room["title"], dict(id=guard["id"], name=guard["sign"] + "·" + guard["name"],
                desc="基础数值按本区零胜展示，实战按已平息人数成长。", status=status, reward=room["reward"])

    # 外置表用 $pairs 保留枚举的整数键，按与游戏相同的字段辨认四种回廊。
    rooms = dict(read("static/data/sealed_temple_ex_dungeon_data")["CLOISTER_CONFIGS"]["$pairs"])
    templates = {r["id"]: r["status"] for r in read("coliseum/bosses")["bosses"]}

    def trial(uid, name, template, hp):
        return dict(id=uid, name=name, status=dict(templates[template], max_hp=hp), reward_excluded=True)

    for room in rooms.values():
        if "boss_ladder" in room:
            src = "maps/ex_souls"
            seals = read(src)["seals"]
            if len(seals) != len(room["boss_ladder"]):
                raise ValueError("魂之牢狱的封印身份与连战轮数不一致")
            for seal, row in zip(seals, room["boss_ladder"]):
                yield src, room["name"], trial(seal["id"], row["name"], seal["stats"], row["hp"])
        elif "counter_gear" in room:
            src = "maps/ex_shinryu"
            fight = read(src)["encounter"]
            yield src, room["name"], trial(fight["boss_id"], room["boss_name"].split(" (")[0],
                                           fight["template"], room["boss_hp"])
        elif "p_def" in room:
            src = "maps/ex_omega"
            enemy = read(src)["enemy"]
            profile = read("static/data/superboss_omega_shinryu_data")["BOSS_PROFILES"]["omega"]
            status = dict(enemy["status"], max_hp=room["boss_hp"], max_mp=profile["max_mp"],
                          defense=room["p_def"], magic_defense=profile["magic_defense"], speed=profile["agility"])
            yield src, room["name"], dict(id=enemy["id"], name=room["boss_name"].split(" (")[0],
                                          status=status, reward_excluded=enemy["reward_excluded"])
        elif "phases" in room:
            src = "maps/ex_enuo"
            arena = read(src)
            prefix = script_identity("scene/dungeon/ex_enuo_trial", "ID")
            for stage, phase in room["phases"]["$pairs"]:
                for form in phase.get("orbs", [phase]):
                    # 与 ex_enuo_trial.build_waves 一致，球使用独立 ID，本体使用形态号。
                    uid = f'{prefix}_{form.get("id", stage)}'
                    name = arena["orbit"]["names"][form["element"]] if "orbs" in phase else phase["name"]
                    yield src, room["name"], trial(uid, name, arena["battle"]["template"], form["hp"])


def build():
    schema = read("static/systems/attribute_controller")
    assert schema["limits"]["gold"][2] == read("static/gdvar/autoload/game_state_var")["MAX_GOLD"]
    assert schema["limits"]["count"][2] == read("static/gdconst/data/item_data_const")["MAX_COUNT"]
    groups = {name: {} for name in schema["fields"]}
    rest_ids = read("static/gdconst/core/services/rest_effect_resolver_const")["REST_ITEM_IDS"]
    rewards = dict(temple_rewards())

    unique = {r["item_id"] for r in read("equipment/coliseum_unique_equipment")["unique_weapons"] if r["unique_limit"] == 1}
    def add(kind, row, src, section=""):
        raw = row.get("base", row)
        uid = str(int(raw["id"])) if isinstance(raw["id"], float) else str(raw["id"])
        if uid in groups[kind]:
            if kind == "monster":
                return  # 同一身份的多个波次和分身使用相同目标
            raise ValueError((kind, uid, src))
        fields = list(schema["fields"][kind])
        values = {**row, **row.get("status", {}), **row.get("reward", {})}
        rest = kind == "item" and uid in rest_ids and not row.get("battle_use", False)
        if kind in ("item", "gear"):
            values.pop("count", None)  # 表内 count 不是玩家持有量
            if kind == "gear":
                fields = [k for k in fields if k not in schema["gear_existing"] or k in row.get("status", {})]
            if kind == "item":
                effects = {}
                # 休息道具走 rest_party_with_item，不经普通药品的数值结算。
                for effect in ([] if rest else row.get("effect", [])):
                    if "percent" in effect:
                        effects[effect["type"] + "_percent"] = effect["percent"]
                    elif "value" in effect:
                        effects[effect["type"]] = effect["value"]
                fields = [k for k in fields if k not in schema["item_effects"] or k in effects]
                values.update(effects)
        note = ""
        if kind == "monster":
            section = section or {"monsters/normal_monsters":"普通怪物", "static/scene/world/story_encounter_resolver":"剧情遭遇",
                       "coliseum/bosses":"斗技场", "static/scene/map/cave_scene_data":"洞窟"}.get(src,
                       "独立模板" if src.startswith("monsters/ff1") else "特殊战斗")
            if uid in detours:
                entry = detours[uid]
                if entry["path"] != f"res://json/{src}.json":
                    raise ValueError(f"支图魔物挑战路径与身份不符 {uid} / {src}")
                section = detour["title"]
                if entry.get("rematch"):
                    raw = dict(raw, name=detour["rematch"] + row["name"])
            elif src.startswith("monsters/ff1") and uid not in rated:
                note = "独立模板尚未登记为常规遭遇。仅当战斗实例使用此 ID 才生效，不会生成怪物。"
            if uid == "sun_shadow":
                note = "终章剧情战。可调出场数值，无法改变剧情结局或开启战斗奖励。"
            elif uid == "FGT_BOSS_ORIGIN":
                note = "原血量和防御取决于战前校准。独立终战仍由剧情脚本控制阶段血线和结算。设置只影响初始战斗实例。"
            elif uid == "FGT_NPC_GUARD":
                note = "守门试炼有独立结算，不发放普通战斗奖励。"
            elif src == "static/data/forgotten_optional_monsters":
                note = "原血量、速度与攻击力按遭遇参数动态计算。意图伤害和任务材料由原脚本处理。"
            elif row.get("reward_excluded"):
                note = "原战斗标记不计奖励。奖励值不参与该场结算。"
        if kind == "hero":
            section = "队伍"
        if kind == "gear":
            section = {"weapon":"武器","shield":"盾牌","head":"头部","armor":"防具","accessory":"饰品"}.get(row.get("equip_type"),"其他")
        if kind == "item":
            section = {"story":"剧情凭证","key":"任务关键物","material":"材料","legend_tail":"传说尾巴",
                       "chapter":"章节道具"}.get(row.get("sub_category"),"重要道具" if row.get("category")=="important" else "普通道具")
        if kind in ("gear","item"):
            if src.endswith("#pending_sets"):
                section = "待绑定 · " + section
                fields = []
                note = "仅供查阅。该套装还没有绑定角色，游戏未将其登记为可穿戴或可入包的装备。查看时保留当前标签的设置。"
            elif "appearance_owner" in row:
                section = "开局专属 · " + section
                fields = [k for k in fields if k not in ("price", "sell_price")]
                note = "按选角身份绑定，仅本人穿戴时提供加成。由开局套装生成，未进入交易目录，无可映射的买卖价格。"
            elif uid.startswith("RX"):
                section = "八域 · " + (section if kind == "gear" else row["category"])
                note = "八域藏品。数量、价格与装备面板供游戏百科显示，卖价影响公会鉴定估价。未接入普通穿戴与使用。"
            elif row.get("category")=="important" or not row.get("tradeable",True) or not row.get("buyable",True):
                note = "不授予剧情、购买或穿戴资格。数量须通过当前档校验，价格只影响已有交易入口及百科。"
            if uid in unique or uid.startswith("FGT_ITEM_"):
                note = "限量 1 件。"+note
            if kind == "item" and any(e["type"] in ("guard_status", "escape") for e in row.get("effect", [])):
                note += "护身次数或逃跑判定由战斗规则决定，效果数值不单独映射。"
            if kind == "item" and any(e["type"] == "hero_drink" for e in row.get("effect", [])):
                note += "英雄之药的使用职业、单次增益和单战上限由药师规则决定，道具表没有独立剂量。"
            if "world_heal_hp" in fields:
                note += "仅在大地图使用时回复全队 HP，修改回复量不会放宽使用地点。"
            if rest:
                note += "休息时按地点和道具种类结算，不读取道具表的复活比例或回复量。可修改持有量与价格。"
        if kind == "magic":
            section = {0:"白魔法",1:"黑魔法",2:"时空魔法",3:"召唤魔法"}.get(row.get("magic_type"),"其他")
            note = "只对已学且职业允许的法术生效。固定效果和特殊公式不读取基础威力时，修改威力不会改变该效果。"
            if row.get("reset_battle_round_1"):
                fields = []
                note = "仅展示。时间倒流按时空大典单独读取费用，不走普通魔法设置。取得教材后仅在符合条件的普通战斗中可用，没有伤害威力。"
            elif uid in read("static/systems/mysidia_magic_effects")["DEFINITIONS"]:
                fields = []
                note = "仅展示。密西迪亚五课的费用、威力与效果需逐项匹配，改动会导致游戏拒绝施法。"
        groups[kind][uid] = dict(id=uid, section=section, note=note, unique=uid in unique or uid.startswith("FGT_ITEM_"),name=raw.get("name", row.get("name", uid)), source=src,
            info=row.get("desc", row.get("description", row.get("job_id", row.get("rank", "")))),
            fields=fields, base={k: int(values[k]) for k in schema["fields"][kind] + ["level"]
                                if k in values and isinstance(values[k], (int, float))})
        if rest:
            groups[kind][uid]["rest"] = True
        if (kind, uid) in rewards:
            trial, source = rewards.pop((kind, uid))
            if row.get("source_id") != source:
                raise ValueError(f"封印神殿奖励来源不符 {trial} / {uid}")
            target = groups[kind][uid]
            target["info"] = f'封印神殿 · {trial} · {target["info"]}'
            target["note"] += "修改背包数量不改变本周目的试炼胜利或领取记录。"
            if "ultima_hp_attack" in row.get("equipment_effects", []):
                target["note"] += "物攻调整装备面板。出手时的生命加成仍按神殿原始剑攻计算，不随修改值等比放大。"

    # 只读发布用的初始数据库。成长、职业、装备与实际存档的数值由游戏回执提供。
    template = ROOT.parent / "db/database/game.db"
    with sqlite3.connect(template.as_uri()+"?mode=ro&immutable=1", uri=True) as db:
        db.row_factory = sqlite3.Row
        initial = {r["id"]: dict(r) for r in db.execute(
            "SELECT c.*, p.exp, p.ap, p.job_exp AS jp FROM character_base c JOIN player p ON p.id=c.id")}
        spells = {r["id"]:dict(r) for r in db.execute("SELECT * FROM magic ORDER BY id")}
    add("wallet", {"id": "party", "name": "队伍钱包"}, "GameState.gold")
    heroes = "static/gdconst/autoload/game_state_const"
    for row in read(heroes)["DEFAULT_PARTY_HEROES"]:
        add("hero", dict(row, status=initial[row["id"]]), heroes + " + SQLite character_base / player")
    assert list(groups["hero"]) == read("static/systems/job_mastery_rules")["ACTORS"]
    sources = ["monsters/normal_monsters", "static/scene/world/story_encounter_resolver",
               "coliseum/bosses", "static/scene/map/cave_scene_data"]
    sources += ["monsters/" + f.stem for f in sorted((ROOT / "monsters").glob("ff1_*.json"))]
    rated = set(read("static/data/clear_rating_monster_catalog")["IDS"])
    # 部分独立模板已经在支图开放挑战，再战沿用原身份，列表名称与挑战按钮一致。
    table = "static/scene/world/chapter_detour_battle"
    detour = read(table) if (ROOT / (table + ".json")).exists() else {}
    detours = {entry["id"]: entry for rows in detour.get("maps", {}).values() for entry in rows}
    for src in sources:
        for row in enemies(read(src)):
            add("monster", row, src)
    if missing := detours.keys() - groups["monster"].keys():
        raise ValueError(f"缺少支图挑战模板 {sorted(missing)}")
    for src, section, row in chain(special_enemies(), field_enemies(schema), habitat_enemies()):
        if row["id"] in groups["monster"]:
            raise ValueError(f'独立遭遇与其他怪物重名 ID {src} / {row["id"]}')
        add("monster", row, src, section)
    src = "static/data/forgotten_optional_monsters"
    for row in read(src)["MONSTERS"]:
        add("monster", row, src)
    for src, key, name_key in [("systems/dev_director_trial", "ID", "name"),
                               ("systems/forgotten_gate_trial", "GUARD_ID", "name"),
                               ("data/forgotten_final_boss_definition", "BOSS_ACTOR_ID", "boss_name")]:
        script = (ROOT.parent / "gdscripts" / (src + ".gd")).read_text(encoding="utf-8")
        uid = re.search(r'const ' + key + r' := "(\w+)"', script)[1]
        name = re.search('"' + name_key + r'": "([^"]+)"', script)[1]
        row = {"id": uid, "name": name}
        if key == "GUARD_ID":
            row["status"] = read("static/systems/forgotten_gate_trial")["guard_status"]
        elif key == "ID":
            hp = read("static/data/clear_rating_and_dev_room_data")["DIRECTOR_HP"]
            status = re.search(r'"status":\s*({[^}]+})', script)[1]
            row["status"] = json.loads(status.replace("ROOM_DATA.DIRECTOR_HP", str(hp)))
            row["reward_excluded"] = True
        add("monster", row, src + ".gd")
    assert rated <= set(groups["monster"])
    for kind, folder, suffix, key in [("item", "item", "items", "items"),
                                      ("gear", "equipment", "equipment", "equipment")]:
        main = folder + "/" + folder
        for row in read(main):
            add(kind, row, main)
        for extra in ("forgotten_chapter_", "eight_realms_relics_"):
            src = folder + "/" + extra + suffix
            data = read(src)
            for row in data[key] if isinstance(data, dict) else data:
                add(kind, row, src)
    for src, row in opening_equipment():
        add("gear", row, src)
    if rewards:
        raise ValueError(f"封印神殿奖励未进入背包目录 {sorted(rewards)}")
    # 基础法术的正式值还会在启动时经 _upsert_magic 更新。
    script = (ROOT.parent / "gdscripts/autoload/database_manager_magic.gd").read_text(encoding="utf-8")
    for uid, name, desc, school, cost, power in re.findall(
            r'_upsert_magic\("([^"]+)", "([^"]+)", "([^"]+)",\s*(\d+), (\d+), (\d+),', script):
        spells[uid] = dict(id=uid, name=name, description=desc, magic_type=int(school), mp_cost=int(cost), power=int(power))
    for src in ["magic/elfheim_magic","magic/mirage_magic","magic/mysidia_advanced_magic","magic/sq02_magic"]:
        data = read(src)
        for row in data if isinstance(data, list) else [data]:
            spells[row["id"]] = row
    curaja = read("static/data/magic_spell_catalog_master_data")["WHITE_SPELLS"]["curaja"]
    spells["curaja"] = dict(curaja, power=curaja["base_power"])
    for spell in spells.values():
        add("magic", spell, "magic · SQLite")
    src = "static/data/magic_spell_catalog_master_data"
    for spell in read(src)["TIME_SPELLS"].values():
        if spell.get("reset_battle_round_1"):
            add("magic", spell, src)
    jobs = [dict(id=r["id"], name=r["name_zh"], section=r.get("role","职业"), info=r.get("ability_summary",""),
                 note="职业上限、精通和解锁有独立履历。角色分类可调整 AP 与 JP。", fields=[], source="job/jobs",
                 base={"职业等级上限":r["job_level_max"], "初始等级":r.get("default_job_level","未登记")}) for r in read("job/jobs")["jobs"]]
    roster = [dict(id=r["id"], name=r["name"], section=r["source"], info=r.get("description",""),
                   note="立绘名册没有队伍成长字段。参战成员请在角色分类选择。", fields=[], source="characters/character_roster",base={})
              for r in read("characters/character_roster")]
    return dict(schema=schema, reference={"job":jobs,"roster":roster}, groups={k: list(v.values()) for k, v in groups.items()})


if __name__ == "__main__":
    catalog = build()
    (HERE / "catalog.json").write_text(json.dumps(catalog, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    for name, rows in {**catalog["groups"], **catalog["reference"]}.items():
        print(name, sum(bool(row["fields"]) for row in rows), "/", len(rows))
    if len(sys.argv) > 1:
        with open(sys.argv[1], "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            writer.writerow(["类别", "ID", "名称", "来源", "可调字段", "表内数值", "备注"])
            for name, rows in {**catalog["groups"], **catalog["reference"]}.items():
                for row in rows:
                    writer.writerow([name, row["id"], row["name"], row["source"], " ".join(row["fields"]),
                                     json.dumps(row["base"], ensure_ascii=False), row["info"]+" "+row["note"]])
