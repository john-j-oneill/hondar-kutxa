# hive-tips: layout (blocky model)

Source: `layout.json`, checked with `python3 scripts/layout.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips games/biobuzz`
(**0 problems**; `clashes.json` empty). Frame: x forward, y left, z up; origin at the start centre, tail on the audience wall.
Poses: start, full (S1 blade open), pickup_halfway, pickup, repark_halfway, spot_B, handover_mouth, handover_port.

## Size

- Start: 17.00 long, 17.59 wide, 17.17 high in (declared 17.6 × 17.0 × 17.3). Inside the 18 in start cube.
- Every pose fits the 18 × 24 × 29 envelope.

## Magazine, chute and hand-overs (K5)

- Column: walls 12.0 in along a 45° axis; four balls at 2.8 in pitch (worst-case band 11.8 in) inside 12.0; cap top 17.2 in.
- Feed: the chute is a 4 in wide channel, 15 in long, parallel to the column, at Y +4 — beside the launcher wheel (Y ±0.5) and backplate (Y ±1.5), and outside the column's side walls. Its top end sits over a side feed port (column wall L cut at column t 9–12).
- Balls at each hand-over (group `ball`, shown only in their pose):
  1. **FLOWER → intake:** `pollen in grip` at contact with the grip wheel (X 9.5, 1.9 in from the axle), pose `pickup`.
  2. **Intake wheel → chute mouth: NOT RESOLVED.** `ball at chute mouth` (X 8.0, Y 4.0, Z 5.6), pose `handover_mouth`. The mouth is 4 in to the side and about 4 in above the grip wheel axle (ball centres about 5.7 in apart). No printed jog fits between the wheel, backplate, funnel halves and the pickup ball. This is the open fault; the layout shows no clash because no part bridges the gap.
  3. **Chute → column:** `ball at feed port` (column t 10.5, offset −0.3, Y 0.5), pose `handover_port`.
  4. **Column → flywheel:** `ball on wheel` (X 6.0, Z 7.17), pose `full` after the blade opens.
  5. **Flywheel → CELL:** flight, see `flight.json` (release at the hood lip, X 7.2, Z 7.2 in).

## Fault fixes this round

- **Gate crank:** 2.55 in crank gives 3.6 in of slide at 90° (chord 2 × 2.55 × sin 45°); the blade slides 3.6 in to −Y in `full`.
- **Release point:** hood lip X 7.2 in from the robot centre, Z 7.2 in. Setpoint 228 in/s (flight.py, `flight.json`).
- **Sign panel:** top sign 3.0 × 6.5 × 0.1 in at X −6.9, Z 16.65, on a 0.6 in post at (−7.5, 3.5, 9.9) standing on the deck plate; side sign 6.5 × 0.1 × 3.0 in (R403 margin).
- **Switch:** REV-31-1387 on the rear panel at Z 7.5 in (plate Z 5–10), above the 4 in audience wall.
- **S2 servo and arm: removed** (driving review). The clear door is the jam access.
- **Clear door:** removable side panel on the chute's outer side (Y 5.9), two fasteners; nothing hinges.
- **Pickup ball:** at contact (earlier fix).
- **Closed blade:** at the outlet bottom (t −0.11), 0.1 in below the walls.

## Joints allowed by `ok_with` (real joints, not clashes)

- Omni axles through their brackets (4).
- Intake shaft into the intake grip wheel hub, and through the funnel wall (scoop half L).
- S1 horn on the S1 servo output.

## Parts placed for the concept (positions decided in concept.md, "Positions for the parts the layout placed")

- Omni wheels ×4, brackets and axles; side rails; drive mounts; flywheel backplate: accepted as placed.
- S1: sliding blade on −Y (changed; pushrod not modelled). Gate housing: none.
- Intake ramp: folded into the funnel halves (funnel halves now at Y ±1.9, outboard of the ball path).
- Top-sign post: new. Switch plate: moved to Z 5–10.

## Turn between park and pickup

`pickup_halfway` at 90° and `pickup` at 180°; `repark_halfway` back to 0°. About 2.6 s per collect-and-launch trip (assumed). In concept.md.

## Depends on placeholders

- FLOWER position is approximate (±1 to 2 in, gaps #9).
- Field walls: height 4 in and thickness 0.5 in are assumed.
- Servo ears, intake wheel (1 in), magazine wall thickness (0.2 in), 2.8 in ball, the sign post, the S1 servo position, and the pushrod (not modelled) are assumed.
- The omni bracket fixing to the chassis and the S1 slide guides are not modelled.

A clean result is not a proof that the mechanism works. Nothing here tests the intake-to-chute hand-over, gate force, pull-out, launch speed or turn time.
