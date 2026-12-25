# known-spots-only: tilting slide tower, arm and claw

## What it does
A mecanum robot picks single SAMPLES off flat floor with a claw on a short arm, drops them in the HIGH BASKET or in the OBSERVATION ZONE, and hangs SPECIMENS on the HIGH CHAMBER. It never reaches into the SUBMERSIBLE. The same two vertical slides, mounted as a tower that tilts, climb to LEVEL 3 with two pairs of hooks.

## Sketch
`sketch.svg`: scoring side view, end-of-climb side view and top view at one scale.

Numbers are marked **S** (sourced), **C** (computed, `geometry.py`) or **A** (assumed). u is inches forward of the chassis rear face.

## Mechanisms

| Mechanism | Job and how it works | Main dimensions | Drive |
|---|---|---|---|
| Chassis | Mecanum, open at the front centre so the arm can pass | 14 long x 16.5 wide (A); 75 mm wheels (S) | 4 HD Hex, 18.9:1 (S) |
| Tower | Two 4-stage Viper slides side by side, pivoting on the lift shaft at u=6, height 6.5 | 11.34 retracted, 27.4 travel, 1.22 kg each (S); tilt -20 (forward) to +46 degrees (back) (C) | Lift: 2 HD Hex, 27.4:1, on the pulley shaft. Tilt: Core Hex, 10T:40T chain |
| Arm | Pivots on the carriage, 4.5 up the tower and 1.5 forward | 13 to claw centre (A) | Core Hex, 10T:40T chain |
| Wrist and claw | Jaws with top lips take a downward push; wrist end stop takes the CHAMBER load | | 2 servos |
| Slide hooks | On the top stage, 3.5 behind the tower axis. Aluminium, sprung gate, mouth down | 6 up the tower when retracted (A) | none |
| Chassis hooks | Same hooks on two rear posts, outside the tower | u=-1, height 11 (C) | none |
| Ratchet | Holds the lift shaft after the buzzer; a stop at -20 degrees holds the tilt | | 1 servo |
| Wall stubs | Two front-corner stubs reaching 2.75 past the chassis, length adjustable | tips at u=16.75 (C) | none |

Motors 8 of 8, servos 3. An Expansion Hub is needed (owned).

## Path of a game piece and clearing jams

| Step | Action | Jam or miss |
|---|---|---|
| Floor to claw | Arm -50, claw 1.9 past the front | Open, back up, retry |
| Claw to HIGH BASKET | Lift 26.5, arm +50, stubs on both walls, open | On the rim: lower the arm to push it in, or re-pick from the floor |
| Claw to OBSERVATION ZONE | Arm -35, open | Re-pick |
| Wall to claw (SPECIMEN, clipped by the HUMAN PLAYER) | Arm +10, close | Re-grab, adjust lift |
| Claw to HIGH CHAMBER | Lift 10, arm +50, drive in, lift down to 6 to snap, open | Not seated: still held, lift and repeat. Arm stalls: software stops and lifts |

## One scoring cycle (SPECIMEN from a SPIKE MARK)
- **Driver:** drives to each place; presses "floor", "drop", "wall", "chamber", "snap"; works the claw; stays out of the zone while the HUMAN PLAYER is in it.
- **Software:** holds heading, moves lift, arm and wrist to each preset, holds them, limits length.

TELEOP order: five SPECIMENS (two off-field alliance SAMPLES, three SPIKE MARKS), the second neutral to the HIGH BASKET, retries, climb.

## AUTO and end of match
**AUTO:** yellow preload, then the three neutral SPIKE MARK SAMPLES, nearest first, into the HIGH BASKET, stubs on the corner walls. Touch the LOW RUNG (LEVEL 1).

**LEVEL 3** (arm folded up throughout):
1. From outside the SUBMERSIBLE ZONE: tilt +32, lift 13, back up until the slide hooks are over the LOW RUNG.
2. Retract fully. The robot lifts and swings nose down; the chassis hooks pass above the rung.
3. Extend 1.6. The chassis hooks settle on the LOW RUNG; the robot is now off the tiles by 2.0.
4. Tilt to +46 and extend about 19. The slide hooks rise in front of the LOW RUNG and catch the HIGH RUNG.
5. Retract while tilting to -20. The robot leaves the LOW RUNG; skids on the rear face ride over it until the bottom clears.
6. Engage the ratchet. Gravity rests the tilt on its -20 stop.

## Geometry checks (`python3 geometry.py`)

| Check | Result (C) |
|---|---|
| Starting size | 16.5 wide, 17.75 long, 17.85 high: inside 18, height margin only 0.15 |
| Largest in use | 16.5 x 36.5 (chassis-relative) x 49 high: inside 20 x 42 |
| HIGH BASKET | claw at 47.5 with 26.5 of 27.4 travel; arm is 1.2 above the near rim (0.6 of that is the arm itself) |
| HIGH CHAMBER | claw from 31 down to 27, can press to 25.5; 1.9 past the chassis front |
| CHAMBER push | arm can hold 57 N at 50 degrees against 12.8 Nm stall; CLIP force unknown |
| Lift force | stall 301 N against 94 N weight (9.6 kg A): 31 percent; uses the kit's 120 mm of travel per pulley turn (S) |
| Tilt torque | worst 5.7 Nm of 12.8 (45 percent); the coaxial lift shaft adds up to about 1.8 Nm (not in that figure) |
| Climb: intermediate hang | 2.0 off the tiles; tower centre line 1.6 from the LOW RUNG (needs 1.1) |
| Climb: end | lowest point 21.3, LOW RUNG top 20; 20.7 to 22.2 with the centre of mass 1 in off |

The climb figures are side-view statics with assumed masses. They do not include swing, friction, or the path while resting on the LOW RUNG.

**Drops** (`flight.json`; a drop has no speed or angle to choose):

| Drop | Release | Range that goes in | Hit rate low / mid / high |
|---|---|---|---|
| HIGH BASKET, stubs on both walls | 46.7 high, over centre | height 45.5 to 52 tried, all go in at centre | 0.98 / 0.98 / 0.98 |
| HIGH BASKET, placed by eye | same | 1 in either side goes in; 2 in misses | 0.45 / 0.80 / 0.98 |
| LOW BASKET (fallback) | 29 high | centre | 0.98 with stubs |
| OBSERVATION ZONE | 3.5 high | centre to 4 in toward the wall | at centre 0.99 / 1.00 / 1.00 |

Stub rows assume 0.5 in distance error. Basket position is picture-read, so stub length is set on a real field.

## How it is built
- **Bought:** 2 slide kits, mecanum wheels, Control Hub, switch, fuse, wire, signs, ratchet, pulley adapters, aluminium hook plate. Motors, servos, extrusion, sprockets, chain and Expansion Hub are owned.
- **Printed (PETG, TPU tips):** claw, wrist, carriage, pivot blocks, hook gates, skids, mounts, adapters.
- **Order:** chassis (driver practice); upright tower and lift; arm and claw (all scoring); slide hooks (LEVEL 2); tilt; chassis hooks (LEVEL 3); stubs and AUTO.

## Unproven, worst first
1. **LEVEL 3 transfer** (57 degrees nose down, two handovers, rung riding the rear face). Test: plywood side plates with slides and hooks, ballasted to 9.6 kg, on braced 1 in bars at 20 and 36.
2. **Slides and belts carrying the robot** on an offset hook; no load rating found. Test: hang 20 kg at full and short extension.
3. **CHAMBER snap force.** Test: spring scale on a clipped SAMPLE and 1.05 in pipe; above 40 N, add arm reduction.
4. **Stub referencing** (picture-read positions). Test: 20 drops and 20 hangs on a taped or real field.
5. **Claw tolerance with no wrist roll.** Test: hand-held claw at 1 in and 15 degree errors.
6. **Time left over:** pieces are few and each SPECIMEN waits for the HUMAN PLAYER. Test: drive the cycle with the chassis alone.
7. **Servo REV-41-3334 legality.** Check its datasheet, or use REV-41-1097.
