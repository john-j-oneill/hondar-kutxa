# hive-tips — concept (team rookie, BIOBUZZ)

Strategy: repeated FLOWER-to-hive trips. Collect up to 4 POLLEN from a FLOWER bottom, carry them in a geometry-limited magazine, and launch them through the upward-facing CELL opening until the hive TIPs; re-park on the other side after every TIP (gaps #2). No vision, no PARK, no GARDEN work. Every number is tagged **[sourced]** (fact id / file), **[computed]** (a script or hand calculation from the layout), or **[assumed]**.

## What it does (3 sentences)

A 4-motor tank robot that pulls staged POLLEN out of a FLOWER retrieval opening with one 1-in grip wheel on the chute's centre line, carries each ball up a 55° chain lift with paddles (flights) in a printed 3.6-in channel, and drops it through a transfer ramp into a side port near the top of a 45° gravity magazine that holds at most 4 balls. Software meters one ball per fire onto a direct-drive flywheel that throws through the CELL opening at a fixed 68° hood. In AUTO it backs off the perimeter wall for LEAVE; in TELEOP the driver runs collect–turn–drive–align–shoot cycles, aiming by eye from fixed launch spots. **Open:** the lift-to-magazine chain of hand-overs is closed in the layout, but the first roll-over and the controlled-ball count are not proven (see Path and unproven #1–2).

## The sketch

`sketch.svg`: a true side view (X–Z, nose to the right, 4 px/in) and a top view (X–Y, same scale). The FLOWER opening is drawn at its true height (Z 0.4–3.55 in) and the CELL opening at its true height (Z 53.5–65.6, flight frame). The ball path is the dashed orange line through each hand-over; the trajectory is the point-mass curve at 228 in/s, 68° from the hood lip (X 7.2, Z 7.2). The side view was Y–Z before; it is X–Z now, because the lift and magazine are both in the X–Z plane.

## Mechanisms

| Mechanism | Job | How it works | Main dimensions | Driven by |
|---|---|---|---|---|
| Drive | tank, 3–12 ft legs | two geared motors, one per side, grip wheels; four passive omni wheels | 2× REV-41-1600 + 2× REV-41-1603 each (68/13 **[sourced]**) = 27.36:1 → 219 rpm out, 41 in/s no-load, stall 2.87 N·m per motor **[computed]**; width 17.59 in **[layout]** | motor port pair **[sourced robot-98]** |
| Intake | pull POLLEN out of the FLOWER bottom, and start it up the lift | one 1-in grip wheel (REV-41-2150, 0.5 in wide) on the intake shaft at X 7.6, Z 1.5, **centre plane Y +4** (was Y 0). Ball contact at X 9.5, Z 1.5 (1.9 in from the axle). The funnel halves are removed: the wheel and the lift's first flight are the mouth. | wheel top Z 2.0 [computed]; front X 8.1 [layout]; wheel surface 3.8 in/s at 72 rpm [computed] | REV-41-1300 Core Hex, 72 rpm needed of 125 **[sourced kit; computed]** |
| Lift (chain) | carry each ball up to the top of the magazine | #25 roller chain on two 15-tooth sprockets (pitch dia 1.20 in **[computed from 0.25 in pitch]**): bottom at (X 5.2, Y 4.0, Z 3.0), top at (X −2.3, Y 4.0, Z 13.65), **55°**, 13.0 in between centres. Flights 1.5 in tall × 0.9 in wide × 0.15 in thick, 4 in pitch, carry run in a 0.25 in slot in the floor. Channel interior 3.6 in wide (Y 2.2–5.8), walls 1.8 in above the floor. The outer wall is the removable side clear door. | flights: 3 on the carry run, 2 return, 1 at the bottom wrap (snapshot of the loop) [layout]; chain speed 3.0 in/s [computed: 48 rpm on the 15T, 0.8 × grip] | intake Core Hex via a 10T on the intake shaft (Y 4.6) → 15T on the lift shaft, centre distance 2.9 in [computed] |
| Transfer ramp | move the ball from the lift top sideways into the magazine's side port | printed plate, 2.4 × 2.1 × 0.2 in, surface tilted 26.6° (Y rises 0.5 in per inch) from the lift top's Y 3.6 down to the port's Y 1.6, sitting at magazine axis t 9.4–11.8 [layout] | ball rests at t 10.6, Y 1.97, n 0.15 [layout]; ceiling clearance 0.03 in at that rest pose [computed] | gravity (no motor) |
| Magazine | hold ≤4, feed one at a time | tilted column at 45°, walls 12.0 in long, balls enter through a side feed port at t 9–12 (side wall L, Y 1.6) and stack under a cap; a sliding S1 blade closes the bottom outlet | internal width 3.15 in vs ball 2.8±0.15 **[assumed gaps #5]**; cap top 17.2 in **[layout]**; four balls 11.8 in worst case inside 12.0 in **[computed]**; a fifth cannot seat | S1 = REV-41-3334 (kit **[sourced]**); legality: 6 V output power 2.5 W, stall current 2.1 A, 5 V inside 4.8–7.4 V **[sourced, computed]** |
| S1 slide gate | open one pulse per fire | blade slides 3.6 in sideways (−Y) out of the outlet and back; servo at (2.5, −7.2, 7.0), 2.55 in crank, pushrod (not modelled) | gate load: normal 1.66 N from four 60 g balls, friction 0.5, margin 2 → **0.11 N·m** at the crank **[computed, assumed]**; 50 rpm for 90° in 0.3 s **[computed]** | the S1 servo |
| Clear door (removable) | primary jam access | the lift's outer wall (Y 5.8–6.0, s 2–10 in along the lift): a printed panel, two fasteners, one fastener type, datum lines painted | removable by hand, nothing hinges or extends **[layout]** | — |
| Launcher | throw through the opening | direct-drive 90 mm grip wheel under a printed hood at the nose; release at the hood lip (X 7.2 in from the robot centre, Z 7.2 in). **Unchanged.** | setpoint exit **228 in/s**; 4097 rpm at the worst efficiency 0.3 (under 6000 free); torque left at that speed 0.033 N·m vs 0.025 N·m spin-up and 0.007 N·m recovery **[computed]** | REV-41-1600 direct, encoder **[sourced]** |
| Electronics | power/control | Control Hub + battery + main switch. **Unchanged.** | hub REV-31-1595 **[sourced robot-150; buy]**; battery REV-31-1302 **[kit line 36; buy]**; switch REV-31-1387 on the rear panel at Z 7.5 in **[layout]** | — |

Motor count 4 ≤ 4 **[sourced brief-05]** (drive 2, launcher 1, intake Core Hex 1); servos 1 ≤ 4 **[brief-06]**. Holds 4 ≤ 4 **[match-51]** — by the magazine geometry only; see unproven #2 for what the lift adds. Rule I302/R503 caps the event total at 8 motors + 8 servos **[robot-93/94]**.

## Path of a game piece, and how the driver clears a jam at each step

1. **Setup:** drive team hand-loads exactly 4 pre-load POLLEN into the column (match-39; score-10/11). Robot starts with its tail on the own-side perimeter wall, S1 blade set closed by hand (G304, G403). *Jam: none by definition; a ball that will not pass the cap is the wrong size (gaps #5) — swap balls.*
2. **FLOWER bottom → grip wheel (hand-over 1):** drive nose-in to the retrieval opening (match-72 allows touching contents; match-71: POLLEN only from the bottom). The grip wheel takes the ball at its contact (X 9.5, Z 1.5, Y 4.0). *Jam: ball hangs at the mouth → intake reverse; if wedged, back out and re-approach — never shake the FLOWER (match-73).*
3. **Grip wheel → lift flight (hand-over 2):** the grip wheel rolls the ball over its top (ball centre at X 7.6, Z 3.4, 2.43 in from the lift's bottom axle) onto the first flight, which sits on the wrap, 2.0 in from the lift's bottom axle with the ball on its leading face (X 7.05, Y 4.0, Z 3.77). The flight wrap (radius 0.6 to 2.1 in) clears the grip wheel by 0.23 in. *Jam: reverse. A stall shows as a stopped flight on the lift; the driver sees it only by the display (no sensor).*
4. **Lift (carry):** flights push each ball up the 55° channel. Positive drive, so a ball is never free on the lift: the flight face holds it and the walls hold its sides. *Jam: reverse, then the side clear door (the outer wall), then hand-clear with the door off.*
5. **Lift top → transfer ramp (hand-over 3):** the top flight pushes the ball off the top sprocket. The ball falls 2.1 in from the sprocket axle (2.0 in needed for the sprocket and ball to clear; drop check, computed) onto the ramp at magazine t 11.0, then rolls down the ramp's 26.6° tilt into the side feed port (t 9–12) and drops inside the column. *Jam: a ball sits on the ramp and does not reach the port → reverse, then the clear door.*
6. **Magazine (gravity):** the ball falls onto the stack; the column holds 4 by length (cap). Same as before.
7. **Magazine → flywheel pocket (hand-over 4):** on a fire command software confirms wheel RPM at setpoint via the HD Hex encoder, inhibits the intake, then S1 slides the blade out for one pulse and one ball drops onto the wheel; the blade closes again and the gate stays closed until encoder RPM returns to band. *Jam: ball bridges the outlet → second pulse (legal only while the count stays ≤4, match-51); if still stuck, clear by the door and hand.*
8. **Flywheel → CELL (hand-over 5, flight):** the hood throws at 68° from a tail-to-wall park. The release is at the hood lip, 15.7 in from the audience wall (X 7.2 in from the robot centre, Z 7.2 in). Launching into the upward CELL is the only permitted way to move the hive (match-67/G417). *Jam: none on the robot side; a ball that bounces off the hive is lost supply (gaps #8).*
9. **CELL → score:** landed POLLEN counts toward the TIP thresholds (score-51/52). After **every** TIP the robot re-parks on the other wall (spot A ↔ spot B): out along the wall, through the X≈−35 corridor, across ≈12 ft (gaps #2, #10). *Jam: a shoved park is recoverable by re-approaching.*

**Turns in a collect-and-launch trip:** the robot parks facing the field with the launcher at the nose (spot A). To reach the FLOWER it turns 180° on the way (pickup_halfway at 90°, pickup at 180°, after a 36.75 in sideways leg along the audience wall). To launch again it turns 180° back (repark_halfway at 0°). Each 180° turn is 26.1 in of wheel travel per side (π × 8.3 in) **[computed]**: 0.64 s at the 41 in/s no-load speed **[computed]**, about 1.3 s with acceleration and rookie steering (assumed ×2). **Cycle-time effect:** two turns add about 2.6 s to each collect-and-launch trip (assumed), on top of the drive legs.

**Driver jam triage order:** stop firing → intake reverse momentary → open or remove the side clear door and look (datum lines show where the ball should be) → hand-clear with the door off. The lift and the grip wheel share the intake motor, so a reverse runs both. There is no sweep arm.

## One scoring cycle — driver vs software

**By hand:** drive the 3–12 ft leg, turn, align X with the hive centre by eye (tolerance ≈ ±14° laterally at 39 in **[computed]**), press FIRE (one cycle = one or more balls); on a jam, follow the triage order above. **By software:** RPM closed-loop to the driver's preset, one S1 pulse per fire with intake inhibited while arming/pulsing, the blade held closed after a pulse until RPM returns to band, intake on/off + reverse momentary, T-minus launcher/feed inhibit. No vision processing. The driver station shows RPM-at-setpoint and gate state. The lift has no sensor, so a ball held on the lift or ramp is not shown.

## AUTO and end-of-match plan

AUTO (30 s): at setup the robot is fully contained on its own alliance side (match-34) and touching the perimeter wall (match-35); in AUTO it backs off the wall, stops clear of it and out of wall contact → LEAVE, 3 pts **[sourced score-48/46/27 via action_values auto_leave_pts]**; timed straight, no PARK. Transition: AUTO is stopped and TELEOP initialised **on the driver station only** — powered movement of robot or mechanisms during the transition is prohibited (match-45/46, G403). At INIT the software reads and holds every servo where it is and sends no servo command, so no servo moves at start; the S1 blade is set closed by hand at setup. End of match: software cuts drive power and inhibits launcher, intake and feed at a T-minus parameter (**assumed** 12–15 s) so TIPs and residue are assessed with everything at rest (score-22/24; G404). The lift stops with the intake, so balls on the lift are at rest too.

## Scoring conditions

- LEAVE (AUTO): robot clear of the wall, no contact (score-48). Fact ids: match-34, match-35.
- TIP (TELEOP): POLLEN landed in the up CELL from a controlled launch (match-67, G417, score-51/52). Fact ids: match-51 (≤4 controlled), match-98 (control), G407.
- Residue at rest (score-22/24): launcher, intake and feed inhibited at T-minus.
- Each condition is met by: the column cap and walls (≤4 by geometry in the column), the clear door (no hand on the robot, match-73), the launch from the hood (into the upward CELL only). **The lift adds balls that can be controlled at the same time** — see unproven #2 (G407): the column holds 4, and the lift and ramp can hold up to 4 more while the intake runs.

## Geometry checks (from `layout.json`, all tagged there; scripts in the design's layout run)

- **Fits:** declared 17.6 × 16.9 × 17.3 in; layout 17.59 × 16.82 × 17.17 in **[layout]** vs start cube 18³ **[sourced robot-13/14/15]** and after-start 18 × 24 × 29 **[robot-20/21/22]**: FITS. The lift is inside the envelope in every pose (top sprocket centre Z 13.65 in, wrap top about Z 14.3 in, after the sprocket moved down the magazine axis).
- **Hand-over 2 (grip wheel → lift):** lift bottom axle 2.83 in from the grip axle **[computed]**. Flight wrap sweep (radius 0.6 to 2.1 in about the bottom axle, the arc from −145° to +35° in X–Z, Y 3.55–4.45): clears the grip wheel by **0.23 in** and no other part of the robot. Ball centre over the grip wheel top at 2.43 in from the bottom axle: outside the sweep.
- **Hand-over 3 (top → ramp → port):** top sprocket axle at magazine t 8.9, n −0.1 (just behind the port's rear end); the top sweep (radius 2.1, arc 35° to 215°) clears the magazine cap by 3.1 in and the ramp (Y ≤3.5 in, below the flights' band). **Drop check:** ball released 2.1 in from the top axle, landing at t 11.0 (2.1 in from the axle along the magazine axis); the drop path stays **≥2.1 in** from the axle; 2.0 in needed (0.6 sprocket + 1.4 ball). A first layout put the top sprocket over the port (t 10.7) and the drop path came within 0.07 in of it; the sprocket was moved down the axis to fix that.
- **Ball at the port:** centre at t 10.5, Y 0.9, n 0.0 → 0.18 in clearance to the ceiling (front wall) **[computed]**; at the ramp rest pose 0.03 in **[computed]** — tight, unproven #5.
- **Magazine:** axis 12.0 in at 45°; four worst-case balls 4 × (2.8 + 0.15) = 11.8 in ≤ 12.0 **[computed]**; cap top 17.2 in **[layout]**.
- **Intake and lift speeds:** grip surface 3.77 in/s at 72 rpm **[computed]**; lift chain 3.02 in/s at 48 rpm on the 15T **[computed]** — the lift runs at 0.8 of the grip speed (10T → 15T). The mismatch is a test item (unproven #3).
- **Intake torque:** 4 balls at 30 g (upper bound, flight_shared), 55° lift, friction μ 0.3: 1.17 N along the lift **[computed]** → 0.018 N·m at the 0.60 in sprocket radius; plus roll-over friction. Needs 0.05 N·m (2.8× margin, **assumed**) of 3.2 N·m stall at 1:1 **[sourced]**.
- **Launch window (flight.py, `flight.json`, drag and errors):** unchanged from the first design, since the hood and release point did not move. Pollen 2.65–2.95 in, 8–30 g, drag 0.35–0.7 **[assumed, flight_shared.json]**; errors 5 % speed, 2.5° angle and heading, 1.5 in distance **[assumed]**. Release at the hood lip: tail to wall X 15.7 in, 3-in gap X 18.7 in, Z 7.2 in, 68°, 228 in/s **[computed]**. Speeds that go in, least / middle / most drag: tail to wall **212–230 / 220–240 / 242–272 in/s**; 3-in gap **214–232 / 220–242 / 242–270 in/s**. 228 in/s is in for least and middle drag at both stands and misses at most drag. **Fault left standing:** no single speed is in for all three drag cases at 68°. Hit rate with the speed tuned to the piece: tail to wall **0.29 / 0.68 / 1.00**; 3-in gap **0.28 / 0.59 / 0.99** (low / mid / high error and drag). The bench test in unproven #6 decides the setpoint. `flight.py` exits 1 on the most-drag case.
- **Point-mass check (no drag):** window [204, 230] in/s, setpoint 228 inside **[computed]**; a check only.
- **Launcher wheel:** 1537 / 2460 / 4097 rpm for ball efficiencies 0.8 / 0.5 / 0.3 — the worst is under 6000 free; torque left at 4097 rpm 0.033 N·m vs 0.025 N·m needed for spin-up in 1.5 s (assumed) **[computed]**.
- **Gate:** 3.6 in slide from a 2.55 in crank at 90° **[computed]**; 50 rpm in 0.3 s; 0.11 N·m.
- **Drive:** wheel-track turn 26.1 in per side per 180° **[computed]**; traction-limited torque per motor 1.99 N·m at 9 kg and μ 1.0 **[assumed]**.
- **FLOWER height (new):** the lift's bottom section is higher than the old funnel. The rails start at Z 3.3–3.9 in and the wrap flight's outer tip reaches Z 4.2 in at X 6.9 **[computed]**. The retrieval opening is 3.55 in tall nominal (2.55 worst, ±1 in **[field-01]**). Whether the wrap passes the middle ring depends on how deep the robot's nose sits in the opening (3.57 in deep, field-56). Unproven #7.

## How it's built

**Printed (Bambu P2S, bed 256 mm ≈ 10.04 in → every part splits to fit):** chassis plate quadrants ×4, drive mounts ×4, lift floor rails ×2 (each in 2 sections), lift walls ×2 (inner, and the side clear door), chain flights ×6 (4 g each), lift sprocket shaft blocks ×2 (with a tension slot), transfer ramp ×1, magazine side-wall sections ×4 (side wall L cut for the feed port), floor + gate guide + top cap ×1, S1 sliding blade ×1 (runs in printed guides on the floor), hood halves ×2, flywheel backplate ×1, hub/battery tray ×1, switch plate ×1 (rear panel, Z 5–10 in), switch-cutout test coupon ×1, team signs ×2, top-sign post ×1 (13.4 in, ≈25 g **[assumed]**). Total ≈2.0 kg **[assumed]**.
**Signs (R401–R403 [sourced robot-53–69]):** two printed panels on adjacent faces ≥90° apart — **top face** (3.0 × 6.5 in, on the post, so it stays out of the FLOWER at pickup) and the **left side face (+Y)** (6.5 × 3.0 in). Each a solid opaque alliance rectangle with white numerals about 2.25 in tall and ≥0.25 in margin, not stacked, unpowered, frame-supported.
**Bought (kit CSV and parts list):** kit covers 3× REV-41-1600, 1× REV-41-1300, 3× REV-41-3334, the 1-in grip wheel (REV-41-2150), #25 roller chain (REV-41-1365, 10 ft; the lift loop is about 30 in), 15-tooth ×3 and 10-tooth ×1 sprockets, shafts (intake shaft 6.3 in cut from a REV-41-1362 400 mm shaft), bearings, hubs, extrusions. **Not in the kit, must buy:** 4× REV-41-1603 cartridges, 1× extra REV-41-1267 (flywheel), REV-31-1595 hub, REV-31-1387 switch, REV-31-1302 battery, test balls am-5851/am-5852, filament. No price exists in the workspace → "needs price". A chain tensioner is not in the layout (the slot in the shaft block is a placeholder).
**Wiring (team-made leads):** main battery and switch leads 18 AWG; servo and PWM leads 22 AWG (Table 12-8, robot-137/138); no parallel wires; COTS-attached wires are the only gauge exemption (robot-137/138). Stock fuse kept; no fuse swap planned (robot-111). Battery into the hub XT30 per the maker's instructions (robot-136).
**Positions for the parts the layout placed (decided here):** omni wheels, drive mounts, flywheel backplate, S1 gate and servo: as placed. **Intake and lift (changed this round, see Changes):** grip wheel on the chute centre plane Y +4, lift centred at Y +4 with 4.0 in outer width, transfer ramp at 26.6°. Top sign and switch: as before.
**Assembly order (fits brief-03, ~4–5 two-hour practices):** (1) chassis quadrants + drive base + wheels; (2) intake shaft and Core Hex, grip wheel, the 10T → 15T chain; (3) lift shaft blocks, rails, walls, chain and flights — turn the lift by hand before the ramp goes on; (4) magazine + S1 slide + cap, bench-meter with am-5851 balls — first test: all 4 worst-case balls seated, 5th refused; (5) transfer ramp and the clear door — measure a real FLOWER opening at T405 before the final lift front is printed; (6) launcher hood + flywheel, RPM tune on the bench, then ~20 launches into a mock CELL.

## What's unproven, worst first (each with a cheap test)

1. **Grip wheel → lift flight roll-over (hand-over 2).** A 1-in wheel must roll a 2.95 in ball over its top and onto a 55° flight with about 1.5 in of climb. Untested. Test: a printed nose and lift section at the layout positions, 20 POLLEN pulled from a mock FLOWER with a 3.55 in opening; count how many reach the first flight. If it fails: a 2-in soft roller on the same shaft, not a bridge (a bridge must stay outside the 2.1 in flight sweep).
2. **Controlled count (G407, match-51/52) — the worst rules risk.** The column holds 4 by length. The lift can hold up to 3 more on its flights and 1 on the ramp while the intake runs, and the software has no count: with the magazine full, the intake keeps feeding. Repeated control of 5 or more is scrutinized. Test: fill to full with the intake on and count held balls; ask the coach/rules inspector (Q&A). Options: a count sensor (not in the kit), or a fixed-length lift that stops when the magazine is full (not possible without sensing).
3. **Intake-to-lift speed and chain tension.** The grip surface runs at 3.8 in/s and the lift chain at 3.0 in/s (0.8 ratio); the mismatch could bunch or slip balls. No tensioner in the layout. Test: time 10 balls up the lift at 72 rpm; swap to a 12- or 20-tooth sprocket if the grip has to match.
4. **FLOWER opening width vs the 4.0 in outer width of the lift.** The opening's width is not in the facts (gaps #6). Test: measure a real FLOWER's opening at T405. If under 4.0 in, narrow the lift to 3.6 in outer (3.2 in interior still holds a 2.95 in ball).
5. **Top drop and port entry.** The ball clears the top sprocket by 2.1 in (2.0 needed). The ball at rest on the ramp has 0.03 in to the ceiling. Test: print the top section and drop 20 balls from the top flight onto the ramp; count port entries.
6. **Launch window vs reality** — no single speed works for all drag (0.35–0.7); the exit-speed map is unmeasured. Test: weigh the am-5851 balls; fire 10 at each of three wheel speeds into a mock CELL at 3 ft; count landings and compute efficiency. The setpoint is chosen on the bench.
7. **Wrap flight height at the FLOWER.** The lift's bottom section reaches Z 4.2 in (nominal cubby top 3.55, worst 2.55). Test: a mock FLOWER with the middle ring at the field's sizes; drive the nose in and check the wrap clears. Fix if not: a 10-tooth bottom sprocket (0.4 in radius) lowers the wrap top by 0.2 in; more than that needs the lift to start further back.
8. **REV-41-3334 servo at 5 V** — spec is at 6 V; the hub gives 5 V; no datasheet in the workspace (inventory unknown 1). Test: bench stall and gate torque on the hub rail, S1 alone.
9. **Pair drop / double feed** into the magazine. Test: force pairs through the lift; separator only if >1 pair-jam in 5 trials (use 1 in 5, or run 20 trials).
10. **Drive and turns** — 41 in/s is no-load; two 180° turns add ~2.6 s per trip (assumed). Test: ten 180° turns on the real tile with 4 balls loaded and a 37 in leg.
11. **Post-TIP corridor clearance** — 1.5 in at nominal to the frame edge (field-01/02), under the frame not known (gaps #10). Test: tape the footprint on the tile and drive the corridor three times.
12. **Switch reach at park** — 3.5 in above a 4 in wall. Test: a 4 in mock wall and a 2 in screwdriver.
13. **Ball properties** (mass, drag, compression — gaps #5) feed items 2, 5 and 6. Test: weigh the six am-5851 balls.
14. **Core Hex part number** (REV-41-1300 vs REV-14-1300, robot-140) and the **REV-41-1600 motor vendor check** — Q&A.
15. **Start location and FLOWER clearance at setup** (G304.A, G304.D) and **power-off ball removal** (R203) — Q&A.

## Changes after review

### This round: fresh-eyes review of the grip-to-chute hand-over (d1b)

Scope: the intake-to-flywheel path only. Motors (4) and servos (1) stay within the brief; the launcher, hood, drive, magazine dimensions, S1 gate, electronics, AUTO and end-of-match are unchanged.

- **Hand-over 2 closed in the layout.** The grip wheel moved from Y 0 to Y +4, the chute's centre plane; the funnel halves are removed. The designer's option (a) is adopted: the wheel sits at the lift's mouth, and the ball goes from the wheel onto the lift with no gap. The designer's rejection of (a) rested on the FLOWER opening width (gaps #6, unmeasured). That is not ruled out: it is now unproven #4 and #1.
- **The chute's friction climb replaced.** The 45° chute had no driven element above the grip wheel (its climb was on wheel friction alone, unproven #5 in the first design). It is now a 55° chain lift: #25 chain, two 15-tooth sprockets 13.0 in apart, 1.5 in flights at 4 in pitch, driven by the intake Core Hex through a 10T → 15T chain. The lift's bottom sprocket sits 2.83 in behind the grip axle; its flight wrap (2.1 in) clears the grip wheel by 0.23 in. Chain speed 3.0 in/s against the grip's 3.8 in/s (unproven #3).
- **Hand-over 3 added (lift top → magazine port).** The first layout had no such step: the chute's top ended at Y 4 and the port is at Y 1.6, with nothing between. Added: a printed transfer ramp (26.6°) from the lift top to the port's low edge. The top sprocket first sat over the port (magazine t 10.7); the drop check (ball released from the top flight) came within 0.07 in of the sprocket axle, so the top sprocket moved 1.8 in down the magazine axis (t 8.9). With that move the drop stays 2.1 in from the axle (2.0 needed).
- **Sweep check (new, `layout` run in scratchpad).** The flight wrap (radius 0.6–2.1 in) around each sprocket, over its wrap arc (bottom −145° to +35°, top 35° to 215° in X–Z), touches no other part in the start pose.
- **Ball at every step.** `layout.json` poses now show one ball at each hand-over: `pickup` (grip contact), `handover_lift_entry` (on the wrap flight), `lift` (on a carry flight), `top_transfer` (on the ramp), `handover_port` (into the port), and `full` (on the flywheel, with 1–4 in the column). `handover_mouth` is renamed `handover_lift_entry`.
- **Layout checks:** `scripts/layout.py` reports 0 problems (90 parts; start 16.82 × 17.59 × 17.17 in). The sweep check above is clean. Ball-to-ceiling clearance at the port is 0.18 in (port pose) and 0.03 in (ramp rest pose), computed.
- **Size:** declared start size 17.6 × 16.9 × 17.3 in (was 17.0 long): the front is now the grip wheel at X 8.1 in (was 8.5), and the rear is the tail at X −8.5 in.
- **Stale part removed:** the S2 jam-sweep arm was still in the printed list after it was cut in an earlier round; removed.
- **Sketch:** the side view is now X–Z (the lift and magazine are both in that plane; the Y–Z side view hid the 55° lift). FLOWER and CELL are drawn at their true heights; the ball path is dashed through each hand-over.
- **Flight:** unchanged. The release point and hood did not move, and `flight.py` still exits 1 on the most-drag case (no single speed works for all drag). Carried forward as unproven #6.
- **Designer's rejected options, re-checked:** A1 (two-wheel vertical nip): agree, the 3.55 in cubby does not hold two 1-in wheels and a 2.8 in ball. A2 (one wheel climbs on friction): replaced, as above. A3 (passive fingers), B2 (carousel), B3 (no magazine): not re-opened; B3 is still rejected.
- **New or raised risks:** G407 (controlled count) is now the worst rules risk: the lift can hold up to 3 more balls on its flights and 1 on the ramp while the intake runs (unproven #2). Hand-over 2 (roll-over onto the first flight) is untested (unproven #1). The wrap flight reaches Z 4.2 in at the FLOWER's mouth, above the nominal 3.55 in cubby top (unproven #7).
- **Not done:** no physics or CAD test of the roll-over, the drop, or the speed match. Those are the tests above. The rules inspector and Q&A items are unchanged.

### Earlier rounds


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
