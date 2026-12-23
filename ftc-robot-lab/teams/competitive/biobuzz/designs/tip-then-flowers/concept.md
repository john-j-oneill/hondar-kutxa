# tip-then-flowers: fixed-angle shooter with a separate NECTAR claw

Numbers are marked **S** (sourced: facts, field.md, parts.csv), **C** (computed) or **A** (assumed). Sketch: `sketch.svg`.

## What it does
It picks up POLLEN with a front roller and launches them from a single wheel and a fixed 70 degree hood into the up CELL. A claw on a rear arm, separate from the POLLEN path, picks one NECTAR off the LOADING ZONE TILE and drops it into the top of a FLOWER. POLLEN and NECTAR never share a mechanism.

## Mechanisms
**Drive.** Four mecanum wheels (bought, not owned), four HD Hex UltraPlanetary motors. Frame 12.5 long, 17 wide (A). Rear motors drive direct under the ramp; front motors sit high and drive by #25 chain so the ramp can reach the floor.

**Intake and ramp.** One roller of flap wheels, 11.5 wide, axle 3.0 up at the frame front, flaps 1.5 proud (A). A funnel narrows to a 3.3 wide single-file lane. A ramp of about 30 degrees rises from the floor to the launch wheel entry (ball centre 6.1, C), with 1 in grip wheels above the balls pushing them up a printed floor. One HD Hex drives roller and ramp through chain. The lane mouth is 3.2 high so NECTAR (3.6) cannot go in.

**Gate.** A servo pin holds the first ball short of the wheel.

**Launcher.** One 90 mm grip wheel (second one as flywheel mass), axle 9 up and 4.6 ahead of the rear face. A TPU-lined hood wraps behind it (ball squeeze 0.25, A). One HD Hex, no gearbox. The ball leaves at 10.2 high, 1.9 ahead of the rear face, going forward and up at 70 degrees over the robot.

**NECTAR claw.** Its own 4.8 wide lane beside the ball lane. Arm pivot 13.2 up, 7 ahead of the rear face; pivot to claw 14.9 (C). The beam is cranked 1.5 above the pivot-to-claw line so it clears the FLOWER ring. Core Hex with 30:60 gears, hard stops at both ends. One servo closes two side jaws (open 5.6, closed on 3.6). The jaws grip the ball from left and right, parallel to the pivot, so it cannot roll out as the arm turns and no wrist is needed.

## Path of a game piece, and clearing a jam
| Step | How it moves | If it jams |
|---|---|---|
| TILES / FLOWER bottom to roller | driver drives into it | one button reverses the roller |
| roller to funnel to ramp | chain-driven wheels | reverse; funnel is open on top to see and reach between matches |
| ramp to gate | ball waits, rollers slip on it | reverse, then run again |
| gate to wheel to CELL | servo opens, wheel throws | reverse the wheel to drop the ball back to the ramp |
| TILE to claw | driver backs the open jaws round the NECTAR, closes | open jaws, pull forward, retry |
| claw to FLOWER | arm preset up, back to the FLOWER, open | if it rests on the rim, nudge sideways; if not held, drive away |
| NECTAR touches the intake | 3.2 mouth stops it | reverse the roller |

## One scoring cycle
**Driver:** drives into POLLEN until the count light says full; drives to the up side of the HIVE, 28 to 40 from the opening's lower lip; presses aim; holds fire; drives to the next balls (the other side after a TIP).
**Software:** counts balls and stops the intake; holds wheel speed; turns to the CELL using the webcam tag cluster; opens the gate once per ball when at speed and in the distance band.
**FLOWER run, last 60 s only:** driver backs the claw onto a NECTAR in the LOADING ZONE, then backs up to a FLOWER with the arm up and presses drop. Software runs the arm presets and refuses a fourth POLLEN while the claw is loaded.

## AUTO and end of match
**AUTO:** start with the rear (claw on the floor) touching the wall on the up CELL's side. Drive forward about 12 (C), which also earns LEAVE. Launch 4 pre-loads. If time allows, take the GARDEN or a FLOWER bottom and launch again. Park in the LOADING ZONE.
**End:** NECTAR into two FLOWERS in the last minute, two LOADING ZONE trips, then PARK.

## Geometry checks (script, no air drag unless said)
- Opening: lower edge 53.5 (S) 19 from the HIVE centre line, upper edge 65.6 at 12 (S).
- 70 degrees at 208 in/s ball speed: every distance from 28 to 42 (lip to exit) goes in; the common speed window is 204 to 215, or about +/-2.6% (C). Peak height 59.7 (C).
- With drag for an assumed 300 in/s terminal speed: one speed still covers 28 to 42, window 236 to 245, about +/-1.9% (C on A). Retune speed on the real balls.
- Wheel speed about 2250 rpm if the ball moves at half the wheel surface speed (C on A); expect more with slip.
- Heading tolerance about +/-13 degrees (20 wide opening) (C).
- Start: 14 body and roller + 3.8 claw behind = 17.8 long, 17 wide, 17 high (limit 18, S).
- Largest: arm level gives 23.1 long (limit 24, S). Arm at its 48 degree stop: claw top about 26.3 (limit 29, S). Arm extends one side only.
- Claw on floor: ball centre 1.8 up, 2.6 behind the rear face, arm at -50 degrees (C).
- Claw at FLOWER: ball centre 23.8, 3.5 behind the rear face, arm at +45 degrees (C). Ball bottom 0.5 above the ring (21.5, S); ring outer edge 2.4 from centre (S) leaves 1.1 to the robot face; arm underside 23.1 over that edge (C).
- NECTAR 3.6 in a 4.0 ring (S): 0.2 a side to fall in untouched (C). A ball whose centre is inside the ring should roll in (A).
- FLOWER bottom: roller flaps reach 2.65 horizontally to a ball in the lower ring; 2.4 needed (C on A: flap radius 1.5, robot stops at the ring edge).
- Arm load about 12 kg-cm before gearing, for 250 g claw with NECTAR and 150 g beam (C on A). Core Hex torque is not in the files; check its datasheet.
- Capacity: gate to roller holds 3 balls fully and the 4th under the roller (C, tight).

## How it's built
**Printed (PETG, TPU liner and pads):** hood, launcher plates, ramp pan, funnel, gate, arm end and jaws, towers with stops, mounts, signs; about 1.0 kg (A).
**Owned:** motors, servos, extrusion, shafts, bearings, gears, chain, grip and flap wheels, battery.
**Bought or to confirm:** mecanum wheels, Control Hub and Expansion Hub (if not already owned), webcam, two count sensors, switch, fuse, wire. Part numbers and prices are missing where `concept.json` says so.

**Order:** (1) test rig: wheel, hood and motor on a board, tune speed with real balls; (2) drive base; (3) intake, funnel, ramp; (4) mount launcher and gate; (5) arm and claw, which can be built by a second group at any time; (6) camera, sensors, software.

## What's unproven, worst first
1. **Single-wheel launch repeatability to about +/-2% with holed balls.** Test: the step 1 rig, 40 balls at a cardboard opening at true height and lean, at 28, 34 and 40.
2. **Intake and funnel feeding single file without jams**, including a NECTAR hitting the mouth. Test: cardboard funnel and one roller, 50 pickups from a pile.
3. **Pulling POLLEN from a FLOWER bottom** with flaps; force and opening width unknown. Test: print the lower ring and pipes, pull with the roller. If it fails, TILES and GARDEN still feed the launcher.
4. **Catching a NECTAR in the jaws while reversing.** Test: servo jaws on a stick, 20 tries from a driven base.
5. **Placing into the FLOWER without bounce-out.** Test: printed top ring and backstop, drop from 0.5 with 0 to 1.5 offset.
6. **Ball capacity and fit in the 17 width** (lane, claw lane, motors, hubs). Test: cardboard layout with the real parts.
7. **UltraPlanetary motor and servo legality details** (inventory_check.md unknowns 1 and 2). Test: read the datasheets.
