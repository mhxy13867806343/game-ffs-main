#!/usr/bin/env python3
"""Economy & item acquisition ecology + Story flag dependency graph."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

from PyQt5.QtCore import QPointF, Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_REL


def _cid(raw: Any) -> str:
    if raw is None or isinstance(raw, bool):
        return ""
    if isinstance(raw, float) and raw.is_integer():
        return str(int(raw))
    return str(raw).strip()


class EconomyEcologyWidget(QWidget):
    """Full-game shop/drop/reward acquisition overview and unobtainable detector."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._rows: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🛒 扫描全游戏获取途径")
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部道具与装备", "all")
        self.filter_combo.addItem("🚫 仅看无获取途径（绝版风险）", "unobtainable")
        self.filter_combo.addItem("🛒 仅看商店在售", "shop")
        self.filter_combo.addItem("👾 仅看怪物掉落/偷窃", "drop")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索物品名 / ID / 来源...")
        self.summary_lbl = QLabel("点击「扫描全游戏获取途径」开始分析")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_scan)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels(["类型", "ID", "名称", "买价", "卖价", "商店来源", "怪物掉落/偷窃", "其他途径", "生态状态（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for col, w in ((0, 62), (1, 80), (2, 140), (3, 72), (4, 72), (5, 170), (6, 170), (7, 130)):
            hdr.setSectionResizeMode(col, QHeaderView.Interactive)
            self.table.setColumnWidth(col, w)
        hdr.setSectionResizeMode(8, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.filter_combo.currentIndexChanged.connect(self._refresh_table)
        self.search_edit.textChanged.connect(self._refresh_table)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._rows = []

    def ensure_loaded(self) -> None:
        if not self._rows:
            self.run_scan()

    def _collect_shop_refs(self, obj: Any, source_label: str, out: Dict[str, List[str]]) -> None:
        if isinstance(obj, dict):
            npc_name = str(obj.get("name") or obj.get("title") or source_label)
            for key in ("shop_items", "goods"):
                if isinstance(obj.get(key), list):
                    for entry in obj[key]:
                        eid = _cid(entry.get("item_id") or entry.get("equipment_id") or entry.get("id")) if isinstance(entry, dict) else _cid(entry)
                        if eid:
                            out.setdefault(eid, []).append(npc_name)
            svc = obj.get("service")
            if isinstance(svc, dict):
                for key in ("items", "shop_items", "goods"):
                    if isinstance(svc.get(key), list):
                        for entry in svc[key]:
                            eid = _cid(entry.get("item_id") or entry.get("equipment_id") or entry.get("id")) if isinstance(entry, dict) else _cid(entry)
                            if eid:
                                out.setdefault(eid, []).append(npc_name)
            for k, v in obj.items():
                self._collect_shop_refs(v, f"{source_label}.{k}" if source_label else str(k), out)
        elif isinstance(obj, list):
            for it in obj:
                self._collect_shop_refs(it, source_label, out)

    def run_scan(self) -> None:
        catalog: Dict[str, Dict[str, Any]] = {}
        for kind, rel in (
            ("装备", "equipment/equipment.json"),
            ("独武", "equipment/coliseum_unique_equipment.json"),
            ("道具", "item/item.json"),
        ):
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                for r in rows:
                    rid = _cid(r.get("id"))
                    if not rid:
                        continue
                    catalog[rid] = {
                        "kind": kind,
                        "id": rid,
                        "name": str(r.get("name", rid)),
                        "price": int(r.get("price") or 0),
                        "sell_price": int(r.get("sell_price") or 0),
                        "rel": rel,
                        "shops": [],
                        "drops": [],
                        "others": [],
                    }

        shop_map: Dict[str, List[str]] = {}
        drop_map: Dict[str, List[str]] = {}
        other_map: Dict[str, List[str]] = {}

        for rel in self._store._all_json_rel_paths():
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            if "resident" in rel or "shop" in rel or "merchant" in rel:
                self._collect_shop_refs(data, Path(rel).stem, shop_map)
            if rel.startswith("monsters/"):
                for target in DataStore.find_table_targets(data):
                    rows, _ = DataStore.extract_rows(data, target)
                    for m in rows:
                        mname = str(m.get("name") or m.get("id") or rel)
                        for key in ("drops", "drop_items", "steal"):
                            val = m.get(key)
                            if isinstance(val, list):
                                for entry in val:
                                    eid = _cid(entry.get("item_id") or entry.get("equipment_id") or entry.get("id")) if isinstance(entry, dict) else _cid(entry)
                                    if eid:
                                        drop_map.setdefault(eid, []).append(mname)
            elif any(k in rel for k in ("bounty", "quest", "guild", "academy", "coliseum", "story")):
                raw_txt = str(data)
                for iid in catalog.keys():
                    if len(iid) >= 3 and f"'{iid}'" in raw_txt or f": {iid}" in raw_txt:
                        other_map.setdefault(iid, []).append(Path(rel).stem)

        # Also check DB monster_drop / monster_steal
        db_path = self._store.project_root / PARTY_DB_REL
        if db_path.is_file():
            try:
                con = sqlite3.connect(str(db_path))
                for tbl in ("monster_drop", "monster_steal"):
                    try:
                        for row in con.execute(f"SELECT monster_id, item_id FROM {tbl}"):
                            drop_map.setdefault(_cid(row[1]), []).append(f"DB:{row[0]}")
                    except Exception:
                        pass
                con.close()
            except Exception:
                pass

        self._rows = []
        for iid, entry in catalog.items():
            entry["shops"] = sorted(set(shop_map.get(iid, [])))
            entry["drops"] = sorted(set(drop_map.get(iid, [])))
            entry["others"] = sorted(set(other_map.get(iid, [])))
            self._rows.append(entry)

        total = len(self._rows)
        unob = sum(1 for r in self._rows if not r["shops"] and not r["drops"] and not r["others"])
        shop_cnt = sum(1 for r in self._rows if r["shops"])
        drop_cnt = sum(1 for r in self._rows if r["drops"])
        self.summary_lbl.setText(f"总计 {total} 件  |  🛒 商店 {shop_cnt}  |  👾 掉落 {drop_cnt}  |  🚫 绝版风险 {unob}")
        self._refresh_table()

    def _refresh_table(self) -> None:
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = []
        for r in self._rows:
            is_unob = not r["shops"] and not r["drops"] and not r["others"]
            if mode == "unobtainable" and not is_unob:
                continue
            if mode == "shop" and not r["shops"]:
                continue
            if mode == "drop" and not r["drops"]:
                continue
            blob = f"{r['id']} {r['name']} {' '.join(r['shops'])} {' '.join(r['drops'])}".lower()
            if q and q not in blob:
                continue
            vis.append(r)

        self.table.setRowCount(len(vis))
        for idx, r in enumerate(vis):
            is_unob = not r["shops"] and not r["drops"] and not r["others"]
            status = "🚫 无获取途径" if is_unob else "✅ 正常流通"
            vals = (
                r["kind"],
                r["id"],
                r["name"],
                str(r["price"]),
                str(r["sell_price"]),
                ", ".join(r["shops"][:3]) or "-",
                ", ".join(r["drops"][:3]) or "-",
                ", ".join(r["others"][:3]) or "-",
                status,
            )
            for c, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c == 0:
                    it.setData(Qt.UserRole, (r["rel"], r["id"]))
                if c == 8:
                    it.setForeground(QColor("#fca5a5") if is_unob else QColor("#86efac"))
                self.table.setItem(idx, c, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2:
            self.jump_requested.emit(d[0], d[1])


class FlagGraphCanvas(QWidget):
    """QPainter Bezier dependency graph for story flags (writers -> flags -> readers)."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setMinimumHeight(250)
        self._items: List[Dict[str, Any]] = []

    def set_flags(self, items: List[Dict[str, Any]]) -> None:
        self._items = items[:18]
        self.update()

    def paintEvent(self, _event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        w, h = self.width(), self.height()
        p.fillRect(0, 0, w, h, QColor("#0b1220"))

        p.setFont(QFont("Menlo", 10))
        p.setPen(QColor("#94a3b8"))
        p.drawText(24, 22, "设置源 (Writers)")
        p.drawText(w // 2 - 48, 22, "剧情旗标 (Flags)")
        p.drawText(w - 170, 22, "消费源 (Readers)")

        if not self._items:
            p.drawText(self.rect(), Qt.AlignCenter, "暂无旗标依赖数据")
            return

        n = len(self._items)
        step_y = max(20.0, (h - 52) / max(1, n))
        for i, item in enumerate(self._items):
            y = 40 + i * step_y
            writers = item["writers"]
            readers = item["readers"]
            if not writers and readers:
                col = QColor("#ef4444")
            elif writers and not readers:
                col = QColor("#f59e0b")
            else:
                col = QColor("#22c55e")

            # Draw Bezier links
            p.setPen(QPen(col.darker(120), 1.4))
            if writers:
                path = QPainterPath(QPointF(190, y))
                path.cubicTo(QPointF(w * 0.30, y), QPointF(w * 0.36, y), QPointF(w * 0.44, y))
                p.drawPath(path)
            if readers:
                path2 = QPainterPath(QPointF(w * 0.56, y))
                path2.cubicTo(QPointF(w * 0.66, y), QPointF(w * 0.72, y), QPointF(w - 190, y))
                p.drawPath(path2)

            p.setPen(QColor("#cbd5e1"))
            p.drawText(20, int(y + 4), (writers[0] if writers else "⚠️ 无设置源")[:24])
            p.setPen(col)
            p.drawText(int(w * 0.44), int(y + 4), item["flag"][:24])
            p.setPen(QColor("#cbd5e1"))
            p.drawText(w - 185, int(y + 4), (readers[0] if readers else "⚠️ 无人消费")[:24])


class StoryFlagGraphWidget(QWidget):
    """Story flag & quest dependency analyzer with deadlock detection."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._flags: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🕸 扫描剧情旗标依赖")
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部旗标", "all")
        self.filter_combo.addItem("🔴 仅看死锁风险（有消费无设置）", "deadlock")
        self.filter_combo.addItem("🟡 仅看悬空未用（有设置无消费）", "unused")
        self.filter_combo.addItem("🟢 正常闭环", "ok")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索 Flag 名或章节/NPC...")
        self.summary_lbl = QLabel("点击「扫描剧情旗标依赖」开始分析")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_scan)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        split = QSplitter(Qt.Vertical)
        self.canvas = FlagGraphCanvas()
        split.addWidget(self.canvas)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["状态", "旗标 Flag Key", "设置来源 (Writers)", "消费/依赖来源 (Readers)"])
        hdr = self.table.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.Interactive)
        self.table.setColumnWidth(0, 120)
        hdr.setSectionResizeMode(1, QHeaderView.Interactive)
        self.table.setColumnWidth(1, 210)
        hdr.setSectionResizeMode(2, QHeaderView.Stretch)
        hdr.setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.table)
        split.setSizes([280, 320])
        root.addWidget(split, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.filter_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._flags = []

    def ensure_loaded(self) -> None:
        if not self._flags:
            self.run_scan()

    def _walk_flags(self, obj: Any, rel: str, ctx: str, writers: Dict[str, List[Tuple[str, str]]], readers: Dict[str, List[Tuple[str, str]]]) -> None:
        if isinstance(obj, dict):
            cur_ctx = str(obj.get("id") or obj.get("title") or obj.get("name") or ctx)
            for wk in ("set_flags", "set_flag", "flags"):
                val = obj.get(wk)
                if isinstance(val, dict):
                    for fk in val.keys():
                        writers.setdefault(str(fk), []).append((rel, cur_ctx))
                elif isinstance(val, list):
                    for fk in val:
                        writers.setdefault(str(fk), []).append((rel, cur_ctx))
                elif isinstance(val, str) and val.strip():
                    writers.setdefault(val.strip(), []).append((rel, cur_ctx))
            for rk in ("requires", "require_flag", "story_flag", "gate", "flag_required"):
                val = obj.get(rk)
                if isinstance(val, list):
                    for fk in val:
                        if isinstance(fk, str) and fk.strip():
                            readers.setdefault(fk.strip(), []).append((rel, cur_ctx))
                elif isinstance(val, dict):
                    for fk in val.keys():
                        readers.setdefault(str(fk), []).append((rel, cur_ctx))
                elif isinstance(val, str) and val.strip():
                    readers.setdefault(val.strip(), []).append((rel, cur_ctx))
            for k, v in obj.items():
                self._walk_flags(v, rel, cur_ctx, writers, readers)
        elif isinstance(obj, list):
            for it in obj:
                self._walk_flags(it, rel, ctx, writers, readers)

    def run_scan(self) -> None:
        writers: Dict[str, List[Tuple[str, str]]] = {}
        readers: Dict[str, List[Tuple[str, str]]] = {}
        for rel in self._store._all_json_rel_paths():
            if not any(rel.startswith(p) for p in ("story/", "maps/exploration", "job/", "static/")):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            self._walk_flags(data, rel, Path(rel).stem, writers, readers)

        all_keys = sorted(set(writers.keys()) | set(readers.keys()))
        self._flags = []
        for fk in all_keys:
            w_list = writers.get(fk, [])
            r_list = readers.get(fk, [])
            w_labels = sorted({f"{Path(r).stem}:{c}" for r, c in w_list})
            r_labels = sorted({f"{Path(r).stem}:{c}" for r, c in r_list})
            first_rel = w_list[0][0] if w_list else (r_list[0][0] if r_list else "")
            self._flags.append({
                "flag": fk,
                "writers": w_labels,
                "readers": r_labels,
                "first_rel": first_rel,
                "deadlock": (not w_labels and bool(r_labels)),
                "unused": (bool(w_labels) and not r_labels),
            })

        dl = sum(1 for f in self._flags if f["deadlock"])
        un = sum(1 for f in self._flags if f["unused"])
        self.summary_lbl.setText(f"共 {len(self._flags)} 个旗标  |  🔴 死锁风险 {dl}  |  🟡 悬空未用 {un}")
        self._refresh()

    def _refresh(self) -> None:
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = []
        for f in self._flags:
            if mode == "deadlock" and not f["deadlock"]:
                continue
            if mode == "unused" and not f["unused"]:
                continue
            if mode == "ok" and (f["deadlock"] or f["unused"]):
                continue
            blob = f"{f['flag']} {' '.join(f['writers'])} {' '.join(f['readers'])}".lower()
            if q and q not in blob:
                continue
            vis.append(f)

        self.canvas.set_flags(vis)
        self.table.setRowCount(len(vis))
        for idx, f in enumerate(vis):
            if f["deadlock"]:
                st, col = "🔴 死锁风险", QColor("#fca5a5")
            elif f["unused"]:
                st, col = "🟡 悬空未用", QColor("#fcd34d")
            else:
                st, col = "🟢 正常闭环", QColor("#86efac")
            vals = (st, f["flag"], ", ".join(f["writers"][:4]) or "-", ", ".join(f["readers"][:4]) or "-")
            for c, v in enumerate(vals):
                it = QTableWidgetItem(v)
                if c == 0:
                    it.setForeground(col)
                    it.setData(Qt.UserRole, f["first_rel"])
                self.table.setItem(idx, c, it)

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        rel = it.data(Qt.UserRole)
        if isinstance(rel, str) and rel:
            self.jump_requested.emit(rel, "-")
