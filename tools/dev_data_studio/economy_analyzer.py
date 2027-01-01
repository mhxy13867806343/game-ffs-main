#!/usr/bin/env python3
"""商店经济、装备数值异常分析与线下 HTML 图鉴卡导出（DevDataStudio 扩展模块，仅限本机）。"""

from __future__ import annotations

import csv
import html
import json
from pathlib import Path
from typing import Any, Dict, List, Optional

from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import (
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)


from data_store import DataStore


def _extract_records(raw: Any) -> List[Dict[str, Any]]:
    if isinstance(raw, list):
        return [r for r in raw if isinstance(r, dict)]
    if isinstance(raw, dict):
        for key in ("equipment", "items", "monsters"):
            if isinstance(raw.get(key), list):
                return [r for r in raw[key] if isinstance(r, dict)]
    return []


def record_stats(rec: Dict[str, Any]) -> Tuple[int, int, int]:
    """Extracts (attack, defense, magic_attack) supporting both nested status.* and top-level fields."""
    st = rec.get("status") if isinstance(rec.get("status"), dict) else {}
    atk = int(st.get("attack") or rec.get("atk") or rec.get("attack") or 0)
    defn = int(st.get("defense") or rec.get("defense") or 0)
    mag = int(st.get("magic_attack") or rec.get("magic_power") or rec.get("magic") or rec.get("magic_attack") or 0)
    return atk, defn, mag


def record_power(rec: Dict[str, Any]) -> int:
    atk, defn, mag = record_stats(rec)
    return atk + defn + mag


def scan_economy_anomalies(project_root: Path, store: Optional[Any] = None) -> Dict[str, Any]:
    """扫描装备与道具库中的经济倒挂与异常条目。"""
    anomalies: List[Dict[str, Any]] = []
    scanned_count = 0

    for sub in ("equipment", "item"):
        folder = project_root / "json" / sub
        if not folder.exists():
            continue
        for jp in sorted(folder.glob("*.json")):
            try:
                if store is not None:
                    rel = f"{sub}/{jp.name}"
                    raw, _ = store.read_effective(rel)
                else:
                    raw = json.loads(jp.read_text(encoding="utf-8"))
            except Exception:
                continue
            rel = f"{sub}/{jp.name}"
            for rec in _extract_records(raw):
                scanned_count += 1
                rid = str(rec.get("id", ""))
                name = str(rec.get("name", rid))
                trade = DataStore.resolve_trade_state(rec, rel)
                price = int(rec.get("price", 0) or 0)
                sell = int(rec.get("sell_price", price // 2 if price > 0 else 0) or 0)
                power = record_power(rec)

                if trade["can_buy"] and trade["can_sell"] and price > 0 and sell > price:
                    anomalies.append({
                        "severity": "高",
                        "file": jp.name,
                        "id": rid,
                        "name": name,
                        "issue": f"卖价({sell}G) 高于 买价({price}G)，存在刷钱漏洞",
                    })
                elif (not trade["can_buy"] and price > 0) or (not trade["can_sell"] and rec.get("sell_price", 0) not in (0, None)):
                    anomalies.append({
                        "severity": "低",
                        "file": jp.name,
                        "id": rid,
                        "name": name,
                        "issue": f"非卖品/剧情道具却配置了非零价格（买:{price}G / 卖:{rec.get('sell_price', 0)}G，界面显示为 --）",
                    })
                elif trade["can_buy"] and price == 0 and power >= 80:
                    anomalies.append({
                        "severity": "中",
                        "file": jp.name,
                        "id": rid,
                        "name": name,
                        "issue": f"可购买但零买价高属性神兵（总属性 {power}）",
                    })
                elif trade["can_buy"] and price > 0 and price < 100 and power >= 60:
                    anomalies.append({
                        "severity": "低",
                        "file": jp.name,
                        "id": rid,
                        "name": name,
                        "issue": f"低价高属性（{price}G / 总属性 {power}）",
                    })

    return {
        "scanned": scanned_count,
        "anomalies": anomalies,
    }


def export_html_codex(project_root: Path, out_path: Path) -> Path:
    """导出精选装备与常规怪物线下 HTML 图鉴卡至 local/dev_data_studio/exports/。"""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    equip_rows: List[Dict[str, Any]] = []
    eq_file = project_root / "json" / "equipment" / "equipment.json"
    if eq_file.exists():
        equip_rows = _extract_records(json.loads(eq_file.read_text(encoding="utf-8")))[:60]

    cards = []
    for eq in equip_rows:
        atk, defn, _mag = record_stats(eq)
        cards.append(
            f"<div class='card'><b>{html.escape(str(eq.get('name', eq.get('id', ''))))}</b>"
            f"<span>攻+{atk} 防+{defn} "
            f"价格:{int(eq.get('price', 0) or 0)}G</span></div>"
        )
    doc = (
        "<!doctype html><meta charset='utf-8'><title>罪终幻想之太阳的毁灭 · 线下图鉴卡</title>"
        "<style>body{background:#0f141e;color:#e6edf3;font-family:sans-serif;padding:24px}"
        ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}"
        ".card{background:#182030;border:1px solid #3b4b63;border-radius:8px;padding:12px;display:flex;flex-direction:column;gap:6px}</style>"
        f"<h1>罪终幻想之太阳的毁灭 · 神兵图鉴预览（共 {len(cards)} 件）</h1><div class='grid'>{''.join(cards)}</div>"
    )
    out_path.write_text(doc, encoding="utf-8")
    return out_path


class EconomyAnalyzerWidget(QWidget):
    """DevDataStudio 经济异常分析与导出面板。"""

    def __init__(self, store: Any, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.store = store
        self._loaded = False
        self._anomalies: List[Dict[str, Any]] = []
        self._build_ui()

    def _build_ui(self) -> None:
        lay = QVBoxLayout(self)
        lay.setContentsMargins(8, 8, 8, 8)
        lay.setSpacing(8)

        bar = QHBoxLayout()
        self.btn_scan = QPushButton("🔍 重新核查经济平衡")
        self.btn_csv = QPushButton("📊 导出异常 CSV")
        self.btn_html = QPushButton("🃏 导出 HTML 图鉴卡")
        self.btn_encyclopedia = QPushButton("📚 导出全量离线百科 HTML")
        self.status_lbl = QLabel("点击核查经济数据...")
        bar.addWidget(self.btn_scan)
        bar.addWidget(self.btn_csv)
        bar.addWidget(self.btn_html)
        bar.addWidget(self.btn_encyclopedia)
        bar.addWidget(self.status_lbl, 1)
        lay.addLayout(bar)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["严重度", "来源文件", "ID", "名称", "问题描述"])
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        lay.addWidget(self.table, 1)

        self.btn_scan.clicked.connect(self.refresh)
        self.btn_csv.clicked.connect(self._export_csv)
        self.btn_html.clicked.connect(self._export_html)
        self.btn_encyclopedia.clicked.connect(self._export_full_encyclopedia)

    def ensure_loaded(self) -> None:
        if not self._loaded:
            self.refresh()

    def refresh(self) -> None:
        self._loaded = True
        res = scan_economy_anomalies(self.store.project_root, store=self.store)
        self._anomalies = res["anomalies"]
        self.status_lbl.setText(f"已扫描 {res['scanned']} 条装备/道具 | 发现 {len(self._anomalies)} 项经济提示")
        self.table.setRowCount(len(self._anomalies))
        for i, row in enumerate(self._anomalies):
            it0 = QTableWidgetItem(row["severity"])
            if row["severity"] == "高":
                it0.setForeground(QColor("#f87171"))
            elif row["severity"] == "中":
                it0.setForeground(QColor("#fbbf24"))
            for col, val in enumerate((row["severity"], row["file"], row["id"], row["name"], row["issue"])):
                item = it0 if col == 0 else QTableWidgetItem(str(val))
                self.table.setItem(i, col, item)

    def _export_csv(self) -> None:
        exp_dir = self.store.project_root / "local" / "dev_data_studio" / "exports"
        exp_dir.mkdir(parents=True, exist_ok=True)
        out = exp_dir / "economy_anomalies.csv"
        with out.open("w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["严重度", "来源文件", "ID", "名称", "问题描述"])
            for r in self._anomalies:
                w.writerow([r["severity"], r["file"], r["id"], r["name"], r["issue"]])
        self.status_lbl.setText(f"已导出 CSV: {out}")

    def _export_html(self) -> None:
        out = self.store.project_root / "local" / "dev_data_studio" / "exports" / "codex_preview.html"
        export_html_codex(self.store.project_root, out)
        self.status_lbl.setText(f"已导出 HTML 图鉴卡: {out}")

    def _export_full_encyclopedia(self) -> None:
        import sys
        tools_dir = str(self.store.project_root / "tools")
        if tools_dir not in sys.path:
            sys.path.insert(0, tools_dir)
        import export_offline_encyclopedia_html as enc
        out = self.store.project_root / "local" / "dev_data_studio" / "exports" / "eclipse_of_the_sun_encyclopedia.html"
        res = enc.export_encyclopedia(self.store.project_root, out)
        c = res["counts"]
        self.status_lbl.setText(
            f"已导出全量离线百科 HTML（怪物 {c['monsters']} / 职业 {c['jobs']} / 主角 {c['heroes']} / 装备道具 {c['gear']} / 法术 {c['magic']}）: {out}"
        )
