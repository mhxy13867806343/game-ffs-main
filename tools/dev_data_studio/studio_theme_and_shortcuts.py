#!/usr/bin/env python3
"""Theme & font-size appearance switcher + F1 keyboard shortcut cheatsheet."""

from __future__ import annotations

from typing import Dict, List, Optional, Tuple

from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)


THEME_LABELS: Dict[str, str] = {
    "deep_space": "🌌 深空夜蓝（默认护眼）",
    "warm_parchment": "📜 暖羊皮纸（浅色手稿风）",
    "high_contrast": "⚡ 高对比黑金（极清锐利）",
}


def build_theme_stylesheet(theme_name: str, font_size: int = 12) -> str:
    fs = max(10, min(18, int(font_size)))
    if theme_name == "warm_parchment":
        return f"""
QMainWindow, QDialog, QWidget {{
    background-color: #f4efe6;
    color: #292524;
    font-size: {fs}px;
}}
QListWidget, QTableWidget, QTreeWidget, QPlainTextEdit, QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
    background-color: #fbf8f3;
    color: #1c1917;
    border: 1px solid #d6cbb9;
    border-radius: 4px;
}}
QPushButton {{
    background-color: #e7dfd1;
    color: #1c1917;
    border: 1px solid #cbbba0;
    border-radius: 5px;
    padding: 5px 10px;
}}
QPushButton:hover {{
    background-color: #dcd0bc;
}}
QHeaderView::section {{
    background-color: #e7dfd1;
    color: #1c1917;
    padding: 4px;
    border: 1px solid #d6cbb9;
}}
"""
    if theme_name == "high_contrast":
        return f"""
QMainWindow, QDialog, QWidget {{
    background-color: #05070b;
    color: #f8fafc;
    font-size: {fs}px;
}}
QListWidget, QTableWidget, QTreeWidget, QPlainTextEdit, QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
    background-color: #0b0f17;
    color: #ffffff;
    border: 1px solid #475569;
    border-radius: 4px;
}}
QPushButton {{
    background-color: #111827;
    color: #fef08a;
    border: 1px solid #eab308;
    border-radius: 5px;
    padding: 5px 10px;
}}
QPushButton:hover {{
    background-color: #1e293b;
}}
QHeaderView::section {{
    background-color: #111827;
    color: #fde047;
    padding: 4px;
    border: 1px solid #475569;
}}
"""
    return f"""
QMainWindow, QDialog, QWidget {{
    background-color: #131820;
    color: #e2e8f0;
    font-size: {fs}px;
}}
QListWidget, QTableWidget, QTreeWidget, QPlainTextEdit, QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{
    background-color: #0f172a;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 4px;
}}
QPushButton {{
    background-color: #1e293b;
    color: #e2e8f0;
    border: 1px solid #334155;
    border-radius: 5px;
    padding: 5px 10px;
}}
QPushButton:hover {{
    background-color: #293548;
}}
QHeaderView::section {{
    background-color: #1e293b;
    color: #93c5fd;
    padding: 4px;
    border: 1px solid #334155;
}}
"""


def apply_studio_theme(app_or_widget, theme_name: str, font_size: int) -> None:
    app = QApplication.instance()
    target = app if app is not None else app_or_widget
    target.setStyleSheet(build_theme_stylesheet(theme_name, font_size))


class StudioAppearanceDialog(QDialog):
    """Theme & font size configuration dialog."""

    def __init__(self, current_theme: str, current_font: int, parent=None) -> None:
        super().__init__(parent)
        self.selected_theme = current_theme
        self.selected_font = current_font
        self.setWindowTitle("🎨 工坊外观与字号设置")
        self.resize(420, 190)

        root = QVBoxLayout(self)
        form = QFormLayout()
        self.theme_combo = QComboBox()
        for tid, lbl in THEME_LABELS.items():
            self.theme_combo.addItem(lbl, tid)
        idx = self.theme_combo.findData(current_theme)
        if idx >= 0:
            self.theme_combo.setCurrentIndex(idx)

        self.sp_font = QSpinBox()
        self.sp_font.setRange(10, 18)
        self.sp_font.setValue(max(10, min(18, current_font)))

        form.addRow("配色主题:", self.theme_combo)
        form.addRow("全局字号 (px):", self.sp_font)
        root.addLayout(form)

        row = QHBoxLayout()
        row.addStretch()
        btn_cancel = QPushButton("取消")
        btn_ok = QPushButton("应用并保存")
        row.addWidget(btn_cancel)
        row.addWidget(btn_ok)
        root.addLayout(row)

        btn_cancel.clicked.connect(self.reject)
        btn_ok.clicked.connect(self._accept)

    def _accept(self) -> None:
        self.selected_theme = str(self.theme_combo.currentData())
        self.selected_font = self.sp_font.value()
        self.accept()


class ShortcutCheatsheetDialog(QDialog):
    """F1 keyboard shortcut cheatsheet."""

    SHORTCUTS: List[Tuple[str, str]] = [
        ("Ctrl+S", "保存当前表到开发覆盖并触发热更新"),
        ("Ctrl+Z", "撤销上一步修改"),
        ("Ctrl+Shift+Z", "重做已撤销的修改"),
        ("Ctrl+B", "打开当前表批量调参"),
        ("Ctrl+H", "打开跨表/当前表批量文本替换"),
        ("Ctrl+R", "重置当前表为生产默认"),
        ("Ctrl+P", "跳转到发布中心 & 回滚"),
        ("Ctrl+G", "启动调试模式 Godot 游戏"),
        ("Ctrl+O", "切换游戏项目目录"),
        ("Ctrl+K", "打开全局跨表反查（ID / 名称 / 掉落 / 商店）"),
        ("Ctrl+Shift+P", "打开全局命令面板（跳转工作台 / 收藏 / 命令）"),
        ("Ctrl+1 ~ Ctrl+5", "弹出 5 大关联专业工坊分组窗口"),
        ("Ctrl+D", "打开开发期数据工坊使用指南"),
        ("Ctrl+Shift+D", "打开全部项目文档与排期浏览器"),
        ("F1", "打开本快捷键速查表"),
        ("双击体检/图谱/天梯行", "直接跳转到对应 JSON 文件并定位到该记录"),
    ]

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setWindowTitle("❓ DevDataStudio 快捷键速查 (F1)")
        self.resize(660, 520)

        root = QVBoxLayout(self)
        tbl = QTableWidget(len(self.SHORTCUTS), 2)
        tbl.setHorizontalHeaderLabels(["快捷键 / 操作", "功能说明"])
        tbl.horizontalHeader().setSectionResizeMode(0, QHeaderView.Interactive)
        tbl.setColumnWidth(0, 175)
        tbl.horizontalHeader().setSectionResizeMode(1, QHeaderView.Stretch)
        tbl.setEditTriggers(QTableWidget.NoEditTriggers)
        for r_idx, (k, desc) in enumerate(self.SHORTCUTS):
            tbl.setItem(r_idx, 0, QTableWidgetItem(k))
            tbl.setItem(r_idx, 1, QTableWidgetItem(desc))
        root.addWidget(tbl, 1)

        btn = QPushButton("关闭")
        btn.clicked.connect(self.accept)
        root.addWidget(btn)
