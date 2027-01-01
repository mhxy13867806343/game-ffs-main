#!/usr/bin/env python3
"""Global difficulty curve preset studio writing safely to dev overlay."""

from __future__ import annotations

import copy
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import pyqtSignal
from PyQt5.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, preserve_num_type


PRESETS: Dict[str, Dict[str, Any]] = {
    "story_easy": {
        "label": "🌱 剧情轻松版（低压力通关）",
        "hp": 0.75,
        "atk": 0.80,
        "def": 0.85,
        "exp": 1.35,
        "gold": 1.25,
        "price": 0.85,
    },
    "arcade_grind": {
        "label": "🔥 爽快刷怪版（双倍成长）",
        "hp": 0.85,
        "atk": 0.95,
        "def": 0.90,
        "exp": 2.00,
        "gold": 1.80,
        "price": 0.80,
    },
    "hardcore": {
        "label": "💀 硬核挑战版（高血高攻）",
        "hp": 1.55,
        "atk": 1.35,
        "def": 1.25,
        "exp": 1.20,
        "gold": 1.15,
        "price": 1.10,
    },
    "nightmare": {
        "label": "🌋 噩梦炼狱版（极限考验）",
        "hp": 2.20,
        "atk": 1.65,
        "def": 1.45,
        "exp": 1.50,
        "gold": 1.40,
        "price": 1.20,
    },
}


class DifficultyPresetWidget(QWidget):
    """Global multiplier preset studio for monsters, habitat growth, and shop prices."""

    overlay_updated = pyqtSignal()

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(8)

        bar = QHBoxLayout()
        bar.addWidget(QLabel("预设方案:"))
        self.preset_combo = QComboBox()
        for pid, cfg in PRESETS.items():
            self.preset_combo.addItem(cfg["label"], pid)
        self.btn_apply = QPushButton("🚀 写入开发覆盖并热更新")
        bar.addWidget(self.preset_combo, 1)
        bar.addWidget(self.btn_apply)
        root.addLayout(bar)

        cfg_box = QGroupBox("🎛 倍率微调（基于生产原版 json/ 计算）")
        form = QFormLayout(cfg_box)
        self.sp_hp = self._mk_spin(0.75)
        self.sp_atk = self._mk_spin(0.80)
        self.sp_def = self._mk_spin(0.85)
        self.sp_exp = self._mk_spin(1.35)
        self.sp_gold = self._mk_spin(1.25)
        self.sp_price = self._mk_spin(0.85)
        self.chk_habitat = QCheckBox("同步调整万象栖息地成长曲线 (habitat_encounter.json)")
        self.chk_habitat.setChecked(True)
        self.chk_monsters = QCheckBox("同步调整常规与主线怪物表 (monsters/*.json)")
        self.chk_monsters.setChecked(True)
        self.chk_equip_price = QCheckBox("同步调整装备价格 (equipment/equipment.json)")
        self.chk_equip_price.setChecked(False)

        form.addRow("怪物 HP 倍率:", self.sp_hp)
        form.addRow("怪物 物攻/魔攻 倍率:", self.sp_atk)
        form.addRow("怪物 物防/魔防 倍率:", self.sp_def)
        form.addRow("经验 EXP 倍率:", self.sp_exp)
        form.addRow("金币 Gold 倍率:", self.sp_gold)
        form.addRow("装备买价 倍率:", self.sp_price)
        form.addRow(self.chk_habitat)
        form.addRow(self.chk_monsters)
        form.addRow(self.chk_equip_price)
        root.addWidget(cfg_box)

        self.preview_table = QTableWidget(0, 4)
        self.preview_table.setHorizontalHeaderLabels(["参考样本", "原版基准", "重塑后预期", "变化幅度"])
        self.preview_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.preview_table.setEditTriggers(QTableWidget.NoEditTriggers)
        root.addWidget(self.preview_table, 1)

        self.preset_combo.currentIndexChanged.connect(self._load_preset)
        for sp in (self.sp_hp, self.sp_atk, self.sp_def, self.sp_exp, self.sp_gold, self.sp_price):
            sp.valueChanged.connect(self._refresh_preview)
        self.btn_apply.clicked.connect(self._apply_to_overlay)
        self._load_preset()

    def _mk_spin(self, val: float) -> QDoubleSpinBox:
        sp = QDoubleSpinBox()
        sp.setRange(0.20, 5.00)
        sp.setSingleStep(0.05)
        sp.setValue(val)
        return sp

    def set_store(self, store: DataStore) -> None:
        self._store = store

    def _load_preset(self) -> None:
        pid = str(self.preset_combo.currentData())
        cfg = PRESETS.get(pid)
        if not cfg:
            return
        self.sp_hp.setValue(cfg["hp"])
        self.sp_atk.setValue(cfg["atk"])
        self.sp_def.setValue(cfg["def"])
        self.sp_exp.setValue(cfg["exp"])
        self.sp_gold.setValue(cfg["gold"])
        self.sp_price.setValue(cfg["price"])
        self._refresh_preview()

    def _refresh_preview(self) -> None:
        samples = [
            ("Lv.10 常规怪 HP", 180, self.sp_hp.value()),
            ("Lv.50 首领 HP", 6200, self.sp_hp.value()),
            ("Lv.150 终局怪 物攻", 420, self.sp_atk.value()),
            ("Lv.200 巅峰怪 EXP", 2800, self.sp_exp.value()),
            ("Lv.50 武器买价", 4500, self.sp_price.value()),
        ]
        self.preview_table.setRowCount(len(samples))
        for r_idx, (lbl, base_v, mult) in enumerate(samples):
            new_v = max(1, int(round(base_v * mult)))
            pct = f"{(mult - 1.0) * 100:+.0f}%"
            for c_idx, val in enumerate((lbl, str(base_v), str(new_v), pct)):
                self.preview_table.setItem(r_idx, c_idx, QTableWidgetItem(val))

    def _scale_dict_field(self, d: Dict[str, Any], key: str, mult: float, min_v: int = 1) -> None:
        val = d.get(key)
        if isinstance(val, (int, float)) and not isinstance(val, bool) and val > 0:
            d[key] = preserve_num_type(val, max(min_v, int(round(val * mult))))

    def _apply_to_overlay(self) -> None:
        if QMessageBox.question(
            self,
            "应用难度重塑",
            "将基于生产原版 json/ 按当前倍率生成开发覆盖（不会覆盖生产目录，可随时全局重置），确定执行吗？",
        ) != QMessageBox.Yes:
            return

        hp_m = self.sp_hp.value()
        atk_m = self.sp_atk.value()
        def_m = self.sp_def.value()
        exp_m = self.sp_exp.value()
        gold_m = self.sp_gold.value()
        price_m = self.sp_price.value()
        touched = 0

        if self.chk_habitat.isChecked():
            rel = "static/scene/world/habitat_encounter.json"
            try:
                data = copy.deepcopy(self._store.read_production(rel))
                g = data.get("growth") if isinstance(data, dict) else None
                if isinstance(g, dict):
                    for k in ("hp_base", "hp_linear"):
                        self._scale_dict_field(g, k, hp_m)
                    for k in ("attack", "attack_step"):
                        self._scale_dict_field(g, k, atk_m)
                    self._scale_dict_field(g, "defense", def_m)
                    for k in ("exp", "exp_step"):
                        self._scale_dict_field(g, k, exp_m)
                    for k in ("gold", "gold_step"):
                        self._scale_dict_field(g, k, gold_m)
                    self._store.save_overlay(rel, data, note="难度预设重塑")
                    touched += 1
            except Exception:
                pass

        if self.chk_monsters.isChecked():
            for rel in self._store._all_json_rel_paths():
                if not rel.startswith("monsters/"):
                    continue
                try:
                    data = copy.deepcopy(self._store.read_production(rel))
                except Exception:
                    continue
                changed = False
                for target in DataStore.find_table_targets(data):
                    rows, _ = DataStore.extract_rows(data, target)
                    for r in rows:
                        st = r.get("status")
                        if isinstance(st, dict):
                            self._scale_dict_field(st, "hp", hp_m)
                            self._scale_dict_field(st, "max_hp", hp_m)
                            self._scale_dict_field(st, "attack", atk_m)
                            self._scale_dict_field(st, "magic_attack", atk_m)
                            self._scale_dict_field(st, "defense", def_m)
                            self._scale_dict_field(st, "magic_defense", def_m)
                            changed = True
                        rw = r.get("reward")
                        if isinstance(rw, dict):
                            self._scale_dict_field(rw, "exp", exp_m)
                            self._scale_dict_field(rw, "gold", gold_m)
                            changed = True
                if changed:
                    self._store.save_overlay(rel, data, note="难度预设重塑")
                    touched += 1

        if self.chk_equip_price.isChecked():
            rel = "equipment/equipment.json"
            try:
                data = copy.deepcopy(self._store.read_production(rel))
                if isinstance(data, list):
                    for r in data:
                        if isinstance(r, dict):
                            self._scale_dict_field(r, "price", price_m, min_v=0)
                            self._scale_dict_field(r, "sell_price", price_m, min_v=0)
                    self._store.save_overlay(rel, data, note="难度预设价格重塑")
                    touched += 1
            except Exception:
                pass

        self.overlay_updated.emit()
        QMessageBox.information(self, "重塑完成 ✅", f"已生成 {touched} 份开发覆盖表并触发游戏热更新！")
