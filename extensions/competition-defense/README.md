# Competition and defense: opt-in companion

Load this file **only on explicit request**, for example:

> “请按 ppt-master 原流程，另外读取 extensions/competition-defense/README.md。用创赛路演的方式安排内容，保留我给的数字，不做动画。”

Use the repository checkout and name the companion's full path if it is outside the agent's workspace. Copying just the base Skill does **not** install the companion. The [Chinese guide](../../docs/zh/competition-defense.md) includes two complete activation prompts and the [case notes](../../docs/zh/competition-defense-research.md) explain what was adapted.

This companion is not a Skill, route, profile, template or preset. Merely mentioning a defense or competition does not activate it. It requires [PPT Master Plus](../../skills/ppt-master/SKILL.md) and adds no settings to an installation or existing project.

## Use inside ordinary Default Generate

1. Respect the original entry's load order, integrity check, [routing](../../skills/ppt-master/workflows/routing.md), [Plus intake](../../skills/ppt-master/workflows/stages/plus-intake.md) and [Default authority](../../skills/ppt-master/workflows/generate-pptx.md). If opening this file first, begin there. **Stop at each existing gate.** Do not apply this companion to Flash, Beautify, image reconstruction, native editing or template creation. If the selected route is outside scope, follow it unchanged.
2. For a judged argument, consult [plan](plan.md) at the existing intake, copy and strategy steps. Work only on the current step. Fill the original artifacts, never a replacement brief. Keep approved or designed copy intact, including dates, negations and uncertainty. Return substantive changes to the owning confirmation. For style alone, skip the narrative advice.
3. In strategy, identify the relevant proof, visual hierarchy and any motion job. Keep the existing font samples, image permissions, title/letterform restrictions, template slots, production choices and page roster. Wait until page execution to consult [compose](compose.md); it supplements, never displaces, the triggered references. Hand-author the editable units in `svg_output/`. Do not generate a parallel deck or flatten the page.
4. [Tools](tools.md) are optional, local and read-only. Use only the one needed at its step. For motion use the original [customization stage](../../skills/ppt-master/workflows/stages/customize-animations.md) **only when active**. This extension does not turn on custom animation, AI images, sound, extra deliverables or new approvals.
5. Finish the original quality, export, [delivery](../../skills/ppt-master/workflows/stages/deliver.md) and revision process. When useful, inspect the real PPTX in addition to the standard checks. Report unavailable fonts, non-embeddable faces, substitute playback or missing desktop verification honestly. The companion cannot clear a failing gate.

## Try a tool from the repository root

These POSIX commands run the integrity check, then predict a landing against the actual motion registry; they do not create a deck. Use the repository's Python environment. From an agent, keep the absolute `SKILL_DIR` provided by the host.

```bash
SKILL_DIR="$PWD/skills/ppt-master"
python3 "${SKILL_DIR}/scripts/attribution_guard.py" &&
python3 "${SKILL_DIR}/scripts/competition_motion.py" --trace-path path_arc_up \
  --canvas 1280 720 --bounds 440 326 80 48 --avoid 530 211 210 59
```

Expect a landing at `[760, 326, 80, 48]` and no flagged intersection. For a complete PPTX run, follow [the fixture replay](replay.md) in a disposable checkout.

## Optional examples

- [A student prototype](../../skills/ppt-master/examples/morph_competition_defense/README.md): six scenes from product identity to a deliberate failed case and an unrun experiment.
- [An academic argument](../../skills/ppt-master/examples/morph_sampling_defense/README.md): a matched pair that changes only the sampling phase.
- [Replay these fixtures](replay.md). Not a shortcut for a user project. No source archive, demonstration theme, font or sample data is needed at runtime.
