# Competition and Defense Composition Specification

Use only under the [explicit opt-in](README.md) during page execution. Work within the approved content, palette, type roles and page count.

## 1. Give each page a visible argument

**Reference — choose by the question, not the page number**:

| Audience question | Composition | Test at projection size |
|---|---|---|
| What is this? | **Project cover**: put the short name against a quiet edge of one recognizable hero. Let one line state the job and user. Derive an alignment line from the product edge, a crease or a sightline. **Research cover**: prioritize the complete study title and subject, use a representative specimen or apparatus and only the permitted identity line. | Hide the decoration. Does the title still identify this project rather than a generic “future of technology”? |
| Where does it fail? | **Interruption**: follow one observed action to the exact break. Keep the original context visible, point to the failed step and set its consequence beside it. Reserve the contrast color for that discontinuity. | Can someone locate the failure without reading three cards? |
| What changed? | **Mechanism**: trace one input through the changed component to the output. Use a solid arrow for actual transfer, a labeled return for feedback and a bracket for membership. Use a second contour or line style for the comparison, not color alone. | Does each arrow carry an identifiable object or signal? Does removing the innovation change the diagram? |
| Does it work? | **Proof plane**: lead with the bounded conclusion. Align the comparator and intervention to a common origin. Place labels at the marks, then the difference and its qualifier; put the source with the figure. | Can a reviewer recover baseline, unit, conditions and direction without narration? |
| Where does it stop working? | **Boundary case**: return to the same visual coordinates. Change one condition, mark the divergence, and name the resulting limit. | Can a reviewer distinguish the observation from a proposed fix? |
| What should we retain? | **Close**: recall the decisive object or a reduced figure with only its essential marks. Set it beside the supported conclusion and next decision. | Does it recall earlier evidence without introducing a new success claim? |

**Reference — sustain identity without repeating a chassis**: a crease may divide a cover, become a route through the mechanism and end as a comparison marker. Vary full-field, paired and close views. For a quiet thesis or a supplied template, carry the same subject by position or label instead of adding a motif. A style-only request changes expression, not the substance of the argument.

**A field behind type**: mark the focal silhouette and the sightline before setting text. A quiet patch may come from a locally sampled color and a short tonal fade into the existing scene. For a purely atmospheric picture, a softened, muted duplicate can carry the words while a sharp, registered subject remains free. Use only approved derivatives. Stop if the result suggests a different location or adds a second face. On a specimen, receipt or instrument image, leave the original intact and move the words to an adjacent field.

---

## 2. Compose editable units

**Default — one selection per likely edit (may yield to a binding slot or template)**: keep project name, descriptive line, attribution and each independent callout in distinct editable frames. Keep the number and its unit in the same phrase. Use a styled run for a word inside a claim, not a floating text box over a gap. Set the left edge of the claim, the first meaningful mark and the qualifier on a common axis. Align metric baselines and style peers alike.

```xml
<text x="84" y="326" font-size="26" fill="#292929"><tspan x="84" dy="0">仅在<tspan font-weight="bold" fill="#0E7055">地点匹配</tspan>时，</tspan><tspan x="84" dy="40">系统才会保留这条记录。</tspan></text>
```

**Reference — mixed scripts**: break before a condition rather than between a variable and its value. Keep terms such as “RGB-D”, “置信区间” and “28 ms” together. For one heading or paragraph, [`competition_text.py`](tools.md#1-text) accepts repeatable `--keep-together`. Allow room for bold runs beyond the base estimate. Recompose before reducing text below [`user-preferences.md`](../../skills/ppt-master/references/user-preferences.md) §2. Test the longest title, mixed-script term, unit and superscript against the confirmed faces. Use [`native-formula.md`](../../skills/ppt-master/references/native-formula.md) for structural notation.

**Frame mechanics**: align fields by anchors and baselines, never repeated spaces. Use the baseline interval for lines in one thought; express a new paragraph with a measured gap, not blank text. A soft wrap is not a new animation cue. Match number endings down a comparison column. Allow for text-box insets when replacing a template label. In a long defense use one current section in stronger weight and contrast; remove repeated navigation from the reading path of a dense plot. Essential observations should survive a presenter blocking the lower left.

**Reference — geometry is editable meaning**: use a native bracket for a shared constraint, an anchored connector for moving endpoints, a filled contour for the changed component and text for the relation. Keep part labels independent of the artwork. See [`native-shape-authoring.md`](../../skills/ppt-master/references/native-shape-authoring.md) for construction. A folded plane, for example, needs a few shared vertices, two contrasting facets and one moving parent, not a raster of the whole diagram.

**Connect the right things**: route a bent link through blank space as one semantic edge; preserve its final arrow when rerouting. Keep a leader and its caption together when revealing a finding. A route with dated milestones needs real dates, and uneven intervals must not imply a measured timeline if their spacing is schematic. A native [brace over two alternatives](../../skills/ppt-master/examples/morph_competition_defense/svg_output/05_exception.svg) indicates shared membership, not flow.

---

## 3. Protect the evidence in the picture

**Reference — compose from the subject outward**:

| Material | Placement and interaction |
|---|---|
| Narrow device photo or screen | Fit it complete against one edge. Turn the remaining width into a reading lane. Align each live label with its feature; lead to the feature edge, not the outer frame. Keep leader order the same as feature order. |
| Approved lifestyle hero | Crop only expendable scenery. For a wide cover and tall source, try a complete portrait against a related field or a separately prepared quiet background. Keep copy clear of the focal area. Widening a photo by stretching or inventing evidence is not a fitting strategy. |
| Experimental panel | Keep the overview and its calibration visible. Mark the inspected region and repeat its identifier on a separate detail view. Derive the inset from the same pixels. Use a correct scale for that view or identify it as an enlargement without a new scale claim. Match magnification, time point and treatment across peers unless the distinction is the claim. |
| Quantitative result | Use [`executor-chart.md`](../../skills/ppt-master/references/executor-chart.md) on value-driven geometry. Direct-label the relevant series and retain error definitions and sample units. For multi-panel figures, keep panel letters adjacent to their panels and explicitly distinguish schematics from observations. |

**Reference — registration aid**: use [`competition_image.py`](tools.md#2-pictures) for unclipped placements. Its `picture` and `subjects_on_slide` give the visible footprint and annotation targets. Choose the permitted mode under [`executor-image.md`](../../skills/ppt-master/references/executor-image.md); do not add a clip to a fitted image. Recheck anchors after any picture replacement. Leave the picture as an independent picture object.

**Group by reading task**: when A and B answer one question, give them one claim; do not squeeze an unrelated application panel into a third equal tile. For a true matrix, align conditions by row and methods by column. Keep row order, scales, legends and magnifications comparable. Move a panel letter or short caption with the panel. When a reference specimen dominates, let it anchor the page and stack the two relevant details beside it.

**Choose the right object**: a lookup calls for a table, a trajectory for a plot. In a comparison matrix, highlight one target row and outline the decisive cell, keeping its unit, baseline and caveat visible. Follow [native data](../../skills/ppt-master/references/native-data-interface.md) when the chart or table must remain data-editable. Polygons and live labels are editable graphics, not workbook-backed data. Recheck the source of every small digit before turning it into live type.

---

## 4. Make the static state work first

**Reference — if custom motion is active**, design these visible units during SVG authoring. Hand the real direct-root IDs to [`customize-animations.md`](../../skills/ppt-master/workflows/stages/customize-animations.md) for the later motion pass; its activation rules still govern.

| Spoken cue | Static design | Candidate motion |
|---|---|---|
| A message travels | Separate folded plane, visible route, origin and destination. Keep endpoints legible even with the plane at rest. | Trace the preset before drawing. Move the plane only; reveal the receipt after landing. A static route carries direction if playback fails. |
| A comparison resolves | Axes and reference visible together; result and annotation form a second unit. | On the speaker's cue reveal the result, with its label on the same beat. Follow with the interpretation, not a second reading of the number. |
| A detail explains the overview | Same identifiable subject or exact keyword in two already planned states. | Pair compatible endpoints using [`morph-recipes.md`](../../skills/ppt-master/references/morph-recipes.md); enlarge the keyword separately from its backdrop. No extra page solely for a transition. |

**Reference — path planning**: `competition_motion.py --trace-path path_arc_up --canvas 1280 720 --bounds 440 326 80 48` projects one preset from the object's visual box. Keep its conservative sweep clear of evidence. Draw the returned `guide_d` as a static path only when the route itself matters. The [trace contract](tools.md#3-motion) describes its limits.

**Static check**: read the page with every build present. Avoid stacked alternatives that obscure each other, trajectories that cross the conclusion and labels whose meaning depends on sound or timing. Use the existing [animation controls](../../skills/ppt-master/references/animations.md) for a requested all-motion-off export. For a fixed visual source, adapt motion to what exists; do not invent a visible state in post-processing.

**Rehearsal**: a page transition affects the page. A moving part needs a discrete object, a stable reference and a destination. Start one beat on click; start a label with its mark, and a consequence after its cause. On adjacent pages match one unambiguous object of compatible type per identity. Do not promise numeric interpolation of a chart. Inspect the midpoint, not only the end states: repeated numerals and matching icons can exchange places. If motion is unverified, label it as such and retain the legible static state.

**Inspect the export**: shrink to roughly 320–360 px wide for a quick title and dominant-subject check, then inspect full size for labels, CJK punctuation, baseline drift, scientific units and clipping. Check contrast in grayscale and compare actual reading order to the intended explanation. Use the optional [read-back](tools.md#4-rehearsal) to locate objects and timing, not to certify playback, contrast or accessibility.
