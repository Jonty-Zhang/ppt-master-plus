# A two-page defense: can fixed-interval samples guarantee a peak?

[Replay both variants](../../../../extensions/competition-defense/replay.md) · [Speaker notes](speaker.md) · [Timing source](animations.json)

An analytic counterexample, not an instrument test or a complete thesis. A noiseless triangular voltage rises linearly from 0 V to 8 V in 4 ms, then returns to zero in 4 ms. The observation window is [0, 16) ms. The curve includes the right boundary for context; the sampling window excludes it.

| State | Sampling times (ms) | Readings (V) | Maximum |
|---|---|---|---|
| [D1 · Control](svg_output/01_control.svg) | 0, 4, 8, 12 | 0, 8, 0, 8 | 8 V |
| [D2 · Shift](svg_output/02_shift.svg) | 2, 6, 10, 14 | 4, 4, 4, 4 | 4 V |

Only the starting phase changes. The peak shortfall for D2 is (8 − 4) / 8 = 50%. It is **not** an average error estimate. First teach the audience how to read a sample, then let D1 ask a question and D2 refute the guarantee. Labels, readings and limitations remain editable; these are vector marks, not an Excel chart.

## Calibrate and compare

Use identical scales on both pages. In viewBox units, x = 128 + 40t and y = 516 − 33V for t in milliseconds and V in volts. The sampling ruler shifts by 80 units. The signal does not move. Match only `sampling-comb` across the two actual states via `!!sampling-comb` on export. D2 has the object Morph transition. Check for unintended intermediate swaps on the playback device. Circles versus diamonds, actual readings and distinct captions also carry the difference without motion or color.

```bash
python3 "${SKILL_DIR}/scripts/svg_position_calculator.py" calc line --area 128,252,768,516 \
  --x-range 0,16 --y-range 0,8 --data "0:0,2:4,4:8,6:4,8:0,10:4,12:8,14:4,16:0"
```
