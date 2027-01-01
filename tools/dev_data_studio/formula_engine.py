#!/usr/bin/env python3
"""Safe AST-evaluated linked stat formula engine with persistent user presets."""

from __future__ import annotations

import ast
import copy
import json
import math
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from project_locator import get_config_dir

SAFE_FUNCS = {
    "round": round,
    "max": max,
    "min": min,
    "abs": abs,
    "int": int,
    "float": float,
}

PAIR_MAP = {
    "status.hp": "status.max_hp",
    "status.max_hp": "status.hp",
    "status.mp": "status.max_mp",
    "status.max_mp": "status.mp",
}


def get_formulas_path() -> Path:
    return get_config_dir() / "formulas.json"


def _preserve_num(old_val: Any, new_val: float) -> Any:
    if not math.isfinite(new_val):
        raise ValueError("数值溢出")
    return float(int(round(new_val))) if isinstance(old_val, float) else int(round(new_val))


def _get_num(row: Dict[str, Any], field_path: str) -> Optional[Any]:
    if "." not in field_path:
        v = row.get(field_path)
        return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    parent, child = field_path.split(".", 1)
    sub = row.get(parent)
    if not isinstance(sub, dict):
        return None
    v = sub.get(child)
    return v if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def eval_formula(expr: str, env: Dict[str, float]) -> Tuple[Optional[float], Optional[str]]:
    """Safely evaluates an arithmetic formula expression without exec/eval."""
    text = (expr or "").strip()
    if not text:
        return None, "公式为空"
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError as e:
        return None, f"语法错误: {e.msg}"

    def _eval_node(node: ast.AST) -> Any:
        if isinstance(node, ast.Expression):
            return _eval_node(node.body)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
                return float(node.value)
            raise ValueError("仅允许数字常量")
        if isinstance(node, ast.Name):
            if node.id in env:
                return float(env[node.id])
            raise ValueError(f"未知变量: {node.id}")
        if isinstance(node, ast.UnaryOp):
            v = _eval_node(node.operand)
            if isinstance(node.op, ast.UAdd):
                return +v
            if isinstance(node.op, ast.USub):
                return -v
            raise ValueError("不支持的一元运算符")
        if isinstance(node, ast.BinOp):
            left = _eval_node(node.left)
            right = _eval_node(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right if right != 0 else 0.0
            if isinstance(node.op, ast.FloorDiv):
                return left // right if right != 0 else 0.0
            if isinstance(node.op, ast.Mod):
                return left % right if right != 0 else 0.0
            if isinstance(node.op, ast.Pow):
                if abs(right) > 10:
                    raise ValueError("幂指数过大")
                return left ** right
            raise ValueError("不支持的运算符")
        if isinstance(node, ast.Compare):
            left = _eval_node(node.left)
            for op, comp in zip(node.ops, node.comparators):
                right = _eval_node(comp)
                ok = False
                if isinstance(op, ast.Lt):
                    ok = left < right
                elif isinstance(op, ast.LtE):
                    ok = left <= right
                elif isinstance(op, ast.Gt):
                    ok = left > right
                elif isinstance(op, ast.GtE):
                    ok = left >= right
                elif isinstance(op, ast.Eq):
                    ok = left == right
                elif isinstance(op, ast.NotEq):
                    ok = left != right
                else:
                    raise ValueError("不支持的比较符")
                if not ok:
                    return False
                left = right
            return True
        if isinstance(node, ast.BoolOp):
            if isinstance(node.op, ast.And):
                res = True
                for v in node.values:
                    res = res and bool(_eval_node(v))
                return res
            if isinstance(node.op, ast.Or):
                res = False
                for v in node.values:
                    res = res or bool(_eval_node(v))
                return res
            raise ValueError("不支持的逻辑运算")
        if isinstance(node, ast.IfExp):
            cond = bool(_eval_node(node.test))
            return _eval_node(node.body if cond else node.orelse)
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in SAFE_FUNCS:
                raise ValueError("仅允许 round / max / min / abs / int / float")
            if node.keywords:
                raise ValueError("不支持关键字参数")
            args = [_eval_node(a) for a in node.args]
            return float(SAFE_FUNCS[node.func.id](*args))
        raise ValueError(f"不允许的语法节点: {type(node).__name__}")

    try:
        res = _eval_node(tree)
        if isinstance(res, bool) or not isinstance(res, (int, float)):
            return None, "公式结果必须是数值"
        val_f = float(res)
        if not math.isfinite(val_f):
            return None, "计算结果溢出或非法"
        return val_f, None
    except Exception as e:
        return None, str(e)


def _rule(target: str, expr: str, *, enabled: bool = True, min_val: int = 0, max_val: Optional[int] = None) -> Dict[str, Any]:
    return {
        "target": target,
        "expr": expr,
        "enabled": enabled,
        "min_val": min_val,
        "max_val": max_val,
    }


DEFAULT_FORMULAS: Dict[str, Dict[str, List[Dict[str, Any]]]] = {
    "monster": {
        "hp": [
            _rule("status.max_hp", "val", min_val=1),
            _rule("status.attack", "max(1, round(orig * (ratio ** 0.75))) if base > 0 else max(1, round(orig + delta * 0.25))", min_val=1),
            _rule("status.defense", "max(1, round(orig * (ratio ** 0.50))) if base > 0 else max(1, round(orig + delta * 0.15))", min_val=1),
            _rule("status.magic_attack", "max(1, round(orig * (ratio ** 0.65))) if base > 0 else max(1, round(orig + delta * 0.20))", min_val=1),
            _rule("status.magic_defense", "max(1, round(orig * (ratio ** 0.62))) if base > 0 else max(1, round(orig + delta * 0.15))", min_val=1),
            _rule("status.spirit", "max(1, round(orig * (ratio ** 0.15))) if base > 0 else max(1, round(orig + delta * 0.05))", min_val=1),
            _rule("status.speed", "max(1, round(orig * (ratio ** 0.25))) if base > 0 else max(1, round(orig + delta * 0.10))", min_val=1),
            _rule("reward.exp", "max(1, round(orig * (ratio ** 1.35))) if base > 0 else max(1, round(orig + delta * 0.50))", min_val=1),
            _rule("reward.gold", "max(1, round(orig * (ratio ** 1.35))) if base > 0 else max(1, round(orig + delta * 0.40))", min_val=1),
            _rule("reward.ap", "max(1, round(orig * (ratio ** 0.15))) if base > 0 else orig", min_val=1),
        ],
        "mp": [
            _rule("status.max_mp", "val", min_val=0),
            _rule("status.magic_attack", "max(1, round(orig * (ratio ** 0.65))) if base > 0 else max(1, round(orig + delta * 0.25))", min_val=1),
            _rule("status.magic_defense", "max(1, round(orig * (ratio ** 0.60))) if base > 0 else max(1, round(orig + delta * 0.20))", min_val=1),
            _rule("status.spirit", "max(1, round(orig * (ratio ** 0.25))) if base > 0 else max(1, round(orig + delta * 0.10))", min_val=1),
            _rule("reward.exp", "max(1, round(orig * (ratio ** 0.40))) if base > 0 else max(1, round(orig + delta * 0.30))", min_val=1),
            _rule("reward.gold", "max(1, round(orig * (ratio ** 0.40))) if base > 0 else max(1, round(orig + delta * 0.20))", min_val=1),
        ],
        "level": [
            _rule("status.hp", "max(1, round(orig * (ratio ** 1.50))) if base > 0 else max(1, round(orig + delta * 30))", min_val=1),
            _rule("status.max_hp", "max(1, round(orig * (ratio ** 1.50))) if base > 0 else max(1, round(orig + delta * 30))", min_val=1),
            _rule("status.mp", "max(0, round(orig * (ratio ** 1.20))) if (base > 0 and orig > 0) else orig", min_val=0),
            _rule("status.max_mp", "max(0, round(orig * (ratio ** 1.20))) if (base > 0 and orig > 0) else orig", min_val=0),
            _rule("status.attack", "max(1, round(orig * (ratio ** 0.85))) if base > 0 else max(1, round(orig + delta * 3))", min_val=1),
            _rule("status.defense", "max(1, round(orig * (ratio ** 0.70))) if base > 0 else max(1, round(orig + delta * 2))", min_val=1),
            _rule("status.magic_attack", "max(1, round(orig * (ratio ** 0.85))) if base > 0 else max(1, round(orig + delta * 3))", min_val=1),
            _rule("status.magic_defense", "max(1, round(orig * (ratio ** 0.70))) if base > 0 else max(1, round(orig + delta * 2))", min_val=1),
            _rule("status.speed", "max(1, round(orig * (ratio ** 0.35))) if base > 0 else max(1, round(orig + delta))", min_val=1),
            _rule("reward.exp", "max(1, round(orig * (ratio ** 1.80))) if base > 0 else max(1, round(orig + delta * 15))", min_val=1),
            _rule("reward.gold", "max(1, round(orig * (ratio ** 1.80))) if base > 0 else max(1, round(orig + delta * 10))", min_val=1),
            _rule("reward.ap", "max(1, round(orig * (ratio ** 0.25))) if base > 0 else orig", min_val=1),
        ],
        "reward": [
            _rule("reward.exp", "max(1, round(orig * ratio)) if base > 0 else max(1, round(orig + delta))", min_val=1),
            _rule("reward.gold", "max(1, round(orig * ratio)) if base > 0 else max(1, round(orig + delta))", min_val=1),
            _rule("reward.ap", "max(1, round(orig * (1 + (ratio - 1) * 0.25))) if base > 0 else orig", min_val=1),
        ],
        "_default": [
            _rule("status.hp", "max(1, round(orig * (ratio ** 1.10))) if base > 0 else max(1, round(orig + delta * 5))", min_val=1),
            _rule("status.max_hp", "max(1, round(orig * (ratio ** 1.10))) if base > 0 else max(1, round(orig + delta * 5))", min_val=1),
            _rule("status.attack", "max(1, round(orig * ratio)) if base > 0 else max(1, round(orig + delta))", min_val=1),
            _rule("status.defense", "max(1, round(orig * (1 + (ratio - 1) * 0.80))) if base > 0 else max(1, round(orig + delta * 0.8))", min_val=1),
            _rule("status.magic_attack", "max(1, round(orig * ratio)) if base > 0 else max(1, round(orig + delta))", min_val=1),
            _rule("status.magic_defense", "max(1, round(orig * (1 + (ratio - 1) * 0.80))) if base > 0 else max(1, round(orig + delta * 0.8))", min_val=1),
            _rule("status.spirit", "max(1, round(orig * (1 + (ratio - 1) * 0.40))) if base > 0 else max(1, round(orig + delta * 0.4))", min_val=1),
            _rule("status.speed", "max(1, round(orig * (1 + (ratio - 1) * 0.35))) if base > 0 else max(1, round(orig + delta * 0.35))", min_val=1),
            _rule("reward.exp", "max(1, round(orig * (ratio ** 1.30))) if base > 0 else max(1, round(orig + delta * 2))", min_val=1),
            _rule("reward.gold", "max(1, round(orig * (ratio ** 1.30))) if base > 0 else max(1, round(orig + delta * 2))", min_val=1),
            _rule("reward.ap", "max(1, round(orig * (1 + (ratio - 1) * 0.25))) if base > 0 else orig", min_val=1),
        ],
    },
    "character": {
        "level": [
            _rule("status.hp", "min(65535, max(1, round(orig + (65535 - orig) * (val - base) / max(1, 255 - base)))) if val > base else max(1, round(orig * ratio))", min_val=1, max_val=65535),
            _rule("status.max_hp", "min(65535, max(1, round(orig + (65535 - orig) * (val - base) / max(1, 255 - base)))) if val > base else max(1, round(orig * ratio))", min_val=1, max_val=65535),
            _rule("status.mp", "min(9999, max(0, round(orig + (9999 - orig) * (val - base) / max(1, 255 - base)))) if (val > base and orig > 0) else (max(0, round(orig * ratio)) if orig > 0 else orig)", min_val=0, max_val=9999),
            _rule("status.max_mp", "min(9999, max(0, round(orig + (9999 - orig) * (val - base) / max(1, 255 - base)))) if (val > base and orig > 0) else (max(0, round(orig * ratio)) if orig > 0 else orig)", min_val=0, max_val=9999),
            _rule("status.attack", "max(1, round(orig * (1 + (val - base) * 0.14))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=1, max_val=9999),
            _rule("status.defense", "max(1, round(orig * (1 + (val - base) * 0.12))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=0, max_val=9999),
            _rule("status.magic_attack", "max(1, round(orig * (1 + (val - base) * 0.14))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=0, max_val=9999),
            _rule("status.magic_defense", "max(1, round(orig * (1 + (val - base) * 0.12))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=0, max_val=9999),
            _rule("status.spirit", "max(1, round(orig * (1 + (val - base) * 0.10))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=0, max_val=9999),
            _rule("status.speed", "max(1, round(orig * (1 + (val - base) * 0.08))) if (val > base and orig > 0) else max(1, round(orig * ratio))", min_val=1, max_val=9999),
        ],
        "hp": [
            _rule("status.max_hp", "val", min_val=1, max_val=65535),
            _rule("status.mp", "max(0, round(orig * (ratio ** 0.75))) if orig > 0 else orig", min_val=0, max_val=9999),
            _rule("status.max_mp", "max(0, round(orig * (ratio ** 0.75))) if orig > 0 else orig", min_val=0, max_val=9999),
            _rule("status.attack", "max(1, round(orig * (ratio ** 0.75))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.20))", min_val=0, max_val=9999),
            _rule("status.defense", "max(1, round(orig * (ratio ** 0.65))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.20))", min_val=0, max_val=9999),
            _rule("status.magic_attack", "max(1, round(orig * (ratio ** 0.75))) if (base > 0 and orig > 0) else orig", min_val=0, max_val=9999),
            _rule("status.magic_defense", "max(1, round(orig * (ratio ** 0.65))) if (base > 0 and orig > 0) else orig", min_val=0, max_val=9999),
            _rule("status.spirit", "max(1, round(orig * (ratio ** 0.50))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.15))", min_val=0, max_val=9999),
            _rule("status.speed", "max(1, round(orig * (1 + (ratio - 1) * 0.35))) if (base > 0 and orig > 0) else orig", min_val=0, max_val=9999),
        ],
        "mp": [
            _rule("status.max_mp", "val", min_val=0, max_val=9999),
            _rule("status.magic_attack", "max(1, round(orig * (ratio ** 0.70))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.30))", min_val=0, max_val=9999),
            _rule("status.magic_defense", "max(1, round(orig * (ratio ** 0.60))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.25))", min_val=0, max_val=9999),
            _rule("status.spirit", "max(1, round(orig * (ratio ** 0.50))) if (base > 0 and orig > 0) else max(0, round(orig + delta * 0.20))", min_val=0, max_val=9999),
        ],
        "_default": [
            _rule("status.hp", "max(1, round(orig * ratio)) if (base > 0 and orig > 0) else orig", min_val=1, max_val=65535),
            _rule("status.max_hp", "max(1, round(orig * ratio)) if (base > 0 and orig > 0) else orig", min_val=1, max_val=65535),
            _rule("status.*", "max(1, round(orig * ratio)) if (base > 0 and orig > 0) else orig", min_val=0, max_val=9999),
        ],
    },
    "equipment": {
        "price": [
            _rule("sell_price", "max(1, round(val * (orig / base))) if (base > 0 and orig > 0 and val > 0) else (max(1, round(val * 0.45)) if val > 0 else 0)", min_val=0),
            _rule("status.*", "max(1, round(orig * (ratio ** 0.40))) if (base > 0 and orig > 0) else orig", min_val=1),
            _rule("atk", "max(1, round(orig * (ratio ** 0.40))) if (base > 0 and orig > 0) else orig", min_val=1),
            _rule("defense", "max(1, round(orig * (ratio ** 0.40))) if (base > 0 and orig > 0) else orig", min_val=1),
            _rule("magic_defense", "max(1, round(orig * (ratio ** 0.40))) if (base > 0 and orig > 0) else orig", min_val=1),
            _rule("magic_power", "max(1, round(orig * (ratio ** 0.40))) if (base > 0 and orig > 0) else orig", min_val=1),
        ],
        "sell_price": [],
        "_default": [
            _rule("status.*", "max(1, round(orig * ratio)) if (base > 0 and orig > 0) else max(1, round(orig + delta * 0.5))", min_val=1),
            _rule("price", "max(1, round(orig * (ratio ** 1.50))) if (base > 0 and orig > 0) else orig", min_val=0),
            _rule("sell_price", "max(1, round(price_new * (orig / price_orig))) if (price_orig > 0 and orig > 0 and price_new > 0) else (max(1, round(price_new * 0.45)) if price_new > 0 else 0)", min_val=0),
        ],
    },
    "item": {
        "price": [
            _rule("sell_price", "max(1, round(val * (orig / base))) if (base > 0 and orig > 0 and val > 0) else (max(1, round(val * 0.5)) if val > 0 else 0)", min_val=0),
        ],
        "sell_price": [],
        "_default": [],
    },
}


class FormulaEngine:
    """Loads, saves, resolves, and evaluates linked stat formulas."""

    @staticmethod
    def default_formulas() -> Dict[str, Dict[str, List[Dict[str, Any]]]]:
        return copy.deepcopy(DEFAULT_FORMULAS)

    @staticmethod
    def load_formulas() -> Dict[str, Dict[str, List[Dict[str, Any]]]]:
        base = FormulaEngine.default_formulas()
        p = get_formulas_path()
        if not p.is_file():
            return base
        try:
            with open(p, "r", encoding="utf-8") as f:
                saved = json.load(f)
            if isinstance(saved, dict):
                for dom, groups in saved.items():
                    if dom in base and isinstance(groups, dict):
                        for grp, rules in groups.items():
                            if isinstance(rules, list):
                                # Smoothly migrate legacy v1 equipment._default sell_price="orig" placeholder.
                                if dom == "equipment" and grp == "_default":
                                    migrated = []
                                    for r in rules:
                                        if (
                                            isinstance(r, dict)
                                            and r.get("target") == "sell_price"
                                            and str(r.get("expr", "")).strip() == "orig"
                                        ):
                                            migrated.append(copy.deepcopy(base["equipment"]["_default"][-1]))
                                        else:
                                            migrated.append(r)
                                    base[dom][grp] = migrated
                                else:
                                    base[dom][grp] = rules
        except Exception:
            pass
        return base

    @staticmethod
    def save_formulas(formulas: Dict[str, Dict[str, List[Dict[str, Any]]]]) -> None:
        p = get_formulas_path()
        p.parent.mkdir(parents=True, exist_ok=True)
        tmp = p.with_name(p.name + ".tmp")
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(formulas, f, ensure_ascii=False, indent=2)
        os.replace(tmp, p)

    @staticmethod
    def reset_formulas() -> Dict[str, Dict[str, List[Dict[str, Any]]]]:
        p = get_formulas_path()
        if p.is_file():
            p.unlink()
        return FormulaEngine.default_formulas()

    @staticmethod
    def reset_formula_group(
        formulas: Dict[str, Dict[str, List[Dict[str, Any]]]],
        domain: str,
        anchor_field: str,
    ) -> Dict[str, Dict[str, List[Dict[str, Any]]]]:
        grp = FormulaEngine.anchor_group(domain, anchor_field)
        defaults = FormulaEngine.default_formulas()
        if domain in defaults and grp in defaults[domain]:
            formulas.setdefault(domain, {})[grp] = copy.deepcopy(defaults[domain][grp])
        return formulas

    @staticmethod
    def anchor_group(domain: str, anchor_field: str) -> str:
        if domain == "monster":
            if anchor_field in ("status.hp", "status.max_hp"):
                return "hp"
            if anchor_field in ("status.mp", "status.max_mp"):
                return "mp"
            if anchor_field == "level":
                return "level"
            if anchor_field.startswith("reward."):
                return "reward"
            return "_default"
        if domain == "character":
            if anchor_field in ("level", "status.level"):
                return "level"
            if anchor_field in ("status.hp", "status.max_hp"):
                return "hp"
            if anchor_field in ("status.mp", "status.max_mp"):
                return "mp"
            return "_default"
        if domain in ("equipment", "item"):
            if anchor_field == "price":
                return "price"
            if anchor_field == "sell_price":
                return "sell_price"
            return "_default"
        return "_default"

    @staticmethod
    def _record_trade_flags(baseline_rec: Dict[str, Any], domain: str) -> Tuple[bool, bool]:
        """Returns (can_buy, can_sell) mirroring Godot ItemData / EquipmentData rules."""
        if domain not in ("equipment", "item"):
            return True, True
        cat = str(baseline_rec.get("category") or baseline_rec.get("item_category") or "normal").strip().lower()
        sub = str(baseline_rec.get("sub_category") or "").strip().lower()
        default_trade = (cat != "important") if domain == "item" else True
        tradeable = bool(baseline_rec["tradeable"]) if isinstance(baseline_rec.get("tradeable"), bool) else default_trade
        buyable = bool(baseline_rec["buyable"]) if isinstance(baseline_rec.get("buyable"), bool) else tradeable
        sellable = bool(baseline_rec["sellable"]) if isinstance(baseline_rec.get("sellable"), bool) else tradeable

        can_buy = tradeable and buyable
        can_sell = tradeable and sellable
        if cat == "important" or sub in ("story", "chapter", "legend_tail"):
            if baseline_rec.get("tradeable") is not True:
                can_buy = False
                can_sell = False
        pr = baseline_rec.get("price")
        sp = baseline_rec.get("sell_price")
        if domain == "equipment" and (pr is None or pr == 0) and (sp is None or sp == 0):
            if baseline_rec.get("buyable") is not True:
                can_buy = False
            if baseline_rec.get("sellable") is not True:
                can_sell = False
        if domain == "item" and (pr is None or pr == 0) and baseline_rec.get("buyable") is not True:
            can_buy = False
        return can_buy, can_sell

    @staticmethod
    def rules_for(
        formulas: Dict[str, Dict[str, List[Dict[str, Any]]]],
        domain: str,
        anchor_field: str,
    ) -> List[Dict[str, Any]]:
        grp = FormulaEngine.anchor_group(domain, anchor_field)
        dom_map = formulas.get(domain, {})
        rules = copy.deepcopy(dom_map.get(grp, dom_map.get("_default", [])))

        # Ensure exact pair target matches anchor direction (hp -> max_hp or max_hp -> hp).
        mate = PAIR_MAP.get(anchor_field)
        if mate:
            for r in rules:
                if r.get("target") in (anchor_field, mate):
                    r["target"] = mate
        return rules

    @staticmethod
    def expand_rules_for_record(
        baseline_rec: Dict[str, Any],
        domain: str,
        anchor_field: str,
        rules: Sequence[Dict[str, Any]],
    ) -> List[Dict[str, Any]]:
        """Expands wildcard rules like 'status.*' while letting explicit rules override wildcards."""
        can_buy, can_sell = FormulaEngine._record_trade_flags(baseline_rec, domain)
        explicit_targets = {
            str(r.get("target", ""))
            for r in rules
            if str(r.get("target", "")) and str(r.get("target", "")) != "status.*"
        }
        expanded: List[Dict[str, Any]] = []
        seen: set[str] = {anchor_field}

        for r in rules:
            tgt = str(r.get("target", ""))
            if not tgt:
                continue
            if tgt == "status.*":
                st = baseline_rec.get("status")
                if isinstance(st, dict):
                    for sk, sv in st.items():
                        fp = f"status.{sk}"
                        if fp in seen or fp in explicit_targets:
                            continue
                        if not isinstance(sv, (int, float)) or isinstance(sv, bool):
                            continue
                        # Preserve negative/zero status values instead of clamping to >=1.
                        if sv <= 0 and fp not in PAIR_MAP:
                            continue
                        nr = copy.deepcopy(r)
                        nr["target"] = fp
                        expanded.append(nr)
                        seen.add(fp)
            else:
                if tgt in seen:
                    continue
                if tgt == "price" and not can_buy:
                    continue
                if tgt == "sell_price" and not can_sell:
                    continue
                ov = _get_num(baseline_rec, tgt)
                if ov is None:
                    continue
                if ov <= 0 and tgt not in PAIR_MAP.values() and tgt != "sell_price":
                    continue
                expanded.append(copy.deepcopy(r))
                seen.add(tgt)
        return expanded

    @staticmethod
    def evaluate_record(
        baseline_rec: Dict[str, Any],
        domain: str,
        anchor_field: str,
        new_anchor_val: float,
        *,
        formulas: Optional[Dict[str, Dict[str, List[Dict[str, Any]]]]] = None,
        override_rules: Optional[Sequence[Dict[str, Any]]] = None,
        include_rewards_or_price: bool = True,
        gentle_speed: bool = True,
    ) -> Tuple[List[Tuple[str, Any, Any, str]], List[Tuple[str, str]]]:
        """Evaluates all linked target fields against baseline_rec (zero drift)."""
        if not isinstance(baseline_rec, dict) or domain not in ("monster", "character", "equipment", "item"):
            return [], []

        base_anchor = _get_num(baseline_rec, anchor_field)
        if base_anchor is None:
            return [], []

        f_map = formulas if formulas is not None else FormulaEngine.load_formulas()
        raw_rules = list(override_rules) if override_rules is not None else FormulaEngine.rules_for(f_map, domain, anchor_field)
        expanded = FormulaEngine.expand_rules_for_record(baseline_rec, domain, anchor_field, raw_rules)

        base_f = float(base_anchor)
        val_f = float(new_anchor_val)
        delta_f = val_f - base_f
        ratio_f = (val_f / base_f) if base_f > 0 else 1.0

        changes: List[Tuple[str, Any, Any, str]] = []
        errors: List[Tuple[str, str]] = []

        orig_price_raw = _get_num(baseline_rec, "price")
        orig_price_f = float(orig_price_raw) if orig_price_raw is not None else 0.0
        new_price_f = val_f if anchor_field == "price" else orig_price_f

        for rule in expanded:
            if not rule.get("enabled", True):
                continue
            tgt = str(rule["target"])
            if not include_rewards_or_price and (tgt.startswith("reward.") or tgt in ("price", "sell_price")):
                continue
            orig_val = _get_num(baseline_rec, tgt)
            if orig_val is None:
                continue

            expr = str(rule.get("expr", "orig"))
            if not gentle_speed and tgt == "status.speed":
                if "(1 + (ratio - 1) * 0.5)" in expr:
                    expr = expr.replace("(1 + (ratio - 1) * 0.5)", "ratio")
                elif "(1 + (ratio - 1) * 0.35)" in expr:
                    expr = expr.replace("(1 + (ratio - 1) * 0.35)", "ratio")
                elif "(ratio ** 0.25)" in expr:
                    expr = expr.replace("(ratio ** 0.25)", "(ratio ** 0.60)")

            env = {
                "val": val_f,
                "base": base_f,
                "delta": delta_f,
                "ratio": ratio_f,
                "orig": float(orig_val),
                "price_orig": orig_price_f,
                "price_new": new_price_f,
            }
            res, err = eval_formula(expr, env)
            if err is not None or res is None:
                errors.append((tgt, err or "计算失败"))
                continue

            min_v = rule.get("min_val", 0)
            max_v = rule.get("max_val")
            if min_v is not None:
                res = max(float(min_v), res)
            if max_v is not None:
                res = min(float(max_v), res)

            nv = _preserve_num(orig_val, res)
            if tgt == "price":
                new_price_f = float(nv)
            if nv != orig_val:
                changes.append((tgt, orig_val, nv, expr))

        return changes, errors
