# hive-tips — concept (team rookie, BIOBUZZ)

Strategy: repeated FLOWER-to-hive trips. Collect up to 4 POLLEN from a FLOWER bottom, carry them in a
geometry-limited magazine, and launch them through the upward-facing CELL opening until the hive TIPs;
re-park on the other side after every TIP (gaps #2). No vision, no PARK, no GARDEN work. Every number is tagged
**[sourced]** (fact id / file), **[computed]** (a script in `analysis/`) or **[assumed]**.

## What it does (3 sentences)

A 4-motor tank robot that scoops staged POLLEN out of a FLOWER retrieval opening with one grip wheel, carries it up a
printed chute beside the launcher into a tilted gravity magazine that holds at most 4 balls, and meters them one per
pulse onto a direct-drive flywheel that throws through the CELL opening at a fixed 68° hood. In AUTO it backs off the
perimeter wall for LEAVE; in TELEOP it runs collect–turn–drive–align–shoot cycles, the driver aiming by eye from fixed
launch spots. It stops launching on a T-minus parameter so TIPs and residue are assessed with everything at rest.
**Open:** the hand-over from the intake wheel to the chute is not resolved in the layout (see Path, step 2–3).

## The sketch

Side view (Y–Z) and top view (X–Y) in `sketch.svg`, one scale (4 px/in). The ball path is the dashed line; the
trajectory is the point-mass curve at 228 in/s from the hood lip (Z 7.2 in).

## Mechanisms

| Mechanism | Job | How it works | Main dimensions | Driven by |
|---|---|---|---|---|
| Drive | tank, 3–12 ft legs | two geared motors, one per side, grip wheels; four passive omni wheels | 2× REV-41-1600 + 2× REV-41-1603 each (68/13 **[sourced]**) = 27.36:1 → 219 rpm out, 41 in/s no-load, stall 2.87 N·m per motor **[computed]**; width 17.59 in **[layout]** | motor port pair **[sourced robot-98]** |
| Intake | pull POLLEN out of the FLOWER bottom | 1-in grip wheel on a Core Hex shaft at X 7.6, Z 1.5; the ball sits at contact (X 9.5, 1.9 in from the axle); printed funnel halves at Y ±1.9 guide it without squeezing | mouth 3.3 in tall vs cubby 3.55 **[sourced field-55/63]**; worst-case opening 2.55 in vs a 2.8 in ball (mechanism review, unproven #2) | REV-41-1300 Core Hex **[sourced kit CSV; Table 12-1 robot-77; Table 12-8 misprint REV-14-1300, Q&A]** |
| Chute | carry each ball from the intake to the column top | printed channel, 4 in wide, 15 in long, at 45° parallel to the column, on the +Y side beside the launcher wheel (Y 2–6, Z 1.5–7); walls 1.2 in high; the outer wall is the removable side clear door | ends at a side feed port in the column's +Y wall, top 9–12 in of the column **[layout]**; the print splits into 2 sections (bed 256 mm, printer.json) | none (gravity from the grip wheel's push) |
| Magazine | hold ≤4, feed one at a time | tilted column at 45°, walls 12.0 in long, balls drop from the side feed port at the top, stack under a cap; a sliding S1 blade closes the bottom outlet | internal width 3.15 in vs ball 2.8±0.15 **[assumed gaps #5]**; cap top 17.2 in **[layout]**; four balls 11.8 in worst case inside 12.0 in **[computed]**; a fifth cannot seat (leftover <1 ball) | S1 = REV-41-3334 (kit **[sourced]**); legality: 6 V output power 2.5 W, stall current 2.1 A, 5 V inside 4.8–7.4 V **[sourced, computed]** |
| S1 slide gate | open one pulse per fire | blade slides 3.6 in sideways (−Y) out of the outlet and back; servo at (2.5, −7.2, 7.0), 2.55 in crank, pushrod (not modelled) | gate load: normal 1.66 N from four 60 g balls, friction 0.5, margin 2 → **0.11 N·m** at the crank **[computed, assumed]**; 50 rpm for 90° in 0.3 s **[computed]** | the S1 servo |
| Clear door (removable) | primary jam access | printed side panel on the chute's outer side, two fasteners, one fastener type, datum lines painted | removable by hand, nothing hinges or extends **[layout]** | — |
| Launcher | throw through the opening | direct-drive 90 mm grip wheel under a printed hood at the nose; release at the hood lip (X 7.2 in from the robot centre, Z 7.2 in) | setpoint exit **228 in/s**; 4097 rpm at the worst efficiency 0.3 (under 6000 free); torque left at that speed 0.033 N·m vs 0.025 N·m spin-up and 0.007 N·m recovery **[computed]** | REV-41-1600 direct, encoder **[sourced]** |
| Electronics | power/control | Control Hub + battery + main switch | hub REV-31-1595 **[sourced robot-150; buy]**; battery REV-31-1302 **[kit line 36; buy]**; switch REV-31-1387 on the rear panel at Z 7.5 in, 3.5 in above the 4 in audience wall **[layout]** | — |

Motor count 4 ≤ 4 **[sourced brief-05]**; servos 1 ≤ 4 **[brief-06]** (S2 was cut, see Changes); holds 4 ≤ 4 **[match-51]**.
Rule I302/R503 caps the event total at 8 motors + 8 servos **[robot-93/94]**.

## Path of a game piece, and how the driver clears a jam at each step

1. **Setup:** drive team hand-loads exactly 4 pre-load POLLEN into the column (match-39; score-10/11). Robot starts
   with its tail on the own-side perimeter wall, S1 blade set closed by hand (G304, G403). *Jam: none by definition;
   a ball that will not pass the cap is the wrong size (gaps #5) — swap balls.*
2. **FLOWER bottom → intake (hand-over 1):** drive nose-in to the retrieval opening (match-72 allows touching contents;
   match-71: POLLEN only from the bottom). The grip wheel takes the ball at its contact (X 9.5 in layout). *Jam: ball
   hangs at the mouth → intake reverse; if wedged, back out and re-approach — never shake the FLOWER (match-73).*
   **Hand-over 2 (intake wheel → chute mouth) is NOT resolved.** The chute mouth is 4 in to the +Y side and about 4 in
   higher than the grip wheel (ball centres about 5.7 in apart, layout). No printed jog fits the layout: the launcher
   wheel, backplate and funnel halves sit in the way. Options for the next round: (a) move the intake to Y +4 so the
   ball goes straight into the chute, which needs a FLOWER opening at least about 4 in wide (gaps #6); (b) move the
   launcher. Neither is applied. This is the worst open item.
3. **Chute → column (hand-over 3):** the chute carries the ball 15 in up at 45° beside the launcher and the column wall,
   then the ball drops through the side feed port at the column top. *Jam: ball hangs in the chute → intake reverse, then
   the removable side clear door, then hand-clear with the door off. There is no sensor, so a hang is not visible from
   the station.*
4. **Column → flywheel (hand-over 4):** on FIRE software confirms wheel RPM at setpoint, inhibits the intake, then S1
   slides the blade out for one pulse and one ball drops onto the wheel; the blade closes again and the gate stays
   closed until encoder RPM returns to band. *Jam: ball bridges the outlet → second pulse (legal only while the count
   stays ≤4, match-51); if still stuck, clear by the door and hand.*
5. **Flywheel → CELL (hand-over 5, flight):** the hood throws at 68° from a tail-to-wall park. The release is at the hood
   lip, 15.7 in from the audience wall (X 7.2 in from the robot centre, Z 7.2 in), **[layout]**. Launching into the
   upward CELL is the only permitted way to move the hive (match-67/G417). *Jam: none on the robot side; a ball that
   bounces off the hive is lost supply (gaps #8).*
6. **CELL → score:** landed POLLEN counts toward the TIP thresholds (score-51/52). After **every** TIP the robot re-parks
   on the other wall (spot A ↔ spot B): out along the wall, through the X≈−35 corridor, across ≈12 ft (gaps #2, #10).
   *Jam: a shoved park is recoverable by re-approaching.*

**Turns in a collect-and-launch trip (added after the 3D layout):** the robot parks facing the field with the launcher
at the nose (spot A). To reach the FLOWER it turns 180° on the way (pickup_halfway at 90°, pickup at 180°, after a
36.75 in sideways leg along the audience wall). To launch again it turns 180° back (repark_halfway at 0°). Each 180° turn
is 26.1 in of wheel travel per side (π × 8.3 in) **[computed]**: 0.64 s at the 41 in/s no-load speed **[computed]**, about
1.3 s with acceleration and rookie steering (assumed ×2). **Cycle-time effect:** two turns add about 2.6 s to each
collect-and-launch trip (assumed), on top of the drive legs. The match model's cycle estimates must include this.

**Driver jam triage order (driving review):** stop firing → intake reverse momentary → open or remove the side clear door
and look (datum lines show where the ball should be) → hand-clear with the door off. There is no sweep arm.

## One scoring cycle — driver vs software

**By hand:** drive the 3–12 ft leg, turn, align X with the hive centre by eye (tolerance ≈ ±14° laterally at 39 in
**[computed]**), press FIRE (one cycle = one or more balls); on a jam, follow the triage order above. **By software:**
RPM closed-loop to the driver's preset, one S1 pulse per fire with intake inhibited while arming/pulsing, the blade held
closed after a pulse until RPM returns to band, intake on/off + reverse momentary, T-minus launcher/feed inhibit. No
vision processing. The driver station shows RPM-at-setpoint and gate state so the driver can see why a pulse is withheld
(it does not show a ball hung in the chute). The turns in the trip above (about 2.6 s, assumed) are part of each cycle.

## AUTO and end-of-match plan

AUTO (30 s): at setup the robot is fully contained on its own alliance side (match-34) and touching the perimeter wall
(match-35); in AUTO it backs off the wall, stops clear of it and out of wall contact → LEAVE, 3 pts **[sourced score-48/46/27
via action_values auto_leave_pts]**; timed straight, no PARK. Transition: AUTO is stopped and TELEOP initialised **on the
driver station only** — powered movement of robot or mechanisms during the transition is prohibited (match-45/46, G403).
At INIT the software reads and holds every servo where it is and sends no servo command, so no servo moves at start;
the S1 blade is set closed by hand at setup. End of match: software cuts drive power and inhibits launcher and feed at a
T-minus parameter (**assumed** 12–15 s) so TIPs and residue are assessed with everything at rest (score-22/24; G404).

## Scoring conditions

- LEAVE (AUTO): robot clear of the wall, no contact (score-48). Fact ids: match-34, match-35.
- TIP (TELEOP): POLLEN landed in the up CELL from a controlled launch (match-67, G417, score-51/52). Fact ids: match-51
  (≤4 controlled), match-98 (control), G407.
- Residue at rest (score-22/24): launcher and feed inhibited at T-minus.
- Each condition is met by: the column cap and walls (≤4 by geometry), the clear door (no hand on the robot, match-73),
  the launch from the hood (into the upward CELL only). The 5th-ball case while the intake runs is open (G407).

## Geometry checks (from `analysis/geometry_checks.py` and `layout.json`, all tagged there)

- **Fits:** declared 17.6 × 17.0 × 17.3 in; layout 17.59 × 17.00 × 17.17 in **[layout]** vs start cube 18³ **[sourced
  robot-13/14/15]** and after-start 18 × 24 × 29 **[robot-20/21/22]**: FITS; the S1 slide reaches 3.6 in sideways inside the
  declared width **[layout, full pose]**.
- **Cubby fit:** mouth 3.3 in vs cubby 3.55 (0.25 clear); worst case with ±1 in field tolerance 2.55 in vs a 2.8 ball
  (mechanism review, unproven #2) — not resolved; T405 measurement.
- **Magazine:** axis 12.0 in at 45°; four worst-case balls 4 × (2.8 + 0.15) = 11.8 in ≤ 12.0 **[computed]**; the cap
  top is 17.2 in in the layout (declared 17.3).
- **Chute:** 15.0 in long, 4.0 in wide, floor clear of the column wall by ≥0.2 in **[layout]**; the top end sits over the
  side feed port at column t 10.5 **[layout]**.
- **Launch window (flight.py, `flight.json`, drag and errors):** pollen 2.65–2.95 in, 20–60 g **[assumed,
  flight_shared.json]**, drag 0.35–0.7 **[assumed]**; errors 5 % speed, 2.5° angle and heading, 1.5 in distance **[assumed]**.
  Release at the hood lip: tail to wall X 15.7 in, 3-in gap X 18.7 in, Z 7.2 in, 68°, 228 in/s **[computed]**.
  Speeds that go in, least / middle / most drag: tail to wall **212–230 / 220–240 / 242–272 in/s**; 3-in gap
  **214–232 / 220–242 / 242–270 in/s**. 228 in/s is in for least and middle drag at both stands and misses at most drag.
  **Fault left standing:** no single speed is in for all three drag cases at 68°. Hit rate with the speed tuned to the
  piece: tail to wall **0.29 / 0.68 / 1.00**; 3-in gap **0.28 / 0.59 / 0.99** (low / mid / high error and drag).
  The bench test in unproven #3 decides the setpoint.
- **Point-mass check (no drag):** window [204, 230] in/s, setpoint 228 inside **[computed]**; a check only.
- **Launcher wheel:** 1537 / 2460 / 4097 rpm for ball efficiencies 0.8 / 0.5 / 0.3 — the worst is under 6000 free; torque
  left at 4097 rpm 0.033 N·m vs 0.025 N·m needed for spin-up in 1.5 s (assumed) **[computed]**.
- **Gate:** 3.6 in slide from a 2.55 in crank at 90° **[computed: 2 × 2.55 × sin 45°]**; 50 rpm in 0.3 s; 0.11 N·m.
- **Drive:** wheel-track turn 26.1 in per side per 180° **[computed]**; traction-limited torque per motor 1.99 N·m at 9 kg
  and μ 1.0, with all weight on the grip wheels — conservative, the omni wheels carry part **[assumed]**.

## How it's built

**Printed (Bambu P2S, bed 256 mm ≈ 10.04 in → every part splits to fit):** chassis plate quadrants ×4, drive mounts ×4,
scoop funnel halves ×2 (hard depth stop), chute ×2 sections, magazine side-wall sections ×4 (side wall L cut for the feed
port), floor + gate guide + top cap ×1, side clear door ×1 (removable, painted datum lines, one fastener type), S1 sliding
blade ×1 (runs in printed guides on the floor), hood halves ×2, flywheel backplate ×1, hub/battery tray ×1, switch plate ×1
(rear panel, Z 5–10 in), switch-cutout test coupon ×1, team signs ×2, top-sign post ×1 (13.4 in, ≈25 g **[assumed]**).
Total ≈2.2 kg **[assumed]**.
**Signs (R401–R403 [sourced robot-53–69]):** two printed panels on adjacent faces ≥90° apart — **top face** (3.0 × 6.5 in,
on the post, so it stays out of the FLOWER at pickup) and the **left side face (+Y)** (6.5 × 3.0 in). Each a solid opaque
alliance rectangle with white numerals about 2.25 in tall and ≥0.25 in margin, not stacked, unpowered, frame-supported.
**Bought:** kit CSV covers 3× REV-41-1600, 1× REV-41-1300, 3× REV-41-3334, wheels/shafts/bearings/hubs/chain/extrusions;
**not in the kit, must buy:** 4× REV-41-1603 cartridges, 1× extra REV-41-1267 (flywheel), REV-31-1595 hub, REV-31-1387
switch, REV-31-1302 battery, test balls am-5851/am-5852, filament. No price exists in the workspace → "needs price".
**Wiring (team-made leads):** main battery and switch leads 18 AWG; servo and PWM leads 22 AWG (Table 12-8, robot-137/138);
no parallel wires; COTS-attached wires are the only gauge exemption (robot-137/138). Stock fuse kept; no fuse swap planned
(robot-111). Battery into the hub XT30 per the maker's instructions (robot-136).
**Positions for the parts the layout placed (decided here):** all taken as placed unless stated.
- Four passive omni wheels (Ø3.54, 0.59 wide) at X ±5.2, Y ±8.4, Z 1.77; brackets at Y ±7.3. Accepted. Bracket fixing to
  the chassis is not in the layout (stage-4 CAD).
- Two driven grip wheels at X 0, Y ±8.3 with the drive motors at Y ±5.5; side rails at Y ±4.55; drive mounts at Y ±3.05. Accepted.
- Flywheel backplate (ball rest) at X 4.0, Z 4.2, behind the launcher wheel. Accepted.
- **S1 changed:** sliding blade on the −Y side (see Mechanisms). Gate housing: none; the blade and the floor make the outlet.
- **S2 removed** (driving review; its 5 V rail was shared with S1 and it was the only arm in the box).
- Intake ramp: the printed funnel halves, not a separate part. Accepted.
- Top sign: 3.0 × 6.5 × 0.1 in at X −6.9, Z 16.65, on a 0.6 in post at (−7.5, 3.5) standing on the deck plate. Replaces the nose sign.
- Switch: rear panel at Z 7.5 in (was Z 3.8), above the 4 in audience wall.

**Assembly order (fits brief-03, ~4–5 two-hour practices):** (1) chassis quadrants + drive base + wheels; (2) switch-cutout
coupon first, then panels, hub/battery/switch wiring; (3) magazine + S1 slide + cap, bench-meter with am-5851 balls — first
test: all 4 worst-case balls seated, 5th refused; (4) intake funnel + chute + clear door — measure a real FLOWER opening at
T405 before the final funnel print; (5) launcher hood + flywheel, RPM tune on the bench, then ~20 launches into a mock CELL.

## What's unproven, worst first (each with a cheap test)

1. **Intake wheel → chute hand-over (not resolved).** The chute mouth is about 5.7 in from the grip wheel in the layout;
   no jog fits. Test: a printed mock of the intake and chute at the layout positions, 10 POLLEN fed by hand from the pickup
   point; decide option (a) or (b) before printing.
2. **Intake mouth vs cubby at worst tolerance** — mouth 3.3 in, worst opening 2.55 in vs a 2.8 in ball. Test: measure a real
   FLOWER opening at T405; pull rig with am-5851 balls.
3. **Launch window vs reality** — no single speed works for all drag (0.35–0.7); the exit-speed map is unmeasured. Test:
   weigh the am-5851 balls; fire 10 at each of three wheel speeds into a mock CELL at 3 ft; count landings and compute
   efficiency. The setpoint is chosen on the bench.
4. **REV-41-3334 servo at 5 V** — spec is at 6 V; the hub gives 5 V; no datasheet in the workspace (inventory unknown 1).
   Test: bench stall and gate torque on the hub rail, S1 alone.
5. **Chute climb at 45°** — untested friction path across the side port. Test: bench at 45° with am-5851, 20 balls.
6. **Pair drop / double feed** into the chute. Test: force pairs through the chute; separator only if >1 pair-jam in 5 trials.
7. **Fifth ball held by the chute while the intake runs (G407)** — no full-column count (no sensor in the kit); repeated
   control draws a verbal warning, then scrutiny. Open: needs a count or a Q&A ruling.
8. **Drive and turns** — 41 in/s is no-load; two 180° turns add ~2.6 s per trip (assumed). Test: ten 180° turns on the real
   tile with 4 balls loaded and a 37 in leg.
9. **Post-TIP corridor clearance** — 1.5 in at nominal to the frame edge (field-01/02), under the frame not known (gaps #10).
   Test: tape the footprint on the tile and drive the corridor three times.
10. **Switch reach at park** — now 3.5 in above a 4 in wall. Test: a 4 in mock wall and a 2 in screwdriver.
11. **Ball properties** (mass, drag, compression — gaps #5) feed items 3 and 5. Test: weigh the six am-5851 balls.
12. **Core Hex part number** (REV-41-1300 vs REV-14-1300, robot-140) and the **REV-41-1600 motor vendor check** — Q&A.
13. **Start location and FLOWER clearance at setup** (G304.A, G304.D) and **power-off ball removal** (R203) — Q&A.


## Changes after review (K2 round — one line per finding; details in the body sections above)

**Rules:**
- Battery REV-31-1302 added to the buy list (was missing; kit CSV line 36).
- S2 sweep envelope now checked in script §3c: highest point ≈12 in ≤ envelope.
- Gearmotor legality + part-number mismatch → unproven #2 (Q&A before buying cartridges).
- Servo power/spec risk expanded → unproven #1 (delete-S2 fallback).
- Wiring rules added (isolation, colour coding, COTS exemption, inspection visibility, maker power) [robot-129/134/136/137/138/142/143].
- Sign spec added (build section) [robot-53–69].
- Switch moved to the rear panel [robot-126].
- Transition plan added: no actuator movement at INIT, no powered movement during transition [match-45/46, G403].
- Setup-side wording tied to match-34/35 ("At setup…"); verified no fact confines the robot mid-match — re-park is free driving.
- Momentary 5th element → feed interlock (path step 4) + unproven #9 test/Q&A.

**Mechanism:**
- M2: fixed the script's sin/cos swap (held only 3 balls as drawn); axis now an explicit 12.0 in @ 45° — numbers in geometry checks, sketch redrawn (script §3).
- M3: chute exceeds the print bed → two sections + lap joint (script §3b).
- M4: worst-case opening may not pass a nominal ball → compliant funnel + depth stop + T405 (unproven #4).
- M5: S1 torque demand stated; bench test (unproven #1).
- M6: "min velocity 216 in/s @ 72.1°" removed — not reproduced, not load-bearing; script keeps it as a diagnostic.
- M1: mass depletion stays open → bench rpm→exit map (unproven #3). Scoring plan unchanged.

**Driving:**
- Ordered jam triage added; printed side clear door is now the primary jam access.
- "Delete S2" objection partially adopted: S2 kept (already bought, 2 of 4 servos) but demoted behind the clear door; reasoning in notes.md.
- Re-park procedure after every TIP added (path step 6; route in sketch.svg).
- Pair-drop → unproven #7 (separator only if >1 jam in 5 trials).
- One fastener type + datum lines for field repair.
- Driver station shows RPM-at-setpoint and gate state.

**Airborne and motor needs (update round):**
- `airborne` set to true; POLLEN is thrown from the hood, so `flight.json` (one shot) and the flight results are in Geometry checks **[flight.py]**.
- Launch setpoint 222 → 236 in/s (flight.py: in for least and middle drag at both stands); point-mass window now shown as a no-drag check only. Setpoint change moved `analysis/geometry_checks.py` (`V_SET` pinned to 236) and the sketch's trajectory and labels.
- Spec, ratio, needs_rpm and needs_nm added for all 4 motors and 2 servos; computed by `analysis/needs.py`; the check (`scripts/check_concept.py`) passes with 0 problems.
- **Left standing:** flight.py exits 1 on the most-drag case at both stands (no speed works for all drag cases; see Geometry checks and unproven #3).

**Layout round (3D layout check, K4):**
- S1 gate changed from a hinged blade to a sliding blade on the −Y side: the hinge swing hit the launcher wheel, motor and backplate, and any hinge swing either enters the column or the launcher. Gate torque, speed, servo position and text updated.
- Nose sign moved to the top face on a post (the nose face sat inside the FLOWER tube at pickup, 0.72 cu in). The sign is now on the top and the left side (+Y) face.
- Pickup ball moved to its contact point with the grip wheel (it had penetrated the wheel and grazed the intake shaft).
- Magazine column moved 0.4 in up-back, which clears the ball on the flywheel by the front wall (0.03 cu in graze). Cap top now 16.9 in (layout bounding box).
- The 180° turn between park and pickup (and back) is now stated, with its cycle-time cost.
- Positions for the parts the layout had placed are decided above; no ok_with allowances added except the real joints named there.


**Last review round (mechanism, driving, rules rechecks):**

*Fixed:*
- **Chute and hand-overs (worst finding, partly fixed):** the chute was at Y 3.6 and the column at Y 0. The chute now runs at Y +4 beside the launcher, parallel to the column at 45°, and enters through a side feed port (side wall L cut at column t 9–12). Balls are shown at hand-overs 3 (chute → column port, pose `handover_port`), 4 (column → flywheel, pose `full`) and 1 (FLOWER → intake, pose `pickup`). Hand-over 2 (intake wheel → chute mouth, pose `handover_mouth`) is **not** resolved — see unproven #1.
- **Gate crank:** 2.55 in (was 2.3): 3.6 in of slide at 90°; 50 rpm; 0.11 N·m.
- **Column length:** walls 12.0 in (was 11.6); four worst-case balls 11.8 in inside 12.0; cap top 17.2 in; declared height 17.3 in (was 17.0), still inside the 18 in start cube.
- **Release point:** from the layout, hood lip X 7.2 in (15.7 in from the wall), Z 7.2 in (was 17.5 in and 5.5 in). Setpoint 228 in/s (was 236); flight.json and the geometry script updated.
- **Sign panel:** 3.0 in tall (was 2.5), R403 margin met.
- **Servos at start:** INIT reads and holds the servo positions and sends no servo command (G403); the blade is set closed by hand at setup.
- **Drive power at TELEOP end:** cut by software (G404).
- **Switch:** rear panel raised to Z 7.5 in, 3.5 in above the 4 in audience wall (was Z 3.8, at the wall's height).
- **Sweep:** S2 cut (driving review; its 5 V rail was shared with S1). Jams: intake reverse, then the door, then hand-clear.
- **Door:** a removable side panel on the chute's outer side, two fasteners; nothing hinges or extends (R105.B).
- **Wiring and fuse (R609, R601):** 18 AWG main and battery leads, 22 AWG servo and PWM, no parallel wires; stock fuse kept.
- **Launcher torque at speed (mechanism 5):** the launcher's torque left at its speed is now checked (0.033 N·m vs 0.025 N·m needed for spin-up in 1.5 s, assumed); recovery time 0.36 s (was 0.25 s).

*Left, with reason:*
- **Intake → chute hand-over (unproven #1):** no printed jog fits; needs option (a) or (b) and a test. Not fixed.
- **Intake mouth vs cubby at worst tolerance (mechanism 6, unproven #2):** a 2.8 in ball cannot pass a 2.55 in mouth; the only fix is a larger real FLOWER opening, so it waits for the T405 measurement.
- **Launch window and efficiency (mechanism 1 and 5, unproven #3):** the most-drag ball misses at every speed; the exit-speed map and the ball mass (61 g break on a disc wheel, not sourced) need the bench test.
- **Fifth ball held by the chute (rules G407, unproven #7):** the kit has no sensor, so no full-column count is possible; open, with a Q&A question.
- **5 V servo rail (mechanism 5, rules R502, unproven #4):** spec at 6 V only; bench test.
- **Corridor clearance and turn time (driving 2 and 3, unproven #8–9):** not changed; tests listed.
- **Switch reach (driving 4, unproven #10):** placement changed; the 4 in mock-wall test is still needed.
- **Start location, power-off removal, Core Hex part number (rules G304.A, R203, Table 12-8):** Q&A.
- **Chute climb angle:** now 45° (was 56°); bench test (unproven #5).
- **Rules, sign readability from 12 ft (R401 low risk):** the top sign is harder to read; the left side sign is the main one.
