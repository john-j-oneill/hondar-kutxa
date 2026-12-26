# hive-tips robot: interfaces (stage 5, step R2)

**Units:** mm. X right, Y forward, Z up, Z = 0 on the tiles. Layout values (inches) are converted; **measured** = from `cad/model.py` by script; **simulated** = a 2-D drop model, not a test; **assumed** = not checked.

## Ball transfer: lift to magazine (decision)

Facts first. The ball is carried by the top sprocket's outer face, so it does not fall from the lane. Gravity holds it on the chain over the top wrap until about 178 deg (chain 4.5 in/s), and it leaves at **X -102 (lane), Y -111, Z 348, t 266 mm** (t is up the magazine column from its outlet; n is across its depth, the rear wall at n -1.57 in = -40 mm). Measured ramp top face: high edge **X -86.1** (Y 3.39 in), low edge **X -38.4**, t 242 to 303. The plate's outer corner is at 3.48 in. `cad/cad.md` still says 3.58 in: the CAD moved the ramp 0.1 in, so that number is stale.

Simulated (not tested): with no guide, the ball lands on the high edge. With the ball's +Y side against a guide at X -115.6, it lands at **X -80** (0.44 in inside the high edge). As built, the ball would leave the ramp's t-low end at t 242, n -44, X -70, outside the column's +Y wall (X -45 to -40). It misses.

**Decision: four additions, all owned by the intake-lift module:**

1. **Guide plate** on the top outboard block's -X face: X -123.2 to -115.6, Y -127.0 to -82.8, Z 327.7 to 381.0 (layout x -5.00 to -3.26, y 4.55 to 4.85, z 12.90 to 15.00). It overlaps the block by 2.5 mm, so it fuses. Measured: 2.5 mm from the paddles (Y 4.45 edge), no other overlap. Its only contact is the ball, which must be moved in the `top_over` pose to X -80.
2. **Ramp:** keep its position (measured above).
3. **Stop lip** on the ramp's t-low end: t 235 to 241, n -45 to 18, Y -86.4 to -38.1. Measured: at least 3.9 mm from the nominal ball 4 and 4 mm from flights and nuts. It stops the ball at t about 277, so the `handover_ramp` pose moves from t 272 to t 277.
4. **Rear wall extension:** the magazine rear wall runs from t 231 to 307 at n -45 to -40, X -38 to +42. Measured: clear of every part; it touches ball 4 at its nominal place (n -0.17 in). It holds the ball at the column centre so it rolls toward the port (X -45 to -40, t 231 to 307).

**Not measured:** the roll after the lip. Gravity should carry the ball along the lip toward the port. This is assumed. Test: 20 drops from the top, count port entries.

## 1. Modules

| Module | Job | Owns | Space, mm (X, Y, Z) |
|---|---|---|---|
| **intake** (`../cad`, built) | pull the ball from the FLOWER, lift it, transfer it, hold 4, release one | grip wheel, Core Hex, shaft, bushes, collars; lift chain, paddles, links, blocks, rails, side door and pins; transfer ramp and its block; the two additions above; magazine walls, cap, bracket and rear extension; S1 servo, horn, crank, blade; nose colour sensor and bracket | X -208 to 172, Y -144 to 236, Z 16 to 436 (**measured**, bench excluded) |
| **launcher** | throw into the CELL | flywheel REV-41-1600 (direct), 90 mm wheel, backplate, hood halves, hood colour sensor | X -79 to 79, Y 76 to 216, Z 64 to 185 (assumed, layout) |
| **drive** | move, carry the rest | 2 drive motors with cartridges, drive mounts, grip and omni wheels, side rails, chassis plate (not drawn yet), floor under the intake | wheels at X ±213; floor top Z 16 (assumed) |
| **electronics** | power and control | Control Hub, battery, hub and battery tray (Z 79), switch and its rear panel (X 0, Y -216, Z 292), all cables | hub X ±52, Y -171 to -28, Z 81 to 109 (assumed, layout) |
| **signs** | R401 to R403 | top sign post (2 sections), top and side panels | post X -89, Y -191, Z 0 to 340; top panel Z 423; side panel X -222 (assumed, layout) |

Bench stand (posts, base plates, board, feet) is dropped on the robot. It is about 12% of the intake print.

## 2. Joints

- **J1 intake to drive:** 4 M3 x 35 into the drive floor (top at Z 16) at the lift feet (X -28 and -46, Y 99 and 142) and the outboard block feet (X -170, Y 168 and 213). Also two motor-flange feet (X 20 and 154, Y 190). Every intake load goes through these to the drive mounts and wheels.
- **J2 launcher to drive:** backplate screwed to the drive deck. Position assumed.
- **J3 electronics to drive:** tray screwed to the deck at Z 79. Assumed.
- **J4 signs to electronics:** post into the rear panel at X -89, Y -191. Assumed.
- **J5 intake internal:** all blocks, rails and the magazine are screwed in the intake module as built (as built; see cad.md).

## 3. Changes to finished CAD

- **Intake (small, the module's own):** the four additions above; `top_over` ball to X -80; `handover_ramp` ball to t 277; the bush bores (hex, per cad.md item 3); the top inboard block split at the ramp (cad.md item 2).
- **Drive (bigger, for its owner):** a floor top at Z 16 under the intake footprint with the J1 holes. Mass between the wheels is not checked.

## 4. Cables

- Core Hex, from intake to the hub's motor port: about 300 mm. Route under the lift floor rail on the -Y side, out of the paddle band (X -113 to -90) and out of the lane (X -102 ± 40). Assumed.
- Two drive motors and the launcher: hub motor ports. S1 servo: hub servo port. Two colour sensors: hub I2C ports. Battery to switch to hub XT30: 18 AWG, short runs.

## 5. Assembly

Order: (1) drive floor, motors, wheels; (2) intake motor, grip wheel, shaft and collars, on J1; (3) lift blocks, shafts, chain and paddles (turn by hand before the ramp); (4) side door on its pins; (5) magazine, S1 gate and cap; (6) nose sensor; (7) ramp, stop lip, guide and rear extension (printed with their blocks); (8) launcher; (9) electronics. Hub ports and battery XT30 are reachable from -Y at the rear. Assumed. Assembly time is not timed (brief: 4 to 5 practices).

## 6. Budgets

- **Motors:** 4 of 4 (2 drive, launcher, Core Hex). **Servos:** 1 of 4 (S1). Measured by count.
- **Intake, measured:** 2021 g printed, 56 printed parts (13 bench, dropped), 68 h (rough). About 1.8 kg on the robot once the bench is dropped (assumed, 12%).
- **Bought, intake:** 141 rows in report.json, including 17 inserts, 14 nuts, 14 collars, 7 bushes, 6 links. Prices not checked.
- **Size:** intake alone is 15 in long in Y (start cube 18 in), 17.2 in tall (cube 18 in), with the expanded envelope 18 x 24 x 29 in (measured).
- **Other modules:** not modelled, so no numbers.

## 7. Left over from stage 4

- Ball transfer: decided above; drop test needed (intake).
- Hex bush bores (cad.md 3), tapped and pilot holes (4), attachment-link tab thickness (5), top inboard block underside (2): intake.
- Fifth ball, current caps, wiring, battery, switch, 1 N m software cap (6): electronics.
- Tool reach (8): assembly.
- Chassis floor and J1 holes: drive.
