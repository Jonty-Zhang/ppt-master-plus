#!/usr/bin/env python3
"""PPT Master - Motion guide geometry regressions.

Usage:
    python3 -m unittest tests.test_competition_motion

Examples:
    Run from the scripts directory.

Dependencies:
    Standard library and PPT Master's bundled motion presets.
"""

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from competition_motion import trace_motion_path  # noqa: E402
from pptx_animations import NATIVE_ANIMATIONS  # noqa: E402


class MotionPathTraceTests(unittest.TestCase):
    def test_arc_uses_canvas_axes_not_the_size_of_the_object(self) -> None:
        result = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / 'competition_motion.py'), '--trace-path', 'path_arc_up',
             '--canvas', '1280', '720', '--bounds', '300', '320', '80', '48'],
            capture_output=True, text=True, check=True,
        )
        trace = json.loads(result.stdout)
        self.assertEqual(trace['landing_bounds'], [620, 320, 80, 48])
        self.assertIn('M 340 344 L 425.76 315.2', trace['guide_d'])
        self.assertTrue(trace['guide_d'].endswith('L 660 344'))
        self.assertTrue(trace['sweep_inside_canvas'])
        self.assertAlmostEqual(trace['sweep_bounds'][1], 320 - 0.054 * 720)

    def test_every_shipped_path_projects_to_a_guide(self) -> None:
        for key, spec in NATIVE_ANIMATIONS.items():
            if spec['category'] == 'path':
                with self.subTest(preset=key):
                    trace = trace_motion_path(key, (1200, 800), (560, 380, 80, 40))
                    self.assertTrue(trace['guide_d'].startswith('M 600 400 '))
                    if trace['guide_d'].endswith('Z'):
                        self.assertEqual(trace['landing_bounds'], [560, 380, 80, 40])

    def test_relative_steps_accumulate_and_sweep_includes_edges(self) -> None:
        stairs = trace_motion_path('path_stairs_down', (1000, 500), (0, 0, 30, 20))
        self.assertIn('L 51 10 L 51 28 L 87 28', stairs['guide_d'])
        edge = trace_motion_path('path_right', (1000, 500), (720, 0, 40, 40))
        self.assertFalse(edge['sweep_inside_canvas'])
        self.assertEqual(edge['sweep_bounds'], [720, 0, 290, 40])

    def test_no_invalid_or_non_path_geometry(self) -> None:
        for effect, size in [('entrance_fade', 50), ('path_right', float('nan')), ('path_right', 0)]:
            with self.subTest(effect=effect, size=size), self.assertRaises(ValueError):
                trace_motion_path(effect, (1000, 500), (100, 100, size, 40))

    def test_full_object_not_just_center_is_kept_clear(self) -> None:
        args = [
            sys.executable, str(SCRIPTS_DIR / 'competition_motion.py'), '--trace-path', 'path_arc_up',
            '--canvas', '1280', '720', '--bounds', '440', '326', '80', '48',
            '--avoid', '520', '210', '240', '56', '--avoid', '828', '368', '6', '10',
        ]
        trace = json.loads(subprocess.check_output(args, text=True))
        self.assertEqual(trace['landing_bounds'], [760, 326, 80, 48])
        self.assertEqual(trace['possible_overlaps'], [2])
        bad = subprocess.run(args + ['--avoid', '10', '20', 'nan', '10'],
                             capture_output=True, text=True, check=False)
        self.assertEqual(bad.returncode, 2)
        self.assertFalse(bad.stdout)
        self.assertNotIn('Traceback', bad.stderr)
