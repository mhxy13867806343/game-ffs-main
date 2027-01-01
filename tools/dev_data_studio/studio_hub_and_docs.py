#!/usr/bin/env python3
"""Grouped workbench launcher dialog and in-app Markdown documentation browser."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt, QUrl
from PyQt5.QtGui import QDesktopServices
from PyQt5.QtWidgets import (
    QDialog,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QScrollArea,
    QSplitter,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)


WORKSHOP_GROUPS: List[Dict[str, object]] = [
    {
        "id": "__grp_combat__",
        "title": "📊 数值与战斗工坊 (6)",
        "shortcut": "Ctrl+1",
        "items": [
            ("__balance__", "📈 数值曲线 & 试算", "Lv.1–200 数值曲线分析与战斗节奏试算沙盒"),
            ("__difficulty__", "⚖️ 全局难度曲线预设", "一键切换/预览全局难度系数预设"),
            ("__sim_loot__", "🎲 遇敌与掉率模拟", "模拟指定地图遇敌波次、掉率与期望收益"),
            ("__boss_ai__", "👹 首领 AI 与机制巡检", "检查首领阶段转换、AI 行为与限回合配置"),
            ("__magic_ladder__", "✨ 魔法性价比天梯", "对比各系魔法 MP 消耗、威力与成长梯队"),
            ("__coliseum_hub__", "🏆 斗技场与勋章巡检", "巡检斗技场擂台、深渊首领与勋章图鉴"),
        ],
    },
    {
        "id": "__grp_hero_econ__",
        "title": "🧭 角色与经济工坊 (5)",
        "shortcut": "Ctrl+2",
        "items": [
            ("__jobs__", "🧭 职业矩阵对比", "横向对比 49 个职业的成长率、技能与定位"),
            ("__loadout__", "🛡 角色配装对比器", "A/B 两套配装对比属性增益与抗性面板"),
            ("__economy__", "💰 经济与图鉴导出", "全游金币产出消耗分析与图鉴导出"),
            ("__ecology__", "🛒 全游获取途径生态", "追踪道具/装备在商店、掉落与宝箱中的来源"),
            ("__quest_audit__", "📜 支线与悬赏收益", "审计支线与悬赏任务的等级门槛与奖励梯度"),
        ],
    },
    {
        "id": "__grp_story__",
        "title": "📖 剧情与文案工坊 (3)",
        "shortcut": "Ctrl+3",
        "items": [
            ("__flags__", "🕸 剧情旗标图谱", "可视化检查主线/支线剧情旗标依赖关系"),
            ("__dialogue_qa__", "💬 文案校对与气泡预览", "跨文件校对台词、错别字与气泡排版预览"),
            ("__po_studio__", "🌐 三语 PO 译文巡检", "中/英/日三语 PO 本地化词条并排编辑"),
        ],
    },
    {
        "id": "__grp_media__",
        "title": "🎨 美术与音频工坊 (5)",
        "shortcut": "Ctrl+4",
        "items": [
            ("__habitats__", "🗺 万象群系像素总控", "28 群系栖息地怪物像素网格与驻点编辑"),
            ("__atlas_slicer__", "✂️ 图集坐标切片检视", "像素图集网格切片与 frame_region 坐标拾取"),
            ("__contact_sheet__", "🖼 美术资源拼图导出", "批量导出角色/怪物图集预览拼图"),
            ("__audio__", "🔊 音频试听与缺口", "试听 BGM/SFX 并排查引用缺失的音频路径"),
            ("__orphan_assets__", "🧹 孤立大资源扫描", "扫描未被引用的大体积图片与音频资源"),
        ],
    },
    {
        "id": "__grp_ops__",
        "title": "🛠 体检、存档与发布 (7)",
        "shortcut": "Ctrl+5",
        "items": [
            ("__publish__", "🚀 发布中心 & 回滚", "查看待发布开发覆盖 Diff、发布至生产或回滚"),
            ("__health__", "🩺 数据健康体检", "全项目跨表 ID 引用、缺失字段与异常体检"),
            ("__schema_guard__", "🧬 JSON 结构一致性", "巡检各静态 JSON 表结构字段规范"),
            ("__save__", "💾 调试存档与预设", "修改调试存档与快速生成测试预设"),
            ("__remote__", "🎮 联调遥控 & A/B方案", "向运行中的 Godot 游戏发送热重载/跳图指令"),
            ("__sqlite__", "🗄 SQLite 只读检视台", "只读查询 game.db 表结构与 SQL 数据"),
            ("__changelog__", "📝 补丁日志与备份Diff", "对比历史备份快照与生成变更日志"),
        ],
    },
]

CID_TO_GROUP: Dict[str, Dict[str, object]] = {
    item[0]: grp
    for grp in WORKSHOP_GROUPS
    for item in grp["items"]  # type: ignore[index]
}


class StudioGroupDialog(QDialog):
    """Modal launcher popup showing related workbenches in a clean card grid."""

    def __init__(
        self,
        group: Dict[str, object],
        active_cid: str = "",
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self._group = group
        self._active_cid = active_cid
        self.selected_cid: Optional[str] = None

        title = str(group.get("title", "专业工坊"))
        shortcut = str(group.get("shortcut", ""))
        self.setWindowTitle(f"{title}  [{shortcut}]" if shortcut else title)
        self.resize(760, 480)

        root = QVBoxLayout(self)
        root.setSpacing(10)

        top = QHBoxLayout()
        hdr = QLabel(f"<b>{title}</b>　<span style='color:#94a3b8;'>点击下方卡片即可进入对应工作台</span>")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("🔎 筛选当前分组工具...")
        self.search_edit.setClearButtonEnabled(True)
        top.addWidget(hdr, 1)
        top.addWidget(self.search_edit, 1)
        root.addLayout(top)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        self._host = QWidget()
        self._grid = QGridLayout(self._host)
        self._grid.setSpacing(10)
        scroll.setWidget(self._host)
        root.addWidget(scroll, 1)

        bottom = QHBoxLayout()
        bottom.addStretch()
        btn_close = QPushButton("关闭 (ESC)")
        btn_close.clicked.connect(self.reject)
        bottom.addWidget(btn_close)
        root.addLayout(bottom)

        self.search_edit.textChanged.connect(self._rebuild_cards)
        self._rebuild_cards()

    def _rebuild_cards(self) -> None:
        while self._grid.count():
            it = self._grid.takeAt(0)
            if it.widget():
                it.widget().deleteLater()

        q = self.search_edit.text().strip().lower()
        items: List[Tuple[str, str, str]] = list(self._group.get("items", []))  # type: ignore[arg-type]
        shown = [
            (cid, title, desc)
            for cid, title, desc in items
            if not q or q in cid.lower() or q in title.lower() or q in desc.lower()
        ]
        for idx, (cid, title, desc) in enumerate(shown):
            btn = QPushButton(f"{title}\n\n{desc}")
            btn.setMinimumHeight(96)
            btn.setCursor(Qt.PointingHandCursor)
            is_cur = cid == self._active_cid
            border = "#38bdf8" if is_cur else "#334155"
            bg = "#1e293b" if is_cur else "#0f172a"
            btn.setStyleSheet(
                f"QPushButton {{ text-align:left; padding:12px 14px; background:{bg}; "
                f"border:2px solid {border}; border-radius:8px; color:#e2e8f0; font-size:13px; }} "
                f"QPushButton:hover {{ background:#263349; border-color:#7dd3fc; }}"
            )
            btn.clicked.connect(lambda _=False, target=cid: self._pick(target))
            self._grid.addWidget(btn, idx // 2, idx % 2)

        if not shown:
            lbl = QLabel("当前关键词下无匹配工坊。")
            lbl.setAlignment(Qt.AlignCenter)
            self._grid.addWidget(lbl, 0, 0, 1, 2)

    def _pick(self, cid: str) -> None:
        self.selected_cid = cid
        self.accept()


class StudioDocsDialog(QDialog):
    """In-app Markdown documentation browser for Dev Data Studio and project docs."""

    PINNED_DOCS: Tuple[Tuple[str, str], ...] = (
        ("tools/dev_data_studio/README.md", "📘 开发期数据工坊使用指南"),
        ("docs/PROJECT_SCHEDULE.md", "📅 游戏开发总排期与需求记录"),
        ("AGENTS.md", "🧭 项目开发规范与约束 (AGENTS.md)"),
        ("data/README.md", "🗄 数据目录与 SQLite 说明"),
    )

    def __init__(
        self,
        project_root: Path,
        initial_rel: str = "tools/dev_data_studio/README.md",
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self._project_root = Path(project_root)
        self._docs: List[Tuple[str, str, Path]] = []
        self._current_path: Optional[Path] = None

        self.setWindowTitle("📚 数据工坊 & 项目文档中心")
        self.resize(1020, 680)

        root = QVBoxLayout(self)
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("🔎 搜索文档标题或文件名（如 README / SCHEDULE / FENGDU）...")
        self.search_edit.setClearButtonEnabled(True)
        self.btn_open_ext = QPushButton("🔗 系统默认打开")
        self.btn_reveal = QPushButton("📂 在 Finder 显示")
        top.addWidget(self.search_edit, 1)
        top.addWidget(self.btn_open_ext)
        top.addWidget(self.btn_reveal)
        root.addLayout(top)

        split = QSplitter(Qt.Horizontal)
        self.doc_list = QListWidget()
        self.viewer = QTextBrowser()
        self.viewer.setOpenExternalLinks(True)
        split.addWidget(self.doc_list)
        split.addWidget(self.viewer)
        split.setSizes([290, 710])
        root.addWidget(split, 1)

        bottom = QHBoxLayout()
        self.path_lbl = QLabel("")
        self.path_lbl.setStyleSheet("color:#94a3b8;")
        btn_close = QPushButton("关闭 (ESC)")
        btn_close.clicked.connect(self.accept)
        bottom.addWidget(self.path_lbl, 1)
        bottom.addWidget(btn_close)
        root.addLayout(bottom)

        self.search_edit.textChanged.connect(self._refresh_list)
        self.doc_list.currentItemChanged.connect(self._on_doc_selected)
        self.btn_open_ext.clicked.connect(self._open_external)
        self.btn_reveal.clicked.connect(self._reveal_in_finder)

        self._scan_docs()
        self._refresh_list(select_rel=initial_rel)

    def _scan_docs(self) -> None:
        self._docs.clear()
        seen = set()
        for rel, label in self.PINNED_DOCS:
            p = self._project_root / rel
            if p.is_file():
                seen.add(rel)
                self._docs.append((rel, label, p))

        docs_dir = self._project_root / "docs"
        if docs_dir.is_dir():
            for p in sorted(docs_dir.glob("*.md")):
                rel = p.relative_to(self._project_root).as_posix()
                if rel in seen:
                    continue
                seen.add(rel)
                self._docs.append((rel, f"📄 {p.name}", p))

    def _refresh_list(self, _text: str = "", select_rel: str = "") -> None:
        q = self.search_edit.text().strip().lower()
        self.doc_list.blockSignals(True)
        self.doc_list.clear()
        target_row = 0
        for rel, label, p in self._docs:
            if q and q not in rel.lower() and q not in label.lower():
                continue
            it = QListWidgetItem(label)
            it.setData(Qt.UserRole, (rel, str(p)))
            it.setToolTip(rel)
            row_idx = self.doc_list.count()
            self.doc_list.addItem(it)
            if select_rel and rel == select_rel:
                target_row = row_idx
        self.doc_list.blockSignals(False)
        if self.doc_list.count() > 0:
            self.doc_list.setCurrentRow(target_row)
            self._on_doc_selected(self.doc_list.currentItem(), None)

    def _on_doc_selected(self, cur: Optional[QListWidgetItem], _prev: Optional[QListWidgetItem]) -> None:
        if cur is None:
            return
        rel, path_str = cur.data(Qt.UserRole)
        p = Path(path_str)
        self._current_path = p
        self.path_lbl.setText(rel)
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except Exception as exc:
            self.viewer.setPlainText(f"无法读取文档：{exc}")
            return
        if hasattr(self.viewer, "setMarkdown"):
            self.viewer.setMarkdown(text)
        else:
            self.viewer.setPlainText(text)

    def _open_external(self) -> None:
        if self._current_path and self._current_path.is_file():
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self._current_path)))

    def _reveal_in_finder(self) -> None:
        if self._current_path and self._current_path.is_file():
            subprocess.run(["open", "-R", str(self._current_path)], check=False)
