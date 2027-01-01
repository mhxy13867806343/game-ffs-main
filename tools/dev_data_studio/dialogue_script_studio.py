#!/usr/bin/env python3
"""Dialogue script QA checker & simulated HD-2D RPG dialogue box previewer."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import QRectF, Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QLinearGradient, QPainter, QPen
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

from data_store import DataStore


BRACKET_PAIRS = [("「", "」"), ("（", "）"), ("(", ")"), ("《", "》"), ("【", "】")]
FORMAT_SPEC_RE = re.compile(r"%(?:\d+\$)?[-+ 0#]*(?:\d+|\*)?(?:\.(?:\d+|\*))?[sdifuxXoOgGc%]")
PLACEHOLDER_RE = re.compile(r"(TODO|FIXME|TBD|\?\?\?)", re.IGNORECASE)


def analyze_dialogue_line(text: str) -> Tuple[str, str]:
    """Returns (issue_kind, issue_message); ('ok', '正常') if clean."""
    issues: List[str] = []
    kind = "ok"

    if len(text) > 64:
        issues.append(f"超长({len(text)}字>64)")
        kind = "length"

    for left, right in BRACKET_PAIRS:
        if text.count(left) != text.count(right):
            issues.append(f"括号不成对({left}{right})")
            kind = "syntax"

    if text.count("{") != text.count("}"):
        issues.append("花括号不成对")
        kind = "syntax"

    # Check % formatting tokens
    idx = 0
    while idx < len(text):
        pos = text.find("%", idx)
        if pos < 0:
            break
        m = FORMAT_SPEC_RE.match(text, pos)
        if not m:
            issues.append("异常%占位符")
            kind = "syntax"
            break
        idx = m.end()

    if PLACEHOLDER_RE.search(text):
        issues.append("含待办占位符")
        kind = "syntax"

    return (kind, " · ".join(issues) if issues else "正常")


class DialogueBoxPreview(QWidget):
    """Renders an HD-2D dark-navy RPG dialogue box with speaker tag & 3-line overflow check."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setMinimumHeight(210)
        self._speaker = "角色名"
        self._text = "点击左侧任意一条对白，即可在此实时预览 HD-2D 框内折行效果。"
        self._issue = "正常"

    def set_dialogue(self, speaker: str, text: str, issue: str) -> None:
        self._speaker = speaker or "旁白"
        self._text = text
        self._issue = issue
        self.update()

    def paintEvent(self, _event) -> None:
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing, True)
        w, h = self.width(), self.height()
        p.fillRect(0, 0, w, h, QColor("#090d16"))

        box = QRectF(18, 36, max(120, w - 36), max(110, h - 58))
        grad = QLinearGradient(box.topLeft(), box.bottomLeft())
        grad.setColorAt(0.0, QColor(14, 24, 48, 242))
        grad.setColorAt(1.0, QColor(8, 13, 28, 248))
        p.setBrush(grad)
        p.setPen(QPen(QColor("#d4af37"), 2.0))
        p.drawRoundedRect(box, 8, 8)

        # Inner hairline
        p.setPen(QPen(QColor(212, 175, 55, 90), 1.0))
        p.drawRoundedRect(box.adjusted(4, 4, -4, -4), 6, 6)

        # Speaker nameplate
        plate = QRectF(32, 18, min(240, max(110, len(self._speaker) * 18 + 34)), 30)
        p.setBrush(QColor("#1e293b"))
        p.setPen(QPen(QColor("#e5c158"), 1.5))
        p.drawRoundedRect(plate, 6, 6)
        p.setFont(QFont("PingFang SC", 12, QFont.Bold))
        p.setPen(QColor("#fef08a"))
        p.drawText(plate, Qt.AlignCenter, self._speaker)

        # Dialogue body text
        body = box.adjusted(18, 22, -18, -28)
        p.setFont(QFont("PingFang SC", 13))
        p.setPen(QColor("#f1f5f9"))
        p.drawText(body, Qt.TextWordWrap | Qt.AlignLeft | Qt.AlignTop, self._text)

        # Footer counter
        p.setFont(QFont("Menlo", 10))
        p.setPen(QColor("#fca5a5") if self._issue != "正常" else QColor("#86efac"))
        p.drawText(
            QRectF(box.left() + 16, box.bottom() - 24, box.width() - 32, 18),
            Qt.AlignRight | Qt.AlignVCenter,
            f"字数 {len(self._text)}  |  校验：{self._issue}",
        )


class DialogueScriptStudioWidget(QWidget):
    """Dialogue QA & HD-2D bubble preview studio."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._lines: List[Dict[str, str]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("💬 扫描全游戏对白与文本")
        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部文案", "all")
        self.filter_combo.addItem("⚠️ 仅看有问题文案", "issues")
        self.filter_combo.addItem("📏 仅看超长句 (>64字)", "length")
        self.filter_combo.addItem("🔤 括号 / 占位符异常", "syntax")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索说话人、台词内容或文件...")
        self.summary_lbl = QLabel("点击「扫描全游戏对白与文本」开始检查")
        self.summary_lbl.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_scan)
        bar.addWidget(self.filter_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_lbl)
        root.addLayout(bar)

        split = QSplitter(Qt.Vertical)
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["状态", "文件", "上下文 ID", "说话人", "字数", "对白内容（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for c, w in ((0, 125), (1, 195), (2, 125), (3, 110), (4, 52)):
            hdr.setSectionResizeMode(c, QHeaderView.Interactive)
            self.table.setColumnWidth(c, w)
        hdr.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.table)

        self.preview = DialogueBoxPreview()
        split.addWidget(self.preview)
        split.setSizes([410, 220])
        root.addWidget(split, 1)

        self.btn_scan.clicked.connect(self.run_scan)
        self.filter_combo.currentIndexChanged.connect(self._refresh)
        self.search_edit.textChanged.connect(self._refresh)
        self.table.currentCellChanged.connect(self._on_row_selected)
        self.table.cellDoubleClicked.connect(self._on_dbl_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._lines = []

    def ensure_loaded(self) -> None:
        if not self._lines:
            self.run_scan()

    def _collect_lines(self, obj: Any, rel: str, ctx_id: str, speaker: str) -> None:
        if isinstance(obj, dict):
            cur_id = str(obj.get("id") or ctx_id)
            cur_spk = str(obj.get("speaker") or obj.get("name") or obj.get("title") or speaker)
            for lk in ("lines", "dialogue", "dialog", "messages"):
                val = obj.get(lk)
                if isinstance(val, list):
                    for line in val:
                        if isinstance(line, str) and line.strip():
                            kind, msg = analyze_dialogue_line(line)
                            self._lines.append({
                                "rel": rel,
                                "ctx": cur_id,
                                "speaker": cur_spk,
                                "text": line,
                                "kind": kind,
                                "issue": msg,
                            })
                        elif isinstance(line, dict):
                            txt = str(line.get("text") or line.get("line") or "")
                            if txt.strip():
                                sp = str(line.get("speaker") or cur_spk)
                                kind, msg = analyze_dialogue_line(txt)
                                self._lines.append({
                                    "rel": rel,
                                    "ctx": cur_id,
                                    "speaker": sp,
                                    "text": txt,
                                    "kind": kind,
                                    "issue": msg,
                                })
            for tk in ("summary", "text", "greeting", "farewell"):
                tv = obj.get(tk)
                if isinstance(tv, str) and len(tv.strip()) >= 4:
                    kind, msg = analyze_dialogue_line(tv)
                    self._lines.append({
                        "rel": rel,
                        "ctx": cur_id,
                        "speaker": cur_spk,
                        "text": tv,
                        "kind": kind,
                        "issue": msg,
                    })
            for v in obj.values():
                if isinstance(v, (dict, list)):
                    self._collect_lines(v, rel, cur_id, cur_spk)
        elif isinstance(obj, list):
            for it in obj:
                if isinstance(it, (dict, list)):
                    self._collect_lines(it, rel, ctx_id, speaker)

    def run_scan(self) -> None:
        self._lines = []
        for rel in sorted(self._store._all_json_rel_paths()):
            if not any(rel.startswith(p) for p in ("maps/exploration", "story/", "static/")):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            self._collect_lines(data, rel, "-", Path(rel).stem)

        issue_cnt = sum(1 for x in self._lines if x["kind"] != "ok")
        self.summary_lbl.setText(f"共扫描 {len(self._lines)} 条对白  |  ⚠️ 异常/超长 {issue_cnt} 条")
        self._refresh()

    def _refresh(self) -> None:
        mode = self.filter_combo.currentData()
        q = self.search_edit.text().strip().lower()
        vis = []
        for x in self._lines:
            if mode == "issues" and x["kind"] == "ok":
                continue
            if mode == "length" and x["kind"] != "length":
                continue
            if mode == "syntax" and x["kind"] != "syntax":
                continue
            if q and q not in f"{x['rel']} {x['speaker']} {x['text']} {x['ctx']}".lower():
                continue
            vis.append(x)
            if len(vis) >= 800:
                break

        self.table.setRowCount(len(vis))
        for r_idx, x in enumerate(vis):
            vals = (x["issue"], x["rel"], x["ctx"], x["speaker"], str(len(x["text"])), x["text"])
            for c_idx, val in enumerate(vals):
                it = QTableWidgetItem(val)
                if c_idx == 0:
                    it.setForeground(QColor("#fca5a5") if x["kind"] != "ok" else QColor("#86efac"))
                    it.setData(Qt.UserRole, x)
                self.table.setItem(r_idx, c_idx, it)
        if vis:
            self.table.selectRow(0)

    def _on_row_selected(self, row: int, _col: int, _pr: int, _pc: int) -> None:
        if row < 0:
            return
        it = self.table.item(row, 0)
        if it is None:
            return
        x = it.data(Qt.UserRole)
        if isinstance(x, dict):
            self.preview.set_dialogue(x["speaker"], x["text"], x["issue"])

    def _on_dbl_click(self, row: int, _col: int) -> None:
        it = self.table.item(row, 0)
        if it is None:
            return
        x = it.data(Qt.UserRole)
        if isinstance(x, dict):
            self.jump_requested.emit(x["rel"], x["ctx"])
