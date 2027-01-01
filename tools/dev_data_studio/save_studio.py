#!/usr/bin/env python3
"""Debug save editor for user://save_records.json & one-click test save preset generator."""

from __future__ import annotations

import copy
import json
import shutil
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, atomic_write_json


PRESET_CHOICES: List[Tuple[str, str]] = [
    ("lv1_start", "🌱 Lv.1 开局标准档 (1,500 G)"),
    ("lv50_mid_all_jobs", "⚔️ Lv.50 中期全职业档 (50,000 G)"),
    ("lv150_endgame", "🔥 Lv.150 终局高配档 (999,999 G)"),
    ("boss_rush_ready", "👑 Lv.200 满级 Boss 测试档 (9,999,999 G)"),
]


def default_user_save_path() -> Path:
    return Path.home() / "Library" / "Application Support" / "Godot" / "app_userdata" / "罪终幻想之太阳的毁灭" / "save_records.json"


def _scale_stat(base_val: int, level: int, growth: float = 0.14) -> int:
    return max(1, int(round(base_val * (1.0 + max(0, level - 1) * growth))))


def _roundi_gd(val: float) -> int:
    return int(val + 0.5) if val >= 0 else -int(-val + 0.5)


def calc_freelancer_stats(store: DataStore, char_id: str, level: int, party_position: int = 1) -> Dict[str, int]:
    """Exact port of DatabaseManagerGrowth.calculate_freelancer_stat_for_level (Lv.1..255)."""
    consts: Dict[str, Any] = {}
    try:
        d, _ = store.read_effective("static/gdconst/autoload/database_manager_const.json")
        if isinstance(d, dict):
            consts = d
    except Exception:
        pass
    g_consts: Dict[str, Any] = {}
    try:
        d2, _ = store.read_effective("static/autoload/database_manager_growth.json")
        if isinstance(d2, dict):
            g_consts = d2
    except Exception:
        pass

    base_map = {
        "max_hp": int(g_consts.get("initial_base_hp", 41)),
        "max_mp": 15,
        "attack": int(g_consts.get("initial_base_atk", 10)),
        "defense": int(g_consts.get("initial_base_def", 10)),
        "magic_attack": 0,
        "magic_defense": 0,
        "speed": {"nahart": 12, "sera": 10, "aegis": 9, "grave": 8, "sol": 7}.get(char_id, 10),
        "spirit": 10,
    }
    target_map = {
        "max_hp": int(consts.get("FREELANCER_LV255_TARGET_HP", 65535)),
        "max_mp": int(consts.get("FREELANCER_LV255_TARGET_MP", 9999)),
        "attack": int(consts.get("FREELANCER_LV255_TARGET_ATTACK", 9999)),
        "defense": int(consts.get("FREELANCER_LV255_TARGET_DEFENSE", 9999)),
        "magic_attack": int(consts.get("FREELANCER_LV255_TARGET_MAGIC_ATTACK", 9999)),
        "magic_defense": int(consts.get("FREELANCER_LV255_TARGET_MAGIC_DEFENSE", 9999)),
        "speed": 10000 - max(1, min(5, party_position)),
        "spirit": int(consts.get("FREELANCER_LV255_TARGET_SPIRIT", 9999)),
    }
    lv = max(1, int(level))
    out: Dict[str, int] = {}
    for k, base_val in base_map.items():
        if lv <= 1:
            out[k] = base_val
        else:
            t_val = target_map[k]
            early = 10.0 if k == "max_hp" else 2.0
            early_total = early * 254.0
            progress = float(lv - 1) / 254.0
            val = float(base_val) + early * float(lv - 1) + max(0.0, float(t_val - base_val) - early_total) * (progress ** 3.0)
            out[k] = _roundi_gd(val)
    return out


def build_test_save_preset(store: DataStore, preset_id: str, slot_index: int) -> Dict[str, Any]:
    """Builds a full save record compatible with GameStateSave."""
    cfg = {
        "lv1_start": {"level": 1, "gold": 1500, "title": "测试 · Lv.1 开局", "all_jobs": False, "ch_idx": 0},
        "lv50_mid_all_jobs": {"level": 50, "gold": 50000, "title": "测试 · Lv.50 全职业", "all_jobs": True, "ch_idx": 4},
        "lv150_endgame": {"level": 150, "gold": 999999, "title": "测试 · Lv.150 终局", "all_jobs": True, "ch_idx": -1},
        "boss_rush_ready": {"level": 200, "gold": 9999999, "title": "测试 · Lv.200 满配", "all_jobs": True, "ch_idx": -1},
    }.get(preset_id, {"level": 1, "gold": 1500, "title": "测试存档", "all_jobs": False, "ch_idx": 0})

    lvl = int(cfg["level"])
    gold = int(cfg["gold"])
    next_exp = -1 if lvl >= 255 else _roundi_gd(20.0 * (float(lvl) ** 1.5))

    # Party runtime from DB (up to 5 active heroes)
    party_chars = store.read_party_characters_from_db()
    party_runtime: Dict[str, Any] = {}
    party_names: List[str] = []
    for pos, ch in enumerate(party_chars[:5], start=1):
        cid = str(ch.get("id", f"char_{pos}"))
        party_names.append(cid)
        gs = calc_freelancer_stats(store, cid, lvl, party_position=pos)
        mhp = gs["max_hp"]
        mmp = gs["max_mp"]
        party_runtime[cid] = {
            "id": cid,
            "name": str(ch.get("name", cid)),
            "level": lvl,
            "exp": 0,
            "next_exp": next_exp,
            "hp": mhp,
            "max_hp": mhp,
            "mp": mmp,
            "max_mp": mmp,
            "attack": gs["attack"],
            "defense": gs["defense"],
            "magic_attack": gs["magic_attack"],
            "magic_defense": gs["magic_defense"],
            "speed": gs["speed"],
            "spirit": gs["spirit"],
            "job": "freelancer",
        }

    # Jobs & story progress
    unlocked_jobs: List[str] = ["freelancer"]
    try:
        jdata, _ = store.read_effective("job/jobs.json")
        if cfg["all_jobs"] and isinstance(jdata, dict):
            unlocked_jobs = [str(j.get("id", "")) for j in jdata.get("jobs", []) if isinstance(j, dict) and j.get("id")]
    except Exception:
        pass

    chapter_id = "ch01_opening"
    beat_id = "beat_01"
    chapter_title = "序章"
    map_id = ""
    flags: Dict[str, Any] = {}
    try:
        sdata, _ = store.read_effective("story/story.json")
        if isinstance(sdata, dict):
            chapters = sdata.get("chapters", [])
            if isinstance(chapters, list) and chapters:
                c_idx = len(chapters) - 1 if int(cfg["ch_idx"]) < 0 else min(int(cfg["ch_idx"]), len(chapters) - 1)
                ch = chapters[c_idx]
                chapter_id = str(ch.get("id", chapter_id))
                chapter_title = str(ch.get("title", chapter_title))
                beats = ch.get("beats", [])
                if isinstance(beats, list) and beats:
                    beat_id = str(beats[0].get("id", beat_id))
                    map_id = str(beats[0].get("map_id", ""))
            if isinstance(sdata.get("flags"), dict):
                flags = copy.deepcopy(sdata["flags"])
    except Exception:
        pass

    inventory: Dict[str, int] = {"1": 20 if lvl < 50 else 99, "2": 10 if lvl < 50 else 99}
    if lvl >= 50:
        inventory["2001"] = 2

    return {
        "title": cfg["title"],
        "description": f"{chapter_title} · Lv.{lvl} 测试存档",
        "difficulty": "normal",
        "play_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "play_seconds": lvl * 180,
        "scene_path": "res://scene/mapWorld/map_world.tscn",
        "gold": gold,
        "party_runtime": party_runtime,
        "party_names": party_names,
        "inventory": inventory,
        "equipment_presets": {},
        "story_chapter": chapter_title,
        "story_map_id": map_id,
        "pending_story_beat_id": "",
        "story_dialog_shown_beat_id": beat_id,
        "story_skill_points": lvl * 2,
        "story": {
            "current_chapter_id": chapter_id,
            "current_beat_id": beat_id,
            "unlocked_jobs": unlocked_jobs,
            "flags": flags,
        },
        "cave_player_position": [0.0, 0.0],
        "world_player_position": [0.0, 0.0],
        "world_travel_mode": "walk",
    }


class SaveStudioWidget(QWidget):
    """Visual debug save editor + test preset generator with automatic backups."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._save_path = default_user_save_path()
        self._records: List[Dict[str, Any]] = []
        self._raw_container: Any = {"records": []}
        self._cur_slot: int = -1
        self._loading = False
        self._item_names: Dict[str, str] = {}
        self._story_chapters: List[Tuple[str, str, str]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        # Top toolbar
        bar = QHBoxLayout()
        self.source_combo = QComboBox()
        self.source_combo.addItem("💻 本机玩家存档 (user://save_records.json)", "user")
        self.source_combo.addItem("📁 项目内置空档模板 (json/save/save_records.json)", "proj")
        self.btn_reload = QPushButton("🔄 读取存档")
        self.preset_combo = QComboBox()
        for pid, label in PRESET_CHOICES:
            self.preset_combo.addItem(label, pid)
        self.btn_gen_preset = QPushButton("➕ 生成测试档")
        self.btn_save_all = QPushButton("💾 保存全部槽位（自动备份）")
        self.btn_restore_bak = QPushButton("⏪ 恢复最近备份")
        self.btn_del_slot = QPushButton("🗑 删除选中槽")

        bar.addWidget(self.source_combo)
        bar.addWidget(self.btn_reload)
        bar.addWidget(self.preset_combo)
        bar.addWidget(self.btn_gen_preset)
        bar.addWidget(self.btn_save_all)
        bar.addWidget(self.btn_restore_bak)
        bar.addWidget(self.btn_del_slot)
        root.addLayout(bar)

        self.path_lbl = QLabel()
        self.path_lbl.setStyleSheet("color:#94a3b8; font-size:11px;")
        root.addWidget(self.path_lbl)

        split = QSplitter(Qt.Horizontal)
        self.slot_list = QListWidget()
        split.addWidget(self.slot_list)

        self.tabs = QTabWidget()
        # Tab 1: Basic
        t1 = QWidget()
        f1 = QFormLayout(t1)
        self.ed_title = QLineEdit()
        self.ed_desc = QLineEdit()
        self.ed_diff = QLineEdit()
        self.sp_gold = QSpinBox()
        self.sp_gold.setRange(0, 99999999)
        self.sp_sp = QSpinBox()
        self.sp_sp.setRange(0, 99999)
        self.ed_chapter = QLineEdit()
        self.ed_map_id = QLineEdit()
        self.ed_scene = QLineEdit()
        f1.addRow("存档标题:", self.ed_title)
        f1.addRow("描述:", self.ed_desc)
        f1.addRow("难度:", self.ed_diff)
        f1.addRow("金币 Gold:", self.sp_gold)
        f1.addRow("技能点 SP:", self.sp_sp)
        f1.addRow("章节名:", self.ed_chapter)
        f1.addRow("当前 Map ID:", self.ed_map_id)
        f1.addRow("场景路径:", self.ed_scene)
        self.tabs.addTab(t1, "📋 基础与位置")

        # Tab 2: Party
        t2 = QWidget()
        l2 = QVBoxLayout(t2)
        pbar = QHBoxLayout()
        self.btn_full_heal = QPushButton("❤️ 全员满血满蓝")
        self.sp_batch_lv = QSpinBox()
        self.sp_batch_lv.setRange(1, 200)
        self.sp_batch_lv.setValue(50)
        self.btn_set_all_lv = QPushButton("🚀 全员统一设为该等级")
        pbar.addWidget(self.btn_full_heal)
        pbar.addWidget(self.sp_batch_lv)
        pbar.addWidget(self.btn_set_all_lv)
        pbar.addStretch()
        l2.addLayout(pbar)
        self.party_table = QTableWidget(0, 11)
        self.party_table.setHorizontalHeaderLabels(["ID", "名称", "Lv", "HP", "MaxHP", "MP", "MaxMP", "物攻", "物防", "魔攻", "职业"])
        l2.addWidget(self.party_table, 1)
        self.tabs.addTab(t2, "🧙 队伍属性")

        # Tab 3: Inventory
        t3 = QWidget()
        l3 = QVBoxLayout(t3)
        ibar = QHBoxLayout()
        self.inv_add_combo = QComboBox()
        self.inv_add_combo.setEditable(True)
        self.inv_add_qty = QSpinBox()
        self.inv_add_qty.setRange(1, 999)
        self.inv_add_qty.setValue(10)
        self.btn_inv_add = QPushButton("➕ 添加到背包")
        self.btn_inv_del = QPushButton("🗑 移除选中")
        ibar.addWidget(self.inv_add_combo, 1)
        ibar.addWidget(self.inv_add_qty)
        ibar.addWidget(self.btn_inv_add)
        ibar.addWidget(self.btn_inv_del)
        l3.addLayout(ibar)
        self.inv_table = QTableWidget(0, 3)
        self.inv_table.setHorizontalHeaderLabels(["物品/装备 ID", "名称", "数量"])
        self.inv_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        l3.addWidget(self.inv_table, 1)
        self.tabs.addTab(t3, "🎒 背包与道具")

        # Tab 4: Story flags
        t4 = QWidget()
        l4 = QVBoxLayout(t4)
        sbar = QHBoxLayout()
        self.chapter_jump_combo = QComboBox()
        self.btn_apply_chapter = QPushButton("📖 切换到选中章节")
        self.btn_add_flag = QPushButton("🚩 新增旗标")
        sbar.addWidget(self.chapter_jump_combo, 1)
        sbar.addWidget(self.btn_apply_chapter)
        sbar.addWidget(self.btn_add_flag)
        l4.addLayout(sbar)
        self.flag_table = QTableWidget(0, 2)
        self.flag_table.setHorizontalHeaderLabels(["Flag Key", "值 (JSON/文本)"])
        self.flag_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.flag_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        l4.addWidget(self.flag_table, 1)
        self.tabs.addTab(t4, "🕸 剧情与旗标")

        # Tab 5: Raw JSON
        t5 = QWidget()
        l5 = QVBoxLayout(t5)
        self.raw_edit = QPlainTextEdit()
        self.raw_edit.setFont(QFont("Menlo", 11))
        self.btn_apply_raw = QPushButton("✅ 应用单槽 JSON")
        l5.addWidget(self.raw_edit, 1)
        l5.addWidget(self.btn_apply_raw)
        self.tabs.addTab(t5, "🧾 原始 JSON")

        # Tab 6: Read-only SQLite character_base inspector
        t6 = QWidget()
        l6 = QVBoxLayout(t6)
        db_bar = QHBoxLayout()
        self.btn_refresh_db_chars = QPushButton("🔄 刷新运行库 character_base")
        self.db_chars_lbl = QLabel("只读对比 user://game.db（若未生成则回退项目库）")
        db_bar.addWidget(self.btn_refresh_db_chars)
        db_bar.addWidget(self.db_chars_lbl, 1)
        l6.addLayout(db_bar)
        self.db_char_table = QTableWidget(0, 10)
        self.db_char_table.setHorizontalHeaderLabels(["ID", "名称", "Lv", "HP", "MaxHP", "MP", "MaxMP", "物攻", "物防", "魔攻"])
        self.db_char_table.setEditTriggers(QTableWidget.NoEditTriggers)
        l6.addWidget(self.db_char_table, 1)
        self.tabs.addTab(t6, "🗄 运行库角色对照")

        split.addWidget(self.tabs)
        split.setSizes([270, 740])
        root.addWidget(split, 1)

        self.source_combo.currentIndexChanged.connect(self._on_source_changed)
        self.btn_reload.clicked.connect(self.reload_saves)
        self.btn_gen_preset.clicked.connect(self.add_preset_slot)
        self.btn_save_all.clicked.connect(self.save_all_slots)
        self.btn_restore_bak.clicked.connect(self.restore_latest_backup)
        self.btn_del_slot.clicked.connect(self.delete_selected_slot)
        self.slot_list.currentRowChanged.connect(self._on_slot_selected)

        for ed in (self.ed_title, self.ed_desc, self.ed_diff, self.ed_chapter, self.ed_map_id, self.ed_scene):
            ed.textEdited.connect(self._sync_basic_to_record)
        self.sp_gold.valueChanged.connect(self._sync_basic_to_record)
        self.sp_sp.valueChanged.connect(self._sync_basic_to_record)
        self.party_table.itemChanged.connect(self._on_party_cell_changed)
        self.btn_full_heal.clicked.connect(self._heal_party_all)
        self.btn_set_all_lv.clicked.connect(self._set_party_level_all)
        self.inv_table.itemChanged.connect(self._on_inv_cell_changed)
        self.btn_inv_add.clicked.connect(self._add_inv_item)
        self.btn_inv_del.clicked.connect(self._del_inv_item)
        self.flag_table.itemChanged.connect(self._on_flag_cell_changed)
        self.btn_apply_chapter.clicked.connect(self._apply_selected_chapter)
        self.btn_add_flag.clicked.connect(self._add_flag)
        self.btn_apply_raw.clicked.connect(self._apply_raw_slot_json)
        self.btn_refresh_db_chars.clicked.connect(self.refresh_db_characters)

        self._refresh_catalogs()
        self.refresh_db_characters()

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._refresh_catalogs()
        self._on_source_changed()

    def _backup_dir(self) -> Path:
        return self._store.project_root / "local" / "dev_data_studio" / "backups" / "saves"

    def _refresh_catalogs(self) -> None:
        self._item_names.clear()
        self.inv_add_combo.clear()
        for rel in ("item/item.json", "equipment/equipment.json"):
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            if isinstance(data, list):
                for r in data:
                    if isinstance(r, dict) and r.get("id") is not None:
                        rid = str(int(r["id"])) if isinstance(r["id"], float) and r["id"].is_integer() else str(r["id"])
                        name = str(r.get("name", rid))
                        self._item_names[rid] = name
                        self.inv_add_combo.addItem(f"{rid} - {name}", rid)

        self._story_chapters.clear()
        self.chapter_jump_combo.clear()
        try:
            sdata, _ = self._store.read_effective("story/story.json")
            for ch in sdata.get("chapters", []) if isinstance(sdata, dict) else []:
                if isinstance(ch, dict):
                    cid = str(ch.get("id", ""))
                    ctitle = str(ch.get("title", cid))
                    beats = ch.get("beats", [])
                    bid = str(beats[0].get("id", "")) if isinstance(beats, list) and beats else ""
                    self._story_chapters.append((cid, ctitle, bid))
                    self.chapter_jump_combo.addItem(f"{cid} · {ctitle}", (cid, ctitle, bid))
        except Exception:
            pass

    def _on_source_changed(self) -> None:
        if self.source_combo.currentData() == "user":
            self._save_path = default_user_save_path()
        else:
            self._save_path = self._store.project_root / "json" / "save" / "save_records.json"
        self.reload_saves()

    def reload_saves(self) -> None:
        self.path_lbl.setText(f"当前读取路径：{self._save_path}（{'存在' if self._save_path.is_file() else '尚未创建，保存时将自动新建'}）")
        self._records = []
        self._raw_container = {"records": []}
        if self._save_path.is_file():
            try:
                loaded = json.loads(self._save_path.read_text("utf-8"))
                if isinstance(loaded, dict) and isinstance(loaded.get("records"), list):
                    self._raw_container = loaded
                    self._records = loaded["records"]
                elif isinstance(loaded, list):
                    self._raw_container = loaded
                    self._records = loaded
            except Exception as e:
                QMessageBox.warning(self, "读取存档失败", str(e))
        self._refresh_slot_list()

    def _refresh_slot_list(self) -> None:
        self.slot_list.clear()
        for idx, rec in enumerate(self._records):
            title = str(rec.get("title", f"存档 {idx + 1:02d}"))
            gold = int(rec.get("gold") or 0)
            pr = rec.get("party_runtime", {})
            lv = "-"
            if isinstance(pr, dict) and pr:
                first = next(iter(pr.values()))
                if isinstance(first, dict):
                    lv = str(first.get("level", "-"))
            self.slot_list.addItem(f"#{idx + 1:02d} {title}  |  Lv.{lv} · {gold}G")
        if self._records:
            self.slot_list.setCurrentRow(0)
        else:
            self._cur_slot = -1

    def _on_slot_selected(self, row: int) -> None:
        if row < 0 or row >= len(self._records):
            self._cur_slot = -1
            return
        self._cur_slot = row
        self._populate_slot(self._records[row])

    def _populate_slot(self, rec: Dict[str, Any]) -> None:
        self._loading = True
        self.ed_title.setText(str(rec.get("title", "")))
        self.ed_desc.setText(str(rec.get("description", "")))
        self.ed_diff.setText(str(rec.get("difficulty", "normal")))
        self.sp_gold.setValue(max(0, min(99999999, int(rec.get("gold") or 0))))
        self.sp_sp.setValue(max(0, min(99999, int(rec.get("story_skill_points") or 0))))
        self.ed_chapter.setText(str(rec.get("story_chapter", "")))
        self.ed_map_id.setText(str(rec.get("story_map_id", "")))
        self.ed_scene.setText(str(rec.get("scene_path", "")))

        # Party
        pr = rec.get("party_runtime", {})
        members = list(pr.items()) if isinstance(pr, dict) else []
        self.party_table.setRowCount(len(members))
        for r_idx, (cid, m) in enumerate(members):
            if not isinstance(m, dict):
                continue
            vals = (
                str(cid),
                str(m.get("name", cid)),
                str(m.get("level", 1)),
                str(m.get("hp", 1)),
                str(m.get("max_hp", 1)),
                str(m.get("mp", 0)),
                str(m.get("max_mp", 0)),
                str(m.get("attack", 1)),
                str(m.get("defense", 1)),
                str(m.get("magic_attack", 1)),
                str(m.get("job", "freelancer")),
            )
            for c_idx, v in enumerate(vals):
                it = QTableWidgetItem(v)
                if c_idx == 0:
                    it.setFlags(it.flags() & ~Qt.ItemIsEditable)
                self.party_table.setItem(r_idx, c_idx, it)

        # Inventory
        inv = rec.get("inventory", {})
        inv_items = list(inv.items()) if isinstance(inv, dict) else []
        self.inv_table.setRowCount(len(inv_items))
        for r_idx, (iid, qty) in enumerate(inv_items):
            id_it = QTableWidgetItem(str(iid))
            id_it.setFlags(id_it.flags() & ~Qt.ItemIsEditable)
            name_it = QTableWidgetItem(self._item_names.get(str(iid), "未知/自定义"))
            name_it.setFlags(name_it.flags() & ~Qt.ItemIsEditable)
            qty_it = QTableWidgetItem(str(qty))
            self.inv_table.setItem(r_idx, 0, id_it)
            self.inv_table.setItem(r_idx, 1, name_it)
            self.inv_table.setItem(r_idx, 2, qty_it)

        # Flags
        st = rec.get("story", {}) if isinstance(rec.get("story"), dict) else {}
        flags = st.get("flags", {}) if isinstance(st.get("flags"), dict) else {}
        flag_items = sorted(flags.items(), key=lambda x: str(x[0]))
        self.flag_table.setRowCount(len(flag_items))
        for r_idx, (fk, fv) in enumerate(flag_items):
            k_it = QTableWidgetItem(str(fk))
            k_it.setFlags(k_it.flags() & ~Qt.ItemIsEditable)
            v_it = QTableWidgetItem(json.dumps(fv, ensure_ascii=False) if not isinstance(fv, str) else fv)
            self.flag_table.setItem(r_idx, 0, k_it)
            self.flag_table.setItem(r_idx, 1, v_it)

        self.raw_edit.setPlainText(json.dumps(rec, ensure_ascii=False, indent=2))
        self._loading = False

    def _sync_basic_to_record(self) -> None:
        if self._loading or self._cur_slot < 0:
            return
        rec = self._records[self._cur_slot]
        rec["title"] = self.ed_title.text()
        rec["description"] = self.ed_desc.text()
        rec["difficulty"] = self.ed_diff.text()
        rec["gold"] = self.sp_gold.value()
        rec["story_skill_points"] = self.sp_sp.value()
        rec["story_chapter"] = self.ed_chapter.text()
        rec["story_map_id"] = self.ed_map_id.text()
        rec["scene_path"] = self.ed_scene.text()

    def _on_party_cell_changed(self, item: QTableWidgetItem) -> None:
        if self._loading or self._cur_slot < 0:
            return
        rec = self._records[self._cur_slot]
        pr = rec.get("party_runtime", {})
        cid = self.party_table.item(item.row(), 0).text()
        if not isinstance(pr, dict) or cid not in pr:
            return
        col_keys = ["id", "name", "level", "hp", "max_hp", "mp", "max_mp", "attack", "defense", "magic_attack", "job"]
        key = col_keys[item.column()]
        val_txt = item.text().strip()
        if key in ("name", "job"):
            pr[cid][key] = val_txt
        elif key != "id":
            try:
                pr[cid][key] = max(0, int(val_txt))
            except ValueError:
                pass

    def _heal_party_all(self) -> None:
        if self._cur_slot < 0:
            return
        pr = self._records[self._cur_slot].get("party_runtime", {})
        if isinstance(pr, dict):
            for m in pr.values():
                if isinstance(m, dict):
                    m["hp"] = int(m.get("max_hp") or m.get("hp") or 1)
                    m["mp"] = int(m.get("max_mp") or m.get("mp") or 0)
            self._populate_slot(self._records[self._cur_slot])

    def _set_party_level_all(self) -> None:
        if self._cur_slot < 0:
            return
        target_lv = self.sp_batch_lv.value()
        pr = self._records[self._cur_slot].get("party_runtime", {})
        if isinstance(pr, dict):
            for m in pr.values():
                if isinstance(m, dict):
                    m["level"] = target_lv
                    m["max_hp"] = _scale_stat(120, target_lv, 0.28)
                    m["hp"] = m["max_hp"]
                    m["max_mp"] = _scale_stat(30, target_lv, 0.18)
                    m["mp"] = m["max_mp"]
                    m["attack"] = _scale_stat(16, target_lv, 0.18)
                    m["defense"] = _scale_stat(10, target_lv, 0.16)
                    m["magic_attack"] = _scale_stat(14, target_lv, 0.18)
            self._populate_slot(self._records[self._cur_slot])
            self._refresh_slot_list()

    def _on_inv_cell_changed(self, item: QTableWidgetItem) -> None:
        if self._loading or self._cur_slot < 0 or item.column() != 2:
            return
        iid = self.inv_table.item(item.row(), 0).text()
        inv = self._records[self._cur_slot].setdefault("inventory", {})
        try:
            inv[iid] = max(0, int(item.text().strip()))
        except ValueError:
            pass

    def _add_inv_item(self) -> None:
        if self._cur_slot < 0:
            return
        iid = self.inv_add_combo.currentData() or self.inv_add_combo.currentText().split(" - ")[0].strip()
        if not iid:
            return
        inv = self._records[self._cur_slot].setdefault("inventory", {})
        inv[iid] = int(inv.get(iid, 0)) + self.inv_add_qty.value()
        self._populate_slot(self._records[self._cur_slot])

    def _del_inv_item(self) -> None:
        if self._cur_slot < 0:
            return
        row = self.inv_table.currentRow()
        if row < 0:
            return
        iid = self.inv_table.item(row, 0).text()
        inv = self._records[self._cur_slot].get("inventory", {})
        if isinstance(inv, dict) and iid in inv:
            del inv[iid]
            self._populate_slot(self._records[self._cur_slot])

    def _on_flag_cell_changed(self, item: QTableWidgetItem) -> None:
        if self._loading or self._cur_slot < 0 or item.column() != 1:
            return
        fk = self.flag_table.item(item.row(), 0).text()
        st = self._records[self._cur_slot].setdefault("story", {})
        flags = st.setdefault("flags", {})
        raw_txt = item.text().strip()
        try:
            flags[fk] = json.loads(raw_txt)
        except Exception:
            flags[fk] = raw_txt

    def _apply_selected_chapter(self) -> None:
        if self._cur_slot < 0:
            return
        data = self.chapter_jump_combo.currentData()
        if not isinstance(data, tuple):
            return
        cid, ctitle, bid = data
        rec = self._records[self._cur_slot]
        rec["story_chapter"] = ctitle
        st = rec.setdefault("story", {})
        st["current_chapter_id"] = cid
        if bid:
            st["current_beat_id"] = bid
        self._populate_slot(rec)

    def _add_flag(self) -> None:
        if self._cur_slot < 0:
            return
        fk, ok = QInputDialog.getText(self, "新增旗标", "输入 Flag Key:")
        if not ok or not fk.strip():
            return
        st = self._records[self._cur_slot].setdefault("story", {})
        st.setdefault("flags", {})[fk.strip()] = True
        self._populate_slot(self._records[self._cur_slot])

    def _apply_raw_slot_json(self) -> None:
        if self._cur_slot < 0:
            return
        try:
            parsed = json.loads(self.raw_edit.toPlainText())
            if not isinstance(parsed, dict):
                raise ValueError("单槽 JSON 顶层必须是对象")
            self._records[self._cur_slot] = parsed
            self._populate_slot(parsed)
        except Exception as e:
            QMessageBox.warning(self, "JSON 格式错误", str(e))

    def add_preset_slot(self) -> None:
        pid = str(self.preset_combo.currentData())
        rec = build_test_save_preset(self._store, pid, len(self._records))
        self._records.append(rec)
        self._refresh_slot_list()
        self.slot_list.setCurrentRow(len(self._records) - 1)

    def delete_selected_slot(self) -> None:
        if self._cur_slot < 0:
            return
        del self._records[self._cur_slot]
        self._refresh_slot_list()

    def save_all_slots(self) -> None:
        if self._save_path.is_file():
            bdir = self._backup_dir()
            bdir.mkdir(parents=True, exist_ok=True)
            bak = bdir / f"save_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            shutil.copy2(self._save_path, bak)
        if isinstance(self._raw_container, dict):
            self._raw_container["records"] = self._records
            payload = self._raw_container
        else:
            payload = self._records
        atomic_write_json(self._save_path, payload)
        QMessageBox.information(self, "保存成功 ✅", f"已自动备份旧档并写入 {len(self._records)} 个槽位到：\n{self._save_path}")

    def restore_latest_backup(self) -> None:
        bdir = self._backup_dir()
        if not bdir.is_dir():
            QMessageBox.information(self, "提示", "暂无存档备份记录。")
            return
        baks = sorted(bdir.glob("save_*.json"), reverse=True)
        if not baks:
            QMessageBox.information(self, "提示", "暂无存档备份记录。")
            return
        latest = baks[0]
        if QMessageBox.question(self, "恢复备份", f"确定用最近备份还原吗？\n{latest.name}") != QMessageBox.Yes:
            return
        self._save_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(latest, self._save_path)
        self.reload_saves()
        QMessageBox.information(self, "已还原", f"已恢复自 {latest.name}")

    def refresh_db_characters(self) -> None:
        user_db = default_user_save_path().parent / "game.db"
        proj_db = self._store.project_root / "db" / "database" / "game.db"
        db_path = user_db if user_db.is_file() else proj_db
        if not db_path.is_file():
            self.db_chars_lbl.setText("未找到 game.db")
            self.db_char_table.setRowCount(0)
            return
        try:
            con = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True, timeout=2.0)
            rows = con.execute(
                "SELECT id, name, level, hp, max_hp, mp, max_mp, attack, defense, magic_attack FROM character_base ORDER BY id"
            ).fetchall()
            con.close()
            self.db_char_table.setRowCount(len(rows))
            for r_idx, row in enumerate(rows):
                for c_idx, val in enumerate(row):
                    self.db_char_table.setItem(r_idx, c_idx, QTableWidgetItem("" if val is None else str(val)))
            self.db_chars_lbl.setText(f"✅ 只读加载 {len(rows)} 名角色（来源：{db_path.name}）")
        except Exception as e:
            self.db_chars_lbl.setText(f"⚠️ 读取失败：{e}")
