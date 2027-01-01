#!/usr/bin/env python3
"""Job growth, spell learning & 6-axis radar comparison matrix."""

from __future__ import annotations

import math
import sqlite3
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import QPointF, Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QPainter, QPolygonF, QPen
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_REL


RADAR_COLORS = [QColor("#38bdf8"), QColor("#f97316"), QColor("#a78bfa")]
AXES = ["AP成长速度", "职业阶位", "魔法广度", "物理/战技", "辅助/回复", "技能总数"]


class JobRadarCanvas(QWidget):
    """QPainter 6-axis radar chart comparing up to 3 checked jobs."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setMinimumSize(320, 290)
        self._series: List[Dict[str, Any]] = []

    def set_series(self, series: List[Dict[str, Any]]) -> None:
        self._series = series[:3]
        self.update()

    def paintEvent(self, _event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        w, h = self.width(), self.height()
        p.fillRect(0, 0, w, h, QColor("#0b1220"))

        cx, cy = w / 2.0, h / 2.0 + 10
        radius = min(w, h) * 0.34

        # Web rings
        p.setPen(QPen(QColor("#1e293b"), 1))
        for ring in (0.25, 0.5, 0.75, 1.0):
            poly = QPolygonF()
            for i in range(6):
                ang = -math.pi / 2 + i * math.pi / 3
                poly.append(QPointF(cx + math.cos(ang) * radius * ring, cy + math.sin(ang) * radius * ring))
            p.drawPolygon(poly)

        p.setFont(QFont("Menlo", 10))
        for i, label in enumerate(AXES):
            ang = -math.pi / 2 + i * math.pi / 3
            ex = cx + math.cos(ang) * radius
            ey = cy + math.sin(ang) * radius
            p.setPen(QPen(QColor("#334155"), 1))
            p.drawLine(QPointF(cx, cy), QPointF(ex, ey))
            lx = cx + math.cos(ang) * (radius + 24) - 24
            ly = cy + math.sin(ang) * (radius + 16) + 4
            p.setPen(QColor("#cbd5e1"))
            p.drawText(int(lx), int(ly), label)

        # Series polygons
        for s_idx, s in enumerate(self._series):
            col = RADAR_COLORS[s_idx % len(RADAR_COLORS)]
            vals = s["scores"]
            poly = QPolygonF()
            for i in range(6):
                ang = -math.pi / 2 + i * math.pi / 3
                frac = max(0.08, min(1.0, vals[i] / 100.0))
                poly.append(QPointF(cx + math.cos(ang) * radius * frac, cy + math.sin(ang) * radius * frac))
            fill = QColor(col)
            fill.setAlpha(60)
            p.setBrush(fill)
            p.setPen(QPen(col, 2.0))
            p.drawPolygon(poly)
            # Legend
            p.setBrush(col)
            p.drawRect(12, 12 + s_idx * 18, 10, 10)
            p.setPen(QColor("#f8fafc"))
            p.drawText(28, 21 + s_idx * 18, s["name"])


class JobMatrixWidget(QWidget):
    """Horizontal job growth & spell matrix with radar chart."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._jobs: List[Dict[str, Any]] = []
        self._loading = False

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_refresh = QPushButton("🔄 刷新职业矩阵")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索职业名 / 定位 / 魔法...")
        self.sim_lvl_combo = QComboBox()
        for lv in (1, 50, 100, 200):
            self.sim_lvl_combo.addItem(f"裸装对比 Lv.{lv}", lv)
        self.summary_lbl = QLabel("勾选最多 3 个职业加入右侧雷达图对比")
        bar.addWidget(self.btn_refresh)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.sim_lvl_combo)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        split = QSplitter(Qt.Horizontal)
        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels(["对比", "ID", "职业名称", "阶位", "定位", "满级总AP", "魔法/技能数", "模拟战力估算"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 44), (1, 105), (2, 110), (3, 52), (4, 95), (5, 85), (6, 85)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(7, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.table)

        right = QWidget()
        rl = QVBoxLayout(right)
        self.radar = JobRadarCanvas()
        self.detail_box = QPlainTextEdit()
        self.detail_box.setReadOnly(True)
        self.detail_box.setFont(QFont("Menlo", 11))
        rl.addWidget(self.radar, 2)
        rl.addWidget(self.detail_box, 1)
        split.addWidget(right)
        split.setSizes([660, 380])
        root.addWidget(split, 1)

        self.btn_refresh.clicked.connect(self.reload_jobs)
        self.search_edit.textChanged.connect(self._refresh_table)
        self.sim_lvl_combo.currentIndexChanged.connect(self._refresh_table)
        self.table.itemChanged.connect(self._on_check_changed)
        self.table.currentCellChanged.connect(self._on_row_selected)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._jobs = []

    def ensure_loaded(self) -> None:
        if not self._jobs:
            self.reload_jobs()

    def reload_jobs(self) -> None:
        self._jobs = []
        job_magic_map: Dict[str, List[str]] = {}
        db_path = self._store.project_root / PARTY_DB_REL
        if db_path.is_file():
            try:
                con = sqlite3.connect(str(db_path))
                for jid, mid, lv in con.execute("SELECT job_id, magic_id, learn_level FROM job_magic ORDER BY learn_level"):
                    job_magic_map.setdefault(str(jid), []).append(f"{mid}(Lv.{lv})")
                con.close()
            except Exception:
                pass

        # Aggregate real spell catalogs from json/magic/*.json by magic_type
        magic_by_type: Dict[int, List[str]] = {}
        for rel in sorted(self._store._all_json_rel_paths()):
            if not rel.startswith("magic/"):
                continue
            try:
                mdata, _ = self._store.read_effective(rel)
            except Exception:
                continue
            rows = mdata if isinstance(mdata, list) else (mdata.get("magic", []) if isinstance(mdata, dict) else [])
            for mr in rows:
                if not isinstance(mr, dict):
                    continue
                mt = mr.get("magic_type")
                mname = str(mr.get("name") or mr.get("magic_id") or "")
                mlv = int(mr.get("level") or mr.get("learn_level") or 1)
                if isinstance(mt, int) and mname:
                    magic_by_type.setdefault(mt, []).append(f"{mname}(Lv.{mlv})")

        try:
            jdata, _ = self._store.read_effective("job/jobs.json")
        except Exception:
            jdata = {}
        raw_jobs = jdata.get("jobs", []) if isinstance(jdata, dict) else []
        for idx, j in enumerate(raw_jobs):
            if not isinstance(j, dict):
                continue
            jid = str(j.get("id", ""))
            ap_list = j.get("ap_to_next_level", [])
            total_ap = sum(int(x) for x in ap_list if isinstance(x, (int, float))) if isinstance(ap_list, list) else 0
            tier = int(j.get("job_tier") or 1)
            abilities = j.get("abilities", [])
            active_ab = [a for a in abilities if isinstance(a, dict) and a.get("can_use")] if isinstance(abilities, list) else []
            spells = list(job_magic_map.get(jid, []))
            role = str(j.get("role", ""))
            aff = str(j.get("magic_affinity", ""))
            if not spells:
                if "白魔法" in aff or "回复" in role:
                    spells = magic_by_type.get(0, [])[:12]
                elif "黑魔法" in aff or "输出" in aff:
                    spells = magic_by_type.get(1, [])[:12]
                elif "时魔法" in aff:
                    spells = magic_by_type.get(2, [])[:8]
                elif "赤魔法" in aff or "青魔法" in aff or "召唤" in aff:
                    spells = (magic_by_type.get(0, [])[:4] + magic_by_type.get(1, [])[:4])
            max_mag_lv = int(j.get("magic_level") or 0)
            if not spells and max_mag_lv > 0:
                spells = [f"Lv.{max_mag_lv}系法术×{max_mag_lv * 2}"]

            ap_speed = max(25, min(100, 100 - int(total_ap / 160))) if total_ap > 0 else 80
            tier_score = min(100, tier * 32)
            mag_score = min(100, len(spells) * 14 + (35 if "魔法" in str(j.get("ability_summary", "")) else 10))
            phys_score = 88 if any(k in role for k in ("物", "输出", "近战", "游侠", "暗杀", "破甲")) else 42
            sup_score = 90 if any(k in (role + aff) for k in ("回复", "辅助", "护盾", "控制")) else 38
            skill_total = min(100, len(active_ab) * 18 + len(spells) * 10 + 15)

            self._jobs.append({
                "id": jid,
                "name": str(j.get("name_zh") or j.get("name_en") or jid),
                "tier": tier,
                "role": role,
                "aff": aff,
                "total_ap": total_ap,
                "spells": spells,
                "abilities": [str(a.get("display_name", "")) for a in active_ab],
                "desc": str(j.get("description", "")),
                "scores": [ap_speed, tier_score, mag_score, phys_score, sup_score, skill_total],
                "checked": idx < 2,
            })
        self._refresh_table()

    def _refresh_table(self) -> None:
        self._loading = True
        q = self.search_edit.text().strip().lower()
        lv = int(self.sim_lvl_combo.currentData() or 50)
        vis = [
            j for j in self._jobs
            if not q or q in j["name"].lower() or q in j["id"].lower() or q in j["role"].lower()
        ]
        self.table.setRowCount(len(vis))
        for r_idx, j in enumerate(vis):
            est_power = int(round((lv * 18 + j["tier"] * 120) * (1.0 + sum(j["scores"]) / 600.0)))
            chk = QTableWidgetItem()
            chk.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            chk.setCheckState(Qt.Checked if j["checked"] else Qt.Unchecked)
            chk.setData(Qt.UserRole, j)
            self.table.setItem(r_idx, 0, chk)
            vals = (
                j["id"],
                j["name"],
                f"T{j['tier']}",
                j["role"],
                str(j["total_ap"]),
                f"{len(j['spells'])}魔 / {len(j['abilities'])}技",
                f"综合 {est_power}",
            )
            for c, val in enumerate(vals, start=1):
                it = QTableWidgetItem(val)
                it.setFlags(it.flags() & ~Qt.ItemIsEditable)
                self.table.setItem(r_idx, c, it)
        self._loading = False
        self._update_radar()

    def _on_check_changed(self, item: QTableWidgetItem) -> None:
        if self._loading or item.column() != 0:
            return
        j = item.data(Qt.UserRole)
        if isinstance(j, dict):
            j["checked"] = (item.checkState() == Qt.Checked)
            self._update_radar()

    def _update_radar(self) -> None:
        checked = [j for j in self._jobs if j.get("checked")][:3]
        self.radar.set_series(checked)

    def _on_row_selected(self, row: int, _col: int, _pr: int, _pc: int) -> None:
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        j = it.data(Qt.UserRole)
        if not isinstance(j, dict):
            return
        self.detail_box.setPlainText(
            f"职业：{j['name']} ({j['id']})  |  阶位 T{j['tier']}\n"
            f"定位：{j['role']}  |  魔法亲和：{j['aff']}\n"
            f"满级累计 AP：{j['total_ap']}\n"
            f"可用能力：{', '.join(j['abilities']) or '无'}\n"
            f"习得魔法：{', '.join(j['spells']) or '无数据库映射'}\n"
            f"说明：{j['desc']}"
        )

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        j = it.data(Qt.UserRole)
        if isinstance(j, dict):
            self.jump_requested.emit("job/jobs.json", j["id"])
