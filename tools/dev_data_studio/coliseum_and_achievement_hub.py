#!/usr/bin/env python3
"""Coliseum, encyclopedia, and medal/achievement coverage inspector."""

from __future__ import annotations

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

from data_store import DataStore


class ColiseumAndAchievementHubWidget(QWidget):
    """Inspects coliseum, encyclopedia, and medal/achievement JSON coverage."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._entries: List[Dict[str, str]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🏆 扫描斗技场与图鉴/勋章")
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部条目", "all")
        self.filter_combo.addItem("⚠️ 仅看缺描述或图标", "issue")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索名称 / ID / 模块 / 文件...")
        self.summary_lbl = QLabel("点击「扫描斗技场与图鉴/勋章」开始巡检")
        bar.addWidget(self.btn_scan)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(["状态", "模块", "ID", "名称/标题", "描述", "美术/图标", "来源表（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 95), (1, 95), (2, 130), (3, 175), (4, 82), (5, 95)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(6, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.filter_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._entries = []

    def ensure_loaded(self) -> None:
        if not self._entries:
            self.run_scan()

    def run_scan(self) -> None:
        self._entries = []
        for rel in sorted(self._store._all_json_rel_paths()):
            low = rel.lower()
            if not any(k in low for k in ("coliseum/", "encyclopedia/", "medal", "achievement", "trophy", "abyss")):
                continue
            mod = "斗技场" if "coliseum" in low or "abyss" in low else ("图鉴目录" if "encyclopedia" in low else "勋章荣耀")
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                for idx, r in enumerate(rows):
                    if not isinstance(r, dict):
                        continue
                    rid = str(r.get("id") or r.get("floor") or f"#{idx + 1}")
                    name = str(r.get("name") or r.get("title") or r.get("label") or rid)
                    desc = str(r.get("description") or r.get("desc") or r.get("summary") or r.get("note") or "").strip()
                    art = ""
                    for k in ("icon", "texture_path", "portrait", "sprite"):
                        if isinstance(r.get(k), str) and r[k].strip():
                            art = r[k].strip()
                            break
                    if not art and isinstance(r.get("visual"), dict):
                        art = str(r["visual"].get("texture_path") or "")
                    has_issue = (not desc) or (not art and mod != "图鉴目录")
                    self._entries.append({
                        "status": "⚠️ 待补全" if has_issue else "✅ 完整",
                        "issue": "1" if has_issue else "0",
                        "mod": mod,
                        "id": rid,
                        "name": name,
                        "desc_st": "✅" if desc else "❌ 缺",
                        "art_st": "✅" if art else "❌ 缺",
                        "rel": rel,
                    })

        iss_cnt = sum(1 for e in self._entries if e["issue"] == "1")
        self.summary_lbl.setText(f"共收录 {len(self._entries)} 条  |  ⚠️ 待补全 {iss_cnt} 条")
        self._refresh()

    def _refresh(self) -> None:
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = [
            e for e in self._entries
            if (mode == "all" or e["issue"] == "1")
            and (not q or q in f"{e['mod']} {e['id']} {e['name']} {e['rel']}".lower())
        ]
        self.table.setRowCount(len(vis))
        for r_idx, e in enumerate(vis):
            vals = (e["status"], e["mod"], e["id"], e["name"], e["desc_st"], e["art_st"], e["rel"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(QColor("#fcd34d") if e["issue"] == "1" else QColor("#86efac"))
                    it.setData(Qt.UserRole, (e["rel"], e["id"]))
                self.table.setItem(r_idx, c_idx, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2:
            self.jump_requested.emit(d[0], d[1])
