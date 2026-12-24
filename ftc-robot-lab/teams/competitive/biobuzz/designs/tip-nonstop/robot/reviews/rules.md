# Rules inspection: tip-nonstop, joined robot (manual TU12)

Measured on the joined CAD (`robot.build`, start pose, 630 parts). Ball traps come from a gravity drop of a 67.3 and a 95.3 sphere on those solids (4 mm grid, TPU fingers held still). Nothing was built or tested.

## Findings, worst first

| # | Rule, page | Requirement | What the robot does | Result | Smallest change (module) |
|---|---|---|---|---|---|
| 1 | R403.A, p127; Fig. 12-7, p126 | White numbers about 2.25 in. (57 mm) tall | Digits are 44 mm (1.73 in.): `DH = 44` | **fail** | `DH = 57`, `SZ0` 120 to 118. Five digits are 148 wide on 167.8 visible; background about 6.4 above and below (drive) |
| 2 | G407, p106; G409, p107; G408, p106; CONTROL, p167 | At most 4; a ball fully supported by the robot is controlled | Balls rest on top, on the roller fingers between the roof front edge (Y 103, Z 245) and the top brace: X -20..128, Y 132..176, ball centre Z 220 to 236. Held by 24 mm (POLLEN) and 16 mm (NECTAR); deepest near X 100. Room for 3 POLLEN or 2 NECTAR, any colour, unseen by any sensor. The sloped lid rolls spill towards it | **fail** as drawn (with 4 aboard) | Sloped cover from (Y 103, Z 245) to (Y 215, Z 213), X -51..161 (starts at the intake motor). About 16 degrees; clears brace (211) and fingers (201). Not modelled: re-run the drop (intake) |
| 3 | R201, p122-123 (E: parts not secured may be released) | Nothing may come loose | The 567 g battery is held toward -X only by a latch on one M3 pivot. All of the latch is above the pivot (Z 13 to 38), so turned upright it is top-heavy. Only friction and a 0.8 nib stop it falling open; the battery then slides out. A dead robot, and a battery on the field | **risk** | Hook-and-loop strap round battery and tray, or a second screw or pin through the latch's top (drive) |
| 4 | G407, p106 | At most 4 | 4 POLLEN queue, but the mouth behind the roller is 296 wide. By wall geometry about 2 more fit beside or behind the 4th, and a sweep can take several before the beam trips. No hardware stop | **risk** (repeats are STRATEGIC) | On "full", reverse the intake about 1 s and accept 3 if the 4th leaves (example C allows a quick reverse); log on the bench with 8 balls (software, intake) |
| 5 | G407; CONTROL includes "stuck in, on, or under", p167 | As above | A POLLEN passes under the rear rail (bottom Z 76) into the 78 gap between the rear motors and stops at the battery tray. It can be dragged along while strafing. NECTAR cannot | **risk** | A strip under the rear rail, X -39..39, down to Z 55 (drive) |
| 6 | R401.A, D, p126; G414, p108 | Robust sign that stays readable | Each sign hangs on two legs that are 4 thick in the flat run (35 of reach) and 5 in the upright. The designer computes they give above about 100 N. A lost or bent sign draws a warning, and G303.D (p101) needs signs to start the next match | **risk** | Both runs 7 thick (upright grows inward; move its screw seats): about 2 to 3 times the load. Carry spares (drive) |
| 7 | R603.B and note, p133; G419.A, p111 | Accessible, clear of pinch points, protected from robot contact ("should") | REV-31-1387 is legal and reachable. The rocker (\|X\| 180.5) stands 6.5 proud with nothing round it, in the open 155 mm between the sign and the front wheel. An opponent bumping it off is not likely to be called | **risk** | Lips on the switch box above, below and ahead, to \|X\| 184. Add a "POWER" label (no label rule found in R603) (drive) |
| 8 | R102, p119 | 18 in. cube (457.2) | 444.0 x 450.2 x 380.3. Length spare 7.0: rigid parts span Y -216 to 215, TPU fingers reach 234. Rear zip-tie heads and undrawn cables can use it up | **pass**, thin margin | Put rear-rail tie heads and leads underneath, trim tails, gauge at 17.9 in. before inspection (drive) |

## Everything else

| Rule, page | Result |
|---|---|
| R103, p119 | pass: nothing needs power to stay inside |
| R105 and G416, p120, p109 | pass: nothing expands past 18 x 24 x 29; the hood slide stays inside |
| R201 sharp edges, pinch, p122; R202, p123 | pass in CAD. On the build: deburr cut extrusion, shaft and tube ends, trim ties, keep hands off the open flywheels and front chains |
| R203, p123 | risk: the lid takes 4 screws, so 4 balls come out by turning the geared rollers by hand. Time it, power off |
| R301-R305, p124-125 | pass: mecanum wheels (R303.I), aluminium tube (raw material), no COTS game mechanism, no scoring elements |
| R401 number and place; R402, p126-127 | pass: two signs on opposite sides, visible red/blue about 167.8 x 67.9 (needs 165 x 63.5). Print the holders in a dark, neutral colour; make both panel colours |
| R501, R503, R504, p129-131 | pass: 8 REV-41-1600 (REV HD Hex with gearbox), no modification |
| R502, p130 | can't tell: REV-41-3334 is not among the manual's examples; bring its 6 V specification |
| R505, R506, R701, p131, p136 | pass: 1 Control Hub, 1 Expansion Hub, one motor per port |
| R601, R602, p132 | pass: one REV-31-1302 |
| R604, R605, R609, R610, p133-135 | can't tell: leads not drawn. Keep the factory fuse, insulate splices, 18 AWG red and black on added 12 V leads |
| R606, p134 | can't tell: the signs stand 20 mm in front of the hubs. Check both hubs' lights can be seen |
| R607, R608, R612, R613, p134-136 | pass as planned: each beam emitter must take power from its receiver's own port |
| R707, R708, p140 | pass: C270, single-sensor webcam (check native support on the hub) |
| G408, p106 | risk: the one colour sensor acts only after the ball is controlled; reverse at once and test red against blue |

**Verdict:** fixable.

**Most likely inspection failure or penalty:** the sign numbers are too short (R403.A).

**Missing information:** team number; wiring as built (gauges, colours, splices); servo specification; C270 body size; measured length and height of the built robot; whether real balls stay where the CAD drop puts them; a power-off unloading time.
