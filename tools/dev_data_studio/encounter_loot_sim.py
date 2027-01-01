#!/usr/bin/env python3
"""Monte Carlo encounter & loot drop simulator across habitats, DB encounters, and monsters."""

from __future__ import annotations

import random
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QComboBox,
    QDoubleSpinBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from balance_sandbox import compute_habitat_stat_profile, load_habitat_curve
from data_store import DataStore, PARTY_DB_REL


def _parse_drop_prob(raw_rate: Any) -> Tuple[float, float]:
    """Returns (probability in [0, 1], base_percent in [0, 100])."""
    if raw_rate is None or isinstance(raw_rate, bool):
        return 0.0, 0.0
    if isinstance(raw_rate, int):
        pct = max(0.0, min(100.0, float(raw_rate)))
        return pct / 100.0, pct
    val = float(raw_rate)
    if val <= 0.0:
        return 0.0, 0.0
    if val <= 1.0:
        return val, val * 100.0
    pct = min(100.0, val)
    return pct / 100.0, pct


def simulate_pool(
    entries: List[Dict[str, Any]],
    *,
    trials: int = 1000,
    min_n: int = 1,
    max_n: int = 3,
    drop_mult: float = 1.0,
    seed: Optional[int] = None,
) -> Dict[str, Any]:
    """Runs Monte Carlo encounter & drop simulation and returns aggregated stats."""
    weights = [max(1, int(e.get("weight", 1))) for e in entries]
    rng = random.Random(seed)

    total_exp = 0
    total_gold = 0
    total_ap = 0
    total_foes = 0
    mon_counts: Dict[str, int] = {}
    drop_counts: Dict[str, int] = {}
    drop_eligible_foes: Dict[str, int] = {}
    drop_base_rates: Dict[str, float] = {}

    for _ in range(trials):
        n_foes = rng.randint(min_n, max_n)
        picked = rng.choices(entries, weights=weights, k=n_foes)
        total_foes += n_foes
        for m in picked:
            mid = m["id"]
            mon_counts[mid] = mon_counts.get(mid, 0) + 1
            total_exp += int(m.get("exp", 0))
            total_gold += int(m.get("gold", 0))
            total_ap += int(m.get("ap", 0))
            for d in m.get("drops", []):
                if isinstance(d, dict):
                    did = str(d.get("item_id") or d.get("equipment_id") or d.get("id") or "未知物品")
                    raw_r = d["rate"] if "rate" in d else (d["chance"] if "chance" in d else 20)
                    base_prob, base_pct = _parse_drop_prob(raw_r)
                    prob = min(1.0, max(0.0, base_prob * drop_mult))
                    drop_base_rates[did] = base_pct
                    drop_eligible_foes[did] = drop_eligible_foes.get(did, 0) + 1
                    if prob > 0.0 and rng.random() < prob:
                        drop_counts[did] = drop_counts.get(did, 0) + int(d.get("count") or 1)
                elif isinstance(d, str) and d.strip():
                    drop_base_rates[d] = 25.0
                    drop_eligible_foes[d] = drop_eligible_foes.get(d, 0) + 1
                    if rng.random() < min(1.0, 0.25 * drop_mult):
                        drop_counts[d] = drop_counts.get(d, 0) + 1

    return {
        "trials": trials,
        "total_foes": total_foes,
        "total_exp": total_exp,
        "total_gold": total_gold,
        "total_ap": total_ap,
        "mon_counts": mon_counts,
        "drop_counts": drop_counts,
        "drop_eligible_foes": drop_eligible_foes,
        "drop_base_rates": drop_base_rates,
    }


class EncounterLootSimWidget(QWidget):
    """Simulates N battles on an encounter/habitat pool and aggregates EXP, Gold, and Loot."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._pools: List[Dict[str, Any]] = []

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.btn_reload = QPushButton("🔄 加载遇敌池")
        self.pool_combo = QComboBox()
        self.sp_trials = QSpinBox()
        self.sp_trials.setRange(10, 100000)
        self.sp_trials.setSingleStep(500)
        self.sp_trials.setValue(1000)
        self.sp_drop_mult = QDoubleSpinBox()
        self.sp_drop_mult.setRange(0.1, 10.0)
        self.sp_drop_mult.setSingleStep(0.5)
        self.sp_drop_mult.setValue(1.0)
        self.btn_run = QPushButton("🎲 运行蒙特卡洛模拟")

        bar.addWidget(self.btn_reload)
        bar.addWidget(QLabel("遇敌池:"))
        bar.addWidget(self.pool_combo, 1)
        bar.addWidget(QLabel("模拟场次:"))
        bar.addWidget(self.sp_trials)
        bar.addWidget(QLabel("掉率倍率:"))
        bar.addWidget(self.sp_drop_mult)
        bar.addWidget(self.btn_run)
        root.addLayout(bar)

        self.kpi_box = QPlainTextEdit()
        self.kpi_box.setReadOnly(True)
        self.kpi_box.setFont(QFont("Menlo", 12))
        self.kpi_box.setMaximumHeight(92)
        root.addWidget(self.kpi_box)

        split = QSplitter(Qt.Horizontal)
        self.mon_table = QTableWidget(0, 5)
        self.mon_table.setHorizontalHeaderLabels(["怪物名称", "ID", "等级", "遇敌次数", "占比 %"])
        self.mon_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.mon_table.setEditTriggers(QTableWidget.NoEditTriggers)

        self.drop_table = QTableWidget(0, 4)
        self.drop_table.setHorizontalHeaderLabels(["掉落/偷窃物", "掉落次数", "实测掉率 %", "理论基础率 %"])
        self.drop_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.drop_table.setEditTriggers(QTableWidget.NoEditTriggers)

        split.addWidget(self.mon_table)
        split.addWidget(self.drop_table)
        split.setSizes([540, 420])
        root.addWidget(split, 1)

        self.btn_reload.clicked.connect(self.reload_pools)
        self.btn_run.clicked.connect(self.run_simulation)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._pools = []

    def ensure_loaded(self) -> None:
        if not self._pools:
            self.reload_pools()

    def reload_pools(self) -> None:
        self._pools = []
        curve = load_habitat_curve(self._store)

        # 1. Habitat pools (one pool per habitat file)
        for rel in sorted(self._store._all_json_rel_paths()):
            if not rel.startswith("maps/habitats/habitat_"):
                continue
            try:
                data, _ = self._store.read_effective(rel)
            except Exception:
                continue
            entries: List[Dict[str, Any]] = []
            for page in data.get("pages", []) if isinstance(data, dict) else []:
                for r in page.get("enemies", []) if isinstance(page, dict) else []:
                    if not isinstance(r, dict):
                        continue
                    prof = compute_habitat_stat_profile(r, curve)
                    tier = int(r.get("tier", 0))
                    weight = max(5, 100 - tier * 20)
                    entries.append({
                        "id": str(r.get("id", "")),
                        "name": str(r.get("name", "")),
                        "level": int(prof["status"]["level"]),
                        "exp": int(prof["reward"]["exp"]),
                        "gold": int(prof["reward"]["gold"]),
                        "ap": int(prof["reward"]["ap"]),
                        "weight": weight,
                        "drops": r.get("drops", []) if isinstance(r.get("drops"), list) else [],
                    })
            if entries:
                self._pools.append({
                    "label": f"[万象栖息地] {Path(rel).stem} ({len(entries)} 种怪)",
                    "entries": entries,
                    "min_n": 1,
                    "max_n": 3,
                })

        # 2. DB encounter pools (join monster & character_base for real stats/rewards)
        db_path = self._store.project_root / PARTY_DB_REL
        if db_path.is_file():
            try:
                con = sqlite3.connect(str(db_path))
                drops_by_m: Dict[str, List[Dict[str, Any]]] = {}
                for mid, iid, qty, rate in con.execute("SELECT monster_id, item_id, count, rate FROM monster_drop"):
                    drops_by_m.setdefault(str(mid), []).append({"item_id": str(iid), "count": int(qty or 1), "rate": rate if rate is not None else 0})
                mon_meta_db: Dict[str, Dict[str, Any]] = {}
                for mid, exp, gold, ap in con.execute("SELECT id, reward_exp, reward_gold, reward_ap FROM monster"):
                    mon_meta_db[str(mid)] = {"exp": int(exp or 0), "gold": int(gold or 0), "ap": int(ap or 0)}
                for cid, cname, clv in con.execute("SELECT id, name, level FROM character_base"):
                    if str(cid) in mon_meta_db:
                        mon_meta_db[str(cid)]["name"] = str(cname or cid)
                        mon_meta_db[str(cid)]["level"] = int(clv or 1)
                enc_rows = con.execute("SELECT id, map_id, zone_id FROM encounter").fetchall()
                for eid, map_id, zone_id in enc_rows:
                    em_rows = con.execute(
                        "SELECT monster_id, count, rate FROM encounter_monster WHERE encounter_id = ?",
                        (eid,),
                    ).fetchall()
                    entries = []
                    total_cnt = 0
                    for mid, cnt, rate in em_rows:
                        meta = mon_meta_db.get(str(mid), {})
                        c_int = max(1, int(cnt or 1))
                        total_cnt = max(total_cnt, c_int)
                        entries.append({
                            "id": str(mid),
                            "name": str(meta.get("name", mid)),
                            "level": int(meta.get("level", 1)),
                            "exp": int(meta.get("exp", 0)),
                            "gold": int(meta.get("gold", 0)),
                            "ap": int(meta.get("ap", 1)),
                            "weight": max(1, int(rate if rate is not None else 50)),
                            "drops": drops_by_m.get(str(mid), []),
                        })
                    if entries:
                        self._pools.append({
                            "label": f"[DB遇敌] {eid} ({map_id}/{zone_id})",
                            "entries": entries,
                            "min_n": 1,
                            "max_n": max(1, total_cnt),
                        })
                con.close()
            except Exception:
                pass

        # 3. Monster JSON pool
        reg_entries: List[Dict[str, Any]] = []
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
                    if not isinstance(r, dict) or not r.get("name"):
                        continue
                    st = r.get("status", {}) if isinstance(r.get("status"), dict) else {}
                    rw = r.get("reward", {}) if isinstance(r.get("reward"), dict) else {}
                    drops = r.get("drops") if isinstance(r.get("drops"), list) else (r.get("drop_items") if isinstance(r.get("drop_items"), list) else [])
                    reg_entries.append({
                        "id": str(r.get("id", "")),
                        "name": str(r.get("name", "")),
                        "level": int(st.get("level") or r.get("level") or 1),
                        "exp": int(rw.get("exp") or 0),
                        "gold": int(rw.get("gold") or 0),
                        "ap": int(rw.get("ap") or 1),
                        "weight": 50,
                        "drops": drops,
                    })
        if reg_entries:
            self._pools.append({
                "label": f"[常规与主线怪物全池] ({len(reg_entries)} 种怪)",
                "entries": reg_entries,
                "min_n": 1,
                "max_n": 2,
            })

        self.pool_combo.clear()
        for idx, p in enumerate(self._pools):
            self.pool_combo.addItem(p["label"], idx)
        if self._pools:
            self.run_simulation()

    def run_simulation(self) -> None:
        idx = self.pool_combo.currentData()
        if not isinstance(idx, int) or idx < 0 or idx >= len(self._pools):
            return
        pool = self._pools[idx]
        entries: List[Dict[str, Any]] = pool["entries"]
        if not entries:
            return

        trials = self.sp_trials.value()
        drop_mult = self.sp_drop_mult.value()
        sim = simulate_pool(
            entries,
            trials=trials,
            min_n=pool["min_n"],
            max_n=pool["max_n"],
            drop_mult=drop_mult,
            seed=None,
        )
        total_foes = sim["total_foes"]
        total_exp = sim["total_exp"]
        total_gold = sim["total_gold"]
        total_ap = sim["total_ap"]
        mon_counts = sim["mon_counts"]
        drop_counts = sim["drop_counts"]
        drop_eligible = sim["drop_eligible_foes"]
        drop_base_rates = sim["drop_base_rates"]
        mon_meta: Dict[str, Dict[str, Any]] = {e["id"]: e for e in entries}

        self.kpi_box.setPlainText(
            f"模拟总场次：{trials} 场  |  累计遭遇敌人数：{total_foes} 只（场均 {total_foes / trials:.2f} 只）\n"
            f"累计 EXP：{total_exp}（场均 {total_exp / trials:.1f}）  |  累计金币：{total_gold} G（场均 {total_gold / trials:.1f} G）  |  累计 AP：{total_ap}"
        )

        sorted_mons = sorted(mon_counts.items(), key=lambda x: x[1], reverse=True)
        self.mon_table.setRowCount(min(150, len(sorted_mons)))
        for r_idx, (mid, cnt) in enumerate(sorted_mons[:150]):
            m = mon_meta.get(mid, {})
            vals = (str(m.get("name", mid)), mid, str(m.get("level", 1)), str(cnt), f"{cnt / total_foes * 100.0:.2f}%")
            for c, val in enumerate(vals):
                self.mon_table.setItem(r_idx, c, QTableWidgetItem(val))

        sorted_drops = sorted(drop_base_rates.keys(), key=lambda k: drop_counts.get(k, 0), reverse=True)
        self.drop_table.setRowCount(len(sorted_drops))
        for r_idx, did in enumerate(sorted_drops):
            cnt = drop_counts.get(did, 0)
            denom = max(1, drop_eligible.get(did, total_foes))
            vals = (did, str(cnt), f"{cnt / denom * 100.0:.2f}%", f"{drop_base_rates[did]:.1f}%")
            for c, val in enumerate(vals):
                self.drop_table.setItem(r_idx, c, QTableWidgetItem(val))
