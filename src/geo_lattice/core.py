"""地格核心算子：空间格网。铭文：地分其格，物归其位。"""
from __future__ import annotations
from typing import Any, Dict, List, Tuple

_GRID: Dict[Tuple[int, int], List[Any]] = {}
_SIZE: Tuple[int, int] = (0, 0)


def lattice(width: int, height: int) -> Dict[str, Any]:
    """建格：划定范围，清空旧格。"""
    global _GRID, _SIZE
    if width <= 0 or height <= 0:
        return {"ok": False, "reason": "bad_size"}
    _GRID, _SIZE = {}, (width, height)
    return {"ok": True, "cells": width * height}


def place(x: int, y: int, item: Any) -> Dict[str, Any]:
    """落位：物按坐标入格；越界拒绝。"""
    if not (0 <= x < _SIZE[0] and 0 <= y < _SIZE[1]):
        return {"ok": False, "reason": "out_of_bounds"}
    _GRID.setdefault((x, y), []).append(item)
    return {"ok": True, "cell_count": len(_GRID[(x, y)])}


def cell_at(x: int, y: int) -> Dict[str, Any]:
    """查格：按坐标取格中物；越界如实说。"""
    if not (0 <= x < _SIZE[0] and 0 <= y < _SIZE[1]):
        return {"ok": False, "reason": "out_of_bounds", "items": []}
    return {"ok": True, "items": list(_GRID.get((x, y), []))}


DISPATCH = {"lattice": lattice, "place": place, "cell_at": cell_at}
TOOLS_META = {
    "lattice": {"desc": "建格（划定范围）", "schema": {"type": "object", "properties": {"width": {"type": "integer"}, "height": {"type": "integer"}}, "required": ["width", "height"]}},
    "place": {"desc": "物按坐标入格", "schema": {"type": "object", "properties": {"x": {"type": "integer"}, "y": {"type": "integer"}, "item": {}}, "required": ["x", "y", "item"]}},
    "cell_at": {"desc": "按坐标查格", "schema": {"type": "object", "properties": {"x": {"type": "integer"}, "y": {"type": "integer"}}, "required": ["x", "y"]}},
}
