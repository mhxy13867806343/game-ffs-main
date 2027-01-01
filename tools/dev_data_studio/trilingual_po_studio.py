#!/usr/bin/env python3
"""Trilingual (.zh/.en/.ja) PO translation QA checker & inline editor."""

from __future__ import annotations

import csv
import re
import shutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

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
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, atomic_write_text


PLACEHOLDER_RE = re.compile(r"(%(?:\d+\$)?[-+ 0#]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[sdifuxXoOgGc]|\{[^}]+\})")


_UNESCAPE_RE = re.compile(r'\\([\\nt"])')
_UNESCAPE_MAP = {"\\": "\\", "n": "\n", "t": "\t", '"': '"'}


def _unescape_po(s: str) -> str:
    return _UNESCAPE_RE.sub(lambda m: _UNESCAPE_MAP[m.group(1)], s)


def _escape_po(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace('"', '\\"')
        .replace("\t", "\\t")
        .replace("\n", "\\n")
    )


def parse_po_file(path: Path) -> Tuple[List[str], Dict[str, str]]:
    """Returns (header_lines, {msgid: msgstr})."""
    header_lines: List[str] = []
    entries: Dict[str, str] = {}
    if not path.is_file():
        return header_lines, entries

    cur_id: Optional[str] = None
    cur_str: Optional[str] = None
    mode: Optional[str] = None
    in_header = True

    def _flush() -> None:
        nonlocal cur_id, cur_str
        if cur_id is not None and cur_str is not None and cur_id != "":
            entries[cur_id] = cur_str
        cur_id = None
        cur_str = None

    for raw in path.read_text("utf-8").splitlines():
        line = raw.strip()
        if in_header and (line.startswith("#") or line.startswith('msgid ""') or line.startswith('msgstr ""') or line.startswith('"')):
            header_lines.append(raw)
            if line == "" and entries == {}:
                in_header = False
            continue
        in_header = False
        if line.startswith("#") or line == "":
            continue
        if line.startswith("msgid "):
            _flush()
            cur_id = _unescape_po(line[6:].strip()[1:-1])
            cur_str = ""
            mode = "id"
        elif line.startswith("msgstr "):
            cur_str = _unescape_po(line[7:].strip()[1:-1])
            mode = "str"
        elif line.startswith('"') and line.endswith('"'):
            frag = _unescape_po(line[1:-1])
            if mode == "id" and cur_id is not None:
                cur_id += frag
            elif mode == "str" and cur_str is not None:
                cur_str += frag
    _flush()
    return header_lines, entries


def serialize_po_file(header_lines: List[str], entries: Dict[str, str]) -> str:
    out = list(header_lines)
    if not out:
        out = ['msgid ""', 'msgstr ""', '"Content-Type: text/plain; charset=UTF-8\\n"', ""]
    elif out[-1].strip() != "":
        out.append("")
    for k, v in entries.items():
        out.append(f'msgid "{_escape_po(k)}"')
        out.append(f'msgstr "{_escape_po(v)}"')
        out.append("")
    return "\n".join(out)


def check_po_row(msgid: str, zh: str, en: str, ja: str) -> Tuple[str, str]:
    missing = [lang for lang, txt in (("zh", zh), ("en", en), ("ja", ja)) if not txt.strip()]
    if missing:
        return "missing", f"❌ 缺漏: {','.join(missing)}"
    p_zh = sorted(PLACEHOLDER_RE.findall(zh))
    p_en = sorted(PLACEHOLDER_RE.findall(en))
    p_ja = sorted(PLACEHOLDER_RE.findall(ja))
    if p_zh != p_en or p_zh != p_ja:
        return "mismatch", "⚠️ 占位符不一致"
    return "ok", "✅ 正常"


class TrilingualPoStudioWidget(QWidget):
    """Side-by-side zh/en/ja PO inspector and editor."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._groups: List[str] = []
        self._headers: Dict[str, List[str]] = {}
        self._data: Dict[str, Dict[str, str]] = {"zh": {}, "en": {}, "ja": {}}
        self._all_keys: List[str] = []
        self._loading = False

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.group_combo = QComboBox()
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部词条", "all")
        self.filter_combo.addItem("❌ 仅看缺漏或异常", "issues")
        self.filter_combo.addItem("⚠️ 仅看占位符不一致", "mismatch")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索 msgid / 中文 / 英文 / 日文...")
        self.btn_reload = QPushButton("🔄 刷新")
        self.btn_save = QPushButton("💾 保存当前 PO 组")
        self.btn_export_csv = QPushButton("📤 导出异常 CSV")
        self.summary_lbl = QLabel("选择 PO 词表开始检查")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(QLabel("词表:"))
        bar.addWidget(self.group_combo)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.btn_reload)
        bar.addWidget(self.btn_save)
        bar.addWidget(self.btn_export_csv)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["状态", "Key (msgid)", "中文 (zh)", "英文 (en)", "日文 (ja)"])
        hdr = self.table.horizontalHeader()
        hdr.setSectionResizeMode(0, QHeaderView.Interactive)
        self.table.setColumnWidth(0, 120)
        hdr.setSectionResizeMode(1, QHeaderView.Interactive)
        self.table.setColumnWidth(1, 185)
        for c in (2, 3, 4):
            hdr.setSectionResizeMode(c, QHeaderView.Stretch)
        root.addWidget(self.table, 1)

        self.group_combo.currentIndexChanged.connect(self._load_group)
        self.filter_combo.currentIndexChanged.connect(self._refresh_table)
        self.search_edit.textChanged.connect(self._refresh_table)
        self.btn_reload.clicked.connect(self.reload_groups)
        self.btn_save.clicked.connect(self.save_current_group)
        self.btn_export_csv.clicked.connect(self._export_issues_csv)
        self.table.itemChanged.connect(self._on_cell_changed)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._groups = []

    def ensure_loaded(self) -> None:
        if not self._groups:
            self.reload_groups()

    def _loc_dir(self) -> Path:
        return self._store.project_root / "localization"

    def reload_groups(self) -> None:
        loc = self._loc_dir()
        groups = sorted({p.name.rsplit(".", 2)[0] for p in loc.glob("*.po")}) if loc.is_dir() else []
        self._groups = groups
        self.group_combo.blockSignals(True)
        self.group_combo.clear()
        for g in groups:
            self.group_combo.addItem(g, g)
        self.group_combo.blockSignals(False)
        if groups:
            self._load_group()

    def _load_group(self) -> None:
        grp = self.group_combo.currentData()
        if not isinstance(grp, str) or not grp:
            return
        loc = self._loc_dir()
        self._headers = {}
        self._data = {}
        key_set = set()
        for lang in ("zh", "en", "ja"):
            hdr, ent = parse_po_file(loc / f"{grp}.{lang}.po")
            self._headers[lang] = hdr
            self._data[lang] = ent
            key_set.update(ent.keys())
        self._all_keys = sorted(key_set)
        self._refresh_table()

    def _refresh_table(self) -> None:
        self._loading = True
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis: List[Tuple[str, str, str, str, str, str]] = []
        issue_cnt = 0
        for k in self._all_keys:
            zh = self._data["zh"].get(k, "")
            en = self._data["en"].get(k, "")
            ja = self._data["ja"].get(k, "")
            st, msg = check_po_row(k, zh, en, ja)
            if st != "ok":
                issue_cnt += 1
            if mode == "issues" and st == "ok":
                continue
            if mode == "mismatch" and st != "mismatch":
                continue
            if q and q not in f"{k} {zh} {en} {ja}".lower():
                continue
            vis.append((st, msg, k, zh, en, ja))

        self.summary_lbl.setText(f"共 {len(self._all_keys)} 条  |  ⚠️ 缺漏/异常 {issue_cnt} 条")
        self.table.setRowCount(len(vis))
        for r_idx, (st, msg, k, zh, en, ja) in enumerate(vis):
            vals = (msg, k, zh, en, ja)
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx in (0, 1):
                    it.setFlags(it.flags() & ~Qt.ItemIsEditable)
                if c_idx == 0:
                    it.setForeground(QColor("#86efac") if st == "ok" else QColor("#fca5a5"))
                self.table.setItem(r_idx, c_idx, it)
        self._loading = False

    def _on_cell_changed(self, item: QTableWidgetItem) -> None:
        if self._loading or item.column() not in (2, 3, 4):
            return
        lang = ("", "", "zh", "en", "ja")[item.column()]
        key = self.table.item(item.row(), 1).text()
        self._data[lang][key] = item.text()

    def save_current_group(self) -> None:
        grp = self.group_combo.currentData()
        if not isinstance(grp, str) or not grp:
            return
        loc = self._loc_dir()
        bdir = self._store.project_root / "local" / "dev_data_studio" / "backups" / "po"
        bdir.mkdir(parents=True, exist_ok=True)
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        for lang in ("zh", "en", "ja"):
            target = loc / f"{grp}.{lang}.po"
            if target.is_file():
                shutil.copy2(target, bdir / f"{grp}.{lang}_{ts}.po")
            ordered = {k: self._data[lang].get(k, "") for k in self._all_keys}
            atomic_write_text(target, serialize_po_file(self._headers.get(lang, []), ordered))
        self._refresh_table()
        QMessageBox.information(self, "保存成功 ✅", f"已备份旧 PO 并保存 {grp}.(zh/en/ja).po")

    def _export_issues_csv(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "导出 PO 异常词条", "po_issues.csv", "CSV (*.csv)")
        if not path:
            return
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["status", "msgid", "zh", "en", "ja"])
            for k in self._all_keys:
                zh, en, ja = self._data["zh"].get(k, ""), self._data["en"].get(k, ""), self._data["ja"].get(k, "")
                st, msg = check_po_row(k, zh, en, ja)
                if st != "ok":
                    w.writerow([msg, k, zh, en, ja])
        QMessageBox.information(self, "导出成功", f"已导出到 {path}")
