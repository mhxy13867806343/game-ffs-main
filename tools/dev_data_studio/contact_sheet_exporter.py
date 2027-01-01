#!/usr/bin/env python3
"""Pixel-crisp Contact Sheet PNG generator for assets/ subfolders."""

from __future__ import annotations

import math
from pathlib import Path
from typing import List, Optional, Tuple

from PIL import Image, ImageDraw
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtWidgets import (
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from data_store import DataStore


def generate_contact_sheet(
    folder: Path,
    dest_png: Path,
    cols: int = 8,
    cell_size: int = 72,
    dark_bg: bool = True,
    max_items: int = 160,
) -> Tuple[int, Path]:
    """Builds a nearest-neighbor PNG contact sheet from PNGs in folder."""
    pngs = sorted(p for p in folder.glob("*.png") if p.is_file())[:max_items]
    if not pngs:
        raise ValueError(f"目录中没有 PNG 图片：{folder}")

    cols = max(1, cols)
    rows = math.ceil(len(pngs) / cols)
    pad = 12
    label_h = 18
    slot_w = cell_size + pad
    slot_h = cell_size + label_h + pad
    canvas_w = cols * slot_w + pad
    canvas_h = rows * slot_h + pad

    bg = (11, 18, 32, 255) if dark_bg else (241, 245, 249, 255)
    txt_col = (203, 213, 225, 255) if dark_bg else (30, 41, 59, 255)
    border_col = (51, 65, 85, 255) if dark_bg else (203, 213, 225, 255)

    sheet = Image.new("RGBA", (canvas_w, canvas_h), bg)
    draw = ImageDraw.Draw(sheet)

    for idx, p in enumerate(pngs):
        r = idx // cols
        c = idx % cols
        x0 = pad + c * slot_w
        y0 = pad + r * slot_h
        draw.rectangle([x0, y0, x0 + cell_size, y0 + cell_size], outline=border_col, width=1)
        try:
            with Image.open(p) as im:
                im_rgba = im.convert("RGBA")
                scale = min(cell_size / max(1, im_rgba.width), cell_size / max(1, im_rgba.height))
                nw = max(1, int(round(im_rgba.width * scale)))
                nh = max(1, int(round(im_rgba.height * scale)))
                resized = im_rgba.resize((nw, nh), Image.Resampling.NEAREST)
                ox = x0 + (cell_size - nw) // 2
                oy = y0 + (cell_size - nh) // 2
                sheet.paste(resized, (ox, oy), resized)
        except Exception:
            pass
        draw.text((x0 + 2, y0 + cell_size + 2), p.stem[:13], fill=txt_col)

    dest_png.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(dest_png, "PNG")
    return len(pngs), dest_png


class ContactSheetExporterWidget(QWidget):
    """Generates and previews PNG contact sheets for any assets/ directory."""

    def __init__(self, store: DataStore, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._store = store
        self._dirs: List[Path] = []
        self._last_png: Optional[Path] = None

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(6)

        bar = QHBoxLayout()
        self.dir_combo = QComboBox()
        self.sp_cols = QSpinBox()
        self.sp_cols.setRange(2, 16)
        self.sp_cols.setValue(8)
        self.sp_size = QSpinBox()
        self.sp_size.setRange(32, 160)
        self.sp_size.setValue(72)
        self.bg_combo = QComboBox()
        self.bg_combo.addItem("深空底色", True)
        self.bg_combo.addItem("浅灰底色", False)
        self.btn_gen = QPushButton("🖼 生成预览拼图")
        self.btn_save_as = QPushButton("💾 另存为 PNG")
        self.btn_reload = QPushButton("🔄 扫描目录")

        bar.addWidget(QLabel("资源目录:"))
        bar.addWidget(self.dir_combo, 1)
        bar.addWidget(QLabel("列数:"))
        bar.addWidget(self.sp_cols)
        bar.addWidget(QLabel("格尺寸:"))
        bar.addWidget(self.sp_size)
        bar.addWidget(self.bg_combo)
        bar.addWidget(self.btn_gen)
        bar.addWidget(self.btn_save_as)
        bar.addWidget(self.btn_reload)
        root.addLayout(bar)

        self.info_lbl = QLabel("选择包含 PNG 图片的资源子目录后点击「生成预览拼图」")
        root.addWidget(self.info_lbl)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.preview_lbl = QLabel("拼图预览区")
        self.preview_lbl.setAlignment(Qt.AlignCenter)
        self.scroll.setWidget(self.preview_lbl)
        root.addWidget(self.scroll, 1)

        self.btn_reload.clicked.connect(self.reload_dirs)
        self.btn_gen.clicked.connect(self.generate_preview)
        self.btn_save_as.clicked.connect(self._save_as)

    def set_store(self, store: DataStore) -> None:
        self._store = store
        self._dirs = []

    def ensure_loaded(self) -> None:
        if not self._dirs:
            self.reload_dirs()

    def reload_dirs(self) -> None:
        assets_dir = self._store.project_root / "assets"
        dirs = []
        if assets_dir.is_dir():
            for d in sorted(assets_dir.rglob("*")):
                if d.is_dir() and any(p.suffix.lower() == ".png" for p in d.iterdir() if p.is_file()):
                    dirs.append(d)
                    if len(dirs) >= 200:
                        break
        self._dirs = dirs
        self.dir_combo.clear()
        for d in dirs:
            self.dir_combo.addItem(d.relative_to(self._store.project_root).as_posix(), d)

    def generate_preview(self) -> None:
        folder = self.dir_combo.currentData()
        if not isinstance(folder, Path) or not folder.is_dir():
            return
        out_png = self._store.project_root / "local" / "dev_data_studio" / "exports" / f"contact_{folder.name}.png"
        try:
            cnt, path = generate_contact_sheet(
                folder,
                out_png,
                cols=self.sp_cols.value(),
                cell_size=self.sp_size.value(),
                dark_bg=bool(self.bg_combo.currentData()),
            )
            self._last_png = path
            pm = QPixmap(str(path))
            self.preview_lbl.setPixmap(pm)
            self.info_lbl.setText(f"✅ 已生成 {cnt} 张素材拼图 ({pm.width()}×{pm.height()}) -> {path}")
        except Exception as e:
            QMessageBox.warning(self, "生成失败", str(e))

    def _save_as(self) -> None:
        if self._last_png is None or not self._last_png.is_file():
            self.generate_preview()
        if self._last_png is None or not self._last_png.is_file():
            return
        dest, _ = QFileDialog.getSaveFileName(self, "另存拼图 PNG", self._last_png.name, "PNG (*.png)")
        if not dest:
            return
        Path(dest).write_bytes(self._last_png.read_bytes())
        QMessageBox.information(self, "已保存", f"拼图已导出到：\n{dest}")
