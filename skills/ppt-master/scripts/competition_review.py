#!/usr/bin/env python3
"""PPT Master - Rehearse a generated deck from its actual PowerPoint objects.

See extensions/competition-defense/tools.md. Read-only; complements, never
replaces, the final checker, pptx_delivery_check.py and a visual playback test.

Usage:
    python3 scripts/competition_review.py DECK [--still STATIC] [--text-on N TEXT]

Examples:
    python3 scripts/competition_review.py talk.pptx --still proof.pptx \
        --text-on 3 "核对杯底" --picture-on 2 --cue-on 3 paper-plane

Dependencies:
    Standard library and PPT Master's package, transition and timing readers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile


_SCRIPTS_DIR = Path(__file__).resolve().parent
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from console_encoding import configure_utf8_stdio  # noqa: E402
from pptx_animations import read_slide_animation_sequence  # noqa: E402
from pptx_to_svg.ooxml_loader import NS, OoxmlPackage, PartRef  # noqa: E402
from pptx_transitions import read_slide_transition_xml  # noqa: E402


def _fingerprint(package: OoxmlPackage, part: PartRef) -> str:
    """Compare the slide-owned drawing, ignoring selection names used by Morph."""
    drawing = part.xml.find('p:cSld', NS)
    if drawing is None:
        raise ValueError('missing slide content')
    # This is an in-memory XML tree from a single read. Never write it back.
    drawing.tail = None  # Formatting around a sibling timing element is not slide content.
    for obj in drawing.findall('.//p:cNvPr', NS):
        obj.attrib.pop('name', None)
    for image in drawing.findall('.//a:blip', NS):
        key = f"{{{NS['r']}}}embed"
        path = part.resolve_rel(image.get(key, ''))
        payload = package.read_media(path) if path else None
        if not payload:
            raise ValueError('expected embedded picture bytes; inspect the image relationship')
        image.set(key, hashlib.sha256(payload).hexdigest())
    return hashlib.sha256(ET.tostring(drawing, encoding='utf-8')).hexdigest()


def _read(path: Path, *, static: bool = False) -> list[dict]:
    slides = []
    with OoxmlPackage(path) as package:
        for slide in package.iter_slides():
            part = slide.part
            xml = package.read_part_bytes(part.path)
            sequence = read_slide_animation_sequence(xml, require_supported_effects=True)
            transition = read_slide_transition_xml(xml)
            if static and (sequence.timing_count or transition.logical_count):
                raise ValueError(f'slide {slide.index}: expected no timing or transition in still deck')

            names = {
                int(node.get('id')): node.get('name')
                for node in part.xml.findall('p:cSld/p:spTree/*/*/p:cNvPr', NS)
                if node.get('id', '').isdigit()
            }
            cues = []
            for row in sequence.rows:
                name = names.get(row.shape_id)
                if not name:
                    raise ValueError(f'slide {slide.index}: missing top-level target {row.shape_id}')
                cues.append(dict(
                    target=name, shape_id=row.shape_id, effect=row.effect, trigger=row.trigger,
                    offset_ms=row.offset_ms, duration_ms=row.duration_ms,
                ))

            frames = part.xml.findall('.//p:sp/p:txBody', NS)
            texts = [''.join(run.text or '' for run in body.findall('.//a:t', NS)) for body in frames]
            slides.append(dict(
                page=slide.index, frames=sum(bool(text.strip()) for text in texts),
                multiline=sum(bool(body.findall('.//a:br', NS)) or len(body.findall('a:p', NS)) > 1
                              for body in frames),
                pictures=len(part.xml.findall('.//p:pic/p:blipFill/a:blip', NS)),
                morph_names=[name for name in names.values() if name and name.startswith('!!')],
                transition=transition.canonical_effect or transition.effect, cues=cues,
                _texts=texts, _drawing=_fingerprint(package, part), _size=package.slide_size_emu,
            ))
    if not slides:
        raise ValueError('no slides found; run pptx_delivery_check.py first')
    return slides


def review(
    deck: Path, *, still: Path | None = None, text_on: list[list[str]] | None = None,
    picture_on: list[int] | None = None, cue_on: list[list[str]] | None = None,
) -> list[dict]:
    """Check requested native anchors and optional static counterpart, in show order."""
    pages = _read(deck)
    if still is not None:
        proof = _read(still, static=True)
        if len(pages) != len(proof):
            raise ValueError('different slide counts; export both variants from the same source')
        for page, other in zip(pages, proof):
            if page['_drawing'] != other['_drawing'] or page['_size'] != other['_size']:
                raise ValueError(f"slide {page['page']}: different drawing or canvas in still deck")

    def by_number(number: int) -> dict:
        if not 1 <= number <= len(pages) or pages[number - 1]['page'] != number:
            raise ValueError(f'no slide at position {number}')
        return pages[number - 1]

    for n, phrase in text_on or []:
        if not phrase.strip() or not any(phrase in value for value in by_number(int(n))['_texts']):
            raise ValueError(f'slide {n}: requested phrase is absent from native shape text')
    for number in picture_on or []:
        if not by_number(number)['pictures']:
            raise ValueError(f'slide {number}: expected an embedded picture')
    for n, name in cue_on or []:
        if not any(row['target'] == name for row in by_number(int(n))['cues']):
            raise ValueError(f'slide {n}: requested top-level motion cue is absent')
    return [{key: value for key, value in page.items() if not key.startswith('_')} for page in pages]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description='Read native anchors and talk cues from flat PPT Master exports (JSON).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        allow_abbrev=False,
    )
    parser.add_argument('deck', type=Path, help='Generated PPTX to inspect.')
    parser.add_argument('--still', type=Path, help='Same export with all animations disabled.')
    parser.add_argument('--text-on', nargs=2, action='append', metavar=('N', 'TEXT'),
                        help='Require text within a single shape on page N; repeatable.')
    parser.add_argument('--picture-on', type=int, action='append', metavar='N',
                        help='Require an embedded picture on page N; repeatable.')
    parser.add_argument('--cue-on', nargs=2, action='append', metavar=('N', 'NAME'),
                        help='Require a top-level animation target on page N; repeatable.')
    return parser


def main(argv: list[str] | None = None) -> int:
    configure_utf8_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        pages = review(**vars(args))
    except (OSError, BadZipFile, KeyError, RuntimeError, ValueError, ET.ParseError) as exc:
        parser.error(str(exc))
    print(json.dumps(pages, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
