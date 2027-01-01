#!/usr/bin/env python3
"""Spell & skill MP cost-efficiency ladder across json/magic/*.json and game.db."""

from __future__ import annotations

import sqlite3
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_REL


class MagicEfficiencyLadderWidget(QWidget):
    """Ranks all spells by Power/MP ratio and highlights balance outliers."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._spells: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_reload = QPushButton("✨ 刷新法术天梯")
        self.elem_combo = QComboBox()
        self.elem_combo.addItem("全部属性", "all")
        self.flag_combo = QComboBox()
        self.flag_combo.addItem("全部评级", "all")
        self.flag_combo.addItem("🔥 仅看超模 (>1.8x中位)", "op")
        self.flag_combo.addItem("🧊 仅看偏弱 (<0.45x中位)", "weak")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索法术名 / ID / 来源表...")
        self.summary_lbl = QLabel("点击「刷新法术天梯」分析 MP 性价比")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_reload)
        bar.addWidget(self.elem_combo)
        bar.addWidget(self.flag_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels([
            "评级", "ID", "法术名称", "属性", "MP消耗", "威力/效果", "Power/MP", "群攻", "来源表（双击跳转）"
        ])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 95), (1, 120), (2, 140), (3, 72), (4, 72), (5, 82), (6, 86), (7, 56)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(8, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        self.btn_reload.clicked.connect(self.reload_spells)
        self.elem_combo.currentIndexChanged.connect(self._refresh)
        self.flag_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._spells = []

    def ensure_loaded(self) -> None:
        if not self._spells:
            self.reload_spells()

    def reload_spells(self) -> None:
        self._spells = []
        seen_ids = set()

        for rel in sorted(self._store._all_json_rel_paths()):
            if not rel.startswith("magic/"):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                for r in rows:
                    if not isinstance(r, dict) or not r.get("name"):
                        continue
                    sid = str(r.get("id", ""))
                    mp = int(r.get("mp_cost") or 0)
                    pwr = float(r.get("power") or r.get("effect_value") or 0)
                    ratio = (pwr / mp) if mp > 0 else pwr
                    elem = str(r.get("element") or "none") or "none"
                    aoe = "是" if (r.get("can_multi") or "all" in str(r.get("target", ""))) else "单"
                    seen_ids.add(sid)
                    self._spells.append({
                        "id": sid,
                        "name": str(r.get("name", "")),
                        "elem": elem,
                        "mp": mp,
                        "power": int(round(pwr)),
                        "ratio": ratio,
                        "aoe": aoe,
                        "rel": rel,
                    })

        db_path = self._store.project_root / PARTY_DB_REL
        if db_path.is_file():
            try:
                con = sqlite3.connect(str(db_path))
                for sid, name, mp, pwr, elem, can_multi in con.execute(
                    "SELECT id, name, mp_cost, power, element, can_multi FROM magic"
                ):
                    sid_s = str(sid)
                    if sid_s in seen_ids:
                        continue
                    mp_i = int(mp or 0)
                    pwr_f = float(pwr or 0)
                    ratio = (pwr_f / mp_i) if mp_i > 0 else pwr_f
                    self._spells.append({
                        "id": sid_s,
                        "name": str(name or sid_s),
                        "elem": str(elem or "none") or "none",
                        "mp": mp_i,
                        "power": int(round(pwr_f)),
                        "ratio": ratio,
                        "aoe": "是" if can_multi else "单",
                        "rel": PARTY_DB_REL,
                    })
                con.close()
            except Exception:
                pass

        ratios = [s["ratio"] for s in self._spells if s["ratio"] > 0]
        med = statistics.median(ratios) if ratios else 1.0
        for s in self._spells:
            if s["ratio"] <= 0:
                s["tier_flag"] = "util"
                s["tier_lbl"] = "🛠 功能/状态"
            elif s["ratio"] > med * 1.8:
                s["tier_flag"] = "op"
                s["tier_lbl"] = "🔥 超模高性价比"
            elif s["ratio"] < med * 0.45:
                s["tier_flag"] = "weak"
                s["tier_lbl"] = "🧊 偏弱待调"
            else:
                s["tier_flag"] = "ok"
                s["tier_lbl"] = "✅ 均衡"

        self._spells.sort(key=lambda x: x["ratio"], reverse=True)

        elems = sorted({s["elem"] for s in self._spells})
        self.elem_combo.blockSignals(True)
        self.elem_combo.clear()
        self.elem_combo.addItem("全部属性", "all")
        for el in elems:
            self.elem_combo.addItem(el, el)
        self.elem_combo.blockSignals(False)

        op_cnt = sum(1 for s in self._spells if s["tier_flag"] == "op")
        wk_cnt = sum(1 for s in self._spells if s["tier_flag"] == "weak")
        self.summary_lbl.setText(f"共 {len(self._spells)} 门法术 · 中位 Power/MP={med:.2f} · 🔥超模 {op_cnt} · 🧊偏弱 {wk_cnt}")
        self._refresh()

    def _refresh(self) -> None:
        el = self.elem_combo.currentData()
        fl = self.flag_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = [
            s for s in self._spells
            if (el == "all" or s["elem"] == el)
            and (fl == "all" or s["tier_flag"] == fl)
            and (not q or q in f"{s['id']} {s['name']} {s['rel']} {s['elem']}".lower())
        ]
        self.table.setRowCount(len(vis))
        col_map = {
            "op": QColor("#fca5a5"),
            "weak": QColor("#93c5fd"),
            "ok": QColor("#86efac"),
            "util": QColor("#cbd5e1"),
        }
        for r_idx, s in enumerate(vis):
            vals = (
                s["tier_lbl"],
                s["id"],
                s["name"],
                s["elem"],
                str(s["mp"]),
                str(s["power"]),
                f"{s['ratio']:.2f}",
                s["aoe"],
                s["rel"],
            )
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(col_map.get(s["tier_flag"], QColor("#e2e8f0")))
                    it.setData(Qt.UserRole, (s["rel"], s["id"]))
                self.table.setItem(r_idx, c_idx, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2 and d[0].startswith("magic/"):
            self.jump_requested.emit(d[0], d[1])
