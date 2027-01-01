#!/usr/bin/env python3
"""Side-by-side Hero Gear Loadout A vs B stats, cost & resistance comparator."""

from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore


SLOT_DEFS: List[Tuple[str, str]] = [
    ("weapon", "⚔️ 武器"),
    ("shield", "🛡 盾牌"),
    ("head", "👑 头部"),
    ("armor", "🥋 身体防具"),
    ("accessory", "💍 饰品"),
]

STAT_KEYS: List[Tuple[str, str]] = [
    ("max_hp", "最大 HP"),
    ("max_mp", "最大 MP"),
    ("attack", "物攻 Attack"),
    ("defense", "物防 Defense"),
    ("magic_attack", "魔攻 M.Atk"),
    ("magic_defense", "魔防 M.Def"),
    ("speed", "速度 Speed"),
    ("spirit", "精神 Spirit"),
]


class GearLoadoutBuilderWidget(QWidget):
    """Compares two hero + 5-slot equipment loadouts (Stats, Resistances, Cost)."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._heroes: List[Dict[str, Any]] = []
        self._gear_by_slot: Dict[str, List[Dict[str, Any]]] = {k: [] for k, _ in SLOT_DEFS}

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        top_bar = QHBoxLayout()
        self.btn_reload = QPushButton("🔄 重新加载角色与装备库")
        self.hero_combo = QComboBox()
        self.summary_lbl = QLabel("选择角色并搭配左右两套装备方案进行对比")
        top_bar.addWidget(self.btn_reload)
        top_bar.addWidget(QLabel("基准角色:"))
        top_bar.addWidget(self.hero_combo)
        top_bar.addWidget(self.summary_lbl, 1)
        root.addLayout(top_bar)

        pick_row = QHBoxLayout()
        self.combos_a: Dict[str, QComboBox] = {}
        self.combos_b: Dict[str, QComboBox] = {}

        for title, target_map in (("方案 A（基准配装）", self.combos_a), ("方案 B（对比配装）", self.combos_b)):
            box = QGroupBox(title)
            form = QFormLayout(box)
            for slot_key, slot_lbl in SLOT_DEFS:
                cb = QComboBox()
                cb.currentIndexChanged.connect(self._recalc)
                target_map[slot_key] = cb
                form.addRow(slot_lbl, cb)
            pick_row.addWidget(box, 1)
        root.addLayout(pick_row)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["属性 / 词条", "方案 A", "方案 B", "差值 (B - A)"])
        hdr = self.table.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.Stretch)
        for c in (1, 2, 3):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, 180)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        root.addWidget(self.table, 1)

        self.btn_reload.clicked.connect(self.reload_catalogs)
        self.hero_combo.currentIndexChanged.connect(self._recalc)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._heroes = []

    def ensure_loaded(self) -> None:
        if not self._heroes:
            self.reload_catalogs()

    def reload_catalogs(self) -> None:
        self._heroes = self._store.read_party_characters_from_db()
        self.hero_combo.blockSignals(True)
        self.hero_combo.clear()
        for idx, h in enumerate(self._heroes):
            self.hero_combo.addItem(f"{h.get('name', h.get('id', '英雄'))} (Lv.{h.get('level', 1)})", idx)
        self.hero_combo.blockSignals(False)

        self._gear_by_slot = {k: [] for k, _ in SLOT_DEFS}
        for rel in ("equipment/equipment.json", "equipment/coliseum_unique_equipment.json"):
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                for eq in rows:
                    if not isinstance(eq, dict):
                        continue
                    etype = str(eq.get("equip_type") or "accessory")
                    if etype not in self._gear_by_slot:
                        etype = "accessory"
                    self._gear_by_slot[etype].append(eq)

        for combos in (self.combos_a, self.combos_b):
            for slot_key, cb in combos.items():
                cb.blockSignals(True)
                cb.clear()
                cb.addItem("（无装备）", None)
                for eq in self._gear_by_slot[slot_key][:250]:
                    cb.addItem(f"{eq.get('name', eq.get('id', ''))} ({int(eq.get('price') or 0)}G)", eq)
                cb.blockSignals(False)
        self._recalc()

    def _compute_loadout(self, hero: Dict[str, Any], combos: Dict[str, QComboBox]) -> Dict[str, Any]:
        st = hero.get("status", {}) if isinstance(hero.get("status"), dict) else {}
        totals: Dict[str, int] = {}
        for k, _ in STAT_KEYS:
            totals[k] = int(st.get(k) or hero.get(k) or 0)
        total_price = 0
        effects: List[str] = []
        res_items: List[str] = []

        for cb in combos.values():
            eq = cb.currentData()
            if not isinstance(eq, dict):
                continue
            total_price += int(eq.get("price") or 0)
            eq_st = eq.get("status", {}) if isinstance(eq.get("status"), dict) else {}
            for k, _ in STAT_KEYS:
                totals[k] += int(eq_st.get(k) or 0)
            totals["attack"] += int(eq.get("atk") or 0)
            totals["defense"] += int(eq.get("defense") or 0)
            totals["magic_defense"] += int(eq.get("magic_defense") or 0)
            totals["magic_attack"] += int(eq.get("magic_power") or 0)
            for ef in eq.get("equipment_effects", []) if isinstance(eq.get("equipment_effects"), list) else []:
                effects.append(str(ef))
            res = eq.get("resistance")
            if isinstance(res, dict) and res:
                for rk, rv in res.items():
                    res_items.append(f"{rk}:{rv}")

        return {
            "stats": totals,
            "price": total_price,
            "effects": ", ".join(sorted(set(effects))) or "无",
            "resistance": ", ".join(res_items) or "无",
        }

    def _recalc(self) -> None:
        h_idx = self.hero_combo.currentData()
        hero = self._heroes[h_idx] if isinstance(h_idx, int) and 0 <= h_idx < len(self._heroes) else {}
        la = self._compute_loadout(hero, self.combos_a)
        lb = self._compute_loadout(hero, self.combos_b)

        rows: List[Tuple[str, str, str, str, Optional[int]]] = []
        for k, label in STAT_KEYS:
            va = la["stats"][k]
            vb = lb["stats"][k]
            diff = vb - va
            rows.append((label, str(va), str(vb), f"{diff:+d}" if diff != 0 else "0", diff))
        pdiff = lb["price"] - la["price"]
        rows.append(("总购置造价 (G)", str(la["price"]), str(lb["price"]), f"{pdiff:+d} G" if pdiff != 0 else "0", None))
        rows.append(("元素/异常抗性", la["resistance"], lb["resistance"], "-", None))
        rows.append(("附带装备特效", la["effects"], lb["effects"], "-", None))

        self.table.setRowCount(len(rows))
        for r_idx, (lbl, va, vb, dtxt, dval) in enumerate(rows):
            for c_idx, val in enumerate((lbl, va, vb, dtxt)):
                it = QTableWidgetItem(val)
                if c_idx == 3 and dval is not None and dval != 0:
                    it.setForeground(QColor("#86efac") if dval > 0 else QColor("#fca5a5"))
                self.table.setItem(r_idx, c_idx, it)
