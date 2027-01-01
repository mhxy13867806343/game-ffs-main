#!/usr/bin/env python3
"""PyQt5 Dev Data Studio main window (dev-only tool)."""

from __future__ import annotations

import argparse
import copy
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QColor, QKeySequence
from PyQt5.QtWidgets import (
    QAction,
    QApplication,
    QButtonGroup,
    QComboBox,
    QDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMenu,
    QMessageBox,
    QPushButton,
    QShortcut,
    QSplitter,
    QStackedWidget,
    QToolBar,
    QToolButton,
    QVBoxLayout,
    QWidget,
)

# Ensure local imports work regardless of current working directory.
STUDIO_DIR = Path(__file__).resolve().parent
if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))

from data_store import CATEGORIES, PARTY_DB_REL, PARTY_DB_VIRTUAL_REL, DataStore, TableTarget
from project_locator import discover_projects, resolve_startup_project, save_project_root
from health_validator import HealthCheckWidget
from visual_and_search import GlobalSearchDialog
from balance_sandbox import BalanceSandboxWidget
from audio_inspector import AudioInspectorWidget
from economy_analyzer import EconomyAnalyzerWidget
from save_studio import SaveStudioWidget
from dev_remote_and_profiles import DevRemoteWidget
from economy_and_flags import EconomyEcologyWidget, StoryFlagGraphWidget
from job_matrix import JobMatrixWidget
from dialogue_script_studio import DialogueScriptStudioWidget
from encounter_loot_sim import EncounterLootSimWidget
from patch_changelog_diff import PatchChangelogWidget
from habitat_biome_board import HabitatBiomeBoardWidget
from trilingual_po_studio import TrilingualPoStudioWidget
from atlas_slicer_tool import AtlasSlicerWidget
from difficulty_presets import DifficultyPresetWidget
from asset_orphan_scanner import AssetOrphanScannerWidget
from gear_loadout_builder import GearLoadoutBuilderWidget
from command_palette_and_favs import CommandPaletteDialog, StudioPrefsStore
from sqlite_inspector import SqliteInspectorWidget
from magic_efficiency_ladder import MagicEfficiencyLadderWidget
from boss_timeline_inspector import BossTimelineInspectorWidget
from quest_reward_audit import QuestRewardAuditWidget
from studio_theme_and_shortcuts import (
    ShortcutCheatsheetDialog,
    StudioAppearanceDialog,
    apply_studio_theme,
)
from studio_hub_and_docs import (
    CID_TO_GROUP,
    WORKSHOP_GROUPS,
    StudioDocsDialog,
    StudioGroupDialog,
)
from contact_sheet_exporter import ContactSheetExporterWidget
from json_schema_guard import JsonSchemaGuardWidget
from coliseum_and_achievement_hub import ColiseumAndAchievementHubWidget
from dev_bridge import (
    BuildMacDialog,
    GitIsolationDialog,
    SelfTestDialog,
    check_git_isolation,
    launch_godot_project,
)
from widgets import (
    JsonTreeEditorWidget,
    NpcDialogueEditorWidget,
    ProjectDiscoveryDialog,
    PublishCenterWidget,
    StoryEditorWidget,
    TableRecordEditorWidget,
    TextReplaceDialog,
)

DARK_QSS = """
QMainWindow, QDialog, QWidget {
    background-color: #131820;
    color: #e6edf3;
    font-size: 13px;
}
QToolBar {
    background-color: #19202b;
    border-bottom: 1px solid #2b3545;
    padding: 6px;
    spacing: 8px;
}
QPushButton {
    background-color: #242e3d;
    color: #e6edf3;
    border: 1px solid #364459;
    border-radius: 6px;
    padding: 6px 12px;
}
QPushButton:hover {
    background-color: #2e3b4e;
    border-color: #4f6482;
}
QPushButton:pressed {
    background-color: #1c2430;
}
QPushButton:disabled {
    color: #6b7685;
    background-color: #19202b;
    border-color: #252d3a;
}
QPushButton:checked {
    background-color: #1d4ed8;
    border-color: #60a5fa;
    color: #ffffff;
}
QLineEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    background-color: #0e131a;
    color: #e6edf3;
    border: 1px solid #2d3748;
    border-radius: 5px;
    padding: 5px 8px;
}
QLineEdit:focus, QPlainTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus {
    border-color: #60a5fa;
}
QListWidget, QTreeWidget, QTableWidget {
    background-color: #0e131a;
    color: #e6edf3;
    border: 1px solid #2b3545;
    border-radius: 6px;
    alternate-background-color: #151c26;
}
QListWidget::item, QTreeWidget::item {
    padding: 5px 6px;
}
QListWidget::item:selected, QTreeWidget::item:selected, QTableWidget::item:selected {
    background-color: #1e3a5f;
    color: #ffffff;
}
QHeaderView::section {
    background-color: #1a222e;
    color: #9fb0c3;
    border: none;
    border-right: 1px solid #2b3545;
    border-bottom: 1px solid #2b3545;
    padding: 6px;
    font-weight: bold;
}
QGroupBox {
    border: 1px solid #2b3545;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 12px;
    font-weight: bold;
    color: #93c5fd;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 6px;
}
QTabWidget::pane {
    border: 1px solid #2b3545;
    border-radius: 6px;
}
QTabBar::tab {
    background-color: #19202b;
    color: #9fb0c3;
    padding: 7px 14px;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    margin-right: 2px;
}
QTabBar::tab:selected {
    background-color: #242e3d;
    color: #ffffff;
    border-bottom: 2px solid #60a5fa;
}
QSplitter::handle {
    background-color: #222b38;
    width: 4px;
}
"""


class MainWindow(QMainWindow):
    """Main window for Dev Data Studio."""

    def __init__(self, store: Optional[DataStore] = None) -> None:
        super().__init__()
        self.store = store or DataStore()
        self.setWindowTitle("罪终幻想 · 开发期数据工坊 (Dev Data Studio - 仅开发使用)")
        self.resize(1440, 880)

        self._cur_category = CATEGORIES[0][0]
        self._cur_files: List[str] = []
        self._cur_rel: Optional[str] = None
        self._cur_data: Any = None
        self._prod_data: Any = None
        self._cur_view_mode: str = "tree_only"
        self._cur_targets: List[TableTarget] = []
        self._dirty = False
        self._prefs = StudioPrefsStore(self.store.project_root)
        self._nav_history: List[str] = []
        self._nav_index: int = -1
        self._nav_jumping: bool = False
        self._undo_stacks: Dict[str, List[Any]] = {}
        self._redo_stacks: Dict[str, List[Any]] = {}
        self._session_history: List[Tuple[str, str, str]] = []
        self._undo_timer = QTimer(self)
        self._undo_timer.setSingleShot(True)
        self._undo_timer.setInterval(600)
        self._undo_timer.timeout.connect(self._commit_undo_snapshot)

        self._git_timer = QTimer(self)
        self._git_timer.setInterval(10000)
        self._git_timer.timeout.connect(self._refresh_git_pill)

        self._build_menubar()
        self._build_toolbar()
        self._build_body()
        self._bind_shortcuts()

        self.table_editor.set_project_root(self.store.project_root)
        self.npc_editor.set_project_root(self.store.project_root)
        self.story_editor.set_project_root(self.store.project_root)
        self._select_category(0)
        self._refresh_status_pill()
        self._refresh_git_pill()
        self._git_timer.start()
        apply_studio_theme(self, self._prefs.theme_name, self._prefs.font_size)

    def _build_menubar(self) -> None:
        mb = self.menuBar()

        # 1. 文件
        m_file = mb.addMenu("文件(&F)")
        self.act_menu_save = m_file.addAction("💾 保存热更新\tCtrl+S", self.save_current_overlay)
        m_file.addAction("📂 切换游戏项目...\tCtrl+O", self.switch_project_dialog)
        m_file.addSeparator()
        m_file.addAction("🚀 发布中心 & 回滚\tCtrl+P", self.jump_to_publish_center)
        m_file.addAction("📦 打包 macOS App...", self.open_pack_dialog)
        m_file.addSeparator()
        m_file.addAction("退出\tCtrl+Q", self.close)

        # 2. 编辑
        m_edit = mb.addMenu("编辑(&E)")
        self.act_menu_undo = m_edit.addAction("↩ 撤销\tCtrl+Z", self.undo_current)
        self.act_menu_redo = m_edit.addAction("↪ 重做\tCtrl+Shift+Z", self.redo_current)
        m_edit.addSeparator()
        self.act_menu_batch = m_edit.addAction("⚡ 批量调参...\tCtrl+B", self.open_batch_tune)
        self.act_menu_replace = m_edit.addAction("🔎 批量替换...\tCtrl+H", self.open_text_replace)
        m_edit.addAction("📜 会话修改历史...", self.open_history_dialog)
        m_edit.addSeparator()
        self.act_menu_revert = m_edit.addAction("↺ 重置当前表为默认\tCtrl+R", self.revert_current_to_prod)
        self.act_menu_reset_all = m_edit.addAction("⟲ 全局重置默认...", self.reset_all_to_default)

        # 3. 工坊（关联分组弹窗 + 二级直达）
        m_hub = mb.addMenu("工坊(&W)")
        for grp in WORKSHOP_GROUPS:
            gid = str(grp["id"])
            gtitle = str(grp["title"])
            gkey = str(grp["shortcut"])
            m_hub.addAction(f"{gtitle} (弹窗)\t{gkey}", lambda _=False, target=gid: self.open_group_dialog(target))
            sub = m_hub.addMenu(f"    ↳ {gtitle}")
            for cid, title, _desc in grp["items"]:  # type: ignore[attr-defined]
                sub.addAction(title, lambda _=False, c=cid: self.open_workbench(c))
        m_hub.addSeparator()
        m_hub.addAction("⌨️ 全局命令面板...\tCtrl+Shift+P", self.open_command_palette)
        m_hub.addAction("🔍 全局跨表反查...\tCtrl+K", self.open_global_search)

        # 4. 运行与外观
        m_run = mb.addMenu("运行与外观(&R)")
        m_run.addAction("▶ 启动 Godot 调试游戏\tCtrl+G", self.launch_debug_game)
        m_run.addSeparator()
        m_run.addAction("🎨 外观与字号设置...", self.open_appearance_dialog)
        m_run.addAction("🛡 Git 隔离安全监控...", self.open_git_isolation_dialog)

        # 5. 文档与帮助
        m_docs = mb.addMenu("📚 文档与帮助(&H)")
        m_docs.addAction("📘 数据工坊使用指南\tCtrl+D", lambda: self.open_docs_dialog("tools/dev_data_studio/README.md"))
        m_docs.addAction("📅 项目开发总排期 (PROJECT_SCHEDULE.md)", lambda: self.open_docs_dialog("docs/PROJECT_SCHEDULE.md"))
        m_docs.addAction("🧭 项目开发规范 (AGENTS.md)", lambda: self.open_docs_dialog("AGENTS.md"))
        m_docs.addAction("📚 全部项目文档浏览器...\tCtrl+Shift+D", lambda: self.open_docs_dialog(""))
        m_docs.addSeparator()
        m_docs.addAction("❓ 快捷键速查表\tF1", self.open_shortcuts_dialog)

    def _build_toolbar(self) -> None:
        tb = QToolBar("主工具栏")
        tb.setMovable(False)
        self.addToolBar(tb)

        self.btn_save = QPushButton("💾 保存热更新")
        self.btn_save.setToolTip("保存当前修改到开发覆盖并触发热更新 (Ctrl+S)")
        self.btn_undo = QPushButton("↩ 撤销")
        self.btn_undo.setToolTip("撤销上一步修改 (Ctrl+Z)")
        self.btn_redo = QPushButton("↪ 重做")
        self.btn_redo.setToolTip("重做已撤销的修改 (Ctrl+Shift+Z)")
        self.btn_global_search = QPushButton("🔍 全局反查")
        self.btn_global_search.setToolTip("跨全项目反查道具/怪物/NPC 引用 (Ctrl+K)")
        self.btn_publish = QPushButton("🚀 发布")
        self.btn_publish.setToolTip("打开生产发布中心 & 回滚 (Ctrl+P)")
        self.btn_launch_game = QPushButton("▶ 启动游戏")
        self.btn_launch_game.setToolTip("启动调试模式 Godot 游戏 (Ctrl+G)")

        # 分组下拉 1: 批量与重置
        self.btn_batch_menu = QToolButton()
        self.btn_batch_menu.setText("⚡ 批量与重置 ▾")
        self.btn_batch_menu.setPopupMode(QToolButton.InstantPopup)
        m_batch = QMenu(self.btn_batch_menu)
        self.act_tb_batch = m_batch.addAction("⚡ 批量调参 (Ctrl+B)", self.open_batch_tune)
        self.act_tb_replace = m_batch.addAction("🔎 批量替换 (Ctrl+H)", self.open_text_replace)
        m_batch.addAction("📜 会话修改历史", self.open_history_dialog)
        m_batch.addSeparator()
        self.act_tb_revert = m_batch.addAction("↺ 重置当前表 (Ctrl+R)", self.revert_current_to_prod)
        self.act_tb_reset_all = m_batch.addAction("⟲ 全局重置默认", self.reset_all_to_default)
        self.btn_batch_menu.setMenu(m_batch)

        # 分组下拉 2: 专业工坊
        self.btn_hub_menu = QToolButton()
        self.btn_hub_menu.setText("🧩 专业工坊 ▾")
        self.btn_hub_menu.setPopupMode(QToolButton.InstantPopup)
        m_hub_tb = QMenu(self.btn_hub_menu)
        for grp in WORKSHOP_GROUPS:
            gid = str(grp["id"])
            gtitle = str(grp["title"])
            gkey = str(grp["shortcut"])
            m_hub_tb.addAction(f"{gtitle} ({gkey})", lambda _=False, target=gid: self.open_group_dialog(target))
        m_hub_tb.addSeparator()
        m_hub_tb.addAction("⌨️ 命令面板 (Ctrl+Shift+P)", self.open_command_palette)
        self.btn_hub_menu.setMenu(m_hub_tb)

        # 分组下拉 3: 文档与设置
        self.btn_docs_menu = QToolButton()
        self.btn_docs_menu.setText("📚 文档与设置 ▾")
        self.btn_docs_menu.setPopupMode(QToolButton.InstantPopup)
        m_docs_tb = QMenu(self.btn_docs_menu)
        m_docs_tb.addAction("📘 数据工坊指南 (Ctrl+D)", lambda: self.open_docs_dialog("tools/dev_data_studio/README.md"))
        m_docs_tb.addAction("📅 项目总排期", lambda: self.open_docs_dialog("docs/PROJECT_SCHEDULE.md"))
        m_docs_tb.addAction("📚 全部文档 (Ctrl+Shift+D)", lambda: self.open_docs_dialog(""))
        m_docs_tb.addSeparator()
        m_docs_tb.addAction("❓ 快捷键速查 (F1)", self.open_shortcuts_dialog)
        m_docs_tb.addAction("🎨 外观与字号", self.open_appearance_dialog)
        m_docs_tb.addAction("🧪 运行工坊全量自检", self.open_self_test_dialog)
        m_docs_tb.addAction("📦 打包 macOS App", self.open_pack_dialog)
        m_docs_tb.addAction("📂 切换项目 (Ctrl+O)", self.switch_project_dialog)
        self.btn_docs_menu.setMenu(m_docs_tb)

        self.btn_nav_back = QPushButton("◀")
        self.btn_nav_back.setToolTip("后退到上一个打开的表 (Alt+Left)")
        self.btn_nav_fwd = QPushButton("▶")
        self.btn_nav_fwd.setToolTip("前进到下一个打开的表 (Alt+Right)")
        self.btn_nav_back.clicked.connect(self.nav_back)
        self.btn_nav_fwd.clicked.connect(self.nav_forward)

        tb.addWidget(self.btn_nav_back)
        tb.addWidget(self.btn_nav_fwd)
        tb.addWidget(self.btn_save)
        tb.addWidget(self.btn_undo)
        tb.addWidget(self.btn_redo)
        tb.addWidget(self.btn_batch_menu)
        tb.addWidget(self.btn_global_search)
        tb.addWidget(self.btn_hub_menu)
        tb.addWidget(self.btn_publish)
        tb.addWidget(self.btn_launch_game)
        tb.addWidget(self.btn_docs_menu)

        spacer = QWidget()
        spacer.setSizePolicy(spacer.sizePolicy().Expanding, spacer.sizePolicy().Preferred)
        tb.addWidget(spacer)

        self.git_pill = QPushButton("🛡 隔离安全")
        self.git_pill.setToolTip("点击查看 DevDataStudio Git 隔离监控详情")
        tb.addWidget(self.git_pill)

        self.status_pill = QLabel()
        self.status_pill.setStyleSheet(
            "background-color:#1c2533; border:1px solid #334155; border-radius:12px; padding:5px 12px; color:#7dd3fc; font-weight:bold;"
        )
        tb.addWidget(self.status_pill)

        self.btn_save.clicked.connect(self.save_current_overlay)
        self.btn_undo.clicked.connect(self.undo_current)
        self.btn_redo.clicked.connect(self.redo_current)
        self.btn_global_search.clicked.connect(self.open_global_search)
        self.btn_publish.clicked.connect(self.jump_to_publish_center)
        self.btn_launch_game.clicked.connect(self.launch_debug_game)
        self.git_pill.clicked.connect(self.open_git_isolation_dialog)

    def _build_body(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)
        outer = QHBoxLayout(central)
        outer.setContentsMargins(8, 8, 8, 8)

        main_split = QSplitter(Qt.Horizontal)
        outer.addWidget(main_split)

        # Left navigation pane (vertical splitter between categories and files/favorites)
        nav = QSplitter(Qt.Vertical)
        cat_box = QWidget()
        cat_l = QVBoxLayout(cat_box)
        cat_l.setContentsMargins(0, 0, 0, 0)
        cat_l.setSpacing(4)
        cat_l.addWidget(QLabel("数据分类 & 专业工坊"))
        self.cat_filter = QLineEdit()
        self.cat_filter.setPlaceholderText("筛选分类或工坊分组...")
        self.cat_filter.setClearButtonEnabled(True)
        cat_l.addWidget(self.cat_filter)
        self.cat_list = QListWidget()
        for cid, label in CATEGORIES:
            it = QListWidgetItem(label)
            it.setData(Qt.UserRole, cid)
            self.cat_list.addItem(it)

        sep_it = QListWidgetItem("── 专业工坊（点击弹窗）──")
        sep_it.setFlags(Qt.NoItemFlags)
        sep_it.setForeground(QColor("#64748b"))
        self.cat_list.addItem(sep_it)

        for grp in WORKSHOP_GROUPS:
            gid = str(grp["id"])
            it = QListWidgetItem(f"{grp['title']}  [{grp['shortcut']}]")
            it.setData(Qt.UserRole, gid)
            it.setForeground(QColor("#93c5fd"))
            self.cat_list.addItem(it)
        cat_l.addWidget(self.cat_list, 1)
        nav.addWidget(cat_box)

        file_box = QWidget()
        fl = QVBoxLayout(file_box)
        fl.setContentsMargins(0, 0, 0, 0)
        fl.setSpacing(4)

        fav_row = QHBoxLayout()
        self.fav_combo = QComboBox()
        self.btn_toggle_fav = QPushButton("☆ 收藏")
        self.btn_toggle_fav.setToolTip("收藏/取消收藏当前文件")
        fav_row.addWidget(self.fav_combo, 1)
        fav_row.addWidget(self.btn_toggle_fav)
        fl.addLayout(fav_row)

        self.file_filter = QLineEdit()
        self.file_filter.setPlaceholderText("筛选当前分类文件...")
        fl.addWidget(self.file_filter)

        self.file_list = QListWidget()
        fl.addWidget(self.file_list, 1)
        nav.addWidget(file_box)
        nav.setSizes([360, 420])

        main_split.addWidget(nav)

        # Center workspace
        work = QWidget()
        wl = QVBoxLayout(work)
        wl.setContentsMargins(0, 0, 0, 0)
        wl.setSpacing(6)

        header = QHBoxLayout()
        self.file_path_label = QLabel("未选择文件")
        self.file_path_label.setStyleSheet("font-weight:bold; font-size:14px;")
        self.file_badge = QLabel("生产原版")
        self.file_badge.setStyleSheet("padding:3px 10px; border-radius:10px; background:#1f2937; color:#9ca3af;")

        self.btn_switch_group = QPushButton("🧩 切换同组工坊")
        self.btn_switch_group.setVisible(False)
        self.btn_switch_group.clicked.connect(self._reopen_current_group)
        self.btn_view_special = QPushButton("专属视图")
        self.btn_view_special.setCheckable(True)
        self.btn_view_tree = QPushButton("JSON 树与源码")
        self.btn_view_tree.setCheckable(True)
        self.view_group = QButtonGroup(self)
        self.view_group.addButton(self.btn_view_special, 0)
        self.view_group.addButton(self.btn_view_tree, 1)

        header.addWidget(self.file_path_label)
        header.addWidget(self.file_badge)
        header.addStretch()
        header.addWidget(self.btn_switch_group)
        header.addWidget(self.btn_view_special)
        header.addWidget(self.btn_view_tree)
        wl.addLayout(header)

        self.stack = QStackedWidget()
        self.table_editor = TableRecordEditorWidget()
        self.npc_editor = NpcDialogueEditorWidget()
        self.story_editor = StoryEditorWidget()
        self.tree_editor = JsonTreeEditorWidget()
        self.publish_center = PublishCenterWidget(self.store)
        self.health_widget = HealthCheckWidget(self.store)
        self.balance_widget = BalanceSandboxWidget(self.store)
        self.audio_widget = AudioInspectorWidget(self.store)
        self.economy_widget = EconomyAnalyzerWidget(self.store)
        self.save_widget = SaveStudioWidget(self.store)
        self.remote_widget = DevRemoteWidget(self.store)
        self.ecology_widget = EconomyEcologyWidget(self.store)
        self.flags_widget = StoryFlagGraphWidget(self.store)
        self.jobs_widget = JobMatrixWidget(self.store)
        self.dialogue_qa_widget = DialogueScriptStudioWidget(self.store)
        self.loot_sim_widget = EncounterLootSimWidget(self.store)
        self.changelog_widget = PatchChangelogWidget(self.store)
        self.habitats_widget = HabitatBiomeBoardWidget(self.store)
        self.po_studio_widget = TrilingualPoStudioWidget(self.store)
        self.atlas_slicer_widget = AtlasSlicerWidget(self.store)
        self.difficulty_widget = DifficultyPresetWidget(self.store)
        self.orphan_assets_widget = AssetOrphanScannerWidget(self.store)
        self.loadout_widget = GearLoadoutBuilderWidget(self.store)
        self.sqlite_widget = SqliteInspectorWidget(self.store)
        self.magic_ladder_widget = MagicEfficiencyLadderWidget(self.store)
        self.boss_ai_widget = BossTimelineInspectorWidget(self.store)
        self.quest_audit_widget = QuestRewardAuditWidget(self.store)
        self.contact_sheet_widget = ContactSheetExporterWidget(self.store)
        self.schema_guard_widget = JsonSchemaGuardWidget(self.store)
        self.coliseum_hub_widget = ColiseumAndAchievementHubWidget(self.store)

        self.stack.addWidget(self.table_editor)    # 0
        self.stack.addWidget(self.npc_editor)      # 1
        self.stack.addWidget(self.story_editor)    # 2
        self.stack.addWidget(self.tree_editor)     # 3
        self.stack.addWidget(self.publish_center)  # 4
        self.stack.addWidget(self.health_widget)   # 5
        self.stack.addWidget(self.balance_widget)  # 6
        self.stack.addWidget(self.audio_widget)    # 7
        self.stack.addWidget(self.economy_widget)  # 8
        self.stack.addWidget(self.save_widget)     # 9
        self.stack.addWidget(self.remote_widget)   # 10
        self.stack.addWidget(self.ecology_widget)  # 11
        self.stack.addWidget(self.flags_widget)    # 12
        self.stack.addWidget(self.jobs_widget)     # 13
        self.stack.addWidget(self.dialogue_qa_widget)  # 14
        self.stack.addWidget(self.loot_sim_widget)     # 15
        self.stack.addWidget(self.changelog_widget)    # 16
        self.stack.addWidget(self.habitats_widget)     # 17
        self.stack.addWidget(self.po_studio_widget)    # 18
        self.stack.addWidget(self.atlas_slicer_widget) # 19
        self.stack.addWidget(self.difficulty_widget)   # 20
        self.stack.addWidget(self.orphan_assets_widget) # 21
        self.stack.addWidget(self.loadout_widget)      # 22
        self.stack.addWidget(self.sqlite_widget)       # 23
        self.stack.addWidget(self.magic_ladder_widget) # 24
        self.stack.addWidget(self.boss_ai_widget)      # 25
        self.stack.addWidget(self.quest_audit_widget)  # 26
        self.stack.addWidget(self.contact_sheet_widget) # 27
        self.stack.addWidget(self.schema_guard_widget)  # 28
        self.stack.addWidget(self.coliseum_hub_widget)  # 29
        wl.addWidget(self.stack, 1)

        main_split.addWidget(work)
        main_split.setSizes([300, 1120])

        self.cat_list.currentRowChanged.connect(self._on_category_row)
        self.cat_list.itemClicked.connect(self._on_category_item_clicked)
        self.cat_filter.textChanged.connect(self._filter_categories)
        self.file_filter.textChanged.connect(self._refresh_file_list)
        self.file_list.currentItemChanged.connect(self._on_file_item_selected)
        self.btn_toggle_fav.clicked.connect(self._toggle_current_favorite)
        self.fav_combo.activated.connect(self._on_fav_combo_selected)
        self.btn_view_special.clicked.connect(lambda: self._switch_view_mode(False))
        self.btn_view_tree.clicked.connect(lambda: self._switch_view_mode(True))

        self.table_editor.data_changed.connect(self._mark_dirty)
        self.npc_editor.data_changed.connect(self._mark_dirty)
        self.story_editor.data_changed.connect(self._mark_dirty)
        self.tree_editor.data_changed.connect(self._on_tree_changed)
        self.publish_center.published_or_rolled_back.connect(self._on_publish_or_rollback)
        self.health_widget.jump_requested.connect(self.jump_to_record)
        self.balance_widget.jump_requested.connect(self.jump_to_record)
        self.ecology_widget.jump_requested.connect(self.jump_to_record)
        self.flags_widget.jump_requested.connect(self.jump_to_record)
        self.jobs_widget.jump_requested.connect(self.jump_to_record)
        self.dialogue_qa_widget.jump_requested.connect(self.jump_to_record)
        self.habitats_widget.jump_requested.connect(self.jump_to_record)
        self.magic_ladder_widget.jump_requested.connect(self.jump_to_record)
        self.boss_ai_widget.jump_requested.connect(self.jump_to_record)
        self.quest_audit_widget.jump_requested.connect(self.jump_to_record)
        self.schema_guard_widget.jump_requested.connect(self.jump_to_record)
        self.coliseum_hub_widget.jump_requested.connect(self.jump_to_record)
        self.habitats_widget.overlay_updated.connect(self._on_publish_or_rollback)
        self.health_widget.overlay_updated.connect(self._on_publish_or_rollback)
        self.difficulty_widget.overlay_updated.connect(self._on_publish_or_rollback)
        self.remote_widget.profiles_changed.connect(self._on_publish_or_rollback)

    def _bind_shortcuts(self) -> None:
        QShortcut(QKeySequence("Ctrl+S"), self, activated=self.save_current_overlay)
        QShortcut(QKeySequence("Ctrl+Z"), self, activated=self.undo_current)
        QShortcut(QKeySequence("Ctrl+Shift+Z"), self, activated=self.redo_current)
        QShortcut(QKeySequence("Ctrl+B"), self, activated=self.open_batch_tune)
        QShortcut(QKeySequence("Ctrl+H"), self, activated=self.open_text_replace)
        QShortcut(QKeySequence("Ctrl+R"), self, activated=self.revert_current_to_prod)
        QShortcut(QKeySequence("Ctrl+P"), self, activated=self.jump_to_publish_center)
        QShortcut(QKeySequence("Ctrl+G"), self, activated=self.launch_debug_game)
        QShortcut(QKeySequence("Ctrl+O"), self, activated=self.switch_project_dialog)
        QShortcut(QKeySequence("Ctrl+K"), self, activated=self.open_global_search)
        QShortcut(QKeySequence("Ctrl+Shift+P"), self, activated=self.open_command_palette)
        QShortcut(QKeySequence("Ctrl+D"), self, activated=lambda: self.open_docs_dialog("tools/dev_data_studio/README.md"))
        QShortcut(QKeySequence("Ctrl+Shift+D"), self, activated=lambda: self.open_docs_dialog(""))
        QShortcut(QKeySequence("Ctrl+Q"), self, activated=self.close)
        QShortcut(QKeySequence("Alt+Left"), self, activated=self.nav_back)
        QShortcut(QKeySequence("Alt+Right"), self, activated=self.nav_forward)
        QShortcut(QKeySequence("F1"), self, activated=self.open_shortcuts_dialog)
        for idx, grp in enumerate(WORKSHOP_GROUPS, start=1):
            gid = str(grp["id"])
            QShortcut(QKeySequence(f"Ctrl+{idx}"), self, activated=lambda g=gid: self.open_group_dialog(g))

    def _select_category(self, row: int) -> None:
        self.cat_list.setCurrentRow(row)

    def _filter_categories(self, query: str) -> None:
        q = query.strip().lower()
        for i in range(self.cat_list.count()):
            it = self.cat_list.item(i)
            cid = str(it.data(Qt.UserRole) or "")
            if not cid:
                it.setHidden(bool(q))
                continue
            it.setHidden(bool(q) and q not in it.text().lower())

    def _on_category_item_clicked(self, item: QListWidgetItem) -> None:
        cid = str(item.data(Qt.UserRole) or "")
        if cid.startswith("__grp_"):
            self.open_group_dialog(cid)

    def open_group_dialog(self, group_id: str) -> None:
        grp = next((g for g in WORKSHOP_GROUPS if str(g["id"]) == group_id), None)
        if grp is None:
            return
        dlg = StudioGroupDialog(grp, active_cid=self._cur_category, parent=self)
        if dlg.exec_() == QDialog.Accepted and dlg.selected_cid:
            self.open_workbench(dlg.selected_cid)

    def _reopen_current_group(self) -> None:
        grp = CID_TO_GROUP.get(self._cur_category)
        if grp is not None:
            self.open_group_dialog(str(grp["id"]))

    def open_docs_dialog(self, initial_rel: str = "tools/dev_data_studio/README.md") -> None:
        StudioDocsDialog(self.store.project_root, initial_rel=initial_rel, parent=self).exec_()

    def _on_category_row(self, row: int) -> None:
        if row < 0:
            return
        cid = str(self.cat_list.item(row).data(Qt.UserRole) or "")
        if not cid or cid.startswith("__grp_"):
            return
        self.open_workbench(cid)

    def open_workbench(self, cid: str) -> None:
        if cid == "__health__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__health__"
            self.file_list.clear()
            self.file_path_label.setText("🩺 全项目数据健康体检 & 跨表引用校验")
            self.file_badge.setText("数据体检")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.stack.setCurrentIndex(5)
            self._update_toolbar_state()
            return

        if cid == "__balance__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__balance__"
            self.file_list.clear()
            self.file_path_label.setText("📈 Lv.1–200 数值曲线分析 & 战斗节奏试算沙盒")
            self.file_badge.setText("数值沙盒")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.balance_widget.ensure_loaded()
            self.stack.setCurrentIndex(6)
            self._update_toolbar_state()
            return

        if cid == "__audio__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__audio__"
            self.file_list.clear()
            self.file_path_label.setText("🔊 音频资源试听与缺口扫描台")
            self.file_badge.setText("音频巡检")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.audio_widget.ensure_loaded()
            self.stack.setCurrentIndex(7)
            self._update_toolbar_state()
            return

        if cid == "__economy__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__economy__"
            self.file_list.clear()
            self.file_path_label.setText("💰 商店经济异常分析与 HTML 图鉴导出")
            self.file_badge.setText("经济分析")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.economy_widget.ensure_loaded()
            self.stack.setCurrentIndex(8)
            self._update_toolbar_state()
            return

        if cid == "__save__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__save__"
            self.file_list.clear()
            self.file_path_label.setText("💾 调试存档编辑器 & 一键测试档生成")
            self.file_badge.setText("存档工坊")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.stack.setCurrentIndex(9)
            self._update_toolbar_state()
            return

        if cid == "__remote__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__remote__"
            self.file_list.clear()
            self.file_path_label.setText("🎮 游戏内调试遥控器 & A/B 调参方案切换")
            self.file_badge.setText("联调遥控")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.remote_widget.ensure_loaded()
            self.stack.setCurrentIndex(10)
            self._update_toolbar_state()
            return

        if cid == "__ecology__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__ecology__"
            self.file_list.clear()
            self.file_path_label.setText("🛒 全游戏经济与获取途径生态总览")
            self.file_badge.setText("获取生态")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.ecology_widget.ensure_loaded()
            self.stack.setCurrentIndex(11)
            self._update_toolbar_state()
            return

        if cid == "__flags__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__flags__"
            self.file_list.clear()
            self.file_path_label.setText("🕸 剧情旗标与任务依赖可视化图谱")
            self.file_badge.setText("旗标图谱")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.flags_widget.ensure_loaded()
            self.stack.setCurrentIndex(12)
            self._update_toolbar_state()
            return

        if cid == "__jobs__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__jobs__"
            self.file_list.clear()
            self.file_path_label.setText("🧭 职业成长、习得魔法与六维雷达对比")
            self.file_badge.setText("职业矩阵")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.jobs_widget.ensure_loaded()
            self.stack.setCurrentIndex(13)
            self._update_toolbar_state()
            return

        if cid == "__dialogue_qa__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__dialogue_qa__"
            self.file_list.clear()
            self.file_path_label.setText("💬 对话文案校对 & HD-2D 气泡折行预览")
            self.file_badge.setText("文案校对")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.dialogue_qa_widget.ensure_loaded()
            self.stack.setCurrentIndex(14)
            self._update_toolbar_state()
            return

        if cid == "__sim_loot__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__sim_loot__"
            self.file_list.clear()
            self.file_path_label.setText("🎲 蒙特卡洛遇敌与掉率模拟器")
            self.file_badge.setText("遇敌模拟")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.loot_sim_widget.ensure_loaded()
            self.stack.setCurrentIndex(15)
            self._update_toolbar_state()
            return

        if cid == "__changelog__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__changelog__"
            self.file_list.clear()
            self.file_path_label.setText("📝 语义级补丁更新日志与跨备份 Diff 对比")
            self.file_badge.setText("更新日志")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.changelog_widget.ensure_loaded()
            self.stack.setCurrentIndex(16)
            self._update_toolbar_state()
            return

        if cid == "__habitats__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__habitats__"
            self.file_list.clear()
            self.file_path_label.setText("🗺 万象栖息地 28 群系像素网格总控")
            self.file_badge.setText("群系总控")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.habitats_widget.ensure_loaded()
            self.stack.setCurrentIndex(17)
            self._update_toolbar_state()
            return

        if cid == "__po_studio__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__po_studio__"
            self.file_list.clear()
            self.file_path_label.setText("🌐 三语 PO 译文巡检与并排编辑器")
            self.file_badge.setText("三语译文")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.po_studio_widget.ensure_loaded()
            self.stack.setCurrentIndex(18)
            self._update_toolbar_state()
            return

        if cid == "__atlas_slicer__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__atlas_slicer__"
            self.file_list.clear()
            self.file_path_label.setText("✂️ 像素图集坐标量取与切片检视器")
            self.file_badge.setText("图集切片")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.atlas_slicer_widget.ensure_loaded()
            self.stack.setCurrentIndex(19)
            self._update_toolbar_state()
            return

        if cid == "__difficulty__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__difficulty__"
            self.file_list.clear()
            self.file_path_label.setText("⚖️ 全局难度曲线重塑预设库")
            self.file_badge.setText("难度重塑")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.stack.setCurrentIndex(20)
            self._update_toolbar_state()
            return

        if cid == "__orphan_assets__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__orphan_assets__"
            self.file_list.clear()
            self.file_path_label.setText("🧹 孤立大资源扫描器（只读巡检）")
            self.file_badge.setText("资源体检")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.orphan_assets_widget.ensure_loaded()
            self.stack.setCurrentIndex(21)
            self._update_toolbar_state()
            return

        if cid == "__loadout__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__loadout__"
            self.file_list.clear()
            self.file_path_label.setText("🛡 角色配装 A/B 对比与抗性模拟器")
            self.file_badge.setText("配装对比")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.loadout_widget.ensure_loaded()
            self.stack.setCurrentIndex(22)
            self._update_toolbar_state()
            return

        if cid == "__sqlite__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__sqlite__"
            self.file_list.clear()
            self.file_path_label.setText("🗄 SQLite game.db 只读查询与结构检视台")
            self.file_badge.setText("只读库")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.sqlite_widget.ensure_loaded()
            self.stack.setCurrentIndex(23)
            self._update_toolbar_state()
            return

        if cid == "__magic_ladder__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__magic_ladder__"
            self.file_list.clear()
            self.file_path_label.setText("✨ 魔法与技能 MP 性价比天梯榜")
            self.file_badge.setText("法术天梯")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.magic_ladder_widget.ensure_loaded()
            self.stack.setCurrentIndex(24)
            self._update_toolbar_state()
            return

        if cid == "__boss_ai__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__boss_ai__"
            self.file_list.clear()
            self.file_path_label.setText("👹 首领 AI 行动模式与抗性机制巡检器")
            self.file_badge.setText("首领巡检")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.boss_ai_widget.ensure_loaded()
            self.stack.setCurrentIndex(25)
            self._update_toolbar_state()
            return

        if cid == "__quest_audit__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__quest_audit__"
            self.file_list.clear()
            self.file_path_label.setText("📜 支线任务与悬赏收益梯度审计表")
            self.file_badge.setText("任务审计")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.quest_audit_widget.ensure_loaded()
            self.stack.setCurrentIndex(26)
            self._update_toolbar_state()
            return

        if cid == "__contact_sheet__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__contact_sheet__"
            self.file_list.clear()
            self.file_path_label.setText("🖼 美术资源拼图总览生成器 (Contact Sheet PNG)")
            self.file_badge.setText("拼图导出")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.contact_sheet_widget.ensure_loaded()
            self.stack.setCurrentIndex(27)
            self._update_toolbar_state()
            return

        if cid == "__schema_guard__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__schema_guard__"
            self.file_list.clear()
            self.file_path_label.setText("🧬 JSON 结构一致性与类型漂移巡检器")
            self.file_badge.setText("结构巡检")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.schema_guard_widget.ensure_loaded()
            self.stack.setCurrentIndex(28)
            self._update_toolbar_state()
            return

        if cid == "__coliseum_hub__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__coliseum_hub__"
            self.file_list.clear()
            self.file_path_label.setText("🏆 斗技场与勋章/图鉴覆盖巡检台")
            self.file_badge.setText("斗技图鉴")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.coliseum_hub_widget.ensure_loaded()
            self.stack.setCurrentIndex(29)
            self._update_toolbar_state()
            return

        if cid == "__publish__":
            if not self._confirm_leave_dirty():
                return
            self._cur_category = "__publish__"
            self.file_list.clear()
            self.file_path_label.setText("🚀 生产发布中心 & 历史备份回滚")
            self.file_badge.setText("发布管理")
            self.btn_view_special.setVisible(False)
            self.btn_view_tree.setVisible(False)
            self.publish_center.refresh()
            self.stack.setCurrentIndex(4)
            self._update_toolbar_state()
            return

        self._cur_category = cid
        self.btn_view_special.setVisible(True)
        self.btn_view_tree.setVisible(True)
        self._cur_files = self.store.list_files_for_category(cid)
        self._refresh_file_list()
        if self.file_list.count() > 0:
            self.file_list.setCurrentRow(0)

    def _refresh_file_list(self) -> None:
        friendly_labels = {
            "characters/character_roster.json": "全角色名录(34人)",
            PARTY_DB_VIRTUAL_REL: "初始小队数值(5人)",
            "static/data/master_progression_and_stat_ceilings_data.json": "角色原型与属性上限",
            "static/data/dialogue_portrait_and_inquiry_flow_data.json": "主角肖像与询问",
            "story/party_bonds.json": "队友羁绊",
            "story/camp_talks.json": "营地闲聊",
            "story/camp_nights.json": "营地夜话",
            "story/hero_farewells.json": "英雄告别",
            "monsters/normal_monsters.json": "常规魔物(122)",
            "coliseum/bosses.json": "斗技场首领(5)",
            "static/scene/world/story_encounter_resolver.json": "剧情首领战(18组)",
            "static/data/boss_campaign_catalog_data.json": "主线首领名录(15)",
            "static/scene/world/chrono_city.json": "次元城(时辰/生肖)",
            "static/scene/world/necropolis_undead.json": "亡灵之城·不死族",
            "static/scene/world/necropolis_encounter.json": "亡灵之城·四季守卫",
            "static/scene/world/necropolis_judgement.json": "亡灵之主·阿努比斯",
            "static/scene/world/fengdu_battle.json": "酆都冥案首领",
            "static/data/superboss_omega_shinryu_data.json": "超级首领(欧米茄/神龙)",
            "static/data/coliseum_league_roster.json": "斗技场擂台(20擂主)",
            "static/data/ancient_page_monsters_data.json": "古代图书馆首领",
            "static/battle/dynamic_boss_state_observer.json": "动态等级缩放表",
            "maps/area_levels.json": "全图地区等级表",
            "maps/exploration_residents.json": "世界居民NPC",
            "story/story.json": "主线章节与角色",
            "story/optional_event_requirements.json": "支线前置条件(4)",
            "job/jobs.json": "职业全表(49职)",
            "job/mastery_memorial.json": "职业精通纪念",
            "static/data/magic_spell_catalog_master_data.json": "魔法总表",
            "static/data/job_technique_catalog_master_data.json": "职业特技总表",
            "static/data/blue_magic_full_spellbook_data.json": "青魔法全图鉴",
            "battle/battle_quiz_questions.json": "战斗知识问答(100题)",
            "battle/battle_world_events.json": "战斗世界事件",
            "battle/boss_trials.json": "首领试炼规则",
            "battle/status_effects.json": "异常状态配置",
            "coliseum/abyss_floors.json": "深渊楼层配置",
            "encyclopedia/cross_world_650_catalog.json": "跨世界650图鉴",
        }
        q = self.file_filter.text().strip().lower()
        overlays = set(self.store.list_overlays())
        self.file_list.blockSignals(True)
        self.file_list.clear()
        for rel in self._cur_files:
            label = friendly_labels.get(rel, rel)
            if q and q not in rel.lower() and q not in label.lower():
                continue
            is_ov = rel in overlays or (rel == self._cur_rel and self._dirty)
            prefix = "● " if is_ov else "  "
            it = QListWidgetItem(f"{prefix}{label}")
            it.setData(Qt.UserRole, rel)
            it.setToolTip(PARTY_DB_REL if rel == PARTY_DB_VIRTUAL_REL else f"json/{rel}")
            if is_ov:
                it.setForeground(QColor("#fb923c"))
            self.file_list.addItem(it)
        self.file_list.blockSignals(False)

    def _confirm_leave_dirty(self) -> bool:
        if not self._dirty or self._cur_rel is None:
            return True
        box = QMessageBox(self)
        box.setWindowTitle("未保存的修改")
        box.setText(f"{self._cur_rel} 有尚未热更新的修改，是否先保存？")
        btn_save = box.addButton("💾 保存并热更新", QMessageBox.AcceptRole)
        btn_drop = box.addButton("放弃改动", QMessageBox.DestructiveRole)
        box.addButton("取消", QMessageBox.RejectRole)
        box.exec_()
        clicked = box.clickedButton()
        if clicked == btn_save:
            return self.save_current_overlay()
        if clicked == btn_drop:
            self._dirty = False
            return True
        return False

    def _on_file_item_selected(self, cur: Optional[QListWidgetItem], prev: Optional[QListWidgetItem]) -> None:
        if cur is None:
            return
        rel = str(cur.data(Qt.UserRole))
        if rel == self._cur_rel:
            return
        if not self._confirm_leave_dirty():
            if prev is not None:
                self.file_list.blockSignals(True)
                self.file_list.setCurrentItem(prev)
                self.file_list.blockSignals(False)
            return
        self.open_file(rel)

    def open_file(self, rel_path: str) -> None:
        try:
            data, is_ov = self.store.read_effective(rel_path)
            prod = self.store.read_production(rel_path)
        except Exception as e:
            QMessageBox.critical(self, "读取失败", f"无法打开 {rel_path}:\n{e}")
            return

        self._cur_rel = rel_path
        self._cur_data = data
        self._prod_data = prod
        self._dirty = False
        self._prefs.record_recent(rel_path)
        self._refresh_fav_combo()
        if not self._nav_jumping:
            if self._nav_index < 0 or self._nav_history[self._nav_index] != rel_path:
                self._nav_history = self._nav_history[: self._nav_index + 1]
                self._nav_history.append(rel_path)
                if len(self._nav_history) > 40:
                    self._nav_history.pop(0)
                self._nav_index = len(self._nav_history) - 1
        self._undo_stacks[rel_path] = [copy.deepcopy(data)]
        self._redo_stacks[rel_path] = []

        view_mode, targets = DataStore.detect_view_mode(rel_path, data)
        self._cur_view_mode = view_mode
        self._cur_targets = targets

        self.file_path_label.setText(PARTY_DB_REL if rel_path == PARTY_DB_VIRTUAL_REL else f"json/{rel_path}")
        self._update_badge(is_ov)
        self._load_active_editor(force_tree=(view_mode == "tree_only"))
        self._update_toolbar_state()

    def _load_active_editor(self, *, force_tree: bool = False) -> None:
        if self._cur_rel is None:
            return
        if force_tree or self._cur_view_mode == "tree_only":
            self.btn_view_special.setEnabled(self._cur_view_mode != "tree_only")
            self.btn_view_tree.setChecked(True)
            self.tree_editor.load_data(self._cur_rel, self._cur_data)
            self.stack.setCurrentIndex(3)
            return

        self.btn_view_special.setEnabled(True)
        self.btn_view_special.setChecked(True)
        if self._cur_view_mode == "npc_residents":
            self.npc_editor.load_data(self._cur_data)
            self.stack.setCurrentIndex(1)
        elif self._cur_view_mode == "story_chapters":
            self.story_editor.load_data(self._cur_data)
            self.stack.setCurrentIndex(2)
        else:
            self.table_editor.load_data(self._cur_rel, self._cur_data, self._prod_data, self._cur_targets)
            self.stack.setCurrentIndex(0)

    def _switch_view_mode(self, to_tree: bool) -> None:
        self._load_active_editor(force_tree=to_tree)
        self._update_toolbar_state()

    def _mark_dirty(self) -> None:
        if self._cur_rel is None:
            return
        self._dirty = True
        self._undo_timer.start()
        self._update_badge(self.store.has_overlay(self._cur_rel))
        self._update_toolbar_state()

    def _commit_undo_snapshot(self) -> None:
        if self._cur_rel is None or self._cur_data is None:
            return
        stack = self._undo_stacks.setdefault(self._cur_rel, [])
        if not stack or stack[-1] != self._cur_data:
            stack.append(copy.deepcopy(self._cur_data))
            if len(stack) > 30:
                stack.pop(0)
            self._redo_stacks[self._cur_rel] = []
        self._update_toolbar_state()

    def _on_tree_changed(self, new_root: Any) -> None:
        self._cur_data = new_root
        self._mark_dirty()

    def _update_badge(self, is_ov: bool) -> None:
        if self._dirty:
            self.file_badge.setText("有未保存修改")
            self.file_badge.setStyleSheet("padding:3px 10px; border-radius:10px; background:#7c2d12; color:#fed7aa;")
        elif is_ov:
            self.file_badge.setText("开发映射中")
            self.file_badge.setStyleSheet("padding:3px 10px; border-radius:10px; background:#1e3a8a; color:#bfdbfe;")
        else:
            self.file_badge.setText("生产原版")
            self.file_badge.setStyleSheet("padding:3px 10px; border-radius:10px; background:#1f2937; color:#9ca3af;")

    def _update_toolbar_state(self) -> None:
        in_special_tab = self._cur_category in (
            "__publish__",
            "__health__",
            "__balance__",
            "__audio__",
            "__economy__",
            "__save__",
            "__remote__",
            "__ecology__",
            "__flags__",
            "__jobs__",
            "__dialogue_qa__",
            "__sim_loot__",
            "__changelog__",
            "__habitats__",
            "__po_studio__",
            "__atlas_slicer__",
            "__difficulty__",
            "__orphan_assets__",
            "__loadout__",
            "__sqlite__",
            "__magic_ladder__",
            "__boss_ai__",
            "__quest_audit__",
            "__contact_sheet__",
            "__schema_guard__",
            "__coliseum_hub__",
        )
        has_file = (not in_special_tab) and (self._cur_rel is not None)
        can_batch = has_file and self.stack.currentIndex() == 0
        self.btn_save.setEnabled(has_file)
        self.act_menu_save.setEnabled(has_file)
        self.act_tb_batch.setEnabled(can_batch)
        self.act_menu_batch.setEnabled(can_batch)
        self.act_tb_replace.setEnabled(not in_special_tab)
        self.act_menu_replace.setEnabled(not in_special_tab)
        self.btn_switch_group.setVisible(in_special_tab and self._cur_category in CID_TO_GROUP)
        stack = self._undo_stacks.get(self._cur_rel or "", [])
        rstack = self._redo_stacks.get(self._cur_rel or "", [])
        self.btn_undo.setEnabled(has_file and len(stack) > 1)
        self.act_menu_undo.setEnabled(has_file and len(stack) > 1)
        self.btn_redo.setEnabled(has_file and len(rstack) > 0)
        self.act_menu_redo.setEnabled(has_file and len(rstack) > 0)
        self.btn_nav_back.setEnabled(self._nav_index > 0)
        self.btn_nav_fwd.setEnabled(self._nav_index >= 0 and self._nav_index < len(self._nav_history) - 1)
        self.btn_toggle_fav.setEnabled(has_file)
        if has_file and self._cur_rel in self._prefs.favorites:
            self.btn_toggle_fav.setText("★ 已藏")
        else:
            self.btn_toggle_fav.setText("☆ 收藏")
        can_revert = has_file and (self._dirty or self.store.has_overlay(self._cur_rel or ""))
        can_reset_all = self._dirty or len(self.store.list_overlays()) > 0
        self.act_tb_revert.setEnabled(can_revert)
        self.act_menu_revert.setEnabled(can_revert)
        self.act_tb_reset_all.setEnabled(can_reset_all)
        self.act_menu_reset_all.setEnabled(can_reset_all)

    def _refresh_status_pill(self) -> None:
        m = self.store.read_manifest()
        rev = int(m.get("revision", 0))
        cnt = len(self.store.list_overlays())
        proj_name = self.store.project_root.name
        self.status_pill.setText(f"📂 {proj_name}  |  🔥 热更新 Rev #{rev}  |  待发布草稿 {cnt} 张")

    def switch_project_dialog(self) -> None:
        if not self._confirm_leave_dirty():
            return
        dlg = ProjectDiscoveryDialog(auto_accept_single=False, parent=self)
        if dlg.exec_() == QDialog.Accepted and dlg.selected_project is not None:
            self.store = DataStore(dlg.selected_project)
            self._prefs = StudioPrefsStore(self.store.project_root)
            self.table_editor.set_project_root(self.store.project_root)
            self.npc_editor.set_project_root(self.store.project_root)
            self.story_editor.set_project_root(self.store.project_root)
            self.publish_center._store = self.store
            self.health_widget.set_store(self.store)
            self.balance_widget.set_store(self.store)
            self.audio_widget.set_store(self.store)
            self.economy_widget.set_store(self.store)
            self.save_widget.set_store(self.store)
            self.remote_widget.set_store(self.store)
            self.ecology_widget.set_store(self.store)
            self.flags_widget.set_store(self.store)
            self.jobs_widget.set_store(self.store)
            self.dialogue_qa_widget.set_store(self.store)
            self.loot_sim_widget.set_store(self.store)
            self.changelog_widget.set_store(self.store)
            self.habitats_widget.set_store(self.store)
            self.po_studio_widget.set_store(self.store)
            self.atlas_slicer_widget.set_store(self.store)
            self.difficulty_widget.set_store(self.store)
            self.orphan_assets_widget.set_store(self.store)
            self.loadout_widget.set_store(self.store)
            self.sqlite_widget.set_store(self.store)
            self.magic_ladder_widget.set_store(self.store)
            self.boss_ai_widget.set_store(self.store)
            self.quest_audit_widget.set_store(self.store)
            self.contact_sheet_widget.set_store(self.store)
            self.schema_guard_widget.set_store(self.store)
            self.coliseum_hub_widget.set_store(self.store)
            self._cur_rel = None
            self._cur_data = None
            self._dirty = False
            self._select_category(0)
            self._on_category_row(0)
            self._refresh_status_pill()
            self._refresh_git_pill()

    def save_current_overlay(self) -> bool:
        if self._cur_rel is None or self._cur_data is None:
            return False
        if self._undo_timer.isActive():
            self._undo_timer.stop()
            self._commit_undo_snapshot()
        manifest = self.store.save_overlay(self._cur_rel, self._cur_data)
        synced = False
        if self._cur_rel == "equipment/equipment.json" and isinstance(self._cur_data, list):
            synced = self.store.sync_coliseum_unique_from_equipment(self._cur_data)
        self._dirty = False
        self._update_badge(True)
        self._record_history(self._cur_rel, f"保存热更新 Rev #{manifest['revision']}")
        self._refresh_file_list()
        self._refresh_status_pill()
        self._refresh_git_pill()
        self._update_toolbar_state()
        extra = "（已同步斗技场 2070-2074）" if synced else ""
        self.statusBar().showMessage(
            f"已写入开发覆盖并触发热更新 Rev #{manifest['revision']} -> {self._cur_rel} {extra}",
            5000,
        )
        return True

    def undo_current(self) -> None:
        if self._cur_rel is None:
            return
        if self._undo_timer.isActive():
            self._undo_timer.stop()
            self._commit_undo_snapshot()
        stack = self._undo_stacks.get(self._cur_rel, [])
        if len(stack) <= 1:
            return
        popped = stack.pop()
        self._redo_stacks.setdefault(self._cur_rel, []).append(popped)
        self._cur_data = copy.deepcopy(stack[-1])
        self._dirty = True
        self._load_active_editor(force_tree=(self.stack.currentIndex() == 3))
        self._update_badge(self.store.has_overlay(self._cur_rel))
        self._update_toolbar_state()

    def redo_current(self) -> None:
        if self._cur_rel is None:
            return
        rstack = self._redo_stacks.get(self._cur_rel, [])
        if not rstack:
            return
        nxt = rstack.pop()
        self._undo_stacks.setdefault(self._cur_rel, []).append(copy.deepcopy(nxt))
        self._cur_data = copy.deepcopy(nxt)
        self._dirty = True
        self._load_active_editor(force_tree=(self.stack.currentIndex() == 3))
        self._update_badge(self.store.has_overlay(self._cur_rel))
        self._update_toolbar_state()

    def _record_history(self, rel_path: str, action: str) -> None:
        ts = datetime.now().strftime("%H:%M:%S")
        self._session_history.append((ts, rel_path, action))
        if len(self._session_history) > 200:
            self._session_history.pop(0)

    def open_history_dialog(self) -> None:
        dlg = QDialog(self)
        dlg.setWindowTitle("📜 本次会话改动记录")
        dlg.resize(640, 420)
        lay = QVBoxLayout(dlg)
        lw = QListWidget()
        if not self._session_history:
            lw.addItem("（本次会话尚未保存任何修改）")
        else:
            for ts, rel, act in reversed(self._session_history):
                lw.addItem(f"[{ts}]  {rel}  —  {act}")
        lay.addWidget(lw)
        btn = QPushButton("关闭")
        btn.clicked.connect(dlg.accept)
        lay.addWidget(btn)
        dlg.exec_()

    def open_global_search(self) -> None:
        dlg = GlobalSearchDialog(self.store, self)
        if dlg.exec_() == QDialog.Accepted and dlg.selected_rel:
            self.jump_to_record(dlg.selected_rel, dlg.selected_record_id)

    def _refresh_fav_combo(self) -> None:
        self.fav_combo.blockSignals(True)
        self.fav_combo.clear()
        self.fav_combo.addItem("⭐ 收藏 / 最近打开...", "")
        for rel in self._prefs.favorites:
            self.fav_combo.addItem(f"★ {rel}", rel)
        for rel in self._prefs.recent_files:
            if rel not in self._prefs.favorites:
                self.fav_combo.addItem(f"🕒 {rel}", rel)
        self.fav_combo.blockSignals(False)

    def _toggle_current_favorite(self) -> None:
        if not self._cur_rel:
            return
        self._prefs.toggle_favorite(self._cur_rel)
        self._refresh_fav_combo()
        self._update_toolbar_state()

    def _on_fav_combo_selected(self, idx: int) -> None:
        rel = self.fav_combo.itemData(idx)
        if isinstance(rel, str) and rel:
            self.jump_to_record(rel, "-")

    def nav_back(self) -> None:
        if self._nav_index <= 0:
            return
        self._nav_index -= 1
        self._nav_jumping = True
        try:
            self.jump_to_record(self._nav_history[self._nav_index], "-")
        finally:
            self._nav_jumping = False
        self._update_toolbar_state()

    def nav_forward(self) -> None:
        if self._nav_index < 0 or self._nav_index >= len(self._nav_history) - 1:
            return
        self._nav_index += 1
        self._nav_jumping = True
        try:
            self.jump_to_record(self._nav_history[self._nav_index], "-")
        finally:
            self._nav_jumping = False
        self._update_toolbar_state()

    def open_command_palette(self) -> None:
        entries = []
        for idx_c, (_cid, label) in enumerate(CATEGORIES):
            entries.append((f"[分类] {label}", lambda r=idx_c: self._select_category(r)))
        for grp in WORKSHOP_GROUPS:
            gid = str(grp["id"])
            entries.append((f"[工坊弹窗] {grp['title']} ({grp['shortcut']})", lambda g=gid: self.open_group_dialog(g)))
            for cid, title, _desc in grp["items"]:  # type: ignore[attr-defined]
                entries.append((f"[工坊] {title}", lambda c=cid: self.open_workbench(c)))
        entries.append(("[文档] 📘 数据工坊使用指南 (Ctrl+D)", lambda: self.open_docs_dialog("tools/dev_data_studio/README.md")))
        entries.append(("[文档] 📅 项目开发总排期", lambda: self.open_docs_dialog("docs/PROJECT_SCHEDULE.md")))
        entries.append(("[文档] 📚 全部项目文档 (Ctrl+Shift+D)", lambda: self.open_docs_dialog("")))
        entries.append(("[命令] 💾 保存热更新 (Ctrl+S)", self.save_current_overlay))
        entries.append(("[命令] 🔍 全局跨表反查 (Ctrl+K)", self.open_global_search))
        entries.append(("[命令] ▶ 启动 Godot 调试游戏 (Ctrl+G)", self.launch_debug_game))
        entries.append(("[命令] 🧪 运行工坊全量自检", self.open_self_test_dialog))
        entries.append(("[命令] 📦 重新打包 DevDataStudio.app", self.open_pack_dialog))
        for rel in self._prefs.favorites:
            entries.append((f"[★ 收藏] {rel}", lambda r=rel: self.jump_to_record(r, "-")))
        for rel in self.store._all_json_rel_paths()[:250]:
            entries.append((f"[文件] {rel}", lambda r=rel: self.jump_to_record(r, "-")))
        dlg = CommandPaletteDialog(entries, self)
        if dlg.exec_() == QDialog.Accepted:
            dlg.run_chosen()

    def jump_to_record(self, rel_path: str, record_id: str) -> None:
        if not self._confirm_leave_dirty():
            return
        all_idx = next((i for i, (cid, _) in enumerate(CATEGORIES) if cid == "all_static"), 0)
        self._select_category(all_idx)
        for row in range(self.file_list.count()):
            it = self.file_list.item(row)
            if str(it.data(Qt.UserRole)) == rel_path:
                self.file_list.setCurrentRow(row)
                break
        if self._cur_rel != rel_path:
            self.open_file(rel_path)
        if record_id and record_id != "-" and self.stack.currentIndex() == 0:
            self.table_editor.select_record_by_id(record_id)

    def launch_debug_game(self) -> None:
        ok, msg = launch_godot_project(self.store.project_root)
        self.statusBar().showMessage(msg, 5000)
        if not ok:
            QMessageBox.warning(self, "启动失败", msg)

    def open_pack_dialog(self) -> None:
        BuildMacDialog(self.store.project_root, self).exec_()

    def open_self_test_dialog(self) -> None:
        SelfTestDialog(self).exec_()

    def open_appearance_dialog(self) -> None:
        dlg = StudioAppearanceDialog(self._prefs.theme_name, self._prefs.font_size, self)
        if dlg.exec_() == QDialog.Accepted:
            self._prefs.theme_name = dlg.selected_theme
            self._prefs.font_size = dlg.selected_font
            self._prefs.save()
            apply_studio_theme(self, self._prefs.theme_name, self._prefs.font_size)

    def open_shortcuts_dialog(self) -> None:
        ShortcutCheatsheetDialog(self).exec_()

    def open_git_isolation_dialog(self) -> None:
        GitIsolationDialog(self.store.project_root, self).exec_()
        self._refresh_git_pill()

    def _refresh_git_pill(self) -> None:
        res = check_git_isolation(self.store.project_root)
        if res["ok"]:
            self.git_pill.setText("🛡 隔离安全")
            self.git_pill.setStyleSheet(
                "background:#064e3b; color:#a7f3d0; border:1px solid #10b981; border-radius:10px; padding:4px 10px;"
            )
        else:
            cnt = len(res["staged_forbidden"])
            self.git_pill.setText(f"🚨 隔离告警 ({cnt})")
            self.git_pill.setStyleSheet(
                "background:#7f1d1d; color:#fecaca; border:1px solid #ef4444; border-radius:10px; padding:4px 10px; font-weight:bold;"
            )

    def revert_current_to_prod(self) -> None:
        if self._cur_rel is None:
            return
        has_ov = self.store.has_overlay(self._cur_rel)
        if not has_ov and not self._dirty:
            return
        if QMessageBox.question(self, "重置当前表", f"确定丢弃 {self._cur_rel} 的修改与开发覆盖，还原为生产原版吗？") != QMessageBox.Yes:
            return
        self._undo_timer.stop()
        if has_ov:
            self.store.discard_overlay(self._cur_rel)
        self._dirty = False
        self.open_file(self._cur_rel)
        self._refresh_file_list()
        self._refresh_status_pill()
        self.statusBar().showMessage(f"已重置当前表为生产默认 -> {self._cur_rel}", 4000)

    def reset_all_to_default(self, *, confirm: bool = True) -> None:
        overlays = self.store.list_overlays()
        if not overlays and not self._dirty:
            return
        if confirm:
            msg = f"确定全局重置吗？\n\n将清空全部 {len(overlays)} 份开发覆盖表与当前未保存修改，回归最初的生产默认数据。"
            if QMessageBox.question(self, "全局重置默认", msg) != QMessageBox.Yes:
                return
        self._undo_timer.stop()
        cnt = self.store.discard_all_overlays()
        self._dirty = False
        if self._cur_rel is not None:
            self.open_file(self._cur_rel)
        if self._cur_category == "__publish__":
            self.publish_center.refresh()
        self._refresh_file_list()
        self._refresh_status_pill()
        self._update_toolbar_state()
        self.statusBar().showMessage(f"已完成全局重置默认（已清理 {cnt} 份开发覆盖）", 5000)

    def open_batch_tune(self) -> None:
        if self.stack.currentIndex() == 0:
            self.table_editor.open_batch_dialog()

    def open_text_replace(self) -> None:
        dlg = TextReplaceDialog(self.store, self._cur_rel, self._cur_data, self._cur_files, self)
        if dlg.exec_() == QMessageBox.Accepted:
            if dlg.current_file_replaced is not None:
                self._cur_data = dlg.current_file_replaced
                self._mark_dirty()
                self._load_active_editor(force_tree=(self.stack.currentIndex() == 3))
            if dlg.saved_overlay_files:
                self._refresh_file_list()
                self._refresh_status_pill()
                self.statusBar().showMessage(f"已批量替换并热更新 {len(dlg.saved_overlay_files)} 张表", 5000)

    def jump_to_publish_center(self) -> None:
        self.open_workbench("__publish__")

    def _on_publish_or_rollback(self) -> None:
        self._record_history("publish_center", "生产发布或回滚")
        self._refresh_status_pill()
        self._refresh_git_pill()

    def closeEvent(self, event) -> None:
        if self._confirm_leave_dirty():
            event.accept()
        else:
            event.ignore()


def _run_audit_cli(project_root: Path, json_out: Optional[str], strict: bool) -> int:
    import json as _json
    from health_validator import DataHealthValidator
    from trilingual_po_studio import check_po_row, parse_po_file

    store = DataStore(project_root)
    issues = DataHealthValidator(store).validate()
    errs = [i for i in issues if i.severity == "error"]
    warns = [i for i in issues if i.severity == "warning"]
    infos = [i for i in issues if i.severity == "info"]
    iso = check_git_isolation(project_root)

    loc_dir = project_root / "localization"
    po_issues = 0
    po_total = 0
    if loc_dir.is_dir():
        groups = sorted({p.name.rsplit(".", 2)[0] for p in loc_dir.glob("*.po")})
        for grp in groups:
            zh = parse_po_file(loc_dir / f"{grp}.zh.po")[1]
            en = parse_po_file(loc_dir / f"{grp}.en.po")[1]
            ja = parse_po_file(loc_dir / f"{grp}.ja.po")[1]
            for k in set(zh.keys()) | set(en.keys()) | set(ja.keys()):
                po_total += 1
                if check_po_row(k, zh.get(k, ""), en.get(k, ""), ja.get(k, ""))[0] != "ok":
                    po_issues += 1

    report = {
        "project": str(project_root),
        "health": {"errors": len(errs), "warnings": len(warns), "infos": len(infos)},
        "po": {"total": po_total, "issues": po_issues},
        "git_isolation_ok": bool(iso["ok"]),
        "staged_forbidden": iso["staged_forbidden"],
        "sample_errors": [f"{e.rel_path}#{e.record_id}: {e.message}" for e in errs[:20]],
    }
    print(f"AUDIT_CLI_SUMMARY: errors={len(errs)} warnings={len(warns)} infos={len(infos)} po_issues={po_issues}/{po_total} git_ok={iso['ok']}")
    if json_out:
        Path(json_out).write_text(_json.dumps(report, ensure_ascii=False, indent=2), "utf-8")
        print(f"AUDIT_CLI_JSON_WRITTEN: {json_out}")
    if not iso["ok"]:
        return 2
    if strict and errs:
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Dev Data Studio")
    parser.add_argument("--project", default=None, help="Game project root path")
    parser.add_argument("--discover", action="store_true", help="Force project auto-discovery")
    parser.add_argument("--smoke-test", action="store_true", help="Run startup discovery smoke test and exit")
    parser.add_argument("--audit-cli", action="store_true", help="Run headless CLI health + PO + Git isolation audit")
    parser.add_argument("--json-out", default=None, help="Optional JSON report path for --audit-cli")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on health errors in --audit-cli")
    args, qt_args = parser.parse_known_args()

    if args.audit_cli:
        root = resolve_startup_project(cli_project=args.project, force_discover=False)
        if root is None:
            print("AUDIT_CLI_FAIL: project not found")
            return 1
        return _run_audit_cli(root, args.json_out, args.strict)

    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    app = QApplication([sys.argv[0]] + qt_args)
    app.setStyle("Fusion")
    app.setStyleSheet(DARK_QSS)

    project_root = resolve_startup_project(cli_project=args.project, force_discover=args.discover)
    if project_root is None:
        if args.smoke_test:
            found = discover_projects(max_depth=4)
            if not found:
                print("PACKAGED SMOKE FAIL: no project found")
                return 1
            project_root = found[0]
            save_project_root(project_root)
        else:
            dlg = ProjectDiscoveryDialog(auto_accept_single=True)
            if dlg.exec_() != QDialog.Accepted or dlg.selected_project is None:
                return 0
            project_root = dlg.selected_project

    store = DataStore(project_root)
    win = MainWindow(store)
    if args.smoke_test:
        win.open_file("monsters/normal_monsters.json")
        win.open_file("equipment/equipment.json")
        if store.list_files_for_category("characters"):
            win.open_file(store.list_files_for_category("characters")[0])
        print(f"PACKAGED SMOKE PASS: {project_root}")
        win.close()
        return 0

    win.show()
    return app.exec_()


if __name__ == "__main__":
    raise SystemExit(main())
