#!/usr/bin/env python3
"""Magic VFX frame-sequence player and audio SFX/BGM previewer."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)


def _nat_key(p: Path) -> List[Any]:
    return [int(tok) if tok.isdigit() else tok.lower() for tok in re.split(r"(\d+)", p.name)]


def find_magic_frames(project_root: Optional[Path], record: Dict[str, Any]) -> List[Path]:
    """Finds ordered PNG sprite frames for a magic/skill record."""
    if project_root is None or not isinstance(record, dict):
        return []
    anim = record.get("animation")
    candidates: List[Path] = []
    if isinstance(anim, str) and anim.startswith("res://"):
        anim_path = project_root / anim[len("res://"):]
        if anim_path.parent.is_dir():
            candidates.append(anim_path.parent)
    rid = str(record.get("id") or "").strip()
    if rid:
        candidates.append(project_root / "assets" / "material" / "magic" / rid)
        if rid.startswith("mirage_"):
            candidates.append(project_root / "assets" / "material" / "magic" / rid[len("mirage_"):])

    for folder in candidates:
        if folder.is_dir():
            frames = sorted((p for p in folder.glob("*.png") if p.is_file()), key=_nat_key)
            if frames:
                return frames
    return []


class AudioPreviewPlayer:
    """Single-stream non-overlapping macOS audio previewer (afplay / ffplay)."""

    _proc: Optional[subprocess.Popen] = None

    @classmethod
    def stop(cls) -> None:
        if cls._proc is not None and cls._proc.poll() is None:
            try:
                cls._proc.terminate()
            except Exception:
                pass
        cls._proc = None

    @classmethod
    def resolve_audio_path(cls, project_root: Optional[Path], raw_val: str) -> Optional[Path]:
        if project_root is None or not raw_val.strip():
            return None
        val = raw_val.strip()
        if val.startswith("res://"):
            p = project_root / val[len("res://"):]
            return p if p.is_file() else None
        cand = project_root / "assets" / "audio" / val
        if cand.is_file():
            return cand
        audio_dir = project_root / "assets" / "audio"
        if audio_dir.is_dir():
            stem = Path(val).stem.lower()
            for p in audio_dir.rglob("*"):
                if p.is_file() and p.stem.lower() == stem and p.suffix.lower() in (".mp3", ".wav", ".ogg", ".m4a"):
                    return p
        return None

    @classmethod
    def play(cls, path: Path) -> Tuple[bool, str]:
        cls.stop()
        if not path.is_file():
            return False, f"音频文件不存在：{path}"
        ext = path.suffix.lower()
        if ext == ".ogg":
            ffplay = shutil.which("ffplay") or ("/opt/homebrew/bin/ffplay" if Path("/opt/homebrew/bin/ffplay").is_file() else None)
            if not ffplay:
                return False, "播放 .ogg 需要 ffplay"
            cls._proc = subprocess.Popen([ffplay, "-nodisp", "-autoexit", "-loglevel", "quiet", str(path)])
            return True, f"正在试听：{path.name}"
        afplay = shutil.which("afplay") or ("/usr/bin/afplay" if Path("/usr/bin/afplay").is_file() else None)
        if not afplay:
            return False, "未找到 afplay"
        cls._proc = subprocess.Popen([afplay, str(path)])
        return True, f"正在试听：{path.name}"


class MagicVfxPlayerWidget(QWidget):
    """Animated frame-sequence player for 128x128 magic VFX frames."""

    def __init__(self, frames: List[Path], parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._frames: List[QPixmap] = []
        for p in frames:
            pm = QPixmap(str(p))
            if not pm.isNull():
                self._frames.append(pm.scaled(128, 128, Qt.KeepAspectRatio, Qt.FastTransformation))
        self._idx = 0
        self._dark_bg = True

        root = QVBoxLayout(self)
        root.setContentsMargins(4, 4, 4, 4)
        row = QHBoxLayout()

        self.canvas = QLabel()
        self.canvas.setFixedSize(132, 132)
        self.canvas.setAlignment(Qt.AlignCenter)
        self._apply_bg()
        row.addWidget(self.canvas)

        ctrl = QVBoxLayout()
        self.frame_lbl = QLabel()
        self.btn_toggle = QPushButton("⏸ 暂停")
        self.btn_bg = QPushButton("🌓 切换底色")
        fps_row = QHBoxLayout()
        fps_row.addWidget(QLabel("FPS:"))
        self.sp_fps = QSpinBox()
        self.sp_fps.setRange(2, 30)
        self.sp_fps.setValue(10)
        fps_row.addWidget(self.sp_fps)

        ctrl.addWidget(self.frame_lbl)
        ctrl.addWidget(self.btn_toggle)
        ctrl.addWidget(self.btn_bg)
        ctrl.addLayout(fps_row)
        ctrl.addStretch()
        row.addLayout(ctrl, 1)
        root.addLayout(row)

        self._timer = QTimer(self)
        self._timer.timeout.connect(self._next_frame)
        self.btn_toggle.clicked.connect(self._toggle_play)
        self.btn_bg.clicked.connect(self._toggle_bg)
        self.sp_fps.valueChanged.connect(self._update_fps)

        self._show_frame()
        if len(self._frames) > 1:
            self._update_fps()
            self._timer.start()

    def stop(self) -> None:
        self._timer.stop()

    def _apply_bg(self) -> None:
        bg = "#090d16" if self._dark_bg else "#e2e8f0"
        self.canvas.setStyleSheet(f"background:{bg}; border:1px solid #334155; border-radius:6px;")

    def _toggle_bg(self) -> None:
        self._dark_bg = not self._dark_bg
        self._apply_bg()

    def _update_fps(self) -> None:
        self._timer.setInterval(max(30, int(1000 / max(1, self.sp_fps.value()))))

    def _toggle_play(self) -> None:
        if self._timer.isActive():
            self._timer.stop()
            self.btn_toggle.setText("▶ 播放")
        else:
            self._update_fps()
            self._timer.start()
            self.btn_toggle.setText("⏸ 暂停")

    def _show_frame(self) -> None:
        if not self._frames:
            self.frame_lbl.setText("无可用帧")
            return
        self.canvas.setPixmap(self._frames[self._idx])
        self.frame_lbl.setText(f"帧 {self._idx + 1} / {len(self._frames)}")

    def _next_frame(self) -> None:
        if not self._frames:
            return
        self._idx = (self._idx + 1) % len(self._frames)
        self._show_frame()
