# Optional competition and defense tools

All four print UTF-8 JSON on success. They read inputs, never edit a project, supply user approvals, select a route or replace a required check. Use the same Python environment as the host Skill. Use `--help` for the argument list. On failure, correct the input or recompose; never treat a nonzero exit as a placement suggestion.

## 1. Text

For **one** short, left-aligned, single-style heading or paragraph, start with the locked font stack, weight, size and actual slot:

```bash
python3 "${SKILL_DIR}/scripts/competition_text.py" "采样从 0 ms 开始，两次采到波峰" \
  --family "Source Han Serif CN" --size 40 --x 72 --y 94 --dy 58 \
  --max-width 380 --height 120 --keep-together "0 ms"
```

`--y` is the first baseline. `--dy` is the interval between baselines; it does not set paragraph spacing. `--weight` accepts `normal` or `bold`. The result keeps “0 ms” together and suggests a break after the comma. It returns visual lines, estimated widths with the existing converter's headroom, block bounds and an XML-escaped `svg` fragment. One `text` containing positioned `tspan` children converts to a single editable frame. Add the approved fill when composing the page.

Repeated `--keep-together` protects every exact occurrence, including overlapping phrases. Keep a model identifier, number and unit or technical phrase intact. The tool extends the existing line-break protections; it minimizes line count, then balances visual width and clause endings. It does not translate, abbreviate or split an overwide term. Supply one paragraph in single-space form, no tabs or manual breaks; protect any intentional special spacing manually instead of normalizing locked copy. Limit: 512 characters and 160 merged units. For a longer block, plan paragraphs individually or use [the existing text tools](../../skills/ppt-master/scripts/docs/svg-pipeline.md). Recheck rich runs, leading, overhang and typeface substitution on the exported slide. A measured fit is not a rendering guarantee.

## 2. Pictures

Use oriented pixel dimensions for `--source W H`, complete protected regions in **source pixels** for each `--subject X Y W H` and scene coordinates for `--frame X Y W H`. This example sizes [the original demo interface](../../skills/ppt-master/examples/morph_competition_defense/images/record.png) and locates two callouts:

```bash
python3 "${SKILL_DIR}/scripts/competition_image.py" \
  --source 560 1000 --frame 122 154 420 500 --anchor xMinYMid \
  --subject 66 156 426 122 --subject 130 346 304 442
```

The visible picture is `[122,154,280,500]`. This leaves 140 units for a leader lane. The first target is `[155,232,213,61]` on the slide. Draw the independent image at the returned `picture` with the returned `preserveAspectRatio` and place live captions near `subjects_on_slide`. `visible_source` is the ideal SVG window. Check the actual media and placement after replacement.

**No crop by default.** For an allowed decorative crop, `--crop adaptive` tries the nine standard SVG alignments near the preferred anchor. A `slice` must preserve every protected box both in the ideal window and after DrawingML crop rounding. With no subject, no safe aligned crop or a matching ratio, expect `meet`. For example:

```bash
python3 "${SKILL_DIR}/scripts/competition_image.py" \
  --source 900 600 --frame 40 80 300 300 --crop adaptive --subject 20 40 260 500
```

This uses `xMinYMid slice`, not a center crop through the subject. The helper does not detect people, text, scales, EXIF orientation or permissions. Use unrotated, unclipped frames only. Keep evidence uncropped, including its context and calibration.

## 3. Motion

After the motion decision, use this to **plan space**, not to create or enable effects:

```bash
python3 "${SKILL_DIR}/scripts/competition_motion.py" \
  --trace-path path_arc_up --canvas 1280 720 --bounds 440 326 80 48 \
  --avoid 530 211 210 59 --avoid 106 528 1068 110
```

Supply actual unrotated visual bounds in slide units, not an oversized group annotation. The registry's layout-relative path is scaled by slide width and height, translated to the object center. The [plane](../../skills/ppt-master/examples/morph_competition_defense/svg_output/03_claim.svg) lands in `[760,326,80,48]`. Its center ends at (800,350), above the receiving tray. `guide_d` can author a fixed, editable trail when it carries information.

`--avoid` is repeatable. `possible_overlaps` lists **one-based** excluded boxes intersecting the conservative `sweep_bounds`. This box includes the whole moving object and the Bézier control hull; it may overestimate. Inspect flagged regions and `sweep_inside_canvas` before proceeding. Exact edge contact is allowed; expand the excluded rectangle to add padding. Include visible stroke/shadow extents when checking clearance. JSON success means geometry computed, not clearance passed. No rotations, compound effects, auto-reverse, repeats, easing simulation or timing guarantees. Only canonical `path_*` presets from [the original registry](../../skills/ppt-master/scripts/docs/pptx-animations.md) are supported.

## 4. Rehearsal

After the original final and package checks, inspect a **flat, freshly generated** PPTX. For a same-source comparison use another export made with `--no-animations` and identical packing and font options. The still comparison is optional; it is not a second user deliverable.

```bash
python3 "${SKILL_DIR}/scripts/competition_review.py" "$TALK" \
  --still "$STILL" --text-on 3 "核对杯底" --picture-on 2 --cue-on 3 paper-plane
```

- Page numbers are one-based presentation order. Repeat assertions as needed. `--text-on` looks within one native shape's text, joining runs and visual lines without an extra separator. It is not OCR, formula or chart reading. `--picture-on` requires an embedded picture. `--cue-on` requires an actual animation targeting a top-level selection **name** in the exported file. Morph may rename endpoints.
- Output gives frame and picture counts, multiline frames, Morph names, transition and ordered cues with target, trigger, offset and duration. Offsets are relative to their animation beat, not absolute talk time. Compare this sequence to the spoken script.
- `--still` rejects remaining timing or transitions, changed slide count, slide dimensions or changed slide-owned drawing XML. It ignores selection names, and compares referenced image bytes for embedded `a:blip` objects. It is deliberately strict: reformatting in an editor can produce false differences. Compare two fresh exports, not two visually similar documents. Do not use it for native round trips, video, audio, animation-dependent controls or linked assets.
- It does not compare notes, theme, master, layouts, font payloads, chart workbooks or every relationship. It cannot tell whether an image is distorted, text is visible or a player interpolates correctly. Retain [delivery validation](../../skills/ppt-master/scripts/pptx_delivery_check.py), full-slide review and a real playback check where available.
