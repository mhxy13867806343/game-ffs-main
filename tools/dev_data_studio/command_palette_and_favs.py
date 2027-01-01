#!/usr/bin/env python3
"""Global Ctrl+Shift+P Command Palette & persisted Favorites / Recent Files."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QVBoxLayout,
)

from data_store import DataStore, PARTY_DB_VIRTUAL_REL, atomic_write_json


class StudioPrefsStore:
    """Persists favorite files and recent history in local/dev_data_studio/ui_prefs.json."""

    def __init__(self, project_root: Path) -> None:
        self._path = project_root / "local" / "dev_data_studio" / "ui_prefs.json"
        self.favorites: List[str] = []
        self.recent_files: List[str] = []
        self.theme_name: str = "deep_space"
        self.font_size: int = 12
        self.load()

    def load(self) -> None:
        if not self._path.is_file():
            return
        try:
            data = json.loads(self._path.read_text("utf-8"))
            if isinstance(data, dict):
                self.favorites = [str(x) for x in data.get("favorites", [])]
                self.recent_files = [str(x) for x in data.get("recent_files", [])]
                self.theme_name = str(data.get("theme_name", "deep_space"))
                self.font_size = int(data.get("font_size", 12))
        except Exception:
            pass

    def save(self) -> None:
        atomic_write_json(
            self._path,
            {
                "favorites": self.favorites[:40],
                "recent_files": self.recent_files[:20],
                "theme_name": self.theme_name,
                "font_size": self.font_size,
            },
        )

    def toggle_favorite(self, rel_path: str) -> bool:
        if rel_path in self.favorites:
            self.favorites.remove(rel_path)
            self.save()
            return False
        self.favorites.insert(0, rel_path)
        self.save()
        return True

    def record_recent(self, rel_path: str) -> None:
        if rel_path in self.recent_files:
            self.recent_files.remove(rel_path)
        self.recent_files.insert(0, rel_path)
        self.recent_files = self.recent_files[:15]
        self.save()


class CommandPaletteDialog(QDialog):
    """Ctrl+Shift+P quick launcher for commands, workspaces, favorites, and files."""

    def __init__(self, entries: List[Tuple[str, Callable[[], None]]], parent=None) -> None:
        super().__init__(parent)
        self._entries = entries
        self._chosen_cb: Optional[Callable[[], None]] = None
        self.setWindowTitle("⌨️ 全局命令面板 (Ctrl+Shift+P)")
        self.resize(680, 460)

        root = QVBoxLayout(self)
        self.query_edit = QLineEdit()
        self.query_edit.setPlaceholderText("输入工作台名称、命令、收藏或 json 文件名，回车立即执行...")
        root.addWidget(self.query_edit)

        self.list_widget = QListWidget()
        root.addWidget(self.list_widget, 1)

        row = QHBoxLayout()
        row.addWidget(QLabel("提示：支持模糊匹配，双击或回车执行"))
        row.addStretch()
        btn_ok = QPushButton("执行")
        btn_cancel = QPushButton("取消")
        row.addWidget(btn_cancel)
        row.addWidget(btn_ok)
        root.addLayout(row)

        self.query_edit.textChanged.connect(self._refresh)
        self.query_edit.returnPressed.connect(self._accept_selected)
        self.list_widget.itemDoubleClicked.connect(lambda _it: self._accept_selected())
        btn_ok.clicked.connect(self._accept_selected)
        btn_cancel.clicked.connect(self.reject)
        self._refresh()

    def _refresh(self) -> None:
        q = self.query_edit.text().strip().lower()
        self.list_widget.clear()
        for label, cb in self._entries:
            if q and q not in label.lower():
                continue
            it = QListWidgetItem(label)
            it.setData(Qt.UserRole, cb)
            self.list_widget.addItem(it)
            if self.list_widget.count() >= 180:
                break
        if self.list_widget.count() > 0:
            self.list_widget.setCurrentRow(0)

    def _accept_selected(self) -> None:
        it = self.list_widget.currentItem()
        if it is None:
            return
        cb = it.data(Qt.UserRole)
        if callable(cb):
            self._chosen_cb = cb
            self.accept()

    def run_chosen(self) -> None:
        if self._chosen_cb is not None:
            self._chosen_cb()
