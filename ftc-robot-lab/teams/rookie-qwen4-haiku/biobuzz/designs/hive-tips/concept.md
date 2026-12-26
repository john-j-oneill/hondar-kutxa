# hive-tips — concept (team rookie, BIOBUZZ)

Strategy: repeated FLOWER-to-hive trips. Collect up to 4 POLLEN from a FLOWER bottom, carry them in a geometry-limited magazine, and launch them through the upward-facing CELL opening until the hive TIPs; re-park on the other side after every TIP (gaps #2). No vision. Every number is tagged **[sourced]** (fact id / file), **[computed]** (from the layout or a hand calculation), or **[assumed]**.

## What it does (3 sentences)

A 4-motor tank robot that pulls POLLEN out of a FLOWER retrieval opening with a 1-in grip wheel on the chute's centre line, carries each ball up a 57° chain lift with flights in a 3.6-in channel, and drops it through a transfer ramp into a side port near the top of a 45° gravity magazine that holds 4. A nose colour sensor counts balls in and a pocket sensor counts balls out, so the software stops the intake at 4 held; software meters one ball per fire through a 0.45 s gate pulse onto a direct-drive flywheel that throws through the CELL opening at a fixed 68° hood. In AUTO it leaves the perimeter wall and enters its LOADING ZONE for PARK; in TELEOP it runs collect–turn–drive–align–shoot cycles and ends in the LOADING ZONE when time allows. **Open:** the roll-over, the sensor count under real balls, and the FLOWER opening are tests (unproven #1, #2, #4).

## The sketch

`sketch.svg`: a true side view (X–Z, nose right, 4 px/in) and a top view (X–Y, same scale). The FLOWER opening (Z 0.4–3.55 in) and the CELL opening (Z 53.5–65.6, flight frame) are drawn at their true heights. The dashed orange line is the path of one ball through every hand-over; the trajectory is the point-mass curve at 228 in/s, 68° from the hood lip (X 7.2, Z 7.2). The two colour sensors and the hinged side door are labelled.

## Mechanisms

| Mechanism | Job | How it works | Main dimensions | Driven by |
|---|---|---|---|---|
| Drive | tank, 3–12 ft legs | two geared motors, one per side, grip wheels; four passive omni wheels | 2× REV-41-1600 + 2× REV-41-1603 each (68/13 **[sourced]**) = 27.36:1 → 219 rpm out, 41 in/s no-load, stall 2.87 N·m per motor **[computed]**; width 17.59 in **[layout]** | motor port pair **[sourced robot-98]** |
| Intake | pull POLLEN out of the FLOWER bottom and start it up the lift | 1-in grip wheel (REV-41-2150, 0.5 in wide) on the intake shaft at X 7.6, Z 1.5, centre plane **Y +4**. Ball contact at X 9.47, Z 1.83 (ring height, 1.9 in from the axle). A 15-tooth sprocket on the same shaft drives the lift. | wheel surface 3.8 in/s at 72 rpm **[computed]**; front X 8.1 **[layout]** | REV-41-1300 Core Hex, 72 rpm needed of 125 **[sourced kit; computed]** |
| Lift (chain) | carry each ball up to the magazine top | #25 chain on 15-tooth sprockets (pitch dia 1.20 in **[computed]**): bottom centre (X 4.75, Y 4.0, Z 2.9), top (X −2.26, Y 4.0, Z 13.65), **56.9°**, 12.8 in between centres. Flights 1.9 in tall × 0.9 in wide × 0.15 in thick, 4 in pitch, carry run in a 0.25 in slot. Channel 3.6 in wide (Y 2.2–5.8), walls 1.8 in above the floor. The outer wall is the hinged side door. | chain speed 4.5 in/s (1.2 × grip) **[computed]**; flights: 3 carry, 2 return, 1 wrap **[layout]** | intake Core Hex via a 15T → 15T chain, centre distance 3.2 in **[computed]** |
| Transfer ramp | move the ball from the lift top sideways into the magazine's side port | printed plate, 2.4 × 2.1 × 0.2 in, tilted 26.6° (Y rises 0.5 in per inch), magazine t 9.4–11.8; the drop lands at t 11.5 | rests at t 10.6, Y 1.97, n 0.15 [layout]; 0.03 in to the ceiling at rest [computed] | gravity |
| Magazine | hold ≤4, feed one at a time | tilted column at 45°, walls 12.0 in long, feed port at t 9–12 in the side wall (Y 1.6), stack under a cap; the S1 blade closes the outlet | internal width 3.15 in vs ball 2.8±0.15 **[assumed gaps #5]**; cap top 17.2 in **[layout]**; four balls 11.8 in worst case inside 12.0 in **[computed]** | S1 = REV-41-3334 (kit **[sourced]**); legality: 6 V output power 2.5 W, stall 2.1 A, 5 V inside 4.8–7.4 V **[sourced, computed]** |
| S1 slide gate | open one pulse per fire | blade slides 3.6 in (−Y) out of the outlet and back; servo at (2.5, −7.2, 7.0), 2.55 in crank | **0.45 s pulse** for 90° = 33 rpm at the 5 V rail; no-load ≈60 rpm and ≈46 rpm under the 0.11 N·m load, scaled from 6 V **[computed, assumed linear]**; torque 0.11 N·m vs ~1.1 N·m at 5 V **[computed]** | the S1 servo |
| Colour sensors (2) | count POLLEN in and out | REV-31-1557 Color Sensor V3 (41.5 × 15 × 16.8 mm). **In:** nose sensor on the outboard side at X 8.0, Y 6.25, Z 2.6, looking across at the grip contact (0.5 in from the ball). **Out:** hood sensor beside the hood at X 8.0, Y 2.4, Z 6.6, looking across the exit (outside the ball path, Y 2.1–2.7). A ball counts out only when its trailing edge has passed the sensor, i.e. after it has left. | **[layout]**; powered only from the Control Hub's own 5 V (see Electronics) | the Control Hub |
| Side door (hinged) | primary jam access, and it stays attached (R105.C) | the outer wall of the lift (Y 5.8–6.0, s 2–10 in), hinged at its bottom edge on two knuckles with a captive 5 mm pin. **Stop (R105.B):** each knuckle has a printed 90° stop lug that meets a fixed stop, so the door cannot swing past 90° (shown at inspection; to be drawn in the door's own hinge CAD). | open at 90° reaches Y ≈7.8, inside the 8.8 in half-width **[computed]** | — |
| Launcher | throw through the opening | direct-drive 90 mm grip wheel under a printed hood at the nose; release at the hood lip (X 7.2, Z 7.2). **Unchanged.** | setpoint exit **228 in/s**; 4097 rpm at worst efficiency 0.3 (under 6000 free); torque left 0.033 N·m vs 0.025 N·m spin-up **[computed]** | REV-41-1600 direct, encoder **[sourced]** |
| Electronics | power/control | Control Hub + battery + main switch. Switch on the rear panel at Z 11.5 in (7.5 in above the 4 in wall) **[layout]**. **Colour sensors (R602, R613):** each sensor on its own Control Hub I2C port, powered only by that hub's own 5 V, which the hub takes from the main battery through its XT30 (R608). No USB battery pack, no servo module, no splitter, no 5 V from another port. The sensor cables are the vendor's own (COTS, gauge-exempt, R609). | hub REV-31-1595 **[sourced robot-150]**; battery REV-31-1302 **[kit line 36]**; switch REV-31-1387 | — |

Motors 4 ≤ 4 **[sourced brief-05]** (drive 2, launcher 1, intake Core Hex 1); servos 1 ≤ 4 **[brief-06]**. Rule I302/R503 caps the event total at 8 + 8 **[robot-93/94]**. Sensors and the hinge are not motors or servos.

## Path of a game piece, and how the driver clears a jam at each step

1. **Setup:** drive team hand-loads exactly 4 pre-load POLLEN into the column (match-39; score-10/11). The lift and ramp must be empty (G304): at INIT the software checks both colour sensors and sets the count to 4 (the column). Robot starts with its tail on the own-side perimeter wall; S1 blade set closed by hand (G304, G403).
2. **FLOWER bottom → grip wheel (hand-over 1):** drive nose-in to the retrieval opening (match-72; match-71: POLLEN only from the bottom). The grip wheel takes the ball at contact (X 9.47, Z 1.83). The nose sensor sees it and the count goes up by one. *Jam: ball hangs at the mouth → intake reverse; if wedged, back out and re-approach — never shake the FLOWER (match-73).*
3. **Grip wheel → lift flight (hand-over 2):** the ball rests on the grip wheel top (X 7.6, Z 3.4). The bottom flight swings up through the sweep (tip radius 2.5 in) and pushes the ball's back: positive drive, not friction. The flight tip clears the grip wheel by 0.22 in at its nearest. *Jam: reverse; a stopped chain shows as no count change for 2 s (see software).*
4. **Lift (carry):** flights push each ball up the 57° channel; the flight face holds it and the walls hold its sides. The lift runs at 1.2 × the grip speed, so the grip hands over slower than the lift takes away and balls do not bunch. *Jam: reverse, then the hinged side door (opens on its hinge, no fasteners), then hand-clear.*
5. **Lift top → transfer ramp (hand-over 3):** the top flight pushes the ball off the top sprocket. It falls clear of the sprocket (drop check: 2.13 in from the axle on the path, 2.0 needed) onto the ramp at magazine t 11.5, rolls down the 26.6° tilt, and off its low edge into the side feed port (t 9–12). *Jam: a ball on the ramp that does not reach the port → reverse, then the side door.*
6. **Magazine (gravity):** the ball drops inside the column onto the stack; the cap holds 4 by length.
7. **Magazine → flywheel pocket (hand-over 4):** on FIRE software confirms wheel RPM at setpoint, then S1 slides the blade out for one 0.45 s pulse and one ball drops onto the wheel. The ball stays counted while it is on the wheel and in flight; the hood sensor counts it out only when its trailing edge has passed the sensor, after it has left. *Jam: a ball bridges the outlet → second pulse only if the count stays ≤4 (match-51); if still stuck, the side door and hand.*
8. **Count (G407 / match-51):** total held = 4 + nose entries − hood exits, using the trailing-edge rule above. The intake runs only while the total is 3 or less, and stops at 4. A ball is never pulled in at a total of 4, so the robot holds at most 4 while the count is right. The count and total show on the driver station. Test: unproven #2.

   **If the count is wrong (lean: always too high, never too low):**
   - *Too high is the normal error.* A late hood exit (trailing edge), a sensor dropout read as 'present', or a missed exit all leave the count high. The intake stops early: fewer balls per trip, no breach.
   - *Too low is the dangerous error.* It can come only from a ball read as absent at the nose (two balls taken at once, or a missed read). A 'present' latch holds for a whole ball transit; if the nose reads present longer than one ball transit, the intake stops and the display says PAIR CHECK. Residual risk: unproven #2.
   - *What the driver can do:* at any stop, read the displayed count. To check, open the hinged side door and count the balls in the column, the lift and on the wheel by eye. The driver may **raise** the count at any time. The driver may **lower** it only with the door open, every part checked by eye, and the eye count below the displayed count. Every change is logged on the driver station. There is no automatic reset in TELEOP; the driver recounts after each TIP.
9. **Flywheel → CELL (flight):** the hood throws at 68° from a tail-to-wall park; release at the hood lip, 15.7 in from the audience wall (X 7.2, Z 7.2 in). Launching into the upward CELL is the only permitted way to move the hive (match-67/G417).
10. **CELL → score:** landed POLLEN counts toward the TIP thresholds (score-51/52). After every TIP the robot re-parks on the other wall (spot A ↔ spot B; gaps #2, #10). *Jam: a shoved park is recoverable by re-approaching.*

**Turns in a collect-and-launch trip:** the robot parks facing the field with the launcher at the nose (spot A). To reach the FLOWER it turns 180° on the way (pickup_halfway at 90°, pickup at 180°, after a 36.75 in sideways leg). To launch again it turns 180° back (repark_halfway at 0°). Each 180° turn is 26.1 in of wheel travel per side **[computed]**: about 1.3 s with acceleration and rookie steering (assumed ×2). Two turns add about 2.6 s per trip (assumed).

**Driver jam triage order:** stop firing → intake reverse → open the hinged side door and look (datum lines show where the ball should be) → hand-clear. The door swings out on its hinge; nothing is removed.

## One scoring cycle — driver vs software

**By hand:** drive the 3–12 ft leg, turn, align X with the hive centre by eye (tolerance ≈ ±14° laterally at 39 in **[computed]**), press FIRE; on a jam, follow the triage order. **By software:** RPM closed-loop to the driver's preset; one 0.45 s S1 pulse per fire with the intake inhibited while arming and pulsing; the blade held closed until RPM returns to band; the count from the two sensors (intake stopped at 4); intake on/off and reverse; T-minus inhibit of launcher, intake and feed. The driver station shows RPM-at-setpoint, gate state, the count and a stall warning.

## AUTO, PARK and end-of-match plan

**AUTO (30 s):** at setup the robot is fully contained on its own alliance side (match-34) and touching the perimeter wall (match-35), and not in the LOADING ZONE (match-37). In AUTO it backs off the wall and stops clear of it and out of wall contact → **LEAVE, 3 pts** (score-48). Then it drives into its own LOADING ZONE and ends AUTO at least partly inside it → **AUTO PARK, 5 pts** (score-47, score-27, score-49). The zone is 23 in wide and 11 in deep against the wall (match-110/111), so the robot's 17.6 in width fits it and it needs only about 11 in of nose travel into the zone. The timed route is set in the software; no sensor finds the zone.

**TELEOP:** after the last TIP the robot drives into the LOADING ZONE and stays there until the end → **TELEOP PARK, 5 pts** (score-28, score-50). The match model holds the robot in the zone for the end (park_s and hold, analysis/match_model.json).

**PARK check (what was verified and what was not):** verified: the zone's width and depth against the robot's footprint and the 11 in entry (match-110/111). **Not verified:** the robot's alliance side (its own LOADING ZONE, which is on which wall, is not in the brief), the route length from the AUTO start and from spot A/B to the zone, and whether AUTO LEAVE and AUTO PARK fit in 30 s with a rookie driver. The coach must confirm the side and time a route before the AUTO plan is final.

**Transition and end of match:** AUTO is stopped and TELEOP initialised on the driver station only; no powered movement during the transition (match-45/46, G403). At INIT the software reads and holds every servo and sends no command. End of match: software cuts drive power and inhibits launcher, intake and feed at a T-minus parameter (assumed 12–15 s) so TIPs and residue are assessed at rest (score-22/24; G404).

## Scoring conditions

- LEAVE (AUTO): robot clear of the wall, no contact (score-48). Fact ids: match-34, match-35.
- PARK (AUTO and TELEOP): robot at least partly in the LOADING ZONE at the assessment (score-47, score-27/28, match-109/110/111).
- TIP (TELEOP): POLLEN landed in the up CELL from a controlled launch (match-67, G417, score-51/52). Fact ids: match-51 (≤4 controlled), match-98 (control), G407.
- Residue at rest (score-22/24): launcher, intake and feed inhibited at T-minus.
- Each condition is met by: the column cap (≤4 by length in the column), the count (≤4 held in total, software and sensors, unproven #2), the hinged side door (no hand on the robot, match-73), and the launch from the hood into the upward CELL only.

## Geometry checks (from `layout.json`; the layout run is the source)

- **Fits:** declared 17.6 × 17.4 × 17.3 in; layout 17.59 × 17.32 × 17.17 in (length X 17.32) **[layout]** vs start cube 18³ **[sourced robot-13/14/15]**: FITS. After start, every pose is inside 18 × 24 × 29 **[layout]**.
- **Hand-over 2 (grip → flight):** lift bottom axle 3.18 in from the grip axle. Flight sweep radius 2.5 in (tip) → clearance **0.18 in** [computed]. The flight at −35° (the hand-over pose) has its tip 0.8 in from the grip axle (0.22 in clear). The ball on the grip top (X 7.6, Z 3.4) is 2.9 in from the bottom axle, outside the flight's reach until the flight swings through.
- **Hand-over 3 (top → ramp → port):** top axle at magazine t 8.9 (just behind the port). The top sweep (radius 2.5, arc 35° to 215°) clears the magazine cap and the ramp. **Drop check:** ball released at 2.5 in from the top axle, landing on the ramp at t 11.5 (2.66 in from the axle); the path stays **≥2.13 in** from the axle; 2.0 in needed (0.6 sprocket + 1.4 ball) [computed].
- **Sweep check (all poses, start):** the flight wrap (radius 0.6–2.5 in, bottom arc −150° to +40°, top arc 35° to 215°, Y 3.55–4.45) touches no other part of the robot [computed].
- **Ball at the port:** centre at t 10.5, Y 0.9 → 0.18 in clearance to the ceiling; at the ramp rest 0.03 in [computed] (tight).
- **Magazine:** four worst-case balls 11.8 in inside 12.0 in **[computed]**.
- **Speeds:** grip surface 3.77 in/s; lift chain 4.52 in/s (1.2×) [computed]. The lift takes balls faster than the grip gives them.
- **Intake torque:** 4 balls at 30 g (upper bound, flight_shared), 57° lift, μ 0.3: about 1.2 N along the lift → 0.018 N·m at the 0.6 in sprocket radius **[computed]**; needs 0.05 N·m of 3.2 N·m stall (2.8× margin, **assumed**).
- **Gate pulse at 5 V:** 0.45 s = 33 rpm for 90°; the 5 V no-load ≈60 rpm and ≈46 rpm under load (scaled, assumed linear) → 1.4× margin under load [computed].
- **Sensors:** nose sensor 0.5 in clear of the contact ball; hood sensor 0.7 in clear of the ball's side at the exit (Y 2.1 against the ball edge at 1.4) [computed].
- **Hinge:** the side door swings about its bottom edge; open at 90°, its far edge is at Y ≈7.8, inside the 8.8 in half-width [computed].
- **Launch window (flight.py, `flight.json`):** unchanged. Pollen 2.65–2.95 in, 8–30 g, drag 0.35–0.7 **[assumed, flight_shared.json]**; errors 5 % speed, 2.5° angle and heading, 1.5 in distance **[assumed]**. Speeds that go in, least / middle / most drag: tail to wall **212–230 / 220–240 / 242–272 in/s**; 3-in gap **214–232 / 220–242 / 242–270 in/s**. 228 in/s is in for least and middle drag at both stands and misses at most drag. **Fault left standing:** no single speed is in for all three drag cases at 68°. Hit rate with the speed tuned to the piece: tail to wall **0.29 / 0.68 / 1.00**; 3-in gap **0.28 / 0.59 / 0.99**. The bench test in unproven #6 decides the setpoint. `flight.py` exits 1 on the most-drag case.
- **Launcher wheel:** 1537 / 2460 / 4097 rpm for efficiencies 0.8 / 0.5 / 0.3 **[computed]**.
- **Drive:** wheel-track turn 26.1 in per side per 180° **[computed]**; traction torque 1.99 N·m per motor at 9 kg, μ 1.0 **[assumed]**.
- **FLOWER height:** the lift's bottom flight reaches Z 4.2 in at the mouth (nominal middle-ring underside 3.55 in, worst case 2.55 in, field-01). Whether it passes the ring depends on the nose depth in the 3.57 in opening (field-56). Unproven #7.

## How it's built

**Printed (Bambu P2S, bed 256 mm ≈ 10.04 in; every part under the bed or split with a joint):** chassis plate quadrants ×4; drive mounts ×4; hub and battery tray ×2 (the 11.75 in tray is printed in halves with a lap joint); lift floor rails ×4 (10.9 in each, two sections per rail); lift inner wall ×1; side door (hinged) ×1 and its knuckles ×2; flights ×6 (1.9 × 0.9 × 0.15 in); lift shaft blocks ×3 with tension slots; chain guard ×1 (3 pieces, R202); transfer ramp ×1; colour sensor brackets ×2; magazine side-wall sections ×4 (each about 6 in: the 12 in walls split); magazine front (ceiling) wall ×2 (12 in, split 6 + 6 with a lap joint, bed limit); magazine rear wall and gate guide ×1 (9 in); magazine top cap ×1; S1 blade ×1; hood halves ×2; flywheel backplate ×1; switch plate ×1 (8 in, rear panel, Z 9–14); switch cutout test coupon ×1; top-sign post ×2 (13.4 in, split into two 6.7 in sections with a 0.6 in pin joint); team signs ×2 (6.5 in, under the bed). Total ≈2.2 kg **[assumed]**.

**Signs (R401–R403 [sourced robot-53–69]):** two printed panels on adjacent faces ≥90° apart — **top face** (3.0 × 6.5 in, on the post) and the **left side face (+Y)** (6.5 × 3.0 in). Each a solid opaque alliance rectangle with white numerals about 2.25 in tall and ≥0.25 in margin.

**Bought:** kit CSV covers 3× REV-41-1600, 1× REV-41-1300, 3× REV-41-3334, the 1-in grip wheel (REV-41-2150), #25 roller chain (REV-41-1365, 10 ft; the lift loop is about 30 in), 15-tooth ×4 sprockets (REV-41-1339), shafts (intake shaft 6.3 in cut from a REV-41-1362 400 mm shaft), hinge pins (REV-41-1347 75 mm), bearings, hubs, extrusions. **Not in the kit, must buy:** 4× REV-41-1603 cartridges, 1× extra REV-41-1267 (flywheel), REV-31-1595 hub, REV-31-1387 switch, REV-31-1302 battery, **2× REV-31-1557 Color Sensor V3** (vendor drawing in `inventory/library.csv`), test balls am-5851/am-5852, filament. No price exists in the workspace → "needs price".

**Wiring (team-made leads):** main battery and switch leads 18 AWG; servo and PWM leads 22 AWG (Table 12-8, robot-137/138); no parallel wires. Every team-made lead is labelled at both ends with its gauge, and the labels are shown at inspection (R609). Stock fuse kept (robot-111). Battery into the hub XT30 per the maker's instructions (robot-136). The two colour sensors go on the hub's I2C ports.

**Assembly order (fits brief-03, ~4–5 two-hour practices):** (1) chassis quadrants + drive base + wheels; (2) intake shaft, Core Hex, grip wheel, the 15T → 15T chain; (3) lift shaft blocks, rails, inner wall, chain and flights — turn the lift by hand before the ramp goes on; (4) hinged side door on its pins, check it opens and stays on; (5) magazine, S1 slide and cap, bench-meter with am-5851 balls — first test: 4 seated, 5th refused; (6) colour sensors and the count: 20 balls through the nose and out of the pocket, count checked; (7) transfer ramp; measure a real FLOWER opening at T405 before the final lift front is printed; (8) launcher hood + flywheel, RPM tune, then ~20 launches into a mock CELL.

## What's unproven, worst first (each with a cheap test)

1. **Grip wheel → flight hand-over (positive, untested).** The ball rests on the grip wheel top and the 1.9 in flight swings through to push it. Untested: whether the ball stays on the grip top (a 1-in wheel) until the flight arrives. Test: from a mock FLOWER, 20 POLLEN pulled to the grip top; count how many the flight takes on the first pass. If it fails: a 2-in soft roller on the same shaft.
2. **Count under real balls (G407, match-51/52).** The total is 4 + in − out, with the intake stopped at 4. It depends on the sensors seeing every ball and every release. A missed ball undercounts (unsafe). Test: 30 pulls with the sensor logging; fill to 4 and run the intake for 30 s; count the balls held at the end. Q&A on "controlled". A count sensor is now in the design; the rules inspector still decides.
3. **Speed and bunching.** The lift runs 1.2× the grip; the chain has no tensioner in the layout (slot placeholder). Test: 10 balls up the lift at 72 rpm; count gaps and bunches; check the chain stays on the sprockets.
4. **FLOWER opening width vs the 4.0 in outer width of the lift** (gaps #6). Test: measure a real FLOWER's opening at T405; if under 4.0 in, narrow the lift to 3.6 in outer (3.2 in interior still holds a 2.95 in ball).
5. **Top drop and port entry.** Drop clears by 2.13 in (2.0 needed); 0.03 in to the ceiling at the ramp rest. Test: 20 drops onto the ramp; count port entries.
6. **Launch window vs reality** — no single speed works for all drag (0.35–0.7); the exit-speed map is unmeasured. Test: weigh the am-5851 balls; fire 10 at each of three wheel speeds into a mock CELL at 3 ft; count landings; compute efficiency; pick the setpoint on the bench.
7. **Wrap flight height at the FLOWER** (Z 4.2 in at the mouth vs 3.55 nominal). Test: mock FLOWER with the middle ring at field sizes; 20 nose-in approaches; count catches.
8. **Gate at 5 V under load** (33 rpm needed; ≈46 rpm estimated). Test: bench the pulse on the hub's 5 V rail with the 0.11 N·m load; time 90°.
9. **AUTO PARK route and time.** Geometry fits; route, own side and 30 s budget not measured. Test: time the AUTO route with LEAVE from the start to the zone; confirm the own zone with the coach.
10. **Post-TIP corridor clearance** — 1.5 in at nominal to the frame edge (field-01/02). Test: tape the footprint and drive the corridor three times.
11. **Pair drop / double feed** into the magazine; separator only if >1 pair-jam in 5 trials.
12. **Turns and drive** — 41 in/s no-load; two 180° turns add ~2.6 s per trip (assumed). Test: ten 180° turns with 4 balls loaded.
13. **Switch reach** at the raised position (Z 11.5). Test: a 4 in mock wall and a 2 in screwdriver.
14. **REV-41-3334 at 5 V** — spec at 6 V; no datasheet in the workspace (inventory unknown 1). Test: bench stall and gate torque on the hub rail.
15. **Ball properties** (mass, drag, compression — gaps #5) feed items 2, 5 and 6. Test: weigh the six am-5851 balls.
16. **Core Hex part number** (REV-41-1300 vs REV-14-1300, robot-140) and **REV-41-1600 vendor check** — Q&A.
17. **Start location, FLOWER clearance at setup** (G304.A, G304.D), **power-off ball removal** (R203), **chain and flywheel guarding** (R202, top-sign readability at 12 ft, R401) — Q&A and inspection.

## Changes after review

### Round 4: rules review (count, power, door stop) — this round

1. **Count moved past the wheel (G407, match-51, F).** The out-sensor was on the flywheel pocket: a ball counted out when it landed on the wheel, but the robot still held it, so each fire made a momentary fifth. The sensor moved to the hood: `release sensor (hood)` at X 8.0, Y 2.4, Z 6.6 (was the pocket at X 4.3, Y 0, Z 5.85), beside the hood outside the ball path. A ball counts out on its trailing edge, after it has left. Only that sensor part moved in `layout.json`: a check against the earlier file shows no other part changed. The intake, lift and magazine positions are untouched.
2. **Errors fall high.** A late or missed exit leaves the count high (intake stops early, no breach). The dangerous low error is limited by the nose 'present' latch and the PAIR CHECK stop (unproven #2).
3. **Driver recount.** The driver may raise the count at any time, and lower it only with the door open and the eye count below the display. Every change is logged. No automatic TELEOP reset.
4. **Sensor power (R602, R613).** Each colour sensor is on its own Control Hub I2C port and takes 5 V only from that hub, which the main battery feeds through its XT30. No USB pack, servo module, splitter or cross-wired 5 V. The sensor cables are the vendor's own (COTS, R609 exempt).
5. **Door stop (R105.B).** A printed 90° stop lug on each knuckle meets a fixed stop, so the door cannot swing past 90° (open reach Y ≈7.8, inside the 8.8 in half-width). The stop is drawn in the door's own hinge CAD; the lift folder is not changed.
6. **Checks run:** `layout.py` 0 problems; `check_concept.py` 0 problems; `flight.py` exits 1 on the most-drag case, as before; `sketch.svg` regenerated.

### Round 3: reviewer findings (rules, mechanism, driving)

Limits unchanged: 4 motors, 1 servo, start cube 18 in, after-start 18 × 24 × 29 in.

1. **Storage over 4 (G407, match-51; rules review: high risk).** The lift's flights and the ramp can hold more than 4. Fixed by detection and a stop, not by a hardware cap (a continuous lift cannot be capped). Two colour sensors (REV-31-1557, bought): the nose sensor counts a ball in, the hood sensor counts it out after it leaves. Total = 4 + in − out; the intake runs only while the total is 3 or less. Test: unproven #2. Q&A on "controlled" still open.
2. **Feed faster than the lift (mechanism 2).** The intake shaft sprocket changed from 10T to 15T, so the lift chain runs at 1.2× the grip surface (4.5 vs 3.8 in/s). Balls spread out rather than bunch. Chain 2 is now 15T → 15T at 3.2 in centre distance; the kit has four 15T sprockets.
3. **First hand-over on friction alone (mechanism 2, driving 5).** The bottom flight is now 1.9 in tall (was 1.5), its bottom axle moved to X 4.75, Z 2.9 (was 5.2, 3.0), so the flight tip reaches 2.5 in and pushes the ball resting on the grip top. The flight clears the grip wheel by 0.18 in (computed). The lift angle is now 56.9°. Positive once the flight swings through; the roll-over itself is unproven #1.
4. **Side door (R105.C, rules: new risk).** The door was removable. It is now hinged at its bottom edge on two knuckles with a captive 5 mm pin (kit REV-41-1347). It swings out and stays attached. Driving objection 2 (two fasteners per jam) goes away with it.
5. **Printer bed (rules, item 4).** The sign post (13.4 in), the hub tray (11.75 in), the magazine front wall (12.0 in) and the lift rails (10.9 in) were over the 10.04 in bed. Each is now split with a joint or shortened: the post in 2 × 6.7 in with a pin joint, the tray in 2 halves with a lap joint, the front wall in 2 × 6 in, the rails in 2 sections each. Every printed part is listed with its quantity and grams in `concept.json` (printed list).
6. **Gate pulse at 5 V (mechanism 4).** The pulse is 0.45 s (33 rpm for 90°) instead of 0.3 s (50 rpm): at the hub's 5 V, about 46 rpm under load (scaled, assumed linear), a 1.4× margin.
7. **PARK in the plan (match model).** AUTO: after LEAVE, drive into the own LOADING ZONE and end AUTO partly in it (5 pts). TELEOP: after the last TIP, enter the zone and stay to the end (5 pts). **Checked:** the zone (23 × 11 in, match-110/111) fits the robot's width and needs 11 in of entry. **Not checked:** the own zone's side (the brief does not name the alliance), the route length, and the time within 30 s. The coach must confirm these.
8. **Other reviewer fixes with a known answer:**
   - Pickup ball at ring height (Z 1.83 in, not 1.5), per mechanism 6 (the ring holds the ball; the layout had it on the tiles).
   - Switch raised to Z 11.5 in (7.5 in above the 4 in wall), per driving 4.
   - The count and a stall warning shown on the driver station (driving 1, 2).
   - Lift and ramp empty at setup, checked at INIT (G304.G).
   - Chain guard over the return run and sprockets (R202).
   - Team-made leads labelled at both ends with the gauge (R609).
   - Drop landing moved to ramp t 11.5 (drop clears by 2.13 in, was 1.93 with the taller flights).
9. **Left as tests (no known fix):** roll-over (unproven #1), the FLOWER opening's width and the wrap's height at the mouth (#4, #7), the post-TIP corridor and turns (#10, #12), the launch window at most drag (#6), top-sign readability (R401), and the Q&A items.
10. **Checks run:** `layout.py` 0 problems (92 parts, start 17.32 in long); sweep clean with the 2.5 in flight radius; `check_concept.py` 0 problems; `flight.py` exits 1 on the most-drag case, as before; `sketch.svg` regenerated from the layout.

### Round 2: fresh-eyes review of the grip-to-chute hand-over (d1b)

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
