#!/usr/bin/env python3
"""PPT Master - Trace a preset before placing a moving object and its labels.

See extensions/competition-defense/tools.md for path and clearance semantics.

Usage:
    python3 scripts/competition_motion.py --trace-path NAME --canvas W H --bounds X Y W H

Examples:
    python3 scripts/competition_motion.py --trace-path path_arc_up --canvas 1280 720 \
        --bounds 440 326 80 48 --avoid 520 210 240 56

Dependencies:
    Standard library, PPT Master's animation registry and native SVG path parser.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from console_encoding import configure_utf8_stdio  # noqa: E402
from pptx_animations import NATIVE_ANIMATIONS, PML_NS, _format_decimal, _qn  # noqa: E402


def trace_motion_path(
    effect: str, canvas: Sequence[float], bounds: Sequence[float],
) -> dict[str, Any]:
    """Project one bundled relative path onto the moving object's visual center."""
    from svg_to_pptx.drawingml.paths import (
        parse_svg_path,
        svg_path_to_absolute,
        transform_path_commands,
    )

    spec = NATIVE_ANIMATIONS.get(effect)
    if not spec or spec['category'] != 'path':
        raise ValueError('expected a canonical path_* preset from pptx_animations.py --list')
    width, height = canvas
    x, y, w, h = bounds
    if not all(math.isfinite(v) for v in (*canvas, *bounds)) or min(width, height, w, h) <= 0:
        raise ValueError('use finite coordinates and positive canvas and object dimensions')

    row = ET.fromstring(spec['rowXml'])
    motion = row.find('.//' + _qn(PML_NS, 'animMotion'))
    if motion is None or motion.get('origin') != 'layout' or motion.get('pathEditMode') != 'relative':
        raise ValueError('expected a layout-relative PowerPoint motion path')
    # The shipped presets start at (0, 0). Office E ends an open path; Z closes
    # one. The remaining M/L/C and relative l/c match the SVG command grammar.
    raw = motion.get('path', '').strip()
    commands = svg_path_to_absolute(parse_svg_path(raw.removesuffix('E').strip()))
    if (
        not commands or commands[0].cmd != 'M' or commands[0].args != [0, 0]
        or any(c.cmd not in {'L', 'C', 'Z'} for c in commands[1:])
    ):
        raise ValueError('unsupported preset geometry')
    path = transform_path_commands(commands, (width, 0, 0, height, x + w / 2, y + h / 2))

    # The convex hull of a cubic's control points contains its entire curve.
    # This envelope can overestimate the space required, but never samples past
    # a narrow excursion. Include the object's full footprint, not just its tip.
    xs = [v for c in path for v in c.args[::2]]
    ys = [v for c in path for v in c.args[1::2]]
    left, top = min(xs) - w / 2, min(ys) - h / 2
    right, bottom = max(xs) + w / 2, max(ys) + h / 2
    if not all(math.isfinite(v) for v in (left, top, right, bottom, right - left, bottom - top)):
        raise ValueError('path exceeds representable coordinates')
    end_x, end_y = path[0].args if path[-1].cmd == 'Z' else path[-1].args[-2:]
    guide = ' '.join(
        ' '.join([c.cmd, *map(_format_decimal, c.args)])
        for c in path
    )
    return {
        'effect': effect,
        'guide_d': guide,
        'landing_bounds': [end_x - w / 2, end_y - h / 2, w, h],
        'sweep_bounds': [left, top, right - left, bottom - top],
        'sweep_inside_canvas': left >= 0 and top >= 0 and right <= width and bottom <= height,
    }


def _overlaps(sweep: Sequence[float], avoid: Sequence[float]) -> bool:
    left, top, width, height = sweep
    x, y, w, h = avoid
    if not all(math.isfinite(v) for v in (*avoid, x + w, y + h)) or w <= 0 or h <= 0:
        raise ValueError('excluded boxes must be finite with positive dimensions')
    return left < x + w and left + width > x and top < y + h and top + height > y


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Print a static guide, landing box and conservative clearance check (JSON).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument('--trace-path', required=True, help='Canonical path_* effect.')
    parser.add_argument('--canvas', nargs=2, type=float, required=True, metavar=('W', 'H'),
                        help='Slide width and height in viewBox units.')
    parser.add_argument('--bounds', nargs=4, type=float, required=True, metavar=('X', 'Y', 'W', 'H'),
                        help='Initial visual bounds of the complete moving object.')
    parser.add_argument('--avoid', nargs=4, type=float, action='append', default=[],
                        metavar=('X', 'Y', 'W', 'H'), help='Keep-out region on the slide; repeatable.')
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        trace = trace_motion_path(args.trace_path, args.canvas, args.bounds)
        trace['possible_overlaps'] = [
            index for index, box in enumerate(args.avoid, start=1)
            if _overlaps(trace['sweep_bounds'], box)
        ]
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(trace, allow_nan=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
