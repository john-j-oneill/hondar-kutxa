# C5 Build and print plan: hive-tips and residue-park (team rookie, BIOBUZZ)

Read: scorecard C5 and section 5; for each concept concept.md, concept.json, layout.md, layout.json, sketch.svg, reviews/mechanism.md; brief.jsonl, coach_notes.md, printer.json. Not used: the concepts' own practice counts, their path step counts (a design count, not build time), and any score or price.

## Assumptions (none are in the files; all are mine)
- Headcount: low 4 kids at once, likely 3, high 2. Why: the robot splits into about four jobs (chassis and drive; intake and lift; magazine and launcher; electronics, signs and tests). Four can work side by side. Under two, nothing runs in parallel.
- 1.5 h hands-on per kid per 2-hour practice (setup, cleanup, safety, glue and press waiting).
- Rework and debugging margin: 10% / 20% / 30% (low / likely / high).
- Printing: 20 g/h (range 12 to 25 g/h). One printer, run unattended between practices, practices at least a day apart.

## Evidence
- Printed mass, quantity times grams per piece (the concepts' own totals agree): hive-tips 2,039 g; residue-park 1,386 g.
- At 20 g/h that is about 100 h of printing for hive-tips and 70 h for residue-park (range 55 to 170 h). At 14 h a night that is about 8 and 5 nights. Printing is not the limit if practices are a week apart; it is if they fall on consecutive days.
- Build work, kid-hours (my estimates):
  - hive-tips build 26.5: clean and sort 1; chassis 5; intake 2; lift 5.5; magazine and S1 gate 5; ramp and clear door 0.5; launcher 2.5; electronics and leads 4; signs and post 1. Tests 4.5 (roll-over, drop, speed match, 20 launches, mock FLOWER).
  - residue-park build 26.7: clean 1.2; day-one measurements 1.5; chassis 7; launcher 6; carriage and elevation 4; magazine and gate 3; signs 1; guards 1; wiring 2. Tests 7.5 (includes a 3 h mock CELL).
- Practices = kid-hours with margin / (kids at once x 1.5 h). Dependencies (chassis first; ramp test needs lift and magazine; electronics last) can only add to these.

| Case | Kids x 1.5 h | hive-tips, build + tests + margin | residue-park, build + tests + margin |
|---|---|---|---|
| Low | 4 (6 kid-h) | 34 kid-h, 6 practices (build only: 5) | 38 kid-h, 7 practices (build only: 5) |
| Likely | 3 (4.5) | 37 kid-h, 9 practices (build only: 8) | 41 kid-h, 10 practices (build only: 8) |
| High | 2 (3) | 40 kid-h, 14 practices (build only: 12) | 45 kid-h, 15 practices (build only: 12) |

## Checks against the bed (256 mm = 10.08 in) and the no-supports rule
- hive-tips over the bed with no named split: deck plate 11.75 in (layout and printed list); front magazine wall 12.0 in (layout; not named in the printed list); top-sign post 13.4 in. Only the general line "every part splits to fit" covers them.
- hive-tips named splits, fine: lift rails (2 sections each), magazine side walls (4 sections), chassis quadrants. Everything else is under 8 in.
- residue-park over the bed: deck rear and front, 10.5 in, named as split plates. Magazine walls 10.0 in fit with 0.08 in to spare, and are named as halves. Everything else is under 8 in.
- No-supports rule: neither file gives print orientation, so the 30 degree rule cannot be checked. The shell parts (hive-tips hood halves; residue-park magazine halves and convex flip cap) need an orientation before anyone can call them clean. scripts/cad.py has not run (stage 4).

## Gaps in the build plans
- hive-tips: no S1 pushrod or crank in the BOM (layout says "not modelled"); no chain master link or tensioner; no mock FLOWER in the BOM.
- residue-park: rim-ring fastener type not named; a centres gauge (rev 2) is not in the printed list; no bench jig or mock CELL in the BOM; bumpers not placed; wiring loom not designed; "magazine halves x2" against four magazine pieces in the layout (two walls, floor, ceiling).

## Scores (anchor words from C5; the likely case governs)
- Anchor 0: "more than about 5 practices for these kids" (any one 0 trigger gives 0). Anchor 3 needs "4-5 practices" and at least one split, hand-fitted or untried part. Anchor 5 needs "about 3 practices" with margin.
- Only the best case touches anchor 3: 4 kids, no tests, no rework, which gives 5 practices. Both concepts have split and untried parts, so the likely case is well above anchor 3.

**hive-tips: 0.** Likely 9 practices with tests and margin (8 build-only), above "about 5"; in addition, the 13.4 in post, 11.75 in deck plate and 12.0 in front wall have no named split, a second 0 trigger.

**residue-park: 0.** Likely 10 practices (8 build-only), above "about 5"; every oversize part has a named split, so the practice count alone sets the 0.
