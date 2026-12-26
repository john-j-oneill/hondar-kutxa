# hive-tips: layout (blocky model)

Source: `layout.json`, checked with `python3 scripts/layout.py teams/rookie-qwen4-haiku/biobuzz/designs/hive-tips games/biobuzz` (**0 problems**; `clashes.json` empty). A sweep check (the flight wrap around each lift sprocket, radius 0.6–2.5 in, over its wrap arc, Y 3.55–4.45) touches no other part in the start pose. Frame: x forward, y left, z up; origin at the start centre, tail on the audience wall.

Poses: start, full (S1 blade open), pickup_halfway, pickup, repark_halfway, spot_B, handover_lift_entry, lift, top_transfer, handover_port.

## Size

- Start: 17.32 long, 17.59 wide, 17.17 high in (declared 17.6 × 17.4 × 17.3). Inside the 18 in start cube. Every pose fits 18 × 24 × 29.

## One ball, every step

1. **FLOWER → grip wheel:** `pollen in grip` at contact (X 9.47, Y 4.0, Z 1.83; ring height, 1.9 in from the grip axle). Pose `pickup`. The nose colour sensor (`POLLEN count sensor (nose)`, X 8.0, Y 6.25, Z 2.6) counts it in.
2. **Grip wheel → lift flight (hand-over 2):** `ball at bucket` resting on the grip wheel top (X 7.6, Y 4.0, Z 3.4). The bottom flight, at −35° in this pose, swings through the sweep and pushes the ball's back (pose `handover_lift_entry`; the flight is shown at −35°, its tip 0.8 in from the grip axle).
3. **Lift (carry):** `ball on lift` on carry flight 2 (lift distance 6.975 in; X 2.62, Y 4.0, Z 9.84). Pose `lift`.
4. **Lift top → transfer ramp (hand-over 3):** `ball on transfer ramp` at rest on the ramp (X −3.32, Y 1.97, Z 15.03; magazine t 10.6, n 0.15). The top flight drops the ball onto the ramp's high side at magazine t 11.5 (drop path ≥2.13 in from the top sprocket axle). Pose `top_transfer`.
5. **Ramp → magazine port:** `ball at feed port` inside the column at the port (X −3.355, Y 0.9, Z 14.855; t 10.5, n 0.0). Pose `handover_port`.
6. **Magazine:** `ball 1` to `ball 4` on the stack. Poses `start`, `full`.
7. **Magazine → flywheel:** `ball on wheel` on the launcher wheel (X 6.0, Z 7.17). Pose `full` (gate open). The hood colour sensor (`release sensor (hood)`, X 8.0, Y 2.4, Z 6.6) counts it out on its trailing edge, after it has left.
8. **Flywheel → CELL:** flight, see `flight.json` (release at the hood lip, X 7.2, Z 7.2 in). Not a pose.

## Intake and lift

- **Grip wheel:** 1.0 in dia, 0.5 in wide, axle X 7.6, Z 1.5, centre plane Y 4.0. The intake shaft runs from the Core Hex output face (Y −1.6) to Y 4.7.
- **Lift:** bottom sprocket centre (X 4.75, Y 4.0, Z 2.9), top sprocket centre (X −2.26, Y 4.0, Z 13.65), both 15 teeth (1.2 in pitch dia). 12.83 in between centres, **56.9°** from horizontal. Carry strand top on the lift line, slot Y 3.875–4.125. Return strand 1.2 in below the carry line. Rails Y 2.2–3.7 and 4.3–5.8, s 0.6–11.5 in. Inner wall Y 2.0–2.2 and the hinged side door Y 5.8–6.0, s 2–10 in, both 1.8 in tall. Hinge knuckles on the door's bottom edge at s 2 and 10.
- **Flights:** 1.9 in tall, 0.9 in wide, 0.15 in thick: three on the carry run (s 1.5, 5.5, 9.5), two on the return (3.5, 7.5), one on the bottom wrap at −35° (shown in the hand-over poses). Four-inch pitch around the loop; the layout is a snapshot.
- **Chain 2:** 15-tooth on the intake shaft (Y 4.6) → 15-tooth on the lift's bottom shaft (Y 4.6), centre distance 3.18 in. Lift speed 1.2× the grip surface.
- **Transfer ramp:** 2.4 × 2.1 × 0.2 in, tilted 26.6° (surface rises 0.5 in per inch of Y), centred at magazine t 10.6, Y 2.6; the drop lands at t 11.5.
- **Colour sensors (REV-31-1557, 1.63 × 0.59 × 0.66 in):** nose (X 8.0, Y 6.25, Z 2.6), outboard, looking across the contact; hood (X 8.0, Y 2.4, Z 6.6), beside the hood outside the ball path (Y 2.1–2.7).

## Magazine (unchanged)

- Column: walls 12.0 in along a 45° axis; four balls at 2.8 in pitch inside 12.0; cap top 17.2 in.
- Side wall L cut for the feed port at magazine t 9–12 (Y 1.575–1.775). Ceiling (front wall) spans t 0–12, Y ±1.575.

## Switch and hub

- Switch plate and REV-31-1387 raised to Z 11.5 in (rear panel). Control Hub and battery unchanged.

## Checks and clearances (computed)

- Bottom sprocket axle to grip axle 3.18 in; flight sweep (tip radius 2.5 in) clears the grip wheel by **0.18 in**.
- Flight at −35°: tip 0.8 in from the grip axle (0.22 in clear).
- Ball on the grip top (Z 3.4) is 2.9 in from the bottom axle.
- Top sweep (radius 2.5) clears the magazine cap (3.1 in from the top axle) and the ramp.
- Drop: ball released 2.5 in from the top axle, landing at magazine t 11.5 (2.66 in from the axle); path ≥2.13 in from the axle; 2.0 in needed.
- Ball at the port: 0.18 in to the ceiling (port pose). Ball at the ramp rest: 0.03 in (ramp pose), tight.
- Nose sensor: 0.5 in clear of the contact ball. Hood sensor: 0.7 in from the ball's side at the exit.
- Hinged door open at 90°: far edge at Y ≈7.8, inside the 8.8 in half-width.

## Joints allowed by `ok_with` (real joints, not clashes)

- Omni axles through their brackets (4).
- Intake shaft into the grip wheel hub, through the motor face, and into the 15-tooth intake sprocket.
- Lift bottom and top shafts through their sprockets; chain 2 wraps its two sprockets.
- S1 horn on the S1 servo output.

## Not resolved and not shown as a pose

- The roll-over (grip wheel → flight) is motion between `pickup` and `handover_lift_entry`; the layout does not model it.
- Chain tension (slot placeholder only), the return flights' positions (snapshot), and the lift's bottom flight against the FLOWER's middle ring (tip Z 4.2 in, computed): the FLOWER is a field cylinder only.
- Placeholders: FLOWER position approximate (±1 to 2 in, gaps #9); field walls 4 in high and 0.5 in thick (assumed); servo ears, intake wheel (1 in), magazine wall thickness (0.2 in), 2.8 in ball, sign post, S1 servo position, flights and walls, pushrod (not modelled), colour sensor placement (on the bracket, not modelled).

A clean result is not proof that the mechanism works. Nothing here tests the roll-over, the sensor count, the drop, the speed match, the gate at 5 V, launch speed or turn time.
