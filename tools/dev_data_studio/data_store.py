#!/usr/bin/env python3
"""Backend data store, overlay manager, batch tuning, and publish/rollback engine
for the dev-only PyQt5 Data Studio.
"""

from __future__ import annotations

import copy
import difflib
import json
import math
import os
import random
import shutil
import sqlite3
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple

from formula_engine import FormulaEngine


CATEGORIES: List[Tuple[str, str]] = [
    ("equipment", "🗡 装备"),
    ("item", "🧪 道具"),
    ("monsters", "👾 怪物与遭遇"),
    ("characters", "🧑 角色属性"),
    ("npc_dialogue", "💬 NPC 对话"),
    ("story", "📖 主线剧情"),
    ("sidequests", "🧭 支线与悬赏"),
    ("magic_job", "✨ 魔法与职业"),
    ("modules", "🏰 玩法模块"),
    ("all_static", "📁 全量静态表"),
]

PARTY_DB_VIRTUAL_REL = "db/party_characters.json"
PARTY_DB_REL = "db/database/game.db"

TAB_INDENT_FILES = {
    "equipment/coliseum_unique_equipment.json",
    "story/story.json",
}

COLISEUM_SYNC_IDS = {"2070", "2071", "2072", "2073", "2074"}

PREFERRED_LIST_KEYS = [
    "equipment",
    "items",
    "monsters",
    "jobs",
    "bosses",
    "questions",
    "puzzles",
    "unique_weapons",
    "RECIPES",
    "REAGENTS",
    "entries",
    "courses",
    "teachers",
    "chapters",
    "steps",
    "sets",
]


@dataclass
class TableTarget:
    """Represents an editable tabular sub-view inside a JSON document."""
    label: str
    kind: str  # "root_list", "dict_list", "dict_map"
    key: str   # "" for root_list, else dict key


def preserve_num_type(old_val: Any, new_int: int) -> Any:
    return float(new_int) if isinstance(old_val, float) else int(new_int)


def format_json_text(data: Any, rel_path: str = "") -> str:
    indent: Any = "\t" if rel_path in TAB_INDENT_FILES else 2
    return json.dumps(data, ensure_ascii=False, indent=indent) + "\n"


def atomic_write_text(dest: Path, text: str) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, dest)


def atomic_write_json(dest: Path, data: Any, rel_path: str = "") -> None:
    atomic_write_text(dest, format_json_text(data, rel_path))


def _canonical_id(raw: Any) -> str:
    if isinstance(raw, float) and raw.is_integer():
        return str(int(raw))
    if isinstance(raw, int) and not isinstance(raw, bool):
        return str(raw)
    return str(raw or "")


class DataStore:
    """Manages production JSONs, dev overlays, manifest revisions, and backups."""

    def __init__(self, project_root: Optional[Path] = None) -> None:
        if project_root is None:
            project_root = Path(__file__).resolve().parents[2]
        self.project_root = Path(project_root).resolve()
        self.json_root = self.project_root / "json"
        self.workspace_root = self.project_root / "local" / "dev_data_studio"
        self.overlay_root = self.workspace_root / "overlay"
        self.backup_root = self.workspace_root / "backups"
        self.manifest_path = self.workspace_root / "manifest.json"

    # ------------------------------------------------------------------
    # Discovery & Categorization
    # ------------------------------------------------------------------
    def _all_json_rel_paths(self) -> List[str]:
        if not self.json_root.exists():
            return []
        rels: List[str] = []
        for p in self.json_root.rglob("*.json"):
            if p.name.startswith("."):
                continue
            rel = p.relative_to(self.json_root).as_posix()
            rels.append(rel)
        rels.sort()
        return rels

    def list_files_for_category(self, category_id: str) -> List[str]:
        all_files = self._all_json_rel_paths()
        all_set = set(all_files)

        def pick_glob(prefixes: Sequence[str], pinned: Sequence[str] = ()) -> List[str]:
            found: List[str] = []
            seen = set()
            for p in pinned:
                if p in all_set and p not in seen:
                    found.append(p)
                    seen.add(p)
            for rel in all_files:
                if rel in seen:
                    continue
                if any(rel.startswith(pref) for pref in prefixes):
                    found.append(rel)
                    seen.add(rel)
            return found

        if category_id == "equipment":
            return pick_glob(["equipment/"], pinned=["equipment/equipment.json", "equipment/eight_realms_relics_equipment.json", "equipment/forgotten_chapter_equipment.json", "equipment/coliseum_unique_equipment.json"])

        if category_id == "item":
            return pick_glob(["item/"], pinned=["item/item.json", "item/eight_realms_relics_items.json", "item/forgotten_chapter_items.json", "item/field_recipes.json"])

        if category_id == "monsters":
            pinned = [
                "monsters/normal_monsters.json",
                "coliseum/bosses.json",
                "static/scene/world/story_encounter_resolver.json",
                "static/data/boss_campaign_catalog_data.json",
                "static/scene/world/chrono_city.json",
                "static/scene/world/necropolis_undead.json",
                "static/scene/world/necropolis_encounter.json",
                "static/scene/world/necropolis_judgement.json",
                "static/scene/world/fengdu_battle.json",
                "static/data/superboss_omega_shinryu_data.json",
                "static/data/coliseum_league_roster.json",
                "static/data/ancient_page_monsters_data.json",
                "static/battle/dynamic_boss_state_observer.json",
                "maps/area_levels.json",
                "static/data/forgotten_optional_monsters.json",
                "static/data/forgotten_final_boss_definition.json",
                "static/data/clear_rating_monster_catalog.json",
                "static/data/boss_guide_and_roster_data.json",
                "static/data/boss_phase_transition_data.json",
                "static/data/boss_phase_transition_and_gimmick_data.json",
                "static/data/boss_tactics_and_bestiary_data.json",
                "static/data/monster_formation_and_encounter_data.json",
            ]
            return pick_glob(["monsters/"], pinned=pinned)

        if category_id == "characters":
            found_chars: List[str] = []
            if "characters/character_roster.json" in all_set:
                found_chars.append("characters/character_roster.json")
            if (self.project_root / PARTY_DB_REL).is_file():
                found_chars.append(PARTY_DB_VIRTUAL_REL)
            extra_chars = [
                "static/data/master_progression_and_stat_ceilings_data.json",
                "static/data/dialogue_portrait_and_inquiry_flow_data.json",
                "story/party_bonds.json",
                "story/camp_talks.json",
                "story/camp_nights.json",
                "story/hero_farewells.json",
            ]
            for ec in extra_chars:
                if ec in all_set and ec not in found_chars:
                    found_chars.append(ec)
            return found_chars

        if category_id == "npc_dialogue":
            pinned = [
                "maps/exploration_residents.json",
                "static/data/dialogue_script_and_cutscene_data.json",
                "static/data/dialogue_portrait_and_inquiry_flow_data.json",
                "static/data/global_towns_npc_data.json",
                "static/data/npc_interaction_density_data.json",
                "static/data/scene_npc_handoff_data.json",
                "static/scene/world/exploration_dialogue.json",
                "static/scene/world/exploration_npc.json",
                "static/scene/world/npc_optional_reply_data.json",
                "static/scene/world/finale_echo_dialogue.json",
            ]
            found = [p for p in pinned if p in all_set]
            seen = set(found)
            keywords = ("dialogue", "dialog", "npc", "resident", "residents", "talk")
            for rel in all_files:
                if rel in seen or not rel.startswith("static/"):
                    continue
                name_l = rel.lower()
                if any(kw in name_l for kw in keywords):
                    found.append(rel)
                    seen.add(rel)
            return found

        if category_id == "story":
            pinned = [
                "story/story.json",
                "static/autoload/story_manager.json",
                "static/data/story_progression_and_map_catalog_data.json",
                "static/data/story_crown_chain_data.json",
                "static/scene/world/main_story_tracking_early.json",
                "static/scene/world/main_story_tracking_middle.json",
                "static/scene/world/main_story_tracking_late.json",
            ]
            return pick_glob(["story/"], pinned=pinned)

        if category_id == "sidequests":
            pinned = [
                "story/optional_event_requirements.json",
                "static/data/sidequests_minigames_and_secrets_data.json",
                "static/data/sq05_sea_bounty_data.json",
                "static/data/sq08_oasis_spring_data.json",
                "static/data/sq09_old_knight_sword_data.json",
                "static/data/guild_bounty_data.json",
                "static/data/bounty_d_bee_contract_data.json",
                "static/data/tavern_bounty_ladder_contracts_data.json",
                "static/data/tavern_rumors_bounty_data.json",
                "static/data/quest_task_log_and_tracking_data.json",
            ]
            found = [p for p in pinned if p in all_set]
            seen = set(found)
            for rel in all_files:
                if rel in seen:
                    continue
                name_l = Path(rel).name.lower()
                if (
                    rel.startswith("static/scene/world/")
                    and ("quest" in name_l or "sidequest" in name_l or "bounty" in name_l)
                ):
                    found.append(rel)
                    seen.add(rel)
            return found

        if category_id == "magic_job":
            pinned = [
                "job/jobs.json",
                "characters/character_roster.json",
                "static/data/magic_spell_catalog_master_data.json",
                "static/data/job_technique_catalog_master_data.json",
                "static/data/blue_magic_full_spellbook_data.json",
            ]
            return pick_glob(["magic/", "job/", "characters/"], pinned=pinned)

        if category_id == "modules":
            found = pick_glob(["battle/", "coliseum/", "puzzle/", "encyclopedia/"])
            seen = set(found)
            mod_prefixes = (
                "static/data/academy_",
                "static/data/guild_",
                "static/data/casino_",
                "static/data/chocobo_",
                "static/data/coliseum_",
                "static/data/dungeon_",
            )
            for rel in all_files:
                if rel not in seen and rel.startswith(mod_prefixes):
                    found.append(rel)
                    seen.add(rel)
            return found

        # all_static
        return [rel for rel in all_files if rel != "save/save_records.json"]

    # ------------------------------------------------------------------
    # Overlay / Manifest / Backup / Publish
    # ------------------------------------------------------------------
    def prod_path(self, rel_path: str) -> Path:
        return self.json_root / rel_path

    def overlay_path(self, rel_path: str) -> Path:
        return self.overlay_root / rel_path

    def has_overlay(self, rel_path: str) -> bool:
        return self.overlay_path(rel_path).is_file()

    def list_overlays(self) -> List[str]:
        if not self.overlay_root.exists():
            return []
        rels = [
            p.relative_to(self.overlay_root).as_posix()
            for p in self.overlay_root.rglob("*.json")
            if not p.name.startswith(".")
        ]
        rels.sort()
        return rels

    def read_party_characters_from_db(self) -> List[Dict[str, Any]]:
        db_path = self.project_root / PARTY_DB_REL
        if not db_path.is_file():
            return []
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                """
                SELECT cb.id, cb.name, cb.level, cb.hp, cb.max_hp, cb.mp, cb.max_mp,
                       cb.attack, cb.defense, cb.magic_attack, cb.magic_defense, cb.speed, cb.spirit,
                       p.job_id, p.party_position,
                       COALESCE(g.hp, 10) AS g_hp, COALESCE(g.mp, 10) AS g_mp,
                       COALESCE(g.attack, 10) AS g_attack, COALESCE(g.defense, 10) AS g_defense,
                       COALESCE(g.magic_attack, 10) AS g_magic_attack, COALESCE(g.magic_defense, 10) AS g_magic_defense,
                       COALESCE(g.speed, 10) AS g_speed, COALESCE(g.spirit, 10) AS g_spirit
                FROM character_base cb
                JOIN player p ON p.id = cb.id
                LEFT JOIN player_growth g ON g.player_id = cb.id
                ORDER BY p.party_position, cb.id
                """
            ).fetchall()
        finally:
            conn.close()
        result: List[Dict[str, Any]] = []
        for r in rows:
            result.append({
                "id": str(r["id"]),
                "name": str(r["name"]),
                "job_id": str(r["job_id"]),
                "party_position": int(r["party_position"]),
                "level": int(r["level"]),
                "status": {
                    "hp": int(r["hp"]),
                    "max_hp": int(r["max_hp"]),
                    "mp": int(r["mp"]),
                    "max_mp": int(r["max_mp"]),
                    "attack": int(r["attack"]),
                    "defense": int(r["defense"]),
                    "magic_attack": int(r["magic_attack"]),
                    "magic_defense": int(r["magic_defense"]),
                    "speed": int(r["speed"]),
                    "spirit": int(r["spirit"]),
                },
                "growth": {
                    "hp": int(r["g_hp"]),
                    "mp": int(r["g_mp"]),
                    "attack": int(r["g_attack"]),
                    "defense": int(r["g_defense"]),
                    "magic_attack": int(r["g_magic_attack"]),
                    "magic_defense": int(r["g_magic_defense"]),
                    "speed": int(r["g_speed"]),
                    "spirit": int(r["g_spirit"]),
                },
            })
        return result

    def _publish_party_characters_to_db(self, rows: List[Dict[str, Any]]) -> None:
        db_path = self.project_root / PARTY_DB_REL
        conn = sqlite3.connect(str(db_path))
        try:
            with conn:
                for rec in rows:
                    if not isinstance(rec, dict):
                        continue
                    cid = str(rec.get("id", ""))
                    if not cid:
                        continue
                    st = rec.get("status", {})
                    gr = rec.get("growth", {})
                    conn.execute(
                        """
                        UPDATE character_base
                        SET name=?, level=?, hp=?, max_hp=?, mp=?, max_mp=?,
                            attack=?, defense=?, magic_attack=?, magic_defense=?, speed=?, spirit=?
                        WHERE id=?
                        """,
                        (
                            str(rec.get("name", "")),
                            int(rec.get("level", 1)),
                            int(st.get("hp", 1)),
                            int(st.get("max_hp", 1)),
                            int(st.get("mp", 0)),
                            int(st.get("max_mp", 0)),
                            int(st.get("attack", 0)),
                            int(st.get("defense", 0)),
                            int(st.get("magic_attack", 0)),
                            int(st.get("magic_defense", 0)),
                            int(st.get("speed", 0)),
                            int(st.get("spirit", 0)),
                            cid,
                        ),
                    )
                    conn.execute(
                        "UPDATE player SET job_id=? WHERE id=?",
                        (str(rec.get("job_id", "freelancer")), cid),
                    )
                    conn.execute(
                        """
                        UPDATE player_growth
                        SET hp=?, mp=?, attack=?, defense=?, magic_attack=?, magic_defense=?, speed=?, spirit=?
                        WHERE player_id=?
                        """,
                        (
                            int(gr.get("hp", 10)),
                            int(gr.get("mp", 10)),
                            int(gr.get("attack", 10)),
                            int(gr.get("defense", 10)),
                            int(gr.get("magic_attack", 10)),
                            int(gr.get("magic_defense", 10)),
                            int(gr.get("speed", 10)),
                            int(gr.get("spirit", 10)),
                            cid,
                        ),
                    )
        finally:
            conn.close()

    def read_production(self, rel_path: str) -> Any:
        if rel_path == PARTY_DB_VIRTUAL_REL:
            return self.read_party_characters_from_db()
        with open(self.prod_path(rel_path), "r", encoding="utf-8") as f:
            return json.load(f)

    def read_effective(self, rel_path: str) -> Tuple[Any, bool]:
        ov = self.overlay_path(rel_path)
        if ov.is_file():
            with open(ov, "r", encoding="utf-8") as f:
                return json.load(f), True
        return self.read_production(rel_path), False

    def read_manifest(self) -> Dict[str, Any]:
        if not self.manifest_path.is_file():
            return {"revision": 0, "updated_at": "", "overlay_files": [], "note": ""}
        try:
            with open(self.manifest_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                return data
        except Exception:
            pass
        return {"revision": 0, "updated_at": "", "overlay_files": [], "note": ""}

    def bump_manifest(self, note: str = "") -> Dict[str, Any]:
        cur = self.read_manifest()
        rev = int(cur.get("revision", 0)) + 1
        manifest = {
            "revision": rev,
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "overlay_files": self.list_overlays(),
            "note": note,
        }
        atomic_write_json(self.manifest_path, manifest)
        return manifest

    def save_overlay(self, rel_path: str, data: Any, note: str = "") -> Dict[str, Any]:
        # Validate JSON serialization before writing.
        text = format_json_text(data, rel_path)
        atomic_write_text(self.overlay_path(rel_path), text)
        return self.bump_manifest(note=note or f"save_overlay:{rel_path}")

    def sync_coliseum_unique_from_equipment(self, eq_data: List[Dict[str, Any]]) -> bool:
        """Syncs 2070..2074 stats in equipment/coliseum_unique_equipment.json when equipment.json changes."""
        col_rel = "equipment/coliseum_unique_equipment.json"
        if not self.prod_path(col_rel).is_file():
            return False
        by_id: Dict[str, Dict[str, Any]] = {}
        for row in eq_data:
            if not isinstance(row, dict):
                continue
            cid = _canonical_id(row.get("id"))
            if cid in COLISEUM_SYNC_IDS and isinstance(row.get("status"), dict):
                by_id[cid] = row["status"]
        if not by_id:
            return False
        col_data, _ = self.read_effective(col_rel)
        weapons = col_data.get("unique_weapons", []) if isinstance(col_data, dict) else []
        changed = False
        for w in weapons:
            if not isinstance(w, dict):
                continue
            st = by_id.get(str(w.get("item_id", "")))
            if not st:
                continue
            mapping = [
                ("atk", "attack"),
                ("defense", "defense"),
                ("magic_defense", "magic_defense"),
                ("magic_power", "magic_attack"),
            ]
            for w_key, st_key in mapping:
                if w_key in w and st_key in st:
                    new_v = int(round(st[st_key]))
                    if w[w_key] != new_v:
                        w[w_key] = new_v
                        changed = True
        if changed:
            self.save_overlay(col_rel, col_data, note="sync_coliseum_unique")
        return changed

    def discard_overlay(self, rel_path: str) -> bool:
        ov = self.overlay_path(rel_path)
        if not ov.is_file():
            return False
        ov.unlink()
        self._prune_empty_overlay_dirs()
        self.bump_manifest(note=f"discard:{rel_path}")
        return True

    def discard_all_overlays(self) -> int:
        overlays = self.list_overlays()
        for rel in overlays:
            ov = self.overlay_path(rel)
            if ov.is_file():
                ov.unlink()
        self._prune_empty_overlay_dirs()
        if overlays:
            self.bump_manifest(note="discard_all")
        return len(overlays)

    def _prune_empty_overlay_dirs(self) -> None:
        if not self.overlay_root.exists():
            return
        for d in sorted(self.overlay_root.rglob("*"), reverse=True):
            if d.is_dir():
                try:
                    d.rmdir()
                except OSError:
                    pass

    def publish_to_production(self, rel_paths: Optional[Sequence[str]] = None) -> Tuple[str, List[str]]:
        targets = list(rel_paths) if rel_paths is not None else self.list_overlays()
        targets = [r for r in targets if self.has_overlay(r)]
        if not targets:
            raise ValueError("当前没有可发布的开发覆盖文件")

        stamp = datetime.now().strftime("publish_%Y%m%d_%H%M%S")
        backup_dir = self.backup_root / stamp
        # Ensure unique backup dir name if called multiple times within the same second.
        idx = 1
        while backup_dir.exists():
            backup_dir = self.backup_root / f"{stamp}_{idx}"
            idx += 1
        backup_dir.mkdir(parents=True, exist_ok=True)

        existed_in_prod: List[str] = []
        created_in_prod: List[str] = []
        db_backed_up = False

        for rel in targets:
            if rel == PARTY_DB_VIRTUAL_REL:
                db_src = self.project_root / PARTY_DB_REL
                if db_src.is_file() and not db_backed_up:
                    dst = backup_dir / "files" / PARTY_DB_REL
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(db_src, dst)
                    db_backed_up = True
                continue
            prod = self.prod_path(rel)
            if prod.is_file():
                dst = backup_dir / "files" / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(prod, dst)
                existed_in_prod.append(rel)
            else:
                created_in_prod.append(rel)

        backup_meta = {
            "backup_name": backup_dir.name,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "existed_files": existed_in_prod,
            "created_files": created_in_prod,
            "db_backed_up": db_backed_up,
            "all_files": targets,
        }
        atomic_write_json(backup_dir / "backup_manifest.json", backup_meta)

        for rel in targets:
            ov = self.overlay_path(rel)
            with open(ov, "r", encoding="utf-8") as f:
                data = json.load(f)
            if rel == PARTY_DB_VIRTUAL_REL:
                self._publish_party_characters_to_db(data)
            else:
                atomic_write_json(self.prod_path(rel), data, rel)
            ov.unlink()

        self._prune_empty_overlay_dirs()
        self.bump_manifest(note=f"publish:{backup_dir.name}")
        return backup_dir.name, targets

    def list_backups(self) -> List[Dict[str, Any]]:
        if not self.backup_root.exists():
            return []
        items: List[Dict[str, Any]] = []
        for d in sorted(self.backup_root.iterdir(), reverse=True):
            if not d.is_dir():
                continue
            meta_file = d / "backup_manifest.json"
            if meta_file.is_file():
                try:
                    with open(meta_file, "r", encoding="utf-8") as f:
                        meta = json.load(f)
                    items.append(meta)
                except Exception:
                    continue
        return items

    def rollback_backup(self, backup_name: str) -> List[str]:
        backup_dir = self.backup_root / backup_name
        meta_file = backup_dir / "backup_manifest.json"
        if not meta_file.is_file():
            raise FileNotFoundError(f"找不到备份清单: {backup_name}")
        with open(meta_file, "r", encoding="utf-8") as f:
            meta = json.load(f)

        restored: List[str] = []
        for rel in meta.get("existed_files", []):
            src = backup_dir / "files" / rel
            if src.is_file():
                prod = self.prod_path(rel)
                prod.parent.mkdir(parents=True, exist_ok=True)
                tmp = prod.with_name(prod.name + ".tmp")
                shutil.copy2(src, tmp)
                os.replace(tmp, prod)
                restored.append(rel)
        for rel in meta.get("created_files", []):
            prod = self.prod_path(rel)
            if prod.is_file():
                prod.unlink()
                restored.append(rel)
        if meta.get("db_backed_up"):
            src_db = backup_dir / "files" / PARTY_DB_REL
            if src_db.is_file():
                dst_db = self.project_root / PARTY_DB_REL
                tmp_db = dst_db.with_name(dst_db.name + ".tmp")
                shutil.copy2(src_db, tmp_db)
                os.replace(tmp_db, dst_db)
                restored.append(PARTY_DB_VIRTUAL_REL)

        self.bump_manifest(note=f"rollback:{backup_name}")
        return restored

    def unified_diff(self, rel_path: str) -> str:
        ov = self.overlay_path(rel_path)
        old_lines: List[str] = []
        new_lines: List[str] = []
        if rel_path == PARTY_DB_VIRTUAL_REL:
            old_lines = format_json_text(self.read_party_characters_from_db(), rel_path).splitlines()
        else:
            prod = self.prod_path(rel_path)
            if prod.is_file():
                with open(prod, "r", encoding="utf-8") as f:
                    old_lines = f.read().splitlines()
        if ov.is_file():
            with open(ov, "r", encoding="utf-8") as f:
                new_lines = f.read().splitlines()
        diff = difflib.unified_diff(
            old_lines,
            new_lines,
            fromfile=f"生产原版: {PARTY_DB_REL if rel_path == PARTY_DB_VIRTUAL_REL else 'json/' + rel_path}",
            tofile=f"开发覆盖: overlay/{rel_path}",
            lineterm="",
            n=3,
        )
        return "\n".join(diff)

    def export_patch(self, dest_path: Path) -> int:
        overlays = self.list_overlays()
        payload = {
            "schema": "dev_data_studio_patch.v1",
            "exported_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "files": {},
        }
        for rel in overlays:
            with open(self.overlay_path(rel), "r", encoding="utf-8") as f:
                payload["files"][rel] = json.load(f)
        atomic_write_json(Path(dest_path), payload)
        return len(overlays)

    def import_patch(self, src_path: Path) -> int:
        with open(src_path, "r", encoding="utf-8") as f:
            payload = json.load(f)
        files = payload.get("files", {}) if isinstance(payload, dict) else {}
        if not isinstance(files, dict):
            raise ValueError("补丁文件格式无效：缺少 files 字典")
        count = 0
        for rel, data in files.items():
            atomic_write_text(self.overlay_path(rel), format_json_text(data, rel))
            count += 1
        self.bump_manifest(note=f"import_patch:{Path(src_path).name}")
        return count

    # ------------------------------------------------------------------
    # View & Table Adapters
    # ------------------------------------------------------------------
    @staticmethod
    def detect_view_mode(rel_path: str, data: Any) -> Tuple[str, List[TableTarget]]:
        if rel_path == "maps/exploration_residents.json" and isinstance(data, dict) and isinstance(data.get("maps"), dict):
            return "npc_residents", []
        if rel_path == "story/story.json" and isinstance(data, dict) and isinstance(data.get("chapters"), list):
            return "story_chapters", []
        if rel_path.startswith("monsters/") and isinstance(data, dict) and isinstance(data.get("status"), dict):
            return "table", [TableTarget(label="独立怪物/首领", kind="single_dict", key="")]

        targets = DataStore.find_table_targets(data)
        if targets:
            return "table", targets
        return "tree_only", []

    @staticmethod
    def find_table_targets(data: Any) -> List[TableTarget]:
        targets: List[TableTarget] = []
        if isinstance(data, list) and (len(data) == 0 or all(isinstance(x, dict) for x in data)):
            targets.append(TableTarget(label="主列表", kind="root_list", key=""))
            return targets

        if not isinstance(data, dict):
            return targets

        # Ordered keys: preferred keys first, then remaining keys.
        keys = list(data.keys())
        ordered = [k for k in PREFERRED_LIST_KEYS if k in data] + [k for k in keys if k not in PREFERRED_LIST_KEYS]
        for k in ordered:
            v = data[k]
            if isinstance(v, list) and len(v) > 0 and all(isinstance(x, dict) for x in v):
                targets.append(TableTarget(label=f"{k} (列表 {len(v)} 项)", kind="dict_list", key=k))
            elif (
                isinstance(v, dict)
                and len(v) >= 2
                and all(isinstance(sub, dict) for sub in v.values())
                and not any(isinstance(sub, dict) and ("$pairs" in sub or "$native" in sub) for sub in v.values())
            ):
                targets.append(TableTarget(label=f"{k} (字典 {len(v)} 项)", kind="dict_map", key=k))
            elif (
                isinstance(v, dict)
                and len(v) >= 2
                and all(isinstance(sub, list) and len(sub) > 0 and all(isinstance(x, dict) for x in sub) for sub in v.values())
            ):
                total_items = sum(len(sub) for sub in v.values())
                targets.append(TableTarget(label=f"{k} (展开 {total_items} 项)", kind="dict_of_lists", key=k))

        if not targets:
            # root dict whose values are all dicts (e.g. optional_event_requirements.json)
            if (
                len(data) >= 2
                and all(isinstance(sub, dict) for sub in data.values())
                and "$pairs" not in data
                and "$native" not in data
            ):
                targets.append(TableTarget(label=f"主字典 ({len(data)} 项)", kind="root_map", key=""))
            # single entity dict (e.g. monsters/ff1_*.json)
            elif "id" in data and ("status" in data or "name" in data or "name_zh" in data):
                targets.append(TableTarget(label="单条记录", kind="single_dict", key=""))
        return targets

    @staticmethod
    def extract_rows(data: Any, target: TableTarget) -> Tuple[List[Dict[str, Any]], List[str]]:
        """Returns (rows, keys_for_dict_map)."""
        if target.kind == "single_dict":
            return [data], [str(data.get("id", "single"))]
        if target.kind == "root_list":
            return data, []
        if target.kind == "root_map":
            keys = list(data.keys())
            return [data[k] for k in keys], keys
        if target.kind == "dict_list":
            return data[target.key], []
        if target.kind == "dict_map":
            m: Dict[str, Dict[str, Any]] = data[target.key]
            keys = list(m.keys())
            rows = [m[k] for k in keys]
            return rows, keys
        if target.kind == "dict_of_lists":
            m_lists: Dict[str, List[Dict[str, Any]]] = data[target.key]
            rows_out: List[Dict[str, Any]] = []
            keys_out: List[str] = []
            for gk, arr in m_lists.items():
                for idx, item in enumerate(arr):
                    rows_out.append(item)
                    keys_out.append(str(item.get("id") or f"{gk}#{idx}"))
            return rows_out, keys_out
        return [], []

    @staticmethod
    def collect_numeric_fields(rows: Sequence[Dict[str, Any]]) -> List[str]:
        fields: set[str] = set()
        for r in rows:
            if not isinstance(r, dict):
                continue
            for k, v in r.items():
                if k in ("id", "type", "count", "schema_version", "icon_index", "floor_boss", "unique_limit"):
                    continue
                if isinstance(v, (int, float)) and not isinstance(v, bool):
                    fields.add(k)
                elif k in ("status", "reward", "base", "stats") and isinstance(v, dict):
                    for sk, sv in v.items():
                        if isinstance(sv, (int, float)) and not isinstance(sv, bool):
                            fields.add(f"{k}.{sk}")
        priority = ["price", "sell_price", "atk", "defense", "magic_defense", "magic_power"]
        ordered = [f for f in priority if f in fields]
        rest = sorted(f for f in fields if f not in priority)
        return ordered + rest

    # ------------------------------------------------------------------
    # Batch Numeric Tuning & Text Replacement
    # ------------------------------------------------------------------
    @staticmethod
    def resolve_trade_state(rec: Dict[str, Any], rel_path: str = "") -> Dict[str, Any]:
        """Resolves buy/sell eligibility & display strings mirroring Godot ItemData/EquipmentData."""
        is_item = rel_path.startswith("item/") and rel_path != "item/field_recipes.json"
        is_equip = rel_path.startswith("equipment/") and rel_path not in (
            "equipment/gear_sets.json",
            "equipment/personal_growth.json",
        )
        if not isinstance(rec, dict) or (not is_item and not is_equip):
            return {
                "is_item_or_equip": False,
                "kind": "",
                "category": "",
                "sub_category": "",
                "is_story_or_important": False,
                "tradeable": True,
                "buyable": True,
                "sellable": True,
                "can_buy": True,
                "can_sell": True,
                "price_display": "",
                "sell_price_display": "",
                "price_tooltip": "",
                "sell_tooltip": "",
                "status_text": "",
            }

        kind = "item" if is_item else "equipment"
        cat = str(rec.get("category") or rec.get("item_category") or "normal").strip().lower()
        sub = str(rec.get("sub_category") or "").strip().lower()
        is_story_or_important = (cat == "important") or (sub in ("story", "chapter", "legend_tail"))

        default_trade = (cat != "important") if is_item else True
        tradeable = rec["tradeable"] if isinstance(rec.get("tradeable"), bool) else default_trade
        buyable = rec["buyable"] if isinstance(rec.get("buyable"), bool) else tradeable
        sellable = rec["sellable"] if isinstance(rec.get("sellable"), bool) else tradeable

        can_buy = bool(tradeable and buyable)
        can_sell = bool(tradeable and sellable)

        raw_price = rec.get("price")
        raw_sell = rec.get("sell_price")
        has_num_price = isinstance(raw_price, (int, float)) and not isinstance(raw_price, bool)
        has_num_sell = isinstance(raw_sell, (int, float)) and not isinstance(raw_sell, bool)

        if is_story_or_important and rec.get("tradeable") is not True:
            can_buy = False
            can_sell = False

        if is_equip and (not has_num_price or raw_price == 0) and (not has_num_sell or raw_sell == 0):
            if rec.get("buyable") is not True:
                can_buy = False
            if rec.get("sellable") is not True:
                can_sell = False

        if is_item and (not has_num_price or raw_price == 0) and rec.get("buyable") is not True:
            can_buy = False

        def _fmt(v: Any) -> str:
            if isinstance(v, float) and v.is_integer():
                return str(int(v))
            return str(v)

        if not can_buy:
            price_display = "--"
            price_tooltip = "不可购买（剧情道具 / 非卖品）" if is_story_or_important else "不可购买（buyable=false 或 price=0）"
        elif has_num_price:
            price_display = _fmt(raw_price)
            price_tooltip = ""
        else:
            price_display = "0"
            price_tooltip = ""

        if not can_sell:
            sell_display = "--"
            sell_tooltip = "不可出售（剧情道具 / 不可交易）" if is_story_or_important else "不可出售（sellable=false 或 tradeable=false）"
        elif has_num_sell:
            sell_display = _fmt(raw_sell)
            sell_tooltip = ""
        elif has_num_price and float(raw_price) > 0:
            default_sell = int(math.ceil(float(raw_price) * 0.5))
            sell_display = f"{default_sell} (默认)"
            sell_tooltip = "未显式写 sell_price，游戏按买价 × 50% 自动计算"
        else:
            sell_display = "0"
            sell_tooltip = ""

        if is_story_or_important and not can_buy and not can_sell:
            status_text = "剧情/重要道具：不可买 · 不可卖 (--)"
        elif not can_buy and not can_sell:
            status_text = "非卖品：不可买 · 不可卖 (--)"
        elif not can_buy and can_sell:
            status_text = "不可购买 (--) · 可出售"
        elif can_buy and not can_sell:
            status_text = "可购买 · 不可出售 (--)"
        else:
            status_text = "正常可交易：可买 · 可卖"

        return {
            "is_item_or_equip": True,
            "kind": kind,
            "category": cat,
            "sub_category": sub,
            "is_story_or_important": is_story_or_important,
            "tradeable": tradeable,
            "buyable": buyable,
            "sellable": sellable,
            "can_buy": can_buy,
            "can_sell": can_sell,
            "price_display": price_display,
            "sell_price_display": sell_display,
            "price_tooltip": price_tooltip,
            "sell_tooltip": sell_tooltip,
            "status_text": status_text,
        }

    @staticmethod
    def get_nested_num(row: Dict[str, Any], field_path: str) -> Optional[Any]:
        if "." not in field_path:
            val = row.get(field_path)
            return val if isinstance(val, (int, float)) and not isinstance(val, bool) else None
        parent, child = field_path.split(".", 1)
        sub = row.get(parent)
        if not isinstance(sub, dict):
            return None
        val = sub.get(child)
        return val if isinstance(val, (int, float)) and not isinstance(val, bool) else None

    @staticmethod
    def set_nested_num(row: Dict[str, Any], field_path: str, value: Any) -> None:
        if "." not in field_path:
            row[field_path] = value
            return
        parent, child = field_path.split(".", 1)
        sub = row.get(parent)
        if isinstance(sub, dict):
            sub[child] = value

    @staticmethod
    def batch_tune_rows(
        rows: List[Dict[str, Any]],
        row_indices: Sequence[int],
        target_fields: Sequence[str],
        mode: str,
        param_a: float,
        param_b: float = 0.0,
        *,
        skip_zero_price: bool = True,
        sync_sell_price: bool = True,
        min_step_one: bool = True,
        seed: Optional[int] = None,
        rel_path: str = "",
    ) -> Tuple[List[Tuple[int, str, str, Any, Any]], Callable[[], int]]:
        """Computes a deterministic-when-seeded preview of numeric edits and returns (changes, apply_fn)."""
        rng = random.Random(seed)
        planned: List[Tuple[int, str, str, Any, Any]] = []
        target_set = list(target_fields)

        for idx in row_indices:
            if idx < 0 or idx >= len(rows):
                continue
            row = rows[idx]
            if not isinstance(row, dict):
                continue
            label = str(row.get("name") or row.get("title") or row.get("id") or f"#{idx}")
            trade_info = DataStore.resolve_trade_state(row, rel_path) if rel_path else {"is_item_or_equip": False, "can_buy": True, "can_sell": True}
            if not trade_info["is_item_or_equip"]:
                cat_l = str(row.get("category") or "").strip().lower()
                sub_l = str(row.get("sub_category") or "").strip().lower()
                if cat_l == "important" or sub_l in ("story", "chapter", "legend_tail") or row.get("tradeable") is False:
                    trade_info = {"is_item_or_equip": True, "can_buy": False, "can_sell": False}
            old_price = DataStore.get_nested_num(row, "price")
            old_sell = DataStore.get_nested_num(row, "sell_price")
            new_price_computed: Optional[Any] = None

            for field in target_set:
                if field == "sell_price" and sync_sell_price and "price" in target_set:
                    continue
                if field == "price" and not trade_info["can_buy"]:
                    continue
                if field == "sell_price" and not trade_info["can_sell"]:
                    continue
                old_val = DataStore.get_nested_num(row, field)
                if old_val is None:
                    continue
                if field == "price" and skip_zero_price and old_val <= 0:
                    continue

                if mode == "rand_add":
                    lo, hi = int(round(min(param_a, param_b))), int(round(max(param_a, param_b)))
                    new_int = max(0, int(round(old_val)) + rng.randint(lo, hi))
                elif mode == "rand_pct":
                    lo_p = min(param_a, param_b) / 100.0
                    hi_p = max(param_a, param_b) / 100.0
                    factor = 1.0 + rng.uniform(lo_p, hi_p)
                    new_int = int(round(old_val * factor))
                    if min_step_one and old_val > 0 and lo_p >= 0 and hi_p > 0 and factor > 1.0:
                        new_int = max(int(round(old_val)) + 1, new_int)
                    new_int = max(0, new_int)
                elif mode == "fixed_add":
                    new_int = max(0, int(round(old_val + param_a)))
                elif mode == "fixed_mul":
                    new_int = max(0, int(round(old_val * param_a)))
                elif mode == "set_value":
                    new_int = max(0, int(round(param_a)))
                else:
                    raise ValueError(f"未知调参模式: {mode}")

                new_val = preserve_num_type(old_val, new_int)
                if new_val != old_val:
                    planned.append((idx, label, field, old_val, new_val))
                    if field == "price":
                        new_price_computed = new_val

            if (
                "price" in target_set
                and sync_sell_price
                and trade_info["can_sell"]
                and new_price_computed is not None
                and old_price is not None
                and old_price > 0
                and old_sell is not None
            ):
                if old_sell <= 0:
                    new_sell = preserve_num_type(old_sell, 0)
                else:
                    ratio = float(old_sell) / float(old_price)
                    new_sell = preserve_num_type(old_sell, int(round(float(new_price_computed) * ratio)))
                if new_sell != old_sell:
                    planned.append((idx, label, "sell_price", old_sell, new_sell))

        def apply_changes() -> int:
            for idx, _lbl, field, _old_v, new_v in planned:
                DataStore.set_nested_num(rows[idx], field, new_v)
            return len(planned)

        return planned, apply_changes

    @staticmethod
    def build_equipment_recommended_preset(
        rows: List[Dict[str, Any]],
        row_indices: Sequence[int],
        seed: Optional[int] = None,
    ) -> Tuple[List[Tuple[int, str, str, Any, Any]], Callable[[], int]]:
        """Preset: price +500~2000 (skip price==0, sync sell_price) AND status.* +5%~+15% (min +1)."""
        rng = random.Random(seed)
        s1 = rng.randint(0, 10**9)
        s2 = rng.randint(0, 10**9)
        price_changes, apply_price = DataStore.batch_tune_rows(
            rows,
            row_indices,
            ["price"],
            "rand_add",
            500,
            2000,
            skip_zero_price=True,
            sync_sell_price=True,
            seed=s1,
        )
        top_stat_fields = [f for f in DataStore.collect_numeric_fields(rows) if f in ("atk", "defense", "magic_defense", "magic_power", "attack", "magic_attack")]
        stat_fields = [f for f in DataStore.collect_numeric_fields(rows) if f.startswith("status.")] + top_stat_fields
        stat_changes, apply_stats = DataStore.batch_tune_rows(
            rows,
            row_indices,
            stat_fields,
            "rand_pct",
            5.0,
            15.0,
            min_step_one=True,
            seed=s2,
        )
        combined = price_changes + stat_changes

        def apply_all() -> int:
            return apply_price() + apply_stats()

        return combined, apply_all

    @staticmethod
    def batch_replace_text(
        data: Any,
        find_text: str,
        replace_text: str,
        *,
        case_sensitive: bool = True,
    ) -> Tuple[List[Tuple[str, str, str]], Any]:
        """Recursively previews and builds a deep-copied replacement of string values in JSON."""
        if not find_text:
            return [], copy.deepcopy(data)

        matches: List[Tuple[str, str, str]] = []
        cloned = copy.deepcopy(data)

        def replace_str(s: str) -> str:
            if case_sensitive:
                return s.replace(find_text, replace_text)
            lower_s = s.lower()
            lower_f = find_text.lower()
            out: List[str] = []
            i = 0
            flen = len(find_text)
            while i < len(s):
                pos = lower_s.find(lower_f, i)
                if pos == -1:
                    out.append(s[i:])
                    break
                out.append(s[i:pos])
                out.append(replace_text)
                i = pos + flen
            return "".join(out)

        def walk(node: Any, path: str) -> Any:
            if isinstance(node, str):
                hit = (find_text in node) if case_sensitive else (find_text.lower() in node.lower())
                if hit:
                    new_s = replace_str(node)
                    if new_s != node:
                        matches.append((path, node, new_s))
                    return new_s
                return node
            if isinstance(node, list):
                for idx, item in enumerate(node):
                    node[idx] = walk(item, f"{path}[{idx}]")
                return node
            if isinstance(node, dict):
                for k in list(node.keys()):
                    node[k] = walk(node[k], f"{path}.{k}" if path else str(k))
                return node
            return node

        walk(cloned, "")
        return matches, cloned

    # ------------------------------------------------------------------
    # Linked Stat Sync Engine (Equipment / Monsters / Characters ONLY)
    # ------------------------------------------------------------------
    @staticmethod
    def sync_domain_for(rel_path: str) -> Optional[str]:
        if rel_path.startswith("equipment/") and rel_path not in (
            "equipment/gear_sets.json",
            "equipment/personal_growth.json",
        ):
            return "equipment"
        if rel_path.startswith("item/") and rel_path != "item/field_recipes.json":
            return "item"
        if rel_path.startswith("monsters/") or rel_path in (
            "coliseum/bosses.json",
            "static/scene/world/story_encounter_resolver.json",
            "static/scene/world/necropolis_undead.json",
            "static/scene/world/necropolis_encounter.json",
            "static/scene/world/necropolis_judgement.json",
            "static/scene/world/fengdu_battle.json",
            "static/data/superboss_omega_shinryu_data.json",
            "static/data/forgotten_optional_monsters.json",
            "static/data/forgotten_final_boss_definition.json",
            "static/data/boss_guide_and_roster_data.json",
            "static/data/boss_campaign_catalog_data.json",
        ):
            return "monster"
        if rel_path in (PARTY_DB_VIRTUAL_REL, "characters/character_roster.json"):
            return "character"
        return None

    @staticmethod
    def compute_linked_sync(
        record: Dict[str, Any],
        anchor_field: str,
        old_anchor_val: float,
        new_anchor_val: float,
        domain: str,
        *,
        include_rewards_or_price: bool = True,
        gentle_speed: bool = True,
        formulas: Optional[Dict[str, Dict[str, List[Dict[str, Any]]]]] = None,
        override_rules: Optional[Sequence[Dict[str, Any]]] = None,
    ) -> List[Tuple[str, Any, Any]]:
        """Computes proportional updates for linked stats via FormulaEngine."""
        if not isinstance(record, dict) or domain not in ("equipment", "item", "monster", "character"):
            return []
        baseline = record
        if DataStore.get_nested_num(record, anchor_field) != old_anchor_val:
            baseline = copy.deepcopy(record)
            DataStore.set_nested_num(baseline, anchor_field, old_anchor_val)
        changes, _errs = FormulaEngine.evaluate_record(
            baseline,
            domain,
            anchor_field,
            float(new_anchor_val),
            formulas=formulas,
            override_rules=override_rules,
            include_rewards_or_price=include_rewards_or_price,
            gentle_speed=gentle_speed,
        )
        return [(fp, ov, nv) for fp, ov, nv, _expr in changes]

    @staticmethod
    def batch_linked_sync(
        rows: List[Dict[str, Any]],
        row_indices: Sequence[int],
        domain: str,
        anchor_field: str,
        mode: str,
        param_val: float,
        *,
        include_rewards_or_price: bool = True,
        gentle_speed: bool = True,
        formulas: Optional[Dict[str, Dict[str, List[Dict[str, Any]]]]] = None,
    ) -> Tuple[List[Tuple[int, str, str, Any, Any]], Callable[[], int]]:
        planned: List[Tuple[int, str, str, Any, Any]] = []
        f_map = formulas if formulas is not None else FormulaEngine.load_formulas()
        for idx in row_indices:
            if idx < 0 or idx >= len(rows):
                continue
            row = rows[idx]
            if not isinstance(row, dict):
                continue
            old_anchor = DataStore.get_nested_num(row, anchor_field)
            if old_anchor is None:
                continue
            if mode in ("mul", "pct") and old_anchor <= 0:
                continue
            label = str(row.get("name") or row.get("title") or row.get("id") or f"#{idx}")
            if mode == "mul":
                new_int = max(1, int(round(float(old_anchor) * param_val)))
            elif mode == "pct":
                new_int = max(1, int(round(float(old_anchor) * (1.0 + param_val / 100.0))))
            elif mode == "add":
                new_int = max(0, int(round(float(old_anchor) + param_val)))
            elif mode == "set":
                new_int = max(0, int(round(param_val)))
            else:
                raise ValueError(f"未知联动模式: {mode}")
            if domain == "character" and anchor_field in ("status.hp", "status.max_hp"):
                new_int = min(65535, max(1, new_int))
            elif domain == "character":
                new_int = min(9999, new_int)

            new_anchor = preserve_num_type(old_anchor, new_int)
            if new_anchor != old_anchor:
                planned.append((idx, label, anchor_field, old_anchor, new_anchor))
            linked = DataStore.compute_linked_sync(
                row,
                anchor_field,
                float(old_anchor),
                float(new_anchor),
                domain,
                include_rewards_or_price=include_rewards_or_price,
                gentle_speed=gentle_speed,
                formulas=f_map,
            )
            for fp, ov, nv in linked:
                planned.append((idx, label, fp, ov, nv))

        def apply_all() -> int:
            for idx, _lbl, fp, _ov, nv in planned:
                DataStore.set_nested_num(rows[idx], fp, nv)
            return len(planned)

        return planned, apply_all
