#!/usr/bin/env python3
"""PPT Master - Protected-image placement regressions.

Usage:
    python3 -m unittest tests.test_competition_image

Examples:
    Run from the scripts directory.

Dependencies:
    Standard library, Pillow and the native SVG converter.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from competition_image import place_image  # noqa: E402
from svg_to_pptx.drawingml.converter import convert_svg_to_slide_shapes  # noqa: E402


NS = {
    'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
    'p': 'http://schemas.openxmlformats.org/presentationml/2006/main',
}


def _cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / 'competition_image.py'), *args],
        capture_output=True, text=True, encoding='utf-8', check=False,
    )


def _picture(source: tuple[int, int], frame: tuple[int, int, int, int], aspect: str) -> ET.Element:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        with Image.new('RGB', source, 'white') as image:
            image.save(root / 'portrait.png')
        x, y, w, h = frame
        svg = root / '01_subject.svg'
        svg.write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720">'
            f'<image href="portrait.png" x="{x}" y="{y}" width="{w}" height="{h}" '
            f'preserveAspectRatio="{aspect}"/></svg>', encoding='utf-8',
        )
        xml, *_rest = convert_svg_to_slide_shapes(svg, resource_root=root)
        picture, = ET.fromstring(xml).findall('.//p:pic', NS)
        return picture


class ImageFrameTests(unittest.TestCase):
    def test_no_crop_portrait_becomes_a_fitted_native_picture(self) -> None:
        result = _cli(
            '--source', '360', '720', '--frame', '80', '120', '640', '480',
            '--anchor', 'xMinYMid', '--subject', '30', '60', '300', '180',
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data['picture'], [80, 120, 240, 480])
        self.assertEqual(data['subjects_on_slide'], [[100, 160, 200, 120]])
        picture = _picture((360, 720), (80, 120, 640, 480), data['preserveAspectRatio'])
        self.assertIsNone(picture.find('p:blipFill/a:srcRect', NS))
        ext = picture.find('p:spPr/a:xfrm/a:ext', NS)
        self.assertEqual(int(ext.get('cx')) * 2, int(ext.get('cy')))
        self.assertEqual(int(ext.get('cy')), 480 * 9525)

    def test_left_subject_changes_native_crop_and_leader_position(self) -> None:
        data = place_image(
            (900, 600), (40, 80, 300, 300), subjects=[(20, 40, 260, 500)], crop='adaptive',
        )
        self.assertEqual(data['preserveAspectRatio'], 'xMinYMid slice')
        self.assertEqual(data['subjects_on_slide'], [(50, 100, 130, 250)])
        picture = _picture((900, 600), (40, 80, 300, 300), data['preserveAspectRatio'])
        crop = picture.find('p:blipFill/a:srcRect', NS)
        self.assertEqual(tuple(int(crop.get(side)) for side in 'ltrb'), (0, 0, 33333, 0))

    def test_tall_subject_at_bottom(self) -> None:
        result = place_image(
            (600, 1200), (60, 90, 400, 200), subjects=[(90, 1050, 120, 90)], crop='adaptive',
        )
        self.assertEqual(result['preserveAspectRatio'], 'xMidYMax slice')
        self.assertEqual(result['visible_source'], (0, 900, 600, 300))
        self.assertEqual(result['subjects_on_slide'], [(120, 190, 80, 60)])

    def test_unknown_or_distinct_edge_subjects_require_meet(self) -> None:
        for subjects in ([], [(10, 0, 100, 80), (850, 0, 50, 80)]):
            with self.subTest(subjects=subjects):
                result = place_image(
                    (900, 600), (0, 0, 200, 200), subjects=subjects, crop='adaptive',
                )
                self.assertEqual(result['preserveAspectRatio'], 'xMidYMid meet')
                self.assertEqual(result['visible_source'], (0, 0, 900, 600))

    def test_native_crop_rounding_must_not_cut_a_subject(self) -> None:
        # The ideal center crop is [100, 500]; DrawingML starts at 100.002.
        result = place_image(
            (600, 400), (0, 0, 400, 400), subjects=[(100, 0, 400, 400)], crop='adaptive',
        )
        self.assertEqual(result['preserveAspectRatio'], 'xMidYMid meet')

    def test_reject_invalid_inputs(self) -> None:
        for args in (
            ['--subject', '-1', '0', '2', '1'], ['--subject', '0', '2', '2', '8'],
            ['--subject', '0', '0', '0', '2'], ['--frame', 'nan', '0', '1', '1'],
            ['--source', '0', '9'], ['--anchor', 'none'],
        ):
            with self.subTest(args=args):
                result = _cli('--source', '9', '9', '--frame', '0', '0', '1', '1', *args)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(result.stdout)
                self.assertNotIn('Traceback', result.stderr)
