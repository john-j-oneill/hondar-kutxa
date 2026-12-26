# residue-park: layout

`scripts/layout.py` passes: 0 problems, 57 parts (7 assumed sizes), 8 poses (start, full, score_low, score_high, two halfway poses, park, park_half). Generator kept in the scratch folder. Pictures were checked; the model is blocky and a clean result is not proof that the launcher works.

## What fits (closest clearances)

- Start: 15.0 long x 13.0 wide x 17.2 high in, against the 18 in starting cube (0.8 in height margin). The concept says 17.5 high; the model gives 17.2.
- Sizing volume 18 x 24 x 29 in: every pose is inside it.
- Carriage sweep 64.5 to 75.5 deg: no overlap; highest point 17.2 in.
- Rear of the robot 0.5 in off the -Y wall at the launch spot.
- Nip ball tangent to both flywheels. Its contact with the gate pawl is a declared contact (`ok_with`).
- Rear caster top (3.54) sits 0.06 in under the control hub, which floats on standoffs 0.6 in over the deck.

## What doesn't fit, or the concept's numbers conflict

1. **Flywheel height (text vs numbers).** The text gives axle centres 4.0 in apart, a rim gap of 0.457 in, a ball of 2.8 in, a muzzle at Z 5.2, and wheel-plus-guard bottom at Z 3.20. A 2.8 in ball cannot sit in a 0.46 in gap at axle height. It must ride on top, tangent to both wheels, so the axles sit 2.46 in behind the ball along the exit line. Then the axles are at Z 2.9 and the wheel bottoms at about Z 1.2, below the 3.0 in deck. I modelled the tangent case and opened the deck around the wheels. The concept's Z 3.20 holds only if the ball is at axle height, which the rim gap rules out. Real fault: the nip height, the deck opening, or the wheel size has to change.
2. **The two 60T gears cannot mesh.** Pitch diameter is 1.77 in (module 0.75, 60 teeth), on axles 4.0 in apart, so the gap between pitch circles is 2.2 in. The text says they mesh at mid-axle. Real fault: an idler or different centres. Placed as a best guess: one in front of the left wheel, one behind the right.
3. **Drive width with the 75 mm hex stub.** The concept's arithmetic, 2 x (4.33 + 0.24 + 1.0) = 11.1 in, omits the stub. With a 2.95 in stub per side the width becomes 17.0 in, far outside the 13 in envelope. The model follows the arithmetic: the wheel mounts directly on the gearbox boss. The stub must go.

## Parts the concept did not place

- Launcher motor: the only free spot is behind the wheel, in the deck opening. Its position is derived, not given.
- Gate servo, pawl (assumed 1.6 x 0.8 in), elevation servo body (beside the 15T pinion, on a mount block) and the flip cap (assumed box): best free spots.
- Flywheel guard: one back plate, assumed. The R202.I shroud (two halves, open at the throat) is simplified. The plate is not tied to anything in the model.
- Not placed: caster blocks (no room under the deck), 5 mm shafts, bearings, collars, the 75 mm stub, the 20 A fuse, the in-line fuse and wiring. The switch sits on the front deck; the concept does not say where it goes.
- Sign plates (6.5 x 2.5 in, rear and left) have no rail in the model and float.
- Pickup: the concept has no intake. The four pre-loads are hand-loaded (one rests at the nip), so there is no pickup pose.
- Field: red hive rocker, up CELL (floor, walls, roof, three red NECTAR) and the perimeter walls only. Not drawn: the down CELL, the frame legs (only the bounding box is given), the blue hive, FLOWERS, GARDENS and LOADING ZONE tape.

## Text and sketch disagreements

- Magazine: "axis 12.8 in" in one place, 12.4 in in the internal length and in the rise over run (6.6 by 10.5). The model uses 12.4.
- Start: "robot centre 0.5 in aft of Y = -64" (alignment) conflicts with the launch spot, centre -64, rear 0.5 in off the wall. The model uses the launch spot for start, so the start is 0.5 in off the wall, not on it as the sketch shows.
- Park: the zone centre (-66.5, 36) puts the 13 in robot 1.0 in past the perimeter wall. I moved the park pose to X -65.5, against the wall. That is a 1.0 in change, beyond the 0.5 in allowance, so it is reported as a finding and not a shift.

## Results that depend on placeholders

- Perimeter wall: 12 in high, 1 in thick (height not given, gaps #12). Does not change the poses.
- The 17.2 in height depends on the assumed cap box and the cap crown (17.0, sourced in concept text).
- Fault 1 depends on the nip height and wheel diameter. Fault 2 depends on the 60T pitch diameter, computed from module 0.75.
