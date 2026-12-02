"""Разбор цвета детали: одна функция на весь Datum.

Прежде разбор был скопирован трижды и вёл себя по-разному: glb умел краткую
запись `#abc` и мусор, `viz/render` на неверной длине отдавал серый, а
`ops_window` и `ops_guide` падали с `ValueError` на `int("", 16)`. Деталь с
`color="#f00"` рисовалась в GLB и PNG, но `scene_view` отвечал ошибкой.

Правило одно: непонятный цвет — серый по умолчанию, а не падение. Цвет —
украшение, и он не повод не показать деталь.
"""

from __future__ import annotations

import re

__all__ = ["DEFAULT_COLOR", "parse_color", "rgb255"]

#: Серый по умолчанию: тот же, что у детали без цвета.
DEFAULT_COLOR = "#9aa4b2"

#: Цвет — ровно шесть шестнадцатеричных знаков, без знака и подчёркиваний.
_HEX6 = re.compile(r"[0-9a-fA-F]{6}")


def parse_color(color: str | None) -> str:
    """Строка `#rgb` / `#rrggbb` (с решёткой или без) — канонический вид.

    Всё непонятное даёт `DEFAULT_COLOR`: цвет приходит из скрипта детали, и
    ронять из-за него показ незачем.
    """
    value = (color or "").strip().lstrip("#")
    if len(value) == 3:
        value = "".join(c * 2 for c in value)
    # `int(x, 16)` пропускает знак и подчёркивания («+fffff», «ff_fff»), поэтому
    # проверка — ровно шесть шестнадцатеричных знаков.
    if not _HEX6.fullmatch(value):
        return DEFAULT_COLOR
    return "#" + value.lower()


def rgb255(color: str | None) -> tuple[int, int, int]:
    """Цвет как три числа 0…255 — для растеризации и сравнений."""
    value = parse_color(color).lstrip("#")
    return (int(value[0:2], 16), int(value[2:4], 16), int(value[4:6], 16))
