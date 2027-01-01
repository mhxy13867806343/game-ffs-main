#!/usr/bin/env python3
"""Data health check, cross-table reference validator, and pre-publish gate."""

from __future__ import annotations

import re
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Set, Tuple

from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QColor, QFont
from PyQt5.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore, PARTY_DB_VIRTUAL_REL, preserve_num_type


SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}
SEVERITY_LABELS = {"error": "❌ 错误", "warning": "⚠️ 警告", "info": "ℹ️ 提示"}
NON_NEGATIVE_FIELDS = (
    "hp",
    "max_hp",
    "mp",
    "max_mp",
    "attack",
    "defense",
    "magic_attack",
    "magic_defense",
    "speed",
    "spirit",
    "price",
    "sell_price",
    "exp",
    "gold",
    "ap",
    "atk",
    "magic_power",
)
RAW_RACE_TOKENS = {"avis", "fiend"}
PLACEHOLDER_RE = re.compile(r"\b(TODO|FIXME|TBD)\b")


@dataclass
class ValidationIssue:
    severity: str
    category: str
    rel_path: str
    record_id: str
    field: str
    message: str


def _canon_id(raw: Any) -> str:
    if raw is None or isinstance(raw, bool):
        return ""
    if isinstance(raw, float) and raw.is_integer():
        return str(int(raw))
    return str(raw).strip()


def _find_godot_bin() -> Optional[str]:
    mac_bin = Path("/Applications/Godot.app/Contents/MacOS/Godot")
    if mac_bin.is_file():
        return str(mac_bin)
    return None


class DataHealthValidator:
    """Scans effective JSON tables for logical, economic, asset, and cross-table errors."""

    def __init__(self, store: DataStore) -> None:
        self.store = store

    def _collect_id_index(self, rel_paths: Sequence[str]) -> Set[str]:
        ids: Set[str] = set()
        for rel in rel_paths:
            try:
                data, _ = self.store.read_effective(rel)
            except Exception:
                continue
            for target in DataStore.find_table_targets(data):
                rows, _ = DataStore.extract_rows(data, target)
                for row in rows:
                    cid = _canon_id(row.get("id"))
                    if cid:
                        ids.add(cid)
        return ids

    def _walk_res_paths(self, obj: Any, field_prefix: str = "") -> List[Tuple[str, str]]:
        hits: List[Tuple[str, str]] = []
        if isinstance(obj, dict):
            for k, v in obj.items():
                fp = f"{field_prefix}.{k}" if field_prefix else str(k)
                hits.extend(self._walk_res_paths(v, fp))
        elif isinstance(obj, list):
            for idx, v in enumerate(obj):
                hits.extend(self._walk_res_paths(v, f"{field_prefix}[{idx}]"))
        elif isinstance(obj, str) and obj.startswith("res://"):
            hits.append((field_prefix, obj))
        return hits

    def _check_drops(self, rel: str, rec_id: str, row: Dict[str, Any], item_equip_ids: Set[str], out: List[ValidationIssue]) -> None:
        if not item_equip_ids:
            return
        for key in ("drops", "drop_items", "steal"):
            val = row.get(key)
            if not isinstance(val, list):
                continue
            for entry in val:
                ref_id = ""
                if isinstance(entry, dict):
                    ref_id = _canon_id(entry.get("item_id") or entry.get("equipment_id") or entry.get("id"))
                elif isinstance(entry, (str, int, float)):
                    ref_id = _canon_id(entry)
                if ref_id and ref_id.isdigit() and ref_id not in item_equip_ids:
                    out.append(ValidationIssue("error", "跨表引用", rel, rec_id, key, f"掉落/偷窃引用的物品 ID '{ref_id}' 在道具或装备表中不存在"))

    def _check_shop_refs(self, rel: str, rec_id: str, row: Dict[str, Any], item_equip_ids: Set[str], out: List[ValidationIssue]) -> None:
        if not item_equip_ids:
            return
        containers: List[Tuple[str, Any]] = []
        svc = row.get("service")
        if isinstance(svc, dict):
            containers.append(("service.items", svc.get("items")))
            containers.append(("service.shop_items", svc.get("shop_items")))
        containers.append(("shop_items", row.get("shop_items")))
        for field_name, items in containers:
            if not isinstance(items, list):
                continue
            for entry in items:
                ref_id = ""
                if isinstance(entry, dict):
                    ref_id = _canon_id(entry.get("item_id") or entry.get("equipment_id") or entry.get("id"))
                elif isinstance(entry, (str, int, float)):
                    ref_id = _canon_id(entry)
                if ref_id and ref_id.isdigit() and ref_id not in item_equip_ids:
                    out.append(ValidationIssue("error", "跨表引用", rel, rec_id, field_name, f"商店引用了不存在的物品/装备 ID '{ref_id}'"))

    def validate(self, only_rel_paths: Optional[Sequence[str]] = None) -> List[ValidationIssue]:
        issues: List[ValidationIssue] = []
        all_rels = self.store._all_json_rel_paths()

        item_equip_sources = [
            r for r in all_rels
            if r in ("equipment/equipment.json", "equipment/coliseum_unique_equipment.json", "item/item.json")
            or r.startswith("equipment/")
            or r.startswith("item/")
        ]
        item_equip_ids = self._collect_id_index(item_equip_sources)

        scan_rels = list(only_rel_paths) if only_rel_paths is not None else all_rels
        for rel in scan_rels:
            if rel == PARTY_DB_VIRTUAL_REL:
                continue
            try:
                data, _ = self.store.read_effective(rel)
            except Exception as e:
                issues.append(ValidationIssue("error", "JSON 解析", rel, "-", "-", f"无法解析 JSON：{e}"))
                continue

            # Asset path checks across entire file
            for fp, res_path in self._walk_res_paths(data):
                if any(tok in res_path for tok in ("%", "{", "}", "*")):
                    continue
                rel_asset = res_path[len("res://"):]
                if not (self.store.project_root / rel_asset).exists():
                    issues.append(ValidationIssue("warning", "资源缺失", rel, "-", fp, f"引用资源不存在：{res_path}"))

            targets = DataStore.find_table_targets(data)
            if not targets and rel.startswith("monsters/") and isinstance(data, dict) and isinstance(data.get("status"), dict):
                from data_store import TableTarget
                targets = [TableTarget(label="独立怪物/首领", kind="single_dict", key="")]
            is_core_catalog = rel.startswith(("equipment/", "item/", "monsters/", "maps/habitats/"))
            for target in targets:
                rows, _ = DataStore.extract_rows(data, target)
                seen_ids: Dict[str, int] = {}
                for idx, row in enumerate(rows):
                    if not isinstance(row, dict):
                        continue
                    rec_id = _canon_id(row.get("id")) or f"#{idx + 1}"

                    # 1. Duplicate IDs
                    raw_id = _canon_id(row.get("id"))
                    if raw_id:
                        if raw_id in seen_ids:
                            issues.append(ValidationIssue("error", "重复 ID", rel, raw_id, "id", f"ID '{raw_id}' 与第 {seen_ids[raw_id] + 1} 行重复"))
                        else:
                            seen_ids[raw_id] = idx

                    # 2. Numeric & Economy checks
                    for nf in NON_NEGATIVE_FIELDS:
                        val = row.get(nf)
                        if isinstance(val, (int, float)) and not isinstance(val, bool) and val < 0:
                            issues.append(ValidationIssue("error", "非法数值", rel, rec_id, nf, f"{nf} 为负数 ({val})"))
                    for sub_key in ("status", "reward", "base"):
                        sub = row.get(sub_key)
                        if isinstance(sub, dict):
                            for sk, sv in sub.items():
                                if sk in NON_NEGATIVE_FIELDS and isinstance(sv, (int, float)) and not isinstance(sv, bool) and sv < 0:
                                    issues.append(ValidationIssue("error", "非法数值", rel, rec_id, f"{sub_key}.{sk}", f"{sub_key}.{sk} 为负数 ({sv})"))
                            hp = sub.get("hp")
                            mhp = sub.get("max_hp")
                            if isinstance(hp, (int, float)) and isinstance(mhp, (int, float)) and mhp > 0 and hp > mhp:
                                issues.append(ValidationIssue("warning", "数值异常", rel, rec_id, "status.hp", f"hp ({hp}) 大于 max_hp ({mhp})"))

                    price = row.get("price")
                    sell_price = row.get("sell_price")
                    trade = DataStore.resolve_trade_state(row, rel)
                    if (
                        trade["can_buy"]
                        and trade["can_sell"]
                        and isinstance(price, (int, float))
                        and isinstance(sell_price, (int, float))
                        and price > 0
                        and sell_price > price
                    ):
                        issues.append(ValidationIssue("error", "经济漏洞", rel, rec_id, "sell_price", f"卖价 ({sell_price}) 高于买价 ({price})，存在刷钱风险"))
                    elif trade["is_item_or_equip"]:
                        if not trade["can_buy"] and isinstance(price, (int, float)) and price > 0:
                            issues.append(ValidationIssue("info", "交易标识", rel, rec_id, "price", f"标记为不可购买但 price={price}（工作坊显示为 --）"))
                        if not trade["can_sell"] and isinstance(sell_price, (int, float)) and sell_price > 0:
                            issues.append(ValidationIssue("info", "交易标识", rel, rec_id, "sell_price", f"标记为不可出售但 sell_price={sell_price}（工作坊显示为 --）"))

                    # 3. Cross-table references
                    self._check_drops(rel, rec_id, row, item_equip_ids, issues)
                    self._check_shop_refs(rel, rec_id, row, item_equip_ids, issues)

                    # 4. Localization & naming hygiene
                    if is_core_catalog and "name" in row:
                        name_val = str(row.get("name", "")).strip()
                        if not name_val:
                            issues.append(ValidationIssue("warning", "文本缺失", rel, rec_id, "name", "名称为空"))
                    race_val = row.get("race")
                    if isinstance(race_val, list):
                        for rv in race_val:
                            if str(rv).strip().lower() in RAW_RACE_TOKENS:
                                issues.append(ValidationIssue("info", "本地化", rel, rec_id, "race", f"包含英文种族标识 '{rv}'（图鉴显示需映射中文）"))
                    for tk in ("name", "desc", "description"):
                        tv = row.get(tk)
                        if isinstance(tv, str) and PLACEHOLDER_RE.search(tv):
                            issues.append(ValidationIssue("info", "占位文本", rel, rec_id, tk, f"包含未清理占位符：{tv[:48]}"))

        issues.sort(key=lambda x: (SEVERITY_ORDER.get(x.severity, 9), x.rel_path, x.record_id))
        return issues


def auto_fix_safe_issues(store: DataStore) -> Tuple[int, List[str]]:
    """Safely fixes unambiguous issues (hp>max_hp, sell_price>price) into dev overlay ONLY."""
    fixed_count = 0
    touched_files: List[str] = []
    for rel in store._all_json_rel_paths():
        try:
            data, _ = store.read_effective(rel)
        except Exception:
            continue
        file_changed = False
        for target in DataStore.find_table_targets(data):
            rows, _ = DataStore.extract_rows(data, target)
            for r in rows:
                if not isinstance(r, dict):
                    continue
                st = r.get("status")
                if isinstance(st, dict):
                    hp = st.get("hp")
                    mhp = st.get("max_hp")
                    if isinstance(hp, (int, float)) and isinstance(mhp, (int, float)) and mhp > 0 and hp > mhp:
                        st["hp"] = preserve_num_type(hp, int(round(mhp)))
                        fixed_count += 1
                        file_changed = True
                price = r.get("price")
                sell = r.get("sell_price")
                if (
                    isinstance(price, (int, float))
                    and isinstance(sell, (int, float))
                    and not isinstance(price, bool)
                    and not isinstance(sell, bool)
                    and price > 0
                    and sell > price
                ):
                    r["sell_price"] = preserve_num_type(sell, int(price) // 2)
                    fixed_count += 1
                    file_changed = True
        if file_changed:
            store.save_overlay(rel, data, note="体检自动安全修复")
            touched_files.append(rel)
    return fixed_count, touched_files


class _GodotAuditThread(QThread):
    finished_output = pyqtSignal(int, str)

    def __init__(self, godot_bin: str, project_root: Path) -> None:
        super().__init__()
        self._bin = godot_bin
        self._root = project_root

    def run(self) -> None:
        try:
            proc = subprocess.run(
                [self._bin, "--headless", "--path", str(self._root), "--script", "res://tools/audit_title_and_release_gates.gd"],
                capture_output=True,
                text=True,
                timeout=90,
            )
            out = (proc.stdout or "") + ("\n" + proc.stderr if proc.stderr else "")
            self.finished_output.emit(proc.returncode, out.strip())
        except Exception as e:
            self.finished_output.emit(1, str(e))


class HealthCheckWidget(QWidget):
    """Interactive data health check dashboard with click-to-jump."""

    jump_requested = pyqtSignal(str, str)
    overlay_updated = pyqtSignal()

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._issues: List[ValidationIssue] = []
        self._audit_thread: Optional[_GodotAuditThread] = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_run = QPushButton("🔍 运行全量数据体检")
        self.btn_auto_fix = QPushButton("🛠 安全修复到覆盖层")
        self.btn_auto_fix.setToolTip("仅将 hp>max_hp 与 sell_price>price 问题修复到开发覆盖层（不改生产目录）")
        self.btn_godot_audit = QPushButton("🧪 运行 Godot 发版门控自检")
        self.sev_combo = QComboBox()
        self.sev_combo.addItem("全部级别", "all")
        self.sev_combo.addItem("❌ 仅错误", "error")
        self.sev_combo.addItem("⚠️ 仅警告", "warning")
        self.sev_combo.addItem("ℹ️ 仅提示", "info")
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("筛选文件 / ID / 问题描述...")
        self.summary_label = QLabel("尚未运行体检")
        self.summary_label.setStyleSheet("padding:4px 10px; border-radius:8px; background:#1e293b; color:#cbd5e1;")

        bar.addWidget(self.btn_run)
        bar.addWidget(self.btn_auto_fix)
        bar.addWidget(self.btn_godot_audit)
        bar.addWidget(self.sev_combo)
        bar.addWidget(self.search_edit, 1)
        bar.addWidget(self.summary_label)
        root.addLayout(bar)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["级别", "类别", "文件", "记录 ID", "字段", "问题描述（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for col, w in ((0, 82), (1, 95), (2, 240), (3, 110), (4, 115)):
            hdr.setSectionResizeMode(col, QHeaderView.Interactive)
            self.table.setColumnWidth(col, w)
        hdr.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 3)

        self.godot_log = QPlainTextEdit()
        self.godot_log.setReadOnly(True)
        self.godot_log.setFont(QFont("Menlo", 11))
        self.godot_log.setMaximumHeight(140)
        self.godot_log.hide()
        root.addWidget(self.godot_log, 1)

        self.btn_run.clicked.connect(self.run_scan)
        self.btn_auto_fix.clicked.connect(self._on_auto_fix)
        self.btn_godot_audit.clicked.connect(self._run_godot_audit)
        self.sev_combo.currentIndexChanged.connect(self._refresh_table)
        self.search_edit.textChanged.connect(self._refresh_table)
        self.table.cellDoubleClicked.connect(self._on_double_click)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._issues = []
        self.table.setRowCount(0)
        self.summary_label.setText("已切换项目，请重新运行体检")

    def run_scan(self) -> None:
        self._issues = DataHealthValidator(self._store).validate()
        errs = sum(1 for i in self._issues if i.severity == "error")
        warns = sum(1 for i in self._issues if i.severity == "warning")
        infos = sum(1 for i in self._issues if i.severity == "info")
        self.summary_label.setText(f"❌ {errs}  |  ⚠️ {warns}  |  ℹ️ {infos}")
        self._refresh_table()

    def _refresh_table(self) -> None:
        sev = self.sev_combo.currentData()
        q = self.search_edit.text().strip().lower()
        filtered = [
            it for it in self._issues
            if (sev == "all" or it.severity == sev)
            and (
                not q
                or q in it.rel_path.lower()
                or q in it.record_id.lower()
                or q in it.message.lower()
                or q in it.category.lower()
                or q in it.field.lower()
            )
        ]
        self.table.setRowCount(len(filtered))
        color_map = {
            "error": QColor("#fca5a5"),
            "warning": QColor("#fcd34d"),
            "info": QColor("#93c5fd"),
        }
        for row_idx, it in enumerate(filtered):
            vals = (
                SEVERITY_LABELS.get(it.severity, it.severity),
                it.category,
                it.rel_path,
                it.record_id,
                it.field,
                it.message,
            )
            for col_idx, txt in enumerate(vals):
                cell = QTableWidgetItem(txt)
                if col_idx == 0:
                    cell.setForeground(color_map.get(it.severity, QColor("#e2e8f0")))
                    cell.setData(Qt.UserRole, (it.rel_path, it.record_id))
                self.table.setItem(row_idx, col_idx, cell)

    def _on_double_click(self, row: int, _col: int) -> None:
        item = self.table.item(row, 0)
        if item is None:
            return
        data = item.data(Qt.UserRole)
        if isinstance(data, tuple) and len(data) == 2:
            self.jump_requested.emit(data[0], data[1])

    def _run_godot_audit(self) -> None:
        godot_bin = _find_godot_bin()
        if not godot_bin:
            self.godot_log.show()
            self.godot_log.setPlainText("未检测到 /Applications/Godot.app/Contents/MacOS/Godot，无法运行无头门控脚本。")
            return
        self.btn_godot_audit.setEnabled(False)
        self.godot_log.show()
        self.godot_log.setPlainText("正在运行 Godot 无头全量门控自检 (audit_title_and_release_gates.gd)...")
        self._audit_thread = _GodotAuditThread(godot_bin, self._store.project_root)
        self._audit_thread.finished_output.connect(self._on_godot_audit_done)
        self._audit_thread.start()

    def _on_godot_audit_done(self, code: int, output: str) -> None:
        self.btn_godot_audit.setEnabled(True)
        prefix = "✅ 校验通过" if code == 0 else f"❌ 退出码 {code}"
        self.godot_log.setPlainText(f"{prefix}\n\n{output}")

    def _on_auto_fix(self) -> None:
        if QMessageBox.question(
            self,
            "安全修复到开发覆盖",
            "将自动修复明确异常（status.hp > status.max_hp 钳位，sell_price > price > 0 设为半价），\n仅写入 local/dev_data_studio/overlay/ 不会改动生产目录，确定继续吗？",
        ) != QMessageBox.Yes:
            return
        cnt, files = auto_fix_safe_issues(self._store)
        if cnt == 0:
            QMessageBox.information(self, "无需修复", "未发现可自动修复的 hp>max_hp 或 sell_price>price 问题。")
            return
        self.run_scan()
        self.overlay_updated.emit()
        QMessageBox.information(self, "修复完成 ✅", f"已自动修复 {cnt} 处问题并写入 {len(files)} 份开发覆盖表。")
