# hive-tips: layout (blocky model)

Source: `layout.json`, checked with `python3 scripts/layout.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips games/biobuzz`
(**0 problems**; `clashes.json` empty). A sweep check (the flight wrap around each lift sprocket, radius 0.6–2.1 in, over its wrap arc, Y 3.55–4.45) reports no other part touched in the start pose. Frame: x forward, y left, z up; origin at the start centre, tail on the audience wall.

Poses: start, full (S1 blade open), pickup_halfway, pickup, repark_halfway, spot_B, handover_lift_entry, lift, top_transfer, handover_port.

## Size

- Start: 16.82 long, 17.59 wide, 17.17 high in (declared 17.6 × 16.9 × 17.3). Inside the 18 in start cube.
- Every pose fits the 18 × 24 × 29 envelope.

## One ball, every step

1. **FLOWER → grip wheel:** `pollen in grip` at contact with the 1-in grip wheel (X 9.5, Y 4.0, Z 1.5; 1.9 in from the axle). Pose `pickup`.
2. **Grip wheel → lift flight (hand-over 2):** `ball at bucket` on the lift's wrap flight, on its leading face (X 7.05, Y 4.0, Z 3.77; 2.0 in from the bottom sprocket axle; 2.33 in from the grip axle). The ball rolls over the grip wheel top (Z 2.0) on the way; that roll-over is not in a pose (test in concept.md, unproven #1). Pose `handover_lift_entry`.
3. **Lift (carry):** `ball on lift` on carry flight 2 (at lift distance s = 6.975 in, Y 4.0, X 2.84, Z 9.86). Pose `lift`.
4. **Lift top → transfer ramp (hand-over 3):** `ball on transfer ramp` at rest on the ramp (X −3.32, Y 1.97, Z 15.03; magazine t 10.6, n 0.15). The ball drops from the top flight onto the ramp's high side at magazine t 11.0 (drop path ≥2.1 in from the top sprocket axle). Pose `top_transfer`.
5. **Ramp → magazine port:** `ball at feed port` inside the column at the port (X −3.355, Y 0.9, Z 14.855; t 10.5, n 0.0). Pose `handover_port`.
6. **Magazine:** `ball 1` to `ball 4` on the stack (unchanged). Pose `start`, `full`.
7. **Magazine → flywheel:** `ball on wheel` on the launcher wheel (X 6.0, Z 7.17). Pose `full` (gate open).
8. **Flywheel → CELL:** flight, see `flight.json` (release at the hood lip, X 7.2, Z 7.2 in). Not a layout pose.

## Intake and lift (K6 round)

- **Grip wheel:** 1.0 in dia, 0.5 in wide, axle X 7.6, Z 1.5, on the chute's centre plane Y 4.0 (was Y 0). The intake shaft runs from the Core Hex output face at Y −1.6 to Y 4.7.
- **Lift:** 55° from horizontal; bottom sprocket centre (5.2, 4.0, 3.0) (15 teeth, 1.25 in dia), top sprocket centre (−2.26, 4.0, 13.65) (same), 13.0 in between centres. Carry strand top surface on the lift line, 0.25 in wide slot Y 3.875–4.125. Return strand 1.2 in below the carry line. Rails Y 2.2–3.7 and 4.3–5.8 from s = 0.6 to 11.5 in; inner wall Y 2.0–2.2 and the side clear door Y 5.8–6.0 from s = 2 to 10, both 1.8 in tall.
- **Flights:** 1.5 in tall, 0.9 in wide, 0.15 in thick: three on the carry run (s = 1.5, 5.5, 9.5), two on the return (3.5, 7.5), one on the bottom wrap at −25° (pose `handover_lift_entry`). Four-inch pitch around the loop; the layout is a snapshot.
- **Chain 2:** 10-tooth on the intake shaft (Y 4.6) → 15-tooth on the lift's bottom shaft (Y 4.6), centre distance 2.89 in. Ratio 0.8 of the grip's speed.
- **Transfer ramp:** 2.4 × 2.1 × 0.2 in, tilted 26.6° (surface rises 0.5 in per inch of Y), centred on the magazine axis at t 10.6, Y 2.6, between the lift top and the port's low edge (Y 1.5).

## Magazine (unchanged)

- Column: walls 12.0 in along a 45° axis; four balls at 2.8 in pitch (worst-case band 11.8 in) inside 12.0; cap top 17.2 in.
- Side wall L cut for the feed port at magazine t 9–12 (Y 1.575–1.775). Ceiling (front wall) spans t 0–12, Y ±1.575.

## Checks and clearances (computed; from `layout.json`)

- Bottom sprocket axle to grip axle 2.83 in; flight wrap sweep (2.1 in) clears the grip wheel by **0.23 in**.
- Top sprocket to the magazine cap 3.1 in; top sweep clears the cap and the ramp.
- Drop: ball released 2.1 in from the top sprocket axle; drop path stays ≥2.1 in from the axle; 2.0 in needed (0.6 sprocket + 1.4 ball).
- Ball at the port: 0.18 in to the ceiling (port pose). Ball at the ramp rest: 0.03 in to the ceiling (ramp pose), tight.
- Grip roll-over: ball centre over the grip wheel top at (7.6, 4.0, 3.4), 2.43 in from the bottom sprocket axle (outside the 2.1 in sweep).

## Joints allowed by `ok_with` (real joints, not clashes)

- Omni axles through their brackets (4).
- Intake shaft into the grip wheel hub, through the motor face, and into the 10-tooth sprocket on the shaft.
- Lift bottom and top shafts through their sprockets; chain 2 wraps the two chain sprockets.
- S1 horn on the S1 servo output.

## Parts placed for the concept

- Omni wheels ×4, brackets and axles; side rails; drive mounts; flywheel backplate; S1 gate (sliding blade on −Y, pushrod not modelled); top sign post; switch plate at Z 5–10; team signs: as before.
- Removed this round: the funnel halves (scoop), the chute floor and inner wall, the old side clear door and chute, the old ball at chute mouth and ball at feed port.

## Not resolved and not shown as a pose

- The roll-over (grip wheel → flight) is a physical step between poses `pickup` and `handover_lift_entry`; the layout does not model the motion.
- The chain's tension (no tensioner in the layout), the flights' return positions (snapshot), and the lift's bottom section against the FLOWER's middle ring (the wrap's top at Z 4.2 in, computed) are not checked in a FLOWER model: the FLOWER is drawn only as a field cylinder where it is in the field parts.
- Depends on placeholders: FLOWER position is approximate (±1 to 2 in, gaps #9); field walls: height 4 in and thickness 0.5 in are assumed; servo ears, intake wheel (1 in), magazine wall thickness (0.2 in), 2.8 in ball, the sign post, the S1 servo position, the lift's flights and walls, and the pushrod (not modelled) are assumed.

A clean result is not a proof that the mechanism works. Nothing here tests the roll-over, the ball's drop onto the ramp, the chain's speed match, the gate force, pull-out, launch speed or turn time.
