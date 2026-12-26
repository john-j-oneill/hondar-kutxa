# C5 "Build and print plan" — residue-park and hive-tips (team rookie-qwen4-haiku, biobuzz)

Read: scorecard C5 and section 5; for each concept concept.md, concept.json, layout.md, layout.json, sketch.svg (text labels), reviews/mechanism.md; team brief.jsonl, coach_notes.md, printer.json (bed 256 x 256 x 256 mm; brief-03 asks 4-5 two-hour practices).

## Method (same rates for both)
Build time from each concept's own part list and assembly order, counted by me:
printed piece handled and test-fit 5 min; motor with cartridges 15 min; servo 10 min; wheel or hub fitted 5 min;
declared joint (ok_with, hand-fit) 10 min; gear mesh 20 min; chain loop cut and tensioned 35 min; shaft cut 5 min;
printed-part join 10 min; fastener 2 min (40 assumed, no count in files); electronics and wiring 180 min; extras listed per concept.
Non-build time (tests, tuning, software, measuring) counted separately from the files' own test lists.

| | residue-park | hive-tips |
|---|---|---|
| Printed pieces placed | 37 (2 spare pawls, 4 unplaced bumpers excluded) | 38 (lift rails split in 2) |
| Motors / servos | 4 / 2 | 4 / 1 |
| Declared joints | 21 | 16 |
| Chains / gear meshes | 0 / 1 (15T-45T, centres set by hand) | 2 chain drives / 0 |
| Printed parts fitted by hand | about 17 | about 25 |
| Build time | 16.25 h = 8.1 practices | 16.5 h = 8.3 practices |
| Build + tests, tuning, software | 9.5 h more, about 13 practices | 11.5 h more, about 14 practices |

Residue extras: launcher jig, feed test, flip cap and shroud fit, guard fit, pivot bores (90 min). Hive extras: transfer ramp, lift rails and walls, flights, S1 blade (95 min). Residue non-build: day-one measures, ball sort, mock CELL, bench, software, nip test, tilt-stop fit, gym. Hive non-build: FLOWER measure, mock FLOWER and CELL, roll-over, drop, chain-speed, gate bench, launches, G407 count, software, driving.

## Bed and no-supports check (as far as the files show)
- residue-park: deck rear and deck front are 10.5 in (267 mm) long, and the printed list names a split for the 256 mm bed. Magazine walls are 10 in (254 mm). All other printed parts are under 256 mm. No print orientation is given, so the 30 degree rule cannot be fully checked. No part is installed below 30 degrees; the magazine is 58 degrees and the flip cap is convex at 50 degrees or more.
- hive-tips: the top-sign post is 13.4 in (340 mm) in one piece, and no split or diagonal print is named. The front magazine wall (12 in) and rear wall (9 in) are in layout.json as printed parts but are missing from the printed list. The transfer ramp is installed at 26.6 degrees, which would need supports if printed as installed; no orientation is given. Lift rails (13 in) and chassis plates are split and named.

## Scores
- **residue-park: 0.** Anchor 0: "more than about 5 practices for these kids". Build alone is about 8 practices (13 with tests). Neither the 3 nor the 5 anchor fits.
- **hive-tips: 0.** Anchor 0 applies twice: about 8 build practices (14 with tests), and the 13.4 in post is "larger than 256 mm in any direction with no split-and-join plan".

Sensitivity: at half my per-item rates, both builds fall to about 4 practices. Then residue-park would meet the 3 anchor ("fits ~4-5 practices", split and hand-fit parts, untried roll-over and nip) and hive-tips would still be 0 on the post. I used the base rates above.

Evidence note: concept.json path steps are 4 for residue-park and 9 for hive-tips. These are game-piece hand-offs, not build steps, so I did not count them as practices. If the coach reads "step count" as path steps, residue-park would sit at 3 and hive-tips at 0.
