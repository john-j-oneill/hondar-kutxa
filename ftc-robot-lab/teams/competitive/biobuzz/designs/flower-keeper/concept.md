# flower-keeper

The robot pulls POLLEN out of FLOWER bottoms or picks POLLEN and NECTAR off the TILES into an open tray that holds 3. The tray rides a steep linear slide up to a lip 23.4 in high, and a soft side wheel pushes balls off it one at a time into a FLOWER top. It never launches.

6 motors (4 drive, 1 lift, 1 intake) on 4 Control Hub motor ports (the two drive motors on a side share one; no Expansion Hub), 1 servo, 2 distance sensors. Starts 17.75 x 17.8 x 17.1 in; largest 17.75 x 21.1 x 27.9 in (computed). Robot dimensions are assumed, or computed from assumed ones.

## Changes after review

| Finding | What was done | Still open |
|---|---|---|
| 3 NECTAR do not fit behind the wheel (mech 1) | Agreed (11.16 in needed). Wheel moved 1.1 in forward to 0.3 ahead of the lip; tray 11.2 inside | Assumes a 2.5 in pinch gap |
| NECTAR wedges under the swing arm (mech 2); arm has no stop and could make the robot about 28 in long (rules 1); pivot inside the FLOWER footprint, towers missing (mech 6) | Swing arm removed. Fixed axle at x 2.9, z 4.75 in bearing plates on the pod inner walls; 0.5 in hub; 0.36 in spare over a 3.75 NECTAR | GARDEN balls against the wall are now out of reach |
| No hard stop on the lift (rules 1); slide layout and start pose (mech 5) | Bolted stop on each stage (12.0 and 10.7 in). Carriage-first rigging, so the start pose leaves the middle rail down | Elastic must really make the carriage move first |
| Flaps do not reach the top of the bottom ball (mech 3, drive 2) | Not changed: contact is on the upper shoulder (about 48 degrees, rigid estimate) | Test 1. The flaps must also fold past the middle ring |
| Little fore-aft margin in the pour (mech 4, drive 1) | Lip moved from x 4.4 to 5.5 and up to 23.4. Balls should land in the ring with the FLOWER about 1.5 to 5 in from the wall (assumed roll-off) | Sideways aim; test 2 |
| Lip catches under the top ring (drive 3) | Wall distance sensor: the lift will not move within 4 in of the wall (1.45 needed) | Sensor reading off the wall is untested |
| Nothing stops a fifth ball (rules 3) | Ramp sensor counts; wheel stops at 3; a ball left on the ramp reverses the intake | Not a physical stop: 4 POLLEN fit the tray (10.8 in), so a counting failure can make 5 |
| Ball lost in a pocket behind the ramp (drive) | Spring guard flap rises when the tray leaves; the tray folds it down. Intake runs only at load | Test that it always folds rearward |
| Side hit racks the lift (drive 5) | A brace from each fixed rail to its pod. No top crossbar is possible: the tray passes there | Test 4 |
| Start width margin, signs not placed (rules 4) | Pods 0.15 in narrower each side; sign plates on the two outer pod walls, x -6.5 to 0; width 17.75 | |
| Early POLLEN unsettled (rules 2) | Default: nothing into a FLOWER before the last 60 s | Q&A |
| TELEOP init might move the lift (rules, G403) | AUTO ends with the tray lowered; init moves nothing | |
| Servo and motor legality (rules) | Motor in REV-41-1600 is REV-41-1291; servo 2.1 A stall, 1.73 W at 6 V (search results, pages not opened) | Bring the datasheet; confirm hub and switch ownership |

## Sketch

See `sketch.svg` (side and top view).

## Mechanisms

x is forward of the robot's middle, z is height, y is sideways. Inches.

**Drive base.** Two side pods (|y| 4.0 to 8.75) with an open middle. 2 omni wheels front, 2 traction rear, 90 mm, one motor each. Pods are tied by a low rear cross-member and the lift spool shaft, both under the tray.

**Intake.** A TPU flap roller on a fixed 5 mm hex axle at x 2.9, z 4.75, cut from the kit's 400 mm shaft. Flaps radius 3.5, from y -3.2 to 0.4, so they never share space with the metering wheel; the ramp walls (|y| 2.4) keep every ball under them. One motor in a pod, chain to the axle. Flaps drag the bottom POLLEN over the lower ring onto a fixed 20 degree ramp.

**Guard flap.** A 4.8 wide sprung flap at the ramp top, leaning rearward. The descending tray pushes it flat; it stands up when the tray leaves.

**Funnel plates and front bumpers.** Plates narrow from |y| 4 to the ramp walls and guide the FLOWER to the middle. The front face on the wall sets the depth. Adjustable.

**Tray.** Open channel, 4.0 inside, 11.2 long, floor sloping 5 degrees down to the front. Holds 3 of either size (3 NECTAR need 11.16).

**Metering wheel.** A vertical-axis TPU flap wheel, radius 1.5, through the +y tray wall, axis 0.3 ahead of the lip. It pinches the front ball against the far wall. Turning in, it takes a ball off the ramp; stopped, it holds; turning out, it pushes one off. REV servo in continuous mode. Last ball in is first out.

**Lift.** Two-stage slide pair, 74 degrees from the floor, one each side of the tray, each fixed rail braced to its pod. One motor, spool shaft and string, carriage-first. The lip goes from (x -0.8, z 1.6) to (x 5.5, z 23.4). Elastic carries some of the weight and holds the middle stage down.

**Sensors.** One in a ramp side wall counts balls. One on the front of a pod faces the wall.

## Path of a ball, and clearing jams

| Step | Path | Jam clearing (driver) |
|---|---|---|
| 1 | Floor or FLOWER bottom to flap roller | Reverse the intake, back off |
| 2 | Ramp to metering wheel | Reverse intake and wheel |
| 3 | Held in tray | Pulse the wheel out and in |
| 4 | Tray rises | Lower it |
| 5 | Lip into FLOWER | Pulse again; if a ball perches on the ring, back off and re-approach |

With power off, balls lift out of the open tray and from the open front (required, p.123).

## One scoring cycle

1. Driver drives to a FLOWER with no NECTAR near its bottom (NECTAR may not be removed, p.110), squares to the wall and runs the intake. Software counts and stops the wheel at 3.
2. Driver backs off more than 4 in, drives to another FLOWER and presses "pour". Software raises the tray.
3. Driver squares up until the front touches. The lip is over the ring.
4. Driver taps "one ball" for each ball.
5. Driver backs off more than 4 in, then presses "load". Software lowers.

Control limit is 4 (p.106): 3 in the tray and at most 1 on the ramp while the count is right.

## AUTO and end of match

- Start: touching the wall, not at a FLOWER. 3 pre-loaded POLLEN in the raised tray (lip 13), the 4th on the TILES touching the robot.
- AUTO: leave the wall, park in the LOADING ZONE, lower the tray.
- Before the last 60 s: nothing goes into a FLOWER unless the Q&A says early POLLEN is allowed (p.86 against p.107). The robot collects its 3 and waits near a FLOWER.
- Last 60 s: pour POLLEN; the human player enters NECTAR in the LOADING ZONE; collect 2 or 3, pour one per FLOWER, first as bottom NECTAR, later as top. To pour a NECTAR before POLLEN from one load, collect the POLLEN first.
- End: park in the LOADING ZONE.
- GARDEN: balls against the wall are not collected.

## Geometry checks (computed by script; field sizes sourced, robot sizes assumed)

| Check | Result |
|---|---|
| Lip over FLOWER top ring 21.5 / backstop 22.75 | 1.9 / 0.65 |
| Lip at x 5.5; ring spans x 3.9 to 7.9 (centre 3 in from wall, read off a picture) | inside, 1.6 from the near edge |
| Highest point: rear NECTAR raised / middle rail top (limit 29) | 27.8 / 27.3 |
| Start height, fixed rail top (limit 18) | 17.1 |
| Rear of tray at start against rear face | x -8.81 against -8.9 |
| Longest, tray low (limit 24) | 21.0 |
| Tray length needed: 3 NECTAR / 3 POLLEN / 4 POLLEN (11.2 inside) | 11.16 / 7.98 / 10.78 |
| Lift travel along slide: total, carriage, middle stage | 22.7, 12.0, 10.7 |
| Flap overlap on the bottom POLLEN | 0.40 |
| Hub over a 3.75 NECTAR on floor or ramp | 0.36 spare |
| Tray lip through the stationary flaps while lifting | 0.82 of soft flap bent aside |
| Room to lift bottom POLLEN over the 0.43 ring under the 3.55 middle ring | needs 0.43, has 0.75 |

Thin margins, both on assumed sizes: rear of tray at start 0.09 in; 3 NECTAR in the tray 0.04 in.

## How it's built

Printed (about 1.1 kg, assumed): tray, flap roller, metering wheel, ramp, guard flap, funnels, mounts, sign plates, spools. PETG structure, TPU flaps. Bought: slide pair, 2 distance sensors, string, elastic. Owned: motors, servo, wheels, extrusion, chain, bearings, battery.

Order: (1) side pods and wheels, drive it; (2) ramp, intake, funnels; test on a printed FLOWER bottom; (3) slides, stops, braces, spool; (4) tray, metering wheel, guard flap; test pouring into a printed top; (5) sensors, wiring, signs, start-position hold.

## What's unproven, worst first

1. **Pulling POLLEN out of a FLOWER bottom.** The flaps meet the ring top on the way down and must fold under its edge to reach the ball, then need grip on its shoulder. Test: print the bottom section, spin the flap roller on a drill at the axle position, 30 pulls. If it fails, the next thing to try is side wheels at ball-centre height.
2. **Pouring into a 4.0 ring.** NECTAR has 0.2 a side; we assume a ball whose centre is inside the ring rolls in. Sideways aim rests on funnels and a FLOWER of unknown width. Test: printed top and backstop, ledge at lip height, 20 releases at each offset from 0 to 1, both directions.
3. **One wheel for two ball sizes.** Test: tray section and servo, 30 releases of each size, mixed; also confirms 3 NECTAR fit.
4. **Frame stiffness and racking.** Test: hang 3 lb at the raised tray and strike a pod corner; measure sway and check the slides still run.
5. **Ball count and guard flap.** Test: feed 5 balls quickly, 20 times; lower onto the flap 50 times.
6. **Motor length in a 4.75 pod**, the slide choice and carriage-first rigging. Test: lay out the real parts before cutting.
7. **Real FLOWER position, width and middle ring thickness.** Check the field CAD.
