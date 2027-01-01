#!/usr/bin/env python3
"""Read-only SQLite game.db schema browser and SELECT query console."""

from __future__ import annotations

import csv
import re
import sqlite3
from pathlib import Path
from typing import List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_REL


READONLY_SQL_RE = re.compile(r"^\s*(SELECT|PRAGMA|EXPLAIN|WITH)\b", re.IGNORECASE)
FORBIDDEN_SQL_RE = re.compile(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|REPLACE|ATTACH|DETACH|VACUUM)\b", re.IGNORECASE)


def is_safe_readonly_sql(sql: str) -> Tuple[bool, str]:
    s = sql.strip().rstrip(";")
    if not s:
        return False, "SQL 不能为空"
    if ";" in s:
        return False, "每次仅允许执行单条只读查询"
    if not READONLY_SQL_RE.match(s) or FORBIDDEN_SQL_RE.search(s):
        return False, "仅允许 SELECT / PRAGMA / EXPLAIN / WITH 只读语句"
    return True, ""


class SqliteInspectorWidget(QWidget):
    """Read-only SQLite game.db schema & query console."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._db_path: Optional[Path] = None
        self._last_headers: List[str] = []
        self._last_rows: List[Tuple[object, ...]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.db_combo = QComboBox()
        self.db_combo.addItem("📁 项目内置库 (db/database/game.db)", "proj")
        self.db_combo.addItem("💻 本机运行期库 (user://game.db)", "user")
        self.btn_refresh = QPushButton("🔄 刷新表结构")
        self.btn_run_sql = QPushButton("▶ 执行只读查询")
        self.btn_export_csv = QPushButton("📤 导出结果 CSV")
        self.status_lbl = QLabel("只读模式 (?mode=ro)")
        bar.addWidget(self.db_combo)
        bar.addWidget(self.btn_refresh)
        bar.addWidget(self.btn_run_sql)
        bar.addWidget(self.btn_export_csv)
        bar.addWidget(self.status_lbl, 1)
        root.addLayout(bar)

        split = QSplitter(Qt.Horizontal)
        self.table_list = QListWidget()
        split.addWidget(self.table_list)

        right_split = QSplitter(Qt.Vertical)
        self.sql_edit = QPlainTextEdit("SELECT * FROM character_base LIMIT 50;")
        self.sql_edit.setFont(QFont("Menlo", 11))
        self.sql_edit.setMaximumHeight(110)
        self.result_table = QTableWidget(0, 0)
        self.result_table.setEditTriggers(QTableWidget.NoEditTriggers)
        right_split.addWidget(self.sql_edit)
        right_split.addWidget(self.result_table)
        right_split.setSizes([110, 480])
        split.addWidget(right_split)
        split.setSizes([240, 780])
        root.addWidget(split, 1)

        self.db_combo.currentIndexChanged.connect(self.reload_tables)
        self.btn_refresh.clicked.connect(self.reload_tables)
        self.table_list.currentItemChanged.connect(self._on_table_selected)
        self.btn_run_sql.clicked.connect(self.run_query)
        self.btn_export_csv.clicked.connect(self._export_csv)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._db_path = None

    def ensure_loaded(self) -> None:
        if self._db_path is None:
            self.reload_tables()

    def _resolve_db_path(self) -> Path:
        if self.db_combo.currentData() == "user":
            return Path.home() / "Library" / "Application Support" / "Godot" / "app_userdata" / "罪终幻想之太阳的毁灭" / "game.db"
        return self._store.project_root / PARTY_DB_REL

    def _connect_ro(self) -> sqlite3.Connection:
        p = self._resolve_db_path()
        self._db_path = p
        if not p.is_file():
            raise FileNotFoundError(f"数据库不存在：{p}")
        return sqlite3.connect(f"file:{p.as_posix()}?mode=ro", uri=True, timeout=2.0)

    def reload_tables(self) -> None:
        self.table_list.clear()
        try:
            con = self._connect_ro()
            tables = [r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name")]
            for tbl in tables:
                cnt = con.execute(f'SELECT COUNT(*) FROM "{tbl}"').fetchone()[0]
                it = QListWidgetItem(f"{tbl} ({cnt})")
                it.setData(Qt.UserRole, tbl)
                self.table_list.addItem(it)
            con.close()
            self.status_lbl.setText(f"✅ 已连接只读：{self._db_path.name}（{len(tables)} 张表）")
            if self.table_list.count() > 0:
                self.table_list.setCurrentRow(0)
        except Exception as e:
            self.status_lbl.setText(f"⚠️ 无法读取：{e}")

    def _on_table_selected(self, cur: Optional[QListWidgetItem], _prev) -> None:
        if cur is None:
            return
        tbl = str(cur.data(Qt.UserRole) or "")
        if tbl:
            self.sql_edit.setPlainText(f'SELECT * FROM "{tbl}" LIMIT 200;')
            self.run_query()

    def run_query(self) -> None:
        sql = self.sql_edit.toPlainText()
        ok, err = is_safe_readonly_sql(sql)
        if not ok:
            QMessageBox.warning(self, "只读安全拦截", err)
            return
        try:
            con = self._connect_ro()
            cur = con.execute(sql)
            headers = [d[0] for d in (cur.description or [])]
            rows = cur.fetchmany(500)
            con.close()
            self._last_headers = headers
            self._last_rows = rows
            self.result_table.setColumnCount(len(headers))
            self.result_table.setHorizontalHeaderLabels(headers)
            self.result_table.setRowCount(len(rows))
            for r_idx, row in enumerate(rows):
                for c_idx, val in enumerate(row):
                    self.result_table.setItem(r_idx, c_idx, QTableWidgetItem("" if val is None else str(val)))
            self.result_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
            self.status_lbl.setText(f"✅ 查询返回 {len(rows)} 行（最多展示 500 行）")
        except Exception as e:
            self.status_lbl.setText(f"❌ SQL 错误：{e}")

    def _export_csv(self) -> None:
        if not self._last_headers:
            return
        path, _ = QFileDialog.getSaveFileName(self, "导出 SQL 结果", "sqlite_query.csv", "CSV (*.csv)")
        if not path:
            return
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(self._last_headers)
            w.writerows(self._last_rows)
        QMessageBox.information(self, "导出成功", f"已导出 {len(self._last_rows)} 行到 {path}")
