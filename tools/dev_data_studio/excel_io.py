#!/usr/bin/env python3
"""Excel (.xlsx) & CSV bidirectional import/export plus batch variant generator."""

from __future__ import annotations

import copy
import csv
import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from PyQt5.QtWidgets import (
    QComboBox,
    QDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QSpinBox,
    QDoubleSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from data_store import DataStore, preserve_num_type


NESTED_GROUPS = ("status", "reward", "base", "growth")


def flatten_record(rec: Dict[str, Any]) -> Dict[str, Any]:
    """Flattens scalar fields and 1-level nested stat dicts into dotted keys."""
    flat: Dict[str, Any] = {}
    for k, v in rec.items():
        if k in NESTED_GROUPS and isinstance(v, dict):
            for sk, sv in v.items():
                if isinstance(sv, (str, int, float, bool)) or sv is None:
                    flat[f"{k}.{sk}"] = sv
        elif isinstance(v, (str, int, float, bool)) or v is None:
            flat[k] = v
    return flat


def _collect_columns(rows: Sequence[Dict[str, Any]]) -> List[str]:
    priority = ["id", "name", "title", "level", "price", "sell_price", "desc"]
    seen = set()
    cols: List[str] = []
    flat_rows = [flatten_record(r) for r in rows if isinstance(r, dict)]
    for p in priority:
        if any(p in fr for fr in flat_rows):
            cols.append(p)
            seen.add(p)
    for fr in flat_rows:
        for k in fr.keys():
            if k not in seen:
                seen.add(k)
                cols.append(k)
    return cols


def export_rows_to_file(rows: Sequence[Dict[str, Any]], dest_path: Path) -> int:
    cols = _collect_columns(rows)
    if dest_path.suffix.lower() == ".csv":
        with open(dest_path, "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(cols)
            for r in rows:
                fr = flatten_record(r)
                writer.writerow([fr.get(c, "") for c in cols])
        return len(rows)

    wb = Workbook()
    ws = wb.active
    ws.title = "Data"
    header_fill = PatternFill("solid", fgColor="1E3A5F")
    header_font = Font(bold=True, color="F8FAFC")
    ws.append(cols)
    for col_idx in range(1, len(cols) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")
    ws.freeze_panes = "A2"

    for r in rows:
        fr = flatten_record(r)
        ws.append([fr.get(c, "") for c in cols])

    for col_idx, col_name in enumerate(cols, start=1):
        width = max(10, min(42, len(str(col_name)) + 4))
        ws.column_dimensions[get_column_letter(col_idx)].width = width
    wb.save(dest_path)
    return len(rows)


def _canon_id(raw: Any) -> str:
    if raw is None or isinstance(raw, bool):
        return ""
    if isinstance(raw, float) and raw.is_integer():
        return str(int(raw))
    s = str(raw).strip()
    if "." in s:
        try:
            f = float(s)
            if f.is_integer():
                return str(int(f))
        except ValueError:
            pass
    return s


def _coerce_cell(old_val: Any, new_raw: Any) -> Any:
    if isinstance(old_val, bool):
        if isinstance(new_raw, bool):
            return new_raw
        return str(new_raw).strip().lower() in ("true", "1", "yes", "是")
    if isinstance(old_val, (int, float)) and not isinstance(old_val, bool):
        try:
            num = float(new_raw)
            return preserve_num_type(old_val, int(round(num))) if isinstance(old_val, int) or old_val.is_integer() else num
        except Exception:
            return old_val
    if new_raw is None:
        return "" if isinstance(old_val, str) else old_val
    return str(new_raw)


def import_rows_from_file(src_path: Path, existing_rows: List[Dict[str, Any]]) -> Tuple[int, int, List[str]]:
    """Reads .xlsx or .csv and merges into existing_rows in-place by canonical ID."""
    table_rows: List[List[Any]] = []
    if src_path.suffix.lower() == ".csv":
        with open(src_path, "r", encoding="utf-8-sig", newline="") as f:
            table_rows = list(csv.reader(f))
    else:
        wb = load_workbook(src_path, data_only=True)
        ws = wb.active
        table_rows = [list(r) for r in ws.iter_rows(values_only=True)]

    if len(table_rows) < 2:
        return 0, 0, []

    headers = [str(h or "").strip() for h in table_rows[0]]
    id_map: Dict[str, Dict[str, Any]] = {}
    for row in existing_rows:
        cid = _canon_id(row.get("id"))
        if cid:
            id_map[cid] = row

    updated = 0
    added = 0
    preview: List[str] = []

    for raw_vals in table_rows[1:]:
        if not any(v is not None and str(v).strip() != "" for v in raw_vals):
            continue
        row_dict = {headers[i]: (raw_vals[i] if i < len(raw_vals) else None) for i in range(len(headers)) if headers[i]}
        cid = _canon_id(row_dict.get("id"))
        if cid and cid in id_map:
            target = id_map[cid]
            row_changed = False
            for col_name, raw_v in row_dict.items():
                if col_name == "id" or raw_v is None or raw_v == "":
                    continue
                if "." in col_name:
                    grp, sk = col_name.split(".", 1)
                    if grp in target and isinstance(target[grp], dict) and sk in target[grp]:
                        coerced = _coerce_cell(target[grp][sk], raw_v)
                        if coerced != target[grp][sk]:
                            target[grp][sk] = coerced
                            row_changed = True
                elif col_name in target:
                    coerced = _coerce_cell(target[col_name], raw_v)
                    if coerced != target[col_name]:
                        target[col_name] = coerced
                        row_changed = True
            if row_changed:
                updated += 1
                if len(preview) < 15:
                    preview.append(f"更新 {cid} ({target.get('name', '')})")
        elif cid:
            new_rec = copy.deepcopy(existing_rows[0]) if existing_rows else {}
            for k, v in list(new_rec.items()):
                if isinstance(v, str):
                    new_rec[k] = ""
            for col_name, raw_v in row_dict.items():
                if raw_v is None or raw_v == "":
                    continue
                if "." in col_name:
                    grp, sk = col_name.split(".", 1)
                    if isinstance(new_rec.get(grp), dict):
                        new_rec[grp][sk] = _coerce_cell(new_rec[grp].get(sk, 0), raw_v)
                else:
                    new_rec[col_name] = _coerce_cell(new_rec.get(col_name, ""), raw_v)
            existing_rows.append(new_rec)
            id_map[cid] = new_rec
            added += 1
            if len(preview) < 15:
                preview.append(f"新增 {cid} ({new_rec.get('name', '')})")

    return updated, added, preview


def next_unique_id(base_id: Any, existing_rows: Sequence[Dict[str, Any]], offset: int = 1) -> Any:
    used = {_canon_id(r.get("id")) for r in existing_rows}
    if isinstance(base_id, (int, float)) and not isinstance(base_id, bool):
        cand = int(round(base_id)) + offset
        while str(cand) in used:
            cand += 1
        return preserve_num_type(base_id, cand)
    base_str = str(base_id or "new_entry")
    if base_str.isdigit():
        cand = int(base_str) + offset
        while str(cand) in used:
            cand += 1
        return str(cand)
    n = offset
    cand_s = f"{base_str}_v{n}"
    while cand_s in used:
        n += 1
        cand_s = f"{base_str}_v{n}"
    return cand_s


class BatchVariantDialog(QDialog):
    """Generates a tiered series of cloned variants from a template record."""

    def __init__(self, template_row: Dict[str, Any], existing_rows: Sequence[Dict[str, Any]], parent=None) -> None:
        super().__init__(parent)
        self._template = copy.deepcopy(template_row)
        self._existing = existing_rows
        self.generated_rows: List[Dict[str, Any]] = []
        self.setWindowTitle("🧬 批量阶梯变体生成器")
        self.resize(760, 520)

        root = QVBoxLayout(self)
        form = QFormLayout()
        self.count_spin = QSpinBox()
        self.count_spin.setRange(1, 20)
        self.count_spin.setValue(4)
        self.suffixes_edit = QLineEdit("进阶,精锐,领主,传说,神话")
        self.lvl_step = QSpinBox()
        self.lvl_step.setRange(0, 100)
        self.lvl_step.setValue(10)
        self.stat_mult = QDoubleSpinBox()
        self.stat_mult.setRange(0.5, 5.0)
        self.stat_mult.setSingleStep(0.05)
        self.stat_mult.setValue(1.30)
        self.price_mult = QDoubleSpinBox()
        self.price_mult.setRange(0.5, 5.0)
        self.price_mult.setSingleStep(0.1)
        self.price_mult.setValue(1.50)

        form.addRow("生成数量:", self.count_spin)
        form.addRow("梯队后缀 (逗号分隔):", self.suffixes_edit)
        form.addRow("每阶等级递增:", self.lvl_step)
        form.addRow("每阶属性倍率:", self.stat_mult)
        form.addRow("每阶价格/收益倍率:", self.price_mult)
        root.addLayout(form)

        self.preview_table = QTableWidget(0, 4)
        self.preview_table.setHorizontalHeaderLabels(["新 ID", "新名称", "等级", "核心属性/价格预览"])
        hdr = self.preview_table.horizontalHeader()
        hdr.setSectionResizeMode(3, QHeaderView.Stretch)
        root.addWidget(self.preview_table, 1)

        btns = QHBoxLayout()
        btns.addStretch()
        self.btn_cancel = QPushButton("取消")
        self.btn_apply = QPushButton("✅ 生成并追加到当前表")
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_apply)
        root.addLayout(btns)

        for w in (self.count_spin, self.lvl_step, self.stat_mult, self.price_mult):
            w.valueChanged.connect(self._rebuild_preview)
        self.suffixes_edit.textChanged.connect(self._rebuild_preview)
        self.btn_cancel.clicked.connect(self.reject)
        self.btn_apply.clicked.connect(self.accept)
        self._rebuild_preview()

    def _rebuild_preview(self) -> None:
        count = self.count_spin.value()
        suffixes = [s.strip() for s in self.suffixes_edit.text().split(",") if s.strip()]
        lvl_step = self.lvl_step.value()
        stat_m = self.stat_mult.value()
        price_m = self.price_mult.value()

        virtual_existing = list(self._existing)
        self.generated_rows = []
        base_name = str(self._template.get("name") or self._template.get("title") or "新条目")

        for i in range(count):
            tier = i + 1
            rec = copy.deepcopy(self._template)
            rec["id"] = next_unique_id(self._template.get("id"), virtual_existing, offset=tier)
            sfx = suffixes[i] if i < len(suffixes) else f"T{tier}"
            if "name" in rec:
                rec["name"] = f"{base_name}·{sfx}"
            elif "title" in rec:
                rec["title"] = f"{base_name}·{sfx}"

            if isinstance(rec.get("level"), (int, float)):
                rec["level"] = preserve_num_type(rec["level"], int(rec["level"]) + lvl_step * tier)

            s_factor = stat_m ** tier
            p_factor = price_m ** tier
            for pk in ("price", "sell_price"):
                if isinstance(rec.get(pk), (int, float)) and not isinstance(rec[pk], bool):
                    rec[pk] = preserve_num_type(rec[pk], max(0, int(round(rec[pk] * p_factor))))
            for grp in ("status", "base"):
                sub = rec.get(grp)
                if isinstance(sub, dict):
                    for sk, sv in list(sub.items()):
                        if sk == "level" and isinstance(sv, (int, float)):
                            sub[sk] = preserve_num_type(sv, int(sv) + lvl_step * tier)
                        elif isinstance(sv, (int, float)) and not isinstance(sv, bool) and sv > 0:
                            sub[sk] = preserve_num_type(sv, max(1, int(round(sv * s_factor))))
            rw = rec.get("reward")
            if isinstance(rw, dict):
                for sk, sv in list(rw.items()):
                    if isinstance(sv, (int, float)) and not isinstance(sv, bool) and sv > 0:
                        rw[sk] = preserve_num_type(sv, max(1, int(round(sv * p_factor))))

            virtual_existing.append(rec)
            self.generated_rows.append(rec)

        self.preview_table.setRowCount(len(self.generated_rows))
        for r_idx, r in enumerate(self.generated_rows):
            st = r.get("status") if isinstance(r.get("status"), dict) else {}
            lvl = st.get("level", r.get("level", "-"))
            summary = f"HP:{st.get('hp', '-')} ATK:{st.get('attack', r.get('atk', '-'))} 买:{r.get('price', '-')}"
            for c_idx, val in enumerate((str(r.get("id", "")), str(r.get("name", r.get("title", ""))), str(lvl), summary)):
                self.preview_table.setItem(r_idx, c_idx, QTableWidgetItem(val))
