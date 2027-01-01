#!/usr/bin/env python3
"""In-game debug remote controller (command.json) and A/B overlay profile switcher."""

from __future__ import annotations

import json
import re
import shutil
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QComboBox,
    QFormLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QSplitter,
    QVBoxLayout,
    QWidget,
)

from balance_sandbox import compute_habitat_stat_profile, load_habitat_curve
from data_store import DataStore, atomic_write_json
from dev_bridge import send_dev_command


class OverlayProfileManager:
    """Manages named A/B overlay snapshots under local/dev_data_studio/profiles/."""

    def __init__(self, store: DataStore) -> None:
        self.store = store

    @property
    def profiles_root(self) -> Path:
        return self.store.project_root / "local" / "dev_data_studio" / "profiles"

    @property
    def overlay_root(self) -> Path:
        return self.store.project_root / "local" / "dev_data_studio" / "overlay"

    def list_profiles(self) -> List[Dict[str, Any]]:
        if not self.profiles_root.is_dir():
            return []
        out: List[Dict[str, Any]] = []
        for d in sorted(self.profiles_root.iterdir(), reverse=True):
            if not d.is_dir():
                continue
            meta_file = d / "profile.json"
            meta: Dict[str, Any] = {"id": d.name, "name": d.name, "created_at": "", "note": "", "file_count": 0}
            if meta_file.is_file():
                try:
                    meta.update(json.loads(meta_file.read_text("utf-8")))
                except Exception:
                    pass
            out.append(meta)
        return out

    def save_profile(self, name: str, note: str = "") -> Dict[str, Any]:
        safe = re.sub(r"[^0-9A-Za-z_\-\u4e00-\u9fff]+", "_", name.strip()) or "snapshot"
        target_dir = self.profiles_root / safe
        ov_copy = target_dir / "overlay"
        if ov_copy.exists():
            shutil.rmtree(ov_copy)
        ov_copy.mkdir(parents=True, exist_ok=True)

        files = self.store.list_overlays()
        for rel in files:
            src = self.overlay_root / rel
            dst = ov_copy / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if src.is_file():
                shutil.copy2(src, dst)

        meta = {
            "id": safe,
            "name": name.strip() or safe,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "note": note.strip(),
            "file_count": len(files),
        }
        atomic_write_json(target_dir / "profile.json", meta)
        return meta

    def apply_profile(self, profile_id: str) -> int:
        ov_copy = self.profiles_root / profile_id / "overlay"
        if not ov_copy.is_dir():
            raise FileNotFoundError(f"方案不存在：{profile_id}")
        self.store.discard_all_overlays()
        count = 0
        for p in sorted(ov_copy.rglob("*.json")):
            rel = p.relative_to(ov_copy).as_posix()
            dst = self.overlay_root / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dst)
            count += 1
        self.store.bump_manifest(note=f"切换 A/B 方案：{profile_id}")
        return count

    def delete_profile(self, profile_id: str) -> bool:
        target_dir = self.profiles_root / profile_id
        if target_dir.is_dir():
            shutil.rmtree(target_dir)
            return True
        return False


class DevRemoteWidget(QWidget):
    """Game remote controller + A/B profile switcher."""

    profiles_changed = pyqtSignal()

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._pm = OverlayProfileManager(store)
        self._monsters: List[Dict[str, Any]] = []
        self._items: List[Tuple[str, str]] = []
        self._scenes: List[str] = []

        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        split = QSplitter()
        root.addWidget(split)

        # Left: Remote controller
        left = QWidget()
        ll = QVBoxLayout(left)
        ll.addWidget(QLabel("🎮 游戏内调试遥控器（需通过 Godot 编辑器运行游戏，0.4 秒内生效）"))

        # 1. Start test battle
        b_box = QGroupBox("⚔️ 立即进入测试战斗")
        bl = QFormLayout(b_box)
        self.mon_search = QLineEdit()
        self.mon_search.setPlaceholderText("搜索怪物名或 ID...")
        self.mon_combo = QComboBox()
        self.btn_start_battle = QPushButton("⚔️ 立即开打选中怪物")
        bl.addRow("筛选怪物:", self.mon_search)
        bl.addRow("目标怪物:", self.mon_combo)
        bl.addRow(self.btn_start_battle)
        ll.addWidget(b_box)

        # 2. Give items / gold
        g_box = QGroupBox("🎁 发放物品 / 装备 / 金币")
        gl = QFormLayout(g_box)
        self.item_combo = QComboBox()
        self.item_combo.setEditable(True)
        self.sp_item_qty = QSpinBox()
        self.sp_item_qty.setRange(1, 999)
        self.sp_item_qty.setValue(5)
        self.btn_give_item = QPushButton("🎁 发放到当前背包")
        self.sp_gold_amt = QSpinBox()
        self.sp_gold_amt.setRange(1, 9999999)
        self.sp_gold_amt.setValue(10000)
        self.btn_give_gold = QPushButton("💰 发放金币")
        gl.addRow("道具/装备:", self.item_combo)
        gl.addRow("数量:", self.sp_item_qty)
        gl.addRow(self.btn_give_item)
        gl.addRow("金币数量:", self.sp_gold_amt)
        gl.addRow(self.btn_give_gold)
        ll.addWidget(g_box)

        # 3. Teleport / heal / flags / reload
        t_box = QGroupBox("🧭 场景瞬移、回复与旗标")
        tl = QFormLayout(t_box)
        self.scene_combo = QComboBox()
        self.scene_combo.setEditable(True)
        self.btn_teleport = QPushButton("🧭 瞬移到该场景")
        self.ed_flag_key = QLineEdit()
        self.ed_flag_key.setPlaceholderText("如 ch02_cleared")
        self.ed_flag_val = QLineEdit("true")
        self.btn_set_flag = QPushButton("🚩 设置运行中旗标")
        qrow = QHBoxLayout()
        self.btn_heal = QPushButton("❤️ 队伍满血满蓝")
        self.btn_force_reload = QPushButton("🔄 强制热重载全部表")
        qrow.addWidget(self.btn_heal)
        qrow.addWidget(self.btn_force_reload)
        tl.addRow("地图场景:", self.scene_combo)
        tl.addRow(self.btn_teleport)
        tl.addRow("Flag Key:", self.ed_flag_key)
        tl.addRow("Flag 值:", self.ed_flag_val)
        tl.addRow(self.btn_set_flag)
        tl.addRow(qrow)
        ll.addWidget(t_box)

        self.cmd_log = QPlainTextEdit()
        self.cmd_log.setReadOnly(True)
        self.cmd_log.setFont(QFont("Menlo", 11))
        self.cmd_log.setMaximumHeight(140)
        ll.addWidget(self.cmd_log, 1)
        split.addWidget(left)

        # Right: A/B Profile switcher
        right = QWidget()
        rl = QVBoxLayout(right)
        rl.addWidget(QLabel("🔀 A/B 调参方案快照（保存/切换不同数值平衡方案）"))
        save_box = QGroupBox("💾 保存当前开发覆盖为命名方案")
        sf = QFormLayout(save_box)
        self.prof_name = QLineEdit()
        self.prof_name.setPlaceholderText("如：硬核高难版 / 爽快刷怪版")
        self.prof_note = QLineEdit()
        self.prof_note.setPlaceholderText("可选备注...")
        self.btn_save_prof = QPushButton("💾 保存方案快照")
        sf.addRow("方案名称:", self.prof_name)
        sf.addRow("说明备注:", self.prof_note)
        sf.addRow(self.btn_save_prof)
        rl.addWidget(save_box)

        self.prof_list = QListWidget()
        rl.addWidget(self.prof_list, 1)

        pbtns = QHBoxLayout()
        self.btn_apply_prof = QPushButton("▶ 启用选中方案并热更新")
        self.btn_del_prof = QPushButton("🗑 删除方案")
        pbtns.addWidget(self.btn_apply_prof)
        pbtns.addWidget(self.btn_del_prof)
        rl.addLayout(pbtns)
        split.addWidget(right)
        split.setSizes([560, 440])

        self.mon_search.textChanged.connect(self._filter_monsters)
        self.btn_start_battle.clicked.connect(self._send_battle)
        self.btn_give_item.clicked.connect(self._send_item)
        self.btn_give_gold.clicked.connect(self._send_gold)
        self.btn_teleport.clicked.connect(self._send_teleport)
        self.btn_heal.clicked.connect(lambda: self._send("heal_party", {}, "已发送：全员满血满蓝"))
        self.btn_set_flag.clicked.connect(self._send_flag)
        self.btn_force_reload.clicked.connect(lambda: self._send("force_reload", {}, "已发送：强制热重载"))
        self.btn_save_prof.clicked.connect(self._save_profile)
        self.btn_apply_prof.clicked.connect(self._apply_profile)
        self.btn_del_prof.clicked.connect(self._delete_profile)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._pm = OverlayProfileManager(store)
        self._monsters = []
        self.refresh_profiles()

    def ensure_loaded(self) -> None:
        if not self._monsters:
            self._load_catalogs()
        self.refresh_profiles()

    def _load_catalogs(self) -> None:
        self._monsters = []
        for rel in sorted(self._store._all_json_rel_paths()):
            if rel.startswith("monsters/"):
                try:
                    data, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                for target in DataStore.find_table_targets(data):
                    rows, _ = DataStore.extract_rows(data, target)
                    for r in rows:
                        if isinstance(r, dict) and r.get("name"):
                            self._monsters.append(r)
        curve = load_habitat_curve(self._store)
        for rel in sorted(self._store._all_json_rel_paths()):
            if rel.startswith("maps/habitats/habitat_"):
                try:
                    data, _ = self._store.read_effective(rel)
                except Exception:
                    continue
                for page in data.get("pages", []) if isinstance(data, dict) else []:
                    for r in page.get("enemies", []) if isinstance(page, dict) else []:
                        if isinstance(r, dict):
                            prof = compute_habitat_stat_profile(r, curve)
                            merged = dict(r)
                            merged["status"] = prof["status"]
                            merged["reward"] = prof["reward"]
                            self._monsters.append(merged)
        self._filter_monsters()

        self.item_combo.clear()
        for rel in ("item/item.json", "equipment/equipment.json"):
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            if isinstance(data, list):
                for r in data:
                    if isinstance(r, dict) and r.get("id") is not None:
                        rid = str(int(r["id"])) if isinstance(r["id"], float) and r["id"].is_integer() else str(r["id"])
                        self.item_combo.addItem(f"{rid} - {r.get('name', rid)}", rid)

        self.scene_combo.clear()
        scene_dir = self._store.project_root / "scene"
        if scene_dir.is_dir():
            for p in sorted(scene_dir.rglob("*.tscn"))[:150]:
                res_p = "res://" + p.relative_to(self._store.project_root).as_posix()
                self.scene_combo.addItem(res_p, res_p)

    def _filter_monsters(self) -> None:
        q = self.mon_search.text().strip().lower()
        self.mon_combo.clear()
        cnt = 0
        for m in self._monsters:
            name = str(m.get("name", ""))
            mid = str(m.get("id", ""))
            if q and q not in name.lower() and q not in mid.lower():
                continue
            lvl = (m.get("status", {}) if isinstance(m.get("status"), dict) else {}).get("level") or m.get("level") or 1
            self.mon_combo.addItem(f"Lv.{lvl} {name} ({mid})", m)
            cnt += 1
            if cnt >= 200:
                break

    def _send(self, action: str, payload: Dict[str, Any], label: str) -> None:
        send_dev_command(self._store.project_root, action, payload)
        ts = datetime.now().strftime("%H:%M:%S")
        self.cmd_log.appendPlainText(f"[{ts}] {label}")

    def _send_battle(self) -> None:
        m = self.mon_combo.currentData()
        if not isinstance(m, dict):
            return
        self._send("start_test_battle", {"monster": m}, f"开打测试战：{m.get('name', m.get('id'))}")

    def _send_item(self) -> None:
        iid = self.item_combo.currentData() or self.item_combo.currentText().split(" - ")[0].strip()
        if not iid:
            return
        qty = self.sp_item_qty.value()
        self._send("give_item", {"item_id": str(iid), "amount": qty}, f"发放物品 {iid} × {qty}")

    def _send_gold(self) -> None:
        amt = self.sp_gold_amt.value()
        self._send("add_gold", {"amount": amt}, f"发放金币 +{amt} G")

    def _send_teleport(self) -> None:
        sc = self.scene_combo.currentText().strip()
        if sc:
            self._send("teleport_scene", {"scene_path": sc}, f"瞬移到 {sc}")

    def _send_flag(self) -> None:
        fk = self.ed_flag_key.text().strip()
        if not fk:
            return
        raw = self.ed_flag_val.text().strip()
        try:
            val = json.loads(raw)
        except Exception:
            val = raw
        self._send("set_flag", {"key": fk, "value": val}, f"设置旗标 {fk} = {val}")

    def refresh_profiles(self) -> None:
        self.prof_list.clear()
        for p in self._pm.list_profiles():
            it = QListWidgetItem(f"{p['name']}  ({p['file_count']} 份表 · {p['created_at']})  {p.get('note', '')}")
            it.setData(Qt.UserRole, p["id"])
            self.prof_list.addItem(it)

    def _save_profile(self) -> None:
        name = self.prof_name.text().strip()
        if not name:
            QMessageBox.information(self, "提示", "请输入方案名称。")
            return
        meta = self._pm.save_profile(name, self.prof_note.text())
        self.refresh_profiles()
        QMessageBox.information(self, "已保存", f"已保存方案「{meta['name']}」（含 {meta['file_count']} 份开发覆盖表）。")

    def _apply_profile(self) -> None:
        it = self.prof_list.currentItem()
        if it is None:
            return
        pid = str(it.data(Qt.UserRole))
        cnt = self._pm.apply_profile(pid)
        self.profiles_changed.emit()
        QMessageBox.information(self, "已切换", f"已启用方案「{pid}」（恢复 {cnt} 份覆盖表并触发游戏热更新）。")

    def _delete_profile(self) -> None:
        it = self.prof_list.currentItem()
        if it is None:
            return
        pid = str(it.data(Qt.UserRole))
        if QMessageBox.question(self, "删除方案", f"确定删除方案「{pid}」吗？") == QMessageBox.Yes:
            self._pm.delete_profile(pid)
            self.refresh_profiles()
