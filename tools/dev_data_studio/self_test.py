#!/usr/bin/env python3
"""Standalone comprehensive self-test suite for DevDataStudio."""

from __future__ import annotations

import json
import os
import py_compile
import subprocess
import sys
import tempfile
from pathlib import Path

STUDIO_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = STUDIO_DIR.parents[1]
if str(STUDIO_DIR) not in sys.path:
    sys.path.insert(0, str(STUDIO_DIR))


def main() -> int:
    os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

    # 1. Compile check
    py_files = sorted(STUDIO_DIR.glob("*.py"))
    for pf in py_files:
        py_compile.compile(str(pf), doraise=True)
    print(f"[1/4] PY_COMPILE_OK ({len(py_files)} files)")

    # 2. Pure logic unit checks
    from balance_sandbox import calc_combat_preview
    from contact_sheet_exporter import generate_contact_sheet
    from data_store import DataStore
    from dev_bridge import check_git_isolation
    from dialogue_script_studio import analyze_dialogue_line
    from health_validator import auto_fix_safe_issues
    from patch_changelog_diff import compute_semantic_changes
    from sqlite_inspector import is_safe_readonly_sql
    from trilingual_po_studio import check_po_row

    assert analyze_dialogue_line("正常短句。")[0] == "ok"
    assert analyze_dialogue_line("「未闭合")[0] == "syntax"
    assert check_po_row("k", "你好 %s", "Hello %s", "こんにちは %s")[0] == "ok"
    assert check_po_row("k", "你好 %s", "Hello", "こんにちは %s")[0] == "mismatch"
    assert is_safe_readonly_sql("SELECT * FROM character_base")[0] is True
    assert is_safe_readonly_sql("DROP TABLE character_base")[0] is False
    assert len(compute_semantic_changes("a.json", [{"id": 1, "price": 10}], [{"id": 1, "price": 20}])) == 1
    assert calc_combat_preview(
        player_lvl=10, player_hp=300, player_atk=50, player_matk=40, player_def=20,
        mon_hp=120, mon_atk=30, mon_matk=20, mon_def=10, mon_mdef=10, mon_exp=25, mon_gold=15,
    )["ttk"] >= 1

    with tempfile.TemporaryDirectory() as td:
        troot = Path(td)
        (troot / "project.godot").write_text('[application]\nconfig/name="test"\n', "utf-8")
        (troot / "json" / "equipment").mkdir(parents=True)
        (troot / "json" / "equipment" / "equipment.json").write_text(
            json.dumps([{"id": 1, "name": "test", "price": 100, "sell_price": 400, "status": {"hp": 50, "max_hp": 30}}]),
            "utf-8",
        )
        cnt, files = auto_fix_safe_issues(DataStore(troot))
        assert cnt == 2 and files == ["equipment/equipment.json"]
        if (PROJECT_ROOT / "assets/material/magic/fira").is_dir():
            c_cnt, c_out = generate_contact_sheet(PROJECT_ROOT / "assets/material/magic/fira", troot / "cs.png", cols=3, cell_size=48)
            assert c_cnt > 0 and c_out.is_file()

    iso = check_git_isolation(PROJECT_ROOT)
    assert iso["ok"] and not iso["staged_forbidden"], f"Git isolation violation: {iso}"
    print("[2/4] UNIT_AND_ISOLATION_OK")

    # 3. Offscreen GUI full-nav traversal
    from PyQt5.QtWidgets import QApplication
    from main import MainWindow

    app = QApplication([])
    store = DataStore(PROJECT_ROOT)
    win = MainWindow(store)
    for idx in range(win.cat_list.count()):
        win.cat_list.setCurrentRow(idx)
    win.open_file("equipment/equipment.json")
    win.open_file("item/item.json")
    win.nav_back()
    assert win._cur_rel == "equipment/equipment.json"
    win.nav_forward()
    assert win._cur_rel == "item/item.json"
    print(f"[3/4] OFFSCREEN_GUI_OK (nav_count={win.cat_list.count()})")

    # 4. Headless CLI audit check
    proc = subprocess.run(
        [sys.executable, str(STUDIO_DIR / "main.py"), "--project", str(PROJECT_ROOT), "--audit-cli"],
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    assert "AUDIT_CLI_SUMMARY:" in proc.stdout
    print("[4/4] CLI_AUDIT_OK")
    print("ALL_DEV_DATA_STUDIO_SELF_TESTS_PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
