#!/usr/bin/env python3
"""Visual pixel-art biome board & batch level tuner for the 28 habitat maps."""

from __future__ import annotations

import copy
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import QSize, Qt, pyqtSignal
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from balance_sandbox import compute_habitat_stat_profile, load_habitat_curve
from data_store import DataStore
from visual_and_search import AssetPreviewResolver


class HabitatBiomeBoardWidget(QWidget):
    """Visual pixel-grid inspector & batch level scaler for maps/habitats/habitat_*.json."""

    jump_requested = pyqtSignal(str, str)
    overlay_updated = pyqtSignal()

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._resolver = AssetPreviewResolver(store.project_root)
        self._curve: Dict[str, Any] = {}
        self._files: List[str] = []
        self._cur_data: Any = None
        self._cur_rel: str = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.map_combo = QComboBox()
        self.band_combo = QComboBox()
        self.band_combo.addItem("全部等级", (0, 999))
        self.band_combo.addItem("Lv.1–30", (1, 30))
        self.band_combo.addItem("Lv.31–60", (31, 60))
        self.band_combo.addItem("Lv.61–100", (61, 100))
        self.band_combo.addItem("Lv.101–200", (101, 200))
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索怪物名 / ID / 驻点...")
        self.sp_delta_lv = QSpinBox()
        self.sp_delta_lv.setRange(-50, 50)
        self.sp_delta_lv.setValue(5)
        self.btn_shift_lv = QPushButton("⚡ 批量调级并热更新")
        self.btn_reload = QPushButton("🔄 刷新")

        bar.addWidget(QLabel("栖息地:"))
        bar.addWidget(self.map_combo)
        bar.addWidget(self.band_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(QLabel("调级 Δ:"))
        bar.addWidget(self.sp_delta_lv)
        bar.addWidget(self.btn_shift_lv)
        bar.addWidget(self.btn_reload)
        root.addLayout(bar)

        self.stat_lbl = QLabel("选择栖息地以加载像素图鉴网格")
        self.stat_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#7dd3fc;")
        root.addWidget(self.stat_lbl)

        self.grid_list = QListWidget()
        self.grid_list.setViewMode(QListWidget.IconMode)
        self.grid_list.setIconSize(QSize(72, 72))
        self.grid_list.setGridSize(QSize(195, 132))
        self.grid_list.setResizeMode(QListWidget.Adjust)
        self.grid_list.setWordWrap(True)
        root.addWidget(self.grid_list, 1)

        self.map_combo.currentIndexChanged.connect(self._on_map_changed)
        self.band_combo.currentIndexChanged.connect(self._refresh_grid)
        self.search_edit.textChanged.connect(self._refresh_grid)
        self.btn_reload.clicked.connect(self.reload_maps)
        self.btn_shift_lv.clicked.connect(self._batch_shift_level)
        self.grid_list.itemDoubleClicked.connect(self._on_card_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._resolver = AssetPreviewResolver(store.project_root)
        self._files = []

    def ensure_loaded(self) -> None:
        if not self._files:
            self.reload_maps()

    def reload_maps(self) -> None:
        self._curve = load_habitat_curve(self._store)
        self._files = sorted(
            r for r in self._store._all_json_rel_paths()
            if r.startswith("maps/habitats/habitat_")
        )
        self.map_combo.blockSignals(True)
        self.map_combo.clear()
        for rel in self._files:
            self.map_combo.addItem(Path(rel).stem, rel)
        self.map_combo.blockSignals(False)
        if self._files:
            self._on_map_changed()

    def _on_map_changed(self) -> None:
        rel = self.map_combo.currentData()
        if not isinstance(rel, str) or not rel:
            return
        self._cur_rel = rel
        try:
            self._cur_data, _ = self._store.read_effective(rel)
        except Exception:
            self._cur_data = {}
        self._refresh_grid()

    def _refresh_grid(self) -> None:
        self.grid_list.clear()
        if not isinstance(self._cur_data, dict):
            return
        lo, hi = self.band_combo.currentData() or (0, 999)
        q = self.search_edit.text().strip().lower()
        views = {v[0]: v[1] for v in self._cur_data.get("views", []) if isinstance(v, list) and len(v) >= 2}

        total = 0
        min_lv, max_lv = 999, 0
        hps: List[int] = []
        bosses = 0

        m_num = re.search(r"habitat_(\d+)", self._cur_rel)
        hab_num = m_num.group(1) if m_num else ""
        views_list = self._cur_data.get("views", []) if isinstance(self._cur_data.get("views"), list) else []

        for p_idx, page in enumerate(self._cur_data.get("pages", [])):
            if not isinstance(page, dict):
                continue
            fallback_lm = views_list[p_idx][1] if p_idx < len(views_list) and isinstance(views_list[p_idx], list) and len(views_list[p_idx]) >= 2 else f"驻点#{p_idx + 1}"
            landmark = views.get(f"view_{hab_num}_{p_idx + 1:02d}", fallback_lm) if hab_num else fallback_lm
            for rec in page.get("enemies", []):
                if not isinstance(rec, dict):
                    continue
                prof = compute_habitat_stat_profile(rec, self._curve)
                st = prof["status"]
                rw = prof["reward"]
                lv = int(st["level"])
                if not (lo <= lv <= hi):
                    continue
                name = str(rec.get("name", ""))
                rid = str(rec.get("id", ""))
                if q and q not in f"{name} {rid} {landmark}".lower():
                    continue

                total += 1
                min_lv = min(min_lv, lv)
                max_lv = max(max_lv, lv)
                hps.append(int(st["hp"]))
                if int(rec.get("tier", 0)) >= 3 or rec.get("role") == "首领":
                    bosses += 1

                if total <= 320:
                    pm = self._resolver.resolve_pixmap(rec, size=72)
                    icon = QIcon(pm) if pm is not None else QIcon()
                    label = f"{name}\nLv.{lv} · HP {st['hp']} · 攻 {st['attack']}\nEXP {rw['exp']} · {rid}"
                    it = QListWidgetItem(icon, label)
                    it.setData(Qt.UserRole, (self._cur_rel, rid))
                    it.setToolTip(f"{name} ({rid})\n{landmark}\nHP:{st['hp']} MP:{st['mp']} 攻:{st['attack']} 防:{st['defense']}")
                    self.grid_list.addItem(it)

        if total == 0:
            self.stat_lbl.setText("当前筛选条件下无怪物")
        else:
            avg_hp = int(sum(hps) / len(hps))
            self.stat_lbl.setText(
                f"{Path(self._cur_rel).stem}：共 {total} 只怪物（展示前 {min(total, 320)} 只）  |  "
                f"等级 Lv.{min_lv}–Lv.{max_lv}  |  均 HP {avg_hp}  |  首领 {bosses} 只（双击卡片跳转编辑）"
            )

    def _batch_shift_level(self) -> None:
        if not isinstance(self._cur_data, dict) or not self._cur_rel:
            return
        delta = self.sp_delta_lv.value()
        if delta == 0:
            return
        if QMessageBox.question(
            self,
            "批量调级",
            f"确定将 {self._cur_rel} 中所有怪物的等级整体 {'+' if delta > 0 else ''}{delta} 级（最低 1 级，最高 200 级）并热更新吗？",
        ) != QMessageBox.Yes:
            return
        updated = copy.deepcopy(self._cur_data)
        cnt = 0
        for page in updated.get("pages", []):
            if not isinstance(page, dict):
                continue
            for rec in page.get("enemies", []):
                if isinstance(rec, dict) and "level" in rec:
                    rec["level"] = max(1, min(200, int(rec["level"]) + delta))
                    cnt += 1
        self._cur_data = updated
        manifest = self._store.save_overlay(self._cur_rel, updated, note=f"群系调级 {delta:+d}")
        self._refresh_grid()
        self.overlay_updated.emit()
        QMessageBox.information(self, "热更新完成", f"已调整 {cnt} 只怪物等级并触发 Rev #{manifest['revision']}")

    def _on_card_dbl_click(self, item: QListWidgetItem) -> None:
        data = item.data(Qt.UserRole)
        if isinstance(data, tuple) and len(data) == 2:
            self.jump_requested.emit(data[0], data[1])
