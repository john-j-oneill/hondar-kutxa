# stock-the-flowers: rear intake, gravity hopper on a four-bar

Tags: (S) sourced, (C) computed, (A) assumed. Sizes in inches. Sketch: [sketch.svg](sketch.svg) (side and top, one scale).

## What it does

A rear roller picks POLLEN and NECTAR off the floor into a single-file hopper that holds 4. A four-bar lifts the hopper, staying level, until a V-shaped fork seats against a FLOWER's top ring. A gate lets balls roll off the front into the FLOWER one at a time: POLLEN during TELEOP, then a NECTAR on top in the last 60 seconds.

## Changes after review

| Finding | What changed | Still open |
|---|---|---|
| Roller 3.83 high never touched a ball (mechanism 1) | Agreed. Roller now 5 dia on a swinging arm that floats above a low stop, tips 2.3 above the floor. Ramp shorter, 44 deg, to a lower hopper (C) | Feeding both balls: test 3 |
| NECTAR bridges lip to backstop (mechanism 2, driving 1) | Agreed. Fork now stops the lip 2.1 short of the FLOWER centre: gap to backstop 3.99, to the far inner edge 4.1, ball 3.6 to 3.75 (C) | Real ring and backstop: test 1 |
| 24.2 long mid-lift (rules, mechanism 4) | Agreed. Links, pivot and intake moved: 23.0 with the fork and the roller on its low stop (C) | Check in CAD |
| No intake stop (R105.B) | Printed low and up stops on both arms; lift stops at both ends | |
| Height margin at the ring (mechanism 5) | Screw-adjustable top stop, 44 to 57 deg: exit 21.0 to 22.8; highest point 28.1 (C) | Set on a real FLOWER |
| Gate spaced for POLLEN only (driving 2) | Rear finger moved to 3.8 behind the front gate, TPU: clears a lone NECTAR, lands ahead of the middle of a second ball (C) | Test 5 |
| Fifth ball (rules G407, driving 4) | The hopper floor ends in a bump 12.0 from the gate. A fifth POLLEN's centre is 12.6 (11.9 if all are small), outside it, so it rolls back down the ramp. The intake reverses when the button is released | Small balls are marginal; the driver still counts. Test 3 |
| NECTAR tight at the lip; 3 POLLEN plus NECTAR is 12.6 (mechanism, smaller) | Channel and lip 3.85. Hopper not lengthened: the NECTAR overhangs the bump 0.6 but its centre is 1.3 inside (C) | The reversing roller may brush it by 0.3 |
| Docking with a tank drive (driving 3) | Driven wheels moved to the rear and omni wheels to the front, so the front can slide as the fork centres it | Crooked approaches: test 1 |
| Docking hits the lift (driving 5) | TPU faces on the fork; slow drive when lifted | Fatigue: test 2 |
| No proven place for motors, hub, battery (mechanism 3) | Frame 17.5 wide. Drive motors crosswise under the hopper, geared to the rear wheels; lift motor high behind the tower; intake motor outboard at the arm pivot; hub and battery in front side bays. All drawn | Motor, hub and battery sizes are not in our files: measure before CAD. Drive motors must fit under 2.7 high and 6.5 long (C) |
| Too many driver actions (driving E) | Holding release repeats; intake reverses by itself | Still 4 or more actions a cycle |
| About 7 practices, not 5 (driving F) | No part cut. The rake is built last and can be left off | Not solved: see Build |
| Signs, latch, loose parts, rake edges, power parts (rules) | Sign plates 6.5 x 2.5 on both outer sides; latch pin tied to the frame; tubing hooked closed; rounded prongs; battery REV-31-1302 and switch REV-31-1387 (S) | Servo REV-41-3334 at 6 V: 2.1 A, 1.73 W, under 4 A and 8 W (S, search result, page not opened) |
| POLLEN in a FLOWER before the last 60 s (rules) | Plan unchanged | **Ask the Q&A before relying on it.** If not allowed, collect early and stock after 1:00 |
| Rake could drag out a NECTAR; opponent NECTAR; spill catching | Never rake a FLOWER with a NECTAR low in it; do not intake the other colour; do not wait under a HIVE | Driver rules, nothing physical |

## Mechanisms

| Mechanism | Job and how | Main dimensions | Driven by |
|---|---|---|---|
| Drive | Tank: printed traction wheels rear, bought omni wheels front | Frame 17.5 wide x 15.5 long; 90 mm wheels (A) | 2 motors, printed gears |
| Intake | Flap roller on two arms presses a ball against a fixed ramp and carries it into the hopper. The arms rise up to 3.5 for NECTAR (C). Folded up at start; dropped by tubing when the first lift pulls a tied latch pin | Roller 5 dia x 5.4 wide, arm 4.5 (A); ramp 44 deg (C) | 1 motor at the arm pivot, tubing belt to the roller |
| Hopper | Open-topped channel, floor tilted forward; bump at the rear | Gate to bump 12; 3.85 wide; 7 deg; walls 2.5, cut down over the rear 2 (A) | none |
| Lift | A four-bar each side, joined by a cross shaft; tubing carries most of the weight | Links 12.5; -52 to +52 deg nominal (A); rise 19.7 (C) | 1 motor, printed 3:1 gears (A) |
| Gate | Rocker: front pin at the lip, TPU finger behind the first ball | Spacing 3.8 (A) | 1 servo |
| V fork | Under the lip, faces at 45 deg, tips 1.0 past the lip | Mouth 4.6; touches the ring 0.4 past the lip (C); ring radius 2.4 (S, field-66) | none |
| Rake | Two TPU prongs low on the front, to one side, pull a POLLEN out of a FLOWER's bottom opening | 2.1 past the frame, z 1.8 (A) | none |

## Path of a ball and clearing jams

| Step | If it jams |
|---|---|
| 1. Floor to roller and ramp | Release the button (it reverses); drive forward off the ball |
| 2. Ramp, over the bump, into the hopper | Release and press again. A fifth ball rolls back off (match-51, S: 4 at most) |
| 3. Roll down to the gate | Drive with a short jerk; lift a little and lower |
| 4. Lift to the FLOWER | Balls are behind the gate; no hand-over |
| 5. Gate to FLOWER | Release again; back off and re-seat the fork |
| 6. FLOWER full, ball perched | Stop releasing; go to the next FLOWER |

To empty the hopper onto the floor, lower it and open the gate.

## One scoring cycle

| Driver | Software |
|---|---|
| Drives backwards onto POLLEN holding the intake button; counts to 4; lets go | Runs, then reverses the roller |
| Turns the front to the FLOWER and stops 7 or more short (C: at least 6.1, as the hopper swings 4.8 further forward mid-lift) | |
| Presses FLOWER | Moves the lift to its preset, holds it, slows the drive |
| Drives forward until the fork seats | |
| Holds release | Cycles the gate, one ball at a time |
| Backs off 7, presses LOW | Lowers the lift |

For POLLEN stocked in a FLOWER: drive in with the rake lined up on the bottom opening (hopper lowered; the fork passes beside it), back out, then collect the ball from the floor.

NECTAR: pick it up in the LOADING ZONE after 1:00 and release it on top. If it shares a load with 3 POLLEN, take it last so it leaves last.

## AUTO and end of match

AUTO: drive off the wall (LEAVE) and park, using drive encoders. The 4 pre-loaded POLLEN stay in the hopper. TELEOP first minute: place those 4, then collect and stock one or two FLOWERS on our side (subject to the Q&A above). From 1:00: NECTAR onto each stocked FLOWER, late enough to be hard to cover, then PARK.

## Geometry checks

From a script, using the assumed sizes above. FLOWER sizes are sourced (field-52 to field-55).

| Check | Value | Limit or need |
|---|---|---|
| Exit floor, lowered / raised | 2.5 / 22.2 (C) | top ring 21.5 (S): 0.7 drop |
| Highest point, NECTAR at hopper rear, top stop | 28.1 (C) | 29 (S, robot-22) |
| Start size, W x L x H | 17.75 x 17.6 x 15 (C) | 18 x 18 x 18 |
| Longest after start (mid-lift, intake on low stop) | 23.0 (C) | 24 (S) |
| FLOWER near ring edge past the frame front | 0.3 (C) | must not hit the frame first; FLOWER base size not given |
| Roller reach along the whole ball path, both sizes | no gap (C) | |
| Folded roller to the cut-down hopper wall / lift motor | 1.1 / 0.2 gap (C, motor radius 1.0 A) | above 0; motor side is tight |
| Lifted roller to lift motor | 0.5 gap (C, same assumption) | above 0 |
| Hopper sweep to lift cross shaft | 3.1 to shaft centre (C) | above the shaft radius |
| Lift torque at level, 0.65 kg hopper end and 0.25 kg links (A) | 2.4 N·m; 0.8 at the motor after 3:1; 0.24 if tubing carries 70% (C) | check motor and cartridge datasheet |

The FLOWER's pipe size and standoff from the wall are not given (gap 6, gap 9). Fork and frame must be checked on a real or CAD FLOWER.

## Build

Printed (about 2.8 kg, A): frame, tower, links, coupler, hopper, gate, fork, ramp, intake, driven wheels, gears, rake, trays, signs. On a Bambu P2S the frame rails print in two pieces and the links on the diagonal.

Bought: 4 HD Hex motors with gearboxes (REV-41-1600), 1 servo (REV-41-3334), 2 omni wheels, 5 mm hex shafts, about 22 608 bearings, bolts, tubing. All 4 motors fit the Control Hub's 4 ports. parts.csv lists nothing, so every item **needs price** and the budget is not checked. Control Hub, battery, switch and gamepads are extra if not owned.

Order, printing done between practices (A). About 5 practices only if two groups work side by side; a single group should expect about 7:

1. Frame, gears, wheels, drive motors, electronics, signs; drive it.
2. Tower, links, hopper on bearings; raise by hand; add tubing.
3. Lift motor, stops, gate servo, fork; place balls into a test ring.
4. Ramp and intake; feed both ball sizes.
5. Presets, AUTO, driver practice; rake if time.

## Unproven, worst first

1. **Getting a NECTAR into the ring, and docking.** 0.2 a side at most, plus play in links, frame and hopper. Test: printed top ring and backstop at 21.5, hopper and fork on a cart with front casters; push in at 0, 5 and 10 deg and 0, 1 and 2 off; release 20 of each ball.
2. **Printed four-bar stiffness, motor load and fatigue.** Test: one side plus hopper, hang 1 kg, measure sag and play; bump the fork 100 times.
3. **One floating intake for 2.8 and 3.6 balls, and rejecting a fifth.** Test: cardboard ramp with a bump, one roller on a drill and a swinging arm, on TILE; then 4 balls in the channel and feed a fifth, small and large balls.
4. **FLOWER capacity.** 5 to 9 balls (A, gap 7), with 4 staged already; our NECTAR may perch above the volume. Test: fill a printed FLOWER with real balls.
5. **Rolling and metering at 7 deg.** Test: cardboard channel and a hand-held two-pin rocker, 20 releases of NECTAR alone and of POLLEN then NECTAR.
6. **Fit of motors, hub and battery.** Test: cardboard blocks at the real sizes.
7. **Rake.** It may not grip a ball in the lower ring. Without it the robot still works from floor POLLEN.
8. **Build time** for a rookie team. Time practices 1 and 2.
