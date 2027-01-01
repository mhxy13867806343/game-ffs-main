#!/usr/bin/env python3
"""Sidequest & guild/tavern bounty reward progression audit table."""

from __future__ import annotations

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

from data_store import DataStore


class QuestRewardAuditWidget(QWidget):
    """Audits sidequests & bounties for reward progression and missing descriptions."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._quests: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("📜 扫描支线与悬赏收益")
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部任务与悬赏", "all")
        self.filter_combo.addItem("⚠️ 仅看缺描述或零收益", "issue")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索任务名 / ID / 奖励 / 来源表...")
        self.summary_lbl = QLabel("点击「扫描支线与悬赏收益」开始巡检")
        bar.addWidget(self.btn_scan)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels(["状态", "ID", "任务/悬赏名称", "阶位/推荐Lv", "金币", "EXP", "物品/附加奖励", "来源表（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 105), (1, 130), (2, 165), (3, 95), (4, 72), (5, 72), (6, 170)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(7, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.filter_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._quests = []

    def ensure_loaded(self) -> None:
        if not self._quests:
            self.run_scan()

    def _collect_from_obj(self, obj: Any, rel: str) -> None:
        if isinstance(obj, dict):
            has_reward = any(k in obj for k in ("reward", "rewards", "gold", "bounty_gold", "reward_gold"))
            title = str(obj.get("title") or obj.get("name") or "")
            rid = str(obj.get("id") or obj.get("quest_id") or obj.get("bounty_id") or "")
            if (has_reward or rid.startswith(("sq", "bounty", "quest"))) and title:
                rw = obj.get("reward") if isinstance(obj.get("reward"), dict) else (obj.get("rewards") if isinstance(obj.get("rewards"), dict) else {})
                gold = int(rw.get("gold") or obj.get("gold") or obj.get("bounty_gold") or obj.get("reward_gold") or 0)
                exp = int(rw.get("exp") or obj.get("exp") or obj.get("reward_exp") or 0)
                items = rw.get("items") or obj.get("reward_items") or obj.get("items") or ""
                if isinstance(items, list):
                    items_txt = ", ".join(str(x) for x in items[:3])
                else:
                    items_txt = str(items)
                desc = str(obj.get("description") or obj.get("desc") or obj.get("summary") or obj.get("rumor") or "").strip()
                tier = str(obj.get("rank") or obj.get("tier") or obj.get("level") or "-")
                issues: List[str] = []
                if not desc:
                    issues.append("缺描述")
                if gold <= 0 and exp <= 0 and not items_txt:
                    issues.append("零收益")
                self._quests.append({
                    "id": rid or "-",
                    "title": title,
                    "tier": tier,
                    "gold": gold,
                    "exp": exp,
                    "items": items_txt or "-",
                    "rel": rel,
                    "issue": " · ".join(issues) if issues else "✅ 正常",
                    "has_issue": bool(issues),
                })
                return
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    self._collect_from_obj(v, rel)
        elif isinstance(obj, list):
            for it in obj:
                if isinstance(it, (dict, list)):
                    self._collect_from_obj(it, rel)

    def run_scan(self) -> None:
        self._quests = []
        for rel in sorted(self._store._all_json_rel_paths()):
            low = rel.lower()
            if not any(k in low for k in ("bounty", "quest", "sq0", "sq1")):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            self._collect_from_obj(data, rel)

        iss_cnt = sum(1 for q in self._quests if q["has_issue"])
        self.summary_lbl.setText(f"共收录 {len(self._quests)} 项支线/悬赏  |  ⚠️ 异常 {iss_cnt} 项")
        self._refresh()

    def _refresh(self) -> None:
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = [
            x for x in self._quests
            if (mode == "all" or x["has_issue"])
            and (not q or q in f"{x['id']} {x['title']} {x['rel']} {x['items']}".lower())
        ]
        self.table.setRowCount(len(vis))
        for r_idx, x in enumerate(vis):
            vals = (x["issue"], x["id"], x["title"], x["tier"], str(x["gold"]), str(x["exp"]), x["items"], x["rel"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(QColor("#fcd34d") if x["has_issue"] else QColor("#86efac"))
                    it.setData(Qt.UserRole, (x["rel"], x["id"]))
                self.table.setItem(r_idx, c_idx, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2:
            self.jump_requested.emit(d[0], d[1])
