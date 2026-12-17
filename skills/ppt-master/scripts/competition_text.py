#!/usr/bin/env python3
"""PPT Master - Plan balanced visual lines for one editable heading or paragraph.

See extensions/competition-defense/tools.md for scope and examples.

Usage:
    python3 scripts/competition_text.py TEXT --family FACE --size PX --max-width W \
        --x X --y Y --dy LEADING [--height H] [--keep-together PHRASE ...]

Examples:
    python3 scripts/competition_text.py "采样从 0 ms 开始，两次采到波峰" \
        --family "Source Han Serif CN" --size 40 --max-width 380 \
        --x 72 --y 94 --dy 58 --keep-together "0 ms"

Dependencies:
    Standard library and the existing text_measure DrawingML estimator.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from xml.etree import ElementTree as ET


_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from console_encoding import configure_utf8_stdio  # noqa: E402
from text_measure import (  # noqa: E402
    _bounded_float,
    _positive_float,
    _preferred_break_after,
    _protected_units,
    measure_text,
    text_box,
)


def _units(text: str, phrases: list[str]) -> list[str]:
    """Merge lexical units, never undo punctuation, grapheme or word protection."""
    if not text or text != ' '.join(text.split()):
        raise ValueError('supply one nonempty paragraph with single spaces (no manual breaks)')
    if len(text) > 512:
        raise ValueError('plan one short paragraph at a time (at most 512 characters)')

    blocked: set[int] = set()
    for phrase in phrases:
        if not phrase or phrase != phrase.strip() or phrase not in text:
            raise ValueError(f'expected an exact nonempty phrase in the supplied text: {phrase!r}')
        start = text.find(phrase)
        while start >= 0:
            blocked.update(range(start + 1, start + len(phrase)))
            start = text.find(phrase, start + 1)  # Include overlapping matches.

    merged: list[str] = []
    offset = 0
    for unit in _protected_units(text):
        if offset in blocked:
            merged[-1] += unit
        else:
            merged.append(unit)
        offset += len(unit)
    if len(merged) > 160:
        raise ValueError('recompose or plan separate paragraphs (over 160 break opportunities)')
    return merged


def _balance(
    units: list[str], size: float, family: str, weight: str, max_width: float,
) -> tuple[list[str], list[float]]:
    """Minimize line count, then prefer even lengths and complete clauses."""
    n = len(units)
    costs = [(0, 0.0)] * (n + 1)
    next_line: dict[int, tuple[int, str, float]] = {}
    for start in reversed(range(n)):
        for end in range(start + 1, n + 1):
            line = ''.join(units[start:end]).lstrip()
            width = measure_text(line, size=size, family=family, weight=weight)
            if width > max_width or not math.isfinite(width):
                if end == start + 1:
                    raise ValueError(f'{line!r} does not fit; widen its frame or revise the layout')
                break
            # The penalty is dimensionless. A short final line is conspicuous;
            # a clause break can beat a small difference in visual width.
            fill = width / max_width
            penalty = (1 - fill) ** 2
            if end == n and start and fill < 0.35:
                penalty += 0.5
            if end != n and _preferred_break_after(line):
                penalty -= 0.12
            count, cost = costs[end]
            candidate = count + 1, penalty + cost
            if start not in next_line or candidate < costs[start]:
                costs[start] = candidate
                next_line[start] = end, line, width

    lines, widths = [], []
    start = 0
    while start < n:
        start, line, width = next_line[start]
        lines.append(line)
        widths.append(width)
    return lines, widths


def plan_text(
    text: str, *, x: float, y: float, size: float, dy: float, max_width: float,
    family: str, weight: str = 'normal', height: float | None = None,
    keep_together: list[str] | None = None,
) -> dict[str, object]:
    """Suggest a single SVG text element and report its estimated visual bounds."""
    if not family.strip() or weight not in ('normal', 'bold'):
        raise ValueError('supply a font family and normal or bold weight')
    if not all(math.isfinite(v) for v in (x, y, size, dy, max_width)) or min(size, dy, max_width) <= 0:
        raise ValueError('use finite coordinates and positive size, line advance and width')
    if height is not None and (not math.isfinite(height) or height <= 0):
        raise ValueError('height must be positive and finite')
    units = _units(text, keep_together or [])
    lines, widths = _balance(units, size, family, weight, max_width)
    bounds = text_box(x=x, baseline_y=y, size=size, dy=dy, lines=len(lines),
                      width=max(widths), anchor='start')
    if not all(math.isfinite(v) for v in bounds.values()):
        raise ValueError('text exceeds representable coordinates')
    if height is not None and bounds['height'] > height:
        raise ValueError(f"estimated height {bounds['height']:.2f} exceeds slot; recompose the page")
    if len(lines) > 1 and dy < size:
        raise ValueError('line advance below font size; widen the slot or add leading')

    node = ET.Element('text', {
        'x': str(x), 'y': str(y), 'font-size': str(size),
        'font-family': family, 'font-weight': weight,
    })
    for index, line in enumerate(lines):
        span = ET.SubElement(node, 'tspan', x=str(x), dy=str(dy) if index else '0')
        span.text = line
    svg = ET.tostring(node, encoding='unicode')
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise ValueError('text or font family contains an invalid XML character') from exc
    return {'lines': lines, 'widths': widths, 'bounds': bounds, 'svg': svg}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Suggest one editable SVG text frame with protected phrases (JSON).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument('text', help='One heading or paragraph, without manual breaks.')
    parser.add_argument('--family', required=True, help='Approved font stack.')
    parser.add_argument('--weight', choices=('normal', 'bold'), default='normal')
    parser.add_argument('--size', type=_positive_float, required=True, help='Font size.')
    parser.add_argument('--x', type=_bounded_float, required=True, help='Left edge.')
    parser.add_argument('--y', type=_bounded_float, required=True, help='First baseline.')
    parser.add_argument('--dy', type=_positive_float, required=True, help='Baseline interval.')
    parser.add_argument('--max-width', type=_positive_float, required=True, help='Available width.')
    parser.add_argument('--height', type=_positive_float, help='Available block height.')
    parser.add_argument('--keep-together', action='append', default=[], metavar='PHRASE',
                        help='Preserve every occurrence on one line; repeat to protect more phrases.')
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        data = plan_text(**vars(args))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(data, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
