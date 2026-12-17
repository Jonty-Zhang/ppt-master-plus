#!/usr/bin/env python3
"""PPT Master - Rehearsal read-back and still comparison regressions.

Usage:
    python3 -m unittest tests.test_competition_review

Examples:
    Run from the scripts directory.

Dependencies:
    Standard library and PPT Master's OOXML readers and timing writer.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile


SCRIPTS_DIR = Path(__file__).resolve().parents[1]
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from competition_review import review  # noqa: E402
from pptx_animations import create_sequence_timing_xml  # noqa: E402
from pptx_to_svg.ooxml_loader import NS  # noqa: E402


def _fixture(
    path: Path, *, with_motion: bool = False, label: str = '4 ms', image: bytes = b'same',
    nested: bool = False,
) -> Path:
    """Minimal reader fixture: slide9 precedes slide1 in presentation order."""
    attrs = f'xmlns:p="{NS["p"]}" xmlns:a="{NS["a"]}" xmlns:r="{NS["r"]}"'
    rel_root = '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    timing = create_sequence_timing_xml([dict(
        shape_id=2, effect='entrance_fade', trigger='on-click', duration=0.25, delay_ms=0,
    )]) if with_motion else ''
    name = '!!label' if with_motion else 'label'
    text = (
        f'<p:sp><p:nvSpPr><p:cNvPr id="2" name="{name}"/></p:nvSpPr>'
        f'<p:txBody><a:p><a:r><a:t>{label}</a:t></a:r></a:p></p:txBody></p:sp>'
    )
    if nested:
        text = '<p:grpSp><p:nvGrpSpPr><p:cNvPr id="8" name="g"/></p:nvGrpSpPr>' + text + '</p:grpSp>'
    picture = (
        '<p:pic><p:nvPicPr><p:cNvPr id="3" name="portrait"/></p:nvPicPr>'
        '<p:blipFill><a:blip r:embed="pic"/></p:blipFill></p:pic>'
    )
    with ZipFile(path, 'w') as archive:
        archive.writestr('ppt/presentation.xml', (
            f'<p:presentation {attrs}><p:sldIdLst><p:sldId id="256" r:id="first"/>'
            '<p:sldId id="257" r:id="second"/></p:sldIdLst></p:presentation>'
        ))
        archive.writestr('ppt/_rels/presentation.xml.rels', (
            rel_root + f'<Relationship Id="first" Type="{NS["r"]}/slide" Target="slides/slide9.xml"/>'
            f'<Relationship Id="second" Type="{NS["r"]}/slide" Target="slides/slide1.xml"/>'
            '</Relationships>'
        ))
        archive.writestr('ppt/slides/slide9.xml', (
            f'<p:sld {attrs}><p:cSld><p:spTree>{text}</p:spTree></p:cSld>{timing}</p:sld>'
        ))
        archive.writestr('ppt/slides/slide1.xml', (
            f'<p:sld {attrs}><p:cSld><p:spTree>{picture}</p:spTree></p:cSld></p:sld>'
        ))
        archive.writestr('ppt/slides/_rels/slide1.xml.rels', (
            rel_root + f'<Relationship Id="pic" Type="{NS["r"]}/image" Target="../media/1.png"/>'
            '</Relationships>'
        ))
        archive.writestr('ppt/media/1.png', image)
    return path


class RehearsalTests(unittest.TestCase):
    def test_checks_object_types_and_timing_in_actual_show_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            deck = _fixture(Path(tmp) / 'deck.pptx', with_motion=True)
            still = _fixture(Path(tmp) / 'still.pptx')
            before = deck.read_bytes()
            data = json.loads(subprocess.check_output([
                sys.executable, str(SCRIPTS_DIR / 'competition_review.py'), str(deck),
                '--still', str(still), '--text-on', '1', '4 ms', '--picture-on', '2',
                '--cue-on', '1', '!!label',
            ], text=True))
            self.assertEqual(data[0]['frames'], 1)
            self.assertEqual(data[0]['cues'][0]['trigger'], 'on-click')
            self.assertEqual(data[0]['cues'][0]['duration_ms'], 250)
            self.assertEqual(data[1]['pictures'], 1)
            self.assertNotIn('4 ms', str(data))
            self.assertEqual(deck.read_bytes(), before)

    def test_rejects_missing_evidence_or_nested_animation_targets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            deck = _fixture(Path(tmp) / 'deck.pptx')
            for options in (
                {'picture_on': [1]}, {'picture_on': [0]}, {'text_on': [['1', '8 ms']]},
                {'cue_on': [['1', 'label']]},
            ):
                with self.subTest(options=options), self.assertRaises(ValueError):
                    review(deck, **options)
            with self.assertRaises(ValueError):
                review(_fixture(deck, with_motion=True, nested=True))

    def test_rejects_different_text_image_or_animated_counterpart(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            deck = _fixture(Path(tmp) / 'deck.pptx', with_motion=True)
            for change in ({'with_motion': True}, {'label': '8 ms'}, {'image': b'changed'}):
                with self.subTest(change=change), self.assertRaises(ValueError):
                    review(deck, still=_fixture(Path(tmp) / 'still.pptx', **change))

    def test_invalid_archive_returns_an_actionable_cli_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            broken = Path(tmp) / 'invalid.pptx'
            broken.write_bytes(b'not a deck')
            result = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / 'competition_review.py'), str(broken)],
                text=True, capture_output=True, check=False,
            )
            self.assertEqual(result.returncode, 2)
            self.assertFalse(result.stdout)
            self.assertNotIn('Traceback', result.stderr)
