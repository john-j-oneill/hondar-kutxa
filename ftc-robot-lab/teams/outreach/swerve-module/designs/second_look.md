# Second look: the four layouts

Same seven cases, inputs and counting rule as `first_look.md`, redone on the revised designs with the reviewer's own scripts. Not ranked. Details are in each `<layout>/reviews/second_look.md`. Strengths are assumed (PETG 50 MPa along layers, 30 across; hex yield 205; screw preload 500 N; 6003 axial static 1,625 N), so every force is rough. Simple solids: undrawn holes and counterbores were taken as present; belts and leads as flexible.

**Updated:** only the motor-on-axis column, redone for its 82.5 mm redesign (`motor-on-axis/reviews/third_look.md`). Where the text below differs for that design: with a 1.3 stress factor its neck gives 215 to 230 N (ring-drive-axis-sensor 200 to 210); d now means the wedge takes up the play and the cap's rails fit without play (the neck is one piece); its frame screws alone lift at about 210 to 265 N, and both faces now have a tongue groove.

**Added:** the upright-motor-bevel column (`upright-motor-bevel/reviews/second_look.md`), same method. The text below the table does not cover it.

| | top-belt-crown | two-belt-bevel | ring-drive-axis-sensor | motor-on-axis | upright-motor-bevel |
|---|---|---|---|---|---|
| **Sideways, designed fit: breaks or opens at** | 285 N, lid plate at the neck seat | 335 to 390 N, neck pulley screws | 260 to 275 N, neck at lower 6003 | 280 to 295 N, neck at the flare's foot | **135** N, arm screws open (270 if the arms share); neck breaks at 180 to 195 |
| **Sideways, print 0.2 worse** | 285 N, same | **235** to 390 N, neck pulley screws | 250 to 265 N, neck | 265 to 285 N, neck | **135** N, same; neck 175 to 190 |
| Next weakest, N | fork +y legs 395, axle 410 | yoke at bearing pocket 385 (180 without tie screws), 6003 425 | axle 435, +y arm 455 | 6003 375, fork slot lip 375 | lower-plate post joints 160, wheel side disc 155 to 310 |
| Pod tilt from play alone, designed / 0.2 worse (deg) | 0.19 / 0.57 (pads) | 0.46 / 0.82 (disc) | 0.32 / 0.61 | 0.58 / 1.10 | 0.19 / 0.35 |
| 660 N up: axle MPa (1,320 peak) | 188 (377) | 190 (381) | 190 (380) | 178 (355) | journals are printed: 24 (48) of 30 |
| 2,000 N corner, direct stress | 1 MPa | 4 | 7 | 2 | 2 |
| Snag 2.5 Nm: servo gives at (Nm) | 0.88 | 0.92 | 0.82 | 0.90 | 0.98 |
| Belt pull stall / slip, N (26 work, 75 max) | 43 / 41 | top 24 / 21, pod 72 / 64 | 30 / 27 | no belt | drive 62 / 49; steering 86 at servo stall |
| Worst tooth stall / slip, MPa | 25 / 23 | 20 / 18 | 30 / 27 | 30 / 30 | 40 / 32 |
| Build, as written | goes together | step 108 suspect (set screw inside the deck) | goes together | goes together | stops at step 78 (steering belt) |
| Pieces, claimed to corrected | 90 to 90 | 113 to 113 (-4 horn parts, +4 nylocks) | 76 to 75 | 70 to 69 | 92 to 86 |
| of which printed | 16 | 21 | 17 | 17 | 16 |
| Distinct bought lines | 15 | 19 | 18 | 13 | 18 |
| Steps, claimed to corrected | 109 to 109 | 133 to 133 | 92 to 90 | 77 to 77 | 100 to 100 |
| Hard steps | 17 | 22 | 18 | 15 | 16 |
| Parts needing support | 2 (lid, side spur) | 2 (top ring, deck) | 2 (fork, deck) | 1 (cap) | 2 (wheel halves) |
| Fit types needing a coupon | 9 | 9 | 10 | 12 | 12 |
| **Gate: Parts** | provisional: glue for the magnet is allowed | pass | pass | pass | pass |
| **Gate: Drive** | pass (1.66 m/s) | pass (1.56) | pass (1.61) | pass (1.79) | pass (1.39) |
| **Gate: Steering** | provisional: a, b | provisional: a, b | provisional: a, b, c | provisional: a, b, d | provisional: a, b |
| **Gate: Modules** | pass | pass | pass | pass | pass |
| **Gate: Size** | provisional: e | provisional: e | provisional: e | provisional: e | **fail: S2, S4, S6** |
| **Gate: Knocks and sensor** | provisional: f, lid beam model | provisional: f, tie screws stay tight; fails if the 0.2-worse low end is true | provisional: f, 4 to 10 % margin, no stress raiser | provisional: f, 11 to 18 % margin, no stress raiser | **fail: arm joint, post joints, neck** |
| **Gate: Build** | provisional: axle hole through +y cheek (not drawn) | provisional: g | provisional: frame ledge | provisional: sensor lead out of its slot; motor set screw at the key hole | **fail: steering belt order** |

**Assumptions behind "provisional".** a: MG995 does 62 rpm. b: magnet centred within 0.25 mm. c: the neck set screw takes up the square socket's play (a loose 0.2 fit adds about 2.3 deg and fails D4 and D5). d: the wedge takes up the play, and the split neck does not wind up. e: servo, horn and cartridge sizes are as drawn; floor gap of exactly 10.0 has no tread squash (two-belt-bevel has 14.5). f: the strengths above, and a frame that is not designed yet. g: the HD Hex set screw is in the top 2 mm of its boss, or step 108 moves before the motor is mounted.

**Counting.** Pieces and steps as in the first look. Hard step: cut metal, solder, a bearing pushed or clamped into a printed seat, mid-print drop-in, an adjustment by feel or measurement, or parts held where they cannot rest while another goes on. Magnets and treads are left out for all. Support: large overhangs only, not the 0.5 to 1 mm steps under gear hubs. Coupon types: hex bore, 608 seat, 6003 seat, journal in a 608, neck in a 6003, insert, magnet pocket, and each layout's extras (belt teeth, lid post recess, sliding pin, square socket, post bearing, split seat, horn recess, wedge flat). The last two rows of counts are judgement to about 1.

**Frame joint** (not designed, so not used above). Screws alone, first screw to lift, F at the floor: top-belt-crown 265 N on one face, 530 on two; two-belt-bevel 395 pulling off its one face, and only about 155 along that face by friction, so it needs the frame tongue; ring-drive-axis-sensor 480; motor-on-axis 175 to 290, its screws sit 7 mm above the bottom of the face, so it needs the tongue on the other face.

## Shared

- All four are now over 250 N at the designed fit on these strengths, with margins of 4 % to 55 %. Each needs one pull test before it is trusted.
- The axle passes 660 N with about 10 % margin and passes 205 MPa at the 1,320 N peak in all four. Kind of change: seats closer to the wheel bearings or a stronger axle; first find the shaft's real yield.
- No planned give in a snag. The servo gearbox is the give.
- The frame joint carries part of every sideways and corner case and is not drawn in any.
