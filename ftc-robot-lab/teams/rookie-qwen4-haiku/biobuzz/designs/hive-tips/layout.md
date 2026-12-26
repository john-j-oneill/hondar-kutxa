# hive-tips: layout (blocky model)

Source: `layout.json`, checked with `python3 scripts/layout.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips games/biobuzz`
(**0 problems**; `clashes.json` is empty). Poses: start, full (S1 gate open), pickup_halfway, pickup, repark_halfway, spot_B.
Field placed as in `games/biobuzz/field.md`; the robot's origin is its start centre, with its tail touching the audience wall at the start.

## What fits

- Start box: 17.00 long, 17.59 wide, 16.89 high in, against the 18 in cube. Closest: width, 0.41 in spare. The concept declares 17.6 × 17.0 × 17.0. Size sources: `concept.json` (sourced via robot-13 to 15).
- Max envelope (18 × 24 × 29): every pose fits, with the same bounding box as start.
- Four POLLEN in the magazine: 2.8 in ball spacing, column walls 11.6 in long, balls clear the walls by 0.175 in per side. Leftover above the fourth ball is about 0.3 in, so a fifth cannot seat.
- Park: tail on the audience wall, nose 36 in from the up-CELL lower edge (concept 35.5 in). No overlap with the hive.
- Pickup: the ball sits at its contact with the grip wheel (1.9 in from the axle = 1.4 ball + 0.5 wheel), and clears the intake shaft and the funnel halves.

## Faults found in the first layout and how each was fixed

1. **Gate swing into the launcher (full pose).** A hinged blade at the column outlet swings either into the launcher (outside) or into the column (where the balls sit); no hinge placement avoids both. **Fixed:** S1 is a sliding blade across the column outlet, moved 3.6 in to the −Y side for a pulse (`full` pose). Servo moved to (2.5, −7.2, 7.0) on the −Y side, horn at its output. The 2.3 in crank and pushrod are **not modelled**.
2. **Nose sign inside the FLOWER at pickup (0.72 cu in).** **Fixed:** the sign is now on the top face (2.5 × 6.5 × 0.1 in at X −7.2, Z 16.65) on a 0.6 in post standing on the deck plate. The left side sign is unchanged. Both faces are adjacent and 90° apart.
3. **Graze: magazine front wall on the ball on the flywheel (0.03 cu in, full pose).** **Fixed:** the whole column (walls, cap, blade, balls 1–4) moved 0.4 in up-back along its axis. The cap top rises to 16.9 in (bounding box), still under 17 in.
4. **Graze: intake shaft on the picked-up ball (0.03 cu in, pickup poses).** The ball had penetrated the grip wheel (centre 1.3 in from the axle, contact is 1.9 in). **Fixed:** the ball is at contact, X 9.5. The `ok_with` key for the shaft named a part that does not exist (`intake wheel`); corrected to `intake grip wheel`. No allowance was added to hide a clash.

## Joints allowed by `ok_with` (real joints, not clashes)

- Omni axles through their brackets (4).
- Intake shaft into the intake grip wheel hub, and through the funnel wall (scoop half L).
- S1 horn on the S1 servo output.

## Parts the layout placed for the concept (positions decided in concept.md, "Positions for the parts the layout placed")

- Omni wheels ×4 with brackets and axles: accepted at X ±5.2, Y ±8.4. Bracket fixing to the chassis is not modelled.
- Side rails, drive mounts, drive motors and grip wheels: accepted.
- Flywheel backplate (ball rest) at X 4.0, Z 4.2: accepted.
- S1 position: changed (see fault 1).
- S2 servo and sweep arm at Z 8: accepted.
- Intake ramp folded into the funnel halves: accepted (no separate part).
- Gate housing: not modelled; the blade and the magazine floor make the outlet.
- Top-sign post: new, at (−7.5, 3.5, 9.9), standing on the deck plate. The switch plate and hub are unchanged.

## Turn between park and pickup (not in the first concept text)

The park faces the field with the launcher at the nose. To reach the FLOWER the robot turns 180° on the way (`pickup_halfway` at 90°, `pickup` at 180°), and turns back 180° for the next launch (`repark_halfway` at 0°). Cycle-time effect: about 2.6 s per collect-and-launch trip (assumed; 0.64 s per 180° turn at no load, computed). It is now in concept.md.

## Depends on placeholders

- FLOWER position is approximate (±1 to 2 in, gaps #9); the pickup poses depend on it.
- Field walls: height 4 in and thickness 0.5 in are assumed (not in the field notes).
- Servo ears (2.15 in tip to tip), intake wheel (1 in), magazine wall thickness (0.2 in), 2.8 in ball, and the sign post and servo positions are assumed or ball-variable.
- The S1 pushrod, S1 slide guides and the omni bracket fixing are not modelled.

A clean result is not a proof that the mechanism works. Nothing here tests gate force, pull-out, launch speed or the turn time.
