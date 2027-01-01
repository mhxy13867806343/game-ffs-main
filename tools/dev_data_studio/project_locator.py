#!/usr/bin/env python3
"""Standalone project auto-discovery and settings persistence for Dev Data Studio."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Callable, List, Optional


SKIP_DIR_NAMES = {
    ".git",
    ".godot",
    ".Trash",
    "Library",
    "node_modules",
    "__pycache__",
    ".venv",
    "venv",
    "exports",
    "art-review",
    "local",
    "addons",
    "build",
    "dist",
    "Applications",
    "Pictures",
    "Movies",
    "Music",
    "Downloads",
}

DEFAULT_SEARCH_ROOTS = [
    "Desktop",
    "Documents",
    "Projects",
    "Workspace",
    "Code",
    "Developer",
    "dev",
    "work",
    "repos",
]


def get_config_dir() -> Path:
    override = os.environ.get("DEV_DATA_STUDIO_CONFIG_DIR", "").strip()
    if override:
        return Path(override).expanduser()
    return Path.home() / "Library" / "Application Support" / "DevDataStudio"


def get_settings_path() -> Path:
    return get_config_dir() / "settings.json"


def is_valid_game_project(path: Path) -> bool:
    try:
        return (path / "project.godot").is_file() and (path / "json").is_dir()
    except OSError:
        return False


def score_project(path: Path) -> int:
    score = 0
    try:
        if (path / "json" / "equipment" / "equipment.json").is_file():
            score += 50
        if (path / "json" / "monsters" / "normal_monsters.json").is_file():
            score += 30
        if (path / "db" / "database" / "game.db").is_file():
            score += 20
        if "godot-2d-turn-based" in path.name.lower():
            score += 10
    except OSError:
        pass
    return score


def load_saved_project() -> Optional[Path]:
    settings_path = get_settings_path()
    if not settings_path.is_file():
        return None
    try:
        with open(settings_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        raw = str(data.get("project_root", "")).strip()
        if raw:
            p = Path(raw).expanduser().resolve()
            if is_valid_game_project(p):
                return p
    except Exception:
        pass
    return None


def save_project_root(path: Path) -> None:
    cfg_dir = get_config_dir()
    cfg_dir.mkdir(parents=True, exist_ok=True)
    settings_path = get_settings_path()
    payload = {"project_root": str(path.resolve())}
    tmp = settings_path.with_name(settings_path.name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    os.replace(tmp, settings_path)


def resolve_startup_project(cli_project: Optional[str] = None, force_discover: bool = False) -> Optional[Path]:
    if cli_project:
        p = Path(cli_project).expanduser().resolve()
        if is_valid_game_project(p):
            return p

    if force_discover or os.environ.get("DEV_DATA_STUDIO_FORCE_DISCOVER", "").strip() == "1":
        return None

    saved = load_saved_project()
    if saved is not None:
        return saved

    if not getattr(sys, "frozen", False):
        candidate = Path(__file__).resolve().parents[2]
        if is_valid_game_project(candidate):
            return candidate

    return None


def discover_projects(
    max_depth: int = 4,
    progress_cb: Optional[Callable[[str], None]] = None,
) -> List[Path]:
    """Safely scans common macOS developer directories for valid Godot game projects."""
    home = Path.home()
    roots: List[Path] = []
    for name in DEFAULT_SEARCH_ROOTS:
        p = home / name
        try:
            if p.is_dir():
                roots.append(p)
        except OSError:
            continue

    found: List[Path] = []
    seen: set[Path] = set()

    def scan(cur: Path, depth: int) -> None:
        if depth > max_depth:
            return
        if progress_cb is not None:
            progress_cb(str(cur))
        if is_valid_game_project(cur):
            resolved = cur.resolve()
            if resolved not in seen:
                seen.add(resolved)
                found.append(resolved)
            return  # Do not recurse inside a matched game project.

        try:
            with os.scandir(cur) as it:
                entries = list(it)
        except (PermissionError, OSError):
            return

        for entry in entries:
            name = entry.name
            if name.startswith(".") or name in SKIP_DIR_NAMES or name.endswith(".app"):
                continue
            try:
                if entry.is_dir(follow_symlinks=False):
                    scan(Path(entry.path), depth + 1)
            except OSError:
                continue

    for root in roots:
        scan(root, 0)

    found.sort(key=lambda p: (score_project(p), str(p)), reverse=True)
    return found
