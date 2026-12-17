#!/usr/bin/env python3
"""PPT Master - Protect a subject and place its annotations in a picture frame.

See extensions/competition-defense/tools.md for safe cropping and callouts.

Usage:
    python3 scripts/competition_image.py --source W H --frame X Y W H [options]

Examples:
    python3 scripts/competition_image.py --source 360 720 --frame 80 120 640 480
    python3 scripts/competition_image.py --source 900 600 --frame 40 80 300 300 \
        --crop adaptive --subject 20 40 260 500

Dependencies:
    Standard library and PPT Master's DrawingML image geometry.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from console_encoding import configure_utf8_stdio  # noqa: E402
from svg_to_pptx.drawingml.elements import _compute_slice_src_rect  # noqa: E402
from svg_to_pptx.drawingml.utils import PROJECT_IMAGE_ASPECT_RATIO_ANCHORS as ANCHORS  # noqa: E402


Box = tuple[float, float, float, float]


def _safe_crop(
    source: tuple[int, int], frame: Box, anchor: str, subjects: list[Box],
) -> Box | None:
    """Require the whole subject in both the SVG window and the rounded PPTX crop."""
    sw, sh = source
    _, _, w, h = frame
    scale = max(w / sw, h / sh)
    vw, vh = w / scale, h / scale
    ax, ay = ANCHORS[anchor]
    vx, vy = (sw - vw) * ax, (sh - vh) * ay
    crop = _compute_slice_src_rect(sw, sh, w, h, anchor)
    if not crop:
        return None

    left, top, right, bottom = crop
    for x, y, width, height in subjects:
        if (
            x < max(vx, sw * left / 100000) - 1e-8
            or y < max(vy, sh * top / 100000) - 1e-8
            or x + width > min(vx + vw, sw * (100000 - right) / 100000) + 1e-8
            or y + height > min(vy + vh, sh * (100000 - bottom) / 100000) + 1e-8
        ):
            return None
    return vx, vy, vw, vh


def place_image(
    source: tuple[int, int], frame: Box, *, subjects: list[Box],
    crop: str = 'no-crop', anchor: str = 'xMidYMid',
) -> dict[str, object]:
    """Resolve an unclipped, unrotated image; all boxes are (x, y, width, height)."""
    sw, sh = source
    x, y, w, h = frame
    if not (0 < sw <= 2**31 - 1 and 0 < sh <= 2**31 - 1):
        raise ValueError('source dimensions must be positive 32-bit pixel counts')
    if not all(math.isfinite(v) for v in frame) or w <= 0 or h <= 0:
        raise ValueError('frame coordinates must be finite and dimensions positive')
    if crop not in ('no-crop', 'adaptive') or anchor not in ANCHORS:
        raise ValueError('invalid crop policy or anchor')
    for sx, sy, width, height in subjects:
        if not (0 <= sx < sx + width <= sw and 0 <= sy < sy + height <= sh):
            raise ValueError('every subject must have positive area inside the source')

    ax, ay = ANCHORS[anchor]
    scale = min(w / sw, h / sh)
    pw, ph = sw * scale, sh * scale
    if not (pw > 0 and ph > 0 and math.isfinite(x + w) and math.isfinite(y + h)):
        raise ValueError('frame is outside representable coordinates')
    picture = x + (w - pw) * ax, y + (h - ph) * ay, pw, ph
    window = 0, 0, sw, sh
    mode = 'meet'
    reason = 'no-crop policy'
    if crop == 'adaptive' and not subjects:
        reason = 'unknown subject; keep the complete image'
    elif crop == 'adaptive':
        reason = 'no safe aligned crop; keep the complete image'
        if math.isclose(pw, w) and math.isclose(ph, h):
            reason = 'matching aspect ratio'
        else:
            def distance(key: str) -> float:
                bx, by = ANCHORS[key]
                return abs(ax - bx) + abs(ay - by)

            for key in sorted(ANCHORS, key=distance):
                candidate = _safe_crop(source, frame, key, subjects)
                if candidate is not None:
                    anchor, mode = key, 'slice'
                    picture, window = frame, candidate
                    reason = 'all subjects visible'
                    break

    px, py, pw, ph = picture
    vx, vy, vw, vh = window
    mapped = [
        (px + (sx - vx) / vw * pw, py + (sy - vy) / vh * ph, width / vw * pw, height / vh * ph)
        for sx, sy, width, height in subjects
    ]
    return {
        'preserveAspectRatio': f'{anchor} {mode}',
        'reason': reason,
        'picture': picture,
        'visible_source': window,
        'subjects_on_slide': mapped,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Print JSON placement and protected subjects for an unclipped SVG image.',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument('--source', nargs=2, type=int, required=True, metavar=('W', 'H'),
                        help='Measured source dimensions in pixels, after orientation.')
    parser.add_argument('--frame', nargs=4, type=float, required=True, metavar=('X', 'Y', 'W', 'H'),
                        help='Chosen frame in slide coordinates.')
    parser.add_argument('--subject', nargs=4, type=int, action='append', default=[],
                        metavar=('X', 'Y', 'W', 'H'), help='Protected source box in pixels; repeatable.')
    parser.add_argument('--crop', choices=('no-crop', 'adaptive'), default='no-crop',
                        help='Use adaptive only if cropping is allowed and filling the frame matters.')
    parser.add_argument('--anchor', choices=tuple(ANCHORS), default='xMidYMid',
                        help='Preferred SVG alignment, also used when a crop is unsafe.')
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        result = place_image(
            tuple(args.source), tuple(args.frame), subjects=[tuple(box) for box in args.subject],
            crop=args.crop, anchor=args.anchor,
        )
        print(json.dumps(result, allow_nan=False))
    except ValueError as exc:
        parser.error(str(exc))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
