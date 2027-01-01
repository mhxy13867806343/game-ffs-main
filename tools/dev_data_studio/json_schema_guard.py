#!/usr/bin/env python3
"""Table-level JSON schema consistency & field-type drift guard."""

from __future__ import annotations

from collections import Counter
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


def _type_tag(val: Any) -> str:
    if isinstance(val, bool):
        return "bool"
    if isinstance(val, (int, float)):
        return "num"
    if isinstance(val, str):
        return "str"
    if isinstance(val, list):
        return "list"
    if isinstance(val, dict):
        return "dict"
    if val is None:
        return "null"
    return type(val).__name__


class JsonSchemaGuardWidget(QWidget):
    """Detects missing common fields and type drift across list tables."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._findings: List[Dict[str, str]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🧬 扫描全表结构一致性")
        self.kind_combo = QComboBox()
        self.kind_combo.addItem("全部结构问题", "all")
        self.kind_combo.addItem("🕳 仅看缺失常见字段", "missing")
        self.kind_combo.addItem("🔀 仅看字段类型漂移", "drift")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("筛选文件 / 字段名 / 记录 ID...")
        self.summary_lbl = QLabel("点击「扫描全表结构一致性」开始巡检")
        bar.addWidget(self.btn_scan)
        bar.addWidget(self.kind_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["问题类型", "文件", "子表", "记录 ID", "字段", "详情（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 120), (1, 210), (2, 110), (3, 105), (4, 120)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.kind_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._findings = []

    def ensure_loaded(self) -> None:
        if not self._findings:
            self.run_scan()

    def run_scan(self) -> None:
        self._findings = []
        for rel in sorted(self._store._all_json_rel_paths()):
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                dict_rows = [r for r in rows if isinstance(r, dict)]
                n = len(dict_rows)
                if n < 3:
                    continue

                key_counts: Counter[str] = Counter()
                type_counts: Dict[str, Counter[str]] = {}
                for r in dict_rows:
                    for k, v in r.items():
                        key_counts[k] += 1
                        type_counts.setdefault(k, Counter())[_type_tag(v)] += 1

                required_keys = [k for k, cnt in key_counts.items() if cnt / n >= 0.85]
                dominant_types: Dict[str, str] = {}
                for k, tc in type_counts.items():
                    top_type, top_cnt = tc.most_common(1)[0]
                    if top_cnt / max(1, key_counts[k]) >= 0.85:
                        dominant_types[k] = top_type

                for idx, r in enumerate(dict_rows):
                    rid = str(r.get("id") or f"#{idx + 1}")
                    if rid.endswith(".0"):
                        rid = rid[:-2]
                    for rk in required_keys:
                        if rk not in r:
                            self._findings.append({
                                "kind": "missing",
                                "kind_lbl": "🕳 缺失常见字段",
                                "rel": rel,
                                "sub": target.label,
                                "id": rid,
                                "field": rk,
                                "detail": f"同表 {key_counts[rk]}/{n} 条均包含 '{rk}'",
                            })
                    for k, v in r.items():
                        exp_t = dominant_types.get(k)
                        if not exp_t:
                            continue
                        cur_t = _type_tag(v)
                        if cur_t != exp_t and cur_t != "null":
                            self._findings.append({
                                "kind": "drift",
                                "kind_lbl": "🔀 类型漂移",
                                "rel": rel,
                                "sub": target.label,
                                "id": rid,
                                "field": k,
                                "detail": f"当前类型为 {cur_t}，同表主流类型为 {exp_t}",
                            })

        m_cnt = sum(1 for f in self._findings if f["kind"] == "missing")
        d_cnt = sum(1 for f in self._findings if f["kind"] == "drift")
        self.summary_lbl.setText(f"共发现 {len(self._findings)} 处结构差异（缺字段 {m_cnt} · 类型漂移 {d_cnt}）")
        self._refresh()

    def _refresh(self) -> None:
        kmode = self.kind_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = [
            f for f in self._findings
            if (kmode == "all" or f["kind"] == kmode)
            and (not q or q in f"{f['rel']} {f['field']} {f['id']} {f['detail']}".lower())
        ]
        self.table.setRowCount(min(600, len(vis)))
        for r_idx, f in enumerate(vis[:600]):
            vals = (f["kind_lbl"], f["rel"], f["sub"], f["id"], f["field"], f["detail"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(QColor("#fcd34d") if f["kind"] == "missing" else QColor("#fca5a5"))
                    it.setData(Qt.UserRole, (f["rel"], f["id"]))
                self.table.setItem(r_idx, c_idx, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2:
            self.jump_requested.emit(d[0], d[1])
