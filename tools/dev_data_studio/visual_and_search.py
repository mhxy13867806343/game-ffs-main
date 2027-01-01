#!/usr/bin/env python3
"""Pixel sprite/icon preview resolver, asset picker, and Ctrl+K global cross-table search."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PyQt5.QtCore import QSize, Qt, QTimer
from PyQt5.QtGui import QIcon, QPainter, QPixmap
from PyQt5.QtWidgets import (
    QCheckBox,
    QDialog,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
)

from data_store import DataStore, PARTY_DB_VIRTUAL_REL


IMAGE_EXTS = {".png", ".webp", ".jpg", ".jpeg"}
IMAGE_FIELDS = (
    "portrait",
    "portrait_res",
    "avatar",
    "texture_path",
    "sprite",
    "texture",
    "icon",
    "image",
    "sprite_path",
    "icon_path",
)

CHARACTER_PORTRAIT_FALLBACKS: Dict[str, Tuple[str, ...]] = {
    "nahart": ("assets/portraits/dialogue-neutral-v1/nahart-neutral.png", "assets/material/character/orig_nacht_portrait.png", "assets/characters/nacht_face.png"),
    "orig_nacht": ("assets/portraits/dialogue-neutral-v1/nahart-neutral.png", "assets/material/character/orig_nacht_portrait.png", "assets/characters/nacht_face.png"),
    "sera": ("assets/portraits/dialogue-neutral-v1/sera-neutral.png", "assets/material/character/orig_sarah_portrait.png", "assets/characters/sarah_face.png"),
    "orig_sarah": ("assets/portraits/dialogue-neutral-v1/sera-neutral.png", "assets/material/character/orig_sarah_portrait.png", "assets/characters/sarah_face.png"),
    "aegis": ("assets/portraits/dialogue-neutral-v1/aegis-neutral.png", "assets/material/character/orig_aegis_portrait.png", "assets/characters/aegis_face.png"),
    "orig_aegis": ("assets/portraits/dialogue-neutral-v1/aegis-neutral.png", "assets/material/character/orig_aegis_portrait.png", "assets/characters/aegis_face.png"),
    "grave": ("assets/portraits/dialogue-neutral-v1/grave-neutral.png", "assets/material/character/orig_glaive_portrait.png", "assets/characters/glaive_face.png"),
    "orig_glaive": ("assets/portraits/dialogue-neutral-v1/grave-neutral.png", "assets/material/character/orig_glaive_portrait.png", "assets/characters/glaive_face.png"),
    "sol": ("assets/portraits/dialogue-neutral-v1/sol-neutral.png", "assets/material/character/ffd_sol_portrait.png", "assets/material/character/sol_portrait.png"),
    "ffd_sol": ("assets/portraits/dialogue-neutral-v1/sol-neutral.png", "assets/material/character/ffd_sol_portrait.png", "assets/material/character/sol_portrait.png"),
    "li_chuan": ("assets/portraits/story-cast-neutral-candidates-v1/li_chuan-neutral.png",),
    "wei_heng": ("assets/portraits/story-cast-neutral-candidates-v1/wei_heng-neutral.png",),
    "qian_luo": ("assets/portraits/boka-elf-qianluo-neutral-v1/qianluo-neutral.png",),
    "zhou_yin": ("assets/portraits/zhouyin-neutral-v1/zhouyin-neutral.png",),
    "cheng_yue": ("assets/portraits/story-cast-neutral-candidates-v1/cheng_yue-neutral.png",),
    "ren_ge": ("assets/portraits/story-cast-neutral-candidates-v1/ren_ge-neutral.png",),
    "ye_zhi": ("assets/portraits/ye-zhi-neutral-v1/ye-zhi-neutral.png",),
    "yan_zhao": ("assets/portraits/kageki-half-emperor-neutral-v1/emperor-neutral.png",),
}

BOSS_GROUP_REPRESENTATIVES: Dict[str, str] = {
    "rift_generals": "rift_fire",
    "divine_generals": "divine_left",
    "eight_headed_serpent": "yamata_flame",
    "asimo_return": "asimo_earth_general",
}


class AssetPreviewResolver:
    """Resolves crisp pixel-art QPixmaps from habitat atlas slices or asset paths."""

    def __init__(self, project_root: Path) -> None:
        self.project_root = project_root
        self._sheet_cache: Dict[str, QPixmap] = {}
        self._thumb_cache: Dict[str, Optional[QPixmap]] = {}
        self._icon_cache: Dict[str, Optional[QIcon]] = {}
        self._stem_index: Optional[Dict[str, Path]] = None
        self._boss_textures_cache: Optional[Dict[str, str]] = None
        self._normal_monster_visuals_cache: Optional[Dict[str, Tuple[str, Optional[List[int]]]]] = None

    def _load_pixmap(self, path: Path) -> Optional[QPixmap]:
        key = str(path)
        if key in self._sheet_cache:
            return self._sheet_cache[key]
        if not path.is_file():
            return None
        pm = QPixmap(key)
        if pm.isNull():
            return None
        if len(self._sheet_cache) > 48:
            self._sheet_cache.clear()
        self._sheet_cache[key] = pm
        return pm

    def _ensure_stem_index(self) -> Dict[str, Path]:
        if self._stem_index is not None:
            return self._stem_index
        idx: Dict[str, Path] = {}
        assets_dir = self.project_root / "assets"
        if assets_dir.is_dir():
            for p in assets_dir.rglob("*"):
                if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                    idx.setdefault(p.stem, p)
        self._stem_index = idx
        return idx

    def resolve_path(self, raw_val: str) -> Optional[Path]:
        val = raw_val.strip()
        if not val:
            return None
        if val.startswith("res://"):
            p = self.project_root / val[len("res://"):]
            return p if p.is_file() else None
        for candidate in (
            self.project_root / "assets" / "ui" / "icons" / f"{val}.png",
            self.project_root / "assets" / "images" / "ui" / f"{val}.png",
            self.project_root / "assets" / val,
        ):
            if candidate.is_file():
                return candidate
        return self._ensure_stem_index().get(Path(val).stem)

    def _ensure_boss_textures(self) -> Dict[str, str]:
        if self._boss_textures_cache is not None:
            return self._boss_textures_cache
        mapping: Dict[str, str] = {}
        p = self.project_root / "json" / "static" / "scene" / "world" / "story_encounter_resolver.json"
        if p.is_file():
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                bt = data.get("BOSS_TEXTURES", {})
                if isinstance(bt, dict):
                    for k, v in bt.items():
                        if isinstance(v, str) and v.strip():
                            mapping[str(k)] = v.strip()
                for grp, rep in BOSS_GROUP_REPRESENTATIVES.items():
                    if grp not in mapping and rep in mapping:
                        mapping[grp] = mapping[rep]
            except Exception:
                pass
        self._boss_textures_cache = mapping
        return mapping

    def _ensure_normal_monster_visuals(self) -> Dict[str, Tuple[str, Optional[List[int]]]]:
        if self._normal_monster_visuals_cache is not None:
            return self._normal_monster_visuals_cache
        mapping: Dict[str, Tuple[str, Optional[List[int]]]] = {}
        p = self.project_root / "json" / "monsters" / "normal_monsters.json"
        if p.is_file():
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                for m in data.get("monsters", []):
                    if not isinstance(m, dict):
                        continue
                    mid = str(m.get("id", "")).strip()
                    vis = m.get("visual")
                    if mid and isinstance(vis, dict):
                        tp = vis.get("texture_path")
                        fr = vis.get("frame_region")
                        if isinstance(tp, str) and tp.strip():
                            region = fr if isinstance(fr, list) and len(fr) >= 4 else None
                            mapping[mid] = (tp.strip(), region)
            except Exception:
                pass
        self._normal_monster_visuals_cache = mapping
        return mapping

    @staticmethod
    def _crop_and_scale(pm: QPixmap, frame_region: Any, size: int) -> QPixmap:
        src = pm
        if isinstance(frame_region, list) and len(frame_region) >= 4:
            try:
                x, y, w, h = int(frame_region[0]), int(frame_region[1]), int(frame_region[2]), int(frame_region[3])
                if w > 0 and h > 0 and x >= 0 and y >= 0 and x + w <= pm.width() and y + h <= pm.height():
                    src = pm.copy(x, y, w, h)
            except Exception:
                src = pm
        return src.scaled(size, size, Qt.KeepAspectRatio, Qt.FastTransformation)

    def _load_and_scale(self, raw_path: str, size: int, frame_region: Any = None) -> Optional[QPixmap]:
        resolved = self.resolve_path(raw_path)
        if resolved is None:
            return None
        pm = self._load_pixmap(resolved)
        if pm is None:
            return None
        return self._crop_and_scale(pm, frame_region, size)

    def resolve_pixmap(self, record: Dict[str, Any], size: int = 64, record_id: str = "") -> Optional[QPixmap]:
        # 1. Habitat sprite atlas slice: ["idle_96_004", x, y, w, h]
        art = record.get("art")
        if isinstance(art, list) and len(art) >= 5 and isinstance(art[0], str):
            sheet_name = art[0]
            cache_key = f"art:{sheet_name}:{art[1]}:{art[2]}:{art[3]}:{art[4]}:{size}"
            if cache_key in self._thumb_cache:
                return self._thumb_cache[cache_key]
            sheet_path = self.project_root / "assets" / "maps" / "habitats" / f"{sheet_name}.png"
            sheet = self._load_pixmap(sheet_path)
            if sheet is not None:
                try:
                    cropped = sheet.copy(int(art[1]), int(art[2]), int(art[3]), int(art[4]))
                    scaled = cropped.scaled(size, size, Qt.KeepAspectRatio, Qt.FastTransformation)
                    self._thumb_cache[cache_key] = scaled
                    return scaled
                except Exception:
                    pass
            self._thumb_cache[cache_key] = None

        # 2. Nested visual / overworld dicts (normal_monsters.json, coliseum/bosses.json, etc.)
        for nested_key in ("visual", "overworld"):
            nested = record.get(nested_key)
            if isinstance(nested, dict):
                tp = nested.get("texture_path") or nested.get("texture")
                if isinstance(tp, str) and tp.strip():
                    fr = nested.get("frame_region")
                    fr_key = ",".join(str(x) for x in fr[:4]) if isinstance(fr, list) and len(fr) >= 4 else ""
                    cache_key = f"n:{nested_key}:{tp}:{fr_key}:{size}"
                    if cache_key in self._thumb_cache:
                        return self._thumb_cache[cache_key]
                    scaled = self._load_and_scale(tp, size, fr)
                    self._thumb_cache[cache_key] = scaled
                    if scaled is not None:
                        return scaled

        # 3. Direct path / icon stem fields
        top_fr = record.get("frame_region")
        for field in IMAGE_FIELDS:
            val = record.get(field)
            if not isinstance(val, str) or not val.strip():
                continue
            use_fr = top_fr if field == "texture_path" else None
            fr_key = ",".join(str(x) for x in use_fr[:4]) if isinstance(use_fr, list) and len(use_fr) >= 4 else ""
            cache_key = f"f:{field}:{val}:{fr_key}:{size}"
            if cache_key in self._thumb_cache:
                cached = self._thumb_cache[cache_key]
                if cached is not None:
                    return cached
                continue
            scaled = self._load_and_scale(val, size, use_fr)
            self._thumb_cache[cache_key] = scaled
            if scaled is not None:
                return scaled

        # 4. ID-based fallback (party heroes, story cast, bosses, normal monsters)
        rid = str(record.get("id") or record.get("encounter_id") or record_id or "").strip()
        if not rid:
            return None
        cache_key = f"id:{rid}:{size}"
        if cache_key in self._thumb_cache:
            return self._thumb_cache[cache_key]

        rid_l = rid.lower()
        candidates: List[Tuple[str, Any]] = []
        for rel in CHARACTER_PORTRAIT_FALLBACKS.get(rid_l, ()):
            candidates.append((f"res://{rel}", None))
        candidates.append((f"res://assets/material/character/{rid}_portrait.png", None))
        candidates.append((f"res://assets/characters/{rid}.png", None))

        job_dir = self.project_root / "assets" / "material" / "job" / rid
        if job_dir.is_dir():
            preferred_job = job_dir / f"{rid}_00.png"
            if preferred_job.is_file():
                candidates.append((f"res://assets/material/job/{rid}/{rid}_00.png", None))
            else:
                for jp in sorted(job_dir.glob("*.png")):
                    candidates.append((f"res://assets/material/job/{rid}/{jp.name}", None))
                    break

        boss_tex = self._ensure_boss_textures().get(rid)
        if boss_tex:
            candidates.append((boss_tex, None))
        candidates.append((f"res://assets/monsters/bosses/{rid}.png", None))
        candidates.append((f"res://assets/monsters/bestiary/{rid}.png", None))

        nm_vis = self._ensure_normal_monster_visuals().get(rid)
        if nm_vis is not None:
            candidates.append(nm_vis)

        for raw_p, fr in candidates:
            scaled = self._load_and_scale(raw_p, size, fr)
            if scaled is not None:
                self._thumb_cache[cache_key] = scaled
                return scaled

        self._thumb_cache[cache_key] = None
        return None

    def resolve_icon(self, record: Dict[str, Any], size: int = 32, record_id: str = "") -> Optional[QIcon]:
        rid = str(record.get("id") or record.get("encounter_id") or record_id or "").strip()
        art = record.get("art")
        vis = record.get("visual")
        tp = vis.get("texture_path", "") if isinstance(vis, dict) else ""
        top_img = next((str(record.get(f, "")) for f in IMAGE_FIELDS if isinstance(record.get(f), str) and record.get(f)), "")
        icon_key = f"ico:{rid}:{art}:{tp}:{top_img}:{size}"
        if icon_key in self._icon_cache:
            return self._icon_cache[icon_key]

        pm = self.resolve_pixmap(record, size=size, record_id=record_id)
        if pm is None or pm.isNull():
            self._icon_cache[icon_key] = None
            return None

        canvas = QPixmap(size, size)
        canvas.fill(Qt.transparent)
        painter = QPainter(canvas)
        x = (size - pm.width()) // 2
        y = (size - pm.height()) // 2
        painter.drawPixmap(x, y, pm)
        painter.end()
        icon = QIcon(canvas)
        self._icon_cache[icon_key] = icon
        return icon

    def list_asset_images(self, query: str = "", limit: int = 160) -> List[Tuple[str, Path]]:
        assets_dir = self.project_root / "assets"
        if not assets_dir.is_dir():
            return []
        q = query.strip().lower()
        out: List[Tuple[str, Path]] = []
        for p in sorted(assets_dir.rglob("*")):
            if not p.is_file() or p.suffix.lower() not in IMAGE_EXTS:
                continue
            rel = "res://" + p.relative_to(self.project_root).as_posix()
            if q and q not in rel.lower():
                continue
            out.append((rel, p))
            if len(out) >= limit:
                break
        return out


class AssetPickerDialog(QDialog):
    """Visual icon/sprite picker browsing assets/."""

    def __init__(self, resolver: AssetPreviewResolver, initial_val: str = "", parent=None) -> None:
        super().__init__(parent)
        self._resolver = resolver
        self.selected_value: Optional[str] = None
        self.setWindowTitle("🖼 选择美术资源 (assets/)")
        self.resize(780, 560)

        root = QVBoxLayout(self)
        top = QHBoxLayout()
        self.search_edit = QLineEdit(initial_val)
        self.search_edit.setPlaceholderText("输入图标或立绘关键字过滤（如 weapon、potion、boss）...")
        self.chk_stem_only = QCheckBox("仅回填短名称（不含 res:// 与扩展名）")
        self.chk_stem_only.setChecked(not initial_val.startswith("res://") and "/" not in initial_val)
        top.addWidget(self.search_edit, 1)
        top.addWidget(self.chk_stem_only)
        root.addLayout(top)

        self.list_widget = QListWidget()
        self.list_widget.setViewMode(QListWidget.IconMode)
        self.list_widget.setIconSize(QSize(56, 56))
        self.list_widget.setGridSize(QSize(130, 96))
        self.list_widget.setResizeMode(QListWidget.Adjust)
        self.list_widget.setWordWrap(True)
        root.addWidget(self.list_widget, 1)

        bottom = QHBoxLayout()
        self.preview_label = QLabel("双击或点击确定选中资源")
        self.btn_ok = QPushButton("确定选择")
        self.btn_cancel = QPushButton("取消")
        bottom.addWidget(self.preview_label, 1)
        bottom.addWidget(self.btn_cancel)
        bottom.addWidget(self.btn_ok)
        root.addLayout(bottom)

        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(150)
        self._timer.timeout.connect(self._reload_items)
        self.search_edit.textChanged.connect(lambda _t: self._timer.start())
        self.list_widget.currentItemChanged.connect(self._on_selected)
        self.list_widget.itemDoubleClicked.connect(lambda _it: self._accept_current())
        self.btn_ok.clicked.connect(self._accept_current)
        self.btn_cancel.clicked.connect(self.reject)
        self._reload_items()

    def _reload_items(self) -> None:
        self.list_widget.clear()
        for res_path, abs_path in self._resolver.list_asset_images(self.search_edit.text(), limit=160):
            pm = QPixmap(str(abs_path))
            icon = QIcon(pm.scaled(56, 56, Qt.KeepAspectRatio, Qt.FastTransformation)) if not pm.isNull() else QIcon()
            it = QListWidgetItem(icon, abs_path.stem)
            it.setData(Qt.UserRole, (res_path, abs_path.stem))
            it.setToolTip(res_path)
            self.list_widget.addItem(it)

    def _on_selected(self, cur: Optional[QListWidgetItem], _prev: Any) -> None:
        if cur is None:
            return
        res_path, _stem = cur.data(Qt.UserRole)
        self.preview_label.setText(res_path)

    def _accept_current(self) -> None:
        cur = self.list_widget.currentItem()
        if cur is None:
            return
        res_path, stem = cur.data(Qt.UserRole)
        self.selected_value = stem if self.chk_stem_only.isChecked() else res_path
        self.accept()


class GlobalSearchDialog(QDialog):
    """Ctrl+K global cross-table search and reverse reference lookup."""

    def __init__(self, store: DataStore, parent=None) -> None:
        super().__init__(parent)
        self.store = store
        self.selected_rel: Optional[str] = None
        self.selected_record_id: str = ""
        self.setWindowTitle("🔍 全局跨表搜索与反查 (Ctrl+K)")
        self.resize(960, 620)

        root = QVBoxLayout(self)
        top = QHBoxLayout()
        self.query_edit = QLineEdit()
        self.query_edit.setPlaceholderText("输入任意 ID、道具/装备/怪物/NPC 名称、或字段关键词，回车立即全项目反查...")
        self.btn_search = QPushButton("🔍 反查")
        self.status_lbl = QLabel("支持全 json/ 及主角表，最多展示前 400 条匹配")
        top.addWidget(self.query_edit, 1)
        top.addWidget(self.btn_search)
        root.addLayout(top)
        root.addWidget(self.status_lbl)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels(["所属文件", "记录 ID", "名称/标题", "命中字段", "命中内容摘要（双击跳转）"])
        hdr = self.table.horizontalHeader()
        for col, w in ((0, 230), (1, 110), (2, 160), (3, 120)):
            hdr.setSectionResizeMode(col, QHeaderView.Interactive)
            self.table.setColumnWidth(col, w)
        hdr.setSectionResizeMode(4, QHeaderView.Stretch)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        root.addWidget(self.table, 1)

        bottom = QHBoxLayout()
        bottom.addStretch()
        self.btn_jump = QPushButton("跳转到选中记录")
        self.btn_close = QPushButton("关闭")
        bottom.addWidget(self.btn_close)
        bottom.addWidget(self.btn_jump)
        root.addLayout(bottom)

        self.btn_search.clicked.connect(self.run_search)
        self.query_edit.returnPressed.connect(self.run_search)
        self.table.cellDoubleClicked.connect(lambda _r, _c: self._accept_selected())
        self.btn_jump.clicked.connect(self._accept_selected)
        self.btn_close.clicked.connect(self.reject)

    def _find_match_in_obj(self, obj: Any, q_low: str, prefix: str = "") -> Optional[Tuple[str, str]]:
        if isinstance(obj, dict):
            for k, v in obj.items():
                fp = f"{prefix}.{k}" if prefix else str(k)
                hit = self._find_match_in_obj(v, q_low, fp)
                if hit is not None:
                    return hit
        elif isinstance(obj, list):
            for idx, v in enumerate(obj):
                hit = self._find_match_in_obj(v, q_low, f"{prefix}[{idx}]")
                if hit is not None:
                    return hit
        elif obj is not None:
            text = str(obj)
            if q_low in text.lower():
                return prefix or "value", text.replace("\n", " ")[:100]
        return None

    def run_search(self) -> None:
        q = self.query_edit.text().strip()
        if not q:
            return
        q_low = q.lower()
        hits: List[Tuple[str, str, str, str, str]] = []
        all_rels = [PARTY_DB_VIRTUAL_REL] + self.store._all_json_rel_paths()

        for rel in all_rels:
            if len(hits) >= 400:
                break
            try:
                data, _ = self.store.read_effective(rel)
            except Exception:
                continue
            targets = DataStore.find_table_targets(data)
            if targets:
                for target in targets:
                    rows, _ = DataStore.extract_rows(data, target)
                    for idx, row in enumerate(rows):
                        if not isinstance(row, dict):
                            continue
                        hit = self._find_match_in_obj(row, q_low)
                        if hit is not None:
                            rec_id = str(row.get("id", f"#{idx + 1}"))
                            if rec_id.endswith(".0"):
                                rec_id = rec_id[:-2]
                            name = str(row.get("name") or row.get("title") or "")
                            hits.append((rel, rec_id, name, hit[0], hit[1]))
                            if len(hits) >= 400:
                                break
            else:
                hit = self._find_match_in_obj(data, q_low)
                if hit is not None:
                    hits.append((rel, "-", "(整表对象)", hit[0], hit[1]))

        self.table.setRowCount(len(hits))
        for r_idx, row_vals in enumerate(hits):
            for c_idx, val in enumerate(row_vals):
                item = QTableWidgetItem(val)
                if c_idx == 0:
                    item.setData(Qt.UserRole, (row_vals[0], row_vals[1]))
                self.table.setItem(r_idx, c_idx, item)
        self.status_lbl.setText(f"共找到 {len(hits)} 条匹配结果（双击任意行即可定位）")

    def _accept_selected(self) -> None:
        row = self.table.currentRow()
        if row < 0:
            return
        item = self.table.item(row, 0)
        if item is None:
            return
        data = item.data(Qt.UserRole)
        if isinstance(data, tuple) and len(data) == 2:
            self.selected_rel = data[0]
            self.selected_record_id = data[1]
            self.accept()
