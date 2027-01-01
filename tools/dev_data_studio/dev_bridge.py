#!/usr/bin/env python3
"""Godot debug launcher, dev command bridge, Git isolation monitor, and macOS packager."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from PyQt5.QtCore import QThread, pyqtSignal
from PyQt5.QtGui import QFont
from PyQt5.QtWidgets import (
    QDialog,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QVBoxLayout,
)

from data_store import atomic_write_json


FORBIDDEN_PREFIXES: Tuple[str, ...] = (
    "tools/dev_data_studio",
    "exports/dev-data-studio-mac",
    "local/dev_data_studio",
    "gdscripts/systems/dev_data_hot_reload.gd",
    "gdscripts/core/utils/data_loader.gd",
    "gdscripts/autoload/game_state.gd",
)


def is_forbidden_git_path(rel_path: str) -> bool:
    norm = rel_path.strip().replace("\\", "/")
    return any(norm == p or norm.startswith(p + "/") for p in FORBIDDEN_PREFIXES)


def check_git_isolation(project_root: Path) -> Dict[str, Any]:
    try:
        cached = subprocess.run(
            ["git", "-C", str(project_root), "diff", "--cached", "--name-only"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        status = subprocess.run(
            ["git", "-C", str(project_root), "status", "--porcelain"],
            capture_output=True,
            text=True,
            timeout=5,
        )
        staged_list = [line.strip() for line in (cached.stdout or "").splitlines() if line.strip()]
        staged_forbidden = [p for p in staged_list if is_forbidden_git_path(p)]
        local_only: List[str] = []
        for line in (status.stdout or "").splitlines():
            if len(line) >= 4:
                path_part = line[3:].strip().split(" -> ")[-1]
                if is_forbidden_git_path(path_part):
                    local_only.append(line.strip())
        return {
            "ok": len(staged_forbidden) == 0,
            "staged_forbidden": staged_forbidden,
            "local_only": local_only,
            "error": "",
        }
    except Exception as e:
        return {"ok": True, "staged_forbidden": [], "local_only": [], "error": str(e)}


def unstage_forbidden_files(project_root: Path, files: Sequence[str]) -> bool:
    if not files:
        return True
    try:
        subprocess.run(
            ["git", "-C", str(project_root), "reset", "HEAD", "--", *files],
            capture_output=True,
            text=True,
            timeout=8,
            check=True,
        )
        return True
    except Exception:
        return False


def find_godot_binary() -> Optional[str]:
    env_bin = os.environ.get("GODOT_BIN", "").strip()
    if env_bin and Path(env_bin).is_file():
        return env_bin
    mac_bin = Path("/Applications/Godot.app/Contents/MacOS/Godot")
    if mac_bin.is_file():
        return str(mac_bin)
    found = shutil.which("godot")
    return found


def launch_godot_project(project_root: Path) -> Tuple[bool, str]:
    godot_bin = find_godot_binary()
    if not godot_bin:
        return False, "未找到 Godot 可执行文件（/Applications/Godot.app/Contents/MacOS/Godot）"
    try:
        subprocess.Popen([godot_bin, "--path", str(project_root)], cwd=str(project_root))
        return True, f"已启动 Godot 调试客户端：{godot_bin}"
    except Exception as e:
        return False, f"启动失败：{e}"


def send_dev_command(project_root: Path, action: str, payload: Optional[Dict[str, Any]] = None) -> Path:
    cmd_path = project_root / "local" / "dev_data_studio" / "command.json"
    atomic_write_json(
        cmd_path,
        {
            "id": int(time.time() * 1000),
            "action": action,
            "payload": payload or {},
        },
    )
    return cmd_path


class GitIsolationDialog(QDialog):
    """Displays DevDataStudio Git isolation status and allows one-click unstaging."""

    def __init__(self, project_root: Path, parent=None) -> None:
        super().__init__(parent)
        self._root = project_root
        self.setWindowTitle("🛡 DevDataStudio Git 隔离监控")
        self.resize(680, 420)

        root = QVBoxLayout(self)
        self.summary_lbl = QLabel()
        root.addWidget(self.summary_lbl)

        self.list_widget = QListWidget()
        root.addWidget(self.list_widget, 1)

        btns = QHBoxLayout()
        self.btn_unstage = QPushButton("🧹 一键撤出暂存区 (git reset HEAD)")
        self.btn_refresh = QPushButton("🔄 刷新状态")
        self.btn_close = QPushButton("关闭")
        btns.addWidget(self.btn_unstage)
        btns.addWidget(self.btn_refresh)
        btns.addStretch()
        btns.addWidget(self.btn_close)
        root.addLayout(btns)

        self.btn_refresh.clicked.connect(self.refresh)
        self.btn_unstage.clicked.connect(self._unstage)
        self.btn_close.clicked.connect(self.accept)
        self.refresh()

    def refresh(self) -> None:
        res = check_git_isolation(self._root)
        self._staged = res["staged_forbidden"]
        self.list_widget.clear()
        if self._staged:
            self.summary_lbl.setText(f"🚨 警告：发现 {len(self._staged)} 个 DevDataStudio 相关文件被加入了 Git 暂存区！")
            for p in self._staged:
                self.list_widget.addItem(f"[STAGED 危险] {p}")
        else:
            self.summary_lbl.setText(f"✅ 隔离安全：暂存区未包含任何 DevDataStudio 文件（本地仅留存 {len(res['local_only'])} 项）")
        for line in res["local_only"]:
            self.list_widget.addItem(f"[本地保留] {line}")
        self.btn_unstage.setEnabled(bool(self._staged))

    def _unstage(self) -> None:
        if unstage_forbidden_files(self._root, self._staged):
            QMessageBox.information(self, "完成", "已将 DevDataStudio 相关文件安全撤出暂存区。")
            self.refresh()


class _BuildMacThread(QThread):
    line_emitted = pyqtSignal(str)
    done_emitted = pyqtSignal(int)

    def __init__(self, script_path: Path, extra_env: Optional[Dict[str, str]] = None) -> None:
        super().__init__()
        self._script = script_path
        self._extra_env = extra_env or {}

    def run(self) -> None:
        py_exe = shutil.which("python3") or "python3"
        env = dict(os.environ)
        env.update(self._extra_env)
        try:
            proc = subprocess.Popen(
                [py_exe, str(self._script)],
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1,
                env=env,
            )
            if proc.stdout is not None:
                for line in proc.stdout:
                    self.line_emitted.emit(line.rstrip("\n"))
            self.done_emitted.emit(proc.wait())
        except Exception as e:
            self.line_emitted.emit(f"ERROR: {e}")
            self.done_emitted.emit(1)


class BuildMacDialog(QDialog):
    """One-click macOS .app + .dmg packager UI."""

    def __init__(self, project_root: Path, parent=None) -> None:
        super().__init__(parent)
        self._root = project_root
        self._thread: Optional[_BuildMacThread] = None
        self.setWindowTitle("📦 一键打包 DevDataStudio.app / DMG")
        self.resize(740, 480)

        root = QVBoxLayout(self)
        self.info_lbl = QLabel("将调用 build_mac.py 重新打包独立 macOS 应用到 exports/dev-data-studio-mac/")
        root.addWidget(self.info_lbl)

        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        self.log_view.setFont(QFont("Menlo", 11))
        root.addWidget(self.log_view, 1)

        btns = QHBoxLayout()
        self.btn_start = QPushButton("🚀 开始打包")
        self.btn_open_dir = QPushButton("📂 在访达中打开导出目录")
        self.btn_close = QPushButton("关闭")
        btns.addWidget(self.btn_start)
        btns.addWidget(self.btn_open_dir)
        btns.addStretch()
        btns.addWidget(self.btn_close)
        root.addLayout(btns)

        self.btn_start.clicked.connect(self._start)
        self.btn_open_dir.clicked.connect(self._open_export_dir)
        self.btn_close.clicked.connect(self.accept)

    def _start(self) -> None:
        script = Path(__file__).resolve().parent / "build_mac.py"
        if not script.is_file():
            self.log_view.setPlainText(f"未找到打包脚本：{script}")
            return
        self.btn_start.setEnabled(False)
        self.log_view.setPlainText("正在启动 PyInstaller 打包流程，请稍候...\n")
        self._thread = _BuildMacThread(script)
        self._thread.line_emitted.connect(self.log_view.appendPlainText)
        self._thread.done_emitted.connect(self._on_done)
        self._thread.start()

    def _on_done(self, code: int) -> None:
        self.btn_start.setEnabled(True)
        if code == 0:
            self.log_view.appendPlainText("\n✅ 打包完成！可在 exports/dev-data-studio-mac/ 查看 DevDataStudio.app 与 DMG。")
        else:
            self.log_view.appendPlainText(f"\n❌ 打包失败（退出码 {code}）。")

    def _open_export_dir(self) -> None:
        out_dir = self._root / "exports" / "dev-data-studio-mac"
        out_dir.mkdir(parents=True, exist_ok=True)
        subprocess.Popen(["open", str(out_dir)])


class SelfTestDialog(QDialog):
    """Runs tools/dev_data_studio/self_test.py in a background thread with live log."""

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self._thread: Optional[_BuildMacThread] = None
        self.setWindowTitle("🧪 工坊全量自检 (self_test.py)")
        self.resize(700, 440)

        root = QVBoxLayout(self)
        root.addWidget(QLabel("一键运行 compile + 单元测试 + 离屏全视图巡检 + 无头 CLI 自检："))
        self.log_view = QPlainTextEdit()
        self.log_view.setReadOnly(True)
        self.log_view.setFont(QFont("Menlo", 11))
        root.addWidget(self.log_view, 1)

        btns = QHBoxLayout()
        self.btn_run = QPushButton("▶ 开始自检")
        self.btn_close = QPushButton("关闭")
        btns.addWidget(self.btn_run)
        btns.addStretch()
        btns.addWidget(self.btn_close)
        root.addLayout(btns)

        self.btn_run.clicked.connect(self._start)
        self.btn_close.clicked.connect(self.accept)

    def _start(self) -> None:
        script = Path(__file__).resolve().parent / "self_test.py"
        if not script.is_file():
            self.log_view.setPlainText(f"未找到自检脚本：{script}")
            return
        self.btn_run.setEnabled(False)
        self.log_view.setPlainText("正在运行 DevDataStudio 全量自检，请稍候...\n")
        self._thread = _BuildMacThread(script, extra_env={"QT_QPA_PLATFORM": "offscreen"})
        self._thread.line_emitted.connect(self.log_view.appendPlainText)
        self._thread.done_emitted.connect(self._on_done)
        self._thread.start()

    def _on_done(self, code: int) -> None:
        self.btn_run.setEnabled(True)
        self.log_view.appendPlainText("\n✅ 全部自检通过！" if code == 0 else f"\n❌ 自检失败（退出码 {code}）")
