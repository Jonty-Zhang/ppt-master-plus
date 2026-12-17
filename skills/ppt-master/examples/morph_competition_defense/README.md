# A student prototype: 拾签

Six original scenes show what a lost-and-found filter can and cannot establish. This fictional prototype has **simulated records, no users or measured recovery rate**. The last page proposes an experiment. The [speaker notes](speaker.md) keep that distinction intact.

[Replay both variants](../../../../extensions/competition-defense/replay.md) · [Timing source](animations.json)

| Scene | Element-level decision | Expected presentation behavior |
|---|---|---|
| [C1 · Identity](svg_output/01_cover.svg) | Project name, product description and a two-line use case are three editable frames. A folded tag carries the bottle, not the title. | The name alone becomes the corner mark on C2. |
| [C2 · Public clues](svg_output/02_record.svg) | A 560 × 1000 picture fits at 280 × 500. Three live callouts align to the public fields, visible feature and claim action. The hidden engraving stays out of the image. | The name has one object match, `!!project`. Replace the picture separately; its internal UI pixels are not live text. |
| [C3 · Handoff](svg_output/03_claim.svg) | Four facets share one plane parent. A static trail joins a document to an open tray connected to the desk. The condition below is one text frame with an emphasized span. | Click: `paper-plane` follows `path_arc_up` for 750 ms. After landing, `receipt` fades in for 250 ms. No moving slide background. |
| [C4 · Evidence](svg_output/04_candidates.svg) | Three categories × four locations × one record = twelve. A common zero, independent numeric column and a qualifier separate count from success. | Click: `candidate-count` wipes right and `counts` enters concurrently for 450 ms. `limit` follows for 250 ms. |
| [C5 · Failure](svg_output/05_exception.svg) | One native left brace relates two choices. Solid and dashed lines, the venue names and IDs distinguish results without relying on red/green. | Click: `wrong-place` reveals A02 in 250 ms, then `boundary` explains why the one remaining result is not necessarily right. |
| [C6 · Proposed test](svg_output/06_protocol.svg) | Same starting failure, randomized groups, one attempt per student. Count misses among all participants before timing successful searches. | No build. The time limit and the condition for rejecting the claim remain visible. |

## Reproduce the geometry

The [original interface artwork](artwork/record.svg) is separate from the slide tree. The [embedded media source](images/record.png) is a 560 × 1000 rasterization of that illustration, not a screenshot of a real service. With the design fonts available, Inkscape can render it again. The [placement and path tools](../../../../extensions/competition-defense/tools.md) show the protected regions and landing calculation. Check the plane at rest, in flight, and over the tray; in a static viewer the trail and labels must carry the explanation.

The bars are editable shapes and live labels, not a spreadsheet. Their widths are 660, 220 and 55. Recalculate if values change:

```bash
python3 "${SKILL_DIR}/scripts/svg_position_calculator.py" calc bar --area 320,202,980,532 \
  --value-range 0,12 --horizontal --gap-width 120 --data "全部记录:12,仅筛选水杯:4,再选图书馆:1"
```
