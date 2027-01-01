#!/usr/bin/env python3
"""Boss AI actions, phase mechanics, immunities, and 1-click test battle inspector."""

from __future__ import annotations

import json
import sqlite3
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_REL
from dev_bridge import send_dev_command


class BossTimelineInspectorWidget(QWidget):
    """Inspects boss AI actions, resistances, immunities, and triggers test battles."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._bosses: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_reload = QPushButton("👹 扫描全游戏首领")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索首领名 / ID / 技能 / 弱点...")
        self.btn_test_battle = QPushButton("⚔️ 进游戏试打选中首领")
        self.summary_lbl = QLabel("点击「扫描全游戏首领」加载首领机制")
        bar.addWidget(self.btn_reload)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.btn_test_battle)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        split = QSplitter(Qt.Horizontal)
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(["ID", "首领名称", "等级", "HP", "弱点", "AI/技能数", "来源表（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 120), (1, 130), (2, 52), (3, 76), (4, 95), (5, 72)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(6, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.table)

        self.detail_box = QPlainTextEdit()
        self.detail_box.setReadOnly(True)
        self.detail_box.setFont(QFont("Menlo", 11))
        split.addWidget(self.detail_box)
        split.setSizes([640, 380])
        root.addWidget(split, 1)

        self.btn_reload.clicked.connect(self.reload_bosses)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.currentCellChanged.connect(self._on_selected)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)
        self.btn_test_battle.clicked.connect(self._test_battle)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._bosses = []

    def ensure_loaded(self) -> None:
        if not self._bosses:
            self.reload_bosses()

    def reload_bosses(self) -> None:
        self._bosses = []
        db_ai: Dict[str, List[str]] = {}
        db_path = self._store.project_root / PARTY_DB_REL
        if db_path.is_file():
            try:
                con = sqlite3.connect(str(db_path))
                for mid, atype, sid, rate in con.execute("SELECT monster_id, action_type, skill_id, rate FROM monster_ai_action"):
                    db_ai.setdefault(str(mid), []).append(f"{atype}:{sid}({rate}%)")
                con.close()
            except Exception:
                pass

        for rel in sorted(self._store._all_json_rel_paths()):
            if not (rel.startswith("monsters/") or rel == "coliseum/bosses.json"):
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
                    is_boss = (
                        rel == "coliseum/bosses.json"
                        or str(r.get("rank", "")).lower() == "boss"
                        or str(r.get("body_size", "")).lower() == "boss"
                        or str((r.get("base", {}) if isinstance(r.get("base"), dict) else {}).get("category", "")).lower() == "boss"
                    )
                    if not is_boss:
                        continue
                    st = r.get("status", {}) if isinstance(r.get("status"), dict) else {}
                    lvl = int(st.get("level") or r.get("level") or (r.get("base", {}) if isinstance(r.get("base"), dict) else {}).get("level") or 1)
                    hp = int(st.get("max_hp") or st.get("hp") or 0)
                    ai = r.get("ai_actions") or r.get("skills") or r.get("actions") or db_ai.get(str(r.get("id", "")), [])
                    self._bosses.append({
                        "id": str(r.get("id", "")),
                        "name": str(r.get("name", "")),
                        "level": lvl,
                        "hp": hp,
                        "weak": str(r.get("weaknesses") or r.get("weakness") or "-"),
                        "ai_count": len(ai) if isinstance(ai, (list, dict)) else 0,
                        "rel": rel,
                        "raw": r,
                    })

        self._bosses.sort(key=lambda x: x["level"])
        self.summary_lbl.setText(f"共收录 {len(self._bosses)} 名首领")
        self._refresh()

    def _refresh(self) -> None:
        q = self.search_edit.text().strip().lower()
        vis = [b for b in self._bosses if not q or q in f"{b['id']} {b['name']} {b['rel']} {b['weak']}".lower()]
        self.table.setRowCount(len(vis))
        for r_idx, b in enumerate(vis):
            vals = (b["id"], b["name"], f"Lv.{b['level']}", str(b["hp"]), b["weak"][:24], str(b["ai_count"]), b["rel"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setData(Qt.UserRole, b)
                self.table.setItem(r_idx, c_idx, it)
        if vis:
            self.table.selectRow(0)

    def _on_selected(self, row: int, _col: int, _pr: int, _pc: int) -> None:
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        b = it.data(Qt.UserRole)
        if not isinstance(b, dict):
            return
        raw = b["raw"]
        summary = {
            "status": raw.get("status", {}),
            "reward": raw.get("reward", {}),
            "weakness": raw.get("weakness") or raw.get("weaknesses"),
            "resistance": raw.get("resistance") or raw.get("status_immunities"),
            "ai_actions": raw.get("ai_actions") or raw.get("skills") or raw.get("actions"),
            "drops": raw.get("drops") or raw.get("drop_items"),
        }
        self.detail_box.setPlainText(json.dumps(summary, ensure_ascii=False, indent=2))

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        b = it.data(Qt.UserRole)
        if isinstance(b, dict):
            self.jump_requested.emit(b["rel"], b["id"])

    def _test_battle(self) -> None:
        row = self.table.currentRow()
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        b = it.data(Qt.UserRole)
        if not isinstance(b, dict):
            return
        send_dev_command(self._store.project_root, "start_test_battle", {"monster": b["raw"]})
        QMessageBox.information(self, "已发送", f"已通知运行中的 Godot 游戏开打首领：{b['name']}")
