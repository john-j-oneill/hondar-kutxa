# stock-the-flowers: rear intake, gravity hopper on a four-bar

Tags: (S) sourced, (C) computed, (A) assumed. Sizes in inches. Sketch: [sketch.svg](sketch.svg) (side and top, one scale).

## What it does

A rear roller picks POLLEN and NECTAR off the floor into a single-file hopper that holds 4 POLLEN. A four-bar lifts the hopper, staying level, until a V-shaped fork at the front seats against a FLOWER's top ring. A gate lets balls roll off the front into the FLOWER one at a time: POLLEN during TELEOP, then a NECTAR on top in the last 60 seconds.

## Mechanisms

| Mechanism | Job and how | Main dimensions | Driven by |
|---|---|---|---|
| Drive | Tank: printed driven wheels front, bought omni wheels rear | Frame 16 wide x 15.5 long (A); 90 mm wheels (A) | 2 motors |
| Intake | Roller with flexible flaps squeezes a ball against a fixed ramp and carries it up into the hopper. Folded up at start; rubber bands drop it when the first lift pulls a latch pin | Roller 4 dia x 5 wide (A); ramp 47 deg (C) | 1 motor, coaxial with the fold pivot |
| Hopper | Open-topped channel, floor tilted forward so balls roll to the gate; flap at the rear stops them leaving | 12 long x 3.9 wide, narrowing to 3.75 at the lip; 8 deg; walls 2.5 (A) | none |
| Lift | A four-bar each side of the channel, joined by a cross shaft; rubber bands carry most of the weight; hard stops at both ends | Links 12; -47 to +50 deg (A); rise 18.0 (C) | 1 motor, printed 3:1 gears (A) |
| Gate | Rocker with two pins: lifts the front pin while the rear pin holds the next ball | Pin spacing 2.8 (A) | 1 servo |
| V fork | Fixed under the lip; its two faces touch the ring's near side and centre it | 6 wide at the mouth (A); ring radius 2.4 (S, field-66) | none |
| Rake | Two TPU prongs low on the front, off to one side, that pull a POLLEN out of a FLOWER's bottom opening | 2.3 past the frame, z 1.8 (A) | none |

## Path of a ball and clearing jams

| Step | If it jams |
|---|---|
| 1. Floor to roller and ramp | Reverse the roller; drive forward off the ball |
| 2. Ramp to hopper | Reverse the roller. A fifth ball has nowhere to go and stays on the ramp: reverse at once (4 limit, match-51, S) |
| 3. Roll down to the gate | Drive with a short jerk; lift a little and lower |
| 4. Lift to the FLOWER | Balls are behind the gate; no hand-over |
| 5. Gate to FLOWER | Pulse the gate; back off and re-seat the fork |
| 6. FLOWER full, ball perched | Stop releasing; go to the next FLOWER |

To empty the hopper onto the floor, lower it and open the gate.

## One scoring cycle

| Driver | Software |
|---|---|
| Drives backwards onto POLLEN, holding the intake button; counts to 4 | Runs the roller |
| Turns the front to the FLOWER and stops at least 5 in. short (C: the hopper swings 4.3 further forward mid-lift than when raised) | |
| Presses FLOWER | Moves the lift to its preset and holds it |
| Drives forward until the fork seats | |
| Presses release once per ball | Cycles the gate |
| Backs off, presses LOW | Lowers the lift |

For POLLEN stocked in a FLOWER: drive in with the rake lined up on the bottom opening (the fork and hopper are off to one side and lowered), back out, then collect the ball from the floor with the intake.

NECTAR: pick it up in the LOADING ZONE after 1:00 and release it on top. If it shares a load with 3 POLLEN, take it last so it leaves last (length 12.0 of 12, C).

## AUTO and end of match

AUTO: drive off the wall (LEAVE) and park, using drive encoders. The 4 pre-loaded POLLEN stay in the hopper. TELEOP first minute: place those 4, then collect and stock one or two FLOWERS on our side. From 1:00: NECTAR onto each stocked FLOWER, late enough to be hard to cover, then PARK.

## Geometry checks

From a script, using the assumed link, pivot and hopper sizes above. FLOWER sizes are sourced (field-52 to field-55).

| Check | Value | Limit or need |
|---|---|---|
| Exit floor, lowered / raised | 4.0 / 21.97 (C) | top ring 21.5 (S): 0.47 drop |
| Highest point, NECTAR at hopper rear, raised | 27.3 (C) | 29 (S, robot-22) |
| Start size, W x L x H | 16 x 17.8 x 13.5 (C) | 18 x 18 x 18 |
| Longest after start (mid-lift, intake down) | 23.7 (C) | 24 (S): 0.3 spare |
| Lip past the frame front, raised | 1.3 (C) | FLOWER centre is 1.7 beyond the lip; its near ring edge 0.6 beyond the frame (C) |
| Lip past the ring's inner near edge | 0.3 (C) | ball lands inside the ring |
| NECTAR in 4.0 ring | 0.2 each side (C) | see unproven 1 |
| Hopper sweep to lift cross shaft | 1.26 to shaft centre (C) | must be above 0 plus shaft radius |
| NECTAR on the ramp to cross shaft | 1.2 gap (C) | above 0 |
| 4 POLLEN in a row | 11.2 (C) | 12 |
| Lift torque at level, 0.65 kg hopper end and 0.25 kg links (A) | 2.3 N·m (C); 0.7 if bands carry 70% (A) | motor and gearing to be checked against a datasheet |

The FLOWER's outer pipe size and standoff from the wall are not given (gap 6, gap 9). The fork and frame must be checked on a real or CAD FLOWER.

## Build

Printed (about 2.5 kg, A): frame, tower, links, coupler, hopper, gate, fork, ramp, intake, driven wheels, gears, rake, trays, signs. On a Bambu P2S the frame rails print in two pieces and the links on the diagonal.

Bought: 4 HD Hex motors with gearboxes (REV-41-1600), 1 servo (REV-41-3334), 2 omni wheels, 5 mm hex shafts, about 16 608 bearings, bolts, tubing. parts.csv lists nothing, so every item **needs price** and the budget is not checked. Control Hub, battery, switch and gamepads are extra if not owned.

Order, about 5 practices of 2 hours (A), printing done between them:

1. Frame, wheels, drive motors, electronics; drive it.
2. Tower, links, hopper on bearings; raise by hand; add bands.
3. Lift motor, stops, gate servo, fork; place balls into a test ring.
4. Ramp and intake; feed both ball sizes.
5. Rake, signs, presets, AUTO, driver practice.

## Unproven, worst first

1. **Getting a NECTAR into the ring.** 0.2 per side, and play in the links, frame and hopper adds up. Test: print the top ring and backstop at 21.5, hold the hopper and fork by hand on a cart, release 20 of each ball with the fork offset 0, 0.25, 0.5 and 1.
2. **Printed four-bar stiffness and motor load.** Twist or droop moves the lip. Test: build one side plus hopper, hang 1 kg, measure sag and sideways play at the lip.
3. **One intake for 2.8 and 3.6 balls up a 47 deg ramp.** Test: a cardboard ramp and one printed roller on a drill, both ball sizes, several gaps.
4. **FLOWER capacity.** 5 to 9 balls (A, gap 7), with 4 staged already; our NECTAR may perch above the volume. Test: fill a printed FLOWER with real balls.
5. **Balls rolling and metering at 8 deg.** Test: cardboard channel and a hand-held two-pin gate.
6. **Rake.** It may not grip a ball sitting in the lower ring. Test: pull balls from a printed ring with a full stack. Without it the robot still works from floor POLLEN.
7. **Time.** The printed frame and lift are a lot for a rookie team. Test: time practice 1 and 2.
