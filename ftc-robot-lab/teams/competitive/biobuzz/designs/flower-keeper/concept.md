# flower-keeper

The robot pulls POLLEN out of FLOWER bottoms or picks POLLEN and NECTAR off the TILES into an open tray that holds 3. The tray rides a steep linear slide up to a lip 22.9 in high, and a soft side wheel pushes balls off it one at a time into a FLOWER top. It never launches.

Robot dimensions below are assumed or computed from assumed ones.

6 motors (4 drive, 1 lift, 1 intake), 1 servo. Starts 17.8 x 17.8 x 17.7 in; largest 17.8 x 20.3 x 27.6 in (computed). No rule-given weight limit.

## Sketch

See `sketch.svg` (side and top view).

## Mechanisms

**Drive base.** Two side pods (|y| 4.0 to 8.9 in) with an open middle 8 in wide. 2 omni wheels front, 2 traction rear, 90 mm, one motor each; the two motors on a side share a hub port. Pods are tied by a low rear cross-member and the lift spool shaft, both under the tray.

**Intake.** A TPU flap roller, radius 3.25 in, 6.4 in wide, on two swing arms pivoting 14 in up. One motor, chain down the arm. An elastic holds it forward (axle at x = 4.7 in, z = 4.2 in; x is measured forward from the robot's middle). At a FLOWER, a bumper ring on the hub meets the middle ring and the arm swings back to x = 2.9. Flaps brush the top of the bottom POLLEN and drag it up over the lower ring onto a fixed 21 degree ramp.

**V funnels and front bumpers.** Two angled plates guide the FLOWER to the middle. The front face touching the wall sets the depth. Both are adjustable.

**Tray.** Open channel, 4.0 in inside, 11 in long, floor sloping 5 degrees down to the front. Holds 3 of either size (3 NECTAR = 10.8 in).

**Metering wheel.** A vertical-axis TPU flap wheel, radius 1.5 in, poking through one tray wall at the lip. It pinches the front ball against the far wall. Turning in, it pulls a ball off the ramp; stopped, it holds the balls; turning out, it pushes the front ball off. REV servo in continuous mode (needs datasheet). Last ball in is first ball out.

**Lift.** A two-stage slide pair leaning 77 degrees from the floor, one each side of the tray. One motor, spool shaft and string. The lip goes from (x -0.4, z 1.6) to (x 4.4, z 22.9). Elastic cord carries some of the weight.

## Path of a ball, and clearing jams

| Step | Path | Jam clearing (driver) |
|---|---|---|
| 1 | Floor or FLOWER bottom to flap roller | Reverse the intake, back off |
| 2 | Ramp to metering wheel | Reverse both; the arm lifts over a stuck ball |
| 3 | Held in tray | Pulse the wheel out and in |
| 4 | Tray rises | Lower it; the top is open to hands after the match |
| 5 | Lip into FLOWER | Pulse again; if a ball perches on the ring, back off and re-approach |

With power off, balls lift out of the open tray and from under the arm (required, p.123).

## One scoring cycle

1. Driver drives to a FLOWER with NECTAR nowhere near its bottom (G418: NECTAR may not be removed), squares to the wall, runs intake and wheel; counts 3 balls. There is no ball sensor, so the driver does the counting.
2. Driver backs off, drives to another FLOWER, presses "pour". Software raises the tray. **The tray must be up before the robot is within 1 in of the wall**, or the lip catches the top ring from below.
3. Driver squares up until the front touches. Lip is over the ring.
4. Driver taps "one ball" for each ball. Software pulses the servo.
5. Driver backs off before lowering (same ring clash). Software lowers.

Never control more than 4 (p.106): 3 in the tray and at most 1 on the ramp.

## AUTO and end of match

- Start: touching the wall, not at a FLOWER. 3 pre-loaded POLLEN in the raised tray, the 4th on the TILES touching the robot.
- AUTO: leave the wall and park in the LOADING ZONE.
- Before the last minute: POLLEN only into FLOWERS (the early-scoring question in Section 10.5.2 is open; ask the Q&A).
- Last 60 s: human player enters NECTAR in the LOADING ZONE. Collect 2 or 3, pour one per FLOWER, first as bottom NECTAR, later as top. To pour a NECTAR before POLLEN from one load, collect the POLLEN first.
- End: park in the LOADING ZONE.
- GARDEN: the intake's forward position reaches a ball touching the wall. Untested.

## Geometry checks (computed by script; field sizes sourced, robot sizes assumed)

| Check | Result |
|---|---|
| Lip over FLOWER top ring (21.5, sourced) | 1.4 in |
| Lip at x 4.4; ring opening spans x 3.9 to 7.9 (FLOWER centre 3 in from wall, read off a picture) | inside, 0.5 in from the near edge |
| Highest point, 3 NECTAR raised (limit 29) | 27.5 in |
| Start height, lip held at 13 (limit 18) | 17.6 in; rear of tray at x -8.8, rear face -8.9 |
| Longest, tray low (limit 24) | 20.3 in |
| 16.5 in rails at 77 degrees, top | 17.3 in |
| Lift travel along slide | 21.8 in, 10.9 per stage |
| Flap overlap on bottom POLLEN / on wall GARDEN ball | 0.55 / 0.69 in |
| Gap, rising tray to forward intake | 1.1 in |
| Room to lift bottom POLLEN over the 0.43 ring under the 3.55 middle ring | needs 0.43, has 0.75 |
| Lift spool torque (2.5 lb moving, 0.5 in spool, both assumed) | 0.3 N·m before friction; motor data needs datasheet |

Thin margins: start height 0.4 in, rear of tray at start 0.1 in, both on assumed sizes.

## How it's built

Printed (about 1.1 kg, assumed): tray, flap roller, metering wheel, swing arms, ramp, funnels, mounts, spools. PETG structure, TPU flaps. Bought: slide pair, string, elastic. Owned: motors, servo, wheels, extrusion, chain, bearings, battery.

Order: (1) side pods and wheels, drive it; (2) ramp, intake, funnels; test on a printed FLOWER bottom; (3) slides, spool, motor; (4) tray and metering wheel; test pouring into a printed top; (5) wiring, signs, start-position hold.

## What's unproven, worst first

1. **Pulling POLLEN out of a FLOWER from above.** Grip needed to lift it over the ring is unknown. Test: print the bottom section; spin a TPU flap roller on a drill over it; 30 pulls.
2. **Pouring into a 4.0 in ring.** NECTAR has 0.2 in a side; we assume a ball whose centre is inside the ring rolls in. Lateral aim rests on funnels and a FLOWER of unknown width. Test: printed top and backstop, roll balls off a ledge at offsets of 0 to 2 in.
3. **One wheel for two ball sizes.** It must hold and release single 2.8 and 3.6 in balls. Test: tray section and servo, 30 releases of each, mixed.
4. **Frame stiffness.** Open-middle chassis, rails cantilevered from each pod with no top crossbar; the tip may sway more than the aim allows. Test: build the frame, hang 3 lb at the tray, measure sway.
5. **Motor length in a 4.9 in pod** and the slide choice. Test: lay out the real motors before cutting.
6. **Real FLOWER position and width.** Check the field CAD.
