# known-spots-only: fixed slide tower, arm and claw, LEVEL 2

## What it does
A mecanum robot picks single SAMPLES off flat floor with a claw on an arm, drops them in the HIGH BASKET or sets them in the OBSERVATION ZONE, and hangs SPECIMENS on the HIGH CHAMBER. It never reaches into the SUBMERSIBLE. It finishes at LEVEL 2, hanging nose down from the LOW RUNG by two hooks on its lift.

## Sketch
`sketch.svg`: scoring side view, end-of-climb side view and top view at one scale. Numbers are **S** (sourced), **C** (computed, `geometry.py`) or **A** (assumed). u is inches forward of the chassis rear face.

## Mechanisms

| Mechanism | Job and how it works | Dimensions | Drive |
|---|---|---|---|
| Chassis | Mecanum, open at the front centre for the arm | 13 x 16.5 (A), 75 mm wheels (S) | 4 HD Hex 18.9:1 |
| Tower | Two 4-stage Viper slides fixed upright at u=3.5, bases 6 up | 11.34 retracted, 27.4 travel (S) | 2 HD Hex 27.4:1, one per pulley |
| Arm | On a metal cross plate joining the carriages; only two working angles, 46.6 up or down (BASKET angle set on the field) | 15 to claw centre (A) | Core Hex, 10T:40T chain |
| Wrist and claw | Keeps the claw level (or down at floor). Jaws close left-right, lips on top take a downward push. Two positions, each on an end stop | opening 2.5 for a 1.5 width | 2 servos |
| Hang hooks | Aluminium J plates, mouth down, on the cross plate, reaching to u=-0.5. No gate | seat 7 up with lift at 0 (C) | none |
| Latch | Pin through cross plate and slide brackets at lift 0, in double shear | | 1 servo |
| Wall stubs | Two front corner stubs, 1.75 up, length and spacing adjustable | tips u=16.25, 0.94 past the claw (C) | none |

7 motors, 3 servos. An Expansion Hub is needed (owned). Priced new parts total about $1,147, plus $327 if there is no Driver Hub or gamepads (prices.csv).

## Path of a game piece and clearing jams
Steps in order; the right column is the driver's fix.

| Step | If it goes wrong |
|---|---|
| Floor to claw (robot faces along the SAMPLE's long axis) | Open, back up, retry |
| Claw to HIGH BASKET, stubs on both corner walls | On the rim: d-pad down pushes it in, or re-pick from the floor |
| Claw to OBSERVATION ZONE floor | Re-pick |
| HUMAN PLAYER clips it, hangs it on the wall; wall to claw | Re-grab; d-pad moves the lift. CANCEL stops the automatic lift and back-off |
| Claw to HIGH CHAMBER, snap, open | Not seated after the first SCORE: d-pad up, drive in, then d-pad down. Arm stalls: software stops and lifts |

SCORE at the CHAMBER is two presses: the first snaps down, the second opens, raises 3 and backs off. The driver looks between them.

## Every button and what software does

| Press | Software then does |
|---|---|
| FLOOR (A) | Arm down, lift 1.1, claw pointing down, claw opens if empty |
| WALL (B) | Arm down, lift 12.4, claw level |
| CHAMBER (X) | Arm up, lift 9.6, claw level. Driver is already backed off |
| BASKET (Y) | Arm up, lift 26.1. Raise first, then drive in |
| CLAW (right bumper) | Toggles. Closing at FLOOR: lifts 3. Closing at WALL: lifts 4, backs 6 |
| SCORE (right trigger) | CHAMBER: first press lift to 5.6; second opens, raises 3, backs 6. BASKET: opens, backs 8, goes to FLOOR pose. FLOOR: opens |
| D-pad up/down | Lift +/- 1 in |
| HANG UP (left bumper) | Arm straight up, lift 15 |
| HANG (start) | Retracts to 0, then fires the latch |
| CANCEL (back) | Stops any motion; releases the latch if pressed again |

Sticks drive and turn. Software holds heading, slows acceleration with the lift up, and after a back-off moves the lift before swinging the arm.

**One SPECIMEN cycle from a SPIKE MARK:** drive to the mark, FLOOR, CLAW; drive to the zone, SCORE; WALL; drive in to the stubs, CLAW; drive to the CHAMBER, CHAMBER; drive in to the stubs, SCORE, look, SCORE. The driver stays out of the zone while the HUMAN PLAYER works, and calls "out" before the player reaches in.

TELEOP order: five SPECIMENS (two off-field alliance SAMPLES, three SPIKE MARKS), the second neutral to the BASKET, retries, climb.

## AUTO and end of match
**AUTO:** yellow preload to the HIGH BASKET, then the neutral SPIKE MARK SAMPLES one trip each, then a LOW RUNG touch (LEVEL 1). Every trip starts from the corner, which fixes both position and heading; the pickup itself is by encoders. Build and prove 1+0, then 1+1, then 1+3.

**LEVEL 2:** face away from the SUBMERSIBLE. HANG UP (hook seat 22). Back up until the rear wheels meet the barrier. HANG. The front stays on the tiles while the robot pitches forward, leaves them at lift about 5.8, and ends nose down. To undo before the latch: HANG UP again.

## Geometry checks (`python3 geometry.py`, all C)

| Check | Result |
|---|---|
| Start | 16.5 wide x 17.55 long x 17.6 high (lift 0.25, arm -44) |
| Largest in use | 16.5 x 21.8 x 48.5. The arm cannot reach farther, so no software limit is needed for 20 x 42 |
| BASKET drive-in | arm clears the near rim by 0.49; sample bottom 1.75 over the far lip; travel spare 1.3. Raising while seated would hit the basket |
| CHAMBER drive-in and snap | arm clears the pipes by 3.8; clip bottom 1.75 over the pipe; claw 31 to 27 |
| WALL | jaw tips stop 0.19 short of the wall face, so nothing leaves the FIELD |
| BASKET 5 to 9 in from each wall | arm 42 to 63 degrees, lift 25 to 27; stub spacing narrows at 5. Under 5 does not fit |
| Leaving a target | swinging the arm after the CHAMBER back-off clears the pipes by only 0.21 (software backs 8 to widen this if tests touch); lowering after the BASKET back-off clears the rim by 4.65 |
| CHAMBER push | arm holds about 49 N; rear wheels keep 70% of their load; CLIP force unknown |
| Lift | stall 301 N against 92 N (9.3 kg, A) |
| Hang, whole retraction | rear wheels ride up the barrier face (lift 12.9 to 5.5, up to 1 in of overlap to be pushed out); LOW RUNG clear by 1.5 elsewhere; arm 10 or more from the HIGH RUNG |
| Hang, end | pitch 88 degrees, lowest point 3.1 (2.4 to 4.3 with the centre of mass 1 in off); nothing below barrier height near it; 3 N along the slides, 2.3 Nm at their base (peak 11.9 during the lift) |

Statics only: no swing or friction.

**Drops** (`flight.json`): HIGH BASKET from 47.5 up, hit rate low / mid / high 0.98 / 0.98 / 0.98 on the stubs (0.5 in error), 0.45 / 0.80 / 0.98 by eye, about 0.6 mid at 1 in off. OBSERVATION ZONE from 1.5: 0.99 / 1.00 / 1.00.

## How it is built
Printed: claw, wrist, mounts, latch guides, stub tips. The hang load goes through metal only (hooks, cross plate, slides, base brackets). Signs on both side rails between the wheels, switch on the left deck, battery strapped in the rear tray, cut edges filed and capped. Bring the REV servo page to inspection and check the HD Hex label reads REV-41-1291.

Order: chassis (driver practice); slides; arm and claw (all scoring); stubs; hang; AUTO.

## Unproven, worst first
1. **CHAMBER hang.** Stub and pipe positions are read off pictures, outrigger feet are unknown, CLIP force and how a CLIP sits are unknown. Test: barrier 2 in and pipe at 26 on a frame, real CLIPS, 20 approaches from the alliance area, spring scale.
2. **Slides carrying the robot** (no load rating). Test: 20 kg on the hooks, sideways and along.
3. **The hang motion** (swing, barrier contact, 88 degree attitude). Test: chassis, slides and hooks ballasted to 9.3 kg on a braced 1 in bar at 20 in with a 2 in board under it.
4. **Wall pickup** with no wrist roll and an unknown wall height. Test: a student hangs 20 SPECIMENS; grab each.
5. **AUTO pickups** by encoders. Test: 20 runs of 1+1.

## Changes after review

| Finding | What I did |
|---|---|
| Drive 1, mechanism 1-3: LEVEL 3 | Dropped for LEVEL 2 (15 points less); tilt, chassis hooks, gates, ratchet gone; new motion computed throughout |
| Drive 2: no CHAMBER locator | Stubs stop on the barrier, claw over the pipe. Opponents can still push: stands |
| Drive 3: wall by eye | Claw sits 0.94 behind the stubs. No wrist roll: stands |
| Drive 4: tall tower on light tilt | Tilt removed |
| Drive 5: AUTO | Re-reference each trip, 1+1 first; pickups stay dead-reckoned |
| Drive counts | Automatic lifts and back-offs; climb is two presses. Floor and zone line-ups stay by eye |
| Mechanism 4: hang load | No pivot, metal path, latch pin. Slide rating still unknown |
| Mechanism 5: height | Slide base at 6: 17.6 |
| Mechanism 6: basket range, stubs | Arm angle set per measured basket: 5 to 9 in covered, under 5 not. Outrigger clearance unchecked |
| Rules 10.5.3 C: stubs on tiles | No HIGH RUNG in the plan |
| Rules R101, R104, G420 | Start margins above; reach physically limited; rear face starts 0.5 outside the rung |
| R204 | Lift 1.2 in off the rung; pin nearly unloaded, pull knob |
| R202, R401, R601 | Stated under How it is built; not drawn |
| R501, R502, R701 | Label check; servo settled legal; Control Hub priced |
| G413; G419, G431, G432 | Claw stays inside the wall; "out" call, which only the team can enforce |
