# hive-tips: layout (blocky model)

Source: `layout.json` (rebuilt from scratch with `scripts/layout.py`; the old unfinished file was replaced). Poses: start, full, pickup_halfway, pickup, repark_halfway, spot_B. Pictures in the scratchpad `qh/l1/shots`. Field placed as in `games/biobuzz/field.md`; the robot's origin is its start centre.

## What fits

- Start box: 17.0 long, 17.59 wide, 16.61 high in, against the 18 in cube. Closest: width, 0.41 in spare. Size sources: concept.json (17.6 x 17.0 x 17.0, sourced via robot-13 to 15).
- Max envelope (18 x 24 x 29): every pose fits, with the same bounding box as start.
- Four POLLEN in the magazine: ball spacing 2.8 in, column walls 11.6 in long. Balls clear the walls by 0.175 in per side (3.15 interior, 2.8 ball). Leftover length above the fourth ball is 0.3 in, so a fifth cannot seat (matches the concept).
- Park: tail on the audience wall (Y = -72), nose 36 in from the up-CELL lower edge, against the concept's 35.5 in. No overlap with the hive.
- Launcher wheel, intake, chute, hood, column: no overlap in start.

## What does not fit (real faults, left overlapping)

1. **Gate swing (full pose).** Opening S1 90 degrees hits the launcher motor (0.16 cu in), the launcher wheel (0.37) and the flywheel backplate (0.25). With the launcher directly below the magazine and the 17 in envelope, I found no hinge or swing path for a 3.55 in blade that clears it. My hinge is at the rear bottom corner, a placement choice; a slide gate or a moved launcher is needed.
2. **Nose sign in the FLOWER (pickup pose).** The nose sign sits inside the FLOWER tube above the opening (0.72 cu in). Any nose insertion past the pipe face puts the sign inside the tube, so the concept's nose face cannot be used for pickup. The concept's own fallback (top face) is the fix; not applied, because the concept states the nose face.
3. **Small grazes (0.03 cu in each).** Ball landing on the flywheel (fire pose) touches the magazine front corner. Intake shaft touches the picked-up ball (pickup pose).

## Parts the concept did not place (best free spot, assumed)

- Four passive omni wheels with brackets and axles (2 per side). The concept gives no count for non-driven wheels.
- Side rails, drive mounts, flywheel backplate ("ball rest", placed behind the wheel at X 4 in).
- S1 pivot and horn at the rear bottom corner of the magazine; S2 servo at z 8 in (the concept gives only the pivot height).
- Intake ramp is not separate: I folded it into the two funnel halves.
- Gate housing not modelled. The blade is the magazine floor.
- Not modelled: ball flight, S2 sweep motion, switch test coupon (not robot parts).

## Text and sketch disagreements

- Park has the scoop and launcher on the nose facing the field, but the FLOWER retrieval opening also faces the field. The robot must turn 180 degrees for pickup and back to park. The concept does not state this turn; I modelled it (pickup_halfway and pickup poses). Cycle time is not assessed.
- Magazine top: concept says 15.8 in; my walls and cap give 16.6 in. Both are inside 17 in.
- Chute length: concept 14.6 in; mine 15.0 in (end placed to meet the top port).
- Side sign: the concept's "-X side face" is the robot's left side (layout +y).

## Depends on placeholders

- FLOWER position is approximate (+/-1 to 2 in, gaps #9). The pickup result and the nose sign clash depend on it.
- Field walls: height 4 in and thickness 0.5 in are assumed (not in the field notes).
- Servo ears (2.15 in tip to tip), intake wheel (1 in), magazine wall thickness (0.2 in), and the 2.8 in ball are assumed or ball-variable.

A clean result is not a proof that the mechanism works. Nothing here tests gate force, pull-out or launch speed.
