#!/usr/bin/env python3
"""音频资源试听与缺口扫描台（DevDataStudio 扩展模块，仅限本机）。"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QCheckBox,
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


def scan_audio_inventory(project_root: Path) -> Dict[str, Any]:
    """扫描 assets/audio/、响度校准表与 json/ 引用，返回完整清单与缺口。"""
    audio_dir = project_root / "assets" / "audio"
    files: List[Dict[str, Any]] = []
    disk_res_paths: set[str] = set()
    if audio_dir.exists():
        for p in sorted(audio_dir.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in (".mp3", ".ogg", ".wav"):
                continue
            rel = p.relative_to(project_root).as_posix()
            res_url = f"res://{rel}"
            disk_res_paths.add(res_url)
            parts = rel.split("/")
            cat = parts[2] if len(parts) > 3 else "other"
            files.append({
                "res_path": res_url,
                "name": p.name,
                "category": cat,
                "size_kb": round(p.stat().st_size / 1024.0, 1),
                "calibrated": False,
                "refs": 0,
            })

    # 响度表
    calibrated_paths: set[str] = set()
    lp_path = audio_dir / "sfx_loudness_profile.json"
    if lp_path.exists():
        try:
            lp = json.loads(lp_path.read_text(encoding="utf-8"))
            entries = lp.get("entries", lp)
            if isinstance(entries, dict):
                for k, v in entries.items():
                    key_path = str(v["path"]) if isinstance(v, dict) and v.get("path") else str(k)
                    if not key_path:
                        continue
                    norm_path = key_path if key_path.startswith("res://") else f"res://{key_path}"
                    calibrated_paths.add(norm_path)
        except Exception:
            pass

    # 扫描 json/ 与 exploration_audio.json 中的引用
    ref_counts: Dict[str, int] = {}
    missing_refs: List[str] = []
    json_dir = project_root / "json"
    if json_dir.exists():
        for jp in json_dir.rglob("*.json"):
            try:
                text = jp.read_text(encoding="utf-8")
            except Exception:
                continue
            for token in text.split('"'):
                if token.startswith("res://assets/audio/"):
                    ref_counts[token] = ref_counts.get(token, 0) + 1
                    if token not in disk_res_paths:
                        missing_refs.append(f"{jp.relative_to(project_root)}: {token}")

    for row in files:
        rp = row["res_path"]
        row["calibrated"] = rp in calibrated_paths
        row["refs"] = ref_counts.get(rp, 0)

    return {
        "files": files,
        "total": len(files),
        "calibrated_count": sum(1 for r in files if r["calibrated"]),
        "unreferenced_count": sum(1 for r in files if r["refs"] == 0),
        "missing_refs": missing_refs,
    }


class AudioInspectorWidget(QWidget):
    """DevDataStudio 音频试听与缺口扫描面板（macOS 使用 afplay 试听）。"""

    def __init__(self, store: Any, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.store = store
        self._loaded = False
        self._rows: List[Dict[str, Any]] = []
        self._proc: Optional[subprocess.Popen[bytes]] = None
        self._build_ui()

    def _build_ui(self) -> None:
        lay = QVBoxLayout(self)
        lay.setContentsMargins(8, 8, 8, 8)
        lay.setSpacing(8)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🔍 重新扫描音频与响度")
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText("按文件名 / 分类筛选...")
        self.chk_issues = QCheckBox("仅看未校准或零引用")
        self.btn_play = QPushButton("▶ 试听选中 (afplay)")
        self.btn_stop = QPushButton("⏹ 停止播放")
        self.summary_lbl = QLabel("点击扫描音频资源...")
        bar.addWidget(self.btn_scan)
        bar.addWidget(self.search_box, 1)
        bar.addWidget(self.chk_issues)
        bar.addWidget(self.btn_play)
        bar.addWidget(self.btn_stop)
        bar.addWidget(self.summary_lbl)
        lay.addLayout(bar)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["文件名", "分类", "大小(KB)", "响度校准", "引用次数"])
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        lay.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.refresh)
        self.search_box.textChanged.connect(self._render_table)
        self.chk_issues.toggled.connect(self._render_table)
        self.btn_play.clicked.connect(self._play_selected)
        self.btn_stop.clicked.connect(self.stop_audio)

    def ensure_loaded(self) -> None:
        if not self._loaded:
            self.refresh()

    def refresh(self) -> None:
        self._loaded = True
        report = scan_audio_inventory(self.store.project_root)
        self._rows = report["files"]
        self.summary_lbl.setText(
            f"共 {report['total']} 音轨 | 已校准 {report['calibrated_count']} | 缺失引用 {len(report['missing_refs'])}"
        )
        self._render_table()

    def _render_table(self) -> None:
        q = self.search_box.text().strip().lower()
        only_issues = self.chk_issues.isChecked()
        filtered = []
        for r in self._rows:
            if q and q not in r["name"].lower() and q not in r["category"].lower():
                continue
            if only_issues and r["calibrated"] and r["refs"] > 0:
                continue
            filtered.append(r)

        self.table.setRowCount(len(filtered))
        for i, r in enumerate(filtered):
            it0 = QTableWidgetItem(r["name"])
            it0.setData(Qt.UserRole, r["res_path"])
            it0.setToolTip(r["res_path"])
            it1 = QTableWidgetItem(r["category"])
            it2 = QTableWidgetItem(str(r["size_kb"]))
            it3 = QTableWidgetItem("✔ 已校准" if r["calibrated"] else "—")
            if not r["calibrated"]:
                it3.setForeground(QColor("#f59e0b"))
            it4 = QTableWidgetItem(str(r["refs"]))
            if r["refs"] == 0:
                it4.setForeground(QColor("#9ca3af"))
            for col, item in enumerate((it0, it1, it2, it3, it4)):
                self.table.setItem(i, col, item)

    def _play_selected(self) -> None:
        row = self.table.currentRow()
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        res_path = str(it.data(Qt.UserRole) or "")
        disk_path = self.store.project_root / res_path.replace("res://", "", 1)
        if not disk_path.exists():
            return
        self.stop_audio()
        try:
            self._proc = subprocess.Popen(["afplay", str(disk_path)])
        except Exception:
            self._proc = None

    def stop_audio(self) -> None:
        if self._proc is not None and self._proc.poll() is None:
            try:
                self._proc.terminate()
            except Exception:
                pass
        self._proc = None
