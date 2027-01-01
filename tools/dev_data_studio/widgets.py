#!/usr/bin/env python3
"""PyQt5 UI widgets for the dev-only Data Studio."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from PyQt5.QtCore import QSize, Qt, QThread, QTimer, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QIcon, QPixmap, QSyntaxHighlighter, QTextCharFormat
from PyQt5.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMenu,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QToolButton,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, TableTarget, _canonical_id, format_json_text
from formula_engine import FormulaEngine, eval_formula
from project_locator import discover_projects, is_valid_game_project, save_project_root
from visual_and_search import AssetPickerDialog, AssetPreviewResolver, IMAGE_FIELDS
from balance_sandbox import compute_habitat_stat_profile, load_habitat_curve
from dev_bridge import send_dev_command
from excel_io import BatchVariantDialog, export_rows_to_file, import_rows_from_file, next_unique_id
from health_validator import DataHealthValidator, SEVERITY_LABELS
from media_preview import AudioPreviewPlayer, MagicVfxPlayerWidget, find_magic_frames


def _mono_font(size: int = 12) -> QFont:
    f = QFont("Menlo")
    if not f.exactMatch():
        f = QFont("Consolas")
    f.setStyleHint(QFont.Monospace)
    f.setPointSize(size)
    return f


class UnifiedDiffHighlighter(QSyntaxHighlighter):
    """Colors +, -, and @@ lines in unified diff view."""

    def __init__(self, doc) -> None:
        super().__init__(doc)
        self.fmt_add = QTextCharFormat()
        self.fmt_add.setForeground(QColor("#6ee7b7"))
        self.fmt_del = QTextCharFormat()
        self.fmt_del.setForeground(QColor("#fca5a5"))
        self.fmt_hdr = QTextCharFormat()
        self.fmt_hdr.setForeground(QColor("#7dd3fc"))

    def highlightBlock(self, text: str) -> None:
        if text.startswith("+++") or text.startswith("---") or text.startswith("@@"):
            self.setFormat(0, len(text), self.fmt_hdr)
        elif text.startswith("+"):
            self.setFormat(0, len(text), self.fmt_add)
        elif text.startswith("-"):
            self.setFormat(0, len(text), self.fmt_del)


# ======================================================================
# 1. BatchTuneDialog
# ======================================================================
class BatchTuneDialog(QDialog):
    """Batch numeric tuning dialog with live before/after preview."""

    def __init__(
        self,
        rows: List[Dict[str, Any]],
        filtered_indices: Sequence[int],
        checked_indices: Sequence[int],
        parent: Optional[QWidget] = None,
        *,
        rel_path: str = "",
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("⚡ 批量数值调参")
        self.resize(920, 640)
        self._rows = rows
        self._rel_path = rel_path
        self._filtered_indices = list(filtered_indices)
        self._checked_indices = list(checked_indices)
        self._pending_apply: Optional[Callable[[], int]] = None
        self.applied_count = 0

        root = QVBoxLayout(self)
        root.setSpacing(10)

        # Scope & Presets
        top_box = QGroupBox("作用范围与快捷预设")
        top_l = QVBoxLayout(top_box)

        scope_row = QHBoxLayout()
        scope_row.addWidget(QLabel("作用范围:"))
        self.scope_combo = QComboBox()
        self.scope_combo.addItem(f"全部条目 ({len(rows)} 条)", "all")
        self.scope_combo.addItem(f"当前筛选结果 ({len(self._filtered_indices)} 条)", "filtered")
        self.scope_combo.addItem(f"已勾选条目 ({len(self._checked_indices)} 条)", "checked")
        if self._checked_indices:
            self.scope_combo.setCurrentIndex(2)
        elif len(self._filtered_indices) < len(rows):
            self.scope_combo.setCurrentIndex(1)
        scope_row.addWidget(self.scope_combo)
        scope_row.addStretch()
        top_l.addLayout(scope_row)

        preset_row = QHBoxLayout()
        self.btn_preset_eq = QPushButton("🎯 预设：装备价格 +500~2000 & 属性 +5%~+15%")
        self.btn_preset_price = QPushButton("💰 预设：仅价格随机 +500~2000")
        self.btn_preset_stat10 = QPushButton("📈 预设：全部战斗属性 +10%")
        preset_row.addWidget(self.btn_preset_eq)
        preset_row.addWidget(self.btn_preset_price)
        preset_row.addWidget(self.btn_preset_stat10)
        preset_row.addStretch()
        top_l.addLayout(preset_row)
        root.addWidget(top_box)

        # Field & mode config
        cfg_box = QGroupBox("自定义字段与调参公式")
        cfg_l = QVBoxLayout(cfg_box)

        self.numeric_fields = DataStore.collect_numeric_fields(rows)
        fields_wrap = QHBoxLayout()
        self.field_checks: Dict[str, QCheckBox] = {}
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setMaximumHeight(92)
        field_container = QWidget()
        grid = QHBoxLayout(field_container)
        grid.setContentsMargins(4, 4, 4, 4)
        for f in self.numeric_fields:
            cb = QCheckBox(f)
            if f == "price":
                cb.setChecked(True)
            self.field_checks[f] = cb
            grid.addWidget(cb)
        grid.addStretch()
        scroll.setWidget(field_container)
        fields_wrap.addWidget(scroll)
        cfg_l.addLayout(fields_wrap)

        mode_row = QHBoxLayout()
        mode_row.addWidget(QLabel("模式:"))
        self.mode_combo = QComboBox()
        self.mode_combo.addItem("随机加减 [A, B]", "rand_add")
        self.mode_combo.addItem("随机百分比 [A%, B%]", "rand_pct")
        self.mode_combo.addItem("固定加减 (+A)", "fixed_add")
        self.mode_combo.addItem("固定倍率 (*A)", "fixed_mul")
        self.mode_combo.addItem("设为固定值 (=A)", "set_value")
        mode_row.addWidget(self.mode_combo)

        mode_row.addWidget(QLabel("参数 A:"))
        self.spin_a = QDoubleSpinBox()
        self.spin_a.setRange(-999999.0, 9999999.0)
        self.spin_a.setDecimals(2)
        self.spin_a.setValue(500.0)
        mode_row.addWidget(self.spin_a)

        mode_row.addWidget(QLabel("参数 B:"))
        self.spin_b = QDoubleSpinBox()
        self.spin_b.setRange(-999999.0, 9999999.0)
        self.spin_b.setDecimals(2)
        self.spin_b.setValue(2000.0)
        mode_row.addWidget(self.spin_b)
        mode_row.addStretch()
        cfg_l.addLayout(mode_row)

        guard_row = QHBoxLayout()
        self.chk_skip_zero = QCheckBox("跳过 price=0 非卖品")
        self.chk_skip_zero.setChecked(True)
        self.chk_sync_sell = QCheckBox("sell_price 按原比例同步")
        self.chk_sync_sell.setChecked(True)
        self.chk_min_one = QCheckBox("百分比浮动保底至少 +1")
        self.chk_min_one.setChecked(True)
        guard_row.addWidget(self.chk_skip_zero)
        guard_row.addWidget(self.chk_sync_sell)
        guard_row.addWidget(self.chk_min_one)
        guard_row.addStretch()
        self.btn_preview = QPushButton("👁️ 生成预览")
        guard_row.addWidget(self.btn_preview)
        cfg_l.addLayout(guard_row)
        root.addWidget(cfg_box)

        # Preview table
        self.preview_summary = QLabel("点击上方「预设」或「生成预览」查看改动明细（尚未写入数据）")
        root.addWidget(self.preview_summary)

        self.preview_table = QTableWidget(0, 5)
        self.preview_table.setHorizontalHeaderLabels(["条目", "字段", "原值", "新值", "差值"])
        self.preview_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.preview_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.preview_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.preview_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        root.addWidget(self.preview_table)

        # Footer
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.btn_cancel = QPushButton("取消")
        self.btn_apply = QPushButton("✅ 应用到当前表")
        self.btn_apply.setEnabled(False)
        btn_row.addWidget(self.btn_cancel)
        btn_row.addWidget(self.btn_apply)
        root.addLayout(btn_row)

        self.mode_combo.currentIndexChanged.connect(self._on_mode_changed)
        self.btn_preview.clicked.connect(self.generate_custom_preview)
        self.btn_preset_eq.clicked.connect(self.run_equipment_preset)
        self.btn_preset_price.clicked.connect(self.run_price_preset)
        self.btn_preset_stat10.clicked.connect(self.run_stat10_preset)
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_apply.clicked.connect(self._on_apply)

    def _on_mode_changed(self) -> None:
        mode = self.mode_combo.currentData()
        self.spin_b.setEnabled(mode in ("rand_add", "rand_pct"))

    def _target_indices(self) -> List[int]:
        scope = self.scope_combo.currentData()
        if scope == "filtered":
            return list(self._filtered_indices)
        if scope == "checked":
            return list(self._checked_indices)
        return list(range(len(self._rows)))

    def _populate_preview(self, changes: List[Tuple[int, str, str, Any, Any]], apply_fn: Callable[[], int]) -> None:
        self._pending_apply = apply_fn
        self.preview_table.setRowCount(0)
        cap = 500
        shown = changes[:cap]
        self.preview_table.setRowCount(len(shown))
        for r_i, (_idx, label, field, old_v, new_v) in enumerate(shown):
            diff = new_v - old_v
            diff_str = f"+{diff:g}" if diff > 0 else f"{diff:g}"
            self.preview_table.setItem(r_i, 0, QTableWidgetItem(label))
            self.preview_table.setItem(r_i, 1, QTableWidgetItem(field))
            self.preview_table.setItem(r_i, 2, QTableWidgetItem(str(old_v)))
            self.preview_table.setItem(r_i, 3, QTableWidgetItem(str(new_v)))
            it_d = QTableWidgetItem(diff_str)
            it_d.setForeground(QColor("#6ee7b7") if diff >= 0 else QColor("#fca5a5"))
            self.preview_table.setItem(r_i, 4, it_d)

        extra = f"（仅展示前 {cap} 条）" if len(changes) > cap else ""
        self.preview_summary.setText(f"共生成 {len(changes)} 处字段变更 {extra}")
        self.btn_apply.setEnabled(len(changes) > 0)

    def run_equipment_preset(self) -> None:
        changes, apply_fn = DataStore.build_equipment_recommended_preset(self._rows, self._target_indices())
        self._populate_preview(changes, apply_fn)

    def run_price_preset(self) -> None:
        for f, cb in self.field_checks.items():
            cb.setChecked(f == "price")
        self.mode_combo.setCurrentIndex(0)
        self.spin_a.setValue(500.0)
        self.spin_b.setValue(2000.0)
        self.chk_skip_zero.setChecked(True)
        self.chk_sync_sell.setChecked(True)
        self.generate_custom_preview()

    def run_stat10_preset(self) -> None:
        for f, cb in self.field_checks.items():
            cb.setChecked(f.startswith("status.") or f in ("atk", "defense", "magic_defense", "magic_power"))
        self.mode_combo.setCurrentIndex(1)
        self.spin_a.setValue(10.0)
        self.spin_b.setValue(10.0)
        self.chk_min_one.setChecked(True)
        self.generate_custom_preview()

    def generate_custom_preview(self) -> None:
        fields = [f for f, cb in self.field_checks.items() if cb.isChecked()]
        if not fields:
            QMessageBox.information(self, "提示", "请至少勾选一个数值字段")
            return
        changes, apply_fn = DataStore.batch_tune_rows(
            self._rows,
            self._target_indices(),
            fields,
            self.mode_combo.currentData(),
            self.spin_a.value(),
            self.spin_b.value(),
            skip_zero_price=self.chk_skip_zero.isChecked(),
            sync_sell_price=self.chk_sync_sell.isChecked(),
            min_step_one=self.chk_min_one.isChecked(),
            rel_path=self._rel_path,
        )
        self._populate_preview(changes, apply_fn)

    def _on_apply(self) -> None:
        if self._pending_apply is None:
            return
        self.applied_count = self._pending_apply()
        self.accept()


# ======================================================================
# 2. TextReplaceDialog
# ======================================================================
class TextReplaceDialog(QDialog):
    """Recursive text find & replace across current file or entire category."""

    def __init__(
        self,
        store: DataStore,
        current_rel: Optional[str],
        current_data: Any,
        category_files: Sequence[str],
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("🔎 批量文本查找与替换")
        self.resize(880, 580)
        self._store = store
        self._current_rel = current_rel
        self._current_data = current_data
        self._category_files = list(category_files)
        self.current_file_replaced: Optional[Any] = None
        self.saved_overlay_files: List[str] = []

        root = QVBoxLayout(self)
        form = QFormLayout()
        self.edit_find = QLineEdit()
        self.edit_find.setPlaceholderText("输入要查找的文本（如 NPC 台词、剧情地名、道具说明词条）")
        self.edit_replace = QLineEdit()
        self.edit_replace.setPlaceholderText("替换为...")
        form.addRow("查找文本:", self.edit_find)
        form.addRow("替换为:", self.edit_replace)

        opt_row = QHBoxLayout()
        self.scope_combo = QComboBox()
        if current_rel:
            self.scope_combo.addItem(f"仅当前表 ({current_rel})", "current")
        self.scope_combo.addItem(f"当前分类全部表 ({len(self._category_files)} 张，直接保存为热更新覆盖)", "category")
        self.chk_case = QCheckBox("区分大小写")
        self.chk_case.setChecked(True)
        self.btn_preview = QPushButton("👁️ 预览匹配")
        opt_row.addWidget(self.scope_combo)
        opt_row.addWidget(self.chk_case)
        opt_row.addWidget(self.btn_preview)
        form.addRow("作用域:", opt_row)
        root.addLayout(form)

        self.summary_label = QLabel("输入查找内容后点击「预览匹配」")
        root.addWidget(self.summary_label)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["文件", "路径", "原文本", "替换后"])
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        root.addWidget(self.table)

        foot = QHBoxLayout()
        foot.addStretch()
        self.btn_cancel = QPushButton("取消")
        self.btn_exec = QPushButton("✅ 执行替换")
        self.btn_exec.setEnabled(False)
        foot.addWidget(self.btn_cancel)
        foot.addWidget(self.btn_exec)
        root.addLayout(foot)

        self._preview_results: List[Tuple[str, List[Tuple[str, str, str]], Any]] = []
        self.btn_preview.clicked.connect(self.run_preview)
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_exec.clicked.connect(self._on_execute)

    def run_preview(self) -> None:
        find_text = self.edit_find.text()
        if not find_text:
            QMessageBox.information(self, "提示", "请输入查找文本")
            return
        rep_text = self.edit_replace.text()
        cs = self.chk_case.isChecked()
        scope = self.scope_combo.currentData()

        self._preview_results.clear()
        total_rows: List[Tuple[str, str, str, str]] = []
        if scope == "current" and self._current_rel is not None:
            matches, cloned = DataStore.batch_replace_text(self._current_data, find_text, rep_text, case_sensitive=cs)
            if matches:
                self._preview_results.append((self._current_rel, matches, cloned))
                for p, old_s, new_s in matches:
                    total_rows.append((self._current_rel, p, old_s, new_s))
        else:
            for rel in self._category_files:
                try:
                    d, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                matches, cloned = DataStore.batch_replace_text(d, find_text, rep_text, case_sensitive=cs)
                if matches:
                    self._preview_results.append((rel, matches, cloned))
                    for p, old_s, new_s in matches:
                        total_rows.append((rel, p, old_s, new_s))

        shown = total_rows[:400]
        self.table.setRowCount(len(shown))
        for r_i, (rel, p, old_s, new_s) in enumerate(shown):
            self.table.setItem(r_i, 0, QTableWidgetItem(rel))
            self.table.setItem(r_i, 1, QTableWidgetItem(p))
            self.table.setItem(r_i, 2, QTableWidgetItem(old_s))
            self.table.setItem(r_i, 3, QTableWidgetItem(new_s))
        self.summary_label.setText(f"命中 {len(self._preview_results)} 个文件，共 {len(total_rows)} 处文本")
        self.btn_exec.setEnabled(len(total_rows) > 0)

    def _on_execute(self) -> None:
        if not self._preview_results:
            return
        scope = self.scope_combo.currentData()
        if scope == "current" and self._current_rel is not None:
            self.current_file_replaced = self._preview_results[0][2]
        else:
            for rel, _matches, cloned in self._preview_results:
                self._store.save_overlay(rel, cloned, note=f"batch_replace:{rel}")
                self.saved_overlay_files.append(rel)
        self.accept()


# ======================================================================
# 3. TableRecordEditorWidget
# ======================================================================
class TableRecordEditorWidget(QWidget):
    """Tabular + form/JSON inspector editor for list/dict-of-dict JSON files."""

    data_changed = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._rel_path = ""
        self._data: Any = None
        self._prod_by_id: Dict[str, Any] = {}
        self._targets: List[TableTarget] = []
        self._rows: List[Dict[str, Any]] = []
        self._dict_keys: List[str] = []
        self._filtered_indices: List[int] = []
        self._selected_row_idx: Optional[int] = None
        self._suppress_table_signals = False
        self._form_updaters: List[Callable[[], None]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)

        # Top toolbar
        bar = QHBoxLayout()
        self.target_combo = QComboBox()
        self.target_combo.setMinimumWidth(180)
        bar.addWidget(QLabel("子表:"))
        bar.addWidget(self.target_combo)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索 ID / 名称 / 描述...")
        bar.addWidget(self.search_edit, 1)

        self.filter_combo = QComboBox()
        self.filter_combo.addItem("全部", "all")
        self.filter_combo.addItem("仅显示有价格 (price > 0)", "priced")
        self.filter_combo.addItem("仅显示已修改", "modified")
        bar.addWidget(self.filter_combo)

        self.btn_add = QPushButton("＋ 新增")
        self.btn_batch = QPushButton("⚡ 批量调参")

        self.btn_edit_menu = QToolButton()
        self.btn_edit_menu.setText("☑ 勾选与编辑 ▾")
        self.btn_edit_menu.setPopupMode(QToolButton.InstantPopup)
        edit_menu = QMenu(self.btn_edit_menu)
        self.act_toggle_check = edit_menu.addAction("☑ 全选 / 反选")
        self.act_check_selected = edit_menu.addAction("☑ 勾选选中行")
        edit_menu.addSeparator()
        self.act_clone = edit_menu.addAction("📋 克隆选中行")
        self.act_variant = edit_menu.addAction("🧬 生成变体")
        self.act_linked_batch = edit_menu.addAction("🔗 勾选联动同步")
        edit_menu.addSeparator()
        self.act_del = edit_menu.addAction("🗑 删除选中/勾选")
        self.btn_edit_menu.setMenu(edit_menu)

        self.btn_more_menu = QToolButton()
        self.btn_more_menu.setText("⋯ 更多 ▾")
        self.btn_more_menu.setPopupMode(QToolButton.InstantPopup)
        more_menu = QMenu(self.btn_more_menu)
        self.act_export_tbl = more_menu.addAction("📤 导出表格")
        self.act_import_tbl = more_menu.addAction("📥 导入表格")
        more_menu.addSeparator()
        self.act_locate_game = more_menu.addAction("🎮 在运行中游戏里定位")
        self.btn_more_menu.setMenu(more_menu)

        bar.addWidget(self.btn_add)
        bar.addWidget(self.btn_batch)
        bar.addWidget(self.btn_edit_menu)
        bar.addWidget(self.btn_more_menu)
        root.addLayout(bar)

        # Splitter
        splitter = QSplitter(Qt.Horizontal)
        self.table = QTableWidget(0, 6)
        self.table.setIconSize(QSize(36, 36))
        self.table.setHorizontalHeaderLabels(["✓", "ID", "名称", "买价", "卖价", "属性/摘要"])
        hdr = self.table.horizontalHeader()
        for col, width in ((0, 36), (1, 115), (2, 190), (3, 72), (4, 72)):
            hdr.setSectionResizeMode(col, QHeaderView.Interactive)
            self.table.setColumnWidth(col, width)
        hdr.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        splitter.addWidget(self.table)

        # Right Inspector
        inspector_wrap = QWidget()
        iw_l = QVBoxLayout(inspector_wrap)
        iw_l.setContentsMargins(0, 0, 0, 0)
        iw_l.setSpacing(6)

        self.row_action_bar = QWidget()
        ra_l = QHBoxLayout(self.row_action_bar)
        ra_l.setContentsMargins(4, 2, 4, 2)
        self.chk_live_link = QCheckBox("🔗 实时联动相关属性")
        self.chk_live_link.setToolTip("勾选后，修改 HP / MP / 攻击 / 价格等属性时立即按下方公式自动映射相关属性")
        self.btn_lock_baseline = QPushButton("📌 锁定新基准")
        self.btn_lock_baseline.setToolTip("将当前面板数值锁定为新的基准，方便继续基于新值调下一项")
        self.btn_sync_now = QPushButton("🔄 同步相关属性")
        self.btn_sync_now.setToolTip("未开启实时联动时，可手动点击按公式同步")
        self.btn_reset_row = QPushButton("↺ 重置本条为默认")
        self.btn_reset_row.setToolTip("将当前选中的这一条记录还原为生产默认数值")
        ra_l.addWidget(self.chk_live_link)
        ra_l.addStretch()
        ra_l.addWidget(self.btn_lock_baseline)
        ra_l.addWidget(self.btn_sync_now)
        ra_l.addWidget(self.btn_reset_row)
        iw_l.addWidget(self.row_action_bar)

        self.inspector = QTabWidget()

        # Tab 1: Form + Editable Formula Splitter
        form_split = QSplitter(Qt.Vertical)
        self.form_scroll = QScrollArea()
        self.form_scroll.setWidgetResizable(True)
        self.form_host = QWidget()
        self.form_layout = QVBoxLayout(self.form_host)
        self.form_layout.addStretch()
        self.form_scroll.setWidget(self.form_host)
        form_split.addWidget(self.form_scroll)

        # Formula panel
        self.formula_box = QGroupBox("📐 联动计算公式（可双击修改 · 改值即自动映射）")
        fb_l = QVBoxLayout(self.formula_box)
        fb_l.setSpacing(4)
        fb_top = QHBoxLayout()
        fb_top.addWidget(QLabel("基准字段:"))
        self.formula_anchor_combo = QComboBox()
        self.formula_anchor_combo.setMinimumWidth(130)
        self.btn_recalc_formula = QPushButton("▶ 重算")
        self.btn_reset_group_formula = QPushButton("↺ 重置本项公式")
        self.btn_reset_all_formulas = QPushButton("⟲ 全局默认公式")
        self.btn_save_formula = QPushButton("💾 保存公式")
        fb_top.addWidget(self.formula_anchor_combo)
        fb_top.addStretch()
        fb_top.addWidget(self.btn_recalc_formula)
        fb_top.addWidget(self.btn_reset_group_formula)
        fb_top.addWidget(self.btn_reset_all_formulas)
        fb_top.addWidget(self.btn_save_formula)
        fb_l.addLayout(fb_top)

        var_hint = QLabel("变量: val(新值)  base(原值)  delta(增量)  ratio(倍率)  orig(目标原值)  price_new / price_orig  |  函数: round / max / min / int")
        var_hint.setStyleSheet("color:#93c5fd; font-size:11px;")
        var_hint.setWordWrap(True)
        fb_l.addWidget(var_hint)

        self.formula_table = QTableWidget(0, 4)
        self.formula_table.setHorizontalHeaderLabels(["启用", "目标属性", "计算公式（双击修改）", "效果预览"])
        fh = self.formula_table.horizontalHeader()
        fh.setSectionResizeMode(0, QHeaderView.Interactive)
        self.formula_table.setColumnWidth(0, 42)
        fh.setSectionResizeMode(1, QHeaderView.Interactive)
        self.formula_table.setColumnWidth(1, 115)
        fh.setSectionResizeMode(2, QHeaderView.Stretch)
        fh.setSectionResizeMode(3, QHeaderView.Interactive)
        self.formula_table.setColumnWidth(3, 120)
        fb_l.addWidget(self.formula_table)

        form_split.addWidget(self.formula_box)
        form_split.setSizes([380, 260])
        self.inspector.addTab(form_split, "📝 表单编辑")

        raw_tab = QWidget()
        raw_l = QVBoxLayout(raw_tab)
        self.row_json_edit = QPlainTextEdit()
        self.row_json_edit.setFont(_mono_font(11))
        self.btn_apply_row_json = QPushButton("✅ 应用单条 JSON")
        raw_l.addWidget(self.row_json_edit)
        raw_l.addWidget(self.btn_apply_row_json)
        self.inspector.addTab(raw_tab, "🧾 条目 JSON")

        iw_l.addWidget(self.inspector, 1)
        splitter.addWidget(inspector_wrap)
        splitter.setSizes([560, 460])
        root.addWidget(splitter)

        self._sync_domain: Optional[str] = None
        self._prod_data: Any = None
        self._project_root: Optional[Path] = None
        self._asset_resolver: Optional[AssetPreviewResolver] = None
        self._habitat_curve: Optional[Dict[str, Any]] = None
        self._active_vfx_player: Optional[MagicVfxPlayerWidget] = None
        self._formulas = FormulaEngine.load_formulas()
        self._row_baseline: Optional[Dict[str, Any]] = None
        self._last_anchor_field: Optional[str] = None
        self._updating_form = False
        self._suppress_formula_signals = False
        self._json_tab_dirty = True
        self._field_spinboxes: Dict[str, QSpinBox] = {}

        self._selection_timer = QTimer(self)
        self._selection_timer.setSingleShot(True)
        self._selection_timer.setInterval(40)
        self._selection_timer.timeout.connect(self._apply_selection_debounced)

        self.target_combo.currentIndexChanged.connect(self._on_target_changed)
        self.search_edit.textChanged.connect(self._refresh_table)
        self.filter_combo.currentIndexChanged.connect(self._refresh_table)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        self.table.itemChanged.connect(self._on_table_item_changed)
        self.act_toggle_check.triggered.connect(self._toggle_checks)
        self.act_check_selected.triggered.connect(self._check_selected_rows)
        self.btn_add.clicked.connect(self._add_entry)
        self.act_clone.triggered.connect(self._clone_selected_row)
        self.act_variant.triggered.connect(self._open_variant_dialog)
        self.act_del.triggered.connect(self._delete_selected)
        self.act_export_tbl.triggered.connect(self._export_table)
        self.act_import_tbl.triggered.connect(self._import_table)
        self.act_locate_game.triggered.connect(self._locate_in_game)
        self.btn_batch.clicked.connect(self.open_batch_dialog)
        self.act_linked_batch.triggered.connect(self.open_linked_batch_dialog)
        self.btn_lock_baseline.clicked.connect(self._lock_baseline)
        self.btn_sync_now.clicked.connect(self.sync_current_row_now)
        self.btn_reset_row.clicked.connect(self.reset_current_row_to_default)
        self.inspector.currentChanged.connect(self._on_inspector_tab_changed)
        self.formula_anchor_combo.currentIndexChanged.connect(self._refresh_formula_table)
        self.formula_table.itemChanged.connect(self._on_formula_table_changed)
        self.btn_recalc_formula.clicked.connect(self._recalc_from_formula_panel)
        self.btn_reset_group_formula.clicked.connect(self._reset_current_group_formulas)
        self.btn_reset_all_formulas.clicked.connect(self._reset_all_formulas)
        self.btn_save_formula.clicked.connect(self._save_formulas_preset)
        self.btn_apply_row_json.clicked.connect(self._apply_row_json)

    def set_project_root(self, project_root: Path) -> None:
        self._project_root = project_root
        self._asset_resolver = AssetPreviewResolver(project_root)
        self._habitat_curve = None

    def select_record_by_id(self, record_id: str) -> bool:
        target_id = str(record_id).strip()
        if not target_id or target_id == "-":
            return False
        for i in range(len(self._rows)):
            if self._row_id(i) == target_id:
                self.search_edit.clear()
                self.filter_combo.setCurrentIndex(0)
                if i in self._filtered_indices:
                    vis_row = self._filtered_indices.index(i)
                    self.table.selectRow(vis_row)
                    self.table.scrollToItem(self.table.item(vis_row, 1))
                    return True
        return False

    def load_data(self, rel_path: str, data: Any, prod_data: Any, targets: List[TableTarget]) -> None:
        self._rel_path = rel_path
        self._data = data
        self._prod_data = prod_data
        self._targets = targets
        self._sync_domain = DataStore.sync_domain_for(rel_path)
        has_sync = self._sync_domain is not None
        self.act_linked_batch.setVisible(has_sync)
        self.chk_live_link.setVisible(has_sync)
        self.btn_lock_baseline.setVisible(has_sync)
        self.btn_sync_now.setVisible(has_sync)
        self.formula_box.setVisible(has_sync)
        self.chk_live_link.setChecked(has_sync)

        self.target_combo.blockSignals(True)
        self.target_combo.clear()
        for t in targets:
            self.target_combo.addItem(t.label, t)
        self.target_combo.blockSignals(False)
        self._on_target_changed()

    def _on_target_changed(self) -> None:
        idx = self.target_combo.currentIndex()
        self._prod_by_id.clear()
        if idx < 0 or idx >= len(self._targets):
            self._rows = []
            self._dict_keys = []
            self._refresh_table()
            return
        target = self._targets[idx]
        self._rows, self._dict_keys = DataStore.extract_rows(self._data, target)
        if self._prod_data is not None:
            prod_rows, prod_keys = DataStore.extract_rows(self._prod_data, target)
            for i, r in enumerate(prod_rows):
                if isinstance(r, dict):
                    rid = _canonical_id(r.get("id")) or (prod_keys[i] if i < len(prod_keys) else str(i))
                    self._prod_by_id[rid] = r
        self._selected_row_idx = None
        self._refresh_table()

    def _format_price_cells(self, r: Dict[str, Any]) -> Tuple[QTableWidgetItem, QTableWidgetItem]:
        trade = DataStore.resolve_trade_state(r, self._rel_path)
        if trade["is_item_or_equip"]:
            it_price = QTableWidgetItem(trade["price_display"])
            if not trade["can_buy"]:
                it_price.setForeground(QColor("#9ca3af"))
                it_price.setToolTip(trade["price_tooltip"])
                it_price.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            it_sell = QTableWidgetItem(trade["sell_price_display"])
            if not trade["can_sell"]:
                it_sell.setForeground(QColor("#9ca3af"))
                it_sell.setToolTip(trade["sell_tooltip"])
                it_sell.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            elif "(默认)" in trade["sell_price_display"]:
                it_sell.setForeground(QColor("#93c5fd"))
                it_sell.setToolTip(trade["sell_tooltip"])
            return it_price, it_sell

        price = r.get("price", "")
        sell = r.get("sell_price", "")
        it_price = QTableWidgetItem("" if price == "" else (str(int(price)) if isinstance(price, float) and price.is_integer() else str(price)))
        it_sell = QTableWidgetItem("" if sell == "" else (str(int(sell)) if isinstance(sell, float) and sell.is_integer() else str(sell)))
        return it_price, it_sell

    def _row_id(self, idx: int) -> str:
        r = self._rows[idx]
        rid = _canonical_id(r.get("id"))
        if not rid and idx < len(self._dict_keys):
            rid = self._dict_keys[idx]
        return rid or f"#{idx}"

    @staticmethod
    def _row_name(r: Dict[str, Any]) -> str:
        for k in (
            "name",
            "name_zh",
            "name_cn",
            "display_name",
            "target_name",
            "title",
            "title_zh",
            "question",
            "product",
            "result_name",
            "remote_name_zh",
            "speaker",
            "hint",
            "line",
            "prompt",
            "label",
            "name_en",
        ):
            v = r.get(k)
            if isinstance(v, str) and v.strip():
                return v.strip()
        return ""

    def _row_summary(self, r: Dict[str, Any]) -> str:
        parts: List[str] = []
        if r.get("level") is not None:
            parts.append(f"LV{r.get('level')}")
        if r.get("boss_level") is not None:
            parts.append(f"首领Lv{r.get('boss_level')}")
        if r.get("recommended_level") is not None:
            parts.append(f"推荐Lv{r.get('recommended_level')}")
        if r.get("job_tier") is not None:
            parts.append(f"T{r.get('job_tier')}")
        if r.get("job_level_min") is not None and r.get("job_level_max") is not None:
            parts.append(f"Lv{r.get('job_level_min')}~{r.get('job_level_max')}")
        for k in ("job_id", "job_category", "role", "equip_type", "category", "rank", "location", "scope", "answer", "flag"):
            if r.get(k):
                parts.append(str(r[k]))
        if r.get("mp_cost") is not None:
            parts.append(f"MP:{r.get('mp_cost')}")
        if r.get("power") is not None:
            parts.append(f"威力:{r.get('power')}")
        st = r.get("status")
        if isinstance(st, dict) and st:
            priority_keys = [k for k in ("hp", "max_hp", "mp", "attack", "defense", "magic_attack", "speed") if k in st]
            rest_keys = [k for k in st.keys() if k not in priority_keys]
            show_keys = (priority_keys + rest_keys)[:5]
            st_s = ", ".join(
                f"{k}:{st[k]:g}" if isinstance(st[k], float) and st[k].is_integer() else f"{k}:{st[k]}"
                for k in show_keys
            )
            parts.append(st_s)
        elif r.get("atk") is not None:
            parts.append(f"atk:{r.get('atk')}")
        return " | ".join(parts)

    def _refresh_table(self) -> None:
        q = self.search_edit.text().strip().lower()
        flt = self.filter_combo.currentData()
        self._filtered_indices = []
        for i, r in enumerate(self._rows):
            if not isinstance(r, dict):
                continue
            rid = self._row_id(i)
            name = self._row_name(r)
            desc = " ".join(
                str(r.get(dk) or "")
                for dk in ("desc", "description", "lore", "question", "hint", "answer", "explanation", "role")
            )
            if q and q not in rid.lower() and q not in name.lower() and q not in desc.lower():
                continue
            if flt == "priced" and not (isinstance(r.get("price"), (int, float)) and r.get("price", 0) > 0):
                continue
            if flt == "modified":
                prod_r = self._prod_by_id.get(rid)
                if prod_r == r:
                    continue
            self._filtered_indices.append(i)

        self._suppress_table_signals = True
        self.table.setUpdatesEnabled(False)
        self.table.blockSignals(True)
        try:
            self.table.setRowCount(len(self._filtered_indices))
            resolve_icons = self._asset_resolver is not None and len(self._filtered_indices) <= 500
            has_any_icon = False
            for view_r, real_idx in enumerate(self._filtered_indices):
                r = self._rows[real_idx]
                rid = self._row_id(real_idx)
                full_name = self._row_name(r)
                disp_name = (full_name[:42] + "…") if len(full_name) > 42 else full_name
                modified = rid in self._prod_by_id and self._prod_by_id[rid] != r

                chk = QTableWidgetItem()
                chk.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
                chk.setCheckState(Qt.Unchecked)
                chk.setData(Qt.UserRole, real_idx)

                it_id = QTableWidgetItem(f"✎ {rid}" if modified else rid)
                it_id.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
                if modified:
                    it_id.setForeground(QColor("#fbbf24"))
                    it_id.setToolTip(self._row_diff_tooltip(self._prod_by_id[rid], r))
                it_name = QTableWidgetItem(disp_name)
                if full_name:
                    it_name.setToolTip(full_name)
                if resolve_icons:
                    icon = self._asset_resolver.resolve_icon(r, size=36, record_id=rid)
                    if icon is not None:
                        it_name.setIcon(icon)
                        has_any_icon = True
                it_price, it_sell = self._format_price_cells(r)
                it_sum = QTableWidgetItem(self._row_summary(r))
                it_sum.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)

                items = [chk, it_id, it_name, it_price, it_sell, it_sum]
                if modified:
                    bg = QColor("#1f2d3d")
                    for it in items:
                        it.setBackground(bg)
                for col, it in enumerate(items):
                    self.table.setItem(view_r, col, it)
            self.table.verticalHeader().setDefaultSectionSize(44 if has_any_icon else 26)
        finally:
            self.table.blockSignals(False)
            self.table.setUpdatesEnabled(True)
            self._suppress_table_signals = False

        self._selection_timer.stop()
        if self._filtered_indices:
            self.table.blockSignals(True)
            self.table.selectRow(0)
            self.table.blockSignals(False)
            self._populate_inspector(self._filtered_indices[0])
        else:
            self._clear_inspector()

    def _on_table_item_changed(self, item: QTableWidgetItem) -> None:
        if self._suppress_table_signals:
            return
        col = item.column()
        if col == 0 or col not in (2, 3, 4):
            return
        row_v = item.row()
        if row_v < 0 or row_v >= len(self._filtered_indices):
            return
        real_idx = self._filtered_indices[row_v]
        rec = self._rows[real_idx]
        txt = item.text().strip()
        if col == 2:
            key = next(
                (k for k in ("name", "name_zh", "name_cn", "display_name", "target_name", "title", "question", "hint", "line") if k in rec),
                "name",
            )
            rec[key] = txt
        elif col in (3, 4) and txt != "":
            key = "price" if col == 3 else "sell_price"
            trade = DataStore.resolve_trade_state(rec, self._rel_path)
            if trade["is_item_or_equip"]:
                if (key == "price" and not trade["can_buy"]) or (key == "sell_price" and not trade["can_sell"]):
                    self._suppress_table_signals = True
                    item.setText("--")
                    self._suppress_table_signals = False
                    return
            clean_txt = txt.replace("(默认)", "").strip()
            if clean_txt == "--":
                return
            try:
                old = rec.get(key)
                parsed = max(0.0, float(clean_txt))
                val = parsed if isinstance(old, float) else int(round(parsed))
                rec[key] = val
            except ValueError:
                return
            if (
                key == "price"
                and self._sync_domain is not None
                and self.chk_live_link.isChecked()
                and isinstance(old, (int, float))
            ):
                baseline = copy.deepcopy(rec)
                baseline[key] = old
                changes, _errs = FormulaEngine.evaluate_record(
                    baseline, self._sync_domain, "price", float(val), formulas=self._formulas
                )
                for fp, _ov, nv, _expr in changes:
                    DataStore.set_nested_num(rec, fp, nv)
        self.data_changed.emit()
        if self._selected_row_idx == real_idx:
            self._populate_inspector(real_idx)

    def _on_selection_changed(self) -> None:
        self._selection_timer.start()

    def _apply_selection_debounced(self) -> None:
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            return
        view_r = rows[-1].row()
        if 0 <= view_r < len(self._filtered_indices):
            real_idx = self._filtered_indices[view_r]
            if real_idx != self._selected_row_idx:
                self._populate_inspector(real_idx)

    def _clear_inspector(self) -> None:
        if self._active_vfx_player is not None:
            self._active_vfx_player.stop()
            self._active_vfx_player = None
        self._selected_row_idx = None
        self._row_baseline = None
        self._last_anchor_field = None
        self._field_spinboxes.clear()
        while self.form_layout.count() > 1:
            it = self.form_layout.takeAt(0)
            if it.widget():
                it.widget().deleteLater()
        self.row_json_edit.setPlainText("")

    @staticmethod
    def _is_boss_record(rec: Dict[str, Any], rel_path: str) -> bool:
        rank = str(rec.get("rank", "")).lower()
        base = rec.get("base")
        types = int(base.get("types", 0)) if isinstance(base, dict) else 0
        if rank in ("boss", "story_boss", "final_boss") or types > 0 or rec.get("boss") is True:
            return True
        if rel_path in (
            "coliseum/bosses.json",
            "static/scene/world/story_encounter_resolver.json",
            "static/scene/world/necropolis_encounter.json",
            "static/scene/world/necropolis_judgement.json",
            "static/scene/world/chrono_city.json",
            "static/data/superboss_omega_shinryu_data.json",
            "static/data/boss_campaign_catalog_data.json",
            "static/data/coliseum_league_roster.json",
            "static/data/ancient_page_monsters_data.json",
        ):
            return True
        return "boss" in rel_path.lower()

    @classmethod
    def _field_bounds(
        cls, domain: Optional[str], field_path: str, rec: Dict[str, Any], rel_path: str
    ) -> Tuple[int, int, str]:
        leaf = field_path.split(".")[-1]
        if domain == "character":
            if leaf == "level":
                return (1, 255, "角色等级上限：1 ~ 255")
            if leaf in ("hp", "max_hp"):
                return (1, 65535, "角色 HP 上限：1 ~ 65,535")
            if field_path.startswith("growth."):
                return (0, 999, "角色成长率：0 ~ 999")
            if leaf in ("mp", "max_mp", "attack", "defense", "magic_attack", "magic_defense", "speed", "spirit"):
                return (0, 9999, "角色属性上限：0 ~ 9,999")
        elif domain == "monster":
            is_boss = cls._is_boss_record(rec, rel_path)
            if is_boss:
                if leaf in ("level", "boss_level"):
                    return (1, 999, "首领等级上限：1 ~ 999（支持 600+ 级终极首领）")
                if leaf in ("hp", "max_hp"):
                    return (1, 9999999999999, "首领/隐藏Boss HP 上限：最高 10 万亿（支持 3500 亿 / 7000 亿+）")
                if leaf in ("mp", "max_mp", "attack", "atk", "defense", "def", "magic_attack", "magic_defense", "mdef", "speed", "agility", "spirit"):
                    return (0, 99999999, "首领属性上限：0 ~ 99,999,999")
            else:
                if leaf == "level":
                    return (1, 255, "普通怪物等级上限：1 ~ 255")
                if leaf in ("hp", "max_hp"):
                    return (1, 9999999, "普通怪物 HP 上限：1 ~ 9,999,999")
                if leaf in ("mp", "max_mp", "attack", "atk", "defense", "def", "magic_attack", "magic_defense", "mdef", "speed", "agility", "spirit"):
                    return (0, 999999, "普通怪物属性上限：0 ~ 999,999")
        if field_path.startswith(("status.", "reward.", "base.", "growth.")):
            return (-999999, 99999999, "")
        return (0, 99999999, "")

    @staticmethod
    def _make_num_spinbox(raw_v: float, min_v: int, max_v: int, tip: str = "") -> Any:
        is_frac_float = isinstance(raw_v, float) and not raw_v.is_integer()
        use_double = is_frac_float or max_v > 2000000000 or abs(raw_v) > 2000000000
        if use_double:
            sp: Any = QDoubleSpinBox()
            sp.setDecimals(2 if is_frac_float else 0)
            sp.setRange(float(min_v), float(max_v))
            sp.setValue(float(raw_v))
        else:
            sp = QSpinBox()
            sp.setRange(int(min_v), int(max_v))
            sp.setValue(int(round(raw_v)))
        sp.setKeyboardTracking(False)
        if tip:
            sp.setToolTip(tip)
        return sp

    def _populate_inspector(self, real_idx: int) -> None:
        self._clear_inspector()
        self._selected_row_idx = real_idx
        rec = self._rows[real_idx]
        self._row_baseline = copy.deepcopy(rec)
        self._json_tab_dirty = True
        if self.inspector.currentIndex() == 1:
            self.row_json_edit.setPlainText(format_json_text(rec, self._rel_path))
            self._json_tab_dirty = False

        # Basic fields group
        rid_str = self._row_id(real_idx)
        basic_box = QGroupBox(f"基本信息 ({rid_str})")
        form = QFormLayout(basic_box)

        prod_rec = self._prod_by_id.get(rid_str)
        if prod_rec is not None and prod_rec != rec:
            diff_tip = self._row_diff_tooltip(prod_rec, rec)
            diff_lbl = QLabel(diff_tip)
            diff_lbl.setWordWrap(True)
            diff_lbl.setStyleSheet("background:#1e293b; color:#fbbf24; padding:6px; border-radius:4px;")
            form.addRow("✎ 原版对比", diff_lbl)

        if self._asset_resolver is not None:
            pm = self._asset_resolver.resolve_pixmap(rec, size=88, record_id=rid_str)
            if pm is not None:
                prev_row = QHBoxLayout()
                img_lbl = QLabel()
                img_lbl.setPixmap(pm)
                img_lbl.setFixedSize(96, 96)
                img_lbl.setAlignment(Qt.AlignCenter)
                img_lbl.setStyleSheet("background:#0f172a; border:1px solid #334155; border-radius:6px;")
                prev_row.addWidget(img_lbl)
                meta_parts = [
                    f"ID: {rid_str}",
                    f"名称: {self._row_name(rec) or '-'}",
                ]
                lv_val = rec.get("level")
                if lv_val is None and isinstance(rec.get("status"), dict):
                    lv_val = rec["status"].get("level")
                if lv_val is None:
                    lv_val = rec.get("recommended_level")
                sub_tags: List[str] = []
                if lv_val is not None:
                    sub_tags.append(f"Lv.{lv_val}")
                for tag_k in ("job_id", "rank", "category", "source"):
                    if rec.get(tag_k):
                        sub_tags.append(str(rec[tag_k]))
                        break
                if sub_tags:
                    meta_parts.append(" · ".join(sub_tags))
                meta_lbl = QLabel("\n".join(meta_parts))
                meta_lbl.setWordWrap(True)
                prev_row.addWidget(meta_lbl, 1)
                form.addRow("头像 / 立绘", prev_row)

        if isinstance(rec.get("visual"), dict) and isinstance(rec["visual"].get("texture_path"), str):
            vis_dict = rec["visual"]
            ed_vis = QLineEdit(vis_dict["texture_path"])

            def _on_vis_path_changed(val: str, vd: Dict[str, Any] = vis_dict, row_i: int = real_idx) -> None:
                self._update_scalar(vd, "texture_path", val)
                self._refresh_table_row_icon(row_i)

            ed_vis.textChanged.connect(_on_vis_path_changed)
            if self._asset_resolver is not None:
                row_w = QWidget()
                rl = QHBoxLayout(row_w)
                rl.setContentsMargins(0, 0, 0, 0)
                pick_btn = QPushButton("🖼 挑图")
                pick_btn.clicked.connect(lambda _=False, line=ed_vis: self._pick_asset_for_line(line))
                rl.addWidget(ed_vis, 1)
                rl.addWidget(pick_btn)
                form.addRow("visual.texture_path", row_w)
            else:
                form.addRow("visual.texture_path", ed_vis)

        for key in (
            "name",
            "name_zh",
            "name_cn",
            "name_en",
            "remote_name_zh",
            "target_name",
            "title",
            "role",
            "job_id",
            "job_category",
            "magic_affinity",
            "ability_summary",
            "job_skill_summary",
            "equip_type",
            "category",
            "rarity",
            "scope",
            "answer",
            "flag",
            "speaker",
            "product",
            "hint",
            "line",
            "location",
            "source",
            *IMAGE_FIELDS,
            "sound",
            "sfx",
            "bgm",
            "audio",
            "attack_sfx_path",
        ):
            if key in rec and isinstance(rec[key], str):
                ed = QLineEdit(rec[key])
                ed.textChanged.connect(lambda val, k=key, r=rec: self._update_scalar(r, k, val))
                if key in IMAGE_FIELDS and self._asset_resolver is not None:
                    row_w = QWidget()
                    rl = QHBoxLayout(row_w)
                    rl.setContentsMargins(0, 0, 0, 0)
                    pick_btn = QPushButton("🖼 挑图")
                    pick_btn.clicked.connect(lambda _=False, line=ed: self._pick_asset_for_line(line))
                    rl.addWidget(ed, 1)
                    rl.addWidget(pick_btn)
                    form.addRow(key, row_w)
                elif key in ("sound", "sfx", "bgm", "audio", "attack_sfx_path"):
                    row_w = QWidget()
                    rl = QHBoxLayout(row_w)
                    rl.setContentsMargins(0, 0, 0, 0)
                    play_btn = QPushButton("🔊 试听")
                    stop_btn = QPushButton("⏹")
                    play_btn.clicked.connect(lambda _=False, line=ed: self._preview_audio(line.text()))
                    stop_btn.clicked.connect(AudioPreviewPlayer.stop)
                    rl.addWidget(ed, 1)
                    rl.addWidget(play_btn)
                    rl.addWidget(stop_btn)
                    form.addRow(key, row_w)
                else:
                    form.addRow(key, ed)

        vfx_frames = find_magic_frames(self._project_root, rec)
        if vfx_frames:
            vfx_box = QGroupBox("🎬 魔法特效序列帧预览")
            vl = QVBoxLayout(vfx_box)
            self._active_vfx_player = MagicVfxPlayerWidget(vfx_frames)
            vl.addWidget(self._active_vfx_player)
            form.addRow(vfx_box)

        for key in (
            "level",
            "recommended_level",
            "boss_level",
            "hp",
            "max_hp",
            "mp",
            "max_mp",
            "attack",
            "magic_attack",
            "speed",
            "agility",
            "spirit",
            "job_tier",
            "job_level_min",
            "job_level_max",
            "default_job_level",
            "ap_base",
            "ap_linear_growth",
            "ap_curve_growth",
            "ap_tier_multiplier",
            "mp_cost",
            "power",
            "number",
            "answer_index",
            "price",
            "sell_price",
            "atk",
            "defense",
            "magic_defense",
            "magic_power",
        ):
            if key in rec and isinstance(rec[key], (int, float)) and not isinstance(rec[key], bool):
                raw_v = rec[key]
                min_v, max_v, tip = self._field_bounds(self._sync_domain, key, rec, self._rel_path)
                sp = self._make_num_spinbox(raw_v, min_v, max_v, tip)
                sp.valueChanged.connect(lambda val, k=key, r=rec, fp=key: self._update_num(r, k, val, fp))
                self._field_spinboxes[key] = sp
                form.addRow(key, sp)

        trade_info = DataStore.resolve_trade_state(rec, self._rel_path)
        if trade_info["is_item_or_equip"]:
            self._trade_status_lbl = QLabel(trade_info["status_text"])
            self._trade_status_lbl.setStyleSheet(
                "color:#fbbf24;" if not (trade_info["can_buy"] and trade_info["can_sell"]) else "color:#6ee7b7;"
            )
            form.addRow("交易状态", self._trade_status_lbl)
            self._apply_trade_state_ui(rec, trade_info)
        else:
            self._trade_status_lbl = None

        for key in ("buyable", "sellable", "tradeable"):
            if key in rec and isinstance(rec[key], bool):
                cb = QCheckBox()
                cb.setChecked(rec[key])
                cb.toggled.connect(lambda val, k=key, r=rec: self._on_trade_flag_toggled(r, k, val))
                form.addRow(key, cb)

        for key in ("desc", "description", "lore", "question", "explanation", "prompt"):
            if key in rec and isinstance(rec[key], str):
                te = QPlainTextEdit(rec[key])
                te.setMaximumHeight(85)
                te.textChanged.connect(lambda k=key, r=rec, w=te: self._update_scalar(r, k, w.toPlainText()))
                form.addRow(key, te)

        self.form_layout.insertWidget(0, basic_box)

        # Nested numeric dict (status / reward / base / growth)
        pos = 1
        for group_key in ("status", "reward", "base", "growth"):
            sub = rec.get(group_key)
            if isinstance(sub, dict):
                g_box = QGroupBox(f"{group_key} 数值")
                g_form = QFormLayout(g_box)
                for sk, sv in sub.items():
                    if isinstance(sv, (int, float)) and not isinstance(sv, bool):
                        fp = f"{group_key}.{sk}"
                        min_v, max_v, tip = self._field_bounds(self._sync_domain, fp, rec, self._rel_path)
                        sp = self._make_num_spinbox(sv, min_v, max_v, tip)
                        sp.valueChanged.connect(lambda val, d=sub, k=sk, fpath=fp: self._update_num(d, k, val, fpath))
                        self._field_spinboxes[fp] = sp
                        g_form.addRow(sk, sp)
                add_stat_btn = QPushButton(f"＋ 添加 {group_key} 属性")
                add_stat_btn.clicked.connect(lambda _=False, d=sub, idx=real_idx: self._add_sub_stat(d, idx))
                g_form.addRow(add_stat_btn)
                self.form_layout.insertWidget(pos, g_box)
                pos += 1

        if self._sync_domain is not None:
            self._populate_formula_anchors(rec)
            self._refresh_formula_table()

        # Live HabitatStatProfile preview for habitat monster records
        if "model" in rec and "level" in rec and "art" in rec and self._project_root is not None:
            if self._habitat_curve is None:
                self._habitat_curve = load_habitat_curve(DataStore(self._project_root))
            prof = compute_habitat_stat_profile(rec, self._habitat_curve)
            st = prof["status"]
            rw = prof["reward"]
            hab_box = QGroupBox("📊 万象最终分化属性预览（与战斗/图鉴 100% 同步）")
            hl = QVBoxLayout(hab_box)
            info = QLabel(
                f"Lv.{st['level']}  |  HP {st['hp']}  MP {st['mp']}  |  "
                f"攻 {st['attack']}  防 {st['defense']}  魔攻 {st['magic_attack']}  魔防 {st['magic_defense']}  "
                f"速 {st['speed']}  精 {st['spirit']}\n"
                f"收益：EXP {rw['exp']} · 金币 {rw['gold']} · AP {rw['ap']}"
            )
            info.setWordWrap(True)
            info.setStyleSheet("color:#7dd3fc;")
            hl.addWidget(info)
            self.form_layout.insertWidget(pos, hab_box)
            pos += 1

    def _on_inspector_tab_changed(self, idx: int) -> None:
        if idx == 1 and self._json_tab_dirty and self._selected_row_idx is not None:
            self.row_json_edit.setPlainText(format_json_text(self._rows[self._selected_row_idx], self._rel_path))
            self._json_tab_dirty = False

    def _populate_formula_anchors(self, rec: Dict[str, Any]) -> None:
        fields = DataStore.collect_numeric_fields([rec])
        preferred = ["status.hp", "status.max_hp", "status.mp", "status.max_mp", "status.attack", "price", "atk"]
        ordered = [f for f in preferred if f in fields] + [f for f in fields if f not in preferred]
        self.formula_anchor_combo.blockSignals(True)
        cur = self.formula_anchor_combo.currentData()
        self.formula_anchor_combo.clear()
        for f in ordered:
            self.formula_anchor_combo.addItem(f, f)
        if cur and cur in ordered:
            self.formula_anchor_combo.setCurrentIndex(ordered.index(cur))
        elif ordered:
            self.formula_anchor_combo.setCurrentIndex(0)
            self._last_anchor_field = ordered[0]
        self.formula_anchor_combo.blockSignals(False)

    def _refresh_formula_table(self) -> None:
        if self._sync_domain is None or self._selected_row_idx is None or self._row_baseline is None:
            self.formula_table.setRowCount(0)
            return
        anchor = self.formula_anchor_combo.currentData()
        if not anchor:
            self.formula_table.setRowCount(0)
            return
        rec = self._rows[self._selected_row_idx]
        cur_anchor_val = DataStore.get_nested_num(rec, anchor)
        if cur_anchor_val is None:
            cur_anchor_val = 0

        raw_rules = FormulaEngine.rules_for(self._formulas, self._sync_domain, anchor)
        expanded = FormulaEngine.expand_rules_for_record(self._row_baseline, self._sync_domain, anchor, raw_rules)
        changes, errs = FormulaEngine.evaluate_record(
            self._row_baseline,
            self._sync_domain,
            anchor,
            float(cur_anchor_val),
            formulas=self._formulas,
        )
        change_map = {fp: (ov, nv) for fp, ov, nv, _ in changes}
        err_map = dict(errs)

        self._suppress_formula_signals = True
        self.formula_table.setUpdatesEnabled(False)
        try:
            self.formula_table.setRowCount(len(expanded))
            for r_i, rule in enumerate(expanded):
                tgt = str(rule["target"])
                chk = QTableWidgetItem()
                chk.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
                chk.setCheckState(Qt.Checked if rule.get("enabled", True) else Qt.Unchecked)
                chk.setData(Qt.UserRole, tgt)

                it_tgt = QTableWidgetItem(tgt)
                it_tgt.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)

                it_expr = QTableWidgetItem(str(rule.get("expr", "")))
                if tgt in err_map:
                    prev_text = f"❌ {err_map[tgt]}"
                    it_prev = QTableWidgetItem(prev_text)
                    it_prev.setForeground(QColor("#fca5a5"))
                elif tgt in change_map:
                    ov, nv = change_map[tgt]
                    it_prev = QTableWidgetItem(f"{ov} → {nv}")
                    it_prev.setForeground(QColor("#6ee7b7"))
                else:
                    ov = DataStore.get_nested_num(self._row_baseline, tgt)
                    it_prev = QTableWidgetItem(f"{ov} (未变)")
                    it_prev.setForeground(QColor("#9ca3af"))
                it_prev.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)

                self.formula_table.setItem(r_i, 0, chk)
                self.formula_table.setItem(r_i, 1, it_tgt)
                self.formula_table.setItem(r_i, 2, it_expr)
                self.formula_table.setItem(r_i, 3, it_prev)
        finally:
            self.formula_table.setUpdatesEnabled(True)
            self._suppress_formula_signals = False

    def _on_formula_table_changed(self, item: QTableWidgetItem) -> None:
        if self._suppress_formula_signals or self._sync_domain is None:
            return
        row = item.row()
        col = item.column()
        if col not in (0, 2):
            return
        anchor = self.formula_anchor_combo.currentData()
        if not anchor:
            return
        tgt_item = self.formula_table.item(row, 1)
        if tgt_item is None:
            return
        tgt = tgt_item.text()
        grp = FormulaEngine.anchor_group(self._sync_domain, anchor)
        rules = self._formulas.setdefault(self._sync_domain, {}).setdefault(grp, [])

        # Find exact rule or expand wildcard status.* into concrete rules if editing a specific status field.
        matched_rule = next((r for r in rules if r.get("target") == tgt), None)
        if matched_rule is None:
            matched_rule = {"target": tgt, "expr": self.formula_table.item(row, 2).text(), "enabled": True, "min_val": 0, "max_val": None}
            rules.append(matched_rule)

        if col == 0:
            matched_rule["enabled"] = (item.checkState() == Qt.Checked)
        else:
            new_expr = item.text().strip()
            _, err = eval_formula(new_expr, {"val": 100.0, "base": 50.0, "delta": 50.0, "ratio": 2.0, "orig": 10.0})
            if err is not None:
                prev_it = self.formula_table.item(row, 3)
                if prev_it:
                    prev_it.setText(f"❌ {err}")
                    prev_it.setForeground(QColor("#fca5a5"))
                return
            matched_rule["expr"] = new_expr

        self._recalc_from_formula_panel()

    def _recalc_from_formula_panel(self) -> None:
        if self._selected_row_idx is None or self._sync_domain is None or self._row_baseline is None:
            return
        anchor = self.formula_anchor_combo.currentData()
        if not anchor:
            return
        rec = self._rows[self._selected_row_idx]
        cur_val = DataStore.get_nested_num(rec, anchor)
        if cur_val is None:
            return
        changes, _errs = FormulaEngine.evaluate_record(
            self._row_baseline,
            self._sync_domain,
            anchor,
            float(cur_val),
            formulas=self._formulas,
        )
        if self.chk_live_link.isChecked() and changes:
            self._apply_linked_changes_to_selected([(fp, ov, nv) for fp, ov, nv, _ in changes])
            self.data_changed.emit()
            self._sync_selected_row_summary()
        self._refresh_formula_table()

    def _lock_baseline(self) -> None:
        if self._selected_row_idx is None:
            return
        self._row_baseline = copy.deepcopy(self._rows[self._selected_row_idx])
        self._refresh_formula_table()

    def _reset_current_group_formulas(self) -> None:
        if self._sync_domain is None:
            return
        anchor = self.formula_anchor_combo.currentData()
        if not anchor:
            return
        FormulaEngine.reset_formula_group(self._formulas, self._sync_domain, anchor)
        self._recalc_from_formula_panel()

    def _reset_all_formulas(self) -> None:
        if QMessageBox.question(self, "全局默认公式", "确定把所有分类（装备/怪物/角色）的联动公式都恢复为出厂默认吗？") != QMessageBox.Yes:
            return
        self._formulas = FormulaEngine.reset_formulas()
        self._recalc_from_formula_panel()

    def reset_current_row_to_default(self) -> None:
        if self._selected_row_idx is None:
            return
        rid = self._row_id(self._selected_row_idx)
        orig = self._prod_by_id.get(rid)
        if orig is None:
            QMessageBox.information(self, "提示", f"条目 {rid} 是新增条目，没有对应的生产默认值。")
            return
        restored = copy.deepcopy(orig)
        target = self._targets[self.target_combo.currentIndex()] if self._targets else None
        if target is not None and target.kind == "dict_map":
            key = self._dict_keys[self._selected_row_idx]
            self._data[target.key][key] = restored
            self._rows[self._selected_row_idx] = restored
        elif target is not None and target.kind == "single_dict":
            self._data.clear()
            self._data.update(restored)
        else:
            self._rows[self._selected_row_idx] = restored
        self._populate_inspector(self._selected_row_idx)
        self._sync_selected_row_summary()
        self.data_changed.emit()

    def _save_formulas_preset(self) -> None:
        FormulaEngine.save_formulas(self._formulas)
        QMessageBox.information(self, "已保存", "当前联动计算公式已保存，下次启动自动生效。")

    def _apply_trade_state_ui(self, rec: Dict[str, Any], trade_info: Optional[Dict[str, Any]] = None) -> None:
        if trade_info is None:
            trade_info = DataStore.resolve_trade_state(rec, self._rel_path)
        if not trade_info["is_item_or_equip"]:
            return
        if getattr(self, "_trade_status_lbl", None) is not None:
            self._trade_status_lbl.setText(trade_info["status_text"])
            self._trade_status_lbl.setStyleSheet(
                "color:#fbbf24;" if not (trade_info["can_buy"] and trade_info["can_sell"]) else "color:#6ee7b7;"
            )
        p_sp = self._field_spinboxes.get("price")
        if p_sp is not None:
            p_sp.setEnabled(trade_info["can_buy"])
            if not trade_info["can_buy"]:
                p_sp.setSpecialValueText("-- (不可购买)")
                p_sp.setToolTip(trade_info["price_tooltip"])
            else:
                p_sp.setSpecialValueText("")
                p_sp.setToolTip("")
        s_sp = self._field_spinboxes.get("sell_price")
        if s_sp is not None:
            s_sp.setEnabled(trade_info["can_sell"])
            if not trade_info["can_sell"]:
                s_sp.setSpecialValueText("-- (不可出售)")
                s_sp.setToolTip(trade_info["sell_tooltip"])
            else:
                s_sp.setSpecialValueText("")
                s_sp.setToolTip("")

    def _on_trade_flag_toggled(self, target: Dict[str, Any], key: str, val: bool) -> None:
        if self._updating_form:
            return
        target[key] = val
        self._apply_trade_state_ui(target)
        self.data_changed.emit()
        self._sync_selected_row_summary()

    def _update_scalar(self, target: Dict[str, Any], key: str, val: Any) -> None:
        if self._updating_form:
            return
        target[key] = val
        if key in ("category", "item_category", "sub_category"):
            self._apply_trade_state_ui(target)
        self.data_changed.emit()
        self._sync_selected_row_summary()

    def _apply_linked_changes_to_selected(self, linked: List[Tuple[str, Any, Any]]) -> None:
        if self._selected_row_idx is None or not linked:
            return
        rec = self._rows[self._selected_row_idx]
        self._updating_form = True
        try:
            for fp, _ov, nv in linked:
                DataStore.set_nested_num(rec, fp, nv)
                sp = self._field_spinboxes.get(fp)
                if sp is not None:
                    sp.blockSignals(True)
                    if isinstance(sp, QDoubleSpinBox):
                        sp.setValue(float(nv))
                    else:
                        sp.setValue(int(round(nv)))
                    sp.blockSignals(False)
        finally:
            self._updating_form = False

    def _update_num(self, target: Dict[str, Any], key: str, val: float, field_path: str = "") -> None:
        if self._updating_form:
            return
        old = target.get(key)
        new_val = float(val) if isinstance(old, float) else int(round(val))
        target[key] = new_val

        if (
            self._sync_domain is not None
            and self.chk_live_link.isChecked()
            and self._selected_row_idx is not None
            and field_path
            and isinstance(old, (int, float))
        ):
            rec = self._rows[self._selected_row_idx]
            # Switching anchor field commits previous edits into _row_baseline so they aren't overwritten.
            if self._last_anchor_field and self._last_anchor_field != field_path:
                self._row_baseline = copy.deepcopy(rec)
                # Keep baseline's anchor at old value so delta/ratio reflects the edit just made.
                DataStore.set_nested_num(self._row_baseline, field_path, old)

            self._last_anchor_field = field_path
            if self._row_baseline is None:
                self._row_baseline = copy.deepcopy(rec)
                DataStore.set_nested_num(self._row_baseline, field_path, old)

            if self.formula_anchor_combo.currentData() != field_path:
                idx = self.formula_anchor_combo.findData(field_path)
                if idx >= 0:
                    self.formula_anchor_combo.blockSignals(True)
                    self.formula_anchor_combo.setCurrentIndex(idx)
                    self.formula_anchor_combo.blockSignals(False)

            changes, _errs = FormulaEngine.evaluate_record(
                self._row_baseline,
                self._sync_domain,
                field_path,
                float(new_val),
                formulas=self._formulas,
            )
            self._apply_linked_changes_to_selected([(fp, ov, nv) for fp, ov, nv, _ in changes])
            self._refresh_formula_table()
        elif field_path:
            self._last_anchor_field = field_path

        self.data_changed.emit()
        self._sync_selected_row_summary()

    def sync_current_row_now(self) -> None:
        if self._selected_row_idx is None or self._sync_domain is None or self._row_baseline is None:
            return
        rec = self._rows[self._selected_row_idx]
        anchor = self._last_anchor_field
        old_val: Optional[Any] = None
        new_val: Optional[Any] = None

        if anchor:
            ov = DataStore.get_nested_num(self._row_baseline, anchor)
            nv = DataStore.get_nested_num(rec, anchor)
            if ov is not None and nv is not None and ov != nv:
                old_val, new_val = ov, nv

        if old_val is None:
            for candidate in DataStore.collect_numeric_fields([rec]):
                ov = DataStore.get_nested_num(self._row_baseline, candidate)
                nv = DataStore.get_nested_num(rec, candidate)
                if ov is not None and nv is not None and ov != nv:
                    anchor, old_val, new_val = candidate, ov, nv
                    break

        if not anchor or old_val is None or new_val is None:
            QMessageBox.information(self, "提示", "请先修改当前条目的任意基准属性（如 HP / 攻击 / 价格），再点击「同步相关属性」。")
            return

        linked = DataStore.compute_linked_sync(
            self._row_baseline, anchor, float(old_val), float(new_val), self._sync_domain, formulas=self._formulas
        )
        if not linked:
            QMessageBox.information(self, "提示", "当前修改未产生可联动的相关属性变化。")
            return

        preview_lines = [f"基准属性 {anchor}: {old_val} → {new_val}", ""]
        for fp, ov, nv in linked[:16]:
            preview_lines.append(f"• {fp}: {ov} → {nv}")
        if len(linked) > 16:
            preview_lines.append(f"... 共 {len(linked)} 项")

        if QMessageBox.question(self, "确认同步相关属性", "\n".join(preview_lines)) != QMessageBox.Yes:
            return
        self._apply_linked_changes_to_selected(linked)
        self._row_baseline = copy.deepcopy(rec)
        self.data_changed.emit()
        self._sync_selected_row_summary()

    def _sync_selected_row_summary(self) -> None:
        if self._selected_row_idx is None:
            return
        self._json_tab_dirty = True
        if self.inspector.currentIndex() == 1:
            self.row_json_edit.setPlainText(format_json_text(self._rows[self._selected_row_idx], self._rel_path))
            self._json_tab_dirty = False
        rows = self.table.selectionModel().selectedRows()
        if rows:
            vr = rows[-1].row()
            r = self._rows[self._selected_row_idx]
            self._suppress_table_signals = True
            if self.table.item(vr, 5):
                self.table.item(vr, 5).setText(self._row_summary(r))
            it_p, it_s = self._format_price_cells(r)
            if self.table.item(vr, 3):
                self.table.setItem(vr, 3, it_p)
            if self.table.item(vr, 4):
                self.table.setItem(vr, 4, it_s)
            self._suppress_table_signals = False

    def _add_sub_stat(self, sub: Dict[str, Any], real_idx: int) -> None:
        key, ok = QInputDialog.getText(self, "新增属性", "输入属性名（如 attack / defense / speed / evasion）:")
        if not ok or not key.strip():
            return
        sub[key.strip()] = 0
        self.data_changed.emit()
        self._populate_inspector(real_idx)

    def _apply_row_json(self) -> None:
        if self._selected_row_idx is None:
            return
        try:
            parsed = json.loads(self.row_json_edit.toPlainText())
        except json.JSONDecodeError as e:
            QMessageBox.warning(self, "JSON 语法错误", f"第 {e.lineno} 行：{e.msg}")
            return
        if not isinstance(parsed, dict):
            QMessageBox.warning(self, "格式错误", "单条记录必须是 JSON 对象")
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            key = self._dict_keys[self._selected_row_idx]
            self._data[target.key][key] = parsed
            self._rows[self._selected_row_idx] = parsed
        else:
            self._rows[self._selected_row_idx] = parsed
        self.data_changed.emit()
        self._refresh_table()

    def _toggle_checks(self) -> None:
        self._suppress_table_signals = True
        self.table.setUpdatesEnabled(False)
        self.table.blockSignals(True)
        try:
            any_unchecked = any(
                self.table.item(r, 0).checkState() == Qt.Unchecked
                for r in range(self.table.rowCount())
            )
            state = Qt.Checked if any_unchecked else Qt.Unchecked
            for r in range(self.table.rowCount()):
                self.table.item(r, 0).setCheckState(state)
        finally:
            self.table.blockSignals(False)
            self.table.setUpdatesEnabled(True)
            self._suppress_table_signals = False

    def _check_selected_rows(self) -> None:
        selected = [idx.row() for idx in self.table.selectionModel().selectedRows()]
        if not selected:
            return
        self._suppress_table_signals = True
        self.table.setUpdatesEnabled(False)
        self.table.blockSignals(True)
        try:
            for vr in selected:
                it = self.table.item(vr, 0)
                if it is not None:
                    it.setCheckState(Qt.Checked)
        finally:
            self.table.blockSignals(False)
            self.table.setUpdatesEnabled(True)
            self._suppress_table_signals = False

    def _selected_real_indices(self) -> List[int]:
        out: List[int] = []
        for idx in self.table.selectionModel().selectedRows():
            vr = idx.row()
            if 0 <= vr < len(self._filtered_indices):
                out.append(self._filtered_indices[vr])
        return out

    def _checked_indices(self) -> List[int]:
        out: List[int] = []
        for r in range(self.table.rowCount()):
            it = self.table.item(r, 0)
            if it and it.checkState() == Qt.Checked:
                out.append(int(it.data(Qt.UserRole)))
        return out

    def _add_entry(self) -> None:
        target = self._targets[self.target_combo.currentIndex()] if self._targets else None
        if target is None:
            return
        if target.kind == "dict_map":
            new_key, ok = QInputDialog.getText(self, "新增字典条目", "输入新条目键名 (id):")
            if not ok or not new_key.strip():
                return
            k = new_key.strip()
            if k in self._data[target.key]:
                QMessageBox.warning(self, "重复", f"键 {k} 已存在")
                return
            template = copy.deepcopy(self._rows[0]) if self._rows else {"id": k, "name": "新条目"}
            if "id" in template:
                template["id"] = k
            self._data[target.key][k] = template
        else:
            template = copy.deepcopy(self._rows[-1]) if self._rows else {"id": "new_item", "name": "新条目"}
            if isinstance(template.get("id"), (int, float)):
                max_id = max((int(r["id"]) for r in self._rows if isinstance(r.get("id"), (int, float))), default=0)
                template["id"] = preserve_num(template["id"], max_id + 1)
            elif "id" in template:
                template["id"] = f"{template['id']}_copy"
            if "name" in template:
                template["name"] = f"{template['name']} (副本)"
            self._rows.append(template)
        self.data_changed.emit()
        self._on_target_changed()

    def _delete_selected(self) -> None:
        if self._selected_row_idx is None:
            return
        rid = self._row_id(self._selected_row_idx)
        if QMessageBox.question(self, "确认删除", f"确定删除条目 {rid} 吗？") != QMessageBox.Yes:
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            del self._data[target.key][self._dict_keys[self._selected_row_idx]]
        else:
            del self._rows[self._selected_row_idx]
        self.data_changed.emit()
        self._on_target_changed()

    def open_batch_dialog(self) -> None:
        if not self._rows:
            return
        dlg = BatchTuneDialog(self._rows, self._filtered_indices, self._checked_indices(), self, rel_path=self._rel_path)
        if dlg.exec_() == QDialog.Accepted and dlg.applied_count > 0:
            self.data_changed.emit()
            self._refresh_table()

    def _refresh_table_row_icon(self, real_idx: int) -> None:
        if self._asset_resolver is None or real_idx not in self._filtered_indices:
            return
        view_r = self._filtered_indices.index(real_idx)
        it_name = self.table.item(view_r, 2)
        if it_name is None:
            return
        icon = self._asset_resolver.resolve_icon(self._rows[real_idx], size=36, record_id=self._row_id(real_idx))
        it_name.setIcon(icon if icon is not None else QIcon())

    @staticmethod
    def _row_diff_tooltip(old_r: Dict[str, Any], new_r: Dict[str, Any]) -> str:
        diffs: List[str] = []
        for k in sorted(set(old_r.keys()) | set(new_r.keys())):
            ov, nv = old_r.get(k), new_r.get(k)
            if ov == nv:
                continue
            if isinstance(ov, dict) and isinstance(nv, dict):
                for sk in sorted(set(ov.keys()) | set(nv.keys())):
                    if ov.get(sk) != nv.get(sk):
                        diffs.append(f"{k}.{sk}: {ov.get(sk)} -> {nv.get(sk)}")
            else:
                diffs.append(f"{k}: {ov} -> {nv}")
            if len(diffs) >= 10:
                break
        return "\n".join(diffs) or "已相对生产原版修改"

    def _pick_asset_for_line(self, line: QLineEdit) -> None:
        if self._asset_resolver is None:
            return
        dlg = AssetPickerDialog(self._asset_resolver, line.text(), self)
        if dlg.exec_() == QDialog.Accepted and dlg.selected_value is not None:
            line.setText(dlg.selected_value)

    def _preview_audio(self, raw_val: str) -> None:
        path = AudioPreviewPlayer.resolve_audio_path(self._project_root, raw_val)
        if path is None:
            QMessageBox.information(self, "未找到音频", f"无法定位音频文件：{raw_val}")
            return
        ok, msg = AudioPreviewPlayer.play(path)
        if not ok:
            QMessageBox.warning(self, "试听失败", msg)

    def _clone_selected_row(self) -> None:
        if self._selected_row_idx is None:
            QMessageBox.information(self, "提示", "请先选中要克隆的行。")
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            QMessageBox.information(self, "提示", "字典映射表请使用「＋ 新增」输入新键名。")
            return
        cloned = copy.deepcopy(self._rows[self._selected_row_idx])
        cloned["id"] = next_unique_id(cloned.get("id"), self._rows, offset=1)
        if isinstance(cloned.get("name"), str):
            cloned["name"] = f"{cloned['name']} (克隆)"
        elif isinstance(cloned.get("title"), str):
            cloned["title"] = f"{cloned['title']} (克隆)"
        self._rows.insert(self._selected_row_idx + 1, cloned)
        self.data_changed.emit()
        self._on_target_changed()
        self.select_record_by_id(str(cloned.get("id", "")))

    def _open_variant_dialog(self) -> None:
        if self._selected_row_idx is None:
            QMessageBox.information(self, "提示", "请先选中一条记录作为变体模板。")
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            QMessageBox.information(self, "提示", "批量变体生成仅支持数组列表表。")
            return
        dlg = BatchVariantDialog(self._rows[self._selected_row_idx], self._rows, self)
        if dlg.exec_() == QDialog.Accepted and dlg.generated_rows:
            self._rows.extend(dlg.generated_rows)
            self.data_changed.emit()
            self._on_target_changed()

    def _export_table(self) -> None:
        if not self._rows:
            return
        default_name = Path(self._rel_path or "export").stem + ".xlsx"
        path, _ = QFileDialog.getSaveFileName(self, "导出表格到 Excel / CSV", default_name, "Excel (*.xlsx);;CSV (*.csv)")
        if not path:
            return
        cnt = export_rows_to_file(self._rows, Path(path))
        QMessageBox.information(self, "导出成功", f"已导出 {cnt} 条记录到：\n{path}")

    def _import_table(self) -> None:
        if not self._rows:
            return
        path, _ = QFileDialog.getOpenFileName(self, "从 Excel / CSV 导入并合并", "", "Excel / CSV (*.xlsx *.csv)")
        if not path:
            return
        try:
            updated, added, preview = import_rows_from_file(Path(path), self._rows)
        except Exception as e:
            QMessageBox.warning(self, "导入失败", str(e))
            return
        if updated == 0 and added == 0:
            QMessageBox.information(self, "无变更", "导入文件中没有检测到匹配的 ID 改动或新行。")
            return
        self.data_changed.emit()
        self._on_target_changed()
        summary = f"已更新 {updated} 条，新增 {added} 条：\n\n" + "\n".join(preview)
        QMessageBox.information(self, "导入合并完成", summary)

    def _locate_in_game(self) -> None:
        if self._project_root is None:
            return
        query = ""
        if self._selected_row_idx is not None:
            rec = self._rows[self._selected_row_idx]
            query = str(rec.get("name") or rec.get("id") or "")
        send_dev_command(self._project_root, "open_monster_list", {"query": query})
        QMessageBox.information(self, "已发送联调指令", f"已通知运行中的 Godot 游戏打开图鉴并定位：{query or '全部'}\n（需游戏处于主标题界面且已开启开发热重载）")

    def open_linked_batch_dialog(self) -> None:
        if not self._rows or self._sync_domain is None:
            return
        dlg = LinkedSyncDialog(
            self._rows,
            self._filtered_indices,
            self._checked_indices(),
            self._selected_real_indices(),
            self._sync_domain,
            self._formulas,
            self,
        )
        if dlg.exec_() == QDialog.Accepted and dlg.applied_count > 0:
            self.data_changed.emit()
            self._refresh_table()

    def _refresh_table_row_icon(self, real_idx: int) -> None:
        if self._asset_resolver is None or real_idx not in self._filtered_indices:
            return
        view_r = self._filtered_indices.index(real_idx)
        it_name = self.table.item(view_r, 2)
        if it_name is None:
            return
        icon = self._asset_resolver.resolve_icon(self._rows[real_idx], size=36, record_id=self._row_id(real_idx))
        it_name.setIcon(icon if icon is not None else QIcon())

    @staticmethod
    def _row_diff_tooltip(old_r: Dict[str, Any], new_r: Dict[str, Any]) -> str:
        diffs: List[str] = []
        for k in sorted(set(old_r.keys()) | set(new_r.keys())):
            ov, nv = old_r.get(k), new_r.get(k)
            if ov == nv:
                continue
            if isinstance(ov, dict) and isinstance(nv, dict):
                for sk in sorted(set(ov.keys()) | set(nv.keys())):
                    if ov.get(sk) != nv.get(sk):
                        diffs.append(f"{k}.{sk}: {ov.get(sk)} -> {nv.get(sk)}")
            else:
                diffs.append(f"{k}: {ov} -> {nv}")
            if len(diffs) >= 10:
                break
        return "\n".join(diffs) or "已相对生产原版修改"

    def _pick_asset_for_line(self, line: QLineEdit) -> None:
        if self._asset_resolver is None:
            return
        dlg = AssetPickerDialog(self._asset_resolver, line.text(), self)
        if dlg.exec_() == QDialog.Accepted and dlg.selected_value is not None:
            line.setText(dlg.selected_value)

    def _preview_audio(self, raw_val: str) -> None:
        path = AudioPreviewPlayer.resolve_audio_path(self._project_root, raw_val)
        if path is None:
            QMessageBox.information(self, "未找到音频", f"无法定位音频文件：{raw_val}")
            return
        ok, msg = AudioPreviewPlayer.play(path)
        if not ok:
            QMessageBox.warning(self, "试听失败", msg)

    def _clone_selected_row(self) -> None:
        if self._selected_row_idx is None:
            QMessageBox.information(self, "提示", "请先选中要克隆的行。")
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            QMessageBox.information(self, "提示", "字典映射表请使用「＋ 新增」输入新键名。")
            return
        cloned = copy.deepcopy(self._rows[self._selected_row_idx])
        cloned["id"] = next_unique_id(cloned.get("id"), self._rows, offset=1)
        if isinstance(cloned.get("name"), str):
            cloned["name"] = f"{cloned['name']} (克隆)"
        elif isinstance(cloned.get("title"), str):
            cloned["title"] = f"{cloned['title']} (克隆)"
        self._rows.insert(self._selected_row_idx + 1, cloned)
        self.data_changed.emit()
        self._on_target_changed()
        self.select_record_by_id(str(cloned.get("id", "")))

    def _open_variant_dialog(self) -> None:
        if self._selected_row_idx is None:
            QMessageBox.information(self, "提示", "请先选中一条记录作为变体模板。")
            return
        target = self._targets[self.target_combo.currentIndex()]
        if target.kind == "dict_map":
            QMessageBox.information(self, "提示", "批量变体生成仅支持数组列表表。")
            return
        dlg = BatchVariantDialog(self._rows[self._selected_row_idx], self._rows, self)
        if dlg.exec_() == QDialog.Accepted and dlg.generated_rows:
            self._rows.extend(dlg.generated_rows)
            self.data_changed.emit()
            self._on_target_changed()

    def _export_table(self) -> None:
        if not self._rows:
            return
        default_name = Path(self._rel_path or "export").stem + ".xlsx"
        path, _ = QFileDialog.getSaveFileName(self, "导出表格到 Excel / CSV", default_name, "Excel (*.xlsx);;CSV (*.csv)")
        if not path:
            return
        cnt = export_rows_to_file(self._rows, Path(path))
        QMessageBox.information(self, "导出成功", f"已导出 {cnt} 条记录到：\n{path}")

    def _import_table(self) -> None:
        if not self._rows:
            return
        path, _ = QFileDialog.getOpenFileName(self, "从 Excel / CSV 导入并合并", "", "Excel / CSV (*.xlsx *.csv)")
        if not path:
            return
        try:
            updated, added, preview = import_rows_from_file(Path(path), self._rows)
        except Exception as e:
            QMessageBox.warning(self, "导入失败", str(e))
            return
        if updated == 0 and added == 0:
            QMessageBox.information(self, "无变更", "导入文件中没有检测到匹配的 ID 改动或新行。")
            return
        self.data_changed.emit()
        self._on_target_changed()
        summary = f"已更新 {updated} 条，新增 {added} 条：\n\n" + "\n".join(preview)
        QMessageBox.information(self, "导入合并完成", summary)

    def _locate_in_game(self) -> None:
        if self._project_root is None:
            return
        query = ""
        if self._selected_row_idx is not None:
            rec = self._rows[self._selected_row_idx]
            query = str(rec.get("name") or rec.get("id") or "")
        send_dev_command(self._project_root, "open_monster_list", {"query": query})
        QMessageBox.information(self, "已发送联调指令", f"已通知运行中的 Godot 游戏打开图鉴并定位：{query or '全部'}\n（需游戏处于主标题界面且已开启开发热重载）")


def preserve_num(old: Any, val: int) -> Any:
    return float(val) if isinstance(old, float) else int(val)


# ======================================================================
# 4. NpcDialogueEditorWidget
# ======================================================================
class NpcDialogueEditorWidget(QWidget):
    """Dedicated editor for maps/exploration_residents.json."""

    data_changed = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._data: Dict[str, Any] = {}
        self._cur_map: str = ""
        self._cur_npc_idx: Optional[int] = None
        self._asset_resolver: Optional[AssetPreviewResolver] = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)

        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("🔎 跨地图搜索地图名 / NPC 名称 / 对话内容...")
        self.btn_add_npc = QPushButton("＋ 当前地图新增 NPC")
        self.btn_del_npc = QPushButton("🗑 删除 NPC")
        self.btn_export_npc = QPushButton("📤 导出对白表")
        top.addWidget(self.search_edit, 1)
        top.addWidget(self.btn_add_npc)
        top.addWidget(self.btn_del_npc)
        top.addWidget(self.btn_export_npc)
        root.addLayout(top)

        splitter = QSplitter(Qt.Horizontal)

        # Map list
        self.map_list = QListWidget()
        splitter.addWidget(self.map_list)

        # NPC list in map
        self.npc_list = QListWidget()
        self.npc_list.setIconSize(QSize(32, 32))
        splitter.addWidget(self.npc_list)

        # NPC detail
        detail = QScrollArea()
        detail.setWidgetResizable(True)
        detail_host = QWidget()
        dl = QVBoxLayout(detail_host)

        info_box = QGroupBox("NPC 基础信息")
        form = QFormLayout(info_box)
        self.npc_avatar_label = QLabel("无立绘")
        self.npc_avatar_label.setFixedSize(76, 76)
        self.npc_avatar_label.setAlignment(Qt.AlignCenter)
        self.npc_avatar_label.setStyleSheet("background:#0f172a; border:1px solid #334155; border-radius:6px; color:#64748b;")
        form.addRow("头像预览:", self.npc_avatar_label)
        self.ed_npc_id = QLineEdit()
        self.ed_node_name = QLineEdit()
        self.ed_name = QLineEdit()
        pos_row = QHBoxLayout()
        self.sp_x = QSpinBox()
        self.sp_x.setRange(-99999, 99999)
        self.sp_y = QSpinBox()
        self.sp_y.setRange(-99999, 99999)
        pos_row.addWidget(QLabel("X:"))
        pos_row.addWidget(self.sp_x)
        pos_row.addWidget(QLabel("Y:"))
        pos_row.addWidget(self.sp_y)
        self.ed_texture = QLineEdit()
        self.ed_greet = QLineEdit()
        form.addRow("npc_id:", self.ed_npc_id)
        form.addRow("node_name:", self.ed_node_name)
        form.addRow("显示名 name:", self.ed_name)
        form.addRow("坐标 position:", pos_row)
        form.addRow("立绘 texture:", self.ed_texture)
        form.addRow("招呼帧 greeting_frames:", self.ed_greet)
        dl.addWidget(info_box)

        # Dialogue lines editor
        lines_box = QGroupBox("💬 NPC 对话行 (lines)")
        ll = QVBoxLayout(lines_box)
        self.lines_list = QListWidget()
        self.lines_list.setMaximumHeight(130)
        ll.addWidget(self.lines_list)

        line_btns = QHBoxLayout()
        self.btn_add_line = QPushButton("＋ 添加一句")
        self.btn_up_line = QPushButton("↑ 上移")
        self.btn_dn_line = QPushButton("↓ 下移")
        self.btn_del_line = QPushButton("🗑 删除本句")
        line_btns.addWidget(self.btn_add_line)
        line_btns.addWidget(self.btn_up_line)
        line_btns.addWidget(self.btn_dn_line)
        line_btns.addWidget(self.btn_del_line)
        line_btns.addStretch()
        ll.addLayout(line_btns)

        self.line_text_edit = QPlainTextEdit()
        self.line_text_edit.setMaximumHeight(110)
        ll.addWidget(self.line_text_edit)
        dl.addWidget(lines_box)

        # Service / shop editor
        svc_box = QGroupBox("🛒 商店 / 服务 (service JSON)")
        sl = QVBoxLayout(svc_box)
        self.svc_edit = QPlainTextEdit()
        self.svc_edit.setFont(_mono_font(11))
        self.svc_edit.setMaximumHeight(150)
        self.btn_apply_svc = QPushButton("✅ 应用服务/价格改动")
        sl.addWidget(self.svc_edit)
        sl.addWidget(self.btn_apply_svc)
        dl.addWidget(svc_box)
        dl.addStretch()

        detail.setWidget(detail_host)
        splitter.addWidget(detail)
        splitter.setSizes([210, 210, 580])
        root.addWidget(splitter)

        self._loading = False
        self.search_edit.textChanged.connect(self._refresh_maps)
        self.map_list.currentItemChanged.connect(self._on_map_selected)
        self.npc_list.currentRowChanged.connect(self._on_npc_selected)

        self.ed_npc_id.textChanged.connect(lambda v: self._set_npc_field("npc_id", v))
        self.ed_node_name.textChanged.connect(lambda v: self._set_npc_field("node_name", v))
        self.ed_name.textChanged.connect(lambda v: self._set_npc_field("name", v))
        self.ed_texture.textChanged.connect(lambda v: self._set_npc_field("texture", v))
        self.ed_greet.textChanged.connect(lambda v: self._set_npc_field("greeting_frames", v))
        self.sp_x.valueChanged.connect(self._set_pos)
        self.sp_y.valueChanged.connect(self._set_pos)

        self.lines_list.currentRowChanged.connect(self._on_line_selected)
        self.line_text_edit.textChanged.connect(self._on_line_text_edited)
        self.btn_add_line.clicked.connect(self._add_line)
        self.btn_del_line.clicked.connect(self._del_line)
        self.btn_up_line.clicked.connect(lambda: self._move_line(-1))
        self.btn_dn_line.clicked.connect(lambda: self._move_line(1))
        self.btn_apply_svc.clicked.connect(self._apply_service_json)
        self.btn_add_npc.clicked.connect(self._add_npc)
        self.btn_del_npc.clicked.connect(self._del_npc)
        self.btn_export_npc.clicked.connect(self._export_npc_dialogue_sheet)

    def set_project_root(self, project_root: Path) -> None:
        self._asset_resolver = AssetPreviewResolver(project_root)

    def _update_npc_avatar_preview(self, npc: Optional[Dict[str, Any]]) -> None:
        if self._asset_resolver is None or npc is None:
            self.npc_avatar_label.setPixmap(QPixmap())
            self.npc_avatar_label.setText("无立绘")
            return
        pm = self._asset_resolver.resolve_pixmap(npc, size=70, record_id=str(npc.get("npc_id", "")))
        if pm is not None:
            self.npc_avatar_label.setText("")
            self.npc_avatar_label.setPixmap(pm)
        else:
            self.npc_avatar_label.setPixmap(QPixmap())
            self.npc_avatar_label.setText("无立绘")

    def load_data(self, data: Dict[str, Any]) -> None:
        self._data = data
        self._refresh_maps()

    def _refresh_maps(self) -> None:
        q = self.search_edit.text().strip().lower()
        maps: Dict[str, List[Dict[str, Any]]] = self._data.get("maps", {})
        self.map_list.blockSignals(True)
        self.map_list.clear()
        for map_id in sorted(maps.keys()):
            npcs = maps[map_id]
            if q:
                hit_map = q in map_id.lower()
                hit_npc = any(
                    q in str(n.get("name", "")).lower()
                    or q in str(n.get("npc_id", "")).lower()
                    or any(q in str(line).lower() for line in n.get("lines", []))
                    for n in npcs
                    if isinstance(n, dict)
                )
                if not hit_map and not hit_npc:
                    continue
            it = QListWidgetItem(f"{map_id} ({len(npcs)})")
            it.setData(Qt.UserRole, map_id)
            self.map_list.addItem(it)
        self.map_list.blockSignals(False)
        if self.map_list.count() > 0:
            self.map_list.setCurrentRow(0)
            self._on_map_selected(self.map_list.currentItem(), None)

    def _on_map_selected(self, cur: Optional[QListWidgetItem], _prev: Any) -> None:
        if cur is None:
            return
        self._cur_map = str(cur.data(Qt.UserRole))
        npcs = self._data.get("maps", {}).get(self._cur_map, [])
        q = self.search_edit.text().strip().lower()
        self.npc_list.blockSignals(True)
        self.npc_list.clear()
        for idx, n in enumerate(npcs):
            if not isinstance(n, dict):
                continue
            label = f"{n.get('name', n.get('npc_id', f'#{idx}'))}"
            if q and q not in self._cur_map.lower():
                hit = (
                    q in label.lower()
                    or q in str(n.get("npc_id", "")).lower()
                    or any(q in str(line).lower() for line in n.get("lines", []))
                )
                if not hit:
                    continue
            it = QListWidgetItem(label)
            it.setData(Qt.UserRole, idx)
            if self._asset_resolver is not None:
                icon = self._asset_resolver.resolve_icon(n, size=32, record_id=str(n.get("npc_id", "")))
                if icon is not None:
                    it.setIcon(icon)
            self.npc_list.addItem(it)
        self.npc_list.blockSignals(False)
        if self.npc_list.count() > 0:
            self.npc_list.setCurrentRow(0)
            self._on_npc_selected(0)

    def _current_npc(self) -> Optional[Dict[str, Any]]:
        if not self._cur_map or self._cur_npc_idx is None:
            return None
        npcs = self._data.get("maps", {}).get(self._cur_map, [])
        if 0 <= self._cur_npc_idx < len(npcs):
            return npcs[self._cur_npc_idx]
        return None

    def _on_npc_selected(self, list_row: int) -> None:
        if list_row < 0:
            return
        item = self.npc_list.item(list_row)
        if item is None:
            return
        self._cur_npc_idx = int(item.data(Qt.UserRole))
        npc = self._current_npc()
        if npc is None:
            return
        self._loading = True
        self.ed_npc_id.setText(str(npc.get("npc_id", "")))
        self.ed_node_name.setText(str(npc.get("node_name", "")))
        self.ed_name.setText(str(npc.get("name", "")))
        self.ed_texture.setText(str(npc.get("texture", "")))
        self.ed_greet.setText(str(npc.get("greeting_frames", "")))
        pos = npc.get("position", [0, 0])
        self.sp_x.setValue(int(pos[0]) if len(pos) > 0 else 0)
        self.sp_y.setValue(int(pos[1]) if len(pos) > 1 else 0)

        self.lines_list.clear()
        for ln in npc.get("lines", []):
            self.lines_list.addItem(str(ln))
        if self.lines_list.count() > 0:
            self.lines_list.setCurrentRow(0)
            self.line_text_edit.setPlainText(self.lines_list.item(0).text())
        else:
            self.line_text_edit.setPlainText("")

        svc = npc.get("service", {})
        self.svc_edit.setPlainText(json.dumps(svc, ensure_ascii=False, indent=2) if svc else "{}")
        self._update_npc_avatar_preview(npc)
        self._loading = False

    def _set_npc_field(self, key: str, val: str) -> None:
        if self._loading:
            return
        npc = self._current_npc()
        if npc is None:
            return
        npc[key] = val
        if key == "name" and self.npc_list.currentItem():
            self.npc_list.currentItem().setText(val)
        elif key == "texture":
            self._update_npc_avatar_preview(npc)
            if self._asset_resolver is not None and self.npc_list.currentItem():
                icon = self._asset_resolver.resolve_icon(npc, size=32, record_id=str(npc.get("npc_id", "")))
                self.npc_list.currentItem().setIcon(icon if icon is not None else QIcon())
        self.data_changed.emit()

    def _set_pos(self) -> None:
        if self._loading:
            return
        npc = self._current_npc()
        if npc is None:
            return
        npc["position"] = [self.sp_x.value(), self.sp_y.value()]
        self.data_changed.emit()

    def _on_line_selected(self, row: int) -> None:
        if row < 0 or row >= self.lines_list.count():
            return
        self._loading = True
        self.line_text_edit.setPlainText(self.lines_list.item(row).text())
        self._loading = False

    def _on_line_text_edited(self) -> None:
        if self._loading:
            return
        npc = self._current_npc()
        row = self.lines_list.currentRow()
        if npc is None or row < 0:
            return
        txt = self.line_text_edit.toPlainText()
        npc.setdefault("lines", [])
        if row < len(npc["lines"]):
            npc["lines"][row] = txt
            self.lines_list.item(row).setText(txt)
            self.data_changed.emit()

    def _add_line(self) -> None:
        npc = self._current_npc()
        if npc is None:
            return
        npc.setdefault("lines", []).append("新对话内容")
        self.lines_list.addItem("新对话内容")
        self.lines_list.setCurrentRow(self.lines_list.count() - 1)
        self.data_changed.emit()

    def _del_line(self) -> None:
        npc = self._current_npc()
        row = self.lines_list.currentRow()
        if npc is None or row < 0:
            return
        del npc["lines"][row]
        self.lines_list.takeItem(row)
        self.data_changed.emit()

    def _move_line(self, delta: int) -> None:
        npc = self._current_npc()
        row = self.lines_list.currentRow()
        if npc is None or row < 0:
            return
        lines = npc.get("lines", [])
        new_row = row + delta
        if new_row < 0 or new_row >= len(lines):
            return
        lines[row], lines[new_row] = lines[new_row], lines[row]
        self._on_npc_selected(self.npc_list.currentRow())
        self.lines_list.setCurrentRow(new_row)
        self.data_changed.emit()

    def _apply_service_json(self) -> None:
        npc = self._current_npc()
        if npc is None:
            return
        try:
            parsed = json.loads(self.svc_edit.toPlainText() or "{}")
        except json.JSONDecodeError as e:
            QMessageBox.warning(self, "JSON 错误", f"第 {e.lineno} 行: {e.msg}")
            return
        if parsed:
            npc["service"] = parsed
        else:
            npc.pop("service", None)
        self.data_changed.emit()

    def _add_npc(self) -> None:
        if not self._cur_map:
            return
        npcs = self._data.setdefault("maps", {}).setdefault(self._cur_map, [])
        npcs.append({
            "npc_id": f"npc_{self._cur_map}_{len(npcs)+1}",
            "node_name": f"Npc{len(npcs)+1}",
            "name": "新居民",
            "position": [320, 320],
            "texture": "",
            "lines": ["……"],
        })
        self.data_changed.emit()
        self._on_map_selected(self.map_list.currentItem(), None)
        self.npc_list.setCurrentRow(self.npc_list.count() - 1)

    def _del_npc(self) -> None:
        npc = self._current_npc()
        if npc is None:
            return
        if QMessageBox.question(self, "删除 NPC", f"确定删除 {npc.get('name', '')} 吗？") != QMessageBox.Yes:
            return
        del self._data["maps"][self._cur_map][self._cur_npc_idx]
        self.data_changed.emit()
        self._on_map_selected(self.map_list.currentItem(), None)

    def _export_npc_dialogue_sheet(self) -> None:
        rows = self.build_dialogue_export_rows()
        if not rows:
            return
        path, _ = QFileDialog.getSaveFileName(self, "导出 NPC 对白校对表", "npc_dialogues.xlsx", "Excel (*.xlsx);;CSV (*.csv)")
        if not path:
            return
        cnt = export_rows_to_file(rows, Path(path))
        QMessageBox.information(self, "导出成功", f"已导出 {cnt} 条 NPC 对白到：\n{path}")

    def build_dialogue_export_rows(self) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        maps = self._data.get("maps", {})
        if not isinstance(maps, dict):
            return rows
        for map_id, npcs in sorted(maps.items()):
            if not isinstance(npcs, list):
                continue
            for npc in npcs:
                if not isinstance(npc, dict):
                    continue
                nid = str(npc.get("id", ""))
                nname = str(npc.get("name", ""))
                for l_idx, line in enumerate(npc.get("lines", []) if isinstance(npc.get("lines"), list) else []):
                    rows.append({
                        "id": f"{map_id}:{nid}#{l_idx + 1}",
                        "map_id": map_id,
                        "npc_id": nid,
                        "name": nname,
                        "line_index": l_idx + 1,
                        "text": str(line),
                    })
        return rows


# ======================================================================
# 5. StoryEditorWidget
# ======================================================================
class StoryEditorWidget(QWidget):
    """Dedicated editor for story/story.json (chapters/beats, characters, flags)."""

    data_changed = pyqtSignal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._data: Dict[str, Any] = {}
        self._cur_ch_idx: Optional[int] = None
        self._cur_beat_idx: Optional[int] = None
        self._loading = False
        self._asset_resolver: Optional[AssetPreviewResolver] = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        s_bar = QHBoxLayout()
        s_bar.addStretch()
        self.btn_export_story = QPushButton("📤 导出剧情纲要 (.xlsx/.csv)")
        self.btn_export_story.clicked.connect(self._export_story_sheet)
        s_bar.addWidget(self.btn_export_story)
        root.addLayout(s_bar)
        tabs = QTabWidget()
        root.addWidget(tabs)

        # Tab 1: Chapters & Beats
        tab_ch = QWidget()
        ch_l = QHBoxLayout(tab_ch)
        splitter = QSplitter(Qt.Horizontal)
        self.chapter_list = QListWidget()
        self.beat_list = QListWidget()

        beat_detail = QScrollArea()
        beat_detail.setWidgetResizable(True)
        bd_host = QWidget()
        bd_form = QFormLayout(bd_host)
        self.ed_beat_id = QLineEdit()
        self.ed_beat_title = QLineEdit()
        self.ed_beat_loc = QLineEdit()
        self.ed_beat_desc = QPlainTextEdit()
        self.ed_beat_desc.setMaximumHeight(110)
        self.ed_beat_extra = QPlainTextEdit()
        self.ed_beat_extra.setFont(_mono_font(11))
        self.btn_apply_beat = QPushButton("✅ 应用节拍扩展字段 JSON")
        bd_form.addRow("节拍 ID:", self.ed_beat_id)
        bd_form.addRow("标题 title:", self.ed_beat_title)
        bd_form.addRow("地点/地图:", self.ed_beat_loc)
        bd_form.addRow("剧情描述:", self.ed_beat_desc)
        bd_form.addRow("节拍完整 JSON:", self.ed_beat_extra)
        bd_form.addRow(self.btn_apply_beat)
        beat_detail.setWidget(bd_host)

        splitter.addWidget(self.chapter_list)
        splitter.addWidget(self.beat_list)
        splitter.addWidget(beat_detail)
        splitter.setSizes([240, 260, 500])
        ch_l.addWidget(splitter)
        tabs.addTab(tab_ch, "📖 章节与节拍")

        # Tab 2: Characters
        tab_char = QWidget()
        char_l = QVBoxLayout(tab_char)
        self.char_table = QTableWidget(0, 4)
        self.char_table.setIconSize(QSize(32, 32))
        self.char_table.verticalHeader().setDefaultSectionSize(38)
        self.char_table.setHorizontalHeaderLabels(["ID", "名称", "定位 role", "分组 party_after_split"])
        self.char_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        char_l.addWidget(self.char_table)
        tabs.addTab(tab_char, "👥 主线角色")

        # Tab 3: Flags
        tab_flags = QWidget()
        flags_l = QVBoxLayout(tab_flags)
        self.flags_list = QListWidget()
        flags_l.addWidget(self.flags_list)
        tabs.addTab(tab_flags, "🚩 全局剧情旗标")

        self.chapter_list.currentRowChanged.connect(self._on_chapter_selected)
        self.beat_list.currentRowChanged.connect(self._on_beat_selected)
        self.ed_beat_id.textChanged.connect(lambda v: self._set_beat_field("id", v))
        self.ed_beat_title.textChanged.connect(lambda v: self._set_beat_field("title", v))
        self.ed_beat_loc.textChanged.connect(self._set_beat_location)
        self.ed_beat_desc.textChanged.connect(self._set_beat_desc)
        self.btn_apply_beat.clicked.connect(self._apply_beat_json)
        self.char_table.itemChanged.connect(self._on_char_edited)
        self.flags_list.itemChanged.connect(self._on_flag_toggled)

    def set_project_root(self, project_root: Path) -> None:
        self._asset_resolver = AssetPreviewResolver(project_root)

    def load_data(self, data: Dict[str, Any]) -> None:
        self._data = data
        self._loading = True
        self.chapter_list.clear()
        for idx, ch in enumerate(data.get("chapters", [])):
            if isinstance(ch, dict):
                self.chapter_list.addItem(f"{idx+1}. {ch.get('title', ch.get('id', ''))}")

        chars = data.get("characters", [])
        self.char_table.setRowCount(len(chars))
        for r, c in enumerate(chars):
            if not isinstance(c, dict):
                continue
            cid = str(c.get("id", ""))
            self.char_table.setItem(r, 0, QTableWidgetItem(cid))
            it_name = QTableWidgetItem(str(c.get("name", "")))
            if self._asset_resolver is not None:
                icon = self._asset_resolver.resolve_icon(c, size=32, record_id=cid)
                if icon is not None:
                    it_name.setIcon(icon)
            self.char_table.setItem(r, 1, it_name)
            self.char_table.setItem(r, 2, QTableWidgetItem(str(c.get("role", ""))))
            self.char_table.setItem(r, 3, QTableWidgetItem(str(c.get("party_after_split", ""))))

        self.flags_list.clear()
        for fk, fv in data.get("flags", {}).items():
            it = QListWidgetItem(str(fk))
            it.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            it.setCheckState(Qt.Checked if fv else Qt.Unchecked)
            self.flags_list.addItem(it)
        self._loading = False

        if self.chapter_list.count() > 0:
            self.chapter_list.setCurrentRow(0)
            self._on_chapter_selected(0)

    def _on_chapter_selected(self, row: int) -> None:
        self._cur_ch_idx = row
        self.beat_list.clear()
        chapters = self._data.get("chapters", [])
        if row < 0 or row >= len(chapters):
            return
        beats = chapters[row].get("beats", [])
        for b in beats:
            if isinstance(b, dict):
                self.beat_list.addItem(f"{b.get('id', '')} · {b.get('title', b.get('name', ''))}")
        if self.beat_list.count() > 0:
            self.beat_list.setCurrentRow(0)
            self._on_beat_selected(0)

    def _current_beat(self) -> Optional[Dict[str, Any]]:
        chapters = self._data.get("chapters", [])
        if self._cur_ch_idx is None or not (0 <= self._cur_ch_idx < len(chapters)):
            return None
        beats = chapters[self._cur_ch_idx].get("beats", [])
        if self._cur_beat_idx is None or not (0 <= self._cur_beat_idx < len(beats)):
            return None
        return beats[self._cur_beat_idx]

    def _on_beat_selected(self, row: int) -> None:
        self._cur_beat_idx = row
        b = self._current_beat()
        if b is None:
            return
        self._loading = True
        self.ed_beat_id.setText(str(b.get("id", "")))
        self.ed_beat_title.setText(str(b.get("title", b.get("name", ""))))
        self.ed_beat_loc.setText(str(b.get("map_id", b.get("location", ""))))
        self.ed_beat_desc.setPlainText(str(b.get("description", b.get("summary", ""))))
        self.ed_beat_extra.setPlainText(json.dumps(b, ensure_ascii=False, indent=2))
        self._loading = False

    def _set_beat_field(self, key: str, val: str) -> None:
        if self._loading:
            return
        b = self._current_beat()
        if b is None:
            return
        b[key] = val
        self.ed_beat_extra.setPlainText(json.dumps(b, ensure_ascii=False, indent=2))
        self.data_changed.emit()

    def _set_beat_location(self, val: str) -> None:
        if self._loading:
            return
        b = self._current_beat()
        if b is None:
            return
        key = "map_id" if "map_id" in b else "location"
        b[key] = val
        self.ed_beat_extra.setPlainText(json.dumps(b, ensure_ascii=False, indent=2))
        self.data_changed.emit()

    def _set_beat_desc(self) -> None:
        if self._loading:
            return
        b = self._current_beat()
        if b is None:
            return
        key = "description" if "description" in b else "summary"
        b[key] = self.ed_beat_desc.toPlainText()
        self.ed_beat_extra.setPlainText(json.dumps(b, ensure_ascii=False, indent=2))
        self.data_changed.emit()

    def _apply_beat_json(self) -> None:
        b = self._current_beat()
        if b is None:
            return
        try:
            parsed = json.loads(self.ed_beat_extra.toPlainText())
        except json.JSONDecodeError as e:
            QMessageBox.warning(self, "JSON 错误", f"第 {e.lineno} 行: {e.msg}")
            return
        if not isinstance(parsed, dict):
            return
        self._data["chapters"][self._cur_ch_idx]["beats"][self._cur_beat_idx] = parsed
        self._on_beat_selected(self._cur_beat_idx)
        self.data_changed.emit()

    def _on_char_edited(self, item: QTableWidgetItem) -> None:
        if self._loading:
            return
        r, c = item.row(), item.column()
        chars = self._data.get("characters", [])
        if not (0 <= r < len(chars)):
            return
        keys = ["id", "name", "role", "party_after_split"]
        chars[r][keys[c]] = item.text()
        self.data_changed.emit()

    def build_story_export_rows(self) -> List[Dict[str, Any]]:
        rows: List[Dict[str, Any]] = []
        for ch in self._data.get("chapters", []) if isinstance(self._data.get("chapters"), list) else []:
            if not isinstance(ch, dict):
                continue
            cid = str(ch.get("id", ""))
            ctitle = str(ch.get("title", ""))
            for b in ch.get("beats", []) if isinstance(ch.get("beats"), list) else []:
                if not isinstance(b, dict):
                    continue
                rows.append({
                    "id": str(b.get("id", "")),
                    "chapter_id": cid,
                    "chapter_title": ctitle,
                    "name": str(b.get("title", "")),
                    "location": str(b.get("location", "")),
                    "summary": str(b.get("description") or b.get("summary") or ""),
                })
        return rows

    def _export_story_sheet(self) -> None:
        rows = self.build_story_export_rows()
        if not rows:
            return
        path, _ = QFileDialog.getSaveFileName(self, "导出主线剧情纲要", "story_beats.xlsx", "Excel (*.xlsx);;CSV (*.csv)")
        if not path:
            return
        cnt = export_rows_to_file(rows, Path(path))
        QMessageBox.information(self, "导出成功", f"已导出 {cnt} 个剧情节拍到：\n{path}")

    def _on_flag_toggled(self, item: QListWidgetItem) -> None:
        if self._loading:
            return
        self._data.setdefault("flags", {})[item.text()] = (item.checkState() == Qt.Checked)
        self.data_changed.emit()


# ======================================================================
# 6. JsonTreeEditorWidget
# ======================================================================
class JsonTreeEditorWidget(QWidget):
    """Universal JSON tree + raw source editor for any static or module file."""

    data_changed = pyqtSignal(object)  # emits updated root object

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._rel_path = ""
        self._data: Any = None
        self._suppress = False

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)

        self.tabs = QTabWidget()
        root.addWidget(self.tabs)

        # Tree tab
        tree_tab = QWidget()
        tl = QVBoxLayout(tree_tab)
        bar = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索键名或文本值...")
        bar.addWidget(self.search_edit)
        tl.addLayout(bar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["键 / 索引", "类型", "值 (双击可编辑)"])
        self.tree.header().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.tree.header().setSectionResizeMode(1, QHeaderView.ResizeToContents)
        self.tree.header().setSectionResizeMode(2, QHeaderView.Stretch)
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        tl.addWidget(self.tree)
        self.tabs.addTab(tree_tab, "🌲 结构树编辑")

        # Raw JSON tab
        raw_tab = QWidget()
        rl = QVBoxLayout(raw_tab)
        self.raw_edit = QPlainTextEdit()
        self.raw_edit.setFont(_mono_font(12))
        rl.addWidget(self.raw_edit)

        rbar = QHBoxLayout()
        self.btn_format = QPushButton("✨ 格式化 JSON")
        self.btn_apply_raw = QPushButton("✅ 应用源码改动")
        rbar.addStretch()
        rbar.addWidget(self.btn_format)
        rbar.addWidget(self.btn_apply_raw)
        rl.addLayout(rbar)
        self.tabs.addTab(raw_tab, "📄 原始 JSON 源码")

        self.search_edit.textChanged.connect(self._filter_tree)
        self.tree.itemDoubleClicked.connect(self._on_tree_double_click)
        self.tree.customContextMenuRequested.connect(self._on_tree_menu)
        self.btn_format.clicked.connect(self._format_raw)
        self.btn_apply_raw.clicked.connect(self._apply_raw)

    def load_data(self, rel_path: str, data: Any) -> None:
        self._rel_path = rel_path
        self._data = data
        self._rebuild_tree()
        self.raw_edit.setPlainText(format_json_text(self._data, self._rel_path))

    def _rebuild_tree(self) -> None:
        self._suppress = True
        self.tree.clear()
        self._add_node(self.tree.invisibleRootItem(), "root", self._data, [])
        # Expand top 2 levels by default for fast browsing
        for i in range(self.tree.topLevelItemCount()):
            top = self.tree.topLevelItem(i)
            top.setExpanded(True)
            for j in range(min(top.childCount(), 30)):
                top.child(j).setExpanded(True)
        self._suppress = False

    def _add_node(self, parent: QTreeWidgetItem, label: str, val: Any, path: List[Any]) -> None:
        if isinstance(val, dict):
            item = QTreeWidgetItem(parent, [label, f"dict[{len(val)}]", ""])
            item.setData(0, Qt.UserRole, path)
            for k, v in val.items():
                self._add_node(item, str(k), v, path + [k])
        elif isinstance(val, list):
            item = QTreeWidgetItem(parent, [label, f"list[{len(val)}]", ""])
            item.setData(0, Qt.UserRole, path)
            for i, v in enumerate(val):
                self._add_node(item, f"[{i}]", v, path + [i])
        else:
            t_name = type(val).__name__
            item = QTreeWidgetItem(parent, [label, t_name, json.dumps(val, ensure_ascii=False) if isinstance(val, (bool, type(None))) else str(val)])
            item.setData(0, Qt.UserRole, path)

    def _get_parent_and_key(self, path: List[Any]) -> Tuple[Any, Any]:
        cur = self._data
        for seg in path[:-1]:
            cur = cur[seg]
        return cur, path[-1]

    def _on_tree_double_click(self, item: QTreeWidgetItem, col: int) -> None:
        path: List[Any] = item.data(0, Qt.UserRole)
        if not path:
            return
        parent, key = self._get_parent_and_key(path)
        cur_val = parent[key]
        if isinstance(cur_val, (dict, list)):
            return
        cur_text = json.dumps(cur_val, ensure_ascii=False) if isinstance(cur_val, (bool, type(None))) else str(cur_val)
        new_text, ok = QInputDialog.getText(self, f"编辑 {key}", f"当前类型 ({type(cur_val).__name__}):", text=cur_text)
        if not ok:
            return
        try:
            if isinstance(cur_val, bool):
                parsed: Any = new_text.strip().lower() in ("true", "1", "yes")
            elif isinstance(cur_val, int):
                parsed = int(new_text.strip())
            elif isinstance(cur_val, float):
                parsed = float(new_text.strip())
            elif cur_val is None:
                parsed = None if new_text.strip() == "null" else new_text
            else:
                parsed = new_text
        except ValueError:
            QMessageBox.warning(self, "类型不匹配", f"无法解析为 {type(cur_val).__name__}")
            return

        parent[key] = parsed
        item.setText(2, json.dumps(parsed, ensure_ascii=False) if isinstance(parsed, (bool, type(None))) else str(parsed))
        self.raw_edit.setPlainText(format_json_text(self._data, self._rel_path))
        self.data_changed.emit(self._data)

    def _on_tree_menu(self, pos) -> None:
        item = self.tree.itemAt(pos)
        if item is None:
            return
        path: List[Any] = item.data(0, Qt.UserRole)
        menu = QMenu(self)
        act_del = menu.addAction("🗑 删除此节点") if path else None
        act_add_field = None
        target_obj = self._data
        for seg in path:
            target_obj = target_obj[seg]
        if isinstance(target_obj, dict):
            act_add_field = menu.addAction("＋ 添加子字段")
        elif isinstance(target_obj, list):
            act_add_field = menu.addAction("＋ 追加元素")

        chosen = menu.exec_(self.tree.viewport().mapToGlobal(pos))
        if chosen is None:
            return
        if chosen == act_del and path:
            parent, key = self._get_parent_and_key(path)
            del parent[key]
            self.load_data(self._rel_path, self._data)
            self.data_changed.emit(self._data)
        elif chosen == act_add_field:
            if isinstance(target_obj, dict):
                k, ok = QInputDialog.getText(self, "新增字段", "键名:")
                if ok and k.strip():
                    target_obj[k.strip()] = ""
                    self.load_data(self._rel_path, self._data)
                    self.data_changed.emit(self._data)
            elif isinstance(target_obj, list):
                target_obj.append(copy.deepcopy(target_obj[-1]) if target_obj else "")
                self.load_data(self._rel_path, self._data)
                self.data_changed.emit(self._data)

    def _filter_tree(self, text: str) -> None:
        q = text.strip().lower()

        def walk(item: QTreeWidgetItem) -> bool:
            hit = not q or q in item.text(0).lower() or q in item.text(2).lower()
            child_hit = False
            for i in range(item.childCount()):
                if walk(item.child(i)):
                    child_hit = True
            visible = hit or child_hit
            item.setHidden(not visible)
            if q and child_hit:
                item.setExpanded(True)
            return visible

        for i in range(self.tree.topLevelItemCount()):
            walk(self.tree.topLevelItem(i))

    def _format_raw(self) -> None:
        try:
            parsed = json.loads(self.raw_edit.toPlainText())
        except json.JSONDecodeError as e:
            QMessageBox.warning(self, "JSON 语法错误", f"第 {e.lineno} 行：{e.msg}")
            return
        self.raw_edit.setPlainText(format_json_text(parsed, self._rel_path))

    def _apply_raw(self) -> None:
        try:
            parsed = json.loads(self.raw_edit.toPlainText())
        except json.JSONDecodeError as e:
            QMessageBox.warning(self, "JSON 语法错误", f"第 {e.lineno} 行：{e.msg}")
            return
        self._data = parsed
        self._rebuild_tree()
        self.data_changed.emit(self._data)


# ======================================================================
# 7. PublishCenterWidget
# ======================================================================
class PublishCenterWidget(QWidget):
    """Production publish center, diff viewer, patch export/import, and rollback manager."""

    published_or_rolled_back = pyqtSignal()

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)

        # Action bar
        bar = QHBoxLayout()
        self.btn_publish_all = QPushButton("🚀 一键生产发布（覆盖全部已改表）")
        self.btn_publish_sel = QPushButton("🚀 仅发布勾选表")
        self.btn_health_gate = QPushButton("🩺 发布前体检")
        self.btn_discard_sel = QPushButton("🧹 丢弃勾选草稿")
        self.btn_export_patch = QPushButton("📦 导出补丁包")
        self.btn_import_patch = QPushButton("📥 导入补丁包")
        bar.addWidget(self.btn_publish_all)
        bar.addWidget(self.btn_publish_sel)
        bar.addWidget(self.btn_health_gate)
        bar.addWidget(self.btn_discard_sel)
        bar.addStretch()
        bar.addWidget(self.btn_export_patch)
        bar.addWidget(self.btn_import_patch)
        root.addLayout(bar)

        # Middle splitter: overlays & diff
        mid = QSplitter(Qt.Horizontal)
        self.overlay_list = QListWidget()
        mid.addWidget(self.overlay_list)

        self.diff_view = QPlainTextEdit()
        self.diff_view.setReadOnly(True)
        self.diff_view.setFont(_mono_font(11))
        self._highlighter = UnifiedDiffHighlighter(self.diff_view.document())
        mid.addWidget(self.diff_view)
        mid.setSizes([320, 680])
        root.addWidget(mid, 3)

        # Bottom: backup & rollback
        bak_box = QGroupBox("⏪ 历史生产发布备份与一键回滚")
        bl = QVBoxLayout(bak_box)
        brow = QHBoxLayout()
        self.backup_list = QListWidget()
        self.btn_rollback = QPushButton("⏪ 回滚选中备份")
        brow.addWidget(self.backup_list, 1)
        brow.addWidget(self.btn_rollback)
        bl.addLayout(brow)
        root.addWidget(bak_box, 1)

        self.overlay_list.currentItemChanged.connect(self._on_overlay_selected)
        self.btn_publish_all.clicked.connect(lambda: self._do_publish(all_files=True))
        self.btn_publish_sel.clicked.connect(lambda: self._do_publish(all_files=False))
        self.btn_health_gate.clicked.connect(self._run_prepublish_check)
        self.btn_discard_sel.clicked.connect(self._do_discard_selected)
        self.btn_export_patch.clicked.connect(self._export_patch)
        self.btn_import_patch.clicked.connect(self._import_patch)
        self.btn_rollback.clicked.connect(self._do_rollback)

    def refresh(self) -> None:
        self.overlay_list.clear()
        overlays = self._store.list_overlays()
        for rel in overlays:
            it = QListWidgetItem(rel)
            it.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            it.setCheckState(Qt.Checked)
            self.overlay_list.addItem(it)

        if overlays:
            self.overlay_list.setCurrentRow(0)
        else:
            self.diff_view.setPlainText("当前没有待发布的开发覆盖表。\n在任意分类编辑并按 Ctrl+S 保存热更新后，改动会出现在这里。")

        self.backup_list.clear()
        for meta in self._store.list_backups():
            name = meta.get("backup_name", "")
            created = meta.get("created_at", "")
            count = len(meta.get("all_files", []))
            it = QListWidgetItem(f"{name}  |  {created}  |  {count} 份表")
            it.setData(Qt.UserRole, name)
            self.backup_list.addItem(it)

    def _on_overlay_selected(self, cur: Optional[QListWidgetItem], _prev: Any) -> None:
        if cur is None:
            return
        self.diff_view.setPlainText(self._store.unified_diff(cur.text()) or "（无文本差异）")

    def _checked_overlays(self) -> List[str]:
        out: List[str] = []
        for i in range(self.overlay_list.count()):
            it = self.overlay_list.item(i)
            if it.checkState() == Qt.Checked:
                out.append(it.text())
        return out

    def _run_prepublish_check(self) -> None:
        targets = self._checked_overlays() or self._store.list_overlays()
        if not targets:
            QMessageBox.information(self, "发布前体检", "当前没有待发布的开发覆盖表。")
            return
        issues = DataHealthValidator(self._store).validate(only_rel_paths=targets)
        if not issues:
            QMessageBox.information(self, "体检通过 ✅", f"已核验 {len(targets)} 份待发布表，未发现任何错误或警告！")
            return
        lines = [f"{SEVERITY_LABELS.get(i.severity, i.severity)} [{i.rel_path} #{i.record_id}] {i.message}" for i in issues[:14]]
        if len(issues) > 14:
            lines.append(f"... 共 {len(issues)} 条问题，建议在左侧「🩺 数据体检」查看详情")
        QMessageBox.warning(self, f"发布前体检发现 {len(issues)} 条提示", "\n".join(lines))

    def _do_publish(self, *, all_files: bool) -> None:
        targets = self._store.list_overlays() if all_files else self._checked_overlays()
        if not targets:
            QMessageBox.information(self, "提示", "没有可发布的开发覆盖表")
            return
        issues = [i for i in DataHealthValidator(self._store).validate(only_rel_paths=targets) if i.severity == "error"]
        if issues:
            preview = "\n".join(f"• [{i.rel_path} #{i.record_id}] {i.message}" for i in issues[:8])
            gate_msg = f"发布前体检拦截到 {len(issues)} 个严重错误：\n\n{preview}\n\n是否仍强制发布？（建议点「No」返回修复）"
            if QMessageBox.warning(self, "⚠️ 发布门控拦截", gate_msg, QMessageBox.Yes | QMessageBox.No, QMessageBox.No) != QMessageBox.Yes:
                return
        msg = f"即将把 {len(targets)} 份开发覆盖表正式写入生产目录 json/：\n\n" + "\n".join(targets[:12])
        if len(targets) > 12:
            msg += f"\n... 共 {len(targets)} 份"
        msg += "\n\n系统会自动在 local/dev_data_studio/backups/ 创建原版备份，随时可回滚。"
        if QMessageBox.question(self, "确认生产发布", msg) != QMessageBox.Yes:
            return
        bak_name, done = self._store.publish_to_production(targets)
        QMessageBox.information(self, "发布成功", f"已覆盖 {len(done)} 份生产表！\n备份编号：{bak_name}")
        self.refresh()
        self.published_or_rolled_back.emit()

    def _do_discard_selected(self) -> None:
        targets = self._checked_overlays()
        if not targets:
            return
        if QMessageBox.question(self, "确认丢弃", f"确定丢弃选中的 {len(targets)} 份开发草稿吗？") != QMessageBox.Yes:
            return
        for rel in targets:
            self._store.discard_overlay(rel)
        self.refresh()
        self.published_or_rolled_back.emit()

    def _export_patch(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "导出补丁包", "dev_patch.json", "JSON (*.json)")
        if not path:
            return
        cnt = self._store.export_patch(Path(path))
        QMessageBox.information(self, "导出完成", f"已导出 {cnt} 份覆盖表到 {path}")

    def _import_patch(self) -> None:
        path, _ = QFileDialog.getOpenFileName(self, "导入补丁包", "", "JSON (*.json)")
        if not path:
            return
        try:
            cnt = self._store.import_patch(Path(path))
        except Exception as e:
            QMessageBox.warning(self, "导入失败", str(e))
            return
        QMessageBox.information(self, "导入完成", f"已导入 {cnt} 份覆盖表并触发热更新")
        self.refresh()
        self.published_or_rolled_back.emit()

    def _do_rollback(self) -> None:
        it = self.backup_list.currentItem()
        if it is None:
            return
        bak_name = str(it.data(Qt.UserRole))
        if QMessageBox.question(self, "确认回滚", f"确定将生产目录 json/ 回滚到 {bak_name} 吗？") != QMessageBox.Yes:
            return
        restored = self._store.rollback_backup(bak_name)
        QMessageBox.information(self, "回滚成功", f"已还原 {len(restored)} 份生产表并通知热更新")
        self.refresh()
        self.published_or_rolled_back.emit()


# ======================================================================
# 8. LinkedSyncDialog (Equipment / Monsters / Characters)
# ======================================================================
class LinkedSyncDialog(QDialog):
    """Multi-record linked stat sync dialog for equipment, monsters, and characters."""

    def __init__(
        self,
        rows: List[Dict[str, Any]],
        filtered_indices: Sequence[int],
        checked_indices: Sequence[int],
        selected_indices: Sequence[int],
        domain: str,
        formulas: Optional[Dict[str, Dict[str, List[Dict[str, Any]]]]] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("🔗 勾选联动同步相关属性")
        self.resize(900, 620)
        self._rows = rows
        self._filtered_indices = list(filtered_indices)
        self._checked_indices = list(checked_indices)
        self._selected_indices = list(selected_indices)
        self._domain = domain
        self._formulas = formulas if formulas is not None else FormulaEngine.load_formulas()
        self._pending_apply: Optional[Callable[[], int]] = None
        self.applied_count = 0

        root = QVBoxLayout(self)
        cfg = QGroupBox("联动基准与范围")
        form = QFormLayout(cfg)

        self.scope_combo = QComboBox()
        self.scope_combo.addItem(f"已勾选条目 ({len(self._checked_indices)} 条)", "checked")
        self.scope_combo.addItem(f"表格高亮多选条目 ({len(self._selected_indices)} 条)", "selected")
        self.scope_combo.addItem(f"当前筛选结果 ({len(self._filtered_indices)} 条)", "filtered")
        self.scope_combo.addItem(f"全部条目 ({len(rows)} 条)", "all")
        if self._checked_indices:
            self.scope_combo.setCurrentIndex(0)
        elif len(self._selected_indices) > 1:
            self.scope_combo.setCurrentIndex(1)
        elif len(self._filtered_indices) < len(rows):
            self.scope_combo.setCurrentIndex(2)
        else:
            self.scope_combo.setCurrentIndex(3)
        form.addRow("作用范围:", self.scope_combo)

        self.anchor_combo = QComboBox()
        fields = DataStore.collect_numeric_fields(rows)
        preferred = ["status.hp", "status.max_hp", "status.mp", "status.max_mp", "status.attack", "price", "atk"]
        ordered = [f for f in preferred if f in fields] + [f for f in fields if f not in preferred]
        for f in ordered:
            self.anchor_combo.addItem(f, f)
        form.addRow("基准属性:", self.anchor_combo)

        mode_row = QHBoxLayout()
        self.mode_combo = QComboBox()
        self.mode_combo.addItem("按倍率调整 (×)", "mul")
        self.mode_combo.addItem("按百分比调整 (+%)", "pct")
        self.mode_combo.addItem("固定加减 (+)", "add")
        self.mode_combo.addItem("设定基准目标值 (=)", "set")
        self.spin_val = QDoubleSpinBox()
        self.spin_val.setRange(0.01, 9999999.0)
        self.spin_val.setDecimals(2)
        self.spin_val.setValue(1.50)
        mode_row.addWidget(self.mode_combo)
        mode_row.addWidget(self.spin_val)
        form.addRow("调整方式:", mode_row)

        opt_row = QHBoxLayout()
        self.chk_rewards_price = QCheckBox("同时联动价格 / 击杀奖励 (EXP/金币/AP)")
        self.chk_rewards_price.setChecked(True)
        self.chk_gentle_speed = QCheckBox("速度温和联动（减半幅度）")
        self.chk_gentle_speed.setChecked(True)
        self.btn_preview = QPushButton("👁️ 预览联动结果")
        opt_row.addWidget(self.chk_rewards_price)
        opt_row.addWidget(self.chk_gentle_speed)
        opt_row.addStretch()
        opt_row.addWidget(self.btn_preview)
        form.addRow("联动选项:", opt_row)
        root.addWidget(cfg)

        self.summary_label = QLabel("设置好基准属性与倍率后，点击「预览联动结果」")
        root.addWidget(self.summary_label)

        self.preview_table = QTableWidget(0, 5)
        self.preview_table.setHorizontalHeaderLabels(["条目", "字段", "原值", "新值", "差值"])
        self.preview_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.preview_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        root.addWidget(self.preview_table)

        foot = QHBoxLayout()
        foot.addStretch()
        self.btn_cancel = QPushButton("取消")
        self.btn_apply = QPushButton("✅ 确认联动同步")
        self.btn_apply.setEnabled(False)
        foot.addWidget(self.btn_cancel)
        foot.addWidget(self.btn_apply)
        root.addLayout(foot)

        self.mode_combo.currentIndexChanged.connect(self._on_mode_changed)
        self.btn_preview.clicked.connect(self.run_preview)
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_apply.clicked.connect(self._on_apply)

    def _on_mode_changed(self) -> None:
        m = self.mode_combo.currentData()
        if m == "mul":
            self.spin_val.setRange(0.05, 100.0)
            self.spin_val.setValue(1.50)
        elif m == "pct":
            self.spin_val.setRange(-95.0, 5000.0)
            self.spin_val.setValue(25.0)
        elif m == "add":
            self.spin_val.setRange(-999999.0, 9999999.0)
            self.spin_val.setValue(100.0)
        else:
            self.spin_val.setRange(0.0, 9999999.0)
            self.spin_val.setValue(100.0)

    def _target_indices(self) -> List[int]:
        sc = self.scope_combo.currentData()
        if sc == "checked":
            return list(self._checked_indices)
        if sc == "selected":
            return list(self._selected_indices)
        if sc == "filtered":
            return list(self._filtered_indices)
        return list(range(len(self._rows)))

    def run_preview(self) -> None:
        anchor = self.anchor_combo.currentData()
        if not anchor:
            return
        changes, apply_fn = DataStore.batch_linked_sync(
            self._rows,
            self._target_indices(),
            self._domain,
            anchor,
            self.mode_combo.currentData(),
            self.spin_val.value(),
            include_rewards_or_price=self.chk_rewards_price.isChecked(),
            gentle_speed=self.chk_gentle_speed.isChecked(),
            formulas=self._formulas,
        )
        self._pending_apply = apply_fn
        shown = changes[:500]
        self.preview_table.setRowCount(len(shown))
        for r_i, (_idx, lbl, fp, ov, nv) in enumerate(shown):
            diff = nv - ov
            self.preview_table.setItem(r_i, 0, QTableWidgetItem(lbl))
            self.preview_table.setItem(r_i, 1, QTableWidgetItem(fp))
            self.preview_table.setItem(r_i, 2, QTableWidgetItem(str(ov)))
            self.preview_table.setItem(r_i, 3, QTableWidgetItem(str(nv)))
            it_d = QTableWidgetItem(f"+{diff:g}" if diff > 0 else f"{diff:g}")
            it_d.setForeground(QColor("#6ee7b7") if diff >= 0 else QColor("#fca5a5"))
            self.preview_table.setItem(r_i, 4, it_d)
        self.summary_label.setText(f"共生成 {len(changes)} 处联动变更")
        self.btn_apply.setEnabled(len(changes) > 0)

    def _on_apply(self) -> None:
        if self._pending_apply is None:
            return
        self.applied_count = self._pending_apply()
        self.accept()


# ======================================================================
# 9. ProjectDiscoveryDialog (First-launch auto-search + manual picker)
# ======================================================================
class _ProjectScanThread(QThread):
    progress = pyqtSignal(str)
    finished_scan = pyqtSignal(list)

    def run(self) -> None:
        found = discover_projects(max_depth=4, progress_cb=self.progress.emit)
        self.finished_scan.emit([str(p) for p in found])


class ProjectDiscoveryDialog(QDialog):
    """Searches macOS developer directories for valid game projects without needing Godot running."""

    def __init__(self, *, auto_accept_single: bool = False, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("🔍 搜索并绑定游戏项目目录")
        self.resize(680, 420)
        self._auto_accept_single = auto_accept_single
        self.selected_project: Optional[Path] = None
        self._thread: Optional[_ProjectScanThread] = None

        root = QVBoxLayout(self)
        self.status_label = QLabel("正在自动搜索本地游戏项目（Desktop / Documents / Projects 等常用目录）...")
        self.status_label.setWordWrap(True)
        root.addWidget(self.status_label)

        self.list_widget = QListWidget()
        root.addWidget(self.list_widget, 1)

        row = QHBoxLayout()
        self.btn_rescan = QPushButton("🔄 重新搜索")
        self.btn_manual = QPushButton("📁 手动选择目录...")
        self.btn_use = QPushButton("✅ 使用选中项目")
        self.btn_use.setEnabled(False)
        row.addWidget(self.btn_rescan)
        row.addWidget(self.btn_manual)
        row.addStretch()
        row.addWidget(self.btn_use)
        root.addLayout(row)

        self.btn_rescan.clicked.connect(self.start_scan)
        self.btn_manual.clicked.connect(self._pick_manual)
        self.btn_use.clicked.connect(self._confirm_selected)
        self.list_widget.itemDoubleClicked.connect(lambda _it: self._confirm_selected())
        self.list_widget.currentRowChanged.connect(lambda r: self.btn_use.setEnabled(r >= 0))

        self.start_scan()

    def start_scan(self) -> None:
        if self._thread is not None and self._thread.isRunning():
            return
        self.list_widget.clear()
        self.btn_rescan.setEnabled(False)
        self.btn_use.setEnabled(False)
        self.status_label.setText("正在自动搜索游戏项目（无需启动 Godot）...")
        self._thread = _ProjectScanThread(self)
        self._thread.progress.connect(lambda p: self.status_label.setText(f"正在扫描：{p}"))
        self._thread.finished_scan.connect(self._on_scan_done)
        self._thread.start()

    def _on_scan_done(self, paths: List[str]) -> None:
        self.btn_rescan.setEnabled(True)
        self.list_widget.clear()
        for p in paths:
            path_obj = Path(p)
            it = QListWidgetItem(f"🎮 {path_obj.name}    —    {p}")
            it.setData(Qt.UserRole, p)
            self.list_widget.addItem(it)

        if not paths:
            self.status_label.setText("未在常用目录自动找到含 project.godot + json/ 的项目，请点击「手动选择目录...」。")
            return

        self.list_widget.setCurrentRow(0)
        self.status_label.setText(f"已找到 {len(paths)} 个游戏项目，已选中匹配度最高的一项：")
        if self._auto_accept_single and len(paths) == 1:
            self.selected_project = Path(paths[0])
            save_project_root(self.selected_project)
            self.accept()

    def _pick_manual(self) -> None:
        chosen = QFileDialog.getExistingDirectory(self, "选择包含 project.godot 和 json/ 的游戏项目根目录")
        if not chosen:
            return
        p = Path(chosen).resolve()
        if not is_valid_game_project(p):
            QMessageBox.warning(self, "无效目录", "所选目录必须同时包含 project.godot 文件与 json/ 文件夹。")
            return
        self.selected_project = p
        save_project_root(p)
        self.accept()

    def _confirm_selected(self) -> None:
        it = self.list_widget.currentItem()
        if it is None:
            return
        p = Path(str(it.data(Qt.UserRole))).resolve()
        self.selected_project = p
        save_project_root(p)
        self.accept()
