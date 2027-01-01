#!/usr/bin/env python3
"""Lv.1-200 balance curve charts, outlier detector, habitat stat profiler, and combat sandbox."""

from __future__ import annotations

import csv
import math
import statistics
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import QPointF, Qt, pyqtSignal
from PyQt5.QtGui import QColor, QFont, QPainter, QPainterPath, QPen
from PyQt5.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QToolTip,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_VIRTUAL_REL


MODEL_BIASES: Dict[str, Dict[str, float]] = {
    "forest_wolf": {"atk": 1.10, "spd": 1.08, "mdef": 0.94},
    "iron_crab": {"hp": 1.12, "def": 1.22, "spd": 0.86},
    "jellyfish": {"mp": 1.35, "matk": 1.14, "mdef": 1.16, "def": 0.90},
    "killer_bee": {"spd": 1.22, "atk": 1.06, "hp": 0.88},
    "wood_spirit": {"spi": 1.18, "mp": 1.25, "mdef": 1.12, "atk": 0.92},
    "wyvern_whelp": {"hp": 1.10, "atk": 1.10, "matk": 1.10, "spd": 1.06},
}

PREFIX_BIASES: Dict[str, Dict[str, float]] = {
    "雷峰": {"spd": 1.10, "atk": 1.06},
    "翠森": {"hp": 1.08, "spi": 1.08},
    "月蚀": {"matk": 1.12, "mdef": 1.08, "mp": 1.15},
    "星穹": {"matk": 1.10, "spd": 1.06, "reward": 1.10},
    "原野": {"hp": 1.04, "spd": 1.04},
    "霜原": {"def": 1.08, "mdef": 1.12, "mp": 1.10},
    "熔谷": {"atk": 1.12, "hp": 1.06, "mdef": 0.94},
    "花林": {"spi": 1.12, "mp": 1.18, "mdef": 1.06},
    "沙海": {"def": 1.10, "hp": 1.08, "spd": 0.96},
    "幽潭": {"mp": 1.20, "mdef": 1.10, "matk": 1.08},
}


def _as_float(val: Any, fallback: float = 0.0) -> float:
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        return float(val)
    if isinstance(val, dict) and "$float" in val:
        return float(val["$float"])
    return fallback


def _roundi_pos(val: float) -> int:
    return int(math.floor(val + 0.5)) if val >= 0 else -int(math.floor(-val + 0.5))


def _fnv1a(text: str) -> int:
    hash_val = 2166136261
    for b in text.encode("utf-8"):
        hash_val = ((hash_val ^ b) * 16777619) & 0x7FFFFFFF
    return hash_val


def _stat_factor(base_hash: int, lane: int) -> float:
    mixed = ((base_hash ^ (lane * 2654435761)) * 2246822519) & 0x7FFFFFFF
    norm = float(mixed % 1000) / 999.0
    return 0.86 + (1.22 - 0.86) * norm


def _small_offset(base_hash: int, lane: int, max_abs: int) -> int:
    mixed = ((base_hash + lane * 1597334677) * 3266489917) & 0x7FFFFFFF
    span = max_abs * 2 + 1
    return int(mixed % span) - max_abs


def load_habitat_curve(store: DataStore) -> Dict[str, Any]:
    try:
        data, _ = store.read_effective("static/scene/world/habitat_encounter.json")
        if isinstance(data, dict) and isinstance(data.get("growth"), dict):
            return data["growth"]
    except Exception:
        pass
    return {}


def compute_habitat_stat_profile(record: Dict[str, Any], curve: Dict[str, Any]) -> Dict[str, Any]:
    """Exact Python port of HabitatStatProfile.compute(record, curve)."""
    level = max(1, int(record.get("level", 1)))
    rank_raw = int(record.get("tier", 0))
    raw_mults = curve.get("hp_rank", [1.0, 1.1, 1.35, 2.3, 3.5])
    rank_mults = [_as_float(x, 1.0) for x in raw_mults] if isinstance(raw_mults, list) and raw_mults else [1.0, 1.1, 1.35, 2.3, 3.5]
    rank = max(0, min(rank_raw, len(rank_mults) - 1))
    boss = rank_raw >= 3 or str(record.get("role", "")) == "首领"

    hp_base = _as_float(curve.get("hp_base", 18.0), 18.0)
    hp_linear = _as_float(curve.get("hp_linear", 12.0), 12.0)
    hp_quad = _as_float(curve.get("hp_quadratic", 0.44), 0.44)
    base_hp = (hp_base + float(level) * hp_linear + hp_quad * float(level * level)) * rank_mults[rank]

    model_id = str(record.get("model", "forest_wolf"))
    armored = model_id == "iron_crab"
    swift = model_id == "killer_bee"

    base_mp = float(level * int(curve.get("mp", 3)))
    base_atk = float(int(curve.get("attack", 8)) + level * int(curve.get("attack_step", 2)) + rank)
    armor_div = max(1, int(curve.get("armor_divisor", 2)))
    base_def = float(int(curve.get("defense", 3)) + level + ((level // armor_div) if armored else 0))
    base_matk = float(int(curve.get("attack", 8)) + level * int(curve.get("attack_step", 2)))
    base_mdef = float(int(curve.get("defense", 3)) + level)
    spd_div = max(1, int(curve.get("speed_divisor", 3)))
    base_spd = float(int(curve.get("speed", 8)) + (level // spd_div) + (int(curve.get("swift", 4)) if swift else 0))
    base_spi = float(int(curve.get("spirit", 8)) + level)

    m_bias = MODEL_BIASES.get(model_id, {})
    name_str = str(record.get("name", ""))
    prefix = name_str[:2] if len(name_str) >= 2 else ""
    p_bias = PREFIX_BIASES.get(prefix, {})

    seed_key = f"{record.get('id', name_str)}|{name_str}|{level}"
    h = _fnv1a(seed_key)

    f_hp = _stat_factor(h, 0) * float(m_bias.get("hp", 1.0)) * float(p_bias.get("hp", 1.0))
    f_mp = _stat_factor(h, 1) * float(m_bias.get("mp", 1.0)) * float(p_bias.get("mp", 1.0))
    f_atk = _stat_factor(h, 2) * float(m_bias.get("atk", 1.0)) * float(p_bias.get("atk", 1.0))
    f_def = _stat_factor(h, 3) * float(m_bias.get("def", 1.0)) * float(p_bias.get("def", 1.0))
    f_matk = _stat_factor(h, 4) * float(m_bias.get("matk", 1.0)) * float(p_bias.get("matk", 1.0))
    f_mdef = _stat_factor(h, 5) * float(m_bias.get("mdef", 1.0)) * float(p_bias.get("mdef", 1.0))
    f_spd = _stat_factor(h, 6) * float(m_bias.get("spd", 1.0)) * float(p_bias.get("spd", 1.0))
    f_spi = _stat_factor(h, 7) * float(m_bias.get("spi", 1.0)) * float(p_bias.get("spi", 1.0))

    hp = max(10, _roundi_pos(base_hp * f_hp) + _small_offset(h, 0, 4))
    mp = max(1, _roundi_pos(base_mp * f_mp) + _small_offset(h, 1, 2))
    atk = max(4, _roundi_pos(base_atk * f_atk) + _small_offset(h, 2, 2))
    defense = max(1, _roundi_pos(base_def * f_def) + _small_offset(h, 3, 2))
    matk = max(4, _roundi_pos(base_matk * f_matk) + _small_offset(h, 4, 2))
    mdef = max(1, _roundi_pos(base_mdef * f_mdef) + _small_offset(h, 5, 2))
    spd = max(3, _roundi_pos(base_spd * f_spd) + _small_offset(h, 6, 2))
    spi = max(2, _roundi_pos(base_spi * f_spi) + _small_offset(h, 7, 2))

    avg_power = (
        (float(hp) / max(1.0, base_hp)) * 0.25
        + (float(atk) / max(1.0, base_atk)) * 0.20
        + (float(matk) / max(1.0, base_matk)) * 0.15
        + (float(defense) / max(1.0, base_def)) * 0.15
        + (float(mdef) / max(1.0, base_mdef)) * 0.10
        + (float(spd) / max(1.0, base_spd)) * 0.15
    )
    reward_bias = float(p_bias.get("reward", 1.0))
    base_exp = float(int(curve.get("exp", 8)) + level * (int(curve.get("exp_step", 4)) + rank))
    base_gold = float(int(curve.get("gold", 6)) + level * int(curve.get("gold_step", 2)))
    exp_val = max(1, _roundi_pos(base_exp * avg_power * reward_bias) + _small_offset(h, 8, 2))
    gold_val = max(1, _roundi_pos(base_gold * avg_power * reward_bias) + _small_offset(h, 9, 2))
    ap_val = int(curve.get("boss_ap", 2)) if boss else int(curve.get("ap", 1))

    return {
        "status": {
            "level": level,
            "hp": hp,
            "max_hp": hp,
            "mp": mp,
            "max_mp": mp,
            "attack": atk,
            "defense": defense,
            "magic_attack": matk,
            "magic_defense": mdef,
            "speed": spd,
            "spirit": spi,
        },
        "reward": {
            "exp": exp_val,
            "gold": gold_val,
            "ap": ap_val,
        },
    }


class ScatterCurveCanvas(QWidget):
    """Pure QPainter scatter plot + trend median curve with hover & click."""

    point_clicked = pyqtSignal(str, str)

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setMinimumHeight(310)
        self.setMouseTracking(True)
        self._points: List[Dict[str, Any]] = []
        self._screen_pts: List[Tuple[QPointF, Dict[str, Any]]] = []
        self._x_label = "X"
        self._y_label = "Y"

    def set_points(self, points: List[Dict[str, Any]], x_label: str, y_label: str) -> None:
        self._points = points
        self._x_label = x_label
        self._y_label = y_label
        self.update()

    def paintEvent(self, _event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        w, h = self.width(), self.height()
        painter.fillRect(0, 0, w, h, QColor("#0b1220"))

        ml, mr, mt, mb = 68, 24, 24, 40
        pw = max(40, w - ml - mr)
        ph = max(40, h - mt - mb)

        # Grid
        painter.setPen(QPen(QColor("#1e293b"), 1))
        for i in range(6):
            yy = mt + ph * i / 5.0
            xx = ml + pw * i / 5.0
            painter.drawLine(QPointF(ml, yy), QPointF(ml + pw, yy))
            painter.drawLine(QPointF(xx, mt), QPointF(xx, mt + ph))

        painter.setPen(QPen(QColor("#475569"), 1.5))
        painter.drawRect(ml, mt, pw, ph)

        self._screen_pts = []
        if not self._points:
            painter.setPen(QColor("#94a3b8"))
            painter.drawText(self.rect(), Qt.AlignCenter, "暂无数据点")
            return

        xs = [p["x"] for p in self._points]
        ys = [p["y"] for p in self._points]
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = 0.0, max(1.0, max(ys) * 1.08)
        if max_x <= min_x:
            max_x = min_x + 1.0

        # Axis labels
        painter.setFont(QFont("Menlo", 10))
        painter.setPen(QColor("#94a3b8"))
        for i in range(6):
            val_y = max_y - (max_y - min_y) * i / 5.0
            yy = mt + ph * i / 5.0
            painter.drawText(4, int(yy + 4), f"{int(round(val_y))}")
            val_x = min_x + (max_x - min_x) * i / 5.0
            xx = ml + pw * i / 5.0
            painter.drawText(int(xx - 14), h - 14, f"{int(round(val_x))}")
        painter.setPen(QColor("#cbd5e1"))
        painter.drawText(ml + pw // 2 - 40, h - 2, self._x_label)
        painter.drawText(10, 16, self._y_label)

        # Bin median trend line (20 buckets)
        buckets: Dict[int, List[float]] = {}
        for p in self._points:
            b = min(19, max(0, int((p["x"] - min_x) / (max_x - min_x) * 20)))
            buckets.setdefault(b, []).append(p["y"])
        trend_path = QPainterPath()
        started = False
        for b in sorted(buckets.keys()):
            bx = min_x + (b + 0.5) / 20.0 * (max_x - min_x)
            by = statistics.median(buckets[b])
            sx = ml + (bx - min_x) / (max_x - min_x) * pw
            sy = mt + ph - (by - min_y) / (max_y - min_y) * ph
            if not started:
                trend_path.moveTo(sx, sy)
                started = True
            else:
                trend_path.lineTo(sx, sy)
        if started:
            painter.setPen(QPen(QColor("#38bdf8"), 2.0))
            painter.drawPath(trend_path)

        # Points
        for p in self._points:
            sx = ml + (p["x"] - min_x) / (max_x - min_x) * pw
            sy = mt + ph - (p["y"] - min_y) / (max_y - min_y) * ph
            pt = QPointF(sx, sy)
            self._screen_pts.append((pt, p))
            if p.get("outlier"):
                painter.setBrush(QColor("#f97316"))
                painter.setPen(QPen(QColor("#fef08a"), 1.2))
                painter.drawEllipse(pt, 4.5, 4.5)
            else:
                painter.setBrush(QColor("#60a5fa"))
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(pt, 2.8, 2.8)

    def _nearest_point(self, pos: QPointF) -> Optional[Dict[str, Any]]:
        best = None
        best_d2 = 100.0
        for sp, p in self._screen_pts:
            d2 = (sp.x() - pos.x()) ** 2 + (sp.y() - pos.y()) ** 2
            if d2 < best_d2:
                best_d2 = d2
                best = p
        return best

    def mouseMoveEvent(self, event) -> None:
        hit = self._nearest_point(QPointF(event.pos()))
        if hit is not None:
            tag = " [⚠️ 离群值]" if hit.get("outlier") else ""
            QToolTip.showText(
                event.globalPos(),
                f"{hit['label']} ({hit['record_id']}){tag}\n{self._x_label}: {int(hit['x'])}  |  {self._y_label}: {int(hit['y'])}\n文件: {hit['rel_path']}",
                self,
            )
        else:
            QToolTip.hideText()

    def mousePressEvent(self, event) -> None:
        if event.button() == Qt.LeftButton:
            hit = self._nearest_point(QPointF(event.pos()))
            if hit is not None and hit.get("rel_path"):
                self.point_clicked.emit(hit["rel_path"], hit["record_id"])


class BalanceSandboxWidget(QWidget):
    """Balance curve chart + Lv.1-200 combat pacing simulator."""

    jump_requested = pyqtSignal(str, str)

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._sim_monsters: List[Dict[str, Any]] = []
        self._sim_weapons: List[Dict[str, Any]] = []
        self._sim_armors: List[Dict[str, Any]] = []
        self._sim_players: List[Dict[str, Any]] = []
        self._last_points: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        self.tabs = QTabWidget()
        root.addWidget(self.tabs)

        # Tab 1: Curve chart
        curve_tab = QWidget()
        cl = QVBoxLayout(curve_tab)
        bar = QHBoxLayout()
        self.dataset_combo = QComboBox()
        self.dataset_combo.addItem("万象栖息地怪物 (Lv.1–200 分化全量)", "habitat")
        self.dataset_combo.addItem("常规与主线怪物 (monsters/*.json)", "monsters")
        self.dataset_combo.addItem("装备性价比 (买价 vs 主属性)", "equipment")
        self.metric_combo = QComboBox()
        for label, key in (
            ("HP", "hp"),
            ("物攻 Attack", "attack"),
            ("物防 Defense", "defense"),
            ("魔攻 M.Atk", "magic_attack"),
            ("速度 Speed", "speed"),
            ("经验 EXP", "exp"),
            ("金币 Gold", "gold"),
            ("买价 Price", "price"),
        ):
            self.metric_combo.addItem(label, key)
        self.btn_refresh_chart = QPushButton("📈 重新绘制")
        self.btn_export_csv = QPushButton("📤 导出曲线 CSV")
        self.chart_stat_lbl = QLabel("点击「重新绘制」加载图表")
        bar.addWidget(QLabel("数据集:"))
        bar.addWidget(self.dataset_combo)
        bar.addWidget(QLabel("纵轴指标:"))
        bar.addWidget(self.metric_combo)
        bar.addWidget(self.btn_refresh_chart)
        bar.addWidget(self.btn_export_csv)
        bar.addWidget(self.chart_stat_lbl, 1)
        cl.addLayout(bar)

        split = QSplitter(Qt.Vertical)
        self.canvas = ScatterCurveCanvas()
        split.addWidget(self.canvas)

        self.outlier_table = QTableWidget(0, 6)
        self.outlier_table.setHorizontalHeaderLabels(["状态", "名称", "ID", "横轴", "纵轴", "所属文件（双击跳转）"])
        oh = self.outlier_table.horizontalHeader()
        for c, w in ((0, 78), (1, 160), (2, 110), (3, 75), (4, 90)):
            oh.setSectionResizeMode(c, QHeaderView.Interactive)
            self.outlier_table.setColumnWidth(c, w)
        oh.setSectionResizeMode(5, QHeaderView.Stretch)
        self.outlier_table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.outlier_table.setSelectionBehavior(QTableWidget.SelectRows)
        split.addWidget(self.outlier_table)
        split.setSizes([380, 210])
        cl.addWidget(split, 1)
        self.tabs.addTab(curve_tab, "📈 Lv.1–200 数值分布曲线")

        # Tab 2: Combat pacing sandbox
        sim_tab = QWidget()
        sl = QHBoxLayout(sim_tab)

        left_box = QGroupBox("🧙 我方攻击方配置")
        lf = QFormLayout(left_box)
        self.player_combo = QComboBox()
        self.player_lvl = QSpinBox()
        self.player_lvl.setRange(1, 200)
        self.player_lvl.setValue(20)
        self.player_atk = QSpinBox()
        self.player_atk.setRange(1, 99999)
        self.player_atk.setValue(85)
        self.player_matk = QSpinBox()
        self.player_matk.setRange(1, 99999)
        self.player_matk.setValue(75)
        self.player_hp = QSpinBox()
        self.player_hp.setRange(10, 999999)
        self.player_hp.setValue(950)
        self.player_def = QSpinBox()
        self.player_def.setRange(0, 99999)
        self.player_def.setValue(45)
        self.weapon_combo = QComboBox()
        self.armor_combo = QComboBox()
        self.skill_mode = QComboBox()
        self.skill_mode.addItem("物理普攻 (1.0x)", ("phys", 1.0))
        self.skill_mode.addItem("物理重击技能 (1.65x)", ("phys", 1.65))
        self.skill_mode.addItem("中阶魔法 (Power 45 · 弱点1.5x)", ("magic", 1.5))
        self.skill_mode.addItem("高阶魔法 (Power 85 · 1.0x)", ("magic", 1.0))
        lf.addRow("角色预设:", self.player_combo)
        lf.addRow("当前等级:", self.player_lvl)
        lf.addRow("基础 HP:", self.player_hp)
        lf.addRow("基础物攻:", self.player_atk)
        lf.addRow("基础魔攻:", self.player_matk)
        lf.addRow("基础物防:", self.player_def)
        lf.addRow("佩戴武器:", self.weapon_combo)
        self.sp_custom_mult = QDoubleSpinBox()
        self.sp_custom_mult.setRange(0.20, 10.00)
        self.sp_custom_mult.setSingleStep(0.10)
        self.sp_custom_mult.setValue(1.00)
        self.sp_spell_power = QSpinBox()
        self.sp_spell_power.setRange(0, 999)
        self.sp_spell_power.setValue(45)
        lf.addRow("佩戴防具:", self.armor_combo)
        lf.addRow("攻击方式:", self.skill_mode)
        lf.addRow("额外伤害倍率:", self.sp_custom_mult)
        lf.addRow("法术基础威力:", self.sp_spell_power)

        mid_box = QGroupBox("👾 目标怪物选择")
        ml = QVBoxLayout(mid_box)
        self.mon_filter = QLineEdit()
        self.mon_filter.setPlaceholderText("搜索怪物名称或 ID...")
        self.mon_combo = QComboBox()
        self.mon_info = QPlainTextEdit()
        self.mon_info.setReadOnly(True)
        self.mon_info.setFont(QFont("Menlo", 11))
        self.btn_load_sim = QPushButton("🔄 重新同步最新游戏数据")
        ml.addWidget(self.mon_filter)
        ml.addWidget(self.mon_combo)
        ml.addWidget(self.mon_info, 1)
        ml.addWidget(self.btn_load_sim)

        right_box = QGroupBox("⚔️ 回合节奏与收益估算")
        rl = QVBoxLayout(right_box)
        self.sim_result = QPlainTextEdit()
        self.sim_result.setReadOnly(True)
        self.sim_result.setFont(QFont("Menlo", 12))
        rl.addWidget(self.sim_result, 1)

        sl.addWidget(left_box, 1)
        sl.addWidget(mid_box, 1)
        sl.addWidget(right_box, 1)
        self.tabs.addTab(sim_tab, "⚔️ 战斗节奏试算沙盒")

        self.btn_refresh_chart.clicked.connect(self.refresh_chart)
        self.btn_export_csv.clicked.connect(self._export_curve_csv)
        self.dataset_combo.currentIndexChanged.connect(self.refresh_chart)
        self.metric_combo.currentIndexChanged.connect(self.refresh_chart)
        self.canvas.point_clicked.connect(self.jump_requested.emit)
        self.outlier_table.cellDoubleClicked.connect(self._on_outlier_dbl_click)

        self.btn_load_sim.clicked.connect(self.reload_sandbox_data)
        self.player_combo.currentIndexChanged.connect(self._apply_player_preset)
        self.mon_filter.textChanged.connect(self._filter_sim_monsters)
        for widget in (self.player_lvl, self.player_hp, self.player_atk, self.player_matk, self.player_def, self.sp_custom_mult, self.sp_spell_power):
            widget.valueChanged.connect(self._recalc_combat)
        for combo in (self.weapon_combo, self.armor_combo, self.skill_mode, self.mon_combo):
            combo.currentIndexChanged.connect(self._recalc_combat)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._sim_monsters = []

    def ensure_loaded(self) -> None:
        if not self._sim_monsters:
            self.reload_sandbox_data()
            self.refresh_chart()

    def refresh_chart(self) -> None:
        ds = self.dataset_combo.currentData()
        metric = self.metric_combo.currentData()
        points: List[Dict[str, Any]] = []
        x_label = "等级 Lv"
        y_label = self.metric_combo.currentText()

        if ds == "habitat":
            curve = load_habitat_curve(self._store)
            for rel in sorted(self._store._all_json_rel_paths()):
                if not rel.startswith("maps/habitats/habitat_"):
                    continue
                try:
                    data, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                for page in data.get("pages", []) if isinstance(data, dict) else []:
                    for rec in page.get("enemies", []) if isinstance(page, dict) else []:
                        if not isinstance(rec, dict):
                            continue
                        prof = compute_habitat_stat_profile(rec, curve)
                        lvl = int(prof["status"]["level"])
                        y = prof["status"].get(metric)
                        if y is None:
                            y = prof["reward"].get(metric, 0)
                        points.append({
                            "x": float(lvl),
                            "y": float(y),
                            "label": str(rec.get("name", "")),
                            "record_id": str(rec.get("id", "")),
                            "rel_path": rel,
                            "outlier": False,
                        })
        elif ds == "monsters":
            for rel in sorted(self._store._all_json_rel_paths()):
                if not rel.startswith("monsters/"):
                    continue
                try:
                    data, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                for target in DataStore.find_table_targets(data):
                    rows, _ = DataStore.extract_rows(data, target)
                    for r in rows:
                        st = r.get("status") if isinstance(r.get("status"), dict) else r
                        rw = r.get("reward") if isinstance(r.get("reward"), dict) else r
                        lvl = int(st.get("level") or r.get("level") or (r.get("base", {}) if isinstance(r.get("base"), dict) else {}).get("level") or 1)
                        y = st.get(metric)
                        if y is None:
                            y = rw.get(metric, 0)
                        points.append({
                            "x": float(lvl),
                            "y": float(y or 0),
                            "label": str(r.get("name", "")),
                            "record_id": str(r.get("id", "")),
                            "rel_path": rel,
                            "outlier": False,
                        })
        else:
            x_label = "买价 Price"
            try:
                data, _ = self._store.read_effective("equipment/equipment.json")
            except Exception:
                data = []
            if isinstance(data, list):
                for r in data:
                    if not isinstance(r, dict):
                        continue
                    price = float(r.get("price") or 0)
                    st = r.get("status") if isinstance(r.get("status"), dict) else {}
                    y = st.get(metric)
                    if y is None:
                        y = r.get(metric) or st.get("attack") or st.get("defense") or 0
                    points.append({
                        "x": price,
                        "y": float(y or 0),
                        "label": str(r.get("name", "")),
                        "record_id": str(r.get("id", "")),
                        "rel_path": "equipment/equipment.json",
                        "outlier": False,
                    })

        # Flag statistical outliers relative to local level/price bucket median
        outliers: List[Dict[str, Any]] = []
        if points:
            xs = [p["x"] for p in points]
            lo, hi = min(xs), max(xs)
            span = max(1.0, hi - lo)
            buckets: Dict[int, List[float]] = {}
            for p in points:
                b = min(19, max(0, int((p["x"] - lo) / span * 20)))
                buckets.setdefault(b, []).append(p["y"])
            medians = {b: statistics.median(vals) for b, vals in buckets.items()}
            for p in points:
                b = min(19, max(0, int((p["x"] - lo) / span * 20)))
                med = medians.get(b, 0.0)
                if med > 0 and (p["y"] > med * 2.2 or (p["y"] > 0 and p["y"] < med * 0.35)):
                    p["outlier"] = True
                    outliers.append(p)

        self._last_points = points
        self.canvas.set_points(points, x_label, y_label)
        self.chart_stat_lbl.setText(f"共绘制 {len(points)} 个点 · 发现 {len(outliers)} 个显著离群值（橙点）")

        self.outlier_table.setRowCount(min(150, len(outliers)))
        for idx, p in enumerate(outliers[:150]):
            vals = ("⚠️ 离群", p["label"], p["record_id"], str(int(p["x"])), str(int(p["y"])), p["rel_path"])
            for c, v in enumerate(vals):
                it = QTableWidgetItem(v)
                if c == 0:
                    it.setData(Qt.UserRole, (p["rel_path"], p["record_id"]))
                self.outlier_table.setItem(idx, c, it)

    def _on_outlier_dbl_click(self, row: int, _col: int) -> None:
        it = self.outlier_table.item(row, 0)
        if it is None:
            return
        d = it.data(Qt.UserRole)
        if isinstance(d, tuple) and len(d) == 2:
            self.jump_requested.emit(d[0], d[1])

    def _export_curve_csv(self) -> None:
        if not self._last_points:
            self.refresh_chart()
        if not self._last_points:
            return
        path, _ = QFileDialog.getSaveFileName(self, "导出数值曲线 CSV", "balance_curve.csv", "CSV (*.csv)")
        if not path:
            return
        self.export_points_to_csv(Path(path))
        QMessageBox.information(self, "导出成功", f"已导出 {len(self._last_points)} 个数据点到 {path}")

    def export_points_to_csv(self, dest_path: Path) -> int:
        with open(dest_path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["label", "record_id", "x", "y", "outlier", "rel_path"])
            for p in self._last_points:
                w.writerow([p["label"], p["record_id"], p["x"], p["y"], p["outlier"], p["rel_path"]])
        return len(self._last_points)

    def reload_sandbox_data(self) -> None:
        self._sim_players = []
        try:
            pdata, _ = self._store.read_effective(PARTY_DB_VIRTUAL_REL)
            if isinstance(pdata, list):
                self._sim_players = [r for r in pdata if isinstance(r, dict)]
        except Exception:
            pass
        self.player_combo.blockSignals(True)
        self.player_combo.clear()
        self.player_combo.addItem("自定义角色参数", -1)
        for idx, p in enumerate(self._sim_players):
            self.player_combo.addItem(f"{p.get('name', '角色')} ({p.get('id', '')})", idx)
        self.player_combo.blockSignals(False)

        self._sim_weapons = []
        self._sim_armors = []
        try:
            eq_data, _ = self._store.read_effective("equipment/equipment.json")
            if isinstance(eq_data, list):
                for eq in eq_data:
                    if not isinstance(eq, dict):
                        continue
                    if eq.get("equip_type") == "weapon":
                        self._sim_weapons.append(eq)
                    else:
                        self._sim_armors.append(eq)
        except Exception:
            pass
        self.weapon_combo.blockSignals(True)
        self.weapon_combo.clear()
        self.weapon_combo.addItem("（无武器 +0）", None)
        for eq in self._sim_weapons[:300]:
            st = eq.get("status") if isinstance(eq.get("status"), dict) else {}
            atk = int(st.get("attack") or eq.get("atk") or 0)
            self.weapon_combo.addItem(f"{eq.get('name', '')} (攻+{atk})", eq)
        self.weapon_combo.blockSignals(False)

        self.armor_combo.blockSignals(True)
        self.armor_combo.clear()
        self.armor_combo.addItem("（无防具 +0）", None)
        for eq in self._sim_armors[:300]:
            st = eq.get("status") if isinstance(eq.get("status"), dict) else {}
            df = int(st.get("defense") or eq.get("defense") or 0)
            self.armor_combo.addItem(f"{eq.get('name', '')} (防+{df})", eq)
        self.armor_combo.blockSignals(False)

        self._sim_monsters = []
        for rel in sorted(self._store._all_json_rel_paths()):
            if rel.startswith("monsters/"):
                try:
                    data, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                for target in DataStore.find_table_targets(data):
                    rows, _ = DataStore.extract_rows(data, target)
                    for r in rows:
                        st = r.get("status") if isinstance(r.get("status"), dict) else {}
                        rw = r.get("reward") if isinstance(r.get("reward"), dict) else {}
                        self._sim_monsters.append({
                            "id": str(r.get("id", "")),
                            "name": str(r.get("name", "")),
                            "rel": rel,
                            "status": st,
                            "reward": rw,
                        })
        curve = load_habitat_curve(self._store)
        for rel in sorted(self._store._all_json_rel_paths()):
            if not rel.startswith("maps/habitats/habitat_"):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            for page in data.get("pages", []) if isinstance(data, dict) else []:
                for r in page.get("enemies", []) if isinstance(page, dict) else []:
                    if not isinstance(r, dict):
                        continue
                    prof = compute_habitat_stat_profile(r, curve)
                    self._sim_monsters.append({
                        "id": str(r.get("id", "")),
                        "name": str(r.get("name", "")),
                        "rel": rel,
                        "status": prof["status"],
                        "reward": prof["reward"],
                    })
        self._filter_sim_monsters()

    def _apply_player_preset(self) -> None:
        idx = self.player_combo.currentData()
        if not isinstance(idx, int) or idx < 0 or idx >= len(self._sim_players):
            return
        st = self._sim_players[idx].get("status", {})
        if isinstance(st, dict):
            self.player_lvl.setValue(max(1, int(st.get("level") or 1)))
            self.player_hp.setValue(max(10, int(st.get("max_hp") or st.get("hp") or 100)))
            self.player_atk.setValue(max(1, int(st.get("attack") or 20)))
            self.player_matk.setValue(max(1, int(st.get("magic_attack") or 20)))
            self.player_def.setValue(max(0, int(st.get("defense") or 10)))

    def _filter_sim_monsters(self) -> None:
        q = self.mon_filter.text().strip().lower()
        self.mon_combo.blockSignals(True)
        self.mon_combo.clear()
        count = 0
        for m in self._sim_monsters:
            if q and q not in m["name"].lower() and q not in m["id"].lower():
                continue
            lvl = int(m["status"].get("level") or 1)
            self.mon_combo.addItem(f"Lv.{lvl} {m['name']} ({m['id']})", m)
            count += 1
            if count >= 250:
                break
        self.mon_combo.blockSignals(False)
        self._recalc_combat()

    def _recalc_combat(self) -> None:
        m = self.mon_combo.currentData()
        if not isinstance(m, dict):
            self.mon_info.setPlainText("未找到匹配的怪物")
            self.sim_result.setPlainText("")
            return
        st = m["status"]
        rw = m["reward"]
        m_lvl = int(st.get("level") or 1)
        m_hp = max(1, int(st.get("max_hp") or st.get("hp") or 1))
        m_atk = int(st.get("attack") or 1)
        m_def = int(st.get("defense") or 0)
        m_matk = int(st.get("magic_attack") or 0)
        m_mdef = int(st.get("magic_defense") or 0)
        m_spd = int(st.get("speed") or 1)
        m_exp = int(rw.get("exp") or 0)
        m_gold = int(rw.get("gold") or 0)

        self.mon_info.setPlainText(
            f"名称：{m['name']} ({m['id']})\n"
            f"来源：{m['rel']}\n"
            f"等级：Lv.{m_lvl}   HP：{m_hp}\n"
            f"物攻：{m_atk}   物防：{m_def}\n"
            f"魔攻：{m_matk}   魔防：{m_mdef}\n"
            f"速度：{m_spd}   EXP：{m_exp}   金币：{m_gold}"
        )

        wep = self.weapon_combo.currentData()
        arm = self.armor_combo.currentData()
        w_st = wep.get("status", {}) if isinstance(wep, dict) and isinstance(wep.get("status"), dict) else {}
        a_st = arm.get("status", {}) if isinstance(arm, dict) and isinstance(arm.get("status"), dict) else {}
        w_atk = int(w_st.get("attack") or wep.get("atk") or wep.get("attack") or 0) if isinstance(wep, dict) else 0
        w_matk = int(w_st.get("magic_attack") or wep.get("magic_power") or wep.get("magic_attack") or 0) if isinstance(wep, dict) else 0
        a_def = int(a_st.get("defense") or arm.get("defense") or 0) if isinstance(arm, dict) else 0

        p_hp = self.player_hp.value()
        p_atk = self.player_atk.value() + w_atk
        p_matk = self.player_matk.value() + w_matk
        p_def = self.player_def.value() + a_def
        kind, mult = self.skill_mode.currentData()
        eff_mult = float(mult) * self.sp_custom_mult.value()
        spell_power = self.sp_spell_power.value() if kind == "magic" else 0

        sim = calc_combat_preview(
            player_lvl=self.player_lvl.value(),
            player_hp=p_hp,
            player_atk=p_atk,
            player_matk=p_matk,
            player_def=p_def,
            mon_hp=m_hp,
            mon_atk=m_atk,
            mon_matk=m_matk,
            mon_def=m_def,
            mon_mdef=m_mdef,
            mon_exp=m_exp,
            mon_gold=m_gold,
            skill_kind=kind,
            mult=eff_mult,
            spell_power=spell_power,
        )
        p_dmg = sim["player_dmg"]
        ttk = sim["ttk"]
        m_dmg = sim["monster_dmg"]
        survive_turns = sim["survive_turns"]
        hp_loss_pct = sim["hp_loss_pct"]
        next_lv_exp = sim["next_lv_exp"]
        kills_to_lv = f"{math.ceil(next_lv_exp / m_exp)} 只" if m_exp > 0 else "无 EXP"
        verdict = "🟢 碾压秒杀" if ttk <= 2 else ("🟡 节奏适中" if ttk <= 6 else "🔴 刮痧/高危")

        self.sim_result.setPlainText(
            f"我方总物攻：{p_atk}   总魔攻：{p_matk}   总防御：{p_def}\n"
            f"----------------------------------------\n"
            f"单次预计伤害：{p_dmg} 点（对齐 BattleCombatSystem 公式）\n"
            f"预计击杀回合 (TTK)：{ttk} 回合  [{verdict}]\n"
            f"怪物普攻伤害估算：{m_dmg} 点\n"
            f"我方可抗回合数：{survive_turns} 回合\n"
            f"单场预计掉血：{hp_loss_pct:.1f}%\n"
            f"----------------------------------------\n"
            f"升下级所需经验：{next_lv_exp} EXP（20 × Lv^1.5）\n"
            f"按本怪刷级约需击杀：{kills_to_lv}\n"
            f"单场金币产出：{m_gold} G"
        )


def calc_combat_preview(
    *,
    player_lvl: int,
    player_hp: int,
    player_atk: int,
    player_matk: int,
    player_def: int,
    mon_hp: int,
    mon_atk: int,
    mon_matk: int,
    mon_def: int,
    mon_mdef: int,
    mon_exp: int,
    mon_gold: int,
    skill_kind: str = "phys",
    mult: float = 1.0,
    spell_power: int = 45,
) -> Dict[str, Any]:
    """Exact port of BattleCombatSystem._calculate_damage / _apply_magic_damage and GameState.get_next_exp_for_level."""
    if skill_kind == "phys":
        raw = max(1, player_atk - mon_def)
        p_dmg = raw if math.isclose(mult, 1.0, abs_tol=1e-6) else max(1, _roundi_pos(float(raw) * mult))
    else:
        base_magic = max(1, spell_power + player_matk - mon_mdef)
        p_dmg = max(1, int(math.floor(float(base_magic) * mult)))

    safe_m_hp = max(1, mon_hp)
    ttk = math.ceil(safe_m_hp / p_dmg)
    m_dmg = max(1, max(mon_atk, mon_matk) - player_def)
    safe_p_hp = max(1, player_hp)
    survive_turns = math.ceil(safe_p_hp / m_dmg)
    hp_loss_pct = min(100.0, (max(0, ttk - 1) * m_dmg) / safe_p_hp * 100.0)
    lv = max(1, int(player_lvl))
    next_lv_exp = max(1, _roundi_pos(20.0 * (float(lv) ** 1.5)))
    return {
        "player_dmg": p_dmg,
        "ttk": ttk,
        "monster_dmg": m_dmg,
        "survive_turns": survive_turns,
        "hp_loss_pct": hp_loss_pct,
        "next_lv_exp": next_lv_exp,
        "mon_gold": mon_gold,
    }
