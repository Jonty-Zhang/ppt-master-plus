#!/usr/bin/env python3
"""PPT Master - Protected phrase and native text frame regressions.

Usage:
    python3 -m unittest tests.test_competition_text

Examples:
    Run from the scripts directory.

Dependencies:
    Standard library and PPT Master's native SVG converter.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from competition_text import plan_text  # noqa: E402
from svg_to_pptx.drawingml.converter import convert_svg_to_slide_shapes  # noqa: E402


STYLE = dict(x=72, y=94, size=26, dy=39, max_width=270, family='Source Han Sans CN')


class TextPlanningTests(unittest.TestCase):
    def test_overlapping_repeated_terms_and_cjk_punctuation(self) -> None:
        sentence = '首次定位 28 ms，第二次定位 28 ms。'
        result = plan_text(sentence, keep_together=['首次定位 28', '28 ms'], **STYLE)
        self.assertIn('首次定位 28 ms，', result['lines'])
        self.assertEqual(sum(line.count('28 ms') for line in result['lines']), 2)
        self.assertEqual(''.join(result['lines']), sentence)
        for line, width in zip(result['lines'], result['widths']):
            self.assertNotIn(line[0], '，。')
            self.assertLessEqual(width, STYLE['max_width'])

    def test_long_english_term_stays_whole_and_short_tail_avoided(self) -> None:
        data = plan_text('allowing RGB-D 型号，完整保留。', **STYLE)
        self.assertTrue(any('allowing' in line for line in data['lines']))
        self.assertTrue(any('RGB-D' in line for line in data['lines']))
        balanced = plan_text('一二三四五六七八九十零', **STYLE)
        self.assertEqual(len(balanced['lines']), 2)
        self.assertGreaterEqual(min(map(len, balanced['lines'])), 5)

    def test_xml_escape_and_exact_text_in_a_single_box(self) -> None:
        phrase = 'A & B < 12'
        result = plan_text(phrase, **STYLE)
        self.assertEqual(''.join(ET.fromstring(result['svg']).itertext()), phrase)
        self.assertIn('&amp;', result['svg'])
        self.assertIn('&lt;', result['svg'])

    def test_cli_multiline_converts_to_one_editable_shape(self) -> None:
        output = subprocess.check_output([
            sys.executable, str(SCRIPTS_DIR / 'competition_text.py'),
            '采样从 0 ms 开始，两次采到波峰', '--family', 'Source Han Serif CN',
            '--size', '40', '--max-width', '380', '--x', '72', '--y', '94',
            '--dy', '58', '--keep-together', '0 ms',
        ], text=True, encoding='utf-8')
        data = json.loads(output)
        self.assertEqual(data['lines'], ['采样从 0 ms 开始，', '两次采到波峰'])
        self.assertEqual(data['bounds']['height'], 106)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            svg = root / '01_result.svg'
            svg.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 720">'
                + data['svg'] + '</svg>', encoding='utf-8',
            )
            xml, *_ = convert_svg_to_slide_shapes(
                svg, resource_root=root, verbose=False, primary_language='zh-CN',
            )
            box, = ET.fromstring(xml).findall('.//{*}txBody')
            self.assertEqual(''.join(e.text for e in box.findall('.//{*}t')), ''.join(data['lines']))
            self.assertTrue(box.findall('.//{*}br') or len(box.findall('{*}p')) == 2)

    def test_recompose_instead_of_splitting_or_shrinking(self) -> None:
        for overrides in (
            {'keep_together': ['']}, {'keep_together': ['30 ms']},
            {'keep_together': ['28 ms'], 'max_width': 60},
            {'height': 30}, {'max_width': 130, 'dy': 10}, {'family': ''}, {'size': float('nan')},
        ):
            with self.subTest(overrides=overrides), self.assertRaises(ValueError):
                plan_text('首次定位 28 ms，第二次定位 28 ms。', **{**STYLE, **overrides})

    def test_no_silent_normalization_or_invalid_xml(self) -> None:
        for sample in ('', 'A  B', 'C\nD', 'ABC\0XY'):
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                plan_text(sample, **STYLE)
