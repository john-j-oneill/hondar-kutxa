# hive-tips — concept (team rookie, BIOBUZZ)

Strategy: repeated FLOWER-to-hive trips. Collect up to 4 POLLEN from a FLOWER bottom, carry them in a
geometry-limited magazine, and launch them through the upward-facing CELL opening until the hive TIPs;
re-park on the other side after every TIP (gaps #2). No vision, no PARK, no GARDEN work — those are the
play's deliberate skips. Every number below is tagged **[sourced]** (fact id / file), **[computed]**
(script `analysis/geometry_checks.py`) or **[assumed]**.

## What it does (3 sentences)

A 4-motor tank robot that scoops staged POLLEN out of a FLOWER retrieval opening with one grip wheel
pressing it onto a printed ramp, stacks at most 4 balls in a tilted gravity magazine whose top cap makes
the match-51 hold limit physical, and meters them one per pulse onto a direct-drive flywheel that throws
through the CELL opening at a fixed 68° hood. In AUTO it backs off the perimeter wall for LEAVE; all of
TELEOP is collect–drive–align–shoot cycles with the driver aiming by eye from fixed launch spots. It stops
launching on a T-minus parameter so TIPs and residue are assessed with everything at rest (score-22/24).

## The sketch (hardest job, two ways)

The hardest job is **getting one held ball from the FLOWER cubby into the launcher and out through a
±6 % speed window**. Two sub-problems were sketched twice each:

**Collection (A).** A1: vertical two-wheel nip — rejected: the cubby is 3.55 in tall **[sourced field-55/63]**,
a 2.8 in ball **[assumed, gaps #5]** leaves 0.32 in under the middle ring **[computed]**, and the tile is
the floor, so there is no room for a second wheel; A2 (chosen): one grip wheel bearing the ball against a
printed inclined ramp inside a compliant funnel, feeding an upward chute — simple, one motor, printable;
A3: passive sweep-in fingers plus a backing motion — rejected: needs a precise reverse from rookie drivers.

**Feed/magazine (B).** B1 (chosen): tilted vertical column, gravity-fed from a top port, sliding servo gate at the
bottom metering one ball onto the flywheel, cap enforcing ≤4; B2: horizontal drum carousel — rejected: extra
servo, harder to print single-file; B3: no magazine, scoop feeds the flywheel directly — rejected: the hold
limit would then depend on driver discipline instead of geometry, and pre-loads (match-39) need somewhere
to live. Full reasoning and rejected drive variants: `notes.md`.

## Mechanisms

| Mechanism | Job | How it works | Main dimensions | Driven by |
|---|---|---|---|---|
| Drive | tank, 3–12 ft legs | two geared motors, one per side, grip wheels | 2× REV-41-1600 + 2× REV-41-1603 cartridges each (68/13 **[sourced dimensions.csv]**) = 27.4:1 → 219 rpm out, 41 in/s no-load, stall 2.87 Nm/motor **[computed]**; overall width 17.57 in **[computed]** from 25 mm tyres **[sourced dimensions.csv REV-41-1267]** | motor port pair (hub takes 2 motors/port **[sourced robot-98]**) |
| Intake | pull POLLEN out of the FLOWER bottom | 1-in grip wheel on a Core Hex shaft presses the ball against a printed ramp; compliant funnel wraps the opening, a printed hard depth stop caps insertion | mouth 3.3 in tall vs cubby 3.55 (0.25 clear), insertion 3.4 deep; worst-case tolerance math and the T405 measurement plan: geometry checks + unproven #4 **[computed vs sourced field-01/02/55/56/63/64]**; surface speed 6.5 in/s **[computed from sourced 125 rpm, 3.2 Nm]**; opening **width unknown** (gaps #6) | REV-41-1300 Core Hex **[sourced kit CSV; Table 12-1 robot-77 legal — but see unproven #2: Table 12-8 shows REV-14-1300, robot-76/83]** |
| Magazine | hold ≤4, feed one at a time | tilted column, balls drop from a top feed port, stack under a cap; servo-driven sliding blade at the column outlet slides 3.6 in sideways (−Y) to open for one pulse per fire, then back | internal width 3.15 in vs ball 2.8±0.15 **[assumed gaps #5]**; column axis **12.0 in at 45°**, outlet at Z≈7.0, cap top ≈15.8 in on the axis model and **16.9 in** in the 3D layout after the column moved 0.4 in up-back to clear the ball on the flywheel **[design K2-corrected; numbers: geometry checks, layout.md]** — leftover axis ≪ one ball so a 5th cannot seat: match-51 by physical constraint (robot-23) | S1 = REV-41-3334 (kit **[sourced]**); legality spec-based (robot-86/87): **needs datasheet**; hub gives 5 V (robot-91); gate load: normal 1.66 N from four 60 g balls, friction 0.5, 2.3 in crank, margin 2 → **≈0.10 N·m** at the servo → bench **[computed from assumed friction and crank]** |
| Jam sweep | clear chute/column hangs | printed arm sweeps the chute mouth; combined with intake reverse; primary jam access is a printed **side clear door** with painted datum lines and one fastener type (driving review) | ~4 in arm from a Z≈8 in pivot → highest sweep point ≈12 in ≤ 17 envelope; max_in = start_in so nothing extends past it at any time **[computed/assumed vs sourced robot-20–23]** | S2 = REV-41-3334 (same datasheet risk; fallback: delete, clear by hand through the clear door) |
| Launcher | throw through the opening | direct-drive 90 mm grip wheel under a printed hood, fixed 68° throw | setpoint exit **236 in/s** (chosen with `scripts/flight.py`, was 222); point-mass window **[209, 235]** in/s with no drag **[computed]**; with drag the planned speed is in for least and middle drag at both stands, and misses at most drag **[flight.py]**; wheel speed at the setpoint **4241 rpm** for ball efficiency 0.3, under 6000 free **[computed]** | REV-41-1600 direct (encoder socket **[sourced]**) — closed-loop RPM via HD Hex encoder |
| Electronics | power/control | Control Hub + battery + main switch | hub REV-31-1595 **[sourced robot-150 legal; not in kit CSV → buy]**; battery REV-31-1302 (kit CSV line 36 → buy list, was missing); switch REV-31-1387 on the **rear panel**, accessible and away from wheels/intake/flywheel and pinch hazards **[robot-126]**; wiring isolated from the frame **[robot-129]**, buses colour-coded full length (pos red/yellow/white/brown/black-striped, neg black/blue) **[robot-142/143]**, COTS wires gauge-exempt **[robot-137/138]**, battery per maker instructions **[robot-136]**, power devices/fuses/hub lights visible for inspection **[robot-134]** | — |

Motor count 4 ≤ 4 **[sourced brief-05]**; servos 2 ≤ 4 **[brief-06]**; holds 4 ≤ 4 **[match-51]**.
Rule I302/R503 caps the event total at 8 motors + 8 servos across all configurations **[robot-93/94]** — this
robot uses 4+2, leaving headroom for any later second configuration, which must not push the event total over
**[sourced inventory_check.md coach note]**.

## Path of a game piece, and how the driver clears a jam at each step

1. **Setup:** drive team hand-loads exactly 4 pre-load POLLEN into the column top (match-39; score-10/11
   "in or on ROBOT"; robot-17 lets pre-loads extend outside the start cube — column top ≈16.9 in (3D layout) stays inside
   the 18-in cube anyway **[computed]**). *Jam: none by definition; if a ball won't pass the cap, it is the
   wrong ball size (gaps #5) — swap balls.*
2. **FLOWER bottom → scoop:** drive nose-in to the retrieval opening (match-72 allows touching contents;
   match-71: POLLEN only from the bottom). Wheel + ramp pull the ball up into the chute; the printed depth
   stop caps insertion so the funnel cannot wedge the FLOWER. *Jam: ball hangs at the mouth → driver taps
   intake reverse; if the funnel is wedged, back out and re-approach — never shake the FLOWER (match-73).*
3. **Scoop → magazine top:** the chute — two printed sections, 1-in lap joint, datum line painted across it —
   carries the ball over the frame to the feed port at the column top; it drops in under the cap. *Jam: column
   full → the 5th cannot seat (leftover axis ≪ one ball **[computed]**) and bounces back; software inhibits the
   intake while a fire is armed/pulsing; driver opens the clear door and runs S2 + reverse if the chute hangs.*
4. **Magazine → flywheel:** on FIRE software confirms wheel RPM at setpoint, inhibits the intake, then S1 slides the
   blade out for one pulse and one ball drops onto the wheel; the gate stays closed after a pulse until encoder RPM returns to
   band, so no second ball drops while one sits on the wheel. *Jam: ball bridges the gate → second pulse (legal
   only while the count stays ≤4, match-51); if still stuck, S2 sweep with the wheel off.*
5. **Flywheel → CELL opening:** hood throws at 68° from a tail-to-wall park ≈3.0 ft beyond the opening's lower
   edge **[computed]**; launching into the upward CELL is the only permitted way to move the hive (match-67/G417).
   *Jam: none on the robot side; a ball that bounces off the hive is lost supply (gaps #8: no bounce-out limit
   assumed) — driver simply cycles again.*
6. **CELL → score:** landed POLLEN counts toward the TIP thresholds (score-51/52 via action_values, kept
   verbatim); a TIP is 20 pts. The up CELL swaps sides at every TIP (gaps #2), so after **every** TIP the robot
   re-parks tail-to-wall on the other wall (spot A ↔ spot B): out along the wall it leaves, through the X≈−35
   corridor (hive ends X=−24.7 **[computed]**), across ≈12 ft — never assume an under-frame pass (gaps #10).
   *Jam: a shoved park is recoverable by re-approaching (gaps #4/#8).*

**Turns in a collect-and-launch trip (added after the 3D layout):** the robot parks facing the field with the
launcher at the nose (spot A). To reach the FLOWER it turns 180° on the way (pickup_halfway at 90°, pickup at 180°,
after a 36.75 in sideways leg along the audience wall). To launch again it turns 180° back (repark_halfway at 0°).
Each 180° turn is 26.1 in of wheel travel per side (π × 8.3 in, the wheel centres' distance from the middle)
**[computed]**: 0.64 s at the 41 in/s no-load speed **[computed]**, about 1.3 s with acceleration and rookie steering
(assumed ×2). **Cycle-time effect:** two turns add about 2.6 s to each collect-and-launch trip (assumed), on top of
the drive legs. The match model's cycle estimates must include this; it is not in the drive_s figure.

**Driver jam triage order (driving review):** stop firing → intake reverse momentary → open the side clear
door and look (datum lines show where the ball should be) → S2 sweep + reverse → hand-clear with the door open.
The clear door, not the sweep arm, is the primary access; S2 only reaches what the door exposes.

## One scoring cycle — driver vs software

**By hand:** drive the 3–12 ft leg, align X with the hive centre by eye (tolerance ≈ ±14° laterally at 39 in
**[computed]**), press FIRE (one cycle = one or more balls); on a jam, follow the triage order above (clear
door first, sweep second). **By software:** RPM closed-loop to the driver's preset, gate pulse metering with
intake inhibited while arming/pulsing and the gate held closed after a pulse until RPM returns to band, intake
on/off + reverse momentary, S2 sweep on a button, T-minus launcher/feed inhibit. No vision processing on this
robot. The driver station shows RPM-at-setpoint and gate state so the driver can see why a pulse is withheld. The turns in
the trip above (about 2.6 s, assumed) are part of each cycle.

## AUTO and end-of-match plan

AUTO (30 s): at setup the robot is fully contained on its own alliance side (match-34) and touching the
perimeter wall (match-35); in AUTO it backs off the wall, stops clear of it and out of wall contact → LEAVE,
3 pts **[sourced score-48/46/27 via action_values auto_leave_pts]**; timed straight, no PARK (the play skips
it). The own-side containment of match-34/G304 is a **setup** requirement ("At setup the robot must be fully
contained on its own side") — the re-park route between spots is free driving.
Transition: AUTO is stopped and TELEOP initialised **on the driver station only** — powered movement of robot
or mechanisms during the transition is prohibited, and inertia/gravity/de-energising do not count as stopping
(match-45/46, G403); INIT must cause no actuator movement, so the software zeroes gate/sweep commands at start.
End of match: software inhibits launcher and feed at a T-minus parameter (**assumed** 12–15 s) so TIPs and
residue are assessed with everything at rest (score-22/24); the driver may then nudge toward nothing — this
concept books no PARK points.

## Geometry checks (from `analysis/geometry_checks.py`, all tagged there)

- **Fits:** 17.6 × 17.0 × 17.0 in vs start cube 18³ **[sourced robot-13/14/15]** and after-start
  18 × 24 × 29 **[robot-20/21/22]**: FITS; max_in = start_in, so nothing extends past the sizing volume at any
  time (robot-23 physical constraint). Under-hive clearance 17.0 ≤ 28 in limit **[assumed gaps #10]**.
- **Cubby fit:** mouth 3.3 < 3.55 (0.25 clear); insertion 3.4 < 3.57 with a printed hard depth stop; ball top
  0.32 under the middle ring **[computed vs sourced field-55/56/63/64]**. Worst case with the ±1 in field
  tolerance **[field-01/02]**: opening 2.55 × 2.57 in vs ball 2.8 ± 0.15 — a nominal ball may not pass;
  compliant funnel + depth stop + measure a real FLOWER at T405 before the final print (gaps #6).
- **Magazine (K2-corrected):** the old script computed rise as N·d·cos²(tilt) — a sin/cos swap that held only 3
  balls at the drawn geometry. Axis 12.0 in @ 45° → worst-case band 4×(2.8+0.15) = 11.8 in (margin 0.2), rise and
  run 8.49 in each ≤ 17.0, cap top = 7.0 + 8.49 + 0.3 = **15.8 in** on the axis model, **16.9 in** in the 3D layout (bounding box, cap corner) ≤ 17 envelope **[computed]**; leftover axis
  with 4 seated is 0.2–0.8 in ≪ one ball → a 5th cannot seat: match-51/G407 by geometry, not software.
- **Chute vs bed (K2):** scoop-lip-to-port length ≈14.6 in = **371 mm > 256 mm bed** (printer.json) — split
  into two ~211 mm sections with a 1-in lap joint, datum line across the joint, one fastener type; climb angle
  still needs the bench test (unproven #5) **[computed from assumed layout]**.
- **S2 sweep envelope:** 4 in arm from a Z≈8 in pivot → highest point ≈12 in ≤ 17 in declared envelope
  **[computed/assumed vs sourced robot-20–23, G416]**.
- **Park vs wall:** wall at Y=−72; a 17-in robot cannot centre on the model spot (−12.75, −67). Real park is
  tail-to-wall: nose 35.5 in (2.96 ft) to the opening's lower edge, 39.0 to its midpoint **[computed]**.
  The strategy/match_model "~4 ft" needs re-deriving at stage 3; the computed window holds at both distances.
- **Launch window (point mass, no drag):** fixed 68° hood, exit window **[209, 235]** in/s from the wall park, the
  concept's old setpoint was its midpoint 222. At 236 in/s the point-mass model puts the shot just over the upper
  edge **[computed]**, so the drag model below governs the setpoint. Entry ≈94 in/s at ≈50° from the plane normal;
  lateral aim tolerance ≈ ±14° **[computed]**.
- **Launch window (flight.py, drag and errors, `flight.json`):** POLLEN is 2.65–2.95 in, 8–30 g → 20–60 g
  **[assumed, flight_shared.json]**, drag 0.35–0.7 **[assumed]**; errors 5 % speed, 2.5° angle and heading, 1.5 in
  distance (typical) **[assumed]**. Speeds that go in, least / middle / most drag:
  tail to wall (release x = 17.5, nose 17.5 in from the audience wall): **218–236 / 226–246 / 248–276 in/s**;
  3-in gap (x = 20): **220–238 / 228–248 / 248–276 in/s**. 236 in/s is in for least and middle at both stands and
  misses at most drag. **Fault left standing:** no single speed is in for all three drag cases at 68°, and a scan of
  55–85° (scratch script, not kept) found no angle where the three windows overlap either, so the most-drag case
  depends on the real ball's drag. Hit rate, speed tuned to the piece (low / mid / high error and drag): tail to
  wall **0.27 / 0.59 / 0.99**; 3-in gap **0.25 / 0.49 / 0.95** (flight.py). The bench test in unproven #3 decides
  the setpoint; the drag range is what has to shrink. Entry angle and highest point: `flight.json` output.
- **Chosen shot:** `flight.json` — pollen into cell, 236 in/s at 68° from 5.5 in (hood lip), stands at x = 17.5
  and 20 **[computed]**. The lateral aim tolerance and the entry window are still set by the point-mass numbers above.
- **Motor and servo needs** (`analysis/needs.py`; the script shows each job's basis): drive 155 rpm and 1.99 N·m
  per motor at the wheel (12 ft leg in 5 s, 9 kg, grip μ 1.0 — **assumed**; wheel mass 88 g **sourced**);
  launcher 4241 rpm and 0.04 N·m (spin-up in 1 s, recovery between balls in 0.25 s, heaviest ball **assumed**);
  intake 76 rpm and 0.13 N·m (4 in/s chute speed, 10 N pull-out — **assumed**, gaps #6); S1 slide gate 50 rpm and 0.10 N·m
  (90° crank swing for 3.6 in of slide in 0.3 s, four 60 g balls with friction 0.5, 2.3 in crank, margin 2 — **assumed**); S2 sweep 30 rpm and
  0.21 N·m (2 N jam at 4 in — **assumed**). All fit their spec at the gearing in `concept.json`; the servo spec is
  at 6 V, and the hub gives 5 V (unproven #1).
- **Launcher rpm:** at 236 in/s the wheel needs 1496 / 2393 / 4241 rpm for ball efficiencies 0.8 / 0.5 / 0.3 — all under 6000 free **[computed]**.
- **3D layout (`scripts/layout.py`, `layout.md`):** six poses (start, full, pickup_halfway, pickup, repark_halfway,
  spot_B); 71 parts, 30 with assumed sizes. Size 17.0 × 17.6 × 16.9 in, within the 18 in start cube and the
  declared 17.6 × 17.0 × 17.0 **[computed]**. **0 problems** after the K4 round: the S1 gate now slides out instead of
  hinging into the launcher; the nose sign moved to the top face; the pickup ball sits at its contact with the grip
  wheel; the magazine column moved 0.4 in up-back so the front wall clears the ball on the flywheel. No overlap is
  allowed by a shared joint except the listed real joints (omni axles through brackets, intake shaft through its
  wheel and funnel wall, S1 horn on the servo output).

## How it's built

**Printed (Bambu P2S, bed 256 mm ≈ 10.04 in → every part splits to fit):** chassis plate quadrants ×4, drive
mounts ×4, scoop body halves ×2 (compliant funnel + hard depth stop), feed chute **2 sections** + lap joint,
magazine side-wall sections ×4, floor + gate housing + top cap ×1, **side clear door ×1** (painted datum lines,
one fastener type), S1 sliding blade ×1 (runs in printed guides on the floor, not in the layout), S2 sweep arm ×1, hood halves ×2, flywheel backplate ×1, hub/battery tray ×1,
switch plate ×1, switch-cutout test coupon ×1, team signs ×2, top-sign post ×1 (13.4 in, ≈25 g **[assumed]**). Total ≈2.2 kg **[assumed]**.
**Signs (R401–R403 [sourced robot-53–69]):** two printed panels on adjacent faces ≥90° apart — **top face** (on the post, so it stays out of the FLOWER at pickup; the nose face sat inside the FLOWER tube in the layout, 0.72 cu in) and the **left side face (+Y)**; each a solid
opaque alliance-colour rectangle ≥6.5 × 2.5 in with white Arabic-numeral team number ≈2.25 in tall, ≥0.25 in
margin, not stacked, unpowered, frame-supported, readable ≥12 ft. Two filament changes or paint — assumed within
the 40 g sign allowance.
**Bought:** kit CSV covers 3× REV-41-1600, 1× REV-41-1300, 3× REV-41-3334, wheels/shafts/bearings/hubs/chain/
extrusions; **not in the kit, must buy:** 4× REV-41-1603 cartridges, 1× extra REV-41-1267 (flywheel),
REV-31-1595 hub, REV-31-1387 switch, **REV-31-1302 battery (kit CSV line 36 — added in K2, was missing from
the buy list)**, test balls am-5851/am-5852, filament. No price exists anywhere in the workspace → every bought
line says "needs price"; brief-04/09/11 cost wishes are unverifiable here.
**Positions for the parts the layout placed (decided here):** all taken as placed unless stated.
- Four passive omni wheels (Ø3.54, 0.59 wide) at X ±5.2, Y ±8.4, Z 1.77; brackets at Y ±7.3, axles through them.
  Accepted. Their bracket-to-chassis fixing is not in the layout (stage-4 CAD).
- Two driven grip wheels at X 0, Y ±8.3, Z 1.77 with the drive motors at Y ±5.5 (axis along Y); side rails at Y ±4.55,
  Z 2.95, 12 in long; drive mounts at Y ±3.05. Accepted.
- Flywheel backplate (ball rest) at X 4.0, Z 4.2, behind the launcher wheel. Accepted.
- **S1 changed:** a sliding blade across the column outlet (not a hinge) on the −Y side. Servo at (2.5, −7.2, 7.0),
  horn at its output, 2.3 in crank and pushrod to the blade (pushrod not modelled). Gate housing: none; the blade and
  the floor make the outlet.
- S2 servo at (0.5, 5.8, 8.0) and sweep arm (3.6, 5.8, 8.0), 4 in long. Accepted (pivot Z 8 in).
- Intake ramp: the printed funnel halves, not a separate part. Accepted.
- Pickup ball: centre 1.9 in from the grip-wheel axle (1.4 ball + 0.5 wheel radius), X 9.5, Z 1.5 — at contact,
  not penetrating.
- Top sign: 2.5 × 6.5 × 0.1 in at X −7.2, Z 16.65, on a 0.6 in post at (−7.5, 3.5) standing on the deck plate. Replaces the nose sign.

**Wiring practice (assembly):** follow the Electronics row's rules **[robot-129/134/136/137/138/142/143]**.
**Assembly order (fits brief-03, ~4–5 two-hour practices):** (1) chassis quadrants + drive base + wheels;
(2) switch-cutout coupon first (per dimensions.csv note), then panels, hub/battery/switch wiring on the rear
panel (robot-126 placement); (3) magazine + S1 gate + cap, bench-meter with am-5851 balls — **first test: all
4 worst-case balls seated, 5th refused**; (4) intake scoop + ramp + chute sections (lap joint with datum line)
+ clear door + S2 — measure a real FLOWER opening at T405 before the final funnel print; (5) launcher hood +
flywheel, RPM tune on the bench, then ~20 launches into a mock CELL at the true opening size and lean.

## What's unproven, worst first (each with a cheap test)

1. **REV-41-3334 legality/power/torque** — no datasheet in the workspace; hub rail is 5 V **[robot-91]** while
   specs quote 6 V **[robot-86/87]**; gate demand ≈0.10 N·m **[computed from assumed friction and crank]**; both
   servos on one rail → brownout risk. Test: get the datasheet, bench stall current + gate torque, run S1+S2
   together on the hub rail. Fallbacks: S1 only (hand-clear via the door), print-only blade variants.
2. **Gearmotor legality + part-number mismatch** — Table 12-1 vs Table 12-8's REV-14-1300 Core Hex vs the kit's
   REV-41-1300 **[robot-76/77/83]**. Test: vendor pages, then Q&A **before** buying cartridges; if illegal the
   drive swaps to single-cartridge (unproven #8) or a legal kit motor.
3. **Launch window vs reality** — the speed that works depends on the ball's drag: no single speed is in for all of 0.35–0.7 at 68°, and flight.py misses at most drag. Break mass under load unmeasured. Test:
   bench rpm→exit-speed map with am-5851 balls, then ~20 launches from ~3 ft into a mock CELL at true
   opening size/lean and count landings (gaps #8). The script's "min velocity @ optimal angle" diagnostic does
   not reproduce and nothing here cites it.
4. **Pull-out force / worst-case FLOWER opening** — with the ±1 in field tolerance the opening can be 2.55 ×
   2.57 in vs a 2.8 ± 0.15 ball **[field-01/02]**; width unknown (gaps #6). Test: pull rig with the six
   am-5851 balls + measure a real FLOWER at T405 before the final funnel print.
5. **Ball climbing the inclined chute** — untested friction path, now across a lap joint that must not catch a
   ball. Test: bench at the real angle with am-5851/5852, vary wheel rpm, 20 balls over the joint.
6. **Ball properties** (mass, compression, bounce — gaps #5) feed items 3–5. Test: weigh the six am-5851 on the
   buy list; drop-test.
7. **Pair-drop (two balls at once)** would jam the gate. Test: force pairs through the chute during item 5's
   bench runs; add a printed separator only if >1 pair-jam in 5 trials.
8. **Drive speed under load** — 41 in/s is no-load **[computed]**; if the 3–12 ft legs hurt (drive_s assumed
   5–10 s), swap to one cartridge per motor (5.2:1 → 213 in/s no-load **[computed]**) — a zero-print change.
9. **Momentary 5th element / double-feed bridging** — cap + interlock shrink the window, but a ball riding the
   chute over a full column is still possible. Test: bench pulse-timing with a full column + armed intake; ask
   coach/rules whether a ball on the flywheel for a few ms counts as controlled (match-98).
10. **Driver touching their own robot mid-match** — the manual is silent. Test: one Q&A/inspection question; if
    illegal, the clear-door + S2 procedure stands as the only clearing method.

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

