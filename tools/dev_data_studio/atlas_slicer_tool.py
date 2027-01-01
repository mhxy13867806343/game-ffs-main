#!/usr/bin/env python3
"""Pixel sprite-sheet grid slicer & art-coordinate picker."""

from __future__ import annotations

import json
from pathlib import Path
from typing import List, Optional

from PyQt5.QtCore import QPoint, QRect, Qt
from PyQt5.QtGui import QColor, QPainter, QPen, QPixmap
from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore


class AtlasCanvas(QWidget):
    """Scrollable sprite-sheet canvas with snap-to-grid selection."""

    def __init__(self, on_rect_selected, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._on_rect_selected = on_rect_selected
        self._pixmap: Optional[QPixmap] = None
        self._zoom = 1
        self._cell_w = 96
        self._cell_h = 96
        self._sel = QRect(0, 0, 96, 96)

    def set_sheet(self, pm: Optional[QPixmap]) -> None:
        self._pixmap = pm
        self._update_size()

    def set_grid(self, cw: int, ch: int, zoom: int) -> None:
        self._cell_w = max(8, cw)
        self._cell_h = max(8, ch)
        self._zoom = max(1, zoom)
        self._sel = QRect(self._sel.x(), self._sel.y(), self._cell_w, self._cell_h)
        self._update_size()

    def _update_size(self) -> None:
        if self._pixmap is None or self._pixmap.isNull():
            self.setMinimumSize(320, 240)
        else:
            self.setMinimumSize(self._pixmap.width() * self._zoom, self._pixmap.height() * self._zoom)
        self.update()

    def paintEvent(self, _event) -> None:
        p = QPainter(self)
        p.fillRect(self.rect(), QColor("#0b1220"))
        if self._pixmap is None or self._pixmap.isNull():
            p.setPen(QColor("#94a3b8"))
            p.drawText(self.rect(), Qt.AlignCenter, "未选择图集")
            return

        sw = self._pixmap.width() * self._zoom
        sh = self._pixmap.height() * self._zoom
        p.drawPixmap(QRect(0, 0, sw, sh), self._pixmap)

        p.setPen(QPen(QColor(148, 163, 184, 70), 1))
        for x in range(0, self._pixmap.width(), self._cell_w):
            p.drawLine(x * self._zoom, 0, x * self._zoom, sh)
        for y in range(0, self._pixmap.height(), self._cell_h):
            p.drawLine(0, y * self._zoom, sw, y * self._zoom)

        p.setPen(QPen(QColor("#facc15"), 2))
        p.drawRect(
            self._sel.x() * self._zoom,
            self._sel.y() * self._zoom,
            self._sel.width() * self._zoom,
            self._sel.height() * self._zoom,
        )

    def mousePressEvent(self, event) -> None:
        if self._pixmap is None or event.button() != Qt.LeftButton:
            return
        px = int(event.pos().x() / self._zoom)
        py = int(event.pos().y() / self._zoom)
        gx = (px // self._cell_w) * self._cell_w
        gy = (py // self._cell_h) * self._cell_h
        self._sel = QRect(gx, gy, self._cell_w, self._cell_h)
        self.update()
        self._on_rect_selected(self._sel)


class AtlasSlicerWidget(QWidget):
    """Sprite-sheet inspector & art coordinate generator."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._sheets: List[Path] = []
        self._cur_pm: Optional[QPixmap] = None
        self._cur_stem = ""
        self._cur_rect = QRect(0, 0, 96, 96)

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("筛选图集文件名（如 idle_96、cave、ruins）...")
        self.sheet_combo = QComboBox()
        self.sp_w = QSpinBox()
        self.sp_w.setRange(8, 512)
        self.sp_w.setValue(96)
        self.sp_h = QSpinBox()
        self.sp_h.setRange(8, 512)
        self.sp_h.setValue(96)
        self.zoom_combo = QComboBox()
        self.zoom_combo.addItem("1x", 1)
        self.zoom_combo.addItem("2x", 2)
        self.zoom_combo.addItem("3x", 3)
        self.btn_reload = QPushButton("🔄 扫描图集")

        bar.addWidget(self.search_edit)
        bar.addWidget(self.sheet_combo, 1)
        bar.addWidget(QLabel("网格宽:"))
        bar.addWidget(self.sp_w)
        bar.addWidget(QLabel("高:"))
        bar.addWidget(self.sp_h)
        bar.addWidget(QLabel("缩放:"))
        bar.addWidget(self.zoom_combo)
        bar.addWidget(self.btn_reload)
        root.addLayout(bar)

        split = QSplitter(Qt.Horizontal)
        self.scroll = QScrollArea()
        self.canvas = AtlasCanvas(self._on_rect_picked)
        self.scroll.setWidget(self.canvas)
        split.addWidget(self.scroll)

        right = QWidget()
        rl = QVBoxLayout(right)
        self.preview_lbl = QLabel()
        self.preview_lbl.setFixedSize(160, 160)
        self.preview_lbl.setAlignment(Qt.AlignCenter)
        self.preview_lbl.setStyleSheet("background:#090d16; border:1px solid #334155; border-radius:8px;")
        self.coord_edit = QLineEdit()
        self.coord_edit.setReadOnly(True)
        self.btn_copy = QPushButton("📋 复制 art 坐标数组")
        self.info_lbl = QLabel("点击左侧图集网格即可自动量取坐标")
        self.info_lbl.setWordWrap(True)
        rl.addWidget(QLabel("✂️ 切片实时预览"))
        rl.addWidget(self.preview_lbl)
        rl.addWidget(QLabel("JSON `art` 坐标："))
        rl.addWidget(self.coord_edit)
        rl.addWidget(self.btn_copy)
        rl.addWidget(self.info_lbl)
        rl.addStretch()
        split.addWidget(right)
        split.setSizes([760, 260])
        root.addWidget(split, 1)

        self.btn_reload.clicked.connect(self.reload_sheets)
        self.search_edit.textChanged.connect(self._filter_sheets)
        self.sheet_combo.currentIndexChanged.connect(self._load_selected_sheet)
        self.sp_w.valueChanged.connect(self._update_grid)
        self.sp_h.valueChanged.connect(self._update_grid)
        self.zoom_combo.currentIndexChanged.connect(self._update_grid)
        self.btn_copy.clicked.connect(self._copy_art)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._sheets = []

    def ensure_loaded(self) -> None:
        if not self._sheets:
            self.reload_sheets()

    def reload_sheets(self) -> None:
        self._sheets = []
        assets_dir = self._store.project_root / "assets"
        for sub in ("maps/habitats", "material", "characters", "ui"):
            d = assets_dir / sub
            if d.is_dir():
                for p in sorted(d.rglob("*.png")):
                    self._sheets.append(p)
                    if len(self._sheets) >= 400:
                        break
        self._filter_sheets()

    def _filter_sheets(self) -> None:
        q = self.search_edit.text().strip().lower()
        self.sheet_combo.blockSignals(True)
        self.sheet_combo.clear()
        for p in self._sheets:
            rel = p.relative_to(self._store.project_root).as_posix()
            if q and q not in rel.lower():
                continue
            self.sheet_combo.addItem(rel, p)
        self.sheet_combo.blockSignals(False)
        if self.sheet_combo.count() > 0:
            self._load_selected_sheet()

    def _load_selected_sheet(self) -> None:
        p = self.sheet_combo.currentData()
        if not isinstance(p, Path) or not p.is_file():
            return
        self._cur_stem = p.stem
        self._cur_pm = QPixmap(str(p))
        if "64" in self._cur_stem:
            self.sp_w.setValue(64)
            self.sp_h.setValue(64)
        elif "96" in self._cur_stem:
            self.sp_w.setValue(96)
            self.sp_h.setValue(96)
        self.canvas.set_sheet(self._cur_pm)
        self._on_rect_picked(QRect(0, 0, self.sp_w.value(), self.sp_h.value()))

    def _update_grid(self) -> None:
        zoom = int(self.zoom_combo.currentData() or 1)
        self.canvas.set_grid(self.sp_w.value(), self.sp_h.value(), zoom)

    def _on_rect_picked(self, rect: QRect) -> None:
        self._cur_rect = rect
        arr = [self._cur_stem, rect.x(), rect.y(), rect.width(), rect.height()]
        self.coord_edit.setText(json.dumps(arr, ensure_ascii=False))
        if self._cur_pm is not None and not self._cur_pm.isNull():
            cropped = self._cur_pm.copy(rect)
            self.preview_lbl.setPixmap(cropped.scaled(148, 148, Qt.KeepAspectRatio, Qt.FastTransformation))
            self.info_lbl.setText(f"图集尺寸：{self._cur_pm.width()}×{self._cur_pm.height()}\n选中区域：x={rect.x()}, y={rect.y()}, w={rect.width()}, h={rect.height()}")

    def _copy_art(self) -> None:
        QApplication.clipboard().setText(self.coord_edit.text())
