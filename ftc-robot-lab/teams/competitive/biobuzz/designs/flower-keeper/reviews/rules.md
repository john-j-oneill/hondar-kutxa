# Rules inspection: flower-keeper

Manual TU12. Checked: `concept.md`, `concept.json`, `sketch.svg`, manual text, `field.md` (FLOWER lines), `gaps.md`, `brief.jsonl`, `parts.csv`. Robot sizes are the concept's assumed values. Nothing here is measured. Script checks were not re-run.

## Main points

1. **Physical limits are not shown (R105.B).** The concept names "soft limits" for the lift and no hard stop. It names no forward stop for the intake arm. Both need one.
   - Lift: 21.8 in of travel gives 27.5 in. With the same geometry, more than about 23.3 in of travel passes 29 in (computed). The slide has no part number and is only "at least 22 in travel".
   - Arm: from the sketch, pivot (x 3.9, z 14) to axle (x 4.7, z 4.2) is 9.8 in. Swung forward to level, the roller reaches x 17.0, so the robot is about 28 in long with the tray low (limit 24, computed).
2. **Early POLLEN in FLOWERS is unsettled (10.5.2, p. 86).** G410 (p. 107) bans only early NECTAR, but p. 86 says FLOWER scoring cannot begin until the last minute "per G410", and that earlier scoring is subject to penalties. The concept plans early POLLEN. Ask the Q&A. `gaps.md` says to treat no FLOWER scoring before 60 s as the main case.
3. **Nothing physical stops a fifth element (G407).** Three in the tray and one on the ramp relies on the driver counting. In an 11 in tray, three POLLEN take 8.4 in, leaving 2.6 in of a fourth's 2.8 in (computed). More could then sit on the ramp and in the roller.
4. **Start size holds only with the tray powered up (R102, R103).** Tray low, the robot is 20.3 in long. Holding it with an initialized OpMode is allowed. Width margin is 0.1 in a side, and the ROBOT SIGNS are not yet placed.

## Findings

| Rule | Page | Requirement (my words) | Concept | Result |
|---|---|---|---|---|
| R102 | 119 | Starts within 18 x 18 x 18 in; pre-loads may stick out | 17.8 x 17.8 x 17.7 (table says 17.6) | **risk**: 0.2 in width and 0.3-0.4 in height margin on assumed sizes; signs add thickness |
| R103 | 119 | Start shape held mechanically or by an initialized OpMode; no push on the sizing tool | Software holds the lift at lip 13 in, helped by elastic | **pass** if INIT holds it without a stalled or overheating motor |
| R105.A, G416 | 120, 109 | Within 18 wide x 24 long x 29 tall in play | 17.8 x 20.3 x 27.6 intended | **pass** as drawn |
| R105.B | 120-121 | Limits enforced physically; software does not count | Lift soft limits; no hard stop on lift or arm described | **can't tell**: show both stops (point 1) |
| R104 | 119 | No weight limit | No claim otherwise | **pass** |
| R501, R503 | 129, 131 | Listed motors only; at most 8 motors, 8 servos | 6 REV UltraPlanetary HD Hex (REV-41-1600), 1 servo; team has enough | **pass**: the table lists the HD Hex motor as REV-41-1291 and allows other gearboxes |
| R502 | 130 | Servo within 8 W and 4 A stall at 6 V, pre-approved or documented | REV-41-3334, "needs datasheet"; the manual's example is a different REV number (1097) | **can't tell**: bring the datasheet or find it on the Inspection Quick Reference |
| R504.C | 131 | Servo changes only as the maker specifies | Continuous mode | **pass** if set the maker's way |
| R505 | 131 | Approved power devices; 2 motors per hub motor port | Drive pairs share a port: 4 ports for 6 motors | **pass** |
| R506, R801 | 131, 141 | No solenoids, relays; restricted air devices | None | **pass** (R801 by heading; none used) |
| R601 | 132 | One approved 12 V battery | REV-31-1302 | **pass** |
| R603-R613, R701 | 132-136 | Approved switch, wiring, visibility; one controller | Switch REV-31-1387 and hub REV-31-1595 listed "if not already owned"; neither is in `parts.csv`; no wiring plan | **can't tell**: confirm ownership, layout, switch location, wire sizes |
| R301, R303 | 124 | No bought task-specific mechanisms; bought items one degree of freedom | Plain linear slide pair; rest printed or generic | **pass** (check the slide once chosen) |
| R201, R204, R305 | 122, 123, 125 | No damage risk, no floor grabbing, no scoring-element replicas in the robot | TPU flaps, no suction | **pass** |
| R203 | 123 | Elements and robot removable without power | Open tray, liftable arm | **pass** |
| R401-R403 | 126-127 | Two signs, 6.5 x 2.5 in minimum, 90 degrees or more apart, on the frame | "Sign mounts" only | **can't tell**: give positions (see R102) |
| G304 | 102 | Start on own side, touching wall, clear of FLOWER and LOADING ZONE, 4 pre-loads | Wall start; 3 in tray, 1 on TILE touching | **pass** |
| G401-G403 | 104-105 | No AUTO interference; nothing powered between periods | Leave and park. TELEOP INIT may drive the lift to "hold" | **risk** (G403): TELEOP INIT must not move any actuator |
| G405 | 105 | No deliberate ejection from the FIELD | Pushes balls into a FLOWER at the wall; misses in scoring attempts are excused | **pass** |
| G407 | 106, 167 | At most 4 controlled, including pushing with a flat or concave face | No sensor or gate; concave funnel front | **risk** (point 3) |
| G408 | 106-107 | Never control opponent NECTAR | Intake takes either color; driver must see it | **risk** |
| G409 | 107 | Do not catch HIVE spill before it touches something else | Open-topped tray | **risk**, low: accidental catches are not the target; stay away during TIPS |
| G410 | 107 | No NECTAR in a FLOWER before the last 60 s (MAJOR FOUL each) | NECTAR only in the last 60 s; tray is last in, first out | **pass** as planned; a ball of the wrong kind poured early would foul |
| 10.5.2 | 86 | Note on early FLOWER scoring | Early POLLEN | **risk** (point 2) |
| G415, G406 | 109, 105 | No grabbing or entangling with field parts; no damage | Funnels wrap a FLOWER (allowed). Low tray's lip could catch under the top ring if driven in wrong | **risk**, low: only a driver and software habit prevents it |
| G417 | 109-110 | Touch the HIVE only with launched elements | Never launches; top 27.5 in, down CELL 30.6 in (`gaps.md`) | **pass**: lower the tray near the HIVE |
| G418 | 110 | POLLEN and NECTAR in at the top; only POLLEN out at the bottom | Pours in the top; flaps pull bottom POLLEN; avoids low NECTAR | **pass**; flaps must not drag a NECTAR out |
| G426, G427 | 114-115 | Human enters NECTAR only when allowed, via LOADING ZONE | Enters at last 60 s | **pass** |

Not in this check: opponent-contact rules (G419-G421) depend on driving, not on this design. The open tray, slide rails and swing arm are exposed, and those rules give exposed mechanisms little protection.

**Verdict:** fixable

**Most likely inspection failure or penalty:** failing the expansion check because the lift and intake arm have no described physical stops (R105.B).

**Missing information:**
- Lift hard stop, and the slide's part number and full travel
- Intake arm forward and upward stops
- Sign positions, and the start width with signs fitted
- Servo REV-41-3334 datasheet or pre-approval
- Control Hub and switch ownership, wiring layout
- What physically prevents a fifth element
- Q&A answer on POLLEN in FLOWERS before the last minute
