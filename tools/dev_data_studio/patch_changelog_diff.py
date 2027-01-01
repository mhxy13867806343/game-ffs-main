#!/usr/bin/env python3
"""Semantic patch changelog generator & cross-backup comparator."""

from __future__ import annotations

import difflib
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QFont
from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore
from widgets import UnifiedDiffHighlighter


def _cid(raw: Any) -> str:
    if raw is None or isinstance(raw, bool):
        return ""
    if isinstance(raw, float) and raw.is_integer():
        return str(int(raw))
    return str(raw).strip()


def _flat_scalars(d: Dict[str, Any], prefix: str = "") -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for k, v in d.items():
        fp = f"{prefix}.{k}" if prefix else str(k)
        if isinstance(v, dict):
            out.update(_flat_scalars(v, fp))
        elif not isinstance(v, list):
            out[fp] = v
    return out


def compute_semantic_changes(rel_path: str, old_data: Any, new_data: Any) -> List[Dict[str, str]]:
    """Computes human-readable record & field-level diffs between two JSON structures."""
    changes: List[Dict[str, str]] = []
    targets = DataStore.find_table_targets(new_data if new_data is not None else old_data)
    if targets:
        for target in targets:
            old_rows, _ = DataStore.extract_rows(old_data, target) if old_data is not None else ([], [])
            new_rows, _ = DataStore.extract_rows(new_data, target) if new_data is not None else ([], [])
            old_map = {_cid(r.get("id")): r for r in old_rows if isinstance(r, dict) and _cid(r.get("id"))}
            new_map = {_cid(r.get("id")): r for r in new_rows if isinstance(r, dict) and _cid(r.get("id"))}

            for rid, nr in new_map.items():
                name = str(nr.get("name") or nr.get("title") or rid)
                if rid not in old_map:
                    changes.append({"kind": "新增", "rel": rel_path, "id": rid, "name": name, "detail": "新增整条记录"})
                    continue
                old_flat = _flat_scalars(old_map[rid])
                new_flat = _flat_scalars(nr)
                diffs: List[str] = []
                for fk in sorted(set(old_flat.keys()) | set(new_flat.keys())):
                    ov = old_flat.get(fk)
                    nv = new_flat.get(fk)
                    if ov != nv:
                        diffs.append(f"{fk}: {ov} -> {nv}")
                if diffs:
                    changes.append({
                        "kind": "修改",
                        "rel": rel_path,
                        "id": rid,
                        "name": name,
                        "detail": "; ".join(diffs[:6]) + (f" (+{len(diffs)-6}项)" if len(diffs) > 6 else ""),
                    })
            for rid, orow in old_map.items():
                if rid not in new_map:
                    name = str(orow.get("name") or orow.get("title") or rid)
                    changes.append({"kind": "删除", "rel": rel_path, "id": rid, "name": name, "detail": "删除记录"})
    elif old_data != new_data:
        changes.append({"kind": "修改", "rel": rel_path, "id": "-", "name": Path(rel_path).name, "detail": "非列表配置内容变更"})
    return changes


class PatchChangelogWidget(QWidget):
    """Compares production vs overlay or two backups and generates Markdown changelogs."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._changes: List[Dict[str, str]] = []
        self._md_text = ""

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        bar.addWidget(QLabel("基准源 A:"))
        self.src_a = QComboBox()
        bar.addWidget(self.src_a)
        bar.addWidget(QLabel("对比源 B:"))
        self.src_b = QComboBox()
        bar.addWidget(self.src_b)
        self.btn_compare = QPushButton("📝 生成语义变更单")
        self.btn_copy_md = QPushButton("📋 复制 Markdown 日志")
        self.btn_export_md = QPushButton("💾 导出 .md")
        bar.addWidget(self.btn_compare)
        bar.addWidget(self.btn_copy_md)
        bar.addWidget(self.btn_export_md)
        root.addLayout(bar)

        split = QSplitter(Qt.Horizontal)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["操作", "文件", "ID", "名称", "字段变更明细"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 58), (1, 195), (2, 88), (3, 125)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(4, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        split.addWidget(self.table)

        right_split = QSplitter(Qt.Vertical)
        self.md_preview = QPlainTextEdit()
        self.md_preview.setFont(QFont("Menlo", 11))
        self.diff_preview = QPlainTextEdit()
        self.diff_preview.setReadOnly(True)
        self.diff_preview.setFont(QFont("Menlo", 11))
        self._highlighter = UnifiedDiffHighlighter(self.diff_preview.document())
        right_split.addWidget(self.md_preview)
        right_split.addWidget(self.diff_preview)
        right_split.setSizes([280, 280])
        split.addWidget(right_split)
        split.setSizes([580, 440])
        root.addWidget(split, 1)

        self.btn_compare.clicked.connect(self.run_compare)
        self.btn_copy_md.clicked.connect(self._copy_md)
        self.btn_export_md.clicked.connect(self._export_md)
        self.table.currentCellChanged.connect(self._on_row_selected)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self.refresh_sources()

    def ensure_loaded(self) -> None:
        self.refresh_sources()
        self.run_compare()

    def refresh_sources(self) -> None:
        self.src_a.clear()
        self.src_b.clear()
        self.src_a.addItem("📦 当前生产目录 (json/)", ("prod", ""))
        self.src_b.addItem("🔥 当前开发草稿 (overlay + json/)", ("effective", ""))
        self.src_b.addItem("📦 当前生产目录 (json/)", ("prod", ""))
        for meta in self._store.list_backups():
            bname = meta.get("backup_name", "")
            self.src_a.addItem(f"⏪ 备份 {bname}", ("backup", bname))
            self.src_b.addItem(f"⏪ 备份 {bname}", ("backup", bname))

    def _read_from_source(self, src_tuple: Tuple[str, str], rel_path: str) -> Any:
        kind, bname = src_tuple
        if kind == "prod":
            return self._store.read_production(rel_path)
        if kind == "effective":
            data, _ = self._store.read_effective(rel_path)
            return data
        bak_file = self._store.project_root / "local" / "dev_data_studio" / "backups" / bname / "files" / rel_path
        if bak_file.is_file():
            import json
            return json.loads(bak_file.read_text("utf-8"))
        return self._store.read_production(rel_path)

    def run_compare(self) -> None:
        sa = self.src_a.currentData()
        sb = self.src_b.currentData()
        if not sa or not sb:
            return
        candidates = set(self._store.list_overlays())
        for src in (sa, sb):
            if src[0] == "backup":
                fdir = self._store.project_root / "local" / "dev_data_studio" / "backups" / src[1] / "files"
                if fdir.is_dir():
                    for p in fdir.rglob("*.json"):
                        candidates.add(p.relative_to(fdir).as_posix())

        self._changes = []
        for rel in sorted(candidates):
            try:
                old_d = self._read_from_source(sa, rel)
            except Exception:
                old_d = None
            try:
                new_d = self._read_from_source(sb, rel)
            except Exception:
                new_d = None
            if old_d != new_d:
                self._changes.extend(compute_semantic_changes(rel, old_d, new_d))

        self.table.setRowCount(len(self._changes))
        col_map = {"新增": QColor("#86efac"), "删除": QColor("#fca5a5"), "修改": QColor("#93c5fd")}
        for r_idx, ch in enumerate(self._changes):
            vals = (ch["kind"], ch["rel"], ch["id"], ch["name"], ch["detail"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(col_map.get(ch["kind"], QColor("#e2e8f0")))
                    it.setData(Qt.UserRole, ch["rel"])
                self.table.setItem(r_idx, c_idx, it)

        # Build Markdown changelog
        lines = [f"# 游戏数据更新日志 ({datetime.now().strftime('%Y-%m-%d %H:%M')})", ""]
        if not self._changes:
            lines.append("当前对比源之间无任何数据差异。")
        else:
            grouped: Dict[str, List[Dict[str, str]]] = {}
            for ch in self._changes:
                grouped.setdefault(ch["rel"], []).append(ch)
            for rel, items in grouped.items():
                lines.append(f"## `{rel}` ({len(items)} 项)")
                for ch in items:
                    lines.append(f"- **[{ch['kind']}]** `{ch['id']}` {ch['name']}：{ch['detail']}")
                lines.append("")
        self._md_text = "\n".join(lines)
        self.md_preview.setPlainText(self._md_text)
        if self._changes:
            self.table.selectRow(0)

    def _on_row_selected(self, row: int, _col: int, _pr: int, _pc: int) -> None:
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        rel = str(it.data(Qt.UserRole) or "")
        if not rel:
            return
        sa = self.src_a.currentData()
        sb = self.src_b.currentData()
        try:
            ta = json.dumps(self._read_from_source(sa, rel), ensure_ascii=False, indent=2).splitlines(keepends=True)
            tb = json.dumps(self._read_from_source(sb, rel), ensure_ascii=False, indent=2).splitlines(keepends=True)
            diff_txt = "".join(difflib.unified_diff(ta, tb, fromfile=f"A/{rel}", tofile=f"B/{rel}", n=2))
            self.diff_preview.setPlainText(diff_txt[:15000] or "（无文本差异）")
        except Exception as e:
            self.diff_preview.setPlainText(str(e))

    def _copy_md(self) -> None:
        QApplication.clipboard().setText(self.md_preview.toPlainText())
        QMessageBox.information(self, "已复制", "Markdown 更新日志已复制到剪贴板。")

    def _export_md(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "导出更新日志", "CHANGELOG_PATCH.md", "Markdown (*.md)")
        if not path:
            return
        Path(path).write_text(self.md_preview.toPlainText(), "utf-8")
        QMessageBox.information(self, "已导出", f"更新日志已保存到：\n{path}")
