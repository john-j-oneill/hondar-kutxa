# fill-the-garden: the pen

Marks: (S) sourced, (C) computed by script, (A) assumed. Coordinates are inches from field centre; red GARDEN is X -72 to -49 on the audience wall (Y = -72) (S, field-19).

## Changes after review

| Finding | Done | Still open |
|---|---|---|
| Mechanism 1, driving 1: no 5th ball fits beside our pre-loads (window 0, C) | Accepted. Plan on 4. TELEOP delivers only when the strip has room | The robot can add at most 4 balls until someone removes some |
| Driving 2: going back risks the balls already there | Driver rule: stay out unless there is room | Judging "room" from the station |
| Mechanism 2: oversize balls (+0.15) do not fit | Pen 12.0 inside (was 11.6). Start set from the real 4th staged ball with a 0.1 feeler | Real ball sizes |
| Mechanism 3: raised gate clips the wall | Accepted and recomputed: with the new gate it passes the cheek tips by 0.56 mid-swing, so raise at least 2 in short. Fully up it is 0.4 behind the tips (opening is now 55 degrees) | Relies on the driver |
| Mechanism 4: arms and servo had no room in the width | Arms now run over the balls (underside 4.8) to a flap inside the cheeks; nothing outside the pen; servo on the deck | Flap stiffness, servo strength |
| Mechanism 5: motors not drawn, lengths unknown | Rear axles offset (13 and 15.8 behind the tips) so the motors lie side by side, no new parts | Motor cross-section under 2.8 assumed; turning scrubs one traction wheel |
| Mechanism 6: NECTAR clearances near zero | Deck underside 4.0, pen 3.8 inside with gate down (NECTAR 3.75 max) | 0.05 spare at the largest NECTAR |
| Fifth ball in the pen | 5 cannot sit in a row. Gate down, a zigzag of 5 does not fit (12.2 needed at -0.15). Gate up with tips on the wall, 5 undersize POLLEN could (11.25) | Driver must not load 5 (G407) |
| Driving 3: depth slack | Unchanged depth logic: push until both cheeks touch | Test |
| Driving 4: can the driver see the last inch | None | Test |
| Driving 5: cheeks take every hit | 2 spare cheeks, two-screw mounts | |
| Rules: pre-loads in the GARDEN at setup may be penalized (10.5) | Fallback added (see AUTO) | Ask the Q&A |
| Rules: signs, switch, wiring not specified | Signs and switch specified below; wiring to R604-R610 at build | Driver station part number |
| Rules: servo not checked | REV-41-3334: 2.1 A stall, 1.73 W at 6 V, within 4 A and 8 W (S, search results, page not opened) | Keep the document for inspection |
| Rules: PARK only 1.5 in into the zone | AUTO ends with body centre at X -62 (8.5 in inside, C) | |

## What it does

The robot is a two-motor tank drive with a shallow, bottomless pen on its front and a one-servo gate across the pen's mouth. At setup its 4 pre-loads sit on the tiles inside the pen, inside our GARDEN, and in AUTO it backs away and leaves them there, then parks. In TELEOP, if the GARDEN has room, it carries loose balls (up to 4) there and pushes them to the wall; it parks at the end.

## Read this first: how much room there is

- The 4 staged POLLEN leave 11.8 in of strip (C). A single row takes 5 more, but a pen cannot place a 5th beside our 4 (window 0, C).
- So the robot's ceiling is its 4 pre-loads, unless balls are removed. An emptied strip takes 8 by pen, in two trips, if the balls sit well (C).
- G304 and 10.3.4 also let pre-loads sit on the tiles touching any robot (S). A much simpler robot could be set up the same way.

## Sketch

See `sketch.svg`. d below is distance behind the cheek tips, which touch the wall.

## Mechanisms

**Pen.** Job: place, carry and hold balls. Two cheeks and a back bar, no floor; balls roll on the tiles.

- 12.0 wide inside, 12.5 outside; back bar face at d 4.2; cheeks 0.25 thick, 3.2 high (A, chosen).
- Holds 4 POLLEN in a row (11.2 nominal, 11.8 oversize) or 3 NECTAR (10.8) (C).
- With cheek tips on the wall, a ball on the back bar is 1.4 (POLLEN) or 0.6 (NECTAR) off the wall; it counts if under 2 (C).
- Driven by: the drivetrain.

**Gate.** Job: keep balls in while turning and reversing. A full-width flat flap (11.8 wide) on two arms that run back over the balls to a hinge on the deck at d 7.0, 4.9 high.

- Down: flap from 1.6 to 4.9 high, inside face at d 0.4; pen is then 3.8 deep (C).
- Up (55 degrees): flap bottom 8.6 high, 0.4 behind the tips; top of gate about 10.7 (C).
- Mid-swing it reaches 0.56 past the tips (C). The swing does not press into a ball of either size (C).
- Driven by: 1 servo on the deck at one hinge, a bolt pivot at the other. Torque need not checked against the servo (A: light printed part).

**Drive.** Two REV HD Hex motors (REV-41-1291 in the REV-41-1600 kit) with UltraPlanetary gearboxes, each on its own rear 90 mm traction wheel; two 90 mm omni wheels in front at d 6.5. The rear axles are offset, d 13 and 15.8, so the motors pass each other. Wheel outer ends ride in 608 skateboard bearings on printed sleeves. Body 15 wide x 13.25 long (A). Tank drive cannot strafe. 2 of the Control Hub's 4 motor ports.

**Signs and switch.** Two 7 x 3 plates on the left and right side rails, red or blue with 2.25 white numbers, one pair per colour (R401-R403). Switch on the rear face, clear of the wheels.

## Path of a game piece, and jams

| Step | Driver's fix if it goes wrong |
|---|---|
| Setup: 4 pre-loads against the back bar, over the free strip | Re-place by hand before the match |
| AUTO: robot reverses straight 6 in before turning | A dragged ball is re-penned in TELEOP |
| Pick up: gate up, drive over a loose ball | Caught on a cheek tip: back up, re-aim |
| Hold: gate down | Flap lands on a ball: lift, drive on 2 in, lower |
| Deliver: gate up 2 in short, drive until both cheeks touch | Balls roll ahead on stopping; nearer the wall still counts |
| Leave: reverse straight | Ball follows the pen: stop and push it back |

A ball under the body is cleared by driving off it; the deck underside is 4.0 high (A).

## One scoring cycle (TELEOP, only when there is room)

- **Driver by hand:** checks the strip, drives over loose balls, lowers the gate, drives to the corner, lines up by eye in slow mode, raises the gate 2 in short, touches the wall, reverses.
- **Software:** tank mixing, two gate positions, slow mode. No vision, no auto-align.

## AUTO and end of match

- **Setup:** cheek tips on the audience wall, pen outer edge 0.1 from the 4th staged ball (nominally X -60.7), set with a printed feeler (G302). Gate up.
- **AUTO:** reverse 6 in, turn, drive along our side at about X -55, angle in past the left FLOWER and end at X -62 in the LOADING ZONE, stopped. Roughly 100 in (C; the FLOWER's depth is not given). LEAVE, PARK, and the 4 pre-loads stay.
- **Fallback if the Q&A says setup pre-loads are penalized:** start elsewhere on the audience wall with the balls in the pen, gate down, and drive them into the strip in AUTO. The sideways window is about 2.35 in with balls anywhere in the pen (C). Encoder accuracy is untested, and PARK may not fit in the time.
- **TELEOP:** check the GARDEN, since either alliance may empty it (S, score-45). If there is room, fetch POLLEN spilled from HIVES or our NECTAR (S, G426; counts, score-44). Not blue NECTAR (G408). Otherwise stay clear of the GARDEN.
- **End:** PARK.

## Geometry checks (from a script)

| Check | Result |
|---|---|
| Start size, gate up | 15 W x 17.7 L x 10.7 H, inside 18 x 18 x 18 |
| Largest size, gate mid-swing | 15 x 18.3 x 10.7, inside 18 x 24 x 29; fixed by the hinge |
| Body front with tips on the wall | d 4.45, beyond a staged ball's 2.95 reach |
| Rear wheel ends | d 14.8 and 17.6, within the 17.7 length |
| Arms over back bar (top 4.5) | underside 4.8 |

## How it's built

Printed (about 1.4 kg (A), Bambu P2S, parts split to fit; bed assumed at least 250 mm): deck quarters, side rails, motor mounts, bearing blocks, sleeves, back bar, 4 cheeks, gate arms and flap halves, hinge posts, tray, 4 sign plates, feeler.

Bought: 2 drive motors, 1 servo, 4 wheels, hex shaft, 8 skateboard bearings, fasteners, plus Control Hub, battery, switch, driver station and gamepad. The team's parts list is empty. **All prices need a vendor page.** The control system is outside the brief's motor/servo/filament figure but is required.

Order, five 2-hour practices (A): 1 side rails, motors, wheels; 2 deck, hub, battery, wiring; 3 drive it, pen; 4 gate and servo, signs; 5 AUTO and delivery practice.

## Unproven, worst first

1. **It is worth very little:** at most our 4 balls unless the strip is emptied. Test: tape the strip, set 4 real POLLEN, then 4 more.
2. **Hand placement may do the same, or setup pre-loads may be penalized.** Test: ask the Q&A.
3. **Staged balls get nudged** at setup and AUTO (0.1 gap). Test: cardboard pen on a pushed cart, 20 pull-backs.
4. **Delivery depth and skew** (5 degrees is 1.1 in across the pen), and whether the driver can see it. Test: same cart, 20 approaches by a child from the station.
5. **Motors may not fit** even side by side. Test: check REV's drawing before printing mounts.
6. **Gate:** servo strength and flap catching balls. Test: print arms and flap, run with the servo.
7. **AUTO path** by encoders with a partner in the way, and the scrub from offset axles. Test: 10 runs on tiles.
