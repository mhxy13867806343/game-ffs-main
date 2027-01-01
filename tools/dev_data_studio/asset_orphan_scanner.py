#!/usr/bin/env python3
"""Read-only scanner for unreferenced large assets under assets/."""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore


ASSET_EXTS = {".png", ".ogg", ".mp3", ".wav", ".webp", ".jpg", ".jpeg"}
RES_ASSET_RE = re.compile(r"res://assets/[^\"'\s\])},>]+")


def collect_referenced_assets(project_root: Path) -> Tuple[Set[str], Set[str]]:
    """Returns (referenced_rel_paths_lowercase, referenced_stems_lowercase)."""
    ref_paths: Set[str] = set()
    ref_stems: Set[str] = set()
    scan_dirs = ("json", "gdscripts", "scene", "resources")
    exts = {".json", ".gd", ".tscn", ".tres", ".cfg", ".godot"}

    files_to_scan: List[Path] = []
    pg = project_root / "project.godot"
    if pg.is_file():
        files_to_scan.append(pg)
    for sd in scan_dirs:
        d = project_root / sd
        if d.is_dir():
            for p in d.rglob("*"):
                if p.is_file() and p.suffix.lower() in exts:
                    files_to_scan.append(p)

    for p in files_to_scan:
        try:
            txt = p.read_text("utf-8", errors="ignore")
        except Exception:
            continue
        for m in RES_ASSET_RE.findall(txt):
            rel = m[len("res://"):].lower()
            ref_paths.add(rel)
            ref_stems.add(Path(rel).stem.lower())
        # Also catch short stem references in JSON icon/sound/art fields
        if p.suffix.lower() == ".json":
            for tok in re.findall(r'"([A-Za-z0-9_\-/]{3,64})"', txt):
                ref_stems.add(Path(tok).stem.lower())

    return ref_paths, ref_stems


class AssetOrphanScannerWidget(QWidget):
    """Read-only scanner for unreferenced large image/audio files in assets/."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._orphans: List[Dict[str, object]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🧹 扫描孤立大资源（只读）")
        self.type_combo = QComboBox()
        self.type_combo.addItem("全部类型", "all")
        self.type_combo.addItem("🖼 仅图片", "image")
        self.type_combo.addItem("🔊 仅音频", "audio")
        self.sp_min_kb = QSpinBox()
        self.sp_min_kb.setRange(0, 10240)
        self.sp_min_kb.setValue(32)
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("筛选路径关键词...")
        self.btn_export = QPushButton("📤 导出评估 CSV")
        self.summary_lbl = QLabel("点击「扫描孤立大资源」开始只读巡检")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_scan)
        bar.addWidget(self.type_combo)
        bar.addWidget(QLabel("最小 KB:"))
        bar.addWidget(self.sp_min_kb)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.btn_export)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["类型", "大小 (KB)", "扩展名", "资产路径（仅只读报告，不自动删除）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 72), (1, 95), (2, 72)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        root.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.type_combo.currentIndexChanged.connect(self._refresh)
        self.sp_min_kb.valueChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.btn_export.clicked.connect(self._export_csv)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._orphans = []

    def ensure_loaded(self) -> None:
        if not self._orphans:
            self.run_scan()

    def run_scan(self) -> None:
        root = self._store.project_root
        assets_dir = root / "assets"
        if not assets_dir.is_dir():
            return
        ref_paths, ref_stems = collect_referenced_assets(root)

        found: List[Dict[str, object]] = []
        for p in assets_dir.rglob("*"):
            if not p.is_file() or p.suffix.lower() not in ASSET_EXTS:
                continue
            rel = p.relative_to(root).as_posix()
            if rel.lower() in ref_paths or p.stem.lower() in ref_stems:
                continue
            size_kb = p.stat().st_size / 1024.0
            kind = "audio" if p.suffix.lower() in (".ogg", ".mp3", ".wav") else "image"
            found.append({
                "kind": kind,
                "kb": size_kb,
                "ext": p.suffix.lower(),
                "rel": rel,
            })

        found.sort(key=lambda x: float(x["kb"]), reverse=True)
        self._orphans = found
        self._refresh()

    def _refresh(self) -> None:
        kind_filter = self.type_combo.currentData()
        min_kb = self.sp_min_kb.value()
        q = self.search_edit.text().strip().lower()
        vis = [
            x for x in self._orphans
            if float(x["kb"]) >= min_kb
            and (kind_filter == "all" or x["kind"] == kind_filter)
            and (not q or q in str(x["rel"]).lower())
        ]
        total_mb = sum(float(x["kb"]) for x in vis) / 1024.0
        self.summary_lbl.setText(f"疑似孤立 {len(vis)} 个文件  |  合计约 {total_mb:.2f} MB")

        self.table.setRowCount(min(500, len(vis)))
        for r_idx, x in enumerate(vis[:500]):
            k_lbl = "🔊 音频" if x["kind"] == "audio" else "🖼 图片"
            vals = (k_lbl, f"{float(x['kb']):.1f}", str(x["ext"]), str(x["rel"]))
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 1 and float(x["kb"]) >= 256:
                    it.setForeground(QColor("#fcd34d"))
                self.table.setItem(r_idx, c_idx, it)

    def _export_csv(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "导出孤立资源清单", "orphan_assets.csv", "CSV (*.csv)")
        if not path:
            return
        min_kb = self.sp_min_kb.value()
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["kind", "size_kb", "ext", "rel_path"])
            for x in self._orphans:
                if float(x["kb"]) >= min_kb:
                    w.writerow([x["kind"], f"{float(x['kb']):.1f}", x["ext"], x["rel"]])
        QMessageBox.information(self, "导出成功", f"已导出到 {path}")
