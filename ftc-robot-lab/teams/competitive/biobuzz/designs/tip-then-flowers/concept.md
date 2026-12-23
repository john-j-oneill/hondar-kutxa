# tip-then-flowers: fixed-angle shooter with a separate NECTAR claw

Numbers are marked **S** (sourced: facts, field.md, parts.csv), **C** (computed) or **A** (assumed). Sketch: `sketch.svg`.

## Changes after review

| Finding (reviewer) | Done | Still open |
|---|---|---|
| POLLEN may not pass under the roller core (mechanism 1) | Printed roller with 0.35 hubs, axle 3.4: 3.05 gap | rig test |
| FLOWER reach margin, ring in the way (mechanism 2) | Flaps radius 2.5 stick out ahead of the frame: 3.05 reach against 2.75 | pull force, opening width |
| Launch motor too slow if a cartridge is needed (mechanism 3) | 3:1 cartridge plus 60:30 step-up: 4150 rpm free | test |
| Start length 17.8 of 18 (mechanism 4, rules) | Arm pivot 8.5 ahead; claw stows inside the frame: 15.5 | none |
| Narrow speed window (mechanism 5, driving 1) | Driver aims for 31 to 38; 28 to 42 stays usable | real balls |
| Motors not drawn, width (mechanism 6) | All motors, hubs, battery drawn; drive motors high on chain; 17.3 wide | real-part layout |
| Fifth piece (rules, driving 2) | Lane holds 4 POLLEN at most; claw close blocked at 4, intake stops at 3 when loaded | software only for the claw |
| Spilled balls in funnel (rules, driving 2) | Lid over funnel and ramp | claw notch stays open on top: driver waits for spill to land |
| Flaps and a low NECTAR (rules) | No FLOWER-bottom pickup in last 60 s | driver rule |
| NECTAR at the intake (rules, driving 2) | Stops at the hub; reverse | test |
| Signs, switch, unpowered removal (rules) | Places given; lid lifts, jaws push open | wiring and fuses at build |
| NECTAR run hard to line up (driving 3) | Notch funnels the pickup; stop fingers set front to back | sideways by eye |
| Claw hit behind robot (driving 4) | Claw and arm end inside the frame on the floor | a raised or level arm is still exposed |
| Fire button does nothing (driving 5) | Failing check shown; manual fire | none |
| Funnel arching (driving 2) | Not changed | test |
| Flaps may snag the FLOWER (rules, G415) | Soft printed flaps; reach is deliberate | flaps fold on the middle ring: test for snagging |
| Expansion Hub needed (brief-12) | Kept: 7 motors, hub is owned (brief-11) | small mark against |
| Claw is a second robot for one minute (driving 5) | Kept: it is the match plan | none |

Rejected: none outright. Rules' 23.7 with a held NECTAR was right for the old layout; it is now 23.2.

## What it does
It picks up POLLEN with a front roller and launches them from a single wheel and a fixed 70 degree hood into the up CELL. A claw on a rear arm, separate from the POLLEN path, picks one NECTAR off the LOADING ZONE TILE and drops it into the top of a FLOWER. POLLEN and NECTAR never share a mechanism.

## Mechanisms
**Drive.** Four mecanum wheels (bought, not owned), four HD Hex UltraPlanetary motors. Frame 13 long, 17.3 wide (A), open at the rear of the claw lane (a 5.6 wide, 8.5 deep notch). All four motors sit high and drive by #25 chain, so none is in the ball lane or the notch floor: two left motors stacked ahead of the arm pivot, two right motors over the right wheels (sketch).

**Intake and ramp.** One printed roller, 11.5 wide, on an owned 400 mm hex shaft: TPU flaps, radius 2.5, on hubs of radius 0.35, axle 3.4 up at the frame front, so flaps stick 2.5 ahead of everything (A). A funnel narrows to a 3.3 wide single-file lane. A ramp of about 36 degrees rises from the floor to the launch wheel entry (ball centre 6.1, C), with 1 in grip wheels above the balls pushing them up a printed floor. One HD Hex drives roller and ramp through chain. A printed lid covers funnel and ramp so spilled balls cannot settle there; it lifts off by hand. The hub leaves 3.05 under it (C), so a NECTAR (3.6) cannot pass.

**Gate.** A servo pin holds the first ball short of the wheel.

**Launcher.** One 90 mm grip wheel (second one as flywheel mass), axle 9 up and 4.6 ahead of the rear face. A TPU-lined hood wraps behind it (ball squeeze 0.25, A). One HD Hex with a 3:1 cartridge, stepped up 2:1 by owned 60 and 30 tooth gears, motor beside the wheel at 10 up. The ball leaves at 10.2 high, 1.9 ahead of the rear face, going forward and up at 70 degrees over the robot.

**NECTAR claw.** Its own 4.8 wide lane beside the ball lane. Arm pivot 14.35 up, 8.5 ahead of the rear face; pivot to claw 14.4 (C). The beam is cranked 1.5 above the pivot-to-claw line so it clears the FLOWER ring. Core Hex with 30:60 gears, hard stops at both ends. One servo closes a moving jaw against a fixed one (open 4.6 inside, 5.4 outside, closed on 3.6). On the floor the whole claw is inside the frame, in the notch, whose walls funnel the NECTAR (about 1 to each side). The jaws grip the ball from left and right, parallel to the pivot, so it cannot roll out as the arm turns and no wrist is needed.

## Path of a game piece, and clearing a jam
| Step | How it moves | If it jams |
|---|---|---|
| TILES / FLOWER bottom to roller | driver drives into it | one button reverses the roller |
| roller to funnel to ramp | chain-driven wheels | reverse; funnel is open on top to see and reach between matches |
| ramp to gate | ball waits, rollers slip on it | reverse, then run again |
| gate to wheel to CELL | servo opens, wheel throws | reverse the wheel to drop the ball back to the ramp |
| TILE to claw | driver backs the notch over the NECTAR, closes | open jaws, pull forward, retry |
| claw to FLOWER | arm preset up, back to the FLOWER, open | if it rests on the rim, nudge sideways; if not held, drive away |
| NECTAR touches the intake | stops at the roller hub | reverse the roller |
| Power off | balls and NECTAR stay put | lift the lid and take balls out; push the jaws open by hand |

## One scoring cycle
**Driver:** drives into POLLEN until the count light says full; drives to the up side of the HIVE, aiming for 31 to 38 from the opening's lower lip (28 to 42 usable); presses aim; holds fire; drives to the next balls (the other side after a TIP).
**Software:** counts balls and stops the intake; holds wheel speed; turns to the CELL using the webcam tag cluster; opens the gate once per ball when at speed and in the distance band; a rumble or light says which check is failing; a manual fire button skips the tag and distance checks.
**FLOWER run, last 60 s only:** driver backs the notch over a NECTAR in the LOADING ZONE, then backs to a FLOWER with the arm up until the two stop fingers touch it, lines up sideways by eye, and presses drop. Software runs the arm presets.
**Piece limit (G407):** the ball lane physically holds 4 POLLEN and no more. NECTAR in the claw is a separate place: software will not close the claw while the count is 4, and stops the intake at 3 while the claw is commanded closed. An empty close is cleared by reopening.
**Driver rules:** no FLOWER-bottom pickup in the last 60 s, when a FLOWER may hold a NECTAR the flaps could drag (G418); NECTAR goes into the claw only for the FLOWER run.

## AUTO and end of match
**AUTO:** start with the rear face touching the wall on the up CELL's side. Drive forward about 16 (C), which also earns LEAVE. Launch 4 pre-loads. If time allows, take the GARDEN or a FLOWER bottom and launch again. Park in the LOADING ZONE.
**End:** NECTAR into two FLOWERS in the last minute, two LOADING ZONE trips, then PARK.

## Geometry checks (script, no air drag unless said)
- Opening: lower edge 53.5 (S) 19 from the HIVE centre line, upper edge 65.6 at 12 (S).
- 70 degrees, one speed, 28 to 42 from the lip: 204 to 215 in/s, +/-2.6%. Aimed band 31 to 38: 201 to 215, +/-3.4% (C). Peak 59.7.
- With drag for an assumed 300 in/s terminal speed: +/-1.9% over 28 to 42, +/-3.2% over 31 to 38 (C on A).
- Wheel: about 2250 rpm needed if the ball moves at half surface speed; 4150 free with 3:1 and 2:1 step-up (C on A: 6000 rpm motor).
- Heading tolerance about +/-13 degrees (C).
- Start: frame 13 + flaps 2.5 = 15.5 long; 17.3 wide plus two side signs = 17.5; 17 high (limit 18, S). The claw is inside the frame.
- Largest: arm level with a NECTAR 23.2 long (limit 24, S). Arm at its 44 degree hard stop: claw top about 26.4 (limit 29, S). One side only.
- Claw on floor: ball centre 1.8 up, 1.4 inside the rear face, arm at -60 degrees; finger tips 0.2 inside (C).
- Claw at FLOWER: ball centre 23.8, 2.4 behind the rear face, arm at +41 degrees (C). With the fingers touching a FLOWER surface 2.4 from its centre (A) the ball is over the centre. Arm underside 23.3 over the ring (21.5, S) (C).
- NECTAR 3.6 in a 4.0 ring (S): 0.2 a side to fall in untouched. A ball whose centre is inside the ring should roll in (A).
- FLOWER bottom: ball on the TILE (centre 1.4), flaps reach 3.05 with 0.25 squeeze; 2.75 needed to keep the hub clear of the middle ring (C on A). Flaps fold against that ring.
- Off the floor: 3.05 under the hub, flaps down to 0.9 (C on A); ball 2.8 (S).
- Arm load about 12 kg-cm before gearing (C on A). Check the Core Hex torque.
- POLLEN centres in the lane, from the rear face: 6.0, 8.3, 10.5, 13.2 (C); the fourth sits under the roller.

## Packaging (assumed part sizes; not yet laid out with real parts)
Width 17.3: left wheel and plate 2.5, claw notch 5.6, divider 0.2, ball lane 3.3, right side 5.7 (wheel below; motors 4.5 long above). Two hubs stacked over the front of the claw lane, 9 to 12 up, ahead of the arm. Battery on the right side at 6 up. Main switch on the right side plate, 9 up, away from arm and wheel. Robot signs (6.5 x 2.5) on the left and right faces, 9 to 11.5 up, 3 to 9.5 from the rear. Only the HIVE CELL tags of our own alliance are used for aim.

## How it's built
**Printed (PETG, TPU liner and pads):** roller, hood, launcher plates, ramp pan, funnel, lid, gate, arm end and jaws, towers with stops, stop fingers, mounts, signs; about 1.3 kg (A).
**Owned:** motors, servos, extrusion, shafts, bearings, gears, chain, grip wheels, battery, Expansion Hub (brief-11).
**Bought or to confirm:** mecanum wheels, Control Hub (if not already owned), webcam, two count sensors, switch, fuse, wire. Part numbers and prices are missing where `concept.json` says so.

**Order:** (1) test rig: wheel, hood and motor on a board, tune speed with real balls; (2) drive base; (3) intake, funnel, ramp; (4) mount launcher and gate; (5) arm and claw, which can be built by a second group at any time; (6) camera, sensors, software.

## What's unproven, worst first
1. **Single-wheel launch repeatability to a few percent with holed balls.** Test: the step 1 rig, 40 worn balls at 28, 34 and 40, fresh and low battery.
2. **One roller for both floor and FLOWER, and the funnel feeding single file** (11.5 to 3.3 can arch). Test: roller on adjustable side plates with a funnel, printed lower and middle rings, 50 pickups from a mixed pile; set axle height and flap length there, and check the flaps do not snag (G415).
3. **A NECTAR wedging under the roller hub**, including opponent NECTAR (G408). Test: same rig, 20 approaches; reverse must throw it clear.
4. **FLOWER front shape.** The stop fingers assume a surface 2.4 from the FLOWER centre at 6 up, and pull force and opening width are unknown. Test: printed FLOWER, then the field CAD; set finger depth and arm preset.
5. **Catching a NECTAR with the notch and jaws, and the whole run inside 60 s.** Test: 20 full trips on a driven base against a clock.
6. **Placing without bounce-out**, sideways line-up by eye. Test: printed ring and backstop, 0 to 1.5 offset.
7. **Fit in the 17.3 width and frame stiffness with a notch and no front or rear floor crossmember there.** Test: cardboard layout with real parts before printing plates.
8. **Control of a fifth piece** rests on software for claw plus lane. Test: try to make it happen in practice.
9. **Legality paperwork:** motor and servo values come from search results, not opened pages; bring datasheets.
