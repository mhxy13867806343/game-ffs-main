#!/usr/bin/env python3
"""Packages DevDataStudio into a standalone macOS .app bundle and .dmg disk image."""

from __future__ import annotations

import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> int:
    studio_dir = Path(__file__).resolve().parent
    out_env = os.environ.get("DEV_DATA_STUDIO_OUT", "").strip()
    if out_env:
        dist_dir = Path(out_env).expanduser().resolve()
    elif len(studio_dir.parents) > 1 and (studio_dir.parents[1] / "project.godot").is_file():
        dist_dir = studio_dir.parents[1] / "exports" / "dev-data-studio-mac"
    else:
        dist_dir = studio_dir / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)

    app_path = dist_dir / "DevDataStudio.app"
    dmg_path = dist_dir / "DevDataStudio-macOS-arm64.dmg"

    if app_path.exists():
        shutil.rmtree(app_path)
    if dmg_path.exists():
        dmg_path.unlink()

    python_exe = sys.executable

    with tempfile.TemporaryDirectory(prefix="dev_data_studio_build_") as tmp:
        tmp_path = Path(tmp)
        work_path = tmp_path / "work"
        spec_path = tmp_path / "spec"

        hidden_imports = [
            "PyQt5.sip",
            "openpyxl",
            "PIL",
            "PIL.Image",
            "PIL.ImageDraw",
            "sqlite3",
        ]
        for py_file in sorted(studio_dir.glob("*.py")):
            if py_file.stem not in ("build_mac", "self_test", "main"):
                hidden_imports.append(py_file.stem)

        cmd = [
            python_exe,
            "-m",
            "PyInstaller",
            "--noconfirm",
            "--clean",
            "--windowed",
            "--onedir",
            "--name",
            "DevDataStudio",
            "--distpath",
            str(dist_dir),
            "--workpath",
            str(work_path),
            "--specpath",
            str(spec_path),
            "--paths",
            str(studio_dir),
        ]
        for mod in hidden_imports:
            cmd.extend(["--hidden-import", mod])
        cmd.extend([
            "--osx-bundle-identifier",
            "com.godot2dturnbased.devdatastudio",
            str(studio_dir / "main.py"),
        ])
        print("Running PyInstaller...")
        subprocess.run(cmd, check=True)

        # Remove PyInstaller's raw onedir folder if created alongside .app
        raw_dir = dist_dir / "DevDataStudio"
        if raw_dir.is_dir():
            shutil.rmtree(raw_dir)

        if not app_path.is_dir():
            raise RuntimeError(f"Expected .app not found at {app_path}")

        # Update Info.plist metadata
        plist_path = app_path / "Contents" / "Info.plist"
        with open(plist_path, "rb") as f:
            plist = plistlib.load(f)
        plist["NSHighResolutionCapable"] = True
        plist["CFBundleDisplayName"] = "开发期数据工坊"
        plist["CFBundleShortVersionString"] = "1.0.0"
        plist["CFBundleVersion"] = "1.0.0"
        with open(plist_path, "wb") as f:
            plistlib.dump(plist, f)

        # Ad-hoc codesign so macOS launches cleanly
        print("Signing DevDataStudio.app (ad-hoc)...")
        subprocess.run(["codesign", "--force", "--deep", "--sign", "-", str(app_path)], check=True)
        subprocess.run(["codesign", "--verify", "--deep", "--strict", str(app_path)], check=True)

        # Build compressed DMG with /Applications symlink
        print("Creating DMG...")
        dmg_stage = tmp_path / "dmg_stage"
        dmg_stage.mkdir()
        shutil.copytree(app_path, dmg_stage / "DevDataStudio.app", symlinks=True)
        os.symlink("/Applications", dmg_stage / "Applications")

        subprocess.run(
            [
                "hdiutil",
                "create",
                "-volname",
                "DevDataStudio",
                "-srcfolder",
                str(dmg_stage),
                "-ov",
                "-format",
                "UDZO",
                str(dmg_path),
            ],
            check=True,
        )
        subprocess.run(["hdiutil", "verify", str(dmg_path)], check=True)

    print(f"Done!\n  App: {app_path}\n  DMG: {dmg_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
