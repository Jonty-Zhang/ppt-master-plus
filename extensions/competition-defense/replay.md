# Replaying the two bundled examples

These are hand-authored test fixtures, **not user projects**. Replay only the files already shipped under the two example paths in a disposable checkout. Do not move real work into the Skill, create a copy of a user deck here, or use these flags on a normal Plus run. A user project belongs in its own workspace with the usual intake, approvals, lock, final checks, export and delivery.

Use the host-supplied absolute Skill directory as `SKILL_DIR`. Follow [the entry](../../skills/ppt-master/SKILL.md) first, including `python3 "${SKILL_DIR}/scripts/attribution_guard.py"`; stop on failure. Install the repository dependencies in the test environment. For the original type contrast, provide authorized local copies of Regular and Bold from Adobe's Simplified Chinese **CN** [Sans](https://github.com/adobe-fonts/source-han-sans/tree/release/SubsetOTF/CN) and [Serif](https://github.com/adobe-fonts/source-han-serif/tree/release/SubsetOTF/CN) families. No font files ship here. The test machine's display renderer also needs the fonts. Set `FONT_DIR` to their absolute directory with permission.

## 1. Choose one fixture at a time

Set the three variables, then run sections 2 and 3. Use a fresh absolute output directory for each run, outside the repository. These are POSIX shell examples.

```bash
DEMO="${SKILL_DIR}/examples/morph_competition_defense"
TITLE="拾签"
OUT="$(mktemp -d)"
```

For the [matched defense pair](../../skills/ppt-master/examples/morph_sampling_defense/README.md), start a second run with:

```bash
DEMO="${SKILL_DIR}/examples/morph_sampling_defense"
TITLE="三角波采样"
OUT="$(mktemp -d)"
```

## 2. Export the existing pages

Run in order; stop at a failed command. The lockless checker and matching exporter flag below apply only to these shipped demonstration pages. The notes splitter produces disposable per-page files. The static variant is a test artifact.

```bash
mkdir -p "$DEMO/notes"
cp "$DEMO/speaker.md" "$DEMO/notes/total.md"
python3 "${SKILL_DIR}/scripts/total_md_split.py" "$DEMO"
python3 "${SKILL_DIR}/scripts/svg_quality_checker.py" "$DEMO" --quick-generate --canonical-authoring --stage final --json
python3 "${SKILL_DIR}/scripts/animation_config.py" list-groups "$DEMO"
python3 "${SKILL_DIR}/scripts/animation_config.py" validate "$DEMO"
python3 "${SKILL_DIR}/scripts/svg_to_pptx.py" "$DEMO" --quick-generate --with-notes -o "$OUT/talk.pptx"
python3 "${SKILL_DIR}/scripts/svg_to_pptx.py" "$DEMO" --quick-generate --with-notes --no-animations -o "$OUT/still.pptx"
```

**Keep the source.** Use `--keep-workdir` for both packs because the fixture must remain available for testing. The production delivery procedure normally removes its working project; never run that destructive default on a bundled example.

```bash
python3 "${SKILL_DIR}/scripts/deliver.py" pack "$DEMO" --keep-workdir --font-dir "$FONT_DIR" --dest "$OUT/live" --title "$TITLE" --pptx "$OUT/talk.pptx"
python3 "${SKILL_DIR}/scripts/deliver.py" pack "$DEMO" --keep-workdir --font-dir "$FONT_DIR" --dest "$OUT/quiet" --title "$TITLE" --pptx "$OUT/still.pptx"
TALK="$OUT/live/$TITLE/$TITLE.pptx"
STILL="$OUT/quiet/$TITLE/$TITLE.pptx"
python3 "${SKILL_DIR}/scripts/pptx_delivery_check.py" "$TALK"
python3 "${SKILL_DIR}/scripts/pptx_delivery_check.py" "$STILL"
```

The original checker reports non-stock font portability advisories for Source Han Sans CN and Source Han Serif CN even with embedded subsets. Do not suppress these. Inspect the packing receipt and real font parts. A missing or restricted font is a different issue: report it and resolve substitution or an approved replacement. Editing to add new characters can require the original fonts and a fresh pack.

## 3. Read back and rehearse

Choose the check for the current fixture. Compare the output to the corresponding example README and speaker notes. These commands read the **packed files**, not just `animations.json`.

[Student pitch](../../skills/ppt-master/examples/morph_competition_defense/README.md):

```bash
python3 "${SKILL_DIR}/scripts/competition_review.py" "$TALK" --still "$STILL" \
  --text-on 3 "核对杯底" --text-on 5 A02 --picture-on 2 \
  --cue-on 3 paper-plane --cue-on 3 receipt --cue-on 4 counts --cue-on 5 boundary
```

[Academic defense](../../skills/ppt-master/examples/morph_sampling_defense/README.md):

```bash
python3 "${SKILL_DIR}/scripts/competition_review.py" "$TALK" --still "$STILL" \
  --text-on 1 "8 V" --text-on 2 "4 V" --text-on 2 "50%"
```

Render both packed files under the **same** font and renderer settings into separate directories. Inspect full pages, narrow thumbnails, the ink around accents and the number/unit pairs. A static renderer checks composition, not slideshow playback. On a target desktop, use the Selection and Animation panes, change a scratch copy of a label, replace the picture, step through the actual triggers, scrub Morph midpoints when possible, disable audio and open the still copy. Report exactly which checks ran and in which viewer.
